"""Authoring new animation data from keyframes: NSBCA joint animations and CTB clip tables."""

import math

import ctb

from . import motion, nsbca

FX = 4096


def smooth(u):
    return u * u * (3 - 2 * u)


def track(keys, frames, ease=smooth):
    """Per-frame values from [(frame, value)] keys (value: number or list), eased between keys and held outside."""
    keys = sorted(keys, key=lambda k: k[0])
    out = []
    for f in range(frames):
        if f <= keys[0][0]:
            v = keys[0][1]
        elif f >= keys[-1][0]:
            v = keys[-1][1]
        else:
            i = max(i for i, k in enumerate(keys) if k[0] <= f)
            (f0, a), (f1, b) = keys[i], keys[i + 1]
            u = ease((f - f0) / (f1 - f0))
            v = [x + (y - x) * u for x, y in zip(a, b)] if isinstance(a, list) else a + (b - a) * u
        out.append(list(v) if isinstance(v, list) else v)
    return out


def axis(k, deg):
    """Row-vector rotation about one axis (the viewer's Rot.axis)."""
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    if k == 0:
        return [1, 0, 0, 0, c, s, 0, -s, c]
    if k == 1:
        return [c, 0, -s, 0, 1, 0, s, 0, c]
    return [c, s, 0, -s, c, 0, 0, 0, 1]


def mul3(a, b):
    return [sum(a[i * 3 + k] * b[k * 3 + j] for k in range(3)) for i in range(3) for j in range(3)]


def euler(e):
    """Euler degrees [x, y, z] applied in X, Y, Z order (the viewer's Rot.fromEuler)."""
    return mul3(mul3(axis(0, e[0]), axis(1, e[1])), axis(2, e[2]))


def rot_track(keys, frames, ease=smooth):
    return [euler(e) for e in track(keys, frames, ease)]


def scale_channel(values, frames):
    pairs = [[round(v * FX), min(0x7FFFFFFF, round(FX * FX / v)) if round(v * FX) else 0] for v in values]
    if all(p == pairs[0] for p in pairs):
        return {"const": pairs[0]}
    return {"step": 1, "lastInterp": frames - 1, "values": pairs, "fx16": False}


def build_nsbca(name: str, frames: int, joints) -> bytes:
    """joints: one dict per model node with t/r as per-frame lists, "base" (bind pose) or None (identity),
    and optional s as per-frame [sx, sy, sz] (scale 0 hides the joint's meshes)."""
    nodes = []
    for index, joint in enumerate(joints):
        scale = joint.get("s")
        node = {"tag": (index << 24) | (0 if scale else nsbca.IDENTITY_S)}
        if scale:
            node["s"] = [scale_channel([s[k] for s in scale], frames) for k in range(3)]
            for k, bit in enumerate(nsbca.CONST_S):
                if "const" in node["s"][k]:
                    node["tag"] |= bit
        encoded = motion.encode_joint(dict(node, _frames=frames), {"t": joint.get("t"), "r": joint.get("r")}, frames)
        if not scale:
            encoded["tag"] = (encoded["tag"] & ~nsbca.IDENTITY) | nsbca.IDENTITY_S
            encoded.pop("s", None)
        nodes.append(encoded)
    return nsbca.build({"version": 1, "anims": [{"name": name, "frames": frames, "flags": 1, "nodes": nodes}]})


def build_ctb(clips, se_group="SE_GROUP_ID") -> bytes:
    """clips: [(name, start frame, end frame, speed)]; the same record layout as the game's clip tables."""
    records = [{"num": 0, "id": 1000, "wait": 0, "args": [len(clips)]}]
    for i, (name, start, end, speed) in enumerate(clips):
        records.append({"num": i + 1, "id": 1001, "wait": 0, "args": [name, round(start * FX), round(end * FX), round(speed * FX)]})
    records.append({"num": len(clips) + 1, "id": 1002, "wait": 0, "args": []})
    doc = {"version": 196609, "pad": [0, 0], "records": records,
           "orphanStrings": [{"num": len(clips) + 2, "slot": 0, "text": se_group, "tail": None, "afterLast": True}]}
    data = ctb.serialize(ctb.from_json(doc))
    ctb.parse(data)
    return data
