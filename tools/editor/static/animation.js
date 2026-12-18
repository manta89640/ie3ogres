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
  ANIM.sceneKey = null;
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
      ANIM.camera = await Scene3D.loadMotion(nsbca.path);
      ANIM.camera.frames = ANIM.camera.anims[0].frames;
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

/* ---------- 3D preview: camera rig, ball and player motion played along the clip timeline ---------- */

function previewCanvas() {
  if (!ANIM.canvas) ANIM.canvas = el("canvas", { id: "scene-preview" });
  return ANIM.canvas;
}

function defaultPreviewUnit() {
  const p = S.data.players.find(p => p.unitNo && [0, 1, 2, 3].some(k => p[`learn${k}Command`] === ANIM.cmd));
  return p ? p.unitNo : 5;
}

function previewPanel() {
  const box = el("fieldset", {}, el("legend", {}, "3D preview"));
  if (!ANIM.camera) { box.append(el("p", { class: "note" }, "No camera animation for this hissatsu.")); return box; }
  if (ANIM.camera.error) { box.append(el("p", { class: "warn" }, ANIM.camera.error)); return box; }
  if (ANIM.unitNo === undefined || ANIM.unitCmd !== ANIM.cmd) { ANIM.unitNo = defaultPreviewUnit(); ANIM.unitCmd = ANIM.cmd; }
  const slider = el("input", { type: "range", min: 0, max: maxFrame(), value: ANIM.frame, style: "flex:1" });
  slider.addEventListener("input", () => setFrame(Number(slider.value)));
  const view = el("select", { onchange: () => { ANIM.view = view.value; updatePreview(); } },
    el("option", { value: "game", selected: ANIM.view !== "free" }, "Game camera"), el("option", { value: "free", selected: ANIM.view === "free" }, "Free orbit"));
  const unit = el("input", { type: "number", value: ANIM.unitNo, style: "width:64px", title: "unitNo of the player shown" });
  unit.addEventListener("change", () => { ANIM.unitNo = Number(unit.value); ANIM.sceneKey = null; buildPreviewScene(); });
  box.append(previewCanvas(), el("div", { class: "preview-controls" },
    el("button", { onclick: () => playClip(null) }, "Play"), el("button", { onclick: () => { ANIM.playing = false; } }, "Stop"),
    slider, el("span", { id: "frame-label" }, `frame ${ANIM.frame}`), view, "Player", unit,
    el("label", {}, el("input", { type: "checkbox", checked: ANIM.showEffects !== false, onchange: e => { ANIM.showEffects = e.target.checked; updatePreview(); } }), " Effects"),
    el("button", { id: "edit-motion", onclick: () => { S.motionLink = ANIM.previewMotion; switchTab("motion"); }, disabled: !ANIM.previewMotion }, "Edit player motion")),
    el("p", { class: "note" }, "The camera rig, ball, effects and player motions play their clip NN together while the playhead is inside the camera's clip NN. Free orbit: drag to orbit, right-drag to pan, wheel to zoom."));
  requestAnimationFrame(buildPreviewScene);
  return box;
}

