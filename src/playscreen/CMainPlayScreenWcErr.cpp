// clang-format off
#include "playscreen/CMainPlayScreenWcErr.hpp"
#include "init/arm9_init.hpp"
#include "AudioPlayer.hpp"
#include "C3DGameChar.hpp"
#include "C3DGameEffect.hpp"
#include "C3DGameMap.hpp"
#include "C3DGameMapObject.hpp"
#include "C3DPlaneCtrl.hpp"
#include "C3DSpriteCtrl.hpp"
#include "CBgMenuManager.hpp"
#include "CBgMenuRadioButton.hpp"
#include "CFontManager.hpp"
#include "graphics.hpp"
// clang-format on

struct SPacHeader {
    u32 count;
    u32 plttOffs;
    u32 plttSize;
    u32 screenOffset;
    u32 screenSize;
};

static const SPlaySfpEntry sPackEntries[] = {
    { "wmdn_bg00.pac", 1 },
    { "wmd_b02.pac", 2 },
    { "wmd_w00.pac", 3 },
    { NULL, 0 },
};

static inline BOOL isCanvasValid(const SCanvas *canvas)
{
    return (canvas->screen != NULL && canvas->tile != NULL) ? TRUE : FALSE;
}

void CMainPlayScreenWcErr::setState(int nextState)
{
    if (this->screenState == nextState) {
        return;
    }

    this->screenState = nextState;
    if (nextState == 4) {
        this->closeTimer = 150;
        this->confirmed = false;
    }
}

void CMainPlayScreenWcErr::loadFiles(void)
{
    MI_CpuFill8(this->files, 0, sizeof(this->files));
    LoadPlayPic2d("MPSWic.SPF_", &this->files[0]);
    this->setState(1);
}

void CMainPlayScreenWcErr::unpackFiles(void)
{
    UnpackPlaySfp(this->files[0].data, this->files, sPackEntries);
}

void CMainPlayScreenWcErr::setupGraphics(void)
{
    u32 charOffset;

    MI_CpuClearFast(G2_GetBG1CharPtr(), 0x20);
    DC_FlushRange(G2_GetBG1CharPtr(), 0x20);

    charOffset = 0x20;
    int tileOffset = 0;
    tileOffset = SetupPlayMainBg(this->files[3].data, tileOffset, 3, 1, &charOffset);
    SetupPlayMainBg(this->files[2].data, tileOffset, 2, 1, &charOffset);

    MI_CpuClearFast(G2_GetBG2CharPtr(), 0x20);
    DC_FlushRange(G2_GetBG2CharPtr(), 0x20);

    charOffset = 0x20;
    tileOffset = SetupPlayMainBg(this->files[1].data, 0, 1, 2, &charOffset);

    SPacHeader *bgPac = static_cast<SPacHeader *>(this->files[1].data);
    if (bgPac != NULL) {
        GX_LoadBG2Scr(reinterpret_cast<u8 *>(bgPac) + bgPac->screenOffset, 0, bgPac->screenSize);
    }

    if (isCanvasValid(&this->messageCanvas)) {
        this->messageCanvas.offset = charOffset;
        Graphics::SetupScreen(this->messageCanvas.screen, (u32)(this->messageCanvas.width * this->messageCanvas.height) * 2, tileOffset + 1, 0);
        charOffset += (u32)(this->messageCanvas.width * this->messageCanvas.height) * 0x20;
    }

    Graphics::LoadBGPaletteMain();
}

