// clang-format off
#include "init/arm9_init.hpp"
#include "playscreen/CMainPlayScreenBeginGame.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "CUtilGame.hpp"
#include "EnglishClubRoute.hpp"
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
    const u16 daybreakField = 154;
    const u16 shortcut = PAD_BUTTON_L | PAD_BUTTON_R;
    gGameData.fieldId = gLogicThink.getMatchFieldId();
    if (!gGameData.isMultiPlayer && !gGameData.isWirelessMatch && (PAD_Read() & shortcut) == shortcut) {
        gGameData.fieldId = daybreakField;
    }
    gLogicThink.loadFieldResource(gGameData.fieldId, &this->files[0]);
    gLogicThink.loadFieldTexture(&this->files[2]);
}

static void equipEnglandMove(u16 player, u16 move, u16 firstPartner = 0, u16 secondPartner = 0)
{
    Unit *unit = gActiveUnitMan->findUnitByNo(player | 0x8000);
    if (unit) {
        int slot = unit->getSpCmd(4) ? 5 : 4;
        if (unit->setExtraSpCmd(slot, move, FALSE)) {
            unit->setSpCmdPartners(slot, firstPartner, secondPartner);
        }
    }
}

static void equipEnglandSquad(u16 team)
{
    enum { England = 670, EnglandRematch = 671 };
    if (team != England && team != EnglandRematch) {
        return;
    }
    static const struct EnglandName {
        u16 player;
        char nickname[16];
        char fullname[28];
        char reading[32];
    } names[] = {
#include "EnglandNames.inc"
    };
    for (unsigned i = 0; i < sizeof(names) / sizeof(names[0]); ++i) {
        const EnglandName &name = names[i];
        Unit *unit = gActiveUnitMan->findUnitByNo(name.player | 0x8000);
        if (unit) {
            MI_CpuCopy8(name.nickname, unit->base.nickname, sizeof(name.nickname));
            MI_CpuCopy8(name.fullname, unit->base.fullname, sizeof(name.fullname));
            MI_CpuCopy8(name.reading, unit->base.furiganaName, sizeof(name.reading));
        }
    }
    enum {
        Excalibur = 233, PaladinStrike = 250, Galatyn = 435, Raion = 468, DarkLegacy = 470,
        CastleWall = 482, KaenIppitsu = 483, KouteiPenguinR = 484, AbbeyRoad = 485,
        CrownHead = 494, TempestBreak = 496
    };
    enum {
        Shako = 3690, Nevets = 3668, Ambie = 1059, Nightoil = 3862, Antoine = 2912,
        Irvin = 546, Picker = 860, Baron = 2913, Fairfoot = 3689
    };
    equipEnglandMove(Shako, Galatyn);
    equipEnglandMove(Nevets, CastleWall);
    equipEnglandMove(Ambie, CastleWall);
    equipEnglandMove(Nightoil, Raion);
    equipEnglandMove(Antoine, AbbeyRoad, Nightoil, Irvin);
    equipEnglandMove(Irvin, PaladinStrike);
    equipEnglandMove(Picker, KaenIppitsu);
    equipEnglandMove(Baron, KouteiPenguinR, Picker);
    equipEnglandMove(Fairfoot, Excalibur);
    if (team == EnglandRematch) {
        equipEnglandMove(Baron, DarkLegacy);
        equipEnglandMove(Picker, CrownHead);
        equipEnglandMove(Fairfoot, TempestBreak, Baron, Picker);
    }
}

void CMainPlayScreenBeginGame::initOpponentTeam(void)
{
    int level = gLogicThink.getOpponentLevel();
    gUtilGame->beginCpuMatch(level);
    gLogicThink.loadTeamUnits(1, gGameData.matchSeed, level);
    gLogicThink.initTeamFormation(1, 1, 1);
    if (!IsWirelessBattle()) {
        gLogicThink.initAwayTeamUnits();
        u16 opponent = gLogicThink.getTeamInfo(1)->tir.teamNo;
        equipEnglandSquad(opponent);
        EnglishClubRoute::applyPlayerBadge(opponent);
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
    if (team1->tir.teamNo == EnglishClubRoute::Liverpool && wear0 == EnglishClubRoute::SouthamptonHome &&
        wear1 == EnglishClubRoute::LiverpoolHome && !IsWirelessBattle()) {
        team1->tir.homeUniformFlg = 0;
    } else if (wear0 == wear1) {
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
