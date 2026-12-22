// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CSprButtonCtrl.hpp"
#include "CSprAnimCtrl.hpp"
#include "CLogicThink.hpp"
#include "Canvas.hpp"
#include "audioplayer.hpp"
#include "CScreenManager.hpp"
#include "graphics.hpp"
// clang-format on

extern u8 gRouteReturnNode;
extern u8 gTaisenRouteIndex;
extern const char gTaisenRouteGameFolder[];
extern const char gTaisenRouteBackgroundNameFormat[];

#ifdef NONMATCHING
#pragma opt_unroll_loops off
CMainAdventureScreenTaisenRoute::CMainAdventureScreenTaisenRoute(CScreenManager *screenManager)
{
    BuildPracticePath(routePath, gTaisenRouteGameFolder, gTaisenRouteIndex, TRUE);
    archiveName = gTaisenRouteBackgroundNameFormat;
    manager = screenManager;
    activeMap = 0;
    for (int i = 0; i < 2; ++i) {
        mapPlanes[i] = 0;
        mapLoaded[i] = TRUE;
    }
    heldDirection = 0;
    previousNode = 0;
    page = 0;
    previousPage = 0;
    directionChanged = FALSE;
    repeatPending = FALSE;
    directionHeld = FALSE;
    repeatReady = FALSE;
    repeatFrames = 0;
    cursorOffset = 0;
    scrolling = FALSE;
    scrollX = 0;
    scrollY = 0;
    pageOffsets[0].x = 0;
    pageOffsets[0].y = 0;
    pageOffsets[1].x = 256;
    pageOffsets[1].y = 0;
    for (unsigned i = 0; i < 38; ++i)
        sprites[i] = 0;
    for (unsigned i = 0; i < 9; ++i)
        pageResident[i] = FALSE;
    pageLoading = FALSE;
    loadedPage = -1;
    focusedButton = -1;
    cursorFrame = 0;
    lastMarker = -1;
    scrollSoundPlaying = FALSE;
}
#pragma opt_unroll_loops reset
#pragma opt_propagation off

void CMainAdventureScreenTaisenRoute::init()
{
    savedPlanes = GX_GetVisiblePlane();
    gSprButtonCtrl->reset();
    gSprAnimCtrl->reset();
    blackOut();
    loadAsync = FALSE;
    rewardPlaying = FALSE;
    rewardFinished = FALSE;
    phase = 0;
    noticeTexture = 0;
    MI_CpuFill8(files, 0, sizeof(files));
    MI_CpuFill8(sprites, 0, sizeof(sprites));
    MI_CpuFill8(groups, 0, sizeof(groups));
    MI_CpuFill8(nodeSprites, 0, sizeof(nodeSprites));
    MI_CpuFill8(links, 0, sizeof(links));
    MI_CpuFill8(cursors, 0, sizeof(cursors));
    pageFrames = 0;
    g3DPlaneCtrl->acquire();
    st_save_match_result *progress = currentRoute();
    progress->gameOK[0] |= 1;
    progress->gameOK[1] |= 1;
    u16 &start = progress->result_ary[0].battleData;
    start &= 0x1f;
    start &= ~0x1c;
    exitAction = 0;
    gRouteMatchState.practice.clearCondition = 0;
    gRouteMatchState.practice.matchNo = 0;
    gLogicThink.setRouteMatch(0);
}

#pragma opt_propagation reset
#endif

#pragma opt_propagation off
void CMainAdventureScreenTaisenRoute::update(BOOL active)
{
    switch (phase) {
    case 0:
        if (!Archive::TryFinalize(files, 4))
            break;
        loadArchives();
        phase = 1;
    case 1:
        if (!Archive::TryFinalize(files, 4) || !gAudioPlayer.areSeBanksReady())
            break;
        loadRouteLayout();
        loadNodeEmblems();
        phase = 2;
    case 2:
        if (!spritesReady())
            break;
        uploadSprites();
        phase = 3;
    case 3:
        setCursorMode(0);
        break;
    case 4:
        if (gSprAnimCtrl->isBusy())
            break;
        rebuildMenu(cursorMode);
        updateMenuColors();
        fadeIn();
        phase = 5;
    case 5:
        bindMapPage(page, activeMap);
        if (scrolling)
            updateScroll();
        if (cursorMode == 0) {
            if (updatePageTextures() && !loadAsync)
                loadAsync = TRUE;
        } else if (cursorMode == 3) {
            if (rewardFinished) {
                gAudioPlayer.resumeSavedTracks(500);
                rewardFinished = FALSE;
                rewardPlaying = FALSE;
            } else if (rewardPlaying) {
                if (gAudioPlayer.getStreamStatus(0))
                    return;
                gAudioPlayer.requestStreamStop(0);
                if (!gAudioPlayer.isCurrentTrackPlaying(0))
                    rewardFinished = TRUE;
            }
        }
        break;
    case 8:
        launchMatch();
        phase = 6;
        break;
    case 6:
        if (gSprAnimCtrl->isBusy() || !isFading())
            break;
        fadeBlack();
        phase = 7;
    case 7:
        if (isFading())
            break;
        switch (exitAction) {
        case 1: {
            CScreenManager *screens = manager;
            screens->popScene(ENGINE_MAIN);
            screens->popScene(ENGINE_SUB);
            gRouteReturnNode = 0;
            break;
        }
        case 2:
            manager->setNextScene(ENGINE_MAIN, SCENE_ADVENTURE_PRACTICE_RULE);
            gRouteReturnNode = selectedNode;
            break;
        case 3: {
            CScreenManager *screens = manager;
            screens->pushScene(ENGINE_MAIN, SCENE_MENU_REPLACE_UNIT);
            screens->pushScene(ENGINE_SUB, SCENE_MENU_REPLACE_UNIT);
            break;
        }
        }
        break;
    }
    updateDetailsPanel();
    ++pageFrames;
    gSprAnimCtrl->update(gDeltaTime * 2);
}

void CMainAdventureScreenTaisenRoute::updateLate()
{
}

void CMainAdventureScreenTaisenRoute::close()
{
    gRouteReturnNode = FALSE;
    gAudioPlayer.unloadSeBank(1);
    GX_SetVisiblePlane(savedPlanes);
    gSprButtonCtrl->clear();
    gSprAnimCtrl->clear();
    releaseResources();
    g3DPlaneCtrl->release();
}
#pragma opt_propagation reset
