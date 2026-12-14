"""Packets and types relating to sounds and music."""

from enum import IntEnum, auto
from typing import Literal

from protocol import field, int32, int64, packet, type, uint8, uint32, uint64, value, varint32
from protocol.actor import ActorRuntimeID, ActorType, ActorUniqueID
from protocol.common import BlockPos, Vec3
from protocol.network import NetworkBlockPosition

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


class LevelSoundEvent(IntEnum, uint32):
    ITEM_USE_ON = 0
    HIT = 1
    STEP = 2
    FLY = 3
    JUMP = 4
    BREAK = 5
    PLACE = 6
    HEAVY_STEP = 7
    GALLOP = 8
    FALL = 9
    AMBIENT = 10
    AMBIENT_BABY = 11
    AMBIENT_IN_WATER = 12
    BREATHE = 13
    DEATH = 14
    DEATH_IN_WATER = 15
    DEATH_TO_ZOMBIE = 16
    HURT = 17
    HURT_IN_WATER = 18
    MAD = 19
    BOOST = 20
    BOW = 21
    SQUISH_BIG = 22
    SQUISH_SMALL = 23
    FALL_BIG = 24
    FALL_SMALL = 25
    SPLASH = 26
    FIZZ = 27
    FLAP = 28
    SWIM = 29
    DRINK = 30
    EAT = 31
    TAKEOFF = 32
    SHAKE = 33
    PLOP = 34
    LAND = 35
    SADDLE = 36
    ARMOR = 37
    ARMOR_PLACE = 38
    ADD_CHEST = 39
    THROW = 40
    ATTACK = 41
    ATTACK_NO_DAMAGE = 42
    ATTACK_STRONG = 43
    WARN = 44
    SHEAR = 45
    MILK = 46
    THUNDER = 47
    EXPLODE = 48
    FIRE = 49
    IGNITE = 50
    FUSE = 51
    STARE = 52
    SPAWN = 53
    SHOOT = 54
    BREAK_BLOCK = 55
    LAUNCH = 56
    BLAST = 57
    LARGE_BLAST = 58
    TWINKLE = 59
    REMEDY = 60
    UNFECT = 61
    LEVEL_UP = 62
    BOW_HIT = 63
    BULLET_HIT = 64
    EXTINGUISH_FIRE = 65
    ITEM_FIZZ = 66
    CHEST_OPEN = 67
    CHEST_CLOSED = 68
    SHULKER_BOX_OPEN = 69
    SHULKER_BOX_CLOSED = 70
    ENDER_CHEST_OPEN = 71
    ENDER_CHEST_CLOSED = 72
    POWER_ON = 73
    POWER_OFF = 74
    ATTACH = 75
    DETACH = 76
    DENY = 77
    TRIPOD = 78
    POP = 79
    DROP_SLOT = 80
    NOTE = 81
    THORNS = 82
    PISTON_IN = 83
    PISTON_OUT = 84
    PORTAL = 85
    WATER = 86
    LAVA_POP = 87
    LAVA = 88
    BURP = 89
    BUCKET_FILL_WATER = 90
    BUCKET_FILL_LAVA = 91
    BUCKET_EMPTY_WATER = 92
    BUCKET_EMPTY_LAVA = 93
    EQUIP_CHAIN = 94
    EQUIP_DIAMOND = 95
    EQUIP_GENERIC = 96
    EQUIP_GOLD = 97
    EQUIP_IRON = 98
    EQUIP_LEATHER = 99
    EQUIP_ELYTRA = 100
    RECORD13 = 101
    RECORD_CAT = 102
    RECORD_BLOCKS = 103
    RECORD_CHIRP = 104
    RECORD_FAR = 105
    RECORD_MALL = 106
    RECORD_MELLOHI = 107
    RECORD_STAL = 108
    RECORD_STRAD = 109
    RECORD_WARD = 110
    RECORD11 = 111
    RECORD_WAIT = 112
    RECORD_NULL = 113
    FLOP = 114
    GUARDIAN_CURSE = 115
    MOB_WARNING = 116
    MOB_WARNING_BABY = 117
    TELEPORT = 118
    SHULKER_OPEN = 119
    SHULKER_CLOSE = 120
    HAGGLE = 121
    HAGGLE_YES = 122
    HAGGLE_NO = 123
    HAGGLE_IDLE = 124
    CHORUS_GROW = 125
    CHORUS_DEATH = 126
    GLASS = 127
    POTION_BREWED = 128
    CAST_SPELL = 129
    PREPARE_ATTACK_SPELL = 130
    PREPARE_SUMMON = 131
    PREPARE_WOLOLO = 132
    FANG = 133
    CHARGE = 134
    TAKE_PICTURE = 135
    PLACE_LEASH_KNOT = 136
    BREAK_LEASH_KNOT = 137
    AMBIENT_GROWL = 138
    AMBIENT_WHINE = 139
    AMBIENT_PANT = 140
    AMBIENT_PURR = 141
    AMBIENT_PURREOW = 142
    DEATH_MIN_VOLUME = 143
    DEATH_MID_VOLUME = 144
    IMITATE_BLAZE = 145
    IMITATE_CAVE_SPIDER = 146
    IMITATE_CREEPER = 147
    IMITATE_ELDER_GUARDIAN = 148
    IMITATE_ENDER_DRAGON = 149
    IMITATE_ENDERMAN = 150
    IMITATE_ENDERMITE = 151
    IMITATE_EVOCATION_ILLAGER = 152
    IMITATE_GHAST = 153
    IMITATE_HUSK = 154
    with value(until=712):
        IMITATE_ILLUSION_ILLAGER = 155
    IMITATE_MAGMA_CUBE = 156
    IMITATE_POLAR_BEAR = 157
    IMITATE_SHULKER = 158
    IMITATE_SILVERFISH = 159
    IMITATE_SKELETON = 160
    IMITATE_SLIME = 161
    IMITATE_SPIDER = 162
    IMITATE_STRAY = 163
    IMITATE_VEX = 164
    IMITATE_VINDICATION_ILLAGER = 165
    IMITATE_WITCH = 166
    IMITATE_WITHER = 167
    IMITATE_WITHER_SKELETON = 168
    IMITATE_WOLF = 169
    IMITATE_ZOMBIE = 170
    IMITATE_ZOMBIE_PIGMAN = 171
    IMITATE_ZOMBIE_VILLAGER = 172
    ENDER_EYE_PLACED = 173
    END_PORTAL_CREATED = 174
    ANVIL_USE = 175
    BOTTLE_DRAGON_BREATH = 176
    PORTAL_TRAVEL = 177
    TRIDENT_HIT = 178
    TRIDENT_RETURN = 179
    TRIDENT_RIPTIDE_1 = 180, "TridentRiptide_1"
    TRIDENT_RIPTIDE_2 = 181, "TridentRiptide_2"
    TRIDENT_RIPTIDE_3 = 182, "TridentRiptide_3"
    TRIDENT_THROW = 183
    TRIDENT_THUNDER = 184
    TRIDENT_HIT_GROUND = 185
    DEFAULT = 186
    FLETCHING_TABLE_USE = value(187, since=354)
    ELEM_CONSTRUCT_OPEN = 188
    ICE_BOMB_HIT = 189
    BALLOON_POP = 190
    LT_REACTION_ICE_BOMB = 191
    LT_REACTION_BLEACH = 192
    LT_REACTION_ELEPHANT_TOOTHPASTE = 193
    LT_REACTION_ELEPHANT_TOOTHPASTE2 = 194
    LT_REACTION_GLOW_STICK = 195
    LT_REACTION_GLOW_STICK2 = 196
    LT_REACTION_LUMINOL = 197
    LT_REACTION_SALT = 198
    LT_REACTION_FERTILIZER = 199
    LT_REACTION_FIREBALL = 200
    LT_REACTION_MAGNESIUM_SALT = 201
    LT_REACTION_MISC_FIRE = 202
    LT_REACTION_FIRE = 203
    LT_REACTION_MISC_EXPLOSION = 204
    LT_REACTION_MISC_MYSTICAL = 205
    LT_REACTION_MISC_MYSTICAL2 = 206
    LT_REACTION_PRODUCT = 207
    SPARKLER_USE = 208
    GLOW_STICK_USE = 209
    SPARKLER_ACTIVE = 210
    CONVERT_TO_DROWNED = 211
    BUCKET_FILL_FISH = 212
    BUCKET_EMPTY_FISH = 213
    BUBBLE_COLUMN_UPWARDS = 214
    BUBBLE_COLUMN_DOWNWARDS = 215
    BUBBLE_POP = 216
    BUBBLE_UP_INSIDE = 217
    BUBBLE_DOWN_INSIDE = 218
    HURT_BABY = 219
    DEATH_BABY = 220
    STEP_BABY = 221
    SPAWN_BABY = 222
    BORN = 223
    TURTLE_EGG_BREAK = 224
    TURTLE_EGG_CRACK = 225
    TURTLE_EGG_HATCHED = 226
    LAY_EGG = 227
    TURTLE_EGG_ATTACKED = 228
    BEACON_ACTIVATE = 229
    BEACON_AMBIENT = 230
    BEACON_DEACTIVATE = 231
    BEACON_POWER = 232
    CONDUIT_ACTIVATE = 233
    CONDUIT_AMBIENT = 234
    CONDUIT_ATTACK = 235
    CONDUIT_DEACTIVATE = 236
    CONDUIT_SHORT = 237
    SWOOP = 238
    with value(since=313):
        BAMBOO_SAPLING_PLACE = 239
        PRE_SNEEZE = 240
        SNEEZE = 241
        AMBIENT_TAME = 242
        SCARED = 243
        SCAFFOLDING_CLIMB = 244
        CROSSBOW_LOADING_START = 245
        CROSSBOW_LOADING_MIDDLE = 246
        CROSSBOW_LOADING_END = 247
        CROSSBOW_SHOOT = 248
        CROSSBOW_QUICK_CHARGE_START = 249
        CROSSBOW_QUICK_CHARGE_MIDDLE = 250
        CROSSBOW_QUICK_CHARGE_END = 251
        AMBIENT_AGGRESSIVE = 252
        AMBIENT_WORRIED = 253
        CANT_BREED = 254
    with value(since=340):
        SHIELD_BLOCK = 255
        LECTERN_BOOK_PLACE = 256
    with value(since=354):
        GRINDSTONE_USE = 257
        BELL = 258
        CAMPFIRE_CRACKLE = 259
        ROAR = 260
        STUN = 261
        SWEET_BERRY_BUSH_HURT = 262
        SWEET_BERRY_BUSH_PICK = 263
        CARTOGRAPHY_TABLE_USE = 264
    with value(since=354, until=361):
        UI_STONECUTTER_USE = 265
    with value(since=361):
        STONECUTTER_USE = 265
    with value(since=354):
        COMPOSTER_EMPTY = 266
        COMPOSTER_FILL = 267
        COMPOSTER_FILL_LAYER = 268
        COMPOSTER_READY = 269
        BARREL_OPEN = 270
        BARREL_CLOSE = 271
        RAID_HORN = 272
        LOOM_USE = 273
    with value(since=361):
        AMBIENT_IN_RAID = 274
        UI_CARTOGRAPHY_TABLE_USE = 275
        UI_STONECUTTER_USE = 276
        UI_LOOM_USE = 277
        SMOKER_USE = 278
        BLAST_FURNACE_USE = 279
        SMITHING_TABLE_USE = 280
    with value(since=388):
        SCREECH = 281
        SLEEP = 282
        FURNACE_USE = 283
        MOOSHROOM_CONVERT = 284
        MILK_SUSPICIOUSLY = 285
        CELEBRATE = 286
    with value(since=389):
        JUMP_PREVENT = 287
        AMBIENT_POLLINATE = 288
        BEEHIVE_DRIP = 289
        BEEHIVE_ENTER = 290
        BEEHIVE_EXIT = 291
        BEEHIVE_WORK = 292
        BEEHIVE_SHEAR = 293
        HONEYBOTTLE_DRINK = 294
    with value(since=407):
        AMBIENT_CAVE = 295
        RETREAT = 296
        CONVERT_TO_ZOMBIFIED = 297
        ADMIRE = 298
        STEP_LAVA = 299
        TEMPT = 300
        PANIC = 301
        ANGRY = 302
        AMBIENT_MOOD_WARPED_FOREST = 303
        AMBIENT_MOOD_SOULSAND_VALLEY = 304
        AMBIENT_MOOD_NETHER_WASTES = 305
        AMBIENT_MOOD_BASALT_DELTAS = 306
        AMBIENT_MOOD_CRIMSON_FOREST = 307
        RESPAWN_ANCHOR_CHARGE = 308
        RESPAWN_ANCHOR_DEPLETE = 309
        RESPAWN_ANCHOR_SET_SPAWN = 310
        RESPAWN_ANCHOR_AMBIENT = 311
        SOUL_ESCAPE_QUIET = 312
        SOUL_ESCAPE_LOUD = 313
        RECORD_PIGSTEP = 314
        LINK_COMPASS_TO_LODESTONE = 315
        USE_SMITHING_TABLE = 316
    EQUIP_NETHERITE = value(317, since=408)
    with value(since=428):
        AMBIENT_LOOP_WARPED_FOREST = 318
        AMBIENT_LOOP_SOULSAND_VALLEY = 319
        AMBIENT_LOOP_NETHER_WASTES = 320
        AMBIENT_LOOP_BASALT_DELTAS = 321
        AMBIENT_LOOP_CRIMSON_FOREST = 322
        AMBIENT_ADDITION_WARPED_FOREST = 323
        AMBIENT_ADDITION_SOULSAND_VALLEY = 324
        AMBIENT_ADDITION_NETHER_WASTES = 325
        AMBIENT_ADDITION_BASALT_DELTAS = 326
        AMBIENT_ADDITION_CRIMSON_FOREST = 327
        SCULK_SENSOR_POWER_ON = 328
        SCULK_SENSOR_POWER_OFF = 329
    with value(since=431):
        BUCKET_FILL_POWDER_SNOW = 330
        BUCKET_EMPTY_POWDER_SNOW = 331
        POINTED_DRIPSTONE_CAULDRON_DRIP_WATER = 332
        POINTED_DRIPSTONE_CAULDRON_DRIP_LAVA = 333
        POINTED_DRIPSTONE_DRIP_WATER = 334
        POINTED_DRIPSTONE_DRIP_LAVA = 335
        CAVE_VINES_PICK_BERRIES = 336
        BIG_DRIPLEAF_TILT_DOWN = 337
        BIG_DRIPLEAF_TILT_UP = 338
    with value(since=440):
        COPPER_WAX_ON = 339
        COPPER_WAX_OFF = 340
        SCRAPE = 341
        PLAYER_HURT_DROWN = 342
        PLAYER_HURT_ON_FIRE = 343
        PLAYER_HURT_FREEZE = 344
        USE_SPYGLASS = 345
        STOP_USING_SPYGLASS = 346
        AMETHYST_BLOCK_CHIME = 347
        AMBIENT_SCREAMER = 348
        HURT_SCREAMER = 349
        DEATH_SCREAMER = 350
        MILK_SCREAMER = 351
        JUMP_TO_BLOCK = 352
        PRE_RAM = 353
        PRE_RAM_SCREAMER = 354
        RAM_IMPACT = 355
        RAM_IMPACT_SCREAMER = 356
        SQUID_INK_SQUIRT = 357
        GLOW_SQUID_INK_SQUIRT = 358
        CONVERT_TO_STRAY = 359
    with value(since=448):
        CAKE_ADD_CANDLE = 360
        EXTINGUISH_CANDLE = 361
        AMBIENT_CANDLE = 362
    with value(since=465):
        BLOCK_CLICK = 363
        BLOCK_CLICK_FAIL = 364
    with value(since=471):
        SCULK_CATALYST_BLOOM = 365
        SCULK_SHRIEKER_SHRIEK = 366
        NEARBY_CLOSE = 367
        NEARBY_CLOSER = 368
        NEARBY_CLOSEST = 369
        AGITATED = 370
    RECORD_OTHERSIDE = value(371, since=475)
    with value(since=486):
        TONGUE = 372
        CRACK_IRON_GOLEM = 373
        REPAIR_IRON_GOLEM = 374
    with value(since=503):
        LISTENING = 375
        HEARTBEAT = 376
        HORN_BREAK = 377
        SCULK_PLACE = value(378, until=527)
        SCULK_SPREAD = 379
        SCULK_CHARGE = 380
        SCULK_SENSOR_PLACE = 381
        SCULK_SHRIEKER_PLACE = 382
        GOAT_CALL0 = 383
        GOAT_CALL1 = 384
        GOAT_CALL2 = 385
        GOAT_CALL3 = 386
        GOAT_CALL4 = 387
        GOAT_CALL5 = 388
        GOAT_CALL6 = 389
        GOAT_CALL7 = 390
    with value(since=503, until=527):
        GOAT_CALL8 = 391
        GOAT_CALL9 = 392
        GOAT_HARMONY0 = 393
        GOAT_HARMONY1 = 394
        GOAT_HARMONY2 = 395
        GOAT_HARMONY3 = 396
        GOAT_HARMONY4 = 397
        GOAT_HARMONY5 = 398
        GOAT_HARMONY6 = 399
        GOAT_HARMONY7 = 400
        GOAT_HARMONY8 = 401
        GOAT_HARMONY9 = 402
        GOAT_MELODY0 = 403
        GOAT_MELODY1 = 404
        GOAT_MELODY2 = 405
        GOAT_MELODY3 = 406
        GOAT_MELODY4 = 407
        GOAT_MELODY5 = 408
        GOAT_MELODY6 = 409
        GOAT_MELODY7 = 410
        GOAT_MELODY8 = 411
        GOAT_MELODY9 = 412
        GOAT_BASS0 = 413
        GOAT_BASS1 = 414
        GOAT_BASS2 = 415
        GOAT_BASS3 = 416
        GOAT_BASS4 = 417
        GOAT_BASS5 = 418
        GOAT_BASS6 = 419
        GOAT_BASS7 = 420
        GOAT_BASS8 = 421
        GOAT_BASS9 = 422
    with value(since=527):
        IMITATE_WARDEN = 426
        LISTENING_ANGRY = 427
        ITEM_GIVEN = 428, "Item_Given"
        ITEM_TAKEN = 429, "Item_Taken"
        DISAPPEARED = 430
        REAPPEARED = 431
    with value(since=534):
        DRINK_MILK = 432
    with value(since=527):
        FROGSPAWN_HATCHED = 433
        LAY_SPAWN = 434
        FROGSPAWN_BREAK = 435
        SONIC_BOOM = 436
        SONIC_CHARGE = 437
        ITEM_THROWN = 438, "Item_Thrown"
        RECORD5 = 439
        CONVERT_TO_FROG = 440
    with value(since=534):
        RECORD_PLAYING = 441
    with value(since=554):
        ENCHANTING_TABLE_USE = 442
    with value(since=560):
        STEP_SAND = 443
        DASH_READY = 444
    with value(since=557):
        BUNDLE_DROP_CONTENTS = 445
        BUNDLE_INSERT = 446
        BUNDLE_REMOVE_ONE = 447
    with value(since=560):
        PRESSURE_PLATE_CLICK_OFF = 448
        PRESSURE_PLATE_CLICK_ON = 449
        BUTTON_CLICK_OFF = 450
        BUTTON_CLICK_ON = 451
        DOOR_OPEN = 452
        DOOR_CLOSE = 453
        TRAPDOOR_OPEN = 454
        TRAPDOOR_CLOSE = 455
        FENCE_GATE_OPEN = 456
        FENCE_GATE_CLOSE = 457
    with value(since=567):
        INSERT = 458
        PICKUP = 459
        INSERT_ENCHANTED = 460
        PICKUP_ENCHANTED = 461
    with value(since=575):
        BRUSH = 462
        BRUSH_COMPLETED = 463
        SHATTER_DECORATED_POT = 464
        BREAK_DECORATED_POT = 465
    with value(since=589):
        SNIFFER_EGG_CRACK = 466
        SNIFFER_EGG_HATCHED = 467
        WAXED_SIGN_INTERACT_FAIL = 468
        RECORD_RELIC = 469
    with value(since=618):
        BUMP = 470
        PUMPKIN_CARVE = 471
        CONVERT_HUSK_TO_ZOMBIE = 472
        PIG_DEATH = 473
        HOGLIN_CONVERT_TO_ZOMBIFIED = 474
        AMBIENT_UNDERWATER_ENTER = 475
        AMBIENT_UNDERWATER_EXIT = 476
    with value(since=622):
        BOTTLE_FILL = 477
        BOTTLE_EMPTY = 478
    with value(since=630):
        CRAFTER_CRAFT = 479
        CRAFTER_FAIL = 480
        DECORATED_POT_INSERT = 481
        DECORATED_POT_INSERT_FAIL = 482
        CRAFTER_DISABLE_SLOT = 483
        TRIAL_SPAWNER_OPEN_SHUTTER = 484  # TODO: 484..489 unnamed before 649
        TRIAL_SPAWNER_EJECT_ITEM = 485
        TRIAL_SPAWNER_DETECT_PLAYER = 486
        TRIAL_SPAWNER_SPAWN_MOB = 487
        TRIAL_SPAWNER_CLOSE_SHUTTER = 488
        TRIAL_SPAWNER_AMBIENT = 489
        COPPER_BULB_TURN_ON = 490
        COPPER_BULB_TURN_OFF = 491
    with value(since=649):
        AMBIENT_IN_AIR = 492
        BREEZE_WIND_CHARGE_BURST = 493
        IMITATE_BREEZE = 494
        ARMADILLO_BRUSH = 495
        ARMADILLO_SCUTE_DROP = 496
        EQUIP_WOLF = 497
        UNEQUIP_WOLF = 498
        REFLECT = 499
    with value(since=662):
        VAULT_OPEN_SHUTTER = 500
        VAULT_CLOSE_SHUTTER = 501
        VAULT_EJECT_ITEM = 502
        VAULT_INSERT_ITEM = 503
        VAULT_INSERT_ITEM_FAIL = 504
        VAULT_AMBIENT = 505
        VAULT_ACTIVATE = 506
        VAULT_DEACTIVATE = 507
        HURT_REDUCED = 508
        WIND_CHARGE_BURST = 509
    with value(since=712):
        IMITATE_BOGGED = 510
    with value(since=671):
        WOLF_ARMOR_CRACK = 511
        WOLF_ARMOR_BREAK = 512
        WOLF_ARMOR_REPAIR = 513
        MACE_SMASH_AIR = 514
        MACE_SMASH_GROUND = 515
    with value(since=685):
        TRIAL_SPAWNER_CHARGE_ACTIVATE = 516
        TRIAL_SPAWNER_AMBIENT_OMINOUS = 517
        OMINOUS_ITEM_SPAWNER_SPAWN_ITEM = 518
        OMINOUS_BOTTLE_END_USE = 519
    with value(since=671):
        MACE_HEAVY_SMASH_GROUND = 520
    with value(since=685):
        OMINOUS_ITEM_SPAWNER_SPAWN_ITEM_BEGIN = 521
        APPLY_EFFECT_BAD_OMEN = 523
        APPLY_EFFECT_RAID_OMEN = 524
        APPLY_EFFECT_TRIAL_OMEN = 525
        OMINOUS_ITEM_SPAWNER_ABOUT_TO_SPAWN_ITEM = 526
        RECORD_CREATOR = 527
        RECORD_CREATOR_MUSIC_BOX = 528
        RECORD_PRECIPICE = 529
    with value(since=712):
        VAULT_REJECT_REWARDED_PLAYER = 530
    with value(since=729):
        IMITATE_DROWNED = 531
        IMITATE_CREAKING = value(532, since=766)
        BUNDLE_INSERT_FAIL = 533
    with value(since=766):
        SPONGE_ABSORB = 534
        CREAKING_HEART_TRAIL = 536
        CREAKING_HEART_SPAWN = 537
        ACTIVATE = 538
        DEACTIVATE = 539
        FREEZE = 540
        UNFREEZE = 541
        OPEN = 542
        OPEN_LONG = 543
        CLOSE = 544
        CLOSE_LONG = 545
    with value(since=800):
        IMITATE_PHANTOM = 546
        IMITATE_ZOGLIN = 547
        IMITATE_GUARDIAN = 548
        IMITATE_RAVAGER = 549
        IMITATE_PILLAGER = 550
        PLACE_IN_WATER = 551
        STATE_CHANGE = 552
        IMITATE_HAPPY_GHAST = 553
        UNEQUIP_GENERIC = 554
    with value(since=818):
        RECORD_TEARS = 555
        THE_END_LIGHT_FLASH = 556
        LEAD_LEASH = 557
        LEAD_UNLEASH = 558
        LEAD_BREAK = 559
        UNSADDLE = 560
    with value(since=827):
        EQUIP_COPPER = 561
    with value(since=819, until=827):
        RECORD_LAVA_CHICKEN = 561
    with value(since=827):
        RECORD_LAVA_CHICKEN = 562
    with value(since=844):
        PLACE_ITEM = 563
        SINGLE_ITEM_SWAP = 564
        MULTI_ITEM_SWAP = 565
    with value(since=898):
        LUNGE1 = 566
        LUNGE2 = 567
        LUNGE3 = 568
        ATTACK_CRITICAL = 569
        SPEAR_ATTACK_HIT = 570
        SPEAR_ATTACK_MISS = 571
        WOODEN_SPEAR_ATTACK_HIT = 572
        WOODEN_SPEAR_ATTACK_MISS = 573
        IMITATE_PARCHED = 574
        IMITATE_CAMEL_HUSK = 575
        SPEAR_USE = 576
        WOODEN_SPEAR_USE = 577
    with value(since=924):
        SADDLE_IN_WATER = 578
        STONE_SPEAR_ATTACK_HIT = 579
        IRON_SPEAR_ATTACK_HIT = 580
        COPPER_SPEAR_ATTACK_HIT = 581
        GOLDEN_SPEAR_ATTACK_HIT = 582
        DIAMOND_SPEAR_ATTACK_HIT = 583
        NETHERITE_SPEAR_ATTACK_HIT = 584
        STONE_SPEAR_ATTACK_MISS = 585
        IRON_SPEAR_ATTACK_MISS = 586
        COPPER_SPEAR_ATTACK_MISS = 587
        GOLDEN_SPEAR_ATTACK_MISS = 588
        DIAMOND_SPEAR_ATTACK_MISS = 589
        NETHERITE_SPEAR_ATTACK_MISS = 590
        STONE_SPEAR_USE = 591
        IRON_SPEAR_USE = 592
        COPPER_SPEAR_USE = 593
        GOLDEN_SPEAR_USE = 594
        DIAMOND_SPEAR_USE = 595
        NETHERITE_SPEAR_USE = 596
    with value(since=944):
        PAUSE_GROWTH = 597
        RESET_GROWTH = 598
    with value(since=975):
        PUSHED_BY_PLAYER = 599
        BOUNCE = 600
    with value(since=1001):
        SLIME_LANDING = 601
        ABSORB_BLOCK = 602
        EJECT_BLOCK = 603
        GEYSER_ERUPTION_START = 604
        GEYSER_ERUPTION_ACTIVE = 605
        RECORD_BOUNCE = 606
        BUCKET_FILL_LAND_ANIMAL = 607
        BUCKET_EMPTY_LAND_ANIMAL = 608
        GEYSER_CONTINUOUS_ERUPTION_START = 609
        GEYSER_CONTINUOUS_ERUPTION_ACTIVE = 610
    with value(since=2168):
        MOUNT = 611
        DISMOUNT = 612
        STRAW_BED_BREAK_LEAVE = 613
    with value(since=2225, until=2259):
        ICE_BALL_BREAK = 614
    with value(since=2259):
        CONVERT_TO_FROSTBITE = 614
        CONVERT_TO_ZOMBIE = 615
        CRACK = 616
        ICE_BALL_THROW = 617
        RECORD_FLURRY = 618
        IMITATE_FROSTBITE = 619
    with value(until=465):
        UNDEFINED = auto()
    with value(since=465, until=471):
        UNDEFINED = 371
    with value(since=471, until=662):
        UNDEFINED = auto()
    with value(since=662, until=671):
        UNDEFINED = 511  # TODO: 510 unnamed before 712
    with value(since=671):
        UNDEFINED = auto()


