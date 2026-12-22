// clang-format off
#include "CPlayLoader.hpp"

#include <nitro.h>
#include <stdarg.h>
#include <stdlib.h>

#include "CAllocator.hpp"
#include "CFileIO.hpp"
#include "CLogicThink.hpp"
#include "CRpgWorld.hpp"
#include "CUnitMan.hpp"
#include "CUtilGame.hpp"
#include "GameData.hpp"
#include "filesystem.hpp"
#include "gamemodes.hpp"
#include "graphics.hpp"
#include "movieplayer.hpp"

#include "init/arm9_init.hpp"
// clang-format on

void ResetSystemWithFade(int resetParam, BOOL toWhite);

void CPlayLoader::init(void)
{
    FileSystem::SetNextArena(1);
    gSceneArchives[0] = FileSystem::OpenArchiveDirect(NULL, "pic3d/common");
    gSceneArchives[9] = FileSystem::OpenArchiveDirect(NULL, "spr/efct/efct");
    this->direction.init();
    this->enabled = TRUE;
    this->active = FALSE;
    this->loadedSlotMask = 0;
    this->state = EVENT_STATE_IDLE;
    MI_CpuFill8(this->queue, 0, sizeof(this->queue));
    this->tail = 0;
    this->head = this->tail;
    this->scriptManager.init();
    this->scriptManager.loadScript(0, 2, 0, 0);
    const char *path = "/data_iz/script/treasurebox.dat";
    void *header = &this->treasureBoxHeader;
    if (gAllocator.fileIO) {
        gAllocator.fileIO->readDirect(path, &header, &gAllocator, 0, 4, FALSE, 1);
    }
}

#ifdef NONMATCHING
#pragma opt_rotateloops off
BOOL CPlayLoader::update(EngineSelect engine)
{
    if (engine == ENGINE_SUB) {
        return FALSE;
    }
    if (!this->enabled) {
        return FALSE;
    }
    SEventQueueEntry *entry = &this->queue[this->head];
    switch (this->state) {
        case EVENT_STATE_IDLE:
            this->bindDirection(NULL, NULL);
            if (entry->functionNo == 0) {
                if (GetCurrentMode() != GAME_MODE_ADVENTURE) {
                    return FALSE;
                }
                if (!this->screenManager) {
                    return FALSE;
                }
                this->bindDirection(&this->direction, this->screenManager);
                if (static_cast<CAdventureScreenManager *>(this->screenManager)->getFieldMode() == 9) {
                    s32 fades[3] = {FADE_NONE, FADE_TO_BLACK, FADE_TO_WHITE};
                    fades[0] = gScreenFades[ENGINE_MAIN].type;
                    if (abs(gScreenFades[ENGINE_MAIN].brightness) == 256 / gScreenFades[ENGINE_MAIN].delta * gScreenFades[ENGINE_MAIN].delta &&
                        (fades[0] == fades[1] || fades[0] == fades[2]))
                    {
                        for (int i = 0; i < 3; i++) {
                            this->scriptManager.stopFunctionSlot(i);
                        }
                    }
                }
                this->direction.update();
                this->scriptManager.update();
                return FALSE;
            }
            if (!this->active) {
                return FALSE;
            }
            this->state++;
        case EVENT_STATE_START:
            this->scriptManager.startFunction(&this->direction, entry->slot, entry->start, NULL);
            this->direction.start(this->screenManager, entry->slot != 0);
            this->fadeInAfter = TRUE;
            this->state++;
        case EVENT_STATE_RUN:
            if (this->skipRequested) {
                if (Graphics::IsMainBrightAdjusted()) {
                    this->fadeInAfter = FALSE;
                }
                this->screenManager->fadeMainBlack();
                this->state = EVENT_STATE_SKIP;
                break;
            }
            if (this->paused) {
                break;
            }
            this->direction.update();
            if (!this->scriptManager.update()) {
                this->state++;
            }
            break;
        case EVENT_STATE_FINISH: {
            this->scriptManager.stopActiveThread();
            this->direction.stop();
            int functionNo = entry->functionNo;
            if (this->queue[this->head].functionNo == EVENT_FUNCTION_WORLD_NOTIFY) {
                gRpgWorld.notifyEventEnd();
            }
            if (entry->slot >= 11) {
                this->scriptManager.unloadScript(entry->slot);
            }
            MI_CpuFill8(&this->queue[this->head], 0, sizeof(SEventQueueEntry));
            this->state = EVENT_STATE_START;
            this->head++;
            this->head &= 7;
            if (this->queue[this->head].functionNo != 0) {
                break;
            }
            if (!this->skipRequested) {
                if (functionNo == EVENT_FUNCTION_FALLBACK || functionNo == EVENT_FUNCTION_TRIGGER_2 ||
                    functionNo == EVENT_FUNCTION_TRIGGER_1 || functionNo == EVENT_FUNCTION_FOLLOW_UP)
                {
                    this->fadeInAfter = FALSE;
                }
            }
            this->state = EVENT_STATE_LOAD_FOLLOW_UPS;
            break;
        }
        case EVENT_STATE_LOAD_FOLLOW_UPS: {
            int i = 0;
            if (!this->scriptManager.arePKHsLoaded()) {
                break;
            }
            if (this->loadedSlotMask == 0) {
                this->loadedSlotMask = this->scriptManager.processRequests();
                if (this->loadedSlotMask != 0) {
                    break;
                }
                this->active = FALSE;
            } else {
                if (!this->scriptManager.isScriptReady(-1)) {
                    break;
                }
                this->active = FALSE;
                for (; i < 16; i++) {
                    if (this->loadedSlotMask & (1 << i)) {
                        if (this->queueScriptFunction(i, EVENT_FUNCTION_FOLLOW_UP)) {
                            this->active = TRUE;
                        }
                    }
                }
                this->loadedSlotMask = 0;
            }
            this->state++;
        }
        case EVENT_STATE_END:
            if (this->active) {
                this->state = EVENT_STATE_START;
                break;
            }
            if (this->pendingMode != GAME_MODE_NONE) {
                if (this->pendingMode == GAME_MODE_TITLE) {
                    ResetSystemWithFade(IsLocalLinkMatch() ? 0x15 : 0x12, TRUE);
                }
                Graphics::FadeScreensBlack(6);
                SetNextMode(this->pendingMode);
                this->pendingMode = GAME_MODE_NONE;
            } else {
                this->applyNextScenes(this->screenManager);
            }
            this->skipRequested = FALSE;
            this->skipToEnd = FALSE;
            this->paused = FALSE;
            this->fadeInAfter = TRUE;
            this->state = EVENT_STATE_IDLE;
            break;
        case EVENT_STATE_SKIP:
            if (Graphics::IsAnyScreenFading()) {
                break;
            }
            if (this->skipToEnd) {
                this->scriptManager.skipActiveThread();
            } else {
                this->scriptManager.fastForwardActiveThread();
            }
            gMoviePlayer.requestStop();
            this->state++;
        case EVENT_STATE_SKIP_RUN:
            this->direction.update();
            if (!this->scriptManager.update()) {
                this->state = EVENT_STATE_FINISH;
            }
            break;
        case EVENT_STATE_DIRECTION_ONLY:
            this->direction.update();
            break;
    }
    return FALSE;
}

