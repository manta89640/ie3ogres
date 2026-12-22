#pragma once

#include <nitro.h>

#include "cnvdat.h"

struct GoalRecord;

class CGameData
{
public:
    void loadPassData(SRecordPass *recordPass);
    void getPassData(st_save_pass_short *savePassShort);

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

    u32 matchClockFrames;
    u32 matchTime;
    u32 halfTimeLimits[4];
    u8 sessionScriptValue;
    u8 sessionMode;
    u8 isWirelessMatch;
    u8 isMultiPlayer;
    u8 sessionOptions[4];
    u32 wirelessTeamByAid[4];
    u8 teamLeaderAid[2];
    u8 wirelessPlayerSlots[4];
    u16 wirelessTeamRosters[2][16];
    u8 rosterFlags[2];
    u32 matchScoreState;
    u16 scoreDetails[4];
    u8 linkMenuFlags[3];
    u8 wirelessFlagA;
    u8 wirelessFlagB;
    u8 superLinkNumber; // 0: ie2, 1: ie3
    u8 isWirelessBattle;
    u8 linkMatchMode;
    u8 matchSubPhase;
    u8 isBonusDrop;
    u8 matchSetupMode;
    u8 matchPhase;
    u8 matchEndRule;
    u8 matchRuleFlags;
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
    u8 teamSelectionMode;
    u8 menuReturnSelection;
    u8 hasMatchPenalty;
    u16 friendshipPointPenalty;
    u16 moneyPenalty;
    u16 fieldId;
    u16 fieldEventId;
    u8 fieldEventOptions[6];
    s8 recruitChoice;
    u8 recruitmentFlags[2];
    u8 fromMovieView;
    u32 eventCountdown;
    u32 pendingEventId;
    u32 eventParameter;
    GoalRecord *latestGoal;
    st_save_game_data saveGameData;
    st_save_practice savePractice;
    u8 practiceSaveFlags[4];
    SRecordHeader saveHeader;
    st_save_pass *savePassData;
    u8 passTransferFlags[4];
    u32 passTransferState[3];
    u8 passTeamFlags;
    u8 isLocalLinkMatch;
    u8 passTeamIdx;
    u8 passTeamOptions;
    u32 recordPlayTime;
};

extern CGameData gGameData;
