"""Packets and types relating to legacy inventory transactions."""

from enum import IntEnum
from typing import Literal

from protocol import field, int32, packet, type, uint8, uint32, uvarint32, value, varint32
from protocol.actor import ActorRuntimeID
from protocol.common import BlockPos, BlockRuntimeId, Vec3
from protocol.inventory import ContainerEnumName, ContainerID
from protocol.item import (
    HandSlot,
    ItemInstance,
    ItemStackLegacyRequestId,
    ItemStackNetId,
    NetworkItemStackDescriptor,
    SerializedNetworkItemStackDescriptor,
)
from protocol.network import NetworkBlockPosition

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


class InventorySourceType(IntEnum, uint32):
    INVALID_INVENTORY = 4294967295
    CONTAINER_INVENTORY = 0
    GLOBAL_INVENTORY = 1
    WORLD_INTERACTION = 2
    CREATIVE_INVENTORY = 3
    UNTRACKED_INTERACTION_UI = value(100, since=313, until=407)
    NON_IMPLEMENTED_FEATURE_TODO = 99999


class LegacySetSlot:
    container_enum: ContainerEnumName
    slots: bytes


@type(until=1001)
class InventorySource:
    class InventorySourceFlags(IntEnum, uint32):
        NO_FLAG = 0
        WORLD_INTERACTION_RANDOM = 1, "WorldInteraction_Random"

    type: InventorySourceType
    container_id: ContainerID = field(
        type=varint32,
        until=313,
        when=lambda s: (
            s.type in {InventorySourceType.CONTAINER_INVENTORY, InventorySourceType.NON_IMPLEMENTED_FEATURE_TODO}
        ),
    )
    container_id: ContainerID = field(
        type=varint32,
        since=313,
        until=407,
        when=lambda s: (
            s.type
            in {
                InventorySourceType.CONTAINER_INVENTORY,
                InventorySourceType.UNTRACKED_INTERACTION_UI,
                InventorySourceType.NON_IMPLEMENTED_FEATURE_TODO,
            }
        ),
    )
    container_id: ContainerID = field(
        type=varint32,
        since=407,
        when=lambda s: (
            s.type in {InventorySourceType.CONTAINER_INVENTORY, InventorySourceType.NON_IMPLEMENTED_FEATURE_TODO}
        ),
    )
    flags: InventorySourceFlags = field(when=lambda s: s.type == InventorySourceType.WORLD_INTERACTION)


@type(since=1001)
class InventorySource:
    class InventorySourceFlags(IntEnum, uint32):
        NO_FLAG = 0
        WORLD_INTERACTION_RANDOM = 1, "WorldInteraction_Random"

    type: InventorySourceType
    _true_1: Literal[True] = field(until=2193)
    container_id: ContainerID | None
    _true_2: Literal[True] = field(until=2193)
    flags: InventorySourceFlags | None


@type(cereal=False, since=431, until=2168)
class InventorySource:
    class InventorySourceFlags(IntEnum, uint32):
        NO_FLAG = 0
        WORLD_INTERACTION_RANDOM = 1, "WorldInteraction_Random"

    type: InventorySourceType
    container_id: ContainerID = field(
        type=varint32,
        when=lambda s: (
            s.type in {InventorySourceType.CONTAINER_INVENTORY, InventorySourceType.NON_IMPLEMENTED_FEATURE_TODO}
        ),
    )
    flags: InventorySourceFlags = field(when=lambda s: s.type == InventorySourceType.WORLD_INTERACTION)


class InventoryAction:
    source: InventorySource
    slot: uvarint32
    with field(until=431):
        from_item_descriptor: ItemInstance
        to_item_descriptor: ItemInstance
    with field(since=431, until=1001):
        from_item_descriptor: NetworkItemStackDescriptor
        to_item_descriptor: NetworkItemStackDescriptor
    with field(since=1001):
        from_item_descriptor: SerializedNetworkItemStackDescriptor
        to_item_descriptor: SerializedNetworkItemStackDescriptor


@type(cereal=False, since=431, until=2168)
class InventoryAction:
    source: InventorySource = field(cereal=False)
    slot: uvarint32
    from_item_descriptor: NetworkItemStackDescriptor
    to_item_descriptor: NetworkItemStackDescriptor


