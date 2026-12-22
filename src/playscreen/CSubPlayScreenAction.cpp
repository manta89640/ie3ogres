// clang-format off
#include "playscreen/CSubPlayScreenAction.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
#include "CLogicThink.hpp"
#include "CUnitMan.hpp"
#include "CUtilGame.hpp"
#include "GameData.hpp"
#include "graphics.hpp"
#include "init/arm9_init.hpp"
#include <stdio.h>
// clang-format on

struct SBgPacHeader {
    u32 count;
    u32 plttOffs;
    u32 plttSize;
    u32 screenOffset;
    u32 screenSize;
    u32 charOffset;
    u32 charSize;
};

static const SPlaySfpEntry sActionPackEntries[] = {
    { "mcu_t00.pac", 1 },
    { "mcu_t01.pac", 2 },
    { "mgu_s00.pac", 3 },
    { "mgu_b01.pac", 4 },
    { "mgu_b02.pac", 7 },
    { "mgu_g00.pac", 5 },
    { "mgu_g01.pac", 6 },
    { "wc_level.pac", 8 },
    { NULL, 0 },
};

static inline u16 *GetHudScreenAddress(u32 charOffset)
{
    return reinterpret_cast<u16 *>(charOffset + reinterpret_cast<u32>(G2S_GetBG2CharPtr()));
}

static inline BOOL IsCanvasValid(const SCanvas *canvas)
{
    return canvas->screen != NULL && canvas->tile != NULL;
}

void CSubPlayScreenAction::updateGoalHistoryCanvas(SCanvas *canvas, int teamIdx)
{
    int head = gUtilGame->getGoalHistoryHead(teamIdx);
    int count = gUtilGame->getGoalHistoryCount(teamIdx);

    int indices[4];
    for (int i = 0; i < 4; i++) {
        indices[i] = -1;
    }

    for (int i = 0; i < 4 && i < count; i++) {
        for (int j = 3; j > 0; j--) {
            indices[j] = indices[j - 1];
        }
        indices[0] = (head + 32 - i) % 32;
    }

    RenderPlayGoalHistory(canvas, teamIdx, indices, 4);
}

#pragma push
#pragma opt_rebuildlogicals off
void CSubPlayScreenAction::loadFiles(int phase)
{
    this->loadPhase = phase;

    switch (phase) {
    case 1:
        MI_CpuFill8(this->files, 0, sizeof(this->files));
        LoadPlayPic2d("SPSAct.SPF_", &this->files[0]);
        LoadPlayTeamPic2d("mgu_tu.pkh", &this->files[13]);
        LoadPlayTeamPic2d("mgu_td.pkh", &this->files[14]);

        if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
            if (IsCanvasValid(&this->canvases[2])) {
                RenderPlayCustomTeamName(&this->canvases[2], 0);
            }
            if (IsCanvasValid(&this->canvases[3])) {
                RenderPlayCustomTeamName(&this->canvases[3], 1);
            }
        }

        this->updateGoalHistoryCanvas(&this->canvases[0], 0);
        this->updateGoalHistoryCanvas(&this->canvases[1], 1);
        gUtilGame->markEventSynced(FALSE);
        break;
    case 2: {
        s32 offset;
        size_t size;

        gLogicThink.getTeamInfo(0);
        int homeEmblemId = GetPlayTeamEmblemId(0);
        if (Archive::PackHeaderGetOffsetAndSize(this->files[13].data, homeEmblemId, &offset, &size)) {
            LoadPlayTeamPic2dEx("mgu_tu.pkb", &this->files[9], offset, size, true);
        }
        if (!IsPlayCustomTeam(0)) {
            if (Archive::PackHeaderGetOffsetAndSize(this->files[14].data, homeEmblemId, &offset, &size)) {
                LoadPlayTeamPic2dEx("mgu_td.pkb", &this->files[11], offset, size, true);
            }
        }

        gLogicThink.getTeamInfo(1);
        int awayEmblemId = GetPlayTeamEmblemId(1);
        if (Archive::PackHeaderGetOffsetAndSize(this->files[13].data, awayEmblemId, &offset, &size)) {
            LoadPlayTeamPic2dEx("mgu_tu.pkb", &this->files[10], offset, size, true);
        }
        if (!IsPlayCustomTeam(1)) {
            if (Archive::PackHeaderGetOffsetAndSize(this->files[14].data, awayEmblemId, &offset, &size)) {
                LoadPlayTeamPic2dEx("mgu_td.pkb", &this->files[12], offset, size, true);
            }
        }

        MIi_CpuClearFast(0, gSubScreen1, sizeof(gSubScreen1));
        DC_FlushRange(gSubScreen1, sizeof(gSubScreen1));
        MIi_CpuClearFast(0, gSubScreen0, sizeof(gSubScreen0));
        DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
        break;
    }
    }

    this->screenState = 1;
}
#pragma pop

