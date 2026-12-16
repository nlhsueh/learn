#!/usr/bin/env python3
"""
Build Ch 07: System Functional Decomposition Capstone (22 slides).
One rich, real-world system throughout the entire chapter:
  "Mini Cafe Order, Inventory & Member Loyalty System"
Demonstrates Top-Down 3-Level Functional Decomposition (Level 0 -> 4 Subsystems
-> 9 Leaf Functions) with full requirement specs, SVG decomposition tree,
data-flow diagram, modular implementation, automated tests, and a clean bridge
to Ch 08 (OOP) & Ch 09 (OOP redesign of this exact system).
"""

from __future__ import annotations

import html
from pathlib import Path
from _deck_builder import (
    cover_slide,
    qa_slide,
    quiz_slide,
    render_runner,
    roadmap_slide,
    scenario_slide,
    split_code_slide,
    summary_slide,
    tip_bar,
    write_deck,
)


def make_decomposition_tree_svg() -> str:
    """Crisp 3-level Function Decomposition Tree SVG (Level 0 -> 4 Subsystems -> 9 Leaf Functions)."""
    return """<svg viewBox="0 0 1040 355" width="100%" style="max-height:min(46vh, 335px);display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="tarr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
    </marker>
  </defs>
  <!-- Level labels -->
  <text x="12" y="34" font-size="11.5" font-weight="900" fill="#0f766e" font-family="Noto Sans TC,sans-serif">LEVEL 0 主流程</text>
  <text x="12" y="138" font-size="11.5" font-weight="900" fill="#4f46e5" font-family="Noto Sans TC,sans-serif">LEVEL 1 子系統</text>
  <text x="12" y="266" font-size="11.5" font-weight="900" fill="#b45309" font-family="Noto Sans TC,sans-serif">LEVEL 2 葉子函式</text>

  <!-- Level 0 Root -->
  <rect x="330" y="10" width="380" height="48" rx="12" fill="#0f766e" stroke="#115e59" stroke-width="2.5"/>
  <text x="520" y="31" text-anchor="middle" font-size="15" font-weight="900" fill="#ffffff" font-family="JetBrains Mono,Noto Sans TC,sans-serif">run_checkout(raw_order, menu, inv, members)</text>
  <text x="520" y="49" text-anchor="middle" font-size="11.5" font-weight="700" fill="#ccfbf1" font-family="Noto Sans TC,sans-serif">咖啡廳結帳主控流程（統籌 4 大子系統）</text>

  <!-- Lines Level 0 -> Level 1 -->
  <path d="M 520 58 L 520 82 L 155 82 L 155 104" fill="none" stroke="#475569" stroke-width="2.2" marker-end="url(#tarr)"/>
  <path d="M 520 82 L 405 82 L 405 104" fill="none" stroke="#475569" stroke-width="2.2" marker-end="url(#tarr)"/>
  <path d="M 520 82 L 665 82 L 665 104" fill="none" stroke="#475569" stroke-width="2.2" marker-end="url(#tarr)"/>
  <path d="M 520 82 L 905 82 L 905 104" fill="none" stroke="#475569" stroke-width="2.2" marker-end="url(#tarr)"/>

  <!-- Level 1 Subsystems -->
  <rect x="45" y="108" width="220" height="52" rx="10" fill="#eef2ff" stroke="#4f46e5" stroke-width="2.2"/>
  <text x="155" y="130" text-anchor="middle" font-size="13" font-weight="800" fill="#312e81" font-family="Noto Sans TC,sans-serif">A. 訂單解析與驗證</text>
  <text x="155" y="149" text-anchor="middle" font-size="11" font-weight="700" fill="#4f46e5" font-family="JetBrains Mono,monospace">validate_order()</text>

  <rect x="295" y="108" width="220" height="52" rx="10" fill="#f0fdfa" stroke="#0f766e" stroke-width="2.2"/>
  <text x="405" y="130" text-anchor="middle" font-size="13" font-weight="800" fill="#115e59" font-family="Noto Sans TC,sans-serif">B. 優惠計價引擎</text>
  <text x="405" y="149" text-anchor="middle" font-size="11" font-weight="700" fill="#0f766e" font-family="JetBrains Mono,monospace">calculate_pricing()</text>

  <rect x="555" y="108" width="220" height="52" rx="10" fill="#fffbeb" stroke="#d97706" stroke-width="2.2"/>
  <text x="665" y="130" text-anchor="middle" font-size="13" font-weight="800" fill="#92400e" font-family="Noto Sans TC,sans-serif">C. 狀態核銷異動</text>
  <text x="665" y="149" text-anchor="middle" font-size="11" font-weight="700" fill="#d97706" font-family="JetBrains Mono,monospace">commit_transaction()</text>

  <rect x="800" y="108" width="215" height="52" rx="10" fill="#f8fafc" stroke="#334155" stroke-width="2.2"/>
  <text x="907" y="130" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a" font-family="Noto Sans TC,sans-serif">D. 收據與日報表</text>
  <text x="907" y="149" text-anchor="middle" font-size="11" font-weight="700" fill="#475569" font-family="JetBrains Mono,monospace">generate_reports()</text>

  <!-- Lines Level 1 -> Level 2 -->
  <!-- A -> 2 leaves -->
  <path d="M 155 160 L 155 186 L 90 186 L 90 214" fill="none" stroke="#4f46e5" stroke-width="2" marker-end="url(#tarr)"/>
  <path d="M 155 186 L 218 186 L 218 214" fill="none" stroke="#4f46e5" stroke-width="2" marker-end="url(#tarr)"/>
  <!-- B -> 3 leaves -->
  <path d="M 405 160 L 405 186 L 315 186 L 315 214" fill="none" stroke="#0f766e" stroke-width="2" marker-end="url(#tarr)"/>
  <path d="M 405 186 L 405 214" fill="none" stroke="#0f766e" stroke-width="2" marker-end="url(#tarr)"/>
  <path d="M 405 186 L 495 186 L 495 214" fill="none" stroke="#0f766e" stroke-width="2" marker-end="url(#tarr)"/>
  <!-- C -> 2 leaves -->
  <path d="M 665 160 L 665 186 L 605 186 L 605 214" fill="none" stroke="#d97706" stroke-width="2" marker-end="url(#tarr)"/>
  <path d="M 665 186 L 728 186 L 728 214" fill="none" stroke="#d97706" stroke-width="2" marker-end="url(#tarr)"/>
  <!-- D -> 2 leaves -->
  <path d="M 907 160 L 907 186 L 850 186 L 850 214" fill="none" stroke="#334155" stroke-width="2" marker-end="url(#tarr)"/>
  <path d="M 907 186 L 966 186 L 966 214" fill="none" stroke="#334155" stroke-width="2" marker-end="url(#tarr)"/>

  <!-- Level 2 Leaf Functions (9 boxes) -->
  <!-- A1, A2 -->
  <rect x="30" y="218" width="120" height="68" rx="9" fill="#ffffff" stroke="#818cf8" stroke-width="1.8"/>
  <text x="90" y="240" text-anchor="middle" font-size="10.5" font-weight="800" fill="#312e81" font-family="JetBrains Mono,monospace">parse_order</text>
  <text x="90" y="257" text-anchor="middle" font-size="10.5" fill="#475569">文字拆品項</text>
  <text x="90" y="273" text-anchor="middle" font-size="10" fill="#64748b">檢查格式數量</text>

  <rect x="158" y="218" width="120" height="68" rx="9" fill="#ffffff" stroke="#818cf8" stroke-width="1.8"/>
  <text x="218" y="240" text-anchor="middle" font-size="10.5" font-weight="800" fill="#312e81" font-family="JetBrains Mono,monospace">check_stock</text>
  <text x="218" y="257" text-anchor="middle" font-size="10.5" fill="#475569">查菜單＆庫存</text>
  <text x="218" y="273" text-anchor="middle" font-size="10" fill="#64748b">不足就攔截</text>

  <!-- B1, B2, B3 -->
  <rect x="285" y="218" width="84" height="68" rx="9" fill="#ffffff" stroke="#2dd4bf" stroke-width="1.8"/>
  <text x="327" y="240" text-anchor="middle" font-size="10" font-weight="800" fill="#115e59" font-family="JetBrains Mono,monospace">subtotal</text>
  <text x="327" y="257" text-anchor="middle" font-size="10" fill="#475569">算原始小計</text>
  <text x="327" y="273" text-anchor="middle" font-size="9.5" fill="#0f766e">純函式</text>

  <rect x="373" y="218" width="84" height="68" rx="9" fill="#ffffff" stroke="#2dd4bf" stroke-width="1.8"/>
  <text x="415" y="240" text-anchor="middle" font-size="10" font-weight="800" fill="#115e59" font-family="JetBrains Mono,monospace">coupon</text>
  <text x="415" y="257" text-anchor="middle" font-size="10" fill="#475569">套用折價券</text>
  <text x="415" y="273" text-anchor="middle" font-size="9.5" fill="#0f766e">純函式</text>

  <rect x="461" y="218" width="84" height="68" rx="9" fill="#ffffff" stroke="#2dd4bf" stroke-width="1.8"/>
  <text x="503" y="240" text-anchor="middle" font-size="10" font-weight="800" fill="#115e59" font-family="JetBrains Mono,monospace">redeem</text>
  <text x="503" y="257" text-anchor="middle" font-size="10" fill="#475569">點數折抵</text>
  <text x="503" y="273" text-anchor="middle" font-size="9.5" fill="#0f766e">上限 50%</text>

  <!-- C1, C2 -->
  <rect x="553" y="218" width="112" height="68" rx="9" fill="#ffffff" stroke="#fbbf24" stroke-width="1.8"/>
  <text x="609" y="240" text-anchor="middle" font-size="10.5" font-weight="800" fill="#92400e" font-family="JetBrains Mono,monospace">deduct_inv</text>
  <text x="609" y="257" text-anchor="middle" font-size="10.5" fill="#475569">扣減庫存</text>
  <text x="609" y="273" text-anchor="middle" font-size="10" fill="#b45309">異動狀態</text>

  <rect x="673" y="218" width="112" height="68" rx="9" fill="#ffffff" stroke="#fbbf24" stroke-width="1.8"/>
  <text x="729" y="240" text-anchor="middle" font-size="10.5" font-weight="800" fill="#92400e" font-family="JetBrains Mono,monospace">update_pts</text>
  <text x="729" y="257" text-anchor="middle" font-size="10.5" fill="#475569">扣舊點＋贈新點</text>
  <text x="729" y="273" text-anchor="middle" font-size="10" fill="#b45309">滿 50 贈 1 點</text>

  <!-- D1, D2 -->
  <rect x="794" y="218" width="110" height="68" rx="9" fill="#ffffff" stroke="#94a3b8" stroke-width="1.8"/>
  <text x="849" y="240" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0f172a" font-family="JetBrains Mono,monospace">receipt</text>
  <text x="849" y="257" text-anchor="middle" font-size="10.5" fill="#475569">格式化收據</text>
  <text x="849" y="273" text-anchor="middle" font-size="10" fill="#64748b">純字串回傳</text>

  <rect x="912" y="218" width="112" height="68" rx="9" fill="#ffffff" stroke="#94a3b8" stroke-width="1.8"/>
  <text x="968" y="240" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0f172a" font-family="JetBrains Mono,monospace">daily_sum</text>
  <text x="968" y="257" text-anchor="middle" font-size="10.5" fill="#475569">營收＆補貨警示</text>
  <text x="968" y="273" text-anchor="middle" font-size="10" fill="#64748b">Counter 排行</text>

  <!-- Legend bar -->
  <rect x="30" y="306" width="994" height="36" rx="8" fill="#0f172a"/>
  <text x="527" y="329" text-anchor="middle" font-size="12.5" font-weight="800" fill="#e2e8f0" font-family="Noto Sans TC,sans-serif">🎯 設計核心：A、B、D 全部是「不改動外部資料的純函式」；只有最後一步 C 才統一修改庫存與點數，徹底防呆！</text>
</svg>"""