#pragma opt_rotateloops reset
#else
// clang-format off
extern const s32 kEventFadeCheckTypes[3];
const s32 kEventFadeCheckTypes[3] = {FADE_NONE, FADE_TO_BLACK, FADE_TO_WHITE};
extern "C" void _Z11SetNextMode8GameMode(void);
extern "C" void _Z14GetCurrentModev(void);
extern "C" void _Z16IsLocalLinkMatchv(void);
extern "C" void _Z19ResetSystemWithFadeii(void);
extern "C" void _ZN11CPlayLoader13bindDirectionEP15CSceneDirectionP14CScreenManager(void);
extern "C" void _ZN11CPlayLoader15applyNextScenesEP14CScreenManager(void);
extern "C" void _ZN11CPlayLoader19queueScriptFunctionEii(void);
extern "C" void _ZN11MoviePlayer11requestStopEv(void);
extern "C" void _ZN14CScreenManager13fadeMainBlackEv(void);
extern "C" void _ZN15CSceneDirection4stopEv(void);
extern "C" void _ZN15CSceneDirection5startEP14CScreenManageri(void);
extern "C" void _ZN15CSceneDirection6updateEv(void);
extern "C" void _ZN19CSceneScriptManager12unloadScriptEi(void);
extern "C" void _ZN19CSceneScriptManager13arePKHsLoadedEv(void);
extern "C" void _ZN19CSceneScriptManager13isScriptReadyEi(void);
extern "C" void _ZN19CSceneScriptManager13startFunctionEP15CSceneDirectioniP18SScriptInstructionPl(void);
extern "C" void _ZN19CSceneScriptManager15processRequestsEv(void);
extern "C" void _ZN19CSceneScriptManager16skipActiveThreadEv(void);
extern "C" void _ZN19CSceneScriptManager16stopActiveThreadEv(void);
extern "C" void _ZN19CSceneScriptManager16stopFunctionSlotEi(void);
extern "C" void _ZN19CSceneScriptManager23fastForwardActiveThreadEv(void);
extern "C" void _ZN19CSceneScriptManager6updateEv(void);
extern "C" void _ZN23CAdventureScreenManager12getFieldModeEv(void);
extern "C" void _ZN8Graphics16FadeScreensBlackEl(void);
extern "C" void _ZN8Graphics17IsAnyScreenFadingEv(void);
extern "C" void _ZN8Graphics20IsMainBrightAdjustedEv(void);
extern "C" void _ZN9CRpgWorld14notifyEventEndEv(void);
extern "C" void _s32_div_f(void);

