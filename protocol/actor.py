"""Packets and types relating to actors."""

import uuid
from enum import IntEnum, auto
from typing import Literal

from protocol import (
    field,
    int8,
    int16,
    int32,
    int64,
    packet,
    sentinel,
    type,
    uint8,
    uint64,
    uvarint32,
    uvarint64,
    value,
    varint32,
    varint64,
)
from protocol.common import BlockPos, Vec2, Vec3
from protocol.item import HandSlot, ItemInstance, NetworkItemStackDescriptor, SerializedNetworkItemStackDescriptor
from protocol.molang import MolangVersion
from protocol.nbt import CompoundTag
from protocol.network import NetworkBlockPosition

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


type ActorUniqueID = varint64
type ActorRuntimeID = uvarint64
type PlayerInputTick = uvarint64


class ActorFlags(IntEnum, int32):
    ONFIRE = 0
    SNEAKING = 1
    RIDING = 2
    SPRINTING = 3
    USINGITEM = 4
    INVISIBLE = 5
    TEMPTED = 6
    INLOVE = 7
    SADDLED = 8
    POWERED = 9
    IGNITED = 10
    BABY = 11
    CONVERTING = 12
    CRITICAL = 13
    CAN_SHOW_NAME = 14
    ALWAYS_SHOW_NAME = 15
    NOAI = 16
    SILENT = 17
    WALLCLIMBING = 18
    CANCLIMB = 19
    CANSWIM = 20
    CANFLY = 21
    CANWALK = 22
    RESTING = 23
    SITTING = 24
    ANGRY = 25
    INTERESTED = 26
    CHARGED = 27
    TAMED = 28
    with value(since=291):
        ORPHANED = 29
    LEASHED = auto()
    SHEARED = auto()
    GLIDING = auto()
    ELDER = auto()
    MOVING = auto()
    BREATHING = auto()
    CHESTED = auto()
    STACKABLE = auto()
    SHOW_BOTTOM = auto()
    STANDING = auto()
    SHAKING = auto()
    IDLING = auto()
    CASTING = auto()
    CHARGING = auto()
    WASD_CONTROLLED = auto()
    CAN_POWER_JUMP = auto()
    with value(since=560):
        CAN_DASH = 46
    LINGERING = auto()
    HAS_COLLISION = auto()
    HAS_GRAVITY = auto()
    FIRE_IMMUNE = auto()
    DANCING = auto()
    ENCHANTED = auto()
    RETURNTRIDENT = auto()
    CONTAINER_IS_PRIVATE = auto()
    IS_TRANSFORMING = auto()
    DAMAGENEARBYMOBS = auto()
    SWIMMING = auto()
    BRIBED = auto()
    IS_PREGNANT = auto()
    LAYING_EGG = auto()
    PASSENGER_CAN_PICK = auto()
    with value(since=313):
        TRANSITION_SITTING = auto()
        EATING = auto()
        LAYING_DOWN = auto()
        SNEEZING = auto()
        TRUSTING = auto()
        ROLLING = auto()
        SCARED = auto()
        IN_SCAFFOLDING = auto()
        OVER_SCAFFOLDING = auto()
        DESCEND_THROUGH_BLOCK = auto()
    with value(since=340):
        BLOCKING = auto()
        TRANSITION_BLOCKING = auto()
        BLOCKED_USING_SHIELD = auto()
    with value(since=354):
        BLOCKED_USING_DAMAGED_SHIELD = auto()
    with value(since=340):
        SLEEPING = auto()
        WANTS_TO_WAKE = auto()
        TRADE_INTEREST = auto()
        DOOR_BREAKER = auto()
        BREAKING_OBSTRUCTION = auto()
        DOOR_OPENER = auto()
    with value(since=354):
        IS_ILLAGER_CAPTAIN = auto()
        STUNNED = auto()
        ROARING = auto()
        DELAYED_ATTACK = auto()
        IS_AVOIDING_MOBS = auto()
    with value(since=407):
        IS_AVOIDING_BLOCK = auto()
    with value(since=354):
        FACING_TARGET_TO_RANGE_ATTACK = auto()
        HIDDEN_WHEN_INVISIBLE = auto()
    with value(since=388):
        IS_IN_UI = auto()
        STALKING = auto()
        EMOTING = auto()
        CELEBRATING = auto()
    with value(since=407):
        ADMIRING = auto()
        CELEBRATING_SPECIAL = auto()
        OUT_OF_CONTROL = auto()
        RAM_ATTACK = auto()
    with value(since=440):
        PLAYING_DEAD = auto()
    with value(since=448):
        IN_ASCENDABLE_BLOCK = auto()
        OVER_DESCENDABLE_BLOCK = auto()
    with value(since=486):
        CROAKING = auto()
        EAT_MOB = auto()
    with value(since=503):
        JUMP_GOAL_JUMP = auto()
        EMERGING = auto()
        SNIFFING = auto()
        DIGGING = auto()
    with value(since=527):
        SONIC_BOOM = auto()
    with value(since=560):
        HAS_DASH_COOLDOWN = auto()
        PUSH_TOWARDS_CLOSEST_SPACE = auto()
    with value(since=575):
        DEPRECATED_1 = value(110, deprecated=True)
        DEPRECATED_2 = value(111, deprecated=True)
        DEPRECATED_3 = value(112, deprecated=True)
        SEARCHING = 113
    with value(since=594):
        CRAWLING = 114
    with value(since=622):
        TIMER_FLAG_1 = 115
        TIMER_FLAG_2 = 116
        TIMER_FLAG_3 = 117
    with value(since=671):
        BODY_ROTATION_BLOCKED = 118
    with value(since=776):
        RENDERS_WHEN_INVISIBLE = 119
    with value(since=786):
        ROTATION_AXIS_ALIGNED = 120
        COLLIDABLE = 121
        WASD_FREE_CAMERA_CONTROLLED = 122
    with value(since=800):
        DOES_SERVER_AUTH_ONLY_DISMOUNT = 123
    with value(since=818):
        BODY_ROTATION_ALWAYS_FOLLOWS_HEAD = 124
    with value(since=844):
        CAN_USE_VERTICAL_MOVEMENT_ACTION = 125
    with value(since=898):
        ROTATION_LOCKED_TO_VEHICLE = 126
    with value(since=975):
        USES_LEGACY_FRICTION = 127
        USES_UNIFORM_AIR_DRAG = 128
        NAMEPLATE_DEPTH_TESTED = 129
    with value(since=2168):
        NOT_PICKABLE_FROM_INSIDE = 130
    with value(since=2259):
        USING_ITEM_IN_OFFHAND = 131
        HIDE_ARMOR = 132
    COUNT = auto()


