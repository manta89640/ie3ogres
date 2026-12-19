#pragma once

// clang-format off
#include <nitro.h>
// clang-format on

typedef enum {
    ELEMENT_NONE = 0,
    ELEMENT_WIND = 1,
    ELEMENT_WOOD = 2,
    ELEMENT_FIRE = 3,
    ELEMENT_EARTH = 4,
} UnitElement;

struct FieldPos;
struct FieldRect;
struct SUnitFieldPresence;
struct Unit;
class CThinkManager;
struct SThinkActionData;
struct SCommandInfo;
struct STeamRoster;

struct BallState;

class CMatchCollisionHelper
{
public:
    CMatchCollisionHelper();
    virtual ~CMatchCollisionHelper();

    u32 helperFieldA;
    u32 helperFieldB;
};

extern CMatchCollisionHelper *gMatchCollisionHelper;

class CBallPhysics
{
public:
    virtual ~CBallPhysics();
    virtual BOOL checkPostCollision(BallState *ball, fx32 *ioX, fx32 *ioY, u16 *outAngle);
    virtual int checkWallCollision(BallState *ball, fx32 *ioX, fx32 *ioY, u16 *outAngle, int arg5, u8 arg6);
    virtual void vfunc10(BallState *ball, int zoneIdx, int arg3);
    virtual void vfunc14(BallState *ball);
    virtual void updateFrame(BallState *ball, fx32 arg2, fx32 arg3, BOOL stoppedOrEvent, BOOL arg5);
    virtual void stepFlight(BallState *ball);
    virtual void syncRenderPos(BallState *ball);
    virtual void resetState(BallState *ball);
    virtual void vfunc28(void);
    virtual BOOL checkBound(BallState *ball, fx32 arg2, fx32 arg3, void *arg4);

    fx32 getStepLength(void);
};

struct STacticsState {
    u8 tacticsId;
    u8 stateReserved;
    u8 teamIdx;
    u8 activeFlag;
    u8 stateFlags;

    int getTeamIdx(void);
};

struct SFormationSlot {
    u8 isActive;
    u8 slotHeader[7];
    fx32 posX;
    fx32 posY;
    fx32 kickoffDefensePos[2];
    fx32 offensePos[2];
    fx32 defensePos[2];
    fx32 cornerOffenseLeft[2];
    fx32 cornerOffenseRight[2];
    fx32 cornerDefenseLeft[2];
    fx32 cornerDefenseRight[2];
    fx32 pkOffensePos[2];
    fx32 pkDefensePos[2];
    fx32 offensePosAlt1[2];
    fx32 defensePosAlt1[2];
    fx32 offensePosAlt2[2];
    fx32 defensePosAlt2[2];
    u8 slotTail[0x10];

    BOOL isSlotActive(void) const
    {
        return this->isActive != 0;
    }
};

struct SBallEvent {
    u8 eventHeader[0x1C];
    s16 holderUnitIdx;
};

struct SCommandCostArg {
    s16 cmdId;
    s16 paramA;
    s16 paramB;
    s8 staminaModifier;
    u8 reserved;
};

struct EncountRecord {
    s16 attackerCmd;
    s16 defenderCmd;
    s8 attackerIds[3];
    s8 defenderIds[3];
    u8 attackerAnimRoles[3];
    u8 defenderAnimRoles[3];
    u8 attackerFlag;
    u8 defenderFlag;
    u8 encountFlags;
    u8 attackerPowerLo;
    u8 defenderPowerLo;
    u8 resultType;
    u8 resultPad;
    u8 powerHiBits;

    void setRandomResultPowers(int resultType);
    int getAttackerIdx(void);
    int getDefenderIdx(void);
    int getAttackerPower(void);
    int getDefenderPower(void);
    BOOL matchesResultSide(int side);
    BOOL isAttackerSpecial(void) const { return (encountFlags & 1) != 0; }
    BOOL isDefenderSpecial(void) const { return (encountFlags & 2) != 0; }
    BOOL isFinished(void) const { return (encountFlags & 0x80) != 0; }
    BOOL canUseSpecial(void) const { return (encountFlags & 8) == 0; }
};

struct ShootRecord {
    u8 shotInfo[8];
    s16 shooterCmd;
    s16 keeperCmd;
    s8 shooterIdx;
    s8 keeperIdx;
    u8 recordParam;
    u8 shootFlags;
    u8 chainFlags;
    u8 chainStep;
    u8 shootMode;
    u8 keeperDir;
    u8 extraPad;
    u8 shooterPowerLo;
    u8 keeperPowerLo;
    u8 powerHiBits;

    BOOL isSpecialShoot502(void);
    BOOL isFirstShootStep(void);
    int getShooterPower(void);
    int getKeeperPower(void);
    void setShooterPower(int power);
    void setKeeperPower(int power);
};

struct AntiShootRecord {
    u8 eventInfo[0x20];
    s8 shooterIdx;
    s16 shooterSkill;
    s8 blockerIdx;
    s16 blockerSkill;
    s8 keeperIdx;
    u8 resultFlagsLo : 4;
    u8 resultType : 4;
    s16 fieldX;
    s16 fieldZ;
    u8 blockerDuel;
    u8 keeperDuel;
};

struct MatchEventSyncRecord {
    u32 eventFlags;
    s16 eventParam;
    u8 eventType;
};

struct SPkState {
    int score[2];
    int round;
    int kickResult[2];
    int reserved;
};

class CUtilGame
{
public:
    CUtilGame();
    virtual ~CUtilGame();

