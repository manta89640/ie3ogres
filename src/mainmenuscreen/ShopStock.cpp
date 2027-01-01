// clang-format off
#include "CLogicThink.hpp"
#include "GameData.hpp"
// clang-format on

int SetUserMoney(st_save_user *user, int money);
void SetInventoryCount(st_save_item *inventory, int itemId, u8 count);
extern const char gShopInventoryFull[];

namespace ShopStock {

enum Manual {
    FullMetalPunch = 867, ZealRocket = 868, BrainForce = 869, StopAndDelay = 870,
    ZealShadow = 871, TheTrident = 872, DeckLance = 875
};

// Reserved empty item slot. The save format stores seven bits per inventory entry.
enum { PurchaseFlags = 878 };

static int purchaseFlag(u16 itemId)
{
    switch (itemId) {
    case FullMetalPunch: return 1;
    case ZealRocket: return 2;
    case StopAndDelay: return 4;
    case ZealShadow: return 8;
    case TheTrident: return 16;
    case DeckLance: return 32;
    case BrainForce: return 64;
    default: return 0;
    }
}

static bool soldOut(u16 itemId)
{
    return (gGameData.saveGameData.itemData.itemSlot[PurchaseFlags] & purchaseFlag(itemId)) != 0;
}

int remaining(u16 itemId)
{
    const st_save_item &items = gGameData.saveGameData.itemData;
    if (itemId >= 1024 || itemId == PurchaseFlags || items.itemSlot[itemId] >= 99) {
        return 0;
    }
    int flag = purchaseFlag(itemId);
    if (flag) {
        return (items.itemSlot[PurchaseFlags] & flag) ? 0 : 1;
    }
    return 99 - items.itemSlot[itemId];
}

const char *limitMessage(u16 itemId)
{
    if (soldOut(itemId)) {
        return "[\x94\x84/\x82\xa4]\x82\xe8[\x90\xd8/\x82\xab]\x82\xea\x82\xc5\x82\xb7\x81\x42";
    }
    return gShopInventoryFull;
}

const char *rowName(u16 itemId, int selling)
{
    const SItemData *item = gLogicThink.getItemData(itemId);
    if (!item) {
        return NULL;
    }
    if (!selling && soldOut(itemId)) {
        static char marked[2 + sizeof(item->name) + 1];
        marked[0] = '\x81';
        marked[1] = '\x7e';
        unsigned i = 0;
        while (i < sizeof(item->name) && item->name[i]) {
            marked[i + 2] = item->name[i];
            ++i;
        }
        marked[i + 2] = 0;
        return marked;
    }
    return item->name;
}

BOOL purchase(u16 itemId, int quantity)
{
    if (quantity <= 0 || quantity > remaining(itemId)) {
        return FALSE;
    }
    const SItemData *item = gLogicThink.getItemData(itemId);
    if (!item || !item->price) {
        return FALSE;
    }
    st_save_game_data &save = gGameData.saveGameData;
    u32 cost = item->price * quantity;
    if (save.userData.money_ < cost) {
        return FALSE;
    }
    SetUserMoney(&save.userData, save.userData.money_ - cost);
    st_save_item &items = save.itemData;
    SetInventoryCount(&items, itemId, items.itemSlot[itemId] + quantity);
    int flag = purchaseFlag(itemId);
    if (flag) {
        SetInventoryCount(&items, PurchaseFlags, items.itemSlot[PurchaseFlags] | flag);
    }
    return TRUE;
}

}
