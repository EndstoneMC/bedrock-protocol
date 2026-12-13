import ast
import builtins
import enum
import inspect
import re
import typing
import uuid
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass, field, replace
from functools import reduce
from importlib import import_module
from itertools import pairwise
from pathlib import Path
from types import ModuleType
from typing import TypeAliasType

from bedrock_protocol_compiler import dsl
from bedrock_protocol_compiler.descriptor import (
    Alias,
    AliasRef,
    Array,
    Binary,
    Bitset,
    Builtin,
    BuiltinRef,
    Choice,
    Color,
    CompilerError,
    Enum,
    EnumDeclaration,
    EnumName,
    EnumRef,
    Expression,
    Family,
    Field,
    FieldRef,
    Int,
    Len,
    List,
    Literal,
    Map,
    Member,
    MemberRef,
    Module,
    Not,
    Optional,
    Package,
    Primitive,
    Range,
    Release,
    Struct,
    StructDeclaration,
    StructRef,
    Test,
    Type,
    Variant,
)
from bedrock_protocol_compiler.lambdas import field_name, parse_copies, parse_count, parse_predicate, read_lambda

STDLIB_MODULES = ("enum", "typing", "uuid")
FOREIGN_MODULES = (*STDLIB_MODULES, "bedrock_protocol_compiler.dsl")
ENUM_UNDERLYING = ("bool", "int8", "uint8", "int16", "uint16", "int32", "uint32")
LIST_PREFIXES = ("uint32", "uint16", "varint32")
BYTE_ORDERED = ("int16", "uint16", "int32", "uint32", "int64", "uint64")
WIDTHS = {
    "bool": (False, 1),
    "int8": (True, 8),
    "uint8": (False, 8),
    "int16": (True, 16),
    "uint16": (False, 16),
    "int32": (True, 32),
    "uint32": (False, 32),
    "int64": (True, 64),
    "uint64": (False, 64),
    "varint32": (True, 32),
    "varint64": (True, 64),
    "uvarint32": (False, 32),
    "uvarint64": (False, 64),
}
INTEGERS = tuple(name for name, (_, width) in WIDTHS.items() if width > 1)
RELEASE = r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)"
RELEASE_NAME = re.compile(rf"(?P<first>{RELEASE})(?:-(?P<last>{RELEASE}))?")
RELEASE_WILDCARD = re.compile(r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:[1-9]\d*)?x")
DECORATOR_ERROR = "is decorated with something other than a bare builtin or manual or a called packet or type"
REENCODE_ERROR = "type and endian do not reach exactly one scalar that takes them"
UUID = Builtin("UUID", "uuid")
PRIMITIVES: dict[object, str] = {
    **{alias: alias.__name__ for alias in vars(dsl).values() if isinstance(alias, TypeAliasType)},
    **{primitive: primitive.__name__ for primitive in (bool, float, str, bytes)},
}


class Scope:
    def __init__(self, parent: "Scope | None") -> None:
        self.parent = parent
        self.names: dict[str, object] = {}

    def lookup(self, name: str) -> object | None:
        scope: Scope | None = self
        while scope is not None:
            if name in scope.names:
                return scope.names[name]
            scope = scope.parent
        return getattr(builtins, name, None)


@dataclass
class Source:
    stem: str
    path: str
    tree: ast.Module
    scope: Scope
    package: str = ""
    java_package: str = ""
    go_package: str = ""
    families: dict[str, Family] = field(default_factory=dict)
    order: list[Family] = field(default_factory=list)
    pre_cereal_families: dict[str, tuple[ast.ClassDef, Struct | Enum]] = field(default_factory=dict)
    unions: dict[str, "UnionAlias"] = field(default_factory=dict)
    family_imports: list[ast.ImportFrom] = field(default_factory=list)


@dataclass
class PendingStruct:
    source: Source
    node: ast.ClassDef
    struct: Struct
    range: Range
    manual: bool


@dataclass
class PendingEnum:
    source: Source
    scope: Scope
    node: ast.ClassDef
    enum: Enum
    range: Range


@dataclass
class UnionDeclaration:
    range: Range
    node: ast.TypeAlias


@dataclass(eq=False)
class UnionAlias:
    source: Source
    name: str
    declarations: list[UnionDeclaration] = field(default_factory=list)


@dataclass
class PendingAlias:
    source: Source
    node: ast.TypeAlias
    alias: Alias


def error(source: Source, node: ast.stmt | ast.expr | ast.alias | ast.keyword, name: str, reason: str) -> CompilerError:
    return CompilerError(f"{source.path}:{node.lineno}:{node.col_offset + 1}: {name}: {reason}")


def literal[T](source: Source, node: ast.expr, kind: type[T], name: str) -> T:
    try:
        parsed = ast.literal_eval(node)
    except (ValueError, TypeError):
        parsed = None
    if type(parsed) is not kind:
        raise error(source, node, name, f"is not a literal {kind.__name__}")
    if parsed == "":
        raise error(source, node, name, "is an empty string")
    return parsed


def without_docstring(body: list[ast.stmt]) -> list[ast.stmt]:
    first = body[0] if body else None
    if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
        return body[1:]
    return body


def reencode(node: Type, encoded: str | None, endian: str | None) -> Type | None:
    match node:
        case Optional(element=element) | List(element=element):
            reencoded = reencode(element, encoded, endian)
            return None if reencoded is None else replace(node, element=reencoded)
        case Map(key=key, value=value):
            reencoded_key = reencode(key, encoded, endian)
            reencoded_value = reencode(value, encoded, endian)
            if (reencoded_key is None) == (reencoded_value is None):
                return None
            return Map(reencoded_key or key, reencoded_value or value)
        case EnumRef(enum=enum):
            if encoded == "str":
                return None if endian else EnumName(enum)
            if encoded is None or (endian and encoded not in BYTE_ORDERED):
                return None
            return EnumRef(enum, encoded, endian)
        case Primitive(name=name):
            if name not in INTEGERS or encoded == "str" or (endian and (encoded or name) not in BYTE_ORDERED):
                return None
            return replace(node, encoded=encoded, endian=endian)
        case AliasRef(alias=alias):
            if alias.primitive.name not in INTEGERS or encoded == "str" or endian:
                return None
            return replace(node, encoded=encoded)
    return None


