// Pre-match "Player Intro" screens: VS card and formation lineup (overlay 85 bottom, overlay 122 top).

import { ALIGN_CENTER, loadFont } from "./font.js";
import { loadPng } from "./png.js";
import { loadTable, playerByUnitNo } from "./gamedata.js";
import { tiles } from "./screen.js";

const png = name => loadPng(name).catch(() => null);
const code8 = n => String(n).padStart(8, "0");
const teamKey = team => team.teamNameNoNext || team.teamNo;

/* The 64x64 body picture of a player in the team's home kit, as src/archive.cpp builds its code. */
async function bodyPicture(player, team) {
  const wearset = (await loadTable("wearset")).entries;
  const wear = wearset[(team.wearNoNext || team.wearNo) + 0];
  if (!wear) return null;
  const code = wear.teamNo * 1000000 + wear.type * 10000 + player.bodyType * 100 + player.bodyNo;
  return png(`face2d/fab/fab${code8(code)}.png`);
}

async function lineup(screen, team, entries, side, icons, plate) {
  const font = await loadFont("FONT8");
  for (const [role, x, y] of entries) {
    if (!role) continue;
    const member = team.members.find(m => m.unitNo && m.rosterSlot === role);
    const player = member && playerByUnitNo(member.unitNo);
    if (!player) continue;
    const px = x * 8, py = y * 8;
    const body = await bodyPicture(player, team);
    if (body) screen.blit(body, { x: px, y: py });
    const face = await png(`face2d/fac/fac${code8(player.faceNo2D * 100)}.png`);
    if (face) screen.blit(face, { x: px, y: py });
    if (player.element >= 1 && player.element <= 4) tiles(screen, icons, 4 * (player.element - 1), x, y + 7, 2, 2);
    if (plate) screen.blit(plate, { x: px + 16, y: py + 56 });
    screen.text(font, player.nickname, { originX: px + 16, originY: py + 56, y: 4, align: ALIGN_CENTER, maxWidth: 48, maxHeight: 16, color: [246, 246, 246] });
    screen.region(px, py, 64, 72, () => focusRosterSlot(team, role), `Roster slot ${role}: ${player.nickname}`);
  }
}

function focusRosterSlot(team, role) {
  const rows = document.querySelectorAll("#detail table.data tr");
  const index = team.members.findIndex(m => m.rosterSlot === role);
  const row = rows[index + 1];
  if (row) { row.scrollIntoView({ block: "center", behavior: "smooth" }); row.classList.remove("mockup-flash"); void row.offsetWidth; row.classList.add("mockup-flash"); }
}

export const teamScreens = [
  {
    id: "intro-formation",
    label: "Pre-match formation",
    async draw(top, bottom, team) {
      const record = (await loadTable("pintro")).entries[team.fmtNormal];
      const [topBg, bottomBg, icons, bar, plate] = await Promise.all([
        png("pic2d/SPSPIn/PO_B00.png"), png("pic2d/MPSPIn/PO_B01.png"), png("pic2d/MPSPIn/PO_I00.png"),
        png(`pic2d/team/po_s/po_s${code8(teamKey(team))}.png`), png("pic2d/team/po_w/po_w00000001.png"),
      ]);
      top.blit(topBg, { opaque: true });
      bottom.blit(bottomBg, { opaque: true });
      if (bar) bottom.blit(bar, { x: 0, y: 160 });
      bottom.region(56, 160, 144, 32, "teamNameNoNext", "Team name / emblem bar");
      if (!record) return `No pintro.dat row ${team.fmtNormal} for this formation.`;
      const header = [];
      for (let i = 0; i < 6; i++) header.push(record.header.slice(i * 7, i * 7 + 3));
      await lineup(bottom, team, header, "bottom", icons, plate);
      await lineup(top, team, [0, 1, 2, 3, 4, 5].map(i => record[`slot${i}`]), "top", icons, plate);
      return `Formation intro before kick-off: players by roster slot at the positions of pintro.dat row ${team.fmtNormal} (fmtNormal). Body pictures use the kit's default palette.`;
    },
  },
  {
    id: "intro-vs",
    label: "Pre-match VS card",
    async draw(top, bottom, team) {
      const [left, right, emblem, name] = await Promise.all([
        png("pic2d/MPSPIn/PO_B02_1.png"), png("pic2d/MPSPIn/PO_B02_2.png"),
        png(`pic2d/team/po_e/po_e${code8(teamKey(team))}.png`), png(`pic2d/team/po_n/po_n${code8(teamKey(team))}.png`),
      ]);
      top.fill([0, 0, 0]);
      bottom.blit(left, { opaque: true });
      if (right) bottom.blit(right, { x: 256 - right.width, y: 0 });
      if (emblem) bottom.blit(emblem, { x: 24, y: 48 });
      if (name) bottom.blit(name, { x: 8, y: 128 });
      bottom.region(8, 48, 112, 112, "teamNameNoNext", "Emblem and name");
      return "VS card: this team on the left (blue) side. Emblem and name are pre-rendered per team (pic2d/team/po_e, po_n).";
    },
  },
];
