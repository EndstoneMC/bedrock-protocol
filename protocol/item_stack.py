"""Packets and types relating to item stack requests and responses."""

from enum import IntEnum
from typing import Literal

from protocol import field, int16, int32, packet, type, uint8, uint16, uvarint32, value, varint32
from protocol.common import BlockRuntimeId
from protocol.crafting import RecipeNetId, SerializedRecipeIngredient
from protocol.inventory import ContainerEnumName, FullContainerName
from protocol.item import (
    CreativeItemNetId,
    ItemInstance,
    ItemStackNetId,
    ItemStackRequestId,
    SerializedNetworkItemInstanceDescriptor,
)
from protocol.molang import MolangVersion
from protocol.telemetry import LegacyTextProcessingEventOrigin, TextProcessingEventOrigin
from protocol.text import RedactableString

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


class ItemStackRequestActionType(IntEnum, uint8):
    TAKE = 0
    PLACE = 1
    SWAP = 2
    DROP = 3
    DESTROY = 4
    CONSUME = 5
    CREATE = 6
    with value(since=486):
        PLACE_IN_ITEM_CONTAINER_DEPRECATED = value(7, "PlaceInItemContainer_DEPRECATED", deprecated=True)
        TAKE_FROM_ITEM_CONTAINER_DEPRECATED = value(8, "TakeFromItemContainer_DEPRECATED", deprecated=True)
        SCREEN_LAB_TABLE_COMBINE = 9
        SCREEN_BEACON_PAYMENT = 10
        SCREEN_HUD_MINE_BLOCK = value(11, cpp_name="ScreenHUDMineBlock")
        CRAFT_RECIPE = 12
        CRAFT_RECIPE_AUTO = 13
        CRAFT_CREATIVE = 14
        CRAFT_RECIPE_OPTIONAL = 15
        CRAFT_REPAIR_AND_DISENCHANT = 16
        CRAFT_LOOM = 17
    with value(since=486, until=2225):
        CRAFT_NON_IMPLEMENTED_DEPRECATEDASKTYLAING = value(
            18, "CraftNonImplemented_DEPRECATEDASKTYLAING", deprecated=True
        )
        CRAFT_RESULTS_DEPRECATEDASKTYLAING = value(19, "CraftResults_DEPRECATEDASKTYLAING", deprecated=True)
    with value(until=486):
        SCREEN_LAB_TABLE_COMBINE = 7
        SCREEN_BEACON_PAYMENT = 8
    with value(until=428):
        CRAFT_RECIPE = 9
        CRAFT_RECIPE_AUTO = 10
        CRAFT_CREATIVE = 11
    with value(until=422):
        CRAFT_NON_IMPLEMENTED_DEPRECATEDASKTYLAING = value(
            12, "CraftNonImplemented_DEPRECATEDASKTYLAING", deprecated=True
        )
        CRAFT_RESULTS_DEPRECATEDASKTYLAING = value(13, "CraftResults_DEPRECATEDASKTYLAING", deprecated=True)
    with value(since=422, until=428):
        CRAFT_RECIPE_OPTIONAL = 12
        CRAFT_NON_IMPLEMENTED_DEPRECATEDASKTYLAING = value(
            13, "CraftNonImplemented_DEPRECATEDASKTYLAING", deprecated=True
        )
        CRAFT_RESULTS_DEPRECATEDASKTYLAING = value(14, "CraftResults_DEPRECATEDASKTYLAING", deprecated=True)
    with value(since=428, until=486):
        SCREEN_HUD_MINE_BLOCK = value(9, cpp_name="ScreenHUDMineBlock")
        CRAFT_RECIPE = 10
        CRAFT_RECIPE_AUTO = 11
        CRAFT_CREATIVE = 12
        CRAFT_RECIPE_OPTIONAL = 13
    with value(since=471, until=486):
        CRAFT_REPAIR_AND_DISENCHANT = 14
        CRAFT_LOOM = 15
        CRAFT_NON_IMPLEMENTED_DEPRECATEDASKTYLAING = value(
            16, "CraftNonImplemented_DEPRECATEDASKTYLAING", deprecated=True
        )
        CRAFT_RESULTS_DEPRECATEDASKTYLAING = value(17, "CraftResults_DEPRECATEDASKTYLAING", deprecated=True)
    with value(since=428, until=471):
        CRAFT_NON_IMPLEMENTED_DEPRECATEDASKTYLAING = value(
            14, "CraftNonImplemented_DEPRECATEDASKTYLAING", deprecated=True
        )
        CRAFT_RESULTS_DEPRECATEDASKTYLAING = value(15, "CraftResults_DEPRECATEDASKTYLAING", deprecated=True)
    with value(since=2225):
        CRAFT_DISC_PRESS = 18
        CRAFT_NON_IMPLEMENTED_DEPRECATEDASKTYLAING = value(
            19, "CraftNonImplemented_DEPRECATEDASKTYLAING", deprecated=True
        )
        CRAFT_RESULTS_DEPRECATEDASKTYLAING = value(20, "CraftResults_DEPRECATEDASKTYLAING", deprecated=True)
    with value(since=776, until=786):
        TEST = 20


