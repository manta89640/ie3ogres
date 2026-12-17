// The game's NFTR fonts, laid out like CFontManager::drawTextTile4bpp (src/CFontManager.cpp).

const fonts = new Map();

export const ALIGN_LEFT = 0, ALIGN_CENTER = 1, ALIGN_RIGHT = 2;

class GameFont {
  constructor(json) {
    Object.assign(this, json);
    this.bits = Uint8Array.from(atob(json.bitmaps), c => c.charCodeAt(0));
    this.charSpacing = 1;
    this.lineSpacing = 1;
  }

  glyph(ch) {
    const entry = this.chars[ch];
    const index = entry ? entry[0] : this.alterIndex;
    const [left, glyphWidth, charWidth] = this.widths[index];
    return { index, left, glyphWidth, charWidth, known: !!entry };
  }

  lineWidth(chars, start = 0) {
    let width = 0, widest = 0;
    for (let i = start; i < chars.length && chars[i] !== "\n"; i++) {
      const w = this.glyph(chars[i]).charWidth;
      if (w !== 0 && width !== 0) width += this.charSpacing;
      width += w;
      widest = Math.max(widest, width);
    }
    return widest;
  }

  textWidth(text) {
    return Math.max(0, ...String(text).split("\n").map(line => this.lineWidth([...line])));
  }

  charPosX(indent, maxWidth, chars, start, align) {
    if (indent < 0 || indent > maxWidth) return 0;
    if (align === ALIGN_LEFT) return indent;
    const room = maxWidth - indent;
    const width = this.lineWidth(chars, start);
    if (width > room) return indent;
    return align === ALIGN_CENTER ? indent + (room >> 1) - (width >> 1) : indent + room - 1 - width;
  }

  // Returns the glyph boxes in canvas coordinates; plot(x, y, value) receives each set pixel.
  layout(text, { indent = 0, y = 0, align = ALIGN_LEFT, maxWidth = 256, maxHeight = 192 } = {}) {
    const chars = [...String(text)];
    const height = this.cellHeight;
    let x = this.charPosX(indent, maxWidth, chars, 0, align);
    const boxes = [];
    if (y < 0) return boxes;
    for (let i = 0; i < chars.length; i++) {
      if (chars[i] === "\n") {
        x = this.charPosX(indent, maxWidth, chars, i + 1, align);
        y += height + this.lineSpacing;
        continue;
      }
      const g = this.glyph(chars[i]);
      if (x + g.charWidth > maxWidth) {
        x = this.charPosX(indent, maxWidth, chars, i, align);
        y += height + this.lineSpacing;
      }
      if (y + height > maxHeight) break;
      boxes.push({ x, y, glyph: g, ch: chars[i] });
      x += g.charWidth + this.charSpacing;
    }
    return boxes;
  }

  drawGlyph(glyph, x, y, plot) {
    const visible = glyph.charWidth - glyph.left;
    const rowBits = this.cellWidth * this.bpp;
    const base = glyph.index * this.cellSize * 8;
    const max = (1 << this.bpp) - 1;
    for (let py = 0; py < this.cellHeight; py++) {
      for (let px = 0; px < visible && px < this.cellWidth; px++) {
        const bit = base + py * rowBits + px * this.bpp;
        const value = (this.bits[bit >> 3] >> (8 - this.bpp - (bit & 7))) & max;
        if (value) plot(x + glyph.left + px, y + py, value);
      }
    }
  }
}

export async function loadFont(name) {
  if (!fonts.has(name)) {
    fonts.set(name, fetch(`/api/mockup/font?name=${name}`).then(r => r.json()).then(json => new GameFont(json)));
  }
  return fonts.get(name);
}

export async function loadFonts(names) {
  const list = await Promise.all(names.map(loadFont));
  return Object.fromEntries(names.map((n, i) => [n, list[i]]));
}
