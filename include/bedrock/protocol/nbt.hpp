#pragma once

#include <cstddef>
#include <cstdint>
#include <expected>
#include <initializer_list>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <string_view>
#include <type_traits>
#include <utility>
#include <variant>
#include <vector>

#include <bedrock/protocol/serializer.hpp>
#include <bedrock/protocol/stream.hpp>

namespace bedrock::protocol {

namespace nbt {

enum class Type : std::uint8_t {
    End = 0,
    Byte = 1,
    Short = 2,
    Int = 3,
    Int64 = 4,
    Float = 5,
    Double = 6,
    ByteArray = 7,
    String = 8,
    List = 9,
    Compound = 10,
    IntArray = 11,
};

template <typename T>
class ValueTag {
public:
    using value_type = T;

    constexpr ValueTag() = default;
    constexpr explicit ValueTag(const T &v) : value_(v) {}
    constexpr explicit ValueTag(T &&v) : value_(std::move(v)) {}

    constexpr operator const T &() const noexcept { return value_; }

    [[nodiscard]] constexpr const T &value() const noexcept { return value_; }

    friend constexpr bool operator==(const ValueTag &a, const ValueTag &b) noexcept { return a.value_ == b.value_; }
    friend constexpr bool operator!=(const ValueTag &a, const ValueTag &b) noexcept { return !(a == b); }
    friend constexpr bool operator==(const ValueTag &a, const T &b) noexcept { return a.value_ == b; }
    friend constexpr bool operator==(const T &a, const ValueTag &b) noexcept { return a == b.value_; }
    friend constexpr bool operator!=(const ValueTag &a, const T &b) noexcept { return !(a == b); }
    friend constexpr bool operator!=(const T &a, const ValueTag &b) noexcept { return !(a == b); }

private:
    T value_{};
};

template <typename T>
class ArrayTag {
public:
    using value_type = T;
    using size_type = std::size_t;
    using storage_type = std::vector<value_type>;
    using iterator = typename storage_type::iterator;
    using const_iterator = typename storage_type::const_iterator;

    ArrayTag() = default;
    explicit ArrayTag(storage_type v) : v_(std::move(v)) {}
    template <typename It>
    ArrayTag(It first, It last) : v_(first, last)
    {
    }
    ArrayTag(std::initializer_list<value_type> init) : v_(init) {}

    [[nodiscard]] bool empty() const noexcept { return v_.empty(); }
    [[nodiscard]] size_type size() const noexcept { return v_.size(); }
    void reserve(size_type count) { v_.reserve(count); }
    void clear() noexcept { v_.clear(); }

    value_type &at(size_type i) { return v_.at(i); }
    const value_type &at(size_type i) const { return v_.at(i); }
    value_type &operator[](size_type i) { return v_[i]; }
    const value_type &operator[](size_type i) const { return v_[i]; }
    value_type *data() noexcept { return v_.data(); }
    const value_type *data() const noexcept { return v_.data(); }

    void push_back(value_type v) { v_.push_back(v); }
    template <typename It>
    void assign(It first, It last)
    {
        v_.assign(first, last);
    }
    iterator insert(const_iterator pos, value_type v) { return v_.insert(pos, v); }
    iterator erase(const_iterator pos) { return v_.erase(pos); }

    iterator begin() noexcept { return v_.begin(); }
    iterator end() noexcept { return v_.end(); }
    const_iterator begin() const noexcept { return v_.begin(); }
    const_iterator end() const noexcept { return v_.end(); }
    const_iterator cbegin() const noexcept { return v_.cbegin(); }
    const_iterator cend() const noexcept { return v_.cend(); }

    friend bool operator==(const ArrayTag &a, const ArrayTag &b) noexcept { return a.v_ == b.v_; }
    friend bool operator!=(const ArrayTag &a, const ArrayTag &b) noexcept { return !(a == b); }

private:
    storage_type v_;
};

}  // namespace nbt

using ByteTag = nbt::ValueTag<std::uint8_t>;
using ShortTag = nbt::ValueTag<std::int16_t>;
using IntTag = nbt::ValueTag<std::int32_t>;
using Int64Tag = nbt::ValueTag<std::int64_t>;
using FloatTag = nbt::ValueTag<float>;
using DoubleTag = nbt::ValueTag<double>;
using StringTag = nbt::ValueTag<std::string>;
using ByteArrayTag = nbt::ArrayTag<std::uint8_t>;
using IntArrayTag = nbt::ArrayTag<std::int32_t>;

class Tag;

class ListTag {
public:
    using value_type = Tag;
    using size_type = std::size_t;
    using container_type = std::vector<value_type>;
    using iterator = container_type::iterator;
    using const_iterator = container_type::const_iterator;

