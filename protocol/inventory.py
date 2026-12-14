"""Packets and types relating to containers, inventories and equipment."""

from enum import IntEnum, auto

from protocol import field, int8, int32, packet, sentinel, type, uint8, uint32, uvarint32, uvarint64, value, varint32
from protocol.actor import ActorRuntimeID, ActorUniqueID
from protocol.common import BlockPos
from protocol.item import ItemInstance, ItemStackNetId, NetworkItemStackDescriptor, SerializedNetworkItemStackDescriptor
from protocol.nbt import CompoundTag
from protocol.network import NetworkBlockPosition

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


class ContainerID(IntEnum, int8):
    NONE = -1, "CONTAINER_ID_NONE"
    INVENTORY = 0, "CONTAINER_ID_INVENTORY"
    FIRST = 1, "CONTAINER_ID_FIRST"
    LAST = 100, "CONTAINER_ID_LAST"
    OFFHAND = 119, "CONTAINER_ID_OFFHAND"
    ARMOR = 120, "CONTAINER_ID_ARMOR"
    SELECTION_SLOTS = 122, "CONTAINER_ID_SELECTION_SLOTS"
    PLAYER_ONLY_UI = 124, "CONTAINER_ID_PLAYER_ONLY_UI"
    with value(since=729):
        REGISTRY = 125, "CONTAINER_ID_REGISTRY"
        REGISTRY_INVENTORY = value(126, until=748)


class ContainerEnumName(IntEnum, uint8):
    ANVIL_INPUT_CONTAINER = 0
    ANVIL_MATERIAL_CONTAINER = 1
    ANVIL_RESULT_PREVIEW_CONTAINER = 2
    SMITHING_TABLE_INPUT_CONTAINER = 3
    SMITHING_TABLE_MATERIAL_CONTAINER = 4
    SMITHING_TABLE_RESULT_PREVIEW_CONTAINER = 5
    ARMOR_CONTAINER = 6
    LEVEL_ENTITY_CONTAINER = 7
    BEACON_PAYMENT_CONTAINER = 8
    BREWING_STAND_INPUT_CONTAINER = 9
    BREWING_STAND_RESULT_CONTAINER = 10
    BREWING_STAND_FUEL_CONTAINER = 11
    COMBINED_HOTBAR_AND_INVENTORY_CONTAINER = 12
    CRAFTING_INPUT_CONTAINER = 13
    CRAFTING_OUTPUT_PREVIEW_CONTAINER = 14
    RECIPE_CONSTRUCTION_CONTAINER = 15
    RECIPE_NATURE_CONTAINER = 16
    RECIPE_ITEMS_CONTAINER = 17
    RECIPE_SEARCH_CONTAINER = 18
    RECIPE_SEARCH_BAR_CONTAINER = 19
    RECIPE_EQUIPMENT_CONTAINER = 20
    with value(since=560):
        RECIPE_BOOK_CONTAINER = 21
    ENCHANTING_INPUT_CONTAINER = auto()
    ENCHANTING_MATERIAL_CONTAINER = auto()
    FURNACE_FUEL_CONTAINER = auto()
    FURNACE_INGREDIENT_CONTAINER = auto()
    FURNACE_RESULT_CONTAINER = auto()
    HORSE_EQUIP_CONTAINER = auto()
    HOTBAR_CONTAINER = auto()
    INVENTORY_CONTAINER = auto()
    SHULKER_BOX_CONTAINER = auto()
    TRADE_INGREDIENT_1_CONTAINER = auto()
    TRADE_INGREDIENT_2_CONTAINER = auto()
    TRADE_RESULT_PREVIEW_CONTAINER = auto()
    OFFHAND_CONTAINER = auto()
    COMPOUND_CREATOR_INPUT = auto()
    COMPOUND_CREATOR_OUTPUT_PREVIEW = auto()
    ELEMENT_CONSTRUCTOR_OUTPUT_PREVIEW = auto()
    MATERIAL_REDUCER_INPUT = auto()
    MATERIAL_REDUCER_OUTPUT = auto()
    LAB_TABLE_INPUT = auto()
    LOOM_INPUT_CONTAINER = auto()
    LOOM_DYE_CONTAINER = auto()
    LOOM_MATERIAL_CONTAINER = auto()
    LOOM_RESULT_PREVIEW_CONTAINER = auto()
    BLAST_FURNACE_INGREDIENT_CONTAINER = auto()
    SMOKER_INGREDIENT_CONTAINER = auto()
    TRADE2_INGREDIENT_1_CONTAINER = auto()
    TRADE2_INGREDIENT_2_CONTAINER = auto()
    TRADE2_RESULT_PREVIEW_CONTAINER = auto()
    GRINDSTONE_INPUT_CONTAINER = auto()
    GRINDSTONE_ADDITIONAL_CONTAINER = auto()
    GRINDSTONE_RESULT_PREVIEW_CONTAINER = auto()
    STONECUTTER_INPUT_CONTAINER = auto()
    STONECUTTER_RESULT_PREVIEW_CONTAINER = auto()
    CARTOGRAPHY_INPUT_CONTAINER = auto()
    CARTOGRAPHY_ADDITIONAL_CONTAINER = auto()
    CARTOGRAPHY_RESULT_PREVIEW_CONTAINER = auto()
    BARREL_CONTAINER = auto()
    CURSOR_CONTAINER = auto()
    CREATED_OUTPUT_CONTAINER = auto()
    with value(since=582):
        SMITHING_TABLE_TEMPLATE_CONTAINER = 61
    with value(since=630):
        CRAFTER_LEVEL_ENTITY_CONTAINER = 62
    with value(since=712):
        DYNAMIC_CONTAINER = 63
    with value(since=924):
        RECIPE_FOOD_CONTAINER = 64
        RECIPE_BLOCKS_CONTAINER = 65
        RECIPE_FURNACE_ITEMS_CONTAINER = 66
    with value(since=2225):
        DISC_PRESS_BLOCK_CONTAINER = 67
        DISC_PRESS_DYE_CONTAINER = 68
        DISC_PRESS_DISC_CONTAINER = 69
        DISC_PRESS_RESULT_PREVIEW_CONTAINER = 70
    with value(since=2259):
        VIRTUAL_CONTAINER = 71


