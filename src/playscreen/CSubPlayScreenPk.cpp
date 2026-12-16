// clang-format off
#include "playscreen/CSubPlayScreenPk.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
#include "CBgMenuManager.hpp"
#include "CLogicThink.hpp"
#include "CUtilGame.hpp"
#include "graphics.hpp"
#include "init/arm9_init.hpp"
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

static const SPlaySfpEntry sPkPackEntries[] = {
    { "pkup_bg00.pac", 8 },
    { "pkup_c00.pac", 9 },
    { "pkup_i00.pac", 10 },
    { "pkup_s00.pac", 11 },
    { "pkup_s01.pac", 12 },
    { "pkup_w00.pac", 13 },
    { "pkup_w02.pac", 14 },
    { "pkup_w01.pac", 15 },
    { "wc_level.pac", 1 },
    { NULL, 0 },
};

void CSubPlayScreenPk::unpackFiles(void)
{
    UnpackPlaySfp(this->files[0].data, this->files, sPkPackEntries);
}

void CSubPlayScreenPk::loadFiles(int phase)
{
    this->loadPhase = phase;

    switch (phase) {
    case 1:
        LoadPlayPic2d("SPSPk.SPF_", &this->files[0]);
        LoadPlayTeamPic2d("pkup_e.pkh", &this->files[5]);
        LoadPlayTeamPic2d("pkup_t.pkh", &this->files[2]);
        break;
    case 2: {
        s32 offset;
        size_t size;
        int code;
        for (int i = 0; i < 2; i++) {
            gLogicThink.getTeamInfo(i);
            code = GetPlayTeamEmblemId(i);
            if (Archive::PackHeaderGetOffsetAndSize(this->files[5].data, code, &offset, &size)) {
                LoadPlayTeamPic2dEx("pkup_e.pkb", &this->files[i + 6], offset, size, true);
            }

            if (IsPlayCustomTeam(i)) {
                code = i + 201;
            }
            if (Archive::PackHeaderGetOffsetAndSize(this->files[2].data, code, &offset, &size)) {
                LoadPlayTeamPic2dEx("pkup_t.pkb", &this->files[i + 3], offset, size, true);
            }
        }
        break;
    }
    }

    this->screenState = 1;
}

void CSubPlayScreenPk::onLoadComplete(void)
{
    switch (this->loadPhase) {
    case 1:
        this->loadFiles(2);
        break;
    case 2:
        this->unpackFiles();
        this->screenState = 2;
        break;
    }
}

