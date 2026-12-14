"""Packets and types relating to the network connection."""

from enum import IntEnum
from typing import Union

from protocol import field, int32, int64, packet, sentinel, type, uint8, uint16, uint64, uvarint32, value, varint32

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


class MinecraftPacketIds(IntEnum, int32):
    LOGIN = 1
    PLAY_STATUS = 2
    SERVER_TO_CLIENT_HANDSHAKE = 3
    CLIENT_TO_SERVER_HANDSHAKE = 4
    DISCONNECT = 5
    RESOURCE_PACKS_INFO = 6
    RESOURCE_PACK_STACK = 7
    RESOURCE_PACK_CLIENT_RESPONSE = 8
    TEXT = 9
    SET_TIME = 10
    START_GAME = 11
    ADD_PLAYER = 12
    ADD_ACTOR = 13
    REMOVE_ACTOR = 14
    ADD_ITEM_ACTOR = 15
    with value(since=630):
        SERVER_PLAYER_POST_MOVE_POSITION = 16
    TAKE_ITEM_ACTOR = 17
    MOVE_ABSOLUTE_ACTOR = 18
    MOVE_PLAYER = 19
    with value(until=800):
        PASSENGER_JUMP = 20
    UPDATE_BLOCK = 21
    ADD_PAINTING = 22
    with value(until=388):
        EXPLODE = 23
    with value(since=388, until=685):
        TICK_SYNC = 23
    with value(until=313):
        LEVEL_SOUND_EVENT = 24
    with value(since=313, until=786):
        LEVEL_SOUND_EVENT_V1 = 24
    LEVEL_EVENT = 25
    TILE_EVENT = 26
    ACTOR_EVENT = 27
    MOB_EFFECT = 28
    UPDATE_ATTRIBUTES = 29
    INVENTORY_TRANSACTION = 30
    PLAYER_EQUIPMENT = 31
    MOB_ARMOR_EQUIPMENT = 32
    INTERACT = 33
    BLOCK_PICK_REQUEST = 34
    ACTOR_PICK_REQUEST = 35
    PLAYER_ACTION = 36
    with value(until=419):
        ACTOR_FALL = 37
    # PacketViolationWarningPacket can still report retired packet IDs.
    with value(since=419):
        ACTOR_FALL = value(37, deprecated=True)
    HURT_ARMOR = 38
    SET_ACTOR_DATA = 39
    SET_ACTOR_MOTION = 40
    SET_ACTOR_LINK = 41
    SET_HEALTH = 42
    SET_SPAWN_POSITION = 43
    ANIMATE = 44
    RESPAWN = 45
    CONTAINER_OPEN = 46
    CONTAINER_CLOSE = 47
    PLAYER_HOTBAR = 48
    INVENTORY_CONTENT = 49
    INVENTORY_SLOT = 50
    CONTAINER_SET_DATA = 51
    CRAFTING_DATA = 52
    with value(until=630):
        CRAFTING_EVENT = 53
    GUI_DATA_PICK_ITEM = 54
    with value(until=554):
        ADVENTURE_SETTINGS = 55
    BLOCK_ACTOR_DATA = 56
    with value(until=800):
        PLAYER_INPUT = 57
    FULL_CHUNK_DATA = 58
    SET_COMMANDS_ENABLED = 59
    SET_DIFFICULTY = 60
    CHANGE_DIMENSION = 61
    SET_PLAYER_GAME_TYPE = 62
    PLAYER_LIST = 63
    SIMPLE_EVENT = 64
    LEGACY_TELEMETRY_EVENT = 65
    SPAWN_EXPERIENCE_ORB = 66
    MAP_DATA = 67
    MAP_INFO_REQUEST = 68
    REQUEST_CHUNK_RADIUS = 69
    CHUNK_RADIUS_UPDATED = 70
    with value(until=662):
        ITEM_FRAME_DROP_ITEM = 71
    GAME_RULES_CHANGED = 72
    CAMERA = 73
    BOSS_EVENT = 74
    SHOW_CREDITS = 75
    AVAILABLE_COMMANDS = 76
    COMMAND_REQUEST = 77
    COMMAND_BLOCK_UPDATE = 78
    COMMAND_OUTPUT = 79
    UPDATE_TRADE = 80
    UPDATE_EQUIP = 81
    RESOURCE_PACK_DATA_INFO = 82
    RESOURCE_PACK_CHUNK_DATA = 83
    RESOURCE_PACK_CHUNK_REQUEST = 84
    TRANSFER = 85
    PLAY_SOUND = 86
    STOP_SOUND = 87
    SET_TITLE = 88
    ADD_BEHAVIOR_TREE = 89
    STRUCTURE_BLOCK_UPDATE = 90
    SHOW_STORE_OFFER = 91
    PURCHASE_RECEIPT = 92
    PLAYER_SKIN = 93
    SUBCLIENT_LOGIN = 94
    AUTOMATION_CLIENT_CONNECT = 95
    SET_LAST_HURT_BY = 96
    BOOK_EDIT = 97
    NPC_REQUEST = value(98, cpp_name="NPCRequest")
    PHOTO_TRANSFER = 99
    SHOW_MODAL_FORM = 100
    MODAL_FORM_RESPONSE = 101
    SERVER_SETTINGS_REQUEST = 102
    SERVER_SETTINGS_RESPONSE = 103
    SHOW_PROFILE = 104
    SET_DEFAULT_GAME_TYPE = 105
    REMOVE_OBJECTIVE = 106
    SET_DISPLAY_OBJECTIVE = 107
    SET_SCORE = 108
    LAB_TABLE = 109
    UPDATE_BLOCK_SYNCED = 110
    MOVE_DELTA_ACTOR = 111
    SET_SCOREBOARD_IDENTITY = 112
    SET_LOCAL_PLAYER_AS_INIT = 113
    UPDATE_SOFT_ENUM = 114
    PING = 115
    with value(since=291, until=594):
        SCRIPT_CUSTOM_EVENT = 117
    with value(since=313):
        SPAWN_PARTICLE_EFFECT = 118
        AVAILABLE_ACTOR_ID_LIST = value(119, cpp_name="AvailableActorIDList")
    with value(since=313, until=332):
        LEVEL_SOUND_EVENT = 120
    with value(since=332, until=786):
        LEVEL_SOUND_EVENT_V2 = 120
    with value(since=313):
        NETWORK_CHUNK_PUBLISHER_UPDATE = 121
        BIOME_DEFINITION_LIST = 122
    LEVEL_SOUND_EVENT = value(123, since=332)
    with value(since=340, until=361):
        LECTERN_UPDATE = 124
        VIDEO_STREAM_CONNECT = 125
    with value(since=354, until=361):
        MAP_CREATE_LOCKED_COPY = 126
        ON_SCREEN_TEXTURE_ANIMATION = 127
    with value(since=361):
        LEVEL_EVENT_GENERIC = 124
        LECTERN_UPDATE = 125
    with value(since=361, until=407):
        VIDEO_STREAM_CONNECT = 126
    with value(since=407):
        VIDEO_STREAM_CONNECT = value(126, deprecated=True)
    with value(since=361, until=649):
        ADD_ENTITY = 127
        REMOVE_ENTITY = 128
    with value(since=361):
        CLIENT_CACHE_STATUS = 129
        ON_SCREEN_TEXTURE_ANIMATION = 130
        MAP_CREATE_LOCKED_COPY = 131
        STRUCTURE_TEMPLATE_DATA_EXPORT_REQUEST = 132
        STRUCTURE_TEMPLATE_DATA_EXPORT_RESPONSE = 133
    with value(since=361, until=419):
        UPDATE_BLOCK_PROPERTIES = 134
    with value(since=419):
        UPDATE_BLOCK_PROPERTIES = value(134, deprecated=True)
    with value(since=361):
        CLIENT_CACHE_BLOB_STATUS_PACKET = 135
        CLIENT_CACHE_MISS_RESPONSE_PACKET = 136
    with value(since=388):
        EDUCATION_SETTINGS_PACKET = 137
        EMOTE = 138
        MULTIPLAYER_SETTINGS_PACKET = 139
        SETTINGS_COMMAND_PACKET = 140
        ANVIL_DAMAGE = 141
        COMPLETED_USING_ITEM = 142
        NETWORK_SETTINGS = 143
        PLAYER_AUTH_INPUT_PACKET = 144
    with value(since=407):
        CREATIVE_CONTENT = 145
        PLAYER_ENCHANT_OPTIONS = 146
        ITEM_STACK_REQUEST = 147
        ITEM_STACK_RESPONSE = 148
        PLAYER_ARMOR_DAMAGE = 149
        CODE_BUILDER_PACKET = 150
        UPDATE_PLAYER_GAME_TYPE = 151
        EMOTE_LIST = 152
        POSITION_TRACKING_DB_SERVER_BROADCAST = value(153, cpp_name="PositionTrackingDBServerBroadcast")
        POSITION_TRACKING_DB_CLIENT_REQUEST = value(154, cpp_name="PositionTrackingDBClientRequest")
        DEBUG_INFO_PACKET = 155
        PACKET_VIOLATION_WARNING = 156
    with value(since=419):
        MOTION_PREDICTION_HINTS = 157
        TRIGGER_ANIMATION = 158
        CAMERA_SHAKE = 159
        PLAYER_FOG_SETTING = 160
        CORRECT_PLAYER_MOVE_PREDICTION_PACKET = 161
    with value(since=419, until=776):
        ITEM_COMPONENT_PACKET = 162
    with value(since=776):
        ITEM_REGISTRY_PACKET = 162
    with value(since=422, until=671):
        FILTER_TEXT_PACKET = 163
    with value(since=428):
        CLIENT_BOUND_DEBUG_RENDERER_PACKET = 164
    with value(since=440):
        SYNC_ACTOR_PROPERTY = 165
        ADD_VOLUME_ENTITY_PACKET = 166
        REMOVE_VOLUME_ENTITY_PACKET = 167
    with value(since=448):
        SIMULATION_TYPE_PACKET = 168
        NPC_DIALOGUE_PACKET = 169
    with value(since=465):
        EDU_URI_RESOURCE_PACKET = 170
        CREATE_PHOTO_PACKET = 171
        UPDATE_SUB_CHUNK_BLOCKS = 172
    with value(since=471):
        SUB_CHUNK_PACKET = 174
        SUB_CHUNK_REQUEST_PACKET = 175
    with value(since=486):
        PLAYER_START_ITEM_COOLDOWN = 176
        SCRIPT_MESSAGE_PACKET = 177
        CODE_BUILDER_SOURCE_PACKET = 178
    with value(since=503):
        TICKING_AREAS_LOAD_STATUS = 179
        DIMENSION_DATA_PACKET = 180
        AGENT_ACTION = 181
        CHANGE_MOB_PROPERTY = 182
    with value(since=527):
        LESSON_PROGRESS_PACKET = 183
        REQUEST_ABILITY_PACKET = 184
        REQUEST_PERMISSIONS_PACKET = 185
        TOAST_REQUEST = 186
    with value(since=534):
        UPDATE_ABILITIES_PACKET = 187
        UPDATE_ADVENTURE_SETTINGS_PACKET = 188
        DEATH_INFO = 189
        EDITOR_NETWORK_PACKET = 190
    with value(since=544):
        FEATURE_REGISTRY_PACKET = 191
    with value(since=554):
        SERVER_STATS = 192
        REQUEST_NETWORK_SETTINGS = 193
        GAME_TEST_REQUEST_PACKET = 194
        GAME_TEST_RESULTS_PACKET = 195
    with value(since=560):
        PLAYER_CLIENT_INPUT_PERMISSIONS = 196
    with value(since=567, until=594):
        CLIENT_CHEAT_ABILITY_PACKET = 197
    with value(since=575):
        CAMERA_PRESETS = 198
        UNLOCKED_RECIPES = 199
    with value(since=712):
        TITLE_SPECIFIC_PACKETS_START = 200
        TITLE_SPECIFIC_PACKETS_END = 299
    with value(since=575):
        CAMERA_INSTRUCTION = 300
    with value(since=582, until=800):
        COMPRESSED_BIOME_DEFINITION_LIST = 301
    with value(since=582):
        TRIM_DATA = 302
        OPEN_SIGN = 303
    with value(since=594):
        AGENT_ANIMATION = 304
    with value(since=618):
        REFRESH_ENTITLEMENTS_PACKET = 305
    with value(since=630):
        PLAYER_TOGGLE_CRAFTER_SLOT_REQUEST_PACKET = 306
        SET_PLAYER_INVENTORY_OPTIONS = 307
    with value(since=649):
        SET_HUD_PACKET = 308
    with value(since=685):
        AWARD_ACHIEVEMENT_PACKET = 309
    with value(since=686):
        CLIENTBOUND_CLOSE_SCREEN = 310
    with value(since=712):
        SERVERBOUND_LOADING_SCREEN_PACKET = 312
        JIGSAW_STRUCTURE_DATA_PACKET = 313
        CURRENT_STRUCTURE_FEATURE_PACKET = 314
        SERVERBOUND_DIAGNOSTICS_PACKET = 315
    with value(since=729):
        CAMERA_AIM_ASSIST = 316
        CONTAINER_REGISTRY_CLEANUP = 317
    with value(since=748):
        MOVEMENT_EFFECT = 318
    with value(since=748, until=818):
        SET_MOVEMENT_AUTHORITY_MODE = 319
    with value(since=766):
        CAMERA_AIM_ASSIST_PRESETS = 320
    with value(since=776):
        CLIENT_CAMERA_AIM_ASSIST = 321
        CLIENT_MOVEMENT_PREDICTION_SYNC_PACKET = 322
    with value(since=786):
        UPDATE_CLIENT_OPTIONS = 323
        PLAYER_VIDEO_CAPTURE_PACKET = 324
        PLAYER_UPDATE_ENTITY_OVERRIDES_PACKET = 325
    with value(since=800):
        PLAYER_LOCATION = 326
        CLIENTBOUND_CONTROL_SCHEME_SET_PACKET = 327
    with value(since=818, until=859):
        SERVER_SCRIPT_DEBUG_DRAWER_PACKET = 328
    with value(since=859, until=975):
        DEBUG_DRAWER_PACKET = 328
    with value(since=975):
        PRIMITIVE_SHAPES_PACKET = 328
    with value(since=844):
        SERVERBOUND_PACK_SETTING_CHANGE_PACKET = 329
    with value(since=859, until=898):
        DATA_STORE_SYNC = 330
    with value(since=898):
        CLIENTBOUND_DATA_STORE = 330
    with value(since=859):
        GRAPHICS_PARAMETER_OVERRIDE_PACKET = 331
    with value(since=898):
        SERVERBOUND_DATA_STORE = 332
    with value(since=924):
        CLIENTBOUND_DATA_DRIVEN_UI_SHOW_SCREEN = value(333, cpp_name="ClientboundDataDrivenUIShowScreen")
        CLIENTBOUND_DATA_DRIVEN_UI_CLOSE_ALL_SCREENS = value(
            334, cpp_name="ClientboundDataDrivenUICloseAllScreens", until=944
        )
        CLIENTBOUND_DATA_DRIVEN_UI_CLOSE_SCREEN = value(334, cpp_name="ClientboundDataDrivenUICloseScreen", since=944)
        CLIENTBOUND_DATA_DRIVEN_UI_RELOAD = value(335, cpp_name="ClientboundDataDrivenUIReload")
        CLIENTBOUND_TEXTURE_SHIFT_PACKET = 336
        VOXEL_SHAPES_PACKET = 337
        CAMERA_SPLINE = 338
        CAMERA_AIM_ASSIST_ACTOR_PRIORITY = 339
    with value(since=944):
        RESOURCE_PACKS_READY_FOR_VALIDATION = 340
        LOCATOR_BAR_PACKET = 341
        PARTY_CHANGED = 342
        SERVERBOUND_DATA_DRIVEN_SCREEN_CLOSED = 343
        SYNC_WORLD_CLOCKS = 344
        CLIENTBOUND_ATTRIBUTE_LAYER_SYNC_PACKET = 345
    with value(since=975):
        SERVER_STORE_INFO = 346
        SERVER_PRESENCE_INFO = 347
    with value(since=1001):
        CLIENTBOUND_UPDATE_SOUND_DATA = 348
        SEND_PARTY_DESTINATION_COOKIE = 349
        PARTY_DESTINATION_COOKIE_RESPONSE = 350
    with value(since=2193):
        SET_PLAYER_FURNACE_OPTIONS = 351
        RECORD_STARTED = 352
    with value(since=2225):
        CLIENTBOUND_MATCHMAKING_STATE = 353
        SERVERBOUND_STONECUTTER_SET_RECIPE = 354
        CLIENTBOUND_STONECUTTER_SET_RECIPE = 355
        SERVERBOUND_MATCHMAKING_CANCEL = 356
        SET_PASSENGER_OF_BLOCK = 357
        SERVERBOUND_CURSOR_ITEM_DRAG = 358
        CLIENTBOUND_PLAY_AUDIO_CONTENT = 359
        SERVERBOUND_REGISTER_AUDIO_CONTENT = 360
    with value(since=2259):
        CHAT = 361
        SERVERBOUND_REQUEST_ONLINE_MUSIC_PLAYBACK = 362
        CLIENTBOUND_ONLINE_MUSIC_PLAYBACK_RESPONSE = 363
        PLAYER_TOGGLE_ARMOR_VISIBILITY_REQUEST_PACKET = 364
        CLIENTBOUND_MUSIC_PLAYBACK_FAILURE = 365
        VIRTUAL_CONTAINER_OPEN = 366
        VIRTUAL_CONTAINER_CLOSE = 367
    END_ID = sentinel()


