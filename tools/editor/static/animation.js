"use strict";

const ANIM = { cmd: null, list: null, tracks: [], selected: null, frame: 0, scale: 4, camera: null, playing: false };
const FX = 4096;
const KIND_COLORS = { camera: "#8fb3ef", effect: "#f0a8c0", ball: "#a8dca0", motion: "#e8c890" };

TABS.animation = {
  noList: true,
  detail(root) {
    if (ANIM.cmd === null || (S.animCommand !== undefined && S.animCommand !== ANIM.cmd)) {
      loadAnimation(S.animCommand ?? 259);
      root.append(el("p", { class: "note" }, "Loading..."));
      return;
    }
    renderAnimation(root);
  },
};

async function loadAnimation(cmd) {
  if (ANIM.tracks.some(t => t.dirty) && !(await confirmDialog("Discard animation edits?", el("p", {}, "Unsaved clip edits will be lost."), "Discard"))) {
    S.animCommand = ANIM.cmd;
    return;
  }
  S.animCommand = cmd;
  ANIM.cmd = cmd;
  const act = S.data.commands[cmd]?.actCode || 0;
  ANIM.list = await api(`/api/anim/list?act=${act}&cmd=${cmd}`);
  ANIM.tracks = [];
  ANIM.selected = null;
  ANIM.camera = null;
  ANIM.frame = 0;
  for (const asset of ANIM.list.assets) {
    const slot = asset.slots.find(s => s.name.endsWith(".ctb"));
    if (!slot) continue;
    const ctb = await api(`/api/anim/ctb?path=${encodeURIComponent(slot.path)}`);
    ANIM.tracks.push({ asset, path: slot.path, ctb, dirty: false });
  }
  const cam = ANIM.list.assets.find(a => a.kind === "camera");
  const nsbca = cam && cam.slots.find(s => s.name.endsWith(".nsbca"));
  if (nsbca) {
    try {
      const buf = await (await fetch(`/api/anim/asset?path=${encodeURIComponent(nsbca.path)}`)).arrayBuffer();
      ANIM.camera = decodeCameraAnimation(buf);
    } catch (e) { ANIM.camera = { error: String(e) }; }
  }
  const camTrack = ANIM.tracks.find(t => t.asset.kind === "camera");
  const firstClip = camTrack && clipRecords(camTrack)[0];
  ANIM.frame = firstClip ? firstClip.args[1] / FX : 0;
  if (S.tab === "animation") renderDetail();
}

const clipRecords = track => track.ctb.records.filter(r => r.id === 0x3e9 && r.args.length >= 4 && typeof r.args[0] === "string");
const maxFrame = () => Math.max(60, ...ANIM.tracks.flatMap(t => clipRecords(t).map(r => r.args[2] / FX)), ANIM.camera?.frames || 0) + 10;

function renderAnimation(root) {
  const cmd = S.data.commands[ANIM.cmd];
  root.append(el("h2", {}, "Animation: ", cmd ? cmd.name || "(unused)" : "", el("small", {}, `hissatsu ${ANIM.cmd} · act ${ANIM.list.act}`)));
  const picker = refPicker("command", ANIM.cmd, v => loadAnimation(v));
  root.append(el("div", { class: "grid" }, el("div", { class: "field" }, el("label", {}, "Hissatsu"), picker),
    el("div", { class: "field" }, el("label", {}, "Zoom (px per frame)"), zoomInput())));
  root.append(el("p", { class: "note" }, "Each track is one archive's CTB clip table: named frame ranges of its NSBCA animation. The act script below plays clip NN of every track together (camera NN_cm, effects NN_ef, ball NN_bl, players NN_at/NN_df). Drag a clip to move it, drag an edge to resize, click the ruler to move the playhead."));
  if (!ANIM.tracks.length) {
    root.append(el("p", { class: "warn" }, ANIM.list.act ? `No animation archives for act ${ANIM.list.act}.` : "This hissatsu has no act script code."));
    root.append(scriptPanel());
    return;
  }
  const dirty = ANIM.tracks.some(t => t.dirty);
  root.append(el("div", { class: "list-actions", style: "margin:6px 0" },
    el("button", { class: dirty ? "primary" : "", disabled: !dirty, onclick: saveAnimation }, "Save clip tables"),
    el("button", { disabled: !dirty, onclick: () => { ANIM.tracks.forEach(t => t.dirty = false); const c = ANIM.cmd; ANIM.cmd = null; loadAnimation(c); } }, "Revert"),
    el("button", { disabled: !ANIM.selected, onclick: () => addClip() }, "Add clip after selected"),
    el("button", { class: "danger", disabled: !ANIM.selected, onclick: deleteClip }, "Delete selected clip")));
  root.append(timeline());
  root.append(el("div", { class: "anim-layout" }, previewPanel(), clipPanel()));
  root.append(scriptPanel());
}

