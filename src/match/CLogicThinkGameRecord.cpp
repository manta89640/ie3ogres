// clang-format off
#include "CLogicThink.hpp"
#include "CPlayLoader.hpp"
#include "CAllocator.hpp"
#include "CFileIO.hpp"
// clang-format on

extern const char gMatchRecordsPath[];

BOOL CLogicThink::readGameRecord(int gameIdx, SGameRecord *out)
{
    const char *path = gMatchRecordsPath;
    void *dest = out;
    size_t bytes;
    if (gAllocator.fileIO) {
        bytes = gAllocator.fileIO->readDirect(path, &dest, &gAllocator, gameIdx * sizeof(SGameRecord), sizeof(SGameRecord), FALSE, 1);
    } else {
        bytes = 0;
    }
    if (bytes == 0) {
        return FALSE;
    }
    return TRUE;
}

BOOL CLogicThink::applyGameRecord(int gameIdx)
{
    SGameRecord game;
    if (!this->readGameRecord(gameIdx, &game)) {
        return FALSE;
    }
    MI_CpuCopy8(&game, &this->currentGame, sizeof(game));
    this->setEnemyLevel(game.enemyLevelType, game.enemyLevel);
    this->setNextEnemyTeamNo(game.teamId);
    this->setNextFieldNo(game.fieldId);
    this->setNextRuleIdx(game.ruleId);
    this->setNextItemLevel(game.itemLevel);
    for (int team = 0; team < 2; team++) {
        if (game.kitOverrides[team]) {
            this->matchTeams[team].kitId = game.kitOverrides[team];
        }
    }
    if (game.scriptCode) {
        gPlayLoader.loadScript(1, 2, game.scriptCode, 0);
    }
    return TRUE;
}
