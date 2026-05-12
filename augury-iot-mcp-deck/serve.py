#!/usr/bin/env python3
"""Serve this folder over HTTP with no-store headers (avoids stale deck in browser)."""
from __future__ import annotations

import http.server
import socketserver
from pathlib import Path

PORT = 8844
HOST = "127.0.0.1"
HERE = Path(__file__).resolve().parent


class NoCacheRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(HERE), **kwargs)

    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        super().end_headers()


def main() -> None:
    with socketserver.TCPServer((HOST, PORT), NoCacheRequestHandler) as httpd:
        print(f"Serving {HERE}")
        print(f"  Deck:  http://{HOST}:{PORT}/index.html")
        print(f"  Notes: http://{HOST}:{PORT}/speaker-notes.html")
        print("Ctrl+C to stop.")
        httpd.serve_forever()


if __name__ == "__main__":
    main()
