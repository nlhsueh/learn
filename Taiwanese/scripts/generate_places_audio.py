#!/usr/bin/env python3
"""Generate Mandarin (edge-tts zh-TW) + MOE/Gemini Taiwanese audio for Unit 04 (Places & Countries)."""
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

OUT_DIR = pathlib.Path(__file__).resolve().parent.parent / "audio" / "places"
OUT_DIR.mkdir(parents=True, exist_ok=True)

ZH_VOICE = "zh-TW-HsiaoChenNeural"
TW_TTS_MODEL = "gemini-3.1-flash-tts-preview"
TW_TTS_VOICE = "Aoede"

PLACE_ITEMS = [
    ("taichung", "台中", "台中天氣溫暖，太陽餅香酥又好吃。", "台中", "Tâi-tiong", "台中天氣足溫暖，太陽餅芳酥閣好食。", "Tâi-tiong thinn-khì tsiok un-luán, thài-iông-piánn phang-soo koh hó-tsia̍h."),
    ("kaohsiung", "高雄", "高雄港灣風景很美，大家熱情又親切。", "高雄", "Ko-hiông", "高雄海港風景足媠，逐家熱情閣親切。", "Ko-hiông hái-káng hong-kíng tsiok suí, ta̍k-ke jia̍t-tsîng koh tshin-tshiat."),
    ("hsinchu", "新竹", "新竹的米粉和貢丸湯，吃了真滿足。", "新竹", "Sin-tik", "新竹的米粉參貢丸湯，食了足滿足。", "Sin-tik ê bí-hún tsham kòng-uân-thng, tsia̍h liáu tsiok buán-tsiok."),
    ("tainan", "台南", "台南古蹟多、美食也多，逛起來好快樂。", "台南", "Tâi-lâm", "台南古蹟濟、好食的嘛濟，踅起來足歡喜。", "Tâi-lâm kóo-tsik tsē, hó-tsia̍h ê mā tsē, se̍h khí-lâi tsiok huann-hí."),
    ("gangshan", "岡山", "去岡山吃一鍋熱騰騰的羊肉爐，身體好暖和。", "岡山", "Kong-san", "去岡山食一鍋燒滾滾的羊肉爐，身軀足溫暖。", "Khì Kong-san tsia̍h tsi̍t ko sio-kún-kún ê iûnn-bah-lôo, sin-khu tsiok un-luán."),
    ("taipei", "台北", "去台北看台北一零一，城市好熱鬧。", "台北", "Tâi-pak", "去台北看台北一零一，城市足鬧熱。", "Khì Tâi-pak khuànn Tâi-pak it-lîng-it, siânn-tshī tsiok lāu-jia̍t."),
    ("hualien", "花蓮", "花蓮好山好水，去走走心情最放鬆。", "花蓮", "Hua-liân", "花蓮好山好水，去行行心情上輕鬆。", "Hua-liân hó-suann hó-tsuí, khì kiânn-kiânn sim-tsîng siōng khin-sang."),
    ("japan", "日本", "春天去日本賞櫻花，風景真是美極了。", "日本", "Ji̍t-pún", "春天去日本看櫻花，風景實在媠甲無話講。", "Tshun-thinn khì Ji̍t-pún khuànn ing-hue, hong-kíng si̍t-tsāi suí kah bô uē kóng."),
    ("korea", "韓國", "去韓國逛街吃美食，每天都玩得好開心。", "韓國", "Hân-kok", "去韓國踅街食好料，逐工攏耍甲足歡喜。", "Khì Hân-kok se̍h-ke tsia̍h hó-liāu, ta̍k-kang lóng sńg kah tsiok huann-hí."),
    ("usa", "美國", "美國有好多壯觀的國家公園，令人大開眼界。", "美國", "Bí-kok", "美國有足濟壯觀的風景，予人足開眼界。", "Bí-kok ū tsiok tsē tsòng-kuan ê hong-kíng, hōo lâng tsiok khui gán-kài."),
    ("france", "法國", "法國的巴黎鐵塔好浪漫，真想去看看。", "法國", "Huat-kok", "法國的巴黎鐵塔足浪漫，真想欲去看看咧。", "Huat-kok ê Pa-lê thih-thah tsiok lōng-bān, tsin siūnn-beh khì khuànn-khuànn leh."),
    ("taiwan", "台灣", "台灣是我們最溫暖的家，處處充滿人情味。", "台灣", "Tâi-uân", "臺灣是咱上溫暖的厝，逐位攏滿滿人情味。", "Tâi-uân sī lán siōng un-luán ê tshù, ta̍k uī lóng muá-muá jîn-tsîng-bī."),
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
    for slug, zh_word, zh_sent, tw_word, tw_tailo, tw_sent, tw_sent_tailo in PLACE_ITEMS:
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
