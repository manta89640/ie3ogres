"""NSBCA joint animation as per-frame poses, and re-encoding of edited joints."""

import math

from . import nsbca
from .nsbmd import FX, pivot_matrix

KEEP_TAG_BITS = ~(
    nsbca.IDENTITY | nsbca.IDENTITY_T | nsbca.BASE_T | sum(nsbca.CONST_T) | nsbca.IDENTITY_R | nsbca.BASE_R | nsbca.CONST_R
)


def sign_extend(value, bits):
    value &= (1 << bits) - 1
    return value - (1 << bits) if value & (1 << (bits - 1)) else value


def rotation_matrix(raw):
    """Row-major 3x3 matrix of a 3-value (pivot) or 5-value (packed rows) rotation."""
    if len(raw) == 3:
        info, a, b = raw
        return pivot_matrix(info << 4, a, b)
    row0 = [sign_extend(v, 16) / 8 / FX for v in raw[:3]]
    m10, m11 = (sign_extend(v, 16) / 8 / FX for v in raw[3:5])
    low = 0
    for v in raw:
        low = (low << 3) | (v & 7)
    m12 = sign_extend(low | (low & 1) << 15, 16) / 32768.0
    row1 = [m10, m11, m12]
    row2 = cross(row0, row1)
    return row0 + row1 + row2


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def encode_rotation(m):
    """Inverse of rotation_matrix: a pivot form when the matrix has one, else the packed 5-value form."""
    q = [round(v * FX) for v in m]
    for pivot in range(9):
        row, col = divmod(pivot, 3)
        if abs(abs(q[pivot]) - 4096) > 0:
            continue
        others = [q[r * 3 + col] for r in range(3) if r != row] + [q[row * 3 + c] for c in range(3) if c != col]
        if any(others):
            continue
        rows = [r for r in range(3) if r != row]
        cols = [c for c in range(3) if c != col]
        a, b = q[rows[0] * 3 + cols[0]], q[rows[0] * 3 + cols[1]]
        c, d = q[rows[1] * 3 + cols[0]], q[rows[1] * 3 + cols[1]]
        if abs(c) != abs(b) or abs(d) != abs(a):
            continue
        info = pivot | (0x10 if q[pivot] < 0 else 0)
        if b and c == -b:
            info |= 0x20
        if a and d == -a:
            info |= 0x40
        if b == 0 and c != 0 or a == 0 and d != 0:
            continue
        raw = [info, a, b]
        if rotation_matrix(raw) == [v / FX for v in q]:
            return raw
    fine = max(-32768, min(32767, round(m[5] * 32768)))
    fine &= 0xFFFF
    fine = (fine & ~1) | (fine >> 15)
    low = fine & 0x7FFF
    raw = []
    for i, value in enumerate(m[:5]):
        coarse = max(-4096, min(4095, round(value * FX)))
        raw.append(((coarse << 3) & 0xFFF8) | ((low >> (3 * (4 - i))) & 7))
    return raw


def sample_index(frame, step, last_interp):
    if frame <= last_interp:
        return frame // step, frame % step / step
    return last_interp // step + (frame - last_interp), 0.0


def sample_track(values, frames, step, last_interp, lerp):
    out = []
    for frame in range(frames):
        index, t = sample_index(frame, step, last_interp)
        a = values[min(index, len(values) - 1)]
        if t and index + 1 < len(values):
            out.append(lerp(a, values[index + 1], t))
        else:
            out.append(a)
    return out


def lerp(a, b, t):
    if isinstance(a, list):
        return [x + (y - x) * t for x, y in zip(a, b)]
    return a + (b - a) * t


def orthonormalize(m):
    r0 = normalize(m[0:3])
    r1 = m[3:6]
    d = sum(x * y for x, y in zip(r0, r1))
    r1 = normalize([y - d * x for x, y in zip(r0, r1)])
    return r0 + r1 + cross(r0, r1)


def normalize(v):
    n = math.sqrt(sum(x * x for x in v)) or 1.0
    return [x / n for x in v]