def make_dataflow_svg() -> str:
    """Horizontal Data Flow Pipeline SVG for the Cafe System."""
    return """<svg viewBox="0 0 980 180" width="100%" style="max-height:175px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="dfarr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0f766e"/>
    </marker>
  </defs>
  <rect x="10" y="42" width="142" height="86" rx="10" fill="#f1f5f9" stroke="#334155" stroke-width="2"/>
  <text x="81" y="72" text-anchor="middle" font-size="12.5" font-weight="800" fill="#0f172a">📥 原始輸入</text>
  <text x="81" y="92" text-anchor="middle" font-size="10.5" fill="#475569">文字點單 + 優惠碼</text>
  <text x="81" y="110" text-anchor="middle" font-size="10.5" fill="#475569">+ 會員 ID + 折點</text>

  <line x1="154" y1="85" x2="196" y2="85" stroke="#0f766e" stroke-width="3" class="flow-dash" marker-end="url(#dfarr)"/>

  <rect x="202" y="42" width="155" height="86" rx="10" fill="#eef2ff" stroke="#4f46e5" stroke-width="2.2"/>
  <text x="279" y="70" text-anchor="middle" font-size="12.5" font-weight="800" fill="#312e81">A. 驗證子系統</text>
  <text x="279" y="90" text-anchor="middle" font-size="10.5" fill="#4f46e5">輸出乾淨 items</text>
  <text x="279" y="109" text-anchor="middle" font-size="10" fill="#dc2626">失敗直接中止 ❌</text>

  <line x1="359" y1="85" x2="401" y2="85" stroke="#0f766e" stroke-width="3" class="flow-dash" marker-end="url(#dfarr)"/>

  <rect x="407" y="42" width="155" height="86" rx="10" fill="#f0fdfa" stroke="#0f766e" stroke-width="2.2"/>
  <text x="484" y="70" text-anchor="middle" font-size="12.5" font-weight="800" fill="#115e59">B. 計價引擎</text>
  <text x="484" y="90" text-anchor="middle" font-size="10.5" fill="#0f766e">小計 → 券 → 點數</text>
  <text x="484" y="109" text-anchor="middle" font-size="10" fill="#475569">回傳 pricing dict</text>

  <line x1="564" y1="85" x2="606" y2="85" stroke="#d97706" stroke-width="3" class="flow-dash" marker-end="url(#dfarr)"/>

  <rect x="612" y="42" width="155" height="86" rx="10" fill="#fffbeb" stroke="#d97706" stroke-width="2.2"/>
  <text x="689" y="70" text-anchor="middle" font-size="12.5" font-weight="800" fill="#92400e">C. 狀態核銷</text>
  <text x="689" y="90" text-anchor="middle" font-size="10.5" fill="#b45309">扣 inventory</text>
  <text x="689" y="109" text-anchor="middle" font-size="10.5" fill="#b45309">更新 members 點數</text>

  <line x1="769" y1="85" x2="811" y2="85" stroke="#0f766e" stroke-width="3" class="flow-dash" marker-end="url(#dfarr)"/>

  <rect x="817" y="42" width="152" height="86" rx="10" fill="#dcfce7" stroke="#16a34a" stroke-width="2.2"/>
  <text x="893" y="70" text-anchor="middle" font-size="12.5" font-weight="800" fill="#15803d">📤 D. 收據報表</text>
  <text x="893" y="90" text-anchor="middle" font-size="10.5" fill="#166534">顧客明細收據</text>
  <text x="893" y="109" text-anchor="middle" font-size="10.5" fill="#166534">店長營收＋補貨表</text>
</svg>"""


def make_mini_flow(steps: list[tuple[str, str, str]]) -> str:
    """Compact horizontal 3-box subsystem flow SVG."""
    w = 480
    bw = 132
    gap = 26
    parts = [
        f'<svg viewBox="0 0 {w} 86" width="100%" style="max-height:86px;display:block;" xmlns="http://www.w3.org/2000/svg">',
        '<defs><marker id="marr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 1L10 5L0 9z" fill="#0f766e"/></marker></defs>',
    ]
    for i, (title, sub, color) in enumerate(steps):
        x = 12 + i * (bw + gap)
        parts.append(f'<rect x="{x}" y="10" width="{bw}" height="64" rx="10" fill="#ffffff" stroke="{color}" stroke-width="2.2"/>')
        parts.append(f'<text x="{x + bw/2}" y="35" text-anchor="middle" font-size="12" font-weight="800" fill="{color}" font-family="Noto Sans TC,sans-serif">{html.escape(title)}</text>')
        parts.append(f'<text x="{x + bw/2}" y="56" text-anchor="middle" font-size="10" font-weight="700" fill="#475569" font-family="JetBrains Mono,Noto Sans TC,sans-serif">{html.escape(sub)}</text>')
        if i < len(steps) - 1:
            parts.append(f'<line x1="{x + bw + 2}" y1="42" x2="{x + bw + gap - 4}" y2="42" stroke="#0f766e" stroke-width="2.6" class="flow-dash" marker-end="url(#marr)"/>')
    parts.append("</svg>")
    return "".join(parts)


