#pragma once

#include <nitro.h>

class CWirelessOpponentMenu
{
public:
    void buildRouteOpponents();
    int getOpponentTeam(int cell);
    int getOpponentLevel(int cell);
    int resolveLevel(int type, int level);

    u8 menuState[18];
    u16 selectedTeam;
    u16 selectedLevel;
    u8 navigationState[6];
    int selectedCell;
    u8 pageControls[36];
    int firstRow;
    u8 scrollState[20];
    int rowCount;
    u8 teamControls[28];
    int opponentCount;
    u16 teams[256];
    u16 matches[256];
    u8 columns[2][128];
    u8 displayResources[0x4c50];
    void *teamArchive;
    u8 teamDisplay[0x468];
    u8 selectRight;
};
