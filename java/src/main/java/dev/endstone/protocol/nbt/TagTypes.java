package dev.endstone.protocol.nbt;

import dev.endstone.protocol.ByteBufCodec;
import org.jetbrains.annotations.Nullable;

public final class TagTypes {
  private static final TagType<?>[] TYPES = {
    EndTag.TYPE,
    ByteTag.TYPE,
    ShortTag.TYPE,
    IntTag.TYPE,
    LongTag.TYPE,
    FloatTag.TYPE,
    DoubleTag.TYPE,
    ByteArrayTag.TYPE,
    StringTag.TYPE,
    ListTag.TYPE,
    CompoundTag.TYPE,
    IntArrayTag.TYPE
  };

  private static final TagType<?>[] LITTLE_ENDIAN_TYPES = {
    EndTag.TYPE,
    ByteTag.TYPE,
    ShortTag.TYPE,
    buf -> IntTag.valueOf(ByteBufCodec.readIntLE(buf)),
    buf -> LongTag.valueOf(ByteBufCodec.readLongLE(buf)),
    FloatTag.TYPE,
    DoubleTag.TYPE,
    buf -> ByteArrayTag.decode(buf, NbtEncoding.LITTLE_ENDIAN),
    buf -> StringTag.valueOf(ByteBufCodec.readShortStringLE(buf)),
    buf -> ListTag.decode(buf, NbtEncoding.LITTLE_ENDIAN),
    buf -> CompoundTag.decode(buf, NbtEncoding.LITTLE_ENDIAN),
    buf -> IntArrayTag.decode(buf, NbtEncoding.LITTLE_ENDIAN)
  };

  private TagTypes() {}

  /** Returns the type with this id, or null when there is none. */
  public static @Nullable TagType<?> getType(int id) {
    return getType(id, NbtEncoding.NETWORK);
  }

  static @Nullable TagType<?> getType(int id, NbtEncoding encoding) {
    TagType<?>[] types = encoding == NbtEncoding.NETWORK ? TYPES : LITTLE_ENDIAN_TYPES;
    return id >= 0 && id < types.length ? types[id] : null;
  }
}
