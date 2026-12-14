---
paths:
  - "tests/goldens/**"
  - "tests/test_goldens.py"
  - ".claude/skills/goldens/**"
---

# Goldens

A golden is a case BDS agrees with; the `goldens` skill runs BDS over the cases.

## Case files

- Keep a packet's cases in `tests/goldens/v<protocol>/<id:03>_<snake_name>.json`, `<snake_name>` being the class the folder's module binds at `<id>` without the `Packet` that ends it or comes right before its trailing `V<N>`, in snake case (`level_sound_event_v1`): a JSON array of `{"id", "value", "bytes"}`.
- Name a case's `id` for the state it reaches, in lower_with_under, as the `<state>` of Google's `test_<method_under_test>_<state>` (`every_optional_absent`, `item_use_arm`), unique within its file; a packet's only case names what it holds (`player_spawn`), never `basic`, `default`, `full` or a number.
- Hold every packet live at 2168 in `v2168/`, checked by BDS 1.26.40.8; another protocol's folder holds a packet only when its encoding differs from the neighbour's toward 2168, whatever its codec's number, and never a file identical to the neighbour's.
- Leave a packet out of a folder before 2168 when that build cannot run both its read and its write: a stub, a write of a member its read never fills, a cereal schema the build binds into no packet context, or an id its factory builds nothing for; have the sides it has checked against the DSL statically instead.
- Check `v332/` with BDS 1.9.0.15.
- Check `v340/` with BDS 1.10.0.7.
- Check `v354/` with BDS 1.11.4.2, except for `StartGamePacket` without the final `spawn_v1_villagers` byte. Check that case with 1.11.0.23. Both builds use 26 game rules without `spawnradius`.
- Check `v361/` with BDS 1.12.0.28.
- Check `v389/` with BDS 1.14.32.1.
- Check `v390/` with BDS 1.14.60.5.
- Check `v408/` with BDS 1.16.40.02.
- Check `v419/` with BDS 1.16.101.01.
- Check `v422/` with BDS 1.16.201.03.
- Check `v428/` with BDS 1.16.210.06.
- Check `v431/` with BDS 1.16.221.01.
- Check `v440/` with BDS 1.17.2.01.
- Check `v448/` with BDS 1.17.11.01.
- Check `v465/` with BDS 1.17.34.02.
- Check `v471/` with BDS 1.17.41.01.
- Check `v475/` with BDS 1.18.2.03.
- Check `v486/` with BDS 1.18.12.01.
- Check `v503/` with BDS 1.18.33.02.
- Check `v527/` with BDS 1.19.2.02.
- Check `v534/` with BDS 1.19.11.01.
- Check `v544/` with BDS 1.19.20.02.
- Check `v554/` with BDS 1.19.31.01.
- Check `v560/` with BDS 1.19.52.01.
- Check `v567/` with BDS 1.19.61.01.
- Check `v568/` with BDS 1.19.63.01.
- Check `v575/` with BDS 1.19.73.02.
- Check `v582/` with BDS 1.19.83.01.
- Check `v589/` with BDS 1.20.1.02.
- Check `v594/` with BDS 1.20.15.01.
- Check `v618/` with BDS 1.20.32.03.
- Check `v622/` with BDS 1.20.41.02.
- Check `v630/` with BDS 1.20.51.01.
- Check `v649/` with BDS 1.20.62.03.
- Check `v662/` with BDS 1.20.73.01.
- Check `v671/` with BDS 1.20.81.01.
- Check `v686/` with BDS 1.21.3.01.
- Check `v712/` with BDS 1.21.23.01.
- Check `v729/` with BDS 1.21.31.04.
- Check `v748/` with BDS 1.21.44.01.
- Check `v766/` with BDS 1.21.51.02.
- Check `v776/` with BDS 1.21.62.01.
- Check `v786/` with BDS 1.21.73.01.
- Check `v800/` with BDS 1.21.84.1.
- Check `v819/` with BDS 1.21.95.1.
- Check `v827/` with BDS 1.21.102.1.
- Check `v844/` with BDS 1.21.114.1.
- Check `v859/` with BDS 1.21.123.2.
- Check `v898/` with BDS 1.21.132.3.
- Check `v924/` with BDS 1.26.3.1.
- Check `v944/` with BDS 1.26.14.1.
- Check `v975/` with BDS 1.26.23.1.
- Check `v1001/` with BDS 1.26.36.1.
- Check `v2193/` with BDS 1.26.51.1.
- Check `v2225/` with BDS 1.26.60.6.
- Check `v2259/` with BDS 1.26.70.3.
- Seed a folder's cases from the neighbour's and change only the leaves its encoding change needs; a class that differs only in an enum's members gets no file.
- Keep a seeded case's id unless the encoding change adds or removes the branch or the member it names, such as an optional's side; then rename it to the state it reaches, and never name a leaf's value in it.
- Write `value` exactly as `save` in `tests/conftest.py` returns it, key order included, and `bytes` as the lowercase hex of the library's encoding of `value`; never type `bytes` by hand.
- Keep a case's `value` in the DSL's shape, with an alias bare and a UUID as its canonical string; map it to BDS's JSON only when comparing, through `CaseForm` in `tests/conftest.py`.
- Never load BDS's printed JSON into a packet; compare it with a case only through `CaseForm.matches`.
- Write a byte blob, and a `std::string` that is not valid UTF-8, as a string of lowercase `\xNN` escapes, one per byte, and read any case string made only of them back as those bytes.
- Write a case file as `layout(cases)` from `test_goldens.py`, which puts each flat list on one line, regenerated from the library after every edit.
- Land a case on origin only once a BDS run writes its bytes back unchanged.
- Compare a field declared as one type over another encoded type (`rot_x: int8 = field(type=uint8)`) through its encoded type, as BDS prints it.
- Compare an enum member with the int BDS prints for it through the member's number in our schema.
- Match a case's primitive with a BDS object that has exactly one child equal to it, and a UUID string with BDS's most and least significant halves.
- Match a case's `\xNN` string with BDS's raw-byte string by turning both into bytes.
- Match a case's list of int8 with BDS's raw-byte string by turning the list into bytes as two's complement.
- Match a case's float with BDS's float when they are equal or when the case's value widens to BDS's float32 value.
- Match a case's map with BDS's list of `key`/`value` objects by key, and an empty map with `[]`.
- Match a field with `duplicate` against as many of BDS's printed values as it has copies.
- Match a case's enum int with the name BDS prints for it through the member's encoded name in our schema, in lower case.
- Match a `Literal` member the case leaves out, such as a TextPacket category string, with the BDS member the dump declares in its place by the Literal's constant; a dump field with no name prints nothing.
- Match a case's member that BDS leaves out of its JSON only when the checking build's dump declares no field for it, such as the 924 camera's `actor_locator`, `spline_identifier` and `load_from_json`; only the bytes check those.
- Write a `Color255RGBA` in a case as `#rrggbbaa`, and compare it by turning it into BDS's `[r, g, b, a]` array.
- Write a packed `Color` in a case as `#aarrggbb`, and compare it as the int `mce::Color::toARGB` packs, which BDS prints.
- Write a bitset in a case as `0b` followed by its bits, most significant first.
- Every union arm written as an object starts with `"__class__"`, its DSL class name, and loads as that arm alone.
- Write an NBT value in a case as nbtlib's compact SNBT string, and compare it by the compact SNBT of both sides.
- Write an empty ListTag in a case with element type End.
- Read BDS's printed text with `CaseForm.parse_bedrock`, which keeps an object whose tokens leak as its flat values, and match a case's `0b` bitset with its varint groups there.
- `parse_bedrock` reads an NBT token run, `10, ""` then the entries or the entries after `__[[CTD]]__`, as one nbtlib tag.
- Never change the bytes of a case BDS writes back unchanged; change its value only for a rename, a library type fix or a leaf that breaks a Valid data line.

