"use strict";

/* Act script editor for the Animation tab: structured tree view, raw text view, clip links and preview playback. */

const ACT = { catalog: null, byOp: new Map(), byName: new Map(), scripts: new Map(), code: null, view: "tree", selected: null, palette: "" };
const ARG_KINDS = ["int", "fixed", "str", "var", "ptr", "expr"];
const GROUP_COLORS = {
  flow: "#d9d2f2", variables: "#e8e2d0", expression: "#ece3f5", script: "#dfe7ee", camera: "#cfe0fb", player: "#f6e4c4",
  ball: "#d6efd1", effect: "#f8d6e2", screen: "#e2e2e2", sound: "#d4f0ef", match: "#f2dcd2", query: "#efeacb", other: "#eeeeee",
};

const ActEditor = {
  async ensureCatalog() {
    if (ACT.catalog) return;
    ACT.catalog = await api("/api/act/opcodes");
    for (const op of ACT.catalog.ops) { ACT.byOp.set(op.op, op); ACT.byName.set(op.name, op); }
  },

  panel() {
    const box = el("fieldset", { class: "act-panel" }, el("legend", {}, "Act script"));
    const codes = ANIM.list.scripts.map(s => s.act);
    if (!ACT.catalog || (ACT.code !== null && !ACT.scripts.has(ACT.code))) {
      box.append(el("p", { class: "note" }, "Loading..."));
      ActEditor.ensureCatalog().then(() => ACT.code !== null && !ACT.scripts.has(ACT.code) ? loadActScript(ACT.code) : null).then(() => renderDetail());
      return box;
    }
    if (ACT.code === null || (!codes.includes(ACT.code) && !ACT.scripts.get(ACT.code)?.dirty)) {
      const preferred = codes.includes(ANIM.list.act) ? ANIM.list.act : codes[0];
      if (preferred !== undefined) {
        ACT.code = preferred;
        if (!ACT.scripts.has(preferred)) { box.append(el("p", { class: "note" }, "Loading...")); loadActScript(preferred).then(() => renderDetail()); return box; }
      }
    }
    box.append(actToolbar(codes));
    const script = ACT.scripts.get(ACT.code);
    if (!script) {
      box.append(el("p", { class: "note" }, "This hissatsu has no act script. Create one with New script."));
      return box;
    }
    if (script.errors.length) box.append(el("div", { class: "act-errors" }, script.errors.map(e => el("div", {}, e.message || e))));
    box.append(ACT.view === "text" ? textView(script) : treeView(script));
    return box;
  },
};

async function loadActScript(code) {
  const doc = await api(`/api/act/script?code=${code}`);
  ACT.scripts.set(code, { code, tree: doc.tree, text: doc.text, savedText: doc.text, dirty: false, errors: [] });
  ACT.code = code;
}

function currentScript() { return ACT.scripts.get(ACT.code); }

function touchScript(script) {
  script.dirty = true;
  script.text = actFormat(script.tree);
  ActPlayer.invalidate();
}

function actToolbar(codes) {
  const script = currentScript();
  const select = el("select", { onchange: async () => { await loadActScript(Number(select.value)); renderDetail(); } });
  const listed = new Set(codes);
  if (ACT.code !== null) listed.add(ACT.code);
  for (const code of [...listed].sort((a, b) => a - b)) {
    const label = `act ${code}${ACT.scripts.get(code)?.dirty ? " *" : ""}${code === ANIM.list.act ? " (this hissatsu)" : ""}`;
    select.append(el("option", { value: code, selected: code === ACT.code }, label));
  }
  const viewButton = (view, label) => el("button", { class: ACT.view === view ? "active" : "", onclick: () => { syncTextView(); ACT.view = view; renderDetail(); } }, label);
  return el("div", { class: "act-toolbar" },
    select,
    viewButton("tree", "Structured"), viewButton("text", "Text"),
    el("button", { class: script?.dirty ? "primary" : "", disabled: !script?.dirty, onclick: saveActScript }, "Save script"),
    el("button", { disabled: !script?.dirty, onclick: async () => { ACT.scripts.delete(ACT.code); await loadActScript(script.code); renderDetail(); } }, "Revert"),
    el("button", { onclick: newActScriptDialog }, "New script..."),
    el("button", { disabled: !script, onclick: () => ActPlayer.play(), title: "Run the script from frame 0 and drive the timeline and preview" }, "Play script"),
    el("span", { class: "note act-status" }, script ? `${countStatements(script.tree)} statements` : ""));
}

