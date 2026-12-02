#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
[대산에프앤비 경영진 보고용 대시보드 빌더]
- 상위 폴더(대산포크/sales_shipments_master.db)의 최신 출고·정산 마스터 DB를 읽어
  1) 대산에프앤비_경영진보고용_대시보드.html (초경량 단독 실행형 보고서)
  2) 대산에프앤비_경영진보고용_화면설명서.pdf (경영진 대시보드 전용 A4 설명서)
  를 생성합니다.
"""

from __future__ import annotations

from collections import defaultdict
import datetime
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
from typing import Any

EXEC_DIR = os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.dirname(EXEC_DIR)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if EXEC_DIR not in sys.path:
    sys.path.insert(0, EXEC_DIR)
if PARENT_DIR not in sys.path:
    sys.path.insert(0, PARENT_DIR)

import daily_sales_pipeline as pipeline
import exec_dashboard_template

MASTER_DB_PATH = os.path.join(PARENT_DIR, "sales_shipments_master.db")
HANDON_DB_PATH = os.path.join(PARENT_DIR, "handon_master.db")
STATIC_LATEST_JSON = os.path.join(PARENT_DIR, "static_data", "dashboard_latest.json")
OUT_HTML_PATH = os.path.join(EXEC_DIR, "대산에프앤비_경영진보고용_대시보드.html")
OUT_PC_HTML_PATH = os.path.join(EXEC_DIR, "대산에프앤비_경영진보고용_대시보드_PC버전.html")
OUT_MOBILE_HTML_PATH = os.path.join(EXEC_DIR, "대산에프앤비_경영진보고용_대시보드_모바일버전.html")
OUT_PDF_PATH = os.path.join(EXEC_DIR, "대산에프앤비_경영진보고용_화면설명서.pdf")
ENC_PAYLOAD_PATH = os.path.join(EXEC_DIR, "encrypted_payload.json")
DEPLOY_PIN_PATH = os.path.join(EXEC_DIR, ".deploy_pin")

CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]


def now_kst_str() -> str:
    kst = datetime.timezone(datetime.timedelta(hours=9))
    return datetime.datetime.now(kst).strftime("%Y-%m-%d %H:%M:%S")


def load_carcass_sise_payload() -> dict[str, Any]:
    if os.path.exists(HANDON_DB_PATH):
        try:
            hconn = sqlite3.connect(HANDON_DB_PATH)
            hconn.row_factory = sqlite3.Row
            rows = hconn.execute(
                "SELECT price_date, year, month, iso_week, price_ex_jeju, price_national, "
                "grade_1plus, grade_1, grade_2, is_preliminary "
                "FROM carcass_market_prices WHERE price_date >= '2024-01-01' ORDER BY price_date ASC"
            ).fetchall()
            hconn.close()
            if rows:
                daily_compact = [
                    {
                        "d": r["price_date"],
                        "y": int(r["year"]),
                        "m": r["month"],
                        "w": r["iso_week"],
                        "ex": int(r["price_ex_jeju"] or 0),
                        "nat": int(r["price_national"] or 0),
                        "g1p": int(r["grade_1plus"] or 0),
                        "g1": int(r["grade_1"] or 0),
                        "g2": int(r["grade_2"] or 0),
                        "prelim": int(r["is_preliminary"] or 0),
                    }
                    for r in rows
                ]
                years = sorted({int(x["y"]) for x in daily_compact})
                latest = daily_compact[-1]
                prev = daily_compact[-2] if len(daily_compact) >= 2 else latest
                return {
                    "has_data": True,
                    "min_date": daily_compact[0]["d"],
                    "max_date": latest["d"],
                    "total_days": len(daily_compact),
                    "years": years,
                    "latest": {
                        "date": latest["d"],
                        "price_ex_jeju": latest["ex"],
                        "price_national": latest["nat"],
                        "grade_1plus": latest["g1p"],
                        "grade_1": latest["g1"],
                        "grade_2": latest["g2"],
                        "prev_diff_ex": latest["ex"] - prev["ex"],
                        "is_preliminary": latest["prelim"],
                    },
                    "daily_rows": daily_compact,
                }
        except Exception:
            pass
    if os.path.exists(STATIC_LATEST_JSON):
        try:
            with open(STATIC_LATEST_JSON, "r", encoding="utf-8") as f:
                sj = json.load(f)
            if isinstance(sj.get("carcass_sise"), dict):
                return sj["carcass_sise"]
        except Exception:
            pass
    return {"has_data": False, "daily_rows": [], "years": []}


def load_executive_payload(db_path: str = MASTER_DB_PATH) -> dict[str, Any]:
    if not os.path.exists(db_path):
        raise FileNotFoundError(f"마스터 DB를 찾을 수 없습니다: {db_path}")

    conn = sqlite3.connect(db_path)
    try:
        pipeline.init_db(conn)
        pipeline.sync_meatbox_buyers_json(conn, pipeline.BUYERS_CACHE_JSON)
        buyers_payload = pipeline.build_buyers_payload(conn)
        kst_tz = datetime.timezone(datetime.timedelta(hours=9))
        yday_cutoff = (datetime.datetime.now(kst_tz).date() - datetime.timedelta(days=1)).strftime("%Y-%m-%d")
        mb_rows = conn.execute(
            "SELECT out_date, keeping, std_part, raw_item, grade_group, dlv_method, qty, kg, sales "
            "FROM meatbox_shipments WHERE out_date <= ? ORDER BY out_date ASC, id ASC",
            (yday_cutoff,),
        ).fetchall()
        tm_rows = conn.execute(
            "SELECT out_date, keeping, std_part, raw_item, grade_group, qty, kg, sales "
            "FROM topmeat_shipments WHERE out_date <= ? ORDER BY out_date ASC, id ASC",
            (yday_cutoff,),
        ).fetchall()

        all_dt = [r[0] for r in mb_rows] + [r[0] for r in tm_rows]
        if not all_dt:
            raise RuntimeError("출고 데이터가 비어 있습니다.")

        min_dt = datetime.date.fromisoformat(min(all_dt))
        max_dt = datetime.date.fromisoformat(max(all_dt))
        all_dates: list[str] = []
        cur = min_dt
        while cur <= max_dt:
            all_dates.append(cur.strftime("%Y-%m-%d"))
            cur += datetime.timedelta(days=1)

        region_ship_payload = pipeline.build_region_shipments_payload(conn, all_dates)
    finally:
        conn.close()

    kst = datetime.timezone(datetime.timedelta(hours=9))
    yesterday_str = (datetime.datetime.now(kst).date() - datetime.timedelta(days=1)).strftime("%Y-%m-%d")
    active_dates_sorted = sorted(set(all_dt))
    le_yesterday = [d for d in active_dates_sorted if d <= yesterday_str]
    default_date = le_yesterday[-1] if le_yesterday else active_dates_sorted[-1]

    mb_recs = [
        {"platform": "미트박스", "date": r[0], "keeping": r[1], "std_part": r[2], "raw_item": r[3], "grade": r[4], "dlv": r[5], "qty": int(r[6]), "kg": float(r[7]), "sales": int(r[8])}
        for r in mb_rows
    ]
    tm_recs = [
        {"platform": "탑미트", "date": r[0], "keeping": r[1], "std_part": r[2], "raw_item": r[3], "grade": r[4], "dlv": "탑미트물류", "qty": int(r[5]), "kg": float(r[6]), "sales": int(r[7])}
        for r in tm_rows
    ]
    all_recs = mb_recs + tm_recs

    mb_qty = sum(r["qty"] for r in mb_recs)
    mb_kg = round(sum(r["kg"] for r in mb_recs), 2)
    mb_sales = sum(r["sales"] for r in mb_recs)
    tm_qty = sum(r["qty"] for r in tm_recs)
    tm_kg = round(sum(r["kg"] for r in tm_recs), 2)
    tm_sales = round(sum(r["sales"] for r in tm_recs))

    date_idx = {d: i for i, d in enumerate(all_dates)}
    item_catalog: list[dict[str, Any]] = []
    item_map: dict[tuple[int, str, str, int, int], int] = {}
    cube_agg: dict[tuple[int, int], list[float]] = defaultdict(lambda: [0, 0.0, 0])
    dlv_catalog: list[str] = []
    dlv_map: dict[str, int] = {}
    dlv_agg: dict[tuple[int, int, int, int], list[float]] = defaultdict(lambda: [0, 0.0, 0])
    claims_compact: list[list[Any]] = []

    for r in all_recs:
        pi = 0 if r["platform"] == "미트박스" else 1
        ki = 0 if r["keeping"] == "냉장" else 1
        gi = 0 if r["grade"] == "일반(한돈)" else 1
        ikey = (pi, r["std_part"], r["raw_item"], ki, gi)
        if ikey not in item_map:
            item_map[ikey] = len(item_catalog)
            item_catalog.append({"p": pi, "part": r["std_part"], "raw": r["raw_item"], "k": ki, "g": gi})
        ii = item_map[ikey]
        di = date_idx[r["date"]]
        cube_agg[(di, ii)][0] += r["qty"]
        cube_agg[(di, ii)][1] = round(cube_agg[(di, ii)][1] + r["kg"], 2)
        cube_agg[(di, ii)][2] += r["sales"]

        raw_dlv = (r.get("dlv") or "").strip() or ("미트박스물류" if pi == 0 else "탑미트물류")
        dlv_grp = raw_dlv if raw_dlv in ("신선물류", "택배", "탑미트물류") else "직접배송·용차"
        if dlv_grp not in dlv_map:
            dlv_map[dlv_grp] = len(dlv_catalog)
            dlv_catalog.append(dlv_grp)
        dli = dlv_map[dlv_grp]
        dlv_agg[(di, pi, dli, ki)][0] += r["qty"]
        dlv_agg[(di, pi, dli, ki)][1] = round(dlv_agg[(di, pi, dli, ki)][1] + r["kg"], 2)
        dlv_agg[(di, pi, dli, ki)][2] += r["sales"]

        if r["qty"] < 0 or r["kg"] < 0 or r["sales"] < 0:
            claims_compact.append([di, pi, ki, gi, r["std_part"], r["raw_item"], int(r["qty"]), round(r["kg"], 2), int(r["sales"])])

    carcass_payload = load_carcass_sise_payload()

    return {
        "meta": {
            "period": f"{all_dates[0]} ~ {all_dates[-1]}",
            "synced_at": now_kst_str(),
            "yesterday_kst": yesterday_str,
            "default_date": default_date,
            "mb": {
                "qty": mb_qty, "kg": mb_kg, "sales": mb_sales,
                "chill_sales": sum(r["sales"] for r in mb_recs if r["keeping"] == "냉장"),
                "froz_sales": sum(r["sales"] for r in mb_recs if r["keeping"] == "냉동"),
            },
            "tm": {
                "qty": tm_qty, "kg": tm_kg, "sales": tm_sales,
                "chill_sales": sum(r["sales"] for r in tm_recs if r["keeping"] == "냉장"),
                "froz_sales": sum(r["sales"] for r in tm_recs if r["keeping"] == "냉동"),
            },
        },
        "dates": all_dates,
        "platforms": ["미트박스", "탑미트"],
        "keepings": ["냉장", "냉동"],
        "grades": ["일반(한돈)", "암퇘지"],
        "dlv_methods": dlv_catalog,
        "items": item_catalog,
        "rows": [[di, ii, int(v[0]), round(v[1], 2), int(v[2])] for (di, ii), v in sorted(cube_agg.items())],
        "dlv_rows": [[di, pi, dli, ki, int(v[0]), round(v[1], 2), int(v[2])] for (di, pi, dli, ki), v in sorted(dlv_agg.items())],
        "claims": claims_compact,
        "buyers": buyers_payload,
        "region_shipments": region_ship_payload,
        "carcass_sise": carcass_payload,
    }


def generate_exec_guide_pdf(out_pdf: str = OUT_PDF_PATH) -> None:
    browser_exe = next((p for p in CHROME_CANDIDATES if os.path.exists(p)), None)
    if not browser_exe:
        return

    guide_html = """<!DOCTYPE html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="robots" content="noindex, nofollow, noarchive, nosnippet" />
