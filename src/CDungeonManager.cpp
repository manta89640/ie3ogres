// clang-format off
#include "CDungeonManager.hpp"
#include "init/arm9_init.hpp"
#include "CAllocator.hpp"
#include "CFileIO.hpp"
#include "CLogicThink.hpp"
#include "CUnitMan.hpp"
#include "GameData.hpp"
#include "random.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
extern char gDungeonCoursePath[];
extern char gDungeonMatchPath[];
extern char gDungeonTreasurePath[];
void _ZN15CDungeonManager13releaseCourseEv(void);
void _ZN15CDungeonManager13buildMainPathEPiiiii(void);
void _ZN15CDungeonManager17expandBranchRoomsEv(void);
void _ZN15CDungeonManager16assignRoomEventsEv(void);
void _ZN10CAllocator8allocateEm(void);
void _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih(void);
void _ZN6Random5RandBEm(void);
}
#endif

static inline size_t ReadDungeonFile(const char *path, void **dest, s32 offset, size_t size)
{
    if (gAllocator.fileIO != NULL) {
        return gAllocator.fileIO->readDirect(path, dest, &gAllocator, offset, size, FALSE, 1);
    }
    return 0;
}

CDungeonManager::CDungeonManager()
{
    this->course = NULL;
}

#ifdef NONMATCHING
void CDungeonManager::startCourse(int courseType)
{
    int chapterIdx = gGameData.saveGameData.userData.chapterNo - 1;
    if (chapterIdx < 0 || chapterIdx > 15) {
        chapterIdx = 0;
    }

    this->releaseCourse();

    this->course = (SDungeonCourse *)gAllocator.allocate(sizeof(SDungeonCourse));
    MI_CpuFill8(this->course, 0, sizeof(SDungeonCourse));
    this->course->courseType = (u8)courseType;

    void *dest = this->course;
    ReadDungeonFile("/data_iz/script/dgncrs.dat", &dest,
                    (chapterIdx * 9 + courseType) * sizeof(SDungeonCourseHeader),
                    sizeof(SDungeonCourseHeader));

    dest = this->matchEntries;
    ReadDungeonFile("/data_iz/script/dgnmatch.dat", &dest,
                    (this->course->header.matchTableId - 1) * sizeof(this->matchEntries),
                    sizeof(this->matchEntries));

    dest = this->treasureEntries;
    ReadDungeonFile("/data_iz/script/dgntreasure.dat", &dest,
                    (this->course->header.treasureTableId - 1) * sizeof(this->treasureEntries),
                    sizeof(this->treasureEntries));

    this->course->width = this->course->header.width;
    this->course->height = this->course->header.height;
    this->course->pathLength = this->course->header.pathLength;
    this->course->roomCount = this->course->header.roomCount;

    if (this->course->roomCount < this->course->pathLength) {
        this->releaseCourse();
        return;
    }
    if (this->course->height > this->course->pathLength) {
        this->releaseCourse();
        return;
    }

    int dirCounts[4];
    int prevDirCounts[4];
    for (int i = 0; i < 4; i++) {
        prevDirCounts[i] = 0;
    }

    for (;;) {
        this->course->startPos.x = (u8)Random::RandB(this->course->width);
        this->course->startPos.y = (u8)(this->course->height - 1);
        this->course->cells[this->course->startPos.x][this->course->startPos.y].depth = 0;
        this->course->cells[this->course->startPos.x][this->course->startPos.y].flags = 0x0103;

        int maxDx = this->course->pathLength - this->course->height;
        int minGoalX = this->course->startPos.x - maxDx;
        int maxGoalX = this->course->startPos.x + maxDx;
        if (minGoalX < 0) {
            minGoalX = 0;
        }
        if (maxGoalX > this->course->width) {
            maxGoalX = this->course->width;
        }

        if (minGoalX == maxGoalX) {
            this->course->goalPos.x = minGoalX;
        } else {
            this->course->goalPos.x = (u8)(minGoalX + Random::RandB(maxGoalX - minGoalX));
        }
        this->course->goalPos.y = 1;

        int dx = this->course->goalPos.x - this->course->startPos.x;
        if (dx < 0) {
            dx = -dx;
        }
        if (((this->course->pathLength - ((this->course->height - 1) + dx)) & 1) != 0) {
            if (this->course->goalPos.x != 0) {
                this->course->goalPos.x--;
            } else {
                this->course->goalPos.x++;
            }
        }

        this->course->cells[this->course->goalPos.x][this->course->goalPos.y].depth = this->course->pathLength - 1;
        this->course->cells[this->course->goalPos.x][this->course->goalPos.y].flags = 0x0203;
        this->course->cells[this->course->goalPos.x][this->course->goalPos.y].doors = 1;

        this->course->cells[this->course->goalPos.x][this->course->goalPos.y - 1].depth = this->course->pathLength;
        this->course->cells[this->course->goalPos.x][this->course->goalPos.y - 1].flags = 0x5003;
        this->course->cells[this->course->goalPos.x][this->course->goalPos.y - 1].doors = 4;

        for (int i = 0; i < 4; i++) {
            dirCounts[i] = 0;
        }

        dirCounts[0] = this->course->height - 1;
        int signedDx = this->course->goalPos.x - this->course->startPos.x;
        if (signedDx >= 0) {
            dirCounts[1] = signedDx;
        } else {
            dirCounts[3] = -signedDx;
        }

        int absDx = signedDx < 0 ? -signedDx : signedDx;
        int extraSteps = this->course->pathLength - ((this->course->height - 1) + absDx);
        for (int i = 0; i < 2; i++) {
            if (extraSteps > 0) {
                dirCounts[1]++;
                dirCounts[3]++;
                extraSteps -= 2;
            }
        }
        while (extraSteps > 0) {
            if (Random::RandB(2) & 1) {
                dirCounts[0]++;
                dirCounts[2]++;
            } else {
                dirCounts[1]++;
                dirCounts[3]++;
            }
            extraSteps -= 2;
        }

        if (prevDirCounts[0] == dirCounts[0] &&
            prevDirCounts[1] == dirCounts[1] &&
            prevDirCounts[2] == dirCounts[2] &&
            prevDirCounts[3] == dirCounts[3]) {
            continue;
        }

        if (this->buildMainPath(dirCounts, this->course->startPos.x, this->course->startPos.y, 0, 0)) {
            break;
        }

        for (int i = 0; i < 4; i++) {
            prevDirCounts[i] = dirCounts[i];
        }
    }

    this->course->cells[this->course->startPos.x][this->course->startPos.y].doors &= ~4;
    this->expandBranchRooms();
    this->assignRoomEvents();
    this->course->curPos = this->course->startPos;
}
#else
asm void CDungeonManager::startCourse(int courseType)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0x34
    ldr r2, =gGameData
    mov r4, r0
    ldrb r0, [r2, #0x50a]
    mov r9, r1
    mov r6, #1
    subs r8, r0, #1
    mov r7, #0
    bmi clampChapter
    cmp r8, #0xf
    ble chapterReady
clampChapter:
    mov r8, #0
chapterReady:
    mov r0, r4
    bl _ZN15CDungeonManager13releaseCourseEv
    ldr r5, =gAllocator
    ldr r10, =0x00000444
    mov r0, r5
    mov r1, r10
    bl _ZN10CAllocator8allocateEm
    mov r1, r7
    mov r2, r10
    str r0, [r4]
    bl MI_CpuFill8
    ldr r0, [r4]
    add r2, r8, r8, lsl #3
    strb r9, [r0, #0x43c]
    ldr r1, [r4]
    ldr r0, [r5]
    str r1, [sp, #0x10]
    add r3, r9, r2
    cmp r0, #0
    ldr r1, =gDungeonCoursePath
    beq readMatchTable
    mov r0, #0x14
    mul r2, r3, r0
    str r2, [sp]
    stmib sp, {r0, r7}
    mov r0, #1
    str r0, [sp, #0xc]
    ldr r0, [r5]
    add r2, sp, #0x10
    mov r3, r5
    bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
readMatchTable:
    add r0, r4, #4
    str r0, [sp, #0x10]
    ldr r0, [r4]
    ldr r3, =gAllocator
    ldrh r1, [r0, #0x10]
    ldr r0, [r3]
    sub r1, r1, #1
    cmp r0, #0
    mov r0, r1, lsl #8
    ldr r1, =gDungeonMatchPath
    beq readTreasureTable
    str r0, [sp]
    mov r0, #0x100
    stmib sp, {r0, r7}
    str r6, [sp, #0xc]
    ldr r0, [r3]
    add r2, sp, #0x10
    bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
readTreasureTable:
    add r0, r4, #0x104
    str r0, [sp, #0x10]
    ldr r0, [r4]
    ldr r3, =gAllocator
    ldrh r2, [r0, #0x12]
    ldr r1, [r3]
    mov r0, #0x30
    sub r2, r2, #1
    mul r5, r2, r0
    cmp r1, #0
    ldr r1, =gDungeonTreasurePath
    beq copyHeaderFields
    str r5, [sp]
    stmib sp, {r0, r7}
    str r6, [sp, #0xc]
    ldr r0, [r3]
    add r2, sp, #0x10
    bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
copyHeaderFields:
    ldr r1, [r4]
    ldrb r0, [r1]
    strb r0, [r1, #0x43d]
    ldr r1, [r4]
    ldrb r0, [r1, #1]
    strb r0, [r1, #0x43e]
    ldr r1, [r4]
    ldrb r0, [r1, #2]
    strb r0, [r1, #0x43f]
    ldr r1, [r4]
    ldrb r0, [r1, #3]
    strb r0, [r1, #0x440]
    ldr r2, [r4]
    ldrb r0, [r2, #0x440]
    ldrb r1, [r2, #0x43f]
    cmp r0, r1
    bhs checkHeight
    mov r0, r4
    bl _ZN15CDungeonManager13releaseCourseEv
    add sp, sp, #0x34
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
checkHeight:
    ldrb r0, [r2, #0x43e]
    cmp r0, r1
    bls initPrevDirs
    mov r0, r4
    bl _ZN15CDungeonManager13releaseCourseEv
    add sp, sp, #0x34
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
initPrevDirs:
    str r7, [sp, #0x20]
    str r7, [sp, #0x1c]
    str r7, [sp, #0x18]
    str r7, [sp, #0x14]
generateLoop:
    ldr r0, [r4]
    ldrb r0, [r0, #0x43d]
    bl _ZN6Random5RandBEm
    ldr r1, [r4]
    and r0, r0, #0xff
    str r0, [r1, #0x424]
    ldr r1, [r4]
    ldr r3, =0x00000103
    ldrb r0, [r1, #0x43e]
    sub r0, r0, #1
    and r0, r0, #0xff
    str r0, [r1, #0x428]
    ldr r2, [r4]
    ldr r1, [r2, #0x424]
    ldr r0, [r2, #0x428]
    add r1, r2, r1, lsl #6
    add r0, r1, r0, lsl #2
    strb r7, [r0, #0x25]
    ldr r2, [r4]
    ldr r1, [r2, #0x424]
    ldr r0, [r2, #0x428]
    add r1, r2, r1, lsl #6
    add r0, r1, r0, lsl #2
    strh r3, [r0, #0x26]
    ldr r2, [r4]
    ldrb r1, [r2, #0x43f]
    ldrb r0, [r2, #0x43e]
    ldr r2, [r2, #0x424]
    sub r0, r1, r0
    subs r5, r2, r0
    add r8, r2, r0
    ldr r0, [r4]
    movmi r5, r7
    ldrb r0, [r0, #0x43d]
    cmp r8, r0
    movgt r8, r0
    cmp r5, r8
    ldreq r0, [r4]
    streq r5, [r0, #0x42c]
    beq setGoalY
    sub r0, r8, r5
    bl _ZN6Random5RandBEm
    add r1, r5, r0
    ldr r0, [r4]
    and r1, r1, #0xff
    str r1, [r0, #0x42c]
setGoalY:
    ldr r0, [r4]
    str r6, [r0, #0x430]
    ldr r0, [r4]
    ldr r2, [r4]
    ldr r1, [r0, #0x42c]
    ldr r0, [r0, #0x424]
    subs r3, r1, r0
    ldrb r1, [r2, #0x43e]
    ldrb r0, [r2, #0x43f]
    rsbmi r3, r3, #0
    sub r1, r1, #1
    add r1, r1, r3
    sub r0, r0, r1
    tst r0, #1
    beq writeGoalCells
    ldr r0, [r2, #0x42c]
    cmp r0, #0
    subne r0, r0, #1
    strne r0, [r2, #0x42c]
    addeq r0, r0, #1
    streq r0, [r2, #0x42c]
writeGoalCells:
    ldr r5, [r4]
    ldr r3, =0x00000203
    ldrb r2, [r5, #0x43f]
    ldr r1, [r5, #0x42c]
    ldr r0, [r5, #0x430]
    add r1, r5, r1, lsl #6
    sub r2, r2, #1
    add r0, r1, r0, lsl #2
    strb r2, [r0, #0x25]
    ldr r2, [r4]
    add r5, r3, #0x4e00
    ldr r1, [r2, #0x42c]
    ldr r0, [r2, #0x430]
    add r1, r2, r1, lsl #6
    add r0, r1, r0, lsl #2
    strh r3, [r0, #0x26]
    ldr r2, [r4]
    mov r3, #4
    ldr r1, [r2, #0x42c]
    ldr r0, [r2, #0x430]
    add r1, r2, r1, lsl #6
    add r0, r1, r0, lsl #2
    strb r6, [r0, #0x24]
    ldr r8, [r4]
    ldr r1, [r8, #0x42c]
    ldr r0, [r8, #0x430]
    ldrb r2, [r8, #0x43f]
    add r1, r8, r1, lsl #6
    sub r0, r0, #1
    add r0, r1, r0, lsl #2
    strb r2, [r0, #0x25]
    ldr r2, [r4]
    ldr r1, [r2, #0x42c]
    ldr r0, [r2, #0x430]
    add r1, r2, r1, lsl #6
    sub r0, r0, #1
    add r0, r1, r0, lsl #2
    strh r5, [r0, #0x26]
    ldr r2, [r4]
    ldr r1, [r2, #0x42c]
    ldr r0, [r2, #0x430]
    add r1, r2, r1, lsl #6
    sub r0, r0, #1
    add r0, r1, r0, lsl #2
    strb r3, [r0, #0x24]
    str r7, [sp, #0x30]
    str r7, [sp, #0x2c]
    str r7, [sp, #0x28]
    str r7, [sp, #0x24]
    ldr r2, [r4]
    ldrb r0, [r2, #0x43e]
    sub r0, r0, #1
    str r0, [sp, #0x24]
    ldr r1, [r2, #0x42c]
    ldr r0, [r2, #0x424]
    subs r8, r1, r0
    rsbmi r0, r8, #0
    strpl r8, [sp, #0x28]
    strmi r0, [sp, #0x30]
    ldr r1, [r4]
    cmp r8, #0
    ldrb r0, [r1, #0x43e]
    ldrb r1, [r1, #0x43f]
    rsblt r8, r8, #0
    sub r0, r0, #1
    add r0, r0, r8
    sub r8, r1, r0
    cmp r8, #0
    ble extraStepTwo
    ldr r1, [sp, #0x28]
    ldr r0, [sp, #0x30]
    add r1, r1, #1
    add r0, r0, #1
    str r1, [sp, #0x28]
    str r0, [sp, #0x30]
    sub r8, r8, #2
extraStepTwo:
    cmp r8, #0
    ble extraStepsLoopInit
    ldr r1, [sp, #0x28]
    ldr r0, [sp, #0x30]
    add r1, r1, #1
    add r0, r0, #1
    str r1, [sp, #0x28]
    str r0, [sp, #0x30]
    sub r8, r8, #2
extraStepsLoopInit:
    mov r5, #2
    b extraStepsCheck
extraStepsLoop:
    mov r0, r5
    bl _ZN6Random5RandBEm
    tst r0, #1
    beq extraHorizontal
    ldr r1, [sp, #0x24]
    ldr r0, [sp, #0x2c]
    add r1, r1, #1
    add r0, r0, #1
    str r1, [sp, #0x24]
    str r0, [sp, #0x2c]
    b extraStepsDec
extraHorizontal:
    ldr r1, [sp, #0x28]
    ldr r0, [sp, #0x30]
    add r1, r1, #1
    add r0, r0, #1
    str r1, [sp, #0x28]
    str r0, [sp, #0x30]
extraStepsDec:
    sub r8, r8, #2
extraStepsCheck:
    cmp r8, #0
    bgt extraStepsLoop
    ldr r1, [sp, #0x14]
    ldr r0, [sp, #0x24]
    cmp r1, r0
    ldreq r1, [sp, #0x18]
    ldreq r0, [sp, #0x28]
    cmpeq r1, r0
    ldreq r1, [sp, #0x1c]
    ldreq r0, [sp, #0x2c]
    cmpeq r1, r0
    bne tryBuildPath
    ldr r1, [sp, #0x20]
    ldr r0, [sp, #0x30]
    cmp r1, r0
    beq generateLoop
tryBuildPath:
    str r7, [sp]
    str r7, [sp, #4]
    ldr r0, [r4]
    add r1, sp, #0x24
    ldr r2, [r0, #0x424]
    ldr r3, [r0, #0x428]
    mov r0, r4
    bl _ZN15CDungeonManager13buildMainPathEPiiiii
    cmp r0, #0
    bne finishGenerate
    ldr r3, [sp, #0x24]
    ldr r2, [sp, #0x28]
    ldr r1, [sp, #0x2c]
    ldr r0, [sp, #0x30]
    str r3, [sp, #0x14]
    str r2, [sp, #0x18]
    str r1, [sp, #0x1c]
    str r0, [sp, #0x20]
    b generateLoop
finishGenerate:
    ldr r2, [r4]
    mov r0, r4
    ldr r1, [r2, #0x424]
    add r3, r2, #0x24
    ldr r2, [r2, #0x428]
    add r3, r3, r1, lsl #6
    ldrb r1, [r3, r2, lsl #2]
    and r1, r1, #0xfb
    strb r1, [r3, r2, lsl #2]
    bl _ZN15CDungeonManager17expandBranchRoomsEv
    mov r0, r4
    bl _ZN15CDungeonManager16assignRoomEventsEv
    ldr r2, [r4]
    ldr r1, [r2, #0x424]
    add r0, r2, #0x24
    str r1, [r2, #0x434]
    ldr r1, [r0, #0x404]
    add r0, r2, #0x34
    str r1, [r0, #0x404]
    add sp, sp, #0x34
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

void CDungeonManager::releaseCourse(void)
{
    if (this->course == NULL) {
        return;
    }
    gAllocator.deallocate(this->course);
    this->course = NULL;
    this->selectedMatchIdx = 0;
}

SDungeonCourse *CDungeonManager::getCourse(void)
{
    return this->course;
}

void CDungeonManager::moveDirection(int dir)
{
    switch (dir - 1) {
    case 0:
    case 4:
        this->course->curPos.y--;
        break;
    case 1:
        this->course->curPos.x++;
        break;
    case 2:
        this->course->curPos.y++;
        break;
    case 3:
        this->course->curPos.x--;
        break;
    }
}

void CDungeonManager::selectRoomMatch(void)
{
    if (this->course->cells[this->course->curPos.x][this->course->curPos.y].flags & 0x4000) {
        this->selectedMatchIdx = 0;
        return;
    }

    int order[32];
    for (int i = 0; i < 32; i++) {
        order[i] = i;
    }

    for (int i = 1; i < 31; i++) {
        int totalWeight = 0;
        for (int j = i; j < 32; j++) {
            totalWeight += this->matchEntries[order[j]].weight;
        }
        if (totalWeight == 0) {
            break;
        }
        int roll = Random::RandB(totalWeight);
        int pick;
        for (pick = i; pick < 31; pick++) {
            roll -= this->matchEntries[order[pick]].weight;
            if (roll <= 0) {
                break;
            }
        }
        int tmp = order[i];
        order[i] = order[pick];
        order[pick] = tmp;
    }

    int selected;
    for (selected = 1; selected < 31; selected++) {
        u16 gameId = this->matchEntries[order[selected]].gameId;
        if (gameId != 0 && gLogicThink.hasRecruitableGameUnit(gameId)) {
            break;
        }
    }
    this->selectedMatchIdx = (s16)order[selected];
}

u16 CDungeonManager::selectMatchCaptainUnit(void)
{
    u16 unitNo = this->matchEntries[this->selectedMatchIdx].unitNo;
    if (unitNo == 0) {
        SGameRecord record;
        STeamData teamData;
        if (!gLogicThink.readGameRecord(this->matchEntries[this->selectedMatchIdx].gameId, &record)) {
            return 0;
        }
        if (!gLogicThink.loadTeamData(record.teamId, &teamData)) {
            return 0;
        }

        int i;
        int count = 0;
        for (i = 0; i < 32; i++) {
            u16 candidate = teamData.memberEntries[i].unitNoBits & 0xFFF;
            if (candidate != 0 && !gActiveUnitMan->hasUnit(candidate, FALSE)) {
                count++;
            }
        }

        int pick = Random::RandB(count);
        for (int j = 0; j < 32; j++) {
            unitNo = teamData.memberEntries[j].unitNoBits & 0xFFF;
            if (unitNo != 0 && !gActiveUnitMan->hasUnit(unitNo, FALSE)) {
                if (pick == 0) {
                    break;
                }
                pick--;
            }
        }
    }
    this->matchEntries[this->selectedMatchIdx].unitNo = unitNo;
    return unitNo;
}

u16 CDungeonManager::getCurrentGameId(void)
{
    return this->matchEntries[this->selectedMatchIdx].gameId;
}

void CDungeonManager::selectRoomTreasure(void)
{
    int order[8];
    for (int i = 0; i < 8; i++) {
        order[i] = i;
    }

    for (int i = 0; i < 7; i++) {
        int totalWeight = 0;
        for (int j = i; j < 8; j++) {
            totalWeight += this->treasureEntries[order[j]].weight;
        }
        if (totalWeight == 0) {
            break;
        }
        int roll = Random::RandB(totalWeight);
        int pick;
        for (pick = i; pick < 7; pick++) {
            roll -= this->treasureEntries[order[pick]].weight;
            if (roll <= 0) {
                break;
            }
        }
        int tmp = order[i];
        order[i] = order[pick];
        order[pick] = tmp;
    }

    this->course->treasureItemId = this->treasureEntries[order[0]].itemId;
    this->course->treasureItemCount = this->treasureEntries[order[0]].itemCount;
}

#ifdef NONMATCHING
BOOL CDungeonManager::buildMainPath(int *dirCounts, int x, int y, int enterDir, int step)
{
    u8 enterMask = (u8)(1 << ((enterDir + 2) & 3));
    if (step >= this->course->pathLength - 2) {
        u8 exitMask = 0;
        if (this->course->goalPos.x == x && this->course->goalPos.y == y - 1) {
            this->course->cells[this->course->goalPos.x][this->course->goalPos.y].doors |= 4;
            exitMask = 1;
        } else if (this->course->goalPos.x == x - 1 && this->course->goalPos.y == y) {
            this->course->cells[this->course->goalPos.x][this->course->goalPos.y].doors |= 2;
            exitMask = 8;
        } else if (this->course->goalPos.x == x + 1 && this->course->goalPos.y == y) {
            this->course->cells[this->course->goalPos.x][this->course->goalPos.y].doors |= 8;
            exitMask = 2;
        }

        if (exitMask == 0) {
            return FALSE;
        }
        this->course->cells[x][y].flags = 3;
        this->course->cells[x][y].doors = (u8)(enterMask | exitMask);
        this->course->cells[x][y].depth = (u8)step;
        return TRUE;
    }

    int dirs[4];
    int i;
    u8 validDirs = 0xF;
    validDirs &= (u8)(~enterMask);
    if (x == 0 || this->course->cells[x - 1][y].flags != 0) {
        validDirs &= ~8;
    }
    if (x == this->course->width - 1 || this->course->cells[x + 1][y].flags != 0) {
        validDirs &= ~2;
    }
    if (y == 0 || this->course->cells[x][y - 1].flags != 0) {
        validDirs &= ~1;
    }
    if (y == this->course->height - 1 || this->course->cells[x][y + 1].flags != 0) {
        validDirs &= ~4;
    }
    for (int d = 0; d < 4; d++) {
        if (dirCounts[d] == 0) {
            validDirs &= (u8)~(1 << d);
        }
    }

    if (validDirs == 0) {
        return FALSE;
    }

    this->course->cells[x][y].flags |= 3;
    this->course->cells[x][y].doors = enterMask;
    this->course->cells[x][y].depth = (u8)step;

    for (i = 0; i < 4; i++) {
        dirs[i] = i;
    }
    for (i = 0; i < 3; i++) {
        int tmp = dirs[i];
        int pick = i + Random::RandB(4 - i);
        dirs[i] = dirs[pick];
        dirs[pick] = tmp;
    }

    for (i = 0; i < 4; i++) {
        int d = dirs[i];
        if (!(validDirs & (1 << d))) {
            continue;
        }
        int dy = 0;
        int dx = 0;
        switch (d) {
        case 0: dy = -1; break;
        case 1: dx = 1; break;
        case 2: dy = 1; break;
        case 3: dx = -1; break;
        }
        if (this->course->cells[x + dx][y + dy].flags & 1) {
            validDirs &= (u8)~(1 << d);
            continue;
        }
        dirCounts[d]--;
        if (this->buildMainPath(dirCounts, x + dx, y + dy, d, step + 1)) {
            break;
        }
        validDirs &= (u8)~(1 << d);
        dirCounts[d]++;
    }

    if (validDirs == 0) {
        MI_CpuFill8(&this->course->cells[x][y], 0, sizeof(SDungeonCell));
        return FALSE;
    }

    this->course->cells[x][y].doors |= (u8)(1 << dirs[i]);
    return TRUE;
}
#else
asm BOOL CDungeonManager::buildMainPath(int *dirCounts, int x, int y, int enterDir, int step)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x24
    mov r9, r0
    ldr r4, [sp, #0x48]
    ldr r0, [r9]
    ldr r6, [sp, #0x4c]
    add r4, r4, #2
    ldrb r7, [r0, #0x43f]
    and r5, r4, #3
    mov r4, #1
    str r6, [sp, #0x4c]
    mov r8, r1
    sub r10, r7, #2
    ldr r1, [sp, #0x4c]
    mov r5, r4, lsl r5
    mov r7, r2
    mov r6, r3
    cmp r1, r10
    and r2, r5, #0xff
    blt searchNeighbors
    ldr r5, [r0, #0x42c]
    mov r3, #0
    cmp r5, r7
    ldreq r1, [r0, #0x430]
    subeq r8, r6, #1
    cmpeq r1, r8
    bne checkGoalWest
    add r0, r0, #0x24
    add r5, r0, r5, lsl #6
    ldrb r0, [r5, r1, lsl #2]
    mov r3, r4
    orr r0, r0, #4
    strb r0, [r5, r1, lsl #2]
    b finishTerminalCell
checkGoalWest:
    sub r1, r7, #1
    cmp r5, r1
    ldreq r4, [r0, #0x430]
    cmpeq r4, r6
    bne checkGoalEast
    add r0, r0, #0x24
    add r1, r0, r5, lsl #6
    ldrb r0, [r1, r4, lsl #2]
    mov r3, #8
    orr r0, r0, #2
    b writeGoalDoor
checkGoalEast:
    add r1, r7, #1
    cmp r5, r1
    ldreq r4, [r0, #0x430]
    cmpeq r4, r6
    bne finishTerminalCell
    add r0, r0, #0x24
    add r1, r0, r5, lsl #6
    ldrb r0, [r1, r4, lsl #2]
    mov r3, #2
    orr r0, r0, #8
writeGoalDoor:
    strb r0, [r1, r4, lsl #2]
finishTerminalCell:
    cmp r3, #0
    addeq sp, sp, #0x24
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [r9]
    mov r1, #3
    add r0, r0, r7, lsl #6
    add r0, r0, r6, lsl #2
    strh r1, [r0, #0x26]
    ldr r0, [r9]
    orr r1, r2, r3
    add r0, r0, r7, lsl #6
    add r0, r0, r6, lsl #2
    strb r1, [r0, #0x24]
    ldr r1, [r9]
    mov r0, #1
    add r1, r1, r7, lsl #6
    add r2, r1, r6, lsl #2
    ldr r1, [sp, #0x4c]
    add sp, sp, #0x24
    strb r1, [r2, #0x25]
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
searchNeighbors:
    mvn r1, r2
    and r1, r1, #0xff
    cmp r7, #0
    and r5, r1, #0xf
    beq maskWest
    sub r1, r7, #1
    add r1, r0, r1, lsl #6
    add r1, r1, r6, lsl #2
    ldrh r1, [r1, #0x26]
    cmp r1, #0
    beq checkEast
maskWest:
    and r5, r5, #0xf7
checkEast:
    ldrb r1, [r0, #0x43d]
    sub r1, r1, #1
    cmp r7, r1
    beq maskEast
    add r1, r7, #1
    add r1, r0, r1, lsl #6
    add r1, r1, r6, lsl #2
    ldrh r1, [r1, #0x26]
    cmp r1, #0
    beq checkNorth
maskEast:
    and r5, r5, #0xfd
checkNorth:
    cmp r6, #0
    beq maskNorth
    add r3, r0, r7, lsl #6
    sub r1, r6, #1
    add r1, r3, r1, lsl #2
    ldrh r1, [r1, #0x26]
    cmp r1, #0
    beq checkSouth
maskNorth:
    and r5, r5, #0xfe
checkSouth:
    ldrb r1, [r0, #0x43e]
    sub r1, r1, #1
    cmp r6, r1
    beq maskSouth
    add r3, r0, r7, lsl #6
    add r1, r6, #1
    add r1, r3, r1, lsl #2
    ldrh r1, [r1, #0x26]
    cmp r1, #0
    beq filterDirCounts
maskSouth:
    and r5, r5, #0xfb
filterDirCounts:
    mov r4, #0
    mov r3, #1
filterLoop:
    ldr r1, [r8, r4, lsl #2]
    cmp r1, #0
    mvneq r1, r3, lsl r4
    andeq r1, r1, #0xff
    add r4, r4, #1
    andeq r5, r5, r1
    cmp r4, #4
    blt filterLoop
    cmp r5, #0
    addeq sp, sp, #0x24
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r0, r0, #0x26
    add r4, r0, r7, lsl #6
    mov r3, r6, lsl #2
    ldrh r1, [r4, r3]
    mov r0, #0
    orr r1, r1, #3
    strh r1, [r4, r3]
    ldr r1, [r9]
    add r1, r1, r7, lsl #6
    add r1, r1, r6, lsl #2
    strb r2, [r1, #0x24]
    ldr r1, [r9]
    add r1, r1, r7, lsl #6
    add r2, r1, r6, lsl #2
    ldr r1, [sp, #0x4c]
    strb r1, [r2, #0x25]
    add r1, sp, #0x14
initDirsLoop:
    str r0, [r1, r0, lsl #2]
    add r0, r0, #1
    cmp r0, #4
    blt initDirsLoop
    mov r4, #0
    add r11, sp, #0x14
shuffleDirsLoop:
    rsb r0, r4, #4
    ldr r10, [r11, r4, lsl #2]
    bl _ZN6Random5RandBEm
    add r1, r4, r0
    ldr r0, [r11, r1, lsl #2]
    str r0, [r11, r4, lsl #2]
    add r4, r4, #1
    str r10, [r11, r1, lsl #2]
    cmp r4, #3
    blt shuffleDirsLoop
    mov r0, r6, lsl #2
    add r0, r0, r7, lsl #6
    str r0, [sp, #0xc]
    ldr r0, [sp, #0x4c]
    mov r11, #1
    add r0, r0, #1
    str r0, [sp, #0x10]
    mvn r0, #0
    mov r10, #0
    str r0, [sp, #8]
tryDirsLoop:
    add r0, sp, #0x14
    ldr r4, [r0, r10, lsl #2]
    tst r5, r11, lsl r4
    beq nextDir
    mov r1, #0
    cmp r4, #3
    mov r0, r1
    addls pc, pc, r4, lsl #2
    b checkNeighborCell
    b stepNorth
    b stepEast
    b stepSouth
    b stepWest
stepNorth:
    ldr r1, [sp, #8]
    b checkNeighborCell
stepEast:
    mov r0, r11
    b checkNeighborCell
stepSouth:
    mov r1, r11
    b checkNeighborCell
stepWest:
    ldr r0, [sp, #8]
checkNeighborCell:
    ldr r3, [r9]
    ldr r2, [sp, #0xc]
    add r2, r3, r2
    add r2, r2, r0, lsl #6
    add r2, r2, r1, lsl #2
    ldrh r2, [r2, #0x26]
    tst r2, #1
    mvnne r0, r11, lsl r4
    andne r0, r0, #0xff
    andne r5, r5, r0
    bne nextDir
    add r3, r6, r1
    ldr r1, [r8, r4, lsl #2]
    add r2, r7, r0
    sub r1, r1, #1
    str r1, [r8, r4, lsl #2]
    ldr r1, [sp, #0x10]
    str r4, [sp]
    str r1, [sp, #4]
    mov r0, r9
    mov r1, r8
    bl _ZN15CDungeonManager13buildMainPathEPiiiii
    cmp r0, #0
    bne doneDirsLoop
    mvn r0, r11, lsl r4
    and r0, r0, #0xff
    and r5, r5, r0
    ldr r0, [r8, r4, lsl #2]
    add r0, r0, #1
    str r0, [r8, r4, lsl #2]
nextDir:
    add r10, r10, #1
    cmp r10, #4
    blt tryDirsLoop
doneDirsLoop:
    cmp r5, #0
    mov r4, #0
    bne commitExitDoor
    ldr r0, [r9]
    mov r1, r4
    add r0, r0, #0x24
    add r0, r0, r7, lsl #6
    add r0, r0, r6, lsl #2
    mov r2, #4
    bl MI_CpuFill8
    add sp, sp, #0x24
    mov r0, r4
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
commitExitDoor:
    ldr r1, [r9]
    add r0, sp, #0x14
    add r1, r1, #0x24
    add r3, r1, r7, lsl #6
    ldr r1, [r0, r10, lsl #2]
    mov r0, #1
    mov r1, r0, lsl r1
    ldrb r2, [r3, r6, lsl #2]
    and r1, r1, #0xff
    orr r1, r2, r1
    strb r1, [r3, r6, lsl #2]
    add sp, sp, #0x24
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CDungeonManager::expandBranchRooms(void)
{
    int rooms[256];
    int dirs[4];
    int roomCount = 0;
    int x, y;

    for (y = 0; y < 16; y++) {
        for (x = 0; x < 16; x++) {
            u16 flags = this->course->cells[x][y].flags;
            if ((flags & 1) && !(flags & 0x4000)) {
                rooms[roomCount++] = x + (y << 4);
            }
        }
    }

    while (roomCount < this->course->roomCount) {
        int cell = rooms[Random::RandB(roomCount)];
        x = cell % 16;
        y = cell / 16;
        int i;

        for (i = 0; i < 4; i++) {
            dirs[i] = i;
        }
        for (i = 0; i < 3; i++) {
            int tmp = dirs[i];
            int pick = i + Random::RandB(4 - i);
            dirs[i] = dirs[pick];
            dirs[pick] = tmp;
        }

        for (i = 0; i < 4; i++) {
            int d = dirs[i];
            int mask = 1 << d;
            if (this->course->cells[x][y].doors & mask) {
                continue;
            }
            int dy = 0;
            int dx = 0;
            switch (d) {
            case 0: dy = -1; break;
            case 1: dx = 1; break;
            case 2: dy = 1; break;
            case 3: dx = -1; break;
            }
            int nx = x + dx;
            if (nx < 0 || nx >= this->course->width) {
                continue;
            }
            int ny = y + dy;
            if (ny < 0 || ny >= this->course->height) {
                continue;
            }
            if (this->course->cells[x + dx][y + dy].flags & 0x4000) {
                continue;
            }
            if (this->course->cells[x + dx][y + dy].flags & 2) {
                if (this->course->cells[x][y].flags & 2) {
                    continue;
                }
                if (this->course->cells[x + dx][y + dy].depth < this->course->cells[x][y].depth + 1) {
                    continue;
                }
            }
            if (this->course->cells[x + dx][y + dy].flags & 1) {
                int diff = this->course->cells[x + dx][y + dy].depth - this->course->cells[x][y].depth;
                if (diff < 0) {
                    diff = -diff;
                }
                if (diff > 2) {
                    continue;
                }
            }

            this->course->cells[x][y].doors |= (u8)mask;
            this->course->cells[nx][ny].doors |= (u8)(1 << ((d + 2) & 3));
            if (!(this->course->cells[nx][ny].flags & 1)) {
                this->course->cells[nx][ny].depth = this->course->cells[x][y].depth + 1;
                rooms[roomCount++] = nx + (ny << 4);
                this->course->cells[nx][ny].flags = 1;
            }
            break;
        }
    }
}
#else
asm void CDungeonManager::expandBranchRooms(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x24
    sub sp, sp, #0x400
    mov r4, #0
    str r0, [sp]
    mov r6, r4
    mov r3, r4
    add r1, sp, #0x24
collectY:
    ldr r0, [sp]
    mov r5, r3
    ldr r7, [r0]
    add r2, r7, r6, lsl #2
collectX:
    add r0, r2, r5, lsl #6
    ldrh r0, [r0, #0x26]
    tst r0, #1
    beq nextCollectX
    tst r0, #0x4000
    addeq r0, r5, r6, lsl #4
    streq r0, [r1, r4, lsl #2]
    addeq r4, r4, #1
nextCollectX:
    add r5, r5, #1
    cmp r5, #0x10
    blt collectX
    add r6, r6, #1
    cmp r6, #0x10
    blt collectY
    ldrb r0, [r7, #0x440]
    cmp r4, r0
    addge sp, sp, #0x24
    addge sp, sp, #0x400
    ldmgefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
expandLoop:
    mov r0, r4
    bl _ZN6Random5RandBEm
    add r1, sp, #0x24
    ldr r3, [r1, r0, lsl #2]
    mov r5, #0
    mov r1, r3, lsr #0x1f
    mov r2, r3, asr #3
    rsb r0, r1, r3, lsl #28
    add r0, r1, r0, ror #28
    add r2, r3, r2, lsr #28
    str r0, [sp, #4]
    mov r0, r2, asr #4
    str r0, [sp, #8]
    add r0, sp, #0x14
initExpandDirs:
    str r5, [r0, r5, lsl #2]
    add r5, r5, #1
    cmp r5, #4
    blt initExpandDirs
    mov r7, #0
    add r5, sp, #0x14
shuffleExpandDirs:
    rsb r0, r7, #4
    ldr r6, [r5, r7, lsl #2]
    bl _ZN6Random5RandBEm
    add r1, r7, r0
    ldr r0, [r5, r1, lsl #2]
    str r0, [r5, r7, lsl #2]
    add r7, r7, #1
    str r6, [r5, r1, lsl #2]
    cmp r7, #3
    blt shuffleExpandDirs
    ldr r0, [sp]
    mov r7, #0
    ldr r12, [r0]
    ldr r0, [sp, #4]
    mov r11, #1
    add r1, r12, r0, lsl #6
    ldr r0, [sp, #8]
    add r2, r1, r0, lsl #2
    ldrb r0, [r2, #0x24]
    mvn r1, #0
    str r0, [sp, #0x10]
tryExpandDir:
    add r0, sp, #0x14
    ldr r6, [r0, r7, lsl #2]
    ldr r0, [sp, #0x10]
    mov r3, r11, lsl r6
    str r3, [sp, #0xc]
    tst r3, r0
    bne nextExpandDir
    mov r9, #0
    cmp r6, #3
    mov r8, r9
    addls pc, pc, r6, lsl #2
    b checkExpandBounds
    b expandNorth
    b expandEast
    b expandSouth
    b expandWest
expandNorth:
    mov r9, r1
    b checkExpandBounds
expandEast:
    mov r8, r11
    b checkExpandBounds
expandSouth:
    mov r9, r11
    b checkExpandBounds
expandWest:
    mov r8, r1
checkExpandBounds:
    ldr r0, [sp, #4]
    adds lr, r0, r8
    bmi nextExpandDir
    ldrb r0, [r12, #0x43d]
    cmp lr, r0
    bge nextExpandDir
    ldr r0, [sp, #8]
    adds r5, r0, r9
    bmi nextExpandDir
    ldrb r0, [r12, #0x43e]
    cmp r5, r0
    bge nextExpandDir
    add r0, r2, r8, lsl #6
    add r10, r0, r9, lsl #2
    ldrh r3, [r10, #0x26]
    tst r3, #0x4000
    bne nextExpandDir
    tst r3, #2
    beq checkActiveDepth
    ldrh r0, [r2, #0x26]
    tst r0, #2
    bne nextExpandDir
    ldrb r10, [r10, #0x25]
    ldrb r0, [r2, #0x25]
    add r0, r0, #1
    cmp r10, r0
    blt nextExpandDir
checkActiveDepth:
    tst r3, #1
    beq linkBranchRoom
    add r0, r2, r8, lsl #6
    add r0, r0, r9, lsl #2
    ldrb r3, [r0, #0x25]
    ldrb r0, [r2, #0x25]
    subs r0, r3, r0
    rsbmi r0, r0, #0
    cmp r0, #2
    bgt nextExpandDir
linkBranchRoom:
    ldr r0, [sp, #4]
    add r1, r12, r0, lsl #6
    ldr r0, [sp, #8]
    add r3, r1, r0, lsl #2
    ldr r0, [sp, #0xc]
    ldrb r2, [r3, #0x24]
    and r0, r0, #0xff
    add r1, r6, #2
    orr r0, r2, r0
    strb r0, [r3, #0x24]
    ldr r0, [sp]
    ldr r2, [r0]
    and r0, r1, #3
    add r1, r2, lr, lsl #6
    add r3, r1, r5, lsl #2
    mov r1, #1
    mov r0, r1, lsl r0
    ldrb r2, [r3, #0x24]
    and r0, r0, #0xff
    orr r0, r2, r0
    strb r0, [r3, #0x24]
    ldr r0, [sp]
    ldr r3, [r0]
    add r0, r3, lr, lsl #6
    add r0, r0, r5, lsl #2
    ldrh r2, [r0, #0x26]
    tst r2, #1
    bne checkExpandDone
    ldr r2, [sp, #4]
    add r3, r3, r2, lsl #6
    ldr r2, [sp, #8]
    add r2, r3, r2, lsl #2
    ldrb r6, [r2, #0x25]
    add r2, sp, #0x24
    add r3, lr, r5, lsl #4
    add r6, r6, #1
    strb r6, [r0, #0x25]
    ldr r0, [sp]
    str r3, [r2, r4, lsl #2]
    ldr r0, [r0]
    add r4, r4, #1
    add r0, r0, lr, lsl #6
    add r0, r0, r5, lsl #2
    strh r1, [r0, #0x26]
    b checkExpandDone
nextExpandDir:
    add r7, r7, #1
    cmp r7, #4
    blt tryExpandDir
checkExpandDone:
    ldr r0, [sp]
    ldr r0, [r0]
    ldrb r0, [r0, #0x440]
    cmp r4, r0
    blt expandLoop
    add sp, sp, #0x24
    add sp, sp, #0x400
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CDungeonManager::assignRoomEvents(void)
{
    u16 events[256];
    int i;
    for (i = 0; i < this->course->header.treasureRoomCount; i++) {
        events[i] = 0x1000;
    }
    for (; i < this->course->header.roomCount; i++) {
        events[i] = 0x2000;
    }

    for (i = 0; i < this->course->header.roomCount - 1; i++) {
        u16 tmp = events[i];
        int pick = i + Random::RandB(this->course->header.roomCount - i);
        events[i] = events[pick];
        events[pick] = tmp;
    }

    int idx = 0;
    for (int y = 0; y < 16; y++) {
        for (int x = 0; x < 16; x++) {
            if ((this->course->cells[x][y].flags & 1) && !(this->course->cells[x][y].flags & 0x4000)) {
                this->course->cells[x][y].flags |= events[idx++];
            }
        }
    }
}
#else
asm void CDungeonManager::assignRoomEvents(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x200
    mov r7, r0
    ldr r3, [r7]
    mov r4, #0
    ldrb r5, [r3, #4]
    cmp r5, #0
    ble fillBattleEvents
    mov r2, #0x1000
    add r0, sp, #0
fillTreasureLoop:
    mov r1, r4, lsl #1
    add r4, r4, #1
    strh r2, [r0, r1]
    cmp r4, r5
    blt fillTreasureLoop
fillBattleEvents:
    ldrb r0, [r3, #3]
    cmp r4, r0
    bge shuffleEventsInit
    mov r3, #0x2000
    add r1, sp, #0
fillBattleLoop:
    mov r2, r4, lsl #1
    add r4, r4, #1
    strh r3, [r1, r2]
    cmp r4, r0
    blt fillBattleLoop
shuffleEventsInit:
    sub r1, r0, #1
    cmp r1, #0
    mov r6, #0
    ble assignLoopInit
    add r4, sp, #0
shuffleEventsLoop:
    mov r1, r6, lsl #1
    sub r0, r0, r6
    ldrh r5, [r4, r1]
    bl _ZN6Random5RandBEm
    add r1, r6, r0
    ldr r0, [r7]
    mov r12, r1, lsl #1
    ldrb r0, [r0, #3]
    mov r2, r6, lsl #1
    ldrh r3, [r4, r12]
    add r6, r6, #1
    sub r1, r0, #1
    strh r3, [r4, r2]
    strh r5, [r4, r12]
    cmp r6, r1
    blt shuffleEventsLoop
assignLoopInit:
    mov r6, #0
    mov r5, r6
    add r1, sp, #0
    mov r4, r6
assignYLoop:
    mov r12, r4
assignXLoop:
    ldr r0, [r7]
    add r0, r0, r5, lsl #2
    add r3, r0, r12, lsl #6
    ldrh r2, [r3, #0x26]
    tst r2, #1
    beq nextAssignX
    tst r2, #0x4000
    moveq r0, r6, lsl #1
    ldreqh r0, [r1, r0]
    addeq r6, r6, #1
    orreq r0, r2, r0
    streqh r0, [r3, #0x26]
nextAssignX:
    add r12, r12, #1
    cmp r12, #0x10
    blt assignXLoop
    add r5, r5, #1
    cmp r5, #0x10
    blt assignYLoop
    add sp, sp, #0x200
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif
