#!/usr/bin/env python3
"""Record a hissatsu in-game with sound: boots build/ie3ogre.jp.nds in the libretro melonDS wrapper (ndscore from
~/Projects/pokeplatinum-tas/tools), enters the New Game match, picks the hissatsu at the list position touched
below (ザ・クレスト in Gouenji's list) and writes an MP4.
Usage: ingame_capture.py OUT.mp4 [--frames 440]"""

import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path.home() / "Projects" / "pokeplatinum-tas" / "tools"))

from ndscore import A, START, UP, Core  # noqa: E402

FPS = 59.8261
SCREEN = 256 * 192 * 4


class OpeningMatchReplay(Core):
    def __init__(self, rom=ROOT / "build/ie3ogre.jp.nds", symbols=ROOT / "build/main.nef.xMAP"):
        super().__init__(str(rom), loglevel=4)
        self.link_map = symbols.read_text(errors="ignore")
        self.random_states = [self.address("gRNGState" + name) for name in "AB"]
        self.seeded = False
        self.elapsed = self.address("sEvenFrames")
        self.match_delay = 0

    def address(self, name):
        match = re.search(r"^\s*([\da-fA-F]{8})\s+\w+\s+\.bss\s+" + re.escape(name) + r"\s", self.link_map, re.M)
        if not match:
            raise RuntimeError(f"Missing {name} in the ROM map")
        return int(match[1], 16)

    def frame(self, keys=0, touch=None):
        super().frame(keys, touch)
        if self.seeded:
            return
        # Random::Init seeds from scanline timing. Replay the recording's draw of the opening teams.
        if all(self.u32(addr + 16) == 2531011 for addr in self.random_states):
            for addr in self.random_states:
                offset = addr - 0x02000000
                self.mv[offset:offset + 8] = (210).to_bytes(8, "little")
            self.seeded = True
        elif self.frame_no == 180:
            raise RuntimeError("Opening match RNG did not initialise")


def play_opening_match(core, shoot=True):
    def taps(n, key=A):
        for _ in range(n):
            core.run(3, key)
            core.run(7)

    def touch(x, y):
        for _ in range(4):
            core.frame(0, (x, y))
        core.run(12)

    def drag(a, b, n=12):
        for i in range(n):
            core.frame(0, tuple(int(p + (q - p) * i / (n - 1)) for p, q in zip(a, b)))
        core.run(3)

    # Title, New Game and the opening match, up to the shooter on the ball.
    core.run(180); touch(124, 106); core.run(811); taps(1, START); core.run(130); touch(100, 100); core.run(240)
    touch(120, 94); core.run(100)
    if isinstance(core, OpeningMatchReplay):
        # Title loading can consume an extra RNG tick. Restore the recorded states before team selection.
        for addr, state in zip(core.random_states, (0xAB3900AB8B324951, 0x6934F780936E982F)):
            offset = addr - 0x02000000
            core.mv[offset:offset + 8] = state.to_bytes(8, "little")
    touch(120, 100); core.run(65); touch(120, 100); core.run(40); touch(32, 64)
    touch(73, 173); core.run(315); taps(80)
    touch(203, 176); core.run(100); touch(127, 55); touch(228, 180); core.run(70); touch(63, 176); core.run(23)
    # Sample the drag on the same half of the two-refresh match update after loading.
    if isinstance(core, OpeningMatchReplay) and core.u32(core.elapsed) == 0:
        core.match_delay = 1
        core.run(1)
    core.run(107)
    touch(199, 93); core.run(28); touch(82, 140); core.run(33); drag((191, 92), (168, 5), 18); core.run(16)
    if not shoot:
        return
    # Shoot, open the hissatsu list and choose the move.
    core.run(1); touch(190, 33); core.run(41); core.run(19, UP); touch(95, 14); core.run(85)
    touch(127, 176); core.run(60); touch(194, 173); core.run(98)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("out", type=Path)
    parser.add_argument("--frames", type=int, default=440)
    args = parser.parse_args()
    core = OpeningMatchReplay()

    play_opening_match(core)
    core.capture_audio(True)
    core.audio()
    with tempfile.TemporaryDirectory() as temp:
        video, audio = Path(temp) / "video.bgra", Path(temp) / "audio.pcm"
        with video.open("wb") as v, audio.open("wb") as a:
            for _ in range(args.frames):
                v.write(core.video()[SCREEN:])
                core.run(1)
                a.write(core.audio())
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "256x192",
                        "-r", str(FPS), "-i", str(video), "-f", "s16le", "-ar", "48000", "-ac", "2", "-i", str(audio),
                        "-t", f"{args.frames / FPS:.3f}", "-vf", "scale=768:576:flags=neighbor", "-c:v", "libx264",
                        "-pix_fmt", "yuv420p", "-crf", "15", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                        str(args.out)], check=True)
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
