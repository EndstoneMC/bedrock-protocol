"""Packets and types relating to telemetry events."""

from enum import IntEnum

from protocol import field, int16, int32, packet, sentinel, type, uint8, uvarint32, value, varint32
from protocol.actor import ActorType, ActorUniqueID

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


class MinecraftEventing:
    class InteractionType(IntEnum, uint8):
        BREEDING = 1
        TAMING = 2
        CURING = 3
        CRAFTED = 4
        SHEARING = 5
        MILKING = 6
        TRADING = 7
        FEEDING = 8
        IGNITING = 9
        COLORING = 10
        NAMING = 11
        LEASHING = 12
        UNLEASHING = 13
        PET_SLEEP = 14
        TRUSTING = 15
        COMMANDING = 16
        EQUIPPING = value(17, since=1001)

    class AchievementIds(IntEnum, uint8):
        CHEST_FULL_OF_COBBLESTONE = 7
        DIAMOND_FOR_YOU = 10
        IRON_BELLY = 20
        IRON_MAN = 21
        ON_A_RAIL = 29
        OVERKILL = 30
        RETURN_TO_SENDER = 37
        SNIPER_DUEL = 38
        STAYIN_FROSTY = 39
        TAKE_INVENTORY = 40
        MAP_ROOM = 50
        FREIGHT_STATION = 52
        SMELT_EVERYTHING = 53
        TASTE_OF_YOUR_OWN_MEDICINE = 54
        WHEN_PIGS_FLY = 56
        INCEPTION = 58
        ARTIFICIAL_SELECTION = 60
        FREE_DIVER = 61
        SPAWN_THE_WITHER = 62
        BEACONATOR = 63
        GREAT_VIEW = 64
        SUPER_SONIC = 65
        THE_END_AGAIN = 66
        TREASURE_HUNTER = 67
        SHOOTING_STAR = 68
        FASHION_SHOW = 69
        with value(until=776):
            BRILLIANCE = 70
        SELF_PUBLISHED_AUTHOR = 71
        ALTERNATIVE_FUEL = 72
        SLEEP_WITH_THE_FISHES = 73
        CASTAWAY = 74
        IM_A_MARINE_BIOLOGIST = 75
        SAIL_THE_7_SEAS = 76
        ME_GOLD = 77
        AHOY = 78
        ATLANTIS = 79
        ONE_PICKLE_TWO_PICKLE_SEA_PICKLE_FOUR = 80
        DOA_BARREL_ROLL = 81
        MOSKSTRAUMEN = 82
        ECHOLOCATION = 83
        WHERE_HAVE_YOU_BEEN = 84
        TOP_OF_THE_WORLD = 85
        with value(since=340):
            FRUIT_ON_THE_LOOM = 86
        with value(since=354):
            SOUND_THE_ALARM = 87
            BUY_LOW_SELL_HIGH = 88
            DISENCHANTED = 89
        with value(since=388):
            TIME_FOR_STEW = 90
        with value(since=389):
            BEE_OUR_GUEST = 91
            TOTAL_BEE_LOCATION = 92
            STICKY_SITUATION = 93
            COVER_ME_IN_DEBRIS = 94
            FLOAT_YOUR_GOAT = 95
            FRIEND = 96
            WAX_ON_WAX_OFF = 97
            STRIDER_RIDDEN_IN_LAVA_IN_OVERWORLD = 98
            GOAT_HORN_ACQUIRED = 99
            JUKEBOX_USED_IN_MEADOWS = 100
            TRADED_AT_WORLD_HEIGHT = 101
            SURVIVED_FALL_FROM_WORLD_HEIGHT = 102
            SNEAK_CLOSE_TO_SCULK_SENSOR = 103
            IT_SPREADS = 104
            BIRTHDAY_SONG = 105
            WITH_OUR_POWERS_COMBINED = 106
        with value(since=589):
            PLANTING_THE_PAST = 107
            CAREFUL_RESTORATION = 108
        with value(since=389):
            REVAULTING = 109
            CRAFTERS_CRAFTING_CRAFTERS = 110
            WHO_NEEDS_ROCKETS = 111
            OVER_OVERKILL = 112
        with value(since=766):
            HEART_TRANSPLANTER = 113
        with value(since=818):
            STAY_HYDRATED = 114
        with value(since=898):
            MOB_KABOB = 115
        with value(since=924):
            ADVENTURING_TIME = 116
        with value(since=1001):
            UH_OH = 117
        with value(since=2168):
            GETTING_WOOD = 118
            BENCH_MAKING = 119
            TIME_TO_MINE = 120
            HOT_TOPIC = 121
            ACQUIRE_HARDWARE = 122
            GETTING_AN_UPGRADE = 123
            MONSTER_HUNTER = 124
            DIAMONDS = 125
            PLETHORA_OF_CATS = 126
        with value(since=2225):
            WHAT_GOES_AROUND_COMES_AROUND = 127
        COUNT = sentinel()

    @type(since=354)
    class POIBlockInteractionType(IntEnum, uint8):
        NONE = 0
        EXTEND = 1
        CLONE = 2
        LOCK = 3
        CREATE = 4
        CREATE_LOCATOR = 5
        RENAME = 6
        ITEM_PLACED = 7
        ITEM_REMOVED = 8
        COOKING = 9
        DOUSING = 10
        LIGHTING = 11
        HAYSTACK = 12
        FILLED = 13
        EMPTIED = 14
        ADD_DYE = 15
        DYE_ITEM = 16
        CLEAR_ITEM = 17
        ENCHANT_ARROW = 18
        COMPOST_ITEM_PLACED = 19
        RECOVERED_BONEMEAL = 20
        BOOK_PLACED = 21
        BOOK_OPENED = 22
        DISENCHANT = 23
        REPAIR = 24
        DISENCHANT_AND_REPAIR = 25


