// clang-format off
#include "Canvas.hpp"
#include "CAllocator.hpp"
#include "init/arm9_init.hpp"
// clang-format on

void FillCanvasScreen(u16 *screen, int width, int height)
{
    int count = width * height;
    for (int i = 0; i < count; i++) {
        screen[i] = i;
    }
    DC_FlushRange(screen, count * sizeof(u16));
}

u16 *AllocCanvasScreen(int width, int height)
{
    u16 *screen = (u16 *)gAllocator.allocate(width * height * sizeof(u16), 0x11, 1);
    if (screen != NULL) {
        FillCanvasScreen(screen, width, height);
    }
    return screen;
}

void ClearCanvasTiles(SCanvas *canvas)
{
    u32 size = canvas->width * canvas->height * 32;
    MI_CpuFill8(canvas->tile, 0, size);
    DC_FlushRange(canvas->tile, size);
}

u8 *AllocCanvasTiles(int width, int height)
{
    return (u8 *)gAllocator.allocate(width * height * 32, 0x11, 1);
}

void ClearCanvases(SCanvas *canvases, int count)
{
    u32 size = count * sizeof(SCanvas);
    MI_CpuFill8(canvases, 0, size);
    DC_FlushRange(canvases, size);
}

void CreateCanvas(SCanvas *canvas, int width, int height)
{
    canvas->screen = AllocCanvasScreen(width, height);
    canvas->tile = AllocCanvasTiles(width, height);
    canvas->width = width;
    canvas->height = height;
}

void FreeCanvases(SCanvas *canvases, int count)
{
    int i = 0;
    if (count > 0) {
        for (; i < count; i++, canvases++) {
            if (canvases->screen != NULL) {
                gAllocator.deallocate(canvases->screen);
                canvases->screen = NULL;
            }
            if (canvases->tile != NULL) {
                gAllocator.deallocate(canvases->tile);
                canvases->tile = NULL;
            }
        }
    }
}
