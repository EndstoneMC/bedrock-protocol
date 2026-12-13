#include <algorithm>
#include <cstdint>
#include <optional>
#include <string_view>
#include <type_traits>
#include <utility>

#include <bedrock/protocol.hpp>

namespace bp = bedrock::protocol;

namespace {

template <int From, int To>
constexpr std::optional<std::uint32_t> carrySound(std::uint32_t number) noexcept
{
    const auto sound = bp::enum_cast_<From, bp::LevelSoundEvent>(number).value_or(bp::LevelSoundEvent::Undefined);
    return bp::enum_integer_<To>(sound).or_else([] { return bp::enum_integer_<To>(bp::LevelSoundEvent::Undefined); });
}

template <int V, typename E>
concept numbered = requires(E value) { bp::enum_integer_<V>(value); };

template <int V, typename E>
concept named = requires(E value) { bp::enum_name_<V>(value); };

using CmdEntry = std::pair<bp::CurrentCmdVersion, std::string_view>;
using LegacyTextOrigin = bp::LegacyTextProcessingEventOrigin_<557>;

constexpr int below = bp::ProtocolVersion::MINIMUM_VERSION.getProtocol() - 1;
constexpr int above = bp::ProtocolVersion::MAXIMUM_VERSION.getProtocol() + 1;

}  // namespace

static_assert(bp::enum_cast_<557, LegacyTextOrigin>(11) == LegacyTextOrigin::SlashCommandNonChat);
static_assert(bp::enum_cast_<560, LegacyTextOrigin>(12) == LegacyTextOrigin::ScoreboardText);
static_assert(bp::enum_cast_<560, LegacyTextOrigin>(13) == LegacyTextOrigin::TickingAreaText);
static_assert(!bp::enum_cast_<567, LegacyTextOrigin>(12));
static_assert(!bp::enum_cast_<567, LegacyTextOrigin>(13));
static_assert(bp::enum_cast_<589, bp::TextProcessingEventOrigin>(11) == bp::TextProcessingEventOrigin::KickCommand);
static_assert(!bp::enum_cast_<560, bp::MinecraftPacketIds>(197));
static_assert(bp::enum_cast_<567, bp::MinecraftPacketIds>(197) == bp::MinecraftPacketIds::ClientCheatAbilityPacket);
static_assert(carrySound<2225, 2193>(615U) == 614U);
static_assert(carrySound<2225, 2193>(614U) == 614U);
static_assert(*bp::enum_integer_<2225>(bp::ContainerType::DiscPress) == 38);
static_assert(!bp::enum_integer_<2193>(bp::ContainerType::DiscPress));
static_assert(!bp::enum_contains_<2193>(bp::ContainerType::DiscPress));
static_assert(bp::enum_contains_<2225>(bp::ContainerType::DiscPress));
static_assert(std::ranges::all_of(bp::enum_values_<2225, bp::ContainerType>(), [](bp::ContainerType type) {
    return bp::enum_contains_<2193>(type) || type == bp::ContainerType::DiscPress;
}));
static_assert(std::ranges::none_of(bp::enum_values_<2193, bp::ContainerType>(),
                                   [](bp::ContainerType type) { return type == bp::ContainerType::DiscPress; }));
