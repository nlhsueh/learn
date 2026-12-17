#!/usr/bin/env python3
"""Generate Mandarin (edge-tts zh-TW) + authentic MOE Taiwanese word audio + Gemini TTS Taiwanese sentence audio."""
from __future__ import annotations

import asyncio
import base64
import json
import os
import pathlib
import re
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
import wave

import edge_tts

OUT_DIR = pathlib.Path(__file__).resolve().parent.parent / "audio" / "food"
OUT_DIR.mkdir(parents=True, exist_ok=True)

ZH_VOICE = "zh-TW-HsiaoChenNeural"
TW_TTS_MODEL = "gemini-3.1-flash-tts-preview"
TW_TTS_VOICE = "Aoede"

FOOD_ITEMS = [
    ("rice", "白飯", "這碗白飯很香。", "白飯", "這碗白飯足芳。", "Tsit uánn pe̍h-pn̄g tsiok phang."),
    ("noodles", "麵條", "我今天中午吃湯麵。", "麵", "我今仔日中晝食湯麵。", "Guá kin-á-ji̍t tiong-tàu tsia̍h thng-mī."),
    ("egg", "雞蛋", "早上吃一顆荷包蛋。", "雞卵", "透早食一粒荷包卵。", "Thàu-tsá tsia̍h tsi̍t lia̍p hô-pau-nn̄g."),
    ("vegetables", "青菜", "每天都要多吃青菜。", "青菜", "逐工攏愛加食青菜。", "Ta̍k-kang lóng ài ke tsia̍h tshenn-tshài."),
    ("fish", "魚肉", "這條魚很新鮮。", "魚", "這尾魚足鮮。", "Tsit bué hî tsiok tshinn."),
    ("pork", "豬肉", "這盤滷豬肉很好吃。", "豬肉", "這盤滷豬肉足好食。", "Tsit puânn lóo ti-bah tsiok hó-tsia̍h."),
    ("soup", "熱湯", "天冷喝一碗熱湯。", "湯", "天冷啉一碗燒湯。", "Thinn líng lim tsi̍t uánn sio-thng."),
    ("apple", "蘋果", "這顆紅蘋果很甜。", "蘋果", "這粒紅蘋果足甜。", "Tsit lia̍p âng phōng-kó tsiok tinn."),
    ("banana", "香蕉", "台灣香蕉又香又甜。", "弓蕉", "臺灣弓蕉閣芳閣甜。", "Tâi-uân king-tsio koh phang koh tinn."),
    ("watermelon", "西瓜", "夏天吃西瓜最清涼。", "西瓜", "熱天食西瓜上涼。", "Jua̍h-thinn tsia̍h si-kue siōng liâng."),
    ("tea", "茶", "來泡一壺熱茶喝。", "茶", "來泡一鈷燒茶啉。", "Lâi phàu tsi̍t kóo sio-tê lim."),
    ("water", "開水", "記得每天多喝溫開水。", "白滾水", "會記得逐工加啉燒滾水。", "Ē-kì-tit ta̍k-kang ke lim sio-kún-tsuí."),
]


def load_api_key() -> str:
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if key:
        return key
    for candidate in [
        pathlib.Path(".env"),
        pathlib.Path("/Users/nick-mini-26/oTeach/.env"),
    ]:
        if candidate.is_file():
            for line in candidate.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                if k.strip() == "GEMINI_API_KEY" and v.strip():
                    return v.strip().strip('"').strip("'")
    raise RuntimeError("GEMINI_API_KEY not found")


def loudnorm_mp3(src: pathlib.Path, dst: pathlib.Path) -> None:
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(src),
            "-af", "highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11",
            "-ac", "1", "-ar", "24000", "-b:a", "96k",
            str(dst),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


async def gen_zh(text: str, dst: pathlib.Path, rate: str = "-8%") -> None:
    if dst.exists() and dst.stat().st_size > 1000:
        return
    raw = dst.with_suffix(".raw.mp3")
    try:
        comm = edge_tts.Communicate(text, voice=ZH_VOICE, rate=rate)
        await comm.save(str(raw))
        loudnorm_mp3(raw, dst)
    finally:
        if raw.exists():
            raw.unlink()


