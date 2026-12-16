// clang-format off
#include "playscreen/CMainPlayScreenJoinField.hpp"
#include "init/arm9_init.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
#include "AudioPlayer.hpp"
#include "C3DFieldSprite.hpp"
#include "C3DGameMapObject.hpp"
#include "CJoinScoutCtrl.hpp"
#include "CLogicThink.hpp"
#include "CSprButtonCtrl.hpp"
#include "CUtilGame.hpp"
#include "SceneParams.hpp"
#include "graphics.hpp"
// clang-format on

struct SScreenPos {
    int x;
    int y;
};

static const SScreenPos sJoinTargetPositions[6] = {
    { 128, 88 },
    { 128, 0 },
    { 188, 80 },
    { 160, 112 },
    { 96, 112 },
    { 68, 80 },
};

void CMainPlayScreenJoinField::init(void)
{
    this->joinUnitSlot = 0;
    this->phase = 0;
    this->joinUnitX = 0;
    this->joinUnitY = 0;

    g3DFieldSprite->initField(0x47F, 1);
    this->setupCamera();
    this->setupUnits();
    g3DFieldSprite->setFieldMode(0);
    g3DFieldSprite->setFieldParam(0x41);

    MI_CpuFill8(&this->transferData, 0, sizeof(this->transferData));
    this->transferData.state = 1;

    gUtilGame->resetJoinField();
    gAudioPlayer.openStream(0, "J21.SAD", 0);
    gAudioPlayer.playStream(0, NULL);
}

void CMainPlayScreenJoinField::update(int param)
{
    (void)param;

    switch (this->phase) {
    case 0:
        break;
    case 1:
        this->updatePhase1();
        break;
    case 2:
        this->updatePhase2();
        break;
    case 3:
        this->updatePhase3();
        break;
    case 4:
        this->updatePhase4();
        break;
    case 5:
        this->updatePhase5();
        break;
    }

    if (this->phase == 0 && g3DFieldSprite->isReady()) {
        this->phase = 1;
    }

    if (this->isFading()) {
        return;
    }

    gUtilGame->setEventCameraMode(FALSE);
    g3DFieldSprite->update(1, 0);
    g3DGameMapObject->update(gDeltaTime);
    gUtilGame->updateFieldState(1, 0);
}

void CMainPlayScreenJoinField::updateLate(void)
{
}

void CMainPlayScreenJoinField::close(void)
{
    g3DFieldSprite->finalize(1);
    gUtilGame->clearFieldState();
}

void CMainPlayScreenJoinField::updateKeys(u16 pressed, u16 held)
{
    (void)held;

    if (this->phase != 3) {
        return;
    }

    if (gSprButtonCtrl->isBusy()) {
        return;
    }

    gSprButtonCtrl->handleKeys(pressed);
}

void CMainPlayScreenJoinField::updateTP(TPData *tp)
{
    (void)tp;
}

void CMainPlayScreenJoinField::updatePhase4(void)
{
}

void CMainPlayScreenJoinField::updatePhase5(void)
{
}

void CMainPlayScreenJoinField::updatePhase1(void)
{
    this->sendJoinUnitInfo();
    this->fadeIn();
    this->phase = 2;
}

void CMainPlayScreenJoinField::updatePhase3(void)
{
    if (gPlayLoader.isLoading()) {
        return;
    }

    this->startExitLoad();
}

void CMainPlayScreenJoinField::setupCamera(void)
{
    fx32 centerX = FX_Div(gFieldBounds.maxX - gFieldBounds.minX, FX32_CONST(2.0));
    fx32 centerY = FX_Div(gFieldBounds.maxY - gFieldBounds.minY, FX32_CONST(2.0));
    gUtilGame->setCameraCenter(centerX / FX32_ONE, centerY / FX32_ONE);
    gUtilGame->setMatchHudActive(TRUE);
}

