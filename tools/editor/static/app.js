"use strict";

const S = {
  meta: null,
  data: null,
  tab: "players",
  selected: { players: 1, commands: 1, teams: 1 },
  filters: { players: {}, commands: {}, teams: {} },
  search: { players: "", commands: "", teams: "" },
  dirty: false,
};

const $ = (sel, root = document) => root.querySelector(sel);
const el = (tag, attrs = {}, ...children) => {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v === undefined || v === null || v === false) continue;
    if (k === "class") node.className = v;
    else if (k.startsWith("on")) node.addEventListener(k.slice(2), v);
    else if (k === "value") node.value = v;
    else if (v === true) node.setAttribute(k, "");
    else node.setAttribute(k, v);
  }
  for (const child of children.flat()) {
    if (child === null || child === undefined || child === false) continue;
    node.append(child instanceof Node ? child : document.createTextNode(String(child)));
  }
  return node;
};

async function api(path, body) {
  const res = await fetch(path, body === undefined ? {} : {
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body),
  });
  const json = await res.json();
  if (!res.ok) throw Object.assign(new Error((json.errors || ["request failed"]).join("\n")), { errors: json.errors });
  return json;
}

function setStatus(text, cls = "") {
  const s = $("#status");
  s.textContent = text;
  s.className = cls;
}

function markDirty() {
  S.dirty = true;
  $("#save").disabled = false;
  setStatus("Unsaved changes", "dirty");
}

/* ---------- lookups ---------- */

const playerByNo = () => {
  if (!S._players) S._players = new Map(S.data.players.filter(p => p.unitNo).map(p => [p.unitNo, p]));
  return S._players;
};
const invalidate = () => { S._players = null; };

function playerLabel(unitNo) {
  if (!unitNo) return "(empty)";
  const p = playerByNo().get(unitNo);
  if (p) return `${unitNo} ${p.fullname}`;
  if (S.data.npcUnitNos.includes(unitNo)) return `${unitNo} (NPC)`;
  return `${unitNo} (unknown)`;
}
function commandLabel(id) {
  const c = S.data.commands[id];
  if (!c) return `${id} (invalid)`;
  return `${id} ${c.name || "(unused)"}`;
}
function teamLabel(code) {
  const t = S.data.teams.find(t => t.code === code);
  return t ? `${code} ${t.name}` : `${code} (none)`;
}
const enumText = (key, v) => {
  const e = S.meta.enums[key];
  return e && e[v] !== undefined ? e[v] : v;
};

/* ---------- sjis check (server-exact, debounced) ---------- */

const sjisCache = new Map();
async function sjisInfo(text) {
  if (sjisCache.has(text)) return sjisCache.get(text);
  const info = await api("/api/sjis", { text });
  sjisCache.set(text, info);
  return info;
}

/* ---------- generic field rendering ---------- */

function fieldError(spec, value) {
  if (spec.type === "text") return null;
  const vals = spec.type === "list" ? value : [value];
  for (const v of vals) {
    if (!Number.isInteger(v)) return "must be a whole number";
    if (spec.min !== undefined && v < spec.min) return `min ${spec.min}`;
    if (spec.max !== undefined && v > spec.max) return `max ${spec.max}`;
  }
  return null;
}

