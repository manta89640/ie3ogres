// clang-format off
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
#include "random.hpp"
// clang-format on

extern u8 gPkDebugInput[];

extern "C" {
void _ZN4Unit9isOnFieldEv(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _ZN9CUtilGame16getGoalNetDepthYEil(void);
void _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_(void);
void _ZN9CUtilGame18getTeamOnPitchSideEi(void);
void _ZN9CUtilGame18isSetPieceBallZoneEi(void);
void _ZN9CUtilGame19getTeamOffsideLineYEilii(void);
void _ZN9CUtilGame20isPassCandidateValidEP4UnitS1_P8FieldPosmPi(void);
void _ZN9CUtilGame22canPassLineReachTargetEP4Unitlllm(void);
void _ZN9CUtilGame20calcDistBetweenUnitsEP4UnitS1_(void);
void _Z20IsAngleInSectorRangetttii(void);
void _ZN9CUtilGame21getUnitFieldPosBySlotEii(void);
void _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll(void);
void _ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll(void);
void _Z14GetPenaltyAreai(void);
void _Z14GetUnitTeamIdxP4Unit(void);
void _Z16AreUnitsSameTeamP4UnitS0_(void);
void _Z16GetUnitPitchSideP4Unit(void);
void _Z17GetTeamGoalBoundsi(void);
void _Z18FindActiveUnitByNoii(void);
void _Z18GetOpponentTeamIdxP4Unit(void);
void _Z18InvalidateFieldPosPv(void);
void _Z18IsPosInFieldBoundsll(void);
void _Z20GetOpponentPitchSideP4Unit(void);
void _Z20GetOppositePitchSidei(void);
void _Z23GetOpponentTeamIdxByIdxi(void);
void _Z7GetUniti(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN4Unit10isAwaySideEv(void);
void _ZN4Unit12setStunTimerEs(void);
void _ZN4Unit14isActionLockedEv(void);
void _ZN6Random5RandBEm(void);
void _ZN9CUtilGame10isSameUnitEP4UnitS1_(void);
void _ZN9CUtilGame12getGoalLineYEil(void);
void _ZN9CUtilGame14calcApproxDistEll(void);
void _ZN9CUtilGame14isUnitDefenderEP4Unit(void);
void _ZN9CUtilGame16getThinkTeamUnitEii(void);
void _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl(void);
void _ZN9CUtilGame17calcFieldDistanceEPvS0_(void);
void _ZN9CUtilGame18getEventPacketDataEi(void);
void _ZN9CUtilGame18getTeamTacticsModeEi(void);
void _ZN9CUtilGame18getThinkUnitBySlotEi(void);
void _ZN9CUtilGame18isAwayClearAllowedEv(void);
void _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos(void);
void _ZN9CUtilGame19evalPassTargetScoreEP4UnitmS1_P8FieldPosll(void);
void _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlii(void);
void _ZN9CUtilGame19hasAnyUsableCommandEP4UnitS1_ii(void);
void _ZN9CUtilGame19isYCoordAheadOnSideElli(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN9CUtilGame22getSignedForwardOffsetEil(void);
void _ZN9CUtilGame22isBallBounceableGroundEi(void);
void _ZN9CUtilGame22isEventUnitFilteredOutEP4UnitmS1_PK10SBallEvent(void);
void _ZN9CUtilGame23findNearestUnitMatchingEllmiiii(void);
}

void CUtilGame::resetAllUnitTargets(void)
{
    for (int i = 0; i < 32; i++) {
        Unit *unit = GetUnit(i);
        if (unit != NULL && unit->isActive()) {
            setUnitThinkTarget(unit, 0, -1, NULL, NULL, 0);
        }
    }
}

#ifdef NONMATCHING
void CUtilGame::applyShootStunToUnits(Unit *shooter, int groundType)
{
    (void)shooter; (void)groundType;
}
#else
asm void CUtilGame::applyShootStunToUnits(Unit *shooter, int groundType)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    ldr r11, =gBall
    movs r9, r1
    mov r10, r0
    mov r8, r2
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r9
    bl _Z20GetOpponentPitchSideP4Unit
    mov r4, r0
    bl _Z17GetTeamGoalBoundsi
    mov r5, r0
    ldr r0, [r5]
    ldr r1, [r5, #8]
    cmp r4, #1
    sub r0, r0, #0x2000
    add r4, r1, #0x2000
    bne asstu_L0
    ldr r3, [r5, #0xc]
    ldmia r11, {r1, r2}
    sub r1, r0, r1
    sub r0, r3, r2
    bl FX_Atan2Idx
    ldr r3, [r5, #0xc]
    b asstu_L1
asstu_L0:
    ldr r3, [r5, #4]
    ldmia r11, {r1, r2}
    sub r1, r0, r1
    sub r0, r3, r2
    bl FX_Atan2Idx
    ldr r3, [r5, #4]
asstu_L1:
    ldmia r11, {r1, r2}
    mov r6, r0
    sub r0, r3, r2
    sub r1, r4, r1
    bl FX_Atan2Idx
    mov r7, r0
    mov r4, #0
    b asstu_L8
asstu_L2:
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r5, r0
    beq asstu_L7
    mov r1, r9
    bl _Z16AreUnitsSameTeamP4UnitS0_
    cmp r0, #0
    beq asstu_L3
    b asstu_L4
asstu_L3:
    mov r0, r10
    mov r1, r5
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq asstu_L5
    mov r0, r10
    mov r1, r8
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    bne asstu_L4
    mov r0, #1
    str r0, [sp]
    ldrh r0, [r11, #0x52]
    mov r1, r6
    mov r2, r7
    mov r3, #1
    bl _Z20IsAngleInSectorRangetttii
    cmp r0, #0
    beq asstu_L5
asstu_L4:
    mov r0, r5
    mov r1, #0
    b asstu_L6
asstu_L5:
    ldr r0, =gPkDebugInput
    ldrsh r1, [r0, #0x68]
    mov r0, r5
asstu_L6:
    bl _ZN4Unit12setStunTimerEs
asstu_L7:
    add r4, r4, #1
asstu_L8:
    cmp r4, #0x16
    blt asstu_L2
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CUtilGame::triggerActionFlagUnits(u16 actionMask, u32 filterFlags, Unit *refUnit)
{
    for (int i = 0; i < 22; i++) {
        Unit *unit = getThinkUnitBySlot(i);
        if (unit != NULL && AreUnitsSameTeam(unit, refUnit) &&
            !isUnitFilteredOut(unit, filterFlags, refUnit)) {
            const u16 *actionData = (const u16 *)getUnitThinkActionData(unit);
            if ((actionData[8] & actionMask) != 0) {
                resetUnitThinkAction(unit, TRUE);
            }
        }
    }
    this->actionTriggerCounter = 0;
}

#ifdef NONMATCHING
int CUtilGame::findNearestUnitsToPos(FieldPos *pos, int count, int *outUnitIds, fx32 *outDists, u32 filterFlags, Unit *refUnit)
{
    (void)pos; (void)count; (void)outUnitIds; (void)outDists; (void)filterFlags; (void)refUnit;
    return 0;
}
#else
asm int CUtilGame::findNearestUnitsToPos(FieldPos *pos, int count, int *outUnitIds, fx32 *outDists, u32 filterFlags, Unit *refUnit)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x14
    mov r8, r0
    ldr r0, [sp, #0x3c]
    mov r7, r2
    str r0, [sp, #0x3c]
    mov r0, #0
    str r1, [sp, #4]
    mov r6, r3
    cmp r7, #0
    ldr r5, [sp, #0x38]
    str r0, [sp, #8]
    ble fnup_L0
    cmp r6, #0
    cmpne r5, #0
    bne fnup_L1
fnup_L0:
    add sp, sp, #0x14
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
fnup_L1:
    mov r2, r0
    cmp r7, #0
    ble fnup_L3
    mvn r1, #0
    sub r0, r1, #0x80000000
fnup_L2:
    str r1, [r6, r2, lsl #2]
    str r0, [r5, r2, lsl #2]
    add r2, r2, #1
    cmp r2, r7
    blt fnup_L2
fnup_L3:
    mov r4, #0
    ldr r2, [sp, #0x40]
    mov r0, r8
    mov r1, r4
    str r2, [sp, #0xc]
    bl _ZN9CUtilGame18getEventPacketDataEi
    str r0, [sp, #0x10]
fnup_L4:
    mov r0, r8
    mov r1, r4
    mov r2, #0
    bl _ZN9CUtilGame21getUnitFieldPosBySlotEii
    mov r11, r0
    mov r0, r8
    mov r1, r4
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    mov r10, r0
    cmp r11, #0
    cmpne r10, #0
    ldrnesh r0, [r10, #0x94]
    mvnne r9, #0
    cmpne r0, r9
    beq fnup_L7
    ldr r0, [sp, #0x10]
    ldr r2, [sp, #0x3c]
    str r0, [sp]
    ldr r3, [sp, #0xc]
    mov r0, r8
    mov r1, r10
    bl _ZN9CUtilGame22isEventUnitFilteredOutEP4UnitmS1_PK10SBallEvent
    cmp r0, #0
    bne fnup_L7
    ldr r2, [sp, #4]
    mov r1, r11
    mov r0, r8
    ldrsh r10, [r10, #0x94]
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r7, #0
    mov r11, #0
    ble fnup_L6
    sub r1, r9, #0x80000000
fnup_L5:
    cmp r10, r9
    ble fnup_L6
    cmp r0, r1
    beq fnup_L6
    ldr r3, [r5, r11, lsl #2]
    cmp r3, r0
    ldrgt r2, [r6, r11, lsl #2]
    strgt r10, [r6, r11, lsl #2]
    strgt r0, [r5, r11, lsl #2]
    add r11, r11, #1
    movgt r10, r2
    movgt r0, r3
    cmp r11, r7
    blt fnup_L5
fnup_L6:
    ldr r0, [sp, #8]
    add r0, r0, #1
    str r0, [sp, #8]
fnup_L7:
    add r4, r4, #1
    cmp r4, #0x16
    blt fnup_L4
    ldr r0, [sp, #8]
    cmp r0, r7
    strgt r7, [sp, #8]
    ldr r0, [sp, #8]
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

BOOL CUtilGame::isSetPieceBallZone(int zoneIdx)
{
    return (u32)(zoneIdx - 5) <= 2;
}

fx32 CUtilGame::getTeamOffsideLineYCached(int sideIdx, fx32 offset, BOOL forceRecalc)
{
    return getTeamOffsideLineY(sideIdx, offset, forceRecalc, FALSE);
}

#ifdef NONMATCHING
fx32 CUtilGame::getTeamOffsideLineY(int sideIdx, fx32 offset, BOOL recalc, BOOL includeBall)
{
    int teamIdx = getTeamOnPitchSide(sideIdx);
    if (!recalc && this->cachedOffsideLineY[sideIdx] != (fx32)0x80000000) {
        return this->cachedOffsideLineY[sideIdx] + getSignedForwardOffset(sideIdx, offset);
    }
    if ((u8)includeBall == 0 && isSetPieceBallZone(getBallZoneIdx())) {
        this->cachedOffsideLineY[sideIdx] = getGoalNetDepthY(sideIdx, 0);
        return this->cachedOffsideLineY[sideIdx] + getSignedForwardOffset(sideIdx, offset);
    }
    fx32 lineY = gFieldEnvData.fieldOrigin[1];
    if (sideIdx == 0) {
        if (gBall.pos.y > lineY) {
            lineY = gBall.pos.y;
        }
    } else {
        if (gBall.pos.y < lineY) {
            lineY = gBall.pos.y;
        }
    }
    fx32 best1 = (fx32)0x80000000;
    fx32 best2 = (fx32)0x80000000;
    for (int i = 0; i < 11; i++) {
        Unit *u = getThinkTeamUnit(teamIdx, i);
        if (u != NULL && u->fieldPresence != NULL) {
            fx32 uy = u->fieldPresence->pos.y;
            if (sideIdx == 0) {
                if (best1 == (fx32)0x80000000 || uy > best1) {
                    best2 = best1;
                    best1 = u->fieldPresence->pos.y;
                } else if (best2 == (fx32)0x80000000 || uy > best2) {
                    best2 = u->fieldPresence->pos.y;
                }
            } else {
                if (best1 == (fx32)0x80000000 || uy < best1) {
                    best2 = best1;
                    best1 = u->fieldPresence->pos.y;
                } else if (best2 == (fx32)0x80000000 || uy < best2) {
                    best2 = u->fieldPresence->pos.y;
                }
            }
        }
    }
    if (sideIdx == 0) {
        if (best2 > lineY) {
            lineY = best2;
        }
    } else {
        if (best2 < lineY) {
            lineY = best2;
        }
    }
    this->cachedOffsideLineY[sideIdx] = lineY;
    return this->cachedOffsideLineY[sideIdx] + getSignedForwardOffset(sideIdx, offset);
}
#else
asm fx32 CUtilGame::getTeamOffsideLineY(int sideIdx, fx32 offset, BOOL recalc, BOOL includeBall)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    mov r4, r3
    mov r10, r0
    mov r9, r1
    mov r11, r2
    bl _ZN9CUtilGame18getTeamOnPitchSideEi
    mov r8, r0
    cmp r4, #0
    bne gtol_L0
    add r0, r10, r9, lsl #2
    ldr r0, [r0, #0x280]
    cmp r0, #0x80000000
    beq gtol_L0
    mov r0, r10
    mov r1, r9
    mov r2, r11
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    add r1, r10, r9, lsl #2
    ldr r1, [r1, #0x280]
    add r0, r1, r0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
gtol_L0:
    ldrb r0, [sp, #0x28]
    cmp r0, #0
    bne gtol_L1
    mov r0, r10
    bl _ZN9CUtilGame14getBallZoneIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame18isSetPieceBallZoneEi
    cmp r0, #0
    beq gtol_L1
    mov r0, r10
    mov r1, r9
    mov r2, #0
    bl _ZN9CUtilGame16getGoalNetDepthYEil
    add r1, r10, r9, lsl #2
    str r0, [r1, #0x280]
    mov r0, r10
    mov r1, r9
    mov r2, r11
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    add r1, r10, r9, lsl #2
    ldr r1, [r1, #0x280]
    add r0, r1, r0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
gtol_L1:
    ldr r0, =gFieldEnvData
    cmp r9, #0
    ldr r5, [r0, #0xd8]
    bne gtol_L2
    ldr r0, =gBall
    ldr r0, [r0, #4]
    cmp r0, r5
    movgt r5, r0
    b gtol_L3
gtol_L2:
    ldr r0, =gBall
    ldr r0, [r0, #4]
    cmp r0, r5
    movlt r5, r0
gtol_L3:
    mov r6, #0x80000000
    mov r7, r6
    mov r4, #0
    b gtol_L13
gtol_L4:
    mov r0, r10
    mov r1, r8
    mov r2, r4
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    cmp r0, #0
    ldrne r1, [r0, #0x84]
    cmpne r1, #0
    beq gtol_L12
    cmp r9, #0
    bne gtol_L8
    cmp r6, #0x80000000
    beq gtol_L5
    ldr r1, [r1, #4]
    cmp r1, r6
    ble gtol_L6
gtol_L5:
    ldr r0, [r0, #0x84]
    mov r7, r6
    ldr r6, [r0, #4]
    b gtol_L12
gtol_L6:
    cmp r7, #0x80000000
    beq gtol_L7
    cmp r1, r7
    ble gtol_L12
gtol_L7:
    b gtol_L11
gtol_L8:
    cmp r6, #0x80000000
    beq gtol_L9
    ldr r1, [r1, #4]
    cmp r1, r6
    bge gtol_L10
gtol_L9:
    b gtol_L5
gtol_L10:
    cmp r7, #0x80000000
    beq gtol_L11
    cmp r1, r7
    bge gtol_L12
gtol_L11:
    ldr r0, [r0, #0x84]
    ldr r7, [r0, #4]
gtol_L12:
    add r4, r4, #1
gtol_L13:
    cmp r4, #0xb
    blt gtol_L4
    cmp r9, #0
    bne gtol_L14
    cmp r7, r5
    movgt r5, r7
    b gtol_L15
gtol_L14:
    cmp r7, r5
    movlt r5, r7
gtol_L15:
    add r3, r10, r9, lsl #2
    mov r0, r10
    mov r1, r9
    mov r2, r11
    str r5, [r3, #0x280]
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    add r1, r10, r9, lsl #2
    ldr r1, [r1, #0x280]
    add r0, r1, r0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
fx32 CUtilGame::getUnitOffsideLineY(Unit *unit, fx32 offset, BOOL recalc, BOOL includeBall)
{
    return getTeamOffsideLineY(GetOpponentPitchSide(unit), -offset, recalc, (u8)includeBall);
}
#else
asm fx32 CUtilGame::getUnitOffsideLineY(Unit *unit, fx32 offset, BOOL recalc, BOOL includeBall)
{
    stmfd sp!, {r3, r4, r5, r6, lr}
    sub sp, sp, #4
    mov r6, r0
    mov r0, r1
    mov r5, r2
    mov r4, r3
    bl _Z20GetOpponentPitchSideP4Unit
    ldrb r12, [sp, #0x18]
    mov r1, r0
    mov r0, r6
    mov r3, r4
    rsb r2, r5, #0
    str r12, [sp]
    bl _ZN9CUtilGame19getTeamOffsideLineYEilii
    add sp, sp, #4
    ldmfd sp!, {r3, r4, r5, r6, pc}
}
#endif

fx32 CUtilGame::getGoalNetDepthY(int sideIdx, fx32 offset)
{
    if (sideIdx == 0) {
        return gFieldEnvData.fieldBounds[3] - getSignedForwardOffset(sideIdx, offset);
    }
    return gFieldEnvData.fieldBounds[1] - getSignedForwardOffset(sideIdx, offset);
}

fx32 CUtilGame::getGoalLineY(int sideIdx, fx32 offset)
{
    if (!isTeamKeeperEnabled(sideIdx)) {
        return getGoalNetDepthY(sideIdx, offset);
    }
    if (sideIdx == 0) {
        return gFieldEnvData.homeGoalBounds[1] - getSignedForwardOffset(sideIdx, offset);
    }
    return gFieldEnvData.awayGoalBounds[3] - getSignedForwardOffset(sideIdx, offset);
}

void CUtilGame::clampPosInsetFromField(FieldPos *pos, fx32 margin)
{
    ClampPosToInsetRect(pos, (const FieldRect *)&gFieldBounds, margin);
}

#ifdef NONMATCHING
BOOL CUtilGame::clampStepTowardTarget(fx32 fromX, fx32 fromZ, fx32 toX, fx32 toZ, fx32 maxDist, FieldPos *outPos)
{
    fx32 dx = toX - fromX;
    fx32 dz = toZ - fromZ;
    u16 angle = FX_Atan2Idx(dz, dx);
    if (dz < 0) {
        dz = -dz;
    }
    if (dx < 0) {
        dx = -dx;
    }
    if (dx < maxDist && dz < maxDist && calcApproxDist(dx, dz) < maxDist) {
        outPos->x = toX;
        outPos->z = toZ;
        return FALSE;
    }
    outPos->x = fromX + FX_Mul(maxDist, FX_CosIdx(angle));
    outPos->z = fromZ + FX_Mul(maxDist, FX_SinIdx(angle));
    return TRUE;
}
#else
asm BOOL CUtilGame::clampStepTowardTarget(fx32 fromX, fx32 fromZ, fx32 toX, fx32 toZ, fx32 maxDist, FieldPos *outPos)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    ldr r4, [sp, #0x28]
    mov r9, r2
    mov r10, r1
    mov r8, r3
    sub r5, r8, r10
    sub r4, r4, r9
    str r0, [sp]
    mov r0, r4
    mov r1, r5
    ldr r7, [sp, #0x2c]
    ldr r6, [sp, #0x30]
    bl FX_Atan2Idx
    cmp r4, #0
    rsblt r4, r4, #0
    cmp r5, #0
    rsblt r5, r5, #0
    cmp r5, r7
    mov r11, r0
    cmplt r4, r7
    bge cstt_L0
    ldr r0, [sp]
    mov r1, r5
    mov r2, r4
    bl _ZN9CUtilGame14calcApproxDistEll
    cmp r0, r7
    ldrlt r0, [sp, #0x28]
    strlt r8, [r6]
    strlt r0, [r6, #4]
    movlt r0, #0
    ldmltfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
cstt_L0:
    mov r0, r11, asr #4
    mov r3, r0, lsl #1
    add r0, r3, #1
    ldr r1, =FX_SinCosTable_
    mov r2, r0, lsl #1
    mov r0, r3, lsl #1
    ldrsh r2, [r1, r2]
    ldrsh r1, [r1, r0]
    mov r0, #1
    smull r2, r3, r7, r2
    adds r4, r2, #0x800
    smull r2, r1, r7, r1
    adc r3, r3, #0
    adds r2, r2, #0x800
    mov r4, r4, lsr #0xc
    orr r4, r4, r3, lsl #20
    add r3, r10, r4
    adc r1, r1, #0
    mov r2, r2, lsr #0xc
    orr r2, r2, r1, lsl #20
    str r3, [r6]
    add r1, r9, r2
    str r1, [r6, #4]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::getUnitDistanceRankToPos(Unit *unit, fx32 x, fx32 y, u32 filterFlags)
{
    SUnitFieldPresence *fp = unit->fieldPresence;
    fx32 dx = fp->pos.x - x;
    if (dx < 0) {
        dx = -dx;
    }
    fx32 dy = fp->pos.y - y;
    if (dy < 0) {
        dy = -dy;
    }
    fx32 myDist = calcApproxDist(dx, dy);
    int rank = 0;
    for (int i = 31; i >= 0; i--) {
        Unit *other = GetUnit(i);
        if (other != NULL && other->isOnField() && unit->companionIdx != other->companionIdx &&
            !isUnitFilteredOut(other, filterFlags, unit)) {
            SUnitFieldPresence *ofp = other->fieldPresence;
            fx32 odx = ofp->pos.x - x;
            if (odx < 0) {
                odx = -odx;
            }
            fx32 ody = ofp->pos.y - y;
            if (ody < 0) {
                ody = -ody;
            }
            if (odx <= myDist && ody <= myDist && calcApproxDist(odx, ody) < myDist) {
                rank++;
            }
        }
    }
    return rank + 1;
}
#else
asm int CUtilGame::getUnitDistanceRankToPos(Unit *unit, fx32 x, fx32 y, u32 filterFlags)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    mov r9, r1
    ldr r4, [r9, #0x84]
    mov r10, r0
    ldr r0, [sp, #0x28]
    ldr r1, [r4]
    mov r8, r2
    str r0, [sp, #0x28]
    subs r1, r1, r8
    ldr r0, [r4, #4]
    mov r11, r3
    rsbmi r1, r1, #0
    subs r2, r0, r11
    rsbmi r2, r2, #0
    mov r0, r10
    mov r7, #0
    bl _ZN9CUtilGame14calcApproxDistEll
    mov r6, r0
    mov r5, #0x1f
gudr_L0:
    mov r0, r5
    bl _Z7GetUniti
    movs r4, r0
    beq gudr_L1
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    ldrnesh r1, [r9, #0x94]
    ldrnesh r0, [r4, #0x94]
    cmpne r1, r0
    beq gudr_L1
    ldr r2, [sp, #0x28]
    mov r0, r10
    mov r1, r4
    mov r3, r9
    bl _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_
    cmp r0, #0
    bne gudr_L1
    ldr r2, [r4, #0x84]
    ldr r0, [r2]
    subs r1, r0, r8
    ldr r0, [r2, #4]
    rsbmi r1, r1, #0
    subs r2, r0, r11
    rsbmi r2, r2, #0
    cmp r1, r6
    cmple r2, r6
    bgt gudr_L1
    mov r0, r10
    bl _ZN9CUtilGame14calcApproxDistEll
    cmp r0, r6
    addlt r7, r7, #1
gudr_L1:
    subs r5, r5, #1
    bpl gudr_L0
    add r0, r7, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::comparePassCandidateScore(int sideIdx, const void *candA, const void *candB, FieldPos *ballPos)
{
    (void)sideIdx; (void)candA; (void)candB; (void)ballPos;
    return FALSE;
}
#else
asm BOOL CUtilGame::comparePassCandidateScore(int sideIdx, const void *candA, const void *candB, FieldPos *ballPos)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    ldr r4, =0x000186A0
    mov r8, r1
    mov r9, r0
    ldr r10, [sp, #0x20]
    mov r0, r8
    mov r7, r2
    mov r6, r3
    mov r5, r4
    bl _Z20GetOppositePitchSidei
    mov r1, r0
    mov r0, r9
    mov r2, r10
    bl _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos
    cmp r0, #0
    beq cpcs_L0
    ldr r1, [r7, #4]
    ldr r2, [r10, #4]
    mov r0, r9
    mov r3, r8
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    subne r4, r4, #0x710
    ldr r1, [r6, #4]
    ldr r2, [r10, #4]
    mov r0, r9
    mov r3, r8
    subne r4, r4, #0x2000
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    subne r5, r5, #0x710
    subne r5, r5, #0x2000
cpcs_L0:
    ldrsh r2, [r7, #0x10]
    ldrsh r1, [r6, #0x10]
    mov r0, #0xa
    smulbb r3, r2, r0
    smulbb r2, r1, r0
    ldr r12, [r7, #0xc]
    ldr r10, [r6, #0xc]
    ldr r0, =gFieldEnvData
    mov lr, r12, asr #0xb
    sub r5, r5, r2
    sub r3, r4, r3
    ldrsh r4, [r6, #0x12]
    mov r1, r10, asr #0xb
    add r12, r12, lr, lsr #20
    add lr, r10, r1, lsr #20
    ldrsh r1, [r7, #0x12]
    ldr r2, [r7]
    ldr r0, [r0, #0xd4]
    sub r1, r3, r1, lsl #1
    subs r2, r2, r0
    rsbmi r2, r2, #0
    mov r0, r2, asr #0xb
    add r0, r2, r0, lsr #20
    mov r10, r12, asr #0xc
    sub r5, r5, r4, lsl #1
    add r4, r1, r10, lsl #2
    mov r3, lr, asr #0xc
    add r5, r5, r3, lsl #2
    mov r3, r0, asr #0xc
    ldr r1, =gFieldEnvData
    ldr r2, [r6]
    ldr r0, [r1, #0xd4]
    mov r10, #0
    subs r1, r2, r0
    rsbmi r1, r1, #0
    mov r0, r1, asr #0xb
    add r0, r1, r0, lsr #20
    sub r4, r4, r3, lsl #1
    mov r3, r0, asr #0xc
    mov r0, r9
    mov r1, r8
    mov r2, r10
    sub r5, r5, r3, lsl #1
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [r7, #4]
    mov r2, r10
    subs r0, r1, r0
    mov r0, r9
    mov r1, r8
    bpl cpcs_L1
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [r7, #4]
    sub r0, r1, r0
    rsb r1, r0, #0
    b cpcs_L2
cpcs_L1:
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [r7, #4]
    sub r1, r1, r0
cpcs_L2:
    mov r0, r1, asr #0xb
    add r0, r1, r0, lsr #20
    mov r7, #0
    mov r10, r0, asr #0xc
    mov r3, #0xa
    mov r0, r9
    mov r1, r8
    mov r2, r7
    mla r4, r10, r3, r4
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [r6, #4]
    mov r2, r7
    subs r0, r1, r0
    mov r0, r9
    mov r1, r8
    bpl cpcs_L3
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [r6, #4]
    sub r0, r1, r0
    rsb r1, r0, #0
    b cpcs_L4
cpcs_L3:
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [r6, #4]
    sub r1, r1, r0
cpcs_L4:
    mov r0, r1, asr #0xb
    add r0, r1, r0, lsr #20
    mov r1, r0, asr #0xc
    mov r0, #0xa
    mla r0, r1, r0, r5
    cmp r4, r0
    movgt r0, #1
    movle r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

void CUtilGame::getForwardPosFromBall(Unit *unit, fx32 dist, FieldPos *outPos)
{
    if (outPos == NULL) {
        return;
    }
    outPos->x = gBall.pos.x;
    outPos->z = gBall.pos.y;
    if (gLogicThink.isMiniBattle() && dist > 0x30000) {
        dist = 0x30000;
    }
    if (getTeamPitchSide(unit->getTeamIdx()) == 1) {
        outPos->z += dist;
    } else {
        outPos->z -= dist;
    }
}

void CUtilGame::getRandomForwardPosFromBall(Unit *unit, fx32 dist, FieldPos *outPos)
{
    u16 baseAngle;
    u16 centerAngle;
    if (GetUnitPitchSide(unit) == 0) {
        baseAngle = 0xA000;
        centerAngle = 0xC000;
    } else {
        baseAngle = 0x2000;
        centerAngle = 0x4000;
    }
    u16 angle = (u16)(baseAngle + Random::RandB(0x4000));
    if (!IsAngleWithinRange(angle, centerAngle, 0x2000)) {
        angle += 0x8000;
    }
    offsetPosByAngle((FieldPos *)&gBall.pos, angle, dist, outPos);
}

#ifdef NONMATCHING
BOOL CUtilGame::findThroughPassTargetPos(Unit *unit, FieldPos *outPos, u32 flags, int *outUnitIdx)
{
    (void)unit; (void)outPos; (void)flags; (void)outUnitIdx;
    return FALSE;
}
#else
asm BOOL CUtilGame::findThroughPassTargetPos(Unit *unit, FieldPos *outPos, u32 flags, int *outUnitIdx)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x38
    mov r4, #0
    ldr r5, [sp, #0x60]
    str r2, [sp, #0x10]
    str r3, [sp, #0x14]
    mov r6, r1
    mov r2, r4
    mov r3, r4
    mov r7, r0
    str r4, [sp]
    str r5, [sp, #0x60]
    bl _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlii
    ldr r2, [r6, #0x84]
    str r0, [sp, #0x24]
    ldr r1, [r2]
    ldr r0, [sp, #0x10]
    str r1, [sp, #0x20]
    ldr r1, [r2, #4]
    str r1, [sp, #0x1c]
    bl _Z18InvalidateFieldPosPv
    movs r0, r5
    subne r1, r4, #1
    strne r1, [r0]
    ldr r1, =gFieldEnvData
    mov r0, r7
    ldr r2, [r1, #0xd8]
    mov r1, r6
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    addne sp, sp, #0x38
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r6
    bl _Z14GetUnitTeamIdxP4Unit
    str r0, [sp, #0x18]
    mov r4, #0
    b ftpt_L3
ftpt_L0:
    ldr r1, [sp, #0x18]
    mov r0, r7
    mov r2, r4
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r5, r0
    beq ftpt_L2
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    bne ftpt_L2
    mov r0, r7
    mov r1, r5
    mov r2, r6
    bl _ZN9CUtilGame10isSameUnitEP4UnitS1_
    cmp r0, #0
    bne ftpt_L2
    ldr r2, =gFieldEnvData
    mov r0, r7
    ldr r2, [r2, #0xd8]
    mov r1, r5
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    bne ftpt_L2
    mov r0, r7
    mov r1, r5
    bl _ZN9CUtilGame14isUnitDefenderEP4Unit
    cmp r0, #0
    bne ftpt_L1
    mov r0, #0
    str r0, [sp]
    str r0, [sp, #4]
    mov r0, r7
    mov r1, r5
    mov r2, #0
    mov r3, #1
    bl _ZN9CUtilGame19hasAnyUsableCommandEP4UnitS1_ii
    cmp r0, #0
    beq ftpt_L2
ftpt_L1:
    ldr r2, [sp, #0x24]
    mov r0, r7
    mov r1, r5
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq ftpt_L2
    ldr r1, [r5, #0x84]
    mov r0, r7
    ldrh r2, [r1, #0x18]
    ldr r12, [r1]
    ldr r1, [r1, #4]
    str r1, [sp, #0x28]
    mov r1, r2, asr #4
    mov r2, r1, lsl #1
    add r1, r2, #1
    mov r3, r1, lsl #1
    ldr r1, =FX_SinCosTable_
    mov r2, r2, lsl #1
    ldrsh r10, [r1, r3]
    ldrsh r3, [r1, r2]
    mov r2, #0x18000
    umull r9, r8, r10, r2
    mov lr, r10, asr #0x1f
    mov r2, #0x18000
    mla r8, lr, r2, r8
    adds r9, r9, #0x800
    adc r2, r8, #0
    mov r8, r9, lsr #0xc
    orr r8, r8, r2, lsl #20
    mov r2, #0x18000
    umull r10, r9, r3, r2
    mov r11, r3, asr #0x1f
    mov r2, #0x18000
    adds r3, r10, #0x800
    mla r9, r11, r2, r9
    adc r2, r9, #0
    mov r3, r3, lsr #0xc
    orr r3, r3, r2, lsl #20
    ldr r2, [sp, #0x28]
    mov r1, r5
    add r9, r2, r3
    mov r2, r9
    add r8, r12, r8
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq ftpt_L2
    mov r0, r8
    mov r1, r9
    bl _Z18IsPosInFieldBoundsll
    cmp r0, #0
    beq ftpt_L2
    ldr r0, [r6, #0x84]
    ldr r0, [r0, #4]
    subs r2, r9, r0
    ldr r0, [r6, #0x84]
    rsbmi r2, r2, #0
    ldr r0, [r0]
    subs r1, r8, r0
    rsbmi r1, r1, #0
    mov r0, r7
    bl _ZN9CUtilGame14calcApproxDistEll
    cmp r0, #0x20000
    blt ftpt_L2
    cmp r0, #0x78000
    bgt ftpt_L2
    str r8, [sp, #0x30]
    str r9, [sp, #0x34]
    mov r0, #0x20000
    str r0, [sp]
    mov r0, r7
    add r1, sp, #0x30
    mov r2, r6
    mov r3, #0x10000
    bl _ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll
    cmp r0, #0
    bne ftpt_L2
    mov r0, #0xc00
    str r0, [sp]
    ldr r0, [sp, #0x14]
    mov r1, r5
    str r0, [sp, #4]
    mov r0, r7
    mov r2, r8
    mov r3, r9
    bl _ZN9CUtilGame22canPassLineReachTargetEP4Unitlllm
    cmp r0, #0
    beq ftpt_L2
    ldr r0, [sp, #0x10]
    stmia r0, {r8, r9}
    ldr r0, [sp, #0x60]
    add sp, sp, #0x38
    cmp r0, #0
    ldrnesh r1, [r5, #0x94]
    strne r1, [r0]
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
ftpt_L2:
    add r4, r4, #1
ftpt_L3:
    cmp r4, #0xb
    blt ftpt_L0
    mov r0, r6
    mov r11, #0
    bl _Z18GetOpponentTeamIdxP4Unit
    str r0, [sp, #0x18]
    mov r4, r11
    b ftpt_L6
ftpt_L4:
    ldr r1, [sp, #0x18]
    mov r0, r7
    mov r2, r4
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r5, r0
    beq ftpt_L5
    mov r0, r7
    mov r1, r5
    mov r2, r6
    bl _ZN9CUtilGame20calcDistBetweenUnitsEP4UnitS1_
    mov r10, r0
    cmp r10, #0x20000
    bgt ftpt_L5
    ldr r0, [r5, #0x84]
    ldr r2, [r0]
    ldr r1, [r0, #4]
    ldr r0, [sp, #0x20]
    sub r0, r2, r0
    add r8, r2, r0
    ldr r0, [sp, #0x1c]
    sub r0, r1, r0
    add r9, r1, r0
    mov r0, r8
    mov r1, r9
    bl _Z18IsPosInFieldBoundsll
    cmp r0, #0
    beq ftpt_L5
    mov r0, r6
    bl _Z14GetUnitTeamIdxP4Unit
    ldrsh r3, [r6, #0x94]
    mov r1, r8
    mov r2, r9
    str r3, [sp]
    stmib sp, {r0, r11}
    add r0, sp, #0x2c
    str r0, [sp, #0xc]
    mov r0, r7
    mov r3, #3
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiii
    mov r5, r0
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    bne ftpt_L5
    ldr r0, [sp, #0x2c]
    cmp r0, r10
    bgt ftpt_L5
    mov r0, #0xc00
    str r0, [sp]
    ldr r0, [sp, #0x14]
    mov r1, r5
    str r0, [sp, #4]
    mov r0, r7
    mov r2, r8
    mov r3, r9
    bl _ZN9CUtilGame22canPassLineReachTargetEP4Unitlllm
    cmp r0, #0
    ldrne r0, [sp, #0x10]
    addne sp, sp, #0x38
    stmneia r0, {r8, r9}
    movne r0, #1
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
ftpt_L5:
    add r4, r4, #1
ftpt_L6:
    cmp r4, #0xb
    blt ftpt_L4
    mov r0, #0
    add sp, sp, #0x38
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::evalPassTargetScore(Unit *passer, u32 flags, Unit *receiver, FieldPos *bestPos, fx32 dist, fx32 bestDist)
{
    (void)passer; (void)flags; (void)receiver; (void)bestPos; (void)dist; (void)bestDist;
    return 0;
}
#else
asm int CUtilGame::evalPassTargetScore(Unit *passer, u32 flags, Unit *receiver, FieldPos *bestPos, fx32 dist, fx32 bestDist)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x14
    mov r6, r2
    mov r5, r3
    mov r7, r0
    mov r11, r1
    tst r6, #0x200000
    ldr r4, [sp, #0x38]
    ldr r9, [r5, #0x84]
    mvn r8, #0
    mov r10, #0
    beq epts_L0
    mov r1, r5
    bl _ZN9CUtilGame14isUnitDefenderEP4Unit
    cmp r0, #0
    addne r10, r10, #1
epts_L0:
    mov r0, r5
    bl _ZN4Unit10getTeamIdxEv
    bl _Z23GetOpponentTeamIdxByIdxi
    str r8, [sp]
    str r0, [sp, #4]
    mov r3, #0
    str r3, [sp, #8]
    add r1, sp, #0x10
    str r1, [sp, #0xc]
    mov r0, r7
    ldmia r9, {r1, r2}
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiii
    ldr r0, [sp, #0x10]
    cmp r0, #0x28000
    ble epts_L1
    add r10, r10, #1
    cmp r0, #0x50000
    addgt r10, r10, #1
    tst r6, #0x40000
    addne r10, r10, #1
epts_L1:
    mov r0, r11
    bl _ZN4Unit10getTeamIdxEv
    mov r8, r0
    ldr r2, [r9, #4]
    mov r0, r7
    mov r1, r11
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    mov r0, #0x200
    str r0, [sp]
    mov r0, #0
    str r0, [sp, #4]
    mov r0, r7
    mov r1, r5
    addeq r10, r10, #1
    ldmia r9, {r2, r3}
    bl _ZN9CUtilGame22canPassLineReachTargetEP4Unitlllm
    cmp r0, #0
    mov r0, r11
    addne r10, r10, #1
    bl _Z20GetOpponentPitchSideP4Unit
    bl _Z14GetPenaltyAreai
    add r1, r7, r8, lsl #2
    ldr r1, [r1, #0x28c]
    tst r1, #0x10
    beq epts_L3
    ldr r1, [r0, #8]
    ldr r0, [r0]
    ldr r2, [r9]
    add r0, r0, r1
    cmp r2, r0, asr #1
    ble epts_L2
    add r10, r10, #1
    cmp r2, r1
    addgt r10, r10, #1
epts_L2:
    ldr r0, [r4]
    cmp r2, r0
    movgt r0, #1
    mvnle r0, #0
    b epts_L5
epts_L3:
    tst r1, #0x20
    beq epts_L6
    ldr r1, [r0]
    ldr r0, [r0, #8]
    ldr r2, [r9]
    add r0, r1, r0
    cmp r2, r0, asr #1
    bge epts_L4
    add r10, r10, #1
    cmp r2, r1
    addlt r10, r10, #1
epts_L4:
    ldr r0, [r4]
    cmp r2, r0
    movlt r0, #1
    mvnge r0, #0
epts_L5:
    add r10, r10, r0
epts_L6:
    tst r6, #0x10000
    beq epts_L7
    ldr r1, [sp, #0x3c]
    ldr r0, [sp, #0x40]
    cmp r1, r0
    movlt r0, #1
    mvnge r0, #0
    add r10, r10, r0
epts_L7:
    tst r6, #0x20000
    beq epts_L8
    ldr r1, [sp, #0x3c]
    ldr r0, [sp, #0x40]
    cmp r1, r0
    movgt r0, #1
    mvnle r0, #0
    add r10, r10, r0
epts_L8:
    mov r0, r7
    mov r1, r8
    bl _ZN9CUtilGame18getTeamTacticsModeEi
    cmp r0, #0
    beq epts_L11
    cmp r0, #1
    beq epts_L9
    cmp r0, #2
    beq epts_L10
    b epts_L11
epts_L9:
    mov r8, #2
    b epts_L12
epts_L10:
    mov r8, #0
    b epts_L12
epts_L11:
    mov r8, #1
epts_L12:
    tst r6, #0x80000
    beq epts_L13
    mov r0, r5
    bl _Z16GetUnitPitchSideP4Unit
    mov r3, r0
    ldr r1, [r4, #4]
    ldr r2, [r9, #4]
    mov r0, r7
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    addeq r10, r10, r8
    subne r10, r10, r8
epts_L13:
    mov r0, #3
    bl _ZN6Random5RandBEm
    add r0, r10, r0
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::findBestPassTarget(Unit *unit, FieldPos *outPos, int *outUnitIdx, u16 *unitIds, int count, u32 flags)
{
    (void)unit; (void)outPos; (void)outUnitIdx; (void)unitIds; (void)count; (void)flags;
    return FALSE;
}
#else
asm BOOL CUtilGame::findBestPassTarget(Unit *unit, FieldPos *outPos, int *outUnitIdx, u16 *unitIds, int count, u32 flags)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x40
    mov r9, r1
    mov r10, r0
    mov r0, r9
    str r2, [sp, #0xc]
    str r3, [sp, #0x10]
    ldr r8, [sp, #0x70]
    mvn r6, #0
    bl _Z14GetUnitTeamIdxP4Unit
    mov r0, r9
    bl _Z16GetUnitPitchSideP4Unit
    ldr r1, =gFieldEnvData
    str r0, [sp, #0x18]
    ldr r2, [r1, #0xd4]
    mov r0, #0
    str r2, [sp, #0x38]
    ldr r1, [r1, #0xd8]
    str r0, [sp, #0x14]
    str r1, [sp, #0x3c]
    ldr r1, [sp, #0x14]
    mov r0, r9
    sub r11, r1, #0x80000001
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq fbpt_L0
    mov r0, r10
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    ldreq r0, [sp, #0x14]
    addeq sp, sp, #0x40
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
fbpt_L0:
    and r0, r8, #0x10000
    str r0, [sp, #0x20]
    and r0, r8, #0x800000
    str r0, [sp, #0x24]
    ldr r0, [sp, #0x68]
    mov r5, #0
    str r0, [sp, #0x1c]
    ldr r0, [sp, #0x6c]
    str r0, [sp, #0x28]
    b fbpt_L7
fbpt_L1:
    ldr r0, [sp, #0x1c]
    mov r1, r5, lsl #1
    ldrh r0, [r0, r1]
    mov r1, #0
    bl _Z18FindActiveUnitByNoii
    movs r4, r0
    beq fbpt_L6
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    bne fbpt_L6
    mov r0, r10
    mov r1, r4
    mov r2, r9
    bl _ZN9CUtilGame10isSameUnitEP4UnitS1_
    cmp r0, #0
    bne fbpt_L6
    ldr r3, [r4, #0x84]
    ldr r1, =gBall
    ldr r2, [r3]
    mov r0, r10
    str r2, [sp, #0x30]
    ldr r3, [r3, #4]
    add r2, sp, #0x30
    str r3, [sp, #0x34]
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    mov r7, r0
    ldr r0, [sp, #0x20]
    cmp r0, #0
    bne fbpt_L2
    cmp r7, #0x20000
    blt fbpt_L6
fbpt_L2:
    ldr r0, [sp, #0x30]
    ldr r1, [sp, #0x34]
    bl _Z18IsPosInFieldBoundsll
    cmp r0, #0
    beq fbpt_L6
    str r8, [sp]
    add r0, sp, #0x2c
    str r0, [sp, #4]
    mov r0, r10
    mov r1, r9
    mov r2, r4
    add r3, sp, #0x30
    bl _ZN9CUtilGame20isPassCandidateValidEP4UnitS1_P8FieldPosmPi
    cmp r0, #0
    beq fbpt_L6
    ldr r0, [sp, #0x24]
    cmp r0, #0
    beq fbpt_L3
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    b fbpt_L4
fbpt_L3:
    add r0, sp, #0x38
    stmia sp, {r0, r7, r11}
    mov r0, r10
    mov r1, r9
    mov r2, r8
    mov r3, r4
    bl _ZN9CUtilGame19evalPassTargetScoreEP4UnitmS1_P8FieldPosll
fbpt_L4:
    cmp r6, #0
    blt fbpt_L5
    ldr r1, [sp, #0x14]
    cmp r0, r1
    ble fbpt_L6
fbpt_L5:
    ldrsh r6, [r4, #0x94]
    str r0, [sp, #0x14]
    ldr r1, [sp, #0x30]
    ldr r0, [sp, #0x34]
    mov r11, r7
    str r1, [sp, #0x38]
    str r0, [sp, #0x3c]
fbpt_L6:
    add r5, r5, #1
fbpt_L7:
    ldr r0, [sp, #0x28]
    cmp r5, r0
    blt fbpt_L1
    mvn r1, #0
    cmp r6, r1
    mov r4, #0
    bgt fbpt_L8
    ldr r0, [sp, #0x10]
    str r1, [r0]
    ldr r0, [sp, #0xc]
    mov r1, #0x80000000
    str r1, [r0]
    str r1, [r0, #4]
    add sp, sp, #0x40
    mov r0, r4
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
fbpt_L8:
    mov r0, r6
    bl _Z7GetUniti
    ldr r3, =0x00000266
    mov r1, r0
    umull r2, r5, r11, r3
    adds r0, r2, #0x800
    mov r2, r0, lsr #0xc
    mla r5, r11, r4, r5
    mov r0, r11, asr #0x1f
    mla r5, r0, r3, r5
    adc r0, r5, r4
    orr r2, r2, r0, lsl #20
    tst r8, #0x4000
    mov r3, #0x800
    beq fbpt_L9
    mov r0, #0x10000
    stmia sp, {r0, r2}
    add r2, sp, #0x38
    mov r0, r10
    mov r3, r2
    bl _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll
    b fbpt_L12
fbpt_L9:
    tst r8, #0x2000
    beq fbpt_L10
    ldr r1, [r9, #0x84]
    ldr r0, =FX_SinCosTable_
    ldrh r8, [r1, #0x18]
    ldr r7, [sp, #0x38]
    ldr r5, [sp, #0x3c]
    mov r8, r8, asr #4
    mov r8, r8, lsl #1
    add r8, r8, #1
    mov r8, r8, lsl #1
    ldrsh r8, [r0, r8]
    smull r9, r8, r2, r8
    adds r9, r9, r3
    adc r8, r8, r4
    mov r9, r9, lsr #0xc
    orr r9, r9, r8, lsl #20
    add r7, r7, r9
    str r7, [sp, #0x38]
    ldrh r1, [r1, #0x18]
    mov r1, r1, asr #4
    mov r1, r1, lsl #2
    ldrsh r0, [r0, r1]
    smull r1, r0, r2, r0
    adds r1, r1, r3
    adc r0, r0, r4
    mov r1, r1, lsr #0xc
    orr r1, r1, r0, lsl #20
    add r0, r5, r1
    b fbpt_L11
fbpt_L10:
    tst r8, #0x1000
    beq fbpt_L12
    ldr r1, [sp, #0x18]
    mov r0, r10
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    ldr r1, [sp, #0x3c]
    add r0, r1, r0
fbpt_L11:
    str r0, [sp, #0x3c]
fbpt_L12:
    ldr r0, [sp, #0x10]
    ldr r1, [sp, #0xc]
    str r6, [r0]
    ldr r2, [sp, #0x38]
    mov r0, #1
    str r2, [r1]
    ldr r2, [sp, #0x3c]
    str r2, [r1, #4]
    add sp, sp, #0x40
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif
