"use strict";

/* Motion tab: pose and keyframe editor for NSBCA joint animations (player, camera rig and ball). */

const MOT = {
  scene: null, source: "player", unitNo: 5, path: null, files: [], motion: null, anim: null, model: null,
  frame: 0, joint: 2, edited: new Set(), keys: new Map(), scope: "falloff", radius: 6, playing: false, lengthDirty: false,
  clipboard: null, curveChannel: null, editedMats: new Map(), material: null,
};

const SOURCES = {
  player: { label: "Player motion", kind: "player" },
  camera: { label: "Camera rig", kind: "camera" },
  ball: { label: "Ball", kind: "ball" },
  effect: { label: "Hissatsu effect", kind: "effect" },
};

TABS.motion = {
  noList: true,
  detail(root) {
    const link = S.motionLink;
    S.motionLink = null;
    if (link && !motionDirty()) {
      Object.assign(MOT, { source: "player", unitNo: link.unitNo, path: link.path, files: [] });
    }
    renderMotion(root);
    if (!MOT.files.length) loadMotionList();
  },
};

const motionDirty = () => MOT.edited.size > 0 || MOT.lengthDirty || MOT.editedMats.size > 0;

async function loadMotionList() {
  try {
    if (MOT.source === "player") {
      const info = await api(`/api/nitro/player?unit=${MOT.unitNo}`);
      MOT.player = info;
      MOT.files = await api(`/api/nitro/motions?kind=player&bodyType=${info.bodyType}`);
    } else {
      MOT.files = await api(`/api/nitro/motions?kind=${MOT.source}`);
    }
    if (!MOT.files.includes(MOT.path)) MOT.path = MOT.files[0] || null;
    await loadMotionFile();
  } catch (e) {
    setStatus(e.message, "error");
  }
}

async function loadMotionFile() {
  if (!MOT.path) return;
  MOT.motion = await Scene3D.loadMotion(MOT.path);
  MOT.anim = MOT.motion.anims[0];
  MOT.sceneKey = null;
  MOT.edited.clear();
  MOT.editedMats.clear();
  MOT.keys.clear();
  MOT.lengthDirty = false;
  MOT.frame = 0;
  await buildMotionScene();
  renderDetail();
}

async function buildMotionScene() {
  const canvas = motionCanvas();
  if (!canvas.isConnected || !MOT.anim) return;
  const key = `${MOT.source}|${MOT.unitNo}|${MOT.path}`;
  if (MOT.sceneKey === key) { MOT.scene.setMotion("subject", MOT.anim); setMotionFrame(MOT.frame); return; }
  MOT.sceneKey = key;
  if (!MOT.scene) {
    MOT.scene = new Scene3D(canvas);
    MOT.scene.showJoints = true;
    MOT.scene.onPick = (x, y) => { const hit = MOT.scene.pickJoint(x, y); if (hit) selectJoint(hit.joint); };
    MOT.scene.onPoseDrag = (dx, dy) => dragPose(dx, dy);
  }
  const scene = MOT.scene;
  scene.remove("subject");
  let entity;
  if (MOT.source === "player") {
    entity = await scene.addPlayer("subject", MOT.unitNo);
  } else if (MOT.source === "effect") {
    entity = await scene.addEffect("subject", MOT.path.replace(/\/[^/]+$/, ""));
  } else if (MOT.source === "camera") {
    const pac = MOT.path.replace(/\/[^/]+$/, "");
    entity = await scene.addEntity("subject", [`${pac}/00.nsbmd`]);
  } else {
    entity = await scene.addEntity("subject", ["model/obj/ball0010.nsbmd"]);
  }
  MOT.model = entity.models[0];
  scene.setMotion("subject", MOT.anim);
  scene.selectedJoint = { entity: "subject", joint: MOT.joint };
  renderDetail();
  if (MOT.cameraSource !== MOT.source || MOT.source !== "player") {
    MOT.cameraSource = MOT.source;
    if (MOT.source === "player") Object.assign(scene.camera, { distance: 60, target: [0, 12, 0] });
    else scene.frameEntity("subject");
  }
  setMotionFrame(MOT.frame);
}

