#include <concepts>

#include <bedrock/protocol/packets_fwd.hpp>
#include <bedrock/protocol/version.hpp>

namespace bp = bedrock::protocol;

namespace {

constexpr int oldest = bp::ProtocolVersion::MINIMUM_VERSION.getProtocol();
constexpr int newest = bp::ProtocolVersion::MAXIMUM_VERSION.getProtocol();

}  // namespace

static_assert(std::same_as<bp::packet_of_t<newest, 11>, bp::StartGamePacket>);
static_assert(std::same_as<bp::packet_of_t<oldest, 11>, bp::v282::StartGamePacket>);
static_assert(std::same_as<bp::packet_of_t<354, 11>, bp::v354::StartGamePacket>);
static_assert(std::same_as<bp::packet_of_t<361, 11>, bp::v361::StartGamePacket>);
static_assert(std::same_as<bp::packet_of_t<354, 58>, bp::v282::FullChunkDataPacket>);
static_assert(std::same_as<bp::packet_of_t<361, 58>, bp::v361::LevelChunkPacket>);
static_assert(std::same_as<bp::packet_of_t<332, 95>, bp::v282::WSConnectPacket>);
static_assert(std::same_as<bp::packet_of_t<340, 95>, bp::AutomationClientConnectPacket>);
static_assert(std::same_as<bp::packet_of_t<313, 120>, bp::packet_of_t<332, 120>>);
static_assert(!bp::has_packet_v<282, 117>);
static_assert(bp::has_packet_v<291, 117>);
static_assert(!bp::has_packet_v<291, 118>);
static_assert(bp::has_packet_v<313, 118>);
static_assert(!bp::has_packet_v<313, 123>);
static_assert(std::same_as<bp::packet_of_t<332, 123>, bp::v332::LevelSoundEventPacket>);
static_assert(!bp::has_packet_v<332, 124>);
static_assert(!bp::has_packet_v<332, 125>);
static_assert(std::same_as<bp::packet_of_t<340, 124>, bp::v340::LecternUpdatePacketV1>);
static_assert(std::same_as<bp::packet_of_t<340, 125>, bp::v340::VideoStreamConnectPacketV1>);
static_assert(!bp::has_packet_v<340, 126>);
static_assert(!bp::has_packet_v<340, 127>);
static_assert(std::same_as<bp::packet_of_t<354, 124>, bp::v354::LecternUpdatePacketV1>);
static_assert(std::same_as<bp::packet_of_t<354, 125>, bp::v340::VideoStreamConnectPacketV1>);
static_assert(std::same_as<bp::packet_of_t<354, 126>, bp::v354::MapCreateLockedCopyPacketV1>);
static_assert(std::same_as<bp::packet_of_t<354, 127>, bp::v354::OnScreenTextureAnimationPacketV1>);
static_assert(!bp::has_packet_v<354, 128>);
static_assert(bp::has_packet_v<361, 128>);
static_assert(std::same_as<bp::packet_of_t<388, 11>, bp::v388::StartGamePacket>);
static_assert(std::same_as<bp::packet_of_t<361, 23>, bp::v282::ExplodePacket>);
static_assert(std::same_as<bp::packet_of_t<388, 23>, bp::v388::TickSyncPacket>);
static_assert(std::same_as<bp::packet_of_t<361, 63>, bp::v291::PlayerListPacket>);
static_assert(std::same_as<bp::packet_of_t<361, 93>, bp::v282::PlayerSkinPacket>);
static_assert(std::same_as<bp::packet_of_t<389, 63>, bp::v388::PlayerListPacket>);
static_assert(std::same_as<bp::packet_of_t<390, 63>, bp::v390::PlayerListPacket>);
static_assert(std::same_as<bp::packet_of_t<389, 93>, bp::v388::PlayerSkinPacket>);
static_assert(std::same_as<bp::packet_of_t<390, 93>, bp::v390::PlayerSkinPacket>);
static_assert(bp::has_packet_v<390, 126>);
static_assert(!bp::has_packet_v<407, 126>);
static_assert(std::same_as<bp::packet_of_t<545, 11>, bp::v544::StartGamePacket>);
static_assert(!bp::has_packet_v<oldest - 1, 11>);
static_assert(!bp::has_packet_v<newest + 1, 11>);
