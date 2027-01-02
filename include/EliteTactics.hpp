#pragma once

namespace EliteTactics {

enum Role { Keeper = 1, Defender = 2, Midfielder = 3, Forward = 4 };
enum Assignment { ScreenWing = -3, CoverGoal = -2, Unmarked = -1 };
enum Action { Carry, Pass, Shoot };

struct Point {
    int x, y;
};

struct Player {
    Point pos;
    int role;
    int kick;
    int guard;
    bool available;
    bool tired;
    bool chain;
};

inline int magnitude(int n) { return n < 0 ? -n : n; }
inline int limit(int v, int lo, int hi) { return v < lo ? lo : v > hi ? hi : v; }

inline int distance(Point a, Point b)
{
    int x = magnitude(a.x - b.x);
    int y = magnitude(a.y - b.y);
    return x > y ? x + y / 2 : y + x / 2;
}

inline bool inLane(Point from, Point to, Point p, int width)
{
    int x = to.x - from.x, y = to.y - from.y;
    int dx = p.x - from.x, dy = p.y - from.y;
    int along = dx * x + dy * y;
    return along > 0 && along < x * x + y * y &&
           magnitude(dx * y - dy * x) < width * distance(from, to);
}

inline bool usesTeamPlan(int level, int team, bool wireless, bool multiplayer)
{
    return level >= 1 && level <= 99 && team == 1 && !wireless && !multiplayer;
}

inline int urgency(int lead, bool late)
{
    return lead < 0 ? (late ? 2 : 1) : lead > 0 ? -1 : 0;
}

struct Choice {
    Action action;
    Point target;
    int score;
};

// The engine commits this distance modifier only after both sides choose.
inline int shotRangeBonus(int gap, int reach, bool longShot)
{
    if (reach <= 0) return 0;
    int percent = gap * 100 / reach;
    if (gap <= reach) return (75 - percent) * 4 / 5;
    if (longShot) return gap <= 4 * reach ? -20 - (percent - 100) / 10 : -50;
    if (gap <= 3 * reach) return -percent / 5;
    if (gap <= 4 * reach) return -80 - (percent - 300) / 5;
    return 0;
}

struct SavePlan {
    int threat, tp, reserve;
    bool crowded, urgent;

    int score(int power, int cost, bool punch) const
    {
        int ratio = power * 100 / limit(threat, 1, 4096);
        int safe = urgent ? 140 : 122;
        int strength = limit(ratio, 0, safe) * 12 + limit(power, 0, threat * safe / 100) / 4;
        strength += limit(ratio - safe, 0, 40) / 5;
        int expense = cost * 2;
        if (reserve && tp >= reserve && tp - cost < reserve) expense += 48;
        expense = expense * limit(ratio - 96, 0, 24) / 24;
        if (urgent) expense /= 4;
        return strength - expense - (punch ? (crowded ? 72 : 16) : 0);
    }
};

// Coordinates are in pitch units, with positive y towards the opposing goal.
struct Pitch {
    Player team[11], opponents[11];
    Point ball;
    int goal, ownGoal, width, offside, range, tempo;
    bool counter, weakKeeper, opponentFever;
    int touches[11];
    Point runs[11], drift[11], rivalDrift[11];
    int previousHolder;
    int finishEdge, chainRunner, depthRunner;
    int wingBias, passes, wideCarry;
    int dribbleForm[11];

    void forgetPlayer(int index)
    {
        touches[index] = 0;
        dribbleForm[index] = 0;
    }

    void resetPatterns()
    {
        wingBias = passes = wideCarry = 0;
        for (int i = 0; i < 11; ++i) forgetPlayer(i);
    }

    void recordDuel(int attacker, bool won)
    {
        dribbleForm[attacker] = limit(dribbleForm[attacker] + (won ? 2 : -3), 0, 6);
    }

    void observeAttack(int holder, bool reception, bool linked)
    {
        if (reception) {
            recordTouch(holder);
            passes = linked ? limit(passes + 1, 0, 5) : 0;
            wideCarry = 0;
            for (int i = 0; i < 11; ++i) {
                if (i != holder && !touches[i] && dribbleForm[i]) --dribbleForm[i];
            }
        }
        int side = ball.y < 46 && magnitude(ball.x) >= 72 ? (ball.x < 0 ? -1 : 1) : 0;
        if (side && !wideCarry) {
            wingBias = limit(wingBias + side * 2, -6, 6);
            wideCarry = side;
        } else if (reception && !side) {
            wingBias -= limit(wingBias, -1, 1);
        }
    }

    bool contain(int holder) const
    {
        return dribbleForm[holder] >= 4 && ball.y > ownGoal + 86 && tempo < 2;
    }