type ServerSoundHandle = uint64


@type(since=2259)
class SoundAttachOptions:
    entity_to_attach_to_id: ActorRuntimeID


@packet(id=86, until=944)
class PlaySoundPacket:
    name: str
    pos: NetworkBlockPosition
    volume: float
    pitch: float


@packet(id=86, since=944)
class PlaySoundPacket:
    name: str
    pos: BlockPos
    volume: float
    pitch: float
    loop_count: varint32 = field(since=2168)
    bypass_listener_range_check: bool = field(since=2193)
    server_sound_handle: ServerSoundHandle | None = field(since=975)
    playback_position_seconds: float | None = field(since=2193)
    start_delay_seconds: float | None = field(since=2259)
    attach_options: SoundAttachOptions | None = field(since=2259)


@packet(id=348, since=1001, until=2168)
class ClientboundUpdateSoundDataPacket:
    server_sound_handle: ServerSoundHandle
    sound_event: SoundDataEvent = field(type=str)


@type(since=2225)
class SoundDataEventType(IntEnum, uint8):
    STOP = 0
    SET_VOLUME = 1
    SET_PITCH = 2
    FADE = 3
    SEEK_TO = 4
    PAUSE = 5
    RESUME = 6


@type(since=2168)
class Stop:
    type: Literal[SoundDataEventType.STOP] = field(since=2225)


