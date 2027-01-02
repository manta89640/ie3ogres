#pragma once

namespace EliteTactics {

enum Role { Keeper = 1, Defender = 2, Midfielder = 3, Forward = 4 };
enum Assignment { CoverGoal = -2, Unmarked = -1 };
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

// Coordinates are in pitch units, with positive y towards the opposing goal.
struct Pitch {
    Player team[11], opponents[11];
    Point ball;
    int goal, ownGoal, width, offside, range, tempo;
    bool counter, weakKeeper, opponentFever;
    int touches[11];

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

    Point support(int index, Point home) const
    {
        const Player &p = team[index];
        int side = home.x < 0 || (home.x == 0 && ball.x > 0) ? -1 : 1;
        Point target = home;
        if (p.role == Forward) {
            target.y = ball.y + 84 + tempo * 12 + (counter ? 44 : 0);
            if (target.y < home.y) target.y = home.y;
            target.x = (home.x * 4 + ball.x) / 5;
        } else if (p.role == Midfielder) {
            bool nearWing = side * ball.x > 0;
            target.x = (home.x * 3 + ball.x) / 4;
            target.y = ball.y + (nearWing ? -48 : 48) + 14 * tempo + (counter ? 32 : 0);
        } else {
            target.x += ball.x / 6;
            target.y += 14 * tempo;
            if (target.y > ball.y - 54) target.y = ball.y - 54;
        }
        if (target.y > offside - 9) target.y = offside - 9;
        target = inside(target);
        if (p.role == Defender) return target;
        if (p.chain && ball.y > goal - 180 && target.y > ball.y + 36) {
            int gap = goal - ball.y;
            int lane = gap > 0 ? ball.x * (goal - target.y) / gap : 0;
            Point link = {lane, target.y};
            if (magnitude(link.x - p.pos.x) < 72 && space(link) > 24 && supportSpace(index, link) >= 72)
                return link;
        }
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

    Point coverPoint() const
    {
        Point target = {ball.x * 2 / 3, ownGoal + (ball.y - ownGoal) * 2 / 3};
        return inside(target);
    }

    int nearestMarker(Point target, const int assignments[], int maxDist, bool press) const
    {
        int best = -1;
        for (int i = 0; i < 11; ++i) {
            const Player &p = team[i];
            if (!p.available || p.role == Keeper || assignments[i] != Unmarked) continue;
            int cost = distance(p.pos, target) + (p.tired ? 14 : 0);
            if (press && p.role == Defender && ball.y > 0) cost += 64;
            if (!press && p.role == Forward) cost += 80;
            if (cost < maxDist) {
                best = i;
                maxDist = cost;
            }
        }
        return best;
    }

    void defend(int holder, int assignments[]) const
    {
        int threat[11];
        for (int i = 0; i < 11; ++i) {
            assignments[i] = Unmarked;
            const Player &p = opponents[i];
            threat[i] = (i == holder || p.role == Keeper || !p.available) ? -10000 :
                p.kick / 2 - p.pos.y - magnitude(p.pos.x) / 2 - distance(p.pos, ball) / 3 +
                touches[i] * 14 + (p.role == Forward ? 55 : 0);
        }
        int press = nearestMarker(ball, assignments, 2000, true);
        if (press >= 0) assignments[press] = holder;
        Point net = {0, ownGoal};
        if (distance(ball, net) < 152) {
            int cover = nearestMarker(coverPoint(), assignments, 116, false);
            if (cover >= 0) assignments[cover] = CoverGoal;
        }
        for (int n = 0; n < (tempo == 2 ? 4 : 3); ++n) {
            int danger = -1;
            for (int j = 0; j < 11; ++j) {
                if (threat[j] > -10000 && (danger < 0 || threat[j] > threat[danger])) danger = j;
            }
            if (danger < 0) break;
            threat[danger] = -10000;
            int marker = nearestMarker(opponents[danger].pos, assignments, 148 + tempo * 12, false);
            if (marker >= 0) assignments[marker] = danger;
        }
    }

    Point defenseTarget(int mark, int holder, Point home, int role) const
    {
        if (mark == holder) return ball;
        if (mark == CoverGoal) return coverPoint();
        if (mark >= 0) {
            Point target = opponents[mark].pos;
            target.x += limit((ball.x - target.x) / 3, -22, 22);
            int step = limit((ball.y - target.y) / 3, -18, 18);
            if (target.y < ownGoal + 110 && step > 0) step = 0;
            target.y += step - 7;
            return inside(target);
        }
        home.x = (home.x * 3 + ball.x) / 4;
        home.y += tempo * 18;
        if (role == Defender) {
            int line = ball.y - 60 + tempo * 9;
            if (home.y > line) home.y = line;
        } else if (role == Midfielder) {
            home.y = (home.y + ball.y - 34) / 2;
        }
        return inside(home);
    }

    Choice attack(int holder, int dribble, int variation, bool canShoot = true) const
    {
        const Player &p = team[holder];
        int pressure = space(ball);
        bool danger = pressure < 32;
        int forward = limit(goal - ball.y - 12, 0, 56);
        Point run = {ball.x - limit(ball.x / 3, -24, 24), ball.y + forward};
        int bestRun = -1000;
        for (int side = -1; side <= 1; ++side) {
            Point path = {ball.x + side * 36 - ball.x / 8, ball.y + forward - magnitude(side) * 12};
            path = inside(path);
            int quality = limit(space(path), 0, 52) - obstacles(path, 17) * 36 -
                          magnitude(path.x) / 4 + path.y - ball.y;
            if (quality > bestRun) {
                bestRun = quality;
                run = path;
            }
        }
        int carry = (danger ? 2 : 40) + limit(bestRun / 4, -10, 18);
        for (int i = 0; i < 11; ++i) {
            const Player &rival = opponents[i];
            if (rival.available && rival.guard > dribble && distance(rival.pos, ball) < 48) carry -= 18;
        }
        Choice best = {Carry, run, carry};
        for (int j = 0; j < 11; ++j) {
            const Player &receiver = team[j];
            if (j == holder || !receiver.available || receiver.role == Keeper || receiver.pos.y > offside) continue;
            int progress = receiver.pos.y - ball.y;
            if (progress < -16 && !danger && !opponentFever && tempo >= 0) continue;
            for (int lead = 0; lead <= 1; ++lead) {
                Point target = receiver.pos;
                if (lead) {
                    if (progress < 10 || receiver.role == Defender) continue;
                    target.y += counter ? 26 : 16;
                    target = inside(target);
                }
                int length = distance(ball, target);
                if (length < (danger ? 26 : 48) || length > range || obstacles(target, 13)) continue;
                int room = space(target);
                if (room < 18 || (lead && distance(target, receiver.pos) + 6 >= room)) continue;
                int score = limit(room, 0, 62) / 2 + (target.y - ball.y) * (counter ? 3 : 2) / 4;
                if (tempo < 0 || opponentFever) score += limit(room - 32, -12, 18);
                if (tempo > 0 && progress > 24) score += tempo * 6;
                if (receiver.role == Forward) score += 12 + receiver.kick / 8;
                if (receiver.tired) score -= 10;
                if (progress > 0 && room > 36) {
                    for (int k = 0; k < 11; ++k) {
                        if (opponents[k].tired && distance(opponents[k].pos, target) < 70) {
                            score += 6;
                            break;
                        }
                    }
                }
                if (danger || opponentFever || tempo < 0) score += 14;
                if (length < 64) score -= (64 - length) / 2;
                if (progress < 0) score -= danger ? 0 : 12;
                if (lead) score -= 5;
                score += (variation + j) % 4;
                if (score > best.score) {
                    best.action = Pass;
                    best.target = target;
                    best.score = score;
                }
            }
        }
        Point net = {0, goal};
        int blocks = obstacles(net, 18);
        bool chain = false;
        for (int k = 0; k < 11; ++k) {
            if (k != holder && team[k].available && team[k].chain && inLane(ball, net, team[k].pos, 23))
                chain = true;
        }
        int dist = distance(ball, net);
        int shot = 114 + p.kick / 4 - dist / 2 - magnitude(ball.x) / 4 - 44 * blocks +
                   tempo * 12 + (chain ? 38 : 0) + (weakKeeper ? 28 : 0);
        if (dist < 64 && blocks == 0) shot += 60;
        if (canShoot && shot > best.score && (blocks < 2 || tempo == 2)) {
            best.action = Shoot;
            best.target = net;
            best.score = shot;
        }
        return best;
    }
};

inline int substitutionValue(int tp, int maxTp, int stamina, int maxStamina, int roleStat)
{
    return (maxTp ? tp * 60 / maxTp : 0) + (maxStamina ? stamina * 40 / maxStamina : 0) + roleStat / 3;
}

inline bool saveKeeperTp(int guard, int kick, int strikerTp, int keeperTp, int cost)
{
    return guard >= kick + 30 && strikerTp < 10 && cost * 2 > keeperTp;
}

inline int commandScore(int power, int cost, int required, int tp, bool urgent)
{
    int surplus = power - required;
    if (urgent || surplus < 0) return power * 4 - cost / 4;
    return required * 4 + 24 + limit(surplus, 0, 8) - cost / 2 - (cost * 2 > tp ? 12 : 0);
}

}
