// Player screens of the match pause menu: status (overlay 105/109, SMStat) and hissatsu list (overlay 95, SMSpCmd).

import { ALIGN_CENTER, loadFont } from "./font.js";
import { loadPng } from "./png.js";
import { statAt } from "./gamedata.js";
import { tiles } from "./screen.js";

const STAT = "pic2d/menu/SMStat/MSUP_";
const CMD = "pic2d/menu/SMSpCmd/SCUP_";
const POSITION_CELL = { 1: 1, 2: 2, 3: 3, 4: 0 };
const CATEGORY_CELL = { 5: 0, 6: 1, 7: 2, 8: 3, 9: 5 };
const STAT_GRID = [
  ["shoot", 12, 9, "Kick"], ["dribble", 12, 11, "Body"], ["pass", 12, 13, "Control"], ["defense", 12, 15, "Guard"],
  ["speed", 27, 9, "Speed"], ["luck", 27, 11, "Stamina"], ["guts", 27, 13, "Guts"],
];

const png = name => loadPng(name).catch(() => null);

/* Right-aligned digits ending at tile column `right`; each digit is entries 2d, 2d+1 (1x2 tiles), or 1 tile when small. */
function digits(screen, image, right, ty, value, max, small = false) {
  let v = Math.max(0, Math.min(max, Math.trunc(value)));
  let x = right;
  do {
    const d = v % 10;
    if (small) tiles(screen, image, d, x, ty, 1, 1);
    else tiles(screen, image, 2 * d, x, ty, 1, 2);
    v = Math.floor(v / 10);
    x--;
  } while (v > 0);
}

const slash = (screen, image, tx, ty) => tiles(screen, image, 20, tx, ty, 1, 2);

function uniformNo(player) {
  for (const team of S.data.teams || []) {
    const member = team.members?.find(m => m.unitNo === player.unitNo);
    if (member) return member.uniformNo;
  }
  return 0;
}

async function portrait(screen, player) {
  const face = await png(`face2d/fac/fac${String(player.faceNo2D * 100).padStart(8, "0")}.png`);
  if (face) screen.blit(face, { x: 8, y: 8 });
  screen.region(8, 8, 64, 64, "faceNo2D", "2D face");
}

const KANJI = /[\u4E00-\u9FFF]/;
const SPACE = "\u3000";
const MAIN_ONLY = [false, false];
/* Graphics::LoadTempPalette always puts debfont8's first four colours in palette row 0, so colour 3 is white. */
const ROW0_COLOUR3 = [248, 248, 248];

/* CFontManager::getNameFurigana: each half of the furigana is kept only if that half of the name has kanji. */
function nameFurigana(furigana, fullname) {
  const cut = fullname.indexOf(SPACE);
  const family = cut < 0 ? fullname : fullname.slice(0, cut), given = cut < 0 ? "" : fullname.slice(cut + 1);
  const keepFamily = KANJI.test(family), keepGiven = cut >= 0 && KANJI.test(given);
  const split = furigana.indexOf(SPACE);
  const blank = text => SPACE.repeat([...text].length);
  if (split < 0) return keepFamily ? furigana : blank(furigana);
  const head = furigana.slice(0, split), tail = furigana.slice(split + 1);
  return (keepFamily ? head : blank(head)) + SPACE + (keepGiven ? tail : blank(tail));
}

/* Status page (overlay 105): furigana, full name and nickname centred in a 96x40 canvas at tile (9,1), colour 3. */
async function statusName(screen, player) {
  const [small, large] = [await loadFont("FONT8"), await loadFont("FONT12")];
  const opts = { originX: 72, originY: 8, align: ALIGN_CENTER, maxWidth: 96, maxHeight: 40, color: ROW0_COLOUR3, subColors: MAIN_ONLY };
  screen.text(small, player.furiganaName, { ...opts, y: 1 });
  screen.text(large, player.fullname, { ...opts, y: 11 });
  screen.text(large, player.nickname, { ...opts, y: 25 });
  screen.region(72, 8, 96, 40, "fullname", "Name");
}

