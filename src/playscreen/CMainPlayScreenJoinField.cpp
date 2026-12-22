// clang-format off
#include "playscreen/CMainPlayScreenJoinField.hpp"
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

extern const SScreenPos gJoinFieldPositions[6];
extern const SScreenPos gJoinPartyPositions[4];

#pragma opt_propagation off
void CMainPlayScreenJoinField::init(void)
{
    BOOL loadCharacters = TRUE;

    this->joinUnitSlot = 0;
    this->phase = PHASE_LOADING;
    this->joinUnitX = 0;
    this->joinUnitY = 0;

    g3DFieldSprite->initField(0x47F, loadCharacters);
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

    BOOL animate = TRUE;
    gUtilGame->setEventCameraMode(FALSE);
    g3DFieldSprite->update(animate, 0);
    g3DGameMapObject->update(gDeltaTime);
    gUtilGame->updateFieldUnits(TRUE, FALSE);
}
#pragma opt_propagation reset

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

#pragma opt_propagation off
void CMainPlayScreenJoinField::setupCamera(void)
{
    const stRectFx32 *bounds = &gFieldBounds;
    fx32 width = bounds->x1 - bounds->x0;
    fx32 depth = bounds->z1 - bounds->z0;
    fx32 centerX = FX_Div(width, FX32_CONST(2.0));
    fx32 centerZ = FX_Div(depth, FX32_CONST(2.0));
    gUtilGame->setFieldScroll(centerX / FX32_ONE, centerZ / FX32_ONE);
    gUtilGame->setMatchHudActive(TRUE);
}
#pragma opt_propagation reset

