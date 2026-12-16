#!/usr/bin/env python3
"""
Build Ch 06: Comprehensive Problem Solving (23 slides).
Every complex problem follows a clear 3-slide pedagogical rhythm:
  1) Problem Brief & Think-First slide (requirements, sample I/O, edge cases, interactive hints)
  2) Design & SVG Flowchart slide (visual flowchart, container choices, function breakdown)
  3) Implementation & IDE Step-Trace slide (clean Python code + real sys.settrace() debugger)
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


def make_flowchart_svg(nodes: list[dict], height: int = 390) -> str:
    """
    Generate a clean, crisp, responsive vertical SVG flowchart with optional side branch.
    Each node dict:
      { "label": str, "sub": str, "kind": "start"|"step"|"decision"|"end", "branch": (cond_txt, target_txt) | None }
    """
    n = len(nodes)
    w = 520
    pad_top = 14
    box_h = 54
    gap = 24
    total_h = pad_top * 2 + n * box_h + (n - 1) * gap
    h = max(height, total_h)
    has_branch = any(nd.get("branch") for nd in nodes)
    cx = 185 if has_branch else 260
    box_w = 270 if has_branch else 360

    palette = {
        "start": ("#0f766e", "#f0fdfa", "#115e59"),
        "step": ("#334155", "#ffffff", "#0f172a"),
        "decision": ("#d97706", "#fffbeb", "#92400e"),
        "end": ("#4f46e5", "#eef2ff", "#312e81"),
    }

    parts = [
        f'<svg viewBox="0 0 {w} {h}" width="100%" style="max-height:min(45vh, 345px);display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">',
        '<defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        '<path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/></marker>'
        '<marker id="arr-warn" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        '<path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/></marker></defs>',
    ]

    for i, nd in enumerate(nodes):
        y = pad_top + i * (box_h + gap)
        x = cx - box_w // 2
        kind = nd.get("kind", "step")
        stroke, fill, ink = palette.get(kind, palette["step"])
        rx = 24 if kind in ("start", "end") else (12 if kind == "decision" else 10)
        dash = ' stroke-dasharray="6 3"' if kind == "decision" else ""

        # Main node box
        parts.append(
            f'<rect x="{x}" y="{y}" width="{box_w}" height="{box_h}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="2.2"{dash}/>'
        )
        lbl = html.escape(nd["label"])
        sub = html.escape(nd.get("sub", ""))
        if sub:
            parts.append(
                f'<text x="{cx}" y="{y + 23}" text-anchor="middle" font-size="14" font-weight="800" fill="{ink}" '
                f'font-family="Noto Sans TC, sans-serif">{lbl}</text>'
            )
            parts.append(
                f'<text x="{cx}" y="{y + 42}" text-anchor="middle" font-size="11.5" font-weight="600" fill="#475569" '
                f'font-family="JetBrains Mono, Noto Sans TC, sans-serif">{sub}</text>'
            )
        else:
            parts.append(
                f'<text x="{cx}" y="{y + 32}" text-anchor="middle" font-size="14.5" font-weight="800" fill="{ink}" '
                f'font-family="Noto Sans TC, sans-serif">{lbl}</text>'
            )

        # Downward arrow to next node
        if i < n - 1:
            y1 = y + box_h
            y2 = y + box_h + gap - 2
            parts.append(
                f'<line x1="{cx}" y1="{y1}" x2="{cx}" y2="{y2}" stroke="#475569" stroke-width="2.2" marker-end="url(#arr)"/>'
            )
            if nd.get("down_label"):
                dl = html.escape(nd["down_label"])
                parts.append(
                    f'<text x="{cx + 8}" y="{y1 + gap // 2 + 4}" font-size="11" font-weight="800" fill="#0f766e" '
                    f'font-family="Noto Sans TC, sans-serif">{dl}</text>'
                )

        # Optional side branch box
        if nd.get("branch"):
            cond_txt, target_txt = nd["branch"]
            bx1 = x + box_w
            bx2 = bx1 + 42
            by = y + box_h // 2
            parts.append(
                f'<line x1="{bx1}" y1="{by}" x2="{bx2 - 2}" y2="{by}" stroke="#d97706" stroke-width="2" marker-end="url(#arr-warn)"/>'
            )
            parts.append(
                f'<text x="{bx1 + 20}" y="{by - 6}" text-anchor="middle" font-size="10.5" font-weight="800" fill="#b45309" '
                f'font-family="Noto Sans TC, sans-serif">{html.escape(cond_txt)}</text>'
            )
            bw = w - bx2 - 12
            parts.append(
                f'<rect x="{bx2}" y="{y + 7}" width="{bw}" height="{box_h - 14}" rx="8" '
                f'fill="#fef3c7" stroke="#d97706" stroke-width="1.8"/>'
            )
            parts.append(
                f'<text x="{bx2 + bw // 2}" y="{by + 4}" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e" '
                f'font-family="Noto Sans TC, sans-serif">{html.escape(target_txt)}</text>'
            )

    parts.append("</svg>")
    return "".join(parts)


def problem_brief_slide(
    *,
    num: str,
    title: str,
    story_html: str,
    sample_in: str,
    sample_out: str,
    edge_cases: list[str],
    think_prompts: list[tuple[str, str]],
    tip: str,
) -> str:
    edges_li = "".join(f"<li>{e}</li>" for e in edge_cases)
    prompts_html = "".join(
        f"""<div class="panel bg-sky" style="padding:11px 14px;gap:6px;">
          <div style="font-weight:800;font-size:0.95rem;color:#0f172a;">💭 思考 {idx}：{q}</div>
          <div><span class="reveal-pill" data-answer="{html.escape(ans, quote=True)}">想好再點我看提示</span></div>
        </div>"""
        for idx, (q, ans) in enumerate(think_prompts, 1)
    )
    return f"""<section class="slide" data-title="題目 {num} 需求：{html.escape(title, quote=True)}">
  <div class="slide-head">
    <span class="slide-tag tag-manga">PROBLEM {num} // 需求分析與動腦思考</span>
    <h2 class="slide-h2">題目 {num} 需求：{html.escape(title)}</h2>
  </div>
  <div class="slide-body">
    <div class="manga-split">
      <div class="panel bg-amber" style="justify-content:space-between;gap:10px;">
        <span class="sfx">THINK FIRST!</span>
        <div style="font-size:0.9rem;line-height:1.52;color:#1e293b;"><strong>📌 任務情境：</strong>{story_html}</div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;">
          <div style="background:#0f172a;color:#e2e8f0;border-radius:8px;padding:7px 9px;font-family:'JetBrains Mono',monospace;font-size:0.74rem;line-height:1.42;white-space:pre-wrap;"><div style="color:#38bdf8;font-weight:800;margin-bottom:3px;font-family:'Noto Sans TC',sans-serif;">📥 輸入範例</div>{html.escape(sample_in)}</div>
          <div style="background:#0f172a;color:#86efac;border-radius:8px;padding:7px 9px;font-family:'JetBrains Mono',monospace;font-size:0.74rem;line-height:1.42;white-space:pre-wrap;"><div style="color:#fde047;font-weight:800;margin-bottom:3px;font-family:'Noto Sans TC',sans-serif;">📤 期望輸出</div>{html.escape(sample_out)}</div>
        </div>
        <div class="key-points" style="margin:0;padding:7px 10px;font-size:0.82rem;line-height:1.42;"><strong>⚠️ 必須考慮的現實陷阱：</strong><ul>{edges_li}</ul></div>
      </div>
      <div style="display:flex;flex-direction:column;justify-content:center;gap:10px;">
        <div style="font-weight:800;font-size:0.96rem;color:#0f766e;">🧠 寫程式前，先停下來想這 3 個問題（點開對照想法）：</div>
        {prompts_html}
      </div>
    </div>
  </div>
{tip_bar(tip)}
</section>"""


def design_flowchart_slide(
    *,
    num: str,
    title: str,
    svg_html: str,
    containers: list[str],
    functions: list[str],
    insight: str,
    tip: str,
) -> str:
    c_li = "".join(f"<li>{c}</li>" for c in containers)
    f_li = "".join(f"<li>{f}</li>" for f in functions)
    return f"""<section class="slide" data-title="題目 {num} 設計：{html.escape(title, quote=True)}">
  <div class="slide-head">
    <span class="slide-tag tag-deep">DESIGN {num} // 流程圖與架構思考</span>
    <h2 class="slide-h2">題目 {num} 設計思考：{html.escape(title)}</h2>
  </div>
  <div class="slide-body">
    <div class="manga-split">
      <div class="panel bg-slate" style="justify-content:center;padding:12px 14px;">
        <div style="font-weight:800;font-size:0.9rem;color:#0f766e;margin-bottom:4px;">🗺️ 執行流程圖（Flowchart）</div>
        {svg_html}
      </div>
      <div style="display:flex;flex-direction:column;justify-content:center;gap:10px;">
        <div class="panel bg-mint" style="padding:11px 14px;">
          <div style="font-weight:800;font-size:0.95rem;color:#0f766e;margin-bottom:4px;">📦 資料容器選型理由</div>
          <ul style="margin-left:1.15rem;font-size:0.91rem;color:#334155;line-height:1.58;">{c_li}</ul>
        </div>
        <div class="panel bg-indigo" style="padding:11px 14px;">
          <div style="font-weight:800;font-size:0.95rem;color:#3730a3;margin-bottom:4px;">🧱 函式拆解藍圖</div>
          <ul style="margin-left:1.15rem;font-size:0.91rem;color:#334155;line-height:1.58;">{f_li}</ul>
        </div>
        <div class="panel bg-amber" style="padding:10px 14px;">
          <div style="font-weight:800;font-size:0.92rem;color:#b45309;">💡 關鍵設計洞察</div>
          <div style="font-size:0.9rem;color:#334155;line-height:1.55;">{insight}</div>
        </div>
      </div>
    </div>
  </div>
{tip_bar(tip)}
</section>"""


def build():
    slides = []

    # P.01 Cover
    slides.append(
        cover_slide(
            "CH 06",
            "綜合實戰：用 Python 拆解並解決真實世界的複雜問題",
            "需求分析 → 流程圖設計 → 程式實作追蹤 · 5 大真實專案題型",
            "真正會寫程式，不是背出語法，而是看到一個複雜問題時，能冷靜走完<strong>「先看懂需求思考 → 畫出流程圖與容器設計 → 再動手寫程式驗證」</strong>三部曲！本章整合 Ch 01–Ch 05 全部能力，帶你一步步攻克 5 大高頻實戰問題。",
        )
    )

    # P.02 Roadmap
    slides.append(
        roadmap_slide(
            "Ch 06",
            26,
            [
                ("bg-mint", "STAGE 1 · 拆題心法與題目 1（P.3–6）", "五步拆題法 ＋ 凌亂報名表單清洗", "先建立 IPO 拆題框架，接著用「需求思考 → 流程圖 → 實作」三頁節奏完成表單清洗與統計報表。"),
                ("bg-sky", "STAGE 2 · 題目 2 與題目 3（P.7–12）", "顧客評論情緒快篩 ＋ 旅遊智慧分帳", "兩大生活與商業必考題：用字典權重自動抓負評預警，用雙指標與 <code>divmod</code> 算出最少轉帳筆數。"),
                ("bg-indigo", "STAGE 3 · 題目 4 與題目 5（P.13–18）", "會議室撞期偵測 ＋ 迷你品味推薦系統", "掌握「先排序再合併」的區間思維找全員空檔，並用集合 Jaccard 相似度打造推薦引擎。"),
                ("bg-amber", "STAGE 4 · 單元測試、除錯與總檢核（P.19–26）", "3A 單元測試設計 ＋ 除錯與測驗", "學會為每個函式設計正常／邊界／異常測試案例、親手撰寫單元測試、除錯三部曲與全章檢核。"),
            ],
            "建議閱讀每一題時，在「需求頁」真的先停 30 秒想想自己的做法，再翻到「流程圖設計頁」對照，最後才看「程式碼頁」與單元測試！",
        )
    )

    # P.03 5-Step Framework (Prof)
    framework_html = """<table class="py-table">
      <thead>
        <tr>
          <th style="width:18%;">步驟</th>
          <th style="width:34%;">先問自己什麼問題？</th>
          <th style="width:48%;">對應前面學過的 Python 武器</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>1. 釐清 IPO</strong></td>
          <td>輸入長怎樣？期望輸出是什麼？</td>
          <td>先拿 3 筆迷你範例手算一遍預期結果</td>
        </tr>
        <tr>
          <td><strong>2. 選對容器</strong></td>
          <td>要順序、要查表、還是要去重？</td>
          <td><code>list</code> / <code>tuple</code> / <code>dict</code> / <code>set</code>（Ch 04）</td>
        </tr>
        <tr>
          <td><strong>3. 畫流程圖</strong></td>
          <td>資料經過哪些關卡與分流？</td>
          <td>拆出 2～3 個單一職責小函式（Ch 05）</td>
        </tr>
        <tr>
          <td><strong>4. 補上邊界</strong></td>
          <td>空資料、重複值、格式錯誤怎麼辦？</td>
          <td>Guard Clause、<code>.get()</code>、<code>try/except</code>（Ch 03, 05）</td>
        </tr>
        <tr>
          <td><strong>5. 驗證重構</strong></td>
          <td>換兩組測資結果對嗎？好讀嗎？</td>
          <td>用 <code>assert</code> 鎖定正確行為與除錯（Ch 05）</td>
        </tr>
      </tbody>
    </table>
    <div class="panel bg-mint" style="padding:12px 15px;">
      <div style="font-weight:800;font-size:0.96rem;color:#0f766e;">💡 黃金心法：需求思考 → 流程設計 → 程式實作</div>
      <div style="font-size:0.92rem;color:#334155;line-height:1.6;">後面 5 大實戰題都會嚴格遵守這個三步節奏——把「想清楚」和「敲鍵盤」分開，寫複雜程式就會變得很輕鬆！</div>
    </div>"""
    slides.append(
        split_code_slide(
            tag="STAGE 1 · 拆題框架",
            tag_cls="tag-deep",
            title="面對複雜問題不慌張：五步拆題法（IPO + 分而治之）",
            bg="bg-indigo",
            sfx="5 STEPS!",
            role="prof",
            bubble_html="很多同學語法都懂，但看到一個多步驟的真實需求就盯著空白編輯器發呆！其實高手不是背過答案，而是習慣先<strong>釐清需求 → 畫出流程圖與容器 → 最後才寫程式</strong>。只要把大象切成小塊，每塊都只是你早就學會的基本功！",
            kp_title="動手寫第一行程式前，先做這三件事：",
            kp_items=[
                "<strong>寫下迷你範例</strong>：用 3 筆假資料手算一次答案，確認自己完全懂規則。",
                "<strong>畫出資料管線</strong>：原始輸入 ➔ 清洗／轉換 ➔ 核心演算法 ➔ 最終輸出。",
                "<strong>先求動、再求準、最後求快</strong>：別一開始就追求一行神寫法！",
            ],
            right_html=framework_html,
            tip="這套五步框架在搭配 AI 協作時也超強——你能把需求與流程講清楚，AI 產出的程式碼品質會立刻翻倍！",
        )
    )

    # =========================================================================
    # PROBLEM 01: Messy Registration Cleaning & Dept Summary (P.04 - P.06)
    # =========================================================================
    slides.append(
        problem_brief_slide(
            num="01",
            title="凌亂報名表單清洗與部門統計",
            story_html="你主辦一場跨部門工作坊，收回一份 CSV 報名文字清單。裡面混雜著<strong>前後多餘空白、大小寫不一的重複報名、甚至缺漏姓名或格式錯誤的信箱</strong>。請幫忙洗出乾淨有效名單、獨立列出異常行號，並統計各部門人數！",
            sample_in="'  Alice , alice@mail.com , 行銷部 '\n'BOB, bob@mail.com, 設計部'\n'alice, ALICE@MAIL.COM, 行銷部'\n'  , missing@mail.com, 財務部'",
            sample_out="有效人數：2 | 異常：1\n異常明細：[(4, '欄位缺漏或格式錯誤')]\n部門統計：{'行銷部': 1, '設計部': 1}",
            edge_cases=[
                "<code>alice@mail.com</code> 與 <code>ALICE@MAIL.COM</code> 其實是同一人重複報名。",
                "第 4 筆缺姓名，<strong>不能讓整支程式當機</strong>，要記下行號交給承辦人補救。",
                "姓名大小寫凌亂（<code>BOB</code>、<code>alice</code>），輸出時希望整齊顯示。",
            ],
            think_prompts=[
                ("應該「先轉小寫去空白再去重」，還是「先去重再轉小寫」？", "一定要先 strip() 去空白並 lower() 統一小寫，再檢查有沒有重複！否則大小寫不同會被誤當成兩個人。"),
                ("要檢查信箱有沒有重複，該用 list 還是 set 記錄已出現的信箱？", "用 seen_emails = set()！就算報名表有十萬筆，檢查 email in seen_emails 也是瞬間完成。"),
                ("遇到格式異常的那一列，應該直接報錯停掉，還是怎麼處理？", "異常隔離（Dead-Letter）：把 (行號, 原因) 存進 errors 清單並 continue 跳過，讓正常資料順利跑完！"),
            ],
            tip="想清楚這三個問題後，翻到下一頁看看我們怎麼把它畫成一條清爽的資料清洗流程圖！",
        )
    )

    svg1 = make_flowchart_svg([
        {"label": "讀取報名原始列 rows", "sub": "enumerate(rows, start=1) 保留行號", "kind": "start"},
        {"label": "切分欄位並標準化", "sub": "strip() 去空白 · email.lower()", "kind": "step"},
        {"label": "姓名與 @ 格式合法嗎？", "sub": "if not name or '@' not in email", "kind": "decision", "down_label": "合法", "branch": ("異常", "記錄到 errors 並跳過")},
        {"label": "email 已在 seen_emails？", "sub": "O(1) set 查重", "kind": "decision", "down_label": "首次報名", "branch": ("重複", "跳過重複列")},
        {"label": "加入 valid 並統計部門", "sub": "Counter(u['dept'] for u in valid)", "kind": "end"},
    ])
    slides.append(
        design_flowchart_slide(
            num="01",
            title="資料清洗管線與異常隔離架構",
            svg_html=svg1,
            containers=[
                "<strong><code>seen_emails = set()</code></strong>：專門記住看過的信箱，極速去重。",
                "<strong><code>valid = list[dict]</code></strong>：每筆乾淨名單存成有欄位名的字典。",
                "<strong><code>errors = list[tuple]</code></strong>：記錄 <code>(原始行號, 錯誤原因)</code> 方便人工追蹤。",
                "<strong><code>Counter</code></strong>：最後一行算出各部門報名人數排行。",
            ],
            functions=[
                "<strong><code>clean_signups(rows)</code></strong>：輸入原始文字列 ➔ 回傳 <code>(valid, errors)</code>。",
                "<strong><code>Counter(...)</code></strong>：接手 <code>valid</code> 產出部門統計（職責分離）。",
            ],
            insight="把「驗證失敗」與「重複報名」放在迴圈前半段用 <code>continue</code> 提早過濾（Guard Clause），主流程就完全不需要層層縮排的 <code>if/else</code>！",
            tip="看懂這張流程圖後，下一頁的 18 行程式碼幾乎就是照著這五個方塊一格一格翻譯出來的！",
        )
    )

    r_p1 = render_runner(
        "clean_signups.py",
        """from collections import Counter

