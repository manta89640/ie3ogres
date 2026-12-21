#pragma once

namespace Heijoushin {

enum {
    SkillId = 82,
    LearnedSlots = 6,
    ScenarioCategory = 14,
    RequiredFlags = 15
};

inline int effectiveGuard(Unit *unit, int guard, int category, int requiredFlags)
{
    if (!unit || !category || unit->findSpCmdSlot(SkillId) >= LearnedSlots) {
        return guard;
    }

    int tp = unit->getCurrentTp();
    bool learned = false;
    for (int slot = 0; slot < LearnedSlots; ++slot) {
        int id = unit->getSpCmd(slot);
        if (!id) {
            continue;
        }
        SCommandInfo *move = gLogicThink.getCommandInfo(id);
        if (!move || move->category != category || (requiredFlags && !(move->chainFlags & requiredFlags))) {
            continue;
        }
        if (tp >= move->calcEffectiveTpCost(unit)) {
            return guard;
        }
        learned = true;
    }
    return learned ? guard * gLogicThink.getCommandInfo(SkillId)->skillBonus / 100 : guard;
}

}
