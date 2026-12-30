"""Time, steel, ocean and Brain Force cues mixed from the game's effects."""

import struct
import wave
from math import cos, exp, sin, tanh, tau
from pathlib import Path

import hissatsu_kit as kit
import twin_raion_art as audio
import wall_sfx
from hissatsu_kit import DATA

METAL_BANK = "3D_9650"
CLOCK_BANK = "3D_9620"

TRIDENT_BANK = "3D_9600"
TRIDENT = (
    ("tide", 1.43, 88, 0.44, [("4170", 1, 0.84, 1, 0), ("0450", 0, 0.87, 0.34, 0.29)]),
    ("heave", 0.85, 97, 0.26, [("2680", 5, 0.79, 0.65, 0), ("0450", 0, 1.08, 1, 0.02)]),
    ("tower", 1.12, 100, 0.38, [("4170", 4, 1.27, 1, 0), ("2680", 5, 0.59, 0.85, 0.06)]),
    ("draw", 0.53, 84, 0.12, [("0450", 4, 1.41, 1, 0), ("4050", 8, 0.93, 0.6, 0.02)]),
    ("stomp", 0.94, 123, 0.3, [("2680", 12, 0.72, 0.77, 0), ("4050", 1, 0.64, 1, 0), ("4170", 1, 1.4, 1, 0.034)]),
    ("spout", 0.88, 101, 0.3, [("4170", 1, 1.55, 1, 0), ("0450", 0, 1.32, 0.58, 0.12)]),
    ("swing", 0.38, 110, 0.1, [("0450", 4, 1.66, 1, 0), ("0450", 0, 2, 0.7, 0.02)]),
    (
        "strike",
        0.61,
        126,
        0.18,
        [("2610", 4, 0.86, 1, 0), ("0950", 4, 1.17, 0.75, 0.01), ("2680", 5, 0.86, 0.77, 0.025)],
    ),
    (
        "prongs",
        0.85,
        108,
        0.29,
        [("1350", 16, 1.49, 0.8, 0), ("015", 51, 1.22, 0.78, 0.074), ("1350", 16, 1.85, 0.75, 0.136)],
    ),
    (
        "pierce",
        0.89,
        116,
        0.32,
        [("0950", 5, 0.92, 1, 0), ("4170", 1, 1.35, 0.92, 0.012), ("1350", 16, 0.71, 0.68, 0.017)],
    ),
    ("wake", 1.49, 89, 0.38, [("4170", 4, 0.97, 1, 0), ("0450", 0, 0.85, 0.69, 0.12), ("4170", 1, 1.39, 0.71, 0.56)]),
    (
        "pass",
        0.76,
        107,
        0.28,
        [("0450", 4, 1.36, 1, 0), ("4170", 0, 1.31, 0.68, 0.07), ("015", 51, 0.74, 0.38, 0.09)],
    ),
)


def sea_resonance(cue):
    name, data, rate, volume = cue
    samples = kit.dse_decode_adpcm(data)
    if name == "prongs":
        samples = [0.34 * x for x in samples]
        for delay, hz in ((0, 574), (0.074, 812), (0.136, 1194)):
            start = round(rate * delay)
            for i in range(start, len(samples)):
                t = (i - start) / rate
                phase = tau * hz * t
                ring = sin(phase) + 0.42 * sin(2.73 * phase) + 0.25 * sin(4.19 * phase)
                samples[i] += 8900 * ring * exp(-7 * t) * min(1, 550 * t)
    else:
        for drop in range(48):
            start = int(len(samples) * (0.06 + 0.8 * (drop * 0.618 % 1)))
            hz = 380 + 1170 * (drop * 0.427 % 1)
            for i in range(start, min(start + round(0.067 * rate), len(samples))):
                t = (i - start) / rate
                samples[i] += 8300 * sin(tau * hz * t * (1 + 4 * t)) * exp(-88 * t) * min(1, t * 780)
    return name, kit.dse_encode_adpcm(audio.normalise(samples, peak=28100)), rate, volume


