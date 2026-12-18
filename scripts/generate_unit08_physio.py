#!/usr/bin/env python3
"""
Generate Unit 08 (物理治療常用語 / Physical Therapy Phrases) simultaneously for:
  1. Taiwanese/Slide/tw08_physio.html + Taiwanese/audio/physio/*.mp3 (Mandarin + MOE/Gemini Taiwanese)
  2. Japanese/Slide/jp_card_08_physio.html + Japanese/audio/cards/physio/*.mp3 (NanamiNeural)
  3. Korean/Slide/kr_card_08_physio.html + Korean/audio/cards/physio/*.mp3 (SunHiNeural)
Reusing the 12 shared high-resolution photos in Taiwanese/images/physio/{slug}.jpg.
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

PHYSIO_ITEMS = [
    {
        "slug": "where_hurt",
        "zhWord": "哪裡不舒服",
        "zhuyin": "ㄋㄚˇ ㄌㄧˇ ㄅㄨˋ ㄕㄨ ㄈㄨˊ",
        "zhSent": "請問今天哪裡不舒服？可以指給我看嗎？",
        "twWord": "佗位無爽快",
        "tailo": "tó-uī bô sóng-khuài",
        "twSent": "請問今仔日佗位無爽快？會當指予我看無？",
        "twSentTailo": "Tshiánn-mn̄g kin-á-ji̍t tó-uī bô sóng-khuài? Ē-tàng kí hōo guá khuànn bô?",
        "jp": ("どこが痛いですか", "どこがいたいですか", "doko ga itai desu ka", "今日はどこが痛いですか？指で教えてくださいね。", "きょうはどこがいたいですか？ゆびでおしえてくださいね。", "Kyou wa doko ga itai desu ka? Yubi de oshiete kudasai ne."),
        "kr": ("어디가 불편하세요?", "eodiga bulpyeonhaseyo?", "오늘 어디가 불편하세요? 손으로 가리켜 주세요.", "Oneul eodiga bulpyeonhaseyo? Soneuro garikyeo juseyo."),
    },
    {
        "slug": "relax",
        "zhWord": "放輕鬆",
        "zhuyin": "ㄈㄤˋ ㄑㄧㄥ ㄙㄨㄥ",
        "zhSent": "肩膀放輕鬆，不要用力，交給我喔。",
        "twWord": "放輕鬆",
        "tailo": "pàng khin-sang",
        "twSent": "肩胛頭放輕鬆，毋免出力，交予我喔。",
        "twSentTailo": "King-kah-thâu pàng khin-sang, m̄-bián tshut-la̍t, kau hōo guá ooh.",
        "jp": ("リラックスして", "りらっくすして", "rirakkusu shite", "肩の力を抜いて、リラックスしてくださいね。", "かたのちからをぬいて、りらっくすしてくださいね。", "Kata no chikara o nuite, rirakkusu shite kudasai ne."),
        "kr": ("힘을 빼세요", "himeul ppaeseyo", "어깨에 힘을 빼시고 편하게 계세요.", "Eokkaee himeul ppaesigo pyeonhage gyeseyo."),
    },
    {
        "slug": "deep_breath",
        "zhWord": "深呼吸",
        "zhuyin": "ㄕㄣ ㄏㄨ ㄒㄧ",
        "zhSent": "吸氣、慢慢吐氣，跟著我一起深呼吸。",
        "twWord": "深深喘氣",
        "tailo": "tshim-tshim tshuán-khuì",
        "twSent": "吸氣、沓沓仔吐氣，綴我做伙深深喘氣。",
        "twSentTailo": "Khip-khì, ta̍uh-ta̍uh-á thòo-khì, tuè guá tsò-hué tshim-tshim tshuán-khuì.",
        "jp": ("深呼吸", "しんこきゅう", "shinkokyuu", "ゆっくり息を吸って、吐きましょう。深呼吸ですよ。", "ゆっくりいきをすって、はきましょう。しんこきゅうですよ。", "Yukkuri iki o sutte, hakimashou. Shinkokyuu desu yo."),
        "kr": ("심호흡하세요", "simhoheupaseyo", "숨을 깊게 들이마시고 천천히 내쉬어 보세요.", "Sumeul gipge deurimasigo cheoncheonhi naeswieo boseyo."),
    },
    {
        "slug": "lift_arm",
        "zhWord": "把手舉起來",
        "zhuyin": "ㄅㄚˇ ㄕㄡˇ ㄐㄩˇ ㄑㄧˇ ㄌㄞˊ",
        "zhSent": "慢慢把手舉起來，舉到覺得舒服的高度就好。",
        "twWord": "手攑起來",
        "tailo": "tshiú gia̍h khí-lâi",
        "twSent": "沓沓仔共手攑起來，攑到感覺四序就好。",
        "twSentTailo": "Ta̍uh-ta̍uh-á kā tshiú gia̍h khí-lâi, gia̍h kàu kám-kak sù-sī tiō hó.",
        "jp": ("腕を上げて", "うでをあげて", "ude o agete", "無理のない高さまで、ゆっくり腕を上げてください。", "むりのないたかさまで、ゆっくりうでをあげてください。", "Muri no nai takasa made, yukkuri ude o agete kudasai."),
        "kr": ("팔을 들어 올리세요", "pareul deureo olliseyo", "편한 높이까지만 천천히 팔을 들어 올리세요.", "Pyeonhan nopikkajiman cheoncheonhi pareul deureo olliseyo."),
    },
    {
        "slug": "bend_knee",
        "zhWord": "膝蓋彎起來",
        "zhuyin": "ㄒㄧ ㄍㄞˋ ㄨㄢ ㄑㄧˇ ㄌㄞˊ",
        "zhSent": "慢慢把膝蓋彎起來，再輕輕伸直，做得很好喔！",
        "twWord": "跤頭趺彎起來",
        "tailo": "kha-thâu-u uan khí-lâi",
        "twSent": "沓沓仔共跤頭趺彎起來，閣輕輕伸直，做甲足好喔！",
        "twSentTailo": "Ta̍uh-ta̍uh-á kā kha-thâu-u uan khí-lâi, koh khin-khin tshun-ti̍t, tsò kah tsiok hó ooh!",
        "jp": ("膝を曲げて", "ひざをまげて", "hiza o magete", "ゆっくり膝を曲げて、それから伸ばしましょう。上手ですよ。", "ゆっくりひざをまげて、それからのばしましょう。じょうずですよ。", "Yukkuri hiza o magete, sorekara nobashimashou. Jouzu desu yo."),
        "kr": ("무릎을 구부리세요", "mureupeul guburiseyo", "천천히 무릎을 구부렸다가 부드럽게 펴 보세요.", "Cheoncheonhi mureupeul guburyeotdaga budeureopge pyeo boseyo."),
    },
    {
        "slug": "stand_slow",
        "zhWord": "慢慢站起來",
        "zhuyin": "ㄇㄢˋ ㄇㄢˋ ㄓㄢˋ ㄑㄧˇ ㄌㄞˊ",
        "zhSent": "不急喔，扶好扶手，慢慢站起來。",
        "twWord": "沓沓仔徛起來",
        "tailo": "ta̍uh-ta̍uh-á khiā khí-lâi",
        "twSent": "免趕喔，牽好扶手，沓沓仔徛起來。",
        "twSentTailo": "Bián kuánn ooh, khan hó hû-tshiú, ta̍uh-ta̍uh-á khiā khí-lâi.",
        "jp": ("ゆっくり立って", "ゆっくりたって", "yukkuri tatte", "焦らなくて大丈夫です。手すりを持ってゆっくり立ちましょう。", "あせらなくてだいじょうぶです。てすりをもってゆっくりたちましょう。", "Aseranakute daijoubu desu. Tesuri o motte yukkuri tachimashou."),
        "kr": ("천천히 일어나세요", "cheoncheonhi ireonaseyo", "급하지 않아요, 손잡이를 잡고 천천히 일어나세요.", "Geupaji anayo, sonjabireul japgo cheoncheonhi ireonaseyo."),
    },
    {
        "slug": "walk_slow",
        "zhWord": "慢慢走",
        "zhuyin": "ㄇㄢˋ ㄇㄢˋ ㄗㄡˇ",
        "zhSent": "抬頭看前面，一步一步慢慢走，走得很穩喔！",
        "twWord": "沓沓仔行",
        "tailo": "ta̍uh-ta̍uh-á kiânn",
        "twSent": "頭攑起來看頭前，一步一步沓沓仔行，行甲足穩喔！",
        "twSentTailo": "Thâu gia̍h khí-lâi khuànn thâu-tsîng, tsi̍t pōo tsi̍t pōo ta̍uh-ta̍uh-á kiânn, kiânn kah tsiok ún ooh!",
        "jp": ("ゆっくり歩いて", "ゆっくりあるいて", "yukkuri aruite", "前を見て、一歩ずつゆっくり歩きましょう。とても安定していますよ。", "まえをみて、いっぽずつゆっくりあるきましょう。とてもあんていしていますよ。", "Mae o mite, ippo zutsu yukkuri arukimashou. Totemo antei shite imasu yo."),
        "kr": ("천천히 걸으세요", "cheoncheonhi georeuseyo", "앞을 보시고 한 걸음씩 천천히 걸으세요. 아주 잘 걷고 계세요!", "Apeul bosigo han georeumssik cheoncheonhi georeuseyo. Aju jal geotgo gyeseyo!"),
    },
    {
        "slug": "hot_pack",
        "zhWord": "熱敷",
        "zhuyin": "ㄖㄜˋ ㄈㄨ",
        "zhSent": "我們先熱敷十五分鐘，會暖暖的很舒服喔。",
        "twWord": "熱敷",
        "tailo": "jia̍t-hu",
        "twSent": "咱先熱敷十五分鐘，會燒暖暖足四序喔。",
        "twSentTailo": "Lán sing jia̍t-hu tsa̍p-gōo hun-tsing, ē sio-luán-luán tsiok sù-sī ooh.",
        "jp": ("温湿布", "おんしっぷ", "onshippu", "まず十五分ほど温めましょう。ぽかぽかして気持ちいいですよ。", "まずじゅうごふんほどあたためましょう。ぽかぽかしてきもちいいですよ。", "Mazu juugo-fun hodo atatamemashou. Pokapoka shite kimochi ii desu yo."),
        "kr": ("온찜질", "onjjimjil", "먼저 십오 분 정도 온찜질을 할게요. 따뜻하고 편안할 거예요.", "Meonjeo sibo bun jeongdo onjjimjireul halgeyo. Ttatteuthago pyeonanhalkkeoyeyo."),
    },
    {
        "slug": "ice_pack",
        "zhWord": "冰敷",
        "zhuyin": "ㄅㄧㄥ ㄈㄨ",
        "zhSent": "剛扭到可以先冰敷一下，幫助消腫止痛。",
        "twWord": "冰敷",
        "tailo": "ping-hu",
        "twSent": "拄著傷會當先冰敷一下，幫贊消腫止疼。",
        "twSentTailo": "Tú tio̍h-siong ē-tàng sing ping-hu tsi̍t-ē, pang-tsān siau-tsíng tsí-thiànn.",
        "jp": ("アイシング", "あいしんぐ", "aishingu", "腫れを引かせるために、少しアイシングをしましょうね。", "はれをひかせるために、すこしあいしんぐをしましょうね。", "Hare o hikaseru tame ni, sukoshi aishingu o shimashou ne."),
        "kr": ("냉찜질", "naengjjimjil", "부기를 빼기 위해 먼저 냉찜질을 조금 해 드릴게요.", "Bugireul ppaegi wihae meonjeo naengjjimjireul jogeum hae deurilgeyo."),
    },
    {
        "slug": "stretch",
        "zhWord": "拉筋伸展",
        "zhuyin": "ㄌㄚ ㄐㄧㄣ ㄕㄣ ㄓㄢˇ",
        "zhSent": "拉到有點緊緊的就好，不要拉到痛喔。",
        "twWord": "伸筋",
        "tailo": "tshun-kun",
        "twSent": "伸到有一點仔絚絚就好，毋通伸到會疼喔。",
        "twSentTailo": "Tshun kàu ū tsi̍t-tiám-á ân-ân tiō hó, m̄-thang tshun kàu ē thiànn ooh.",
        "jp": ("ストレッチ", "すとれっち", "sutorecchi", "少し伸びて気持ちいいくらいで止めて、痛くないようにしましょう。", "すこしのびてきもちいいくらいでとめて、いたくないようにしましょう。", "Sukoshi nobite kimochi ii kurai de tomete, itakunai you ni shimashou."),
        "kr": ("스트레칭", "seuteureching", "조금 당기는 느낌이 들 정도만 부드럽게 스트레칭하세요.", "Jogeum danggineun neukkimi deul jeongdoman budeureopge seuteurechinghaseyo."),
    },
    {
        "slug": "tell_pain",
        "zhWord": "會痛要說",
        "zhuyin": "ㄏㄨㄟˋ ㄊㄨㄥˋ ㄧㄠˋ ㄕㄨㄛ",
        "zhSent": "如果覺得會痛或不舒服，隨時都要跟我說喔。",
        "twWord": "會疼愛講",
        "tailo": "ē thiànn ài kóng",
        "twSent": "若感覺會疼抑是無爽快，隨時攏愛共我講喔。",
        "twSentTailo": "Nā kám-kak ē thiànn ia̍h-sī bô sóng-khuài, suî-sî lóng ài kā guá kóng ooh.",
        "jp": ("痛かったら言って", "いたかったらいって", "itakattara itte", "もし痛かったり辛かったりしたら、いつでも教えてくださいね。", "もしいたかったりつらかったりしたら、いつでもおしえてくださいね。", "Moshi itakattari tsurakattari shitara, itsudemo oshiete kudasai ne."),
        "kr": ("아프면 말씀하세요", "apeumyeon malsseumhaseyo", "조금이라도 아프거나 불편하시면 언제든지 바로 말씀해 주세요.", "Jogeumirado apeugeona bulpyeonhasimyeon eonjedeunji baro malsseumhae juseyo."),
    },
    {
        "slug": "great_progress",
        "zhWord": "進步很多",
        "zhuyin": "ㄐㄧㄣˋ ㄅㄨˋ ㄏㄣˇ ㄉㄨㄛ",
        "zhSent": "今天做得超棒，你進步很多喔！回家記得練習。",
        "twWord": "進步足濟",
        "tailo": "tsìn-pōo tsiok tsē",
        "twSent": "今仔日做甲足讚，你進步足濟喔！轉去厝會記得練習。",
        "twSentTailo": "Kin-á-ji̍t tsò kah tsiok tsán, lí tsìn-pōo tsiok tsē ooh! Tńg-khì tshù ē-kì-tit liān-si̍p.",
        "jp": ("とても上達しました", "とてもじょうたつしました", "totemo joutatsu shimashita", "今日は本当に素晴らしかったです！すごく良くなっていますよ。", "きょうはほんとうにすばらしかったです！すごくよくなっていますよ。", "Kyou wa hontou ni subarashikatta desu! Sugoku yoku natte imasu yo."),
        "kr": ("많이 좋아지셨어요", "mani joajisyeosseoyo", "오늘 정말 잘하셨어요! 저번보다 훨씬 많이 좋아지셨어요.", "Oneul jeongmal jalhasyeosseoyo! Jeobeonboda hwolssin mani joajisyeosseoyo."),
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
        "Please speak the following Taiwanese Hokkien (台語 / 閩南語) warmly, gently, and naturally "
        "like a kind Taiwanese physical therapist encouraging a patient, without reading punctuation:\n"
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
    for it in PHYSIO_ITEMS:
        s = it["slug"]
        items.append({
            "slug": s,
            "zhWord": it["zhWord"],
            "zhuyin": it["zhuyin"],
            "twWord": it["twWord"],
            "tailo": it["tailo"],
            "zhSent": it["zhSent"],
            "twSent": it["twSent"],
            "img": f"../images/physio/{s}.jpg",
            "zhWordAudio": f"../audio/physio/{s}_zh_word.mp3",
            "zhSentAudio": f"../audio/physio/{s}_zh_sent.mp3",
            "twAudio": f"../audio/physio/{s}_tw.mp3",
            "twSentAudio": f"../audio/physio/{s}_tw_sent.mp3",
        })
    deck_json = json.dumps({"unitId": "tw08_physio", "title": "物理治療常用語", "items": items}, ensure_ascii=False, indent=2)
    html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=2.0">
  <title>單元 08：物理治療常用語｜台語學中文大字有聲圖卡</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@500;700;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../assets/tw-learn.css">
</head>
<body>
  <header class="tw-topbar">
    <div class="tw-top-left">
      <a class="tw-chip-btn" href="../index.html">🏠 回主題</a>
      <span class="tw-unit-title">🩺 單元 08：物理治療常用語</span>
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
    out = ROOT / "Taiwanese" / "Slide" / "tw08_physio.html"
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")


def write_jp_kr_html(lang: str):
    is_kr = lang == "kr"
    folder = "Korean" if is_kr else "Japanese"
    course_name = "輕鬆學韓語" if is_kr else "輕鬆學日語"
    sub_title = "물리치료 표현" if is_kr else "リハビリの表現"
    font_link = (
        "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;700;900&family=Noto+Sans+TC:wght@500;700;900&display=swap"
        if is_kr
        else "https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;700;800;900&family=Noto+Sans+TC:wght@500;700;900&display=swap"
    )
    items = []
    for it in PHYSIO_ITEMS:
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
            "img": f"../../Taiwanese/images/physio/{s}.jpg",
            "wordAudio": f"../audio/cards/physio/{s}_word.mp3",
            "sentAudio": f"../audio/cards/physio/{s}_sent.mp3",
        })
    deck_json = json.dumps(
        {
            "lang": lang,
            "unitId": f"{lang}_card_08_physio",
            "title": f"物理治療常用語（{sub_title}）",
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
  <title>圖卡 08：物理治療常用語（{sub_title}）｜{course_name}寫真有聲字卡</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{font_link}" rel="stylesheet">
  <link rel="stylesheet" href="../../assets/lang-cards.css">
</head>
<body data-lang="{lang}">
  <header class="lc-topbar">
    <div class="lc-top-left">
      <a class="lc-chip-btn" href="../index.html">🏠 回{course_name}</a>
      <span class="lc-unit-title">🩺 圖卡 08：物理治療常用語（{sub_title}）</span>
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
    out = ROOT / folder / "Slide" / f"{lang}_card_08_physio.html"
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")


async def main():
    write_tw_html()
    write_jp_kr_html("jp")
    write_jp_kr_html("kr")

    # 1. Edge TTS for Mandarin (24), Japanese (24), Korean (24) = 72 MP3s
    sem = asyncio.Semaphore(6)
    tasks = []
    for it in PHYSIO_ITEMS:
        s = it["slug"]
        tasks.append(synth_edge(sem, it["zhWord"], ZH_VOICE, ROOT / "Taiwanese" / "audio" / "physio" / f"{s}_zh_word.mp3"))
        tasks.append(synth_edge(sem, it["zhSent"], ZH_VOICE, ROOT / "Taiwanese" / "audio" / "physio" / f"{s}_zh_sent.mp3"))
        jp_word, _, _, jp_sent, _, _ = it["jp"]
        tasks.append(synth_edge(sem, jp_word, JP_VOICE, ROOT / "Japanese" / "audio" / "cards" / "physio" / f"{s}_word.mp3"))
        tasks.append(synth_edge(sem, jp_sent, JP_VOICE, ROOT / "Japanese" / "audio" / "cards" / "physio" / f"{s}_sent.mp3"))
        kr_word, _, kr_sent, _ = it["kr"]
        tasks.append(synth_edge(sem, kr_word, KR_VOICE, ROOT / "Korean" / "audio" / "cards" / "physio" / f"{s}_word.mp3"))
        tasks.append(synth_edge(sem, kr_sent, KR_VOICE, ROOT / "Korean" / "audio" / "cards" / "physio" / f"{s}_sent.mp3"))

    res = await asyncio.gather(*tasks)
    print(f"Edge TTS done: {res.count('ok')} ok, {res.count('skip')} skip")

    # 2. Taiwanese audio: MOE sutian human word + Gemini fallback/sentence
    api_key = load_api_key()
    moe_hits = 0
    for it in PHYSIO_ITEMS:
        s = it["slug"]
        tw_w = ROOT / "Taiwanese" / "audio" / "physio" / f"{s}_tw.mp3"
        tw_s = ROOT / "Taiwanese" / "audio" / "physio" / f"{s}_tw_sent.mp3"
        if fetch_moe_tw_word(it["twWord"], tw_w):
            moe_hits += 1
        else:
            synth_gemini_tw(api_key, it["twWord"], it["tailo"], tw_w)
        synth_gemini_tw(api_key, it["twSent"], it["twSentTailo"], tw_s)
    print(f"Taiwanese audio done (MOE human words: {moe_hits}/12)")


if __name__ == "__main__":
    asyncio.run(main())