#ifdef NONMATCHING
void CMainPlayScreenJoinField::setupUnits(void)
{
    fx32 fieldX;
    fx32 fieldY;

    for (int i = 0; i < 4; i++) {
        Unit *unit = GetUnit(i);
        if (unit == NULL) {
            break;
        }

        ScreenToFieldPos(gJoinPartyPositions[i].x, gJoinPartyPositions[i].y, &fieldX, &fieldY);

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

    int startX = gJoinFieldPositions[1].x;
    int startY = gJoinFieldPositions[1].y;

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
#else // NONMATCHING
// clang-format off
extern "C" void _Z7GetUniti(void);
extern "C" void _Z16ScreenToFieldPosiiPlS_(void);
extern "C" void _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb(void);
extern "C" void _ZN9CRpgWorld18getPendingJoinUnitEPiS0_(void);
extern "C" void _ZN9CUtilGame11getTeamUnitEii(void);
extern "C" void _ZN4Unit9getUnitIdEv(void);
extern "C" void _ZN8CUnitMan15removeCompanionEi(void);

asm void CMainPlayScreenJoinField::setupUnits(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x14
    mov r9, #0
    mov r5, #6
    mov r10, r0
    ldr r7, =gJoinPartyPositions
    mov r11, #2
    mov r6, r5
    mov r4, r9
    b _partyLoopCond
_partyLoop:
    mov r0, r9
    bl _Z7GetUniti
    movs r8, r0
    beq _findJoinUnit
    add r1, r7, r9, lsl #3
    add r2, sp, #0x10
    add r3, sp, #0xc
    ldmia r1, {r0, r1}
    bl _Z16ScreenToFieldPosiiPlS_
    cmp r9, #0
    ldreq r0, [r8, #0x84]
    streqb r6, [r0, #0x1a]
    beq _partyPlace
    cmp r9, #1
    ldreq r0, [r8, #0x84]
    streqb r5, [r0, #0x1a]
    beq _partyPlace
    cmp r9, #2
    ldreq r0, [r8, #0x84]
    streqb r11, [r0, #0x1a]
    beq _partyPlace
    cmp r9, #3
    ldreq r1, [r8, #0x84]
    moveq r0, #2
    streqb r0, [r1, #0x1a]
_partyPlace:
    ldr r2, [sp, #0x10]
    ldr r0, [r8, #0x84]
    mov r1, r8
    str r2, [r0]
    ldr r3, [sp, #0xc]
    ldr r0, [r8, #0x84]
    mov r2, r4
    str r3, [r0, #4]
    ldr r0, [r8, #0x84]
    strb r4, [r0, #0x1c]
    strh r4, [r0, #0x12]
    strh r4, [r0, #0x14]
    ldr r0, [r8, #0x84]
    ldrb r3, [r0, #0x1a]
    ldr r0, =g3DFieldSprite
    str r4, [sp]
    ldr r0, [r0]
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
    add r9, r9, #1
_partyLoopCond:
    cmp r9, #4
    blt _partyLoop
_findJoinUnit:
    ldr r0, =gRpgWorld
    add r1, sp, #8
    add r2, sp, #4
    bl _ZN9CRpgWorld18getPendingJoinUnitEPiS0_
    ldr r0, =gJoinFieldPositions
    mov r9, #0
    ldr r6, [r0, #8]
    ldr r5, [r0, #0xc]
    mov r7, r9
    mov r4, #4
    ldr r11, =gUtilGame
    b _joinLoopCond
_joinLoop:
    ldr r0, [r11]
    mov r1, #1
    mov r2, r9
    bl _ZN9CUtilGame11getTeamUnitEii
    movs r8, r0
    addeq sp, sp, #0x14
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    bl _ZN4Unit9getUnitIdEv
    ldr r1, [sp, #8]
    cmp r1, r0
    beq _joinUnitFound
    ldr r0, =gActiveUnitMan
    ldrsh r1, [r8, #0x94]
    ldr r0, [r0]
    bl _ZN8CUnitMan15removeCompanionEi
    b _joinNext
_joinUnitFound:
    mov r0, r6
    str r7, [sp, #0x10]
    str r7, [sp, #0xc]
    mov r1, r5
    add r2, sp, #0x10
    add r3, sp, #0xc
    str r9, [r10, #0x6c]
    bl _Z16ScreenToFieldPosiiPlS_
    str r6, [r10, #0x70]
    str r5, [r10, #0x74]
    ldr r2, [sp, #0x10]
    ldr r0, [r8, #0x84]
    mov r1, r8
    str r2, [r0]
    ldr r3, [sp, #0xc]
    ldr r0, [r8, #0x84]
    mov r2, r7
    str r3, [r0, #4]
    ldr r0, [r8, #0x84]
    strb r4, [r0, #0x1a]
    ldr r0, [r8, #0x84]
    strb r7, [r0, #0x1c]
    strh r7, [r0, #0x12]
    strh r7, [r0, #0x14]
    ldr r0, [r8, #0x84]
    ldrb r3, [r0, #0x1a]
    ldr r0, =g3DFieldSprite
    str r7, [sp]
    ldr r0, [r0]
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
_joinNext:
    add r9, r9, #1
_joinLoopCond:
    cmp r9, #4
    blt _joinLoop
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
// clang-format on
#endif // NONMATCHING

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

#ifdef NONMATCHING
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
#else // NONMATCHING
// clang-format off
extern "C" void _ZN9CUtilGame11getTeamUnitEii(void);
extern "C" void _Z16ScreenToFieldPosiiPlS_(void);
extern "C" void _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb(void);
extern "C" void _ZN24CMainPlayScreenJoinField16hasReachedTargetEii(void);

asm void CMainPlayScreenJoinField::walkJoinUnit(void)
{
    stmfd sp!, {r4, r5, r6, r7, lr}
    sub sp, sp, #0xc
    ldr r1, =gUtilGame
    mov r6, r0
    mov r7, #1
    ldr r0, [r1]
    ldr r2, [r6, #0x6c]
    mov r1, r7
    bl _ZN9CUtilGame11getTeamUnitEii
    mov r4, #0
    str r4, [sp, #8]
    str r4, [sp, #4]
    mov r5, r0
    ldr r0, [r6, #0x74]
    add r2, sp, #8
    add r1, r0, #1
    add r3, sp, #4
    str r1, [r6, #0x74]
    mov r0, #0x80
    bl _Z16ScreenToFieldPosiiPlS_
    mov r2, r7
    ldr r1, [sp, #8]
    ldr r0, [r5, #0x84]
    ldr r7, =g3DFieldSprite
    str r1, [r0]
    ldr r3, [sp, #4]
    ldr r0, [r5, #0x84]
    mov r1, r5
    str r3, [r0, #4]
    ldr r0, [r5, #0x84]
    ldrb r3, [r0, #0x1a]
    str r4, [sp]
    ldr r0, [r7]
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
    ldr r1, [r6, #0x70]
    ldr r2, [r6, #0x74]
    mov r0, r6
    bl _ZN24CMainPlayScreenJoinField16hasReachedTargetEii
    cmp r0, #0
    addeq sp, sp, #0xc
    ldmeqfd sp!, {r4, r5, r6, r7, pc}
    mov r0, #3
    str r0, [r6, #0x68]
    ldr r0, [r5, #0x84]
    mov r1, r5
    ldrb r3, [r0, #0x1a]
    mov r2, r4
    str r4, [sp]
    ldr r0, [r7]
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
// clang-format on
#endif // NONMATCHING

BOOL CMainPlayScreenJoinField::hasReachedTarget(int x, int y)
{
    return (x == 128 && y == 88) ? TRUE : FALSE;
}
