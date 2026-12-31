#include <cassert>

struct Unit {
    int commands[6];

    int findSpCmdSlot(int id) const
    {
        for (int slot = 0; slot < 6; ++slot) {
            if (commands[slot] == id) {
                return slot;
            }
        }
        return 6;
    }
};

struct CommandTable {
    int skillBonus;

    CommandTable *getCommandInfo(int id)
    {
        assert(id == 83);
        return this;
    }
} gLogicThink = {115};

#include "KanpekiNoDaishou.hpp"

int main()
{
    using namespace KanpekiNoDaishou;
    Unit skilled = {{101, 201, 301, 401, 82, 83}};
    Unit ordinary = {{101, 201, 301, 401, 82, 0}};

    for (int type = 0; type <= 32; ++type) {
        bool duel = (type >= 1 && type <= 12) || (type >= 25 && type <= 28) || type == 32;
        assert(commandPower(&skilled, type, 125) == (duel ? 143 : 125));
        assert(commandPower(&ordinary, type, 125) == 125);
    }
    assert(commandPower(&skilled, 9, 83) == 95);
    assert(commandPower(&skilled, 10, 0) == 0);
    assert(commandPower(0, 1, 100) == 100);

    for (int type = 0x17; type <= 0x1F; ++type) {
        bool charged = type == 0x18 || type == 0x1C || type == 0x1E || type == 0x1F;
        assert(staminaCost(&skilled, type, 10) == (charged ? 13 : 10));
        assert(staminaCost(&ordinary, type, 10) == 10);
        assert(staminaCost(&skilled, type, 0) == 0);
    }
    assert(staminaCost(&skilled, DuelCost, 4) == 5);
    assert(staminaCost(&skilled, CommandCost, 5) == 7);
    assert(staminaCost(&skilled, HissatsuCost, 12) == 16);
    assert(staminaCost(0, HissatsuCost, 12) == 12);
    assert(staminaCost(&skilled, HissatsuCost, -5) == -5);

    skilled.commands[0] = 83;
    assert(commandPower(&skilled, 25, 100) == 115);
    assert(staminaCost(&skilled, HissatsuCost, 5) == 7);
}
