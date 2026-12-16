#!/usr/bin/env python3
"""
Build Ch 11: Scientific Computing & Data Visualization (NumPy, Pandas, Matplotlib, 18 slides).
Zero C/Java/CS prerequisites (AGENTS.md compliant), crisp SVG concept diagrams
(Vectorization memory layout + axis=0 vs axis=1), and practical lab/business examples.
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


def svg_numpy_vec() -> str:
    return """<svg viewBox="0 0 920 185" width="100%" style="max-height:180px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
      <!-- Left: Python list -->
      <rect x="14" y="14" width="420" height="156" rx="12" fill="#fff7ed" stroke="#d97706" stroke-width="2.2"/>
      <text x="224" y="40" text-anchor="middle" font-size="13.5" font-weight="900" fill="#92400e">🐢 Python list + for 迴圈（逐個拆盒慢）</text>
      <rect x="44" y="58" width="58" height="34" rx="7" fill="#ffffff" stroke="#d97706" stroke-width="1.8"/>
      <text x="73" y="80" text-anchor="middle" font-size="12" font-weight="800" fill="#92400e">10.0</text>
      <rect x="134" y="72" width="58" height="34" rx="7" fill="#ffffff" stroke="#d97706" stroke-width="1.8"/>
      <text x="163" y="94" text-anchor="middle" font-size="12" font-weight="800" fill="#92400e">20.0</text>
      <rect x="226" y="54" width="58" height="34" rx="7" fill="#ffffff" stroke="#d97706" stroke-width="1.8"/>
      <text x="255" y="76" text-anchor="middle" font-size="12" font-weight="800" fill="#92400e">30.0</text>
      <rect x="320" y="70" width="58" height="34" rx="7" fill="#ffffff" stroke="#d97706" stroke-width="1.8"/>
      <text x="349" y="92" text-anchor="middle" font-size="12" font-weight="800" fill="#92400e">40.0</text>
      <text x="224" y="132" text-anchor="middle" font-size="11.5" font-weight="700" fill="#b45309">物件散落記憶體各處 → 每次迴圈逐個檢查型態</text>
      <text x="224" y="152" text-anchor="middle" font-size="11" fill="#64748b">100 萬筆運算約 0.15 秒</text>

      <!-- Arrow -->
      <text x="460" y="100" text-anchor="middle" font-size="24" font-weight="900" fill="#0f766e">VS</text>

      <!-- Right: NumPy ndarray -->
      <rect x="486" y="14" width="420" height="156" rx="12" fill="#f0fdfa" stroke="#0f766e" stroke-width="2.4"/>
      <text x="696" y="40" text-anchor="middle" font-size="13.5" font-weight="900" fill="#115e59">⚡ NumPy ndarray 向量化（整排連續極速！）</text>
      <rect x="536" y="60" width="320" height="40" rx="8" fill="#0f766e"/>
      <line x1="616" y1="60" x2="616" y2="100" stroke="#99f6e4" stroke-width="1.5"/>
      <line x1="696" y1="60" x2="696" y2="100" stroke="#99f6e4" stroke-width="1.5"/>
      <line x1="776" y1="60" x2="776" y2="100" stroke="#99f6e4" stroke-width="1.5"/>
      <text x="576" y="85" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">10.0</text>
      <text x="656" y="85" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">20.0</text>
      <text x="736" y="85" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">30.0</text>
      <text x="816" y="85" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">40.0</text>
      <text x="696" y="132" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0f766e">同型態緊密排列 → 寫 arr * 1.8 + 32 整排同步算！</text>
      <text x="696" y="152" text-anchor="middle" font-size="11" fill="#15803d" font-weight="700">100 萬筆運算約 0.002 秒（快 50 倍以上！）</text>
    </svg>"""


def svg_axis_0_1() -> str:
    return """<svg viewBox="0 0 920 190" width="100%" style="max-height:185px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <marker id="ax0" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 1L10 5L0 9z" fill="#0f766e"/></marker>
        <marker id="ax1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 1L10 5L0 9z" fill="#4f46e5"/></marker>
      </defs>
      <!-- Left: axis=0 -->
      <rect x="20" y="14" width="420" height="162" rx="12" fill="#f0fdfa" stroke="#0f766e" stroke-width="2.2"/>
      <text x="230" y="38" text-anchor="middle" font-size="14" font-weight="900" fill="#115e59">⬇️ axis=0：沿著「列」往下壓扁（算每欄總和）</text>
      <rect x="90" y="54" width="210" height="72" rx="8" fill="#ffffff" stroke="#0f766e" stroke-width="1.8"/>
      <text x="145" y="80" text-anchor="middle" font-size="12.5" font-weight="800" fill="#0f172a">週一：80 ｜ 90</text>
      <text x="145" y="108" text-anchor="middle" font-size="12.5" font-weight="800" fill="#0f172a">週二：70 ｜ 100</text>
      <line x1="335" y1="54" x2="335" y2="122" stroke="#0f766e" stroke-width="3.5" class="flow-dash" marker-end="url(#ax0)"/>
      <text x="380" y="92" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0f766e">往下彙總</text>
      <rect x="90" y="136" width="210" height="28" rx="6" fill="#0f766e"/>
      <text x="195" y="155" text-anchor="middle" font-size="12" font-weight="800" fill="#fff">mean(axis=0) → [75.0, 95.0]</text>

      <!-- Right: axis=1 -->
      <rect x="480" y="14" width="420" height="162" rx="12" fill="#eef2ff" stroke="#4f46e5" stroke-width="2.2"/>
      <text x="690" y="38" text-anchor="middle" font-size="14" font-weight="900" fill="#312e81">➡️ axis=1：沿著「欄」往右壓扁（算每列總和）</text>
      <rect x="515" y="58" width="180" height="72" rx="8" fill="#ffffff" stroke="#4f46e5" stroke-width="1.8"/>
      <text x="605" y="84" text-anchor="middle" font-size="12.5" font-weight="800" fill="#0f172a">週一：80 ｜ 90</text>
      <text x="605" y="112" text-anchor="middle" font-size="12.5" font-weight="800" fill="#0f172a">週二：70 ｜ 100</text>
      <line x1="702" y1="80" x2="752" y2="80" stroke="#4f46e5" stroke-width="3.2" class="flow-dash" marker-end="url(#ax1)"/>
      <line x1="702" y1="108" x2="752" y2="108" stroke="#4f46e5" stroke-width="3.2" class="flow-dash" marker-end="url(#ax1)"/>
      <rect x="758" y="60" width="124" height="68" rx="8" fill="#4f46e5"/>
      <text x="820" y="85" text-anchor="middle" font-size="12" font-weight="800" fill="#fff">85.0</text>
      <text x="820" y="113" text-anchor="middle" font-size="12" font-weight="800" fill="#fff">85.0</text>
      <text x="690" y="158" text-anchor="middle" font-size="11.5" font-weight="800" fill="#3730a3">口訣：axis=0 往下跨列算各科平均；axis=1 往右跨欄算每人平均！</text>
    </svg>"""


def build():
    slides = []

    # P.01 Cover
    slides.append(
        cover_slide(
            "CH 11",
            "科學運算與資料視覺化：NumPy、Pandas 與 Matplotlib",
            "NumPy Vectorization · Boolean Mask · axis=0/1 · Pandas DataFrame · groupby · Matplotlib Charts",
            "不管是做實驗數據分析、感測器波形處理、財經商業報表，還是準備進入機器學習與 AI 領域，<strong>NumPy（極速數值）＋ Pandas（超強表格）＋ Matplotlib（專業畫圖）</strong>就是 Python 最無敵的資料科學三本柱！",
        )
    )

    # P.02 Roadmap
    slides.append(
        roadmap_slide(
            "Ch 11",
            18,
            [
                ("bg-mint", "STAGE 1 · NumPy 極速向量化（P.3–6）", "為什麼快 50 倍、布林遮罩與 axis=0/1", "看懂連續記憶體與向量化直覺，用一行取代 <code>for</code> 迴圈，徹底搞懂最常搞混的 <code>axis=0/1</code>。"),
                ("bg-sky", "STAGE 2 · Pandas 表格分析神器（P.7–9）", "DataFrame 清洗、篩選與 groupby 聚合", "把整個 CSV 變成可程式化的超級 Excel，5 行搞定缺值清理、條件篩選與分組營收統計！"),
                ("bg-indigo", "STAGE 3 · Matplotlib 專業視覺化（P.10–11）", "折線圖、長條圖、子圖與高解析存圖", "畫出可以直接放進報告與論文的高質感圖表（標題、軸標籤、圖例、<code>dpi=300</code> 匯出）。"),
                ("bg-amber", "STAGE 4 · 避雷劇本、Q&A 與檢核（P.12–18）", "中文變豆腐塊、效能陷阱與 2 題測驗", "解決最惱人的中文字型亂碼與 Pandas 寫迴圈變慢地雷，完成 <code>loc/iloc</code> 辨析與檢核卡。"),
            ],
            "這三套套件在 Google Colab 已經全部預裝好，打開瀏覽器免安裝就能立刻動手玩！本機則用 <code>pip install numpy pandas matplotlib</code>。",
        )
    )

    # P.03 Visual: Why NumPy is 50x Faster
    slides.append(f"""<section class="slide" data-title="圖解：為什麼 NumPy 比 Python list 快 50 倍？">
  <div class="slide-head">
    <span class="slide-tag tag-deep">VISUAL // 向量化（Vectorization）直覺</span>
    <h2 class="slide-h2">圖解：為什麼 NumPy 陣列比 Python list 迴圈快 50 倍？</h2>
  </div>
  <div class="slide-body" style="justify-content:space-evenly;gap:10px;">
    <div class="panel bg-slate" style="padding:10px 12px;">
      {svg_numpy_vec()}
    </div>
    <div class="diag-takeaway-grid">
      <div class="diag-takeaway-card"><strong>1. 記憶體緊密連續</strong><code>ndarray</code> 裡所有數字都是同一型態（例如 <code>float64</code>），排成一整條無空隙。</div>
      <div class="diag-takeaway-card"><strong>2. 向量化免寫迴圈</strong>寫 <code>arr * 1.8 + 32</code> 會直接呼叫底層最佳化指令一次算完整排！</div>
      <div class="diag-takeaway-card"><strong>3. AI 框架的共同語言</strong>PyTorch 與 TensorFlow 的張量（Tensor）操作語法幾乎跟 NumPy 一模一樣！</div>
    </div>
  </div>
{tip_bar("記住 NumPy 核心哲學：「只要能對整條陣列做運算，就絕對不要自己手寫 <code>for</code> 迴圈！」")}
</section>""")

    # P.04 NumPy Basics & Vectorization (Prof)
    r4 = render_runner(
        "numpy_basics.py",
        """import numpy as np

