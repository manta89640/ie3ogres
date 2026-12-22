// clang-format off
#include "CMainAdventureScreenTaisenResult.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CSprButtonCtrl.hpp"
// clang-format on

extern const int gResultMatchTotals[33];

void CMainAdventureScreenTaisenResult::configureButton(int plane, int part, u16 id, u16 groupId, int x, int y, int width, int height, int normal, int pressed, int sprite, u16 depth)
{
    g3DPlaneCtrl->setDepth(plane, part, depth);
    g3DPlaneCtrl->setTex(plane, part, sprites[sprite]);
    g3DPlaneCtrl->setGraphicIdx(plane, part, normal, false);
    SButton *button = gSprButtonCtrl->createPlaneButton(id, groupId, plane, 100);
    if (button) {
        button->setBounds(x, y, width, height);
        CSprButtonCtrl::setGraphicFlags(&button->graphicParams[0], false, true, false);
        CSprButtonCtrl::setGraphicIndices(&button->graphicParams[0], 0, normal, 0);
        CSprButtonCtrl::setGraphicFlags(&button->graphicParams[1], false, true, false);
        CSprButtonCtrl::setGraphicIndices(&button->graphicParams[1], 0, pressed, 0);
    }
    g3DPlaneCtrl->setPos(plane, part, x, y);
}

void CMainAdventureScreenTaisenResult::createBackButton(TaisenRoutePlaneGroup *group, int *count)
{
    gSprButtonCtrl->clearGroup(1);
    backButtonPlane = createPlane(group, count, 0, 1);
    configureButton(backButtonPlane, 1, 1, 1, 208, 168, 48, 24, 0, 1, 1, 50);
}

void CMainAdventureScreenTaisenResult::drawRouteLabel(int plane, int part, int route)
{
    if (route < 0 || route >= 9)
        return;
    g3DPlaneCtrl->setTex(plane, part, sprites[route + 3]);
    g3DPlaneCtrl->setGraphicIdx(plane, part, 0, false);
    g3DPlaneCtrl->setPos(plane, part, 8, 40 + route * 24);
}

void CMainAdventureScreenTaisenResult::drawLockedRoute(int plane, int part, int route)
{
    if (route < 0 || route >= 9)
        return;
    g3DPlaneCtrl->setTex(plane, part, sprites[9]);
    g3DPlaneCtrl->setGraphicIdx(plane, part, 0, false);
    g3DPlaneCtrl->setPos(plane, part, 0, 40 + route * 24);
}

void CMainAdventureScreenTaisenResult::drawRouteTotals(int plane, int part, int route, int wins)
{
    if (route < 0 || route >= 9)
        return;
    int total = gResultMatchTotals[route];
    if (total < wins)
        wins = total;
    drawNumber(plane, part, 160, 48 + route * 24, wins);
    drawNumber(plane, part + 2, 184, 48 + route * 24, total);
}

void CMainAdventureScreenTaisenResult::drawCompletionBadge(int plane, int part, int route, int wins)
{
    if (route < 0 || route >= 9)
        return;
    g3DPlaneCtrl->setTex(plane, part, sprites[2]);
    int total = gResultMatchTotals[route];
    if (total <= wins) {
        g3DPlaneCtrl->setGraphicIdx(plane, part, 0, false);
    } else if (wins >= total / 2) {
        g3DPlaneCtrl->setGraphicIdx(plane, part, 1, false);
    } else {
        g3DPlaneCtrl->setPos(plane, part, 256, 192);
        return;
    }
    g3DPlaneCtrl->setPos(plane, part, 200, 40 + route * 24);
}

#pragma opt_rotateloops off
void CMainAdventureScreenTaisenResult::drawNumber(int plane, int part, s16 x, s16 top, int number)
{
    int value = number;
    s16 y = top;
    for (int divisor = 10; divisor > 0; divisor /= 10) {
        int digit = value / divisor;
        value -= divisor * digit;
        if (digit > 0 || divisor == 1) {
            g3DPlaneCtrl->setTex(plane, part, sprites[8]);
            g3DPlaneCtrl->setGraphicIdx(plane, part, digit, false);
            g3DPlaneCtrl->setPos(plane, part, x, y);
        }
        x += 8;
        ++part;
    }
}
#pragma opt_rotateloops reset