/* Hissatsu page (overlay 95): lines indented to centre in 96 px, or at 3 px when the full name has 8+ characters. */
async function hissatsuName(screen, player) {
  const [small, large] = [await loadFont("FONT8"), await loadFont("FONT12")];
  const long = [...player.fullname].length >= 8;
  const centre = (font, text) => (long ? 3 : Math.trunc((96 - font.textWidth(text)) / 2));
  const opts = { originX: 72, originY: 8, maxWidth: 160, maxHeight: 40, color: ROW0_COLOUR3, subColors: MAIN_ONLY };
  const furigana = nameFurigana(player.furiganaName, player.fullname);
  screen.text(small, furigana, { ...opts, y: 0, indent: centre(small, player.furiganaName) });
  screen.text(large, player.fullname, { ...opts, y: 12, indent: centre(large, player.fullname) });
  screen.text(large, player.nickname, { ...opts, y: 28, indent: Math.trunc((96 - large.textWidth(player.nickname)) / 2) });
  screen.region(72, 8, 96, 40, "fullname", "Name");
}

/* Graphics::DrawTextTileWithRuby as overlay 105 calls it: left-aligned from (4,2), ruby centred over its kanji. */
async function rubyText(screen, text, originX, originY, width, height, color) {
  const [small, large] = [await loadFont("FONT8"), await loadFont("FONT12")];
  const lineHeight = small.cellHeight + large.cellHeight + 2;
  text.split("\n").forEach((line, row) => {
    let x = 4;
    const y = 2 + row * lineHeight;
    for (const part of line.matchAll(/\[([^/\]]*)\/([^\]]*)\]|([^[]+)/g)) {
      const base = part[1] ?? part[3], ruby = part[2];
      const opts = { originX, originY, maxWidth: width, maxHeight: height, color, subColors: MAIN_ONLY };
      screen.text(large, base, { ...opts, indent: x, y: y + small.cellHeight });
      const w = large.textWidth(base) + 1;
      if (ruby) screen.text(small, ruby, { ...opts, indent: Math.max(0, x + Math.trunc((w - small.textWidth(ruby)) / 2)), y });
      x += w;
    }
  });
}

async function gpTp(screen, player, level, labels, gpDigits, tpDigits) {
  const [gp, tp] = [await statAt(player, "gp", level), await statAt(player, "tp", level)];
  tiles(screen, labels, 0, 9, 6, 3, 2);
  tiles(screen, labels, 6, 20, 6, 3, 2);
  digits(screen, gpDigits, 14, 6, gp, 999); slash(screen, gpDigits, 15, 6); digits(screen, gpDigits, 18, 6, gp, 999);
  digits(screen, tpDigits, 25, 6, tp, 999); slash(screen, tpDigits, 26, 6); digits(screen, tpDigits, 29, 6, tp, 999);
  screen.region(72, 48, 80, 16, "gpLv1", "GP");
  screen.region(160, 48, 80, 16, "tpLv1", "TP");
}

async function drawStatus(screen, player, level) {
  const [bg, f00, f03, f04, f07, f08, f09, f10, f11, f12, element] = await Promise.all([
    png("pic2d/menu/msup_bg02.png"), png(STAT + "F00.png"), png(STAT + "F03.png"), png(STAT + "F04.png"), png(STAT + "F07.png"),
    png(STAT + "F08.png"), png(STAT + "F09.png"), png(STAT + "F10.png"), png(STAT + "F11.png"), png(STAT + "F12.png"),
    player.element >= 1 && player.element <= 4 ? png(`${STAT}Z0${player.element}.png`) : null,
  ]);
  screen.blit(bg, { opaque: true });
  await portrait(screen, player);
  await statusName(screen, player);
  if (POSITION_CELL[player.position] !== undefined) tiles(screen, f09, POSITION_CELL[player.position] * 8, 26, 0, 4, 2);
  screen.region(208, 0, 32, 16, "position", "Position");
  tiles(screen, f12, player.gender === 2 ? 4 : 0, 21, 2, 2, 2);
  screen.region(168, 16, 16, 16, "gender", "Gender");
  tiles(screen, f08, 0, 22, 2, 2, 2);
  digits(screen, f10, 25, 2, level, 99);
  const no = uniformNo(player);
  if (no >= 1 && no <= 20) tiles(screen, f07, (no - 1) * 6, 23, 4, 3, 2);
  if (element) screen.blit(element, { x: 216, y: 32 });
  screen.region(216, 32, 24, 16, "element", "Element");
  await gpTp(screen, player, level, f11, f04, f03);
  for (const [key, right, ty, label] of STAT_GRID) {
    digits(screen, f00, right, ty, await statAt(player, key, level), 999);
    screen.region((right - 11) * 8, ty * 8, 96, 16, `${key}Lv1`, label);
  }
  if (player.description) {
    await rubyText(screen, player.description, 16, 144, 224, 48, ROW0_COLOUR3);
    screen.region(16, 144, 224, 48, "description", "Description");
  }
}

