#!/usr/bin/env python3
"""
Upgrade .py-runner data-steps in oLearn/Python HTML slide decks using Python's
real sys.settrace() debugger hook!

Authentic IDE Debugger Semantics (VS Code / Python Tutor):
  - Each step captures the state strictly BEFORE `line` executes:
      * `line`:      next line about to execute (0 on final completion step)
      * `prevLine`:  line that just finished executing (null on step 1)
      * `func`:      current function name ("" at module level)
      * `locals`:    ALL live real variables {name: compact_repr} in current scope
      * `changed`:   list of variable names newly added or modified since prev step
      * `stdout`:    cumulative stdout printed BEFORE `line` executes
      * `note`:      concise Chinese pedagogical explanation (kept out of vars!)
      * `done`:      true on the final post-execution summary step
"""

from __future__ import annotations

import argparse
import contextlib
import html
import io
import json
import os
import pathlib
import re
import sys
import tempfile
import types


SKIP_TYPES = (types.ModuleType, types.FunctionType, type, types.BuiltinFunctionType)
MAX_TRACE_STEPS = 160


def compact_repr(val, max_len: int = 72) -> str:
    try:
        r = repr(val)
    except Exception:
        r = f"<{type(val).__name__}>"
    if len(r) > max_len:
        r = r[: max_len - 1] + "…"
    return r


def snapshot_locals(f_locals: dict) -> dict[str, str]:
    snap: dict[str, str] = {}
    for k, v in f_locals.items():
        if k.startswith("__") and k.endswith("__"):
            continue
        if isinstance(v, SKIP_TYPES):
            continue
        # Skip internal comprehension iterator vars like '.0'
        if k.startswith("."):
            continue
        snap[k] = compact_repr(v)
    return snap


def auto_line_note(code_line: str) -> str:
    t = code_line.strip()
    if not t:
        return "執行此行"
    if t.startswith("import ") or t.startswith("from "):
        return "匯入模組或工具"
    if t.startswith("def "):
        m = re.match(r"def\s+([A-Za-z_]\w*)", t)
        return f"定義函式 {m.group(1)}()" if m else "定義函式"
    if t.startswith("class "):
        return "定義類別"
    if t.startswith("return"):
        return "回傳結果並結束函式"
    if t.startswith("print("):
        return "呼叫 print() 輸出結果到螢幕"
    if t.startswith("if ") or t.startswith("elif "):
        return "檢查條件是否成立"
    if t.startswith("else:"):
        return "進入 else 分支"
    if t.startswith("for "):
        return "進入／推進 for 迴圈下一輪"
    if t.startswith("while "):
        return "檢查 while 迴圈條件"
    if t.startswith("assert "):
        return "執行 assert 斷言驗證"
    if t.startswith("try:"):
        return "進入 try 錯誤保護區塊"
    if t.startswith("except"):
        return "進入 except 攔截例外"
    if t.startswith("raise "):
        return "主動拋出例外"
    if t.startswith("with "):
        return "進入 with Context Manager 區塊"
    m = re.match(r"^([A-Za-z_]\w*(?:\s*,\s*[A-Za-z_]\w*)*)\s*(?::[^=]+)?=", t)
    if m and not t.startswith(("==", "!=")):
        return f"計算並指派變數 {m.group(1)}"
    return "執行此行敘述"


def record_trace(code: str, existing_notes: dict[int, str], allow_temp_files: bool = False) -> tuple[list[dict], str] | None:
    """Run `code` under sys.settrace and return (steps, final_stdout), or None if untraceable."""
    code_no_comments = re.sub(r"#.*", "", code)
    # Quick skip for code that calls interactive input() or sys.stdin
    if re.search(r"\binput\s*\(", code_no_comments):
        return None
    if not allow_temp_files and re.search(r"\bopen\s*\(", code_no_comments):
        return None
    if re.search(r"\bsys\.stdin\b", code_no_comments):
        return None

    lines = code.splitlines()
    buf = io.StringIO()
    raw_events: list[dict] = []
    truncated = False

    def tracer(frame, event, arg):
        nonlocal truncated
        if frame.f_code.co_filename != "<slide_trace>":
            return None
        if event == "call":
            return tracer
        if event == "line":
            if len(raw_events) >= MAX_TRACE_STEPS:
                truncated = True
                return None
            lno = frame.f_lineno
            func_name = frame.f_code.co_name
            if func_name == "<module>":
                func_name = ""
            # Skip comprehension internal frames like <listcomp>, <genexpr>, <dictcomp>, <setcomp>
            if func_name.startswith("<") and func_name.endswith(">"):
                return tracer
            raw_events.append(
                {
                    "line": lno,
                    "func": func_name,
                    "locals": snapshot_locals(frame.f_locals),
                    "stdout": buf.getvalue().rstrip("\n"),
                }
            )
        return tracer

    ns: dict = {"__name__": "__main__"}
    try:
        compiled = compile(code, "<slide_trace>", "exec")
    except SyntaxError:
        return None

    old_trace = sys.gettrace()
    old_cwd = os.getcwd()
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            os.chdir(tmpdir)
            with contextlib.redirect_stdout(buf):
                sys.settrace(tracer)
                exec(compiled, ns, ns)
    except Exception:
        return None
    finally:
        sys.settrace(old_trace)
        os.chdir(old_cwd)

    if not raw_events or truncated:
        return None

    final_stdout = buf.getvalue().rstrip("\n")
    final_locals = snapshot_locals(ns)

    steps: list[dict] = []
    prev_line = None
    prev_locals_by_func: dict[str, dict[str, str]] = {}

    for ev in raw_events:
        lno = ev["line"]
        fn = ev["func"]
        cur_locals = ev["locals"]
        prev_snap = prev_locals_by_func.get(fn, {})
        changed = [k for k, v in cur_locals.items() if prev_snap.get(k) != v]
        prev_locals_by_func[fn] = dict(cur_locals)

        src_line = lines[lno - 1] if 1 <= lno <= len(lines) else ""
        base_note = existing_notes.get(lno) or auto_line_note(src_line)
        prefix = f"即將執行第 {lno} 行（{fn}() 內）" if fn else f"即將執行第 {lno} 行"
        steps.append(
            {
                "line": lno,
                "prevLine": prev_line,
                "func": fn,
                "locals": cur_locals,
                "changed": changed,
                "stdout": ev["stdout"],
                "note": f"{prefix}：{base_note}",
            }
        )
        prev_line = lno

    # Final post-execution summary step (after the last line has executed!)
    last_mod_snap = prev_locals_by_func.get("", {})
    final_changed = [k for k, v in final_locals.items() if last_mod_snap.get(k) != v]
    steps.append(
        {
            "line": 0,
            "prevLine": prev_line,
            "func": "",
            "locals": final_locals,
            "changed": final_changed,
            "stdout": final_stdout,
            "note": "✅ 程式執行完畢！上方顯示所有變數的最終狀態，下方為完整螢幕輸出。",
            "done": True,
        }
    )
    return steps, final_stdout


