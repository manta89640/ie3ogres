#!/usr/bin/env python3
"""Record any shoot/long-shoot hissatsu in-game with audio via headless melonDS (ndscore).

Uses gActiveUnitMan (0x0209A11C) in RAM to clear enemy defenders aside and place Gouenji cleanly in front of
the opponent's goal on the opening match, guaranteeing 100% deterministic, zero-interruption cutscene capture.

Usage:
  .venv/bin/python tools/mods/record_hissatsu.py OUT.mp4 [--frames 580] [--slot-pos 1]
"""

import argparse
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path.home() / "Projects" / "pokeplatinum-tas" / "tools"))

from ndscore import A, START, UP, Core  # noqa: E402

FPS = 59.8261
SCREEN = 256 * 192 * 4


def find_active_unit_man_addr():
    xmap = ROOT / "build" / "main.nef.xMAP"
    if xmap.exists():
        m = re.search(r"^\s*([0-9A-Fa-f]{8})\s+[0-9A-Fa-f]+\s+\.bss\s+gActiveUnitMan\b", xmap.read_text(errors="ignore"), re.M)
        if m:
            return int(m.group(1), 16)
    return 0x0209A11C

# Shoot Hissatsu menu button coordinates on the bottom screen (2 visible slots at y=173, page-up arrow at 228,152)
SLOT_COORDS = {
    0: (64, 173),
    1: (192, 173),
    2: (64, 173),   # page 2 left (after tapping page-up arrow)
    3: (192, 173),  # page 2 right (after tapping page-up arrow)
}


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("out", type=Path)
    parser.add_argument("--frames", type=int, default=580)
    parser.add_argument("--slot-pos", type=int, default=1, choices=[0, 1, 2, 3],
                        help="position of the move in the 2x2 shoot-hissatsu list (0=TL, 1=TR, 2=BL, 3=BR)")
    parser.add_argument("--debug-snaps", type=Path, default=None, help="optional dir to dump menu screenshots")
    args = parser.parse_args()

    core = Core(str(ROOT / "build" / "ie3ogre.jp.nds"), loglevel=4)

    def r32(a): return struct.unpack_from("<I", core.mv, a - 0x02000000)[0]
    def r16(a): return struct.unpack_from("<H", core.mv, a - 0x02000000)[0]
    def ri32(a): return struct.unpack_from("<i", core.mv, a - 0x02000000)[0]
    def wi32(a, v): struct.pack_into("<i", core.mv, a - 0x02000000, int(v))

    def taps(n, key=A):
        for _ in range(n):
            core.run(3, key)
            core.run(7)

    def touch(x, y):
        for _ in range(4):
            core.frame(0, (x, y))
        core.run(12)

    def snap(name):
        if not args.debug_snaps:
            return
        from PIL import Image
        args.debug_snaps.mkdir(parents=True, exist_ok=True)
        Image.frombytes("RGBA", (256, 384), core.video(), "raw", "BGRA").save(args.debug_snaps / f"{name}.png")

    # Boot Title -> New Game -> Chapter 1 opening 4v4 street battle kickoff
    core.run(180); touch(124, 106); core.run(811); taps(1, START); core.run(130); touch(100, 100); core.run(240)
    touch(120, 94); core.run(100); touch(120, 100); core.run(65); touch(120, 100); core.run(40); touch(32, 64)
    touch(73, 173); core.run(315); taps(80)
    touch(203, 176); core.run(100); touch(127, 55); touch(228, 180); core.run(70); touch(63, 176); core.run(130)

    # Pass back-right to Gouenji and wait until he has full possession of the ball!
    touch(215, 165); core.run(58)

    # Clear enemy outfielders (slots 5..7) to bottom-left corner so nobody ever interrupts the shot!
    um = r32(find_active_unit_man_addr())
    units_ptr = r32(um + 0x04)
    unit_cnt = r16(um + 0x18)
    enemy_gk_xy = (278.0, 49.5)
    gouenji_fp = None
    enemy_outfielders = []
    for i in range(unit_cnt):
        u = units_ptr + i * 0x98
        uno = r16(u + 0x4E)
        fp = r32(u + 0x84)
        if not uno or not (0x02000000 <= fp < 0x02400000):
            continue
        is_enemy = (uno >> 15) == 1
        uid = uno & 0xFFF
        if uid == 10:
            gouenji_fp = fp
        elif is_enemy:
            if i == 4:
                enemy_gk_xy = (ri32(fp) / 4096.0, ri32(fp + 4) / 4096.0)
            else:
                enemy_outfielders.append(fp)

    def banish():
        for fp in enemy_outfielders:
            wi32(fp, int(30.0 * 4096))
            wi32(fp + 4, int(350.0 * 4096))

    # Move Gouenji (now holding the ball!) straight into the penalty box right in front of the goal!
    banish()
    if gouenji_fp:
        wi32(gouenji_fp, int(enemy_gk_xy[0] * 4096))
        wi32(gouenji_fp + 4, int((enemy_gk_xy[1] + 55.0) * 4096))

    for _ in range(30):
        banish()
        core.run(1)
    snap("1_ready_to_shoot")

    # Scroll up slightly if needed and tap dead-center of the goal net (60..128, 12) to trigger Shoot!
    core.run(16, UP)
    snap("2_goal_top")
    touch(90, 14); core.run(65)
    snap("3_shoot_menu")

    # Open Hissatsu list (技 at 127, 176)
    touch(127, 176); core.run(45)
    if args.slot_pos >= 2:
        # Tap the page-scroll chevron above the right move button
        touch(228, 152); core.run(25)
    snap("4_move_list")

    # Select move slot (and wait ~45 frames for the 3D cutscene to start)
    sx, sy = SLOT_COORDS[args.slot_pos]
    touch(sx, sy); core.run(45)
    snap("5_launched")

    core.capture_audio(True)
    core.audio()
    with tempfile.TemporaryDirectory() as temp:
        video, audio = Path(temp) / "video.bgra", Path(temp) / "audio.pcm"
        with video.open("wb") as v, audio.open("wb") as a:
            for _ in range(args.frames):
                v.write(core.video()[SCREEN:])
                core.run(1)
                a.write(core.audio())
        args.out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "256x192",
                        "-r", str(FPS), "-i", str(video), "-f", "s16le", "-ar", "48000", "-ac", "2", "-i", str(audio),
                        "-t", f"{args.frames / FPS:.3f}", "-vf", "scale=768:576:flags=neighbor", "-c:v", "libx264",
                        "-pix_fmt", "yuv420p", "-crf", "15", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                        str(args.out)], check=True)
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
