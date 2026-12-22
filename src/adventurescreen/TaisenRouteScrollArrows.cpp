// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CSprButtonCtrl.hpp"
// clang-format on

struct ScrollArrowLayout
{
    struct Arrow {
        u8 pageIndex;
        int plane;
        s16 x, y;
        int graphic;
    } arrows[2];
};
struct ScrollButtonLayout
{
    struct Button {
        u8 id;
        int plane;
        s16 x, y;
        int normal, pressed;
    } buttons[2];
};
extern const ScrollArrowLayout gTaisenRouteScrollArrowLayout;
extern const ScrollButtonLayout gTaisenRouteScrollButtonLayout;

#pragma opt_rotateloops off
void CMainAdventureScreenTaisenRoute::positionScrollArrows()
{
    if (!scrolling)
        return;
    for (int i = 0; i < 4; ++i)
        g3DPlaneCtrl->setPos(arrowPlanes[i], 1, 0, -192);
    ScrollArrowLayout layout = gTaisenRouteScrollArrowLayout;
    layout.arrows[0].pageIndex = page - 1;
    layout.arrows[0].plane = arrowPlanes[0];
    layout.arrows[1].pageIndex = page + 1;
    layout.arrows[1].plane = arrowPlanes[1];
    ScrollArrowLayout::Arrow *arrows = layout.arrows;
    for (unsigned i = 0; i < 2; ++i) {
        if (previousPage == arrows[i].pageIndex) {
            g3DPlaneCtrl->setPos(arrows[i].plane, 1, arrows[i].x, arrows[i].y);
            g3DPlaneCtrl->setGraphicIdx(arrows[i].plane, 1, arrows[i].graphic, false);
            break;
        }
    }
}

#ifdef NONMATCHING
void CMainAdventureScreenTaisenRoute::createScrollButtons()
{
    for (int i = 0; i < 4; ++i)
        g3DPlaneCtrl->setPos(arrowPlanes[i], 1, 0, -192);
    gSprButtonCtrl->removeGroup(2);
    ScrollButtonLayout layout = gTaisenRouteScrollButtonLayout;
    layout.buttons[0].plane = arrowPlanes[0];
    layout.buttons[1].plane = arrowPlanes[1];
    ScrollButtonLayout::Button *buttons = layout.buttons;
    int i = page == 0 ? 1 : 0;
    SButton *button = gSprButtonCtrl->addPlaneButton(2, buttons[i].id, buttons[i].plane, 100);
    if (button) {
        button->setBounds(buttons[i].x, buttons[i].y, 16, 16);
        CSprButtonCtrl::setGraphicValid(&button->graphicParams[0], FALSE, TRUE, FALSE);
        CSprButtonCtrl::setGraphic(&button->graphicParams[0], 0, buttons[i].normal, 0);
        CSprButtonCtrl::setGraphicValid(&button->graphicParams[1], FALSE, TRUE, FALSE);
        CSprButtonCtrl::setGraphic(&button->graphicParams[1], 0, buttons[i].pressed, 0);
    }
    g3DPlaneCtrl->setPos(buttons[i].plane, 1, buttons[i].x, buttons[i].y);
}
#endif
#pragma opt_rotateloops reset
