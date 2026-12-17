#!/usr/bin/env python3
"""Fetch authentic Wikimedia Commons/Wikipedia photos + generate Mandarin/Taiwanese audio for Units 05 (Jobs) & 06 (Seafood)."""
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

ROOT = pathlib.Path(__file__).resolve().parent.parent
ZH_VOICE = "zh-TW-HsiaoChenNeural"
TW_TTS_MODEL = "gemini-3.1-flash-tts-preview"
TW_TTS_VOICE = "Aoede"

JOBS_ITEMS = [
    ("doctor", "醫生", "醫生親切又細心，照顧大家的健康。", "醫生", "i-sing", "醫生親切閣細膩，照顧逐家的健康。", "I-sing tshin-tshiat koh sè-jī, tsiàu-kòo ta̍k-ke ê kiān-khong.", "smiling doctor stethoscope hospital"),
    ("nurse", "護士", "護士小姐溫柔有耐心，讓人好安心。", "護士", "hōo-sū", "護士小姐溫柔有耐心，予人足安心。", "Hōo-sū sió-tsiá un-jiû ū nāi-sim, hōo lâng tsiok an-sim.", "friendly nurse hospital smiling"),
    ("teacher", "老師", "老師用心教學生，是最令人敬佩的工作。", "老師", "lāu-su", "老師用心教學生，是上予人敬佩的頭路。", "Lāu-su iōng-sim kà ha̍k-sing, sī siōng hōo lâng kìng-puē ê thâu-lōo.", "teacher classroom students teaching"),
    ("police", "警察", "警察每天保護大家，讓社會平平安安。", "警察", "kíng-tshat", "警察逐工保護逐家，予社會平平安安。", "Kíng-tshat ta̍k-kang pó-hōo ta̍k-ke, hōo siā-huē pîng-pîng-an-an.", "Taiwan police officer uniform"),
    ("chef", "廚師", "廚師手藝真好，煮出來的菜色香味俱全。", "總舖師", "tsóng-phòo-sai", "總舖師手藝足好，煮出來的菜芳閣好食。", "Tsóng-phòo-sai tshiú-gē tsiok hó, tsú tshut-lâi ê tshài phang koh hó-tsia̍h.", "chef cooking kitchen wok smiling"),
    ("driver", "司機", "公車司機穩穩開車，平安送大家回家。", "運將", "ùn-tsiàng", "公車運將穩穩駛車，平安送逐家轉去厝。", "Kong-tshia ùn-tsiàng ún-ún sái-tshia, pîng-an sàng ta̍k-ke tńg-khì tshù.", "bus driver steering wheel"),
    ("farmer", "農夫", "農夫辛苦種出香甜的稻米和蔬果，真感謝。", "作穡人", "tsoh-sit-lâng", "作穡人辛苦種出芳甜的米參菜，足感謝。", "Tsoh-sit-lâng sin-khóo tsìng tshut phang-tinn ê bí tsham tshài, tsiok kám-siā.", "Taiwan rice farmer field harvest"),
    ("postman", "郵差", "郵差風雨無阻送信來，帶來家人的好消息。", "郵差", "iû-tshe", "郵差風雨無阻送信來，帶來家人的好消息。", "Iû-tshe hong-ú bû-tsóo sàng-sìn lâi, tuà-lâi ke-lâng ê hó siau-sit.", "Chunghwa Post postman Taiwan"),
    ("barber", "理髮師", "理髮師幫我剪了清爽的新髮型，看起來好年輕。", "剃頭師傅", "thì-thâu sai-hū", "剃頭師傅替我剪清爽的新頭毛，看起來足少年。", "Thì-thâu sai-hū thè guá tsián tshing-sóng ê sin thâu-mn̂g, khuànn khí-lâi tsiok siàu-liân.", "hairdresser barber cutting hair salon"),
    ("firefighter", "消防員", "消防員勇敢又熱心，總是第一時間幫忙救難。", "消防員", "siau-hông-uân", "消防員勇敢閣熱心，攏第一時間來鬥相共。", "Siau-hông-uân ióng-kám koh jia̍t-sim, lóng tē-it sî-kan lâi tàu-sann-kāng.", "firefighter truck rescue uniform"),
    ("boss", "老闆", "市場的老闆總是笑臉迎人，做生意很實在。", "頭家", "thâu-ke", "菜市的頭家攏笑咪咪，做生理足實在。", "Tshài-tshī ê thâu-ke lóng tshiò-bi-bi, tsò-sing-lí tsiok si̍t-tsāi.", "Taiwan fruit market vendor smiling"),
    ("engineer", "工程師", "工程師設計好用的科技產品，讓生活越來越方便。", "工程師", "kang-tîng-su", "工程師設計好用的科技，予生活愈來愈方便。", "Kang-tîng-su siat-kè hó-iōng ê kho-ki, hōo sing-ua̍h jú-lâi-jú hong-piān.", "software engineer working laptop office"),
]

