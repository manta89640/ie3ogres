// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CSprButtonCtrl.hpp"
#include "CUnitMan.hpp"
// clang-format on

#pragma opt_rotateloops off
#pragma opt_common_subs off

#ifdef NONMATCHING
BOOL CMainAdventureScreenTaisenRoute::updatePageTextures()
{
    u8 needed[9];
    for (int i = 0; i < 9u; ++i) {
        needed[i] = i == page || i == page - 3 || (i % 3 != 0 && i == page + 1) ||
                    (page % 3 != 0 && i == page - 1) || i == page + 3;
    }
    for (int i = 0; i < 9u; ++i) {
        if (!needed[i])
            releasePageSprite(i);
    }
    for (int i = 0; i < 9u; ++i) {
        if (needed[i])
            loadPageSprite(i);
        if (sprites[i]) {
            if (g3DPlaneCtrl->file.tryFinalize(sprites[i]))
                return FALSE;
            if (!pageResident[i]) {
                if (g3DPlaneCtrl->file.isInVram(sprites[i]))
                    continue;
                g3DPlaneCtrl->file.loadToVram(sprites[i], 0, 0);
                pageResident[i] = TRUE;
                g3DPlaneCtrl->setDepth(pagePlanes[i], 1, 1000);
                g3DPlaneCtrl->setTex(pagePlanes[i], 1, sprites[i]);
                g3DPlaneCtrl->setGraphicIdx(pagePlanes[i], 1, 0, false);
            }
            g3DPlaneCtrl->setPos(pagePlanes[i], 1, pageOffsets[i].x - scrollX, pageOffsets[i].y - scrollY);
        } else {
            g3DPlaneCtrl->setPos(pagePlanes[i], 1, -256, 0);
        }
    }
    return TRUE;
}
#endif

void CMainAdventureScreenTaisenRoute::positionNodeIcons()
{
    st_save_match_result *progress = currentRoute();
    for (int i = 0; i < 33; ++i) {
        if (!isNodeValid(&nodes[i]))
            continue;
        if (page != nodes[i].page && targetPage != nodes[i].page) {
            g3DPlaneCtrl->setGraphicIdx(nodePlane, i + 1, 0, false);
            g3DPlaneCtrl->setPos(nodePlane, i + 1, 256, 192);
            g3DPlaneCtrl->setGraphicIdx(rankPlane, i + 1, 0, false);
            g3DPlaneCtrl->setPos(rankPlane, i + 1, 256, 192);
            continue;
        }
        g3DPlaneCtrl->setGraphicIdx(nodePlane, i + 1, 0, false);
        g3DPlaneCtrl->setPos(nodePlane, i + 1, nodes[i].x - scrollX, nodes[i].y - scrollY);
        int icon;
        switch ((u16)((progress->result_ary[i].battleData & 0x1c) >> 2)) {
        case 0:
        default: icon = 0; break;
        case 1: icon = 1; break;
        case 2: icon = 2; break;
        case 3: icon = 3; break;
        }
        if (!i)
            icon = 0;
        g3DPlaneCtrl->setGraphicIdx(rankPlane, i + 1, icon, false);
        g3DPlaneCtrl->setPos(rankPlane, i + 1, nodes[i].x - scrollX, nodes[i].y - scrollY);
    }
}

#ifdef NONMATCHING
void CMainAdventureScreenTaisenRoute::positionLinks()
{
    for (int part = 1; part <= 132; ++part) {
        int i = part - 1;
        s16 start = links[i].start;
        s16 end = links[i].end;
        if (start == end)
            continue;
        g3DPlaneCtrl->setFlag(linkPlane, part, 2, true);
        int graphic = 1;
        if (links[i].marked && links[i].unlocked)
            graphic = 2;
        g3DPlaneCtrl->setGraphicIdx(linkPlane, part, graphic, false);
        u16 angle = links[i].angle;
        int length = links[i].length;
        if (angle == 0 && length == 0) {
            int dx = nodes[end].x - nodes[start].x;
            int dy = nodes[end].y - nodes[start].y;
            angle = FX_Atan2Idx(dx, dy);
            if (nodes[end].page != nodes[start].page && angle % 0x4000 == 0)
                angle += 10;
            VecFx32 delta;
            delta.x = dx;
            delta.y = dy;
            delta.z = 0;
            length = VEC_Mag(&delta);
            links[i].angle = angle;
            links[i].length = length;
        }
        g3DPlaneCtrl->setTexScale(linkPlane, part, 95, length * 13);
        g3DPlaneCtrl->setRotation(linkPlane, part, angle);
        s16 x = (nodes[end].x + nodes[start].x + 40) / 2 - scrollX;
        s16 y = (nodes[end].y + nodes[start].y + 40) / 2 - scrollY;
        g3DPlaneCtrl->setPos(linkPlane, part, x - 7, y - 2 - length / 2);
    }
}
#pragma opt_propagation off
static inline void setFirstRewardClaimed(u16 &state, BOOL claimed)
{
    state &= ~0x1000;
    state |= claimed << 12;
}