# 1. 建立感測器溫度陣列（攝氏）
celsius = np.array([22.0, 25.5, 28.0, 31.5, 24.0])
print('形狀與型態：', celsius.shape, celsius.dtype)

# 2. 向量化運算：免寫 for 迴圈，整排一次轉成華氏！
fahrenheit = celsius * 1.8 + 32
print('華氏溫度：', np.round(fahrenheit, 1))

# 3. 常用統計函數一行搞定
print(f'平均 {celsius.mean():.1f}°C | 最大 {celsius.max()}°C | 標準差 {celsius.std():.2f}')""",
        [
            {"line": 4, "vars": ["celsius=ndarray(5,)"], "note": "np.array() 建立一維數值陣列，.shape 是 (5,)"},
            {"line": 8, "vars": ["fahrenheit=[71.6, 77.9, 82.4, 88.7, 75.2]"], "note": "整條陣列直接乘 1.8 加 32（廣播＋向量化）"},
            {"line": 12, "vars": ["mean=26.2, max=31.5, std=3.28"], "note": "內建 .mean()、.max()、.std() 算實驗統計超省力"},
        ],
        [
            "<strong>慣例簡稱 <code>import numpy as np</code></strong>：全世界教材與文件都用 <code>np</code>，跟著寫最無縫！",
            "<strong>廣播機制（Broadcasting）</strong>：當你寫 <code>celsius * 1.8 + 32</code> 時，NumPy 自動把單一數字 <code>1.8</code> 與 <code>32</code>「廣播」套用到陣列中的每一個元素。",
        ],
        output="形狀與型態： (5,) float64\n華氏溫度： [71.6 77.9 82.4 88.7 75.2]\n平均 26.2°C | 最大 31.5°C | 標準差 3.28",
        verify_exec=False,
    )
    slides.append(
        split_code_slide(
            tag="STAGE 1 · NumPy 向量化",
            tag_cls="tag-code",
            title="NumPy 入門：ndarray、shape 與一行向量化運算",
            bg="bg-mint",
            sfx="VECTORIZE!",
            role="prof",
            bubble_html="以前想把 5 筆攝氏溫度全轉成華氏，要寫推導式或 <code>for</code> 迴圈；換成 <strong>NumPy</strong> 後，直接像寫數學公式一樣打 <strong><code>celsius * 1.8 + 32</code></strong>，不但程式碼變短，速度還快上數十倍！",
            kp_title="NumPy 必學四大屬性與方法：",
            kp_items=[
                "<strong><code>arr.shape</code> / <code>arr.dtype</code></strong>：查看維度形狀與數值型態。",
                "<strong>四則向量化</strong>：<code>a + b</code>、<code>a * 2</code>、<code>np.sqrt(a)</code> 全部整排套用。",
                "<strong>統計摘要</strong>：<code>.mean()</code>、<code>.std()</code>、<code>.min()</code>、<code>.max()</code>、<code>.argmax()</code>。",
            ],
            right_html=r4,
            tip="對普通 Python <code>list</code> 寫 <code>[1, 2] * 2</code> 會變成重複 <code>[1, 2, 1, 2]</code>；對 NumPy <code>np.array([1, 2]) * 2</code> 才是真正的數學乘法 <code>[2, 4]</code>！",
        )
    )

    # P.05 NumPy Boolean Masking & 2D (TA)
    r5 = render_runner(
        "numpy_mask.py",
        """import numpy as np

