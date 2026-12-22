// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
// clang-format on

BOOL CMainAdventureScreenTaisenRoute::hasMarkedAccess(int index)
{
    if (hasMarkerLink(index) && hasUnlockedLink(index))
        return TRUE;
    return FALSE;
}

BOOL CMainAdventureScreenTaisenRoute::hasMarkerLink(int index)
{
    u64 links = currentRoute()->gameOK[0];
    if ((1 << index) & links)
        return TRUE;
    return FALSE;
}

BOOL CMainAdventureScreenTaisenRoute::hasUnlockedLink(int index)
{
    u64 links = currentRoute()->gameOK[1];
    if ((1 << index) & links)
        return TRUE;
    return FALSE;
}

BOOL CMainAdventureScreenTaisenRoute::hasWonMatch(int index)
{
    return (u16)((currentRoute()->result_ary[index].battleData & 0xffe0) >> 5) != 0;
}

BOOL CMainAdventureScreenTaisenRoute::hasMetOpenCondition(int index)
{
    return (u16)((currentRoute()->result_ary[index].battleData & 2) >> 1) != 0;
}

BOOL CMainAdventureScreenTaisenRoute::usesSecondRecruit(int index)
{
    if (nodes[index].kind != TaisenRouteNode::Recruit)
        return FALSE;
    if (nodes[index].opponentOrUnit && !nodes[index].secondUnit)
        return FALSE;
    if (!nodes[index].opponentOrUnit && nodes[index].secondUnit)
        return TRUE;
    return FALSE;
}