void CMainPlayScreenJoinField::setupUnits(void)
{
    static const SScreenPos sPartyPositions[4] = {
        { 188, 80 },
        { 160, 112 },
        { 96, 112 },
        { 68, 80 },
    };
    fx32 fieldX;
    fx32 fieldY;

    for (int i = 0; i < 4; i++) {
        Unit *unit = GetUnit(i);
        if (unit == NULL) {
            break;
        }

        ScreenToFieldPos(sPartyPositions[i].x, sPartyPositions[i].y, &fieldX, &fieldY);

        switch (i) {
        case 0:
            unit->fieldPresence->direction = 6;
            break;
        case 1:
            unit->fieldPresence->direction = 6;
            break;
        case 2:
            unit->fieldPresence->direction = 2;
            break;
        case 3:
            unit->fieldPresence->direction = 2;
            break;
        }

        unit->fieldPresence->pos.x = fieldX;
        unit->fieldPresence->pos.y = fieldY;
        unit->fieldPresence->state = 0;
        unit->fieldPresence->stateTimer = 0;
        unit->fieldPresence->stateTime = 0;
        g3DFieldSprite->setUnitAnim(unit, 0, unit->fieldPresence->direction, 0);
    }

    u32 unitNo;
    u32 level;
    gScoutJoinCtrl.getPendingJoinUnit(&unitNo, &level);

    int startX = sJoinTargetPositions[1].x;
    int startY = sJoinTargetPositions[1].y;

    for (int i = 0; i < 4; i++) {
        Unit *unit = gUtilGame->getTeamUnit(1, i);
        if (unit == NULL) {
            return;
        }

        if (unitNo == unit->getUnitId()) {
            this->joinUnitSlot = i;
            fieldX = 0;
            fieldY = 0;
            ScreenToFieldPos(startX, startY, &fieldX, &fieldY);
            this->joinUnitX = startX;
            this->joinUnitY = startY;
            unit->fieldPresence->pos.x = fieldX;
            unit->fieldPresence->pos.y = fieldY;
            unit->fieldPresence->direction = 4;
            unit->fieldPresence->state = 0;
            unit->fieldPresence->stateTimer = 0;
            unit->fieldPresence->stateTime = 0;
            g3DFieldSprite->setUnitAnim(unit, 0, unit->fieldPresence->direction, 0);
        } else {
            gUnitMan->removeCompanion(unit->companionIdx);
        }
    }
}

void CMainPlayScreenJoinField::startExitLoad(void)
{
    int teamIdx = GetUserTeamIdx();

    gSceneParams.joinFlagA = 1;
    gSceneParams.joinFlagB = 1;
    gSceneParams.mini = 0;
    gSceneParams.wireless = 0;
    gSceneParams.joinFlagC = 0;
    gSceneParams.joinFlagD = 0;
    gSceneParams.joinTeamIdx = static_cast<u8>(teamIdx);
    gSceneParams.joinTeamSlot = 0;
    gSceneParams.joinParamA = 0;
    gSceneParams.joinParamB = 0;

    gPlayLoader.startLoad(0x1000C, 0, 0, this->screenManager);
}

void CMainPlayScreenJoinField::sendJoinUnitInfo(void)
{
    Unit *unit = gUtilGame->getTeamUnit(1, this->joinUnitSlot);
    u32 unitNo;
    u32 level;

    gScoutJoinCtrl.getPendingJoinUnit(&unitNo, &level);

    this->transferData.state = 2;
    this->transferData.unitNo = static_cast<u16>(unitNo & 0xFFF);

    gLogicThink.registerJoinUnit(0, static_cast<u16>(unitNo & 0xFFF), 0, 0, level, 1);

    this->transferData.unit = gUnitMan->findUnitByNo(static_cast<u16>(unitNo & 0xFFF));
    if (unit->hasSpecialFlag()) {
        this->transferData.unit->setStatusFlag(0x80);
    }
    this->transferData.unit->setRecruitLevel(unit->getRecruitLevel());

    this->screenManager->transferSub(&this->transferData);
}

void CMainPlayScreenJoinField::updatePhase2(void)
{
    if (this->isFading()) {
        return;
    }

    this->stepJoinUnitWalk();
}

void CMainPlayScreenJoinField::stepJoinUnitWalk(void)
{
    Unit *unit = gUtilGame->getTeamUnit(1, this->joinUnitSlot);
    fx32 fieldX = 0;
    fx32 fieldY = 0;

    this->joinUnitY++;
    ScreenToFieldPos(128, this->joinUnitY, &fieldX, &fieldY);
    unit->fieldPresence->pos.x = fieldX;
    unit->fieldPresence->pos.y = fieldY;
    g3DFieldSprite->setUnitAnim(unit, 1, unit->fieldPresence->direction, 0);

    if (this->isAtTargetPos(this->joinUnitX, this->joinUnitY)) {
        this->phase = 3;
        g3DFieldSprite->setUnitAnim(unit, 0, unit->fieldPresence->direction, 0);
    }
}

BOOL CMainPlayScreenJoinField::isAtTargetPos(int x, int y)
{
    if (x == 128 && y == 88) {
        return TRUE;
    }
    return FALSE;
}
