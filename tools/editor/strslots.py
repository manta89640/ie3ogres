class StrTable:
    """An aligned .STR table: entries are laid out back to back and referenced by slot (offset / align)."""

    def __init__(self, doc):
        self.align = doc["align"]
        self.encoding = doc["encoding"]
        self.by_slot = {e["slot"]: e["text"] for e in doc["entries"]}

    def text(self, slot: int) -> str:
        return self.by_slot[slot]

    def slot_count(self, text: str) -> int:
        size = len(text.encode(self.encoding)) + 1
        return (size + self.align - 1) // self.align

    def build(self, texts: list[str]) -> tuple[dict, list[int]]:
        entries, slots, slot = [], [], 0
        for text in texts:
            entries.append({"slot": slot, "text": text})
            slots.append(slot)
            slot += self.slot_count(text)
        return {"align": self.align, "encoding": self.encoding, "entries": entries}, slots