    static Point forecast(Point before, Point now, Point prior, bool reset)
    {
        Point step = {0, 0};
        if (!reset && distance(before, now) <= 10) {
            step.x = limit((prior.x * 3 + (now.x - before.x) * 8) / 4, -16, 16);
            step.y = limit((prior.y * 3 + (now.y - before.y) * 8) / 4, -16, 16);
        }
        return step;
    }

    int space(Point target) const
    {
        int nearest = 96;
        for (int i = 0; i < 11; ++i) {
            if (!opponents[i].available) continue;
            int d = distance(target, opponents[i].pos);
            if (d < nearest) nearest = d;
        }
        return nearest;
    }

    int obstacles(Point target, int radius) const
    {
        int count = 0;
        for (int i = 0; i < 11; ++i) {
            const Player &p = opponents[i];
            if (p.role != Keeper && p.available && inLane(ball, target, p.pos, radius)) ++count;
        }
        return count;
    }

    Point inside(Point p) const
    {
        p.x = limit(p.x, -width, width);
        p.y = limit(p.y, ownGoal + 12, goal - 12);
        return p;
    }

    int supportSpace(int index, Point target) const
    {
        int gap = distance(ball, target);
        for (int i = 0; i < 11; ++i) {
            if (i == index || !team[i].available) continue;
            int d = distance(team[i].pos, target);
            if (d < gap) gap = d;
        }
        return limit(gap, 0, 56) + limit(space(target), 0, 40);
    }

    Point onside(Point p) const
    {
        if (p.y > offside - 9) p.y = offside - 9;
        return inside(p);
    }

    Point guardGoal(int holder, int post, bool longShot) const
    {
        Point shooter = {ball.x + rivalDrift[holder].x / 2, ball.y + rivalDrift[holder].y / 2};
        int gap = limit(shooter.y - ownGoal, 1, goal - ownGoal);
        int widthToBall = magnitude(shooter.x);
        Point center = {0, ownGoal};
        bool covered = false, cutback = false;
        for (int i = 0; i < 11; ++i) {
            const Player &back = team[i];
            if (back.available && back.role != Keeper && inLane(shooter, center, back.pos, 18))
                covered = true;
            const Player &runner = opponents[i];
            if (i == holder || !runner.available || runner.role == Keeper) continue;
            Point next = {runner.pos.x + rivalDrift[i].x, runner.pos.y + rivalDrift[i].y};
            if (magnitude(next.x) < post && next.y < ownGoal + 74 && distance(next, shooter) < range)
                cutback = true;
        }
        int depth = longShot ? 9 : 16;
        if (gap < range) {
            depth = limit(14 + (range - gap) / 6, 14, 26);
            if (!covered && !cutback && widthToBall < post && gap < 94)
                depth += limit((94 - gap) / 2, 0, 16);
            if (covered || cutback) depth -= 5;
        }
        depth = limit(depth, 6, limit(gap / 2, 6, 38));
        Point left = {-post, ownGoal}, right = {post, ownGoal};
        int toLeft = distance(shooter, left), toRight = distance(shooter, right);
        int bisector = post * (toLeft - toRight) / (toLeft + toRight);
        int offset = bisector + (shooter.x - bisector) * depth / gap;
        if (cutback && widthToBall > post) offset = offset * 3 / 4;
        int edge = cutback ? post * 3 / 4 : post - 3;
        Point target = {limit(offset, -edge, edge), ownGoal + depth};
        return target;
    }

    void arrangeOutlets(int keeper, const Point homes[])
    {
        chainRunner = depthRunner = -1;
        for (int i = 0; i < 11; ++i) {
            runs[i] = team[i].pos;
            if (i == keeper || !team[i].available) continue;
            Point home = homes[i];
            if (team[i].role == Defender)
                home.y = limit(home.y, ownGoal + 68, ownGoal + 108);
            else if (team[i].role == Midfielder)
                home.y = limit(home.y, ownGoal + 118, ownGoal + 166);
            runs[i] = onside(home);
        }
        int reserved = -1;
        for (int side = -1; side <= 1; side += 2) {
            Point best = ball;
            int score = -10000;
            for (int step = 0; step < 4; ++step) {
                Point target = {ball.x / 2 + side * (52 + 15 * step), ball.y + 90 - 13 * step};
                target = onside(target);
                if (distance(ball, target) > range || target.y < ownGoal + 60) continue;
                int value = limit(space(target), 0, 64) - laneRisk(ball, target, true) + (target.y - ball.y) / 4;
                if (value > score) {
                    score = value;
                    best = target;
                }
            }
            if (score == -10000) continue;
            int runner = -1, cost = 136;
            for (int i = 0; i < 11; ++i) {
                const Player &p = team[i];
                if (i == keeper || i == reserved || !p.available ||
                    (p.role != Defender && p.role != Midfielder)) continue;
                int travel = distance(p.pos, best) + (p.tired ? 20 : 0);
                if (travel < cost) {
                    runner = i;
                    cost = travel;
                }
            }
            if (runner >= 0) {
                runs[runner] = best;
                reserved = runner;
            }
        }
    }

