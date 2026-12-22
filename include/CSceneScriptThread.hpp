#pragma once

#include <nitro.h>

#include "CSceneScriptData.hpp"
#include "CUnitMan.hpp"
#include "movieplayer.hpp"

class CSceneDirection;
class CSceneScriptFileContext;
class CSceneScriptManager;
class CSceneScriptThread;

typedef union {
    s32 i;
    u32 u;
    fx32 fx;
    char *c;
    s32 *p;
    struct SScriptEvent *event;
} UScriptVariable;

typedef struct SScriptEvent {
    SScriptInstruction *inst;
    SScriptEvent *next;
    s8 unk8;
    s8 wait;
    s8 complete;
    s8 state;
    union {
        UScriptVariable variable[8];
        struct {
            SScriptInstruction *start;
            CSceneScriptThread *thread;
            s32 unk14;
            s32 fileIdx;
            s32 functionNo;
            s32 unk20;
            s32 unk24;
            s32 unk28;
        } call;
    };
} SScriptEvent;

class CSceneScriptThread
{
public:
    CSceneScriptThread();
    void init(CSceneScriptManager *manager);
    BOOL attach(int idx);
    void detach(void);
    BOOL evaluateCondition(SScriptInstruction *function, s32 *argv);
    void start(CSceneDirection *direction, SScriptInstruction *function, s32 *argv);
    s32 stop(void);
    void requestFastForward(void);
    void requestSkip(void);
    BOOL update(void);
    SScriptEvent *getEvents(void);
    int getEventCount(void);
    void setCurEvent(SScriptEvent *event);
    void setRunning(BOOL running);
    void *callocate(size_t size);
    void free(void *ptr);
    SScriptInstruction *next(SScriptInstruction *cur);
    void setFunctionArguments(SScriptInstruction *function, s32 *argv);
    SScriptEvent *findEventByNum(SScriptEvent *start, s32 num);
    SScriptEvent *findEventReverseByNum(SScriptEvent *start, s32 num);
    SScriptEvent *findPreviousEventByID(SScriptEvent *start, u16 id);
    SScriptEvent *evaluateArguments(SScriptEvent *event, UScriptVariable *argv);
    SScriptEvent *evaluateArgumentsClear(SScriptEvent *event, UScriptVariable *argv);
    void registerLabel(SScriptEvent *event);
    SScriptEvent *executeEvents(SScriptEvent *from, SScriptEvent *end);
    BOOL executeEvent(SScriptEvent *event, s32 *result);

    BOOL event_6xxx(SScriptEvent *event, s32 *result);
    BOOL event_3xxx(SScriptEvent *event, s32 *result);
    BOOL event_4xxx(SScriptEvent *event, s32 *result);
    BOOL event_7xxx(SScriptEvent *event, s32 *result);
    BOOL event_default(SScriptEvent *event, s32 *result);
    BOOL event_1xxx_2xxx(SScriptEvent *event, s32 *result);

    BOOL scriptGetTacticsUserSide(SScriptEvent *event, s32 *result);
    BOOL scriptIsDefenseTactics(SScriptEvent *event, s32 *result);
    BOOL scriptStartTacticsEvent(SScriptEvent *event, s32 *result);
    BOOL scriptEndTacticsEvent(SScriptEvent *event, s32 *result);
    BOOL scriptWaitMatchDialog(SScriptEvent *event, s32 *result);
    BOOL scriptSetEventCameraFlag(SScriptEvent *event, s32 *result);
    BOOL scriptIsEncountBothSpecial(SScriptEvent *event, s32 *result);
    BOOL scriptGetBallTeamShootFlag(SScriptEvent *event, s32 *result);
    BOOL scriptGetKeeperShootFlag(SScriptEvent *event, s32 *result);
    BOOL scriptIsPrevShootResult5(SScriptEvent *event, s32 *result);
    BOOL scriptGetAntiShootOutcome(SScriptEvent *event, s32 *result);
    BOOL scriptSetTeamTacticsState(SScriptEvent *event, s32 *result);
    BOOL scriptSetDirectionFlag(SScriptEvent *event, s32 *result);
    BOOL scriptSetEventUiFlag(SScriptEvent *event, s32 *result);