class ActorDataIDs(IntEnum, uint8):
    RESERVED_0 = 0
    STRUCTURAL_INTEGRITY = 1
    VARIANT = 2
    COLOR_INDEX = 3
    NAME = 4
    OWNER = 5
    TARGET = 6
    AIR_SUPPLY = 7
    EFFECT_COLOR = 8
    RESERVED_009 = 9
    RESERVED_010 = 10
    HURT = 11
    HURT_DIR = 12
    ROW_TIME_LEFT = 13
    ROW_TIME_RIGHT = 14
    VALUE = 15
    DISPLAY_TILE_RUNTIME_ID = 16
    DISPLAY_OFFSET = 17
    CUSTOM_DISPLAY = 18
    SWELL = 19
    OLD_SWELL = 20
    SWELL_DIR = 21
    CHARGE_AMOUNT = 22
    DEPRECATED_CARRY_BLOCK_RUNTIME_ID = value(23, deprecated=True)
    CLIENT_EVENT = 24
    USING_ITEM = 25
    PLAYER_FLAGS = 26
    PLAYER_INDEX = 27
    BED_POSITION = 28
    X_POWER = 29
    Y_POWER = 30
    Z_POWER = 31
    AUX_POWER = 32
    FISHX = 33
    FISHZ = 34
    FISHANGLE = 35
    AUX_VALUE_DATA = 36
    LEASH_HOLDER = 37
    RESERVED_038 = 38
    with value(until=340):
        INTERACT_TEXT = 39
    with value(since=340):
        HAS_NPC = 39
    with value(since=354, until=361):
        SKIN_ID = 40
    NPC_DATA = auto()
    ACTIONS = auto()
    AIR_SUPPLY_MAX = auto()
    MARK_VARIANT = auto()
    CONTAINER_TYPE = auto()
    CONTAINER_SIZE = auto()
    CONTAINER_STRENGTH_MODIFIER = auto()
    BLOCK_TARGET = auto()
    INV = auto()
    TARGET_A = auto()
    TARGET_B = auto()
    TARGET_C = auto()
    AERIAL_ATTACK = auto()
    RESERVED_053 = auto()
    RESERVED_054 = auto()
    FUSE_TIME = auto()
    RESERVED_056 = auto()
    SEAT_LOCK_PASSENGER_ROTATION = auto()
    SEAT_LOCK_PASSENGER_ROTATION_DEGREES = auto()
    SEAT_ROTATION_OFFSET = auto()
    with value(since=428):
        SEAT_ROTATION_OFFSET_DEGREES = 60
    DATA_RADIUS = auto()
    DATA_WAITING = auto()
    DATA_PARTICLE = auto()
    PEEK_ID = auto()
    ATTACH_FACE = auto()
    ATTACHED = auto()
    ATTACH_POS = auto()
    TRADE_TARGET = auto()
    CAREER = auto()
    HAS_COMMAND_BLOCK = auto()
    COMMAND_NAME = auto()
    LAST_COMMAND_OUTPUT = auto()
    TRACK_COMMAND_OUTPUT = auto()
    RESERVED_074 = auto()
    STRENGTH = auto()
    STRENGTH_MAX = auto()
    DATA_SPELL_CASTING_COLOR = auto()
    DATA_LIFETIME_TICKS = auto()
    POSE_INDEX = auto()
    DATA_TICK_OFFSET = auto()
    NAMETAG_ALWAYS_SHOW = auto()
    COLOR_2_INDEX = auto()
    NAME_AUTHOR = auto()
    SCORE = auto()
    BALLOON_ANCHOR = auto()
    PUFFED_STATE = auto()
    BUBBLE_TIME = auto()
    with value(since=291):
        AGENT = auto()
    with value(since=313):
        SITTING_AMOUNT = auto()
        SITTING_AMOUNT_PREVIOUS = auto()
        EATING_COUNTER = auto()
        RESERVED_092 = auto()
        LAYING_AMOUNT = auto()
        LAYING_AMOUNT_PREVIOUS = auto()
    with value(since=332):
        DATA_DURATION = auto()
    with value(since=332, until=354):
        DATA_SPAWN_TIME_DEPRECATED = value(95, deprecated=True)
    with value(since=354, until=361):
        DATA_SPAWN_TIME_DEPRECATED = value(96, deprecated=True)
    with value(since=361, until=428):
        DATA_SPAWN_TIME_DEPRECATED = value(95, deprecated=True)
    with value(since=428):
        DATA_SPAWN_TIME_DEPRECATED = value(96, deprecated=True)
    with value(since=332):
        DATA_CHANGE_RATE = auto()
        DATA_CHANGE_ON_PICKUP = auto()
        DATA_PICKUP_COUNT = auto()
    with value(since=340):
        INTERACT_TEXT = auto()
        TRADE_TIER = auto()
        MAX_TRADE_TIER = auto()
    with value(since=354):
        TRADE_EXPERIENCE = auto()
    with value(since=361):
        SKIN_ID = auto()
        SPAWNING_FRAMES = auto()
        COMMAND_BLOCK_TICK_DELAY = auto()
        COMMAND_BLOCK_EXECUTE_ON_FIRST_TICK = auto()
        AMBIENT_SOUND_INTERVAL = auto()
        AMBIENT_SOUND_INTERVAL_RANGE = auto()
        AMBIENT_SOUND_EVENT_NAME = auto()
    with value(since=388):
        FALL_DAMAGE_MULTIPLIER = auto()
        NAME_RAW_TEXT = auto()
        RESERVED_113 = auto()
    with value(since=407):
        LOW_TIER_CURED_TRADE_DISCOUNT = auto()
        HIGH_TIER_CURED_TRADE_DISCOUNT = auto()
        NEARBY_CURED_TRADE_DISCOUNT = auto()
        NEARBY_CURED_DISCOUNT_TIME_STAMP = auto()
        HITBOX = auto()
        IS_BUOYANT = auto()
    with value(since=407, until=428):
        BUOYANCY_DATA = 119
    with value(since=428, until=440):
        FREEZING_EFFECT_STRENGTH = 120
        BUOYANCY_DATA = 121
        GOAT_HORN_COUNT = 122
        BASE_RUNTIME_ID = 123
    with value(since=440, until=557):
        UPDATE_PROPERTIES = 120
    with value(since=440):
        FREEZING_EFFECT_STRENGTH = auto()
        BUOYANCY_DATA = auto()
        GOAT_HORN_COUNT = auto()
        BASE_RUNTIME_ID = auto()
    with value(since=503):
        MOVEMENT_SOUND_DISTANCE_OFFSET = auto()
        HEARTBEAT_INTERVAL_TICKS = auto()
        HEARTBEAT_SOUND_EVENT = auto()
    with value(since=527):
        PLAYER_LAST_DEATH_POS = auto()
        PLAYER_LAST_DEATH_DIMENSION = auto()
        PLAYER_HAS_DIED = auto()
    with value(since=594):
        COLLISION_BOX = 130
    with value(since=685):
        VISIBLE_MOB_EFFECTS = 131
    with value(since=776):
        FILTERED_NAME = 132
        ENTER_BED_POSITION = 133
    with value(since=800):
        SEAT_THIRD_PERSON_CAMERA_RADIUS = 134
        SEAT_CAMERA_RELAX_DISTANCE_SMOOTHING = 135
    with value(since=924):
        AIM_ASSIST_PRIORITY_PRESET_ID = 136
        AIM_ASSIST_PRIORITY_CATEGORY_ID = 137
        AIM_ASSIST_PRIORITY_ACTOR_ID = 138
    with value(since=975):
        RESERVED_139 = 139
        NAMEPLATE_RENDER_DISTANCE_MAX = 140
    with value(since=2225):
        INTERACTION_RESULT = 141
    with value(since=2259):
        LAST_COMMAND_OUTPUT_IS_RAW_MESSAGE = 142
    COUNT = auto()


