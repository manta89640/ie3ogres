"""Textures and sound for ツインらいおん: らいおん's lion sheets plus lightning beams, smoke, and a reverb-tailed SE bank."""

import math
import struct
import zlib
from pathlib import Path

import hissatsu_kit as kit
import raion_art
from hissatsu_kit import clamp01

SMOKE_GREY = [
    (38, 36, 40), (62, 58, 62), (88, 84, 86), (116, 112, 112),
    (146, 142, 140), (176, 172, 168), (206, 204, 200), (232, 230, 226),
]
SCORCH = [
    (20, 16, 18), (40, 30, 28), (64, 44, 34), (96, 62, 40),
    (140, 90, 52), (196, 136, 70), (240, 196, 110), (255, 236, 170),
]


def beam_core_shader(u, v):
    wobble = 0.10 * math.sin(v * 9.0) + 0.06 * math.sin(v * 23.0 + 1.3)
    d = abs(u - wobble)
    core = math.exp(-(d / 0.16) ** 2)
    halo = math.exp(-(d / 0.42) ** 2)
    alpha = clamp01(core * 1.5 + halo * 0.85) * clamp01((0.98 - abs(u)) * 6.0)
    return clamp01(0.18 + 0.30 * halo + 0.80 * core), alpha


def beam_halo_shader(u, v):
    grain = 0.75 + 0.25 * raion_art._noise(u * 3.0 + 4.0, v * 6.0)
    d = abs(u)
    glow = math.exp(-(d / 0.48) ** 2)
    rim = math.exp(-((d - 0.55) / 0.16) ** 2) * 0.35 * (0.5 + 0.5 * math.sin(v * 17.0))
    alpha = clamp01((glow * 0.70 + rim) * grain) * clamp01((0.97 - d) * 5.0)
    return clamp01(0.05 + 0.55 * glow + 0.3 * rim), alpha


def smoke_shader(seed):
    def fn(u, v):
        r = math.hypot(u, v)
        if r >= 0.95:
            return 0.0, 0.0
        n = raion_art._noise(u * 3.1 + seed, v * 3.1 - seed) * 0.6 + raion_art._noise(u * 7.3 - seed, v * 7.3) * 0.4
        lobes = 0.12 * math.sin(math.atan2(v, u) * 5.0 + seed)
        body = clamp01((0.78 + lobes - r) / 0.42)
        alpha = clamp01(body * (0.55 + 0.6 * n)) * 0.92
        heat = clamp01(0.20 + 0.45 * n + 0.35 * v * 0.5 + 0.25 * (1 - r))
        return heat, alpha
    return fn


def scorch_shader(u, v):
    r = math.hypot(u, v)
    if r >= 0.95:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    cracks = max(abs(math.cos(ang * 3.5 + 0.4 * math.sin(r * 9))) ** 30, abs(math.cos(ang * 2.5 + 1.1)) ** 40)
    burn = clamp01((0.75 - r) / 0.5)
    glow = cracks * clamp01((0.9 - r) / 0.6)
    alpha = clamp01(burn * 0.75 + glow * 0.9)
    heat = clamp01(0.1 + 0.15 * burn + 0.85 * glow * (1 - r))
    return heat, alpha


def speed_tunnel_shader(u, v):
    lane = math.floor(32 * (u + 1))
    band = raion_art._noise(lane * .32, 2.7)
    phase = math.pi * v + math.tau * raion_art._hash(lane, 4)
    flare = max(0, math.cos(phase)) ** 4
    heat = .05 + .28 * band + .24 * raion_art._hash(lane, 8) + .25 * flare
    return clamp01(heat), 1


SPEED_PAL = [
    (12, 18, 37), (16, 24, 48), (18, 33, 61), (24, 44, 77),
    (32, 58, 94), (43, 76, 112), (60, 99, 138), (84, 130, 168),
]