void CMainPlayScreenWcErr::freeFiles(void)
{
    for (int i = 0; i < 4; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

void CMainPlayScreenWcErr::setupMenu(void)
{
    gBgMenuManager.deleteAll(ENGINE_MAIN, 0);
    gBgMenuRadioButton.reset();

    SPacHeader *winPac = static_cast<SPacHeader *>(this->files[3].data);
    if (winPac != NULL) {
        gBgMenuManager.addStatic(
            ENGINE_MAIN, 1, 0, 2, 0, 3, 5, 26, 13, 3, reinterpret_cast<u8 *>(winPac) + winPac->screenOffset);
    }

    SPacHeader *btnPac = static_cast<SPacHeader *>(this->files[2].data);
    if (btnPac != NULL) {
        void *btnScreen = reinterpret_cast<u8 *>(btnPac) + btnPac->screenOffset;
        SBgMenuElementInit init;
        init.x = 13;
        init.y = 14;
        init.w = 6;
        init.h = 3;
        init.boundX = 0;
        init.boundY = 0;
        init.boundW = 48;
        init.boundH = 24;
        init.palette = 2;
        init.screen = btnScreen;

        gBgMenuManager.addDynamic(ENGINE_MAIN, 1, 1, 0, &init, 0, 0, 0);
        gBgMenuManager.hideID(ENGINE_MAIN, 1);
        this->okButtonKey = static_cast<u8>(gBgMenuRadioButton.create(0, 1, 0, 10));
    }

    SCanvas *canvas = &this->messageCanvas;
    if (isCanvasValid(canvas)) {
        gFont12Manager->setSpacing(1, 4);
        int textY = (canvas->height * 8 - 20) / 2 + 6;
        this->drawMessageText(
            0, textY, "\x5B\x92\xCA\x90\x4D/\x82\xC2\x82\xA4\x82\xB5\x82\xF1\x5D\x82\xAA\x5B\x90\xD8\x92\x66/\x82\xB9\x82\xC2\x82\xBE\x82\xF1\x5D\x82\xB3\x82\xEA\x82\xDC\x82\xB5\x82\xBD\x81\x42",
            canvas);
        gFont12Manager->resetSpacing();

        gBgMenuManager.addStatic(
            ENGINE_MAIN, 0, 0, 2, 0, 4, 5, static_cast<u8>(canvas->width),
            static_cast<u8>(canvas->height), 0, canvas->screen);
    }
}

void CMainPlayScreenWcErr::drawMessageText(int x, int y, const char *text, SCanvas *canvas)
{
    char buf[80];

    ClearCanvasTiles(canvas);
    MI_CpuCopy8(text, buf, sizeof(buf));
    Graphics::DrawTextTileWithRuby(
        buf, canvas->tile, canvas->width * 8, canvas->height * 8, 3, 3, 1, 0, x, y, CFontManager::ALIGNEMENT_CENTER);
    DC_FlushRange(canvas->tile, (u32)(canvas->width * canvas->height) * 0x20);
    canvas->dirty = true;
}

void CMainPlayScreenWcErr::updateKeys(u16 pressed, u16 held)
{
    (void)held;

    if (this->screenState != 4 || this->touching) {
        return;
    }

    if (gBgMenuManager.isFlashActive(ENGINE_MAIN) || this->confirmed) {
        return;
    }

    if (pressed & PAD_BUTTON_A) {
        gAudioPlayer.playEffect(6);
        if (this->closeTimer > 7) {
            this->closeTimer = 7;
        }
        this->confirmed = true;
        this->needsRedraw = true;
        if (gBgMenuRadioButton.releaseButton(this->okButtonKey, true)) {
            gBgMenuManager.releaseButton(this->okButtonKey);
        }
    }
}

int CMainPlayScreenWcErr::hitTest(int x, int y)
{
    return gBgMenuManager.getHit(ENGINE_MAIN, x, y);
}

void CMainPlayScreenWcErr::onTouchPress(void)
{
}

void CMainPlayScreenWcErr::onTouchMove(void)
{
    if (this->currentHitId == this->pressHitId) {
        gBgMenuRadioButton.activateGx(this->pressHitId);
    } else {
        int key = gBgMenuRadioButton.deactivateGx(this->pressHitId);
        if (key >= 0) {
            gBgMenuRadioButton.releaseButton(key, true);
        }
    }
}

void CMainPlayScreenWcErr::onTouchRelease(void)
{
    if (this->pressHitId != 1) {
        return;
    }

    gAudioPlayer.playEffect(6);
    this->confirmed = true;
    this->needsRedraw = true;
    if (this->closeTimer > 7) {
        this->closeTimer = 7;
    }
    if (gBgMenuRadioButton.releaseButton(this->okButtonKey, true)) {
        gBgMenuManager.releaseButton(this->okButtonKey);
    }
}

void CMainPlayScreenWcErr::updateTP(TPData *tp)
{
    if (this->screenState != 4) {
        return;
    }

    if (gBgMenuManager.isFlashActive(ENGINE_MAIN) || this->confirmed) {
        return;
    }

    if (gBgMenuManager.isFlashActive(ENGINE_MAIN) || this->confirmed) {
        return;
    }

    if (tp->touch == TP_TOUCH_ON) {
        if (tp->validity != TP_VALIDITY_VALID) {
            return;
        }

        if (!this->touching) {
            this->touching = true;
            this->pressHitId = this->hitTest(tp->x, tp->y);
            if (this->pressHitId != 0) {
                this->onTouchPress();
            }
        }

        this->touchX = tp->x;
        this->touchY = tp->y;
        this->currentHitId = this->hitTest(this->touchX, this->touchY);
        if (this->pressHitId != 0) {
            this->onTouchMove();
        }
    } else {
        if (this->touching && this->pressHitId != 0 && this->currentHitId == this->pressHitId) {
            this->onTouchRelease();
        }
        this->currentHitId = 0;
        this->pressHitId = 0;
        this->touching = false;
    }
}

void CMainPlayScreenWcErr::update(int param)
{
    (void)param;

    switch (this->screenState) {
    case 0:
        return;

    case 1:
        if (Archive::TryFinalize(this->files, 4)) {
            this->unpackFiles();
            this->setState(2);
        }
        break;

    case 2:
        break;

    case 3:
        g3DSpriteCtrl->finalize();
        g3DGameMap->finalize();
        g3DGameMapObject->finalize();
        g3DGameChar->finalize();
        g3DGameEffect->destroy();
        g3DPlaneCtrl->finalize();
        this->setupMenu();
        this->fadeIn();
        this->setState(4);
        break;

    case 4:
        if (this->needsRedraw) {
            this->needsRedraw = false;
            this->setupMenu();
        }
        gBgMenuManager.updateGraphics(ENGINE_MAIN);
        if (this->closeTimer > 0) {
            this->closeTimer--;
            if (this->closeTimer <= 0) {
                Graphics::FadeScreensBlack(6);
                this->screenManager->setNextScenes(SCENE_PLAY_END_GAME, SCENE_NONE);
            }
        }
        break;
    }
}

void CMainPlayScreenWcErr::updateLate(void)
{
    switch (this->screenState) {
    case 0:
    case 1:
        return;

    case 2:
        this->setupGraphics();
        this->setState(3);
        return;
    }

    if (isCanvasValid(&this->messageCanvas) && this->messageCanvas.dirty) {
        this->messageCanvas.dirty = false;
        GX_LoadBG3Char(
            this->messageCanvas.tile, this->messageCanvas.offset,
            (u32)(this->messageCanvas.width * this->messageCanvas.height) * 0x20);
    }

    gBgMenuManager.draw(ENGINE_MAIN);
}

void CMainPlayScreenWcErr::init(void)
{
    this->screenState = 0;
    this->inputBlocked = false;
    this->touching = false;
    this->touchX = -1;
    this->touchY = -1;
    this->pressHitId = 0;
    this->currentHitId = 0;
    this->touchReserved = 0;
    this->needsRedraw = false;
    gPlaySubMenuActive = 0;

    gBgMenuManager.init(ENGINE_MAIN);
    MI_CpuFill8(&this->messageCanvas, 0, sizeof(this->messageCanvas));
    ClearCanvases(&this->messageCanvas, 1);
    CreateCanvas(&this->messageCanvas, 24, 6);
    MI_CpuFill8(&this->okButtonKey, 0, sizeof(this->okButtonKey));
    gBgMenuRadioButton.init(1);
    this->loadFiles();

    gAudioPlayer.stopAllBgm(100);
    gAudioPlayer.stopAllEffects(0);
    gAudioPlayer.stopStream(0, 100);
    gPlayLoader.reset();
}

void CMainPlayScreenWcErr::close(void)
{
    Archive::Close(this->files, 4);
    this->freeFiles();
    this->clearPlayBgVram();
    gBgMenuManager.finalize(ENGINE_MAIN);
    gBgMenuRadioButton.finalize();
    FreeCanvases(&this->messageCanvas, 1);
}
