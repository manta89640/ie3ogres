// clang-format off
#include "CLogicThink.hpp"
#include "CUtilGame.hpp"
// clang-format on

extern u16 gTrainingNotebookFlags;

void CLogicThink::calculateBaseStats(Unit *unit, const SUnitStatData *data)
{
    const st_unit_save *save = unit->getSaveData();
    int level = unit->getLevel();
    st_unit_stats &stats = unit->stats;
    stats.st_max_base = energyAtLevel(&data->gp, level) + save->stmax_adjust_;
    stats.tp_max_base = energyAtLevel(&data->tp, level) + save->tpmax_adjust_;
    stats.base_stats[0] = statAtLevel(&data->stats[0], level) + save->shoot_adjust_;
    stats.base_stats[1] = statAtLevel(&data->stats[1], level) + save->dribble_adjust_;
    stats.base_stats[3] = statAtLevel(&data->stats[2], level) + save->defense_adjust_;
    stats.base_stats[2] = statAtLevel(&data->stats[3], level) + save->pass_adjust_;
    stats.base_stats[4] = statAtLevel(&data->stats[4], level) + save->speed_adjust_;
    stats.base_stats[6] = statAtLevel(&data->stats[5], level) + save->guts_adjust_;
    stats.base_stats[5] = statAtLevel(&data->stats[6], level) + save->luck_adjust_;
}

static int trainingAdjustment(const st_unit_save &save, int param)
{
    switch (param) {
    case UNIT_PARAM_GP: return save.stmax_adjust_;
    case UNIT_PARAM_TP: return save.tpmax_adjust_;
    case UNIT_PARAM_KICK: return save.shoot_adjust_;
    case UNIT_PARAM_BODY: return save.dribble_adjust_;
    case UNIT_PARAM_GUARD: return save.defense_adjust_;
    case UNIT_PARAM_CONTROL: return save.pass_adjust_;
    case UNIT_PARAM_SPEED: return save.speed_adjust_;
    case UNIT_PARAM_GUTS: return save.guts_adjust_;
    case UNIT_PARAM_STAMINA: return save.luck_adjust_;
    default: return 0;
    }
}

static void setTrainingAdjustment(st_unit_save *save, int param, int value)
{
    switch (param) {
    case UNIT_PARAM_GP: UnitSaveSetStMaxAdjust(save, value); break;
    case UNIT_PARAM_TP: UnitSaveSetTpMaxAdjust(save, value); break;
    case UNIT_PARAM_KICK: UnitSaveSetShootAdjust(save, value); break;
    case UNIT_PARAM_BODY: UnitSaveSetDribbleAdjust(save, value); break;
    case UNIT_PARAM_GUARD: UnitSaveSetDefenseAdjust(save, value); break;
    case UNIT_PARAM_CONTROL: UnitSaveSetPassAdjust(save, value); break;
    case UNIT_PARAM_SPEED: UnitSaveSetSpeedAdjust(save, value); break;
    case UNIT_PARAM_GUTS: UnitSaveSetGutsAdjust(save, value); break;
    case UNIT_PARAM_STAMINA: UnitSaveSetLuckAdjust(save, value); break;
    }
}

static int statTrainingCap(const SStatGrowth &growth)
{
    int room = 255 - growth.level99;
    return room < 50 ? room : 50;
}

static int trainingBudget(const SUnitStatData &data)
{
    if (!data.statTotalCap) return 0x7fff;

    int budget = data.statTotalCap;
    if (data.limitBreakBit < 16 && (gTrainingNotebookFlags & (1 << data.limitBreakBit))) {
        budget += 20;
    }
    for (int i = 0; i < 7; ++i) {
        budget -= data.stats[i].level99;
    }
    return budget > 0 ? budget : 0;
}