    bool FUN_ov132_02148398(void);
    EncountRecord *allocEncountRecord(void);
    EncountRecord *getCurrentEncountRecord(void);
    int getActiveEncountAttackerIdx(void);
    int getActiveEncountDefenderIdx(void);
    void createForcedEncountResult(s8 attackerIdx, s8 defenderIdx, u8 resultType);
    BOOL rollDummyEncountCheck(SCommandInfo *cmdInfo);
    BOOL areUnitsFacingEachOther(int unitIdxA, int unitIdxB);
    void applyEncountCommandCosts(EncountRecord *rec);
    void resolveEncountBattle(BOOL isSpecialCutscene);
    void launchLooseBallOnEncountDeflect(Unit *unit, EncountRecord *rec);
    void selectCpuEncountCommand(int teamIdx, int *outCmdId);
    int calcEncountBattleOutcome(EncountRecord *rec, Unit *attacker, Unit *defender, SCommandInfo *atkCmd, SCommandInfo *defCmd);
    int executeEncountBattle(int homeCmdId, int unused, int awayCmdId);
    int getBasicCommands(Unit *unit, int mode, BOOL isDefense, BOOL allowSpecial, int *outCmds);
    BOOL canUnitUseCommand(Unit *unit, Unit *opponent, int cmdId, int mode, BOOL isDefense, BOOL isFever, int *outFailReason, BOOL restrictLongShoot);
    BOOL isUnitInLongShootRange(Unit *unit, fx32 x, fx32 y);
    BOOL findBestPassTarget(Unit *unit, FieldPos *outPos, int *outUnitIdx, u16 *unitIds, int count, u32 flags);
    BOOL findFreeTeammatePos(Unit *unit, FieldPos *outPos, int *outUnitIdx, u32 flags);
    BOOL findFreeOpponentPos(Unit *unit, FieldPos *outPos, int *outUnitIdx);
    int evalClearDirectionScore(Unit *unit, u16 angle);
    BOOL findBestClearDirectionPos(Unit *unit, FieldPos *outPos, int unusedMode, fx32 dist);
    void lerpFieldPosPercent(FieldPos *out, FieldPos *from, FieldPos *to, int percent);
    void offsetPosByAngle(FieldPos *origin, u16 angle, fx32 dist, FieldPos *out);
    BOOL canUnitShootToTarget(Unit *unit, fx32 x, fx32 y, fx32 targetX, fx32 targetY, BOOL ignoreRange);
    BOOL canUnitInterceptGoalShot(Unit *unit, fx32 targetX, fx32 targetY);
    BOOL offsetPosBehindAngle(FieldPos *origin, u16 angle, fx32 dist, FieldPos *out);
    fx32 calcBallLandingPos(BallState *ball, FieldPos *outPos);
    fx32 calcBallFlightRange(fx32 speed, u16 elevAngle, fx32 zDelta, u8 pickMax);
    fx32 calcMaxBallRange(fx32 speed);
    fx32 calcPassErrorRadius(Unit *unit, fx32 dist, int groundType);
    FieldPos *getGoalkeeperFieldPos(int teamIdx);
    BOOL isCoordInGoalArea(fx32 x, fx32 y, int sideIdx);
    BOOL isAwayClearAllowed(void);
    void setUnitThinkTarget(Unit *unit, int action, int paramA, int paramB, int paramC, int paramD);
    void resetUnitThinkAction(Unit *unit, BOOL flag);
    void applyShootStunToUnits(Unit *shooter, int groundType);
    void triggerActionFlagUnits(u16 actionMask, u32 filterFlags, Unit *refUnit);
    BOOL isSetPieceBallZone(int zoneIdx);
    fx32 getTeamOffsideLineYCached(int sideIdx, fx32 offset, BOOL forceRecalc);
    BOOL clampStepTowardTarget(fx32 fromX, fx32 fromZ, fx32 toX, fx32 toZ, fx32 maxDist, FieldPos *outPos);
    int getUnitDistanceRankToPos(Unit *unit, fx32 x, fx32 y, u32 filterFlags);
    BOOL comparePassCandidateScore(int sideIdx, const void *candA, const void *candB, FieldPos *ballPos);
    void getForwardPosFromBall(Unit *unit, fx32 dist, FieldPos *outPos);
    void getRandomForwardPosFromBall(Unit *unit, fx32 dist, FieldPos *outPos);
    BOOL findThroughPassTargetPos(Unit *unit, FieldPos *outPos, u32 flags, int *outUnitIdx);
    int evalPassTargetScore(Unit *passer, u32 flags, Unit *receiver, FieldPos *bestPos, fx32 dist, fx32 bestDist);
    BOOL calcBallInterceptPoint(Unit *unit, BallState *ball, FieldPos *outPos, BOOL arg4);
    BOOL assignBallInterceptThink(Unit *unit, BallState *ball);
    void updateUnitSetPieceMotion(Unit *unit);
    u16 getAngleToBall(fx32 x, fx32 y);
    u8 getDirToBall(fx32 x, fx32 y);
    void faceUnitTowardOpponentGoal(Unit *unit);
    BOOL stepUnitTowardCoord(Unit *unit, FieldPos *outPos, int *outDir, fx32 fromX, fx32 fromY, fx32 toX, fx32 toY);
    void updateUnitWaypointArrival(Unit *unit);
    void updateUnitThinkMovement(Unit *unit);
    void updateUnitBallPossessionThink(Unit *unit);
    void assignUnitLooseBallChase(Unit *unit);
    void updateGoalkeeperThink(Unit *unit);
    void updatePkIdleUnitThink(Unit *unit);
    void updateThrowInUnitThink(Unit *unit);
    void updateKickoffIdleUnitThink(Unit *unit);
    void updateDirectFreeKickUnitThink(Unit *unit);
    void updateFreeKickTakerThink(Unit *unit);
    void updateCornerKickTakerThink(Unit *unit);
    void updateGoalKickTakerThink(Unit *unit);
    void release(void);
    BOOL hasThinkManager(void);
    int getUnitKickAccuracy(Unit *unit);
    void resetBallAndUnitsForSetPiece(Unit *unit, int zoneIdx, BOOL flag);
    void setBallHolderForSetPiece(Unit *unit, int zoneIdx, BOOL flag);
    void setupSetPieceBallPos(Unit *unit, int zoneIdx);
    void assignPassInterceptors(Unit *passer, BallState *ball);
    void resetUnitAfterEncount(Unit *unit);
    void clearAllUnitTargets(void);
    void clearAllUnitFieldFlags(void);
    void onSetPieceBallActivated(void);
    BOOL isUnitCollidingWithAny(Unit *unit);
    BOOL isShootActionState(int action);
    void resetAllUnitSprites(void);
    BOOL getUnitMoveTargetPos(Unit *unit, FieldPos *outPos);
    void applyUnitStunAndReleaseBall(u16 unitNo, int stunTime, BOOL setFlag);
    void setUnitFreezeTimer(Unit *unit, int freezeTime);
    BOOL calcActionDestination(Unit *unit, const SThinkActionData *actionData, FieldPos *outPos);
    int calcEncountSupportBonus(Unit *unit, int statType);
    int calcUnitBasePowerForType(Unit *unit, int powerType);
    int calcUnitTotalPower(Unit *unit, int powerType, int arg3);
    int getUnitEffectiveElement(Unit *unit);
    int calcElementMatchupBonus(Unit *unit, Unit *opponent, int powerType);
    int calcCommandPowerFinal(Unit *unit, const SCommandInfo *cmdInfo, int powerType, int mode, int context, Unit *opponent, int flags);
    int calcUnitKickStat(Unit *unit);
    int calcUnitSprintSpeedBonus(Unit *unit);
    u16 calcUnitTurnStepAngle(Unit *unit, u16 targetAngle);
    BOOL isUnitDribbleBoostActive(Unit *unit);
    int countTeamUnitsInRadius(fx32 x, fx32 y, fx32 radius, int teamIdx, Unit *refUnit, u32 filterFlags);
    BOOL shouldUnitChaseBall(int action);
    BOOL isReplayEventPlayable(int eventMode);
    BOOL isReplayPacketSkipped(const u8 *packet);
    int findNextReplayFrameIdx(int startOffset, BOOL skipEvents);
    u8 *getReplayBallPacket(int frameOffset, BOOL skipEvents);
    u8 *getReplayUnitPacket(int slotIdx, int frameOffset, BOOL skipEvents);
    int getEffectiveReplayOffset(void);
    u8 *getUnitFieldPosBySlot(int slotIdx, BOOL skipEvents);
    u8 *getUnitFieldPosByIdx(int unitIdx, BOOL skipEvents);
    void abortEventReplay(void);
    void startEventReplay(int frameCount, int savedState);
    u8 getReplayPacketPlayState(const u8 *packet);
    void stepEventReplay(void);
    BOOL isReplayPlayStateValid(int playState);
    void copyUnitPresenceToReplay(void *dst, Unit *unit);
    void recordReplayFrame(int playState, BOOL forceRecord);
    void snapshotEventPacket(u8 *dst, u8 playState);
    fx32 getUnitPassRange(Unit *unit);
    fx32 getHomePassRange(void);
    fx32 getAwayPassRange(void);
    BOOL isPosInPlayableBallArea(const FieldRect *rect, FieldPos *pos);
    int findNearestUnitToBall(void);
    int findNearestUnitToBallPos(BallState *ball, fx32 *ioBestDist);
    void markOpponentBallTouch(Unit *unitA, Unit *unitB, BallState *ball);
    void updateDribblingBallPos(Unit *unit);
    void updateDribblingBallPosIfMoving(Unit *unit);
    void resumeShootAfterDeflect(Unit *unit);
    BOOL isBallGroundTypeCatchable(u8 groundFlag);
    fx32 calcApproxDist(fx32 dx, fx32 dy);
    void syncBallRenderPos(BallState *ball);
    void onUnitReceiveBall(Unit *unit);
    void checkEncountTrigger(void);
    void resetBallPhysicsState(BallState *ball);
    void calcBallNextStepPos(BallState *ball, fx32 *outX, fx32 *outY);
    void stepBallFlightPhysics(BallState *ball);
    void updateBallPhysicsFrame(BallState *ball, fx32 arg2, fx32 arg3, u8 arg4, u8 arg5);
    BOOL checkBallPhysicsBound(BallState *ball, fx32 arg2, fx32 arg3, void *arg4);
    void handleBallWallCollision(BallState *ball, fx32 *ioX, fx32 *ioY, int arg4, u8 arg5, u8 arg6);
    void handleBallPostCollision(BallState *ball, fx32 *ioX, fx32 *ioY, u8 skipCheck);
    void handleBallGoalLineBounce(BallState *ball, fx32 *ioX, fx32 *ioY, int sideIdx);
    BOOL isBallBounceableGround(int groundFlag);
    void setShootTargetPos(fx32 x, fx32 y);
    void setUnitOffensePos(int idx, fx32 x, fx32 y);
    void setUnitDefensePos(int idx, fx32 x, fx32 y);
    BOOL isBallPassGroundType(int groundFlag);
    BOOL isBallDribbleOrPassGround(int groundFlag);
    BOOL isBallSpecialShootGround(int groundFlag);
    BOOL isBallClearOrThrowGround(int groundFlag);
    BOOL isBallCornerKickGround(int groundFlag);
    void finalizeBallPhysicsStep(BallState *ball);
    BOOL isBallAboveHeadHeight(fx32 height);
    void updateBallArcState(BallState *ball, int arg2);
    void setTeamLastKickPos(Unit *unit, fx32 x, fx32 y);
    void setPassTargetState(int unitIdx, fx32 x, fx32 y, int arg4, u8 arg5, u8 arg6);
    void clearPassTargetState(void);
    fx32 *getUnitOffensePosPtr(int idx);
    fx32 *getUnitDefensePosPtr(int idx);
    void updateBallMain(void);
    void updateFreeBallFlight(void);
    void updateSimpleBallFlight(void);
    void checkBallOrEncountInteraction(void);
    void checkLooseBallPickup(void);
    BOOL isBallZonePkShoot(int zoneIdx);
    void setBallTrailVisible(BOOL visible);
    void updateBallGroundShadow(void);
    BOOL isSpecialShootAnimActive(void);
    void updateSpecialBallEffect(void);
    void calcPassInterceptPoint(void);
    void launchPassBall(void);
    void calcPassLaunchSpeedAndElev(fx32 dx, fx32 dy, int passArcType, fx32 *outSpeed, u16 *outElev, int arg6);
    BOOL checkBallGoalCross(fx32 x, fx32 y, fx32 z, FieldPos *prevPos, int arg5);
    BOOL handleBallGoalCross(BallState *ball, fx32 *ioX, fx32 *ioY, int sideIdx, int arg5);
    void launchClearBall(void);
    void launchThrowInBall(void);
    void launchCornerKickBall(void);
    void launchGoalKickBall(void);
    void setupShootRecordNow(Unit *shooter, Unit *keeper, ShootRecord *rec);
    fx32 calcBallLaunchSpeed(fx32 dx, fx32 dy, u16 elevAngle, fx32 startZ, int arg5, u8 arg6, int arg7);
    int getTeamOnPitchSide(int sideIdx);
    void onBallStopped(void);
    void setBallBounceFlag(int flag);
    int evaluateBallTrapResult(Unit *unit, int arg2);
    BOOL shouldPlayTrapMotion(int trapResult);
    void onBallTrapSuccess(Unit *unit);
    void onBallTrapLoose(Unit *unit, int arg2);
    BOOL isUnitExemptFromEncount(Unit *unit);
    BOOL isEncountCheckDisabled(void);
    BOOL hasAnyCommandInMode(Unit *unit, int mode, BOOL isDefense);
    BOOL hasAnyUsableCommand(Unit *unit, Unit *opponent, int mode, BOOL isDefense);
    u8 *allocCommandEventState(void);
    u8 *getCurrentCommandEventState(void);
    u8 *getActiveEventPacket(int idx);
    void startEncountBattle(int attackerIdx, int defenderIdx);
    BOOL isMatchStoppedOrEvent(void);
    int calcUnitCommandBasePower(Unit *unit, const SCommandInfo *cmdInfo, int powerType, int mode, int context, Unit *opponent, int flags);
    void updateUserEncountStreak(BOOL userWon);
    fx32 calcMaxBallSpeed(Unit *unit, int kickType);
    void launchBall(BallState *ball, Unit *unit, fx32 speed, u16 angle, u16 elevAngle, int kickType, int arg7, int arg8, int arg9);
    void onBallLaunched(Unit *unit, BallState *ball, int kickType, int zoneIdx);
    void onSpecialCommandResolved(int type, Unit *unit);
    ShootRecord *getCurrentShootRecord(void);
    AntiShootRecord *getCurrentAntiShootRecord(void);
    AntiShootRecord *getAntiShootRecordBefore(int count);
    BOOL hasElementAdvantage(int element, int opponentElement);
    BOOL isCutsceneActive(void);
    int getMatchActionTimer(void);
    BOOL hasActiveShootOrEvent(int teamIdx, int timer);
    void setEventCameraMode(BOOL enabled);
    void setEventUiMode(BOOL enabled);
    BOOL isEventPlaying(void);
    int getEventRecordCount(u8 eventType);
    MatchEventSyncRecord *getActiveEventRecord(void);
    void markEventSynced(BOOL synced);
    void initMatchState(void);
    void initFieldEntities(void);
    void initUnitModels(void);
    void setTeamUserControl(int teamIdx, BOOL isUser);
    void setTeamCpuControl(int teamIdx, BOOL isCpu);
    void initMultiPlayerTeams(void);
    AntiShootRecord *resetMatchSlot(void);
    void resetMatchRecords(void);
    void setMatchActive(BOOL active);
    void setMatchHudActive(BOOL active);
    void startMatchClock(void);
    void resetMatchEvents(void);
    void recordUserAppearances(void);
    void updateFieldUnits(BOOL force, BOOL paused);
    void cleanupMatch(void);
    void setFieldScroll(int x, int y);
    struct Unit *getTeamUnit(int teamIdx, int memberIdx);
    BOOL getPkState(SPkState *out);
    u8 getTeamScore(int teamIdx);
    int getGoalHistoryHead(int teamIdx);
    int getGoalHistoryCount(int teamIdx);
    BOOL isGoalHistoryDirty(void);
    int getFeverGaugeLevel(int teamIdx);

