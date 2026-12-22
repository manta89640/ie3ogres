#pragma once

// clang-format off
#include "CommonScreen.hpp"
#include "archive.hpp"
#include "cnvdat.h"
// clang-format on

class CScreenManager;

struct TaisenRouteNode
{
    enum { Start, Match, Recruit, SpecialMatch };
    u8 kind;
    u8 page;
    u8 resultIndex;
    u8 marker;
    s16 x;
    s16 y;
    s16 condition;
    s16 opponentOrUnit;
    char name[22];
    s16 rule;
    s16 secondUnit;
    char secondName[22];
    s16 matchNo;
    s16 links[4];
    u8 icon;
    u8 clearedIcon;
    u8 rank;
    u8 level;
};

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
    BOOL usesSecondRecruit(int index);
    void setCursorMode(int mode);

    u8 mapTransform[0x48];
    CScreenManager *manager;
    u8 inputState[0x10];
    int phase;
    int cursorMode;
    SFileData files[4];
    int planeHandles[38];
    u8 mapGraphics[0x2c0];
    int savedPlanes;
    u8 scrollState[0x1b];
    u8 selectedNode;
    int page;
    u8 cursorState[10];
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
