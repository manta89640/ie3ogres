#pragma once

// clang-format off
#include <nitro.h>
// clang-format on

struct SCanvas {
    u16 *screen;
    u8 *tile;
    u32 offset;
    u16 width;
    u16 height;
    bool dirty;
};

void BuildPracticePath(char *outPath, const char *name, int index, BOOL withVersion);
void LoadUtilLogic(void);
void LoadUtilGame(void);
void FillCanvasScreen(u16 *screen, int width, int height);
u16 *AllocCanvasScreen(int width, int height);
void ClearCanvasTiles(SCanvas *canvas);
u8 *AllocCanvasTiles(int width, int height);
void ClearCanvases(SCanvas *canvases, int count);
void CreateCanvas(SCanvas *canvas, int width, int height);
void FreeCanvases(SCanvas *canvases, int count);
