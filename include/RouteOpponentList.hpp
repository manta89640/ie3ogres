#pragma once

// clang-format off
#include "TaisenRoute.hpp"
#include "Canvas.hpp"
#include "CLogicThink.hpp"
#include "CWirelessUtil.hpp"
#include "GameData.hpp"
#include "archive.hpp"
// clang-format on

extern st_save_match_result gTaisenRouteProgress[];
extern const char gVsComOpponentMenuFolder[];
extern const char gWirelessOpponentMenuFolder[];

#pragma opt_rotateloops off
template <class Menu>
static inline void buildOpponentList(Menu &menu, const char *folder)
{
    u16 matches[256], teams[256];
    menu.opponentCount = 0;
    MI_CpuClear8(teams, sizeof(teams));
    MI_CpuClear8(matches, sizeof(matches));
    for (int i = 0; i < 10; ++i) {
        SFileData file;
        char path[64];
        st_save_match_result *progress = &gTaisenRouteProgress[i];
        BuildPracticePath(path, folder, i, TRUE);
        Archive::ReadNewUncompress(path, &file);
        TaisenRouteNode *node = (TaisenRouteNode *)file.data + 1;
        void *archive = menu.teamArchive;
        for (int j = 1; node->matchNo >= 0; ++node, ++j) {
            if (node->matchNo <= 0 || !node->opponentSlot || node->opponentOrUnit <= 0)
                continue;
            if (!Archive::PackHeaderGetOffsetAndSize(archive, node->opponentOrUnit, NULL, NULL))
                continue;
            menu.matches[node->opponentSlot - 1] = node->matchNo;
            if (!(progress->gameOK[0] & (1 << j)))
                menu.teams[node->opponentSlot - 1] = 0xffff;
            else
                menu.teams[node->opponentSlot - 1] = node->opponentOrUnit;
            if (node->opponentSlot == 1)
                menu.teams[node->opponentSlot - 1] = node->opponentOrUnit;
            ++menu.opponentCount;
        }
        Archive::Deallocate(&file);
    }
    for (int i = 0; i < 63; ++i) {
        if (menu.teams[i])
            continue;
        for (int j = i + 1; j < 64; ++j) {
            if (!menu.teams[j])
                continue;
            menu.teams[i] = menu.teams[j];
            menu.teams[j] = 0;
            menu.matches[i] = menu.matches[j];
            menu.matches[j] = 0;
            break;
        }
    }
    for (int i = 0; i < menu.opponentCount - 1; ++i) {
        if (menu.teams[i] != 0xffff)
            continue;
        for (int j = i + 1; j < menu.opponentCount; ++j) {
            if (!menu.teams[j] || menu.teams[j] == 0xffff)
                continue;
            menu.teams[i] = menu.teams[j];
            menu.teams[j] = 0xffff;
            menu.matches[i] = menu.matches[j];
            menu.matches[j] = 0;
            break;
        }
    }

    u8 column = 0;
    if (gRouteTeamState.lastOpponent) {
        int selected = 0;
        for (int i = 0; i < menu.opponentCount; ++i) {
            teams[i] = menu.teams[i];
            matches[i] = menu.matches[i];
            if (teams[i] == gRouteTeamState.lastOpponent) {
                column %= 2;
                selected = i;
                if (column == 1) {
                    menu.selectRight = TRUE;
                    menu.selectedCell = 5;
                }
            }
            ++column;
        }
        for (int i = 0; i < menu.opponentCount; ++i) {
            int index = selected + i;
            if (index >= menu.opponentCount)
                index -= menu.opponentCount;
            if (menu.selectRight && --index < 0)
                index = menu.opponentCount - 1;
            menu.teams[i] = teams[index];
            menu.matches[i] = matches[index];
        }
    }
    for (int i = 0; i < menu.opponentCount; ++i) {
        if (menu.teams[i] == 0xffff)
            menu.teams[i] = 0;
    }
    for (int i = 0; i < menu.opponentCount; i += 10) {
        if (i + 10 <= menu.opponentCount) {
            for (int j = 0; j < 5; ++j) {
                menu.columns[0][i / 2 + j] = i + j * 2 + 1;
                menu.columns[1][i / 2 + j] = i + j * 2 + 2;
            }
        } else {
            int remaining = menu.opponentCount % 10;
            if (!remaining)
                continue;
            for (int j = 0; j < remaining / 2 + (remaining & 1); ++j) {
                menu.columns[0][i / 2 + j] = i + j * 2 + 1;
                if (i + j * 2 + 1 < menu.opponentCount)
                    menu.columns[1][i / 2 + j] = i + j * 2 + 2;
            }
        }
    }
    menu.rowCount = menu.opponentCount / 2 + (menu.opponentCount & 1);
    menu.selectedTeam = menu.getOpponentTeam(menu.selectedCell);
    menu.selectedLevel = menu.getOpponentLevel(menu.selectedCell);
}
#pragma opt_rotateloops reset
