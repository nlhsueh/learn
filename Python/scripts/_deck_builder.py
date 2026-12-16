#!/usr/bin/env python3
"""
Reusable builder for oLearn/Python interactive slide decks.
- Automatically syntax-highlights Python code blocks.
- Executes every non-quiz code snippet with real Python to verify outputs.
- Enforces AGENTS.md rules (no C/Java/CS-major prerequisites).
"""

from __future__ import annotations

import html
import io
import json
import pathlib
import re
import contextlib


FORBIDDEN_PATTERNS = [
    r"C\s*語言",
    r"C\+\+",
    r"\bJava\b",
    r"資工系",
    r"大學資工",
    r"CS\s*CORE",
]

PY_KEYWORDS = {
    "and", "as", "assert", "break", "class", "continue", "def", "del",
    "elif", "else", "except", "False", "finally", "for", "from", "global",
    "if", "import", "in", "is", "lambda", "None", "nonlocal", "not", "or",
    "pass", "raise", "return", "True", "try", "while", "with", "yield",
}

PY_BUILTINS = {
    "abs", "all", "any", "bool", "dict", "enumerate", "filter", "float",
    "frozenset", "id", "input", "int", "isinstance", "len", "list", "map",
    "max", "min", "open", "print", "range", "round", "set", "sorted", "str",
    "sum", "tuple", "type", "zip",
}

TOKEN_RE = re.compile(
    r"""(?P<cm>#[^\n]*)"""
    r"""|(?P<str>(?:[fFrRbBuU]{0,2})(?:'''[\s\S]*?'''|\"\"\"[\s\S]*?\"\"\"|'[^'\n]*'|\"[^\"\n]*\"))"""
    r"""|(?P<num>\b\d+(?:\.\d+)?\b)"""
    r"""|(?P<id>\b[A-Za-z_]\w*\b)"""
)


def highlight_python_line(line: str) -> str:
    out: list[str] = []
    pos = 0
    for m in TOKEN_RE.finditer(line):
        if m.start() > pos:
            out.append(html.escape(line[pos:m.start()]))
        kind = m.lastgroup
        tok = html.escape(m.group(0))
        if kind == "cm":
            out.append(f'<span class="cm">{tok}</span>')
        elif kind == "str":
            out.append(f'<span class="str">{tok}</span>')
        elif kind == "num":
            out.append(f'<span class="num">{tok}</span>')
        elif kind == "id":
            raw = m.group(0)
            if raw in PY_KEYWORDS:
                out.append(f'<span class="kw">{tok}</span>')
            elif raw in PY_BUILTINS:
                out.append(f'<span class="fn">{tok}</span>')
            else:
                out.append(tok)
        pos = m.end()
    if pos < len(line):
        out.append(html.escape(line[pos:]))
    return "".join(out)


def run_python_snippet(code: str) -> str:
    buf = io.StringIO()
    ns: dict = {}
    with contextlib.redirect_stdout(buf):
        exec(compile(code, "<slide_snippet>", "exec"), ns, ns)
    return buf.getvalue().rstrip("\n")


def render_runner(
    filename: str,
    code: str,
    steps: list[dict],
    explain: list[str],
    *,
    output: str | None = None,
    verify_exec: bool = True,
    quiz_mode: bool = False,
) -> str:
    if verify_exec and not quiz_mode:
        real_out = run_python_snippet(code)
        if output is None:
            output = real_out
        elif output.strip() != real_out.strip():
            raise ValueError(
                f"Output mismatch in {filename}:\n"
                f"  expected: {output!r}\n"
                f"  actual:   {real_out!r}"
            )
    if output is None:
        output = "(請先在右側作答，再核對解析！)"

    lines_html = "".join(
        f'<div class="code-line"><span class="ln-num">{i}</span><span>{highlight_python_line(ln)}</span></div>'
        for i, ln in enumerate(code.strip("\n").splitlines(), 1)
    )
    btns_html = (
        '<button type="button" class="run-btn">▶ 執行</button>\n      <button type="button" class="reset-btn" title="重置">↺</button>'
        if quiz_mode
        else (
            '<button type="button" class="run-btn">▶ 執行</button>\n'
            '      <button type="button" class="step-btn" title="單步追蹤執行與變數狀態">👣 逐步追蹤</button>\n'
            '      <button type="button" class="code-explain-btn" title="開啟逐行技術解析">📖 逐行解析</button>\n'
            '      <button type="button" class="reset-btn" title="重置">↺</button>'
        )
    )
    return (
        f'<div class="py-runner" '
        f'data-output="{html.escape(output, quote=True)}" '
        f'data-steps="{html.escape(json.dumps(steps, ensure_ascii=False), quote=True)}" '
        f'data-explain="{html.escape(json.dumps(explain, ensure_ascii=False), quote=True)}">\n'
        f'  <div class="py-runner-bar">\n'
        f'    <div class="py-dots"><span class="dot dot-r"></span><span class="dot dot-y"></span><span class="dot dot-g"></span><span>{html.escape(filename)}</span></div>\n'
        f'    <div class="py-runner-btns">\n      {btns_html}\n    </div>\n'
        f'  </div>\n'
        f'  <div class="py-code-lines">{lines_html}</div>\n'
        f'  <div class="py-state-bar"></div>\n'
        f'  <div class="py-console"></div>\n'
        f'</div>'
    )


