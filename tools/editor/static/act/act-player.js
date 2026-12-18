"use strict";

/* Runs a hissatsu act script into a schedule (who plays which clip when, effect placement, sprites, fades)
   and poses the 3D preview from it at any script frame. Timing follows the interpreter's rules:
   '&' statements start and move on, waiting clips block until they end, a timeline ends when its
   at_frame blocks have finished and the camera and player clips it started have played out. */

const OP = {
  function: 0x3001, fade_in: 0x3004, fade_out: 0x3005, load_sprite: 0x3008, set_sprite_pos: 0x300A, move_sprite: 0x300B,
  show_sprite: 0x300E, create_player: 0x301F, set_player_pos: 0x3021, load_player_motion: 0x3025, play_player_clip: 0x3026,
  load_ball: 0x3029, set_ball_pos: 0x302B, load_ball_motion: 0x302D, play_ball_clip: 0x302E, load_effect: 0x3031,
  set_effect_pos: 0x3033, set_effect_rot: 0x3035, set_effect_scale: 0x3037, play_effect_clip: 0x3038, set_effect_mode: 0x303B,
  play_camera_clip: 0x3048, set_act_code: 0x304A, if: 0x6008, timeline: 0x6013, at_frame: 0x6014, set: 0x7001,
  eq: 0x7003, add: 0x7009, sub: 0x700A, shooter: 0x4009, clip_length: 0x4005, partner: 0x408B,
};
const DEFAULT_FADE = 16;

const ActPlayer = {
  schedule: null,
  invalidate() { ActPlayer.schedule = null; ANIM.sceneKey = null; },
  play() { playScript(); },
  trackFor() { return null; },
};

/* Clip records of a pac's CTB, fetched once per pac. */
const clipCache = new Map();
async function pacClips(pacPath) {
  if (!clipCache.has(pacPath)) {
    clipCache.set(pacPath, (async () => {
      for (const name of ["01.ctb", "02.ctb"]) {
        const ctb = await api(`/api/anim/ctb?path=${encodeURIComponent(`${pacPath}/${name}`)}`).catch(() => null);
        if (ctb) return clipRecords({ ctb });
      }
      return [];
    })());
  }
  return clipCache.get(pacPath);
}

/* The player motion pac of this act for a unit's body type (pcm<act><bodyType>), else the first one. */
function motionPacFor(unitNo) {
  const player = S.data.players.find(p => p.unitNo === unitNo);
  const motions = ANIM.list.assets.filter(a => a.kind === "motion");
  const pac = motions.find(a => a.index === player?.bodyType) || motions[0];
  return pac ? { pac, path: pac.slots[0].path.replace(/\/[^/]+$/, "") } : null;
}

function clipFrames(rec) {
  const speed = rec.args[3] / FX || 1;
  return Math.max(1, Math.ceil((rec.args[2] - rec.args[1]) / FX / speed));
}

