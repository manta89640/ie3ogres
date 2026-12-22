// clang-format off
#include "CSubAdventureScreenTaisenRoute.hpp"
#include "CAllocator.hpp"
#include "CFileIO.hpp"
#include "graphics.hpp"
#include "pac.hpp"
#include <stdio.h>
#include <string.h>
#include "CScreenManager.hpp"
#include "GraphicsMode.hpp"
#include "CBgMenuManager.hpp"
// clang-format on

extern const char gRoutePicturePath[];
extern const char gClearConditionPath[];
extern const char gOpenConditionPath[];
extern const char gRouteTitlePath[];

struct RoutePicture
{
    char *name;
    int slot;
};

struct RouteTextSize
{
    s16 width;
    s16 height;
};

struct RouteTextLayout
{
    u8 nameLength;
    u8 lineHeight;
    RouteTextSize sizes[5];
    char hiddenName[14];
};

extern const RouteTextLayout gRouteTextLayout = { 22, 9, { { 24, 3 }, { 28, 9 }, { 30, 3 }, { 28, 3 }, { 28, 3 } }, "\x81\x48\x81\x48\x81\x48\x81\x48\x81\x48" };
static char sPictureNames[][16] = {
    "prup_n01.pac", "prup_t00.pac", "prup_bg01.pac", "prup_bg02.pac", "prup_bg03.pac"
};
static const RoutePicture sPictures[] = {
    { sPictureNames[2], 1 },
    { sPictureNames[3], 2 },
    { sPictureNames[4], 3 },
    { sPictureNames[0], 4 },
    { sPictureNames[1], 5 },
    { NULL, 0 }
};

CSubAdventureScreenTaisenRoute::CSubAdventureScreenTaisenRoute(CScreenManager *manager)
{
    this->manager = manager;
    clearConditions = NULL;
    routeTitles = NULL;
    openConditions = NULL;
}

int CSubAdventureScreenTaisenRoute::transfer(void *arg)
{
    if (phase != Ready)
        return TRUE;

    TaisenRouteDisplay *request = static_cast<TaisenRouteDisplay *>(arg);
    if (!request->forceRefresh && display.matchNo == request->matchNo)
        return FALSE;

    display = *request;
    releaseText();
    phase = Refresh;
    return TRUE;
}

#ifdef NONMATCHING
void CSubAdventureScreenTaisenRoute::unpackPictures()
{
    char *archive = static_cast<char *>(pictures[0].data);
    if (archive) {
        for (const RoutePicture *entry = sPictures; entry->name; ++entry)
            Archive::ReadFromSFP(entry->name, &pictures[entry->slot], archive);
    }
}

#else
using Archive::ReadFromSFP;