@packet(id=65)
class LegacyTelemetryEventPacket:
    class Type(IntEnum, int32):
        ACHIEVEMENT = 0
        INTERACTION = 1
        PORTAL_CREATED = 2
        PORTAL_USED = 3
        MOB_KILLED = 4
        CAULDRON_USED = 5
        PLAYER_DIED = 6
        BOSS_KILLED = 7
        AGENT_COMMAND_OBSOLETE = 8
        AGENT_CREATED = 9
        PATTERN_REMOVED_OBSOLETE = 10
        with value(since=291):
            SLASH_COMMAND = 11
            FISH_BUCKETED_OBSOLETE = 12
        MOB_BORN = value(13, since=313)
        PET_DIED_OBSOLETE = value(14, since=332)
        with value(since=354):
            POI_CAULDRON_USED = value(15, cpp_name="POICauldronUsed")
            COMPOSTER_USED = 16
            BELL_USED = 17
        with value(since=388):
            ACTOR_DEFINITION = 18
            RAID_UPDATE = 19
            PLAYER_MOVEMENT_ANOMALY_OBSOLETE = 20
            PLAYER_MOVEMENT_CORRECTED_OBSOLETE = 21
        with value(since=389):
            HONEY_HARVESTED = 22
        with value(since=407):
            TARGET_BLOCK_HIT = 23
            PIGLIN_BARTER = 24
        with value(since=440):
            PLAYER_WAXED_OR_UNWAXED_COPPER = 25
        with value(since=465):
            CODE_BUILDER_RUNTIME_ACTION = 26
        with value(since=471):
            CODE_BUILDER_SCOREBOARD = 27
            STRIDER_RIDDEN_IN_LAVA_IN_OVERWORLD = 28
            SNEAK_CLOSE_TO_SCULK_SENSOR = 29
        CAREFUL_RESTORATION = value(30, since=589)
        ITEM_USED = value(31, since=685)  # TODO: confirm against BDS

    class Achievement:
        achievement_id: MinecraftEventing.AchievementIds = field(type=varint32, until=898)
        achievement_id: MinecraftEventing.AchievementIds = field(since=898)

    class Interaction:
        interacted_entity_id: ActorUniqueID = field(since=671)
        interaction_type: MinecraftEventing.InteractionType = field(type=varint32, until=898)
        interaction_type: MinecraftEventing.InteractionType = field(since=898)
        interacted_entity_type: varint32
        interacted_entity_variant: varint32
        interacted_entity_color: uint8

    @type(until=291)
    class AgentCommandObsolete:
        text_1: str
        int_1: varint32
        text_2: str
        text_3: str
        int_2: varint32

    @type(since=291, until=898)
    class AgentCommandObsolete:
        int_1: varint32
        int_2: varint32
        text_1: str
        text_2: str
        text_3: str

    class PortalCreated:
        built_in_dimension: varint32

    class PortalUsed:
        from_dimension: varint32
        to_dimension: varint32

    class MobKilled:
        killer_entity_id: ActorUniqueID
        killed_mob_id: ActorUniqueID
        damage_child_type: ActorType = field(since=388)
        damage_source: varint32
        with field(since=313):
            trader_tier: varint32
            trader_name: str

    class CauldronUsed:
        contents_color: uvarint32
        contents_type: int16 = field(type=varint32, until=898)
        contents_type: int16 = field(since=898)
        fill_level: int16 = field(type=varint32, until=898)
        fill_level: int16 = field(since=898)

    class PlayerDied:
        killer_id: varint32
        killer_variant: varint32 = field(since=354)
        damage_source: varint32
        in_raid: bool = field(since=354)

    class BossKilled:
        boss_unique_id: ActorUniqueID
        party_size: varint32
        boss_type: varint32

    @type(until=527)
    class PatternRemoved:
        item_id: varint32
        aux_value: varint32
        patterns_size: varint32
        pattern_index: varint32
        pattern_color: varint32

    @type(since=291)
    class SlashCommand:
        success_count: varint32
        error_count: varint32
        command_name: str
        error_list: str

    @type(since=291, until=419)
    class FishBucketed:
        pattern: varint32
        preset: varint32
        bucketed_entity_type: varint32
        release_event: bool

    @type(since=313)
    class MobBorn:
        baby_type: varint32
        baby_variant: varint32
        baby_color: uint8

    @type(since=332, until=527)
    class PetDied:
        killed_by_owner: bool
        killer_entity_id: ActorUniqueID
        pet_entity_id: ActorUniqueID
        damage_source: varint32
        pet_entity_type: varint32 = field(since=340)

    @type(since=354)
    class POICauldronUsed:
        interaction_type: MinecraftEventing.POIBlockInteractionType = field(type=varint32, until=898)
        interaction_type: MinecraftEventing.POIBlockInteractionType = field(since=898)
        item_id: int16 = field(type=varint32, until=898)
        item_id: int16 = field(since=898)

    @type(since=354)
    class ComposterUsed:
        interaction_type: MinecraftEventing.POIBlockInteractionType = field(type=varint32, until=898)
        interaction_type: MinecraftEventing.POIBlockInteractionType = field(since=898)
        item_id: int16 = field(type=varint32, until=898)
        item_id: int16 = field(since=898)

    @type(since=354)
    class BellUsed:
        item_id: int16 = field(type=varint32, until=898)
        item_id: int16 = field(since=898)

    @type(since=388)
    class ActorDefinition:
        event_name: str

    @type(since=388)
    class RaidUpdate:
        current_wave: varint32
        total_waves: varint32
        success: bool

    @type(since=388, until=649)
    class PlayerMovementAnomalyObsolete:
        event_type: uint8  # TODO: MovementEventType enumerators
        observed_score: float
        average_pos_delta: float
        total_pos_delta: float
        min_pos_delta: float
        max_pos_delta: float

    @type(since=388, until=649)
    class PlayerMovementCorrectedObsolete:
        position_delta: float
        observed_score: float
        threshold_score: float
        threshold_distance: float
        threshold_duration_ms: varint32

    @type(since=407)
    class TargetBlockHit:
        redstone_level: varint32

    @type(since=407)
    class PiglinBarter:
        item_id: varint32
        was_targeting_bartering_player: bool

    @type(since=440)
    class PlayerWaxedOrUnwaxedCopper:
        block_id: varint32

    @type(since=465)
    class CodeBuilderRuntimeAction:
        runtime_action: str

    @type(since=471)
    class CodeBuilderScoreboard:
        objective_name: str
        score: varint32

    class ItemUsed:
        item_id: int16
        item_aux: int32
        use_method: int32
        count: int32

    @type(since=898)
    class Empty:
        pass

    player_unique_id: ActorUniqueID
    type: Type
    use_player_id: bool
    achievement: Achievement = field(until=898, when=lambda p: p.type == Type.ACHIEVEMENT)
    interaction: Interaction = field(until=898, when=lambda p: p.type == Type.INTERACTION)
    portal_created: PortalCreated = field(until=898, when=lambda p: p.type == Type.PORTAL_CREATED)
    portal_used: PortalUsed = field(until=898, when=lambda p: p.type == Type.PORTAL_USED)
    mob_killed: MobKilled = field(until=898, when=lambda p: p.type == Type.MOB_KILLED)
    cauldron_used: CauldronUsed = field(until=898, when=lambda p: p.type == Type.CAULDRON_USED)
    player_died: PlayerDied = field(until=898, when=lambda p: p.type == Type.PLAYER_DIED)
    boss_killed: BossKilled = field(until=898, when=lambda p: p.type == Type.BOSS_KILLED)
    agent_command_obsolete: AgentCommandObsolete = field(
        until=898, when=lambda p: p.type == Type.AGENT_COMMAND_OBSOLETE
    )
    pattern_removed: PatternRemoved = field(until=527, when=lambda p: p.type == Type.PATTERN_REMOVED_OBSOLETE)
    slash_command: SlashCommand = field(since=291, until=898, when=lambda p: p.type == Type.SLASH_COMMAND)
    fish_bucketed: FishBucketed = field(since=291, until=419, when=lambda p: p.type == Type.FISH_BUCKETED_OBSOLETE)
    mob_born: MobBorn = field(since=313, until=898, when=lambda p: p.type == Type.MOB_BORN)
    pet_died: PetDied = field(since=332, until=527, when=lambda p: p.type == Type.PET_DIED_OBSOLETE)
    poi_cauldron_used: POICauldronUsed = field(since=354, until=898, when=lambda p: p.type == Type.POI_CAULDRON_USED)
    composter_used: ComposterUsed = field(since=354, until=898, when=lambda p: p.type == Type.COMPOSTER_USED)
    bell_used: BellUsed = field(since=354, until=898, when=lambda p: p.type == Type.BELL_USED)
    actor_definition: ActorDefinition = field(since=388, until=898, when=lambda p: p.type == Type.ACTOR_DEFINITION)
    raid_update: RaidUpdate = field(since=388, until=898, when=lambda p: p.type == Type.RAID_UPDATE)
    player_movement_anomaly_obsolete: PlayerMovementAnomalyObsolete = field(
        since=388, until=649, when=lambda p: p.type == Type.PLAYER_MOVEMENT_ANOMALY_OBSOLETE
    )
    player_movement_corrected_obsolete: PlayerMovementCorrectedObsolete = field(
        since=388, until=649, when=lambda p: p.type == Type.PLAYER_MOVEMENT_CORRECTED_OBSOLETE
    )
    target_block_hit: TargetBlockHit = field(since=407, until=898, when=lambda p: p.type == Type.TARGET_BLOCK_HIT)
    piglin_barter: PiglinBarter = field(since=407, until=898, when=lambda p: p.type == Type.PIGLIN_BARTER)
    player_waxed_or_unwaxed_copper: PlayerWaxedOrUnwaxedCopper = field(
        since=440, until=898, when=lambda p: p.type == Type.PLAYER_WAXED_OR_UNWAXED_COPPER
    )
    code_builder_runtime_action: CodeBuilderRuntimeAction = field(
        since=465, until=898, when=lambda p: p.type == Type.CODE_BUILDER_RUNTIME_ACTION
    )
    code_builder_scoreboard: CodeBuilderScoreboard = field(
        since=471, until=898, when=lambda p: p.type == Type.CODE_BUILDER_SCOREBOARD
    )
    item_used: ItemUsed = field(since=685, until=898, when=lambda p: p.type == Type.ITEM_USED)
    event_data: (
        Achievement
        | Interaction
        | PortalCreated
        | PortalUsed
        | MobKilled
        | CauldronUsed
        | PlayerDied
        | BossKilled
        | SlashCommand
        | MobBorn
        | POICauldronUsed
        | ComposterUsed
        | BellUsed
        | ActorDefinition
        | RaidUpdate
        | TargetBlockHit
        | PiglinBarter
        | PlayerWaxedOrUnwaxedCopper
        | CodeBuilderRuntimeAction
        | CodeBuilderScoreboard
        | ItemUsed
        | Empty
    ) = field(since=898)