void CSubPlayScreenAction::unpackFiles(void)
{
    UnpackPlaySfp(this->files[0].data, this->files, sActionPackEntries);
}

void CSubPlayScreenAction::freeFiles(void)
{
    for (int i = 0; i < 15; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

#pragma push
#pragma optimization_level 2
#pragma opt_rebuildlogicals off
BOOL CSubPlayScreenAction::setupGraphics(void)
{
    BOOL done = FALSE;
    u32 offset;
    SBgPacHeader *pac;

    switch (this->setupStep) {
    case 0: {
        SetupPlaySubBg(this->files[4].data, -1, 2);

        int tile = SetupPlaySubBg(this->files[9].data, 0, 3);
        tile = SetupPlaySubBg(this->files[10].data, tile, 4);
        if (!IsPlayCustomTeam(0)) {
            tile = SetupPlaySubBg(this->files[11].data, tile, 5);
        }
        if (!IsPlayCustomTeam(1)) {
            SetupPlaySubBg(this->files[12].data, tile, 6);
        }

        pac = (SBgPacHeader *)gDebugFont.data;
        tile = (pac->charSize >> 5) - 1;

        if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
            if (IsCanvasValid(&this->canvases[2])) {
                FillCanvasScreen(this->canvases[2].screen, 15, 2);
                tile = Graphics::SetupScreen(this->canvases[2].screen, 0x3C, tile + 1, 0);
            }
            if (IsCanvasValid(&this->canvases[3])) {
                FillCanvasScreen(this->canvases[3].screen, 15, 2);
                tile = Graphics::SetupScreen(this->canvases[3].screen, 0x3C, tile + 1, 0);
            }
        }

        if (gGameData.isWirelessMatch != 0 && this->files[8].data != NULL) {
            tile = Graphics::SetupScreen(this->files[8].data, tile + 1, 1);
        }

        tile = SetupPlaySubBg(this->files[1].data, tile, 1);
        tile = SetupPlaySubBg(this->files[2].data, tile, 1);
        tile = SetupPlaySubBg(this->files[3].data, tile, 1);
        tile = SetupPlaySubBg(this->files[5].data, tile, 7);
        tile = SetupPlaySubBg(this->files[6].data, tile, 7);
        tile = SetupPlaySubBg(this->files[7].data, tile, 8);

        if (IsCanvasValid(&this->canvases[0])) {
            tile = Graphics::SetupScreen(this->canvases[0].screen, 0x58, tile + 1, 0);
        }
        if (IsCanvasValid(&this->canvases[1])) {
            Graphics::SetupScreen(this->canvases[1].screen, 0x58, tile + 1, 0);
        }

        Graphics::LoadBGPaletteSub();
        break;
    }
    case 1: {
        Graphics::LoadBGXCharSub(0, this->files[4].data, 0);

        MIi_CpuClearFast(0, G2S_GetBG1CharPtr(), 0x20);
        DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);

        offset = Graphics::LoadBGXCharSub(1, this->files[9].data, 0x20);
        offset = Graphics::LoadBGXCharSub(1, this->files[10].data, offset);
        if (!IsPlayCustomTeam(0)) {
            offset = Graphics::LoadBGXCharSub(1, this->files[11].data, offset);
        }
        if (!IsPlayCustomTeam(1)) {
            Graphics::LoadBGXCharSub(1, this->files[12].data, offset);
        }

        pac = (SBgPacHeader *)gDebugFont.data;
        GXS_LoadBG2Char((u8 *)pac + pac->charOffset, 0, pac->charSize);
        offset = pac->charSize;

        if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
            if (IsCanvasValid(&this->canvases[2])) {
                GXS_LoadBG2Char(this->canvases[2].tile, offset, 0x3C0);
                offset += 0x3C0;
            }
            if (IsCanvasValid(&this->canvases[3])) {
                GXS_LoadBG2Char(this->canvases[3].tile, offset, 0x3C0);
                offset += 0x3C0;
            }
        }

        if (gGameData.isWirelessMatch != 0) {
            offset = Graphics::LoadBGXCharSub(2, this->files[8].data, offset);
        }

        offset = Graphics::LoadBGXCharSub(2, this->files[1].data, offset);
        offset = Graphics::LoadBGXCharSub(2, this->files[2].data, offset);
        offset = Graphics::LoadBGXCharSub(2, this->files[3].data, offset);
        offset = Graphics::LoadBGXCharSub(2, this->files[5].data, offset);
        offset = Graphics::LoadBGXCharSub(2, this->files[6].data, offset);
        offset = Graphics::LoadBGXCharSub(2, this->files[7].data, offset);

        if (IsCanvasValid(&this->canvases[0])) {
            this->canvases[0].offset = offset;
            offset += 0x580;
        }
        if (IsCanvasValid(&this->canvases[1])) {
            this->canvases[1].offset = offset;
            offset += 0x580;
        }

        pac = (SBgPacHeader *)this->files[1].data;
        if (pac != NULL) {
            this->periodScreen = GetHudScreenAddress(offset);
            GXS_LoadBG2Char((u8 *)pac + pac->screenOffset, offset, pac->screenSize);
            offset += pac->screenSize;
        }
        pac = (SBgPacHeader *)this->files[2].data;
        if (pac != NULL) {
            this->timerScreen = GetHudScreenAddress(offset);
            GXS_LoadBG2Char((u8 *)pac + pac->screenOffset, offset, pac->screenSize);
            offset += pac->screenSize;
        }
        pac = (SBgPacHeader *)this->files[3].data;
        if (pac != NULL) {
            this->scoreScreen = GetHudScreenAddress(offset);
            GXS_LoadBG2Char((u8 *)pac + pac->screenOffset, offset, pac->screenSize);
            offset += pac->screenSize;
        }
        pac = (SBgPacHeader *)this->files[5].data;
        if (pac != NULL) {
            this->gaugeBgScreen = GetHudScreenAddress(offset);
            GXS_LoadBG2Char((u8 *)pac + pac->screenOffset, offset, pac->screenSize);
            offset += pac->screenSize;
        }
        pac = (SBgPacHeader *)this->files[6].data;
        if (pac != NULL) {
            this->gaugeBarScreen = GetHudScreenAddress(offset);
            GXS_LoadBG2Char((u8 *)pac + pac->screenOffset, offset, pac->screenSize);
            offset += pac->screenSize;
        }
        if (gGameData.isWirelessMatch != 0 && this->files[8].data != NULL) {
            pac = (SBgPacHeader *)this->files[8].data;
            this->signalScreen = GetHudScreenAddress(offset);
            GXS_LoadBG2Char((u8 *)pac + pac->screenOffset, offset, pac->screenSize);
        }
        break;
    }
    case 2: {
        SBgPacHeader *bg = (SBgPacHeader *)this->files[4].data;
        if (bg != NULL) {
            GXS_LoadBG0Scr((u8 *)bg + bg->screenOffset, 0, bg->screenSize);
        }

        SBgPacHeader *homeEmblem = (SBgPacHeader *)this->files[9].data;
        if (homeEmblem != NULL) {
            Graphics::ScreenCopy(5, 4, 4, 4, (u16 *)((u8 *)homeEmblem + homeEmblem->screenOffset), gSubScreen1);
        }
        SBgPacHeader *awayEmblem = (SBgPacHeader *)this->files[10].data;
        if (awayEmblem != NULL) {
            Graphics::ScreenCopy(23, 4, 4, 4, (u16 *)((u8 *)awayEmblem + awayEmblem->screenOffset), gSubScreen1);
        }

        if (!IsPlayCustomTeam(0)) {
            SBgPacHeader *homeTeamName = (SBgPacHeader *)this->files[11].data;
            if (homeTeamName != NULL) {
                Graphics::ScreenCopy(0, 9, 15, 2, (u16 *)((u8 *)homeTeamName + homeTeamName->screenOffset), gSubScreen1);
            }
        }
        if (!IsPlayCustomTeam(1)) {
            SBgPacHeader *awayTeamName = (SBgPacHeader *)this->files[12].data;
            if (awayTeamName != NULL) {
                Graphics::ScreenCopy(17, 9, 15, 2, (u16 *)((u8 *)awayTeamName + awayTeamName->screenOffset), gSubScreen1);
            }
        }

        DC_FlushRange(gSubScreen1, sizeof(gSubScreen1));
        GXS_LoadBG1Scr(gSubScreen1, 0, sizeof(gSubScreen1));

        if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
            if (IsCanvasValid(&this->canvases[2])) {
                Graphics::ScreenCopy(0, 9, 15, 2, this->canvases[2].screen, gSubScreen0);
            }
            if (IsCanvasValid(&this->canvases[3])) {
                Graphics::ScreenCopy(17, 9, 15, 2, this->canvases[3].screen, gSubScreen0);
            }
            pac = (SBgPacHeader *)this->files[7].data;
            if (pac != NULL) {
                int x = (GetUserTeamIdx() == 0) ? 2 : 24;
                Graphics::ScreenCopy(x, 1, 6, 2, (u16 *)((u8 *)pac + pac->screenOffset), gSubScreen0);
            }
        }

        DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
        GXS_LoadBG2Scr(gSubScreen0, 0, sizeof(gSubScreen0));
        done = TRUE;
        break;
    }
    }

    this->setupStep++;
    return done;
}
#pragma pop