class FullContainerName:
    name: ContainerEnumName
    dynamic_id: uint32 = field(until=729)
    dynamic_id: uint32 | None = field(since=729)


@type(since=407, until=431)
class InventoryContentItem:
    net_id: ItemStackNetId
    item: ItemInstance


@packet(id=49, until=1001)
class InventoryContentPacket:
    inventory_id: ContainerID = field(type=uvarint32)
    slots: list[ItemInstance] = field(until=407)
    slots: list[InventoryContentItem] = field(since=407, until=431)
    slots: list[NetworkItemStackDescriptor] = field(since=431)
    dynamic_container_id: uvarint32 = field(since=712, until=729)
    with field(since=729):
        full_container_name: FullContainerName
        dynamic_container_size: uvarint32 = field(until=748)
    storage_item: NetworkItemStackDescriptor = field(since=748)


@packet(id=49, since=1001)
class InventoryContentPacket:
    inventory_id: ContainerID = field(type=uvarint32)
    slots: list[SerializedNetworkItemStackDescriptor]
    full_container_name: FullContainerName
    storage_item: SerializedNetworkItemStackDescriptor


@packet(id=50, until=975)
class InventorySlotPacket:
    inventory_id: ContainerID = field(type=uvarint32)
    slot: uvarint32
    dynamic_container_id: uvarint32 = field(since=712, until=729)
    with field(since=729):
        full_container_name: FullContainerName
        dynamic_container_size: uvarint32 = field(until=748)
    storage_item: NetworkItemStackDescriptor = field(since=748)
    net_id: ItemStackNetId = field(since=407, until=431)
    item: ItemInstance = field(until=431)
    item: NetworkItemStackDescriptor = field(since=431)


@packet(id=50, since=975)
class InventorySlotPacket:
    inventory_id: ContainerID = field(type=uint8)
    slot: uvarint32
    full_container_name: FullContainerName | None
    storage_item: SerializedNetworkItemStackDescriptor | None
    item: SerializedNetworkItemStackDescriptor


