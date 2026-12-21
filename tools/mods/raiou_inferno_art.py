"""Art, procedural meshes, and authentic IE3 SFX bank for らいおうインフェルノ (Raiou Inferno)."""

import math
import struct
import zlib
from pathlib import Path

import hissatsu_kit as kit
import kaen_ippitsu_art as ki_art
import raion_art as r_art
from hissatsu_kit import DATA, add3, clamp01, cross, dot, lerp, lerp3, scale3, sub3, unit
from nitro import effectmodel as em


# ---------------------------------------------------------------- Extra Plasma & Cloud Textures

PAL_PLASMA = [
    (0, 0, 0),
    (255, 55, 16),     # deep scarlet edge
    (255, 128, 24),    # blazing orange
    (255, 215, 72),    # hot gold
    (48, 185, 255),    # electric cyan
    (155, 235, 255),   # bright plasma cyan
    (235, 245, 255),   # white-blue core
    (255, 255, 255),   # pure white flash
]

PAL_CLOUD = [
    (0, 0, 0),
    (170, 200, 230),
    (195, 220, 245),
    (215, 232, 250),
    (230, 242, 255),
    (242, 248, 255),
    (250, 252, 255),
    (255, 255, 255),
]


def _plasma_core_shader(u, v):
    r = math.hypot(u, v)
    if r >= 1.0:
        return 0, 0
    ang = math.atan2(v, u)
    rays = 0.5 + 0.5 * math.cos(ang * 10.0 + r * 4.5)
    sparks = 0.5 + 0.5 * math.sin(ang * 16.0 - r * 7.0)
    core = max(0.0, 1.0 - r * 1.45)
    corona = max(0.0, 1.0 - r) * (0.45 + 0.55 * rays)
    val = clamp01(core * 1.35 + corona * 0.72 + sparks * 0.22 * (1.0 - r))
    alpha = clamp01(val * 1.25)
    if r < 0.28:
        idx = 7
    elif r < 0.48:
        idx = 6 if rays > 0.4 else 5
    elif r < 0.70:
        idx = 4 if sparks > 0.45 else 3
    else:
        idx = 2 if rays > 0.45 else 1
    return idx / 7, alpha


def _cloud_ring_shader(u, v):
    r = math.hypot(u, v)
    if r < 0.34 or r > 1.0:
        return 0, 0
    ang = math.atan2(v, u)
    wisp = 0.65 + 0.35 * math.sin(ang * 7.0) * math.cos(ang * 3.0 + r * 6.0)
    ring = math.sin(clamp01((r - 0.34) / 0.66) * math.pi) ** 1.15
    alpha = 24 / 31 * clamp01(ring * wisp)
    idx = min(7, max(1, round(2 + 5 * ring * wisp)))
    return idx / 7, alpha


def make_extra_textures():
    p_idx, p_alp = r_art.paint((32, 32), _plasma_core_shader, samples=2)
    c_idx, c_alp = r_art.paint((32, 32), _cloud_ring_shader, samples=2)
    return {
        "plasma_core": em.texture("ri_plasma", 32, 32, p_idx, p_alp, PAL_PLASMA),
        "cloud_ring":  em.texture("ri_cloud",  32, 32, c_idx, c_alp, PAL_CLOUD),
    }


def make_vfx_textures():
    """Combined calligraphic fire + electric lightning + plasma textures for unified eff3."""
    ki = ki_art.make_textures()
    el = r_art.build(["elec_bolt_a", "elec_bolt_b", "elec_ring"])
    ex = make_extra_textures()
    return [
        ki["spin_flame"],
        ki["rib_orange"],
        ki["rib_scarlet"],
        ki["ippitsu_stroke"],
        ki["enso_scarlet"],
        ki["impact_rays"],
        ki["ball_halo"], ki["ember"],
        ex["plasma_core"],
        *el,
    ]


# ---------------------------------------------------------------- 3D Geometry Builders

