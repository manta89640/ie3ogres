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
    virtual ~CMainAdventureScreenTaisenRoute() {}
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
    void updateCursor(int direction);
    void finishScroll();
    BOOL hasMarkedAccess(int index);
    BOOL hasMarkerLink(int index);
    BOOL hasUnlockedLink(int index);
    BOOL hasWonMatch(int index);
    BOOL hasMetOpenCondition(int index);
    BOOL usesSecondRecruit(int index);
    void setCursorMode(int mode);

    u8 mapTransform[0x48];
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
    u8 nodeGraphics[0x18];
    int noticeTexture;
    u8 menuGraphics[0x24];
    TaisenRoutePlaneGroup groups[3];
    int savedPlanes;
    int scrollX, scrollY;
    int startX, startY;
    int targetX, targetY;
    u16 scrollStep;
    u8 previousNode;
    u8 selectedNode;
    int page;
    int previousPage;
    u8 scrolling;
    u8 cursorState[3];
    u8 scrollSoundPlaying;
    u8 cursorVisible;
    u8 recruitClaimed;
    u8 panelState[0x33];
    TaisenRouteNode nodes[33];
    u8 routeGraphics[0x52c];
    u8 pageNodeCounts[9];
    u8 pageState[0x5f];
    int exitAction;
    u8 transitionState[7];
    TaisenRoutePageCursor cursors[10];
    char routePath[64];
    const char *archiveName;
};
