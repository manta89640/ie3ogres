#include <cassert>
#include "LinkShooter.hpp"

int main()
{
    using namespace LinkShooter;
    assert(learnedCommand(460, 2, 62) == Skill);
    assert(learnedCommand(3958, 2, 62) == Skill);
    assert(learnedCommand(460, 2, 0) == 0);
    assert(learnedCommand(460, 2, Skill) == Skill);
    assert(learnedCommand(460, 2, 65) == 65);
    assert(learnedCommand(460, 4, 62) == 62);
    assert(learnedCommand(461, 2, 62) == 62);
    assert(chainPower(200, 25, false) == 250);
    assert(chainPower(200, 25, true) == 260);
    assert(chainPower(260, 25, false) == 325);
    assert(chainPower(250, 25, true) == 324);
    assert(chainPower(201, 0, true) == 201);
    assert(combinationPower(200, 0, true, false, false) == 200);
    assert(combinationPower(200, 1, false, false, true) == 200);
    assert(combinationPower(200, 1, true, false, false) == 240);
    assert(combinationPower(200, 1, false, true, false) == 240);
    assert(combinationPower(200, 2, false, false, true) == 240);
    assert(combinationPower(200, 2, true, true, true) == 240);
    assert(combinationPower(200, 2, false, false, false) == 200);
}