void CLogicThink::acceptTransferredTraining(Unit *unit)
{
    SUnitStatData data;
    if (!unit || !getUnitStatData(unit->getRawUnitId(), &data)) return;

    st_unit_save *save = unit->getSaveData();
    int remaining = trainingBudget(data);
    int bonuses[7];
    for (int i = 0; i < 7; ++i) {
        int value = trainingAdjustment(*save, UNIT_PARAM_KICK + i);
        int cap = statTrainingCap(data.stats[i]);
        bonuses[i] = value > cap ? cap : value;
        if (bonuses[i] > 0) remaining -= bonuses[i];
    }

    // Retain the trade screen's round-robin order, stopping at natural growth.
    static const int order[] = {0, 1, 3, 2, 4, 6, 5};
    while (remaining < 0) {
        for (int i = 0; i < 7 && remaining < 0; ++i) {
            int &bonus = bonuses[order[i]];
            if (bonus > 0) {
                --bonus;
                ++remaining;
            }
        }
    }
    for (int i = 0; i < 7; ++i) {
        int param = UNIT_PARAM_KICK + i;
        if (bonuses[i] != trainingAdjustment(*save, param)) {
            setTrainingAdjustment(save, param, bonuses[i]);
        }
    }
    refreshUnitStats(unit, TRUE, NULL, 2, &data);
}

int CUtilLogic::trainingLimit(Unit *unit, int param)
{
    SUnitStatData data;
    if (!unit || !gLogicThink.getUnitStatData(unit->getRawUnitId(), &data)) {
        return 0;
    }

    const st_unit_save &save = *unit->getSaveData();
    int trained = trainingAdjustment(save, param);
    if (param == UNIT_PARAM_GP || param == UNIT_PARAM_TP) {
        int maximum = param == UNIT_PARAM_GP ? data.gp.level99 : data.tp.level99;
        int limit = 999 - maximum;
        if (limit > 20) limit = 20;
        return limit > trained ? limit - trained : 0;
    }

    if (param < UNIT_PARAM_KICK || param > UNIT_PARAM_STAMINA) {
        return 0;
    }
    int limit = statTrainingCap(data.stats[param - UNIT_PARAM_KICK]) - trained;
    if (limit <= 0) return 0;
    int remaining = trainingBudget(data);
    for (int paramId = UNIT_PARAM_KICK; paramId <= UNIT_PARAM_STAMINA; ++paramId) {
        // Legacy overtraining penalties never buy extra freedom.
        int adjustment = trainingAdjustment(save, paramId);
        if (adjustment > 0) remaining -= adjustment;
    }
    if (remaining <= 0) return 0;
    return remaining < limit ? remaining : limit;
}

int CUtilLogic::trainUnit(Unit *unit, int param, int points)
{
    if (!unit || !points) return 0;
    st_unit_save *save = unit->getSaveData();
    int current = trainingAdjustment(*save, param);
    if (points < 0) {
        if (param != UNIT_PARAM_GP && param != UNIT_PARAM_TP) return 0;
        if (current + points < -999) points = -999 - current;
    } else {
        int limit = trainingLimit(unit, param);
        if (points > limit) points = limit;
    }
    if (!points) return 0;

    setTrainingAdjustment(save, param, current + points);
    gLogicThink.refreshUnitStats(unit, TRUE, NULL, 2, NULL);
    return points;
}

BOOL CUtilLogic::canTrainCourse(Unit *unit, int course)
{
    switch (course) {
    case 0: return trainingLimit(unit, UNIT_PARAM_KICK) || trainingLimit(unit, UNIT_PARAM_BODY);
    case 1: return trainingLimit(unit, UNIT_PARAM_GUARD) > 0;
    case 2: return trainingLimit(unit, UNIT_PARAM_SPEED) > 0;
    case 3: return trainingLimit(unit, UNIT_PARAM_BODY) || trainingLimit(unit, UNIT_PARAM_CONTROL);
    case 4: return trainingLimit(unit, UNIT_PARAM_GUTS) || trainingLimit(unit, UNIT_PARAM_STAMINA);
    case 5: return trainingLimit(unit, UNIT_PARAM_GP) || trainingLimit(unit, UNIT_PARAM_TP);
    default: return TRUE;
    }
}