raw_rows = [
    '  Alice , alice@mail.com , 行銷部 ',
    'BOB, bob@mail.com, 設計部',
    'alice, ALICE@MAIL.COM, 行銷部',
    '  , missing@mail.com, 財務部',
]

def clean_signups(rows):
    seen_emails = set()
    valid, errors = [], []
    for idx, line in enumerate(rows, start=1):
        name, email, dept = [p.strip() for p in line.split(',')]
        email = email.lower()
        if not name or '@' not in email:
            errors.append((idx, '欄位缺漏或 Email 格式錯誤'))
            continue
        if email in seen_emails:
            continue
        seen_emails.add(email)
        valid.append({'name': name.title(), 'email': email, 'dept': dept})
    return valid, errors

ok_list, bad_list = clean_signups(raw_rows)
dept_stats = dict(Counter(u['dept'] for u in ok_list))
print('有效人數：', len(ok_list), '| 異常：', len(bad_list))
print('異常明細：', bad_list)
print('部門統計：', dept_stats)""",
        [
            {"line": 10, "vars": [], "note": "定義清洗函式 clean_signups"},
            {"line": 14, "vars": [], "note": "拆開三個欄位並去掉前後空白"},
            {"line": 16, "vars": [], "note": "檢查姓名是否空白或信箱漏掉 @"},
            {"line": 19, "vars": [], "note": "用 set 檢查是否重複報名"},
            {"line": 22, "vars": [], "note": "收進標準化後的有效名單"},
            {"line": 26, "vars": [], "note": "用 Counter 統計各部門人數"},
        ],
        [
            "<strong>對照上一頁流程圖</strong>：第 14–15 行對應「標準化」、第 16–18 行對應「異常分流」、第 19–20 行對應「set 去重」、第 22 行對應「收集有效名單」——程式碼跟流程圖 1-to-1 完全對應！",
            "<strong>點擊「👣 逐步追蹤」</strong>：觀察 <code>seen_emails</code>、<code>valid</code> 與 <code>errors</code> 如何在每一列資料進來時即時變化！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="CODE 01 // 程式碼與追蹤",
            tag_cls="tag-code",
            title="題目 01 實作：報名表單清洗與統計（點逐步追蹤觀察分流）",
            bg="bg-mint",
            sfx="PIPELINE!",
            role="prof",
            bubble_html="你看，先畫好流程圖之後，寫程式碼就像照著藍圖組裝積木！點右側的「<strong>👣 逐步追蹤</strong>」，一步步觀察第 3 列重複信箱怎麼被 <code>seen_emails</code> 擋下、第 4 列空姓名怎麼被安全分流進 <code>errors</code>。",
            kp_title="實作亮點檢核：",
            kp_items=[
                "<strong>行號追蹤</strong>：<code>enumerate(rows, start=1)</code> 讓錯誤訊息直接對應表單列號。",
                "<strong>不中斷批次</strong>：異常資料進 <code>errors</code>，好資料照常產出統計。",
                "<strong>職責拆開</strong>：清洗函式只管回傳資料，統計與印出留在外層。",
            ],
            right_html=r_p1,
            tip="實際專案裡只要把 <code>raw_rows</code> 換成 <code>with open('signups.csv', encoding='utf-8') as f:</code>，同一支函式立刻就能處理上萬筆真實表單！",
        )
    )

    # =========================================================================
    # PROBLEM 02: Customer Review Keywords & Sentiment Triage (P.07 - P.09)
    # =========================================================================
    slides.append(
        problem_brief_slide(
            num="02",
            title="顧客評論關鍵字與負評自動快篩",
            story_html="電商平台每天湧入上百則顧客評論，客服團隊來不及一則則人工翻找。請你設計一支分析工具：① 替每則留言計算情緒分數、自動把<strong>高風險負評標記出來優先處理</strong>；② 統計留言裡最常被提到的關鍵字！",
            sample_in="reviews = [\n  '出貨快速，商品很好用，大推薦！',\n  '寄來時外盒破損，客服回覆又太慢',\n  '包裝普通，目前使用還算順手'\n]",
            sample_out="[正面好評 | +5分] 出貨快速...\n[⚠️ 優先負評 | -5分] 寄來時外盒破損...\n[中性回饋 | +0分] 包裝普通...",
            edge_cases=[
                "嚴重問題（如「破損」）應該比一般抱怨扣更重，讓緊急客訴浮到最上面。",
                "未來客服團隊會常新增關鍵字（例如「漏寄」），<strong>不能每次都改寫一堆 if/elif</strong>！",
                "留言如果完全沒命中任何關鍵字，應安全歸類為「中性回饋（0 分）」。",
            ],
            think_prompts=[
                ("要把「關鍵詞」對應到「正負權重分數」，最適合用哪一種資料容器？", "用 dict（例如 {'好用': 2, '破損': -3}）！新增或調整詞彙只需改字典資料，核心程式碼一行都不用動。"),
                ("怎麼根據總分把評論分成「正面好評 / 中性回饋 / 優先負評」三類？", "設定門檻（例如 >= 2 為好評、<= -2 為優先負評、其餘為中性），用簡潔的 Guard Clause 早返回。"),
                ("如果要同時做英文文章的關鍵字詞頻統計，為什麼要先準備一個停用詞 set？", "濾除 the / and / is 這類超高頻虛詞，且用 set 查詢詞彙是否在停用詞表裡速度最快。"),
            ],
            tip="記住這個超實用的軟體設計思維：「把容易變動的規則放進字典資料裡，不要寫死在滿滿的 if/elif 裡！」",
        )
    )

    svg2 = make_flowchart_svg([
        {"label": "準備規則字典 WEIGHTS", "sub": "{'好用': +2, '破損': -3, ...}", "kind": "start"},
        {"label": "逐則讀取顧客評論 text", "sub": "for text in reviews:", "kind": "step"},
        {"label": "加總命中的關鍵詞分數", "sub": "sum(w for kw, w in WEIGHTS if kw in text)", "kind": "step"},
        {"label": "分數 <= -2（高風險負評）？", "sub": "門檻分流判斷", "kind": "decision", "down_label": "否", "branch": ("是", "標記 ⚠️ 優先處理負評")},
        {"label": "分數 >= 2 → 好評，否則中性", "sub": "回傳 (score, label) 並彙總", "kind": "end"},
    ])
    slides.append(
        design_flowchart_slide(
            num="02",
            title="資料驅動（Data-Driven）規則引擎設計",
            svg_html=svg2,
            containers=[
                "<strong><code>WEIGHTS: dict[str, int]</code></strong>：把詞彙與情緒權重抽離成設定表，隨時可擴充。",
                "<strong><code>tuple[int, str]</code></strong>：評分函式一次回傳 <code>(分數, 分類標籤)</code>。",
                "<strong><code>list[str]</code></strong>：收集所有高風險負評，方便直接交給客服清單。",
            ],
            functions=[
                "<strong><code>score_review(text, weights)</code></strong>：單則評論計分與分類（純函式，超好測試）。",
                "<strong><code>triage_reviews(reviews, weights)</code></strong>：批次跑完所有留言並抽出負評清單。",
            ],
            insight="這種「用字典驅動邏輯」的寫法，就算詞庫從 6 個字擴充到 600 個字，你的核心評分函式依然只要 <strong>6 行</strong>！",
            tip="接下來看這張流程圖如何變成清爽易讀的 Python 程式碼！",
        )
    )

    r_p2 = render_runner(
        "review_triage.py",
        """WEIGHTS = {'好用': 2, '快速': 1, '推薦': 2, '卡頓': -2, '太慢': -2, '破損': -3}

