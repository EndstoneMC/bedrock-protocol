"""Packets and types relating to player abilities and permissions."""

from enum import IntEnum, auto

from protocol import field, int8, int64, packet, type, uint8, uint16, uint32, uvarint32, value, varint32
from protocol.actor import ActorUniqueID
from protocol.command import CommandPermissionLevel, PlayerPermissionLevel

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


@packet(id=55, until=554)
class AdventureSettingsPacket:
    class Flags(IntEnum, uint32):
        WORLD_IMMUTABLE = 1
        NO_PV_M = 2
        NO_MV_P = 4
        UNUSED = 8
        SHOW_NAME_TAGS = 16
        AUTO_JUMP = 32
        PLAYER_MAY_FLY = 64
        PLAYER_NO_CLIP = 128
        PLAYER_WORLD_BUILDER = 256
        PLAYER_FLYING = 512
        PLAYER_MUTED = 1024

    flags: uvarint32
    command_permissions: CommandPermissionLevel = field(type=uvarint32)
    action_permissions: uvarint32
    player_permissions: PlayerPermissionLevel = field(type=uvarint32)
    custom_stored_permissions: uvarint32
    unique_id: ActorUniqueID = field(type=int64)


@packet(id=185, since=527)
class RequestPermissionsPacket:
    class CustomPermissions(IntEnum, uint16):
        BUILD = 1
        MINE = 2
        DOORS_AND_SWITCHES = 4
        OPEN_CONTAINERS = 8
        ATTACK_PLAYERS = 16
        ATTACK_MOBS = 32
        OPERATOR_COMMANDS = 64
        TELEPORT = 128

    target_player_id: ActorUniqueID = field(type=int64)
    player_permissions: PlayerPermissionLevel = field(type=varint32)
    custom_permission_flags: uint16


@type(since=534)
class AdventureSettings:
    no_pv_m: bool
    no_mv_p: bool
    immutable_world: bool
    show_name_tags: bool
    auto_jump: bool


@packet(id=188, since=534)
class UpdateAdventureSettingsPacket:
    adventure_settings: AdventureSettings


@type(since=527)
class AbilitiesIndex(IntEnum, int8):
    INVALID = -1
    BUILD = 0
    MINE = 1
    DOORS_AND_SWITCHES = 2
    OPEN_CONTAINERS = 3
    ATTACK_PLAYERS = 4
    ATTACK_MOBS = 5
    OPERATOR_COMMANDS = 6
    TELEPORT = 7
    INVULNERABLE = 8
    FLYING = 9
    MAY_FLY = 10
    INSTABUILD = 11
    LIGHTNING = 12
    FLY_SPEED = 13
    WALK_SPEED = 14
    MUTED = 15
    WORLD_BUILDER = 16
    NO_CLIP = 17
    PRIVILEGED_BUILDER = value(18, since=575)
    VERTICAL_FLY_SPEED = value(19, since=776)
    ABILITY_COUNT = auto()


@packet(id=184, since=527)
class RequestAbilityPacket:
    class Type(IntEnum, uint8):
        UNSET = 0
        BOOL = 1
        FLOAT = 2

    ability: AbilitiesIndex = field(type=varint32)
    value_type: Type
    with field(when=lambda p: p.value_type in {Type.BOOL, Type.FLOAT}):
        bool_: bool
        float_: float


@type(since=534)
class SerializedAbilitiesData:
    class SerializedAbilitiesLayer(IntEnum, uint16):
        CUSTOM_CACHE = 0
        BASE = 1
        SPECTATOR = 2
        COMMANDS = 3
        EDITOR = value(4, since=557)
        LOADING_SCREEN = value(5, since=712)

    class SerializedLayer:
        serialized_layer: SerializedAbilitiesLayer = field(type=uint16)
        abilities_set: uint32
        ability_values: uint32
        fly_speed: float
        vertical_fly_speed: float = field(since=776)
        walk_speed: float

    target_player: ActorUniqueID = field(type=int64)
    player_permissions: PlayerPermissionLevel
    command_permissions: CommandPermissionLevel
    layer_count: uint8 = field(until=554)
    layers: list[SerializedLayer] = field(count=lambda d: d.layer_count, until=554)
    layers: list[SerializedLayer] = field(since=554)


@packet(id=187, since=534)
class UpdateAbilitiesPacket:
    data: SerializedAbilitiesData


@packet(id=197, since=567, until=594)
class ClientCheatAbilityPacket:
    data: SerializedAbilitiesData
