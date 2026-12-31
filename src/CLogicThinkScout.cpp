// clang-format off
#include "CLogicThink.hpp"
#include "filesystem.hpp"
#include "GameData.hpp"
#include "CustomTaisen.hpp"
#include "ShroudStory.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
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
    const bool shroudCleared = CustomTaisen::canScoutShroud(route);
    const int progress = *gPlayLoader.getGlobalVariablePtr(5);
    for (int i = 0; i < scoutCount; i++) {
        ScoutSearchEntry &entry = scoutIndex[i];
        if (entry.unitNo == 686 || entry.unitNo == 954) {
            entry.searchTier = shroudCleared ? 203 : 201;
        } else if (entry.unitNo == ShroudStory::Kagereo) {
            entry.searchTier = ShroudStory::kagereoSearchTier(progress);
        }
    }
    return TRUE;
}

BOOL CLogicThink::restoreStoryUnit(const st_unit_save *save, int slot, st_unit_base *base, SUnitStatData *stats)
{
    const int progress = *gPlayLoader.getGlobalVariablePtr(5);
    if (stats && ShroudStory::needsMoveUpdate(*save, progress)) {
        st_unit_save updated;
        ShroudStory::restoreMoves(updated, *save, *stats, progress);
        return restoreSavedUnit(&updated, slot, base, stats);
    }
    return restoreSavedUnit(save, slot, base, stats);
}
