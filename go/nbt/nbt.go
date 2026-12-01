// Package nbt holds the network and fixed little-endian forms of NBT tags.
package nbt

import (
	"maps"
	"math"
	"slices"

	"github.com/EndstoneMC/bedrock-protocol/go/stream"
)

type Type uint8

const (
	TypeEnd Type = iota
	TypeByte
	TypeShort
	TypeInt
	TypeInt64
	TypeFloat
	TypeDouble
	TypeByteArray
	TypeString
	TypeList
	TypeCompound
	TypeIntArray
)

const maxNestingDepth = 512

type encoding uint8

const (
	networkEncoding encoding = iota
	littleEndianEncoding
)

// Tag is one of the tag types this package declares.
type Tag interface {
	Type() Type
	isTag()
}

type (
	ByteTag      uint8
	ShortTag     int16
	IntTag       int32
	Int64Tag     int64
	FloatTag     float32
	DoubleTag    float64
	ByteArrayTag []uint8
	StringTag    string
	// ListTag holds elements of one type; an End ElementType takes the first element's.
	ListTag struct {
		ElementType Type
		Elements    []Tag
	}
	CompoundTag map[string]Tag
	IntArrayTag []int32
	// CompoundTagData is a compound's entries and its End, with no root type or name.
	CompoundTagData map[string]Tag
	// LittleEndianCompoundTag is a named compound encoded with fixed-width numbers and lengths.
	LittleEndianCompoundTag map[string]Tag
)

func (ByteTag) Type() Type      { return TypeByte }
func (ShortTag) Type() Type     { return TypeShort }
func (IntTag) Type() Type       { return TypeInt }
func (Int64Tag) Type() Type     { return TypeInt64 }
func (FloatTag) Type() Type     { return TypeFloat }
func (DoubleTag) Type() Type    { return TypeDouble }
func (ByteArrayTag) Type() Type { return TypeByteArray }
func (StringTag) Type() Type    { return TypeString }
func (ListTag) Type() Type      { return TypeList }
func (CompoundTag) Type() Type  { return TypeCompound }
func (IntArrayTag) Type() Type  { return TypeIntArray }

func (ByteTag) isTag()      {}
func (ShortTag) isTag()     {}
func (IntTag) isTag()       {}
func (Int64Tag) isTag()     {}
func (FloatTag) isTag()     {}
func (DoubleTag) isTag()    {}
func (ByteArrayTag) isTag() {}
func (StringTag) isTag()    {}
func (ListTag) isTag()      {}
func (CompoundTag) isTag()  {}
func (IntArrayTag) isTag()  {}

// ReadListTag reads a network root list, dropping its name.
func ReadListTag(r *stream.Reader) ListTag {
	list, ok := networkEncoding.readNamedTag(r).(ListTag)
	if !ok {
		r.Fail(stream.ErrUnknownValue)
	}
	return list
}

// WriteListTag writes a network root list with an empty name.
func WriteListTag(w *stream.Writer, list ListTag) {
	networkEncoding.writeNamedTag(w, list)
}

// ReadCompoundTag reads a root compound, dropping its name.
func ReadCompoundTag(r *stream.Reader) CompoundTag {
	return networkEncoding.readNamedCompound(r)
}

// ReadLittleEndianCompoundTag reads a fixed little-endian root compound, dropping its name.
func ReadLittleEndianCompoundTag(r *stream.Reader) LittleEndianCompoundTag {
	return LittleEndianCompoundTag(littleEndianEncoding.readNamedCompound(r))
}

func (form encoding) readNamedCompound(r *stream.Reader) CompoundTag {
	compound, isCompound := form.readNamedTag(r).(CompoundTag)
	if !isCompound {
		r.Fail(stream.ErrUnknownValue)
	}
	return compound
}

func (form encoding) readNamedTag(r *stream.Reader) Tag {
	rootType := Type(r.ReadUint8())
	if rootType == TypeEnd || rootType > TypeIntArray {
		r.Fail(stream.ErrUnknownValue)
		return nil
	}
	form.readString(r)
	return form.readPayload(r, rootType, 0)
}

