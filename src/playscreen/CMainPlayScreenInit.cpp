// clang-format off
#include "init/arm9_init.hpp"
#include "playscreen/CMainPlayScreenInit.hpp"
#include "C3DDevice.hpp"
#include "CLogicThink.hpp"
#include "CUnitMan.hpp"
#include "CWirelessUtil.hpp"
#include "GameData.hpp"
#include "HissatsuDebug.hpp"
#include "SceneParams.hpp"
// clang-format on

#if defined(NONMATCHING) || defined(ENABLE_HISSATSU_DEBUG)
void CMainPlayScreenInit::initMatchTeams(void)
{
    gGameData.matchSeed = gLogicThink.getMatchSeed();
    gGameData.home_team = 0;
    gGameData.teamControl[0] = 0;
    gGameData.teamControl[1] = 2;

    if (gGameData.isWirelessMatch != 0) {
        if (gWirelessUtil.isHost != 0) {
            gPlayMatchSeed = gLogicThink.getWirelessSeed();
        }
        if (gGameData.isMultiPlayer != 0) {
            int team0Count = GetTeamPlayerCount(0);
            int team1Count = GetTeamPlayerCount(1);
            if (GetTeamByWirelessId(gWirelessUtil.getLocalAid()) == 0) {
                gGameData.teamControl[0] = 0;
                if (team1Count != 0) {
                    gGameData.teamControl[1] = 1;
                } else {
                    gGameData.teamControl[1] = 2;
                }
            } else {
                gGameData.teamControl[1] = 0;
                if (team0Count != 0) {
                    gGameData.teamControl[0] = 1;
                } else {
                    gGameData.teamControl[0] = 2;
                }
            }
            gGameData.home_team = GetTeamByWirelessId(gWirelessUtil.getLocalAid());
        } else {
            if (gWirelessUtil.isHost != 0) {
                gGameData.teamControl[0] = 0;
                gGameData.teamControl[1] = 1;
            } else {
                gGameData.home_team = 1;
                gGameData.teamControl[0] = 1;
                gGameData.teamControl[1] = 0;
            }
        }
    }

    if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
        if (gGameData.wirelessFlagA == 0 && gGameData.wirelessFlagB == 0) {
            gLogicThink.resetWirelessMatchState(0);
        }
    }
}

void CMainPlayScreenInit::init(void)
{
#ifdef ENABLE_HISSATSU_DEBUG
    if (HissatsuDebug::isActive()) {
        HissatsuDebug::onMenuInit(this->screenManager);
        return;
    }
#endif
    g3DDevice->setEdgeMarking(1);
    this->resetScoreboardState();
    this->resetTimerState();

    gPlayFrameCount = 0;
    gPlayEventCount = 0;
    gPlayHudVisible = 1;

    gPlayHudPos0.x = 232;
    gPlayHudPos0.y = 0;
    gPlayHudPos1.x = 232;
    gPlayHudPos1.y = 24;
    gPlayHudPos2.x = 232;
    gPlayHudPos2.y = 48;

    gPlayCameraMode = gLogicThink.cameraViewMode;
    if (gGameData.isMultiPlayer != 0 || IsLocalLinkMatch()) {
        if (gPlayCameraMode == 2) {
            gPlayCameraMode = 0;
        }
    }

    gPlayCounterValues[0] = 0;
    gPlayActionTimer = 0;
    gPlayEffectTimer = 0;
    gPlayHudAlertFlag = 0;
    gPlayActiveCutinId = -1;
    gPlaySelectedUnitIdx = -1;
    gPlayCounterValues[1] = 0;
    gPlayCounterValues[2] = 0;
    gPlayMarkerTimer = 0;
    gPlayStatusFlags[3] = 0;
    gPlayStatusFlags[2] = 0;
    gPlayStatusFlags[1] = 0;
    gPlayStatusFlags[0] = 0;

    gPlayGoalTimers[0] = (s32)0x80000000;
    gGameData.matchScoreState = 0;
    gPlayGoalTimers[1] = (s32)0x80000000;
    gPlayGoalTimers[2] = (s32)0x80000000;
    gPlayGoalTimers[3] = (s32)0x80000000;

    gGameData.matchFlags = 0;
    gGameData.matchTime = 0;
    gGameData.matchSubPhase = 0;
    gGameData.matchPhase = 0;
    gGameData.teamScores[0] = 0;
    gPlayEventState = 0;
    gPlayTeamBannerFlags[0] = 0;
    gGameData.teamScores[1] = 0;
    gPlayHudAlpha = 1;
    gPlayHudEnabled = 1;
    gPlayTeamBannerFlags[1] = 0;
    gGameData.matchResultFlags = 0;
    gWirelessUtil.isHost = (gWirelessUtil.connectionRole == 1) ? 1 : 0;

    this->initMatchTeams();
    gPlayLoader.startLoad(1, 0, 0, this->screenManager);
}
#else // NONMATCHING
// clang-format off
extern "C" void _ZN11CLogicThink12getMatchSeedEv(void);
extern "C" void _ZN11CLogicThink15getWirelessSeedEv(void);
extern "C" void _ZN11CLogicThink23resetWirelessMatchStateEi(void);
extern "C" void _Z18GetTeamPlayerCounti(void);
extern "C" void _ZN13CWirelessUtil11getLocalAidEv(void);
extern "C" void _Z19GetTeamByWirelessIdi(void);
extern "C" void _Z16IsLocalLinkMatchv(void);
extern "C" void _ZN9C3DDevice14setEdgeMarkingEi(void);
extern "C" void _ZN19CMainPlayScreenBase20resetScoreboardStateEv(void);
extern "C" void _ZN19CMainPlayScreenBase15resetTimerStateEv(void);
extern "C" void _ZN19CMainPlayScreenInit14initMatchTeamsEv(void);
extern "C" void _ZN11CPlayLoader9startLoadEiiiP14CScreenManager(void);