    ListTag() = default;
    explicit ListTag(nbt::Type element_type);
    template <typename T>
        requires(!std::is_same_v<std::remove_cvref_t<T>, Tag>)
    ListTag(std::initializer_list<T> init);

    [[nodiscard]] bool empty() const noexcept;
    [[nodiscard]] size_type size() const noexcept;
    [[nodiscard]] nbt::Type type() const noexcept;

    value_type &at(size_type i);
    [[nodiscard]] const value_type &at(size_type i) const;
    value_type &operator[](size_type i);
    const value_type &operator[](size_type i) const;

    void clear() noexcept;
    void reserve(size_type count);
    void push_back(const value_type &v);
    void push_back(value_type &&v);
    template <typename... Args>
    value_type &emplace_back(Args &&...args);
    iterator erase(const_iterator pos);
    iterator erase(const_iterator first, const_iterator last);

    iterator begin() noexcept;
    iterator end() noexcept;
    [[nodiscard]] const_iterator begin() const noexcept;
    [[nodiscard]] const_iterator end() const noexcept;
    [[nodiscard]] const_iterator cbegin() const noexcept;
    [[nodiscard]] const_iterator cend() const noexcept;

    friend bool operator==(const ListTag &a, const ListTag &b) noexcept;
    friend bool operator!=(const ListTag &a, const ListTag &b) noexcept;

private:
    nbt::Type type_{nbt::Type::End};
    container_type elements_;
};

class CompoundTag {
public:
    using key_type = std::string;
    using mapped_type = Tag;
    using map_type = std::map<key_type, mapped_type>;
    using value_type = map_type::value_type;
    using size_type = std::size_t;
    using iterator = map_type::iterator;
    using const_iterator = map_type::const_iterator;

    CompoundTag() = default;
    CompoundTag(std::initializer_list<std::pair<const key_type, mapped_type>> init);

    [[nodiscard]] bool empty() const noexcept;
    [[nodiscard]] size_type size() const noexcept;

    mapped_type &at(const key_type &key);
    [[nodiscard]] const mapped_type &at(const key_type &key) const;
    mapped_type &operator[](const key_type &key);
    [[nodiscard]] bool contains(const key_type &key) const noexcept;
    iterator find(const key_type &key) noexcept;
    [[nodiscard]] const_iterator find(const key_type &key) const noexcept;

    void clear() noexcept;
    template <typename P>
    std::pair<iterator, bool> insert(P &&v);
    template <typename... Args>
    std::pair<iterator, bool> emplace(Args &&...args);
    template <typename... Args>
    std::pair<iterator, bool> try_emplace(const key_type &key, Args &&...args);
    template <typename M>
    std::pair<iterator, bool> insert_or_assign(const key_type &key, M &&obj);
    iterator erase(const_iterator pos);
    size_type erase(const key_type &key);
    iterator erase(const_iterator first, const_iterator last);
    void swap(CompoundTag &other) noexcept;
    void merge(const CompoundTag &source);

    iterator begin() noexcept;
    iterator end() noexcept;
    [[nodiscard]] const_iterator begin() const noexcept;
    [[nodiscard]] const_iterator end() const noexcept;
    [[nodiscard]] const_iterator cbegin() const noexcept;
    [[nodiscard]] const_iterator cend() const noexcept;

    friend bool operator==(const CompoundTag &a, const CompoundTag &b) noexcept;
    friend bool operator!=(const CompoundTag &a, const CompoundTag &b) noexcept;

private:
    map_type entries_;
};

class Tag {
public:
    using Storage = std::variant<std::monostate, ByteTag, ShortTag, IntTag, Int64Tag, FloatTag, DoubleTag, ByteArrayTag,
                                 StringTag, ListTag, CompoundTag, IntArrayTag>;