class DataItemType(IntEnum, uint8):
    BYTE = 0
    SHORT = 1
    INT = 2
    FLOAT = 3
    STRING = 4
    ITEM_STACK = value(5, until=361)
    COMPOUND_TAG = value(5, since=361)
    POS = 6
    INT64 = 7
    VEC3 = 8
    UNKNOWN = 9


class DataItemBytePayload:
    type: Literal[DataItemType.BYTE] = field(since=2168)
    value: int8


class DataItemShortPayload:
    type: Literal[DataItemType.SHORT] = field(since=2168)
    value: int16


class DataItemIntPayload:
    type: Literal[DataItemType.INT] = field(since=2168)
    value: varint32


class DataItemFloatPayload:
    type: Literal[DataItemType.FLOAT] = field(since=2168)
    value: float


class DataItemStringPayload:
    type: Literal[DataItemType.STRING] = field(since=2168)
    value: str


@type(until=361)
class DataItemStackPayload:
    value: ItemInstance


@type(since=361)
class DataItemCompoundTagPayload:
    type: Literal[DataItemType.COMPOUND_TAG] = field(since=2168)
    value: CompoundTag


class DataItemPosPayload:
    type: Literal[DataItemType.POS] = field(since=2168)
    value: BlockPos


class DataItemInt64Payload:
    type: Literal[DataItemType.INT64] = field(since=2168)
    value: varint64


