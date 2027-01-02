// Deep inlining of the tactical searches takes space from the DS startup heap.
#pragma dont_inline on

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

BOOL CUtilGame::isEliteOpponent(int teamIdx)
{
    return usesTeamPlan(opponentLevel, teamIdx, gGameData.isWirelessMatch, gGameData.isMultiPlayer) &&
           IsTeamCpuControlled(teamIdx) && IsUserTeam(0) && hasThinkManager() &&
           !gLogicThink.isMiniBattle() && !isEventPlaying() && !isCutsceneActive();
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

namespace {

struct Duel {
    CUtilGame &game;
    int mode;
    bool defending;
    int shotFlags;
    int shotMode;
    int shotDistance;
    int shotRange;
    ShootRecord *launchedShot;

    Duel(CUtilGame &match, int kind, bool defense, Unit *shooter, bool launched = false)
        : game(match), mode(kind), defending(defense), shotFlags(0), shotMode(0), shotDistance(0),
          shotRange(0), launchedShot(NULL)
    {
        if (mode && shooter) {
            ShootRecord *shot = game.getCurrentShootRecord();
            if (shot && shot->shooterIdx == shooter->companionIdx) {
                shotFlags = shot->shootFlags;
                if (launched) launchedShot = shot;
                if (mode == 2 && shot->shootMode) shotMode = shot->shootMode - 1;
            }
            if (mode == 1 && defense && !launched) {
                int side = GetOpponentPitchSide(shooter);
                const fx32 *mouth = GetTeamGoalBounds(side);
                fx32 center = (mouth[0] + mouth[2]) / 2;
                shotDistance = game.calcApproxCoordDist(gBall.pos.x, gBall.pos.y, center,
                                                        game.getGoalLineY(side, 0)) >> FX32_SHIFT;
                shotRange = game.getUnitPassRange(shooter) >> FX32_SHIFT;
            }
        }
    }

    int powerType(const SCommandInfo &move, bool defense) const
    {
        bool special = move.category >= 5 && move.category <= 8;
        if (!mode) return defense ? (special ? 27 : 3) : (special ? 25 : 1);
        if (defense) {
            if (mode == 2) return move.chainFlags & 2 ? 28 : 32;
            return special ? 10 : 7;
        }
        if (special) return 9;
        return shotFlags & 1 ? 6 : shotFlags & 4 ? 5 : 4;
    }

    DuelEstimate forecast(Unit *actor, Unit *rival, int command, bool defense, bool buildup = false) const
    {
        SCommandInfo *move = gLogicThink.getCommandInfo(command);
        int type = powerType(*move, defense);
        // Context one is the engine's midpoint roll and skips random skill checks.
        int power = game.applyShootChainEffect(actor, move, type, defense ? 0 : shotMode, 1, rival, 0);
        if (mode && !defense && !buildup) {
            int bonus = shotRange ? shotRangeBonus(shotDistance, shotRange, move->category == 7 && (move->chainFlags & 1))
                                  : game.getShootChainBonus();
            power += power * bonus / 100;
        }
        int priority = mode == 1 ? 0 : actor->getFieldActionParam() + gLogicThink.getCommandActionOffset(command);
        DuelEstimate estimate = {power, priority};
        return estimate;
    }

    int basic(Unit *unit, bool defense, int slot) const
    {
        if (mode) {
            if (defense) return gLogicThink.selectKeeperBaseCmd(unit, slot, 0);
            return gLogicThink.selectShootBaseCmd(unit, slot, shotFlags & 1 ? 0x10 : 0);
        }
        EncountRecord *record = game.getCurrentEncountRecord();
        int flags = record && !record->canUseSpecial() ? 1 : 2;
        return defense ? gLogicThink.selectBlockBaseCmd(unit, slot, flags)
                       : gLogicThink.selectDribbleBaseCmd(unit, slot, flags);
    }

    DuelEstimate strongest(Unit *actor, Unit *rival, bool defense, bool buildup = false) const
    {
        int moves[6];
        int count = game.collectAvailableCommands(actor, rival, mode ? 1 : 0, defense, moves, 6);
        DuelEstimate best = forecast(actor, rival, basic(actor, defense, 0), defense, buildup);
        for (int i = 0; i < count + (buildup ? 0 : 1); ++i) {
            int command = i < count ? moves[i] : basic(actor, defense, 1);
            if (i == count && mode && !defense &&
                !game.canUnitUseCommand(actor, rival, command, 1, FALSE,
                                        game.isTeamFeverActive(actor->getTeamIdx()), NULL, FALSE)) continue;
            DuelEstimate estimate = forecast(actor, rival, command, defense, buildup);
            if (estimate.strongerThan(best)) best = estimate;
        }
        return best;
    }

    int incomingPower(Unit *shooter, Unit *keeper) const
    {
        if (!launchedShot || launchedShot->keeperIdx != keeper->companionIdx || !launchedShot->shooterCmd)
            return strongest(shooter, keeper, false).power;

        // The keeper-only prompt follows the kick, when the shooter has already paid TP.
        return game.forecastLaunchedShot(keeper, launchedShot);
    }

    int chooseSave(Unit *keeper, Unit *shooter, const int *choices, int count, bool forced) const
    {
        int side = keeper->getTeamIdx();
        bool fever = game.isTeamFeverActive(side) != 0;
        bool free = fever || !gLogicThink.consumeTpFlag;
        bool urgent = (latePeriod() && magnitude(scoreMargin(side)) <= 1) ||
                      game.isTeamFeverActive(1 - side) || game.getTeamShootChainState(1 - side);
        SavePlan saves = {incomingPower(shooter, keeper), keeper->getCurrentTp(), 0, false, urgent};
        int end = GetUnitPitchSide(keeper);
        const FieldRect *box = GetPenaltyArea(end);
        for (int i = 0; i < 11; ++i) {
            Unit *runner = game.getThinkTeamUnit(1 - side, i);
            if (!runner || !runner->fieldPresence || !runner->isOnField() || !runner->canAct()) continue;
            FieldPos pos = {runner->fieldPresence->pos.x, runner->fieldPresence->pos.y};
            if (FieldRectContains(box, &pos)) {
                saves.crowded = true;
                break;
            }
        }
        int costs[6];
        for (int i = 0; i < count; ++i) {
            SCommandInfo *move = gLogicThink.getCommandInfo(choices[i]);
            costs[i] = free ? 0 : move->calcEffectiveTpCost(keeper);
            if (!saves.reserve || costs[i] < saves.reserve) saves.reserve = costs[i];
        }
        int best = 0, bestScore = -10000;
        for (int i = 0; i < count + (forced ? 0 : 2); ++i) {
            int command = i < count ? choices[i] : basic(keeper, true, i - count);
            if (!command || (i >= count && !game.canUnitUseCommand(keeper, shooter, command, 1, TRUE,
                                                                   fever, NULL, FALSE))) continue;
            SCommandInfo *move = gLogicThink.getCommandInfo(command);
            int power = forecast(keeper, shooter, command, true).power;
            bool punch = move->catchType == 1 || move->catchType == 2;
            int score = saves.score(power, i < count ? costs[i] : 0, punch);
            if (score > bestScore) {
                bestScore = score;
                best = command;
            }
        }
        return best;
    }

    int choose(Unit *unit, Unit *opponent, const int *choices, int count, bool forced) const
    {
        if (mode == 1 && defending) return chooseSave(unit, opponent, choices, count, forced);
        DuelEstimate rival = strongest(opponent, unit, !defending);
        int side = unit->getTeamIdx();
        bool urgent = latePeriod() && (defending || scoreMargin(side) <= 0);
        bool free = game.isTeamFeverActive(side) || !gLogicThink.consumeTpFlag;
        int tp = unit->getCurrentTp();
        int best = 0, bestScore = -10000;
        bool conserve = !forced && !urgent && !free && !mode;
        for (int i = 0; i < count + (conserve ? 2 : 0); ++i) {
            int command = i < count ? choices[i] : basic(unit, defending, i - count);
            if (!command) continue;
            SCommandInfo *move = gLogicThink.getCommandInfo(command);
            if (!move) continue;
            if (i >= count && !game.canUnitUseCommand(unit, opponent, command, mode, defending, FALSE, NULL, FALSE))
                continue;
            DuelEstimate estimate = forecast(unit, opponent, command, defending);
            if (i >= count && estimate.advantage(rival, !mode) < 900) continue;
            int cost = free ? 0 : move->calcEffectiveTpCost(unit);
            int score = estimate.score(rival, !mode, cost, tp, urgent);
            if (score > bestScore) {
                best = command;
                bestScore = score;
            }
        }
        return best;
    }
};

}

int CUtilGame::chooseEliteCommand(Unit *unit, Unit *opponent, int mode, BOOL defense, const int *choices, int count,
                                  BOOL launched)
{
    if ((!count && !(mode == 1 && defense)) || !unit || !opponent || !unit->thinkState || !opponent->thinkState ||
        !isEliteOpponent(unit->getTeamIdx())) return 0;
    int forced = unit->thinkState->forcedCmdId;
    if (forced) {
        for (int i = 0; i < count; ++i)
            if (choices[i] == forced) return forced;
        if (forced != 0x1FF) return 0;
    }
    bool chain = mode == 2 && unit->getTeamIdx() == opponent->getTeamIdx();
    if (chain) {
        opponent = findTeamGoalkeeper(GetOpponentTeamIdx(unit));
        if (!opponent || !opponent->thinkState) return 0;
    }
    bool defending = !chain && defense;
    Duel duel(*this, chain ? 1 : mode, defending, defending ? opponent : unit, launched != FALSE);
    return duel.choose(unit, opponent, choices, count, forced != 0);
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
    int choice = chooseEliteCommand(actor, opponent, 1, defense, commands, count, keeperOnly);
    if (!choice) return FALSE;
    *outCmd = choice;
    return TRUE;
}

namespace {

struct TeamPlan {
    int marks[11];
    int sign;
    int holder;
    int ownerId;
    int team;
    int period;
    u32 time;
    u32 regained;
    bool attacking;
    bool valid;
    Pitch field;
    u32 runTime;
    u32 receptionTime;
    u16 opponents[11];
    EncountRecord *observedDuel;

    void planAttack(CUtilGame &game, Unit *owner, int side, int carrier);
    void observeDuel(CUtilGame &game, int side, bool fresh);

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

    bool prepare(CUtilGame &game, Unit *owner, int side);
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

void TeamPlan::planAttack(CUtilGame &game, Unit *owner, int side, int carrier)
{
    field.finishEdge = 0;
    Unit *keeper = game.findTeamGoalkeeper(1 - side);
    if (keeper && keeper->thinkState && field.goal - field.ball.y <= field.range + 18) {
        Duel shot(game, 1, false, NULL);
        DuelEstimate kick = shot.strongest(owner, keeper, false, true);
        DuelEstimate save = shot.strongest(keeper, owner, true, true);
        field.finishEdge = (kick.advantage(save, false) - 500) / 16;
    }
    Point homes[11];
    for (int i = 0; i < 11; ++i) {
        Player &p = field.team[i];
        p.chain = false;
        homes[i] = p.pos;
        if (!p.available || p.role == Keeper || i == carrier) continue;
        Unit *u = game.getThinkTeamUnit(side, i);
        FieldPos base;
        if (game.getUnitHomePosition(u, &base, TRUE)) homes[i] = position(base.x, base.z);
        if (field.goal - field.ball.y < 180 && p.pos.y > field.ball.y && canChain(game, u, owner))
            p.chain = true;
    }
    if (field.team[carrier].role == Keeper) field.arrangeOutlets(carrier, homes);
    else field.arrange(carrier, homes);
    runTime = gGameData.matchTime;
}

void TeamPlan::observeDuel(CUtilGame &game, int side, bool fresh)
{
    EncountRecord *record = game.getCurrentEncountRecord();
    if (fresh || !record) {
        observedDuel = record;
        return;
    }
    if (record == observedDuel || !record->isFinished()) return;
    observedDuel = record;
    if ((record->encountFlags & 0x60) || !record->attackerCmd || !record->defenderCmd ||
        (!record->matchesResultSide(1) && !record->matchesResultSide(2))) return;
    for (int i = 0; i < 11; ++i) {
        Unit *attacker = game.getThinkTeamUnit(1 - side, i);
        if (attacker && attacker->companionIdx == record->attackerIds[0]) {
            field.recordDuel(i, record->matchesResultSide(1));
            return;
        }
    }
}

bool TeamPlan::prepare(CUtilGame &game, Unit *owner, int side)
{
    int phase = gGameData.getMatchPeriod();
    u32 now = gGameData.matchTime;
    if (valid && time == now && period == phase && team == side && ownerId == owner->companionIdx) return true;
    bool fresh = !valid || now < time || phase != period || team != side;
    bool resetMotion = fresh || now - time > 24;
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
    field.tempo = urgency(scoreMargin(side), latePeriod());
    field.opponentFever = game.isTeamFeverActive(1 - side) != 0;
    field.weakKeeper = false;
    if (fresh) field.resetPatterns();
    for (int i = 0; i < 22; ++i) {
        int slot = i < 11 ? i : i - 11;
        Unit *u = game.getThinkTeamUnit(i < 11 ? side : 1 - side, slot);
        if (!u || !u->fieldPresence || !u->save || !u->thinkState) return false;
        if (i >= 11 && (fresh || opponents[slot] != u->getRawUnitId())) {
            field.forgetPlayer(slot);
            opponents[slot] = u->getRawUnitId();
        }
        if (u == owner) carrier = slot;
        Player &p = i < 11 ? field.team[slot] : field.opponents[slot];
        Point pos = position(u->fieldPresence->pos.x, u->fieldPresence->pos.y);
        Point &drift = i < 11 ? field.drift[slot] : field.rivalDrift[slot];
        drift = Pitch::forecast(p.pos, pos, drift, resetMotion || !p.available);
        p.pos = pos;
        p.role = game.getUnitPositionGroup(u);
        if (u->isGoalkeeper()) p.role = Keeper;
        // The chase cooldown also runs during forward support and does not prevent a reception.
        bool supporting = (possession == (i < 11)) && u != owner;
        p.available = u->isOnField() && u->canAct() && (supporting || !u->isStunned());
        p.tired = exhausted(u);
        p.kick = u->getShoot();
        p.guard = u->getDefense();
        if (i >= 11 && p.role == Keeper) field.weakKeeper = !field.opponentFever && exhausted(u);
    }
    if (carrier < 0) return false;
    observeDuel(game, side, fresh);
    Point previousBall = field.ball;
    field.ball = position(owner->fieldPresence->pos.x, owner->fieldPresence->pos.y);
    field.range = game.getUnitPassRange(owner) >> FX32_SHIFT;
    if (possession) {
        field.offside = position(0, game.getUnitOffsideLineY(owner, 0, FALSE, TRUE)).y;
    }
    if (fresh) {
        regained = 0;
    } else if (possession && !attacking) {
        regained = now;
    }
    if (!possession) {
        bool reception = fresh || attacking || ownerId != owner->companionIdx;
        bool linked = !fresh && !attacking && now - time <= 720 && now - receptionTime <= 1200 &&
                      distance(previousBall, field.ball) >= 20;
        field.observeAttack(carrier, reception, linked);
        if (reception) receptionTime = now;
        else if (now - receptionTime > 1200) field.passes = 0;
    } else {
        field.passes = 0;
    }
    field.counter = possession && regained && now - regained < 900;
    if (fresh || !possession || !attacking) field.previousHolder = -1;
    else if (carrier != holder) field.previousHolder = holder;
    if (!possession) {
        int nextMarks[11];
        bool continuePress = !resetMotion && !attacking && carrier == holder;
        field.defend(carrier, nextMarks, continuePress ? marks : NULL);
        for (int i = 0; i < 11; ++i) marks[i] = nextMarks[i];
    } else if (fresh || !attacking || carrier != holder || now - runTime >= 240) {
        planAttack(game, owner, side, carrier);
    }
    team = side;
    period = phase;
    holder = carrier;
    ownerId = owner->companionIdx;
    time = now;
    attacking = possession;
    valid = true;
    return true;
}

void TeamPlan::pass(CUtilGame &game, Unit *unit, Point receiver)
{
    FieldPos target = world(receiver);
    game.setUnitThinkTarget(unit, 0x1A, -1, NULL, &target, 0);
    game.advanceShootMeter(2 + Random::RandB(5));
}

bool TeamPlan::decide(CUtilGame &game, Unit *unit)
{
    int slot = 0;
    while (slot < 11 && game.getThinkTeamUnit(team, slot) != unit) ++slot;
    if (slot == 11 || !field.team[slot].available) return false;
    if (attacking && slot == holder) {
        if (!game.isAwayClearAllowed()) return false;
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
    if (attacking) {
        FieldPos target = world(field.onside(field.runs[slot]));
        game.clampAndSetUnitMovePath(unit, &target, FALSE, 0);
        return true;
    }
    FieldPos base;
    if (!game.getUnitHomePosition(unit, &base, TRUE)) return false;
    Point home = position(base.x, base.z);
    Point goal = field.defenseTarget(marks[slot], holder, home, field.team[slot].role);
    FieldPos target = world(goal);
    game.clampAndSetUnitMovePath(unit, &target, marks[slot] == holder, 0);
    return true;
}

}

void CUtilGame::beginCpuMatch(int level)
{
    opponentLevel = level;
    plan.valid = false;
}

BOOL CUtilGame::tryKeeperPlan(Unit *keeper)
{
    if (gBall.ownerUnitIdx < 0 || !keeper->thinkState || keeper->thinkState->forcedCmdId ||
        !keeper->isGoalkeeper() || !keeper->canAct() || !isEliteOpponent(keeper->getTeamIdx()) ||
        isMatchStoppedOrEvent() || isTacticsActive() || !isUnitInPenaltyArea(keeper)) return FALSE;
    Unit *owner = GetUnit(gBall.ownerUnitIdx);
    if (!owner || !owner->fieldPresence) return FALSE;
    int side = keeper->getTeamIdx();
    if (owner == keeper) {
        if (!isUnitExemptFromEncount(keeper) || !plan.prepare(*this, keeper, side)) return FALSE;
        Point target;
        if (plan.field.keeperOutlet(plan.holder, target) < 0) return FALSE;
        faceUnitTowardOpponentGoal(keeper);
        plan.pass(*this, keeper, target);
        return TRUE;
    }
    if (owner->getTeamIdx() == side || isUnitExemptFromEncount(owner) ||
        isBallBounceableGround(gBall.groundFlag) || keeper->getThinkAction() == 50 ||
        !plan.prepare(*this, owner, side)) return FALSE;
    const Pitch &field = plan.field;
    Point current = plan.position(keeper->fieldPresence->pos.x, keeper->fieldPresence->pos.y);
    if (distance(field.ball, current) < 24) return FALSE;
    int end = GetUnitPitchSide(keeper);
    const fx32 *bounds = GetTeamGoalBounds(end);
    int post = (bounds[2] - bounds[0]) >> (FX32_SHIFT + 1);
    if (post < 8) return FALSE;
    bool longShot = false;
    if (field.ball.y - field.ownGoal >= field.range) {
        for (int i = 0; i < 6; ++i) {
            int id = owner->getSpCmd(i);
            if (!id) continue;
            SCommandInfo *move = gLogicThink.getCommandInfo(id);
            if (move && move->category == 7 && (move->chainFlags & 1) &&
                canUnitUseCommand(owner, keeper, id, 1, FALSE, field.opponentFever, NULL, TRUE)) {
                longShot = true;
                break;
            }
        }
    }
    Point guard = field.guardGoal(plan.holder, post, longShot);
    if (magnitude(guard.x - current.x) <= 2) guard.x = current.x;
    FieldPos target = plan.world(guard);
    ClampPosToInsetRect(&target, GetPenaltyArea(end), FX32_CONST(4));
    faceUnitTowardBall(keeper);
    if (distance(current, guard) <= 12) clampAndSetUnitMovePath(keeper, &target, FALSE, 0);
    else setUnitThinkTarget(keeper, 47, -1, &target, NULL, 0);
    return TRUE;
}

void CUtilGame::updateGoalkeeperThink(Unit *unit)
{
    if (opponentLevel && unit->thinkState && unit->isAwaySide() && !unit->isGoalkeeper() && gBall.ownerUnitIdx >= 0 &&
        !getBallZoneIdx() && !isMatchStoppedOrEvent() && !isTacticsActive() &&
        !UnitHasWaypoints(unit) && !unit->thinkState->forcedCmdId) {
        Unit *owner = GetUnit(gBall.ownerUnitIdx);
        if (owner && owner->fieldPresence) {
            int side = unit->getTeamIdx();
            SUnitActionPlan *action = gLogicThink.updateUnitStamina(unit);
            if (isEliteOpponent(side) && action && !action->queuedAction &&
                (!isUnitExemptFromEncount(owner) || (owner->getTeamIdx() == side && !isEncountCheckDisabled())) &&
                plan.prepare(*this, owner, side) && plan.decide(*this, unit)) return;
        }
    }
    updateDefaultUnitThink(unit);
}