function zoomInput() {
  const input = el("input", { type: "range", min: 1, max: 12, step: 1 });
  input.value = ANIM.scale;
  input.addEventListener("input", () => { ANIM.scale = Number(input.value); renderDetail(); });
  return input;
}

function timeline() {
  const width = 120 + maxFrame() * ANIM.scale;
  const box = el("div", { class: "timeline" });
  const inner = el("div", { style: `width:${width}px;position:relative` });
  const ruler = el("div", { class: "ruler", style: `width:${width}px`, onclick: e => {
    const rect = inner.getBoundingClientRect();
    setFrame(Math.max(0, Math.round((e.clientX - rect.left - 120) / ANIM.scale)));
  } });
  const step = ANIM.scale >= 6 ? 10 : ANIM.scale >= 3 ? 20 : 50;
  for (let f = 0; f <= maxFrame(); f += step) {
    ruler.append(el("i", { style: `left:${120 + f * ANIM.scale}px` }), el("span", { style: `left:${120 + f * ANIM.scale}px` }, f));
  }
  inner.append(ruler);
  for (const track of ANIM.tracks) {
    const row = el("div", { class: "track" });
    row.append(el("div", { class: "track-label", title: track.path }, `${track.asset.kind} ${track.asset.pac.replace(".pac", "")}${track.dirty ? " *" : ""}`));
    for (const rec of clipRecords(track)) row.append(clipBar(track, rec));
    inner.append(row);
  }
  inner.append(el("div", { class: "playhead", id: "playhead", style: `left:${120 + ANIM.frame * ANIM.scale}px` }));
  box.append(inner);
  return box;
}

function clipBar(track, rec) {
  const [name, start, end] = rec.args;
  const sel = ANIM.selected && ANIM.selected.rec === rec;
  const left = 120 + (start / FX) * ANIM.scale;
  const width = Math.max(4, ((end - start) / FX) * ANIM.scale);
  const bar = el("div", { class: "clip" + (sel ? " selected" : ""), title: `${name}: ${start / FX}-${end / FX}`,
    style: `left:${left}px;width:${width}px;` + (sel ? "" : `background:${KIND_COLORS[track.asset.kind]}`) }, name);
  const hl = el("div", { class: "handle l" }), hr = el("div", { class: "handle r" });
  bar.append(hl, hr);
  const drag = (mode) => (e) => {
    e.stopPropagation();
    e.preventDefault();
    ANIM.selected = { track, rec };
    const x0 = e.clientX, s0 = rec.args[1], e0 = rec.args[2];
    let moved = false;
    const onMove = ev => {
      const df = Math.round((ev.clientX - x0) / ANIM.scale) * FX;
      if (!df && !moved) return;
      moved = true;
      if (mode === "move") { const d = Math.max(-s0, df); rec.args[1] = s0 + d; rec.args[2] = e0 + d; }
      if (mode === "l") rec.args[1] = Math.min(e0, Math.max(0, s0 + df));
      if (mode === "r") rec.args[2] = Math.max(s0, e0 + df);
      bar.style.left = `${120 + (rec.args[1] / FX) * ANIM.scale}px`;
      bar.style.width = `${Math.max(4, ((rec.args[2] - rec.args[1]) / FX) * ANIM.scale)}px`;
    };
    const onUp = () => {
      window.removeEventListener("mousemove", onMove);
      window.removeEventListener("mouseup", onUp);
      if (moved) { rec.edited = true; track.dirty = true; }
      renderDetail();
    };
    window.addEventListener("mousemove", onMove);
    window.addEventListener("mouseup", onUp);
  };
  bar.addEventListener("mousedown", drag("move"));
  hl.addEventListener("mousedown", drag("l"));
  hr.addEventListener("mousedown", drag("r"));
  return bar;
}

