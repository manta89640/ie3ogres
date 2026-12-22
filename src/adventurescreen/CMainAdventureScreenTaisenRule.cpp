// clang-format off
#include "CMainAdventureScreenTaisenRule.hpp"
#include "C2DAdventureLogic.hpp"
#include "CLogicThink.hpp"
#include "CScreenManager.hpp"
#include "CUtilGame.hpp"
// clang-format on

struct RouteMatchState
{
    u8 saveData[0x7c];
    st_save_practice practice;
};

struct RouteTeamState
{
    u8 teamSettings[0x22];
    u8 slot;
};

extern RouteMatchState gRouteMatchState;
extern RouteTeamState gRouteTeamState;

#ifdef NONMATCHING
CMainAdventureScreenTaisenRule::Check CMainAdventureScreenTaisenRule::checkLineup()
{
    if (condition < 0)
        return ConditionFailed;
    Unit *members[16];
    int count = 0;
    MI_CpuFill8(members, 0, sizeof(members));
    int team = 0;
    if (teamChoice == 0) {
        team = 0;
    } else if (teamChoice == 1) {
        selectSavedTeam(0);
        team = 2;
    } else if (teamChoice == 2) {
        selectSavedTeam(1);
        team = 2;
    } else if (teamChoice == 3) {
        selectSavedTeam(2);
        team = 2;
    } else if (teamChoice == 4) {
        if (menuMode != 4)
            return Accepted;
        if (savedTeam == 0) {
            selectSavedTeam(0);
            team = 2;
        } else if (savedTeam == 1) {
            selectSavedTeam(1);
            team = 2;
        } else if (savedTeam == 2) {
            selectSavedTeam(2);
            team = 2;
        }
    }
    STeamRoster *roster = gLogicThink.getTeamRoster(team);
    for (int i = 0; i < 16; ++i) {
        Unit *unit = FindActiveUnitByNo(roster->getUnitNo(i), FALSE);
        if (unit)
            members[count++] = unit;
    }
    st_team_info *info = gLogicThink.getTeamInfo(0);
    if (team && !count)
        return EmptyTeam;
    if (teamChoice == 4 && !info->tir.emblemNo)
        return MissingEmblem;
    if (gLogicThink.countActiveStarters(team) < 11)
        return MissingStarter;
    if (condition == 11 && teamChoice != 4)
        return ConditionFailed;
    if (teamChoice == 4)
        return Accepted;
    return gLogicThink.meetsRouteCondition(condition, members, count) ? Accepted : ConditionFailed;
}

#endif

void CMainAdventureScreenTaisenRule::copyRoute()
{
    MI_CpuCopy8(files[1].data, nodes, sizeof(nodes));
}

#pragma opt_common_subs off
void CMainAdventureScreenTaisenRule::sendSelection()
{
    int index = g2DAdventureLogic->getRouteCursor();
    display.panel = nodes[index].kind;
    display.matchNo = nodes[index].resultIndex;
    MI_CpuCopy8(nodes[index].name, display.teamName, sizeof(display.teamName));
    MI_CpuCopy8(nodes[index].secondName, display.secondTeamName, sizeof(display.secondTeamName));
    display.showOpenCondition = FALSE;
    display.conditionId = nodes[index].clearConditionId;
    manager->transferSub(&display);
    display.forceRefresh = FALSE;
}

#pragma opt_common_subs reset

void CMainAdventureScreenTaisenRule::clearRouteMatch()
{
    gRouteMatchState.practice.clearCondition = 0;
    gRouteMatchState.practice.matchNo = 0;
    gLogicThink.setRouteMatch(0);
}

void CMainAdventureScreenTaisenRule::selectSavedTeam(int slot)
{
    gRouteTeamState.slot = slot;
    gUtilLogic->loadSavedTeam(gRouteTeamState.slot);
}
