// clang-format off
#include "CSubAdventureScreenTaisenRoute.hpp"
#include "CAllocator.hpp"
#include "CScreenManager.hpp"
#include "GraphicsMode.hpp"
#include "CBgMenuManager.hpp"
// clang-format on

void CSubAdventureScreenTaisenRoute::updateLate()
{
}

void CSubAdventureScreenTaisenRoute::close()
{
    releasePictures();
    releaseText();
    gAllocator.deallocate(clearConditions);
    gAllocator.deallocate(openConditions);
    gAllocator.deallocate(routeTitles);
    gBgMenuManager.finalize(ENGINE_SUB);
    ResetSubGraphicsMode();
    manager->startGraphics(1);
}

BOOL CSubAdventureScreenTaisenRoute::isMatchPanel()
{
    return display.panel == 1;
}

BOOL CSubAdventureScreenTaisenRoute::isRoutePanel()
{
    return display.panel == 0;
}

BOOL CSubAdventureScreenTaisenRoute::isTeamPanel()
{
    return display.panel == 2;
}

BOOL CSubAdventureScreenTaisenRoute::isLockedPanel()
{
    return display.panel == 3;
}
