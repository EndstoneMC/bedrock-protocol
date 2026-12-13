"""Packets and types relating to skins, persona pieces and emotes."""

import uuid
from enum import IntEnum, auto

from protocol import array, field, int8, int32, packet, sentinel, type, uint8, uint32, uvarint32, value
from protocol.actor import ActorRuntimeID
from protocol.common import Color

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


class ArmSizeType(IntEnum, uint8):
    SLIM = 0
    WIDE = 1
    COUNT = sentinel()
    UNKNOWN = 3


@type(until=2168)
class PieceType(IntEnum, uint32):
    UNKNOWN = 0, "persona_unknown"
    SKELETON = 1, "persona_skeleton"
    BODY = 2, "persona_body"
    SKIN = 3, "persona_skin"
    BOTTOM = 4, "persona_bottom"
    FEET = 5, "persona_feet"
    DRESS = 6, "persona_dress"
    TOP = 7, "persona_top"
    HIGH_PANTS = 8, "persona_high_pants"
    HANDS = 9, "persona_hand"
    OUTERWEAR = 10, "persona_outerwear"
    FACIAL_HAIR = 11, "persona_facial_hair"
    MOUTH = 12, "persona_mouth"
    EYES = 13, "persona_eyes"
    HAIR = 14, "persona_hair"
    HOOD = 15, "persona_hood"
    BACK = 16, "persona_back"
    FACE_ACCESSORY = 17, "persona_face_accessory"
    HEAD = 18, "persona_head"
    LEGS = 19, "persona_legs"
    LEFT_LEG = 20, "persona_left_leg"
    RIGHT_LEG = 21, "persona_right_leg"
    ARMS = 22, "persona_arms"
    LEFT_ARM = 23, "persona_left_arm"
    RIGHT_ARM = 24, "persona_right_arm"
    CAPES = 25, "persona_capes"
    CLASSIC_SKIN = 26, "persona_classic_skin"
    EMOTE = 27, "persona_emote"


@type(since=2168)
class PieceType(IntEnum, uint32):
    UNKNOWN = 0
    SKELETON = 1
    BODY = 2
    SKIN = 3
    BOTTOM = 4
    FEET = 5
    DRESS = 6
    TOP = 7
    HIGH_PANTS = 8, "High_Pants"
    HANDS = 9
    OUTERWEAR = 10
    FACIAL_HAIR = 11
    MOUTH = 12
    EYES = 13
    HAIR = 14
    HOOD = 15
    BACK = 16
    FACE_ACCESSORY = 17
    HEAD = 18
    LEGS = 19
    LEFT_LEG = 20
    RIGHT_LEG = 21
    ARMS = 22
    LEFT_ARM = 23
    RIGHT_ARM = 24
    CAPES = 25
    CLASSIC_SKIN = 26
    EMOTE = 27
    CO_CO = value(28, since=2225)
    UNSUPPORTED = auto()
    COUNT = sentinel()


class AnimatedTextureType(IntEnum, uint32):
    NONE = 0
    FACE = 1
    BODY_32X32 = 2
    BODY_128X128 = 3


class AnimationExpression(IntEnum, uint32):
    LINEAR = 0
    BLINKING = 1


class TrustedSkinFlag(IntEnum, int8):
    UNSET = 0
    FALSE = 1
    TRUE = 2


class SkinImage:
    width: uint32
    height: uint32
    image_bytes: bytes


@type(since=388, until=2168)
class AnimatedImageData:
    image_width: uint32
    image_height: uint32
    image_bytes: bytes
    type: AnimatedTextureType = field(type=uint32)
    frames: float
    animation_expression: AnimationExpression = field(type=uint32, since=419)


@type(since=2168)
class AnimatedImageData:
    image: SkinImage
    type: AnimatedTextureType
    frames: float
    animation_expression: AnimationExpression


@type(since=390, until=2168)
class SerializedPersonaPieceHandle:
    piece_id: str
    piece_type: PieceType = field(type=str)
    pack_id: str
    is_default_piece: bool
    product_id: str


@type(since=2168)
class SerializedPersonaPieceHandle:
    piece_id: str
    piece_type: PieceType = field(type=uint32)
    pack_id: uuid.UUID
    is_default_piece: bool
    product_id: str


