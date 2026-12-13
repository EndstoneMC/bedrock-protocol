"""The schema language, where every version range is `[since, until)`.

A field named after a Python keyword carries one trailing underscore, which the compiler drops (`pass_`).
"""

import enum
from collections.abc import Callable
from typing import Any


def value(
    v: int | None = None,
    name: str | None = None,
    /,
    *,
    cpp_name: str | None = None,
    since: int | None = None,
    until: int | None = None,
    deprecated: bool = False,
    synonym: bool = False,
    default: bool = False,
) -> Any:
    """Spell a member a pair cannot: gated, `cpp_name`, deprecated, synonym or default.

    No `v` numbers it as `auto()` does.
    """
    return 0 if v is None else v


def sentinel() -> Any:
    """Number a member as `auto()` does, for the schema to read but never to generate."""
    return 0


class auto(enum.auto):
    """`enum.auto` that can also mark its member deprecated."""

    def __init__(self, *, deprecated: bool = False) -> None:
        super().__init__()


def field(
    *,
    type: Any = None,
    since: int | None = None,
    until: int | None = None,
    when: Any = None,
    endian: str | None = None,
    prefix: Any = None,
    count: Any = None,
    cereal: bool = True,
    duplicate: Any = None,
    trailing: bool = False,
    exclude: str | None = None,
    args: Any = None,
) -> Any:
    """Mark a struct field: an encoding override, a version gate, a condition or a manual codec's argument."""
    return None


def type(*, since: int | None = None, until: int | None = None, cereal: bool = True) -> Any:
    """Gate a struct or enum by protocol version as a class decorator, or union aliases as a with block."""
    return lambda cls: cls


def packet(*, id: int, since: int | None = None, until: int | None = None) -> Callable[[Any], Any]:
    """Class decorator: a struct that is the packet with this id."""
    return lambda cls: cls


def builtin[T](cls: T) -> T:
    """Class decorator: a hand-written type whose `Serializer` the compiler calls."""
    return cls


def manual[T](cls: T) -> T:
    """Class decorator: a struct whose model the compiler generates and whose codec each runtime hand-writes."""
    return cls


class bitset:
    """`bitset[E.M]` is a `std::bitset` as wide as the enum member `E.M`, written as a base-128 dump."""


class array:
    """`array[T, N]` is a `std::array` of N elements with no length prefix."""


type varint32 = int
type varint64 = int
type uvarint32 = int
type uvarint64 = int
type int8 = int
type int16 = int
type int32 = int
type int64 = int
type uint8 = int
type uint16 = int
type uint32 = int
type uint64 = int
type double = float
