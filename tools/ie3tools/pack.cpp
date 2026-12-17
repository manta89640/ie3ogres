#include "compression.hpp"
#include "image.hpp"

#include <algorithm>
#include <atomic>
#include <cctype>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <map>
#include <string>
#include <thread>
#include <vector>

#include <zlib.h>

#include "nlohmann/json.hpp"

namespace fs = std::filesystem;
using Bytes = std::vector<uint8_t>;

static constexpr char kPackNum[] = "PackNum 20080626";
static constexpr size_t kPackHeaderSize = 0x30;
static constexpr size_t kSfpHeaderSize = 0x20;
static constexpr size_t kSfpDataStart = 0x400;
static constexpr uint8_t kPadByte = 0xFF;

enum class Format {
    CodeOffsetSize,
    CodeSize,
    HashedNames,
    SfpPair,
};

struct Entry {
    uint32_t code = 0;
    std::string name;
    fs::path source;
    bool compress = false;
    Bytes data;
    std::vector<fs::path> dependencies;
};

[[noreturn]] static void Fail(const std::string &message)
{
    fprintf(stderr, "pack: %s\n", message.c_str());
    exit(1);
}

static size_t Align(size_t size, size_t alignment)
{
    return (size + alignment - 1) & ~(alignment - 1);
}

static void PadTo(Bytes &data, size_t alignment, uint8_t value = kPadByte)
{
    data.resize(Align(data.size(), alignment), value);
}

static void Put32(Bytes &data, size_t offset, uint32_t value)
{
    for (int i = 0; i < 4; i++)
        data[offset + i] = static_cast<uint8_t>(value >> (i * 8));
}

static void Put16(Bytes &data, size_t offset, uint16_t value)
{
    data[offset] = static_cast<uint8_t>(value);
    data[offset + 1] = static_cast<uint8_t>(value >> 8);
}

static uint32_t Get32(const Bytes &data, size_t offset)
{
    return data[offset] | (data[offset + 1] << 8) | (data[offset + 2] << 16) | (data[offset + 3] << 24);
}

static Bytes ReadFile(const fs::path &path)
{
    std::ifstream file(path, std::ios::binary);
    if (!file)
        Fail("cannot read " + path.string());
    return Bytes(std::istreambuf_iterator<char>(file), std::istreambuf_iterator<char>());
}

static void WriteFile(const fs::path &path, const Bytes &data)
{
    std::ofstream file(path, std::ios::binary);
    if (!file.write(reinterpret_cast<const char *>(data.data()), data.size()))
        Fail("cannot write " + path.string());
}

static std::string Lowercase(std::string text)
{
    std::transform(text.begin(), text.end(), text.begin(), [](unsigned char c) { return std::tolower(c); });
    return text;
}

static uint32_t NameHash(const std::string &name)
{
    std::string key = Lowercase(name);
    return crc32(0, reinterpret_cast<const Bytef *>(key.data()), key.size());
}

// A pac is a count, (offset, size) pairs and the data size, then each file aligned to 0x20.
static Bytes BuildPac(const fs::path &dir, std::vector<fs::path> &dependencies)
{
    std::vector<fs::path> slots;
    for (const auto &item : fs::directory_iterator(dir)) {
        if (item.is_regular_file() && item.path().filename().string()[0] != '.')
            slots.push_back(item.path());
    }
    std::sort(slots.begin(), slots.end());

    size_t headerSize = Align(8 + 8 * slots.size(), 0x20);
    Bytes pac(headerSize, kPadByte);
    Put32(pac, 0, slots.size());

    for (size_t i = 0; i < slots.size(); i++) {
        Bytes slot = ReadFile(slots[i]);
        dependencies.push_back(slots[i]);
        PadTo(pac, 0x20);
        Put32(pac, 4 + 8 * i, pac.size());
        Put32(pac, 8 + 8 * i, slot.size());
        pac.insert(pac.end(), slot.begin(), slot.end());
    }

    Put32(pac, 4 + 8 * slots.size(), pac.size() - headerSize);
    dependencies.push_back(dir);
    return pac;
}