class ContainerType(IntEnum, int8):
    NONE = -9
    INVENTORY = -1
    CONTAINER = 0
    WORKBENCH = 1
    FURNACE = 2
    ENCHANTMENT = 3
    BREWING_STAND = 4, "BREWING_STAND"
    ANVIL = 5
    DISPENSER = 6
    DROPPER = 7
    HOPPER = 8
    CAULDRON = 9
    MINECART_CHEST = 10, "MINECART_CHEST"
    MINECART_HOPPER = 11, "MINECART_HOPPER"
    HORSE = 12
    BEACON = 13
    STRUCTURE_EDITOR = 14, "STRUCTURE_EDITOR"
    TRADE = 15
    COMMAND_BLOCK = 16, "COMMAND_BLOCK"
    JUKEBOX = 17
    ARMOR = 18
    HAND = 19
    COMPOUND_CREATOR = 20, "COMPOUND_CREATOR"
    ELEMENT_CONSTRUCTOR = 21, "ELEMENT_CONSTRUCTOR"
    MATERIAL_REDUCER = 22, "MATERIAL_REDUCER"
    LAB_TABLE = 23, "LAB_TABLE"
    with value(since=340):
        LOOM = 24
        LECTERN = 25
    with value(since=354):
        GRINDSTONE = 26
        BLAST_FURNACE = 27, "BLAST_FURNACE"
        SMOKER = 28
        STONECUTTER = 29
        CARTOGRAPHY = 30
    HUD = 31
    JIGSAW_EDITOR = 32, "JIGSAW_EDITOR"
    SMITHING_TABLE = 33, "SMITHING_TABLE"
    with value(since=503):
        CHEST_BOAT = 34, "CHEST_BOAT"
    with value(since=630):
        DECORATED_POT = 35, "DECORATED_POT"
        CRAFTER = 36
    with value(since=2193):
        DATA_DRIVEN_CONTAINER = 37, "DATA_DRIVEN_CONTAINER"
    with value(since=2225):
        DISC_PRESS = 38, "DISC_PRESS"
    with value(since=2259):
        VIRTUAL_CONTAINER = 39, "VIRTUAL_CONTAINER"


@packet(id=47)
class ContainerClosePacket:
    container_id: ContainerID = field(type=uint8)
    container_type: ContainerType = field(since=685)
    server_initiated_close: bool = field(since=419)


@packet(id=366, since=2259)
class VirtualContainerOpenPacket:
    container_id: ContainerID = field(type=uint8)
    session_id: uvarint64
    title: str
    slots: list[SerializedNetworkItemStackDescriptor]


@type(since=2259)
class VirtualContainerCloseKind(IntEnum, uint8):
    REQUEST = 0
    CLOSED = 1
    CONFIRMED = 2


@type(since=2259)
class VirtualContainerCloseCause(IntEnum, uint8):
    UNKNOWN = 0
    USER_CLOSED = 1
    SERVER_REQUESTED = 2
    USER_BUSY = 3
    CLIENT_NOT_READY = 4
    INVALID_CONTENTS = 5
    UI_CREATION_FAILED = 6
    UI_CANCELLED = 7


@packet(id=367, since=2259)
class VirtualContainerClosePacket:
    session_id: uvarint64
    kind: VirtualContainerCloseKind
    cause: VirtualContainerCloseCause


@packet(id=48)
class PlayerHotbarPacket:
    selected_slot: uvarint32
    container_id: ContainerID = field(type=uint8)
    should_select_slot: bool


@packet(id=51)
class ContainerSetDataPacket:
    container_id: ContainerID = field(type=uint8)
    id: varint32
    value: varint32


@packet(id=54)
class GuiDataPickItemPacket:
    item_name: str
    item_effect_name: str
    slot: int32


@packet(id=306, since=630)
class PlayerToggleCrafterSlotRequestPacket:
    pos_x: int32
    pos_y: int32
    pos_z: int32
    slot_index: int32 = field(type=uint8)
    is_disabled: bool


@packet(id=46)
class ContainerOpenPacket:
    container_id: ContainerID = field(type=uint8)
    type: ContainerType
    pos: NetworkBlockPosition = field(until=944)
    pos: BlockPos = field(since=944)
    entity_unique_id: ActorUniqueID


@packet(id=317, since=729)
class ContainerRegistryCleanupPacket:
    removed_containers: list[FullContainerName]


class InventoryLayout(IntEnum, int32):
    NONE = 0
    INVENTORY_ONLY = 1
    DEFAULT = 2
    RECIPE_BOOK_ONLY = 3
    COUNT = sentinel()


