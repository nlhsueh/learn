#!/usr/bin/env python3
"""Local 1-Click Taiwanese Hokkien Recording Studio for oLearn/Taiwanese (multi-unit).

Run: python3 Taiwanese/scripts/tw_record_studio.py
Open: http://localhost:8765
"""
from __future__ import annotations

import http.server
import json
import pathlib
import re
import socketserver
import subprocess
import tempfile
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
PORT = 8765

UNITS = {
    "common": {
        "title": "🎙️ 共用：測驗台語提示音（全章節通用）",
        "items": [
            {"slug": "listen_quiz_prompt", "zhWord": "聽音選圖提示", "zhSent": "來！聽看看這個國語是什麼，點出對的圖片！", "twWord": "聽看覓這个國語是啥物，點出對的圖！", "tailo": "Thiann khuànn-māi tsit ê kok-gí sī siánn-mih, tiám tshut tuì ê tôo!", "twSent": "來！聽看覓這个國語是啥物，點出對的圖！", "twSentTailo": "Lâi! Thiann khuànn-māi tsit ê kok-gí sī siánn-mih, tiám tshut tuì ê tôo!"},
            {"slug": "quiz_prompt", "zhWord": "開口唸測驗提示", "zhSent": "來！看著這個字，請用國語唸出來！", "twWord": "看著這字，請用國語唸出來！", "tailo": "Khuànn-tio̍h tsit jī, tshiánn iōng kok-gí liām tshut-lâi!", "twSent": "來！看著這字，請用國語唸出來！", "twSentTailo": "Lâi! Khuànn-tio̍h tsit jī, tshiánn iōng kok-gí liām tshut-lâi!"},
        ],
    },
    "food": {
        "title": "單元 01：日常食物",
        "items": [
            {"slug": "rice", "zhWord": "白飯", "zhSent": "這碗白飯很香。", "twWord": "白飯", "tailo": "pe̍h-pn̄g", "twSent": "這碗白飯足芳。", "twSentTailo": "Tsit uánn pe̍h-pn̄g tsiok phang."},
            {"slug": "noodles", "zhWord": "麵條", "zhSent": "我今天中午吃湯麵。", "twWord": "麵", "tailo": "mī", "twSent": "我今仔日中晝食湯麵。", "twSentTailo": "Guá kin-á-ji̍t tiong-tàu tsia̍h thng-mī."},
            {"slug": "egg", "zhWord": "雞蛋", "zhSent": "早上吃一顆荷包蛋。", "twWord": "雞卵", "tailo": "ke-nn̄g", "twSent": "透早食一粒荷包卵。", "twSentTailo": "Thàu-tsá tsia̍h tsi̍t lia̍p hô-pau-nn̄g."},
            {"slug": "vegetables", "zhWord": "青菜", "zhSent": "每天都要多吃青菜。", "twWord": "青菜", "tailo": "tshenn-tshài", "twSent": "逐工攏愛加食青菜。", "twSentTailo": "Ta̍k-kang lóng ài ke tsia̍h tshenn-tshài."},
            {"slug": "fish", "zhWord": "魚肉", "zhSent": "這條魚很新鮮。", "twWord": "魚", "tailo": "hî", "twSent": "這尾魚足鮮。", "twSentTailo": "Tsit bué hî tsiok tshinn."},
            {"slug": "pork", "zhWord": "豬肉", "zhSent": "這盤滷豬肉很好吃。", "twWord": "豬肉", "tailo": "ti-bah", "twSent": "這盤滷豬肉足好食。", "twSentTailo": "Tsit puânn lóo ti-bah tsiok hó-tsia̍h."},
            {"slug": "soup", "zhWord": "熱湯", "zhSent": "天冷喝一碗熱湯。", "twWord": "湯", "tailo": "thng", "twSent": "天冷啉一碗燒湯。", "twSentTailo": "Thinn líng lim tsi̍t uánn sio-thng."},
            {"slug": "apple", "zhWord": "蘋果", "zhSent": "這顆紅蘋果很甜。", "twWord": "蘋果", "tailo": "phōng-kó", "twSent": "這粒紅蘋果足甜。", "twSentTailo": "Tsit lia̍p âng phōng-kó tsiok tinn."},
            {"slug": "banana", "zhWord": "香蕉", "zhSent": "台灣香蕉又香又甜。", "twWord": "弓蕉", "tailo": "king-tsio", "twSent": "臺灣弓蕉閣芳閣甜。", "twSentTailo": "Tâi-uân king-tsio koh phang koh tinn."},
            {"slug": "watermelon", "zhWord": "西瓜", "zhSent": "夏天吃西瓜最清涼。", "twWord": "西瓜", "tailo": "si-kue", "twSent": "熱天食西瓜上涼。", "twSentTailo": "Jua̍h-thinn tsia̍h si-kue siōng liâng."},
            {"slug": "tea", "zhWord": "茶", "zhSent": "來泡一壺熱茶喝。", "twWord": "茶", "tailo": "tê", "twSent": "來泡一鈷燒茶啉。", "twSentTailo": "Lâi phàu tsi̍t kóo sio-tê lim."},
            {"slug": "water", "zhWord": "開水", "zhSent": "記得每天多喝溫開水。", "twWord": "白滾水", "tailo": "pe̍h-kún-tsuí", "twSent": "會記得逐工加啉燒滾水。", "twSentTailo": "Ē-kì-tit ta̍k-kang ke lim sio-kún-tsuí."},
        ],
    },
    "stocks": {
        "title": "單元 02：台灣股票與理財",
        "items": [
            {"slug": "tsmc", "zhWord": "台積電", "zhSent": "台積電是台灣最重要的半導體公司。", "twWord": "台積電", "tailo": "Tâi-tsik-tiān", "twSent": "台積電是臺灣上重要的晶片公司。", "twSentTailo": "Tâi-tsik-tiān sī Tâi-uân siōng tiōng-iàu ê tsing-phìnn kong-si."},
            {"slug": "honhai", "zhWord": "鴻海", "zhSent": "鴻海幫很多大品牌做手機和伺服器。", "twWord": "鴻海", "tailo": "Hông-hái", "twSent": "鴻海替足濟大品牌做手機仔。", "twSentTailo": "Hông-hái thè tsiok tsē tuā phín-pâi tsò tshiú-ki-á."},
            {"slug": "mediatek", "zhWord": "聯發科", "zhSent": "聯發科專門設計手機晶片。", "twWord": "聯發科", "tailo": "Liân-huat-kho", "twSent": "聯發科專門設計手機晶片。", "twSentTailo": "Liân-huat-kho tsuan-bûn siat-kè tshiú-ki tsing-phìnn."},
            {"slug": "cht", "zhWord": "中華電", "zhSent": "很多人存中華電的股票領股息。", "twWord": "中華電信", "tailo": "Tiong-huâ-tiān-sìn", "twSent": "足濟人囥中華電信的股票領股息。", "twSentTailo": "Tsiok tsē lâng khǹg Tiong-huâ-tiān-sìn ê kóo-phiò niá kóo-sik."},
            {"slug": "evergreen", "zhWord": "長榮", "zhSent": "長榮的大貨櫃船跑遍全世界。", "twWord": "長榮海運", "tailo": "Tióng-îng hái-ūn", "twSent": "長榮的大貨櫃船走透全世界。", "twSentTailo": "Tióng-îng ê tuā huè-kuī-tsûn tsáu-thàu tsuân sè-kài."},
            {"slug": "fpc", "zhWord": "台塑", "zhSent": "台塑是台灣老牌的塑膠和石化公司。", "twWord": "台塑", "tailo": "Tâi-sok", "twSent": "台塑是臺灣老字號的塑膠公司。", "twSentTailo": "Tâi-sok sī Tâi-uân lāu-jī-hō ê sok-ka kong-si."},
            {"slug": "csc", "zhWord": "中鋼", "zhSent": "中鋼每年都會送實用的股東會紀念品。", "twWord": "中鋼", "tailo": "Tiong-kng", "twSent": "中鋼逐年攏會送好用的股東紀念品。", "twSentTailo": "Tiong-kng ta̍k-nî lóng ē sàng hó-iōng ê kóo-tong kì-liām-phín."},
            {"slug": "uni", "zhWord": "統一", "zhSent": "我們每天逛的超商和飲料很多是統一的。", "twWord": "統一", "tailo": "Thóng-it", "twSent": "咱逐工去買的飲料足濟是統一的。", "twSentTailo": "Lán ta̍k-kang khì bé ê ím-liāu tsiok tsē sī Thóng-it ê."},
            {"slug": "cathay", "zhWord": "國泰金", "zhSent": "國泰金是台灣很大的銀行和保險公司。", "twWord": "國泰金", "tailo": "Kok-thài-kim", "twSent": "國泰金是臺灣足大間的銀行參保險公司。", "twSentTailo": "Kok-thài-kim sī Tâi-uân tsiok tuā king ê gîn-hâng tsham pó-hiám kong-si."},
            {"slug": "fubon", "zhWord": "富邦金", "zhSent": "富邦金也是大家常聽到的金融股。", "twWord": "富邦金", "tailo": "Hù-pang-kim", "twSent": "富邦金嘛是逐家定定聽著的金融股。", "twSentTailo": "Hù-pang-kim mā sī ta̍k-ke tiānn-tiānn thiann-tio̍h ê kim-iông-kóo."},
            {"slug": "limitup", "zhWord": "漲停", "zhSent": "今天大盤很好，好多股票都漲停了。", "twWord": "漲停", "tailo": "tiòng-thîng", "twSent": "今仔日大盤足好，足濟股票攏漲停矣。", "twSentTailo": "Kin-á-ji̍t tuā-puânn tsiok hó, tsiok tsē kóo-phiò lóng tiòng-thîng ah."},
            {"slug": "dividend", "zhWord": "配息", "zhSent": "長期存好股票，每年都可以安心領配息。", "twWord": "配息", "tailo": "phuè-sik", "twSent": "長期囥好股票，逐年攏會當安心領配息。", "twSentTailo": "Tn̂g-kî khǹg hó kóo-phiò, ta̍k-nî lóng ē-tàng an-sim niá phuè-sik."},
        ],
    },
    "home": {
        "title": "單元 03：家中物品",
        "items": [
            {"slug": "tv", "zhWord": "電視", "zhSent": "全家一起看電視，笑得好開心。", "twWord": "電視", "tailo": "tiān-sī", "twSent": "規家伙仔做伙看電視，笑甲足歡喜。", "twSentTailo": "Kui-ke-hué-á tsò-hué khuànn tiān-sī, tshiò kah tsiok huann-hí."},
            {"slug": "phone", "zhWord": "手機", "zhSent": "用手機跟家人視訊，心裡好溫暖。", "twWord": "手機仔", "tailo": "tshiú-ki-á", "twSent": "用手機仔參家人講話，心內足溫暖。", "twSentTailo": "Iōng tshiú-ki-á tsham ke-lâng kóng-uē, sim-lāi tsiok un-luán."},
            {"slug": "glasses", "zhWord": "眼鏡", "zhSent": "戴上眼鏡看書看報，世界好清楚。", "twWord": "目鏡", "tailo": "ba̍k-kiànn", "twSent": "掛目鏡看冊看報，世界足清楚。", "twSentTailo": "Kuà ba̍k-kiànn khuànn-tsheh khuànn-pò, sè-kài tsiok tshing-tshó."},
            {"slug": "ac", "zhWord": "冷氣", "zhSent": "夏天吹冷氣休息，真是太舒服了。", "twWord": "冷氣", "tailo": "líng-khì", "twSent": "熱天吹冷氣歇睏，實在足四序。", "twSentTailo": "Jua̍h-thinn tshue líng-khì hioh-khùn, si̍t-tsāi tsiok sù-sī."},
            {"slug": "fan", "zhWord": "電風扇", "zhSent": "開著電風扇吹微風，心情真輕鬆。", "twWord": "電風", "tailo": "tiān-hong", "twSent": "開電風吹涼風，心情足輕鬆。", "twSentTailo": "Khui tiān-hong tshue liâng-hong, sim-tsîng tsiok khin-sang."},
            {"slug": "fridge", "zhWord": "冰箱", "zhSent": "打開冰箱滿滿的水果，生活真幸福。", "twWord": "冰箱", "tailo": "ping-siunn", "twSent": "拍開冰箱滿滿的水果，生活足幸福。", "twSentTailo": "Phah-khui ping-siunn muá-muá ê tsuí-kó, sing-ua̍h tsiok hīng-hok."},
            {"slug": "sofa", "zhWord": "沙發", "zhSent": "坐在軟軟的沙發上喝茶，好享受喔。", "twWord": "沙發", "tailo": "sa-huat", "twSent": "坐佇軟軟的沙發頂啉茶，足享受喔。", "twSentTailo": "Tsē tī nńg-nńg ê sa-huat tíng lim-tê, tsiok hiáng-siū ooh."},
            {"slug": "pillow", "zhWord": "枕頭", "zhSent": "抱著乾淨的枕頭睡覺，每天都好眠。", "twWord": "枕頭", "tailo": "tsím-thâu", "twSent": "靠清氣的枕頭睏覺，逐工攏好睏。", "twSentTailo": "Khò tshing-khì ê tsím-thâu khùn-kàu, ta̍k-kang lóng hó-khùn."},
            {"slug": "keys", "zhWord": "鑰匙", "zhSent": "帶好鑰匙出門散步，平安又快樂。", "twWord": "鎖匙", "tailo": "só-sî", "twSent": "紮好鎖匙出門散步，平安閣快樂。", "twSentTailo": "Tsah hó só-sî tshut-mn̂g sàn-pōo, pîng-an koh khuài-lo̍k."},
            {"slug": "umbrella", "zhWord": "雨傘", "zhSent": "撐著漂亮的雨傘出門，下雨天也很開心。", "twWord": "雨傘", "tailo": "hōo-suànn", "twSent": "夯媠媠的雨傘出門，落雨天嘛足歡喜。", "twSentTailo": "Gia̍h suí-suí ê hōo-suànn tshut-mn̂g, lo̍h-hōo-thinn mā tsiok huann-hí."},
            {"slug": "clock", "zhWord": "時鐘", "zhSent": "看著時鐘過著規律的生活，每天都充實。", "twWord": "時鐘", "tailo": "sî-tsing", "twSent": "看時鐘過規律的生活，逐工攏足充實。", "twSentTailo": "Khuànn sî-tsing kuè kui-lu̍t ê sing-ua̍h, ta̍k-kang lóng tsiok tshiong-si̍t."},
            {"slug": "plant", "zhWord": "盆栽", "zhSent": "早上幫盆栽澆水，看到綠葉好有朝氣。", "twWord": "盆栽", "tailo": "phûn-tsai", "twSent": "透早替盆栽沃水，看著青葉足有精神。", "twSentTailo": "Thàu-tsá thè phûn-tsai ak-tsuí, khuànn-tio̍h tshenn-hio̍h tsiok ū tsing-sîn."},
        ],
    },
}