function renderField(spec, record, onChange) {
  const value = record[spec.key];
  const wrap = el("div", { class: "field" + (spec.wide || spec.multiline ? " wide" : ""), title: spec.help || "" });
  wrap.append(el("label", {}, spec.label + (spec.unit ? ` (${spec.unit})` : "")));
  const err = el("div", { class: "err" });
  const hint = el("div", { class: "hint" }, spec.help && spec.type !== "flags" ? spec.help : "");
  const commit = v => {
    const e = fieldError(spec, v);
    wrap.classList.toggle("invalid", !!e);
    err.textContent = e || "";
    if (e) return;
    const old = record[spec.key];
    record[spec.key] = v;
    markDirty();
    if (onChange) onChange(v, old);
  };

  if (spec.type === "text") {
    const input = spec.multiline ? el("textarea", { rows: 3 }) : el("input", { type: "text" });
    input.value = value;
    const check = async () => {
      const info = await sjisInfo(input.value);
      const over = spec.bytes && info.bytes > spec.bytes;
      const msg = info.bad.length ? `not encodable in Shift-JIS: ${info.bad.join(" ")}` : over ? `${info.bytes}/${spec.bytes} bytes: too long` : "";
      wrap.classList.toggle("invalid", !!msg);
      err.textContent = msg;
      hint.textContent = spec.bytes ? `${info.bytes}/${spec.bytes} bytes` : `${info.bytes} bytes`;
      return !msg;
    };
    let timer;
    input.addEventListener("input", () => {
      clearTimeout(timer);
      timer = setTimeout(async () => {
        if (await check()) { record[spec.key] = input.value; markDirty(); if (onChange) onChange(input.value); }
      }, 150);
    });
    check();
    wrap.append(input);
  } else if (spec.type === "enum") {
    const sel = el("select");
    const opts = S.meta.enums[spec.enum];
    const keys = Object.keys(opts).map(Number);
    if (!keys.includes(value)) sel.append(el("option", { value }, `${value} (unknown)`));
    for (const k of keys) sel.append(el("option", { value: k }, `${k}: ${opts[k]}`));
    sel.value = value;
    sel.addEventListener("change", () => commit(Number(sel.value)));
    wrap.append(sel);
  } else if (spec.type === "flags") {
    const box = el("div", { class: "flags" });
    const raw = el("input", { type: "number", min: spec.min, max: spec.max, style: "width:80px" });
    raw.value = value;
    const bits = S.meta.enums[spec.enum] || {};
    const checks = [];
    for (const [bit, name] of Object.entries(bits)) {
      const cb = el("input", { type: "checkbox" });
      cb.checked = (value >> Number(bit)) & 1;
      cb.addEventListener("change", () => {
        const v = cb.checked ? (record[spec.key] | (1 << bit)) : (record[spec.key] & ~(1 << bit));
        raw.value = v;
        commit(v);
      });
      checks.push([bit, cb]);
      box.append(el("label", {}, cb, name));
    }
    raw.addEventListener("change", () => {
      const v = Number(raw.value);
      commit(v);
      for (const [bit, cb] of checks) cb.checked = (v >> bit) & 1;
    });
    box.prepend(raw);
    wrap.append(box);
  } else if (spec.type === "list") {
    const box = el("div", { class: "list-inputs" });
    value.forEach((v, i) => {
      const input = el("input", { type: "number", min: spec.min, max: spec.max, title: `[${i}]` });
      input.value = v;
      input.addEventListener("change", () => {
        const next = record[spec.key].slice();
        next[i] = Number(input.value);
        commit(next);
      });
      box.append(input);
    });
    wrap.append(box);
  } else if (spec.type === "ref") {
    wrap.append(refPicker(spec.ref, value, v => commit(v)));
  } else {
    const input = el("input", { type: "number", min: spec.min, max: spec.max, step: 1 });
    input.value = value;
    input.addEventListener("change", () => commit(input.value === "" ? NaN : Number(input.value)));
    wrap.append(input);
  }
  wrap.append(err, hint);
  return wrap;
}

function refOptions(kind) {
  if (kind === "player") {
    const opts = [[0, "(empty)"]];
    for (const p of S.data.players) if (p.unitNo) opts.push([p.unitNo, `${p.unitNo} ${p.fullname} ${p.furiganaName}`]);
    for (const n of S.data.npcUnitNos) opts.push([n, `${n} (NPC)`]);
    return opts;
  }
  if (kind === "command") return S.data.commands.map(c => [c.id, `${c.id} ${c.name || "(unused)"}`]);
  if (kind === "team") return S.data.teams.map(t => [t.code, `${t.code} ${t.name}`]);
  return [];
}