    void clearAllTargetPositions(void);
    void clearTeamTargetPositions(int teamIdx);
    BOOL setUnitTargetPos(Unit *unit, fx32 x, fx32 y);
    fx32 *getTeamOffenseFormPos(int teamIdx, SFormationSlot *slot);
    fx32 *getTeamDefenseFormPos(int teamIdx, SFormationSlot *slot);
    BOOL getUnitHomePosition(Unit *unit, FieldPos *outPos, BOOL ignoreOverride);
    SThinkActionData *getUnitThinkActionData(Unit *unit);
    int collectActiveMatchUnits(Unit *refUnit, u16 *outUnitIds, int maxCount, u32 filterFlags, BOOL stripFlags);
    int collectTeamRosterUnits(int teamIdx, u16 *outUnitIds, int maxCount, BOOL stripFlags, int sortMode);
    BOOL isEffectiveGoalkeeper(Unit *unit);
    BOOL isUnitInPenaltyArea(Unit *unit);
    BOOL isUnitMovingToTarget(Unit *unit);
    u8 getRelativeDirectionToPos(SUnitFieldPresence *fp, fx32 x, fx32 y);
    u16 getRelativeAngleFromDir(SUnitFieldPresence *fp, u16 angle);
    u16 getRelativeAngleToPos(SUnitFieldPresence *fp, fx32 x, fx32 y);
    u8 getRelativeDirectionToAction(SUnitFieldPresence *fp, const u8 *actionInfo);
    u16 getRelativeAngleToTarget(Unit *unit, fx32 x, fx32 y);
    BOOL isAngleClockwise(int baseAngle, int targetAngle);
    BOOL isTargetToRightOfUnit(Unit *unit, fx32 x, fx32 y);
    void rebuildThinkUnitTable(void);
    Unit *getThinkUnitBySlot(int slot);
    int countTeamFieldUnits(int teamIdx);
    int findThinkUnitSlot(Unit *unit);
    void sortUnitsByBallDistance(u8 *outSlots);
    Unit *getThinkTeamUnit(int teamIdx, int memberIdx);
    BOOL isUnitFilteredOut(Unit *unit, u32 filterFlags, Unit *refUnit);
    BOOL isEventUnitFilteredOut(Unit *unit, u32 filterFlags, Unit *refUnit, const SBallEvent *ballEvent);
    Unit *findTeamGoalkeeper(int teamIdx);
    void updateUnitLowStaminaFlag(Unit *unit);
    BOOL isUnitStaminaLow(Unit *unit);
    BOOL isUnitStaminaCritical(Unit *unit);
    fx32 getUnitMoveSpeed(Unit *unit);
    BOOL isUnitActionSpecial(Unit *unit);
    void stunUnitOnPitch(Unit *unit);
    BOOL isSameUnit(Unit *a, Unit *b);
    int countActiveTeamUnits(int teamIdx);
    void addUnitSkillFlags(Unit *unit, u32 flags);
    void addUnitsSkillFlags(Unit **units, int count, u32 flags);
    void clearUnitSkillFlags(Unit *unit);
    BOOL giveBallToUnitByNo(u16 unitNo);
    void setUnitFieldPos(Unit *unit, fx32 x, fx32 y);
    void setUnitFieldPosByNo(u16 unitNo, fx32 x, fx32 y);
    void setUnitFieldPosPercent(u16 unitNo, int xPct, int yPct);
    int getUnitFieldPosXPct(u16 unitNo);
    int getUnitFieldPosYPct(u16 unitNo);
    void separateEncounterUnits(u16 unitNoA, u16 unitNoB);
    BOOL setUnitActionParamByNo(u16 unitNo, int param);
    void assignUnitUniformNo(u16 unitNo, u8 uniformNo);
    BOOL isUnitDefender(Unit *unit);
    BOOL isUnitForward(Unit *unit);
    BOOL isUnitMidfielder(Unit *unit);
    int getUnitPositionGroup(Unit *unit);
    void consumeUnitStamina(int costType, Unit *unit, const void *arg);
    void consumeCommandStamina(Unit *unit, s16 cmdId, ...);