def thick_wave_ribbon(length=100.0, width=10.0, amp_x=6.0, amp_y=5.0, waves=2.0, phase=0.0, segs=12, rgb=(1.0, 1.0, 1.0)):
    """Crossed 3D sinuous calligraphic fire-inkstroke ribbon strictly spanning z in [0..length].
    Keeping cross-section strictly in XY guarantees z NEVER overshoots [0..length] when scaled!"""
    pts = []
    for i in range(segs + 1):
        t = i / segs
        env = math.sin(math.pi * t) ** 0.70
        ang = t * waves * math.tau + phase
        x = amp_x * env * math.sin(ang)
        y = amp_y * env * math.cos(ang * 0.85 + phase * 0.5)
        z = t * length
        pts.append([x, y, z])

    polys = []
    for i in range(segs):
        t0, t1 = i / segs, (i + 1) / segs
        p0, p1 = pts[i], pts[i + 1]
        w0 = width * 0.5 * (0.30 + 0.70 * (t0 ** 0.50)) * (1.0 - 0.18 * max(0.0, t0 - 0.85) / 0.15)
        w1 = width * 0.5 * (0.30 + 0.70 * (t1 ** 0.50)) * (1.0 - 0.18 * max(0.0, t1 - 0.85) / 0.15)
        v0, v1 = 1.0 - t0 * 2.5, 1.0 - t1 * 2.5
        for side_v in ([1.0, 0.0, 0.0], [0.0, 1.0, 0.0]):
            o0, o1 = scale3(side_v, w0), scale3(side_v, w1)
            polys.append([
                (tuple(sub3(p0, o0)), (0.0, v0), rgb),
                (tuple(add3(p0, o0)), (1.0, v0), rgb),
                (tuple(add3(p1, o1)), (1.0, v1), rgb),
                (tuple(sub3(p1, o1)), (0.0, v1), rgb),
            ])
    return polys


def plasma_trail(lane, bolt=False):
    """Fan out towards the tail, keeping the three brush tips together at the ball."""
    rows = []
    count = 16 if bolt else 24
    for i in range(count + 1):
        u = i / count
        tail = 1 - u
        wave = math.sin(math.pi * u)
        phase = u * math.tau * 1.32 + lane * 2.1
        if bolt:
            kink = (1 if i % 2 else -1) * (4 + 5 * abs(math.sin(phase * 3)))
            x = lane * (5 + 24 * wave + tail * 12) + kink * wave
            y = (7 + lane * 8) * math.cos(phase) * wave
            half = 4.8 + 3 * u
        else:
            x = lane * (3 + tail * 20 + 12 * wave) + 6 * math.sin(phase) * wave
            y = 8 * math.cos(phase) * wave
            half = (16 if lane else 21) * (.16 + .84 * min(1, u * 4)) * (1 - .67 * u**7)
            half *= 1 + .09 * math.cos(phase * 3)
        v = i % 2 if bolt else -u * 3
        rows.append([((x + sign * half, y, u * 100), (col, v), (1, 1, 1))
                     for col, sign in enumerate((-1, 1))])
    return [[*a, *reversed(b)] for a, b in zip(rows, rows[1:])]


def cinders():
    quads = []
    for i in range(26):
        angle = i * 2.4
        u = (i * .618) % 1
        r = (10 + 32 * (1 - u)) * (.72 + .42 * abs(math.sin(i * 7)))
        x, y, z = r * math.sin(angle), r * math.cos(angle), 95 * u
        width = 1.3 + abs(math.cos(i * 31)) * 2.4
        length = 4 + 8 * abs(math.sin(i))
        quads.append([((x + (2 * a - 1) * width - b * x * .15, y, z + b * length),
                       (a, b), (1, 1, 1)) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))])
    return quads


def jagged_stream_3d(length=100.0, width=7.5, amp=12.0, segs=10, seed=0.0, rgb=(0.88, 0.98, 1.0)):
    """Jagged 3D lightning plasma stream strictly spanning z in [0..length] with sharp kinks and forks."""
    pts = [[0.0, 0.0, 0.0]]
    for i in range(1, segs):
        t = i / segs
        env = math.sin(math.pi * t) ** 0.70
        sx = 1.0 if ((i + int(seed * 7)) % 2 == 0) else -1.0
        sy = 1.0 if ((i + int(seed * 13)) % 2 == 1) else -1.0
        x = sx * amp * env * (0.55 + 0.45 * abs(math.sin(i * 4.1 + seed * 3.3)))
        y = sy * amp * env * (0.50 + 0.50 * abs(math.cos(i * 5.7 + seed * 2.9)))
        pts.append([x, y, t * length])
    pts.append([0.0, 0.0, length])

    polys = []
    for i in range(segs):
        t1 = (i + 1) / segs
        p0, p1 = pts[i], pts[i + 1]
        hw = width * 0.5 * (0.65 + 0.45 * t1)
        for side_v in ([1.0, 0.0, 0.0], [0.0, 1.0, 0.0]):
            o = scale3(side_v, hw)
            polys.append([
                (tuple(sub3(p0, o)), (0.0, 1.0), rgb),
                (tuple(add3(p0, o)), (1.0, 1.0), rgb),
                (tuple(add3(p1, o)), (1.0, 0.0), rgb),
                (tuple(sub3(p1, o)), (0.0, 0.0), rgb),
            ])
    return polys


