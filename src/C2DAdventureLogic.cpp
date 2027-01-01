// clang-format off
#include "C2DAdventureLogic.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
// clang-format on

namespace {
const int jacketHandover = 11000;
const int greatValleyJacket = 609;

bool isOldStoryOutfit(u16 wear)
{
    return wear == 561 || wear == 479;
}
}

FieldActor *C2DAdventureLogic::findSpriteActor(int unit, int variant)
{
    return findActor(makeActorKey(unit & 0xfff, variant), NULL);
}

BOOL C2DAdventureLogic::restoreStoryParty(stRPGSaveData *field)
{
    if (*gPlayLoader.getGlobalVariablePtr(5) >= jacketHandover) {
        for (int i = 0; i < gActiveUnitMan->getUnitCount(); ++i) {
            Unit *unit = gActiveUnitMan->getUnit(i);
            if (unit && unit->base.defaultWearNo == greatValleyJacket) {
                st_unit_save *save = unit->getSaveData();
                if (isOldStoryOutfit(save->wearNo)) {
                    UnitSaveSetWearNo(save, greatValleyJacket);
                }
            }
        }
        for (int i = 0; i < 24; ++i) {
            stRPGUnitSave &actor = field->unit[i];
            if (actor.unitNo && isOldStoryOutfit(actor.wearNo)) {
                Unit *unit = gActiveUnitMan->findUnitByNo(actor.unitNo);
                if (unit && unit->base.defaultWearNo == greatValleyJacket) {
                    actor.wearNo = greatValleyJacket;
                }
            }
        }
    }
    return restoreField(field);
}