function refPicker(kind, value, onPick) {
  const label = { player: playerLabel, command: commandLabel, team: teamLabel }[kind];
  const wrap = el("div", { class: "picker" });
  const input = el("input", { type: "text" });
  input.value = label(value);
  let list = null;
  const close = () => { if (list) { list.remove(); list = null; } };
  const open = () => {
    close();
    const q = input.value.trim().toLowerCase();
    const all = refOptions(kind);
    const hits = (q === "" || q === label(value).toLowerCase() ? all : all.filter(([, t]) => t.toLowerCase().includes(q))).slice(0, 200);
    list = el("div", { class: "picker-list" });
    for (const [v, t] of hits) {
      list.append(el("div", { onmousedown: e => { e.preventDefault(); value = v; input.value = label(v); close(); onPick(v); } }, t));
    }
    wrap.append(list);
  };
  input.addEventListener("focus", () => { input.select(); open(); });
  input.addEventListener("input", open);
  input.addEventListener("blur", () => { close(); input.value = label(value); });
  wrap.append(input);
  return wrap;
}

function renderGroups(fields, record, onChange) {
  const groups = new Map();
  for (const spec of fields) {
    if (spec.hidden) continue;
    if (!groups.has(spec.group)) groups.set(spec.group, []);
    groups.get(spec.group).push(spec);
  }
  const out = [];
  for (const [name, specs] of groups) {
    const grid = el("div", { class: "grid" });
    for (const spec of specs) grid.append(renderField(spec, record, (v, old) => onChange && onChange(spec, v, old)));
    out.push(el("fieldset", {}, el("legend", {}, name), grid));
  }
  return out;
}

/* ---------- references ---------- */

function playerRefs(unitNo) {
  const refs = [];
  if (!unitNo) return refs;
  for (const t of S.data.teams) {
    t.members.forEach((m, i) => { if (m.unitNo === unitNo) refs.push({ kind: "team", code: t.code, text: `Team ${t.code} ${t.name}: roster slot ${i + 1}` }); });
    if (t.captainUnitNo === unitNo) refs.push({ kind: "team", code: t.code, text: `Team ${t.code} ${t.name}: captain` });
  }
  S.data.unitChange.forEach((c, i) => {
    if (c.fromUnitNo === unitNo || c.toUnitNo === unitNo) refs.push({ kind: "fixed", text: `unitchange.json entry ${i} (${c.fromUnitNo} -> ${c.toUnitNo})` });
  });
  return refs;
}

function commandRefs(id) {
  const refs = [];
  for (const p of S.data.players) {
    if (!p.unitNo) continue;
    for (let k = 0; k < 4; k++) if (p[`learn${k}Command`] === id) refs.push({ kind: "player", unitNo: p.unitNo, slot: k, text: `${p.unitNo} ${p.fullname}: learn slot ${k + 1} (Lv ${p[`learn${k}Level`]})` });
  }
  (S.data.commandRefs[id] || []).forEach(text => refs.push({ kind: "fixed", text }));
  return refs;
}

function teamRefs(code) {
  return (S.data.teamRefs[code] || []).map(text => ({ kind: "fixed", text }));
}

function refList(refs) {
  if (!refs.length) return el("p", { class: "note" }, "Nothing references this entry.");
  return el("ul", { class: "refs" }, refs.map(r => el("li", {}, r.kind === "team"
    ? el("a", { class: "jump", onclick: () => jump("teams", S.data.teams.findIndex(t => t.code === r.code)) }, r.text)
    : r.kind === "player"
      ? el("a", { class: "jump", onclick: () => jump("players", S.data.players.findIndex(p => p.unitNo === r.unitNo)) }, r.text)
      : r.text)));
}

function confirmDialog(title, body, okText = "OK") {
  return new Promise(resolve => {
    const d = $("#dialog");
    $("#dialog-title").textContent = title;
    $("#dialog-body").replaceChildren(...[body].flat());
    $("#dialog-ok").textContent = okText;
    d.onclose = () => resolve(d.returnValue === "ok");
    d.showModal();
  });
}

function jump(tab, index) {
  if (index < 0) return;
  S.selected[tab] = index;
  switchTab(tab);
}

/* ---------- tabs ---------- */

const TABS = {};

