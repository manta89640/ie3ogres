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
    root.append(ActEditor.panel());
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
  root.append(ActEditor.panel());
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

/* ---------- 3D preview: the act script's schedule played on the camera rig, players, ball and effects ---------- */

function previewCanvas() {
  if (!ANIM.stage) {
    ANIM.canvas = el("canvas", { id: "scene-preview" });
    ANIM.fade = el("div", { class: "stage-fade" });
    ANIM.spriteLayer = el("div", { class: "stage-sprites" });
    ANIM.stage = el("div", { class: "preview-stage" }, ANIM.canvas, ANIM.spriteLayer, ANIM.fade);
  }
  return ANIM.stage;
}

/* Partners as the preview picks them: unitNo conditions, then other learners of the move, then teammates. */
function partnersOf(cmd, shooter) {
  const c = S.data.commands[cmd] || {};
  const out = [];
  for (const k of [1, 2]) if (c[`partner${k}Param`] === 1 && c[`partner${k}Value`] > 0) out.push(c[`partner${k}Value`]);
  const learners = S.data.players.filter(p => p.unitNo && p.unitNo !== shooter && [0, 1, 2, 3].some(k => p[`learn${k}Command`] === cmd));
  for (const p of learners) if (!out.includes(p.unitNo)) out.push(p.unitNo);
  const team = (S.data.teams || []).find(t => t.members?.some(m => m.unitNo === shooter));
  for (const m of team?.members || []) if (m.unitNo && m.unitNo !== shooter && !out.includes(m.unitNo)) out.push(m.unitNo);
  return out;
}

/* The home kit of the player's first team, keeper kit for goalkeepers (wearset rows: field, keeper, away, away keeper). */
function matchKit(unitNo) {
  const team = (S.data.teams || []).find(t => t.code && t.members?.some(m => m.unitNo === unitNo));
  const player = S.data.players.find(p => p.unitNo === unitNo);
  if (!team || !player) return null;
  return { wearNo: team.wearNoNext || team.wearNo, wearType: player.position === 1 ? 1 : 0 };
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
  const total = ANIM.schedule?.total || maxFrame();
  const slider = el("input", { type: "range", id: "preview-slider", min: 0, max: total, value: ANIM.time || 0, style: "flex:1" });
  slider.addEventListener("input", () => setPreviewTime(Number(slider.value)));
  const view = el("select", { onchange: () => { ANIM.view = view.value; updatePreview(); } },
    el("option", { value: "game", selected: ANIM.view !== "free" }, "Game camera"), el("option", { value: "free", selected: ANIM.view === "free" }, "Free orbit"));
  const unit = el("input", { type: "number", value: ANIM.unitNo, style: "width:64px", title: "unitNo of the main player (the first one the script creates)" });
  unit.addEventListener("change", () => { ANIM.unitNo = Number(unit.value); ANIM.partnerChoice = null; ANIM.sceneKey = null; buildPreviewScene(); });
  const partners = el("input", { type: "text", value: (ANIM.partnerChoice || []).join(", "), placeholder: "auto", style: "width:80px",
    title: "unitNos of the partners (L2, L3), comma separated; empty picks other learners of the move, then teammates" });
  partners.addEventListener("change", () => {
    ANIM.partnerChoice = partners.value.split(/[ ,]+/).map(Number).filter(n => n > 0);
    ANIM.sceneKey = null;
    buildPreviewScene();
  });
  box.append(previewCanvas(), el("div", { class: "preview-controls" },
    el("button", { onclick: playScript }, "Play"), el("button", { onclick: () => { ANIM.playing = false; } }, "Stop"),
    slider, el("span", { id: "frame-label" }, `frame ${ANIM.time || 0}`), view, "Player", unit, "Partners", partners,
    el("label", {}, el("input", { type: "checkbox", checked: ANIM.showEffects !== false, onchange: e => { ANIM.showEffects = e.target.checked; updatePreview(); } }), " Effects"),
    el("button", { id: "edit-motion", onclick: () => { S.motionLink = ANIM.previewMotion; switchTab("motion"); }, disabled: !ANIM.previewMotion }, "Edit player motion")),
    el("p", { class: "note", id: "preview-note" }, ANIM.schedule ? scheduleSummary() : "Runs the act script: its timelines start the players', ball's, effects' and camera's clips; frames count script time (1/60 s)."));
  requestAnimationFrame(buildPreviewScene);
  return box;
}

function scheduleSummary() {
  const s = ANIM.schedule;
  const names = [...s.players.values()].map(p => S.data.players.find(x => x.unitNo === p.unit)?.nickname || p.unit).join(", ");
  return `Script time ${s.total} frames: players ${names}; ${s.effects.size} effects, ${s.camera.length} camera clips. ` +
    "Free orbit: drag to orbit, right-drag to pan, wheel to zoom.";
}

async function currentActTree() {
  await ActEditor.ensureCatalog();
  const code = ANIM.list.scripts.some(s => s.act === ANIM.list.act) ? ANIM.list.act : ANIM.list.scripts[0]?.act;
  if (code === undefined) return null;
  const edited = ACT.scripts.get(code);
  if (edited) return edited.tree;
  return (await api(`/api/act/script?code=${code}`)).tree;
}