@type(since=2168)
class SetVolume:
    type: Literal[SoundDataEventType.SET_VOLUME] = field(since=2225)
    volume: float


@type(since=2168)
class SetPitch:
    type: Literal[SoundDataEventType.SET_PITCH] = field(since=2225)
    pitch: float


@type(since=2168)
class Fade:
    type: Literal[SoundDataEventType.FADE] = field(since=2225)
    duration: float
    target_volume: float


@type(since=2168)
class SeekTo:
    type: Literal[SoundDataEventType.SEEK_TO] = field(since=2225)
    seconds: float


@type(since=2168)
class Pause:
    type: Literal[SoundDataEventType.PAUSE] = field(since=2225)


@type(since=2168)
class Resume:
    type: Literal[SoundDataEventType.RESUME] = field(since=2225)


@packet(id=348, since=2168)
class ClientboundUpdateSoundDataPacket:
    server_sound_handle: ServerSoundHandle
    event: Stop | SetVolume | SetPitch | Fade | SeekTo | Pause | Resume = field(duplicate=7, until=2225)
    event: Stop | SetVolume | SetPitch | Fade | SeekTo | Pause | Resume = field(since=2225)


@packet(id=123, since=332, until=1001)
class LevelSoundEventPacket:
    event_id: LevelSoundEvent
    pos: Vec3
    data: varint32
    actor_identifier: str
    is_baby: bool
    is_global: bool
    actor: ActorUniqueID = field(type=int64, since=786)
    fire_at_position: Vec3 | None = field(since=975)