function countStatements(nodes) {
  let n = 0;
  for (const node of nodes) n += node.block ? countStatements(node.block) : 1;
  return n;
}

async function saveActScript() {
  const script = currentScript();
  syncTextView();
  try {
    const result = await api("/api/act/save", { code: script.code, text: script.text });
    if (result.errors.length) { script.errors = result.errors; renderDetail(); return; }
    script.tree = result.tree;
    script.savedText = script.text;
    script.dirty = false;
    script.errors = [];
    setStatus(result.written.length ? `Saved ${result.written.join(", ")}` : "Act script unchanged");
    renderDetail();
  } catch (e) {
    await confirmDialog("Saving the act script failed", el("p", {}, e.message), "OK");
  }
}

/* ---------- new script and actCode assignment ---------- */

async function newActScriptDialog() {
  const info = await api("/api/act/list");
  const codeInput = el("input", { type: "number", min: 1, value: info.free });
  const source = el("select", {},
    el("option", { value: "copy" }, `Copy of act ${ACT.code ?? "(none)"}`),
    el("option", { value: "template" }, "Template: camera, one effect and the shooter"));
  const assign = el("input", { type: "checkbox", checked: true });
  const body = el("div", {},
    el("p", { class: "note" }, `First free hissatsu family: ${info.free} (no script and no camera/effect/ball/motion archives use ${Math.floor(info.free / 10)}x).`),
    el("div", { class: "field" }, el("label", {}, "Act code"), codeInput),
    el("div", { class: "field" }, el("label", {}, "Start from"), source),
    el("label", {}, assign, ` Assign to hissatsu ${ANIM.cmd} (actCode; saved with the main Save button)`));
  if (!(await confirmDialog("New act script", body, "Create"))) return;
  const code = Number(codeInput.value);
  if (!Number.isInteger(code) || code <= 0) return confirmDialog("Invalid code", el("p", {}, "The act code must be a positive integer."), "OK");
  if (info.codes.includes(code)) return confirmDialog("Code in use", el("p", {}, `act ${code} already exists.`), "OK");
  let text = source.value === "copy" && currentScript() ? currentScript().text : actTemplate(code);
  if (source.value === "copy") text = text.replace(/^(\s*set_act_code\s+)\d+/m, `$1${code}`);
  try {
    const result = await api("/api/act/create", { code, text });
    if (result.errors.length) return confirmDialog("The script does not compile", el("pre", { class: "log" }, result.errors.map(e => e.message).join("\n")), "OK");
    if (assign.checked && S.data.commands[ANIM.cmd]) {
      S.data.commands[ANIM.cmd].actCode = code;
      markDirty();
    }
    await loadActScript(code);
    setStatus(`Created ${result.written.join(", ")}`);
    renderDetail();
  } catch (e) {
    await confirmDialog("Creating the act script failed", el("p", {}, e.message), "OK");
  }
}

function actTemplate(code) {
  const assets = Math.floor(code / 10) * 10 === code ? code : code - (code % 10);
  return [
    "function 1, 4097 {",
    "    set &L1, shooter_unit()",
    "    set_act_code " + assets,
    "    load_camera",
    "    load_player_motion L1, 0",
    "    load_effect 0, 1",
    "    place_effect 0, 0.0, 0.0, 0.0",
    "    timeline 0 {",
    "        at_frame 0 {",
    "            play_player_clip L1, 0, \"00_at_s0\" &",
    "            play_effect_clip 0, \"00_ef\", 2 &",
    "            play_camera_clip \"00_cm\" &",
    "        }",
    "    }",
    "    unload_act",
    "}",
    "",
  ].join("\n");
}

/* ---------- text view ---------- */