SEAFOOD_ITEMS = [
    ("shrimp", "蝦子", "川燙白蝦鮮甜又彈牙，大家都愛吃。", "蝦仔", "hê-á", "煠白蝦仔鮮甜閣脆口，逐家攏愛食。", "Sa̍h pe̍h-hê-á tshinn-tinn koh tshè-kháu, ta̍k-ke lóng ài tsia̍h.", "boiled cooked shrimp plate seafood"),
    ("crab", "螃蟹", "秋天的螃蟹肥美鮮甜，吃起來真享受。", "紅蟳", "âng-tsîm", "秋天的紅蟳肥美鮮甜，食起來足享受。", "Tshiu-thinn ê âng-tsîm puî-bí tshinn-tinn, tsia̍h khí-lâi tsiok hiáng-siū.", "steamed crab seafood dish"),
    ("clam", "蛤蜊", "薑絲蛤蜊湯清甜好喝，暖胃又舒服。", "蜊仔", "lâ-á", "薑絲蜊仔湯清甜好啉，暖胃閣四序。", "Kiunn-si lâ-á thng tshing-tinn hó-lim, luán-uī koh sù-sī.", "clam soup ginger Asian dish"),
    ("oyster", "蚵仔", "台灣夜市熱騰騰的蚵仔煎，真是人間美味。", "蚵仔", "ô-á", "臺灣夜市燒滾滾的蚵仔煎，實在足好食。", "Tâi-uân iā-tshī sio-kún-kún ê ô-á-tsian, si̍t-tsāi tsiok hó-tsia̍h.", "Taiwanese oyster omelette"),
    ("squid", "透抽", "新鮮透抽清脆爽口，簡單川燙就很好吃。", "透抽", "thàu-thiu", "新鮮透抽脆口閣鮮甜，簡單煠就足好食。", "Sin-sian thàu-thiu tshè-kháu koh tshinn-tinn, kán-tan sa̍h tiō tsiok hó-tsia̍h.", "cooked squid calamari Asian seafood"),
    ("salmon", "鮭魚", "香煎鮭魚營養又豐富，對身體很好喔。", "鮭魚", "kui-hî", "芳煎鮭魚營養閣豐富，對身軀足好喔。", "Phang-tsian kui-hî îng-ióng koh hong-hù, tuì sin-khu tsiok hó ooh.", "pan seared salmon fillet plate"),
    ("milkfish", "虱目魚", "台南的虱目魚肚粥鮮美暖心，百吃不膩。", "虱目魚", "sat-ba̍k-hî", "台南的虱目魚肚糜鮮美暖心，食袂厭。", "Tâi-lâm ê sat-ba̍k-hî-tōo muê tshinn-bí luán-sim, tsia̍h bē ià.", "milkfish Taiwan congee soup"),
    ("tilapia", "吳郭魚", "紅燒吳郭魚肉質鮮嫩，配白飯可以吃兩碗。", "吳郭魚", "gôo-kueh-hî", "紅燒吳郭魚肉足幼，配白飯會當食兩碗。", "Âng-sio gôo-kueh-hî bah tsiok iù, phuè pe̍h-pn̄g ē-tàng tsia̍h nn̄g uánn.", "braised whole tilapia fish dish"),
    ("scallop", "干貝", "香煎大干貝鮮甜多汁，過年圍爐最受歡迎。", "干貝", "kan-puè", "芳煎大干貝鮮甜多汁，過年圍爐上受歡迎。", "Phang-tsian tuā kan-puè tshinn-tinn to-tsiap, kuè-nî uî-lôo siōng siū huan-gîng.", "seared scallops dish plate"),
    ("lobster", "龍蝦", "辦桌端出大龍蝦，全家看了都開心歡呼。", "龍蝦", "lîng-hê", "辦桌端出大龍蝦，規家伙仔看了攏足歡喜。", "Pān-toh tuan tshut tuā lîng-hê, kui-ke-hué-á khuànn liáu lóng tsiok huann-hí.", "cooked red lobster seafood platter"),
    ("eel", "鰻魚", "烤得金黃香嫩的鰻魚飯，吃了元氣滿滿。", "鰻魚", "muâ-hî", "烘甲金黃芳幼的鰻魚飯，食了元氣滿滿。", "Hang kah kim-n̂g phang-iù ê muâ-hî pn̄g, tsia̍h liáu guân-khì muá-muá.", "unagi grilled eel rice bowl"),
    ("kelp", "海帶", "海帶排骨湯清爽營養，每天喝都很健康。", "海帶", "hái-tuà", "海帶排骨湯清爽營養，逐工啉攏足健康。", "Hái-tuà pâi-kut thng tshing-sóng îng-ióng, ta̍k-kang lim lóng tsiok kiān-khong.", "kelp seaweed soup Asian"),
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


def fetch_commons_photo(dst: pathlib.Path, query: str) -> bool:
    if dst.exists() and dst.stat().st_size > 15000:
        return True
    dst.parent.mkdir(parents=True, exist_ok=True)
    api = (
        "https://commons.wikimedia.org/w/api.php?action=query&generator=search"
        "&gsrnamespace=6&gsrlimit=12&prop=imageinfo&iiprop=url|mime|size&iiurlwidth=960"
        "&format=json&gsrsearch=" + urllib.parse.quote(query)
    )
    try:
        req = urllib.request.Request(api, headers={"User-Agent": "oLearnBot/1.0 (https://github.com/nlhsueh/learn)"})
        with urllib.request.urlopen(req, timeout=15) as r:
            data = json.loads(r.read().decode("utf-8"))
        pages = sorted((data.get("query") or {}).get("pages", {}).values(), key=lambda p: p.get("index", 999))
        for p in pages:
            ii = (p.get("imageinfo") or [{}])[0]
            url = ii.get("thumburl") or ii.get("url")
            if not url or "jpeg" not in ii.get("mime", "") or ii.get("width", 0) < 500 or ii.get("height", 0) < 350:
                continue
            try:
                req2 = urllib.request.Request(url, headers={"User-Agent": "oLearnBot/1.0 (https://github.com/nlhsueh/learn)"})
                with urllib.request.urlopen(req2, timeout=20) as r2:
                    raw = r2.read()
                if len(raw) > 20000:
                    dst.write_bytes(raw)
                    return True
            except Exception:
                continue
    except Exception:
        pass
    return False


def loudnorm_mp3(src: pathlib.Path, dst: pathlib.Path) -> None:
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(src),
            "-af", "highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11",
            "-ac", "1", "-ar", "24000", "-b:a", "96k",
            str(dst),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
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
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": TW_TTS_VOICE}}},
        },
    }
    data_bytes = json.dumps(payload).encode("utf-8")
    raw_wav = dst.with_suffix(".tw_raw.wav")
    try:
        for attempt in range(1, 4):
            req = urllib.request.Request(url, data=data_bytes, headers={"Content-Type": "application/json"}, method="POST")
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