/* Compiles the script tree into a schedule; ctx supplies the shooter's unitNo, the hissatsu and the act code. */
async function compileActScript(tree, ctx) {
  const vars = new Map();
  const sched = {
    players: new Map(), ball: null, effects: new Map(), camera: [], sprites: new Map(), fades: [], total: 0,
    act: ctx.act,
  };
  const actPacs = { camera: null, ball: null };
  for (const a of ANIM.list.assets) if (a.kind === "camera") actPacs.camera = a; else if (a.kind === "ball") actPacs.ball = a;
  const cameraClips = actPacs.camera ? await pacClips(actPacs.camera.slots[0].path.replace(/\/[^/]+$/, "")) : [];
  let actCode = ctx.act;
  const scopes = [];
  const clipEnds = end => { if (scopes.length) scopes[scopes.length - 1].push(end); };

  const value = arg => {
    if (!arg) return 0;
    if ("int" in arg) return arg.int;
    if ("fixed" in arg) return arg.fixed;
    if ("str" in arg) return arg.str;
    if ("var" in arg) return vars.get(arg.var);
    if ("expr" in arg) return evaluate(arg.expr);
    return undefined;
  };
  const evaluate = node => {
    const a = node.args.map(value);
    switch (node.op) {
      case OP.shooter: return { unit: ctx.unitNo, role: 0 };
      case OP.partner: return { unit: ctx.partners[a[2]] ?? ctx.unitNo, role: a[2] + 1 };
      case OP.clip_length: { const r = cameraClips.find(c => c.args[0] === a[0]); return r ? clipFrames(r) : 0; }
      case OP.add: return (a[0] ?? 0) + (a[1] ?? 0);
      case OP.sub: return (a[0] ?? 0) - (a[1] ?? 0);
      case OP.eq: return a[0] !== undefined && a[0] === a[1];
      default: return undefined;
    }
  };
  /* Players are keyed by their script variable; units the preview can't resolve become the chosen
     player (first) and then the partners. */
  const playerOf = arg => {
    const key = arg?.var ?? JSON.stringify(arg);
    if (!sched.players.has(key)) {
      const v = value(arg);
      const order = sched.players.size;
      const fallback = order === 0 ? ctx.unitNo : ctx.partners[order - 1] ?? ctx.unitNo;
      const unit = typeof v === "object" && v ? v.unit : typeof v === "number" && v > 0 ? v : fallback;
      sched.players.set(key, { unit, clips: [], pos: [0, 0, 0] });
    }
    return sched.players.get(key);
  };
  const effectOf = slot => {
    if (!sched.effects.has(slot)) sched.effects.set(slot, { pac: null, mode: 1, modes: [], pos: [0, 0, 0], rot: [0, 0, 0], scale: [1, 1, 1], clips: [] });
    return sched.effects.get(slot);
  };
  const spriteOf = slot => {
    if (!sched.sprites.has(slot)) sched.sprites.set(slot, { file: null, keys: [], shown: [] });
    return sched.sprites.get(slot);
  };

  /* Runs one statement at time t; returns the time it finishes (t unless it waits). */
  async function statement(node, block, t) {
    const a = node.args.map(value);
    const waits = node.wait !== 0;
    switch (node.op) {
      case OP.set: if (node.args[0]?.ptr) vars.set(node.args[0].ptr, a[1]); return t;
      case OP.set_act_code: actCode = a[0]; return t;
      case OP.function: return block ? run(block, t) : t;
      case OP.if: return block && evaluate(node.args[0].expr ?? { op: 0, args: [] }) === true ? run(block, t) : t;
      case OP.timeline: {
        let end = t;
        scopes.push([]);
        for (let i = 0; block && i < block.length; i++) {
          const child = block[i];
          if (child.op !== OP.at_frame) continue;
          const inner = block[i + 1]?.block;
          const at = value(child.args[0]);
          if (typeof at === "number") end = Math.max(end, await run(inner || [], t + at));
        }
        return Math.max(end, ...scopes.pop());
      }
      case OP.create_player: playerOf(node.args[0]); return t;
      case OP.set_player_pos: playerOf(node.args[0]).pos = a.slice(2, 5); return t;
      case OP.play_player_clip: {
        const p = playerOf(node.args[0]);
        p.clips.push({ t, name: a[2], loop: a[3] === 1 });
        if (a[3] === 1) return t;
        const motion = motionPacFor(p.unit);
        const rec = motion && (await pacClips(motion.path)).find(r => r.args[0] === a[2]);
        const end = t + (rec ? clipFrames(rec) : 0);
        clipEnds(end);
        return waits ? end : t;
      }
      case OP.load_ball: sched.ball = sched.ball || { clips: [], pos: [0, 0, 0], pac: actPacs.ball, model: a[1] ?? 0 }; return t;
      case OP.set_ball_pos: if (sched.ball) sched.ball.pos = a.slice(1, 4); return t;
      case OP.play_ball_clip: if (sched.ball) sched.ball.clips.push({ t, name: a[1] }); return t;
      case OP.load_effect: {
        const code = (a.length > 2 ? a[2] : actCode) * 100 + a[1];
        Object.assign(effectOf(a[0]), { pac: `effect3d/eff/eff${String(code).padStart(8, "0")}.pac`, clips: [], from: t });
        return t;
      }
      case OP.set_effect_mode: {
        const e = effectOf(a[0]);
        if (!e.modes.length) e.mode = a[1];
        e.modes.push({ t, mode: a[1] });
        return t;
      }
      case OP.set_effect_pos: effectOf(a[0]).pos = a.slice(1, 4); return t;
      case OP.set_effect_rot: effectOf(a[0]).rot = a.slice(1, 4); return t;
      case OP.set_effect_scale: effectOf(a[0]).scale = a.length > 2 ? a.slice(1, 4) : [a[1], a[1], a[1]]; return t;
      case OP.play_effect_clip: {
        const e = effectOf(a[0]);
        e.clips.push({ t, name: a[1], loop: a[2] === 1 });
        if (!waits || a[2] === 1 || !e.pac) return t;
        const rec = (await pacClips(e.pac)).find(r => r.args[0] === a[1]);
        return t + (rec ? clipFrames(rec) : 0);
      }
      case OP.play_camera_clip: {
        sched.camera.push({ t, name: a[0] });
        const rec = cameraClips.find(r => r.args[0] === a[0]);
        if (!rec) return t;
        clipEnds(t + clipFrames(rec));
        return waits ? t + clipFrames(rec) : t;
      }
      case OP.load_sprite: spriteOf(a[0]).file = a[1]; return t;
      case OP.set_sprite_pos: spriteOf(a[0]).keys.push({ t, x: a[1], y: a[2], frames: 0 }); return t;
      case OP.move_sprite: spriteOf(a[0]).keys.push({ t, x: a[1], y: a[2], frames: a[3] }); return waits ? t + a[3] : t;
      case OP.show_sprite: spriteOf(a[0]).shown.push({ t, on: a[1] !== 0 }); return t;
      case OP.fade_in:
      case OP.fade_out: {
        const frames = typeof a[1] === "number" && a[1] > 0 ? a[1] : DEFAULT_FADE;
        sched.fades.push({ t, frames, out: node.op === OP.fade_out, white: (a[0] & 0x20) !== 0 });
        return waits ? t + frames : t;
      }
      default: return block ? run(block, t) : t;
    }
  }

  async function run(nodes, t) {
    for (let i = 0; i < nodes.length; i++) {
      const node = nodes[i];
      if (node.block) continue;
      const block = nodes[i + 1]?.block;
      t = await statement(node, block, t);
      sched.total = Math.max(sched.total, t);
    }
    return t;
  }

  await run(tree, 0);
  for (const clip of sched.camera) {
    const rec = cameraClips.find(r => r.args[0] === clip.name);
    if (rec) sched.total = Math.max(sched.total, clip.t + clipFrames(rec));
  }
  sched.cameraClips = cameraClips;
  return sched;
}

/* An effect's space mode at script time T (0 hides it). */
function effectMode(effect, T) {
  let mode = effect.mode;
  for (const m of effect.modes) if (m.t <= T) mode = m.mode;
  return mode;
}

/* NSBCA frame of an actor at script time T from its clip starts: holds the last frame, or loops. */
function actorFrame(clips, records, T) {
  let current = null;
  for (const c of clips) if (c.t <= T) current = c;
  if (!current) return null;
  const rec = records.find(r => r.args[0] === current.name);
  if (!rec) return null;
  const start = rec.args[1] / FX, end = rec.args[2] / FX, speed = rec.args[3] / FX || 1;
  let local = (T - current.t) * speed;
  const length = end - start;
  if (current.loop && length > 0) local %= length;
  return Math.min(start + local, end - 1);
}
