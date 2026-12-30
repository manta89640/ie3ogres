"""A single dry clap, loose steel links and the final impact."""

import struct
import wave
from math import exp, sin, tanh, tau
from pathlib import Path
from random import Random

import hissatsu_kit as kit
import twin_raion_art as audio
from wall_sfx import RATE, render_bank

BANK = "3D_9570"
TOUCHES = (
    ("step", 0.17, 76, 0.05, [("1350", 11, 1.38, 1, 0)]),
    ("run", 0.18, 79, 0.08, [("1350", 11, 1.07, 1, 0)]),
    ("plant", 0.24, 91, 0.08, [("1350", 11, 0.83, 1, 0), ("1350", 11, 1.46, 0.35, 0.042)]),
    ("chip", 0.32, 120, 0.10, [("1350", 12, 1.02, 1, 0), ("1350", 11, 1.6, 0.54, 0.014)]),
    ("trap", 0.25, 107, 0.08, [("1350", 12, 1.29, 0.68, 0), ("1350", 11, 1.35, 0.5, 0.02)]),
    ("pass", 0.29, 114, 0.09, [("1350", 12, 1.11, 1, 0)]),
    (
        "ground",
        0.72,
        126,
        0.21,
        [("2680", 12, 0.7, 0.97, 0), ("4050", 1, 0.55, 0.51, 0.016), ("1350", 11, 0.7, 0.72, 0.09)],
    ),
)
STEEL = (
    ("spark", 0.39, 100, 4.09, 0.81, 0.12),
    ("loose", 0.33, 94, 1.96, 0.76, 0.14),
    ("jerk", 0.53, 119, 3.39, 0.52, 0.79),
    ("drag", 0.37, 110, 1.18, 0.68, 0.22),
    ("lock", 0.52, 124, 4.09, 0.45, 0.91),
    ("haul", 0.41, 116, 2.85, 0.61, 0.4),
    ("rattle", 0.58, 108, 3.39, 0.71, 0.3),
)
SOUNDS = tuple((name,) for name, *_ in (*TOUCHES, *STEEL, ("swing",), ("clap",)))


def hit(buffer, start, weight, pitch):
    for i in range(min(len(buffer) - start, round(0.22 * RATE))):
        t = i / RATE
        phase = tau * (pitch * t + 2.4 * (1 - exp(-78 * t)))
        buffer[start + i] += weight * (sin(phase) + 0.43 * sin(phase * 2.04)) * exp(-23 * t)


def steel(source, name, seconds, volume, offset, speed, weight):
    buf = [0.0] * round(seconds * RATE)
    for pitch, level, delay in ((speed, 1, 0), (speed * 0.54, 0.86, 0.011), (speed * 1.13, 0.37, 0.045)):
        start = round(delay * RATE)
        for i in range(len(buf) - start):
            index = offset * RATE + i * pitch
            left = int(index)
            sample = kit.lerp(source[left], source[left + 1], index - left)
            envelope = min(1, i / 30, (len(buf) - start - i) / 1500)
            buf[start + i] += sample * envelope * level / 6200
    hit(buf, 0, weight, 85)
    room = audio.reverb(buf, RATE, 0.65, 0.27, tail=0)
    return name, kit.dse_encode_adpcm(audio.normalise([tanh(1.6 * v) for v in room])), RATE, volume


def samples():
    directory = kit.DATA / "sound"
    cues = []
    for name, data, rate, volume in render_bank(directory, TOUCHES):
        pcm = [v / 30000 for v in kit.dse_decode_adpcm(data)]
        if name in ("chip", "pass", "trap", "ground"):
            hit(pcm, 0, 0.76, {"chip": 146, "pass": 159, "trap": 193, "ground": 68}[name])
        cues.append((name, kit.dse_encode_adpcm(audio.normalise(pcm)), rate, volume))
    rng = Random(509)
    with wave.open(str(Path(__file__).with_name("chainmail_steel.wav"))) as source:
        assert source.getparams()[:3] == (1, 2, RATE)
        links = [v for (v,) in struct.iter_unpack("<h", source.readframes(source.getnframes()))]
    cues.extend(steel(links, *spec) for spec in STEEL)
    swing = []
    pressure = 0
    for i in range(round(0.23 * RATE)):
        t = i / RATE
        pressure = 0.88 * pressure + rng.uniform(-1, 1)
        swing.append(pressure * exp(-260 * (t - 0.138) ** 2))
    cues.append(("swing", kit.dse_encode_adpcm(audio.normalise(swing)), RATE, 92))
    dry = []
    last = 0
    for i in range(round(0.46 * RATE)):
        t = i / RATE
        raw = rng.uniform(-1, 1)
        attack = sum(exp(-190 * (t - onset)) for onset in (0, 0.003, 0.007, 0.011) if t >= onset)
        snap = (raw - 0.51 * last) * (0.84 * attack + 0.46 * exp(-34 * t))
        last = raw
        dry.append(snap + 0.53 * sin(tau * 995 * t) * exp(-82 * t) + 0.19 * sin(tau * 330 * t) * exp(-54 * t))
    clap = audio.reverb(dry, RATE, 0.68, 0.43, tail=0)
    cues.append(("clap", kit.dse_encode_adpcm(audio.normalise(clap)), RATE, 126))
    return cues


def install():
    audio.install_bank(kit.DATA / "sound", BANK, samples())