    void snapshotActiveRosterIds(void);
    BOOL isTeamKeeperRequired(int sideIdx);
    int getMaxTeamPlayers(int teamIdx);
    int getMinTeamPlayers(int teamIdx);
    int validateTeamRoster(int teamIdx);
    void resetSetPieceUnit(void);
    fx32 getMatchRuleTargetX(int teamIdx);
    fx32 getFieldCenterX(void);
    fx32 getFieldCenterY(void);
    fx32 getMatchRuleTargetY(int teamIdx);
    BOOL tryCpuAutoSubstitution(int teamIdx);
    BOOL checkCpuSubCondition(Unit *unit, Unit *outUnit, BOOL isIncoming);

    BOOL addSubstitutionPair(Unit *outUnit, Unit *inUnit);
    void clearSubstitutionQueue(void);
    BOOL hasPendingSubstitutions(void);
    int getPendingSubstitutionCount(void);
    Unit *getSubstitutionUnit(int idx, BOOL isIncoming);
    int getSubstitutionTeamIdx(void);
    BOOL saveTeamRosterSnapshot(int teamIdx);
    BOOL hasTeamRosterChanged(void);
    BOOL buildSubstitutionQueueFromDiff(void);

    BOOL selectCpuPkCommand(int teamIdx, int *outCmd, int *outDir);
    int resolvePkCommands(u16 homeCmd, u16 awayCmd, int homeDir, int awayDir);
    void calcPkTargetPos(Unit *keeper, FieldPos *outPos, int goalSide, int kickDir);
    void initPkShootout(void);
    BOOL prepareNextPkKick(void);
    void recordPkKickResultFromShoot(ShootRecord *shootRec);
    void recordPkKickResult(int result);
    BOOL getCurrentPkState(SPkState *outState);
    int getPkKickerList(int teamIdx, u16 *outUnitIds, int maxCount);
    BOOL setPkKickerList(int teamIdx, const u16 *unitIds, int count);
    void setShootTeamFlag(int teamIdx, int flag);
    Unit *getPkGoalkeeper(int teamIdx);
    BOOL isPkKeeperGuaranteedSave(int teamIdx);
    void resetPkRoundState(int arg);
    void updatePkTurnState(void);
    BOOL isPkFinished(void);
    void setPkActiveTeam(int teamIdx);
    void setPkPhase(int phase);