<title>대산에프앤비 경영진 종합 실적 대시보드 화면설명서</title>
<style>
  @page { size: A4 portrait; margin: 13mm 14mm; }
  * { box-sizing: border-box; -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }
  body { margin: 0; font-family: 'Malgun Gothic', '맑은 고딕', sans-serif; color: #0f172a; font-size: 12px; line-height: 1.55; }
  .hdr { background: #1e3a8a; color: #ffffff; border-radius: 14px; padding: 18px 22px; margin-bottom: 13px; }
  .pill { display: inline-block; padding: 3px 11px; border-radius: 8px; background: #ffffff; color: #1e3a8a; font-weight: 800; font-size: 11px; margin-bottom: 7px; }
  .title { font-size: 20px; font-weight: 800; margin-bottom: 4px; }
  .sub { font-size: 12px; color: #e2e8f0; }
  .purpose { background: #eff6ff; border: 1.5px solid #93c5fd; color: #1e3a8a; padding: 11px 14px; border-radius: 10px; margin-bottom: 13px; font-size: 12px; }
  .kpis { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-bottom: 13px; }
  .kpi { border: 1.5px solid #cbd5e1; border-radius: 10px; padding: 10px 11px; background: #ffffff; }
  .kl { font-size: 10.5px; color: #475569; font-weight: 800; }
  .kv { font-size: 13px; color: #1e3a8a; font-weight: 800; margin: 4px 0 2px; }
  .ks { font-size: 10.5px; color: #334155; }
  .box { border: 1.5px solid #cbd5e1; border-radius: 10px; padding: 13px 15px; margin-bottom: 13px; }
  .bh { font-size: 13.5px; font-weight: 800; color: #1e3a8a; margin-bottom: 9px; }
  .row { background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 9px 11px; margin-bottom: 7px; }
  .rt { font-weight: 800; font-size: 12.5px; margin-bottom: 2px; color: #0f172a; }
  .tips { border: 1.5px solid #6ee7b7; background: #ecfdf5; border-radius: 10px; padding: 12px 15px; color: #064e3b; }
  .tips ul { margin: 6px 0 0; padding-left: 18px; }
  .tips li { margin-bottom: 4px; }
</style></head><body>
  <div class="hdr">
    <div class="pill">대산에프앤비 · 경영진 전용 보고서 에디션</div>
    <div class="title">경영진 종합 실적 대시보드 화면 이용 설명서</div>
    <div class="sub">미트박스 · 탑미트 양대 채널의 출고매출 · 순공헌이익 · 주력품목 · 리스크를 큰 글씨와 직관적 색감으로 한눈에 확인합니다.</div>
  </div>
  <div class="purpose"><b>핵심 설계 기준:</b> 눈의 피로를 줄이는 밝은 보고서 배경과 선명한 네이비·청색(미트박스)·주황(탑미트)·진초록(순이익) 색상 체계를 적용하고, 억·만원 단위 대형 표기 및 <b>[🔍 글자 더 크게]</b> 확대 기능을 지원합니다.</div>
  <div class="kpis">
    <div class="kpi"><div class="kl">화면 구성</div><div class="kv">경영진 전용 큰글자 보드</div><div class="ks">복잡한 실무 메뉴 제외</div></div>
    <div class="kpi"><div class="kl">색상 구분</div><div class="kv">청색(미트박스) · 주황(탑미트)</div><div class="ks">초록(순이익) · 적색(차감/감소)</div></div>
    <div class="kpi"><div class="kl">손익 기준</div><div class="kv">수수료 · 보관 · 운임 차감</div><div class="ks">실질 순공헌이익 자동 산출</div></div>
    <div class="kpi"><div class="kl">편의 기능</div><div class="kv">글자 확대 · 원클릭 요약</div><div class="ks">엑셀(CSV) 및 PDF 즉시 저장</div></div>
  </div>
  <div class="box">
    <div class="bh">📊 화면 영역별 안내</div>
    <div class="row"><div class="rt">1. 상단 5대 핵심 실적 카드 (억 · 만원 대형 표기)</div><div>합산 총 출고매출(순이익률), 미트박스 매출, 탑미트 매출, 냉장육 출고, 냉동육 출고 금액과 비중을 한눈에 보여줍니다.</div></div>
    <div class="row"><div class="rt">2. 핵심 요약 바로보기 버튼 (5종 보고 팝업)</div><div>[📌 1분 핵심 요약 보고], [💰 매출·비용·순이익 명세], [📈 최근 30일 급증·급감], [🏆 상위 80% 주력 품목], [🚨 미출고·반품 점검]을 즉시 열람합니다.</div></div>
    <div class="row"><div class="rt">3. 큼직한 2열 배치의 9대 핵심 차트</div><div>①기간별 추이(전체폭), ②매출·비용·순이익 구조, ③채널·냉장냉동 비중, ④5대 부위군, ⑤30일 급증·급감, ⑥상위 80% 집중도, ⑦주력 TOP 8 비교, ⑧중량×kg당 순이익, ⑨요일별 출고·배송수단으로 구성됩니다.</div></div>
    <div class="row" style="margin-bottom:0;"><div class="rt">4. 상세 표 전환 탭 (기간별 수치표 · 월별 정산표 · 색상표)</div><div>차트 우측의 탭 버튼을 누르면 기간별 상세 비교표, 월별 누적 정산표, 품목×기간 색상표로 즉시 전환됩니다.</div></div>
  </div>
  <div class="tips">
    <div style="font-weight:800; font-size:13px;">💡 보고 및 활용 팁</div>
    <ul>
      <li>우측 상단 <b>[🔍 글자 더 크게]</b> 버튼을 누르시면 전체 글자 크기가 한 단계 더 큼직하게 확대됩니다.</li>
      <li>회의 시작 시 <b>[📌 1분 핵심 요약 보고]</b> 버튼만 누르시면 총매출, 순이익, 효자 품목 TOP 7이 즉시 브리핑됩니다.</li>
      <li>차트나 표에서 특정 품목을 클릭해 집중 조회한 뒤에는 <b>[← 뒤로가기]</b> 또는 <b>[↺ 전체 초기화]</b>로 바로 복귀할 수 있습니다.</li>
    </ul>
  </div>
</body></html>"""

    with tempfile.NamedTemporaryFile("w", suffix=".html", encoding="utf-8", delete=False) as tf:
        tf.write(guide_html)
        tmp_html = tf.name
    try:
        subprocess.run(
            [browser_exe, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={out_pdf}", "file:///" + tmp_html.replace("\\", "/")],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30
        )
    finally:
        try:
            os.remove(tmp_html)
        except OSError:
            pass



def encrypt_executive_payload(payload: dict[str, Any], pin: str) -> dict[str, Any]:
    import base64
    import gzip
    import hashlib
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM

    iterations = 210_000
    salt = os.urandom(16)
    iv = os.urandom(12)
    key = hashlib.pbkdf2_hmac("sha256", pin.encode("utf-8"), salt, iterations, dklen=32)
    raw_bytes = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    gz_bytes = gzip.compress(raw_bytes, compresslevel=9)
    ct = AESGCM(key).encrypt(iv, gz_bytes, None)
    return {
        "v": 2,
        "kdf": "PBKDF2-SHA256",
        "cipher": "AES-256-GCM",
        "comp": "gzip",
        "iter": iterations,
        "salt": base64.b64encode(salt).decode("ascii"),
        "iv": base64.b64encode(iv).decode("ascii"),
        "ct": base64.b64encode(ct).decode("ascii"),
    }


def _read_deploy_pin() -> str | None:
    env_pin = (os.environ.get("DAESAN_DEPLOY_PIN") or "").strip()
    if env_pin:
        return env_pin
    if os.path.exists(DEPLOY_PIN_PATH):
        with open(DEPLOY_PIN_PATH, "r", encoding="utf-8") as pf:
            val = pf.read().strip()
            if val:
                return val
    return None


def build_all(regen_pdf: bool = False) -> dict[str, Any]:
    payload = load_executive_payload(MASTER_DB_PATH)
    for out_p, vmode in (
        (OUT_HTML_PATH, "auto"),
        (OUT_PC_HTML_PATH, "pc"),
        (OUT_MOBILE_HTML_PATH, "mobile"),
    ):
        html_str = exec_dashboard_template.render_dashboard_html(payload, default_mode=vmode)
        with open(out_p, "w", encoding="utf-8") as f:
            f.write(html_str)
    pin_val = _read_deploy_pin()
    if pin_val:
        enc_bundle = encrypt_executive_payload(payload, pin_val)
        with open(ENC_PAYLOAD_PATH, "w", encoding="utf-8") as ef:
            json.dump(enc_bundle, ef, ensure_ascii=False, separators=(",", ":"))
    if regen_pdf or not os.path.exists(OUT_PDF_PATH):
        generate_exec_guide_pdf(OUT_PDF_PATH)
    return {
        "status": "OK",
        "period": payload["meta"]["period"],
        "synced_at": payload["meta"]["synced_at"],
        "html": OUT_HTML_PATH,
        "pc_html": OUT_PC_HTML_PATH,
        "mobile_html": OUT_MOBILE_HTML_PATH,
        "html_bytes": os.path.getsize(OUT_HTML_PATH),
        "pdf": OUT_PDF_PATH,
        "pdf_bytes": os.path.getsize(OUT_PDF_PATH) if os.path.exists(OUT_PDF_PATH) else 0,
    }


if __name__ == "__main__":
    info = build_all()
    print(json.dumps(info, ensure_ascii=False, indent=2))
