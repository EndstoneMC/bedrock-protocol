import pytest

import bedrock_protocol as bp
from bedrock_protocol import (
    v282,
    v291,
    v313,
    v332,
    v340,
    v354,
    v361,
    v388,
    v389,
    v390,
    v407,
    v408,
    v419,
    v422,
    v428,
    v431,
    v440,
    v448,
    v465,
    v471,
    v475,
    v486,
    v503,
    v527,
    v534,
    v544,
    v554,
    v557,
    v560,
    v567,
    v568,
    v575,
    v582,
    v589,
    v594,
    v618,
    v622,
    v630,
    v649,
    v662,
    v671,
    v685,
    v686,
    v712,
    v729,
    v776,
    v844,
    v859,
    v898,
    v975,
    v1001,
    v2168,
    v2225,
)


def test_a_snapshot_packet_resolves_to_the_type_of_its_first_bound_version():
    assert v975.packets[74] is v776.BossEventPacket


def test_a_packet_unchanged_since_1001_resolves_to_that_type_at_2168():
    assert v2168.packets[74] is v1001.BossEventPacket


def test_a_packet_never_redeclared_resolves_to_one_type_across_versions():
    assert v975.packets[1] is bp.LoginPacket


@pytest.mark.parametrize("version", [v729, v844], ids=lambda module: module.__name__)
def test_a_packet_whose_forms_differ_only_in_an_enums_members_resolves_to_one_class(version):
    packet = bp.PacketViolationWarningPacket
    assert version.packets[packet.ID] is packet


@pytest.mark.parametrize("version", [v729, v1001], ids=lambda module: module.__name__)
def test_a_packet_whose_enum_changes_its_numbers_resolves_to_one_class(version):
    packet = bp.SetLastHurtByPacket
    assert version.packets[packet.ID] is packet


def test_protocol_282_matches_the_bds_factory():
    assert v282.packets.keys() == set(range(1, 116)) - {16}


def test_protocol_291_matches_the_bds_factory():
    assert v291.packets.keys() == set(range(1, 118)) - {16, 116}


def test_protocol_313_matches_the_bds_factory():
    assert v313.packets.keys() == set(range(1, 123)) - {16, 116}


def test_sound_uses_one_byte_at_120_before_the_new_packet_at_123():
    assert v313.packets[120] is v332.packets[120]
    assert v332.packets[123] is v332.LevelSoundEventPacket


def test_protocol_332_matches_the_bds_factory():
    assert v332.packets.keys() == set(range(1, 124)) - {16, 116}


def test_packet_95_changes_from_ws_connect_to_automation_client_connect_at_340():
    assert v332.packets[95] is v282.WSConnectPacket
    assert v340.packets[95] is bp.AutomationClientConnectPacket


def test_protocol_340_matches_the_bds_factory():
    assert v340.packets.keys() == set(range(1, 126)) - {16, 116}


def test_protocol_354_matches_the_bds_factory():
    assert v354.packets.keys() == set(range(1, 128)) - {16, 116}


@pytest.mark.parametrize(
    ("before", "after"),
    [
        pytest.param(124, 125, id="lectern-update"),
        pytest.param(125, 126, id="video-stream-connect"),
        pytest.param(126, 131, id="map-create-locked-copy"),
        pytest.param(127, 130, id="on-screen-texture-animation"),
    ],
)
def test_a_packet_moving_at_361_keeps_the_id_of_its_edition(before, after):
    earlier = v354.packets[before]
    later = v361.packets[after]
    assert earlier.__name__ == later.__name__ + "V1"
    assert before == earlier.ID
    assert after == later.ID
    assert v361.packets[before] is not earlier


def test_protocol_361_matches_the_bds_factory():
    assert v361.packets.keys() == set(range(1, 137)) - {16, 116}


def test_protocol_407_rejects_the_retired_owner_of_packet_23():
    packet = bp.PacketViolationWarningPacket(violating_packet_id=bp.MinecraftPacketIds.EXPLODE)
    with pytest.raises(bp.EncodeError, match=r"^PacketViolationWarningPacket\.violating_packet_id: unknown value$"):
        v407.encode(packet)
    packet.violating_packet_id = bp.MinecraftPacketIds.TICK_SYNC
    assert v407.decode(type(packet), v407.encode(packet)) == packet


def test_packet_23_changes_from_explode_to_tick_sync_at_388():
    assert v361.packets[23] is v282.ExplodePacket
    assert v388.packets[23] is v388.TickSyncPacket