reviews = [
    '出貨快速，商品很好用，大推薦！',
    '寄來時外盒破損，客服回覆又太慢',
    '包裝普通，目前使用還算順手',
]

def score_review(text: str, weights: dict[str, int]) -> tuple[int, str]:
    score = sum(w for kw, w in weights.items() if kw in text)
    if score >= 2:
        return score, '正面好評'
    if score <= -2:
        return score, '⚠️ 優先負評'
    return score, '中性回饋'

urgent = []
for r in reviews:
    sc, label = score_review(r, WEIGHTS)
    print(f'[{label} | {sc:+d}分] {r}')
    if sc <= -2:
        urgent.append(r)

print('需客服優先處理筆數：', len(urgent))""",
        [
            {"line": 1, "vars": [], "note": "建立正負面詞彙權重字典"},
            {"line": 9, "vars": [], "note": "定義單則評論評分函式"},
            {"line": 10, "vars": [], "note": "比對所有關鍵詞並加總權重分數"},
            {"line": 19, "vars": [], "note": "呼叫評分函式並解包分數與標籤"},
            {"line": 24, "vars": [], "note": "統計需要緊急處理的負評數量"},
        ],
        [
            "<strong>為什麼把 <code>weights</code> 當參數傳進去？</strong>這樣日後可以針對「3C 類商品」與「食品類商品」套用不同權重字典，完全不用重寫 <code>score_review()</code>！",
            "<strong>f-string 小彩蛋</strong>：<code>{sc:+d}</code> 會在正數前自動顯示 <code>+</code> 號，讓報表一眼看出加分還是扣分。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="CODE 02 // 程式碼與追蹤",
            tag_cls="tag-code",
            title="題目 02 實作：顧客評論情緒快篩與負評預警",
            bg="bg-sky",
            sfx="TRIAGE!",
            role="ta",
            bubble_html="你看！核心評分函式 <code>score_review()</code> 真的只有短短幾行！點擊「<strong>👣 逐步追蹤</strong>」走進函式裡，看看每則留言怎麼算出 <code>+5</code>、<code>-5</code>、<code>0</code> 分，並自動把負評挑進 <code>urgent</code> 清單。",
            kp_title="這題帶走的實務技巧：",
            kp_items=[
                "<strong>規則與邏輯分離</strong>：關鍵字全部集中在 <code>WEIGHTS</code> 字典裡。",
                "<strong>多回傳值解包</strong>：<code>sc, label = score_review(...)</code> 一次拿到分數與分類。",
                "<strong>自動預警分流</strong>：把嚴重負評獨立收集進 <code>urgent</code> 清單。",
            ],
            right_html=r_p2,
            tip="如果還想搭配英文詞頻分析，只要在前面加上去標點＋<code>STOPWORDS</code> 過濾＋<code>Counter.most_common(5)</code> 就能無縫組合！",
        )
    )

    # =========================================================================
    # PROBLEM 03: Group Expense Splitter (P.10 - P.12)
    # =========================================================================
    slides.append(
        problem_brief_slide(
            num="03",
            title="多人旅遊／聚餐智慧分帳（最少轉帳筆數）",
            story_html="四位朋友出遊，小美先付了住宿 1200 元、雅婷付了油錢 800 元、阿明付了飲料 400 元、宇軒還沒付錢。大家決定<strong>平均分攤</strong>，請幫忙算出「誰該轉帳給誰多少錢」，而且<strong>轉帳次數越少越好</strong>，不要互轉一團亂！",
            sample_in="paid = {\n  '小美': 1200,\n  '阿明': 400,\n  '宇軒': 0,\n  '雅婷': 800\n}",
            sample_out="每人應攤：600 元\n阿明 -> 小美：200 元\n宇軒 -> 小美：400 元\n宇軒 -> 雅婷：200 元",
            edge_cases=[
                "如果所有人剛好付一樣多，應該回傳空清單（0 筆轉帳）。",
                "如果總金額<strong>除不盡人數</strong>（例如 1000 元分 3 人），不能用浮點數導致少 1 塊錢！",
                "必須保證「應收總額 == 應付總額」（總帳守恆，絕不漏錢）。",
            ],
            think_prompts=[
                ("第一步應該先算出每個人的什麼數字，才能知道誰要收錢、誰要付錢？", "先算每人平均應攤額 avg，再算「淨額 = 實付 - avg」：正數代表多付（要收錢），負數代表少付（要付錢）！"),
                ("把大家分成「收錢組」跟「付錢組」後，怎麼配對才能讓轉帳次數最少？", "雙指標貪婪配對：拿付錢組第 i 人去付給收錢組第 j 人，金額取兩邊餘額的 min()，誰歸零就往前推一格！"),
                ("如果 1000 元分 3 人除不盡，怎麼用整數分配才不會少 1 塊錢？", "用 divmod(1000, 3) 得到基本額 333 與餘數 1，把多出來的 1 元分給前 rem 個人，並用 assert sum(net)==0 驗帳！"),
            ],
            tip="這就是熱門分帳 App（Splitwise）背後的核心演算法思想！先想懂「收錢組 vs 付錢組」再看下一頁流程圖。",
        )
    )

    svg3 = make_flowchart_svg([
        {"label": "計算總額與每人應攤額", "sub": "base, rem = divmod(total, n)", "kind": "start"},
        {"label": "計算每人淨額並分成兩組", "sub": "creditors(多付收錢) vs debtors(少付欠錢)", "kind": "step"},
        {"label": "兩組都還有人沒結清？", "sub": "while i < len(debtors) and j < len(creditors)", "kind": "decision", "down_label": "是", "branch": ("全結清", "回傳 transfers 清單")},
        {"label": "轉帳金額 = min(欠額, 應收)", "sub": "記錄 (付錢人, 收錢人, give) 並扣除餘額", "kind": "step"},
        {"label": "誰歸零就推進指標 i 或 j", "sub": "每筆至少結清 1 人 → 最多 N-1 筆！", "kind": "end"},
    ])
    slides.append(
        design_flowchart_slide(
            num="03",
            title="淨額分組與雙指標貪婪配對",
            svg_html=svg3,
            containers=[
                "<strong><code>paid: dict[str, int]</code></strong>：用整數存金額，徹底避開浮點誤差。",
                "<strong><code>creditors / debtors: list[list]</code></strong>：存 <code>[人名, 剩餘待結金額]</code>，方便原地扣減。",
                "<strong><code>transfers: list[tuple]</code></strong>：每筆轉帳結果為不可變的 <code>(付錢人, 收錢人, 金額)</code>。",
            ],
            functions=[
                "<strong><code>settle_debts(paid_map)</code></strong>：輸入墊付字典 ➔ 算出分攤與轉帳清單。",
                "<strong><code>assert sum(balances) == 0</code></strong>：會計守恆斷言，保證一毛不差。",
            ],
            insight="為什麼最多只需要 <strong>N − 1</strong> 筆轉帳？因為每轉出一筆 <code>min(欠額, 應收)</code>，至少會讓其中一個人瞬間歸零離場，完全不會浪費轉帳次數！",
            tip="雙指標（Two Pointers）<code>i</code> 和 <code>j</code> 搭配 <code>while</code> 迴圈，是解決配對問題最乾淨利落的模式！",
        )
    )

    r_p3 = render_runner(
        "split_bills.py",
        """paid = {'小美': 1200, '阿明': 400, '宇軒': 0, '雅婷': 800}