function switchTab(tab) {
  S.tab = tab;
  for (const b of document.querySelectorAll("#tabs button")) b.classList.toggle("active", b.dataset.tab === tab);
  const t = TABS[tab];
  $("#search").value = S.search[tab] || "";
  $("#list-pane").style.display = t.noList ? "none" : "";
  for (const id of ["add", "duplicate", "delete"]) $("#" + id).style.display = t[id] ? "" : "none";
  renderFilters();
  renderList();
  renderDetail();
}

function renderFilters() {
  const t = TABS[S.tab];
  const box = $("#filters");
  box.replaceChildren();
  for (const f of t.filters || []) {
    const sel = el("select", { onchange: () => { S.filters[S.tab][f.key] = sel.value; renderList(); } });
    sel.append(el("option", { value: "" }, f.label + ": all"));
    for (const [v, text] of f.options()) sel.append(el("option", { value: v }, text));
    sel.value = S.filters[S.tab][f.key] || "";
    box.append(sel);
  }
}

function renderList() {
  const t = TABS[S.tab];
  if (t.noList) return;
  const q = (S.search[S.tab] || "").trim().toLowerCase();
  const items = t.items();
  const ul = $("#list");
  ul.replaceChildren();
  let shown = 0;
  items.forEach((item, index) => {
    if (q && !t.searchText(item).toLowerCase().includes(q)) return;
    for (const f of t.filters || []) {
      const v = S.filters[S.tab][f.key];
      if (v !== undefined && v !== "" && !f.test(item, v)) return;
    }
    shown++;
    const row = t.row(item);
    const li = el("li", { class: (index === S.selected[S.tab] ? "selected" : "") + (row.empty ? " empty" : ""), onclick: () => { S.selected[S.tab] = index; renderList(); renderDetail(); } },
      el("span", { class: "id" }, row.id), el("span", { class: "name" }, row.name), el("span", { class: "tag" }, row.tag || ""));
    ul.append(li);
  });
  $("#count").textContent = `${shown} of ${items.length}`;
  const sel = ul.querySelector(".selected");
  if (sel) sel.scrollIntoView({ block: "nearest" });
}

function renderDetail() {
  const t = TABS[S.tab];
  const detail = $("#detail");
  detail.replaceChildren();
  const item = t.noList ? null : t.items()[S.selected[S.tab]];
  if (!t.noList && !item) { detail.append(el("p", { class: "note" }, "Select an entry.")); return; }
  t.detail(detail, item);
}

/* ---------- players ---------- */

TABS.players = {
  add: true, duplicate: true, delete: true,
  items: () => S.data.players,
  searchText: p => `${p.unitNo} ${p.fullname} ${p.nickname} ${p.furiganaName}`,
  row: p => ({ id: p.unitNo || "-", name: p.unitNo ? p.fullname : "empty slot", tag: p.unitNo ? enumText("position", p.position) + " " + enumText("element", p.element) : "", empty: !p.unitNo }),
  filters: [
    { key: "used", label: "Rows", options: () => [["1", "players only"], ["0", "empty slots"]], test: (p, v) => (v === "1") === !!p.unitNo },
    { key: "element", label: "Element", options: () => Object.entries(S.meta.enums.element), test: (p, v) => p.element === Number(v) },
    { key: "position", label: "Position", options: () => Object.entries(S.meta.enums.position), test: (p, v) => p.position === Number(v) },
    { key: "gender", label: "Gender", options: () => Object.entries(S.meta.enums.gender), test: (p, v) => p.gender === Number(v) },
  ],
  detail(root, p) {
    root.append(el("h2", {}, p.unitNo ? p.fullname : "Empty slot", el("small", {}, `unitNo ${p.unitNo} · row ${S.data.players.indexOf(p)}`)));
    if (!p.unitNo) root.append(el("p", { class: "note" }, "Rows with unitNo 0 are unused slots after the sorted players; give it a unitNo to turn it into a player."));
    root.append(...renderGroups(S.meta.playerFields, p, (spec, v, old) => {
      if (spec.key === "unitNo") renameUnitNo(old, v);
      if (["fullname", "unitNo", "position", "element"].includes(spec.key)) renderList();
    }));
    root.append(learnsetPanel(p));
    root.append(el("fieldset", {}, el("legend", {}, "Referenced by"), refList(playerRefs(p.unitNo))));
  },
};

