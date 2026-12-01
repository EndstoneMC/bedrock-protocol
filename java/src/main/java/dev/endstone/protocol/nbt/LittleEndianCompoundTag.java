package dev.endstone.protocol.nbt;

import dev.endstone.protocol.ByteBufCodec;
import dev.endstone.protocol.DecodeException;
import io.netty.buffer.ByteBuf;
import java.util.Objects;
import org.jetbrains.annotations.NotNull;

/** A root compound tag in fixed little-endian NBT. */
public record LittleEndianCompoundTag(@NotNull CompoundTag tag) {
  public LittleEndianCompoundTag {
    Objects.requireNonNull(tag, "LittleEndianCompoundTag.tag");
  }

  public static @NotNull LittleEndianCompoundTag getDefaultInstance() {
    return new LittleEndianCompoundTag(new CompoundTag());
  }

  public @NotNull LittleEndianCompoundTag copy() {
    return new LittleEndianCompoundTag(tag.copy());
  }

  public static @NotNull LittleEndianCompoundTag decode(@NotNull ByteBuf buf) {
    if (ByteBufCodec.readUnsignedByte(buf) != Tag.TAG_COMPOUND) {
      throw DecodeException.unknownValue(buf.readerIndex());
    }
    ByteBufCodec.readShortStringLE(buf);
    return new LittleEndianCompoundTag(CompoundTag.decode(buf, NbtEncoding.LITTLE_ENDIAN));
  }

  public void encode(@NotNull ByteBuf buf) {
    buf.writeByte(Tag.TAG_COMPOUND);
    buf.writeShortLE(0);
    tag.encode(buf, NbtEncoding.LITTLE_ENDIAN);
  }
}
