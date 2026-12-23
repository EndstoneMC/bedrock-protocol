"""Packets and types relating to players."""

import uuid
from enum import IntEnum, auto
from typing import Literal

from protocol import bitset, field, int16, int32, packet, sentinel, type, uint8, uvarint32, value, varint32
from protocol.ability import AdventureSettingsPacket, SerializedAbilitiesData
from protocol.actor import (
    ActorLink,
    ActorRuntimeID,
    ActorUniqueID,
    PassengerOfBlockArguments,
    PropertySyncData,
    SynchedActorData,
)
from protocol.common import BlockPos, Color, DimensionType, Vec2, Vec3
from protocol.item import ItemInstance, NetworkItemStackDescriptor, SerializedNetworkItemStackDescriptor
from protocol.level import GameType
from protocol.movement import ServerAuthMovementMode
from protocol.network import NetworkBlockPosition
from protocol.skin import SerializedSkinRef

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


@type(since=388)
class PlayerRespawnState(IntEnum, uint8):
    SEARCHING_FOR_SPAWN = 0
    READY_TO_SPAWN = 1
    CLIENT_READY_TO_SPAWN = 2


@packet(id=45)
class RespawnPacket:
    pos: Vec3
    with field(since=388):
        state: PlayerRespawnState
        runtime_id: ActorRuntimeID


class ActorDamageCause(IntEnum, int32):
    NONE = -1
    OVERRIDE = 0
    CONTACT = 1
    ENTITY_ATTACK = 2
    PROJECTILE = 3
    SUFFOCATION = 4
    FALL = 5
    FIRE = 6
    FIRE_TICK = 7
    LAVA = 8
    DROWNING = 9
    BLOCK_EXPLOSION = 10
    ENTITY_EXPLOSION = 11
    VOID = 12
    SELF_DESTRUCT = 13
    MAGIC = 14
    WITHER = 15
    STARVE = 16
    ANVIL = 17
    THORNS = 18
    FALLING_BLOCK = 19
    PISTON = 20
    FLY_INTO_WALL = 21
    MAGMA = 22
    FIREWORKS = 23
    LIGHTNING = 24
    CHARGING = 25
    TEMPERATURE = 26
    with value(since=428):
        FREEZING = 27
    with value(since=431):
        STALACTITE = 28
        STALAGMITE = 29
    with value(since=448):
        RAM_ATTACK = 30
    with value(since=527):
        SONIC_BOOM = 31
    with value(since=575):
        CAMPFIRE = 32
        SOUL_CAMPFIRE = 33
    with value(since=729):
        MACE_SMASH = 34
    with value(since=898, until=924):
        DEHYDRATION = 35
    with value(until=448):
        ALL = 31
    with value(since=448):
        ALL = auto()


@packet(id=38)
class HurtArmorPacket:
    cause: ActorDamageCause = field(since=407)
    dmg: varint32
    armor_slots: bitset[ArmorSlot.COUNT] = field(since=465)


@packet(id=42)
class SetHealthPacket:
    health: varint32


@packet(id=309, since=685)
class AwardAchievementPacket:
    achievement_id: int32


@packet(id=33, until=898)
class InteractPacket:
    class Action(IntEnum, uint8):
        INVALID = 0
        STOP_RIDING = 3
        INTERACT_UPDATE = 4
        NPC_OPEN = 5
        OPEN_INVENTORY = 6

    action: Action
    target_id: ActorRuntimeID
    pos: Vec3 = field(until=388, when=lambda p: p.action == Action.INTERACT_UPDATE)
    pos: Vec3 = field(since=388, when=lambda p: p.action in {Action.STOP_RIDING, Action.INTERACT_UPDATE})


@packet(id=33, since=898)
class InteractPacket:
    class Action(IntEnum, uint8):
        INVALID = 0
        STOP_RIDING = 3
        INTERACT_UPDATE = 4
        NPC_OPEN = 5
        OPEN_INVENTORY = 6

    action: Action
    target_id: ActorRuntimeID
    pos: Vec3 | None


class SpawnPositionType(IntEnum, int32):
    PLAYER_RESPAWN = 0
    WORLD_SPAWN = 1


@packet(id=43)
class SetSpawnPositionPacket:
    spawn_pos_type: SpawnPositionType
    pos: NetworkBlockPosition = field(until=944)
    pos: BlockPos = field(since=944)
    spawn_forced: bool = field(until=407)
    dimension_type: DimensionType = field(since=407)
    spawn_block_pos: NetworkBlockPosition = field(since=407, until=944)
    spawn_block_pos: BlockPos = field(since=944)


