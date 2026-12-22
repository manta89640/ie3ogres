// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "CSprButtonCtrl.hpp"
#include "C2DAdventureLogic.hpp"
#include "CRpgWorld.hpp"
#include "CSprAnimCtrl.hpp"
#include "audioplayer.hpp"
// clang-format on

void CMainAdventureScreenTaisenRoute::handleButtonFocus(int id)
{
    if (id <= 0)
        return;
    gSprButtonCtrl->findButton(id);
    switch (id) {
    case 6:
        gAudioPlayer.playEffect(8);
        positionChoiceCursor(TRUE, FALSE);
        break;
    case 7:
        gAudioPlayer.playEffect(8);
        positionChoiceCursor(FALSE, TRUE);
        break;
    }
    if (id < 11 || id > 44)
        return;
    pressedNode = id - 11;
    if (pressedNode == selectedNode) {
        focusedNode = -1;
        return;
    }
    focusedNode = -1;
    selectNode(pressedNode);
    pressedNode = -1;
}

#pragma opt_common_subs off
#pragma opt_propagation off
void CMainAdventureScreenTaisenRoute::handleButtonPress(int id)
{
    if (id <= 0)
        return;
    gSprButtonCtrl->findButton(id);
    switch (id) {
    case 1:
        gAudioPlayer.playEffect(1);
        changePage(page - 1, TRUE);
        break;
    case 2:
        gAudioPlayer.playEffect(1);
        changePage(page + 1, TRUE);
        break;
    case 5:
        switch (cursorMode) {
        case 0:
            gAudioPlayer.playEffect(4);
            gSprButtonCtrl->pressButton(5);
            setCursorMode(1);
            break;
        case 1:
        case 2:
        case 4:
            gSprButtonCtrl->pendingKeys = PAD_BUTTON_B;
            break;
        }
        break;
    case 6:
        switch (cursorMode) {
        case 1:
            gAudioPlayer.playEffect(6);
            if (!g2DAdventureLogic->skipRouteExitResult())
                gRpgWorld.setScriptResult(252, 0);
            else
                g2DAdventureLogic->setSkipRouteExitResult(FALSE);
            beginExit();
            break;
        case 2:
            gAudioPlayer.playEffect(6);
            launchMatch();
            break;
        }
        break;
    case 7:
        if (cursorMode == 1 || cursorMode == 2) {
            gAudioPlayer.playEffect(4);
            setCursorMode(0);
        }
        break;
    case 8:
        gSprButtonCtrl->pendingKeys = PAD_BUTTON_A;
        break;
    case 10:
        gSprButtonCtrl->pendingKeys = PAD_BUTTON_X;
        break;
    }
    if (id < 11 || id > 44 || pressedNode == -1 || focusedNode != -1)
        return;
    BOOL start = nodes[selectedNode].kind == TaisenRouteNode::Start;
    if (start) {
        gAudioPlayer.playEffect(9);
    } else {
        BOOL recruit = nodes[selectedNode].kind == TaisenRouteNode::Recruit;
        if (recruit) {
            confirmRecruit();
        } else {
            BOOL special = nodes[selectedNode].kind == TaisenRouteNode::SpecialMatch;
            if (special) {
                gAudioPlayer.playEffect(9);
            } else if (hasMarkedAccess(selectedNode)) {
                gAudioPlayer.playEffect(6);
                setCursorMode(2);
            } else {
                gAudioPlayer.playEffect(9);
                return;
            }
        }
    }
    pressedNode = -1;
}
#pragma opt_propagation reset

#pragma opt_rotateloops off
void CMainAdventureScreenTaisenRoute::handleMapTouch(int id)
{
    s16 point[2];
    gSprButtonCtrl->getTouchPosition(point);
    switch (id) {
    case 6:
        groups[0].selection = 0;
        groups[1].selection = 0;
        break;
    case 7:
        groups[0].selection = 1;
        groups[1].selection = 1;
        break;
    }
    if (pressedNode == -1)
        return;
    int hit = -1;
    for (int i = 0; i < 33; ++i) {
        if (!isNodeValid(&nodes[i]) || page != nodes[i].page)
            continue;
        if (nodes[i].x + 4 - pageOffsets[page].x <= point[0] && nodes[i].x + 22 - pageOffsets[page].x >= point[0] &&
            nodes[i].y + 4 - pageOffsets[page].y <= point[1] && nodes[i].y + 22 - pageOffsets[page].y >= point[1]) {
            hit = i;
            break;
        }
    }
    if (hit != -1)
        selectNode(hit);
}
#pragma opt_rotateloops reset
#pragma opt_common_subs reset