asm BOOL CPlayLoader::update(EngineSelect engine)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x10
    cmp r1, #1
    mov r8, r0
    mov r5, #0
    mov r4, #1
    addeq sp, sp, #0x10
    moveq r0, r5
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    add r2, r8, #0x6000
    ldr r1, [r2, #0x20c]
    cmp r1, #0
    addeq sp, sp, #0x10
    moveq r0, r5
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    add r1, r8, #0x6100
    ldrsb r3, [r1, #0xe8]
    add r1, r8, #0x1a8
    ldr r2, [r2, #0x224]
    add r1, r1, #0x6000
    cmp r2, #8
    add r6, r1, r3, lsl #3
    addls pc, pc, r2, lsl #2
    b _020442A4
_02043DE0:
    b _02043E04
    b _02043F30
    b _02043F90
    b _02044000
    b _020440F0
    b _020441A0
    b _0204422C
    b _02044270
    b _02044298
_02043E04:
    mov r1, r5
    mov r2, r5
    bl _ZN11CPlayLoader13bindDirectionEP15CSceneDirectionP14CScreenManager
    ldrsh r0, [r6, #6]
    cmp r0, #0
    bne _02043F0C
    bl _Z14GetCurrentModev
    cmp r0, #3
    addne sp, sp, #0x10
    movne r0, r5
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    add r0, r8, #0x6000
    ldr r2, [r0, #0x1ec]
    cmp r2, #0
    addeq sp, sp, #0x10
    moveq r0, r5
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    add r1, r8, #0x324
    mov r0, r8
    add r1, r1, #0x1c00
    bl _ZN11CPlayLoader13bindDirectionEP15CSceneDirectionP14CScreenManager
    add r0, r8, #0x6000
    ldr r0, [r0, #0x1ec]
    bl _ZN23CAdventureScreenManager12getFieldModeEv
    cmp r0, #9
    bne _02043EEC
    ldr r0, =kEventFadeCheckTypes
    ldr r4, =gScreenFades
    add r3, sp, #4
    ldmia r0, {r0, r1, r2}
    stmia r3, {r0, r1, r2}
    ldr r1, [r4]
    ldrsh r0, [r4, #4]
    str r1, [sp, #4]
    bl abs
    ldrsh r5, [r4, #6]
    mov r4, r0
    mov r0, #0x100
    mov r1, r5
    bl _s32_div_f
    mul r0, r5, r0
    cmp r0, r4
    bne _02043EEC
    ldr r1, [sp, #4]
    ldr r0, [sp, #8]
    cmp r1, r0
    beq _02043ECC
    ldr r0, [sp, #0xc]
    cmp r1, r0
    bne _02043EEC
_02043ECC:
    mov r4, #0
    b _02043EE4
_02043ED4:
    mov r1, r4
    add r0, r8, #0x90
    bl _ZN19CSceneScriptManager16stopFunctionSlotEi
    add r4, r4, #1
_02043EE4:
    cmp r4, #3
    blt _02043ED4
_02043EEC:
    add r0, r8, #0x324
    add r0, r0, #0x1c00
    bl _ZN15CSceneDirection6updateEv
    add r0, r8, #0x90
    bl _ZN19CSceneScriptManager6updateEv
    add sp, sp, #0x10
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02043F0C:
    add r0, r8, #0x6000
    ldr r1, [r0, #0x210]
    cmp r1, #0
    addeq sp, sp, #0x10
    moveq r0, r5
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    ldr r1, [r0, #0x224]
    add r1, r1, #1
    str r1, [r0, #0x224]
_02043F30:
    mov r7, #0
    str r7, [sp]
    ldrsb r2, [r6, #5]
    add r1, r8, #0x324
    ldr r3, [r6]
    add r0, r8, #0x90
    add r1, r1, #0x1c00
    bl _ZN19CSceneScriptManager13startFunctionEP15CSceneDirectioniP18SScriptInstructionPl
    ldrsb r0, [r6, #5]
    add r1, r8, #0x6000
    mov r2, #1
    cmp r0, #0
    moveq r7, #1
    add r0, r8, #0x324
    cmp r7, #0
    ldr r1, [r1, #0x1ec]
    movne r2, #0
    add r0, r0, #0x1c00
    bl _ZN15CSceneDirection5startEP14CScreenManageri
    add r0, r8, #0x6000
    ldr r1, [r0, #0x224]
    str r4, [r0, #0x220]
    add r1, r1, #1
    str r1, [r0, #0x224]
_02043F90:
    add r0, r8, #0x6000
    ldr r1, [r0, #0x214]
    cmp r1, #0
    beq _02043FCC
    bl _ZN8Graphics20IsMainBrightAdjustedEv
    cmp r0, #0
    addne r0, r8, #0x6000
    strne r5, [r0, #0x220]
    add r0, r8, #0x6000
    ldr r0, [r0, #0x1ec]
    bl _ZN14CScreenManager13fadeMainBlackEv
    add r0, r8, #0x6000
    mov r1, #6
_02043FC4:
    str r1, [r0, #0x224]
    b _020442A4
_02043FCC:
    ldr r0, [r0, #0x21c]
    cmp r0, #0
    bne _020442A4
    add r0, r8, #0x324
    add r0, r0, #0x1c00
    bl _ZN15CSceneDirection6updateEv
    add r0, r8, #0x90
    bl _ZN19CSceneScriptManager6updateEv
    cmp r0, #0
    addeq r0, r8, #0x6000
    ldreq r1, [r0, #0x224]
    addeq r1, r1, #1
    b _02044290
_02044000:
    add r0, r8, #0x90
    bl _ZN19CSceneScriptManager16stopActiveThreadEv
    add r0, r8, #0x324
    add r0, r0, #0x1c00
    bl _ZN15CSceneDirection4stopEv
    add r0, r8, #0x6100
    ldrsb r0, [r0, #0xe8]
    ldr r1, =0x00001014
    ldrsh r7, [r6, #6]
    add r0, r8, r0, lsl #3
    add r0, r0, #0x6100
    ldrsh r0, [r0, #0xae]
    cmp r0, r1
    bne _02044040
    ldr r0, =gRpgWorld
    bl _ZN9CRpgWorld14notifyEventEndEv
_02044040:
    ldrsb r1, [r6, #5]
    cmp r1, #0xb
    blt _02044054
    add r0, r8, #0x90
    bl _ZN19CSceneScriptManager12unloadScriptEi
_02044054:
    add r0, r8, #0x6100
    ldrsb r1, [r0, #0xe8]
    add r0, r8, #0x1a8
    add r0, r0, #0x6000
    add r0, r0, r1, lsl #3
    mov r1, #0
    mov r2, #8
    bl MI_CpuFill8
    add r1, r8, #0x6100
    ldrsb r2, [r1, #0xe8]
    add r0, r8, #0x6000
    str r4, [r0, #0x224]
    add r2, r2, #1
    strb r2, [r0, #0x1e8]
    ldrsb r2, [r1, #0xe8]
    and r2, r2, #7
    strb r2, [r0, #0x1e8]
    ldrsb r1, [r1, #0xe8]
    add r1, r8, r1, lsl #3
    add r1, r1, #0x6100
    ldrsh r1, [r1, #0xae]
    cmp r1, #0
    bne _020442A4
    ldr r0, [r0, #0x214]
    cmp r0, #0
    bne _020440E4
    ldr r1, =0x00001002
    cmp r7, r1
    addne r0, r1, #0x1f
    cmpne r7, r0
    addne r0, r1, #0x20
    cmpne r7, r0
    addne r0, r1, #0x21
    cmpne r7, r0
    addeq r0, r8, #0x6000
    streq r5, [r0, #0x220]
_020440E4:
    add r0, r8, #0x6000
    mov r1, #4
    b _02043FC4
_020440F0:
    mov r6, r5
    mov r1, r6
    add r0, r8, #0x90
    bl _ZN19CSceneScriptManager13arePKHsLoadedEv
    cmp r0, #0
    beq _020442A4
    add r0, r8, #0x6000
    ldr r0, [r0, #0x200]
    cmp r0, #0
    add r0, r8, #0x90
    bne _02044138
    bl _ZN19CSceneScriptManager15processRequestsEv
    add r1, r8, #0x6000
    str r0, [r1, #0x200]
    cmp r0, #0
    bne _020442A4
    str r6, [r1, #0x210]
    b _02044190
_02044138:
    sub r1, r6, #1
    bl _ZN19CSceneScriptManager13isScriptReadyEi
    cmp r0, #0
    beq _020442A4
    add r7, r8, #0x6000
    str r6, [r7, #0x210]
    ldr r9, =0x00001023
    b _02044180
_02044158:
    ldr r0, [r7, #0x200]
    tst r0, r4, lsl r6
    beq _0204417C
    mov r0, r8
    mov r1, r6
    mov r2, r9
    bl _ZN11CPlayLoader19queueScriptFunctionEii
    cmp r0, #0
    strne r4, [r7, #0x210]
_0204417C:
    add r6, r6, #1
_02044180:
    cmp r6, #0x10
    blt _02044158
    add r0, r8, #0x6000
    str r5, [r0, #0x200]
_02044190:
    add r0, r8, #0x6000
    ldr r1, [r0, #0x224]
    add r1, r1, #1
    str r1, [r0, #0x224]
_020441A0:
    add r0, r8, #0x6000
    ldr r1, [r0, #0x210]
    cmp r1, #0
    bne _02044224
    ldr r1, [r0, #0x1fc]
    cmp r1, #0
    beq _020441FC
    cmp r1, #1
    bne _020441DC
    bl _Z16IsLocalLinkMatchv
    cmp r0, #0
    moveq r0, #0x12
    movne r0, #0x15
    mov r1, #1
    bl _Z19ResetSystemWithFadeii
_020441DC:
    mov r0, #6
    bl _ZN8Graphics16FadeScreensBlackEl
    add r0, r8, #0x6000
    ldr r0, [r0, #0x1fc]
    bl _Z11SetNextMode8GameMode
    add r0, r8, #0x6000
    str r5, [r0, #0x1fc]
    b _02044208
_020441FC:
    ldr r1, [r0, #0x1ec]
    mov r0, r8
    bl _ZN11CPlayLoader15applyNextScenesEP14CScreenManager
_02044208:
    add r0, r8, #0x6000
    str r5, [r0, #0x214]
    str r5, [r0, #0x218]
    str r5, [r0, #0x21c]
    str r4, [r0, #0x220]
    str r5, [r0, #0x224]
    b _020442A4
_02044224:
    str r4, [r0, #0x224]
    b _020442A4
_0204422C:
    bl _ZN8Graphics17IsAnyScreenFadingEv
    cmp r0, #0
    bne _020442A4
    add r0, r8, #0x6000
    ldr r0, [r0, #0x218]
    cmp r0, #0
    add r0, r8, #0x90
    beq _02044254
    bl _ZN19CSceneScriptManager16skipActiveThreadEv
    b _02044258
_02044254:
    bl _ZN19CSceneScriptManager23fastForwardActiveThreadEv
_02044258:
    ldr r0, =gMoviePlayer
    bl _ZN11MoviePlayer11requestStopEv
    add r0, r8, #0x6000
    ldr r1, [r0, #0x224]
    add r1, r1, #1
    str r1, [r0, #0x224]
_02044270:
    add r0, r8, #0x324
    add r0, r0, #0x1c00
    bl _ZN15CSceneDirection6updateEv
    add r0, r8, #0x90
    bl _ZN19CSceneScriptManager6updateEv
    cmp r0, #0
    addeq r0, r8, #0x6000
    moveq r1, #3
_02044290:
    streq r1, [r0, #0x224]
    b _020442A4
_02044298:
    add r0, r8, #0x324
    add r0, r0, #0x1c00
    bl _ZN15CSceneDirection6updateEv
_020442A4:
    mov r0, #0
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
// clang-format on
#endif

BOOL CPlayLoader::updateLate(EngineSelect engine)
{
    return FALSE;
}

void CPlayLoader::close(void) {}

BOOL CPlayLoader::updateKeys(u16 pressed, u16 held)
{
    if (pressed & PAD_BUTTON_A) {
        this->trySkipPlayEvent();
    }
    if (pressed & PAD_BUTTON_A) {
        this->trySkipAdventureEvent();
    }
    this->direction.updateKeys(pressed, held);
    return FALSE;
}

BOOL CPlayLoader::updateTP(TPData *tp)
{
    this->touchTapped = FALSE;
    if (tp->touch == TP_TOUCH_ON) {
        if (!this->touchHeld) {
            this->touchTapped = TRUE;
        }
        this->touchHeld = TRUE;
    } else {
        this->touchHeld = FALSE;
    }
    if (this->touchTapped) {
        this->trySkipPlayEvent();
        this->trySkipAdventureEvent();
    }
    this->direction.updateTP(tp);
    return FALSE;
}

void CPlayLoader::updateScene(void) {}

void CPlayLoader::setPendingMode(GameMode mode)
{
    this->pendingMode = mode;
}

void CPlayLoader::resetScripts(void)
{
    this->scriptManager.resetHard();
}

void CPlayLoader::reloadDirectionSprites(void)
{
    this->direction.reloadSprites();
}

void CPlayLoader::releaseDirectionResources(void)
{
    this->direction.releaseResources();
}

void CPlayLoader::reset(void)
{
    if (this->active && this->state != EVENT_STATE_IDLE) {
        this->scriptManager.stopActiveThread();
        this->direction.stop();
    }
    this->skipRequested = FALSE;
    this->skipToEnd = FALSE;
    this->paused = FALSE;
    this->active = FALSE;
    this->state = EVENT_STATE_IDLE;
    MI_CpuFill8(this->queue, 0, sizeof(this->queue));
    this->tail = 0;
    this->head = this->tail;
}

void CPlayLoader::setScreenManager(CScreenManager *manager)
{
    this->screenManager = manager;
}

void CPlayLoader::bindDirection(CSceneDirection *direction, CScreenManager *manager)
{
    this->scriptManager.setDirection(direction);
    this->scriptManager.setAdventureScreenManager(manager);
}

CSceneDirection *CPlayLoader::getDirection(void)
{
    return &this->direction;
}

void CPlayLoader::saveRecord(u8 *record)
{
    MI_CpuCopy8(this->record, record, sizeof(this->record));
    this->direction.saveRecord(record + 0x80);
    this->scriptManager.saveScriptData((SScriptRecordData *)(record + 0x280));
}

void CPlayLoader::loadRecord(u8 *record)
{
    MI_CpuCopy8(record, this->record, sizeof(this->record));
    this->direction.loadRecord(record + 0x80);
    this->scriptManager.loadScriptData((SScriptRecordData *)(record + 0x280));
}

void CPlayLoader::setEnabled(BOOL enabled)
{
    if (this->screenManager && this->screenManager->getCurSceneMain() != this->screenManager->getNextSceneMain()) {
        return;
    }
    this->enabled = enabled;
}

int CPlayLoader::getQueuedCount(void)
{
    return (this->tail + 8 - this->head) & 7;
}

void CPlayLoader::clearQueue(void)
{
    SEventQueueEntry current;
    if (this->active) {
        current = this->queue[this->head];
    }
    MI_CpuFill8(this->queue, 0, sizeof(this->queue));
    if (!this->active) {
        return;
    }
    this->queue[this->head] = current;
}

BOOL CPlayLoader::isLoading(void)
{
    return this->active && this->state != EVENT_STATE_IDLE;
}

void CPlayLoader::setPaused(BOOL paused)
{
    this->paused = paused;
}

int CPlayLoader::getEventId(void)
{
    return this->queue[this->head].functionNo;
}

s32 CPlayLoader::getGlobalVariable(int idx)
{
    return *this->scriptManager.getGlobalVariable(idx);
}

s32 *CPlayLoader::getGlobalVariablePtr(int idx)
{
    return this->scriptManager.getGlobalVariable(idx);
}

void CPlayLoader::setGlobalVariable(int idx, s32 value)
{
    *this->scriptManager.getGlobalVariable(idx) = value;
}

s32 CPlayLoader::getFileCode(int idx)
{
    return this->scriptManager.getFileCode(idx);
}

void CPlayLoader::loadScript(int slot, s32 type, s32 code, int step)
{
    if (!this->active) {
        if (step == 0) {
            this->scriptManager.unloadScript(slot);
        }
        if (code == 0) {
            return;
        }
        this->scriptManager.loadScript(slot, type, code, step);
    } else {
        if (step == 0) {
            this->scriptManager.requestUnloadSlot(slot);
        }
        if (code == 0) {
            return;
        }
        this->scriptManager.requestLoad(slot, type, code, step);
    }
}

void CPlayLoader::loadEventScript(s32 code)
{
    this->loadScript(2, 1, code, 0);
}

void CPlayLoader::unloadScript(int slot, BOOL immediate)
{
    if (!this->active || immediate) {
        this->scriptManager.unloadScript(slot);
    } else {
        this->scriptManager.requestUnloadSlot(slot);
    }
}

void CPlayLoader::resetScriptsSoft(void)
{
    this->scriptManager.resetSoft();
}

#ifdef NONMATCHING
BOOL CPlayLoader::startLoad(int trigger, int unused1, int unused2, CScreenManager *manager)
{
    s32 argv[32];
    int functionNo;
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (trigger) {
        case 11:
            functionNo = 0x1013;
            break;
        case 1:
            functionNo = EVENT_FUNCTION_TRIGGER_1;
            break;
        case 3:
            functionNo = 0x1003;
            break;
        case 5:
            functionNo = 0x1004;
            break;
        case 10:
            functionNo = 0x1026;
            break;
        case 6:
            functionNo = 0x100B;
            break;
        case 7:
            if (gUtilGame && gUtilGame->isEventPlaying()) {
                return FALSE;
            }
            {
                Unit *shooter = GetUnit(gUtilGame->getCurrentShootRecord()->shooterIdx);
                if (shooter && shooter->isHomeSide()) {
                    functionNo = EVENT_FUNCTION_SHOOT_HOME;
                    break;
                }
            }
            functionNo = EVENT_FUNCTION_SHOOT_AWAY;
            break;
        case 4:
            switch (gGameData.getMatchPeriod()) {
                case 1:
                    functionNo = 0x1005;
                    break;
                case 2:
                    functionNo = 0x1006;
                    break;
                case 3:
                    functionNo = 0x1007;
                    break;
                case 4:
                    functionNo = 0x1008;
                    break;
                case 5:
                    functionNo = 0x1029;
                    break;
            }
            break;
        case 0x10008:
            functionNo = 0x101C;
            break;
        case 8:
            functionNo = 0x101A;
            break;
        case 9:
            functionNo = 0x101B;
            break;
        case 2:
            functionNo = EVENT_FUNCTION_TRIGGER_2;
            break;
        case 12:
            functionNo = 0x1015;
            break;
        case 13:
            functionNo = EVENT_FUNCTION_WORLD_NOTIFY;
            break;
        case 14:
            functionNo = 0x1016;
            break;
        case 16:
            functionNo = 0x101D;
            break;
        case 15:
            functionNo = 0x1017;
            break;
        case 17:
            functionNo = 0x1024;
            break;
        case 18:
            functionNo = 0x1027;
            break;
        case 19:
            functionNo = 0x1025;
            break;
        case 20:
            functionNo = 0x1028;
            break;
        case 21:
            functionNo = 0x102A;
            break;
        case 22:
            functionNo = 0x102B;
            break;
        case 23:
            functionNo = 0x102C;
            break;
        case 24:
            functionNo = 0x102D;
            break;
        case 25:
            functionNo = 0x1030;
            break;
        case 0x10001:
            functionNo = 0x100E;
            break;
        case 0x10002:
            functionNo = 0x100F;
            break;
        case 0x10003:
            functionNo = 0x1010;
            break;
        case 0x10004:
            functionNo = 0x1011;
            break;
        case 0x10005:
            functionNo = 0x1012;
            break;
        case 0x10006:
            functionNo = 0x1019;
            break;
        case 0x10007:
            functionNo = 0x1018;
            break;
        case 0x10009:
            functionNo = 0x101E;
            break;
        case 0x1000A:
            functionNo = 0x101F;
            break;
        case 0x1000B:
            functionNo = 0x102E;
            break;
        case 0x1000C:
            functionNo = 0x102F;
            break;
        default:
            return FALSE;
    }

    int count = this->queueFromAllSlots(functionNo, trigger & EVENT_TRIGGER_FIRST_SLOT_ONLY);
    if (count == 0 && (functionNo == EVENT_FUNCTION_TRIGGER_2 || functionNo == EVENT_FUNCTION_TRIGGER_1)) {
        count = this->queueFromAllSlots(EVENT_FUNCTION_FALLBACK, trigger & EVENT_TRIGGER_FIRST_SLOT_ONLY);
    }
    if (count && manager) {
        this->screenManager = manager;
        this->nextMainScene = manager->getCurSceneMain();
        this->nextSubScene = manager->getCurSceneSub();
        this->skipRequested = FALSE;
        this->skipToEnd = FALSE;
        this->paused = FALSE;
        this->active = TRUE;
    }
    return count;
}

#else
// clang-format off
extern "C" void _Z7GetUniti(void);
extern "C" void _ZN11CPlayLoader19queueScriptFunctionEii(void);
extern "C" void _ZN14CScreenManager14getCurSceneSubEv(void);
extern "C" void _ZN14CScreenManager15getCurSceneMainEv(void);
extern "C" void _ZN4Unit10isHomeSideEv(void);
extern "C" void _ZN9CUtilGame14isEventPlayingEv(void);
extern "C" void _ZN9CUtilGame21getCurrentShootRecordEv(void);

asm BOOL CPlayLoader::startLoad(int trigger, int unused1, int unused2, CScreenManager *manager)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0x80
    mov r4, #0x80
    mov r9, r0
    mov r5, #0
    mov r8, r1
    add r0, sp, #0
    mov r1, r5
    mov r2, r4
    ldr r7, [sp, #0xa0]
    bl MI_CpuFill8
    ldr r0, =0x00010006
    cmp r8, r0
    bgt _020448A8
    bge _02044B20
    sub r1, r0, #4
    cmp r8, r1
    bgt _02044878
    sub r0, r0, #4
    cmp r8, r0
    bge _02044B00
    cmp r8, #0x19
    bgt _02044868
    cmp r8, #0
    addge pc, pc, r8, lsl #2
    b _02044B50
_02044800:
    b _02044B50
    b _0204491C
    b _02044A80
    b _02044924
    b _0204499C
    b _0204492C
    b _0204493C
    b _02044944
    b _02044A70
    b _02044A78
    b _02044934
    b _02044914
    b _02044A88
    b _02044A90
    b _02044A98
    b _02044AA8
    b _02044AA0
    b _02044AB0
    b _02044AB8
    b _02044AC0
    b _02044AC8
    b _02044AD0
    b _02044AD8
    b _02044AE0
    b _02044AE8
    b _02044AF0
_02044868:
    ldr r0, =0x00010001
    cmp r8, r0
    beq _02044AF8
    b _02044B50
_02044878:
    sub r1, r0, #2
    cmp r8, r1
    bgt _02044898
    bge _02044B10
    sub r0, r0, #3
    cmp r8, r0
    beq _02044B08
    b _02044B50
_02044898:
    sub r0, r0, #1
    cmp r8, r0
    beq _02044B18
    b _02044B50
_020448A8:
    add r1, r0, #3
    cmp r8, r1
    bgt _020448E4
    bge _02044B30
    add r1, r0, #1
    cmp r8, r1
    bgt _020448D4
    add r0, r0, #1
    cmp r8, r0
    beq _02044B28
    b _02044B50
_020448D4:
    add r0, r0, #2
    cmp r8, r0
    beq _02044A68
    b _02044B50
_020448E4:
    add r1, r0, #5
    cmp r8, r1
    bgt _02044904
    bge _02044B40
    add r0, r0, #4
    cmp r8, r0
    beq _02044B38
    b _02044B50
_02044904:
    add r0, r0, #6
    cmp r8, r0
    beq _02044B48
    b _02044B50
_02044914:
    ldr r6, =0x00001013
    b _02044B5C
_0204491C:
    ldr r6, =0x00001022
    b _02044B5C
_02044924:
    ldr r6, =0x00001003
    b _02044B5C
_0204492C:
    ldr r6, =0x00001004
    b _02044B5C
_02044934:
    ldr r6, =0x00001026
    b _02044B5C
_0204493C:
    ldr r6, =0x0000100B
    b _02044B5C
_02044944:
    ldr r0, =gUtilGame
    ldr r0, [r0]
    cmp r0, #0
    beq _02044968
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    addne sp, sp, #0x80
    movne r0, r5
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02044968:
    ldr r0, =gUtilGame
    ldr r0, [r0]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrsb r0, [r0, #0xc]
    bl _Z7GetUniti
    cmp r0, #0
    beq _02044994
    bl _ZN4Unit10isHomeSideEv
    cmp r0, #0
    ldrne r6, =0x0000100C
    bne _02044B5C
_02044994:
    ldr r6, =0x0000100D
    b _02044B5C
_0204499C:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x8f]
    cmp r0, #2
    movls r0, #1
    bls _02044A1C
    cmp r0, #3
    blo _020449C4
    cmp r0, #5
    movls r0, #2
    bls _02044A1C
_020449C4:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x8f]
    cmp r0, #6
    blo _020449E0
    cmp r0, #8
    movls r0, #3
    bls _02044A1C
_020449E0:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x8f]
    cmp r0, #9
    blo _020449FC
    cmp r0, #0xb
    movls r0, #4
    bls _02044A1C
_020449FC:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x8f]
    cmp r0, #0xc
    blo _02044A18
    cmp r0, #0xe
    movls r0, #5
    bls _02044A1C
_02044A18:
    mvn r0, #0
_02044A1C:
    cmp r0, #5
    addls pc, pc, r0, lsl #2
    b _02044B5C
_02044A28:
    b _02044B5C
    b _02044A40
    b _02044A48
    b _02044A50
    b _02044A58
    b _02044A60
_02044A40:
    ldr r6, =0x00001005
    b _02044B5C
_02044A48:
    ldr r6, =0x00001006
    b _02044B5C
_02044A50:
    ldr r6, =0x00001007
    b _02044B5C
_02044A58:
    ldr r6, =0x00001008
    b _02044B5C
_02044A60:
    ldr r6, =0x00001029
    b _02044B5C
_02044A68:
    ldr r6, =0x0000101C
    b _02044B5C
_02044A70:
    ldr r6, =0x0000101A
    b _02044B5C
_02044A78:
    ldr r6, =0x0000101B
    b _02044B5C
_02044A80:
    ldr r6, =0x00001021
    b _02044B5C
_02044A88:
    ldr r6, =0x00001015
    b _02044B5C
_02044A90:
    ldr r6, =0x00001014
    b _02044B5C
_02044A98:
    ldr r6, =0x00001016
    b _02044B5C
_02044AA0:
    ldr r6, =0x0000101D
    b _02044B5C
_02044AA8:
    ldr r6, =0x00001017
    b _02044B5C
_02044AB0:
    ldr r6, =0x00001024
    b _02044B5C
_02044AB8:
    ldr r6, =0x00001027
    b _02044B5C
_02044AC0:
    ldr r6, =0x00001025
    b _02044B5C
_02044AC8:
    ldr r6, =0x00001028
    b _02044B5C
_02044AD0:
    ldr r6, =0x0000102A
    b _02044B5C
_02044AD8:
    ldr r6, =0x0000102B
    b _02044B5C
_02044AE0:
    ldr r6, =0x0000102C
    b _02044B5C
_02044AE8:
    ldr r6, =0x0000102D
    b _02044B5C
_02044AF0:
    add r6, r4, #0xfb0
    b _02044B5C
_02044AF8:
    ldr r6, =0x0000100E
    b _02044B5C
_02044B00:
    ldr r6, =0x0000100F
    b _02044B5C
_02044B08:
    add r6, r4, #0xf90
    b _02044B5C
_02044B10:
    ldr r6, =0x00001011
    b _02044B5C
_02044B18:
    ldr r6, =0x00001012
    b _02044B5C
_02044B20:
    ldr r6, =0x00001019
    b _02044B5C
_02044B28:
    ldr r6, =0x00001018
    b _02044B5C
_02044B30:
    ldr r6, =0x0000101E
    b _02044B5C
_02044B38:
    ldr r6, =0x0000101F
    b _02044B5C
_02044B40:
    ldr r6, =0x0000102E
    b _02044B5C
_02044B48:
    ldr r6, =0x0000102F
    b _02044B5C
_02044B50:
    add sp, sp, #0x80
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02044B5C:
    mov r4, #0
    mov r5, #0xf
    and r10, r8, #0x10000
    b _02044B90
_02044B6C:
    mov r0, r9
    mov r1, r5
    mov r2, r6
    bl _ZN11CPlayLoader19queueScriptFunctionEii
    adds r4, r4, r0
    beq _02044B8C
    cmp r10, #0
    bne _02044B98
_02044B8C:
    sub r5, r5, #1
_02044B90:
    cmp r5, #0
    bge _02044B6C
_02044B98:
    cmp r4, #0
    bne _02044BF4
    ldr r0, =0x00001021
    cmp r6, r0
    beq _02044BB8
    add r0, r0, #1
    cmp r6, r0
    bne _02044BF4
_02044BB8:
    ldr r6, =0x00001002
    mov r5, #0xf
    and r8, r8, #0x10000
    b _02044BEC
_02044BC8:
    mov r0, r9
    mov r1, r5
    mov r2, r6
    bl _ZN11CPlayLoader19queueScriptFunctionEii
    adds r4, r4, r0
    beq _02044BE8
    cmp r8, #0
    bne _02044BF4
_02044BE8:
    sub r5, r5, #1
_02044BEC:
    cmp r5, #0
    bge _02044BC8
_02044BF4:
    cmp r4, #0
    cmpne r7, #0
    beq _02044C40
    add r1, r9, #0x6000
    mov r0, r7
    str r7, [r1, #0x1ec]
    bl _ZN14CScreenManager15getCurSceneMainEv
    add r1, r9, #0x6000
    str r0, [r1, #0x1f0]
    mov r0, r7
    bl _ZN14CScreenManager14getCurSceneSubEv
    add r1, r9, #0x6000
    mov r3, #0
    mov r2, #1
    str r0, [r1, #0x1f4]
    str r3, [r1, #0x214]
    str r3, [r1, #0x218]
    str r3, [r1, #0x21c]
    str r2, [r1, #0x210]
_02044C40:
    mov r0, r4
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
// clang-format on
#endif

int CPlayLoader::queueScriptFunction(int slot, int functionNo)
{
    SScriptInstruction *start = NULL;
    int count = 0;
    while (TRUE) {
        if (this->queue[this->tail].functionNo != 0) {
            return count;
        }
        start = this->scriptManager.findFunction(start, slot, functionNo, NULL);
        if (!start) {
            break;
        }
        count++;
        this->queue[this->tail].slot = slot;
        this->queue[this->tail].functionNo = functionNo;
        this->queue[this->tail].start = start;
        this->tail++;
        this->tail = this->tail & 7;
    }
    return count;
}

BOOL CPlayLoader::startQueued(CScreenManager *manager)
{
    if (this->queue[this->head].functionNo == 0) {
        return FALSE;
    }
    this->screenManager = manager;
    this->nextMainScene = manager->getCurSceneMain();
    this->nextSubScene = manager->getCurSceneSub();
    this->active = TRUE;
    return TRUE;
}

void CPlayLoader::setNextScenes(SceneType mainScene, SceneType subScene)
{
    this->nextMainScene = mainScene;
    this->nextSubScene = subScene;
}

void CPlayLoader::applyNextScenes(CScreenManager *manager)
{
    if (this->nextMainScene >= SCENE_NONE) {
        manager->setNextScene(ENGINE_MAIN, this->nextMainScene);
    }
    if (this->nextSubScene >= SCENE_NONE) {
        manager->setNextScene(ENGINE_SUB, this->nextSubScene);
    }
}

void CPlayLoader::setEventParam(int param)
{
    this->eventParam = param;
}

SScriptInstruction *CPlayLoader::beginRawScript(int count, u32 extraSize, void **extra)
{
    int size = (count + 3) * sizeof(SRawScriptInstruction) + sizeof(SScriptHeaderV3);
    SScriptHeaderV3 *header = (SScriptHeaderV3 *)gAllocator.allocate(size + extraSize);
    MI_CpuFill8(header, 0, size + extraSize);
    if (extra) {
        *extra = (u8 *)header + size;
    }
    header->version = SCRIPT_VERSION_3 | 1;
    header->fileSize = size;
    header->instCount = count + 3;
    header->strCount = 0;
    header->instSize = size - sizeof(SScriptHeaderV3);
    header->strSize = 0;
    SScriptInstruction *inst = (SScriptInstruction *)(header + 1);
    inst->num = 1;
    inst->size = sizeof(SRawScriptInstruction);
    inst->id = 0x3001;
    inst->argc = 2;
    inst->wait = 1;
    CSceneScriptData::getArgTypes(inst)[0] = SCRIPT_ARGTYPE_INT | (SCRIPT_ARGTYPE_INT << 4);
    CSceneScriptData::getArgs(inst, 1)[0] = 0;
    CSceneScriptData::getArgs(inst, 1)[1] = EVENT_FUNCTION_RAW_SCRIPT;
    return this->appendInstruction(inst, 0x6001, 1, 2, 0, count + 3);
}

void CPlayLoader::finishRawScript(SScriptInstruction *last)
{
    SScriptInstruction *end = this->appendInstruction(last, 0x6002, 1, 2, 0, 2);
    int count = end->num;
    SScriptInstruction *first = (SScriptInstruction *)((u8 *)end - (count - 1) * sizeof(SRawScriptInstruction));
    SScriptHeaderV3 *header = (SScriptHeaderV3 *)first - 1;
    header->version = SCRIPT_VERSION_3 | 1;
    header->instCount = count;
    header->strCount = 0;
    header->instSize = count * sizeof(SRawScriptInstruction);
    header->strSize = 0;
    this->appendInstruction(first, 0x6001, 1, 2, 0, count);
    int slot = this->scriptManager.loadRawScript(11, header, 1);
    this->queue[this->tail].slot = slot;
    this->queue[this->tail].functionNo = EVENT_FUNCTION_RAW_SCRIPT;
    this->queue[this->tail].start = (SScriptInstruction *)(header + 1);
    this->tail++;
    this->tail &= 7;
}

SScriptInstruction *CPlayLoader::appendInstruction(SScriptInstruction *prev, u16 id, u8 wait, int argc, ...)
{
    SRawScriptInstruction *raw = (SRawScriptInstruction *)prev;
    raw[1].inst.num = raw[0].inst.num + 1;
    raw[1].inst.size = sizeof(SRawScriptInstruction);
    raw[1].inst.id = id;
    raw[1].inst.argc = argc;
    raw[1].inst.wait = wait;
    if (argc) {
        int i;
        int typeWords = (raw[1].inst.argc + 7) / 8;
        va_list args;
        va_start(args, argc);
        for (i = 0; i < argc; i++) {
            raw[1].body[i / 8] |= SCRIPT_ARGTYPE_INT << ((i * 4) & 0x1F);
            raw[1].body[typeWords + i] = va_arg(args, s32);
        }
        va_end(args);
    }
    return &raw[1].inst;
}

BOOL CPlayLoader::trySkipPlayEvent(void)
{
    if (GetCurrentMode() != GAME_MODE_PLAY) {
        return FALSE;
    }
    if (!gLogicThink.isMiniBattle()) {
        return FALSE;
    }
    if (this->screenManager->getCurSceneMain() != SCENE_PLAY_EVENT_3D) {
        return FALSE;
    }
    EncountRecord *encount = gUtilGame->getCurrentEncountRecord();
    if (!encount) {
        return FALSE;
    }
    BOOL canSkip = FALSE;
    gUtilGame->getCurrentReplayBall(0);
    BOOL miniMatch = gUtilGame->isMiniMatchActive();
    if (this->nextSubScene == SCENE_PLAY_ENCOUNT) {
        SCommandInfo *attackerCmd = gLogicThink.getCommandInfo(encount->attackerCmd);
        SCommandInfo *defenderCmd = gLogicThink.getCommandInfo(encount->defenderCmd);
        if (attackerCmd && attackerCmd->category == 5) {
            canSkip = TRUE;
        }
        if (defenderCmd && defenderCmd->category == 6) {
            canSkip = TRUE;
        }
        if (encount->isAttackerSpecial()) {
            canSkip = FALSE;
        }
    } else if (this->nextSubScene == SCENE_PLAY_SHOOT) {
        ShootRecord *shoot = gUtilGame->getCurrentShootRecord();
        if (shoot && shoot->shooterCmd) {
            SCommandInfo *shooterCmd = gLogicThink.getCommandInfo(shoot->shooterCmd);
            if (shooterCmd && shooterCmd->category == 7 && miniMatch == TRUE) {
                canSkip = TRUE;
            }
        }
    }
    if (!canSkip) {
        return FALSE;
    }
    if (!this->screenManager) {
        return FALSE;
    }
    if (Graphics::IsAnyScreenFading() || Graphics::IsMainBrightAdjusted()) {
        return FALSE;
    }
    if (this->queue[this->head].noSkip == 0 && this->active && this->state == EVENT_STATE_RUN) {
        this->skipRequested = TRUE;
        this->skipToEnd = TRUE;
    }
    return TRUE;
}

BOOL CPlayLoader::trySkipAdventureEvent(void)
{
    if (!this->screenManager) {
        return FALSE;
    }
    if (GetCurrentMode() != GAME_MODE_ADVENTURE) {
        return FALSE;
    }
    if (this->screenManager->getCurSceneMain() != SCENE_ADVENTURE_MAP) {
        return FALSE;
    }
    u8 *skipRequest = &gAdventureEventSkipRequest;
    if (!*skipRequest) {
        return FALSE;
    }
    if (Graphics::IsAnyScreenFading() || Graphics::IsMainBrightAdjusted()) {
        return FALSE;
    }
    if (this->queue[this->head].noSkip == 0 && this->active && this->state == EVENT_STATE_RUN) {
        this->skipRequested = TRUE;
        this->skipToEnd = TRUE;
    }
    *skipRequest = FALSE;
    return TRUE;
}
