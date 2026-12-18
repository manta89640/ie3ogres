"use strict";

/* Nitro 3D scene: skinned NSBMD models posed by NSBCA joint animation, drawn with WebGL.
   Matrices are 4x3 row-vector transforms [r00..r22, tx, ty, tz] like the DS's MtxFx43. */

const M43 = {
  identity: () => [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0],
  mul(a, b) {
    const o = new Array(12);
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) o[i * 3 + j] = a[i * 3] * b[j] + a[i * 3 + 1] * b[3 + j] + a[i * 3 + 2] * b[6 + j];
    for (let j = 0; j < 3; j++) o[9 + j] = a[9] * b[j] + a[10] * b[3 + j] + a[11] * b[6 + j] + b[9 + j];
    return o;
  },
  fromTRS(t, r, s) {
    const o = new Array(12);
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) o[i * 3 + j] = r[i * 3 + j] * s[i];
    o[9] = t[0]; o[10] = t[1]; o[11] = t[2];
    return o;
  },
  apply(m, p) {
    return [0, 1, 2].map(j => p[0] * m[j] + p[1] * m[3 + j] + p[2] * m[6 + j] + m[9 + j]);
  },
  rotate(m, n) {
    return [0, 1, 2].map(j => n[0] * m[j] + n[1] * m[3 + j] + n[2] * m[6 + j]);
  },
  invertRigid(m) {
    const r = [m[0], m[3], m[6], m[1], m[4], m[7], m[2], m[5], m[8]];
    const t = [0, 1, 2].map(j => -(m[9] * r[j] + m[10] * r[3 + j] + m[11] * r[6 + j]));
    return [...r, ...t];
  },
};

const Rot = {
  /* Row-vector rotation about one axis, angle in radians. */
  axis(k, a) {
    const c = Math.cos(a), s = Math.sin(a);
    if (k === 0) return [1, 0, 0, 0, c, s, 0, -s, c];
    if (k === 1) return [c, 0, -s, 0, 1, 0, s, 0, c];
    return [c, s, 0, -s, c, 0, 0, 0, 1];
  },
  mul(a, b) {
    const o = new Array(9);
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) o[i * 3 + j] = a[i * 3] * b[j] + a[i * 3 + 1] * b[3 + j] + a[i * 3 + 2] * b[6 + j];
    return o;
  },
  /* Euler degrees [x, y, z] applied in X, Y, Z order. */
  fromEuler(e) {
    const d = Math.PI / 180;
    return Rot.mul(Rot.mul(Rot.axis(0, e[0] * d), Rot.axis(1, e[1] * d)), Rot.axis(2, e[2] * d));
  },
  toEuler(m) {
    const d = 180 / Math.PI;
    const sy = Math.max(-1, Math.min(1, -m[2]));
    const y = Math.asin(sy);
    let x, z;
    if (Math.abs(sy) < 0.9999) {
      x = Math.atan2(m[5], m[8]);
      z = Math.atan2(m[1], m[0]);
    } else {
      x = Math.atan2(-m[7], m[4]);
      z = 0;
    }
    return [x * d, y * d, z * d];
  },
  /* Rotation by angle about a unit axis (row-vector form). */
  aroundAxis(n, a) {
    const c = Math.cos(a), s = Math.sin(a), t = 1 - c, [x, y, z] = n;
    return [t * x * x + c, t * x * y + s * z, t * x * z - s * y, t * x * y - s * z, t * y * y + c, t * y * z + s * x, t * x * z + s * y, t * y * z - s * x, t * z * z + c];
  },
  orthonormalize(m) {
    const n = v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l); };
    const r0 = n(m.slice(0, 3));
    let r1 = m.slice(3, 6);
    const d = r0[0] * r1[0] + r0[1] * r1[1] + r0[2] * r1[2];
    r1 = n(r1.map((v, i) => v - d * r0[i]));
    const r2 = [r0[1] * r1[2] - r0[2] * r1[1], r0[2] * r1[0] - r0[0] * r1[2], r0[0] * r1[1] - r0[1] * r1[0]];
    return [...r0, ...r1, ...r2];
  },
  slerp(a, b, t) {
    return Rot.orthonormalize(a.map((v, i) => v + (b[i] - v) * t));
  },
};

