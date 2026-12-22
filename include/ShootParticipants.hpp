#pragma once

class ShootParticipants {
public:
    ShootParticipants() : count(0) {}

    void record(u16 shooter, const u16 partners[2], bool continuingChain)
    {
        if (!continuingChain) {
            count = 0;
        }
        add(shooter);
        add(partners[0]);
        add(partners[1]);
    }

    bool contains(u16 unitNo) const
    {
        for (int i = 0; i < count; ++i) {
            if (unitNos[i] == unitNo) {
                return true;
            }
        }
        return false;
    }

private:
    enum { TeamSize = 11 };
    u16 unitNos[TeamSize];
    int count;

    void add(u16 unitNo)
    {
        if (unitNo && count < TeamSize && !contains(unitNo)) {
            unitNos[count++] = unitNo;
        }
    }
};