class ServerTelemetryData:
    server_id: str
    scenario_id: str
    world_id: str
    owner_id: str


@type(since=554, until=589)
class LegacyTextProcessingEventOrigin(IntEnum, int32):
    UNKNOWN = -1
    SERVER_CHAT_PUBLIC = 0
    SERVER_CHAT_WHISPER = 1
    SIGN_TEXT = 2
    ANVIL_TEXT = 3
    BOOK_AND_QUILL_TEXT = 4
    COMMAND_BLOCK_TEXT = 5
    BLOCK_ACTOR_DATA_TEXT = 6
    JOIN_EVENT_TEXT = 7
    LEAVE_EVENT_TEXT = 8
    SLASH_COMMAND_CHAT = 9
    CARTOGRAPHY_TEXT = 10
    with value(since=557):
        SLASH_COMMAND_NON_CHAT = 11
    with value(since=560, until=567):
        SCOREBOARD_TEXT = 12
        TICKING_AREA_TEXT = 13
    COUNT = sentinel()


@type(since=589)
class TextProcessingEventOrigin(IntEnum, int32):
    UNKNOWN = -1
    SERVER_CHAT_PUBLIC = 0
    SERVER_CHAT_WHISPER = 1
    SIGN_TEXT = 2
    ANVIL_TEXT = 3
    BOOK_AND_QUILL_TEXT = 4
    COMMAND_BLOCK_TEXT = 5
    BLOCK_ACTOR_DATA_TEXT = 6
    JOIN_EVENT_TEXT = 7
    LEAVE_EVENT_TEXT = 8
    SLASH_COMMAND_CHAT = 9
    CARTOGRAPHY_TEXT = 10
    KICK_COMMAND = 11
    TITLE_COMMAND = 12
    SUMMON_COMMAND = 13
    SERVER_FORM = value(14, since=618)
    DATA_DRIVEN_UI = value(15, cpp_name="DataDrivenUI", since=975)
    COUNT = sentinel()