METAL = (
    ("plant", 0.28, 96, [("1350", 11, 0.81, 1, 0)], [(0.23, 0.41, 0.84, 0.36, 0.02)]),
    ("ratchet", 0.19, 96, [], [(0.49, 0.67, 1.07, 1, 0)]),
    ("launch", 0.52, 113, [("2680", 5, 1.16, 0.54, 0.04)], [(2.66, 3.1, 0.87, 1, 0)]),
    ("steel", 0.81, 110, [], [(0.15, 0.69, 0.75, 1, 0), (7.3, 7.63, 0.69, 0.58, 0.32)]),
    ("motor", 0.56, 103, [], [(1.08, 1.56, 0.91, 1, 0), (0.74, 1.07, 1.28, 0.46, 0.23)]),
    (
        "clash",
        0.87,
        127,
        [("2680", 5, 0.7, 0.85, 0.01), ("065", 288, 0.74, 0.58, 0)],
        [(5.15, 5.56, 0.77, 1, 0), (5.16, 5.55, 0.52, 0.58, 0.016)],
    ),
    ("resist", 1.02, 99, [], [(1.1, 1.55, 0.51, 0.82, 0), (7.76, 8.4, 0.76, 1, 0.12)]),
    ("lock", 0.47, 112, [("4270", 11, 0.67, 0.48, 0.17)], [(0.76, 1.115, 0.84, 1, 0)]),
    ("retract", 0.57, 95, [], [(1.07, 1.56, -1.17, 1, 0), (0.22, 0.41, 1.18, 0.9, 0.38)]),
    ("clatter", 0.33, 88, [], [(7.3, 7.55, 1.1, 1, 0), (0.49, 0.68, 1.26, 0.48, 0.13)]),
    (
        "rupture",
        0.85,
        119,
        [("2610", 4, 1.15, 0.58, 0.02)],
        [(5.15, 5.5, 1.13, 1, 0), (7.3, 7.6, 0.63, 0.7, 0.14), (0.17, 0.64, 1.08, 0.57, 0.32)],
    ),
    ("fail_break", 0.68, 123, [("3550", 9, 1, 1, 0)], []),
    ("blast", 0.72, 115, [("4050", 1, 1.21, 0.7, 0.03)], [(2.75, 3.12, 0.58, 1, 0)]),
    ("land", 0.55, 100, [("2680", 9, 0.79, 1, 0)], [(7.76, 8.4, 1.31, 0.68, 0.04)]),
)


def metal_cues(directory):
    rate = wall_sfx.RATE
    with wave.open(str(Path(__file__).with_name("punch_mechanism.wav"))) as source:
        assert source.getparams()[:3] == (1, 2, rate)
        mechanism = [sample for (sample,) in struct.iter_unpack("<h", source.readframes(source.getnframes()))]
    entries = audio._bank_entries(directory)
    cues = []
    with (directory / "sound.pkb").open("rb") as archive:
        for name, seconds, volume, stock, parts in METAL:
            layers = []
            for bank, sample, speed, gain, delay in stock:
                layers.append((audio.ie3_wave(archive, entries, bank, sample, rate, speed), gain, delay))
            for start, end, speed, gain, delay in parts:
                raw = mechanism[round(start * rate) : round(end * rate)]
                if speed < 0:
                    raw.reverse()
                samples = []
                for i in range(int((len(raw) - 1) / abs(speed))):
                    pos = i * abs(speed)
                    index = int(pos)
                    samples.append(kit.lerp(raw[index], raw[index + 1], pos - index))
                layers.append((samples, gain, delay))
            mix = [0.0] * round(seconds * rate)
            for samples, gain, delay in layers:
                offset = round(delay * rate)
                count = min(len(samples), len(mix) - offset)
                scale = gain / max(map(abs, samples))
                for i in range(count):
                    envelope = min(1, i / 32, (count - i - 1) / (rate * 0.04))
                    mix[i + offset] += samples[i] * scale * envelope
            cues.append((name, kit.dse_encode_adpcm(audio.normalise(mix, peak=28500)), rate, volume))
    return cues


