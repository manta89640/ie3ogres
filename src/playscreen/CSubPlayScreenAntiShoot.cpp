// clang-format off
#include "CSubPlayScreenAntiShoot.hpp"

#include <nitro.h>

#include "CLogicThink.hpp"
#include "CUnitMan.hpp"
#include "CUtilGame.hpp"
#include "init/arm9_init.hpp"  // IWYU pragma: keep
// clang-format on

void CSubPlayScreenAntiShoot::setupParticipants(void)
{
    this->participantCount[0] = 1;
    this->participantCount[1] = 1;
    MI_CpuFill8(this->participants, 0, sizeof(this->participants));
    for (int i = 0; i < 3; i++) {
        this->participants[0][i].unitIdx = -1;
        this->participants[1][i].unitIdx = -1;
    }

    AntiShootRecord *record;
    if (gUtilGame->getCurrentAntiShootRecord()->shooterIdx == -1) {
        record = gUtilGame->getAntiShootRecordBefore(1);
    } else {
        record = gUtilGame->getCurrentAntiShootRecord();
    }

    if (record != NULL) {
        if (record->blockerDuel == TRUE) {
            if (GetUnitTeamIdx(record->blockerIdx) == 0) {
                this->participants[0][0].unitIdx = record->blockerIdx;
                this->participants[1][0].unitIdx = record->shooterIdx;
            } else {
                this->participants[0][0].unitIdx = record->shooterIdx;
                this->participants[1][0].unitIdx = record->blockerIdx;
            }
        }
        if (record->keeperDuel == TRUE) {
            if (GetUnitTeamIdx(record->blockerIdx) == 0) {
                this->participants[0][0].unitIdx = record->shooterIdx;
                this->participants[1][0].unitIdx = record->keeperIdx;
            } else {
                this->participants[0][0].unitIdx = record->keeperIdx;
                this->participants[1][0].unitIdx = record->shooterIdx;
            }
        }
    }

    int element0 = -1;
    int element1 = -1;
    Unit *unit;

    unit = GetUnit(this->participants[0][0].unitIdx);
    if (unit != NULL) {
        element0 = gLogicThink.getUnitParam(unit, UNIT_PARAM_ELEMENT, 0);
    }
    unit = GetUnit(this->participants[1][0].unitIdx);
    if (unit != NULL) {
        element1 = gLogicThink.getUnitParam(unit, UNIT_PARAM_ELEMENT, 0);
    }

    if (gUtilGame->hasElementAdvantage(element0, element1) == TRUE) {
        this->participants[1][0].hasElementAdvantage = 1;
    }
    if (gUtilGame->hasElementAdvantage(element1, element0) == TRUE) {
        this->participants[0][0].hasElementAdvantage = 1;
    }
}
