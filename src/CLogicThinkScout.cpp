// clang-format off
#include "CLogicThink.hpp"
#include "filesystem.hpp"
#include "GameData.hpp"
// clang-format on

BOOL CLogicThink::loadScoutIndex()
{
    if (scoutIndex == NULL) {
        filekey_t key;
        void *data = NULL;
        s32 size = FileSystem::ReadFileDeferred(&data, "logic/usearch.dat", &key, 0, -1);
        while (FileSystem::IsFileBusy(key)) {
            OS_Sleep(1);
        }
        if (size <= 0) {
            return FALSE;
        }
        scoutIndex = static_cast<ScoutSearchEntry *>(data);
        scoutCount = size / sizeof(ScoutSearchEntry);
    }

    const st_save_match_result &route = gGameData.saveGameData.matchResultData[0];
    const int shroudWins = route.result_ary[23].battleData >> 5;
    for (int i = 0; i < scoutCount; i++) {
        ScoutSearchEntry &entry = scoutIndex[i];
        if (entry.unitNo == 686 || entry.unitNo == 954) {
            entry.searchTier = shroudWins ? 203 : 201;
        }
    }
    return TRUE;
}