async function buildPreviewScene() {
  const stage = previewCanvas();
  if (!stage.isConnected) return;
  if (!ANIM.scene) ANIM.scene = new Scene3D(ANIM.canvas);
  const key = `${ANIM.cmd}|${ANIM.unitNo}|${ANIM.partnerChoice}|${ACT.scripts.get(ANIM.list.act)?.text?.length ?? ""}`;
  if (ANIM.sceneKey === key) { updatePreview(); return; }
  ANIM.sceneKey = key;
  const build = (ANIM.build = (ANIM.build || 0) + 1);
  const stale = () => build !== ANIM.build;
  const scene = ANIM.scene;
  for (const id of [...scene.entities.keys()]) scene.remove(id);
  try {
    const tree = await currentActTree();
    if (!tree) throw new Error("This hissatsu has no act script to run.");
    const sched = await compileActScript(tree, { unitNo: ANIM.unitNo, partners: [...(ANIM.partnerChoice || []), ...partnersOf(ANIM.cmd, ANIM.unitNo)], act: ANIM.list.act });
    if (stale()) return;
    ANIM.schedule = sched;
    const cam = ANIM.list.assets.find(a => a.kind === "camera");
    if (cam) {
      const rig = await scene.addEntity("camera", [cam.slots.find(x => x.name.endsWith(".nsbmd")).path]);
      rig.visible = false;
      scene.setMotion("camera", ANIM.camera.anims[0]);
      ANIM.rigJoints = { eye: rig.models[0].nodes.findIndex(n => n.name === "eye"), lookat: rig.models[0].nodes.findIndex(n => n.name === "lookat") };
    }
    const actors = [];
    ANIM.actors = actors;
    let first = true;
    for (const [key, p] of sched.players) {
      const id = `player:${key}`;
      const entity = await scene.addPlayer(id, p.unit, matchKit(p.unit));
      const motion = motionPacFor(p.unit);
      if (motion) {
        const path = motion.pac.slots.find(x => x.name.endsWith(".nsbca")).path;
        scene.setMotion(id, (await Scene3D.loadMotion(path)).anims[0]);
        if (first) ANIM.previewMotion = { path, unitNo: p.unit };
        first = false;
        actors.push({ id, clips: p.clips, records: await pacClips(motion.path), placement: M43.fromTRS(p.pos, Rot.fromEuler([0, 0, 0]), [1, 1, 1]) });
      }
      entity.visible = false;
    }
    if (sched.ball?.pac) {
      await scene.addEntity("ball", [`model/obj/ball_nsbmd/ball${String(sched.ball.model).padStart(8, "0")}.nsbmd`]);
      const path = sched.ball.pac.slots[0].path.replace(/\/[^/]+$/, "");
      scene.setMotion("ball", (await Scene3D.loadMotion(`${path}/02.nsbca`)).anims[0]);
      actors.push({ id: "ball", clips: sched.ball.clips, records: await pacClips(path), placement: M43.fromTRS(sched.ball.pos, Rot.fromEuler([0, 0, 0]), [1, 1, 1]) });
    }
    for (const [slot, e] of sched.effects) {
      if (!e.pac) continue;
      const id = `effect:${slot}`;
      try {
        const entity = await scene.addEffect(id, e.pac);
        entity.screen = e.modes.some(m => m.mode === 4) || e.mode === 4;
        const pos = entity.screen ? [e.pos[0], -e.pos[1], e.pos[2]] : e.pos;
        actors.push({ id, effect: e, clips: e.clips, records: await pacClips(e.pac), placement: M43.fromTRS(pos, Rot.fromEuler(e.rot), e.scale) });
      } catch (err) {
        console.warn(err);
      }
    }
    if (stale()) return;
    ANIM.camActor = { clips: sched.camera, records: sched.cameraClips };
    await loadSprites(sched);
    const slider = document.getElementById("preview-slider");
    if (slider) slider.max = sched.total;
    const note = document.getElementById("preview-note");
    if (note) note.textContent = scheduleSummary();
  } catch (e) {
    ANIM.schedule = null;
    setStatus(e.message, "error");
  }
  const edit = document.getElementById("edit-motion");
  if (edit) edit.disabled = !ANIM.previewMotion;
  updatePreview();
}

async function loadSprites(sched) {
  ANIM.spriteLayer.replaceChildren();
  ANIM.sprites = [];
  for (const [slot, sp] of sched.sprites) {
    if (!sp.file) continue;
    const dir = sp.file.startsWith("mbv_c") ? "mbv_c/" : "";
    const base = `pic3d/script/${dir}${sp.file}`;
    const meta = await fetch(`/api/anim/asset?path=${encodeURIComponent(base + ".json")}`).then(r => (r.ok ? r.json() : null)).catch(() => null);
    const cell = meta?.Cells?.[0] || { x: 0, y: 0, w: 64, h: 32 };
    const node = el("div", { class: "stage-sprite" });
    node.style.backgroundImage = `url("/api/nitro/sprite?path=${encodeURIComponent(base + ".png")}")`;
    Object.assign(node.dataset, { w: cell.w, h: cell.h, cx: cell.x, cy: cell.y });
    ANIM.spriteLayer.append(node);
    ANIM.sprites.push({ node, sp, cell });
  }
}

