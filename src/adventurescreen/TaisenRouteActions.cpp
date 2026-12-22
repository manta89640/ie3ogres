// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
#include "AudioPlayer.hpp"
#include "graphics.hpp"
#include "CSprButtonCtrl.hpp"
// clang-format on

int CMainAdventureScreenTaisenRoute::createPlane(TaisenRoutePlaneGroup *group, int *count, unsigned layer, int parts)
{
    if (*count >= 32)
        return 0;
    if (layer >= 1)
        return 0;
    int plane = g3DPlaneCtrl->create(parts, true);
    if (!group->ranges[layer].count)
        group->ranges[layer].first = *count;
    group->planes[*count] = plane;
    ++group->ranges[layer].count;
    ++*count;
    return plane;
}

void CMainAdventureScreenTaisenRoute::beginExit()
{
    phase = 6;
    Graphics::FadeScreensBlack(6);
    exitAction = 1;
}

void CMainAdventureScreenTaisenRoute::requestMatch()
{
    cursorMode = 0;
    phase = 8;
}

void CMainAdventureScreenTaisenRoute::confirmRecruit()
{
    if (nodes[selectedNode].kind != TaisenRouteNode::Recruit)
        return;
    if (canClaimFirstRecruit() || canClaimSecondRecruit()) {
        gAudioPlayer.playEffect(6);
        setCursorMode(3);
    } else {
        gAudioPlayer.playEffect(9);
    }
}

void CMainAdventureScreenTaisenRoute::setCursorMode(int mode)
{
    if (!mode)
        gSprButtonCtrl->setPriorityLimit(100);
    cursorMode = mode;
    phase = 4;
}