function learnsetPanel(p) {
  const rows = [];
  for (let k = 0; k < 4; k++) {
    const levelSpec = S.meta.playerLearnFields.find(f => f.key === `learn${k}Level`);
    const flagSpec = S.meta.playerLearnFields.find(f => f.key === `learn${k}Grade`);
    const cmd = p[`learn${k}Command`];
    rows.push(el("tr", {},
      el("td", {}, k + 1),
      el("td", {}, refPicker("command", cmd, v => { p[`learn${k}Command`] = v; markDirty(); renderDetail(); })),
      el("td", { class: "num" }, renderField(levelSpec, p)),
      el("td", {}, renderField(flagSpec, p)),
      el("td", {}, cmd ? el("a", { class: "jump", onclick: () => jump("commands", cmd) }, "open") : "")));
  }
  return el("fieldset", {}, el("legend", {}, "Hissatsu learned"),
    el("p", { class: "note" }, S.meta.notes.learnset),
    el("table", { class: "data" }, el("tr", {}, el("th", {}, "#"), el("th", {}, "Hissatsu"), el("th", {}, "Level"), el("th", {}, "Start grade"), el("th", {})), rows));
}

function renameUnitNo(oldNo, newNo) {
  invalidate();
  if (!oldNo) return;
  for (const t of S.data.teams) {
    for (const m of t.members) if (m.unitNo === oldNo) m.unitNo = newNo;
    if (t.captainUnitNo === oldNo) t.captainUnitNo = newNo;
  }
}

function nextFreeUnitNo() {
  const used = new Set([...S.data.players.map(p => p.unitNo), ...S.data.npcUnitNos]);
  let n = Math.max(...S.data.players.map(p => p.unitNo)) + 1;
  while (used.has(n) && n <= S.meta.limits.maxUnitNo) n++;
  if (n > S.meta.limits.maxUnitNo) for (n = 1; used.has(n); n++);
  return n;
}

function addPlayer(source) {
  const players = S.data.players;
  const template = structuredClone(source || S.data.emptyPlayer);
  template.unitNo = nextFreeUnitNo();
  if (!source) Object.assign(template, { fullname: "新しい選手", nickname: "しんじん", furiganaName: "あたらしい　せんしゅ" });
  const emptyIndex = players.findIndex((p, i) => i > 0 && !p.unitNo);
  let index;
  if (emptyIndex >= 0) { players[emptyIndex] = template; index = emptyIndex; } else { players.push(template); index = players.length - 1; }
  invalidate();
  S.selected.players = index;
  markDirty();
  setStatus(`Added player ${template.unitNo}` + (emptyIndex >= 0 ? " in an empty slot" : " as a new row"), "dirty");
  renderList(); renderDetail();
}

async function deletePlayer(p) {
  if (!p.unitNo) return;
  const refs = playerRefs(p.unitNo);
  const blocked = refs.some(r => r.kind === "fixed");
  const ok = await confirmDialog(`Delete ${p.fullname} (${p.unitNo})?`, [
    el("p", {}, "References:"), refList(refs),
    el("p", { class: "note" }, blocked ? "unitchange.json still names this player; edit that table first." : "Roster entries and captain references are cleared. The row becomes an empty slot at the end of the table, so the table keeps its size; later players move up one row, which shifts their per-row flags in existing save files (new games are fine). Scripts and binary tables are not scanned."),
  ], blocked ? "Close" : "Delete");
  if (!ok || blocked) return;
  for (const t of S.data.teams) {
    for (const m of t.members) if (m.unitNo === p.unitNo) Object.assign(m, structuredClone(S.data.emptyMember));
    if (t.captainUnitNo === p.unitNo) t.captainUnitNo = 0;
  }
  const i = S.data.players.indexOf(p);
  S.data.players[i] = structuredClone(S.data.emptyPlayer);
  invalidate();
  markDirty();
  renderList(); renderDetail();
}

