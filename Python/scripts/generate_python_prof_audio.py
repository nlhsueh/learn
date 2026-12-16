#!/usr/bin/env python3
"""
Generate relaxed, natural Taiwanese classroom MP3 narration for oLearn/Python
interactive HTML slide decks using:
  1) Gemini 3 Flash (gemini-3-flash-preview) to turn each slide into relaxed,
     conversational classroom speech (NOT script-reading):
       - Professor slides: warm, relaxed Taiwanese CS professor (Umbriel)
       - TA slides (single speaker role='ta'): friendly, upbeat young Taiwanese
         female TA (Aoede)
  2) Gemini 3.1 Flash TTS (gemini-3.1-flash-tts-preview) with anti-leakage
     English director prompt, sentence chunking, and ffmpeg -16 LUFS loudnorm.
  3) Updates Python/assets/py-audio-map.js while preserving existing entries.
"""

from __future__ import annotations

import argparse
import asyncio
import base64
import concurrent.futures
import html
import json
import os
import pathlib
import re
import subprocess
import time
import urllib.error
import urllib.request
import wave


DEFAULT_PROF_VOICE = "Umbriel"
DEFAULT_TA_VOICE = "Aoede"
DEFAULT_EDGE_PROF_VOICE = "zh-CN-YunjianNeural"  # zh-TW-YunJheNeural currently returns close code 1000; preview only before Google Umbriel
DEFAULT_EDGE_TA_VOICE = "zh-TW-HsiaoChenNeural"
DEFAULT_TTS_MODEL = "gemini-3.1-flash-tts-preview"
DEFAULT_TEXT_MODEL = "gemini-3-flash-preview"

TTS_DIRECTOR_PROF_EN = (
    "Speak the following Traditional Chinese Python programming explanation in a very relaxed, "
    "friendly, warm, conversational standard Taiwanese male teacher voice (authentic Taiwan Mandarin "
    "pronunciation, accurate 2nd and 3rd tones, no regional slang or Beijing er-hua), like chatting "
    "casually and warmly with learners from all backgrounds with an easygoing smile, natural breathing "
    "pauses, and clear English technical terms"
)

TTS_DIRECTOR_TA_EN = (
    "Speak the following Traditional Chinese Python programming tip in a relaxed, bright, "
    "friendly, approachable young Taiwanese female teaching assistant voice in her early twenties "
    "(authentic Taiwan Mandarin pronunciation, accurate 2nd and 3rd tones, no regional slang or Beijing "
    "er-hua), like a helpful senior classmate casually explaining concepts to learners from all "
    "backgrounds with warm energy, natural conversational pauses, and clear English technical terms"
)