def extract_code_from_runner(runner_html: str) -> str:
    m = re.search(r'<div class="py-code-lines">(.*?)</div>\s*<div class="py-state-bar">', runner_html, re.S)
    if not m:
        return ""
    line_blocks = re.findall(r'<div class="code-line"><span class="ln-num">\d+</span><span>(.*?)</span></div>', m.group(1), re.S)
    code_lines = []
    for lb in line_blocks:
        txt = re.sub(r"<[^>]+>", "", lb)
        code_lines.append(html.unescape(txt))
    return "\n".join(code_lines)


def upgrade_html_file(path: pathlib.Path, dry_run: bool = False, include_challenges: bool = False) -> tuple[int, int]:
    raw = path.read_text(encoding="utf-8")
    upgraded = 0
    skipped = 0

    pattern = re.compile(
        r'(<div class="py-runner"\s+data-output=")([^"]*)("\s+data-steps=")([^"]*)("[\s\S]*?<div class="py-console"></div>\s*</div>)',
        re.S,
    )

    def repl(m: re.Match) -> str:
        nonlocal upgraded, skipped
        prefix, old_out, mid, old_steps_esc, suffix = m.groups()
        full_block = m.group(0)
        is_challenge = 'challenge.py' in full_block or '作答' in html.unescape(old_out)
        # Skip quiz runners without a step button unless include_challenges is enabled
        if 'class="step-btn"' not in full_block and not (include_challenges and is_challenge):
            skipped += 1
            return full_block

        code = extract_code_from_runner(full_block)
        if not code.strip():
            skipped += 1
            return full_block

        existing_notes: dict[int, str] = {}
        try:
            old_steps = json.loads(html.unescape(old_steps_esc))
            for s in old_steps:
                if isinstance(s, dict) and isinstance(s.get("line"), int) and s.get("note"):
                    # Keep original teaching note without duplicating prefix
                    n = re.sub(r"^即將執行第\s*\d+\s*行(?:（[^）]+）)?[：:]\s*", "", str(s["note"])).strip()
                    if n and not n.startswith("✅"):
                        existing_notes.setdefault(s["line"], n)
        except Exception:
            pass

        traced = record_trace(code, existing_notes, allow_temp_files=(include_challenges and is_challenge))
        if traced is None:
            skipped += 1
            return full_block

        new_steps, real_stdout = traced
        upgraded += 1
        new_steps_esc = html.escape(json.dumps(new_steps, ensure_ascii=False), quote=True)
        new_out_esc = html.escape(real_stdout, quote=True) if real_stdout else old_out
        if include_challenges and is_challenge and 'class="step-btn"' not in suffix:
            suffix = suffix.replace(
                '<button type="button" class="run-btn">▶ 執行</button>',
                '<button type="button" class="run-btn">▶ 執行</button>\n      <button type="button" class="step-btn">👣 逐步追蹤</button>',
                1,
            )
        return f"{prefix}{new_out_esc}{mid}{new_steps_esc}{suffix}"

    new_html = pattern.sub(repl, raw)
    if not dry_run and upgraded > 0:
        path.write_text(new_html, encoding="utf-8")
    return upgraded, skipped


def main() -> int:
    ap = argparse.ArgumentParser(description="Upgrade .py-runner data-steps using real sys.settrace()")
    ap.add_argument("files", nargs="+", help="HTML slide deck paths")
    ap.add_argument("--dry-run", action="store_true", help="Do not write changes")
    ap.add_argument("--include-challenges", action="store_true", help="Also trace challenge.py runners and add step buttons")
    args = ap.parse_args()

    total_up = 0
    total_sk = 0
    for f in args.files:
        p = pathlib.Path(f)
        up, sk = upgrade_html_file(p, dry_run=args.dry_run, include_challenges=args.include_challenges)
        total_up += up
        total_sk += sk
        print(f"  {p.name:<28} upgraded={up:>2} | skipped={sk:>2}")
    print(f"Total: upgraded={total_up}, skipped={total_sk}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