    int keeperOutlet(int keeper, Point &target) const
    {
        int best = -1, bestScore = -10000;
        for (int i = 0; i < 11; ++i) {
            const Player &p = team[i];
            if (i == keeper || p.role == Keeper || !p.available || p.pos.y > offside) continue;
            Point lead = {p.pos.x + drift[i].x / 2, p.pos.y + drift[i].y / 2};
            for (int step = 0; step < 2; ++step) {
                Point to = step ? p.pos : lead;
                int gain = to.y - ball.y;
                int length = distance(ball, to);
                if (gain < 18 || length < 48 || length > range || magnitude(to.x) > width || to.y > offside)
                    continue;
                bool central = magnitude(to.x) < 48 && to.y < ownGoal + 112;
                int risk = laneRisk(ball, to, true);
                int room = space(to);
                if (risk >= 54 || room < (central ? 40 : 26)) continue;
                for (int j = 0; j < 11; ++j) {
                    if (!opponents[j].available) continue;
                    Point next = {opponents[j].pos.x + rivalDrift[j].x, opponents[j].pos.y + rivalDrift[j].y};
                    int gap = distance(to, next);
                    if (gap < room) room = gap;
                }
                if (room < (central ? 36 : 22)) continue;
                int score = limit(room, 0, 64) + gain * (3 + tempo) / 6 - risk * 2;
                score += continuation(keeper, i, to) + (step ? 0 : 4);
                score -= (p.tired ? 12 : 0) + (central ? 24 : 0);
                if (score > bestScore) {
                    best = i;
                    bestScore = score;
                    target = to;
                }
                if (!drift[i].x && !drift[i].y) break;
            }
        }
        return best;
    }

    Point support(int index, Point home) const
    {
        const Player &p = team[index];
        int side = home.x < 0 || (home.x == 0 && ball.x > 0) ? -1 : 1;
        Point target = home;
        if (p.role == Forward) {
            int depth = limit(home.y - ball.y, 64, 100);
            target.y = ball.y + depth + tempo * 10 + (counter ? 22 : 0);
            target.x = (home.x * 4 + ball.x) / 5;
            if (goal - ball.y < 112) {
                target.x = limit(target.x, -78, 78);
                if (side * ball.x < 0) target.y = goal - 38;
            }
        } else if (p.role == Midfielder) {
            target.x = (home.x * 3 + ball.x) / 4;
            target.y = ball.y + (side * ball.x > 0 ? -36 : 48) + 12 * tempo + (counter ? 24 : 0);
        } else {
            target.x += ball.x / 6;
            target.y += 14 * tempo;
            if (target.y > ball.y - 54) target.y = ball.y - 54;
            if (ball.y < 0 && target.y < ball.y - 90) target.y = ball.y - 90;
            return onside(target);
        }
        target = onside(target);
        Point best = target;
        int score = supportSpace(index, target);
        for (int direction = -1; direction <= 1; direction += 2) {
            Point run = {target.x + direction * 48, target.y};
            if (magnitude(run.x) > width || side * run.x < -12) continue;
            int room = supportSpace(index, run) - 10;
            if (room > score) {
                best = run;
                score = room;
            }
        }
        return best;
    }

    int runCost(int slot, Point target, bool through) const
    {
        const Player &p = team[slot];
        int cost = distance(p.pos, target) + (p.tired ? 16 : 0);
        if (p.role == Defender) cost += through ? 96 : 48;
        if (through && p.role == Forward) cost -= 18;
        if (!through && p.role == Midfielder) cost -= 18;
        if (slot == previousHolder && target.y > ball.y) cost -= 12;
        return cost;
    }

    int assignRun(int holder, int reserved, Point target, bool through)
    {
        int best = -1, bestCost = 132;
        for (int i = 0; i < 11; ++i) {
            const Player &p = team[i];
            if (i == holder || i == reserved || !p.available || p.role == Keeper) continue;
            int cost = runCost(i, target, through);
            if (cost < bestCost) {
                bestCost = cost;
                best = i;
            }
        }
        if (best >= 0) runs[best] = target;
        return best;
    }