REWRITE_PROF_SYSTEM_PROMPT = """你是一位五十歲、個性親切幽默、在台灣任教多年的男老師（薛教授），正在用「輕鬆聊天、毫無架子」的方式為來自各領域的學習者講解 Python。
請根據這一頁互動講義的內容，寫出「像在教室輕鬆聊觀念」的自然口語講解。

嚴格規則：
1. 【面向所有人的跨領域視角】：這門課給所有人學習，**絕對不要預設學生學過 C / Java / C++ 等其他程式語言**，也**絕對不要預設學生是資工系**！禁止說「學過 C 語言的同學…」、「資工系學生…」。請從零基礎也能懂的生活比喻、日常應用與 Python 本身邏輯自然切入。
2. 【輕鬆自然、絕對不是唸稿】：語氣要比一般上課更輕鬆親切，像坐在講台邊跟大家聊天分享經驗一樣，千萬不要照唸投影片標題或條列！用白話、生活化的切入點，把這一頁最核心的「為什麼」講出感覺就好。
3. 【台灣老師輕鬆口吻】：標準得體但親切隨和的台灣國語（可自然使用「大家」、「其實這很有趣喔」、「老實說很多人一開始都會卡在這裡」、「我們來看看」等輕鬆語氣，不要死板、不要說教、也不要太台）。務必使用台灣慣用語（程式碼、記憶體、外掛、影片、變數、物件、迴圈、函式、套件），絕對不要用大陸用語。
4. 【程式碼不要逐行唸符號】：絕對不要唸出冒號、括號、縮排或逐行程式碼；輕鬆點出這段範例的亮點，提醒大家可以按右邊的「執行」或「逐步追蹤」自己玩看看。
5. 【依頁面類型掌控節奏與字數】：
   - 學習路線圖頁：輕鬆親切地預告這章要學什麼好玩的重點（約 110–160 字）。
   - 一般觀念或程式實戰頁：抓核心直覺講透，帶一點生活比喻或實務小故事，精煉不囉嗦（約 150–230 字，硬性上限 260 字）。
   - 實務劇本／踩雷案例頁：像聊天講一個大家常踩雷的真實故事，輕鬆帶出教訓（約 150–220 字）。
   - Q&A 深度辨析頁：像下課時回答大家發問，直接輕鬆破除迷思（約 150–220 字）。
   - 隨堂測驗頁：絕不唸選項也不爆雷答案！輕鬆點出這題的小陷阱，鼓勵大家先按暫停猜猜看（約 80–120 字）。
   - 本章總結頁：溫暖輕鬆收尾，點出帶得走的心法（約 100–150 字）。
6. 【純口語輸出】：只輸出最後要講的純文字段落（不要標題、不要條列符號、不要 Markdown、不要括號動作如「（笑）」）。英文專有名詞自然保留混唸即可。
"""

REWRITE_TA_SYSTEM_PROMPT = """你是一位二十出頭、親切活潑的台灣年輕女助教（像熱心的學姊一樣），正在用輕鬆自然的口吻幫來自各領域的學習者補充 Python 重點與避雷技巧。
請根據這一頁互動講義的內容，寫出「像學姊在練習課跟大家輕鬆聊重點」的自然口語講解。

嚴格規則：
1. 【面向所有人的跨領域視角】：這門課給所有人學習，**絕對不要預設學生學過 C / Java / C++ 等其他程式語言**，也**絕對不要預設學生是資工系**！禁止說「學過 C 語言…」、「資工系…」。請用新手零基礎都能聽懂的生活化比喻來說明。
2. 【輕鬆活潑、絕對不是唸稿】：語氣自然親切、帶點年輕助教的活力與同理心（懂新手哪裡容易卡關），千萬不要照著投影片逐字唸！用輕鬆好懂的方式幫大家抓出重點和最容易踩到的坑。
3. 【台灣年輕女助教口吻】：道地自然的台灣繁體中文口語（可自然使用「哈囉大家」、「這個地方真的超多人踩雷」、「我之前寫程式的時候也常遇到」、「大家可以試試看」等輕鬆親切語氣，自然不過度裝可愛）。務必使用台灣慣用語（程式碼、記憶體、外掛、影片、變數、物件、迴圈、函式、套件），絕對不要用大陸用語。
4. 【程式碼不要逐行唸符號】：不要逐行唸出冒號、括號或符號；只要輕鬆點出關鍵差異，提醒大家按右邊的「執行」或「逐步追蹤」看看效果就好。
5. 【字數與節奏】：精煉好吸收，約 150–220 字（硬性上限 250 字）。
6. 【純口語輸出】：只輸出最後要講的純文字段落（不要標題、不要條列符號、不要 Markdown、不要括號動作如「（笑）」）。英文專有名詞自然保留混唸即可。
"""


def load_api_key() -> str:
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if key:
        return key
    candidates = [
        pathlib.Path(".env"),
        pathlib.Path(__file__).resolve().parents[2] / ".env",
        pathlib.Path("/Users/nick-mini-26/oTeach/.env"),
    ]
    for candidate in candidates:
        if candidate.is_file():
            for line in candidate.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                if k.strip() == "GEMINI_API_KEY" and v.strip():
                    return v.strip().strip('"').strip("'")
    raise RuntimeError("GEMINI_API_KEY not found in environment or .env / oTeach/.env")