function textView(script) {
  const area = el("textarea", { class: "act-text", spellcheck: "false" });
  area.value = script.text;
  area.addEventListener("input", () => { script.pendingText = area.value; if (area.value !== script.savedText) script.dirty = true; });
  const apply = el("button", { onclick: async () => { await applyText(script, area.value); renderDetail(); } }, "Check and apply");
  return el("div", {},
    el("p", { class: "note" }, "One statement per line; `name(...)` is an inline expression, `&` at the end of a line means don't wait (the next statement starts in the same frame), `&L1` is a pointer, L/G/F are local, global and file variables, `{ }` is a block, `;` starts a comment. Opcodes without a name are written op_XXXX."),
    area, el("div", { class: "act-toolbar" }, apply));
}

async function applyText(script, source) {
  const result = await api("/api/act/compile", { text: source });
  script.errors = result.errors;
  script.pendingText = undefined;
  if (result.errors.length) { script.text = source; return false; }
  script.tree = result.tree;
  script.text = source;
  script.dirty = source !== script.savedText;
  ActPlayer.invalidate();
  return true;
}

function syncTextView() {
  const script = currentScript();
  if (script && script.pendingText !== undefined) { script.text = script.pendingText; script.pendingText = undefined; applyText(script, script.text).then(() => renderDetail()); }
}

/* ---------- formatter (mirrors tools/editor/actscript/text.py) ---------- */

const mnemonic = op => ACT.byOp.get(op)?.name || "op_" + op.toString(16).padStart(4, "0");

function fmtFixed(v) {
  const text = String(v);
  return /[.e]/.test(text) ? text : text + ".0";
}

function fmtArg(arg) {
  const [kind, value] = Object.entries(arg)[0];
  if (kind === "int") return String(value);
  if (kind === "fixed") return fmtFixed(value);
  if (kind === "str") return JSON.stringify(value);
  if (kind === "var") return value;
  if (kind === "ptr") return "&" + value;
  if (kind === "expr") return fmtCall(value);
  return `raw(${value[0]}, ${value[1]})`;
}

const fmtCall = node => `${mnemonic(node.op)}${node.wait ? "" : "&"}(${node.args.map(fmtArg).join(", ")})`;

function fmtStatement(node) {
  let text = mnemonic(node.op);
  if (node.args.length) text += " " + node.args.map(fmtArg).join(", ");
  if (node.wait === 0) text += " &";
  else if (node.wait !== 1) text += ` &${node.wait}`;
  return text;
}

function actFormat(tree) {
  const lines = [];
  const emit = (nodes, depth) => {
    const pad = "    ".repeat(depth);
    for (const node of nodes) {
      if (node.block) {
        const last = lines[lines.length - 1];
        if (last !== undefined && !/[{}]$/.test(last) && !last.trimStart().startsWith(";") && last.startsWith(pad) && last.length > pad.length && last[pad.length] !== " ") lines[lines.length - 1] += " {";
        else lines.push(pad + "{");
        emit(node.block, depth + 1);
        lines.push(pad + "}");
      } else lines.push(pad + fmtStatement(node));
    }
  };
  emit(tree, 0);
  return lines.join("\n") + "\n";
}

/* ---------- structured view ---------- */

function treeView(script) {
  const root = el("div", { class: "act-tree" });
  root.append(nodeList(script, script.tree, 0));
  return el("div", {},
    el("p", { class: "note" }, "Click a clip statement to jump to its clip on the timeline. Use the op menu to change an op, + to insert after, { } to wrap in a block. Pink fields fail validation (unknown clip names, wrong kinds, out-of-range values)."),
    root);
}

function nodeList(script, nodes, depth) {
  const list = el("div", { class: "act-list" });
  nodes.forEach((node, index) => list.append(node.block ? blockRow(script, nodes, index, depth) : statementRow(script, nodes, index, depth)));
  if (!nodes.length) list.append(el("div", { class: "act-row empty" }, insertButton(script, nodes, -1)));
  return list;
}

function blockRow(script, nodes, index, depth) {
  const node = nodes[index];
  const head = el("div", { class: "act-row block-head" }, el("span", { class: "act-brace" }, "{"),
    rowActions(script, nodes, index));
  return el("div", { class: "act-block" }, head, nodeList(script, node.block, depth + 1), el("div", { class: "act-brace" }, "}"));
}