async function buildPreviewScene() {
  const canvas = previewCanvas();
  if (!canvas.isConnected) return;
  if (!ANIM.scene) ANIM.scene = new Scene3D(canvas);
  const key = `${ANIM.cmd}|${ANIM.unitNo}`;
  if (ANIM.sceneKey === key) { updatePreview(); return; }
  ANIM.sceneKey = key;
  const scene = ANIM.scene;
  for (const id of [...scene.entities.keys()]) scene.remove(id);
  const slotOf = (kind, pred = () => true) => ANIM.list.assets.filter(a => a.kind === kind && pred(a));
  try {
    const cam = slotOf("camera")[0];
    if (cam) {
      const rig = await scene.addEntity("camera", [cam.slots.find(x => x.name.endsWith(".nsbmd")).path]);
      rig.visible = false;
      scene.setMotion("camera", ANIM.camera.anims[0]);
      ANIM.rigJoints = { eye: rig.models[0].nodes.findIndex(n => n.name === "eye"), lookat: rig.models[0].nodes.findIndex(n => n.name === "lookat") };
      ANIM.cameraPac = cam.pac;
    }
    const ball = slotOf("ball")[0];
    if (ball) {
      await scene.addEntity("ball", ["model/obj/ball0010.nsbmd"]);
      scene.setMotion("ball", (await Scene3D.loadMotion(ball.slots.find(x => x.name.endsWith(".nsbca")).path)).anims[0]);
      ANIM.ballPac = ball.pac;
    }
    ANIM.effectPacs = [];
    for (const eff of slotOf("effect")) {
      const pacPath = eff.slots[0].path.replace(/\/[^/]+$/, "");
      await scene.addEffect(`effect:${eff.pac}`, pacPath);
      ANIM.effectPacs.push(eff.pac);
    }
    const player = await scene.addPlayer("player", ANIM.unitNo);
    const motions = slotOf("motion");
    const mot = motions.find(a => a.index === player.player.bodyType) || motions[0];
    ANIM.previewMotion = null;
    if (mot) {
      const path = mot.slots.find(x => x.name.endsWith(".nsbca")).path;
      scene.setMotion("player", (await Scene3D.loadMotion(path)).anims[0]);
      ANIM.playerPac = mot.pac;
      ANIM.previewMotion = { path, unitNo: ANIM.unitNo };
    }
  } catch (e) {
    setStatus(e.message, "error");
  }
  const edit = document.getElementById("edit-motion");
  if (edit) edit.disabled = !ANIM.previewMotion;
  updatePreview();
}

/* Frame of another track's NSBCA for a camera-track frame: same clip number, same offset into the clip.
   Without a clip of that number: the camera frame, or null when strict (effects are hidden then). */
function trackFrame(pac, f, strict = false) {
  const camTrack = ANIM.tracks.find(t => t.asset.kind === "camera");
  const track = ANIM.tracks.find(t => t.asset.pac === pac);
  if (!camTrack || !track || track === camTrack) return f;
  const clip = clipRecords(camTrack).find(r => f >= r.args[1] / FX && f < r.args[2] / FX);
  if (!clip) return strict ? null : f;
  const nn = clip.args[0].split("_")[0];
  const other = clipRecords(track).find(r => r.args[0].split("_")[0] === nn);
  if (!other) return strict ? null : f;
  const offset = ((f - clip.args[1] / FX) * other.args[3]) / (clip.args[3] || FX);
  return Math.min(other.args[2] / FX - 1, Math.floor(other.args[1] / FX + offset));
}

function updatePreview() {
  const scene = ANIM.scene;
  if (!scene) return;
  const f = ANIM.frame;
  if (scene.entities.has("camera")) scene.setEntityFrame("camera", f);
  if (scene.entities.has("ball")) scene.setEntityFrame("ball", trackFrame(ANIM.ballPac, f));
  if (scene.entities.has("player")) scene.setEntityFrame("player", trackFrame(ANIM.playerPac, f));
  for (const pac of ANIM.effectPacs || []) {
    const id = `effect:${pac}`, ef = trackFrame(pac, f, true), entity = scene.entities.get(id);
    if (!entity) continue;
    entity.visible = ANIM.showEffects !== false && ef !== null;
    if (ef !== null) scene.setEntityFrame(id, ef);
  }
  if (ANIM.view !== "free" && ANIM.rigJoints && ANIM.rigJoints.eye >= 0) {
    const eye = scene.jointWorld("camera", ANIM.rigJoints.eye), at = scene.jointWorld("camera", ANIM.rigJoints.lookat);
    scene.setGameCamera(eye.slice(9), at.slice(9));
  } else {
    scene.setGameCamera(null);
  }
}

function setFrame(f) {
  ANIM.frame = f;
  const ph = document.getElementById("playhead");
  if (ph) ph.style.left = `${120 + f * ANIM.scale}px`;
  const label = document.getElementById("frame-label");
  if (label) label.textContent = `frame ${f}`;
  const slider = document.querySelector(".preview-controls input[type=range]");
  if (slider) slider.value = f;
  updatePreview();
}

function playClip(rec) {
  if (!ANIM.camera || ANIM.camera.error) return;
  const camTrack = ANIM.tracks.find(t => t.asset.kind === "camera");
  const ranges = rec ? [rec.args] : clipRecords(camTrack || { ctb: { records: [] } }).map(r => r.args);
  if (!ranges.length) ranges.push(["all", 0, ANIM.camera.frames * FX, FX]);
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