void CSubPlayScreenAction::uploadGoalCanvases(void)
{
    if (IsCanvasValid(&this->canvases[0]) && this->canvases[0].dirty) {
        this->canvases[0].dirty = false;
        GXS_LoadBG2Char(this->canvases[0].tile, this->canvases[0].offset, 0x580);
    }
    if (IsCanvasValid(&this->canvases[1]) && this->canvases[1].dirty) {
        this->canvases[1].dirty = false;
        GXS_LoadBG2Char(this->canvases[1].tile, this->canvases[1].offset, 0x580);
    }
}

#pragma optimization_level 2
#pragma opt_common_subs off
void CSubPlayScreenAction::drawTimer(int x, int y, const char *str)
{
    if (this->timerScreen == NULL) {
        return;
    }

    while (*str != '\0') {
        u16 *glyph;
        if (*str >= '0' && *str <= '9') {
            glyph = this->timerScreen + (*str - '0') * 4;
        } else if (*str == ':') {
            glyph = this->timerScreen + 40;
        } else {
            glyph = this->timerScreen;
        }
        Graphics::ScreenCopy(x, y, 2, 2, glyph, gSubScreen0);
        str++;
        x += 2;
    }
}
#pragma opt_common_subs reset

void CSubPlayScreenAction::drawScore(int x, int y, int score)
{
    u16 *subScr = gSubScreen0;
    if (this->scoreScreen == NULL) {
        return;
    }

    u16 *dst = (subScr + y * 32) + x;
    int rows = 6;
    while (rows > 0) {
        MIi_CpuClear16(0, dst, 22);
        rows--;
        dst += 32;
    }

    if (score > 99) {
        score = 99;
    }

    x += 6;
    if (score < 10) {
        x -= 3;
    }

    do {
        int digit = score % 10;
        Graphics::ScreenCopy(x, y, 5, 6, this->scoreScreen + digit * 30, subScr);
        score /= 10;
        x -= 6;
    } while (score > 0);
}
#pragma optimization_level reset

