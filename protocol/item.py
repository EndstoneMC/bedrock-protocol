"""Packets and types relating to items."""

from enum import IntEnum

from protocol import field, int16, int32, packet, sentinel, type, uint8, uint16, uvarint32, value, varint32, varint64
from protocol.common import BlockRuntimeId
from protocol.nbt import CompoundTag, LittleEndianCompoundTag

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


class HandSlot(IntEnum, uint8):
    MAINHAND = 0
    OFFHAND = 1
    COUNT = sentinel()


class ItemVersion(IntEnum, int32):
    LEGACY = 0
    DATA_DRIVEN = 1
    NONE = value(2, since=776)


@type(since=361)
class ItemData:
    name: str
    id: int16
    is_component_based: bool = field(since=419)
    with field(since=776):
        item_version: ItemVersion
        component_data: CompoundTag


class ItemComponentEntry:
    name: str
    component_data: CompoundTag


@packet(id=162, since=776)
class ItemRegistryPacket:
    items: list[ItemData]


@packet(id=176, since=486)
class PlayerStartItemCooldownPacket:
    item_category: str
    duration_ticks: varint32


class ReplacePage:
    page_index: varint32
    page_text: str
    photo_name: str


class AddPage:
    page_index: varint32
    page_text: str
    photo_name: str


class DeletePage:
    page_index: varint32


class SwapPages:
    page_index: varint32
    swap_with_index: varint32


class Finalize:
    title: str
    author: str
    xuid: str


@packet(id=97, until=924)
class BookEditPacket:
    action: BookEditAction
    book_slot: int32 = field(type=uint8)
    page_index_1: int32 = field(type=uint8, when=lambda p: p.action != BookEditAction.FINALIZE)
    page_index_2: int32 = field(type=uint8, when=lambda p: p.action == BookEditAction.SWAP_PAGES)

    with field(
        when=lambda p: p.action in {BookEditAction.REPLACE_PAGE, BookEditAction.ADD_PAGE, BookEditAction.FINALIZE}
    ):
        text_1: str
        text_2: str

    text_3: str = field(when=lambda p: p.action == BookEditAction.FINALIZE)


@packet(id=97, since=924)
class BookEditPacket:
    book_slot: varint32
    operation: ReplacePage | AddPage | DeletePage | SwapPages | Finalize


@type(since=582)
class TrimPattern:
    item_name: str
    pattern_id: str


@type(since=582)
class TrimMaterial:
    material_id: str
    color: str
    item_name: str


@packet(id=302, since=582)
class TrimDataPacket:
    trim_patterns: list[TrimPattern]
    trim_materials: list[TrimMaterial]


class ItemStackNetId:
    raw_id: varint32


class ItemStackRequestId:
    raw_id: varint32


class ItemStackLegacyRequestId:
    raw_id: varint32


type ItemStackNetIdVariant = ItemStackNetId | ItemStackRequestId | ItemStackLegacyRequestId
type CreativeItemNetId = uvarint32


@type(until=431)
class ItemInstance:
    id: varint32

    with field(when=lambda i: i.id != 0 and i.id != -1):
        aux_value: varint32
        nbt_size: uint16 = field(until=332)
        nbt_size: int16 = field(since=332)
        nbt_version: uint8 = field(since=332, when=lambda i: i.nbt_size == -1)
        tag: CompoundTag = field(since=332, when=lambda i: i.nbt_size == -1)
        legacy_tag: LittleEndianCompoundTag = field(until=332, when=lambda i: i.nbt_size != 0)
        legacy_tag: LittleEndianCompoundTag = field(since=332, when=lambda i: i.nbt_size != -1 and i.nbt_size != 0)
        can_place_on: list[str] = field(prefix=varint32)
        can_destroy: list[str] = field(prefix=varint32)
        blocking_ticks: varint64 = field(since=340, until=419, when=lambda i: i.id == 513)
        blocking_ticks: varint64 = field(since=419, when=lambda i: i.id == 355)


