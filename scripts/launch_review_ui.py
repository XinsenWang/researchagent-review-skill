#!/usr/bin/env python3
"""ProfessorReview Standalone Live-Sync Launcher.
Serves an audit or rebuttal HTML workbench over localhost, auto-opens the
user's default browser, and persists every user edit/checkbox/closure update
in real time to a companion JSON file via POST /api/sync.
"""
import argparse
import json
import pathlib
import socket
import threading
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


def find_free_port(preferred: int = 8765) -> int:
    for port in range(preferred, preferred + 50):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(("127.0.0.1", port)) != 0:
                return port
    return 0


def make_handler(root_dir: pathlib.Path, sync_file: pathlib.Path):
    class ReviewSyncHandler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(root_dir), **kwargs)

        def do_POST(self):
            if self.path == "/api/sync":
                length = int(self.headers.get("Content-Length", "0"))
                raw = self.rfile.read(length)
                try:
                    payload = json.loads(raw.decode("utf-8"))
                    sync_file.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json; charset=utf-8")
                    self.end_headers()
                    self.wfile.write(b'{"ok":true}')
                except Exception as exc:
                    self.send_response(400)
                    self.end_headers()
                    self.wfile.write(str(exc).encode("utf-8"))
                return
            self.send_response(404)
            self.end_headers()

        def log_message(self, fmt, *args):
            pass

    return ReviewSyncHandler


def main():
    ap = argparse.ArgumentParser(description="Auto-open ProfessorReview HTML with real-time JSON sync")
    ap.add_argument("html_file", help="Path to generated audit or rebuttal HTML file")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()

    target = pathlib.Path(args.html_file).resolve()
    if not target.is_file():
        raise SystemExit(f"HTML file not found: {target}")

    sync_file = target.with_suffix(".sync.json")
    port = find_free_port(args.port)
    server = ThreadingHTTPServer(("127.0.0.1", port), make_handler(target.parent, sync_file))
    url = f"http://127.0.0.1:{server.server_address[1]}/{target.name}"
    print(f"[ProfessorReview] Serving: {url}")
    print(f"[ProfessorReview] Live JSON sync -> {sync_file}")
    if not args.no_browser:
        threading.Timer(0.4, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