HTML_PAGE = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>🎙️ 台語一鍵錄音室｜oLearn 台語學中文</title>
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0; font-family: 'Noto Sans TC', 'PingFang TC', sans-serif;
      background: #faf6ee; color: #1c1917; min-height: 100vh;
      display: flex; flex-direction: column; align-items: center; padding: 20px;
    }
    .wrap {
      width: min(880px, 96vw); background: #fff; border: 3px solid #1c1917;
      border-radius: 22px; box-shadow: 7px 7px 0 rgba(28,25,23,0.14);
      padding: 22px 26px; display: flex; flex-direction: column; gap: 16px;
    }
    .head { display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; }
    .head h1 { margin: 0; font-size: 1.4rem; color: #c2410c; }
    .mode-bar { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }
    .pill, select.pill {
      padding: 7px 14px; border-radius: 999px; border: 2px solid #1c1917;
      background: #fff; font-weight: 800; cursor: pointer; font-size: 0.92rem; font-family: inherit;
    }
    .pill.active { background: #fef08a; }
    .card {
      display: grid; grid-template-columns: 220px 1fr; gap: 20px; align-items: center;
      background: #fffaf0; border: 2.5px solid #e7e5e4; border-radius: 18px; padding: 18px;
    }
    .card img {
      width: 220px; height: 220px; object-fit: cover; border-radius: 14px; border: 2px solid #1c1917;
    }
    .meta { font-size: 1.05rem; font-weight: 800; color: #57534e; margin-bottom: 6px; }
    .kind-badge {
      display: inline-block; padding: 3px 10px; border-radius: 8px; font-size: 0.85rem;
      font-weight: 900; background: #fef3c7; color: #92400e; border: 1.5px solid #d97706; margin-bottom: 8px;
    }
    .prompt-text { font-size: clamp(2rem, 4vw, 2.85rem); font-weight: 900; color: #1c1917; line-height: 1.28; }
    .tailo { font-size: 1rem; color: #78716c; margin-top: 6px; font-weight: 700; }
    .hint { font-size: 0.9rem; color: #57534e; margin-top: 8px; }
    .controls { display: grid; grid-template-columns: 1.3fr 1fr 1.2fr; gap: 12px; }
    .btn {
      font-family: inherit; cursor: pointer; min-height: 60px; border-radius: 14px;
      border: 2.5px solid #1c1917; font-size: 1.15rem; font-weight: 900;
      box-shadow: 3px 3px 0 #1c1917; display: flex; align-items: center; justify-content: center; gap: 8px;
    }
    .btn:active:not(:disabled) { transform: translate(2px, 2px); box-shadow: 1px 1px 0 #1c1917; }
    .btn:disabled { opacity: 0.4; cursor: not-allowed; box-shadow: none; }
    .btn-rec { background: #dc2626; color: #fff; }
    .btn-rec.recording { background: #991b1b; animation: pulse 1s infinite; }
    @keyframes pulse { 0%,100% { box-shadow: 0 0 0 0 rgba(220,38,38,0.5); } 50% { box-shadow: 0 0 0 10px rgba(220,38,38,0); } }
    .btn-play { background: #e0f2fe; color: #0c4a6e; }
    .btn-save { background: #15803d; color: #fff; }
    .sub-row { display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
    .status { font-weight: 800; font-size: 0.98rem; color: #0f766e; min-height: 1.4em; }
    .dots { display: flex; flex-wrap: wrap; gap: 6px; }
    .dot {
      padding: 4px 10px; border-radius: 8px; border: 1.5px solid #cbd5e1;
      background: #f8fafc; font-size: 0.82rem; font-weight: 800; cursor: pointer;
    }
    .dot.cur { border-color: #c2410c; background: #ffedd5; color: #9a3412; }
    .dot.done { border-color: #15803d; background: #dcfce7; color: #166534; }
    @media (max-width: 680px) {
      .card { grid-template-columns: 1fr; text-align: center; }
      .card img { margin: 0 auto; width: 180px; height: 180px; }
      .controls { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <div class="wrap">
    <div class="head">
      <h1>🎙️ 台語一鍵錄音室</h1>
      <div class="mode-bar">
        <select class="pill" id="unitSelect"></select>
        <button class="pill" id="modeAll">台語單詞＋造句（24 段）</button>
        <button class="pill active" id="modeSent">只錄台語造句（12 句）</button>
      </div>
    </div>

    <div class="card" id="promptCard"></div>

    <div class="controls">
      <button class="btn btn-rec" id="recBtn">🔴 開始錄音（空白鍵）</button>
      <button class="btn btn-play" id="playNewBtn" disabled>▶ 試聽剛剛錄的</button>
      <button class="btn btn-save" id="saveBtn" disabled>✅ 存檔，下一句（Enter）</button>
    </div>

    <div class="sub-row">
      <div style="display:flex;gap:8px;flex-wrap:wrap;">
        <button class="pill" id="prevBtn">⬅ 上一題</button>
        <button class="pill" id="playOldBtn">🔊 聽目前存檔版本</button>
        <button class="pill" id="nextBtn">跳過 / 下一題 ➡</button>
      </div>
      <div class="status" id="statusEl">按「開始錄音」或空白鍵即可開始（照自己最自然的台語唸就好！）</div>
    </div>

    <div class="dots" id="dotsEl"></div>
  </div>

  <script>
    const UNITS = __UNITS_JSON__;
    const params = new URLSearchParams(location.search);
    let unitKey = UNITS[params.get('unit')] ? params.get('unit') : 'common';
    let mode = 'all';
    let tasks = [];
    let idx = 0;
    const savedSet = new Set();

    let mediaRecorder = null;
    let chunks = [];
    let recordedBlob = null;
    let recordedUrl = '';
    let recTimer = null;
    let recStartTs = 0;
    let isRecording = false;

    const unitSelect = document.getElementById('unitSelect');
    const promptCard = document.getElementById('promptCard');
    const recBtn = document.getElementById('recBtn');
    const playNewBtn = document.getElementById('playNewBtn');
    const saveBtn = document.getElementById('saveBtn');
    const playOldBtn = document.getElementById('playOldBtn');
    const statusEl = document.getElementById('statusEl');
    const dotsEl = document.getElementById('dotsEl');

    Object.entries(UNITS).forEach(([k, u]) => {
      const opt = document.createElement('option');
      opt.value = k;
      opt.textContent = u.title;
      if (k === unitKey) opt.selected = true;
      unitSelect.appendChild(opt);
    });

    function buildTasks() {
      const items = UNITS[unitKey].items;
      tasks = [];
      items.forEach((it) => {
        if (mode === 'all' || unitKey === 'common') {
          tasks.push({
            unit: unitKey,
            file: it.slug + '_tw.mp3',
            kind: unitKey === 'common' ? '共用台語測驗提示音' : '台語單詞',
            label: it.zhWord + (unitKey === 'common' ? '' : '（詞）'),
            zhRef: '中文說明：' + it.zhSent,
            prompt: it.twSent,
            tailo: it.twSentTailo,
            img: unitKey === 'common' ? '/images/food/rice.jpg' : ('/images/' + unitKey + '/' + it.slug + '.jpg')
          });
          if (unitKey === 'common') return;
        }
        tasks.push({
          unit: unitKey,
          file: it.slug + '_tw_sent.mp3',
          kind: '台語造句',
          label: it.zhWord,
          zhRef: '中文對照：' + it.zhWord + ' — ' + it.zhSent,
          prompt: it.twSent,
          tailo: it.twSentTailo,
          img: '/images/' + unitKey + '/' + it.slug + '.jpg'
        });
      });
      idx = 0;
      render();
    }

    function clearRecording() {
      recordedBlob = null;
      if (recordedUrl) { URL.revokeObjectURL(recordedUrl); recordedUrl = ''; }
      playNewBtn.disabled = true;
      saveBtn.disabled = true;
    }

    function render() {
      clearRecording();
      const t = tasks[idx];
      const keyId = t.unit + '/' + t.file;
      const doneTag = savedSet.has(keyId) ? ' ✅ 已錄製覆蓋' : '';
      promptCard.innerHTML = `
        <img src="${t.img}" alt="">
        <div>
          <span class="kind-badge">${idx + 1} / ${tasks.length} · ${t.kind}${doneTag}</span>
          <div class="meta">${t.zhRef}</div>
          <div class="prompt-text">「${t.prompt}」</div>
          <div class="tailo">參考羅馬字：${t.tailo}</div>
          <div class="hint">💡 照您平常最自然的台語唸出來即可，存檔時會自動去頭尾空白並調整音量。</div>
        </div>
      `;
      dotsEl.innerHTML = tasks.map((x, i) => {
        const xKey = x.unit + '/' + x.file;
        return `<button class="dot${i === idx ? ' cur' : ''}${savedSet.has(xKey) ? ' done' : ''}" data-i="${i}">${i + 1}. ${x.label}${savedSet.has(xKey) ? ' ✓' : ''}</button>`;
      }).join('');
      dotsEl.querySelectorAll('.dot').forEach(b => {
        b.addEventListener('click', () => { idx = Number(b.dataset.i); render(); });
      });
    }

    async function toggleRecord() {
      if (isRecording && mediaRecorder) {
        mediaRecorder.stop();
        return;
      }
      try {
        const stream = await navigator.mediaDevices.getUserMedia({
          audio: { noiseSuppression: true, echoCancellation: true, autoGainControl: true }
        });
        chunks = [];
        const mime = MediaRecorder.isTypeSupported('audio/webm;codecs=opus')
          ? 'audio/webm;codecs=opus'
          : (MediaRecorder.isTypeSupported('audio/mp4') ? 'audio/mp4' : '');
        mediaRecorder = mime ? new MediaRecorder(stream, { mimeType: mime }) : new MediaRecorder(stream);
        mediaRecorder.ondataavailable = (e) => { if (e.data && e.data.size > 0) chunks.push(e.data); };
        mediaRecorder.onstop = () => {
          stream.getTracks().forEach(tr => tr.stop());
          isRecording = false;
          clearInterval(recTimer);
          recBtn.classList.remove('recording');
          recBtn.textContent = '🔴 重新錄音（空白鍵）';
          recordedBlob = new Blob(chunks, { type: mediaRecorder.mimeType || 'audio/webm' });
          recordedUrl = URL.createObjectURL(recordedBlob);
          playNewBtn.disabled = false;
          saveBtn.disabled = false;
          statusEl.textContent = '錄音完成！（存檔時會自動濾除頭尾滑鼠點擊聲）';
        };
        recBtn.disabled = true;
        statusEl.textContent = '⏳ 避開滑鼠點擊聲…';
        // Wait 240ms after mouse/key press before starting capture so click sound is never recorded
        setTimeout(() => {
          recBtn.disabled = false;
          mediaRecorder.start();
          isRecording = true;
          recStartTs = Date.now();
          recBtn.classList.add('recording');
          recBtn.textContent = '⏹ 停止錄音（0.0s）';
          statusEl.textContent = '🎙️ 錄音中…請自然唸出！唸完停半秒再按停止';
          recTimer = setInterval(() => {
            const sec = ((Date.now() - recStartTs) / 1000).toFixed(1);
            recBtn.textContent = `⏹ 停止錄音（${sec}s）`;
          }, 100);
        }, 240);
      } catch (err) {
        recBtn.disabled = false;
        statusEl.textContent = '❌ 無法存取麥克風：請允許瀏覽器使用麥克風權限。';
      }
    }

    async function saveAndNext() {
      if (!recordedBlob) return;
      const t = tasks[idx];
      saveBtn.disabled = true;
      statusEl.textContent = '⏳ 正在修剪靜音並轉成 MP3…';
      try {
        const resp = await fetch('/api/save?unit=' + encodeURIComponent(t.unit) + '&file=' + encodeURIComponent(t.file), {
          method: 'POST',
          headers: { 'Content-Type': recordedBlob.type || 'application/octet-stream' },
          body: recordedBlob
        });
        const data = await resp.json();
        if (!data.ok) throw new Error(data.error || '儲存失敗');
        savedSet.add(t.unit + '/' + t.file);
        statusEl.textContent = `✅ 已存檔 ${t.unit}/${t.file}（${data.duration}s, ${data.sizeKB}KB）！`;
        if (idx < tasks.length - 1) {
          idx++;
          render();
        } else {
          render();
          statusEl.textContent = '🎉 本單元全部錄完存檔了！';
        }
      } catch (e) {
        statusEl.textContent = '❌ 存檔失敗：' + e.message;
        saveBtn.disabled = false;
      }
    }

    unitSelect.addEventListener('change', () => { unitKey = unitSelect.value; buildTasks(); });
    recBtn.addEventListener('click', toggleRecord);
    playNewBtn.addEventListener('click', () => { if (recordedUrl) new Audio(recordedUrl).play(); });
    playOldBtn.addEventListener('click', () => {
      const t = tasks[idx];
      new Audio('/audio/' + t.unit + '/' + t.file + '?t=' + Date.now()).play();
    });
    saveBtn.addEventListener('click', saveAndNext);
    document.getElementById('prevBtn').addEventListener('click', () => { if (idx > 0) { idx--; render(); } });
    document.getElementById('nextBtn').addEventListener('click', () => { if (idx < tasks.length - 1) { idx++; render(); } });
    document.getElementById('modeSent').addEventListener('click', () => {
      mode = 'sent';
      document.getElementById('modeSent').classList.add('active');
      document.getElementById('modeAll').classList.remove('active');
      buildTasks();
    });
    document.getElementById('modeAll').addEventListener('click', () => {
      mode = 'all';
      document.getElementById('modeAll').classList.add('active');
      document.getElementById('modeSent').classList.remove('active');
      buildTasks();
    });

    document.addEventListener('keydown', (e) => {
      if (e.target.tagName === 'SELECT') return;
      if (e.code === 'Space') { e.preventDefault(); toggleRecord(); }
      else if (e.code === 'Enter' && !saveBtn.disabled) { e.preventDefault(); saveAndNext(); }
    });

    buildTasks();
  </script>
</body>
</html>
"""


class StudioHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def _send(self, code: int, content: bytes, ctype: str):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path in ("/", "/index.html"):
            page = HTML_PAGE.replace("__UNITS_JSON__", json.dumps(UNITS, ensure_ascii=False))
            self._send(200, page.encode("utf-8"), "text/html; charset=utf-8")
            return
        m_img = re.match(r"^/images/([a-z0-9_]+)/([a-z0-9_]+\.jpg)$", parsed.path)
        if m_img and m_img.group(1) in UNITS:
            p = ROOT / "images" / m_img.group(1) / m_img.group(2)
            if p.is_file():
                self._send(200, p.read_bytes(), "image/jpeg")
                return
        m_aud = re.match(r"^/audio/([a-z0-9_]+)/([a-z0-9_]+\.mp3)$", parsed.path)
        if m_aud and m_aud.group(1) in UNITS:
            p = ROOT / "audio" / m_aud.group(1) / m_aud.group(2)
            if p.is_file():
                self._send(200, p.read_bytes(), "audio/mpeg")
                return
        self._send(404, b"Not found", "text/plain")

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path != "/api/save":
            self._send(404, b'{"ok":false,"error":"not found"}', "application/json")
            return
        qs = urllib.parse.parse_qs(parsed.query)
        unit = (qs.get("unit") or ["food"])[0]
        fname = (qs.get("file") or [""])[0]
        if unit not in UNITS or not re.match(r"^[a-z0-9_]+\.mp3$", fname):
            self._send(400, b'{"ok":false,"error":"invalid unit or filename"}', "application/json")
            return
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0 or length > 10 * 1024 * 1024:
            self._send(400, b'{"ok":false,"error":"empty or too large"}', "application/json")
            return
        raw_bytes = self.rfile.read(length)
        out_dir = ROOT / "audio" / unit
        out_dir.mkdir(parents=True, exist_ok=True)
        dst = out_dir / fname
        with tempfile.TemporaryDirectory() as td:
            in_file = pathlib.Path(td) / "rec.webm"
            in_file.write_bytes(raw_bytes)
            # Probe raw duration so we can cleanly trim the last 0.18s (stop mouse-click) before silence trim
            try:
                raw_dur = float(subprocess.check_output(
                    ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(in_file)],
                    text=True,
                ).strip())
            except Exception:
                raw_dur = 0.0
            trim_end = f"atrim=end={max(0.4, raw_dur - 0.18):.2f},asetpts=PTS-STARTPTS," if raw_dur > 0.7 else ""
            af = (
                f"{trim_end}"
                "highpass=f=80,"
                "silenceremove=start_periods=1:start_silence=0.06:start_threshold=-40dB,"
                "areverse,"
                "silenceremove=start_periods=1:start_silence=0.08:start_threshold=-40dB,"
                "afade=t=in:st=0:d=0.04,"
                "areverse,"
                "afade=t=in:st=0:d=0.02,"
                "loudnorm=I=-16:TP=-1.5:LRA=11"
            )
            try:
                subprocess.run(
                    ["ffmpeg", "-y", "-i", str(in_file), "-af", af, "-ac", "1", "-ar", "24000", "-b:a", "96k", str(dst)],
                    check=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                dur_out = subprocess.check_output(
                    ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(dst)],
                    text=True,
                ).strip()
                dur = round(float(dur_out), 1)
                size_kb = max(1, dst.stat().st_size // 1024)
                print(f"  [SAVED] {unit}/{fname} ({dur}s, {size_kb}KB)", flush=True)
                resp = json.dumps({"ok": True, "duration": dur, "sizeKB": size_kb}).encode("utf-8")
                self._send(200, resp, "application/json")
            except Exception as e:
                resp = json.dumps({"ok": False, "error": str(e)}).encode("utf-8")
                self._send(500, resp, "application/json")


if __name__ == "__main__":
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", PORT), StudioHandler) as httpd:
        print(f"🎙️ 台語一鍵錄音室已啟動：http://localhost:{PORT}", flush=True)
        httpd.serve_forever()