class NetworkItemStackDescriptor:
    id: varint32

    with field(when=lambda d: d.id != 0 and d.id != -1):
        stack_size: uint16
        aux_value: uvarint32
        net_id_variant: ItemStackNetId | None
        block_runtime_id: BlockRuntimeId = field(type=varint32)
        user_data_buffer: bytes


@type(until=2168)
class SerializedNetworkItemStackDescriptor:
    id: int16
    stack_size: uint16
    aux_value: uvarint32
    net_id_variant: ItemStackNetIdVariant | None
    block_runtime_id: BlockRuntimeId
    user_data_buffer: bytes


@type(since=2168)
class SerializedNetworkItemStackDescriptor:
    id: int16
    stack_size: uint16
    aux_value: uvarint32
    net_id_variant: varint32 | None
    block_runtime_id: BlockRuntimeId
    user_data_buffer: bytes


class CreativeItemCategory(IntEnum, uint8):
    ALL = 0
    CONSTRUCTION = 1
    NATURE = 2
    EQUIPMENT = 3
    ITEMS = 4
    ITEM_COMMAND_ONLY = 5
    UNDEFINED = 6
    NUM_CATEGORIES = sentinel()


@type(until=2168)
class SerializedNetworkItemInstanceDescriptor:
    id: varint32

    with field(when=lambda d: d.id != 0 and d.id != -1):
        stack_size: uint16
        aux_value: uvarint32
        block_runtime_id: BlockRuntimeId = field(type=varint32)
        user_data_buffer: bytes


@type(since=2168)
class SerializedNetworkItemInstanceDescriptor:
    id: varint32
    stack_size: uint16
    aux_value: uvarint32
    block_runtime_id: varint32
    user_data_buffer: bytes


@type(since=776, until=2168)
class CreativeGroupInfoPayload:
    creative_item_category: CreativeItemCategory = field(type=int32)
    name: str
    icon: SerializedNetworkItemInstanceDescriptor


@type(since=2168)
class CreativeGroupInfoPayload:
    creative_item_category: CreativeItemCategory
    name: str
    icon: SerializedNetworkItemInstanceDescriptor


class CreativeItemEntryPayload:
    creative_item_net_id: CreativeItemNetId
    item_descriptor: ItemInstance = field(until=431)
    item_descriptor: SerializedNetworkItemInstanceDescriptor = field(since=431)
    group_index: uvarint32 = field(since=776)


@packet(id=145, since=407)
class CreativeContentPacket:
    groups: list[CreativeGroupInfoPayload] = field(since=776)
    entries: list[CreativeItemEntryPayload]


@packet(id=142, since=388)
class CompletedUsingItemPacket:
    item_id: int16
    item_use_method: int32


@type(since=554, until=2168)
class ItemDescriptor:
    class InternalType(IntEnum, uint8):
        INVALID = 0
        DEFAULT = 1
        MOLANG = 2
        ITEM_TAG = 3
        DEFERRED = 4
        COMPLEX_ALIAS = value(5, since=575)

    internal_type: InternalType
    id: int16 = field(when=lambda d: d.internal_type == InternalType.DEFAULT)
    name: str = field(
        until=575,
        when=lambda d: d.internal_type in {InternalType.MOLANG, InternalType.ITEM_TAG, InternalType.DEFERRED},
    )
    name: str = field(
        since=575,
        when=lambda d: (
            d.internal_type
            in {InternalType.MOLANG, InternalType.ITEM_TAG, InternalType.DEFERRED, InternalType.COMPLEX_ALIAS}
        ),
    )
    molang_version: uint8 = field(when=lambda d: d.internal_type == InternalType.MOLANG)
    aux_value: int16 = field(
        when=lambda d: (
            d.internal_type == InternalType.DEFERRED or (d.internal_type == InternalType.DEFAULT and d.id != 0)
        )
    )


@type(until=924)
class BookEditAction(IntEnum, uint8):
    REPLACE_PAGE = 0
    ADD_PAGE = 1
    DELETE_PAGE = 2
    SWAP_PAGES = 3
    FINALIZE = 4


@packet(id=162, since=419, until=776)
class ItemComponentPacket:
    items: list[ItemComponentEntry]
