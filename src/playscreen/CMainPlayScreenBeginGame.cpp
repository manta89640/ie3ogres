// clang-format off
#include "init/arm9_init.hpp"
#include "playscreen/CMainPlayScreenBeginGame.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "CUtilGame.hpp"
#include "GameData.hpp"
#include "graphics.hpp"
// clang-format on

#ifdef NONMATCHING
void CMainPlayScreenBeginGame::setupTeamControl(void)
{
    BOOL isUser = (gGameData.teamControl[0] == 0) ? TRUE : FALSE;
    BOOL isCpu = (gGameData.teamControl[0] == 2) ? TRUE : FALSE;
    gUtilGame->setTeamUserControl(0, isUser ? TRUE : FALSE);
    gUtilGame->setTeamCpuControl(0, isCpu ? TRUE : FALSE);

    isUser = (gGameData.teamControl[1] == 0) ? TRUE : FALSE;
    isCpu = (gGameData.teamControl[1] == 2) ? TRUE : FALSE;
    gUtilGame->setTeamUserControl(1, isUser ? TRUE : FALSE);
    gUtilGame->setTeamCpuControl(1, isCpu ? TRUE : FALSE);

    if (gGameData.isMultiPlayer != 0) {
        gUtilGame->initMultiPlayerTeams();
    }
}
#else // NONMATCHING
// clang-format off
extern "C" void _ZN9CUtilGame18setTeamUserControlEii(void);
extern "C" void _ZN9CUtilGame17setTeamCpuControlEii(void);
extern "C" void _ZN9CUtilGame20initMultiPlayerTeamsEv(void);

