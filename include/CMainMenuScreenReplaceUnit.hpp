#pragma once

#include "CommonScreen.hpp"

class CScreenManager;

class CMainMenuScreenReplaceUnit : public CommonMainScreen
{
public:
    virtual void init();
    virtual void close();
    virtual void update(BOOL active);
    virtual void updateLate();

    struct RosterEntry {
        u8 displayData[36];
        u16 unit;
        u8 unitInfo[14];
        int status;
        int attributes;
    };

    void updateChoiceAnimation(int menu);
    int selectedUnit();
    int selectedStatus();
    RosterEntry *selectedEntry();
    void setPrompt(int prompt);
    void beginExit(int mainScene, int subScene);
    void recruitUnit(u16 incoming, u16 outgoing);

private:
    CScreenManager *manager;
    int loadState;
    int phase;
    int prompt;
    u8 sceneState[100];
    int nextMainScene;
    int nextSubScene;
    RosterEntry roster[208];
    int rosterCount;
    int incomingUnit;
    u8 recruitInfo[16];
    RosterEntry savedEntry;
    u8 selectionState[12];
    u16 outgoingUnit;
    u8 pageState[18];
    int page;
    u8 windowState[144];
    int rosterPlane;
    u8 messagePlanes[28];
    int promptPlanes[4];
    u8 cursorState[16];
    struct Choice {
        int selection;
        int count;
        int visible;
        int x, y;
        u8 layout[16];
    } choices[5];
    struct Animation {
        int active;
        int frame;
    } animations[5];
    int useSavedEntry;
    int hasOutgoingUnit;
};
