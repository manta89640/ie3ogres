"""Layered stone impacts and shot blocks for The Garrison and Castle Wall."""

import math
from functools import lru_cache

import hissatsu_kit as kit
import twin_raion_art as audio

RATE = 22050


def render_bank(sound_dir, specs, *, rates=None, peaks=None, reverb=True):
    entries = audio._bank_entries(sound_dir)
    rates = rates or {}
    peaks = peaks or {}
    cues = []
    with (sound_dir / "sound.pkb").open("rb") as archive:
        @lru_cache(None)
        def wave(bank, sample, speed, rate):
            return audio.ie3_wave(archive, entries, bank, sample, rate, speed)

        for name, seconds, velocity, fade, layers in specs:
            rate = rates.get(name, RATE)
            length = round(seconds * rate)
            dry = [0.0] * length
            for bank, sample, speed, gain, delay in layers:
                source = wave(bank, sample, speed, rate)
                start = round(delay * rate)
                count = min(len(source), length - start)
                release = min(count // 3, round(0.16 * rate))
                for i in range(count):
                    attack = min(1.0, i / (0.002 * rate))
                    decay = min(1.0, (count - 1 - i) / release)
                    dry[start + i] += source[i] * gain * attack * decay

            room = audio.reverb(dry, rate, seconds * 1.35, 0.38, tail=0) if reverb else dry
            for i in range(length - round(fade * rate), length):
                remaining = (length - 1 - i) / (fade * rate)
                room[i] *= 0.5 - 0.5 * math.cos(math.pi * remaining)
            pcm = audio.normalise(room, peak=peaks.get(name, 28500))
            cues.append((name, kit.dse_encode_adpcm(pcm), rate, velocity))
    return cues


def install_bank(bank, specs, *, rates=None, peaks=None, reverb=True):
    directory = kit.DATA / "sound"
    audio.install_bank(directory, bank, render_bank(directory, specs, rates=rates, peaks=peaks, reverb=reverb), tune_to_rate=bool(rates))


def shot_impact(seconds):
    return ("shot", seconds, 127, 0.56, [
        ("2680", 11, 0.91, 1.25, 0),
        ("2680", 5, 1.08, 0.80, 0.012),
        ("2680", 12, 0.92, 0.78, 0.024),
        ("2560", 7, 0.88, 0.73, 0.12),
        ("006", 54, 1.08, 0.54, 0.38),
    ])