def settle_debts(paid_map: dict[str, int]):
    n = len(paid_map)
    if n == 0:
        return []
    base, rem = divmod(sum(paid_map.values()), n)
    creditors, debtors = [], []
    for idx, (user, amt) in enumerate(paid_map.items()):
        share = base + (1 if idx < rem else 0)
        diff = amt - share
        if diff > 0:
            creditors.append([user, diff])
        elif diff < 0:
            debtors.append([user, -diff])

    transfers = []
    i = j = 0
    while i < len(debtors) and j < len(creditors):
        give = min(debtors[i][1], creditors[j][1])
        transfers.append((debtors[i][0], creditors[j][0], give))
        debtors[i][1] -= give
        creditors[j][1] -= give
        if debtors[i][1] == 0:
            i += 1
        if creditors[j][1] == 0:
            j += 1
    return transfers

for payer, receiver, money in settle_debts(paid):
    print(f'{payer} 轉給 {receiver} -> {money} 元')""",
        [
            {"line": 3, "vars": [], "note": "定義分帳函式 settle_debts"},
            {"line": 7, "vars": [], "note": "用 divmod 精準算出每人應攤基本額與餘數"},
            {"line": 12, "vars": [], "note": "正數進收錢組，負數進付錢組"},
            {"line": 20, "vars": [], "note": "每次取兩人待結金額的較小值進行轉帳"},
            {"line": 24, "vars": [], "note": "誰歸零就把對應指標往下一位推進"},
        ],
        [
            "<strong>同時支援整除與除不盡</strong>：透過第 7 行的 <code>divmod()</code> 與第 10 行的 <code>rem</code> 分配，就算總額是 1000 元分 3 人也能嚴格平衡不漏錢！",
            "<strong>點擊「👣 逐步追蹤」</strong>：看著 <code>i</code>、<code>j</code>、<code>debtors</code> 與 <code>creditors</code> 一步步歸零，雙指標的威力一目了然！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="CODE 03 // 程式碼與追蹤",
            tag_cls="tag-code",
            title="題目 03 實作：旅遊智慧分帳演算法（雙指標實戰）",
            bg="bg-amber",
            sfx="SPLITWISE!",
            role="prof",
            bubble_html="這支程式結合了 Ch 02 整數運算、Ch 03 <code>while</code>、Ch 04 字典與清單、Ch 05 函式防呆！按下「<strong>👣 逐步追蹤</strong>」，一步步看 4 個人的帳怎麼只轉 3 筆就完美歸零。",
            kp_title="演算法精髓回顧：",
            kp_items=[
                "<strong>空資料防呆</strong>：<code>if n == 0: return []</code> 避免除以零。",
                "<strong>零頭處理</strong>：<code>divmod()</code> 妥善分配除不盡的餘數。",
                "<strong>高效配對</strong>：雙指標線性掃描一次，絕不互相重複轉帳。",
            ],
            right_html=r_p3,
            tip="你可以試著在自己電腦上把 <code>paid</code> 改成 <code>{'小美': 1000, '阿明': 0, '宇軒': 0}</code> 跑跑看，驗證它連 1 塊錢餘數都能精準處理！",
        )
    )

    # =========================================================================
    # PROBLEM 04: Meeting Conflict Detection & Free Slots (P.13 - P.15)
    # =========================================================================
    slides.append(
        problem_brief_slide(
            num="04",
            title="會議室撞期偵測與團隊共同空檔",
            story_html="你收集到團隊今天所有的會議預約時段（順序是亂的！每筆是 <code>(開始小時, 結束小時)</code>）。請寫一支排程助手：① 抓出所有<strong>撞期衝突</strong>；② 合併成不重疊的忙碌時段；③ 找出 <strong>9:00～18:00</strong> 之間「大家都有空」的共同空檔！",
            sample_in="meetings = [\n  (14, 16), (9, 11),\n  (10, 12), (15, 17)\n]",
            sample_out="撞期：[(9,11) vs (10,12), (14,16) vs (15,17)]\n合併忙碌：[(9, 12), (14, 17)]\n可約空檔：['12:00-14:00', '17:00-18:00']",
            edge_cases=[
                "<code>(9, 11)</code> 接 <code>(11, 13)</code> 頭尾剛好相接——這算無縫接軌，<strong>不算撞期</strong>！",
                "可能出現長會議完全包住短會議，例如 <code>(9, 15)</code> 與 <code>(10, 12)</code>，合併結束時間不能縮水成 12！",
                "如果整天都沒會議（空清單），應該回傳整天 <code>9:00-18:00</code> 都是空檔。",
            ],
            think_prompts=[
                ("面對順序凌亂的時段，最關鍵的「第一步預處理」是什麼？", "先用 sorted(meetings) 依開始時間由早到晚排好！排好後每場會議只需要跟「前一場」比對即可。"),
                ("兩場會議已按開始時間排好，什麼條件代表撞期？合併後的結束時間怎麼算？", "當 start < prev_end 就是撞期！新結束時間要用 max(prev_end, end)，避免長會議被短會議蓋掉。"),
                ("拿到合併後的忙碌時段後，怎麼反推出 9:00~18:00 的空檔？", "放一個時間游標 cursor = 9 往後掃：只要下一場開始 start > cursor，中間 (cursor, start) 就是空檔！最後別忘記檢查尾段 cursor < 18。"),
            ],
            tip="「先排序，複雜問題瞬間變簡單」是解題界最有用的套路之一！翻到下一頁看兩階段流程圖。",
        )
    )

    svg4 = make_flowchart_svg([
        {"label": "依開始時間排序會議", "sub": "ordered = sorted(meetings)", "kind": "start"},
        {"label": "依序比對 start < prev_end？", "sub": "逐一檢查是否與上一場重疊", "kind": "decision", "down_label": "不重疊", "branch": ("撞期！", "記下衝突並 max() 合併")},
        {"label": "得到乾淨的忙碌時段 busy", "sub": "例：[(9, 12), (14, 17)]", "kind": "step"},
        {"label": "時間游標 cursor = 9 掃描 busy", "sub": "若 start > cursor → (cursor, start) 為空檔", "kind": "step"},
        {"label": "補檢查尾段 cursor < 18", "sub": "輸出所有共同可預約空檔！", "kind": "end"},
    ])
    slides.append(
        design_flowchart_slide(
            num="04",
            title="兩階段拆解：區間合併 ➔ 游標反推空檔",
            svg_html=svg4,
            containers=[
                "<strong><code>tuple[int, int]</code></strong>：每個時段用 <code>(start, end)</code> 元組表示，<code>sorted()</code> 天生就會先比第 0 格！",
                "<strong><code>merged: list[tuple]</code></strong>：只留不重疊的忙碌區間，永遠看最後一格 <code>merged[-1]</code>。",
                "<strong><code>cursor: int</code></strong>：單一時間指標從 9 推進到 18，空間花費極省。",
            ],
            functions=[
                "<strong><code>merge_busy(slots)</code></strong>：輸入亂序時段 ➔ 回傳 <code>(merged, conflicts)</code>。",
                "<strong><code>find_free(busy, 9, 18)</code></strong>：輸入已合併忙碌區間 ➔ 回傳所有空檔。",
            ],
            insight="把「找全員共同空檔」拆成兩個小函式後，不管有 2 個人還是 20 個人的行事曆，通通倒進 <code>merge_busy()</code> 合併，第二階段 <code>find_free()</code> 一行都不用改！",
            tip="這套「區間合併」模式也能直接拿來算影片不重複觀看秒數、訂房連住天數等超多真實場景！",
        )
    )

    r_p4 = render_runner(
        "schedule_helper.py",
        """meetings = [(14, 16), (9, 11), (10, 12), (15, 17)]