class DisconnectFailReason(IntEnum, int32):
    UNKNOWN = 0
    CANT_CONNECT_NO_INTERNET = 1
    NO_PERMISSIONS = 2
    UNRECOVERABLE_ERROR = 3
    THIRD_PARTY_BLOCKED = 4
    THIRD_PARTY_NO_INTERNET = 5
    THIRD_PARTY_BAD_IP = value(6, cpp_name="ThirdPartyBadIP")
    THIRD_PARTY_NO_SERVER_OR_SERVER_LOCKED = 7
    VERSION_MISMATCH = 8
    SKIN_ISSUE = 9
    INVITE_SESSION_NOT_FOUND = 10
    EDU_LEVEL_SETTINGS_MISSING = 11
    LOCAL_SERVER_NOT_FOUND = 12
    LEGACY_DISCONNECT = 13
    INTERNAL_USER_LEAVE_GAME_ATTEMPTED = 14
    PLATFORM_LOCKED_SKINS_ERROR = 15
    REALMS_WORLD_UNASSIGNED = 16
    REALMS_SERVER_CANT_CONNECT = 17
    REALMS_SERVER_HIDDEN = 18
    REALMS_SERVER_DISABLED_BETA = 19
    REALMS_SERVER_DISABLED = 20
    CROSS_PLATFORM_DISABLED = 21
    TESTONLY_CANT_CONNECT = 22
    SESSION_NOT_FOUND = 23
    CLIENT_SETTINGS_INCOMPATIBLE_WITH_SERVER = 24
    SERVER_FULL = 25
    INVALID_PLATFORM_SKIN = 26
    EDITION_VERSION_MISMATCH = 27
    EDITION_MISMATCH = 28
    LEVEL_NEWER_THAN_EXE_VERSION = 29
    INTERNAL_NO_FAIL_OCCURRED = 30
    BANNED_SKIN = 31
    TIMEOUT = 32
    SERVER_NOT_FOUND = 33
    OUTDATED_SERVER = 34
    OUTDATED_CLIENT = 35
    NO_PREMIUM_PLATFORM = 36
    MULTIPLAYER_DISABLED = 37
    NO_WI_FI = 38
    WORLD_CORRUPTION = 39
    NO_REASON = 40
    DISCONNECTED = 41
    INVALID_PLAYER = 42
    LOGGED_IN_OTHER_LOCATION = 43
    SERVER_ID_CONFLICT = 44
    NOT_ALLOWED = 45
    NOT_AUTHENTICATED = 46
    INVALID_TENANT = 47
    UNKNOWN_PACKET = 48
    UNEXPECTED_PACKET = 49
    INVALID_COMMAND_REQUEST_PACKET = 50
    HOST_SUSPENDED = 51
    LOGIN_PACKET_NO_REQUEST = 52
    LOGIN_PACKET_NO_CERT = 53
    MISSING_CLIENT = 54
    KICKED = 55
    KICKED_FOR_EXPLOIT = 56
    KICKED_FOR_IDLE = 57
    RESOURCE_PACK_PROBLEM = 58
    INCOMPATIBLE_PACK = 59
    OUT_OF_STORAGE = 60
    INVALID_LEVEL = 61
    DISCONNECT_PACKET = 62
    BLOCK_MISMATCH = 63
    INVALID_HEIGHTS = 64
    INVALID_WIDTHS = 65
    CONNECTION_LOST = 66
    ZOMBIE_CONNECTION = 67
    SHUTDOWN = 68
    REASON_NOT_SET = 69
    LOADING_STATE_TIMEOUT = 70
    RESOURCE_PACK_LOADING_FAILED = 71
    SEARCHING_FOR_SESSION_LOADING_SCREEN_FAILED = 72
    NETHER_NET_PROTOCOL_VERSION = 73
    SUBSYSTEM_STATUS_ERROR = 74
    EMPTY_AUTH_FROM_DISCOVERY = 75
    EMPTY_URL_FROM_DISCOVERY = 76
    EXPIRED_AUTH_FROM_DISCOVERY = 77
    UNKNOWN_SIGNAL_SERVICE_SIGN_IN_FAILURE = 78
    XBL_JOIN_LOBBY_FAILURE = value(79, cpp_name="XBLJoinLobbyFailure")
    UNSPECIFIED_CLIENT_INSTANCE_DISCONNECTION = 80
    NETHER_NET_SESSION_NOT_FOUND = 81
    NETHER_NET_CREATE_PEER_CONNECTION = 82
    NETHER_NET_ICE = value(83, cpp_name="NetherNetICE")
    NETHER_NET_CONNECT_REQUEST = 84
    NETHER_NET_CONNECT_RESPONSE = 85
    NETHER_NET_NEGOTIATION_TIMEOUT = 86
    NETHER_NET_INACTIVITY_TIMEOUT = 87
    STALE_CONNECTION_BEING_REPLACED = 88
    REALMS_SESSION_NOT_FOUND = 89
    BAD_PACKET = 90
    with value(since=630):  # TODO: confirm against BDS
        NETHER_NET_FAILED_TO_CREATE_OFFER = 91
        NETHER_NET_FAILED_TO_CREATE_ANSWER = 92
        NETHER_NET_FAILED_TO_SET_LOCAL_DESCRIPTION = 93
        NETHER_NET_FAILED_TO_SET_REMOTE_DESCRIPTION = 94
        NETHER_NET_NEGOTIATION_TIMEOUT_WAITING_FOR_RESPONSE = 95
        NETHER_NET_NEGOTIATION_TIMEOUT_WAITING_FOR_ACCEPT = 96
        NETHER_NET_INCOMING_CONNECTION_IGNORED = 97
        NETHER_NET_SIGNALING_PARSING_FAILURE = 98
        NETHER_NET_SIGNALING_UNKNOWN_ERROR = 99
        NETHER_NET_SIGNALING_UNICAST_DELIVERY_FAILED = 100
        NETHER_NET_SIGNALING_BROADCAST_DELIVERY_FAILED = 101
        NETHER_NET_SIGNALING_GENERIC_DELIVERY_FAILED = 102
    with value(since=649):  # TODO: confirm against BDS
        EDITOR_MISMATCH_EDITOR_WORLD = 103
        EDITOR_MISMATCH_VANILLA_WORLD = 104
        WORLD_TRANSFER_NOT_PRIMARY_CLIENT = 105
        INTERNAL_REQUEST_SERVER_SHUTDOWN = 106
        CLIENT_GAME_SETUP_CANCELLED = 107
        CLIENT_GAME_SETUP_FAILED = 108
    with value(since=671):  # TODO: confirm against BDS
        NO_VENUE = 109
        NETHER_NET_SIGNALING_SIGNIN_FAILED = 110
        SESSION_ACCESS_DENIED = 111
        SERVICE_SIGNIN_ISSUE = 112
        NETHER_NET_NO_SIGNALING_CHANNEL = 113
        NETHER_NET_NOT_LOGGED_IN = 114
        NETHER_NET_CLIENT_SIGNALING_ERROR = 115
    with value(since=712):
        SUB_CLIENT_LOGIN_DISABLED = 116
    with value(since=729):
        DEEP_LINK_TRYING_TO_OPEN_DEMO_WORLD_WHILE_SIGNED_IN = 117
    with value(since=800):
        ASYNC_JOIN_TASK_DENIED = 118
    with value(since=818):
        REALMS_TIMELINE_REQUIRED = 119
        GUEST_WITHOUT_HOST = 120
        FAILED_TO_JOIN_EXPERIENCE = 121
    with value(since=827):
        NETHER_NET_DATA_CHANNEL_CLOSED = 122
    with value(since=859):
        DISCOVERY_ENVIRONMENT_MISMATCH = 123
        HOST_WITHOUT_KEYS = 124
    with value(since=898):
        HOST_SIGNED_OUT = 125
        SCRIPT_WATCHDOG_EXCEPTION = 126
        SCRIPT_MEMORY_LIMIT_EXCEEDED = 127
        STORAGE_LOW_DURING_GAMEPLAY = 128
        STORAGE_FULL_DURING_GAMEPLAY = 129
        LEVEL_STORAGE_CORRUPTION = 130
        EDITION_MISMATCH_VANILLA_TO_EDU = 131
        EDITION_MISMATCH_EDU_TO_VANILLA = 132
        EDITOR_MISMATCH_EDITOR_TO_VANILLA = 133
        EDITOR_MISMATCH_VANILLA_TO_EDITOR = 134
        DENY_LISTED = 135
    with value(since=975):
        NONCE_MISSING = 136
        NONCE_NOT_FOUND = 137
        NONCE_EXPIRED = 138
        NONCE_NOT_VALID = 139
    with value(since=1001):
        HOST_DISCONNECTED = 140
        EDITOR_JOIN_INTENT_POLICY_FAILURE = 141
    with value(since=2168):
        NETHER_NET_IDENTITY_NOT_ALLOWED = 142
        INVALID_NAME = 143
        EXPIRED_TOKEN = 144
        HOST_ACCEPTS_NO_TYPE_OF_AUTH = 145
        NOT_AUTHENTICATED_FAST_FAIL = 146
        EDITOR_NOT_ALLOWED = 147
    with value(since=2193):
        MISSING_STRUCTURE_DATA = 148
        UNSUPPORTED_TRANSPORT = 149
    with value(since=2225):
        SUB_CLIENT_LOGIN_NOT_BOUND = 150
    with value(since=2259):
        SESSION_RUNTIME_ERROR = 151
        SESSION_INVALID_RESPONSE = 152
        SESSION_NETWORK_ERROR = 153
        SESSION_SERVICE_ERROR = 154
        SESSION_SERVICE_UNAVAILABLE = 155
        SESSION_THROTTLED = 156
        SESSION_REQUEST_REJECTED = 157
        SESSION_UNKNOWN_ERROR = 158
        BROKEN_DATA = 159
    MAX_DISCONNECT_FAIL_REASON = sentinel()