async function drawHissatsu(screen, player, level) {
  const names = ["BG00", "I00", "I01", "I02", "I03", "I04", "I08", "I09", "N00", "N01", "N02", "N04", "Z04"];
  const img = Object.fromEntries(await Promise.all(names.map(async n => [n, await png(`${CMD}${n}.png`)])));
  const element = player.element >= 1 && player.element <= 4 ? await png(`${CMD}Z0${player.element - 1}.png`) : null;
  screen.blit(img.BG00, { opaque: true });
  await portrait(screen, player);
  await hissatsuName(screen, player);
  tiles(screen, img.I00, 0, 22, 0, 2, 2);
  digits(screen, img.N02, 25, 0, level, 99);
  if (POSITION_CELL[player.position] !== undefined) tiles(screen, img.I03, POSITION_CELL[player.position] * 8, 26, 0, 4, 2);
  tiles(screen, img.I02, player.gender === 1 ? 0 : 4, 21, 4, 2, 2);
  const no = uniformNo(player);
  if (no >= 1 && no <= 20) tiles(screen, img.I04, (no - 1) * 6, 23, 4, 3, 2);
  if (element) screen.blit(element, { x: 216, y: 32 });
  await gpTp(screen, player, level, img.I01, img.N01, img.N00);
  const font = await loadFont("FONT12");
  for (let i = 0; i < 4; i++) {
    const row = 11 + 2 * i;
    const id = player[`learn${i}Command`];
    const cmd = id ? S.data.commands[id] : null;
    const learned = cmd && player[`learn${i}Level`] <= level;
    if (!learned) {
      tiles(screen, img.I09, 0, 18, row, 14, 2);
      tiles(screen, img.Z04, 4 * 6, 16, row, 3, 2);
    } else {
      const plate = await png(`pic2d/cmd/mbd_c/mbd_c${String(id).padStart(8, "0")}.png`);
      if (plate) screen.blit(plate, { x: 144, y: row * 8 });
      else screen.text(font, cmd.name || "", { originX: 150, originY: row * 8 + 2, maxWidth: 82, maxHeight: 16, color: [246, 8, 8] });
      const cell = CATEGORY_CELL[cmd.category];
      if (cell !== undefined) tiles(screen, img.Z04, cell * 6, 16, row, 3, 2);
      if (cmd.category !== 9) {
        const tp = Math.abs(cmd.tpCost || 0);
        tiles(screen, img.I08, 0, 29, row + 1, 1, 1);
        if (tp >= 10) digits(screen, img.N04, 30, row + 1, Math.floor(tp / 10) % 10, 9, true);
        digits(screen, img.N04, 31, row + 1, tp % 10, 9, true);
      }
    }
    screen.region(128, row * 8, 128, 16, `learn${i}Command`, `Hissatsu ${i + 1}`);
  }
}

export const playerScreens = [
  {
    id: "match-status",
    label: "Match menu: status / hissatsu",
    usesLevel: true,
    async draw(top, bottom, player, { level }) {
      await drawStatus(top, player, level);
      await drawHissatsu(bottom, player, level);
      return "Top: status screen (SMStat, overlay 105). Bottom: hissatsu list (SMSpCmd, overlay 95); both are top-screen pages in a match. Name plates are the game's pre-rendered images; a renamed or new hissatsu is drawn with the font.";
    },
  },
];
