"""Wheel squeal, latch and steam whistle for the reversing siding."""

from math import exp, sin, tau
from random import Random

import hissatsu_kit as kit
import twin_raion_art as audio
from field_sfx import metal_cues
from wall_sfx import RATE

BANK = "3D_9570"
HARDWARE = ("clatter", "ratchet", "steel", "lock", "clash", "launch", "blast")
SOUNDS = tuple((name,) for name in (*HARDWARE, "brake", "bell", "whistle"))


def samples():
    metal = {cue[0]: cue for cue in metal_cues(kit.DATA / "sound")}
    cues = [metal[name] for name in HARDWARE]
    rng = Random(9570)

    def render(name, duration, volume, synth):
        pcm = []
        noise = 0
        for i in range(round(duration * RATE)):
            t = i / RATE
            noise = 0.67 * noise + 0.33 * rng.uniform(-1, 1)
            envelope = min(1, 160 * t, (duration - t) * 12)
            pcm.append(envelope * synth(t, noise))
        cues.append((name, kit.dse_encode_adpcm(audio.normalise(pcm, peak=27800)), RATE, volume))

    def brake(t, air):
        wheel = tau * (1530 * t - 935 * t * t + 0.28 * sin(54 * t) + 0.014 * sin(673 * t))
        return (air * 1.9 + 0.34 * sin(wheel) + 0.16 * sin(wheel * 1.027)) * min(1, t * 22) * exp(-1.7 * t)

    def bell(t, air):
        return air * exp(-70 * t) + sum(
            sin(tau * hz * t) * exp(-decay * t) for hz, decay in ((1090, 6), (1737, 9), (2511, 15), (3980, 28))
        )

    def whistle(t, air):
        steam = tau * (340 * t - 1.7 * (1 - exp(-38 * t)) + 0.27 * sin(20 * t) - 27 * max(0, t - 0.43) ** 2)
        valve = kit.smooth(t * 7) * kit.smooth((0.91 - t) * 3)
        return air * (0.76 + 0.28 * sin(38 * t)) + valve * (
            0.59 * sin(steam) + 0.49 * sin(steam * 1.041) + 0.19 * sin(steam * 2.03) + 0.13 * sin(steam * 3.06)
        )

    render("brake", 0.58, 88, brake)
    render("bell", 0.67, 93, bell)
    render("whistle", 1.02, 96, whistle)
    assert [cue[0] for cue in cues] == [name for (name,) in SOUNDS]
    return cues


def install():
    audio.install_bank(kit.DATA / "sound", BANK, samples())