@type(since=390, until=2168)
class TintMapColor:
    piece_type: PieceType = field(type=str)
    colors: list[Color] = field(type=str, prefix=uint32)


@type(since=2168)
class TintMapColor:
    colors: array[Color, 4] = field(type=int32)


@type(since=388, until=465)
class SerializedSkinRef:
    id: str
    play_fab_id: str = field(since=428)
    resource_patch: str
    image_width: uint32
    image_height: uint32
    image_bytes: bytes
    animated_image_data: list[AnimatedImageData] = field(prefix=uint32)
    cape_image_width: uint32
    cape_image_height: uint32
    cape_image_bytes: bytes
    geometry_data: str
    animation_data: str
    is_premium: bool
    is_persona: bool
    is_persona_cape_on_classic_skin: bool
    cape_id: str
    full_id: str
    with field(since=390):
        arm_size: ArmSizeType = field(type=str)
        skin_color: Color = field(type=str)
        persona_pieces: list[SerializedPersonaPieceHandle] = field(prefix=uint32)
        piece_tint_colors: list[TintMapColor] = field(prefix=uint32)


@type(since=465, until=2168)
class SerializedSkinRef:
    id: str
    play_fab_id: str
    resource_patch: str
    image_width: uint32
    image_height: uint32
    image_bytes: bytes
    animated_image_data: list[AnimatedImageData] = field(prefix=uint32)
    cape_image_width: uint32
    cape_image_height: uint32
    cape_image_bytes: bytes
    geometry_data: str
    geometry_data_min_engine_version: str
    animation_data: str
    cape_id: str
    full_id: str
    arm_size: ArmSizeType = field(type=str)
    skin_color: Color = field(type=str)
    persona_pieces: list[SerializedPersonaPieceHandle] = field(prefix=uint32)
    piece_tint_colors: list[TintMapColor] = field(prefix=uint32)
    is_premium: bool
    is_persona: bool
    is_persona_cape_on_classic_skin: bool
    is_primary_user: bool
    overrides_player_appearance: bool = field(since=568)


@type(since=2168)
class SerializedSkinRef:
    id: str
    play_fab_id: str = field(until=2225)
    resource_patch: str
    skin_image: SkinImage
    skin_animated_images: list[AnimatedImageData]
    cape_image: SkinImage
    geometry_data: str
    geometry_data_min_engine_version: str
    animation_data: str
    cape_id: str
    full_id: str
    arm_size_type: ArmSizeType
    skin_color: Color = field(type=int32)
    persona_pieces: list[SerializedPersonaPieceHandle]
    piece_tint_colors: dict[PieceType, TintMapColor] = field(type=str)
    is_premium: bool
    is_persona: bool
    is_persona_cape_on_classic_skin: bool
    is_primary_user: bool
    overrides_player_appearance: bool
    is_trusted_skin: TrustedSkinFlag = field(type=str)
    profile_hash: str


@packet(id=93, until=388)
class PlayerSkinPacket:
    uuid: uuid.UUID
    skin_id: str
    localized_new_skin_name: str
    localized_old_skin_name: str
    skin_data: bytes
    cape_data: bytes
    geometry_name: str
    geometry_data: str
    is_premium: bool


@packet(id=93, since=388, until=2168)
class PlayerSkinPacket:
    uuid: uuid.UUID
    skin: SerializedSkinRef
    localized_new_skin_name: str
    localized_old_skin_name: str
    trusted_skin: bool = field(since=390)


@packet(id=93, since=2168)
class PlayerSkinPacket:
    uuid: uuid.UUID
    skin: SerializedSkinRef
    localized_new_skin_name: str
    localized_old_skin_name: str


@packet(id=138, since=388)
class EmotePacket:
    class Flags(IntEnum, uint8):
        SERVER_SIDE = 1
        MUTE_EMOTE_CHAT = value(2, since=567)

    runtime_id: ActorRuntimeID
    piece_id: str
    emote_ticks: uvarint32 = field(since=729)
    with field(since=589):
        xuid: str
        platform_id: str
    flags: uint8


@packet(id=152, since=407)
class EmoteListPacket:
    runtime_id: ActorRuntimeID
    emote_piece_ids: list[uuid.UUID]
