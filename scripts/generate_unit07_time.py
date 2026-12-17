#!/usr/bin/env python3
"""
Generate Unit 07 (日常時間用語 / Time Expressions) simultaneously for:
  1. Taiwanese/Slide/tw07_time.html + Taiwanese/audio/time/*.mp3 (Mandarin + MOE/Gemini Taiwanese)
  2. Japanese/Slide/jp_card_07_time.html + Japanese/audio/cards/time/*.mp3 (NanamiNeural)
  3. Korean/Slide/kr_card_07_time.html + Korean/audio/cards/time/*.mp3 (SunHiNeural)
Reusing the 12 shared high-resolution photos in Taiwanese/images/time/{slug}.jpg.
"""
from __future__ import annotations

import asyncio
import base64
import json
import os
import re
import subprocess
import time
import urllib.parse
import urllib.request
import wave
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
ZH_VOICE = "zh-TW-HsiaoChenNeural"
JP_VOICE = "ja-JP-NanamiNeural"
KR_VOICE = "ko-KR-SunHiNeural"
TW_TTS_MODEL = "gemini-3.1-flash-tts-preview"
TW_TTS_VOICE = "Aoede"

TIME_ITEMS = [
    {
        "slug": "today",
        "zhWord": "今天",
        "zhuyin": "ㄐㄧㄣ ㄊㄧㄢ",
        "zhSent": "今天天氣真好，心情很愉快。",
        "twWord": "今仔日",
        "tailo": "kin-á-ji̍t",
        "twSent": "今仔日天氣足好，心情足輕鬆。",
        "twSentTailo": "Kin-á-ji̍t thinn-khì tsiok hó, sim-tsîng tsiok khin-sang.",
        "jp": ("今日", "きょう", "kyou", "今日はとてもいい天気で気持ちがいいです。", "きょうはとてもいいてんきできもちがいいです。", "Kyou wa totemo ii tenki de kimochi ga ii desu."),
        "kr": ("오늘", "oneul", "오늘은 날씨가 정말 좋아서 기분이 좋아요.", "Oneureun nalssiga jeongmal joaseo gibuni joayo."),
    },
    {
        "slug": "tomorrow",
        "zhWord": "明天",
        "zhuyin": "ㄇㄧㄥˊ ㄊㄧㄢ",
        "zhSent": "明天我們一起去公園散步吧。",
        "twWord": "明仔載",
        "tailo": "bîn-á-tsài",
        "twSent": "明仔載咱做伙去公園散步喔。",
        "twSentTailo": "Bîn-á-tsài lán tsò-hué khì kong-hn̂g sàn-pōo ooh.",
        "jp": ("明日", "あした", "ashita", "明日は一緒に公園へ散歩に行きましょう。", "あしたはいっしょにこうえんへさんぽにいきましょう。", "Ashita wa issho ni kouen e sanpo ni ikimashou."),
        "kr": ("내일", "naeil", "내일 같이 공원에 산책하러 가요.", "Naeil gachi gongwone sanchaekhareo gayo."),
    },
    {
        "slug": "yesterday",
        "zhWord": "昨天",
        "zhuyin": "ㄗㄨㄛˊ ㄊㄧㄢ",
        "zhSent": "昨天我和好朋友喝茶聊天很開心。",
        "twWord": "昨昏",
        "tailo": "tsa-hng",
        "twSent": "昨昏我參好朋友啉茶開講足歡喜。",
        "twSentTailo": "Tsa-hng guá tsham hó-pîng-iú lim-tê khai-káng tsiok huann-hí.",
        "jp": ("昨日", "きのう", "kinou", "昨日、友達とお茶を飲んで楽しく話しました。", "きのう、ともだちとおちゃをのんでたのしくはなしました。", "Kinou, tomodachi to ocha o nonde tanoshiku hanashimashita."),
        "kr": ("어제", "eoje", "어제 친구와 차를 마시며 즐겁게 이야기했어요.", "Eoje chinguwa chareul masimyeo jeulgeopge iyagihaesseoyo."),
    },
    {
        "slug": "morning",
        "zhWord": "早上",
        "zhuyin": "ㄗㄠˇ ㄕㄤˋ",
        "zhSent": "早上吃頓營養的早餐最有精神。",
        "twWord": "透早",
        "tailo": "thàu-tsá",
        "twSent": "透早食一頓營養的早頓上好精神。",
        "twSentTailo": "Thàu-tsá tsia̍h tsi̍t tǹg îng-ióng ê tsá-tǹg siōng hó tsing-sîn.",
        "jp": ("朝", "あさ", "asa", "朝に美味しい朝ごはんを食べると元気が出ます。", "あさにおいしいあさごはんをたべるとげんきがでます。", "Asa ni oishii asagohan o taberu to genki ga demasu."),
        "kr": ("아침", "achim", "아침에 맛있는 아침밥을 먹으면 힘이 나요.", "Achime masinneun achimbabeul meogeumyeon himi nayo."),
    },
    {
        "slug": "noon",
        "zhWord": "中午",
        "zhuyin": "ㄓㄨㄥ ㄨˇ",
        "zhSent": "中午陽光暖洋洋的，吃飽真滿足。",
        "twWord": "中晝",
        "tailo": "tiong-tàu",
        "twSent": "中晝日頭燒暖暖，食飽足滿足。",
        "twSentTailo": "Tiong-tàu ji̍t-thâu sio-luán-luán, tsia̍h-pá tsiok buán-tsiok.",
        "jp": ("昼", "ひる", "hiru", "お昼は太陽が暖かくて、お弁当が美味しいです。", "おひるはたいようがあたたかくて、おべんとうがおいしいです。", "Ohiru wa taiyou ga atatakakute, obentou ga oishii desu."),
        "kr": ("점심", "jeomsim", "점심에 따뜻한 햇살 아래서 맛있게 먹어요.", "Jeomsime ttatteuthan haessal araeseo masitge meogeoyo."),
    },
    {
        "slug": "evening",
        "zhWord": "晚上",
        "zhuyin": "ㄨㄢˇ ㄕㄤˋ",
        "zhSent": "晚上全家團圓聊天最幸福。",
        "twWord": "暗時",
        "tailo": "àm-sî",
        "twSent": "暗時規家伙仔做伙開講上幸福。",
        "twSentTailo": "Àm-sî kui-ke-hué-á tsò-hué khai-káng siōng hīng-hok.",
        "jp": ("夜", "よる", "yoru", "夜は家族みんなでゆっくり過ごせて幸せです。", "よるはかぞくみんなでゆっくりすごせてしあわせです。", "Yoru wa kazoku minna de yukkuri sugosete shiawase desu."),
        "kr": ("저녁", "jeonyeok", "저녁에 가족들과 함께 보내는 시간이 행복해요.", "Jeonyeoge gajokdeulgwa hamkke bonaeneun sigani haengbokhaeyo."),
    },
    {
        "slug": "week",
        "zhWord": "星期",
        "zhuyin": "ㄒㄧㄥ ㄑㄧˊ",
        "zhSent": "一個星期有七天，天天都平安。",
        "twWord": "禮拜",
        "tailo": "lé-pài",
        "twSent": "一個禮拜有七工，工工攏平安。",
        "twSentTailo": "Tsi̍t ê lé-pài ū tshit kang, kang-kang lóng pîng-an.",
        "jp": ("一週間", "いっしゅうかん", "isshuukan", "一週間は七日あって、毎日が楽しいです。", "いっしゅうかんはなのかあって、まいにちがたのしいです。", "Isshuukan wa nanoka atte, mainichi ga tanoshii desu."),
        "kr": ("일주일", "iljuil", "일주일은 칠 일이고 매일매일이 즐거워요.", "Iljuireun chiririgo maeilmaeiri jeulgeowoyo."),
    },
    {
        "slug": "weekend",
        "zhWord": "週末",
        "zhuyin": "ㄓㄡ ㄇㄛˋ",
        "zhSent": "週末和家人去郊外踏青真快樂。",
        "twWord": "週末",
        "tailo": "tsiu-bua̍t",
        "twSent": "週末參家伙仔去郊外𨑨迌足歡喜。",
        "twSentTailo": "Tsiu-bua̍t tsham ke-hué-á khì kau-guā tshit-thô tsiok huann-hí.",
        "jp": ("週末", "しゅうまつ", "shuumatsu", "週末に家族とピクニックをしてとても楽しいです。", "しゅうまつにかぞくとぴくにっくをしてとてもたのしいです。", "Shuumatsu ni kazoku to pikunikku o shite totemo tanoshii desu."),
        "kr": ("주말", "jumal", "주말에 가족과 공원에서 소풍하면 정말 좋아요.", "Jumare gajokgwa gongwoneseo sopunghamyeon jeongmal joayo."),
    },
    {
        "slug": "month",
        "zhWord": "一個月",
        "zhuyin": "ㄧˊ ㄍㄜ˙ ㄩㄝˋ",
        "zhSent": "一個月過得很快，月亮又圓了。",
        "twWord": "一個月",
        "tailo": "tsi̍t kò gue̍h",
        "twSent": "一個月過甲足緊，月娘閣圓矣。",
        "twSentTailo": "Tsi̍t kò gue̍h kuè kah tsiok kín, gue̍h-niû koh înn ah.",
        "jp": ("一か月", "いっかげつ", "ikkagetsu", "一か月はあっという間で、満月がとても綺麗です。", "いっかげつはあっというまで、まんげつがとてもきれいです。", "Ikkagetsu wa atto iu ma de, mangetsu ga totemo kirei desu."),
        "kr": ("한 달", "han dal", "한 달이 금방 지나가고 보름달이 아주 밝아요.", "Han dari geumbang jinagago boreumdari aju balgayo."),
    },
    {
        "slug": "year",
        "zhWord": "一年",
        "zhuyin": "ㄧˋ ㄋㄧㄢˊ",
        "zhSent": "祝大家新的一年健康又平安。",
        "twWord": "一年",
        "tailo": "tsi̍t nî",
        "twSent": "祝福逐家新的一年健康閣平安。",
        "twSentTailo": "Tsiok-hok ta̍k-ke sin ê tsi̍t nî kiān-khong koh pîng-an.",
        "jp": ("一年", "いちねん", "ichinen", "新しい一年が健康で幸せでありますように。", "あたらしいいちねんがけんこうでしあわせでありますように。", "Atarashii ichinen ga kenkou de shiawase de arimasu you ni."),
        "kr": ("일 년", "il nyeon", "새로운 일 년 내내 건강하고 행복하세요.", "Saeroun il nyeon naenae geonganghago haengbokhaseyo."),
    },
    {
        "slug": "now",
        "zhWord": "現在",
        "zhuyin": "ㄒㄧㄢˋ ㄗㄞˋ",
        "zhSent": "把握現在，每一刻都很珍貴。",
        "twWord": "這馬",
        "tailo": "tsit-má",
        "twSent": "把握這馬，每一分鐘攏足寶貴。",
        "twSentTailo": "Pá-ak tsit-má, muí tsi̍t hun-tsing lóng tsiok pó-kuì.",
        "jp": ("今", "いま", "ima", "今の時間を大切にすると毎日が輝きます。", "いまのじかんをたいせつにするとまいにちがかがやきます。", "Ima no jikan o taisetsu ni suru to mainichi ga kagayakimasu."),
        "kr": ("지금", "jigeum", "지금 이 순간이 정말 소중하고 감사해요.", "Jigeum i sungani jeongmal sojunghago gamsahaeyo."),
    },
    {
        "slug": "everyday",
        "zhWord": "每天",
        "zhuyin": "ㄇㄟˇ ㄊㄧㄢ",
        "zhSent": "每天早起散步，身體越來越硬朗。",
        "twWord": "逐工",
        "tailo": "ta̍k-kang",
        "twSent": "逐工早起散步，身軀愈來愈勇健。",
        "twSentTailo": "Ta̍k-kang tsá-khí sàn-pōo, sin-khu jú-lâi-jú ióng-kiānn.",
        "jp": ("毎日", "まいにち", "mainichi", "毎日朝の散歩をすると体がとても元気になります。", "まいにちあさのさんぽをするとからだがとてもげんきになります。", "Mainichi asa no sanpo o suru to karada ga totemo genki ni narimasu."),
        "kr": ("매일", "maeil", "매일 아침 산책하면 몸이 점점 건강해져요.", "Maeil achim sanchaekhamyeon momi jeomjeom geonganghaejyeoyo."),
    },
]