class PacketViolationType(IntEnum, int32):
    UNKNOWN = -1
    PACKET_MALFORMED = 0


class PacketViolationSeverity(IntEnum, int32):
    UNKNOWN = -1
    WARNING = 0
    FINAL_WARNING = 1
    TERMINATING_CONNECTION = 2


class PlayStatus(IntEnum, int32):
    LOGIN_SUCCESS = 0
    LOGIN_FAILED_CLIENT_OLD = 1
    LOGIN_FAILED_SERVER_OLD = 2
    PLAYER_SPAWN = 3
    LOGIN_FAILED_INVALID_TENANT = 4
    LOGIN_FAILED_EDITION_MISMATCH_EDU_TO_VANILLA = 5
    LOGIN_FAILED_EDITION_MISMATCH_VANILLA_TO_EDU = 6
    LOGIN_FAILED_SERVER_FULL_SUB_CLIENT = 7
    with value(since=534):
        LOGIN_FAILED_EDITOR_MISMATCH_EDITOR_TO_VANILLA = 8
        LOGIN_FAILED_EDITOR_MISMATCH_VANILLA_TO_EDITOR = 9


@packet(id=1)
class LoginPacket:
    client_network_version: int32 = field(endian="big")
    connection_request: bytes


@packet(id=2)
class PlayStatusPacket:
    status: PlayStatus = field(type=int32, endian="big")