def decode_anim(anim):
    """Per-joint {t, r, s}: per-frame lists, or 'base' (bind pose) / None (identity) for whole components."""
    frames = anim["frames"]
    joints = []
    for node in anim["nodes"]:
        tag = node["tag"]
        joint = {"tag": tag}
        if tag & nsbca.IDENTITY:
            joint.update(t=None, r=None, s=None)
            joints.append(joint)
            continue
        if tag & nsbca.IDENTITY_T:
            joint["t"] = None
        elif tag & nsbca.BASE_T:
            joint["t"] = "base"
        else:
            axes = []
            for chan in node["t"]:
                if "const" in chan:
                    axes.append([chan["const"] / FX] * frames)
                else:
                    axes.append(sample_track([v / FX for v in chan["values"]], frames, chan["step"], chan["lastInterp"], lerp))
            joint["t"] = [list(v) for v in zip(*axes)]
        if tag & nsbca.IDENTITY_R:
            joint["r"] = None
        elif tag & nsbca.BASE_R:
            joint["r"] = "base"
        elif "const" in node["r"]:
            joint["r"] = [rotation_matrix(node["r"]["const"])] * frames
        else:
            chan = node["r"]
            mats = [rotation_matrix(v) for v in chan["values"]]
            joint["r"] = [orthonormalize(m) for m in sample_track(mats, frames, chan["step"], chan["lastInterp"], lerp)]
        if tag & nsbca.IDENTITY_S:
            joint["s"] = None
        elif tag & nsbca.BASE_S:
            joint["s"] = "base"
        else:
            axes = []
            for chan in node["s"]:
                if "const" in chan:
                    axes.append([chan["const"][0] / FX] * frames)
                else:
                    axes.append(sample_track([v[0] / FX for v in chan["values"]], frames, chan["step"], chan["lastInterp"], lerp))
            joint["s"] = [list(v) for v in zip(*axes)]
        joints.append(joint)
    return {"name": anim["name"], "frames": frames, "joints": joints}


def decode(data: bytes):
    doc = nsbca.parse(data)
    return {"anims": [decode_anim(a) for a in doc["anims"]]}


def full_track(values, fx16=False):
    return {"step": 1, "lastInterp": len(values) - 1, "values": values, "fx16": fx16}


def encode_joint(node, joint, frames):
    """Rewrites a node's translation and rotation tracks from per-frame values; scale is resampled as-is."""
    tag = node["tag"] & KEEP_TAG_BITS
    out = {}
    t, r = joint.get("t"), joint.get("r")
    if t is None:
        tag |= nsbca.IDENTITY_T
    elif t == "base":
        tag |= nsbca.BASE_T
    else:
        out["t"] = []
        for axis, bit in enumerate(nsbca.CONST_T):
            values = [round(p[axis] * FX) for p in t]
            if len(set(values)) == 1:
                tag |= bit
                out["t"].append({"const": values[0]})
            else:
                out["t"].append(full_track(values))
    if r is None:
        tag |= nsbca.IDENTITY_R
    elif r == "base":
        tag |= nsbca.BASE_R
    else:
        raws = [encode_rotation(m) for m in r]
        if all(raw == raws[0] for raw in raws):
            tag |= nsbca.CONST_R
            out["r"] = {"const": raws[0]}
        else:
            out["r"] = {"step": 1, "lastInterp": frames - 1, "values": raws}
    if "s" in node:
        scale = []
        for chan in node["s"]:
            if "const" in chan:
                scale.append(chan)
            else:
                old = node.get("_frames", frames)
                values = sample_track(chan["values"], old, chan["step"], chan["lastInterp"], lambda a, b, k: [round(x + (y - x) * k) for x, y in zip(a, b)])
                values = (values + [values[-1]] * frames)[:frames]
                scale.append({"step": 1, "lastInterp": frames - 1, "values": values, "fx16": chan["fx16"]})
        out["s"] = scale
    if t is None and r is None and "s" not in out and tag & nsbca.IDENTITY_S:
        tag |= nsbca.IDENTITY
    return {"tag": tag, **out}


def fit_length(track, frames):
    if not isinstance(track, list) or not track:
        return track
    return (track + [track[-1]] * frames)[:frames]


def apply_edits(data: bytes, anim_index: int, frames: int, joints: dict) -> bytes:
    """joints maps joint index to {t, r} per-frame values; with a new length every joint is rewritten."""
    doc = nsbca.parse(data)
    anim = doc["anims"][anim_index]
    old_frames = anim["frames"]
    if frames != old_frames:
        decoded = decode_anim(anim)
        for i, joint in enumerate(decoded["joints"]):
            if i in joints:
                continue
            fit = {}
            for key in ("t", "r"):
                fit[key] = fit_length(joint[key], frames)
            joints[i] = fit
    for i, joint in joints.items():
        joint = {k: fit_length(v, frames) for k, v in joint.items()}
        node = dict(anim["nodes"][i], _frames=old_frames)
        anim["nodes"][i] = encode_joint(node, joint, frames)
    anim["frames"] = frames
    return nsbca.build(doc)