class ItemStackNetResult(IntEnum, uint8):
    SUCCESS = 0
    ERROR = 1
    INVALID_REQUEST_ACTION_TYPE = 2
    ACTION_REQUEST_NOT_ALLOWED = 3
    SCREEN_HANDLER_END_REQUEST_FAILED = 4
    ITEM_REQUEST_ACTION_HANDLER_COMMIT_FAILED = 5
    INVALID_REQUEST_CRAFT_ACTION_TYPE = 6
    INVALID_CRAFT_REQUEST = 7
    INVALID_CRAFT_REQUEST_SCREEN = 8
    INVALID_CRAFT_RESULT = 9
    INVALID_CRAFT_RESULT_INDEX = 10
    INVALID_CRAFT_RESULT_ITEM = 11
    INVALID_ITEM_NET_ID = 12
    MISSING_CREATED_OUTPUT_CONTAINER = 13
    FAILED_TO_SET_CREATED_ITEM_OUTPUT_SLOT = 14
    REQUEST_ALREADY_IN_PROGRESS = 15
    FAILED_TO_INIT_SPARSE_CONTAINER = 16
    RESULT_TRANSFER_FAILED = 17
    EXPECTED_ITEM_SLOT_NOT_FULLY_CONSUMED = 18
    EXPECTED_ANYWHERE_ITEM_NOT_FULLY_CONSUMED = 19
    ITEM_ALREADY_CONSUMED_FROM_SLOT = 20
    CONSUMED_TOO_MUCH_FROM_SLOT = 21
    MISMATCH_SLOT_EXPECTED_CONSUMED_ITEM = 22
    MISMATCH_SLOT_EXPECTED_CONSUMED_ITEM_NET_ID_VARIANT = 23
    FAILED_TO_MATCH_EXPECTED_SLOT_CONSUMED_ITEM = 24
    FAILED_TO_MATCH_EXPECTED_ALLOWED_ANYWHERE_CONSUMED_ITEM = 25
    CONSUMED_ITEM_OUT_OF_ALLOWED_SLOT_RANGE = 26
    CONSUMED_ITEM_NOT_ALLOWED = 27
    PLAYER_NOT_IN_CREATIVE_MODE = 28
    INVALID_EXPERIMENTAL_RECIPE_REQUEST = 29
    FAILED_TO_CRAFT_CREATIVE = 30
    FAILED_TO_GET_LEVEL_RECIPE = 31
    FAILED_TO_FIND_RECIPE_BY_NET_ID = 32
    MISMATCHED_CRAFTING_SIZE = 33
    MISSING_INPUT_SPARSE_CONTAINER = 34
    MISMATCHED_RECIPE_FOR_INPUT_GRID_ITEMS = 35
    EMPTY_CRAFT_RESULTS = 36
    FAILED_TO_ENCHANT = 37
    MISSING_INPUT_ITEM = 38
    INSUFFICIENT_PLAYER_LEVEL_TO_ENCHANT = 39
    MISSING_MATERIAL_ITEM = 40
    MISSING_ACTOR = 41
    UNKNOWN_PRIMARY_EFFECT = 42
    PRIMARY_EFFECT_OUT_OF_RANGE = 43
    PRIMARY_EFFECT_UNAVAILABLE = 44
    SECONDARY_EFFECT_OUT_OF_RANGE = 45
    SECONDARY_EFFECT_UNAVAILABLE = 46
    DST_CONTAINER_EQUAL_TO_CREATED_OUTPUT_CONTAINER = 47
    DST_CONTAINER_AND_SLOT_EQUAL_TO_SRC_CONTAINER_AND_SLOT = 48
    FAILED_TO_VALIDATE_SRC_SLOT = 49
    FAILED_TO_VALIDATE_DST_SLOT = 50
    INVALID_ADJUSTED_AMOUNT = 51
    INVALID_ITEM_SET_TYPE = 52
    INVALID_TRANSFER_AMOUNT = 53
    CANNOT_SWAP_ITEM = 54
    CANNOT_PLACE_ITEM = 55
    UNHANDLED_ITEM_SET_TYPE = 56
    INVALID_REMOVED_AMOUNT = 57
    INVALID_REGION = 58
    CANNOT_DROP_ITEM = 59
    CANNOT_DESTROY_ITEM = 60
    INVALID_SOURCE_CONTAINER = 61
    ITEM_NOT_CONSUMED = 62
    INVALID_NUM_CRAFTS = 63
    INVALID_CRAFT_RESULT_STACK_SIZE = 64
    CANNOT_REMOVE_ITEM = 65
    CANNOT_CONSUME_ITEM = 66
    SCREEN_STACK_ERROR = value(67, since=428)


