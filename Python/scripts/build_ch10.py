#!/usr/bin/env python3
"""
Build Ch 10: Data Persistence (JSON/CSV) & REST APIs (18 slides).
Zero C/Java/CS prerequisites (AGENTS.md compliant), crisp SVG diagrams,
real Python execution for stdlib/simulation snippets.
"""

from __future__ import annotations

from pathlib import Path
from _deck_builder import (
    cover_slide,
    qa_slide,
    quiz_slide,
    render_runner,
    roadmap_slide,
    scenario_slide,
    split_code_slide,
    summary_slide,
    tip_bar,
    write_deck,
)


def svg_ram_vs_disk() -> str:
    return """<svg viewBox="0 0 920 175" width="100%" style="max-height:170px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
      <defs><marker id="rdarr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 1L10 5L0 9z" fill="#0f766e"/></marker></defs>
      <rect x="16" y="22" width="320" height="130" rx="12" fill="#eef2ff" stroke="#4f46e5" stroke-width="2.2"/>
      <text x="176" y="48" text-anchor="middle" font-size="14" font-weight="900" fill="#312e81">🧠 記憶體（Python 物件 / dict）</text>
      <text x="176" y="74" text-anchor="middle" font-size="12" fill="#334155" font-family="JetBrains Mono,monospace">members = {'M01': 80}</text>
      <text x="176" y="98" text-anchor="middle" font-size="11.5" fill="#4f46e5">⚡ 運算超快，但程式一關就歸零！</text>
      <text x="176" y="132" text-anchor="middle" font-size="11" font-weight="700" fill="#64748b">（需要存檔才能跨次保留）</text>

      <line x1="342" y1="66" x2="574" y2="66" stroke="#0f766e" stroke-width="3" class="flow-dash" marker-end="url(#rdarr)"/>
      <text x="458" y="56" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0f766e">序列化 json.dump() → 寫入檔案</text>
      <line x1="574" y1="108" x2="342" y2="108" stroke="#d97706" stroke-width="3" class="flow-dash" marker-end="url(#rdarr)"/>
      <text x="458" y="128" text-anchor="middle" font-size="11.5" font-weight="800" fill="#b45309">← 反序列化 json.load() 還原物件</text>

      <rect x="582" y="22" width="322" height="130" rx="12" fill="#f0fdfa" stroke="#0f766e" stroke-width="2.2"/>
      <text x="743" y="48" text-anchor="middle" font-size="14" font-weight="900" fill="#115e59">💾 硬碟檔案（JSON / CSV）</text>
      <text x="743" y="74" text-anchor="middle" font-size="12" fill="#334155" font-family="JetBrains Mono,monospace">store_state.json / orders.csv</text>
      <text x="743" y="98" text-anchor="middle" font-size="11.5" fill="#0f766e">✅ 關機、重開、傳給別人都還在！</text>
      <text x="743" y="132" text-anchor="middle" font-size="11" font-weight="700" fill="#64748b">（純文字跨平台標準格式）</text>
    </svg>"""


def svg_http_cycle() -> str:
    return """<svg viewBox="0 0 920 185" width="100%" style="max-height:180px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
      <defs><marker id="htarr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 1L10 5L0 9z" fill="#0f766e"/></marker></defs>
      <rect x="16" y="26" width="230" height="132" rx="12" fill="#eef2ff" stroke="#4f46e5" stroke-width="2.2"/>
      <text x="131" y="54" text-anchor="middle" font-size="14" font-weight="900" fill="#312e81">💻 你的 Python 程式</text>
      <text x="131" y="80" text-anchor="middle" font-size="11.5" fill="#4f46e5" font-family="JetBrains Mono,monospace">requests.get(url,</text>
      <text x="131" y="98" text-anchor="middle" font-size="11.5" fill="#4f46e5" font-family="JetBrains Mono,monospace">  params=..., timeout=5)</text>
      <text x="131" y="136" text-anchor="middle" font-size="11" fill="#475569">（Client 客戶端）</text>

      <line x1="252" y1="66" x2="664" y2="66" stroke="#0f766e" stroke-width="3.2" class="flow-dash" marker-end="url(#htarr)"/>
      <rect x="330" y="34" width="260" height="24" rx="6" fill="#ccfbf1"/>
      <text x="460" y="50" text-anchor="middle" font-size="11.5" font-weight="800" fill="#115e59">HTTP Request（GET 查詢 / POST 送資料）</text>

      <line x1="664" y1="118" x2="252" y2="118" stroke="#d97706" stroke-width="3.2" class="flow-dash" marker-end="url(#htarr)"/>
      <rect x="310" y="128" width="300" height="24" rx="6" fill="#fef3c7"/>
      <text x="460" y="144" text-anchor="middle" font-size="11.5" font-weight="800" fill="#92400e">HTTP Response（狀態碼 200 OK ＋ JSON 資料）</text>

      <rect x="672" y="26" width="232" height="132" rx="12" fill="#f0fdfa" stroke="#0f766e" stroke-width="2.2"/>
      <text x="788" y="54" text-anchor="middle" font-size="14" font-weight="900" fill="#115e59">🌐 遠端 API 伺服器</text>
      <text x="788" y="82" text-anchor="middle" font-size="11.5" fill="#334155">氣象局 / 政府開放資料</text>
      <text x="788" y="102" text-anchor="middle" font-size="11.5" fill="#334155">金流 / AI 模型服務</text>
      <text x="788" y="136" text-anchor="middle" font-size="11" fill="#0f766e" font-weight="700">回傳結構化 JSON</text>
    </svg>"""


