"""Packets and types relating to the movement of actors and players."""

from enum import IntEnum

from protocol import array, bitset, field, int8, int32, packet, type, uint8, uint16, uvarint64, value, varint32
from protocol.actor import ActorFlags, ActorRuntimeID, ActorUniqueID, PlayerInputTick
from protocol.common import Vec2, Vec3

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


class PlayerPositionModeComponent:
    class PositionMode(IntEnum, uint8):
        NORMAL = 0
        RESPAWN = 1
        TELEPORT = 2
        ONLY_HEAD_ROT = 3


@type(since=2168)
class MovePlayerTeleportData:
    cause: int32
    source_entity_type: int32


@type(until=419)
class MoveActorDeltaData:
    runtime_id: ActorRuntimeID
    header: uint8 = field(until=388)
    header: uint16 = field(since=388)
    delta_x: varint32 = field(when=lambda d: d.header & 1 != 0)
    delta_y: varint32 = field(when=lambda d: d.header & 2 != 0)
    delta_z: varint32 = field(when=lambda d: d.header & 4 != 0)
    rot_x: int8 = field(when=lambda d: d.header & 8 != 0)
    rot_y: int8 = field(when=lambda d: d.header & 16 != 0)
    rot_y_head: int8 = field(when=lambda d: d.header & 32 != 0)


@type(since=419, until=2168)
class MoveActorDeltaData:
    runtime_id: ActorRuntimeID
    header: uint16
    new_position_x: float = field(when=lambda d: d.header & 1 != 0)
    new_position_y: float = field(when=lambda d: d.header & 2 != 0)
    new_position_z: float = field(when=lambda d: d.header & 4 != 0)
    rot_x: int8 = field(when=lambda d: d.header & 8 != 0)
    rot_y: int8 = field(when=lambda d: d.header & 16 != 0)
    rot_y_head: int8 = field(when=lambda d: d.header & 32 != 0)


@type(since=2168)
class MoveActorDeltaData:
    runtime_id: ActorRuntimeID
    new_position_x: float | None
    new_position_y: float | None
    new_position_z: float | None
    rot_x: int8 | None
    rot_y: int8 | None
    rot_y_head: int8 | None
    is_on_ground: bool
    force_move: bool
    force_move_local_entity: bool
    force_completion: bool
    ticks: uvarint64 = field(since=2193)


@packet(id=19, until=2168)
class MovePlayerPacket:
    player_id: ActorRuntimeID
    pos: Vec3
    rot: Vec2
    y_head_rot: float
    reset_position: PlayerPositionModeComponent.PositionMode
    on_ground: bool
    riding_id: ActorRuntimeID

    with field(when=lambda p: p.reset_position == PlayerPositionModeComponent.PositionMode.TELEPORT):
        cause: int32
        source_entity_type: int32

    tick: PlayerInputTick = field(since=419)


@packet(id=19, since=2168)
class MovePlayerPacket:
    player_id: ActorRuntimeID
    pos: Vec3
    rot: Vec2
    y_head_rot: float
    reset_position: PlayerPositionModeComponent.PositionMode
    on_ground: bool
    riding_id: ActorRuntimeID
    teleport_data: MovePlayerTeleportData | None
    tick: PlayerInputTick


@packet(id=37, until=419)
class ActorFallPacket:
    runtime_id: ActorRuntimeID
    fall_distance: float
    in_void: bool


@packet(id=111)
class MoveActorDeltaPacket:
    move_data: MoveActorDeltaData


class MoveActorAbsoluteData:
    runtime_id: ActorRuntimeID
    header: uint8
    pos: Vec3
    rot_x: int8 = field(type=uint8)
    rot_y: int8 = field(type=uint8)
    rot_y_head: int8 = field(type=uint8)


@packet(id=18)
class MoveActorAbsolutePacket:
    move_data: MoveActorAbsoluteData


@packet(id=40)
class SetActorMotionPacket:
    runtime_id: ActorRuntimeID
    motion: Vec3
    tick: PlayerInputTick = field(since=662)


@packet(id=157, since=419)
class MotionPredictionHintsPacket:
    runtime_id: ActorRuntimeID
    motion: Vec3
    on_ground: bool


@packet(id=16, since=630)
class ServerPlayerPostMovePositionPacket:
    pos: Vec3


@type(since=776)
class ActorDataFlagComponent:
    value: bitset[ActorFlags.COUNT]


@type(since=776)
class ActorDataBoundingBoxComponent:
    value: array[float, 3]


@packet(id=322, since=776)
class ClientMovementPredictionSyncPacket:
    actor_data_flag: ActorDataFlagComponent
    actor_bounding_box: ActorDataBoundingBoxComponent
    movement_attributes: array[float, 6] = field(until=975)
    movement_attributes: array[float, 9] = field(since=975)
    actor_id: ActorUniqueID
    is_flying: bool = field(since=786)


class RewindType(IntEnum, uint8):
    PLAYER = 0
    VEHICLE = 1


@packet(id=161, since=419, until=671)
class CorrectPlayerMovePredictionPacket:
    pos: Vec3
    pos_delta: Vec3
    on_ground: bool
    tick: PlayerInputTick
    prediction_type: RewindType = field(since=649)


@packet(id=161, since=671, until=827)
class CorrectPlayerMovePredictionPacket:
    prediction_type: RewindType
    pos: Vec3
    pos_delta: Vec3
    with field(when=lambda p: p.prediction_type == RewindType.VEHICLE):
        vehicle_rotation: Vec2
        vehicle_angular_velocity: float | None = field(since=712)
    on_ground: bool
    tick: PlayerInputTick


@packet(id=161, since=827)
class CorrectPlayerMovePredictionPacket:
    prediction_type: RewindType
    pos: Vec3
    pos_delta: Vec3
    vehicle_rotation: Vec2
    vehicle_angular_velocity: float | None
    on_ground: bool
    tick: PlayerInputTick


@type(until=818)
class ServerAuthMovementMode(IntEnum, uint8):
    LEGACY_CLIENT_AUTHORITATIVE_V1_DEPRECATED = value(0, deprecated=True)
    CLIENT_AUTHORITATIVE_V2 = 1
    SERVER_AUTHORITATIVE_V3 = 2


@packet(id=319, since=748, until=818)
class SetMovementAuthorityPacket:
    new_auth_movement_mode: ServerAuthMovementMode