static inline void setSecondRewardClaimed(u16 &state, BOOL claimed)
{
    state &= ~0x800;
    state |= claimed << 11;
}

void CMainAdventureScreenTaisenRoute::buildMap(TaisenRoutePlaneGroup *group)
{
    int count = 0;
    int selection = group->selection;
    destroyGroup(group);
    group->page = cursorMode;
    group->depth = 1000;
    for (unsigned i = 0; i < 9; ++i) {
        pagePlanes[i] = createPlane(group, &count, 0, 1);
        if (pageResident[i]) {
            g3DPlaneCtrl->setDepth(pagePlanes[i], 1, 1000);
            g3DPlaneCtrl->setTex(pagePlanes[i], 1, sprites[i]);
            g3DPlaneCtrl->setGraphicIdx(pagePlanes[i], 1, 0, false);
        }
    }
    updatePageTextures();

    for (int i = 0; i < 4; ++i) {
        arrowPlanes[i] = createPlane(group, &count, 0, 1);
        g3DPlaneCtrl->setDepth(arrowPlanes[i], 1, 500);
        g3DPlaneCtrl->setTex(arrowPlanes[i], 1, sprites[20]);
    }
    g3DPlaneCtrl->setGraphicIdx(arrowPlanes[0], 1, 1, false);
    g3DPlaneCtrl->setGraphicIdx(arrowPlanes[1], 1, 0, false);
    g3DPlaneCtrl->setGraphicIdx(arrowPlanes[2], 1, 3, false);
    g3DPlaneCtrl->setGraphicIdx(arrowPlanes[3], 1, 2, false);
    createScrollButtons();

    markerPlane = createPlane(group, &count, 0, 2);
    g3DPlaneCtrl->setDepth(markerPlane, 1, 100);
    g3DPlaneCtrl->setTex(markerPlane, 1, sprites[11]);
    g3DPlaneCtrl->setGraphicIdx(markerPlane, 1, 0, false);
    g3DPlaneCtrl->setPos(markerPlane, 1, 0, 0);
    g3DPlaneCtrl->setDepth(markerPlane, 2, 100);
    g3DPlaneCtrl->setTex(markerPlane, 2, sprites[10]);
    g3DPlaneCtrl->setGraphicIdx(markerPlane, 2, 0, false);
    g3DPlaneCtrl->setPos(markerPlane, 2, -256, 0);
    cursorPlane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(cursorPlane, 1, 100);
    g3DPlaneCtrl->setTex(cursorPlane, 1, sprites[9]);
    g3DPlaneCtrl->setGraphicIdx(cursorPlane, 1, 0, false);
    g3DPlaneCtrl->setPos(cursorPlane, 1, -256, 0);

    backButtonPlane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(backButtonPlane, 1, 50);
    g3DPlaneCtrl->setTex(backButtonPlane, 1, sprites[14]);
    g3DPlaneCtrl->setGraphicIdx(backButtonPlane, 1, 0, false);
    u8 backNormal = sprites[14];
    u8 backPressed = sprites[13];
    gSprButtonCtrl->removeGroup(1);
    SButton *back = gSprButtonCtrl->addPlaneButton(1, 5, backButtonPlane, 100);
    if (back) {
        back->setBounds(208, 168, 48, 24);
        CSprButtonCtrl::setGraphicValid(&back->graphicParams[0], TRUE, FALSE, FALSE);
        CSprButtonCtrl::setGraphic(&back->graphicParams[0], backNormal, 0, 0);
        CSprButtonCtrl::setGraphicValid(&back->graphicParams[1], TRUE, FALSE, FALSE);
        CSprButtonCtrl::setGraphic(&back->graphicParams[1], backPressed, 0, 0);
    }
    g3DPlaneCtrl->setPos(backButtonPlane, 1, 208, 168);

    helpButtonPlane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(helpButtonPlane, 1, 20);
    g3DPlaneCtrl->setTex(helpButtonPlane, 1, sprites[15]);
    g3DPlaneCtrl->setGraphicIdx(helpButtonPlane, 1, 0, false);
    u8 helpNormal = sprites[15];
    u8 helpPressed = sprites[16];
    gSprButtonCtrl->removeGroup(7);
    SButton *help = gSprButtonCtrl->addPlaneButton(7, 10, helpButtonPlane, 100);
    if (help) {
        help->setBounds(152, 168, 56, 24);
        CSprButtonCtrl::setGraphicValid(&help->graphicParams[0], TRUE, FALSE, FALSE);
        CSprButtonCtrl::setGraphic(&help->graphicParams[0], helpNormal, 0, 0);
        CSprButtonCtrl::setGraphicValid(&help->graphicParams[1], TRUE, FALSE, FALSE);
        CSprButtonCtrl::setGraphic(&help->graphicParams[1], helpPressed, 0, 0);
    }
    g3DPlaneCtrl->setPos(helpButtonPlane, 1, 152, 168);

    countPageNodes();
    createPageBuffer(page);
    positionMapPlanes();
    nodePlane = createPlane(group, &count, 0, 33);
    for (int i = 0; i < 33; ++i) {
        if (!isNodeValid(&nodes[i]))
            continue;
        g3DPlaneCtrl->setDepth(nodePlane, i + 1, 700);
        int sprite = 27;
        switch (nodes[i].kind) {
        case TaisenRouteNode::Start:
            sprite = 30;
            break;
        case TaisenRouteNode::Recruit: {
            st_save_match_result *progress = currentRoute();
            int access = (progress->result_ary[nodes[i].resultIndex].battleData & 0xe000) >> 13;
            Access linked = traceAccess(i, -1);
            if (linked > access) {
                access = linked;
                u16 &state = progress->result_ary[nodes[i].resultIndex].battleData;
                state &= 0x1fff;
                state |= (u16)linked << 13;
            }
            BOOL second = usesSecondRecruit(i);
            if ((second ? nodes[i].rule : nodes[i].condition) >= 1) {
                int unit = second ? nodes[i].secondUnit : nodes[i].opponentOrUnit;
                if (access == Claimed && !gUnitMan.hasUnit(unit, 0)) {
                    if (second) {
                        setSecondRewardClaimed(progress->result_ary[nodes[i].resultIndex].battleData, FALSE);
                        u16 &state = progress->result_ary[nodes[i].resultIndex].battleData;
                        state &= 0x1fff;
                        state |= 0x4000;
                    } else {
                        setFirstRewardClaimed(progress->result_ary[nodes[i].resultIndex].battleData, FALSE);
                        u16 &state = progress->result_ary[nodes[i].resultIndex].battleData;
                        state &= 0x1fff;
                        state |= 0x2000;
                    }
                    access = Cleared;
                }
            }
            if (usesSecondRecruit(i)) {
                switch (access) {
                case Locked: sprite = 24; break;
                case Cleared: sprite = 25; break;
                case Available: sprite = 24; break;
                case Claimed: sprite = 26; break;
                }
            } else {
                switch (access) {
                case Locked: sprite = 21; break;
                case Available:
                case Cleared: sprite = 22; break;
                case Claimed: sprite = 23; break;
                }
            }
            break;
        }
        case TaisenRouteNode::Match:
        case TaisenRouteNode::SpecialMatch:
            if (hasWonMatch(i))
                sprite = 28;
            else if (hasMarkerLink(i))
                sprite = 29;
            else
                sprite = hasMetOpenCondition(i) ? 31 : 27;
            break;
        }
        g3DPlaneCtrl->setTex(nodePlane, i + 1, sprites[sprite]);
    }

    rankPlane = createPlane(group, &count, 0, 33);
    for (int part = 1; part < 33; ++part) {
        g3DPlaneCtrl->setDepth(rankPlane, part, 580);
        g3DPlaneCtrl->setTex(rankPlane, part, sprites[32]);
    }
    activeMap ^= 1;
    positionNodeIcons();
    createNodeButtons(page);
    linkPlane = createPlane(group, &count, 0, 132);
    for (int part = 1; part <= 132; ++part) {
        g3DPlaneCtrl->setDepth(linkPlane, part, 800);
        g3DPlaneCtrl->setTex(linkPlane, part, sprites[12]);
    }
    positionLinks();
    updateCursor(0);
    group->setSelection(selection);
}
#pragma opt_propagation reset
#endif

#pragma opt_common_subs reset
#pragma opt_rotateloops reset