@type(until=2168)
class ItemStackResponseSlotInfo:
    requested_slot: uint8
    slot: uint8
    amount: uint8
    item_stack_net_id: ItemStackNetId
    custom_name: str = field(since=422, until=766)
    custom_name: RedactableString = field(since=766)
    durability_correction: int16 = field(type=varint32, since=428)


@type(since=2168)
class ItemStackResponseSlotInfo:
    requested_slot: uint8
    slot: uint8
    amount: uint8
    _true: Literal[True] = field(until=2193)
    item_stack_net_id: ItemStackNetId | None
    custom_name: RedactableString
    durability_correction: int16 = field(type=varint32)


class ItemStackResponseContainerInfo:
    open_container_net_id: ContainerEnumName = field(until=712)
    full_container_name: FullContainerName = field(since=712)
    slots: list[ItemStackResponseSlotInfo]


@type(until=419)
class ItemStackResponseInfo:
    success: bool
    client_request_id: ItemStackRequestId
    containers: list[ItemStackResponseContainerInfo] = field(when=lambda r: r.success)


@type(since=419, until=2168)
class ItemStackResponseInfo:
    result: ItemStackNetResult
    client_request_id: ItemStackRequestId
    containers: list[ItemStackResponseContainerInfo] = field(when=lambda r: r.result == ItemStackNetResult.SUCCESS)


@type(since=2168)
class ItemStackResponseInfo:
    result: ItemStackNetResult
    client_request_id: ItemStackRequestId
    _true: Literal[True] = field(until=2193)
    containers: list[ItemStackResponseContainerInfo] | None


@packet(id=148, since=407)
class ItemStackResponsePacket:
    responses: list[ItemStackResponseInfo]