static Bytes BuildTexturePac(const fs::path &png, std::vector<fs::path> &dependencies)
{
    Bytes pac;
    if (!PngToTexturePac(png.c_str(), pac))
        Fail("cannot convert " + png.string());

    dependencies.push_back(png);
    fs::path config = fs::path(png).replace_extension(".json");
    if (fs::exists(config))
        dependencies.push_back(config);
    return pac;
}

static Bytes LoadSource(const fs::path &source, std::vector<fs::path> &dependencies)
{
    if (fs::is_directory(source))
        return BuildPac(source, dependencies);
    if (source.extension() == ".png")
        return BuildTexturePac(source, dependencies);

    dependencies.push_back(source);
    return ReadFile(source);
}

static Bytes Compressed(Bytes data)
{
    if (data.empty())
        Fail("cannot compress an empty file");

    int size;
    uint8_t *compressed = static_cast<uint8_t *>(CompressLZ(data.data(), data.size(), &size, 2, true, true));
    Bytes result(compressed, compressed + size);
    free(compressed);
    return result;
}

static void LoadAndCompress(std::vector<Entry> &entries)
{
    std::atomic<size_t> next = 0;
    auto worker = [&]() {
        for (size_t i = next++; i < entries.size(); i = next++) {
            Entry &entry = entries[i];
            if (entry.source.empty())
                continue;
            entry.data = LoadSource(entry.source, entry.dependencies);
            if (entry.compress)
                entry.data = Compressed(std::move(entry.data));
        }
    };

    std::vector<std::thread> threads;
    unsigned count = std::max(1u, std::thread::hardware_concurrency());
    for (unsigned i = 0; i < count; i++)
        threads.emplace_back(worker);
    for (auto &thread : threads)
        thread.join();
}

static Format ParseFormat(const std::string &name)
{
    static const std::map<std::string, Format> formats = {
        {"code_offset_size", Format::CodeOffsetSize},
        {"code_size", Format::CodeSize},
        {"hashed_names", Format::HashedNames},
        {"sfp_pair", Format::SfpPair},
    };
    auto it = formats.find(name);
    if (it == formats.end())
        Fail("unknown archive format " + name);
    return it->second;
}

static std::vector<Entry> LoadEntries(const nlohmann::json &manifest, const fs::path &root, Format format)
{
    bool named = format == Format::HashedNames || format == Format::SfpPair;
    std::vector<Entry> entries;

    for (const auto &item : manifest.at("entries")) {
        Entry entry;
        entry.name = item.value("name", "");
        if (item.contains("file"))
            entry.source = root / item.at("file").get<std::string>();
        else if (format != Format::SfpPair)
            Fail("entry without a file in " + root.string());

        if (item.contains("code"))
            entry.code = item.at("code").get<uint32_t>();
        else if (format == Format::HashedNames)
            entry.code = NameHash(entry.name);

        if (item.contains("compress"))
            entry.compress = item.at("compress").get<bool>();
        else if (named)
            entry.compress = !entry.name.empty() && entry.name.back() == '_';
        else
            entry.compress = manifest.value("compress", false);

        entries.push_back(std::move(entry));
    }

    if (format != Format::SfpPair) {
        std::vector<uint32_t> codes;
        for (const auto &entry : entries)
            codes.push_back(entry.code);
        std::sort(codes.begin(), codes.end());
        auto duplicate = std::adjacent_find(codes.begin(), codes.end());
        if (duplicate != codes.end())
            Fail("duplicate entry code " + std::to_string(*duplicate) + " in " + root.string());
    }
    if (format == Format::CodeOffsetSize || format == Format::CodeSize)
        std::sort(entries.begin(), entries.end(), [](const Entry &a, const Entry &b) { return a.code < b.code; });

    LoadAndCompress(entries);
    return entries;
}