static_assert(bp::enum_count_<2193, bp::ContainerType>() + 1 == bp::enum_count_<2225, bp::ContainerType>());
static_assert(bp::enum_count_<2225, bp::ContainerType>() == bp::enum_values_<2225, bp::ContainerType>().size());
static_assert(bp::enum_cast_<354, bp::MinecraftPacketIds>(124) == bp::MinecraftPacketIds::LecternUpdate);
static_assert(bp::enum_cast_<354, bp::MinecraftPacketIds>(125) == bp::MinecraftPacketIds::VideoStreamConnect);
static_assert(bp::enum_cast_<354, bp::MinecraftPacketIds>(126) == bp::MinecraftPacketIds::MapCreateLockedCopy);
static_assert(bp::enum_cast_<354, bp::MinecraftPacketIds>(127) == bp::MinecraftPacketIds::OnScreenTextureAnimation);
static_assert(bp::enum_cast_<361, bp::MinecraftPacketIds>(124) == bp::MinecraftPacketIds::LevelEventGeneric);
static_assert(bp::enum_cast_<361, bp::MinecraftPacketIds>(125) == bp::MinecraftPacketIds::LecternUpdate);
static_assert(bp::enum_cast_<361, bp::MinecraftPacketIds>(126) == bp::MinecraftPacketIds::VideoStreamConnect);
static_assert(bp::enum_cast_<361, bp::MinecraftPacketIds>(127) == bp::MinecraftPacketIds::AddEntity);
static_assert(bp::enum_cast_<354, bp::DataItemType>(5) == bp::DataItemType::ItemStack);
static_assert(bp::enum_cast_<361, bp::DataItemType>(5) == bp::DataItemType::CompoundTag);
static_assert(bp::enum_integer_<354>(bp::ActorDataIDs::SkinId) == 40);
static_assert(bp::enum_integer_<361>(bp::ActorDataIDs::SkinId) == 103);
static_assert(carrySound<354, 361>(265U) == 276U);
static_assert(carrySound<361, 354>(276U) == 265U);
static_assert(bp::enum_integer_<354>(bp::ActorDataIDs::AirSupplyMax) == 43);
static_assert(bp::enum_integer_<361>(bp::ActorDataIDs::AirSupplyMax) == 42);
static_assert(bp::enum_integer_<354>(bp::ActorDataIDs::TradeExperience) == 103);
static_assert(bp::enum_integer_<361>(bp::ActorDataIDs::TradeExperience) == 102);
static_assert(bp::enum_integer_<354>(bp::ActorFlags::HiddenWhenInvisible) == 87);
static_assert(bp::enum_integer_<354>(bp::LevelSoundEvent::Undefined) == 274);
static_assert(!bp::enum_integer_<354>(bp::LevelSoundEvent::AmbientInRaid));
static_assert(bp::enum_integer_<361>(bp::LevelSoundEvent::AmbientInRaid) == 274);
static_assert(bp::enum_cast_<361, bp::MinecraftPacketIds>(23) == bp::MinecraftPacketIds::Explode);
static_assert(bp::enum_cast_<388, bp::MinecraftPacketIds>(23) == bp::MinecraftPacketIds::TickSync);
static_assert(!bp::enum_integer_<361>(bp::MinecraftPacketIds::TickSync));
static_assert(!bp::enum_integer_<388>(bp::MinecraftPacketIds::Explode));
static_assert(bp::enum_integer_<361>(bp::LevelSoundEvent::Undefined) == 281);
static_assert(!bp::enum_integer_<361>(bp::LevelSoundEvent::Screech));
static_assert(bp::enum_integer_<388>(bp::LevelSoundEvent::Screech) == 281);
static_assert(bp::enum_integer_<361>(bp::PackType::Resources) == 1);
static_assert(bp::enum_integer_<388>(bp::PackType::Resources) == 6);
static_assert(!bp::enum_integer_<361>(bp::PackType::PersonaPiece));
static_assert(!bp::enum_integer_<361>(bp::ActorEvent::FinishedChargingItem));
static_assert(bp::enum_integer_<388>(bp::ActorEvent::FinishedChargingItem) == 74);
static_assert(!bp::enum_integer_<361>(bp::LegacyTelemetryEventPacket::Type::ActorDefinition));
static_assert(bp::enum_integer_<388>(bp::LegacyTelemetryEventPacket::Type::ActorDefinition) == 18);
static_assert(bp::enum_integer_<361>(bp::CurrentCmdVersion::Latest) == 9);
static_assert(bp::enum_integer_<388>(bp::CurrentCmdVersion::Latest) == 10);
static_assert(bp::enum_integer_<361>(bp::ActorFlags::HiddenWhenInvisible) == 87);
static_assert(!bp::enum_integer_<361>(bp::ActorFlags::IsInUi));
static_assert(bp::enum_integer_<388>(bp::ActorFlags::IsInUi) == 88);
static_assert(bp::enum_integer_<361>(bp::ActorDataIDs::AmbientSoundEventName) == 109);
static_assert(!bp::enum_integer_<361>(bp::ActorDataIDs::FallDamageMultiplier));
static_assert(bp::enum_integer_<388>(bp::ActorDataIDs::FallDamageMultiplier) == 110);
static_assert(!bp::enum_integer_<361>(bp::MinecraftEventing::AchievementIds::TimeForStew));
static_assert(bp::enum_integer_<388>(bp::MinecraftEventing::AchievementIds::TimeForStew) == 90);
static_assert(!bp::enum_integer_<361>(bp::ActorType::Fox));
static_assert(bp::enum_integer_<388>(bp::ActorType::Fox) == 4985);
static_assert(!bp::enum_integer_<388>(bp::ActorType::Bee));
static_assert(bp::enum_integer_<389>(bp::ActorType::Bee) == 378);
static_assert(!bp::enum_integer_<388>(bp::LegacyTelemetryEventPacket::Type::HoneyHarvested));
static_assert(bp::enum_integer_<389>(bp::LegacyTelemetryEventPacket::Type::HoneyHarvested) == 22);
static_assert(!bp::enum_integer_<388>(bp::MinecraftEventing::AchievementIds::BeeOurGuest));
static_assert(bp::enum_integer_<389>(bp::MinecraftEventing::AchievementIds::BeeOurGuest) == 91);
static_assert(bp::enum_integer_<388>(bp::LevelSoundEvent::Undefined) == 287);
static_assert(!bp::enum_integer_<388>(bp::LevelSoundEvent::JumpPrevent));
static_assert(bp::enum_integer_<389>(bp::LevelSoundEvent::JumpPrevent) == 287);
static_assert(bp::enum_integer_<389>(bp::LevelSoundEvent::Undefined) == 295);
static_assert(bp::enum_integer_<422>(bp::LevelSoundEvent::Undefined) == 318);
static_assert(!bp::enum_integer_<422>(bp::LevelSoundEvent::AmbientLoopWarpedForest));
static_assert(bp::enum_integer_<428>(bp::LevelSoundEvent::Undefined) == 330);
static_assert(bp::enum_integer_<428>(bp::LevelSoundEvent::SculkSensorPowerOn) == 328);
static_assert(bp::enum_integer_<428>(bp::LevelSoundEvent::SculkSensorPowerOff) == 329);
static_assert(bp::enum_integer_<431>(bp::LevelSoundEvent::BucketFillPowderSnow) == 330);
static_assert(bp::enum_integer_<431>(bp::LevelSoundEvent::Undefined) == 339);
static_assert(bp::enum_integer_<431>(bp::LevelSoundEvent::BigDripleafTiltUp) == 338);
static_assert(!bp::enum_integer_<431>(bp::LevelSoundEvent::CopperWaxOn));
static_assert(bp::enum_integer_<440>(bp::LevelSoundEvent::CopperWaxOn) == 339);
static_assert(bp::enum_integer_<440>(bp::LevelSoundEvent::Undefined) == 360);
static_assert(!bp::enum_integer_<440>(bp::LevelSoundEvent::CakeAddCandle));
static_assert(!bp::enum_integer_<440>(bp::LevelSoundEvent::ExtinguishCandle));
static_assert(!bp::enum_integer_<440>(bp::LevelSoundEvent::AmbientCandle));
static_assert(bp::enum_integer_<448>(bp::LevelSoundEvent::CakeAddCandle) == 360);
static_assert(bp::enum_integer_<448>(bp::LevelSoundEvent::ExtinguishCandle) == 361);
static_assert(bp::enum_integer_<448>(bp::LevelSoundEvent::AmbientCandle) == 362);
static_assert(bp::enum_integer_<448>(bp::LevelSoundEvent::Undefined) == 363);
static_assert(!bp::enum_integer_<448>(bp::LevelSoundEvent::BlockClick));
static_assert(!bp::enum_integer_<448>(bp::LevelSoundEvent::BlockClickFail));
static_assert(!bp::enum_integer_<448>(bp::LevelSoundEvent::SculkCatalystBloom));
static_assert(bp::enum_integer_<465>(bp::LevelSoundEvent::BlockClick) == 363);
static_assert(bp::enum_integer_<465>(bp::LevelSoundEvent::BlockClickFail) == 364);
static_assert(bp::enum_integer_<465>(bp::LevelSoundEvent::Undefined) == 371);
static_assert(!bp::enum_integer_<465>(bp::LevelSoundEvent::SculkCatalystBloom));
static_assert(!bp::enum_integer_<465>(bp::LevelSoundEvent::Agitated));
static_assert(!bp::enum_integer_<465>(bp::LevelSoundEvent::RecordOtherside));
static_assert(bp::enum_integer_<471>(bp::LevelSoundEvent::Undefined) == 371);
static_assert(bp::enum_integer_<471>(bp::LevelSoundEvent::SculkCatalystBloom) == 365);
static_assert(bp::enum_integer_<471>(bp::LevelSoundEvent::Agitated) == 370);
static_assert(!bp::enum_integer_<471>(bp::LevelSoundEvent::RecordOtherside));
static_assert(bp::enum_integer_<475>(bp::LevelSoundEvent::RecordOtherside) == 371);
static_assert(bp::enum_integer_<475>(bp::LevelSoundEvent::Undefined) == 372);
static_assert(!bp::enum_integer_<475>(bp::LevelSoundEvent::Tongue));
static_assert(bp::enum_integer_<486>(bp::LevelSoundEvent::Tongue) == 372);
static_assert(bp::enum_integer_<486>(bp::LevelSoundEvent::Undefined) == 375);
static_assert(!bp::enum_integer_<448>(bp::ActorEvent::ActorGrowUp));
static_assert(bp::enum_integer_<465>(bp::ActorEvent::ActorGrowUp) == 76);
static_assert(bp::enum_integer_<465>(bp::ItemStackRequestActionType::ScreenBeaconPayment) == 8);
static_assert(!bp::enum_integer_<465>(bp::ItemStackRequestActionType::CraftRepairAndDisenchant));
static_assert(!bp::enum_integer_<465>(bp::ItemStackRequestActionType::CraftLoom));
static_assert(bp::enum_cast_<465, bp::ItemStackRequestActionType>(14) ==
              static_cast<bp::ItemStackRequestActionType>(19));