def build():
    slides = []

    # P.01 Cover
    slides.append(
        cover_slide(
            "CH 07",
            "大型系統拆解實戰：精品咖啡廳點餐、庫存與會員系統",
            "Top-Down Functional Decomposition · 3-Level Function Tree · Atomicity · Integration Testing",
            "真實世界的軟體不會只有 15 行！本章用<strong>一整套完整的咖啡廳營運系統</strong>貫穿全章，帶你從零讀懂複雜需求、畫出三層功能分解樹（主流程 → 子系統 → 葉子函式）、逐層實作與自動測試，並為 Ch 08–09 的物件導向重構埋下關鍵伏筆！",
        )
    )

    # P.02 Roadmap
    slides.append(
        roadmap_slide(
            "Ch 07",
            22,
            [
                ("bg-mint", "STAGE 1 · 完整需求與規則規格（P.3–4）", "讀懂系統目標、I/O 與 6 大商業規則", "釐清點餐格式、優惠疊加順序、點數上限與「交易原子性」防呆，寫程式前先把規則釘死。"),
                ("bg-sky", "STAGE 2 · 多層功能分解與資料流（P.5–7）", "3 層功能分解樹 ＋ 資料流 ＋ 模組藍圖", "把龐大系統由上而下拆成 4 大子系統、9 個葉子函式，設計核心字典契約與 5 檔模組架構。"),
                ("bg-indigo", "STAGE 3 · 四大子系統逐層實作（P.8–15）", "驗證 → 計價 → 核銷 → 報表 → 主控總裝", "每組子系統先看流程設計再實作並做 IDE 逐步追蹤，最後組裝成 15 行優雅主流程。"),
                ("bg-amber", "STAGE 4 · 測試、反思與 OOP 銜接（P.16–22）", "交易除錯劇本、自動測試與 Ch 08/09 伏筆", "寫完 6 條單元＋整合測試，回頭反思函式寫法的痛點，自然引出下一章物件導向設計！"),
            ],
            "這一章只做「同一套系統」，讓你完整體驗真實工程專案從需求文件 → 功能分解 → 分層實作 → 自動驗收的全過程！",
        )
    )

    # P.03 Requirements Overview 1 (System Scope & I/O)
    slides.append("""<section class="slide" data-title="需求規格 ①：迷你咖啡廳點餐、庫存與會員系統全景">
  <div class="slide-head">
    <span class="slide-tag tag-manga">SPEC 01 // 系統需求與輸入輸出</span>
    <h2 class="slide-h2">需求規格 ①：我們要打造什麼樣的咖啡廳系統？</h2>
  </div>
  <div class="slide-body">
    <div class="manga-split">
      <div class="panel bg-mint" style="justify-content:space-between;gap:10px;">
        <span class="sfx">SYSTEM SPEC</span>
        <div style="font-size:0.94rem;line-height:1.58;color:#1e293b;">
          <strong>☕ 營運情境：</strong>一間精品咖啡廳每天要處理現場點餐、折價券活動、會員集點折抵、即時庫存扣減，並在打烊前印出<strong>營收與低庫存補貨日報表</strong>。如果全塞進一個大迴圈，很快就會變成沒人敢改的義大利麵程式碼！
        </div>
        <div class="key-points" style="margin:0;"><strong>系統四大核心能力：</strong>
          <ul>
            <li><strong>① 訂單解析與驗證</strong>：把 <code>"拿鐵x2, 司康x1"</code> 轉成清單，檢查品項存在且庫存足夠。</li>
            <li><strong>② 多層優惠計價</strong>：依序計算原價 → 折價券 → 會員點數折抵（含上限保護）。</li>
            <li><strong>③ 庫存與會員核銷</strong>：確認交易合法後，同步扣庫存、扣舊點數並贈送新點數。</li>
            <li><strong>④ 收據與店長日報</strong>：印出整齊收據，並彙總今日營業額、熱銷排行與補貨警示。</li>
          </ul>
        </div>
      </div>
      <div style="display:flex;flex-direction:column;justify-content:center;gap:10px;">
        <div style="background:#0f172a;color:#e2e8f0;border-radius:10px;padding:10px 13px;font-family:'JetBrains Mono',monospace;font-size:0.78rem;line-height:1.52;white-space:pre-wrap;"><div style="color:#38bdf8;font-weight:800;margin-bottom:4px;font-family:'Noto Sans TC',sans-serif;">📥 系統輸入資料範例</div>menu      = {'拿鐵': 120, '美式': 90, '司康': 75}
inventory = {'拿鐵': 5,   '美式': 8,  '司康': 3}
members   = {'M01': {'name': '宇軒', 'points': 80}}

raw_order = {
  'member_id': 'M01',
  'text': '拿鐵x2, 司康x2',
  'coupon': 'SAVE40',     # 滿 300 折 40
  'use_points': 50        # 想用 50 點折抵
}</div>
        <div style="background:#0f172a;color:#86efac;border-radius:10px;padding:10px 13px;font-family:'JetBrains Mono',monospace;font-size:0.78rem;line-height:1.52;white-space:pre-wrap;"><div style="color:#fde047;font-weight:800;margin-bottom:4px;font-family:'Noto Sans TC',sans-serif;">📤 系統期望輸出（收據 ＋ 狀態更新）</div>【收據】會員：宇軒 (M01)
  拿鐵 x2 = 240 元 ｜ 司康 x2 = 150 元
  小計 390 - 折價券 40 - 點數折抵 50 = 實付 300 元
  點數異動：80 - 50 + 6(本次贈點) = 36 點
  最新庫存：拿鐵剩 3、司康剩 1（⚠️ 觸發補貨警示！）</div>
      </div>
    </div>
  </div>
""" + tip_bar("看到這麼多規則別急著寫程式！下一頁我們先把「最容易出包的 6 個商業規則與邊界條件」逐條釘死。") + "\n</section>")

    # P.04 Requirements Overview 2 (Business Rules & Edge Cases + Think First)
    slides.append(f"""<section class="slide" data-title="需求規格 ②：6 大商業規則與必防邊界條件">
  <div class="slide-head">
    <span class="slide-tag tag-manga">SPEC 02 // 精確規則與動腦思考</span>
    <h2 class="slide-h2">需求規格 ②：6 大商業規則與動腦思考</h2>
  </div>
  <div class="slide-body">
    <div class="manga-split">
      <div class="panel bg-amber" style="justify-content:space-between;gap:8px;">
        <span class="sfx">EXACT RULES</span>
        <table class="py-table" style="font-size:0.84rem;">
          <thead><tr><th style="width:28%;">規則項目</th><th style="width:72%;">精確規格（不能靠猜！）</th></tr></thead>
          <tbody>
            <tr><td><strong>1. 折扣順序</strong></td><td>先算「原價小計」→ 再套「折價券」→ 最後才折「會員點數」。</td></tr>
            <tr><td><strong>2. 優惠券規則</strong></td><td><code>SAVE40</code> 滿 300 折 40；<code>VIP15</code> 打 85 折（四捨五入）；無效碼折 0 元不當機。</td></tr>
            <tr><td><strong>3. 點數折抵</strong></td><td>1 點 = 1 元，最多折抵「券後金額的 50%」，且不可超過會員現有點數。</td></tr>
            <tr><td><strong>4. 集點規則</strong></td><td>依「最終實付金額」每滿 50 元贈 1 點（<code>final_total // 50</code>）。</td></tr>
            <tr><td><strong>5. 交易原子性</strong></td><td>同一單點 2 種商品，只要其中 1 種庫存不足，<strong>整筆訂單取消、零扣庫存</strong>！</td></tr>
            <tr><td><strong>6. 補貨警示</strong></td><td>結帳後庫存 <code>&lt; 3</code> 的商品，自動列入店長日報表的補貨清單。</td></tr>
          </tbody>
        </table>
      </div>
      <div style="display:flex;flex-direction:column;justify-content:center;gap:10px;">
        <div style="font-weight:800;font-size:0.94rem;color:#0f766e;">🧠 畫架構圖前，先想想這 3 個關鍵設計問題：</div>
        <div class="panel bg-sky" style="padding:10px 13px;gap:5px;">
          <div style="font-weight:800;font-size:0.9rem;">💭 問題 1：為什麼「檢查庫存」跟「扣減庫存」必須拆成兩個不同函式？</div>
          <div><span class="reveal-pill" data-answer="如果邊檢查邊扣庫存，第 1 項扣完、第 2 項卻缺貨時，第 1 項庫存已經被扣壞了！必須全部檢查通過才統一扣減。">想好再點我看提示</span></div>
        </div>
        <div class="panel bg-sky" style="padding:10px 13px;gap:5px;">
          <div style="font-weight:800;font-size:0.9rem;">💭 問題 2：客人點單寫成 "拿鐵x2, 拿鐵x1"（同一品項出現兩次），庫存檢查會有什麼陷阱？</div>
          <div><span class="reveal-pill" data-answer="如果只逐筆比對，拿鐵剩 2 杯時兩筆各自都 <= 2 會誤判通過！所以解析時應該先合併同品項總數量（拿鐵共 3 杯）再查庫存！">想好再點我看提示</span></div>
        </div>
        <div class="panel bg-sky" style="padding:10px 13px;gap:5px;">
          <div style="font-weight:800;font-size:0.9rem;">💭 問題 3：計價函式該直接修改會員點數，還是只回傳「算出來的金額與點數」？</div>
          <div><span class="reveal-pill" data-answer="計價應保持為純函式（只回傳計算結果不改資料），方便預覽價格與寫測試；真正確認交易時再交給核銷函式修改狀態！">想好再點我看提示</span></div>
        </div>
      </div>
    </div>
  </div>
{tip_bar("恭喜你！剛才這三個問題其實就是專業軟體架構師最重視的「原子性」、「資料正規化」與「純函式分離」！")}
</section>""")

    # P.05 Architecture Design 1: 3-Level Function Decomposition Tree (FULL STAGE SVG)
    slides.append(f"""<section class="slide" data-title="架構設計 ①：三層功能分解樹（Function Decomposition Tree）">
  <div class="slide-head">
    <span class="slide-tag tag-deep">DESIGN 01 // Top-Down 三層功能分解圖</span>
    <h2 class="slide-h2">架構設計 ①：把一個大系統拆成「主控 → 4 子系統 → 9 葉子函式」</h2>
  </div>
  <div class="slide-body" style="justify-content:space-evenly;gap:8px;">
    <div class="panel bg-slate" style="padding:10px 12px;">
      {make_decomposition_tree_svg()}
    </div>
    <div class="diag-takeaway-grid">
      <div class="diag-takeaway-card"><strong>Level 0：總指揮（主流程）</strong>只負責把 4 大子系統按順序串起來，像讀目錄一樣一眼看懂全貌（不寫繁瑣細節）。</div>
      <div class="diag-takeaway-card"><strong>Level 1：四大子系統</strong>各自負責一個大階段（驗證 / 計價 / 核銷 / 報表），把底層小函式組裝成明確能力。</div>
      <div class="diag-takeaway-card"><strong>Level 2：9 個葉子函式</strong>每個函式只做一件小事（5～12 行），規則一目了然、能單獨寫 <code>assert</code> 驗證！</div>
    </div>
  </div>
{tip_bar("這張「三層功能分解樹」就是整章的地圖！接下來我們會從葉子函式一路組裝回頂端主流程。")}
</section>""")

    # P.06 Architecture Design 2: Data Contracts & Data Flow Pipeline
    slides.append(f"""<section class="slide" data-title="架構設計 ②：資料流管線與核心資料結構契約">
  <div class="slide-head">
    <span class="slide-tag tag-deep">DESIGN 02 // 資料流與容器契約</span>
    <h2 class="slide-h2">架構設計 ②：資料怎麼在四大子系統之間流動？</h2>
  </div>
  <div class="slide-body" style="justify-content:space-evenly;gap:10px;">
    <div class="panel bg-slate" style="padding:10px 12px;">
      {make_dataflow_svg()}
    </div>
    <div class="diag-takeaway-grid">
      <div class="diag-takeaway-card"><strong>① 菜單 <code>menu: dict[str, int]</code></strong><code>{{'拿鐵': 120, '美式': 90, '司康': 75}}</code><br>只讀不改，依品名 O(1) 秒查單價。</div>
      <div class="diag-takeaway-card"><strong>② 庫存 <code>inventory: dict[str, int]</code></strong><code>{{'拿鐵': 5, '美式': 8, '司康': 3}}</code><br>只有子系統 C 才被允許扣減數值！</div>
      <div class="diag-takeaway-card"><strong>③ 會員 <code>members: dict[str, dict]</code></strong><code>{{'M01': {{'name': '宇軒', 'points': 80}}}}</code><br>依會員編號快查姓名與目前點數。</div>
    </div>
  </div>
{tip_bar("先講好「每個函式吃什麼形狀的字典、吐什麼形狀的字典」（資料契約），四個子系統就能各自獨立開發、最後一接就通！")}
</section>""")

    # P.07 Architecture Design 3: Module Layout & Bottom-Up Strategy
    mod_html = """<div class="panel bg-slate" style="padding:13px 16px;font-family:'JetBrains Mono',monospace;font-size:0.84rem;line-height:1.72;">
      <div style="font-weight:800;color:#0f766e;margin-bottom:6px;font-family:'Noto Sans TC',sans-serif;">📁 專業的 5 檔案模組化專案藍圖</div>
      <div>cafe_system/</div>
      <div>├── <strong>validator.py</strong> &nbsp;&nbsp;<span style="color:#64748b;"># 子系統 A：parse_order, check_stock, validate_order</span></div>
      <div>├── <strong>pricing.py</strong> &nbsp;&nbsp;&nbsp;&nbsp;<span style="color:#64748b;"># 子系統 B：calc_subtotal, apply_coupon, redeem_points</span></div>
      <div>├── <strong>store_ops.py</strong> &nbsp;&nbsp;<span style="color:#64748b;"># 子系統 C：deduct_inv, update_pts, commit_transaction</span></div>
      <div>├── <strong>reporter.py</strong> &nbsp;&nbsp;&nbsp;<span style="color:#64748b;"># 子系統 D：format_receipt, build_daily_summary</span></div>
      <div>├── <strong>main.py</strong> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span style="color:#64748b;"># 主控流程：run_checkout() 串接 A → B → C → D</span></div>
      <div>└── <strong>test_cafe.py</strong> &nbsp;&nbsp;<span style="color:#64748b;"># 自動測試：先測每個葉子函式，再測整筆結帳！</span></div>
    </div>
    <div class="panel bg-mint" style="padding:11px 14px;">
      <div style="font-weight:800;font-size:0.94rem;color:#0f766e;">🧭 設計「由上而下（Top-Down）」，實作「由下而上（Bottom-Up）」</div>
      <div style="font-size:0.89rem;color:#334155;line-height:1.56;">思考時從大系統往下拆出葉子；寫程式時從最底層小函式開始寫、寫一個測一個，組裝主幹時幾乎零 Bug！</div>
    </div>"""
    slides.append(
        split_code_slide(
            tag="DESIGN 03 // 模組分檔策略",
            tag_cls="tag-deep",
            title="架構設計 ③：模組分檔藍圖與「由下而上」實作策略",
            bg="bg-indigo",
            sfx="MODULAR!",
            role="prof",
            bubble_html="有了功能分解樹，連檔案怎麼分都自然浮現了！一個子系統剛好對應一支 <code>.py</code> 模組。這樣以後老闆想換促銷方案，你只需要打開 <code>pricing.py</code>，完全不怕手滑改壞庫存或收據！",
            kp_title="分層實作的三大好處：",
            kp_items=[
                "<strong>思考降載</strong>：寫 <code>apply_coupon()</code> 時完全不用管庫存或收據長怎樣。",
                "<strong>好測好抓蟲</strong>：哪個數字怪怪的，直接測對應的那顆葉子函式就好。",
                "<strong>團隊可分工</strong>：四個人可以同時各自寫 A、B、C、D 四個檔案！",
            ],
            right_html=mod_html,
            tip="接下來 P.8～P.15 我們就依序實作 A、B、C、D 四大子系統，最後在 P.15 一鍵總裝跑起來！",
        )
    )

    # P.08 Subsystem A Design
    flow_a = make_mini_flow([
        ("1. parse_order_lines", "拆品項＋合併重複項", "#4f46e5"),
        ("2. check_menu_stock", "逐項查菜單＆庫存", "#0f766e"),
        ("3. validate_order", "全通過才放行！", "#16a34a"),
    ])
    slides.append(
        split_code_slide(
            tag="SUBSYSTEM A // 設計思考",
            tag_cls="tag-deep",
            title="子系統 A 設計：訂單解析與庫存防呆（合併重複品項！）",
            bg="bg-sky",
            sfx="SUBSYSTEM A",
            role="ta",
            bubble_html="子系統 A 負責把關入口！我們把它拆成兩個葉子函式：<strong><code>parse_order_lines()</code></strong> 先把文字拆開並合併重複品項（例如 <code>'拿鐵x2, 拿鐵x1'</code> 合併成 <code>{'拿鐵': 3}</code>），再交給 <strong><code>check_menu_and_stock()</code></strong> 一次檢查菜單與庫存！",
            kp_title="入口守門員要擋掉哪四種異常？",
            kp_items=[
                "<strong>格式錯誤</strong>：沒寫 <code>x</code> 或數量不是正整數（如 <code>拿鐵x零</code>、<code>拿鐵x0</code>）。",
                "<strong>查無此品項</strong>：客人點了菜單上沒有的商品（如 <code>珍珠奶茶</code>）。",
                "<strong>庫存不足</strong>：合併後總杯數大於現有庫存，直接回報缺貨原因並中止！",
            ],
            right_html=f"""<div class="panel bg-slate" style="padding:12px 14px;gap:8px;">
              <div style="font-weight:800;font-size:0.9rem;color:#312e81;">🗺️ 子系統 A 內部呼叫流程</div>
              {flow_a}
              <div style="background:#0f172a;color:#e2e8f0;border-radius:8px;padding:9px 12px;font-family:'JetBrains Mono',monospace;font-size:0.8rem;line-height:1.55;">
                輸入：'拿鐵x2, 司康x1, 拿鐵x1'<br>
                ↓ parse_order_lines()<br>
                <span style="color:#fde047;">{{'拿鐵': 3, '司康': 1}}</span>  # 先合併再查庫存！<br>
                ↓ check_menu_and_stock()<br>
                <span style="color:#4ade80;">(True, '')</span> 或 <span style="color:#fca5a5;">(False, '拿鐵庫存不足')</span>
              </div>
            </div>""",
            tip="先合併同品項再查庫存，是這一段最容易被忽略的實務細節！下一頁馬上來看實作。",
        )
    )

    # P.09 Subsystem A Implementation
    r_a = render_runner(
        "validator.py",
        """def parse_order_lines(raw_text: str) -> dict[str, int]:
    \"\"\"解析 '拿鐵x2, 司康x1' 並合併重複品項數量。\"\"\"
    items: dict[str, int] = {}
    for part in raw_text.split(','):
        part = part.strip()
        if not part:
            continue
        if 'x' not in part:
            raise ValueError(f'點單格式錯誤：{part}')
        name, qty_str = part.split('x', 1)
        name, qty = name.strip(), int(qty_str.strip())
        if qty <= 0:
            raise ValueError(f'數量須大於 0：{name}')
        items[name] = items.get(name, 0) + qty
    return items

def check_menu_and_stock(items: dict[str, int], menu: dict, inventory: dict):
    for name, qty in items.items():
        if name not in menu:
            raise ValueError(f'菜單無此商品：{name}')
        if inventory.get(name, 0) < qty:
            raise ValueError(f'庫存不足：{name}（需 {qty}，剩 {inventory.get(name, 0)}）')

def validate_order(raw_text: str, menu: dict, inventory: dict) -> dict[str, int]:
    items = parse_order_lines(raw_text)
    check_menu_and_stock(items, menu, inventory)
    return items

menu = {'拿鐵': 120, '司康': 75}
inv  = {'拿鐵': 5, '司康': 3}
print('驗證通過：', validate_order('拿鐵x2, 司康x1, 拿鐵x1', menu, inv))""",
        [
            {"line": 1, "vars": [], "note": "定義葉子函式 parse_order_lines"},
            {"line": 14, "vars": [], "note": "用 .get() 累計合併重複品項"},
            {"line": 24, "vars": [], "note": "組合函式 validate_order 串起解析與檢查"},
        ],
        [
            "<strong>兩顆葉子各司其職</strong>：<code>parse_order_lines()</code> 只懂文字解析，完全不需要知道菜單或庫存；<code>check_menu_and_stock()</code> 只懂業務檢查，不管文字格式！",
            "<strong>失敗直接 <code>raise ValueError</code></strong>：只要有任何一項不合法就立刻喊停，完全不會動到庫存字典！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="SUBSYSTEM A // 實作與追蹤",
            tag_cls="tag-code",
            title="子系統 A 實作：validator.py（解析＋合併＋庫存守門）",
            bg="bg-mint",
            sfx="VALIDATE!",
            role="ta",
            bubble_html="看第 24–27 行的 <code>validate_order()</code>——短短 3 行就把兩個葉子函式串起來了！點「<strong>👣 逐步追蹤</strong>」走進去，觀察 <code>'拿鐵x2, 司康x1, 拿鐵x1'</code> 怎麼先被合併成 <code>{'拿鐵': 3, '司康': 1}</code> 再安全通過檢查！",
            kp_title="程式碼拆解亮點：",
            kp_items=[
                "<strong><code>split('x', 1)</code></strong>：只切第一個 <code>x</code>，防呆品名有英文。",
                "<strong>自動合併同品項</strong>：<code>items[name] = items.get(name, 0) + qty</code>。",
                "<strong>零副作用</strong>：這支檔案完全只讀不改 <code>inventory</code>。",
            ],
            right_html=r_a,
            tip="把解析與檢查拆成兩顆葉子函式後，就算未來點單來源改成網頁 JSON 而不是逗號文字，只要換掉 <code>parse_order_lines</code> 就好！",
        )
    )

    # P.10 Subsystem B Design
    flow_b = make_mini_flow([
        ("1. calc_subtotal", "加總 數量 × 單價", "#0f766e"),
        ("2. apply_coupon", "SAVE40 / VIP15", "#4f46e5"),
        ("3. redeem_points", "折點數 (上限 50%)", "#d97706"),
    ])
    slides.append(
        split_code_slide(
            tag="SUBSYSTEM B // 設計思考",
            tag_cls="tag-deep",
            title="子系統 B 設計：三段式優惠計價引擎（純函式管線）",
            bg="bg-mint",
            sfx="SUBSYSTEM B",
            role="prof",
            bubble_html="促銷計價是商業系統最容易寫亂的地方——折價券、百分比折扣、點數折抵全部絞在一起！我們把它拆成<strong>三顆獨立的純函式</strong>排成一條直線：<code>小計 ➔ 套折價券 ➔ 折會員點數</code>，每一步輸入輸出都是清楚的整數金額！",
            kp_title="三個葉子函式的數學契約：",
            kp_items=[
                "<strong><code>calc_subtotal(items, menu)</code></strong>：回傳原始總額（整數）。",
                "<strong><code>apply_coupon(subtotal, code)</code></strong>：回傳 <code>(券折金額, 券後金額)</code>。",
                "<strong><code>redeem_points(after_coupon, owned_pts, want_pts)</code></strong>：取 <code>min(want, owned, after_coupon // 2)</code>！",
            ],
            right_html=f"""<div class="panel bg-slate" style="padding:12px 14px;gap:8px;">
              <div style="font-weight:800;font-size:0.9rem;color:#0f766e;">🗺️ 子系統 B 金額流動管線</div>
              {flow_b}
              <div style="background:#0f172a;color:#e2e8f0;border-radius:8px;padding:9px 12px;font-family:'JetBrains Mono',monospace;font-size:0.8rem;line-height:1.58;">
                原價小計：390 元<br>
                ↓ apply_coupon(390, 'SAVE40') → 折 40 元，剩 <span style="color:#fde047;">350 元</span><br>
                ↓ redeem_points(350, owned=80, want=50)<br>
                  上限 = min(50, 80, 350 // 2 = 175) → 實折 <span style="color:#4ade80;">50 元</span><br>
                最終實付：<span style="color:#4ade80;font-weight:800;">300 元</span>（贈點 300 // 50 = 6 點）
              </div>
            </div>""",
            tip="看 <code>min(want_pts, owned_pts, after_coupon // 2)</code> 這一行——把三個上限規則收斂成一個 <code>min()</code>，又乾淨又絕不超折！",
        )
    )

    # P.11 Subsystem B Implementation
    r_b = render_runner(
        "pricing.py",
        """def calc_subtotal(items: dict[str, int], menu: dict[str, int]) -> int:
    return sum(menu[name] * qty for name, qty in items.items())

def apply_coupon(subtotal: int, coupon: str) -> tuple[int, int]:
    if coupon == 'SAVE40' and subtotal >= 300:
        disc = 40
    elif coupon == 'VIP15':
        disc = round(subtotal * 0.15)
    else:
        disc = 0
    return disc, subtotal - disc

def redeem_points(after_coupon: int, owned_pts: int, want_pts: int) -> tuple[int, int]:
    usable = max(0, min(want_pts, owned_pts, after_coupon // 2))
    return usable, after_coupon - usable

def calculate_pricing(items: dict, menu: dict, coupon: str, owned_pts: int, want_pts: int) -> dict:
    sub = calc_subtotal(items, menu)
    c_disc, after_c = apply_coupon(sub, coupon)
    p_used, final_total = redeem_points(after_c, owned_pts, want_pts)
    return {
        'subtotal': sub, 'coupon_disc': c_disc,
        'points_used': p_used, 'final_total': final_total,
        'earned_points': final_total // 50,
    }

menu = {'拿鐵': 120, '司康': 75}
res = calculate_pricing({'拿鐵': 2, '司康': 2}, menu, 'SAVE40', owned_pts=80, want_pts=50)
print('計價明細：', res)""",
        [
            {"line": 1, "vars": [], "note": "定義小計純函式"},
            {"line": 4, "vars": [], "note": "定義優惠券純函式"},
            {"line": 13, "vars": [], "note": "定義點數折抵純函式（50% 上限保護）"},
            {"line": 17, "vars": [], "note": "組合函式 calculate_pricing 串起三階段計價"},
        ],
        [
            "<strong>為什麼回傳一個 <code>pricing</code> 字典？</strong>因為金額有 5 個欄位（原價、券折、點折、實付、贈點），包成有欄位名的字典比回傳 5 元素元組好讀一百倍！",
            "<strong>100% 純函式</strong>：這個模組完全不改外部資料，你可以拿它做「結帳前即時試算金額」預覽！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="SUBSYSTEM B // 實作與追蹤",
            tag_cls="tag-code",
            title="子系統 B 實作：pricing.py（三層純函式計價引擎）",
            bg="bg-sky",
            sfx="PRICING!",
            role="prof",
            bubble_html="你看 <code>calculate_pricing()</code>，因為底層三顆葉子函式拆得夠乾淨，組合起來就跟寫算式一樣直白！按「<strong>👣 逐步追蹤</strong>」跟進去看看 390 元怎麼一步步算出 300 元實付與 6 點贈點。",
            kp_title="純函式計價的三大優勢：",
            kp_items=[
                "<strong>負數防呆</strong>：<code>max(0, min(...))</code> 擋掉有人亂傳 <code>want_pts = -10</code>。",
                "<strong>規則獨立</strong>：日後新增「週五買一送一」只需改 <code>apply_coupon()</code>。",
                "<strong>支援預覽</strong>：不扣庫存、不改點數就能先算給客人看！",
            ],
            right_html=r_b,
            tip="整個計價引擎全部採用整數新台幣運算，完全避開 Ch 02 提過的浮點數 <code>0.00000000000000004</code> 陷阱！",
        )
    )

    # P.12 Subsystem C Design
    flow_c = make_mini_flow([
        ("前置檢查全通過", "A 驗證 + B 計價完成", "#0f766e"),
        ("1. deduct_inventory", "逐項扣減現有庫存", "#d97706"),
        ("2. update_points", "扣舊點 + 贈新點", "#4f46e5"),
    ])
    slides.append(
        split_code_slide(
            tag="SUBSYSTEM C // 設計思考",
            tag_cls="tag-deep",
            title="子系統 C 設計：集中異動狀態與交易一致性（Atomicity）",
            bg="bg-amber",
            sfx="COMMIT!",
            role="prof",
            bubble_html="在軟體架構裡有個黃金法則：<strong>「把會修改資料的程式（副作用）集中在最後一小塊！」</strong>前面 A 驗證與 B 計價都不改資料，直到確定 100% 沒問題，才由子系統 C 一口氣把庫存與會員點數更新到位。",
            kp_title="集中狀態異動的兩大好處：",
            kp_items=[
                "<strong>零半套資料</strong>：驗證階段失敗時，庫存與點數完全沒被碰過，不必手忙腳亂復原。",
                "<strong>抓蟲超快</strong>：只要發現庫存或點數數字怪怪的，全系統只有 <code>store_ops.py</code> 會改它！",
                "<strong>點數更新公式</strong>：<code>新點數 = 舊點數 - points_used + earned_points</code>。",
            ],
            right_html=f"""<div class="panel bg-slate" style="padding:12px 14px;gap:8px;">
              <div style="font-weight:800;font-size:0.9rem;color:#b45309;">🗺️ 子系統 C 安全核銷流程</div>
              {flow_c}
              <div style="background:#0f172a;color:#e2e8f0;border-radius:8px;padding:9px 12px;font-family:'JetBrains Mono',monospace;font-size:0.8rem;line-height:1.58;">
                異動前：inventory = {{'拿鐵': 5, '司康': 3}} ｜ 宇軒 = 80 點<br>
                ↓ commit_transaction()<br>
                <span style="color:#4ade80;">異動後：inventory = {{'拿鐵': 3, '司康': 1}} ｜ 宇軒 = 36 點</span><br>
                <span style="color:#94a3b8;">(80 - 50 折抵 + 6 贈點 = 36 點)</span>
              </div>
            </div>""",
            tip="這就是資料庫與電商系統常說的「交易提交（Commit）」思維——驗證與計算全部成功，才真正寫入狀態！",
        )
    )

    # P.13 Subsystem C Implementation
    r_c = render_runner(
        "store_ops.py",
        """def deduct_inventory(items: dict[str, int], inventory: dict[str, int]) -> None:
    for name, qty in items.items():
        inventory[name] -= qty

def update_member_points(member: dict, used_pts: int, earned_pts: int) -> int:
    member['points'] = member['points'] - used_pts + earned_pts
    return member['points']

def commit_transaction(items: dict, pricing: dict, inventory: dict, member: dict) -> int:
    deduct_inventory(items, inventory)
    return update_member_points(member, pricing['points_used'], pricing['earned_points'])

inv = {'拿鐵': 5, '司康': 3}
member = {'name': '宇軒', 'points': 80}
pricing = {'points_used': 50, 'earned_points': 6}

new_pts = commit_transaction({'拿鐵': 2, '司康': 2}, pricing, inv, member)
print('更新後庫存：', inv)
print('更新後點數：', new_pts, '| 會員資料：', member)""",
        [
            {"line": 1, "vars": [], "note": "定義庫存扣減函式"},
            {"line": 5, "vars": [], "note": "定義會員點數更新函式"},
            {"line": 9, "vars": [], "note": "組合核銷函式 commit_transaction"},
        ],
        [
            "<strong>型別標註 <code>-&gt; None</code> 的語意</strong>：刻意標出 <code>deduct_inventory(...) -&gt; None</code>，明確告訴團隊「這個函式會原地修改 <code>inventory</code> 字典，沒有回傳值」！",
            "<strong>簡短卻極度關鍵</strong>：子系統 C 只有 10 行，但把整個系統所有會改動狀態的操作集中收管，維護起來超安心。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="SUBSYSTEM C // 實作與追蹤",
            tag_cls="tag-code",
            title="子系統 C 實作：store_ops.py（庫存與點數集中核銷）",
            bg="bg-mint",
            sfx="STATE OPS",
            role="ta",
            bubble_html="你看子系統 C 雖然短短幾行，卻承擔了最敏感的「改庫存、改點數」任務！點擊「<strong>👣 逐步追蹤</strong>」觀察 <code>inv</code> 和 <code>member</code> 兩個字典怎麼在 <code>commit_transaction()</code> 裡精準更新。",
            kp_title="設計重點提醒：",
            kp_items=[
                "<strong>明確標註副作用</strong>：回傳 <code>None</code> 表示原地修改字典。",
                "<strong>不重複寫計算規則</strong>：要扣幾點、贈幾點全部直接拿子系統 B 算好的 <code>pricing</code>。",
                "<strong>易於除錯</strong>：全系統只有這兩顆函式會修改庫存與點數。",
            ],
            right_html=r_c,
            tip="如果還想做「訪客結帳（非會員）」，只要在 <code>commit_transaction</code> 裡加一行 <code>if member is not None:</code> 就能輕鬆相容！",
        )
    )

    # P.14 Subsystem D Implementation (Receipt & Daily Summary)
    r_d = render_runner(
        "reporter.py",
        """from collections import Counter

def format_receipt(member_name: str, items: dict, menu: dict, pricing: dict, new_pts: int) -> str:
    lines = [f'=== 收據（會員：{member_name}）===']
    for name, qty in items.items():
        lines.append(f'  {name} x{qty} = {menu[name] * qty:,} 元')
    lines.append(f"  小計 {pricing['subtotal']} - 券折 {pricing['coupon_disc']} - 點折 {pricing['points_used']}")
    lines.append(f"  ▶ 實付：{pricing['final_total']:,} 元（最新點數：{new_pts}）")
    return '\\n'.join(lines)

def build_daily_summary(orders: list[dict], inventory: dict, low_limit: int = 3) -> str:
    total_rev = sum(o['pricing']['final_total'] for o in orders)
    sold = Counter()
    for o in orders:
        sold.update(o['items'])
    low_stock = [k for k, v in inventory.items() if v < low_limit]
    return (
        f'📊 今日完成 {len(orders)} 筆｜總營收 {total_rev:,} 元\\n'
        f'🏆 熱銷排行：{sold.most_common(2)}\\n'
        f'⚠️ 低庫存補貨警示：{low_stock or "目前充足"}'
    )

menu = {'拿鐵': 120, '司康': 75}
p = {'subtotal': 390, 'coupon_disc': 40, 'points_used': 50, 'final_total': 300}
print(format_receipt('宇軒', {'拿鐵': 2, '司康': 2}, menu, p, 36))
print(build_daily_summary([{'items': {'拿鐵': 2, '司康': 2}, 'pricing': p}], {'拿鐵': 3, '司康': 1}))""",
        [
            {"line": 3, "vars": [], "note": "定義顧客收據排版函式"},
            {"line": 11, "vars": [], "note": "定義店長日報表函式（營收、熱銷、補貨警示）"},
            {"line": 15, "vars": [], "note": "Counter.update() 自動把多筆訂單銷量累加起來"},
        ],
        [
            "<strong><code>Counter.update(dict)</code> 超方便</strong>：當 <code>sold</code> 是 <code>Counter</code> 時，把每筆訂單的 <code>{'拿鐵': 2, '司康': 2}</code> 餵給 <code>sold.update()</code>，就會自動把各商品總銷量全部加總！",
            "<strong>只回傳字串、不直接 <code>print()</code></strong>：讓收據與日報表可以彈性拿去印螢幕、寫入檔案或發送通知。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="SUBSYSTEM D // 實作與追蹤",
            tag_cls="tag-code",
            title="子系統 D 實作：reporter.py（收據排版與店長補貨日報）",
            bg="bg-indigo",
            sfx="REPORTS!",
            role="prof",
            bubble_html="最後一塊拼圖是呈現層 <code>reporter.py</code>！把顧客看到的<strong>收據</strong>與店長看到的<strong>營收＋低庫存補貨日報</strong>做成兩個純字串回傳函式，完全不干擾前面的商業計算邏輯。",
            kp_title="報表設計三大技巧：",
            kp_items=[
                "<strong><code>Counter.update()</code></strong>：跨多筆訂單自動累計熱銷排行榜。",
                "<strong>低庫存門檻參數化</strong>：<code>low_limit=3</code> 方便店長隨時調整警示線。",
                "<strong>千分位排版</strong>：<code>{total_rev:,}</code> 讓金額一目了然。",
            ],
            right_html=r_d,
            tip="到這裡，9 顆葉子函式全部完工！下一頁我們要把它們組裝成 Level 0 主控流程 <code>run_checkout()</code> 實際跑起來！",
        )
    )

    # P.15 Level 0 End-to-End Integration
    r_main = render_runner(
        "main_system.py",
        """from collections import Counter

def parse_order_lines(raw_text):
    items = {}
    for p in raw_text.split(','):
        if p.strip():
            n, q = p.split('x', 1)
            n, q = n.strip(), int(q.strip())
            if q <= 0: raise ValueError('數量須大於 0')
            items[n] = items.get(n, 0) + q
    return items

def validate_order(raw_text, menu, inv):
    items = parse_order_lines(raw_text)
    for n, q in items.items():
        if n not in menu: raise ValueError(f'無此商品：{n}')
        if inv.get(n, 0) < q: raise ValueError(f'庫存不足：{n}')
    return items

def calculate_pricing(items, menu, coupon, owned_pts, want_pts):
    sub = sum(menu[n] * q for n, q in items.items())
    c_disc = 40 if (coupon == 'SAVE40' and sub >= 300) else (round(sub * 0.15) if coupon == 'VIP15' else 0)
    after_c = sub - c_disc
    p_used = max(0, min(want_pts, owned_pts, after_c // 2))
    final_total = after_c - p_used
    return {'subtotal': sub, 'coupon_disc': c_disc, 'points_used': p_used, 'final_total': final_total, 'earned_points': final_total // 50}

def commit_transaction(items, pricing, inv, member):
    for n, q in items.items(): inv[n] -= q
    member['points'] = member['points'] - pricing['points_used'] + pricing['earned_points']
    return member['points']

# === LEVEL 0 主控流程：短短 10 行優雅串起四大子系統！ ===
def run_checkout(req, menu, inv, members, log):
    member = members[req['member_id']]
    items = validate_order(req['text'], menu, inv)            # A. 驗證
    pricing = calculate_pricing(items, menu, req['coupon'], member['points'], req['use_points'])  # B. 計價
    new_pts = commit_transaction(items, pricing, inv, member) # C. 核銷
    log.append({'items': items, 'pricing': pricing})          # D. 紀錄
    return f"✅ {member['name']} 實付 {pricing['final_total']} 元（點數剩 {new_pts}）"

menu = {'拿鐵': 120, '司康': 75}
inv  = {'拿鐵': 5, '司康': 3}
members = {'M01': {'name': '宇軒', 'points': 80}}
orders_log = []

for req in [
    {'member_id': 'M01', 'text': '拿鐵x2, 司康x2', 'coupon': 'SAVE40', 'use_points': 50},
    {'member_id': 'M01', 'text': '拿鐵x1, 司康x2', 'coupon': '',       'use_points': 0},
]:
    try:
        print(run_checkout(req, menu, inv, members, orders_log))
    except ValueError as e:
        print('❌ 訂單攔截：', e)

print('最終庫存（第 2 單未誤扣！）：', inv)""",
        [
            {"line": 34, "vars": [], "note": "定義 Level 0 主控流程 run_checkout"},
            {"line": 36, "vars": [], "note": "依序呼叫 A 驗證 → B 計價 → C 核銷 → D 紀錄"},
            {"line": 52, "vars": [], "note": "第 1 單成功結帳；第 2 單因司康只剩 1 個被安全攔截！"},
        ],
        [
            "<strong>看看第 34–40 行的 <code>run_checkout()</code>！</strong>因為前面做足了三層功能分解，整個系統最頂層的主流程只有短短 7 行，讀起來就像一篇清晰的中文企劃書！",
            "<strong>驗證交易原子性</strong>：第 2 單點了 <code>拿鐵x1, 司康x2</code>，雖然拿鐵庫存足夠，但司康只剩 1 個；系統直接攔截整筆訂單，<strong>拿鐵庫存依然保持 3 杯、一滴沒誤扣</strong>！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="LEVEL 0 // 系統總裝實戰",
            tag_cls="tag-deep",
            title="系統總裝：Level 0 主流程 run_checkout() 端對端運行！",
            bg="bg-mint",
            sfx="ALL TOGETHER!",
            role="prof",
            bubble_html="最療癒的時刻來了！看第 34 行的 <code>run_checkout()</code>——A 驗證、B 計價、C 核銷、D 紀錄一氣呵成！第 1 單順利結帳，第 2 單因為司康不夠被安全擋下，連帶同一單的拿鐵也沒被誤扣！",
            kp_title="端對端驗證了什麼？",
            kp_items=[
                "<strong>主流程超精簡</strong>：頂層只留 7 行高階步驟，細節全藏在下層函式。",
                "<strong>錯誤不污染資料</strong>：第 2 單失敗後，<code>inv</code> 完美維持 <code>{'拿鐵': 3, '司康': 1}</code>。",
                "<strong>結構對齊分解樹</strong>：程式碼跟 P.5 的功能分解樹 100% 一致！",
            ],
            right_html=r_main,
            tip="在真實專案裡，第 3–31 行的函式會分別放在 <code>validator.py</code>、<code>pricing.py</code>、<code>store_ops.py</code>，<code>main.py</code> 只需要 <code>import</code> 它們進來！",
        )
    )

    # P.16 Scenario: Half-Committed Transaction Bug
    slides.append(
        scenario_slide(
            "結帳當機慘案：客人的點數被扣掉了，司康卻顯示缺貨沒買成！",
            [
                ("bg-amber", "OH NO!!", "student", "", "老師救命！我一開始沒拆函式，寫在同一個迴圈裡「邊扣會員點數、邊扣商品庫存」，結果客人點數扣了 50 點後，跑到第二個商品才發現司康沒貨，客人沒買到咖啡、點數卻憑空消失了！"),
                ("bg-indigo", "MIXED OPS!", "ta", "", "這就是把<strong>「驗證檢查」</strong>跟<strong>「修改狀態」</strong>混在一起的經典災難！只要中途任何一步失敗，前面已經改動的字典就變成「半套髒資料」了！"),
                ("bg-sky", "PURE FIRST", "student", "", "難怪我們要把系統拆成「A 驗證（只讀）→ B 計價（純函式）→ C 核銷（最後才改）」三個階段！"),
                ("bg-mint", "ATOMICITY", "prof", "", "完全答對！先讀、先算、全部過關才一口氣寫入——這不只在 Python 好用，也是所有金融與電商系統守護帳務一致性的核心原則！"),
            ],
            "只要看到同一個函式裡「一下檢查錯誤、一下偷改外部字典」，就是該拆開成「驗證」與「核銷」的訊號！",
        )
    )

    # P.17 Automated Unit + Integration Tests
    r_test = render_runner(
        "test_cafe.py",
        """def apply_coupon(sub, code):
    if code == 'SAVE40' and sub >= 300: return 40, sub - 40
    if code == 'VIP15': d = round(sub * 0.15); return d, sub - d
    return 0, sub

def redeem_points(after_c, owned, want):
    used = max(0, min(want, owned, after_c // 2))
    return used, after_c - used

# === 單元測試：針對每顆葉子函式測正常與邊界 ===
assert apply_coupon(300, 'SAVE40') == (40, 260)   # 剛好滿 300 邊界
assert apply_coupon(299, 'SAVE40') == (0, 299)    # 差 1 元未滿 300！
assert apply_coupon(500, 'BAD_CODE') == (0, 500)  # 無效優惠碼不當機

assert redeem_points(200, owned=500, want=500) == (100, 100)  # 觸發 50% 上限！
assert redeem_points(200, owned=30,  want=80)  == (30, 170)   # 不可超出現有點數
assert redeem_points(200, owned=50,  want=-10) == (0, 200)    # 負數防呆

print('✅ 全部 6 項葉子函式自動驗證全數通過！')""",
        [
            {"line": 11, "vars": [], "note": "測試剛好滿 300 與差 1 元（299）的門檻邊界"},
            {"line": 15, "vars": [], "note": "測試點數折抵不得超過應付金額 50%"},
            {"line": 17, "vars": [], "note": "測試負數點數防呆"},
        ],
        [
            "<strong>為什麼功能拆細了才好寫測試？</strong>因為 <code>apply_coupon()</code> 跟 <code>redeem_points()</code> 都是純函式，不需要準備菜單、庫存或會員字典，一行 <code>assert</code> 就能把 299 元、50% 上限、負數等邊界全部鎖死！",
            "<strong>測試邊界值（Boundary Testing）</strong>：規則寫「滿 300 折 40」，一定要同時測 <code>299</code> 跟 <code>300</code>——這最容易抓出寫成 <code>&gt;</code> 還是 <code>&gt;=</code> 的小手誤！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 4 // 自動化測試",
            tag_cls="tag-code",
            title="測試安全網：針對葉子函式撰寫邊界 assert 單元測試",
            bg="bg-sky",
            sfx="UNIT TEST!",
            role="ta",
            bubble_html="這就是為什麼我們要費心把系統拆成 9 顆葉子函式！每一顆葉子都可以單獨拿出來做<strong>單元測試（Unit Test）</strong>——測 299 元、測 300 元、測 50% 點數上限、測負數防呆，一秒就知道規則有沒有寫歪！",
            kp_title="這 6 條測試幫我們鎖住了什麼？",
            kp_items=[
                "<strong>門檻邊界</strong>：<code>299</code> vs <code>300</code> 確認 <code>&gt;=</code> 沒寫錯。",
                "<strong>比例上限</strong>：500 點買 200 元商品，最多只能折 100 元。",
                "<strong>異常輸入</strong>：無效優惠碼與負數點數都能安全回傳 0 折抵。",
            ],
            right_html=r_test,
            tip="養成「每修一個 Bug，就補一條 <code>assert</code> 永遠鎖住它」的習慣，你的系統會越來越穩固！",
        )
    )

    # P.18 Reflection & Bridge to Ch 08 (OOP) & Ch 09 (OOP Redesign)
    bridge_html = """<table class="py-table">
      <thead>
        <tr>
          <th style="width:26%;">Ch 07 函式拆解的痛點</th>
          <th style="width:37%;">剛才你親眼看到的現象</th>
          <th style="width:37%;">Ch 08 / Ch 09 物件導向（OOP）解法</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>1. 字典到處傳來傳去</strong></td>
          <td><code>run_checkout(req, menu, inv, members, log)</code> 一次傳 5 個參數！</td>
          <td>把狀態收進 <strong><code>CafeStore</code> 物件</strong>裡，方法直接操作自己的屬性！</td>
        </tr>
        <tr>
          <td><strong>2. 資料與行為分家</strong></td>
          <td>會員點數放在 <code>member['points']</code>，改點數的函式卻散落在別處。</td>
          <td>設計 <strong><code>Member</code> 類別</strong>，由 <code>member.redeem()</code> 自己保護點數規則！</td>
        </tr>
        <tr>
          <td><strong>3. 字典鍵名易拼錯</strong></td>
          <td>把 <code>'points'</code> 不小心打成 <code>'point'</code>，執行到一半才炸 <code>KeyError</code>。</td>
          <td>用 <strong>類別屬性 / <code>dataclass</code></strong> 明確定義欄位，IDE 自動補全零拼錯！</td>
        </tr>
      </tbody>
    </table>
    <div class="panel bg-indigo" style="padding:11px 14px;">
      <div style="font-weight:800;font-size:0.94rem;color:#3730a3;">🚀 預告：Ch 08 物件導向設計 ➔ Ch 09 用 OOP 全面重構這套咖啡廳系統！</div>
      <div style="font-size:0.89rem;color:#334155;line-height:1.55;">先親手體驗過「純函式＋字典」寫大型系統的極限，接下來學 <code>class</code> 與物件導向時，你會立刻明白 OOP 為什麼能讓大專案瞬間變得如此優雅！</div>
    </div>"""
    slides.append(
        split_code_slide(
            tag="BRIDGE // 銜接 Ch 08 & Ch 09",
            tag_cls="tag-deep",
            title="架構反思：函式拆解很棒，但系統再長大會遇到什麼痛點？",
            bg="bg-amber",
            sfx="NEXT: OOP!",
            role="prof",
            bubble_html="這套咖啡廳系統用「多層功能分解」已經寫得很整齊了！但先別急著慶祝——仔細看 <code>run_checkout(req, menu, inv, members, log)</code>，是不是覺得<strong>這堆字典一直被傳來傳去</strong>？這正是我們即將在 Ch 08 學物件導向、並在 Ch 09 重構這套系統的最佳理由！",
            kp_title="記住這三個真實痛點：",
            kp_items=[
                "<strong>參數串太長</strong>：函式動不動要吃 4～5 個字典參數。",
                "<strong>資料沒保護傘</strong>：任何人都能直接改 <code>inv['拿鐵'] = -99</code>。",
                "<strong>擴充成本變高</strong>：若商品要加「冰塊甜度、成本價」，字典結構會越來越難管。",
            ],
            right_html=bridge_html,
            tip="功能分解（Ch 07）跟物件導向（Ch 08–09）不是誰取代誰，而是相輔相成——物件裡的方法一樣需要好的功能拆解！",
        )
    )

    # P.19 Deep Q&A
    slides.append(
        qa_slide(
            "功能分解常見困惑：函式要拆多細？參數太多怎麼辦？",
            [
                ("把一個系統拆成 9 個小函式，會不會拆得太碎、反而要一直跳來跳去看？",
                 "好的拆解是<strong>「每層只看一個抽象高度」</strong>！讀 <code>run_checkout()</code> 時你只需要看懂 A → B → C → D 四行，根本不用跳進細節；只有想改折價券規則時，才直接打開 <code>apply_coupon()</code>。這反而大幅降低了大腦負擔！"),
                ("怎麼判斷一個子問題還需不需要「再往下拆成更細的子函式」？",
                 "問自己兩個問題：① 這個函式裡是不是同時混著「兩個不同階段」（例如既要切字串又要查庫存）？② 裡面有沒有一段核心規則（例如 50% 點數上限）值得單獨寫 <code>assert</code> 測試？只要任一題答「是」，就值得再往下拆一層！"),
                ("純函式（Pure Function）跟會改外部資料的函式，為什麼建議分開寫？",
                 "純函式「相同輸入永遠給相同輸出、不改外部狀態」，超級容易閱讀、預覽與寫單元測試；把會修改狀態的動作集中收在最後一個小模組（如 <code>store_ops.py</code>），能讓資料流向乾淨透明、除錯速度倍增。"),
            ],
            "記住這句建築師名言：「好的系統不是一次寫出來的，是先畫清楚分工邊界，再一塊一塊穩穩蓋出來的！」",
        )
    )

    # P.20 Quiz 1
    slides.append(
        quiz_slide(
            "系統規則追蹤 ①：折扣順序與 50% 點數上限",
            """sub = 360
# 規則：先套 SAVE40（滿 300 折 40），再折點數（上限為券後金額 50%）
after_c = sub - (40 if sub >= 300 else 0)
owned, want = 200, 200
used = max(0, min(want, owned, after_c // 2))
final_total = after_c - used
earned = final_total // 50
print(used, final_total, earned)""",
            "請問客人買 360 元、用 <code>SAVE40</code> 並想折 200 點時，實際折抵點數、實付金額與本次贈點依序是？",
            [
                ("A", "200 120 2"),
                ("B", "160 160 3"),
                ("C", "180 140 2"),
                ("D", "160 160 7"),
            ],
            "B",
            "先套 SAVE40：360 - 40 = 320 元；點數上限是券後金額 320 的 50% = 160 點，所以雖然客人想折 200 點，實際只能折 160 點！實付 320 - 160 = 160 元；贈點依實付 160 // 50 = 3 點！",
            "先算券後金額、再套 50% 上限、最後用實付金額算贈點，一步步跟著規格走就零失誤！",
        )
    )

    # P.21 Quiz 2
    slides.append(
        quiz_slide(
            "架構設計判斷 ②：為什麼必須先合併重複品項再查庫存？",
            """inv = {'拿鐵': 2}
raw = '拿鐵x2, 拿鐵x1'
# 寫法甲：邊拆邊查（不合併）
# 寫法乙：先合併成 {'拿鐵': 3} 再一次查庫存
items = {}
for p in raw.split(','):
    n, q = p.split('x')
    items[n.strip()] = items.get(n.strip(), 0) + int(q)
ok = all(inv.get(n, 0) >= q for n, q in items.items())
print(items, ok)""",
            "當庫存只剩 2 杯拿鐵，客人卻輸入 <code>'拿鐵x2, 拿鐵x1'</code> 時，寫法乙會印出什麼？",
            [
                ("A", "{'拿鐵': 2} True"),
                ("B", "{'拿鐵': 3} True"),
                ("C", "{'拿鐵': 3} False"),
                ("D", "{'拿鐵': 1} True"),
            ],
            "C",
            "寫法乙把兩次出現的拿鐵合併成 {'拿鐵': 3}，再比對庫存 2 >= 3 得到 False，成功攔截超賣！如果用不合併的寫法甲，2<=2 且 1<=2 會誤判通過導致賣出負庫存！",
            "這就是系統設計階段「先正規化資料，再做業務驗證」的重要原因！",
        )
    )

    # P.22 Summary
    slides.append(
        summary_slide(
            "Ch 07",
            "點擊底線檢核六大系統拆解核心心法",
            [
                ("bg-mint", "面對大型系統時，設計與實作的方向口訣分別是什麼？", "設計「由上而下（Top-Down）」拆出功能樹；實作「由下而上（Bottom-Up）」先寫並測試葉子函式"),
                ("bg-sky", "為什麼「驗證庫存」跟「扣減庫存」一定要拆成兩個函式？", "確保交易原子性（Atomicity）：全部商品都檢查通過才扣減，絕不扣出半套髒資料"),
                ("bg-indigo", "解析 <code>'拿鐵x2, 拿鐵x1'</code> 時，查庫存前必須先做哪一步？", "先用字典合併同一品項總數量（拿鐵共 3 杯），避免超賣漏洞"),
                ("bg-amber", "把計價引擎寫成「純函式（Pure Function）」有哪兩大好處？", "不改動外部資料，方便結帳前試算預覽，且能用一行 assert 輕鬆做單元測試"),
                ("bg-slate", "測試「滿 300 折 40」這類門檻規則時，最該測哪兩個邊界金額？", "同時測 299（未達門檻）與 300（剛好達標），抓出 > 與 >= 寫錯的 Bug"),
                ("bg-mint", "Ch 07 純函式＋字典寫法出現哪個痛點，將引出 Ch 08–09 物件導向？", "多個大字典在函式間傳來傳去、資料與行為分離、字典鍵名易拼錯且缺乏保護"),
            ],
            next_href=None,
            next_label=None,
        )
    )

    write_deck(
        Path("Python/Slide/py07_system_decomposition.html"),
        "Ch 07：大型系統拆解實戰 — 迷你咖啡廳點餐、庫存與會員系統",
        "Ch 07：大型系統功能分解 — 需求 → 分解樹 → 分層實作",
        slides,
    )


if __name__ == "__main__":
    build()
