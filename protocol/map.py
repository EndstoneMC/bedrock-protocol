"""Packets and types relating to maps and photos."""

from enum import IntEnum, auto

from protocol import field, int8, int32, int64, packet, type, uint8, uint16, uint32, uint64, uvarint32, value, varint32
from protocol.actor import ActorUniqueID
from protocol.common import BlockPos, Color
from protocol.network import NetworkBlockPosition

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


class MapItemTrackedActor:
    class Type(IntEnum, int32):
        ENTITY = 0
        BLOCK_ENTITY = 1
        OTHER = 2

    @type(until=2168)
    class UniqueId:
        type: Type = field(type=int32)
        key_entity_id: ActorUniqueID = field(when=lambda u: u.type == Type.ENTITY)
        key_block_pos: NetworkBlockPosition = field(until=944, when=lambda u: u.type == Type.BLOCK_ENTITY)
        key_block_pos: BlockPos = field(since=944, when=lambda u: u.type == Type.BLOCK_ENTITY)

    @type(since=2168)
    class UniqueId:
        type: Type = field(type=int32)
        key_entity_id: ActorUniqueID | None
        key_block_pos: BlockPos | None


@type(until=2168)
class MapDecoration:
    class Type(IntEnum, int8):
        MARKER_WHITE = 0
        MARKER_GREEN = 1
        MARKER_RED = 2
        MARKER_BLUE = 3
        X_WHITE = 4
        TRIANGLE_RED = 5
        SQUARE_WHITE = 6
        MARKER_SIGN = 7
        MARKER_PINK = 8
        MARKER_ORANGE = 9
        MARKER_YELLOW = 10
        MARKER_TEAL = 11
        TRIANGLE_GREEN = 12
        SMALL_SQUARE_WHITE = 13
        MANSION = 14
        MONUMENT = 15
        NO_DRAW = 16
        with value(since=622):
            VILLAGE_DESERT = 17
            VILLAGE_PLAINS = 18
            VILLAGE_SAVANNA = 19
            VILLAGE_SNOWY = 20
            VILLAGE_TAIGA = 21
            JUNGLE_TEMPLE = 22
            WITCH_HUT = 23
        with value(since=671):
            TRIAL_CHAMBERS = 24
        COUNT = auto()

    image: Type
    rotation: int8
    x: int8
    y: int8
    label: str
    color: Color = field(type=uvarint32)


@type(since=2168)
class MapDecoration:
    class Type(IntEnum, int8):
        MARKER_WHITE = 0
        MARKER_GREEN = 1
        MARKER_RED = 2
        MARKER_BLUE = 3
        X_WHITE = 4
        TRIANGLE_RED = 5
        SQUARE_WHITE = 6
        MARKER_SIGN = 7
        MARKER_PINK = 8
        MARKER_ORANGE = 9
        MARKER_YELLOW = 10
        MARKER_TEAL = 11
        TRIANGLE_GREEN = 12
        SMALL_SQUARE_WHITE = 13
        MANSION = 14
        MONUMENT = 15
        NO_DRAW = 16
        VILLAGE_DESERT = 17
        VILLAGE_PLAINS = 18
        VILLAGE_SAVANNA = 19
        VILLAGE_SNOWY = 20
        VILLAGE_TAIGA = 21
        JUNGLE_TEMPLE = 22
        WITCH_HUT = 23
        TRIAL_CHAMBERS = 24
        with value(since=2193):
            ABANDONED_CAMP = 25
            BURIED_ANCIENT_CITY = 26
            BURIED_MINESHAFT = 27
            DESERT_PYRAMID = 28
            WARM_OCEAN_RUINS = 29
        COUNT = auto()

    image: Type
    rotation: int8 = field(type=uint8)
    x: int8 = field(type=uint8)
    y: int8 = field(type=uint8)
    label: str
    color: Color = field(type=int32)


@packet(id=67, until=2168)
class ClientboundMapItemDataPacket:
    class Type(IntEnum, int32):
        INVALID = 0
        TEXTURE_UPDATE = 2
        DECORATION_UPDATE = 4
        CREATION = 8

    map_id: ActorUniqueID
    type: uvarint32
    dimension: uint8
    locked: bool = field(since=354)
    map_origin: BlockPos = field(since=544)
    map_ids: list[ActorUniqueID] = field(when=lambda p: p.type & 8 != 0)
    scale: int8 = field(when=lambda p: p.type & 14 != 0)
    with field(when=lambda p: p.type & 4 != 0):
        unique_ids: list[MapItemTrackedActor.UniqueId]
        decorations: list[MapDecoration]
    with field(when=lambda p: p.type & 2 != 0):
        width: varint32
        height: varint32
        start_x: varint32
        start_y: varint32
        map_pixels: list[uvarint32]


@packet(id=67, since=2168)
class ClientboundMapItemDataPacket:
    class Type(IntEnum, int32):
        INVALID = 0
        TEXTURE_UPDATE = 2
        DECORATION_UPDATE = 4
        CREATION = 8

    map_id: ActorUniqueID
    dimension: uint8
    locked: bool
    map_origin: BlockPos
    creation_map_ids: list[ActorUniqueID] | None
    scale: int8 | None
    unique_ids: list[MapItemTrackedActor.UniqueId] | None
    decorations: list[MapDecoration] | None
    width: varint32 | None
    height: varint32 | None
    start_x: varint32 | None
    start_y: varint32 | None
    map_pixels: list[uint32] | None


@packet(id=68)
class MapInfoRequestPacket:
    @type(since=544)
    class ClientPixelsProxy:
        pixel: uint32
        index: uint16

    map_id: ActorUniqueID
    client_pixels: list[ClientPixelsProxy] = field(prefix=uint32, since=544)


@packet(id=126, since=354, until=361)
class MapCreateLockedCopyPacketV1:
    original_map_id: ActorUniqueID
    new_map_id: ActorUniqueID


@packet(id=131, since=361)
class MapCreateLockedCopyPacket:
    original_map_id: ActorUniqueID
    new_map_id: ActorUniqueID


@packet(id=171, since=465)
class CreatePhotoPacket:
    id: ActorUniqueID = field(type=uint64)
    photo_name: str
    photo_item_name: str


@type(since=465)
class PhotoType(IntEnum, uint8):
    PORTFOLIO = 0
    PHOTO_ITEM = 1
    BOOK = 2


@packet(id=99)
class PhotoTransferPacket:
    photo_name: str
    photo_data: bytes
    book_id: str
    with field(since=465):
        type: PhotoType
        source_type: PhotoType
        owner_id: ActorUniqueID = field(type=int64)
        new_photo_name: str


@packet(id=324, since=786, until=898)
class PlayerVideoCapturePacket:
    class StartVideoCapture:
        frame_rate: uint32
        file_prefix: str

    class StopVideoCapture:
        pass

    action: bool
    with field(when=lambda p: p.action):
        frame_rate: uint32
        file_prefix: str


@packet(id=324, since=898)
class PlayerVideoCapturePacket:
    class StartVideoCapture:
        frame_rate: uint32
        file_prefix: str

    class StopVideoCapture:
        pass

    params: StartVideoCapture | StopVideoCapture = field(duplicate=2)
