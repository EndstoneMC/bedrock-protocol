<div align="center">

<h3>bedrock-protocol</h3>

<p>
  <b>The Minecraft: Bedrock Edition network protocol for C++, Python, Java and Go</b>
</p>

[![CI](https://github.com/EndstoneMC/bedrock-protocol/actions/workflows/ci.yml/badge.svg)](https://github.com/EndstoneMC/bedrock-protocol/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

</div>

## Languages

- C++, below
- [Python](python/README.md)
- [Java](java/README.md)
- [Go](go/README.md)

## C++

### Install

Unpack a package from the [releases](https://github.com/EndstoneMC/bedrock-protocol/releases) and point `CMAKE_PREFIX_PATH` at its folder:

```cmake
find_package(bedrock-protocol CONFIG REQUIRED)
target_link_libraries(my_target PRIVATE bedrock::protocol)
```

### Encode and decode

```cpp
#include <cassert>

#include <bedrock/protocol.hpp>

namespace bp = bedrock::protocol;

bp::TextPacket packet;
packet.body = bp::TextPacket::MessageOnly{.type = bp::TextPacketType::Chat, .message = "hello"};

std::expected<std::string, bp::EncodeError> data = bp::encode(packet);
assert(data);
std::expected<bp::TextPacket, bp::DecodeError> decoded = bp::decode<bp::TextPacket>(*data);
assert(decoded && *decoded == packet);
```

### Pick a protocol

```cpp
std::optional<bp::ProtocolVersion> version = bp::ProtocolVersion::get(2259);
assert(version && version->getName() == "1.26.70");

std::expected<std::string, bp::EncodeError> pinned = bp::v2259::encode(packet);
assert(pinned);
std::expected<bp::TextPacket, bp::DecodeError> picked = bp::v2259::decode<bp::TextPacket>(*pinned);
assert(picked && *picked == packet);
```

## Supported Protocols

| Protocol | Releases |
| --- | --- |
| 282 | 1.6.0 to 1.6.2 |
| 291 | 1.7.0 to 1.7.1 |
| 313 | 1.8.0 to 1.8.1 |
| 332 | 1.9.0 |
| 340 | 1.10.0 |
| 354 | 1.11.0 to 1.11.4 |
| 361 | 1.12.0 to 1.12.1 |
| 388 | 1.13.0 to 1.13.3 |
| 389 | 1.14.0 to 1.14.41 |
| 390 | 1.14.60 |
| 407 | 1.16.0 to 1.16.10 |
| 408 | 1.16.20 to 1.16.40 |
| 419 | 1.16.100 to 1.16.101 |
| 422 | 1.16.200 to 1.16.201 |
| 428 | 1.16.210 |
| 431 | 1.16.220 to 1.16.221 |
| 440 | 1.17.0 to 1.17.2 |
| 448 | 1.17.10 to 1.17.11 |
| 465 | 1.17.30 to 1.17.34 |
| 471 | 1.17.40 to 1.17.41 |
| 475 | 1.18.0 to 1.18.2 |
| 486 | 1.18.10 to 1.18.12 |
| 503 | 1.18.30 to 1.18.33 |
| 527 | 1.19.0 to 1.19.2 |
| 534 | 1.19.10 to 1.19.11 |
| 544 | 1.19.20 |
| 545 | 1.19.21 to 1.19.22 |
| 554 | 1.19.30 to 1.19.31 |
| 557 | 1.19.40 to 1.19.41 |
| 560 | 1.19.50 to 1.19.52 |
| 567 | 1.19.60 to 1.19.61 |
| 568 | 1.19.63 |
| 575 | 1.19.70 to 1.19.73 |
| 582 | 1.19.80 to 1.19.83 |
| 589 | 1.20.0 to 1.20.1 |
| 594 | 1.20.10 to 1.20.15 |
| 618 | 1.20.30 to 1.20.32 |
| 622 | 1.20.40 to 1.20.41 |
| 630 | 1.20.50 to 1.20.51 |
| 649 | 1.20.60 to 1.20.62 |
| 662 | 1.20.70 to 1.20.73 |
| 671 | 1.20.80 to 1.20.81 |
| 685 | 1.21.0 to 1.21.1 |
| 686 | 1.21.2 to 1.21.3 |
| 712 | 1.21.20 to 1.21.23 |
| 729 | 1.21.30 to 1.21.31 |
| 748 | 1.21.40 to 1.21.44 |
| 766 | 1.21.50 to 1.21.51 |
| 776 | 1.21.60 to 1.21.62 |
| 786 | 1.21.70 to 1.21.73 |
| 800 | 1.21.80 to 1.21.84 |
| 818 | 1.21.90 to 1.21.92 |
| 819 | 1.21.93 to 1.21.95 |
| 827 | 1.21.100 to 1.21.102 |
| 844 | 1.21.111 to 1.21.114 |
| 859 | 1.21.120 to 1.21.123 |
| 860 | 1.21.124 |
| 898 | 1.21.130 to 1.21.132 |
| 924 | 1.26.0 to 1.26.3 |
| 944 | 1.26.10 to 1.26.14 |
| 975 | 1.26.20 to 1.26.23 |
| 1001 | 1.26.30 to 1.26.36 |
| 2168 | 1.26.40 to 1.26.44 |
| 2169 | 1.26.45 |
| 2193 | 1.26.50 to 1.26.52 |
| 2225 | 1.26.60 to 1.26.66 |
| 2259 | 1.26.7x |

Bedrock 1.19.62 reports protocol 567 and adds `overrides_player_appearance` to `SerializedSkin`. The library's 567 snapshot covers the skin layout used by 1.19.60 and 1.19.61.

## Building from Source

With CMake, Ninja, Python 3.12 or newer and a C++23 compiler, from a Visual Studio developer prompt on Windows:

```shell
cmake --preset release
cmake --build --preset release
cmake --install build/Release --prefix stage
uv sync
```

## License

MIT, see [LICENSE](LICENSE).
