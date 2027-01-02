#include <cassert>
#include "EliteTactics.hpp"

using namespace EliteTactics;

static Pitch pitch()
{
    Pitch p = {};
    p.goal = 310;
    p.ownGoal = -310;
    p.width = 184;
    p.offside = 240;
    p.range = 154;
    for (int i = 0; i < 11; ++i) {
        p.opponents[i].pos = {160, 235};
        p.opponents[i].role = Defender;
        p.opponents[i].available = true;
    }
    p.team[1] = {{0, 0}, Midfielder, 75, 70, true, false, false};
    return p;
}

static void testPassingAndSpacing()
{
    Pitch p = pitch();
    p.range = 128;
    p.team[2] = {{28, 6}, Forward, 90, 50, true, false, false};
    assert(p.attack(1, 70, 0).action == Carry);
    p.opponents[1].pos = {-15, 0};
    assert(p.attack(1, 70, 0).action == Pass);
    p.team[3] = {{60, 80}, Midfielder, 70, 70, true, false, false};
    for (int variation = 0; variation < 4; ++variation) {
        Choice outlet = p.attack(1, 70, variation);
        assert(outlet.action == Pass && outlet.target.x == 60);
        assert(distance(p.ball, outlet.target) > 102 && distance(p.ball, outlet.target) <= p.range);
    }
    p.opponents[2].pos = {30, 40};
    assert(p.attack(1, 70, 0).target.x == 28);
    p.opponents[1].pos = {160, 235};
    assert(p.attack(1, 70, 0).action == Carry);
    p.opponents[2].pos = {160, 235};
    p.range = 100;
    assert(p.attack(1, 70, 0).action == Carry);

    p = pitch();
    p.offside = 30;
    p.team[2] = {{0, 10}, Forward, 90, 50, true, false, false};
    Point wide = p.support(2, {0, 84});
    assert(wide.y < p.offside && distance(wide, p.ball) >= 48);
    p.offside = 180;
    p.team[3] = {{80, 84}, Forward, 70, 50, true, false, false};
    Point open = p.support(2, {100, 84});
    assert(distance(open, p.team[3].pos) >= 48 && open.x <= p.width);
    p.team[4] = {{0, -80}, Defender, 65, 80, true, false, false};
    assert(p.support(4, {0, -30}).y <= p.ball.y - 54);
}

static void testProgression()
{
    Pitch p = pitch();
    p.goal = 177;
    p.ownGoal = -173;
    p.offside = 98;
    p.range = 128;
    p.ball = p.team[1].pos = {80, -33};
    p.team[2] = {{31, -11}, Forward, 72, 58, true, false, false};
    p.team[3] = {{106, 40}, Forward, 76, 40, true, false, false};
    p.team[4] = {{-42, -45}, Midfielder, 60, 60, true, false, false};
    p.team[5] = {{152, -87}, Defender, 55, 80, true, false, false};
    p.opponents[1].pos = {95, 33};
    p.opponents[2].pos = {61, -28};
    p.opponents[3].pos = {114, -29};
    Point homes[11] = {};
    homes[2] = {1, 108};
    homes[3] = {94, 108};
    homes[4] = {-74, 0};
    homes[5] = {132, -72};
    p.arrange(1, homes);
    int outlets = 0;
    for (int i = 2; i <= 4; ++i) {
        Point target = p.runs[i];
        assert(target.y <= p.offside - 9 && magnitude(target.x) <= p.width);
        if (target.y > p.ball.y && distance(p.ball, target) <= p.range) ++outlets;
    }
    assert(outlets >= 2);
    assert(distance(p.runs[2], p.runs[3]) >= 40);
    assert(p.runs[5].y < p.ball.y);
    assert(p.runs[1].x == p.ball.x && p.runs[1].y == p.ball.y);

    p = pitch();
    p.team[2] = {{0, 100}, Forward, 80, 30, true, false, false};
    p.team[3] = {{-90, 74}, Midfielder, 70, 60, true, false, false};
    p.opponents[1].pos = {22, 55};
    assert(p.attack(1, 70, 0).target.x == 0);
    p.rivalDrift[1] = {-16, 0};
    Choice switchPlay = p.attack(1, 70, 0);
    assert(switchPlay.action == Pass && switchPlay.target.x == -90);
    Point drift = Pitch::forecast({18, 50}, {20, 52}, {8, 8}, false);
    assert(drift.x == 10 && drift.y == 10);
    assert(Pitch::forecast({18, 50}, {20, 52}, drift, true).x == 0);
    assert(Pitch::forecast({18, 50}, {50, 52}, drift, false).y == 0);

    p = pitch();
    p.team[2] = {{-70, 0}, Midfielder, 70, 60, true, false, false};
    p.team[3] = {{70, 0}, Midfielder, 70, 60, true, false, false};
    p.opponents[1].pos = {0, 16};
    p.previousHolder = 3;
    assert(p.attack(1, 50, 0).target.x == -70);
    p.previousHolder = 2;
    assert(p.attack(1, 50, 0).target.x == 70);
    p.team[3].available = false;
    p.team[4] = {{-75, 140}, Forward, 90, 40, true, false, false};
    assert(p.continuation(1, 2, p.team[2].pos) > 0);
    p.opponents[2].pos = {-73, 65};
    assert(p.continuation(1, 2, p.team[2].pos) == 0);

    p = pitch();
    p.goal = 177;
    p.ball = p.team[1].pos = {108, 143};
    p.team[2] = {{8, 112}, Forward, 90, 40, true, false, false};
    Choice cutback = p.attack(1, 70, 0);
    assert(cutback.action == Pass && cutback.target.x == 8);
    p.opponents[1].pos = {60, 128};
    assert(p.attack(1, 70, 0).action != Pass);
}