@packet(id=3)
class ServerToClientHandshakePacket:
    token: str


class DisconnectPacketMessages:
    message: str
    filtered_message: str = field(since=712)


@packet(id=5)
class DisconnectPacket:
    reason: DisconnectFailReason = field(since=622)
    messages: Union[DisconnectPacketMessages, None]


@packet(id=156, since=407)
class PacketViolationWarningPacket:
    violation_type: PacketViolationType
    violation_severity: PacketViolationSeverity
    violating_packet_id: MinecraftPacketIds
    violation_context: str


@packet(id=193, since=554)
class RequestNetworkSettingsPacket:
    client_network_version: int32 = field(endian="big")


@packet(id=4)
class ClientToServerHandshakePacket:
    pass


@packet(id=115)
class NetworkStackLatencyPacket:
    create_time: uint64
    from_server: bool = field(since=332)


@packet(id=129, since=361)
class ClientCacheStatusPacket:
    enabled: bool


@packet(id=192, since=554)
class ServerStatsPacket:
    server_time: float
    network_time: float


@type(since=340)
class WebSocketPacketData:
    ip: str


@packet(id=95, until=340)
class WSConnectPacket:
    ip: str


@packet(id=95, since=340)
class AutomationClientConnectPacket:
    web_socket_data: WebSocketPacketData


