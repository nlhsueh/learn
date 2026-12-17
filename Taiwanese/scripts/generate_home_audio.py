#!/usr/bin/env python3
"""Generate Mandarin (edge-tts zh-TW) + MOE/Gemini Taiwanese audio for Unit 03 (Home Items)."""
from __future__ import annotations

import asyncio
import base64
import json
import os
import pathlib
import re
import subprocess
import time
import urllib.parse
import urllib.request
import wave

import edge_tts

OUT_DIR = pathlib.Path(__file__).resolve().parent.parent / "audio" / "home"
OUT_DIR.mkdir(parents=True, exist_ok=True)

ZH_VOICE = "zh-TW-HsiaoChenNeural"
TW_TTS_MODEL = "gemini-3.1-flash-tts-preview"
TW_TTS_VOICE = "Aoede"

HOME_ITEMS = [
    ("tv", "電視", "全家一起看電視，笑得好開心。", "電視", "tiān-sī", "規家伙仔做伙看電視，笑甲足歡喜。", "Kui-ke-hué-á tsò-hué khuànn tiān-sī, tshiò kah tsiok huann-hí."),
    ("phone", "手機", "用手機跟家人視訊，心裡好溫暖。", "手機仔", "tshiú-ki-á", "用手機仔參家人講話，心內足溫暖。", "Iōng tshiú-ki-á tsham ke-lâng kóng-uē, sim-lāi tsiok un-luán."),
    ("glasses", "眼鏡", "戴上眼鏡看書看報，世界好清楚。", "目鏡", "ba̍k-kiànn", "掛目鏡看冊看報，世界足清楚。", "Kuà ba̍k-kiànn khuànn-tsheh khuànn-pò, sè-kài tsiok tshing-tshó."),
    ("ac", "冷氣", "夏天吹冷氣休息，真是太舒服了。", "冷氣", "líng-khì", "熱天吹冷氣歇睏，實在足四序。", "Jua̍h-thinn tshue líng-khì hioh-khùn, si̍t-tsāi tsiok sù-sī."),
    ("fan", "電風扇", "開著電風扇吹微風，心情真輕鬆。", "電風", "tiān-hong", "開電風吹涼風，心情足輕鬆。", "Khui tiān-hong tshue liâng-hong, sim-tsîng tsiok khin-sang."),
    ("fridge", "冰箱", "打開冰箱滿滿的水果，生活真幸福。", "冰箱", "ping-siunn", "拍開冰箱滿滿的水果，生活足幸福。", "Phah-khui ping-siunn muá-muá ê tsuí-kó, sing-ua̍h tsiok hīng-hok."),
    ("sofa", "沙發", "坐在軟軟的沙發上喝茶，好享受喔。", "沙發", "sa-huat", "坐佇軟軟的沙發頂啉茶，足享受喔。", "Tsē tī nńg-nńg ê sa-huat tíng lim-tê, tsiok hiáng-siū ooh."),
    ("pillow", "枕頭", "抱著乾淨的枕頭睡覺，每天都好眠。", "枕頭", "tsím-thâu", "靠清氣的枕頭睏覺，逐工攏好睏。", "Khò tshing-khì ê tsím-thâu khùn-kàu, ta̍k-kang lóng hó-khùn."),
    ("keys", "鑰匙", "帶好鑰匙出門散步，平安又快樂。", "鎖匙", "só-sî", "紮好鎖匙出門散步，平安閣快樂。", "Tsah hó só-sî tshut-mn̂g sàn-pōo, pîng-an koh khuài-lo̍k."),
    ("umbrella", "雨傘", "撐著漂亮的雨傘出門，下雨天也很開心。", "雨傘", "hōo-suànn", "夯媠媠的雨傘出門，落雨天嘛足歡喜。", "Gia̍h suí-suí ê hōo-suànn tshut-mn̂g, lo̍h-hōo-thinn mā tsiok huann-hí."),
    ("clock", "時鐘", "看著時鐘過著規律的生活，每天都充實。", "時鐘", "sî-tsing", "看時鐘過規律的生活，逐工攏足充實。", "Khuànn sî-tsing kuè kui-lu̍t ê sing-ua̍h, ta̍k-kang lóng tsiok tshiong-si̍t."),
    ("plant", "盆栽", "早上幫盆栽澆水，看到綠葉好有朝氣。", "盆栽", "phûn-tsai", "透早替盆栽沃水，看著青葉足有精神。", "Thàu-tsá thè phûn-tsai ak-tsuí, khuànn-tio̍h tshenn-hio̍h tsiok ū tsing-sîn."),
]


def load_api_key() -> str:
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if key:
        return key
    for candidate in [pathlib.Path(".env"), pathlib.Path("/Users/nick-mini-26/oTeach/.env")]:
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


def fetch_moe_tw(tw_word: str, dst: pathlib.Path) -> bool:
    if dst.exists() and dst.stat().st_size > 1000:
        return True
    try:
        url = "https://sutian.moe.edu.tw/und-hani/tshiau/?lui=tai_su&tsha=" + urllib.parse.quote(tw_word)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            page = r.read().decode("utf-8", errors="ignore")
        m = re.search(r"(/media/senn/mp3/imtong/subak/\d+/\d+\.mp3)", page)
        if not m:
            return False
        raw = dst.with_suffix(".moe_raw.mp3")
        try:
            req2 = urllib.request.Request("https://sutian.moe.edu.tw" + m.group(1), headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req2, timeout=10) as r2:
                raw.write_bytes(r2.read())
            loudnorm_mp3(raw, dst)
            return True
        finally:
            if raw.exists():
                raw.unlink()
    except Exception:
        return False


def gen_tw_gemini(api_key: str, tw_text: str, tailo_text: str, dst: pathlib.Path) -> bool:
    if dst.exists() and dst.stat().st_size > 1000:
        return True
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{TW_TTS_MODEL}:generateContent?key={api_key}"
    prompt = (
        "Speak ONLY the following Taiwanese Hokkien (Southern Min / Taigi, NOT Mandarin) text "
        "in a warm, cheerful, natural conversational Taiwanese voice. "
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
    for slug, zh_word, zh_sent, tw_word, tw_tailo, tw_sent, tw_sent_tailo in HOME_ITEMS:
        w_path = OUT_DIR / f"{slug}_zh_word.mp3"
        s_path = OUT_DIR / f"{slug}_zh_sent.mp3"
        tw_path = OUT_DIR / f"{slug}_tw.mp3"
        ts_path = OUT_DIR / f"{slug}_tw_sent.mp3"
        await gen_zh(zh_word, w_path, rate="-10%")
        await gen_zh(zh_sent, s_path, rate="-8%")
        ok_tw = fetch_moe_tw(tw_word, tw_path)
        src_tw = "MOE" if ok_tw else "GEM"
        if not ok_tw:
            ok_tw = gen_tw_gemini(api_key, tw_word, tw_tailo, tw_path)
        ok_ts = gen_tw_gemini(api_key, tw_sent, tw_sent_tailo, ts_path)
        print(
            f"  {slug:10s} | zh={w_path.stat().st_size//1024:>2}+{s_path.stat().st_size//1024:>2}KB "
            f"| tw_word={src_tw if ok_tw else 'MISS'} "
            f"| tw_sent={'OK' if ok_ts else 'MISS'}",
            flush=True,
        )


if __name__ == "__main__":
    asyncio.run(main())