/* ---------- commands ---------- */

TABS.commands = {
  add: true, duplicate: true, delete: true,
  items: () => S.data.commands,
  searchText: c => `${c.id} ${c.name}`,
  row: c => ({ id: c.id, name: c.name || "unused", tag: c.name ? enumText("category", c.category) : "", empty: !c.name && !c.category }),
  filters: [
    { key: "used", label: "Slots", options: () => [["1", "used"], ["0", "unused"]], test: (c, v) => (v === "1") === isCommandUsed(c) },
    { key: "category", label: "Category", options: () => Object.entries(S.meta.enums.category), test: (c, v) => c.category === Number(v) },
    { key: "element", label: "Element", options: () => Object.entries(S.meta.enums.element), test: (c, v) => c.element === Number(v) },
  ],
  detail(root, c) {
    root.append(el("h2", {}, c.name || "Unused slot", el("small", {}, `ID ${c.id}`)));
    root.append(...renderGroups(S.meta.commandFields, c, spec => { if (["name", "category"].includes(spec.key)) renderList(); }));
    root.append(el("fieldset", {}, el("legend", {}, "Learned by / referenced by"), refList(commandRefs(c.id))));
    root.append(el("fieldset", {}, el("legend", {}, "Animation"),
      el("p", { class: "note" }, "The act script code above selects the act script and the camera, effect, ball and motion archives named after it."),
      el("button", { onclick: () => { S.animCommand = c.id; switchTab("animation"); } }, "Open animation editor")));
  },
};

const isCommandUsed = c => !!(c.name || c.category);

function addCommand(source) {
  const free = S.data.commands.find(c => c.id > 0 && !isCommandUsed(c));
  if (!free) { alert(`All ${S.data.commands.length} hissatsu slots are in use; the game caps IDs at ${S.data.commands.length}. Delete one first.`); return; }
  const id = free.id;
  const template = structuredClone(source || S.data.blankCommand);
  if (!source) template.name = "新しい必殺技";
  Object.assign(free, template, { id });
  markDirty();
  S.selected.commands = id;
  setStatus(`Hissatsu created in free slot ${id}`, "dirty");
  renderList(); renderDetail();
}

async function deleteCommand(c) {
  if (c.id === 0) return;
  const refs = commandRefs(c.id);
  const ok = await confirmDialog(`Delete hissatsu ${c.id} ${c.name}?`, [
    el("p", {}, "References:"), refList(refs),
    el("p", { class: "note" }, "The slot is reset to an unused entry (the table always has 512). Player learn slots that point here are cleared. Animation archives are left in place."),
  ], "Delete");
  if (!ok) return;
  for (const r of refs) if (r.kind === "player") {
    const p = playerByNo().get(r.unitNo);
    Object.assign(p, { [`learn${r.slot}Command`]: 0, [`learn${r.slot}Level`]: 0, [`learn${r.slot}Grade`]: 0 });
  }
  Object.assign(c, structuredClone(S.data.blankCommand), { id: c.id });
  markDirty();
  renderList(); renderDetail();
}

/* ---------- teams ---------- */

TABS.teams = {
  add: true, duplicate: true, delete: true,
  items: () => S.data.teams,
  searchText: t => `${t.code} ${t.name} ` + t.members.map(m => playerByNo().get(m.unitNo)?.fullname || "").join(" "),
  row: t => ({ id: t.code, name: t.name || "(no name)", tag: `${t.members.filter(m => m.unitNo).length} players` }),
  detail(root, t) {
    root.append(el("h2", {}, t.name || "(no name)", el("small", {}, `team ${t.code}`)));
    root.append(...renderGroups(S.meta.teamFields, t, spec => { if (spec.key === "name") renderList(); }));
    root.append(rosterPanel(t));
    root.append(tacticsPanel(t));
    root.append(el("fieldset", {}, el("legend", {}, "Referenced by"), refList(teamRefs(t.code))));
  },
};

