#pragma once

namespace KanpekiNoDaishou {

enum {
    SkillId = 83,
    LearnedSlots = 6,
    Dribble = 1,
    SupportBlock = 12,
    SpecialDribble = 25,
    ShotBlock = 28,
    CounterShot = 32,
    KonshinCost = 0x18,
    DuelCost = 0x1C,
    CommandCost = 0x1E,
    HissatsuCost = 0x1F
};

inline int multiplier(Unit *unit)
{
    if (!unit || unit->findSpCmdSlot(SkillId) >= LearnedSlots) {
        return 100;
    }
    return gLogicThink.getCommandInfo(SkillId)->skillBonus;
}

inline int commandPower(Unit *unit, int powerType, int power)
{
    if ((powerType >= Dribble && powerType <= SupportBlock) ||
        (powerType >= SpecialDribble && powerType <= ShotBlock) || powerType == CounterShot) {
        return power * multiplier(unit) / 100;
    }
    return power;
}

inline int staminaCost(Unit *unit, int costType, int cost)
{
    switch (costType) {
    case KonshinCost:
    case DuelCost:
    case CommandCost:
    case HissatsuCost:
        if (cost > 0) {
            return (cost * multiplier(unit) + 50) / 100;
        }
        break;
    }
    return cost;
}

}
