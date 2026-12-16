// clang-format off
#include "CMainMenuScreenTournament.hpp"
#include "init/arm9_init.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
#include "audioplayer.hpp"
#include <stdio.h>
// clang-format on

void CMainMenuScreenTournament::updateKeys(u16 pressed, u16 held)
{
    if (this->state != STATE_WAIT_INPUT) {
        return;
    }

    if (!(pressed & 0x2FFF)) {
        return;
    }

    gAudioPlayer.playEffect(1);
    this->advanceStep();
    this->state = STATE_FADE_OUT;
}

void CMainMenuScreenTournament::updateTP(TPData *tp)
{
    if (!this->touchReleased && tp->touch == TRUE) {
        return;
    }

    this->touchReleased = TRUE;
    if (this->state == STATE_WAIT_INPUT && tp->touch == TRUE) {
        gAudioPlayer.playEffect(1);
        this->advanceStep();
        this->state = STATE_FADE_OUT;
    }
}

#ifdef NONMATCHING
void CMainMenuScreenTournament::requestGraphics(void)
{
    char path[0x100];

    this->state = STATE_LOADING;
    this->tournamentNo = *gPlayLoader.getGlobalVariablePtr(0x17);
    sprintf(path, "%spic3d/script/tn%02d.pac_", "/data_iz/", this->tournamentNo);
    this->sprFiles[0] = g3DPlaneCtrl->file.loadFromPath(5, path, TRUE, false, false, NULL, 0, 0);
}
#else // NONMATCHING
// clang-format off
extern "C" void _ZN11CPlayLoader20getGlobalVariablePtrEi(void);
extern "C" const char gTournamentPathFormat[];
extern "C" const char gTournamentDataDir[];
extern "C" void _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm(void);

