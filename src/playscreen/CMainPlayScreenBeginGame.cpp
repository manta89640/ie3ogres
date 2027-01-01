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
        Shako = 3690, Nevets = 3668, Locksley = 3899, Nightoil = 3862, Antoine = 2912,
        Cobb = 3649, Severn = 2671, Baron = 2913, Fairfoot = 3689
    };
    equipEnglandMove(Shako, Galatyn);
    equipEnglandMove(Nevets, CastleWall);
    equipEnglandMove(Locksley, CastleWall);
    equipEnglandMove(Nightoil, Raion);
    equipEnglandMove(Antoine, AbbeyRoad, Nightoil, Cobb);
    equipEnglandMove(Cobb, PaladinStrike);
    equipEnglandMove(Severn, KaenIppitsu);
    equipEnglandMove(Baron, KouteiPenguinR, Severn);
    equipEnglandMove(Fairfoot, Excalibur);
    if (team == EnglandRematch) {
        equipEnglandMove(Baron, DarkLegacy);
        equipEnglandMove(Severn, CrownHead);
        equipEnglandMove(Fairfoot, TempestBreak, Baron, Severn);
    }
}

struct ExtremeTraining {
    u16 team;
    u8 trainedMoves;
    u8 masteredMoves;
    u8 gGrade;
};

static void evolveExtremeMoves(Unit *unit, const ExtremeTraining &training)
{
    SCommandInfo *moves[6] = {};
    for (int slot = 0; slot < 6; ++slot) {
        SCommandInfo *move = gLogicThink.getCommandInfo(unit->getSpCmd(slot));
        if (move && move->category >= 5 && move->category <= 8 && move->growthType) {
            moves[slot] = move;
        }
    }

    st_unit_save *save = unit->getSaveData();
    for (int slot = 0; slot < 6; ++slot) {
        SCommandInfo *move = moves[slot];
        if (!move) continue;

        int stronger = 0;
        for (int other = 0; other < 6; ++other) {
            if (moves[other] && moves[other]->skillBonus > move->skillBonus) ++stronger;
        }
        if (stronger >= training.trainedMoves) continue;

        u8 grade = stronger < training.masteredMoves ? 3 : 2;
        if (move->growthType < 100) grade = training.gGrade;
        SCommandGrowthTable *growth = gLogicThink.getCommandGrowthTable(move->growthType);
        if (!growth) continue;
        u8 uses = growth->getInitialCount(grade);
        if (uses != 255 && uses > save->spCmdCnt[slot]) {
            UnitSaveSetSpCmdCnt(save, slot, uses);
        }
    }
}

static void trainExtremeSquad(u16 team, int level)
{
    if (level != 99 || gGameData.isWirelessMatch || gGameData.isMultiPlayer) return;

    enum {
        AnotherValley = 683, CityGate = 686, Constellations = 687, Shroud = 672,
        Kagami = 682, Villains = 681, GhostValley = 680, InazumaSenbatsu = 684
    };
    static const ExtremeTraining route[] = {
        {AnotherValley, 2, 0, 2},
        {CityGate, 3, 0, 2},
        {Constellations, 6, 0, 3},
        {Shroud, 6, 1, 4},
        {Kagami, 6, 2, 4},
        {Villains, 6, 2, 5},
        {GhostValley, 6, 3, 5},
        {InazumaSenbatsu, 6, 6, 5}
    };
    for (unsigned i = 0; i < sizeof(route) / sizeof(route[0]); ++i) {
        if (route[i].team != team) continue;
        int count = gActiveUnitMan->getUnitCount();
        for (int slot = 0; slot < count; ++slot) {
            Unit *unit = gActiveUnitMan->getUnit(slot);
            if (unit && unit->isActive() && unit->isAwaySide()) {
                evolveExtremeMoves(unit, route[i]);
            }
        }
        return;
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
        trainExtremeSquad(opponent, level);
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

namespace {
struct ShirtColour {
    s8 lightness;
    s8 greenRed;
    s8 blueYellow;
    s8 alternateOffset;
};

const ShirtColour shirts[] = {
#include "KitColours.h"
};

int shirtDistanceSquared(int left, int right)
{
    int lightness = shirts[left].lightness - shirts[right].lightness;
    int greenRed = shirts[left].greenRed - shirts[right].greenRed;
    int blueYellow = shirts[left].blueYellow - shirts[right].blueYellow;
    return lightness * lightness + 4 * (greenRed * greenRed + blueYellow * blueYellow);
}

void switchShirt(st_team_info_read &team, int wear)
{
    if (shirts[wear].alternateOffset < 0) {
        team.wearNoNext_ = wear + shirts[wear].alternateOffset;
    } else {
        team.homeUniformFlg = 0;
    }
}

void assignMatchKits(st_team_info_read &left, st_team_info_read &right)
{
    left.homeUniformFlg = 1;
    right.homeUniformFlg = 1;
    unsigned leftWear = left.wearNoNext_ ? left.wearNoNext_ : left.wearNo_;
    unsigned rightWear = right.wearNoNext_ ? right.wearNoNext_ : right.wearNo_;
    const unsigned count = sizeof(shirts) / sizeof(shirts[0]);
    if (leftWear >= count || rightWear >= count || shirts[leftWear].lightness < 0 ||
        shirts[rightWear].lightness < 0) {
        return;
    }

    enum { SwitchRight = 1, SwitchLeft = 2, ClearDistanceSquared = 23 * 23 };
    int best = 0;
    int bestDistance = shirtDistanceSquared(leftWear, rightWear);
    for (int changes = 1; changes <= (SwitchRight | SwitchLeft) && bestDistance < ClearDistanceSquared; ++changes) {
        int leftOffset = (changes & SwitchLeft) ? shirts[leftWear].alternateOffset : 0;
        int rightOffset = (changes & SwitchRight) ? shirts[rightWear].alternateOffset : 0;
        int distance = shirtDistanceSquared(leftWear + leftOffset, rightWear + rightOffset);
        if (distance > bestDistance) {
            best = changes;
            bestDistance = distance;
        }
    }
    if (best & SwitchRight) {
        switchShirt(right, rightWear);
    }
    if (best & SwitchLeft) {
        switchShirt(left, leftWear);
    }
}
}

void CMainPlayScreenBeginGame::close(void)
{
    this->clearPlayBgVram();
    Archive::Close(this->files, 3);
    this->releaseResources();

    st_team_info *team0 = gLogicThink.getTeamInfo(0);
    st_team_info *team1 = gLogicThink.getTeamInfo(1);
    if (IsLocalLinkMatch()) {
        assignMatchKits(team1->tir, team0->tir);
    } else {
        assignMatchKits(team0->tir, team1->tir);
    }
}