static_assert(bp::enum_cast_<465, bp::ItemStackRequestActionType>(15) ==
              static_cast<bp::ItemStackRequestActionType>(20));
static_assert(bp::enum_integer_<471>(bp::ItemStackRequestActionType::CraftRepairAndDisenchant) == 14);
static_assert(bp::enum_integer_<471>(bp::ItemStackRequestActionType::CraftLoom) == 15);
static_assert(bp::enum_cast_<471, bp::ItemStackRequestActionType>(16) ==
              static_cast<bp::ItemStackRequestActionType>(19));
static_assert(bp::enum_cast_<471, bp::ItemStackRequestActionType>(17) ==
              static_cast<bp::ItemStackRequestActionType>(20));
static_assert(bp::enum_integer_<475>(bp::ItemStackRequestActionType::ScreenBeaconPayment) == 8);
static_assert(bp::enum_integer_<486>(bp::ItemStackRequestActionType::ScreenBeaconPayment) == 10);
static_assert(!bp::enum_integer_<440>(bp::MinecraftPacketIds::SimulationTypePacket));
static_assert(!bp::enum_integer_<440>(bp::MinecraftPacketIds::NpcDialoguePacket));
static_assert(bp::enum_integer_<448>(bp::MinecraftPacketIds::SimulationTypePacket) == 168);
static_assert(bp::enum_integer_<448>(bp::MinecraftPacketIds::NpcDialoguePacket) == 169);
static_assert(!bp::enum_integer_<448>(bp::MinecraftPacketIds::EduUriResourcePacket));
static_assert(!bp::enum_integer_<448>(bp::MinecraftPacketIds::CreatePhotoPacket));
static_assert(!bp::enum_integer_<448>(bp::MinecraftPacketIds::UpdateSubChunkBlocks));
static_assert(bp::enum_integer_<465>(bp::MinecraftPacketIds::EduUriResourcePacket) == 170);
static_assert(bp::enum_integer_<465>(bp::MinecraftPacketIds::CreatePhotoPacket) == 171);
static_assert(bp::enum_integer_<465>(bp::MinecraftPacketIds::UpdateSubChunkBlocks) == 172);
static_assert(!bp::enum_integer_<465>(bp::MinecraftPacketIds::SubChunkPacket));
static_assert(!bp::enum_integer_<465>(bp::MinecraftPacketIds::SubChunkRequestPacket));
static_assert(bp::enum_integer_<471>(bp::MinecraftPacketIds::SubChunkPacket) == 174);
static_assert(bp::enum_integer_<471>(bp::MinecraftPacketIds::SubChunkRequestPacket) == 175);
static_assert(!bp::enum_integer_<448>(bp::LegacyTelemetryEventPacket::Type::CodeBuilderRuntimeAction));
static_assert(bp::enum_integer_<465>(bp::LegacyTelemetryEventPacket::Type::CodeBuilderRuntimeAction) == 26);
static_assert(!bp::enum_integer_<465>(bp::LegacyTelemetryEventPacket::Type::CodeBuilderScoreboard));
static_assert(!bp::enum_integer_<465>(bp::LegacyTelemetryEventPacket::Type::StriderRiddenInLavaInOverworld));
static_assert(!bp::enum_integer_<465>(bp::LegacyTelemetryEventPacket::Type::SneakCloseToSculkSensor));
static_assert(bp::enum_integer_<471>(bp::LegacyTelemetryEventPacket::Type::CodeBuilderScoreboard) == 27);
static_assert(bp::enum_integer_<471>(bp::LegacyTelemetryEventPacket::Type::StriderRiddenInLavaInOverworld) == 28);
static_assert(bp::enum_integer_<471>(bp::LegacyTelemetryEventPacket::Type::SneakCloseToSculkSensor) == 29);
static_assert(!bp::enum_integer_<475>(bp::MinecraftPacketIds::PlayerStartItemCooldown));
static_assert(bp::enum_integer_<486>(bp::MinecraftPacketIds::PlayerStartItemCooldown) == 176);
static_assert(!bp::enum_integer_<568>(bp::MinecraftPacketIds::CameraInstruction));
static_assert(bp::enum_integer_<575>(bp::MinecraftPacketIds::CameraInstruction) == 300);
static_assert(!bp::enum_integer_<575>(bp::MinecraftPacketIds::OpenSign));
static_assert(bp::enum_integer_<582>(bp::MinecraftPacketIds::OpenSign) == 303);
static_assert(!bp::enum_integer_<686>(bp::MinecraftPacketIds::TitleSpecificPacketsEnd));
static_assert(bp::enum_integer_<712>(bp::MinecraftPacketIds::TitleSpecificPacketsEnd) == 299);
static_assert(bp::enum_integer_<503>(bp::LevelSoundEvent::Undefined) == 423);
static_assert(bp::enum_integer_<527>(bp::LevelSoundEvent::Undefined) == 441);
static_assert(bp::enum_integer_<534>(bp::LevelSoundEvent::Undefined) == 442);
static_assert(*bp::enum_integer_<2168>(bp::LevelSoundEvent::Undefined) == 614);
static_assert(*bp::enum_integer_<2225>(bp::LevelSoundEvent::Undefined) == 615);
static_assert(!bp::enum_integer_<2168>(bp::LevelSoundEvent::IceBallBreak));
static_assert(bp::enum_integer_<2169>(bp::LevelSoundEvent::Undefined) == 614);
static_assert(bp::enum_integer_<2170>(bp::LevelSoundEvent::Undefined) == 614);
static_assert(!bp::enum_integer_<475>(bp::ActorType::Firefly));
static_assert(bp::enum_integer_<486>(bp::ActorType::Firefly) == 4999);
static_assert(!bp::enum_integer_<486>(bp::ActorType::Warden));
static_assert(bp::enum_integer_<503>(bp::ActorType::Warden) == 387);
static_assert(!bp::enum_integer_<486>(bp::ActorType::ChestBoatRideable));
static_assert(bp::enum_integer_<503>(bp::ActorType::ChestBoatRideable) == 218);
static_assert(bp::enum_integer_<527>(bp::ActorType::Warden) == 2947);
static_assert(bp::enum_integer_<503>(bp::ActorType::Firefly) == 4999);
static_assert(!bp::enum_integer_<527>(bp::ActorType::Firefly));
static_assert(!bp::enum_integer_<486>(bp::ContainerType::ChestBoat));
static_assert(bp::enum_integer_<503>(bp::ContainerType::ChestBoat) == 34);
static_assert(!bp::enum_integer_<486>(bp::ActorEvent::VibrationDetected));
static_assert(bp::enum_integer_<503>(bp::ActorEvent::VibrationDetected) == 77);
static_assert(bp::enum_integer_<440>(bp::GameType::SurvivalViewer) == 3);
static_assert(bp::enum_integer_<440>(bp::GameType::CreativeViewer) == 4);
static_assert(!bp::enum_integer_<448>(bp::GameType::SurvivalViewer));
static_assert(!bp::enum_integer_<448>(bp::GameType::CreativeViewer));
static_assert(!bp::enum_integer_<486>(bp::GameType::Spectator));
static_assert(bp::enum_integer_<503>(bp::GameType::Spectator) == 6);
static_assert(!bp::enum_integer_<486>(bp::GeneratorType::Void));
static_assert(bp::enum_integer_<503>(bp::GeneratorType::Void) == 5);
static_assert(bp::enum_integer_<486>(bp::GeneratorType::Undefined) == 5);
static_assert(bp::enum_integer_<503>(bp::GeneratorType::Undefined) == 6);
static_assert(*bp::enum_integer_<898>(bp::ActorDamageCause::Dehydration) == 35);
static_assert(!bp::enum_integer_<729>(bp::ActorDamageCause::Dehydration));
static_assert(!bp::enum_integer_<440>(bp::ActorDamageCause::RamAttack));
static_assert(bp::enum_integer_<448>(bp::ActorDamageCause::RamAttack) == 30);
static_assert(!bp::enum_integer_<422>(bp::ActorDamageCause::Freezing));
static_assert(bp::enum_integer_<422>(bp::ActorDamageCause::All) == 31);
static_assert(bp::enum_integer_<428>(bp::ActorFlags::RamAttack) == 96);
static_assert(bp::enum_integer_<422>(bp::ActorDataIDs::Hitbox) == 117);
static_assert(bp::enum_integer_<422>(bp::ActorDataIDs::BuoyancyData) == 119);
static_assert(!bp::enum_integer_<422>(bp::ActorDataIDs::FreezingEffectStrength));
static_assert(!bp::enum_integer_<422>(bp::MinecraftPacketIds::ClientBoundDebugRendererPacket));
static_assert(bp::enum_integer_<390>(bp::CurrentCmdVersion::Latest) == 10);
static_assert(bp::enum_integer_<390>(bp::ActorFlags::Celebrating) == 91);
static_assert(bp::enum_integer_<407>(bp::ActorFlags::Celebrating) == 92);
static_assert(!bp::enum_integer_<390>(bp::ActorType::Piglin));
static_assert(bp::enum_integer_<390>(bp::LevelSoundEvent::Undefined) == 295);
static_assert(!bp::enum_integer_<390>(bp::LevelSoundEvent::AmbientCave));
static_assert(bp::enum_integer_<390>(bp::TextPacketType::TextObject) == 9);
static_assert(!bp::enum_integer_<390>(bp::TextPacketType::TextObjectWhisper));
static_assert(bp::enum_integer_<407>(bp::TextPacketType::TextObjectWhisper) == 9);
static_assert(bp::enum_integer_<407>(bp::TextPacketType::TextObject) == 10);
static_assert(bp::enum_integer_<407>(bp::CurrentCmdVersion::Latest) == 12);
static_assert(!bp::enum_integer_<407>(bp::ActorType::PiglinBrute));
static_assert(bp::enum_integer_<408>(bp::ActorType::PiglinBrute) == 383);
static_assert(!bp::enum_integer_<407>(bp::LevelSoundEvent::EquipNetherite));
static_assert(bp::enum_integer_<407>(bp::LevelSoundEvent::Undefined) == 317);
static_assert(bp::enum_integer_<408>(bp::LevelSoundEvent::Undefined) == 318);
static_assert(bp::enum_integer_<408>(bp::CurrentCmdVersion::Latest) == 12);
static_assert(!bp::enum_integer_<408>(bp::MinecraftPacketIds::MotionPredictionHints));
static_assert(!bp::enum_integer_<419>(bp::ItemStackRequestActionType::CraftRecipeOptional));
static_assert(!bp::enum_integer_<419>(bp::ActorType::Goat));
static_assert(bp::enum_integer_<422>(bp::ActorType::Goat) == 4992);
static_assert(!bp::enum_integer_<431>(bp::ActorType::GlowSquid));
static_assert(bp::enum_integer_<440>(bp::ActorType::GlowSquid) == 9089);
static_assert(bp::enum_integer_<422>(bp::ItemStackRequestActionType::CraftRecipe) == 9);
static_assert(!bp::enum_integer_<422>(bp::ItemStackRequestActionType::ScreenHUDMineBlock));
static_assert(bp::enum_integer_<428>(bp::ItemStackRequestActionType::ScreenHUDMineBlock) == 9);
static_assert(bp::enum_integer_<428>(bp::ActorDamageCause::Freezing) == 27);
static_assert(!bp::enum_integer_<428>(bp::ActorDamageCause::Stalactite));
static_assert(!bp::enum_integer_<428>(bp::ActorDamageCause::Stalagmite));
static_assert(bp::enum_integer_<431>(bp::ActorDamageCause::Stalactite) == 28);
static_assert(bp::enum_integer_<431>(bp::ActorDamageCause::Stalagmite) == 29);
static_assert(bp::enum_integer_<428>(bp::ActorDamageCause::All) == 31);
static_assert(bp::enum_integer_<440>(bp::ActorDamageCause::All) == 31);
static_assert(bp::enum_integer_<448>(bp::ActorDamageCause::All) == 31);
static_assert(bp::enum_integer_<431>(bp::ActorFlags::Count) == 97);
static_assert(!bp::enum_integer_<431>(bp::ActorFlags::PlayingDead));
static_assert(bp::enum_integer_<431>(bp::ActorDataIDs::FreezingEffectStrength) == 120);
static_assert(bp::enum_integer_<431>(bp::ActorDataIDs::BaseRuntimeId) == 123);
static_assert(!bp::enum_integer_<431>(bp::ActorDataIDs::UpdateProperties));
static_assert(bp::enum_integer_<440>(bp::ActorDataIDs::FreezingEffectStrength) == 121);
static_assert(bp::enum_integer_<440>(bp::ActorDataIDs::UpdateProperties) == 120);
static_assert(!bp::enum_integer_<431>(bp::ActorType::Axolotl));
static_assert(bp::enum_integer_<440>(bp::ActorType::Axolotl) == 4994);
static_assert(bp::enum_integer_<440>(bp::ActorFlags::Count) == 98);
static_assert(bp::enum_integer_<448>(bp::ActorFlags::Count) == 100);
static_assert(!bp::enum_integer_<448>(bp::MolangVersion::Initial));
static_assert(bp::enum_values_<448, bp::MolangVersion>().empty());
static_assert(!bp::enum_integer_<448>(bp::PhotoType::Portfolio));
static_assert(bp::enum_values_<448, bp::PhotoType>().empty());
static_assert(bp::enum_integer_<465>(bp::MolangVersion::Latest) == 2);
static_assert(!bp::enum_integer_<465>(bp::MolangVersion::ExpressionErrorMessages));
static_assert(!bp::enum_integer_<465>(bp::MolangVersion::UnexpectedOperatorErrors));
static_assert(bp::enum_integer_<471>(bp::MolangVersion::Latest) == 4);
static_assert(bp::enum_integer_<475>(bp::MolangVersion::Latest) == 4);
static_assert(bp::enum_integer_<486>(bp::MolangVersion::Latest) == 5);
static_assert(bp::enum_integer_<503>(bp::MolangVersion::Latest) == 6);
static_assert(*bp::enum_integer_<729>(bp::MolangVersion::Latest) == 12);
static_assert(bp::enum_cast_<729, bp::MolangVersion>(12) == bp::MolangVersion::Latest);
static_assert(bp::enum_cast_<2193, bp::CurrentCmdVersion>(52) == bp::CurrentCmdVersion::Latest);
static_assert(bp::enum_name(bp::MolangVersion::CarryingBlockQueryAllActors) == "latest");
static_assert(bp::enum_name(bp::EditorLevelMigrationVersion::EditorAchievements) == "current");
static_assert(std::ranges::count(bp::enum_values_<2225, bp::MolangVersion>(), bp::MolangVersion::Latest) == 1);
static_assert(*bp::enum_integer_<2168>(bp::PieceType::Unsupported) == 28);
static_assert(!bp::enum_integer_<2168>(bp::PieceType::CoCo));
static_assert(bp::enum_integer_<422>(bp::CurrentCmdVersion::Latest) == 13);
static_assert(bp::enum_integer_<428>(bp::CurrentCmdVersion::Latest) == 14);
static_assert(bp::enum_integer_<431>(bp::CurrentCmdVersion::Latest) == 15);
static_assert(bp::enum_integer_<440>(bp::CurrentCmdVersion::Latest) == 15);
static_assert(bp::enum_integer_<448>(bp::CurrentCmdVersion::Latest) == 15);
static_assert(!bp::enum_integer_<448>(bp::CurrentCmdVersion::CloneUpdateBlockAndTimeFixes));
static_assert(bp::enum_integer_<465>(bp::CurrentCmdVersion::Latest) == 16);
static_assert(bp::enum_integer_<471>(bp::CurrentCmdVersion::Latest) == 16);
static_assert(bp::enum_integer_<475>(bp::CurrentCmdVersion::Latest) == 17);
static_assert(bp::enum_integer_<486>(bp::CurrentCmdVersion::Latest) == 18);
static_assert(bp::enum_integer_<503>(bp::CurrentCmdVersion::Latest) == 19);
static_assert(bp::enum_integer_<527>(bp::CurrentCmdVersion::Latest) == 20);
static_assert(bp::enum_integer_<534>(bp::CurrentCmdVersion::Latest) == 21);
static_assert(*bp::enum_integer_<2193>(bp::CurrentCmdVersion::Latest) == 52);
static_assert(!bp::enum_cast_<2168, bp::ContainerID>(126));
static_assert(!bp::enum_contains_<2168, bp::ContainerID>(126));
static_assert(*bp::enum_integer_<2225>(static_cast<bp::ContainerType>(100)) == 100);
static_assert(bp::enum_cast_<2225, bp::ContainerType>(100) == static_cast<bp::ContainerType>(100));
static_assert(!bp::enum_integer_<2193>(bp::CursorItemDragState::Start));
static_assert(!bp::enum_cast_<2193, bp::CursorItemDragState>(0));
static_assert(bp::enum_values_<2193, bp::CursorItemDragState>().empty());
static_assert(bp::enum_count_<2193, bp::CursorItemDragState>() == 0);
static_assert(*bp::enum_integer_<2225>(bp::CursorItemDragState::Stop) == 1);
static_assert(numbered<2170, bp::ContainerType>);
static_assert(!numbered<below, bp::ContainerType>);
static_assert(!numbered<above, bp::ContainerType>);

