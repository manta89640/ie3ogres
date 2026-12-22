// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "AudioPlayer.hpp"
// clang-format on

void CMainAdventureScreenTaisenRoute::beginScroll(int x, int y, u16 step)
{
    startX = scrollX;
    startY = scrollY;
    targetX = x;
    targetY = y;
    scrollStep = step;
    scrolling = TRUE;
}

void CMainAdventureScreenTaisenRoute::updateScroll()
{
    if (!scrollSoundPlaying) {
        gAudioPlayer.playEffect(0x40d4);
        scrollSoundPlaying = TRUE;
    }
    bindMapPage(previousPage, activeMap ^ 1);
    dimMap();
    advanceScroll();
    positionScrollArrows();
    positionNodeIcons();
    positionMapPlanes();
    positionLinks();
    updateCursor(0);
    if (!scrolling)
        finishScroll();
}

void CMainAdventureScreenTaisenRoute::advanceScroll()
{
    if (scrollX == targetX && scrollY == targetY) {
        scrolling = FALSE;
        return;
    }
    if (scrollX != targetX) {
        if (scrollX < targetX) {
            scrollX += scrollStep;
            if (scrollX > targetX)
                scrollX = targetX;
        } else {
            scrollX -= scrollStep;
            if (scrollX < targetX)
                scrollX = targetX;
        }
    }
    if (scrollY != targetY) {
        if (scrollY < targetY) {
            scrollY += scrollStep;
            if (scrollY > targetY)
                scrollY = targetY;
        } else {
            scrollY -= scrollStep;
            if (scrollY < targetY)
                scrollY = targetY;
        }
    }
}
