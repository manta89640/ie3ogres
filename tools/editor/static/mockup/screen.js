// One 256x192 DS screen: BGs, OBJ cells and font text composed in RGB, plus click regions.

import { ALIGN_LEFT } from "./font.js";

export const WIDTH = 256, HEIGHT = 192;

/* Screen tiles (tx, ty) of size tw x th taken from the PNG's 8x8 tiles in row-major order, from entry `first`. */
export function tiles(screen, image, first, tx, ty, tw, th) {
  if (!image) return;
  const across = image.width / 8;
  for (let k = 0; k < tw * th; k++) {
    const src = first + k;
    screen.blit(image, { sx: (src % across) * 8, sy: Math.floor(src / across) * 8, w: 8, h: 8, x: (tx + (k % tw)) * 8, y: (ty + Math.floor(k / tw)) * 8 });
  }
}

export const rgb555 = value => [(value & 31) << 3, ((value >> 5) & 31) << 3, ((value >> 10) & 31) << 3];

export class Screen {
  constructor() {
    this.pixels = new Uint8ClampedArray(WIDTH * HEIGHT * 4);
    this.regions = [];
    this.fill([0, 0, 0]);
  }

  fill(color) {
    for (let i = 0; i < WIDTH * HEIGHT; i++) this.pixels.set([color[0], color[1], color[2], 255], i * 4);
  }

  plot(x, y, color) {
    if (x < 0 || y < 0 || x >= WIDTH || y >= HEIGHT) return;
    this.pixels.set(color, (y * WIDTH + x) * 4);
  }

  rect(x, y, w, h, color) {
    for (let py = y; py < y + h; py++) for (let px = x; px < x + w; px++) this.plot(px, py, color);
  }

  // Draws a rectangle of a decoded PNG; index 0 is transparent unless opaque is set (BG backdrop).
  blit(png, { sx = 0, sy = 0, w, h, x = 0, y = 0, opaque = false, palette = null, flipX = false } = {}) {
    if (!png) return;
    w = w ?? png.width - sx;
    h = h ?? png.height - sy;
    const colors = palette || png.palette;
    for (let py = 0; py < h; py++) {
      for (let px = 0; px < w; px++) {
        const srcX = sx + (flipX ? w - 1 - px : px), srcY = sy + py;
        if (srcX < 0 || srcY < 0 || srcX >= png.width || srcY >= png.height) continue;
        const index = png.indices[srcY * png.width + srcX];
        if (index === 0 && !opaque) continue;
        this.plot(x + px, y + py, colors[index] || [255, 0, 255]);
      }
    }
  }

  // Text in a font canvas at (originX, originY) of size maxWidth x maxHeight, as CFontManager draws it.
  text(font, text, { originX = 0, originY = 0, indent = 0, y = 0, align = ALIGN_LEFT, maxWidth = WIDTH, maxHeight = HEIGHT,
    color = [255, 255, 255], subColors = null, charSpacing = 1, lineSpacing = 1 } = {}) {
    if (text === undefined || text === null || text === "") return [];
    font.charSpacing = charSpacing;
    font.lineSpacing = lineSpacing;
    const boxes = font.layout(text, { indent, y, align, maxWidth, maxHeight });
    const colors = [null, color, ...(subColors || [color, color])];
    for (const box of boxes) {
      font.drawGlyph(box.glyph, box.x, box.y, (px, py, value) => {
        if (px >= maxWidth || py >= maxHeight || colors[value] === false) return;
        this.plot(originX + px, originY + py, colors[value] || color);
      });
    }
    font.charSpacing = font.lineSpacing = 1;
    return boxes;
  }

  region(x, y, w, h, target, label) {
    this.regions.push({ x, y, w, h, target, label });
  }

  regionAt(x, y) {
    for (let i = this.regions.length - 1; i >= 0; i--) {
      const r = this.regions[i];
      if (x >= r.x && y >= r.y && x < r.x + r.w && y < r.y + r.h) return r;
    }
    return null;
  }

  paint(canvas) {
    const ctx = canvas.getContext("2d");
    ctx.putImageData(new ImageData(this.pixels, WIDTH, HEIGHT), 0, 0);
  }
}