/* A model instance: skeleton + skinned meshes, posed per frame from a decoded NSBCA animation. */
class NitroModel {
  constructor(json) {
    this.json = json;
    this.nodes = json.nodes;
    this.parents = json.parents;
    this.invBind = json.invBind;
    this.anim = null;
    this.frame = 0;
    this.placement = M43.identity();
    this.visible = true;
    this.overrides = null;
    this.version = 1;
    this.world = this.computeWorld(0);
  }

  localTRS(i, frame) {
    const node = this.nodes[i];
    const joint = this.anim?.joints[i];
    let t = node.t, r = node.r, s = node.s;
    if (joint) {
      const fr = Math.max(0, Math.min(this.anim.frames - 1, frame));
      const f0 = Math.floor(fr), f1 = Math.min(this.anim.frames - 1, f0 + 1), u = fr - f0;
      const lerp = (a, b) => (u ? a.map((v, i) => v + (b[i] - v) * u) : a);
      t = joint.t === "base" ? node.t : joint.t ? lerp(joint.t[f0], joint.t[f1]) : [0, 0, 0];
      r = joint.r === "base" ? node.r : joint.r ? (u ? Rot.slerp(joint.r[f0], joint.r[f1], u) : joint.r[f0]) : [1, 0, 0, 0, 1, 0, 0, 0, 1];
      s = joint.s === "base" ? node.s : joint.s ? lerp(joint.s[f0], joint.s[f1]) : [1, 1, 1];
    }
    const o = this.overrides?.(i, frame);
    if (o) { t = o.t ?? t; r = o.r ?? r; }
    return { t, r, s };
  }

  computeWorld(frame) {
    const world = [];
    for (let i = 0; i < this.nodes.length; i++) {
      const { t, r, s } = this.localTRS(i, frame);
      const local = M43.fromTRS(t, r, s);
      const p = this.parents[i];
      world[i] = p >= 0 ? M43.mul(local, world[p]) : local;
    }
    return world.map(m => M43.mul(m, this.placement));
  }

  setFrame(frame) {
    this.frame = frame;
    this.version = (this.version || 0) + 1;
    if (this.follow) {
      const { master, map } = this.follow;
      this.world = map.map(k => master.world[k]);
      return;
    }
    this.world = this.computeWorld(frame);
  }

  /* Parts without their own skeleton (the face) ride on the master's joint of the same name, else on its head. */
  attachTo(master) {
    const names = master.nodes.map(n => n.name);
    const head = Math.max(0, names.indexOf("head"));
    const map = this.nodes.map(n => names.indexOf(n.name));
    if (map.every(k => k < 0)) map.fill(head);
    this.follow = { master, map: map.map(k => (k < 0 ? 0 : k)) };
  }

  bindingMatrices() {
    return this.json.bindings.map(b => {
      if (b.node !== undefined) return this.world[b.node];
      const acc = new Array(12).fill(0);
      for (const [node, w] of b.mix) {
        const inv = this.invBind[node];
        const m = inv ? M43.mul(inv, this.world[node]) : this.world[node];
        for (let k = 0; k < 12; k++) acc[k] += m[k] * w;
      }
      return acc;
    });
  }
}

class Scene3D {
  constructor(canvas) {
    this.canvas = canvas;
    const gl = canvas.getContext("webgl", { antialias: true, alpha: false });
    if (!gl) throw new Error("WebGL is not available");
    this.gl = gl;
    this.entities = new Map();
    this.objects = [];
    this.textures = new Map();
    this.camera = { mode: "orbit", yaw: 0.6, pitch: 0.35, distance: 90, target: [0, 15, 0], eye: null, fov: 30 };
    this.showJoints = false;
    this.selectedJoint = null;
    this.program = this.makeProgram();
    this.lineProgram = this.makeLineProgram();
    this.grid = this.makeGrid(400, 20);
    this.bindControls();
    this.frameRequested = false;
  }

