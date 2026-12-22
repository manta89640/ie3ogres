#pragma once

#include <nitro.h>

#include "C3DPlaneCtrl.hpp"

typedef struct {
    u8 texIdx;
    u8 graphicIdx;
    u8 paletteIdx;
    u8 validFlags;
} SButtonGraphicParam;

typedef struct SButton {
    s16 x;
    s16 y;
    s16 w;
    s16 h;
    u16 id;
    u16 groupId;
    u16 unkC;
    u8 state;
    u8 unkF;
    u8 unk10;
    u8 unk11;
    u8 draggable;
    u8 pad13;
    SButton *next;
    u32 unk18;
    void *unk1C; // func ptr
    void *unk20; // func ptr
    void *unk24; // func ptr
    void *unk28; // func ptr
    u32 unk2C;
    u16 unk30;
    u16 priority;
    u16 unk34;
    u16 unk36;
    u8 unk38;
    u8 pad39;
    SButtonGraphicParam graphicParams[3];

    void setBounds(int x, int y, int width, int height);
} SButton;

typedef struct {
    SButton *button;
    u16 unk4;
    u8 pad6[0x2];
} CSprButtonCtrl_E14;

typedef struct {
    struct {
        s16 x;
        s16 y;
    } last;
    struct {
        s16 x;
        s16 y;
    } press;
    u8 state;
    u8 significantChange;
    u8 padA[0x2];
} SButtonTouchState;

class CSprButtonCtrl
{
public:
    virtual ~CSprButtonCtrl(); // should be inlined

    static void setGraphicValid(SButtonGraphicParam *param, BOOL texValid, BOOL graphicValid, BOOL paletteValid);
    static void setGraphic(SButtonGraphicParam *param, int texIdx, int graphicIdx, int paletteIdx);

    SButton *findButton(u16 id);
    void removeButton(u16 id);
    void removeGroup(u16 group);
    void refreshButton(SButton *button);
    void pressButton(u16 id);
    SButton *addRectButton(u16 group, u16 id, int x, int y, s16 width, s16 height, u16 priority);
    SButton *addPlaneButton(u16 group, u16 id, pskey_t set, int priority);

    void reset();
    void clear();
    void setPriorityLimit(int priority);
    int handleTouch(TPData *tp, BOOL mode);
    int getFocusedId();
    void getTouchPosition(s16 *position);
    u16 handleKeys(u16 pressed);
    BOOL isBusy(void);

    SButton buttons[50];
    CSprButtonCtrl_E14 unkE14[34];
    s32 priorityLimit;
    SButtonTouchState touchState;
    s32 focused;
    u16 pendingKeys;
};

extern CSprButtonCtrl *gSprButtonCtrl;