    int stageChain(int holder)
    {
        int gap = goal - ball.y;
        if (gap >= 180 || gap <= 60) return -1;
        int runner = -1, bestScore = -10000;
        Point best = ball;
        for (int i = 0; i < 11; ++i) {
            const Player &p = team[i];
            if (!p.chain || !p.available || i == holder || p.role == Keeper || p.pos.y > offside) continue;
            for (int depth = 32; depth <= 92; depth += 20) {
                int y = limit(goal - depth, ownGoal, offside - 9);
                if (y < ball.y + 30 || y < p.pos.y - 24) continue;
                Point target = {ball.x * (goal - y) / gap, y};
                int cost = distance(p.pos, target);
                if (cost > 88 || space(target) < 25 || obstacles(target, 12)) continue;
                int score = p.kick / 4 + space(target) / 3 - cost - (p.tired ? 18 : 0);
                if (score > bestScore) {
                    bestScore = score;
                    runner = i;
                    best = target;
                }
            }
        }
        if (runner >= 0) runs[runner] = best;
        return runner;
    }

    int attackChannel(int holder, int outlet, Point link)
    {
        int runner = -1, bestScore = -10000;
        Point best = ball;
        for (int side = -2; side <= 2; ++side) {
            Point target = {ball.x / 2 + side * 44, ball.y + (counter ? 110 : 90)};
            target = onside(target);
            int length = distance(ball, target);
            if (distance(link, target) < 44 || length < 54 || length > range || target.y < ball.y + 24) continue;
            int value = limit(space(target), 0, 64) - laneRisk(ball, target) / 2 - magnitude(target.x) / 3;
            for (int i = 0; i < 11; ++i) {
                const Player &p = team[i];
                if (!p.available || (p.role != Forward && p.role != Midfielder) || i == holder || i == outlet) continue;
                int cost = runCost(i, target, true);
                if (cost > 128) continue;
                int score = value - cost / 2 + p.kick / 6;
                if (score > bestScore) {
                    bestScore = score;
                    runner = i;
                    best = target;
                }
            }
        }
        if (runner >= 0) runs[runner] = best;
        return runner;
    }

    void arrange(int holder, const Point homes[])
    {
        for (int i = 0; i < 11; ++i) {
            runs[i] = team[i].pos;
            if (team[i].available && i != holder && team[i].role != Keeper)
                runs[i] = support(i, homes[i]);
        }
        int runner = stageChain(holder);
        chainRunner = runner;
        depthRunner = -1;
        int side = ball.x > 0 ? -1 : 1;
        int best = -10000;
        Point link = ball;
        bool crossing = goal - ball.y < 92 && magnitude(ball.x) > 54;
        for (int i = 0; i < 6; ++i) {
            int dx = i < 2 ? 60 : i < 4 ? 26 : 82;
            int dy = i < 2 ? 52 : i < 4 ? 80 : 20;
            Point target = {ball.x + (i % 2 ? -side : side) * dx, ball.y + dy};
            if (crossing) {
                target.x = (i / 2 - 1) * 30;
                target.y = goal - (i % 2 ? 64 : 34);
            }
            target = onside(target);
            int length = distance(ball, target);
            if (length > range || length < 48 || (runner >= 0 && distance(target, runs[runner]) < 44)) continue;
            int score = limit(space(target), 0, 56) - obstacles(target, 13) * 50 -
                        magnitude(target.x) / 4 + (target.y - ball.y) / 3;
            if (score > best) {
                best = score;
                link = target;
            }
        }
        int outlet = best > -10000 ? assignRun(holder, runner, link, false) : -1;
        if (runner < 0 && goal - ball.y > 64) {
            runner = attackChannel(holder, outlet, link);
            depthRunner = runner;
        }
        for (int i = 0; i < 11; ++i) {
            if (i == holder || i == outlet || i == runner || !team[i].available ||
                team[i].role == Keeper || team[i].role == Defender) continue;
            Point target = runs[i];
            for (int j = 0; j < 11; ++j) {
                if (j == i || (j >= i && j != runner && j != outlet && j != holder)) continue;
                if (!team[j].available || distance(target, runs[j]) >= 40) continue;
                int away = target.x < runs[j].x ? -1 : 1;
                if (magnitude(target.x + away * 44) <= width) target.x += away * 44;
                else target.y -= 44;
            }
            runs[i] = onside(target);
        }
    }

    Point chasePoint(int holder) const
    {
        Point step = rivalDrift[holder];
        Point target = {ball.x + step.x * 3 / 4, ball.y + step.y * 3 / 4};
        if (contain(holder)) {
            target.x -= limit(ball.x / 5, -14, 14);
            target.y = ball.y - 20 + limit(step.y / 2, -8, 0);
        }
        return inside(target);
    }

    Point coverPoint() const
    {
        if (magnitude(ball.x) > 80 && ball.y < ownGoal + 65) {
            Point target = {limit(ball.x / 3, -44, 44), ownGoal + 38};
            return inside(target);
        }
        int depth = limit((ball.y - ownGoal) * 2 / 3, 18, 90);
        int gap = ball.y - ownGoal;
        Point target = {gap > 18 ? ball.x * depth / gap : ball.x, ownGoal + depth};
        return inside(target);
    }