def kick_arc_mesh(radius=14.0, width=7.5, segs=12, rgb=(1.0, 1.0, 1.0)):
    """Dramatic 200-degree semicircular fire-inkstroke slash arc in the local YZ plane (overhead kick sweep!)."""
    polys = []
    prev = None
    for i in range(segs + 1):
        t = i / segs
        ang = math.radians(-110.0 + 210.0 * t)
        c, s = math.cos(ang), math.sin(ang)
        env = math.sin(math.pi * t) ** 0.7
        hw = width * 0.5 * (0.25 + 0.75 * env)
        r_in = radius - hw
        r_out = radius + hw
        p_in = (0.0, r_in * s, r_in * c)
        p_out = (0.0, r_out * s, r_out * c)
        v_uv = 1.0 - t * 1.8
        if prev is not None:
            polys.append([
                (prev[0], (0.0, prev[2]), rgb),
                (prev[1], (1.0, prev[2]), rgb),
                (p_out,   (1.0, v_uv),    rgb),
                (p_in,    (0.0, v_uv),    rgb),
            ])
        prev = (p_in, p_out, v_uv)
    return polys


def cloud_ring_mesh(radius=65.0, rgb=(1.0, 1.0, 1.0)):
    """Horizontal high-altitude cloud/wind-shear ring in local XZ plane."""
    h = radius
    return [[
        ((-h, 0.0, -h), (0.0, 1.0), rgb),
        (( h, 0.0, -h), (1.0, 1.0), rgb),
        (( h, 0.0,  h), (1.0, 0.0), rgb),
        ((-h, 0.0,  h), (0.0, 0.0), rgb),
    ]]


# ---------------------------------------------------------------- Authentic Composite IE3 Sound Bank

SOUND_BANK = "3D_9780"
SOUND_SPECS = [
    ("cmd_snap",      "3D_2330",   6, 127, 0.03),  # 1: Crisp Level-5 athletic snap ("GO!" point / chip)
    ("thunder_crack", "3D_4050",   1, 118, 0.08),  # 2: Thunder Beast sharp sky lightning crack
    ("lion_roar",     "3D_4000",   6, 127, 0.12),  # 3: Tiger Drive deep thunderous big-cat lion roar (1.90s)
    ("elec_surge",    "3D_4050",   6, 127, 0.18),  # 4: Thunder Beast crackling electric beast surge
    ("fire_ignite",   "3D_2330",   1, 127, 0.08),  # 5: Blazing fire ignition whoosh on kicking leg
    ("leap_whoosh",   "3D_4020",   1, 127, 0.10),  # 6: Hellfire explosive upward sky-leap & whip whoosh
    ("kick_smash",    "3D_014",   56, 127, 0.04),  # 7: Fire Tornado thunderous flaming kick impact
    ("elec_shock",    "3D_4050",   7, 127, 0.02),  # 8: Thunder Beast massive plasma detonation boom
    ("shot_roar",     "3D_4020",   6, 127, 0.10),  # 9: Hellfire searing ultimate shot roar (1.26s)
]
SOUND_INDEX = {name: i + 1 for i, (name, *_) in enumerate(SOUND_SPECS)}