EXTRA = {
    "beam_core": ((32, 32), beam_core_shader, raion_art.ELEC_CYAN),
    "beam_gold": ((32, 32), beam_core_shader, raion_art.ELEC_GOLD),
    "beam_halo": ((32, 32), beam_halo_shader, raion_art.ELEC_CYAN),
    "smoke_a": ((32, 32), smoke_shader(1.7), SMOKE_GREY),
    "smoke_b": ((32, 32), smoke_shader(5.3), SMOKE_GREY),
    "scorch": ((32, 32), scorch_shader, SCORCH),
    "speed_tunnel": ((64, 32), speed_tunnel_shader, SPEED_PAL),
}


def build(names):
    from nitro import effectmodel

    base = [n for n in names if n in raion_art.SPECS]
    out = raion_art.build(base)
    for name in names:
        if name in EXTRA:
            size, shader, palette = EXTRA[name]
            indices, alphas = raion_art.paint(size, shader)
            out.append(effectmodel.texture(name, *size, indices, alphas, palette, effectmodel.FORMAT_A5I3))
    order = {n: i for i, n in enumerate(names)}
    return sorted(out, key=lambda t: order[t["name"]])


# ---------------------------------------------------------------- sound

def _bank_entries(sound_dir):
    return {key: (offset, size) for key, offset, size, _ in struct.iter_unpack("<4I", (sound_dir / "sound.pkh").read_bytes())}


def ie3_wave(archive, entries, bank, sample, rate, speed=1.0):
    """Decoded IE3 sample resampled to `rate` (speed < 1 lowers the pitch and stretches it)."""
    offset, size = entries[zlib.crc32(f"3d_{bank}.sew".encode())]
    archive.seek(offset)
    sew = archive.read(size)
    start, size = struct.unpack_from("<II", sew, 8)
    swd = sew[start:start + size]
    waves = swd.index(b"wavi") + 16
    count = struct.unpack_from("<H", swd, 0x46)[0]
    for ptr in struct.unpack_from(f"<{count}H", swd, waves):
        if ptr and struct.unpack_from("<H", swd, waves + ptr + 2)[0] == sample:
            src_rate, pos, intro, loop = struct.unpack_from("<4I", swd, waves + ptr + 32)
            begin = swd.index(b"pcmd") + 16 + pos
            raw = kit.dse_decode_adpcm(swd[begin:begin + 4 * (intro + loop)])
            stride = src_rate * speed / rate
            n = int((len(raw) - 2) / stride)
            return [kit.lerp(raw[int(i * stride)], raw[int(i * stride) + 1], (i * stride) % 1) for i in range(n)]
    raise ValueError(f"missing IE3 wave {bank}/{sample}")


def mix(length, *layers):
    """layers: (samples, gain, offset seconds); length in samples."""
    out = [0.0] * length
    for samples, gain, at in layers:
        for i, x in enumerate(samples):
            j = i + at
            if 0 <= j < length:
                out[j] += x * gain
    return out


def lowpass(samples, rate, cutoff):
    a = 1 - math.exp(-2 * math.pi * cutoff / rate)
    y, out = 0.0, []
    for x in samples:
        y += a * (x - y)
        out.append(y)
    return out


def reverb(dry, rate, rt60, wet, predelay=0.012, damp=0.35, tail=1.0):
    """Schroeder hall: damped parallel combs into two allpasses; `tail` seconds are appended for the decay."""
    n = len(dry) + int(tail * rate)
    src = dry + [0.0] * (n - len(dry))
    pre = int(predelay * rate)
    combs = []
    for ms in (29.7, 37.1, 41.1, 43.7, 47.9, 53.3):
        d = max(1, int(ms * rate / 1000))
        g = 10 ** (-3 * (ms / 1000) / rt60)
        buf, lp, out, idx = [0.0] * d, 0.0, [0.0] * n, 0
        for i in range(n):
            x = src[i - pre] if i >= pre else 0.0
            y = buf[idx]
            lp = y * (1 - damp) + lp * damp
            buf[idx] = x + lp * g
            out[i] = y
            idx = (idx + 1) % d
        combs.append(out)
    acc = [sum(c[i] for c in combs) / len(combs) for i in range(n)]
    for ms, g in ((5.0, 0.7), (1.7, 0.7)):
        d = max(1, int(ms * rate / 1000))
        buf, out, idx = [0.0] * d, [0.0] * n, 0
        for i in range(n):
            b = buf[idx]
            y = -g * acc[i] + b
            buf[idx] = acc[i] + g * y
            out[i] = y
            idx = (idx + 1) % d
        acc = out
    return [src[i] * (1 - wet * 0.35) + acc[i] * wet * 2.2 for i in range(n)]