class DataItemVec3Payload:
    type: Literal[DataItemType.VEC3] = field(since=2168)
    value: Vec3


@type(until=361)
class DataItemEntry:
    id: uvarint32
    payload: (
        DataItemBytePayload
        | DataItemShortPayload
        | DataItemIntPayload
        | DataItemFloatPayload
        | DataItemStringPayload
        | DataItemStackPayload
        | DataItemPosPayload
        | DataItemInt64Payload
        | DataItemVec3Payload
    )


@type(since=361)
class DataItemEntry:
    id: uvarint32
    payload: (
        DataItemBytePayload
        | DataItemShortPayload
        | DataItemIntPayload
        | DataItemFloatPayload
        | DataItemStringPayload
        | DataItemCompoundTagPayload
        | DataItemPosPayload
        | DataItemInt64Payload
        | DataItemVec3Payload
    )


class SynchedActorData:
    class CopyableDataList:
        data: list[DataItemEntry]


@type(since=557)
class PropertySyncData:
    class PropertySyncIntEntry:
        property_index: uvarint32
        data: varint32

    class PropertySyncFloatEntry:
        property_index: uvarint32
        data: float

    int_entries: list[PropertySyncIntEntry]
    float_entries: list[PropertySyncFloatEntry]


class SyncedAttribute:
    name: str
    min_value: float
    current_value: float
    max_value: float


class ActorLinkType(IntEnum, uint8):
    NONE = 0
    RIDING = 1
    PASSENGER = 2


class ActorLink:
    a: ActorUniqueID
    b: ActorUniqueID
    type: ActorLinkType
    immediate: bool
    passenger_initiated: bool = field(since=407)
    vehicle_angular_velocity: float = field(since=712)


class PassengerOfBlockArguments:
    class EmoteType(IntEnum, uint8):
        STANDING = 0
        RIDING = 1
        LAYING = 2

    block_pos: BlockPos
    offset: Vec3
    rotation: float
    rotation_limit: float
    emote: EmoteType
    block_type: uint64 = field(since=2259)
    pack_uuid: uuid.UUID = field(since=2259)