void CSubPlayScreenAction::drawFeverGauge(int x, int y, int level, int teamIdx)
{
    if (this->gaugeBgScreen != NULL) {
        Graphics::ScreenCopy(x, y, 15, 2, this->gaugeBgScreen + ((teamIdx * 15) << 1), gSubScreen0);
    }

    if (level >= 7) {
        return;
    }

    int barIdx;
    if (teamIdx == 0) {
        barIdx = 6 - level;
        x += 7;
    } else {
        barIdx = 13 - level;
    }
    Graphics::ScreenCopy(x, y, 8, 1, this->gaugeBarScreen + barIdx * 8, gSubScreen0);
}

#pragma opt_common_subs off
void CSubPlayScreenAction::updateTeamFooter(int gaugeX, int historyX, int teamIdx)
{
    int feverLevel;
    SCanvas *canvas = &this->canvases[teamIdx];
    feverLevel = gUtilGame->getFeverGaugeLevel(teamIdx);
    if (feverLevel == 0 && gPlayFeverActive[teamIdx] == 0) {
        Graphics::ScreenFill(gaugeX, 19, 15, 2, 0, gSubScreen0);
        int head = gUtilGame->getGoalHistoryHead(teamIdx);
        if (head != this->cachedValues[teamIdx + 4] || gUtilGame->isGoalHistoryDirty()) {
            this->cachedValues[teamIdx + 4] = head;
            this->updateGoalHistoryCanvas(canvas, teamIdx);
            gUtilGame->markEventSynced(FALSE);
        }
        Graphics::ScreenCopy(historyX, 19, canvas->width, canvas->height, canvas->screen, gSubScreen0);
    } else {
        Graphics::ScreenFill(historyX, 19, canvas->width, canvas->height, 0, gSubScreen0);
        this->drawFeverGauge(gaugeX, 19, feverLevel, teamIdx);
    }
}
#pragma opt_common_subs reset