  /* ---------- public API ---------- */

  static async loadModel(path, textures = []) {
    const q = `/api/nitro/model?path=${encodeURIComponent(path)}&tex=${encodeURIComponent(textures.join(","))}`;
    const res = await fetch(q);
    const json = await res.json();
    if (!res.ok) throw new Error((json.errors || ["model failed"]).join("\n"));
    return json;
  }

  static async loadMotion(path) {
    const res = await fetch(`/api/nitro/motion?path=${encodeURIComponent(path)}`);
    const json = await res.json();
    if (!res.ok) throw new Error((json.errors || ["motion failed"]).join("\n"));
    return json;
  }

  /* Adds a group of models that share one skeleton (a player's body, hair, face and shoes). */
  async addEntity(id, parts, textures = []) {
    const models = [];
    for (const path of parts) models.push(new NitroModel(await Scene3D.loadModel(path, textures)));
    for (const m of models.slice(1)) m.attachTo(models[0]);
    const entity = { id, models, anim: null, frame: 0, placement: M43.identity(), visible: true };
    this.entities.set(id, entity);
    for (const m of models) for (const mat of m.json.materials) if (mat.texture) this.texture(mat.texture);
    this.requestDraw();
    return entity;
  }

  async addPlayer(id, unitNo, kit = null) {
    const wear = kit ? `&wear=${kit.wearNo}&wearType=${kit.wearType}` : "";
    const res = await fetch(`/api/nitro/player?unit=${unitNo}${wear}`);
    const info = await res.json();
    if (!res.ok) throw new Error((info.errors || ["player failed"]).join("\n"));
    const entity = await this.addEntity(id, info.parts.map(p => p.path), info.kit ? [info.kit] : []);
    entity.player = info;
    return entity;
  }

  /* An effect pac: model, joint motion and material/texture animations (see /api/nitro/effect). */
  async addEffect(id, pacPath) {
    const res = await fetch(`/api/nitro/effect?pac=${encodeURIComponent(pacPath)}`);
    const info = await res.json();
    if (!res.ok) throw new Error((info.errors || ["effect failed"]).join("\n"));
    const entity = await this.addEntity(id, [info.model]);
    entity.matAnim = info;
    if (info.motion) this.setMotion(id, (await Scene3D.loadMotion(info.motion)).anims[0]);
    return entity;
  }

  remove(id) {
    this.entities.delete(id);
    this.requestDraw();
  }

  setMotion(id, anim) {
    const e = this.entities.get(id);
    if (!e) return;
    e.anim = anim;
    e.models[0].anim = anim;
    this.setEntityFrame(id, e.frame);
  }

  setEntityFrame(id, frame) {
    const e = this.entities.get(id);
    if (!e) return;
    e.frame = frame;
    for (const m of e.models) { m.placement = e.placement; m.setFrame(frame); }
    this.requestDraw();
  }

  setFrame(frame) {
    for (const id of this.entities.keys()) this.setEntityFrame(id, frame);
  }

  /* Game camera: eye and look-at positions in world units; null returns to the orbit camera. */
  setGameCamera(eye, target, roll = 0) {
    if (!eye) { this.camera.mode = "orbit"; this.requestDraw(); return; }
    Object.assign(this.camera, { mode: "game", eye, gameTarget: target, roll });
    this.requestDraw();
  }

  /* Effect hook: obj.draw(scene, viewProjection) is called every frame after the models. */
  addObject(obj) { this.objects.push(obj); this.requestDraw(); }
  removeObject(obj) { this.objects = this.objects.filter(o => o !== obj); this.requestDraw(); }