    Point markPoint(int index) const
    {
        const Player &runner = opponents[index];
        Point target = {runner.pos.x + rivalDrift[index].x, runner.pos.y + rivalDrift[index].y};
        int gap = target.y - ownGoal;
        if (touches[index] >= 2 || dribbleForm[index] >= 4) {
            target.x += limit((ball.x - target.x) / 3, -9, 9);
            target.y -= 8;
            return inside(target);
        }
        if (passes >= 3 && gap >= 95 && distance(ball, target) > 52) {
            target.x += limit((ball.x - target.x) * 2 / 5, -36, 36);
            target.y += limit((ball.y - target.y) * 2 / 5, -32, 22);
            return inside(target);
        }
        int reach = gap < 100 ? 12 : 22;
        target.x += limit((ball.x - target.x) / 3, -reach, reach);
        target.y += limit((ball.y - target.y) / 3, -18, gap < 110 ? 0 : 18) - 7;
        return inside(target);
    }

    void recordTouch(int holder)
    {
        for (int i = 0; i < 11; ++i)
            touches[i] = limit(touches[i] + (i == holder ? 2 : -1), 0, 5);
    }

    int threatScore(int index) const
    {
        const Player &p = opponents[index];
        Point net = {0, ownGoal};
        Point future = {p.pos.x + rivalDrift[index].x, p.pos.y + rivalDrift[index].y};
        int nearGoal = distance(future, net);
        int route = distance(future, ball);
        int threat = p.kick / 2 - nearGoal - route / 4 + touches[index] * 12;
        if (touches[index] >= 2) threat += 18;
        if (dribbleForm[index] >= 4) threat += 22;
        if (passes >= 3 && route <= range && route >= 32) threat += 14;
        if (p.role == Forward) threat += 38;
        if (nearGoal < 96) threat += 45;
        if (future.y < ball.y) threat += limit((160 - route) / 2, 0, 24);
        if (future.y < p.pos.y - 5) threat += 24;
        if (magnitude(ball.x) > 60 && ball.y < ownGoal + 96 && magnitude(future.x) < 48)
            threat += 36;
        return threat;
    }

    int markerCost(int slot, int holder, int job, Point target, const int previous[]) const
    {
        const Player &p = team[slot];
        int cost = distance(p.pos, target);
        if (p.tired) cost += 14;
        if (previous && previous[slot] == job) cost -= 12;
        if (job == holder) {
            if (p.role == Defender && ball.y > 0) cost += 58;
            if (p.pos.y > ball.y + 18 && rivalDrift[holder].y < -4) cost += 15;
            if (contain(holder)) {
                if (p.pos.y > ball.y) cost += 28;
                cost -= limit((p.guard - 60) / 2, -8, 28);
            } else if (distance(p.pos, ball) < 20) cost -= 28;
        } else {
            if (p.role == Forward) cost += 72;
            if (p.pos.y > target.y + 32) cost += 14;
            if (job == CoverGoal && p.role == Defender) cost -= 12;
            if (job >= 0 && p.role == Defender && target.y > 0) cost += 60;
        }
        return cost - limit((p.guard - 60) / 4, -8, 10);
    }

    bool canMark(int slot) const
    {
        return team[slot].available && team[slot].role != Keeper;
    }

    Point wingPoint() const
    {
        int side = wingBias < 0 ? -1 : 1;
        Point target = {side * limit(ball.x * side - 26, 74, 118),
                        limit(ball.y - 48, ownGoal + 34, 6)};
        return inside(target);
    }

    void screenWing(int holder, int assignments[], const int previous[]) const
    {
        if (magnitude(wingBias) < 3 || ball.y > 55 || (wingBias < 0 ? ball.x > 26 : ball.x < -26)) return;
        Point wing = wingPoint();
        int helper = -1, best = 130;
        for (int i = 0; i < 11; ++i) {
            if (!canMark(i)) continue;
            if (assignments[i] != Unmarked) {
                if (distance(defenseTarget(assignments[i], holder, team[i].pos, team[i].role), wing) < 30)
                    return;
                continue;
            }
            const Player &p = team[i];
            if (p.role == Forward || (p.role == Defender && magnitude(p.pos.x) < 46)) continue;
            int cost = markerCost(i, holder, ScreenWing, wing, previous);
            if (cost < best) {
                best = cost;
                helper = i;
            }
        }
        if (helper >= 0) assignments[helper] = ScreenWing;
    }

