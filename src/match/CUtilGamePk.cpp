// clang-format off
#include "CUtilGame.hpp"
#include "CConfig.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "CWirelessUtil.hpp"
#include "GameData.hpp"
#include "random.hpp"
// clang-format on

struct SPkDebugInput {
    u8 header[0x66];
    u16 heldKeys;
};

extern u8 gPkDebugEnable;
extern SPkDebugInput gPkDebugInput;

extern const char sMatchPkPuComPer[];
extern const char sMatchPkPuKickerHoseiPer[];
extern const char sMatchPkPuKeeperHoseiPer[];
extern const char sMatchPkOnajiHoseiPer[];
extern const char sMatchPkChigauHoseiPer[];
extern const char sMatchPkPuCounterMax[];

BOOL CUtilGame::selectCpuPkCommand(int teamIdx, int *outCmd, int *outDir)
{
    if (isEventPlaying()) {
        ShootRecord *rec = getCurrentShootRecord();
        if (rec == NULL) {
            return FALSE;
        }
        if (GetUnitTeamIdx(GetUnit(rec->shooterIdx)) == teamIdx) {
            *outCmd = rec->shooterCmd;
            *outDir = rec->shootMode;
        } else {
            *outCmd = rec->keeperCmd;
            *outDir = rec->keeperDir;
        }
        return TRUE;
    }

    if (gGameData.isWirelessMatch != 0 && gWirelessUtil.isHost == 0) {
        return TRUE;
    }
    if (!IsTeamCpuControlled(0) && !IsTeamCpuControlled(1)) {
        return TRUE;
    }

    *outCmd = 0;
    *outDir = 0;
    Unit *ballUnit = GetUnit(gBall.ownerUnitIdx);
    if (ballUnit == NULL) {
        ballUnit = GetUnit(gBall.lastOwnerUnitIdx);
    }
    if (ballUnit == NULL) {
        return FALSE;
    }

    if (GetUnitTeamIdx(ballUnit) == teamIdx) {
        *outCmd = 0x1F6;
    } else {
        *outCmd = 0x1F9;
    }
    *outDir = (int)Random::RandB(3) + 1;

    int puRate = gConfig.getParam(sMatchPkPuComPer);
    int usePu = ((int)Random::RandB(100) + 1 <= puRate) ? 1 : 0;
    if (usePu == 1) {
        if (gUtilGame->getShootTeamFlag(teamIdx) == 0 && gUtilGame->getShootSelectedCmd(teamIdx) > 0) {
            gUtilGame->setShootTeamFlag(teamIdx, usePu);
        }
    } else {
        if (gUtilGame->getShootTeamFlag(teamIdx) == 1) {
            gUtilGame->setShootTeamFlag(teamIdx, usePu);
        }
    }
    return TRUE;
}

