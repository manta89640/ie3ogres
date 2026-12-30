"""Mix the card riffle, blade, rubber and flyby takes into two continuous keeper sequences."""

import struct
import wave
from functools import cache
from math import tanh
from pathlib import Path

import hissatsu_kit as kit
import twin_raion_art as audio

BANK = "3D_9590"
RATE = 22050
FPS = 59.8261
VIDEO_LEAD = 6  # Screen frames between the bank trigger and the first visible pose in melonDS.


@cache
def samples(name):
    with wave.open(str(Path(__file__).with_name(f"deck_lance_{name}.wav"))) as source:
        assert source.getparams()[:3] == (1, 2, RATE)
        return [s / 32768 for s, in struct.iter_unpack("<h", source.readframes(source.getnframes()))]


def take(start, end, speed=1.0, *, reverse=False, accelerate=0, source="foley"):
    data = samples(source)[round(start * RATE):round(end * RATE)]
    if reverse:
        data.reverse()
    result = []
    length = int((len(data) - 1) / speed)
    for i in range(length):
        pos = i * speed * (1 - accelerate * (1 - i / length))
        lo = int(pos)
        result.append(kit.lerp(data[lo], data[lo + 1], pos - lo))
    return result


def sequence(saved):
    mix = [0.0] * round(RATE * (6.3 if saved else 3.94))

    def add(sound, frame, gain, *, attack=0.002, release=0.045):
        offset = round(RATE * (frame + VIDEO_LEAD) / FPS)
        for i, sample in enumerate(sound):
            if 0 <= offset + i < len(mix):
                envelope = min(1, i / (RATE * attack), (len(sound) - i - 1) / (RATE * release))
                mix[offset + i] += sample * gain * envelope

    # The clip boundaries drop the last half-speed animation key at each camera cut.
    add(take(0, 2.54, 1.45, accelerate=0.31), 3, 0.91, attack=0.48)
    swirl = take(9.06, 9.8, 0.38, reverse=True)
    add(audio.lowpass(swirl, RATE, 900), 0, 0.76, attack=0.4, release=0.32)
    add(take(4.55, 4.871, 0.53), 91, 2.25, release=0.085)
    add(take(2.324, 2.47, 0.61), 137, 0.29)
    add(take(1.05, 1.54, 1.5, source="shimmer"), 141, 2.45, attack=0.08, release=0.17)
    add(take(4.966, 5.39, 1.19), 144, 1.02, attack=0.009, release=0.23)
    if saved:
        add(take(4.54, 6.03), 186, 1.57)
        add(audio.lowpass(take(4.86, 5.09, 0.48), RATE, 830), 203, 1.3)
        add(take(6.867, 7.27, 0.86), 225, 2.6)
        add(take(6.867, 7.4, 0.65), 230, 1.85)
        add(take(9.06, 9.87, 0.79), 295, 0.73)
        add(take(1.79, 2.94, 1.22, reverse=True, source="shimmer"), 296, 8.1, attack=0.2, release=0.12)
        add(take(1.79, 2.44, 1.48, source="shimmer"), 346, 4.2, attack=0.02, release=0.2)
        add(take(4.998, 5.65, 1.57), 349, 0.52, attack=0.012, release=0.21)
    else:
        add(take(9.04, 9.84, 0.61, accelerate=0.12), 190, 3.75, release=0.56)
    room = audio.reverb(mix, RATE, 0.53, 0.19, tail=0)
    return [round(30600 * tanh(1.72 * x)) for x in audio.fade_tail(room, RATE, 0.095)]


def cues():
    return [(name, kit.dse_encode_adpcm(sequence(saved)), RATE, 120)
            for name, saved in (("cleave", True), ("breakthrough", False))]


def install():
    audio.install_bank(kit.DATA / "sound", BANK, cues(), long_notes=True)


if __name__ == "__main__":
    install()
