#pragma once

#include <nitro.h>

#include "cnvdat.h"

class CGameData
{
public:
    /* 0x020630e8 */ void loadPassData(SRecordPass *recordPass);
    /* 0x02063248 */ void getPassData(st_save_pass_short *savePassShort);

    int getMatchPeriod(void) const
    {
        if (matchPhase <= 2) {
            return 1;
        }
        if (matchPhase >= 3 && matchPhase <= 5) {
            return 2;
        }
        if (matchPhase >= 6 && matchPhase <= 8) {
            return 3;
        }
        if (matchPhase >= 9 && matchPhase <= 11) {
            return 4;
        }
        if (matchPhase >= 12 && matchPhase <= 14) {
            return 5;
        }
        return -1;
    }

    BOOL isHalfTimeUp(void) const
    {
        int period = getMatchPeriod();
        return matchTime >= halfTimeLimits[period - 1];
    }

    u32 matchFlags;
    u32 matchTime;
    u32 halfTimeLimits[4];
    u8 unk18;
    u8 unk19;
    u8 isWirelessMatch;
    u8 isMultiPlayer;
    u8 unk1C;
    u8 unk1D;
    u8 unk1E;
    u8 unk1F;
    u32 unk20[4];
    u8 unk30[2];
    u8 unk32[4];
    u16 unk36[2][16];
    u8 unk76;
    u8 unk77;
    u32 matchScoreState;
    u16 unk7C[4];
    u8 unk84;
    u8 unk85;
    u8 unk86;
    u8 wirelessFlagA;
    u8 wirelessFlagB;
    u8 superLinkNumber; // 0: ie2, 1: ie3
    u8 unk8A;
    u8 unk8B;
    u8 matchSubPhase;
    u8 isBonusDrop;
    u8 unk8E;
    u8 matchPhase;
    u8 matchEndRule;
    u8 unk91;
    union {
        struct {
            u16 matchTeamId;
            u16 matchSeed;
        };
        u16 teamMatchIds[2];
    };
    u8 teamControl[2];
    u8 teamScores[2];
    u8 home_team;
    u8 unk9B;
    u8 unk9C;
    u8 unk9D;
    u16 unk9E;
    u16 unkA0;
    u16 fieldId;
    u16 unkA4;
    u8 unkA6;
    u8 unkA7;
    u8 unkA8;
    u8 unkA9;
    u8 unkAA;
    u8 unkAB;
    s8 unkAC;
    u8 unkAD;
    u8 unkAE;
    u8 fromMovieView;
    u32 unkB0;
    u32 unkB4;
    u32 unkB8;
    u32 matchResultFlags;
    st_save_game_data saveGameData;
    st_save_practice savePractice;
    u8 unk11AC;
    u8 unk11AD;
    u8 unk11AE;
    u8 unk11AF;
    SRecordHeader saveHeader;
    st_save_pass *savePassData;
    u8 unk1234;
    u8 unk1235;
    u8 unk1236;
    u8 unk1237;
    u32 unk1238;
    u32 unk123C;
    u32 unk1240;
    u8 unk1244;
    u8 unk1245;
    u8 passTeamIdx;
    u8 unk1247;
    u32 unk1248;
};

extern CGameData gGameData;

typedef struct {
    u16 cells[33];
    u8 unlocked;
    u8 reserved;
    u32 extra[4];
} SPracticeRecord;

extern u8 gCurrentPracticeIdx;
extern SPracticeRecord gPracticeRecords[16];