def fade_tail(samples, rate, seconds):
    n = min(len(samples), int(seconds * rate))
    start = len(samples) - n
    return samples[:start] + [x * (1 - (i / max(1, n - 1))) ** 2 for i, x in enumerate(samples[start:])]


def normalise(samples, peak=30500):
    top = max(abs(x) for x in samples) or 1.0
    k = peak / top
    return [max(-32768, min(32767, round(32767 * math.tanh(x * k / 32767 * 1.15) / math.tanh(1.15)))) for x in samples]


def twin_raion_sfx(sound_dir: Path):
    """[(name, adpcm, rate, velocity)] built from canon IE3 samples with sustain and baked reverb."""
    entries = _bank_entries(sound_dir)
    lo, hi = 16000, 22050
    cues = []
    with (sound_dir / "sound.pkb").open("rb") as archive:
        def w(bank, sample, rate, speed=1.0):
            return ie3_wave(archive, entries, bank, sample, rate, speed)

        def sec(rate, s):
            return int(rate * s)

        roar = w("4000", 6, lo, 0.94)
        crack = w("4050", 1, lo)
        cues.append(("roar", reverb(mix(len(roar), (roar, 1.0, 0), (crack, 0.35, sec(lo, 0.02))), lo, 1.9, 0.42, tail=0.55), lo, 127))

        rumble = w("4050", 2, lo, 0.88)
        cues.append(("thunder", reverb(mix(len(rumble), (rumble, 1.0, 0), (crack, 0.9, 0)), lo, 2.2, 0.5, tail=0.6), lo, 124))

        thud = w("4270", 11, hi, 0.78)
        hit = w("2680", 6, hi, 0.72)
        cues.append(("paw", reverb(mix(sec(hi, 0.24), (thud, 1.0, 0), (hit, 0.55, 0)), hi, 0.7, 0.30, tail=0.22), hi, 112))

        zap = w("1360", 14, hi)
        cues.append(("zap", reverb(zap, hi, 1.0, 0.32, tail=0.26), hi, 116))

        snap = w("1360", 16, hi, 1.06)
        cues.append(("snap", reverb(snap, hi, 0.8, 0.28, tail=0.16), hi, 110))

        surge_a, surge_b = w("4050", 6, lo), w("4050", 0, lo, 1.1)
        bed = mix(sec(lo, 1.45), (surge_a, 0.9, 0), (surge_b, 0.7, sec(lo, 0.05)))
        cues.append(("surge", reverb(bed, lo, 1.6, 0.45, tail=0.45), lo, 108))

        dash, streak = w("1360", 15, lo), w("1360", 13, lo, 1.15)
        cues.append(("streak", reverb(mix(sec(lo, 1.0), (dash, 1.0, 0), (streak, 0.6, sec(lo, 0.08))), lo, 1.4, 0.4,
                                      tail=0.4), lo, 124))

        shock, slam = w("4050", 7, lo), w("2680", 5, lo, 0.7)
        cues.append(("boom", reverb(mix(len(shock), (shock, 1.0, 0), (slam, 0.9, 0), (crack, 0.8, 0)), lo, 2.4, 0.5,
                                    tail=0.7), lo, 127))

        body, stomp = w("2680", 5, lo, 0.85), w("4270", 11, lo, 0.7)
        cues.append(("slam", reverb(mix(sec(lo, 0.7), (body, 1.0, 0), (stomp, 0.8, 0)), lo, 1.1, 0.35, tail=0.3), lo, 120))

        fizz_a, fizz_b = w("4050", 8, hi), w("4050", 9, hi, 1.2)
        cues.append(("fizz", reverb(mix(sec(hi, 0.3), (fizz_a, 0.9, 0), (fizz_b, 0.7, sec(hi, 0.06))), hi, 0.9, 0.35,
                                    tail=0.2), hi, 96))

        pop = w("4050", 3, lo)
        cues.append(("burst", reverb(mix(len(pop), (pop, 1.0, 0), (crack, 0.9, 0)), lo, 1.8, 0.45, tail=0.5), lo, 124))

        land, step = w("2680", 9, hi), w("4270", 11, hi)
        cues.append(("land", reverb(mix(sec(hi, 0.36), (land, 0.9, 0), (step, 0.9, 0)), hi, 0.8, 0.28, tail=0.2), hi, 112))

        ball = w("065", 288, hi)
        cues.append(("ball", reverb(ball, hi, 0.6, 0.22, tail=0.14), hi, 100))

    out = []
    for name, pcm, rate, velocity in cues:
        pcm = normalise(fade_tail(pcm, rate, 0.18))
        out.append((name, kit.dse_encode_adpcm(pcm), rate, velocity))
    return out


