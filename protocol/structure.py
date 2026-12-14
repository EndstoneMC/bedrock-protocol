"""Packets and types relating to structures and game tests."""

from enum import IntEnum

from protocol import field, packet, sentinel, type, uint8, uint32, uvarint32, value, varint32
from protocol.actor import ActorUniqueID
from protocol.block import StructureBlockType
from protocol.common import BlockPos, Vec3
from protocol.nbt import CompoundTag
from protocol.network import NetworkBlockPosition
from protocol.text import RedactableString

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


type RandomSeed = uint32


class StructureRedstoneSaveMode(IntEnum, uint8):
    SAVES_TO_MEMORY = 0
    SAVES_TO_DISK = 1


class Rotation(IntEnum, uint8):
    NONE = 0
    ROTATE_90 = 1
    ROTATE_180 = 2
    ROTATE_270 = 3
    with value(since=729):
        CLOCKWISE_90 = value(1, synonym=True)
        CLOCKWISE_180 = value(2, synonym=True)
        COUNTER_CLOCKWISE_90 = value(3, synonym=True)
    TOTAL = sentinel()


class Mirror(IntEnum, uint8):
    NONE = 0
    X = 1
    Z = 2
    XZ = value(3, cpp_name="XZ")


@type(since=440)
class AnimationMode(IntEnum, uint8):
    NONE = 0
    LAYERS = 1
    BLOCKS = 2


@type(until=361)
class LegacyStructureSettings:
    integrity_value: float
    integrity_seed: RandomSeed = field(type=uvarint32)
    mirror: Mirror = field(type=uvarint32)
    rotation: Rotation = field(type=uvarint32)
    ignore_entities: bool = field(until=340)
    ignore_structure_blocks: bool
    min: BlockPos
    max: BlockPos


@type(since=361)
class StructureSettings:
    palette_name: str
    ignore_entities: bool
    ignore_blocks: bool
    allow_non_ticking_player_and_ticking_area_chunks: bool = field(since=503)
    with field(until=944):
        structure_size: NetworkBlockPosition
        structure_offset: NetworkBlockPosition
    with field(since=944):
        structure_size: BlockPos
        structure_offset: BlockPos
    last_touched_by_player: ActorUniqueID
    rotation: Rotation
    mirror: Mirror
    with field(since=440):
        animation_mode: AnimationMode
        animation_seconds: float
    integrity_value: float
    integrity_seed: RandomSeed
    pivot: Vec3 = field(since=388)


@type(until=361)
class StructureEditorData:
    structure_name: str
    data_field: str
    structure_offset: NetworkBlockPosition
    structure_size: NetworkBlockPosition
    ignore_entities: bool
    ignore_blocks: bool
    include_players: bool
    show_air: bool
    settings: LegacyStructureSettings


@type(since=361, until=2168)
class StructureEditorData:
    structure_name: str = field(until=776)
    structure_name: RedactableString = field(since=776)
    data_field: str
    include_players: bool
    show_bounding_box: bool
    type: StructureBlockType
    settings: StructureSettings
    redstone_save_mode: StructureRedstoneSaveMode = field(type=varint32, since=388)


@type(since=2168)
class StructureEditorData:
    structure_name: RedactableString
    data_field: str
    include_players: bool
    show_bounding_box: bool
    type: StructureBlockType
    settings: StructureSettings
    redstone_save_mode: StructureRedstoneSaveMode


@packet(id=90, until=361)
class StructureBlockUpdatePacket:
    block_pos: NetworkBlockPosition
    type: StructureBlockType = field(type=uvarint32)
    data: StructureEditorData
    show_bounding_box: bool
    trigger: bool


@packet(id=90, since=361)
class StructureBlockUpdatePacket:
    block_pos: NetworkBlockPosition = field(until=944)
    block_pos: BlockPos = field(since=944)
    data: StructureEditorData
    trigger: bool
    is_waterlogged: bool = field(since=554)
    keep_structure_void: bool = field(since=2259)


@packet(id=179, since=503)
class TickingAreasLoadStatusPacket:
    waiting_for_preload: bool


@packet(id=314, since=712)
class CurrentStructureFeaturePacket:
    current_structure_feature: str


class StructureTemplateRequestOperation(IntEnum, uint8):
    NONE = 0
    EXPORT_FROM_SAVE_MODE = 1
    EXPORT_FROM_LOAD_MODE = 2
    QUERY_SAVED_STRUCTURE = 3
    IMPORT = value(4, until=712)


@packet(id=132, since=361)
class StructureTemplateDataRequestPacket:
    structure_name: str
    structure_block_pos: NetworkBlockPosition = field(until=944)
    structure_block_pos: BlockPos = field(since=944)
    structure_settings: StructureSettings
    request_operation: StructureTemplateRequestOperation


class StructureTemplateResponseType(IntEnum, uint8):
    NONE = 0
    EXPORT = 1
    QUERY = 2
    IMPORT = value(3, until=712)


@packet(id=133, since=361)
class StructureTemplateDataResponsePacket:
    structure_name: str
    structure_tag: CompoundTag | None
    response_type: StructureTemplateResponseType = field(since=388)


@packet(id=313, since=712)
class JigsawStructureDataPacket:
    jigsaw_structure_data_tag: CompoundTag


@type(since=544)
class FeatureRegistry:
    class FeatureBinaryJsonFormat:
        feature_name: str
        binary_json_output: str


@packet(id=191, since=544)
class FeatureRegistryPacket:
    features_data: list[FeatureRegistry.FeatureBinaryJsonFormat]


@packet(id=195, since=554)
class GameTestResultsPacket:
    succeeded: bool
    error: str
    test_name: str


@packet(id=194, since=554)
class GameTestRequestPacket:
    max_tests_per_batch: varint32
    repeat_count: varint32
    rotation: Rotation
    stop_on_failure: bool
    test_pos: BlockPos
    tests_per_row: varint32
    test_name: str
