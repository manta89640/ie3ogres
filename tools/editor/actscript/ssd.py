"""SSD script files (CSceneScriptData V3, magic "SSD\\0") as a flat instruction list, and back, byte for byte."""

import struct

MAGIC = b"SSD\0"
VERSION = 0x00030001
HEADER = struct.Struct("<4sIIhhIIII")
RECORD = struct.Struct("<HhHBB")
STRING = struct.Struct("<hBB")

T_INT, T_FIXED, T_STRING, T_EXPR, T_VAR, T_PTR = 1, 2, 3, 4, 5, 6
VAR_GLOBAL = 0x10000
VAR_FILE = 0x20000
FX_ONE = 4096
ENCODING = "cp932"


class StrEntry:
    """A string table entry kept byte for byte: the bytes after its 4-byte header (text, NUL, padding)."""

    __slots__ = ("raw",)

    def __init__(self, raw: bytes):
        self.raw = bytes(raw)

    @property
    def text(self) -> str:
        return self.raw.split(b"\0", 1)[0].decode(ENCODING)

    def __eq__(self, other):
        return isinstance(other, StrEntry) and self.raw == other.raw

    def __repr__(self):
        return f"StrEntry({self.raw!r})"


class Inst:
    """One instruction; args are (type, value) with strings as text and EXPR values as instruction numbers."""

    __slots__ = ("op", "wait", "args")

    def __init__(self, op: int, wait: int, args):
        self.op, self.wait, self.args = op, wait, list(args)

    def __eq__(self, other):
        return (self.op, self.wait, self.args) == (other.op, other.wait, other.args)

    def __repr__(self):
        return f"Inst(0x{self.op:04X}, {self.wait}, {self.args})"


def type_words(argc: int) -> int:
    return (argc + 7) // 8


def string_entry_size(text: bytes) -> int:
    return (STRING.size + len(text) + 1 + 4) & ~3


def canonical_raw(text: bytes) -> bytes:
    return text + bytes(string_entry_size(text) - STRING.size - len(text))


def entry_bytes(value) -> bytes:
    """The bytes after the header of the entry a string argument (str or StrEntry) is stored in."""
    raw = value.raw if isinstance(value, StrEntry) else canonical_raw(value.encode(ENCODING))
    if STRING.size + len(raw) > 0xFF:
        raise ValueError(f"string {raw.split(bytes(1))[0].decode(ENCODING)!r} is too long for a string entry (max 251 bytes)")
    return raw


def parse(data: bytes, strict: bool = True) -> list[Inst]:
    """String arguments become str when stored canonically, else StrEntry (strict=False) or an error."""
    magic, version, file_size, inst_count, str_count, inst_size, str_size, pad0, pad1 = HEADER.unpack_from(data)
    if magic != MAGIC or version >> 16 != 3:
        raise ValueError("not an SSD v3 file")
    if file_size != len(data) or HEADER.size + inst_size + str_size != file_size or pad0 or pad1:
        raise ValueError("SSD header sizes do not match the file")

    insts, string_slots, off = [], [], HEADER.size
    for index in range(inst_count):
        num, size, op, argc, wait = RECORD.unpack_from(data, off)
        words = type_words(argc)
        if num != index + 1 or size != RECORD.size + 4 * (words + argc):
            raise ValueError(f"instruction {index + 1}: unexpected number or size")
        type_bits = struct.unpack_from(f"<{words}I", data, off + RECORD.size)
        values = struct.unpack_from(f"<{argc}i", data, off + RECORD.size + 4 * words)
        args = []
        for n, value in enumerate(values):
            arg_type = (type_bits[n // 8] >> ((n & 7) * 4)) & 0xF
            if arg_type == T_STRING:
                string_slots.append((num, words + n, len(string_slots), value))
            args.append((arg_type, value))
        used = argc - 8 * (words - 1)
        if words and used < 8 and type_bits[-1] >> (4 * used):
            raise ValueError(f"instruction {num}: stray type bits")
        insts.append(Inst(op, wait, args))
        off += size

    if off != HEADER.size + inst_size:
        raise ValueError("instruction records do not fill the instruction table")
    if len(string_slots) != str_count:
        raise ValueError("string count does not match the string arguments")
    for num, slot, index, value in string_slots:
        entry_num, entry_slot, size = STRING.unpack_from(data, off)
        raw = data[off + STRING.size : off + size]
        if (entry_num, entry_slot) != (num, slot) or value != index or size < STRING.size:
            raise ValueError(f"instruction {num}: string entry out of order")
        text = raw.partition(b"\0")[0]
        if raw == canonical_raw(text):
            string = text.decode(ENCODING)
        elif strict:
            raise ValueError(f"instruction {num}: non-canonical string entry")
        else:
            string = StrEntry(raw)
        inst = insts[num - 1]
        inst.args[slot - type_words(len(inst.args))] = (T_STRING, string)
        off += size
    if off != len(data):
        raise ValueError("data after the string table")
    return insts


def serialize(insts: list[Inst]) -> bytes:
    records, strings = bytearray(), bytearray()
    string_count = 0
    for index, inst in enumerate(insts):
        num, argc = index + 1, len(inst.args)
        words = type_words(argc)
        type_bits = [0] * words
        values = []
        for n, (arg_type, value) in enumerate(inst.args):
            type_bits[n // 8] |= arg_type << ((n & 7) * 4)
            if arg_type == T_STRING:
                raw = entry_bytes(value)
                strings += STRING.pack(num, words + n, STRING.size + len(raw)) + raw
                value = string_count
                string_count += 1
            values.append(value)
        records += RECORD.pack(num, RECORD.size + 4 * (words + argc), inst.op, argc, inst.wait)
        records += struct.pack(f"<{words}I{argc}i", *type_bits, *values)
    file_size = HEADER.size + len(records) + len(strings)
    header = HEADER.pack(MAGIC, VERSION, file_size, len(insts), string_count, len(records), len(strings), 0, 0)
    return header + bytes(records) + bytes(strings)
