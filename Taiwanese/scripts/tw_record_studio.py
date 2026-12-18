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
    "places": {
        "title": "單元 04：台灣地名與世界國家",
        "items": [
            {"slug": "taichung", "zhWord": "台中", "zhSent": "台中天氣溫暖，太陽餅香酥又好吃。", "twWord": "台中", "tailo": "Tâi-tiong", "twSent": "台中天氣足溫暖，太陽餅芳酥閣好食。", "twSentTailo": "Tâi-tiong thinn-khì tsiok un-luán, thài-iông-piánn phang-soo koh hó-tsia̍h."},
            {"slug": "kaohsiung", "zhWord": "高雄", "zhSent": "高雄港灣風景很美，大家熱情又親切。", "twWord": "高雄", "tailo": "Ko-hiông", "twSent": "高雄海港風景足媠，逐家熱情閣親切。", "twSentTailo": "Ko-hiông hái-káng hong-kíng tsiok suí, ta̍k-ke jia̍t-tsîng koh tshin-tshiat."},
            {"slug": "hsinchu", "zhWord": "新竹", "zhSent": "新竹的米粉和貢丸湯，吃了真滿足。", "twWord": "新竹", "tailo": "Sin-tik", "twSent": "新竹的米粉參貢丸湯，食了足滿足。", "twSentTailo": "Sin-tik ê bí-hún tsham kòng-uân-thng, tsia̍h liáu tsiok buán-tsiok."},
            {"slug": "tainan", "zhWord": "台南", "zhSent": "台南古蹟多、美食也多，逛起來好快樂。", "twWord": "台南", "tailo": "Tâi-lâm", "twSent": "台南古蹟濟、好食的嘛濟，踅起來足歡喜。", "twSentTailo": "Tâi-lâm kóo-tsik tsē, hó-tsia̍h ê mā tsē, se̍h khí-lâi tsiok huann-hí."},
            {"slug": "gangshan", "zhWord": "岡山", "zhSent": "去岡山吃一鍋熱騰騰的羊肉爐，身體好暖和。", "twWord": "岡山", "tailo": "Kong-san", "twSent": "去岡山食一鍋燒滾滾的羊肉爐，身軀足溫暖。", "twSentTailo": "Khì Kong-san tsia̍h tsi̍t ko sio-kún-kún ê iûnn-bah-lôo, sin-khu tsiok un-luán."},
            {"slug": "taipei", "zhWord": "台北", "zhSent": "去台北看台北一零一，城市好熱鬧。", "twWord": "台北", "tailo": "Tâi-pak", "twSent": "去台北看台北一零一，城市足鬧熱。", "twSentTailo": "Khì Tâi-pak khuànn Tâi-pak it-lîng-it, siânn-tshī tsiok lāu-jia̍t."},
            {"slug": "hualien", "zhWord": "花蓮", "zhSent": "花蓮好山好水，去走走心情最放鬆。", "twWord": "花蓮", "tailo": "Hua-liân", "twSent": "花蓮好山好水，去行行心情上輕鬆。", "twSentTailo": "Hua-liân hó-suann hó-tsuí, khì kiânn-kiânn sim-tsîng siōng khin-sang."},
            {"slug": "japan", "zhWord": "日本", "zhSent": "春天去日本賞櫻花，風景真是美極了。", "twWord": "日本", "tailo": "Ji̍t-pún", "twSent": "春天去日本看櫻花，風景實在媠甲無話講。", "twSentTailo": "Tshun-thinn khì Ji̍t-pún khuànn ing-hue, hong-kíng si̍t-tsāi suí kah bô uē kóng."},
            {"slug": "korea", "zhWord": "韓國", "zhSent": "去韓國逛街吃美食，每天都玩得好開心。", "twWord": "韓國", "tailo": "Hân-kok", "twSent": "去韓國踅街食好料，逐工攏耍甲足歡喜。", "twSentTailo": "Khì Hân-kok se̍h-ke tsia̍h hó-liāu, ta̍k-kang lóng sńg kah tsiok huann-hí."},
            {"slug": "usa", "zhWord": "美國", "zhSent": "美國有好多壯觀的國家公園，令人大開眼界。", "twWord": "美國", "tailo": "Bí-kok", "twSent": "美國有足濟壯觀的風景，予人足開眼界。", "twSentTailo": "Bí-kok ū tsiok tsē tsòng-kuan ê hong-kíng, hōo lâng tsiok khui gán-kài."},
            {"slug": "france", "zhWord": "法國", "zhSent": "法國的巴黎鐵塔好浪漫，真想去看看。", "twWord": "法國", "tailo": "Huat-kok", "twSent": "法國的巴黎鐵塔足浪漫，真想欲去看看咧。", "twSentTailo": "Huat-kok ê Pa-lê thih-thah tsiok lōng-bān, tsin siūnn-beh khì khuànn-khuànn leh."},
            {"slug": "taiwan", "zhWord": "台灣", "zhSent": "台灣是我們最溫暖的家，處處充滿人情味。", "twWord": "台灣", "tailo": "Tâi-uân", "twSent": "臺灣是咱上溫暖的厝，逐位攏滿滿人情味。", "twSentTailo": "Tâi-uân sī lán siōng un-luán ê tshù, ta̍k uī lóng muá-muá jîn-tsîng-bī."},
        ],
    },
    "jobs": {
        "title": "單元 05：各行各業",
        "items": [
            {"slug": "doctor", "zhWord": "醫生", "zhSent": "醫生親切又細心，照顧大家的健康。", "twWord": "醫生", "tailo": "i-sing", "twSent": "醫生親切閣細膩，照顧逐家的健康。", "twSentTailo": "I-sing tshin-tshiat koh sè-jī, tsiàu-kòo ta̍k-ke ê kiān-khong."},
            {"slug": "nurse", "zhWord": "護士", "zhSent": "護士小姐溫柔有耐心，讓人好安心。", "twWord": "護士", "tailo": "hōo-sū", "twSent": "護士小姐溫柔有耐心，予人足安心。", "twSentTailo": "Hōo-sū sió-tsiá un-jiû ū nāi-sim, hōo lâng tsiok an-sim."},
            {"slug": "teacher", "zhWord": "老師", "zhSent": "老師用心教學生，是最令人敬佩的工作。", "twWord": "老師", "tailo": "lāu-su", "twSent": "老師用心教學生，是上予人敬佩的頭路。", "twSentTailo": "Lāu-su iōng-sim kà ha̍k-sing, sī siōng hōo lâng kìng-puē ê thâu-lōo."},
            {"slug": "police", "zhWord": "警察", "zhSent": "警察每天保護大家，讓社會平平安安。", "twWord": "警察", "tailo": "kíng-tshat", "twSent": "警察逐工保護逐家，予社會平平安安。", "twSentTailo": "Kíng-tshat ta̍k-kang pó-hōo ta̍k-ke, hōo siā-huē pîng-pîng-an-an."},
            {"slug": "chef", "zhWord": "廚師", "zhSent": "廚師手藝真好，煮出來的菜色香味俱全。", "twWord": "總舖師", "tailo": "tsóng-phòo-sai", "twSent": "總舖師手藝足好，煮出來的菜芳閣好食。", "twSentTailo": "Tsóng-phòo-sai tshiú-gē tsiok hó, tsú tshut-lâi ê tshài phang koh hó-tsia̍h."},
            {"slug": "driver", "zhWord": "司機", "zhSent": "公車司機穩穩開車，平安送大家回家。", "twWord": "運將", "tailo": "ùn-tsiàng", "twSent": "公車運將穩穩駛車，平安送逐家轉去厝。", "twSentTailo": "Kong-tshia ùn-tsiàng ún-ún sái-tshia, pîng-an sàng ta̍k-ke tńg-khì tshù."},
            {"slug": "farmer", "zhWord": "農夫", "zhSent": "農夫辛苦種出香甜的稻米和蔬果，真感謝。", "twWord": "作穡人", "tailo": "tsoh-sit-lâng", "twSent": "作穡人辛苦種出芳甜的米參菜，足感謝。", "twSentTailo": "Tsoh-sit-lâng sin-khóo tsìng tshut phang-tinn ê bí tsham tshài, tsiok kám-siā."},
            {"slug": "postman", "zhWord": "郵差", "zhSent": "郵差風雨無阻送信來，帶來家人的好消息。", "twWord": "郵差", "tailo": "iû-tshe", "twSent": "郵差風雨無阻送信來，帶來家人的好消息。", "twSentTailo": "Iû-tshe hong-ú bû-tsóo sàng-sìn lâi, tuà-lâi ke-lâng ê hó siau-sit."},
            {"slug": "barber", "zhWord": "理髮師", "zhSent": "理髮師幫我剪了清爽的新髮型，看起來好年輕。", "twWord": "剃頭師傅", "tailo": "thì-thâu sai-hū", "twSent": "剃頭師傅替我剪清爽的新頭毛，看起來足少年。", "twSentTailo": "Thì-thâu sai-hū thè guá tsián tshing-sóng ê sin thâu-mn̂g, khuànn khí-lâi tsiok siàu-liân."},
            {"slug": "firefighter", "zhWord": "消防員", "zhSent": "消防員勇敢又熱心，總是第一時間幫忙救難。", "twWord": "消防員", "tailo": "siau-hông-uân", "twSent": "消防員勇敢閣熱心，攏第一時間來鬥相共。", "twSentTailo": "Siau-hông-uân ióng-kám koh jia̍t-sim, lóng tē-it sî-kan lâi tàu-sann-kāng."},
            {"slug": "boss", "zhWord": "老闆", "zhSent": "市場的老闆總是笑臉迎人，做生意很實在。", "twWord": "頭家", "tailo": "thâu-ke", "twSent": "菜市的頭家攏笑咪咪，做生理足實在。", "twSentTailo": "Tshài-tshī ê thâu-ke lóng tshiò-bi-bi, tsò-sing-lí tsiok si̍t-tsāi."},
            {"slug": "engineer", "zhWord": "工程師", "zhSent": "工程師設計好用的科技產品，讓生活越來越方便。", "twWord": "工程師", "tailo": "kang-tîng-su", "twSent": "工程師設計好用的科技，予生活愈來愈方便。", "twSentTailo": "Kang-tîng-su siat-kè hó-iōng ê kho-ki, hōo sing-ua̍h jú-lâi-jú hong-piān."},
        ],
    },
    "seafood": {
        "title": "單元 06：各式海鮮",
        "items": [
            {"slug": "shrimp", "zhWord": "蝦子", "zhSent": "川燙白蝦鮮甜又彈牙，大家都愛吃。", "twWord": "蝦仔", "tailo": "hê-á", "twSent": "煠白蝦仔鮮甜閣脆口，逐家攏愛食。", "twSentTailo": "Sa̍h pe̍h-hê-á tshinn-tinn koh tshè-kháu, ta̍k-ke lóng ài tsia̍h."},
            {"slug": "crab", "zhWord": "螃蟹", "zhSent": "秋天的螃蟹肥美鮮甜，吃起來真享受。", "twWord": "紅蟳", "tailo": "âng-tsîm", "twSent": "秋天的紅蟳肥美鮮甜，食起來足享受。", "twSentTailo": "Tshiu-thinn ê âng-tsîm puî-bí tshinn-tinn, tsia̍h khí-lâi tsiok hiáng-siū."},
            {"slug": "clam", "zhWord": "蛤蜊", "zhSent": "薑絲蛤蜊湯清甜好喝，暖胃又舒服。", "twWord": "蜊仔", "tailo": "lâ-á", "twSent": "薑絲蜊仔湯清甜好啉，暖胃閣四序。", "twSentTailo": "Kiunn-si lâ-á thng tshing-tinn hó-lim, luán-uī koh sù-sī."},
            {"slug": "oyster", "zhWord": "蚵仔", "zhSent": "台灣夜市熱騰騰的蚵仔煎，真是人間美味。", "twWord": "蚵仔", "tailo": "ô-á", "twSent": "臺灣夜市燒滾滾的蚵仔煎，實在足好食。", "twSentTailo": "Tâi-uân iā-tshī sio-kún-kún ê ô-á-tsian, si̍t-tsāi tsiok hó-tsia̍h."},
            {"slug": "squid", "zhWord": "透抽", "zhSent": "新鮮透抽清脆爽口，簡單川燙就很好吃。", "twWord": "透抽", "tailo": "thàu-thiu", "twSent": "新鮮透抽脆口閣鮮甜，簡單煠就足好食。", "twSentTailo": "Sin-sian thàu-thiu tshè-kháu koh tshinn-tinn, kán-tan sa̍h tiō tsiok hó-tsia̍h."},
            {"slug": "salmon", "zhWord": "鮭魚", "zhSent": "香煎鮭魚營養又豐富，對身體很好喔。", "twWord": "鮭魚", "tailo": "kui-hî", "twSent": "芳煎鮭魚營養閣豐富，對身軀足好喔。", "twSentTailo": "Phang-tsian kui-hî îng-ióng koh hong-hù, tuì sin-khu tsiok hó ooh."},
            {"slug": "milkfish", "zhWord": "虱目魚", "zhSent": "台南的虱目魚肚粥鮮美暖心，百吃不膩。", "twWord": "虱目魚", "tailo": "sat-ba̍k-hî", "twSent": "台南的虱目魚肚糜鮮美暖心，食袂厭。", "twSentTailo": "Tâi-lâm ê sat-ba̍k-hî-tōo muê tshinn-bí luán-sim, tsia̍h bē ià."},
            {"slug": "tilapia", "zhWord": "吳郭魚", "zhSent": "紅燒吳郭魚肉質鮮嫩，配白飯可以吃兩碗。", "twWord": "吳郭魚", "tailo": "gôo-kueh-hî", "twSent": "紅燒吳郭魚肉足幼，配白飯會當食兩碗。", "twSentTailo": "Âng-sio gôo-kueh-hî bah tsiok iù, phuè pe̍h-pn̄g ē-tàng tsia̍h nn̄g uánn."},
            {"slug": "scallop", "zhWord": "干貝", "zhSent": "香煎大干貝鮮甜多汁，過年圍爐最受歡迎。", "twWord": "干貝", "tailo": "kan-puè", "twSent": "芳煎大干貝鮮甜多汁，過年圍爐上受歡迎。", "twSentTailo": "Phang-tsian tuā kan-puè tshinn-tinn to-tsiap, kuè-nî uî-lôo siōng siū huan-gîng."},
            {"slug": "lobster", "zhWord": "龍蝦", "zhSent": "辦桌端出大龍蝦，全家看了都開心歡呼。", "twWord": "龍蝦", "tailo": "lîng-hê", "twSent": "辦桌端出大龍蝦，規家伙仔看了攏足歡喜。", "twSentTailo": "Pān-toh tuan tshut tuā lîng-hê, kui-ke-hué-á khuànn liáu lóng tsiok huann-hí."},
            {"slug": "eel", "zhWord": "鰻魚", "zhSent": "烤得金黃香嫩的鰻魚飯，吃了元氣滿滿。", "twWord": "鰻魚", "tailo": "muâ-hî", "twSent": "烘甲金黃芳幼的鰻魚飯，食了元氣滿滿。", "twSentTailo": "Hang kah kim-n̂g phang-iù ê muâ-hî pn̄g, tsia̍h liáu guân-khì muá-muá."},
            {"slug": "kelp", "zhWord": "海帶", "zhSent": "海帶排骨湯清爽營養，每天喝都很健康。", "twWord": "海帶", "tailo": "hái-tuà", "twSent": "海帶排骨湯清爽營養，逐工啉攏足健康。", "twSentTailo": "Hái-tuà pâi-kut thng tshing-sóng îng-ióng, ta̍k-kang lim lóng tsiok kiān-khong."},
        ],
    },
    "time": {
        "title": "單元 07：日常時間用語",
        "items": [
            {"slug": "today", "zhWord": "今天", "zhSent": "今天天氣真好，心情很愉快。", "twWord": "今仔日", "tailo": "kin-á-ji̍t", "twSent": "今仔日天氣足好，心情足輕鬆。", "twSentTailo": "Kin-á-ji̍t thinn-khì tsiok hó, sim-tsîng tsiok khin-sang."},
            {"slug": "tomorrow", "zhWord": "明天", "zhSent": "明天我們一起去公園散步吧。", "twWord": "明仔載", "tailo": "bîn-á-tsài", "twSent": "明仔載咱做伙去公園散步喔。", "twSentTailo": "Bîn-á-tsài lán tsò-hué khì kong-hn̂g sàn-pōo ooh."},
            {"slug": "yesterday", "zhWord": "昨天", "zhSent": "昨天我和好朋友喝茶聊天很開心。", "twWord": "昨昏", "tailo": "tsa-hng", "twSent": "昨昏我參好朋友啉茶開講足歡喜。", "twSentTailo": "Tsa-hng guá tsham hó-pîng-iú lim-tê khai-káng tsiok huann-hí."},
            {"slug": "morning", "zhWord": "早上", "zhSent": "早上吃頓營養的早餐最有精神。", "twWord": "透早", "tailo": "thàu-tsá", "twSent": "透早食一頓營養的早頓上好精神。", "twSentTailo": "Thàu-tsá tsia̍h tsi̍t tǹg îng-ióng ê tsá-tǹg siōng hó tsing-sîn."},
            {"slug": "noon", "zhWord": "中午", "zhSent": "中午陽光暖洋洋的，吃飽真滿足。", "twWord": "中晝", "tailo": "tiong-tàu", "twSent": "中晝日頭燒暖暖，食飽足滿足。", "twSentTailo": "Tiong-tàu ji̍t-thâu sio-luán-luán, tsia̍h-pá tsiok buán-tsiok."},
            {"slug": "evening", "zhWord": "晚上", "zhSent": "晚上全家團圓聊天最幸福。", "twWord": "暗時", "tailo": "àm-sî", "twSent": "暗時規家伙仔做伙開講上幸福。", "twSentTailo": "Àm-sî kui-ke-hué-á tsò-hué khai-káng siōng hīng-hok."},
            {"slug": "week", "zhWord": "星期", "zhSent": "一個星期有七天，天天都平安。", "twWord": "禮拜", "tailo": "lé-pài", "twSent": "一個禮拜有七工，工工攏平安。", "twSentTailo": "Tsi̍t ê lé-pài ū tshit kang, kang-kang lóng pîng-an."},
            {"slug": "weekend", "zhWord": "週末", "zhSent": "週末和家人去郊外踏青真快樂。", "twWord": "週末", "tailo": "tsiu-bua̍t", "twSent": "週末參家伙仔去郊外𨑨迌足歡喜。", "twSentTailo": "Tsiu-bua̍t tsham ke-hué-á khì kau-guā tshit-thô tsiok huann-hí."},
            {"slug": "month", "zhWord": "一個月", "zhSent": "一個月過得很快，月亮又圓了。", "twWord": "一個月", "tailo": "tsi̍t kò gue̍h", "twSent": "一個月過甲足緊，月娘閣圓矣。", "twSentTailo": "Tsi̍t kò gue̍h kuè kah tsiok kín, gue̍h-niû koh înn ah."},
            {"slug": "year", "zhWord": "一年", "zhSent": "祝大家新的一年健康又平安。", "twWord": "一年", "tailo": "tsi̍t nî", "twSent": "祝福逐家新的一年健康閣平安。", "twSentTailo": "Tsiok-hok ta̍k-ke sin ê tsi̍t nî kiān-khong koh pîng-an."},
            {"slug": "now", "zhWord": "現在", "zhSent": "把握現在，每一刻都很珍貴。", "twWord": "這馬", "tailo": "tsit-má", "twSent": "把握這馬，每一分鐘攏足寶貴。", "twSentTailo": "Pá-ak tsit-má, muí tsi̍t hun-tsing lóng tsiok pó-kuì."},
            {"slug": "everyday", "zhWord": "每天", "zhSent": "每天早起散步，身體越來越硬朗。", "twWord": "逐工", "tailo": "ta̍k-kang", "twSent": "逐工早起散步，身軀愈來愈勇健。", "twSentTailo": "Ta̍k-kang tsá-khí sàn-pōo, sin-khu jú-lâi-jú ióng-kiānn."},
        ],
    },
    "physio": {
        "title": "單元 08：物理治療常用語",
        "items": [
            {"slug": "where_hurt", "zhWord": "哪裡不舒服", "zhSent": "請問今天哪裡不舒服？可以指給我看嗎？", "twWord": "佗位無爽快", "tailo": "tó-uī bô sóng-khuài", "twSent": "請問今仔日佗位無爽快？會當指予我看無？", "twSentTailo": "Tshiánn-mn̄g kin-á-ji̍t tó-uī bô sóng-khuài? Ē-tàng kí hōo guá khuànn bô?"},
            {"slug": "relax", "zhWord": "放輕鬆", "zhSent": "肩膀放輕鬆，不要用力，交給我喔。", "twWord": "放輕鬆", "tailo": "pàng khin-sang", "twSent": "肩胛頭放輕鬆，毋免出力，交予我喔。", "twSentTailo": "King-kah-thâu pàng khin-sang, m̄-bián tshut-la̍t, kau hōo guá ooh."},
            {"slug": "deep_breath", "zhWord": "深呼吸", "zhSent": "吸氣、慢慢吐氣，跟著我一起深呼吸。", "twWord": "深深喘氣", "tailo": "tshim-tshim tshuán-khuì", "twSent": "吸氣、沓沓仔吐氣，綴我做伙深深喘氣。", "twSentTailo": "Khip-khì, ta̍uh-ta̍uh-á thòo-khì, tuè guá tsò-hué tshim-tshim tshuán-khuì."},
            {"slug": "lift_arm", "zhWord": "把手舉起來", "zhSent": "慢慢把手舉起來，舉到覺得舒服的高度就好。", "twWord": "手攑起來", "tailo": "tshiú gia̍h khí-lâi", "twSent": "沓沓仔共手攑起來，攑到感覺四序就好。", "twSentTailo": "Ta̍uh-ta̍uh-á kā tshiú gia̍h khí-lâi, gia̍h kàu kám-kak sù-sī tiō hó."},
            {"slug": "bend_knee", "zhWord": "膝蓋彎起來", "zhSent": "慢慢把膝蓋彎起來，再輕輕伸直，做得很好喔！", "twWord": "跤頭趺彎起來", "tailo": "kha-thâu-u uan khí-lâi", "twSent": "沓沓仔共跤頭趺彎起來，閣輕輕伸直，做甲足好喔！", "twSentTailo": "Ta̍uh-ta̍uh-á kā kha-thâu-u uan khí-lâi, koh khin-khin tshun-ti̍t, tsò kah tsiok hó ooh!"},
            {"slug": "stand_slow", "zhWord": "慢慢站起來", "zhSent": "不急喔，扶好扶手，慢慢站起來。", "twWord": "沓沓仔徛起來", "tailo": "ta̍uh-ta̍uh-á khiā khí-lâi", "twSent": "免趕喔，牽好扶手，沓沓仔徛起來。", "twSentTailo": "Bián kuánn ooh, khan hó hû-tshiú, ta̍uh-ta̍uh-á khiā khí-lâi."},
            {"slug": "walk_slow", "zhWord": "慢慢走", "zhSent": "抬頭看前面，一步一步慢慢走，走得很穩喔！", "twWord": "沓沓仔行", "tailo": "ta̍uh-ta̍uh-á kiânn", "twSent": "頭攑起來看頭前，一步一步沓沓仔行，行甲足穩喔！", "twSentTailo": "Thâu gia̍h khí-lâi khuànn thâu-tsîng, tsi̍t pōo tsi̍t pōo ta̍uh-ta̍uh-á kiânn, kiânn kah tsiok ún ooh!"},
            {"slug": "hot_pack", "zhWord": "熱敷", "zhSent": "我們先熱敷十五分鐘，會暖暖的很舒服喔。", "twWord": "熱敷", "tailo": "jia̍t-hu", "twSent": "咱先熱敷十五分鐘，會燒暖暖足四序喔。", "twSentTailo": "Lán sing jia̍t-hu tsa̍p-gōo hun-tsing, ē sio-luán-luán tsiok sù-sī ooh."},
            {"slug": "ice_pack", "zhWord": "冰敷", "zhSent": "剛扭到可以先冰敷一下，幫助消腫止痛。", "twWord": "冰敷", "tailo": "ping-hu", "twSent": "拄著傷會當先冰敷一下，幫贊消腫止疼。", "twSentTailo": "Tú tio̍h-siong ē-tàng sing ping-hu tsi̍t-ē, pang-tsān siau-tsíng tsí-thiànn."},
            {"slug": "stretch", "zhWord": "拉筋伸展", "zhSent": "拉到有點緊緊的就好，不要拉到痛喔。", "twWord": "伸筋", "tailo": "tshun-kun", "twSent": "伸到有一點仔絚絚就好，毋通伸到會疼喔。", "twSentTailo": "Tshun kàu ū tsi̍t-tiám-á ân-ân tiō hó, m̄-thang tshun kàu ē thiànn ooh."},
            {"slug": "tell_pain", "zhWord": "會痛要說", "zhSent": "如果覺得會痛或不舒服，隨時都要跟我說喔。", "twWord": "會疼愛講", "tailo": "ē thiànn ài kóng", "twSent": "若感覺會疼抑是無爽快，隨時攏愛共我講喔。", "twSentTailo": "Nā kám-kak ē thiànn ia̍h-sī bô sóng-khuài, suî-sî lóng ài kā guá kóng ooh."},
            {"slug": "great_progress", "zhWord": "進步很多", "zhSent": "今天做得超棒，你進步很多喔！回家記得練習。", "twWord": "進步足濟", "tailo": "tsìn-pōo tsiok tsē", "twSent": "今仔日做甲足讚，你進步足濟喔！轉去厝會記得練習。", "twSentTailo": "Kin-á-ji̍t tsò kah tsiok tsán, lí tsìn-pōo tsiok tsē ooh! Tńg-khì tshù ē-kì-tit liān-si̍p."},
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
    let unitKey = UNITS[params.get('unit')] ? params.get('unit') : 'places';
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
