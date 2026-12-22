// clang-format off
#include "CTeamTacticsTable.hpp"
#include "TaisenRoute.hpp"
#include "CLogicThink.hpp"
#include "CUnitMan.hpp"
#include "CUtilGame.hpp"
#include "CWirelessUtil.hpp"
#include "Canvas.hpp"
#include "GameData.hpp"
#include "archive.hpp"
#include "playscreen/CMainPlayScreenPeriodNormal.hpp"
// clang-format on

#ifdef NONMATCHING
struct TaisenScoreRule
{
    s16 matchNo;
    s16 nodeIndex;
    u8 routeId;
    u8 allowShootout;
    s16 sMargin;
    s16 sGoalsAgainst;
    s16 aMargin;
    s16 aGoalsAgainst;
    s16 bMargin;
    s16 bGoalsAgainst;
};

extern u8 gTaisenRouteIndex;
extern st_save_match_result gTaisenRouteProgress[];
extern const char gRouteScoreDataName[];
extern const char gRouteNodeDataName[];

void CMainPlayScreenPeriodNormal::recordTaisenRouteResult()
{
    if (gGameData.matchSubPhase && IsWirelessBattle()) {
        u16 count = gRouteBattleStats.battleCount + 1;
        if (count > 9999)
            count = 9999;
        CLogicThink::SetRouteBattleCount(&gTeamTacticsTable, count);
    }
    if (gUtilGame->isMatchStoppedOrEvent() != 12)
        return;
    if (gGameData.isWirelessMatch && (!gWirelessUtil.isHost || !IsWirelessBattle()))
        return;
    int matchNo = gLogicThink.getRouteMatch();
    if (!matchNo)
        return;

    char scorePath[64], gamePath[64];
    SFileData scoreFile;
    SPkState pk;
    SFileData gameFile;
    int score[2];
    BuildPracticePath(scorePath, gRouteScoreDataName, -1, TRUE);
    BuildPracticePath(gamePath, gRouteNodeDataName, gTaisenRouteIndex, TRUE);
    Archive::ReadNewUncompress(scorePath, &scoreFile);
    TaisenScoreRule *rule = (TaisenScoreRule *)scoreFile.data;
    while (rule->matchNo != matchNo) {
        // The original compares a zero-extended byte with -1.
        if (rule->routeId == -1) {
            Archive::Deallocate(&scoreFile);
            return;
        }
        ++rule;
    }

    score[0] = gGameData.teamScores[0];
    score[1] = gGameData.teamScores[1];
    if (rule->allowShootout) {
        if (IsPlayPeriodPk()) {
            gUtilGame->getPkState(&pk);
            score[0] = pk.score[0];
            score[1] = pk.score[1];
        } else if (gGameData.teamScores[0] == gGameData.teamScores[1] && gUtilGame->isMatchStoppedOrEvent() != 11) {
            Archive::Deallocate(&scoreFile);
            return;
        }
    }

    st_save_match_result *progress = &gTaisenRouteProgress[gTaisenRouteIndex];
    Archive::ReadNewUncompress(gamePath, &gameFile);
    int index = rule->nodeIndex;
    TaisenRouteNode *node = &((TaisenRouteNode *)gameFile.data)[index];
    if (score[0] > score[1]) {
        for (unsigned i = 0; i < 4; ++i) {
            if (node->links[i] == -1)
                continue;
            progress->gameOK[1] |= 1ULL << node->links[i];
            if (node->marker)
                progress->gameOK[0] |= 1ULL << node->links[i];
        }
        u16 &result = progress->result_ary[index].battleData;
        u16 rank = (result & 0x1c) >> 2;
        int margin = score[0] - score[1];
        if (rank <= 3 && margin >= rule->sMargin && score[1] <= rule->sGoalsAgainst) {
            result &= ~0x1c;
            result |= 3 << 2;
        } else if (rank <= 2 && margin >= rule->aMargin && score[1] <= rule->aGoalsAgainst) {
            result &= ~0x1c;
            result |= 2 << 2;
        } else if (rank <= 1 && margin >= rule->bMargin && score[1] <= rule->bGoalsAgainst) {
            result &= ~0x1c;
            result |= 1 << 2;
        }
        u16 wins = (u16)((result & 0xffe0) >> 5) + 1;
        result &= 0x1f;
        if (wins > 99)
            wins = 99;
        result |= wins << 5;
    }
    gLogicThink.setRouteMatch(0);
    Archive::Deallocate(&scoreFile);
    Archive::Deallocate(&gameFile);
}
#endif
