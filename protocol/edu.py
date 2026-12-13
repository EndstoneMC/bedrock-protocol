"""Packets and types relating to Education Edition."""

from enum import IntEnum

from protocol import field, int8, int32, packet, type, uint8, varint32
from protocol.actor import ActorRuntimeID
from protocol.level import EducationLevelSettings, EduSharedUriResource

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


@packet(id=150, since=407)
class CodeBuilderPacket:
    url: str
    should_open_code_builder: bool


@type(since=527)
class LessonAction(IntEnum, int8):
    START = 0
    COMPLETE = 1
    RESTART = 2


@packet(id=183, since=527)
class LessonProgressPacket:
    action: LessonAction = field(type=varint32)
    score: varint32
    activity_id: str


@packet(id=137, since=388)
class EducationSettingsPacket:
    education_level_settings: EducationLevelSettings


@packet(id=170, since=465)
class EduUriResourcePacket:
    edu_shared_uri_resource: EduSharedUriResource


class Operation(IntEnum, uint8):
    NONE = 0
    GET = 1
    SET = 2
    RESET = 3


class Category(IntEnum, uint8):
    NONE = 0
    CODE_STATUS = 1
    INSTANTIATION = 2


class CodeStatus(IntEnum, uint8):
    NONE = 0
    NOT_STARTED = 1
    IN_PROGRESS = 2
    PAUSED = 3
    ERROR = 4
    SUCCEEDED = 5


@packet(id=178, since=486)
class CodeBuilderSourcePacket:
    operation: Operation
    category: Category
    value: str = field(until=685)
    code_status: CodeStatus = field(since=685)


class AgentAnimation(IntEnum, uint8):
    ARM_SWING = 0
    SHRUG = 1


@packet(id=304, since=594)
class AgentAnimationPacket:
    anim: AgentAnimation
    runtime_id: ActorRuntimeID


@type(since=503)
class AgentActionType(IntEnum, int32):
    ATTACK = 1
    COLLECT = 2
    DESTROY = 3
    DETECT_REDSTONE = 4
    DETECT_OBSTACLE = 5
    DROP = 6
    DROP_ALL = 7
    INSPECT = 8
    INSPECT_DATA = 9
    INSPECT_ITEM_COUNT = 10
    INSPECT_ITEM_DETAIL = 11
    INSPECT_ITEM_SPACE = 12
    INTERACT = 13
    MOVE = 14
    PLACE_BLOCK = 15
    TILL = 16
    TRANSFER_ITEM_TO = 17
    TURN = 18


@packet(id=181, since=503)
class AgentActionEventPacket:
    request_id: str
    action: AgentActionType = field(type=int32)
    response: str