    u8 getShootTeamFlag(int teamIdx);
    void setShootSelectedCmd(int teamIdx, int cmdId);
    int getShootSelectedCmd(int teamIdx);
    void selectCpuShootCommand(int teamIdx, int *outCmd);
    int applyShootCommands(u16 homeCmd, u16 awayCmd, u8 shootMode);
    ShootRecord *advanceShootChainRecord(ShootRecord *rec, u8 chainStep, u8 chainFlags);
    ShootRecord *allocShootRecord(void);
    AntiShootRecord *getActiveAntiShootRecord(void);
    void resetShootResult(void);
    void updateShootResult(const AntiShootRecord *rec);
    int getShootResult(void);
    void selectCpuAntiShootDecision(Unit *blocker);
    void selectCpuAntiShootCommand(int teamIdx, int *outCmd);
    int resolveAntiShootCommands(u16 homeCmd, u16 awayCmd);
    void selectCpuKeeperCommand(int teamIdx, int *outCmd);
    int applyKeeperCommand(u16 keeperCmd);
    void launchDeflectedShoot(AntiShootRecord *rec, Unit *unit, const SCommandInfo *cmdInfo, int deflectType);

    void assignBallToUnit(int unitIdx, int arg2, int arg3, int arg4, int arg5);
    void releaseBallFromUnit(Unit *unit, BOOL flag);
    BOOL isPosAheadOfUnit(Unit *unit, fx32 y);
    BOOL isAttackingUnit(Unit *unit);
    fx32 calcFieldDistance(void *posA, void *posB);
    BOOL isUnitInSkillZone(Unit *unit);
    BOOL calcFormationZonePos(int zoneIdx, int sideIdx, SFormationSlot *slot, int teamIdx, BOOL isGk, FieldPos *outPos);
    BOOL sampleBallTrajectoryArc(FieldPos *outPoints, int segments, BallState *ball, BOOL applyHeight);
    BOOL hasNoOpponentGoalkeeper(Unit *unit);

