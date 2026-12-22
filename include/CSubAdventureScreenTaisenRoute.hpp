#pragma once

// clang-format off
#include "CommonScreen.hpp"
#include "archive.hpp"
#include "cnvdat.h"
#include "CFontManager.hpp"
// clang-format on

class CScreenManager;
struct RouteTitle;
struct RouteCondition;

struct TaisenRouteDisplay
{
    u8 forceRefresh;
    u8 panel;
    s16 matchNo;
    char teamName[22];
    char secondTeamName[22];
    s16 conditionId;
    u8 showSecondTeam;
    u8 showOpenCondition;
};

struct RouteTextLayer
{
    u16 *map;
    void *tiles;
    u16 width;
    u16 height;
};

class CSubAdventureScreenTaisenRoute : public CommonSubScreen
{
public:
    CSubAdventureScreenTaisenRoute(CScreenManager *manager);
    virtual ~CSubAdventureScreenTaisenRoute() {}
    virtual void updateLate();
    virtual void init();
    virtual void update(BOOL active);
    virtual void close();
    virtual int transfer(void *arg);
    virtual st_save_match_result *currentRoute();

private:
    void unpackPictures();
    void loadResources();
    void releasePictures();
    void releaseText();
    void prepareLayer(RouteTextLayer *layer, int width, int height);
    void drawText(BOOL ruby, char *text, int index, CFontManager::Alignment align,
                  int width, int height, int x, int y);

    void drawNumber(s16 x, s16 y, int value, int limit, int digits, int bg, int picture, int palette);
    void composeScreen();
    void signalCondition();
    int setupTextMap(int index, int tile);
    int setupPictureMap(int index, int tile, int palette);
    u32 uploadPanelText(int index, u32 offset);
    void uploadBackground(int index, int palette, int *tile, u32 *offset);
    void uploadPanel(int index, int palette, int *tile, u32 *offset);
    u32 uploadTitleText(int index, u32 offset);
    void uploadGraphics();
    BOOL isMatchPanel();
    BOOL isRoutePanel();
    BOOL isTeamPanel();
    BOOL isLockedPanel();

    CScreenManager *manager;
    enum Phase { Loading, Refresh, Drawing, Ready } phase;
    TaisenRouteDisplay display;
    RouteTextLayer layers[5];
    SFileData pictures[6];
    u8 mapReady[6];
    RouteCondition *clearConditions;
    RouteCondition *openConditions;
    RouteTitle *routeTitles;
};