@type(since=407, until=431)
class InventoryActionWithNetId:
    action: InventoryAction
    net_id: ItemStackNetId


@type(until=407)
class InventoryTransaction:
    actions: list[InventoryAction]


@type(since=407, until=431)
class InventoryTransaction:
    has_net_ids: bool
    actions: list[InventoryAction] = field(when=lambda t: not t.has_net_ids)
    actions_with_net_ids: list[InventoryActionWithNetId] = field(when=lambda t: t.has_net_ids)


@type(since=431)
class InventoryTransaction:
    _true: Literal[True] = field(since=1001, until=2193)
    actions: list[InventoryAction]


class NormalTransactionData:
    transaction: InventoryTransaction


class InventoryMismatchData:
    transaction: InventoryTransaction


@type(until=944)
class ItemUseInventoryTransaction:
    class ActionType(IntEnum, int32):
        PLACE = 0
        USE = 1
        DESTROY = 2
        USE_AS_ATTACK = value(3, since=844)

    class TriggerType(IntEnum, uint8):
        UNKNOWN = 0
        PLAYER_INPUT = 1
        SIMULATION_TICK = 2

    class PredictedResult(IntEnum, uint8):
        FAILURE = 0
        SUCCESS = 1

    class ClientCooldownState(IntEnum, uint8):
        OFF = 0
        ON = 1

    transaction: InventoryTransaction
    action_type: ActionType = field(type=uvarint32)
    trigger_type: TriggerType = field(type=uvarint32, since=712)
    pos: NetworkBlockPosition
    face: uint8 = field(type=varint32)
    slot: varint32
    item: ItemInstance = field(until=431)
    item: NetworkItemStackDescriptor = field(since=431)
    from_pos: Vec3
    click_pos: Vec3
    target_block_id: BlockRuntimeId = field(since=340)
    client_predicted_result: PredictedResult = field(type=uvarint32, since=712, until=776)
    client_predicted_result: PredictedResult = field(since=776)


@type(since=944, until=1001)
class ItemUseInventoryTransaction:
    class ActionType(IntEnum, int32):
        PLACE = 0
        USE = 1
        DESTROY = 2
        USE_AS_ATTACK = 3

    class TriggerType(IntEnum, uint8):
        UNKNOWN = 0
        PLAYER_INPUT = 1
        SIMULATION_TICK = 2

    class PredictedResult(IntEnum, uint8):
        FAILURE = 0
        SUCCESS = 1

    class ClientCooldownState(IntEnum, uint8):
        OFF = 0
        ON = 1

    transaction: InventoryTransaction
    action_type: ActionType = field(type=uvarint32)
    trigger_type: TriggerType = field(type=uvarint32)
    pos: BlockPos
    face: uint8 = field(type=varint32)
    slot: varint32
    item: NetworkItemStackDescriptor
    from_pos: Vec3
    click_pos: Vec3
    target_block_id: BlockRuntimeId
    client_predicted_result: PredictedResult
    client_cooldown_state: ClientCooldownState


@type(since=1001)
class ItemUseInventoryTransaction:
    class ActionType(IntEnum, int32):
        PLACE = 0
        USE = 1
        DESTROY = 2
        USE_AS_ATTACK = 3

    class TriggerType(IntEnum, uint8):
        UNKNOWN = 0
        PLAYER_INPUT = 1
        SIMULATION_TICK = 2

    class PredictedResult(IntEnum, uint8):
        FAILURE = 0
        SUCCESS = 1

    class ClientCooldownState(IntEnum, uint8):
        OFF = 0
        ON = 1

    transaction: InventoryTransaction
    action_type: ActionType
    trigger_type: TriggerType
    pos: BlockPos
    face: uint8
    slot: varint32
    hand: HandSlot = field(since=2193)
    item: SerializedNetworkItemStackDescriptor
    from_pos: Vec3
    click_pos: Vec3
    target_block_id: BlockRuntimeId
    client_predicted_result: PredictedResult
    client_cooldown_state: ClientCooldownState


