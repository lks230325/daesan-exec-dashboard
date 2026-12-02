#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
[대산에프앤비 경영진 보고용 대시보드 전용 Live Host]
- 바인딩 주소: 127.0.0.1:8766 (외부 노출 차단 로컬 보안 전용, 기존 8765 통합관제 서버와 동시 실행 가능)
- 상위 폴더(대산포크/sales_shipments_master.db) 갱신 시 자동 재빌드 및 브라우저 실시간 핫리로드 지원
"""

from __future__ import annotations

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import importlib
import json
import os
import sys
import threading
from typing import Any
from urllib.parse import quote

EXEC_DIR = os.path.dirname(os.path.abspath(__file__))
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if EXEC_DIR not in sys.path:
    sys.path.insert(0, EXEC_DIR)

import build_exec_dashboard as builder
import exec_dashboard_template

HOST = "127.0.0.1"
PORT = int(os.environ.get("DAESAN_EXEC_PORT", "8766"))
TPL_PATH = os.path.join(EXEC_DIR, "exec_dashboard_template.py")
DB_PATH = builder.MASTER_DB_PATH
OUT_HTML_PATH = builder.OUT_HTML_PATH
OUT_PDF_PATH = builder.OUT_PDF_PATH

_LOCK = threading.Lock()
_CACHE: dict[str, Any] = {"db_mtime": -1.0, "tpl_mtime": -1.0, "payload": None, "html_auto": b"", "html_pc": b"", "html_mobile": b""}


def _mtime(p: str) -> float:
    try:
        return os.path.getmtime(p)
    except OSError:
        return 0.0


def get_fresh_exec_html(force_db: bool = False, mode: str = "auto") -> bytes:
    with _LOCK:
        db_m = _mtime(DB_PATH)
        tpl_m = _mtime(TPL_PATH)
        need_db = force_db or _CACHE["payload"] is None or db_m != _CACHE["db_mtime"]
        need_tpl = need_db or tpl_m != _CACHE["tpl_mtime"] or not _CACHE["html_auto"]

        if need_db:
            importlib.reload(builder)
            _CACHE["payload"] = builder.load_executive_payload(DB_PATH)
            _CACHE["db_mtime"] = db_m
        if need_tpl:
            importlib.reload(exec_dashboard_template)
            for m_key, out_p in (
                ("auto", OUT_HTML_PATH),
                ("pc", getattr(builder, "OUT_PC_HTML_PATH", OUT_HTML_PATH)),
                ("mobile", getattr(builder, "OUT_MOBILE_HTML_PATH", OUT_HTML_PATH)),
            ):
                html_str = exec_dashboard_template.render_dashboard_html(_CACHE["payload"], default_mode=m_key)
                _CACHE[f"html_{m_key}"] = html_str.encode("utf-8")
                try:
                    with open(out_p, "w", encoding="utf-8") as hf:
                        hf.write(html_str)
                except OSError:
                    pass
            _CACHE["tpl_mtime"] = tpl_m
        return _CACHE.get(f"html_{mode}", _CACHE["html_auto"])


def version_token() -> str:
    return f"exec:{_mtime(TPL_PATH):.3f}:{_mtime(DB_PATH):.3f}"


class ExecDashboardHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt: str, *args: Any) -> None:
        return

    def do_GET(self) -> None:
        path = self.path.split("?", 1)[0]
        if path == "/__live_version":
            body = json.dumps({"version": version_token()}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Robots-Tag", "noindex, nofollow, noarchive, nosnippet")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path in ("/__guide_pdf", "/guide.pdf"):
            if not os.path.exists(OUT_PDF_PATH):
                builder.generate_exec_guide_pdf(OUT_PDF_PATH)
            if os.path.exists(OUT_PDF_PATH):
                with open(OUT_PDF_PATH, "rb") as pf:
                    pdf_bytes = pf.read()
                enc = quote("대산에프앤비_경영진보고용_화면설명서.pdf")
                self.send_response(200)
                self.send_header("Content-Type", "application/pdf")
                self.send_header("Content-Disposition", f"attachment; filename=\"daesan_exec_guide.pdf\"; filename*=UTF-8''{enc}")
                self.send_header("Cache-Control", "no-store")
                self.send_header("X-Robots-Tag", "noindex, nofollow, noarchive, nosnippet")
                self.send_header("Content-Length", str(len(pdf_bytes)))
                self.end_headers()
                self.wfile.write(pdf_bytes)
                return

        if path == "/robots.txt":
            rb = 'User-agent: *\nDisallow: /\n\nUser-agent: Yeti\nDisallow: /\n\nUser-agent: NaverBot\nDisallow: /\n\nUser-agent: Googlebot\nDisallow: /\n\nUser-agent: Googlebot-Image\nDisallow: /\n\nUser-agent: Googlebot-Mobile\nDisallow: /\n\nUser-agent: Daumoa\nDisallow: /\n\nUser-agent: Bingbot\nDisallow: /\n\nUser-agent: GPTBot\nDisallow: /\n\nUser-agent: CCBot\nDisallow: /\n'.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("X-Robots-Tag", "noindex, nofollow, noarchive, nosnippet")
            self.send_header("Content-Length", str(len(rb)))
            self.end_headers()
            self.wfile.write(rb)
            return

        if path == "/assets/tailwindcss.min.js":
            tw_p = os.path.join(EXEC_DIR, "assets", "tailwindcss.min.js")
            if os.path.exists(tw_p):
                with open(tw_p, "rb") as tf:
                    tw_b = tf.read()
                self.send_response(200)
                self.send_header("Content-Type", "application/javascript; charset=utf-8")
                self.send_header("Cache-Control", "public, max-age=86400")
                self.send_header("X-Robots-Tag", "noindex, nofollow")
                self.send_header("Content-Length", str(len(tw_b)))
                self.end_headers()
                self.wfile.write(tw_b)
                return

        if path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return

        if path == "/manifest.json":
            mf = json.dumps({
                "name": "대산에프앤비 경영진 대시보드",
                "short_name": "대산경영보고",
                "start_url": "/mobile",
                "display": "standalone",
                "background_color": "#eef2f6",
                "theme_color": "#1e3a8a",
            }, ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/manifest+json; charset=utf-8")
            self.send_header("Content-Length", str(len(mf)))
            self.end_headers()
            self.wfile.write(mf)
            return

        if path in ("/", "/index.html", "/exec", "/pc", "/mobile", "/m"):
            vmode = "mobile" if path in ("/mobile", "/m") else ("pc" if path == "/pc" else "auto")
            body = get_fresh_exec_html(force_db=False, mode=vmode)
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Robots-Tag", "noindex, nofollow, noarchive, nosnippet")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        self.send_response(404)
        self.end_headers()

    def do_POST(self) -> None:
        if self.path.split("?", 1)[0] == "/__reload_db":
            get_fresh_exec_html(force_db=True)
            body = json.dumps({"ok": True, "version": version_token()}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_response(404)
        self.end_headers()


class ExclusiveThreadingHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = False

    def handle_error(self, request: Any, client_address: Any) -> None:
        exc = sys.exc_info()[1]
        if isinstance(exc, (ConnectionAbortedError, ConnectionResetError, BrokenPipeError)):
            return
        super().handle_error(request, client_address)


def main() -> None:
    if not os.path.exists(OUT_PDF_PATH):
        builder.generate_exec_guide_pdf(OUT_PDF_PATH)
    get_fresh_exec_html(force_db=True)
    srv = ExclusiveThreadingHTTPServer((HOST, PORT), ExecDashboardHandler)
    print(f"[EXEC LIVE HOST READY] http://localhost:{PORT} (bound strictly to {HOST}:{PORT})", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
