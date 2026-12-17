"""Act script opcode names, argument signatures and notes (docs/fork/act-script.md)."""

OPCODES: dict[int, dict] = {}
_BY_NAME: dict[str, int] = {}


def mnemonic(op: int) -> str:
    entry = OPCODES.get(op)
    return entry["name"] if entry else f"op_{op:04x}"


def opcode_of(name: str) -> int | None:
    if name in _BY_NAME:
        return _BY_NAME[name]
    if name.startswith("op_") and len(name) == 7:
        try:
            return int(name[3:], 16)
        except ValueError:
            return None
    return None