    BOOL scriptCondEncountResult(SScriptEvent *event, s32 *result);
    BOOL scriptCondEncountWinnerSide(SScriptEvent *event, s32 *result);
    BOOL scriptCondEncountUnitSide(SScriptEvent *event, s32 *result);
    BOOL scriptCondEncountCmdUsed(SScriptEvent *event, s32 *result);
    BOOL scriptCondEncountTypeMatch(SScriptEvent *event, s32 *result);
    BOOL scriptCondEncountCmdType(SScriptEvent *event, s32 *result);
    BOOL scriptCondTacticsActiveA(SScriptEvent *event, s32 *result);
    BOOL scriptCondTacticsActiveB(SScriptEvent *event, s32 *result);
    BOOL scriptCondUserScoreCheck(SScriptEvent *event, s32 *result);
    BOOL scriptCondBallZoneCheck(SScriptEvent *event, s32 *result);
    BOOL scriptCondUnitStaminaCheck(SScriptEvent *event, s32 *result);
    BOOL scriptCondTeamControlCheck(SScriptEvent *event, s32 *result);

    BOOL scriptCondShootRecordActive(SScriptEvent *event, s32 *result);
    BOOL scriptCondBallOwnerUnitNo(SScriptEvent *event, s32 *result);
    BOOL scriptCondShootResultA(SScriptEvent *event, s32 *result);
    BOOL scriptCondShootResultB(SScriptEvent *event, s32 *result);
    BOOL scriptCmdCheckBallHolderTeam(SScriptEvent *event, s32 *result);
    BOOL scriptCmdSetTacticsUiHidden(SScriptEvent *event, s32 *result);
    BOOL scriptCmdCameraZoomA(SScriptEvent *event, s32 *result);
    BOOL scriptCmdCameraZoomB(SScriptEvent *event, s32 *result);
    BOOL scriptCmdCameraShake(SScriptEvent *event, s32 *result);
    BOOL scriptCmdCameraReset(SScriptEvent *event, s32 *result);
    BOOL scriptCmdSetMatchSlowMo(SScriptEvent *event, s32 *result);
    BOOL scriptCmdCameraTargetA(SScriptEvent *event, s32 *result);
    BOOL scriptCmdCameraTargetC(SScriptEvent *event, s32 *result);
    BOOL scriptCmdCameraTargetD(SScriptEvent *event, s32 *result);
    BOOL scriptCmdCameraPanA(SScriptEvent *event, s32 *result);
    BOOL scriptCmdCameraPanB(SScriptEvent *event, s32 *result);
    BOOL scriptCmdCameraPanC(SScriptEvent *event, s32 *result);
    BOOL scriptCmdCameraPanD(SScriptEvent *event, s32 *result);
    BOOL scriptCmdCameraPanE(SScriptEvent *event, s32 *result);
    BOOL scriptCmdCheckEncountEvent(SScriptEvent *event, s32 *result);
    BOOL scriptCmdClearFieldEffects(SScriptEvent *event, s32 *result);
    BOOL scriptCmdGiveBallToUnit(SScriptEvent *event, s32 *result);
    BOOL scriptCondSetPieceStateA(SScriptEvent *event, s32 *result);
    BOOL scriptCondSetPieceStateC(SScriptEvent *event, s32 *result);
    BOOL scriptCondSetPieceStateB(SScriptEvent *event, s32 *result);
    BOOL scriptCondMatchPlayState(SScriptEvent *event, s32 *result);
    BOOL scriptCmdSetFieldDisplayFlags(SScriptEvent *event, s32 *result);
    BOOL scriptCmdSetFieldSpriteFlag(SScriptEvent *event, s32 *result);
    BOOL scriptCondMatchRuleFlag(SScriptEvent *event, s32 *result);
    BOOL scriptCmdSetMatchFlag3B4(SScriptEvent *event, s32 *result);
    BOOL scriptCmdSetMatchFlag3B6(SScriptEvent *event, s32 *result);
    BOOL scriptCondActiveTacticsTeam(SScriptEvent *event, s32 *result);