    void organizePress(int holder, int assignments[], const int previous[], bool danger) const
    {
        int best = 10000, press = -1, cover = -1;
        Point chase = chasePoint(holder);
        Point block = coverPoint();
        int costs[11];
        if (danger) {
            for (int i = 0; i < 11; ++i)
                costs[i] = canMark(i) ? markerCost(i, holder, CoverGoal, block, previous) : 10000;
        }
        for (int i = 0; i < 11; ++i) {
            if (!canMark(i)) continue;
            int price = markerCost(i, holder, holder, chase, previous) * 2;
            int partner = -1;
            if (danger) {
                int cost = 180;
                for (int j = 0; j < 11; ++j) {
                    if (j == i || costs[j] >= cost) continue;
                    partner = j;
                    cost = costs[j];
                }
                price += cost;
            }
            if (price < best) {
                best = price;
                press = i;
                cover = partner;
            }
        }
        if (press >= 0) assignments[press] = holder;
        if (cover >= 0) assignments[cover] = CoverGoal;
    }

    void defend(int holder, int assignments[], const int previous[] = 0) const
    {
        int threat[11];
        for (int i = 0; i < 11; ++i) {
            assignments[i] = Unmarked;
            const Player &p = opponents[i];
            threat[i] = i == holder || p.role == Keeper || !p.available ? -10000 : threatScore(i);
        }
        Point net = {0, ownGoal};
        bool danger = distance(ball, net) < 152 || ball.y < ownGoal + 88 || (contain(holder) && ball.y < 36);
        organizePress(holder, assignments, previous, danger);
        int count = danger || tempo == 2 || passes >= 3 ? 4 : 3;
        for (int n = 0; n < 10 && count; ++n) {
            int next = -1;
            for (int j = 0; j < 11; ++j) {
                if (threat[j] > -10000 && (next < 0 || threat[j] > threat[next])) next = j;
            }
            if (next < 0) break;
            threat[next] = -10000;
            Point target = markPoint(next);
            if (danger && target.y > ball.y + 100 && target.y > 0) continue;
            int reach = target.y < ownGoal + 100 ? 184 : 140 + tempo * 12;
            int marker = -1;
            for (int i = 0; i < 11; ++i) {
                if (!canMark(i) || assignments[i] != Unmarked) continue;
                int cost = markerCost(i, holder, next, target, previous);
                if (cost < reach) {
                    marker = i;
                    reach = cost;
                }
            }
            if (marker >= 0) {
                assignments[marker] = next;
                --count;
            }
        }
        screenWing(holder, assignments, previous);
    }

    Point defenseTarget(int mark, int holder, Point home, int role) const
    {
        if (mark == holder) return chasePoint(holder);
        if (mark == CoverGoal) return coverPoint();
        if (mark == ScreenWing) return wingPoint();
        if (mark >= 0) return markPoint(mark);
        home.y += tempo * 18;
        if (role == Defender) {
            int line = ball.y - 60 + tempo * 9;
            if (home.y > line) home.y = line;
            home.y = limit(home.y, ownGoal + 26, ownGoal + (goal - ownGoal) / 2 - 18);
            home.x = (home.x * 3 + limit(ball.x, -92, 92)) / 4;
        } else if (role == Midfielder) {
            home.x = (home.x * 2 + ball.x) / 3;
            home.y = (home.y + ball.y - 34) / 2;
            if (ball.y < 0 && home.y > ball.y + 16) home.y = ball.y + 16;
        } else {
            home.x = (home.x * 3 + ball.x) / 4;
            if (home.y > ball.y + 132) home.y = ball.y + 132;
        }
        return inside(home);
    }

    int laneRisk(Point from, Point target, bool keeperRelease = false) const
    {
        int risk = 0;
        for (int i = 0; i < 11; ++i) {
            const Player &p = opponents[i];
            if (!p.available || p.role == Keeper) continue;
            Point next = {p.pos.x + rivalDrift[i].x, p.pos.y + rivalDrift[i].y};
            // Inside the protected keeper's release radius, test the angle to each exit.
            if (keeperRelease && distance(from, p.pos) < 13) {
                int dx = target.x - from.x, dy = target.y - from.y;
                int x = p.pos.x - from.x, y = p.pos.y - from.y;
                int along = dx * x + dy * y;
                int across = magnitude(dx * y - dy * x);
                if (along > across * 2) return 100;
                if (distance(from, next) >= 13 && inLane(from, target, next, 12)) return 100;
                if (along > 0) risk += along > across ? 32 : 12;
                continue;
            }
            if (inLane(from, target, p.pos, 13)) return 100;
            if (inLane(from, target, next, 12)) risk += 54;
            else if (inLane(from, target, p.pos, p.tired ? 16 : 21)) risk += 12;
        }
        return risk;
    }