def reaches(node: Type | Expression | None) -> Iterator[Struct | Enum | MemberRef]:
    match node:
        case StructRef(struct=family) | Color(struct=family) | EnumRef(enum=family) | EnumName(enum=family):
            yield family
        case MemberRef():
            yield node
        case Literal(value=MemberRef() as member) | Bitset(width=member) | Test(member=member):
            yield member
        case Optional(element=element) | List(element=element) | Array(element=element):
            yield from reaches(element)
        case Not(operand=operand):
            yield from reaches(operand)
        case Choice(test=test, when_true=when_true, when_false=when_false):
            yield from reaches(test)
            yield from reaches(when_true)
            yield from reaches(when_false)
        case Binary(left=left, right=right):
            yield from reaches(left)
            yield from reaches(right)
        case Map(key=key, value=value):
            yield from reaches(key)
            yield from reaches(value)
        case Variant(cases=cases):
            for case in cases:
                yield from reaches(case)


def fields_read(node: Type | Expression | None) -> Iterator[str]:
    match node:
        case FieldRef(name=name) | Len(field=name) | Test(field=name):
            yield name
        case List(count=count, element=element):
            yield from fields_read(count)
            yield from fields_read(element)
        case Optional(element=operand) | Array(element=operand) | StructRef(args=operand) | Not(operand=operand):
            yield from fields_read(operand)
        case Binary(left=left, right=right):
            yield from fields_read(left)
            yield from fields_read(right)
        case Choice(test=test, when_true=when_true, when_false=when_false):
            yield from fields_read(test)
            yield from fields_read(when_true)
            yield from fields_read(when_false)


def pack_colors(path: str, struct: Struct, qualified: str) -> None:
    for index, declaration in enumerate(struct.declarations):
        fields = tuple(
            replace(each, type=colored(f"{path}: {qualified}.{each.name}", each.type)) for each in declaration.fields
        )
        struct.declarations[index] = replace(declaration, fields=fields)
    for nested in struct.nested:
        if isinstance(nested, Struct):
            pack_colors(path, nested, f"{qualified}.{nested.name}")


def colored(where: str, node: Type) -> Type:
    match node:
        case StructRef(struct=family, excluded=None, encoded=str(encoded), args=None) if all(
            len(declaration.fields) == 4
            and all(
                each.type == Primitive("float")
                and each.range == declaration.range
                and each.when is None
                and each.duplicate is None
                for each in declaration.fields
            )
            for declaration in family.declarations
        ):
            if encoded != "str" and WIDTHS[encoded][1] != 32:
                raise CompilerError(f"{where}: type packs four floats only into str or a 32-bit integer")
            return Color(family, encoded)
        case StructRef(encoded=str()):
            raise CompilerError(f"{where}: {REENCODE_ERROR}")
        case Optional(element=element) | List(element=element) | Array(element=element):
            return replace(node, element=colored(where, element))
    return node


def check(package: Package) -> None:
    first = package.modules[0]
    for module in package.modules:
        if module.package != first.package:
            raise CompilerError(
                f"{module.stem}.py: package: {module.package!r} differs from {first.stem}.py's {first.package!r}"
            )
        if module.java_package != first.java_package:
            raise CompilerError(
                f"{module.stem}.py: java_package: {module.java_package!r} differs from {first.stem}.py's "
                f"{first.java_package!r}"
            )
        if module.go_package != first.go_package:
            raise CompilerError(
                f"{module.stem}.py: go_package: {module.go_package!r} differs from {first.stem}.py's "
                f"{first.go_package!r}"
            )
        for family in module.families:
            if isinstance(family, Struct):
                check_struct(
                    package.versions, f"{module.stem}.py", family, family.name, sibling(family, module.families)
                )
            elif isinstance(family, Enum):
                check_enum(package.versions, f"{module.stem}.py", family, family.name, sibling(family, module.families))


def sibling[F: (Struct, Enum)](family: F, families: Iterable[object]) -> F | None:
    return next(
        (
            each
            for each in families
            if isinstance(each, type(family)) and each is not family and each.name == family.name
        ),
        None,
    )


def check_struct(versions: tuple[int, ...], path: str, struct: Struct, qualified: str, twin: Struct | None) -> None:
    for declaration in struct.declarations:
        for struct_field in declaration.fields:
            where = f"{path}: {qualified}.{struct_field.name}"
            element = struct_field.type
            if isinstance(element, Optional | List | Array):
                element = element.element
            match element:
                case StructRef(struct=holder, excluded=str() as excluded):
                    spanned = [
                        each
                        for declared in holder.declarations
                        for each in declared.fields
                        if any(
                            struct_field.range.contains(version) and each.range.contains(version)
                            for version in versions
                        )
                    ]
                    held = [each for each in spanned if each.name == excluded]
                    if not any(each.name == excluded for declared in holder.declarations for each in declared.fields):
                        raise CompilerError(f"{where}: exclude names {excluded}, which {holder.name} does not declare")
                    if not held:
                        raise CompilerError(
                            f"{where}: exclude names {excluded}, which {holder.name} does not encode at any protocol "
                            "the field spans"
                        )
                    if any(isinstance(each.type, Literal) for each in held):
                        raise CompilerError(
                            f"{where}: exclude names {excluded}, which {holder.name} holds as a constant"
                        )
                    for reader in spanned:
                        if excluded in (
                            *fields_read(reader.type),
                            *fields_read(reader.when),
                            *fields_read(reader.duplicate),
                        ):
                            raise CompilerError(
                                f"{where}: exclude names {excluded}, which {holder.name}.{reader.name} reads"
                            )
            for target in (
                *reaches(struct_field.type),
                *reaches(struct_field.when),
                *reaches(struct_field.duplicate),
            ):
                for version in versions:
                    if not struct_field.range.contains(version):
                        continue
                    if isinstance(target, MemberRef):
                        found = any(
                            member.name == target.name and member.range.contains(version)
                            for declared in target.enum.declarations
                            for member in declared.members
                        )
                        missing = f"{target.enum.name}.{target.name}"
                    else:
                        found = any(declared.range.contains(version) for declared in target.declarations)
                        missing = target.name
                    if not found:
                        raise CompilerError(f"{where}: reaches {missing}, which does not exist at {version}")
            called = element if isinstance(element, StructRef) and element.args is not None else None
            for version in versions:
                if not struct_field.range.contains(version):
                    continue
                manual = [
                    target
                    for target in reaches(struct_field.type)
                    if isinstance(target, Struct)
                    and any(declared.manual and declared.range.contains(version) for declared in target.declarations)
                ]
                for target in manual:
                    if called is None or called.struct is not target:
                        raise CompilerError(
                            f"{where}: reaches {target.name}, which is manual at {version}, without args"
                        )
                if called is not None and called.struct not in manual:
                    raise CompilerError(
                        f"{where}: args is given to {called.struct.name}, which is not manual at {version}"
                    )
                if called is not None and called.excluded is not None:
                    raise CompilerError(f"{where}: exclude is given to {called.struct.name}, which is manual")
    for nested in struct.nested:
        twins = [] if twin is None else twin.nested
        if isinstance(nested, Struct):
            check_struct(versions, path, nested, f"{qualified}.{nested.name}", sibling(nested, twins))
        else:
            check_enum(versions, path, nested, f"{qualified}.{nested.name}", sibling(nested, twins))