@packet(id=113)
class SetLocalPlayerAsInitializedPacket:
    player_id: ActorRuntimeID


class ArmorSlot(IntEnum, int32):
    HEAD = 0
    TORSO = 1
    LEGS = 2
    FEET = 3
    # TODO: four slots before 712; gate BODY at 712 once HUMANOID_COUNT before 712 is known
    BODY = 4
    HUMANOID_COUNT = value(4, synonym=True)
    COUNT = sentinel()


class ArmorSlotAndDamagePair:
    armor_slot: ArmorSlot
    damage: int16


@packet(id=149, since=407, until=844)
class PlayerArmorDamagePacket:
    slots: uint8
    head_damage: int16 = field(type=varint32, when=lambda p: p.slots & 1 != 0)
    torso_damage: int16 = field(type=varint32, when=lambda p: p.slots & 2 != 0)
    legs_damage: int16 = field(type=varint32, when=lambda p: p.slots & 4 != 0)
    feet_damage: int16 = field(type=varint32, when=lambda p: p.slots & 8 != 0)
    body_damage: int16 = field(type=varint32, since=712, when=lambda p: p.slots & 16 != 0)


@packet(id=149, since=844)
class PlayerArmorDamagePacket:
    slot_and_damage_pairs: list[ArmorSlotAndDamagePair]


@packet(id=364, since=2259)
class PlayerToggleArmorVisibilityRequestPacket:
    hide_armor: bool


@packet(id=160, since=419)
class PlayerFogPacket:
    fog_stack: list[str]


class GraphicsMode(IntEnum, uint8):
    SIMPLE = 0
    FANCY = 1
    ADVANCED = 2
    RAY_TRACED = 3


@packet(id=323, since=786)
class UpdateClientOptionsPacket:
    graphics_mode: GraphicsMode | None
    filter_profanity: bool | None = field(since=975)


class PlayerListPacketType(IntEnum, uint8):
    ADD = 0
    REMOVE = 1


class BuildPlatform(IntEnum, int32):
    GOOGLE = 1
    IOS = value(2, cpp_name="IOS")
    OSX = value(3, cpp_name="OSX")
    AMAZON = 4
    GEAR_VR_DEPRECATED = value(5, cpp_name="GearVRDeprecated", deprecated=True)
    UWP_DEPRECATED = value(7, cpp_name="UWPDeprecated", deprecated=True)
    WIN32 = 8
    DEDICATED = 9
    TV_OS_DEPRECATED = value(10, cpp_name="TvOSDeprecated", deprecated=True)
    SONY = 11
    NINTENDO = 12
    XBOX = 13
    WINDOWS_PHONE_DEPRECATED = value(14, deprecated=True)
    with value(since=527):
        LINUX = 15
    UNKNOWN = -1


@type(until=291)
class PlayerName:
    primary_name: str
    third_party_name: str
    platform: BuildPlatform = field(type=varint32)


@packet(id=63, until=2168)
class PlayerListPacket:
    action: PlayerListPacketType
    entries: list[PlayerListEntry] = field(when=lambda p: p.action == PlayerListPacketType.ADD)
    removed_entries: list[uuid.UUID] = field(when=lambda p: p.action == PlayerListPacketType.REMOVE)
    trusted_skins: list[bool] = field(
        since=390,
        when=lambda p: p.action == PlayerListPacketType.ADD,
        count=lambda p: len(p.entries),
    )


@packet(id=63, since=2168)
class PlayerListPacket:
    class RemoveEntry:
        action: PlayerListPacketType
        uuid: uuid.UUID

    class AddEntry:
        action: PlayerListPacketType
        uuid: uuid.UUID
        id: ActorUniqueID
        name: str
        xuid: str
        play_fab_id: str = field(since=2225)
        platform_online_id: str
        build_platform: BuildPlatform = field(type=int32)
        skin: SerializedSkinRef
        is_teacher: bool
        is_host: bool
        is_sub_client: bool
        color: Color = field(type=int32)

    entries: list[RemoveEntry | AddEntry]


class UpdateType(IntEnum, uint8):
    CLEAR_OVERRIDES = 0
    REMOVE_OVERRIDE = 1
    SET_INT_OVERRIDE = 2
    SET_FLOAT_OVERRIDE = 3