// WriteCompoundTag writes a root compound with an empty name.
func WriteCompoundTag(w *stream.Writer, compound CompoundTag) {
	networkEncoding.writeNamedCompound(w, compound)
}

// WriteLittleEndianCompoundTag writes a fixed little-endian root compound with an empty name.
func WriteLittleEndianCompoundTag(w *stream.Writer, compound LittleEndianCompoundTag) {
	littleEndianEncoding.writeNamedCompound(w, compound)
}

func (form encoding) writeNamedCompound(w *stream.Writer, compound map[string]Tag) {
	form.writeNamedTag(w, CompoundTag(compound))
}

func (form encoding) writeNamedTag(w *stream.Writer, tag Tag) {
	w.WriteUint8(uint8(tag.Type()))
	form.writeString(w, "")
	form.writePayload(w, tag)
}

func ReadCompoundTagData(r *stream.Reader) CompoundTagData {
	return CompoundTagData(networkEncoding.readCompound(r, 0))
}

func WriteCompoundTagData(w *stream.Writer, data CompoundTagData) {
	networkEncoding.writeCompound(w, data)
}

func (form encoding) readInt32(r *stream.Reader) int32 {
	if form == littleEndianEncoding {
		return r.ReadInt32()
	}
	return r.ReadVarint32()
}

func (form encoding) readInt64(r *stream.Reader) int64 {
	if form == littleEndianEncoding {
		return r.ReadInt64()
	}
	return r.ReadVarint64()
}

func (form encoding) readString(r *stream.Reader) string {
	if form == networkEncoding {
		return r.ReadString()
	}
	length := int(r.ReadUint16())
	if length > r.Remaining() {
		r.Fail(stream.ErrTruncated)
		return ""
	}
	data := make([]byte, length)
	for i := range data {
		data[i] = r.ReadUint8()
	}
	return string(data)
}

func (form encoding) readPayload(r *stream.Reader, tagType Type, depth int) Tag {
	if depth > maxNestingDepth {
		r.Fail(stream.ErrOutOfRange)
		return nil
	}
	switch tagType {
	case TypeByte:
		return ByteTag(r.ReadUint8())
	case TypeShort:
		return ShortTag(r.ReadInt16())
	case TypeInt:
		return IntTag(form.readInt32(r))
	case TypeInt64:
		return Int64Tag(form.readInt64(r))
	case TypeFloat:
		return FloatTag(r.ReadFloat())
	case TypeDouble:
		return DoubleTag(r.ReadDouble())
	case TypeString:
		return StringTag(form.readString(r))
	case TypeByteArray:
		count := form.readArrayCount(r, 1)
		out := slices.Grow(ByteArrayTag(nil), count)
		for range count {
			out = append(out, r.ReadUint8())
		}
		return out
	case TypeIntArray:
		width := 1
		if form == littleEndianEncoding {
			width = 4
		}
		count := form.readArrayCount(r, width)
		out := slices.Grow(IntArrayTag(nil), count)
		for range count {
			out = append(out, form.readInt32(r))
		}
		return out
	case TypeList:
		elementType := Type(r.ReadUint8())
		count := form.readInt32(r)
		if elementType > TypeIntArray || count > 0 && elementType == TypeEnd {
			r.Fail(stream.ErrUnknownValue)
			return nil
		}
		if count < 0 {
			r.Fail(stream.ErrOutOfRange)
			return nil
		}
		out := ListTag{ElementType: elementType, Elements: slices.Grow([]Tag(nil), stream.InitialCapacity(int(count)))}
		for range count {
			element := form.readPayload(r, elementType, depth+1)
			if r.Failed() {
				return nil
			}
			out.Elements = append(out.Elements, element)
		}
		return out
	case TypeCompound:
		return form.readCompound(r, depth)
	}
	r.Fail(stream.ErrUnknownValue)
	return nil
}