    STacticsState *getActiveTacticsState(void);
    STacticsState *allocTacticsState(void);
    void setMatchEventMode(int mode);
    void setTacticsUiHidden(BOOL hidden);
    void finishActiveTactics(void);
    void clearTeamTactics(int teamIdx, BOOL immediate);
    void startTeamTactics(int teamIdx, int tacticsId, BOOL immediate);
    void setEventReplayFlag(BOOL enabled);
    void setEventCameraFlag(u8 flag) { this->eventCameraFlag = flag; }

    void refreshTeamFormationSlots(int teamIdx);
    void updateFormationPositions(void);
    int getFormationSlotIdx(int teamIdx, int posIdx);
    int getUnitFormationSlotIdx(Unit *unit);
    SFormationSlot *getFormationSlot(int teamIdx, int posIdx);
    SFormationSlot *getUnitFormationSlot(Unit *unit);
    BOOL isValidCurrentSetPieceUnitPos(Unit *unit, fx32 x, fx32 y, fx32 *outX, fx32 *outY);
    BOOL isValidSetPieceUnitPos(Unit *unit, fx32 x, fx32 y, int zoneIdx, fx32 *outX, fx32 *outY);
    int checkSetPieceUnitPlacement(void);
    void refreshAllFormationSlots(void);
    void setupKickoffOrPkPositions(BOOL isRestart);
    void setupPkTeamPositions(int teamIdx);
    void clampPosInsetFromField(FieldPos *pos, fx32 margin);
    void faceUnitTowardBall(Unit *unit);
    void placeUnitBehindBall(Unit *unit, fx32 yOffset);
    Unit *placeNearestUnitBehindBall(int teamIdx, fx32 yOffset);
    Unit *placeCornerKickTaker(void);
    Unit *placeSetPieceTaker(int zoneIdx);
    void shiftPossessionTeamForward(int teamIdx);
    void shiftTeamTowardBallY(int teamIdx);
    void shiftTeamForThrowIn(int teamIdx);
    Unit *placeThrowInTaker(void);
    fx32 getSignedForwardOffset(int sideIdx, fx32 offset);
    Unit *findNearestUnitMatching(fx32 x, fx32 y, u32 filterFlags, int skipUnitIdx, int teamIdx, int arg6, int arg7);
    BOOL clampPosOutsidePenaltyArea(int sideIdx, SUnitFieldPresence *fp, FieldPos *outPos);
    fx32 getUnitOffsideLineY(Unit *unit, fx32 offset, BOOL recalc, BOOL includeBall);
    void resetPassTargetState(void);
    void resetMatchActionTimer(void);
    void resetSetPieceTimerState(void);
    void resetAllUnitTargets(void);
    void clearTeamStrategyFlag(int teamIdx, int slot);
    BOOL isTeamKeeperEnabled(int sideIdx);
    const FieldRect *getFieldAreaRect(int areaType);
    BOOL isInPenaltyAreaWithMargin(int sideIdx, SUnitFieldPresence *fp, int margin);
    fx32 calcExactCoordDist(fx32 x1, fx32 y1, fx32 x2, fx32 y2);
    Unit *getCurrentPkOrSetPieceKicker(int teamIdx);
    Unit *findNearestTeamOutfielder(int teamIdx, fx32 x, fx32 y);
    void pushOpponentsOutOfPenaltyArea(int teamIdx, int skipUnitIdx);
    void pushUnitsOutOfPenaltyArea(int teamIdx, int skipUnitIdx);
    void positionSetPieceDefenders(Unit *taker, fx32 minDist, int zoneIdx);
    BOOL calcWallSlotPos(int teamIdx, fx32 ballX, fx32 ballY, int slotIdx, FieldPos *outPos, int sideSign);
    BOOL isPosInPenaltyArea(int sideIdx, FieldPos *pos);
    BOOL isUnitNearPos(int skipUnitIdx, fx32 x, fx32 y);
    fx32 getGoalLineY(int sideIdx, fx32 offset);
    fx32 getGoalNetDepthY(int sideIdx, fx32 offset);
    int findNearestUnitsToPos(FieldPos *pos, int count, int *outUnitIds, fx32 *outDists, u32 filterFlags, Unit *refUnit);
    BOOL calcUnitRepulsionOffset(Unit *unit, int zoneIdx, FieldPos *outOffset);
    void finalizeSetPiecePositions(void);
    void assignKickoffTargetPositions(int zoneIdx);
    void adjustTeamSetPiecePositions(int zoneIdx, int teamIdx);
    BOOL resolveAllUnitOverlaps(int zoneIdx);
    void invalidateOffsideLines(void);
    fx32 getTeamOffsideLineY(int sideIdx, fx32 offset, BOOL recalc, BOOL includeBall);
    void refreshTeamFormationMetrics(void);
    fx32 calcApproxCoordDist(fx32 x1, fx32 y1, fx32 x2, fx32 y2);
    void syncKickoffTargetPositions(int zoneIdx);
    void applyTeamFormationJitter(int zoneIdx, int teamIdx);
    BOOL resolveUnitSeparations(int zoneIdx);

