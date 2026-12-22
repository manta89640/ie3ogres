// clang-format off
#include "CMainAdventureScreenTaisenResult.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CScreenManager.hpp"
#include "CSprButtonCtrl.hpp"
// clang-format on

int CMainAdventureScreenTaisenResult::createPlane(TaisenRoutePlaneGroup *group, int *count, unsigned layer, int parts)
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

void CMainAdventureScreenTaisenResult::beginExit()
{
    phase = 6;
    manager->fadeMainBlack();
}

void CMainAdventureScreenTaisenResult::selectPage(int page)
{
    if (page == 0)
        gSprButtonCtrl->setPriorityLimit(100);
    this->page = page;
    phase = 4;
}

#ifdef NONMATCHING
void CMainAdventureScreenTaisenResult::pressButton(int id)
{
    if (id <= 0)
        return;
    gSprButtonCtrl->findButton(id);
}
#endif
