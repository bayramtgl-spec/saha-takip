#!/usr/bin/env python3
"""Saha Takip - minimal sunucu (sadece Python standart kutuphanesi).

- index.html dosyasini sunar
- /api/storage uzerinden basit bir anahtar/deger deposu sunar (SQLite)
Veriler DATA_DIR icindeki saha.db dosyasinda saklanir; Docker volume ile kalici olur.
"""
import json
import os
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DATA_DIR = os.environ.get("DATA_DIR", "/data")
os.makedirs(DATA_DIR, exist_ok=True)
DB_PATH = os.path.join(DATA_DIR, "saha.db")
STATIC_DIR = os.path.dirname(os.path.abspath(__file__))
PORT = int(os.environ.get("PORT", "8080"))


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("CREATE TABLE IF NOT EXISTS kv (key TEXT PRIMARY KEY, value TEXT)")
    return conn


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        data = body if isinstance(body, bytes) else str(body).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _serve_static(self, fname):
        # guvenlik: dizin disina cikmayi engelle
        if ".." in fname or fname.startswith("/"):
            self._send(403, "forbidden", "text/plain"); return
        fp = os.path.join(STATIC_DIR, fname)
        if not os.path.isfile(fp):
            self._send(404, "not found", "text/plain"); return
        ext = os.path.splitext(fname)[1].lower()
        ctype = {
            ".html": "text/html; charset=utf-8",
            ".json": "application/json; charset=utf-8",
            ".png": "image/png",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".svg": "image/svg+xml",
            ".ico": "image/x-icon",
        }.get(ext, "application/octet-stream")
        with open(fp, "rb") as f:
            self._send(200, f.read(), ctype)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            self._serve_static("index.html")
        elif path == "/health":
            self._send(200, json.dumps({"ok": True}))
        else:
            fname = path.lstrip("/")
            if fname and os.path.isfile(os.path.join(STATIC_DIR, fname)):
                self._serve_static(fname)
            else:
                self._serve_static("index.html")  # geri kalan her sey uygulamaya

    def do_POST(self):
        if self.path.split("?")[0] != "/api/storage":
            self._send(404, json.dumps({"error": "not found"})); return
        length = int(self.headers.get("Content-Length", 0) or 0)
        raw = self.rfile.read(length) if length else b"{}"
        try:
            req = json.loads(raw.decode("utf-8"))
        except Exception:
            self._send(400, json.dumps({"error": "bad json"})); return
        action = req.get("action")
        key = req.get("key")
        if not key:
            self._send(400, json.dumps({"error": "key required"})); return
        conn = get_conn()
        try:
            if action == "get":
                row = conn.execute("SELECT value FROM kv WHERE key=?", (key,)).fetchone()
                if row:
                    self._send(200, json.dumps({"found": True, "value": row[0]}))
                else:
                    self._send(200, json.dumps({"found": False}))
            elif action == "set":
                conn.execute(
                    "INSERT INTO kv(key,value) VALUES(?,?) "
                    "ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                    (key, req.get("value", "")),
                )
                conn.commit()
                self._send(200, json.dumps({"ok": True}))
            elif action == "delete":
                conn.execute("DELETE FROM kv WHERE key=?", (key,))
                conn.commit()
                self._send(200, json.dumps({"ok": True}))
            else:
                self._send(400, json.dumps({"error": "unknown action"}))
        finally:
            conn.close()

    def log_message(self, *args):
        pass  # sessiz


if __name__ == "__main__":
    print(f"Saha Takip calisiyor -> http://0.0.0.0:{PORT}  (veri: {DB_PATH})", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
