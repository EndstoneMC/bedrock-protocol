"""Packets and types relating to client input."""

from enum import IntEnum, auto
from typing import Literal

from protocol import bitset, field, int32, packet, sentinel, type, uint32, uvarint32, value, varint32
from protocol.actor import ActorRuntimeID, ActorUniqueID, PlayerInputTick
from protocol.common import BlockPos, Vec2, Vec3
from protocol.item import ItemStackLegacyRequestId
from protocol.item_stack import ItemStackRequestCereal, ItemStackRequestData
from protocol.network import NetworkBlockPosition
from protocol.transaction import ItemUseInventoryTransaction, LegacySetSlot

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


class InputMode(IntEnum, uint32):
    UNDEFINED = 0
    MOUSE = 1
    TOUCH = 2
    GAME_PAD = 3
    MOTION_CONTROLLER_DEPRECATED = value(4, "MotionController_Deprecated", deprecated=True)
    GAME_PAD_AND_MOUSE = value(5, since=2259)
    COUNT = auto()


class ClientPlayMode(IntEnum, uint32):
    NORMAL = 0
    TEASER = 1
    SCREEN = 2
    VIEWER_DEPRECATED = value(3, "Viewer_Deprecated", deprecated=True)
    REALITY_DEPRECATED = value(4, "Reality_Deprecated", deprecated=True)
    PLACEMENT_DEPRECATED = value(5, "Placement_Deprecated", deprecated=True)
    LIVING_ROOM_DEPRECATED = value(6, "LivingRoom_Deprecated", deprecated=True)
    EXIT_LEVEL = 7
    EXIT_LEVEL_LIVING_ROOM_DEPRECATED = value(8, "ExitLevelLivingRoom_Deprecated", deprecated=True)
    NUM_MODES = auto()


@type(since=527)
class NewInteractionModel(IntEnum, int32):
    TOUCH = 0
    CROSSHAIR = 1
    CLASSIC = 2
    COUNT = auto()


class PlayerActionType(IntEnum, int32):
    UNKNOWN = -1
    START_DESTROY_BLOCK = 0
    ABORT_DESTROY_BLOCK = 1
    STOP_DESTROY_BLOCK = 2
    GET_UPDATED_BLOCK = 3
    DROP_ITEM = 4
    START_SLEEPING = 5
    STOP_SLEEPING = 6
    RESPAWN = 7
    START_JUMP = 8
    START_SPRINTING = 9
    STOP_SPRINTING = 10
    START_SNEAKING = 11
    STOP_SNEAKING = 12
    CREATIVE_DESTROY_BLOCK = 13
    CHANGE_DIMENSION_ACK = 14
    START_GLIDING = 15
    STOP_GLIDING = 16
    DENY_DESTROY_BLOCK = 17
    CRACK_BLOCK = 18
    CHANGE_SKIN = 19
    DEPRECATED_UPDATED_ENCHANTING_SEED = value(20, "DEPRECATED_UpdatedEnchantingSeed", deprecated=True)
    START_SWIMMING = 21
    STOP_SWIMMING = 22
    START_SPIN_ATTACK = 23
    STOP_SPIN_ATTACK = 24
    INTERACT_WITH_BLOCK = 25
    with value(since=428):
        PREDICT_DESTROY_BLOCK = 26
        CONTINUE_DESTROY_BLOCK = 27
    with value(since=527):
        START_ITEM_USE_ON = 28
        STOP_ITEM_USE_ON = 29
    with value(since=567):
        HANDLED_TELEPORT = 30
    with value(since=594):
        MISSED_SWING = 31
        START_CRAWLING = 32
        STOP_CRAWLING = 33
    with value(since=618):
        START_FLYING = 34
        STOP_FLYING = 35
    with value(since=622):
        DEPRECATED_CLIENT_ACK_SERVER_DATA = value(36, "DEPRECATED_ClientAckServerData", deprecated=True)
    with value(since=748):
        START_USING_ITEM = 37
    with value(since=2168):
        SWAP_OFFHAND = 38
    COUNT = auto()


@type(since=428, until=2168)
class PlayerBlockActionData:
    player_action_type: PlayerActionType

    with field(
        when=lambda a: (
            a.player_action_type
            in {
                PlayerActionType.START_DESTROY_BLOCK,
                PlayerActionType.ABORT_DESTROY_BLOCK,
                PlayerActionType.CRACK_BLOCK,
                PlayerActionType.PREDICT_DESTROY_BLOCK,
                PlayerActionType.CONTINUE_DESTROY_BLOCK,
            }
        )
    ):
        pos: BlockPos
        facing: varint32


@type(since=2168)
class PlayerBlockActionData:
    player_action_type: PlayerActionType
    pos: BlockPos
    facing: varint32


@type(since=428, until=2168)
class PackedItemUseLegacyInventoryTransaction:
    id: varint32
    slots: list[LegacySetSlot] = field(when=lambda t: t.id < -1 and t.id & 1 == 0)
    transaction: ItemUseInventoryTransaction = field(cereal=False)


