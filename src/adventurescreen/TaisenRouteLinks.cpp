// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
// clang-format on

void CMainAdventureScreenTaisenRoute::resolveNodeAccess()
{
    MI_CpuCopy8(files[1].data, nodes, sizeof(nodes));
    for (unsigned i = 0; i < 33; ++i) {
        if (!isNodeValid(&nodes[i]))
            continue;
        nodes[i].x += (s16)(nodes[i].page * 256);
        if (nodes[i].kind == TaisenRouteNode::Recruit) {
            st_save_match_result *progress = currentRoute();
            progress->gameOK[0] |= 1 << i;
            if (usesSecondRecruit(i) && traceAccess(i, -1) == Cleared)
                currentRoute()->gameOK[1] |= 1 << i;
        }
        if (nodes[i].kind == TaisenRouteNode::SpecialMatch && hasWonMatch(i))
            currentRoute()->gameOK[1] |= 1 << i;
    }

    int count = 0;
    for (s16 i = 0; i < 33u; ++i) {
        if (!isNodeValid(&nodes[i]))
            continue;
        for (unsigned j = 0; j < 4; ++j) {
            if (nodes[i].links[j] == -1)
                continue;
            links[count].start = i;
            links[count].end = nodes[i].links[j];
            links[count].offsetY = 0;
            links[count].offsetX = 0;
            links[count].marked = hasMarkerLink(links[count].start) && hasMarkerLink(links[count].end);
            links[count].unlocked = hasUnlockedLink(links[count].start) && hasUnlockedLink(links[count].end);
            if (!links[count].start || !links[count].end) {
                links[count].unlocked = TRUE;
                st_save_match_result *progress = currentRoute();
                progress->gameOK[1] |= 1 << links[count].start;
                progress->gameOK[1] |= 1 << links[count].end;
            }
            ++count;
        }
    }
}