static void WritePackHeader(Bytes &pkh, uint16_t type, size_t count, size_t entrySize, const nlohmann::json &manifest)
{
    PadTo(pkh, 16);
    memcpy(pkh.data(), kPackNum, 16);
    Put16(pkh, 0x10, pkh.size());
    Put16(pkh, 0x12, type);
    Put16(pkh, 0x14, manifest.value("unused_header_value", 1));
    Put16(pkh, 0x16, count);
    Put32(pkh, 0x18, 16);
    Put32(pkh, 0x1C, entrySize);
    Put32(pkh, 0x20, manifest.value("name_mask", 0));
    Put16(pkh, 0x24, manifest.value("name_size", 0));
}

static void BuildCodeOffsetSize(const nlohmann::json &manifest, const std::vector<Entry> &entries, Bytes &pkb, Bytes &pkh)
{
    size_t largest = 0;
    pkh.assign(kPackHeaderSize, 0);

    for (const auto &entry : entries) {
        size_t offset = pkh.size();
        pkh.resize(offset + 12);
        Put32(pkh, offset, entry.code);
        Put32(pkh, offset + 4, pkb.size());
        Put32(pkh, offset + 8, entry.data.size());

        pkb.insert(pkb.end(), entry.data.begin(), entry.data.end());
        PadTo(pkb, 16);
        largest = std::max(largest, entry.data.size());
    }
    WritePackHeader(pkh, 0, entries.size(), Align(largest, 16), manifest);
}

static void BuildCodeSize(const nlohmann::json &manifest, const std::vector<Entry> &entries, Bytes &pkb, Bytes &pkh)
{
    size_t entrySize = manifest.at("entry_size").get<size_t>();
    pkh.assign(kPackHeaderSize, 0);

    for (const auto &entry : entries) {
        if (entry.data.size() > entrySize)
            Fail(entry.source.string() + " does not fit entry_size " + std::to_string(entrySize));

        size_t offset = pkh.size();
        pkh.resize(offset + 8);
        Put32(pkh, offset, entry.code);
        Put32(pkh, offset + 4, entry.data.size());

        pkb.insert(pkb.end(), entry.data.begin(), entry.data.end());
        pkb.resize(pkb.size() + entrySize - entry.data.size(), kPadByte);
    }
    WritePackHeader(pkh, 2, entries.size(), entrySize, manifest);
}

static void BuildHashedNames(const std::vector<Entry> &entries, Bytes &pkb, Bytes &pkh)
{
    std::vector<size_t> offsets;
    for (const auto &entry : entries) {
        offsets.push_back(pkb.size());
        pkb.insert(pkb.end(), entry.data.begin(), entry.data.end());
        PadTo(pkb, 16);
    }

    std::vector<size_t> byCode(entries.size());
    for (size_t i = 0; i < byCode.size(); i++)
        byCode[i] = i;
    std::sort(byCode.begin(), byCode.end(), [&](size_t a, size_t b) { return entries[a].code < entries[b].code; });

    pkh.assign(entries.size() * 16, 0);
    for (size_t row = 0; row < byCode.size(); row++) {
        const Entry &entry = entries[byCode[row]];
        Put32(pkh, row * 16, entry.code);
        Put32(pkh, row * 16 + 4, offsets[byCode[row]]);
        Put32(pkh, row * 16 + 8, entry.data.size());
        Put32(pkh, row * 16 + 12, entry.compress ? Get32(entry.data, 0) : 0);
    }
}

static void WriteSfpHeader(Bytes &data)
{
    memcpy(data.data(), "SFP", 4);
    Put32(data, 8, 5);
    Put32(data, 12, 0x20);
    Put32(data, 16, data.size());
}

