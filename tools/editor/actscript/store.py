"""The act script sources in files/data_iz/script/act: listing, reading, saving and creating scripts."""

from pathlib import Path

from . import opcodes, ssd, text
from .build import file_name, read_manifest, write_manifest

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "files" / "data_iz"
ACT_DIR = DATA / "script" / "act"
HISSATSU_CODES = range(100000, 110000)
ASSET_DIRS = [("cmr", DATA / "model" / "pac" / "cmr"), ("eff", DATA / "effect3d" / "eff"),
              ("bal", DATA / "model" / "pac" / "bal_pac"), ("pcm", DATA / "model" / "char" / "pcm")]


class Store:
    def __init__(self, act_dir: Path = ACT_DIR):
        self.dir = act_dir

    @property
    def manifest_path(self) -> Path:
        return self.dir / "pack.json"

    def manifest(self) -> dict:
        return read_manifest(self.manifest_path)

    def codes(self) -> list[int]:
        return [entry["code"] for entry in self.manifest()["entries"]]

    def path(self, code: int) -> Path:
        for entry in self.manifest()["entries"]:
            if entry["code"] == code:
                return self.dir / entry["file"]
        raise KeyError(f"no act script {code}")

    def source(self, code: int) -> str:
        return self.path(code).read_text(encoding="utf-8")

    def load(self, code: int) -> dict:
        source = self.source(code)
        tree = text.parse_text(source)
        return {"code": code, "text": source, "tree": tree, "flat": flat_view(text.insts_from_tree(tree))}

    def save(self, code: int, source: str) -> list[str]:
        check(source)
        path = self.path(code)
        if path.read_text(encoding="utf-8") == source:
            return []
        path.write_text(source, encoding="utf-8")
        return [str(path.relative_to(ROOT))]

    def create(self, code: int, source: str) -> list[str]:
        check(source)
        manifest = self.manifest()
        if any(entry["code"] == code for entry in manifest["entries"]):
            raise ValueError(f"act script {code} already exists")
        if not 0 < code <= 0xFFFFFFFF:
            raise ValueError("act code out of range")
        path = self.dir / file_name(code)
        path.write_text(source, encoding="utf-8")
        manifest["entries"] = sorted(manifest["entries"] + [{"code": code, "file": path.name}], key=lambda e: e["code"])
        write_manifest(self.manifest_path, manifest)
        return [str(path.relative_to(ROOT)), str(self.manifest_path.relative_to(ROOT))]

    def free_code(self) -> int:
        """First hissatsu family (code ending in 0) with no script and no camera/effect/ball/motion archives."""
        used = {code // 10 for code in self.codes()}
        for prefix, directory in ASSET_DIRS:
            for pac in directory.glob(f"{prefix}1{'?' * 7}.pac"):
                digits = pac.stem[len(prefix):]
                used.add(int(digits[:-2]) // 10)
        for code in HISSATSU_CODES[::10]:
            if code // 10 not in used:
                return code
        raise ValueError("no free hissatsu act code")


def check(source: str) -> bytes:
    data = ssd.serialize(text.insts_from_tree(text.parse_text(source)))
    ssd.parse(data)
    return data


def flat_view(insts: list[ssd.Inst]) -> list[dict]:
    return [{"num": n, "op": inst.op, "name": opcodes.mnemonic(inst.op), "wait": inst.wait,
             "types": [t for t, _ in inst.args], "args": [v for _, v in inst.args]}
            for n, inst in enumerate(insts, 1)]
