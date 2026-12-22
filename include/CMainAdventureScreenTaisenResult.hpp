#pragma once

// clang-format off
#include "CommonScreen.hpp"
#include "TaisenRoute.hpp"
#include "archive.hpp"
// clang-format on

class CScreenManager;

class CMainAdventureScreenTaisenResult : public CommonMainScreen
{
public:
    CMainAdventureScreenTaisenResult(CScreenManager *manager);
    virtual ~CMainAdventureScreenTaisenResult();
    virtual void updateKeys(u16 pressed, u16 held);
    virtual void updateTP(TPData *tp);
    virtual void init();
    virtual void update(BOOL active);
    virtual void updateLate();
    virtual void close();

private:
    void loadFiles();
    void loadSprites();
    void releaseFiles(int index);
    void releaseResources();
    BOOL spritesReady();
    void uploadSprites();
    void resetPage(int page);
    void buildResults(TaisenRoutePlaneGroup *group);
    int createPlane(TaisenRoutePlaneGroup *group, int *count, unsigned layer, int parts);
    int getPageGroup(int page);
    void refreshPage();
    void configureButton(int plane, int part, u16 id, u16 groupId, int x, int y, int width, int height, int normal, int pressed, int sprite, u16 depth);
    void createBackButton(TaisenRoutePlaneGroup *group, int *count);
    void drawRouteLabel(int plane, int part, int route);
    void drawLockedRoute(int plane, int part, int route);
    void drawRouteTotals(int plane, int part, int route, int wins);
    void drawCompletionBadge(int plane, int part, int route, int wins);
    void drawNumber(int plane, int part, s16 x, s16 y, int value);
    void beginExit();
    void selectPage(int page);
    void pressButton(int id);
    void releaseButton(int id);
    void destroyGroup(TaisenRoutePlaneGroup *group);

    CScreenManager *manager;
    TaisenRouteNode routes[9][33];
    int phase;
    int page;
    SFileData files[1];
    int sprites[10];
    int selectedRoute;
    int backgroundPlane;
    int labelPlane;
    int totalsPlane;
    int badgePlane;
    int backButtonPlane;
    TaisenRoutePlaneGroup groups[1];
    u32 savedPlanes;
};