def check_enum(versions: tuple[int, ...], path: str, enum: Enum, qualified: str, twin: Enum | None) -> None:
    forms = sorted((enum,) if twin is None else (enum, twin), key=lambda form: not form.cereal)
    newest: dict[str, Member] = {}
    for version in reversed(versions):
        for form in forms:
            for declaration in form.declarations:
                for member in declaration.members:
                    if member.range.contains(version) and not member.sentinel:
                        newest.setdefault(member.name, member)
    aliases = {name for name, member in newest.items() if isinstance(member.value, MemberRef | Binary)}
    synonyms: dict[int, Member] = {}
    repeating: set[int] = set()
    for version in versions:
        members = [
            member
            for declaration in enum.declarations
            for member in declaration.members
            if member.range.contains(version)
        ]
        if members and members[0].value is None:
            raise CompilerError(
                f"{path}: {qualified}.{members[0].name}: has no earlier member to number from at {version}"
            )
        numbers: dict[str, int] = {}
        number = -1
        for member in members:
            match member.value:
                case MemberRef(name=name) | Binary(left=MemberRef(name=name)) if name not in numbers:
                    raise CompilerError(
                        f"{path}: {qualified}.{member.name}: names {name}, which does not exist at {version}"
                    )
                case None:
                    number += 1
                case Int(value=literal):
                    number = literal
                case MemberRef(name=name):
                    number = numbers[name]
                case Binary(left=MemberRef(name=name), right=Int(value=offset)):
                    number = numbers[name] - offset
            numbers[member.name] = number
        real = [
            member for member in members if not isinstance(member.value, MemberRef | Binary) and not member.sentinel
        ]
        named: dict[int, str] = {}
        for member in real:
            if member.synonym:
                synonyms[id(member)] = member
                if any(numbers[other.name] == numbers[member.name] for other in real if other is not member):
                    repeating.add(id(member))
                continue
            first = named.setdefault(numbers[member.name], member.name)
            if first != member.name:
                raise CompilerError(
                    f"{path}: {qualified}.{member.name}: shares the number {numbers[member.name]} with {first} at "
                    f"{version} and is neither derived nor a synonym"
                )
        held = {numbers[member.name] for member in members if member.name not in aliases and not member.sentinel}
        for member in members:
            if member.name in aliases and numbers[member.name] not in held:
                raise CompilerError(
                    f"{path}: {qualified}.{member.name}: takes the number {numbers[member.name]}, which no member "
                    f"that is neither an alias nor a sentinel holds at {version}"
                )
    for key, member in synonyms.items():
        if key not in repeating:
            raise CompilerError(
                f"{path}: {qualified}.{member.name}: is a synonym but shares its number with no other member at any "
                "version"
            )
    union = [
        member
        for declaration in (*enum.declarations, *([] if twin is None else twin.declarations))
        for member in declaration.members
    ]
    for label, spellings in (
        ("C++ name", [(member.cpp_name, member.name) for member in union]),
        ("encoded name", [(member.encoded_name, member.name) for member in union]),
    ):
        owners: dict[str, str] = {}
        for spelled, name in spellings:
            if owners.setdefault(spelled, name) != name:
                raise CompilerError(f"{path}: {qualified}: has the {label} {spelled} on {owners[spelled]} and {name}")


def build(package_dir: Path) -> Package:
    return Builder(package_dir).build()


