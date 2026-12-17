#!/usr/bin/env python3
"""Local web editor for Inazuma Eleven 3 players, hissatsu, teams and hissatsu animations."""

import argparse
import json
import subprocess
import sys
import threading
import webbrowser
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

EDITOR = Path(__file__).resolve().parent
sys.path.insert(0, str(EDITOR))

import animation  # noqa: E402
from actscript import api as act_api  # noqa: E402
import fields  # noqa: E402
import mockup.routes  # noqa: E402
from nitro import api as nitro_api  # noqa: E402
from gamedata import ROOT, GameData, ValidationError  # noqa: E402
from jsonio import unencodable_chars  # noqa: E402

STATIC = EDITOR / "static"
save_lock = threading.Lock()


class EditorHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC), **kwargs)

    def log_message(self, fmt, *args):
        if "/api/" in self.path:
            sys.stderr.write("%s %s\n" % (self.command, self.path))

    def send_json(self, payload, status=HTTPStatus.OK):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def read_body(self):
        length = int(self.headers.get("Content-Length", 0))
        return json.loads(self.rfile.read(length).decode("utf-8"))

    def do_GET(self):
        url = urlparse(self.path)
        query = {k: v[0] for k, v in parse_qs(url.query).items()}
        try:
            if url.path == "/api/meta":
                self.send_json(fields.metadata())
            elif url.path == "/api/data":
                self.send_json(GameData().load())
            elif url.path == "/api/anim/list":
                self.send_json(animation.list_act_assets(int(query["act"]), query.get("cmd")))
            elif url.path == "/api/anim/ctb":
                self.send_json(animation.read_ctb(query["path"]))
            elif url.path == "/api/anim/asset":
                self.send_asset(query["path"])
            elif url.path.startswith("/api/mockup/"):
                if not mockup.routes.handle_get(self, url.path, query):
                    self.send_json({"errors": ["unknown endpoint"]}, HTTPStatus.NOT_FOUND)
            elif url.path.startswith("/api/act/"):
                self.send_json(act_api.handle_get(url.path[len("/api/act/"):], query))
            elif url.path.startswith("/api/nitro/"):
                self.send_bytes(*nitro_api.handle_get(url.path[len("/api/nitro/"):], query))
            else:
                super().do_GET()
        except (KeyError, ValueError, FileNotFoundError) as error:
            self.send_json({"errors": [str(error)]}, HTTPStatus.BAD_REQUEST)

    def do_POST(self):
        url = urlparse(self.path)
        try:
            body = self.read_body()
            with save_lock:
                if url.path == "/api/save":
                    self.send_json({"written": GameData().save(body)})
                elif url.path == "/api/anim/ctb":
                    self.send_json({"written": animation.write_ctb(body["path"], body["ctb"])})
                elif url.path == "/api/sjis":
                    self.send_json(sjis_info(body["text"]))
                elif url.path == "/api/build":
                    self.send_json(run_build())
                elif url.path.startswith("/api/act/"):
                    self.send_json(act_api.handle_post(url.path[len("/api/act/"):], body))
                elif url.path.startswith("/api/nitro/"):
                    self.send_json(nitro_api.handle_post(url.path[len("/api/nitro/"):], body))
                else:
                    self.send_json({"errors": ["unknown endpoint"]}, HTTPStatus.NOT_FOUND)
        except ValidationError as error:
            self.send_json({"errors": error.args[0]}, HTTPStatus.BAD_REQUEST)
        except (KeyError, ValueError, TypeError) as error:
            self.send_json({"errors": [f"{type(error).__name__}: {error}"]}, HTTPStatus.BAD_REQUEST)

    def send_header(self, keyword, value):
        if keyword == "Cache-Control":
            self.cache_header_sent = True
        super().send_header(keyword, value)

    def end_headers(self):
        if not getattr(self, "cache_header_sent", False):
            super().send_header("Cache-Control", "no-cache")
        self.cache_header_sent = False
        super().end_headers()

    def send_bytes(self, content_type, data):
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def send_asset(self, rel):
        data = animation.asset_path(rel).read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "application/octet-stream")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def sjis_info(text):
    bad = unencodable_chars(text)
    size = len(text.encode("cp932", errors="replace"))
    return {"bytes": size, "bad": bad}


def run_build():
    result = subprocess.run(["make", "mod"], cwd=ROOT, capture_output=True, text=True)
    log = (result.stdout + result.stderr).splitlines()
    return {"ok": result.returncode == 0, "log": "\n".join(log[-40:])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8642)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()

    server = ThreadingHTTPServer((args.host, args.port), EditorHandler)
    url = f"http://{args.host}:{args.port}/"
    print(f"IE3 editor at {url} (repo {ROOT}); Ctrl+C to stop")
    if not args.no_browser:
        threading.Timer(0.5, webbrowser.open, [url]).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