void CSubPlayScreenPk::freeFiles(void)
{
    for (int i = 0; i < 16; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

void CSubPlayScreenPk::uploadGraphics(void)
{
    gBgMenuManager.finalize(ENGINE_SUB);
    gBgMenuManager.init(ENGINE_SUB);

    u32 charOffset = 0;
    SBgPacHeader *bg0 = static_cast<SBgPacHeader *>(this->files[8].data);
    if (bg0 != NULL) {
        SetupPlaySubBg(bg0, -1, 2, 0, &charOffset);
        GXS_LoadBG0Scr(reinterpret_cast<u8 *>(bg0) + bg0->screenOffset, 0, bg0->screenSize);
    }

    charOffset = 0x20;
    MIi_CpuClearFast(0, G2S_GetBG1CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);

    int tileOffset = SetupPlaySubBg(this->files[13].data, 0, 1, 1, &charOffset);
    tileOffset = SetupPlaySubBg(this->files[15].data, tileOffset, 1, 1, &charOffset);

    charOffset = 0x20;
    MIi_CpuClearFast(0, G2S_GetBG1CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);

    tileOffset = SetupPlaySubBg(this->files[10].data, 0, 3, 2, &charOffset);
    tileOffset = SetupPlaySubBg(this->files[11].data, tileOffset, 1, 2, &charOffset);
    tileOffset = SetupPlaySubBg(this->files[9].data, tileOffset, 1, 2, &charOffset);
    tileOffset = SetupPlaySubBg(this->files[12].data, tileOffset, 1, 2, &charOffset);
    tileOffset = SetupPlaySubBg(this->files[6].data, tileOffset, 4, 2, &charOffset);
    tileOffset = SetupPlaySubBg(this->files[7].data, tileOffset, 5, 2, &charOffset);
    tileOffset = SetupPlaySubBg(this->files[3].data, tileOffset, 6, 2, &charOffset);
    tileOffset = SetupPlaySubBg(this->files[4].data, tileOffset, 6, 2, &charOffset);
    SetupPlaySubBg(this->files[1].data, tileOffset, 7, 2, &charOffset);

    Graphics::LoadBGPaletteSub();
}

void CSubPlayScreenPk::setupStaticElements(void)
{
    SBgPacHeader *pac;

    pac = static_cast<SBgPacHeader *>(this->files[15].data);
    if (pac != NULL) {
        gBgMenuManager.addStatic(
            ENGINE_SUB, 1, 0, 1, 1, 5, 1, 22, 6, 1, reinterpret_cast<u8 *>(pac) + pac->screenOffset);
    }

    pac = static_cast<SBgPacHeader *>(this->files[13].data);
    if (pac != NULL) {
        gBgMenuManager.addStatic(
            ENGINE_SUB, 1, 0, 1, 1, 0, 8, 32, 14, 1, reinterpret_cast<u8 *>(pac) + pac->screenOffset);
    }

    pac = static_cast<SBgPacHeader *>(this->files[3].data);
    if (pac != NULL) {
        gBgMenuManager.addStatic(
            ENGINE_SUB, 0, 0, 1, 1, 7, 1, 6, 2, 6, reinterpret_cast<u8 *>(pac) + pac->screenOffset);
    }

    pac = static_cast<SBgPacHeader *>(this->files[4].data);
    if (pac != NULL) {
        gBgMenuManager.addStatic(
            ENGINE_SUB, 0, 0, 1, 1, 19, 1, 6, 2, 6, reinterpret_cast<u8 *>(pac) + pac->screenOffset);
    }

    pac = static_cast<SBgPacHeader *>(this->files[6].data);
    if (pac != NULL) {
        gBgMenuManager.addStatic(
            ENGINE_SUB, 0, 0, 1, 1, 1, 11, 5, 5, 4, reinterpret_cast<u8 *>(pac) + pac->screenOffset);
    }

    pac = static_cast<SBgPacHeader *>(this->files[7].data);
    if (pac != NULL) {
        gBgMenuManager.addStatic(
            ENGINE_SUB, 0, 0, 1, 1, 1, 16, 5, 5, 5, reinterpret_cast<u8 *>(pac) + pac->screenOffset);
    }
}

void CSubPlayScreenPk::drawScoreNumber(int x, int y, int value)
{
    SBgPacHeader *pac = static_cast<SBgPacHeader *>(this->files[11].data);
    if (pac == NULL) {
        return;
    }

    u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(pac) + pac->screenOffset);
    if (value >= 100) {
        value %= 100;
    }

    x += 3;
    do {
        gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 1, 2, x, y, 3, 4, 1, &scr[(value % 10) * 12]);
        value /= 10;
        x -= 3;
    } while (value > 0);
}

void CSubPlayScreenPk::drawRoundNumber(int x, int y, int value)
{
    SBgPacHeader *pac = static_cast<SBgPacHeader *>(this->files[12].data);
    if (pac == NULL) {
        return;
    }

    u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(pac) + pac->screenOffset);
    if (value >= 100) {
        value %= 100;
    }

    x += 1;
    do {
        gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 1, 2, x, y, 1, 2, 1, &scr[(value % 10) * 2]);
        value /= 10;
        x -= 1;
    } while (value > 0);
}

