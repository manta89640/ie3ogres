// clang-format off
#include "CLogoScreenManager.hpp"

#include <cstddef>                      // for NULL

#include <nitro/gx/gx.h>                // for GX_SetDispSelect, GX_DISP_SELECT_MAIN_SUB, GX_DISP_SELECT_SUB_MAIN
#include <nitro/hw/ARM9/mmap_global.h>  // for HW_LCDC_VRAM, HW_LCDC_VRAM_SIZE
#include <nitro/mi/memory.h>            // for MI_CpuClearFast
#include <nitro/os/common/thread.h>     // for OS_Sleep

#include "audioplayer.hpp"              // for AudioPlayer, gAudioPlayer
#include "GraphicsMode.hpp"             // for SetupMainGraphicsMode, ResetMainGraphicsMode
#include "graphics.hpp"                 // for ENGINE_SUB, WhiteOutScreens, ENGINE_MAIN
#include "init/arm9_init.hpp"           // IWYU pragma: keep
// clang-format on


void CLogoScreenManager::init(void)
{
    this->startGraphics(2);
    this->mainScreen = NULL;
    this->subScreen = NULL;
    this->setScenes(SCENE_NONE, SCENE_NONE);
    this->setNextScenes(SCENE_TITLE_INIT, SCENE_TITLE_INIT);
    this->nextMainDisplay = 1;
    this->toggleDisplays = 0;

    Graphics::WhiteOutScreens();

    gAudioPlayer.FUN_0202b838(4, 0, 0);
    while (!gAudioPlayer.isBgmIdle()) {
        OS_Sleep(20);
    }
    while (!gAudioPlayer.areSeBanksReady()) {
        OS_Sleep(20);
    }

    this->updateScene();
}

void CLogoScreenManager::close(void)
{
    if (this->mainScreen != NULL) {
        this->mainScreen->close();
    }
    if (this->subScreen != NULL) {
        this->subScreen->close();
    }
    this->endGraphics(2);
}

void CLogoScreenManager::updateScene(void)
{
    SceneType nextSceneMain = this->getNextSceneMain();

    if (((this->getCurSceneMain() != nextSceneMain) || (this->sceneChanged[ENGINE_SUB])) &&
        ((this->mainScreen == NULL) || (!this->mainScreen->isFading()))) {
        if (this->mainScreen != NULL) {
            this->mainScreen->close();
        }
        switch (nextSceneMain) {
        case SCENE_TITLE_INIT:
            this->mainScreen = &this->mainScreenInit;
            break;
        case SCENE_MOVIE:
            this->mainScreen = &this->mainScreenDCBmp;
            break;
        default:
            this->mainScreen = NULL;
        }
        this->setScene(ENGINE_MAIN, nextSceneMain);
        if (this->mainScreen != NULL) {
            this->mainScreen->init();
        }
    }

    SceneType nextSceneSub = this->getNextSceneSub();

    if (((this->getCurSceneSub() != nextSceneSub) || (this->sceneChanged[ENGINE_SUB])) &&
        ((this->subScreen == NULL) || (!this->subScreen->isFading()))) {
        if (this->subScreen != NULL) {
            this->subScreen->close();
        }
        switch (nextSceneSub) {
        case SCENE_TITLE_INIT:
            this->subScreen = &this->subScreenInit;
            break;
        default:
            this->subScreen = NULL;
            break;
        }
        this->setScene(ENGINE_SUB, nextSceneSub);
        if (this->subScreen != NULL) {
            this->subScreen->init();
        }
    }
}

void CLogoScreenManager::startGraphics(u32 arg)
{
    GX_SetDispSelect(GX_DISP_SELECT_MAIN_SUB);

    if ((arg == 0) || (arg == 2)) {
        SetupMainGraphicsMode(5);
    }
    if ((arg - 1) <= 1) {
        SetupSubGraphicsMode(5);
    }
}

void CLogoScreenManager::endGraphics(u32 arg)
{
    if ((arg == 0) || (arg == 2)) {
        ResetMainGraphicsMode();
    }
    if ((arg - 1) <= 1) {
        ResetSubGraphicsMode();
    }
    if (arg == 2) {
        MI_CpuClearFast(reinterpret_cast<void *>(HW_LCDC_VRAM), HW_LCDC_VRAM_SIZE);
    }
    GX_SetDispSelect(GX_DISP_SELECT_SUB_MAIN);
}
