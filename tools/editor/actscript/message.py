"""Message banks (evet.pkb, mcht.pkb) and the message literals of event and match scripts.

A script string "@OFFSET,SIZE" points at SIZE bytes of the file's bank (same code) starting at OFFSET: one main text
entry plus one ruby entry per %NF marker. Bank entries use the string table layout with num 0 and slot 0. In the text
form a message is written inline as @"text" with {base|ruby} for each %NF marker, or @["main", "ruby", ...] when the
markup cannot reproduce the entries exactly.
"""

import json
import re

from .ssd import ENCODING, STRING, canonical_raw

REF = re.compile(rb"@(\d+),(\d+)")
RUBY_MARK = re.compile(r"%([1-9]\d*)F")
MARKUP_BODY = re.compile(r'(?:[^"\\]|\\.)*')
MARKUP_SPECIAL = set('{|}"')
RUBY_BASE_FORBIDDEN = set('{|}"%\\')

# Entry size of a reference string "@o,s" of length L: (L + fit) & ~3 bytes with its header.
FIT_DEFAULT = 8
FIT_FLAGS = {7: "tight", 9: "pad"}
FLAG_FITS = {name: fit for fit, name in FIT_FLAGS.items()}
ZERO_FLAG = "zero"


def bank_entry(text: str) -> bytes:
    raw = canonical_raw(text.encode(ENCODING))
    if STRING.size + len(raw) > 0xFF:
        raise ValueError(f"message line {text!r} is too long (max 251 bytes)")
    return STRING.pack(0, 0, STRING.size + len(raw)) + raw


def message_bytes(entries: list[str]) -> bytes:
    return b"".join(bank_entry(text) for text in entries)


def split_entries(bank: bytes, start: int, end: int) -> list[str] | None:
    """The canonical bank entries filling bank[start:end], or None."""
    entries, off = [], start
    while off < end:
        if off + STRING.size > end:
            return None
        num, slot, size = STRING.unpack_from(bank, off)
        raw = bank[off + STRING.size : off + size]
        text = raw.partition(b"\0")[0]
        if (num, slot) != (0, 0) or off + size > end or raw != canonical_raw(text):
            return None
        entries.append(text.decode(ENCODING))
        off += size
    return entries


def group_messages(entries: list[str]) -> list[list[str]]:
    """Splits unreferenced bank entries into messages: a main text and one entry per %NF marker."""
    messages, index = [], 0
    while index < len(entries):
        count = 1 + len(RUBY_MARK.findall(entries[index]))
        messages.append(entries[index : index + count])
        index += count
    return messages


def ref_raw(ref: bytes, main: str, fit: int, zero: bool) -> bytes:
    """Entry bytes of a reference string; the original compiler left the main text's bytes after the NUL."""
    size = (len(ref) + fit) & ~3
    rest = b"" if zero else canonical_raw(main.encode(ENCODING))[len(ref) + 1 :]
    return (ref + b"\0" + rest + bytes(size))[: size - STRING.size]


def ref_layouts():
    for zero in (False, True):
        for fit in (FIT_DEFAULT, 7, 9):
            yield fit, zero


def to_markup(entries: list[str]) -> str | None:
    """main + rubies as one string with {base|ruby} for each %NF marker, or None if that is not exact."""
    main, rubies = entries[0], entries[1:]
    marks = list(RUBY_MARK.finditer(main))
    if len(marks) != len(rubies) or any(MARKUP_SPECIAL & set(text) for text in entries):
        return None
    out, pos = [], 0
    for mark, ruby in zip(marks, rubies):
        count = int(mark.group(1))
        base = main[mark.end() : mark.end() + count]
        if mark.start() < pos or len(base) != count or RUBY_BASE_FORBIDDEN & set(base) or "\\" in ruby:
            return None
        out += [main[pos : mark.start()], "{", base, "|", ruby, "}"]
        pos = mark.end() + count
    out.append(main[pos:])
    markup = "".join(out)
    if not MARKUP_BODY.fullmatch(markup) or from_markup(markup) != entries:
        return None
    return markup


def from_markup(markup: str) -> list[str]:
    main, rubies, pos = [], [], 0
    while True:
        open_at = markup.find("{", pos)
        if open_at < 0:
            if RUBY_MARK.search(markup, pos):
                raise ValueError("write ruby text as {base|ruby}, not %NF")
            main.append(markup[pos:])
            break
        bar = markup.find("|", open_at)
        close = markup.find("}", open_at)
        if bar < 0 or close < bar or "{" in markup[open_at + 1 : close]:
            raise ValueError("ruby markup must look like {base|ruby}")
        if RUBY_MARK.search(markup, pos, open_at):
            raise ValueError("write ruby text as {base|ruby}, not %NF")
        base, ruby = markup[open_at + 1 : bar], markup[bar + 1 : close]
        if not base or RUBY_BASE_FORBIDDEN & set(base):
            raise ValueError(f"bad ruby base {base!r}")
        main += [markup[pos:open_at], f"%{len(base)}F", base]
        rubies.append(ruby)
        pos = close + 1
    return ["".join(main)] + rubies


def format_message(entries: list[str]) -> str:
    markup = to_markup(entries) if entries else None
    if markup is not None:
        return f'@"{markup}"'
    return "@[" + ", ".join(json.dumps(text, ensure_ascii=False) for text in entries) + "]"


class MessageRef:
    """A message argument before the bank is laid out."""

    __slots__ = ("entries", "fit", "zero")

    def __init__(self, entries: list[str], fit: int = FIT_DEFAULT, zero: bool = False):
        self.entries, self.fit, self.zero = entries, fit, zero


def link(insts, texts: list[tuple[int, list[str]]]):
    """Lays out the bank in string table order and replaces MessageRef arguments with their reference strings.

    texts are bank-only messages, each placed before the instruction index it is paired with."""
    from .ssd import T_STRING, StrEntry

    bank = bytearray()
    pending = sorted(texts, key=lambda item: item[0])
    for index, inst in enumerate(insts):
        while pending and pending[0][0] <= index:
            bank += message_bytes(pending.pop(0)[1])
        for n, (arg_type, value) in enumerate(inst.args):
            if arg_type == T_STRING and isinstance(value, MessageRef):
                data = message_bytes(value.entries)
                ref = f"@{len(bank)},{len(data)}".encode()
                inst.args[n] = (T_STRING, StrEntry(ref_raw(ref, value.entries[0], value.fit, value.zero)))
                bank += data
    for _, entries in pending:
        bank += message_bytes(entries)
    return bytes(bank) if bank or texts else None
