// Indexed PNG decoder: keeps palette indices so sprites can treat index 0 as transparent.

const cache = new Map();

async function inflate(bytes) {
  const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream("deflate"));
  return new Uint8Array(await new Response(stream).arrayBuffer());
}

function unfilter(raw, width, height, bitDepth) {
  const stride = Math.ceil(width * bitDepth / 8);
  const bpp = Math.max(1, bitDepth >> 3);
  const out = new Uint8Array(stride * height);
  for (let y = 0; y < height; y++) {
    const filter = raw[y * (stride + 1)];
    const src = y * (stride + 1) + 1;
    const row = y * stride;
    const prev = row - stride;
    for (let x = 0; x < stride; x++) {
      const a = x >= bpp ? out[row + x - bpp] : 0;
      const b = y > 0 ? out[prev + x] : 0;
      const c = x >= bpp && y > 0 ? out[prev + x - bpp] : 0;
      let v = raw[src + x];
      if (filter === 1) v += a;
      else if (filter === 2) v += b;
      else if (filter === 3) v += (a + b) >> 1;
      else if (filter === 4) {
        const p = a + b - c, pa = Math.abs(p - a), pb = Math.abs(p - b), pc = Math.abs(p - c);
        v += pa <= pb && pa <= pc ? a : pb <= pc ? b : c;
      }
      out[row + x] = v & 0xFF;
    }
  }
  return { data: out, stride };
}

export async function decodePng(buffer) {
  const bytes = new Uint8Array(buffer);
  const view = new DataView(buffer);
  let offset = 8, width = 0, height = 0, bitDepth = 8, colorType = 3, palette = [];
  const idat = [];
  while (offset < bytes.length) {
    const length = view.getUint32(offset);
    const type = String.fromCharCode(...bytes.subarray(offset + 4, offset + 8));
    const body = bytes.subarray(offset + 8, offset + 8 + length);
    if (type === "IHDR") {
      width = view.getUint32(offset + 8);
      height = view.getUint32(offset + 12);
      bitDepth = body[8];
      colorType = body[9];
    } else if (type === "PLTE") {
      for (let i = 0; i < length; i += 3) palette.push([body[i], body[i + 1], body[i + 2]]);
    } else if (type === "IDAT") idat.push(body);
    else if (type === "IEND") break;
    offset += 12 + length;
  }
  if (colorType !== 3) throw new Error("only indexed PNGs are supported");
  const raw = await inflate(new Uint8Array(await new Blob(idat).arrayBuffer()));
  const { data, stride } = unfilter(raw, width, height, bitDepth);
  const indices = new Uint8Array(width * height);
  const perByte = 8 / bitDepth, mask = (1 << bitDepth) - 1;
  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      const byte = data[y * stride + Math.floor(x / perByte)];
      const shift = 8 - bitDepth * (x % perByte + 1);
      indices[y * width + x] = bitDepth === 8 ? byte : (byte >> shift) & mask;
    }
  }
  return { width, height, indices, palette };
}

export function loadPng(path) {
  if (!cache.has(path)) {
    cache.set(path, fetch(`/api/mockup/png?path=${encodeURIComponent(path)}`)
      .then(res => (res.ok ? res.arrayBuffer() : Promise.reject(new Error(`${path}: ${res.status}`))))
      .then(decodePng)
      .catch(() => null));
  }
  return cache.get(path);
}

export function forgetPngs() {
  cache.clear();
}