#pragma opt_propagation off
int CUtilGame::resolvePkCommands(u16 homeCmd, u16 awayCmd, int homeDir, int awayDir)
{
    if (isEventPlaying()) {
        return 0;
    }

    ShootRecord *rec = getCurrentShootRecord();
    int kickerIdx = gBall.lastOwnerUnitIdx;
    Unit *kicker = GetUnit(kickerIdx);
    int kickerTeam = GetUnitTeamIdx(kickerIdx);
    int keeperTeam = GetOpponentTeamIdx(kicker);
    Unit *keeper = getPkGoalkeeper(keeperTeam);

    if (kickerTeam == 0) {
        rec->shooterCmd = (s16)homeCmd;
        rec->shootMode = (u8)homeDir;
        rec->keeperCmd = (s16)awayCmd;
        rec->keeperDir = (u8)awayDir;
    } else {
        rec->shooterCmd = (s16)awayCmd;
        rec->shootMode = (u8)awayDir;
        rec->keeperCmd = (s16)homeCmd;
        rec->keeperDir = (u8)homeDir;
    }

    FieldPos targetPos;
    int kickDir = rec->shootMode;
    calcPkTargetPos(keeper, &targetPos, GetOpponentPitchSide(kicker), kickDir);
    shootTargetPos[0] = targetPos.x;
    shootTargetPos[1] = targetPos.z;
    ballControlFlag = 1;

    int zero = 0;
    int powerType = 4;
    int ctx = 2;
    int kickerPower = applyShootChainEffect(kicker, gLogicThink.getCommandInfo(rec->shooterCmd), powerType, zero, ctx, keeper, zero);
    int keeperPowerType = 7;
    int keeperPower = applyShootChainEffect(keeper, gLogicThink.getCommandInfo(rec->keeperCmd), keeperPowerType, zero, ctx, kicker, zero);

    int goalRate = (kickerPower * 100) / (kickerPower + keeperPower);
    if (getShootTeamFlag(kickerTeam) == 1) {
        goalRate += gConfig.getParam(sMatchPkPuKickerHoseiPer);
        int puCnt = getShootSelectedCmd(kickerTeam) - 1;
        setShootSelectedCmd(kickerTeam, puCnt);
    }
    if (getShootTeamFlag(keeperTeam) == 1) {
        goalRate -= gConfig.getParam(sMatchPkPuKeeperHoseiPer);
        setShootSelectedCmd(keeperTeam, getShootSelectedCmd(keeperTeam) - 1);
    }

    BOOL sameDir = (homeDir == awayDir) ? TRUE : FALSE;
    if (sameDir == TRUE) {
        goalRate -= gConfig.getParam(sMatchPkOnajiHoseiPer);
    } else {
        goalRate += gConfig.getParam(sMatchPkChigauHoseiPer);
    }

    if ((int)Random::RandA(101) <= goalRate) {
        rec->chainStep = 0;
    } else {
        rec->chainStep = 2;
    }

    if (isPkKeeperGuaranteedSave(keeperTeam) && keeper->isAwaySide()) {
        rec->chainStep = 2;
    }

    if (gPkDebugEnable != 0) {
        u16 held = gPkDebugInput.heldKeys;
        if (held & 0x200) {
            rec->chainStep = 2;
        } else if (held & 0x100) {
            rec->chainStep = 0;
        }
    }

    if (!isEventPlaying()) {
        setCommandPauseFlag(TRUE, TRUE);
    }
    return 0;
}
#pragma opt_propagation reset

void CUtilGame::calcPkTargetPos(Unit *keeper, FieldPos *outPos, int goalSide, int kickDir)
{
    const fx32 *bounds = GetTeamGoalBounds(goalSide);
    BOOL isLeft = (kickDir == 1) ? TRUE : FALSE;
    outPos->z = keeper->fieldPresence->pos.y;
    if (goalSide == 0) {
        isLeft = !isLeft;
    }
    if (kickDir == 2 || kickDir == 0) {
        outPos->x = (bounds[0] + bounds[2]) >> 1;
        return;
    }
    if (isLeft) {
        outPos->x = bounds[0] + FX32_CONST(12.0);
    } else {
        outPos->x = bounds[2] - FX32_CONST(12.0);
    }
}

void CUtilGame::initPkShootout(void)
{
    MI_CpuFill8(&pkState, 0, sizeof(SPkState));
    MI_CpuFill8(&prevPkState, 0, sizeof(SPkState));
    pkState.round = 0;
    pkState.score[0] = 0;
    pkState.score[1] = 0;
    pkState.kickResult[0] = 0;
    pkState.kickResult[1] = 0;
    pkKickerIdx = 0;

    pkKickerCount = (u8)countActiveTeamUnits(0);
    int awayCount = countActiveTeamUnits(1);
    if (pkKickerCount > awayCount) {
        pkKickerCount = (u8)awayCount;
    }

    rebuildThinkUnitTable();
    MI_CpuFill8(pkKickerIds, 0, sizeof(pkKickerIds));
    for (int i = 0; i < 22; i++) {
        Unit *unit = getThinkUnitBySlot(i);
        if (unit != NULL) {
            pkKickerIds[i] = unit->getRawUnitId();
        }
    }

    gLogicThink.sortUnitIdList(&pkKickerIds[0], 11, 30, FALSE);
    gLogicThink.sortUnitIdList(&pkKickerIds[11], 11, 30, FALSE);
    resetPkRoundState(0);
    gUtilGame->setShootTeamFlag(0, 0);
    gUtilGame->setShootTeamFlag(1, 0);
    int puMax = gConfig.getParam(sMatchPkPuCounterMax);
    gUtilGame->setShootSelectedCmd(0, puMax);
    gUtilGame->setShootSelectedCmd(1, puMax);
}