class InventoryLeftTabIndex(IntEnum, int32):
    NONE = 0
    RECIPE_CONSTRUCTION = 1
    RECIPE_EQUIPMENT = 2
    RECIPE_ITEMS = 3
    RECIPE_NATURE = 4
    RECIPE_SEARCH = 5
    SURVIVAL = 6
    COUNT = sentinel()


class InventoryRightTabIndex(IntEnum, int32):
    NONE = 0
    FULL_SCREEN = 1
    CRAFTING = 2
    ARMOR = 3
    COUNT = sentinel()


class InventoryOptions:
    left_inventory_tab: InventoryLeftTabIndex
    right_inventory_tab: InventoryRightTabIndex
    filtering: bool
    layout_inv: InventoryLayout
    layout_craft: InventoryLayout


@packet(id=307, since=630)
class SetPlayerInventoryOptionsPacket:
    inventory_options: InventoryOptions


class FurnaceLeftTabIndex(IntEnum, int32):
    NONE = 0
    RECIPE_FOOD = 1
    RECIPE_ITEMS = 2
    RECIPE_BLOCKS = 3
    RECIPE_SEARCH = 4
    INVENTORY = 5
    COUNT = sentinel()


class FurnaceLayout(IntEnum, int32):
    NONE = 0
    INVENTORY_ONLY = 1
    DEFAULT = 2
    COUNT = sentinel()


class FurnaceOptions:
    left_furnace_tab: FurnaceLeftTabIndex
    filtering: bool
    layout: FurnaceLayout


@packet(id=351, since=2193)
class SetPlayerFurnaceOptionsPacket:
    class FurnaceType(IntEnum, uint8):
        NONE = 0
        FURNACE = 1
        BLAST_FURNACE = 2
        SMOKER = 3
        COUNT = sentinel()

    furnace_type: FurnaceType
    furnace_options: FurnaceOptions


@packet(id=354, since=2225)
class ServerboundStonecutterSetRecipePacket:
    container_id: ContainerID = field(type=uint8)
    recipe_index: varint32


@packet(id=355, since=2225)
class ClientboundStonecutterSetRecipePacket:
    player_unique_id: ActorUniqueID
    container_id: ContainerID = field(type=uint8)
    recipe_index: varint32


@type(since=2225)
class CursorItemDragState(IntEnum, uint8):
    START = 0
    STOP = 1


@packet(id=358, since=2225)
class ServerboundCursorItemDragPacket:
    state: CursorItemDragState


@packet(id=80)
class UpdateTradePacket:
    container_id: ContainerID = field(type=uint8)
    type: ContainerType
    size: varint32
    merchant_timer: varint32 = field(until=354)
    trader_tier: varint32 = field(since=313)
    recipe_added_on_update: bool = field(until=354)
    entity_unique_id: ActorUniqueID
    last_trading_player: ActorUniqueID
    display_name: str
    with field(since=354):
        use_new_trade_screen: bool
        using_economy_trade: bool
    data: CompoundTag


@packet(id=81)
class UpdateEquipPacket:
    container_id: ContainerID = field(type=uint8)
    type: ContainerType
    size: varint32
    entity_unique_id: ActorUniqueID
    data: CompoundTag


@packet(id=31)
class MobEquipmentPacket:
    runtime_id: ActorRuntimeID
    item: ItemInstance = field(until=431)
    item: NetworkItemStackDescriptor = field(since=431, until=975)
    item: SerializedNetworkItemStackDescriptor = field(since=975)
    slot: int32 = field(type=uint8)
    selected_slot: int32 = field(type=uint8)
    container_id: ContainerID = field(type=uint8)


@packet(id=32, until=1001)
class MobArmorEquipmentPacket:
    runtime_id: ActorRuntimeID
    with field(until=431):
        head: ItemInstance
        torso: ItemInstance
        legs: ItemInstance
        feet: ItemInstance
    with field(since=431):
        head: NetworkItemStackDescriptor
        torso: NetworkItemStackDescriptor
        legs: NetworkItemStackDescriptor
        feet: NetworkItemStackDescriptor
    body: NetworkItemStackDescriptor = field(since=712)


@packet(id=32, since=1001)
class MobArmorEquipmentPacket:
    runtime_id: ActorRuntimeID
    head: SerializedNetworkItemStackDescriptor
    torso: SerializedNetworkItemStackDescriptor
    legs: SerializedNetworkItemStackDescriptor
    feet: SerializedNetworkItemStackDescriptor
    body: SerializedNetworkItemStackDescriptor
