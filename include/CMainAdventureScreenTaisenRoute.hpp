#pragma once

// clang-format off
#include "CommonScreen.hpp"
#include "TaisenRoute.hpp"
#include "archive.hpp"
#include "cnvdat.h"
// clang-format on

class CScreenManager;

struct TaisenRoutePageCursor
{
    u8 nextPage;
    u8 firstPage;
};

class CMainAdventureScreenTaisenRoute : public CommonMainScreen
{
public:
    CMainAdventureScreenTaisenRoute(CScreenManager *manager);
    virtual ~CMainAdventureScreenTaisenRoute();
    virtual void updateKeys(u16 pressed, u16 held);
    virtual void updateTP(TPData *tp);
    virtual void init();
    virtual void update(BOOL active);
    virtual void updateLate();
    virtual void close();
    virtual st_save_match_result *currentRoute();

private:
    enum Access { Locked, Available, Cleared, Claimed };
    BOOL isNodeValid(const TaisenRouteNode *node);
    Access traceAccess(int index, int previous);
    BOOL canClaimFirstRecruit();
    BOOL canClaimSecondRecruit();
    void beginRecruitment();
    void claimRecruitment();
    void selectPageEntry();
    int createPlane(TaisenRoutePlaneGroup *group, int *count, unsigned layer, int parts);
    void beginExit();
    void requestMatch();
    void confirmRecruit();
    void countPageNodes();
    void releaseFiles(int index);
    void releaseNoticeTexture();
    BOOL spritesReady();
    void uploadSprites();
    void destroyGroup(TaisenRoutePlaneGroup *group);
    void beginScroll(int x, int y, u16 step);
    void advanceScroll();
    void launchMatch();
    void releaseResources();
    void updateScroll();
    void bindMapPage(int pageIndex, int buffer);
    void dimMap();
    void positionScrollArrows();
    void positionNodeIcons();
    void positionMapPlanes();
    void positionLinks();
    int findDirectionalNeighbor(int direction);
    void updateCursor(int direction);
    void finishScroll();
    BOOL hasMarkedAccess(int index);
    BOOL hasMarkerLink(int index);
    BOOL hasUnlockedLink(int index);
    BOOL hasWonMatch(int index);
    BOOL hasMetOpenCondition(int index);
    BOOL usesSecondRecruit(int index);
    void setCursorMode(int mode);

    void updateDetailsPanel();
    void handleButtonFocus(int id);
    void handleButtonPress(int id);
    void handleMapTouch(int id);
    void buildMap(TaisenRoutePlaneGroup *group);
    void buildConfirmation(TaisenRoutePlaneGroup *group, int sprite, s16 x, s16 y, s16 yesX, s16 yesY, s16 noX, s16 noY);
    void buildRecruitDialog(TaisenRoutePlaneGroup *group, int sprite, s16 x, s16 y, s16 buttonX, s16 buttonY);
    void buildNotice(TaisenRoutePlaneGroup *group, int sprite, s16 x, s16 y);
    int getMenuGroup(int mode);
    void rebuildMenu(int mode);
    void updateMenuColors();
    BOOL updatePageTextures();
    void loadRouteLayout();
    void resolveNodeAccess();
    void loadArchives();
    void loadNodeEmblems();
    BOOL neighborPagesReady(int pageIndex);
    void loadPageSprite(int index);
    void releasePageSprite(int index);
    void restoreNodeSelection(unsigned index);
    void createPageBuffer(int pageIndex);
    void positionMarkers(int pageIndex, int buffer);
    void createNodeButtons(int pageIndex);
    void createScrollButtons();
    BOOL changePage(int next, BOOL checkLink);
    void destroyPageBuffer(int buffer);
    void restoreMapColors();
    void positionCursor();
    void positionChoiceCursor(BOOL first, BOOL second);
    void selectNode(int index);

    struct PageOffset {
        int x, y;
    } pageOffsets[9];
    CScreenManager *manager;
    u8 activeMap;
    int mapPlanes[2];
    u8 mapLoaded[2];
    int phase;
    int cursorMode;
    SFileData files[4];
    int sprites[38];
    int mapTexture;
    int nodeSprites[33];
    int arrowPlanes[4];
    int backButtonPlane;
    int helpButtonPlane;
    int noticeTexture;
    int noticePlane;
    int choicePlanes[2];
    int markerPlane;
    int linkPlane;
    int nodePlane;
    int rankPlane;
    int nodeOverlayPlane;
    int cursorPlane;
    TaisenRoutePlaneGroup groups[3];
    u32 savedPlanes;
    int scrollX, scrollY;
    int startX, startY;
    int targetX, targetY;
    u16 scrollStep;
    u8 previousNode;
    u8 selectedNode;
    int page;
    int targetPage;
    u8 scrolling;
    u8 cursorMoving;
    s16 cursorOffset;
    u8 scrollSoundPlaying;
    u8 cursorVisible;
    TaisenRouteDisplay display;
    TaisenRouteNode nodes[33];
    struct MapLink {
        s16 start;
        s16 end;
        s16 length;
        u16 angle;
        u8 marked;
        u8 unlocked;
    } links[132];
    int linkDisplayState;
    u8 pageNodeCounts[9];
    int pagePlanes[9];
    u8 pageResident[9];
    u8 pageLoading;
    int loadedPage;
    struct ChoicePosition {
        s16 x, y;
    } choices[2];
    int repeatFrames;
    s16 heldDirection;
    u8 repeatPending;
    u8 directionHeld;
    u8 directionChanged;
    u8 repeatReady;
    int lastTouchEvent;
    int pressedNode;
    int focusedNode;
    u8 cursorFrame;
    int lastMarker;
    int exitAction;
    unsigned pageFrames;
    u8 rewardPlaying;
    u8 rewardFinished;
    u8 loadAsync;
    TaisenRoutePageCursor cursors[10];
    char routePath[64];
    const char *archiveName;
};