asm void CMainPlayScreenBeginGame::setupTeamControl(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    ldr r5, =gGameData
    mov r4, #0
    ldrb r0, [r5, #0x96]
    mov r6, #1
    mov r7, #1
    cmp r0, #0
    ldrb r0, [r5, #0x96]
    movne r6, #0
    mov r2, #1
    cmp r0, #2
    ldr r0, =gUtilGame
    movne r7, #0
    cmp r6, #0
    ldr r0, [r0]
    moveq r2, #0
    mov r1, r4
    bl _ZN9CUtilGame18setTeamUserControlEii
    ldr r0, =gUtilGame
    cmp r7, #0
    movne r4, #1
    mov r6, #0
    ldr r0, [r0]
    mov r1, r6
    mov r2, r4
    bl _ZN9CUtilGame17setTeamCpuControlEii
    ldrb r0, [r5, #0x97]
    mov r7, #1
    mov r2, #1
    cmp r0, #0
    ldrb r0, [r5, #0x97]
    moveq r6, #1
    cmp r0, #2
    ldr r0, =gUtilGame
    movne r7, #0
    cmp r6, #0
    mov r6, #1
    ldr r0, [r0]
    moveq r2, #0
    mov r1, r6
    bl _ZN9CUtilGame18setTeamUserControlEii
    ldr r4, =gUtilGame
    cmp r7, #0
    moveq r6, #0
    ldr r0, [r4]
    mov r2, r6
    mov r1, #1
    bl _ZN9CUtilGame17setTeamCpuControlEii
    ldrb r0, [r5, #0x1b]
    cmp r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldr r0, [r4]
    bl _ZN9CUtilGame20initMultiPlayerTeamsEv
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
// clang-format on
#endif // NONMATCHING

void CMainPlayScreenBeginGame::startPlayerIntro(void)
{
    Graphics::FadeScreensBlack(6);
    if (gPlayLoader.startLoad(3, 0, 0, this->screenManager)) {
        gPlayLoader.setNextScenes(SCENE_PLAY_PLAYER_INTRO, SCENE_PLAY_PLAYER_INTRO);
        this->screenManager->setNextScene(ENGINE_MAIN, SCENE_PLAY_EVENT_DUMMY);
    } else {
        this->screenManager->setNextScenes(SCENE_PLAY_PLAYER_INTRO, SCENE_PLAY_PLAYER_INTRO);
    }
}

void CMainPlayScreenBeginGame::setState(int newState)
{
    if (this->screenState == newState) {
        return;
    }
    this->screenState = newState;
    switch (newState) {
    case 1:
        this->loadResources();
        break;
    case 2:
        this->setupTeamControl();
        gUtilGame->initMatchState();
        this->startPlayerIntro();
        break;
    }
}

void CMainPlayScreenBeginGame::loadResources(void)
{
    gGameData.fieldId = gLogicThink.getMatchFieldId();
    gLogicThink.loadFieldResource(gGameData.fieldId, &this->files[0]);
    gLogicThink.loadFieldTexture(&this->files[2]);
}

void CMainPlayScreenBeginGame::initOpponentTeam(void)
{
    int matchType = gLogicThink.getMatchType();
    gLogicThink.loadTeamUnits(1, gGameData.matchSeed, matchType);
    gLogicThink.initTeamFormation(1, 1, 1);
    if (!IsWirelessBattle()) {
        gLogicThink.initAwayTeamUnits();
    } else {
        gLogicThink.setupMiniTeamMembers(1, 4);
        gLogicThink.setupMiniTeamPositions(1, 4);
    }
    gLogicThink.resetWirelessMatchState(1);
}

void CMainPlayScreenBeginGame::releaseResources(void)
{
    gLogicThink.releaseMatchResources();
    for (int i = 0; i < 3; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

#pragma optimization_level 2
void CMainPlayScreenBeginGame::init(void)
{
    this->screenState = 0;
    MI_CpuFill8(this->files, 0, sizeof(this->files));
    gLogicThink.initMatchResources();
    gLogicThink.matchReadyFlag = 0;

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
    gBall.spinTimer = 0;

    gUtilGame->resetMatchRecords();
    for (int i = 0; i < 16; i++) {
        gUtilGame->resetMatchSlot();
    }
    gUtilGame->resetMatchEvents();

    this->setState(1);
}
#pragma optimization_level reset

void CMainPlayScreenBeginGame::update(BOOL param1)
{
    (void)param1;
    if (this->screenState != 1) {
        return;
    }
    if (!Archive::TryFinalize(this->files, 3)) {
        return;
    }

    gUtilGame->initFieldEntities();
    gUtilGame->initUnitModels();
    if (gGameData.isMultiPlayer == 0) {
        gLogicThink.initTeamFormation(0, 1, 1);
    }
    gUtilGame->setMatchActive(TRUE);
    gUtilGame->setMatchHudActive(TRUE);
    gUtilGame->startMatchClock();

    if (gGameData.isWirelessMatch == 0 || IsWirelessBattle()) {
        this->initOpponentTeam();
    }
    this->setState(2);
}

void CMainPlayScreenBeginGame::updateLate(void)
{
}

void CMainPlayScreenBeginGame::close(void)
{
    this->clearPlayBgVram();
    Archive::Close(this->files, 3);
    this->releaseResources();

    st_team_info *team0 = gLogicThink.getTeamInfo(0);
    st_team_info *team1 = gLogicThink.getTeamInfo(1);
    team0->tir.homeUniformFlg = 1;
    team1->tir.homeUniformFlg = 1;

    u16 wear0 = team0->tir.wearNoNext_ != 0 ? team0->tir.wearNoNext_ : team0->tir.wearNo_;
    u16 wear1 = team1->tir.wearNoNext_ != 0 ? team1->tir.wearNoNext_ : team1->tir.wearNo_;
    if (wear0 == wear1) {
        u16 checkWear = team0->tir.wearNoNext_ != 0 ? team0->tir.wearNoNext_ : team0->tir.wearNo_;
        BOOL useHome = (GetUniformInfo(checkWear)->kind != 3) ? TRUE : FALSE;
        if (useHome == FALSE) {
            u16 w0 = team0->tir.wearNoNext_ != 0 ? team0->tir.wearNoNext_ : team0->tir.wearNo_;
            team0->tir.wearNoNext_ = w0 - 2;
            u16 w1 = team1->tir.wearNoNext_ != 0 ? team1->tir.wearNoNext_ : team1->tir.wearNo_;
            team1->tir.wearNoNext_ = w1 - 2;
        }
        if (!IsLocalLinkMatch()) {
            team1->tir.homeUniformFlg = (useHome == FALSE) ? 1 : 0;
            team0->tir.homeUniformFlg = useHome;
        } else {
            team0->tir.homeUniformFlg = (useHome == FALSE) ? 1 : 0;
            team1->tir.homeUniformFlg = useHome;
        }
    }
}