def _extract_sample(archive, entries, bank_name, sample_id):
    off, sz, _ = entries[zlib.crc32(f"{bank_name.lower()}.sew".encode())]
    archive.seek(off)
    data = archive.read(sz)
    _, _, swd_off, swd_sz = struct.unpack_from("<4I", data)
    swd = data[swd_off:swd_off + swd_sz]
    nbwavi, _ = struct.unpack_from("<HH", swd, 0x46)
    wavi, prgi, pcmd = swd.find(b"wavi"), swd.find(b"prgi"), swd.find(b"pcmd")
    wbody = swd[wavi + 16:wavi + 16 + struct.unpack_from("<I", swd, wavi + 12)[0]]
    wentry = None
    for p in struct.unpack_from(f"<{nbwavi}H", wbody, 0):
        if p and struct.unpack_from("<H", wbody, p + 2)[0] == sample_id:
            wentry = bytearray(wbody[p:p + 64])
            break
    if wentry is None:
        raise ValueError(f"sample {sample_id} not found in {bank_name}")
    _, pos, lbeg, llen = struct.unpack_from("<4I", wentry, 0x20)
    pcm = swd[pcmd + 16 + pos:pcmd + 16 + pos + (lbeg + llen) * 4]

    pbody = swd[prgi + 16:prgi + 16 + struct.unpack_from("<I", swd, prgi + 12)[0]]
    p0 = struct.unpack_from("<H", pbody, 0)[0]
    _, nspl = struct.unpack_from("<HH", pbody, p0)
    splits = [bytearray(pbody[p0 + 0x30 + si * 48:p0 + 0x30 + (si + 1) * 48])
              for si in range(nspl)
              if pbody[p0 + 0x30 + si * 48 + 4] > 0
              and struct.unpack_from("<H", pbody, p0 + 0x30 + si * 48 + 18)[0] == sample_id]
    if not splits:
        s = bytearray(pbody[p0 + 0x30 + 48:p0 + 0x30 + 96])
        s[24] = 0x7F
        splits = [s]
    return wentry, pcm, splits


