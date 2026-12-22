// clang-format off
#include "CMainAdventureScreenTaisenRule.hpp"
#include "C2DAdventureLogic.hpp"
#include "CSprButtonCtrl.hpp"
#include "CSprAnimCtrl.hpp"
#include "CScreenManager.hpp"
#include "CRpgWorld.hpp"
#include "AudioPlayer.hpp"
// clang-format on

void CMainAdventureScreenTaisenRule::updateKeys(u16 pressed, u16 held)
{
    if (gSprAnimCtrl->isBusy())
        return;
    if (gSprButtonCtrl->isBusy()) {
        pressed = gSprButtonCtrl->pendingKeys;
        if (!pressed)
            return;
        gSprButtonCtrl->pendingKeys = 0;
    }
    if (phase != 5)
        return;
    switch (menuMode) {
    case 0:
        if (pressed & PAD_BUTTON_A) {
            gSprButtonCtrl->pressButton(1);
            Check check = checkLineup();
            if (check == Accepted) {
                gAudioPlayer.playEffect(6);
                if (teamChoice != 4)
                    selectMenu(1);
                else
                    selectMenu(4);
            } else {
                gAudioPlayer.playEffect(9);
                selectMenu(2);
                if (check == ConditionFailed)
                    selectionError = 0;
                else if (check == EmptyTeam)
                    selectionError = 1;
                else if (check == MissingEmblem)
                    selectionError = 2;
                else if (check == MissingStarter)
                    selectionError = 3;
            }
        } else if (pressed & PAD_BUTTON_B) {
            if (manager->getCurSceneSub() == SCENE_ADVENTURE_PRACTICE_RULE)
                gRpgWorld.setScriptResult(252, 0);
            gAudioPlayer.playEffect(4);
            gSprButtonCtrl->pressButton(2);
            cancelSelection();
        } else if (pressed & PAD_KEY_DOWN) {
            gAudioPlayer.playEffect(8);
            teamChoice = (teamChoice + 1) % 5;
        } else if (pressed & PAD_KEY_UP) {
            gAudioPlayer.playEffect(8);
            teamChoice = (teamChoice + 4) % 5;
        }
        break;
    case 1:
    case 3:
        if (pressed & PAD_BUTTON_A) {
            gSprButtonCtrl->pressButton(1);
            if (groups[1].selection == 0) {
                gSprButtonCtrl->pressButton(3);
                gAudioPlayer.playEffect(6);
                if (manager->getCurSceneSub() == SCENE_ADVENTURE_PRACTICE_RULE)
                    gRouteMatchState.practice.clearCondition = nodes[g2DAdventureLogic->getRouteCursor()].clearConditionId;
                if (menuMode == 1) {
                    if (teamChoice == 4)
                        selectMenu(3);
                    else
                        startMatchTransition();
                } else if (menuMode == 3) {
                    openTeamMenu();
                }
            } else {
                gAudioPlayer.playEffect(4);
                selectMenu(0);
            }
        } else if (pressed & PAD_BUTTON_B) {
            gSprButtonCtrl->pressButton(2);
            gAudioPlayer.playEffect(4);
            selectMenu(0);
        } else if ((pressed & PAD_KEY_LEFT) || (pressed & PAD_KEY_RIGHT)) {
            groups[1].selection ^= 1;
            gAudioPlayer.playEffect(8);
            if (groups[1].selection == 0)
                showCursors(TRUE, FALSE);
            else
                showCursors(FALSE, TRUE);
        }
        break;
    case 2:
        if (pressed & PAD_BUTTON_A) {
            gSprButtonCtrl->pressButton(10);
            gAudioPlayer.playEffect(6);
            selectMenu(0);
        }
        break;
    case 4:
        if (pressed & PAD_BUTTON_A) {
            if (savedTeam != 3) {
                Check check = checkLineup();
                if (check == Accepted) {
                    gAudioPlayer.playEffect(6);
                    selectMenu(3);
                } else {
                    gAudioPlayer.playEffect(9);
                    selectMenu(2);
                    if (check == ConditionFailed)
                        selectionError = 0;
                    else if (check == EmptyTeam)
                        selectionError = 1;
                    else if (check == MissingEmblem)
                        selectionError = 2;
                    else if (check == MissingStarter)
                        selectionError = 3;
                }
            } else {
                gAudioPlayer.playEffect(4);
                selectMenu(0);
            }
        } else if (pressed & PAD_BUTTON_B) {
            gAudioPlayer.playEffect(4);
            selectMenu(0);
        } else if (pressed & PAD_KEY_DOWN) {
            gAudioPlayer.playEffect(8);
            savedTeam = (savedTeam + 1) % 4;
        } else if (pressed & PAD_KEY_UP) {
            gAudioPlayer.playEffect(8);
            savedTeam = (savedTeam + 3) % 4;
        }
        break;
    }
}