def tip_bar(text_html: str) -> str:
    return (
        '  <div class="sensei-tip">\n'
        '  <span class="cast-avatar" data-role="prof" data-size="42" style="display:inline-flex;flex-shrink:0;"></span>\n'
        f'  <div style="flex:1;"><strong><span class="cast-name" data-role="prof">薛教授</span> 實戰筆記：</strong>{text_html}</div>\n'
        '</div>'
    )


def cover_slide(ch_code: str, title: str, subtitle: str, desc_html: str) -> str:
    return f"""<section class="slide slide-cover" data-title="封面：{html.escape(title)}">
  <div class="cover-badge">PYTHON FOR EVERYONE · 互動圖解講義 · {html.escape(ch_code)}</div>
  <h1 class="cover-title">{html.escape(title)}</h1>
  <div class="cover-sub">{html.escape(subtitle)}</div>
  <p class="cover-desc">{desc_html}</p>
  <div class="cover-cast">
    <div class="cover-cast-item" data-open-cast="1" title="點擊自訂你的頭像與姓名">
      <span class="cast-avatar" data-role="student" data-size="76" style="display:inline-flex;flex-shrink:0;"></span>
      <div style="font-size:0.86rem;font-weight:700;margin-top:5px;"><span class="cast-name" data-role="student">宇軒</span>（你自己）</div>
    </div>
    <div class="cover-cast-item" data-open-cast="1" title="點擊更換助教造型與稱呼">
      <span class="cast-avatar" data-role="ta" data-size="76" style="display:inline-flex;flex-shrink:0;"></span>
      <div style="font-size:0.86rem;font-weight:700;margin-top:5px;"><span class="cast-name" data-role="ta">陳助教</span>（助教）</div>
    </div>
    <div class="cover-cast-item" data-open-cast="1" title="點擊更換薛教授裝扮">
      <span class="cast-avatar" data-role="prof" data-size="76" style="display:inline-flex;flex-shrink:0;"></span>
      <div style="font-size:0.86rem;font-weight:700;margin-top:5px;"><span class="cast-name" data-role="prof">薛教授</span>（授課老師）</div>
    </div>
  </div>
  <div>
    <button type="button" class="tb-btn primary" data-open-cast="1" style="padding:8px 18px;font-size:0.9rem;">🎭 點此自訂薛教授裝扮、助教與你的照片／小名（跨章自動記憶）</button>
  </div>
</section>"""


def roadmap_slide(ch_code: str, total_pages: int, stages: list[tuple[str, str, str, str]], tip: str) -> str:
    cards = []
    for bg, num, heading, desc in stages:
        cards.append(
            f'      <div class="panel {bg}">\n'
            f'        <span class="panel-num">{num}</span>\n'
            f'        <div style="font-weight:800;font-size:1.05rem;margin-top:6px;">{heading}</div>\n'
            f'        <div style="font-size:0.94rem;color:#334155;line-height:1.6;">{desc}</div>\n'
            f'      </div>'
        )
    return f"""<section class="slide" data-title="學習路線圖：{html.escape(ch_code)} 四大階段">
  <div class="slide-head">
    <span class="slide-tag">ROADMAP</span>
    <h2 class="slide-h2">本章由淺入深四大階段（共 {total_pages} 頁）</h2>
  </div>
  <div class="slide-body">
    <div class="manga-grid-2">
{chr(10).join(cards)}
    </div>
  </div>
{tip_bar(tip)}
</section>"""