CLOCK = (
    ("step", 0.21, 82, 0.07, [("1350", 11, 1, 1, 0)]),
    ("tick", 0.14, 81, 0.06, [("077", 254, 1.65, 0.25, 0), ("015", 51, 1.84, 1, 0)]),
    ("tock", 0.18, 75, 0.08, [("077", 254, 1.1, 0.36, 0), ("015", 51, 1.46, 1, 0)]),
    ("stop", 1.05, 112, 0.2, [("077", 257, 1, 1, 0)]),
    ("suspend", 2.44, 80, 0.32, [("077", 259, 0.94, 1, 0)]),
    ("resume", 0.81, 100, 0.19, [("077", 258, 1, 1, 0)]),
    ("chime", 0.9, 93, 0.28, [("015", 51, 0.7, 1, 0), ("1640", 12, 1.14, 0.29, 0.07)]),
    ("pass", 0.53, 106, 0.19, [("077", 253, 1.18, 1, 0), ("4220", 5, 1.15, 0.7, 0.02)]),
    ("skip", 0.59, 110, 0.23, [("077", 258, 1.22, 1, 0), ("1640", 12, 1.43, 0.61, 0.012)]),
    ("echo", 0.84, 82, 0.2, [("077", 256, 0.95, 1, 0)]),
    ("return", 0.82, 102, 0.32, [("077", 257, 1.33, 0.74, 0), ("4120", 3, 1.19, 0.87, 0.05)]),
    ("touch", 0.29, 94, 0.1, [("1350", 12, 1, 1, 0)]),
)


BRAIN_BANK = "3D_9630"
BRAIN = (
    ("set", 0.26, 77, 0.09, [("4270", 11, 1.17, 1, 0)]),
    (
        "head",
        0.44,
        117,
        0.17,
        [("065", 288, 0.93, 1, 0), ("1490", 5, 0.72, 0.88, 0.012), ("2330", 6, 1.1, 0.4, 0.034)],
    ),
    ("orb", 1.14, 83, 0.38, [("034", 338, 0.57, 0.65, 0.06), ("0450", 0, 0.98, 0.75, 0)]),
    ("pulse", 0.48, 88, 0.19, [("1490", 10, 0.64, 1, 0), ("1490", 5, 0.69, 0.64, 0.158)]),
    ("wings", 0.55, 93, 0.18, [("4070", 3, 0.94, 0.84, 0), ("1640", 11, 1.16, 0.62, 0.045)]),
    ("halo", 0.65, 78, 0.2, [("034", 338, 0.82, 1, 0), ("1640", 4, 1.2, 0.32, 0.01)]),
    ("lift", 0.58, 91, 0.24, [("4020", 1, 1, 1, 0), ("4070", 3, 1.14, 0.58, 0.048)]),
    ("whip", 0.31, 96, 0.09, [("4220", 5, 1.26, 1, 0), ("2330", 6, 1.1, 0.61, 0.14)]),
    (
        "crush",
        0.37,
        123,
        0.22,
        [("0950", 4, 0.93, 1, 0), ("1350", 16, 0.78, 0.89, 0.014), ("2610", 4, 1, 0.75, 0.019)],
    ),
    ("fracture", 0.43, 89, 0.23, [("3460", 3, 1.17, 1, 0), ("3460", 6, 1.42, 0.8, 0.04)]),
    (
        "release",
        0.68,
        116,
        0.36,
        [("0950", 5, 1.21, 1, 0), ("3550", 7, 1.03, 0.96, 0.014), ("4050", 1, 0.72, 0.59, 0.026)],
    ),
    ("stretch", 0.41, 127, 0.04, [("1490", 10, 0.49, 1, 0), ("3510", 6, 0.48, 0.68, 0.023)]),
    ("strain", 1.08, 86, 0.19, [("1490", 10, 0.74, 1, 0), ("3510", 6, 0.75, 0.42, 0.065)]),
    ("rush", 1.15, 89, 0.26, [("111", 200, 1.79, 1, 0), ("4220", 5, 0.77, 0.58, 0.05)]),
    ("pass", 0.59, 102, 0.34, [("4070", 3, 0.85, 1, 0), ("2610", 4, 1.52, 0.67, 0.05)]),
    ("step", 0.17, 86, 0.05, [("4050", 8, 1.46, 1, 0)]),
    ("scuff", 0.14, 81, 0.06, [("4270", 11, 1.47, 0.52, 0), ("0450", 4, 2.3, 0.85, 0)]),
    ("bound", 0.21, 101, 0.08, [("2680", 3, 1.3, 0.9, 0), ("4050", 8, 1.13, 0.42, 0.035)]),
    ("tread", 0.19, 103, 0.06, [("4050", 1, 1.23, 1, 0)]),
    ("plant", 0.33, 114, 0.12, [("2680", 5, 1.14, 1, 0), ("4050", 8, 0.9, 1, 0.025)]),
    ("focus", 0.24, 67, 0.06, [("1640", 4, 1.46, 1, 0)]),
    ("spark", 0.36, 72, 0.15, [("1490", 10, 1.62, 1, 0)]),
    ("feather", 0.39, 88, 0.13, [("0450", 4, 1.56, 0.67, 0), ("4070", 3, 1.43, 0.75, 0.046)]),
    ("tension", 0.38, 91, 0.10, [("3510", 6, 0.87, 0.9, 0), ("1490", 10, 0.67, 1, 0.04)]),
    ("snap", 0.22, 94, 0.09, [("4050", 1, 1.17, 0.6, 0), ("3510", 6, 1.22, 1, 0.013)]),
)