    BOOL scriptRecruitUnit(SScriptEvent *event, s32 *result);
    BOOL scriptDismissUnit(SScriptEvent *event, s32 *result);
    BOOL scriptResetWirelessMatch(SScriptEvent *event, s32 *result);
    BOOL scriptAddItem(SScriptEvent *event, s32 *result);
    BOOL scriptSetFieldUsableWc(SScriptEvent *event, s32 *result);
    BOOL scriptSetBinderTeamOpen(SScriptEvent *event, s32 *result);
    BOOL scriptGetUnitTeamSide(SScriptEvent *event, s32 *result);
    BOOL scriptGetTeamUnitNo(SScriptEvent *event, s32 *result);
    BOOL scriptGetUnitRosterPosition(SScriptEvent *event, s32 *result);
    BOOL scriptSetUnitRosterPosition(SScriptEvent *event, s32 *result);
    BOOL scriptGetUnitSpCmdLevel(SScriptEvent *event, s32 *result);
    BOOL scriptCheckComboCommand(SScriptEvent *event, s32 *result);
    BOOL scriptLearnSpCmd(SScriptEvent *event, s32 *result);
    BOOL scriptGetUnitCommand(SScriptEvent *event, s32 *result);
    BOOL scriptGetUnitSpCmdGrade(SScriptEvent *event, s32 *result);
    BOOL scriptGetEventUnitTeamNo(SScriptEvent *event, s32 *result);
    BOOL scriptGetTeamUnitNoBySide(SScriptEvent *event, s32 *result);
    BOOL scriptGetMotionSequenceFrames(SScriptEvent *event, s32 *result);
    BOOL scriptOverrideMatchSettings(SScriptEvent *event, s32 *result);
    BOOL scriptGetTeamMatchId(SScriptEvent *event, s32 *result);
    BOOL scriptGetWorldProgress(SScriptEvent *event, s32 *result);
    BOOL scriptSetCaptionText(SScriptEvent *event, s32 *result);
    BOOL scriptGetMatchEndRule(SScriptEvent *event, s32 *result);
    BOOL scriptCountTeamFieldUnits(SScriptEvent *event, s32 *result);
    BOOL scriptAdjustStaminaPercent(SScriptEvent *event, s32 *result);
    BOOL scriptAdjustTpPercent(SScriptEvent *event, s32 *result);
    BOOL scriptSetSpCmdActive(SScriptEvent *event, s32 *result);
    BOOL scriptStartShootBattlePk(SScriptEvent *event, s32 *result);
    BOOL scriptSetBinderSchoolOpen(SScriptEvent *event, s32 *result);
    BOOL scriptApplyDungeonGame(SScriptEvent *event, s32 *result);
    BOOL scriptStartShootBattleEvent(SScriptEvent *event, s32 *result);
    BOOL scriptCountShootBattleResult(SScriptEvent *event, s32 *result);
    BOOL scriptSetUnitLockFlag2(SScriptEvent *event, s32 *result);
    BOOL scriptSetUnitLockFlag40(SScriptEvent *event, s32 *result);
    BOOL scriptSetUnitLockFlag80(SScriptEvent *event, s32 *result);
    BOOL scriptSetUnitLockFlag100(SScriptEvent *event, s32 *result);
    BOOL scriptSetUnitLockFlag200(SScriptEvent *event, s32 *result);
    BOOL scriptSetUnitLockFlag1(SScriptEvent *event, s32 *result);
    BOOL scriptSetUnitLockFlag400(SScriptEvent *event, s32 *result);
    BOOL scriptSetUnitLockFlag800(SScriptEvent *event, s32 *result);
    BOOL scriptSetUnitLockFlag1000(SScriptEvent *event, s32 *result);
    BOOL scriptSetUnitLockFlag20(SScriptEvent *event, s32 *result);
    BOOL scriptRefreshFieldUnits(SScriptEvent *event, s32 *result);
    BOOL scriptSetTeamCaptain(SScriptEvent *event, s32 *result);
    BOOL evaluateExpressionArguments(SScriptEvent *event, UScriptVariable *argv);
    BOOL scriptAssignVariable(SScriptEvent *event, s32 *result);
    BOOL scriptLogicalNot(SScriptEvent *event, s32 *result);
    BOOL scriptCompareEqual(SScriptEvent *event, s32 *result);
    BOOL scriptCompareNotEqual(SScriptEvent *event, s32 *result);
    BOOL scriptCompareLess(SScriptEvent *event, s32 *result);
    BOOL scriptCompareLessEqual(SScriptEvent *event, s32 *result);
    BOOL scriptCompareGreater(SScriptEvent *event, s32 *result);
    BOOL scriptCompareGreaterEqual(SScriptEvent *event, s32 *result);
    BOOL scriptAdd(SScriptEvent *event, s32 *result);
    BOOL scriptSubtract(SScriptEvent *event, s32 *result);
    BOOL scriptMultiply(SScriptEvent *event, s32 *result);
    BOOL scriptDivide(SScriptEvent *event, s32 *result);
    BOOL scriptModulo(SScriptEvent *event, s32 *result);
    BOOL scriptBitOr(SScriptEvent *event, s32 *result);
    BOOL scriptBitAnd(SScriptEvent *event, s32 *result);
    BOOL scriptRandomRange(SScriptEvent *event, s32 *result);
    BOOL scriptStringEqual(SScriptEvent *event, s32 *result);
    BOOL scriptIntToFx32(SScriptEvent *event, s32 *result);
    BOOL scriptFx32ToInt(SScriptEvent *event, s32 *result);
    BOOL event_3xxx_extra(SScriptEvent *event, s32 *result);
    BOOL event_4xxx_extra(SScriptEvent *event, s32 *result);
    BOOL scriptActivateUtilLogic(SScriptEvent *event, s32 *result);
    BOOL scriptUnloadScriptSlot10(SScriptEvent *event, s32 *result);
    BOOL scriptUnloadScriptSlot9(SScriptEvent *event, s32 *result);
    BOOL scriptPlayMatchResultJingle(SScriptEvent *event, s32 *result);
    BOOL scriptWaitCharModelsReady(SScriptEvent *event, s32 *result);
    BOOL scriptIsUserTeamFullyRecovered(SScriptEvent *event, s32 *result);
    BOOL scriptSetCurrentPractice(SScriptEvent *event, s32 *result);
    BOOL scriptUnlockPracticeRecord(SScriptEvent *event, s32 *result);
    BOOL scriptCountPracticeRecordCleared(SScriptEvent *event, s32 *result);
    BOOL scriptSetMatchField(SScriptEvent *event, s32 *result);
    BOOL scriptAddGuestUnit(SScriptEvent *event, s32 *result);
    BOOL scriptRemoveGuestUnit(SScriptEvent *event, s32 *result);
    BOOL scriptGetUnitTrainingCount(SScriptEvent *event, s32 *result);
    BOOL scriptGetScoutDataValue(SScriptEvent *event, s32 *result);
    BOOL scriptGetJinmyakuLevel(SScriptEvent *event, s32 *result);
    BOOL scriptGetRestPointValue(SScriptEvent *event, s32 *result);
    u16 readU16(u16 **cursor);