@packet(id=325, since=786, until=2168)
class PlayerUpdateEntityOverridesPacket:
    id: ActorUniqueID
    property_index: uvarint32
    update_type: UpdateType
    int_value: int32 = field(when=lambda p: p.update_type == UpdateType.SET_INT_OVERRIDE)
    float_value: float = field(when=lambda p: p.update_type == UpdateType.SET_FLOAT_OVERRIDE)


@packet(id=325, since=2168)
class PlayerUpdateEntityOverridesPacket:
    class ClearOverride:
        update_type: Literal["clearoverrides"]

    class RemoveOverride:
        update_type: Literal["removeoverride"]

    class IntOverride:
        update_type: Literal["setintoverride"]
        value: int32

    class FloatOverride:
        update_type: Literal["setfloatoverride"]
        value: float

    id: ActorUniqueID
    property_index: uvarint32
    update: ClearOverride | RemoveOverride | IntOverride | FloatOverride


@packet(id=326, since=800, until=2168)
class PlayerLocationPacket:
    class Type(IntEnum, int32):
        PLAYER_LOCATION_COORDINATES = 0
        PLAYER_LOCATION_HIDE = 1

    type: Type = field(type=int32)
    id: ActorUniqueID
    pos: Vec3 = field(when=lambda p: p.type == Type.PLAYER_LOCATION_COORDINATES)


@packet(id=326, since=2168)
class PlayerLocationPacket:
    class Type(IntEnum, int32):
        PLAYER_LOCATION_COORDINATES = 0
        PLAYER_LOCATION_HIDE = 1

    class CoordinatesLocation:
        type: Type
        pos: Vec3

    class HiddenLocation:
        type: Type

    id: ActorUniqueID
    location: CoordinatesLocation | HiddenLocation


@packet(id=12, until=2168)
class AddPlayerPacket:
    uuid: uuid.UUID
    name: PlayerName = field(until=291)
    name: str = field(since=291)
    entity_id: ActorUniqueID = field(until=534)
    runtime_id: ActorRuntimeID
    platform_online_id: str
    pos: Vec3
    velocity: Vec3
    rot: Vec2
    y_head_rot: float
    carried_item: ItemInstance = field(until=431)
    carried_item: NetworkItemStackDescriptor = field(since=431)
    player_game_type: GameType = field(since=503)
    unpack: SynchedActorData.CopyableDataList
    synched_properties: PropertySyncData = field(since=557)
    adventure_settings: AdventureSettingsPacket = field(until=534)
    abilities_data: SerializedAbilitiesData = field(since=534)
    links: list[ActorLink]
    device_id: str
    build_platform: BuildPlatform = field(type=int32, since=388)


@packet(id=12, since=2168)
class AddPlayerPacket:
    uuid: uuid.UUID
    name: str
    runtime_id: ActorRuntimeID
    platform_online_id: str
    pos: Vec3
    velocity: Vec3
    rot: Vec2
    y_head_rot: float
    carried_item: SerializedNetworkItemStackDescriptor
    player_game_type: GameType
    unpack: SynchedActorData.CopyableDataList
    synched_properties: PropertySyncData
    abilities_data: SerializedAbilitiesData
    links: list[ActorLink]
    passenger_of_block_data: PassengerOfBlockArguments | None = field(since=2225)
    device_id: str
    build_platform: BuildPlatform = field(type=int32)


@packet(id=189, since=534)
class DeathInfoPacket:
    class DeathCauseMessageType:
        attack_name: str
        message_list: list[str]

    death_cause_message: DeathCauseMessageType


@type(since=388)
class SyncedPlayerMovementSettings:
    authority_mode: bool = field(until=419)
    authority_mode: ServerAuthMovementMode = field(type=varint32, since=419, until=818)
    with field(since=428):
        rewind_history_size: varint32
        server_auth_block_breaking: bool


class PlayerPartyInfo:
    party_id: str
    is_leader: bool


@type(until=388)
class PlayerListEntry:
    uuid: uuid.UUID
    id: ActorUniqueID
    name: PlayerName = field(until=291)
    name: str = field(since=291)
    skin_id: str
    skin_data: bytes
    cape_data: bytes
    geometry_name: str
    geometry_data: str
    xuid: str
    platform_online_id: str


@type(since=388, until=2168)
class PlayerListEntry:
    uuid: uuid.UUID
    id: ActorUniqueID
    name: str
    xuid: str
    platform_online_id: str
    build_platform: BuildPlatform = field(type=int32)
    skin: SerializedSkinRef
    is_teacher: bool
    is_host: bool
    is_sub_client: bool = field(since=649)
    color: Color = field(type=int32, since=800)