@type(since=2168)
class ItemStackRequestCereal:
    class ItemDescriptorType(IntEnum, uint8):
        EMPTY = 0
        ITEM_NAME = 1
        MOLANG = 2
        ITEM_TAG = 3

    class EmptyItemDescriptorData:
        descriptor_type: Literal[ItemDescriptorType.EMPTY]

    class ItemNameDescriptorData:
        descriptor_type: Literal[ItemDescriptorType.ITEM_NAME]
        full_name: str
        aux_value: varint32

    class MolangItemDescriptorData:
        descriptor_type: Literal[ItemDescriptorType.MOLANG]
        tag_expression: str
        molang_version: MolangVersion = field(type=int16)

    class ItemTagDescriptorData:
        descriptor_type: Literal[ItemDescriptorType.ITEM_TAG]
        item_tag: str

    class NetworkItemInstanceDescriptorData:
        item_descriptor: (
            EmptyItemDescriptorData | ItemNameDescriptorData | MolangItemDescriptorData | ItemTagDescriptorData
        )
        stack_size: uint16
        block_runtime_id: BlockRuntimeId
        user_data_buffer: bytes

    class RecipeIngredientData:
        item_descriptor: (
            EmptyItemDescriptorData | ItemNameDescriptorData | MolangItemDescriptorData | ItemTagDescriptorData
        )
        stack_size: uint16

    class SlotInfoData:
        full_container_name: FullContainerName
        slot: uint8
        net_id_variant: int32

    class TakeActionData:
        action_type: Literal[ItemStackRequestActionType.TAKE]
        amount: uint8
        source: SlotInfoData
        destination: SlotInfoData

    class PlaceActionData:
        action_type: Literal[ItemStackRequestActionType.PLACE]
        amount: uint8
        source: SlotInfoData
        destination: SlotInfoData

    class SwapActionData:
        action_type: Literal[ItemStackRequestActionType.SWAP]
        source: SlotInfoData
        destination: SlotInfoData

    class DropActionData:
        action_type: Literal[ItemStackRequestActionType.DROP]
        amount: uint8
        source: SlotInfoData
        randomly: bool

    class DestroyActionData:
        action_type: Literal[ItemStackRequestActionType.DESTROY]
        amount: uint8
        source: SlotInfoData

    class ConsumeActionData:
        action_type: Literal[ItemStackRequestActionType.CONSUME]
        amount: uint8
        source: SlotInfoData

    class CreateActionData:
        action_type: Literal[ItemStackRequestActionType.CREATE]
        results_index: uint8

    class LabTableCombineActionData:
        action_type: Literal[ItemStackRequestActionType.SCREEN_LAB_TABLE_COMBINE]

    class BeaconPaymentActionData:
        action_type: Literal[ItemStackRequestActionType.SCREEN_BEACON_PAYMENT]
        primary_effect_id: varint32
        secondary_effect_id: varint32

    class MineBlockActionData:
        action_type: Literal[ItemStackRequestActionType.SCREEN_HUD_MINE_BLOCK]
        slot: varint32
        predicted_durability: varint32
        net_id_variant: int32

    class CraftRecipeActionData:
        action_type: Literal[ItemStackRequestActionType.CRAFT_RECIPE]
        recipe_net_id: RecipeNetId
        num_crafts: uint8

    class CraftRecipeAutoActionData:
        action_type: Literal[ItemStackRequestActionType.CRAFT_RECIPE_AUTO]
        recipe_net_id: RecipeNetId
        num_crafts: uint8
        ingredients: list[RecipeIngredientData]

    class CraftCreativeActionData:
        action_type: Literal[ItemStackRequestActionType.CRAFT_CREATIVE]
        creative_item_net_id: uvarint32
        num_crafts: uint8

    class CraftRecipeOptionalActionData:
        action_type: Literal[ItemStackRequestActionType.CRAFT_RECIPE_OPTIONAL]
        recipe_net_id: RecipeNetId
        filtered_string_index: int32

    class CraftRepairAndDisenchantActionData:
        action_type: Literal[ItemStackRequestActionType.CRAFT_REPAIR_AND_DISENCHANT]
        recipe_net_id: int32
        num_crafts: uint8
        repair_cost: varint32

    class CraftLoomActionData:
        action_type: Literal[ItemStackRequestActionType.CRAFT_LOOM]
        pattern_name_id: str
        num_crafts: uint8

    @type(since=2225)
    class CraftDiscPressActionData:
        action_type: Literal[ItemStackRequestActionType.CRAFT_DISC_PRESS]
        track_sound_event_id: str
        num_crafts: uint8

    class CraftNonImplementedActionData:
        action_type: Literal[ItemStackRequestActionType.CRAFT_NON_IMPLEMENTED_DEPRECATEDASKTYLAING]

    class CraftResultsActionData:
        action_type: Literal[ItemStackRequestActionType.CRAFT_RESULTS_DEPRECATEDASKTYLAING]
        craft_results: list[NetworkItemInstanceDescriptorData]
        num_crafts: uint8

    class RequestData:
        client_request_id: ItemStackRequestId
        actions: list[
            TakeActionData
            | PlaceActionData
            | SwapActionData
            | DropActionData
            | DestroyActionData
            | ConsumeActionData
            | CreateActionData
            | LabTableCombineActionData
            | BeaconPaymentActionData
            | MineBlockActionData
            | CraftRecipeActionData
            | CraftRecipeAutoActionData
            | CraftCreativeActionData
            | CraftRecipeOptionalActionData
            | CraftRepairAndDisenchantActionData
            | CraftLoomActionData
            | CraftNonImplementedActionData
            | CraftResultsActionData
        ] = field(until=2225)
        actions: list[
            TakeActionData
            | PlaceActionData
            | SwapActionData
            | DropActionData
            | DestroyActionData
            | ConsumeActionData
            | CreateActionData
            | LabTableCombineActionData
            | BeaconPaymentActionData
            | MineBlockActionData
            | CraftRecipeActionData
            | CraftRecipeAutoActionData
            | CraftCreativeActionData
            | CraftRecipeOptionalActionData
            | CraftRepairAndDisenchantActionData
            | CraftLoomActionData
            | CraftDiscPressActionData
            | CraftNonImplementedActionData
            | CraftResultsActionData
        ] = field(since=2225)
        strings_to_filter: list[str]
        strings_to_filter_origin: TextProcessingEventOrigin = field(type=int32)