@packet(id=125, since=340, until=361)
class VideoStreamConnectPacketV1:
    class Action(IntEnum, uint8):
        OPEN = 0
        CLOSE = 1

    web_socket_data: WebSocketPacketData
    screenshot_frequency: float
    action: Action


@packet(id=126, since=361, until=407)
class VideoStreamConnectPacket:
    class Action(IntEnum, uint8):
        OPEN = 0
        CLOSE = 1

    web_socket_data: WebSocketPacketData
    screenshot_frequency: float
    action: Action
    width: int32
    height: int32


@type(since=361)
class MissingBlobData:
    blob_id: uint64
    blob_data: bytes


@packet(id=136, since=361)
class ClientCacheMissResponsePacket:
    blobs: list[MissingBlobData]


@type(since=554)
class PacketCompressionAlgorithm(IntEnum, uint16):
    ZLIB = value(0, cpp_name="ZLib")
    SNAPPY = 1
    NONE = value(65535, since=630)


@type(since=2259)
class SctpRecoveryProfile(IntEnum, uint8):
    DEFAULT = 0
    FAST = 1
    BALANCED = 2


@packet(id=143, since=388)
class NetworkSettingsPacket:
    compression_threshold: uint16
    with field(since=554):
        compression_algorithm: PacketCompressionAlgorithm = field(type=uint16)
        client_throttle_enabled: bool
        client_throttle_threshold: uint8
        client_throttle_scalar: float
    sctp_recovery_profile: SctpRecoveryProfile = field(since=2259)


@packet(id=94)
class SubClientLoginPacket:
    connection_request: bytes


@packet(id=135, since=361, until=1001)
class ClientCacheBlobStatusPacket:
    missing_count: uvarint32
    found_count: uvarint32
    missing_ids: list[uint64] = field(count=lambda p: p.missing_count)
    found_ids: list[uint64] = field(count=lambda p: p.found_count)


@packet(id=135, since=1001)
class ClientCacheBlobStatusPacket:
    missing_ids: list[uint64]
    found_ids: list[uint64]


class GamePublishSetting(IntEnum, int32):
    NO_MULTI_PLAY = 0
    INVITE_ONLY = 1
    FRIENDS_ONLY = 2
    FRIENDS_OF_FRIENDS = 3
    PUBLIC = 4


class NetworkPermissions:
    server_auth_sound_enabled: bool


@type(until=944)
class NetworkBlockPosition:
    x: varint32
    y: int32 = field(type=uvarint32)
    z: varint32


@packet(id=23, since=388, until=685)
class TickSyncPacket:
    client_request_timestamp: int64
    server_reception_response_timestamp: int64