    int resolveActCode(int code)
    {
        if (code != 0) {
            return code;
        }
        return this->actCode;
    }

    BOOL scriptReleaseBall(SScriptEvent *event, s32 *result);
    BOOL scriptSetBallShadow(SScriptEvent *event, s32 *result);
    BOOL scriptSetBallShadowOffset(SScriptEvent *event, s32 *result);
    BOOL scriptSetBallPos(SScriptEvent *event, s32 *result);
    BOOL scriptLoadBallMotion(SScriptEvent *event, s32 *result);
    BOOL scriptPlayBallClip(SScriptEvent *event, s32 *result);
    BOOL scriptWaitBallClip(SScriptEvent *event, s32 *result);
    BOOL scriptLoadEffect(SScriptEvent *event, s32 *result);
    BOOL scriptReleaseEffect(SScriptEvent *event, s32 *result);
    BOOL scriptSetEffectPos(SScriptEvent *event, s32 *result);
    BOOL scriptSetEffectRot(SScriptEvent *event, s32 *result);
    BOOL scriptSetEffectScale(SScriptEvent *event, s32 *result);
    BOOL scriptPlayEffectClip(SScriptEvent *event, s32 *result);
    BOOL scriptWaitEffectClip(SScriptEvent *event, s32 *result);
    BOOL scriptSetEffectMode(SScriptEvent *event, s32 *result);
    BOOL scriptLoadSprite3D(SScriptEvent *event, s32 *result);
    BOOL scriptReleaseSprite3D(SScriptEvent *event, s32 *result);
    BOOL scriptSetSprite3DPos(SScriptEvent *event, s32 *result);
    BOOL scriptMoveSprite3D(SScriptEvent *event, s32 *result);
    BOOL scriptRotateSprite3D(SScriptEvent *event, s32 *result);
    BOOL scriptLoadMapObject(SScriptEvent *event, s32 *result);
    BOOL scriptReleaseMapObject(SScriptEvent *event, s32 *result);
    BOOL scriptSetMapObjectLayer(SScriptEvent *event, s32 *result);
    BOOL scriptSetMapObjectShadow(SScriptEvent *event, s32 *result);
    BOOL scriptSetMapObjectShadowOffset(SScriptEvent *event, s32 *result);
    BOOL scriptSetMapObjectPos(SScriptEvent *event, s32 *result);
    BOOL scriptSetMapObjectRot(SScriptEvent *event, s32 *result);
    BOOL scriptLoadMapObjectMotion(SScriptEvent *event, s32 *result);
    BOOL scriptPlayMapObjectClip(SScriptEvent *event, s32 *result);
    BOOL scriptWaitMapObjectClip(SScriptEvent *event, s32 *result);
    BOOL scriptLoadItemMapObject(SScriptEvent *event, s32 *result);
    BOOL scriptPlaceMapObject(SScriptEvent *event, s32 *result);
    BOOL scriptSetMapObjectScale(SScriptEvent *event, s32 *result);
    BOOL scriptMoveCameraPos(SScriptEvent *event, s32 *result);
    BOOL scriptMoveCameraTarget(SScriptEvent *event, s32 *result);
    BOOL scriptRotateCamera(SScriptEvent *event, s32 *result);
    BOOL scriptRotateCameraYaw(SScriptEvent *event, s32 *result);
    BOOL scriptSetCameraDistance(SScriptEvent *event, s32 *result);
    BOOL scriptMoveCameraTargetTo(SScriptEvent *event, s32 *result);
    BOOL scriptRestoreCamera(SScriptEvent *event, s32 *result);
    BOOL scriptLoadMagicCamera(SScriptEvent *event, s32 *result);
    BOOL scriptPlayMagicCameraClip(SScriptEvent *event, s32 *result);
    BOOL scriptWaitMagicCameraClip(SScriptEvent *event, s32 *result);
    BOOL scriptResetFieldUnitsToIdle(SScriptEvent *event, s32 *result);
    BOOL scriptBeginCutscene(SScriptEvent *event, s32 *result);
    BOOL scriptEndCutscene(SScriptEvent *event, s32 *result);
    BOOL scriptSetStageAtBall(SScriptEvent *event, s32 *result);
    BOOL scriptMoveStage(SScriptEvent *event, s32 *result);
    BOOL scriptSetStageDir(SScriptEvent *event, s32 *result);
    BOOL scriptQueueGameMode(SScriptEvent *event, s32 *result);
    BOOL scriptApplyMatchRecord(SScriptEvent *event, s32 *result);

    CSceneDirection *direction;
    CSceneScriptManager *manager;
    CSceneScriptFileContext *fileContext;
    SScriptInstruction *bodyStart;
    s32 localVariables[64];
    SScriptEvent *curEvent;
    SScriptEvent *labels[8];
    SScriptEvent *events;
    int eventCount;
    s32 actCode;
    int fileIdx;
    int functionNo;
    BOOL running;
    BOOL fastForward;
    BOOL skip;
    u32 unk154;
    BOOL skipLocked;
    BOOL runWhileSkipping;
    int argc;
    s32 returnValue;
    u32 elapsedTime;
    u32 unk16C;
    u8 unk170[0x8];
    u32 deltaTime;
    int labelCount;
    u32 unk180;
    SScriptEvent *blockEnd;
    s32 loopCount;
    u8 unk18C[0x68]; // st_unit_base?
    st_unit_base unitbase;
    SMovieInfo movieInfo;
    u32 unk290;
    CUnitMan unitMan;
};

int GetScriptUnitRefA(void *thread, int unit);
int GetScriptUnitRefB(void *thread, int unitNo);
u8 *FindActiveUnitByScriptArg(void *thread, int unitNo);