@packet(id=13)
class AddActorPacket:
    entity_id: ActorUniqueID
    runtime_id: ActorRuntimeID
    actor_type: ActorType = field(type=uvarint32, until=313)
    actor_type: str = field(since=313)
    pos: Vec3
    velocity: Vec3
    rot: Vec2
    y_head_rotation: float
    y_body_rotation: float = field(since=534)
    attributes: list[SyncedAttribute]
    data: SynchedActorData.CopyableDataList
    synched_properties: PropertySyncData = field(since=557)
    links: list[ActorLink]
    passenger_of_block_data: PassengerOfBlockArguments | None = field(since=2225)


@packet(id=39)
class SetActorDataPacket:
    id: ActorRuntimeID
    packed_items: SynchedActorData.CopyableDataList
    synched_properties: PropertySyncData = field(since=557)
    tick: PlayerInputTick = field(since=419)


class ActorType(IntEnum, int32):
    UNDEFINED = 1
    TYPE_MASK = 255
    MOB = 256
    PATHFINDER_MOB = 768
    MONSTER = value(33557248, until=313)
    MONSTER = value(2816, since=313)
    ANIMAL = 4864
    TAMABLE_ANIMAL = 21248
    AMBIENT = 33024
    with value(since=924):
        UNDEAD = 65792
    UNDEAD_MONSTER = value(33622784, until=313)
    UNDEAD_MONSTER = value(68352, since=313)
    ZOMBIE_MONSTER = value(33753856, until=313)
    ZOMBIE_MONSTER = value(199424, since=313)
    ARTHROPOD = 264960
    MINECART = 524288
    SKELETON_MONSTER = 1116928
    EQUINE_ANIMAL = 2118400
    PROJECTILE = 4194304
    ABSTRACT_ARROW = 8388608
    WATER_ANIMAL = value(16786176, until=313)
    WATER_ANIMAL = value(8960, since=313)
    with value(since=340):
        VILLAGER_BASE = 16777984
    CHICKEN = 4874
    COW = 4875
    PIG = 4876
    SHEEP = 4877
    WOLF = 21262
    with value(until=340):
        VILLAGER = 783
    with value(since=340):
        VILLAGER = 16777999
    MUSHROOM_COW = 4880
    with value(until=313):
        SQUID = 16786193
    with value(since=313):
        SQUID = 8977
    RABBIT = 4882
    with value(until=313):
        BAT = 33587475
    with value(since=313):
        BAT = 33043
    IRON_GOLEM = 788
    SNOW_GOLEM = 789
    OCELOT = 21270
    HORSE = 2118423
    POLAR_BEAR = 4892
    LLAMA = 4893
    PARROT = 21278
    with value(until=313):
        DOLPHIN = 16786207
    with value(since=313):
        DOLPHIN = 8991
    DONKEY = 2118424
    MULE = 2118425
    with value(until=313):
        SKELETON_HORSE = 35740442
        ZOMBIE_HORSE = 35740443
    with value(since=313, until=924):
        SKELETON_HORSE = 2186010
        ZOMBIE_HORSE = 2186011
    with value(since=924):
        SKELETON_HORSE = 2183962
        ZOMBIE_HORSE = 2183963
    with value(until=313):
        ZOMBIE = 33753888
        CREEPER = 33557281
        SKELETON = 34671394
        SPIDER = 33819427
        PIG_ZOMBIE = 33622820
        SLIME = 33557285
        ENDER_MAN = 33557286
        SILVERFISH = 33819431
        CAVE_SPIDER = 33819432
        GHAST = 33557289
        LAVA_SLIME = 33557290
        BLAZE = 33557291
        ZOMBIE_VILLAGER = 33753900
        WITCH = 33557293
        STRAY = 34671406
        HUSK = 33753903
        WITHER_SKELETON = 34671408
        GUARDIAN = 33557297
        ELDER_GUARDIAN = 33557298
    with value(since=313):
        ZOMBIE = 199456
        CREEPER = 2849
        SKELETON = 1116962
        SPIDER = 264995
        PIG_ZOMBIE = 68388
        SLIME = 2853
        ENDER_MAN = 2854
        SILVERFISH = 264999
        CAVE_SPIDER = 265000
        GHAST = 2857
        LAVA_SLIME = 2858
        BLAZE = 2859
        ZOMBIE_VILLAGER = 199468
        WITCH = 2861
        STRAY = 1116974
        HUSK = 199471
        WITHER_SKELETON = 1116976
        GUARDIAN = 2865
        ELDER_GUARDIAN = 2866
    NPC = 307
    with value(until=313):
        WITHER_BOSS = 33622836
        DRAGON = 33557301
        SHULKER = 33557302
        ENDERMITE = 33819447
    with value(since=313):
        WITHER_BOSS = 68404
        DRAGON = 2869
        SHULKER = 2870
        ENDERMITE = 265015
    AGENT = 312
    with value(until=313):
        VINDICATOR = 33557305
        PHANTOM = 33622842
    with value(since=313):
        VINDICATOR = 2873
        PHANTOM = 68410
    with value(since=340):
        ILLAGER_BEAST = 2875
    ARMOR_STAND = 317
    TRIPOD_CAMERA = 318
    PLAYER = 319
    ITEM_ENTITY = 64
    PRIMED_TNT = 65
    FALLING_BLOCK = 66
    MOVING_BLOCK = 67
    EXPERIENCE_POTION = 4194372
    EXPERIENCE = 69
    EYE_OF_ENDER = 70
    ENDER_CRYSTAL = 71
    FIREWORKS_ROCKET = 72
    TRIDENT = 12582985
    TURTLE = 4938
    CAT = value(21323, since=313)
    SHULKER_BULLET = 4194380
    FISHING_HOOK = 77
    CHALKBOARD = 78
    DRAGON_FIREBALL = 4194383
    ARROW = 12582992
    SNOWBALL = 4194385
    THROWN_EGG = 4194386
    PAINTING = 83
    LARGE_FIREBALL = 4194389
    THROWN_POTION = 4194390
    ENDERPEARL = 4194391
    LEASH_KNOT = 88
    WITHER_SKULL = 4194393
    BOAT_RIDEABLE = 90
    WITHER_SKULL_DANGEROUS = 4194395
    LIGHTNING_BOLT = 93
    SMALL_FIREBALL = 4194398
    AREA_EFFECT_CLOUD = 95
    LINGERING_POTION = 4194405
    LLAMA_SPIT = 4194406
    EVOCATION_FANG = 4194407
    with value(until=313):
        EVOCATION_ILLAGER = 33557352
        VEX = 33557353
    with value(since=313):
        EVOCATION_ILLAGER = 2920
        VEX = 2921
    MINECART_RIDEABLE = 524372
    MINECART_HOPPER = 524384
    MINECART_TNT = value(524385, cpp_name="MinecartTNT")
    MINECART_CHEST = 524386
    MINECART_FURNACE = 524387
    MINECART_COMMAND_BLOCK = 524388
    ICE_BOMB = 4194410
    BALLOON = 107
    with value(until=313):
        PUFFERFISH = 16786284
        SALMON = 16786285
        DROWNED = 50531182
        TROPICALFISH = 16786287
        FISH = 16786288
    with value(since=313):
        PUFFERFISH = 9068
        SALMON = 9069
        DROWNED = 199534
        TROPICALFISH = 9071
        FISH = 9072
    PANDA = value(4977, since=313)
    PILLAGER = value(2930, since=332)
    with value(since=340):
        VILLAGER_V2 = 16778099
        ZOMBIE_VILLAGER_V2 = 199540
        SHIELD = 117
        WANDERING_TRADER = 886
        LECTERN = 119
    with value(since=388):
        ELDER_GUARDIAN_GHOST = 2936
        FOX = 4985
    with value(since=389):
        BEE = 378
    with value(since=407):
        PIGLIN = 379
        HOGLIN = 4988
        STRIDER = 4989
        ZOGLIN = 68478
    PIGLIN_BRUTE = value(383, since=408)
    GOAT = value(4992, since=422)
    with value(since=440):
        GLOW_SQUID = 9089
        AXOLOTL = 4994
    with value(since=503, until=527):
        WARDEN = 387
    with value(since=527):
        WARDEN = 2947
    with value(since=486):
        FROG = 4996
        TADPOLE = 9093
        ALLAY = 390
    with value(since=486, until=527):
        FIREFLY = 4999
    with value(since=503):
        CHEST_BOAT_RIDEABLE = 218
    with value(since=534):
        TRADER_LLAMA = 5021
    with value(since=560):
        CAMEL = 5002
    with value(since=567):
        SNIFFER = 5003
    with value(since=649):
        BREEZE = 2956
        BREEZE_WIND_CHARGE_PROJECTILE = value(4194445, since=662)
        ARMADILLO = 5006
        WIND_CHARGE_PROJECTILE = value(4194445, until=662)
    with value(since=662):
        WIND_CHARGE_PROJECTILE = 4194447
        BOGGED = 1117072
    with value(since=685):
        OMINOUS_ITEM_SPAWNER = 145
    with value(since=766):
        CREAKING = 2962
    with value(since=800):
        HAPPY_GHAST = 5011
    with value(since=827):
        COPPER_GOLEM = 916
    with value(since=898):
        NAUTILUS = 9109
    with value(since=898, until=924):
        ZOMBIE_NAUTILUS = 76694
    with value(since=924):
        ZOMBIE_NAUTILUS = 74646
    with value(since=898):
        PARCHED = 1117079
    with value(since=898, until=924):
        CAMEL_HUSK = 68504
    with value(since=924):
        CAMEL_HUSK = 70552
    with value(since=975, until=2168):
        SULFUR_CUBE = 2969
    with value(since=2168):
        SULFUR_CUBE = 921
        CUSHION = 154
    with value(since=2225):
        FROSTBITE = 199579
        ICE_BALL = 4194460