async def run_unit(unit: str, items: list, api_key: str) -> None:
    aud_dir = ROOT / "audio" / unit
    img_dir = ROOT / "images" / unit
    aud_dir.mkdir(parents=True, exist_ok=True)
    img_dir.mkdir(parents=True, exist_ok=True)
    print(f"=== Unit: {unit} ({len(items)} items) ===", flush=True)
    for slug, zh_word, zh_sent, tw_word, tw_tailo, tw_sent, tw_sent_tailo, img_q in items:
        ok_img = fetch_commons_photo(img_dir / f"{slug}.jpg", img_q)
        w_path = aud_dir / f"{slug}_zh_word.mp3"
        s_path = aud_dir / f"{slug}_zh_sent.mp3"
        tw_path = aud_dir / f"{slug}_tw.mp3"
        ts_path = aud_dir / f"{slug}_tw_sent.mp3"
        await gen_zh(zh_word, w_path, rate="-10%")
        await gen_zh(zh_sent, s_path, rate="-8%")
        ok_tw = fetch_moe_tw(tw_word, tw_path)
        src_tw = "MOE" if ok_tw else "GEM"
        if not ok_tw:
            ok_tw = gen_tw_gemini(api_key, tw_word, tw_tailo, tw_path)
        ok_ts = gen_tw_gemini(api_key, tw_sent, tw_sent_tailo, ts_path)
        print(
            f"  {unit}/{slug:11s} | img={'OK' if ok_img else 'MISS'} | zh=OK | tw={src_tw if ok_tw else 'MISS'}+{'OK' if ok_ts else 'MISS'}",
            flush=True,
        )


async def main() -> None:
    api_key = load_api_key()
    await run_unit("jobs", JOBS_ITEMS, api_key)
    await run_unit("seafood", SEAFOOD_ITEMS, api_key)


if __name__ == "__main__":
    asyncio.run(main())