class Builder:
    def __init__(self, package_dir: Path) -> None:
        self.name = package_dir.name
        self.sources: dict[str, Source] = {}
        for path in sorted(package_dir.glob("*.py")):
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            self.sources[path.stem] = Source(path.stem, path.as_posix(), tree, Scope(None))
        if "__init__" not in self.sources:
            raise CompilerError(f"{package_dir}: __init__.py: missing")
        self.init = self.sources.pop("__init__")
        if not self.sources:
            raise CompilerError(f"{package_dir}: has no schema module")
        self.scopes: dict[Struct, Scope] = {}
        self.versions: tuple[int, ...] = ()
        self.releases: tuple[Release, ...] = ()
        self.homes: dict[tuple[str, bool], Source] = {}
        self.packets: dict[int, list[tuple[Struct, Range]]] = {}
        self.pre_cereal_families: dict[Struct | Enum, Struct | Enum] = {}
        self.structs: list[PendingStruct] = []
        self.enums: list[PendingEnum] = []
        self.aliases: list[PendingAlias] = []
        self.unions: list[UnionAlias] = []
        self.expanding: list[UnionAlias] = []
        self.at: int | None = None

    def build(self) -> Package:
        self.releases = self.declare_init(self.init)
        bounds = {
            node.value.value
            for source in self.sources.values()
            for node in ast.walk(source.tree)
            if isinstance(node, ast.keyword) and node.arg in ("since", "until") and isinstance(node.value, ast.Constant)
        }
        self.versions = tuple(
            release.number
            for release in self.releases
            if release.number in bounds or release in (self.releases[0], self.releases[-1])
        )
        for source in self.sources.values():
            self.declare_module(source)
        for source in self.sources.values():
            self.pair_pre_cereal_families(source)
            self.bind_family_imports(source)
        for pending_enum in self.enums:
            self.build_enum(pending_enum)
        for pending_alias in self.aliases:
            self.build_alias(pending_alias)
        for union in self.unions:
            for declaration in union.declarations:
                covered: list[int | None] = [
                    version for version in self.versions if declaration.range.contains(version)
                ]
                for version in covered or [None]:
                    self.at = version
                    self.expand(union.source, declaration.node, union)
        self.at = None
        for pending_struct in self.structs:
            self.build_struct(pending_struct)
        modules = tuple(
            Module(
                source.stem,
                source.package,
                source.java_package,
                source.go_package,
                tuple(source.order),
            )
            for source in self.sources.values()
        )
        package = Package(self.versions, self.releases, modules)
        for module in modules:
            for family in module.families:
                if isinstance(family, Struct):
                    pack_colors(f"{module.stem}.py", family, family.name)
        check(package)
        return package

    def declare_init(self, source: Source) -> tuple[Release, ...]:
        table: ast.Assign | None = None
        for statement in without_docstring(source.tree.body):
            match statement:
                case ast.ImportFrom(module=str() as module) if module.startswith(f"{self.name}."):
                    raise error(source, statement, module, "is not importable from __init__")
                case ast.Import() | ast.ImportFrom():
                    self.bind_import(source, statement)
                case ast.Assign(targets=[ast.Name(id="versions")]):
                    if table is not None:
                        raise error(source, statement, "versions", "is declared twice")
                    table = statement
                case _:
                    raise error(source, statement, "module", "holds only imports, a docstring and versions")
        if table is None:
            raise CompilerError(f"{source.path}: versions: missing")
        shape = "is not a dict of ascending protocol numbers to release names"
        entries = table.value
        if not (
            isinstance(entries, ast.Dict)
            and entries.keys
            and all(isinstance(key, ast.Constant) and type(key.value) is int for key in entries.keys)
            and all(isinstance(entry, ast.Constant) and type(entry.value) is str for entry in entries.values)
        ):
            raise error(source, table, "versions", shape)
        numbers = [ast.literal_eval(key) for key in entries.keys if key is not None]
        if numbers != sorted(set(numbers)):
            raise error(source, table, "versions", shape)
        releases: list[Release] = []
        starts: list[tuple[int, ...]] = []
        ends: list[tuple[int, ...]] = []
        for number, node in zip(numbers, entries.values, strict=True):
            name = ast.literal_eval(node)
            if RELEASE_WILDCARD.fullmatch(name):
                first, last = name.replace("x", "0"), name.replace("x", "9")
            elif matched := RELEASE_NAME.fullmatch(name):
                first = matched.group("first")
                last = matched.group("last") or first
            else:
                reason = f"{name!r} is not a release, a range of releases or a wildcard"
                raise error(source, node, f"versions[{number}]", reason)
            starts.append(tuple(map(int, first.split("."))))
            ends.append(tuple(map(int, last.split("."))))
            if "-" in name and starts[-1] >= ends[-1]:
                raise error(source, node, f"versions[{number}]", f"{name!r} does not ascend")
            releases.append(Release(number, name, first, last))
        for index, node in enumerate(entries.values[1:], 1):
            if starts[index] <= ends[index - 1]:
                after, before = releases[index], releases[index - 1]
                reason = f"{after.first} is not after versions[{before.number}]'s {before.name}"
                raise error(source, node, f"versions[{after.number}]", reason)
        for release, node in zip(releases[:-1], entries.values, strict=False):
            if release.name.endswith("x"):
                raise error(source, node, f"versions[{release.number}]", "is open, but only the newest release may be")
        return tuple(releases)

    def declare_module(self, source: Source) -> None:
        everywhere = Range(None, None)
        statements = self.blocks(
            source,
            source.scope,
            source.tree.body,
            "module",
            everywhere,
            dsl.type,
            ("since", "until"),
            ast.TypeAlias,
            "type aliases",
        )
        for statement, gate, _, _ in statements:
            match statement:
                case ast.Import() | ast.ImportFrom():
                    self.bind_import(source, statement)
                case ast.ClassDef():
                    self.declare_class(source, source.scope, statement, None, everywhere)
                case ast.TypeAlias():
                    self.declare_alias(source, statement, gate)
                case ast.Assign(targets=[ast.Name(id="package")], value=ast.Constant(value=str() as package)):
                    if source.package:
                        raise error(source, statement, "package", "is declared twice")
                    source.package = package
                case ast.Assign(targets=[ast.Name(id="java_package")], value=ast.Constant(value=str() as java_package)):
                    if source.java_package:
                        raise error(source, statement, "java_package", "is declared twice")
                    source.java_package = java_package
                case ast.Assign(targets=[ast.Name(id="go_package")], value=ast.Constant(value=str() as go_package)):
                    if source.go_package:
                        raise error(source, statement, "go_package", "is declared twice")
                    source.go_package = go_package
                case _:
                    raise error(
                        source,
                        statement,
                        "module",
                        "holds only imports, classes, type aliases, a docstring, package, java_package and go_package",
                    )
        if not source.package:
            raise CompilerError(f"{source.path}: package: missing")
        if not source.java_package:
            raise CompilerError(f"{source.path}: java_package: missing")
        if not source.go_package:
            raise CompilerError(f"{source.path}: go_package: missing")

    def add(self, source: Source, scope: Scope, node: ast.stmt | ast.alias, name: str, value: object) -> None:
        if name in scope.names:
            raise error(source, node, name, "is already declared")
        scope.names[name] = value

    def claim(self, source: Source, node: ast.stmt, name: str, cereal: bool) -> None:
        home = self.homes.setdefault((name, cereal), source)
        if home is not source:
            raise error(source, node, name, f"is already declared in {home.stem}")

    def declare_family(self, source: Source, node: ast.stmt, family: Family) -> None:
        self.claim(source, node, family.name, True)
        self.add(source, source.scope, node, family.name, family)
        source.families[family.name] = family
        source.order.append(family)

    def declare_alias(self, source: Source, statement: ast.TypeAlias, gate: Range) -> None:
        name = statement.name.id
        if statement.type_params:
            raise error(source, statement, name, "type parameters are not allowed")
        if isinstance(statement.value, ast.Name | ast.Attribute):
            if gate != Range(None, None):
                raise error(source, statement, name, "is a primitive alias, which takes no gate")
            alias = Alias(name, source.stem)
            self.declare_family(source, statement, alias)
            self.aliases.append(PendingAlias(source, statement, alias))
            return
        union = source.unions.get(name)
        if union is None:
            union = UnionAlias(source, name)
            self.claim(source, statement, name, True)
            self.add(source, source.scope, statement, name, union)
            source.unions[name] = union
            self.unions.append(union)
        self.tile(source, statement, union, gate)
        union.declarations.append(UnionDeclaration(gate, statement))

    def bind_import(self, source: Source, statement: ast.Import | ast.ImportFrom) -> None:
        if isinstance(statement, ast.Import):
            for alias in statement.names:
                if alias.name not in STDLIB_MODULES:
                    raise error(source, alias, alias.name, "is not an importable module")
                self.add(source, source.scope, statement, alias.asname or alias.name, import_module(alias.name))
            return
        module = statement.module or ""
        in_package = module == self.name or module.startswith(f"{self.name}.")
        if statement.level or not (module in FOREIGN_MODULES or in_package):
            raise error(source, statement, "." * statement.level + module, "is not an importable module")
        if module != self.name and in_package:
            source.family_imports.append(statement)
            return
        for alias in statement.names:
            if module == self.name:
                imported = self.init.scope.names.get(alias.name)
            else:
                imported = getattr(import_module(module), alias.name, None)
            if imported is None:
                raise error(source, alias, alias.name, f"is not exported by {module}")
            self.add(source, source.scope, statement, alias.asname or alias.name, imported)

    def pair_pre_cereal_families(self, source: Source) -> None:
        for name, (node, pre_cereal) in source.pre_cereal_families.items():
            family = source.families.get(name)
            if not isinstance(family, type(pre_cereal)):
                raise error(source, node, name, "a cereal=False declaration needs a cereal one beside it")
            self.pre_cereal_families[family] = pre_cereal

    def bind_family_imports(self, source: Source) -> None:
        for statement in source.family_imports:
            module = self.sources.get((statement.module or "").removeprefix(f"{self.name}."))
            for alias in statement.names:
                declared = (module.families.get(alias.name) or module.unions.get(alias.name)) if module else None
                if declared is None:
                    raise error(source, alias, alias.name, f"is not declared in {statement.module}")
                self.add(source, source.scope, statement, alias.asname or alias.name, declared)

    def declare_class(
        self, source: Source, scope: Scope, node: ast.ClassDef, owner: Struct | None, outer: Range
    ) -> None:
        if node.keywords:
            raise error(source, node, node.name, "keywords are not supported")
        if node.type_params:
            raise error(source, node, node.name, "type parameters are not allowed")
        kinds: list[object] = []
        packet_id = None
        cereal = True
        own = Range(None, None)
        for decorator in node.decorator_list:
            if isinstance(decorator, ast.Call):
                function = self.resolve(source, scope, decorator.func)
                if function is not dsl.packet and function is not dsl.type:
                    raise error(source, decorator, node.name, DECORATOR_ERROR)
                arguments = self.bind(source, decorator, function)
                own = self.read_range(source, decorator, node.name, arguments)
                if function is dsl.packet:
                    packet_id = literal(source, arguments["id"], int, "packet")
                if "cereal" in arguments:
                    cereal = literal(source, arguments["cereal"], bool, "type")
            else:
                function = self.resolve(source, scope, decorator)
                if function is not dsl.builtin and function is not dsl.manual:
                    raise error(source, decorator, node.name, DECORATOR_ERROR)
            kinds.append(function)
        if len(kinds) > 1:
            raise error(source, node, node.name, "takes only one of packet, type, builtin and manual")
        if not cereal and owner is not None:
            raise error(source, node, node.name, "cereal=False marks a module-scope declaration")
        if owner is not None:
            cereal = owner.cereal
        if not own.overlaps(outer):
            raise error(source, node, node.name, "is empty within its owner")
        range = self.narrow(source, node, node.name, own, outer)
        if node.bases and kinds not in ([], [dsl.type]):
            raise error(source, node, node.name, "an enum takes no decorator but type")
        if kinds == [dsl.builtin]:
            if owner is not None:
                raise error(source, node, node.name, "a builtin is declared at the top of a module")
            if any(not isinstance(statement, ast.Pass) for statement in without_docstring(node.body)):
                raise error(source, node, node.name, "a builtin has no body")
            self.declare_family(source, node, Builtin(node.name, source.stem))
            return
        if owner is not None:
            existing = scope.names.get(node.name)
        elif cereal:
            existing = source.families.get(node.name)
        else:
            existing = source.pre_cereal_families[node.name][1] if node.name in source.pre_cereal_families else None
        family: Struct | Enum
        if existing is None:
            family = (
                Enum(node.name, owner, source.stem, cereal)
                if node.bases
                else Struct(node.name, owner, source.stem, cereal, packet_id)
            )
            if owner is not None:
                owner.nested.append(family)
                self.add(source, scope, node, node.name, family)
            elif not cereal:
                self.claim(source, node, node.name, False)
                source.pre_cereal_families[node.name] = (node, family)
                source.order.append(family)
            else:
                self.declare_family(source, node, family)
        elif isinstance(existing, Enum if node.bases else Struct):
            if isinstance(existing, Struct) and existing.packet_id != packet_id:
                raise error(
                    source, node, node.name, f"is declared with packet ids {existing.packet_id} and {packet_id}"
                )
            family = existing
        else:
            raise error(source, node, node.name, "is already declared")
        if isinstance(family, Enum):
            self.enums.append(PendingEnum(source, scope, node, family, range))
            return
        inner = self.scopes.setdefault(family, Scope(scope))
        for statement in node.body:
            if isinstance(statement, ast.ClassDef):
                self.declare_class(source, inner, statement, family, range)
        self.structs.append(PendingStruct(source, node, family, range, kinds == [dsl.manual]))

    def build_enum(self, pending: PendingEnum) -> None:
        source = pending.source
        node = pending.node
        if len(node.bases) != 2:
            raise error(source, node, node.name, "takes an enum base and an underlying type")
        if self.resolve(source, pending.scope, node.bases[0]) is not enum.IntEnum:
            raise error(source, node.bases[0], node.name, "is not IntEnum")
        underlying = self.type_of(source, pending.scope, node.bases[1])
        if not (isinstance(underlying, Primitive) and underlying.name in ENUM_UNDERLYING):
            raise error(source, node.bases[1], node.name, "is not an enum underlying type")
        members: list[Member] = []
        for statement, within, _, _ in self.blocks(
            source,
            pending.scope,
            node.body,
            node.name,
            pending.range,
            dsl.value,
            ("since", "until"),
            ast.Assign,
            "members",
        ):
            if not (
                isinstance(statement, ast.Assign)
                and len(statement.targets) == 1
                and isinstance(statement.targets[0], ast.Name)
            ):
                raise error(source, statement, pending.enum.name, "holds only members and a docstring")
            name = statement.targets[0].id
            expression = statement.value
            function = (
                self.resolve(source, pending.scope, expression.func) if isinstance(expression, ast.Call) else None
            )
            encoded_name = name.replace("_", "")
            derived = "".join(part[:1].upper() + part[1:].lower() for part in name.split("_"))
            cpp_name = derived
            own = Range(None, None)
            sentinel = False
            deprecated = False
            synonym = False
            default = False
            value: Int | MemberRef | Binary | None
            if isinstance(expression, ast.Tuple):
                if len(expression.elts) != 2:
                    raise error(source, expression, name, "a pair is a value and an encoded name")
                encoded_name = literal(source, expression.elts[1], str, name)
                value = Int(literal(source, expression.elts[0], int, name))
            elif isinstance(expression, ast.Call) and function is dsl.value:
                arguments = self.bind(source, expression, dsl.value)
                if "name" in arguments:
                    encoded_name = literal(source, arguments["name"], str, name)
                if "cpp_name" in arguments:
                    cpp_name = literal(source, arguments["cpp_name"], str, name)
                    if cpp_name.lower() != derived.lower():
                        raise error(
                            source, expression, name, f"cpp_name {cpp_name!r} is not a case variant of {derived!r}"
                        )
                own = self.read_range(source, expression, name, arguments)
                if "deprecated" in arguments:
                    deprecated = literal(source, arguments["deprecated"], bool, name)
                if "synonym" in arguments:
                    synonym = literal(source, arguments["synonym"], bool, name)
                if "default" in arguments:
                    default = literal(source, arguments["default"], bool, name)
                if (
                    "name" in arguments
                    and not {"cpp_name", "deprecated", "synonym", "default"} & arguments.keys()
                    and own == Range(None, None)
                ):
                    raise error(source, expression, name, "a member without its own gate takes a pair, not value()")
                value = self.number(source, pending.enum, members, name, arguments["v"]) if "v" in arguments else None
            elif (
                isinstance(expression, ast.Call)
                and function in (enum.auto, dsl.sentinel)
                and not expression.args
                and not expression.keywords
            ):
                value = None
                sentinel = function is dsl.sentinel
            elif isinstance(expression, ast.Call) and function is dsl.auto:
                arguments = self.bind(source, expression, dsl.auto)
                if "deprecated" in arguments:
                    deprecated = literal(source, arguments["deprecated"], bool, name)
                value = None
            else:
                value = self.number(source, pending.enum, members, name, expression)
            encoded_name = encoded_name.lower()
            member_range = self.narrow(source, statement, name, own, within)
            if default and member_range != pending.range:
                raise error(source, statement, name, "a default member takes no gate")
            for earlier in members:
                if earlier.name == name and earlier.range.overlaps(member_range):
                    raise error(source, statement, name, "is declared twice over overlapping versions")
            members.append(
                Member(name, value, member_range, cpp_name, encoded_name, sentinel, deprecated, synonym, default)
            )
        if not members:
            raise error(source, node, pending.enum.name, "has no members")
        defaults = [member.name for member in members if member.default]
        if len(defaults) > 1:
            raise error(source, node, pending.enum.name, f"marks both {defaults[0]} and {defaults[1]} default")
        self.tile(source, node, pending.enum, pending.range)
        pending.enum.declarations.append(EnumDeclaration(pending.range, underlying, tuple(members)))

    def build_alias(self, pending: PendingAlias) -> None:
        primitive = self.type_of(pending.source, pending.source.scope, pending.node.value)
        if not isinstance(primitive, Primitive):
            raise error(pending.source, pending.node.value, pending.alias.name, "is not a primitive")
        if primitive.name in ("str", "bytes"):
            raise error(pending.source, pending.node.value, pending.alias.name, "is not a scalar primitive")
        pending.alias.primitive = primitive

    def expand(self, source: Source, node: ast.expr | ast.stmt, union: UnionAlias) -> Variant:
        if union in self.expanding:
            raise error(source, node, union.name, "names itself")
        declarations = union.declarations
        if self.at is not None:
            declarations = [declaration for declaration in declarations if declaration.range.contains(self.at)]
            if not declarations:
                raise error(source, node, union.name, f"does not exist at {self.at}")
        self.expanding.append(union)
        variants: list[Variant] = []
        for declaration in declarations:
            expanded = self.type_of(union.source, union.source.scope, declaration.node.value)
            if not isinstance(expanded, Variant):
                raise error(union.source, declaration.node.value, union.name, "is not a union")
            variants.append(expanded)
        self.expanding.pop()
        return variants[-1]

    def build_struct(self, pending: PendingStruct) -> None:
        source = pending.source
        scope = self.scopes[pending.struct]
        fields: list[Field] = []
        statements = self.blocks(
            source,
            scope,
            pending.node.body,
            pending.struct.name,
            pending.range,
            dsl.field,
            ("since", "until", "when"),
            ast.AnnAssign,
            "fields",
        )
        runs: list[tuple[ast.stmt, list[str]]] = []
        for statement, within, block_when, block in statements:
            if isinstance(statement, ast.Pass | ast.ClassDef):
                continue
            if not (isinstance(statement, ast.AnnAssign) and isinstance(statement.target, ast.Name)):
                raise error(
                    source, statement, pending.struct.name, "holds only fields, nested classes, a docstring and pass"
                )
            name = field_name(statement.target.id)
            if not runs or runs[-1][0] is not block:
                runs.append((block, []))
            if name in runs[-1][1] and fields[-1].name != name:
                raise error(source, statement, name, "is declared twice away from its first declaration")
            runs[-1][1].append(name)
            call = statement.value
            if call is not None:
                if not (isinstance(call, ast.Call) and self.resolve(source, scope, call.func) is dsl.field):
                    raise error(source, call, name, "is assigned something other than field(...)")
                arguments = self.bind(source, call, dsl.field)
            annotation = statement.annotation
            cereal = True
            if call is not None and "cereal" in arguments:
                cereal = literal(source, arguments["cereal"], bool, name)
            own = self.read_range(source, call, name, arguments) if call is not None else Range(None, None)
            field_range = self.narrow(source, statement, name, own, within)
            for existing in fields:
                if (
                    isinstance(existing.type, Optional)
                    and existing.type.trailing
                    and existing.range.overlaps(field_range)
                ):
                    raise error(source, statement, name, f"follows trailing field {existing.name}")
                if existing.name == name and existing.range.overlaps(field_range):
                    raise error(source, statement, name, "is declared twice over overlapping versions")
            live: list[int | None] = [version for version in self.versions if field_range.contains(version)] or [None]
            excluded: str | None = None
            if call is not None and "exclude" in arguments:
                excluded = field_name(literal(source, arguments["exclude"], str, name))
            args: Expression | None = None
            if call is not None and "args" in arguments:
                args = parse_count(
                    read_lambda(
                        arguments["args"],
                        fields,
                        field_range,
                        self.versions,
                        lambda node: self.member_of(source, scope, node),
                        lambda node, reason: error(source, node, name, reason),
                    )
                )
            spans: list[tuple[int | None, Type]] = []
            for version in live:
                self.at = version
                if (
                    isinstance(annotation, ast.Subscript)
                    and self.resolve(source, scope, annotation.value) is typing.Literal
                ):
                    values = annotation.slice.elts if isinstance(annotation.slice, ast.Tuple) else [annotation.slice]
                    if len(values) != 1:
                        raise error(source, annotation, ast.unparse(annotation), "is not a type with these arguments")
                    if not cereal:
                        raise error(source, annotation, name, "has no cereal=False declaration")
                    if isinstance(values[0], ast.Constant) and isinstance(values[0].value, bool | str):
                        field_type: Type = Literal(values[0].value)
                    else:
                        field_type = Literal(self.member_of(source, scope, values[0]))
                else:
                    field_type = self.type_of(source, scope, annotation, cereal)
                if call is not None and "prefix" in arguments:
                    prefix = self.type_of(source, scope, arguments["prefix"])
                    if not isinstance(field_type, List):
                        raise error(source, call, name, "prefix is given to something other than a list")
                    if not (isinstance(prefix, Primitive) and prefix.name in LIST_PREFIXES):
                        raise error(source, arguments["prefix"], name, "prefix is not uint32, uint16 or varint32")
                    field_type = replace(field_type, prefix=prefix)
                if call is not None and "count" in arguments:
                    if not isinstance(field_type, List):
                        raise error(source, call, name, "count is given to something other than a bare list")
                    if "prefix" in arguments:
                        raise error(source, call, name, "count and prefix are both given")
                    count = read_lambda(
                        arguments["count"],
                        fields,
                        field_range,
                        self.versions,
                        lambda node: self.member_of(source, scope, node),
                        lambda node, reason: error(source, node, name, reason),
                    )
                    field_type = replace(field_type, prefix=None, count=parse_count(count))
                if excluded is not None or args is not None:
                    match field_type:
                        case StructRef():
                            field_type = replace(field_type, excluded=excluded, args=args)
                        case (
                            Optional(element=StructRef() as element)
                            | List(element=StructRef() as element)
                            | Array(element=StructRef() as element)
                        ):
                            field_type = replace(field_type, element=replace(element, excluded=excluded, args=args))
                        case _:
                            given = "exclude" if excluded is not None else "args"
                            raise error(
                                source,
                                statement,
                                name,
                                f"{given} is given to something other than a struct or a list, array or optional "
                                "of one",
                            )
                encoded = None
                endian = None
                if call is not None and "type" in arguments:
                    encoded_type = self.type_of(source, scope, arguments["type"])
                    if not (isinstance(encoded_type, Primitive) and encoded_type.name in ("str", *INTEGERS)):
                        raise error(source, arguments["type"], name, "type is not str or an integer primitive")
                    encoded = encoded_type.name
                if call is not None and "endian" in arguments:
                    if literal(source, arguments["endian"], str, name) != "big":
                        raise error(source, arguments["endian"], name, 'endian is not "big"')
                    endian = "big"
                if encoded or endian:
                    match field_type:
                        case StructRef() if not endian:
                            field_type = replace(field_type, encoded=encoded)
                        case (
                            Optional(element=StructRef() as element)
                            | List(element=StructRef() as element)
                            | Array(element=StructRef() as element)
                        ) if not endian:
                            field_type = replace(field_type, element=replace(element, encoded=encoded))
                        case _:
                            reencoded = reencode(field_type, encoded, endian)
                            if reencoded is None:
                                raise error(source, statement, name, REENCODE_ERROR)
                            field_type = reencoded
                if call is not None and "trailing" in arguments and literal(source, arguments["trailing"], bool, name):
                    if pending.struct.packet_id is None or not isinstance(field_type, Optional):
                        raise error(source, statement, name, "trailing requires an optional packet field")
                    if "duplicate" in arguments:
                        raise error(source, statement, name, "a trailing field cannot be duplicated")
                    field_type = replace(field_type, trailing=True)
                if not spans or spans[-1][1] != field_type:
                    spans.append((version, field_type))
            self.at = None
            guards = [] if block_when is None else [block_when]
            if call is not None and "when" in arguments:
                guards.append(arguments["when"])
            predicates = [
                parse_predicate(
                    read_lambda(
                        guard,
                        fields,
                        field_range,
                        self.versions,
                        lambda node: self.member_of(source, scope, node),
                        lambda node, reason: error(source, node, name, reason),
                    )
                )
                for guard in guards
            ]
            when = reduce(lambda left, right: Binary("and", left, right), predicates) if predicates else None
            copies: Expression | None = None
            if call is not None and "duplicate" in arguments:
                if isinstance(arguments["duplicate"], ast.Lambda):
                    copies = parse_copies(
                        read_lambda(
                            arguments["duplicate"],
                            fields,
                            field_range,
                            self.versions,
                            lambda node: self.member_of(source, scope, node),
                            lambda node, reason: error(source, node, name, reason),
                        )
                    )
                else:
                    written = literal(source, arguments["duplicate"], int, name)
                    if written < 2:
                        raise error(source, arguments["duplicate"], name, "duplicate is fewer than two copies")
                    copies = Int(written)
            bounds = [field_range.since, *(since for since, _ in spans[1:]), field_range.until]
            for (_, field_type), (since, until) in zip(spans, pairwise(bounds), strict=True):
                fields.append(Field(name, field_type, Range(since, until), when, copies))
        declared: list[str] = []
        previous: list[str] = []
        for block, names in runs:
            twins = [name for name in names if name in declared]
            if twins and names != previous:
                reason = (
                    "is declared twice away from its first declaration"
                    if len(names) == 1 and len(previous) == 1
                    else "is declared twice in a block that does not repeat the block above it in order"
                )
                raise error(source, block, twins[0], reason)
            declared.extend(names)
            previous = names
        struct = pending.struct
        self.tile(source, pending.node, struct, pending.range)
        if struct.packet_id is not None:
            claimed = self.packets.setdefault(struct.packet_id, [])
            for other, other_range in claimed:
                if other_range.overlaps(pending.range):
                    raise error(
                        source, pending.node, struct.name, f"takes packet id {struct.packet_id} from {other.name}"
                    )
            claimed.append((struct, pending.range))
        struct.declarations.append(StructDeclaration(pending.range, tuple(fields), pending.manual))

    def blocks(
        self,
        source: Source,
        scope: Scope,
        body: list[ast.stmt],
        name: str,
        range: Range,
        opener: Callable[..., object],
        allowed: tuple[str, ...],
        holds: type[ast.stmt],
        noun: str,
    ) -> Iterator[tuple[ast.stmt, Range, ast.expr | None, ast.stmt]]:
        for statement in without_docstring(body):
            if not isinstance(statement, ast.With):
                yield statement, range, None, statement
                continue
            single = len(statement.items) == 1 and statement.items[0].optional_vars is None
            block = statement.items[0].context_expr if single else None
            if not (isinstance(block, ast.Call) and self.resolve(source, scope, block.func) is opener):
                raise error(source, statement, name, f"is not a with {opener.__name__}(...) block")
            arguments = self.bind(source, block, opener)
            if not arguments or not arguments.keys() <= set(allowed):
                keys = [f"{key}=" for key in allowed]
                raise error(source, block, name, f"a with block takes only {', '.join(keys[:-1])} and {keys[-1]}")
            if any(not isinstance(inner, holds) for inner in statement.body):
                raise error(source, statement, name, f"a with block holds only {noun}")
            within = self.narrow(source, statement, name, self.read_range(source, block, name, arguments), range)
            yield from ((inner, within, arguments.get("when"), statement) for inner in statement.body)

    def number(
        self, source: Source, enum: Enum, members: list[Member], name: str, expression: ast.expr
    ) -> Int | MemberRef | Binary:
        if not isinstance(expression, ast.Name | ast.BinOp):
            return Int(literal(source, expression, int, name))
        offset = None
        if isinstance(expression, ast.BinOp):
            if not (isinstance(expression.op, ast.Sub) and isinstance(expression.left, ast.Name)):
                raise error(source, expression, name, "is not a member minus an integer")
            offset = literal(source, expression.right, int, name)
            expression = expression.left
        if not any(member.name == expression.id for member in members):
            raise error(source, expression, name, f"{expression.id} is not a member declared above it")
        if offset is None:
            return MemberRef(enum, expression.id)
        return Binary("-", MemberRef(enum, expression.id), Int(offset))

    def read_range(self, source: Source, node: ast.expr, name: str, arguments: dict[str, ast.expr]) -> Range:
        bounds: dict[str, int | None] = {"since": None, "until": None}
        for bound in bounds:
            if bound in arguments:
                bounds[bound] = literal(source, arguments[bound], int, name)
                if bounds[bound] not in self.versions:
                    raise error(source, arguments[bound], name, f"{bound} {bounds[bound]} is not a modelled version")
        since, until = bounds["since"], bounds["until"]
        if since is not None and until is not None and since >= until:
            raise error(source, node, name, "has an empty version range")
        return Range(since, until)

    def narrow(self, source: Source, node: ast.stmt, name: str, own: Range, within: Range) -> Range:
        for gate in (Range(own.since, None), Range(None, own.until)):
            if gate != Range(None, None) and (not gate.overlaps(within) or gate.intersect(within) == within):
                raise error(source, node, name, "has a gate its enclosing range already decides")
        return own.intersect(within)

    def tile(self, source: Source, node: ast.stmt, family: Struct | Enum | UnionAlias, range: Range) -> None:
        if not family.declarations:
            return
        previous = family.declarations[-1].range
        if previous.until is None:
            raise error(source, node, family.name, "is declared again after an open declaration")
        if previous.until != range.since:
            raise error(
                source,
                node,
                family.name,
                f"starts at {range.since}, but its previous declaration ends at {previous.until}",
            )

    def bind(
        self,
        source: Source,
        call: ast.Call,
        function: Callable[..., object],
    ) -> dict[str, ast.expr]:
        name = function.__name__
        if any(isinstance(arg, ast.Starred) for arg in call.args) or any(kw.arg is None for kw in call.keywords):
            raise error(source, call, name, "takes its arguments written out")
        names = [kw.arg for kw in call.keywords]
        for kw in call.keywords:
            if names.count(kw.arg) > 1:
                raise error(source, kw, str(kw.arg), "is repeated")
        try:
            bound = inspect.signature(function).bind(*call.args, **{kw.arg: kw.value for kw in call.keywords if kw.arg})
        except TypeError as reason:
            raise error(source, call, name, str(reason)) from None
        return bound.arguments

    def resolve(self, source: Source, scope: Scope, node: ast.expr) -> object:
        if isinstance(node, ast.Name):
            found = scope.lookup(node.id)
        elif isinstance(node, ast.Attribute):
            owner = self.resolve(source, scope, node.value)
            if isinstance(owner, Struct):
                found = self.scopes[owner].names.get(node.attr)
            else:
                found = getattr(owner, node.attr, None) if isinstance(owner, ModuleType) else None
        else:
            raise error(source, node, ast.unparse(node), "is not a name")
        if found is None:
            raise error(source, node, ast.unparse(node), "is not defined")
        return found

    def cases_of(self, source: Source, scope: Scope, operands: list[ast.expr], cereal: bool) -> tuple[Type | None, ...]:
        return tuple(
            None
            if isinstance(operand, ast.Constant) and operand.value is None
            else self.type_of(source, scope, operand, cereal)
            for operand in operands
        )

    def type_of(self, source: Source, scope: Scope, node: ast.expr, cereal: bool = True) -> Type:
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            raise error(source, node, node.value, "string annotations are not allowed")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr):
            operands = [node.right]
            left = node.left
            while isinstance(left, ast.BinOp) and isinstance(left.op, ast.BitOr):
                operands.insert(0, left.right)
                left = left.left
            operands.insert(0, left)
            cases = self.cases_of(source, scope, operands, cereal)
            if len(cases) == 2 and cases[0] is not None and cases[1] is None:
                return Optional(cases[0])
            return Variant(cases)
        if isinstance(node, ast.Subscript):
            container = self.resolve(source, scope, node.value)
            arguments = node.slice.elts if isinstance(node.slice, ast.Tuple) else [node.slice]
            if container is typing.Union and len(arguments) > 1:
                return Variant(self.cases_of(source, scope, arguments, cereal))
            if container is list and len(arguments) == 1:
                return List(self.type_of(source, scope, arguments[0], cereal), Primitive("uvarint32"))
            if container is dict and len(arguments) == 2:
                return Map(
                    self.type_of(source, scope, arguments[0], cereal), self.type_of(source, scope, arguments[1], cereal)
                )
            if container is dsl.array and len(arguments) == 2:
                return Array(
                    self.type_of(source, scope, arguments[0], cereal), literal(source, arguments[1], int, "array")
                )
            if container is dsl.bitset and len(arguments) == 1:
                return Bitset(self.member_of(source, scope, arguments[0]))
            raise error(source, node, ast.unparse(node), "is not a type with these arguments")
        if not isinstance(node, ast.Name | ast.Attribute):
            raise error(source, node, ast.unparse(node), "is not a type")
        target = self.resolve(source, scope, node)
        if not cereal:
            pre_cereal = self.pre_cereal_families.get(target) if isinstance(target, Struct | Enum) else None
            if pre_cereal is None:
                raise error(source, node, ast.unparse(node), "has no cereal=False declaration")
            target = pre_cereal
        if isinstance(target, TypeAliasType | type) and target in PRIMITIVES:
            return Primitive(PRIMITIVES[target])
        if target is uuid.UUID:
            return BuiltinRef(UUID)
        if isinstance(target, Struct):
            return StructRef(target)
        if isinstance(target, Enum):
            return EnumRef(target)
        if isinstance(target, Alias):
            return AliasRef(target)
        if isinstance(target, UnionAlias):
            return self.expand(source, node, target)
        if isinstance(target, Builtin):
            return BuiltinRef(target)
        raise error(source, node, ast.unparse(node), "is not a type")

    def member_of(self, source: Source, scope: Scope, node: ast.expr) -> MemberRef:
        owner = self.resolve(source, scope, node.value) if isinstance(node, ast.Attribute) else None
        if not (
            isinstance(node, ast.Attribute)
            and isinstance(owner, Enum)
            and any(member.name == node.attr for declaration in owner.declarations for member in declaration.members)
        ):
            raise error(source, node, ast.unparse(node), "is not an enum member")
        return MemberRef(owner, node.attr)