asm void CMainMenuScreenTournament::requestGraphics(void)
{
    stmfd sp!, {r3, r4, r5, r6, lr}
    sub sp, sp, #0x114
    mov r6, r0
    mov r5, #1
    ldr r0, =gPlayLoader
    mov r1, #0x17
    str r5, [r6, #0x20]
    bl _ZN11CPlayLoader20getGlobalVariablePtrEi
    ldr r3, [r0]
    add r4, sp, #0x14
    ldr r1, =gTournamentPathFormat
    ldr r2, =gTournamentDataDir
    mov r0, r4
    str r3, [r6, #0x18]
    bl sprintf
    ldr r0, =g3DPlaneCtrl
    mov r1, #0
    ldr r0, [r0]
    mov r2, r4
    str r1, [sp]
    str r1, [sp, #4]
    str r1, [sp, #8]
    str r1, [sp, #0xc]
    str r1, [sp, #0x10]
    mov r3, r5
    mov r1, #5
    bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
    str r0, [r6, #0x10]
    add sp, sp, #0x114
    ldmfd sp!, {r3, r4, r5, r6, pc}
}
// clang-format on
#endif // NONMATCHING

#pragma optimization_level 2
void CMainMenuScreenTournament::releaseGraphics(void)
{
    int i;

    for (i = 0; i < 1; i++) {
        if (this->planes[i] != 0) {
            g3DPlaneCtrl->destroy(this->planes[i]);
            this->planes[i] = 0;
        }
    }

    for (i = 0; i < 1; i++) {
        if (this->sprFiles[i] != 0) {
            g3DPlaneCtrl->file.release(this->sprFiles[i]);
            this->sprFiles[i] = 0;
        }
    }
}

#pragma optimization_level reset

#ifdef NONMATCHING
BOOL CMainMenuScreenTournament::uploadGraphics(int idx)
{
    if (this->sprFiles[idx] == 0) {
        return FALSE;
    }
    if (g3DPlaneCtrl->file.tryFinalize(this->sprFiles[idx])) {
        return FALSE;
    }
    if (g3DPlaneCtrl->file.isInVram(this->sprFiles[idx])) {
        return FALSE;
    }

    g3DPlaneCtrl->file.loadToVram(this->sprFiles[idx], 0, 0);
    return TRUE;
}
#else // NONMATCHING
// clang-format off
extern "C" void _ZN10C3DSprFile11tryFinalizeEi(void);
extern "C" void _ZN10C3DSprFile8isInVramEi(void);
extern "C" void _ZN10C3DSprFile10loadToVramEihi(void);

asm BOOL CMainMenuScreenTournament::uploadGraphics(int idx)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, r0
    mov r5, r1
    add r0, r6, r5, lsl #2
    ldr r1, [r0, #0x10]
    cmp r1, #0
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldr r4, =g3DPlaneCtrl
    ldr r0, [r4]
    bl _ZN10C3DSprFile11tryFinalizeEi
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, pc}
    add r0, r6, r5, lsl #2
    ldr r1, [r0, #0x10]
    ldr r0, [r4]
    bl _ZN10C3DSprFile8isInVramEi
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, pc}
    add r0, r6, r5, lsl #2
    mov r2, #0
    ldr r1, [r0, #0x10]
    ldr r0, [r4]
    mov r3, r2
    bl _ZN10C3DSprFile10loadToVramEihi
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, pc}
}
// clang-format on
#endif // NONMATCHING

void CMainMenuScreenTournament::createPlane(int idx)
{
    if (this->planes[idx] != 0) {
        return;
    }

    pskey_t set = g3DPlaneCtrl->create(idx + 1, true);
    g3DPlaneCtrl->setTex(set, 1, this->sprFiles[idx]);
    this->planes[idx] = set;
    g3DPlaneCtrl->setGraphicIdx(set, 1, 0, false);
    g3DPlaneCtrl->setPos(set, 1, 0, 0);
    g3DPlaneCtrl->setDepth(set, 1, 0);
    g3DPlaneCtrl->setFlag(set, 1, 2, true);
}

void CMainMenuScreenTournament::advanceStep(void)
{
    BOOL found = FALSE;

    for (int step = this->step + 1; step < STEP_COUNT; step++) {
        switch (step) {
        case STEP_SHOW:
            found = TRUE;
            break;
        case STEP_EXIT:
            this->fadeBlack();
            found = TRUE;
            break;
        }

        if (found) {
            this->step = step;
            return;
        }
    }
}

void CMainMenuScreenTournament::applyStep(void)
{
    if (this->step == STEP_EXIT) {
        this->screenManager->popScene(ENGINE_MAIN);
        return;
    }

    this->state = STATE_FADE_IN;
    this->fadeIn();
}

void CMainMenuScreenTournament::init(void)
{
    MI_CpuFill8(&this->archive, 0, sizeof(this->archive));
    MI_CpuFill8(this->sprFiles, 0, sizeof(this->sprFiles));
    MI_CpuFill8(this->planes, 0, sizeof(this->planes));
    this->state = STATE_IDLE;
    this->touchReleased = FALSE;
    this->step = STEP_NONE;
    this->requestGraphics();
}

void CMainMenuScreenTournament::update(BOOL param)
{
    switch (this->state) {
    case STATE_LOADING:
        if (Archive::TryFinalize(&this->archive, 1)) {
            this->state = STATE_SETUP;
        }
        break;
    case STATE_SETUP:
        if (!this->uploadGraphics(0)) {
            return;
        }
        this->createPlane(0);
        this->advanceStep();
        this->applyStep();
        break;
    case STATE_FADE_IN:
        if (!this->isFading()) {
            this->state = STATE_WAIT_INPUT;
        }
        break;
    case STATE_FADE_OUT:
        if (!this->isFading()) {
            this->applyStep();
        }
        break;
    }
}

void CMainMenuScreenTournament::updateLate(void) {}

void CMainMenuScreenTournament::close(void)
{
    Archive::Close(&this->archive, 1);
    this->releaseGraphics();
}