voltages = np.array([3.28, 3.31, 4.85, 3.29, 0.12, 3.30])

# 1. 布林遮罩（Boolean Mask）：找出正常範圍 3.0V ~ 3.6V 的讀數！
# 注意：NumPy 多條件必須用 &（且）與 |（或），並加括號！
is_ok = (voltages >= 3.0) & (voltages <= 3.6)
clean_v = voltages[is_ok]
print('遮罩：', is_ok)
print('乾淨讀數：', clean_v, '| 異常筆數：', (~is_ok).sum())

# 2. 二維矩陣與 axis 統計（2 天 x 2 品項銷量）
sales = np.array([[80, 90], [70, 100]])
print('各品項平均 (axis=0)：', sales.mean(axis=0))
print('每日平均   (axis=1)：', sales.mean(axis=1))""",
        [
            {"line": 7, "vars": ["is_ok=[True, True, False, True, False, True]"], "note": "產生真假遮罩陣列，標出符合正常電壓範圍的位置"},
            {"line": 8, "vars": ["clean_v=[3.28, 3.31, 3.29, 3.30]"], "note": "用遮罩直接過濾雜訊，~is_ok 反轉計算異常筆數！"},
            {"line": 14, "vars": ["axis=0 -> [75., 95.]", "axis=1 -> [85., 85.]"], "note": "axis=0 往下壓算每欄；axis=1 往右壓算每列"},
        ],
        [
            "<strong>多條件過濾一定要用 <code>&amp;</code> / <code>|</code> / <code>~</code> 且加小括號</strong>：在 NumPy 與 Pandas 中不能用 Python 的 <code>and / or / not</code> 連接兩個布林陣列，否則會報 <code>ValueError: truth value of an array is ambiguous</code>！",
            "<strong><code>np.where(條件, 符合值, 不符合值)</code></strong>：向量化版本的三元運算子，做訊號裁切或異常標記超好用！",
        ],
        output="遮罩： [ True  True False  True False  True]\n乾淨讀數： [3.28 3.31 3.29 3.3 ] | 異常筆數： 2\n各品項平均 (axis=0)： [75. 95.]\n每日平均   (axis=1)： [85. 85.]",
        verify_exec=False,
    )
    slides.append(
        split_code_slide(
            tag="STAGE 1 · 遮罩與濾波",
            tag_cls="tag-code",
            title="NumPy 神技：布林遮罩（Boolean Mask）一秒濾掉雜訊數據",
            bg="bg-sky",
            sfx="MASKING!",
            role="ta",
            bubble_html="感測器偶爾會跳出 <code>4.85V</code> 或 <code>0.12V</code> 這種離群雜訊！用 <strong>布林遮罩</strong> <code>voltages[(voltages &gt;= 3.0) &amp; (voltages &lt;= 3.6)]</code>，一行就能把雜訊清得乾乾淨淨，連 <code>if</code> 都不用寫！",
            kp_title="布林遮罩兩大注意事項：",
            kp_items=[
                "<strong>用位元符號組合條件</strong>：且用 <code>&amp;</code>、或用 <code>|</code>、反轉用 <code>~</code>。",
                "<strong>每個條件都要加括號</strong>：<code>(a &gt;= 3) &amp; (a &lt;= 4)</code>。",
                "<strong><code>(~is_ok).sum()</code></strong>：因為 <code>True == 1</code>，直接 <code>.sum()</code> 就能數有幾筆異常！",
            ],
            right_html=r5,
            tip="下一頁我們用一張專頁圖解徹底記牢 <code>axis=0</code> 和 <code>axis=1</code>，從此再也不會搞反！",
        )
    )

    # P.06 Visual: axis=0 vs axis=1
    slides.append(f"""<section class="slide" data-title="圖解：一次搞懂 axis=0（往下跨列）vs axis=1（往右跨欄）">
  <div class="slide-head">
    <span class="slide-tag tag-deep">VISUAL // 維度方向核心圖解</span>
    <h2 class="slide-h2">圖解：再也不搞混！axis=0（往下跨列）vs axis=1（往右跨欄）</h2>
  </div>
  <div class="slide-body" style="justify-content:space-evenly;gap:10px;">
    <div class="panel bg-slate" style="padding:10px 12px;">
      {svg_axis_0_1()}
    </div>
    <div class="diag-takeaway-grid">
      <div class="diag-takeaway-card"><strong>記法：被指定的那一軸會「被壓扁消失」</strong>原本形狀是 <code>(2列, 2欄)</code>：做 <code>axis=0</code> 壓扁「列」→ 剩每欄的結果！</div>
      <div class="diag-takeaway-card"><strong><code>axis=0</code> 最常用於「看各欄位統計」</strong>例如算每項商品的總銷量、每個感測器通道的平均值。</div>
      <div class="diag-takeaway-card"><strong><code>axis=1</code> 最常用於「看每筆樣本統計」</strong>例如算每一天的總營業額、每位同學的總分與平均！</div>
    </div>
  </div>
{tip_bar("這個 <code>axis=0 / axis=1</code> 規則在 NumPy、Pandas、PyTorch 裡全部通用，看懂這張圖就一輩子受用！")}
</section>""")

    # P.07 Pandas DataFrame Basics (Prof)
    r7 = render_runner(
        "pandas_basics.py",
        """import pandas as pd