@packet(id=123, since=1001)
class LevelSoundEventPacket:
    sound_event: str
    pos: Vec3
    data: varint32
    actor_identifier: str
    is_baby: bool
    is_global: bool
    actor: ActorUniqueID = field(type=int64)
    fire_at_position: Vec3 | None


@packet(id=352, since=2193)
class RecordStartedPacket:
    block_pos: BlockPos
    server_sound_handle: ServerSoundHandle


@packet(id=87)
class StopSoundPacket:
    name: str
    stop_all: bool
    stop_music_legacy: bool = field(since=712)


@type(since=2225)
class SignedAudioContent:
    compact_jwt: str


@type(since=2225)
class AudioContentPlaybackType(IntEnum, uint8):
    MUSIC = 0
    SOUND = 1
    CONCURRENT_MUSIC = value(2, since=2259)


@packet(id=359, since=2225)
class ClientboundPlayAudioContentPacket:
    shared_metadata: SignedAudioContent
    playback_content: SignedAudioContent
    playback_type: AudioContentPlaybackType = field(type=str)
    play_sound: PlaySoundPacket


@type(since=2225)
class AudioContentRegistrationEntry:
    audio_content_id: str
    shared_metadata: SignedAudioContent
    server_content: SignedAudioContent
    playback_content: SignedAudioContent


