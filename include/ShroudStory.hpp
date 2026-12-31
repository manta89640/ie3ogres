#pragma once

#include <string.h>

namespace ShroudStory {

enum { Yoroi = 485, Leo = 3802, Kagereo = 3948, Airport = 81200 };

inline int kagereoSearchTier(int progress)
{
    return progress >= Airport ? 203 : 255;
}

inline bool needsMoveUpdate(const st_unit_save &unit, int progress)
{
    if (unit.unitNo == Leo) {
        return unit.spCmd_[0] == 56 || (progress >= Airport && unit.spCmd_[3] == 0);
    }
    if (unit.unitNo == Yoroi) {
        return unit.spCmd_[2] == 54 || (progress >= Airport && unit.spCmd_[3] == 0);
    }
    return false;
}

inline void restoreMoves(st_unit_save &unit, const st_unit_save &previous, const SUnitStatData &stats, int progress)
{
    // The save checksum includes the padding between fields.
    memcpy(&unit, &previous, sizeof(unit));
    int slot = 0;
    for (int i = 0; i < 4; i++) {
        const SUnitLearnCmd &move = stats.learnCmd[i];
        int source = 0;
        while (source < 6 && previous.spCmd_[source] != move.cmdId) {
            source++;
        }
        const bool unlocked = move.level == 100 ? progress >= Airport : unit.lv >= move.level;
        if (!unlocked && source >= 4) {
            continue;
        }
        unit.spCmd_[slot] = move.cmdId;
        unit.spCmdCnt[slot] = source < 6 ? previous.spCmdCnt[source] : 0;
        for (int partner = 0; partner < 2; partner++) {
            unit.partnerno_[2 * slot + partner] = source < 6 ? previous.partnerno_[2 * source + partner] : 0;
        }
        if (source == 4 || source == 5) {
            unit.spCmd_[source] = 0;
            unit.spCmdCnt[source] = 0;
            unit.partnerno_[2 * source] = unit.partnerno_[2 * source + 1] = 0;
        }
        slot++;
    }
    for (; slot < 4; slot++) {
        unit.spCmd_[slot] = 0;
        unit.spCmdCnt[slot] = 0;
        unit.partnerno_[2 * slot] = unit.partnerno_[2 * slot + 1] = 0;
    }
}

}