# 建立（或用 pd.read_csv('orders.csv') 讀入）咖啡廳銷售表 DataFrame
df = pd.DataFrame({
    'day':   ['週一', '週一', '週二', '週二', '週三'],
    'item':  ['拿鐵', '司康', '拿鐵', '美式', '司康'],
    'price': [120,   75,    120,   90,    75],
    'qty':   [4,     6,     5,     3,     4],
})

# 新增計算欄位：一行整欄自動相乘！
df['revenue'] = df['price'] * df['qty']
print(df)
print('\\n總營收：', df['revenue'].sum(), '元 | 平均單筆：', df['revenue'].mean(), '元')""",
        [
            {"line": 4, "vars": ["df=DataFrame(5 rows x 4 cols)"], "note": "DataFrame 就像一張有欄位名與列編號的可程式化試算表"},
            {"line": 12, "vars": ["新增 revenue 欄"], "note": "整欄直接相乘 df['price'] * df['qty']，完全不用寫迴圈！"},
        ],
        [
            "<strong>讀取真實檔案只要一行</strong>：<code>df = pd.read_csv('orders.csv', encoding='utf-8-sig')</code> 或 <code>pd.read_excel('data.xlsx')</code>！",
            "<strong>拿到陌生資料表必敲三行體檢</strong>：<code>df.head()</code>（看前 5 列）、<code>df.info()</code>（看欄位型態與缺值數）、<code>df.describe()</code>（看數值統計摘要）。",
        ],
        output="  day item  price  qty  revenue\n0  週一   拿鐵    120    4      480\n1  週一   司康     75    6      450\n2  週二   拿鐵    120    5      600\n3  週二   美式     90    3      270\n4  週三   司康     75    4      300\n\n總營收： 2100 元 | 平均單筆： 420.0 元",
        verify_exec=False,
    )
    slides.append(
        split_code_slide(
            tag="STAGE 2 · Pandas 表格",
            tag_cls="tag-code",
            title="Pandas DataFrame 入門：用程式碼駕馭十萬列超級試算表",
            bg="bg-mint",
            sfx="PANDAS!",
            role="prof",
            bubble_html="NumPy 擅長純數字矩陣，但真實資料常常混著「日期、文字品名、數字價格、空白缺值」！這時候就是 <strong>Pandas <code>DataFrame</code></strong> 的主場——把它想成能處理百萬列資料、又支援向量化運算的超級 Excel！",
            kp_title="Pandas 兩大核心物件：",
            kp_items=[
                "<strong><code>Series</code></strong>：單一欄位（例如 <code>df['price']</code>），底層就是 NumPy 陣列。",
                "<strong><code>DataFrame</code></strong>：整張二維資料表，由多個 <code>Series</code> 組成。",
                "<strong>整欄衍生計算</strong>：<code>df['revenue'] = df['price'] * df['qty']</code> 一行完成！",
            ],
            right_html=r7,
            tip="Excel 超過十萬列就會卡到當機，但 Pandas 處理一百萬列資料篩選與統計只要不到一秒鐘！",
        )
    )

    # P.08 Pandas Cleaning & Filtering (TA)
    r8 = render_runner(
        "pandas_clean.py",
        """import pandas as pd

df = pd.DataFrame({
    'sensor': ['S1', 'S2', 'S3', 'S4'],
    'temp':   [25.0, None, 33.5, 27.0],
    'zone':   ['北區', '南區', '北區', '南區'],
})