func (form encoding) readArrayCount(r *stream.Reader, elementWidth int) int {
	count := form.readInt32(r)
	if count < 0 {
		r.Fail(stream.ErrOutOfRange)
		return 0
	}
	if int(count) > r.Remaining()/elementWidth {
		r.Fail(stream.ErrTruncated)
		return 0
	}
	return int(count)
}

func (form encoding) readCompound(r *stream.Reader, depth int) CompoundTag {
	var out CompoundTag
	for {
		entryType := Type(r.ReadUint8())
		if entryType == TypeEnd {
			return out
		}
		if entryType > TypeIntArray {
			r.Fail(stream.ErrUnknownValue)
			return nil
		}
		name := form.readString(r)
		entry := form.readPayload(r, entryType, depth+1)
		if r.Failed() {
			return nil
		}
		if _, seen := out[name]; !seen {
			if out == nil {
				out = make(CompoundTag)
			}
			out[name] = entry
		}
	}
}

func (form encoding) writeInt32(w *stream.Writer, value int32) {
	if form == littleEndianEncoding {
		w.WriteInt32(value)
		return
	}
	w.WriteVarint32(value)
}

func (form encoding) writeInt64(w *stream.Writer, value int64) {
	if form == littleEndianEncoding {
		w.WriteInt64(value)
		return
	}
	w.WriteVarint64(value)
}

func (form encoding) writeString(w *stream.Writer, value string) {
	if form == networkEncoding {
		w.WriteString(value)
		return
	}
	if len(value) > math.MaxUint16 {
		w.Fail(stream.ErrOutOfRange)
		return
	}
	w.WriteUint16(uint16(len(value)))
	for i := range len(value) {
		w.WriteUint8(value[i])
	}
}

func (form encoding) writePayload(w *stream.Writer, tag Tag) {
	switch tag := tag.(type) {
	case ByteTag:
		w.WriteUint8(uint8(tag))
	case ShortTag:
		w.WriteInt16(int16(tag))
	case IntTag:
		form.writeInt32(w, int32(tag))
	case Int64Tag:
		form.writeInt64(w, int64(tag))
	case FloatTag:
		w.WriteFloat(float32(tag))
	case DoubleTag:
		w.WriteDouble(float64(tag))
	case StringTag:
		form.writeString(w, string(tag))
	case ByteArrayTag:
		form.writeCount(w, len(tag))
		for _, element := range tag {
			w.WriteUint8(element)
		}
	case IntArrayTag:
		form.writeCount(w, len(tag))
		for _, element := range tag {
			form.writeInt32(w, element)
		}
	case ListTag:
		elementType := tag.ElementType
		if elementType == TypeEnd && len(tag.Elements) > 0 && tag.Elements[0] != nil {
			elementType = tag.Elements[0].Type()
		}
		if elementType > TypeIntArray {
			w.Fail(stream.ErrUnknownValue)
			return
		}
		w.WriteUint8(uint8(elementType))
		form.writeCount(w, len(tag.Elements))
		for _, element := range tag.Elements {
			if element == nil || element.Type() != elementType {
				w.Fail(stream.ErrUnknownValue)
				return
			}
			form.writePayload(w, element)
		}
	case CompoundTag:
		form.writeCompound(w, tag)
	default:
		w.Fail(stream.ErrUnknownValue)
	}
}

func (form encoding) writeCount(w *stream.Writer, count int) {
	if count > math.MaxInt32 {
		w.Fail(stream.ErrOutOfRange)
		return
	}
	form.writeInt32(w, int32(count))
}

func (form encoding) writeCompound(w *stream.Writer, compound map[string]Tag) {
	for _, name := range slices.Sorted(maps.Keys(compound)) {
		entry := compound[name]
		if entry == nil {
			w.Fail(stream.ErrUnknownValue)
			return
		}
		w.WriteUint8(uint8(entry.Type()))
		form.writeString(w, name)
		form.writePayload(w, entry)
	}
	w.WriteUint8(uint8(TypeEnd))
}