function statementRow(script, nodes, index, depth) {
  const node = nodes[index];
  const info = ACT.byOp.get(node.op);
  const row = el("div", { class: "act-row" + (ACT.selected === node ? " selected" : ""), style: `border-left-color:${GROUP_COLORS[info?.group] || "#ccc"}` });
  row.append(opButton(script, node, false));
  row.append(argsEditor(script, node));
  const wait = el("label", { class: "act-wait", title: "Wait: the thread stays on this statement until it completes. Unchecked (&) starts it and moves on in the same frame." },
    el("input", { type: "checkbox", checked: node.wait !== 0, onchange: e => { node.wait = e.target.checked ? 1 : 0; touchScript(script); renderDetail(); } }), "wait");
  row.append(wait, rowActions(script, nodes, index));
  row.addEventListener("click", e => {
    if (e.target.closest("input,select,button")) return;
    ACT.selected = node;
    jumpToClip(script, node);
  });
  if (info?.doc) row.title = info.doc;
  return row;
}

function rowActions(script, nodes, index) {
  const act = (label, title, fn, cls = "") => el("button", { class: "act-mini " + cls, title, onclick: e => { e.stopPropagation(); fn(); touchScript(script); renderDetail(); } }, label);
  return el("span", { class: "act-actions" },
    insertButton(script, nodes, index),
    act("{ }", "Insert an empty block after", () => nodes.splice(index + 1, 0, { block: [] })),
    act("↑", "Move up", () => index > 0 && nodes.splice(index - 1, 0, nodes.splice(index, 1)[0])),
    act("↓", "Move down", () => index < nodes.length - 1 && nodes.splice(index + 1, 0, nodes.splice(index, 1)[0])),
    act("⧉", "Duplicate", () => nodes.splice(index + 1, 0, structuredClone(nodes[index]))),
    act("×", "Delete", () => nodes.splice(index, 1), "danger"));
}

function insertButton(script, nodes, index) {
  const button = el("button", { class: "act-mini", title: "Insert a statement after this one" }, "+");
  button.addEventListener("click", e => {
    e.stopPropagation();
    openPalette(button, false, op => {
      nodes.splice(index + 1, 0, newStatement(op));
      touchScript(script);
      renderDetail();
    });
  });
  return button;
}

function newStatement(op) {
  const info = ACT.byOp.get(op);
  const args = (info?.args || []).filter(a => !a.endsWith("?") && !a.endsWith("...")).map(spec => defaultArg(argKind(spec)));
  return { op, wait: 1, args };
}

const argKind = spec => spec.replace(/[?.]+$/, "").split(":")[1] || "int";
const argName = spec => spec.replace(/[?.]+$/, "").split(":")[0];

function defaultArg(kind) {
  if (kind === "fixed") return { fixed: 0.0 };
  if (kind.startsWith("clip_") || kind === "str") return { str: kind === "clip_camera" ? "00_cm" : kind === "clip_effect" ? "00_ef" : kind === "clip_ball" ? "00_bl" : kind === "clip_player" ? "00_at_s0" : "" };
  if (kind === "unit" || kind === "var") return { var: "L1" };
  if (kind === "ptr") return { ptr: "L1" };
  if (kind === "cond" || kind === "expr") return { expr: { op: 0x7003, wait: 1, args: [{ var: "L1" }, { int: 0 }] } };
  return { int: 0 };
}

function opButton(script, node, isExpr) {
  const info = ACT.byOp.get(node.op);
  const button = el("button", { class: "act-op", style: `background:${GROUP_COLORS[info?.group] || "#eee"}`, title: info?.doc || "unknown opcode" }, mnemonic(node.op));
  button.addEventListener("click", e => {
    e.stopPropagation();
    openPalette(button, isExpr, op => {
      const fresh = newStatement(op);
      node.op = op;
      node.args = fresh.args.map((a, i) => node.args[i] && Object.keys(node.args[i])[0] === Object.keys(a)[0] ? node.args[i] : a);
      touchScript(script);
      renderDetail();
    });
  });
  return button;
}

