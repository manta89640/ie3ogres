#!/usr/bin/env python3
"""Test & record any hissatsu (including variants, custom acts, player sets, and stadiums)
using the in-game Hissatsu Debug Menu via headless melonDS (ndscore).

Examples:
  # Record Grand Fire (cmd 259) with default players on stadium 3:
  .venv/bin/python tools/mods/test_hissatsu_debug.py out.mp4 --cmd 259

  # Record a shoot-block variant with custom players & stadium + PNG snapshots:
  .venv/bin/python tools/mods/test_hissatsu_debug.py out.mp4 --cmd 466 --variant 1 --outcome 1 \\
      --caster 10 --partner1 3 --partner2 5 --defender 1 --stadium 23 --snaps /tmp/snaps

  # Record a raw act script directly (e.g. a newly added act not yet wired to command.json):
  .venv/bin/python tools/mods/test_hissatsu_debug.py out.mp4 --act 109989 --outcome 1 --stadium 10

  # Record a keeper move at evolution tier 3 (e.g. Shin God Hand, catch outcome):
  .venv/bin/python tools/mods/test_hissatsu_debug.py out.mp4 --cmd 162 --grade 3 --outcome 2 --caster 3
"""

import argparse
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path.home() / "Projects" / "pokeplatinum-tas" / "tools"))

from ndscore import L, R, SEL, START, Core  # noqa: E402

FPS = 59.8261
SCREEN = 256 * 192 * 4
MAGIC = 0x47424448  # "HDBG"


def find_debug_config(core):
    data = bytes(core.mv[:0x200000])
    idx = data.find(struct.pack("<II", MAGIC, 1))
    if idx < 0:
        raise RuntimeError(
            "gHissatsuDebugConfig ('HDBG') not found in RAM. "
            "Ensure ENABLE_HISSATSU_DEBUG is enabled in include/HissatsuDebugConfig.hpp and rebuild."
        )
    return idx


def read_status(core, off):
    # Returns (lastActCode, statusCode)
    return struct.unpack_from("<ii", core.mv, off + 48)


def set_shirt_numbers(core, numbers, players):
    import re

    link_map = (ROOT / "build" / "main.nef.xMAP").read_text(errors="ignore")
    address = re.search(r"^\s*([0-9A-Fa-f]{8})\s+\w+\s+\.bss\s+gActiveUnitMan\b", link_map, re.M)
    if not address:
        raise ValueError("Missing gActiveUnitMan in the ROM map")

    def pointer(offset):
        target, = struct.unpack_from("<I", core.mv, offset)
        if not 0x02000000 <= target < 0x02400000:
            raise ValueError("No active player for shirt number")
        return target - 0x02000000

    manager = pointer(int(address.group(1), 16) - 0x02000000)
    units = pointer(manager + 8)
    for slot, player, number in zip((0, 1, 2, 11), players, numbers, strict=True):
        if not player or not number:
            continue
        unit = pointer(units + 4 * slot)
        unit_id, = struct.unpack_from("<H", core.mv, unit + 0x4E)
        if unit_id & 0xFFF != player or not 1 <= number <= 20:
            raise ValueError(f"Invalid shirt assignment {player} / {number} for unit {unit_id}")
        core.mv[unit + 0x96] = number


