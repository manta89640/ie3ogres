// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "AudioPlayer.hpp"
// clang-format on

void CMainAdventureScreenTaisenRoute::selectNode(int index)
{
    if (focusedNode == index)
        return;
    cursorFrame = 0;
    focusedNode = index;
    selectedNode = index;
    positionLinks();
    positionCursor();
    gAudioPlayer.playEffect(0x40d3);
}