// clang-format off
asm void CSubAdventureScreenTaisenRoute::unpackPictures()
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    ldr r6, [r0, #0x7c]
    cmp r6, #0
    ldrne r1, =gRouteTextLayout
    ldrne r7, =sPictures
    ldrne r1, [r1, #0x24]
    cmpne r1, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    add r5, r0, #0x7c
    mov r4, #0xc
readPicture:
    ldr r2, [r7, #4]
    mov r0, r1
    mla r1, r2, r4, r5
    mov r2, r6
    bl ReadFromSFP
    ldr r1, [r7, #8]!
    cmp r1, #0
    bne readPicture
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
// clang-format on
#endif

static inline void readTable(const char *path, void **table)
{
    if (gAllocator.fileIO)
        gAllocator.fileIO->readDirect(path, table, &gAllocator, 0, 0, FALSE, 1);
}

void CSubAdventureScreenTaisenRoute::loadResources()
{
    MI_CpuFill8(pictures, 0, sizeof(pictures));
    Archive::ReadNewUncompress(gRoutePicturePath, pictures);
    for (int i = 0; i < 6; ++i)
        mapReady[i] = 0;

    const char *path = gClearConditionPath;
    readTable(path, reinterpret_cast<void **>(&clearConditions));
    path = gOpenConditionPath;
    readTable(path, reinterpret_cast<void **>(&openConditions));
    path = gRouteTitlePath;
    readTable(path, reinterpret_cast<void **>(&routeTitles));
}

void CSubAdventureScreenTaisenRoute::releasePictures()
{
    Archive::Close(pictures, 6);
    for (int i = 0; i < 6; ++i)
        Archive::Deallocate(&pictures[i]);
}

void CSubAdventureScreenTaisenRoute::releaseText()
{
    for (int i = 0; i < 5; ++i) {
        if (layers[i].map) {
            gAllocator.deallocate(layers[i].map);
            layers[i].map = NULL;
        }
        if (layers[i].tiles) {
            gAllocator.deallocate(layers[i].tiles);
            layers[i].tiles = NULL;
        }
    }
}

void CSubAdventureScreenTaisenRoute::prepareLayer(RouteTextLayer *layer, int width, int height)
{
    int count = width * height;
    layer->width = width;
    layer->height = height;
    if (!layer->map)
        layer->map = static_cast<u16 *>(gAllocator.allocate(count * 2));
    if (!layer->tiles)
        layer->tiles = gAllocator.allocate(count * 32);

    if (layer->map && layer->tiles) {
        u16 *tile = layer->map;
        for (u16 i = 0; i < count; ++i)
            *tile++ = i;
        MI_CpuFill8(layer->tiles, 0, count * 32);
        DC_FlushRange(layer->tiles, count * 32);
    }
}

void CSubAdventureScreenTaisenRoute::drawText(BOOL ruby, char *text, int index, CFontManager::Alignment align,
                                             int width, int height, int x, int y)
{
    RouteTextLayer *layer = &layers[index];
    prepareLayer(layer, width, height);
    if (!layer->tiles)
        return;

    if (ruby)
        Graphics::DrawTextTileWithRuby(text, layer->tiles, layer->width * 8, layer->height * 8, 3, 3, 1, 0, x, y, align);
    else
        gFont12Manager->drawTextTile4bpp(x, y, text, 3, align, layer->tiles, layer->width * 8, layer->height * 8, NULL, 0);
}

void CSubAdventureScreenTaisenRoute::drawNumber(s16 x, s16 y, int value, int limit, int digits, int bg, int picture, int palette)
{
    void *data = pictures[picture].data;
    if (!data)
        return;
    if (value > limit)
        value = limit;
    int count = 0;
    u16 *map = static_cast<u16 *>(PAC_PSC_GetScreenPtr(data));
    do {
        u16 *glyph = map + (value % 10) * 6;
        value /= 10;
        gBgMenuManager.addStatic(ENGINE_SUB, bg, 0, 1, 1, x, y, 2, 3, palette, glyph);
        x -= 2;
        ++count;
    } while (value > 0);
    if (count > digits)
        return;
    u16 *blank = map + 60;
    do {
        gBgMenuManager.addStatic(ENGINE_SUB, bg, 0, 1, 1, x, y, 2, 3, palette, blank);
        x -= 2;
    } while (++count <= digits);
}

void CSubAdventureScreenTaisenRoute::composeScreen()
{
    gBgMenuManager.deleteGroup(ENGINE_SUB, 1, 0);
    void *background = isRoutePanel() ? pictures[2].data : isTeamPanel() ? pictures[3].data : pictures[1].data;
    if (background)
        gBgMenuManager.addStatic(ENGINE_SUB, 2, 0, 1, 1, 0, 0, 32, 24, 1, PAC_PSC_GetScreenPtr(background));
    if (pictures[5].data)
        gBgMenuManager.addStatic(ENGINE_SUB, 2, 0, 1, 1, 0, 0, 32, 3, 2, PAC_PSC_GetScreenPtr(pictures[5].data));
    if ((isMatchPanel() || isLockedPanel()) && layers[0].map)
        gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 1, 1, (32 - layers[0].width) / 2, 5,
                                 layers[0].width, layers[0].height, 0, layers[0].map);
    if ((isMatchPanel() || isLockedPanel()) && layers[1].map)
        gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 1, 1, 2, 16, layers[1].width, layers[1].height, 0, layers[1].map);
    if (isMatchPanel() || isLockedPanel()) {
        st_save_match_result *progress = currentRoute();
        drawNumber(22, 9, (u16)((progress->result_ary[display.matchNo].battleData & 0xffe0) >> 5), 999, 3, 1, 4, 4);
    }
    if (layers[4].map)
        gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 1, 1, 1, 0, layers[4].width, layers[4].height, 0, layers[4].map);
    if (isTeamPanel()) {
        int index = 2;
        if (display.showSecondTeam)
            index = 3;
        RouteTextLayer *layer = &layers[index];
        if (layer->map)
            gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 1, 1, 2, 20, layer->width, layer->height, 0, layer->map);
    }
}

extern "C" {
extern u8 gTaisenRouteIndex;
extern st_save_match_result gTaisenRouteProgress[];
}

