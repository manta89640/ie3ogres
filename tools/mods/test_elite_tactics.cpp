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

static void testImprovedDecisions()
{
    Pitch p = pitch();
    p.team[2] = {{60, 36}, Forward, 75, 50, true, false, false};
    Point path;
    assert(p.pressurePass(1) == -1 && !p.sidestep(path));
    p.opponents[1].pos = {0, 30};
    assert(p.pressurePass(1) == 2);
    p.offside = 35;
    assert(p.pressurePass(1) == -1);
    p.offside = 100;
    p.range = 64;
    assert(p.pressurePass(1) == -1);
    p.range = 154;
    p.opponents[2].pos = {30, 18};
    assert(p.pressurePass(1) == -1);
    assert(p.sidestep(path) && path.x < 0 && path.y > 0);
    p.opponents[2].pos = {60, 42};
    assert(p.pressurePass(1) == -1);
    p.opponents[2].pos = {160, 235};
    p.team[2].available = false;
    assert(p.pressurePass(1) == -1);
    p.team[2].available = true;
    p.team[2].role = Keeper;
    assert(p.pressurePass(1) == -1);
    p.team[2].role = Forward;
    p.team[2].pos = {105, 36};
    assert(p.pressurePass(1) == -1);
    p.team[2].pos = {60, 36};
    p.goal = 70;
    assert(p.pressurePass(1) == -1 && !p.sidestep(path));
    p.goal = 176;
    p.width = 25;
    assert(!p.sidestep(path));

    p = pitch();
    p.team[1].pos = {40, -12};
    assert(p.closeDownPlayer() == -1);
    p.ownGoal = -105;
    assert(p.closeDownPlayer() == 1);
    p.team[2] = {{-30, -4}, Defender, 60, 80, true, false, false};
    assert(p.closeDownPlayer() == 2);
    p.team[2].available = false;
    assert(p.closeDownPlayer() == 1);
    p.team[3] = {{0, 18}, Forward, 70, 50, true, false, false};
    assert(p.closeDownPlayer() == -1);
    p.team[3].pos = {0, 35};
    p.team[1].pos = {80, -10};
    assert(p.closeDownPlayer() == -1);
}

int main()
{
    assert(difficulty(0, 1, false, false) == Standard);
    assert(difficulty(1, 1, false, false) == Improved);
    assert(difficulty(98, 1, false, false) == Improved);
    assert(difficulty(99, 1, false, false) == Elite);
    for (int level = 98; level <= 99; ++level) {
        assert(difficulty(level, 0, false, false) == Standard);
        assert(difficulty(level, 1, true, false) == Standard);
        assert(difficulty(level, 1, false, true) == Standard);
    }
    testImprovedDecisions();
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
    Point run = p.support(2, {72, 200});
    assert(inLane(p.ball, {0, p.goal}, run, 12));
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