void CSubPlayScreenPk::drawKickResults(void)
{
    SBgPacHeader *iconPac = static_cast<SBgPacHeader *>(this->files[10].data);
    if (iconPac == NULL) {
        return;
    }

    BOOL done = FALSE;
    int x = 7;
    int y;
    u16 *tileScr;
    u16 *iconScr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(iconPac) + iconPac->screenOffset);

    for (int col = 0; col < 5 && !done; x += 5, col++) {
        y = 12;
        for (int team = 0; team < 2; team++) {
            switch (this->kickHistory[team][col]) {
            default: {
                done = TRUE;
                SBgPacHeader *cursorPac = static_cast<SBgPacHeader *>(this->files[9].data);
                if (cursorPac != NULL) {
                    tileScr =
                        reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(cursorPac) + cursorPac->screenOffset)
                        + team * 25;
                    gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 1, 2, x - 1, y - 1, 5, 5, 1, tileScr);
                }
                break;
            }
            case 1:
                tileScr = iconScr;
                break;
            case 2:
                tileScr = iconScr + 9;
                break;
            }
            if (done) {
                break;
            }
            gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 1, 2, x, y, 3, 3, 3, tileScr);
            y += 5;
        }
    }
}

void CSubPlayScreenPk::updateScoreboard(void)
{
    gBgMenuManager.deleteGroup(ENGINE_SUB, 2, 0);

    this->drawScoreNumber(7, 3, this->teamScore[0]);
    this->drawScoreNumber(19, 3, this->teamScore[1]);

    int x = 8;
    int startRound = 1;
    if (this->displayRound >= 5) {
        startRound = this->displayRound - 4;
    }

    for (int i = 0; i < 5; i++) {
        this->drawRoundNumber(x, 9, startRound);
        startRound++;
        x += 5;
    }

    this->drawKickResults();
    DrawPlayWirelessSignal(30, 0, ENGINE_SUB, 0, this->files[1].data, 2, 7);
}

void CSubPlayScreenPk::updatePkState(void)
{
    SPkState state;
    gUtilGame->getPkState(&state);

    int round = state.round;
    if (round >= 5 && state.score[0] == state.score[1] && state.kickResult[1] != 0) {
        round++;
    }

    this->teamScore[0] = state.score[0];
    this->teamScore[1] = state.score[1];

    if (this->displayRound != round) {
        this->displayRound = round;
        if (round > 5) {
            for (int i = 1; i < 5; i++) {
                this->kickHistory[0][i - 1] = this->kickHistory[0][i];
                this->kickHistory[1][i - 1] = this->kickHistory[1][i];
            }
            this->kickHistory[0][4] = 0;
            this->kickHistory[1][4] = 0;
        }
    }

    if (this->displayRound >= 5) {
        if (round == state.round) {
            this->kickHistory[0][4] = state.kickResult[0];
            this->kickHistory[1][4] = state.kickResult[1];
        } else {
            this->kickHistory[0][3] = state.kickResult[0];
            this->kickHistory[1][3] = state.kickResult[1];
        }
    } else if (this->displayRound > 0) {
        this->kickHistory[0][this->displayRound - 1] = state.kickResult[0];
        this->kickHistory[1][this->displayRound - 1] = state.kickResult[1];
    }
}

void CSubPlayScreenPk::init(void)
{
    this->screenState = 0;
    MI_CpuFill8(this->files, 0, sizeof(this->files));
    MI_CpuFill8(this->teamScore, 0, sizeof(this->teamScore));
    MI_CpuFill8(this->kickHistory, 0, sizeof(this->kickHistory));
    this->displayRound = 0;

    gBgMenuManager.init(ENGINE_SUB);
    this->loadFiles(1);
}

void CSubPlayScreenPk::update(int param)
{
    switch (this->screenState) {
    case 1:
        if (Archive::TryFinalize(this->files, 16)) {
            this->onLoadComplete();
        }
        break;
    case 3:
        this->screenState = 4;
        this->setupStaticElements();
        this->fadeIn();
    case 4:
        this->updatePkState();
        this->updateScoreboard();
        gBgMenuManager.updateGraphics(ENGINE_SUB);
        break;
    }
}

void CSubPlayScreenPk::updateLate(void)
{
    switch (this->screenState) {
    case 2:
        this->uploadGraphics();
        this->screenState = 3;
        break;
    case 4:
        gBgMenuManager.draw(ENGINE_SUB);
        break;
    }
}

void CSubPlayScreenPk::close(void)
{
    Archive::Close(this->files, 16);
    this->freeFiles();
    gBgMenuManager.finalize(ENGINE_SUB);
}