def fetch_moe_taiwanese_mp3(tw_word: str, dst: pathlib.Path) -> bool:
    if dst.exists() and dst.stat().st_size > 1000:
        return True
    search_url = "https://sutian.moe.edu.tw/und-hani/tshiau/?lui=tai_su&tsha=" + urllib.parse.quote(tw_word)
    req = urllib.request.Request(search_url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=12) as r:
        page = r.read().decode("utf-8", errors="ignore")
    m = re.search(r"(/media/senn/mp3/imtong/subak/\d+/\d+\.mp3)", page)
    if not m:
        return False
    mp3_url = "https://sutian.moe.edu.tw" + m.group(1)
    raw = dst.with_suffix(".tw_raw.mp3")
    try:
        req2 = urllib.request.Request(mp3_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req2, timeout=12) as r2:
            raw.write_bytes(r2.read())
        loudnorm_mp3(raw, dst)
        return True
    finally:
        if raw.exists():
            raw.unlink()


def gen_tw_sentence_gemini(api_key: str, tw_sent: str, tailo_sent: str, dst: pathlib.Path) -> bool:
    if dst.exists() and dst.stat().st_size > 1000:
        return True
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{TW_TTS_MODEL}:generateContent?key={api_key}"
    prompt = (
        "Speak ONLY the following sentence in authentic, natural, warm everyday Taiwanese Hokkien "
        "(Taiwanese Minnan / Taigi, NOT Mandarin) at a natural conversational pace. "
        "Do NOT read the romanization aloud, use it only as a pronunciation guide.\n"
        f"Pronunciation guide (Tâi-lô): {tailo_sent}\n"
        f'Taiwanese Hokkien sentence to speak: "{tw_sent}"'
    )
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
                "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": TW_TTS_VOICE}}
            },
        },
    }
    data_bytes = json.dumps(payload).encode("utf-8")
    raw_wav = dst.with_suffix(".tw_sent_raw.wav")
    try:
        for attempt in range(1, 4):
            req = urllib.request.Request(
                url, data=data_bytes, headers={"Content-Type": "application/json"}, method="POST"
            )
            try:
                with urllib.request.urlopen(req, timeout=60) as resp:
                    resp_json = json.loads(resp.read().decode("utf-8"))
                parts = resp_json["candidates"][0]["content"]["parts"]
                inline = next((p["inlineData"] for p in parts if "inlineData" in p), None)
                if not inline:
                    raise RuntimeError("No audio inlineData")
                pcm = base64.b64decode(inline["data"])
                with wave.open(str(raw_wav), "wb") as wf:
                    wf.setnchannels(1)
                    wf.setsampwidth(2)
                    wf.setframerate(24000)
                    wf.writeframes(pcm)
                loudnorm_mp3(raw_wav, dst)
                return True
            except Exception as e:
                print(f"  [tw_sent retry {attempt}/3] {dst.name}: {e}", flush=True)
                time.sleep(2 * attempt)
        return False
    finally:
        if raw_wav.exists():
            raw_wav.unlink()


async def main() -> None:
    api_key = load_api_key()
    for slug, zh_word, zh_sent, tw_word, tw_sent, tw_tailo in FOOD_ITEMS:
        w_path = OUT_DIR / f"{slug}_zh_word.mp3"
        s_path = OUT_DIR / f"{slug}_zh_sent.mp3"
        t_path = OUT_DIR / f"{slug}_tw.mp3"
        ts_path = OUT_DIR / f"{slug}_tw_sent.mp3"
        await gen_zh(zh_word, w_path, rate="-10%")
        await gen_zh(zh_sent, s_path, rate="-8%")
        ok_tw = fetch_moe_taiwanese_mp3(tw_word, t_path)
        ok_ts = gen_tw_sentence_gemini(api_key, tw_sent, tw_tailo, ts_path)
        print(
            f"  {slug:11s} | zh={w_path.stat().st_size//1024:>2}+{s_path.stat().st_size//1024:>2}KB "
            f"| tw_word={'OK' if ok_tw else 'MISS'} "
            f"| tw_sent={'OK ' + str(ts_path.stat().st_size//1024) + 'KB' if ok_ts else 'MISS'}",
            flush=True,
        )


if __name__ == "__main__":
    asyncio.run(main())