def clean_html_text(fragment: str) -> str:
    t = re.sub(r"<(script|style|svg)\b[^>]*>.*?</\1>", " ", fragment, flags=re.S | re.I)
    t = re.sub(r"<div class=\"py-runner-btns\">.*?</div>", " ", t, flags=re.S)
    t = re.sub(r"<button\b[^>]*>.*?</button>", " ", t, flags=re.S)
    t = re.sub(r"</(?:p|div|li|tr|h[1-6]|section)>", "\n", t, flags=re.I)
    t = re.sub(r"<br\s*/?>", "\n", t, flags=re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in t.splitlines()]
    lines = [ln for ln in lines if ln]
    return "\n".join(lines)


def classify_slide(title: str, body_html: str) -> str:
    if "路線圖" in title or "ROADMAP" in body_html:
        return "學習路線圖頁"
    if "測驗" in title or 'class="quiz-box' in body_html:
        return "隨堂測驗頁（絕對不要唸選項或爆雷答案）"
    if "總結" in title or "核心檢核" in title:
        return "本章總結與核心檢核表頁"
    if "Q&A" in title or "Q&amp;A" in title or "觀念辨析" in title:
        return "Q&A 深度辨析頁"
    if "實務劇本" in title or "劇本" in title:
        return "實務劇本／工程踩雷案例頁"
    return "一般觀念與程式實戰講解頁"


def parse_html_slides(html_path: pathlib.Path) -> list[dict]:
    raw = html_path.read_text(encoding="utf-8")
    sections = re.findall(
        r"<section\b([^>]*)>(.*?)</section>",
        raw,
        flags=re.S | re.I,
    )
    slides = []
    for idx, (attrs, body) in enumerate(sections, 1):
        cls_m = re.search(r'class="([^"]*)"', attrs)
        cls = cls_m.group(1) if cls_m else ""
        cls_tokens = set(cls.split())
        if "slide" not in cls_tokens:
            continue
        if cls_tokens & {"slide-cover", "slide-video", "slide-badges"}:
            continue
        if 'data-audio-id="none"' in attrs:
            continue
        title_m = re.search(r'data-title="([^"]*)"', attrs)
        title = html.unescape(title_m.group(1)).strip() if title_m else f"第 {idx} 頁"

        speaker_roles = re.findall(
            r'class="speaker-name"[^>]*>\s*<span class="cast-name" data-role="([^"]+)"',
            body,
        )
        is_ta = len(speaker_roles) == 1 and speaker_roles[0] == "ta"

        content_text = clean_html_text(body)
        slides.append(
            {
                "slide_no": idx,
                "title": title,
                "kind": classify_slide(title, body),
                "role": "ta" if is_ta else "prof",
                "content": content_text[:2200],
            }
        )
    return slides