function openPalette(anchor, exprOnly, onPick) {
  document.querySelectorAll(".act-palette").forEach(p => p.remove());
  const pal = el("div", { class: "act-palette" });
  const search = el("input", { type: "search", placeholder: "Search ops...", value: ACT.palette });
  const list = el("div", { class: "act-palette-list" });
  const fill = () => {
    list.replaceChildren();
    const q = search.value.toLowerCase();
    ACT.palette = search.value;
    for (const group of ACT.catalog.groups) {
      const ops = ACT.catalog.ops.filter(o => o.group === group && (!exprOnly || o.expr) && (!q || o.name.includes(q) || o.doc.toLowerCase().includes(q) || o.op.toString(16).includes(q)));
      if (!ops.length) continue;
      list.append(el("div", { class: "act-palette-group", style: `background:${GROUP_COLORS[group]}` }, group));
      for (const o of ops) list.append(el("div", { class: "act-palette-op", title: o.doc, onclick: () => { pal.remove(); onPick(o.op); } },
        el("b", {}, o.name), el("small", {}, ` ${o.args.join(", ")}  · 0x${o.op.toString(16)}`)));
    }
    if (/^(op_)?[0-9a-f]{4}$/.test(q)) {
      const op = parseInt(q.slice(-4), 16);
      list.append(el("div", { class: "act-palette-op", onclick: () => { pal.remove(); onPick(op); } }, el("b", {}, mnemonic(op)), el("small", {}, " raw opcode")));
    }
  };
  search.addEventListener("input", fill);
  pal.append(search, list);
  fill();
  const rect = anchor.getBoundingClientRect();
  pal.style.left = `${rect.left + window.scrollX}px`;
  pal.style.top = `${rect.bottom + window.scrollY + 2}px`;
  document.body.append(pal);
  search.focus();
  const close = e => { if (!pal.contains(e.target)) { pal.remove(); document.removeEventListener("mousedown", close); } };
  setTimeout(() => document.addEventListener("mousedown", close));
}

function argsEditor(script, node) {
  const info = ACT.byOp.get(node.op);
  const specs = info?.args || [];
  const box = el("span", { class: "act-args" });
  node.args.forEach((arg, i) => {
    const spec = specs[Math.min(i, specs.length - 1)] || "arg:any";
    const repeating = specs.length && i >= specs.length - 1 && specs[specs.length - 1].endsWith("...");
    box.append(argEditor(script, node, i, repeating ? spec : specs[i] || "arg:any"));
  });
  const last = specs[specs.length - 1] || "";
  if (last.endsWith("...") || specs.length > node.args.length) {
    box.append(el("button", { class: "act-mini", title: "Add an argument", onclick: e => { e.stopPropagation(); const s = specs[Math.min(node.args.length, specs.length - 1)] || "arg:int"; node.args.push(defaultArg(argKind(s))); touchScript(script); renderDetail(); } }, "+arg"));
  }
  if (node.args.length && (specs.length < node.args.length || specs[node.args.length - 1]?.endsWith("?") || last.endsWith("..."))) {
    box.append(el("button", { class: "act-mini", title: "Remove the last argument", onclick: e => { e.stopPropagation(); node.args.pop(); touchScript(script); renderDetail(); } }, "-arg"));
  }
  return box;
}

function argEditor(script, node, index, spec) {
  const arg = node.args[index];
  const [kind, value] = Object.entries(arg)[0];
  const wrap = el("span", { class: "act-arg" }, el("small", {}, argName(spec)));
  const kindSelect = el("select", { class: "act-kind", title: "Argument type" }, ARG_KINDS.map(k => el("option", { value: k, selected: k === kind }, k)));
  kindSelect.addEventListener("change", () => {
    const k = kindSelect.value;
    node.args[index] = k === "expr" ? defaultArg("expr") : k === "var" || k === "ptr" ? { [k]: "L1" } : k === "str" ? { str: "" } : { [k]: 0 };
    touchScript(script);
    renderDetail();
  });
  wrap.append(kindSelect);
  if (kind === "expr") {
    const inner = el("span", { class: "act-expr" }, opButton(script, value, true), argsEditor(script, value));
    wrap.append(inner);
    return wrap;
  }
  if (kind === "raw") { wrap.append(el("code", {}, fmtArg(arg))); return wrap; }
  const input = el("input", { class: "act-value", value: String(value), size: Math.max(4, String(value).length + 1) });
  const problem = validateArg(script, node, spec, arg);
  if (problem) { input.classList.add("bad"); input.title = problem; }
  const clipKind = argKind(spec).startsWith("clip_") ? argKind(spec) : null;
  if (clipKind && kind === "str") {
    const listId = `act-clips-${clipKind}`;
    input.setAttribute("list", listId);
    wrap.append(clipDatalist(listId, clipKind));
  }
  input.addEventListener("change", () => {
    const parsed = parseArgValue(kind, input.value);
    if (parsed === undefined) { input.classList.add("bad"); input.title = `not a valid ${kind}`; return; }
    node.args[index] = { [kind]: parsed };
    touchScript(script);
    renderDetail();
  });
  wrap.append(input);
  return wrap;
}

