import json
from pathlib import Path


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump_json(doc) -> str:
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def write_json_if_changed(path: Path, doc) -> bool:
    text = dump_json(doc)
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return False
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)
    return True


def sjis_length(text: str) -> int:
    return len(text.encode("cp932"))


def unencodable_chars(text: str) -> list[str]:
    bad = []
    for ch in text:
        try:
            ch.encode("cp932")
        except UnicodeEncodeError:
            bad.append(ch)
    return bad