// SPL: header, (name offset, size, offset / 0x20, 0) records, names; SPD: data from 0x400 in 0x20 steps.
static void BuildSfpPair(const std::vector<Entry> &entries, Bytes &spd, Bytes &spl)
{
    size_t namesStart = kSfpHeaderSize + 16 * entries.size();
    spl.assign(namesStart, 0);
    spd.assign(kSfpDataStart, 0);

    for (size_t i = 0; i < entries.size(); i++) {
        const Entry &entry = entries[i];
        if (entry.source.empty())
            continue;

        size_t record = kSfpHeaderSize + 16 * i;
        Put32(spl, record, spl.size());
        Put32(spl, record + 4, entry.data.size());
        Put32(spl, record + 8, spd.size() / 0x20);
        spl.insert(spl.end(), entry.name.begin(), entry.name.end());
        spl.push_back(0);

        spd.insert(spd.end(), entry.data.begin(), entry.data.end());
        PadTo(spd, 0x20, 0);
    }
    WriteSfpHeader(spd);
    WriteSfpHeader(spl);
}

static void WriteDepfile(const fs::path &path, const fs::path &target, const std::vector<fs::path> &dependencies)
{
    std::ofstream file(path);
    file << target.string() << ":";
    for (const auto &dependency : dependencies)
        file << " \\\n  " << dependency.string();
    file << "\n";
}

static int PackArchive(const fs::path &manifestPath, const fs::path &firstPath, const fs::path &secondPath,
                       const fs::path &depfilePath)
{
    std::ifstream manifestFile(manifestPath);
    if (!manifestFile)
        Fail("cannot read " + manifestPath.string());
    nlohmann::json manifest = nlohmann::json::parse(manifestFile);

    Format format = ParseFormat(manifest.at("format").get<std::string>());
    std::vector<Entry> entries = LoadEntries(manifest, manifestPath.parent_path(), format);

    Bytes first, second;
    switch (format) {
    case Format::CodeOffsetSize:
        BuildCodeOffsetSize(manifest, entries, first, second);
        break;
    case Format::CodeSize:
        BuildCodeSize(manifest, entries, first, second);
        break;
    case Format::HashedNames:
        BuildHashedNames(entries, first, second);
        break;
    case Format::SfpPair:
        BuildSfpPair(entries, first, second);
        break;
    }

    WriteFile(firstPath, first);
    WriteFile(secondPath, second);
    if (!depfilePath.empty()) {
        std::vector<fs::path> dependencies;
        for (const auto &entry : entries)
            dependencies.insert(dependencies.end(), entry.dependencies.begin(), entry.dependencies.end());
        WriteDepfile(depfilePath, firstPath, dependencies);
    }
    return 0;
}

static int PackFile(const fs::path &source, const fs::path &output, bool compress, const fs::path &depfilePath)
{
    std::vector<fs::path> dependencies;
    Bytes data = LoadSource(source, dependencies);
    WriteFile(output, compress ? Compressed(std::move(data)) : data);
    if (!depfilePath.empty())
        WriteDepfile(depfilePath, output, dependencies);
    return 0;
}

static int Usage()
{
    fprintf(stderr, "usage: pack archive MANIFEST PKB PKH [--depfile PATH]\n");
    fprintf(stderr, "       pack archive MANIFEST SPD SPL [--depfile PATH]   (format sfp_pair)\n");
    fprintf(stderr, "       pack file SOURCE OUTPUT [--compress] [--depfile PATH]\n");
    fprintf(stderr, "\nBuild archives from a pack.json manifest, or one file.\n");
    fprintf(stderr, "A directory source is packed as a pac of its files in name order,\n");
    fprintf(stderr, "a .png source as a texture pac (bitmap, palette, cells).\n");
    return 1;
}

int main(int argc, char **argv)
{
    std::vector<std::string> args(argv + 1, argv + argc);
    fs::path depfile;
    bool compress = false;

    std::vector<std::string> positional;
    for (size_t i = 0; i < args.size(); i++) {
        if (args[i] == "--depfile" && i + 1 < args.size())
            depfile = args[++i];
        else if (args[i] == "--compress")
            compress = true;
        else
            positional.push_back(args[i]);
    }

    if (positional.size() == 4 && positional[0] == "archive")
        return PackArchive(positional[1], positional[2], positional[3], depfile);
    if (positional.size() == 3 && positional[0] == "file")
        return PackFile(positional[1], positional[2], compress, depfile);
    return Usage();
}
