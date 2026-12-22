// clang-format off
#include "CMainAdventureScreenTaisenResult.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CScreenManager.hpp"
#include "CSprButtonCtrl.hpp"
#include "AudioPlayer.hpp"
#include "CSprAnimCtrl.hpp"
#include "graphics.hpp"
// clang-format on

void CMainAdventureScreenTaisenResult::releaseButton(int id)
{
    if (id <= 0)
        return;
    gSprButtonCtrl->findButton(id);
    if (id == 1)
        gSprButtonCtrl->pendingKeys = PAD_BUTTON_B;
}

CMainAdventureScreenTaisenResult::CMainAdventureScreenTaisenResult(CScreenManager *manager) : manager(manager)
{
    for (unsigned i = 0; i < 10; ++i)
        sprites[i] = 0;
}

void CMainAdventureScreenTaisenResult::updateKeys(u16 pressed, u16 held)
{
    if (gSprAnimCtrl->isBusy())
        return;
    if (gSprButtonCtrl->isBusy()) {
        pressed = gSprButtonCtrl->pendingKeys;
        if (!pressed)
            return;
        gSprButtonCtrl->pendingKeys = 0;
    }
    if (phase == 5 && page == 0 && (pressed & PAD_BUTTON_B)) {
        gAudioPlayer.playEffect(4);
        gSprButtonCtrl->activateButton(1);
        beginExit();
    }
}

#pragma opt_propagation off
void CMainAdventureScreenTaisenResult::updateTP(TPData *tp)
{
    BOOL mode = FALSE;
    if (gSprAnimCtrl->isBusy() || phase != 5)
        return;
    switch (gSprButtonCtrl->handleTouch(tp, mode)) {
    case 1:
        pressButton(gSprButtonCtrl->getFocusedId());
        break;
    case 2:
        releaseButton(gSprButtonCtrl->getFocusedId());
        break;
    }
}

#pragma opt_propagation reset

void CMainAdventureScreenTaisenResult::init()
{
    savedPlanes = GX_GetVisiblePlane();
    gSprButtonCtrl->reset();
    gSprAnimCtrl->reset();
    blackOut();
    phase = 0;
    MI_CpuFill8(files, 0, sizeof(files));
    MI_CpuFill8(sprites, 0, sizeof(sprites));
    MI_CpuFill8(groups, 0, sizeof(groups));
    g3DPlaneCtrl->acquire();
}

void CMainAdventureScreenTaisenResult::update(BOOL active)
{
    switch (phase) {
    case 0:
        if (!Archive::TryFinalize(&files[0], 1))
            break;
        loadFiles();
        phase = 1;
    case 1:
        if (!Archive::TryFinalize(&files[0], 1))
            break;
        loadSprites();
        phase = 2;
    case 2:
        if (!spritesReady())
            break;
        uploadSprites();
        phase = 3;
    case 3:
        selectPage(0);
    case 4:
        if (gSprAnimCtrl->isBusy())
            break;
        resetPage(page);
        refreshPage();
        fadeIn();
        phase = 5;
        break;
    case 6:
        if (gSprAnimCtrl->isBusy() || !isFading())
            break;
        fadeBlack();
        phase = 7;
    case 7:
        if (!isFading())
            manager->popScene(ENGINE_MAIN);
        break;
    }
    gSprAnimCtrl->update(gDeltaTime);
}

void CMainAdventureScreenTaisenResult::updateLate()
{
}

#pragma opt_propagation off
void CMainAdventureScreenTaisenResult::close()
{
    GX_SetVisiblePlane(savedPlanes);
    gSprButtonCtrl->clear();
    gSprAnimCtrl->clear();
    releaseResources();
    g3DPlaneCtrl->release();
}
#pragma opt_propagation reset

CMainAdventureScreenTaisenResult::~CMainAdventureScreenTaisenResult()
{
}
