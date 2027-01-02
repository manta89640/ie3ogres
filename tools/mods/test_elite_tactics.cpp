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

static void testFinishing()
{
    Pitch p = pitch();
    p.goal = 177;
    p.ownGoal = -173;
    p.offside = 137;
    p.range = 128;
    p.ball = p.team[1].pos = {0, 68};
    p.team[2] = {{52, 106}, Forward, 92, 42, true, false, false};
    p.finishEdge = 22;
    assert(p.attack(1, 70, 0).action == Shoot);
    p.finishEdge = -30;
    assert(p.attack(1, 70, 0).action == Pass);
    p.weakKeeper = true;
    assert(p.attack(1, 70, 0).action == Shoot);
    assert(p.attack(1, 70, 0, false).action == Pass);
    p.weakKeeper = false;
    p.team[2].chain = true;
    p.team[2].pos = {29, 116};
    Point homes[11] = {};
    p.arrange(1, homes);
    assert(p.chainRunner == 2 && p.runs[2].y < p.offside);
    assert(!p.readyChain(1));
    p.team[2].pos = p.runs[2];
    assert(p.readyChain(1) && p.attack(1, 70, 0).action == Shoot);
    p.opponents[1].pos = {0, 86};
    assert(!p.readyChain(1) && p.stageChain(1) == -1);
    p.opponents[1].pos = {160, 100};
    p.team[2].pos.y = p.offside + 1;
    assert(!p.readyChain(1) && p.stageChain(1) == -1);

    p = pitch();
    p.team[2] = {{10, 85}, Forward, 90, 40, true, false, false};
    p.offside = 94;
    p.drift[2] = {0, 8};
    p.depthRunner = p.attackChannel(1, -1, {-75, 65});
    assert(p.depthRunner == 2 && p.runs[2].y < p.offside);
    Choice through = p.attack(1, 70, 0);
    assert(through.action == Pass && through.target.y >= p.team[2].pos.y + 30);
    p.team[2].pos.y = 95;
    assert(p.attack(1, 70, 0).action == Carry);

    p = pitch();
    p.opponents[1] = {{0, 36}, Defender, 60, 47, true, false, false};
    Choice strong = p.carry(1, 96), weak = p.carry(1, 44);
    assert(strong.target.x == 0 && weak.target.x != 0 && strong.score > weak.score);
    p.opponents[2] = {{0, 46}, Defender, 62, 50, true, false, false};
    assert(!p.takeOn(1, {0, 56}, 96));
    p.opponents[2].available = false;
    p.team[1].tired = true;
    assert(!p.takeOn(1, {0, 56}, 96));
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

static void testThreatMemory()
{
    Pitch p = pitch();
    int baseline = p.threatScore(3);
    for (int n = 0; n < 8; ++n) {
        p.recordTouch(3);
        p.recordTouch(1);
    }
    assert(p.threatScore(3) > baseline);
    assert(p.touches[3] <= 5 && p.touches[2] == 0);
    for (int i = 4; i < 10; ++i) p.recordTouch(i);
    assert(p.threatScore(3) == baseline);
}

static void testAdaptiveDefense()
{
    Pitch p = pitch();
    p.goal = 177;
    p.ownGoal = -173;
    p.ball = {110, 15};
    p.team[1].pos = {115, 12};
    p.team[2] = {{90, -45}, Midfielder, 60, 70, true, false, false};
    p.team[3] = {{12, -72}, Defender, 60, 90, true, false, false};
    for (int i = 0; i < 11; ++i) p.opponents[i].available = false;
    int marks[11];
    p.observeAttack(6, true, false);
    for (int n = 0; n < 50; ++n) p.observeAttack(6, false, false);
    p.defend(6, marks);
    assert(marks[1] == 6 && marks[2] == Unmarked && p.wingBias == 2 && p.passes == 0);
    p.ball.x = 85;
    p.observeAttack(7, true, true);
    p.defend(7, marks);
    assert(marks[2] == ScreenWing && marks[3] == Unmarked);
    Point screen = p.defenseTarget(ScreenWing, 7, {}, Midfielder);
    assert(screen.x > 60 && screen.y < p.ball.y);
    p.ball.x = -102;
    p.observeAttack(6, true, true);
    p.defend(6, marks);
    for (int i = 0; i < 11; ++i) assert(marks[i] != ScreenWing);
    p.observeAttack(7, true, true);
    p.observeAttack(6, true, true);
    p.observeAttack(7, true, true);
    assert(p.wingBias < -2 && p.wingPoint().x < -60);

    p.resetPatterns();
    p.ball = {0, 20};
    p.opponents[4].pos = {-108, -42};
    Point normal = p.markPoint(4);
    for (int i = 1; i <= 4; ++i) p.observeAttack(i + 4, true, i > 1);
    Point intercept = p.markPoint(4);
    assert(p.passes == 3 && distance(intercept, p.ball) < distance(normal, p.ball));
    p.observeAttack(4, true, true);
    p.observeAttack(7, true, true);
    p.observeAttack(4, true, true);
    p.observeAttack(7, true, true);
    Point tight = p.markPoint(4);
    assert(distance(p.opponents[4].pos, tight) < distance(p.opponents[4].pos, normal));
    assert(tight.y < p.opponents[4].pos.y);
    p.observeAttack(1, true, false);
    assert(p.passes == 0);

    p.recordDuel(1, true);
    assert(!p.contain(1));
    p.recordDuel(1, true);
    assert(p.contain(1) && p.chasePoint(1).y < p.ball.y && !p.contain(7));
    p.defend(1, marks);
    assert(marks[3] == CoverGoal);
    p.ball.y = -132;
    assert(!p.contain(1));
    p.ball.y = 20;
    p.recordDuel(1, false);
    assert(!p.contain(1));
    p.forgetPlayer(1);
    assert(!p.dribbleForm[1] && !p.touches[1]);
    p.resetPatterns();
    assert(!p.passes && !p.wingBias && !p.wideCarry && !p.touches[7]);
}

static void testDefensiveTransitions()
{
    Pitch p = pitch();
    p.goal = 177;
    p.ownGoal = -173;
    p.ball = {10, -60};
    p.opponents[1].pos = p.ball;
    p.rivalDrift[1] = {-12, -16};
    p.team[1].pos = {12, -31};
    p.team[2] = {{0, -98}, Defender, 60, 90, true, false, false};
    p.team[3] = {{-56, -107}, Defender, 60, 78, true, false, false};
    p.team[4] = {{24, -108}, Defender, 60, 78, true, false, false};
    p.opponents[2] = {{-76, -79}, Forward, 86, 30, true, false, false};
    p.opponents[3] = {{30, -77}, Forward, 80, 30, true, false, false};
    int marks[11];
    p.defend(1, marks);
    Point chase = p.defenseTarget(1, 1, {}, Defender);
    assert(chase.x < p.ball.x && chase.y < p.ball.y);
    assert(marks[1] == 1 || marks[2] == 1);
    assert(marks[3] == 2 && (marks[4] == 3 || marks[1] == 3));
    Point staticMark = p.markPoint(2);
    p.rivalDrift[2] = {12, -14};
    assert(p.markPoint(2).x > staticMark.x && p.markPoint(2).y < staticMark.y);

    p.ball = {132, -146};
    p.opponents[1].pos = p.ball;
    p.team[1].pos = {107, -125};
    p.team[2].pos = {48, -145};
    p.opponents[3].pos = {24, -134};
    p.defend(1, marks);
    assert(marks[1] == 1 && marks[2] == CoverGoal && marks[4] == 3);
    Point cover = p.defenseTarget(marks[2], 1, {}, Defender);
    assert(cover.x < 54 && cover.y > p.ball.y);

    p = pitch();
    p.team[1].pos = {-27, 2};
    p.team[2] = {{25, 2}, Midfielder, 75, 70, true, false, false};
    int previous[11];
    p.defend(1, previous);
    assert(previous[2] == 1);
    p.team[1].pos.x = -23;
    p.defend(1, marks, previous);
    assert(marks[2] == 1);
    p.team[1].pos.x = -8;
    p.defend(1, marks, previous);
    assert(marks[1] == 1);
    p.team[1].available = p.team[2].available = false;
    p.defend(1, marks, previous);
    for (int i = 0; i < 11; ++i) assert(marks[i] == Unmarked);
}

static void testMarkingAcrossPitch()
{
    Pitch p = pitch();
    p.goal = 177;
    p.ownGoal = -173;
    int marks[11];
    for (int i = 0; i <= 10; ++i) {
        int role = i == 0 ? Keeper : i <= 4 ? Defender : i <= 7 ? Midfielder : Forward;
        p.team[i] = {{(i % 4) * 76 - 112, (i / 4) * 84 - 138}, role, 50, 45 + i, true, i % 3 == 1, false};
        p.opponents[i] = {{(i % 3) * 90 - 92, 148 - i * 30}, role, 60 + i, 50, i != 8, false, false};
    }
    for (int x = -180; x <= 180; x += 30) {
        for (int y = -170; y <= 170; y += 17) {
            p.ball = {x, y};
            p.opponents[6].pos = p.ball;
            for (int tempo = -1; tempo <= 2; ++tempo) {
                p.tempo = tempo;
                for (int active = 0; active <= 10; ++active) {
                    for (int i = 1; i < 11; ++i) p.team[i].available = i <= active;
                    p.defend(6, marks);
                    bool taken[11] = {};
                    int covers = 0;
                    for (int i = 0; i < 11; ++i) {
                        int job = marks[i];
                        if (!i || i > active) assert(job == Unmarked);
                        if (job == CoverGoal) ++covers;
                        if (job >= 0) {
                            assert(job < 11 && job != 0 && job != 8 && !taken[job]);
                            taken[job] = true;
                        }
                        Point target = p.defenseTarget(job, 6, p.team[i].pos, p.team[i].role);
                        assert(target.x >= -p.width && target.x <= p.width);
                        assert(target.y >= p.ownGoal + 12 && target.y <= p.goal - 12);
                    }
                    assert(taken[6] == (active > 0));
                    assert(covers <= 1);
                    if (active >= 4 && y < -100) assert(covers == 1);
                }
            }
        }
    }
}

static void testDuelEstimates()
{
    DuelEstimate rival = {100, 0};
    DuelEstimate weak = {50, 0};
    DuelEstimate strong = {200, 0};
    DuelEstimate priority = {5, 1};
    assert(weak.advantage(rival, true) == 111);
    assert(strong.advantage(rival, true) == 889);
    assert(rival.advantage(rival, true) == 500);
    assert(priority.strongerThan(strong) && priority.advantage(strong, true) == 1000);
    assert(strong.advantage(priority, true) == 0);
    assert(strong.advantage(rival, false) == 1000);
    assert(weak.advantage(rival, false) == 0);
    DuelEstimate economical = {138, 0}, costly = {155, 0};
    assert(economical.score(rival, true, 20, 88, false) > costly.score(rival, true, 68, 88, false));
    assert(economical.score(rival, true, 20, 88, true) < costly.score(rival, true, 68, 88, true));
    assert(economical.score(rival, true, 0, 0, false) < costly.score(rival, true, 0, 0, false));
    assert(economical.score(rival, false, 20, 88, false) > costly.score(rival, false, 68, 88, false));
    assert(weak.score(rival, false, 0, 88, false) < costly.score(rival, false, 68, 88, false));
    for (int power = 0; power <= 1200; ++power) {
        DuelEstimate a = {power, 0}, b = {power + 1, 0};
        assert(a.advantage(rival, true) + rival.advantage(a, true) == 1000);
        assert(a.advantage(rival, true) <= b.advantage(rival, true));
    }
}

static void testKeeperAngles()
{
    Pitch p = pitch();
    p.ownGoal = -173;
    p.goal = 177;
    p.range = 128;
    p.team[0] = {{0, -160}, Keeper, 60, 90, true, false, false};
    p.ball = {0, -107};
    Point isolated = p.guardGoal(6, 43, false);
    assert(isolated.x == 0 && isolated.y >= -143);
    p.team[1].pos = {0, -124};
    Point covered = p.guardGoal(6, 43, false);
    assert(covered.y < isolated.y - 8);
    p.team[1].available = false;
    p.ball = {90, -128};
    Point wide = p.guardGoal(6, 43, false);
    assert(wide.x >= 31 && wide.x < 43);
    p.opponents[8].pos = {-15, -117};
    Point cutback = p.guardGoal(6, 43, false);
    assert(cutback.x > 0 && cutback.x < wide.x && cutback.y <= wide.y);
    p.ball = {0, 20};
    assert(p.guardGoal(6, 43, true).y < p.guardGoal(6, 43, false).y);
    p.rivalDrift[6].x = 14;
    p.ball = {0, -90};
    assert(p.guardGoal(6, 43, false).x > 0);
    p.rivalDrift[6].x = 0;
    for (int x = 0; x <= p.width; x += 4) {
        for (int y = p.ownGoal; y <= p.goal; y += 3) {
            p.ball = {x, y};
            Point right = p.guardGoal(6, 43, false);
            assert(right.x >= 0 && right.x < 43);
            assert(right.y >= p.ownGoal + 6 && right.y <= p.ownGoal + 38);
            p.ball.x = -x;
            p.opponents[8].pos.x *= -1;
            Point left = p.guardGoal(6, 43, false);
            p.opponents[8].pos.x *= -1;
            assert(left.x == -right.x && left.y == right.y);
        }
    }
}

static void testKeeperDistribution()
{
    Pitch p = pitch();
    p.ownGoal = -173;
    p.goal = 177;
    p.range = 128;
    p.team[0] = {{0, -155}, Keeper, 60, 90, true, false, false};
    p.ball = p.team[0].pos;
    p.team[1].pos = {12, -129};
    p.team[2] = {{-80, -90}, Defender, 60, 80, true, false, false};
    p.team[3] = {{66, -80}, Defender, 60, 80, true, false, false};
    Point homes[11] = {};
    p.arrangeOutlets(0, homes);
    assert(p.runs[2].x < -46 && p.runs[3].x > 46);
    assert(distance(p.ball, p.runs[2]) <= p.range && distance(p.ball, p.runs[3]) <= p.range);
    Point target;
    p.opponents[6].pos = {33, -117};
    assert(p.keeperOutlet(0, target) == 2);
    p.drift[2] = {-8, 10};
    assert(p.keeperOutlet(0, target) == 2 && target.x == -84 && target.y == -85);
    p.opponents[7].pos = {-28, -87};
    p.rivalDrift[7] = {-16, -16};
    assert(p.keeperOutlet(0, target) == -1);
    p.opponents[7].available = false;
    p.team[2].available = false;
    p.team[4] = {{0, -77}, Defender, 60, 80, true, false, false};
    p.opponents[8].pos = {30, -76};
    p.team[5] = {{-100, -40}, Midfielder, 70, 80, true, false, false};
    assert(p.keeperOutlet(0, target) == -1);
    p.opponents[8].available = false;
    assert(p.keeperOutlet(0, target) == 4);
    p.offside = -80;
    assert(p.keeperOutlet(0, target) == -1);

    p = pitch();
    p.ownGoal = -173;
    p.range = 128;
    p.ball = {49, -129};
    p.team[0] = {p.ball, Keeper, 60, 90, true, false, false};
    p.opponents[9].pos = {49, -127};
    p.team[1].pos = {49, -49};
    assert(p.keeperOutlet(0, target) == -1);
    p.team[2] = {{-61, -107}, Defender, 60, 80, true, false, false};
    assert(p.keeperOutlet(0, target) == 2);
    assert(p.laneRisk(p.ball, target) == 100);
    p.opponents[9].pos = {49, -129};
    p.rivalDrift[9] = {-16, 3};
    p.team[1].available = false;
    assert(p.keeperOutlet(0, target) == -1);
}

static void testKeeperSaves()
{
    assert(shotRangeBonus(24, 128, false) == 45);
    assert(shotRangeBonus(128, 128, true) == -20);
    assert(shotRangeBonus(160, 128, true) == -22);
    assert(shotRangeBonus(160, 128, false) == -25);
    assert(shotRangeBonus(256, 128, false) == -40);
    SavePlan save = {80, 60, 20, false, false};
    assert(save.score(99, 32, false) > save.score(136, 45, false));
    assert(save.score(96, 32, false) > save.score(136, 45, false));
    save.tp = 120;
    assert(save.score(96, 32, false) < save.score(136, 45, false));
    save.tp = 60;
    save.urgent = true;
    assert(save.score(99, 32, false) < save.score(136, 45, false));
    save.urgent = false;
    save.threat = 35;
    assert(save.score(46, 0, false) > save.score(99, 32, false));
    save.threat = 50;
    assert(save.score(64, 20, true) > save.score(99, 32, false));
    save.crowded = true;
    assert(save.score(64, 20, true) < save.score(99, 32, false));
    save.threat = 100;
    assert(save.score(136, 45, true) > save.score(99, 32, false));
    save.threat = 210;
    assert(save.score(136, 45, true) > save.score(99, 32, false));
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
    testFinishing();
    testGoalCover();
    testDefensiveTransitions();
    testThreatMemory();
    testAdaptiveDefense();
    testMarkingAcrossPitch();
    testDuelEstimates();
    testKeeperAngles();
    testKeeperDistribution();
    testKeeperSaves();
    assert(urgency(1, true) < 0);
    assert(urgency(0, false) == 0);
    assert(urgency(-1, true) > urgency(-1, false));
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