function renderMotion(root) {
  const head = el("div", { class: "motion-head" });
  const sourceSel = el("select", { onchange: async () => { if (!(await confirmDiscardMotion())) return; MOT.source = sourceSel.value; MOT.path = null; MOT.joint = MOT.source === "player" ? 2 : 1; loadMotionList(); } },
    Object.entries(SOURCES).map(([k, v]) => el("option", { value: k, selected: k === MOT.source }, v.label)));
  head.append(sourceSel);
  if (MOT.source === "player") {
    const unit = el("input", { type: "number", value: MOT.unitNo, style: "width:70px", title: "unitNo of the player whose model is shown" });
    unit.addEventListener("change", async () => { MOT.unitNo = Number(unit.value); loadMotionList(); });
    head.append(el("label", {}, "Player ", unit, " ", MOT.player ? `${MOT.player.name} (body type ${MOT.player.bodyType})` : ""));
  }
  const fileSel = el("select", { onchange: async () => { if (!(await confirmDiscardMotion())) { fileSel.value = MOT.path; return; } MOT.path = fileSel.value; loadMotionFile(); } },
    MOT.files.map(f => el("option", { value: f, selected: f === MOT.path }, f.replace(/^(model\/(char|pac)|effect3d\/eff)\//, ""))));
  head.append(el("label", {}, "Motion ", fileSel));
  head.append(el("button", { onclick: () => MOT.scene?.frameEntity("subject") }, "Frame view"),
    el("button", { id: "save-motion", onclick: saveMotion, disabled: !motionDirty() }, "Save motion"),
    el("button", { onclick: async () => { if (await confirmDiscardMotion()) loadMotionFile(); } }, "Revert"));
  root.append(head);

  const canvas = motionCanvas();
  const slider = el("input", { type: "range", id: "motion-slider", min: 0, max: (MOT.anim?.frames || 1) - 1, value: MOT.frame, style: "flex:1" });
  slider.addEventListener("input", () => setMotionFrame(Number(slider.value)));
  const controls = el("div", { class: "preview-controls" },
    el("button", { onclick: playMotion }, "Play"), el("button", { onclick: () => { MOT.playing = false; } }, "Stop"),
    el("button", { onclick: () => setMotionFrame(MOT.frame - 1) }, "<"), el("button", { onclick: () => setMotionFrame(MOT.frame + 1) }, ">"),
    slider, el("span", { id: "motion-frame" }, frameLabel()));
  const view = el("div", { class: "motion-view" }, canvas, controls,
    el("canvas", { id: "motion-curves", height: 160 }),
    el("p", { class: "note" }, "Drag: orbit. Right-drag or Alt-drag: pan. Wheel: zoom. Click a joint to select it; Shift-drag rotates the selected joint (horizontal: around the view's up axis, vertical: around its right axis). Click or drag in the curves to set the highlighted channel; diamonds are keys."));
  const side = el("div", { class: "motion-side" }, MOT.source === "effect" ? effectPanel() : null, jointPanel(), posePanel(), keyPanel(), lengthPanel());
  root.append(el("div", { class: "motion-layout" }, view, side));
  if (!MOT.anim) { root.append(el("p", { class: "note" }, "Loading...")); return; }
  requestAnimationFrame(() => { buildMotionScene(); drawCurves(); bindCurves(); });
}

function motionCanvas() {
  if (!MOT.canvas) MOT.canvas = el("canvas", { id: "motion-canvas" });
  return MOT.canvas;
}

function frameLabel() {
  return MOT.anim ? `frame ${MOT.frame} / ${MOT.anim.frames - 1}` : "";
}

function jointPanel() {
  const box = el("fieldset", {}, el("legend", {}, "Joints"));
  if (!MOT.anim || !MOT.model) return box;
  const list = el("ul", { class: "joint-list" });
  MOT.model.nodes.forEach((n, i) => {
    let depth = 0;
    for (let p = MOT.model.parents[i]; p >= 0; p = MOT.model.parents[p]) depth++;
    const j = MOT.anim.joints[i];
    const animated = j && (Array.isArray(j.t) || Array.isArray(j.r));
    list.append(el("li", { class: (i === MOT.joint ? "selected" : "") + (MOT.edited.has(i) ? " edited" : ""), style: `padding-left:${4 + depth * 10}px`, onclick: () => selectJoint(i) },
      `${i} ${n.name}`, animated ? "" : el("span", { class: "tag" }, " static")));
  });
  box.append(list);
  return box;
}

function selectJoint(i) {
  MOT.joint = i;
  if (MOT.scene) { MOT.scene.selectedJoint = { entity: "subject", joint: i }; MOT.scene.requestDraw(); }
  renderDetail();
}

/* Per-frame values of the selected joint, converting static/base components into explicit tracks on first edit. */
function jointTracks(i, create) {
  const j = MOT.anim.joints[i];
  const node = MOT.model.nodes[i];
  const n = MOT.anim.frames;
  const t = j.t === "base" ? null : j.t, r = j.r === "base" ? null : j.r;
  if (create) {
    if (!Array.isArray(j.t)) j.t = Array.from({ length: n }, () => (j.t === "base" ? [...node.t] : [0, 0, 0]));
    if (!Array.isArray(j.r)) j.r = Array.from({ length: n }, () => (j.r === "base" ? [...node.r] : [1, 0, 0, 0, 1, 0, 0, 0, 1]));
    MOT.edited.add(i);
    return j;
  }
  return { t: t ?? Array.from({ length: n }, () => (j.t === "base" ? node.t : [0, 0, 0])), r: r ?? Array.from({ length: n }, () => (j.r === "base" ? node.r : [1, 0, 0, 0, 1, 0, 0, 0, 1])) };
}

function scopeWeights() {
  const n = MOT.anim.frames, f = MOT.frame, out = [];
  if (MOT.scope === "frame") return [[f, 1]];
  if (MOT.scope === "toEnd") { for (let k = f; k < n; k++) out.push([k, 1]); return out; }
  if (MOT.scope === "all") { for (let k = 0; k < n; k++) out.push([k, 1]); return out; }
  const R = Math.max(1, MOT.radius);
  for (let k = Math.max(0, f - R); k <= Math.min(n - 1, f + R); k++) out.push([k, 0.5 + 0.5 * Math.cos((Math.PI * (k - f)) / (R + 1))]);
  return out;
}

/* Applies a local rotation delta (and translation delta) to the selected joint over the edit scope. */
function applyDelta(dr, dt) {
  const j = jointTracks(MOT.joint, true);
  for (const [k, w] of scopeWeights()) {
    if (dr) {
      const target = Rot.orthonormalize(Rot.mul(dr, j.r[k]));
      j.r[k] = w >= 1 ? target : Rot.slerp(j.r[k], target, w);
    }
    if (dt) j.t[k] = j.t[k].map((v, a) => v + dt[a] * w);
  }
  afterEdit();
}

function afterEdit() {
  MOT.scene.setMotion("subject", MOT.anim);
  updatePoseInputs();
  drawCurves();
  const save = document.getElementById("save-motion");
  if (save) save.disabled = !motionDirty();
  setStatus("Unsaved motion edits", "dirty");
}

function dragPose(dx, dy) {
  if (!MOT.anim || !MOT.model) return;
  const scene = MOT.scene;
  const { right, up } = scene.screenAxes();
  const world = Rot.mul(Rot.aroundAxis(up, dx * 0.01), Rot.aroundAxis(right, dy * 0.01));
  const p = MOT.model.parents[MOT.joint];
  const P = p >= 0 ? Rot.orthonormalize(MOT.model.world[p].slice(0, 9)) : [1, 0, 0, 0, 1, 0, 0, 0, 1];
  const Pt = [P[0], P[3], P[6], P[1], P[4], P[7], P[2], P[5], P[8]];
  const j = jointTracks(MOT.joint, true);
  for (const [k, w] of scopeWeights()) {
    const target = Rot.orthonormalize(Rot.mul(Rot.mul(Rot.mul(j.r[k], P), world), Pt));
    j.r[k] = w >= 1 ? target : Rot.slerp(j.r[k], target, w);
  }
  afterEdit();
}

function posePanel() {
  const box = el("fieldset", { id: "pose-panel" }, el("legend", {}, "Pose at this frame"));
  if (!MOT.anim || !MOT.model) return box;
  const scope = el("select", { onchange: () => { MOT.scope = scope.value; } },
    [["frame", "this frame only"], ["falloff", "smooth falloff"], ["toEnd", "this frame to the end"], ["all", "every frame"]].map(([v, t]) => el("option", { value: v, selected: v === MOT.scope }, t)));
  const radius = el("input", { type: "number", min: 1, max: 60, value: MOT.radius, style: "width:50px" });
  radius.addEventListener("change", () => { MOT.radius = Number(radius.value); });
  box.append(el("div", { class: "row" }, "Edits apply to ", scope, " radius ", radius));
  const grid = el("div", { class: "pose-grid" });
  for (const [label, key, axes] of [["Rotate", "r", ["X", "Y", "Z"]], ["Move", "t", ["X", "Y", "Z"]]]) {
    grid.append(el("span", {}, label));
    axes.forEach((ax, a) => {
      const input = el("input", { type: "number", step: key === "r" ? 1 : 0.1, "data-pose": `${key}${a}`, title: `${label} ${ax}` });
      input.addEventListener("change", () => setPoseValue(key, a, Number(input.value)));
      grid.append(el("label", {}, ax, input));
    });
  }
  box.append(grid,
    el("div", { class: "row" },
      el("button", { onclick: () => { MOT.clipboard = currentPose(); } }, "Copy pose"),
      el("button", { onclick: pastePose }, "Paste pose"),
      el("button", { onclick: resetPose }, "Reset to bind pose")),
    el("p", { class: "note" }, "Rotation is shown as X, Y, Z Euler angles in degrees, relative to the parent joint. Move is in model units."));
  requestAnimationFrame(updatePoseInputs);
  return box;
}

function currentPose() {
  const tr = jointTracks(MOT.joint, false);
  return { t: [...tr.t[MOT.frame]], r: [...tr.r[MOT.frame]] };
}

function updatePoseInputs() {
  if (!MOT.anim) return;
  const pose = currentPose();
  const e = Rot.toEuler(pose.r);
  for (const input of document.querySelectorAll("[data-pose]")) {
    const key = input.dataset.pose[0], a = Number(input.dataset.pose[1]);
    if (document.activeElement === input) continue;
    input.value = key === "r" ? e[a].toFixed(1) : pose.t[a].toFixed(2);
  }
  const label = document.getElementById("motion-frame");
  if (label) label.textContent = frameLabel();
}

function setPoseValue(key, axis, value) {
  const pose = currentPose();
  if (key === "r") {
    const e = Rot.toEuler(pose.r);
    e[axis] = value;
    const target = Rot.fromEuler(e);
    const inv = [pose.r[0], pose.r[3], pose.r[6], pose.r[1], pose.r[4], pose.r[7], pose.r[2], pose.r[5], pose.r[8]];
    applyDelta(Rot.mul(target, inv), null);
  } else {
    const dt = [0, 0, 0];
    dt[axis] = value - pose.t[axis];
    applyDelta(null, dt);
  }
}

function pastePose() {
  if (!MOT.clipboard) return;
  const pose = currentPose();
  const inv = [pose.r[0], pose.r[3], pose.r[6], pose.r[1], pose.r[4], pose.r[7], pose.r[2], pose.r[5], pose.r[8]];
  applyDelta(Rot.mul(MOT.clipboard.r, inv), MOT.clipboard.t.map((v, a) => v - pose.t[a]));
}

function resetPose() {
  const node = MOT.model.nodes[MOT.joint];
  const pose = currentPose();
  const inv = [pose.r[0], pose.r[3], pose.r[6], pose.r[1], pose.r[4], pose.r[7], pose.r[2], pose.r[5], pose.r[8]];
  applyDelta(Rot.mul(node.r, inv), node.t.map((v, a) => v - pose.t[a]));
}

/* ---------- keys ---------- */

function jointKeys() {
  if (!MOT.keys.has(MOT.joint)) MOT.keys.set(MOT.joint, new Set());
  return MOT.keys.get(MOT.joint);
}

function keyPanel() {
  const box = el("fieldset", {}, el("legend", {}, "Keys"));
  if (!MOT.anim) return box;
  const keys = [...jointKeys()].sort((a, b) => a - b);
  box.append(
    el("div", { class: "row" },
      el("button", { onclick: () => { jointKeys().add(MOT.frame); renderDetail(); } }, "Key this frame"),
      el("button", { onclick: () => { jointKeys().delete(MOT.frame); interpolateKeys(); renderDetail(); }, disabled: !jointKeys().has(MOT.frame) }, "Delete key"),
      el("button", { onclick: () => { interpolateKeys(); renderDetail(); }, disabled: keys.length < 2 }, "Interpolate between keys")),
    el("div", { class: "row" },
      el("button", { onclick: () => moveKey(-1), disabled: !jointKeys().has(MOT.frame) }, "Move key -1"),
      el("button", { onclick: () => moveKey(1), disabled: !jointKeys().has(MOT.frame) }, "Move key +1")),
    el("p", { class: "note" }, keys.length ? `Keys of this joint: ${keys.join(", ")}` : "The game stores a pose for every frame. Mark key frames, pose them, then interpolate to regenerate the frames in between."));
  return box;
}

function interpolateKeys() {
  const keys = [...jointKeys()].sort((a, b) => a - b);
  if (keys.length < 2) return;
  const j = jointTracks(MOT.joint, true);
  for (let i = 0; i + 1 < keys.length; i++) {
    const a = keys[i], b = keys[i + 1];
    for (let k = a + 1; k < b; k++) {
      const u = (k - a) / (b - a);
      const s = u * u * (3 - 2 * u);
      j.r[k] = Rot.slerp(j.r[a], j.r[b], s);
      j.t[k] = j.t[a].map((v, x) => v + (j.t[b][x] - v) * s);
    }
  }
  afterEdit();
}

function moveKey(delta) {
  const keys = jointKeys();
  const to = MOT.frame + delta;
  if (to < 0 || to >= MOT.anim.frames || keys.has(to)) return;
  const j = jointTracks(MOT.joint, true);
  j.r[to] = [...j.r[MOT.frame]];
  j.t[to] = [...j.t[MOT.frame]];
  keys.delete(MOT.frame);
  keys.add(to);
  interpolateKeys();
  setMotionFrame(to);
  renderDetail();
}

/* ---------- length ---------- */

function lengthPanel() {
  const box = el("fieldset", {}, el("legend", {}, "Length"));
  if (!MOT.anim) return box;
  const count = el("input", { type: "number", min: 1, max: 60, value: 1, style: "width:50px" });
  box.append(el("div", { class: "row" }, `${MOT.anim.frames} frames. `, count,
    el("button", { onclick: () => insertFrames(Number(count.value)) }, "Insert after this frame"),
    el("button", { onclick: () => deleteFrames(Number(count.value)) }, "Delete from this frame")),
    el("p", { class: "note" }, "Changing the length rewrites every joint's tracks. CTB clips that use this file keep their frame ranges; adjust them in the Animation tab."));
  return box;
}

function resizeAll(frames, edit) {
  MOT.anim.joints.forEach((j, i) => {
    for (const key of ["t", "r", "s"]) if (Array.isArray(j[key])) edit(j[key]);
    if (Array.isArray(j.t) || Array.isArray(j.r)) MOT.edited.add(i);
  });
  MOT.anim.frames = frames;
  MOT.lengthDirty = true;
  for (const keys of MOT.keys.values()) for (const k of [...keys]) if (k >= MOT.anim.frames) keys.delete(k);
  MOT.scene.setMotion("subject", MOT.anim);
  setMotionFrame(Math.min(MOT.frame, MOT.anim.frames - 1));
  renderDetail();
}

function insertFrames(count) {
  const f = MOT.frame;
  resizeAll(MOT.anim.frames + count, track => track.splice(f + 1, 0, ...Array.from({ length: count }, () => [...track[f]])));
}

function deleteFrames(count) {
  const f = MOT.frame;
  const removed = Math.min(count, MOT.anim.frames - f);
  if (MOT.anim.frames - removed < 1) return;
  resizeAll(MOT.anim.frames - removed, track => track.splice(f, removed));
}

/* ---------- playback ---------- */

function setMotionFrame(f) {
  if (!MOT.anim) return;
  MOT.frame = Math.max(0, Math.min(MOT.anim.frames - 1, f));
  if (MOT.scene) MOT.scene.setFrame(MOT.frame);
  const slider = document.getElementById("motion-slider");
  if (slider) { slider.max = MOT.anim.frames - 1; slider.value = MOT.frame; }
  updatePoseInputs();
  drawCurves();
  drawMaterialCurves();
  updateMaterialInputs();
}

function updateMaterialInputs() {
  const ma = effectAnim();
  if (!ma || MOT.source !== "effect") return;
  const color = ma.material?.materials[MOT.material], srt = ma.srt?.materials[MOT.material];
  for (const input of document.querySelectorAll("[data-mat],[data-srt]")) {
    if (document.activeElement === input) continue;
    if (input.dataset.mat === "alpha" && color) input.value = Math.round(color.alpha[Math.min(MOT.frame, color.alpha.length - 1)] * 31);
    else if (input.dataset.mat === "diffuse" && color) input.value = "#" + color.diffuse[Math.min(MOT.frame, color.diffuse.length - 1)].map(v => Math.round(v * 255).toString(16).padStart(2, "0")).join("");
    else if (input.dataset.srt && srt) input.value = srt[Math.min(MOT.frame, srt.length - 1)][Number(input.dataset.srt)].toFixed(3);
  }
}

function playMotion() {
  if (!MOT.anim) return;
  MOT.playing = true;
  let frame = MOT.frame >= MOT.anim.frames - 1 ? 0 : MOT.frame, last = performance.now();
  const tick = now => {
    if (!MOT.playing || S.tab !== "motion") return;
    frame += (now - last) / (1000 / 60);
    last = now;
    if (frame >= MOT.anim.frames) { MOT.playing = false; setMotionFrame(MOT.anim.frames - 1); return; }
    setMotionFrame(Math.floor(frame));
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
}

/* ---------- curves ---------- */

const CURVE_CHANNELS = [["rx", "#e06c6c"], ["ry", "#6cc070"], ["rz", "#6c9ce0"], ["tx", "#e8b4b4"], ["ty", "#b4e0b4"], ["tz", "#b4c8f0"]];

function curveValues() {
  const tr = jointTracks(MOT.joint, false);
  const out = Object.fromEntries(CURVE_CHANNELS.map(([c]) => [c, []]));
  let prev = null;
  for (let k = 0; k < MOT.anim.frames; k++) {
    let e = Rot.toEuler(tr.r[k]);
    if (prev) e = e.map((v, a) => { while (v - prev[a] > 180) v -= 360; while (v - prev[a] < -180) v += 360; return v; });
    prev = e;
    out.rx.push(e[0]); out.ry.push(e[1]); out.rz.push(e[2]);
    out.tx.push(tr.t[k][0]); out.ty.push(tr.t[k][1]); out.tz.push(tr.t[k][2]);
  }
  return out;
}

function drawCurves() {
  const canvas = document.getElementById("motion-curves");
  if (!canvas || !MOT.anim || !MOT.model) return;
  canvas.width = canvas.clientWidth;
  const ctx = canvas.getContext("2d");
  const W = canvas.width, H = canvas.height, n = MOT.anim.frames;
  ctx.fillStyle = "#1c1e22";
  ctx.fillRect(0, 0, W, H);
  const values = curveValues();
  const x = k => 30 + (k / Math.max(1, n - 1)) * (W - 40);
  const ranges = {};
  for (const group of [["rx", "ry", "rz"], ["tx", "ty", "tz"]]) {
    const all = group.flatMap(c => values[c]);
    let lo = Math.min(...all), hi = Math.max(...all);
    if (hi - lo < 1e-3) { lo -= 1; hi += 1; }
    for (const c of group) ranges[c] = [lo, hi];
  }
  MOT.curveLayout = { x, ranges, values, W, H, n };
  const y = (c, v) => { const [lo, hi] = ranges[c]; const top = c[0] === "r" ? 8 : H / 2 + 8, h = H / 2 - 16; return top + h - ((v - lo) / (hi - lo)) * h; };
  MOT.curveLayout.y = y;
  ctx.strokeStyle = "#333";
  ctx.beginPath(); ctx.moveTo(0, H / 2); ctx.lineTo(W, H / 2); ctx.stroke();
  for (const [c, color] of CURVE_CHANNELS) {
    ctx.strokeStyle = color;
    ctx.lineWidth = MOT.curveChannel === c ? 2.5 : 1;
    ctx.beginPath();
    values[c].forEach((v, k) => (k ? ctx.lineTo(x(k), y(c, v)) : ctx.moveTo(x(k), y(c, v))));
    ctx.stroke();
  }
  ctx.lineWidth = 1;
  ctx.fillStyle = "#f0d060";
  for (const k of jointKeys()) {
    ctx.beginPath(); ctx.moveTo(x(k), H / 2 - 5); ctx.lineTo(x(k) + 5, H / 2); ctx.lineTo(x(k), H / 2 + 5); ctx.lineTo(x(k) - 5, H / 2); ctx.fill();
  }
  ctx.strokeStyle = "#fff";
  ctx.beginPath(); ctx.moveTo(x(MOT.frame), 0); ctx.lineTo(x(MOT.frame), H); ctx.stroke();
  ctx.font = "11px system-ui";
  CURVE_CHANNELS.forEach(([c, color], i) => { ctx.fillStyle = color; ctx.fillText(c + (MOT.curveChannel === c ? " *" : ""), 2, 14 + i * 13 + (c[0] === "t" ? H / 2 - 39 : 0)); });
}

function bindCurves() {
  const canvas = document.getElementById("motion-curves");
  if (!canvas || canvas.bound) return;
  canvas.bound = true;
  let dragging = false;
  const at = e => {
    const L = MOT.curveLayout;
    if (!L) return null;
    const r = canvas.getBoundingClientRect();
    const px = e.clientX - r.left, py = e.clientY - r.top;
    const frame = Math.round(((px - 30) / (L.W - 40)) * (L.n - 1));
    return { px, py, frame: Math.max(0, Math.min(L.n - 1, frame)) };
  };
  canvas.addEventListener("mousedown", e => {
    const p = at(e);
    if (!p) return;
    const L = MOT.curveLayout;
    let best = null, bestD = 8;
    for (const [c] of CURVE_CHANNELS) {
      const d = Math.abs(L.y(c, L.values[c][p.frame]) - p.py);
      if (d < bestD) { bestD = d; best = c; }
    }
    if (best) { MOT.curveChannel = best; dragging = true; }
    setMotionFrame(p.frame);
  });
  window.addEventListener("mouseup", () => { dragging = false; });
  canvas.addEventListener("mousemove", e => {
    if (!dragging || !MOT.curveChannel) return;
    const p = at(e);
    const L = MOT.curveLayout, c = MOT.curveChannel;
    const [lo, hi] = L.ranges[c];
    const top = c[0] === "r" ? 8 : L.H / 2 + 8, h = L.H / 2 - 16;
    const value = lo + ((top + h - p.py) / h) * (hi - lo);
    if (p.frame !== MOT.frame) setMotionFrame(p.frame);
    setPoseValue(c[0], { x: 0, y: 1, z: 2 }[c[1]], value);
  });
}

/* ---------- save ---------- */

async function confirmDiscardMotion() {
  if (!motionDirty()) return true;
  return confirmDialog("Discard motion edits?", el("p", {}, "Unsaved pose edits will be lost."), "Discard");
}

async function saveMotion() {
  const joints = {};
  for (const i of MOT.edited) joints[i] = { t: MOT.anim.joints[i].t, r: MOT.anim.joints[i].r };
  try {
    const written = [];
    if (MOT.edited.size || MOT.lengthDirty) {
      written.push(...(await api("/api/nitro/motion", { path: MOT.path, anim: 0, frames: MOT.anim.frames, joints })).written);
    }
    if (MOT.editedMats.size) {
      const ma = effectAnim(), body = { pac: MOT.path.replace(/\/[^/]+$/, ""), material: {}, srt: {} };
      for (const [name, kinds] of MOT.editedMats) {
        if (kinds.has("material")) body.material[name] = ma.material.materials[name];
        if (kinds.has("srt")) body.srt[name] = ma.srt.materials[name];
      }
      written.push(...(await api("/api/nitro/effect", body)).written);
    }
    setStatus(written.length ? `Saved ${written.join(", ")}` : "Motion unchanged");
    await loadMotionFile();
  } catch (e) {
    await confirmDialog("Saving the motion failed", el("p", {}, e.message), "OK");
  }
}

/* ---------- effect materials: fade, colour and texture scroll ---------- */

const effectAnim = () => MOT.scene?.entities.get("subject")?.matAnim;

function effectPanel() {
  const box = el("fieldset", {}, el("legend", {}, "Effect materials"));
  const ma = effectAnim();
  if (!ma || !MOT.model) return box;
  const names = MOT.model.json.materials.map(m => m.name).filter(n => ma.material?.materials[n] || ma.srt?.materials[n]);
  if (!names.length) { box.append(el("p", { class: "note" }, "This effect has no material or texture animations.")); return box; }
  if (!names.includes(MOT.material)) MOT.material = names[0];
  const pick = el("select", { onchange: () => { MOT.material = pick.value; renderDetail(); } },
    names.map(n => { const tex = MOT.model.json.materials.find(m => m.name === n)?.texture?.name; return el("option", { value: n, selected: n === MOT.material }, `${n}${tex ? ` (${tex})` : ""}${MOT.editedMats.has(n) ? " *" : ""}`); }));
  box.append(el("div", { class: "row" }, "Material ", pick));
  const color = ma.material?.materials[MOT.material], srt = ma.srt?.materials[MOT.material];
  const f = () => Math.min(MOT.frame, (color ? ma.material.frames : ma.srt.frames) - 1);
  const grid = el("div", { class: "pose-grid" });
  if (color) {
    const alpha = el("input", { type: "number", min: 0, max: 31, step: 1, value: Math.round(color.alpha[f()] * 31), "data-mat": "alpha" });
    alpha.addEventListener("change", () => editMaterial("material", (k, w) => { color.alpha[k] += (Number(alpha.value) / 31 - color.alpha[k]) * w; }));
    const hex = c => "#" + c.map(v => Math.round(v * 255).toString(16).padStart(2, "0")).join("");
    const tint = el("input", { type: "color", value: hex(color.diffuse[f()]), "data-mat": "diffuse" });
    tint.addEventListener("change", () => {
      const rgb = [1, 3, 5].map(i => parseInt(tint.value.slice(i, i + 2), 16) / 255);
      editMaterial("material", (k, w) => { color.diffuse[k] = color.diffuse[k].map((v, i) => v + (rgb[i] - v) * w); });
    });
    grid.append(el("span", {}, "Fade"), el("label", { title: "Alpha 0-31 at this frame" }, "α", alpha), el("label", { title: "Diffuse colour at this frame" }, "colour", tint), el("span"));
  }
  if (srt) {
    for (const [label, pair, step] of [["Scroll", [4, 5], 0.01], ["Scale", [0, 1], 0.05]]) {
      grid.append(el("span", {}, label));
      for (const [axis, index] of [["S", pair[0]], ["T", pair[1]]]) {
        const input = el("input", { type: "number", step, value: srt[f()][index].toFixed(3), "data-srt": index });
        input.addEventListener("change", () => editMaterial("srt", (k, w) => { srt[k][index] += (Number(input.value) - srt[k][index]) * w; }));
        grid.append(el("label", {}, axis, input));
      }
      grid.append(el("span"));
    }
  }
  box.append(grid, el("canvas", { id: "material-curves", height: 90, style: "width:100%;display:block;border-radius:4px" }),
    el("p", { class: "note" }, "Values apply over the edit range set under Pose. Fade is the material's alpha (0 hides it); scroll moves its texture per frame. The curve shows alpha (white) and scroll S/T (orange/blue); drag it to draw the fade."));
  requestAnimationFrame(() => { drawMaterialCurves(); bindMaterialCurves(); });
  return box;
}

function editMaterial(kind, apply) {
  for (const [k, w] of scopeWeights()) apply(k, w);
  if (!MOT.editedMats.has(MOT.material)) MOT.editedMats.set(MOT.material, new Set());
  MOT.editedMats.get(MOT.material).add(kind);
  const e = MOT.scene.entities.get("subject");
  MOT.scene.setEntityFrame("subject", e.frame);
  drawMaterialCurves();
  const save = document.getElementById("save-motion");
  if (save) save.disabled = false;
  setStatus("Unsaved effect edits", "dirty");
}

function drawMaterialCurves() {
  const canvas = document.getElementById("material-curves");
  const ma = effectAnim();
  if (!canvas || !ma) return;
  canvas.width = canvas.clientWidth;
  const ctx = canvas.getContext("2d"), W = canvas.width, H = canvas.height;
  ctx.fillStyle = "#1c1e22";
  ctx.fillRect(0, 0, W, H);
  const color = ma.material?.materials[MOT.material], srt = ma.srt?.materials[MOT.material];
  const n = color ? color.alpha.length : srt ? srt.length : 1;
  const x = k => 4 + (k / Math.max(1, n - 1)) * (W - 8);
  const line = (values, lo, hi, stroke) => {
    ctx.strokeStyle = stroke;
    ctx.beginPath();
    values.forEach((v, k) => { const y = H - 4 - ((v - lo) / (hi - lo || 1)) * (H - 8); if (k) ctx.lineTo(x(k), y); else ctx.moveTo(x(k), y); });
    ctx.stroke();
  };
  if (srt) for (const [i, c] of [[4, "#e8a050"], [5, "#6c9ce0"]]) {
    const v = srt.map(r => r[i]);
    line(v, Math.min(...v), Math.max(...v), c);
  }
  if (color) line(color.alpha, 0, 1, "#fff");
  ctx.strokeStyle = "#f0d060";
  ctx.beginPath(); ctx.moveTo(x(MOT.frame), 0); ctx.lineTo(x(MOT.frame), H); ctx.stroke();
}

function bindMaterialCurves() {
  const canvas = document.getElementById("material-curves");
  if (!canvas || canvas.bound) return;
  canvas.bound = true;
  let down = false;
  const set = e => {
    const color = effectAnim()?.material?.materials[MOT.material];
    if (!color) return;
    const r = canvas.getBoundingClientRect();
    const k = Math.max(0, Math.min(color.alpha.length - 1, Math.round(((e.clientX - r.left - 4) / (r.width - 8)) * (color.alpha.length - 1))));
    const value = Math.max(0, Math.min(1, 1 - (e.clientY - r.top - 4) / (r.height - 8)));
    color.alpha[k] = Math.round(value * 31) / 31;
    if (!MOT.editedMats.has(MOT.material)) MOT.editedMats.set(MOT.material, new Set());
    MOT.editedMats.get(MOT.material).add("material");
    setMotionFrame(k);
    drawMaterialCurves();
    const save = document.getElementById("save-motion");
    if (save) save.disabled = false;
  };
  canvas.addEventListener("mousedown", e => { down = true; set(e); });
  canvas.addEventListener("mousemove", e => { if (down) set(e); });
  window.addEventListener("mouseup", () => { down = false; });
}