def build():
    slides = []

    # P.01 Cover
    slides.append(
        cover_slide(
            "CH 10",
            "資料持久化與網路 API 串接：連上真實世界",
            "JSON Serialization · CSV DictReader · HTTP GET/POST · requests · Timeout & Retry · Ch 09 Persistence",
            "前面九章的資料都只活在記憶體裡，程式一關就歸零！本章帶你用 <strong>JSON / CSV</strong> 讓資料永久保存（幫 Ch 09 咖啡廳系統加上存檔功能），並學會用 <strong>HTTP REST API ＋ <code>requests</code></strong> 抓取網路即時公開資料與防呆重試！",
        )
    )

    # P.02 Roadmap
    slides.append(
        roadmap_slide(
            "Ch 10",
            18,
            [
                ("bg-mint", "STAGE 1 · JSON 與 CSV 持久化（P.3–6）", "序列化存檔 ＋ 升級 Ch 09 咖啡廳存檔", "搞懂記憶體 vs 硬碟存檔，熟練 <code>json</code>、<code>csv.DictReader</code> 與物件 <code>to_dict/from_dict</code>。"),
                ("bg-sky", "STAGE 2 · HTTP 與 REST API 實戰（P.7–10）", "HTTP 對話原理、requests 與巢狀 JSON", "看懂 GET/POST 與狀態碼，安全設定 <code>timeout</code>、自動重試，並從複雜 JSON 抽出乾淨資料。"),
                ("bg-indigo", "STAGE 3 · 踩雷劇本與 API 測試（P.11–13）", "卡死無回應、Excel 亂碼與隔離測試", "兩場真實翻車現場，並學會把「抓資料」與「解析資料」拆開，讓 API 程式也能秒速單元測試！"),
                ("bg-amber", "STAGE 4 · Q&A、測驗與總檢核（P.14–18）", "格式選型、狀態碼辨析與檢核卡", "比較 CSV / JSON / SQLite 選型、釐清 4xx vs 5xx 錯誤責任歸屬、完成 2 題測驗與檢核表。"),
            ],
            "學會「讀寫標準檔案」加上「呼叫外部 API」，你的 Python 程式就正式從單機練習進化成能串接全世界的實用系統！",
        )
    )

    # P.03 Visual: RAM vs Disk Persistence
    slides.append(f"""<section class="slide" data-title="圖解：為什麼需要資料持久化？序列化與反序列化">
  <div class="slide-head">
    <span class="slide-tag tag-deep">VISUAL // 資料持久化（Persistence）</span>
    <h2 class="slide-h2">圖解：記憶體物件 ↔ 硬碟檔案（序列化與反序列化）</h2>
  </div>
  <div class="slide-body" style="justify-content:space-evenly;gap:10px;">
    <div class="panel bg-slate" style="padding:10px 12px;">
      {svg_ram_vs_disk()}
    </div>
    <div class="diag-takeaway-grid">
      <div class="diag-takeaway-card"><strong>JSON：最通用的巢狀格式</strong>支援字典、清單、數字、布林與 <code>null</code>，網頁 API 與設定檔的首選！</div>
      <div class="diag-takeaway-card"><strong>CSV：最通用的表格格式</strong>純文字逗號分隔，直接用 Excel / Google 試算表就能打開看報表！</div>
      <div class="diag-takeaway-card"><strong>記住編碼守則</strong>JSON 一律 <code>encoding='utf-8'</code>；給 Excel 開的 CSV 用 <code>encoding='utf-8-sig'</code> 防亂碼！</div>
    </div>
  </div>
{tip_bar("「序列化（Serialization）」聽起來很學術，其實就是把記憶體裡的物件「壓成可存檔的文字」；「反序列化」就是「讀回來變回 Python 物件」！")}
</section>""")

    # P.04 JSON dumps/loads (Prof)
    r4 = render_runner(
        "json_demo.py",
        """import json

state = {
    'store': '逢甲手沖咖啡',
    'inventory': {'拿鐵': 3, '司康': 1},
    'is_open': True,
}

# 1. 轉成易讀的 JSON 字串（ensure_ascii=False 讓中文不變 \\uXXXX！）
text = json.dumps(state, ensure_ascii=False, indent=2)
print('=== JSON 字串 ===')
print(text)

# 2. 從 JSON 字串還原回 Python 字典
restored = json.loads(text)
print('還原後司康庫存：', restored['inventory']['司康'], '| 型態：', type(restored).__name__)""",
        [
            {"line": 10, "vars": [], "note": "json.dumps() 把字典轉成漂亮縮排的 JSON 字串"},
            {"line": 15, "vars": [], "note": "json.loads() 把文字還原成真正可操作的 Python dict"},
        ],
        [
            "<strong><code>dumps/loads</code> vs <code>dump/load</code></strong>：字尾有 <code>s</code>（string）是處理「字串」；沒有 <code>s</code> 是直接讀寫「檔案物件 <code>f</code>」（如 <code>json.dump(data, f, ensure_ascii=False)</code>）。",
            "<strong>JSON 小限制</strong>：JSON 的鍵（Key）只能是字串、而且沒有 <code>set</code> 或 <code>tuple</code>（tuple 存進去會變 list），所以存自訂物件前要先轉成純 <code>dict</code>！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 1 · JSON 讀寫",
            tag_cls="tag-code",
            title="JSON 序列化與反序列化：跨語言最通用的資料交換格式",
            bg="bg-mint",
            sfx="JSON!",
            role="prof",
            bubble_html="JSON 幾乎長得跟 Python 字典一模一樣！只要記住兩個小細節：輸出中文一定要加 <strong><code>ensure_ascii=False</code></strong>（否則中文字會變成一堆 <code>\\u9022</code>），想讓人類好讀就加 <strong><code>indent=2</code></strong>！",
            kp_title="JSON 四大常用函式：",
            kp_items=[
                "<strong><code>json.dumps(obj)</code> / <code>json.loads(s)</code></strong>：在物件與字串之間轉換。",
                "<strong><code>json.dump(obj, f)</code> / <code>json.load(f)</code></strong>：直接寫入或讀取檔案。",
                "<strong>必備參數</strong>：<code>ensure_ascii=False, indent=2</code> 讓中文排版超美！",
            ],
            right_html=r4,
            tip="搭配 Ch 02 學過的 <code>Path('state.json').write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')</code> 一行就能安全存檔！",
        )
    )

    # P.05 CSV DictReader (TA)
    r5 = render_runner(
        "csv_dict_demo.py",
        """import csv
import io

csv_text = \"\"\"item,price,qty
拿鐵,120,2
司康,75,3
美式,90,1\"\"\"

# 用 csv.DictReader 讀取：每一列自動變成有欄位名的字典！
reader = csv.DictReader(io.StringIO(csv_text))
rows = list(reader)
total = sum(int(r['price']) * int(r['qty']) for r in rows)

print('讀入筆數：', len(rows), '| 第 1 筆：', rows[0])
print('總銷售額：', total, '元')""",
        [
            {"line": 10, "vars": [], "note": "DictReader 自動拿第一列當字典鍵名（item, price, qty）"},
            {"line": 12, "vars": [], "note": "注意：CSV 讀出來的每個欄位都是字串，算錢前要 int() 轉型！"},
        ],
        [
            "<strong>為什麼推薦 <code>csv.DictReader</code> 勝過手動 <code>line.split(',')</code>？</strong>因為如果某筆商品名稱裡本身就有逗號（例如 <code>\"咖啡, 冰\"</code>），手動 <code>split(',')</code> 會直接切錯欄，而內建 <code>csv</code> 模組會完美處理引號與跳脫！",
            "<strong>給 Excel 開的中文 CSV 秘訣</strong>：寫檔時用 <code>open('out.csv', 'w', encoding='utf-8-sig', newline='')</code>，Excel 雙擊打開立刻正常顯示中文、不會亂碼也不會多出空白列！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 1 · CSV 試算表",
            tag_cls="tag-code",
            title="CSV 表格處理：csv.DictReader 告別脆弱的 split(',')",
            bg="bg-sky",
            sfx="CSV DICT",
            role="ta",
            bubble_html="日常工作與實驗數據最常拿到 <code>.csv</code> 檔！千萬別自己用 <code>line.split(',')</code> 硬切——改用標準庫 <strong><code>csv.DictReader</code></strong>，它會自動拿表頭當字典的鍵，讀出來的每一列直接就是超好操作的字典！",
            kp_title="CSV 處理三大避雷點：",
            kp_items=[
                "<strong>讀出來全是字串</strong>：數字欄位記得轉 <code>int()</code> 或 <code>float()</code>。",
                "<strong>防 Excel 亂碼</strong>：寫檔用 <code>encoding='utf-8-sig'</code>（帶 BOM 標記）。",
                "<strong>防多餘空行</strong>：Windows 寫 CSV 時 <code>open()</code> 記得加 <code>newline=''</code>。",
            ],
            right_html=r5,
            tip="這裡為了讓網頁可直接實跑用 <code>io.StringIO</code> 模擬檔案；實際開硬碟檔案只要換成 <code>with open('sales.csv', encoding='utf-8-sig') as f:</code> 即可！",
        )
    )

    # P.06 Upgrading Ch 09 Cafe Member Persistence (Prof)
    r6 = render_runner(
        "member_persist.py",
        """import json

class Member:
    def __init__(self, mid: str, name: str, points: int = 0):
        self.mid, self.name, self.points = mid, name, points

    def to_dict(self) -> dict:
        \"\"\"把物件轉成可存進 JSON 的純字典。\"\"\"
        return {'mid': self.mid, 'name': self.name, 'points': self.points}

    @classmethod
    def from_dict(cls, data: dict) -> 'Member':
        \"\"\"從 JSON 字典還原成真正的 Member 物件！\"\"\"
        return cls(data['mid'], data['name'], data['points'])

# 1. 打烊存檔：物件清單 -> JSON 字串
members = [Member('M01', '宇軒', 36), Member('M02', '小美', 120)]
saved_json = json.dumps([m.to_dict() for m in members], ensure_ascii=False)
print('存檔內容：', saved_json)

# 2. 隔天開店讀檔：JSON 字串 -> 還原回 Member 物件清單！
loaded = [Member.from_dict(d) for d in json.loads(saved_json)]
print('隔天讀回：', loaded[0].name, '點數：', loaded[0].points)""",
        [
            {"line": 7, "vars": [], "note": "to_dict() 把物件屬性打包成 JSON 看得懂的字典"},
            {"line": 12, "vars": [], "note": "@classmethod from_dict() 負責從字典重新建立物件"},
            {"line": 22, "vars": [], "note": "隔天重開程式，會員物件與點數 100% 滿血復活！"},
        ],
        [
            "<strong><code>@classmethod</code> 是什麼？</strong>它是綁在「類別本身（<code>cls</code>）」而非單一實例的方法，最常用來寫「替代建構子」（例如 <code>Member.from_dict(d)</code>、<code>Member.from_json(s)</code>）！",
            "<strong>這就是 Ch 09 咖啡廳系統落地實用的最後一塊拼圖</strong>：幫 <code>Inventory</code> 和 <code>Member</code> 加上 <code>to_dict / from_dict</code>，系統重開機資料就永遠都在！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 1 · 銜接 Ch 09 存檔",
            tag_cls="tag-deep",
            title="升級 Ch 09 咖啡廳：幫物件加上 to_dict() 與 from_dict() 存檔！",
            bg="bg-indigo",
            sfx="SAVE & LOAD",
            role="prof",
            bubble_html="如果直接把 Ch 09 的 <code>Member</code> 物件丟給 <code>json.dumps()</code>，Python 會報 <code>TypeError: not JSON serializable</code>！標準專業解法就是幫類別加上一對 <strong><code>to_dict()</code> 與 <code>@classmethod from_dict()</code></strong>，讓物件會自己存檔、也會自己復活！",
            kp_title="物件持久化的黃金雙方法：",
            kp_items=[
                "<strong><code>obj.to_dict()</code></strong>：把物件轉成純字典，輕鬆存進 JSON 檔。",
                "<strong><code>Class.from_dict(d)</code></strong>：把讀回來的字典還原成有完整方法的物件。",
                "<strong>跨重啟保留狀態</strong>：打烊存檔、隔天開店讀回，營業紀錄零遺失！",
            ],
            right_html=r6,
            tip="現代大型專案也常使用 <code>Pydantic</code> 套件，一行就能自動完成物件與 JSON 之間的雙向驗證與轉換！",
        )
    )

    # P.07 Visual: HTTP Request / Response Cycle
    slides.append(f"""<section class="slide" data-title="圖解：HTTP Request / Response 與狀態碼全景">
  <div class="slide-head">
    <span class="slide-tag tag-deep">VISUAL // 網路 API 運作原理</span>
    <h2 class="slide-h2">圖解：你的 Python 程式怎麼透過 REST API 向全世界拿資料？</h2>
  </div>
  <div class="slide-body" style="justify-content:space-evenly;gap:10px;">
    <div class="panel bg-slate" style="padding:10px 12px;">
      {svg_http_cycle()}
    </div>
    <div class="diag-takeaway-grid">
      <div class="diag-takeaway-card"><strong>2xx 成功（200 OK）</strong>伺服器順利處理並回傳你要的 JSON 資料。</div>
      <div class="diag-takeaway-card"><strong>4xx 請求端問題</strong><code>401/403</code> 沒權限或金鑰錯、<code>404</code> 網址錯、<code>429</code> 呼叫太頻繁被限流！</div>
      <div class="diag-takeaway-card"><strong>5xx 伺服器端故障</strong><code>500/503</code> 對方主機暫時掛掉或忙碌，通常等幾秒「重試」就會好。</div>
    </div>
  </div>
{tip_bar("記住狀態碼口訣：2 字頭＝開心成功、4 字頭＝檢查看看自己這邊是不是打錯網址／金鑰／太快、5 字頭＝對方伺服器出狀況！")}
</section>""")

    # P.08 requests GET example (non-network snippet, verify_exec=False)
    r8 = render_runner(
        "fetch_weather.py",
        """import requests

url = 'https://api.open-meteo.com/v1/forecast'
params = {
    'latitude': 24.18,         # 台中逢甲緯度
    'longitude': 120.65,       # 經度
    'current_weather': True,
}

# 1. 發送 GET 請求（務必加 timeout 防卡死！）
resp = requests.get(url, params=params, timeout=5)
# 2. 若狀態碼是 4xx / 5xx，立刻拋出例外不繼續亂解析
resp.raise_for_status()
# 3. 直接把回傳的 JSON 解析成 Python 字典！
data = resp.json()
cw = data['current_weather']
print(f"目前氣溫：{cw['temperature']}°C｜風速：{cw['windspeed']} km/h")""",
        [
            {"line": 4, "vars": ["params=dict"], "note": "把查詢條件放進 params 字典，requests 會自動幫你安全組網址！"},
            {"line": 11, "vars": ["timeout=5"], "note": "永遠設定 timeout 秒數，避免網路斷線讓程式無限卡住"},
            {"line": 13, "vars": ["raise_for_status()"], "note": "確認是 200 成功才繼續，避免把錯誤網頁當 JSON 解析"},
            {"line": 15, "vars": ["data=dict"], "note": "resp.json() 一行把回傳文字轉成 Python 字典！"},
        ],
        [
            "<strong>安裝 <code>requests</code></strong>：在虛擬環境終端機打 <code>pip install requests</code>（或 <code>uv add requests</code>）即可，它是 Python 界最受歡迎的 HTTP 套件！",
            "<strong>永遠用 <code>params=</code> 傳查詢參數</strong>：不要自己用字串相加拼 <code>url + '?lat=' + str(lat)</code>，交給 <code>params</code> 會自動處理特殊符號與中文 URL 編碼。",
        ],
        output="目前氣溫：23.4°C｜風速：8.2 km/h",
        verify_exec=False,
    )
    slides.append(
        split_code_slide(
            tag="STAGE 2 · requests 實戰",
            tag_cls="tag-code",
            title="呼叫真實 REST API：requests.get() ＋ params ＋ resp.json()",
            bg="bg-mint",
            sfx="REST API!",
            role="prof",
            bubble_html="抓氣象、查匯率、接物聯網感測器雲端、或問 AI 模型，在 Python 裡幾乎都是這四步固定招式：<strong>準備 <code>params</code> ➔ <code>requests.get(..., timeout=5)</code> ➔ <code>raise_for_status()</code> ➔ <code>resp.json()</code></strong>！",
            kp_title="呼叫 API 四步安全守則：",
            kp_items=[
                "<strong>用 <code>params=</code> 帶條件</strong>：乾淨安全、自動處理編碼。",
                "<strong>必寫 <code>timeout=5</code></strong>：絕不讓斷網卡死整支程式。",
                "<strong>先跑 <code>raise_for_status()</code></strong>：確認 200 OK 再解析 JSON。",
            ],
            right_html=r8,
            tip="這段 <code>open-meteo.com</code> 是免費免金鑰的真實氣象 API，你可以直接貼到 VS Code 或 Colab 跑出此刻的真實天氣！",
        )
    )

    # P.09 Retry with Exponential Backoff (TA)
    r9 = render_runner(
        "api_retry.py",
        """# 模擬不穩定的網路 API：前 2 次失敗（503），第 3 次成功！
attempts_log = []

def fake_fetch(call_no: int) -> dict:
    if call_no < 3:
        raise ConnectionError(f'第 {call_no} 次呼叫：伺服器暫時忙碌 (503)')
    return {'status': 'ok', 'temp': 24.5}

def fetch_with_retry(max_retries: int = 3) -> dict:
    for attempt in range(1, max_retries + 1):
        try:
            return fake_fetch(attempt)
        except ConnectionError as err:
            wait_sec = 2 ** (attempt - 1)   # 指數退避：1s -> 2s -> 4s
            attempts_log.append(f'{err}（模擬等待 {wait_sec}s 重試）')
            if attempt == max_retries:
                raise
    return {}

result = fetch_with_retry(max_retries=3)
for msg in attempts_log:
    print('⚠️', msg)
print('✅ 最終成功取得資料：', result)""",
        [
            {"line": 9, "vars": [], "note": "封裝帶重試機制的 fetch_with_retry()"},
            {"line": 14, "vars": [], "note": "指數退避：每次失敗多等一倍時間，避免把對方伺服器打掛"},
            {"line": 20, "vars": [], "note": "前兩次失敗自動重試，第三次成功拿回資料！"},
        ],
        [
            "<strong>什麼是「指數退避（Exponential Backoff）」？</strong>網路偶爾瞬斷或對方限流（429 / 503）很正常；不要用無窮迴圈瘋狂連打，而是第 1 次等 1 秒、第 2 次等 2 秒、第 3 次等 4 秒，超過上限就禮貌放棄並報錯！",
            "<strong>注意：4xx 錯誤（如 404 網址錯、401 金鑰錯）不要重試</strong>，因為重試 100 次還是錯；只對逾時、網路斷線、429、5xx 才重試！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 2 · 網路防呆重試",
            tag_cls="tag-code",
            title="網路不穩怎麼辦？timeout ＋ 指數退避重試（Exponential Backoff）",
            bg="bg-sky",
            sfx="RETRY!",
            role="ta",
            bubble_html="本機程式幾乎不會平白無故失敗，但<strong>網路永遠可能突然抖一下</strong>！只要加上短短幾行的「指數退避重試（等 1 秒 → 2 秒 → 4 秒）」，就能讓你的爬蟲、感測器上傳或 API 工具穩健度瞬間翻倍！",
            kp_title="穩健網路程式三大原則：",
            kp_items=[
                "<strong>設重試上限</strong>：通常 <code>max_retries = 3</code>，絕不無限卡死。",
                "<strong>指數退避等待</strong>：<code>wait = 2 ** (attempt - 1)</code>，對對方主機友善。",
                "<strong>區分可重試錯誤</strong>：逾時與 5xx/429 重試；404/401 直接報錯修正！",
            ],
            right_html=r9,
            tip="實際專案裡在 <code>except</code> 裡加上 <code>time.sleep(wait_sec)</code> 就能真的暫停等待！",
        )
    )

    # P.10 Parsing Nested JSON Safely (Prof)
    r10 = render_runner(
        "parse_nested_json.py",
        """# 模擬真實 API 回傳的多層巢狀 JSON（常有缺欄位驚喜！）
api_payload = {
    'city': 'Taichung',
    'sensors': [
        {'id': 'S1', 'metrics': {'temp': 26.4, 'humidity': 62}},
        {'id': 'S2', 'metrics': {}},    # 濕度與溫度感測器暫時漏報！
    ]
}

def extract_sensor_rows(payload: dict) -> list[dict]:
    city = payload.get('city', 'Unknown')
    cleaned = []
    for s in payload.get('sensors', []):
        m = s.get('metrics') or {}
        cleaned.append({
            'city': city,
            'id': s.get('id', 'N/A'),
            'temp': m.get('temp'),          # 缺漏安全回傳 None
            'humidity': m.get('humidity'),
        })
    return cleaned

for row in extract_sensor_rows(api_payload):
    print(row)""",
        [
            {"line": 10, "vars": [], "note": "把「解析巢狀 JSON」抽成獨立純函式，方便單元測試！"},
            {"line": 14, "vars": [], "note": "s.get('metrics') or {} 防呆 metrics 是 None 或缺鍵"},
            {"line": 18, "vars": [], "note": "S2 缺漏數值時安全回傳 None，絕不炸出 KeyError！"},
        ],
        [
            "<strong>防禦性 <code>.get()</code> 鏈</strong>：外部 API 隨時可能少回傳某個欄位（或回傳 <code>null</code>），寫 <code>s.get('metrics') or {}</code> 能同時擋掉「鍵不存在」與「值為 <code>None</code>」兩種情況！",
            "<strong>把 API 原始資料「攤平」</strong>：寫一個轉換函式把三層巢狀 JSON 轉成乾淨的一層字典清單，後面不管存 CSV 還是丟進 Pandas 都超順手！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 2 · 巢狀 JSON 解析",
            tag_cls="tag-code",
            title="安全解析真實巢狀 JSON：防禦性 .get() 與資料攤平",
            bg="bg-mint",
            sfx="SAFE PARSE",
            role="prof",
            bubble_html="真實世界接回來的 API JSON 常常包了三四層，而且偶爾某顆感測器漏報欄位！只要把解析邏輯抽成純函式，並善用 <strong><code>.get()</code> 與 <code>or {}</code></strong>，就算少欄位也不會讓整支程式炸掉！",
            kp_title="解析外部 JSON 三招防身術：",
            kp_items=[
                "<strong>絕不直接鏈式硬取</strong>：少寫 <code>d['a']['b']['c']</code>，改用 <code>.get()</code>。",
                "<strong>防 <code>None</code> 陷阱</strong>：<code>s.get('metrics') or {}</code> 連值為 <code>None</code> 都能擋。",
                "<strong>攤平成乾淨結構</strong>：轉成標準 <code>list[dict]</code> 交給下游使用。",
            ],
            right_html=r10,
            tip="這招在 Ch 11 串接 Pandas <code>pd.DataFrame(rows)</code> 與 Ch 12 處理 AI 回傳 JSON 時完全通用！",
        )
    )

    # P.11 Scenario 1: Frozen Script without timeout
    slides.append(
        scenario_slide(
            "感測器收集程式半夜卡死 8 小時不動？原來忘了寫 timeout！",
            [
                ("bg-amber", "FROZEN!!", "student", "", "老師，我的實驗數據抓取程式昨晚跑得好好的，結果今天早上一看，它停在凌晨 2 點第 42 筆資料整整 8 小時沒報錯也沒結束……"),
                ("bg-indigo", "NO TIMEOUT!", "ta", "", "快看你那行 <code>requests.get(url)</code>——你有加 <code>timeout</code> 嗎？<code>requests</code> 預設是<strong>無限等待（沒有逾時上限）</strong>，只要對方網路卡住沒斷開，程式就會等到天荒地老！"),
                ("bg-sky", "TIMEOUT=5", "student", "", "天啊！我以為它預設幾秒就會自己放棄……所以永遠要寫 <code>requests.get(url, timeout=5)</code> 配上 <code>try/except requests.Timeout</code>？"),
                ("bg-mint", "RULE #1", "prof", "", "完全正確！記住網路程式第一條鐵律：<strong>任何對外連線，沒有 <code>timeout</code> 絕不上線</strong>！"),
            ],
            "在 <code>requests</code> 裡甚至可以寫 <code>timeout=(3, 10)</code>，代表「連線最多等 3 秒、等待資料回傳最多 10 秒」！",
        )
    )

    # P.12 Scenario 2: Excel Garbled CSV
    slides.append(
        scenario_slide(
            "把報表 CSV 寄給指導教授，Excel 一雙擊全部變成火星文！",
            [
                ("bg-amber", "GARBLED!", "student", "", "慘了！我照 Ch 02 學的寫 <code>encoding='utf-8'</code> 匯出實驗報表 <code>report.csv</code>，在 VS Code 看明明好好的，寄給別人用 Windows Excel 一開竟然全是亂碼！"),
                ("bg-indigo", "UTF-8-SIG!", "ta", "", "因為舊版與部分 Windows Excel 看到純 UTF-8 沒有檔頭標記（BOM）時，會傻傻用繁中 <code>cp950</code> 去解碼！"),
                ("bg-sky", "ONE WORD!", "student", "", "原來如此！那只要把 <code>encoding='utf-8'</code> 改成 <strong><code>encoding='utf-8-sig'</code></strong>，Excel 就會自動認出它是 UTF-8 了嗎？"),
                ("bg-mint", "SOLVED!", "prof", "", "沒錯！<code>utf-8-sig</code> 會在檔頭加上 3 個看不見的識別位元組，VS Code、macOS、Windows Excel 三邊通吃零亂碼！"),
            ],
            "小口訣：寫給程式讀的純文字／JSON 用 <code>utf-8</code>；寫給人類用 Excel 雙擊開的中文 CSV 用 <code>utf-8-sig</code>！",
        )
    )

    # P.13 Unit Testing API Code (Decoupling Fetch vs Parse)
    r13 = render_runner(
        "test_api_parser.py",
        """# 秘訣：把「網路抓取」跟「純資料解析」拆成兩個函式，解析就能離線秒測！
def parse_weather(data: dict) -> dict:
    cw = data.get('current_weather') or {}
    if 'temperature' not in cw:
        raise ValueError('API 回傳缺少 temperature 欄位')
    return {
        'temp_c': float(cw['temperature']),
        'is_hot': float(cw['temperature']) >= 30.0,
    }

# === 單元測試：完全不連網，用假 JSON 0.01 秒驗收！ ===
def test_parse_weather_normal():
    fake = {'current_weather': {'temperature': 31.5}}
    assert parse_weather(fake) == {'temp_c': 31.5, 'is_hot': True}

def test_parse_weather_missing_field():
    try:
        parse_weather({'current_weather': {}})
        assert False
    except ValueError:
        pass

for fn in [test_parse_weather_normal, test_parse_weather_missing_field]:
    fn()
    print(f'✅ PASS: {fn.__name__}')""",
        [
            {"line": 2, "vars": [], "note": "把解析邏輯抽成純函式 parse_weather(data)"},
            {"line": 12, "vars": [], "note": "用假 JSON 字典直接測正常高溫案例，免連網秒過！"},
            {"line": 16, "vars": [], "note": "用殘缺 JSON 測異常防呆，確保真的會拋出 ValueError"},
        ],
        [
            "<strong>為什麼不要在單元測試裡真的連網打外部 API？</strong>① 斷網就失敗、② 外部數據每天在變（昨天 25 度今天 31 度）無法寫固定 <code>assert</code>、③ 打太多次可能被限流甚至扣費！",
            "<strong>好架構天生好測試</strong>：把「網路 I/O」留在最外層 3 行，把「資料解析與商業規則」放進純函式，就能用假 JSON 秒速測完所有邊界！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 3 · API 單元測試",
            tag_cls="tag-code",
            title="測試技巧：把「連網抓取」與「JSON 解析」拆開，離線秒測！",
            bg="bg-indigo",
            sfx="MOCK JSON!",
            role="ta",
            bubble_html="很多同學問：「呼叫氣象 API 每次氣溫都不一樣，要怎麼寫 <code>assert</code> 測試？」秘訣超簡單——把 <strong><code>parse_weather(data)</code> 拆成純函式</strong>，測試時直接餵一份假的 JSON 字典，免連網 0.01 秒就能驗收！",
            kp_title="測試外部服務的三個心法：",
            kp_items=[
                "<strong>I/O 與邏輯分離</strong>：網路請求放外層、解析驗證放純函式。",
                "<strong>用假資料（Fixture）測試</strong>：正常資料、缺欄位、異常值都能隨心模擬。",
                "<strong>快速且穩定</strong>：沒網路也能跑完全部測試套件！",
            ],
            right_html=r13,
            tip="這套「把外部依賴拆開、用假資料測試核心邏輯」的技巧，在 Ch 12 測試 AI 應用時也會派上超大用場！",
        )
    )

    # P.14 QA 1
    slides.append(
        qa_slide(
            "深度觀念辨析 ①：CSV、JSON 跟資料庫（SQLite）到底該選哪一個？",
            [
                ("什麼情況下存 <code>CSV</code> 最好？",
                 "資料是<strong>扁平的二維表格</strong>（像成績單、感測器時間序列、銷售明細），而且常需要直接用 Excel 開啟或丟進 Pandas 分析時，<code>CSV</code> 最輕巧通用！"),
                ("什麼情況下存 <code>JSON</code> 最好？",
                 "資料有<strong>巢狀結構</strong>（例如一位會員裡面有清單、設定檔裡面有多層選項）或要跟網頁／行動 App／REST API 交換資料時，<code>JSON</code> 最自然！"),
                ("那什麼時候應該從純文字檔升級到資料庫（例如 Python 內建的 <code>sqlite3</code>）？",
                 "當資料量超過數萬筆、需要頻繁「只改其中一筆」而不必整份重寫、或有多人同時讀寫怕搶檔撞壞時，就是請出資料庫的時機！"),
            ],
            "小資料用 CSV / JSON 夠用就好，別一開始就搬出笨重的大型資料庫；等真的有併發或大量查詢需求再升級！",
        )
    )

    # P.15 QA 2
    slides.append(
        qa_slide(
            "深度觀念辨析 ②：HTTP 常見狀態碼（200 / 401 / 404 / 429 / 500）怎麼快速判讀？",
            [
                ("收到 <code>401 Unauthorized</code> 跟 <code>403 Forbidden</code> 差在哪？",
                 "<code>401</code> 是「你沒帶證件或 API Key 打錯（未通過身分驗證）」；<code>403</code> 是「我認得你是誰，但你的帳號權限不夠（例如免費方案想呼叫付費功能）」。"),
                ("收到 <code>429 Too Many Requests</code> 代表什麼？",
                 "代表你的程式<strong>呼叫太快、超過速率限制（Rate Limit）</strong>！解法是在迴圈裡加上適度 <code>time.sleep()</code> 或指數退避重試，千萬別用無限迴圈狂刷！"),
                ("收到 <code>500</code> / <code>502</code> / <code>503</code> 時，是我的 Python 程式寫錯嗎？",
                 "通常是<strong>對方伺服器內部異常或暫時過載</strong>！這類 5xx 錯誤最適合搭配我們剛學的指數退避重試機制（最多重試 3 次）。"),
            ],
            "除錯 API 時第一步永遠先印出 <code>resp.status_code</code> 與 <code>resp.text[:200]</code>，90% 的問題看這兩行就真相大白！",
        )
    )

    # P.16 Quiz 1
    slides.append(
        quiz_slide(
            "追蹤測驗 ①：JSON 還原與防禦性 .get()",
            """import json
raw = '{"city": "Taipei", "meta": null}'
d = json.loads(raw)
m = d.get('meta') or {}
print(d['city'], m.get('temp', '無資料'))""",
            "注意 JSON 裡的 <code>null</code> 轉成 Python 會變成 <code>None</code>，請問會印出什麼？",
            [
                ("A", "Taipei None"),
                ("B", "Taipei 無資料"),
                ("C", "跳出 AttributeError"),
                ("D", "跳出 KeyError"),
            ],
            "B",
            "JSON 的 null 反序列化成 Python 的 None；d.get('meta') 回傳 None，接著 or {} 巧妙把它換成空字典 {}，因此 m.get('temp', '無資料') 安全回傳 '無資料'！",
            "d.get('meta', {}) 在值明確是 None 時仍會回傳 None！寫 d.get('meta') or {} 才是雙重保險！",
        )
    )

    # P.17 Quiz 2
    slides.append(
        quiz_slide(
            "觀念測驗 ②：網路程式與 CSV 編碼避雷",
            """# 情境 A：呼叫外部天氣 API 時沒設定 timeout
# 情境 B：匯出中文 CSV 讓 Windows Excel 直接雙擊開啟
print('下列哪一個處理方式最正確？')""",
            "針對上面兩個真實開發情境，哪一個選項完全正確？",
            [
                ("A", "API 不需 timeout；Excel CSV 用 cp950"),
                ("B", "API 必加 timeout；Excel CSV 用 encoding='utf-8-sig'"),
                ("C", "API 收到 404 要無限重試；Excel CSV 用 ascii"),
                ("D", "API 直接手動拼接網址字串最安全"),
            ],
            "B",
            "呼叫外部 API 永遠要加 timeout 防止無限卡死；匯出給 Windows Excel 開啟的中文 CSV 使用 encoding='utf-8-sig'（加 BOM）即可徹底避免亂碼！",
            "這兩個小習慣能幫你省下無數次半夜查亂碼與卡死的冤枉時間！",
        )
    )

    # P.18 Summary
    slides.append(
        summary_slide(
            "Ch 10",
            "點擊底線檢核六大資料持久化與 API 核心心法",
            [
                ("bg-mint", "用 <code>json.dumps()</code> 輸出中文時，避免變成 <code>\\uXXXX</code> 必加哪個參數？", "ensure_ascii=False（並可搭配 indent=2 排版）"),
                ("bg-sky", "匯出中文 CSV 讓 Windows Excel 直接雙擊不亂碼的編碼寫法？", "encoding='utf-8-sig' 且搭配 newline=''"),
                ("bg-indigo", "把自訂物件（如 <code>Member</code>）存成 JSON 再讀回來的標準雙方法？", "to_dict() 轉純字典 ＋ @classmethod from_dict(d) 還原物件"),
                ("bg-amber", "用 <code>requests.get()</code> 呼叫外部 API 時，哪兩行是防卡死與防錯基本功？", "設定 timeout=5 秒 ＋ 呼叫 resp.raise_for_status()"),
                ("bg-slate", "收到 HTTP <code>429</code> 或 <code>503</code> 時，最專業的容錯策略是？", "指數退避重試（等待 1s → 2s → 4s，設重試上限；404/401 不重試）"),
                ("bg-mint", "如何替串接外部 API 的程式寫快速穩定的單元測試？", "把網路抓取與純 JSON 解析拆開，用假 JSON 離線測試解析函式"),
            ],
            next_href="py11_data_science.html",
            next_label="下一章：Ch 11 科學運算與資料視覺化（NumPy / Pandas / Matplotlib）→",
        )
    )

    write_deck(
        Path("Python/Slide/py10_data_api.html"),
        "Ch 10：資料持久化與網路 API 串接",
        "Ch 10：資料持久化（JSON/CSV）與 REST API 實戰",
        slides,
    )


if __name__ == "__main__":
    build()