@pytest.mark.parametrize("version", [v388, v389, v390], ids=["v388", "v389", "v390"])
def test_pre_nether_update_protocols_match_the_bds_factory(version):
    assert version.packets.keys() == set(range(1, 145)) - {16, 116}


@pytest.mark.parametrize("version", [v407, v408], ids=["v407", "v408"])
def test_nether_update_protocols_match_the_bds_factory(version):
    gaps = {16, 116, 126}
    assert version.packets.keys() == set(range(1, 157)) - gaps


def test_protocol_419_matches_the_bds_factory():
    gaps = {16, 37, 116, 126, 134}
    assert v419.packets.keys() == set(range(1, 163)) - gaps


@pytest.mark.parametrize(
    ("version", "packet_id", "body"),
    [
        pytest.param(v407, 126, "0004fc01106d616c666f726d6564207061636b6574", id="v407-video-stream"),
        pytest.param(v408, 126, "0004fc01106d616c666f726d6564207061636b6574", id="v408-video-stream"),
        pytest.param(v419, 37, "00044a106d616c666f726d6564207061636b6574", id="v419-actor-fall"),
        pytest.param(v419, 134, "00048c02106d616c666f726d6564207061636b6574", id="v419-block-properties"),
    ],
)
def test_packet_violation_warning_keeps_retired_packet_ids(version, packet_id, body):
    raw = bytes.fromhex(body)
    warning = version.decode(version.packets[156], raw)
    assert int(warning.violating_packet_id) == packet_id
    assert version.encode(warning) == raw
    assert packet_id not in version.packets


def test_protocol_422_matches_the_bds_factory():
    gaps = {16, 37, 116, 126, 134}
    assert v422.packets.keys() == set(range(1, 164)) - gaps


@pytest.mark.parametrize("version", [v428, v431], ids=lambda module: module.__name__)
def test_the_old_packet_registry_matches_the_bds_factory(version):
    gaps = {16, 37, 116, 126, 134}
    assert version.packets.keys() == set(range(1, 165)) - gaps


def test_protocol_440_matches_the_bds_packet_factory():
    gaps = {16, 37, 116, 126, 134}
    assert v440.packets.keys() == set(range(1, 168)) - gaps


def test_protocol_448_matches_the_bds_packet_factory():
    gaps = {16, 37, 116, 126, 134}
    assert v448.packets.keys() == set(range(1, 170)) - gaps


def test_protocol_465_matches_the_bds_packet_factory():
    gaps = {16, 37, 116, 126, 134}
    assert v465.packets.keys() == set(range(1, 173)) - gaps


@pytest.mark.parametrize("version", [v471, v475], ids=lambda module: module.__name__)
def test_the_old_packet_registry_matches_the_bds_packet_factory(version):
    gaps = {16, 37, 116, 126, 134, 173}
    assert version.packets.keys() == set(range(1, 176)) - gaps


@pytest.mark.parametrize(
    "packet_id",
    [
        bp.MinecraftPacketIds.SYNC_ACTOR_PROPERTY,
        bp.MinecraftPacketIds.ADD_VOLUME_ENTITY_PACKET,
        bp.MinecraftPacketIds.REMOVE_VOLUME_ENTITY_PACKET,
    ],
)
def test_protocol_431_does_not_encode_packet_ids_added_in_440(packet_id):
    packet = bp.PacketViolationWarningPacket(violating_packet_id=packet_id)
    with pytest.raises(bp.EncodeError, match=r"^PacketViolationWarningPacket\.violating_packet_id: unknown value$"):
        v431.encode(packet)
    assert v440.decode(type(packet), v440.encode(packet)) == packet


@pytest.mark.parametrize(
    "packet_id",
    [bp.MinecraftPacketIds.SIMULATION_TYPE_PACKET, bp.MinecraftPacketIds.NPC_DIALOGUE_PACKET],
)
def test_protocol_440_does_not_encode_packet_ids_added_in_448(packet_id):
    packet = bp.PacketViolationWarningPacket(violating_packet_id=packet_id)
    with pytest.raises(bp.EncodeError, match=r"^PacketViolationWarningPacket\.violating_packet_id: unknown value$"):
        v440.encode(packet)
    assert v448.decode(type(packet), v448.encode(packet)) == packet