    void updateFormationLineups(void);
    void updateFieldOffsideLines(void);
    fx32 getOffsideLimitY(int sideIdx, fx32 offset, int arg3, int arg4);
    int getPossessionTeamIdx(void);
    Unit *findNearestSetPieceUnit(int teamIdx, fx32 x, fx32 y);
    fx32 calcPointDistance(fx32 x1, fx32 y1, fx32 x2, fx32 y2);
    BOOL canPlaceUnitAtPos(Unit *unit, fx32 x, fx32 y, int zoneIdx, int arg5, int arg6);
    BOOL calcUnitSeparationDelta(Unit *unit, int zoneIdx, FieldPos *outDelta);

    int getTeamPitchSide(int teamIdx);
    fx32 *getFieldAreaBounds(int areaType, int sideIdx);
    BOOL isZoneThrowInOrCorner(int zoneIdx);
    BOOL isZoneFreeKickOrGoalKick(int zoneIdx);
    void setupSetPieceUnits(int zoneIdx);
    BOOL isYCoordAheadOnSide(fx32 yA, fx32 yB, int sideIdx);
    BOOL checkUnitCollision(Unit *a, Unit *b, fx32 *outDist);
    void setUnitActionState(Unit *unit, int duration, int arg3, int arg4, int arg5);
    void stepUnitAlongPath(Unit *unit, FieldPos *outPos, int *outDir, int *outWaypointIdx);
    BOOL isBallChaseAction(const SThinkActionData *actionData);
    u16 turnAngleWithSpeedCost(int curAngle, int targetAngle, fx32 *ioSpeed);
    fx32 applyUnitTurnCost(Unit *unit, int targetAngle, fx32 speed);
    void setUnitMoveSpeed(Unit *unit, fx32 speed);
    fx32 updateUnitStrideSpeed(Unit *unit);
    BOOL hasBallTargetPos(BallState *ball);
    BOOL isUnitFacingNearBall(Unit *unit, u16 maxAngleDiff);
    fx32 calcUnitAccelStep(fx32 maxSpeed);
    fx32 calcAcceleratedUnitSpeed(Unit *unit);
    fx32 calcUnitMaxMoveSpeed(Unit *unit, BOOL forceSprint);
    BOOL isInPenaltyArea(int sideIdx, SUnitFieldPresence *fp);
    void swapUnitPositions(SUnitFieldPresence *a, SUnitFieldPresence *b);
    BOOL stopUnitMovement(Unit *unit);
    s8 getBallZoneIdx(void);
    s16 getMatchCalcParam(int idx);
    BOOL isTeamFeverActive(int teamIdx);
    u8 getTeamTacticsMode(int teamIdx);
    int getUnitEffectiveStat(int statType, Unit *unit);
    BOOL isMiniBattleActive(void);
    void calcShootTargetPos(Unit *unit, u32 flags, FieldPos *outPos);
    void launchShootBall(fx32 targetX, fx32 targetY, int shootType, int zoneIdx, int arg5, int arg6, int arg7);
    int collectAvailableCommands(Unit *unit, Unit *opponent, int mode, BOOL isDefense, int *outCmds, int maxCount);
    void updateCommandEventState(Unit *unit, int cmdId);
    int applyShootChainEffect(Unit *unit, const SCommandInfo *cmdInfo, int powerType, int mode, int context, Unit *opponent, int flags);
    u8 *getActiveRecordIndices(void);
    u8 *getEventPacketData(int idx);
    void setCommandPauseFlag(BOOL paused, BOOL setFlag);
    void setMatchPlayState(u8 state);
    void setUnitAngleAndDir(Unit *unit, u16 angle);
    void applyShootCommandBonus(Unit *unit, const SCommandInfo *cmdInfo);
    s16 getShootChainBonus(void);
    void addShootChainBonus(s16 delta);
    void finalizeAntiShootRecord(int arg1);
    void setTeamShootChainState(int teamIdx, int state);
    int getTeamShootChainState(int teamIdx);
    void stopAndFaceBall(Unit *unit);
    BOOL triggerShootChainCutscene(int unitNo, int param2, int param3, int param4, int param5);
    int calcCpuCommandRate(Unit *unit, int cmdCount);

private:
    int feverMaxFrames;
    int feverStageFrames;
    u8 headerDataA[0x60];
    fx32 shootTargetPos[2];
    fx32 setPieceSpotPos[2];
    u8 headerDataBa[0x28];
    fx32 teamLastKickPos[2][2];
    fx32 unitTargetPos[22][2];
    SPkState pkState;
    SPkState prevPkState;
    CBallPhysics *ballPhysics;
    CThinkManager *thinkManager;
    u8 midDataB1[0x02];
    s8 encountRecordIdx;
    s8 shootRecordIdx;
    u8 midDataB2[0x03];
    s8 antiShootRecordIdx;
    u8 cmdEventStateIdx;
    u8 midDataB3a1[0x0B];
    int actionTriggerCounter;
    u8 midDataB3a2a[0x04];
    int savedPlayState;
    int shootMissReason;
    int shootMissSubState;
    u8 midDataB3b1[0x04];
    void *matchEventBuf;
    u8 midDataB3b2[0x1C];
    int replayFrameCount;
    int replayWriteIdx;
    int replayReadOffset;
    void *recordBuf1F4;
    void *recordBuf1F8;
    void *recordBuf1FC;
    ShootRecord *shootRecords;
    EncountRecord *encountRecords;
    AntiShootRecord *antiShootRecords;
    void *recordBuf20C;
    u8 *cmdEventStates;
    u8 midDataB4a1a[0x64];
    fx32 passTargetPos[2];
    fx32 cachedOffsideLineY[2];
    u8 midDataB4a1b[0x10];
    u16 activeRosterIds[32];
    u8 midDataB4a2[0x10];
    u16 teamEncountWins[2];
    u16 pkKickerIds[22];
    u8 midDataB4b[0x04];
    int shootResult;
    u8 midDataB5a1[0x06];
    u8 minTeamPlayers[2];
    u8 pkStateResetFlag;
    u8 encountResolvedFlag;
    u8 replayAbortFlag;
    u8 midDataB5a2a;
    s8 passTargetUnitIdx;
    u8 passTargetType;
    u8 passTargetFlagA;
    u8 passTargetFlagB;
    u8 pkActiveFlag;
    u8 midDataB5a2b[0x03];
    s8 setPieceUnitIdx;
    u8 midDataB5a3a[0x10];
    u8 dribbleStep;
    u8 dribbleBlockedFlag;
    u8 midDataB5a3b[0x1B];
    u8 pkKickerCount;
    u8 pkKickerIdx;
    u8 midDataB5b[0x02];
    u8 matchRecordsDisabled;
    u8 keeperEncountBlocked;
    u8 midDataC[0x05];
    u8 ballControlFlag;
    u8 tailDataA1[0x06];
    u8 matchFlag374;
    u8 matchFlag375;
    u8 eventCameraFlag;
    u8 tailDataA2a[0x21];
    s16 matchTimer398;
    u8 tailDataA2b[0x0A];
    u8 shootTeamFlag[2];
    u8 shootTeamFlagPad[2];
    int shootSelectedCmd[2];
    int cpuAntiShootDecision;
    u8 tailDataB1[0x198];
    Unit *subOutUnits[5];
    Unit *subInUnits[5];
    s8 subPairCount;
    u8 subQueueFlag;
    u8 subPad[2];
    int subTeamIdx;
    u16 savedTeamRoster[16];
    u8 tailDataB2a[0x1C];
    int ballTouchCooldown;
    u8 tailDataB2b[0x08];
    int pkRoundTimer;
};

