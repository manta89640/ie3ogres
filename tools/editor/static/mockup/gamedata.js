// Game rules the screens need: stats at a level (FUN_0204e01c), table lookups.

const tables = new Map();

export function loadTable(name) {
  if (!tables.has(name)) tables.set(name, fetch(`/api/mockup/table?name=${name}`).then(r => r.json()));
  return tables.get(name);
}

export const STAT_KEYS = ["shoot", "dribble", "defense", "pass", "speed", "guts", "luck"];

export async function statAt(player, key, level) {
  const curves = (await loadTable("status_up")).entries;
  const lv1 = player[`${key}Lv1`], lv99 = player[`${key}Lv99`];
  const curve = curves[player[`${key}Curve`]]?.curve;
  if (!curve) return lv1;
  return lv1 + Math.trunc((lv99 - lv1) * curve[Math.max(0, Math.min(98, level - 1))] / 100);
}

export function commandById(id) {
  return S.data.commands[id] || null;
}

export function playerByUnitNo(unitNo) {
  return S.data.players.find(p => p.unitNo === unitNo) || null;
}

export function pad(value, width) {
  return String(value).padStart(width, " ");
}
