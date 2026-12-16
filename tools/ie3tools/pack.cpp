#include "compression.hpp"

#include <algorithm>
#include <atomic>
#include <cctype>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <string>
#include <thread>
#include <vector>

#include <zlib.h>

#include "nlohmann/json.hpp"

namespace fs = std::filesystem;
using Bytes = std::vector<uint8_t>;

static constexpr char kPackNum[] = "PackNum 20080626";
static constexpr size_t kPackHeaderSize = 0x30;
static constexpr uint8_t kPadByte = 0xFF;

struct Entry {
    uint32_t code;
    std::string name;
    fs::path source;
    bool compress;
    Bytes data;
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

static void PadTo(Bytes &data, size_t alignment)
{
    data.resize(Align(data.size(), alignment), kPadByte);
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

static Bytes LoadSource(const fs::path &source, std::vector<fs::path> &dependencies)
{
    if (fs::is_directory(source))
        return BuildPac(source, dependencies);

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

static void CompressEntries(std::vector<Entry> &entries)
{
    std::atomic<size_t> next = 0;
    auto worker = [&]() {
        for (size_t i = next++; i < entries.size(); i = next++) {
            if (entries[i].compress)
                entries[i].data = Compressed(std::move(entries[i].data));
        }
    };

    std::vector<std::thread> threads;
    unsigned count = std::max(1u, std::thread::hardware_concurrency());
    for (unsigned i = 0; i < count; i++)
        threads.emplace_back(worker);
    for (auto &thread : threads)
        thread.join();
}

static std::vector<Entry> LoadEntries(const nlohmann::json &manifest, const fs::path &root, bool hashedNames,
                                      std::vector<fs::path> &dependencies)
{
    bool compressAll = manifest.value("compress", false);
    std::vector<Entry> entries;

    for (const auto &item : manifest.at("entries")) {
        Entry entry;
        entry.source = root / item.at("file").get<std::string>();
        if (hashedNames) {
            entry.name = item.at("name").get<std::string>();
            std::string key = Lowercase(entry.name);
            entry.code = crc32(0, reinterpret_cast<const Bytef *>(key.data()), key.size());
            entry.compress = entry.name.back() == '_';
        } else {
            entry.code = item.at("code").get<uint32_t>();
            entry.compress = compressAll;
        }
        entry.data = LoadSource(entry.source, dependencies);
        entries.push_back(std::move(entry));
    }

    std::sort(entries.begin(), entries.end(), [](const Entry &a, const Entry &b) { return a.code < b.code; });
    for (size_t i = 1; i < entries.size(); i++) {
        if (entries[i].code == entries[i - 1].code)
            Fail("duplicate entry code " + std::to_string(entries[i].code) + ": " + entries[i].source.string());
    }

    CompressEntries(entries);
    return entries;
}

static void BuildCodeOffsetSize(const nlohmann::json &manifest, std::vector<Entry> &entries, Bytes &pkb, Bytes &pkh)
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
    PadTo(pkh, 16);

    memcpy(pkh.data(), kPackNum, 16);
    Put16(pkh, 0x10, pkh.size());
    Put16(pkh, 0x12, 0);
    Put16(pkh, 0x14, 1);
    Put16(pkh, 0x16, entries.size());
    Put32(pkh, 0x18, 16);
    Put32(pkh, 0x1C, Align(largest, 16));
    Put32(pkh, 0x20, manifest.value("name_mask", 0));
    Put16(pkh, 0x24, manifest.value("name_size", 0));
}

static void BuildHashedNames(std::vector<Entry> &entries, Bytes &pkb, Bytes &pkh)
{
    std::vector<Entry *> byName;
    for (auto &entry : entries)
        byName.push_back(&entry);
    std::sort(byName.begin(), byName.end(),
              [](const Entry *a, const Entry *b) { return Lowercase(a->name) < Lowercase(b->name); });

    std::vector<size_t> offsets(entries.size());
    for (Entry *entry : byName) {
        offsets[entry - entries.data()] = pkb.size();
        pkb.insert(pkb.end(), entry->data.begin(), entry->data.end());
        PadTo(pkb, 16);
    }

    pkh.assign(entries.size() * 16, 0);
    for (size_t i = 0; i < entries.size(); i++) {
        const Entry &entry = entries[i];
        uint32_t compressionHeader = 0;
        if (entry.compress)
            compressionHeader = entry.data[0] | (entry.data[1] << 8) | (entry.data[2] << 16) | (entry.data[3] << 24);

        Put32(pkh, i * 16, entry.code);
        Put32(pkh, i * 16 + 4, offsets[i]);
        Put32(pkh, i * 16 + 8, entry.data.size());
        Put32(pkh, i * 16 + 12, compressionHeader);
    }
}

static void WriteDepfile(const fs::path &path, const fs::path &target, const std::vector<fs::path> &dependencies)
{
    std::ofstream file(path);
    file << target.string() << ":";
    for (const auto &dependency : dependencies)
        file << " \\\n  " << dependency.string();
    file << "\n";
}

static int PackArchive(const fs::path &manifestPath, const fs::path &pkbPath, const fs::path &pkhPath,
                       const fs::path &depfilePath)
{
    std::ifstream manifestFile(manifestPath);
    if (!manifestFile)
        Fail("cannot read " + manifestPath.string());
    nlohmann::json manifest = nlohmann::json::parse(manifestFile);

    std::string format = manifest.at("format").get<std::string>();
    if (format != "code_offset_size" && format != "hashed_names")
        Fail("unknown archive format " + format);

    bool hashedNames = format == "hashed_names";
    std::vector<fs::path> dependencies;
    std::vector<Entry> entries = LoadEntries(manifest, manifestPath.parent_path(), hashedNames, dependencies);

    Bytes pkb, pkh;
    if (hashedNames)
        BuildHashedNames(entries, pkb, pkh);
    else
        BuildCodeOffsetSize(manifest, entries, pkb, pkh);

    WriteFile(pkbPath, pkb);
    WriteFile(pkhPath, pkh);
    if (!depfilePath.empty())
        WriteDepfile(depfilePath, pkbPath, dependencies);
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
    fprintf(stderr, "       pack file SOURCE OUTPUT [--compress] [--depfile PATH]\n");
    fprintf(stderr, "\nBuild PKB/PKH archives from a pack.json manifest, or one file.\n");
    fprintf(stderr, "A directory source is packed as a pac of its files in name order.\n");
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
