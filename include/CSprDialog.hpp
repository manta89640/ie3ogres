#pragma once

// clang-format off
#include <nitro.h>

#include "C3DPlaneCtrl.hpp"
#include "CSprButtonCtrl.hpp"
// clang-format on

typedef enum {
    DIALOG_STYLE_NONE = 0,
    DIALOG_STYLE_NOTICE = 1,
    DIALOG_STYLE_CONFIRM = 2,
    DIALOG_STYLE_ICON_NOTICE = 3,
    DIALOG_STYLE_ICON_CONFIRM = 4,
    DIALOG_STYLE_COUNT = 5,
} DialogStyle;

typedef enum {
    DIALOG_PART_FRAME = 0,
    DIALOG_PART_ICON_FRAME = 1,
    DIALOG_PART_ICON = 2,
    DIALOG_PART_TEXT = 3,
    DIALOG_PART_BUTTON_NORMAL = 5,
    DIALOG_PART_BUTTON_SELECTED = 6,
    DIALOG_PART_BUTTON_PRESSED = 7,
} DialogPart;

typedef enum {
    DIALOG_BUTTON_SINGLE = 0,
    DIALOG_BUTTON_FIRST = 1,
    DIALOG_BUTTON_SECOND = 2,
} DialogButton;

typedef enum {
    DIALOG_CHOICE_NONE = 0,
    DIALOG_CHOICE_FIRST = 1,
    DIALOG_CHOICE_SECOND = 2,
} DialogChoice;

class CSprDialog
{
public:
    CSprDialog();
    virtual ~CSprDialog();

    void clear(void);
    void applyButtonGraphic(SButtonGraphicParam *graphic, SButton *button, int slot);
    int getTexSize(int sizeLog);
    void removeButtons(void);
    BOOL renderText(char *text, BOOL alignCenter, BOOL useRuby);
    void layout(char *text, BOOL alignCenter, BOOL useRuby);
    void release(void);
    void setPartGraphic(int part, int value);
    void setButtonGraphic(int button, int state, int tex, int graphicIdx, int paletteIdx);
    BOOL setButtons(u16 group, u16 firstId, u16 secondId);
    void setButtonPriority(u16 priority);
    void setDepth(u16 depth);
    void setFramePos(s16 x, s16 y);
    void setFirstButtonPos(s16 x, s16 y);
    void setSecondButtonPos(s16 x, s16 y);
    void setSingleButtonPos(s16 x, s16 y);
    void setTextPos(int x, int y);
    void setTextTexSize(int widthLog, int heightLog);
    void setTextHeight(int height);
    BOOL open(int style, char *text, BOOL alignCenter, u8 useRuby);
    void close(void);
    u8 isOpen(void);
    BOOL updateChoice(BOOL first, BOOL second);
    u8 getChoice(void);
    void confirmChoice(void);

    BOOL hasTwoButtons(void) const
    {
        return this->style == DIALOG_STYLE_CONFIRM || this->style == DIALOG_STYLE_ICON_CONFIRM;
    }

    BOOL hasIcon(void) const
    {
        return this->style == DIALOG_STYLE_ICON_NOTICE || this->style == DIALOG_STYLE_ICON_CONFIRM;
    }

    u16 buttonIds[2];
    u16 buttonGroup;
    u16 buttonPriority;
    u16 depth;
    sfkey_t partTex[3];
    sfkey_t textTex;
    pskey_t planes[3];
    u8 frameGraphicIdx;
    u8 choice;
    u8 style;
    u8 opened;
    u8 textTexDirty;
    u8 textTexWidthLog;
    u8 textTexHeightLog;
    int textHeight;
    int textX;
    int textY;
    s16 framePos[2];
    s16 firstButtonPos[2];
    s16 secondButtonPos[2];
    s16 singleButtonPos[2];
    SButtonGraphicParam buttonGraphics[3][3];
};
