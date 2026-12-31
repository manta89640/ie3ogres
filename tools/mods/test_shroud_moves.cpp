#include <cassert>
#include <cstddef>

struct st_unit_save {
    unsigned short unitNo;
    unsigned char lv;
    unsigned short spCmd_[6], spCmdCnt[6], partnerno_[12];
};

struct SUnitLearnCmd {
    int cmdId, level;
};

struct SUnitStatData {
    SUnitLearnCmd learnCmd[4];
};

#include "ShroudStory.hpp"

int main()
{
    using namespace ShroudStory;
    assert(kagereoSearchTier(81180) == 255 && kagereoSearchTier(81190) == 255);
    assert(kagereoSearchTier(81200) == 203 && kagereoSearchTier(110200) == 203);

    const SUnitStatData leo = { { {468, 1}, {477, 19}, {486, 100}, {487, 100} } };
    const SUnitStatData yoroi = { { {482, 1}, {466, 13}, {488, 30}, {473, 100} } };
    st_unit_save oldLeo = { Leo, 99, {56, 468, 477, 65, 486, 492}, {0, 43, 26, 0, 12, 7}, {} };
    oldLeo.partnerno_[8] = Kagereo;
    oldLeo.partnerno_[10] = Yoroi;
    st_unit_save restored;
    memset(&restored, 0xff, sizeof(restored));
    assert(needsMoveUpdate(oldLeo, 81190));
    restoreMoves(restored, oldLeo, leo, 81190);
    assert(memcmp(&restored, &oldLeo, offsetof(st_unit_save, spCmd_)) == 0);
    assert(restored.spCmd_[0] == 468 && restored.spCmd_[1] == 477);
    assert(restored.spCmdCnt[0] == 43 && restored.spCmdCnt[1] == 26);
    assert(restored.spCmd_[2] == 0 && restored.spCmd_[3] == 0 && restored.spCmd_[4] == 486);
    assert(!needsMoveUpdate(restored, 81190));
    restoreMoves(restored, oldLeo, leo, 81200);
    assert(restored.spCmd_[2] == 486 && restored.spCmd_[3] == 487);
    assert(restored.spCmdCnt[2] == 12 && restored.partnerno_[4] == Kagereo);
    assert(!restored.spCmd_[4] && !restored.spCmdCnt[4] && !restored.partnerno_[8]);
    assert(restored.spCmd_[5] == 492 && restored.spCmdCnt[5] == 7 && restored.partnerno_[10] == Yoroi);
    assert(!needsMoveUpdate(restored, 81200));

    st_unit_save oldYoroi = { Yoroi, 45, {482, 466, 54, 488}, {5, 6, 0, 31}, {} };
    assert(needsMoveUpdate(oldYoroi, 81190));
    restoreMoves(restored, oldYoroi, yoroi, 81190);
    assert(restored.spCmd_[2] == 488 && restored.spCmdCnt[2] == 31 && !restored.spCmd_[3]);
    restoreMoves(restored, oldYoroi, yoroi, 90200);
    assert(restored.spCmd_[3] == 473 && !needsMoveUpdate(restored, 90200));
    oldYoroi.lv = 29;
    oldYoroi.spCmd_[3] = 0;
    restoreMoves(restored, oldYoroi, yoroi, 81190);
    assert(!restored.spCmd_[2] && !restored.spCmd_[3]);
    oldYoroi.unitNo = Kagereo;
    assert(!needsMoveUpdate(oldYoroi, 81200));
}
