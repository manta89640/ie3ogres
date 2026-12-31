#pragma once

namespace LinkShooter {

enum { Skill = 84, ElementBoost = 62, Trick = 460, GhostTrick = 3958 };

inline int learnedCommand(int unit, int slot, int command)
{
    if ((unit == Trick || unit == GhostTrick) && slot == 2 && command == ElementBoost) {
        return Skill;
    }
    return command;
}

inline int chainPower(int power, int percent, bool skilled)
{
    int contribution = power * percent / 100;
    if (skilled) {
        contribution += contribution / 5;
    }
    return power + contribution;
}

inline int combinationPower(int power, int partners, bool leader, bool first, bool second)
{
    if (partners > 0 && (leader || first || (partners > 1 && second))) {
        return power + power / 5;
    }
    return power;
}

}