def generate_lecture_script(
    api_key: str,
    chapter_label: str,
    slide: dict,
    total_slides: int,
    text_model: str = DEFAULT_TEXT_MODEL,
) -> str:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{text_model}:generateContent?key={api_key}"
    is_ta = slide["role"] == "ta"
    sys_prompt = REWRITE_TA_SYSTEM_PROMPT if is_ta else REWRITE_PROF_SYSTEM_PROMPT
    role_desc = "年輕親切女助教" if is_ta else "薛教授（輕鬆講課模式）"

    user_msg = (
        f"課程章節：{chapter_label}\n"
        f"頁碼：第 {slide['slide_no']} 頁（本章共 {total_slides} 頁）\n"
        f"主講角色：{role_desc}\n"
        f"頁面類型：{slide['kind']}\n"
        f"頁面標題：{slide['title']}\n\n"
        f"【本頁講義內容（僅供參考，請勿逐字照唸）】\n{slide['content']}\n\n"
        f"請以輕鬆自然的課堂口語，輸出這一頁的講解（純文字段落）："
    )
    payload = {
        "systemInstruction": {"parts": [{"text": sys_prompt}]},
        "contents": [{"parts": [{"text": user_msg}]}],
        "generationConfig": {"temperature": 0.8},
    }
    data_bytes = json.dumps(payload).encode("utf-8")

    last_err = None
    for attempt in range(1, 5):
        req = urllib.request.Request(
            url,
            data=data_bytes,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                rj = json.loads(resp.read().decode("utf-8"))
            txt = rj["candidates"][0]["content"]["parts"][0]["text"].strip()
            txt = re.sub(r"[*#`]", "", txt)
            txt = re.sub(r"（[^）]{1,12}）", "", txt)
            txt = re.sub(r"\s+", " ", txt).strip()
            if len(txt) < 30:
                raise RuntimeError(f"Generated script too short: {txt!r}")
            return txt
        except Exception as e:
            last_err = e
            wait = 3 * attempt
            print(
                f"  [rewrite retry {attempt}/4] p{slide['slide_no']:02d} -> {e} (wait {wait}s)",
                flush=True,
            )
            time.sleep(wait)
    raise RuntimeError(f"Failed to rewrite script for slide {slide['slide_no']}: {last_err}")


def split_tts_chunks(text: str, max_chars: int = 170) -> list[str]:
    clean = re.sub(r"\s+", " ", text).strip()
    if len(clean) <= max_chars:
        return [clean] if clean else []

    sentences = [
        p.strip()
        for p in re.split(r"(?<=[。！？!?])(?=\s*[^」』”’\)])|(?<=[。！？!?][」』”’])\s*", clean)
        if p and p.strip()
    ]
    chunks: list[str] = []
    buf = ""
    for sent in sentences:
        if buf and len(buf) + len(sent) > max_chars:
            chunks.append(buf.strip())
            buf = sent
        else:
            buf = (
                (buf + " " + sent).strip()
                if (buf and buf[-1].isascii() and sent[0].isascii())
                else (buf + sent)
            )
    if buf.strip():
        if chunks and len(buf.strip()) < 55 and len(chunks[-1]) + len(buf.strip()) <= max_chars + 35:
            chunks[-1] = chunks[-1] + buf.strip()
        else:
            chunks.append(buf.strip())
    return chunks


def _request_gemini_tts_pcm(
    api_key: str,
    text: str,
    voice: str,
    director_en: str,
    model: str,
    tag: str,
    max_retries: int = 5,
) -> bytes:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    contents_text = f'{director_en}:\n"{text.strip()}"'
    payload = {
        "contents": [{"parts": [{"text": contents_text}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
                "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}
            },
        },
    }
    data_bytes = json.dumps(payload).encode("utf-8")

    last_err = None
    for attempt in range(1, max_retries + 1):
        req = urllib.request.Request(
            url,
            data=data_bytes,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                resp_json = json.loads(resp.read().decode("utf-8"))
            parts = resp_json["candidates"][0]["content"]["parts"]
            inline = next((p["inlineData"] for p in parts if "inlineData" in p), None)
            if not inline:
                raise RuntimeError(f"No inlineData in TTS response: {str(resp_json)[:200]}")
            pcm = base64.b64decode(inline["data"])
            dur = len(pcm) / 48000.0
            max_expected = max(18.0, len(text) * 0.30 + 6.0)
            if dur < 1.0 or dur > max_expected:
                raise RuntimeError(
                    f"Abnormal TTS duration {dur:.2f}s for {len(text)} chars "
                    f"(expected 1.0s..{max_expected:.1f}s); retrying"
                )
            return pcm
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="replace")[:260]
            last_err = f"HTTP {e.code}: {err_body}"
            wait = min(30, 4 * attempt) if e.code in (429, 500, 502, 503, 504) else 2
            print(f"  [tts retry {attempt}/{max_retries}] {tag} -> {last_err} (wait {wait}s)", flush=True)
            time.sleep(wait)
        except Exception as e:
            last_err = str(e)
            wait = min(20, 3 * attempt)
            print(f"  [tts retry {attempt}/{max_retries}] {tag} -> {last_err} (wait {wait}s)", flush=True)
            time.sleep(wait)
    raise RuntimeError(f"Failed to synthesize {tag} after {max_retries} attempts: {last_err}")


def probe_mp3_duration(mp3_path: pathlib.Path) -> float:
    try:
        out = subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "default=noprint_wrappers=1:nokey=1",
                str(mp3_path),
            ],
            text=True,
        ).strip()
        return round(float(out), 1)
    except Exception:
        return 0.0


