"""
미트박스 × 탑미트 통합 출고·매출 BI 대시보드 HTML 렌더러
- 좌측 사이드바 메뉴 (종합 관제 / 품목별 분석 / 보관방법 분석 / 이슈사항 분석 / 대응방안 제안)
- 원클릭 전체 필터 초기화 버튼 (헤더 · 필터바 · 사이드바 연동)
- 연도별 · 월간별 · 주간별 · 일간별 · 직접구간 5단계 기간 조회 필터
"""

from __future__ import annotations

import json
from typing import Any


def render_dashboard_html(
    payload: dict[str, Any] | None,
    default_mode: str = "auto",
    encrypted_bundle: dict[str, Any] | None = None,
    asset_prefix: str = "./",
) -> str:
    if encrypted_bundle is not None:
        data_json = "null"
        enc_json = json.dumps(encrypted_bundle, ensure_ascii=False, separators=(",", ":"))
        html_init_cls = ' class="auth-locked"'
        init_title = "보안 인증 · 전용 리포트"
    else:
        data_json = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        enc_json = "null"
        html_init_cls = ""
        init_title = "대산에프앤비 경영진 대시보드 (PC · 모바일)"
    template = """<!DOCTYPE html>
<html lang="ko"__HTML_INIT_CLS__>
<head>
  <meta charset="UTF-8" />
  <!-- 검색포털(네이버 Yeti/NaverBot · 구글 Googlebot · 다음 Daumoa · 빙 Bingbot · AI봇) 색인·노출 원천 차단 -->
  <meta name="robots" content="noindex, nofollow, noarchive, nosnippet, noimageindex, notranslate, max-snippet:0" />
  <meta name="googlebot" content="noindex, nofollow, noarchive, nosnippet, noimageindex" />
  <meta name="googlebot-news" content="noindex, nofollow" />
  <meta name="Yeti" content="noindex, nofollow, noarchive, nosnippet" />
  <meta name="NaverBot" content="noindex, nofollow, noarchive, nosnippet" />
  <meta name="Daumoa" content="noindex, nofollow, noarchive" />
  <meta name="bingbot" content="noindex, nofollow, noarchive, nosnippet" />
  <meta name="referrer" content="no-referrer" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0, viewport-fit=cover" />
  <meta name="mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-status-bar-style" content="default" />
  <meta name="apple-mobile-web-app-title" content="대산 경영보고" />
  <meta name="theme-color" content="#1e3a8a" />
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 128 128'%3E%3Crect width='128' height='128' rx='28' fill='%231e3a8a'/%3E%3Ctext x='64' y='56' font-family='sans-serif' font-size='26' font-weight='900' fill='%23ffffff' text-anchor='middle'%3EDAESAN%3C/text%3E%3Ctext x='64' y='92' font-family='sans-serif' font-size='30' font-weight='900' fill='%2338bdf8' text-anchor='middle'%3EBI OS%3C/text%3E%3C/svg%3E" />
  <link rel="apple-touch-icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 128 128'%3E%3Crect width='128' height='128' rx='28' fill='%231e3a8a'/%3E%3Ctext x='64' y='56' font-family='sans-serif' font-size='26' font-weight='900' fill='%23ffffff' text-anchor='middle'%3EDAESAN%3C/text%3E%3Ctext x='64' y='92' font-family='sans-serif' font-size='30' font-weight='900' fill='%2338bdf8' text-anchor='middle'%3EBI OS%3C/text%3E%3C/svg%3E" />
  <link rel="manifest" href="__ASSET_PREFIX__manifest.json" />
  <title>__INIT_TITLE__</title>
  <script src="__ASSET_PREFIX__assets/tailwindcss.min.js" onerror="this.onerror=null;this.src='https://cdn.tailwindcss.com'"></script>
  <style>
    html {
      font-size: 17px;
      font-family: 'Pretendard', 'Malgun Gothic', '맑은 고딕', 'Apple SD Gothic Neo', sans-serif;
      letter-spacing: -0.01em;
    }
    html.exec-font-xl {
      font-size: 19px;
    }
    body {
      background-color: var(--background);
      color: var(--foreground);
      line-height: 1.5;
    }
    .thin-scroll::-webkit-scrollbar { width: 8px; height: 8px; }
    .thin-scroll::-webkit-scrollbar-thumb { background: #94a3b8; border-radius: 9999px; }

    .text-xs { font-size: 0.92rem !important; line-height: 1.45 !important; }
    .text-sm { font-size: 1.05rem !important; line-height: 1.48 !important; }
    .text-base { font-size: 1.18rem !important; line-height: 1.42 !important; }
    .text-lg { font-size: 1.32rem !important; line-height: 1.38 !important; }

    div[class*="bg-[var(--card)]"],
    section > div[class*="bg-[var(--card)]"] {
      border-width: 1.5px !important;
      box-shadow: 0 2px 10px rgba(15, 23, 42, 0.05);
    }
    html.dark div[class*="bg-[var(--card)]"] {
      box-shadow: 0 4px 14px rgba(0, 0, 0, 0.28);
    }

    .neon-active-pill {
      background: var(--primary) !important;
      color: var(--primary-foreground) !important;
      border-color: var(--primary) !important;
      box-shadow: 0 2px 6px rgba(30, 58, 138, 0.22);
    }

    .neon-bar-emerald { background: var(--success); }
    .neon-bar-cyan { background: var(--chart-1); }
    .neon-bar-pink { background: var(--chart-2); }
    .neon-bar-chill { background: var(--chart-3); }
    .neon-bar-froz { background: var(--chart-4); }

    table th {
      font-weight: 800 !important;
      color: var(--foreground) !important;
      background-color: var(--secondary);
      padding-top: 10px !important;
      padding-bottom: 10px !important;
    }
    table td {
      padding-top: 10px !important;
      padding-bottom: 10px !important;
    }
    tbody tr:nth-child(even) {
      background-color: color-mix(in srgb, var(--secondary) 42%, transparent);
    }

    /* =====================================================================
       PC 버전 / 모바일 버전 (Android · iOS) 듀얼 플랫폼 반응형 & 앱 엔진
       ===================================================================== */
    :root {
      --mobile-sim-w: 412px;
      --safe-top: env(safe-area-inset-top, 0px);
      --safe-bottom: env(safe-area-inset-bottom, 0px);
    }

    #mobileSimToolbar,
    #mobileBottomTabBar,
    #mobileDrawerOverlay,
    #mobilePwaModal {
      display: none;
    }

    html.mobile-mode #mobileBottomTabBar {
      display: flex;
    }

    /* 데스크톱 모니터(>820px)에서 모바일버전 열람 시: 실제 안드로이드/아이폰 베젤 프레임 제공 */
    @media (min-width: 821px) {
      html.mobile-mode #mobileSimToolbar {
        display: flex;
      }
      html.mobile-mode body {
        background-color: #0b1120 !important;
        padding-top: 8px !important;
        padding-bottom: 32px !important;
      }
      html.mobile-mode .app-root-shell {
        max-width: var(--mobile-sim-w, 412px) !important;
        width: var(--mobile-sim-w, 412px) !important;
        margin: 8px auto 24px auto !important;
        padding: 14px 12px 92px 12px !important;
        background: var(--background) !important;
        border: 7px solid #1e293b !important;
        border-radius: 36px !important;
        box-shadow: 0 25px 65px rgba(0, 0, 0, 0.55), 0 0 0 1px rgba(148, 163, 184, 0.22) !important;
        overflow-x: hidden !important;
        position: relative !important;
      }
      html.mobile-mode.os-ios .app-root-shell::before {
        content: '';
        display: block;
        width: 96px;
        height: 20px;
        background: #0f172a;
        border-radius: 999px;
        margin: -4px auto 10px auto;
      }
      html.mobile-mode.os-android .app-root-shell::before {
        content: '';
        display: block;
        width: 14px;
        height: 14px;
        background: #0f172a;
        border-radius: 999px;
        margin: -2px auto 10px auto;
      }
      html.mobile-mode #mobileBottomTabBar {
        left: 50% !important;
        right: auto !important;
        transform: translateX(-50%) !important;
        width: calc(var(--mobile-sim-w, 412px) - 14px) !important;
        bottom: 31px !important;
        border-radius: 0 0 29px 29px !important;
      }
    }

    /* 실제 스마트폰/태블릿(<=820px) 접속 시: 100% 네이티브 풀스크린 + 노치/홈바 Safe Area 대응 */
    @media (max-width: 820px) {
      html.mobile-mode .app-root-shell {
        max-width: 100% !important;
        width: 100% !important;
        margin: 0 !important;
        padding: calc(10px + var(--safe-top)) 10px calc(86px + var(--safe-bottom)) 10px !important;
        overflow-x: hidden !important;
      }
      html.mobile-mode #mobileBottomTabBar {
        left: 0 !important;
        right: 0 !important;
        bottom: 0 !important;
        width: 100% !important;
        padding-bottom: calc(6px + var(--safe-bottom)) !important;
      }
    }

    /* 모바일 모드 공통 레이아웃 최적화 (1열 카드화 · 터치 스크롤 · iOS 자동줌 방지) */
    html.mobile-mode aside {
      display: none !important;
    }
    html.mobile-mode .neon-clock-card {
      display: none !important;
    }
    html.mobile-mode .app-root-shell,
    html.mobile-mode [class*="lg:flex-row"],
    html.mobile-mode [class*="xl:flex-row"],
    html.mobile-mode [class*="2xl:flex-row"] {
      flex-direction: column !important;
      align-items: stretch !important;
    }
    html.mobile-mode [class*="xl:grid-cols-"],
    html.mobile-mode [class*="lg:grid-cols-"],
    html.mobile-mode [class*="md:grid-cols-"],
    html.mobile-mode [class*="sm:grid-cols-"] {
      grid-template-columns: minmax(0, 1fr) !important;
    }
    html.mobile-mode [class*="xl:col-span-"],
    html.mobile-mode [class*="lg:col-span-"],
    html.mobile-mode [class*="md:col-span-"] {
      grid-column: 1 / -1 !important;
    }
    /* 모바일 핵심 KPI 그리드는 한눈에 보기 좋은 2열 + 첫 카드(합산) 풀폭 배치 */
    html.mobile-mode #globalKpiStrip,
    html.mobile-mode #execCarcassKpiStrip,
    html.mobile-mode #dualDonutLegend,
    html.mobile-mode #execRegionBlocStrip,
    html.mobile-mode #execModalKpiGrid {
      grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
      gap: 8px !important;
    }
    html.mobile-mode #globalKpiStrip > div:first-child {
      grid-column: 1 / -1 !important;
    }

    /* iOS Safari 입력창 자동 확대(Zoom) 방지 & 터치 타겟 확보 */
    html.mobile-mode input,
    html.mobile-mode select {
      font-size: 16px !important;
      min-height: 40px;
    }
    html.mobile-mode button {
      touch-action: manipulation;
      -webkit-tap-highlight-color: transparent;
    }
    html.mobile-mode .overflow-x-auto {
      -webkit-overflow-scrolling: touch;
      max-width: 100%;
    }
    html.mobile-mode table th,
    html.mobile-mode table td {
      white-space: nowrap;
    }

    /* 모바일 모달: 안드로이드/iOS 네이티브 바텀 시트(Bottom Sheet) 형태 */
    html.mobile-mode #execDetailModal {
      align-items: flex-end !important;
      padding: 0 !important;
    }
    html.mobile-mode #execModalDialog {
      max-width: 100% !important;
      width: 100% !important;
      max-height: 91vh !important;
      border-radius: 22px 22px 0 0 !important;
      padding-bottom: var(--safe-bottom);
    }

    /* iOS vs Android 디자인 디테일 차별화 */
    html.mobile-mode.os-ios #mobileBottomTabBar {
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      background: color-mix(in srgb, var(--card) 86%, transparent) !important;
      border-top: 1px solid var(--border);
    }
    html.mobile-mode.os-android #mobileBottomTabBar {
      background: var(--card) !important;
      border-top: 1.5px solid var(--border);
      box-shadow: 0 -4px 16px rgba(0, 0, 0, 0.14);
    }
    html.mobile-mode.os-android .mob-tab-btn.is-active .mob-tab-ico {
      background: color-mix(in srgb, var(--primary) 18%, transparent);
      border-radius: 999px;
      padding: 2px 14px;
    }


    /* 보안 비밀번호 잠금 게이트 (배포용 AES-256-GCM 암호화 보호) */
    #execSecurityGate {
      display: none;
    }
    html.auth-locked #execSecurityGate {
      display: flex !important;
    }
    html.auth-locked #mobileSimToolbar,
    html.auth-locked .app-root-shell,
    html.auth-locked #mobileBottomTabBar {
      display: none !important;
    }
    @keyframes gateShake {
      0%, 100% { transform: translateX(0); }
      20%, 60% { transform: translateX(-8px); }
      40%, 80% { transform: translateX(8px); }
    }
    .gate-shake {
      animation: gateShake 0.36s ease-in-out;
    }
  </style>
</head>
<body class="bg-[var(--background)] text-[var(--foreground)] antialiased m-0 p-0">
  <!-- 배포용 보안 비밀번호 인증 화면 (AES-256-GCM 복호화 전까지 모든 데이터 비노출) -->
  <div id="execSecurityGate" class="min-h-screen w-full items-center justify-center p-4 bg-[#eef2f6]">
    <div id="execSecurityCard" class="w-full max-w-[440px] bg-white border-2 border-[#1e3a8a] rounded-3xl p-6 md:p-8 shadow-2xl space-y-5 text-slate-900">
      <div class="flex items-center gap-3.5 pb-4 border-b border-slate-200">
        <div class="w-14 h-14 rounded-2xl bg-[#1e3a8a] text-white flex items-center justify-center text-2xl font-black shrink-0 shadow-md">🔒</div>
        <div>
          <div class="inline-block px-2.5 py-0.5 rounded-lg bg-blue-50 text-[#1e3a8a] font-extrabold text-xs mb-1">보안 암호화 적용 (AES-256)</div>
          <h1 class="text-xl font-black tracking-tight text-slate-900">경영진 전용 대시보드</h1>
        </div>
      </div>

      <p class="text-sm font-bold text-slate-700 leading-relaxed">
        대외비 경영 실적 보호를 위해 <span class="text-[#1e3a8a] font-extrabold">보안 비밀번호</span>를 입력해 주세요.
      </p>

      <div id="execSecurityForm" class="space-y-3.5">
        <div class="relative">
          <input
            id="execPinInput"
            type="text"
            style="-webkit-text-security: disc;"
            data-masked="1"
            inputmode="numeric"
            pattern="[0-9]*"
            maxlength="16"
            placeholder="비밀번호 입력"
            autocomplete="off"
            autocorrect="off"
            autocapitalize="off"
            spellcheck="false"
            class="w-full px-4 py-4 pr-20 rounded-2xl border-2 border-slate-300 focus:border-[#1e3a8a] focus:outline-none bg-slate-50 text-slate-900 font-black text-xl tracking-[0.25em] text-center"
          />
          <button
            type="button"
            id="execPinToggleVisBtn"
            class="absolute right-2.5 top-1/2 -translate-y-1/2 px-3 py-1.5 rounded-xl bg-slate-200 hover:bg-slate-300 text-slate-800 font-extrabold text-xs"
          >보기</button>
        </div>

        <div id="execPinErrorMsg" class="hidden rounded-xl bg-red-50 border border-red-300 px-3.5 py-2.5 text-red-700 font-extrabold text-xs text-center">
          비밀번호가 일치하지 않습니다. 다시 확인해 주세요.
        </div>

        <button
          type="button"
          id="execPinSubmitBtn"
          class="w-full py-4 rounded-2xl bg-[#1e3a8a] hover:bg-[#1e40af] active:scale-[0.99] text-white font-black text-base shadow-lg transition"
        >🔓 확인 · 대시보드 열기</button>
      </div>

      <div class="pt-2 border-t border-slate-100 text-center text-xs text-slate-500 font-semibold">
        PC · 안드로이드 · 아이폰(iOS) 통합 보안 리포트
      </div>
    </div>
  </div>
  <div id="resetToast" class="hidden fixed top-4 right-4 z-50 bg-[var(--primary)] text-[var(--primary-foreground)] px-4 py-2 rounded-xl text-xs font-bold border border-[var(--border)]">
    전일자 기준으로 초기화되었습니다.
  </div>

  <!-- 상세 팝업 모달 -->
  <div id="execDetailModal" class="hidden fixed inset-0 z-50 bg-slate-900/65 backdrop-blur-[2px] flex items-center justify-center p-3 md:p-6">
    <div id="execModalDialog" class="bg-[var(--card)] border-2 border-[var(--primary)] rounded-2xl w-full max-w-5xl max-h-[90vh] flex flex-col overflow-hidden shadow-2xl">
      <div class="px-6 py-4 border-b-2 border-[var(--border)] bg-[var(--secondary)]/55 flex flex-wrap items-center justify-between gap-3 shrink-0">
        <div class="flex flex-wrap items-center gap-3">
          <span id="execModalBadge" class="px-3 py-1 rounded-lg bg-[var(--primary)] text-[var(--primary-foreground)] text-sm font-extrabold">상세</span>
          <h2 id="execModalTitle" class="text-lg md:text-xl font-extrabold text-[var(--foreground)]">상세 내역</h2>
          <span id="execModalRange" class="text-sm font-bold text-[var(--muted-foreground)] tabular-nums"></span>
        </div>
        <div class="flex items-center gap-2">
          <button id="execModalJumpBtn" class="hidden"></button>
          <button id="execModalCloseBtn" class="px-4 py-2 rounded-xl bg-[var(--primary)] text-[var(--primary-foreground)] hover:opacity-90 text-sm font-extrabold">✕ 닫기</button>
        </div>
      </div>
      <div class="p-6 overflow-y-auto thin-scroll space-y-4 flex-1 text-sm">
        <div id="execModalKpiGrid" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5"></div>
        <div id="execModalInsightBox" class="hidden"></div>
        <div id="execModalBody" class="space-y-3.5"></div>
      </div>
    </div>
  </div>

  <!-- 데스크톱에서 경영진 모바일 버전 확인 시 표시되는 안드로이드 / iOS 기기 전환 바 -->
  <div id="mobileSimToolbar" class="max-w-[940px] mx-auto mt-2 mb-1 px-4 py-2.5 rounded-2xl bg-[#1e3a8a] text-white items-center justify-between flex-wrap gap-2 text-xs shadow-lg">
    <div class="flex items-center gap-2">
      <span class="px-2.5 py-1 rounded-lg bg-white/15 font-extrabold">📱 경영진 모바일 버전</span>
      <button type="button" data-mdev="android" class="mdev-btn px-3 py-1.5 rounded-xl font-extrabold border border-white/30 hover:bg-white/10 transition">🤖 안드로이드(갤럭시)</button>
      <button type="button" data-mdev="ios" class="mdev-btn px-3 py-1.5 rounded-xl font-extrabold border border-white/30 hover:bg-white/10 transition">🍎 iOS(아이폰)</button>
      <button type="button" data-mdev="tablet" class="mdev-btn px-3 py-1.5 rounded-xl font-extrabold border border-white/30 hover:bg-white/10 transition">📲 폴드·태블릿</button>
    </div>
    <div class="flex items-center gap-2">
      <button type="button" class="open-pwa-guide-btn px-3 py-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white font-extrabold transition">📲 폰 홈화면 추가 안내</button>
      <button type="button" data-vmode-switch="pc" class="px-3.5 py-1.5 rounded-xl bg-white text-[#1e3a8a] font-extrabold transition">🖥️ PC버전으로 전환</button>
    </div>
  </div>
  <div class="app-root-shell max-w-[1680px] mx-auto p-4 md:p-6 flex flex-col gap-4">
    <!-- Hidden stubs for engine compatibility -->
    <div class="hidden" aria-hidden="true">
      <span id="currentMenuPill"></span>
      <span id="periodSub"></span>
      <span id="pageTitle"></span>
      <div id="latestBriefStrip"></div>
      <span id="kpiTotalCmBadge"></span>
      <span id="filterDiffCountBadge"></span>
      <div id="sidebarFilterSummary"></div>
      <button id="sidebarResetBtn" type="button"></button>
      <span id="navProfitBadge"></span>
      <span id="navItemBadge"></span>
      <span id="navKeepBadge"></span>
      <span id="navIssueBadge"></span>
      <span id="navActionBadge"></span>
      <span id="navBuyerBadge"></span>
      <span id="navDailyRegBadge"></span>
      <span id="navIncomingBadge"></span>
      <span id="navOptStockBadge"></span>
      <input id="itemSearch" type="hidden" value="" />
      <select id="itemSort"><option value="tot_amt">tot_amt</option></select>
      <input id="profitItemSearch" type="hidden" value="" />
      <select id="profitItemSort"><option value="cm_desc">cm_desc</option></select>
      <input id="cfgMbComm" type="hidden" value="9.7" />
      <input id="cfgMbChillBox" type="hidden" value="329" />
      <input id="cfgMbFrozBox" type="hidden" value="152" />
      <input id="cfgMbExtra" type="hidden" value="0" />
      <input id="cfgTmComm" type="hidden" value="4.5" />
      <input id="cfgTmBox" type="hidden" value="5000" />
      <input id="cfgTmExtra" type="hidden" value="0" />
      <button id="exportProfitCsvBtn" type="button"></button>
      <button id="resetCostCfgBtn" type="button"></button>
      <button id="tmZeroCostBtn" type="button"></button>
    </div>

    <main class="w-full space-y-4">
      <!-- 1. 상단 헤더 (간결 구성) -->
      <div class="bg-[var(--card)] border border-[var(--border)] border-t-4 border-t-[var(--primary)] rounded-2xl px-5 py-4 flex flex-col xl:flex-row xl:items-center xl:justify-between gap-3">
        <div class="flex flex-wrap items-center gap-3.5">
          <div class="px-3.5 py-2 rounded-xl bg-[var(--primary)] text-[var(--primary-foreground)] font-extrabold text-sm tracking-tight shrink-0">대산F&B</div>
          <h1 class="text-xl md:text-2xl font-extrabold tracking-tight text-[var(--foreground)]">경영진 대시보드</h1>
          <span id="activeRangeBadge" class="px-3 py-1 rounded-lg bg-[var(--secondary)] text-[var(--primary)] text-xs font-extrabold tabular-nums"></span>
          <span id="liveHostBadge" class="hidden px-2.5 py-0.5 text-xs font-extrabold rounded-md border" style="background:color-mix(in srgb, var(--success) 14%, transparent); color:var(--success); border-color:color-mix(in srgb, var(--success) 35%, transparent)">● LIVE</span>
          <span id="liveClockKorean" class="text-xs font-bold text-[var(--muted-foreground)] tabular-nums"></span>
          <span id="syncBadge" class="text-xs text-[var(--muted-foreground)] tabular-nums"></span>
        </div>

        <div class="flex flex-wrap items-center gap-2">
          <div class="inline-flex rounded-xl border-2 border-[var(--primary)] p-0.5 bg-[var(--background)] shrink-0">
            <button type="button" data-vmode-switch="pc" class="vmode-btn px-3 py-1.5 rounded-lg font-extrabold text-xs transition">🖥️ PC버전</button>
            <button type="button" data-vmode-switch="mobile" class="vmode-btn px-3 py-1.5 rounded-lg font-extrabold text-xs transition">📱 모바일(Android·iOS)</button>
          </div>
          <button type="button" id="fontScaleBtn" class="px-3.5 py-2 rounded-xl border-2 border-[var(--primary)] bg-[var(--secondary)] hover:opacity-90 font-extrabold text-xs text-[var(--primary)] transition">글자 확대</button>
          <button id="headerResetBtn" class="px-3.5 py-2 rounded-xl border border-[var(--border)] bg-[var(--card)] font-extrabold text-xs hover:bg-[var(--secondary)] transition">↺ 전일자</button>
          <button id="manualRefreshHostBtn" class="hidden px-3 py-2 rounded-xl border border-[var(--border)] bg-[var(--card)] hover:bg-[var(--secondary)] font-bold text-xs transition">↻ 갱신</button>
          <button id="toggleFilterBtn" class="px-3.5 py-2 rounded-xl border border-[var(--border)] bg-[var(--card)] hover:bg-[var(--secondary)] font-bold text-xs transition">필터 ▼</button>
          <button id="exportDailyCsvBtn" class="px-3.5 py-2 rounded-xl bg-[var(--primary)] text-[var(--primary-foreground)] font-extrabold text-xs hover:opacity-95 transition">CSV</button>
          <button id="themeBtn" class="px-3 py-2 rounded-xl border border-[var(--border)] bg-[var(--card)] hover:bg-[var(--secondary)] font-bold text-xs">🌙 다크</button>
          <button type="button" id="lockSessionBtn" class="hidden px-3.5 py-2 rounded-xl border-2 border-red-700/60 bg-red-50 text-red-800 hover:bg-red-100 font-extrabold text-xs transition">🔒 잠금</button>
        </div>
      </div>

      <!-- 2. 기간 선택 바 (기본: 전일자 기준) -->
      <div id="unifiedPeriodExplorerBar" class="bg-[var(--card)] border border-[var(--border)] rounded-2xl px-4 py-3 text-xs">
        <div class="flex flex-col xl:flex-row xl:items-center justify-between gap-3">
          <div class="flex flex-wrap items-center gap-2 shrink-0">
            <div class="inline-flex flex-wrap rounded-xl border border-[var(--border)] p-1 bg-[var(--background)] gap-1">
              <button data-pmode="day" class="pmode-btn px-3.5 py-1.5 rounded-lg font-extrabold transition">일자</button>
              <button data-pmode="week" class="pmode-btn px-3.5 py-1.5 rounded-lg font-extrabold transition">주간</button>
              <button data-pmode="month" class="pmode-btn px-3.5 py-1.5 rounded-lg font-extrabold transition">월간</button>
              <button data-pmode="year" class="pmode-btn px-3.5 py-1.5 rounded-lg font-extrabold transition">연간</button>
              <button data-pmode="custom" class="pmode-btn px-3.5 py-1.5 rounded-lg font-extrabold transition">기간지정</button>
            </div>
          </div>

          <div class="flex-1 min-w-0">
            <!-- Daily Panel -->
            <div id="panel-day" class="pmode-panel flex flex-wrap items-center gap-2">
              <button id="prevDayBtn" class="px-2.5 py-1.5 rounded-xl border border-[var(--border)] hover:bg-[var(--secondary)] font-bold">◀</button>
              <input id="dayDateInput" type="date" class="bg-[var(--background)] border-2 border-[var(--primary)] rounded-xl px-3 py-1 font-extrabold text-[var(--foreground)] tabular-nums" />
              <select id="daySelect" class="hidden bg-[var(--background)] border border-[var(--border)] rounded-xl px-2.5 py-1.5 text-[var(--foreground)]"></select>
              <button id="nextDayBtn" class="px-2.5 py-1.5 rounded-xl border border-[var(--border)] hover:bg-[var(--secondary)] font-bold">▶</button>
              <div id="globalDayQuickChips" class="flex flex-wrap items-center gap-1.5"></div>
              <div class="flex flex-wrap gap-1">
                <button data-dpreset="recent7" class="dpreset-btn px-2.5 py-1 rounded-lg border border-[var(--border)] hover:bg-[var(--secondary)] font-semibold">7일</button>
                <button data-dpreset="recent14" class="dpreset-btn px-2.5 py-1 rounded-lg border border-[var(--border)] hover:bg-[var(--secondary)] font-semibold">14일</button>
                <button data-dpreset="recent30" class="dpreset-btn px-2.5 py-1 rounded-lg border border-[var(--border)] hover:bg-[var(--secondary)] font-semibold">30일</button>
              </div>
            </div>

            <!-- Weekly Panel -->
            <div id="panel-week" class="pmode-panel hidden flex flex-wrap items-center gap-2">
              <select id="weekMonthFilter" class="bg-[var(--background)] border border-[var(--border)] rounded-xl px-3 py-1.5 font-bold text-[var(--foreground)]"></select>
              <button id="prevWeekBtn" class="px-2.5 py-1.5 rounded-xl border border-[var(--border)] hover:bg-[var(--secondary)] font-bold">◀</button>
              <select id="weekSel" class="bg-[var(--background)] border border-[var(--border)] rounded-xl px-3 py-1.5 font-bold text-[var(--foreground)] min-w-[220px]"></select>
              <button id="nextWeekBtn" class="px-2.5 py-1.5 rounded-xl border border-[var(--border)] hover:bg-[var(--secondary)] font-bold">▶</button>
              <div class="flex flex-wrap gap-1">
                <button data-wpreset="thisWeek" class="wpreset-btn px-2.5 py-1.5 rounded-xl border border-[var(--border)] hover:bg-[var(--secondary)] font-bold">이번주</button>
                <button data-wpreset="lastWeek" class="wpreset-btn px-2.5 py-1.5 rounded-xl border border-[var(--border)] hover:bg-[var(--secondary)] font-bold">지난주</button>
                <button data-wpreset="recent4w" class="wpreset-btn px-2.5 py-1.5 rounded-xl border border-[var(--border)] hover:bg-[var(--secondary)] font-semibold">4주</button>
                <button data-wpreset="recent8w" class="wpreset-btn px-2.5 py-1.5 rounded-xl border border-[var(--border)] hover:bg-[var(--secondary)] font-semibold">8주</button>
              </div>
            </div>

            <!-- Monthly Panel -->
            <div id="panel-month" class="pmode-panel hidden flex flex-wrap items-center gap-2">
              <select id="monthYearSel" class="bg-[var(--background)] border border-[var(--border)] rounded-xl px-3 py-1.5 font-bold text-[var(--foreground)]"></select>
              <button id="prevMonthBtn" class="px-2.5 py-1.5 rounded-xl border border-[var(--border)] hover:bg-[var(--secondary)] font-extrabold">◀</button>
              <div id="monthChipGroup" class="contents"></div>
              <button id="nextMonthBtn" class="px-2.5 py-1.5 rounded-xl border border-[var(--border)] hover:bg-[var(--secondary)] font-extrabold">▶</button>
            </div>

            <!-- Yearly Panel -->
            <div id="panel-year" class="pmode-panel hidden flex flex-wrap items-center gap-2">
              <div id="yearBtnGroup" class="flex flex-wrap gap-2"></div>
            </div>

            <!-- Custom Range Panel -->
            <div id="panel-custom" class="pmode-panel hidden flex flex-wrap items-center gap-2">
              <input id="customStartInput" type="date" class="bg-[var(--background)] border border-[var(--border)] rounded-xl px-3 py-1 font-bold text-[var(--foreground)]" />
              <select id="startSel" class="hidden bg-[var(--background)] border border-[var(--border)] rounded-xl px-2.5 py-1 text-[var(--foreground)]"></select>
              <span class="text-[var(--muted-foreground)] font-bold">~</span>
              <input id="customEndInput" type="date" class="bg-[var(--background)] border border-[var(--border)] rounded-xl px-3 py-1 font-bold text-[var(--foreground)]" />
              <select id="endSel" class="hidden bg-[var(--background)] border border-[var(--border)] rounded-xl px-2.5 py-1 text-[var(--foreground)]"></select>
            </div>
          </div>

          <div class="flex items-center gap-1.5 shrink-0">
            <button id="filterBarResetBtn" class="px-3 py-1.5 rounded-xl border-2 border-[var(--primary)] bg-[var(--background)] hover:bg-[var(--secondary)] font-extrabold text-[var(--primary)] transition">전일자</button>
            <button id="quickThisMonthBtn" type="button" class="px-3 py-1.5 rounded-xl border border-[var(--border)] bg-[var(--background)] hover:bg-[var(--secondary)] font-bold transition">당월</button>
            <button id="quickAllPeriodBtn" type="button" class="px-3 py-1.5 rounded-xl border border-[var(--border)] bg-[var(--background)] hover:bg-[var(--secondary)] font-bold transition">전체</button>
          </div>
        </div>
      </div>

      <!-- 조건 필터 -->
      <div id="globalFilterCard" class="hidden bg-[var(--card)] border border-[var(--border)] rounded-2xl p-4 text-xs">
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5">
          <label class="flex flex-col gap-1">
            <span class="text-[var(--muted-foreground)] font-bold">채널</span>
            <select id="platSel" class="bg-[var(--background)] border border-[var(--border)] rounded-xl px-3 py-2 font-bold text-[var(--foreground)]">
              <option value="all">전체 (미트박스 + 탑미트)</option>
              <option value="0">미트박스</option>
              <option value="1">탑미트</option>
            </select>
          </label>
          <div class="flex flex-col gap-1">
            <span class="text-[var(--muted-foreground)] font-bold">보관상태</span>
            <div class="grid grid-cols-3 gap-1.5">
              <button data-keep="all" class="keep-btn py-2 rounded-xl border border-[var(--border)] font-bold">전체</button>
              <button data-keep="0" class="keep-btn py-2 rounded-xl border border-[var(--border)] font-bold">냉장</button>
              <button data-keep="1" class="keep-btn py-2 rounded-xl border border-[var(--border)] font-bold">냉동</button>
            </div>
          </div>
          <label class="flex flex-col gap-1">
            <span class="text-[var(--muted-foreground)] font-bold">원료돈</span>
            <select id="gradeSel" class="bg-[var(--background)] border border-[var(--border)] rounded-xl px-3 py-2 font-bold text-[var(--foreground)]">
              <option value="all">전체</option>
              <option value="0">일반(한돈)</option>
              <option value="1">암퇘지</option>
            </select>
          </label>
          <label class="flex flex-col gap-1">
            <span class="text-[var(--muted-foreground)] font-bold">표시기준</span>
            <select id="metricSel" class="bg-[var(--background)] border border-[var(--border)] rounded-xl px-3 py-2 font-bold text-[var(--foreground)]">
              <option value="amt">매출액 (원)</option>
              <option value="q">출고박스 (박스)</option>
              <option value="kg">출고중량 (kg)</option>
            </select>
          </label>
        </div>
      </div>

      <!-- 3. 5대 핵심 실적 카드 -->
      <div id="globalKpiStrip" class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-5 gap-4">
        <div class="md:col-span-2 xl:col-span-1 bg-[var(--card)] border border-[var(--border)] border-t-4 border-t-[var(--primary)] rounded-2xl p-4 flex flex-col justify-between">
          <div>
            <div class="flex items-center justify-between gap-2">
              <span class="text-sm font-extrabold text-[var(--primary)]">합산 매출</span>
              <span id="kpiTotalBoxBadge" class="px-2 py-0.5 rounded-md bg-[var(--secondary)] text-xs font-extrabold tabular-nums text-[var(--foreground)]">-</span>
            </div>
            <div id="kpiTotalAmt" class="text-[1.6rem] 2xl:text-[1.8rem] font-extrabold tabular-nums tracking-tight text-[var(--foreground)] mt-1.5 leading-tight">-</div>
            <div id="kpiTotalSub" class="text-xs font-semibold text-[var(--muted-foreground)] mt-1 leading-snug">-</div>
          </div>
          <div class="w-full h-2 rounded-full bg-[var(--secondary)] overflow-hidden mt-3">
            <div id="kpiTotBar" class="h-full rounded-full neon-bar-emerald" style="width:100%"></div>
          </div>
        </div>

        <div class="bg-[var(--card)] border border-[var(--border)] border-t-4 rounded-2xl p-4 flex flex-col justify-between" style="border-top-color:var(--chart-1)">
          <div>
            <div class="flex items-center justify-between gap-2">
              <span class="text-sm font-extrabold" style="color:var(--chart-1)">■ 미트박스</span>
              <span id="kpiMbShare" class="px-2 py-0.5 rounded-md bg-[var(--secondary)] text-xs font-extrabold text-[var(--foreground)] tabular-nums">-</span>
            </div>
            <div id="kpiMbAmt" class="text-[1.5rem] 2xl:text-[1.7rem] font-extrabold tabular-nums tracking-tight mt-1.5 leading-tight" style="color:var(--chart-1)">-</div>
            <div id="kpiMbSub" class="text-xs font-semibold text-[var(--muted-foreground)] mt-1 leading-snug">-</div>
          </div>
          <div class="w-full h-2 rounded-full bg-[var(--secondary)] overflow-hidden mt-3">
            <div id="kpiMbBar" class="h-full rounded-full neon-bar-cyan" style="width:60%"></div>
          </div>
        </div>

        <div class="bg-[var(--card)] border border-[var(--border)] border-t-4 rounded-2xl p-4 flex flex-col justify-between" style="border-top-color:var(--chart-2)">
          <div>
            <div class="flex items-center justify-between gap-2">
              <span class="text-sm font-extrabold" style="color:var(--chart-2)">■ 탑미트</span>
              <span id="kpiTmShare" class="px-2 py-0.5 rounded-md bg-[var(--secondary)] text-xs font-extrabold text-[var(--foreground)] tabular-nums">-</span>
            </div>
            <div id="kpiTmAmt" class="text-[1.5rem] 2xl:text-[1.7rem] font-extrabold tabular-nums tracking-tight mt-1.5 leading-tight" style="color:var(--chart-2)">-</div>
            <div id="kpiTmSub" class="text-xs font-semibold text-[var(--muted-foreground)] mt-1 leading-snug">-</div>
          </div>
          <div class="w-full h-2 rounded-full bg-[var(--secondary)] overflow-hidden mt-3">
            <div id="kpiTmBar" class="h-full rounded-full neon-bar-pink" style="width:40%"></div>
          </div>
        </div>

        <div class="bg-[var(--card)] border border-[var(--border)] border-t-4 rounded-2xl p-4 flex flex-col justify-between" style="border-top-color:var(--chart-3)">
          <div>
            <div class="flex items-center justify-between gap-2">
              <span class="text-sm font-extrabold" style="color:var(--chart-3)">냉장 출고</span>
              <span id="kpiChillShare" class="px-2 py-0.5 rounded-md bg-[var(--secondary)] text-xs font-extrabold text-[var(--foreground)] tabular-nums">-</span>
            </div>
            <div id="kpiChillAmt" class="text-[1.5rem] 2xl:text-[1.7rem] font-extrabold tabular-nums tracking-tight text-[var(--foreground)] mt-1.5 leading-tight">-</div>
            <div id="kpiChillSub" class="text-xs font-semibold text-[var(--muted-foreground)] mt-1 leading-snug">-</div>
          </div>
          <div class="w-full h-2 rounded-full bg-[var(--secondary)] overflow-hidden mt-3">
            <div id="kpiChillBar" class="h-full rounded-full neon-bar-chill" style="width:75%"></div>
          </div>
        </div>

        <div class="bg-[var(--card)] border border-[var(--border)] border-t-4 rounded-2xl p-4 flex flex-col justify-between" style="border-top-color:var(--chart-4)">
          <div>
            <div class="flex items-center justify-between gap-2">
              <span class="text-sm font-extrabold" style="color:var(--chart-4)">냉동 출고</span>
              <span id="kpiFrozShare" class="px-2 py-0.5 rounded-md bg-[var(--secondary)] text-xs font-extrabold text-[var(--foreground)] tabular-nums">-</span>
            </div>
            <div id="kpiFrozAmt" class="text-[1.5rem] 2xl:text-[1.7rem] font-extrabold tabular-nums tracking-tight text-[var(--foreground)] mt-1.5 leading-tight">-</div>
            <div id="kpiFrozSub" class="text-xs font-semibold text-[var(--muted-foreground)] mt-1 leading-snug">-</div>
          </div>
          <div class="w-full h-2 rounded-full bg-[var(--secondary)] overflow-hidden mt-3">
            <div id="kpiFrozBar" class="h-full rounded-full neon-bar-froz" style="width:25%"></div>
          </div>
        </div>
      </div>

      <!-- 품목 필터 배너 -->
      <div id="drillBanner" class="hidden bg-[var(--secondary)] border-2 border-[var(--primary)] rounded-2xl px-4 py-2.5 flex flex-wrap items-center justify-between gap-2 text-sm">
        <div class="flex items-center gap-2">
          <span class="px-2.5 py-0.5 rounded-lg bg-[var(--primary)] text-[var(--primary-foreground)] font-extrabold text-xs">품목 필터</span>
          <span id="drillName" class="font-extrabold text-base text-[var(--foreground)]"></span>
        </div>
        <button id="resetDrillBtn" class="px-3.5 py-1 rounded-xl bg-[var(--card)] border border-[var(--primary)] text-[var(--primary)] font-extrabold text-xs">✕ 해제</button>
      </div>

      <!-- 4. 메인 보드 -->
      <section id="view-overview" class="space-y-4">
        <!-- 보기 탭 -->
        <div class="flex flex-wrap items-center justify-end gap-1.5 text-xs">
          <button data-tab="daily" class="tab-btn px-4 py-2 rounded-xl font-extrabold">대시보드</button>
          <button data-tab="table" class="tab-btn px-4 py-2 rounded-xl font-extrabold">기간별 표</button>
          <button data-tab="monthly" class="tab-btn px-4 py-2 rounded-xl font-extrabold">월별 표</button>
          <button data-tab="heatmap" class="tab-btn px-4 py-2 rounded-xl font-extrabold">품목×기간 표</button>
        </div>

        <!-- 탭 1: 핵심 차트 보드 -->
        <div id="tab-daily" class="space-y-4">
          <!-- [1행] 미트박스 · 탑미트 출고 추이 -->
          <div class="bg-[var(--card)] border border-[var(--border)] rounded-2xl p-5 space-y-3">
            <div class="flex flex-wrap items-center justify-between gap-2.5">
              <h2 id="dailyChartTitle" class="text-base md:text-lg font-extrabold text-[var(--foreground)]">출고 추이</h2>
              <div class="flex flex-wrap items-center gap-2 text-xs">
                <span class="inline-flex items-center gap-1.5 font-extrabold px-2.5 py-1 rounded-lg bg-[var(--secondary)]/60" style="color:var(--chart-1)"><span class="inline-block w-3 h-3 rounded-sm" style="background:var(--chart-1)"></span>미트박스</span>
                <span class="inline-flex items-center gap-1.5 font-extrabold px-2.5 py-1 rounded-lg bg-[var(--secondary)]/60" style="color:var(--chart-2)"><span class="inline-block w-3 h-3 rounded-sm" style="background:var(--chart-2)"></span>탑미트</span>
                <div class="flex rounded-xl border border-[var(--border)] overflow-hidden">
                  <button data-cgran="year" class="cgran-btn px-3 py-1 font-bold">연간</button>
                  <button data-cgran="month" class="cgran-btn px-3 py-1 font-bold">월간</button>
                  <button data-cgran="week" class="cgran-btn px-3 py-1 font-bold">주간</button>
                  <button data-cgran="day" class="cgran-btn px-3 py-1 font-bold">일간</button>
                </div>
                <div class="flex rounded-xl border border-[var(--border)] overflow-hidden">
                  <button data-cmode="grouped" class="cmode-btn px-2.5 py-1 font-bold">비교</button>
                  <button data-cmode="stacked" class="cmode-btn px-2.5 py-1 font-bold">합산</button>
                </div>
                <div class="flex rounded-xl border border-[var(--border)] overflow-hidden">
                  <button data-cstyle="bar" class="cstyle-btn px-2.5 py-1 font-bold">막대</button>
                  <button data-cstyle="spline" class="cstyle-btn px-2.5 py-1 font-bold">선형</button>
                </div>
              </div>
            </div>
            <div class="relative w-full h-[290px]">
              <canvas id="dailyCanvas" class="w-full h-full cursor-pointer"></canvas>
              <div id="chartTip" class="hidden pointer-events-none absolute z-20 bg-[var(--card)] border-2 border-[var(--primary)] shadow-xl rounded-xl px-4 py-2.5 text-xs min-w-[240px]"></div>
            </div>
          </div>

          <!-- [2행] 한돈 지육시세 (연간 · 월간 · 주간 · 일간) -->
          <div class="bg-[var(--card)] border border-[var(--border)] rounded-2xl p-5 space-y-3.5">
            <div class="flex flex-wrap items-center justify-between gap-2.5">
              <div class="flex flex-wrap items-center gap-2.5">
                <h2 class="text-base md:text-lg font-extrabold text-[var(--foreground)]">한돈 지육시세 (원/kg)</h2>
                <span id="execCarcassRangeBadge" class="px-2.5 py-0.5 rounded-lg bg-[var(--secondary)] text-xs font-bold tabular-nums text-[var(--muted-foreground)]"></span>
              </div>
              <div class="flex flex-wrap items-center gap-2 text-xs">
                <div class="flex rounded-xl border border-[var(--border)] overflow-hidden">
                  <button type="button" data-scgran="YEAR" class="scgran-btn px-3 py-1 font-extrabold">연간</button>
                  <button type="button" data-scgran="MONTH" class="scgran-btn px-3 py-1 font-extrabold">월간</button>
                  <button type="button" data-scgran="WEEK" class="scgran-btn px-3 py-1 font-extrabold">주간</button>
                  <button type="button" data-scgran="DAY" class="scgran-btn px-3 py-1 font-extrabold">일간</button>
                </div>
                <div class="flex rounded-xl border border-[var(--border)] overflow-hidden">
                  <button type="button" data-scpreset="1M" class="scpreset-btn px-2.5 py-1 font-bold">1개월</button>
                  <button type="button" data-scpreset="3M" class="scpreset-btn px-2.5 py-1 font-bold">3개월</button>
                  <button type="button" data-scpreset="2026" class="scpreset-btn px-2.5 py-1 font-bold">2026</button>
                  <button type="button" data-scpreset="2025" class="scpreset-btn px-2.5 py-1 font-bold">2025</button>
                  <button type="button" data-scpreset="ALL" class="scpreset-btn px-2.5 py-1 font-bold">전체</button>
                </div>
                <select id="execCarcassMetricSel" class="bg-[var(--background)] border border-[var(--border)] rounded-xl px-2.5 py-1 font-bold text-[var(--foreground)]">
                  <option value="ex">제주제외 표준</option>
                  <option value="nat">전국평균</option>
                  <option value="g1p">1+등급</option>
                  <option value="g1">1등급</option>
                  <option value="g2">2등급</option>
                  <option value="ALL">전등급 비교</option>
                </select>
              </div>
            </div>

            <div id="execCarcassKpiStrip" class="grid grid-cols-2 lg:grid-cols-4 gap-3 text-xs tabular-nums"></div>

            <div class="relative w-full h-[270px]">
              <canvas id="execCarcassCanvas" class="w-full h-full"></canvas>
              <div id="execCarcassTip" class="hidden pointer-events-none absolute z-20 bg-[var(--card)] border-2 border-[var(--primary)] shadow-xl rounded-xl px-3.5 py-2.5 text-xs min-w-[230px]"></div>
            </div>
          </div>

          <!-- [3행] 구매자 지역 분포 -->
          <div class="bg-[var(--card)] border border-[var(--border)] rounded-2xl p-5 space-y-3.5">
            <div class="flex flex-wrap items-center justify-between gap-2.5">
              <div class="flex flex-wrap items-center gap-2.5">
                <h2 class="text-base md:text-lg font-extrabold text-[var(--foreground)]">구매자 지역 분포</h2>
                <span id="execRegionSelPill" class="px-2.5 py-0.5 rounded-lg bg-[var(--secondary)] text-xs font-extrabold text-[var(--primary)]">전국 17개 시·도</span>
                <button id="execRegionClearSidoBtn" type="button" class="hidden px-2.5 py-0.5 rounded-lg border border-[var(--primary)] text-xs font-extrabold text-[var(--primary)] hover:bg-[var(--secondary)]">← 전국 보기</button>
              </div>
              <div class="flex flex-wrap items-center gap-2 text-xs">
                <div class="flex rounded-xl border border-[var(--border)] overflow-hidden">
                  <button type="button" data-rscope="period" class="rscope-btn px-3 py-1 font-extrabold">조회기간 출고</button>
                  <button type="button" data-rscope="all" class="rscope-btn px-3 py-1 font-extrabold">전체 거래처</button>
                </div>
                <div class="flex rounded-xl border border-[var(--border)] overflow-hidden">
                  <button type="button" data-rmetric="sales" class="rmetric-btn px-2.5 py-1 font-bold">매출</button>
                  <button type="button" data-rmetric="qty" class="rmetric-btn px-2.5 py-1 font-bold">박스</button>
                  <button type="button" data-rmetric="cnt" class="rmetric-btn px-2.5 py-1 font-bold">거래처수</button>
                </div>
              </div>
            </div>

            <div class="grid grid-cols-1 xl:grid-cols-12 gap-5 items-start">
              <div class="xl:col-span-5 flex flex-col gap-3">
                <div id="execKoreaMapStage" class="relative w-full h-[430px] rounded-xl bg-[var(--background)] border border-[var(--border)] flex items-center justify-center overflow-hidden p-2">
                  <svg id="execKoreaMapSvg" viewBox="30 15 440 615" class="w-full h-full max-w-[380px] select-none"></svg>
                  <div id="execKoreaMapTip" class="hidden pointer-events-none absolute z-20 bg-[var(--card)] border-2 border-[var(--primary)] shadow-xl rounded-xl px-3 py-2 text-xs min-w-[180px]"></div>
                </div>
                <div id="execRegionBlocStrip" class="grid grid-cols-2 sm:grid-cols-5 gap-2 text-xs tabular-nums"></div>
              </div>

              <div class="xl:col-span-7 flex flex-col gap-3">
                <div id="execRegionTopStrip" class="grid grid-cols-1 sm:grid-cols-3 gap-2.5 text-xs tabular-nums"></div>
                <div id="execRegionRankList" class="space-y-1.5 max-h-[435px] overflow-y-auto thin-scroll pr-1 text-xs tabular-nums"></div>
              </div>
            </div>
          </div>

          <!-- [4행 2열] 판매채널·냉장냉동 비중 + 주력 TOP 8 품목 비교 -->
          <div class="grid grid-cols-1 xl:grid-cols-2 gap-4">
            <div class="bg-[var(--card)] border border-[var(--border)] rounded-2xl p-5 flex flex-col justify-between gap-3">
              <h3 class="text-base md:text-lg font-extrabold">채널 · 냉장/냉동 비중</h3>
              <div class="relative w-full h-[220px]">
                <canvas id="overviewDualDonutCanvas" class="w-full h-full"></canvas>
              </div>
              <div id="dualDonutLegend" class="grid grid-cols-2 gap-2 text-xs tabular-nums"></div>
            </div>

            <div class="bg-[var(--card)] border border-[var(--border)] rounded-2xl p-5 space-y-3">
              <h3 class="text-base md:text-lg font-extrabold truncate">주력 TOP 8 품목 비교</h3>
              <div class="relative w-full h-[295px]">
                <canvas id="overviewButterflyCanvas" class="w-full h-full cursor-pointer"></canvas>
              </div>
            </div>
          </div>

          <!-- [5행 2열] 상위 80% 품목 집중도 + 최근 30일 증감 품목 -->
          <div class="grid grid-cols-1 xl:grid-cols-2 gap-4">
            <div class="bg-[var(--card)] border border-[var(--border)] rounded-2xl p-5 space-y-3">
              <div class="flex flex-wrap items-center justify-between gap-2">
                <h3 class="text-base md:text-lg font-extrabold">주력 품목 집중도 (상위 80%)</h3>
                <span id="pareto80Badge" class="px-2.5 py-0.5 rounded-lg bg-[var(--secondary)] text-xs font-extrabold tabular-nums text-[var(--primary)]"></span>
              </div>
              <div class="relative w-full h-[290px]">
                <canvas id="execParetoCanvas" class="w-full h-full"></canvas>
              </div>
            </div>

            <div class="bg-[var(--card)] border border-[var(--border)] rounded-2xl p-5 space-y-3">
              <h3 class="text-base md:text-lg font-extrabold">최근 30일 급증 · 급감 품목</h3>
              <div class="relative w-full h-[290px]">
                <canvas id="execMomGrowthCanvas" class="w-full h-full"></canvas>
              </div>
            </div>
          </div>

          <!-- [6행] 요일별 평균 출고 · 배송수단 비중 -->
          <div class="bg-[var(--card)] border border-[var(--border)] rounded-2xl p-5 space-y-3">
            <div class="flex flex-wrap items-center justify-between gap-2">
              <h3 class="text-base md:text-lg font-extrabold">요일별 평균 출고 · 배송수단 비중</h3>
              <span id="weekdayPeakSub" class="px-2.5 py-0.5 rounded-lg bg-[var(--secondary)] text-xs font-extrabold text-[var(--primary)]"></span>
            </div>
            <div class="relative w-full h-[215px]">
              <canvas id="overviewWeekdayCanvas" class="w-full h-full"></canvas>
            </div>
            <div id="overviewLogisticsStrip" class="space-y-2 text-xs pt-2 border-t border-[var(--border)]"></div>
          </div>
        </div>

        <!-- 탭 2: 기간별 수치표 -->
        <div id="tab-table" class="hidden space-y-4">
          <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
            <div class="bg-[var(--card)] border border-[var(--border)] rounded-2xl p-5 space-y-3">
              <div class="flex items-center justify-between">
                <h3 class="text-base font-extrabold" style="color:var(--chart-1)">■ 미트박스 TOP 10</h3>
                <span id="mbKeepBadge" class="text-xs font-bold text-[var(--muted-foreground)] tabular-nums"></span>
              </div>
              <div id="mbTopList" class="space-y-2 max-h-[360px] overflow-y-auto thin-scroll pr-1"></div>
            </div>
            <div class="bg-[var(--card)] border border-[var(--border)] rounded-2xl p-5 space-y-3">
              <div class="flex items-center justify-between">
                <h3 class="text-base font-extrabold" style="color:var(--chart-2)">■ 탑미트 TOP 10</h3>
                <span id="tmKeepBadge" class="text-xs font-bold text-[var(--muted-foreground)] tabular-nums"></span>
              </div>
              <div id="tmTopList" class="space-y-2 max-h-[360px] overflow-y-auto thin-scroll pr-1"></div>
            </div>
          </div>

          <div class="bg-[var(--card)] border border-[var(--border)] rounded-2xl p-5 space-y-3">
            <h3 id="periodCompareTitle" class="text-base md:text-lg font-extrabold">기간별 출고 상세표</h3>
            <div class="overflow-x-auto thin-scroll">
              <table class="w-full text-xs border-collapse tabular-nums">
                <thead>
                  <tr class="border-b-2 border-[var(--border)]">
                    <th id="periodColTh" class="px-3 text-center">기간</th>
                    <th class="px-3 text-right">합산 매출(원)</th>
                    <th class="px-3 text-right">합산 박스</th>
                    <th class="px-3 text-right" style="color:var(--chart-1)">미트박스 매출</th>
                    <th class="px-3 text-right">미트박스(냉장 / 냉동)</th>
                    <th class="px-3 text-right">미트박스 박스</th>
                    <th class="px-3 text-right" style="color:var(--chart-2)">탑미트 매출</th>
                    <th class="px-3 text-right">탑미트(냉장 / 냉동)</th>
                    <th class="px-3 text-right">탑미트 박스</th>
                    <th class="px-3 text-left min-w-[140px]">채널 비중</th>
                  </tr>
                </thead>
                <tbody id="dailyCompareBody"></tbody>
                <tfoot id="dailyCompareFoot"></tfoot>
              </table>
            </div>
          </div>
        </div>

        <!-- 탭 3: 월별 정산표 -->
        <div id="tab-monthly" class="hidden bg-[var(--card)] border border-[var(--border)] rounded-2xl p-5 space-y-3">
          <h2 class="text-base md:text-lg font-extrabold">월별 출고 정산표</h2>
          <div class="overflow-x-auto thin-scroll">
            <table class="w-full text-xs border-collapse tabular-nums">
              <thead>
                <tr class="border-b-2 border-[var(--border)]">
                  <th class="px-3 text-center">출고년월</th>
                  <th class="px-3 text-right">합산 매출(원)</th>
                  <th class="px-3 text-right">일평균 매출</th>
                  <th class="px-3 text-right">합산 박스</th>
                  <th class="px-3 text-right">합산 중량(kg)</th>
                  <th class="px-3 text-right" style="color:var(--chart-1)">미트박스 매출</th>
                  <th class="px-3 text-right">미트박스(냉장/냉동)</th>
                  <th class="px-3 text-right" style="color:var(--chart-2)">탑미트 매출</th>
                  <th class="px-3 text-right">탑미트(냉장/냉동)</th>
                  <th class="px-3 text-right">미트박스 : 탑미트</th>
                </tr>
              </thead>
              <tbody id="monthlyBody"></tbody>
              <tfoot id="monthlyFoot"></tfoot>
            </table>
          </div>
        </div>

        <!-- 탭 4: 품목×기간 색상표 -->
        <div id="tab-heatmap" class="hidden bg-[var(--card)] border border-[var(--border)] rounded-2xl p-5 space-y-3">
          <div>
            <h2 class="text-base md:text-lg font-extrabold">품목 × 기간 실적표</h2>
            <p id="heatmapSub" class="hidden text-xs font-semibold text-[var(--muted-foreground)] mt-1"></p>
          </div>
          <div class="overflow-x-auto thin-scroll">
            <table id="heatmapTable" class="w-full text-xs border-collapse tabular-nums"></table>
          </div>
        </div>
      </section>

    </main>
  </div>

  <!-- 경영진 모바일 전용 하단 고정 큰글자 탭바 (Android / iOS) -->
  <nav id="mobileBottomTabBar" class="fixed z-40 items-center justify-around px-1.5 pt-2 pb-2.5 text-xs font-extrabold select-none">
    <button type="button" data-mob-etab="daily" class="mob-tab-btn flex-1 flex flex-col items-center gap-0.5 py-1">
      <span class="mob-tab-ico text-lg leading-none">📊</span>
      <span>차트보드</span>
    </button>
    <button type="button" data-mob-etab="table" class="mob-tab-btn flex-1 flex flex-col items-center gap-0.5 py-1">
      <span class="mob-tab-ico text-lg leading-none">📋</span>
      <span>기간별표</span>
    </button>
    <button type="button" data-mob-etab="monthly" class="mob-tab-btn flex-1 flex flex-col items-center gap-0.5 py-1">
      <span class="mob-tab-ico text-lg leading-none">📅</span>
      <span>월별표</span>
    </button>
    <button type="button" data-mob-etab="heatmap" class="mob-tab-btn flex-1 flex flex-col items-center gap-0.5 py-1">
      <span class="mob-tab-ico text-lg leading-none">🟦</span>
      <span>품목표</span>
    </button>
    <button type="button" id="mobFontQuickBtn" class="mob-tab-btn flex-1 flex flex-col items-center gap-0.5 py-1 text-[var(--primary)]">
      <span class="mob-tab-ico text-lg leading-none">🔍</span>
      <span>글자확대</span>
    </button>
  </nav>

  <!-- 안드로이드 / iOS 홈화면 웹앱(PWA) 설치 안내 모달 -->
  <div id="mobilePwaModal" class="fixed inset-0 z-50 bg-slate-900/70 backdrop-blur-sm items-center justify-center p-4">
    <div class="bg-[var(--card)] border-2 border-[var(--primary)] rounded-2xl max-w-md w-full p-5 space-y-3.5 text-xs shadow-2xl">
      <div class="flex items-center justify-between border-b border-[var(--border)] pb-2.5">
        <h3 class="text-base font-extrabold text-[var(--foreground)]">📲 스마트폰 홈화면 아이콘 추가 안내</h3>
        <button type="button" id="closePwaGuideBtn" class="px-3 py-1.5 rounded-xl bg-[var(--primary)] text-white font-extrabold">✕ 닫기</button>
      </div>
      <div class="p-3.5 rounded-xl bg-[var(--background)] border border-[var(--border)] space-y-1.5">
        <div class="font-extrabold text-sm" style="color:var(--success)">🤖 안드로이드 (갤럭시 크롬 / 삼성 인터넷)</div>
        <div>1. 휴대폰에서 경영진 모바일 대시보드 열기</div>
        <div>2. 우측 상단 <b>[⋮]</b> 또는 하단 <b>[≡]</b> 메뉴 터치</div>
        <div>3. <b>[홈 화면에 추가]</b> 선택 시 휴대폰 바탕화면에 바로가기 앱 생성</div>
      </div>
      <div class="p-3.5 rounded-xl bg-[var(--background)] border border-[var(--border)] space-y-1.5">
        <div class="font-extrabold text-sm" style="color:var(--chart-1)">🍎 아이폰 · 아이패드 (iOS Safari)</div>
        <div>1. Safari 브라우저로 경영진 대시보드 열기</div>
        <div>2. 하단 가운데 <b>[공유 아이콘(□↑)]</b> 터치</div>
        <div>3. <b>[홈 화면에 추가]</b> 선택 시 전체화면 전용 앱으로 실행</div>
      </div>
    </div>
  </div>

  <script>
    // 50~60대 경영진 친화 정통 비즈니스 컬러 테마 (기본: 밝고 선명한 네이비&화이트 보고서 모드)
    function applyStandaloneThemeFallback(forceDark = null) {
      const root = document.documentElement;
      if (forceDark !== null) {
        root.classList.toggle('dark', forceDark);
        try { localStorage.setItem('daesan_exec_dark_v2', forceDark ? '1' : '0'); } catch {}
      } else {
        try {
          const savedDark = localStorage.getItem('daesan_exec_dark_v2') === '1';
          root.classList.toggle('dark', savedDark);
        } catch {
          root.classList.remove('dark');
        }
      }
      root.classList.remove('solorise-neon');
      root.dataset.standaloneTheme = '1';
      const isDark = root.classList.contains('dark');
      const vars = isDark ? {
        '--background': '#0f172a', '--card': '#1e293b', '--sidebar': '#1e293b', '--border': '#334155',
        '--foreground': '#f8fafc', '--muted-foreground': '#cbd5e1', '--placeholder': '#94a3b8',
        '--primary': '#2563eb', '--primary-foreground': '#ffffff', '--secondary': '#334155', '--secondary-foreground': '#f8fafc',
        '--success': '#10b981', '--warning': '#f59e0b', '--error': '#ef4444',
        '--chart-1': '#38bdf8', '--chart-2': '#f59e0b', '--chart-3': '#22d3ee', '--chart-4': '#818cf8'
      } : {
        '--background': '#eef2f6', '--card': '#ffffff', '--sidebar': '#ffffff', '--border': '#cbd5e1',
        '--foreground': '#0f172a', '--muted-foreground': '#334155', '--placeholder': '#64748b',
        '--primary': '#1e3a8a', '--primary-foreground': '#ffffff', '--secondary': '#e2e8f0', '--secondary-foreground': '#0f172a',
        '--success': '#047857', '--warning': '#b45309', '--error': '#b91c1c',
        '--chart-1': '#1d4ed8', '--chart-2': '#d97706', '--chart-3': '#0284c7', '--chart-4': '#4338ca'
      };
      Object.entries(vars).forEach(([k, v]) => root.style.setProperty(k, v));
      const tBtn = document.getElementById('themeBtn');
      if (tBtn) tBtn.textContent = isDark ? '☀️ 라이트' : '🌙 다크';
    }
    applyStandaloneThemeFallback();

    function initFontScaleControl() {
      const root = document.documentElement;
      const syncBtn = () => {
        const btn = document.getElementById('fontScaleBtn');
        const isXl = root.classList.contains('exec-font-xl');
        if (btn) btn.textContent = isXl ? '기본 크기' : '글자 확대';
      };
      try {
        if (localStorage.getItem('daesan_exec_font_xl') === '1') root.classList.add('exec-font-xl');
      } catch {}
      window.addEventListener('DOMContentLoaded', syncBtn);
      setTimeout(() => {
        syncBtn();
        document.getElementById('fontScaleBtn')?.addEventListener('click', () => {
          const nextXl = !root.classList.contains('exec-font-xl');
          root.classList.toggle('exec-font-xl', nextXl);
          try { localStorage.setItem('daesan_exec_font_xl', nextXl ? '1' : '0'); } catch {}
          syncBtn();
          if (typeof renderAll === 'function') renderAll();
        });
      }, 0);
    }
    initFontScaleControl();

    function updateLiveClock() {
      const now = new Date();
      const daysKo = ['일', '월', '화', '수', '목', '금', '토'];
      const yyyy = now.getFullYear();
      const mm = String(now.getMonth() + 1).padStart(2, '0');
      const dd = String(now.getDate()).padStart(2, '0');
      const hh = String(now.getHours()).padStart(2, '0');
      const mi = String(now.getMinutes()).padStart(2, '0');
      const elKo = document.getElementById('liveClockKorean');
      if (elKo) elKo.textContent = `${yyyy}.${mm}.${dd}(${daysKo[now.getDay()]}) ${hh}:${mi}`;
    }
    updateLiveClock();
    setInterval(updateLiveClock, 15000);

    const __RAW_INLINE_DATA__ = __DATA_JSON__;
    const __ENC_BUNDLE__ = __ENC_BUNDLE_JSON__;

    function bootExecutiveDashboard(DATA) {
    document.title = '대산에프앤비 경영진 대시보드 (PC · 모바일)';
    const WEEKDAYS = ['일', '월', '화', '수', '목', '금', '토'];
    const years = Array.from(new Set(DATA.dates.map(d => d.slice(0, 4)))).sort();
    const months = Array.from(new Set(DATA.dates.map(d => d.slice(0, 7)))).sort();
    const latestYear = years[years.length - 1];

    function getMondayYmd(ymd) {
      const [y, mo, da] = ymd.split('-').map(Number);
      const dt = new Date(y, mo - 1, da);
      const monOffset = (dt.getDay() + 6) % 7;
      const mon = new Date(y, mo - 1, da - monOffset);
      return `${mon.getFullYear()}-${String(mon.getMonth() + 1).padStart(2, '0')}-${String(mon.getDate()).padStart(2, '0')}`;
    }

    const weeks = (() => {
      const wMap = new Map();
      DATA.dates.forEach((d, idx) => {
        const monKey = getMondayYmd(d);
        let w = wMap.get(monKey);
        if (!w) {
          w = { key: monKey, startIdx: idx, endIdx: idx, startDate: d, endDate: d };
          wMap.set(monKey, w);
        } else {
          w.endIdx = idx;
          w.endDate = d;
        }
      });
      const list = Array.from(wMap.values());
      const monthWeekSeq = {};
      list.forEach(w => {
        const ym = w.endDate.slice(0, 7);
        w.ym = ym;
        monthWeekSeq[ym] = (monthWeekSeq[ym] || 0) + 1;
        w.weekNo = monthWeekSeq[ym];
        w.label = `${ym}월 ${w.weekNo}주차 (${w.startDate.slice(5)} ~ ${w.endDate.slice(5)})`;
      });
      return list;
    })();

    const NAV_META = {
      overview: { pill: '출고 · 매출 · 순이익 통합 보고', title: '미트박스 · 탑미트 누적 매출 및 품목별(냉장/냉동) 통합 관제' },
      profit: { pill: '2. 플랫폼별 공헌이익', title: '미트박스(수수료 9.7% · 냉장329원 · 냉동152원/박스) vs 탑미트 공헌이익 분석' },
      items: { pill: '3. 품목별 분석', title: '품목 포트폴리오 · 원료돈 경쟁력 · 채널 단가격차 및 미입점 분석' },
      keeping: { pill: '4. 보관방법 분석', title: '냉장 vs 냉동 물량·매출 비대칭 · 냉동전환 감가율 · 물류수단 분석' },
      buyers: { pill: '5. 구매자지역분포', title: '미트박스 구매자관리 분석 및 대한민국 도·시 지역별 거래처 분포 관제' },
      daily_region: { pill: '6. 일별 지역상품 분포', title: '매일 어떤 상품이 어느 지역(도·시 / 시·군·구)으로 출고되는지 실시간 추적 관제' },
      incoming: { pill: '7. 미트박스 입고관리', title: '미트박스 [SCM] 입고완료(PA02) 기준 연간 · 월간 · 주간 · 일간 입고 및 수불·잔여재고 통합 관리' },
      opt_stock: { pill: '8. 옵션별 입출고관리', title: '미트박스 옵션번호(itemSeq) 기준 [입고관리 vs 현황판 출고현황] 수불 대조 및 실시간 현재고 통합 관제' },
      issues: { pill: '9. 이슈사항', title: '데이터 기반 4대 핵심 운영 이슈 진단 (결품·급감·저단가물류·클레임)' },
      actions: { pill: '10. 대응방안 제안', title: '이슈별 맞춤 실행 전략 및 기대 수익 시뮬레이션 로드맵' }
    };

    const DEFAULT_COST_CFG = {
      mbCommPct: 9.7,
      mbChillBoxFee: 329,
      mbFrozBoxFee: 152,
      mbExtraBox: 0,
      tmCommPct: 4.5,
      tmBoxFee: 5000,
      tmExtraBox: 0
    };

    function findLatestActiveIdx() {
      const activeSet = new Set();
      for (const r of DATA.rows) {
        if (r[2] !== 0 || r[4] !== 0) activeSet.add(r[0]);
      }
      for (let i = DATA.dates.length - 1; i >= 0; i--) {
        if (activeSet.has(i)) return i;
      }
      return DATA.dates.length - 1;
    }

    function findDefaultPrevDayIdx() {
      const activeSet = new Set();
      for (const r of DATA.rows) {
        if (r[2] !== 0 || r[4] !== 0) activeSet.add(r[0]);
      }
      const kstNow = new Date(Date.now() + 9 * 3600 * 1000);
      kstNow.setUTCDate(kstNow.getUTCDate() - 1);
      const yStr = kstNow.toISOString().slice(0, 10);
      const targetStr = DATA.meta?.default_date && DATA.meta.default_date <= yStr ? DATA.meta.default_date : yStr;
      for (let i = DATA.dates.length - 1; i >= 0; i--) {
        if (DATA.dates[i] <= targetStr && activeSet.has(i)) return i;
      }
      return findLatestActiveIdx();
    }

    const DEFAULT_PREV_IDX = findDefaultPrevDayIdx();

    const state = {
      nav: 'overview',
      filterCollapsed: true,
      pmode: 'day',
      buyerYearOverride: null,
      selectedYear: 'all',
      selectedMonth: 'all',
      selectedWeekKey: '__ALL_WEEKS__',
      startIdx: DEFAULT_PREV_IDX,
      endIdx: DEFAULT_PREV_IDX,
      plat: 'all',
      keep: 'all',
      grade: 'all',
      metric: 'amt',
      chartMode: 'grouped',
      chartStyle: 'bar',
      chartGran: 'day',
      tab: 'daily',
      selectedPart: null,
      search: '',
      sortBy: 'tot_amt',
      profitSearch: '',
      profitSort: 'cm_desc',
      ...DEFAULT_COST_CFG,
      hitZones: [],
      profitHitZones: [],
      bubbleHits: [],
      butterflyHits: []
    };

    function calcMbItemCost(amt, q, isFrozen) {
      const comm = Math.round(amt * (state.mbCommPct / 100));
      const unitFee = (isFrozen ? state.mbFrozBoxFee : state.mbChillBoxFee) + state.mbExtraBox;
      const boxCost = Math.round(q * unitFee);
      const totCost = comm + boxCost;
      return { comm, boxCost, unitFee, totCost, cm: amt - totCost };
    }

    function calcMbSplitCost(chillAmt, chillQ, frozAmt, frozQ) {
      const totAmt = chillAmt + frozAmt;
      const comm = Math.round(totAmt * (state.mbCommPct / 100));
      const chillBoxCost = Math.round(chillQ * (state.mbChillBoxFee + state.mbExtraBox));
      const frozBoxCost = Math.round(frozQ * (state.mbFrozBoxFee + state.mbExtraBox));
      const boxCost = chillBoxCost + frozBoxCost;
      const totCost = comm + boxCost;
      return {
        comm, chillBoxCost, frozBoxCost, boxCost, totCost, cm: totAmt - totCost,
        chillCm: calcMbItemCost(chillAmt, chillQ, false).cm,
        frozCm: calcMbItemCost(frozAmt, frozQ, true).cm
      };
    }

    function calcMbBucketCost(d) {
      return calcMbSplitCost(d.mb_chill_amt, d.mb_chill_q, d.mb_froz_amt, d.mb_froz_q);
    }

    function calcTmCost(amt, q) {
      const comm = Math.round(amt * (state.tmCommPct / 100));
      const boxCost = Math.round(q * (state.tmBoxFee + state.tmExtraBox));
      const totCost = comm + boxCost;
      return { comm, boxCost, totCost, cm: amt - totCost };
    }

    function syncCostInputs() {
      document.getElementById('cfgMbComm').value = state.mbCommPct;
      document.getElementById('cfgMbChillBox').value = state.mbChillBoxFee;
      document.getElementById('cfgMbFrozBox').value = state.mbFrozBoxFee;
      document.getElementById('cfgMbExtra').value = state.mbExtraBox;
      document.getElementById('cfgTmComm').value = state.tmCommPct;
      document.getElementById('cfgTmBox').value = state.tmBoxFee;
      document.getElementById('cfgTmExtra').value = state.tmExtraBox;
    }

    const fmtInt = n => Math.round(n).toLocaleString('ko-KR');
    const fmtKg = n => Number(n).toLocaleString('ko-KR', { minimumFractionDigits: 1, maximumFractionDigits: 1 });
    const fmtMan = n => Math.round(n / 10000).toLocaleString('ko-KR') + '만';
    const fmtEok = n => Math.abs(n) >= 100000000 ? (n / 100000000).toFixed(2) + '억' : fmtMan(n) + '원';
    const fmtKoreanHero = n => {
      const abs = Math.abs(Math.round(n));
      const sign = n < 0 ? '-' : '';
      if (abs >= 100000000) {
        const eok = Math.floor(abs / 100000000);
        const man = Math.round((abs % 100000000) / 10000);
        return man > 0 ? `${sign}${eok.toLocaleString('ko-KR')}억 ${man.toLocaleString('ko-KR')}만 원` : `${sign}${eok.toLocaleString('ko-KR')}억 원`;
      }
      if (abs >= 10000) return `${sign}${Math.round(abs / 10000).toLocaleString('ko-KR')}만 원`;
      return `${sign}${abs.toLocaleString('ko-KR')}원`;
    };
    const fmtMetric = (v, m) => (m === 'amt' || m === 'cm') ? fmtInt(v) + '원' : (m === 'kg' ? fmtKg(v) + 'kg' : fmtInt(v) + '박스');
    const fmtAxis = (v, m) => (m === 'amt' || m === 'cm') ? fmtMan(v) : (m === 'kg' ? Math.round(v).toLocaleString('ko-KR') : fmtInt(v));

    function getDayOfWeek(ymd) {
      const [y, mo, da] = ymd.split('-').map(Number);
      return WEEKDAYS[new Date(y, mo - 1, da).getDay()];
    }

    function classifyPartCategory(part) {
      if (part.includes('삼겹') || part.includes('오겹') || part.includes('목심')) return '구이주력 (삼겹·목심)';
      if (part.includes('항정') || part.includes('가브리') || part.includes('갈매기')) return '특수부위 (항정·가브리·갈매기)';
      if (part.includes('전지') || part.includes('후지') || part.includes('등심') || part.includes('안심') || part.includes('사태')) return '정육·수육 (전지·후지·안심·등심)';
      return '갈비·뼈·부산물 (갈비·등뼈·족·사골)';
    }

    function countActiveFilterChanges() {
      let c = 0;
      if (state.startIdx !== DEFAULT_PREV_IDX || state.endIdx !== DEFAULT_PREV_IDX) c++;
      if (state.plat !== 'all') c++;
      if (state.keep !== 'all') c++;
      if (state.grade !== 'all') c++;
      if (state.metric !== 'amt') c++;
      if (state.selectedPart) c++;
      if (state.search) c++;
      return c;
    }

    function isFilterDirty() {
      return countActiveFilterChanges() > 0;
    }

    let toastTimer = null;
    function resetAllFilters() {
      const defIdx = findDefaultPrevDayIdx();
      state.pmode = 'day';
      state.buyerYearOverride = null;
      state.selectedYear = 'all';
      state.selectedMonth = 'all';
      state.selectedWeekKey = '__ALL_WEEKS__';
      state.startIdx = defIdx;
      state.endIdx = defIdx;
      state.plat = 'all';
      state.keep = 'all';
      state.grade = 'all';
      state.metric = 'amt';
      state.chartMode = 'grouped';
      state.chartStyle = 'bar';
      state.chartGran = 'day';
      state.selectedPart = null;
      state.search = '';
      state.sortBy = 'tot_amt';
      state.profitSearch = '';
      state.profitSort = 'cm_desc';
      if (typeof execRegionState !== 'undefined') execRegionState.sido = 'all';
      Object.assign(state, DEFAULT_COST_CFG);

      document.getElementById('monthYearSel').value = latestYear;
      document.getElementById('weekMonthFilter').value = 'all';
      populateWeekOptions();
      document.getElementById('weekSel').value = '__ALL_WEEKS__';
      document.getElementById('platSel').value = 'all';
      document.getElementById('gradeSel').value = 'all';
      document.getElementById('metricSel').value = 'amt';
      document.getElementById('itemSearch').value = '';
      document.getElementById('itemSort').value = 'tot_amt';
      document.getElementById('profitItemSearch').value = '';
      document.getElementById('profitItemSort').value = 'cm_desc';
      syncCostInputs();
      renderMonthChips();
      syncControlValues();
      renderAll();

      const toast = document.getElementById('resetToast');
      toast.classList.remove('hidden');
      if (toastTimer) clearTimeout(toastTimer);
      toastTimer = setTimeout(() => toast.classList.add('hidden'), 1800);
    }

    function renderLatestBrief() {}

    function setDateRange(sIdx, eIdx, granOverride = null) {
      state.buyerYearOverride = null;
      state.startIdx = Math.max(0, Math.min(DATA.dates.length - 1, sIdx));
      state.endIdx = Math.max(state.startIdx, Math.min(DATA.dates.length - 1, eIdx));
      const span = state.endIdx - state.startIdx + 1;
      if (granOverride) state.chartGran = granOverride;
      else state.chartGran = span > 90 ? 'month' : (span > 35 ? 'week' : 'day');
      if (typeof incState !== 'undefined') incState.gran = state.pmode === 'year' && state.selectedYear === 'all' ? 'month' : (state.pmode === 'week' && span <= 10 ? 'day' : state.chartGran);
      syncControlValues();
      renderAll();
      if (typeof syncBackButtonsUI === 'function') syncBackButtonsUI();
    }

    function syncControlValues() {
      const sDate = DATA.dates[state.startIdx];
      const eDate = DATA.dates[state.endIdx];
      const span = state.endIdx - state.startIdx + 1;
      const isPrevDef = state.startIdx === DEFAULT_PREV_IDX && state.endIdx === DEFAULT_PREV_IDX;
      document.getElementById('activeRangeBadge').textContent =
        sDate === eDate
          ? `${isPrevDef ? '전일자' : '기준일'} ${sDate} (${getDayOfWeek(sDate)})`
          : `${sDate} ~ ${eDate} (${span}일)`;

      const sSel = document.getElementById('startSel');
      const eSel = document.getElementById('endSel');
      if (sSel) sSel.value = state.startIdx;
      if (eSel) eSel.value = state.endIdx;
      const csIn = document.getElementById('customStartInput');
      const ceIn = document.getElementById('customEndInput');
      if (csIn) csIn.value = sDate;
      if (ceIn) ceIn.value = eDate;
      const dIn = document.getElementById('dayDateInput');
      const dSel = document.getElementById('daySelect');
      if (dIn) dIn.value = eDate;
      if (dSel) dSel.value = state.endIdx;

      document.querySelectorAll('.pmode-btn').forEach(b => {
        const on = b.dataset.pmode === state.pmode;
        b.className = 'pmode-btn px-3 py-1.5 rounded-lg text-xs font-extrabold transition ' +
          (on ? 'neon-active-pill bg-[var(--primary)] text-[var(--primary-foreground)]' : 'text-[var(--muted-foreground)] hover:text-[var(--foreground)]');
      });
      ['year', 'month', 'week', 'day', 'custom'].forEach(m => {
        document.getElementById('panel-' + m)?.classList.toggle('hidden', state.pmode !== m);
      });
      document.querySelectorAll('.year-chip').forEach(b => {
        const on = b.dataset.yr === state.selectedYear;
        b.className = 'year-chip px-3 py-1.5 rounded-lg border text-xs font-semibold transition ' +
          (on ? 'neon-active-pill bg-[var(--primary)] text-[var(--primary-foreground)] border-[var(--primary)]' : 'bg-[var(--background)] border-[var(--border)] hover:bg-[var(--secondary)]');
      });
      document.querySelectorAll('.month-chip').forEach(b => {
        const on = b.dataset.ym === state.selectedMonth;
        b.className = 'month-chip px-2.5 py-1.5 rounded-lg border text-xs font-semibold transition ' +
          (on ? 'neon-active-pill bg-[var(--primary)] text-[var(--primary-foreground)] border-[var(--primary)]' : 'bg-[var(--background)] border-[var(--border)] hover:bg-[var(--secondary)]');
      });
      const gDayChips = document.getElementById('globalDayQuickChips');
      if (gDayChips) {
        const actList = [];
        const actSet = new Set(DATA.rows.filter(r => r[2] !== 0 || r[4] !== 0).map(r => r[0]));
        for (let i = DATA.dates.length - 1; i >= 0 && actList.length < 6; i--) {
          if (actSet.has(i)) actList.push(i);
        }
        gDayChips.innerHTML = actList.map(di => {
          const dStr = DATA.dates[di];
          const isOn = state.startIdx === di && state.endIdx === di && !state.buyerYearOverride;
          return `<button data-gday="${di}" class="px-2 py-1 rounded-lg border font-semibold tabular-nums transition ${isOn ? 'neon-active-pill bg-[var(--primary)] text-[var(--primary-foreground)] border-[var(--primary)]' : 'bg-[var(--background)] border-[var(--border)] hover:bg-[var(--secondary)]'}">${dStr.slice(5).replace('-', '.')}(${getDayOfWeek(dStr)})</button>`;
        }).join('');
        gDayChips.querySelectorAll('[data-gday]').forEach(btn => {
          btn.addEventListener('click', () => {
            state.buyerYearOverride = null;
            const di = Number(btn.getAttribute('data-gday'));
            setDateRange(di, di, 'day');
          });
        });
      }
    }

    function updateFilterStatusUI() {
      const diffCnt = countActiveFilterChanges();
      const hdrBtn = document.getElementById('headerResetBtn');
      const sideBtn = document.getElementById('sidebarResetBtn');
      const fBadge = document.getElementById('filterDiffCountBadge');

      if (diffCnt > 0) {
        hdrBtn.textContent = `↺ 전일자 (${diffCnt})`;
        hdrBtn.className = 'px-3.5 py-2 rounded-xl font-extrabold text-xs bg-[var(--primary)] text-[var(--primary-foreground)] transition';
      } else {
        hdrBtn.textContent = '↺ 전일자';
        hdrBtn.className = 'px-3.5 py-2 rounded-xl border border-[var(--border)] bg-[var(--card)] font-extrabold text-xs hover:bg-[var(--secondary)] transition';
      }
      if (sideBtn) sideBtn.className = 'hidden';
      if (fBadge) fBadge.textContent = '';
    }

    const navHistoryStack = [];

    function getActiveDrilldownBackInfo() {
      const nav = state.nav;
      if (nav === 'buyers' && typeof buyerState !== 'undefined') {
        if (buyerState.sigungu !== 'all') {
          return {
            label: `뒤로 (${buyerState.sido} 전체)`,
            tip: `[${buyerState.sido} ${buyerState.sigungu}] 선택 해제 → ${buyerState.sido} 전체 시·군·구로 복귀`,
            run: () => { buyerState.sigungu = 'all'; renderBuyersView(); syncBackButtonsUI(); }
          };
        }
        if (buyerState.sido !== 'all') {
          return {
            label: '뒤로 (전국 보기)',
            tip: `[${buyerState.sido}] 선택 해제 → 전국 17개 시·도 보기로 복귀`,
            run: () => { buyerState.sido = 'all'; buyerState.sigungu = 'all'; buyerState.regionTab = 'sido'; renderBuyersView(); syncBackButtonsUI(); }
          };
        }
        if (buyerState.uptaeFilter !== 'all' || buyerState.upjongFilter !== 'all' || buyerState.loyalTier !== 'all' || buyerState.search) {
          return {
            label: '뒤로 (필터해제)',
            tip: '현재 적용된 업태·업종·단골등급·검색 필터를 이전(전체) 상태로 되돌립니다',
            run: () => {
              buyerState.uptaeFilter = 'all';
              buyerState.upjongFilter = 'all';
              buyerState.loyalTier = 'all';
              buyerState.search = '';
              const sIn = document.getElementById('buyerSearchInput');
              if (sIn) sIn.value = '';
              renderBuyersView();
              syncBackButtonsUI();
            }
          };
        }
      } else if (nav === 'daily_region' && typeof dregState !== 'undefined') {
        if (dregState.sigungu !== 'all') {
          return {
            label: `뒤로 (${dregState.sido} 전체)`,
            tip: `[${dregState.sido} ${dregState.sigungu}] 해제 → ${dregState.sido} 전체로 복귀`,
            run: () => { dregState.sigungu = 'all'; renderDailyRegionView(); syncBackButtonsUI(); }
          };
        }
        if (dregState.sido !== 'all') {
          return {
            label: '뒤로 (전국 보기)',
            tip: `[${dregState.sido}] 해제 → 전국 17개 시·도 출고 보기로 복귀`,
            run: () => { dregState.sido = 'all'; dregState.sigungu = 'all'; dregState.rightTab = 'sidoProd'; renderDailyRegionView(); syncBackButtonsUI(); }
          };
        }
        if (dregState.part !== 'all' || dregState.keep !== 'all' || dregState.loyalFilter !== 'all' || dregState.search) {
          return {
            label: '뒤로 (필터해제)',
            tip: '적용된 품목·보관·단골·검색 필터를 해제합니다',
            run: () => {
              dregState.part = 'all'; dregState.keep = 'all'; dregState.loyalFilter = 'all'; dregState.search = '';
              const sIn = document.getElementById('dregSearchInput');
              if (sIn) sIn.value = '';
              renderDailyRegionView();
              syncBackButtonsUI();
            }
          };
        }
      } else if (nav === 'incoming' && typeof incState !== 'undefined') {
        if (incState.part !== 'all' || incState.keep !== 'all' || incState.stockOnly || incState.exactDateOverride || incState.search) {
          return {
            label: '뒤로 (필터해제)',
            tip: '입고관리에서 선택된 품목·보관·일자·잔여재고 필터를 이전 상태로 해제합니다',
            run: () => {
              incState.part = 'all'; incState.keep = 'all'; incState.stockOnly = false; incState.exactDateOverride = null; incState.search = '';
              const sIn = document.getElementById('incSearchInput');
              if (sIn) sIn.value = '';
              renderIncomingView();
              syncBackButtonsUI();
            }
          };
        }
      } else if (nav === 'opt_stock' && typeof optStockState !== 'undefined') {
        if (optStockState.part !== 'all' || optStockState.keep !== 'all' || optStockState.status !== 'all' || optStockState.search) {
          return {
            label: '뒤로 (필터해제)',
            tip: '옵션별 입출고관리에서 선택된 상품·상태·보관·검색 필터를 해제합니다',
            run: () => {
              optStockState.part = 'all'; optStockState.keep = 'all'; optStockState.status = 'all'; optStockState.search = '';
              const sIn = document.getElementById('optSearchInput');
              if (sIn) sIn.value = '';
              renderOptionStockView();
              syncBackButtonsUI();
            }
          };
        }
      } else {
        if (state.selectedPart) {
          return {
            label: `뒤로 (${state.selectedPart} 해제)`,
            tip: `[${state.selectedPart}] 품목 집중 필터를 해제합니다`,
            run: () => { state.selectedPart = null; renderAll(); syncBackButtonsUI(); }
          };
        }
        if (nav === 'overview' && state.tab !== 'daily') {
          return {
            label: '뒤로 (9대 차트)',
            tip: '서브탭에서 메인 9대 차트 보드로 돌아갑니다',
            run: () => { state.tab = 'daily'; renderAll(); syncBackButtonsUI(); }
          };
        }
      }
      return null;
    }

    function syncBackButtonsUI() {
      const drill = getActiveDrilldownBackInfo();
      const prevNav = navHistoryStack.length > 0 ? navHistoryStack[navHistoryStack.length - 1] : null;
      const canFallbackHome = !drill && !prevNav && state.nav !== 'overview';
      const isRootIdle = !drill && !prevNav && state.nav === 'overview' && !isFilterDirty();

      let lbl = '뒤로가기';
      let tip = '이전 메뉴 또는 이전 단계로 돌아갑니다';
      if (drill) {
        lbl = drill.label;
        tip = drill.tip;
      } else if (prevNav && NAV_META[prevNav]) {
        const shortPrev = NAV_META[prevNav].pill;
        lbl = `뒤로 (${shortPrev.split('.')[0]}번 메뉴)`;
        tip = `이전 메뉴로 돌아가기: ${shortPrev}`;
      } else if (canFallbackHome) {
        lbl = '뒤로 (1번 종합관제)';
        tip = '1. 종합출고·매출관제 메인 화면으로 이동합니다';
      } else if (!isRootIdle) {
        lbl = '뒤로 (초기화면)';
        tip = '조회 조건을 초기 전체 누적 상태로 되돌립니다';
      } else {
        lbl = '뒤로가기';
        tip = '현재 기본 메인 화면(경영진 종합 출고·매출 관제)입니다';
      }

      document.querySelectorAll('.menu-back-btn').forEach(btn => {
        const spanLbl = btn.querySelector('.menu-back-lbl');
        if (spanLbl) spanLbl.textContent = lbl;
        btn.title = tip;
        btn.style.opacity = isRootIdle ? '0.55' : '1';
      });
    }


    const DASHBOARD_GUIDE_DATA = {
      overview: {
        pill: '경영진 종합 출고·매출 관제',
        title: '미트박스 × 탑미트 통합 출고 · 매출 · 손익 경영 관제 가이드',
        kpis: [
          ['핵심 목적', '전사 온라인 통합 관제', '미트박스 · 탑미트 합산 실적 파악', 'var(--chart-1)'],
          ['데이터 원천', '통합 출고 마스터 DB', '일별 실출고 · 정산 원장 자동 연동', 'var(--chart-2)'],
          ['기본 탐색축', '연 · 월 · 주 · 일 · 구간', '상단 통합 일자탐색 바 전 메뉴 연동', 'var(--success)'],
          ['시각화 구성', '9대 핵심 차트 + 3종 표', '히트맵 · 수치표 · 월별표 탭 전환', 'var(--chart-3)']
        ],
        sections: [
          ['상단 5대 핵심 KPI 카드', '합산 출고매출(공헌이익률), 미트박스 매출·점유율, 탑미트 매출·점유율, 냉장/냉동 출고 비중을 한눈에 보여줍니다.'],
          ['①~⑨ 경영진 9대 차트 보드', '①기간별 추이, ②매출→순공헌이익 워터폴, ③플랫폼×냉장·냉동 도넛, ④5대 부위군·암퇘지 비중, ⑤최근 30일 급성장·급감, ⑥파레토(80/20) 집중도, ⑦주력 TOP 8 맞대결, ⑧중량×kg당 순이익 4분면, ⑨요일·물류 리듬으로 구성됩니다.'],
          ['서브탭 (히트맵 · 수치표 · 월별표)', '차트 외에 기간×품목 매트릭스와 상세 정산 수치를 표 형태로 전환해 검토할 수 있습니다.']
        ],
        tips: [
          '원클릭 브리핑 버튼(1분 핵심 요약, 손익 워터폴, 급성장·급감, 파레토, 리스크 경보) 또는 각 차트의 [🔍 상세 팝업]을 누르면 경영진 브리핑 팝업이 열립니다.',
          '차트 막대나 표의 품목명을 클릭하면 해당 품목만 집중 추적하며, [← 뒤로가기] 버튼으로 즉시 해제됩니다.'
        ]
      },
      profit: {
        pill: '2. 플랫폼별 공헌이익',
        title: '플랫폼별 수수료 · 보관 · 운임 차감 후 실질 공헌이익 시뮬레이터 가이드',
        kpis: [
          ['핵심 목적', '채널별 실질 순익 비교', '외형 매출이 아닌 실수취 이익 산출', 'var(--chart-1)'],
          ['미트박스 기본요율', '수수료 9.7% 차감', '냉장 329원 · 냉동 152원 / 박스', 'var(--chart-3)'],
          ['탑미트 기본요율', '수수료 4.5% 차감', '박스당 운임 5,000원 차감 반영', 'var(--chart-2)'],
          ['시뮬레이션', '실시간 요율 변경', '입력값 변경 시 전 차트·표 즉시 재계산', 'var(--success)']
        ],
        sections: [
          ['비용 차감 시뮬레이터', '플랫폼별 판매수수료율(%), 냉장·냉동 박스당 보관비, 운임비, 기타 포장비를 실시간 조정하여 손익 민감도를 검증합니다.'],
          ['1박스당 평균 손익구조 (Unit Economics)', '출고 1박스당 평균 매출에서 빠져나가는 수수료·물류비와 최종 남는 순공헌이익을 직관적으로 비교합니다.'],
          ['수익 역전 품목 진단표', '외형 kg단가는 한쪽이 높더라도 비용 차감 후 실제 kg당 공헌이익 우위가 뒤바뀌는 품목을 자동 추출합니다.']
        ],
        tips: [
          '[탑미트 차감 0원 비교] 및 [기본 계약요율 복원] 버튼으로 원클릭 비교가 가능합니다.',
          '하단 기간별 정산표의 행을 클릭하면 연→월→주→일 하위 단위로 드릴다운됩니다.'
        ]
      },
      items: {
        pill: '3. 품목별 분석',
        title: '부위군 포트폴리오 · 원료돈 등급 · 채널 단가격차 분석 가이드',
        kpis: [
          ['핵심 목적', '품목 경쟁력 · 공백 발굴', '41개 표준품목 실적 및 단가 비교', 'var(--chart-1)'],
          ['부위군 분류', '4대 핵심 부위군', '구이류 · 정육류 · 특수부위 · 부산물', 'var(--chart-2)'],
          ['원료돈 비교', '일반 한돈 vs 암퇘지', '채널별 선호도 및 kg당 단가 비교', 'var(--success)'],
          ['확장 타깃', '미입점 · 편중 품목', '상대 채널 비중 3% 미만 품목 추출', 'var(--warning)']
        ],
        sections: [
          ['부위군 포트폴리오 & 원료돈 경쟁력', '도체 균형 소진을 위한 부위군별 점유 구조와 일반 한돈 대비 암퇘지 라인업의 단가 프리미엄을 분석합니다.'],
          ['동일 품목 kg단가 격차 분석', '동일 부위·보관 조건에서 미트박스와 탑미트 중 어느 채널의 판매단가가 유리한지 비교합니다.'],
          ['단일 플랫폼 편중(공백) 품목', '한쪽 플랫폼에서는 검증되었으나 상대 플랫폼에 아직 입점되지 않았거나 판매가 미미한 확장 후보 품목입니다.']
        ],
        tips: [
          '표의 품목 행을 클릭하면 해당 품목 집중 필터가 적용되어 추이를 바로 확인할 수 있습니다.'
        ]
      },
      keeping: {
        pill: '4. 보관방법 분석',
        title: '냉장 vs 냉동 출고 구조 · 냉동전환 감가율 · 물류수단 분석 가이드',
        kpis: [
          ['핵심 목적', '콜드체인 수익성 방어', '냉장 적기 소진 및 냉동 감가 관리', 'var(--chart-3)'],
          ['비대칭 진단', '물량 비중 vs 매출 비중', '저단가 냉동 물량 과점유 여부 점검', 'var(--chart-4)'],
          ['감가율 산출', '냉장 → 냉동 단가 손실', '동일 부위 냉동 전환 시 kg당 손실액', 'var(--error)'],
          ['물류 효율', '배송수단 × 보관 매트릭스', '신선물류 · 택배 · 직배 객단가 비교', 'var(--success)']
        ],
        sections: [
          ['기간별 냉장 vs 냉동 추이 & 비대칭 진단', '박스 수량 점유율 대비 실제 매출 기여율 괴리를 플랫폼별로 비교합니다.'],
          ['동일 부위 냉장→냉동 전환 감가율 표', '냉장 상태에서 제때 소진하지 못해 냉동 전환될 때 발생하는 kg당 단가 하락폭과 관리 등급을 보여줍니다.'],
          ['물류수단 × 보관방법 매트릭스', '신선물류, 택배, 직접배송·용차, 탑미트물류별 박스당 평균 매출액을 점검합니다.']
        ],
        tips: [
          '감가율이 큰 주력 냉장 품목은 [8. 옵션별 입출고관리]의 소비기한·체류 점검 보드와 연계해 선제 판촉하세요.'
        ]
      },
      buyers: {
        pill: '5. 구매자지역분포',
        title: '미트박스 구매자관리 지역 분포 · 단골 리텐션 · 업태/업종 통합 관제 가이드',
        kpis: [
          ['핵심 목적', '전국 거래처 · 단골 분석', '도·시 / 시·군·구 분포 및 리텐션 추적', 'var(--chart-1)'],
          ['단위 전환', '박스수 · 매출액 · 중량', '탭 선택 시 페이지 전 구간 동시 변환', 'var(--chart-2)'],
          ['리텐션 코호트', '1회 / 2~4회 / 5회+ / 10회+', '서로 다른 실출고 일수 기준 단골 분류', 'var(--success)'],
          ['상세 마스터', '4,330개 구매처 수록', '상호 · 업태 · 업종 · 최초/최근출고일', 'var(--chart-3)']
        ],
        sections: [
          ['RETENTION & LOYALTY HUB', '전체 재구매율(2회+), 단골(5회+) 기여도, 코호트 퍼널 차트, 재구매 주력 상품 TOP 12, 지역별 단골 실적을 분석합니다.'],
          ['대한민국 도·시 분포 지도 & 시·군·구 랭킹', '전국 17개 시·도 및 228개 시·군·구별 거래처 수, 단골 수, 재구매율, 박스·매출·중량 실적을 시각화합니다.'],
          ['업태 · 업종 분포 & 최초출고월 코호트 추이', '외식·정육·유통 등 업태/업종별 비중과 월별 신규 유입 거래처 코호트 실적을 선택 단위로 보여줍니다.'],
          ['구매자관리 상세 명세표', '개별 거래처의 리텐션 등급, 주력 구매상품·주기, 출고박스·중량·매출을 조회·정렬합니다.']
        ],
        tips: [
          '[📦 박스수 · 💰 매출액 · ⚖️ 중량(kg)] 탭을 누르면 지도·랭킹·리텐션·업태/업종·월별차트·하단 명세표가 모두 해당 단위로 즉시 연동됩니다.',
          '지도 도·시 클릭 시 시·군·구로 드릴다운되며, 상품 클릭 시 반복구매 단골 명단 팝업, 거래처 행 클릭 시 개별 거래처 브리핑 팝업이 열립니다.'
        ]
      },
      daily_region: {
        pill: '6. 일별 지역상품 분포',
        title: '일별 · 기간별 지역 × 상품 출고 추적 및 지역별 재구매 효자상품 가이드',
        kpis: [
          ['핵심 목적', '일일 지역·상품 출고 추적', '어느 지역에 어떤 상품이 나갔는지 관제', 'var(--chart-1)'],
          ['단위 연동', '박스수 · 매출액 · 중량', '상단 KPI·지도~하단 매트릭스·전표 동기화', 'var(--chart-2)'],
          ['단골 출고필터', '전체 · 단골 · 재구매 · 신규', '수령 거래처 등급별 출고 물량 분리 조회', 'var(--success)'],
          ['교차 분석', '지역 × 상품 매트릭스', '도·시/시·군·구별 주력 출고품목 히트맵', 'var(--chart-3)']
        ],
        sections: [
          ['PRODUCT & REGIONAL RETENTION', '선택구간 단골 출고비중, 재구매율·단골고착률 TOP 15 상품, 17개 도·시별 TOP 3 재구매 효자상품 보드를 제공합니다.'],
          ['일별 대한민국 출고 지도 & 지역·상품 브레이크다운', '직전 출고일(또는 선택 주·월·연) 기준 광역 도·시별, 시·군·구별, 상품별 배송 내역을 카드로 정리합니다.'],
          ['지역 × 주요 출고 상품 크로스 매트릭스 & 상세 전표', '지역과 부위의 교차 실적을 히트맵으로 비교하고 최하단에서 개별 출고 전표 라인을 검색합니다.']
        ],
        tips: [
          '크로스 매트릭스의 교차 셀을 클릭하면 해당 [지역 × 상품]의 실제 수령 거래처·원본상품명 상세 팝업이 열립니다.',
          '리텐션 보드의 지역별 상품 배지를 클릭하면 해당 지역의 반복구매 단골 거래처 팝업이 열립니다.'
        ]
      },
      incoming: {
        pill: '7. 미트박스 입고관리',
        title: '미트박스 [SCM] 입고완료(PA02) 기준 연·월·주·일 입고 및 수불 관리 가이드',
        kpis: [
          ['핵심 목적', 'SCM 입고완료 통합 관리', '예정 대비 실입고 정합률 및 수불 점검', 'var(--chart-1)'],
          ['관리 기준', '입고완료 (PA02) 확정분', '용인 등 물류센터 실입고 확정 로트 기준', 'var(--success)'],
          ['탐색 단위', '연간 · 월간 · 주간 · 일간', '실입고일 빠른 이동 및 최근 일자 칩 지원', 'var(--chart-3)'],
          ['로트 추적', '소비기한 · 이력 · 적치랙', '잔여재고 보유 로트 필터 및 원장 검색', 'var(--chart-2)']
        ],
        sections: [
          ['5대 입고 KPI & 기간별 입고완료 추이 차트', '입고완료 박스·중량, 냉장/냉동 비중, 동기간 출고 대비 수불 증감, 센터 잔여재고를 막대 차트로 비교합니다.'],
          ['품목별 입고완료 · 수불 · 잔여재고 보드', '부위별 누적 입고 순위, 입고 vs 출고 수불 편차, 현재 잔여재고 보유 품목을 3개 탭으로 구분해 보여줍니다.'],
          ['기간 요약표 & 상세 로트 원장', '집계 구간별 수불 요약과 개별 입고번호 단위의 예정·확정수량, 소비기한, 이력번호, 적치랙을 관리합니다.']
        ],
        tips: [
          '추이 차트 막대 또는 기간 요약표의 행을 클릭하면 해당 구간의 품목별 입고완료 상세 팝업이 열립니다.',
          '[📦 잔여재고 보유 로트만] 버튼을 켜면 현재 센터에 남아있는 입고 로트만 즉시 필터링됩니다.'
        ]
      },
      opt_stock: {
        pill: '8. 옵션별 입출고관리',
        title: '옵션번호(itemSeq) 기준 [입고관리 ↔ 현황판 출고 ↔ 실시간 현재고] 통합 관제 가이드',
        kpis: [
          ['핵심 목적', '옵션 단위 재고·수불 대조', '입고 · 실출고 · 현재고 3자 100% 매칭', 'var(--chart-1)'],
          ['실시간 재고', '실재고 = 판매가능 + 출고대기', '결제완료 후 출고대기 물량 실시간 분리 파악', 'var(--success)'],
          ['선도 관리', '체류일 · 소비기한 경보', '장기 체류 및 소비기한 임박 옵션 자동 감지', 'var(--warning)'],
          ['상품별 팝업', '품목 클릭 시 옵션 팝업', '보유 옵션 vs 전체 옵션 이력 2단계 조회', 'var(--chart-2)']
        ],
        sections: [
          ['5대 옵션 수불 KPI & 품목별 현재고/입출고 차트', '전체 관리 옵션의 누적 입고, 현황판 출고(소진율), 실시간 센터 실재고, 판매가능/출고대기(결제완료) 수량, 체류일 분포를 시각화합니다.'],
          ['실시간 핵심 옵션 보드 (상위재고 · 품절임박 · 소비기한)', '당장 영업·물류 조치가 필요한 결제완료 출고대기 옵션 및 소비기한 주의 옵션을 우측 보드에 우선 배치했습니다.'],
          ['표준품목 요약표 & 옵션번호 통합 대조 원장', '품목별 집계 요약표와 개별 옵션번호(itemSeq) 단위의 입출고·수불진단 상세 원장을 함께 제공합니다.']
        ],
        tips: [
          '상단 차트 막대 또는 [표준품목 요약표]의 상품 행을 클릭하면 해당 상품의 [현재고 보유 옵션 / 전체 옵션 이력] 상세 팝업이 열립니다.',
          '개별 옵션번호를 클릭하면 해당 옵션의 일자별 입고·출고 차감 타임라인 팝업으로 드릴다운됩니다.'
        ]
      },
      issues: {
        pill: '9. 이슈사항',
        title: '데이터 기반 4대 핵심 운영 이슈 자동 탐지 및 리스크 진단 가이드',
        kpis: [
          ['이슈 1-A', '장기 미출고(결품) 탐지', '누적 1천만원+ 주력품목 중 14일+ 중단', 'var(--error)'],
          ['이슈 1-B', '단기 매출 급감 경보', '직전 동일 구간 대비 15%+ 급락 품목', 'var(--warning)'],
          ['이슈 2 & 3', '저단가 물류 · 채널편중', '박스당 6만원 미만 물류부담 및 단가괴리', 'var(--chart-1)'],
          ['이슈 4', '반품 · 중량차감 클레임', '박스 반품 및 중량 부족 마이너스 정산 추적', 'var(--chart-2)']
        ],
        sections: [
          ['결품/중단 경보 & 단기 급감 TOP 8', '원료육 부족이나 단가 경쟁력 저하로 출고가 끊기거나 급감한 품목과 추정 기회손실액을 자동 산출합니다.'],
          ['저단가 냉동 물류부담 & 구조적 리스크', '저단가 부산물의 박스 과점유율과 상위 품목·특정 채널 편중도를 진단합니다.'],
          ['반품 및 중량 정산 차감 전수 추적', '정산원장에 기록된 박스 반품과 중량 부족 부분차감 내역을 다발 품목 순위 및 일자별 이력으로 보여줍니다.']
        ],
        tips: [
          '진단된 각 이슈에 대한 구체적인 실행 해법과 기대 수익 효과는 우측 상단 [10. 대응방안 제안 보기 →]에서 바로 이어서 확인하실 수 있습니다.'
        ]
      },
      actions: {
        pill: '10. 대응방안 제안',
        title: '이슈별 맞춤 5대 실행 전략 · 기대 수익 시뮬레이션 및 실행 체크리스트 가이드',
        kpis: [
          ['핵심 목적', '실행 로드맵 · 수익 시뮬레이션', '선택 기간 데이터 기반 기대효과 자동 산출', 'var(--success)'],
          ['전략 구성', '5대 핵심 대응 과제', '결품복구 · 채널확장 · 물류개선 · 감가방어 · 클레임감축', 'var(--chart-1)'],
          ['기대 효과', '월간/기간 추가 수익 추정', '조회 기간 실적 연동 동적 시뮬레이션', 'var(--chart-2)'],
          ['실행 관리', '주간 점검 체크리스트', '브라우저 자동 저장으로 팀 실행 현황 관리', 'var(--chart-3)']
        ],
        sections: [
          ['기대 수익 효과 시뮬레이션 배너', '현재 조회 기간의 데이터 규모를 바탕으로 5대 대응 전략 실행 시 회복·창출 가능한 추정 수익 규모를 요약합니다.'],
          ['5대 대응 전략 카드', '각 전략별 데이터 근거, 온라인팀·물류팀 실행 액션 아이템, 목표 KPI를 제시합니다.'],
          ['주간 실행 점검 체크리스트', '항목 클릭 시 완료 상태가 로컬에 자동 저장되어 주간 회의 점검용으로 활용할 수 있습니다.']
        ],
        tips: [
          '[체크 초기화] 버튼을 누르면 주간 체크리스트 완료 상태를 새 주차 기준으로 초기화할 수 있습니다.'
        ]
      }
    };

    const MENU_ORDER_KEYS = ['overview', 'profit', 'items', 'keeping', 'buyers', 'daily_region', 'incoming', 'opt_stock', 'issues', 'actions'];

    const EXEC_GUIDE_PDF_NAME = '대산에프앤비_경영진보고용_화면설명서.pdf';

    function downloadGuidePdf() {
      const isLocalSrv = (location.hostname === 'localhost' || location.hostname === '127.0.0.1');
      const a = document.createElement('a');
      a.href = isLocalSrv
        ? '/__guide_pdf'
        : ('__ASSET_PREFIX__guide.pdf');
      a.download = EXEC_GUIDE_PDF_NAME;
      document.body.appendChild(a);
      a.click();
      a.remove();
    }

    function openMenuGuidePopup(targetNavKey) {
      const key = DASHBOARD_GUIDE_DATA[targetNavKey] ? targetNavKey : (state.nav || 'overview');
      const g = DASHBOARD_GUIDE_DATA[key];
      const modal = document.getElementById('execDetailModal');
      const badgeEl = document.getElementById('execModalBadge');
      const titleEl = document.getElementById('execModalTitle');
      const rangeEl = document.getElementById('execModalRange');
      const kpiEl = document.getElementById('execModalKpiGrid');
      const insEl = document.getElementById('execModalInsightBox');
      const bodyEl = document.getElementById('execModalBody');
      const jumpBtn = document.getElementById('execModalJumpBtn');
      if (!modal || !g) return;

      badgeEl.textContent = '화면 이용 안내';
      titleEl.textContent = `[${g.pill}] 화면 구성 및 활용 설명`;
      rangeEl.textContent = g.title;

      if (jumpBtn) {
        if (key !== state.nav) {
          jumpBtn.textContent = `${g.pill} 화면으로 이동 →`;
          jumpBtn.classList.remove('hidden');
          jumpBtn.onclick = () => {
            modal.classList.add('hidden');
            switchNav(key);
          };
        } else {
          jumpBtn.classList.add('hidden');
        }
      }

      kpiEl.innerHTML = g.kpis.map(([lbl, val, sub, col]) => `
        <div class="p-3 rounded-xl bg-[var(--background)] border border-[var(--border)]">
          <div class="text-[var(--muted-foreground)] font-semibold">${lbl}</div>
          <div class="text-sm md:text-base font-extrabold mt-0.5" style="color:${col}">${val}</div>
          <div class="text-[var(--muted-foreground)] mt-0.5">${sub}</div>
        </div>
      `).join('');

      insEl.innerHTML = `
        <div class="flex flex-wrap items-center justify-between gap-2">
          <div>
            <div class="font-extrabold" style="color:var(--primary)">● 경영진 보고용 통합 관제 대시보드 공식 가이드</div>
            <div class="text-[var(--muted-foreground)] mt-0.5">미트박스 · 탑미트 실시간 출고 매출, 물량, 순공헌이익 및 리스크 지표를 한 화면에 집약한 임원 보고 전용 보드입니다.</div>
          </div>
          <button type="button" id="guideDlExecPdfBtn" class="px-3.5 py-2 rounded-xl neon-active-pill bg-[var(--primary)] text-[var(--primary-foreground)] font-extrabold transition shrink-0">📥 경영진 화면설명서 PDF 다운로드</button>
        </div>
      `;

      bodyEl.innerHTML = `
        <div class="space-y-3">
          <div class="p-3.5 rounded-xl bg-[var(--background)] border border-[var(--border)] space-y-2.5">
            <div class="font-extrabold text-xs md:text-sm" style="color:var(--chart-1)">📊 화면 영역별 구성 설명</div>
            <div class="grid grid-cols-1 gap-2">
              ${g.sections.map(([secTitle, secDesc], i) => `
                <div class="p-2.5 rounded-lg bg-[var(--card)] border border-[var(--border)]">
                  <div class="font-bold text-[var(--foreground)]">${i + 1}. ${secTitle}</div>
                  <div class="text-[var(--muted-foreground)] mt-0.5 leading-relaxed">${secDesc}</div>
                </div>
              `).join('')}
            </div>
          </div>

          <div class="p-3.5 rounded-xl bg-[var(--background)] border border-[var(--border)] space-y-1.5">
            <div class="font-extrabold text-xs md:text-sm" style="color:var(--success)">💡 클릭 · 필터 · 팝업 조작 팁</div>
            ${g.tips.map(t => `<div class="text-[var(--foreground)] leading-relaxed">• ${t}</div>`).join('')}
          </div>
        </div>
      `;

      insEl.querySelector('#guideDlExecPdfBtn')?.addEventListener('click', () => downloadGuidePdf());

      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }

    function handleSmartBack() {
      // If modal is open, close modal first
      const modal = document.getElementById('execDetailModal');
      if (modal && !modal.classList.contains('hidden')) {
        modal.classList.add('hidden');
        return;
      }
      const drill = getActiveDrilldownBackInfo();
      if (drill) {
        drill.run();
        return;
      }
      if (navHistoryStack.length > 0) {
        const prevNav = navHistoryStack.pop();
        if (prevNav && prevNav !== state.nav) {
          switchNav(prevNav, { fromBack: true });
          return;
        }
      }
      if (state.nav !== 'overview') {
        switchNav('overview', { fromBack: true });
        return;
      }
      if (isFilterDirty()) {
        resetAllFilters();
        syncBackButtonsUI();
      }
    }

    function switchNav(navKey, opts) {
      const fromBack = opts && opts.fromBack;
      if (!fromBack && state.nav && state.nav !== navKey) {
        if (navHistoryStack[navHistoryStack.length - 1] !== state.nav) {
          navHistoryStack.push(state.nav);
          if (navHistoryStack.length > 30) navHistoryStack.shift();
        }
      }
      state.nav = navKey;
      const meta = NAV_META[navKey] || NAV_META.overview;
      document.getElementById('currentMenuPill').textContent = meta.pill;
      document.getElementById('pageTitle').textContent = meta.title;
      ['overview', 'profit', 'items', 'keeping', 'issues', 'actions', 'buyers', 'daily_region', 'incoming', 'opt_stock'].forEach(k => {
        document.getElementById('view-' + k)?.classList.toggle('hidden', k !== navKey);
      });
      document.getElementById('globalKpiStrip')?.classList.toggle('hidden', navKey === 'buyers' || navKey === 'daily_region' || navKey === 'incoming' || navKey === 'opt_stock');
      document.querySelectorAll('.nav-btn').forEach(btn => {
        const on = btn.dataset.nav === navKey;
        btn.className = 'nav-btn w-full flex items-center justify-between gap-1.5 px-2.5 py-2 rounded-lg text-xs font-semibold text-left transition ' +
          (on ? 'neon-active-pill bg-[var(--primary)] text-[var(--primary-foreground)]' : 'text-[var(--foreground)] hover:bg-[var(--secondary)]');
      });
      const prfBadge = document.getElementById('navProfitBadge');
      if (prfBadge) {
        prfBadge.style.cssText = navKey === 'profit'
          ? 'background:rgba(255,255,255,0.22); color:var(--primary-foreground)'
          : 'background:color-mix(in srgb, var(--primary) 16%, transparent); color:var(--primary)';
      }
      const issBadge = document.getElementById('navIssueBadge');
      if (issBadge) {
        issBadge.style.cssText = navKey === 'issues'
          ? 'background:rgba(255,255,255,0.22); color:var(--primary-foreground)'
          : 'background:color-mix(in srgb, var(--error) 18%, transparent); color:var(--error)';
      }
      const actBadge = document.getElementById('navActionBadge');
      if (actBadge) {
        actBadge.style.cssText = navKey === 'actions'
          ? 'background:rgba(255,255,255,0.22); color:var(--primary-foreground)'
          : 'background:color-mix(in srgb, var(--success) 18%, transparent); color:var(--success)';
      }
      const buyBadge = document.getElementById('navBuyerBadge');
      if (buyBadge) {
        buyBadge.style.cssText = navKey === 'buyers'
          ? 'background:rgba(255,255,255,0.22); color:var(--primary-foreground)'
          : 'background:color-mix(in srgb, var(--chart-1) 18%, transparent); color:var(--chart-1)';
      }
      const dregBadge = document.getElementById('navDailyRegBadge');
      if (dregBadge) {
        dregBadge.style.cssText = navKey === 'daily_region'
          ? 'background:rgba(255,255,255,0.22); color:var(--primary-foreground)'
          : 'background:color-mix(in srgb, var(--chart-2) 18%, transparent); color:var(--chart-2)';
      }
      const incBadge = document.getElementById('navIncomingBadge');
      if (incBadge) {
        incBadge.style.cssText = navKey === 'incoming'
          ? 'background:rgba(255,255,255,0.22); color:var(--primary-foreground)'
          : 'background:color-mix(in srgb, var(--success) 18%, transparent); color:var(--success)';
      }
      const optBadge = document.getElementById('navOptStockBadge');
      if (optBadge) {
        optBadge.style.cssText = navKey === 'opt_stock'
          ? 'background:rgba(255,255,255,0.22); color:var(--primary-foreground)'
          : 'background:color-mix(in srgb, var(--chart-4) 20%, transparent); color:var(--chart-4)';
      }
      renderAll();
    }

    function renderMonthChips() {
      const yr = document.getElementById('monthYearSel').value || latestYear;
      const ymList = months.filter(m => m.startsWith(yr));
      const grp = document.getElementById('monthChipGroup');
      grp.innerHTML = '';
      const allBtn = document.createElement('button');
      allBtn.className = 'month-chip';
      allBtn.dataset.ym = 'all';
      allBtn.textContent = `${yr}년 전체 월 비교`;
      allBtn.addEventListener('click', () => {
        state.selectedMonth = 'all';
        const s = DATA.dates.findIndex(d => d.startsWith(yr));
        const e = DATA.dates.map(d => d.startsWith(yr)).lastIndexOf(true);
        setDateRange(s, e, 'month');
      });
      grp.appendChild(allBtn);

      ymList.forEach(ym => {
        const btn = document.createElement('button');
        btn.className = 'month-chip';
        btn.dataset.ym = ym;
        btn.textContent = `${Number(ym.slice(5))}월`;
        btn.addEventListener('click', () => {
          state.selectedMonth = ym;
          const s = DATA.dates.findIndex(d => d.startsWith(ym));
          const e = DATA.dates.map(d => d.startsWith(ym)).lastIndexOf(true);
          setDateRange(s, e, 'day');
        });
        grp.appendChild(btn);
      });
      syncControlValues();
    }

    function populateWeekOptions() {
      const wf = document.getElementById('weekMonthFilter').value;
      const wSel = document.getElementById('weekSel');
      wSel.innerHTML = '';
      wSel.add(new Option('전체 주간 추이 비교 (주간단위)', '__ALL_WEEKS__'));
      const filtered = wf === 'all' ? weeks : weeks.filter(w => w.ym === wf || w.startDate.startsWith(wf));
      [...filtered].reverse().forEach(w => wSel.add(new Option(w.label, w.key)));
      if (state.selectedWeekKey && Array.from(wSel.options).some(o => o.value === state.selectedWeekKey)) {
        wSel.value = state.selectedWeekKey;
      }
    }

    function switchPeriodMode(mode) {
      state.pmode = mode;
      state.buyerYearOverride = null;
      const li = findLatestActiveIdx();
      if (mode === 'year') {
        state.selectedYear = 'all';
        setDateRange(0, DATA.dates.length - 1, years.length > 1 ? 'year' : 'month');
      } else if (mode === 'month') {
        const curYm = DATA.dates[li].slice(0, 7);
        state.selectedMonth = curYm;
        document.getElementById('monthYearSel').value = curYm.slice(0, 4);
        renderMonthChips();
        const s = DATA.dates.findIndex(d => d.startsWith(curYm));
        const e = DATA.dates.map(d => d.startsWith(curYm)).lastIndexOf(true);
        setDateRange(s, e, 'day');
      } else if (mode === 'week') {
        document.getElementById('weekMonthFilter').value = 'all';
        const latestW = weeks[weeks.length - 1];
        state.selectedWeekKey = latestW.key;
        populateWeekOptions();
        document.getElementById('weekSel').value = latestW.key;
        setDateRange(latestW.startIdx, latestW.endIdx, 'day');
      } else if (mode === 'day') {
        setDateRange(li, li, 'day');
      } else {
        syncControlValues();
        renderAll();
      }
    }

    function initControls() {
      document.getElementById('syncBadge').textContent = `갱신 ${DATA.meta.synced_at}`;
      document.getElementById('periodSub').textContent = `${DATA.meta.period}`;

      document.querySelectorAll('.nav-btn').forEach(btn => {
        btn.addEventListener('click', () => switchNav(btn.dataset.nav));
      });
      document.querySelectorAll('.menu-back-btn').forEach(btn => {
        btn.addEventListener('click', handleSmartBack);
      });
      document.querySelectorAll('[data-quicknav]').forEach(btn => {
        btn.addEventListener('click', () => switchNav(btn.dataset.quicknav));
      });
      document.addEventListener('click', () => requestAnimationFrame(syncBackButtonsUI));
      document.addEventListener('change', () => requestAnimationFrame(syncBackButtonsUI));

      ['headerResetBtn', 'filterBarResetBtn', 'sidebarResetBtn'].forEach(id => {
        document.getElementById(id)?.addEventListener('click', resetAllFilters);
      });

      document.getElementById('quickThisMonthBtn')?.addEventListener('click', () => {
        const refD = DATA.dates[findDefaultPrevDayIdx()];
        const curYm = refD.slice(0, 7);
        state.pmode = 'month';
        state.selectedMonth = curYm;
        document.getElementById('monthYearSel').value = curYm.slice(0, 4);
        renderMonthChips();
        const s = DATA.dates.findIndex(d => d.startsWith(curYm));
        const e = DATA.dates.map(d => d.startsWith(curYm)).lastIndexOf(true);
        setDateRange(s, e, 'day');
      });

      document.getElementById('quickAllPeriodBtn')?.addEventListener('click', () => {
        state.pmode = 'year';
        state.selectedYear = 'all';
        setDateRange(0, DATA.dates.length - 1, years.length > 1 ? 'year' : 'month');
      });

      document.getElementById('toggleFilterBtn').addEventListener('click', () => {
        state.filterCollapsed = !state.filterCollapsed;
        document.getElementById('globalFilterCard').classList.toggle('hidden', state.filterCollapsed);
        document.getElementById('toggleFilterBtn').textContent = state.filterCollapsed ? '필터 ▼' : '필터 ▲';
        renderAll();
      });

      // 1) Yearly buttons
      const yGrp = document.getElementById('yearBtnGroup');
      const allYrBtn = document.createElement('button');
      allYrBtn.dataset.yr = 'all';
      allYrBtn.className = 'year-chip';
      allYrBtn.textContent = `전체 누적 (${years[0]}~${latestYear}년)`;
      allYrBtn.addEventListener('click', () => {
        state.selectedYear = 'all';
        setDateRange(0, DATA.dates.length - 1, years.length > 1 ? 'year' : 'month');
      });
      yGrp.appendChild(allYrBtn);
      const buyerHas2025 = ((DATA.buyers && DATA.buyers.records) || []).some(r => (r[9] || '').startsWith('2025'));
      if (buyerHas2025 && !years.includes('2025')) {
        const b25 = document.createElement('button');
        b25.dataset.yr = '2025';
        b25.className = 'year-chip';
        b25.textContent = '2025년';
        b25.addEventListener('click', () => {
          state.selectedYear = '2025';
          state.buyerYearOverride = '2025';
          if (state.nav === 'buyers') buyerState.scope = 'newInbd';
          syncControlValues();
          renderAll();
        });
        yGrp.appendChild(b25);
      }
      years.forEach(yr => {
        const b = document.createElement('button');
        b.dataset.yr = yr;
        b.className = 'year-chip';
        b.textContent = `${yr}년`;
        b.addEventListener('click', () => {
          state.selectedYear = yr;
          state.buyerYearOverride = null;
          const s = DATA.dates.findIndex(d => d.startsWith(yr));
          const e = DATA.dates.map(d => d.startsWith(yr)).lastIndexOf(true);
          setDateRange(s, e, 'month');
        });
        yGrp.appendChild(b);
      });

      // 2) Monthly controls
      const mySel = document.getElementById('monthYearSel');
      years.forEach(yr => mySel.add(new Option(`${yr}년`, yr, yr === latestYear, yr === latestYear)));
      mySel.addEventListener('change', () => { state.selectedMonth = 'all'; renderMonthChips(); switchPeriodMode('month'); });
      renderMonthChips();

      document.getElementById('prevMonthBtn').addEventListener('click', () => {
        const curIdx = state.selectedMonth === 'all' ? months.length - 1 : months.indexOf(state.selectedMonth);
        const ym = months[Math.max(0, curIdx - 1)];
        document.getElementById('monthYearSel').value = ym.slice(0, 4);
        state.selectedMonth = ym;
        renderMonthChips();
        setDateRange(DATA.dates.findIndex(d => d.startsWith(ym)), DATA.dates.map(d => d.startsWith(ym)).lastIndexOf(true), 'day');
      });
      document.getElementById('nextMonthBtn').addEventListener('click', () => {
        const curIdx = state.selectedMonth === 'all' ? months.length - 1 : months.indexOf(state.selectedMonth);
        const ym = months[Math.min(months.length - 1, curIdx + 1)];
        document.getElementById('monthYearSel').value = ym.slice(0, 4);
        state.selectedMonth = ym;
        renderMonthChips();
        setDateRange(DATA.dates.findIndex(d => d.startsWith(ym)), DATA.dates.map(d => d.startsWith(ym)).lastIndexOf(true), 'day');
      });

      // 3) Weekly controls
      const wfSel = document.getElementById('weekMonthFilter');
      wfSel.add(new Option('전체 월 주간목록', 'all'));
      [...months].reverse().forEach(ym => wfSel.add(new Option(`${ym}월`, ym)));
      populateWeekOptions();
      wfSel.addEventListener('change', () => {
        populateWeekOptions();
        const v = wfSel.value;
        if (v !== 'all') {
          state.selectedWeekKey = '__ALL_WEEKS__';
          document.getElementById('weekSel').value = '__ALL_WEEKS__';
          setDateRange(DATA.dates.findIndex(d => d.startsWith(v)), DATA.dates.map(d => d.startsWith(v)).lastIndexOf(true), 'week');
        } else {
          setDateRange(0, DATA.dates.length - 1, 'week');
        }
      });
      document.getElementById('weekSel').addEventListener('change', e => {
        const v = e.target.value;
        state.selectedWeekKey = v;
        if (v === '__ALL_WEEKS__') {
          const wf = wfSel.value;
          if (wf === 'all') setDateRange(0, DATA.dates.length - 1, 'week');
          else setDateRange(DATA.dates.findIndex(d => d.startsWith(wf)), DATA.dates.map(d => d.startsWith(wf)).lastIndexOf(true), 'week');
        } else {
          const w = weeks.find(x => x.key === v);
          if (w) setDateRange(w.startIdx, w.endIdx, 'day');
        }
      });
      document.getElementById('prevWeekBtn').addEventListener('click', () => {
        const curIdx = weeks.findIndex(w => w.key === state.selectedWeekKey);
        const w = weeks[curIdx > 0 ? curIdx - 1 : weeks.length - 1];
        state.selectedWeekKey = w.key; wfSel.value = 'all'; populateWeekOptions(); document.getElementById('weekSel').value = w.key;
        setDateRange(w.startIdx, w.endIdx, 'day');
      });
      document.getElementById('nextWeekBtn').addEventListener('click', () => {
        const curIdx = weeks.findIndex(w => w.key === state.selectedWeekKey);
        const w = weeks[(curIdx >= 0 && curIdx < weeks.length - 1) ? curIdx + 1 : weeks.length - 1];
        state.selectedWeekKey = w.key; wfSel.value = 'all'; populateWeekOptions(); document.getElementById('weekSel').value = w.key;
        setDateRange(w.startIdx, w.endIdx, 'day');
      });
      document.querySelectorAll('.wpreset-btn').forEach(btn => {
        btn.addEventListener('click', () => {
          const p = btn.dataset.wpreset;
          const li = findLatestActiveIdx();
          if (p === 'thisWeek') {
            const w = weeks[weeks.length - 1];
            state.selectedWeekKey = w.key; populateWeekOptions(); document.getElementById('weekSel').value = w.key;
            setDateRange(w.startIdx, w.endIdx, 'day');
          } else if (p === 'lastWeek') {
            const w = weeks[Math.max(0, weeks.length - 2)];
            state.selectedWeekKey = w.key; populateWeekOptions(); document.getElementById('weekSel').value = w.key;
            setDateRange(w.startIdx, w.endIdx, 'day');
          } else if (p === 'recent4w') {
            state.selectedWeekKey = '__ALL_WEEKS__'; document.getElementById('weekSel').value = '__ALL_WEEKS__';
            setDateRange(Math.max(0, li - 27), li, 'week');
          } else if (p === 'recent8w') {
            state.selectedWeekKey = '__ALL_WEEKS__'; document.getElementById('weekSel').value = '__ALL_WEEKS__';
            setDateRange(Math.max(0, li - 55), li, 'week');
          } else if (p === 'allWeeks') {
            state.selectedWeekKey = '__ALL_WEEKS__'; document.getElementById('weekSel').value = '__ALL_WEEKS__';
            setDateRange(0, DATA.dates.length - 1, 'week');
          }
        });
      });

      // 4) Daily & Custom controls
      const sSel = document.getElementById('startSel');
      const eSel = document.getElementById('endSel');
      const dSel = document.getElementById('daySelect');
      const minD = DATA.dates[0], maxD = DATA.dates[DATA.dates.length - 1];
      ['dayDateInput', 'customStartInput', 'customEndInput'].forEach(id => {
        const el = document.getElementById(id);
        el.min = minD; el.max = maxD;
      });
      DATA.dates.forEach((d, i) => {
        const lbl = `${d} (${getDayOfWeek(d)})`;
        sSel.add(new Option(lbl, i));
        eSel.add(new Option(lbl, i));
        dSel.add(new Option(lbl, i));
      });
      dSel.addEventListener('change', () => { const i = Number(dSel.value); setDateRange(i, i, 'day'); });
      document.getElementById('dayDateInput').addEventListener('change', e => {
        const idx = DATA.dates.indexOf(e.target.value);
        if (idx >= 0) setDateRange(idx, idx, 'day');
      });
      document.getElementById('prevDayBtn').addEventListener('click', () => setDateRange(Math.max(0, state.endIdx - 1), Math.max(0, state.endIdx - 1), 'day'));
      document.getElementById('nextDayBtn').addEventListener('click', () => setDateRange(Math.min(DATA.dates.length - 1, state.endIdx + 1), Math.min(DATA.dates.length - 1, state.endIdx + 1), 'day'));
      document.querySelectorAll('.dpreset-btn').forEach(btn => {
        btn.addEventListener('click', () => {
          const p = btn.dataset.dpreset;
          const li = findLatestActiveIdx();
          if (p === 'latest1') setDateRange(li, li, 'day');
          else if (p === 'recent7') setDateRange(Math.max(0, li - 6), li, 'day');
          else if (p === 'recent14') setDateRange(Math.max(0, li - 13), li, 'day');
          else if (p === 'recent30') setDateRange(Math.max(0, li - 29), li, 'day');
        });
      });
      sSel.addEventListener('change', () => setDateRange(Number(sSel.value), Math.max(Number(sSel.value), state.endIdx)));
      eSel.addEventListener('change', () => setDateRange(Math.min(state.startIdx, Number(eSel.value)), Number(eSel.value)));
      document.getElementById('customStartInput').addEventListener('change', e => {
        const idx = DATA.dates.indexOf(e.target.value);
        if (idx >= 0) setDateRange(idx, Math.max(idx, state.endIdx));
      });
      document.getElementById('customEndInput').addEventListener('change', e => {
        const idx = DATA.dates.indexOf(e.target.value);
        if (idx >= 0) setDateRange(Math.min(state.startIdx, idx), idx);
      });

      document.querySelectorAll('.pmode-btn').forEach(btn => btn.addEventListener('click', () => switchPeriodMode(btn.dataset.pmode)));
      document.getElementById('platSel').addEventListener('change', e => { state.plat = e.target.value; renderAll(); });
      document.getElementById('gradeSel').addEventListener('change', e => { state.grade = e.target.value; renderAll(); });
      document.getElementById('metricSel').addEventListener('change', e => { state.metric = e.target.value; renderAll(); });
      document.getElementById('itemSearch').addEventListener('input', e => { state.search = e.target.value.trim().toLowerCase(); renderAll(); });
      document.getElementById('itemSort').addEventListener('change', e => { state.sortBy = e.target.value; renderAll(); });
      document.getElementById('profitItemSearch').addEventListener('input', e => { state.profitSearch = e.target.value.trim().toLowerCase(); renderAll(); });
      document.getElementById('profitItemSort').addEventListener('change', e => { state.profitSort = e.target.value; renderAll(); });
      document.getElementById('resetDrillBtn').addEventListener('click', () => { state.selectedPart = null; renderAll(); });

      // Contribution Margin Cost Configurator bindings
      const bindCostInput = (id, key) => {
        document.getElementById(id)?.addEventListener('input', e => {
          const val = parseFloat(e.target.value);
          state[key] = Number.isFinite(val) ? Math.max(0, val) : 0;
          renderAll();
        });
      };
      bindCostInput('cfgMbComm', 'mbCommPct');
      bindCostInput('cfgMbChillBox', 'mbChillBoxFee');
      bindCostInput('cfgMbFrozBox', 'mbFrozBoxFee');
      bindCostInput('cfgMbExtra', 'mbExtraBox');
      bindCostInput('cfgTmComm', 'tmCommPct');
      bindCostInput('cfgTmBox', 'tmBoxFee');
      bindCostInput('cfgTmExtra', 'tmExtraBox');

      document.getElementById('tmZeroCostBtn')?.addEventListener('click', () => {
        state.tmCommPct = 0; state.tmBoxFee = 0; state.tmExtraBox = 0;
        syncCostInputs();
        renderAll();
      });
      document.getElementById('resetCostCfgBtn')?.addEventListener('click', () => {
        Object.assign(state, DEFAULT_COST_CFG);
        syncCostInputs();
        renderAll();
      });

      document.querySelectorAll('.keep-btn').forEach(btn => btn.addEventListener('click', () => { state.keep = btn.dataset.keep; renderAll(); }));
      document.querySelectorAll('.cmode-btn').forEach(btn => btn.addEventListener('click', () => { state.chartMode = btn.dataset.cmode; state.chartStyle = 'bar'; renderAll(); }));
      document.querySelectorAll('.cstyle-btn').forEach(btn => btn.addEventListener('click', () => { state.chartStyle = btn.dataset.cstyle; renderAll(); }));
      document.querySelectorAll('.cgran-btn').forEach(btn => btn.addEventListener('click', () => { state.chartGran = btn.dataset.cgran; renderAll(); }));
      document.querySelectorAll('.tab-btn').forEach(btn => btn.addEventListener('click', () => { state.tab = btn.dataset.tab; renderAll(); }));

      syncCostInputs();
      syncControlValues();
    }

    function aggregateRange(sIdx, eIdx, ignoreKeepFilter = false) {
      const nDays = eIdx - sIdx + 1;
      const daily = Array.from({ length: nDays }, (_, i) => ({
        date: DATA.dates[sIdx + i],
        mb_q: 0, mb_kg: 0, mb_amt: 0, mb_chill_amt: 0, mb_froz_amt: 0, mb_chill_q: 0, mb_froz_q: 0, mb_chill_kg: 0, mb_froz_kg: 0,
        tm_q: 0, tm_kg: 0, tm_amt: 0, tm_chill_amt: 0, tm_froz_amt: 0, tm_chill_q: 0, tm_froz_q: 0, tm_chill_kg: 0, tm_froz_kg: 0
      }));

      let mbQ = 0, mbKg = 0, mbAmt = 0, mbChillAmt = 0, mbFrozAmt = 0, mbChillQ = 0, mbFrozQ = 0, mbChillKg = 0, mbFrozKg = 0;
      let tmQ = 0, tmKg = 0, tmAmt = 0, tmChillAmt = 0, tmFrozAmt = 0, tmChillQ = 0, tmFrozQ = 0, tmChillKg = 0, tmFrozKg = 0;

      const partKeepMap = new Map();
      const mbPartKeep = new Map();
      const tmPartKeep = new Map();
      const gradeStats = [
        { p: 0, g: 0, q: 0, kg: 0, amt: 0 }, { p: 0, g: 1, q: 0, kg: 0, amt: 0 },
        { p: 1, g: 0, q: 0, kg: 0, amt: 0 }, { p: 1, g: 1, q: 0, kg: 0, amt: 0 }
      ];

      for (const r of DATA.rows) {
        const [di, ii, q, kg, amt] = r;
        if (di < sIdx || di > eIdx) continue;
        const meta = DATA.items[ii];
        if (state.plat !== 'all' && String(meta.p) !== state.plat) continue;
        if (!ignoreKeepFilter && state.keep !== 'all' && String(meta.k) !== state.keep) continue;
        if (state.grade !== 'all' && String(meta.g) !== state.grade) continue;

        const rowCm = meta.p === 0 ? calcMbItemCost(amt, q, meta.k === 1).cm : calcTmCost(amt, q).cm;
        const gs = gradeStats[meta.p * 2 + meta.g];
        gs.q += q; gs.kg += kg; gs.amt += amt;

        const keepName = DATA.keepings[meta.k];
        const pkKey = `${meta.part}|${keepName}`;
        let pk = partKeepMap.get(pkKey);
        if (!pk) {
          pk = {
            key: pkKey, part: meta.part, keep: keepName, kIdx: meta.k,
            tot_q: 0, tot_kg: 0, tot_amt: 0, tot_cm: 0, mb_q: 0, mb_kg: 0, mb_amt: 0, tm_q: 0, tm_kg: 0, tm_amt: 0,
            byDate: Array.from({ length: nDays }, () => ({ q: 0, kg: 0, amt: 0, cm: 0 }))
          };
          partKeepMap.set(pkKey, pk);
        }
        const ldi = di - sIdx;
        pk.tot_q += q; pk.tot_kg += kg; pk.tot_amt += amt; pk.tot_cm += rowCm;
        pk.byDate[ldi].q += q; pk.byDate[ldi].kg += kg; pk.byDate[ldi].amt += amt; pk.byDate[ldi].cm += rowCm;

        if (meta.p === 0) {
          pk.mb_q += q; pk.mb_kg += kg; pk.mb_amt += amt;
          mbQ += q; mbKg += kg; mbAmt += amt;
          if (meta.k === 0) { mbChillAmt += amt; mbChillQ += q; mbChillKg += kg; } else { mbFrozAmt += amt; mbFrozQ += q; mbFrozKg += kg; }
          const cur = mbPartKeep.get(pkKey) || { part: meta.part, keep: keepName, q: 0, kg: 0, amt: 0, cm: 0 };
          cur.q += q; cur.kg += kg; cur.amt += amt; cur.cm += rowCm;
          mbPartKeep.set(pkKey, cur);
        } else {
          pk.tm_q += q; pk.tm_kg += kg; pk.tm_amt += amt;
          tmQ += q; tmKg += kg; tmAmt += amt;
          if (meta.k === 0) { tmChillAmt += amt; tmChillQ += q; tmChillKg += kg; } else { tmFrozAmt += amt; tmFrozQ += q; tmFrozKg += kg; }
          const cur = tmPartKeep.get(pkKey) || { part: meta.part, keep: keepName, q: 0, kg: 0, amt: 0, cm: 0 };
          cur.q += q; cur.kg += kg; cur.amt += amt; cur.cm += rowCm;
          tmPartKeep.set(pkKey, cur);
        }

        if (!state.selectedPart || state.selectedPart === meta.part) {
          const dObj = daily[ldi];
          if (meta.p === 0) {
            dObj.mb_q += q; dObj.mb_kg += kg; dObj.mb_amt += amt;
            if (meta.k === 0) { dObj.mb_chill_amt += amt; dObj.mb_chill_q += q; dObj.mb_chill_kg += kg; }
            else { dObj.mb_froz_amt += amt; dObj.mb_froz_q += q; dObj.mb_froz_kg += kg; }
          } else {
            dObj.tm_q += q; dObj.tm_kg += kg; dObj.tm_amt += amt;
            if (meta.k === 0) { dObj.tm_chill_amt += amt; dObj.tm_chill_q += q; dObj.tm_chill_kg += kg; }
            else { dObj.tm_froz_amt += amt; dObj.tm_froz_q += q; dObj.tm_froz_kg += kg; }
          }
        }
      }

      return {
        daily, mbQ, mbKg, mbAmt, mbChillAmt, mbFrozAmt, mbChillQ, mbFrozQ, mbChillKg, mbFrozKg,
        tmQ, tmKg, tmAmt, tmChillAmt, tmFrozAmt, tmChillQ, tmFrozQ, tmChillKg, tmFrozKg,
        partKeepList: Array.from(partKeepMap.values()),
        mbList: Array.from(mbPartKeep.values()),
        tmList: Array.from(tmPartKeep.values()),
        gradeStats
      };
    }

    function aggregate() {
      return aggregateRange(state.startIdx, state.endIdx, false);
    }

    function getColors() {
      const cs = getComputedStyle(document.documentElement);
      return {
        muted: cs.getPropertyValue('--muted-foreground').trim() || '#64748b',
        border: cs.getPropertyValue('--border').trim() || '#e2e8f0',
        mb: cs.getPropertyValue('--chart-1').trim() || '#2563eb',
        tm: cs.getPropertyValue('--chart-2').trim() || '#059669',
        chill: cs.getPropertyValue('--chart-3').trim() || '#0284c7',
        froz: cs.getPropertyValue('--chart-4').trim() || '#7c3aed'
      };
    }

    function buildChartBuckets(daily, baseStartIdx = state.startIdx) {
      if (state.chartGran === 'day') {
        return daily.map((d, offset) => {
          const gIdx = baseStartIdx + offset;
          return {
            ...d,
            startIdx: gIdx, endIdx: gIdx, gran: 'day',
            label: d.date.slice(5),
            tableLabel: `${d.date} (${getDayOfWeek(d.date)})`,
            tipTitle: `${d.date} (${getDayOfWeek(d.date)})`
          };
        });
      }
      const bMap = new Map();
      daily.forEach((d, offset) => {
        const gIdx = baseStartIdx + offset;
        let key, label, tableLabel, tipTitle;
        if (state.chartGran === 'year') {
          key = d.date.slice(0, 4);
          label = `${key}년`; tableLabel = `${key}년`; tipTitle = `${key}년 연간 누적`;
        } else if (state.chartGran === 'month') {
          key = d.date.slice(0, 7);
          label = `${key.slice(2)}월`; tableLabel = `${key}월`; tipTitle = `${key}월 월간 누적`;
        } else {
          key = getMondayYmd(d.date);
          const wObj = weeks.find(w => w.key === key);
          label = `${key.slice(5)}~`;
          tableLabel = wObj ? wObj.label : `${key}~ 주간`;
          tipTitle = wObj ? wObj.label : `${key} 주간 누적`;
        }
        let b = bMap.get(key);
        if (!b) {
          b = {
            date: key, gran: state.chartGran, startIdx: gIdx, endIdx: gIdx,
            label, tableLabel, tipTitle,
            mb_q: 0, mb_kg: 0, mb_amt: 0, mb_chill_amt: 0, mb_froz_amt: 0, mb_chill_q: 0, mb_froz_q: 0, mb_chill_kg: 0, mb_froz_kg: 0,
            tm_q: 0, tm_kg: 0, tm_amt: 0, tm_chill_amt: 0, tm_froz_amt: 0, tm_chill_q: 0, tm_froz_q: 0, tm_chill_kg: 0, tm_froz_kg: 0
          };
          bMap.set(key, b);
        } else {
          b.endIdx = gIdx;
        }
        b.mb_q += d.mb_q; b.mb_kg += d.mb_kg; b.mb_amt += d.mb_amt;
        b.mb_chill_amt += d.mb_chill_amt; b.mb_froz_amt += d.mb_froz_amt;
        b.mb_chill_q += d.mb_chill_q; b.mb_froz_q += d.mb_froz_q;
        b.mb_chill_kg += d.mb_chill_kg; b.mb_froz_kg += d.mb_froz_kg;
        b.tm_q += d.tm_q; b.tm_kg += d.tm_kg; b.tm_amt += d.tm_amt;
        b.tm_chill_amt += d.tm_chill_amt; b.tm_froz_amt += d.tm_froz_amt;
        b.tm_chill_q += d.tm_chill_q; b.tm_froz_q += d.tm_froz_q;
        b.tm_chill_kg += d.tm_chill_kg; b.tm_froz_kg += d.tm_froz_kg;
      });
      return Array.from(bMap.values());
    }

    function drawNeonVerticalBar(ctx, x, y, w, h, topCol, botCol, roundTop = true) {
      if (h <= 0 || w <= 0) return;
      const g = ctx.createLinearGradient(0, y, 0, y + h);
      g.addColorStop(0, topCol);
      g.addColorStop(1, botCol);
      ctx.save();
      ctx.fillStyle = g;
      const r = roundTop ? Math.min(6, w / 2, h / 2) : 0;
      ctx.beginPath();
      if (r > 0 && ctx.roundRect) {
        ctx.roundRect(x, y, w, h, [r, r, 0, 0]);
      } else {
        ctx.rect(x, y, w, h);
      }
      ctx.fill();
      ctx.restore();
    }

    function drawSmoothSpline(ctx, pts, baseY, strokeColors, areaTopColor) {
      if (!pts.length) return;
      ctx.save();
      const xStart = pts[0].x, xEnd = pts[pts.length - 1].x;
      const tracePath = () => {
        ctx.beginPath();
        ctx.moveTo(pts[0].x, pts[0].y);
        for (let i = 0; i < pts.length - 1; i++) {
          const p0 = pts[i], p1 = pts[i + 1];
          const cx = (p0.x + p1.x) / 2;
          ctx.bezierCurveTo(cx, p0.y, cx, p1.y, p1.x, p1.y);
        }
      };

      if (pts.length > 1 && areaTopColor) {
        tracePath();
        ctx.lineTo(xEnd, baseY);
        ctx.lineTo(xStart, baseY);
        ctx.closePath();
        const ag = ctx.createLinearGradient(0, Math.min(...pts.map(p => p.y)), 0, baseY);
        ag.addColorStop(0, areaTopColor);
        ag.addColorStop(1, 'rgba(7, 9, 18, 0.0)');
        ctx.fillStyle = ag;
        ctx.fill();
      }

      const sg = ctx.createLinearGradient(xStart, 0, Math.max(xStart + 1, xEnd), 0);
      strokeColors.forEach(([stop, col]) => sg.addColorStop(stop, col));
      tracePath();
      ctx.strokeStyle = sg;
      ctx.lineWidth = 2.6;
      ctx.shadowColor = strokeColors[0][1];
      ctx.shadowBlur = 10;
      ctx.stroke();
      ctx.shadowBlur = 0;

      ctx.shadowBlur = 0;
      const dotStep = Math.max(1, Math.ceil(pts.length / 16));
      const dotFill = document.documentElement.classList.contains('dark') ? '#1e293b' : '#ffffff';
      pts.forEach((p, idx) => {
        if (idx % dotStep !== 0 && idx !== pts.length - 1) return;
        ctx.beginPath();
        ctx.arc(p.x, p.y, 4.5, 0, Math.PI * 2);
        ctx.fillStyle = dotFill;
        ctx.fill();
        ctx.lineWidth = 2.5;
        ctx.strokeStyle = strokeColors[Math.min(strokeColors.length - 1, Math.floor(idx / Math.max(1, pts.length) * strokeColors.length))][1];
        ctx.stroke();
      });
      ctx.restore();
    }

    function getOverviewTrendDailyAndBase() {
      if (state.startIdx < state.endIdx) {
        return { daily: aggregate().daily, baseStart: state.startIdx };
      }
      const endI = state.endIdx;
      let sI = endI;
      if (state.chartGran === 'day') sI = Math.max(0, endI - 13);
      else if (state.chartGran === 'week') sI = Math.max(0, endI - 83);
      else if (state.chartGran === 'month') {
        const yr = DATA.dates[endI].slice(0, 4);
        const f = DATA.dates.findIndex(d => d.startsWith(yr));
        sI = f >= 0 ? f : 0;
      } else {
        sI = 0;
      }
      return { daily: aggregateRange(sI, endI, false).daily, baseStart: sI };
    }

    function drawDailyComparisonChart(_daily) {
      const canvas = document.getElementById('dailyCanvas');
      if (!canvas) return;
      const rect = canvas.parentElement.getBoundingClientRect();
      if (rect.width <= 0 || rect.height <= 0) return;

      const { daily, baseStart } = getOverviewTrendDailyAndBase();
      const buckets = buildChartBuckets(daily, baseStart);
      const dpr = window.devicePixelRatio || 1;
      canvas.width = rect.width * dpr;
      canvas.height = rect.height * dpr;
      const ctx = canvas.getContext('2d');
      ctx.scale(dpr, dpr);

      const W = rect.width, H = rect.height;
      ctx.clearRect(0, 0, W, H);
      const c = getColors();
      const m = state.metric;
      const isDark = document.documentElement.classList.contains('dark');
      const isSingleDayMode = state.startIdx === state.endIdx && state.chartGran === 'day';

      const getMb = d => Math.max(0, m === 'amt' ? d.mb_amt : (m === 'kg' ? d.mb_kg : d.mb_q));
      const getTm = d => Math.max(0, m === 'amt' ? d.tm_amt : (m === 'kg' ? d.tm_kg : d.tm_q));
      const isStacked = state.chartStyle === 'bar' && state.chartMode === 'stacked';
      const maxVal = Math.max(1, ...buckets.map(d => isStacked ? getMb(d) + getTm(d) : Math.max(getMb(d), getTm(d))));

      const padL = 78, padR = 20, padT = 20, padB = 40;
      const plotW = W - padL - padR, plotH = H - padT - padB;

      ctx.strokeStyle = c.border;
      ctx.lineWidth = 1; ctx.fillStyle = c.muted; ctx.font = 'bold 14px Malgun Gothic, sans-serif'; ctx.textAlign = 'right';
      for (let i = 0; i <= 4; i++) {
        const y = padT + plotH - (plotH * i / 4);
        ctx.beginPath(); ctx.moveTo(padL, y); ctx.lineTo(W - padR, y); ctx.stroke();
        ctx.fillText(fmtAxis(maxVal * i / 4, m), padL - 8, y + 5);
      }

      const n = buckets.length;
      const step = plotW / Math.max(1, n);
      state.hitZones = [];
      const labelStep = Math.max(1, Math.ceil(n / 14));
      const mbTop = c.mb, mbBot = c.mb;
      const tmTop = c.tm, tmBot = c.tm;

      if (state.chartStyle === 'spline') {
        const mbPts = [], tmPts = [];
        buckets.forEach((d, i) => {
          const cx = padL + step * i + step / 2;
          if (isSingleDayMode && d.startIdx === state.endIdx) {
            ctx.fillStyle = isDark ? 'rgba(56,189,248,0.14)' : 'rgba(30,58,138,0.08)';
            ctx.fillRect(padL + step * i + 2, padT, Math.max(4, step - 4), plotH);
          }
          mbPts.push({ x: cx, y: padT + plotH - (getMb(d) / maxVal) * plotH });
          tmPts.push({ x: cx, y: padT + plotH - (getTm(d) / maxVal) * plotH });
          state.hitZones.push({ x: padL + step * i, w: step, d });
          ctx.fillStyle = (isSingleDayMode && d.startIdx === state.endIdx) ? c.mb : c.muted;
          ctx.textAlign = 'center';
          if (i % labelStep === 0 || i === n - 1) ctx.fillText(d.label, cx, H - 10);
        });
        drawSmoothSpline(ctx, mbPts, padT + plotH, [[0, mbTop], [1, mbTop]], null);
        drawSmoothSpline(ctx, tmPts, padT + plotH, [[0, tmTop], [1, tmTop]], null);
        return;
      }

      buckets.forEach((d, i) => {
        const mbV = getMb(d), tmV = getTm(d);
        const x0 = padL + step * i;
        const isFocusDay = isSingleDayMode && d.startIdx === state.endIdx;
        if (isFocusDay) {
          ctx.fillStyle = isDark ? 'rgba(56,189,248,0.14)' : 'rgba(30,58,138,0.08)';
          ctx.fillRect(x0 + 2, padT, Math.max(4, step - 4), plotH);
        }
        if (state.chartMode === 'stacked') {
          const bw = Math.min(44, Math.max(3, step * 0.65));
          const bx = x0 + (step - bw) / 2;
          const mbH = (mbV / maxVal) * plotH, tmH = (tmV / maxVal) * plotH;
          if (mbH > 0) drawNeonVerticalBar(ctx, bx, padT + plotH - mbH, bw, mbH, mbTop, mbBot, tmH <= 0);
          if (tmH > 0) drawNeonVerticalBar(ctx, bx, padT + plotH - mbH - tmH, bw, tmH, tmTop, tmBot, true);
        } else {
          const grpW = Math.min(52, Math.max(5, step * 0.76));
          const bw = grpW / 2 - 1.5, gx = x0 + (step - grpW) / 2;
          const mbH = (mbV / maxVal) * plotH, tmH = (tmV / maxVal) * plotH;
          if (mbH > 0) drawNeonVerticalBar(ctx, gx, padT + plotH - mbH, bw, mbH, mbTop, mbBot, true);
          if (tmH > 0) drawNeonVerticalBar(ctx, gx + bw + 3, padT + plotH - tmH, bw, tmH, tmTop, tmBot, true);
        }
        state.hitZones.push({ x: x0, w: step, d });
        ctx.fillStyle = isFocusDay ? c.mb : c.muted;
        ctx.font = isFocusDay ? 'extrabold 14px Malgun Gothic, sans-serif' : 'bold 14px Malgun Gothic, sans-serif';
        ctx.textAlign = 'center';
        if (i % labelStep === 0 || i === n - 1 || isFocusDay) ctx.fillText(d.label, x0 + step / 2, H - 10);
      });
    }

    function drawKeepingChart(daily) {
      const canvas = document.getElementById('keepingCanvas');
      if (!canvas) return;
      const rect = canvas.parentElement.getBoundingClientRect();
      if (rect.width <= 0 || rect.height <= 0) return;

      const buckets = buildChartBuckets(daily);
      const dpr = window.devicePixelRatio || 1;
      canvas.width = rect.width * dpr;
      canvas.height = rect.height * dpr;
      const ctx = canvas.getContext('2d');
      ctx.scale(dpr, dpr);

      const W = rect.width, H = rect.height;
      ctx.clearRect(0, 0, W, H);
      const c = getColors();
      const m = state.metric;
      const isNeon = document.documentElement.classList.contains('solorise-neon');

      const getCh = d => Math.max(0, m === 'amt' ? (d.mb_chill_amt + d.tm_chill_amt) : (m === 'cm' ? (calcMbItemCost(d.mb_chill_amt, d.mb_chill_q, false).cm + calcTmCost(d.tm_chill_amt, d.tm_chill_q).cm) : (m === 'kg' ? (d.mb_chill_kg + d.tm_chill_kg) : (d.mb_chill_q + d.tm_chill_q))));
      const getFr = d => Math.max(0, m === 'amt' ? (d.mb_froz_amt + d.tm_froz_amt) : (m === 'cm' ? (calcMbItemCost(d.mb_froz_amt, d.mb_froz_q, true).cm + calcTmCost(d.tm_froz_amt, d.tm_froz_q).cm) : (m === 'kg' ? (d.mb_froz_kg + d.tm_froz_kg) : (d.mb_froz_q + d.tm_froz_q))));
      const maxVal = Math.max(1, ...buckets.map(d => getCh(d) + getFr(d)));

      const padL = 62, padR = 16, padT = 16, padB = 36;
      const plotW = W - padL - padR, plotH = H - padT - padB;

      ctx.strokeStyle = isNeon ? 'rgba(148, 163, 184, 0.14)' : c.border;
      ctx.lineWidth = 1; ctx.fillStyle = c.muted; ctx.font = '12px sans-serif'; ctx.textAlign = 'right';
      for (let i = 0; i <= 4; i++) {
        const y = padT + plotH - (plotH * i / 4);
        ctx.beginPath(); ctx.moveTo(padL, y); ctx.lineTo(W - padR, y); ctx.stroke();
        ctx.fillText(fmtAxis(maxVal * i / 4, m), padL - 6, y + 4);
      }

      const n = buckets.length;
      const step = plotW / Math.max(1, n);
      const labelStep = Math.max(1, Math.ceil(n / 12));

      buckets.forEach((d, i) => {
        const chV = getCh(d), frV = getFr(d);
        const x0 = padL + step * i;
        const bw = Math.min(42, Math.max(3, step * 0.65));
        const bx = x0 + (step - bw) / 2;
        const chH = (chV / maxVal) * plotH, frH = (frV / maxVal) * plotH;
        if (chH > 0) drawNeonVerticalBar(ctx, bx, padT + plotH - chH, bw, chH, isNeon ? '#00f0ff' : c.chill, isNeon ? '#0284c7' : c.chill, frH <= 0);
        if (frH > 0) drawNeonVerticalBar(ctx, bx, padT + plotH - chH - frH, bw, frH, isNeon ? '#c084fc' : c.froz, isNeon ? '#7e22ce' : c.froz, true);
        ctx.fillStyle = c.muted; ctx.textAlign = 'center';
        if (i % labelStep === 0 || i === n - 1) ctx.fillText(d.label, x0 + step / 2, H - 10);
      });
    }

    function bindTooltip() {
      const canvas = document.getElementById('dailyCanvas');
      const tip = document.getElementById('chartTip');
      canvas.addEventListener('mousemove', e => {
        const rect = canvas.getBoundingClientRect();
        const mx = e.clientX - rect.left;
        const z = state.hitZones.find(h => mx >= h.x && mx <= h.x + h.w);
        if (!z) { tip.classList.add('hidden'); return; }
        const d = z.d;
        tip.innerHTML = `
          <div class="font-bold border-b border-[var(--border)] pb-1 mb-1">${d.tipTitle}</div>
          <div class="flex justify-between gap-3"><span>합산 매출:</span><b>${fmtInt(d.mb_amt + d.tm_amt)}원 (${fmtInt(d.mb_q + d.tm_q)}박스)</b></div>
          <div class="flex justify-between gap-3 mt-1" style="color:var(--chart-1)"><span>● 미트박스:</span><b>${fmtInt(d.mb_amt)}원 (${fmtInt(d.mb_q)}박스)</b></div>
          <div class="text-xs text-[var(--muted-foreground)] pl-3">냉장 ${fmtMan(d.mb_chill_amt)} / 냉동 ${fmtMan(d.mb_froz_amt)}</div>
          <div class="flex justify-between gap-3 mt-1" style="color:var(--chart-2)"><span>● 탑미트:</span><b>${fmtInt(d.tm_amt)}원 (${fmtInt(d.tm_q)}박스)</b></div>
          <div class="text-xs text-[var(--muted-foreground)] pl-3">냉장 ${fmtMan(d.tm_chill_amt)} / 냉동 ${fmtMan(d.tm_froz_amt)}</div>
        `;
        tip.classList.remove('hidden');
        tip.style.left = Math.min(rect.width - 240, Math.max(8, mx - 90)) + 'px';
        tip.style.top = '10px';
      });
      canvas.addEventListener('click', e => {
        const rect = canvas.getBoundingClientRect();
        const mx = e.clientX - rect.left;
        const z = state.hitZones.find(h => mx >= h.x && mx <= h.x + h.w);
        if (z) drillDownBucket(z.d);
      });
      canvas.addEventListener('mouseleave', () => tip.classList.add('hidden'));
    }

    function renderSideTopList(elId, list, totAmt, barVar) {
      const el = document.getElementById(elId);
      const m = state.metric;
      const sorted = [...list].sort((a, b) => b[m] - a[m]).slice(0, 10);
      if (!sorted.length) {
        el.innerHTML = `<div class="text-xs text-[var(--muted-foreground)] py-6 text-center">조건에 해당하는 출고 내역이 없습니다.</div>`;
        return;
      }
      const maxV = Math.max(1, sorted[0][m]);
      el.innerHTML = '';
      sorted.forEach((it, idx) => {
        const w = Math.max(3, (Math.max(0, it[m]) / maxV) * 100);
        const share = totAmt > 0 ? (it.amt / totAmt * 100).toFixed(1) : '0.0';
        const isSel = state.selectedPart === it.part;
        const div = document.createElement('div');
        div.className = 'p-1.5 rounded-lg cursor-pointer transition border text-xs ' +
          (isSel ? 'border-[var(--primary)] bg-[var(--secondary)]' : 'border-transparent hover:bg-[var(--secondary)]');
        div.innerHTML = `
          <div class="flex items-center justify-between gap-2 mb-1">
            <div class="flex items-center gap-1.5 min-w-0">
              <span class="font-medium truncate">${idx + 1}. ${it.part}</span>
              <span class="px-1.5 py-0.5 rounded text-xs font-semibold border border-[var(--border)]">${it.keep}</span>
            </div>
            <span class="tabular-nums shrink-0 font-semibold">${fmtMetric(it[m], m)} <span class="text-[var(--muted-foreground)] font-normal">(${share}%)</span></span>
          </div>
          <div class="w-full h-1.5 rounded-full bg-[var(--background)] overflow-hidden">
            <div class="h-full rounded-full ${barVar === '--chart-1' ? 'neon-bar-cyan' : 'neon-bar-pink'}" style="width:${w}%; background:var(${barVar})"></div>
          </div>
        `;
        div.addEventListener('click', () => { state.selectedPart = state.selectedPart === it.part ? null : it.part; renderAll(); });
        el.appendChild(div);
      });
    }

    function drillDownBucket(b) {
      if (b.gran === 'year') {
        state.pmode = 'month';
        document.getElementById('monthYearSel').value = b.date;
        state.selectedMonth = 'all';
        renderMonthChips();
        setDateRange(b.startIdx, b.endIdx, 'month');
      } else if (b.gran === 'month') {
        state.pmode = 'month';
        document.getElementById('monthYearSel').value = b.date.slice(0, 4);
        state.selectedMonth = b.date;
        renderMonthChips();
        setDateRange(b.startIdx, b.endIdx, 'day');
      } else if (b.gran === 'week') {
        state.pmode = 'week';
        state.selectedWeekKey = b.date;
        populateWeekOptions();
        document.getElementById('weekSel').value = b.date;
        setDateRange(b.startIdx, b.endIdx, 'day');
      } else if (b.gran === 'day' && state.startIdx !== state.endIdx) {
        state.pmode = 'day';
        setDateRange(b.startIdx, b.endIdx, 'day');
      }
    }

    function renderDailyCompareTable(agg) {
      const granNames = { year: '연도별', month: '월간별', week: '주간별', day: '일간별' };
      const gLabel = granNames[state.chartGran] || '기간별';
      document.getElementById('periodCompareTitle').textContent = `${gLabel} 미트박스 · 탑미트 매출 및 냉장/냉동 한눈에 보기`;
      document.getElementById('periodColTh').textContent = gLabel.replace('별', '');

      let sumTotA = 0, sumTotQ = 0, sumMbA = 0, sumMbCh = 0, sumMbFr = 0, sumMbQ = 0, sumTmA = 0, sumTmCh = 0, sumTmFr = 0, sumTmQ = 0;
      const buckets = buildChartBuckets(agg.daily);
      const rowsDesc = [...buckets].reverse();
      const tbody = document.getElementById('dailyCompareBody');
      tbody.innerHTML = '';

      rowsDesc.forEach(d => {
        const ta = d.mb_amt + d.tm_amt, tq = d.mb_q + d.tm_q;
        sumTotA += ta; sumTotQ += tq;
        sumMbA += d.mb_amt; sumMbCh += d.mb_chill_amt; sumMbFr += d.mb_froz_amt; sumMbQ += d.mb_q;
        sumTmA += d.tm_amt; sumTmCh += d.tm_chill_amt; sumTmFr += d.tm_froz_amt; sumTmQ += d.tm_q;
        const mbPct = ta > 0 ? Math.max(0, Math.min(100, d.mb_amt / ta * 100)) : 0;
        const tmPct = ta > 0 ? 100 - mbPct : 0;
        const tr = document.createElement('tr');
        tr.className = 'border-b border-[var(--border)] hover:bg-[var(--secondary)] cursor-pointer transition';
        tr.innerHTML = `
          <td class="py-1.5 px-2 text-center font-medium whitespace-nowrap">${d.tableLabel}</td>
          <td class="py-1.5 px-2 text-right font-bold">${fmtInt(ta)}</td>
          <td class="py-1.5 px-2 text-right">${fmtInt(tq)}</td>
          <td class="py-1.5 px-2 text-right font-semibold" style="color:var(--chart-1)">${d.mb_amt ? fmtInt(d.mb_amt) : '-'}</td>
          <td class="py-1.5 px-2 text-right text-[var(--muted-foreground)]">${d.mb_amt ? `${fmtMan(d.mb_chill_amt)} / ${fmtMan(d.mb_froz_amt)}` : '-'}</td>
          <td class="py-1.5 px-2 text-right text-[var(--muted-foreground)]">${d.mb_q ? fmtInt(d.mb_q) : '-'}</td>
          <td class="py-1.5 px-2 text-right font-semibold" style="color:var(--chart-2)">${d.tm_amt ? fmtInt(d.tm_amt) : '-'}</td>
          <td class="py-1.5 px-2 text-right text-[var(--muted-foreground)]">${d.tm_amt ? `${fmtMan(d.tm_chill_amt)} / ${fmtMan(d.tm_froz_amt)}` : '-'}</td>
          <td class="py-1.5 px-2 text-right text-[var(--muted-foreground)]">${d.tm_q ? fmtInt(d.tm_q) : '-'}</td>
          <td class="py-1.5 px-2">
            ${ta > 0 ? `<div class="w-full h-2 rounded-full overflow-hidden flex bg-[var(--background)]"><div style="width:${mbPct.toFixed(1)}%;background:var(--chart-1)"></div><div style="width:${tmPct.toFixed(1)}%;background:var(--chart-2)"></div></div><div class="text-xs text-[var(--muted-foreground)] mt-0.5">${mbPct.toFixed(0)}% : ${tmPct.toFixed(0)}%</div>` : '-'}
          </td>`;
        tr.addEventListener('click', () => drillDownBucket(d));
        tbody.appendChild(tr);
      });

      const totMbPct = sumTotA > 0 ? (sumMbA / sumTotA * 100).toFixed(1) : '0.0';
      const totTmPct = sumTotA > 0 ? (sumTmA / sumTotA * 100).toFixed(1) : '0.0';
      document.getElementById('dailyCompareFoot').innerHTML = `
        <tr class="font-bold bg-[var(--secondary)]">
          <td class="py-2.5 px-2 text-center">합계 (${buckets.length}구간 · ${agg.daily.length}일)</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(sumTotA)}</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(sumTotQ)}</td>
          <td class="py-2.5 px-2 text-right" style="color:var(--chart-1)">${fmtInt(sumMbA)}</td>
          <td class="py-2.5 px-2 text-right text-[var(--muted-foreground)]">${fmtMan(sumMbCh)} / ${fmtMan(sumMbFr)}</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(sumMbQ)}</td>
          <td class="py-2.5 px-2 text-right" style="color:var(--chart-2)">${fmtInt(sumTmA)}</td>
          <td class="py-2.5 px-2 text-right text-[var(--muted-foreground)]">${fmtMan(sumTmCh)} / ${fmtMan(sumTmFr)}</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(sumTmQ)}</td>
          <td class="py-2.5 px-2 text-xs">${totMbPct}% : ${totTmPct}%</td>
        </tr>`;
    }

    function renderMonthlyTable() {
      const mMap = new Map();
      months.forEach(ym => {
        const dayCnt = DATA.dates.filter(d => d.startsWith(ym)).length;
        mMap.set(ym, { ym, days: dayCnt, mbA: 0, mbCh: 0, mbFr: 0, tmA: 0, tmCh: 0, tmFr: 0, q: 0, kg: 0 });
      });
      for (const [di, ii, q, kg, amt] of DATA.rows) {
        const ym = DATA.dates[di].slice(0, 7);
        const meta = DATA.items[ii];
        const m = mMap.get(ym);
        m.q += q; m.kg += kg;
        if (meta.p === 0) { m.mbA += amt; if (meta.k === 0) m.mbCh += amt; else m.mbFr += amt; }
        else { m.tmA += amt; if (meta.k === 0) m.tmCh += amt; else m.tmFr += amt; }
      }
      const tbody = document.getElementById('monthlyBody');
      tbody.innerHTML = '';
      Array.from(mMap.values()).reverse().forEach(m => {
        const ta = m.mbA + m.tmA;
        const dailyAvg = m.days > 0 ? ta / m.days : 0;
        const mbSh = ta > 0 ? (m.mbA / ta * 100).toFixed(1) : '0.0';
        const tmSh = ta > 0 ? (m.tmA / ta * 100).toFixed(1) : '0.0';
        const tr = document.createElement('tr');
        tr.className = 'border-b border-[var(--border)] hover:bg-[var(--secondary)] cursor-pointer';
        tr.innerHTML = `
          <td class="py-2 px-2 text-center font-bold">${m.ym} <span class="text-[var(--muted-foreground)] font-normal">(${m.days}일)</span></td>
          <td class="py-2 px-2 text-right font-bold">${fmtInt(ta)}</td>
          <td class="py-2 px-2 text-right text-[var(--muted-foreground)]">${fmtMan(dailyAvg)}/일</td>
          <td class="py-2 px-2 text-right">${fmtInt(m.q)}</td>
          <td class="py-2 px-2 text-right">${fmtKg(m.kg)}</td>
          <td class="py-2 px-2 text-right font-semibold" style="color:var(--chart-1)">${fmtInt(m.mbA)}</td>
          <td class="py-2 px-2 text-right text-[var(--muted-foreground)]">${fmtMan(m.mbCh)} / ${fmtMan(m.mbFr)}</td>
          <td class="py-2 px-2 text-right font-semibold" style="color:var(--chart-2)">${fmtInt(m.tmA)}</td>
          <td class="py-2 px-2 text-right text-[var(--muted-foreground)]">${fmtMan(m.tmCh)} / ${fmtMan(m.tmFr)}</td>
          <td class="py-2 px-2 text-right">${mbSh}% : ${tmSh}%</td>
        `;
        tr.addEventListener('click', () => {
          const s = DATA.dates.findIndex(d => d.startsWith(m.ym));
          const e = DATA.dates.map(d => d.startsWith(m.ym)).lastIndexOf(true);
          state.tab = 'daily';
          state.pmode = 'month';
          document.getElementById('monthYearSel').value = m.ym.slice(0, 4);
          state.selectedMonth = m.ym;
          renderMonthChips();
          setDateRange(s, e, 'day');
        });
        tbody.appendChild(tr);
      });
      let totA = 0, totQ = 0, totKg = 0, totMbA = 0, totMbCh = 0, totMbFr = 0, totTmA = 0, totTmCh = 0, totTmFr = 0;
      mMap.forEach(m => { totA += m.mbA + m.tmA; totQ += m.q; totKg += m.kg; totMbA += m.mbA; totMbCh += m.mbCh; totMbFr += m.mbFr; totTmA += m.tmA; totTmCh += m.tmCh; totTmFr += m.tmFr; });
      const mbTotSh = totA > 0 ? (totMbA / totA * 100).toFixed(1) : '0.0';
      const tmTotSh = totA > 0 ? (totTmA / totA * 100).toFixed(1) : '0.0';
      document.getElementById('monthlyFoot').innerHTML = `
        <tr class="font-bold bg-[var(--secondary)]">
          <td class="py-2.5 px-2 text-center">누적 합계 (${months.length}개월)</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(totA)}</td>
          <td class="py-2.5 px-2 text-right">${fmtMan(totA / DATA.dates.length)}/일</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(totQ)}</td>
          <td class="py-2.5 px-2 text-right">${fmtKg(totKg)}</td>
          <td class="py-2.5 px-2 text-right" style="color:var(--chart-1)">${fmtInt(totMbA)}</td>
          <td class="py-2.5 px-2 text-right text-[var(--muted-foreground)]">${fmtMan(totMbCh)} / ${fmtMan(totMbFr)}</td>
          <td class="py-2.5 px-2 text-right" style="color:var(--chart-2)">${fmtInt(totTmA)}</td>
          <td class="py-2.5 px-2 text-right text-[var(--muted-foreground)]">${fmtMan(totTmCh)} / ${fmtMan(totTmFr)}</td>
          <td class="py-2.5 px-2 text-right">${mbTotSh}% : ${tmTotSh}%</td>
        </tr>`;
    }

    function renderHeatmap(agg) {
      const m = state.metric;
      const isMoney = m === 'amt' || m === 'cm';
      const keyName = m === 'amt' ? 'tot_amt' : (m === 'cm' ? 'tot_cm' : (m === 'kg' ? 'tot_kg' : 'tot_q'));
      const sorted = [...agg.partKeepList].sort((a, b) => b[keyName] - a[keyName]);
      const datesSlice = DATA.dates.slice(state.startIdx, state.endIdx + 1);
      const effGran = (state.chartGran === 'day' && datesSlice.length > 95) ? 'week' : state.chartGran;
      const granNames = { year: '연도별 집계', month: '월간별 집계', week: '주간별 집계', day: '일간별 집계' };
      const getColKey = d => effGran === 'year' ? d.slice(0, 4) : (effGran === 'month' ? d.slice(0, 7) : (effGran === 'week' ? getMondayYmd(d) : d));
      const getColHead = k => effGran === 'year' ? `${k}년` : (effGran === 'month' ? k : (effGran === 'week' ? `${k.slice(5)}~` : k.slice(5)));
      const colKeys = Array.from(new Set(datesSlice.map(getColKey)));

      document.getElementById('heatmapSub').textContent = `${granNames[effGran] || '기간별 집계'} · 단위: ${isMoney ? '만원' : (m === 'kg' ? 'kg' : '박스')} · 선택 기간 ${datesSlice[0]} ~ ${datesSlice[datesSlice.length - 1]}`;
      const rowsCells = sorted.map(it => {
        if (effGran === 'day') return { it, cells: it.byDate.map(c => c[m]) };
        const sums = new Map(colKeys.map(k => [k, 0]));
        it.byDate.forEach((c, idx) => {
          const bk = getColKey(datesSlice[idx]);
          sums.set(bk, (sums.get(bk) || 0) + c[m]);
        });
        return { it, cells: colKeys.map(k => sums.get(k) || 0) };
      });
      let maxCell = 1;
      rowsCells.forEach(rc => rc.cells.forEach(v => { if (v > maxCell) maxCell = v; }));

      let html = `<thead><tr class="border-b border-[var(--border)] text-[var(--muted-foreground)]"><th class="py-2 px-2 text-left sticky left-0 bg-[var(--card)] min-w-[165px]">품목 [보관]</th><th class="py-2 px-2 text-right min-w-[76px]">합계</th>`;
      colKeys.forEach(k => { html += `<th class="py-2 px-1 text-center min-w-[54px] whitespace-nowrap">${getColHead(k)}</th>`; });
      html += `</tr></thead><tbody>`;
      rowsCells.forEach(({ it, cells }) => {
        const totDisp = m === 'amt' ? fmtMan(it.tot_amt) : (m === 'cm' ? fmtMan(it.tot_cm) : (m === 'kg' ? Math.round(it.tot_kg).toLocaleString('ko-KR') : fmtInt(it.tot_q)));
        html += `<tr class="border-b border-[var(--border)] hover:bg-[var(--secondary)]"><td class="py-1.5 px-2 font-medium sticky left-0 bg-[var(--card)] truncate">${it.part} <span class="text-[var(--muted-foreground)]">[${it.keep}]</span></td><td class="py-1.5 px-2 text-right font-semibold">${totDisp}</td>`;
        cells.forEach(v => {
          if (v <= 0) html += `<td class="py-1.5 px-1 text-center text-[var(--muted-foreground)] opacity-30">-</td>`;
          else {
            const r = Math.min(1, Math.max(0.14, v / maxCell));
            const disp = isMoney ? Math.round(v / 10000).toLocaleString('ko-KR') : (m === 'kg' ? Math.round(v).toLocaleString('ko-KR') : fmtInt(v));
            html += `<td class="py-1.5 px-1 text-center font-medium" style="background: color-mix(in srgb, var(--chart-1) ${Math.round(r * 65)}%, transparent)">${disp}</td>`;
          }
        });
        html += `</tr>`;
      });
      html += `</tbody>`;
      document.getElementById('heatmapTable').innerHTML = html;
    }

    // ===============================================================
    // VIEW 2 RENDERER: 플랫폼별 공헌이익 분석 (profit)
    // ===============================================================
    function drawProfitChart(daily) {
      const canvas = document.getElementById('profitCanvas');
      if (!canvas) return;
      const rect = canvas.parentElement.getBoundingClientRect();
      if (rect.width <= 0 || rect.height <= 0) return;

      const buckets = buildChartBuckets(daily);
      const dpr = window.devicePixelRatio || 1;
      canvas.width = rect.width * dpr;
      canvas.height = rect.height * dpr;
      const ctx = canvas.getContext('2d');
      ctx.scale(dpr, dpr);

      const W = rect.width, H = rect.height;
      ctx.clearRect(0, 0, W, H);
      const c = getColors();
      const isNeon = document.documentElement.classList.contains('solorise-neon');

      const getMbCm = d => Math.max(0, calcMbBucketCost(d).cm);
      const getTmCm = d => Math.max(0, calcTmCost(d.tm_amt, d.tm_q).cm);
      const isStacked = state.chartStyle === 'bar' && state.chartMode === 'stacked';
      const maxVal = Math.max(1, ...buckets.map(d => isStacked ? getMbCm(d) + getTmCm(d) : Math.max(getMbCm(d), getTmCm(d))));

      const padL = 62, padR = 16, padT = 16, padB = 36;
      const plotW = W - padL - padR, plotH = H - padT - padB;

      ctx.strokeStyle = isNeon ? 'rgba(148, 163, 184, 0.14)' : c.border;
      ctx.lineWidth = 1; ctx.fillStyle = c.muted; ctx.font = '12px sans-serif'; ctx.textAlign = 'right';
      for (let i = 0; i <= 4; i++) {
        const y = padT + plotH - (plotH * i / 4);
        ctx.beginPath(); ctx.moveTo(padL, y); ctx.lineTo(W - padR, y); ctx.stroke();
        ctx.fillText(fmtMan(maxVal * i / 4), padL - 6, y + 4);
      }

      const n = buckets.length;
      const step = plotW / Math.max(1, n);
      state.profitHitZones = [];
      const labelStep = Math.max(1, Math.ceil(n / 14));
      const mbTop = isNeon ? '#00f0ff' : c.mb, mbBot = isNeon ? '#0284c7' : c.mb;
      const tmTop = isNeon ? '#ff3b9a' : c.tm, tmBot = isNeon ? '#9333ea' : c.tm;

      if (state.chartStyle === 'spline') {
        const mbPts = [], tmPts = [];
        buckets.forEach((d, i) => {
          const cx = padL + step * i + step / 2;
          mbPts.push({ x: cx, y: padT + plotH - (getMbCm(d) / maxVal) * plotH });
          tmPts.push({ x: cx, y: padT + plotH - (getTmCm(d) / maxVal) * plotH });
          state.profitHitZones.push({ x: padL + step * i, w: step, d });
          ctx.fillStyle = c.muted; ctx.textAlign = 'center';
          if (i % labelStep === 0 || i === n - 1) ctx.fillText(d.label, cx, H - 10);
        });
        drawSmoothSpline(ctx, mbPts, padT + plotH, [[0, mbTop], [1, mbTop]], isNeon ? 'rgba(0, 240, 255, 0.20)' : null);
        drawSmoothSpline(ctx, tmPts, padT + plotH, [[0, tmTop], [1, tmTop]], isNeon ? 'rgba(255, 46, 147, 0.18)' : null);
        return;
      }

      buckets.forEach((d, i) => {
        const mbV = getMbCm(d), tmV = getTmCm(d);
        const x0 = padL + step * i;
        if (state.chartMode === 'stacked') {
          const bw = Math.min(44, Math.max(3, step * 0.65));
          const bx = x0 + (step - bw) / 2;
          const mbH = (mbV / maxVal) * plotH, tmH = (tmV / maxVal) * plotH;
          if (mbH > 0) drawNeonVerticalBar(ctx, bx, padT + plotH - mbH, bw, mbH, mbTop, mbBot, tmH <= 0);
          if (tmH > 0) drawNeonVerticalBar(ctx, bx, padT + plotH - mbH - tmH, bw, tmH, tmTop, tmBot, true);
        } else {
          const grpW = Math.min(52, Math.max(5, step * 0.76));
          const bw = grpW / 2 - 1.5, gx = x0 + (step - grpW) / 2;
          const mbH = (mbV / maxVal) * plotH, tmH = (tmV / maxVal) * plotH;
          if (mbH > 0) drawNeonVerticalBar(ctx, gx, padT + plotH - mbH, bw, mbH, mbTop, mbBot, true);
          if (tmH > 0) drawNeonVerticalBar(ctx, gx + bw + 3, padT + plotH - tmH, bw, tmH, tmTop, tmBot, true);
        }
        state.profitHitZones.push({ x: x0, w: step, d });
        ctx.fillStyle = c.muted; ctx.textAlign = 'center';
        if (i % labelStep === 0 || i === n - 1) ctx.fillText(d.label, x0 + step / 2, H - 10);
      });
    }

    function bindProfitTooltip() {
      const canvas = document.getElementById('profitCanvas');
      const tip = document.getElementById('profitTip');
      if (!canvas || !tip) return;
      canvas.addEventListener('mousemove', e => {
        const rect = canvas.getBoundingClientRect();
        const mx = e.clientX - rect.left;
        const z = state.profitHitZones.find(h => mx >= h.x && mx <= h.x + h.w);
        if (!z) { tip.classList.add('hidden'); return; }
        const d = z.d;
        const mbC = calcMbBucketCost(d);
        const tmC = calcTmCost(d.tm_amt, d.tm_q);
        const totSales = d.mb_amt + d.tm_amt;
        const totCm = mbC.cm + tmC.cm;
        const cmPct = totSales > 0 ? (totCm / totSales * 100).toFixed(2) : '0.00';
        tip.innerHTML = `
          <div class="font-bold border-b border-[var(--border)] pb-1 mb-1">${d.tipTitle}</div>
          <div class="flex justify-between gap-3"><span>합산 공헌이익:</span><b>${fmtInt(totCm)}원 (${cmPct}%)</b></div>
          <div class="text-xs text-[var(--muted-foreground)]">총 차감비용: -${fmtInt(mbC.totCost + tmC.totCost)}원</div>
          <div class="flex justify-between gap-3 mt-1" style="color:var(--chart-1)"><span>● 미트박스 공헌이익:</span><b>${fmtInt(mbC.cm)}원</b></div>
          <div class="text-xs text-[var(--muted-foreground)] pl-3">수수료 -${fmtMan(mbC.comm)} / 보관(냉장 ${fmtInt(mbC.chillBoxCost)}·냉동 ${fmtInt(mbC.frozBoxCost)})</div>
          <div class="flex justify-between gap-3 mt-1" style="color:var(--chart-2)"><span>● 탑미트 공헌이익:</span><b>${fmtInt(tmC.cm)}원</b></div>
          <div class="text-xs text-[var(--muted-foreground)] pl-3">수수료 -${fmtMan(tmC.comm)} / 박스운임 -${fmtInt(tmC.boxCost)}원</div>
        `;
        tip.classList.remove('hidden');
        tip.style.left = Math.min(rect.width - 265, Math.max(8, mx - 95)) + 'px';
        tip.style.top = '10px';
      });
      canvas.addEventListener('click', e => {
        const rect = canvas.getBoundingClientRect();
        const mx = e.clientX - rect.left;
        const z = state.profitHitZones.find(h => mx >= h.x && mx <= h.x + h.w);
        if (z) drillDownBucket(z.d);
      });
      canvas.addEventListener('mouseleave', () => tip.classList.add('hidden'));
    }

    function renderProfitAnalysisView(agg) {
      const mbC = calcMbSplitCost(agg.mbChillAmt, agg.mbChillQ, agg.mbFrozAmt, agg.mbFrozQ);
      const tmC = calcTmCost(agg.tmAmt, agg.tmQ);
      const totSales = agg.mbAmt + agg.tmAmt;
      const totQ = agg.mbQ + agg.tmQ;
      const totCost = mbC.totCost + tmC.totCost;
      const totCm = mbC.cm + tmC.cm;

      const totCmRate = totSales > 0 ? (totCm / totSales * 100).toFixed(2) : '0.00';
      const mbCmRate = agg.mbAmt > 0 ? (mbC.cm / agg.mbAmt * 100).toFixed(2) : '0.00';
      const tmCmRate = agg.tmAmt > 0 ? (tmC.cm / agg.tmAmt * 100).toFixed(2) : '0.00';

      const mbBoxCm = agg.mbQ > 0 ? mbC.cm / agg.mbQ : 0;
      const tmBoxCm = agg.tmQ > 0 ? tmC.cm / agg.tmQ : 0;
      const mbBoxDeduct = agg.mbQ > 0 ? mbC.totCost / agg.mbQ : 0;
      const tmBoxDeduct = agg.tmQ > 0 ? tmC.totCost / agg.tmQ : 0;

      document.getElementById('profitKpiGrid').innerHTML = `
        <div class="bg-[var(--card)] border border-[var(--primary)] rounded-xl p-3.5">
          <div class="flex items-center justify-between gap-1 text-xs whitespace-nowrap">
            <span class="font-bold text-[var(--primary)]">합산 공헌이익</span>
            <span class="font-semibold tabular-nums">${totCmRate}%</span>
          </div>
          <div class="text-base xl:text-lg font-bold tabular-nums whitespace-nowrap mt-1">${fmtInt(totCm)}원</div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">총차감 -${fmtEok(totCost)} · 박스당 ${totQ > 0 ? fmtInt(totCm / totQ) : 0}원</div>
        </div>
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="flex items-center justify-between gap-1 text-xs whitespace-nowrap">
            <span class="font-semibold" style="color:var(--chart-1)">● 미트박스 공헌이익</span>
            <span class="font-semibold tabular-nums">${mbCmRate}%</span>
          </div>
          <div class="text-base xl:text-lg font-bold tabular-nums whitespace-nowrap mt-1">${fmtInt(mbC.cm)}원</div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">박스당 ${fmtInt(mbBoxCm)}원 · kg당 ${agg.mbKg > 0 ? fmtInt(mbC.cm / agg.mbKg) : 0}원</div>
        </div>
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="flex items-center justify-between gap-1 text-xs whitespace-nowrap">
            <span class="font-semibold" style="color:var(--error)">미트박스 제외비용</span>
            <span class="text-[var(--muted-foreground)] tabular-nums">-${fmtInt(mbBoxDeduct)}/박스</span>
          </div>
          <div class="text-base xl:text-lg font-bold tabular-nums whitespace-nowrap mt-1" style="color:var(--error)">-${fmtInt(mbC.totCost)}원</div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">수수료 ${fmtEok(mbC.comm)} + 보관(냉장 ${fmtMan(mbC.chillBoxCost)}·냉동 ${fmtMan(mbC.frozBoxCost)})</div>
        </div>
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="flex items-center justify-between gap-1 text-xs whitespace-nowrap">
            <span class="font-semibold" style="color:var(--chart-2)">● 탑미트 공헌이익</span>
            <span class="font-semibold tabular-nums">${tmCmRate}%</span>
          </div>
          <div class="text-base xl:text-lg font-bold tabular-nums whitespace-nowrap mt-1">${fmtInt(tmC.cm)}원</div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">박스당 ${fmtInt(tmBoxCm)}원 · kg당 ${agg.tmKg > 0 ? fmtInt(tmC.cm / agg.tmKg) : 0}원</div>
        </div>
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="flex items-center justify-between gap-1 text-xs whitespace-nowrap">
            <span class="font-semibold" style="color:var(--error)">탑미트 제외비용</span>
            <span class="text-[var(--muted-foreground)] tabular-nums">-${fmtInt(tmBoxDeduct)}/박스</span>
          </div>
          <div class="text-base xl:text-lg font-bold tabular-nums whitespace-nowrap mt-1" style="color:var(--error)">-${fmtInt(tmC.totCost)}원</div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">수수료 ${fmtEok(tmC.comm)} + 박스운임 ${fmtMan(tmC.boxCost)}원</div>
        </div>
      `;

      const granTitleMap = { year: '연도별', month: '월간별', week: '주간별', day: '일간별' };
      const gTitle = granTitleMap[state.chartGran] || '기간별';
      document.getElementById('profitChartTitle').textContent = `${state.selectedPart ? `[${state.selectedPart}] ` : ''}미트박스 · 탑미트 ${gTitle} 공헌이익 추이 비교`;
      requestAnimationFrame(() => drawProfitChart(agg.daily));

      // Per-box Unit Economics + Break-even box price (Chilled vs Frozen)
      const mbAvgBoxSales = agg.mbQ > 0 ? agg.mbAmt / agg.mbQ : 0;
      const mbAvgComm = agg.mbQ > 0 ? mbC.comm / agg.mbQ : 0;
      const mbAvgStorage = agg.mbQ > 0 ? mbC.boxCost / agg.mbQ : 0;

      const tmAvgBoxSales = agg.tmQ > 0 ? agg.tmAmt / agg.tmQ : 0;
      const tmAvgComm = agg.tmQ > 0 ? tmC.comm / agg.tmQ : 0;
      const tmAvgFixed = state.tmBoxFee + state.tmExtraBox;

      const rateDiff = (state.mbCommPct - state.tmCommPct) / 100;
      const chillFixedDiff = tmAvgFixed - (state.mbChillBoxFee + state.mbExtraBox);
      const frozFixedDiff = tmAvgFixed - (state.mbFrozBoxFee + state.mbExtraBox);
      const beChill = (rateDiff > 0 && chillFixedDiff > 0) ? Math.round(chillFixedDiff / rateDiff) : null;
      const beFroz = (rateDiff > 0 && frozFixedDiff > 0) ? Math.round(frozFixedDiff / rateDiff) : null;

      document.getElementById('unitEconBox').innerHTML = `
        <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-1.5">
          <div class="font-bold" style="color:var(--chart-1)">● 미트박스 1박스 평균 손익</div>
          <div class="flex justify-between"><span>박스당 출고매출:</span><b class="tabular-nums">${fmtInt(mbAvgBoxSales)}원</b></div>
          <div class="flex justify-between text-[var(--muted-foreground)]"><span>(-) 판매수수료(${state.mbCommPct}%):</span><span class="tabular-nums">-${fmtInt(mbAvgComm)}원</span></div>
          <div class="flex justify-between text-[var(--muted-foreground)]"><span>(-) 보관비(냉장${fmtInt(state.mbChillBoxFee)}·냉동${fmtInt(state.mbFrozBoxFee)}):</span><span class="tabular-nums">평균 -${fmtInt(mbAvgStorage)}원</span></div>
          <div class="flex justify-between pt-1 border-t border-[var(--border)] font-bold"><span>(=) 박스당 공헌이익:</span><span class="tabular-nums" style="color:var(--chart-1)">${fmtInt(mbBoxCm)}원 (${mbCmRate}%)</span></div>
        </div>
        <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-1.5">
          <div class="font-bold" style="color:var(--chart-2)">● 탑미트 1박스 평균 손익</div>
          <div class="flex justify-between"><span>박스당 출고매출:</span><b class="tabular-nums">${fmtInt(tmAvgBoxSales)}원</b></div>
          <div class="flex justify-between text-[var(--muted-foreground)]"><span>(-) 판매수수료(${state.tmCommPct}%):</span><span class="tabular-nums">-${fmtInt(tmAvgComm)}원</span></div>
          <div class="flex justify-between text-[var(--muted-foreground)]"><span>(-) 박스당 운임·추가비:</span><span class="tabular-nums">-${fmtInt(tmAvgFixed)}원</span></div>
          <div class="flex justify-between pt-1 border-t border-[var(--border)] font-bold"><span>(=) 박스당 공헌이익:</span><span class="tabular-nums" style="color:var(--chart-2)">${fmtInt(tmBoxCm)}원 (${tmCmRate}%)</span></div>
        </div>
        ${(beChill && beFroz) ? `
        <div class="p-2.5 rounded-lg bg-[var(--secondary)] leading-relaxed">
          <b>손익분기 박스단가: 냉장 ${fmtInt(beChill)}원 · 냉동 ${fmtInt(beFroz)}원</b><br/>
          <span class="text-[var(--muted-foreground)]">박스당 금액이 손익분기 초과인 구이류는 탑미트가, 미만인 저단가 냉동 부산물(냉동보관 <b>${fmtInt(state.mbFrozBoxFee)}원/박스</b>)·전지는 미트박스가 유리합니다.</span>
        </div>` : ''}
      `;

      // Same-Item Gross vs Net Contribution Margin/kg Reversal Table
      const compRows = agg.partKeepList.filter(it => it.mb_kg >= 20 && it.tm_kg >= 20).map(it => {
        const mbGrossUp = it.mb_amt / it.mb_kg;
        const tmGrossUp = it.tm_amt / it.tm_kg;
        const mbNetUp = calcMbItemCost(it.mb_amt, it.mb_q, it.kIdx === 1).cm / it.mb_kg;
        const tmNetUp = calcTmCost(it.tm_amt, it.tm_q).cm / it.tm_kg;
        const grossMbWin = mbGrossUp >= tmGrossUp;
        const netMbWin = mbNetUp >= tmNetUp;
        const reversed = grossMbWin !== netMbWin;
        const netGap = mbNetUp - tmNetUp;
        return { ...it, mbGrossUp, tmGrossUp, mbNetUp, tmNetUp, grossMbWin, netMbWin, reversed, netGap, absNetGap: Math.abs(netGap) };
      }).sort((a, b) => (b.reversed - a.reversed) || (b.tot_amt - a.tot_amt));

      const revCount = compRows.filter(r => r.reversed).length;
      document.getElementById('reversalCountBadge').textContent = `양사 동시판매 ${compRows.length}종 중 외형↔실질수익 역전 ${revCount}종 발견`;

      const revBody = document.getElementById('profitReversalBody');
      revBody.innerHTML = compRows.length ? compRows.map(r => `
        <tr class="border-b border-[var(--border)] hover:bg-[var(--secondary)] cursor-pointer" data-jump-part="${r.part}">
          <td class="py-2 px-2 font-semibold whitespace-nowrap">
            ${r.part} <span class="text-[var(--muted-foreground)]">[${r.keep}]</span>
            ${r.reversed ? `<span class="ml-1 px-1.5 py-0.5 rounded font-bold" style="background:color-mix(in srgb, var(--warning) 22%, transparent); color:var(--warning)">★역전</span>` : ''}
          </td>
          <td class="py-2 px-2 text-right text-[var(--muted-foreground)] whitespace-nowrap">${fmtInt(r.mbGrossUp)}원</td>
          <td class="py-2 px-2 text-right font-bold whitespace-nowrap" style="color:var(--chart-1)">${fmtInt(r.mbNetUp)}원</td>
          <td class="py-2 px-2 text-right text-[var(--muted-foreground)] whitespace-nowrap">${fmtInt(r.tmGrossUp)}원</td>
          <td class="py-2 px-2 text-right font-bold whitespace-nowrap" style="color:var(--chart-2)">${fmtInt(r.tmNetUp)}원</td>
          <td class="py-2 px-2 text-right font-bold whitespace-nowrap">${r.netMbWin ? '+' : '-'}${fmtInt(r.absNetGap)}원</td>
          <td class="py-2 px-2 text-center whitespace-nowrap">
            <span class="px-2 py-0.5 rounded font-semibold" style="background:color-mix(in srgb, var(${r.netMbWin ? '--chart-1' : '--chart-2'}) 16%, transparent); color:var(${r.netMbWin ? '--chart-1' : '--chart-2'})">${r.netMbWin ? '미트박스 순익우위' : '탑미트 순익우위'}</span>
          </td>
        </tr>
      `).join('') : `<tr><td colspan="7" class="py-6 text-center text-[var(--muted-foreground)]">플랫폼 선택을 [전체 통합]으로 두면 양사 공헌이익 단가 비교가 표시됩니다.</td></tr>`;

      revBody.querySelectorAll('tr[data-jump-part]').forEach(tr => {
        tr.addEventListener('click', () => { state.selectedPart = tr.dataset.jumpPart; renderAll(); });
      });

      // Period Contribution Margin Settlement Table
      document.getElementById('profitPeriodTitle').textContent = `${gTitle} 매출 · 차감비용(수수료/보관·운임비) · 공헌이익 정산표`;
      document.getElementById('profitPeriodColTh').textContent = gTitle.replace('별', '');
      const buckets = buildChartBuckets(agg.daily);
      const pBody = document.getElementById('profitPeriodBody');
      pBody.innerHTML = '';
      let sSales = 0, sCost = 0, sCm = 0, sMbS = 0, sMbCost = 0, sMbCm = 0, sTmS = 0, sTmCost = 0, sTmCm = 0;

      [...buckets].reverse().forEach(d => {
        const mbB = calcMbBucketCost(d);
        const tmB = calcTmCost(d.tm_amt, d.tm_q);
        const rowS = d.mb_amt + d.tm_amt;
        const rowCost = mbB.totCost + tmB.totCost;
        const rowCm = mbB.cm + tmB.cm;
        const rowRate = rowS > 0 ? (rowCm / rowS * 100).toFixed(1) : '0.0';
        sSales += rowS; sCost += rowCost; sCm += rowCm;
        sMbS += d.mb_amt; sMbCost += mbB.totCost; sMbCm += mbB.cm;
        sTmS += d.tm_amt; sTmCost += tmB.totCost; sTmCm += tmB.cm;

        const tr = document.createElement('tr');
        tr.className = 'border-b border-[var(--border)] hover:bg-[var(--secondary)] cursor-pointer transition';
        tr.innerHTML = `
          <td class="py-1.5 px-2 text-center font-medium whitespace-nowrap">${d.tableLabel}</td>
          <td class="py-1.5 px-2 text-right">${fmtInt(rowS)}</td>
          <td class="py-1.5 px-2 text-right" style="color:var(--error)">-${fmtInt(rowCost)}</td>
          <td class="py-1.5 px-2 text-right font-bold">${fmtInt(rowCm)} <span class="text-[var(--muted-foreground)] font-normal">(${rowRate}%)</span></td>
          <td class="py-1.5 px-2 text-right text-[var(--muted-foreground)]">${d.mb_amt ? fmtInt(d.mb_amt) : '-'}</td>
          <td class="py-1.5 px-2 text-right text-[var(--muted-foreground)]">${d.mb_amt || d.mb_q ? `-${fmtInt(mbB.totCost)}` : '-'}</td>
          <td class="py-1.5 px-2 text-right font-semibold" style="color:var(--chart-1)">${d.mb_amt || d.mb_q ? fmtInt(mbB.cm) : '-'}</td>
          <td class="py-1.5 px-2 text-right text-[var(--muted-foreground)]">${d.tm_amt ? fmtInt(d.tm_amt) : '-'}</td>
          <td class="py-1.5 px-2 text-right text-[var(--muted-foreground)]">${d.tm_amt || d.tm_q ? `-${fmtInt(tmB.totCost)}` : '-'}</td>
          <td class="py-1.5 px-2 text-right font-semibold" style="color:var(--chart-2)">${d.tm_amt || d.tm_q ? fmtInt(tmB.cm) : '-'}</td>
        `;
        tr.addEventListener('click', () => drillDownBucket(d));
        pBody.appendChild(tr);
      });

      const totRateFoot = sSales > 0 ? (sCm / sSales * 100).toFixed(2) : '0.00';
      document.getElementById('profitPeriodFoot').innerHTML = `
        <tr class="font-bold bg-[var(--secondary)]">
          <td class="py-2.5 px-2 text-center">합계 (${buckets.length}구간)</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(sSales)}</td>
          <td class="py-2.5 px-2 text-right" style="color:var(--error)">-${fmtInt(sCost)}</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(sCm)} (${totRateFoot}%)</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(sMbS)}</td>
          <td class="py-2.5 px-2 text-right" style="color:var(--error)">-${fmtInt(sMbCost)}</td>
          <td class="py-2.5 px-2 text-right" style="color:var(--chart-1)">${fmtInt(sMbCm)}</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(sTmS)}</td>
          <td class="py-2.5 px-2 text-right" style="color:var(--error)">-${fmtInt(sTmCost)}</td>
          <td class="py-2.5 px-2 text-right" style="color:var(--chart-2)">${fmtInt(sTmCm)}</td>
        </tr>
      `;

      // Item x Platform Box Deduction & Contribution Margin Table
      const itemPlatRows = [];
      agg.partKeepList.forEach(it => {
        if (it.mb_amt !== 0 || it.mb_q !== 0) {
          const c = calcMbItemCost(it.mb_amt, it.mb_q, it.kIdx === 1);
          itemPlatRows.push({
            pi: 0, plat: '미트박스', part: it.part, keep: it.keep, q: it.mb_q, kg: it.mb_kg, sales: it.mb_amt,
            comm: c.comm, boxCost: c.boxCost, totCost: c.totCost, cm: c.cm,
            marginPct: it.mb_amt > 0 ? (c.cm / it.mb_amt * 100) : 0,
            perBoxDeduct: it.mb_q > 0 ? (c.totCost / it.mb_q) : 0,
            perBoxCm: it.mb_q > 0 ? (c.cm / it.mb_q) : 0,
            perKgCm: it.mb_kg > 0 ? (c.cm / it.mb_kg) : 0
          });
        }
        if (it.tm_amt !== 0 || it.tm_q !== 0) {
          const c = calcTmCost(it.tm_amt, it.tm_q);
          itemPlatRows.push({
            pi: 1, plat: '탑미트', part: it.part, keep: it.keep, q: it.tm_q, kg: it.tm_kg, sales: it.tm_amt,
            comm: c.comm, boxCost: c.boxCost, totCost: c.totCost, cm: c.cm,
            marginPct: it.tm_amt > 0 ? (c.cm / it.tm_amt * 100) : 0,
            perBoxDeduct: it.tm_q > 0 ? (c.totCost / it.tm_q) : 0,
            perBoxCm: it.tm_q > 0 ? (c.cm / it.tm_q) : 0,
            perKgCm: it.tm_kg > 0 ? (c.cm / it.tm_kg) : 0
          });
        }
      });

      const filteredRows = itemPlatRows.filter(r => !state.profitSearch || r.part.toLowerCase().includes(state.profitSearch));
      filteredRows.sort((a, b) => {
        if (state.profitSort === 'box_cm_desc') return b.perBoxCm - a.perBoxCm;
        if (state.profitSort === 'margin_asc') return a.marginPct - b.marginPct;
        if (state.profitSort === 'cost_desc') return b.totCost - a.totCost;
        return b.cm - a.cm;
      });

      let fQ = 0, fSales = 0, fComm = 0, fBoxC = 0, fTotC = 0, fCm = 0, fKg = 0;
      const iBody = document.getElementById('profitItemBody');
      iBody.innerHTML = '';
      filteredRows.forEach((r, idx) => {
        fQ += r.q; fSales += r.sales; fComm += r.comm; fBoxC += r.boxCost; fTotC += r.totCost; fCm += r.cm; fKg += r.kg;
        const tr = document.createElement('tr');
        tr.className = 'border-b border-[var(--border)] hover:bg-[var(--secondary)] cursor-pointer';
        tr.innerHTML = `
          <td class="py-1.5 px-2 text-center">${idx + 1}</td>
          <td class="py-1.5 px-2 text-center font-semibold whitespace-nowrap" style="color:var(${r.pi === 0 ? '--chart-1' : '--chart-2'})">${r.plat}</td>
          <td class="py-1.5 px-2 font-medium whitespace-nowrap">${r.part} <span class="text-[var(--muted-foreground)]">[${r.keep}]</span></td>
          <td class="py-1.5 px-2 text-right">${fmtInt(r.q)}</td>
          <td class="py-1.5 px-2 text-right">${fmtInt(r.sales)}</td>
          <td class="py-1.5 px-2 text-right text-[var(--muted-foreground)]">-${fmtInt(r.comm)}</td>
          <td class="py-1.5 px-2 text-right text-[var(--muted-foreground)]">-${fmtInt(r.boxCost)}</td>
          <td class="py-1.5 px-2 text-right whitespace-nowrap" style="color:var(--error)">-${fmtInt(r.perBoxDeduct)}원</td>
          <td class="py-1.5 px-2 text-right font-bold">${fmtInt(r.cm)}</td>
          <td class="py-1.5 px-2 text-right font-semibold">${r.marginPct.toFixed(2)}%</td>
          <td class="py-1.5 px-2 text-right whitespace-nowrap">${fmtInt(r.perBoxCm)}원</td>
          <td class="py-1.5 px-2 text-right font-semibold whitespace-nowrap">${fmtInt(r.perKgCm)}원</td>
        `;
        tr.addEventListener('click', () => { state.selectedPart = r.part; renderAll(); });
        iBody.appendChild(tr);
      });

      const fRate = fSales > 0 ? (fCm / fSales * 100).toFixed(2) : '0.00';
      document.getElementById('profitItemFoot').innerHTML = `
        <tr class="font-bold bg-[var(--secondary)]">
          <td class="py-2.5 px-2 text-center">합계</td>
          <td class="py-2.5 px-2 text-center">-</td>
          <td class="py-2.5 px-2">${filteredRows.length}개 항목</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(fQ)}</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(fSales)}</td>
          <td class="py-2.5 px-2 text-right">-${fmtInt(fComm)}</td>
          <td class="py-2.5 px-2 text-right">-${fmtInt(fBoxC)}</td>
          <td class="py-2.5 px-2 text-right" style="color:var(--error)">-${fQ > 0 ? fmtInt(fTotC / fQ) : 0}원</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(fCm)}</td>
          <td class="py-2.5 px-2 text-right">${fRate}%</td>
          <td class="py-2.5 px-2 text-right">${fQ > 0 ? fmtInt(fCm / fQ) : 0}원</td>
          <td class="py-2.5 px-2 text-right">${fKg > 0 ? fmtInt(fCm / fKg) : 0}원</td>
        </tr>
      `;
    }

    // ===============================================================
    // VIEW 3 RENDERER: 품목별 심층 분석
    // ===============================================================
    function renderItemAnalysisView(agg) {
      const grandAmt = agg.mbAmt + agg.tmAmt;
      const grandQ = agg.mbQ + agg.tmQ;
      const sortedByAmt = [...agg.partKeepList].filter(x => x.tot_amt > 0).sort((a, b) => b.tot_amt - a.tot_amt);
      const uniqueParts = new Set(sortedByAmt.map(x => x.part)).size;
      const top5Amt = sortedByAmt.slice(0, 5).reduce((s, x) => s + x.tot_amt, 0);
      const top5Share = grandAmt > 0 ? (top5Amt / grandAmt * 100).toFixed(1) : '0.0';

      // Both-platform items with unit price gap
      const overlapItems = sortedByAmt.filter(it => it.mb_kg >= 20 && it.tm_kg >= 20).map(it => {
        const mbUp = it.mb_amt / it.mb_kg;
        const tmUp = it.tm_amt / it.tm_kg;
        return { ...it, mbUp, tmUp, gap: mbUp - tmUp, absGap: Math.abs(mbUp - tmUp) };
      }).sort((a, b) => b.absGap - a.absGap);

      // Exclusive / single-channel skewed items (>= 3,000,000 KRW, minor channel < 3%)
      const exclusiveItems = sortedByAmt.filter(it => {
        if (it.tot_amt < 3000000) return false;
        const minShare = Math.min(it.mb_amt, it.tm_amt) / it.tot_amt;
        return minShare < 0.03;
      });
      const exclSum = exclusiveItems.reduce((s, x) => s + x.tot_amt, 0);

      const topGap = overlapItems[0];
      document.getElementById('itemSummaryCards').innerHTML = `
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="text-xs text-[var(--muted-foreground)]">출고 활성 품목 포트폴리오</div>
          <div class="text-lg font-bold mt-1 tabular-nums">${sortedByAmt.length}개 품목군 <span class="text-xs font-normal text-[var(--muted-foreground)]">(${uniqueParts}개 부위)</span></div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">1위: ${sortedByAmt[0] ? `${sortedByAmt[0].part}[${sortedByAmt[0].keep}] (${fmtEok(sortedByAmt[0].tot_amt)})` : '-'}</div>
        </div>
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="text-xs text-[var(--muted-foreground)]">상위 5대 품목 매출 집중도</div>
          <div class="text-lg font-bold mt-1 tabular-nums">${top5Share}% <span class="text-xs font-normal text-[var(--muted-foreground)]">(${fmtEok(top5Amt)})</span></div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">${Number(top5Share) >= 45 ? '주력 삼겹·목심·전지 의존도 높음' : '부위별 고른 분산 유지'}</div>
        </div>
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="text-xs text-[var(--muted-foreground)]">양사 동시판매 단가 비교군</div>
          <div class="text-lg font-bold mt-1 tabular-nums">${overlapItems.length}개 품목군</div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">${topGap ? `최대 격차: ${topGap.part}[${topGap.keep}] (${fmtInt(topGap.absGap)}원/kg)` : '플랫폼 필터 전체 선택 시 비교'}</div>
        </div>
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="text-xs text-[var(--muted-foreground)]">단일채널 편중(미입점) 규모</div>
          <div class="text-lg font-bold mt-1 tabular-nums">${exclusiveItems.length}개 품목 · ${fmtEok(exclSum)}</div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">상대 플랫폼 신규 입점 시 외형 확대 타깃</div>
        </div>
      `;

      // Category Portfolio
      const catMap = new Map();
      sortedByAmt.forEach(it => {
        const cat = classifyPartCategory(it.part);
        const cur = catMap.get(cat) || { cat, amt: 0, mbAmt: 0, tmAmt: 0, kg: 0, q: 0 };
        cur.amt += it.tot_amt; cur.mbAmt += it.mb_amt; cur.tmAmt += it.tm_amt; cur.kg += it.tot_kg; cur.q += it.tot_q;
        catMap.set(cat, cur);
      });
      const catList = Array.from(catMap.values()).sort((a, b) => b.amt - a.amt);
      document.getElementById('categoryPortfolioBox').innerHTML = catList.map(c => {
        const sh = grandAmt > 0 ? (c.amt / grandAmt * 100).toFixed(1) : '0.0';
        const mbSh = c.amt > 0 ? (c.mbAmt / c.amt * 100).toFixed(0) : 0;
        const up = c.kg > 0 ? fmtInt(c.amt / c.kg) : '-';
        return `
          <div class="p-2.5 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-1.5 text-xs">
            <div class="flex items-center justify-between gap-2">
              <span class="font-bold">${c.cat}</span>
              <span class="font-bold tabular-nums">${fmtEok(c.amt)} <span class="text-[var(--muted-foreground)] font-normal">(전체의 ${sh}% · 평균 ${up}원/kg)</span></span>
            </div>
            <div class="w-full h-2.5 rounded-full overflow-hidden flex bg-[var(--secondary)]">
              <div style="width:${mbSh}%; background:var(--chart-1)"></div>
              <div style="width:${100 - mbSh}%; background:var(--chart-2)"></div>
            </div>
            <div class="flex justify-between text-xs text-[var(--muted-foreground)] tabular-nums">
              <span style="color:var(--chart-1)">미트박스 ${fmtMan(c.mbAmt)} (${mbSh}%)</span>
              <span>총 ${fmtInt(c.q)}박스 · ${fmtKg(c.kg)}kg</span>
              <span style="color:var(--chart-2)">탑미트 ${fmtMan(c.tmAmt)} (${100 - mbSh}%)</span>
            </div>
          </div>`;
      }).join('');

      // Grade comparison (일반 vs 암퇘지)
      const [mbGen, mbSow, tmGen, tmSow] = agg.gradeStats;
      const mbTot = mbGen.amt + mbSow.amt, tmTot = tmGen.amt + tmSow.amt;
      const mbSowPct = mbTot > 0 ? (mbSow.amt / mbTot * 100).toFixed(1) : '0.0';
      const tmSowPct = tmTot > 0 ? (tmSow.amt / tmTot * 100).toFixed(1) : '0.0';
      document.getElementById('gradeCompareBox').innerHTML = `
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
          <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-1.5">
            <div class="font-bold" style="color:var(--chart-1)">● 미트박스 원료돈 구성</div>
            <div class="flex justify-between"><span>일반(한돈):</span><b class="tabular-nums">${fmtEok(mbGen.amt)} (${(100 - Number(mbSowPct)).toFixed(1)}%)</b></div>
            <div class="flex justify-between"><span>암퇘지 전용:</span><b class="tabular-nums">${fmtEok(mbSow.amt)} (${mbSowPct}%)</b></div>
            <div class="text-[var(--muted-foreground)] pt-1 border-t border-[var(--border)]">암퇘지 단가: <b>${mbSow.kg > 0 ? fmtInt(mbSow.amt / mbSow.kg) : '-'}원/kg</b> (${fmtInt(mbSow.q)}박스)</div>
          </div>
          <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-1.5">
            <div class="font-bold" style="color:var(--chart-2)">● 탑미트 원료돈 구성</div>
            <div class="flex justify-between"><span>일반(한돈):</span><b class="tabular-nums">${fmtEok(tmGen.amt)} (${(100 - Number(tmSowPct)).toFixed(1)}%)</b></div>
            <div class="flex justify-between"><span>암퇘지 전용:</span><b class="tabular-nums">${fmtEok(tmSow.amt)} (${tmSowPct}%)</b></div>
            <div class="text-[var(--muted-foreground)] pt-1 border-t border-[var(--border)]">암퇘지 단가: <b>${tmSow.kg > 0 ? fmtInt(tmSow.amt / tmSow.kg) : '-'}원/kg</b> (${fmtInt(tmSow.q)}박스)</div>
          </div>
        </div>
        <div class="p-3 rounded-lg bg-[var(--secondary)] text-xs leading-relaxed">
          <b>핵심 시사점:</b> 탑미트 내 <b>암퇘지 매출 비중은 ${tmSowPct}%</b>(${fmtEok(tmSow.amt)})로 미트박스(${mbSowPct}%) 대비 월등히 높습니다.
          암퇘지 삼겹·미박삼겹·미박전지는 탑미트 바이어의 고정 재구매 수요가 강하므로 탑미트 주력 구색으로 우선 배정하는 것이 유리합니다.
        </div>
      `;

      // Price Gap Table
      const pgBody = document.getElementById('priceGapBody');
      pgBody.innerHTML = overlapItems.length ? overlapItems.map(it => {
        const mbWin = it.gap >= 0;
        const pct = (Math.abs(it.gap) / Math.min(it.mbUp, it.tmUp) * 100).toFixed(1);
        return `
          <tr class="border-b border-[var(--border)] hover:bg-[var(--secondary)] cursor-pointer" data-jump-part="${it.part}">
            <td class="py-2 px-2 font-medium">${it.part} <span class="text-[var(--muted-foreground)]">[${it.keep}]</span></td>
            <td class="py-2 px-2 text-right font-semibold" style="color:var(--chart-1)">${fmtInt(it.mbUp)}원</td>
            <td class="py-2 px-2 text-right font-semibold" style="color:var(--chart-2)">${fmtInt(it.tmUp)}원</td>
            <td class="py-2 px-2 text-right font-bold">${mbWin ? '+' : '-'}${fmtInt(it.absGap)}원 <span class="text-[var(--muted-foreground)] font-normal">(${pct}%)</span></td>
            <td class="py-2 px-2 text-center">
              <span class="px-2 py-0.5 rounded font-semibold" style="background:color-mix(in srgb, var(${mbWin ? '--chart-1' : '--chart-2'}) 16%, transparent); color:var(${mbWin ? '--chart-1' : '--chart-2'})">${mbWin ? '미트박스 우위' : '탑미트 우위'}</span>
            </td>
          </tr>`;
      }).join('') : `<tr><td colspan="5" class="py-6 text-center text-[var(--muted-foreground)]">플랫폼 선택을 [전체 통합]으로 두면 양사 단가 격차가 표시됩니다.</td></tr>`;

      pgBody.querySelectorAll('tr[data-jump-part]').forEach(tr => {
        tr.addEventListener('click', () => { state.selectedPart = tr.dataset.jumpPart; switchNav('overview'); });
      });

      // Exclusive Items Table
      const exBody = document.getElementById('exclusiveItemBody');
      exBody.innerHTML = exclusiveItems.length ? exclusiveItems.map(it => {
        const isMbOnly = it.mb_amt > it.tm_amt;
        const mainAmt = isMbOnly ? it.mb_amt : it.tm_amt;
        const mainQ = isMbOnly ? it.mb_q : it.tm_q;
        const mainKg = isMbOnly ? it.mb_kg : it.tm_kg;
        const up = mainKg > 0 ? fmtInt(mainAmt / mainKg) : '-';
        return `
          <tr class="border-b border-[var(--border)] hover:bg-[var(--secondary)] cursor-pointer" data-jump-part="${it.part}">
            <td class="py-2 px-2 font-medium">${it.part} <span class="text-[var(--muted-foreground)]">[${it.keep}]</span></td>
            <td class="py-2 px-2 text-right font-bold">${fmtInt(mainAmt)}원</td>
            <td class="py-2 px-2 text-right">${fmtInt(mainQ)}박스</td>
            <td class="py-2 px-2 text-right text-[var(--muted-foreground)]">${up}원</td>
            <td class="py-2 px-2 text-center">
              <span class="px-2 py-0.5 rounded font-semibold bg-[var(--secondary)]">${isMbOnly ? '탑미트 미입점/공백' : '미트박스 공백'}</span>
            </td>
          </tr>`;
      }).join('') : `<tr><td colspan="5" class="py-6 text-center text-[var(--muted-foreground)]">해당 조건에서 편중 품목이 없습니다.</td></tr>`;

      exBody.querySelectorAll('tr[data-jump-part]').forEach(tr => {
        tr.addEventListener('click', () => { state.selectedPart = tr.dataset.jumpPart; switchNav('overview'); });
      });

      // Full Item Compare Table
      const list = agg.partKeepList.filter(it => !state.search || it.part.toLowerCase().includes(state.search)).sort((a, b) => b[state.sortBy] - a[state.sortBy]);
      const tbody = document.getElementById('itemCompareBody');
      tbody.innerHTML = '';
      list.forEach((it, idx) => {
        const sh = grandAmt > 0 ? (it.tot_amt / grandAmt * 100).toFixed(1) : '0.0';
        const mbUp = it.mb_kg > 0 ? fmtInt(it.mb_amt / it.mb_kg) : '-';
        const tmUp = it.tm_kg > 0 ? fmtInt(it.tm_amt / it.tm_kg) : '-';
        const tr = document.createElement('tr');
        tr.className = 'border-b border-[var(--border)] cursor-pointer transition hover:bg-[var(--secondary)]';
        tr.innerHTML = `
          <td class="py-2 px-2 text-center">${idx + 1}</td>
          <td class="py-2 px-2 font-medium">${it.part}</td>
          <td class="py-2 px-2 text-center">${it.keep}</td>
          <td class="py-2 px-2 text-right font-bold">${fmtInt(it.tot_amt)}</td>
          <td class="py-2 px-2 text-right text-[var(--muted-foreground)]">${sh}%</td>
          <td class="py-2 px-2 text-right">${fmtInt(it.tot_q)}</td>
          <td class="py-2 px-2 text-right" style="color:var(--chart-1)">${it.mb_amt ? fmtInt(it.mb_amt) : '-'}</td>
          <td class="py-2 px-2 text-right text-[var(--muted-foreground)]">${it.mb_q ? fmtInt(it.mb_q) : '-'}</td>
          <td class="py-2 px-2 text-right text-[var(--muted-foreground)]">${mbUp}</td>
          <td class="py-2 px-2 text-right" style="color:var(--chart-2)">${it.tm_amt ? fmtInt(it.tm_amt) : '-'}</td>
          <td class="py-2 px-2 text-right text-[var(--muted-foreground)]">${it.tm_q ? fmtInt(it.tm_q) : '-'}</td>
          <td class="py-2 px-2 text-right text-[var(--muted-foreground)]">${tmUp}</td>
        `;
        tr.addEventListener('click', () => { state.selectedPart = it.part; switchNav('overview'); });
        tbody.appendChild(tr);
      });
      document.getElementById('itemCompareFoot').innerHTML = `
        <tr class="font-bold bg-[var(--secondary)]">
          <td class="py-2.5 px-2 text-center">합계</td>
          <td class="py-2.5 px-2">총 ${list.length}개 품목·보관군</td>
          <td class="py-2.5 px-2 text-center">-</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(grandAmt)}</td>
          <td class="py-2.5 px-2 text-right">100.0%</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(grandQ)}</td>
          <td class="py-2.5 px-2 text-right" style="color:var(--chart-1)">${fmtInt(agg.mbAmt)}</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(agg.mbQ)}</td>
          <td class="py-2.5 px-2 text-right">${agg.mbKg > 0 ? fmtInt(agg.mbAmt / agg.mbKg) : '-'}</td>
          <td class="py-2.5 px-2 text-right" style="color:var(--chart-2)">${fmtInt(agg.tmAmt)}</td>
          <td class="py-2.5 px-2 text-right">${fmtInt(agg.tmQ)}</td>
          <td class="py-2.5 px-2 text-right">${agg.tmKg > 0 ? fmtInt(agg.tmAmt / agg.tmKg) : '-'}</td>
        </tr>`;
    }

    // ===============================================================
    // VIEW 3 RENDERER: 보관방법(냉장/냉동) 분석
    // ===============================================================
    function computeMarkdownPairs(partKeepList) {
      const byPart = new Map();
      partKeepList.forEach(it => {
        const obj = byPart.get(it.part) || { part: it.part, chill: null, froz: null };
        if (it.keep === '냉장') obj.chill = it; else obj.froz = it;
        byPart.set(it.part, obj);
      });
      const pairs = [];
      byPart.forEach(v => {
        if (v.chill && v.froz && v.chill.tot_kg >= 15 && v.froz.tot_kg >= 15) {
          const cUp = v.chill.tot_amt / v.chill.tot_kg;
          const fUp = v.froz.tot_amt / v.froz.tot_kg;
          const lossPerKg = cUp - fUp;
          const lossPct = cUp > 0 ? (lossPerKg / cUp * 100) : 0;
          pairs.push({
            part: v.part, chillUp: cUp, frozUp: fUp, lossPerKg, lossPct,
            frozKg: v.froz.tot_kg, frozAmt: v.froz.tot_amt, chillAmt: v.chill.tot_amt
          });
        }
      });
      return pairs.sort((a, b) => b.lossPct - a.lossPct);
    }

    function renderKeepingAnalysisView() {
      // Use full keeping comparison even if user clicked keeping button, or respect platform/grade/period
      const aggFull = aggregateRange(state.startIdx, state.endIdx, true);
      const totAmt = aggFull.mbAmt + aggFull.tmAmt;
      const totQ = aggFull.mbQ + aggFull.tmQ;
      const chillAmt = aggFull.mbChillAmt + aggFull.tmChillAmt;
      const frozAmt = aggFull.mbFrozAmt + aggFull.tmFrozAmt;
      const chillQ = aggFull.mbChillQ + aggFull.tmChillQ;
      const frozQ = aggFull.mbFrozQ + aggFull.tmFrozQ;
      const chillKg = aggFull.mbChillKg + aggFull.tmChillKg;
      const frozKg = aggFull.mbFrozKg + aggFull.tmFrozKg;

      const chillUp = chillKg > 0 ? chillAmt / chillKg : 0;
      const frozUp = frozKg > 0 ? frozAmt / frozKg : 0;
      const frozBoxPct = totQ > 0 ? (frozQ / totQ * 100) : 0;
      const frozAmtPct = totAmt > 0 ? (frozAmt / totAmt * 100) : 0;

      const pairs = computeMarkdownPairs(aggFull.partKeepList);
      const avgMarkdown = pairs.length ? (pairs.reduce((s, p) => s + p.lossPct, 0) / pairs.length) : 0;

      document.getElementById('keepingSummaryCards').innerHTML = `
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="text-xs font-semibold" style="color:var(--chart-3)">냉장(Chilled) 실적 · 단가</div>
          <div class="text-lg font-bold mt-1 tabular-nums">${fmtEok(chillAmt)} <span class="text-xs font-normal text-[var(--muted-foreground)]">(${(100 - frozAmtPct).toFixed(1)}%)</span></div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">평균 <b>${fmtInt(chillUp)}원/kg</b> · ${fmtInt(chillQ)}박스</div>
        </div>
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="text-xs font-semibold" style="color:var(--chart-4)">냉동(Frozen) 실적 · 단가</div>
          <div class="text-lg font-bold mt-1 tabular-nums">${fmtEok(frozAmt)} <span class="text-xs font-normal text-[var(--muted-foreground)]">(${frozAmtPct.toFixed(1)}%)</span></div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">평균 <b>${fmtInt(frozUp)}원/kg</b> · ${fmtInt(frozQ)}박스</div>
        </div>
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="text-xs text-[var(--muted-foreground)]">냉동 수량 vs 매출 비대칭 격차</div>
          <div class="text-lg font-bold mt-1 tabular-nums">수량 ${frozBoxPct.toFixed(1)}% vs 매출 ${frozAmtPct.toFixed(1)}%</div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">물류 박스의 절반 가까이가 저단가 냉동에 소요</div>
        </div>
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="text-xs text-[var(--muted-foreground)]">동일부위 냉장→냉동 평균 감가율</div>
          <div class="text-lg font-bold mt-1 tabular-nums" style="color:var(--error)">-${avgMarkdown.toFixed(1)}% <span class="text-xs font-normal text-[var(--muted-foreground)]">(${pairs.length}개 부위 평균)</span></div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">${pairs[0] ? `최대 감가: ${pairs[0].part} (-${pairs[0].lossPct.toFixed(1)}%)` : '-'}</div>
        </div>
      `;

      // Asymmetry comparison card
      const mbFrozQShare = aggFull.mbQ > 0 ? (aggFull.mbFrozQ / aggFull.mbQ * 100).toFixed(1) : '0.0';
      const mbFrozAShare = aggFull.mbAmt > 0 ? (aggFull.mbFrozAmt / aggFull.mbAmt * 100).toFixed(1) : '0.0';
      const tmFrozQShare = aggFull.tmQ > 0 ? (aggFull.tmFrozQ / aggFull.tmQ * 100).toFixed(1) : '0.0';
      const tmFrozAShare = aggFull.tmAmt > 0 ? (aggFull.tmFrozAmt / aggFull.tmAmt * 100).toFixed(1) : '0.0';

      const mbKeepCost = calcMbSplitCost(aggFull.mbChillAmt, aggFull.mbChillQ, aggFull.mbFrozAmt, aggFull.mbFrozQ);
      document.getElementById('keepingAsymmetryBox').innerHTML = `
        <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-2 text-xs">
          <div class="font-bold" style="color:var(--chart-1)">● 미트박스 냉장 : 냉동 비대칭 · 보관비 차등</div>
          <div>박스 비중: <b>냉장 ${(100 - Number(mbFrozQShare)).toFixed(1)}% : 냉동 ${mbFrozQShare}%</b> (${fmtInt(aggFull.mbFrozQ)}박스)</div>
          <div>매출 비중: <b>냉장 ${(100 - Number(mbFrozAShare)).toFixed(1)}% : 냉동 ${mbFrozAShare}%</b> (${fmtEok(aggFull.mbFrozAmt)})</div>
          <div>보관비 차감: <b>냉장 ${fmtInt(state.mbChillBoxFee)}원/박스(-${fmtMan(mbKeepCost.chillBoxCost)}) · 냉동 ${fmtInt(state.mbFrozBoxFee)}원/박스(-${fmtMan(mbKeepCost.frozBoxCost)})</b></div>
          <div class="text-[var(--muted-foreground)]">냉동 평균단가 <b>${aggFull.mbFrozKg > 0 ? fmtInt(aggFull.mbFrozAmt / aggFull.mbFrozKg) : '-'}원/kg</b> · 냉동 공헌이익 <b>${fmtEok(mbKeepCost.frozCm)}</b></div>
        </div>
        <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-2 text-xs">
          <div class="font-bold" style="color:var(--chart-2)">● 탑미트 냉장 : 냉동 구조</div>
          <div>박스 비중: <b>냉장 ${(100 - Number(tmFrozQShare)).toFixed(1)}% : 냉동 ${tmFrozQShare}%</b> (${fmtInt(aggFull.tmFrozQ)}박스)</div>
          <div>매출 비중: <b>냉장 ${(100 - Number(tmFrozAShare)).toFixed(1)}% : 냉동 ${tmFrozAShare}%</b> (${fmtEok(aggFull.tmFrozAmt)})</div>
          <div class="text-[var(--muted-foreground)]">냉동 평균단가 <b>${aggFull.tmFrozKg > 0 ? fmtInt(aggFull.tmFrozAmt / aggFull.tmFrozKg) : '-'}원/kg</b> (구이·정육용 삼겹·전지 위주)</div>
        </div>
      `;

      // Markdown table
      document.getElementById('keepingMarkdownBody').innerHTML = pairs.map(p => {
        let badge = `<span class="px-2 py-0.5 rounded bg-[var(--secondary)] font-semibold">냉동방어 양호</span>`;
        if (p.lossPct >= 20) badge = `<span class="px-2 py-0.5 rounded font-bold" style="background:color-mix(in srgb, var(--error) 18%, transparent); color:var(--error)">냉동전환 절대방어</span>`;
        else if (p.lossPct >= 10) badge = `<span class="px-2 py-0.5 rounded font-bold" style="background:color-mix(in srgb, var(--warning) 20%, transparent); color:var(--warning)">적기소진 주의</span>`;
        return `
          <tr class="border-b border-[var(--border)] hover:bg-[var(--secondary)]">
            <td class="py-2 px-2 font-medium">${p.part}</td>
            <td class="py-2 px-2 text-right font-semibold" style="color:var(--chart-3)">${fmtInt(p.chillUp)}원</td>
            <td class="py-2 px-2 text-right font-semibold" style="color:var(--chart-4)">${fmtInt(p.frozUp)}원</td>
            <td class="py-2 px-2 text-right font-bold" style="color:var(--error)">-${fmtInt(p.lossPerKg)}원</td>
            <td class="py-2 px-2 text-right font-bold" style="color:var(--error)">-${p.lossPct.toFixed(1)}%</td>
            <td class="py-2 px-2 text-center">${badge}</td>
          </tr>`;
      }).join('');

      // Delivery x Keeping Matrix
      const dlvMap = new Map();
      for (const [di, pi, dli, ki, q, kg, amt] of (DATA.dlv_rows || [])) {
        if (di < state.startIdx || di > state.endIdx) continue;
        if (state.plat !== 'all' && String(pi) !== state.plat) continue;
        const key = `${pi}|${dli}|${ki}`;
        const cur = dlvMap.get(key) || { pi, dli, ki, q: 0, kg: 0, amt: 0 };
        cur.q += q; cur.kg += kg; cur.amt += amt;
        dlvMap.set(key, cur);
      }
      const dlvList = Array.from(dlvMap.values()).sort((a, b) => b.amt - a.amt);
      document.getElementById('dlvKeepBody').innerHTML = dlvList.map(r => {
        const pName = DATA.platforms[r.pi];
        const dName = DATA.dlv_methods[r.dli];
        const kName = DATA.keepings[r.ki];
        const perBox = r.q > 0 ? fmtInt(r.amt / r.q) : '-';
        return `
          <tr class="border-b border-[var(--border)] hover:bg-[var(--secondary)]">
            <td class="py-2 px-2 font-medium"><span style="color:var(${r.pi === 0 ? '--chart-1' : '--chart-2'})">● ${pName}</span> · ${dName}</td>
            <td class="py-2 px-2 text-center">${kName}</td>
            <td class="py-2 px-2 text-right">${fmtInt(r.q)}박스</td>
            <td class="py-2 px-2 text-right text-[var(--muted-foreground)]">${fmtKg(r.kg)}</td>
            <td class="py-2 px-2 text-right font-bold">${fmtInt(r.amt)}</td>
            <td class="py-2 px-2 text-right font-semibold">${perBox}원</td>
          </tr>`;
      }).join('');

      requestAnimationFrame(() => drawKeepingChart(aggFull.daily));
    }

    // ===============================================================
    // DIAGNOSTIC ENGINE FOR VIEW 4 (이슈 분석) & VIEW 5 (대응방안)
    // ===============================================================
    function runDiagnostics() {
      const refEndIdx = state.endIdx;
      const refDate = DATA.dates[refEndIdx];

      // 1) Long-stalled / Stockout suspected items (cumulative >= 10M KRW up to refEndIdx, >= 14 days since last positive shipment)
      const histMap = new Map();
      for (const [di, ii, q, kg, amt] of DATA.rows) {
        if (di > refEndIdx) continue;
        const meta = DATA.items[ii];
        if (state.plat !== 'all' && String(meta.p) !== state.plat) continue;
        if (state.keep !== 'all' && String(meta.k) !== state.keep) continue;
        if (state.grade !== 'all' && String(meta.g) !== state.grade) continue;
        const key = `${meta.part}|${DATA.keepings[meta.k]}`;
        let h = histMap.get(key);
        if (!h) {
          h = { part: meta.part, keep: DATA.keepings[meta.k], cumAmt: 0, cumQ: 0, firstDi: di, lastDi: -1, lastMbDi: -1, lastTmDi: -1 };
          histMap.set(key, h);
        }
        h.cumAmt += amt; h.cumQ += q;
        if (q > 0 && amt > 0) {
          if (di > h.lastDi) h.lastDi = di;
          if (meta.p === 0 && di > h.lastMbDi) h.lastMbDi = di;
          if (meta.p === 1 && di > h.lastTmDi) h.lastTmDi = di;
        }
      }
      const stalledList = [];
      histMap.forEach(h => {
        if (h.cumAmt >= 10000000 && h.lastDi >= 0) {
          const gapDays = refEndIdx - h.lastDi;
          const activeSpan = Math.max(1, h.lastDi - h.firstDi + 1);
          const dailyAvgWhenActive = h.cumAmt / activeSpan;
          if (gapDays >= 14) {
            stalledList.push({ ...h, gapDays, dailyAvgWhenActive, estMonthlyLoss: dailyAvgWhenActive * 30 });
          }
        }
      });
      stalledList.sort((a, b) => b.cumAmt - a.cumAmt);

      // 2) Period-over-Period Steep Drop Items
      const selSpan = state.endIdx - state.startIdx + 1;
      let recS, recE, prvS, prvE, compLabel;
      if (selSpan > 90 && refEndIdx >= 59) {
        recE = refEndIdx; recS = refEndIdx - 29;
        prvE = recS - 1; prvS = prvE - 29;
        compLabel = `최근 30일(${DATA.dates[recS]}~${DATA.dates[recE]}) vs 직전 30일(${DATA.dates[prvS]}~${DATA.dates[prvE]})`;
      } else {
        const w = Math.min(selSpan, Math.max(7, state.startIdx));
        recS = state.startIdx; recE = state.endIdx;
        prvE = Math.max(0, state.startIdx - 1);
        prvS = Math.max(0, prvE - (recE - recS));
        compLabel = `선택구간(${DATA.dates[recS]}~${DATA.dates[recE]}) vs 직전구간(${DATA.dates[prvS]}~${DATA.dates[prvE]})`;
      }
      const recAgg = aggregateRange(recS, recE);
      const prvAgg = aggregateRange(prvS, prvE);
      const recMap = new Map(recAgg.partKeepList.map(x => [x.key, x]));
      const prvMap = new Map(prvAgg.partKeepList.map(x => [x.key, x]));
      const allKeys = new Set([...recMap.keys(), ...prvMap.keys()]);
      const dropList = [];
      const surgeList = [];
      allKeys.forEach(k => {
        const r = recMap.get(k) || { part: k.split('|')[0], keep: k.split('|')[1], tot_amt: 0, mb_amt: 0, tm_amt: 0 };
        const p = prvMap.get(k) || { part: k.split('|')[0], keep: k.split('|')[1], tot_amt: 0, mb_amt: 0, tm_amt: 0 };
        const diff = r.tot_amt - p.tot_amt;
        const pct = p.tot_amt > 0 ? (diff / p.tot_amt * 100) : 100;
        if (p.tot_amt >= 5000000 && diff < 0 && pct <= -15) {
          const mbDiff = r.mb_amt - p.mb_amt, tmDiff = r.tm_amt - p.tm_amt;
          const mainCause = Math.abs(mbDiff) >= Math.abs(tmDiff)
            ? `미트박스 (${fmtMan(mbDiff)})`
            : `탑미트 (${fmtMan(tmDiff)})`;
          dropList.push({ key: k, part: r.part, keep: r.keep, prvAmt: p.tot_amt, recAmt: r.tot_amt, diff, pct, mainCause });
        }
        if (r.tot_amt >= 8000000 && diff > 0 && pct >= 15) {
          surgeList.push({ key: k, part: r.part, keep: r.keep, prvAmt: p.tot_amt, recAmt: r.tot_amt, diff, pct });
        }
      });
      dropList.sort((a, b) => a.diff - b.diff);
      surgeList.sort((a, b) => b.diff - a.diff);

      // 3) Low-margin frozen logistics burden (box value < 60,000 KRW)
      const curAgg = aggregate();
      const totBoxes = curAgg.mbQ + curAgg.tmQ;
      const totSales = curAgg.mbAmt + curAgg.tmAmt;
      const lowBoxItems = curAgg.partKeepList.filter(it => it.tot_q >= 20 && (it.tot_amt / it.tot_q) < 65000)
        .sort((a, b) => b.tot_q - a.tot_q);
      const lowBoxQ = lowBoxItems.reduce((s, x) => s + x.tot_q, 0);
      const lowBoxAmt = lowBoxItems.reduce((s, x) => s + x.tot_amt, 0);

      // 4) Claims / Returns in selected range
      const claims = [];
      let boxRetCnt = 0, boxRetAmt = 0, wDedCnt = 0, wDedAmt = 0;
      for (const c of (DATA.claims || [])) {
        const [di, pi, ki, gi, part, raw, q, kg, amt] = c;
        if (di < state.startIdx || di > state.endIdx) continue;
        if (state.plat !== 'all' && String(pi) !== state.plat) continue;
        if (state.keep !== 'all' && String(ki) !== state.keep) continue;
        if (state.grade !== 'all' && String(gi) !== state.grade) continue;
        const isBoxRet = q < 0;
        if (isBoxRet) { boxRetCnt++; boxRetAmt += Math.abs(amt); }
        else { wDedCnt++; wDedAmt += Math.abs(amt); }
        claims.push({ date: DATA.dates[di], pi, ki, part, raw, q, kg, amt, isBoxRet });
      }
      claims.sort((a, b) => b.date.localeCompare(a.date));

      // 5) Arbitrage & Exclusive opportunities from curAgg (using Net Contribution Margin / kg)
      const overlapArb = curAgg.partKeepList.filter(it => it.mb_kg >= 30 && it.tm_kg >= 30).map(it => {
        const mbUp = calcMbItemCost(it.mb_amt, it.mb_q, it.kIdx === 1).cm / it.mb_kg;
        const tmUp = calcTmCost(it.tm_amt, it.tm_q).cm / it.tm_kg;
        const mbBetter = mbUp >= tmUp;
        const lowerKg = mbBetter ? it.tm_kg : it.mb_kg;
        const shiftKg = lowerKg * 0.30; // 30% reallocation simulation
        const gainAmt = shiftKg * Math.abs(mbUp - tmUp);
        return { ...it, mbUp, tmUp, mbBetter, gap: Math.abs(mbUp - tmUp), shiftKg, gainAmt };
      }).filter(x => x.gap >= 100).sort((a, b) => b.gainAmt - a.gainAmt);

      const mbOnlyTargets = curAgg.partKeepList.filter(it => it.mb_amt >= 15000000 && it.tm_amt === 0)
        .sort((a, b) => b.mb_amt - a.mb_amt);

      const markdownPairs = computeMarkdownPairs(curAgg.partKeepList);

      return {
        refDate, compLabel, curAgg, totBoxes, totSales,
        stalledList, dropList, surgeList,
        lowBoxItems, lowBoxQ, lowBoxAmt,
        claims, boxRetCnt, boxRetAmt, wDedCnt, wDedAmt,
        overlapArb, mbOnlyTargets, markdownPairs
      };
    }

    function renderIssueAnalysisView(diag) {
      const claimTotAmt = diag.boxRetAmt + diag.wDedAmt;
      const lowBoxPct = diag.totBoxes > 0 ? (diag.lowBoxQ / diag.totBoxes * 100).toFixed(1) : '0.0';
      const lowAmtPct = diag.totSales > 0 ? (diag.lowBoxAmt / diag.totSales * 100).toFixed(1) : '0.0';
      const dropSum = diag.dropList.reduce((s, x) => s + Math.abs(x.diff), 0);

      document.getElementById('issueSummaryCards').innerHTML = `
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="text-xs font-bold" style="color:var(--error)">경보 1 · 장기 출고중단(결품 의심)</div>
          <div class="text-lg font-bold mt-1 tabular-nums">${diag.stalledList.length}개 주력품목</div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">${diag.stalledList[0] ? `대표: ${diag.stalledList[0].part}[${diag.stalledList[0].keep}] (${diag.stalledList[0].gapDays}일 중단)` : '14일 이상 중단 품목 없음'}</div>
        </div>
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="text-xs font-bold" style="color:var(--warning)">경보 2 · 최근 매출 급감(-15%↓)</div>
          <div class="text-lg font-bold mt-1 tabular-nums">${diag.dropList.length}개 품목 <span class="text-xs font-normal text-[var(--muted-foreground)]">(-${fmtEok(dropSum)})</span></div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">${diag.dropList[0] ? `최대 하락: ${diag.dropList[0].part}[${diag.dropList[0].keep}] (${diag.dropList[0].pct.toFixed(1)}%)` : '급감 품목 없음'}</div>
        </div>
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="text-xs font-bold">경보 3 · 저단가 냉동 물류 점유율</div>
          <div class="text-lg font-bold mt-1 tabular-nums">박스 ${lowBoxPct}% <span class="text-xs font-normal text-[var(--muted-foreground)]">(매출 ${lowAmtPct}%)</span></div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">총 ${fmtInt(diag.lowBoxQ)}박스 출고 · 물류비 효율 점검 필요</div>
        </div>
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3.5">
          <div class="text-xs font-bold" style="color:var(--error)">경보 4 · 반품 및 중량 정산 차감</div>
          <div class="text-lg font-bold mt-1 tabular-nums">${diag.claims.length}건 · -${fmtInt(claimTotAmt)}원</div>
          <div class="text-xs text-[var(--muted-foreground)] mt-1">박스반품 ${diag.boxRetCnt}건 / 중량부분차감 ${diag.wDedCnt}건</div>
        </div>
      `;

      // 1-A Stalled Table
      document.getElementById('stalledItemsBody').innerHTML = diag.stalledList.length ? diag.stalledList.slice(0, 8).map(s => `
        <tr class="border-b border-[var(--border)] hover:bg-[var(--secondary)] cursor-pointer" data-jump-part="${s.part}">
          <td class="py-2 px-2 font-semibold">${s.part} <span class="text-[var(--muted-foreground)]">[${s.keep}]</span></td>
          <td class="py-2 px-2 text-right font-bold">${fmtEok(s.cumAmt)}</td>
          <td class="py-2 px-2 text-center text-[var(--muted-foreground)]">${s.lastMbDi >= 0 ? DATA.dates[s.lastMbDi] : '미입점'}</td>
          <td class="py-2 px-2 text-center text-[var(--muted-foreground)]">${s.lastTmDi >= 0 ? DATA.dates[s.lastTmDi] : '미입점'}</td>
          <td class="py-2 px-2 text-right font-bold" style="color:var(--error)">${s.gapDays}일 경과</td>
        </tr>
      `).join('') : `<tr><td colspan="5" class="py-6 text-center text-[var(--muted-foreground)]">선택 종료일(${diag.refDate}) 기준 14일 이상 중단된 주력 품목이 없습니다.</td></tr>`;

      // 1-B Drop Table
      document.getElementById('dropComparisonSub').textContent = `비교 기준: ${diag.compLabel}`;
      document.getElementById('dropItemsBody').innerHTML = diag.dropList.length ? diag.dropList.slice(0, 8).map(d => `
        <tr class="border-b border-[var(--border)] hover:bg-[var(--secondary)] cursor-pointer" data-jump-part="${d.part}">
          <td class="py-2 px-2 font-semibold">${d.part} <span class="text-[var(--muted-foreground)]">[${d.keep}]</span></td>
          <td class="py-2 px-2 text-right text-[var(--muted-foreground)]">${fmtMan(d.prvAmt)}원</td>
          <td class="py-2 px-2 text-right font-semibold">${fmtMan(d.recAmt)}원</td>
          <td class="py-2 px-2 text-right font-bold" style="color:var(--error)">${fmtMan(d.diff)} (${d.pct.toFixed(1)}%)</td>
          <td class="py-2 px-2 text-left text-[var(--muted-foreground)]">${d.mainCause}</td>
        </tr>
      `).join('') : `<tr><td colspan="5" class="py-6 text-center text-[var(--muted-foreground)]">직전 구간 대비 15% 이상 급감한 주요 품목이 없습니다.</td></tr>`;

      document.querySelectorAll('#stalledItemsBody tr[data-jump-part], #dropItemsBody tr[data-jump-part]').forEach(tr => {
        tr.addEventListener('click', () => { state.selectedPart = tr.dataset.jumpPart; switchNav('overview'); });
      });

      // Issue 2: Low-margin frozen box burden
      document.getElementById('lowMarginIssueBox').innerHTML = `
        <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)] text-xs leading-relaxed">
          박스당 평균 매출 6.5만원 미만 저단가 냉동 품목(<b>${diag.lowBoxItems.length}종</b>)이 전체 출고 물량의 <b>${lowBoxPct}% (${fmtInt(diag.lowBoxQ)}박스)</b>를 차지하는 반면,
          매출 기여도는 <b>${lowAmtPct}% (${fmtEok(diag.lowBoxAmt)})</b>에 머물러 박스 포장재·물류비 및 현장 피킹 공수 부담을 가중시키고 있습니다.
        </div>
        <div class="overflow-x-auto thin-scroll">
          <table class="w-full text-xs border-collapse tabular-nums">
            <thead>
              <tr class="border-b border-[var(--border)] text-[var(--muted-foreground)]">
                <th class="py-1.5 px-2 text-left">저단가 품목 [보관]</th>
                <th class="py-1.5 px-2 text-right">출고 박스</th>
                <th class="py-1.5 px-2 text-right">박스당 매출</th>
                <th class="py-1.5 px-2 text-right">kg단가</th>
                <th class="py-1.5 px-2 text-right">합산 매출</th>
              </tr>
            </thead>
            <tbody>
              ${diag.lowBoxItems.slice(0, 6).map(it => `
                <tr class="border-b border-[var(--border)]">
                  <td class="py-1.5 px-2 font-medium">${it.part} [${it.keep}]</td>
                  <td class="py-1.5 px-2 text-right font-bold">${fmtInt(it.tot_q)}박스</td>
                  <td class="py-1.5 px-2 text-right">${fmtInt(it.tot_amt / it.tot_q)}원</td>
                  <td class="py-1.5 px-2 text-right text-[var(--muted-foreground)]">${it.tot_kg > 0 ? fmtInt(it.tot_amt / it.tot_kg) : '-'}원</td>
                  <td class="py-1.5 px-2 text-right">${fmtMan(it.tot_amt)}원</td>
                </tr>`).join('')}
            </tbody>
          </table>
        </div>
      `;

      // Issue 3: Structural issues
      const top7Amt = [...diag.curAgg.partKeepList].sort((a, b) => b.tot_amt - a.tot_amt).slice(0, 7).reduce((s, x) => s + x.tot_amt, 0);
      const top7Pct = diag.totSales > 0 ? (top7Amt / diag.totSales * 100).toFixed(1) : '0.0';
      const mbExclAmt = diag.mbOnlyTargets.reduce((s, x) => s + x.mb_amt, 0);
      const maxMd = diag.markdownPairs[0];

      document.getElementById('structuralIssueBox').innerHTML = `
        <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-1">
          <div class="font-bold">① 탑미트 미입점(미트박스 100% 의존) 고매출 품목 편중</div>
          <div class="text-[var(--muted-foreground)] leading-relaxed">미트박스에서 1,500만원 이상 검증된 <b>${diag.mbOnlyTargets.length}개 품목(합산 ${fmtEok(mbExclAmt)})</b>이 탑미트에서는 판매 실적 0원입니다. 특정 플랫폼 정책·수수료 변동 시 대체 판매처가 부재합니다.</div>
        </div>
        <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-1">
          <div class="font-bold">② 동일 품목 플랫폼 간 kg당 단가 괴리 발생 (${diag.overlapArb.length}개 품목)</div>
          <div class="text-[var(--muted-foreground)] leading-relaxed">${diag.overlapArb[0] ? `예: <b>${diag.overlapArb[0].part}[${diag.overlapArb[0].keep}]</b> 품목은 미트박스(${fmtInt(diag.overlapArb[0].mbUp)}원/kg)와 탑미트(${fmtInt(diag.overlapArb[0].tmUp)}원/kg) 간 <b>kg당 ${fmtInt(diag.overlapArb[0].gap)}원</b> 단가 격차가 존재합니다.` : '단가 격차 양호'}</div>
        </div>
        <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-1">
          <div class="font-bold">③ 상위 7개 주력 품목 매출 집중도 ${top7Pct}% & 구이류 냉동 감가</div>
          <div class="text-[var(--muted-foreground)] leading-relaxed">삼겹·목심·미박전지 상위 7개 품목군이 전체 매출의 <b>${top7Pct}%</b>를 차지하며, ${maxMd ? `<b>${maxMd.part}</b> 등 특수·구이부위는 냉동 전환 시 단가가 <b>-${maxMd.lossPct.toFixed(1)}% (-${fmtInt(maxMd.lossPerKg)}원/kg)</b> 급락합니다.` : '냉장 재고 회전율 관리가 필수입니다.'}</div>
        </div>
      `;

      // Issue 4: Claims & Weight Deductions
      document.getElementById('claimTypeBadges').innerHTML = `
        <span class="px-2.5 py-1 rounded-lg bg-[var(--secondary)] font-semibold">박스 반품(수량 -): <b>${diag.boxRetCnt}건 (-${fmtInt(diag.boxRetAmt)}원)</b></span>
        <span class="px-2.5 py-1 rounded-lg bg-[var(--secondary)] font-semibold">중량 부족 부분차감(수량 0): <b>${diag.wDedCnt}건 (-${fmtInt(diag.wDedAmt)}원)</b></span>
      `;

      const claimPartMap = new Map();
      diag.claims.forEach(c => {
        const k = `${c.part} [${DATA.keepings[c.ki]}]`;
        const cur = claimPartMap.get(k) || { k, cnt: 0, boxCnt: 0, wCnt: 0, amt: 0 };
        cur.cnt++;
        if (c.isBoxRet) cur.boxCnt++; else cur.wCnt++;
        cur.amt += Math.abs(c.amt);
        claimPartMap.set(k, cur);
      });
      const topClaimParts = Array.from(claimPartMap.values()).sort((a, b) => b.amt - a.amt).slice(0, 7);
      document.getElementById('claimTopPartsBox').innerHTML = topClaimParts.length ? topClaimParts.map((cp, i) => `
        <div class="flex items-center justify-between gap-2 py-1 border-b border-[var(--border)]">
          <span class="font-medium truncate">${i + 1}. ${cp.k}</span>
          <span class="tabular-nums shrink-0"><b style="color:var(--error)">-${fmtInt(cp.amt)}원</b> <span class="text-[var(--muted-foreground)]">(반품${cp.boxCnt}/중량${cp.wCnt})</span></span>
        </div>
      `).join('') : `<div class="text-[var(--muted-foreground)] py-4 text-center">선택 기간 내 반품·차감 내역 없음</div>`;

      document.getElementById('claimHistoryBody').innerHTML = diag.claims.length ? diag.claims.map(c => `
        <tr class="border-b border-[var(--border)] hover:bg-[var(--secondary)]">
          <td class="py-1.5 px-2 text-center">${c.date}</td>
          <td class="py-1.5 px-2 text-center font-semibold" style="color:var(${c.pi === 0 ? '--chart-1' : '--chart-2'})">${DATA.platforms[c.pi]}</td>
          <td class="py-1.5 px-2 text-center">${c.isBoxRet ? '<span class="px-1.5 py-0.5 rounded font-semibold" style="background:color-mix(in srgb, var(--error) 16%, transparent); color:var(--error)">박스반품</span>' : '<span class="px-1.5 py-0.5 rounded bg-[var(--secondary)] font-semibold">중량차감</span>'}</td>
          <td class="py-1.5 px-2 font-medium">${c.part} [${DATA.keepings[c.ki]}]</td>
          <td class="py-1.5 px-2 text-right">${c.q}</td>
          <td class="py-1.5 px-2 text-right">${fmtKg(c.kg)}</td>
          <td class="py-1.5 px-2 text-right font-bold" style="color:var(--error)">${fmtInt(c.amt)}</td>
        </tr>
      `).join('') : `<tr><td colspan="7" class="py-6 text-center text-[var(--muted-foreground)]">선택 기간 내 반품·중량차감 내역이 없습니다.</td></tr>`;
    }

    // ===============================================================
    // VIEW 5 RENDERER: 이슈에 대한 대응방안 제안
    // ===============================================================
    function renderActionProposalsView(diag) {
      const estStalledRecovery = diag.stalledList.slice(0, 3).reduce((s, x) => s + x.estMonthlyLoss, 0);
      const estArbGain = diag.overlapArb.reduce((s, x) => s + x.gainAmt, 0);
      const estTmExpand = diag.mbOnlyTargets.slice(0, 6).reduce((s, x) => s + x.mb_amt * 0.20, 0);
      const estClaimSave = (diag.boxRetAmt + diag.wDedAmt) * 0.60;

      document.getElementById('actionImpactBanner').innerHTML = `
        <div class="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-2">
          <div>
            <span class="px-2 py-0.5 rounded bg-[var(--primary)] text-[var(--primary-foreground)] text-xs font-bold">데이터 기반 수익·외형 개선 시뮬레이션</span>
            <h2 class="text-base font-bold mt-1">5대 대응방안 실행 시 기대 효과 요약 (선택기간 데이터 기준 자동 산출)</h2>
          </div>
          <span class="text-xs text-[var(--muted-foreground)]">각 카드 우측 버튼 클릭 시 근거 데이터 화면으로 바로 이동합니다.</span>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
          <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)]">
            <div class="text-[var(--muted-foreground)]">① 장기 결품 상위3종 복구 시</div>
            <div class="text-base font-bold mt-1 tabular-nums" style="color:var(--primary)">월 +${fmtMan(estStalledRecovery)}원 회복</div>
            <div class="text-[var(--muted-foreground)] mt-0.5">과거 활성기간 일평균 매출 기준</div>
          </div>
          <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)]">
            <div class="text-[var(--muted-foreground)]">② 단가 우위채널 30% 재배치 시</div>
            <div class="text-base font-bold mt-1 tabular-nums" style="color:var(--success)">+${fmtInt(estArbGain)}원 마진개선</div>
            <div class="text-[var(--muted-foreground)] mt-0.5">동일 원료육 중량 기준 순수 단가차익</div>
          </div>
          <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)]">
            <div class="text-[var(--muted-foreground)]">③ 탑미트 미입점 상위6종 입점 시</div>
            <div class="text-base font-bold mt-1 tabular-nums" style="color:var(--chart-2)">+${fmtEok(estTmExpand)} 신규매출</div>
            <div class="text-[var(--muted-foreground)] mt-0.5">미트박스 실적의 20% 전환 보수 가정</div>
          </div>
          <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)]">
            <div class="text-[var(--muted-foreground)]">④ 중량차감·반품 60% 감축 시</div>
            <div class="text-base font-bold mt-1 tabular-nums">+${fmtInt(estClaimSave)}원 손실방어</div>
            <div class="text-[var(--muted-foreground)] mt-0.5">드립 보정 계근 및 사전 검수 적용</div>
          </div>
        </div>
      `;

      const surgeText = diag.surgeList.slice(0, 3).map(s => `${s.part}[${s.keep}](+${s.pct.toFixed(0)}%)`).join(', ') || '미박전지(암퇘지), 미박삼겹살/오겹살';
      const stalledTopText = diag.stalledList.slice(0, 3).map(s => `${s.part}[${s.keep}](${s.gapDays}일 중단)`).join(', ') || '장기 미출고 품목 없음';

      document.getElementById('actionCardsContainer').innerHTML = `
        <!-- 전략 1 -->
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-3 text-xs">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <div class="flex items-center gap-2">
              <span class="px-2 py-0.5 rounded font-bold" style="background:color-mix(in srgb, var(--error) 18%, transparent); color:var(--error)">우선순위 1 · 즉시 실행</span>
              <h3 class="text-sm font-bold">장기 출고 중단(결품) 품목 즉시 복구 및 최근 급성장 품목 물량 집중</h3>
            </div>
            <button data-goto-nav="issues" class="goto-btn px-2.5 py-1 rounded-lg border border-[var(--border)] hover:bg-[var(--secondary)] font-semibold">결품·급감 리스트 확인 →</button>
          </div>
          <div class="grid grid-cols-1 lg:grid-cols-3 gap-3">
            <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-1">
              <div class="font-bold">진단 근거</div>
              <p class="text-[var(--muted-foreground)] leading-relaxed">점검 대상: <b>${stalledTopText}</b>. 반면 최근 구간에서는 <b>${surgeText}</b> 수요가 빠르게 상승 중입니다.</p>
            </div>
            <div class="lg:col-span-2 p-3 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-1">
              <div class="font-bold">구체적 실행 방안</div>
              <ul class="list-disc pl-4 space-y-1 text-[var(--foreground)] leading-relaxed">
                <li><b>어드민 노출·품절 상태 일일 점검:</b> 14일 이상 출고 공백이 발생한 주력 품목(특히 등갈비[냉장], 삼겹살 수육용 등)의 원료 수급 여부와 미트박스·탑미트 상품 품절/비노출 설정을 즉시 확인해 판매를 재개합니다.</li>
                <li><b>수육·김장·연말 수요 대응:</b> 상승세가 뚜렷한 <b>미박전지(암퇘지)·미박삼겹살/오겹살·등뼈</b>는 안전재고를 평시 대비 +25% 상향 확보하여 품절로 인한 이탈을 차단합니다.</li>
              </ul>
            </div>
          </div>
        </div>

        <!-- 전략 2 -->
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-3 text-xs">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <div class="flex items-center gap-2">
              <span class="px-2 py-0.5 rounded font-bold" style="background:color-mix(in srgb, var(--success) 18%, transparent); color:var(--success)">우선순위 2 · 수익 극대화</span>
              <h3 class="text-sm font-bold">동일 품목 플랫폼별 단가 우위 채널 우선 배정 (Channel Price Optimization)</h3>
            </div>
            <button data-goto-nav="items" class="goto-btn px-2.5 py-1 rounded-lg border border-[var(--border)] hover:bg-[var(--secondary)] font-semibold">품목 단가격차 분석 보기 →</button>
          </div>
          <p class="text-[var(--muted-foreground)]">원료육 생산량은 한정되어 있으므로, 동일 부위라도 kg당 수취 단가가 높은 플랫폼에 재고를 우선 배정(저단가 채널 물량의 30% 이동 가정)할 때의 품목별 기대 마진 개선액입니다.</p>
          <div class="overflow-x-auto thin-scroll">
            <table class="w-full text-xs border-collapse tabular-nums">
              <thead>
                <tr class="border-b border-[var(--border)] text-[var(--muted-foreground)]">
                  <th class="py-1.5 px-2 text-left">대상 품목 [보관]</th>
                  <th class="py-1.5 px-2 text-center">우선 배정 권고 채널</th>
                  <th class="py-1.5 px-2 text-right">미트박스 단가/kg</th>
                  <th class="py-1.5 px-2 text-right">탑미트 단가/kg</th>
                  <th class="py-1.5 px-2 text-right">단가 우위폭</th>
                  <th class="py-1.5 px-2 text-right">30% 재배치 시 추가수익</th>
                </tr>
              </thead>
              <tbody>
                ${diag.overlapArb.slice(0, 6).map(a => `
                  <tr class="border-b border-[var(--border)]">
                    <td class="py-1.5 px-2 font-semibold">${a.part} [${a.keep}]</td>
                    <td class="py-1.5 px-2 text-center"><span class="px-2 py-0.5 rounded font-bold" style="background:color-mix(in srgb, var(${a.mbBetter ? '--chart-1' : '--chart-2'}) 16%, transparent); color:var(${a.mbBetter ? '--chart-1' : '--chart-2'})">${a.mbBetter ? '미트박스 비중 확대' : '탑미트 비중 확대'}</span></td>
                    <td class="py-1.5 px-2 text-right">${fmtInt(a.mbUp)}원</td>
                    <td class="py-1.5 px-2 text-right">${fmtInt(a.tmUp)}원</td>
                    <td class="py-1.5 px-2 text-right font-semibold">+${fmtInt(a.gap)}원/kg</td>
                    <td class="py-1.5 px-2 text-right font-bold" style="color:var(--success)">+${fmtInt(a.gainAmt)}원</td>
                  </tr>`).join('')}
              </tbody>
            </table>
          </div>
        </div>

        <!-- 전략 3 -->
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-3 text-xs">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <div class="flex items-center gap-2">
              <span class="px-2 py-0.5 rounded font-bold bg-[var(--secondary)] text-[var(--primary)]">우선순위 3 · 채널 다변화</span>
              <h3 class="text-sm font-bold">미트박스 검증 히트 품목의 탑미트 신규 입점 우선순위 TOP 6</h3>
            </div>
            <button data-goto-nav="items" class="goto-btn px-2.5 py-1 rounded-lg border border-[var(--border)] hover:bg-[var(--secondary)] font-semibold">미입점 공백 품목 보기 →</button>
          </div>
          <p class="text-[var(--muted-foreground)]">미트박스에서 높은 매출이 검증되었으나 탑미트 실적이 0원인 품목들입니다. 탑미트 식당·정육 바이어 특성에 맞춰 구이·수육·정육 품목부터 순차 등록을 제안합니다.</p>
          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
            ${diag.mbOnlyTargets.slice(0, 6).map((t, i) => `
              <div class="p-2.5 rounded-lg bg-[var(--background)] border border-[var(--border)] flex items-center justify-between gap-2">
                <div>
                  <div class="font-bold">${i + 1}순위. ${t.part} [${t.keep}]</div>
                  <div class="text-[var(--muted-foreground)] mt-0.5">미트박스 실적: ${fmtEok(t.mb_amt)} (${fmtInt(t.mb_q)}박스)</div>
                </div>
                <span class="px-2 py-1 rounded bg-[var(--secondary)] font-semibold shrink-0">기대 +${fmtMan(t.mb_amt * 0.2)}</span>
              </div>`).join('')}
          </div>
        </div>

        <!-- 전략 4 -->
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-3 text-xs">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <div class="flex items-center gap-2">
              <span class="px-2 py-0.5 rounded font-bold" style="background:color-mix(in srgb, var(--warning) 20%, transparent); color:var(--warning)">우선순위 4 · 콜드체인 & 물류 효율</span>
              <h3 class="text-sm font-bold">냉장 D-Day 탄력 할인(냉동 전환 감가 방어) 및 저단가 냉동 부산물 묶음(MOQ) 출고</h3>
            </div>
            <button data-goto-nav="keeping" class="goto-btn px-2.5 py-1 rounded-lg border border-[var(--border)] hover:bg-[var(--secondary)] font-semibold">보관방법 감가율 보기 →</button>
          </div>
          <div class="grid grid-cols-1 lg:grid-cols-2 gap-3">
            <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-1.5">
              <div class="font-bold" style="color:var(--chart-3)">A. 냉장 적기 소진 프로토콜 (구이·특수부위 냉동 전환 금지)</div>
              <p class="text-[var(--muted-foreground)] leading-relaxed">
                갈매기살(-35.6%), 안심(-26.1%), 목심(-15.9%) 등은 냉동 전환 시 큰 폭의 감가가 발생합니다.
                <b>도축 후 D+5일 시점 재고 과다 시 냉장 상태에서 5~8% 타임특가로 즉시 소진</b>하는 것이 냉동 전환 후 판매보다 kg당 <b>1,500~6,000원 이익</b>입니다.
              </p>
            </div>
            <div class="p-3 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-1.5">
              <div class="font-bold" style="color:var(--chart-4)">B. 저단가 냉동 부산물(등뼈·사골·장족) 물류비 절감</div>
              <p class="text-[var(--muted-foreground)] leading-relaxed">
                박스당 3~5만원대인 등뼈·사골·장족을 낱박스 택배 출고할 경우 아이스박스·보냉재·운임 비중이 과도합니다.
                <b>2~3박스 묶음 옵션 할인 구성</b> 및 미트박스 신선물류 팔레트 입고 비중 확대로 박스당 물류 원가율을 낮추세요.
              </p>
            </div>
          </div>
        </div>

        <!-- 전략 5 -->
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-3 text-xs">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <div class="flex items-center gap-2">
              <span class="px-2 py-0.5 rounded font-bold bg-[var(--secondary)] text-[var(--foreground)]">우선순위 5 · 품질·클레임 제로화</span>
              <h3 class="text-sm font-bold">냉장육 드립(육즙 감량) 보정 계근 및 다량 반품 방지 현장 SOP</h3>
            </div>
            <button data-goto-nav="issues" class="goto-btn px-2.5 py-1 rounded-lg border border-[var(--border)] hover:bg-[var(--secondary)] font-semibold">반품·중량차감 내역 보기 →</button>
          </div>
          <ul class="list-disc pl-5 space-y-1 text-[var(--foreground)] leading-relaxed">
            <li><b>중량 부족 부분차감(${diag.wDedCnt}건) 예방:</b> 미트박스 차감 건의 대다수는 수량 반품 없이 중량 차이만 정산 차감된 건(주로 삼겹살·목심·미박전지 냉장)입니다. 출고 전 전자저울 영점 일일 점검 및 냉장 진공포장 시 유통 중 드립 감량(0.3~0.5%)을 감안한 계근 라벨링 기준을 적용합니다.</li>
            <li><b>다량 일괄 반품(${diag.boxRetCnt}건) 예방:</b> 냉동 등뼈(동일 일자 다수 박스 반품 사례) 및 여름철 냉장육 온도 이탈 반품을 막기 위해 상차 전 심부온도 및 진공 풀림(핀홀) 전수 육안 검수를 의무화합니다.</li>
          </ul>
        </div>
      `;

      document.querySelectorAll('.goto-btn').forEach(btn => {
        btn.addEventListener('click', () => switchNav(btn.dataset.gotoNav));
      });

      renderChecklist();
    }

    const CHECKLIST_ITEMS = [
      { id: 'chk1', text: '장기 미출고 품목(등갈비 냉장, 삼겹살 수육용 등) 어드민 품절/노출 상태 확인 및 원료 배정' },
      { id: 'chk2', text: '단가 우위 품목 재고 배분 조정 (가브리·항정·미박전지 → 미트박스 / 암퇘지 구이류 → 탑미트 우선)' },
      { id: 'chk3', text: '탑미트 미입점 유망 품목(삼겹살 수육용, 정제목심, 냉동목심 등) 신규 상품코드 등록 협의' },
      { id: 'chk4', text: '도축 D+5일 경과 냉장 특수·구이부위(갈매기·안심·목심) 냉동 전환 전 타임특가 소진 실행' },
      { id: 'chk5', text: '저단가 냉동 부산물(등뼈·사골·장족) 2박스 이상 묶음 옵션 구성 및 단품 택배 마진 점검' },
      { id: 'chk6', text: '냉장 진공포장 라인 계근 영점 점검 및 핀홀(진공 풀림) 출고 전 검수 체크' }
    ];

    function getSavedChecks() {
      try { return JSON.parse(localStorage.getItem('daesan_bi_checks_v1') || '{}'); } catch { return {}; }
    }
    function saveChecks(obj) {
      try { localStorage.setItem('daesan_bi_checks_v1', JSON.stringify(obj)); } catch {}
    }

    function renderChecklist() {
      const saved = getSavedChecks();
      const box = document.getElementById('actionChecklistBox');
      box.innerHTML = '';
      CHECKLIST_ITEMS.forEach(item => {
        const done = !!saved[item.id];
        const lbl = document.createElement('label');
        lbl.className = 'flex items-start gap-2.5 p-2.5 rounded-lg border cursor-pointer transition ' +
          (done ? 'bg-[var(--secondary)] border-[var(--primary)]' : 'bg-[var(--background)] border-[var(--border)] hover:bg-[var(--secondary)]');
        lbl.innerHTML = `
          <input type="checkbox" ${done ? 'checked' : ''} class="mt-0.5 accent-[var(--primary)]" />
          <span class="${done ? 'line-through text-[var(--muted-foreground)]' : 'font-medium'} leading-snug">${item.text}</span>
        `;
        lbl.querySelector('input').addEventListener('change', e => {
          const cur = getSavedChecks();
          cur[item.id] = e.target.checked;
          saveChecks(cur);
          renderChecklist();
        });
        box.appendChild(lbl);
      });
    }

    document.getElementById('resetChecklistBtn')?.addEventListener('click', () => {
      saveChecks({});
      renderChecklist();
    });

    // ===============================================================
    // MASTER RENDERER
    // ===============================================================
    function renderAll() {
      if (state.metric === 'cm') state.metric = 'amt';
      const agg = aggregate();
      const totAmt = agg.mbAmt + agg.tmAmt, totQ = agg.mbQ + agg.tmQ, totKg = agg.mbKg + agg.tmKg;
      const chillAmt = agg.mbChillAmt + agg.tmChillAmt, frozAmt = agg.mbFrozAmt + agg.tmFrozAmt;
      const chillQ = agg.mbChillQ + agg.tmChillQ, frozQ = agg.mbFrozQ + agg.tmFrozQ;

      updateFilterStatusUI();

      document.querySelectorAll('.keep-btn').forEach(b => {
        const on = b.dataset.keep === state.keep;
        b.className = 'keep-btn py-1.5 rounded-lg text-xs font-semibold border ' + (on ? 'neon-active-pill bg-[var(--primary)] text-[var(--primary-foreground)] border-[var(--primary)]' : 'bg-[var(--background)] border-[var(--border)] text-[var(--foreground)]');
      });
      document.querySelectorAll('.cmode-btn').forEach(b => {
        const on = state.chartStyle === 'bar' && b.dataset.cmode === state.chartMode;
        b.className = 'cmode-btn px-2.5 py-1 text-xs font-bold ' + (on ? 'neon-active-pill bg-[var(--primary)] text-[var(--primary-foreground)]' : 'bg-[var(--background)] text-[var(--muted-foreground)]');
      });
      document.querySelectorAll('.cstyle-btn').forEach(b => {
        const on = b.dataset.cstyle === (state.chartStyle || 'bar');
        b.className = 'cstyle-btn px-2.5 py-1 text-xs font-bold ' + (on ? 'neon-active-pill bg-[var(--primary)] text-[var(--primary-foreground)]' : 'bg-[var(--background)] text-[var(--muted-foreground)]');
      });
      document.querySelectorAll('.cgran-btn').forEach(b => {
        const on = b.dataset.cgran === state.chartGran;
        b.className = 'cgran-btn px-3 py-1 text-xs font-bold ' + (on ? 'neon-active-pill bg-[var(--primary)] text-[var(--primary-foreground)]' : 'bg-[var(--background)] text-[var(--muted-foreground)]');
      });
      document.querySelectorAll('.tab-btn').forEach(b => {
        const on = b.dataset.tab === state.tab;
        b.className = 'tab-btn px-4 py-2 rounded-xl text-xs font-extrabold ' + (on ? 'neon-active-pill bg-[var(--primary)] text-[var(--primary-foreground)]' : 'bg-[var(--card)] border border-[var(--border)] text-[var(--muted-foreground)]');
      });
      ['daily', 'table', 'monthly', 'heatmap'].forEach(t => document.getElementById('tab-' + t)?.classList.toggle('hidden', state.tab !== t));

      const mbShareNum = totAmt > 0 ? (agg.mbAmt / totAmt * 100) : 0;
      const tmShareNum = totAmt > 0 ? (agg.tmAmt / totAmt * 100) : 0;
      const chillShareNum = totAmt > 0 ? (chillAmt / totAmt * 100) : 0;
      const frozShareNum = totAmt > 0 ? (frozAmt / totAmt * 100) : 0;

      const boxBadgeEl = document.getElementById('kpiTotalBoxBadge');
      if (boxBadgeEl) boxBadgeEl.textContent = `${fmtInt(totQ)}박스 · ${(totKg / 1000).toFixed(1)}t`;

      let prevCompareHtml = '';
      if (state.startIdx === state.endIdx && state.startIdx > 0) {
        const prevAgg = aggregateRange(state.startIdx - 1, state.startIdx - 1, false);
        const prevTot = prevAgg.mbAmt + prevAgg.tmAmt;
        if (prevTot > 0) {
          const diff = totAmt - prevTot;
          const pct = (diff / prevTot * 100).toFixed(1);
          const col = diff >= 0 ? 'var(--success)' : 'var(--error)';
          const sign = diff >= 0 ? '▲' : '▼';
          prevCompareHtml = `<div class="mt-0.5 font-bold" style="color:${col}">전일대비 ${sign} ${fmtMan(Math.abs(diff))}원 (${diff >= 0 ? '+' : ''}${pct}%)</div>`;
        }
      }

      document.getElementById('kpiTotalAmt').textContent = fmtKoreanHero(totAmt);
      document.getElementById('kpiTotalSub').innerHTML = `<div class="tabular-nums font-bold text-[var(--foreground)]">${fmtInt(totAmt)}원</div>${prevCompareHtml || `<div class="mt-0.5">${fmtInt(totKg)}kg</div>`}`;
      document.getElementById('kpiTotBar').style.width = totAmt > 0 ? '100%' : '4%';

      document.getElementById('kpiMbShare').textContent = `${mbShareNum.toFixed(1)}%`;
      document.getElementById('kpiMbAmt').textContent = fmtKoreanHero(agg.mbAmt);
      document.getElementById('kpiMbSub').innerHTML = `<div class="tabular-nums font-bold text-[var(--foreground)]">${fmtInt(agg.mbAmt)}원</div><div class="mt-0.5">${fmtInt(agg.mbQ)}박스 · 냉장 ${fmtEok(agg.mbChillAmt)} / 냉동 ${fmtEok(agg.mbFrozAmt)}</div>`;
      document.getElementById('kpiMbBar').style.width = `${Math.max(4, mbShareNum).toFixed(1)}%`;

      document.getElementById('kpiTmShare').textContent = `${tmShareNum.toFixed(1)}%`;
      document.getElementById('kpiTmAmt').textContent = fmtKoreanHero(agg.tmAmt);
      document.getElementById('kpiTmSub').innerHTML = `<div class="tabular-nums font-bold text-[var(--foreground)]">${fmtInt(agg.tmAmt)}원</div><div class="mt-0.5">${fmtInt(agg.tmQ)}박스 · 냉장 ${fmtEok(agg.tmChillAmt)} / 냉동 ${fmtEok(agg.tmFrozAmt)}</div>`;
      document.getElementById('kpiTmBar').style.width = `${Math.max(4, tmShareNum).toFixed(1)}%`;

      document.getElementById('kpiChillShare').textContent = `${chillShareNum.toFixed(1)}%`;
      document.getElementById('kpiChillAmt').textContent = fmtKoreanHero(chillAmt);
      document.getElementById('kpiChillSub').innerHTML = `<div class="tabular-nums font-bold text-[var(--foreground)]">${fmtInt(chillAmt)}원</div><div class="mt-0.5">${fmtInt(chillQ)}박스 · ${( (agg.mbChillKg + agg.tmChillKg) / 1000 ).toFixed(1)}t</div>`;
      document.getElementById('kpiChillBar').style.width = `${Math.max(4, chillShareNum).toFixed(1)}%`;

      document.getElementById('kpiFrozShare').textContent = `${frozShareNum.toFixed(1)}%`;
      document.getElementById('kpiFrozAmt').textContent = fmtKoreanHero(frozAmt);
      document.getElementById('kpiFrozSub').innerHTML = `<div class="tabular-nums font-bold text-[var(--foreground)]">${fmtInt(frozAmt)}원</div><div class="mt-0.5">${fmtInt(frozQ)}박스 · ${( (agg.mbFrozKg + agg.tmFrozKg) / 1000 ).toFixed(1)}t</div>`;
      document.getElementById('kpiFrozBar').style.width = `${Math.max(4, frozShareNum).toFixed(1)}%`;

      const granTitleMap = { year: '연간', month: '월간', week: '주간', day: state.startIdx === state.endIdx ? '최근 14일 일간' : '일간' };
      const gTitle = granTitleMap[state.chartGran] || '기간별';
      const banner = document.getElementById('drillBanner');
      if (state.selectedPart) {
        banner.classList.remove('hidden');
        document.getElementById('drillName').textContent = state.selectedPart;
        document.getElementById('dailyChartTitle').textContent = `[${state.selectedPart}] 출고 추이 (${gTitle})`;
      } else {
        banner.classList.add('hidden');
        document.getElementById('dailyChartTitle').textContent = `출고 추이 (${gTitle})`;
      }

      if (state.nav === 'overview') {
        if (state.tab === 'daily') {
          requestAnimationFrame(() => {
            drawDailyComparisonChart(agg.daily);
            if (typeof renderExecCarcassSection === 'function') renderExecCarcassSection();
            if (typeof renderExecBuyerRegionSection === 'function') renderExecBuyerRegionSection();
            drawOverviewDualDonut(agg);
            drawOverviewButterflyChart(agg);
            drawExecParetoChart(agg);
            drawExecMomGrowthChart();
            drawOverviewWeekdayAndLogistics(agg);
          });
        } else if (state.tab === 'table') {
          const mbChPct = agg.mbAmt > 0 ? (agg.mbChillAmt / agg.mbAmt * 100).toFixed(0) : 0;
          const tmChPct = agg.tmAmt > 0 ? (agg.tmChillAmt / agg.tmAmt * 100).toFixed(0) : 0;
          document.getElementById('mbKeepBadge').textContent = `냉장 ${mbChPct}% · 냉동 ${100 - mbChPct}%`;
          document.getElementById('tmKeepBadge').textContent = `냉장 ${tmChPct}% · 냉동 ${100 - tmChPct}%`;
          renderSideTopList('mbTopList', agg.mbList, agg.mbAmt, '--chart-1');
          renderSideTopList('tmTopList', agg.tmList, agg.tmAmt, '--chart-2');
          renderDailyCompareTable(agg);
        } else if (state.tab === 'monthly') {
          renderMonthlyTable();
        } else if (state.tab === 'heatmap') {
          renderHeatmap(agg);
        }
      }
      saveUiState();
    }

    function saveUiState() {
      try {
        const snap = {
          nav: state.nav, filterCollapsed: state.filterCollapsed, pmode: state.pmode,
          selectedYear: state.selectedYear, selectedMonth: state.selectedMonth, selectedWeekKey: state.selectedWeekKey,
          startIdx: state.startIdx, endIdx: state.endIdx, plat: state.plat, keep: state.keep, grade: state.grade,
          metric: state.metric, chartMode: state.chartMode, chartStyle: state.chartStyle, chartGran: state.chartGran, tab: state.tab,
          selectedPart: state.selectedPart
        };
        sessionStorage.setItem('daesan_exec_bi_state_v4', JSON.stringify(snap));
      } catch {}
    }

    function restoreUiState() {
      try {
        const raw = sessionStorage.getItem('daesan_exec_bi_state_v4');
        if (!raw) {
          document.getElementById('globalFilterCard').classList.toggle('hidden', !!state.filterCollapsed);
          document.getElementById('toggleFilterBtn').textContent = state.filterCollapsed ? '필터 ▼' : '필터 ▲';
          syncControlValues();
          return 'overview';
        }
        const snap = JSON.parse(raw);
        Object.assign(state, snap);
        if (state.metric === 'cm') state.metric = 'amt';
        state.startIdx = Math.max(0, Math.min(DATA.dates.length - 1, Number.isFinite(Number(state.startIdx)) ? Number(state.startIdx) : DEFAULT_PREV_IDX));
        state.endIdx = Math.max(state.startIdx, Math.min(DATA.dates.length - 1, Number.isFinite(Number(state.endIdx)) ? Number(state.endIdx) : DEFAULT_PREV_IDX));
        document.getElementById('platSel').value = state.plat;
        document.getElementById('gradeSel').value = state.grade;
        document.getElementById('metricSel').value = state.metric;
        document.getElementById('globalFilterCard').classList.toggle('hidden', !!state.filterCollapsed);
        document.getElementById('toggleFilterBtn').textContent = state.filterCollapsed ? '필터 ▼' : '필터 ▲';
        syncControlValues();
        state.nav = 'overview';
        return 'overview';
      } catch {
        return 'overview';
      }
    }

    function drawOverviewDualDonut(agg) {
      const cv = document.getElementById('overviewDualDonutCanvas');
      if (!cv || !cv.parentElement) return;
      const r = cv.parentElement.getBoundingClientRect();
      if (r.width <= 0 || r.height <= 0) return;
      const dpr = window.devicePixelRatio || 1;
      cv.width = r.width * dpr;
      cv.height = r.height * dpr;
      const ctx = cv.getContext('2d');
      ctx.scale(dpr, dpr);
      ctx.clearRect(0, 0, r.width, r.height);

      const c = getColors();
      const isDark = document.documentElement.classList.contains('dark');
      const cx = r.width / 2, cy = r.height / 2;
      const outerR = Math.min(cx, cy) - 14;
      const innerR = outerR - 26;

      const rawTotAmt = agg.mbAmt + agg.tmAmt;
      const totAmt = Math.max(1, rawTotAmt);
      const mbRatio = Math.max(0, Math.min(1, agg.mbAmt / totAmt));
      const chillAmt = agg.mbChillAmt + agg.tmChillAmt;
      const chillRatio = Math.max(0, Math.min(1, chillAmt / totAmt));

      const mbCol = c.mb;
      const tmCol = c.tm;
      const chCol = c.chill;
      const frCol = c.froz;

      const startAng = -Math.PI / 2;
      const drawArcSeg = (radius, width, a0, a1, col) => {
        if (a1 - a0 <= 0.001) return;
        ctx.save();
        ctx.beginPath();
        ctx.arc(cx, cy, radius, a0, a1);
        ctx.strokeStyle = col;
        ctx.lineWidth = width;
        ctx.lineCap = 'butt';
        ctx.stroke();
        ctx.restore();
      };

      ctx.strokeStyle = isDark ? 'rgba(148,163,184,0.2)' : '#e2e8f0';
      ctx.lineWidth = 18;
      ctx.beginPath(); ctx.arc(cx, cy, outerR, 0, Math.PI * 2); ctx.stroke();
      ctx.lineWidth = 15;
      ctx.beginPath(); ctx.arc(cx, cy, innerR, 0, Math.PI * 2); ctx.stroke();

      if (rawTotAmt > 0) {
        const midOuter = startAng + Math.PI * 2 * mbRatio;
        drawArcSeg(outerR, 18, startAng, midOuter, mbCol);
        drawArcSeg(outerR, 18, midOuter, startAng + Math.PI * 2, tmCol);

        const midInner = startAng + Math.PI * 2 * chillRatio;
        drawArcSeg(innerR, 15, startAng, midInner, chCol);
        drawArcSeg(innerR, 15, midInner, startAng + Math.PI * 2, frCol);
      }

      ctx.fillStyle = isDark ? '#f8fafc' : '#0f172a';
      ctx.font = 'bold 17px Malgun Gothic, sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText(fmtEok(rawTotAmt), cx, cy - 2);
      ctx.fillStyle = c.muted;
      ctx.font = 'bold 14px Malgun Gothic, sans-serif';
      ctx.fillText(`${fmtInt(agg.mbQ + agg.tmQ)}박스`, cx, cy + 19);

      const leg = document.getElementById('dualDonutLegend');
      if (leg) {
        leg.innerHTML = `
          <div class="px-3 py-2 rounded-xl bg-[var(--background)] border border-[var(--border)] flex justify-between items-center">
            <span class="font-extrabold" style="color:${mbCol}">■ 미트박스</span><b class="text-sm">${rawTotAmt > 0 ? (mbRatio * 100).toFixed(1) : '0.0'}%</b>
          </div>
          <div class="px-3 py-2 rounded-xl bg-[var(--background)] border border-[var(--border)] flex justify-between items-center">
            <span class="font-extrabold" style="color:${tmCol}">■ 탑미트</span><b class="text-sm">${rawTotAmt > 0 ? ((1 - mbRatio) * 100).toFixed(1) : '0.0'}%</b>
          </div>
          <div class="px-3 py-2 rounded-xl bg-[var(--background)] border border-[var(--border)] flex justify-between items-center">
            <span class="font-extrabold" style="color:${chCol}">■ 냉장</span><b class="text-sm">${rawTotAmt > 0 ? (chillRatio * 100).toFixed(1) : '0.0'}%</b>
          </div>
          <div class="px-3 py-2 rounded-xl bg-[var(--background)] border border-[var(--border)] flex justify-between items-center">
            <span class="font-extrabold" style="color:${frCol}">■ 냉동</span><b class="text-sm">${rawTotAmt > 0 ? ((1 - chillRatio) * 100).toFixed(1) : '0.0'}%</b>
          </div>
        `;
      }
    }

    function drawOverviewCategoryChart(agg) {
      const cv = document.getElementById('overviewCategoryCanvas');
      if (!cv || !cv.parentElement) return;
      const r = cv.parentElement.getBoundingClientRect();
      if (r.width <= 0 || r.height <= 0) return;
      const dpr = window.devicePixelRatio || 1;
      cv.width = r.width * dpr;
      cv.height = r.height * dpr;
      const ctx = cv.getContext('2d');
      ctx.scale(dpr, dpr);
      ctx.clearRect(0, 0, r.width, r.height);

      const c = getColors();
      const isDark = document.documentElement.classList.contains('dark');
      const m = state.metric;

      const cats = new Map([
        ['구이류(삼겹·목심)', { name: '구이류 (삼겹·목심)', mb: 0, tm: 0 }],
        ['정육류(전지·후지)', { name: '정육류 (전지·후지)', mb: 0, tm: 0 }],
        ['암퇘지 전용', { name: '암퇘지 전용 품목', mb: 0, tm: 0 }],
        ['갈비·부산물', { name: '갈비 · 뼈 · 부산물', mb: 0, tm: 0 }],
        ['특수부위(항정·가브리)', { name: '특수부위 (항정·가브리)', mb: 0, tm: 0 }]
      ]);

      agg.partKeepList.forEach(pk => {
        let key = '갈비·부산물';
        if (pk.part.includes('암퇘지')) key = '암퇘지 전용';
        else {
          const catCls = classifyPartCategory(pk.part);
          if (catCls.startsWith('구이')) key = '구이류(삼겹·목심)';
          else if (catCls.startsWith('정육')) key = '정육류(전지·후지)';
          else if (catCls.startsWith('특수')) key = '특수부위(항정·가브리)';
        }
        const entry = cats.get(key);
        const mbVal = m === 'amt' ? pk.mb_amt : (m === 'cm' ? calcMbItemCost(pk.mb_amt, pk.mb_q, pk.kIdx === 1).cm : (m === 'kg' ? pk.mb_kg : pk.mb_q));
        const tmVal = m === 'amt' ? pk.tm_amt : (m === 'cm' ? calcTmCost(pk.tm_amt, pk.tm_q).cm : (m === 'kg' ? pk.tm_kg : pk.tm_q));
        entry.mb += Math.max(0, mbVal);
        entry.tm += Math.max(0, tmVal);
      });

      const list = Array.from(cats.values()).sort((a, b) => (b.mb + b.tm) - (a.mb + a.tm));
      const grand = Math.max(1, list.reduce((s, x) => s + x.mb + x.tm, 0));
      const maxRow = Math.max(1, list[0].mb + list[0].tm);

      const padT = 8, rowH = (r.height - padT) / list.length;
      const barX = 165, barMaxW = Math.max(40, r.width - barX - 135);

      list.forEach((it, idx) => {
        const tot = it.mb + it.tm;
        const yMid = padT + rowH * idx + rowH / 2;
        const bh = Math.min(22, rowH * 0.48);
        const by = yMid - bh / 2;

        ctx.fillStyle = isDark ? '#f1f5f9' : '#0f172a';
        ctx.font = 'bold 14px Malgun Gothic, sans-serif';
        ctx.textAlign = 'left';
        ctx.fillText(it.name, 4, yMid + 5);

        ctx.fillStyle = isDark ? 'rgba(148,163,184,0.16)' : '#e2e8f0';
        if (ctx.roundRect) { ctx.beginPath(); ctx.roundRect(barX, by, barMaxW, bh, 6); ctx.fill(); }
        else ctx.fillRect(barX, by, barMaxW, bh);

        const mbW = (it.mb / maxRow) * barMaxW;
        const tmW = (it.tm / maxRow) * barMaxW;
        if (mbW > 0.5) {
          ctx.fillStyle = c.mb;
          ctx.fillRect(barX, by, mbW, bh);
        }
        if (tmW > 0.5) {
          ctx.fillStyle = c.tm;
          ctx.fillRect(barX + mbW, by, tmW, bh);
        }

        const pct = (tot / grand * 100).toFixed(1);
        const valStr = (m === 'amt' || m === 'cm') ? fmtEok(tot) : (m === 'kg' ? `${Math.round(tot).toLocaleString('ko-KR')}kg` : `${fmtInt(tot)}박스`);
        ctx.fillStyle = isDark ? '#f8fafc' : '#0f172a';
        ctx.font = 'bold 14px Malgun Gothic, sans-serif';
        ctx.textAlign = 'right';
        ctx.fillText(`${valStr} (${pct}%)`, r.width - 4, yMid + 5);
      });
    }

    function drawOverviewWeekdayAndLogistics(agg) {
      const cv = document.getElementById('overviewWeekdayCanvas');
      if (cv && cv.parentElement) {
        const r = cv.parentElement.getBoundingClientRect();
        if (r.width > 0 && r.height > 0) {
          const dpr = window.devicePixelRatio || 1;
          cv.width = r.width * dpr;
          cv.height = r.height * dpr;
          const ctx = cv.getContext('2d');
          ctx.scale(dpr, dpr);
          ctx.clearRect(0, 0, r.width, r.height);

          const c = getColors();
          const isDark = document.documentElement.classList.contains('dark');
          const m = state.metric;

          const dayOrder = [1, 2, 3, 4, 5, 6, 0];
          const dayNames = ['일요일', '월요일', '화요일', '수요일', '목요일', '금요일', '토요일'];
          const sums = [0, 0, 0, 0, 0, 0, 0];
          const counts = [0, 0, 0, 0, 0, 0, 0];

          const wkDaily = state.startIdx === state.endIdx
            ? aggregateRange(Math.max(0, state.endIdx - 29), state.endIdx, false).daily
            : agg.daily;

          wkDaily.forEach(d => {
            const [yy, mm, dd] = d.date.split('-').map(Number);
            const dow = new Date(yy, mm - 1, dd).getDay();
            const val = m === 'amt' ? (d.mb_amt + d.tm_amt) : (m === 'kg' ? (d.mb_kg + d.tm_kg) : (d.mb_q + d.tm_q));
            sums[dow] += Math.max(0, val);
            counts[dow] += 1;
          });

          const avgs = dayOrder.map(dow => ({
            dow,
            label: dayNames[dow],
            avg: counts[dow] > 0 ? sums[dow] / counts[dow] : 0
          }));
          const maxAvg = Math.max(1, ...avgs.map(a => a.avg));
          let peak = avgs[0];
          avgs.forEach(a => { if (a.avg > peak.avg) peak = a; });

          const subEl = document.getElementById('weekdayPeakSub');
          if (subEl) {
            const dispPeak = m === 'amt' ? `${fmtMan(peak.avg)}원` : fmtMetric(peak.avg, m);
            const ctxLbl = state.startIdx === state.endIdx ? '최근 30일 ' : '';
            subEl.textContent = `${ctxLbl}최고 ${peak.label.slice(0, 1)}요일 (${dispPeak})`;
          }

          const padL = 16, padR = 16, padT = 28, padB = 32;
          const plotW = r.width - padL - padR, plotH = r.height - padT - padB;
          const step = plotW / 7;
          const peakCol = isDark ? '#10b981' : '#047857';

          avgs.forEach((a, i) => {
            const bw = Math.min(42, step * 0.6);
            const bx = padL + step * i + (step - bw) / 2;
            const bh = (a.avg / maxAvg) * plotH;
            const isPeak = a.dow === peak.dow && a.avg > 0;
            const barCol = isPeak ? peakCol : c.mb;
            if (bh > 0) drawNeonVerticalBar(ctx, bx, padT + plotH - bh, bw, bh, barCol, barCol, true);

            ctx.fillStyle = isPeak ? peakCol : (isDark ? '#e2e8f0' : '#0f172a');
            ctx.font = 'bold 14px Malgun Gothic, sans-serif';
            ctx.textAlign = 'center';
            ctx.fillText(a.label.slice(0, 1) + '요일', bx + bw / 2, r.height - 8);

            if (a.avg > 0) {
              const shortV = (m === 'amt' || m === 'cm') ? `${Math.round(a.avg / 10000).toLocaleString('ko-KR')}만` : fmtInt(a.avg);
              ctx.fillStyle = isPeak ? peakCol : (isDark ? '#f8fafc' : '#1e293b');
              ctx.font = 'bold 13px Malgun Gothic, sans-serif';
              ctx.fillText(shortV, bx + bw / 2, padT + plotH - bh - 7);
            }
          });
        }
      }

      const strip = document.getElementById('overviewLogisticsStrip');
      if (strip && DATA.dlv_rows) {
        const dlvSums = new Map();
        for (const [di, pi, dli, ki, q, kg, amt] of DATA.dlv_rows) {
          if (di < state.startIdx || di > state.endIdx) continue;
          if (state.plat !== 'all' && String(pi) !== state.plat) continue;
          if (state.keep !== 'all' && String(ki) !== state.keep) continue;
          const dName = DATA.dlv_methods[dli] || '기타';
          dlvSums.set(dName, (dlvSums.get(dName) || 0) + amt);
        }
        const entries = Array.from(dlvSums.entries()).filter(x => x[1] > 0).sort((a, b) => b[1] - a[1]);
        const totDlv = Math.max(1, entries.reduce((s, x) => s + x[1], 0));
        const palette = ['#1d4ed8', '#d97706', '#047857', '#4338ca'];
        const barSegs = entries.map(([nm, v], idx) => `<div style="width:${(v / totDlv * 100).toFixed(1)}%; background:${palette[idx % palette.length]}"></div>`).join('');
        const lbls = entries.slice(0, 4).map(([nm, v], idx) => `<span class="inline-flex items-center gap-1.5 font-bold text-[var(--foreground)]"><span class="w-3 h-3 rounded-sm" style="background:${palette[idx % palette.length]}"></span><span>${nm} ${(v / totDlv * 100).toFixed(1)}%</span></span>`).join('');
        strip.innerHTML = `
          <div class="w-full h-3 rounded-full bg-[var(--secondary)] overflow-hidden flex">${barSegs}</div>
          <div class="flex flex-wrap items-center justify-between gap-2 tabular-nums">${lbls || '<span>물류 집계 없음</span>'}</div>
        `;
      }
    }

    function drawOverviewBubbleChart(agg) {
      const cv = document.getElementById('overviewBubbleCanvas');
      if (!cv || !cv.parentElement) return;
      const r = cv.parentElement.getBoundingClientRect();
      if (r.width <= 0 || r.height <= 0) return;
      const dpr = window.devicePixelRatio || 1;
      cv.width = r.width * dpr;
      cv.height = r.height * dpr;
      const ctx = cv.getContext('2d');
      ctx.scale(dpr, dpr);
      ctx.clearRect(0, 0, r.width, r.height);

      const c = getColors();
      const isDark = document.documentElement.classList.contains('dark');
      const valid = agg.partKeepList.filter(it => it.tot_kg > 5 && it.tot_amt > 0).map(it => ({
        ...it,
        cmPerKg: it.tot_cm / it.tot_kg
      }));

      state.bubbleHits = [];
      if (!valid.length) return;

      const padL = 70, padR = 26, padT = 24, padB = 38;
      const plotW = r.width - padL - padR, plotH = r.height - padT - padB;

      const maxKg = Math.max(10, ...valid.map(v => v.tot_kg));
      const minYRaw = Math.min(...valid.map(v => v.cmPerKg));
      const maxYRaw = Math.max(...valid.map(v => v.cmPerKg));
      const ySpan = Math.max(1000, maxYRaw - minYRaw);
      const minY = Math.max(0, minYRaw - ySpan * 0.12);
      const maxY = maxYRaw + ySpan * 0.14;
      const maxAmt = Math.max(1, ...valid.map(v => v.tot_amt));

      const toX = kg => padL + Math.pow(kg / maxKg, 0.5) * plotW;
      const toY = cmKg => padT + plotH - ((cmKg - minY) / Math.max(1, maxY - minY)) * plotH;

      ctx.strokeStyle = c.border;
      ctx.lineWidth = 1;
      ctx.fillStyle = c.muted;
      ctx.font = 'bold 13px Malgun Gothic, sans-serif';

      for (let i = 0; i <= 4; i++) {
        const yVal = minY + (maxY - minY) * (i / 4);
        const y = toY(yVal);
        ctx.beginPath(); ctx.moveTo(padL, y); ctx.lineTo(r.width - padR, y); ctx.stroke();
        ctx.textAlign = 'right';
        ctx.fillText(`${(yVal / 1000).toFixed(1)}천원`, padL - 8, y + 4);
      }

      [0.05, 0.25, 0.55, 1.0].forEach(frac => {
        const kgVal = maxKg * frac;
        const x = toX(kgVal);
        ctx.textAlign = 'center';
        ctx.fillText(`${Math.round(kgVal / 1000)}톤`, x, r.height - 10);
      });

      const sortedKg = [...valid].map(v => v.tot_kg).sort((a, b) => a - b);
      const sortedCm = [...valid].map(v => v.cmPerKg).sort((a, b) => a - b);
      const medX = toX(sortedKg[Math.floor(sortedKg.length / 2)]);
      const medY = toY(sortedCm[Math.floor(sortedCm.length / 2)]);

      ctx.save();
      ctx.setLineDash([5, 4]);
      ctx.strokeStyle = isDark ? 'rgba(148,163,184,0.45)' : '#94a3b8';
      ctx.beginPath(); ctx.moveTo(medX, padT); ctx.lineTo(medX, padT + plotH); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(padL, medY); ctx.lineTo(padL + plotW, medY); ctx.stroke();
      ctx.restore();

      ctx.fillStyle = isDark ? '#34d399' : '#047857';
      ctx.font = 'bold 13px Malgun Gothic, sans-serif';
      ctx.textAlign = 'right';
      ctx.fillText('★ 우측 상단: 고수익·대량 효자 품목', r.width - padR - 4, padT + 16);

      const topLabeled = new Set([...valid].sort((a, b) => b.tot_amt - a.tot_amt).slice(0, 8).map(v => v.key));
      const placedBoxes = [];

      valid.sort((a, b) => b.tot_amt - a.tot_amt).forEach(it => {
        const x = toX(it.tot_kg);
        const y = toY(it.cmPerKg);
        const rad = 6 + Math.sqrt(it.tot_amt / maxAmt) * 20;
        const isSel = state.selectedPart === it.part;
        const col = it.kIdx === 0 ? c.chill : c.froz;

        ctx.save();
        ctx.beginPath();
        ctx.arc(x, y, rad, 0, Math.PI * 2);
        ctx.fillStyle = isSel ? 'rgba(4, 120, 87, 0.38)' : (it.kIdx === 0 ? 'rgba(2, 132, 199, 0.24)' : 'rgba(67, 56, 202, 0.24)');
        ctx.fill();
        ctx.lineWidth = isSel ? 3 : 2;
        ctx.strokeStyle = isSel ? '#047857' : col;
        ctx.stroke();
        ctx.restore();

        if (topLabeled.has(it.key) || isSel) {
          ctx.font = 'bold 13px Malgun Gothic, sans-serif';
          const tw = ctx.measureText(it.part).width;
          const th = 16;
          const candidates = x > r.width * 0.72
            ? [
                { lx: x - rad - 6, ly: y + 4, align: 'right', x0: x - rad - 6 - tw, y0: y - 10 },
                { lx: x, ly: y - rad - 6, align: 'center', x0: x - tw / 2, y0: y - rad - 18 },
                { lx: x, ly: y + rad + 15, align: 'center', x0: x - tw / 2, y0: y + rad + 1 }
              ]
            : [
                { lx: x + rad + 6, ly: y + 4, align: 'left', x0: x + rad + 6, y0: y - 10 },
                { lx: x, ly: y - rad - 6, align: 'center', x0: x - tw / 2, y0: y - rad - 18 },
                { lx: x, ly: y + rad + 15, align: 'center', x0: x - tw / 2, y0: y + rad + 1 }
              ];
          const chosen = candidates.find(cd =>
            cd.x0 >= padL && cd.x0 + tw <= r.width - 6 && cd.y0 >= 4 && cd.y0 + th <= r.height - 22 &&
            !placedBoxes.some(pb => !(cd.x0 + tw < pb.x0 - 3 || cd.x0 > pb.x1 + 3 || cd.y0 + th < pb.y0 - 2 || cd.y0 > pb.y1 + 2))
          );
          if (chosen || isSel) {
            const p = chosen || candidates[0];
            ctx.fillStyle = isDark ? '#f8fafc' : '#0f172a';
            ctx.textAlign = p.align;
            ctx.fillText(it.part, p.lx, p.ly);
            placedBoxes.push({ x0: p.x0, y0: p.y0, x1: p.x0 + tw, y1: p.y0 + th });
          }
        }

        state.bubbleHits.push({ x, y, r: Math.max(9, rad), it });
      });
    }

    function drawOverviewButterflyChart(agg) {
      const cv = document.getElementById('overviewButterflyCanvas');
      if (!cv || !cv.parentElement) return;
      const r = cv.parentElement.getBoundingClientRect();
      if (r.width <= 0 || r.height <= 0) return;
      const dpr = window.devicePixelRatio || 1;
      cv.width = r.width * dpr;
      cv.height = r.height * dpr;
      const ctx = cv.getContext('2d');
      ctx.scale(dpr, dpr);
      ctx.clearRect(0, 0, r.width, r.height);

      const c = getColors();
      const isDark = document.documentElement.classList.contains('dark');
      const m = state.metric;

      const partMap = new Map();
      agg.partKeepList.forEach(pk => {
        const cur = partMap.get(pk.part) || { part: pk.part, mb: 0, tm: 0 };
        const mbV = m === 'amt' ? pk.mb_amt : (m === 'cm' ? calcMbItemCost(pk.mb_amt, pk.mb_q, pk.kIdx === 1).cm : (m === 'kg' ? pk.mb_kg : pk.mb_q));
        const tmV = m === 'amt' ? pk.tm_amt : (m === 'cm' ? calcTmCost(pk.tm_amt, pk.tm_q).cm : (m === 'kg' ? pk.tm_kg : pk.tm_q));
        cur.mb += Math.max(0, mbV);
        cur.tm += Math.max(0, tmV);
        partMap.set(pk.part, cur);
      });

      const top8 = Array.from(partMap.values()).sort((a, b) => (b.mb + b.tm) - (a.mb + a.tm)).slice(0, 8);
      state.butterflyHits = [];
      if (!top8.length) return;

      const maxSide = Math.max(1, ...top8.flatMap(x => [x.mb, x.tm]));
      const isNarrow = r.width < 460;
      const spineW = isNarrow ? 104 : 148;
      const centerL = r.width / 2 - spineW / 2;
      const centerR = r.width / 2 + spineW / 2;
      const sideMaxW = Math.max(26, centerL - (isNarrow ? 54 : 74));
      const padT = 26;
      const rowH = (r.height - padT - 6) / top8.length;

      ctx.font = 'bold 14px Malgun Gothic, sans-serif';
      ctx.fillStyle = c.mb;
      ctx.textAlign = 'right';
      ctx.fillText('◀ 미트박스', centerL - 8, 17);
      ctx.fillStyle = c.muted;
      ctx.textAlign = 'center';
      ctx.fillText('품목', r.width / 2, 17);
      ctx.fillStyle = c.tm;
      ctx.textAlign = 'left';
      ctx.fillText('탑미트 ▶', centerR + 8, 17);

      top8.forEach((row, idx) => {
        const y0 = padT + rowH * idx;
        const yMid = y0 + rowH / 2;
        const bh = Math.min(20, rowH * 0.58);
        const by = yMid - bh / 2;
        const isSel = state.selectedPart === row.part;

        if (isSel) {
          ctx.fillStyle = isDark ? 'rgba(37, 99, 235, 0.22)' : 'rgba(30, 58, 138, 0.10)';
          ctx.fillRect(4, y0 + 1, r.width - 8, rowH - 2);
        }

        ctx.fillStyle = isSel ? c.mb : (isDark ? '#f8fafc' : '#0f172a');
        ctx.font = 'bold 14px Malgun Gothic, sans-serif';
        ctx.textAlign = 'center';
        const shortName = row.part.length > 10 ? row.part.slice(0, 10) + '…' : row.part;
        ctx.fillText(shortName, r.width / 2, yMid + 5);

        const mbW = (row.mb / maxSide) * sideMaxW;
        if (mbW > 0.5) {
          ctx.fillStyle = c.mb;
          ctx.fillRect(centerL - mbW, by, mbW, bh);
        }
        if (row.mb > 0) {
          const sVal = (m === 'amt' || m === 'cm') ? fmtEok(row.mb) : fmtInt(row.mb);
          ctx.fillStyle = isDark ? '#cbd5e1' : '#1e293b';
          ctx.font = 'bold 13px Malgun Gothic, sans-serif';
          ctx.textAlign = 'right';
          ctx.fillText(sVal, centerL - mbW - 6, yMid + 5);
        }

        const tmW = (row.tm / maxSide) * sideMaxW;
        if (tmW > 0.5) {
          ctx.fillStyle = c.tm;
          ctx.fillRect(centerR, by, tmW, bh);
        }
        if (row.tm > 0) {
          const sVal = (m === 'amt' || m === 'cm') ? fmtEok(row.tm) : fmtInt(row.tm);
          ctx.fillStyle = isDark ? '#cbd5e1' : '#1e293b';
          ctx.font = 'bold 13px Malgun Gothic, sans-serif';
          ctx.textAlign = 'left';
          ctx.fillText(sVal, centerR + tmW + 6, yMid + 5);
        }

        state.butterflyHits.push({ y0, y1: y0 + rowH, part: row.part });
      });
    }

    function bindOverviewVisualInteractions() {
      const bCanvas = document.getElementById('overviewBubbleCanvas');
      const bTip = document.getElementById('bubbleTip');
      if (bCanvas && bTip) {
        bCanvas.addEventListener('mousemove', e => {
          const rect = bCanvas.getBoundingClientRect();
          const mx = e.clientX - rect.left, my = e.clientY - rect.top;
          const hit = state.bubbleHits.find(h => Math.hypot(mx - h.x, my - h.y) <= h.r + 3);
          if (!hit) { bTip.classList.add('hidden'); return; }
          const it = hit.it;
          const cmRate = it.tot_amt > 0 ? (it.tot_cm / it.tot_amt * 100).toFixed(2) : '0.00';
          bTip.innerHTML = `
            <div class="font-extrabold text-sm border-b border-[var(--border)] pb-1.5 mb-1.5">${it.part} [${it.keep}]</div>
            <div class="flex justify-between gap-3"><span>출고중량:</span><b>${fmtKg(it.tot_kg)}kg (${fmtInt(it.tot_q)}박스)</b></div>
            <div class="flex justify-between gap-3"><span>출고매출:</span><b>${fmtInt(it.tot_amt)}원</b></div>
            <div class="flex justify-between gap-3" style="color:var(--success)"><span>순공헌이익:</span><b>${fmtInt(it.tot_cm)}원 (${cmRate}%)</b></div>
            <div class="flex justify-between gap-3" style="color:var(--chart-1)"><span>kg당 순이익:</span><b>${fmtInt(it.cmPerKg)}원/kg</b></div>
          `;
          bTip.classList.remove('hidden');
          bTip.style.left = Math.min(rect.width - 250, Math.max(8, mx - 90)) + 'px';
          bTip.style.top = Math.max(8, my - 108) + 'px';
        });
        bCanvas.addEventListener('mouseleave', () => bTip.classList.add('hidden'));
        bCanvas.addEventListener('click', e => {
          const rect = bCanvas.getBoundingClientRect();
          const mx = e.clientX - rect.left, my = e.clientY - rect.top;
          const hit = state.bubbleHits.find(h => Math.hypot(mx - h.x, my - h.y) <= h.r + 3);
          if (hit) {
            state.selectedPart = state.selectedPart === hit.it.part ? null : hit.it.part;
            renderAll();
          }
        });
      }

      const bfCanvas = document.getElementById('overviewButterflyCanvas');
      if (bfCanvas) {
        bfCanvas.addEventListener('click', e => {
          const rect = bfCanvas.getBoundingClientRect();
          const my = e.clientY - rect.top;
          const hit = state.butterflyHits.find(h => my >= h.y0 && my <= h.y1);
          if (hit) {
            state.selectedPart = state.selectedPart === hit.part ? null : hit.part;
            renderAll();
          }
        });
      }
    }

    function drawExecWaterfallChart(agg) {
      const cv = document.getElementById('execWaterfallCanvas');
      if (!cv || !cv.parentElement) return;
      const r = cv.parentElement.getBoundingClientRect();
      if (r.width <= 0 || r.height <= 0) return;
      const dpr = window.devicePixelRatio || 1;
      cv.width = r.width * dpr;
      cv.height = r.height * dpr;
      const ctx = cv.getContext('2d');
      ctx.scale(dpr, dpr);
      ctx.clearRect(0, 0, r.width, r.height);

      const c = getColors();
      const isDark = document.documentElement.classList.contains('dark');
      const mbC = calcMbSplitCost(agg.mbChillAmt, agg.mbChillQ, agg.mbFrozAmt, agg.mbFrozQ);
      const tmC = calcTmCost(agg.tmAmt, agg.tmQ);

      const totSales = Math.max(0, agg.mbAmt + agg.tmAmt);
      const totComm = mbC.comm + tmC.comm;
      const totBox = mbC.boxCost + tmC.boxCost;
      const totCm = Math.max(0, mbC.cm + tmC.cm);
      const maxV = Math.max(1, totSales);

      const padL = 20, padR = 20, padT = 36, padB = 38;
      const plotW = r.width - padL - padR, plotH = r.height - padT - padB;
      const toY = v => padT + plotH - (v / maxV) * plotH;

      const colSales = isDark ? '#38bdf8' : '#1e3a8a';
      const colComm = isDark ? '#f87171' : '#dc2626';
      const colBox = isDark ? '#fbbf24' : '#d97706';
      const colCm = isDark ? '#34d399' : '#047857';

      const steps = [
        { label: '총 출고매출', top: totSales, bot: 0, col: colSales, txt: fmtEok(totSales) },
        { label: '(-) 판매수수료', top: totSales, bot: Math.max(0, totSales - totComm), col: colComm, txt: `-${fmtEok(totComm)}` },
        { label: '(-) 보관·운임비', top: Math.max(0, totSales - totComm), bot: totCm, col: colBox, txt: `-${fmtEok(totBox)}` },
        { label: '(=) 순공헌이익', top: totCm, bot: 0, col: colCm, txt: fmtEok(totCm) }
      ];

      ctx.strokeStyle = c.border;
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(padL, padT + plotH);
      ctx.lineTo(r.width - padR, padT + plotH);
      ctx.stroke();

      const stepW = plotW / steps.length;
      steps.forEach((st, i) => {
        const bw = Math.min(68, stepW * 0.56);
        const bx = padL + stepW * i + (stepW - bw) / 2;
        const yTop = toY(st.top);
        const yBot = toY(st.bot);
        const bh = Math.max(6, yBot - yTop);

        drawNeonVerticalBar(ctx, bx, yTop, bw, bh, st.col, st.col, true);

        if (i < steps.length - 1) {
          const nextBx = padL + stepW * (i + 1) + (stepW - bw) / 2;
          const connY = i === 0 ? yTop : yBot;
          ctx.save();
          ctx.setLineDash([4, 4]);
          ctx.strokeStyle = '#94a3b8';
          ctx.beginPath();
          ctx.moveTo(bx + bw, connY);
          ctx.lineTo(nextBx, connY);
          ctx.stroke();
          ctx.restore();
        }

        ctx.fillStyle = st.col;
        ctx.font = 'bold 14px Malgun Gothic, sans-serif';
        ctx.textAlign = 'center';
        ctx.fillText(st.txt, bx + bw / 2, Math.max(18, yTop - 8));

        ctx.fillStyle = isDark ? '#f8fafc' : '#0f172a';
        ctx.font = 'bold 14px Malgun Gothic, sans-serif';
        ctx.fillText(st.label, bx + bw / 2, r.height - 10);
      });
    }

    function computeRecent30Momentum() {
      const eIdx = state.endIdx;
      const win = Math.min(30, Math.floor((eIdx + 1) / 2));
      if (win < 3) return { gainers: [], decliners: [], all: [], curRange: '-', prevRange: '-' };
      const cStart = eIdx - win + 1;
      const pEnd = cStart - 1;
      const pStart = Math.max(0, pEnd - win + 1);

      const map = new Map();
      for (const [di, ii, q, kg, amt] of DATA.rows) {
        if (di < pStart || di > eIdx) continue;
        const meta = DATA.items[ii];
        if (state.plat !== 'all' && String(meta.p) !== state.plat) continue;
        if (state.keep !== 'all' && String(meta.k) !== state.keep) continue;
        if (state.grade !== 'all' && String(meta.g) !== state.grade) continue;

        const cur = map.get(meta.part) || { part: meta.part, curAmt: 0, prevAmt: 0, curQ: 0, prevQ: 0 };
        if (di >= cStart) { cur.curAmt += amt; cur.curQ += q; }
        else { cur.prevAmt += amt; cur.prevQ += q; }
        map.set(meta.part, cur);
      }

      const all = Array.from(map.values()).map(x => ({
        ...x,
        diff: x.curAmt - x.prevAmt,
        pct: x.prevAmt > 0 ? ((x.curAmt - x.prevAmt) / x.prevAmt * 100) : (x.curAmt > 0 ? 100 : 0)
      }));

      const gainers = [...all].filter(x => x.diff > 0).sort((a, b) => b.diff - a.diff);
      const decliners = [...all].filter(x => x.diff < 0).sort((a, b) => a.diff - b.diff);
      return {
        gainers,
        decliners,
        all,
        winDays: win,
        curRange: `${DATA.dates[cStart]} ~ ${DATA.dates[eIdx]}`,
        prevRange: `${DATA.dates[pStart]} ~ ${DATA.dates[pEnd]}`
      };
    }

    function drawExecMomGrowthChart() {
      const cv = document.getElementById('execMomGrowthCanvas');
      if (!cv || !cv.parentElement) return;
      const r = cv.parentElement.getBoundingClientRect();
      if (r.width <= 0 || r.height <= 0) return;
      const dpr = window.devicePixelRatio || 1;
      cv.width = r.width * dpr;
      cv.height = r.height * dpr;
      const ctx = cv.getContext('2d');
      ctx.scale(dpr, dpr);
      ctx.clearRect(0, 0, r.width, r.height);

      const isDark = document.documentElement.classList.contains('dark');
      const upCol = isDark ? '#34d399' : '#047857';
      const dnCol = isDark ? '#f87171' : '#dc2626';
      const mom = computeRecent30Momentum();
      const rows = [
        ...mom.gainers.slice(0, 4),
        ...[...mom.decliners.slice(0, 4)].reverse()
      ];
      if (!rows.length) return;

      const maxAbs = Math.max(1, ...rows.map(x => Math.abs(x.diff)));
      const midX = r.width * 0.50;
      const maxBarW = Math.max(36, r.width * 0.40 - 68);
      const padT = 10;
      const rowH = (r.height - padT - 6) / rows.length;

      ctx.strokeStyle = isDark ? '#475569' : '#94a3b8';
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(midX, padT);
      ctx.lineTo(midX, r.height - 4);
      ctx.stroke();

      rows.forEach((it, idx) => {
        const yMid = padT + rowH * idx + rowH / 2;
        const bh = Math.min(18, rowH * 0.56);
        const by = yMid - bh / 2;
        const bw = Math.max(4, (Math.abs(it.diff) / maxAbs) * maxBarW);
        const shortName = it.part.length > 10 ? it.part.slice(0, 10) + '…' : it.part;

        if (it.diff >= 0) {
          ctx.fillStyle = upCol;
          ctx.fillRect(midX, by, bw, bh);

          ctx.fillStyle = isDark ? '#f8fafc' : '#0f172a';
          ctx.font = 'bold 13.5px Malgun Gothic, sans-serif';
          ctx.textAlign = 'right';
          ctx.fillText(shortName, midX - 8, yMid + 5);

          ctx.fillStyle = upCol;
          ctx.font = 'bold 13px Malgun Gothic, sans-serif';
          ctx.textAlign = 'left';
          ctx.fillText(`▲ +${fmtMan(it.diff)}`, midX + bw + 6, yMid + 5);
        } else {
          ctx.fillStyle = dnCol;
          ctx.fillRect(midX - bw, by, bw, bh);

          ctx.fillStyle = isDark ? '#f8fafc' : '#0f172a';
          ctx.font = 'bold 13.5px Malgun Gothic, sans-serif';
          ctx.textAlign = 'left';
          ctx.fillText(shortName, midX + 8, yMid + 5);

          ctx.fillStyle = dnCol;
          ctx.font = 'bold 13px Malgun Gothic, sans-serif';
          ctx.textAlign = 'right';
          ctx.fillText(`▼ ${fmtMan(it.diff)}`, midX - bw - 6, yMid + 5);
        }
      });
    }

    function computeParetoList(agg) {
      const pMap = new Map();
      agg.partKeepList.forEach(pk => {
        const cur = pMap.get(pk.part) || { part: pk.part, amt: 0, cm: 0, q: 0, kg: 0 };
        cur.amt += pk.tot_amt;
        cur.cm += pk.tot_cm;
        cur.q += pk.tot_q;
        cur.kg += pk.tot_kg;
        pMap.set(pk.part, cur);
      });
      const sorted = Array.from(pMap.values()).filter(x => x.amt > 0).sort((a, b) => b.amt - a.amt);
      const grand = Math.max(1, sorted.reduce((s, x) => s + x.amt, 0));
      let cum = 0;
      let count80 = 0;
      sorted.forEach((it, idx) => {
        const prevShare = cum / grand * 100;
        cum += it.amt;
        it.sharePct = it.amt / grand * 100;
        it.cumPct = cum / grand * 100;
        if (prevShare < 80) {
          it.grade = 'A등급 (주력 80%)';
          count80 = idx + 1;
        } else if (prevShare < 95) {
          it.grade = 'B등급 (보조 15%)';
        } else {
          it.grade = 'C등급 (기타 5%)';
        }
      });
      return { sorted, count80, totalParts: sorted.length, grand };
    }

    function drawExecParetoChart(agg) {
      const cv = document.getElementById('execParetoCanvas');
      if (!cv || !cv.parentElement) return;
      const r = cv.parentElement.getBoundingClientRect();
      if (r.width <= 0 || r.height <= 0) return;
      const dpr = window.devicePixelRatio || 1;
      cv.width = r.width * dpr;
      cv.height = r.height * dpr;
      const ctx = cv.getContext('2d');
      ctx.scale(dpr, dpr);
      ctx.clearRect(0, 0, r.width, r.height);

      const c = getColors();
      const isDark = document.documentElement.classList.contains('dark');
      const { sorted, count80, totalParts } = computeParetoList(agg);
      const badge = document.getElementById('pareto80Badge');
      if (badge) badge.textContent = `상위 ${count80}개 품목이 매출 80% 차지 (총 ${totalParts}품목)`;

      const topN = sorted.slice(0, 8);
      if (!topN.length) return;

      const maxAmt = Math.max(1, topN[0].amt);
      const padL = 62, padR = 48, padT = 20, padB = 60;
      const plotW = r.width - padL - padR, plotH = r.height - padT - padB;

      ctx.strokeStyle = c.border;
      ctx.font = 'bold 13px Malgun Gothic, sans-serif';
      ctx.fillStyle = c.muted;
      for (let i = 0; i <= 4; i++) {
        const y = padT + plotH - (plotH * i / 4);
        ctx.beginPath(); ctx.moveTo(padL, y); ctx.lineTo(r.width - padR, y); ctx.stroke();
        ctx.textAlign = 'right';
        ctx.fillText(fmtEok(maxAmt * i / 4), padL - 6, y + 4);
        ctx.textAlign = 'left';
        ctx.fillText(`${i * 25}%`, r.width - padR + 6, y + 4);
      }

      const y80 = padT + plotH - plotH * 0.8;
      ctx.save();
      ctx.setLineDash([5, 4]);
      ctx.strokeStyle = isDark ? '#34d399' : '#047857';
      ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(padL, y80); ctx.lineTo(r.width - padR, y80); ctx.stroke();
      ctx.restore();

      const step = plotW / topN.length;
      const linePts = [];
      const coreCol = isDark ? '#38bdf8' : '#1e3a8a';
      const subCol = isDark ? '#64748b' : '#64748b';

      topN.forEach((it, i) => {
        const bw = Math.min(38, step * 0.56);
        const bx = padL + step * i + (step - bw) / 2;
        const bh = (it.amt / maxAmt) * plotH;
        const isCore = it.grade.startsWith('A');
        drawNeonVerticalBar(ctx, bx, padT + plotH - bh, bw, bh, isCore ? coreCol : subCol, isCore ? coreCol : subCol, true);

        const cx = bx + bw / 2;
        const cy = padT + plotH - (Math.min(100, it.cumPct) / 100) * plotH;
        linePts.push({ x: cx, y: cy });

        const sLbl = it.part.length > 8 ? it.part.slice(0, 8) + '…' : it.part;
        ctx.save();
        ctx.translate(cx + 4, padT + plotH + 14);
        ctx.rotate(-0.34);
        ctx.fillStyle = isDark ? '#f1f5f9' : '#0f172a';
        ctx.font = 'bold 13px Malgun Gothic, sans-serif';
        ctx.textAlign = 'right';
        ctx.fillText(sLbl, 0, 4);
        ctx.restore();
      });

      drawSmoothSpline(ctx, linePts, padT + plotH, [[0, '#d97706'], [1, '#dc2626']], null);
    }

    window.__applyExecPartFilter = function(partName) {
      state.selectedPart = partName || null;
      document.getElementById('execDetailModal')?.classList.add('hidden');
      renderAll();
    };

    function openExecPopup(topic) {
      const modal = document.getElementById('execDetailModal');
      const badgeEl = document.getElementById('execModalBadge');
      const titleEl = document.getElementById('execModalTitle');
      const rangeEl = document.getElementById('execModalRange');
      const kpiEl = document.getElementById('execModalKpiGrid');
      const insEl = document.getElementById('execModalInsightBox');
      const bodyEl = document.getElementById('execModalBody');
      const jumpBtn = document.getElementById('execModalJumpBtn');
      if (!modal) return;

      const agg = aggregate();
      const mbC = calcMbSplitCost(agg.mbChillAmt, agg.mbChillQ, agg.mbFrozAmt, agg.mbFrozQ);
      const tmC = calcTmCost(agg.tmAmt, agg.tmQ);
      const totAmt = agg.mbAmt + agg.tmAmt;
      const totQ = agg.mbQ + agg.tmQ;
      const totCm = mbC.cm + tmC.cm;
      const totCost = mbC.totCost + tmC.totCost;
      const cmRate = totAmt > 0 ? (totCm / totAmt * 100).toFixed(2) : '0.00';

      rangeEl.textContent = `조회구간: ${DATA.dates[state.startIdx]} ~ ${DATA.dates[state.endIdx]}`;
      jumpBtn.classList.add('hidden');

      const setJump = (_navTarget, _btnLabel) => {
        jumpBtn.classList.add('hidden');
      };

      const makeKpis = items => items.map(([lbl, val, sub, col]) => `
        <div class="p-3 rounded-xl bg-[var(--background)] border border-[var(--border)]">
          <div class="text-[var(--muted-foreground)] font-semibold">${lbl}</div>
          <div class="text-lg md:text-xl font-extrabold tabular-nums mt-1" style="${col ? `color:${col}` : ''}">${val}</div>
          <div class="text-[var(--muted-foreground)] mt-0.5 tabular-nums">${sub}</div>
        </div>
      `).join('');

      if (topic === 'summary') {
        const mom = computeRecent30Momentum();
        const pareto = computeParetoList(agg);
        const diag = runDiagnostics();
        const activeDays = agg.daily.filter(d => (d.mb_amt + d.tm_amt) > 0).length;
        const topGainer = mom.gainers[0];
        const topPart = pareto.sorted[0];

        badgeEl.textContent = '경영진 핵심 요약';
        titleEl.textContent = '경영진 1분 핵심 성과 및 의사결정 요약';
        kpiEl.innerHTML = makeKpis([
          ['합산 출고매출', `${fmtInt(totAmt)}원`, `${fmtInt(totQ)}박스 · 가동 ${activeDays}일`, ''],
          ['순공헌이익 (차감후)', `${fmtInt(totCm)}원`, `공헌이익률 ${cmRate}%`, 'var(--success)'],
          ['핵심 파레토 집중도', `상위 ${pareto.count80}개 부위`, `전체 매출의 80% 견인`, 'var(--chart-1)'],
          ['운영 점검 리스크', `${diag.stalledList.length + diag.dropList.length}건`, `클레임/반품 ${diag.claims.length}건`, 'var(--warning)']
        ]);
        insEl.innerHTML = `
          <div class="font-extrabold text-[var(--primary)]">핵심 브리핑 3줄 요약</div>
          <div>1. <b>[수익 건전성]</b> 미트박스(${fmtEok(mbC.cm)}, ${(agg.mbAmt > 0 ? mbC.cm/agg.mbAmt*100 : 0).toFixed(2)}%)와 탑미트(${fmtEok(tmC.cm)}, ${(agg.tmAmt > 0 ? tmC.cm/agg.tmAmt*100 : 0).toFixed(2)}%) 합산 <b>${fmtInt(totCm)}원(${cmRate}%)</b>의 순공헌이익을 창출했습니다.</div>
          <div>2. <b>[주력 & 성장 동력]</b> 최대 매출 부위는 <b>${topPart ? topPart.part : '-'}</b>(${topPart ? fmtEok(topPart.amt) : '-'})이며, 최근 ${mom.winDays || 30}일 최고 성장 부위는 <b>${topGainer ? `${topGainer.part} (+${fmtMan(topGainer.diff)}원)` : '-'}</b>입니다.</div>
          <div>3. <b>[즉시 관리 포인트]</b> 장기 미출고(${diag.stalledList.length}품목) 및 급감 주의(${diag.dropList.length}품목)에 대한 프로모션·단가 조정이 권장됩니다.</div>
        `;
        bodyEl.innerHTML = `
          <div class="font-bold mb-1.5">상위 TOP 7 핵심 캐시카우 부위 (클릭 시 차트 집중 필터)</div>
          <div class="overflow-x-auto"><table class="w-full border-collapse tabular-nums">
            <thead><tr class="border-b border-[var(--border)] text-[var(--muted-foreground)]"><th class="py-2 px-2 text-left">순위 · 부위명</th><th class="py-2 px-2 text-right">출고매출</th><th class="py-2 px-2 text-right">순공헌이익</th><th class="py-2 px-2 text-right">매출점유</th><th class="py-2 px-2 text-center">차트필터</th></tr></thead>
            <tbody>${pareto.sorted.slice(0, 7).map((it, i) => `
              <tr class="border-b border-[var(--border)] hover:bg-[var(--secondary)]">
                <td class="py-2 px-2 font-bold">${i + 1}. ${it.part}</td>
                <td class="py-2 px-2 text-right">${fmtInt(it.amt)}원</td>
                <td class="py-2 px-2 text-right font-bold" style="color:var(--success)">${fmtInt(it.cm)}원</td>
                <td class="py-2 px-2 text-right">${it.sharePct.toFixed(1)}% (누적 ${it.cumPct.toFixed(1)}%)</td>
                <td class="py-2 px-2 text-center"><button onclick="window.__applyExecPartFilter('${it.part.replace(/'/g, "\\'")}')" class="px-2 py-0.5 rounded bg-[var(--primary)] text-[var(--primary-foreground)] font-bold">집중보기</button></td>
              </tr>`).join('')}</tbody>
          </table></div>
        `;
        setJump('actions', '10. 대응방안 제안 이동 →');
      } else if (topic === 'waterfall') {
        badgeEl.textContent = '손익 상세 명세';
        titleEl.textContent = '총매출 → 수수료·보관운임 차감 → 순공헌이익 상세 명세';
        kpiEl.innerHTML = makeKpis([
          ['총 출고매출', `${fmtInt(totAmt)}원`, `${fmtInt(totQ)}박스`, ''],
          ['총 판매수수료 차감', `-${fmtInt(mbC.comm + tmC.comm)}원`, `미트박스 ${state.mbCommPct}% · 탑미트 ${state.tmCommPct}%`, 'var(--error)'],
          ['총 보관·운임 차감', `-${fmtInt(mbC.boxCost + tmC.boxCost)}원`, `냉장${state.mbChillBoxFee}·냉동${state.mbFrozBoxFee} / 탑미트${fmtInt(state.tmBoxFee)}`, 'var(--warning)'],
          ['최종 순공헌이익', `${fmtInt(totCm)}원`, `이익률 ${cmRate}%`, 'var(--success)']
        ]);
        insEl.innerHTML = `
          <div>• <b>미트박스</b>: 매출 ${fmtInt(agg.mbAmt)}원에서 수수료(-${fmtInt(mbC.comm)}원) 및 냉장보관비(-${fmtInt(mbC.chillBoxCost)}원)·냉동보관비(-${fmtInt(mbC.frozBoxCost)}원) 제외 후 <b>${fmtInt(mbC.cm)}원 (${(agg.mbAmt>0?mbC.cm/agg.mbAmt*100:0).toFixed(2)}%)</b> 확보</div>
          <div>• <b>탑미트</b>: 매출 ${fmtInt(agg.tmAmt)}원에서 수수료(-${fmtInt(tmC.comm)}원) 및 박스운임(-${fmtInt(tmC.boxCost)}원) 제외 후 <b>${fmtInt(tmC.cm)}원 (${(agg.tmAmt>0?tmC.cm/agg.tmAmt*100:0).toFixed(2)}%)</b> 확보</div>
          <div>• <b>1박스 평균 순공헌</b>: 미트박스 <b>${agg.mbQ>0?fmtInt(mbC.cm/agg.mbQ):0}원/박스</b> vs 탑미트 <b>${agg.tmQ>0?fmtInt(tmC.cm/agg.tmQ):0}원/박스</b></div>
        `;
        bodyEl.innerHTML = `
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3 tabular-nums">
            <div class="p-3.5 rounded-xl bg-[var(--background)] border border-[var(--border)] space-y-1.5">
              <div class="font-extrabold" style="color:var(--chart-1)">● 미트박스 손익 브릿지</div>
              <div class="flex justify-between"><span>출고매출 (${fmtInt(agg.mbQ)}박스)</span><b>${fmtInt(agg.mbAmt)}원</b></div>
              <div class="flex justify-between"><span>판매수수료 (${state.mbCommPct}%)</span><b style="color:var(--error)">-${fmtInt(mbC.comm)}원</b></div>
              <div class="flex justify-between"><span>냉장 보관비 (${fmtInt(agg.mbChillQ)}박스 × ${state.mbChillBoxFee}원)</span><b style="color:var(--warning)">-${fmtInt(mbC.chillBoxCost)}원</b></div>
              <div class="flex justify-between"><span>냉동 보관비 (${fmtInt(agg.mbFrozQ)}박스 × ${state.mbFrozBoxFee}원)</span><b style="color:var(--warning)">-${fmtInt(mbC.frozBoxCost)}원</b></div>
              <div class="flex justify-between pt-1.5 border-t border-[var(--border)] font-extrabold"><span>미트박스 순공헌이익</span><span style="color:var(--success)">${fmtInt(mbC.cm)}원</span></div>
            </div>
            <div class="p-3.5 rounded-xl bg-[var(--background)] border border-[var(--border)] space-y-1.5">
              <div class="font-extrabold" style="color:var(--chart-2)">● 탑미트 손익 브릿지</div>
              <div class="flex justify-between"><span>출고매출 (${fmtInt(agg.tmQ)}박스)</span><b>${fmtInt(agg.tmAmt)}원</b></div>
              <div class="flex justify-between"><span>판매수수료 (${state.tmCommPct}%)</span><b style="color:var(--error)">-${fmtInt(tmC.comm)}원</b></div>
              <div class="flex justify-between"><span>박스당 운임 (${fmtInt(agg.tmQ)}박스 × ${fmtInt(state.tmBoxFee)}원)</span><b style="color:var(--warning)">-${fmtInt(tmC.boxCost)}원</b></div>
              <div class="flex justify-between pt-1.5 border-t border-[var(--border)] font-extrabold"><span>탑미트 순공헌이익</span><span style="color:var(--success)">${fmtInt(tmC.cm)}원</span></div>
            </div>
          </div>
        `;
        setJump('profit', '2. 플랫폼별 공헌이익 시뮬레이터 이동 →');
      } else if (topic === 'momentum') {
        const mom = computeRecent30Momentum();
        badgeEl.textContent = '최근 30일 증감 진단';
        titleEl.textContent = `최근 ${mom.winDays || 30}일 급성장(▲) vs 급감(▼) 품목 비교 진단`;
        kpiEl.innerHTML = makeKpis([
          ['비교 최근구간', mom.curRange, `직전구간: ${mom.prevRange}`, ''],
          ['매출 상승 품목', `${mom.gainers.length}개 부위`, mom.gainers[0] ? `최고: ${mom.gainers[0].part}` : '-', 'var(--success)'],
          ['매출 하락 품목', `${mom.decliners.length}개 부위`, mom.decliners[0] ? `최대하락: ${mom.decliners[0].part}` : '-', 'var(--error)'],
          ['최대 상승폭', mom.gainers[0] ? `+${fmtMan(mom.gainers[0].diff)}원` : '-', mom.gainers[0] ? `+${mom.gainers[0].pct.toFixed(1)}%` : '-', 'var(--chart-1)']
        ]);
        insEl.innerHTML = `
          <div>• <b>급성장 품목</b>은 재고 결품이 발생하지 않도록 원료육 배정량을 선제 확보하세요.</div>
          <div>• <b>급감 품목</b>은 경쟁사 단가 인하 또는 품절 여부를 즉시 점검하고 묶음 프로모션을 검토하세요.</div>
        `;
        bodyEl.innerHTML = `
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3 tabular-nums">
            <div>
              <div class="font-extrabold mb-1.5" style="color:var(--success)">▲ 급성장 TOP 6 부위</div>
              <table class="w-full border-collapse"><tbody>${mom.gainers.slice(0, 6).map(x => `
                <tr class="border-b border-[var(--border)] hover:bg-[var(--secondary)] cursor-pointer" onclick="window.__applyExecPartFilter('${x.part.replace(/'/g, "\\'")}')">
                  <td class="py-1.5 px-2 font-bold">${x.part}</td>
                  <td class="py-1.5 px-2 text-right">${fmtMan(x.curAmt)}원</td>
                  <td class="py-1.5 px-2 text-right font-bold" style="color:var(--success)">+${fmtMan(x.diff)}원 (+${x.pct.toFixed(0)}%)</td>
                </tr>`).join('')}</tbody></table>
            </div>
            <div>
              <div class="font-extrabold mb-1.5" style="color:var(--error)">▼ 하락 주의 TOP 6 부위</div>
              <table class="w-full border-collapse"><tbody>${mom.decliners.slice(0, 6).map(x => `
                <tr class="border-b border-[var(--border)] hover:bg-[var(--secondary)] cursor-pointer" onclick="window.__applyExecPartFilter('${x.part.replace(/'/g, "\\'")}')">
                  <td class="py-1.5 px-2 font-bold">${x.part}</td>
                  <td class="py-1.5 px-2 text-right">${fmtMan(x.curAmt)}원</td>
                  <td class="py-1.5 px-2 text-right font-bold" style="color:var(--error)">${fmtMan(x.diff)}원 (${x.pct.toFixed(0)}%)</td>
                </tr>`).join('')}</tbody></table>
            </div>
          </div>
        `;
        setJump('issues', '9. 이슈사항 이동 →');
      } else if (topic === 'pareto') {
        const p = computeParetoList(agg);
        badgeEl.textContent = '주력 품목 순위';
        titleEl.textContent = '파레토(80/20) 매출 집중도 및 A·B·C 등급 분류';
        kpiEl.innerHTML = makeKpis([
          ['전체 가동 부위', `${p.totalParts}개 부위`, `총매출 ${fmtEok(p.grand)}`, ''],
          ['A등급 (매출 80% 핵심)', `${p.count80}개 부위`, `전체의 ${(p.totalParts>0?p.count80/p.totalParts*100:0).toFixed(0)}%가 80% 견인`, 'var(--chart-1)'],
          ['1위 주력 부위', p.sorted[0]?.part || '-', p.sorted[0] ? `${fmtEok(p.sorted[0].amt)} (${p.sorted[0].sharePct.toFixed(1)}%)` : '-', 'var(--success)'],
          ['하위 C등급 롱테일', `${p.sorted.filter(x => x.grade.startsWith('C')).length}개 부위`, '누적 95%~100% 구간', 'var(--muted-foreground)']
        ]);
        insEl.innerHTML = `<div>• 상위 <b>${p.count80}개 핵심 부위(A등급)</b>의 결품 방지가 온라인팀 전체 매출 목표 달성의 핵심 레버리지입니다. 행 클릭 시 해당 품목으로 차트가 필터링됩니다.</div>`;
        bodyEl.innerHTML = `
          <div class="overflow-x-auto max-h-[300px] thin-scroll"><table class="w-full border-collapse tabular-nums">
            <thead><tr class="border-b border-[var(--border)] text-[var(--muted-foreground)]"><th class="py-1.5 px-2 text-left">순위 · 부위</th><th class="py-1.5 px-2 text-center">등급</th><th class="py-1.5 px-2 text-right">출고매출</th><th class="py-1.5 px-2 text-right">순공헌이익</th><th class="py-1.5 px-2 text-right">개별비중</th><th class="py-1.5 px-2 text-right">누적비중</th></tr></thead>
            <tbody>${p.sorted.map((it, idx) => `
              <tr class="border-b border-[var(--border)] hover:bg-[var(--secondary)] cursor-pointer" onclick="window.__applyExecPartFilter('${it.part.replace(/'/g, "\\'")}')">
                <td class="py-1.5 px-2 font-bold">${idx + 1}. ${it.part}</td>
                <td class="py-1.5 px-2 text-center font-semibold">${it.grade}</td>
                <td class="py-1.5 px-2 text-right">${fmtInt(it.amt)}원</td>
                <td class="py-1.5 px-2 text-right" style="color:var(--success)">${fmtInt(it.cm)}원</td>
                <td class="py-1.5 px-2 text-right">${it.sharePct.toFixed(1)}%</td>
                <td class="py-1.5 px-2 text-right font-bold">${it.cumPct.toFixed(1)}%</td>
              </tr>`).join('')}</tbody>
          </table></div>
        `;
        setJump('items', '3. 품목별 분석 이동 →');
      } else if (topic === 'donut') {
        const chillAmt = agg.mbChillAmt + agg.tmChillAmt;
        const frozAmt = agg.mbFrozAmt + agg.tmFrozAmt;
        badgeEl.textContent = '채널 · 보관상태 비중';
        titleEl.textContent = '플랫폼 × 냉장·냉동 4분할 매출·수량 매트릭스';
        kpiEl.innerHTML = makeKpis([
          ['미트박스 냉장', fmtEok(agg.mbChillAmt), `${fmtInt(agg.mbChillQ)}박스 · 보관 329원/박스`, 'var(--chart-1)'],
          ['미트박스 냉동', fmtEok(agg.mbFrozAmt), `${fmtInt(agg.mbFrozQ)}박스 · 보관 152원/박스`, 'var(--chart-4)'],
          ['탑미트 냉장', fmtEok(agg.tmChillAmt), `${fmtInt(agg.tmChillQ)}박스 · 비중 ${(agg.tmAmt>0?agg.tmChillAmt/agg.tmAmt*100:0).toFixed(1)}%`, 'var(--chart-2)'],
          ['탑미트 냉동', fmtEok(agg.tmFrozAmt), `${fmtInt(agg.tmFrozQ)}박스 · 비중 ${(agg.tmAmt>0?agg.tmFrozAmt/agg.tmAmt*100:0).toFixed(1)}%`, 'var(--muted-foreground)']
        ]);
        insEl.innerHTML = `
          <div>• 전체 매출 중 <b>냉장 비중은 ${(totAmt>0?chillAmt/totAmt*100:0).toFixed(1)}%(${fmtEok(chillAmt)})</b>, <b>냉동 비중은 ${(totAmt>0?frozAmt/totAmt*100:0).toFixed(1)}%(${fmtEok(frozAmt)})</b>입니다.</div>
          <div>• 탑미트는 냉장 중심 고단가 출고 구조이며, 미트박스는 냉장·냉동 병행 대량 물류 채널로 작동하고 있습니다.</div>
        `;
        bodyEl.innerHTML = `<div class="text-[var(--muted-foreground)]">상단 필터 바에서 [냉장] 또는 [냉동]을 선택하면 전체 9대 차트가 해당 보관 조건 기준으로 즉시 재산출됩니다.</div>`;
        setJump('keeping', '4. 보관방법 분석 이동 →');
      } else if (topic === 'category') {
        const g0Kg = (agg.gradeStats[0]?.kg || 0) + (agg.gradeStats[2]?.kg || 0);
        const g0Amt = (agg.gradeStats[0]?.amt || 0) + (agg.gradeStats[2]?.amt || 0);
        const g1Kg = (agg.gradeStats[1]?.kg || 0) + (agg.gradeStats[3]?.kg || 0);
        const g1Amt = (agg.gradeStats[1]?.amt || 0) + (agg.gradeStats[3]?.amt || 0);
        badgeEl.textContent = '부위군 · 원료돈 비교';
        titleEl.textContent = '5대 부위군 및 원료돈(일반 한돈 vs 암퇘지) 단가 경쟁력';
        kpiEl.innerHTML = makeKpis([
          ['일반(한돈) 매출', fmtEok(g0Amt), `평균 ${g0Kg>0?fmtInt(g0Amt/g0Kg):0}원/kg`, 'var(--chart-1)'],
          ['암퇘지 전용 매출', fmtEok(g1Amt), `평균 ${g1Kg>0?fmtInt(g1Amt/g1Kg):0}원/kg`, 'var(--success)'],
          ['암퇘지 매출 비중', `${(totAmt>0?g1Amt/totAmt*100:0).toFixed(1)}%`, `${fmtKg(g1Kg)}kg 출고`, 'var(--chart-2)'],
          ['kg당 단가 격차', `${g0Kg>0&&g1Kg>0?fmtInt(g1Amt/g1Kg - g0Amt/g0Kg):0}원/kg`, '암퇘지 대비 일반 단가차', '']
        ]);
        insEl.innerHTML = `<div>• 구이류(삼겹·목심)와 암퇘지 전용 라인업이 전체 수익성의 중추 역할을 수행하며, 정육·부산물의 균형 소진이 도체 수율 방어의 핵심입니다.</div>`;
        bodyEl.innerHTML = '';
        setJump('items', '3. 품목별 분석 이동 →');
      } else if (topic === 'risk') {
        const diag = runDiagnostics();
        const claimTot = Math.abs(diag.boxRetAmt || 0) + Math.abs(diag.wDedAmt || 0);
        badgeEl.textContent = '운영 리스크 점검';
        titleEl.textContent = '장기 미출고 · 매출 급감 · 반품/클레임 즉시 점검 리포트';
        kpiEl.innerHTML = makeKpis([
          ['장기 미출고(14일+)', `${diag.stalledList.length}개 품목`, '재고 체화/품절 점검', 'var(--warning)'],
          ['최근 매출 급감', `${diag.dropList.length}개 품목`, '직전 기간 대비 급락', 'var(--error)'],
          ['반품·차감 클레임', `${diag.claims.length}건`, `차감액 -${fmtInt(claimTot)}원`, 'var(--chart-2)'],
          ['저단가 물류 주의', `${(diag.lowBoxItems || []).length}개 품목`, `${fmtInt(diag.lowBoxQ || 0)}박스 출고`, '']
        ]);
        insEl.innerHTML = `<div>• 반품·차감 내역(박스반품 ${diag.boxRetCnt}건 / 중량차감 ${diag.wDedCnt}건)과 14일 이상 출고가 멈춘 품목을 우선 점검하여 냉동 전환 감가 및 클레임 손실을 예방하세요.</div>`;
        bodyEl.innerHTML = `
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3 tabular-nums">
            <div class="p-3 rounded-xl bg-[var(--background)] border border-[var(--border)]">
              <div class="font-bold mb-1.5" style="color:var(--warning)">● 장기 미출고 상위 품목</div>
              ${diag.stalledList.slice(0, 6).map(s => `<div class="flex justify-between py-1 border-b border-[var(--border)]"><span>${s.part} [${s.keep}]</span><b>${s.gapDays}일 경과</b></div>`).join('') || '<div>해당 없음</div>'}
            </div>
            <div class="p-3 rounded-xl bg-[var(--background)] border border-[var(--border)]">
              <div class="font-bold mb-1.5" style="color:var(--error)">● 최근 매출 급감 상위 품목</div>
              ${diag.dropList.slice(0, 6).map(d => `<div class="flex justify-between py-1 border-b border-[var(--border)]"><span>${d.part} [${d.keep}]</span><b style="color:var(--error)">${d.pct.toFixed(1)}% (${fmtMan(d.diff)}원)</b></div>`).join('') || '<div>해당 없음</div>'}
            </div>
          </div>
        `;
        setJump('issues', '9. 이슈사항 전체 보기 →');
      } else {
        // trend, butterfly, bubble, weekday general detail popup
        const buckets = buildChartBuckets(agg.daily);
        badgeEl.textContent = '상세 수치 명세';
        titleEl.textContent = topic === 'trend'
          ? '기간별 매출 · 박스 · 순공헌이익 상세 내역'
          : topic === 'butterfly'
          ? '미트박스 vs 탑미트 주력 품목 채널별 실적 비교'
          : topic === 'bubble'
          ? '품목별 출고중량 × kg당 순공헌이익 포지셔닝 명세'
          : '요일별 출고 패턴 및 배송수단별 상세 명세';

        kpiEl.innerHTML = makeKpis([
          ['합산 출고매출', `${fmtInt(totAmt)}원`, `${fmtInt(totQ)}박스`, ''],
          ['미트박스 순공헌', `${fmtInt(mbC.cm)}원`, `${fmtInt(agg.mbQ)}박스`, 'var(--chart-1)'],
          ['탑미트 순공헌', `${fmtInt(tmC.cm)}원`, `${fmtInt(agg.tmQ)}박스`, 'var(--chart-2)'],
          ['평균 kg당 순공헌', `${(agg.mbKg+agg.tmKg)>0?fmtInt(totCm/(agg.mbKg+agg.tmKg)):0}원/kg`, `총 ${fmtKg(agg.mbKg+agg.tmKg)}kg`, 'var(--success)']
        ]);
        insEl.innerHTML = `<div>• 아래 상세 표의 품목 행을 클릭하면 해당 품목 기준으로 9대 차트가 즉시 집중 필터링됩니다.</div>`;

        if (topic === 'trend') {
          bodyEl.innerHTML = `
            <div class="overflow-x-auto max-h-[300px] thin-scroll"><table class="w-full border-collapse tabular-nums">
              <thead><tr class="border-b border-[var(--border)] text-[var(--muted-foreground)]"><th class="py-1.5 px-2 text-left">구간</th><th class="py-1.5 px-2 text-right">합산매출</th><th class="py-1.5 px-2 text-right">합산순공헌</th><th class="py-1.5 px-2 text-right" style="color:var(--chart-1)">미트박스 매출</th><th class="py-1.5 px-2 text-right" style="color:var(--chart-2)">탑미트 매출</th></tr></thead>
              <tbody>${[...buckets].reverse().map(b => {
                const bCm = calcMbBucketCost(b).cm + calcTmCost(b.tm_amt, b.tm_q).cm;
                return `<tr class="border-b border-[var(--border)]"><td class="py-1.5 px-2 font-bold">${b.tableLabel}</td><td class="py-1.5 px-2 text-right font-bold">${fmtInt(b.mb_amt+b.tm_amt)}원</td><td class="py-1.5 px-2 text-right" style="color:var(--success)">${fmtInt(bCm)}원</td><td class="py-1.5 px-2 text-right">${fmtInt(b.mb_amt)}원</td><td class="py-1.5 px-2 text-right">${fmtInt(b.tm_amt)}원</td></tr>`;
              }).join('')}</tbody>
            </table></div>
          `;
        } else {
          const sortedPk = [...agg.partKeepList].filter(x => x.tot_amt > 0).sort((a, b) => b.tot_cm - a.tot_cm);
          bodyEl.innerHTML = `
            <div class="overflow-x-auto max-h-[300px] thin-scroll"><table class="w-full border-collapse tabular-nums">
              <thead><tr class="border-b border-[var(--border)] text-[var(--muted-foreground)]"><th class="py-1.5 px-2 text-left">품목 [보관]</th><th class="py-1.5 px-2 text-right">출고중량</th><th class="py-1.5 px-2 text-right">합산매출</th><th class="py-1.5 px-2 text-right">순공헌이익</th><th class="py-1.5 px-2 text-right">kg당 순공헌</th></tr></thead>
              <tbody>${sortedPk.slice(0, 15).map(it => `
                <tr class="border-b border-[var(--border)] hover:bg-[var(--secondary)] cursor-pointer" onclick="window.__applyExecPartFilter('${it.part.replace(/'/g, "\\'")}')">
                  <td class="py-1.5 px-2 font-bold">${it.part} [${it.keep}]</td>
                  <td class="py-1.5 px-2 text-right">${fmtKg(it.tot_kg)}kg</td>
                  <td class="py-1.5 px-2 text-right">${fmtInt(it.tot_amt)}원</td>
                  <td class="py-1.5 px-2 text-right font-bold" style="color:var(--success)">${fmtInt(it.tot_cm)}원</td>
                  <td class="py-1.5 px-2 text-right">${it.tot_kg>0?fmtInt(it.tot_cm/it.tot_kg):0}원/kg</td>
                </tr>`).join('')}</tbody>
            </table></div>
          `;
          setJump('items', '3. 품목별 분석 이동 →');
        }
      }

      modal.classList.remove('hidden');
    }

    function bindExecPopups() {
      const modal = document.getElementById('execDetailModal');
      document.querySelectorAll('[data-exec-pop]').forEach(el => {
        el.addEventListener('click', e => {
          e.stopPropagation();
          openExecPopup(el.getAttribute('data-exec-pop'));
        });
      });
      document.getElementById('execModalCloseBtn')?.addEventListener('click', () => modal?.classList.add('hidden'));
      modal?.addEventListener('click', e => {
        if (e.target === modal) modal.classList.add('hidden');
      });
      window.addEventListener('keydown', e => {
        if (e.key === 'Escape') modal?.classList.add('hidden');
      });
    }



    // ===============================================================
    // 한돈 도매 지육시세 (연간 · 월간 · 주간 · 일간)
    // ===============================================================
    const execCarcassState = {
      gran: 'DAY',     // 'YEAR' | 'MONTH' | 'WEEK' | 'DAY'
      preset: '1M',    // '1M' | '3M' | '2026' | '2025' | 'ALL'
      metric: 'ex',    // 'ex' | 'nat' | 'g1p' | 'g1' | 'g2' | 'ALL'
      hits: []
    };

    function shiftYmdMonths(isoDate, mBack) {
      const [y, m, d] = (isoDate || '2026-11-27').split('-').map(Number);
      const dt = new Date(y, (m || 1) - 1, d || 1);
      dt.setMonth(dt.getMonth() - mBack);
      const res = `${dt.getFullYear()}-${String(dt.getMonth() + 1).padStart(2, '0')}-${String(dt.getDate()).padStart(2, '0')}`;
      return res < '2024-01-01' ? '2024-01-01' : res;
    }

    function getExecCarcassRange(maxD) {
      const p = execCarcassState.preset;
      if (p === 'ALL') return ['2024-01-01', maxD];
      if (p === '2026' || p === '2025') {
        const e = `${p}-12-31`;
        return [`${p}-01-01`, e > maxD ? maxD : e];
      }
      if (p === '3M') return [shiftYmdMonths(maxD, 3), maxD];
      return [shiftYmdMonths(maxD, 1), maxD];
    }

    function getExecCarcassVal(r, mk) {
      const k = mk === 'ALL' ? 'ex' : (mk || 'ex');
      return Number(r[k] || r.ex || r.nat || r.g1 || 0);
    }

    function initExecCarcassControls() {
      document.querySelectorAll('.scgran-btn').forEach(btn => {
        btn.addEventListener('click', () => {
          const g = btn.dataset.scgran;
          execCarcassState.gran = g;
          if (g === 'YEAR') execCarcassState.preset = 'ALL';
          else if (g === 'MONTH' && (execCarcassState.preset === '1M' || execCarcassState.preset === '3M')) execCarcassState.preset = 'ALL';
          else if (g === 'WEEK' && execCarcassState.preset === '1M') execCarcassState.preset = '3M';
          else if (g === 'DAY' && execCarcassState.preset === 'ALL') execCarcassState.preset = '1M';
          renderExecCarcassSection();
        });
      });
      document.querySelectorAll('.scpreset-btn').forEach(btn => {
        btn.addEventListener('click', () => {
          const p = btn.dataset.scpreset;
          execCarcassState.preset = p;
          if (p === '1M' && (execCarcassState.gran === 'YEAR' || execCarcassState.gran === 'MONTH')) execCarcassState.gran = 'DAY';
          renderExecCarcassSection();
        });
      });
      document.getElementById('execCarcassMetricSel')?.addEventListener('change', e => {
        execCarcassState.metric = e.target.value || 'ex';
        renderExecCarcassSection();
      });

      const cv = document.getElementById('execCarcassCanvas');
      const tip = document.getElementById('execCarcassTip');
      if (cv && tip) {
        cv.addEventListener('mousemove', e => {
          const rect = cv.getBoundingClientRect();
          const mx = e.clientX - rect.left;
          const z = execCarcassState.hits.find(h => mx >= h.x && mx <= h.x + h.w);
          if (!z) { tip.classList.add('hidden'); return; }
          const b = z.b;
          tip.innerHTML = `
            <div class="font-extrabold border-b border-[var(--border)] pb-1 mb-1">${b.tipLabel}</div>
            <div class="flex justify-between gap-3"><span style="color:var(--primary)">● 제주제외 표준:</span><b>${fmtInt(b.ex)}원/kg</b></div>
            <div class="flex justify-between gap-3"><span>전국평균:</span><b>${fmtInt(b.nat)}원/kg</b></div>
            <div class="flex justify-between gap-3"><span style="color:var(--success)">1+등급:</span><b>${fmtInt(b.g1p)}원/kg</b></div>
            <div class="flex justify-between gap-3"><span style="color:var(--chart-2)">1등급:</span><b>${fmtInt(b.g1)}원/kg</b></div>
            <div class="flex justify-between gap-3 text-[var(--muted-foreground)]"><span>2등급:</span><b>${fmtInt(b.g2)}원/kg</b></div>
          `;
          tip.classList.remove('hidden');
          tip.style.left = Math.min(rect.width - 235, Math.max(8, mx - 90)) + 'px';
          tip.style.top = '10px';
        });
        cv.addEventListener('mouseleave', () => tip.classList.add('hidden'));
      }
    }

    function renderExecCarcassSection() {
      const sise = DATA.carcass_sise;
      const cv = document.getElementById('execCarcassCanvas');
      const kpiStrip = document.getElementById('execCarcassKpiStrip');
      const rangeBadge = document.getElementById('execCarcassRangeBadge');
      if (!cv || !kpiStrip) return;

      document.querySelectorAll('.scgran-btn').forEach(b => {
        const on = b.dataset.scgran === execCarcassState.gran;
        b.className = 'scgran-btn px-3 py-1 text-xs font-extrabold ' + (on ? 'neon-active-pill bg-[var(--primary)] text-[var(--primary-foreground)]' : 'bg-[var(--background)] text-[var(--muted-foreground)]');
      });
      document.querySelectorAll('.scpreset-btn').forEach(b => {
        const on = b.dataset.scpreset === execCarcassState.preset;
        b.className = 'scpreset-btn px-2.5 py-1 text-xs font-bold ' + (on ? 'neon-active-pill bg-[var(--primary)] text-[var(--primary-foreground)]' : 'bg-[var(--background)] text-[var(--muted-foreground)]');
      });
      const mSel = document.getElementById('execCarcassMetricSel');
      if (mSel) mSel.value = execCarcassState.metric;

      if (!sise || !sise.has_data || !Array.isArray(sise.daily_rows) || !sise.daily_rows.length) {
        kpiStrip.innerHTML = '<div class="col-span-4 py-4 text-center text-[var(--muted-foreground)]">지육시세 데이터 없음</div>';
        return;
      }

      const maxD = sise.max_date;
      const [sDate, eDate] = getExecCarcassRange(maxD);
      if (rangeBadge) rangeBadge.textContent = `${sDate} ~ ${eDate}`;

      const rows = sise.daily_rows.filter(r => r.d >= sDate && r.d <= eDate);
      const activeRows = rows.length ? rows : sise.daily_rows.slice(-30);
      const mk = execCarcassState.metric;
      const gran = execCarcassState.gran;

      const avgArr = arr => arr.length ? Math.round(arr.reduce((s, v) => s + v, 0) / arr.length) : 0;
      const bMap = new Map();
      activeRows.forEach(r => {
        let key, label, tipLabel;
        if (gran === 'YEAR') {
          key = String(r.y); label = `${r.y}년`; tipLabel = `${r.y}년 평균 (${r.d.slice(0,4)})`;
        } else if (gran === 'MONTH') {
          key = r.m; label = r.m.slice(2); tipLabel = `${r.m}월 평균`;
        } else if (gran === 'WEEK') {
          key = r.w; label = r.w.slice(2); tipLabel = `${r.w} 주간 평균`;
        } else {
          key = r.d; label = r.d.slice(5); tipLabel = `${r.d} (${getDayOfWeek(r.d)})`;
        }
        let b = bMap.get(key);
        if (!b) {
          b = { key, label, tipLabel, exL: [], natL: [], g1pL: [], g1L: [], g2L: [], vL: [], minD: r.d, maxD: r.d };
          bMap.set(key, b);
        }
        b.maxD = r.d;
        const vMain = getExecCarcassVal(r, mk);
        if (vMain > 0) b.vL.push(vMain);
        if (r.ex > 0) b.exL.push(r.ex);
        if (r.nat > 0) b.natL.push(r.nat);
        if (r.g1p > 0) b.g1pL.push(r.g1p);
        if (r.g1 > 0) b.g1L.push(r.g1);
        if (r.g2 > 0) b.g2L.push(r.g2);
      });

      const buckets = Array.from(bMap.values()).map(b => ({
        key: b.key,
        label: b.label,
        tipLabel: gran === 'WEEK' ? `${b.key} (${b.minD.slice(5)}~${b.maxD.slice(5)})` : b.tipLabel,
        val: avgArr(b.vL),
        ex: avgArr(b.exL),
        nat: avgArr(b.natL),
        g1p: avgArr(b.g1pL),
        g1: avgArr(b.g1L),
        g2: avgArr(b.g2L)
      })).filter(b => b.val > 0);

      const allRows = sise.daily_rows;
      const latestR = allRows[allRows.length - 1];
      const prevR = allRows.length >= 2 ? allRows[allRows.length - 2] : latestR;
      const latestVal = getExecCarcassVal(latestR, mk);
      const prevVal = getExecCarcassVal(prevR, mk);
      const diffLatest = latestVal - prevVal;

      let hiB = buckets[0] || { val: 0, label: '-' };
      let loB = buckets[0] || { val: 0, label: '-' };
      buckets.forEach(b => {
        if (b.val > hiB.val) hiB = b;
        if (b.val < loB.val) loB = b;
      });
      const periodAvg = avgArr(activeRows.map(r => getExecCarcassVal(r, mk)).filter(v => v > 0));
      const diffCol = diffLatest > 0 ? 'var(--error)' : (diffLatest < 0 ? 'var(--chart-1)' : 'var(--muted-foreground)');
      const diffSign = diffLatest > 0 ? '▲' : (diffLatest < 0 ? '▼' : '-');

      kpiStrip.innerHTML = `
        <div class="p-3 rounded-xl bg-[var(--background)] border border-[var(--border)]">
          <div class="text-[var(--muted-foreground)] font-bold">최근 시세 (${latestR.d})</div>
          <div class="text-base md:text-lg font-extrabold mt-0.5">${fmtInt(latestVal)}원/kg</div>
          <div class="font-bold mt-0.5" style="color:${diffCol}">${diffSign} ${fmtInt(Math.abs(diffLatest))}원 (직전일 대비)</div>
        </div>
        <div class="p-3 rounded-xl bg-[var(--background)] border border-[var(--border)]">
          <div class="text-[var(--muted-foreground)] font-bold">구간 평균</div>
          <div class="text-base md:text-lg font-extrabold mt-0.5" style="color:var(--primary)">${fmtInt(periodAvg)}원/kg</div>
          <div class="text-[var(--muted-foreground)] mt-0.5">${activeRows.length}일 기준</div>
        </div>
        <div class="p-3 rounded-xl bg-[var(--background)] border border-[var(--border)]">
          <div class="text-[var(--muted-foreground)] font-bold">구간 최고</div>
          <div class="text-base md:text-lg font-extrabold mt-0.5" style="color:var(--error)">${fmtInt(hiB.val)}원/kg</div>
          <div class="text-[var(--muted-foreground)] mt-0.5">${hiB.label}</div>
        </div>
        <div class="p-3 rounded-xl bg-[var(--background)] border border-[var(--border)]">
          <div class="text-[var(--muted-foreground)] font-bold">구간 최저</div>
          <div class="text-base md:text-lg font-extrabold mt-0.5" style="color:var(--success)">${fmtInt(loB.val)}원/kg</div>
          <div class="text-[var(--muted-foreground)] mt-0.5">${loB.label}</div>
        </div>
      `;

      const rect = cv.parentElement.getBoundingClientRect();
      if (rect.width <= 0 || rect.height <= 0 || !buckets.length) return;
      const dpr = window.devicePixelRatio || 1;
      cv.width = rect.width * dpr;
      cv.height = rect.height * dpr;
      const ctx = cv.getContext('2d');
      ctx.scale(dpr, dpr);
      const W = rect.width, H = rect.height;
      ctx.clearRect(0, 0, W, H);

      const c = getColors();
      const isDark = document.documentElement.classList.contains('dark');
      const allVals = mk === 'ALL'
        ? buckets.flatMap(b => [b.ex, b.g1p, b.g1, b.g2]).filter(v => v > 0)
        : buckets.map(b => b.val).filter(v => v > 0);
      const rawMin = Math.min(...allVals);
      const rawMax = Math.max(...allVals);
      const padSpan = Math.max(200, (rawMax - rawMin) * 0.22);
      const yMin = Math.max(0, Math.floor((rawMin - padSpan) / 100) * 100);
      const yMax = Math.ceil((rawMax + padSpan) / 100) * 100;

      const padL = 70, padR = 20, padT = 22, padB = 36;
      const plotW = W - padL - padR, plotH = H - padT - padB;
      const toY = v => padT + plotH - ((v - yMin) / Math.max(1, yMax - yMin)) * plotH;

      ctx.strokeStyle = c.border;
      ctx.lineWidth = 1;
      ctx.fillStyle = c.muted;
      ctx.font = 'bold 13px Malgun Gothic, sans-serif';
      ctx.textAlign = 'right';
      for (let i = 0; i <= 4; i++) {
        const v = yMin + (yMax - yMin) * (i / 4);
        const y = toY(v);
        ctx.beginPath(); ctx.moveTo(padL, y); ctx.lineTo(W - padR, y); ctx.stroke();
        ctx.fillText(fmtInt(v), padL - 8, y + 4);
      }

      const n = buckets.length;
      const step = plotW / Math.max(1, n);
      const labelStep = Math.max(1, Math.ceil(n / 13));
      execCarcassState.hits = [];

      buckets.forEach((b, i) => {
        execCarcassState.hits.push({ x: padL + step * i, w: step, b });
        if (i % labelStep === 0 || i === n - 1) {
          ctx.fillStyle = c.muted;
          ctx.font = 'bold 13px Malgun Gothic, sans-serif';
          ctx.textAlign = 'center';
          ctx.fillText(b.label, padL + step * i + step / 2, H - 9);
        }
      });

      if (mk === 'ALL') {
        const series = [
          { key: 'g1p', col: isDark ? '#34d399' : '#047857' },
          { key: 'g1', col: isDark ? '#fbbf24' : '#d97706' },
          { key: 'ex', col: isDark ? '#38bdf8' : '#1d4ed8' },
          { key: 'g2', col: isDark ? '#94a3b8' : '#64748b' }
        ];
        series.forEach(sr => {
          const pts = buckets.map((b, i) => ({ x: padL + step * i + step / 2, y: toY(b[sr.key] || b.ex) }));
          drawSmoothSpline(ctx, pts, padT + plotH, [[0, sr.col], [1, sr.col]], null);
        });
        return;
      }

      if (gran === 'YEAR' || n <= 16) {
        const barCol = isDark ? '#38bdf8' : '#1e3a8a';
        buckets.forEach((b, i) => {
          const bw = Math.min(48, Math.max(8, step * 0.56));
          const bx = padL + step * i + (step - bw) / 2;
          const yTop = toY(b.val);
          const bh = padT + plotH - yTop;
          drawNeonVerticalBar(ctx, bx, yTop, bw, bh, barCol, barCol, true);
          ctx.fillStyle = isDark ? '#f8fafc' : '#0f172a';
          ctx.font = 'bold 12.5px Malgun Gothic, sans-serif';
          ctx.textAlign = 'center';
          ctx.fillText(fmtInt(b.val), bx + bw / 2, yTop - 6);
        });
      } else {
        const lineCol = isDark ? '#38bdf8' : '#1d4ed8';
        const areaCol = isDark ? 'rgba(56,189,248,0.18)' : 'rgba(29,78,216,0.12)';
        const pts = buckets.map((b, i) => ({ x: padL + step * i + step / 2, y: toY(b.val) }));
        drawSmoothSpline(ctx, pts, padT + plotH, [[0, lineCol], [1, lineCol]], areaCol);
      }
    }

    // ===============================================================
    // 구매자 지역 분포 (대한민국 17개 시·도 지도 + 시·도/시·군·구 순위)
    // ===============================================================
    const KOREA_PROVINCE_PATHS = {"서울":{"d":"M150.9,129.8L153.5,131.3L154.6,130.3L157.7,131.0L157.4,135.6L159.1,136.3L158.4,138.7L159.7,139.2L159.6,141.8L158.1,144.1L158.5,146.1L165.2,143.3L165.8,147.4L163.9,147.4L161.9,150.8L162.0,152.0L163.7,152.5L162.1,155.5L157.5,157.5L154.9,160.6L152.1,159.5L151.9,156.5L150.2,157.7L149.2,156.2L145.1,159.5L143.2,159.8L142.2,158.2L139.9,160.0L136.8,153.2L134.6,155.5L131.7,155.4L132.5,153.8L131.6,152.9L132.9,151.5L132.4,147.9L129.9,148.4L127.1,146.2L130.5,142.5L130.6,140.5L135.3,144.3L137.4,143.6L138.3,141.8L139.6,142.3L140.7,137.0L140.1,135.5L141.9,135.9L144.0,134.4L145.0,137.8L147.4,137.0L147.0,134.7L148.3,133.5L148.1,132.0L150.9,129.8Z","ax":162,"ay":146,"lx":82,"ly":86},"부산":{"d":"M317.5,427.3L318.0,431.2L319.1,430.7L319.6,432.7L317.6,438.8L316.5,437.1L317.4,436.0L315.3,434.8L316.3,434.2L314.6,432.0L315.2,431.2L314.0,431.4L314.0,430.5L317.8,429.4L315.9,428.7L317.5,427.3ZM329.5,431.8L329.3,425.4L327.1,429.1L327.1,424.9L326.9,426.9L323.6,428.5L324.6,424.1L323.9,423.8L322.6,428.5L321.3,428.3L321.4,427.4L318.4,428.2L316.8,426.4L318.7,425.4L318.4,423.5L315.0,421.3L314.3,419.4L317.4,419.8L320.4,418.3L321.8,420.3L322.4,416.7L321.3,414.5L322.1,413.6L324.9,412.1L325.9,412.8L327.7,411.6L332.4,411.1L334.5,406.3L337.7,406.3L338.7,403.9L340.1,404.4L343.3,402.8L345.7,397.5L344.2,395.5L349.5,397.5L351.6,395.7L351.7,393.2L353.3,394.3L357.8,393.4L359.3,395.9L359.1,398.6L361.0,399.2L361.5,400.6L361.3,399.9L360.9,401.2L359.6,400.3L357.7,401.1L356.9,406.2L354.9,407.5L356.6,407.9L356.7,409.4L355.4,412.3L354.3,411.9L354.0,416.3L351.7,417.1L350.1,419.9L348.2,419.4L347.1,420.3L347.4,419.5L345.6,419.0L345.7,419.9L344.1,420.2L343.3,422.4L344.2,422.5L343.7,423.3L344.5,422.3L345.1,425.0L343.4,427.1L343.5,426.0L342.1,426.9L341.9,425.1L339.3,425.1L340.1,424.2L339.3,422.8L338.5,424.1L338.1,423.2L337.5,425.6L335.7,426.6L334.8,431.4L333.5,427.7L332.6,428.5L333.9,431.9L332.6,432.4L332.2,430.9L330.8,431.0L331.7,431.7L330.5,432.1L331.3,433.0L330.1,433.8L329.5,431.8Z","ax":356,"ay":418,"lx":418,"ly":428},"대구":{"d":"M305.3,321.7L308.1,323.1L309.9,326.5L309.0,331.5L310.9,333.5L311.3,336.8L310.3,339.8L307.6,339.8L308.0,342.2L306.4,343.3L307.2,345.6L304.0,347.4L305.2,351.2L304.1,355.3L298.6,357.5L297.6,353.3L293.2,353.5L289.8,356.3L290.4,358.4L287.9,360.7L287.7,364.7L282.2,364.7L280.9,366.4L275.4,368.2L278.1,365.4L278.0,363.9L274.5,360.5L273.5,357.3L279.4,358.2L281.0,357.1L281.0,354.9L276.4,350.9L279.4,345.6L284.6,345.6L285.6,344.6L285.5,343.0L282.6,341.0L276.4,340.3L277.9,334.9L283.1,330.0L285.0,330.9L284.2,334.9L286.3,335.2L287.2,336.5L290.4,330.9L289.8,325.8L292.1,328.0L292.4,326.7L296.7,325.1L298.1,322.8L305.3,321.7Z","ax":306,"ay":342,"lx":308,"ly":342},"인천":{"d":"M66.6,178.5L67.5,181.3L68.5,180.8L69.5,182.4L71.9,183.0L69.8,184.2L70.3,185.1L67.4,185.7L65.6,183.2L64.4,184.2L66.6,178.5ZM101.1,181.7L99.0,184.0L96.4,183.0L96.6,178.3L97.8,178.6L100.0,176.7L101.6,177.2L102.9,180.2L100.5,180.6L101.1,181.7ZM103.0,149.0L104.2,148.6L108.6,150.8L110.3,153.8L103.3,156.4L97.4,161.6L95.2,161.4L93.2,158.7L91.8,159.9L90.2,159.1L90.9,158.5L89.5,156.8L89.8,155.5L91.2,155.7L95.2,152.8L100.5,152.6L102.2,151.7L103.0,149.0ZM117.1,136.8L120.7,138.8L121.6,140.8L125.3,142.0L126.0,143.4L127.4,142.5L129.8,143.2L127.1,146.2L126.7,150.5L125.0,151.5L125.1,154.0L128.4,155.7L128.6,157.7L127.6,160.8L126.1,161.3L123.2,165.9L119.8,165.4L120.8,165.8L117.9,169.6L115.8,169.9L116.9,170.3L113.2,169.9L112.9,171.1L110.2,171.1L111.6,169.9L110.4,169.1L115.5,169.1L113.9,169.9L116.0,169.9L116.7,169.2L115.9,169.0L117.0,168.9L112.9,165.5L112.3,161.1L115.0,160.9L115.1,161.9L115.3,160.9L112.9,160.5L112.7,159.1L113.7,158.8L113.0,157.7L111.4,159.6L112.2,157.1L111.1,156.9L114.3,157.2L113.1,155.1L112.7,156.3L111.5,155.9L112.5,154.1L112.4,154.8L113.7,154.3L112.9,153.9L114.4,153.4L115.4,154.5L114.5,153.3L115.7,153.0L115.6,152.0L112.4,153.0L111.6,147.0L112.6,146.3L111.0,145.4L109.6,142.4L113.3,140.4L114.3,140.8L117.1,136.8ZM87.0,124.4L86.1,128.4L91.6,131.7L91.2,133.4L88.2,136.1L86.6,134.7L86.0,131.8L81.5,128.6L83.1,128.3L83.6,124.6L85.9,123.7L87.0,124.4ZM81.2,116.6L83.8,118.1L86.6,117.4L87.2,119.5L83.4,122.6L79.5,122.2L78.0,123.9L75.5,121.4L78.8,116.3L81.2,116.6ZM97.1,115.5L103.4,120.3L105.2,124.3L104.0,126.7L105.1,129.5L104.3,132.6L105.7,133.6L104.8,135.9L106.8,139.0L104.6,139.9L104.4,143.4L103.0,142.3L103.9,141.2L100.8,140.5L99.3,142.3L93.8,141.8L90.7,139.6L91.4,138.9L90.3,137.1L93.3,136.6L94.5,135.1L92.8,130.3L89.7,129.3L89.0,128.0L88.8,119.5L92.1,117.7L92.8,115.7L95.0,115.8L96.0,114.7L97.1,115.5Z","ax":132,"ay":156,"lx":56,"ly":152},"광주":{"d":"M127.0,408.3L126.2,410.7L130.9,412.6L137.7,408.8L142.3,408.7L145.7,414.3L145.0,415.5L145.8,416.8L148.9,416.0L150.9,418.0L149.6,419.7L149.9,423.2L147.8,425.0L147.8,426.7L145.8,427.3L144.4,429.2L142.6,429.0L141.6,427.1L138.9,428.6L135.5,428.6L130.9,431.7L130.0,430.6L128.2,431.5L127.3,430.2L126.3,430.8L126.1,429.9L127.8,429.5L124.2,424.6L118.3,425.6L116.7,423.8L116.9,421.1L116.1,420.8L118.6,417.9L116.9,415.5L119.0,415.8L119.9,413.0L121.4,413.9L122.8,413.3L124.6,408.7L127.0,408.3Z","ax":148,"ay":418,"lx":62,"ly":412},"대전":{"d":"M185.6,267.8L186.4,271.7L190.6,272.3L192.2,269.5L193.5,269.2L192.9,271.4L195.4,272.0L194.0,274.0L195.1,276.9L197.2,275.2L198.9,275.7L200.5,278.1L197.2,279.4L197.1,283.0L195.0,284.8L194.1,289.7L194.3,296.4L191.9,298.2L190.9,300.6L189.5,301.3L186.5,299.3L185.7,297.0L184.5,296.7L184.8,293.6L183.2,292.5L182.1,293.4L182.5,298.5L179.5,302.6L179.6,300.6L178.0,298.3L176.9,297.3L176.3,298.3L174.8,296.7L175.7,293.2L172.7,292.1L171.6,290.4L172.8,289.8L173.3,285.0L174.6,284.2L173.8,282.3L174.8,280.8L174.9,276.3L180.3,274.4L181.9,271.5L182.1,267.8L184.2,266.5L185.6,267.8Z","ax":200,"ay":282,"lx":206,"ly":296},"울산":{"d":"M348.0,355.9L352.6,355.3L354.9,357.3L357.0,357.6L357.1,362.6L360.6,364.2L361.4,362.6L363.5,362.4L365.9,360.1L374.8,363.3L374.0,365.7L376.0,368.3L376.1,370.8L375.0,371.6L375.1,377.5L373.8,377.3L373.8,378.3L374.8,377.7L374.6,379.5L373.2,379.2L374.2,380.3L373.1,381.3L374.3,381.5L370.8,383.7L371.0,381.3L368.0,376.2L367.6,377.8L368.9,378.6L369.0,380.4L366.8,380.0L368.3,380.5L369.4,383.0L368.9,382.2L367.9,384.8L366.8,385.0L367.3,385.7L363.8,382.2L365.6,386.4L366.5,386.5L365.9,387.3L367.4,386.3L367.8,388.4L365.8,388.8L366.9,390.2L365.1,394.8L366.6,396.8L364.2,396.9L361.8,400.1L359.1,398.6L359.3,395.9L357.8,393.4L353.3,394.3L351.8,393.3L353.5,390.9L351.5,387.5L348.6,388.3L344.5,384.7L342.9,380.8L338.1,378.9L338.4,376.8L334.3,377.9L332.8,377.3L332.3,374.6L331.5,375.2L330.7,374.0L335.1,370.9L335.4,367.5L333.5,366.8L335.2,365.1L336.7,365.5L337.6,363.4L340.8,364.2L339.5,362.2L340.4,358.5L345.9,356.3L346.4,354.9L348.0,355.9Z","ax":382,"ay":372,"lx":424,"ly":356},"세종":{"d":"M164.7,240.2L167.6,240.7L171.7,244.3L176.9,245.4L177.0,247.4L174.3,250.4L174.6,251.3L175.8,251.0L177.1,254.8L176.5,256.7L178.5,257.0L179.9,259.4L183.7,258.8L184.2,261.8L186.2,262.3L186.5,263.8L185.5,264.2L186.6,267.1L184.2,266.5L182.1,267.8L181.7,272.2L179.2,275.3L173.0,276.0L171.9,277.1L167.2,273.4L166.8,267.7L165.2,267.4L164.5,265.2L165.7,264.1L164.9,261.7L166.5,261.3L168.0,257.6L163.2,254.4L163.7,244.6L161.9,244.9L160.6,242.8L163.7,239.9L164.7,240.2Z","ax":188,"ay":252,"lx":62,"ly":214},"경기":{"d":"M125.1,205.2L126.4,203.2L118.8,196.2L119.3,193.2L117.5,193.8L120.4,191.6L116.5,191.9L118.4,187.9L116.5,188.6L117.6,184.1L115.0,176.8L116.3,177.8L117.6,176.2L114.7,176.8L117.6,176.2L117.6,177.8L119.7,177.5L119.3,180.2L126.4,180.5L128.8,183.3L129.6,178.9L131.4,179.1L130.8,176.0L133.9,178.0L131.9,175.5L127.4,176.2L118.5,172.0L113.4,173.7L109.9,176.2L114.2,179.4L115.9,178.5L116.8,186.7L114.7,184.6L114.4,186.4L114.0,182.6L110.9,182.9L113.4,185.6L111.5,186.9L112.1,184.3L109.7,184.4L108.5,187.5L106.5,183.4L109.1,182.5L105.7,176.6L108.7,177.8L109.3,175.6L120.3,171.3L125.2,164.1L129.6,164.7L129.3,163.0L129.0,164.8L125.7,163.5L128.6,157.7L128.4,155.7L125.1,154.0L127.3,146.3L129.9,148.4L132.4,147.9L131.7,155.4L134.6,155.5L136.8,153.2L139.9,160.0L142.2,158.2L145.1,159.5L149.2,156.2L150.2,157.7L151.9,156.5L152.1,159.5L154.9,160.6L163.4,153.8L161.7,151.5L163.9,147.4L165.8,147.4L165.2,143.3L158.5,146.1L159.7,139.2L157.4,135.6L157.7,131.0L153.5,131.3L151.4,129.6L148.1,132.0L146.6,137.5L145.0,137.8L144.0,134.4L140.1,135.5L139.6,142.3L135.3,144.3L130.6,140.5L129.8,143.2L126.0,143.4L117.2,136.8L114.1,140.9L108.2,141.0L105.6,134.9L106.8,133.9L105.2,132.7L104.4,120.9L104.8,119.4L111.4,122.7L117.7,120.5L117.4,113.7L120.4,110.7L118.6,110.3L118.5,100.6L121.4,98.4L124.6,99.4L128.9,97.6L135.5,91.9L136.0,83.3L140.1,79.8L145.7,79.9L144.2,77.0L147.1,69.6L149.3,70.3L152.7,66.0L158.4,63.5L159.2,68.4L163.9,68.3L166.2,77.0L169.3,79.9L175.0,74.7L176.3,75.5L174.3,81.4L177.4,82.0L178.4,84.7L180.0,85.3L183.8,82.0L187.0,83.9L188.6,82.4L191.4,94.1L198.7,95.5L199.1,99.2L205.3,102.3L204.8,109.5L202.1,109.9L197.2,114.9L198.4,117.1L196.9,119.2L199.1,122.9L195.6,127.4L200.7,127.4L198.5,136.4L200.4,137.9L205.0,135.4L213.3,142.3L222.2,142.8L227.1,146.8L218.9,152.1L222.7,155.8L223.0,160.6L220.7,167.3L218.9,167.5L219.7,174.6L218.0,175.6L217.9,184.7L213.0,193.5L206.8,191.8L207.4,198.1L203.7,199.5L204.6,201.7L202.1,200.9L200.2,204.8L196.7,202.9L192.0,203.4L190.1,208.3L185.0,209.9L185.9,213.2L183.5,215.4L176.0,217.4L175.6,221.6L162.4,212.8L159.1,212.8L157.7,216.1L148.3,216.9L140.5,220.7L139.6,217.5L135.0,215.6L132.6,210.5L129.4,210.1L128.4,208.7L130.0,206.6L125.1,205.2ZM126.4,203.1L127.7,202.2L126.7,196.1L131.9,193.2L128.7,192.2L130.2,191.0L130.5,187.2L128.9,190.2L125.5,190.4L123.7,193.7L119.7,196.5L126.4,203.1Z","ax":185,"ay":174,"lx":190,"ly":176},"강원":{"d":"M308.0,92.8L322.1,115.0L338.6,132.8L337.5,137.1L344.1,143.8L343.9,148.5L347.0,152.8L344.8,153.7L346.7,152.9L350.6,157.5L351.5,162.1L357.0,166.2L358.2,172.9L363.7,177.6L366.2,182.7L364.7,184.0L365.0,189.9L366.9,192.8L358.3,196.2L354.1,201.1L355.2,205.1L350.4,204.8L348.6,201.6L342.1,198.1L338.8,202.1L326.2,199.0L323.8,204.4L321.5,204.5L313.0,199.0L310.8,201.7L310.6,206.3L298.5,199.6L297.0,200.8L290.7,199.3L286.9,195.2L280.2,197.8L276.5,191.5L272.2,191.5L268.4,194.2L265.5,191.2L268.6,190.0L271.7,185.1L265.8,185.8L259.9,181.1L256.2,185.2L252.6,182.8L251.1,186.1L244.6,188.0L242.8,181.5L238.5,180.3L233.8,183.8L235.2,188.0L234.1,190.8L221.7,193.2L217.5,185.9L218.0,175.6L219.7,174.6L218.9,167.5L220.7,167.3L223.0,160.6L222.7,155.8L218.9,152.1L227.1,146.6L222.2,142.8L213.3,142.3L204.4,135.2L199.4,137.4L198.2,135.3L199.8,134.1L200.5,126.5L195.5,127.0L199.1,122.9L196.9,119.2L198.4,117.1L197.3,114.6L204.8,109.5L205.3,102.3L199.1,99.2L198.7,95.5L191.4,94.1L188.6,82.4L187.0,83.9L183.8,82.0L180.0,85.3L178.4,84.7L177.4,82.0L174.3,81.4L176.3,75.5L175.0,74.7L169.3,79.9L166.2,77.0L163.9,68.3L159.4,68.6L157.6,63.4L161.0,59.8L163.2,60.9L171.2,57.5L176.5,59.8L184.0,57.1L189.8,59.4L190.8,58.2L194.7,61.4L202.0,57.2L210.7,58.7L217.6,56.4L219.8,57.3L221.0,55.7L224.6,60.9L233.9,60.2L241.3,64.1L242.7,59.7L247.0,60.3L255.6,56.5L267.2,45.8L270.0,37.1L269.6,27.8L274.0,25.6L279.0,32.1L279.9,37.8L284.1,44.2L283.1,46.2L288.2,53.0L292.7,66.1L296.6,71.0L294.8,73.5L296.4,72.5L297.8,74.9L297.4,78.9L308.0,92.8Z","ax":292,"ay":122,"lx":294,"ly":120},"충북":{"d":"M177.5,241.0L180.0,240.4L179.8,237.7L181.9,236.8L186.1,238.5L187.6,236.7L185.8,232.4L179.6,228.8L179.7,225.9L177.2,225.5L177.4,223.0L175.4,221.6L176.0,217.4L183.5,215.4L185.9,213.2L185.0,209.9L190.1,208.3L192.0,203.4L196.7,202.9L200.2,204.8L202.1,200.9L204.6,201.7L203.7,199.5L207.4,198.1L206.7,191.9L212.3,194.1L217.5,185.0L218.7,190.3L221.5,193.1L229.1,190.8L231.8,192.4L234.9,189.5L233.8,183.8L238.5,180.3L242.8,181.5L244.6,188.0L251.1,186.1L252.6,182.8L256.2,185.2L259.9,181.1L265.8,185.8L271.7,185.1L268.6,190.0L265.5,191.2L268.4,194.2L272.2,191.5L276.5,191.5L280.2,197.8L286.9,195.2L290.7,199.3L297.0,200.8L298.5,199.6L301.2,202.1L299.4,204.9L297.2,203.5L293.5,205.6L292.2,209.7L281.8,217.8L280.2,223.6L282.5,226.9L279.9,231.0L274.5,232.1L270.2,230.4L263.4,224.1L262.9,227.2L260.5,227.1L260.9,231.0L254.1,228.5L249.7,232.7L246.6,230.4L244.0,238.3L247.6,242.8L242.4,240.3L239.5,241.6L237.2,239.5L234.5,244.8L229.5,245.7L234.6,247.3L234.2,254.8L230.0,248.6L226.9,251.2L228.0,253.6L222.4,254.9L222.5,256.7L228.2,258.8L229.6,262.3L232.1,263.3L232.3,266.1L229.6,267.8L230.3,275.2L228.4,278.7L231.0,282.9L226.4,288.2L227.4,292.3L230.2,292.3L232.3,289.2L237.5,294.8L243.5,293.0L245.4,294.3L243.8,296.2L246.4,300.6L239.0,300.9L240.8,305.8L238.0,310.1L237.5,315.5L229.7,321.0L227.1,319.0L219.3,322.1L219.1,320.6L213.7,319.6L212.4,316.4L209.8,319.2L203.2,308.2L204.0,298.7L202.3,297.0L199.1,297.8L198.3,294.9L194.3,296.4L195.0,284.8L197.1,283.0L197.2,279.4L200.5,278.1L197.2,275.2L195.1,276.9L194.0,274.0L195.4,272.0L192.9,271.4L193.5,269.2L190.6,272.3L185.9,271.5L185.9,261.8L184.2,261.8L183.7,258.8L179.9,259.4L176.5,256.7L175.8,251.0L174.3,250.4L177.0,247.4L175.2,244.7L177.5,241.0Z","ax":238,"ay":232,"lx":244,"ly":226},"충남":{"d":"M91.2,255.5L89.7,258.3L91.2,259.1L91.5,264.4L94.5,267.5L96.1,278.0L92.6,275.4L90.0,276.2L90.2,273.3L87.1,273.2L87.9,265.9L85.3,256.9L89.7,253.7L91.2,255.5ZM120.7,209.5L128.8,212.3L132.0,221.3L136.1,223.2L148.3,216.9L157.7,216.1L159.1,212.8L163.5,213.0L167.5,215.0L168.2,217.4L174.1,219.6L177.2,222.6L177.2,225.5L179.9,226.1L179.6,228.8L185.8,232.4L187.6,237.1L186.1,238.5L184.4,236.9L179.8,237.7L180.4,239.9L175.2,244.8L164.4,239.9L160.6,242.7L163.7,244.6L163.2,254.4L168.0,257.6L164.5,265.5L166.8,267.7L167.2,273.4L171.9,277.1L174.9,276.2L174.6,284.2L171.6,290.4L175.7,293.2L174.8,296.7L178.0,298.3L179.5,302.6L182.5,298.5L183.2,292.5L184.8,293.6L184.5,296.7L189.5,301.3L198.0,294.9L199.1,297.8L202.3,297.0L204.0,298.7L203.2,308.2L207.7,315.6L206.1,316.2L205.9,319.1L207.8,319.8L205.1,320.7L205.4,323.5L203.2,320.5L198.1,318.9L198.3,324.1L195.8,325.8L190.9,325.4L188.9,320.2L185.5,322.4L182.1,317.4L180.1,308.6L172.1,310.6L171.8,314.1L168.2,312.0L167.2,313.7L161.5,313.6L160.2,316.3L154.5,313.4L153.0,306.9L151.1,308.0L145.5,305.7L138.6,307.6L136.3,316.7L125.6,320.6L124.5,323.5L118.0,323.0L118.1,319.6L113.7,314.7L116.1,312.8L113.0,312.6L109.2,307.5L107.9,308.9L103.9,306.2L103.5,308.8L102.2,308.3L102.1,305.4L105.1,304.4L105.4,296.3L107.2,293.4L103.1,285.9L108.3,283.4L103.5,279.5L100.9,279.7L102.3,275.0L105.6,273.2L102.4,274.1L99.3,256.7L90.3,252.1L83.6,256.9L82.7,252.6L84.4,250.7L80.7,244.4L82.4,240.3L78.3,241.7L78.7,243.4L74.7,246.6L71.0,246.3L70.2,243.4L71.9,241.8L75.7,243.1L77.2,241.2L75.0,241.3L76.1,239.0L72.0,237.1L69.6,237.6L70.5,240.2L67.6,242.8L69.0,238.1L66.9,235.4L70.1,233.4L70.4,227.0L73.7,230.7L72.8,228.6L74.9,225.9L72.9,222.7L75.3,220.4L79.6,219.3L83.6,220.8L82.9,213.7L84.4,212.0L84.3,218.7L87.1,221.9L83.9,226.3L85.8,228.4L82.7,229.5L83.1,232.4L87.7,230.5L85.9,227.4L87.2,225.1L90.3,229.0L90.2,223.6L96.5,220.6L93.9,218.7L95.2,216.7L92.5,217.9L87.3,213.9L87.5,212.5L90.8,214.1L92.5,213.0L87.0,211.1L86.8,209.5L89.7,208.1L95.4,207.3L98.6,209.6L102.7,202.1L114.6,209.2L120.7,209.5Z","ax":138,"ay":256,"lx":124,"ly":258},"전북":{"d":"M148.4,306.8L153.0,306.9L154.5,313.4L160.2,316.3L161.5,313.6L167.2,313.7L168.2,312.0L171.8,314.1L172.1,310.6L180.1,308.6L183.5,320.8L185.8,322.5L188.9,320.2L190.9,325.4L193.8,326.0L198.3,324.1L197.8,318.9L203.2,320.5L205.4,323.5L205.1,320.7L207.8,319.8L205.9,319.1L206.1,316.2L207.7,315.7L209.8,319.2L212.4,316.4L213.7,319.6L219.1,320.6L219.3,322.1L227.1,319.0L229.7,321.0L232.9,329.3L230.2,331.6L230.5,333.8L228.1,334.2L226.5,338.8L219.7,342.0L217.5,341.3L215.2,346.7L210.0,350.4L209.8,356.6L206.0,363.9L207.4,367.1L202.8,374.4L206.8,376.4L209.1,382.0L207.6,385.2L211.0,386.8L205.1,395.8L206.3,398.9L203.8,401.8L202.1,402.3L192.2,395.9L189.0,396.3L184.3,403.0L181.6,400.8L177.5,402.8L172.6,401.9L169.4,399.3L167.8,401.6L166.0,399.1L158.4,403.4L152.8,400.9L155.3,398.8L155.4,395.9L151.4,392.5L153.7,388.9L152.0,384.3L149.0,384.6L146.1,389.1L146.7,391.8L143.5,392.6L141.2,391.7L139.3,386.4L134.0,384.8L134.4,382.9L132.5,382.0L131.7,384.1L124.6,386.3L126.2,390.0L123.2,391.9L123.0,395.9L119.9,398.3L118.1,397.5L116.1,401.1L110.6,399.8L110.4,403.2L105.5,402.4L103.9,396.2L102.1,397.6L102.5,394.9L100.6,393.5L102.0,390.6L100.5,388.6L96.3,388.2L101.4,377.9L102.4,379.4L103.9,377.0L110.2,375.4L111.6,377.1L114.3,372.1L119.0,375.2L117.3,370.6L103.5,371.5L99.0,368.0L98.9,364.8L107.9,358.0L101.1,344.6L104.5,353.4L109.1,359.3L114.6,352.1L114.9,346.3L121.8,346.7L118.8,336.2L113.1,336.5L113.6,330.4L111.4,329.4L110.9,334.6L110.8,332.6L108.7,334.4L108.7,330.8L105.9,331.0L102.6,342.3L98.0,345.5L97.5,342.8L100.4,343.8L101.9,342.0L105.5,331.7L103.9,326.4L113.6,326.9L121.6,324.1L124.5,325.2L125.6,320.6L136.7,316.4L138.6,307.6L141.4,308.0L144.8,305.7L148.4,306.8Z","ax":168,"ay":352,"lx":166,"ly":352},"전남":{"d":"M107.4,531.3L109.4,533.1L113.8,532.7L113.5,534.6L111.0,533.0L108.6,536.1L103.8,537.6L103.1,533.3L107.4,531.3ZM117.0,528.9L119.8,530.8L117.1,531.9L119.6,534.6L117.5,538.9L114.5,534.9L116.8,532.2L115.0,530.1L117.0,528.9ZM138.7,526.7L140.6,527.3L140.5,530.7L142.2,529.9L141.3,533.5L137.9,534.5L136.4,532.6L135.6,534.4L135.7,528.7L138.7,526.7ZM109.0,524.9L114.2,528.0L112.2,528.7L113.2,530.9L110.7,529.7L110.7,531.8L107.2,530.0L108.9,526.5L107.6,524.9L109.0,524.9ZM134.0,515.9L125.9,513.3L131.9,513.2L133.5,510.6L137.8,513.2L139.3,512.2L137.9,516.2L136.5,514.8L134.2,517.4L134.0,515.9ZM151.6,512.8L147.5,510.6L149.6,510.8L151.6,508.1L153.1,511.6L155.9,510.3L158.2,513.0L155.0,511.9L156.0,513.6L152.7,516.4L153.8,513.0L151.6,512.8ZM120.7,506.1L123.9,508.2L128.3,518.7L124.4,516.8L124.6,518.9L120.7,518.2L116.1,514.0L115.5,508.0L120.7,506.1ZM143.6,506.7L144.1,509.5L141.2,511.0L136.3,509.0L136.5,504.6L142.5,507.0L143.6,504.4L143.6,506.7ZM133.5,501.7L134.4,503.6L132.6,503.8L135.0,503.8L136.5,507.0L129.8,507.9L128.6,511.3L127.4,510.8L128.5,508.0L125.8,508.3L127.2,504.6L129.5,502.1L133.5,501.7ZM193.0,498.6L195.4,497.6L198.4,500.4L197.8,503.3L193.8,504.4L194.4,502.4L191.5,500.9L193.6,500.5L190.3,500.3L190.8,497.3L193.0,498.6ZM168.9,495.1L170.5,497.5L168.1,502.6L164.1,501.9L161.9,503.6L159.5,500.4L158.0,501.1L157.4,497.8L160.0,495.6L162.1,497.6L168.9,495.1ZM191.8,489.5L193.0,490.5L191.1,491.6L192.7,492.9L191.0,492.9L195.5,495.6L190.6,497.0L189.5,495.3L191.2,494.0L188.9,492.2L191.8,489.5ZM219.8,491.0L221.0,493.2L219.7,493.5L222.5,494.9L220.0,496.0L213.1,490.0L218.7,488.6L219.8,491.0ZM79.9,484.9L84.6,486.4L85.6,489.6L87.9,488.6L91.4,493.0L92.1,496.8L89.6,497.1L90.3,501.0L87.0,506.6L86.1,503.1L85.6,505.9L83.6,504.9L85.2,508.1L83.3,510.0L83.5,506.9L81.1,506.2L81.3,508.4L75.2,509.2L76.4,510.4L73.3,511.7L71.6,509.9L68.6,510.6L69.8,507.6L67.1,508.0L65.5,501.8L68.5,500.9L67.4,499.1L72.5,496.3L74.2,492.9L74.0,495.0L75.6,494.9L74.9,493.4L77.2,492.7L76.1,491.5L78.4,490.4L79.8,487.3L78.6,485.0L79.9,484.9ZM62.0,479.9L66.1,482.4L66.0,488.3L59.4,491.0L59.3,489.5L62.2,489.1L59.5,487.5L62.5,487.8L64.5,485.4L61.0,482.0L62.0,479.9ZM58.2,479.1L61.8,482.8L61.7,486.8L58.3,487.1L58.2,479.1ZM71.4,475.2L75.2,479.1L67.9,481.4L68.8,478.4L66.7,477.6L71.4,475.2ZM221.4,470.3L221.6,471.8L220.7,470.4L218.9,471.4L223.2,476.2L221.5,482.5L223.4,483.5L221.7,484.9L214.5,480.7L214.5,478.2L219.2,473.2L216.9,468.0L221.4,470.3ZM53.8,468.8L57.9,472.0L53.4,476.7L52.5,474.9L49.3,475.0L48.7,472.0L53.0,467.5L53.8,468.8ZM66.3,464.1L72.6,465.6L72.7,471.6L70.0,471.6L69.3,468.5L63.5,470.7L64.2,465.9L62.5,463.9L66.3,464.1ZM56.0,459.5L56.5,464.7L50.2,465.5L52.0,467.8L50.7,469.4L46.7,468.6L47.3,462.6L51.0,462.9L56.0,459.5ZM67.3,451.0L70.9,452.4L68.9,453.5L70.4,455.8L69.3,457.3L67.7,456.4L67.6,460.3L65.4,460.7L63.7,458.4L63.6,461.0L60.6,457.4L64.0,458.2L62.1,454.9L67.4,454.4L67.3,451.0ZM83.8,454.6L77.5,454.6L78.1,452.9L82.4,453.1L82.5,450.4L84.2,450.9L82.5,447.8L84.2,446.4L89.0,449.2L85.6,452.8L90.5,453.7L91.0,456.6L87.8,458.5L86.7,457.5L88.3,455.5L83.8,454.6ZM62.4,445.2L65.7,447.8L64.4,453.0L60.5,455.3L58.8,452.0L57.4,453.6L53.7,452.2L57.9,447.6L61.5,447.7L62.4,445.2ZM216.9,444.3L221.2,447.2L221.2,450.5L217.3,448.3L219.0,448.0L213.8,447.4L215.6,443.5L216.9,444.3ZM69.1,434.5L71.9,435.2L73.2,440.5L69.9,441.1L68.1,443.6L70.0,438.8L65.6,437.2L69.1,434.5ZM61.7,428.9L61.1,425.8L64.1,425.3L67.1,421.2L71.7,420.9L68.2,422.0L66.0,432.1L63.7,429.6L62.4,431.2L60.1,430.1L61.7,428.9ZM138.7,499.5L136.9,499.6L138.1,503.4L134.5,500.0L130.8,499.5L131.1,498.1L129.3,499.0L130.1,489.1L128.4,481.6L127.2,494.6L124.7,496.1L126.2,497.7L118.8,502.7L119.1,504.1L117.9,502.8L113.4,505.7L112.5,515.6L108.1,514.8L104.9,518.2L104.6,510.4L99.6,510.7L101.5,510.0L100.0,507.8L102.5,507.6L101.5,505.0L104.3,504.3L103.7,501.5L101.1,503.0L98.7,500.5L100.7,500.2L98.6,497.1L100.1,493.7L97.4,492.0L99.1,490.9L94.9,487.9L92.4,490.9L92.0,487.5L85.5,486.8L85.5,484.5L80.5,481.7L83.7,479.8L80.6,478.5L80.1,474.1L82.9,465.2L87.5,467.3L89.7,472.5L92.5,468.4L89.9,466.9L91.6,464.1L98.1,462.2L97.3,460.4L91.8,462.7L88.9,460.7L94.6,455.5L93.6,451.1L92.3,451.5L94.0,447.6L91.1,437.6L90.5,446.6L84.9,445.7L86.2,443.9L83.8,441.4L85.5,438.8L86.8,441.3L89.7,439.3L87.3,438.2L92.6,434.8L91.8,431.9L89.1,433.1L86.0,427.4L84.3,430.5L85.6,431.4L84.0,432.8L82.9,430.4L80.7,431.4L81.9,433.7L79.6,436.2L79.1,434.4L77.6,435.3L78.1,431.5L71.5,429.9L71.1,427.2L74.2,424.7L80.5,426.8L79.1,424.8L80.5,421.2L86.2,423.0L88.6,419.3L87.2,426.9L89.2,426.2L88.4,428.9L90.5,428.6L90.7,430.5L92.7,427.7L92.1,430.0L93.4,428.9L94.3,430.4L92.6,432.6L96.0,434.4L95.3,432.5L98.8,429.1L96.8,427.7L99.4,425.9L95.5,425.3L89.7,418.3L91.4,413.4L87.8,415.8L88.2,413.1L86.2,414.3L84.0,412.2L85.0,408.9L86.9,409.7L86.3,407.5L88.6,406.3L86.9,405.7L90.9,405.1L93.2,395.4L98.0,397.6L94.5,394.8L94.4,388.2L100.5,388.6L102.1,397.6L103.9,396.2L105.5,402.4L110.4,403.2L110.6,399.8L116.1,401.1L118.1,397.5L119.9,398.3L123.0,395.9L123.2,391.9L126.2,390.0L124.6,386.3L131.7,384.1L132.5,382.0L134.4,382.9L134.0,384.8L139.3,386.4L141.2,391.7L143.5,392.6L146.7,391.8L146.1,389.1L149.0,384.6L152.0,384.3L153.7,388.9L151.4,392.5L155.4,395.9L155.3,398.8L152.8,400.9L158.4,403.4L166.0,399.1L167.8,401.6L169.4,399.3L172.6,401.9L177.5,402.8L181.6,400.8L184.3,403.0L189.0,396.3L194.8,396.5L202.1,402.3L205.6,408.9L205.8,415.8L212.4,422.1L213.1,425.9L221.3,435.2L218.3,441.9L219.7,445.1L217.5,444.9L218.1,441.9L213.0,446.8L210.8,445.3L210.7,448.6L207.8,450.8L206.4,448.7L209.4,447.9L202.2,446.7L205.3,449.3L203.2,451.8L204.9,454.6L207.6,455.1L207.5,457.1L212.9,452.9L220.4,453.9L219.8,460.0L217.6,462.7L218.5,467.3L213.2,469.3L209.9,465.2L208.1,471.0L206.7,469.6L205.4,470.9L207.8,473.6L205.8,473.7L208.3,480.0L203.3,477.2L201.8,477.6L202.3,479.6L199.9,476.5L199.8,472.4L202.5,472.4L199.4,470.2L203.6,466.2L200.5,462.9L200.5,459.8L197.1,459.2L198.9,455.3L197.3,455.2L196.6,451.4L194.3,451.7L193.7,455.6L189.1,455.1L185.8,457.5L181.4,455.8L185.0,458.7L188.2,458.7L184.7,461.6L186.0,464.1L183.2,467.0L188.3,474.7L194.0,477.5L191.1,477.9L194.6,479.5L195.7,484.0L193.9,486.1L191.4,484.1L190.0,485.7L185.3,484.6L185.4,487.7L189.3,489.0L188.6,493.0L187.0,492.1L183.5,494.1L184.5,496.4L180.2,495.8L179.6,498.7L178.1,498.7L180.1,500.7L177.1,500.4L177.5,498.8L173.5,496.5L174.9,494.4L172.3,492.1L169.3,490.6L168.4,492.6L166.8,490.8L162.3,492.1L159.2,489.1L162.6,483.1L164.7,483.8L166.9,477.3L169.8,476.9L172.0,470.4L174.8,469.6L174.4,474.6L177.8,475.8L180.6,470.7L179.0,465.8L172.9,468.1L171.3,464.9L166.1,472.2L160.3,471.6L151.4,480.0L144.9,479.6L149.7,482.1L146.9,486.1L149.5,486.6L145.5,494.8L146.9,497.8L143.4,496.5L143.2,500.5L138.7,499.5ZM100.7,467.3L98.7,468.5L98.1,466.7L95.8,466.7L95.7,468.5L93.1,467.1L92.4,468.8L99.3,470.6L100.7,467.3ZM131.3,431.6L135.5,428.6L138.9,428.6L141.2,427.1L142.6,429.0L144.4,429.2L147.8,426.7L147.8,425.0L149.9,423.2L149.6,419.7L150.8,417.8L148.9,416.0L145.9,416.9L144.4,411.9L141.0,408.1L130.9,412.6L126.4,410.9L127.1,408.5L126.0,408.2L123.9,409.7L122.8,413.3L119.9,413.0L119.0,415.8L116.9,415.5L118.6,417.8L116.1,420.8L117.0,424.4L118.3,425.6L124.2,424.6L127.8,429.5L126.1,429.9L126.4,430.9L127.3,430.2L127.8,431.5L130.0,430.6L131.3,431.6Z","ax":160,"ay":468,"lx":162,"ly":472},"경북":{"d":"M372.0,221.8L377.4,235.9L377.3,240.5L376.2,246.0L373.9,246.7L371.3,252.5L375.1,265.6L367.8,290.7L368.9,299.1L367.6,301.0L369.6,302.8L370.0,308.2L373.9,310.7L373.8,312.4L367.7,317.8L368.9,320.3L373.1,320.0L369.8,321.5L372.4,321.0L371.5,323.0L374.9,324.5L384.5,313.7L387.2,321.6L381.1,331.8L382.6,334.9L381.1,337.9L382.6,338.5L374.8,363.3L365.9,360.1L360.6,364.2L357.1,362.6L357.0,357.6L346.4,354.9L340.4,358.5L340.8,364.2L337.6,363.4L332.1,368.1L325.5,364.5L321.8,365.4L319.0,370.3L315.2,370.3L313.6,372.9L305.9,371.6L304.5,369.7L295.0,370.7L290.6,366.4L289.8,356.3L294.6,353.3L297.6,353.3L298.6,357.5L304.1,355.3L304.0,347.4L307.2,345.6L307.6,339.8L311.1,338.8L311.1,334.0L309.0,331.5L309.9,326.5L305.3,321.7L298.1,322.8L292.1,328.0L289.8,325.8L290.4,330.9L287.2,336.5L284.2,334.9L285.0,330.9L283.1,330.0L277.9,334.9L276.4,340.3L282.6,341.0L285.6,344.6L279.4,345.6L276.4,350.9L281.0,354.9L281.0,357.1L273.5,357.3L278.0,363.9L276.9,367.1L274.7,367.6L273.3,363.8L269.3,362.8L265.4,364.2L263.4,362.8L262.7,364.6L255.8,362.9L256.3,360.7L260.0,359.6L259.7,355.5L255.7,348.2L253.0,347.5L252.4,343.8L247.5,341.6L242.0,343.0L239.4,339.6L234.2,340.0L233.7,335.7L230.4,335.7L230.2,331.6L232.9,329.3L229.7,320.9L237.5,315.5L238.0,310.1L240.8,305.8L239.0,300.9L246.4,300.6L243.8,296.2L245.4,294.3L243.5,293.0L237.5,294.8L232.3,289.2L230.2,292.3L227.4,292.3L226.4,288.2L231.0,282.9L228.4,278.7L230.3,275.2L229.6,267.8L232.3,266.1L232.1,263.3L222.3,255.7L228.0,253.6L226.9,251.2L230.0,248.6L234.2,254.8L234.6,247.3L229.5,245.7L234.5,244.8L237.2,239.5L239.5,241.6L242.4,240.3L247.6,242.8L244.0,238.3L246.5,230.5L249.7,232.7L254.1,228.5L260.9,231.0L260.5,227.1L262.9,227.2L263.3,224.1L267.1,225.9L270.2,230.4L274.5,232.1L279.9,231.0L282.5,226.9L280.2,223.6L281.8,217.8L292.2,209.7L293.5,205.6L297.2,203.5L299.4,204.9L301.5,202.1L310.6,206.3L310.8,201.7L313.0,199.0L321.5,204.5L323.8,204.4L326.2,199.0L338.8,202.1L342.2,198.1L348.6,201.6L350.4,204.8L355.2,205.1L354.1,201.1L358.3,196.2L366.9,192.9L368.2,198.1L373.0,202.9L371.1,206.0L372.0,221.8ZM431.6,157.8L432.5,164.0L428.3,167.8L422.2,165.4L420.7,159.9L431.6,157.8Z","ax":336,"ay":268,"lx":336,"ly":266},"경남":{"d":"M273.8,455.9L276.6,458.8L276.5,457.0L281.7,457.1L280.1,464.7L277.7,464.3L276.4,460.6L274.7,460.9L276.1,458.6L272.0,458.3L272.2,455.5L273.8,455.9ZM244.1,446.6L242.0,452.7L245.5,449.3L247.2,451.8L246.0,454.4L249.1,457.1L243.3,454.9L238.2,455.4L237.5,452.5L240.7,447.7L244.1,446.6ZM232.2,453.4L236.8,459.8L240.1,456.6L247.2,458.2L246.3,466.5L244.2,469.0L246.6,470.7L243.0,471.5L242.5,469.0L237.1,470.7L235.9,462.8L232.1,464.3L232.4,468.6L227.9,468.5L225.9,465.2L228.0,463.0L223.3,454.2L225.0,448.6L228.3,448.8L227.6,445.8L231.0,443.6L234.2,444.3L234.7,446.1L232.2,453.4ZM303.2,461.8L299.9,464.8L301.2,466.9L303.5,466.7L303.5,468.4L298.9,467.5L299.9,470.9L294.3,471.4L297.1,468.2L294.2,467.4L296.2,462.9L292.2,464.1L293.5,461.8L291.1,463.1L290.7,461.7L295.0,460.6L295.4,455.0L293.9,454.1L293.1,456.6L289.4,456.6L288.2,459.3L284.7,451.6L289.7,446.2L293.5,449.1L294.3,446.9L296.1,448.6L296.3,447.3L298.5,449.9L295.3,442.9L297.0,440.9L296.8,442.3L301.0,442.4L301.9,437.8L303.9,438.8L302.6,436.7L303.7,432.9L307.5,435.3L305.0,437.8L308.1,443.6L305.2,451.4L306.5,452.5L307.4,449.5L310.5,449.6L309.7,452.5L307.8,452.9L308.9,455.4L305.8,455.6L308.0,456.7L309.3,461.8L306.5,460.9L306.5,458.9L304.7,460.7L303.3,458.7L303.2,461.8ZM283.6,427.3L285.0,428.9L274.7,432.0L276.3,433.2L274.9,435.5L276.9,435.6L276.4,433.5L281.5,432.3L284.3,428.9L285.5,431.5L283.4,432.2L287.2,435.1L284.1,438.9L278.6,438.2L282.0,440.1L279.9,452.0L282.2,450.2L281.6,447.4L284.9,450.0L281.2,456.0L277.3,457.0L275.4,455.4L276.9,453.1L279.9,453.2L276.7,452.6L275.8,449.9L275.7,452.4L273.3,450.3L273.2,452.0L270.2,451.2L269.2,448.1L273.8,448.0L270.6,441.7L268.8,447.5L267.1,447.0L266.2,449.0L265.8,444.5L261.6,443.6L259.2,444.7L259.5,449.7L255.4,447.9L253.3,450.3L250.6,448.9L250.6,446.7L252.3,446.3L246.1,445.7L243.8,442.5L245.8,440.9L244.3,434.7L246.1,428.2L244.3,428.7L242.9,434.3L242.0,431.8L242.4,433.0L239.8,432.2L238.9,433.7L240.7,433.2L242.8,436.4L241.8,439.6L240.8,438.0L239.5,440.3L237.5,438.1L235.6,439.9L233.9,435.9L231.6,442.5L227.0,443.6L226.4,441.8L222.6,446.3L218.9,441.3L221.4,436.5L219.7,431.8L205.8,415.8L205.6,408.9L202.0,403.5L206.1,399.6L205.1,395.8L211.0,386.8L207.6,385.2L209.1,382.0L206.8,376.4L202.8,374.3L207.4,367.1L206.0,363.9L209.8,356.6L210.2,349.9L215.2,346.7L217.5,341.3L219.7,342.0L226.5,338.8L228.1,334.2L230.5,333.8L231.2,336.4L233.7,335.7L234.2,340.0L239.4,339.6L242.0,343.0L247.5,341.6L252.1,343.5L253.0,347.5L255.7,348.2L259.7,355.5L260.0,359.6L256.3,360.7L255.8,362.9L261.4,364.6L263.4,362.8L265.2,364.2L268.6,362.7L273.3,363.8L275.8,368.3L282.2,364.7L287.7,364.7L287.9,360.7L289.8,359.6L290.6,366.4L296.6,371.4L301.9,369.4L313.6,372.9L315.2,370.3L319.0,370.3L321.8,365.4L325.5,364.5L331.7,368.1L335.1,367.3L335.1,370.9L330.6,373.6L332.8,377.3L338.4,376.8L338.1,378.9L342.9,380.8L346.5,386.7L348.6,388.3L351.5,387.5L353.5,391.1L351.2,396.3L349.5,397.5L344.2,395.5L345.7,397.5L343.3,402.8L334.5,406.3L332.4,411.1L322.1,413.6L321.8,420.3L320.4,418.3L314.3,419.4L318.8,424.6L315.9,428.7L313.4,428.7L315.1,426.3L313.9,424.6L311.4,425.5L313.4,426.4L311.5,430.7L311.5,428.7L308.9,427.4L309.7,426.1L305.1,426.4L304.8,420.7L302.9,421.3L302.5,424.0L300.8,420.4L298.7,420.7L299.1,422.4L297.0,421.8L295.4,414.8L299.5,412.5L295.1,413.5L293.1,416.5L296.2,421.3L293.8,422.4L296.4,422.5L295.1,423.8L299.0,428.0L296.6,429.0L299.6,429.7L293.9,431.4L296.1,429.5L292.8,429.7L294.9,427.1L291.4,426.9L290.7,423.8L288.8,426.4L282.7,425.6L283.6,427.3Z","ax":272,"ay":414,"lx":268,"ly":414},"제주":{"d":"M151.8,578.8L151.8,582.7L153.8,585.6L154.9,583.0L155.9,585.4L153.7,586.2L155.0,588.6L153.1,588.0L152.2,593.0L148.9,595.2L145.7,602.3L140.4,602.5L137.1,605.9L129.3,606.3L123.9,610.8L116.6,610.1L112.5,612.1L110.8,610.0L102.8,611.4L98.7,610.1L96.1,612.1L95.8,615.1L93.6,615.4L83.4,604.4L84.2,598.1L97.4,584.0L110.4,580.8L114.2,578.1L127.1,576.4L128.1,574.2L130.4,575.6L138.9,573.0L144.9,573.7L146.1,576.7L151.8,578.8Z","ax":146,"ay":586,"lx":146,"ly":586}};
    const EXEC_SIDO_ORDER = ['경기','서울','경남','경북','강원','부산','인천','충남','대구','충북','전북','전남','대전','광주','울산','세종','제주'];
    const EXEC_MACRO_BLOCS = [
      { name: '수도권', sidos: ['서울','경기','인천'], col: 'var(--chart-1)' },
      { name: '영남권', sidos: ['부산','대구','울산','경남','경북'], col: 'var(--chart-2)' },
      { name: '충청권', sidos: ['대전','세종','충남','충북'], col: 'var(--chart-3)' },
      { name: '호남권', sidos: ['광주','전남','전북'], col: 'var(--chart-4)' },
      { name: '강원·제주', sidos: ['강원','제주'], col: 'var(--success)' }
    ];

    const execRegionState = {
      scope: 'period',   // 'period' | 'all'
      metric: 'sales',   // 'sales' | 'qty' | 'cnt'
      sido: 'all'
    };

    function initExecBuyerRegionControls() {
      document.querySelectorAll('.rscope-btn').forEach(btn => {
        btn.addEventListener('click', () => {
          execRegionState.scope = btn.dataset.rscope;
          renderExecBuyerRegionSection();
        });
      });
      document.querySelectorAll('.rmetric-btn').forEach(btn => {
        btn.addEventListener('click', () => {
          execRegionState.metric = btn.dataset.rmetric;
          renderExecBuyerRegionSection();
        });
      });
      document.getElementById('execRegionClearSidoBtn')?.addEventListener('click', () => {
        execRegionState.sido = 'all';
        renderExecBuyerRegionSection();
      });
    }

    function getExecRegionFill(val, maxVal, isSel, isDim, isDark) {
      if (isSel) return '#dc2626';
      if (val <= 0) return isDark ? '#1e293b' : '#e2e8f0';
      const r = maxVal > 0 ? val / maxVal : 0;
      let col;
      if (r >= 0.45) col = isDark ? '#38bdf8' : '#1e3a8a';
      else if (r >= 0.20) col = isDark ? '#0284c7' : '#1d4ed8';
      else if (r >= 0.08) col = isDark ? '#2563eb' : '#3b82f6';
      else if (r >= 0.03) col = isDark ? '#4f46e5' : '#60a5fa';
      else col = isDark ? '#334155' : '#93c5fd';
      return isDim ? (isDark ? 'rgba(51,65,85,0.45)' : '#cbd5e1') : col;
    }

    function fmtExecRegShort(st, m) {
      if (m === 'sales') return st.sales >= 100000000 ? (st.sales / 100000000).toFixed(1) + '억' : Math.round(st.sales / 10000).toLocaleString('ko-KR') + '만';
      if (m === 'qty') return fmtInt(st.qty) + '박스';
      return fmtInt(st.cnt) + '처';
    }

    function fmtExecRegFull(st, m) {
      if (m === 'sales') return fmtInt(st.sales) + '원';
      if (m === 'qty') return fmtInt(st.qty) + '박스';
      return fmtInt(st.cnt) + '개소';
    }

    function renderExecBuyerRegionSection() {
      const svg = document.getElementById('execKoreaMapSvg');
      const tip = document.getElementById('execKoreaMapTip');
      const stage = document.getElementById('execKoreaMapStage');
      const rankEl = document.getElementById('execRegionRankList');
      const blocEl = document.getElementById('execRegionBlocStrip');
      const topEl = document.getElementById('execRegionTopStrip');
      const selPill = document.getElementById('execRegionSelPill');
      const clrBtn = document.getElementById('execRegionClearSidoBtn');
      if (!svg || !rankEl) return;

      document.querySelectorAll('.rscope-btn').forEach(b => {
        const on = b.dataset.rscope === execRegionState.scope;
        b.className = 'rscope-btn px-3 py-1 text-xs font-extrabold ' + (on ? 'neon-active-pill bg-[var(--primary)] text-[var(--primary-foreground)]' : 'bg-[var(--background)] text-[var(--muted-foreground)]');
      });
      document.querySelectorAll('.rmetric-btn').forEach(b => {
        const on = b.dataset.rmetric === execRegionState.metric;
        b.className = 'rmetric-btn px-2.5 py-1 text-xs font-bold ' + (on ? 'neon-active-pill bg-[var(--primary)] text-[var(--primary-foreground)]' : 'bg-[var(--background)] text-[var(--muted-foreground)]');
      });

      const sidoMap = new Map();
      EXEC_SIDO_ORDER.forEach(sd => sidoMap.set(sd, { sido: sd, sales: 0, qty: 0, kg: 0, coSet: new Set(), cnt: 0, sggMap: new Map() }));

      if (execRegionState.scope === 'period') {
        const rs = DATA.region_shipments || { sggs: [], cos: [], prods: [], rows: [] };
        for (let i = 0; i < rs.rows.length; i++) {
          const [di, si, pi, ci, _dli, q, kg, amt] = rs.rows[i];
          if (di < state.startIdx || di > state.endIdx) continue;
          if (state.plat === '1') continue;
          const prod = rs.prods[pi];
          if (!prod) continue;
          const [part, _raw, ki, gi] = prod;
          if (state.keep !== 'all' && String(ki) !== state.keep) continue;
          if (state.grade !== 'all' && String(gi) !== state.grade) continue;
          if (state.selectedPart && part !== state.selectedPart) continue;

          const sggPair = rs.sggs[si] || ['미분류', '미분류'];
          const sd = sggPair[0] || '미분류';
          const sgg = sggPair[1] || '미분류';
          if (!sidoMap.has(sd)) sidoMap.set(sd, { sido: sd, sales: 0, qty: 0, kg: 0, coSet: new Set(), cnt: 0, sggMap: new Map() });
          const st = sidoMap.get(sd);
          st.qty += q;
          st.kg += kg;
          st.sales += amt;
          if (q > 0 || amt > 0) st.coSet.add(ci);

          const gSt = st.sggMap.get(sgg) || { name: sgg, sido: sd, sales: 0, qty: 0, kg: 0, coSet: new Set(), cnt: 0 };
          gSt.qty += q;
          gSt.kg += kg;
          gSt.sales += amt;
          if (q > 0 || amt > 0) gSt.coSet.add(ci);
          st.sggMap.set(sgg, gSt);
        }
        sidoMap.forEach(st => {
          st.cnt = st.coSet.size;
          st.sggMap.forEach(g => { g.cnt = g.coSet.size; });
        });
      } else {
        const recs = (DATA.buyers && DATA.buyers.records) || [];
        recs.forEach((r, idx) => {
          const sd = r[2] || '미분류';
          const sgg = r[3] || '미분류';
          if (!sidoMap.has(sd)) sidoMap.set(sd, { sido: sd, sales: 0, qty: 0, kg: 0, coSet: new Set(), cnt: 0, sggMap: new Map() });
          const st = sidoMap.get(sd);
          st.cnt += 1;
          st.qty += (r[12] || 0);
          st.sales += (r[13] || 0);
          st.kg += (r[19] || 0);
          const gSt = st.sggMap.get(sgg) || { name: sgg, sido: sd, sales: 0, qty: 0, kg: 0, cnt: 0 };
          gSt.cnt += 1;
          gSt.qty += (r[12] || 0);
          gSt.sales += (r[13] || 0);
          gSt.kg += (r[19] || 0);
          st.sggMap.set(sgg, gSt);
        });
      }

      const m = execRegionState.metric;
      const getVal = x => m === 'sales' ? x.sales : (m === 'qty' ? x.qty : x.cnt);
      const isDark = document.documentElement.classList.contains('dark');

      let maxSidoVal = 1;
      EXEC_SIDO_ORDER.forEach(sd => {
        const v = getVal(sidoMap.get(sd) || { sales: 0, qty: 0, cnt: 0 });
        if (v > maxSidoVal) maxSidoVal = v;
      });

      const drawOrder = ['경기','강원','충북','충남','전북','전남','경북','경남','제주','인천','서울','세종','대전','광주','대구','울산','부산'];
      let pathsHtml = `
        <rect x="76" y="556" width="140" height="54" rx="8" fill="none" stroke="${isDark ? 'rgba(148,163,184,0.3)' : '#94a3b8'}" stroke-dasharray="4 3" />
        <text x="84" y="569" font-size="10" font-weight="700" fill="${isDark ? '#94a3b8' : '#64748b'}">제주</text>
      `;
      drawOrder.forEach(sd => {
        const info = KOREA_PROVINCE_PATHS[sd];
        if (!info) return;
        const st = sidoMap.get(sd) || { sales: 0, qty: 0, cnt: 0 };
        const v = getVal(st);
        const isSel = execRegionState.sido === sd;
        const isDim = execRegionState.sido !== 'all' && !isSel;
        const fill = getExecRegionFill(v, maxSidoVal, isSel, isDim, isDark);
        pathsHtml += `<path data-esido="${sd}" d="${info.d}" fill="${fill}" fill-rule="evenodd" stroke="#ffffff" stroke-width="${isSel ? 2.2 : 1.1}" class="cursor-pointer transition-opacity hover:opacity-90" />`;
      });

      let labelsHtml = '';
      EXEC_SIDO_ORDER.forEach(sd => {
        const info = KOREA_PROVINCE_PATHS[sd];
        if (!info) return;
        const st = sidoMap.get(sd) || { sales: 0, qty: 0, cnt: 0 };
        const v = getVal(st);
        const labelStr = v > 0 ? `${sd} ${fmtExecRegShort(st, m)}` : sd;
        const isSel = execRegionState.sido === sd;
        const dist = Math.hypot(info.lx - info.ax, info.ly - info.ay);
        if (dist > 14) {
          labelsHtml += `<line x1="${info.ax}" y1="${info.ay}" x2="${info.lx}" y2="${info.ly}" stroke="${isSel ? '#dc2626' : '#64748b'}" stroke-width="1.1" stroke-dasharray="2 2" pointer-events="none" />`;
        }
        const pillW = Math.max(46, labelStr.length * 7.6 + 12);
        const pillH = 20;
        const px = info.lx - pillW / 2;
        const py = info.ly - pillH / 2;
        const bg = isSel ? '#dc2626' : (isDark ? 'rgba(15,23,42,0.90)' : 'rgba(255,255,255,0.95)');
        const fg = isSel ? '#ffffff' : (isDark ? '#f8fafc' : '#0f172a');
        labelsHtml += `
          <g data-esido="${sd}" class="cursor-pointer">
            <rect x="${px.toFixed(1)}" y="${py.toFixed(1)}" width="${pillW.toFixed(1)}" height="${pillH}" rx="5" fill="${bg}" stroke="${isSel ? '#ffffff' : '#94a3b8'}" stroke-width="1" />
            <text x="${info.lx}" y="${(info.ly + 4).toFixed(1)}" text-anchor="middle" font-size="10.5" font-weight="800" fill="${fg}">${labelStr}</text>
          </g>
        `;
      });

      svg.innerHTML = pathsHtml + labelsHtml;
      svg.querySelectorAll('[data-esido]').forEach(el => {
        const sd = el.getAttribute('data-esido');
        el.addEventListener('click', () => {
          execRegionState.sido = execRegionState.sido === sd ? 'all' : sd;
          renderExecBuyerRegionSection();
        });
        el.addEventListener('mousemove', e => {
          if (!tip || !stage) return;
          const st = sidoMap.get(sd) || { sales: 0, qty: 0, cnt: 0 };
          const sr = stage.getBoundingClientRect();
          tip.innerHTML = `
            <div class="font-extrabold border-b border-[var(--border)] pb-1 mb-1">${sd}</div>
            <div class="flex justify-between gap-3"><span>매출:</span><b>${fmtInt(st.sales)}원</b></div>
            <div class="flex justify-between gap-3"><span>박스:</span><b>${fmtInt(st.qty)}박스</b></div>
            <div class="flex justify-between gap-3"><span>거래처:</span><b>${fmtInt(st.cnt)}개소</b></div>
          `;
          tip.classList.remove('hidden');
          tip.style.left = Math.min(sr.width - 190, Math.max(8, e.clientX - sr.left + 12)) + 'px';
          tip.style.top = Math.max(8, e.clientY - sr.top - 40) + 'px';
        });
        el.addEventListener('mouseleave', () => tip?.classList.add('hidden'));
      });

      const allSidoArr = EXEC_SIDO_ORDER.map(sd => sidoMap.get(sd));
      const grandVal = Math.max(1, allSidoArr.reduce((s, x) => s + getVal(x), 0));
      const activeSidos = allSidoArr.filter(x => getVal(x) > 0);
      const metroVal = ['서울','경기','인천'].reduce((s, sd) => s + getVal(sidoMap.get(sd)), 0);
      const metroPct = allSidoArr.reduce((s, x) => s + getVal(x), 0) > 0 ? (metroVal / grandVal * 100).toFixed(1) : '0.0';
      const sortedSidos = [...allSidoArr].sort((a, b) => getVal(b) - getVal(a));
      const top1 = sortedSidos[0];

      if (selPill) selPill.textContent = execRegionState.sido === 'all' ? '전국 17개 시·도' : `${execRegionState.sido} 시·군·구`;
      if (clrBtn) clrBtn.classList.toggle('hidden', execRegionState.sido === 'all');

      if (blocEl) {
        blocEl.innerHTML = EXEC_MACRO_BLOCS.map(bl => {
          let bSales = 0, bQty = 0, bCnt = 0;
          bl.sidos.forEach(sd => {
            const s = sidoMap.get(sd);
            if (s) { bSales += s.sales; bQty += s.qty; bCnt += s.cnt; }
          });
          const bv = m === 'sales' ? bSales : (m === 'qty' ? bQty : bCnt);
          const pct = allSidoArr.reduce((s, x) => s + getVal(x), 0) > 0 ? (bv / grandVal * 100).toFixed(1) : '0.0';
          return `
            <div class="p-2 rounded-xl bg-[var(--background)] border border-[var(--border)]">
              <div class="font-extrabold flex justify-between" style="color:${bl.col}"><span>${bl.name}</span><span>${pct}%</span></div>
              <div class="font-bold mt-0.5">${fmtExecRegShort({ sales: bSales, qty: bQty, cnt: bCnt }, m)}</div>
            </div>
          `;
        }).join('');
      }

      if (topEl) {
        const totCnt = allSidoArr.reduce((s, x) => s + x.cnt, 0);
        const totQty = allSidoArr.reduce((s, x) => s + x.qty, 0);
        topEl.innerHTML = `
          <div class="p-3 rounded-xl bg-[var(--background)] border border-[var(--border)]">
            <div class="text-[var(--muted-foreground)] font-bold">출고 시·도 / 거래처</div>
            <div class="text-base font-extrabold mt-0.5">${activeSidos.length}개 시·도 · ${fmtInt(totCnt)}처</div>
          </div>
          <div class="p-3 rounded-xl bg-[var(--background)] border border-[var(--border)]">
            <div class="text-[var(--muted-foreground)] font-bold">수도권 비중</div>
            <div class="text-base font-extrabold mt-0.5" style="color:var(--chart-1)">${metroPct}%</div>
          </div>
          <div class="p-3 rounded-xl bg-[var(--background)] border border-[var(--border)]">
            <div class="text-[var(--muted-foreground)] font-bold">최다 1위 지역</div>
            <div class="text-base font-extrabold mt-0.5" style="color:var(--success)">${top1 && getVal(top1) > 0 ? `${top1.sido} (${fmtExecRegShort(top1, m)})` : '-'}</div>
          </div>
        `;
      }

      const rankRows = execRegionState.sido === 'all'
        ? sortedSidos.filter(x => getVal(x) > 0).map(x => ({ key: x.sido, label: x.sido, sales: x.sales, qty: x.qty, cnt: x.cnt, clickable: true }))
        : Array.from((sidoMap.get(execRegionState.sido)?.sggMap || new Map()).values())
            .sort((a, b) => getVal(b) - getVal(a))
            .filter(x => getVal(x) > 0)
            .map(x => ({ key: x.name, label: `${execRegionState.sido} ${x.name}`, sales: x.sales, qty: x.qty, cnt: x.cnt, clickable: false }));

      if (!rankRows.length) {
        rankEl.innerHTML = `<div class="py-10 text-center text-[var(--muted-foreground)] font-semibold">${state.plat === '1' ? '지역 분포는 미트박스 배송지 기준입니다.' : '해당 조건의 지역 출고 내역이 없습니다.'}</div>`;
        return;
      }

      const maxRowV = Math.max(1, getVal(rankRows[0]));
      const sumRowV = Math.max(1, rankRows.reduce((s, x) => s + getVal(x), 0));
      rankEl.innerHTML = rankRows.map((row, idx) => {
        const rv = getVal(row);
        const wPct = Math.max(3, (rv / maxRowV) * 100);
        const sPct = (rv / sumRowV * 100).toFixed(1);
        return `
          <div data-rrow="${row.clickable ? row.key : ''}" class="p-2.5 rounded-xl bg-[var(--background)] border border-[var(--border)] ${row.clickable ? 'cursor-pointer hover:border-[var(--primary)]' : ''} transition">
            <div class="flex items-center justify-between gap-2 mb-1">
              <span class="font-extrabold">${idx + 1}. ${row.label}</span>
              <span class="font-bold">${fmtExecRegFull(row, m)} <span class="text-[var(--muted-foreground)]">(${sPct}% · ${fmtInt(row.qty)}박스 · ${fmtInt(row.cnt)}처)</span></span>
            </div>
            <div class="w-full h-2 rounded-full bg-[var(--secondary)] overflow-hidden">
              <div class="h-full rounded-full" style="width:${wPct.toFixed(1)}%; background:var(--chart-1)"></div>
            </div>
          </div>
        `;
      }).join('');

      rankEl.querySelectorAll('[data-rrow]').forEach(el => {
        const sd = el.getAttribute('data-rrow');
        if (sd) {
          el.addEventListener('click', () => {
            execRegionState.sido = sd;
            renderExecBuyerRegionSection();
          });
        }
      });
    }

    initControls();
    initExecCarcassControls();
    initExecBuyerRegionControls();
    bindTooltip();
    bindOverviewVisualInteractions();
    bindExecPopups();
    restoreUiState();
    switchNav('overview');

    // Localhost Live Hot-Reload & Manual DB Sync (비활성화: GitHub Pages 등 정적 호스팅에서 불필요한 404 폴링 차단)
    if (location.hostname === 'localhost' || location.hostname === '127.0.0.1') {
      document.getElementById('liveHostBadge')?.classList.remove('hidden');
      const mBtn = document.getElementById('manualRefreshHostBtn');
      if (mBtn) {
        mBtn.classList.remove('hidden');
        mBtn.addEventListener('click', async () => {
          mBtn.textContent = '동기화중...';
          try { await fetch('/__reload_db', { method: 'POST' }); } catch {}
          location.reload();
        });
      }
      let curVer = null;
      setInterval(async () => {
        try {
          const r = await fetch('/__live_version', { cache: 'no-store' });
          if (!r.ok) return;
          const j = await r.json();
          if (curVer === null) curVer = j.version;
          else if (j.version && j.version !== curVer) {
            sessionStorage.setItem('daesan_bi_scroll_y', String(window.scrollY));
            location.reload();
          }
        } catch {}
      }, 1200);
      const savedY = sessionStorage.getItem('daesan_bi_scroll_y');
      if (savedY !== null) {
        sessionStorage.removeItem('daesan_bi_scroll_y');
        requestAnimationFrame(() => window.scrollTo(0, Number(savedY) || 0));
      }
    }

    window.addEventListener('resize', () => {
      if (state.tab === 'daily') renderAll();
    });
    window.addEventListener('themechange', () => renderAll());
    document.getElementById('themeBtn')?.addEventListener('click', () => {
      const nextDark = !document.documentElement.classList.contains('dark');
      applyStandaloneThemeFallback(nextDark);
      renderAll();
    });
    document.getElementById('exportDailyCsvBtn')?.addEventListener('click', () => {
      const { daily, baseStart } = getOverviewTrendDailyAndBase();
      const buckets = buildChartBuckets(daily, baseStart);
      const lines = [['집계구간','합산매출(원)','합산수량(박스)','합산중량(kg)','미트박스매출(원)','미트박스수량(박스)','미트박스중량(kg)','탑미트매출(원)','탑미트수량(박스)','탑미트중량(kg)'].join(',')];
      buckets.forEach(d => {
        lines.push([`"${d.tableLabel}"`, d.mb_amt + d.tm_amt, d.mb_q + d.tm_q, (d.mb_kg + d.tm_kg).toFixed(1), d.mb_amt, d.mb_q, d.mb_kg.toFixed(1), d.tm_amt, d.tm_q, d.tm_kg.toFixed(1)].join(','));
      });
      const blob = new Blob(['\\uFEFF' + lines.join('\\n')], { type: 'text/csv;charset=utf-8;' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = `대산에프앤비_경영진실적_${state.chartGran}_${DATA.dates[state.startIdx]}_${DATA.dates[state.endIdx]}.csv`;
      a.click();
    });
    document.getElementById('exportProfitCsvBtn')?.addEventListener('click', () => {
      const agg = aggregate();
      const buckets = buildChartBuckets(agg.daily);
      const lines = [['집계구간','합산매출(원)','총차감비용(원)','합산공헌이익(원)','미트박스매출(원)','미트박스_판매수수료(원)','미트박스_냉장보관비(원)','미트박스_냉동보관비(원)','미트박스_공헌이익(원)','탑미트매출(원)','탑미트_판매수수료(원)','탑미트_운임및박스비(원)','탑미트_공헌이익(원)'].join(',')];
      buckets.forEach(d => {
        const mbC = calcMbBucketCost(d);
        const tmC = calcTmCost(d.tm_amt, d.tm_q);
        lines.push([`"${d.tableLabel}"`, d.mb_amt + d.tm_amt, Math.round(mbC.totCost + tmC.totCost), Math.round(mbC.cm + tmC.cm), d.mb_amt, Math.round(mbC.comm), Math.round(mbC.chillBoxCost), Math.round(mbC.frozBoxCost), Math.round(mbC.cm), d.tm_amt, Math.round(tmC.comm), Math.round(tmC.boxCost), Math.round(tmC.cm)].join(','));
      });
      const blob = new Blob(['\\uFEFF' + lines.join('\\n')], { type: 'text/csv;charset=utf-8;' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = `플랫폼별_공헌이익정산_${state.chartGran}_${DATA.dates[state.startIdx]}_${DATA.dates[state.endIdx]}.csv`;
      a.click();
    });

    // =========================================================================
    // 경영진 대시보드 PC버전 ↔ 모바일버전 (Android · iOS) 전환 및 기기 자동감지 엔진
    // =========================================================================
    (function initExecDualDeviceMode() {
      const DEFAULT_MODE = '__DEFAULT_VIEW_MODE__';
      const root = document.documentElement;
      const ua = navigator.userAgent || '';
      const isIOS = /iPhone|iPad|iPod/i.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
      const isAndroid = /Android/i.test(ua);
      const isMobileUA = isIOS || isAndroid || /Mobile/i.test(ua);
      const qsMode = new URLSearchParams(location.search).get('view');

      let curMode = 'pc';
      if (qsMode === 'mobile' || qsMode === 'pc') {
        curMode = qsMode;
      } else if (DEFAULT_MODE === 'mobile') {
        curMode = 'mobile';
      } else if (DEFAULT_MODE === 'pc') {
        curMode = 'pc';
      } else {
        const saved = sessionStorage.getItem('daesan_exec_vmode');
        curMode = saved || ((isMobileUA || window.innerWidth <= 820) ? 'mobile' : 'pc');
      }

      let curDev = sessionStorage.getItem('daesan_exec_mdev') || (isIOS ? 'ios' : 'android');

      function syncExecMobTabs() {
        document.querySelectorAll('[data-mob-etab]').forEach(btn => {
          const on = btn.getAttribute('data-mob-etab') === state.tab;
          btn.classList.toggle('is-active', on);
          btn.style.color = on ? 'var(--primary)' : 'var(--muted-foreground)';
        });
      }

      function applyExecDeviceProfile(mode, dev) {
        curMode = mode;
        if (dev) curDev = dev;
        try {
          sessionStorage.setItem('daesan_exec_vmode', curMode);
          sessionStorage.setItem('daesan_exec_mdev', curDev);
        } catch {}

        const onMob = curMode === 'mobile';
        root.classList.toggle('mobile-mode', onMob);
        root.classList.toggle('os-ios', onMob && curDev === 'ios');
        root.classList.toggle('os-android', onMob && curDev !== 'ios');

        const simW = curDev === 'ios' ? '393px' : (curDev === 'tablet' ? '768px' : '412px');
        root.style.setProperty('--mobile-sim-w', simW);

        document.querySelectorAll('.vmode-btn').forEach(btn => {
          const active = btn.getAttribute('data-vmode-switch') === curMode;
          btn.className = 'vmode-btn px-3 py-1.5 rounded-lg font-extrabold text-xs transition ' +
            (active ? 'bg-[var(--primary)] text-[var(--primary-foreground)]' : 'text-[var(--muted-foreground)] hover:text-[var(--foreground)]');
        });
        document.querySelectorAll('.mdev-btn').forEach(btn => {
          const active = btn.getAttribute('data-mdev') === curDev;
          btn.className = 'mdev-btn px-3 py-1.5 rounded-xl font-extrabold border transition ' +
            (active ? 'bg-white text-[#1e3a8a] border-white' : 'border-white/35 text-white hover:bg-white/10');
        });

        syncExecMobTabs();
        requestAnimationFrame(() => {
          window.dispatchEvent(new Event('resize'));
          if (typeof renderAll === 'function') renderAll();
          if (typeof renderExecCarcassSection === 'function') renderExecCarcassSection();
          if (typeof renderExecBuyerRegionSection === 'function') renderExecBuyerRegionSection();
        });
      }

      document.querySelectorAll('[data-vmode-switch]').forEach(btn => {
        btn.addEventListener('click', () => applyExecDeviceProfile(btn.getAttribute('data-vmode-switch')));
      });
      document.querySelectorAll('.mdev-btn').forEach(btn => {
        btn.addEventListener('click', () => applyExecDeviceProfile('mobile', btn.getAttribute('data-mdev')));
      });
      document.querySelectorAll('[data-mob-etab]').forEach(btn => {
        btn.addEventListener('click', () => {
          state.tab = btn.getAttribute('data-mob-etab');
          renderAll();
          syncExecMobTabs();
          window.scrollTo({ top: 0, behavior: 'smooth' });
        });
      });
      document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.addEventListener('click', () => requestAnimationFrame(syncExecMobTabs));
      });
      document.getElementById('mobFontQuickBtn')?.addEventListener('click', () => {
        document.getElementById('fontScaleBtn')?.click();
      });

      const pwaModal = document.getElementById('mobilePwaModal');
      document.querySelectorAll('.open-pwa-guide-btn').forEach(btn => {
        btn.addEventListener('click', () => { pwaModal.style.display = 'flex'; });
      });
      document.getElementById('closePwaGuideBtn')?.addEventListener('click', () => {
        pwaModal.style.display = 'none';
      });
      pwaModal?.addEventListener('click', e => {
        if (e.target === pwaModal) pwaModal.style.display = 'none';
      });

      applyExecDeviceProfile(curMode, curDev);
    })();
    } // end bootExecutiveDashboard(DATA)

    // =========================================================================
    // 배포 보안 엔진: PBKDF2-HMAC-SHA256 (600,000회) + AES-256-GCM 복호화 게이트
    // =========================================================================
    (function initSecurityGate() {
      if (!__ENC_BUNDLE__ && __RAW_INLINE_DATA__) {
        document.documentElement.classList.remove('auth-locked');
        bootExecutiveDashboard(__RAW_INLINE_DATA__);
        return;
      }

      const SESSION_KEY_STORAGE = 'daesan_exec_aes_raw_v1';
      const root = document.documentElement;
      const form = document.getElementById('execSecurityForm');
      const pinInput = document.getElementById('execPinInput');
      const errEl = document.getElementById('execPinErrorMsg');
      const submitBtn = document.getElementById('execPinSubmitBtn');
      const visBtn = document.getElementById('execPinToggleVisBtn');
      const cardEl = document.getElementById('execSecurityCard');
      const lockBtn = document.getElementById('lockSessionBtn');

      function b64ToBytes(b64) {
        const bin = atob(b64);
        const arr = new Uint8Array(bin.length);
        for (let i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
        return arr;
      }
      function bytesToB64(bytes) {
        let s = '';
        for (let i = 0; i < bytes.length; i++) s += String.fromCharCode(bytes[i]);
        return btoa(s);
      }

      async function deriveAesKeyBytes(pinStr, saltBytes, iterations) {
        const enc = new TextEncoder();
        const baseKey = await crypto.subtle.importKey(
          'raw', enc.encode(pinStr), { name: 'PBKDF2' }, false, ['deriveBits']
        );
        const bits = await crypto.subtle.deriveBits(
          { name: 'PBKDF2', salt: saltBytes, iterations: iterations, hash: 'SHA-256' },
          baseKey,
          256
        );
        return new Uint8Array(bits);
      }

      async function decryptWithKeyBytes(rawKeyBytes) {
        const ivBytes = b64ToBytes(__ENC_BUNDLE__.iv);
        const ctBytes = b64ToBytes(__ENC_BUNDLE__.ct);
        const aesKey = await crypto.subtle.importKey(
          'raw', rawKeyBytes, { name: 'AES-GCM' }, false, ['decrypt']
        );
        const plainBuf = await crypto.subtle.decrypt(
          { name: 'AES-GCM', iv: ivBytes },
          aesKey,
          ctBytes
        );
        if (__ENC_BUNDLE__.comp === 'gzip' && typeof DecompressionStream !== 'undefined') {
          const ds = new Blob([plainBuf]).stream().pipeThrough(new DecompressionStream('gzip'));
          return await new Response(ds).json();
        }
        const jsonStr = new TextDecoder('utf-8').decode(plainBuf);
        return JSON.parse(jsonStr);
      }

      function completeUnlock(payloadObj) {
        document.getElementById('execSecurityGate')?.remove();
        root.classList.remove('auth-locked');
        if (lockBtn) {
          lockBtn.classList.remove('hidden');
          lockBtn.addEventListener('click', () => {
            try { sessionStorage.removeItem(SESSION_KEY_STORAGE); } catch {}
            location.reload();
          });
        }
        requestAnimationFrame(() => {
          bootExecutiveDashboard(payloadObj);
        });
      }

      // 같은 브라우저 탭 세션 내 새로고침/모드 전환 시 자동 복호화
      (async () => {
        try {
          const cachedB64 = sessionStorage.getItem(SESSION_KEY_STORAGE);
          if (cachedB64) {
            const payloadObj = await decryptWithKeyBytes(b64ToBytes(cachedB64));
            completeUnlock(payloadObj);
            return;
          }
        } catch {
          try { sessionStorage.removeItem(SESSION_KEY_STORAGE); } catch {}
        }
        setTimeout(() => pinInput?.focus(), 80);
      })();

      visBtn?.addEventListener('click', () => {
        if (!pinInput) return;
        const currentlyMasked = pinInput.dataset.masked !== '0';
        pinInput.dataset.masked = currentlyMasked ? '0' : '1';
        pinInput.style.webkitTextSecurity = currentlyMasked ? 'none' : 'disc';
        visBtn.textContent = currentlyMasked ? '숨김' : '보기';
        pinInput.focus();
      });

      pinInput?.addEventListener('input', () => {
        errEl?.classList.add('hidden');
      });

      async function handlePinUnlock() {
        const pinVal = (pinInput?.value || '').trim();
        if (!pinVal) {
          pinInput?.focus();
          return;
        }
        errEl?.classList.add('hidden');
        if (submitBtn) {
          submitBtn.disabled = true;
          submitBtn.textContent = '보안 복호화 확인 중...';
        }
        try {
          const saltBytes = b64ToBytes(__ENC_BUNDLE__.salt);
          const rawKeyBytes = await deriveAesKeyBytes(pinVal, saltBytes, __ENC_BUNDLE__.iter || 210000);
          await decryptWithKeyBytes(rawKeyBytes);
          try {
            sessionStorage.setItem(SESSION_KEY_STORAGE, bytesToB64(rawKeyBytes));
          } catch {}
          if (pinInput) pinInput.value = '';
          location.reload();
          return;
        } catch (err) {
          if (errEl) errEl.classList.remove('hidden');
          if (cardEl) {
            cardEl.classList.remove('gate-shake');
            void cardEl.offsetWidth;
            cardEl.classList.add('gate-shake');
          }
          if (pinInput) {
            pinInput.select();
            pinInput.focus();
          }
          if (submitBtn) {
            submitBtn.disabled = false;
            submitBtn.textContent = '🔓 확인 · 대시보드 열기';
          }
        }
      }

      submitBtn?.addEventListener('click', handlePinUnlock);
      pinInput?.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
          e.preventDefault();
          handlePinUnlock();
        }
      });
    })();

  </script>
</body>
</html>
"""
    return (
        template.replace("__HTML_INIT_CLS__", html_init_cls)
        .replace("__INIT_TITLE__", init_title)
        .replace("__ASSET_PREFIX__", asset_prefix)
        .replace("__DATA_JSON__", data_json)
        .replace("__ENC_BUNDLE_JSON__", enc_json)
        .replace("__DEFAULT_VIEW_MODE__", default_mode)
    )
