// clang-format off
#include "CUtilGame.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "EliteTactics.hpp"
#include "GameData.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
#include "random.hpp"
// clang-format on

using namespace EliteTactics;

static int opponentLevel;

static Difficulty opponentDifficulty(CUtilGame &game, int teamIdx)
{
    Difficulty level = difficulty(opponentLevel, teamIdx, gGameData.isWirelessMatch, gGameData.isMultiPlayer);
    if (level == Standard || !IsTeamCpuControlled(teamIdx) || !IsUserTeam(0) || !game.hasThinkManager() ||
        gLogicThink.isMiniBattle() || game.isEventPlaying() || game.isCutsceneActive()) return Standard;
    return level;
}

BOOL CUtilGame::isEliteOpponent(int teamIdx)
{
    return opponentLevel == 99 && opponentDifficulty(*this, teamIdx) == Elite;
}

static bool latePeriod()
{
    int period = gGameData.getMatchPeriod();
    if (period != 2 && period != 4) return false;
    u32 duration = gGameData.halfTimeLimits[period - 1];
    return duration && gGameData.matchTime >= duration - duration / 4;
}

static int scoreMargin(int team)
{
    return gGameData.teamScores[team] - gGameData.teamScores[1 - team];
}

static bool exhausted(Unit *unit)
{
    return unit->getCurrentTp() * 4 < unit->getMaxTp() || unit->getCurrentSt() * 4 < unit->getMaxSt();
}

int CUtilGame::chooseEliteCommand(Unit *unit, Unit *opponent, int mode, BOOL defense, const int *choices, int count)
{
    if (opponentLevel != 99 || !count || !unit || !opponent || !unit->thinkState || !isEliteOpponent(unit->getTeamIdx())) return 0;
    int forced = unit->thinkState->forcedCmdId;
    if (forced) {
        for (int i = 0; i < count; ++i)
            if (choices[i] == forced) return forced;
        if (forced != 0x1FF) return 0;
    }
    int own = defense ? unit->getDefense() : mode ? unit->getShoot() : unit->getDribble();
    int rival = !defense ? opponent->getDefense() : mode ? opponent->getShoot() : opponent->getDribble();
    bool urgent = latePeriod() && (defense || scoreMargin(unit->getTeamIdx()) <= 0);
    int required = (mode ? 90 : 70) + (rival - own) / 2 - (exhausted(opponent) ? 20 : 0);
    int best = 0, bestScore = -10000;
    for (int i = 0; i < count; ++i) {
        SCommandInfo *info = gLogicThink.getCommandInfo(choices[i]);
        if (!info) continue;
        int power = info->skillBonus;
        if (info->element && unit->getElement() == info->element) power += 8;
        if (hasElementAdvantage(info->element, opponent->getElement())) power += 10;
        if (hasElementAdvantage(opponent->getElement(), info->element)) power -= 10;
        for (int slot = 0; slot < 6; ++slot) {
            if (unit->getSpCmd(slot) == choices[i]) {
                power += gLogicThink.getCommandGrowthGrade(info, unit->save->spCmdCnt[slot]) * 4;
                break;
            }
        }
        int cost = isTeamFeverActive(unit->getTeamIdx()) ? 0 : info->calcEffectiveTpCost(unit);
        int score = commandScore(power, cost, required, unit->getCurrentTp(), urgent);
        if (score > bestScore) {
            best = choices[i];
            bestScore = score;
        }
    }
    return best;
}

BOOL CUtilGame::chooseEliteShotCommand(int teamIdx, int *outCmd, BOOL keeperOnly)
{
    if (!isEliteOpponent(teamIdx)) return FALSE;
    Unit *shooter = GetUnit(gBall.ownerUnitIdx);
    if (!shooter) shooter = GetUnit(gBall.lastOwnerUnitIdx);
    if (!shooter) return FALSE;
    BOOL defense = shooter->getTeamIdx() != teamIdx;
    if (!defense && (keeperOnly || getTeamShootChainState(teamIdx))) return FALSE;
    Unit *keeper = findTeamGoalkeeper(GetOpponentTeamIdx(shooter));
    if (!keeper) return FALSE;
    Unit *actor = defense ? keeper : shooter;
    Unit *opponent = defense ? shooter : keeper;
    int commands[6];
    int count = collectAvailableCommands(actor, opponent, 1, defense, commands, 6);
    int choice = chooseEliteCommand(actor, opponent, 1, defense, commands, count);
    if (!choice) return FALSE;
    if (defense && !keeper->thinkState->forcedCmdId && !latePeriod() && !isTeamFeverActive(teamIdx) &&
        !getTeamShootChainState(shooter->getTeamIdx()) && !isTeamFeverActive(shooter->getTeamIdx()) &&
        saveKeeperTp(keeper->getDefense(), shooter->getShoot(), shooter->getCurrentTp(), keeper->getCurrentTp(),
                     gLogicThink.getCommandInfo(choice)->calcEffectiveTpCost(keeper))) {
        choice = gLogicThink.selectKeeperBaseCmd(keeper, Random::RandB(2), 0);
        if (!choice) return FALSE;
    }
    *outCmd = choice;
    return TRUE;
}