st_save_match_result *CSubAdventureScreenTaisenRoute::currentRoute()
{
    return &gTaisenRouteProgress[gTaisenRouteIndex];
}

void CSubAdventureScreenTaisenRoute::signalCondition()
{
    manager->signalMain(display.conditionId);
}

int CSubAdventureScreenTaisenRoute::setupTextMap(int index, int tile)
{
    RouteTextLayer *layer = &layers[index];
    if (layer->map)
        tile = Graphics::SetupScreen(layer->map, layer->width * layer->height * 2, tile + 1, 0);
    return tile;
}

int CSubAdventureScreenTaisenRoute::setupPictureMap(int index, int tile, int palette)
{
    if (mapReady[index])
        return tile;
    mapReady[index] = TRUE;
    return Graphics::SetupScreen(pictures[index].data, tile + 1, palette);
}

u32 CSubAdventureScreenTaisenRoute::uploadPanelText(int index, u32 offset)
{
    RouteTextLayer *layer = &layers[index];
    if (layer->tiles) {
        GXS_LoadBG1Char(layer->tiles, offset, layer->width * layer->height * 32);
        offset += layer->width * layer->height * 32;
    }
    return offset;
}

void CSubAdventureScreenTaisenRoute::uploadBackground(int index, int palette, int *tile, u32 *offset)
{
    void *data = pictures[index].data;
    if (!data)
        return;
    *tile = setupPictureMap(index, *tile, palette);
    *offset = Graphics::LoadBGXCharSub(0, pictures[index].data, *offset);
    Graphics::LoadTempPaletteFromPac(data, ENGINE_SUB, palette);
}

void CSubAdventureScreenTaisenRoute::uploadPanel(int index, int palette, int *tile, u32 *offset)
{
    void *data = pictures[index].data;
    if (!data)
        return;
    *tile = setupPictureMap(index, *tile, palette);
    *offset = Graphics::LoadBGXCharSub(1, pictures[index].data, *offset);
    Graphics::LoadTempPaletteFromPac(data, ENGINE_SUB, palette);
}

u32 CSubAdventureScreenTaisenRoute::uploadTitleText(int index, u32 offset)
{
    RouteTextLayer *layer = &layers[index];
    if (layer->tiles) {
        GXS_LoadBG2Char(layer->tiles, offset, layer->width * layer->height * 32);
        offset += layer->width * layer->height * 32;
    }
    return offset;
}

void CSubAdventureScreenTaisenRoute::uploadGraphics()
{
    int backgroundTile = 0;
    int panelTile;
    u32 backgroundOffset = 32;
    panelTile = 0;
    u32 panelOffset = 32;
    if (isRoutePanel())
        uploadBackground(2, 1, &backgroundTile, &backgroundOffset);
    else if (isTeamPanel())
        uploadBackground(3, 1, &backgroundTile, &backgroundOffset);
    else
        uploadBackground(1, 1, &backgroundTile, &backgroundOffset);
    backgroundTile = 164;
    backgroundOffset = 0x14a0;
    uploadBackground(5, 2, &backgroundTile, &backgroundOffset);

    if (isMatchPanel() || isLockedPanel()) {
        panelTile = setupTextMap(0, panelTile);
        panelOffset = uploadPanelText(0, panelOffset);
    }
    if (isMatchPanel() || isLockedPanel()) {
        panelTile = setupTextMap(1, panelTile);
        panelOffset = uploadPanelText(1, panelOffset);
    }
    if (isMatchPanel() || isLockedPanel())
        uploadPanel(4, 4, &panelTile, &panelOffset);

    int titleTile = setupTextMap(4, 0);
    u32 titleOffset = uploadTitleText(4, 32);
    if (isTeamPanel()) {
        titleTile = setupTextMap(2, titleTile);
        titleOffset = uploadTitleText(2, titleOffset);
    }
    if (isTeamPanel()) {
        setupTextMap(3, titleTile);
        uploadTitleText(3, titleOffset);
    }
    Graphics::LoadBGPaletteSub();
}

void CSubAdventureScreenTaisenRoute::init()
{
    manager->endGraphics(1);
    SetupSubGraphicsMode(6);
    MI_CpuFill8(layers, 0, sizeof(layers));
    MI_CpuFill8(pictures, 0, sizeof(pictures));
    display.forceRefresh = 0;
    display.panel = 0;
    display.matchNo = 0;
    display.teamName[0] = 0;
    display.secondTeamName[0] = 0;
    display.conditionId = 0;
    display.showSecondTeam = 0;
    display.showOpenCondition = 0;
    gBgMenuManager.init(ENGINE_SUB);
    loadResources();
    unpackPictures();
    phase = Refresh;
}