function parseArgValue(kind, text) {
  text = text.trim();
  if (kind === "int") { const v = Number(text); return Number.isInteger(v) && v >= -0x80000000 && v <= 0x7fffffff ? v : undefined; }
  if (kind === "fixed") { const v = Number(text); return Number.isFinite(v) && Math.round(v * FX) / FX === v && Math.abs(v) < 524288 ? v : undefined; }
  if (kind === "var" || kind === "ptr") return /^[LGF]\d{1,5}$/.test(text) ? text : undefined;
  if (kind === "str") return text;
  return undefined;
}

function clipDatalist(id, clipKind) {
  const list = el("datalist", { id });
  for (const name of clipNames(clipKind)) list.append(el("option", { value: name }));
  return list;
}

const TRACK_OF_CLIP = { clip_camera: "camera", clip_effect: "effect", clip_ball: "ball", clip_player: "motion" };

function clipNames(clipKind) {
  const names = new Set();
  for (const track of ANIM.tracks.filter(t => t.asset.kind === TRACK_OF_CLIP[clipKind])) for (const r of clipRecords(track)) names.add(r.args[0]);
  return [...names].sort();
}

function validateArg(script, node, spec, arg) {
  const want = argKind(spec);
  const [kind, value] = Object.entries(arg)[0];
  if (want.startsWith("clip_")) {
    if (kind !== "str") return null;
    const names = clipNames(want);
    if (names.length && !names.includes(value)) return `no clip "${value}" in this hissatsu's ${TRACK_OF_CLIP[want]} clip tables`;
    return null;
  }
  if (want === "str" && kind !== "str") return "expects a string";
  if (want === "fixed" && kind === "int") return "expects a fixed-point number (write 1.0)";
  if ((want === "int" || want === "frames" || want === "slot" || want === "effect_no") && kind === "fixed") return "expects an integer";
  if ((want === "frames" || want === "slot" || want === "effect_no") && kind === "int" && value < 0) return "must not be negative";
  if (want === "slot" && kind === "int" && value > 15) return "effect slots are 0..15";
  if (want === "ptr" && kind !== "ptr") return "expects a variable pointer (&L1)";
  return null;
}

/* ---------- timeline links ---------- */

function jumpToClip(script, node) {
  const info = ACT.byOp.get(node.op);
  if (!info) { renderDetail(); return; }
  const clipIndex = info.args.findIndex(a => argKind(a).startsWith("clip_"));
  const nameArg = clipIndex >= 0 ? node.args[clipIndex] : null;
  if (!nameArg || !("str" in nameArg)) { renderDetail(); return; }
  const kind = TRACK_OF_CLIP[argKind(info.args[clipIndex])];
  const target = ActPlayer.trackFor(script, node, kind);
  for (const track of ANIM.tracks.filter(t => t.asset.kind === kind && (!target || t === target))) {
    const rec = clipRecords(track).find(r => r.args[0] === nameArg.str);
    if (rec) {
      ANIM.selected = { track, rec };
      setFrame(rec.args[1] / FX);
      renderDetail();
      document.querySelector(".timeline .clip.selected")?.scrollIntoView({ block: "nearest", inline: "center" });
      return;
    }
  }
  setStatus(`No ${kind} clip named ${nameArg.str}`, "dirty");
  renderDetail();
}

/* Playback stand-in until scripts are interpreted: plays the camera clips in order through the 3D preview. */
const ActPlayer = {
  invalidate() {},
  play() { playClip(null); },
  trackFor() { return null; },
};

window.ActEditor = ActEditor;
