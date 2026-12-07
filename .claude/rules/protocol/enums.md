---
paths:
  - "protocol/**"
---

# Enums

## Spelling

- Spell members PEP 8 UPPER_CASE, converted from BDS's spelling (`JsonUI_ControlTree_PopulateTTS` becomes `JSON_UI_CONTROL_TREE_POPULATE_TTS`).
- Record BDS's spelling in the DSL, never the encoding's.
- Pair a member with BDS's spelling only where it differs from the member's name with its underscores dropped by more than case: a kept separator (`IN_QUAD = 2, "in_quad"`) or an added prefix (`HIGH_PANTS = 8, "persona_high_pants"`); `DOWNLOADING_FINISHED = 3` takes none.
- Keep BDS's spelling as the pair of a member renamed away from it.
- Write a gated member's pair as `value(N, "X", since=, until=)`, and as a plain pair (`X = N, "Name"`) inside a `with value(...)` block; `value(N, "X")` is an error unless it carries its own gate, `cpp_name=`, `deprecated=True`, `synonym=True` or `default=True`.
- Never mangle a member to match the encoding (`DOWNLOADINGFINISHED`).

## Values

- Give a real member an explicit int literal.
- Use `auto()` (previous + 1) only for a count every era's dump holding its enum binds, or a run that shifts behind a gate, and check that the line above holds the right value.
- Write `sentinel()`, one ungated line, for a count or end marker the header declares that any era's dump holding its enum does not bind (by name if name-coded, else by value).
- Write a pointer, a member that stands for another (a count's last value, the current version), as an expression over that member (`LATEST = COUNT - 1`, `CURRENT = EDITOR_ACHIEVEMENTS`), never as a literal.
- Mark the member a field starts at with `default=True` (`LATEST = value(COUNT - 1, default=True)`), on one ungated member of a declaration that has no member at 0 and that a field codes by name; every other enum field starts at 0.
- Mark the member bedrock-headers declares second of two that share a number at one version, where neither is a pointer, with `value(N, synonym=True)` (`HUMANOID_COUNT = value(4, synonym=True)`).
- Mark a member bedrock-headers names deprecated with `deprecated=True`: `value(N, deprecated=True)`, or `auto(deprecated=True)` imported from `protocol` in auto position; bpc keeps it, marked deprecated.
- Leave any other member the dump does not bind as declared, and report it.

## Underlying type

- Derive every enum from `IntEnum`, with the underlying type as the second base, taken from bedrock-headers (`class MemoryCategory(IntEnum, uint8)`), and spell it even when the header's is `int` (`int32`).
- Give every redeclaration of an enum one underlying type: the narrow one where BDS narrows it, and a signed one where a member is negative.
- An enum field goes out as its underlying type at one byte and as a varint of the same signedness above it (`int16` and `int32` as `varint32`, `uint16` and `uint32` as `uvarint32`). Spell `field(type=)` only where the encoding differs: `str` (name-coded), a fixed width (`field(type=int32)` on an `int32` enum), another varint, the other signedness (`field(type=uint8)` on an `int8` enum), or `endian="big"`.

## Placeholders

- Placeholder an enum with its real name, its underlying type and only the members you have, marked `# TODO: enumerator stub`; never with the bare primitive.

## Across versions

- Gate a member arriving or leaving with `value(N, since=)` or `value(N, until=)`, and a run of two or more consecutive members that share one gate with one `with value(since=, until=):` block; an enum holding such a block writes every gate as a block, a lone member included. A block never nests in another, and a member in it that narrows the gate keeps its own `value(N, since=)` or `value(N, until=)`.
- Declare a moved member once per value, over disjoint ranges (`RECORD_LAVA_CHICKEN` is 561 over `[819, 827)` and 562 from 827); move a run of consecutive members that move at one version as a `with value(until=N):` block directly followed by a `with value(since=N):` block with the same names in the same order.
- Redeclare an enum over adjacent ranges only for a wholesale renumbering.
- Gate an appended value with `value(N, since=)` and let the trailing count (`auto()` or `sentinel()`) follow it.
- Gate a removed value with `value(N, until=)` and make every member after it `auto()`; an insertion and a removal in one span can cancel, so redeclare only when that fails.
- For a rename, take the new spelling at every era and declare the member once per value; a C++ name and an encoded name each belong to one member across every era, the `cereal=False` sibling included.
- Treat an `_OBSOLETE` or `_DEPRECATED` suffix BDS adds to or drops from a member of an enum no field codes by name as a rename: one member, under the newest spelling, numbered alike at every era.
- A pointer, a member whose newest declaration names another member, takes at every version it is live the number of a live member that is neither a pointer nor a sentinel; two pointers live at one version share a number there only if they share a value.
- Treat any change to a name-coded member's spelling as an encoding change.
- Add a value that only gained a name, with no other member moved, ungated once bedrock-headers confirms it existed, and carry the sentinel with it.
- Never read a wholesale respelling as a rename until the header confirms it; the dumper may have changed what it emits.

## Sentinels and gaps

- Check both sentinel sums every time: the sentinel's change equals added minus removed, and the sentinel equals the last named member plus one.
- Where the sum shows enumerators the dump does not bind, declare each from bedrock-headers and report it.
- The dump lists only bound enumerators; never assume it lists them all.
- Sort a value the dump has and the DSL lacks by the field's encoding: an alias on a numeric field is noise, a member of a name-coded enum is a decode hole to report.
- Date an enum that sizes a `std::bitset` from the bitset's instantiation in the binary; on arithmetic the binary outranks the changelog.
- Check a bound value in the header before gating it; the dump can bind a wrong value.
- Sweep ungated enums on their own: an ungated enum claims its current members and sentinel since protocol 0.
- Check every ungated enum's sentinel sum at the target, not only at head.