@type(since=2168)
class ItemStackRequestPacketData:
    class RequestData:
        client_request_id: ItemStackRequestId
        actions: list[
            ItemStackRequestCereal.TakeActionData
            | ItemStackRequestCereal.PlaceActionData
            | ItemStackRequestCereal.SwapActionData
            | ItemStackRequestCereal.DropActionData
            | ItemStackRequestCereal.DestroyActionData
            | ItemStackRequestCereal.ConsumeActionData
            | ItemStackRequestCereal.CreateActionData
            | ItemStackRequestCereal.LabTableCombineActionData
            | ItemStackRequestCereal.BeaconPaymentActionData
            | ItemStackRequestCereal.MineBlockActionData
            | ItemStackRequestCereal.CraftRecipeActionData
            | ItemStackRequestCereal.CraftRecipeAutoActionData
            | ItemStackRequestCereal.CraftCreativeActionData
            | ItemStackRequestCereal.CraftRecipeOptionalActionData
            | ItemStackRequestCereal.CraftRepairAndDisenchantActionData
            | ItemStackRequestCereal.CraftLoomActionData
            | ItemStackRequestCereal.CraftNonImplementedActionData
            | ItemStackRequestCereal.CraftResultsActionData
        ] = field(until=2225)
        actions: list[
            ItemStackRequestCereal.TakeActionData
            | ItemStackRequestCereal.PlaceActionData
            | ItemStackRequestCereal.SwapActionData
            | ItemStackRequestCereal.DropActionData
            | ItemStackRequestCereal.DestroyActionData
            | ItemStackRequestCereal.ConsumeActionData
            | ItemStackRequestCereal.CreateActionData
            | ItemStackRequestCereal.LabTableCombineActionData
            | ItemStackRequestCereal.BeaconPaymentActionData
            | ItemStackRequestCereal.MineBlockActionData
            | ItemStackRequestCereal.CraftRecipeActionData
            | ItemStackRequestCereal.CraftRecipeAutoActionData
            | ItemStackRequestCereal.CraftCreativeActionData
            | ItemStackRequestCereal.CraftRecipeOptionalActionData
            | ItemStackRequestCereal.CraftRepairAndDisenchantActionData
            | ItemStackRequestCereal.CraftLoomActionData
            | ItemStackRequestCereal.CraftDiscPressActionData
            | ItemStackRequestCereal.CraftNonImplementedActionData
            | ItemStackRequestCereal.CraftResultsActionData
        ] = field(since=2225)
        strings_to_filter: list[str]
        strings_to_filter_origin: TextProcessingEventOrigin = field(type=int32)


@packet(id=147, since=407, until=2168)
class ItemStackRequestPacket:
    requests: list[ItemStackRequestData]


@packet(id=147, since=2168)
class ItemStackRequestPacket:
    requests: list[ItemStackRequestPacketData.RequestData]


@type(until=2168)
class ItemStackRequestSlotInfo:
    open_container_net_id: ContainerEnumName = field(until=712)
    full_container_name: FullContainerName = field(since=712)
    slot: uint8
    net_id_variant: varint32


@type(until=2168)
class ItemStackRequestActionTake:
    amount: uint8
    src: ItemStackRequestSlotInfo
    dst: ItemStackRequestSlotInfo


@type(until=2168)
class ItemStackRequestActionPlace:
    amount: uint8
    src: ItemStackRequestSlotInfo
    dst: ItemStackRequestSlotInfo


@type(until=2168)
class ItemStackRequestActionSwap:
    src: ItemStackRequestSlotInfo
    dst: ItemStackRequestSlotInfo


@type(until=2168)
class ItemStackRequestActionDrop:
    amount: uint8
    src: ItemStackRequestSlotInfo
    randomly: bool


@type(until=2168)
class ItemStackRequestActionDestroy:
    amount: uint8
    src: ItemStackRequestSlotInfo


@type(until=2168)
class ItemStackRequestActionConsume:
    amount: uint8
    src: ItemStackRequestSlotInfo