    int continuation(int holder, int receiver, Point from) const
    {
        int best = 0;
        for (int i = 0; i < 11; ++i) {
            const Player &p = team[i];
            if (i == holder || i == receiver || !p.available || p.role == Keeper ||
                p.pos.y <= from.y + 18 || p.pos.y > offside) continue;
            int length = distance(from, p.pos);
            if (length > range || length < 40) continue;
            int value = (p.pos.y - from.y) / 5 + (p.role == Forward ? 6 : 0);
            if (value > best && space(p.pos) >= 24 && laneRisk(from, p.pos) < 30) best = value;
        }
        return limit(best, 0, 22);
    }

    int takeOn(int holder, Point path, int dribble) const
    {
        if (team[holder].tired || opponentFever || team[holder].role == Defender || ball.y < ownGoal + 88) return 0;
        int edge = 0;
        for (int i = 0; i < 11; ++i) {
            const Player &p = opponents[i];
            if (!p.available || p.role == Keeper || !inLane(ball, path, p.pos, 17)) continue;
            if (edge || !p.guard || dribble < p.guard + (p.tired ? 8 : 22)) return 0;
            edge = limit(dribble - p.guard + (p.tired ? 18 : 0), 0, 56);
        }
        return edge;
    }

    bool readyChain(int holder) const
    {
        Point net = {0, goal};
        for (int i = 0; i < 11; ++i) {
            const Player &p = team[i];
            if (i == holder || !p.available || !p.chain || p.pos.y > offside ||
                p.pos.y < ball.y + 20 || !inLane(ball, net, p.pos, 21)) continue;
            if (!obstacles(p.pos, 13)) return true;
        }
        return false;
    }

    int shotValue(int holder, int blocks, bool chain) const
    {
        Point net = {0, goal};
        int length = distance(ball, net);
        int angle = magnitude(ball.x);
        int depth = goal - ball.y;
        int score = 114 + team[holder].kick / 4 - length / 2 - angle / 4 + tempo * 12;
        if (depth < 18 && angle > 46) score -= 56;
        if (angle > depth && angle > 66) score -= 32;
        if (!blocks && length <= 116 && angle <= 62) {
            score += length < 64 ? 60 : 28;
            if (space(ball) < 28) score += 12;
            if (laneRisk(ball, net) >= 50) score -= 20;
        }
        score += chain ? 44 + limit(finishEdge, -10, 30) : finishEdge;
        if (weakKeeper) score += 38;
        return score - 44 * blocks;
    }

    Choice carry(int holder, int dribble) const
    {
        int pressure = space(ball);
        int bestScore = -10000;
        Point best = ball;
        int advantage = 0;
        for (int side = -2; side <= 2; ++side) {
            Point path = {ball.x + side * 28 - ball.x / 8, ball.y + 56 - magnitude(side) * 14};
            path = inside(path);
            if (distance(path, ball) < 16) continue;
            int risk = laneRisk(ball, path);
            int duel = risk >= 100 ? takeOn(holder, path, dribble) : 0;
            int score = (path.y - ball.y) / 2 + (magnitude(ball.x) - magnitude(path.x)) / 3 +
                        limit(space(path), 0, 54) / 2 - limit(risk, 0, 44);
            if (duel) score += 34 + duel / 2;
            if (score > bestScore) {
                advantage = duel;
                best = path;
                bestScore = score;
            }
        }
        int value = 32 + limit(bestScore / 2, -16, 26);
        if (pressure < 32) value -= advantage ? 14 : 32;
        value += advantage / 2;
        if (team[holder].tired) value -= 8;
        for (int i = 0; i < 11; ++i) {
            const Player &rival = opponents[i];
            if (!rival.available || distance(rival.pos, ball) >= 44) continue;
            if (rival.guard > dribble || (!advantage && inLane(ball, best, rival.pos, 18))) value -= 14;
        }
        Choice result = {Carry, best, value};
        return result;
    }

