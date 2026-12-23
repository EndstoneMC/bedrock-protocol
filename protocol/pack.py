"""Packets and types relating to resource and behaviour packs."""

import uuid
from enum import IntEnum
from typing import Literal

from protocol import field, int8, int32, packet, sentinel, type, uint8, uint16, uint32, uint64, value
from protocol.editor import EditorPackType
from protocol.level import Experiments

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


class SemVersion:
    version: str


class ContentIdentity:
    uuid: str


class PackIdVersion:
    id: str = field(until=766)
    id: uuid.UUID = field(since=766)
    version: SemVersion


class PackInfoData:
    pack_id_version: PackIdVersion
    pack_size: uint64
    content_key: str
    subpack_name: str
    content_identity: ContentIdentity
    has_scripts: bool = field(since=332)
    is_addon_pack: bool = field(since=712)
    is_ray_tracing_capable: bool = field(since=422)
    cdn_url: str = field(since=748)


class ResourcePackResponse(IntEnum, int8):
    CANCEL = 1
    DOWNLOADING = 2
    DOWNLOADING_FINISHED = 3
    RESOURCE_PACK_STACK_FINISHED = 4


@packet(id=6, until=2168)
class ResourcePacksInfoPacket:
    resource_pack_required: bool
    has_addon_packs: bool = field(since=662)
    has_scripts: bool = field(since=332)
    force_server_packs_enabled: bool = field(since=448, until=729)
    force_disable_vibrant_visuals: bool = field(since=818)
    world_template_id_and_version: PackIdVersion = field(since=766)
    behavior_packs: list[PackInfoData] = field(prefix=uint16, until=422)
    behavior_packs: list[PackInfoData] = field(prefix=uint16, since=422, until=729, exclude="is_ray_tracing_capable")
    resource_packs: list[PackInfoData] = field(prefix=uint16)
    pack_urls: list[PackUrl] = field(since=618, until=748)


@packet(id=6, since=2168)
class ResourcePacksInfoPacket:
    resource_pack_required: bool
    has_addon_packs: bool
    has_scripts: bool
    force_disable_vibrant_visuals: bool
    world_template_id_and_version: PackIdVersion
    resource_packs: list[PackInfoData]


@packet(id=8, until=2168)
class ResourcePackClientResponsePacket:
    response: ResourcePackResponse
    downloading_packs: list[str] = field(prefix=uint16)


@packet(id=8, since=2168)
class ResourcePackClientResponsePacket:
    class Cancel:
        response_type: Literal["cancel"]

    class Downloading:
        response_type: Literal["downloading"]
        downloading_packs: list[str]

    class DownloadingFinished:
        response_type: Literal["downloadingfinished"]

    class ResourcePackStackFinished:
        response_type: Literal["resourcepackstackfinished"]

    response: Cancel | Downloading | DownloadingFinished | ResourcePackStackFinished


@packet(id=329, since=844)
class ServerboundPackSettingChangePacket:
    pack_id: uuid.UUID
    setting_name: str
    setting_value: float | bool | str = field(until=2193)
    setting_value: float | bool | str | list[str] = field(since=2193)


class PackInstanceId:
    pack_id: str
    version: str
    subpack_name: str


@packet(id=7)
class ResourcePackStackPacket:
    texture_pack_required: bool
    add_on_ids_and_versions: list[PackInstanceId] = field(until=898)
    texture_pack_ids_and_versions: list[PackInstanceId]
    experimental: bool = field(since=313, until=419)
    base_game_version: str = field(since=388)
    experiments: Experiments = field(since=419)
    include_editor_packs: bool = field(since=671, until=2259)
    editor_pack_types: EditorPackType = field(since=2259)


class PackType(IntEnum, int8):
    INVALID = 0
    with value(until=388):
        RESOURCES = 1
        BEHAVIOR = 2
        WORLD_TEMPLATE = 3
        ADDON = 4
        SKINS = 5
        CACHED = 6
        COPY_PROTECTED = 7
    with value(since=388):
        ADDON = 1
        CACHED = 2
        COPY_PROTECTED = 3
        BEHAVIOR = 4
        PERSONA_PIECE = 5
        RESOURCES = 6
        SKINS = 7
        WORLD_TEMPLATE = 8
    with value(since=2259):
        MUSIC_TRACK = 9
    COUNT = sentinel()


@packet(id=82)
class ResourcePackDataInfoPacket:
    resource_name: str
    chunk_size: uint32
    nb_chunks: int32 = field(type=uint32)
    file_size: uint64
    file_hash: bytes
    with field(since=361):
        is_premium: bool
        pack_type: PackType


@packet(id=83)
class ResourcePackChunkDataPacket:
    resource_name: str
    chunk_id: int32 = field(type=uint32)
    byte_offset: uint64
    data: list[uint8] = field(prefix=uint32, until=388)
    data: bytes = field(since=388)


@packet(id=84, until=2168)
class ResourcePackChunkRequestPacket:
    resource_name: str
    chunk: int32 = field(type=uint32)


@packet(id=84, since=2168)
class ResourcePackChunkRequestPacket:
    resource_name: str
    chunk: int32


@packet(id=340, since=944)
class ResourcePacksReadyForValidationPacket:
    pass


@type(until=748)
class PackUrl:
    pack_id_and_version: str
    url: str