  /* Points the orbit camera at an entity's joints over its whole animation. */
  frameEntity(id) {
    const e = this.entities.get(id);
    const m = e?.models[0];
    if (!m) return;
    const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
    const frames = e.anim ? e.anim.frames : 1;
    for (let f = 0; f < frames; f += Math.max(1, Math.floor(frames / 12))) {
      for (const w of m.computeWorld(f)) for (let k = 0; k < 3; k++) { lo[k] = Math.min(lo[k], w[9 + k]); hi[k] = Math.max(hi[k], w[9 + k]); }
    }
    const size = Math.max(20, Math.hypot(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]));
    Object.assign(this.camera, { mode: "orbit", target: lo.map((v, k) => (v + hi[k]) / 2), distance: size * 1.6 });
    this.requestDraw();
  }

  jointWorld(id, joint) {
    const e = this.entities.get(id);
    return e?.models[0]?.world[joint];
  }

  requestDraw() {
    if (this.frameRequested) return;
    this.frameRequested = true;
    requestAnimationFrame(() => { this.frameRequested = false; this.draw(); });
  }

  /* ---------- GL setup ---------- */

  compile(vs, fs) {
    const gl = this.gl;
    const sh = (type, src) => {
      const s = gl.createShader(type);
      gl.shaderSource(s, src);
      gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
      return s;
    };
    const p = gl.createProgram();
    gl.attachShader(p, sh(gl.VERTEX_SHADER, vs));
    gl.attachShader(p, sh(gl.FRAGMENT_SHADER, fs));
    gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
    const loc = {};
    for (const n of ["pos", "uv", "color", "normal"]) loc[n] = gl.getAttribLocation(p, n);
    for (const n of ["viewProj", "tex", "useTex", "alpha", "light", "uvScaleRot", "uvTrans", "tint", "shade"]) loc[n] = gl.getUniformLocation(p, n);
    return { p, loc };
  }

  makeProgram() {
    return this.compile(
      `attribute vec3 pos; attribute vec2 uv; attribute vec3 color; attribute vec3 normal;
       uniform mat4 viewProj; uniform vec3 light; uniform vec4 uvScaleRot; uniform vec2 uvTrans;
       varying vec2 vUv; varying vec3 vColor; varying float vShade;
       void main() { gl_Position = viewProj * vec4(pos, 1.0); vColor = color;
         vec2 s = uv * uvScaleRot.xy;
         vUv = vec2(s.x * uvScaleRot.w - s.y * uvScaleRot.z, s.x * uvScaleRot.z + s.y * uvScaleRot.w) - uvTrans;
         vShade = 0.65 + 0.35 * max(dot(normalize(normal), light), 0.0); }`,
      `precision mediump float; varying vec2 vUv; varying vec3 vColor; varying float vShade;
       uniform sampler2D tex; uniform bool useTex; uniform float alpha; uniform vec3 tint; uniform float shade;
       void main() { vec4 c = useTex ? texture2D(tex, vUv) : vec4(1.0); float a = c.a * alpha; if (a < 0.02) discard;
         gl_FragColor = vec4(c.rgb * vColor * tint * mix(1.0, vShade, shade), a); }`);
  }

  makeLineProgram() {
    const prog = this.compile(
      `attribute vec3 pos; attribute vec3 color; uniform mat4 viewProj; varying vec3 vColor;
       void main() { gl_Position = viewProj * vec4(pos, 1.0); vColor = color; gl_PointSize = 7.0; }`,
      `precision mediump float; varying vec3 vColor; void main() { gl_FragColor = vec4(vColor, 1.0); }`);
    return prog;
  }

  /* Short segments: lines that cross behind the camera are dropped by some GL clippers. */
  makeGrid(size, step) {
    const pos = [], col = [];
    for (let i = -size; i <= size; i += step) {
      const c = i === 0 ? [0.5, 0.75, 0.5] : [0.22, 0.36, 0.25];
      for (let k = -size; k < size; k += step) {
        pos.push(i, 0, k, i, 0, k + step, k, 0, i, k + step, 0, i);
        col.push(...c, ...c, ...c, ...c);
      }
    }
    return { pos: new Float32Array(pos), col: new Float32Array(col) };
  }

  texture(t) {
    const key = `${t.path}|${t.name}|${t.palette}`;
    if (this.textures.has(key)) return this.textures.get(key);
    const gl = this.gl;
    const entry = { tex: gl.createTexture(), ready: false };
    this.textures.set(key, entry);
    const img = new Image();
    img.onload = () => {
      gl.bindTexture(gl.TEXTURE_2D, entry.tex);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST);
      entry.ready = true;
      this.requestDraw();
    };
    img.src = `/api/nitro/texture?path=${encodeURIComponent(t.path)}&name=${encodeURIComponent(t.name)}&pal=${encodeURIComponent(t.palette || "")}`;
    return entry;
  }

  /* ---------- camera ---------- */

  cameraEyeTarget() {
    const c = this.camera;
    if (c.mode === "game") return [c.eye, c.gameTarget];
    const eye = [
      c.target[0] + c.distance * Math.cos(c.pitch) * Math.sin(c.yaw),
      c.target[1] + c.distance * Math.sin(c.pitch),
      c.target[2] + c.distance * Math.cos(c.pitch) * Math.cos(c.yaw),
    ];
    return [eye, c.target];
  }

  viewProjection() {
    const [eye, target] = this.cameraEyeTarget();
    const sub = (a, b) => a.map((v, i) => v - b[i]);
    const norm = v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l); };
    const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
    const f = norm(sub(target, eye));
    let up = [0, 1, 0];
    if (this.camera.mode === "game" && this.camera.roll) {
      const r = this.camera.roll;
      const side0 = norm(cross(f, up));
      const up0 = cross(side0, f);
      up = up0.map((v, i) => v * Math.cos(r) + side0[i] * Math.sin(r));
    }
    const s = norm(cross(f, up));
    const u = cross(s, f);
    const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
    const view = [s[0], u[0], -f[0], 0, s[1], u[1], -f[1], 0, s[2], u[2], -f[2], 0, -dot(s, eye), -dot(u, eye), dot(f, eye), 1];
    const aspect = this.canvas.width / this.canvas.height;
    const fy = 1 / Math.tan((this.camera.fov * Math.PI) / 360);
    const near = 1, far = 4000;
    const proj = [fy / aspect, 0, 0, 0, 0, fy, 0, 0, 0, 0, (far + near) / (near - far), -1, 0, 0, (2 * far * near) / (near - far), 0];
    const out = new Float32Array(16);
    for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) {
      let v = 0;
      for (let k = 0; k < 4; k++) v += proj[k * 4 + r] * view[c * 4 + k];
      out[c * 4 + r] = v;
    }
    this.lastViewProj = out;
    this.lastEye = eye;
    return out;
  }

  project(p) {
    const m = this.lastViewProj || this.viewProjection();
    const x = m[0] * p[0] + m[4] * p[1] + m[8] * p[2] + m[12];
    const y = m[1] * p[0] + m[5] * p[1] + m[9] * p[2] + m[13];
    const w = m[3] * p[0] + m[7] * p[1] + m[11] * p[2] + m[15];
    if (w <= 0) return null;
    return [(x / w * 0.5 + 0.5) * this.canvas.clientWidth, (0.5 - y / w * 0.5) * this.canvas.clientHeight];
  }

  bindControls() {
    const c = this.canvas;
    let drag = null;
    c.addEventListener("contextmenu", e => e.preventDefault());
    c.addEventListener("mousedown", e => {
      drag = { x: e.clientX, y: e.clientY, button: e.button, shift: e.shiftKey, moved: false };
    });
    window.addEventListener("mouseup", e => {
      if (drag && !drag.moved && drag.button === 0 && this.onPick) {
        const rect = c.getBoundingClientRect();
        this.onPick(e.clientX - rect.left, e.clientY - rect.top);
      }
      if (drag?.moved && drag.shift && this.onPoseDragEnd) this.onPoseDragEnd();
      drag = null;
    });
    window.addEventListener("mousemove", e => {
      if (!drag) return;
      const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
      if (Math.abs(dx) + Math.abs(dy) > 2) drag.moved = true;
      drag.x = e.clientX; drag.y = e.clientY;
      if (drag.shift && this.onPoseDrag) { this.onPoseDrag(dx, dy); return; }
      if (this.camera.mode !== "orbit") return;
      if (drag.button === 2 || e.altKey) {
        const k = this.camera.distance / 400;
        const yaw = this.camera.yaw;
        this.camera.target[0] -= (Math.cos(yaw) * dx) * k;
        this.camera.target[2] -= (-Math.sin(yaw) * dx) * k;
        this.camera.target[1] += dy * k;
      } else {
        this.camera.yaw -= dx * 0.01;
        this.camera.pitch = Math.max(-1.5, Math.min(1.5, this.camera.pitch + dy * 0.01));
      }
      this.requestDraw();
    });
    c.addEventListener("wheel", e => {
      if (this.camera.mode !== "orbit") return;
      e.preventDefault();
      this.camera.distance = Math.max(5, Math.min(2000, this.camera.distance * Math.exp(e.deltaY * 0.001)));
      this.requestDraw();
    }, { passive: false });
  }

  /* Camera-space axes, for turning a screen drag into a world rotation. */
  screenAxes() {
    const [eye, target] = this.cameraEyeTarget();
    const norm = v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l); };
    const fwd = norm(target.map((v, i) => v - eye[i]));
    const right = norm([-fwd[2], 0, fwd[0]]);
    const up = [right[1] * fwd[2] - right[2] * fwd[1], right[2] * fwd[0] - right[0] * fwd[2], right[0] * fwd[1] - right[1] * fwd[0]];
    return { right, up, fwd };
  }

  /* ---------- drawing ---------- */

  draw() {
    const gl = this.gl, c = this.canvas;
    const w = c.clientWidth, h = c.clientHeight;
    if (c.width !== w * devicePixelRatio || c.height !== h * devicePixelRatio) {
      c.width = w * devicePixelRatio;
      c.height = h * devicePixelRatio;
    }
    gl.viewport(0, 0, c.width, c.height);
    gl.clearColor(0.11, 0.12, 0.14, 1);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.enable(gl.DEPTH_TEST);
    const vp = this.viewProjection();
    if (this.showGrid !== false) this.drawLines(this.grid.pos, this.grid.col, gl.LINES, vp);
    for (const translucent of [false, true])
      for (const e of this.entities.values()) if (e.visible && !e.screen) for (const m of e.models) if (m.visible) this.drawModel(m, vp, translucent, e);
    const screen = [...this.entities.values()].filter(e => e.visible && e.screen);
    if (screen.length) {
      gl.clear(gl.DEPTH_BUFFER_BIT);
      const ortho = new Float32Array([1 / 128, 0, 0, 0, 0, 1 / 96, 0, 0, 0, 0, -1 / 4000, 0, -1, 1, 0, 1]);
      for (const translucent of [false, true]) for (const e of screen) for (const m of e.models) this.drawModel(m, ortho, translucent, e);
    }
    if (this.showJoints) this.drawSkeletons(vp);
    for (const o of this.objects) o.draw?.(this, vp);
  }

  drawLines(pos, col, mode, vp, depth = true) {
    const gl = this.gl, { p, loc } = this.lineProgram;
    gl.useProgram(p);
    gl.uniformMatrix4fv(loc.viewProj, false, vp);
    if (!depth) gl.disable(gl.DEPTH_TEST);
    const bind = (attr, data, size) => {
      const b = gl.createBuffer();
      gl.bindBuffer(gl.ARRAY_BUFFER, b);
      gl.bufferData(gl.ARRAY_BUFFER, data, gl.STREAM_DRAW);
      gl.enableVertexAttribArray(attr);
      gl.vertexAttribPointer(attr, size, gl.FLOAT, false, 0, 0);
      return b;
    };
    const b1 = bind(loc.pos, pos, 3), b2 = bind(loc.color, col, 3);
    gl.drawArrays(mode, 0, pos.length / 3);
    gl.disableVertexAttribArray(loc.color);
    gl.deleteBuffer(b1); gl.deleteBuffer(b2);
    if (!depth) gl.enable(gl.DEPTH_TEST);
  }

  /* Skins the model's vertices on the CPU when its pose changed since the last upload. */
  uploadSkin(model) {
    const gl = this.gl;
    if (!model.buffers) model.buffers = model.json.meshes.map(mesh => {
      const b = { pos: gl.createBuffer(), nrm: gl.createBuffer(), uv: gl.createBuffer(), col: gl.createBuffer() };
      gl.bindBuffer(gl.ARRAY_BUFFER, b.uv);
      gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(mesh.uvs), gl.STATIC_DRAW);
      gl.bindBuffer(gl.ARRAY_BUFFER, b.col);
      gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(mesh.colors), gl.STATIC_DRAW);
      return b;
    });
    if (model.uploaded === model.version) return;
    model.uploaded = model.version;
    const mats = model.bindingMatrices();
    model.json.meshes.forEach((mesh, k) => {
      const n = mesh.bind.length;
      const pos = new Float32Array(n * 3), nrm = new Float32Array(n * 3);
      for (let v = 0; v < n; v++) {
        const m = mats[mesh.bind[v]];
        const px = mesh.positions[v * 3], py = mesh.positions[v * 3 + 1], pz = mesh.positions[v * 3 + 2];
        const nx = mesh.normals[v * 3], ny = mesh.normals[v * 3 + 1], nz = mesh.normals[v * 3 + 2];
        for (let j = 0; j < 3; j++) {
          pos[v * 3 + j] = px * m[j] + py * m[3 + j] + pz * m[6 + j] + m[9 + j];
          nrm[v * 3 + j] = nx * m[j] + ny * m[3 + j] + nz * m[6 + j];
        }
      }
      gl.bindBuffer(gl.ARRAY_BUFFER, model.buffers[k].pos);
      gl.bufferData(gl.ARRAY_BUFFER, pos, gl.DYNAMIC_DRAW);
      gl.bindBuffer(gl.ARRAY_BUFFER, model.buffers[k].nrm);
      gl.bufferData(gl.ARRAY_BUFFER, nrm, gl.DYNAMIC_DRAW);
    });
  }

  /* Alpha, tint, texture SRT and texture of a material at the entity's frame, from its material animations. */
  materialState(model, mat, entity) {
    const ma = entity?.matAnim;
    const at = (track, frames) => track[Math.max(0, Math.min(frames - 1, Math.floor(entity.frame)))];
    let alpha = ((mat.polyAttr >> 16) & 31) / 31 || 1, tint = [1, 1, 1], srt = null, texture = mat.texture;
    const color = ma?.material?.materials[mat.name];
    if (color) {
      alpha = at(color.alpha, ma.material.frames);
      const d = at(color.diffuse, ma.material.frames), e = at(color.emission, ma.material.frames);
      tint = d.map((v, i) => Math.min(1, v + e[i]));
    }
    const s = ma?.srt?.materials[mat.name];
    if (s) srt = at(s, ma.srt.frames);
    const p = ma?.pattern?.materials[mat.name];
    if (p && mat.texture) {
      const [name, palette] = at(p, ma.pattern.frames);
      texture = { ...mat.texture, name, palette: palette || mat.texture.palette };
    }
    const translucent = alpha < 0.999 || (texture && (texture.format === 1 || texture.format === 6));
    return { alpha, tint, srt, texture, translucent, lit: !color };
  }

  drawModel(model, vp, translucent, entity) {
    const gl = this.gl, { p, loc } = this.program;
    this.uploadSkin(model);
    gl.useProgram(p);
    gl.uniformMatrix4fv(loc.viewProj, false, vp);
    gl.uniform3f(loc.light, 0.3, 0.8, 0.5);
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    model.json.meshes.forEach((mesh, k) => {
      const n = mesh.bind.length;
      const mat = model.json.materials[mesh.material];
      if (!n || !mat) return;
      const state = this.materialState(model, mat, entity);
      if (state.translucent !== translucent || state.alpha <= 0) return;
      const buf = model.buffers[k];
      for (const [attr, b, size] of [[loc.pos, buf.pos, 3], [loc.normal, buf.nrm, 3], [loc.uv, buf.uv, 2], [loc.color, buf.col, 3]]) {
        gl.bindBuffer(gl.ARRAY_BUFFER, b);
        gl.enableVertexAttribArray(attr);
        gl.vertexAttribPointer(attr, size, gl.FLOAT, false, 0, 0);
      }
      const tex = state.texture ? this.texture(state.texture) : null;
      gl.uniform1i(loc.useTex, tex && tex.ready ? 1 : 0);
      if (tex && tex.ready) {
        gl.activeTexture(gl.TEXTURE0);
        gl.bindTexture(gl.TEXTURE_2D, tex.tex);
        const tp = mat.texParam;
        const wrap = (repeat, flip) => (repeat ? (flip ? gl.MIRRORED_REPEAT : gl.REPEAT) : gl.CLAMP_TO_EDGE);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, wrap(tp & (1 << 16), tp & (1 << 18)));
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, wrap(tp & (1 << 17), tp & (1 << 19)));
        gl.uniform1i(loc.tex, 0);
      }
      const [ss, st, sin, cos, ts, tt] = state.srt || [1, 1, 0, 1, 0, 0];
      gl.uniform4f(loc.uvScaleRot, ss, st, sin, cos);
      gl.uniform2f(loc.uvTrans, ts, tt);
      gl.uniform1f(loc.alpha, state.alpha);
      gl.uniform3f(loc.tint, ...state.tint);
      gl.uniform1f(loc.shade, state.lit ? 1 : 0);
      const back = mat.polyAttr & 0x40, front = mat.polyAttr & 0x80;
      if (back && front) gl.disable(gl.CULL_FACE);
      else { gl.enable(gl.CULL_FACE); gl.cullFace(front ? gl.FRONT : gl.BACK); gl.frontFace(gl.CW); }
      gl.depthMask(!translucent);
      gl.drawArrays(gl.TRIANGLES, 0, n);
      for (const attr of [loc.normal, loc.uv, loc.color]) gl.disableVertexAttribArray(attr);
    });
    gl.depthMask(true);
    gl.disable(gl.BLEND);
    gl.disable(gl.CULL_FACE);
  }

  drawSkeletons(vp) {
    const pos = [], col = [], pts = [], pcol = [];
    for (const e of this.entities.values()) {
      const m = e.models[0];
      if (!e.visible || !m) continue;
      m.world.forEach((w, i) => {
        const sel = this.selectedJoint && this.selectedJoint.entity === e.id && this.selectedJoint.joint === i;
        const c = sel ? [1, 0.85, 0.2] : [0.95, 0.4, 0.4];
        pts.push(w[9], w[10], w[11]); pcol.push(...c);
        const p = m.parents[i];
        if (p >= 0) { const q = m.world[p]; pos.push(q[9], q[10], q[11], w[9], w[10], w[11]); col.push(0.9, 0.9, 0.9, 0.9, 0.9, 0.9); }
      });
    }
    if (pos.length) this.drawLines(new Float32Array(pos), new Float32Array(col), this.gl.LINES, vp, false);
    if (pts.length) this.drawLines(new Float32Array(pts), new Float32Array(pcol), this.gl.POINTS, vp, false);
  }

  /* Nearest joint to a canvas point, within 10 px. */
  pickJoint(x, y) {
    let best = null, bestD = 10;
    for (const e of this.entities.values()) {
      const m = e.models[0];
      if (!e.visible || !m) continue;
      m.world.forEach((w, i) => {
        const p = this.project([w[9], w[10], w[11]]);
        if (!p) return;
        const d = Math.hypot(p[0] - x, p[1] - y);
        if (d < bestD) { bestD = d; best = { entity: e.id, joint: i }; }
      });
    }
    return best;
  }
}

window.Scene3D = Scene3D;
window.M43 = M43;
window.Rot = Rot;
window.NitroModel = NitroModel;