@pytest.mark.parametrize(
    "packet_id",
    [
        bp.MinecraftPacketIds.EDU_URI_RESOURCE_PACKET,
        bp.MinecraftPacketIds.CREATE_PHOTO_PACKET,
        bp.MinecraftPacketIds.UPDATE_SUB_CHUNK_BLOCKS,
    ],
)
def test_protocol_448_does_not_encode_packet_ids_added_in_465(packet_id):
    packet = bp.PacketViolationWarningPacket(violating_packet_id=packet_id)
    with pytest.raises(bp.EncodeError, match=r"^PacketViolationWarningPacket\.violating_packet_id: unknown value$"):
        v448.encode(packet)
    assert v465.decode(type(packet), v465.encode(packet)) == packet


@pytest.mark.parametrize(
    "packet_id",
    [
        bp.MinecraftPacketIds.SUB_CHUNK_PACKET,
        bp.MinecraftPacketIds.SUB_CHUNK_REQUEST_PACKET,
    ],
)
def test_protocol_465_does_not_encode_packet_ids_added_in_471(packet_id):
    packet = bp.PacketViolationWarningPacket(violating_packet_id=packet_id)
    with pytest.raises(bp.EncodeError, match=r"^PacketViolationWarningPacket\.violating_packet_id: unknown value$"):
        v465.encode(packet)
    assert v471.decode(type(packet), v471.encode(packet)) == packet


@pytest.mark.parametrize(
    "packet_id",
    [
        bp.MinecraftPacketIds.PLAYER_START_ITEM_COOLDOWN,
        bp.MinecraftPacketIds.SCRIPT_MESSAGE_PACKET,
        bp.MinecraftPacketIds.CODE_BUILDER_SOURCE_PACKET,
    ],
)
def test_protocol_475_does_not_encode_packet_ids_added_in_486(packet_id):
    packet = bp.PacketViolationWarningPacket(violating_packet_id=packet_id)
    with pytest.raises(bp.EncodeError, match=r"^PacketViolationWarningPacket\.violating_packet_id: unknown value$"):
        v475.encode(packet)
    assert v486.decode(type(packet), v486.encode(packet)) == packet


@pytest.mark.parametrize(
    ("version", "end_id"),
    [
        pytest.param(v282, 116, id="v282"),
        pytest.param(v291, 118, id="v291"),
        pytest.param(v313, 123, id="v313"),
        pytest.param(v332, 124, id="v332"),
        pytest.param(v340, 126, id="v340"),
        pytest.param(v354, 128, id="v354"),
        pytest.param(v361, 137, id="v361"),
        pytest.param(v388, 145, id="v388"),
        pytest.param(v389, 145, id="v389"),
        pytest.param(v390, 145, id="v390"),
        pytest.param(v407, 157, id="v407"),
        pytest.param(v408, 157, id="v408"),
        pytest.param(v419, 163, id="v419"),
        pytest.param(v422, 164, id="v422"),
        pytest.param(v428, 165, id="v428"),
        pytest.param(v431, 165, id="v431"),
        pytest.param(v440, 168, id="v440"),
        pytest.param(v448, 170, id="v448"),
        pytest.param(v465, 173, id="v465"),
        pytest.param(v471, 176, id="v471"),
        pytest.param(v475, 176, id="v475"),
        pytest.param(v486, 179, id="v486"),
        pytest.param(v503, 183, id="v503"),
        pytest.param(v527, 187, id="v527"),
        pytest.param(v534, 191, id="v534"),
        pytest.param(v544, 192, id="v544"),
        pytest.param(v554, 196, id="v554"),
        pytest.param(v557, 196, id="v557"),
        pytest.param(v560, 197, id="v560"),
        pytest.param(v567, 198, id="v567"),
        pytest.param(v568, 198, id="v568"),
        pytest.param(v575, 301, id="v575"),
        pytest.param(v582, 304, id="v582"),
        pytest.param(v589, 304, id="v589"),
        pytest.param(v594, 305, id="v594"),
        pytest.param(v618, 306, id="v618"),
        pytest.param(v622, 306, id="v622"),
        pytest.param(v630, 308, id="v630"),
        pytest.param(v649, 309, id="v649"),
        pytest.param(v662, 309, id="v662"),
        pytest.param(v671, 309, id="v671"),
        pytest.param(v685, 310, id="v685"),
        pytest.param(v686, 311, id="v686"),
        pytest.param(v712, 316, id="v712"),
        pytest.param(v844, 330, id="v844"),
        pytest.param(v859, 332, id="v859"),
        pytest.param(v898, 333, id="v898"),
        pytest.param(v975, 348, id="v975"),
        pytest.param(v1001, 351, id="v1001"),
        pytest.param(v2225, 361, id="v2225"),
    ],
)
def test_the_highest_packet_id_sits_just_below_the_end_marker(version, end_id):
    assert max(version.packets) == end_id - 1
