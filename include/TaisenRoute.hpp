#pragma once

#include "cnvdat.h"

struct RouteBattleStats
{
    u8 settings[0xf4];
    u16 battleCount;
};

extern RouteBattleStats gRouteBattleStats;

struct RouteMatchState
{
    u8 saveData[0x7c];
    st_save_practice practice;
};

extern RouteMatchState gRouteMatchState;

struct RouteTeamState
{
    u8 teamSettings[16];
    u16 lastOpponent;
    u8 matchSettings[16];
    u8 slot;
    u8 recruitmentMode;
};

struct RouteSaveState
{
    RouteTeamState team;
    u8 teamData[0x100 - sizeof(RouteTeamState)];
    RouteMatchState match;
};

extern RouteTeamState gRouteTeamState;
extern RouteSaveState gRouteSaveState;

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
    u8 opponentSlot;
    u8 clearConditionId;
    u8 openConditionId;
    u8 level;
};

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

struct MenuSelection
{
    int setSelection(int index);
    int selection;
    int itemCount;
    int visibleRows;
    int firstRow;
    int selectedRow;
    int previousFirstRow;
    int previousSelectedRow;
};

struct TaisenRoutePlaneGroup : MenuSelection
{
    int page;
    int planes[32];
    struct PlaneRange
    {
        u8 first;
        u8 count;
    } ranges[2];
    int depth;
};