static_assert(!bp::enum_name_<2193>(bp::PieceType::CoCo));
static_assert(bp::enum_name_<2225>(bp::PieceType::CoCo) == "coco");
static_assert(bp::enum_cast_<2225, bp::PieceType>("CoCo") == bp::PieceType::CoCo);
static_assert(!bp::enum_contains_<2193, bp::PieceType>("coco"));
static_assert(std::ranges::count_if(bp::enum_entries_<2225, bp::PieceType>(),
                                    [](const auto &entry) { return !bp::enum_name_<2193>(entry.first); }) == 1);
static_assert(std::ranges::equal(bp::enum_names_<2225, bp::PieceType>(), bp::enum_entries_<2225, bp::PieceType>(), {},
                                 {}, &std::pair<bp::PieceType, std::string_view>::second));
static_assert(bp::enum_name_<2169>(bp::PieceType::Emote) == bp::enum_name_<2168>(bp::PieceType::Emote));
static_assert(!bp::enum_name_<2169>(bp::PieceType::CoCo));
static_assert(bp::enum_contains_<2225, bp::PieceType>(std::underlying_type_t<bp::PieceType>{28}));
static_assert(bp::enum_name_<2193>(bp::CurrentCmdVersion::Latest) == "latest");
static_assert(bp::enum_cast_<2193, bp::CurrentCmdVersion>("latest") == bp::CurrentCmdVersion::Latest);
static_assert(bp::enum_cast_<2225, bp::CurrentCmdVersion>("latest") == bp::CurrentCmdVersion::Latest);
static_assert(bp::enum_name_<2168>(bp::CurrentCmdVersion::Latest) == "latest");
static_assert(bp::enum_name_<2225>(bp::CurrentCmdVersion::Latest) == "latest");
static_assert(bp::enum_cast_<2168, bp::CurrentCmdVersion>("clonepartialbedblockfix") ==
              bp::CurrentCmdVersion::ClonePartialBedBlockFix);
