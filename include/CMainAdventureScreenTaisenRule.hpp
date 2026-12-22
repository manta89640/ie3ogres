#pragma once

// clang-format off
#include "CommonScreen.hpp"
#include "TaisenRoute.hpp"
#include "archive.hpp"
#include "cnvdat.h"
// clang-format on

class CScreenManager;

struct RouteMatchState
{
    u8 saveData[0x7c];
    st_save_practice practice;
};

extern RouteMatchState gRouteMatchState;

struct RouteTeamState
{
    u8 teamSettings[0x22];
    u8 slot;
};

extern RouteTeamState gRouteTeamState;

class CMainAdventureScreenTaisenRule : public CommonMainScreen
{
public:
    CMainAdventureScreenTaisenRule(CScreenManager *manager);
    virtual ~CMainAdventureScreenTaisenRule();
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
    void releaseNoticeTexture();
    void releaseResources();
    BOOL spritesReady();
    void uploadSprites();
    void resetMenu(int mode);
    int getMenuGroup(int mode);
    void refreshMenu();
    void buildTeamMenu(TaisenRoutePlaneGroup *group);
    void configureButton(int plane, int part, u16 groupId, u16 id, int x, int y, int width, int height, int normal, int pressed, int sprite, u16 depth);
    void createMenuButtons(TaisenRoutePlaneGroup *group, int *count);
    void buildSavedTeamMenu(TaisenRoutePlaneGroup *group, int sprite, s16 x, s16 y, int overlay, s16 overlayX, s16 overlayY);
    void buildConfirmation(TaisenRoutePlaneGroup *group, int sprite, s16 x, s16 y, s16 yesX, s16 yesY, s16 noX, s16 noY);
    void buildRuleNotice(TaisenRoutePlaneGroup *group, int sprite, s16 x, s16 y, s16 buttonX, s16 buttonY);
    void showCursors(BOOL left, BOOL right);
    int createPlane(TaisenRoutePlaneGroup *group, int *count, unsigned layer, int parts);
    void cancelSelection();
    void openTeamMenu();
    void startMatchTransition();
    void selectMenu(int mode);
    void prepareMatch();
    void refreshTeamButtons();
    void refreshSavedTeamButtons();
    void pressButton(int id);
    void releaseButton(int id);
    void destroyGroup(TaisenRoutePlaneGroup *group);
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
    int teamPanels[2];
    int teamButtons[5];
    int savedTeamButtons[4];
    int confirmPlane;
    int cancelPlane;
    int leftCursor;
    int rightCursor;
    int noticeTexture;
    int noticeButtonPlane;
    TaisenRoutePlaneGroup groups[2];
    u32 savedPlanes;
    s16 leftX, leftY;
    s16 rightX, rightY;
    int menuTimer;
    int exitAction;
    int teamChoice;
    int lastTeam;
    int savedTeam;
    int lastSavedTeam;
    int condition;
    u8 selectionError;
    u8 selectionFlags;
    TaisenRouteNode nodes[33];
    char routePath[64];
    TaisenRouteDisplay display;
};