def clock_tone(cue):
    name, data, rate, volume = cue
    pcm = kit.dse_decode_adpcm(data)
    bell = name == "chime"
    attack = 0.019 if bell else 0.006
    noise = [v * exp(-i / (rate * attack)) for i, v in enumerate(pcm)]
    pitch = {"tick": 2230, "tock": 1430, "chime": 1120}[name]
    decay = exp(-1 / (rate * (0.29 if bell else 0.022)))
    blend = kit.scale3(noise, 0.11 if bell else 0.5)
    for ratio, level in ((1, 1), (1.53, 0.48), (2.28, 0.34), (3.12, 0.23)):
        pole = 2 * decay * cos(tau * pitch * ratio / rate)
        resonant = []
        prev = now = 0
        for sample in noise:
            prev, now = now, sample + pole * now - decay * decay * prev
            resonant.append(now)
        gain = level * max(map(abs, noise)) / max(map(abs, resonant))
        blend = [a + gain * b for a, b in zip(blend, resonant, strict=True)]
    return name, kit.dse_encode_adpcm(audio.normalise(blend, peak=21900)), rate, volume


def tendon(cue):
    name, data, rate, volume = cue
    samples = kit.dse_decode_adpcm(data)
    length = len(samples)
    stretch = name in ("stretch", "tension")
    snap = name in ("release", "snap")
    tension = audio.lowpass(samples, rate, 1800)
    bands = []
    for ratio, decay in ((1, 0.017), (1.53, 0.009), (2.34, 0.006)):
        last = now = 0
        damping = exp(-1 / (rate * decay))
        layer = []
        for i, value in enumerate(tension):
            t = i / rate
            u = i / length
            if stretch:
                pitch = 97 + 252 * u**1.55 + 14 * sin(tau * (8 * t + 16 * t * t))
                pull = 0.71 + 0.29 * cos(tau * (12 * t + 20 * t * t))
            else:
                pitch = 82 + (251 if snap else 116) * exp(-t * 21)
                pull = exp(-t * (10 if snap else 6))
            pole = 2 * damping * cos(tau * pitch * ratio / rate)
            last, now = now, value + pole * now - damping * damping * last
            layer.append((now - last) * pull * min(1, (1 - u) * 12))
        bands.append(audio.normalise(layer, peak=20000 / ratio))
    dry = 0.08 if stretch else 0.72 if snap else 0.17
    mixed = []
    phase = 0
    for i, (value, *layers) in enumerate(zip(samples, *bands, strict=True)):
        t = i / rate
        u = i / length
        rate_hz = 88 + 138 * u**1.35 if stretch else 86 + 218 * exp(-t * 23)
        phase += tau * (rate_hz + 12 * sin(tau * t * 14)) / rate
        pressure = min(1, t * 85, (1 - u) * 22)
        if stretch:
            pressure *= (0.55 + u) * (0.61 + 0.39 * cos(tau * (9 * t + 21 * t * t)))
        else:
            pressure *= exp(-t * (13 if snap else 9))
        rasp = tanh(sum(layers) / 5200)
        pull = sin(phase + 0.86 * rasp) + 0.33 * sin(2.04 * phase + 0.7 * rasp)
        mixed.append(value * dry + pressure * (12500 * pull + 16200 * rasp))
    return name, kit.dse_encode_adpcm(audio.normalise(mixed, peak=28300)), rate, volume


