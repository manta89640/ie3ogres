"""Time and steel cues mixed from the game's effects."""

from math import cos, exp, tau

import hissatsu_kit as kit
import twin_raion_art as audio
import wall_sfx
from hissatsu_kit import DATA

METAL_BANK = "3D_9650"
CLOCK_BANK = "3D_9620"

METAL = (
    ("plant", 0.28, 102, 0.1, [("4050", 8, 0.73, 1, 0), ("2680", 3, 0.76, 0.6, 0.02)]),
    ("ratchet", 0.19, 93, 0.08, [("015", 51, 1.26, 0.54, 0), ("0950", 2, 1.5, 1, 0.034)]),
    ("launch", 0.52, 110, 0.26, [("4220", 5, 1.05, 1, 0), ("0950", 3, 0.87, 0.8, 0.01)]),
    ("steel", 0.81, 110, 0.32, [("010", 52, 1.11, 0.83, 0), ("015", 51, 0.89, 1, 0.012)]),
    ("incoming", 0.56, 89, 0.14, [("064", 291, 1.3, 1, 0)]),
    (
        "clash",
        0.87,
        127,
        0.36,
        [("0950", 4, 0.76, 1, 0), ("010", 52, 0.73, 0.86, 0.015), ("3520", 4, 0.97, 0.65, 0.06)],
    ),
    ("resist", 1.02, 89, 0.26, [("3520", 4, 0.83, 0.68, 0), ("3450", 3, 0.69, 1, 0.09)]),
    ("lock", 0.47, 115, 0.23, [("1350", 16, 0.84, 1, 0), ("015", 51, 1.28, 0.71, 0.035)]),
    ("retract", 0.57, 86, 0.21, [("0950", 3, 1.55, 0.5, 0), ("015", 51, 0.97, 0.73, 0.1)]),
    (
        "clatter",
        0.33,
        89,
        0.14,
        [
            ("1350", 16, 1.22, 0.38, 0),
            ("015", 51, 1.6, 1, 0.013),
            ("015", 51, 1.22, 0.45, 0.106),
            ("010", 52, 1.47, 0.48, 0.139),
        ],
    ),
    ("rupture", 0.85, 118, 0.28, [("2610", 4, 0.87, 1, 0), ("0950", 5, 0.94, 0.79, 0.017)]),
    ("land", 0.55, 100, 0.26, [("4050", 8, 0.53, 0.9, 0), ("2680", 3, 0.62, 1, 0.06)]),
)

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


def install():
    wall_sfx.install_bank(METAL_BANK, METAL, reverb=False)
    directory = DATA / "sound"
    cues = wall_sfx.render_bank(directory, CLOCK, reverb=False)
    cues = [clock_tone(cue) if cue[0] in ("tick", "tock", "chime") else cue for cue in cues]
    audio.install_bank(directory, CLOCK_BANK, cues)
