// clang-format off
#include "playscreen/CMainPlayScreenJoinField.hpp"
#include "init/arm9_init.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
#include "AudioPlayer.hpp"
#include "C3DFieldSprite.hpp"
#include "C3DGameMapObject.hpp"
#include "CLogicThink.hpp"
#include "CRpgWorld.hpp"
#include "CSprButtonCtrl.hpp"
#include "CUtilGame.hpp"
#include "SceneParams.hpp"
#include "ScreenProjection.hpp"
#include "graphics.hpp"
// clang-format on

struct SScreenPos {
    int x;
    int y;
};

static const SScreenPos sJoinWalkPositions[2] = {
    { 128, 88 },
    { 128, 0 },
};

static const SScreenPos sPartyPositions[4] = {
    { 188, 80 },
    { 160, 112 },
    { 96, 112 },
    { 68, 80 },
};

void CMainPlayScreenJoinField::init(void)
{
    this->joinUnitSlot = 0;
    this->phase = PHASE_LOADING;
    this->joinUnitX = 0;
    this->joinUnitY = 0;

    g3DFieldSprite->initField(0x47F, TRUE);
    this->setupCamera();
    this->setupUnits();
    g3DFieldSprite->setDisplayFlags(0);
    g3DFieldSprite->addDisplayFlags(0x41);

    MI_CpuFill8(&this->panelData, 0, sizeof(this->panelData));
    this->panelData.mode = 1;

    gUtilGame->recordUserAppearances();
    gAudioPlayer.openStream(0, "J21.SAD", 0);
    gAudioPlayer.playStream(0, NULL);
}

void CMainPlayScreenJoinField::update(BOOL param)
{
    switch (this->phase) {
    case PHASE_LOADING:
        break;
    case PHASE_START:
        this->stepStart();
        break;
    case PHASE_WALK_IN:
        this->stepWalkIn();
        break;
    case PHASE_EXIT:
        this->stepExit();
        break;
    case PHASE_CLOSING:
        this->stepClosing();
        break;
    case PHASE_CLOSED:
        this->stepClosed();
        break;
    }

    if (this->phase == PHASE_LOADING && g3DFieldSprite->isLoaded()) {
        this->phase = PHASE_START;
    }

    if (this->isFading()) {
        return;
    }

    gUtilGame->setEventCameraMode(FALSE);
    g3DFieldSprite->update(TRUE, 0);
    g3DGameMapObject->update(gDeltaTime);
    gUtilGame->updateFieldUnits(TRUE, FALSE);
}

void CMainPlayScreenJoinField::updateLate(void) {}

void CMainPlayScreenJoinField::close(void)
{
    g3DFieldSprite->finalize(TRUE);
    gUtilGame->cleanupMatch();
}

void CMainPlayScreenJoinField::updateKeys(u16 pressed, u16 held)
{
    if (this->phase != PHASE_EXIT) {
        return;
    }

    if (gSprButtonCtrl->isBusy()) {
        return;
    }

    gSprButtonCtrl->handleKeys(pressed);
}

void CMainPlayScreenJoinField::updateTP(TPData *tp) {}

void CMainPlayScreenJoinField::stepClosing(void) {}

void CMainPlayScreenJoinField::stepClosed(void) {}

void CMainPlayScreenJoinField::stepStart(void)
{
    this->recruitJoinUnit();
    this->fadeIn();
    this->phase = PHASE_WALK_IN;
}

void CMainPlayScreenJoinField::stepExit(void)
{
    if (gPlayLoader.isLoading()) {
        return;
    }

    this->startExitLoad();
}

void CMainPlayScreenJoinField::setupCamera(void)
{
    fx32 centerX = FX_Div(gFieldBounds.x1 - gFieldBounds.x0, FX32_CONST(2.0));
    fx32 centerZ = FX_Div(gFieldBounds.z1 - gFieldBounds.z0, FX32_CONST(2.0));
    gUtilGame->setFieldScroll(centerX / FX32_ONE, centerZ / FX32_ONE);
    gUtilGame->setMatchHudActive(TRUE);
}

