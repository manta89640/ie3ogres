// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C2DAdventureLogic.hpp"
#include "CRpgWorld.hpp"
#include "graphics.hpp"
// clang-format on

extern u8 gTaisenRouteIndex;

BOOL CMainAdventureScreenTaisenRoute::isNodeValid(const TaisenRouteNode *node)
{
    BOOL valid = FALSE;
    valid |= node->kind < 4;
    valid |= node->page < 9;
    return valid != FALSE;
}

CMainAdventureScreenTaisenRoute::Access CMainAdventureScreenTaisenRoute::traceAccess(int index, int previous)
{
    TaisenRouteNode *node = &nodes[index];
    st_save_match_result *progress = currentRoute();
    if (!isNodeValid(node))
        return Locked;
    if (node->kind == TaisenRouteNode::Start)
        return Cleared;
    for (int i = 0; i < 4; ++i) {
        int link = node->links[i];
        if (link < 0 || previous == link)
            continue;
        Access access = traceAccess(link, index);
        if (access == Cleared) {
            u16 result = progress->result_ary[index].battleData;
            u16 rank = (result & 0x1c) >> 2;
            if (rank == 3 || node->kind == TaisenRouteNode::Recruit)
                return Cleared;
            if ((u16)((result & 0xffe0) >> 5) && rank <= 2)
                return Available;
            return Locked;
        }
        if (access == Available) {
            u16 result = progress->result_ary[index].battleData;
            if ((u16)((result & 0xffe0) >> 5) || node->kind == TaisenRouteNode::Recruit)
                return Available;
            return Locked;
        }
    }
    return Locked;
}

BOOL CMainAdventureScreenTaisenRoute::canClaimFirstRecruit()
{
    if (nodes[selectedNode].kind != TaisenRouteNode::Recruit)
        return FALSE;
    if (nodes[selectedNode].opponentOrUnit <= 0)
        return FALSE;
    st_save_match_result *progress = currentRoute();
    u16 result = progress->result_ary[nodes[selectedNode].resultIndex].battleData;
    u16 claimed = (result & 0x1000) >> 12;
    int access = (result & 0xe000) >> 13;
    if (!claimed && access >= Available)
        return TRUE;
    return FALSE;
}

BOOL CMainAdventureScreenTaisenRoute::canClaimSecondRecruit()
{
    if (nodes[selectedNode].kind != TaisenRouteNode::Recruit)
        return FALSE;
    st_save_match_result *progress = currentRoute();
    u16 result = progress->result_ary[nodes[selectedNode].resultIndex].battleData;
    u16 claimed = (result & 0x800) >> 11;
    int access = (result & 0xe000) >> 13;
    if (!claimed && access >= Cleared)
        return TRUE;
    return FALSE;
}

#pragma opt_common_subs off
void CMainAdventureScreenTaisenRoute::beginRecruitment()
{
    display.forceRefresh = FALSE;
    g2DAdventureLogic->setRouteCursor(selectedNode);
    exitAction = 3;
    phase = 7;
    int unit = usesSecondRecruit(selectedNode) ? nodes[selectedNode].secondUnit : nodes[selectedNode].opponentOrUnit;
    int level = nodes[selectedNode].level;
    if (level < 1 || level > 99)
        level = 1;
    gRpgWorld.setPendingJoinUnit(unit, level);
    Graphics::FadeScreensBlack(6);
}

#pragma opt_common_subs reset

void CMainAdventureScreenTaisenRoute::claimRecruitment()
{
    display.forceRefresh = TRUE;
    st_save_match_result *progress = currentRoute();
    if (usesSecondRecruit(selectedNode)) {
        if (canClaimSecondRecruit()) {
            u16 &first = progress->result_ary[nodes[selectedNode].resultIndex].battleData;
            first &= ~0x1000;
            first |= 0x1000;
            u16 &second = progress->result_ary[nodes[selectedNode].resultIndex].battleData;
            second &= ~0x800;
            second |= 0x800;
            u16 &access = progress->result_ary[nodes[selectedNode].resultIndex].battleData;
            access &= 0x1fff;
            access |= Claimed << 13;
        }
    } else if (canClaimFirstRecruit()) {
        u16 &second = progress->result_ary[nodes[selectedNode].resultIndex].battleData;
        second &= ~0x800;
        second |= 0x800;
        u16 &first = progress->result_ary[nodes[selectedNode].resultIndex].battleData;
        first &= ~0x1000;
        first |= 0x1000;
        u16 &access = progress->result_ary[nodes[selectedNode].resultIndex].battleData;
        access &= 0x1fff;
        access |= Claimed << 13;
    }
    progress->gameOK[1] |= 1 << selectedNode;
    setCursorMode(0);
}

void CMainAdventureScreenTaisenRoute::selectPageEntry()
{
    for (int i = 0; i < 4; ++i) {
        int link = nodes[selectedNode].links[i];
        if (link != -1 && page == nodes[link].page) {
            selectedNode = link;
            return;
        }
    }
    if (page == 0)
        selectedNode = cursors[gTaisenRouteIndex].firstPage;
    else
        selectedNode = cursors[gTaisenRouteIndex].nextPage;
}

#ifdef NONMATCHING
void CMainAdventureScreenTaisenRoute::restoreNodeSelection(unsigned index)
{
    if (index >= 33)
        return;
    selectedNode = previousNode = index;
    page = nodes[selectedNode].page;
    previousPage = nodes[selectedNode].page;
    scrollX = pageOffsets[page].x;
    scrollY = pageOffsets[page].y;
}
#endif
