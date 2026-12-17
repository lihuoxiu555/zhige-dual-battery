#!/usr/bin/env python3
"""本地文档和演示。.md 声明 UTF-8，避免浏览器按系统编码读成乱码。"""
import http.server
import os
import socketserver

PORT = int(os.environ.get("PORT", "8784"))
ROOT = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def guess_type(self, path):
        if path.lower().endswith(".md"):
            return "text/plain; charset=utf-8"
        guessed = super().guess_type(path)
        if guessed.startswith("text/") and "charset=" not in guessed:
            return guessed + "; charset=utf-8"
        if guessed in ("application/javascript", "text/javascript", "application/json"):
            return guessed + "; charset=utf-8"
        return guessed


if __name__ == "__main__":
    os.chdir(ROOT)
    with socketserver.ThreadingTCPServer(("127.0.0.1", PORT), Handler) as httpd:
        print("http://127.0.0.1:%s/view.html?f=docs/PRD.md" % PORT)
        httpd.serve_forever()