function clipPanel() {
  const box = el("fieldset", {}, el("legend", {}, "Clip"));
  if (!ANIM.selected) { box.append(el("p", { class: "note" }, "Select a clip on the timeline.")); return box; }
  const { track, rec } = ANIM.selected;
  const commit = () => { rec.edited = true; track.dirty = true; renderDetail(); };
  const numberField = (label, index, scale, min, help) => {
    const input = el("input", { type: "number", step: scale === FX ? 1 : 0.01, min });
    input.value = rec.args[index] / scale;
    input.addEventListener("change", () => {
      const v = Math.round(Number(input.value) * scale);
      if (!Number.isFinite(v) || v < min * scale) { input.style.borderColor = "var(--danger)"; return; }
      rec.args[index] = v;
      commit();
    });
    return el("div", { class: "field" }, el("label", {}, label), input, el("div", { class: "hint" }, help || ""));
  };
  const nameInput = el("input", { type: "text" });
  nameInput.value = rec.args[0];
  nameInput.addEventListener("change", () => {
    if (!/^[\x21-\x7e]+$/.test(nameInput.value)) { nameInput.style.borderColor = "var(--danger)"; return; }
    rec.args[0] = nameInput.value;
    commit();
  });
  const [, start, end, speed] = rec.args;
  const vblanks = speed > 0 ? (end - start) / speed : 0;
  box.append(
    el("div", { class: "field" }, el("label", {}, "Name"), nameInput, el("div", { class: "hint" }, "Act scripts play clips by name; keep NN_xx names in step with them")),
    numberField("Start frame", 1, FX, 0),
    numberField("End frame", 2, FX, 0),
    numberField("Speed (anim frames per 1/60 s)", 3, FX, 0.01, "0.25 = 4 game frames per animation frame"),
    el("p", { class: "note" }, `Length ${((end - start) / FX).toFixed(0)} frames, plays ${vblanks.toFixed(0)} vblanks (${(vblanks / 60).toFixed(2)} s).`),
    el("p", { class: "note" }, `${track.asset.kind} · ${track.path}`),
    el("button", { onclick: () => playClip(rec) }, "Play this range in the preview"));
  return box;
}

function addClip() {
  const { track, rec } = ANIM.selected;
  const recs = track.ctb.records;
  const index = recs.indexOf(rec);
  const names = new Set(clipRecords(track).map(r => r.args[0]));
  const suffix = rec.args[0].includes("_") ? rec.args[0].slice(rec.args[0].indexOf("_")) : "";
  let n = 0;
  while (names.has(String(n).padStart(2, "0") + suffix)) n++;
  const clip = { num: 0, id: 0x3e9, wait: 0, args: [String(n).padStart(2, "0") + suffix, rec.args[2] + FX, rec.args[2] + 20 * FX, rec.args[3]], edited: true };
  recs.splice(index + 1, 0, clip);
  track.ctb.clipsEdited = true;
  track.dirty = true;
  ANIM.selected = { track, rec: clip };
  renderDetail();
}

function deleteClip() {
  const { track, rec } = ANIM.selected;
  track.ctb.records.splice(track.ctb.records.indexOf(rec), 1);
  track.ctb.clipsEdited = true;
  track.dirty = true;
  ANIM.selected = null;
  renderDetail();
}

async function saveAnimation() {
  const written = [];
  try {
    for (const track of ANIM.tracks.filter(t => t.dirty)) {
      const res = await api("/api/anim/ctb", { path: track.path, ctb: track.ctb });
      written.push(...res.written);
      track.dirty = false;
    }
    setStatus(written.length ? `Saved ${written.join(", ")}` : "Clip tables unchanged");
    const c = ANIM.cmd; ANIM.cmd = null; await loadAnimation(c);
  } catch (e) {
    await confirmDialog("Saving clips failed", el("p", {}, e.message), "OK");
  }
}

function scriptPanel() {
  const box = el("fieldset", {}, el("legend", {}, "Act script (read only)"));
  if (!ANIM.list.scripts.length) { box.append(el("p", { class: "note" }, "No act script for this ID.")); return box; }
  for (const script of ANIM.list.scripts) {
    const rows = script.ops.filter(o => o.name || o.args.some(a => typeof a === "string")).map(o => el("tr", {},
      el("td", {}, o.num), el("td", {}, "0x" + o.op.toString(16)), el("td", {}, o.name),
      el("td", {}, o.args.map((a, i) => typeof a === "string" ? `'${a}'` : o.types[i] === 2 ? (a / FX).toFixed(2) + "f" : a).join(", "))));
    box.append(el("details", { open: script === ANIM.list.scripts[0] }, el("summary", {}, `act ${script.act} (${script.ops.length} ops; clip and load ops shown)`),
      el("table", { class: "data" }, el("tr", {}, el("th", {}, "#"), el("th", {}, "op"), el("th", {}, "meaning"), el("th", {}, "args")), rows)));
  }
  box.append(el("p", { class: "note" }, "Act scripts live in script/act.pkb (LZ10-packed SSD). Editing them is not supported yet; see docs/fork/hissatsu-animation.md."));
  return box;
}