    Tag() noexcept : storage_(std::monostate{}) {}
    Tag(const ByteTag &v) : storage_(v) {}
    Tag(ByteTag &&v) : storage_(std::move(v)) {}
    Tag(const ShortTag &v) : storage_(v) {}
    Tag(ShortTag &&v) : storage_(std::move(v)) {}
    Tag(const IntTag &v) : storage_(v) {}
    Tag(IntTag &&v) : storage_(std::move(v)) {}
    Tag(const Int64Tag &v) : storage_(v) {}
    Tag(Int64Tag &&v) : storage_(std::move(v)) {}
    Tag(const FloatTag &v) : storage_(v) {}
    Tag(FloatTag &&v) : storage_(std::move(v)) {}
    Tag(const DoubleTag &v) : storage_(v) {}
    Tag(DoubleTag &&v) : storage_(std::move(v)) {}
    Tag(const ByteArrayTag &v) : storage_(v) {}
    Tag(ByteArrayTag &&v) : storage_(std::move(v)) {}
    Tag(const StringTag &v) : storage_(v) {}
    Tag(StringTag &&v) : storage_(std::move(v)) {}
    Tag(const ListTag &v) : storage_(v) {}
    Tag(ListTag &&v) : storage_(std::move(v)) {}
    Tag(const CompoundTag &v) : storage_(v) {}
    Tag(CompoundTag &&v) : storage_(std::move(v)) {}
    Tag(const IntArrayTag &v) : storage_(v) {}
    Tag(IntArrayTag &&v) : storage_(std::move(v)) {}

    [[nodiscard]] nbt::Type type() const noexcept { return static_cast<nbt::Type>(storage_.index()); }

    [[nodiscard]] std::size_t size() const noexcept
    {
        return std::visit(
            [](const auto &payload) -> std::size_t {
                using V = std::decay_t<decltype(payload)>;
                if constexpr (std::is_same_v<V, std::monostate>) {
                    return 0;
                }
                else if constexpr (std::is_same_v<V, ListTag> || std::is_same_v<V, CompoundTag> ||
                                   std::is_same_v<V, ByteArrayTag> || std::is_same_v<V, IntArrayTag>) {
                    return payload.size();
                }
                else {
                    return 1;
                }
            },
            storage_);
    }

    [[nodiscard]] bool empty() const noexcept { return size() == 0; }

    Tag &operator[](const std::string &key)
    {
        if (std::holds_alternative<std::monostate>(storage_)) {
            storage_.emplace<CompoundTag>();
        }
        auto *compound = std::get_if<CompoundTag>(&storage_);
        if (compound == nullptr) {
            throw std::runtime_error("Tag::operator[](key) requires a CompoundTag");
        }
        return (*compound)[key];
    }

    Tag &operator[](std::size_t index)
    {
        if (std::holds_alternative<std::monostate>(storage_)) {
            storage_.emplace<ListTag>();
        }
        auto *list = std::get_if<ListTag>(&storage_);
        if (list == nullptr) {
            throw std::runtime_error("Tag::operator[](index) requires a ListTag");
        }
        return (*list)[index];
    }

    Tag &at(const std::string &key)
    {
        auto *compound = std::get_if<CompoundTag>(&storage_);
        if (compound == nullptr) {
            throw std::runtime_error("Tag::at(key) requires a CompoundTag");
        }
        return compound->at(key);
    }

    [[nodiscard]] const Tag &at(const std::string &key) const
    {
        const auto *compound = std::get_if<CompoundTag>(&storage_);
        if (compound == nullptr) {
            throw std::runtime_error("Tag::at(key) requires a CompoundTag");
        }
        return compound->at(key);
    }

    Tag &at(std::size_t index)
    {
        auto *list = std::get_if<ListTag>(&storage_);
        if (list == nullptr) {
            throw std::runtime_error("Tag::at(index) requires a ListTag");
        }
        return list->at(index);
    }

    [[nodiscard]] const Tag &at(std::size_t index) const
    {
        const auto *list = std::get_if<ListTag>(&storage_);
        if (list == nullptr) {
            throw std::runtime_error("Tag::at(index) requires a ListTag");
        }
        return list->at(index);
    }

    [[nodiscard]] bool contains(const std::string &key) const noexcept
    {
        const auto *compound = std::get_if<CompoundTag>(&storage_);
        return compound != nullptr && compound->contains(key);
    }

    template <typename... Args>
    ListTag &emplace_back(Args &&...args)
    {
        if (std::holds_alternative<std::monostate>(storage_)) {
            storage_.emplace<ListTag>();
        }
        auto *list = std::get_if<ListTag>(&storage_);
        if (list == nullptr) {
            throw std::runtime_error("Tag::emplace_back requires a ListTag");
        }
        list->emplace_back(std::forward<Args>(args)...);
        return *list;
    }

    template <typename... Args>
    std::pair<CompoundTag::iterator, bool> emplace(Args &&...args)
    {
        if (std::holds_alternative<std::monostate>(storage_)) {
            storage_.emplace<CompoundTag>();
        }
        auto *compound = std::get_if<CompoundTag>(&storage_);
        if (compound == nullptr) {
            throw std::runtime_error("Tag::emplace requires a CompoundTag");
        }
        return compound->emplace(std::forward<Args>(args)...);
    }

