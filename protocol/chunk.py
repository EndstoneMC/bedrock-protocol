"""Packets and types relating to chunk transfer and chunk radius."""

from enum import IntEnum

from protocol import (
    array,
    field,
    int8,
    int32,
    packet,
    type,
    uint8,
    uint16,
    uint32,
    uint64,
    uvarint32,
    value,
    varint32,
)
from protocol.common import BlockPos, DimensionType

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


class ChunkPos:
    x: varint32
    z: varint32


@packet(id=58, until=361)
class FullChunkDataPacket:
    pos: ChunkPos
    serialized_chunk: bytes


@packet(id=58, since=361, until=2168)
class LevelChunkPacket:
    class SubChunkMetadata:
        blob_id: uint64

    pos: ChunkPos
    dimension_id: DimensionType = field(since=649)
    sub_chunks_count: uvarint32
    client_request_sub_chunk_limit: int32 = field(
        type=uint16, since=486, when=lambda p: p.sub_chunks_count == 4294967294
    )
    cache_enabled: bool
    cache_metadata: list[SubChunkMetadata] = field(when=lambda p: p.cache_enabled)
    serialized_chunk: bytes


@packet(id=58, since=2168)
class LevelChunkPacket:
    class SubChunkMetadata:
        blob_id: uint64

    pos: ChunkPos
    dimension_id: DimensionType
    sub_chunks_count: uvarint32
    client_request_sub_chunk_limit: varint32 | None
    cache_enabled: bool
    cache_metadata: list[SubChunkMetadata]
    serialized_chunk: bytes
    is_client_biome_update: bool = field(since=2225)


@packet(id=174, since=471, until=486)
class SubChunkPacket:
    class HeightMapDataType(IntEnum, uint8):
        NO_DATA = 0
        HAS_DATA = 1
        ALL_TOO_HIGH = 2
        ALL_TOO_LOW = 3

    class SubChunkRequestResult(IntEnum, uint8):
        UNDEFINED = 0
        SUCCESS = 1
        LEVEL_CHUNK_DOESNT_EXIST = 2
        WRONG_DIMENSION = 3
        PLAYER_DOESNT_EXIST = 4
        INDEX_OUT_OF_BOUNDS = 5

    dimension_type: DimensionType
    sub_chunk_pos: SubChunkPos = field(cereal=False)
    serialized_sub_chunk: bytes
    result: SubChunkRequestResult = field(type=varint32)
    height_map_type: HeightMapDataType
    subchunk_height_map: array[array[int8, 16], 16] = field(
        when=lambda p: p.height_map_type == HeightMapDataType.HAS_DATA
    )
    cache_enabled: bool = field(since=475)
    blob_id: uint64 = field(since=475, when=lambda p: p.cache_enabled)


@packet(id=174, since=486, until=2168)
class SubChunkPacket:
    class HeightMapDataType(IntEnum, uint8):
        NO_DATA = 0
        HAS_DATA = 1
        ALL_TOO_HIGH = 2
        ALL_TOO_LOW = 3
        ALL_COPIED = value(4, since=818)

    class SubChunkRequestResult(IntEnum, uint8):
        UNDEFINED = 0
        SUCCESS = 1
        LEVEL_CHUNK_DOESNT_EXIST = 2
        WRONG_DIMENSION = 3
        PLAYER_DOESNT_EXIST = 4
        INDEX_OUT_OF_BOUNDS = 5
        SUCCESS_ALL_AIR = 6

    class HeightmapData:
        height_map_type: HeightMapDataType
        subchunk_height_map: array[array[int8, 16], 16] = field(
            when=lambda h: h.height_map_type == HeightMapDataType.HAS_DATA
        )
        with field(since=818):
            render_height_map_type: HeightMapDataType
            subchunk_render_height_map: array[array[int8, 16], 16] = field(
                when=lambda h: h.render_height_map_type == HeightMapDataType.HAS_DATA
            )

    class SubChunkPosOffset:
        x: int8
        y: int8
        z: int8

    class SubChunkPacketData:
        sub_chunk_pos_offset: SubChunkPosOffset
        result: SubChunkRequestResult
        serialized_sub_chunk: bytes = field(when=lambda d: d.result != SubChunkRequestResult.SUCCESS_ALL_AIR)
        height_map_data: HeightmapData
        blob_id: uint64

    class UncachedSubChunkPacketData:
        sub_chunk_pos_offset: SubChunkPosOffset
        result: SubChunkRequestResult
        serialized_sub_chunk: bytes
        height_map_data: HeightmapData

    cache_enabled: bool
    dimension_type: DimensionType
    center_pos: SubChunkPos = field(cereal=False)
    sub_chunk_data: list[SubChunkPacketData] = field(prefix=uint32, when=lambda p: p.cache_enabled)
    uncached_sub_chunk_data: list[UncachedSubChunkPacketData] = field(prefix=uint32, when=lambda p: not p.cache_enabled)