@type(until=2168)
class ItemStackRequestActionCreate:
    results_index: uint8


@type(until=2168)
class ItemStackRequestActionPlaceInItemContainer_DEPRECATED:
    pass


@type(until=2168)
class ItemStackRequestActionTakeFromItemContainer_DEPRECATED:
    pass


@type(until=2168)
class ItemStackRequestActionLabTableCombine:
    pass


@type(until=2168)
class ItemStackRequestActionBeaconPayment:
    primary_effect_id: varint32
    secondary_effect_id: varint32


@type(since=428, until=2168)
class ItemStackRequestActionMineBlock:
    slot: varint32
    predicted_durability: varint32
    net_id_variant: varint32


@type(until=2168)
class ItemStackRequestActionCraftRecipe:
    recipe_net_id: RecipeNetId
    num_crafts: uint8 = field(since=712)


@type(until=2168)
class ItemStackRequestActionCraftRecipeAuto:
    recipe_net_id: RecipeNetId
    num_crafts: uint8 = field(since=448, until=712)
    num_crafts: uint8 = field(duplicate=2, since=712)
    num_ingredients: uint8 = field(since=557)
    ingredients: list[SerializedRecipeIngredient] = field(since=557, count=lambda a: a.num_ingredients)


@type(until=2168)
class ItemStackRequestActionCraftCreative:
    creative_item_net_id: CreativeItemNetId
    num_crafts: uint8 = field(since=712)


@type(since=422, until=2168)
class ItemStackRequestActionCraftRecipeOptional:
    recipe_net_id: RecipeNetId
    filtered_string_index: int32


@type(since=471, until=2168)
class ItemStackRequestActionCraftGrindstone:
    recipe_net_id: varint32
    num_crafts: uint8 = field(since=712)
    repair_cost: varint32


@type(since=471, until=2168)
class ItemStackRequestActionCraftLoom:
    pattern_name_id: str
    num_crafts: uint8 = field(since=712)


@type(until=2168)
class ItemStackRequestActionCraftNonImplemented_DEPRECATEDASKTYLAING:
    pass


@type(until=2168)
class ItemStackRequestActionCraftResults_DEPRECATEDASKTYLAING:
    craft_results: list[ItemInstance] = field(until=431)
    craft_results: list[SerializedNetworkItemInstanceDescriptor] = field(since=431)
    num_crafts: uint8


