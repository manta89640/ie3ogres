#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "CScreenManager.hpp"
#include "Canvas.hpp"
#include "archive.hpp"
// clang-format on

struct SMovieLinkView {
    bool visible;
    bool layoutApplied;
    s8 row;
    s8 column;
};

class CSubTitleScreenMovieLink : public CommonSubScreen
{
public:
    virtual ~CSubTitleScreenMovieLink() {}

    virtual void init(void);
    virtual void update(int param);
    virtual void updateLate(void);
    virtual void close(void);
    virtual int transfer(void *data);

    void loadFiles(void);
    void unpackFiles(void);
    void freeFiles(void);
    void setupScreens(void);
    void uploadGraphics(void);
    void refreshView(void);
    void applyLayout(void);
    void drawQuestionText(void);

private:
    CScreenManager *screenManager;
    int screenState;
    bool viewDirty;
    SCanvas textCanvas;
    SMovieLinkView view;
    SMovieLinkView shownView;
    SFileData files[3];
};