def split_code_slide(
    *,
    tag: str,
    tag_cls: str,
    title: str,
    bg: str,
    sfx: str,
    role: str,
    bubble_html: str,
    kp_title: str,
    kp_items: list[str],
    right_html: str,
    tip: str,
) -> str:
    speaker_default = "陳助教" if role == "ta" else "薛教授"
    lis = "\n".join(f"  <li>{it}</li>" for it in kp_items)
    return f"""<section class="slide" data-title="{html.escape(title, quote=True)}">
  <div class="slide-head">
    <span class="slide-tag {tag_cls}">{html.escape(tag)}</span>
    <h2 class="slide-h2">{html.escape(title)}</h2>
  </div>
  <div class="slide-body">
    <div class="manga-split">
      <div class="panel {bg}" style="justify-content:space-between;gap:14px;">
        <span class="sfx">{html.escape(sfx)}</span>
        <div style="display:flex;align-items:flex-start;gap:12px;margin-top:4px;">
          <span class="cast-avatar" data-role="{role}" data-size="82" style="display:inline-flex;flex-shrink:0;"></span>
          <div class="comic-bubble" style="flex:1;">
            <div class="speaker-row"><div class="speaker-name" style="margin:0;"><span class="cast-name" data-role="{role}">{speaker_default}</span></div></div>
            {bubble_html}
          </div>
        </div>
        <div class="key-points"><strong>{kp_title}</strong>
<ul>
{lis}
</ul></div>
      </div>
      <div style="display:flex;flex-direction:column;justify-content:center;gap:10px;">
        {right_html}
      </div>
    </div>
  </div>
{tip_bar(tip)}
</section>"""


def scenario_slide(title: str, panels: list[tuple[str, str, str, str, str]], tip: str) -> str:
    role_names = {"student": "宇軒", "ta": "陳助教", "prof": "薛教授"}
    blocks = []
    for idx, (bg, sfx, role, _unused, text_html) in enumerate(panels, 1):
        blocks.append(
            f'<div class="panel {bg}">\n'
            f'  <span class="panel-num">PANEL 0{idx}</span>\n'
            f'  <span class="sfx">{html.escape(sfx)}</span>\n'
            f'  <div style="display:flex;align-items:center;gap:12px;margin-top:6px;">\n'
            f'    <span class="cast-avatar" data-role="{role}" data-size="70" style="display:inline-flex;flex-shrink:0;"></span>\n'
            f'    <div class="comic-bubble" style="flex:1;">\n'
            f'      <div class="speaker-row"><div class="speaker-name" style="margin:0;"><span class="cast-name" data-role="{role}">{role_names[role]}</span></div></div>\n'
            f'      {text_html}\n'
            f'    </div>\n'
            f'  </div>\n'
            f'</div>'
        )
    return f"""<section class="slide" data-title="實務劇本：{html.escape(title, quote=True)}">
  <div class="slide-head">
    <span class="slide-tag tag-manga">SCENE // 實務情境劇場</span>
    <h2 class="slide-h2">{html.escape(title)}</h2>
  </div>
  <div class="slide-body"><div class="manga-grid-2">{"".join(blocks)}</div></div>
{tip_bar(tip)}
</section>"""


def qa_slide(title: str, qas: list[tuple[str, str]], tip: str) -> str:
    cards = []
    for idx, (q, a) in enumerate(qas, 1):
        cards.append(
            f'<div class="qa-card">'
            f'<div class="qa-q"><span class="qa-badge">Q{idx}</span><span>{q}</span></div>'
            f'<div class="qa-a">{a}</div>'
            f'</div>'
        )
    return f"""<section class="slide" data-title="Q&amp;A：{html.escape(title, quote=True)}">
  <div class="slide-head">
    <span class="slide-tag tag-qa">DEEP Q&amp;A // 觀念辨析</span>
    <h2 class="slide-h2">{html.escape(title)}</h2>
  </div>
  <div class="slide-body"><div class="qa-stack">{"".join(cards)}</div></div>
{tip_bar(tip)}
</section>"""


