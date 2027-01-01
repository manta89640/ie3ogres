// clang-format off
#include "DSiCache.hpp"

#include "filesystem.hpp"
// clang-format on

namespace DSiCache
{

struct Entry {
    u32 romOffset;
    u32 size;
    u32 dataOffset;
};

struct Directory {
    u32 magic;
    u32 count;
    u32 dataSize;
    u32 dataCRC;
    u32 entriesCRC;
    Entry entries[128];
};

static const u8 *const sData = reinterpret_cast<const u8 *>(0x02400000);
static const Directory *const sDirectory = reinterpret_cast<const Directory *>(0x02600000);
static FSArchive *sRom;
static u32 sBytesRead;

static BOOL ValidCache()
{
    if (sDirectory->magic != 0x31434749 || !sDirectory->count || sDirectory->count > 128) return FALSE;
    if (!sDirectory->dataSize || sDirectory->dataSize > 0x200000) return FALSE;
    if (FileSystem::CalcCRC32(sDirectory->entries, sDirectory->count * sizeof(Entry)) != sDirectory->entriesCRC) return FALSE;
    return FileSystem::CalcCRC32(sData, sDirectory->dataSize) == sDirectory->dataCRC;
}

void Init()
{
    sRom = NULL;
    sBytesRead = 0;
    const u8 *header = reinterpret_cast<const u8 *>(HW_ROM_HEADER_BUF);
    if (header[0x12] != 2 || !(header[0x1c] & 1)) return;
    const REGType32v *scfgExt = reinterpret_cast<const REGType32v *>(HW_REG_BASE + 0x4008);
    const u32 extendedRam = 1 << 15;
    if (!(*scfgExt & extendedRam)) return;

    // OS_InitArenaEx narrows region 1 to 4 MiB even on a TWL boot.
    OS_SetProtectionRegionEx(1, HW_MAIN_MEM, OS_PR_SIZE_8MB);
    if (ValidCache()) sRom = FS_FindArchive("rom", 3);
    if (!sRom) OS_SetProtectionRegionEx(1, HW_MAIN_MEM, OS_PR_SIZE_4MB);
}

BOOL Read(FSFile *file, void *dest, s32 size)
{
    if (!sRom || FS_GetAttachedArchive(file) != sRom || !dest || size <= 0) return FALSE;

    u32 start = FS_GetFileImageTop(file);
    u32 lo = 0;
    u32 hi = sDirectory->count;
    while (lo < hi) {
        u32 mid = (lo + hi) / 2;
        const Entry &entry = sDirectory->entries[mid];
        if (entry.romOffset < start) {
            lo = mid + 1;
        } else if (entry.romOffset > start) {
            hi = mid;
        } else {
            u32 offset = FS_GetPosition(file);
            if (entry.size != FS_GetLength(file) || offset > entry.size || (u32)size > entry.size - offset) return FALSE;
            if (entry.dataOffset > sDirectory->dataSize || entry.size > sDirectory->dataSize - entry.dataOffset) return FALSE;
            MI_CpuCopy8(sData + entry.dataOffset + offset, dest, size);
            sBytesRead += size;
            return TRUE;
        }
    }
    return FALSE;
}

}
