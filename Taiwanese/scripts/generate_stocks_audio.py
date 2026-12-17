#!/usr/bin/env python3
"""Generate Mandarin (edge-tts zh-TW) + initial Taiwanese (Gemini TTS) audio for Unit 02 (Taiwan Stocks)."""
from __future__ import annotations

import asyncio
import base64
import json
import os
import pathlib
import subprocess
import time
import urllib.request
import wave

import edge_tts

OUT_DIR = pathlib.Path(__file__).resolve().parent.parent / "audio" / "stocks"
OUT_DIR.mkdir(parents=True, exist_ok=True)

ZH_VOICE = "zh-TW-HsiaoChenNeural"
TW_TTS_MODEL = "gemini-3.1-flash-tts-preview"
TW_TTS_VOICE = "Aoede"

STOCK_ITEMS = [
    ("tsmc", "台積電", "台積電是台灣最重要的半導體公司。", "台積電", "Tâi-tsik-tiān", "台積電是臺灣上重要的晶片公司。", "Tâi-tsik-tiān sī Tâi-uân siōng tiōng-iàu ê tsing-phìnn kong-si."),
    ("honhai", "鴻海", "鴻海幫很多大品牌做手機和伺服器。", "鴻海", "Hông-hái", "鴻海替足濟大品牌做手機仔。", "Hông-hái thè tsiok tsē tuā phín-pâi tsò tshiú-ki-á."),
    ("mediatek", "聯發科", "聯發科專門設計手機晶片。", "聯發科", "Liân-huat-kho", "聯發科專門設計手機晶片。", "Liân-huat-kho tsuan-bûn siat-kè tshiú-ki tsing-phìnn."),
    ("cht", "中華電", "很多人存中華電的股票領股息。", "中華電信", "Tiong-huâ-tiān-sìn", "足濟人囥中華電信的股票領股息。", "Tsiok tsē lâng khǹg Tiong-huâ-tiān-sìn ê kóo-phiò niá kóo-sik."),
    ("evergreen", "長榮", "長榮的大貨櫃船跑遍全世界。", "長榮海運", "Tióng-îng hái-ūn", "長榮的大貨櫃船走透全世界。", "Tióng-îng ê tuā huè-kuī-tsûn tsáu-thàu tsuân sè-kài."),
    ("fpc", "台塑", "台塑是台灣老牌的塑膠和石化公司。", "台塑", "Tâi-sok", "台塑是臺灣老字號的塑膠公司。", "Tâi-sok sī Tâi-uân lāu-jī-hō ê sok-ka kong-si."),
    ("csc", "中鋼", "中鋼每年都會送實用的股東會紀念品。", "中鋼", "Tiong-kng", "中鋼逐年攏會送好用的股東紀念品。", "Tiong-kng ta̍k-nî lóng ē sàng hó-iōng ê kóo-tong kì-liām-phín."),
    ("uni", "統一", "我們每天逛的超商和飲料很多是統一的。", "統一", "Thóng-it", "咱逐工去買的飲料足濟是統一的。", "Lán ta̍k-kang khì bé ê ím-liāu tsiok tsē sī Thóng-it ê."),
    ("cathay", "國泰金", "國泰金是台灣很大的銀行和保險公司。", "國泰金", "Kok-thài-kim", "國泰金是臺灣足大間的銀行參保險公司。", "Kok-thài-kim sī Tâi-uân tsiok tuā king ê gîn-hâng tsham pó-hiám kong-si."),
    ("fubon", "富邦金", "富邦金也是大家常聽到的金融股。", "富邦金", "Hù-pang-kim", "富邦金嘛是逐家定定聽著的金融股。", "Hù-pang-kim mā sī ta̍k-ke tiānn-tiānn thiann-tio̍h ê kim-iông-kóo."),
    ("limitup", "漲停", "今天大盤很好，好多股票都漲停了。", "漲停", "tiòng-thîng", "今仔日大盤足好，足濟股票攏漲停矣。", "Kin-á-ji̍t tuā-puânn tsiok hó, tsiok tsē kóo-phiò lóng tiòng-thîng ah."),
    ("dividend", "配息", "長期存好股票，每年都可以安心領配息。", "配息", "phuè-sik", "長期囥好股票，逐年攏會當安心領配息。", "Tn̂g-kî khǹg hó kóo-phiò, ta̍k-nî lóng ē-tàng an-sim niá phuè-sik."),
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


def gen_tw_gemini(api_key: str, tw_text: str, tailo_text: str, dst: pathlib.Path) -> bool:
    if dst.exists() and dst.stat().st_size > 1000:
        return True
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{TW_TTS_MODEL}:generateContent?key={api_key}"
    prompt = (
        "Speak ONLY the following Taiwanese Hokkien (Southern Min / Taigi, NOT Mandarin) text "
        "in a warm, natural conversational Taiwanese voice. "
        "Do NOT read the romanization aloud, use it only as a pronunciation guide.\n"
        f"Pronunciation guide (Tâi-lô): {tailo_text}\n"
        f'Taiwanese Hokkien text to speak: "{tw_text}"'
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
    raw_wav = dst.with_suffix(".tw_raw.wav")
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
                print(f"  [tw retry {attempt}/3] {dst.name}: {e}", flush=True)
                time.sleep(2 * attempt)
        return False
    finally:
        if raw_wav.exists():
            raw_wav.unlink()


async def main() -> None:
    api_key = load_api_key()
    for slug, zh_word, zh_sent, tw_word, tw_tailo, tw_sent, tw_sent_tailo in STOCK_ITEMS:
        w_path = OUT_DIR / f"{slug}_zh_word.mp3"
        s_path = OUT_DIR / f"{slug}_zh_sent.mp3"
        tw_path = OUT_DIR / f"{slug}_tw.mp3"
        ts_path = OUT_DIR / f"{slug}_tw_sent.mp3"
        await gen_zh(zh_word, w_path, rate="-10%")
        await gen_zh(zh_sent, s_path, rate="-8%")
        ok_tw = gen_tw_gemini(api_key, tw_word, tw_tailo, tw_path)
        ok_ts = gen_tw_gemini(api_key, tw_sent, tw_sent_tailo, ts_path)
        print(
            f"  {slug:11s} | zh={w_path.stat().st_size//1024:>2}+{s_path.stat().st_size//1024:>2}KB "
            f"| tw_word={'OK' if ok_tw else 'MISS'} "
            f"| tw_sent={'OK' if ok_ts else 'MISS'}",
            flush=True,
        )


if __name__ == "__main__":
    asyncio.run(main())
