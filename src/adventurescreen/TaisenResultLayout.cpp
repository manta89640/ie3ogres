// clang-format off
#include "CMainAdventureScreenTaisenResult.hpp"
#include "C3DPlaneCtrl.hpp"
#include "cnvdat.h"
// clang-format on

extern st_save_match_result gTaisenRouteProgress[];

#pragma optimization_level 2
#pragma opt_rotateloops off
void CMainAdventureScreenTaisenResult::refreshPage()
{
    int i;
    int j;
    int selected = getPageGroup(page);
    if (selected < 0)
        return;
    TaisenRoutePlaneGroup *group = &groups[selected];
    for (i = 0; i < 32; ++i) {
        if (group->planes[i] > 0)
            g3DPlaneCtrl->setColorMask(group->planes[i], GX_RGB(31, 31, 31));
    }
    for (j = selected - 1; j >= 0; --j) {
        group = &groups[j];
        for (i = 0; i < 32; ++i) {
            if (group->planes[i] > 0 && group->planes[i] != backButtonPlane)
                g3DPlaneCtrl->setColorMask(group->planes[i], GX_RGB(16, 16, 16));
        }
    }
}

#pragma opt_rotateloops reset
#pragma optimization_level reset

#ifdef NONMATCHING
void CMainAdventureScreenTaisenResult::buildResults(TaisenRoutePlaneGroup *group)
{
    int count = 0;
    destroyGroup(group);
    group->page = page;
    group->depth = 1000;
    backgroundPlane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(backgroundPlane, 1, 1000);
    g3DPlaneCtrl->setTex(backgroundPlane, 1, sprites[0]);
    g3DPlaneCtrl->setGraphicIdx(backgroundPlane, 1, 0, false);
    labelPlane = createPlane(group, &count, 0, 9);
    g3DPlaneCtrl->setDepthAll(labelPlane, 10);
    totalsPlane = createPlane(group, &count, 0, 36);
    g3DPlaneCtrl->setDepthAll(totalsPlane, 50);
    badgePlane = createPlane(group, &count, 0, 9);
    g3DPlaneCtrl->setDepthAll(badgePlane, 50);
    for (int i = 0; i < 9; ++i) {
        st_save_match_result progress = gTaisenRouteProgress[i];
        int wins = 0;
        for (int j = 0; j < 33; ++j) {
            if (routes[i][j].kind == TaisenRouteNode::Match || routes[i][j].kind == TaisenRouteNode::SpecialMatch) {
                u16 victories = (progress.result_ary[j].battleData & 0xffe0) >> 5;
                if (victories)
                    ++wins;
            }
        }
        if (progress.opened) {
            drawRouteLabel(labelPlane, i + 1, i);
            drawRouteTotals(totalsPlane, 4 * i + 1, i, wins);
            drawCompletionBadge(badgePlane, i + 1, i, wins);
        } else {
            drawLockedRoute(labelPlane, i + 1, i);
        }
    }
    createBackButton(group, &count);
}
#endif