    template <typename T>
    [[nodiscard]] T &get()
    {
        if (auto *p = std::get_if<T>(&storage_)) {
            return *p;
        }
        throw std::runtime_error("Tag::get<T>(): tag holds a different type");
    }

    template <typename T>
    [[nodiscard]] const T &get() const
    {
        if (const auto *p = std::get_if<T>(&storage_)) {
            return *p;
        }
        throw std::runtime_error("Tag::get<T>(): tag holds a different type");
    }

    template <typename T>
    [[nodiscard]] T *get_if() noexcept
    {
        return std::get_if<T>(&storage_);
    }

    template <typename T>
    [[nodiscard]] const T *get_if() const noexcept
    {
        return std::get_if<T>(&storage_);
    }

    template <typename Fn>
    decltype(auto) visit(Fn &&fn) &
    {
        return std::visit(std::forward<Fn>(fn), storage_);
    }

    template <typename Fn>
    decltype(auto) visit(Fn &&fn) const &
    {
        return std::visit(std::forward<Fn>(fn), storage_);
    }

    friend bool operator==(const Tag &a, const Tag &b) noexcept { return a.storage_ == b.storage_; }
    friend bool operator!=(const Tag &a, const Tag &b) noexcept { return !(a == b); }

private:
    Storage storage_;
};

template <typename T>
    requires(!std::is_same_v<std::remove_cvref_t<T>, Tag>)
ListTag::ListTag(std::initializer_list<T> init)
{
    for (const auto &item : init) {
        emplace_back(item);
    }
}

inline ListTag::ListTag(nbt::Type element_type) : type_(element_type)
{
    if (static_cast<std::uint8_t>(element_type) > static_cast<std::uint8_t>(nbt::Type::IntArray)) {
        throw std::invalid_argument("ListTag element type is not a tag type");
    }
}

inline bool ListTag::empty() const noexcept
{
    return elements_.empty();
}

inline ListTag::size_type ListTag::size() const noexcept
{
    return elements_.size();
}

inline nbt::Type ListTag::type() const noexcept
{
    return type_;
}

inline ListTag::value_type &ListTag::at(size_type i)
{
    return elements_.at(i);
}

inline const ListTag::value_type &ListTag::at(size_type i) const
{
    return elements_.at(i);
}

inline ListTag::value_type &ListTag::operator[](size_type i)
{
    return elements_[i];
}

inline const ListTag::value_type &ListTag::operator[](size_type i) const
{
    return elements_[i];
}

inline void ListTag::clear() noexcept
{
    elements_.clear();
    type_ = nbt::Type::End;
}

inline void ListTag::push_back(const value_type &v)
{
    emplace_back(v);
}
inline void ListTag::reserve(size_type count)
{
    elements_.reserve(count);
}

inline void ListTag::push_back(value_type &&v)
{
    emplace_back(std::move(v));
}

template <typename... Args>
ListTag::value_type &ListTag::emplace_back(Args &&...args)
{
    value_type v(std::forward<Args>(args)...);
    const auto t = v.type();
    if (t == nbt::Type::End) {
        throw std::invalid_argument("ListTag cannot hold End tags");
    }
    if (type_ == nbt::Type::End) {
        type_ = t;
    }
    else if (t != type_) {
        throw std::invalid_argument("ListTag elements must all share one type");
    }
    return elements_.emplace_back(std::move(v));
}

inline ListTag::iterator ListTag::erase(const_iterator pos)
{
    return elements_.erase(pos);
}

inline ListTag::iterator ListTag::erase(const_iterator first, const_iterator last)
{
    return elements_.erase(first, last);
}

inline ListTag::iterator ListTag::begin() noexcept
{
    return elements_.begin();
}
inline ListTag::iterator ListTag::end() noexcept
{
    return elements_.end();
}
inline ListTag::const_iterator ListTag::begin() const noexcept
{
    return elements_.begin();
}
inline ListTag::const_iterator ListTag::end() const noexcept
{
    return elements_.end();
}
inline ListTag::const_iterator ListTag::cbegin() const noexcept
{
    return elements_.cbegin();
}
inline ListTag::const_iterator ListTag::cend() const noexcept
{
    return elements_.cend();
}

inline bool operator==(const ListTag &a, const ListTag &b) noexcept
{
    return a.type_ == b.type_ && a.elements_ == b.elements_;
}
inline bool operator!=(const ListTag &a, const ListTag &b) noexcept
{
    return !(a == b);
}

inline CompoundTag::CompoundTag(std::initializer_list<std::pair<const key_type, mapped_type>> init) : entries_(init) {}

inline bool CompoundTag::empty() const noexcept
{
    return entries_.empty();
}

inline CompoundTag::size_type CompoundTag::size() const noexcept
{
    return entries_.size();
}

inline CompoundTag::mapped_type &CompoundTag::at(const key_type &key)
{
    return entries_.at(key);
}

inline const CompoundTag::mapped_type &CompoundTag::at(const key_type &key) const
{
    return entries_.at(key);
}

inline CompoundTag::mapped_type &CompoundTag::operator[](const key_type &key)
{
    return entries_[key];
}

inline bool CompoundTag::contains(const key_type &key) const noexcept
{
    return entries_.contains(key);
}

inline CompoundTag::iterator CompoundTag::find(const key_type &key) noexcept
{
    return entries_.find(key);
}

inline CompoundTag::const_iterator CompoundTag::find(const key_type &key) const noexcept
{
    return entries_.find(key);
}

inline void CompoundTag::clear() noexcept
{
    entries_.clear();
}

template <typename P>
std::pair<CompoundTag::iterator, bool> CompoundTag::insert(P &&v)
{
    return entries_.insert(std::forward<P>(v));
}

template <typename... Args>
std::pair<CompoundTag::iterator, bool> CompoundTag::emplace(Args &&...args)
{
    return entries_.emplace(std::forward<Args>(args)...);
}

template <typename... Args>
std::pair<CompoundTag::iterator, bool> CompoundTag::try_emplace(const key_type &key, Args &&...args)
{
    return entries_.try_emplace(key, std::forward<Args>(args)...);
}

template <typename M>
std::pair<CompoundTag::iterator, bool> CompoundTag::insert_or_assign(const key_type &key, M &&obj)
{
    return entries_.insert_or_assign(key, std::forward<M>(obj));
}

inline CompoundTag::iterator CompoundTag::erase(const_iterator pos)
{
    return entries_.erase(pos);
}

inline CompoundTag::size_type CompoundTag::erase(const key_type &key)
{
    return entries_.erase(key);
}

inline CompoundTag::iterator CompoundTag::erase(const_iterator first, const_iterator last)
{
    return entries_.erase(first, last);
}

inline void CompoundTag::swap(CompoundTag &other) noexcept
{
    entries_.swap(other.entries_);
}

inline void CompoundTag::merge(const CompoundTag &source)
{
    for (const auto &[key, value] : source.entries_) {
        entries_.try_emplace(key, value);
    }
}

inline CompoundTag::iterator CompoundTag::begin() noexcept
{
    return entries_.begin();
}
inline CompoundTag::iterator CompoundTag::end() noexcept
{
    return entries_.end();
}
inline CompoundTag::const_iterator CompoundTag::begin() const noexcept
{
    return entries_.begin();
}
inline CompoundTag::const_iterator CompoundTag::end() const noexcept
{
    return entries_.end();
}
inline CompoundTag::const_iterator CompoundTag::cbegin() const noexcept
{
    return entries_.cbegin();
}
inline CompoundTag::const_iterator CompoundTag::cend() const noexcept
{
    return entries_.cend();
}

inline bool operator==(const CompoundTag &a, const CompoundTag &b) noexcept
{
    return a.entries_ == b.entries_;
}
inline bool operator!=(const CompoundTag &a, const CompoundTag &b) noexcept
{
    return !(a == b);
}

namespace detail {

enum class NbtEncoding {
    Network,
    LittleEndian
};

template <NbtEncoding Encoding, std::integral T>
auto readNbtInteger(BinaryReader &stream) -> std::expected<T, Errc>
{
    if constexpr (Encoding == NbtEncoding::Network) {
        return stream.readVarInt<T>();
    }
    else {
        return stream.read<T>();
    }
}

template <NbtEncoding Encoding, std::integral T>
void writeNbtInteger(BinaryWriter &stream, T value)
{
    if constexpr (Encoding == NbtEncoding::Network) {
        stream.writeVarInt<T>(value);
    }
    else {
        stream.write<T>(value);
    }
}

template <NbtEncoding Encoding>
auto readNbtString(BinaryReader &stream) -> std::expected<std::string, Errc>
{
    if constexpr (Encoding == NbtEncoding::Network) {
        return stream.read<std::string>();
    }
    else {
        auto size = stream.read<std::uint16_t>();
        if (!size) {
            return std::unexpected(size.error());
        }
        if (*size > stream.getUnreadLength()) {
            return std::unexpected(Errc::truncated);
        }
        const auto offset = stream.getReadPointer();
        stream.setReadPointer(offset + *size);
        return std::string(stream.getView().substr(offset, *size));
    }
}

template <NbtEncoding Encoding>
auto writeNbtString(BinaryWriter &stream, std::string_view value) -> std::expected<void, Errc>
{
    if constexpr (Encoding == NbtEncoding::Network) {
        stream.write(value);
    }
    else {
        if (value.size() > std::numeric_limits<std::uint16_t>::max()) {
            return std::unexpected(Errc::out_of_range);
        }
        stream.write<std::uint16_t>(static_cast<std::uint16_t>(value.size()));
        stream.writeRawBytes(value);
    }
    return {};
}

template <NbtEncoding Encoding>
auto readTag(BinaryReader &stream, nbt::Type type, int depth) -> std::expected<Tag, Errc>;
template <NbtEncoding Encoding>
auto readNamedTag(BinaryReader &stream, int depth) -> std::expected<std::pair<std::string, Tag>, Errc>;
template <NbtEncoding Encoding>
auto writeNamedTag(BinaryWriter &stream, std::string_view name, const Tag &tag) -> std::expected<void, Errc>;

template <NbtEncoding Encoding>
auto writeTag(BinaryWriter &stream, const Tag &tag) -> std::expected<void, Errc>
{
    return tag.visit([&](const auto &payload) -> std::expected<void, Errc> {
        using V = std::decay_t<decltype(payload)>;
        if constexpr (std::is_same_v<V, std::monostate>) {
        }
        else if constexpr (std::is_same_v<V, ByteTag>) {
            stream.write<std::uint8_t>(payload.value());
        }
        else if constexpr (std::is_same_v<V, ShortTag>) {
            stream.write<std::int16_t>(payload.value());
        }
        else if constexpr (std::is_same_v<V, IntTag> || std::is_same_v<V, Int64Tag>) {
            writeNbtInteger<Encoding>(stream, payload.value());
        }
        else if constexpr (std::is_same_v<V, FloatTag>) {
            stream.write<float>(payload.value());
        }
        else if constexpr (std::is_same_v<V, DoubleTag>) {
            stream.write<double>(payload.value());
        }
        else if constexpr (std::is_same_v<V, StringTag>) {
            return writeNbtString<Encoding>(stream, payload.value());
        }
        else if constexpr (std::is_same_v<V, ByteArrayTag> || std::is_same_v<V, IntArrayTag>) {
            writeNbtInteger<Encoding>(stream, static_cast<std::int32_t>(payload.size()));
            for (auto element : payload) {
                if constexpr (std::is_same_v<V, ByteArrayTag>) {
                    stream.write<std::uint8_t>(element);
                }
                else {
                    writeNbtInteger<Encoding>(stream, element);
                }
            }
        }
        else if constexpr (std::is_same_v<V, ListTag>) {
            stream.write<std::uint8_t>(static_cast<std::uint8_t>(payload.type()));
            writeNbtInteger<Encoding>(stream, static_cast<std::int32_t>(payload.size()));
            for (const auto &element : payload) {
                if (auto result = writeTag<Encoding>(stream, element); !result) {
                    return result;
                }
            }
        }
        else if constexpr (std::is_same_v<V, CompoundTag>) {
            for (const auto &[name, child] : payload) {
                if (auto result = writeNamedTag<Encoding>(stream, name, child); !result) {
                    return result;
                }
            }
            stream.write<std::uint8_t>(0);
        }
        return {};
    });
}

template <NbtEncoding Encoding>
auto writeNamedTag(BinaryWriter &stream, std::string_view name, const Tag &tag) -> std::expected<void, Errc>
{
    const auto type = tag.type();
    stream.write<std::uint8_t>(static_cast<std::uint8_t>(type));
    if (type == nbt::Type::End) {
        return {};
    }
    if (auto result = writeNbtString<Encoding>(stream, name); !result) {
        return result;
    }
    return writeTag<Encoding>(stream, tag);
}

template <NbtEncoding Encoding>
auto readTag(BinaryReader &stream, nbt::Type type, int depth) -> std::expected<Tag, Errc>
{
    if (depth > detail::max_nesting_depth) {
        return std::unexpected(Errc::out_of_range);
    }
    switch (type) {
    case nbt::Type::End:
        return Tag{};
    case nbt::Type::Byte: {
        auto v = stream.read<std::uint8_t>();
        if (!v) {
            return std::unexpected(v.error());
        }
        return Tag{ByteTag{*v}};
    }
    case nbt::Type::Short: {
        auto v = stream.read<std::int16_t>();
        if (!v) {
            return std::unexpected(v.error());
        }
        return Tag{ShortTag{*v}};
    }
    case nbt::Type::Int: {
        auto v = readNbtInteger<Encoding, std::int32_t>(stream);
        if (!v) {
            return std::unexpected(v.error());
        }
        return Tag{IntTag{*v}};
    }
    case nbt::Type::Int64: {
        auto v = readNbtInteger<Encoding, std::int64_t>(stream);
        if (!v) {
            return std::unexpected(v.error());
        }
        return Tag{Int64Tag{*v}};
    }
    case nbt::Type::Float: {
        auto v = stream.read<float>();
        if (!v) {
            return std::unexpected(v.error());
        }
        return Tag{FloatTag{*v}};
    }
    case nbt::Type::Double: {
        auto v = stream.read<double>();
        if (!v) {
            return std::unexpected(v.error());
        }
        return Tag{DoubleTag{*v}};
    }
    case nbt::Type::String: {
        auto v = readNbtString<Encoding>(stream);
        if (!v) {
            return std::unexpected(v.error());
        }
        return Tag{StringTag{std::move(*v)}};
    }
    case nbt::Type::ByteArray: {
        auto count = readNbtInteger<Encoding, std::int32_t>(stream);
        if (!count) {
            return std::unexpected(count.error());
        }
        if (*count < 0) {
            return std::unexpected(Errc::out_of_range);
        }
        if (static_cast<std::size_t>(*count) > stream.getUnreadLength()) {
            return std::unexpected(Errc::truncated);
        }
        ByteArrayTag out;
        out.reserve(static_cast<std::size_t>(*count));
        for (std::int32_t i = 0; i < *count; ++i) {
            auto element = stream.read<std::uint8_t>();
            if (!element) {
                return std::unexpected(element.error());
            }
            out.push_back(*element);
        }
        return Tag{std::move(out)};
    }
    case nbt::Type::IntArray: {
        auto count = readNbtInteger<Encoding, std::int32_t>(stream);
        if (!count) {
            return std::unexpected(count.error());
        }
        if (*count < 0) {
            return std::unexpected(Errc::out_of_range);
        }
        if (static_cast<std::size_t>(*count) > stream.getUnreadLength()) {
            return std::unexpected(Errc::truncated);
        }
        IntArrayTag out;
        out.reserve(static_cast<std::size_t>(*count));
        for (std::int32_t i = 0; i < *count; ++i) {
            auto element = readNbtInteger<Encoding, std::int32_t>(stream);
            if (!element) {
                return std::unexpected(element.error());
            }
            out.push_back(*element);
        }
        return Tag{std::move(out)};
    }
    case nbt::Type::List: {
        auto element_type = stream.read<std::uint8_t>();
        if (!element_type) {
            return std::unexpected(element_type.error());
        }
        auto count = readNbtInteger<Encoding, std::int32_t>(stream);
        if (!count) {
            return std::unexpected(count.error());
        }
        if (*element_type > static_cast<std::uint8_t>(nbt::Type::IntArray) || (*count > 0 && *element_type == 0)) {
            return std::unexpected(Errc::unknown_value);
        }
        if (*count < 0) {
            return std::unexpected(Errc::out_of_range);
        }
        ListTag out(static_cast<nbt::Type>(*element_type));
        out.reserve(detail::initialCapacity(static_cast<std::size_t>(*count)));
        for (std::int32_t i = 0; i < *count; ++i) {
            auto element = readTag<Encoding>(stream, static_cast<nbt::Type>(*element_type), depth + 1);
            if (!element) {
                return std::unexpected(element.error());
            }
            out.push_back(std::move(*element));
        }
        return Tag{std::move(out)};
    }
    case nbt::Type::Compound: {
        CompoundTag out;
        for (;;) {
            auto entry = readNamedTag<Encoding>(stream, depth + 1);
            if (!entry) {
                return std::unexpected(entry.error());
            }
            if (entry->second.type() == nbt::Type::End) {
                break;
            }
            out.emplace(std::move(entry->first), std::move(entry->second));
        }
        return Tag{std::move(out)};
    }
    }
    return std::unexpected(Errc::unknown_value);
}

template <NbtEncoding Encoding>
auto readNamedTag(BinaryReader &stream, int depth) -> std::expected<std::pair<std::string, Tag>, Errc>
{
    auto type = stream.read<std::uint8_t>();
    if (!type) {
        return std::unexpected(type.error());
    }
    if (*type == 0) {
        return std::pair<std::string, Tag>{};
    }
    if (*type > static_cast<std::uint8_t>(nbt::Type::IntArray)) {
        return std::unexpected(Errc::unknown_value);
    }
    auto name = readNbtString<Encoding>(stream);
    if (!name) {
        return std::unexpected(name.error());
    }
    auto payload = readTag<Encoding>(stream, static_cast<nbt::Type>(*type), depth);
    if (!payload) {
        return std::unexpected(payload.error());
    }
    return std::pair<std::string, Tag>{std::move(*name), std::move(*payload)};
}

template <NbtEncoding Encoding>
auto readCompoundTag(BinaryReader &stream) -> std::expected<CompoundTag, Errc>
{
    auto named = readNamedTag<Encoding>(stream, 0);
    if (!named) {
        return std::unexpected(named.error());
    }
    auto *compound = named->second.template get_if<CompoundTag>();
    if (compound == nullptr) {
        return std::unexpected(Errc::unknown_value);
    }
    return std::move(*compound);
}

}  // namespace detail

namespace nbt {

inline void writeTag(BinaryWriter &stream, const Tag &tag)
{
    (void)detail::writeTag<detail::NbtEncoding::Network>(stream, tag);
}

inline auto readTag(BinaryReader &stream, Type type) -> std::expected<Tag, Errc>
{
    return detail::readTag<detail::NbtEncoding::Network>(stream, type, 0);
}

inline void writeNamedTag(BinaryWriter &stream, std::string_view name, const Tag &tag)
{
    (void)detail::writeNamedTag<detail::NbtEncoding::Network>(stream, name, tag);
}

inline auto readNamedTag(BinaryReader &stream) -> std::expected<std::pair<std::string, Tag>, Errc>
{
    return detail::readNamedTag<detail::NbtEncoding::Network>(stream, 0);
}

}  // namespace nbt

template <int V>
struct Serializer<CompoundTag, V> {
    static auto serialize(BinaryWriter &stream, const CompoundTag &value) -> std::expected<void, Errc>
    {
        nbt::writeNamedTag(stream, std::string_view{}, Tag{value});
        return {};
    }