# 1. 檢查缺值並用該欄中位數安全補齊（不改壞原表）
print('各欄缺值數：', df.isna().sum().to_dict())
df['temp'] = df['temp'].fillna(df['temp'].median())

# 2. 條件篩選：找出「北區 且 溫度 >= 26」的異常感測器
hot_north = df[(df['zone'] == '北區') & (df['temp'] >= 26)]
print('\\n篩選結果：')
print(hot_north)""",
        [
            {"line": 10, "vars": ["temp 缺值=1"], "note": "df.isna().sum() 一行盤點每一欄各有幾個缺漏值"},
            {"line": 11, "vars": ["補上中位數 27.0"], "note": "fillna() 用中位數（不受極端值影響）補齊缺值，或用 dropna() 刪除"},
            {"line": 14, "vars": ["命中 S3 (33.5°C)"], "note": "跟 NumPy 一樣用布林遮罩＋& 篩選表格！"},
        ],
        [
            "<strong>補缺值小技巧</strong>：數值有極端異常值時，用 <code>median()</code>（中位數）補缺通常比 <code>mean()</code>（平均數）更穩健！",
            "<strong>字串欄位也能整欄向量化清洗</strong>：寫 <code>df['email'] = df['email'].str.strip().str.lower()</code>，一口氣把十萬筆信箱去空白轉小寫！",
        ],
        output="各欄缺值數： {'sensor': 0, 'temp': 1, 'zone': 0}\n\n篩選結果：\n  sensor  temp zone\n2     S3  33.5   北區",
        verify_exec=False,
    )
    slides.append(
        split_code_slide(
            tag="STAGE 2 · 清洗與篩選",
            tag_cls="tag-code",
            title="Pandas 資料清洗：秒速抓缺值 fillna() 與多條件篩選",
            bg="bg-sky",
            sfx="CLEAN DF!",
            role="ta",
            bubble_html="做專題分析前 70% 的時間都在清資料！Pandas 內建的 <strong><code>isna()</code>、<code>fillna()</code>、<code>dropna()</code></strong> 跟布林條件篩選，幾行就能把凌亂的實驗表格洗得乾乾淨淨。",
            kp_title="資料清洗四劍客：",
            kp_items=[
                "<strong>抓缺值</strong>：<code>df.isna().sum()</code> 一眼看穿哪欄漏最多。",
                "<strong>補／刪缺值</strong>：<code>fillna(中位數)</code> 或 <code>dropna()</code>。",
                "<strong>去重複列</strong>：<code>df.drop_duplicates(subset=['email'])</code> 一行搞定！",
            ],
            right_html=r8,
            tip="篩選條件很長時也可以用 <code>df.query(\"zone == '北區' and temp >= 26\")</code>，寫起來更像自然英文喔！",
        )
    )

    # P.09 Pandas groupby (Prof)
    r9 = render_runner(
        "pandas_groupby.py",
        """import pandas as pd

df = pd.DataFrame({
    'item':    ['拿鐵', '司康', '拿鐵', '美式', '司康'],
    'qty':     [4,     6,     5,     3,     4],
    'revenue': [480,   450,   600,   270,   300],
})

# ⭐ 殺手級招式：groupby() 分組聚合 ＋ 依營收由高到低排行！
summary = (
    df.groupby('item', as_index=False)
      .agg(total_qty=('qty', 'sum'), total_rev=('revenue', 'sum'))
      .sort_values('total_rev', ascending=False)
)
print(summary.to_string(index=False))""",
        [
            {"line": 11, "vars": ["依 item 分成拿鐵/司康/美式三組"], "note": "groupby() 自動把同品項歸成一組（像 Excel 樞紐分析表！）"},
            {"line": 12, "vars": ["agg 同時算總杯數與總營收"], "note": "一次指定多個欄位與聚合統計（sum / mean / count）"},
            {"line": 13, "vars": ["拿鐵 1080 -> 司康 750 -> 美式 270"], "note": "sort_values 排序，5 行直接產出專業商品排行榜！"},
        ],
        [
            "<strong>對比 Ch 06 / Ch 07 手寫的迴圈統計</strong>：以前要建字典、跑迴圈、再 <code>sorted(key=lambda...)</code> 寫 15 行；現在用 Pandas 的 <strong><code>groupby().agg().sort_values()</code></strong> 鏈式寫法，5 行就乾淨俐落！",
            "<strong><code>as_index=False</code> 小技巧</strong>：讓分組欄位（<code>item</code>）保持為一般欄位而不是索引，後續畫圖或匯出 CSV 更順手！",
        ],
        output="item  total_qty  total_rev\n  拿鐵          9       1080\n  司康         10        750\n  美式          3        270",
        verify_exec=False,
    )
    slides.append(
        split_code_slide(
            tag="STAGE 2 · 分組樞紐分析",
            tag_cls="tag-deep",
            title="Pandas 殺手級招式：groupby() 五行做出樞紐分析報表",
            bg="bg-indigo",
            sfx="GROUPBY!",
            role="prof",
            bubble_html="如果你在 Excel 用過「樞紐分析表」，Pandas 的 <strong><code>groupby()</code></strong> 就是它的終極程式化版本！按商品分組、按日期分組、按部門分組，5 行就能自動算出總量、平均與排行榜！",
            kp_title="Split-Apply-Combine 三步直覺：",
            kp_items=[
                "<strong>Split（分組）</strong>：<code>df.groupby('item')</code> 把同品項聚在一起。",
                "<strong>Apply（計算）</strong>：<code>.agg(total_rev=('revenue', 'sum'))</code> 算彙總。",
                "<strong>Combine（排序輸出）</strong>：<code>.sort_values(..., ascending=False)</code> 出排行榜！",
            ],
            right_html=r9,
            tip="小括號把多行鏈式呼叫包起來（Method Chaining），讀起來由上往下像讀英文句子一樣順暢！",
        )
    )

    # P.10 Matplotlib Line & Bar Chart (Prof)
    r10 = render_runner(
        "plot_revenue.py",
        """import matplotlib.pyplot as plt