@type(cereal=False, since=428, until=944)
class ItemUseInventoryTransaction:
    transaction: InventoryTransaction = field(until=431)
    actions: list[InventoryAction] = field(cereal=False, since=431)
    action_type: ItemUseInventoryTransaction.ActionType = field(type=uvarint32)
    trigger_type: ItemUseInventoryTransaction.TriggerType = field(type=uvarint32, since=712)
    pos: NetworkBlockPosition
    face: uint8 = field(type=varint32)
    slot: varint32
    item: ItemInstance = field(until=431)
    item: NetworkItemStackDescriptor = field(since=431)
    from_pos: Vec3
    click_pos: Vec3
    target_block_id: BlockRuntimeId
    client_predicted_result: ItemUseInventoryTransaction.PredictedResult = field(type=uvarint32, since=712, until=776)
    client_predicted_result: ItemUseInventoryTransaction.PredictedResult = field(since=776)


@type(cereal=False, since=944, until=2168)
class ItemUseInventoryTransaction:
    actions: list[InventoryAction] = field(cereal=False)
    action_type: ItemUseInventoryTransaction.ActionType = field(type=uvarint32)
    trigger_type: ItemUseInventoryTransaction.TriggerType = field(type=uvarint32)
    pos: BlockPos
    face: uint8 = field(type=varint32)
    slot: varint32
    item: NetworkItemStackDescriptor
    from_pos: Vec3
    click_pos: Vec3
    target_block_id: BlockRuntimeId
    client_predicted_result: ItemUseInventoryTransaction.PredictedResult
    client_cooldown_state: ItemUseInventoryTransaction.ClientCooldownState


@type(until=1001)
class ItemUseOnActorInventoryTransaction:
    class ActionType(IntEnum, int32):
        INTERACT = 0
        ATTACK = 1
        ITEM_INTERACT = 2

    transaction: InventoryTransaction
    runtime_id: ActorRuntimeID
    action_type: ActionType = field(type=uvarint32)
    slot: varint32
    item: ItemInstance = field(until=431)
    item: NetworkItemStackDescriptor = field(since=431)
    from_pos: Vec3
    hit_pos: Vec3


@type(since=1001)
class ItemUseOnActorInventoryTransaction:
    class ActionType(IntEnum, int32):
        INTERACT = 0
        ATTACK = 1
        ITEM_INTERACT = 2

    transaction: InventoryTransaction
    runtime_id: ActorRuntimeID
    action_type: ActionType
    slot: varint32
    hand: HandSlot = field(since=2225)
    item: SerializedNetworkItemStackDescriptor
    from_pos: Vec3
    hit_pos: Vec3


@type(until=1001)
class ItemReleaseInventoryTransaction:
    class ActionType(IntEnum, int32):
        RELEASE = 0
        USE = 1

    transaction: InventoryTransaction
    action_type: ActionType = field(type=uvarint32)
    slot: varint32
    item: ItemInstance = field(until=431)
    item: NetworkItemStackDescriptor = field(since=431)
    from_pos: Vec3


@type(since=1001)
class ItemReleaseInventoryTransaction:
    class ActionType(IntEnum, int32):
        RELEASE = 0
        USE = 1

    transaction: InventoryTransaction
    action_type: ActionType
    slot: varint32
    item: SerializedNetworkItemStackDescriptor
    from_pos: Vec3
    hand: HandSlot = field(since=2225)


@packet(id=30, until=1001)
class InventoryTransactionPacket:
    with field(since=407):
        legacy_request_id: varint32
        legacy_set_item_slots: list[LegacySetSlot] = field(
            when=lambda p: p.legacy_request_id < -1 and p.legacy_request_id & 1 == 0
        )
    transaction: (
        NormalTransactionData
        | InventoryMismatchData
        | ItemUseInventoryTransaction
        | ItemUseOnActorInventoryTransaction
        | ItemReleaseInventoryTransaction
    )


@packet(id=30, since=1001)
class InventoryTransactionPacket:
    legacy_request_id: ItemStackLegacyRequestId
    legacy_set_item_slots: list[LegacySetSlot] | None
    _true: Literal[True] = field(until=2193)
    variant_transaction: (
        NormalTransactionData
        | InventoryMismatchData
        | ItemUseInventoryTransaction
        | ItemUseOnActorInventoryTransaction
        | ItemReleaseInventoryTransaction
    )