## Writing cases

- A case tests the encoding, never what a value means.
- Reach every branch that valid data takes in the codecs a folder owns, with as few cases as a unit test would use, each a golden BDS writes back unchanged; read and validation failures and a generated variant switch's no-match path stay outside the measure; the arms of a deprecated member BDS reads as no action stay unreached, reported as the folder's misses; any other valid-path branch no golden reaches is a generator defect.
- A folder owns every codec its packets reach at its protocol, the `Serializer<T, N>` that `_core.encodings[<protocol>]` names for each, whatever its N, and the `Serializer<Exclude<T, &T::member>, N>` a field's `exclude=` calls.
- Report as a folder's misses, too, a branch only data BDS rewrites reaches, such as an empty item written as id -1, and a `GameRule` arm of a type no rule of the build has: BDS writes the rules it registers, by name, drops a rule of type none and aborts on a float given to an int rule.
- Add a case only when it reaches a branch no other case does, and drop one whose branches the others reach.
- Count a packet's branches in its generated codec; a runtime header's branch, such as a multi-byte varint, counts across the suite, so never grow a list or string to reach one.
- Change a case's leaves without changing its branch identity: each optional stays present or absent, each variant arm and gating bool stays, and an empty list stays empty.
- Give a leaf a value other than its type's zero unless its branch needs zero, so a skipped field changes the bytes.
- Give neighbouring leaves of one type different values, so a field read in another's place changes the bytes.
- Keep a list to one element and a string to a few characters unless a branch needs more.
- Give every leaf data BDS accepts (below); when BDS rewrites or refuses a value, fix the schema or add the missing line here with its evidence in the commit body, never retry other values until one passes.
- Never run BDS from a test.
- Compare a BDS run with the `goldens` skill's `compare.py`; run every other step as an inline command and save no other script, not even in a scratchpad or `build/`.