def open_debug_menu(core):
    def touch(x, y):
        for _ in range(4):
            core.frame(0, (x, y))
        core.run(12)

    # Boot past logos & opening to Main Menu
    core.run(180)
    touch(124, 106)
    core.run(811)
    core.run(3, START)
    core.run(130)
    touch(100, 100)
    core.run(90)

    off = find_debug_config(core)

    # Open Hissatsu Debug Menu (L + R + SELECT)
    core.run(5, L | R | SEL)
    core.run(70)
    return off


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("out", type=Path, help="output .mp4 path (or .png for single snapshot if --frames 0)")
    p.add_argument("--rom", type=Path, default=ROOT / "build" / "ie3ogre.jp.nds")
    p.add_argument("--cmd", type=int, default=259, help="command.json ID (0..511)")
    p.add_argument("--act", type=int, default=0, help="raw act code override (0 = derive from --cmd + --variant)")
    p.add_argument("--variant", type=int, default=0, help="0=base, 1=alt(actCodeAlt), 2..10=base+1..+9")
    p.add_argument("--outcome", type=int, default=0, choices=[0, 1, 2],
                   help="0=Goal/AtkWin/None, 1=Punch/DefWin/SB, 2=Catch/DefWin/SC")
    p.add_argument("--grade", type=int, default=0, choices=[0, 1, 2, 3, 4], help="evolution tier 0..4")
    p.add_argument("--side", type=int, default=1, choices=[1, 2], help="1=Home, 2=Away")
    p.add_argument("--caster", type=int, default=10, help="L1 caster unitNo (default 10 = Gouenji)")
    p.add_argument("--partner1", type=int, default=30, help="L2 partner 1 unitNo (default 30 = Kidou)")
    p.add_argument("--partner2", type=int, default=1, help="L3 partner 2 unitNo (default 1 = Endou)")
    p.add_argument("--defender", type=int, default=1, help="DF/GK unitNo (default 1 = Endou)")
    p.add_argument("--home-wear", type=int, default=481, help="home team uniform wearNo")
    p.add_argument("--away-wear", type=int, default=5, help="away team uniform wearNo")
    p.add_argument("--stadium", type=int, default=3, help="stadium fieldId (3..154)")
    p.add_argument("--max-frames", type=int, default=900, help="maximum frames to record before stopping")
    p.add_argument("--tail-frames", type=int, default=120, help="frames to record after the cutscene ends")
    p.add_argument("--both-screens", action="store_true", help="record both top (debug info) and bottom (3D) screens")
    p.add_argument("--snaps", type=Path, default=None, help="optional directory to save periodic PNG snapshots")
    p.add_argument("--snap-every", type=int, default=60, help="snapshot interval in frames when --snaps is set")
    p.add_argument("--shirts", type=int, nargs=4, metavar=("CAST", "P1", "P2", "OPP"),
                   help="shirt numbers for this recording, 0 keeps the default")
    args = p.parse_args()
    if args.tail_frames < 0:
        p.error("--tail-frames cannot be negative")

    core = Core(str(args.rom), loglevel=4)

    off = open_debug_menu(core)

    # Poke requested config + autoPlay=1
    struct.pack_into("<iiiiii", core.mv, off + 8,
                     args.cmd, args.act, args.variant, args.outcome, args.grade, args.side)
    struct.pack_into("<HHHHHHHH", core.mv, off + 32,
                     args.caster, args.partner1, args.partner2, args.defender,
                     args.home_wear, args.away_wear, args.stadium, 1)

    # Wait until playback actually begins (statusCode == 2) or fails (statusCode < 0)
    for _ in range(240):
        core.run(1)
        last_act, st = read_status(core, off)
        if st == 2:
            break
        if st < 0:
            raise RuntimeError(f"Act script {last_act} not found (statusCode={st})")
    else:
        raise RuntimeError("Timed out waiting for hissatsu cutscene to start")

    if args.shirts:
        set_shirt_numbers(core, args.shirts, (args.caster, args.partner1, args.partner2, args.defender))

    # Wait a few frames for Event3D init & fade-in before recording
    core.run(6)

    if args.snaps:
        from PIL import Image
        args.snaps.mkdir(parents=True, exist_ok=True)

    core.capture_audio(True)
    core.audio()
    w, h = (256, 384) if args.both_screens else (256, 192)
    scale = "768:1152" if args.both_screens else "768:576"

    recorded = 0
    with tempfile.TemporaryDirectory() as temp:
        video, audio = Path(temp) / "video.bgra", Path(temp) / "audio.pcm"
        with video.open("wb") as v, audio.open("wb") as a:
            for f in range(args.max_frames):
                frame = core.video()
                v.write(frame if args.both_screens else frame[SCREEN:])
                if args.snaps and (f % args.snap_every == 0):
                    Image.frombytes("RGBA", (256, 384), frame, "raw", "BGRA").save(
                        args.snaps / f"frame_{f:04d}.png"
                    )
                core.run(1)
                a.write(core.audio())
                recorded += 1
                _, st = read_status(core, off)
                if f > 30 and st == 0:
                    for _ in range(args.tail_frames):
                        v.write(frame if args.both_screens else frame[SCREEN:])
                        core.run(1)
                        a.write(core.audio())
                        recorded += 1
                    break
        args.out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([
            "ffmpeg", "-loglevel", "error", "-y",
            "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{w}x{h}", "-r", str(FPS), "-i", str(video),
            "-f", "s16le", "-ar", "48000", "-ac", "2", "-i", str(audio),
            "-t", f"{recorded / FPS:.3f}",
            "-vf", f"scale={scale}:flags=neighbor",
            "-af", "pan=stereo|c0=0.5*c0+0.5*c1|c1=0.5*c0+0.5*c1",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "15",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
            str(args.out),
        ], check=True)
    print(f"wrote {args.out} ({recorded} frames, act={last_act})")


if __name__ == "__main__":
    main()
