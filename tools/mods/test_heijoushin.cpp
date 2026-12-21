#include <cassert>

struct Unit {
    int tp;
    int commands[6];
    int getCurrentTp() { return tp; }
    int getSpCmd(int slot) { return commands[slot]; }
    int findSpCmdSlot(int id) {
        for (int slot = 0; slot < 6; ++slot) {
            if (commands[slot] == id) {
                return slot;
            }
        }
        return 6;
    }
};

struct SCommandInfo {
    int category, cost, chainFlags, skillBonus;
    int calcEffectiveTpCost(Unit *) { return cost; }
};

struct CommandTable {
    SCommandInfo entries[512];
    SCommandInfo *getCommandInfo(int id) { return &entries[id]; }
} gLogicThink;

#include "Heijoushin.hpp"

int main()
{
    using Heijoushin::effectiveGuard;
    gLogicThink.entries[82] = {9, 0, 0, 120};
    gLogicThink.entries[101] = {5, 5, 0, 0};
    gLogicThink.entries[102] = {8, 40, 0, 0};
    gLogicThink.entries[103] = {8, 20, 0, 0};
    gLogicThink.entries[104] = {6, 30, 2, 0};
    gLogicThink.entries[105] = {6, 10, 0, 0};
    gLogicThink.entries[106] = {7, 35, 4, 0};

    Unit keeper = {19, {101, 102, 0, 0, 82, 103}};
    assert(effectiveGuard(&keeper, 83, 8, 0) == 99);
    assert(effectiveGuard(&keeper, 83, 5, 0) == 83);
    assert(effectiveGuard(&keeper, 83, 6, 0) == 83);
    assert(effectiveGuard(&keeper, 83, 0, 0) == 83);
    keeper.tp = 20;
    assert(effectiveGuard(&keeper, 83, 8, 0) == 83);
    keeper.tp = 0;
    assert(effectiveGuard(&keeper, 83, 5, 0) == 99);
    gLogicThink.entries[101].cost = 0;
    assert(effectiveGuard(&keeper, 83, 5, 0) == 83);
    keeper.commands[4] = 0;
    assert(effectiveGuard(&keeper, 83, 8, 0) == 83);

    Unit defender = {12, {104, 105, 106, 0, 0, 82}};
    assert(effectiveGuard(&defender, 100, 6, 0) == 100);
    assert(effectiveGuard(&defender, 100, 6, 2) == 120);
    assert(effectiveGuard(&defender, 100, 7, 4) == 120);
    assert(effectiveGuard(&defender, 100, 7, 8) == 100);
    assert(effectiveGuard(&defender, 100, 7, 0) == 120);
}