function rosterPanel(t) {
  const memberFields = S.meta.memberFields.filter(f => f.key !== "unitNo" && !f.hidden);
  const head = el("tr", {}, el("th", {}, "#"), el("th", {}, "Player"), memberFields.map(f => el("th", { title: f.help || "" }, f.label)), el("th", {}));
  const rows = t.members.map((m, i) => el("tr", {},
    el("td", {}, i + 1),
    el("td", {}, refPicker("player", m.unitNo, v => { m.unitNo = v; markDirty(); renderDetail(); renderList(); })),
    memberFields.map(f => el("td", { class: "num" }, compactInput(f, m))),
    el("td", {}, m.unitNo ? el("button", { onclick: () => { Object.assign(m, structuredClone(S.data.emptyMember)); markDirty(); renderDetail(); } }, "Remove") : "")));
  const add = el("button", { onclick: () => addToRoster(t) }, "Add player to roster");
  return el("fieldset", {}, el("legend", {}, `Roster (${t.members.filter(m => m.unitNo).length}/${t.members.length})`),
    el("p", { class: "note" }, S.meta.notes.roster), add, el("table", { class: "data" }, head, rows));
}

function tacticsPanel(t) {
  const names = S.data.tactics;
  const rows = t.tactics.map((entry, i) => {
    const sel = el("select", { onchange: () => { entry.tacticsId = Number(sel.value); markDirty(); } });
    sel.append(el("option", { value: 0 }, "0: none"), el("option", { value: -1 }, "-1: none"));
    for (const [id, name] of Object.entries(names)) if (Number(id) > 0) sel.append(el("option", { value: id }, `${id}: ${name || "(unused)"}`));
    if (![...sel.options].some(o => Number(o.value) === entry.tacticsId)) sel.append(el("option", { value: entry.tacticsId }, entry.tacticsId));
    sel.value = entry.tacticsId;
    return el("tr", {}, el("td", {}, i + 1), el("td", {}, sel));
  });
  return el("fieldset", {}, el("legend", {}, "Hissatsu tactics"),
    el("p", { class: "note" }, "Up to 8 tacticscmd entries the CPU team can use."), el("table", { class: "data" }, rows));
}

function compactInput(spec, record) {
  if (spec.type === "enum") {
    const sel = el("select", { onchange: () => { record[spec.key] = Number(sel.value); markDirty(); } });
    const opts = S.meta.enums[spec.enum];
    if (opts[record[spec.key]] === undefined) sel.append(el("option", { value: record[spec.key] }, record[spec.key]));
    for (const [k, v] of Object.entries(opts)) sel.append(el("option", { value: k }, `${k}: ${v}`));
    sel.value = record[spec.key];
    return sel;
  }
  const input = el("input", { type: "number", min: spec.min, max: spec.max });
  input.value = record[spec.key];
  input.addEventListener("change", () => {
    const v = Number(input.value);
    const e = fieldError(spec, v);
    input.style.borderColor = e ? "var(--danger)" : "";
    input.title = e || "";
    if (!e) { record[spec.key] = v; markDirty(); }
  });
  return input;
}

function nextRosterSlot(t) {
  const used = new Set(t.members.filter(m => m.unitNo).map(m => m.rosterSlot));
  for (let s = 1; s <= 16; s++) if (!used.has(s)) return s;
  return 0;
}

function addToRoster(t) {
  if (t.members.filter(m => m.unitNo).length >= S.meta.limits.maxRosterPlayers) { alert(`The CPU side loads at most ${S.meta.limits.maxRosterPlayers} players.`); return; }
  const slot = t.members.findIndex(m => !m.unitNo);
  if (slot < 0) { alert("The roster is full (32 slots)."); return; }
  const used = new Set(t.members.map(m => m.uniformNo));
  let uniform = 1;
  while (used.has(uniform)) uniform++;
  Object.assign(t.members[slot], structuredClone(S.data.emptyMember), { unitNo: 0, uniformNo: uniform, rosterSlot: nextRosterSlot(t) });
  markDirty();
  renderDetail();
  const pickers = document.querySelectorAll("#detail table.data tr")[slot + 1]?.querySelector(".picker input");
  if (pickers) pickers.focus();
}