def merge_busy(slots):
    if not slots:
        return [], []
    ordered = sorted(slots)
    merged, conflicts = [ordered[0]], []
    for start, end in ordered[1:]:
        ps, pe = merged[-1]
        if start < pe:
            conflicts.append(((ps, pe), (start, end)))
            merged[-1] = (ps, max(pe, end))
        else:
            merged.append((start, end))
    return merged, conflicts

def find_free(busy, day_start=9, day_end=18):
    free, cursor = [], day_start
    for start, end in busy:
        if start > cursor:
            free.append((cursor, start))
        cursor = max(cursor, end)
    if cursor < day_end:
        free.append((cursor, day_end))
    return free

busy, clashes = merge_busy(meetings)
free = find_free(busy, 9, 18)
print('撞期組數：', len(clashes), clashes)
print('合併忙碌：', busy)
print('今日空檔：', [f'{s}:00-{e}:00' for s, e in free])""",
        [
            {"line": 6, "vars": [], "note": "先按開始時間排序"},
            {"line": 10, "vars": [], "note": "檢查新會議開始是否小於上一場結束"},
            {"line": 12, "vars": [], "note": "用 max(pe, end) 合併忙碌區間"},
            {"line": 20, "vars": [], "note": "指標與下一場之間有空隙就記成空檔"},
            {"line": 23, "vars": [], "note": "檢查最後一場到下班之間的尾段空檔"},
        ],
        [
            "<strong>兩個小函式各只有 10 行</strong>：因為先做了階段拆解，每個函式都清澈見底，完全沒有雙層迴圈！",
            "<strong>注意 <code>&lt;</code> 邊界</strong>：第 10 行用嚴格小於 <code>start &lt; pe</code>，因此 11 點結束緊接 11 點開始不會誤判撞期。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="CODE 04 // 程式碼與追蹤",
            tag_cls="tag-code",
            title="題目 04 實作：會議撞期合併與共同空檔搜尋",
            bg="bg-indigo",
            sfx="SCHEDULE!",
            role="ta",
            bubble_html="你看，把流程拆成 <code>merge_busy()</code> 和 <code>find_free()</code> 兩個小積木後，整支程式乾淨又優雅！按「<strong>👣 逐步追蹤</strong>」觀察 <code>merged</code> 怎麼把四場會議收斂成兩段，<code>cursor</code> 又怎麼精準抓出中午跟傍晚空檔。",
            kp_title="這題必記的兩個細節：",
            kp_items=[
                "<strong>先排序再掃描</strong>：把複雜比對降成單純的「跟上一場比」。",
                "<strong>防縮水 <code>max(pe, end)</code></strong>：處理長會議包住短會議的邊界。",
                "<strong>檢查頭尾空檔</strong>：開場前與最後一場結束後都不遺漏。",
            ],
            right_html=r_p4,
            tip="如果還想篩掉「不到 1 小時的零碎空檔」，只要在 <code>find_free()</code> 裡多加一個 <code>if start - cursor >= 1:</code> 就搞定了！",
        )
    )

    # =========================================================================
    # PROBLEM 05: Mini Movie Recommender + assert Testing (P.16 - P.18)
    # =========================================================================
    slides.append(
        problem_brief_slide(
            num="05",
            title="迷你電影／商品推薦引擎與自動測試",
            story_html="你想幫讀書會或影音平台做一個「猜你喜歡」功能：手邊有每位成員各自喜歡的片單。請設計一套推薦邏輯：① 找出<strong>跟目標使用者口味最相似的夥伴</strong>；② 把「夥伴喜歡、但自己還沒看過」的作品推薦出來；③ 加上自動測試確保邊界不當機！",
            sample_in="likes = {\n  '宇軒': {'沙丘', '星際效應', '全面啟動'},\n  '小美': {'沙丘', '星際效應', '天能', '奧本海默'},\n  '阿明': {'灌籃高手', '排球少年'}\n}",
            sample_out="最像宇軒的影迷：小美（相似度 0.4）\n推薦片單：['奧本海默', '天能']\n✅ 全部自動測試通過！",
            edge_cases=[
                "絕對不能把「使用者自己」當成最相似的夥伴（否則永遠 100% 像自己，推薦 0 部片！）。",
                "如果兩個人片單都是空的，計算 <code>交集 / 聯集</code> 會除以 0，必須回傳 <code>0.0</code>。",
                "推薦出來的片單要排除「使用者已經看過的作品」。",
            ],
            think_prompts=[
                ("每位使用者的片單應該存成 list 還是 set？為什麼？", "存成 set！因為算相似度要「交集 &」跟「聯集 |」，挑出沒看過的作品要「差集 -」，set 一行就寫完！"),
                ("怎麼把「兩個人的口味像不像」量化成 0.0 ~ 1.0 的分數？", "Jaccard 相似度 = len(a & b) / len(a | b)（共同喜歡的部數 ÷ 兩人看過的總聯集部數）。"),
                ("寫完推薦引擎後，怎麼保證以後改程式不會不小心改壞空集合等邊界？", "寫 3~4 行 assert 自動測試（涵蓋全同、全異、部分重疊、空集合），每次改完一秒驗證！"),
            ],
            tip="Netflix、Spotify、蝦皮推薦系統的起點（協同過濾），背後最直覺的版本就是我們這題的集合交聯差集！",
        )
    )

    svg5 = make_flowchart_svg([
        {"label": "讀取每位使用者的片單字典", "sub": "dict[人名, set[片名]]", "kind": "start"},
        {"label": "逐一比對其他使用者", "sub": "跳過自己 (if user == target: continue)", "kind": "step"},
        {"label": "計算 Jaccard 相似度", "sub": "len(a & b) / len(a | b)（空聯集回傳 0.0）", "kind": "step"},
        {"label": "更新相似度最高的品味夥伴", "sub": "保留 best_user 與 best_sim", "kind": "decision", "down_label": "比對完成", "branch": ("更高分", "更新最佳夥伴")},
        {"label": "差集產出推薦 ＋ assert 驗證", "sub": "sorted(partner_set - my_set)", "kind": "end"},
    ])
    slides.append(
        design_flowchart_slide(
            num="05",
            title="協同過濾（Jaccard 相似度）與測試安全網",
            svg_html=svg5,
            containers=[
                "<strong><code>dict[str, set[str]]</code></strong>：外層字典依人名快查，內層集合直接做 <code>&amp;</code> / <code>|</code> / <code>-</code>。",
                "<strong><code>sorted(partner - me)</code></strong>：差集結果轉排序清單，讓每次輸出順序固定好測試。",
            ],
            functions=[
                "<strong><code>jaccard(a, b)</code></strong>：專心算兩集合的相似度，含空聯集防除零。",
                "<strong><code>recommend(target, data)</code></strong>：找最像夥伴並回傳 <code>(夥伴, 分數, 推薦清單)</code>。",
                "<strong><code>assert ...</code></strong>：針對 4 種正常＋邊界情況建立自動驗證。",
            ],
            insight="用 <code>set</code> 的三種運算子，把原本要寫三層迴圈的推薦邏輯濃縮成數學公式般直白的 <code>a &amp; b</code>、<code>a | b</code> 與 <code>b - a</code>！",
            tip="最後一頁程式碼裡我們把推薦函式與 <code>assert</code> 自動測試一起放進來，點執行體驗秒速驗收！",
        )
    )

    r_p5 = render_runner(
        "recommender.py",
        """likes = {
    '宇軒': {'沙丘', '星際效應', '全面啟動'},
    '小美': {'沙丘', '星際效應', '天能', '奧本海默'},
    '阿明': {'灌籃高手', '排球少年'},
}

