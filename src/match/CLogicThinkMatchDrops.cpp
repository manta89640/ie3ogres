// clang-format off
#include "CLogicThink.hpp"
#include "GameData.hpp"
// clang-format on

BOOL CLogicThink::canReceiveMatchDrop(u16 itemId, int quantity)
{
    const SItemData *item = getItemData(itemId);
    if (item == NULL) {
        return FALSE;
    }
    const int limit = item->category == SItemData::Kit ? 1 : 99;
    return quantity <= limit - gGameData.saveGameData.itemData.itemSlot[itemId];
}