@packet(id=96)
class SetLastHurtByPacket:
    last_hurt_by: ActorType


@packet(id=14)
class RemoveActorPacket:
    entity_id: ActorUniqueID


@packet(id=35)
class ActorPickRequestPacket:
    id: ActorUniqueID = field(type=int64)
    max_slots: uint8
    with_data: bool = field(since=465)


@packet(id=89)
class AddBehaviorTreePacket:
    json_input: str


@packet(id=17)
class TakeItemActorPacket:
    item_id: ActorRuntimeID
    actor_id: ActorRuntimeID


@packet(id=22)
class AddPaintingPacket:
    entity_id: ActorUniqueID
    runtime_id: ActorRuntimeID
    pos: NetworkBlockPosition = field(until=361)
    pos: Vec3 = field(since=361)
    dir: varint32
    motif: str


class ActorEvent(IntEnum, uint8):
    NONE = 0
    JUMP = 1
    HURT = 2
    DEATH = 3
    START_ATTACKING = 4
    STOP_ATTACKING = 5
    TAMING_FAILED = 6
    TAMING_SUCCEEDED = 7
    SHAKE_WETNESS = 8
    EAT_GRASS = 10
    FISHHOOK_BUBBLE = 11
    FISHHOOK_FISHPOS = 12
    FISHHOOK_HOOKTIME = 13
    FISHHOOK_TEASE = 14
    SQUID_FLEEING = 15
    ZOMBIE_CONVERTING = 16
    PLAY_AMBIENT = 17
    SPAWN_ALIVE = 18
    START_OFFER_FLOWER = 19
    STOP_OFFER_FLOWER = 20
    LOVE_HEARTS = 21
    VILLAGER_ANGRY = 22
    VILLAGER_HAPPY = 23
    WITCH_HAT_MAGIC = 24
    FIREWORKS_EXPLODE = 25
    IN_LOVE_HEARTS = 26
    SILVERFISH_MERGE_ANIM = 27
    GUARDIAN_ATTACK_SOUND = 28
    DRINK_POTION = 29
    THROW_POTION = 30
    PRIME_TNTCART = 31
    PRIME_CREEPER = 32
    AIR_SUPPLY = 33
    DEPRECATED_ADD_PLAYER_LEVELS = value(34, deprecated=True)
    GUARDIAN_MINING_FATIGUE = 35
    AGENT_SWING_ARM = 36
    DRAGON_START_DEATH_ANIM = 37
    GROUND_DUST = 38
    SHAKE = 39
    FEED = 57
    BABY_AGE = 60
    INSTANT_DEATH = 61
    NOTIFY_TRADE = 62
    LEASH_DESTROYED = 63
    CARAVAN_UPDATED = 64
    TALISMAN_ACTIVATE = 65
    DEPRECATED_UPDATE_STRUCTURE_FEATURE = value(66, deprecated=True)
    PLAYER_SPAWNED_MOB = 67
    PUKE = 68
    UPDATE_STACK_SIZE = 69
    START_SWIMMING = 70
    BALLOON_POP = 71
    TREASURE_HUNT = 72
    SUMMON_AGENT = 73
    FINISHED_CHARGING_ITEM = value(74, since=388)
    LANDED_ON_GROUND = value(75, since=388, until=622)
    ACTOR_GROW_UP = value(76, since=465)
    VIBRATION_DETECTED = value(77, since=503)
    DRINK_MILK = value(78, since=534)
    SHAKE_WETNESS_STOP = value(79, since=859)
    KINETIC_DAMAGE_DEALT = value(80, since=898)
    HURT_WITHOUT_RECEIVING_DAMAGE = value(81, since=975)


