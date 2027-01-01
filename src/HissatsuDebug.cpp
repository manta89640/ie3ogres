// clang-format off
#include "HissatsuDebug.hpp"

#ifdef ENABLE_HISSATSU_DEBUG

#include <cstdio>
#include <cstring>

#include <nitro.h>

#include "C3DDevice.hpp"
#include "CLogicThink.hpp"
#include "CSceneScriptManager.hpp"
#include "CScreenManager.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "CUtilGame.hpp"
#include "GameData.hpp"
#include "RenderStats.hpp"
#include "archive.hpp"
#include "gamemodes.hpp"
#include "graphics.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

SHissatsuDebugConfig gHissatsuDebugConfig = {
    HISSATSU_DEBUG_MAGIC,
    1,
    HISSATSU_DEBUG_DEFAULT_CMD_ID,
    HISSATSU_DEBUG_DEFAULT_ACT_CODE,
    HISSATSU_DEBUG_DEFAULT_VARIANT,
    HISSATSU_DEBUG_DEFAULT_OUTCOME,
    HISSATSU_DEBUG_DEFAULT_GRADE,
    HISSATSU_DEBUG_DEFAULT_SIDE,
    HISSATSU_DEBUG_DEFAULT_CASTER,
    HISSATSU_DEBUG_DEFAULT_PARTNER1,
    HISSATSU_DEBUG_DEFAULT_PARTNER2,
    HISSATSU_DEBUG_DEFAULT_DEFENDER,
    HISSATSU_DEBUG_DEFAULT_HOME_WEAR,
    HISSATSU_DEBUG_DEFAULT_AWAY_WEAR,
    HISSATSU_DEBUG_DEFAULT_STADIUM,
    HISSATSU_DEBUG_DEFAULT_AUTO_PLAY,
    0,
    0,
};