function spriteState(sp, T) {
  let x = 0, y = 0;
  for (const k of sp.keys) {
    if (k.t > T) break;
    if (!k.frames || T >= k.t + k.frames) { x = k.x; y = k.y; continue; }
    const u = (T - k.t) / k.frames;
    x += (k.x - x) * u; y += (k.y - y) * u;
  }
  let shown = false;
  for (const s of sp.shown) if (s.t <= T) shown = s.on;
  return { x, y, shown };
}

function fadeLevel(T) {
  let level = 1, white = false;
  for (const f of ANIM.schedule?.fades || []) {
    if (f.t > T) break;
    const u = Math.min(1, (T - f.t) / f.frames);
    level = f.out ? u : 1 - u;
    white = f.white;
  }
  return { level, white };
}

function updatePreview() {
  const scene = ANIM.scene;
  if (!scene || !ANIM.schedule || !ANIM.camActor) return;
  const T = ANIM.time || 0;
  const camFrame = actorFrame(ANIM.camActor.clips, ANIM.camActor.records, T);
  if (scene.entities.has("camera")) scene.setEntityFrame("camera", camFrame ?? 0);
  for (const actor of ANIM.actors) {
    const entity = scene.entities.get(actor.id);
    if (!entity) continue;
    const f = actorFrame(actor.clips, actor.records, T);
    entity.visible = f !== null && (!actor.effect || (ANIM.showEffects !== false && effectMode(actor.effect, T) !== 0));
    entity.placement = actor.placement;
    if (f !== null) scene.setEntityFrame(actor.id, f);
  }
  if (ANIM.view !== "free" && ANIM.rigJoints && ANIM.rigJoints.eye >= 0) {
    const eye = scene.jointWorld("camera", ANIM.rigJoints.eye), at = scene.jointWorld("camera", ANIM.rigJoints.lookat);
    scene.setGameCamera(eye.slice(9), at.slice(9));
    scene.showGrid = false;
  } else {
    scene.setGameCamera(null);
    scene.showGrid = true;
  }
  const k = ANIM.canvas.clientWidth / 256;
  for (const { node, sp, cell } of ANIM.sprites || []) {
    const st = spriteState(sp, T);
    node.style.display = st.shown ? "" : "none";
    Object.assign(node.style, {
      width: `${cell.w * k}px`, height: `${cell.h * k}px`, left: `${(st.x - cell.w / 2) * k}px`, top: `${(st.y - cell.h / 2) * k}px`,
      backgroundPosition: `${-cell.x * k}px ${-cell.y * k}px`, backgroundSize: `${256 * k}px auto`,
    });
  }
  const fade = fadeLevel(T);
  ANIM.fade.style.opacity = String(fade.level);
  ANIM.fade.style.background = fade.white ? "#fff" : "#000";
  if (camFrame !== null) {
    ANIM.frame = Math.floor(camFrame);
    const ph = document.getElementById("playhead");
    if (ph) ph.style.left = `${120 + camFrame * ANIM.scale}px`;
  }
}

function setPreviewTime(T) {
  ANIM.time = Math.max(0, Math.min(ANIM.schedule?.total ?? T, T));
  const label = document.getElementById("frame-label");
  if (label) label.textContent = `frame ${ANIM.time}`;
  const slider = document.getElementById("preview-slider");
  if (slider) slider.value = ANIM.time;
  updatePreview();
}

/* Timeline clicks give a camera-file frame: jump to the first script time that shows it. */
function setFrame(f) {
  ANIM.frame = f;
  const ph = document.getElementById("playhead");
  if (ph) ph.style.left = `${120 + f * ANIM.scale}px`;
  if (!ANIM.schedule) return;
  for (let T = 0; T <= ANIM.schedule.total; T++) {
    if (Math.floor(actorFrame(ANIM.camActor.clips, ANIM.camActor.records, T) ?? -1) === f) { setPreviewTime(T); return; }
  }
}

function playScript() {
  if (!ANIM.schedule) return;
  ANIM.playing = true;
  let T = (ANIM.time || 0) >= ANIM.schedule.total ? 0 : ANIM.time || 0, last = performance.now();
  const tick = now => {
    if (!ANIM.playing || S.tab !== "animation") return;
    T += (now - last) / (1000 / 60);
    last = now;
    if (T >= ANIM.schedule.total) { ANIM.playing = false; setPreviewTime(ANIM.schedule.total); return; }
    setPreviewTime(Math.floor(T));
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
}

function playClip(rec) {
  if (!rec) { playScript(); return; }
  const camTrack = ANIM.tracks.find(t => t.asset.kind === "camera");
  if (camTrack && ANIM.tracks.find(t => t.asset.kind === "camera" && clipRecords(t).includes(rec))) setFrame(rec.args[1] / FX);
  playScript();
}