/* ---------- camera preview (NSBCA translation tracks of the eye / lookat nodes) ---------- */

function decodeCameraAnimation(buffer) {
  const v = new DataView(buffer);
  const magic = String.fromCharCode(...new Uint8Array(buffer, 0, 4));
  if (magic !== "BCA0") throw new Error("not an NSBCA");
  const jnt = v.getUint32(0x10, true);
  const dict = jnt + 8;
  const treeSize = v.getUint16(dict + 6, true);
  const dataOff = dict + treeSize;
  const anim = jnt + v.getUint32(dataOff + 4, true);
  const frames = v.getUint16(anim + 4, true);
  const nodes = v.getUint16(anim + 6, true);
  const tracks = [];
  for (let n = 0; n < nodes; n++) {
    let p = anim + v.getUint16(anim + 0x14 + 2 * n, true);
    const flags = v.getUint16(p, true);
    p += 4;
    const axes = [];
    if (!(flags & 1) && !(flags & 2)) {
      for (let a = 0; a < 3; a++) {
        if (flags & (8 << a)) { const c = v.getInt32(p, true) / FX; axes.push(() => c); p += 4; continue; }
        const info = v.getUint32(p, true), off = anim + v.getUint32(p + 4, true);
        p += 8;
        const start = info & 0xffff, end = (info >>> 16) & 0xfff, fx16 = (info >>> 29) & 1, rate = (info >>> 30) & 3;
        const count = (end - start) >> rate;
        const values = [];
        for (let i = 0; i < count; i++) values.push((fx16 ? v.getInt16(off + 2 * i, true) : v.getInt32(off + 4 * i, true)) / FX);
        axes.push(f => {
          const i = Math.min(count - 1, Math.max(0, (f - start) >> rate));
          return values[i] ?? 0;
        });
      }
    }
    tracks.push(axes.length ? f => axes.map(fn => fn(f)) : null);
  }
  const eye = tracks[1], lookat = tracks[3];
  if (!eye || !lookat) throw new Error("camera rig without animated eye/lookat");
  return { frames, eye, lookat };
}

function previewPanel() {
  const box = el("fieldset", {}, el("legend", {}, "Camera preview"));
  if (!ANIM.camera) { box.append(el("p", { class: "note" }, "No camera animation for this hissatsu.")); return box; }
  if (ANIM.camera.error) { box.append(el("p", { class: "warn" }, ANIM.camera.error)); return box; }
  const canvas = el("canvas", { id: "preview", width: 640, height: 300 });
  const slider = el("input", { type: "range", min: 0, max: ANIM.camera.frames - 1, value: ANIM.frame, style: "flex:1" });
  const label = el("span", { id: "frame-label" }, `frame ${ANIM.frame}`);
  slider.addEventListener("input", () => setFrame(Number(slider.value)));
  box.append(canvas, el("div", { class: "preview-controls" },
    el("button", { onclick: () => playClip(null) }, "Play"), el("button", { onclick: () => { ANIM.playing = false; } }, "Stop"), slider, label),
    el("p", { class: "note" }, "Left: through the camera (pitch grid, origin = kick point). Right: top view of the eye (blue) and look-at (orange) paths."));
  requestAnimationFrame(drawPreview);
  return box;
}

function setFrame(f) {
  ANIM.frame = f;
  const ph = document.getElementById("playhead");
  if (ph) ph.style.left = `${120 + f * ANIM.scale}px`;
  const label = document.getElementById("frame-label");
  if (label) label.textContent = `frame ${f}`;
  const slider = document.querySelector(".preview-controls input[type=range]");
  if (slider) slider.value = f;
  drawPreview();
}

