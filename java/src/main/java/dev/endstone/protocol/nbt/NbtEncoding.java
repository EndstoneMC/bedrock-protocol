package dev.endstone.protocol.nbt;

import dev.endstone.protocol.ByteBufCodec;
import io.netty.buffer.ByteBuf;

enum NbtEncoding {
  NETWORK,
  LITTLE_ENDIAN;

  int readInt(ByteBuf buf) {
    return this == NETWORK ? ByteBufCodec.readVarInt(buf) : ByteBufCodec.readIntLE(buf);
  }

  void writeInt(ByteBuf buf, int value) {
    if (this == NETWORK) {
      ByteBufCodec.writeVarInt(buf, value);
    } else {
      buf.writeIntLE(value);
    }
  }

  int readCount(ByteBuf buf) {
    return ByteBufCodec.toCount(buf, readInt(buf));
  }

  String readString(ByteBuf buf) {
    return this == NETWORK ? ByteBufCodec.readString(buf) : ByteBufCodec.readShortStringLE(buf);
  }

  void writeString(ByteBuf buf, String value) {
    if (this == NETWORK) {
      ByteBufCodec.writeString(buf, value);
    } else {
      ByteBufCodec.writeShortStringLE(buf, value);
    }
  }

  void encodePayload(ByteBuf buf, Tag tag) {
    if (this == NETWORK) {
      tag.encode(buf);
      return;
    }
    switch (tag) {
      case IntTag value -> buf.writeIntLE(value.value());
      case LongTag value -> buf.writeLongLE(value.value());
      case StringTag value -> ByteBufCodec.writeShortStringLE(buf, value.value());
      case ByteArrayTag value -> value.encode(buf, this);
      case IntArrayTag value -> value.encode(buf, this);
      case ListTag value -> value.encode(buf, this);
      case CompoundTag value -> value.encode(buf, this);
      default -> tag.encode(buf);
    }
  }
}
