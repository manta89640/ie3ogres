"""Per-frame material colour/alpha (NSBMA), texture SRT (NSBTA) and texture pattern (NSBTP) values."""

from effects import nsbma, nsbta, nsbtp

from .motion import sample_index

FX = 4096.0


def stepped(values, frames, step, last, interpolate=True):
    out = []
    for frame in range(frames):
        index, t = sample_index(frame, step, last)
        index = min(index, len(values) - 1)
        a = values[index]
        if interpolate and t and index + 1 < len(values):
            b = values[index + 1]
            a = [x + (y - x) * t for x, y in zip(a, b)] if isinstance(a, list) else a + (b - a) * t
        out.append(a)
    return out


def rgb555(value):
    return [round((value & 31) / 31, 3), round(((value >> 5) & 31) / 31, 3), round(((value >> 10) & 31) / 31, 3)]


def material_tracks(data: bytes):
    """{material: {alpha: [0..1 per frame], diffuse: [[r, g, b] per frame], emission: [...]}} for the first animation."""
    anim = nsbma.decode(data)["anims"][0]
    frames = anim["frames"]
    out = {}
    for mat in anim["materials"]:
        entry = {}
        for channel in ("alpha", "diffuse", "emission"):
            track = mat[channel]
            if "const" in track:
                values = [track["const"]] * frames
            else:
                info = track["info"]
                values = stepped(track["data"], frames, 1 << (info >> 14), info & 0x1FFF, channel == "alpha")
            if channel == "alpha":
                entry[channel] = [round(v / 31, 3) for v in values]
            else:
                entry[channel] = [rgb555(round(v)) for v in values]
        out[mat["name"]] = entry
    return {"frames": frames, "materials": out}


def srt_tracks(data: bytes):
    """{material: [[scaleS, scaleT, sin, cos, transS, transT] per frame]} for the first animation."""
    anim = nsbta.decode(data)["anims"][0]
    frames = anim["frames"]
    out = {}
    for mat in anim["materials"]:
        channels = []
        for name in ("scaleS", "scaleT", "rotation", "transS", "transT"):
            track = mat[name]
            if "const" in track:
                value = track["const"]
                if name == "rotation":
                    value = [((value & 0xFFFF) ^ 0x8000) - 0x8000, value >> 16]
                values = [value] * frames
            else:
                values = stepped(track["data"], frames, 1 << (track["flags"] >> 6), track["last"])
            channels.append(values)
        out[mat["name"]] = [
            [round(s / FX, 5), round(t / FX, 5), round(r[0] / FX, 5), round(r[1] / FX, 5), round(u / FX, 5), round(v / FX, 5)]
            for s, t, r, u, v in zip(*channels)
        ]
    return {"frames": frames, "materials": out}


def pattern_tracks(data: bytes):
    """{material: [[texture, palette] per frame]}: each key holds until the next one."""
    anim = nsbtp.decode(data)["anims"][0]
    frames = anim["frames"]
    out = {}
    for mat in anim["materials"]:
        keys = sorted(mat["keys"])
        per_frame, k = [], 0
        for frame in range(frames):
            while k + 1 < len(keys) and keys[k + 1][0] <= frame:
                k += 1
            _, tex, pal = keys[k]
            per_frame.append([anim["textures"][tex], anim["palettes"][pal] if pal < len(anim["palettes"]) else None])
        out[mat["name"]] = per_frame
    return {"frames": frames, "materials": out}