def synthesize_gemini_tts(
    api_key: str,
    text: str,
    voice: str,
    director_en: str,
    model: str,
    mp3_path: pathlib.Path,
    bitrate: str = "96k",
    max_retries: int = 5,
) -> float:
    chunks = split_tts_chunks(text, max_chars=170)
    tmp_chunk_wavs: list[pathlib.Path] = []
    silence_bytes = b"\x00" * (int(24000 * 0.42) * 2)
    merged_wav = mp3_path.with_suffix(".tmp.wav")

    try:
        for idx, ch in enumerate(chunks):
            tag = f"{mp3_path.parent.name}/{mp3_path.name}[{idx + 1}/{len(chunks)}]"
            pcm = _request_gemini_tts_pcm(api_key, ch, voice, director_en, model, tag, max_retries=max_retries)
            raw_wav = mp3_path.with_suffix(f".chunk{idx}_raw.wav")
            norm_wav = mp3_path.with_suffix(f".chunk{idx}.wav")
            tmp_chunk_wavs.extend([raw_wav, norm_wav])
            with wave.open(str(raw_wav), "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(24000)
                wf.writeframes(pcm)
            subprocess.run(
                [
                    "ffmpeg", "-y", "-i", str(raw_wav),
                    "-af", "highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le",
                    str(norm_wav),
                ],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )

        with wave.open(str(merged_wav), "wb") as out_wf:
            out_wf.setnchannels(1)
            out_wf.setsampwidth(2)
            out_wf.setframerate(24000)
            for idx in range(len(chunks)):
                norm_wav = mp3_path.with_suffix(f".chunk{idx}.wav")
                with wave.open(str(norm_wav), "rb") as in_wf:
                    out_wf.writeframes(in_wf.readframes(in_wf.getnframes()))
                if idx < len(chunks) - 1:
                    out_wf.writeframes(silence_bytes)

        subprocess.run(
            ["ffmpeg", "-y", "-i", str(merged_wav), "-ac", "1", "-ar", "24000", "-b:a", bitrate, str(mp3_path)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return probe_mp3_duration(mp3_path)
    finally:
        for p in tmp_chunk_wavs + [merged_wav]:
            if p.exists():
                p.unlink()


def synthesize_edge_tts(
    text: str,
    voice: str,
    mp3_path: pathlib.Path,
    bitrate: str = "96k",
    rate: str = "+4%",
    max_retries: int = 4,
) -> float:
    import edge_tts

    raw_mp3 = mp3_path.with_suffix(".edge_raw.mp3")
    last_err = None
    try:
        for attempt in range(1, max_retries + 1):
            try:
                async def _run():
                    comm = edge_tts.Communicate(text.strip(), voice=voice, rate=rate)
                    await comm.save(str(raw_mp3))

                asyncio.run(_run())
                if not raw_mp3.exists() or raw_mp3.stat().st_size < 500:
                    raise RuntimeError("Empty edge-tts output")
                subprocess.run(
                    [
                        "ffmpeg", "-y", "-i", str(raw_mp3),
                        "-af", "highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11",
                        "-ac", "1", "-ar", "24000", "-b:a", bitrate,
                        str(mp3_path),
                    ],
                    check=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                return probe_mp3_duration(mp3_path)
            except Exception as e:
                last_err = str(e)
                wait = min(15, 2 * attempt)
                print(f"  [edge-tts retry {attempt}/{max_retries}] {mp3_path.name} -> {last_err} (wait {wait}s)", flush=True)
                time.sleep(wait)
        raise RuntimeError(f"edge-tts failed for {mp3_path.name}: {last_err}")
    finally:
        if raw_mp3.exists():
            raw_mp3.unlink()


def update_py_audio_map(map_js_path: pathlib.Path, new_entries: dict[str, str]) -> None:
    existing: dict[str, str] = {}
    if map_js_path.exists():
        txt = map_js_path.read_text(encoding="utf-8")
        m = re.search(r"window\.PY_AUDIO_MAP\s*=\s*(\{[\s\S]*?\})\s*;", txt)
        if m:
            try:
                existing = json.loads(m.group(1))
            except Exception:
                existing = {}
    existing.update(new_entries)
    map_js_path.write_text(
        "window.PY_AUDIO_MAP = " + json.dumps(existing, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate relaxed Taiwanese Prof/TA MP3s for oLearn Python slides")
    ap.add_argument("--html", required=True, help="Path to Python slide HTML file")
    ap.add_argument("--chapter", required=True, help="Chapter prefix, e.g. ch01, ch02, ch03")
    ap.add_argument("--out-dir", default="", help="Output dir (default: Python/audio/<chapter>)")
    ap.add_argument("--map-js", default="Python/assets/py-audio-map.js", help="Path to py-audio-map.js")
    ap.add_argument("--prof-voice", default=DEFAULT_PROF_VOICE, help=f"Google Professor voice (default: {DEFAULT_PROF_VOICE})")
    ap.add_argument("--ta-voice", default=DEFAULT_TA_VOICE, help=f"Google young female TA voice (default: {DEFAULT_TA_VOICE})")
    ap.add_argument("--tts-engine", choices=["google", "edge"], default="google", help="TTS engine: google (Gemini TTS) or edge (free preview)")
    ap.add_argument("--edge-prof-voice", default=DEFAULT_EDGE_PROF_VOICE, help=f"Edge Professor voice (default: {DEFAULT_EDGE_PROF_VOICE})")
    ap.add_argument("--edge-ta-voice", default=DEFAULT_EDGE_TA_VOICE, help=f"Edge TA voice (default: {DEFAULT_EDGE_TA_VOICE})")
    ap.add_argument("--tts-model", default=DEFAULT_TTS_MODEL, help=f"Gemini TTS model (default: {DEFAULT_TTS_MODEL})")
    ap.add_argument("--text-model", default=DEFAULT_TEXT_MODEL, help=f"Gemini text model (default: {DEFAULT_TEXT_MODEL})")
    ap.add_argument("--slides", default="", help="Comma-separated slide numbers, e.g. '4,5' (empty = all)")
    ap.add_argument("--concurrency", type=int, default=4, help="Parallel workers (default: 4)")
    ap.add_argument("--bitrate", default="96k", help="MP3 bitrate (default: 96k)")
    ap.add_argument("--force", action="store_true", help="Overwrite existing MP3 and rewrite script")
    ap.add_argument("--keep-script", action="store_true", help="Keep existing scripts.json when regenerating MP3")
    args = ap.parse_args()

    api_key = load_api_key()
    html_path = pathlib.Path(args.html)
    out_dir = pathlib.Path(args.out_dir) if args.out_dir else pathlib.Path("Python/audio") / args.chapter
    out_dir.mkdir(parents=True, exist_ok=True)
    map_js_path = pathlib.Path(args.map_js)
    scripts_json_path = out_dir / "scripts.json"

    saved_scripts: dict[str, str] = {}
    if scripts_json_path.exists():
        try:
            saved_scripts = json.loads(scripts_json_path.read_text(encoding="utf-8"))
        except Exception:
            saved_scripts = {}

    selected: set[int] | None = None
    if args.slides.strip():
        selected = {int(x.strip()) for x in args.slides.split(",") if x.strip()}

    raw_html = html_path.read_text(encoding="utf-8")
    tm = re.search(r"<title>(.*?)</title>", raw_html, flags=re.S)
    chapter_label = html.unescape(tm.group(1)).split("|")[0].strip() if tm else args.chapter

    all_slides = parse_html_slides(html_path)
    total_slides = max((s["slide_no"] for s in all_slides), default=len(all_slides))
    targets = [s for s in all_slides if selected is None or s["slide_no"] in selected]
    ta_cnt = sum(1 for s in targets if s["role"] == "ta")
    eff_prof = args.edge_prof_voice if args.tts_engine == "edge" else args.prof_voice
    eff_ta = args.edge_ta_voice if args.tts_engine == "edge" else args.ta_voice
    print(
        f"[{args.chapter}] {chapter_label} | engine={args.tts_engine} | targeting {len(targets)} slide(s) "
        f"(prof={len(targets)-ta_cnt}:{eff_prof}, ta={ta_cnt}:{eff_ta})",
        flush=True,
    )

    map_updates: dict[str, str] = {}
    tasks = []
    for s in targets:
        sno = s["slide_no"]
        key = f"{args.chapter}_p{sno:02d}"
        fname = f"p{sno:02d}.mp3"
        mp3_path = out_dir / fname
        rel_audio = f"{args.chapter}/{fname}"
        if mp3_path.exists() and mp3_path.stat().st_size > 1000 and not args.force:
            dur = probe_mp3_duration(mp3_path)
            map_updates[key] = rel_audio
            print(f"  [skip] {rel_audio} ({s['role']}, {dur:.1f}s)", flush=True)
        else:
            tasks.append((s, key, rel_audio, mp3_path))

    if tasks:
        def worker(item):
            s, key, rel_audio, mp3_path = item
            sid = str(s["slide_no"])
            is_ta = s["role"] == "ta"
            voice = args.ta_voice if is_ta else args.prof_voice
            director = TTS_DIRECTOR_TA_EN if is_ta else TTS_DIRECTOR_PROF_EN
            if sid in saved_scripts and (args.keep_script or not args.force):
                spoken = saved_scripts[sid]
            else:
                spoken = generate_lecture_script(api_key, chapter_label, s, total_slides, args.text_model)
            if args.tts_engine == "edge":
                edge_voice = args.edge_ta_voice if is_ta else args.edge_prof_voice
                dur = synthesize_edge_tts(spoken, edge_voice, mp3_path, args.bitrate)
                return sid, key, rel_audio, s["role"], edge_voice, dur, spoken, mp3_path.stat().st_size
            dur = synthesize_gemini_tts(api_key, spoken, voice, director, args.tts_model, mp3_path, args.bitrate)
            return sid, key, rel_audio, s["role"], voice, dur, spoken, mp3_path.stat().st_size

        try:
            with concurrent.futures.ThreadPoolExecutor(max_workers=args.concurrency) as ex:
                futs = [ex.submit(worker, it) for it in tasks]
                done = 0
                for fut in concurrent.futures.as_completed(futs):
                    sid, key, rel_audio, role, voice, dur, spoken, sz = fut.result()
                    done += 1
                    saved_scripts[sid] = spoken
                    map_updates[key] = rel_audio
                    print(
                        f"  [{done:>2}/{len(tasks)}] {rel_audio} ({role:<4}/{voice:<7}) {dur:>5.1f}s {sz/1024:>5.1f}KB | {spoken[:46]}...",
                        flush=True,
                    )
                    if done % 3 == 0:
                        scripts_json_path.write_text(
                            json.dumps({k: saved_scripts[k] for k in sorted(saved_scripts.keys(), key=int)}, ensure_ascii=False, indent=2),
                            encoding="utf-8",
                        )
                        update_py_audio_map(map_js_path, map_updates)
        finally:
            if saved_scripts:
                scripts_json_path.write_text(
                    json.dumps({k: saved_scripts[k] for k in sorted(saved_scripts.keys(), key=int)}, ensure_ascii=False, indent=2),
                    encoding="utf-8",
                )
            if map_updates:
                update_py_audio_map(map_js_path, map_updates)

    if map_updates:
        update_py_audio_map(map_js_path, map_updates)
    print(f"[{args.chapter}] Done! Updated {map_js_path} & {scripts_json_path}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