def load_api_key() -> str:
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if key:
        return key
    for candidate in [Path(".env"), Path("/Users/nick-mini-26/oTeach/.env")]:
        if candidate.is_file():
            for line in candidate.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                if k.strip() == "GEMINI_API_KEY" and v.strip():
                    return v.strip().strip('"').strip("'")
    return ""


def fetch_moe_tw_word(tw_word: str, dst_mp3: Path) -> bool:
    """Try downloading authentic human Taiwanese pronunciation from MOE sutian."""
    if dst_mp3.exists() and dst_mp3.stat().st_size > 2000:
        return True
    try:
        q = urllib.parse.quote(tw_word)
        url = f"https://sutian.moe.edu.tw/zh-hant/tshiau/?lui=tai_su&tsha={q}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        html = urllib.request.urlopen(req, timeout=10).read().decode("utf-8", errors="ignore")
        m = re.search(r'https://sutian\.moe\.edu\.tw/media/senn/mp3/imtong/subak/\d+/\d+\.mp3', html)
        if not m:
            m = re.search(r'/media/senn/mp3/imtong/subak/\d+/\d+\.mp3', html)
        if not m:
            return False
        mp3_url = m.group(0)
        if mp3_url.startswith("/"):
            mp3_url = "https://sutian.moe.edu.tw" + mp3_url
        data = urllib.request.urlopen(urllib.request.Request(mp3_url, headers={"User-Agent": "Mozilla/5.0"}), timeout=10).read()
        if len(data) > 2000:
            dst_mp3.parent.mkdir(parents=True, exist_ok=True)
            dst_mp3.write_bytes(data)
            return True
    except Exception:
        return False
    return False