    static auto deserialize(BinaryReader &stream) -> std::expected<CompoundTag, Errc>
    {
        return detail::readCompoundTag<detail::NbtEncoding::Network>(stream);
    }
};

template <int V>
struct Serializer<ListTag, V> {
    static auto serialize(BinaryWriter &stream, const ListTag &value) -> std::expected<void, Errc>
    {
        return detail::writeNamedTag<detail::NbtEncoding::Network>(stream, {}, Tag{value});
    }

    static auto deserialize(BinaryReader &stream) -> std::expected<ListTag, Errc>
    {
        auto named = nbt::readNamedTag(stream);
        if (!named) {
            return std::unexpected(named.error());
        }
        auto *list = named->second.get_if<ListTag>();
        if (list == nullptr) {
            return std::unexpected(Errc::unknown_value);
        }
        return std::move(*list);
    }
};

class CompoundTagData : public CompoundTag {
public:
    using CompoundTag::CompoundTag;
    CompoundTagData() = default;
    CompoundTagData(CompoundTag tag) : CompoundTag(std::move(tag)) {}
};

template <int V>
struct Serializer<CompoundTagData, V> {
    static auto serialize(BinaryWriter &stream, const CompoundTagData &value) -> std::expected<void, Errc>
    {
        nbt::writeTag(stream, Tag{static_cast<const CompoundTag &>(value)});
        return {};
    }