BOOL IsUserTeam(int teamIdx);
int GetUserTeamIdx(void);
int GetOpponentTeamIdx(void);
Unit *FindUnitByTeamAndPos(int teamIdx, int posIdx, int mode);
BOOL IsPosInFieldBounds(fx32 x, fx32 y);
extern SFormationSlot gFormationSlots[22];

int GetOppositePitchSide(int sideIdx);
BOOL IsFieldPositionIdx(int posIdx);
int GetOpponentTeamIdxByIdx(int teamIdx);
int GetOpponentPitchSide(Unit *unit);
int GetOpponentTeamIdx(Unit *unit);
const fx32 *GetTeamGoalBounds(int sideIdx);
BOOL IsWirelessMatchMode(void);
BOOL IsUnitOnHomeSideByIdx(int unitIdx);
BOOL IsTeamCpuControlled(int teamIdx);
void SetEncountAttackerPower(void *rec, int power);
void SetEncountDefenderPower(void *rec, int power);

void InvalidateFieldPos(void *pos);
BOOL IsFieldPosInvalid(const void *pos);
BOOL UnitHasWaypoints(const Unit *unit);
u8 AngleToDirection(u16 angle);
BOOL IsAngleWithinRange(u16 angleA, u16 angleB, u16 maxDiff);
BOOL IsCoordInFieldRect(fx32 x, fx32 y, const FieldRect *rect);
u16 CalcAngleBetweenPos(const void *from, const void *to);
BOOL AreUnitsSameTeam(Unit *a, Unit *b);
BOOL ClampPosToFieldBounds(fx32 *ioX, fx32 *ioY);
BOOL IsYInFieldBounds(fx32 y);
BOOL IsPointInFieldRect(const FieldRect *rect, fx32 x, fx32 y);
fx32 CalcMidpointFx32(fx32 a, fx32 b);
int GetUnitPitchSideByIdx(int unitIdx);
int GetUnitPitchSide(Unit *unit);
BOOL IsUnitUserControlled(Unit *unit);
BOOL IsTeamAttackingTop(int teamIdx);
void NotifyMatchBallEvent(int eventType);
BOOL IsPosInGoalNet(fx32 x, fx32 y, fx32 z);
u16 ReflectAngleHorizontal(u16 angle, int mode);
int AngleToDiagonalDirection(u16 angle);
fx32 SolveQuadraticFx32(fx32 a, fx32 b, fx32 c, BOOL pickPositive);
void ClampPosToInsetRect(FieldPos *pos, const FieldRect *rect, fx32 inset);
BOOL IsUnitBallHolder(Unit *unit);
extern FieldPos gPkSpotPos[2];

class CUtilLogic
{
public:
    CUtilLogic();
    ~CUtilLogic() {}

private:
    u8 logicData[0x38];
};

extern CUtilGame *gUtilGame;
extern CUtilLogic *gUtilLogic;
int GetMiniBattleRule(void);
