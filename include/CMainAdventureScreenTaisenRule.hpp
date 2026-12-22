#pragma once

// clang-format off
#include "CommonScreen.hpp"
#include "TaisenRoute.hpp"
#include "archive.hpp"
// clang-format on

class CScreenManager;

struct RouteRulePlaneGroup
{
    u8 layout[32];
    int planes[32];
    u8 animation[8];
};

class CMainAdventureScreenTaisenRule : public CommonMainScreen
{
public:
    CMainAdventureScreenTaisenRule(CScreenManager *manager);
    virtual ~CMainAdventureScreenTaisenRule() {}
    virtual void updateKeys(u16 pressed, u16 held);
    virtual void updateTP(TPData *tp);
    virtual void init();
    virtual void update(BOOL active);
    virtual void updateLate();
    virtual void close();
    virtual int signal(int condition);

private:
    enum Check { Accepted, ConditionFailed, EmptyTeam, MissingEmblem, MissingStarter };

    void loadFiles();
    void loadSprites();
    void releaseFiles(int index);
    void releaseTeamSprite();
    void releaseResources();
    BOOL spritesReady();
    void uploadSprites();
    void destroyGroup(RouteRulePlaneGroup *group);
    Check checkLineup();
    void copyRoute();
    void sendSelection();
    void clearRouteMatch();
    void selectSavedTeam(int slot);

    CScreenManager *manager;
    int phase;
    int menuMode;
    SFileData files[2];
    int sprites[12];
    u8 teamGraphics[0x3c];
    int teamSprite;
    int teamPlane;
    RouteRulePlaneGroup groups[2];
    u8 menuState[0x10];
    int exitAction;
    int teamChoice;
    int lastTeam;
    int savedTeam;
    int lastSavedTeam;
    int condition;
    u8 selectionState[2];
    TaisenRouteNode nodes[33];
    char routePath[64];
    TaisenRouteDisplay display;
};