def install_bank(sound_dir: Path, bank: str, cues, template_bank="3D_4420", *, tune_to_rate=False,
                 long_notes=False):
    """Writes the move's DSE bank: one note per cue, each sample at its own rate, doubled hard left and right."""
    pkb, pkh = sound_dir / "sound.pkb", sound_dir / "sound.pkh"
    entries = {key: (offset, size, flags) for key, offset, size, flags in struct.iter_unpack("<4I", pkh.read_bytes())}
    t_off, t_sz, _ = entries[zlib.crc32(f"{template_bank.lower()}.sew".encode())]
    key = zlib.crc32(f"{bank.lower()}.sew".encode())

    with pkb.open("r+b") as archive:
        archive.seek(t_off)
        tpl = archive.read(t_sz)
        sed_start, _, swd_start, swd_size = struct.unpack_from("<4I", tpl)
        tpl_sed = tpl[sed_start:swd_start]
        tpl_swd = tpl[swd_start:swd_start + swd_size]

        wavi_tpl = tpl_swd.find(b"wavi")
        wbody_tpl = tpl_swd[wavi_tpl + 16:wavi_tpl + 16 + struct.unpack_from("<I", tpl_swd, wavi_tpl + 12)[0]]
        nbwavi_tpl = struct.unpack_from("<H", tpl_swd, 0x46)[0]
        wentry_base = next(bytearray(wbody_tpl[p:p + 64]) for p in struct.unpack_from(f"<{nbwavi_tpl}H", wbody_tpl, 0) if p)
        wentry_base[4], wentry_base[5], wentry_base[6] = 0, 0, 60

        prgi_tpl = tpl_swd.find(b"prgi")
        pbody_tpl = tpl_swd[prgi_tpl + 16:prgi_tpl + 16 + struct.unpack_from("<I", tpl_swd, prgi_tpl + 12)[0]]
        p0_tpl = struct.unpack_from("<H", pbody_tpl, 0)[0]
        prog0_hdr = bytearray(pbody_tpl[p0_tpl:p0_tpl + 0x30])
        split0 = bytearray(pbody_tpl[p0_tpl + 0x30:p0_tpl + 0x30 + 48])
        split_tpl = bytearray(pbody_tpl[p0_tpl + 0x30 + 48:p0_tpl + 0x30 + 96])

        w_entries, new_splits, pcmd_buf, notes = [], [split0], bytearray(), []
        for idx, (_name, adpcm, rate, vel) in enumerate(cues):
            midi_key = 60 + idx * 2
            we = bytearray(wentry_base)
            struct.pack_into("<H", we, 2, idx)
            struct.pack_into("<I", we, 0x20, rate)
            struct.pack_into("<I", we, 0x24, len(pcmd_buf))
            struct.pack_into("<I", we, 0x28, 1)
            struct.pack_into("<I", we, 0x2C, max(1, len(adpcm) // 4 - 1))
            w_entries.append(we)
            pcmd_buf += adpcm + bytes(-len(adpcm) % 4)
            # DSE plays middle C at 32728 Hz. Split tuning is in 1/256 semitones.
            playback_rate = rate if tune_to_rate else 22050
            coarse, fine = divmod(round(12 * 256 * math.log2(playback_rate / 32728)), 256)
            for pan in (0, 127):
                s = bytearray(split_tpl)
                s[1] = len(new_splits) - 1
                s[4] = s[5] = s[6] = s[7] = midi_key
                struct.pack_into("<H", s, 18, idx)
                struct.pack_into("<Bbbb", s, 20, fine, coarse, midi_key, 60 - midi_key)
                s[24], s[25], s[26] = 127, pan, 0
                new_splits.append(s)
            seconds = (1 + (len(adpcm) - 4) * 2) / rate
            ticks = max(12, round(seconds * 96) + 8)
            notes.append((midi_key, vel, ticks if long_notes else min(250, ticks)))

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
        pbody += prog0_hdr + b"".join(new_splits)
        prgi_chunk = struct.pack("<4s3I", b"prgi", 0x04150000, 0x10, len(pbody)) + bytes(pbody)

        kgrp_pos = tpl_swd.find(b"kgrp")
        kgrp_len = struct.unpack_from("<I", tpl_swd, kgrp_pos + 12)[0]
        kgrp_chunk = kit.dse_raise_kgrp_polyphony(tpl_swd[kgrp_pos:kgrp_pos + 16 + ((kgrp_len + 15) & ~15)], poly=16)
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
        cues_buf = bytearray(tpl_sed[:64]) + bytearray((2 * count + 15) & ~15)
        struct.pack_into("<H", cues_buf, 48, count)
        prefix = bytes.fromhex("01000000e37fa81e00ac00e07fa0")
        for index, (note, velocity, ticks) in enumerate(notes, 1):
            struct.pack_into("<H", cues_buf, 64 + 2 * index, len(cues_buf))
            header = bytearray(tpl_sed[track:track + 64])
            width = 1 if ticks < 256 else 2
            payload = prefix + bytes([note // 12, velocity, (width << 6) + 0x20 + note % 12])
            payload += ticks.to_bytes(width, "big")
            while ticks:
                wait = min(ticks, 255)
                payload += bytes([0x92, wait])
                ticks -= wait
            payload += b"\x98" * 4
            payload += b"\x98" * (-len(payload) % 4)
            struct.pack_into("<I", header, 60, len(payload))
            cues_buf += header + payload + tpl_sed[-16:]
        struct.pack_into("<I", cues_buf, 8, len(cues_buf))
        cues_bytes = bytes(cues_buf).replace(f"{template_bank}.".encode(), f"{bank}.".encode())

        data = struct.pack("<4I", 16, len(cues_bytes), 16 + len(cues_bytes), len(waves)) + cues_bytes + waves
        print(f"  {bank}.SEW: {len(data) / 1024:.1f} KB (SWD={len(waves) / 1024:.1f}K, {nbwavi} cues)")
        if len(waves) > 138000:
            raise ValueError(f"SWDL too large ({len(waves)}B > 138KB DS limit)")

        end = archive.seek(0, 2)
        e_off = end
        if key in entries:
            off, size, _ = entries[key]
            archive.seek(off)
            if archive.read(size) == data:
                return
            if off + ((size + 15) & ~15) == end:
                e_off = off
        archive.seek(e_off)
        archive.write(data)
        archive.write(bytes(-len(data) % 16))
        archive.truncate()
    entries[key] = (e_off, len(data), 0)
    pkh.write_bytes(b"".join(struct.pack("<4I", k, *entries[k]) for k in sorted(entries)))
