// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "CSprButtonCtrl.hpp"
#include "C2DAdventureLogic.hpp"
#include "CRpgWorld.hpp"
#include "CSprAnimCtrl.hpp"
#include "audioplayer.hpp"
// clang-format on

#pragma opt_propagation off
#pragma opt_common_subs off
void CMainAdventureScreenTaisenRoute::updateKeys(u16 pressed, u16 held)
{
    if (repeatPending == TRUE) {
        if (++repeatFrames >= 2) {
            repeatPending = FALSE;
            repeatFrames = 0;
            repeatReady = TRUE;
        }
    } else if (repeatReady == TRUE) {
        pressed = held;
        repeatReady = FALSE;
    }
    if (gSprAnimCtrl->isBusy())
        return;
    if (gSprButtonCtrl->isBusy()) {
        pressed = gSprButtonCtrl->pendingKeys;
        if (!pressed)
            return;
        gSprButtonCtrl->pendingKeys = 0;
    }
    if (phase != 5 || scrolling || isFading() || !loadAsync)
        return;
    switch (cursorMode) {
    case 0:
        if ((held & PAD_BUTTON_L) || (held & PAD_BUTTON_R)) {
            if (pressed & PAD_KEY_RIGHT)
                changePage(page + 1, FALSE);
            else if (pressed & PAD_KEY_LEFT)
                changePage(page - 1, FALSE);
        }
        if (scrolling)
            return;
        if (pressed & PAD_BUTTON_A) {
            BOOL start = nodes[selectedNode].kind == TaisenRouteNode::Start;
            if (start) {
                gAudioPlayer.playEffect(9);
                return;
            }
            BOOL recruit = nodes[selectedNode].kind == TaisenRouteNode::Recruit;
            if (recruit) {
                confirmRecruit();
                return;
            }
            BOOL special = nodes[selectedNode].kind == TaisenRouteNode::SpecialMatch;
            if (special) {
                gAudioPlayer.playEffect(9);
                return;
            }
            if (hasMarkedAccess(selectedNode)) {
                gAudioPlayer.playEffect(6);
                setCursorMode(2);
            } else {
                gAudioPlayer.playEffect(9);
            }
        } else if (pressed & PAD_BUTTON_B) {
            gAudioPlayer.playEffect(4);
            gSprButtonCtrl->pressButton(5);
            setCursorMode(1);
        } else if (pressed & PAD_BUTTON_X) {
            gSprButtonCtrl->pressButton(10);
            gAudioPlayer.playEffect(6);
            setCursorMode(4);
        } else if (pressed & PAD_KEY_RIGHT) {
            BOOL start = nodes[selectedNode].kind == TaisenRouteNode::Start;
            if (start == TRUE) {
                if (directionChanged == TRUE) {
                    directionChanged = FALSE;
                    if (held == (PAD_KEY_UP | PAD_KEY_RIGHT)) {
                        updateCursor(5);
                        return;
                    }
                    if (held == PAD_KEY_UP) {
                        updateCursor(3);
                        return;
                    }
                    if (held == PAD_KEY_RIGHT) {
                        updateCursor(2);
                        return;
                    }
                }
                if (held == (PAD_KEY_UP | PAD_KEY_RIGHT)) {
                    updateCursor(5);
                    directionHeld = FALSE;
                    return;
                }
                if (held != PAD_KEY_RIGHT)
                    return;
                if (!directionHeld) {
                    repeatPending = TRUE;
                    directionHeld = TRUE;
                    heldDirection = pressed;
                    return;
                }
                updateCursor(2);
                directionHeld = FALSE;
                repeatPending = FALSE;
            } else {
                directionChanged = TRUE;
                updateCursor(2);
            }
        } else if (pressed & PAD_KEY_DOWN) {
            updateCursor(4);
        } else if (pressed & PAD_KEY_LEFT) {
            BOOL start = nodes[selectedNode].kind == TaisenRouteNode::Start;
            if (start == TRUE) {
                if (held != PAD_KEY_LEFT)
                    return;
                if (!directionHeld) {
                    repeatPending = TRUE;
                    directionHeld = TRUE;
                    heldDirection = pressed;
                    return;
                }
                updateCursor(1);
                directionHeld = FALSE;
                repeatPending = FALSE;
            } else {
                updateCursor(1);
            }
        } else if (pressed & PAD_KEY_UP) {
            BOOL start = nodes[selectedNode].kind == TaisenRouteNode::Start;
            if (start == TRUE) {
                if (directionChanged == TRUE) {
                    updateKeys(PAD_KEY_RIGHT, held);
                    return;
                }
                if (held == (PAD_KEY_UP | PAD_KEY_RIGHT)) {
                    updateCursor(5);
                    directionHeld = FALSE;
                    return;
                }
                if (held != PAD_KEY_UP)
                    return;
                if (!directionHeld) {
                    repeatPending = TRUE;
                    directionHeld = TRUE;
                    heldDirection = pressed;
                    return;
                }
                updateCursor(3);
                directionHeld = FALSE;
                repeatPending = FALSE;
            } else {
                updateCursor(3);
            }
        }
        break;
    case 1:
        if (pressed & PAD_BUTTON_A) {
            if (groups[1].selection == 0) {
                gSprButtonCtrl->pressButton(6);
                gAudioPlayer.playEffect(6);
                if (!g2DAdventureLogic->skipRouteExitResult())
                    gRpgWorld.setScriptResult(252, 0);
                else
                    g2DAdventureLogic->setSkipRouteExitResult(FALSE);
                beginExit();
            } else {
                gSprButtonCtrl->pressButton(7);
                gAudioPlayer.playEffect(4);
                setCursorMode(0);
            }
        } else if (pressed & PAD_BUTTON_B) {
            groups[1].selection = 1;
            positionChoiceCursor(FALSE, TRUE);
            gSprButtonCtrl->pressButton(7);
            gAudioPlayer.playEffect(4);
            setCursorMode(0);
        } else if ((pressed & PAD_KEY_UP) || (pressed & PAD_KEY_DOWN)) {
            groups[1].selection ^= 1;
            gAudioPlayer.playEffect(8);
            if (groups[1].selection == 0)
                positionChoiceCursor(TRUE, FALSE);
            else
                positionChoiceCursor(FALSE, TRUE);
        }
        break;
    case 2:
        if (pressed & PAD_BUTTON_A) {
            if (groups[1].selection == 0) {
                gSprButtonCtrl->pressButton(6);
                gAudioPlayer.playEffect(6);
                requestMatch();
            } else {
                gSprButtonCtrl->pressButton(7);
                gAudioPlayer.playEffect(4);
                setCursorMode(0);
            }
        } else if (pressed & PAD_BUTTON_B) {
            groups[1].selection = 1;
            positionChoiceCursor(FALSE, TRUE);
            gSprButtonCtrl->pressButton(7);
            gAudioPlayer.playEffect(4);
            setCursorMode(0);
        } else if ((pressed & PAD_KEY_UP) || (pressed & PAD_KEY_DOWN)) {
            groups[1].selection ^= 1;
            gAudioPlayer.playEffect(8);
            if (groups[1].selection == 0)
                positionChoiceCursor(TRUE, FALSE);
            else
                positionChoiceCursor(FALSE, TRUE);
        }
        break;
    case 3:
        if (!rewardPlaying && (pressed & PAD_BUTTON_A)) {
            gAudioPlayer.playEffect(1);
            gSprButtonCtrl->pressButton(8);
            if (!nodes[selectedNode].condition && !nodes[selectedNode].rule)
                claimRecruitment();
            else
                beginRecruitment();
        }
        break;
    case 4:
        if (pressed & PAD_BUTTON_B) {
            gSprButtonCtrl->pressButton(5);
            gAudioPlayer.playEffect(4);
            setCursorMode(0);
        }
        break;
    }
}
#pragma opt_common_subs reset
#pragma opt_propagation reset

#pragma opt_propagation off
void CMainAdventureScreenTaisenRoute::updateTP(TPData *tp)
{
    BOOL mode = FALSE;
    if (gSprAnimCtrl->isBusy() || phase != 5 || scrolling)
        return;
    switch (gSprButtonCtrl->handleTouch(tp, mode)) {
    case 1:
        if (lastTouchEvent == 1)
            return;
        handleButtonFocus(gSprButtonCtrl->getFocusedId());
        lastTouchEvent = 1;
        break;
    case 2:
        lastTouchEvent = 2;
        handleButtonPress(gSprButtonCtrl->getFocusedId());
        break;
    case 3:
        if (lastTouchEvent == 3)
            return;
        handleMapTouch(gSprButtonCtrl->getFocusedId());
        lastTouchEvent = 3;
        break;
    }
}
#pragma opt_propagation reset