void CMainPlayScreenJoinField::setupUnits(void)
{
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
        g3DFieldSprite->setUnitMotion(unit, 0, unit->fieldPresence->direction, false);
    }

    int unitNo;
    int level;
    gRpgWorld.getPendingJoinUnit(&unitNo, &level);

    int startX = sJoinWalkPositions[1].x;
    int startY = sJoinWalkPositions[1].y;

    for (int i = 0; i < 4; i++) {
        Unit *unit = gUtilGame->getTeamUnit(1, i);
        if (unit == NULL) {
            return;
        }

        if (unitNo == unit->getUnitId()) {
            fieldX = 0;
            fieldY = 0;
            this->joinUnitSlot = i;
            ScreenToFieldPos(startX, startY, &fieldX, &fieldY);
            this->joinUnitX = startX;
            this->joinUnitY = startY;
            unit->fieldPresence->pos.x = fieldX;
            unit->fieldPresence->pos.y = fieldY;
            unit->fieldPresence->direction = 4;
            unit->fieldPresence->state = 0;
            unit->fieldPresence->stateTimer = 0;
            unit->fieldPresence->stateTime = 0;
            g3DFieldSprite->setUnitMotion(unit, 0, unit->fieldPresence->direction, false);
        } else {
            gActiveUnitMan->removeCompanion(unit->companionIdx);
        }
    }
}

void CMainPlayScreenJoinField::startExitLoad(void)
{
    int teamIdx = GetUserTeamIdx();

    gSceneParams.menuAllowEdit = 1;
    gSceneParams.menuAllowSwap = 1;
    gSceneParams.mini = 0;
    gSceneParams.wireless = 0;
    gSceneParams.menuLoadExtras = 0;
    gSceneParams.menuLinkMode = 0;
    gSceneParams.menuTeamIdx = teamIdx;
    gSceneParams.menuLocked = 0;
    gSceneParams.menuStartPage = 0;
    gSceneParams.menuStartCursor = 0;

    gPlayLoader.startLoad(0x1000C, 0, 0, this->screenManager);
}

void CMainPlayScreenJoinField::recruitJoinUnit(void)
{
    Unit *unit = gUtilGame->getTeamUnit(1, this->joinUnitSlot);
    int unitNo;
    int level;

    gRpgWorld.getPendingJoinUnit(&unitNo, &level);

    this->panelData.mode = 2;
    this->panelData.unitNo = unitNo & 0xFFF;

    gLogicThink.recruitUnit(0, unitNo & 0xFFF, 0, 0, level, true);

    this->panelData.unit = gActiveUnitMan->findUnitByNo(unitNo & 0xFFF);
    if (unit->isGoalkeeper()) {
        this->panelData.unit->addStatusFlags(0x80);
    }
    this->panelData.unit->setTeamIdx(unit->getTeamIdx());

    this->screenManager->transferSub(&this->panelData);
}

void CMainPlayScreenJoinField::stepWalkIn(void)
{
    if (this->isFading()) {
        return;
    }

    this->walkJoinUnit();
}

void CMainPlayScreenJoinField::walkJoinUnit(void)
{
    Unit *unit = gUtilGame->getTeamUnit(1, this->joinUnitSlot);
    fx32 fieldX = 0;
    fx32 fieldY = 0;

    this->joinUnitY++;
    ScreenToFieldPos(128, this->joinUnitY, &fieldX, &fieldY);
    unit->fieldPresence->pos.x = fieldX;
    unit->fieldPresence->pos.y = fieldY;
    g3DFieldSprite->setUnitMotion(unit, 1, unit->fieldPresence->direction, false);

    if (!this->hasReachedTarget(this->joinUnitX, this->joinUnitY)) {
        return;
    }

    this->phase = PHASE_EXIT;
    g3DFieldSprite->setUnitMotion(unit, 0, unit->fieldPresence->direction, false);
}

BOOL CMainPlayScreenJoinField::hasReachedTarget(int x, int y)
{
    return (x == 128 && y == 88) ? TRUE : FALSE;
}

void CMainPlayScreenJoinField::getPartyPosition(int slot, int *x, int *y)
{
    static const SScreenPos sPartySlotPositions[4] = {
        { 188, 80 },
        { 160, 112 },
        { 96, 112 },
        { 68, 80 },
    };

    *x = sPartySlotPositions[slot].x;
    *y = sPartySlotPositions[slot].y;
}