static void testGoalCover()
{
    Pitch p = pitch();
    p.ball = {48, -215};
    p.team[0] = {{0, -298}, Keeper, 60, 90, true, false, false};
    p.team[1].pos = {48, -202};
    p.team[2] = {{28, -254}, Defender, 65, 80, true, false, false};
    p.team[3] = {{-40, -260}, Defender, 65, 80, true, false, false};
    p.opponents[1].pos = p.ball;
    p.opponents[2] = {{-42, -253}, Forward, 92, 50, true, false, false};
    int marks[11];
    p.defend(1, marks);
    assert(marks[0] == Unmarked && marks[1] == 1 && marks[2] == CoverGoal && marks[3] == 2);
    Point cover = p.defenseTarget(marks[2], 1, p.team[2].pos, Defender);
    assert(inLane(p.ball, {0, p.ownGoal}, cover, 4));
    Point marker = p.defenseTarget(marks[3], 1, p.team[3].pos, Defender);
    assert(marker.y < p.opponents[2].pos.y);
    p.team[2].available = false;
    p.defend(1, marks);
    assert(marks[2] == Unmarked && marks[3] == CoverGoal);
}

int main()
{
    assert(Keeper == 1 && Defender == 2 && Midfielder == 3 && Forward == 4);
    assert(!usesTeamPlan(0, 1, false, false));
    assert(!usesTeamPlan(100, 1, false, false));
    for (int level = 1; level <= 99; ++level) {
        assert(usesTeamPlan(level, 1, false, false));
        assert(!usesTeamPlan(level, 0, false, false));
        assert(!usesTeamPlan(level, 1, true, false));
        assert(!usesTeamPlan(level, 1, false, true));
    }
    testPassingAndSpacing();
    testProgression();
    testGoalCover();
    assert(saveKeeperTp(93, 45, 0, 75, 50));
    assert(!saveKeeperTp(93, 95, 0, 75, 50));
    assert(!saveKeeperTp(93, 45, 90, 75, 50));
    assert(urgency(1, true) < 0);
    assert(urgency(0, false) == 0);
    assert(urgency(-1, true) > urgency(-1, false));
    assert(commandScore(92, 20, 90, 80, false) > commandScore(110, 66, 90, 80, false));
    assert(commandScore(92, 20, 90, 80, true) < commandScore(110, 66, 90, 80, true));
    assert(commandScore(72, 20, 90, 80, false) < commandScore(110, 66, 90, 80, false));
    assert(substitutionValue(100, 100, 100, 100, 70) > substitutionValue(10, 100, 30, 100, 90));

    Pitch p = pitch();
    assert(p.attack(1, 70, 0).action == Carry);
    p.team[2] = {{0, 90}, Forward, 98, 45, true, false, false};
    Choice through = p.attack(1, 70, 0);
    assert(through.action == Pass && through.target.y > p.team[2].pos.y);
    p.counter = true;
    assert(p.attack(1, 70, 0).target.y > through.target.y);
    p.offside = 88;
    assert(p.attack(1, 70, 0).action == Carry);
    assert(p.support(2, {40, 90}).y < p.offside);
    p.offside = 240;
    p.opponents[1].pos = {0, 45};
    assert(p.attack(1, 70, 0).action == Carry);
    p.opponents[1].pos = {0, 16};
    p.opponents[1].guard = 100;
    p.team[3] = {{-80, -28}, Midfielder, 60, 72, true, false, false};
    Choice recycle = p.attack(1, 50, 0);
    assert(recycle.action == Pass && recycle.target.y < 0);
    p.team[3].available = false;
    assert(p.attack(1, 50, 0).action == Carry);

    p = pitch();
    p.ball = {0, 268};
    assert(p.attack(1, 70, 0).action == Shoot);
    assert(p.attack(1, 70, 0, false).action == Carry);
    p.ball = {0, 160};
    p.opponents[2].pos = {0, 205};
    p.opponents[3].pos = {5, 247};
    assert(p.attack(1, 70, 0).action != Shoot);
    p = pitch();
    p.ball = {0, 126};
    assert(p.attack(1, 70, 0).action == Carry);
    p.weakKeeper = true;
    assert(p.attack(1, 70, 0).action == Shoot);
    p.weakKeeper = false;
    p.ball = {0, 166};
    p.team[2] = {{4, 190}, Forward, 76, 40, true, false, true};
    assert(p.attack(1, 70, 0).action == Shoot);
    p.team[2].chain = false;
    assert(p.attack(1, 70, 0).action != Pass);
    p.team[2].pos.y = 204;
    p.team[2].chain = true;
    assert(p.attack(1, 70, 0).action == Shoot);
    Point homes[11] = {};
    homes[2] = {72, 200};
    p.team[1].pos = p.ball;
    p.team[3] = {{-60, 210}, Midfielder, 60, 70, true, false, false};
    p.arrange(1, homes);
    Point run = p.runs[2];
    assert(inLane(p.ball, {0, p.goal}, run, 12));
    p.team[3].available = false;
    p.team[2].chain = false;
    assert(p.attack(1, 70, 0).action == Pass);

    p = pitch();
    p.team[0] = {{0, 0}, Keeper, 60, 90, true, false, false};
    p.team[1].pos = {13, 2};
    p.team[2] = {{86, -100}, Defender, 60, 91, true, false, false};
    p.team[3] = {{-110, -100}, Defender, 60, 91, true, false, false};
    p.opponents[1].pos = p.ball;
    p.opponents[2] = {{80, -90}, Forward, 98, 52, true, false, false};
    int marks[11];
    p.defend(1, marks);
    assert(marks[0] == -1 && marks[1] == 1 && marks[2] == 2 && marks[3] == -1);
    Point cover = p.defenseTarget(2, 1, p.team[2].pos, Defender);
    assert(inLane(p.ball, p.opponents[2].pos, cover, 14));
    p.team[3].available = false;
    p.opponents[4] = {{82, -85}, Forward, 78, 52, true, false, false};
    p.defend(1, marks);
    assert(marks[2] == 2);
    p.touches[4] = 4;
    p.defend(1, marks);
    assert(marks[2] == 4);
    p.team[1].available = false;
    p.defend(1, marks);
    assert(marks[1] == -1 && marks[2] == 1);
    p.tempo = -1;
    Point deep = p.defenseTarget(-1, 1, {40, -120}, Defender);
    p.tempo = 2;
    assert(p.defenseTarget(-1, 1, {40, -120}, Defender).y > deep.y);
}