def jaccard(a: set, b: set) -> float:
    union = a | b
    return len(a & b) / len(union) if union else 0.0

def recommend(target: str, data: dict[str, set[str]]):
    my_set = data[target]
    best_user, best_sim = None, -1.0
    for user, other_set in data.items():
        if user == target:
            continue
        sim = jaccard(my_set, other_set)
        if sim > best_sim:
            best_user, best_sim = user, sim
    picks = sorted(data[best_user] - my_set)
    return best_user, round(best_sim, 2), picks

assert jaccard({'A', 'B'}, {'A', 'B'}) == 1.0
assert jaccard({'A'}, {'B'}) == 0.0
assert jaccard(set(), set()) == 0.0

partner, score, recs = recommend('宇軒', likes)
print(f'最像宇軒的影迷：{partner}（相似度 {score}）')
print('推薦你接下來看：', recs)""",
        [
            {"line": 7, "vars": [], "note": "定義 Jaccard 集合相似度函式"},
            {"line": 11, "vars": [], "note": "定義推薦引擎函式 recommend"},
            {"line": 17, "vars": [], "note": "計算與每位候選人的品味相似度"},
            {"line": 20, "vars": [], "note": "用集合差集挑出對方看過但我沒看過的片單"},
            {"line": 23, "vars": [], "note": "執行三條 assert 自動驗證正常與空集合邊界"},
        ],
        [
            "<strong>模組化＋測試的好處</strong>：把 <code>jaccard()</code> 獨立出來後，你可以單獨對它寫 3 行 <code>assert</code>，完全不需要偽造一整份用戶資料就能確認公式 100% 正確！",
            "<strong>升級方向</strong>：若使用者有上千人，只要取相似度前 3 名的夥伴差集丟進 <code>Counter</code> 投票，就能做出多票加權排行榜！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="CODE 05 // 程式碼與追蹤",
            tag_cls="tag-code",
            title="題目 05 實作：迷你品味推薦引擎與 assert 自動測試",
            bg="bg-mint",
            sfx="RECOMMENDER",
            role="prof",
            bubble_html="走完「需求思考 → 流程圖 → 實作」，你親手打造了一個貨真價實的推薦引擎還附帶自動測試！按「<strong>👣 逐步追蹤</strong>」觀察宇軒分別跟小美（0.40）和阿明（0.00）比對的過程吧！",
            kp_title="整合全課技能的結晶：",
            kp_items=[
                "<strong>空集合防呆</strong>：<code>if union else 0.0</code> 擋住除以零。",
                "<strong>集合差集推薦</strong>：<code>data[best_user] - my_set</code> 精準濾掉已看片單。",
                "<strong>自動測試安全網</strong>：3 條 <code>assert</code> 永遠守護你的核心公式。",
            ],
            right_html=r_p5,
            tip="把這五題的純函式分別收進自己的工具模組（如 <code>cleaners.py</code>、<code>scheduler.py</code>），以後遇到類似問題直接 <code>import</code> 就能上場！",
        )
    )

    # =========================================================================
    # UNIT TESTING & TEST CASE DESIGN (P.19 - P.21)
    # =========================================================================
    svg_3a = """<svg viewBox="0 0 920 138" width="100%" style="max-height:132px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
      <defs><marker id="t3a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 1L10 5L0 9z" fill="#0f766e"/></marker></defs>
      <rect x="14" y="20" width="265" height="96" rx="12" fill="#eef2ff" stroke="#4f46e5" stroke-width="2.4"/>
      <text x="146" y="48" text-anchor="middle" font-size="15" font-weight="900" fill="#312e81">1. Arrange（準備測資）</text>
      <text x="146" y="72" text-anchor="middle" font-size="12" fill="#475569">設計一組精簡輸入與預期答案</text>
      <text x="146" y="96" text-anchor="middle" font-size="11.5" font-weight="700" fill="#4f46e5" font-family="JetBrains Mono,monospace">slots = [(9,11), (10,12)]</text>
      <line x1="282" y1="68" x2="322" y2="68" stroke="#0f766e" stroke-width="3.2" class="flow-dash" marker-end="url(#t3a)"/>
      <rect x="328" y="20" width="265" height="96" rx="12" fill="#f0fdfa" stroke="#0f766e" stroke-width="2.4"/>
      <text x="460" y="48" text-anchor="middle" font-size="15" font-weight="900" fill="#115e59">2. Act（執行單一函式）</text>
      <text x="460" y="72" text-anchor="middle" font-size="12" fill="#475569">只呼叫要測的那個小函式</text>
      <text x="460" y="96" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f766e" font-family="JetBrains Mono,monospace">busy, clashes = merge_busy(slots)</text>
      <line x1="596" y1="68" x2="636" y2="68" stroke="#0f766e" stroke-width="3.2" class="flow-dash" marker-end="url(#t3a)"/>
      <rect x="642" y="20" width="265" height="96" rx="12" fill="#dcfce7" stroke="#16a34a" stroke-width="2.4"/>
      <text x="774" y="48" text-anchor="middle" font-size="15" font-weight="900" fill="#15803d">3. Assert（斷言驗收）</text>
      <text x="774" y="72" text-anchor="middle" font-size="12" fill="#475569">比對實際輸出 == 預期結果</text>
      <text x="774" y="96" text-anchor="middle" font-size="11.5" font-weight="700" fill="#15803d" font-family="JetBrains Mono,monospace">assert busy == [(9, 12)]</text>
    </svg>"""
    slides.append(f"""<section class="slide" data-title="單元測試觀念 ①：什麼是單元測試與 3A 模式？">
  <div class="slide-head">
    <span class="slide-tag tag-deep">TESTING 01 // 單元測試觀念與 3A 模式</span>
    <h2 class="slide-h2">單元測試（Unit Testing）：替每一個函式裝上自動安檢門</h2>
  </div>
  <div class="slide-body" style="justify-content:space-evenly;gap:10px;">
    <div class="panel bg-slate" style="padding:10px 14px;">
      <div style="font-weight:800;font-size:0.9rem;color:#0f766e;margin-bottom:4px;">🧪 業界標準單元測試三步驟：AAA（3A）模式</div>
      {svg_3a}
    </div>
    <div class="diag-takeaway-grid">
      <div class="diag-takeaway-card"><strong>1. 什麼是「單元」？</strong>就是你拆出來的<strong>每一個小函式</strong>！單獨測一顆函式，壞了立刻知道是哪一顆出包。</div>
      <div class="diag-takeaway-card"><strong>2. 為什麼不要只靠肉眼看 print？</strong>肉眼看容易漏看、改完程式也懶得重測；自動化測試按一下 0.1 秒全部重驗！</div>
      <div class="diag-takeaway-card"><strong>3. 測試案例四大象限</strong>必寫：① <strong>正常案例</strong>、② <strong>邊界值</strong>（0 / 1 / 剛好達標）、③ <strong>空資料</strong>、④ <strong>異常輸入</strong>！</div>
    </div>
  </div>
{tip_bar("記住：寫程式「能跑」只是完成一半，替每個核心函式補上 3～4 個好測試案例，才是真正能安心交出去的作品！")}
</section>""")

    slides.append(f"""<section class="slide" data-title="單元測試觀念 ②：如何為每個函式設計測試案例表？">
  <div class="slide-head">
    <span class="slide-tag tag-deep">TESTING 02 // 測試案例設計矩陣</span>
    <h2 class="slide-h2">實戰演練：替 Ch 06 五大函式設計不漏網的測試案例</h2>
  </div>
  <div class="slide-body" style="justify-content:center;gap:10px;">
    <table class="py-table" style="font-size:0.85rem;">
      <thead>
        <tr>
          <th style="width:18%;">被測函式</th>
          <th style="width:27%;">✅ 正常案例（Happy Path）</th>
          <th style="width:28%;">⚖️ 邊界案例（Boundary）</th>
          <th style="width:27%;">🛡️ 空資料／異常案例</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><code>clean_signups()</code></td>
          <td>一般 2 筆有效報名正常保留</td>
          <td>大小寫＋空白不同的重複信箱只留 1 筆</td>
          <td>空清單 <code>[]</code>；缺姓名列收進 <code>errors</code></td>
        </tr>
        <tr>
          <td><code>score_review()</code></td>
          <td>命中多個正評詞回傳「正面好評」</td>
          <td>總分剛好 <code>+2</code> 或 <code>-2</code>（門檻邊界）</td>
          <td>空字串 <code>""</code> 安全回傳 <code>(0, '中性回饋')</code></td>
        </tr>
        <tr>
          <td><code>settle_debts()</code></td>
          <td>4 人墊付不同金額算出最少轉帳</td>
          <td>3 人分 1000 元（除不盡餘數 1 元）</td>
          <td>全員付一樣多 → 回傳 <code>[]</code>；空字典回 <code>[]</code></td>
        </tr>
        <tr>
          <td><code>merge_busy()</code></td>
          <td>亂序重疊會議正確合併與抓撞期</td>
          <td><code>(9,11)</code> 接 <code>(11,13)</code> 不撞期；長會包短會</td>
          <td>空行程 <code>[]</code> 安全回傳 <code>([], [])</code></td>
        </tr>
        <tr>
          <td><code>jaccard()</code></td>
          <td>兩集合部分重疊回傳正確比例</td>
          <td>完全相同回 <code>1.0</code>；毫無交集回 <code>0.0</code></td>
          <td>兩邊皆空集合 <code>set()</code> 回 <code>0.0</code> 不除零！</td>
        </tr>
      </tbody>
    </table>
  </div>
{tip_bar("寫測試最怕「只測順風局」！只要養成填完這張「正常／邊界／異常」三欄表的習慣，幾乎 90% 的隱藏 Bug 在上線前就會被抓出來！")}
</section>""")

    r_ut = render_runner(
        "test_ch06_units.py",
        """def score_review(text: str, weights: dict) -> tuple[int, str]:
    sc = sum(w for kw, w in weights.items() if kw in text)
    if sc >= 2: return sc, '好評'
    if sc <= -2: return sc, '負評'
    return sc, '中性'

