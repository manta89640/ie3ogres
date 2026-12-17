"""HTTP endpoints of the act script editor, mounted by serve.py under /api/act/."""

from . import opcodes, text
from .store import Store, check, flat_view


def compile_text(source: str) -> dict:
    try:
        tree = text.parse_text(source)
        insts = text.insts_from_tree(tree)
        check(source)
    except text.ScriptSyntaxError as error:
        return {"errors": [{"line": error.line, "message": str(error)}]}
    except (ValueError, KeyError, TypeError, OverflowError) as error:
        return {"errors": [{"line": 0, "message": str(error)}]}
    return {"tree": tree, "flat": flat_view(insts), "errors": []}


def format_tree(tree: list) -> dict:
    source = text.format_tree(tree)
    result = compile_text(source)
    result["text"] = source
    return result


def handle_get(path: str, query: dict):
    store = Store()
    if path == "list":
        return {"codes": store.codes(), "free": store.free_code()}
    if path == "script":
        return store.load(int(query["code"]))
    if path == "opcodes":
        return opcodes.catalog()
    raise KeyError(f"unknown endpoint {path}")


def handle_post(path: str, body: dict):
    store = Store()
    if path == "compile":
        return compile_text(body["text"])
    if path == "format":
        return format_tree(body["tree"])
    if path in ("save", "create"):
        result = compile_text(body["text"])
        if result["errors"]:
            return result
        code = int(body["code"])
        result["written"] = store.save(code, body["text"]) if path == "save" else store.create(code, body["text"])
        return result
    raise KeyError(f"unknown endpoint {path}")