# 設定繁體中文字型（macOS: PingFang TC / Windows: Microsoft JhengHei）
plt.rcParams['font.sans-serif'] = ['PingFang TC', 'Microsoft JhengHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False   # 讓負號正常顯示！

days = ['週一', '週二', '週三', '週四', '週五']
rev  = [930, 870, 1120, 1050, 1480]

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(days, rev, marker='o', linewidth=2.5, color='#0f766e', label='每日營收')
ax.set_title('本週咖啡廳每日營收趨勢', fontsize=14, fontweight='bold')
ax.set_xlabel('星期')
ax.set_ylabel('營收（新台幣）')
ax.grid(True, linestyle='--', alpha=0.4)
ax.legend()
fig.tight_layout()
fig.savefig('weekly_revenue.png', dpi=300)   # 300 DPI 高解析度直接放報告！
print('✅ 已輸出高解析度圖表：weekly_revenue.png (300 DPI)')""",
        [
            {"line": 4, "vars": ["設定繁中字型與負號"], "note": "畫圖開頭固定加這兩行，徹底告別中文變豆腐塊！"},
            {"line": 10, "vars": ["fig, ax = plt.subplots()"], "note": "推薦物件導向寫法（操作 ax），之後畫多張子圖才不會亂"},
            {"line": 18, "vars": ["savefig(dpi=300)"], "note": "dpi=300 印在實驗報告或簡報上放大都銳利清晰！"},
        ],
        [
            "<strong>一張好報告圖表必備五元素</strong>：① 清楚標題（<code>set_title</code>）、② 含單位的 X/Y 軸標籤、③ 數據標記點（<code>marker='o'</code>）、④ 淡色格線（<code>grid</code>）、⑤ 圖例（<code>legend</code>）。",
            "<strong>推薦用 <code>fig, ax = plt.subplots()</code></strong>：這正是我們在 Ch 08 學的物件導向設計！每張子圖都是獨立的 <code>ax</code> 物件，彼此互不干擾。",
        ],
        output="✅ 已輸出高解析度圖表：weekly_revenue.png (300 DPI)",
        verify_exec=False,
    )
    slides.append(
        split_code_slide(
            tag="STAGE 3 · 專業圖表 ①",
            tag_cls="tag-code",
            title="Matplotlib 視覺化 ①：畫出實驗報告等級的高解析度趨勢圖",
            bg="bg-mint",
            sfx="PLOT 300DPI",
            role="prof",
            bubble_html="一圖勝千言！無論是呈現咖啡廳營收趨勢，還是呈現感測器電壓隨時間的變化，用 <strong>Matplotlib</strong> 只要十幾行就能畫出 300 DPI 高解析度圖表，直接貼進簡報與報告裡質感爆棚！",
            kp_title="畫圖必備黃金範本：",
            kp_items=[
                "<strong>繁中防亂碼兩行</strong>：設定 <code>font.sans-serif</code> 與 <code>axes.unicode_minus = False</code>。",
                "<strong>折線用 <code>ax.plot()</code></strong>、<strong>長條用 <code>ax.bar()</code></strong>。",
                "<strong>高畫質匯出</strong>：<code>fig.tight_layout()</code> 防切字 ＋ <code>fig.savefig(..., dpi=300)</code>！",
            ],
            right_html=r10,
            tip="如果還想讓圖表更美觀，加上 <code>seaborn</code> 套件一行 <code>sns.set_theme(style='whitegrid')</code> 就能瞬間套用現代配色！",
        )
    )

    # P.11 Matplotlib Subplots & Chart Selection (TA)
    r11 = render_runner(
        "plot_subplots.py",
        """import matplotlib.pyplot as plt

items = ['拿鐵', '司康', '美式']
revs  = [1080, 750, 270]
temps = [22, 25, 28, 31, 34]
iced_cups = [18, 26, 35, 48, 55]

# 一次建立 1 列 2 欄並排子圖（左：長條圖，右：散佈圖）
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

ax1.bar(items, revs, color=['#0f766e', '#4f46e5', '#d97706'])
ax1.set_title('各商品營收排行（長條圖）')
ax1.set_ylabel('新台幣')

ax2.scatter(temps, iced_cups, s=80, color='#dc2626')
ax2.set_title('氣溫 vs 冰飲銷量（散佈圖）')
ax2.set_xlabel('氣溫 (°C)')
ax2.set_ylabel('冰飲杯數')

fig.tight_layout()
fig.savefig('cafe_dashboard.png', dpi=300)
print('✅ 已輸出雙圖並排儀表板：cafe_dashboard.png')""",
        [
            {"line": 9, "vars": ["ax1(左), ax2(右)"], "note": "plt.subplots(1, 2) 一次回傳圖畫布 fig 與兩個獨立座標軸"},
            {"line": 11, "vars": ["ax1.bar() 類別比較"], "note": "比較不同商品大小 → 選長條圖 bar()"},
            {"line": 15, "vars": ["ax2.scatter() 相關性"], "note": "觀察兩個連續數值（氣溫 vs 銷量）有沒有正相關 → 選散佈圖 scatter()！"},
        ],
        [
            "<strong>四大圖表選型口訣</strong>：① 看時間趨勢 → <strong>折線圖 <code>plot</code></strong>；② 比類別高低 → <strong>長條圖 <code>bar</code></strong>；③ 看兩變數相關性 → <strong>散佈圖 <code>scatter</code></strong>；④ 看數值分布鐘形 → <strong>直方圖 <code>hist</code></strong>！",
            "<strong>Pandas 也能直接畫圖</strong>：<code>summary.plot(kind='bar', x='item', y='total_rev', ax=ax1)</code> 一行就把 DataFrame 畫到指定的 <code>ax1</code> 上！",
        ],
        output="✅ 已輸出雙圖並排儀表板：cafe_dashboard.png",
        verify_exec=False,
    )
    slides.append(
        split_code_slide(
            tag="STAGE 3 · 專業圖表 ②",
            tag_cls="tag-code",
            title="Matplotlib 視覺化 ②：選對圖表類型與 subplots 並排儀表板",
            bg="bg-sky",
            sfx="SUBPLOTS!",
            role="ta",
            bubble_html="報告裡常需要把兩張圖並排對照（例如左邊放商品營收長條圖、右邊放氣溫 vs 冰飲散佈圖）。用 <strong><code>fig, (ax1, ax2) = plt.subplots(1, 2)</code></strong>，一張大圖就整齊切好兩格，排版超好看！",
            kp_title="四大圖表一眼選對：",
            kp_items=[
                "<strong>折線圖 <code>plot</code></strong>：時間序列、訊號波形、成長趨勢。",
                "<strong>長條圖 <code>bar</code></strong>：不同商品、部門、組別的數值高低比較。",
                "<strong>散佈圖 <code>scatter</code> / 直方圖 <code>hist</code></strong>：相關性觀察與分布型態。",
            ],
            right_html=r11,
            tip="記得最後一定要呼叫 <code>fig.tight_layout()</code>，Matplotlib 會自動調整子圖間距避免兩張圖的標題跟標籤撞在一起！",
        )
    )

    # P.12 Scenario 1: Chinese Tofu Boxes in Matplotlib
    slides.append(
        scenario_slide(
            "實驗報告明天要交，畫出來的圖中文標題全變豆腐塊 □□□！",
            [
                ("bg-amber", "TOFU BOX!", "student", "", "老師救命！我好不容易把實驗數據跑完，用 Matplotlib 畫出超漂亮的波形圖，結果中文標題跟圖例全部變成 <code>□□□□</code>，連負號 <code>-5</code> 也變方塊！"),
                ("bg-indigo", "FONT CFG!", "ta", "", "因為 Matplotlib 預設字型 <code>DejaVu Sans</code> 沒有中文字元！只要在程式開頭加上 <code>plt.rcParams['font.sans-serif'] = ['PingFang TC', 'Microsoft JhengHei']</code>，再補一行 <code>plt.rcParams['axes.unicode_minus'] = False</code>！"),
                ("bg-sky", "COLAB TOO?", "student", "", "太神了，本機立刻變超漂亮！那如果我是在 Google Colab 雲端 Linux 跑，沒有內建微軟正黑體怎麼辦？"),
                ("bg-mint", "NOTO SANS", "prof", "", "在 Colab 只要先 <code>!apt-get install -y fonts-noto-cjk</code> 或直接用英文標題配中文圖說，就能永遠跟豆腐塊說掰掰！"),
            ],
            "把那兩行 <code>plt.rcParams</code> 存進你的筆記片段，以後畫中文圖表永遠一次成功！",
        )
    )

    # P.13 Scenario 2: Slow Loop over Pandas DataFrame
    slides.append(
        scenario_slide(
            "用 for 迴圈跑 50 萬筆感測器 DataFrame，電腦風扇狂轉了 15 秒！",
            [
                ("bg-amber", "SO SLOW!", "student", "", "老師，大家不是說 Pandas 超快嗎？我用 <code>for i in range(len(df)):</code> 逐列把 50 萬筆電壓換算成瓦數，竟然跑了快 15 秒！"),
                ("bg-indigo", "VECTORIZE!", "ta", "", "因為你把跑車當腳踏車騎啦！在 Pandas 裡手寫 <code>for</code> 逐列存取，每列都要轉回 Python 物件，完全喪失底層 NumPy 向量化優勢！"),
                ("bg-sky", "ONE LINE!", "student", "", "所以把整個迴圈刪掉，直接寫 <strong><code>df['watt'] = df['volt'] * df['amp']</code></strong> 就好了嗎？"),
                ("bg-mint", "0.005 SEC!", "prof", "", "實測直接從 <strong>15 秒降到 0.005 秒（快 3,000 倍）</strong>！記住：在 NumPy 與 Pandas 裡，能整欄算就絕不寫 <code>for</code>！"),
            ],
            "如果邏輯有 <code>if/else</code> 分支，也可以用 <code>np.where(df['temp'] &gt;= 30, '高溫', '正常')</code> 一樣享受整欄向量化極速！",
        )
    )

    # P.14 QA 1
    slides.append(
        qa_slide(
            "深度觀念辨析 ①：何時用原生 list/dict，何時該請出 NumPy / Pandas？",
            [
                ("學會 Pandas 之後，是不是連 10 筆小資料都要 <code>import pandas</code>？",
                 "<strong>不需要！</strong><code>import pandas</code> 光是載入套件就要花 ~0.3 秒與數十 MB 記憶體。如果只是幾十筆設定、商業物件（像 Ch 09 咖啡廳系統）或純文字小工具，用 Python 原生 <code>list / dict / class</code> 最輕巧迅速！"),
                ("那什麼場景請出 <code>NumPy</code> 最對味？",
                 "大量<strong>同型態純數值運算</strong>：訊號濾波、矩陣線性代數、影像像素陣列、物理／電路模擬、機器學習特徵向量。"),
                ("什麼場景請出 <code>Pandas</code> 最對味？",
                 "讀取 <strong>CSV / Excel 表格</strong>、處理含缺值的問卷或實驗紀錄、依分類做 <code>groupby</code> 樞紐統計與時間序列分析！"),
            ],
            "原生容器輕巧靈活、NumPy 專攻純數值矩陣、Pandas 專攻表格資料分析——三者各司其職！",
        )
    )

    # P.15 QA 2
    slides.append(
        qa_slide(
            "深度觀念辨析 ②：Pandas 的 df.loc[] 跟 df.iloc[] 到底差在哪？",
            [
                ("這兩個長得超像，怎麼一句話永久記住它們的差別？",
                 "看開頭字母！<strong><code>iloc</code> = integer location（整數位置）</strong>，跟 Python 清單一樣從 0 開始數位置（<code>df.iloc[0:3, 0:2]</code> 含頭不含尾）；<strong><code>loc</code> = label location（名稱標籤）</strong>，用列標籤跟欄位名稱取值（<code>df.loc[0:2, 'item':'qty']</code>）！"),
                ("實務上改寫表格裡某幾列的值，為什麼建議用 <code>df.loc[條件, '欄位'] = 新值</code>？",
                 "因為如果寫成 <code>df[條件]['欄位'] = 新值</code>，很容易觸發著名的 <code>SettingWithCopyWarning</code>（可能改到暫存複本、原表根本沒改到！）；一律用 <strong><code>df.loc[條件, '欄位'] = 新值</code></strong> 最安全乾淨！"),
                ("想快速取單一欄位，寫 <code>df['price']</code> 跟 <code>df.price</code> 哪個比較好？",
                 "永遠推薦 <strong><code>df['price']</code></strong>！如果欄位名有空白或跟方法撞名（例如欄位叫 <code>count</code> 或 <code>mean</code>），點號寫法會直接出包！"),
            ],
            "口訣：<code>iloc</code> 靠數字位置、<code>loc</code> 靠名字標籤；條件改值一律用 <code>df.loc[條件, 欄名] = 值</code>！",
        )
    )

    # P.16 Quiz 1
    slides.append(
        quiz_slide(
            "概念追蹤測驗 ①：NumPy 向量化與 axis=0 vs axis=1",
            """import numpy as np
a = np.array([[10, 20],
              [30, 40]])
print(a.sum(axis=0), a.sum(axis=1))""",
            "還記得「指定哪一軸就壓扁哪一軸」嗎？請問會印出哪一組？",
            [
                ("A", "[30 70] [40 60]"),
                ("B", "[40 60] [30 70]"),
                ("C", "100 100"),
                ("D", "[40 60] [40 60]"),
            ],
            "B",
            "axis=0 往下跨列加總各欄：[10+30, 20+40] = [40, 60]；axis=1 往右跨欄加總各列：[10+20, 30+40] = [30, 70]！答案為 B！",
            "只要腦中浮現 P.6 那張往下／往右的箭頭圖，axis=0/1 永遠不會答錯！",
        )
    )

    # P.17 Quiz 2
    slides.append(
        quiz_slide(
            "概念追蹤測驗 ②：Pandas 多條件布林遮罩寫法",
            """# 目標：從 DataFrame df 篩選出「price >= 100 且 qty >= 2」的列
# 哪一行才是 Pandas 正確的向量化篩選寫法？
print('選出不會噴 ValueError 的正確寫法！')""",
            "請問下列哪一種寫法在 Pandas / NumPy 中完全正確？",
            [
                ("A", "df[df['price'] >= 100 and df['qty'] >= 2]"),
                ("B", "df[(df['price'] >= 100) & (df['qty'] >= 2)]"),
                ("C", "df[df['price'] >= 100 & df['qty'] >= 2]"),
                ("D", "df.filter(price >= 100, qty >= 2)"),
            ],
            "B",
            "NumPy / Pandas 多條件布林陣列必須使用位元運算子 &（不可用 and），且因 & 優先權高於 >=，每個條件一定要用小括號包起來：(df['price'] >= 100) & (df['qty'] >= 2)！",
            "忘記加小括號是 Pandas 新手最常遇到的 Syntax/TypeError 之一，記住「條件必括號、連接用 & / |」！",
        )
    )

    # P.18 Summary
    slides.append(
        summary_slide(
            "Ch 11",
            "點擊底線檢核六大科學運算與視覺化核心心法",
            [
                ("bg-mint", "為什麼 <code>NumPy</code> 陣列向量化運算比原生 <code>list + for</code> 快上數十倍？", "同型態數字緊密連續排列在記憶體，底層整排平行計算免逐個檢查型態"),
                ("bg-sky", "在 NumPy / Pandas 中同時篩選兩個條件，應該用什麼運算子與括號？", "用 &（且）、|（或）、~（非），且每個比較條件都必須加小括號"),
                ("bg-indigo", "二維表格中 <code>axis=0</code> 與 <code>axis=1</code> 分別代表哪個方向？", "axis=0 往下跨列算各欄統計；axis=1 往右跨欄算每列統計"),
                ("bg-amber", "Pandas 用哪一行就能做出像 Excel 樞紐分析表一樣的分組加總？", "df.groupby('欄位').agg(...)"),
                ("bg-slate", "Matplotlib 畫圖避免中文標題變豆腐塊與負號異常，開頭必設哪兩個參數？", "plt.rcParams['font.sans-serif'] 與 plt.rcParams['axes.unicode_minus'] = False"),
                ("bg-mint", "匯出高解析度實驗報告圖表、同時避免標題被切邊的標準兩行？", "fig.tight_layout() 與 fig.savefig('out.png', dpi=300)"),
            ],
            next_href="py12_ai_app.html",
            next_label="最終章：Ch 12 AI 應用開發實戰（Gemini API × 智慧咖啡廳）→",
        )
    )

    write_deck(
        Path("Python/Slide/py11_data_science.html"),
        "Ch 11：科學運算與資料視覺化（NumPy / Pandas / Matplotlib）",
        "Ch 11：科學運算與資料視覺化 — NumPy、Pandas 與 Matplotlib",
        slides,
    )


if __name__ == "__main__":
    build()