@packet(id=360, since=2225)
class ServerboundRegisterAudioContentPacket:
    registrations: list[AudioContentRegistrationEntry]


@packet(id=362, since=2259)
class ServerboundRequestOnlineMusicPlaybackPacket:
    request_id: uint32
    sound_event_name: str


@type(since=2259)
class MusicPlaybackState(IntEnum, uint8):
    LOCAL = 0
    ONLINE = 1
    NOT_FOUND = 2
    PENDING = 3


@packet(id=363, since=2259)
class ClientboundOnlineMusicPlaybackResponsePacket:
    request_id: uint32
    state: MusicPlaybackState = field(type=str)
    shared_metadata: SignedAudioContent
    playback_content: SignedAudioContent


@type(since=2259)
class MusicPlaybackFailureEntry:
    state: MusicPlaybackState = field(type=str)
    description: str


@packet(id=365, since=2259)
class ClientboundMusicPlaybackFailurePacket:
    failures: list[MusicPlaybackFailureEntry]


@type(until=2168)
class SoundDataEvent(IntEnum, int32):
    STOP = 0


@packet(id=24, until=786)
class LevelSoundEventPacketV1:
    event_id: LevelSoundEvent = field(type=uint8)
    pos: Vec3
    data: varint32
    entity_type: ActorType
    is_baby_mob: bool
    is_global: bool


@packet(id=120, since=313, until=786)
class LevelSoundEventPacketV2:
    event_id: LevelSoundEvent = field(type=uint8)
    pos: Vec3
    data: varint32
    entity_identifier: str
    is_baby_mob: bool
    is_global: bool