@packet(id=27)
class ActorEventPacket:
    runtime_id: ActorRuntimeID
    event_id: ActorEvent
    data: varint32
    fire_at_position: Vec3 | None = field(since=975)


@packet(id=41)
class SetActorLinkPacket:
    link: ActorLink


@packet(id=357, since=2225)
class SetPassengerOfBlockPacket:
    passenger: ActorUniqueID
    passenger_of_block_data: PassengerOfBlockArguments | None


class ActorLocation(IntEnum, int32):
    FEET = 0
    BODY = 1
    WEAPON_ATTACH_POINT = 2
    HEAD = 3
    DROP_ATTACH_POINT = 4
    EXPLOSION_POINT = 5
    EYES = 6
    BREATHING_POINT = 7
    MOUTH = 8
    COUNT = sentinel()


class ActorSwingSource(IntEnum, uint8):
    NONE = 0
    BUILD = 1
    MINE = 2
    INTERACT = 3
    ATTACK = 4
    USE_ITEM = 5
    THROW_ITEM = 6
    DROP_ITEM = 7
    EVENT = 8


@packet(id=44, until=859)
class AnimatePacket:
    class Action(IntEnum, uint8):
        NO_ACTION = 0
        SWING = 1
        WAKE_UP = 3
        CRITICAL_HIT = 4
        MAGIC_CRITICAL_HIT = 5
        with value(until=800):
            ROW_RIGHT = 128
            ROW_LEFT = 129

    action: varint32
    runtime_id: ActorRuntimeID
    data: float = field(when=lambda p: p.action & 0x80 != 0)


