#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
[GitHub Pages 정적 배포 빌더 - 대산에프앤비 경영진 대시보드]
- AES-256-GCM 암호화 번들(encrypted_payload.json)과 템플릿(exec_dashboard_template.py)을 결합해
  평문 매출 데이터 및 비밀번호 노출이 전혀 없는 ./dist 정적 웹사이트를 생성합니다.
- 네이버(Yeti/NaverBot), 구글(Googlebot), 다음(Daumoa), 빙(Bingbot) 등 검색포털 노출을
  robots.txt + 메타태그 이중 차단합니다.
- 서브경로(https://<아이디>.github.io/<저장소>/)에서도 CSS/매니페스트/PDF 경로가 깨지지 않도록
  모든 리소스 경로를 상대경로(./ 및 ../)로 생성 및 검증합니다.
"""

from __future__ import annotations

import json
import os
import shutil
import sys

EXEC_DIR = os.path.dirname(os.path.abspath(__file__))
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if EXEC_DIR not in sys.path:
    sys.path.insert(0, EXEC_DIR)

import exec_dashboard_template

ENC_PAYLOAD_PATH = os.path.join(EXEC_DIR, "encrypted_payload.json")
SRC_ASSETS_DIR = os.path.join(EXEC_DIR, "assets")
SRC_ASSET_PDF_PATH = os.path.join(SRC_ASSETS_DIR, "guide.pdf")
SRC_PDF_PATH = os.path.join(EXEC_DIR, "대산에프앤비_경영진보고용_화면설명서.pdf")
DIST_DIR = os.path.join(EXEC_DIR, "dist")

APP_ICON_DATA_URI = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 128 128'%3E"
    "%3Crect width='128' height='128' rx='28' fill='%231e3a8a'/%3E"
    "%3Ctext x='64' y='56' font-family='sans-serif' font-size='26' font-weight='900' fill='%23ffffff' text-anchor='middle'%3EDAESAN%3C/text%3E"
    "%3Ctext x='64' y='92' font-family='sans-serif' font-size='30' font-weight='900' fill='%2338bdf8' text-anchor='middle'%3EBI OS%3C/text%3E"
    "%3C/svg%3E"
)

ROBOTS_TXT = """User-agent: *
Disallow: /

User-agent: Yeti
Disallow: /

User-agent: NaverBot
Disallow: /

User-agent: Googlebot
Disallow: /

User-agent: Googlebot-Image
Disallow: /

User-agent: Googlebot-Mobile
Disallow: /

User-agent: Daumoa
Disallow: /

User-agent: Bingbot
Disallow: /

User-agent: GPTBot
Disallow: /

User-agent: CCBot
Disallow: /
"""


def build_pages_dist() -> dict[str, object]:
    if not os.path.exists(ENC_PAYLOAD_PATH):
        raise FileNotFoundError(f"암호화 데이터 번들을 찾을 수 없습니다: {ENC_PAYLOAD_PATH}")

    with open(ENC_PAYLOAD_PATH, "r", encoding="utf-8") as f:
        enc_bundle = json.load(f)

    for req_key in ("kdf", "cipher", "iter", "salt", "iv", "ct"):
        if req_key not in enc_bundle or not enc_bundle[req_key]:
            raise ValueError(f"encrypted_payload.json 필수 필드 누락: {req_key}")

    if os.path.exists(DIST_DIR):
        shutil.rmtree(DIST_DIR)
    os.makedirs(DIST_DIR, exist_ok=True)

    # 1. Copy local assets (Tailwind CSS & PDF guide) with clean relative paths
    dist_assets = os.path.join(DIST_DIR, "assets")
    os.makedirs(dist_assets, exist_ok=True)
    tw_src = os.path.join(SRC_ASSETS_DIR, "tailwindcss.min.js")
    if not os.path.exists(tw_src):
        raise FileNotFoundError(f"로컬 Tailwind 에셋이 없습니다: {tw_src}")
    shutil.copy2(tw_src, os.path.join(dist_assets, "tailwindcss.min.js"))

    if os.path.exists(SRC_ASSET_PDF_PATH):
        shutil.copy2(SRC_ASSET_PDF_PATH, os.path.join(DIST_DIR, "guide.pdf"))
    elif os.path.exists(SRC_PDF_PATH):
        shutil.copy2(SRC_PDF_PATH, os.path.join(DIST_DIR, "guide.pdf"))

    # 2. Write .nojekyll & robots.txt & manifest.json
    with open(os.path.join(DIST_DIR, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")

    with open(os.path.join(DIST_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(ROBOTS_TXT)

    manifest_obj = {
        "name": "경영진 보안 대시보드",
        "short_name": "경영보고",
        "start_url": "./mobile.html",
        "scope": "./",
        "display": "standalone",
        "background_color": "#eef2f6",
        "theme_color": "#1e3a8a",
        "icons": [
            {
                "src": APP_ICON_DATA_URI,
                "sizes": "128x128 512x512",
                "type": "image/svg+xml",
                "purpose": "any maskable",
            }
        ],
    }
    with open(os.path.join(DIST_DIR, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest_obj, f, ensure_ascii=False, indent=2)

    # 3. Render Root HTML pages (./ asset prefix) & Clean Subdirectory Routes (../ asset prefix)
    targets = [
        (os.path.join(DIST_DIR, "index.html"), "auto", "./"),
        (os.path.join(DIST_DIR, "pc.html"), "pc", "./"),
        (os.path.join(DIST_DIR, "mobile.html"), "mobile", "./"),
        (os.path.join(DIST_DIR, "pc", "index.html"), "pc", "../"),
        (os.path.join(DIST_DIR, "mobile", "index.html"), "mobile", "../"),
        (os.path.join(DIST_DIR, "m", "index.html"), "mobile", "../"),
    ]
    for out_file, mode, prefix in targets:
        os.makedirs(os.path.dirname(out_file), exist_ok=True)
        html_doc = exec_dashboard_template.render_dashboard_html(
            payload=None,
            default_mode=mode,
            encrypted_bundle=enc_bundle,
            asset_prefix=prefix,
        )
        # Build-time security & path assertions
        assert 'id="execSecurityGate"' in html_doc, f"execSecurityGate missing in {out_file}"
        assert 'id="execPinInput"' in html_doc, f"execPinInput missing in {out_file}"
        assert 'name="robots" content="noindex, nofollow' in html_doc, f"robots meta missing in {out_file}"
        assert 'name="Yeti" content="noindex, nofollow' in html_doc, f"Naver Yeti meta missing in {out_file}"
        assert "const __RAW_INLINE_DATA__ = null;" in html_doc, f"Plaintext data must be null in {out_file}"
        assert 'href="/manifest.json"' not in html_doc, f"Absolute /manifest.json path found in {out_file}"
        with open(out_file, "w", encoding="utf-8") as hf:
            hf.write(html_doc)

    return {
        "status": "OK",
        "dist_dir": DIST_DIR,
        "files_built": [os.path.relpath(t[0], DIST_DIR).replace("\\", "/") for t in targets],
        "index_bytes": os.path.getsize(os.path.join(DIST_DIR, "index.html")),
    }


if __name__ == "__main__":
    res = build_pages_dist()
    print(json.dumps(res, ensure_ascii=False, indent=2))