def merge_busy(slots):
    if not slots: return []
    ordered = sorted(slots)
    merged = [ordered[0]]
    for s, e in ordered[1:]:
        ps, pe = merged[-1]
        if s < pe: merged[-1] = (ps, max(pe, e))
        else: merged.append((s, e))
    return merged

# === 針對每一個函式撰寫獨立的 test_xxx() 單元測試（3A 模式）===
def test_score_review():
    w = {'好用': 2, '破損': -3}
    assert score_review('很好用', w) == (2, '好評')     # 門檻邊界 +2
    assert score_review('外盒破損', w) == (-3, '負評')   # 負評案例
    assert score_review('', w) == (0, '中性')           # 空字串邊界

def test_merge_busy():
    assert merge_busy([(10, 12), (9, 11)]) == [(9, 12)]           # 亂序重疊
    assert merge_busy([(9, 11), (11, 13)]) == [(9, 11), (11, 13)] # 剛好接軌
    assert merge_busy([(9, 15), (10, 12)]) == [(9, 15)]           # 長包短！
    assert merge_busy([]) == []                                   # 空清單

# 依序執行所有單元測試函式（實務上可用 pytest 一鍵自動掃描所有 test_*！）
for fn in [test_score_review, test_merge_busy]:
    fn()
    print(f'✅ PASS: {fn.__name__}')""",
        [
            {"line": 18, "vars": [], "note": "定義 score_review 的專屬單元測試函式"},
            {"line": 24, "vars": [], "note": "定義 merge_busy 的專屬單元測試函式（含長包短與空清單）"},
            {"line": 31, "vars": [], "note": "逐一跑完所有單元測試，只要一項失敗就會立刻紅字喊停！"},
        ],
        [
            "<strong>為什麼要把每個函式的測試各自包成 <code>test_xxx()</code>？</strong>這樣不但結構一目了然，之後安裝業界標準測試工具 <strong><code>pytest</code></strong>，在終端機打一行 <code>pytest</code> 就會自動找到所有 <code>test_</code> 開頭的函式並產出精美通過報告！",
            "<strong>測試「應該報錯」的情況</strong>：如果某函式收到負數應該 <code>raise ValueError</code>，可以用 <code>try: fn(-1); assert False except ValueError: pass</code>（或 <code>pytest.raises(ValueError)</code>）驗證它真的有報錯！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="TESTING 03 // 單元測試實作",
            tag_cls="tag-code",
            title="單元測試實作：針對每一個函式撰寫 test_xxx() 自動驗收",
            bg="bg-mint",
            sfx="PYTEST READY",
            role="ta",
            bubble_html="來看實際怎麼替每個函式寫獨立的單元測試！我們照著 <strong><code>test_函式名()</code></strong> 的命名慣例，每個函式裡面放 3～4 條 3A 斷言。只要任何一個條件算錯，執行就會立刻抓出兇手！",
            kp_title="專業測試的三個黃金慣例：",
            kp_items=[
                "<strong>統一命名 <code>test_函式名()</code></strong>：與業界 <code>pytest</code> 框架 100% 相容。",
                "<strong>測試彼此獨立</strong>：每個測試自己準備假資料，互不干擾。",
                "<strong>改完程式必跑一次</strong>：這叫做「回歸測試（Regression Test）」，防範修 A 壞 B！",
            ],
            right_html=r_ut,
            tip="把這份測試精神帶進 Ch 07～Ch 09 的大型系統，你會發現有測試護航寫程式有多安心！",
        )
    )

    # =========================================================================
    # STAGE 4: Debugging Scenario, Deep Q&A, 2 Quizzes, Summary (P.22 - P.26)
    # =========================================================================
    slides.append(
        scenario_slide(
            "程式跑出來完全沒報錯，但報表總金額竟然少了一大截！",
            [
                ("bg-amber", "WRONG NUM!", "student", "", "老師，我的清洗跟分帳程式完全沒有紅字報錯，跑得很順，可是拿計算機一按，總金額竟然差了快五百塊……沒報錯反而完全不知道從哪找起！"),
                ("bg-indigo", "SHRINK IT!", "ta", "", "沒報錯的「邏輯 Bug」確實最磨人！千萬別直接盯著 100 筆資料硬看——第一步先把測資<strong>縮小成只有 2～3 筆</strong>，然後用單步追蹤觀察每一行的變數狀態！"),
                ("bg-sky", "FOUND IT!", "student", "", "哇！一縮小測資並看變數面板，立刻發現我在去重前忘了先 <code>strip()</code>，導致兩筆同分類沒合在一起，還有一筆進了錯誤的 <code>elif</code> 分支！"),
                ("bg-mint", "DEBUG 3!", "prof", "", "太棒了！記住除錯三部曲：<strong>① 縮小測資 → ② 單步看變數中繼值 → ③ 補上一條 <code>assert</code> 永遠鎖住這個 Bug</strong>！"),
            ],
            "語法錯誤 Python 會幫你指路，邏輯錯誤要靠「縮小測資＋單步追蹤變數」自己當偵探！",
        )
    )

    slides.append(
        qa_slide(
            "寫不出複雜題目怎麼辦？與五大必測「邊界測資」",
            [
                ("看到一個多步驟複雜問題，腦中一時想不出完美寫法怎麼辦？",
                 "<strong>先求動 → 再求準 → 最後求快！</strong>允許自己第一版寫得直白一點，先拿 3 筆假資料手算並畫出流程圖，跑出正確答案後再換更適合的容器（如 <code>list</code> 改 <code>set</code>）或抽成小函式。"),
                ("為什麼程式在範例測資跑對了，換一份正式資料就出包？",
                 "因為範例通常是理想資料！正式資料一定會出現<strong>五大邊界</strong>：① 空資料（<code>[]</code> / <code>''</code>）、② 只有 1 筆資料、③ 全部重複或相同、④ 數值為 0 或除不盡、⑤ 前後多空白或大小寫混雜。"),
                ("學完這六章後，怎麼讓 Python 真正變成自己一輩子的工具？",
                 "立刻挑一個你生活或工作上覺得煩的小事來寫——整理記帳表、自動重命名照片、統計社團報名表！做完第一個幫到自己的小工具，你就正式跨入實戰大門了！"),
            ],
            "寫完任何函式後，花 30 秒問自己：「如果我丟一個空清單 <code>[]</code> 進去，它會不會爆？」這一個習慣能幫你擋掉一半的實務地雷。",
        )
    )

    slides.append(
        quiz_slide(
            "實戰追蹤測驗 ①：資料清洗順序與區間接軌邊界",
            """raw = [' Apple', 'apple ', 'APPLE']
