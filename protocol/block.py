"""Packets and types relating to blocks, block actors and level events."""

from enum import IntEnum

from protocol import (
    field,
    int32,
    packet,
    sentinel,
    type,
    uint8,
    uint16,
    uint32,
    uvarint32,
    uvarint64,
    varint32,
    varint64,
)
from protocol.actor import ActorUniqueID
from protocol.common import BlockPos, BlockRuntimeId, DimensionType, Vec3
from protocol.nbt import CompoundTag, CompoundTagData
from protocol.network import NetworkBlockPosition

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


@packet(id=23, until=388)
class ExplodePacket:
    pos: Vec3
    radius_times_32: varint64
    block_offsets: list[BlockPos]


@packet(id=141, since=388)
class AnvilDamagePacket:
    damage: int32 = field(type=uint8, until=2168)
    position: NetworkBlockPosition = field(until=944)
    position: BlockPos = field(since=944)


@packet(id=134, since=361, until=419)
class UpdateBlockPropertiesPacket:
    properties: CompoundTag


@packet(id=21)
class UpdateBlockPacket:
    pos: NetworkBlockPosition = field(until=944)
    pos: BlockPos = field(since=944)
    runtime_id: BlockRuntimeId
    update_flags: uint8 = field(type=uvarint32)
    layer: uvarint32


@packet(id=26)
class BlockEventPacket:
    pos: NetworkBlockPosition = field(until=944)
    pos: BlockPos = field(since=944)
    b0: varint32
    b1: varint32


@packet(id=34)
class BlockPickRequestPacket:
    pos: BlockPos
    with_data: bool
    max_slots: uint8


@packet(id=56)
class BlockActorDataPacket:
    pos: NetworkBlockPosition = field(until=944)
    pos: BlockPos = field(since=944)
    data: CompoundTag


class ActorBlockSyncMessage:
    class MessageId(IntEnum, uint32):
        NONE = 0
        CREATE = 1
        DESTROY = 2


@packet(id=110)
class UpdateBlockSyncedPacket:
    pos: NetworkBlockPosition = field(until=944)
    pos: BlockPos = field(since=944)
    runtime_id: BlockRuntimeId
    update_flags: uint8 = field(type=uvarint32)
    layer: uvarint32
    entity_unique_id: ActorUniqueID = field(type=uvarint64)
    message: ActorBlockSyncMessage.MessageId = field(type=uvarint64)


@packet(id=124, since=340, until=361)
class LecternUpdatePacketV1:
    page: int32 = field(type=uint8)
    total_pages: int32 = field(type=uint8, since=354)
    pos: NetworkBlockPosition
    drop_book: bool


@packet(id=125, since=361)
class LecternUpdatePacket:
    page: int32 = field(type=uint8)
    total_pages: int32 = field(type=uint8)
    pos: NetworkBlockPosition = field(until=944)
    pos: BlockPos = field(since=944)
    drop_book: bool = field(until=662)


@packet(id=303, since=582)
class OpenSignPacket:
    pos: NetworkBlockPosition = field(until=944)
    pos: BlockPos = field(since=944)
    is_front_side: bool


@type(since=465)
class UpdateSubChunkNetworkBlockInfo:
    pos: NetworkBlockPosition = field(until=944)
    pos: BlockPos = field(since=944)
    runtime_id: BlockRuntimeId
    update_flags: uint8 = field(type=uvarint32)
    entity_unique_id: ActorUniqueID = field(type=uvarint64)
    message: ActorBlockSyncMessage.MessageId


@type(since=465)
class UpdateSubChunkBlocksChangedInfo:
    standards: list[UpdateSubChunkNetworkBlockInfo]
    extras: list[UpdateSubChunkNetworkBlockInfo]


@packet(id=172, since=465)
class UpdateSubChunkBlocksPacket:
    sub_chunk_block_position: NetworkBlockPosition = field(until=944)
    sub_chunk_block_position: BlockPos = field(since=944)
    blocks_changed: UpdateSubChunkBlocksChangedInfo


@packet(id=25)
class LevelEventPacket:
    event_id: varint32
    pos: Vec3
    data: varint32


@packet(id=124, since=361)
class LevelEventGenericPacket:
    event_id: varint32
    data: CompoundTagData


@packet(id=118, since=313)
class SpawnParticleEffectPacket:
    vanilla_dimension_id: uint8
    actor_id: ActorUniqueID = field(since=332)
    pos: Vec3
    effect_name: str
    molang_variables: str | None = field(since=503)


type EntityNetId = uvarint32


class BlockEntry:
    name: str
    properties: CompoundTag


@type(since=2168)
class ServerBlockProperty:
    name: str
    tag: CompoundTag


class StructureBlockType(IntEnum, int32):
    DATA = 0
    SAVE = 1
    LOAD = 2
    CORNER = 3
    INVALID = 4
    EXPORT = 5
    COUNT = sentinel()


class CommandBlockMode(IntEnum, uint16):
    NORMAL = 0
    REPEATING = 1
    CHAIN = 2


class LabTableReactionType(IntEnum, uint8):
    NONE = 0
    ICE_BOMB = 1
    BLEACH = 2
    ELEPHANT_TOOTHPASTE = 3
    FERTILIZER = 4
    HEAT_BLOCK = 5
    MAGNESIUM_SALTS = 6
    MISC_FIRE = 7
    MISC_EXPLOSION = 8
    MISC_LAVA = 9
    MISC_MYSTICAL = 10
    MISC_SMOKE = 11
    MISC_LARGE_SMOKE = 12


@packet(id=109)
class LabTablePacket:
    class Type(IntEnum, uint8):
        START_COMBINE = 0
        START_REACTION = 1
        RESET = 2

    type: Type
    pos: BlockPos
    reaction: LabTableReactionType


@packet(id=167, since=440, until=2259)
class RemoveVolumeEntityPacket:
    entity_net_id: EntityNetId
    dimension_type: DimensionType = field(since=503)


@packet(id=166, since=440, until=2259)
class AddVolumeEntityPacket:
    entity_net_id: EntityNetId
    components: CompoundTag
    json_identifier: str = field(since=486)
    instance_name: str = field(since=486)
    with field(since=503, until=944):
        min_bounds: NetworkBlockPosition
        max_bounds: NetworkBlockPosition
    with field(since=944):
        min_bounds: BlockPos
        max_bounds: BlockPos
    dimension_type: DimensionType = field(since=503)
    min_engine_version: str = field(since=465)


@packet(id=71, until=662)
class ItemFrameDropItemPacket:
    pos: NetworkBlockPosition


@packet(id=127, since=361, until=649)
class AddEntityPacket:
    entity_net_id: EntityNetId


@packet(id=128, since=361, until=649)
class RemoveEntityPacket:
    entity_net_id: EntityNetId