@type(until=2168)
class ItemStackRequestData:
    client_request_id: ItemStackRequestId
    actions: list[
        ItemStackRequestActionTake
        | ItemStackRequestActionPlace
        | ItemStackRequestActionSwap
        | ItemStackRequestActionDrop
        | ItemStackRequestActionDestroy
        | ItemStackRequestActionConsume
        | ItemStackRequestActionCreate
        | ItemStackRequestActionLabTableCombine
        | ItemStackRequestActionBeaconPayment
        | ItemStackRequestActionCraftRecipe
        | ItemStackRequestActionCraftRecipeAuto
        | ItemStackRequestActionCraftCreative
        | ItemStackRequestActionCraftNonImplemented_DEPRECATEDASKTYLAING
        | ItemStackRequestActionCraftResults_DEPRECATEDASKTYLAING
    ] = field(until=422)
    actions: list[
        ItemStackRequestActionTake
        | ItemStackRequestActionPlace
        | ItemStackRequestActionSwap
        | ItemStackRequestActionDrop
        | ItemStackRequestActionDestroy
        | ItemStackRequestActionConsume
        | ItemStackRequestActionCreate
        | ItemStackRequestActionLabTableCombine
        | ItemStackRequestActionBeaconPayment
        | ItemStackRequestActionCraftRecipe
        | ItemStackRequestActionCraftRecipeAuto
        | ItemStackRequestActionCraftCreative
        | ItemStackRequestActionCraftRecipeOptional
        | ItemStackRequestActionCraftNonImplemented_DEPRECATEDASKTYLAING
        | ItemStackRequestActionCraftResults_DEPRECATEDASKTYLAING
    ] = field(since=422, until=428)
    actions: list[
        ItemStackRequestActionTake
        | ItemStackRequestActionPlace
        | ItemStackRequestActionSwap
        | ItemStackRequestActionDrop
        | ItemStackRequestActionDestroy
        | ItemStackRequestActionConsume
        | ItemStackRequestActionCreate
        | ItemStackRequestActionLabTableCombine
        | ItemStackRequestActionBeaconPayment
        | ItemStackRequestActionMineBlock
        | ItemStackRequestActionCraftRecipe
        | ItemStackRequestActionCraftRecipeAuto
        | ItemStackRequestActionCraftCreative
        | ItemStackRequestActionCraftRecipeOptional
        | ItemStackRequestActionCraftNonImplemented_DEPRECATEDASKTYLAING
        | ItemStackRequestActionCraftResults_DEPRECATEDASKTYLAING
    ] = field(since=428, until=471)
    actions: list[
        ItemStackRequestActionTake
        | ItemStackRequestActionPlace
        | ItemStackRequestActionSwap
        | ItemStackRequestActionDrop
        | ItemStackRequestActionDestroy
        | ItemStackRequestActionConsume
        | ItemStackRequestActionCreate
        | ItemStackRequestActionLabTableCombine
        | ItemStackRequestActionBeaconPayment
        | ItemStackRequestActionMineBlock
        | ItemStackRequestActionCraftRecipe
        | ItemStackRequestActionCraftRecipeAuto
        | ItemStackRequestActionCraftCreative
        | ItemStackRequestActionCraftRecipeOptional
        | ItemStackRequestActionCraftGrindstone
        | ItemStackRequestActionCraftLoom
        | ItemStackRequestActionCraftNonImplemented_DEPRECATEDASKTYLAING
        | ItemStackRequestActionCraftResults_DEPRECATEDASKTYLAING
    ] = field(since=471, until=486)
    actions: list[
        ItemStackRequestActionTake
        | ItemStackRequestActionPlace
        | ItemStackRequestActionSwap
        | ItemStackRequestActionDrop
        | ItemStackRequestActionDestroy
        | ItemStackRequestActionConsume
        | ItemStackRequestActionCreate
        | ItemStackRequestActionPlaceInItemContainer
        | ItemStackRequestActionTakeFromItemContainer
        | ItemStackRequestActionLabTableCombine
        | ItemStackRequestActionBeaconPayment
        | ItemStackRequestActionMineBlock
        | ItemStackRequestActionCraftRecipe
        | ItemStackRequestActionCraftRecipeAuto
        | ItemStackRequestActionCraftCreative
        | ItemStackRequestActionCraftRecipeOptional
        | ItemStackRequestActionCraftGrindstone
        | ItemStackRequestActionCraftLoom
        | ItemStackRequestActionCraftNonImplemented_DEPRECATEDASKTYLAING
        | ItemStackRequestActionCraftResults_DEPRECATEDASKTYLAING
    ] = field(since=486, until=712)
    actions: list[
        ItemStackRequestActionTake
        | ItemStackRequestActionPlace
        | ItemStackRequestActionSwap
        | ItemStackRequestActionDrop
        | ItemStackRequestActionDestroy
        | ItemStackRequestActionConsume
        | ItemStackRequestActionCreate
        | ItemStackRequestActionPlaceInItemContainer_DEPRECATED
        | ItemStackRequestActionTakeFromItemContainer_DEPRECATED
        | ItemStackRequestActionLabTableCombine
        | ItemStackRequestActionBeaconPayment
        | ItemStackRequestActionMineBlock
        | ItemStackRequestActionCraftRecipe
        | ItemStackRequestActionCraftRecipeAuto
        | ItemStackRequestActionCraftCreative
        | ItemStackRequestActionCraftRecipeOptional
        | ItemStackRequestActionCraftGrindstone
        | ItemStackRequestActionCraftLoom
        | ItemStackRequestActionCraftNonImplemented_DEPRECATEDASKTYLAING
        | ItemStackRequestActionCraftResults_DEPRECATEDASKTYLAING
    ] = field(since=712)
    strings_to_filter: list[str] = field(since=422)
    strings_to_filter_origin: LegacyTextProcessingEventOrigin = field(type=int32, since=554, until=589)
    strings_to_filter_origin: TextProcessingEventOrigin = field(type=int32, since=589)


@type(since=486, until=712)
class ItemStackRequestActionPlaceInItemContainer:
    amount: uint8
    src: ItemStackRequestSlotInfo
    dst: ItemStackRequestSlotInfo


@type(since=486, until=712)
class ItemStackRequestActionTakeFromItemContainer:
    amount: uint8
    src: ItemStackRequestSlotInfo
    dst: ItemStackRequestSlotInfo
