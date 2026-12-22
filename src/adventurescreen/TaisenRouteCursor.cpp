// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
#include "audioplayer.hpp"
#include <stdlib.h>
// clang-format on

#pragma opt_propagation off
#ifdef NONMATCHING
int CMainAdventureScreenTaisenRoute::findDirectionalNeighbor(int direction)
{
    if (!direction)
        return -1;
    int current = selectedNode;
    int best = -1;
    int bestScore = -100000;
    int i = 0;
    do {
        int next = -1;
        int start = links[i].start;
        int end = links[i].end;
        if (start == current)
            next = end;
        else if (end == current)
            next = start;
        if (next == -1)
            continue;
        int x = nodes[current].x;
        int nextX = nodes[next].x;
        int dx = abs(x - nextX);
        int y = nodes[current].y;
        int nextY = nodes[next].y;
        int dy = abs(y - nextY);
        int score;
        switch (direction) {
        case 3:
            if (y <= nextY)
                continue;
            if (dx == 0)
                return next;
            score = dy - dx;
            break;
        case 4:
            if (y >= nextY)
                continue;
            if (dx == 0)
                return next;
            score = dy - dx;
            break;
        case 1:
            if (x <= nextX)
                continue;
            if (dy == 0)
                return next;
            score = dx - dy;
            break;
        case 2:
            if (x >= nextX)
                continue;
            if (dy == 0)
                return next;
            score = dx - dy;
            break;
        case 5:
            if (x < nextX) {
                if (dx == 0 && dy == 0)
                    return next;
                best = 3;
            }
            continue;
        default:
            continue;
        }
        if (bestScore < score) {
            best = next;
            bestScore = score;
        }
    } while (++i < 132);
    return best;
}
#endif

void CMainAdventureScreenTaisenRoute::updateCursor(int direction)
{
    if (scrolling == TRUE) {
        g3DPlaneCtrl->setPos(cursorPlane, 1, -256, 0);
        return;
    }
    if (page != nodes[selectedNode].page)
        return;
    int next = findDirectionalNeighbor(direction);
    if (next == -1) {
        positionCursor();
        return;
    }
    int currentPage = nodes[selectedNode].page;
    int nextPage = nodes[next].page;
    if (currentPage != nextPage) {
        if (!changePage(nextPage, FALSE))
            return;
    } else {
        gAudioPlayer.playEffect(0x40d3);
    }
    selectedNode = next;
    positionCursor();
}
#pragma opt_propagation reset