function addTeam(source) {
  const code = Math.max(...S.data.teams.map(t => t.code)) + 1;
  const team = structuredClone(source || S.data.blankTeam);
  team.code = code;
  team.teamNo = code;
  if (!source) team.name = "新チーム";
  S.data.teams.push(team);
  S.data.teams.sort((a, b) => a.code - b.code);
  S.selected.teams = S.data.teams.indexOf(team);
  markDirty();
  renderList(); renderDetail();
}

async function deleteTeam(t) {
  const refs = teamRefs(t.code);
  const ok = await confirmDialog(`Delete team ${t.code} ${t.name}?`, [
    el("p", {}, "References:"), refList(refs),
    refs.length ? el("p", { class: "warn" }, "These references are not updated: matches and tables that name this team would load nothing.") : null,
  ], "Delete");
  if (!ok) return;
  S.data.teams.splice(S.data.teams.indexOf(t), 1);
  S.selected.teams = Math.min(S.selected.teams, S.data.teams.length - 1);
  markDirty();
  renderList(); renderDetail();
}

/* ---------- actions ---------- */

async function save() {
  setStatus("Saving...");
  try {
    const res = await api("/api/save", S.data);
    S.dirty = false;
    $("#save").disabled = true;
    setStatus(res.written.length ? `Saved: ${res.written.join(", ")}` : "Saved (no files changed)");
  } catch (e) {
    setStatus("Save failed", "dirty");
    await confirmDialog("Save failed", el("ul", {}, (e.errors || [e.message]).slice(0, 60).map(x => el("li", {}, x))), "OK");
  }
}

async function build() {
  if (S.dirty && !(await confirmDialog("Unsaved changes", el("p", {}, "Build uses the files on disk. Save first?"), "Save and build"))) return;
  if (S.dirty) await save();
  setStatus("Building ROM (make mod)...");
  const res = await api("/api/build", {});
  setStatus(res.ok ? "Build finished" : "Build failed", res.ok ? "" : "dirty");
  await confirmDialog(res.ok ? "Build finished" : "Build failed", el("pre", { class: "log" }, res.log), "OK");
}

async function init() {
  setStatus("Loading...");
  [S.meta, S.data] = await Promise.all([api("/api/meta"), api("/api/data")]);
  for (const b of document.querySelectorAll("#tabs button")) b.addEventListener("click", () => switchTab(b.dataset.tab));
  $("#search").addEventListener("input", e => { S.search[S.tab] = e.target.value; renderList(); });
  $("#save").addEventListener("click", save);
  $("#build").addEventListener("click", build);
  $("#add").addEventListener("click", () => ({ players: () => addPlayer(), commands: () => addCommand(), teams: () => addTeam() })[S.tab]());
  $("#duplicate").addEventListener("click", () => {
    const item = TABS[S.tab].items()[S.selected[S.tab]];
    if (!item) return;
    ({ players: () => item.unitNo && addPlayer(item), commands: () => isCommandUsed(item) && addCommand(item), teams: () => addTeam(item) })[S.tab]();
  });
  $("#delete").addEventListener("click", () => {
    const item = TABS[S.tab].items()[S.selected[S.tab]];
    if (item) ({ players: deletePlayer, commands: deleteCommand, teams: deleteTeam })[S.tab](item);
  });
  window.addEventListener("beforeunload", e => { if (S.dirty) { e.preventDefault(); e.returnValue = ""; } });
  document.addEventListener("keydown", e => { if ((e.metaKey || e.ctrlKey) && e.key === "s") { e.preventDefault(); if (S.dirty) save(); } });
  const hash = new URLSearchParams(location.hash.slice(1));
  const tab = TABS[hash.get("tab")] ? hash.get("tab") : "players";
  if (hash.has("sel")) S.selected[tab] = Number(hash.get("sel"));
  if (tab === "animation" && hash.has("sel")) S.animCommand = Number(hash.get("sel"));
  switchTab(tab);
  setStatus("Loaded");
}

window.addEventListener("DOMContentLoaded", init);