BOOL CUtilGame::prepareNextPkKick(void)
{
    updatePkTurnState();
    if (getMatchResult()) {
        return TRUE;
    }

    if (pkState.kickResult[1] != 0) {
        pkState.round++;
        if (pkState.round == 200) {
            pkState.round = 100;
        }
        pkState.kickResult[0] = 0;
        pkState.kickResult[1] = 0;
        pkKickerIdx++;
        if (pkKickerIdx >= pkKickerCount) {
            pkKickerIdx = 0;
        }
    }

    gBall.pos.x = 0;
    gBall.pos.y = 0;
    gBall.pos.z = 0;
    gBall.targetX = (fx32)0x80000000;
    gBall.targetZ = (fx32)0x80000000;
    gBall.ownerUnitIdx = -1;
    gBall.lastOwnerUnitIdx = -1;
    gBall.setBallState(0);
    gBall.vel.x = 0;
    gBall.vel.y = 0;
    gBall.vel.z = 0;
    gBall.inFlight = 0;
    gBall.passFlag = 0;
    gBall.groundFlag = 0;
    gBall.bounceFlag = 0;
    gBall.shootFlag = 0;
    gBall.spinAngleStep = 0;

    resetPkRoundState(0);
    gUtilGame->setShootTeamFlag(0, 0);
    gUtilGame->setShootTeamFlag(1, 0);
    return TRUE;
}

void CUtilGame::recordPkKickResultFromShoot(ShootRecord *shootRec)
{
    if (shootRec->isFirstShootStep()) {
        recordPkKickResult(1);
    } else {
        recordPkKickResult(2);
    }
}

void CUtilGame::recordPkKickResult(int result)
{
    int teamIdx = 0;
    if (pkState.round == 0) {
        pkState.round = 1;
    }
    if (pkState.kickResult[0] != 0) {
        teamIdx = 1;
    }
    pkState.kickResult[teamIdx] = result;
    setPossessionTeamIdx(GetOpponentTeamIdxByIdx(teamIdx));
    setBallZoneIdx(8);
    if (result == 1) {
        pkState.score[teamIdx]++;
        if (pkState.score[teamIdx] == 200) {
            pkState.score[teamIdx] = 100;
        }
    }
}

BOOL CUtilGame::getCurrentPkState(SPkState *outState)
{
    if (outState == NULL) {
        return FALSE;
    }
    MI_CpuCopy8(&pkState, outState, sizeof(SPkState));
    return TRUE;
}

BOOL CUtilGame::getPkState(SPkState *outState)
{
    if (outState == NULL) {
        return FALSE;
    }
    MI_CpuCopy8(&prevPkState, outState, sizeof(SPkState));
    return TRUE;
}

int CUtilGame::getPkKickerList(int teamIdx, u16 *outUnitIds, int maxCount)
{
    int count = pkKickerCount;
    if (count > maxCount) {
        count = maxCount;
    }
    MI_CpuCopy8(&pkKickerIds[teamIdx * 11], outUnitIds, maxCount * sizeof(u16));
    return count;
}

BOOL CUtilGame::setPkKickerList(int teamIdx, const u16 *unitIds, int count)
{
    if (count > 11) {
        count = 11;
    }
    MI_CpuCopy8(unitIds, &pkKickerIds[teamIdx * 11], count * sizeof(u16));
    return TRUE;
}

void CUtilGame::setShootTeamFlag(int teamIdx, int flag)
{
    shootTeamFlag[teamIdx] = (u8)flag;
}