def brain_cue(cue):
    name, data, rate, volume = cue
    if name == "strain":
        samples = kit.dse_decode_adpcm(data)
        phase = 0
        for i, value in enumerate(samples):
            u = i / len(samples)
            phase += tau * (91 + 121 * u**1.6 + 9 * sin(26 * u)) / rate
            wave = sin(phase + 0.65 * sin(phase * 1.9)) + 0.32 * sin(phase * 2.82)
            pressure = min(1, u * 18, (1 - u) * 6) * (0.68 + 0.32 * cos(12 * u + 11 * u * u))
            samples[i] = 0.32 * value + pressure * 18300 * wave
        return name, kit.dse_encode_adpcm(audio.normalise(samples, peak=26400)), rate, volume
    if name in ("stretch", "release", "tension", "snap"):
        return tendon(cue)
    if name not in ("step", "tread", "plant", "focus", "spark"):
        return cue
    samples = kit.dse_decode_adpcm(data)
    for i, value in enumerate(samples):
        t = i / rate
        if name in ("focus", "spark"):
            phase = tau * t * (647 if name == "focus" else 1087)
            bell = sin(phase) + 0.48 * sin(2.63 * phase) + 0.28 * sin(3.86 * phase)
            tone = bell * exp(-15 * t) * min(1, 590 * t)
            dry = 0.06
        else:
            phase = tau * {"step": 498, "tread": 362, "plant": 219}[name] * t
            shell = sin(phase) + 0.59 * sin(1.64 * phase) + 0.4 * sin(2.87 * phase)
            tone = (shell * exp(-96 * t) + 0.74 * sin(phase * 0.36) * exp(-34 * t)) * min(1, 1100 * t)
            dry = 0.63 if name == "plant" else 0.32
        samples[i] = value * dry + 17200 * tone
    return name, kit.dse_encode_adpcm(audio.normalise(samples, peak=28100)), rate, volume


def install():
    directory = DATA / "sound"
    audio.install_bank(directory, METAL_BANK, metal_cues(directory))
    cues = wall_sfx.render_bank(directory, CLOCK, reverb=False)
    cues = [clock_tone(cue) if cue[0] in ("tick", "tock", "chime") else cue for cue in cues]
    audio.install_bank(directory, CLOCK_BANK, cues)
    cues = wall_sfx.render_bank(directory, BRAIN, reverb=False)
    cues = [brain_cue(cue) for cue in cues]
    audio.install_bank(directory, BRAIN_BANK, cues)
    cues = wall_sfx.render_bank(directory, TRIDENT, reverb=False)
    cues = [sea_resonance(cue) if cue[0] in ("tide", "spout", "prongs") else cue for cue in cues]
    audio.install_bank(directory, TRIDENT_BANK, cues)