@type(since=2168)
class PackedItemUseLegacyInventoryTransaction:
    id: ItemStackLegacyRequestId
    slots: list[LegacySetSlot] | None
    _true_1: Literal[True] = field(until=2193)
    transaction: ItemUseInventoryTransaction


@packet(id=144, since=388, until=2168)
class PlayerAuthInputPacket:
    class InputData(IntEnum, int32):
        ASCEND = 0
        DESCEND = 1
        NORTH_JUMP_DEPRECATED = value(2, "NorthJump_DEPRECATED", deprecated=True)
        JUMP_DOWN = 3
        SPRINT_DOWN = 4
        CHANGE_HEIGHT = 5
        JUMPING = 6
        AUTO_JUMPING_IN_WATER = 7
        SNEAKING = 8
        SNEAK_DOWN = 9
        UP = 10
        DOWN = 11
        LEFT = 12
        RIGHT = 13
        UP_LEFT = 14
        UP_RIGHT = 15
        WANT_UP = 16
        WANT_DOWN = 17
        WANT_DOWN_SLOW = 18
        WANT_UP_SLOW = 19
        SPRINTING = 20
        ASCEND_BLOCK = 21
        DESCEND_BLOCK = 22
        SNEAK_TOGGLE_DOWN = 23
        PERSIST_SNEAK = 24
        with value(since=428):
            START_SPRINTING = 25
            STOP_SPRINTING = 26
            START_SNEAKING = 27
            STOP_SNEAKING = 28
            START_SWIMMING = 29
            STOP_SWIMMING = 30
            START_JUMPING = 31
            START_GLIDING = 32
            STOP_GLIDING = 33
            PERFORM_ITEM_INTERACTION = 34
            PERFORM_BLOCK_ACTIONS = 35
            PERFORM_ITEM_STACK_REQUEST = 36
        with value(since=567):
            HANDLED_TELEPORT = 37
        with value(since=575):
            EMOTING = 38
        with value(since=594):
            MISSED_SWING = 39
            START_CRAWLING = 40
            STOP_CRAWLING = 41
        with value(since=618):
            START_FLYING = 42
            STOP_FLYING = 43
        with value(since=622):
            CLIENT_ACK_SERVER_DATA = 44
        with value(since=649):
            IS_IN_CLIENT_PREDICTED_VEHICLE = 45
        with value(since=662):
            PADDLING_LEFT = 46
            PADDLING_RIGHT = 47
        with value(since=685):
            BLOCK_BREAKING_DELAY_ENABLED = 48
        with value(since=729):
            HORIZONTAL_COLLISION = 49
            VERTICAL_COLLISION = 50
            DOWN_LEFT = 51
            DOWN_RIGHT = 52
        with value(since=748):
            START_USING_ITEM = 53
            IS_CAMERA_RELATIVE_MOVEMENT_ENABLED_DEPRECATED = value(
                54, "IsCameraRelativeMovementEnabled_DEPRECATED", deprecated=True
            )
            IS_ROT_CONTROLLED_BY_MOVE_DIRECTION_DEPRECATED = value(
                55, "IsRotControlledByMoveDirection_DEPRECATED", deprecated=True
            )
            START_SPIN_ATTACK = 56
            STOP_SPIN_ATTACK = 57
        with value(since=766):
            IS_HOTBAR_ONLY_TOUCH = 58
            JUMP_RELEASED_RAW = 59
            JUMP_PRESSED_RAW = 60
            JUMP_CURRENT_RAW = 61
            SNEAK_RELEASED_RAW = 62
            SNEAK_PRESSED_RAW = 63
            SNEAK_CURRENT_RAW = 64
        INPUT_NUM = sentinel()

    rot: Vec2
    pos: Vec3
    move: Vec2
    y_head_rot: float
    input_data: bitset[InputData.INPUT_NUM]
    input_mode: InputMode
    play_mode: ClientPlayMode
    new_interaction_model: NewInteractionModel = field(type=uvarint32, since=527)
    gaze_direction: Vec3 = field(when=lambda p: p.play_mode == ClientPlayMode.REALITY_DEPRECATED, until=748)
    interact_rotation: Vec2 = field(since=748)
    with field(since=419):
        client_tick: PlayerInputTick
        pos_delta: Vec3
    item_use_transaction: PackedItemUseLegacyInventoryTransaction = field(
        since=428, when=lambda p: p.input_data.test(InputData.PERFORM_ITEM_INTERACTION)
    )
    item_stack_request: ItemStackRequestData = field(
        since=428, when=lambda p: p.input_data.test(InputData.PERFORM_ITEM_STACK_REQUEST)
    )
    player_block_actions: list[PlayerBlockActionData] = field(
        since=428, when=lambda p: p.input_data.test(InputData.PERFORM_BLOCK_ACTIONS), prefix=varint32
    )

    with field(since=649, when=lambda p: p.input_data.test(InputData.IS_IN_CLIENT_PREDICTED_VEHICLE)):
        vehicle_rot: Vec2 = field(since=662)
        client_predicted_vehicle: ActorUniqueID

    analog_move_vector: Vec2 = field(since=575)
    camera_orientation: Vec3 = field(since=748)
    raw_move_vector: Vec2 = field(since=766)