namespace {

enum DebugState {
    STATE_MENU = 0,
    STATE_LOADING_FIELD = 1,
    STATE_LAUNCH_ACT = 2,
    STATE_PLAYING = 3,
};

enum MenuRow {
    ROW_CMD_ID = 0,
    ROW_ACT_CODE,
    ROW_VARIANT,
    ROW_OUTCOME,
    ROW_GRADE,
    ROW_SIDE,
    ROW_PRESET,
    ROW_CASTER,
    ROW_PARTNER1,
    ROW_PARTNER2,
    ROW_DEFENDER,
    ROW_HOME_WEAR,
    ROW_AWAY_WEAR,
    ROW_STADIUM,
    ROW_COUNT,
};

struct SPlayerPreset {
    const char *name;
    u16 caster;
    u16 partner1;
    u16 partner2;
    u16 defender;
    u16 homeWear;
    u16 awayWear;
};

static const SPlayerPreset sPresets[] = {
    {"CUSTOM",    10,   30,    1,    1, 481,   5},
    {"RAIMON",    10,   30,    1,    1,   1,   5},
    {"IJ TRIO",   10, 3001, 3004, 3010, 481, 483},
    {"BODY M/L/S",10,    3,    5,    1, 481,   5},
    {"FUBUKI/KAZ",2329,  2, 2370, 2121, 481,  37},
    {"OGRE",    3369, 2090, 2089,    1, 483, 481},
    {"ZEUS/APH", 190, 2090, 2089, 2121,  37,   5},
};
static const int sPresetCount = (int)(sizeof(sPresets) / sizeof(sPresets[0]));

// 8x8 1bpp bitmap font for ASCII 0x20..0x7F (96 glyphs, MSB = left pixel).
static const u8 sFont8x8[96][8] = {
    {0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00}, // ' '
    {0x18,0x3C,0x3C,0x18,0x18,0x00,0x18,0x00}, // '!'
    {0x6C,0x6C,0x24,0x00,0x00,0x00,0x00,0x00}, // '"'
    {0x6C,0x6C,0xFE,0x6C,0xFE,0x6C,0x6C,0x00}, // '#'
    {0x18,0x3E,0x60,0x3C,0x06,0x7C,0x18,0x00}, // '$'
    {0x00,0xC6,0xCC,0x18,0x30,0x66,0xC6,0x00}, // '%'
    {0x38,0x6C,0x38,0x76,0xDC,0xCC,0x76,0x00}, // '&'
    {0x18,0x18,0x30,0x00,0x00,0x00,0x00,0x00}, // '''
    {0x0C,0x18,0x30,0x30,0x30,0x18,0x0C,0x00}, // '('
    {0x30,0x18,0x0C,0x0C,0x0C,0x18,0x30,0x00}, // ')'
    {0x00,0x66,0x3C,0xFF,0x3C,0x66,0x00,0x00}, // '*'
    {0x00,0x18,0x18,0x7E,0x18,0x18,0x00,0x00}, // '+'
    {0x00,0x00,0x00,0x00,0x00,0x18,0x18,0x30}, // ','
    {0x00,0x00,0x00,0x7E,0x00,0x00,0x00,0x00}, // '-'
    {0x00,0x00,0x00,0x00,0x00,0x18,0x18,0x00}, // '.'
    {0x06,0x0C,0x18,0x30,0x60,0xC0,0x80,0x00}, // '/'
    {0x7C,0xC6,0xCE,0xD6,0xE6,0xC6,0x7C,0x00}, // '0'
    {0x18,0x38,0x18,0x18,0x18,0x18,0x7E,0x00}, // '1'
    {0x7C,0xC6,0x06,0x1C,0x30,0x66,0xFE,0x00}, // '2'
    {0x7C,0xC6,0x06,0x3C,0x06,0xC6,0x7C,0x00}, // '3'
    {0x1C,0x3C,0x6C,0xCC,0xFE,0x0C,0x1E,0x00}, // '4'
    {0xFE,0xC0,0xFC,0x06,0x06,0xC6,0x7C,0x00}, // '5'
    {0x38,0x60,0xC0,0xFC,0xC6,0xC6,0x7C,0x00}, // '6'
    {0xFE,0xC6,0x0C,0x18,0x30,0x30,0x30,0x00}, // '7'
    {0x7C,0xC6,0xC6,0x7C,0xC6,0xC6,0x7C,0x00}, // '8'
    {0x7C,0xC6,0xC6,0x7E,0x06,0x0C,0x78,0x00}, // '9'
    {0x00,0x18,0x18,0x00,0x00,0x18,0x18,0x00}, // ':'
    {0x00,0x18,0x18,0x00,0x00,0x18,0x18,0x30}, // ';'
    {0x0C,0x18,0x30,0x60,0x30,0x18,0x0C,0x00}, // '<'
    {0x00,0x00,0x7E,0x00,0x00,0x7E,0x00,0x00}, // '='
    {0x60,0x30,0x18,0x0C,0x18,0x30,0x60,0x00}, // '>'
    {0x7C,0xC6,0x0C,0x18,0x18,0x00,0x18,0x00}, // '?'
    {0x7C,0xC6,0xDE,0xDE,0xDE,0xC0,0x78,0x00}, // '@'
    {0x38,0x6C,0xC6,0xFE,0xC6,0xC6,0xC6,0x00}, // 'A'
    {0xFC,0x66,0x66,0x7C,0x66,0x66,0xFC,0x00}, // 'B'
    {0x3C,0x66,0xC0,0xC0,0xC0,0x66,0x3C,0x00}, // 'C'
    {0xF8,0x6C,0x66,0x66,0x66,0x6C,0xF8,0x00}, // 'D'
    {0xFE,0x62,0x68,0x78,0x68,0x62,0xFE,0x00}, // 'E'
    {0xFE,0x62,0x68,0x78,0x68,0x60,0xF0,0x00}, // 'F'
    {0x3C,0x66,0xC0,0xC0,0xCE,0x66,0x3E,0x00}, // 'G'
    {0xC6,0xC6,0xC6,0xFE,0xC6,0xC6,0xC6,0x00}, // 'H'
    {0x3C,0x18,0x18,0x18,0x18,0x18,0x3C,0x00}, // 'I'
    {0x1E,0x0C,0x0C,0x0C,0xCC,0xCC,0x78,0x00}, // 'J'
    {0xE6,0x66,0x6C,0x78,0x6C,0x66,0xE6,0x00}, // 'K'
    {0xF0,0x60,0x60,0x60,0x62,0x66,0xFE,0x00}, // 'L'
    {0xC6,0xEE,0xFE,0xFE,0xD6,0xC6,0xC6,0x00}, // 'M'
    {0xC6,0xE6,0xF6,0xDE,0xCE,0xC6,0xC6,0x00}, // 'N'
    {0x38,0x6C,0xC6,0xC6,0xC6,0x6C,0x38,0x00}, // 'O'
    {0xFC,0x66,0x66,0x7C,0x60,0x60,0xF0,0x00}, // 'P'
    {0x7C,0xC6,0xC6,0xC6,0xD6,0xDE,0x7C,0x06}, // 'Q'
    {0xFC,0x66,0x66,0x7C,0x6C,0x66,0xE6,0x00}, // 'R'
    {0x7C,0xC6,0x60,0x38,0x0C,0xC6,0x7C,0x00}, // 'S'
    {0x7E,0x5A,0x18,0x18,0x18,0x18,0x3C,0x00}, // 'T'
    {0xC6,0xC6,0xC6,0xC6,0xC6,0xC6,0x7C,0x00}, // 'U'
    {0xC6,0xC6,0xC6,0xC6,0x6C,0x38,0x10,0x00}, // 'V'
    {0xC6,0xC6,0xC6,0xD6,0xFE,0xEE,0xC6,0x00}, // 'W'
    {0xC6,0xC6,0x6C,0x38,0x6C,0xC6,0xC6,0x00}, // 'X'
    {0x66,0x66,0x66,0x3C,0x18,0x18,0x3C,0x00}, // 'Y'
    {0xFE,0xC6,0x8C,0x18,0x32,0x66,0xFE,0x00}, // 'Z'
    {0x3C,0x30,0x30,0x30,0x30,0x30,0x3C,0x00}, // '['
    {0xC0,0x60,0x30,0x18,0x0C,0x06,0x02,0x00}, // '\'
    {0x3C,0x0C,0x0C,0x0C,0x0C,0x0C,0x3C,0x00}, // ']'
    {0x10,0x38,0x6C,0xC6,0x00,0x00,0x00,0x00}, // '^'
    {0x00,0x00,0x00,0x00,0x00,0x00,0x00,0xFF}, // '_'
    {0x30,0x18,0x0C,0x00,0x00,0x00,0x00,0x00}, // '`'
    {0x00,0x00,0x78,0x0C,0x7C,0xCC,0x76,0x00}, // 'a'
    {0xE0,0x60,0x7C,0x66,0x66,0x66,0xDC,0x00}, // 'b'
    {0x00,0x00,0x7C,0xC6,0xC0,0xC6,0x7C,0x00}, // 'c'
    {0x1C,0x0C,0x7C,0xCC,0xCC,0xCC,0x76,0x00}, // 'd'
    {0x00,0x00,0x7C,0xC6,0xFE,0xC0,0x7C,0x00}, // 'e'
    {0x38,0x6C,0x60,0xF0,0x60,0x60,0xF0,0x00}, // 'f'
    {0x00,0x00,0x76,0xCC,0xCC,0x7C,0x0C,0xF8}, // 'g'
    {0xE0,0x60,0x6C,0x76,0x66,0x66,0xE6,0x00}, // 'h'
    {0x18,0x00,0x38,0x18,0x18,0x18,0x3C,0x00}, // 'i'
    {0x06,0x00,0x0E,0x06,0x06,0x66,0x66,0x3C}, // 'j'
    {0xE0,0x60,0x66,0x6C,0x78,0x6C,0xE6,0x00}, // 'k'
    {0x38,0x18,0x18,0x18,0x18,0x18,0x3C,0x00}, // 'l'
    {0x00,0x00,0xEC,0xFE,0xD6,0xD6,0xC6,0x00}, // 'm'
    {0x00,0x00,0xDC,0x66,0x66,0x66,0x66,0x00}, // 'n'
    {0x00,0x00,0x7C,0xC6,0xC6,0xC6,0x7C,0x00}, // 'o'
    {0x00,0x00,0xDC,0x66,0x66,0x7C,0x60,0xF0}, // 'p'
    {0x00,0x00,0x76,0xCC,0xCC,0x7C,0x0C,0x1E}, // 'q'
    {0x00,0x00,0xDC,0x76,0x60,0x60,0xF0,0x00}, // 'r'
    {0x00,0x00,0x7C,0xC0,0x7C,0x06,0xFC,0x00}, // 's'
    {0x30,0x30,0x7C,0x30,0x30,0x36,0x1C,0x00}, // 't'
    {0x00,0x00,0xCC,0xCC,0xCC,0xCC,0x76,0x00}, // 'u'
    {0x00,0x00,0xC6,0xC6,0x6C,0x38,0x10,0x00}, // 'v'
    {0x00,0x00,0xC6,0xD6,0xD6,0xFE,0x6C,0x00}, // 'w'
    {0x00,0x00,0xC6,0x6C,0x38,0x6C,0xC6,0x00}, // 'x'
    {0x00,0x00,0xC6,0xC6,0xC6,0x7E,0x06,0xFC}, // 'y'
    {0x00,0x00,0xFE,0x8C,0x18,0x32,0xFE,0x00}, // 'z'
    {0x0E,0x18,0x18,0x70,0x18,0x18,0x0E,0x00}, // '{'
    {0x18,0x18,0x18,0x00,0x18,0x18,0x18,0x00}, // '|'
    {0x70,0x18,0x18,0x0E,0x18,0x18,0x70,0x00}, // '}'
    {0x76,0xDC,0x00,0x00,0x00,0x00,0x00,0x00}, // '~'
    {0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF}, // 0x7F
};

static BOOL sActive = FALSE;
static int sState = STATE_MENU;
static int sCursor = 0;
static int sPresetIdx = 0;
static BOOL sDirty = TRUE;
static BOOL sFontUploaded = FALSE;
static SFileData sFieldFiles[3];
static BOOL sResourcesInited = FALSE;
static char sStatusMsg[33] = "READY";
static char sRenderReport[48];
static u32 sStartLineUnderflows;
static u32 sStartListOverflows;
static char sStadiumName[16] = "mv03g01";
static u16 sLastLoadedStadium = 0xFFFF;
static u16 sRepeatKey = 0;
static int sRepeatTimer = 0;

static u32 sFontTiles4bpp[96 * 8];

static const u8 *cmdRaw(int cmdId)
{
    SCommandInfo *info = gLogicThink.getCommandInfo(cmdId);
    return (const u8 *)info;
}

static s32 cmdActCode(int cmdId)
{
    const u8 *p = cmdRaw(cmdId);
    return p != NULL ? *(const s32 *)(p + 0x1C) : 0;
}

static s32 cmdActCodeAlt(int cmdId)
{
    const u8 *p = cmdRaw(cmdId);
    return p != NULL ? *(const s32 *)(p + 0x20) : 0;
}

static u8 cmdCategory(int cmdId)
{
    const u8 *p = cmdRaw(cmdId);
    return p != NULL ? p[0x00] : 0;
}

static u8 cmdPartnerCount(int cmdId)
{
    const u8 *p = cmdRaw(cmdId);
    return p != NULL ? p[0x0A] : 0;
}

static u8 cmdFlags(int cmdId)
{
    const u8 *p = cmdRaw(cmdId);
    return p != NULL ? p[0x13] : 0;
}

static const char *categoryTag(u8 cat)
{
    switch (cat) {
    case 5:  return "DRB";
    case 6:  return "BLK";
    case 7:  return "SHT";
    case 8:  return "GK ";
    case 9:  return "SKL";
    case 20: return "SYS";
    default: return "---";
    }
}

static char bodyTypeChar(u16 unitNo)
{
    st_unit_base base;
    if (!gLogicThink.getUnitBase(unitNo, &base)) {
        return '?';
    }
    switch (base.bodyType) {
    case 0: return 'M';
    case 1: return 'L';
    case 2: return 'S';
    default: return '?';
    }
}

static s32 resolveActCode(void)
{
    SHissatsuDebugConfig &c = gHissatsuDebugConfig;
    if (c.rawActCode > 0) {
        return c.rawActCode;
    }
    s32 base = cmdActCode(c.cmdId);
    s32 alt = cmdActCodeAlt(c.cmdId);
    if (c.variant == 0) {
        return base;
    }
    if (c.variant == 1) {
        if (alt > 0) {
            return alt;
        }
        return base > 0 ? base + 9 : 0;
    }
    // variant 2..10 -> base + 1..9
    return base > 0 ? base + (c.variant - 1) : 0;
}

static BOOL isKeeperImpact(s32 actCode)
{
    return (actCode >= 100001 && actCode <= 100008) || actCode == 800009;
}

static int findCmdForActCode(s32 actCode)
{
    if (actCode <= 0 || isKeeperImpact(actCode)) {
        return gHissatsuDebugConfig.cmdId;
    }
    s32 actBase = (actCode / 10) * 10;
    for (int i = 0; i < 512; i++) {
        s32 a = cmdActCode(i);
        s32 b = cmdActCodeAlt(i);
        if (a == actCode || b == actCode) {
            return i;
        }
    }
    for (int i = 0; i < 512; i++) {
        s32 a = cmdActCode(i);
        if (a > 0 && (a / 10) * 10 == actBase) {
            return i;
        }
    }
    return gHissatsuDebugConfig.cmdId;
}

static int resolveCommand(s32 actCode)
{
    const SHissatsuDebugConfig &c = gHissatsuDebugConfig;
    return c.rawActCode > 0 ? findCmdForActCode(actCode) : (int)c.cmdId;
}

static BOOL isShootBlockAct(int cmdId, s32 actCode)
{
    return actCode > 0 && cmdCategory(cmdId) == 6 && actCode == cmdActCodeAlt(cmdId);
}

static int playbackOutcome(BOOL shootBlock)
{
    int outcome = gHissatsuDebugConfig.outcome;
    if (shootBlock) {
        return outcome == 2 ? 2 : 1;
    }
    return outcome >= 0 && outcome <= 2 ? outcome : 0;
}

static int stepValidCmd(int cur, int delta)
{
    int step = (delta > 0) ? 1 : -1;
    int count = (delta > 0) ? delta : -delta;
    for (int n = 0; n < count; n++) {
        for (int tries = 0; tries < 512; tries++) {
            cur = (cur + step + 512) % 512;
            if (cmdActCode(cur) > 0 || cmdActCodeAlt(cur) > 0) {
                break;
            }
        }
    }
    return cur;
}

static u16 stepValidUnit(u16 cur, int delta)
{
    int val = (int)cur;
    int step = (delta > 0) ? 1 : -1;
    int count = (delta > 0) ? delta : -delta;
    st_unit_base base;
    for (int n = 0; n < count; n++) {
        for (int tries = 0; tries < 4095; tries++) {
            val += step;
            if (val < 1) {
                val = 4095;
            } else if (val > 4095) {
                val = 1;
            }
            if (gLogicThink.getUnitBase((u16)val, &base)) {
                break;
            }
        }
    }
    return (u16)val;
}

static u16 stepValidStadium(u16 cur, int delta)
{
    const int first = 3;
    const int last = 154;
    const int count = last - first + 1;
    int val = (int)cur + delta;
    while (val < first) {
        val += count;
    }
    while (val > last) {
        val -= count;
    }
    return (u16)val;
}

static void buildFont4bpp(void)
{
    for (int ch = 0; ch < 96; ch++) {
        for (int row = 0; row < 8; row++) {
            u8 bits = sFont8x8[ch][row];
            u32 word = 0;
            for (int col = 0; col < 8; col++) {
                u32 pix = (bits & (0x80 >> col)) ? 1U : 2U;
                word |= (pix << (col * 4));
            }
            sFontTiles4bpp[ch * 8 + row] = word;
        }
    }
}

static void initSubBgUi(void)
{
    buildFont4bpp();

    MI_CpuClearFast(gSubScreen0, sizeof(gSubScreen0));
    MI_CpuClearFast(gSubScreen1, sizeof(gSubScreen1));
    MI_CpuClearFast(gSubScreen2, sizeof(gSubScreen2));

    DC_FlushRange(sFontTiles4bpp, sizeof(sFontTiles4bpp));
    GXS_LoadBG0Char(sFontTiles4bpp, 0, sizeof(sFontTiles4bpp));
    GXS_LoadBG1Scr(gSubScreen1, 0, sizeof(gSubScreen1));
    GXS_LoadBG2Scr(gSubScreen0, 0, sizeof(gSubScreen0));

    // Palette 0: white text on dark navy
    Graphics::SetBGPaletteDirect(ENGINE_SUB, 0, 0, GX_RGB(2, 3, 7));
    Graphics::SetBGPaletteDirect(ENGINE_SUB, 0, 1, GX_RGB(31, 31, 31));
    Graphics::SetBGPaletteDirect(ENGINE_SUB, 0, 2, GX_RGB(2, 3, 7));

    // Palette 1: yellow text on highlight blue (selected row)
    Graphics::SetBGPaletteDirect(ENGINE_SUB, 1, 0, GX_RGB(4, 9, 18));
    Graphics::SetBGPaletteDirect(ENGINE_SUB, 1, 1, GX_RGB(31, 31, 6));
    Graphics::SetBGPaletteDirect(ENGINE_SUB, 1, 2, GX_RGB(4, 9, 18));

    // Palette 2: cyan header text
    Graphics::SetBGPaletteDirect(ENGINE_SUB, 2, 0, GX_RGB(2, 3, 7));
    Graphics::SetBGPaletteDirect(ENGINE_SUB, 2, 1, GX_RGB(8, 29, 31));
    Graphics::SetBGPaletteDirect(ENGINE_SUB, 2, 2, GX_RGB(2, 3, 7));

    // Palette 3: soft green/gray footer & hints
    Graphics::SetBGPaletteDirect(ENGINE_SUB, 3, 0, GX_RGB(2, 3, 7));
    Graphics::SetBGPaletteDirect(ENGINE_SUB, 3, 1, GX_RGB(18, 25, 18));
    Graphics::SetBGPaletteDirect(ENGINE_SUB, 3, 2, GX_RGB(2, 3, 7));

    // Palette 4: alert/error red-orange
    Graphics::SetBGPaletteDirect(ENGINE_SUB, 4, 0, GX_RGB(2, 3, 7));
    Graphics::SetBGPaletteDirect(ENGINE_SUB, 4, 1, GX_RGB(31, 10, 8));
    Graphics::SetBGPaletteDirect(ENGINE_SUB, 4, 2, GX_RGB(2, 3, 7));

    Graphics::LoadBGPaletteSub();
    GXS_SetVisiblePlane(GX_PLANEMASK_BG0);
    Graphics::FadeInSub(1);
    sFontUploaded = TRUE;
    sDirty = TRUE;
}

static void putTextRow(int row, int pal, const char *text)
{
    if (row < 0 || row >= 24) {
        return;
    }
    u16 *dst = &gSubScreen2[row * 32];
    u16 palBits = (u16)((pal & 0xF) << 12);
    int len = 0;
    while (text[len] != '\0' && len < 32) {
        unsigned char ch = (unsigned char)text[len];
        if (ch < 0x20 || ch > 0x7F) {
            ch = '?';
        }
        dst[len] = (u16)(palBits | (ch - 0x20));
        len++;
    }
    while (len < 32) {
        dst[len] = palBits;
        len++;
    }
}

static void redrawUi(void)
{
    if (!sFontUploaded) {
        initSubBgUi();
    }

    SHissatsuDebugConfig &c = gHissatsuDebugConfig;
    char line[48];
    s32 act = resolveActCode();
    u8 cat = cmdCategory(c.cmdId);
    u8 pcnt = cmdPartnerCount(c.cmdId);
    u8 flg = cmdFlags(c.cmdId);
    s32 alt = cmdActCodeAlt(c.cmdId);

    putTextRow(0, 2, "=== HISSATSU DEBUG TESTER ===");

    // Row 0: CMD ID
    sprintf(line, "%c CMD    :%3d [%s %dP%s%s]",
            (sCursor == ROW_CMD_ID) ? '>' : ' ',
            (int)c.cmdId, categoryTag(cat), (int)(pcnt + 1),
            (flg & 6) ? " SB" : "", (flg & 8) ? " SC" : "");
    putTextRow(2, (sCursor == ROW_CMD_ID) ? 1 : 0, line);

    // Row 1: ACT CODE (auto vs raw)
    sprintf(line, "%c ACT    :%06d %s",
            (sCursor == ROW_ACT_CODE) ? '>' : ' ',
            (int)act, (c.rawActCode > 0) ? "[RAW]" : "[AUTO]");
    putTextRow(3, (sCursor == ROW_ACT_CODE) ? 1 : 0, line);

    // Row 2: VARIANT
    if (c.rawActCode > 0) {
        sprintf(line, "%c VARIANT:RAW OVERRIDE", (sCursor == ROW_VARIANT) ? '>' : ' ');
    } else if (c.variant == 0) {
        sprintf(line, "%c VARIANT:0 BASE (%06d)", (sCursor == ROW_VARIANT) ? '>' : ' ', (int)cmdActCode(c.cmdId));
    } else if (c.variant == 1) {
        sprintf(line, "%c VARIANT:1 ALT  (%06d%s)", (sCursor == ROW_VARIANT) ? '>' : ' ',
                (int)act, (alt > 0) ? "" : "*");
    } else {
        sprintf(line, "%c VARIANT:%d BASE+%d (%06d)", (sCursor == ROW_VARIANT) ? '>' : ' ',
                (int)c.variant, (int)(c.variant - 1), (int)act);
    }
    putTextRow(4, (sCursor == ROW_VARIANT) ? 1 : 0, line);

    // Row 3: OUTCOME
    static const char *sOutcomeNames[3] = {
        "0 GOAL/ATK/NONE",
        "1 PUNCH/DEF/SB",
        "2 CATCH/DEF/SC",
    };
    BOOL shootBlock = isShootBlockAct(resolveCommand(act), act);
    int outcome = playbackOutcome(shootBlock);
    const char *outcomeName = sOutcomeNames[outcome];
    if (shootBlock) {
        outcomeName = outcome == 2 ? "2 FULL BLOCK" : "1 POWER DOWN";
    }
    sprintf(line, "%c OUTCOME:%s", (sCursor == ROW_OUTCOME) ? '>' : ' ', outcomeName);
    putTextRow(5, (sCursor == ROW_OUTCOME) ? 1 : 0, line);

    // Row 4: GRADE
    sprintf(line, "%c GRADE  :%d (EVO TIER 0-4)", (sCursor == ROW_GRADE) ? '>' : ' ', (int)c.grade);
    putTextRow(6, (sCursor == ROW_GRADE) ? 1 : 0, line);

    // Row 5: SIDE
    sprintf(line, "%c SIDE   :%d (%s)", (sCursor == ROW_SIDE) ? '>' : ' ',
            (int)c.side, (c.side == 1) ? "HOME" : "AWAY");
    putTextRow(7, (sCursor == ROW_SIDE) ? 1 : 0, line);

    // Row 6: PLAYER PRESET
    sprintf(line, "%c PRESET :%s", (sCursor == ROW_PRESET) ? '>' : ' ', sPresets[sPresetIdx].name);
    putTextRow(8, (sCursor == ROW_PRESET) ? 1 : 0, line);

    // Row 7..10: L1, L2, L3, DF/GK
    sprintf(line, "%c L1 CAST:%04d (%c)", (sCursor == ROW_CASTER) ? '>' : ' ',
            (int)c.casterNo, bodyTypeChar(c.casterNo));
    putTextRow(9, (sCursor == ROW_CASTER) ? 1 : 0, line);

    sprintf(line, "%c L2 P1  :%04d (%c)", (sCursor == ROW_PARTNER1) ? '>' : ' ',
            (int)c.partner1No, bodyTypeChar(c.partner1No));
    putTextRow(10, (sCursor == ROW_PARTNER1) ? 1 : 0, line);

    sprintf(line, "%c L3 P2  :%04d (%c)", (sCursor == ROW_PARTNER2) ? '>' : ' ',
            (int)c.partner2No, bodyTypeChar(c.partner2No));
    putTextRow(11, (sCursor == ROW_PARTNER2) ? 1 : 0, line);

    sprintf(line, "%c DF/GK  :%04d (%c)", (sCursor == ROW_DEFENDER) ? '>' : ' ',
            (int)c.defenderNo, bodyTypeChar(c.defenderNo));
    putTextRow(12, (sCursor == ROW_DEFENDER) ? 1 : 0, line);

    // Row 11..12: WEAR
    sprintf(line, "%c WEAR H :%03d", (sCursor == ROW_HOME_WEAR) ? '>' : ' ', (int)c.homeWearNo);
    putTextRow(13, (sCursor == ROW_HOME_WEAR) ? 1 : 0, line);

    sprintf(line, "%c WEAR A :%03d", (sCursor == ROW_AWAY_WEAR) ? '>' : ' ', (int)c.awayWearNo);
    putTextRow(14, (sCursor == ROW_AWAY_WEAR) ? 1 : 0, line);

    // Row 13: STADIUM
    sprintf(line, "%c STADIUM:%03d (%s)", (sCursor == ROW_STADIUM) ? '>' : ' ',
            (int)c.stadiumId,
            (sLastLoadedStadium == c.stadiumId) ? sStadiumName : "...");
    putTextRow(15, (sCursor == ROW_STADIUM) ? 1 : 0, line);

    putTextRow(16, 2, "--------------------------------");

    int stPal = (c.statusCode < 0) ? 4 : 3;
    sprintf(line, "STATUS: %s", sStatusMsg);
    putTextRow(17, stPal, line);

    if (sState == STATE_PLAYING) {
        putTextRow(19, 1, "PLAYING CUTSCENE ON BOTTOM...   ");
        putTextRow(20, 3, "B / START : STOP & BACK TO MENU ");
        putTextRow(21, 3, "                                ");
        putTextRow(22, 3, "                                ");
    } else {
        putTextRow(19, 3, "A/START:PLAY  X:ALT  Y:RAW ACT  ");
        putTextRow(20, 3, "UP/DN:ROW LT/RT:+-1 L/R:+-10    ");
        putTextRow(21, 3, "HOLD B+L/R:+-100  SEL:EXIT TITLE");
        putTextRow(22, 3, "                                ");
    }
    putTextRow(1, 0, "");
    putTextRow(18, 0, sRenderReport);
    putTextRow(23, 0, "");

    DC_FlushRange(gSubScreen2, sizeof(gSubScreen2));
    GXS_LoadBG0Scr(gSubScreen2, 0, sizeof(gSubScreen2));
    sDirty = FALSE;
}

static void applyPreset(int idx)
{
    if (idx <= 0 || idx >= sPresetCount) {
        return;
    }
    SHissatsuDebugConfig &c = gHissatsuDebugConfig;
    c.casterNo = sPresets[idx].caster;
    c.partner1No = sPresets[idx].partner1;
    c.partner2No = sPresets[idx].partner2;
    c.defenderNo = sPresets[idx].defender;
    c.homeWearNo = sPresets[idx].homeWear;
    c.awayWearNo = sPresets[idx].awayWear;
}

static void adjustRow(int delta)
{
    SHissatsuDebugConfig &c = gHissatsuDebugConfig;
    switch (sCursor) {
    case ROW_CMD_ID:
        c.rawActCode = 0;
        c.cmdId = stepValidCmd((int)c.cmdId, delta);
        c.variant = 0;
        break;
    case ROW_ACT_CODE:
        if (c.rawActCode <= 0) {
            c.rawActCode = resolveActCode();
            if (c.rawActCode <= 0) {
                c.rawActCode = 100000;
            }
        }
        c.rawActCode += delta;
        if (c.rawActCode < 1) {
            c.rawActCode = 1;
        }
        break;
    case ROW_VARIANT:
        c.rawActCode = 0;
        c.variant = (c.variant + delta) % 11;
        if (c.variant < 0) {
            c.variant += 11;
        }
        break;
    case ROW_OUTCOME: {
        s32 act = resolveActCode();
        if (isShootBlockAct(resolveCommand(act), act)) {
            c.outcome = playbackOutcome(TRUE) == 1 ? 2 : 1;
        } else {
            c.outcome = (c.outcome + delta) % 3;
            if (c.outcome < 0) {
                c.outcome += 3;
            }
        }
        break;
    }
    case ROW_GRADE:
        c.grade = (c.grade + delta) % 5;
        if (c.grade < 0) {
            c.grade += 5;
        }
        break;
    case ROW_SIDE:
        c.side = (c.side == 1) ? 2 : 1;
        break;
    case ROW_PRESET:
        sPresetIdx = (sPresetIdx + ((delta > 0) ? 1 : -1) + sPresetCount) % sPresetCount;
        applyPreset(sPresetIdx);
        break;
    case ROW_CASTER:
        c.casterNo = stepValidUnit(c.casterNo, delta);
        sPresetIdx = 0;
        break;
    case ROW_PARTNER1:
        c.partner1No = stepValidUnit(c.partner1No, delta);
        sPresetIdx = 0;
        break;
    case ROW_PARTNER2:
        c.partner2No = stepValidUnit(c.partner2No, delta);
        sPresetIdx = 0;
        break;
    case ROW_DEFENDER:
        c.defenderNo = stepValidUnit(c.defenderNo, delta);
        sPresetIdx = 0;
        break;
    case ROW_HOME_WEAR: {
        int w = (int)c.homeWearNo + delta;
        while (w < 1) w += 600;
        while (w > 600) w -= 600;
        c.homeWearNo = (u16)w;
        sPresetIdx = 0;
        break;
    }
    case ROW_AWAY_WEAR: {
        int w = (int)c.awayWearNo + delta;
        while (w < 1) w += 600;
        while (w > 600) w -= 600;
        c.awayWearNo = (u16)w;
        sPresetIdx = 0;
        break;
    }
    case ROW_STADIUM:
        c.stadiumId = stepValidStadium(c.stadiumId, delta);
        break;
    }
    c.statusCode = 0;
    sprintf(sStatusMsg, "READY");
    sDirty = TRUE;
}

static void teachMoveWithPartners(Unit *unit, u16 cmdId, u16 p1, u16 p2, int grade, int fallbackSlot)
{
    if (unit == NULL || cmdId == 0) {
        return;
    }
    static const u8 sGradeCounts[5] = {0, 20, 40, 70, 99};
    u8 useCnt = sGradeCounts[(grade >= 0 && grade <= 4) ? grade : 0];

    st_unit_save *save = unit->getSaveData();
    int slot = (int)unit->findSpCmdSlot(cmdId);
    if (slot >= 6) {
        slot = fallbackSlot;
        UnitSaveSetSpCmd(save, slot, cmdId);
    }
    UnitSaveSetSpCmdCnt(save, slot, useCnt);
    UnitSaveSetPartnerNo(save, slot, 0, p1);
    UnitSaveSetPartnerNo(save, slot, 1, p2);
}

static void setupMatchStateForAct(s32 actCode)
{
    SHissatsuDebugConfig &c = gHissatsuDebugConfig;
    int resolvedCmd = resolveCommand(actCode);
    int outcome = playbackOutcome(isShootBlockAct(resolvedCmd, actCode));
    u8 cat = cmdCategory(resolvedCmd);

    int atkTeam = (c.side == 2) ? 1 : 0;
    int defTeam = atkTeam ^ 1;

    gGameData.home_team = 0;
    gGameData.isWirelessMatch = 0;
    gGameData.isMultiPlayer = 0;
    gGameData.teamControl[0] = 0;
    gGameData.teamControl[1] = 2;
    gGameData.fieldId = c.stadiumId;
    gGameData.matchPhase = 1;
    gGameData.matchSubPhase = 0;

    // Configure team uniforms, default boots, and gloves for both teams.
    st_team_info *team0 = gLogicThink.getTeamInfo(0);
    st_team_info *team1 = gLogicThink.getTeamInfo(1);
    if (team0 != NULL) {
        team0->tir.wearNo_ = c.homeWearNo;
        team0->tir.wearNoNext_ = c.homeWearNo;
        team0->tir.homeUniformFlg = 1;
        team0->tir.defaultShoes = 971;
        team0->tir.defaultShoes_GK = 971;
        team0->tir.defaultGlove = 991;
        team0->glove = 991;
    }
    if (team1 != NULL) {
        team1->tir.wearNo_ = c.awayWearNo;
        team1->tir.wearNoNext_ = c.awayWearNo;
        team1->tir.homeUniformFlg = 1;
        team1->tir.defaultShoes = 152;
        team1->tir.defaultShoes_GK = 152;
        team1->tir.defaultGlove = 202;
        team1->glove = 202;
    }

    // Reset and populate active units.
    gActiveUnitMan->clearAllUnits();

    Unit *uCaster = gActiveUnitMan->addUnit(0, atkTeam, c.casterNo, 99);
    Unit *uP1 = NULL;
    if (c.partner1No != 0 && c.partner1No != c.casterNo) {
        uP1 = gActiveUnitMan->addUnit(1, atkTeam, c.partner1No, 99);
    }
    Unit *uP2 = NULL;
    if (c.partner2No != 0 && c.partner2No != c.casterNo && c.partner2No != c.partner1No) {
        uP2 = gActiveUnitMan->addUnit(2, atkTeam, c.partner2No, 99);
    }
    Unit *uDef = gActiveUnitMan->addUnit(11, defTeam, c.defenderNo, 99);

    Unit *secondDefender = NULL;
    if (resolvedCmd == 465 || resolvedCmd == 210) {
        secondDefender = gActiveUnitMan->addUnit(12, defTeam, c.defenderNo == 5 ? 6 : 5, 99);
    }

    BOOL casterIsGk = (cat == 4 || cat == 8);
    BOOL defIsGk = (cat != 5 && cat != 6);

    Unit *units[5] = {uCaster, uP1, uP2, uDef, secondDefender};
    for (int i = 0; i < 5; i++) {
        Unit *u = units[i];
        if (u == NULL) {
            continue;
        }
        st_team_info *ti = (i >= 3) ? ((defTeam == 0) ? team0 : team1) : ((atkTeam == 0) ? team0 : team1);
        if (ti != NULL && u->getSaveData() != NULL) {
            UnitSaveSetItemId(u->getSaveData(), 0, ti->tir.defaultShoes);
            UnitSaveSetItemId(u->getSaveData(), 3, ti->tir.defaultGlove);
        }
        u->addStatusFlags(8); // isOnField
        u->fullHeal();
        if (u->fieldPresence != NULL) {
            u->fieldPresence->pos.x = gFieldEnvData.fieldOrigin[0];
            u->fieldPresence->pos.y = gFieldEnvData.fieldOrigin[1];
            u->fieldPresence->pos.z = 0;
        }
    }

    if (uCaster != NULL) {
        if (casterIsGk) {
            uCaster->addStatusFlags(0x80);
        }
        teachMoveWithPartners(uCaster, (u16)c.cmdId, c.partner1No, c.partner2No, c.grade, 4);
        if (resolvedCmd != c.cmdId && resolvedCmd > 0) {
            teachMoveWithPartners(uCaster, (u16)resolvedCmd, c.partner1No, c.partner2No, c.grade, 5);
        }
    }
    if (resolvedCmd == 487) {
        teachMoveWithPartners(uP1, 483, 0, 0, 0, 4);
        teachMoveWithPartners(uP2, 468, 0, 0, 0, 4);
    }
    if (uDef != NULL) {
        if (defIsGk) {
            uDef->addStatusFlags(0x80);
        }
        teachMoveWithPartners(uDef, (u16)resolvedCmd, c.partner1No, c.partner2No, c.grade, 4);
    }

    gUtilGame->resetMatchRecords();
    for (int i = 0; i < 16; i++) {
        gUtilGame->resetMatchSlot();
    }
    gUtilGame->resetMatchEvents();
    gUtilGame->initFieldEntities();
    gUtilGame->initUnitModels();
    gUtilGame->setTeamUserControl(0, TRUE);
    gUtilGame->setTeamCpuControl(0, FALSE);
    gUtilGame->setTeamUserControl(1, FALSE);
    gUtilGame->setTeamCpuControl(1, TRUE);
    gUtilGame->initMatchState();

    // Re-assert on-field / GK flags after initMatchState() before rebuilding thinkManager roster.
    for (int i = 0; i < 5; i++) {
        Unit *u = units[i];
        if (u != NULL) {
            u->addStatusFlags(8);
        }
    }
    if (uCaster != NULL && casterIsGk) {
        uCaster->addStatusFlags(0x80);
    }
    if (uDef != NULL && defIsGk) {
        uDef->addStatusFlags(0x80);
    }

    gLogicThink.rebuildRosterCache();
    gUtilGame->setMatchActive(TRUE);
    gUtilGame->setMatchHudActive(TRUE);

    // Ball state at center of field, owned by caster.
    s8 casterIdx = (uCaster != NULL) ? (s8)uCaster->companionIdx : (s8)0;
    s8 defIdx = (uDef != NULL) ? (s8)uDef->companionIdx : casterIdx;
    gBall.pos.x = gFieldEnvData.fieldOrigin[0];
    gBall.pos.y = 0;
    gBall.pos.z = gFieldEnvData.fieldOrigin[1];
    gBall.ownerUnitIdx = casterIdx;
    gBall.lastOwnerUnitIdx = casterIdx;
    gBall.groundFlag = 4;
    gBall.bounceFlag = 4;

    // Record one replay snapshot so getEventPacketData(0) returns a valid packet.
    gUtilGame->updateFieldUnits(TRUE, FALSE);
    u8 *pkt = gUtilGame->getEventPacketData(0);
    if (pkt != NULL) {
        pkt[0x25] = 4;
        pkt[0x26] = 4;
        int keeperTeam = isKeeperImpact(actCode) ? defTeam : atkTeam;
        int wantSide = (gUtilGame->getTeamOnPitchSide(0) == keeperTeam) ? 0 : 1;
        fx32 midZ = gFieldEnvData.fieldOrigin[1];
        *(fx32 *)(pkt + 4) = (wantSide == 0) ? (midZ + FX32_CONST(10.0)) : (midZ - FX32_CONST(10.0));
    }

    // Populate ShootRecord (op_4009, op_400b, op_400c, op_400d).
    ShootRecord *shootRec = gUtilGame->allocShootRecord();
    if (shootRec != NULL) {
        MI_CpuFill8(shootRec, 0, sizeof(ShootRecord));
        if (casterIsGk) {
            shootRec->shooterIdx = defIdx;
            shootRec->keeperIdx = casterIdx;
            shootRec->shooterCmd = cmdCategory(c.cmdId) == 7 ? c.cmdId : 140;
            shootRec->keeperCmd = (s16)resolvedCmd;
        } else {
            shootRec->shooterIdx = casterIdx;
            shootRec->keeperIdx = defIdx;
            shootRec->shooterCmd = (s16)resolvedCmd;
            shootRec->keeperCmd = 162;
        }
        shootRec->chainStep = (u8)outcome;
        shootRec->setShooterPower(100);
        shootRec->setKeeperPower(100);
    }

    // Populate EncountRecord (op_4011, op_4012, op_4013, op_4014).
    EncountRecord *encRec = gUtilGame->allocEncountRecord();
    if (encRec != NULL) {
        MI_CpuFill8(encRec, 0, sizeof(EncountRecord));
        if (cat == 6) {
            // Block move: caster is defender (side 2), df/gk is attacker (side 1).
            encRec->attackerIds[0] = defIdx;
            encRec->defenderIds[0] = casterIdx;
            encRec->attackerCmd = 101;
            encRec->defenderCmd = (s16)resolvedCmd;
            encRec->encountFlags = 2;
        } else {
            // Dribble or other move: caster is attacker (side 1), df/gk is defender (side 2).
            encRec->attackerIds[0] = casterIdx;
            encRec->defenderIds[0] = defIdx;
            encRec->attackerCmd = (s16)resolvedCmd;
            encRec->defenderCmd = 120;
            encRec->encountFlags = 1;
        }
        encRec->attackerIds[1] = -1;
        encRec->attackerIds[2] = -1;
        encRec->defenderIds[1] = -1;
        encRec->defenderIds[2] = -1;
        encRec->attackerFlag = 1;
        encRec->defenderFlag = 1;
        encRec->resultType = (outcome == 0) ? 1 : 2;
    }

    // Shoot-block scripts require op_4119 to return 1 (power down) or 2 (full block).
    AntiShootRecord *antiRec = gUtilGame->getCurrentAntiShootRecord();
    if (antiRec != NULL) {
        MI_CpuFill8(antiRec, 0, sizeof(AntiShootRecord));
        antiRec->shooterIdx = casterIdx;
        antiRec->shooterSkill = (s16)resolvedCmd;
        antiRec->blockerIdx = defIdx;
        antiRec->blockerSkill = (s16)resolvedCmd;
        antiRec->keeperIdx = defIdx;
        if (outcome == 1) {
            antiRec->resultType = 3;
        } else if (outcome == 2) {
            antiRec->resultType = 4;
        } else {
            antiRec->resultType = 0;
        }
    }

    // Populate STacticsState (op_40f0) in case a tactics act (40xxxx) is tested.
    STacticsState *tac = gUtilGame->allocTacticsState();
    if (tac != NULL) {
        tac->teamIdx = (s8)atkTeam;
        tac->tacticsId = 1;
        tac->activeFlag = 1;
    }
}

static void startFieldLoad(void)
{
    sRenderReport[0] = '\0';
    SHissatsuDebugConfig &c = gHissatsuDebugConfig;
    s32 act = resolveActCode();
    if (act <= 0) {
        c.statusCode = -1;
        sprintf(sStatusMsg, "NO ACT FOR CMD %d", (int)c.cmdId);
        sDirty = TRUE;
        return;
    }

    if (!sResourcesInited) {
        gLogicThink.initMatchResources();
        sResourcesInited = TRUE;
    }

    MI_CpuFill8(sFieldFiles, 0, sizeof(sFieldFiles));
    // Invalidate CLogicThink cached loadedFieldId (+0x874) so fieldinf.dat always reloads cleanly.
    *(u16 *)((u8 *)&gLogicThink + 0x874) = 0xFFFF;
    MI_CpuFill8(&gFieldEnvData, 0, 0x180);

    gGameData.fieldId = c.stadiumId;
    gLogicThink.loadFieldResource(c.stadiumId, &sFieldFiles[0]);
    gLogicThink.loadFieldTexture(&sFieldFiles[2]);

    sState = STATE_LOADING_FIELD;
    c.statusCode = 1;
    sprintf(sStatusMsg, "LOADING STADIUM %03d...", (int)c.stadiumId);
    sDirty = TRUE;
}

static void abortActiveCutscene(void)
{
    // Trigger gPlayLoader's native skip/teardown path.
    *(s32 *)((u8 *)&gPlayLoader + 0x6214) = 1;
    *(s32 *)((u8 *)&gPlayLoader + 0x6218) = 1;
}

static void exitToTitle(void)
{
    if (sResourcesInited) {
        gLogicThink.releaseMatchResources();
        sResourcesInited = FALSE;
    }
    sActive = FALSE;
    sState = STATE_MENU;
    sFontUploaded = FALSE;
    sLastLoadedStadium = 0xFFFF;
    SetNextMode(GAME_MODE_TITLE);
}

} // namespace