def install_sound_bank(bank=SOUND_BANK, specs=SOUND_SPECS, template_bank="3D_4420"):
    directory = DATA / "sound"
    pkb, pkh = directory / "sound.pkb", directory / "sound.pkh"
    entries = {key: (offset, size, flags) for key, offset, size, flags in struct.iter_unpack("<4I", pkh.read_bytes())}
    t_off, t_sz, _ = entries[zlib.crc32(f"{template_bank.lower()}.sew".encode())]
    key = zlib.crc32(f"{bank.lower()}.sew".encode())

    with pkb.open("r+b") as archive:
        archive.seek(t_off)
        tpl = archive.read(t_sz)
        sed_start, _, swd_start, swd_size = struct.unpack_from("<4I", tpl)
        tpl_sed = tpl[sed_start:swd_start]
        tpl_swd = tpl[swd_start:swd_start + swd_size]

        w_entries, new_splits, pcmd_buf = [], [], bytearray()
        prgi_tpl = tpl_swd.find(b"prgi")
        pbody_tpl = tpl_swd[prgi_tpl + 16:prgi_tpl + 16 + struct.unpack_from("<I", tpl_swd, prgi_tpl + 12)[0]]
        p0_tpl = struct.unpack_from("<H", pbody_tpl, 0)[0]
        prog0_hdr = bytearray(pbody_tpl[p0_tpl:p0_tpl + 0x30])
        new_splits.append(bytearray(pbody_tpl[p0_tpl + 0x30:p0_tpl + 0x30 + 48]))

        notes = []
        for idx, spec in enumerate(specs):
            cue_name, src_bank, smpl_id, vel = spec[:4]
            fade_s = spec[4] if len(spec) > 4 else 0.0
            midi_key = 60 + idx * 2
            wentry, pcm, splits = _extract_sample(archive, entries, src_bank, smpl_id)
            dur_s = kit.dse_sample_dur(wentry, len(pcm))
            struct.pack_into("<H", wentry, 2, idx)
            struct.pack_into("<I", wentry, 0x24, len(pcmd_buf))
            w_entries.append(wentry)
            pcmd_buf += pcm
            if len(pcmd_buf) % 4:
                pcmd_buf += bytes(-len(pcmd_buf) % 4)
            for s in splits:
                s = bytearray(s)
                s[1] = len(new_splits) - 1
                s[4] = s[5] = s[6] = s[7] = midi_key
                struct.pack_into("<H", s, 18, idx)
                s[22] = midi_key
                s[26] = 0
                if cue_name in ("lion_roar", "kick_smash", "impact_boom", "elec_shock", "shot_roar"):
                    s[24] = 127
                new_splits.append(s)
            notes.append((midi_key, vel, dur_s, fade_s))

        pcmd_len = len(pcmd_buf)
        pcmd_padded = bytes(pcmd_buf) + bytes(-len(pcmd_buf) % 16)

        nbwavi = len(w_entries)
        wbody = bytearray((2 * nbwavi + 15) & ~15)
        for i, we in enumerate(w_entries):
            struct.pack_into("<H", wbody, 2 * i, len(wbody))
            wbody += we
        wavi_chunk = struct.pack("<4s3I", b"wavi", 0x04150000, 0x10, len(wbody)) + bytes(wbody)

        struct.pack_into("<H", prog0_hdr, 2, len(new_splits))
        pbody = bytearray(16)
        struct.pack_into("<H", pbody, 0, 16)
        pbody += prog0_hdr
        for s in new_splits:
            pbody += s
        prgi_chunk = struct.pack("<4s3I", b"prgi", 0x04150000, 0x10, len(pbody)) + bytes(pbody)

        kgrp_pos = tpl_swd.find(b"kgrp")
        kgrp_len = struct.unpack_from("<I", tpl_swd, kgrp_pos + 12)[0]
        kgrp_chunk = bytearray(tpl_swd[kgrp_pos:kgrp_pos + 16 + ((kgrp_len + 15) & ~15)])
        if kgrp_len >= 16:
            kgrp_chunk[16 + 8 + 2] = 16
        kgrp_chunk = bytes(kgrp_chunk)
        pcmd_chunk = struct.pack("<4s3I", b"pcmd", 0x04150000, 0x10, pcmd_len) + pcmd_padded
        eod_chunk = tpl_swd[-16:]

        swd_hdr = bytearray(tpl_swd[:0x50])
        swd_total = 0x50 + len(wavi_chunk) + len(prgi_chunk) + len(kgrp_chunk) + len(pcmd_chunk) + len(eod_chunk)
        struct.pack_into("<I", swd_hdr, 8, swd_total)
        swd_hdr[0x20:0x30] = (f"{bank}.SWD\0".encode() + b"\xaa" * 16)[:16]
        struct.pack_into("<I", swd_hdr, 0x40, pcmd_len)
        struct.pack_into("<H", swd_hdr, 0x46, nbwavi)
        struct.pack_into("<H", swd_hdr, 0x48, 1)
        struct.pack_into("<H", swd_hdr, 0x4C, len(wbody))
        waves = bytes(swd_hdr) + wavi_chunk + prgi_chunk + kgrp_chunk + pcmd_chunk + eod_chunk

        src_cnt = struct.unpack_from("<H", tpl_sed, 48)[0]
        track = struct.unpack_from("<H", tpl_sed, 64 + 2 * (src_cnt - 1))[0]
        count = len(notes) + 1
        cues = bytearray(tpl_sed[:64]) + bytearray((2 * count + 15) & ~15)
        struct.pack_into("<H", cues, 48, count)
        prefix = tpl_sed[track + 64:track + 79]
        for index, (note, velocity, dur_s, fade_s) in enumerate(notes, 1):
            struct.pack_into("<H", cues, 64 + 2 * index, len(cues))
            header = bytearray(tpl_sed[track:track + 64])
            payload = kit.dse_cue_payload(prefix, note, velocity, dur_s, fade_s)
            struct.pack_into("<I", header, 60, len(payload))
            cues += header + payload + tpl_sed[-16:]
        struct.pack_into("<I", cues, 8, len(cues))
        cues = bytes(cues).replace(f"{template_bank}.".encode(), f"{bank}.".encode())

        data = struct.pack("<4I", 16, len(cues), 16 + len(cues), len(waves)) + cues + waves
        print(f"  {bank}.SEW: {len(data) / 1024:.1f} KB (SWD={len(waves)/1024:.1f}K, {nbwavi} cues)")
        if len(waves) > 138000:
            raise ValueError(f"SWDL too large ({len(waves)}B > 138KB DS limit)")

        if key in entries:
            e_off, e_sz, _ = entries[key]
            archive.seek(e_off)
            if archive.read(e_sz) == data:
                return
            if e_sz == len(data):
                archive.seek(e_off)
                archive.write(data)
                return
        e_off = archive.seek(0, 2)
        archive.write(data)
        archive.write(bytes(-len(data) % 16))
    entries[key] = (e_off, len(data), 0)
    pkh.write_bytes(b"".join(struct.pack("<4I", k, *entries[k]) for k in sorted(entries)))