@packet(id=144, since=2168)
class PlayerAuthInputPacket:
    class InputData(IntEnum, int32):
        ASCEND = 0
        DESCEND = 1
        NORTH_JUMP_DEPRECATED = value(2, "NorthJump_DEPRECATED", deprecated=True)
        JUMP_DOWN = 3
        SPRINT_DOWN = 4
        CHANGE_HEIGHT = 5
        JUMPING = 6
        AUTO_JUMPING_IN_WATER = 7
        SNEAKING = 8
        SNEAK_DOWN = 9
        UP = 10
        DOWN = 11
        LEFT = 12
        RIGHT = 13
        UP_LEFT = 14
        UP_RIGHT = 15
        WANT_UP = 16
        WANT_DOWN = 17
        WANT_DOWN_SLOW = 18
        WANT_UP_SLOW = 19
        SPRINTING = 20
        ASCEND_BLOCK = 21
        DESCEND_BLOCK = 22
        SNEAK_TOGGLE_DOWN = 23
        PERSIST_SNEAK = 24
        START_SPRINTING = 25
        STOP_SPRINTING = 26
        START_SNEAKING = 27
        STOP_SNEAKING = 28
        START_SWIMMING = 29
        STOP_SWIMMING = 30
        START_JUMPING = 31
        START_GLIDING = 32
        STOP_GLIDING = 33
        PERFORM_ITEM_INTERACTION = 34
        PERFORM_BLOCK_ACTIONS = 35
        PERFORM_ITEM_STACK_REQUEST = 36
        HANDLED_TELEPORT = 37
        EMOTING = 38
        MISSED_SWING = 39
        START_CRAWLING = 40
        STOP_CRAWLING = 41
        START_FLYING = 42
        STOP_FLYING = 43
        CLIENT_ACK_SERVER_DATA = 44
        IS_IN_CLIENT_PREDICTED_VEHICLE = 45
        PADDLING_LEFT = 46
        PADDLING_RIGHT = 47
        BLOCK_BREAKING_DELAY_ENABLED = 48
        HORIZONTAL_COLLISION = 49
        VERTICAL_COLLISION = 50
        DOWN_LEFT = 51
        DOWN_RIGHT = 52
        START_USING_ITEM = 53
        IS_CAMERA_RELATIVE_MOVEMENT_ENABLED_DEPRECATED = value(
            54, "IsCameraRelativeMovementEnabled_DEPRECATED", deprecated=True
        )
        IS_ROT_CONTROLLED_BY_MOVE_DIRECTION_DEPRECATED = value(
            55, "IsRotControlledByMoveDirection_DEPRECATED", deprecated=True
        )
        START_SPIN_ATTACK = 56
        STOP_SPIN_ATTACK = 57
        IS_HOTBAR_ONLY_TOUCH = 58
        JUMP_RELEASED_RAW = 59
        JUMP_PRESSED_RAW = 60
        JUMP_CURRENT_RAW = 61
        SNEAK_RELEASED_RAW = 62
        SNEAK_PRESSED_RAW = 63
        SNEAK_CURRENT_RAW = 64
        SWAP_OFFHAND = 65
        INPUT_NUM = sentinel()

    rot: Vec2
    pos: Vec3
    move: Vec2
    y_head_rot: float
    _true_1: Literal[True] = field(until=2193)
    input_data: list[InputData]
    input_mode: InputMode
    play_mode: ClientPlayMode
    new_interaction_model: NewInteractionModel
    interact_rotation: Vec2
    client_tick: PlayerInputTick
    pos_delta: Vec3
    _true_2: Literal[True] = field(until=2193)
    item_use_transaction: PackedItemUseLegacyInventoryTransaction | None
    _true_3: Literal[True] = field(until=2193)
    item_stack_request: ItemStackRequestCereal.RequestData | None
    _true_4: Literal[True] = field(until=2193)
    player_block_actions: list[PlayerBlockActionData] | None
    _true_5: Literal[True] = field(until=2193)
    vehicle_rot: Vec2 | None
    _true_6: Literal[True] = field(until=2193)
    client_predicted_vehicle: ActorUniqueID | None
    analog_move_vector: Vec2
    camera_orientation: Vec3
    raw_move_vector: Vec2


@packet(id=36)
class PlayerActionPacket:
    runtime_id: ActorRuntimeID
    action: PlayerActionType
    with field(until=944):
        pos: NetworkBlockPosition
        result_pos: NetworkBlockPosition = field(since=527)
    with field(since=944):
        pos: BlockPos
        result_pos: BlockPos
    face: varint32


@packet(id=196, since=560)
class UpdateClientInputLocksPacket:
    input_lock_component_data: uvarint32
    server_pos: Vec3 = field(until=944)


@packet(id=20, until=800)
class PassengerJumpPacket:
    jump_scale: varint32


@packet(id=57, until=800)
class PlayerInputPacket:
    mov: Vec2
    is_jumping: bool
    is_sneaking: bool