#pragma opt_common_subs off
void CSubPlayScreenAction::updateHud(void)
{
    int elapsedSeconds = gGameData.matchClockFrames / 30;
    if (this->cachedValues[0] != elapsedSeconds) {
        this->cachedValues[0] = elapsedSeconds;
        if (elapsedSeconds > 5999) {
            elapsedSeconds = 5999;
        }
        char timerText[80];
        sprintf(timerText, "%02d:%02d", elapsedSeconds / 60, elapsedSeconds % 60);
        this->drawTimer(11, 2, timerText);
    }

    int period = gGameData.getMatchPeriod() - 1;
    if (this->cachedValues[1] != period) {
        this->cachedValues[1] = period;
        if (this->periodScreen != NULL) {
            Graphics::ScreenCopy(13, 0, 6, 2, this->periodScreen + (period * 6 << 1), gSubScreen0);
        }
    }

    int homeScore = gUtilGame->getTeamScore(0);
    if (this->cachedValues[2] != homeScore) {
        this->cachedValues[2] = homeScore;
        this->drawScore(2, 12, homeScore);
    }

    int awayScore = gUtilGame->getTeamScore(1);
    if (this->cachedValues[3] != awayScore) {
        this->cachedValues[3] = awayScore;
        this->drawScore(19, 12, awayScore);
    }

    this->updateTeamFooter(0, 2, 0);
    this->updateTeamFooter(17, 19, 1);

    DrawWirelessSignalIcon(30, 0, this->signalScreen, gSubScreen0);
}
#pragma opt_common_subs reset


#pragma optimization_level 2
void CSubPlayScreenAction::init(void)
{
    this->screenState = 0;
    for (int i = 0; i < 6; i++) {
        this->cachedValues[i] = -1;
    }

    this->periodScreen = NULL;
    this->timerScreen = NULL;
    this->scoreScreen = NULL;
    this->gaugeBgScreen = NULL;
    this->gaugeBarScreen = NULL;
    this->signalScreen = NULL;

    ClearCanvases(this->canvases, 4);

    if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
        if (IsPlayCustomTeam(0)) {
            CreateCanvas(&this->canvases[2], 15, 2);
        }
        if (IsPlayCustomTeam(1)) {
            CreateCanvas(&this->canvases[3], 15, 2);
        }
    }

    CreateCanvas(&this->canvases[0], 11, 4);
    CreateCanvas(&this->canvases[1], 11, 4);

    this->loadFiles(1);
}
#pragma optimization_level reset

void CSubPlayScreenAction::update(BOOL param)
{
    (void)param;

    if (this->screenManager->getCurSceneMain() == SCENE_PLAY_END_GAME) {
        return;
    }

    switch (this->screenState) {
    case 1:
        if (Archive::TryFinalize(this->files, 15)) {
            switch (this->loadPhase) {
            case 1:
                this->loadFiles(2);
                break;
            case 2:
                this->unpackFiles();
                this->screenState = 2;
                this->setupStep = 0;
                break;
            }
        }
        break;
    case 3:
        this->updateHud();
        break;
    }
}

void CSubPlayScreenAction::updateLate(void)
{
    if (this->screenManager->getCurSceneMain() == SCENE_PLAY_END_GAME) {
        return;
    }

    switch (this->screenState) {
    case 2:
        if (this->setupGraphics()) {
            this->freeFiles();
            if (gGameData.isWirelessMatch != 0) {
                G2S_SetWnd0Position(240, 0, 255, 15);
                GXS_SetVisibleWnd(GX_WNDMASK_W0);
                G2S_SetWnd0InsidePlane(GX_WND_PLANEMASK_BG0 | GX_WND_PLANEMASK_BG1 | GX_WND_PLANEMASK_BG2 | GX_WND_PLANEMASK_BG3, FALSE);
                G2S_SetWndOutsidePlane(GX_WND_PLANEMASK_BG0 | GX_WND_PLANEMASK_BG1 | GX_WND_PLANEMASK_BG2 | GX_WND_PLANEMASK_BG3, TRUE);
            }
            this->fadeIn();
            this->screenState = 3;
        }
        break;
    case 3:
        this->uploadGoalCanvases();
        DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
        GXS_LoadBG2Scr(gSubScreen0, 0, sizeof(gSubScreen0));
        break;
    }
}

void CSubPlayScreenAction::close(void)
{
    if (gGameData.isWirelessMatch != 0) {
        GXS_SetVisibleWnd(GX_WNDMASK_NONE);
    }

    Archive::Close(this->files, 15);
    this->freeFiles();
    FreeCanvases(this->canvases, 4);
}