    static auto deserialize(BinaryReader &stream) -> std::expected<CompoundTagData, Errc>
    {
        auto tag = nbt::readTag(stream, nbt::Type::Compound);
        if (!tag) {
            return std::unexpected(tag.error());
        }
        return CompoundTagData{std::move(tag->get<CompoundTag>())};
    }
};

class LittleEndianCompoundTag : public CompoundTag {
public:
    using CompoundTag::CompoundTag;
    LittleEndianCompoundTag() = default;
    LittleEndianCompoundTag(CompoundTag tag) : CompoundTag(std::move(tag)) {}
};

template <int V>
struct Serializer<LittleEndianCompoundTag, V> {
    static auto serialize(BinaryWriter &stream, const LittleEndianCompoundTag &value) -> std::expected<void, Errc>
    {
        return detail::writeNamedTag<detail::NbtEncoding::LittleEndian>(stream, {}, Tag{value});
    }

    static auto deserialize(BinaryReader &stream) -> std::expected<LittleEndianCompoundTag, Errc>
    {
        auto tag = detail::readCompoundTag<detail::NbtEncoding::LittleEndian>(stream);
        if (!tag) {
            return std::unexpected(tag.error());
        }
        return LittleEndianCompoundTag{std::move(*tag)};
    }
};

}  // namespace bedrock::protocol