namespace HissatsuDebug {

BOOL isActive(void)
{
    return sActive;
}

BOOL handleGlobalKeys(u16 pressed, u16 held)
{
    if (!sActive) {
        if (GetCurrentMode() == GAME_MODE_TITLE) {
            if ((held & HISSATSU_DEBUG_COMBO) == HISSATSU_DEBUG_COMBO &&
                (pressed & HISSATSU_DEBUG_COMBO) != 0) {
                sActive = TRUE;
                sState = STATE_MENU;
                sFontUploaded = FALSE;
                sResourcesInited = FALSE;
                sLastLoadedStadium = 0xFFFF;
                sRenderReport[0] = '\0';
                gHissatsuDebugConfig.statusCode = 0;
                sprintf(sStatusMsg, "READY");
                SetNextMode(GAME_MODE_PLAY);
                return TRUE;
            }
        }
        return FALSE;
    }

    if (GetCurrentMode() != GAME_MODE_PLAY) {
        return FALSE;
    }

    if (sState == STATE_PLAYING) {
        if (pressed & (PAD_BUTTON_B | PAD_BUTTON_START)) {
            abortActiveCutscene();
        }
        return TRUE;
    }

    if (sState != STATE_MENU) {
        return TRUE;
    }

    // Simple key repeat for held directional/shoulder keys.
    u16 navMask = PAD_KEY_UP | PAD_KEY_DOWN | PAD_KEY_LEFT | PAD_KEY_RIGHT | PAD_BUTTON_L | PAD_BUTTON_R;
    u16 effective = pressed;
    u16 heldNav = (u16)(held & navMask);
    if (heldNav != 0) {
        if (heldNav == sRepeatKey) {
            sRepeatTimer++;
            if (sRepeatTimer >= 16 && ((sRepeatTimer - 16) % 3) == 0) {
                effective |= heldNav;
            }
        } else {
            sRepeatKey = heldNav;
            sRepeatTimer = 0;
        }
    } else {
        sRepeatKey = 0;
        sRepeatTimer = 0;
    }

    if (pressed & PAD_BUTTON_SELECT) {
        exitToTitle();
        return TRUE;
    }

    if (pressed & (PAD_BUTTON_A | PAD_BUTTON_START)) {
        startFieldLoad();
        return TRUE;
    }

    if (pressed & PAD_BUTTON_X) {
        gHissatsuDebugConfig.rawActCode = 0;
        gHissatsuDebugConfig.variant = (gHissatsuDebugConfig.variant == 0) ? 1 : 0;
        sDirty = TRUE;
        return TRUE;
    }

    if (pressed & PAD_BUTTON_Y) {
        if (gHissatsuDebugConfig.rawActCode > 0) {
            gHissatsuDebugConfig.rawActCode = 0;
        } else {
            s32 act = resolveActCode();
            gHissatsuDebugConfig.rawActCode = (act > 0) ? act : 100000;
        }
        sDirty = TRUE;
        return TRUE;
    }

    if (effective & PAD_KEY_UP) {
        sCursor = (sCursor + ROW_COUNT - 1) % ROW_COUNT;
        sDirty = TRUE;
    } else if (effective & PAD_KEY_DOWN) {
        sCursor = (sCursor + 1) % ROW_COUNT;
        sDirty = TRUE;
    }

    int fastStep = (held & PAD_BUTTON_B) ? 100 : 10;
    if (effective & PAD_KEY_LEFT) {
        adjustRow(-1);
    } else if (effective & PAD_KEY_RIGHT) {
        adjustRow(1);
    } else if (effective & PAD_BUTTON_L) {
        adjustRow(-fastStep);
    } else if (effective & PAD_BUTTON_R) {
        adjustRow(fastStep);
    }

    return TRUE;
}

void onMenuInit(CScreenManager *manager)
{
    (void)manager;
    g3DDevice->setEdgeMarking(1);
    g3DDevice->setClearColor(0, 0x1F, 0);
    if (sState == STATE_PLAYING) {
        sprintf(sStatusMsg, "DONE %06d", (int)gHissatsuDebugConfig.lastActCode);
        sprintf(sRenderReport, "LINE UNDER %lu  LIST OVER %lu",
                gRenderStats.lineUnderflows - sStartLineUnderflows,
                gRenderStats.listOverflows - sStartListOverflows);
    }
    sState = STATE_MENU;
    gHissatsuDebugConfig.statusCode = 0;
    if (sStatusMsg[0] == '\0') {
        sprintf(sStatusMsg, "READY");
    }
    initSubBgUi();
    redrawUi();
}

void onMenuUpdate(CScreenManager *manager)
{
    if (sDirty) {
        redrawUi();
    }

    if (sState == STATE_MENU && gHissatsuDebugConfig.autoPlay != 0) {
        gHissatsuDebugConfig.autoPlay = 0;
        startFieldLoad();
        return;
    }

    if (sState == STATE_LOADING_FIELD) {
        if (!Archive::TryFinalize(sFieldFiles, 3)) {
            return;
        }
        Archive::Close(sFieldFiles, 3);
        for (int i = 0; i < 3; i++) {
            Archive::Deallocate(&sFieldFiles[i]);
        }

        // Capture stadium model name from gFieldEnvData + 0x10.
        const char *mv = (const char *)((const u8 *)&gFieldEnvData + 0x10);
        if (mv[0] != '\0') {
            STD_CopyLString(sStadiumName, mv, sizeof(sStadiumName));
        } else {
            sprintf(sStadiumName, "EMPTY");
        }
        sLastLoadedStadium = gHissatsuDebugConfig.stadiumId;

        s32 actCode = resolveActCode();
        setupMatchStateForAct(actCode);

        sState = STATE_LAUNCH_ACT;
        gHissatsuDebugConfig.lastActCode = actCode;
        gHissatsuDebugConfig.statusCode = 2;
        sprintf(sStatusMsg, "PLAYING %06d", (int)actCode);
        redrawUi();

        manager->setNextScenes(SCENE_PLAY_EVENT_3D, SCENE_PLAY_INIT);
    }
}

void onEvent3DUpdate(CScreenManager *manager)
{
    if (sState == STATE_LAUNCH_ACT) {
        s32 actCode = resolveActCode();
        CSceneScriptManager *sm = (CSceneScriptManager *)((u8 *)&gPlayLoader + 0x90);
        sm->unloadScript(12);
        sm->loadScript(12, SCRIPT_TYPE_ACTION, actCode, 0);

        CSceneScriptFileContext *ctx = sm->getFileContext(12);
        if (ctx == NULL || ctx->data == NULL || sm->findFunction(NULL, 12, 0x1001, NULL) == NULL) {
            sm->unloadScript(12);
            sState = STATE_MENU;
            gHissatsuDebugConfig.statusCode = -1;
            sprintf(sStatusMsg, "ACT %06d NOT FOUND!", (int)actCode);
            sDirty = TRUE;
            manager->setNextScenes(SCENE_PLAY_INIT, SCENE_PLAY_INIT);
            return;
        }

        gPlayLoader.queueScriptFunctions(12, 0x1001);
        gPlayLoader.startQueuedScripts(manager);
        gPlayLoader.setNextScenes(SCENE_PLAY_INIT, SCENE_PLAY_INIT);

        sStartLineUnderflows = gRenderStats.lineUnderflows;
        sStartListOverflows = gRenderStats.listOverflows;
        sState = STATE_PLAYING;
        sDirty = TRUE;
        redrawUi();
    } else if (sState == STATE_PLAYING) {
        if (sDirty) {
            redrawUi();
        }
    }
}

} // namespace HissatsuDebug

#endif // ENABLE_HISSATSU_DEBUG
