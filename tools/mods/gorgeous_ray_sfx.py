"""Build Gorgeous Ray's impacts from Hyakuretsu Shot's 3D_013 effect samples."""

from math import cos, pi

import hissatsu_kit as kit
import twin_raion_art as audio

BANK = "3D_9580"
RATE = 22050
VIDEO_LEAD = 3 / 59.8261
BURSTS = ("drive", "snap", "thump", "crack", "windup")
SOUNDS = ("implosion", *BURSTS, "strike", "release", "flight", "pass")


def samples():
    directory = kit.DATA / "sound"
    entries = audio._bank_entries(directory)
    cues = []

    with (directory / "sound.pkb").open("rb") as archive:

        def wave(sample, speed=1, bank="013"):
            return audio.ie3_wave(archive, entries, bank, sample, RATE, speed)

        def mix(name, seconds, volume, *layers, attack=0.001, fade=0.05, lead=VIDEO_LEAD):
            length = round(RATE * seconds)
            signal = audio.mix(length, *((s, gain, round(delay * RATE)) for s, gain, delay in layers))
            for i in range(length):
                envelope = min(1, i / (attack * RATE), (length - i - 1) / (fade * RATE))
                signal[i] *= 0.5 - 0.5 * cos(pi * envelope)
            pcm = [0] * round(lead * RATE) + audio.normalise(signal, peak=29300)
            cues.append((name, kit.dse_encode_adpcm(pcm), RATE, volume))

        swell = wave(51, 0.97)
        mix(
            "implosion",
            0.91,
            93,
            (swell[::-1], 1, 0),
            (audio.lowpass(wave(6, 0.75, "3450")[::-1], RATE, 630), 0.66, 0.04),
            attack=0.44,
            fade=0.08,
            lead=0,
        )
        # Cue 355 plays the whole flurry as five successive recordings.
        for sample, name in enumerate(BURSTS, 52):
            rate = 32728
            source = audio.ie3_wave(archive, entries, "013", sample, rate)
            pcm = [0] * round(VIDEO_LEAD * rate) + list(map(round, source))
            cues.append((name, kit.dse_encode_adpcm(pcm), rate, 116 if sample == 52 else 110))
        mix(
            "strike",
            0.36,
            127,
            (wave(57), 1, 0),
            (wave(58, 0.76), 0.56, 0.012),
            (audio.lowpass(wave(52, 0.71), RATE, 300), 0.72, 0.005),
            fade=0.16,
        )
        mix(
            "release",
            0.97,
            127,
            (wave(58), 1, 0),
            (wave(11, 0.80, "2680"), 0.75, 0.008),
            (wave(2, 0.86, "4050"), 0.67, 0.035),
            fade=0.37,
        )
        mix(
            "flight",
            1.53,
            95,
            (wave(6, 0.81, "4020"), 1, 0),
            (wave(53, 0.96, "014"), 0.65, 0.16),
            attack=0.09,
            fade=0.4,
        )
        mix("pass", 0.71, 113, (wave(4, 1.08, "4020"), 1, 0), (wave(5, 0.89, "4220"), 0.67, 0.05), fade=0.24)
    assert tuple(c[0] for c in cues) == SOUNDS
    return cues


def install():
    audio.install_bank(kit.DATA / "sound", BANK, samples(), tune_to_rate=True)