@packet(id=44, since=859, until=898)
class AnimatePacket:
    class Action(IntEnum, uint8):
        NO_ACTION = 0
        SWING = 1
        WAKE_UP = 3
        CRITICAL_HIT = 4
        MAGIC_CRITICAL_HIT = 5

    action: varint32
    runtime_id: ActorRuntimeID
    data: float = field(duplicate=lambda p: 2 if p.action & 0x80 != 0 else 1)


@packet(id=44, since=898)
class AnimatePacket:
    class Action(IntEnum, uint8):
        NO_ACTION = 0
        SWING = 1
        WAKE_UP = 3
        CRITICAL_HIT = 4
        MAGIC_CRITICAL_HIT = 5

    action: Action
    runtime_id: ActorRuntimeID
    data: float
    swing_source: ActorSwingSource | None = field(type=str)
    hand_slot: HandSlot = field(since=2225)


@packet(id=66)
class SpawnExperienceOrbPacket:
    pos: Vec3
    xp_value: varint32


@packet(id=119, since=313)
class AvailableActorIdentifiersPacket:
    identifier_list: CompoundTag


@packet(id=165, since=440)
class SyncActorPropertyPacket:
    property_data: CompoundTag


@packet(id=182, since=503)
class ChangeMobPropertyPacket:
    actor_id: ActorUniqueID
    prop_name: str
    bool_component_val: bool
    string_component_val: str
    int_component_val: varint32
    float_component_val: float


@packet(id=158, since=419)
class AnimateEntityPacket:
    animation: str
    next_state: str
    stop_expression: str
    stop_expression_version: MolangVersion = field(type=int32, since=465)
    controller: str
    blend_out_time: float
    runtime_ids: list[ActorRuntimeID]


@packet(id=98)
class NpcRequestPacket:
    class RequestType(IntEnum, uint8):
        SET_ACTIONS = 0
        EXECUTE_ACTION = 1
        EXECUTE_CLOSING_COMMANDS = 2
        SET_NAME = 3
        SET_SKIN = 4
        SET_INTERACT_TEXT = 5
        EXECUTE_OPENING_COMMANDS = 6

    id: ActorRuntimeID
    type: RequestType
    actions: str
    action_index: uint8
    scene_name: str = field(since=448)


@packet(id=169, since=448)
class NpcDialoguePacket:
    class NpcDialogueActionType(IntEnum, int32):
        OPEN = 0
        CLOSE = 1

    npc_id: ActorUniqueID = field(type=uint64)
    npc_dialogue_action_type: NpcDialogueActionType
    dialogue: str
    scene_name: str
    npc_name: str
    action_json: str


@packet(id=15, until=2168)
class AddItemActorPacket:
    id: ActorUniqueID
    runtime_id: ActorRuntimeID
    item: ItemInstance = field(until=431)
    item: NetworkItemStackDescriptor = field(since=431)
    pos: Vec3
    velocity: Vec3
    data: SynchedActorData.CopyableDataList
    is_from_fishing: bool


@packet(id=15, since=2168)
class AddItemActorPacket:
    id: ActorUniqueID
    runtime_id: ActorRuntimeID
    item: SerializedNetworkItemStackDescriptor
    pos: Vec3
    velocity: Vec3
    data: SynchedActorData.CopyableDataList
    is_from_fishing: bool