namespace {

struct TeamPlan {
    Pitch field;
    int marks[11];
    int sign;
    int holder;
    int ownerId;
    int team;
    int period;
    u32 time;
    u32 regained;
    bool attacking;
    Difficulty difficulty;

    Point position(fx32 x, fx32 y) const
    {
        Point result = {(x - gFieldEnvData.fieldOrigin[0]) >> FX32_SHIFT,
                        (y - gFieldEnvData.fieldOrigin[1]) * sign >> FX32_SHIFT};
        return result;
    }

    FieldPos world(Point target) const
    {
        FieldPos result = {gFieldEnvData.fieldOrigin[0] + target.x * FX32_ONE,
                           gFieldEnvData.fieldOrigin[1] + target.y * sign * FX32_ONE};
        return result;
    }

    bool prepare(CUtilGame &game, Unit *owner, int side, Difficulty level);
    bool improve(CUtilGame &game, Unit *unit, int slot);
    void pass(CUtilGame &game, Unit *unit, Point receiver);
    bool decide(CUtilGame &game, Unit *unit);
};

TeamPlan plan;

bool canChain(CUtilGame &game, Unit *unit, Unit *owner)
{
    for (int i = 0; i < 6; ++i) {
        int id = unit->getSpCmd(i);
        if (!id) continue;
        SCommandInfo *cmd = gLogicThink.getCommandInfo(id);
        if (cmd && cmd->category == 7 && (cmd->chainFlags & 8) &&
            game.canUnitUseCommand(unit, owner, id, 2, TRUE, game.isTeamFeverActive(unit->getTeamIdx()), NULL, FALSE))
            return true;
    }
    return false;
}

bool TeamPlan::prepare(CUtilGame &game, Unit *owner, int side, Difficulty level)
{
    int phase = gGameData.getMatchPeriod();
    u32 now = gGameData.matchTime;
    if (difficulty == level && time == now && period == phase && team == side && ownerId == owner->companionIdx) return true;
    bool fresh = difficulty != level || now < time || phase != period || team != side;
    bool possession = owner->getTeamIdx() == side;
    int carrier = -1;
    Unit *anchor = game.getThinkTeamUnit(side, 0);
    if (!anchor || !anchor->save) return false;
    fx32 goalY = game.getGoalLineY(GetOpponentPitchSide(anchor), 0);
    sign = goalY > gFieldEnvData.fieldOrigin[1] ? 1 : -1;
    field.goal = position(0, goalY).y;
    field.ownGoal = position(0, game.getGoalLineY(GetUnitPitchSide(anchor), 0)).y;
    field.width = ((gFieldEnvData.fieldBounds[2] - gFieldEnvData.fieldBounds[0]) >> (FX32_SHIFT + 1)) - 10;
    if (field.width < 40 || field.goal < 60 || field.ownGoal > -60) return false;
    if (level == Elite) {
        field.tempo = urgency(scoreMargin(side), latePeriod());
        field.opponentFever = game.isTeamFeverActive(1 - side) != 0;
        field.weakKeeper = false;
    }
    for (int i = 0; i < 22; ++i) {
        int slot = i < 11 ? i : i - 11;
        Unit *u = game.getThinkTeamUnit(i < 11 ? side : 1 - side, slot);
        if (!u || !u->fieldPresence || !u->save || !u->thinkState) return false;
        if (u == owner) carrier = slot;
        Player &p = i < 11 ? field.team[slot] : field.opponents[slot];
        p.pos = position(u->fieldPresence->pos.x, u->fieldPresence->pos.y);
        p.role = game.getUnitPositionGroup(u);
        if (u->isGoalkeeper()) p.role = Keeper;
        p.available = u->isOnField() && u->canAct() && !u->thinkState->stunTimer;
        if (level != Elite) continue;
        p.tired = exhausted(u);
        p.kick = u->getShoot();
        p.guard = u->getDefense();
        p.chain = false;
        if (i >= 11 && p.role == Keeper) field.weakKeeper = u->getCurrentTp() * 4 < u->getMaxTp();
    }
    if (carrier < 0) return false;
    field.ball = position(owner->fieldPresence->pos.x, owner->fieldPresence->pos.y);
    if (possession) {
        field.offside = position(0, game.getUnitOffsideLineY(owner, 0, FALSE, TRUE)).y;
        field.range = game.getUnitPassRange(owner) >> FX32_SHIFT;
    }
    if (level == Elite) {
        if (fresh) {
            for (int i = 0; i < 11; ++i) field.touches[i] = 0;
            regained = 0;
        } else if (possession && !attacking) {
            regained = now;
        }
        if (!possession && (fresh || ownerId != owner->companionIdx)) {
            field.touches[carrier] = limit(field.touches[carrier] + 1, 0, 5);
        }
        field.counter = possession && regained && now - regained < 900;
        if (!possession) field.defend(carrier, marks);
    }
    team = side;
    period = phase;
    holder = carrier;
    ownerId = owner->companionIdx;
    time = now;
    attacking = possession;
    difficulty = level;
    return true;
}

void TeamPlan::pass(CUtilGame &game, Unit *unit, Point receiver)
{
    FieldPos target = world(receiver);
    game.setUnitThinkTarget(unit, 0x1A, -1, NULL, &target, 0);
    game.advanceShootMeter(2 + Random::RandB(5));
}

bool TeamPlan::improve(CUtilGame &game, Unit *unit, int slot)
{
    if (!attacking) {
        if (field.closeDownPlayer() != slot) return false;
        FieldPos target = world(field.ball);
        game.clampAndSetUnitMovePath(unit, &target, TRUE, 0);
        return true;
    }
    if (slot != holder || !game.isAwayClearAllowed()) return false;
    int receiver = field.pressurePass(slot);
    if (receiver >= 0) {
        pass(game, unit, field.team[receiver].pos);
        return true;
    }
    Point path;
    if (!field.sidestep(path)) return false;
    FieldPos target = world(path);
    game.setUnitThinkTarget(unit, 0x18, -1, &target, NULL, 0);
    return true;
}

bool TeamPlan::decide(CUtilGame &game, Unit *unit)
{
    int slot = 0;
    while (slot < 11 && game.getThinkTeamUnit(team, slot) != unit) ++slot;
    if (slot == 11 || !field.team[slot].available) return false;
    if (difficulty == Improved) return improve(game, unit, slot);
    if (attacking && slot == holder) {
        if (!game.isAwayClearAllowed()) return false;
        for (int i = 0; i < 11; ++i) {
            Player &p = field.team[i];
            if (p.available && p.pos.y > field.ball.y && p.pos.y <= field.offside)
                p.chain = canChain(game, game.getThinkTeamUnit(team, i), unit);
        }
        int variation = Random::RandB(4);
        Choice choice = field.attack(slot, unit->getDribble(), variation);
        if (choice.action == Shoot) {
            FieldPos target;
            if (game.chooseCpuShotTarget(unit, &target, 0, 100)) {
                game.setUnitThinkTarget(unit, 0x1B, -1, NULL, &target, 0);
                return true;
            }
            choice = field.attack(slot, unit->getDribble(), variation, false);
        }
        if (choice.action == Pass) {
            pass(game, unit, choice.target);
        } else {
            FieldPos target = world(choice.target);
            game.setUnitThinkTarget(unit, 0x18, -1, &target, NULL, 0);
        }
        return true;
    }
    FieldPos base;
    if (!game.getUnitHomePosition(unit, &base, TRUE)) return false;
    if (attacking && field.ball.y > field.goal - 180 && field.team[slot].role == Forward)
        field.team[slot].chain = canChain(game, unit, game.getThinkTeamUnit(team, holder));
    Point home = position(base.x, base.z);
    Point goal = attacking ? field.support(slot, home) :
                             field.defenseTarget(marks[slot], holder, home, field.team[slot].role);
    FieldPos target = world(goal);
    game.clampAndSetUnitMovePath(unit, &target, !attacking && marks[slot] == holder, 0);
    return true;
}

}

void CUtilGame::beginCpuMatch(int level)
{
    opponentLevel = level;
    plan.difficulty = Standard;
}

void CUtilGame::updateGoalkeeperThink(Unit *unit)
{
    if (opponentLevel && unit->thinkState && unit->isAwaySide() && !unit->isGoalkeeper() && gBall.ownerUnitIdx >= 0 &&
        !getBallZoneIdx() && !isMatchStoppedOrEvent() && !isTacticsActive() &&
        !UnitHasWaypoints(unit) && !unit->thinkState->forcedCmdId) {
        Unit *owner = GetUnit(gBall.ownerUnitIdx);
        if (owner && owner->fieldPresence && (opponentLevel == 99 || owner == unit || !owner->isAwaySide())) {
            int side = unit->getTeamIdx();
            Difficulty level = opponentDifficulty(*this, side);
            SUnitActionPlan *action = gLogicThink.updateUnitStamina(unit);
            if (level != Standard && !isUnitExemptFromEncount(owner) && action && !action->queuedAction &&
                plan.prepare(*this, owner, side, level) && plan.decide(*this, unit)) return;
        }
    }
    updateDefaultUnitThink(unit);
}
