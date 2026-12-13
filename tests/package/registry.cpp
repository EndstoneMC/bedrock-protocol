#include <concepts>

#include <bedrock/protocol/packets_fwd.hpp>
#include <bedrock/protocol/version.hpp>

namespace bp = bedrock::protocol;

namespace {

constexpr int oldest = bp::ProtocolVersion::MINIMUM_VERSION.getProtocol();
constexpr int newest = bp::ProtocolVersion::MAXIMUM_VERSION.getProtocol();

}  // namespace

static_assert(std::same_as<bp::packet_of_t<newest, 11>, bp::StartGamePacket>);
static_assert(std::same_as<bp::packet_of_t<oldest, 11>, bp::v361::StartGamePacket>);
static_assert(std::same_as<bp::packet_of_t<388, 11>, bp::v388::StartGamePacket>);
static_assert(std::same_as<bp::packet_of_t<361, 23>, bp::v361::ExplodePacket>);
static_assert(std::same_as<bp::packet_of_t<388, 23>, bp::v388::TickSyncPacket>);
static_assert(std::same_as<bp::packet_of_t<361, 63>, bp::v361::PlayerListPacket>);
static_assert(std::same_as<bp::packet_of_t<361, 93>, bp::v361::PlayerSkinPacket>);
static_assert(std::same_as<bp::packet_of_t<389, 63>, bp::v388::PlayerListPacket>);
static_assert(std::same_as<bp::packet_of_t<390, 63>, bp::v390::PlayerListPacket>);
static_assert(std::same_as<bp::packet_of_t<389, 93>, bp::v388::PlayerSkinPacket>);
static_assert(std::same_as<bp::packet_of_t<390, 93>, bp::v390::PlayerSkinPacket>);
static_assert(bp::has_packet_v<390, 126>);
static_assert(!bp::has_packet_v<407, 126>);
static_assert(std::same_as<bp::packet_of_t<545, 11>, bp::v544::StartGamePacket>);
static_assert(!bp::has_packet_v<oldest - 1, 11>);
static_assert(!bp::has_packet_v<newest + 1, 11>);