struct RouteTitle
{
    u8 id;
    char text[32];
};

struct RouteCondition
{
    u8 id;
    char text[80];
};

#ifdef NONMATCHING
void CSubAdventureScreenTaisenRoute::update(BOOL active)
{
    switch (phase) {
    case Refresh: {
        if (!Archive::TryFinalize(pictures, 6))
            break;
        MI_CpuClearFast(gSubScreen0, sizeof(gSubScreen0));
        MI_CpuClearFast(gSubScreen1, sizeof(gSubScreen1));
        MI_CpuClearFast(gSubScreen2, sizeof(gSubScreen2));
        DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
        DC_FlushRange(gSubScreen1, sizeof(gSubScreen1));
        DC_FlushRange(gSubScreen2, sizeof(gSubScreen2));
        releaseText();
        char title[32];
        char name[22];
        sprintf(title, "%s", "\x81\x48\x81\x48\x81\x48\x81\x48\x81\x48");
        u8 route = gTaisenRouteIndex;
        for (int i = 0; routeTitles[i].id != 0xff; ++i) {
            if (route == routeTitles[i].id) {
                MI_CpuFill8(title, 0, sizeof(title));
                sprintf(title, "%s", routeTitles[i].text);
                break;
            }
        }
        drawText(FALSE, title, 4, CFontManager::ALIGNEMENT_CENTER, gRouteTextLayout.sizes[2].width, gRouteTextLayout.sizes[2].height, 0, 5);
        if (isMatchPanel() || isLockedPanel()) {
            drawText(FALSE, display.teamName, 0, CFontManager::ALIGNEMENT_CENTER, gRouteTextLayout.sizes[0].width, gRouteTextLayout.sizes[0].height, 0, 4);
            char *condition = NULL;
            if (!display.showOpenCondition) {
                for (int i = 0; clearConditions[i].id != 0xff && !condition; ++i) {
                    if (display.conditionId == clearConditions[i].id)
                        condition = clearConditions[i].text;
                    else if (display.conditionId == -1)
                        condition = "\x81\x48\x81\x48\x81\x48\x81\x48\x81\x48";
                }
            } else {
                for (int i = 0; openConditions[i].id != 0xff && !condition; ++i) {
                    if (display.conditionId == openConditions[i].id)
                        condition = openConditions[i].text;
                    else if (display.conditionId == -1)
                        condition = "\x81\x48\x81\x48\x81\x48\x81\x48\x81\x48";
                }
            }
            drawText(TRUE, condition, 1, CFontManager::ALIGNEMENT_LEFT, gRouteTextLayout.sizes[1].width, gRouteTextLayout.sizes[1].height, 0, 0);
        } else if (isTeamPanel()) {
            st_save_match_result *progress = currentRoute();
            strcpy(name, gRouteTextLayout.hiddenName);
            if ((u16)((progress->result_ary[display.matchNo].battleData & 0x1000) >> 12))
                strcpy(name, display.teamName);
            drawText(FALSE, name, 2, CFontManager::ALIGNEMENT_CENTER, gRouteTextLayout.sizes[4].width, gRouteTextLayout.sizes[4].height, 0, 2);
            strcpy(name, gRouteTextLayout.hiddenName);
            if ((u16)((progress->result_ary[display.matchNo].battleData & 0x800) >> 11))
                strcpy(name, display.secondTeamName);
            drawText(FALSE, name, 3, CFontManager::ALIGNEMENT_CENTER, gRouteTextLayout.sizes[3].width, gRouteTextLayout.sizes[3].height, 0, 2);
        }
        phase = Drawing;
    }
    case Drawing:
        OS_WaitVBlankIntr();
        uploadGraphics();
        composeScreen();
        Graphics::FadeInSub(6);
        phase = Ready;
        gBgMenuManager.draw(ENGINE_SUB);
    case Ready:
        signalCondition();
        break;
    }
    if (isRoutePanel())
        GXS_SetVisiblePlane(GX_PLANEMASK_BG0 | GX_PLANEMASK_BG2);
    else if (isTeamPanel())
        GXS_SetVisiblePlane(GX_PLANEMASK_BG0 | GX_PLANEMASK_BG2);
    else
        GXS_SetVisiblePlane(GX_PLANEMASK_BG0 | GX_PLANEMASK_BG1 | GX_PLANEMASK_BG2);
}
#endif