static_assert(bp::enum_name(bp::CurrentCmdVersion::SameActorBlockReplacementRetainsItemsFix) == "latest");
static_assert(bp::enum_cast_<2193, bp::CurrentCmdVersion>("agentsweepingblocktest") == bp::CurrentCmdVersion{34});
static_assert(bp::enum_contains_<2193, bp::CurrentCmdVersion>("AgentSweepingBlockTest"));
static_assert(bp::enum_name_<2193>(bp::CurrentCmdVersion{34}) ==
              "commandselectorhasitemfilternolongercallssameitemfunction");
static_assert(std::ranges::count(bp::enum_entries_<2193, bp::CurrentCmdVersion>(), bp::CurrentCmdVersion{34},
                                 &CmdEntry::first) == 1);
static_assert(std::ranges::count(bp::enum_entries_<2193, bp::CurrentCmdVersion>(), bp::CurrentCmdVersion::Latest,
                                 &CmdEntry::first) == 1);
static_assert(!bp::enum_name_<2193>(*bp::enum_cast_<2225, bp::CurrentCmdVersion>("timecommandpreventnegativetime")));
static_assert(!bp::enum_name_<2193>(bp::CurrentCmdVersion::RedstoneCircuitStateChangeFix));
static_assert(bp::enum_name_<2225>(bp::AudioContentPlaybackType::Music) == "music");
static_assert(!bp::enum_name_<2193>(bp::AudioContentPlaybackType::Music));
static_assert(!bp::enum_cast_<2193, bp::AudioContentPlaybackType>("music"));
static_assert(!bp::enum_contains_<2193, bp::AudioContentPlaybackType>("music"));
static_assert(bp::enum_names_<2193, bp::AudioContentPlaybackType>().empty());
static_assert(bp::enum_entries_<2193, bp::AudioContentPlaybackType>().empty());
static_assert(bp::enum_name_<729>(bp::ArmSizeType::Wide) == "wide");
static_assert(!bp::enum_name_<2168>(bp::ArmSizeType::Wide));
static_assert(!bp::enum_contains_<2168, bp::ArmSizeType>("wide"));
static_assert(bp::enum_entries_<2168, bp::ArmSizeType>().empty());
static_assert(bp::enum_cast<bp::PieceType>("coco") == bp::PieceType::CoCo);
static_assert(bp::enum_name(bp::PieceType::CoCo) == "coco");
static_assert(named<2225, bp::PieceType>);
static_assert(!named<2225, bp::ContainerType>);
static_assert(!named<below, bp::PieceType>);
static_assert(!named<above, bp::PieceType>);
