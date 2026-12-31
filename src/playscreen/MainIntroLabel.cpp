#include "CBgMenuManager.hpp"

void addIntroLabel(const u8 *layout, EngineSelect engine, u8 bg, u8 id, u8 group,
                   SBgMenuElementInit *label, int duration, int dx, int dy)
{
    if (layout) {
        int anchor = label->x - (label->w == 6 ? 2 : 0);
        for (int i = 0; i < 6; ++i) {
            const u8 *entry = layout + i * 7;
            if (entry[0] && entry[1] == anchor && entry[2] + 7 == label->y) {
                const s8 *shift = reinterpret_cast<const s8 *>(layout + 84 + i * 2);
                label->x += shift[0];
                label->y += shift[1];
                break;
            }
        }
    }
    gBgMenuManager.addDynamic(engine, bg, id, group, label, duration, dx, dy);
}