def quiz_slide(
    title: str,
    code: str,
    question_html: str,
    options: list[tuple[str, str]],
    answer: str,
    explain: str,
    tip: str,
) -> str:
    runner_html = render_runner("challenge.py", code, [], [], verify_exec=False, quiz_mode=True)
    opts_html = "".join(
        f'<button type="button" class="quiz-opt" data-opt="{k}"><strong>{k}.</strong> {html.escape(txt)}</button>'
        for k, txt in options
    )
    return f"""<section class="slide" data-title="測驗：{html.escape(title, quote=True)}">
  <div class="slide-head">
    <span class="slide-tag tag-quiz">CHALLENGE // 程式追蹤測驗</span>
    <h2 class="slide-h2">{html.escape(title)}</h2>
  </div>
  <div class="slide-body">
    <div class="manga-split">
      <div style="display:flex;flex-direction:column;justify-content:center;">{runner_html}</div>
      <div class="quiz-box" data-answer="{answer}" data-explain="{html.escape(explain, quote=True)}">
        <div class="quiz-q">{question_html}</div>
        <div class="quiz-opts">{opts_html}</div>
        <div class="quiz-fb"></div>
      </div>
    </div>
  </div>
{tip_bar(tip)}
</section>"""


def summary_slide(
    ch_code: str,
    heading: str,
    items: list[tuple[str, str, str]],
    next_href: str | None = None,
    next_label: str | None = None,
) -> str:
    panels = []
    for idx, (bg, q_html, ans) in enumerate(items, 1):
        panels.append(
            f'      <div class="panel {bg}">\n'
            f'        <div style="font-weight:800;font-size:0.96rem;">{idx}. {q_html}</div>\n'
            f'        <div><span class="reveal-pill" data-answer="{html.escape(ans, quote=True)}">點擊揭曉</span></div>\n'
            f'      </div>'
        )
    right_link = (
        f'<a class="tb-btn primary" href="{next_href}">{html.escape(next_label)}</a>'
        if next_href and next_label
        else '<a class="tb-btn primary" href="../index.html">🎉 完成全六章！回到課程總覽 →</a>'
    )
    return f"""<section class="slide" data-title="總結：{html.escape(ch_code)} 核心檢核表">
  <div class="slide-head">
    <span class="slide-tag tag-quiz">SUMMARY // {html.escape(ch_code)} 核心檢核表</span>
    <h2 class="slide-h2">{html.escape(heading)}</h2>
  </div>
  <div class="slide-body">
    <div class="manga-grid-2">
{chr(10).join(panels)}
    </div>
  </div>
  <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;">
    <a class="tb-btn" href="../index.html">← 回 Python 課程首頁</a>
    {right_link}
  </div>
</section>"""


def lint_agents_rules(html_text: str, filename: str) -> None:
    violations = []
    for pat in FORBIDDEN_PATTERNS:
        for m in re.finditer(pat, html_text):
            ctx = html_text[max(0, m.start() - 25): min(len(html_text), m.end() + 25)].replace("\n", " ")
            violations.append(f"{pat!r} -> ...{ctx}...")
    if violations:
        raise ValueError(f"AGENTS.md rule violation in {filename}:\n  " + "\n  ".join(violations))


def write_deck(
    out_path: pathlib.Path,
    page_title: str,
    deck_pill: str,
    slides: list[str],
) -> None:
    total = len(slides)
    full_html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(page_title)} | nlh-learn</title>
  <link rel="stylesheet" href="../assets/py-manga.css">
</head>
<body>
  <header class="deck-topbar">
    <div class="topbar-left">
      <a class="tb-btn" href="../index.html">← Python 首頁</a>
      <div class="jump-wrap">
        <button type="button" id="jumpBtn" class="tb-btn">📑 章節跳頁 ▾</button>
        <div id="jumpMenu" class="jump-menu"></div>
      </div>
      <span class="deck-title-pill">{html.escape(deck_pill)}</span>
    </div>
    <div class="topbar-right">
      <span id="slideCounter" class="slide-counter">1 / {total}</span>
    </div>
  </header>

  <main class="deck-stage">
    {"".join(slides)}
  </main>

  <footer class="deck-bottombar">
    <button type="button" id="prevBtn" class="tb-btn">← 上一頁</button>
    <div id="progressTrack" class="progress-track" title="點擊進度條快速跳頁">
      <div id="progressFill" class="progress-fill"></div>
    </div>
    <button type="button" id="nextBtn" class="tb-btn">下一頁 →</button>
  </footer>

  <script src="../assets/py-audio-map.js"></script>
  <script src="../assets/py-manga.js"></script>
  <script src="../assets/py-cast.js"></script>
</body>
</html>
"""
    lint_agents_rules(full_html, out_path.name)
    out_path.write_text(full_html, encoding="utf-8")
    print(f"[OK] Generated {out_path} ({total} slides, {len(full_html):,} bytes, AGENTS.md lint PASS)")