asm void CMainPlayScreenInit::initMatchTeams(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    ldr r6, =gLogicThink
    mov r4, #0
    mov r0, r6
    bl _ZN11CLogicThink12getMatchSeedEv
    ldr r5, =gGameData
    mov r1, r4
    strh r0, [r5, #0x94]
    strb r1, [r5, #0x9a]
    strb r1, [r5, #0x96]
    mov r0, #2
    strb r0, [r5, #0x97]
    ldrb r0, [r5, #0x1a]
    cmp r0, #0
    beq _check_link
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    beq _check_multi
    mov r0, r6
    bl _ZN11CLogicThink15getWirelessSeedEv
    ldr r1, =gPlayMatchSeed
    str r0, [r1]
_check_multi:
    ldrb r0, [r5, #0x1b]
    cmp r0, #0
    beq _two_player
    mov r0, r4
    bl _Z18GetTeamPlayerCounti
    mov r7, #1
    mov r8, r0
    mov r0, r7
    bl _Z18GetTeamPlayerCounti
    mov r6, r0
    ldr r0, =gWirelessUtil
    bl _ZN13CWirelessUtil11getLocalAidEv
    bl _Z19GetTeamByWirelessIdi
    cmp r0, #0
    bne _local_team_1
    strb r4, [r5, #0x96]
    cmp r6, #0
    strneb r7, [r5, #0x97]
    moveq r0, #2
    streqb r0, [r5, #0x97]
    b _set_home_team
_local_team_1:
    strb r4, [r5, #0x97]
    cmp r8, #0
    strneb r7, [r5, #0x96]
    moveq r0, #2
    streqb r0, [r5, #0x96]
_set_home_team:
    ldr r0, =gWirelessUtil
    bl _ZN13CWirelessUtil11getLocalAidEv
    bl _Z19GetTeamByWirelessIdi
    strb r0, [r5, #0x9a]
    b _check_link
_two_player:
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    mov r0, #1
    strneb r4, [r5, #0x96]
    strneb r0, [r5, #0x97]
    streqb r0, [r5, #0x9a]
    streqb r0, [r5, #0x96]
    streqb r4, [r5, #0x97]
_check_link:
    ldrb r0, [r5, #0x1a]
    cmp r0, #0
    bne _check_reset
    bl _Z16IsLocalLinkMatchv
    cmp r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
_check_reset:
    ldrb r0, [r5, #0x87]
    cmp r0, #0
    ldreqb r0, [r5, #0x88]
    cmpeq r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
    ldr r0, =gLogicThink
    mov r1, #0
    bl _ZN11CLogicThink23resetWirelessMatchStateEi
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}

asm void CMainPlayScreenInit::init(void)
{
    stmfd sp!, {r3, r4, r5, r6, lr}
    sub sp, sp, #4
    ldr r1, =g3DDevice
    mov r5, r0
    mov r4, #1
    ldr r0, [r1]
    mov r1, r4
    bl _ZN9C3DDevice14setEdgeMarkingEi
    mov r0, r5
    bl _ZN19CMainPlayScreenBase20resetScoreboardStateEv
    mov r0, r5
    bl _ZN19CMainPlayScreenBase15resetTimerStateEv
    ldr r1, =gPlayHudVisible
    ldr r3, =gPlayFrameCount
    mov r12, #0
    ldr r2, =gPlayEventCount
    ldr r0, =gPlayHudPos0
    mov r6, #0xe8
    str r12, [r3]
    str r12, [r2]
    strb r4, [r1]
    strh r6, [r0]
    ldr r1, =gPlayHudPos1
    strh r12, [r0, #2]
    strh r6, [r1]
    mov r2, #0x18
    ldr r0, =gPlayHudPos2
    strh r2, [r1, #2]
    strh r6, [r0]
    mov r2, #0x30
    ldr r1, =gLogicThink
    strh r2, [r0, #2]
    ldr r0, =gGameData
    ldrb r2, [r1, #0x890]
    ldrb r1, [r0, #0x1b]
    ldr r0, =gPlayCameraMode
    str r2, [r0]
    cmp r1, #0
    bne _clamp_cam
    bl _Z16IsLocalLinkMatchv
    cmp r0, #0
    beq _reset_state
_clamp_cam:
    ldr r0, =gPlayCameraMode
    ldr r1, [r0]
    cmp r1, #2
    moveq r1, #0
    streq r1, [r0]
_reset_state:
    ldr r2, =gPlayCounterValues
    mov r0, #0
    ldr r4, =gPlayActionTimer
    ldr r3, =gPlayEffectTimer
    ldr r1, =gPlayHudAlertFlag
    strh r0, [r2]
    str r0, [r4]
    str r0, [r3]
    strb r0, [r1]
    ldr lr, =gPlayActiveCutinId
    mvn r6, #0
    ldr r12, =gPlaySelectedUnitIdx
    strb r6, [lr]
    str r6, [r12]
    strh r0, [r2, #2]
    strh r0, [r2, #4]
    ldr r1, =gPlayMarkerTimer
    ldr r2, =gPlayStatusFlags
    str r0, [r1]
    strb r0, [r2, #3]
    strb r0, [r2, #2]
    strb r0, [r2, #1]
    ldr r12, =gGameData
    strb r0, [r2]
    ldr r1, =gPlayGoalTimers
    mov r3, #0x80000000
    str r3, [r1]
    str r0, [r12, #0x78]
    str r3, [r1, #4]
    str r3, [r1, #8]
    str r3, [r1, #0xc]
    str r0, [r12]
    ldr r1, =gWirelessUtil
    str r0, [r12, #4]
    ldr lr, [r1, #0x5c]
    strb r0, [r12, #0x8c]
    ldr r1, =gPlayEventState
    strb r0, [r12, #0x8f]
    ldr r2, =gPlayTeamBannerFlags
    strb r0, [r12, #0x98]
    str r0, [r1]
    strb r0, [r2]
    strb r0, [r12, #0x99]
    ldr r4, =gPlayHudAlpha
    mov r6, #1
    ldr r3, =gPlayHudEnabled
    ldr r1, =gWirelessUtil
    str r6, [r4]
    strb r6, [r3]
    cmp lr, #1
    movne r6, r0
    strb r0, [r2, #1]
    str r0, [r12, #0xbc]
    mov r0, r5
    strb r6, [r1, #0x64]
    bl _ZN19CMainPlayScreenInit14initMatchTeamsEv
    ldr r4, [r5, #4]
    mov r2, #0
    ldr r0, =gPlayLoader
    mov r3, r2
    mov r1, #1
    str r4, [sp]
    bl _ZN11CPlayLoader9startLoadEiiiP14CScreenManager
    add sp, sp, #4
    ldmfd sp!, {r3, r4, r5, r6, pc}
}
// clang-format on
#endif // NONMATCHING

void CMainPlayScreenInit::update(BOOL param1)
{
    (void)param1;
#ifdef ENABLE_HISSATSU_DEBUG
    if (HissatsuDebug::isActive()) {
        HissatsuDebug::onMenuUpdate(this->screenManager);
        return;
    }
#endif
    if (gPlayLoader.isLoading()) {
        return;
    }

    if (gGameData.isMultiPlayer != 0) {
        const char *archive = "pic2d/STSWic.SPF_";
        const char *file = "wmup_bg00.pac";
        gSceneParams.subBgArchive[0] = '\0';
        gSceneParams.subBgFile[0] = '\0';
        if (archive != NULL) {
            STD_CopyLString(gSceneParams.subBgArchive, archive, sizeof(gSceneParams.subBgArchive));
        }
        if (file != NULL) {
            STD_CopyLString(gSceneParams.subBgFile, file, sizeof(gSceneParams.subBgFile));
        }
        if (GetTeamPlayerCount(GetUserTeamIdx()) >= 2) {
            this->screenManager->setNextScenes(SCENE_MENU_WC_MEMBER, SCENE_MENU_WC_MEMBER);
        } else {
            GetTeamPlayerCount(GetOpponentTeamIdx());
            this->screenManager->setNextScenes(SCENE_MENU_WC_MEMBER, SCENE_PLAY_WC);
        }
    } else {
        this->screenManager->setNextScenes(SCENE_PLAY_SELECT_FIELD, SCENE_PLAY_SELECT_FIELD);
    }
}
