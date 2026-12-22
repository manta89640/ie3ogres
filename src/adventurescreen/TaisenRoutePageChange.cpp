// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
#include <stdlib.h>
// clang-format on

BOOL CMainAdventureScreenTaisenRoute::changePage(int next, BOOL checkLink)
{
    if (next == page || next < 0 || next >= 9 || abs(next % 3 - page % 3) > 1 || scrolling)
        return FALSE;
    if (next != 0 && next != 1)
        return FALSE;
    if (pageFrames < 5)
        return FALSE;
    if (checkLink && page == nodes[selectedNode].page) {
        for (int i = 0; i < 132; ++i) {
            s16 start = links[i].start;
            s16 end = links[i].end;
            if (selectedNode == start) {
                if (nodes[end].page != next)
                    continue;
                break;
            } else if (selectedNode == end) {
                if (nodes[start].page == next)
                    break;
            }
        }
    }
    if (!neighborPagesReady(page))
        return FALSE;
    createPageBuffer(next);
    if (abs(page - next) == 1)
        beginScroll(pageOffsets[next].x, pageOffsets[next].y, 18);
    else
        beginScroll(pageOffsets[next].x, pageOffsets[next].y, 16);
    previousPage = next;
    createNodeButtons(next);
    return TRUE;
}

void CMainAdventureScreenTaisenRoute::finishScroll()
{
    scrolling = FALSE;
    pageFrames = 0;
    scrollSoundPlaying = FALSE;
    destroyPageBuffer(activeMap);
    page = previousPage;
    g3DPlaneCtrl->setGraphicIdx(arrowPlanes[0], 1, 1, false);
    g3DPlaneCtrl->setGraphicIdx(arrowPlanes[1], 1, 0, false);
    g3DPlaneCtrl->setGraphicIdx(arrowPlanes[2], 1, 3, false);
    g3DPlaneCtrl->setGraphicIdx(arrowPlanes[3], 1, 2, false);
    activeMap ^= 1;
    restoreMapColors();
    if (page != nodes[selectedNode].page)
        selectPageEntry();
    createScrollButtons();
    positionCursor();
}