function playClip(rec) {
  if (!ANIM.camera || ANIM.camera.error) return;
  const camTrack = ANIM.tracks.find(t => t.asset.kind === "camera");
  const ranges = rec ? [rec.args] : clipRecords(camTrack || { ctb: { records: [] } }).map(r => r.args);
  if (!ranges.length) ranges.push(["all", 0, ANIM.camera.frames * FX, FX / 4]);
  ANIM.playing = true;
  let i = 0, frame = ranges[0][1] / FX, last = performance.now();
  const tick = now => {
    if (!ANIM.playing || S.tab !== "animation") return;
    const vblanks = (now - last) / (1000 / 60);
    last = now;
    frame += vblanks * (ranges[i][3] / FX);
    if (frame >= ranges[i][2] / FX) {
      i++;
      if (i >= ranges.length) { ANIM.playing = false; return; }
      frame = ranges[i][1] / FX;
    }
    setFrame(Math.floor(frame));
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
}

function drawPreview() {
  const canvas = document.getElementById("preview");
  if (!canvas || !ANIM.camera || ANIM.camera.error) return;
  const ctx = canvas.getContext("2d");
  const W = canvas.width, H = canvas.height, half = W / 2;
  ctx.fillStyle = "#1c1e22";
  ctx.fillRect(0, 0, W, H);
  const f = ANIM.frame;
  const eye = ANIM.camera.eye(f), at = ANIM.camera.lookat(f);

  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const norm = a => { const l = Math.hypot(...a) || 1; return a.map(x => x / l); };
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const fwd = norm(sub(at, eye));
  const right = norm(cross(fwd, [0, 1, 0]));
  const up = cross(right, fwd);
  const focal = half / Math.tan((30 * Math.PI) / 180);
  const project = p => {
    const d = sub(p, eye), z = dot(d, fwd);
    if (z < 1) return null;
    return [half / 2 + (dot(d, right) / z) * focal * 0.5, H / 2 - (dot(d, up) / z) * focal * 0.5];
  };
  ctx.save();
  ctx.beginPath();
  ctx.rect(0, 0, half, H);
  ctx.clip();
  ctx.strokeStyle = "#3d6b45";
  for (let i = -400; i <= 400; i += 40) {
    for (const [a, b] of [[[i, 0, -400], [i, 0, 400]], [[-400, 0, i], [400, 0, i]]]) {
      const steps = 20;
      ctx.beginPath();
      let started = false;
      for (let s = 0; s <= steps; s++) {
        const q = project(a.map((x, k) => x + ((b[k] - x) * s) / steps));
        if (!q) { started = false; continue; }
        if (started) ctx.lineTo(...q); else { ctx.moveTo(...q); started = true; }
      }
      ctx.stroke();
    }
  }
  const o = project([0, 0, 0]);
  if (o) { ctx.fillStyle = "#fff"; ctx.beginPath(); ctx.arc(o[0], o[1], 4, 0, 7); ctx.fill(); }
  const target = project(at);
  if (target) { ctx.strokeStyle = "#e8964a"; ctx.strokeRect(target[0] - 5, target[1] - 5, 10, 10); }
  ctx.restore();

  ctx.strokeStyle = "#444";
  ctx.beginPath(); ctx.moveTo(half, 0); ctx.lineTo(half, H); ctx.stroke();
  const pts = [];
  for (let k = 0; k < ANIM.camera.frames; k++) pts.push(ANIM.camera.eye(k), ANIM.camera.lookat(k));
  const xs = pts.map(p => p[0]), zs = pts.map(p => p[2]);
  const minX = Math.min(...xs, 0), maxX = Math.max(...xs, 0), minZ = Math.min(...zs, 0), maxZ = Math.max(...zs, 0);
  const sc = Math.min((half - 30) / (maxX - minX || 1), (H - 30) / (maxZ - minZ || 1));
  const top = p => [half + 15 + (p[0] - minX) * sc, 15 + (p[2] - minZ) * sc];
  const path = (fn, color) => {
    ctx.strokeStyle = color;
    ctx.beginPath();
    for (let k = 0; k < ANIM.camera.frames; k++) { const q = top(fn(k)); if (k) ctx.lineTo(...q); else ctx.moveTo(...q); }
    ctx.stroke();
  };
  path(ANIM.camera.eye, "#5b8fe0");
  path(ANIM.camera.lookat, "#e8964a");
  const e2 = top(eye), a2 = top(at), o2 = top([0, 0, 0]);
  ctx.strokeStyle = "#fff";
  ctx.beginPath(); ctx.moveTo(...e2); ctx.lineTo(...a2); ctx.stroke();
  ctx.fillStyle = "#5b8fe0"; ctx.beginPath(); ctx.arc(e2[0], e2[1], 5, 0, 7); ctx.fill();
  ctx.fillStyle = "#e8964a"; ctx.beginPath(); ctx.arc(a2[0], a2[1], 4, 0, 7); ctx.fill();
  ctx.fillStyle = "#fff"; ctx.beginPath(); ctx.arc(o2[0], o2[1], 3, 0, 7); ctx.fill();
  ctx.fillStyle = "#aaa";
  ctx.font = "11px system-ui";
  ctx.fillText(`eye ${eye.map(x => x.toFixed(0)).join(", ")}  lookat ${at.map(x => x.toFixed(0)).join(", ")}`, 6, H - 8);
}
