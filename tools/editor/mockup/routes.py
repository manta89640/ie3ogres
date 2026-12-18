"""HTTP routes for the in-game mockup: decoded fonts and the game's 2D PNGs."""

import json
from http import HTTPStatus
from pathlib import Path

from .nftr import FONT_NAMES, decode_font

DATA_IZ = Path(__file__).resolve().parents[3] / "files" / "data_iz"
ASSET_ROOTS = ("pic2d", "face2d", "obj2d", "map2d")
LOGIC_TABLES = ("status_up", "fmtsm", "wearset", "item", "pintro")


def asset_file(rel):
    path = (DATA_IZ / rel).resolve()
    if path.suffix.lower() != ".png" or not any(path.is_relative_to(DATA_IZ / root) for root in ASSET_ROOTS):
        raise ValueError(f"not a 2D asset: {rel}")
    return path


def asset_listing(rel):
    folder = (DATA_IZ / rel).resolve()
    if not any(folder.is_relative_to(DATA_IZ / root) for root in ASSET_ROOTS):
        raise ValueError(f"not a 2D asset folder: {rel}")
    return sorted(p.name for p in folder.glob("*.png"))


def send(handler, body, content_type, cache=True):
    handler.send_response(HTTPStatus.OK)
    handler.send_header("Content-Type", content_type)
    handler.send_header("Content-Length", str(len(body)))
    handler.send_header("Cache-Control", "max-age=300" if cache else "no-store")
    handler.end_headers()
    handler.wfile.write(body)


def handle_get(handler, path, query):
    """Serve /api/mockup/*; returns False for other paths."""
    if path == "/api/mockup/font":
        send(handler, json.dumps(decode_font(query["name"])).encode("utf-8"), "application/json")
    elif path == "/api/mockup/fonts":
        send(handler, json.dumps(FONT_NAMES).encode("utf-8"), "application/json")
    elif path == "/api/mockup/png":
        send(handler, asset_file(query["path"]).read_bytes(), "image/png", cache=False)
    elif path == "/api/mockup/table":
        if query["name"] not in LOGIC_TABLES:
            raise ValueError(f"table not served: {query['name']}")
        send(handler, (DATA_IZ / "logic" / f"{query['name']}.json").read_bytes(), "application/json", cache=False)
    elif path == "/api/mockup/list":
        send(handler, json.dumps(asset_listing(query["dir"])).encode("utf-8"), "application/json")
    else:
        return False
    return True