def synth_gemini_tw(api_key: str, text: str, tailo: str, dst_mp3: Path) -> bool:
    if dst_mp3.exists() and dst_mp3.stat().st_size > 2000:
        return True
    if not api_key:
        return False
    prompt = (
        "Please speak the following Taiwanese Hokkien (台語 / 閩南語) naturally and warmly "
        "in a clear Taiwan local accent, without reading any punctuation or explanation:\n"
        f"漢字: {text}\n台羅拼音參考: {tailo}"
    )
    payload = json.dumps({
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
                "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": TW_TTS_VOICE}}
            },
        },
    }).encode("utf-8")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{TW_TTS_MODEL}:generateContent?key={api_key}"
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
            resp = json.loads(urllib.request.urlopen(req, timeout=30).read().decode("utf-8"))
            b64 = resp["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]
            pcm = base64.b64decode(b64)
            dst_mp3.parent.mkdir(parents=True, exist_ok=True)
            wav_tmp = dst_mp3.with_suffix(".wav")
            with wave.open(str(wav_tmp), "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(24000)
                wf.writeframes(pcm)
            subprocess.run(
                ["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav_tmp), "-codec:a", "libmp3lame", "-qscale:a", "3", str(dst_mp3)],
                check=True,
            )
            wav_tmp.unlink(missing_ok=True)
            return True
        except Exception as exc:
            print(f"  Gemini TTS retry {attempt+1} for {dst_mp3.name}: {exc}")
            time.sleep(2 * (attempt + 1))
    return False


async def synth_edge(sem: asyncio.Semaphore, text: str, voice: str, dst: Path):
    if dst.exists() and dst.stat().st_size > 1000:
        return "skip"
    dst.parent.mkdir(parents=True, exist_ok=True)
    async with sem:
        for attempt in range(3):
            try:
                await edge_tts.Communicate(text, voice).save(str(dst))
                return "ok"
            except Exception as exc:
                if attempt == 2:
                    raise RuntimeError(f"Failed {dst}: {exc}") from exc
                await asyncio.sleep(1.5 * (attempt + 1))


def write_tw_html():
    items = []
    for it in TIME_ITEMS:
        s = it["slug"]
        items.append({
            "slug": s,
            "zhWord": it["zhWord"],
            "zhuyin": it["zhuyin"],
            "twWord": it["twWord"],
            "tailo": it["tailo"],
            "zhSent": it["zhSent"],
            "twSent": it["twSent"],
            "img": f"../images/time/{s}.jpg",
            "zhWordAudio": f"../audio/time/{s}_zh_word.mp3",
            "zhSentAudio": f"../audio/time/{s}_zh_sent.mp3",
            "twAudio": f"../audio/time/{s}_tw.mp3",
            "twSentAudio": f"../audio/time/{s}_tw_sent.mp3",
        })
    deck_json = json.dumps({"unitId": "tw07_time", "title": "日常時間用語", "items": items}, ensure_ascii=False, indent=2)
    html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=2.0">
  <title>單元 07：日常時間用語｜台語學中文大字有聲圖卡</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@500;700;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../assets/tw-learn.css">
</head>
<body>
  <header class="tw-topbar">
    <div class="tw-top-left">
      <a class="tw-chip-btn" href="../index.html">🏠 回主題</a>
      <span class="tw-unit-title">⏰ 單元 07：日常時間用語</span>
    </div>
    <div class="tw-top-right">
      <button type="button" class="tw-chip-btn" id="twZhuyinBtn">注音：開</button>
      <button type="button" class="tw-chip-btn" id="twAutoBtn">自動唸：開</button>
      <span class="tw-counter" id="twCounter">1 / 12</span>
    </div>
  </header>

  <main class="tw-stage" id="twStage"></main>

  <footer class="tw-bottombar">
    <button type="button" class="tw-nav-btn" id="twPrevBtn">⬅ 上一個</button>
    <div class="tw-dots" id="twDots" aria-label="頁碼導覽"></div>
    <button type="button" class="tw-nav-btn next" id="twNextBtn">下一個 ➡</button>
  </footer>

  <script>
    window.TW_DECK = {deck_json};
  </script>
  <script src="../assets/tw-learn.js"></script>
</body>
</html>
"""
    out = ROOT / "Taiwanese" / "Slide" / "tw07_time.html"
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")


def write_jp_kr_html(lang: str):
    is_kr = lang == "kr"
    folder = "Korean" if is_kr else "Japanese"
    course_name = "輕鬆學韓語" if is_kr else "輕鬆學日語"
    sub_title = "일상 시간 표현" if is_kr else "毎日の時間"
    font_link = (
        "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;700;900&family=Noto+Sans+TC:wght@500;700;900&display=swap"
        if is_kr
        else "https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;700;800;900&family=Noto+Sans+TC:wght@500;700;900&display=swap"
    )
    items = []
    for it in TIME_ITEMS:
        s = it["slug"]
        if is_kr:
            word, romaji, sent, sent_romaji = it["kr"]
            reading, sent_reading = "", ""
        else:
            word, reading, romaji, sent, sent_reading, sent_romaji = it["jp"]
            if reading == word:
                reading = ""
        items.append({
            "slug": s,
            "word": word,
            "reading": reading,
            "romaji": romaji,
            "sent": sent,
            "sentReading": sent_reading,
            "sentRomaji": sent_romaji,
            "zhWord": it["zhWord"],
            "zhSent": it["zhSent"],
            "img": f"../../Taiwanese/images/time/{s}.jpg",
            "wordAudio": f"../audio/cards/time/{s}_word.mp3",
            "sentAudio": f"../audio/cards/time/{s}_sent.mp3",
        })
    deck_json = json.dumps(
        {
            "lang": lang,
            "unitId": f"{lang}_card_07_time",
            "title": f"日常時間用語（{sub_title}）",
            "items": items,
        },
        ensure_ascii=False,
        indent=2,
    )
    html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=2.0">
  <title>圖卡 07：日常時間用語（{sub_title}）｜{course_name}寫真有聲字卡</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{font_link}" rel="stylesheet">
  <link rel="stylesheet" href="../../assets/lang-cards.css">
</head>
<body data-lang="{lang}">
  <header class="lc-topbar">
    <div class="lc-top-left">
      <a class="lc-chip-btn" href="../index.html">🏠 回{course_name}</a>
      <span class="lc-unit-title">⏰ 圖卡 07：日常時間用語（{sub_title}）</span>
    </div>
    <div class="lc-top-right">
      <button type="button" class="lc-chip-btn" id="lcRomajiBtn">拼音：開</button>
      <button type="button" class="lc-chip-btn" id="lcSpeedBtn">🐇 正常</button>
      <button type="button" class="lc-chip-btn" id="lcAutoBtn">自動唸：開</button>
      <span class="lc-counter" id="lcCounter">1 / 12</span>
    </div>
  </header>

  <main class="lc-stage" id="lcStage"></main>

  <footer class="lc-bottombar">
    <button type="button" class="lc-nav-btn" id="lcPrevBtn">⬅ 上一個</button>
    <div class="lc-dots" id="lcDots" aria-label="頁碼導覽"></div>
    <button type="button" class="lc-nav-btn next" id="lcNextBtn">下一個 ➡</button>
  </footer>

  <script>
    window.LANG_DECK = {deck_json};
  </script>
  <script src="../../assets/lang-cards.js"></script>
</body>
</html>
"""
    out = ROOT / folder / "Slide" / f"{lang}_card_07_time.html"
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")


async def main():
    write_tw_html()
    write_jp_kr_html("jp")
    write_jp_kr_html("kr")

    # 1. Edge TTS for Mandarin (24), Japanese (24), Korean (24) = 72 MP3s
    sem = asyncio.Semaphore(6)
    tasks = []
    for it in TIME_ITEMS:
        s = it["slug"]
        tasks.append(synth_edge(sem, it["zhWord"], ZH_VOICE, ROOT / "Taiwanese" / "audio" / "time" / f"{s}_zh_word.mp3"))
        tasks.append(synth_edge(sem, it["zhSent"], ZH_VOICE, ROOT / "Taiwanese" / "audio" / "time" / f"{s}_zh_sent.mp3"))
        jp_word, _, _, jp_sent, _, _ = it["jp"]
        tasks.append(synth_edge(sem, jp_word, JP_VOICE, ROOT / "Japanese" / "audio" / "cards" / "time" / f"{s}_word.mp3"))
        tasks.append(synth_edge(sem, jp_sent, JP_VOICE, ROOT / "Japanese" / "audio" / "cards" / "time" / f"{s}_sent.mp3"))
        kr_word, _, kr_sent, _ = it["kr"]
        tasks.append(synth_edge(sem, kr_word, KR_VOICE, ROOT / "Korean" / "audio" / "cards" / "time" / f"{s}_word.mp3"))
        tasks.append(synth_edge(sem, kr_sent, KR_VOICE, ROOT / "Korean" / "audio" / "cards" / "time" / f"{s}_sent.mp3"))

    res = await asyncio.gather(*tasks)
    print(f"Edge TTS done: {res.count('ok')} ok, {res.count('skip')} skip")

    # 2. Taiwanese audio: MOE sutian human word + Gemini fallback/sentence
    api_key = load_api_key()
    moe_hits = 0
    for it in TIME_ITEMS:
        s = it["slug"]
        tw_w = ROOT / "Taiwanese" / "audio" / "time" / f"{s}_tw.mp3"
        tw_s = ROOT / "Taiwanese" / "audio" / "time" / f"{s}_tw_sent.mp3"
        if fetch_moe_tw_word(it["twWord"], tw_w):
            moe_hits += 1
        else:
            synth_gemini_tw(api_key, it["twWord"], it["tailo"], tw_w)
        synth_gemini_tw(api_key, it["twSent"], it["twSentTailo"], tw_s)
    print(f"Taiwanese audio done (MOE human words: {moe_hits}/12)")


if __name__ == "__main__":
    asyncio.run(main())