a = {x.strip().lower() for x in raw}
slots = [(9, 11), (11, 13), (12, 15)]
merged = [slots[0]]
for s, e in slots[1:]:
    ps, pe = merged[-1]
    if s < pe:
        merged[-1] = (ps, max(pe, e))
    else:
        merged.append((s, e))
print(len(a), merged)""",
            "請問執行左側程式碼後，會印出哪一組結果？",
            [
                ("A", "3 [(9, 15)]"),
                ("B", "1 [(9, 15)]"),
                ("C", "1 [(9, 11), (11, 15)]"),
                ("D", "2 [(9, 11), (11, 15)]"),
            ],
            "C",
            "三筆字串先 strip() 再 lower() 全變成 'apple'，所以 len(a) == 1；區間條件是嚴格小於 s < pe，(11, 13) 不與 (9, 11) 重疊，但 (12, 15) 與 (11, 13) 重疊合併為 (11, 15)，答案為 1 [(9, 11), (11, 15)]！",
            "清洗順序與區間 < / <= 邊界，都是真實專案裡最常出現的細節！",
        )
    )

    slides.append(
        quiz_slide(
            "實戰追蹤測驗 ②：Jaccard 相似度與推薦差集",
            """me = {'茶', '咖啡', '蛋糕'}
friend = {'咖啡', '蛋糕', '餅乾', '布丁'}
sim = len(me & friend) / len(me | friend)
recs = sorted(friend - me)
print(round(sim, 2), recs)""",
            "請計算交集、聯集與差集，選出正確輸出：",
            [
                ("A", "0.4 ['布丁', '餅乾']"),
                ("B", "0.5 ['布丁', '餅乾']"),
                ("C", "0.4 ['茶']"),
                ("D", "0.67 ['布丁', '餅乾']"),
            ],
            "A",
            "交集 {'咖啡', '蛋糕'} 共 2 項；聯集共 5 項，所以相似度 2 / 5 = 0.4；差集 friend - me 是 {'布丁', '餅乾'}，排序後為 ['布丁', '餅乾']！",
            "集合運算讓推薦系統的邏輯讀起來跟數學公式一樣直白！",
        )
    )

    slides.append(
        summary_slide(
            "Ch 06",
            "全六章綜合實戰心法大檢核",
            [
                ("bg-mint", "面對複雜任務動手寫程式前，最穩的三步節奏是什麼？", "先看懂需求與邊界思考 → 畫出流程圖與容器設計 → 再分函式實作與測試"),
                ("bg-sky", "批次處理外部表單時，避免單筆髒資料弄垮整批程式的策略是？", "異常隔離：把異常列與行號存進 errors 並 continue，讓正常資料順利完成"),
                ("bg-indigo", "為什麼要把情緒關鍵字權重放進 <code>dict</code> 而不是寫滿 <code>if/elif</code>？", "資料驅動設計：擴充詞庫只需改字典資料，核心程式碼完全不用動"),
                ("bg-amber", "多人分帳遇到除不盡（如 1000 ÷ 3）時，用哪個內建函式避免少 1 元？", "divmod(total, n) 一次取得商與餘數，並搭配雙指標最少轉帳"),
                ("bg-slate", "偵測行程撞期或合併忙碌區間，最關鍵的第一步預處理是什麼？", "先依開始時間排序 sorted(slots)，再掃描比對 start < prev_end"),
                ("bg-mint", "程式沒報錯但算出來數字不對（邏輯 Bug），最有效的除錯三部曲？", "縮小測資至 2～3 筆 → 單步追蹤觀察變數中繼值 → 補上 assert 鎖住 Bug"),
            ],
            next_href="py07_system_decomposition.html",
            next_label="下一章：Ch 07 大型系統多層功能分解實戰 →",
        )
    )

    write_deck(
        Path("Python/Slide/py06_problem_solving.html"),
        "Ch 06：綜合實戰 — 用 Python 拆解並解決複雜問題",
        "Ch 06：綜合實戰 — 需求思考 → 流程設計 → 程式實作",
        slides,
    )


if __name__ == "__main__":
    build()