    int passValue(int holder, int receiver, Point target, int pressure, int variation) const
    {
        const Player &p = team[receiver];
        bool danger = pressure < 32;
        int length = distance(ball, target);
        if (length < (danger ? 26 : 48) || length > range) return -10000;
        int gain = target.y - ball.y;
        int central = magnitude(ball.x) - magnitude(target.x);
        bool cutback = goal - ball.y < 92 && goal - target.y < 100 && central > 36;
        if (gain < -16 && !danger && !opponentFever && tempo >= 0 && !cutback) return -10000;
        int lead = distance(p.pos, target);
        int room = space(target);
        if (room < 18 || room <= lead + 6) return -10000;
        int risk = laneRisk(ball, target);
        if (risk >= 100) return -10000;
        int score = limit(room, 0, 62) / 2 + gain * (counter ? 3 : 2) / 4 - risk;
        if (tempo < 0 || opponentFever) score += limit(room - 32, -12, 18);
        if (tempo > 0 && gain > 24) score += tempo * 6;
        if (p.role == Forward) score += 12 + p.kick / 8;
        if (p.tired) score -= 10;
        if (receiver == depthRunner && gain > 36 && risk < 30 && room > 28) score += 12;
        if (receiver == chainRunner && readyChain(holder)) score -= 24;
        if (goal - target.y < 96 && magnitude(target.x) < 56 && gain > 12 && risk < 30)
            score += 10 + limit((p.kick - team[holder].kick) / 2, 0, 15);
        if (danger || opponentFever || tempo < 0) score += 14;
        if (length < 64) score -= (64 - length) / 2;
        if (gain < 0 && !danger && !cutback) score -= 12;
        if (receiver == previousHolder && gain < 22 && !cutback) score -= 28;
        if (cutback) score += 32 + central / 3;
        else score += limit(central / 5, -10, 10);
        if (lead) score -= lead / 4;
        if (gain < 50 && !cutback) score += continuation(holder, receiver, target);
        if (gain < -32 && target.y < ownGoal + 70) score -= 28;
        return score + (variation + receiver) % 4;
    }

    Choice attack(int holder, int dribble, int variation, bool canShoot = true) const
    {
        Choice best = carry(holder, dribble);
        int pressure = space(ball);
        for (int i = 0; i < 11; ++i) {
            const Player &p = team[i];
            if (i == holder || !p.available || p.role == Keeper || p.pos.y > offside) continue;
            for (int lead = 0; lead < 2; ++lead) {
                Point target = p.pos;
                if (lead) {
                    if (p.role == Defender || p.pos.y < ball.y + 10) continue;
                    target.x += limit(drift[i].x, -12, 12);
                    target.y += (counter ? 26 : 16) + limit(drift[i].y / 2, -8, 6);
                    if (i == depthRunner && drift[i].y > 0 && p.pos.y >= offside - 38) {
                        target.x += limit(runs[i].x - target.x, -8, 8);
                        target.y += 10;
                    }
                    target = inside(target);
                }
                int score = passValue(holder, i, target, pressure, variation);
                if (score > best.score) {
                    best.action = Pass;
                    best.target = target;
                    best.score = score;
                }
            }
        }
        if (!canShoot) return best;
        Point net = {0, goal};
        int blocks = obstacles(net, 18);
        bool chain = readyChain(holder);
        int shot = shotValue(holder, blocks, chain);
        if (shot > best.score && (blocks < 2 || tempo == 2)) {
            best.action = Shoot;
            best.target = net;
            best.score = shot;
        } else if (!chain && chainRunner > 0 && team[chainRunner].available &&
                   distance(team[chainRunner].pos, runs[chainRunner]) < 36 &&
                   team[chainRunner].pos.y > ball.y + 42 && pressure > 40 &&
                   !blocks && finishEdge < 0 && shot + 40 > best.score) {
            Point step = {ball.x * 4 / 5, ball.y + 20};
            if (space(step) > 26 && !obstacles(step, 16)) {
                best.action = Carry;
                best.target = inside(step);
                best.score = shot + 40;
            }
        }
        return best;
    }
};

inline int substitutionValue(int tp, int maxTp, int stamina, int maxStamina, int roleStat)
{
    return (maxTp ? tp * 60 / maxTp : 0) + (maxStamina ? stamina * 40 / maxStamina : 0) + roleStat / 3;
}

struct DuelEstimate {
    int power;
    int priority;

    bool strongerThan(DuelEstimate other) const
    {
        if (priority != other.priority) return priority > other.priority;
        return power > other.power;
    }

    int advantage(DuelEstimate rival, bool fieldDuel) const
    {
        if (priority != rival.priority) return priority > rival.priority ? 1000 : 0;
        int own = limit(power, 1, 1200);
        int other = limit(rival.power, 1, 1200);
        if (!fieldDuel) return limit(500 + (own - other) * 2000 / other, 0, 1000);
        // Scale both cubes by the same factor before computing the odds.
        int high = own > other ? own : other;
        int ratio = (own > other ? other : own) * 100 / high;
        int cube = ratio * ratio * ratio;
        int upset = cube * 1000 / (1000000 + cube);
        return own > other ? 1000 - upset : upset;
    }

    int score(DuelEstimate rival, bool fieldDuel, int cost, int tp, bool urgent) const
    {
        int odds = advantage(rival, fieldDuel);
        int reserve = tp > 0 ? limit(cost * 100 / tp, 0, 100) : 0;
        int expense = cost / 2 + reserve / 2 + (reserve > 50 ? 26 : 0);
        if (urgent || odds < 350) expense /= 4;
        return odds - expense + limit(power - rival.power, -120, 120) / 10;
    }
};

}
