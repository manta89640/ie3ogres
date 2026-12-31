#pragma once

namespace KanpekiNoDaishou {

enum {
    SkillId = 83,
    LearnedSlots = 6,
    StaminaCostPercent = 130,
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

inline bool hasSkill(Unit *unit)
{
    return unit && unit->findSpCmdSlot(SkillId) < LearnedSlots;
}

inline int commandPower(Unit *unit, int powerType, int power)
{
    if ((powerType >= Dribble && powerType <= SupportBlock) ||
        (powerType >= SpecialDribble && powerType <= ShotBlock) || powerType == CounterShot) {
        if (hasSkill(unit)) {
            return power * gLogicThink.getCommandInfo(SkillId)->skillBonus / 100;
        }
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
        if (cost > 0 && hasSkill(unit)) {
            return (cost * StaminaCostPercent + 50) / 100;
        }
        break;
    }
    return cost;
}

}