## Valid data

- Read enum bindings, limits, items and blocks from the dump of the build that checks the folder, never from another build's protocol-docs.
- Read a wire constant, such as a TextPacket category string, from the case bytes, never from the dump's `value`, which can differ in case from the wire.
- Pick an enum member the field's dump binds, never a `sentinel()` or `deprecated=True` member, and keep a value inside the field's dump limits: `minimum`, `maximum`, `max_length`, `max_items`, `pattern` and `enum_values`; a field whose dump binds no enum takes any integer of its dump type, whatever enum the DSL types it as.
- Leave a branch the case does not send, a `when=` arm its selector skips or a member a field's `exclude=` leaves out, at the defaults decode leaves there, 0, "" and false; the enum and limit rules above bind only what a case sends.
- Pick an enum member whose value the dump binds to no earlier member; BDS writes back the first member bound to a shared value.
- Name an item by an id the build's own item dump lists, with an aux of 0 for a block item and 0..32767 otherwise, and a stack size of 1..64; name a block by a runtime id its block palette lists, written as the uint32 of the same bits when the palette shows it signed.
- Make a `CraftResultsActionData` craft result an `ItemNameDescriptorData` naming a listed item.
- Give a non-empty item a `user_data_buffer` holding at least its NBT marker and both block lists, `\x00` ten times when they are empty, as `Item::writeUserData` always writes them.
- Write an empty item as id 0; BDS reads an id of -1 as empty too, and writes it back as 0.
- Give every non-empty `InventorySlotPacket` and `InventoryContentPacket` item a net id from 686 to 776; BDS sets its include-net-id flag before writing it.
- Give a recipe ingredient's descriptor only `name`, `tags` or `item_tag`, and an `item_tag` only a registered item carries.
- Give a recipe ingredient before 2168 no `DEFERRED` descriptor and no `DEFAULT` descriptor with id 0; BDS resolves a deferred name to a default or an invalid descriptor, and writes a default id 0 as invalid.
- At 332, 340, 354, 361 and 390, give a multi recipe a registered special recipe UUID. BDS reconstructs the recipe from that UUID. Check the shapeless user-data recipe and both chemistry recipes against the native reader and writer, as BDS regenerates their UUIDs.
- Give a craft results action before 2168 only non-empty results; BDS reads one with an empty result as no action and writes nothing for it.
- Use only `query.any_tag` and `query.all_tags` in the `tag_expression` of a Molang descriptor inside `PlayerAuthInputPacket.item_stack_request`.
- Fill `AvailableActorIdentifiersPacket`'s tag with an `idlist` ListTag of actor entries, each `bid` as `minecraft:` when it has no other id.
- Sort a `CompoundTag`'s keys, as BDS's `std::map` holds them.
- Give a data store compound one key and hold several values in a list: BDS writes the keys of a compound in an order of its own, and a list keeps its order.
- Write a `SemVersion` as `X.Y.Z`; a min engine version, a skin's `geometry_data_min_engine_version` included, as `X.Y.Z` with optional pre-release and build suffixes, never four parts or `*`; a base game version as `X.Y.Z` or `*`, without a pre-release suffix or a fourth part.
- Write JSON BDS parses as jsoncpp's FastWriter prints it: keys sorted, no spaces, a trailing newline (`{}` comes back as `{}\n` in a skin's `geometry_data` and a command output's `data`), numbers in its form (`1000.0` for `1e3`); `form_json` and `json_input` stay as written.
- Fill `StartGamePacket`'s game rules with exactly the list BDS writes, in its order.
- At 361, set `StartGamePacket`'s `spawnradius` rule to 0. BDS writes 0 back for the value 10 from 390.
- At 389, leave `PlayerListPacket` entries' `skin.animation_data` empty. BDS clears the string when copying the entry after reading it.
- At 390, set `StartGamePacket`'s `education_edition_offer` to 0 and `education_features_enabled` to false. BDS reads the two fields in the opposite order from its writer.
- Give `StructureSettings.integrity_seed` a value a float holds exactly.
- List an item-use transaction's actions in ascending `InventorySource` type order.
- Keep `RequestAbilityPacket`'s bool false for `FLOAT` and its float 0.0 for `BOOL`.
- Make `NpcDialoguePacket.action_json` an array of actions BDS accepts.
- Make `SpawnParticleEffectPacket.molang_variables` a JSON array of `{"name", "value"}` variables, each value `{"type": "float", "value": N}` or `{"type": "member_array", "value": [...]}`, each name lowercase letters, digits and `_` with at most one `.`.
- Keep a colour channel in 0..255, an effect duration at 0 or above, and a voxel shape's cell storage at one bit per cell.
- Set an optional BDS derives from an earlier field exactly when BDS writes it: `InventorySource`'s container id for `CONTAINER_INVENTORY`, `NON_IMPLEMENTED_FEATURE_TODO` and, before 407, `UNTRACKED_INTERACTION_UI` and its flags for `WORLD_INTERACTION`; the legacy set item slots when `raw_id < -1 and raw_id & 1 == 0`; a response slot's item stack net id when its amount is not 0; `PlayerAuthInputPacket`'s optionals from their `input_data` bits; `ItemStackResponseInfo`'s containers only on `SUCCESS`; `MapItemTrackedActor`'s entity id only for `ENTITY` and block position only for `BLOCK_ENTITY`.
- Send `NetworkStackLatencyPacket.create_time` as 0; BDS reads it in milliseconds and writes it in nanoseconds.
- Before 2168, set an ability layer's `abilities_set` bit 13, 14 or 19 whenever it carries a non-zero fly, walk or vertical fly speed; BDS drops a speed whose bit is clear.
- Give a case only enum members and flag bits its build has, such as no `molang_version` 13 before 827 and no `abilities_set` bit 19 before 776; BDS rewrites a member it lacks and clears a bit it lacks.
- Keep a `MapItemTrackedActor` block position's y at 0 before 944; BDS reads it as a varint and writes it as an unsigned varint.
- Set `ClientboundMapItemDataPacket.map_id` to `map_ids[0]` when the creation flag is set; BDS holds both in one vector.
- Keep `StructureBlockUpdatePacket.is_waterlogged` false before 2168; BDS writes it from a settings flag its read clears.
- Keep `StartGamePacket`'s `override_force_experimental_gameplay_flag` false before 2168; BDS writes back only whether a server holds one, and a server never does.
- Keep `StartGamePacket`'s `is_hardcore` false at 671; BDS writes it only behind a feature toggle a server leaves off.
- Give `LevelChunkPacket.sub_chunks_count` a finite count at 465. BDS 1.17.34.02 writes the 471 unlimited marker back as 32.
- Give an `ItemStackRequestData` before 2168 a negative odd `client_request_id`; BDS reads nothing after any other id.
- Leave actions `PLACE_IN_ITEM_CONTAINER_DEPRECATED` and `TAKE_FROM_ITEM_CONTAINER_DEPRECATED`, and `TEST` at 776, out of an `ItemStackRequestData` from 712 to 2168; BDS reads their type byte as no action and writes nothing for it.
- Check `AddPlayerPacket` at 332, 340, 354, 361, 390 and 486, `AddActorPacket` at 332, 340, 354 and 390, and `AddItemActorPacket` at 332, 340 and 354, against the native reader and writer. The reader fills unpacked metadata. The writer needs live actor data for `packAll`.
- At 527, use `Abilities`-backed bits and `unique_id` `-1` for `AddPlayerPacket.adventure_settings`. BDS retains the `Abilities` bits on read and rebuilds the packet with `ActorUniqueID::INVALID_ID` on write.

## Login and handshake

- Set `LoginPacket.client_network_version` to 2168: BDS parses the connection request only at its own protocol, and writing back an unparsed one crashes it.
- Frame a connection request as two parts, each behind a `uint32` little-endian length: the authentication JSON `{"AuthenticationType":N,"Token":"..."}` plus a newline, with no `Certificate`, then the client data JWT.
- Keep a `LoginPacket` connection request well-formed: `AuthenticationType` 0 or 2, a known `DeviceOS`, skin sizes up to 0xFFF, a `DeviceId` under 45 characters, a `ThirdPartyName` up to 48, an `AnimatedImageData` `Type` of 1 to 3, and known `PieceType` names.
- Write a JWT as three base64url segments: the header `{"alg":"ES384","x5u":<key>}`, the claims and a signature; the server-to-client handshake's claims are `{"salt":<base64 of 16 bytes>}`.