@packet(id=174, since=2168)
class SubChunkPacket:
    class HeightMapDataType(IntEnum, uint8):
        NO_DATA = 0
        HAS_DATA = 1
        ALL_TOO_HIGH = 2
        ALL_TOO_LOW = 3
        ALL_COPIED = 4

    class SubChunkRequestResult(IntEnum, uint8):
        UNDEFINED = 0
        SUCCESS = 1
        LEVEL_CHUNK_DOESNT_EXIST = 2
        WRONG_DIMENSION = 3
        PLAYER_DOESNT_EXIST = 4
        INDEX_OUT_OF_BOUNDS = 5
        SUCCESS_ALL_AIR = 6

    class HeightmapData:
        height_map_type: HeightMapDataType
        subchunk_height_map: array[array[int8, 16], 16] | None = field(until=2193)
        subchunk_height_map: array[list[int8], 16] | None = field(since=2193)
        render_height_map_type: HeightMapDataType
        subchunk_render_height_map: array[array[int8, 16], 16] | None = field(until=2193)
        subchunk_render_height_map: array[list[int8], 16] | None = field(since=2193)

    class SubChunkPosOffset:
        x: int8
        y: int8
        z: int8

    class SubChunkPacketData:
        sub_chunk_pos_offset: SubChunkPosOffset
        result: SubChunkRequestResult
        serialized_sub_chunk: bytes | None
        height_map_data: HeightmapData
        blob_id: uint64 | None

    cache_enabled: bool
    dimension_type: DimensionType
    center_pos: SubChunkPos
    sub_chunk_data: list[SubChunkPacketData]


@packet(id=175, since=471, until=486)
class SubChunkRequestPacket:
    dimension_type: DimensionType
    sub_chunk_pos: SubChunkPos = field(cereal=False)


@packet(id=175, since=486, until=1001)
class SubChunkRequestPacket:
    dimension_type: DimensionType
    center_pos: SubChunkPos
    sub_chunk_pos_offsets: list[SubChunkPacket.SubChunkPosOffset] = field(prefix=uint32)


@packet(id=175, since=1001)
class SubChunkRequestPacket:
    dimension_type: DimensionType
    sub_chunk_pos_offsets: list[SubChunkPacket.SubChunkPosOffset]
    center_pos: SubChunkPos


@packet(id=69)
class RequestChunkRadiusPacket:
    chunk_radius: varint32
    max_chunk_radius: uint8 = field(since=582)


@packet(id=70)
class ChunkRadiusUpdatedPacket:
    chunk_radius: varint32


@packet(id=121, since=313)
class NetworkChunkPublisherUpdatePacket:
    position: BlockPos
    radius: uvarint32
    server_built_chunks: list[ChunkPos] = field(prefix=uint32, since=544)


@type(since=471, until=1001)
class SubChunkPos:
    x: varint32
    y: varint32
    z: varint32


@type(since=1001)
class SubChunkPos:
    x: int32
    y: int32
    z: int32


@type(cereal=False, since=471, until=2168)
class SubChunkPos:
    x: varint32
    y: varint32
    z: varint32
