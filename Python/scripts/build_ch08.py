#!/usr/bin/env python3
"""
Build Ch 08: Object-Oriented Design in Python (22 slides).
Zero C/Java/CS prerequisites (AGENTS.md compliant), rich SVG concept diagrams,
modern Python OOP (@property, @dataclass, Composition, Inheritance, Polymorphism,
Unit Testing for classes).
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


def svg_dict_vs_object() -> str:
    return """<svg viewBox="0 0 920 200" width="100%" style="max-height:195px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
      <!-- Left: Scattered dict + functions -->
      <rect x="14" y="12" width="410" height="176" rx="14" fill="#fff7ed" stroke="#d97706" stroke-width="2.2"/>
      <text x="219" y="38" text-anchor="middle" font-size="14" font-weight="900" fill="#92400e">❌ 之前：資料與函式分家（容易裸奔改壞）</text>
      <rect x="34" y="54" width="175" height="62" rx="9" fill="#ffffff" stroke="#fbbf24" stroke-width="1.8"/>
      <text x="121" y="76" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0f172a" font-family="JetBrains Mono,monospace">member = {</text>
      <text x="121" y="94" text-anchor="middle" font-size="11" fill="#475569" font-family="JetBrains Mono,monospace">'name':'宇軒','pts':80}</text>
      <text x="121" y="110" text-anchor="middle" font-size="10" fill="#dc2626">誰都能偷改 pts = -999!</text>
      <rect x="228" y="54" width="176" height="62" rx="9" fill="#ffffff" stroke="#fbbf24" stroke-width="1.8"/>
      <text x="316" y="78" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0f172a" font-family="JetBrains Mono,monospace">update_pts(member)</text>
      <text x="316" y="96" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0f172a" font-family="JetBrains Mono,monospace">redeem_pts(member)</text>
      <text x="316" y="111" text-anchor="middle" font-size="10" fill="#b45309">字典要到處傳來傳去</text>
      <text x="219" y="158" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">鍵名打錯 'point' 要執行到一半才炸 KeyError！</text>

      <!-- Arrow -->
      <text x="460" y="108" text-anchor="middle" font-size="28" font-weight="900" fill="#0f766e">➔</text>

      <!-- Right: Cohesive Object -->
      <rect x="496" y="12" width="410" height="176" rx="14" fill="#f0fdfa" stroke="#0f766e" stroke-width="2.4"/>
      <text x="701" y="38" text-anchor="middle" font-size="14" font-weight="900" fill="#115e59">✅ 物件導向：把資料與技能打包在一起！</text>
      <rect x="524" y="52" width="354" height="118" rx="12" fill="#ffffff" stroke="#0f766e" stroke-width="2.2"/>
      <rect x="524" y="52" width="354" height="28" rx="10" fill="#0f766e"/>
      <text x="701" y="71" text-anchor="middle" font-size="12.5" font-weight="800" fill="#ffffff" font-family="JetBrains Mono,monospace">Member 物件（宇軒）</text>
      <text x="542" y="102" font-size="12" font-weight="800" fill="#0f172a" font-family="JetBrains Mono,monospace">📦 屬性：name='宇軒', _points=80</text>
      <line x1="538" y1="114" x2="864" y2="114" stroke="#cbd5e1" stroke-width="1.4"/>
      <text x="542" y="135" font-size="12" font-weight="800" fill="#0f766e" font-family="JetBrains Mono,monospace">⚡ 方法：.earn(pts)  /  .redeem(pts)</text>
      <text x="542" y="156" font-size="11" font-weight="700" fill="#16a34a">🛡️ 物件自己守護規則：點數絕不可能變負數！</text>
    </svg>"""


def svg_comp_vs_inh() -> str:
    return """<svg viewBox="0 0 920 195" width="100%" style="max-height:190px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
      <defs><marker id="ciarr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 1L10 5L0 9z" fill="#0f766e"/></marker></defs>
      <!-- Left: Composition Has-A -->
      <rect x="14" y="10" width="435" height="175" rx="14" fill="#f0fdfa" stroke="#0f766e" stroke-width="2.2"/>
      <text x="231" y="35" text-anchor="middle" font-size="14" font-weight="900" fill="#115e59">🧩 組合（Composition：Has-A「擁有」）</text>
      <rect x="34" y="54" width="145" height="62" rx="10" fill="#0f766e"/>
      <text x="106" y="80" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">Cart 購物車</text>
      <text x="106" y="100" text-anchor="middle" font-size="10.5" fill="#ccfbf1">self.items = [...]</text>
      <line x1="181" y1="85" x2="245" y2="85" stroke="#0f766e" stroke-width="3" class="flow-dash" marker-end="url(#ciarr)"/>
      <text x="213" y="76" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0f766e">包含多個</text>
      <rect x="252" y="54" width="175" height="62" rx="10" fill="#ffffff" stroke="#0f766e" stroke-width="2"/>
      <text x="339" y="80" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">Product 商品</text>
      <text x="339" y="100" text-anchor="middle" font-size="10.5" fill="#475569">name='拿鐵', price=120</text>
      <text x="231" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#115e59">像樂高積木：把小物件裝進大物件裡協同工作！</text>

      <!-- Right: Inheritance Is-A -->
      <rect x="470" y="10" width="436" height="175" rx="14" fill="#eef2ff" stroke="#4f46e5" stroke-width="2.2"/>
      <text x="688" y="35" text-anchor="middle" font-size="14" font-weight="900" fill="#312e81">🌳 繼承（Inheritance：Is-A「是一種」）</text>
      <rect x="598" y="48" width="180" height="36" rx="9" fill="#4f46e5"/>
      <text x="688" y="71" text-anchor="middle" font-size="12.5" font-weight="800" fill="#fff">Coupon（優惠券父類別）</text>
      <line x1="650" y1="84" x2="585" y2="112" stroke="#4f46e5" stroke-width="2.2"/>
      <line x1="726" y1="84" x2="790" y2="112" stroke="#4f46e5" stroke-width="2.2"/>
      <rect x="492" y="114" width="182" height="38" rx="9" fill="#ffffff" stroke="#4f46e5" stroke-width="2"/>
      <text x="583" y="138" text-anchor="middle" font-size="11.5" font-weight="800" fill="#312e81">ThresholdCoupon 滿額折</text>
      <rect x="698" y="114" width="188" height="38" rx="9" fill="#ffffff" stroke="#4f46e5" stroke-width="2"/>
      <text x="792" y="138" text-anchor="middle" font-size="11.5" font-weight="800" fill="#312e81">PercentCoupon 百分比折</text>
      <text x="688" y="172" text-anchor="middle" font-size="11.5" font-weight="700" fill="#3730a3">共享介面 .discount(sub)，讓結帳程式零 if/elif（多型）！</text>
    </svg>"""


def build():
    slides = []

    # P.01 Cover
    slides.append(
        cover_slide(
            "CH 08",
            "物件導向設計（OOP）：把資料與行為打包成聰明的物件",
            "class · __init__ / self · Encapsulation · @property · @dataclass · Composition · Inheritance · Polymorphism",
            "當系統從幾十行成長到幾百行，把資料散落在字典裡傳來傳去會越來越吃力！本章用「餅乾模具、銀行帳戶、優惠券多型」等生活比喻，帶你無痛掌握 Python 物件導向設計精髓，為 Ch 09 重構咖啡廳系統做好萬全準備！",
        )
    )

    # P.02 Roadmap
    slides.append(
        roadmap_slide(
            "Ch 08",
            22,
            [
                ("bg-mint", "STAGE 1 · 類別與物件基礎（P.3–5）", "為什麼用物件、class、__init__ 與 self", "看懂字典 vs 物件的差別，用「餅乾模具」比喻學會打造自帶資料與技能的類別。"),
                ("bg-sky", "STAGE 2 · 封裝、魔術方法與 Dataclass（P.6–9）", "@property 防呆、__str__ 與 @dataclass", "替資料裝上安全門避免點數變負數，善用魔術方法與現代 <code>@dataclass</code> 讓程式碼超精簡。"),
                ("bg-indigo", "STAGE 3 · 組合、繼承與多型（P.10–14）", "Has-A vs Is-A 與消滅 if/elif 的多型威力", "分清楚何時用組合、何時用繼承，用多型讓新增優惠券完全不用改寫結帳主流程！"),
                ("bg-amber", "STAGE 4 · 劇本、測試、Q&A 與測驗（P.15–22）", "兩場實務劇本、類別單元測試與檢核", "學會為類別寫單元測試、釐清 OOP 設計常見迷思、完成 2 題追蹤測驗與 6 張核心檢核卡。"),
            ],
            "學物件導向最重要的不是背術語，而是培養「讓每個物件管好自己分內的事」的直覺！",
        )
    )

    # P.03 Visual: Why OOP? Dict vs Object
    slides.append(f"""<section class="slide" data-title="圖解：為什麼需要物件導向？從散落字典到自帶技能的物件">
  <div class="slide-head">
    <span class="slide-tag tag-deep">VISUAL // 為什麼需要物件導向？</span>
    <h2 class="slide-h2">圖解：從「散落的字典」進化到「自帶技能的物件」</h2>
  </div>
  <div class="slide-body" style="justify-content:space-evenly;gap:10px;">
    <div class="panel bg-slate" style="padding:10px 12px;">
      {svg_dict_vs_object()}
    </div>
    <div class="diag-takeaway-grid">
      <div class="diag-takeaway-card"><strong>1. 資料＋行為綁一起</strong>會員的「點數（資料）」和「集點／折抵（行為）」收進同一個 <code>Member</code> 物件。</div>
      <div class="diag-takeaway-card"><strong>2. 自己保護規則</strong>外部不能亂塞負數點數，所有異動都經過物件自己的方法把關！</div>
      <div class="diag-takeaway-card"><strong>3. 呼叫像說人話</strong>原本寫 <code>update_pts(member, 50)</code>，現在優雅寫成 <code>member.redeem(50)</code>！</div>
    </div>
  </div>
{tip_bar("其實你早就用過物件了！字串的 <code>s.lower()</code>、清單的 <code>cart.append()</code>，全都是物件呼叫自己的方法；這一章只是教你「自己設計物件」！")}
</section>""")

    # P.04 class, __init__, self (Prof)
    r4 = render_runner(
        "cookie_class.py",
        """class Member:
    \"\"\"咖啡廳會員藍圖（餅乾模具）。\"\"\"
    def __init__(self, member_id: str, name: str, points: int = 0):
        # self 代表「正在被建立的這一個會員物件本身」
        self.member_id = member_id
        self.name = name
        self.points = points

    def greet(self) -> str:
        return f'歡迎回來，{self.name}！目前有 {self.points} 點'

# 用同一個模具，做出兩個彼此獨立的會員物件（實例 Instance）
m1 = Member('M01', '宇軒', 80)
m2 = Member('M02', '小美')

print(m1.greet())
print(m2.greet())
print('是同一個物件嗎？', m1 is m2)""",
        [
            {"line": 1, "vars": [], "note": "定義類別 Member（使用 PascalCase 大駝峰命名）"},
            {"line": 3, "vars": [], "note": "__init__ 在建立新物件時自動執行，負責設定初始屬性"},
            {"line": 13, "vars": [], "note": "建立第一位會員 m1，點數初始 80"},
            {"line": 14, "vars": [], "note": "建立第二位會員 m2，點數套用預設 0"},
        ],
        [
            "<strong>類別（Class）vs 實例（Instance）</strong>：<code>class Member</code> 是「餅乾模具」，<code>m1 = Member(...)</code> 與 <code>m2 = Member(...)</code> 是壓出來的「兩塊獨立餅乾」——改 <code>m1.points</code> 完全不會影響 <code>m2.points</code>！",
            "<strong><code>self</code> 是什麼？</strong>就是「這個物件自己」。呼叫 <code>m1.greet()</code> 時，Python 會自動把 <code>m1</code> 傳進第一個參數 <code>self</code>，所以方法裡才能讀到 <code>self.name</code>！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 1 · 類別與實例",
            tag_cls="tag-code",
            title="class、__init__ 與 self：餅乾模具與每塊餅乾的專屬資料",
            bg="bg-mint",
            sfx="CLASS & SELF",
            role="prof",
            bubble_html="把 <strong><code>class</code>（類別）</strong>想成「餅乾模具」，用它做出來的每個<strong>物件（實例）</strong>就像一塊獨立的餅乾！<code>__init__</code> 會在餅乾誕生的那刻自動跑一次，替它刻上專屬名字與初始點數；<code>self</code> 就是「這塊餅乾自己」！",
            kp_title="寫第一個 Class 的三個基本規則：",
            kp_items=[
                "<strong>命名慣例</strong>：類別名用大駝峰 <code>PascalCase</code>（如 <code>Member</code>、<code>OrderItem</code>）。",
                "<strong><code>__init__(self, ...)</code></strong>：建立物件時自動執行，把屬性綁在 <code>self.xxx</code>。",
                "<strong>呼叫時不用傳 <code>self</code></strong>：寫 <code>m1.greet()</code>，Python 會自動幫你把 <code>m1</code> 塞給 <code>self</code>！",
            ],
            right_html=r4,
            tip="千萬別忘了在每個方法的第一個參數寫 <code>self</code>，漏寫的話呼叫時會噴 <code>TypeError: takes 0 positional arguments but 1 was given</code>！",
        )
    )

    # P.05 Methods & State Protection (TA)
    r5 = render_runner(
        "member_methods.py",
        """class Member:
    def __init__(self, name: str, points: int = 0):
        self.name = name
        self.points = points

    def earn(self, amount_paid: int) -> int:
        gained = amount_paid // 50
        self.points += gained
        return gained

    def redeem(self, want_pts: int) -> int:
        if want_pts < 0:
            raise ValueError('折抵點數不可為負數')
        if want_pts > self.points:
            raise ValueError(f'點數不足（目前僅剩 {self.points} 點）')
        self.points -= want_pts
        return want_pts

m = Member('宇軒', points=80)
used = m.redeem(50)
gained = m.earn(300)
print(f'{m.name} 折抵 {used} 點、新贈 {gained} 點 → 剩餘 {m.points} 點')""",
        [
            {"line": 6, "vars": [], "note": "earn() 方法依實付金額自動換算贈點並累加"},
            {"line": 11, "vars": [], "note": "redeem() 方法在扣點前主動檢查負數與餘額不足"},
            {"line": 20, "vars": [], "note": "呼叫 m.redeem(50) 安全扣掉 50 點"},
            {"line": 21, "vars": [], "note": "呼叫 m.earn(300) 自動贈送 6 點，剩餘 36 點"},
        ],
        [
            "<strong>物件自己守護商業規則</strong>：以前任何地方都能直接寫 <code>member['points'] -= 999</code> 讓點數變負數；現在透過 <code>m.redeem()</code>，物件會自己擋掉不合法操作！",
            "<strong>方法也能回傳結果</strong>：<code>m.earn(300)</code> 一邊更新 <code>self.points</code>，一邊把本次贈送的 <code>6</code> 點回傳給收據印出來，非常順手。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 1 · 方法與防呆",
            tag_cls="tag-code",
            title="方法（Method）與狀態守護：讓物件自己把關規則",
            bg="bg-sky",
            sfx="METHODS!",
            role="ta",
            bubble_html="幫 <code>Member</code> 加上 <code>earn()</code>（集點）跟 <code>redeem()</code>（折抵）兩個方法後，整個程式碼讀起來瞬間像自然語言：<code>m.redeem(50)</code>、<code>m.earn(300)</code>——而且餘額不夠時物件會自己跳出來喊停！",
            kp_title="好方法設計的三個心法：",
            kp_items=[
                "<strong>動詞命名</strong>：<code>earn()</code>、<code>redeem()</code>、<code>deduct()</code> 一看就懂動作。",
                "<strong>入口驗證</strong>：在修改 <code>self.points</code> 前先擋掉負數與超額扣點。",
                "<strong>高內聚</strong>：所有關於「點數怎麼算」的規則全部集中在 <code>Member</code> 裡！",
            ],
            right_html=r5,
            tip="但如果有人還是直接寫 <code>m.points = -500</code> 繞過方法硬改怎麼辦？下一頁我們就用「封裝與 <code>@property</code>」裝上安全門！",
        )
    )

    # P.06 Encapsulation & @property (Prof)
    r6 = render_runner(
        "property_guard.py",
        """class Product:
    def __init__(self, name: str, price: int):
        self.name = name
        self._price = 0
        self.price = price          # 故意走下面的 setter 驗證！

    @property
    def price(self) -> int:
        \"\"\"外部讀取 p.price 時自動呼叫。\"\"\"
        return self._price

    @price.setter
    def price(self, value: int) -> None:
        \"\"\"外部設定 p.price = ... 時自動把關！\"\"\"
        if value < 0:
            raise ValueError(f'價格不可為負數：{value}')
        self._price = value

latte = Product('拿鐵', 120)
latte.price = 130                   # 合法調價
print(f'{latte.name} 目前售價：{latte.price} 元')
try:
    latte.price = -50               # 觸發安全門攔截！
except ValueError as e:
    print('🛡️ 安全門攔截：', e)""",
        [
            {"line": 5, "vars": [], "note": "初始化時也走 self.price = price 觸發 setter 驗證"},
            {"line": 7, "vars": [], "note": "@property 讓方法能像普通屬性 p.price 一樣讀取"},
            {"line": 12, "vars": [], "note": "@price.setter 在外部賦值時自動把關防負數"},
            {"line": 23, "vars": [], "note": "試圖設定 -50 元立刻被安全門攔截！"},
        ],
        [
            "<strong>單底線 <code>_price</code> 的約定</strong>：在 Python 裡，屬性開頭加一條底線 <code>_</code> 代表「這是內部保護欄位，外部請透過 <code>@property</code> 存取，不要直接硬改」。",
            "<strong>唯讀屬性超簡單</strong>：如果只寫 <code>@property</code>、不寫 <code>@xxx.setter</code>，該屬性就會變成「只能看、不能改」的唯讀欄位（例如訂單總金額）！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 2 · 封裝與 @property",
            tag_cls="tag-deep",
            title="封裝（Encapsulation）與 @property：替重要屬性裝上安全門",
            bg="bg-indigo",
            sfx="@PROPERTY",
            role="prof",
            bubble_html="<strong>封裝</strong>就像給家門裝上智慧電子鎖：內部真實資料存放在 <code>self._price</code>，外部看起來還是在寫親切的 <code>latte.price = 130</code>，但背後其實悄悄經過 <strong><code>@price.setter</code></strong> 檢查——只要有人塞負數就立刻擋掉！",
            kp_title="封裝三寶一次上手：",
            kp_items=[
                "<strong><code>self._price</code></strong>：單底線標示內部保護資料。",
                "<strong><code>@property</code></strong>：讓外部能用 <code>p.price</code> 優雅讀取（不加括號）。",
                "<strong><code>@price.setter</code></strong>：賦值時自動驗證合法性，拒絕髒資料入侵！",
            ],
            right_html=r6,
            tip="<code>@property</code> 也能拿來做「即時計算屬性」（例如 <code>@property def is_low_stock(self): return self._stock < 3</code>），完全不會出現資料不同步！",
        )
    )

    # P.07 Dunder Methods (__str__, __repr__, __eq__) (TA)
    r7 = render_runner(
        "dunder_methods.py",
        """class Drink:
    def __init__(self, name: str, price: int):
        self.name = name
        self.price = price

    def __str__(self) -> str:
        # 給使用者看的友善文字（print 時自動呼叫）
        return f'☕ {self.name}（NT$ {self.price}）'

    def __repr__(self) -> str:
        # 給開發者除錯看的精確表示（清單印出時自動呼叫）
        return f'Drink(name={self.name!r}, price={self.price})'

    def __eq__(self, other) -> bool:
        # 定義 == 何時算「內容相同」
        return isinstance(other, Drink) and (self.name, self.price) == (other.name, other.price)

d1 = Drink('拿鐵', 120)
d2 = Drink('拿鐵', 120)
print('print(d1)：', d1)
print('清單內顯示：', [d1])
print('內容相等嗎 (==)：', d1 == d2)""",
        [
            {"line": 6, "vars": [], "note": "__str__ 控制 print(obj) 顯示給人的友善文字"},
            {"line": 10, "vars": [], "note": "__repr__ 控制清單或除錯面板顯示的精確長相"},
            {"line": 14, "vars": [], "note": "__eq__ 讓 == 比較內容而不是比較記憶體位址"},
            {"line": 22, "vars": [], "note": "d1 == d2 現在回傳 True！"},
        ],
        [
            "<strong>沒有寫 <code>__str__</code> 會發生什麼？</strong>印出來會變成沒人看得懂的 <code>&lt;__main__.Drink object at 0x104a8f&gt;</code>！補上 <code>__str__</code> 與 <code>__repr__</code> 除錯幸福感瞬間倍增。",
            "<strong>魔術方法（雙底線 Dunder）</strong>：Python 內建的 <code>print()</code>、<code>==</code>、<code>len()</code>、<code>+</code> 背後都在呼叫對應的 <code>__str__</code>、<code>__eq__</code>、<code>__len__</code>、<code>__add__</code>！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 2 · 魔術方法",
            tag_cls="tag-code",
            title="魔術方法：__str__、__repr__ 與 __eq__ 讓物件融入 Python",
            bg="bg-sky",
            sfx="DUNDER!",
            role="ta",
            bubble_html="你有沒有遇過 <code>print(my_obj)</code> 印出一串火星文 <code>&lt;object at 0x102a...&gt;</code>，或是兩個內容一樣的物件用 <code>==</code> 比竟然是 <code>False</code>？只要幫類別加上 <strong><code>__str__</code>、<code>__repr__</code>、<code>__eq__</code></strong>，你的物件就能像內建型態一樣自然好用！",
            kp_title="三大最常用魔術方法：",
            kp_items=[
                "<strong><code>__str__</code></strong>：給使用者看的漂亮文字（<code>print()</code>、<code>f'{d}'</code>）。",
                "<strong><code>__repr__</code></strong>：給開發者除錯看的完整資訊（清單內、追蹤面板）。",
                "<strong><code>__eq__</code></strong>：自訂 <code>==</code> 比對規則（比內容而不是比位址）。",
            ],
            right_html=r7,
            tip="如果覺得每個類別都要手寫 <code>__init__</code>、<code>__repr__</code>、<code>__eq__</code> 太重複，下一頁的 <code>@dataclass</code> 會讓你愛不釋手！",
        )
    )

    # P.08 @dataclass (Prof)
    r8 = render_runner(
        "dataclass_demo.py",
        """from dataclasses import dataclass, field

@dataclass
class OrderItem:
    name: str
    unit_price: int
    qty: int = 1

    @property
    def subtotal(self) -> int:
        return self.unit_price * self.qty

@dataclass
class Order:
    member_name: str
    # 可變預設清單在 dataclass 要用 field(default_factory=list) 防共享！
    items: list[OrderItem] = field(default_factory=list)

a = OrderItem('拿鐵', 120, 2)
b = OrderItem('拿鐵', 120, 2)
print('自動產生的 repr：', a)
print('小計：', a.subtotal, '| 自動支援 ==：', a == b)""",
        [
            {"line": 3, "vars": [], "note": "@dataclass 自動幫你產生 __init__、__repr__ 與 __eq__！"},
            {"line": 9, "vars": [], "note": "一樣可以自由加上 @property 或自訂方法"},
            {"line": 17, "vars": [], "note": "清單欄位用 field(default_factory=list)，自動避開共用陷阱"},
            {"line": 22, "vars": [], "note": "不用手寫 __eq__，a == b 直接回傳 True！"},
        ],
        [
            "<strong>現代 Python 開發必備神器</strong>：只要在類別上方貼一行 <code>@dataclass</code>，Python 就會自動幫你把 <code>__init__</code>、<code>__repr__</code>、<code>__eq__</code> 全部生好，少寫 70% 樣板碼！",
            "<strong>加碼防呆 <code>@dataclass(frozen=True)</code></strong>：加上 <code>frozen=True</code> 會讓物件建立後「完全不可修改」，像強化版的 <code>tuple</code> 卻又有清楚的欄位名稱！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 2 · 現代語法",
            tag_cls="tag-code",
            title="現代 Python 神器：@dataclass 五行搞定資料類別",
            bg="bg-mint",
            sfx="@DATACLASS",
            role="prof",
            bubble_html="剛才看到 <code>__init__</code>、<code>__repr__</code>、<code>__eq__</code> 寫了二十行有點手痠對吧？Python 3.7 之後內建了超受歡迎的 <strong><code>@dataclass</code></strong>——只要宣告欄位與型別，這三個方法全部自動幫你寫好，程式碼瞬間乾淨俐落！",
            kp_title="使用 @dataclass 的三大重點：",
            kp_items=[
                "<strong>自動生成三寶</strong>：<code>__init__</code>、<code>__repr__</code>、<code>__eq__</code> 免手寫。",
                "<strong>清單預設值用 <code>field(default_factory=list)</code></strong>：徹底杜絕可變預設參數地雷。",
                "<strong>依然可加方法</strong>：搭配 <code>@property</code> 算小計、算總價超優雅！",
            ],
            right_html=r8,
            tip="在 Ch 09 重構咖啡廳系統時，我們就會用 <code>@dataclass</code> 來打造清爽的 <code>Product</code> 與 <code>OrderItem</code>！",
        )
    )

    # P.09 Visual: Composition (Has-A) vs Inheritance (Is-A)
    slides.append(f"""<section class="slide" data-title="圖解：組合（Has-A）vs 繼承（Is-A）該怎麼選？">
  <div class="slide-head">
    <span class="slide-tag tag-deep">VISUAL // 物件關係設計核心</span>
    <h2 class="slide-h2">圖解：組合（Has-A「擁有」）vs 繼承（Is-A「是一種」）</h2>
  </div>
  <div class="slide-body" style="justify-content:space-evenly;gap:10px;">
    <div class="panel bg-slate" style="padding:10px 12px;">
      {svg_comp_vs_inh()}
    </div>
    <div class="diag-takeaway-grid">
      <div class="diag-takeaway-card"><strong>優先用「組合」拼裝大系統</strong>問自己：「A <strong>擁有</strong> B 嗎？」購物車擁有商品、商店擁有庫存 → 全部用組合！</div>
      <div class="diag-takeaway-card"><strong>確實「是一種」才用「繼承」</strong>「滿額折價券」確實<strong>是一種</strong>「優惠券」，彼此可互換 → 適合用繼承＋多型！</div>
      <div class="diag-takeaway-card"><strong>別為了省幾行亂繼承</strong>不要讓「購物車繼承商品」這種怪關係出現——結構不對後面會超難改！</div>
    </div>
  </div>
{tip_bar("記住業界流傳數十年的設計名言：「Favor composition over inheritance（優先使用組合，謹慎使用繼承）」！")}
</section>""")

    # P.10 Composition in Action (Prof)
    r10 = render_runner(
        "composition_cart.py",
        """from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: int

class Cart:
    \"\"\"購物車透過「組合」管理多個 (Product, qty) 項目。\"\"\"
    def __init__(self):
        self.items: list[tuple[Product, int]] = []

    def add(self, product: Product, qty: int = 1) -> None:
        if qty <= 0:
            raise ValueError('數量須大於 0')
        self.items.append((product, qty))

    def total(self) -> int:
        return sum(p.price * qty for p, qty in self.items)

latte = Product('拿鐵', 120)
scone = Product('司康', 75)

cart = Cart()
cart.add(latte, 2)
cart.add(scone, 2)
print('購物車品項數：', len(cart.items), '| 總金額：', cart.total(), '元')""",
        [
            {"line": 4, "vars": [], "note": "用 @dataclass 定義小零件 Product"},
            {"line": 8, "vars": [], "note": "Cart 透過 self.items 組合多個 Product"},
            {"line": 25, "vars": [], "note": "加入 2 杯拿鐵與 2 個司康"},
            {"line": 27, "vars": [], "note": "直接呼叫 cart.total() 算出總金額 390 元"},
        ],
        [
            "<strong>樂高積木式的設計</strong>：<code>Product</code> 只管品名跟價格，<code>Cart</code> 只管放進去跟算總價，各自單純好測，拼在一起就能完成複雜功能！",
            "<strong>彈性極高</strong>：未來想把 <code>Product</code> 加上 <code>category</code> 或 <code>cost</code> 欄位，<code>Cart</code> 完全不受影響。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 3 · 物件組合",
            tag_cls="tag-code",
            title="物件組合（Composition）：把小物件拼裝成大系統",
            bg="bg-mint",
            sfx="HAS-A!",
            role="prof",
            bubble_html="就像一台汽車是由引擎、輪胎、方向盤「組合」起來一樣，我們用 <code>Product</code> 當小零件、<code>Cart</code> 當外殼把它們裝進去。<code>cart.add(latte, 2)</code>、<code>cart.total()</code> 讀起來是不是超級直覺？",
            kp_title="組合設計三大優點：",
            kp_items=[
                "<strong>職責清楚</strong>：<code>Product</code> 管單價，<code>Cart</code> 管集合與加總。",
                "<strong>低耦合</strong>：換掉內部小零件不會牽連整台機器。",
                "<strong>最符合真實世界</strong>：訂單擁有品項、商店擁有庫存與會員！",
            ],
            right_html=r10,
            tip="當你不確定兩個類別該用組合還是繼承時，90% 的情況選「組合」都會更乾淨好維護！",
        )
    )

    # P.11 Inheritance & super() (TA)
    r11 = render_runner(
        "inheritance_coupon.py",
        """class Coupon:
    \"\"\"所有優惠券的共同父類別。\"\"\"
    def __init__(self, code: str):
        self.code = code

    def discount(self, subtotal: int) -> int:
        return 0  # 預設不折抵

class ThresholdCoupon(Coupon):
    \"\"\"滿額折現券（繼承 Coupon）。\"\"\"
    def __init__(self, code: str, min_spend: int, off: int):
        super().__init__(code)     # 呼叫父類別設定 self.code
        self.min_spend = min_spend
        self.off = off

    def discount(self, subtotal: int) -> int:
        return self.off if subtotal >= self.min_spend else 0

class PercentCoupon(Coupon):
    \"\"\"打折券（繼承 Coupon）。\"\"\"
    def __init__(self, code: str, rate: float):
        super().__init__(code)
        self.rate = rate

    def discount(self, subtotal: int) -> int:
        return round(subtotal * self.rate)

c1 = ThresholdCoupon('SAVE40', min_spend=300, off=40)
c2 = PercentCoupon('VIP15', rate=0.15)
print(c1.code, '折抵：', c1.discount(390), '元')
print(c2.code, '折抵：', c2.discount(390), '元')""",
        [
            {"line": 1, "vars": [], "note": "定義父類別 Coupon，約定所有優惠券都有 .code 與 .discount()"},
            {"line": 12, "vars": [], "note": "super().__init__(code) 沿用父類別初始化，不重複寫"},
            {"line": 16, "vars": [], "note": "覆寫（Override）discount() 實作滿額折規則"},
            {"line": 25, "vars": [], "note": "PercentCoupon 覆寫 discount() 實作百分比折扣"},
        ],
        [
            "<strong><code>super()</code> 的作用</strong>：讓子類別直接沿用父類別的初始化邏輯（例如設定 <code>self.code</code>），再補上自己獨有的屬性（如 <code>min_spend</code>、<code>off</code>）。",
            "<strong>覆寫（Override）</strong>：父類別定義共同介面 <code>discount(subtotal)</code>，每個子類別各自提供專屬的計算方式——這正是下一頁「多型」的基礎！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 3 · 繼承與覆寫",
            tag_cls="tag-code",
            title="繼承（Inheritance）與 super()：共享骨架、特化規則",
            bg="bg-sky",
            sfx="IS-A!",
            role="ta",
            bubble_html="「滿 300 折 40 券」跟「85 折券」都<strong>是一種 <code>Coupon</code></strong>，差別只在折扣公式不同！透過繼承，它們共享 <code>code</code> 屬性與 <code>.discount(subtotal)</code> 的統一接口，各自覆寫自己的公式就好！",
            kp_title="繼承三大關鍵字：",
            kp_items=[
                "<strong><code>class Child(Parent):</code></strong>：宣告子類別繼承父類別。",
                "<strong><code>super().__init__(...)</code></strong>：呼叫父類別建構子避免重複碼。",
                "<strong>方法覆寫（Override）</strong>：子類別重新定義同名方法提供專屬行為。",
            ],
            right_html=r11,
            tip="繼承層數建議保持在 <strong>2～3 層以內</strong>就好——太深的繼承樹會讓人找不到方法到底定義在哪一層！",
        )
    )

    # P.12 Polymorphism: Killing if/elif chains! (Prof)
    r12 = render_runner(
        "polymorphism_magic.py",
        """class Coupon:
    def discount(self, subtotal: int) -> int: return 0

class Save40(Coupon):
    def discount(self, subtotal: int) -> int:
        return 40 if subtotal >= 300 else 0

class Vip15(Coupon):
    def discount(self, subtotal: int) -> int:
        return round(subtotal * 0.15)

# 新增「週年慶半價上限 100 元」——完全不用改下面的 checkout_price()！
class AnniversaryCap(Coupon):
    def discount(self, subtotal: int) -> int:
        return min(100, subtotal // 2)

# ⭐ 多型威力：結帳函式完全沒有任何 if coupon == ...！
def checkout_price(subtotal: int, coupon: Coupon) -> int:
    return subtotal - coupon.discount(subtotal)

for c in [Coupon(), Save40(), Vip15(), AnniversaryCap()]:
    print(f'{type(c).__name__:<15} -> 實付 {checkout_price(390, c)} 元')""",
        [
            {"line": 13, "vars": [], "note": "隨時新增一種全新的優惠券類別 AnniversaryCap"},
            {"line": 18, "vars": [], "note": "checkout_price 完全不用管傳進來的是哪種券，統一呼叫 coupon.discount()！"},
            {"line": 21, "vars": [], "note": "迴圈把四種不同優惠券交給同一個結帳函式，各自自動算出對應金額！"},
        ],
        [
            "<strong>這就是「多型（Polymorphism）」與開放封閉原則（OCP）</strong>：對「擴充新優惠券」開放（直接新增小類別），對「修改結帳核心」封閉（<code>checkout_price</code> 一行都不用改）！",
            "<strong>對比 Ch 07 的 <code>if coupon == 'SAVE40': ... elif coupon == 'VIP15': ...</code></strong>：Ch 07 每多一個活動就要回來改核心 <code>if/elif</code>，而多型讓你永遠不必動到舊程式！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 3 · 多型魔法",
            tag_cls="tag-deep",
            title="多型（Polymorphism）的威力：徹底消滅滿滿的 if / elif！",
            bg="bg-indigo",
            sfx="NO IF/ELIF!",
            role="prof",
            bubble_html="物件導向最迷人的招式就是<strong>多型</strong>！你看第 18 行的 <code>checkout_price(subtotal, coupon)</code>——裡面<strong>半個 <code>if</code> 都沒有</strong>，只要呼叫 <code>coupon.discount(subtotal)</code>，不管以後老闆發明 10 種新優惠券，結帳核心都一行不用改！",
            kp_title="多型帶來的三大超能力：",
            kp_items=[
                "<strong>統一呼叫介面</strong>：不同類別提供同名方法 <code>.discount(subtotal)</code>。",
                "<strong>零修改擴充（OCP）</strong>：新增活動只需加一個新類別，絕不改壞舊活動！",
                "<strong>空物件技巧</strong>：不折抵就傳一個 <code>Coupon()</code>（回傳 0），連 <code>if coupon is None:</code> 都省了！",
            ],
            right_html=r12,
            tip="這招我們馬上會在 Ch 09 的咖啡廳系統重構中派上大用場！",
        )
    )

    # P.13 Class Attribute vs Instance Attribute (Prof)
    r13 = render_runner(
        "class_vs_instance.py",
        """class CafeMember:
    # 類別屬性：全體會員共享的固定規則（不可變常數最安全！）
    POINTS_PER_DOLLAR_STEP = 50
    total_members = 0

    def __init__(self, name: str):
        # 實例屬性：每位會員各自獨立擁有
        self.name = name
        self.orders: list[str] = []     # ✅ 寫在 __init__ 裡，每人各自獨立！
        CafeMember.total_members += 1

a = CafeMember('宇軒')
b = CafeMember('小美')
a.orders.append('拿鐵')

print('宇軒訂單：', a.orders, '| 小美訂單：', b.orders)
print('目前總會員數：', CafeMember.total_members)""",
        [
            {"line": 3, "vars": [], "note": "類別屬性放在 class 內、__init__ 外，全體共享"},
            {"line": 9, "vars": [], "note": "清單等可變資料一定要寫在 __init__ 的 self.xxx 裡！"},
            {"line": 14, "vars": [], "note": "只改宇軒的訂單，小美完全不受影響"},
        ],
        [
            "<strong>新手最常踩的類別屬性地雷</strong>：如果你把 <code>orders = []</code> 寫在 <code>class</code> 最上方（而不是 <code>__init__</code> 裡），全店所有會員就會「共用同一張訂單清單」，A 點咖啡竟然跑進 B 的清單！",
            "<strong>簡單口訣</strong>：全體共用的常數或計數器放類別屬性；每個物件各自的資料（特別是 <code>list</code> / <code>dict</code>）一律放 <code>__init__</code> 的 <code>self.xxx</code>！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 3 · 屬性避雷",
            tag_cls="tag-code",
            title="類別屬性 vs 實例屬性：別讓所有物件共用同一個清單！",
            bg="bg-amber",
            sfx="CLASS ATTR",
            role="prof",
            bubble_html="寫類別時有個跟 <code>bag=[]</code> 很像的大坑：如果你把 <code>orders = []</code> 直接寫在 <code>class</code> 下面而不是 <code>__init__</code> 裡，它會變成<strong>全體共享的類別屬性</strong>！記住：屬於個別物件的可變容器，一定要建在 <code>__init__</code> 的 <code>self.xxx</code> 裡。",
            kp_title="分辨兩者的黃金法則：",
            kp_items=[
                "<strong>類別屬性</strong>：全體共享的設定常數（如 <code>TAX_RATE = 0.05</code>）或實例總數。",
                "<strong>實例屬性（<code>self.xxx</code>）</strong>：每個物件獨立的姓名、點數、清單。",
                "<strong>防踩雷</strong>：絕不把 <code>[]</code> 或 <code>{}</code> 當成會被修改的類別屬性！",
            ],
            right_html=r13,
            tip="改用 <code>@dataclass</code> 配 <code>field(default_factory=list)</code> 也能從根源自動杜絕這個地雷！",
        )
    )

    # P.14 Scenario 1: Naked Dict Points Bug
    slides.append(
        scenario_slide(
            "會員點數怎麼變成 -500 了？沒有封裝的資料裸奔現場！",
            [
                ("bg-amber", "NEGATIVE?!", "student", "", "老師，我們活動頁面上線後，客服回報有位會員的點數竟然變成 <strong><code>-500</code> 點</strong>！我查了半天，結果是有支新寫的活動腳本直接寫了 <code>member['points'] -= 580</code>，完全沒檢查餘額！"),
                ("bg-indigo", "NO GUARD!", "ta", "", "這就是「資料裸奔」的代價！當資料只是個普通字典，系統裡 20 支檔案誰都能直接改 <code>member['points']</code>，你根本防不住哪個隊友忘記檢查！"),
                ("bg-sky", "ENCAPSULATE", "student", "", "所以換成 <code>Member</code> 類別，把點數藏在 <code>_points</code> 並規定一律走 <code>member.redeem()</code> 或 <code>@points.setter</code> 把關，任何腳本想扣成負數都會立刻被擋下！"),
                ("bg-mint", "PROTECTED!", "prof", "", "沒錯！封裝不是為了把程式寫複雜，而是讓「正確的事很容易做、搞壞資料的事不可能發生」！"),
            ],
            "把商業規則守在物件自己的方法裡，比在 10 個外部檔案到處複製貼上 <code>if points &lt; 0:</code> 安全一百倍！",
        )
    )

    # P.15 Scenario 2: Endless if/elif Coupon Maintenance
    slides.append(
        scenario_slide(
            "行銷部每週出新活動，結帳核心程式碼改到快崩潰！",
            [
                ("bg-amber", "AGAIN?!", "student", "", "行銷部這週出「滿 300 折 40」、下週出「買兩杯打 85 折」、月底又要出「壽星上限折 100」……我每次都要去改結帳主函式那一大串 <code>if/elif/elif</code>，上周還不小心把舊活動改壞了！"),
                ("bg-indigo", "POLYMORPH!", "ta", "", "這正是<strong>多型（Polymorphism）</strong>的主場！把每種活動做成獨立的 <code>Coupon</code> 子類別，每個類別只管寫自己的 <code>discount(subtotal)</code>！"),
                ("bg-sky", "OPEN/CLOSED", "student", "", "哇！那下個月再出新活動，我只要新增一個 5 行的小類別，結帳主函式<strong>連一行都不用打開修改</strong>，舊活動也完全不可能被改壞！"),
                ("bg-mint", "OCP WIN!", "prof", "", "這就是物件導向裡最有名的<strong>開放封閉原則（OCP）</strong>：對擴充新功能開放、對修改穩定核心封閉！"),
            ],
            "只要看到一段 <code>if kind == 'A': ... elif kind == 'B': ... elif kind == 'C': ...</code> 一直越長越長，就是該請出多型的最佳時機！",
        )
    )

    # P.16 Unit Testing for Classes (TA)
    r16 = render_runner(
        "test_oop_units.py",
        """class Member:
    def __init__(self, name: str, points: int = 0):
        self.name = name
        self._points = points

    @property
    def points(self) -> int:
        return self._points

    def redeem(self, pts: int) -> int:
        if pts < 0 or pts > self._points:
            raise ValueError('折抵點數不合法')
        self._points -= pts
        return pts

# === 針對類別的每一個行為寫單元測試（3A 模式）===
def test_member_redeem_ok():
    m = Member('宇軒', points=80)         # Arrange
    used = m.redeem(50)                  # Act
    assert used == 50 and m.points == 30 # Assert

def test_member_redeem_rejects_overdraft():
    m = Member('小美', points=20)
    try:
        m.redeem(50)                     # 超過現有點數，必須拋出 ValueError！
        assert False, '應該要報錯卻沒報錯！'
    except ValueError:
        assert m.points == 20            # 驗證失敗後原點數毫髮無傷！

for fn in [test_member_redeem_ok, test_member_redeem_rejects_overdraft]:
    fn()
    print(f'✅ PASS: {fn.__name__}')""",
        [
            {"line": 17, "vars": [], "note": "測試正常折抵：80 點扣 50 點後剩 30 點"},
            {"line": 22, "vars": [], "note": "測試超額折抵：驗證真的有拋出 ValueError 且餘額不變！"},
            {"line": 30, "vars": [], "note": "依序跑完兩個類別單元測試全部過關"},
        ],
        [
            "<strong>替類別寫測試一樣走 3A 模式</strong>：Arrange 建立物件實例 → Act 呼叫方法 → Assert 驗證回傳值與物件最新屬性！",
            "<strong>驗證異常防呆</strong>：像第 24–28 行這樣用 <code>try / except ValueError</code>（或 <code>pytest.raises(ValueError)</code>），不但測它有沒有報錯，還順便確認「報錯後餘額沒有被誤扣」！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 4 · 類別單元測試",
            tag_cls="tag-code",
            title="單元測試實戰：如何替一個 Class 寫完整的測試案例？",
            bg="bg-mint",
            sfx="TEST CLASS!",
            role="ta",
            bubble_html="把 Ch 06 學到的 3A 單元測試搬到類別上一樣順手！測正常行為時檢查「回傳值＋物件屬性」，測防呆行為時更要確認「<strong>拋出預期錯誤，而且原屬性沒被改壞</strong>」！",
            kp_title="測試類別的兩個檢查重點：",
            kp_items=[
                "<strong>測狀態變化</strong>：呼叫 <code>m.redeem(50)</code> 後確認 <code>m.points == 30</code>。",
                "<strong>測異常不變性</strong>：超額扣點報錯後，<code>m.points</code> 必須保持原值 20！",
                "<strong>每個測試各自建新物件</strong>：避免測試 A 改壞測試 B 的資料。",
            ],
            right_html=r16,
            tip="有了這套測試觀念，下一章 Ch 09 我們重構整套咖啡廳系統時，每寫完一個 Class 都能立刻自動驗收！",
        )
    )

    # P.17 QA 1
    slides.append(
        qa_slide(
            "深度觀念辨析 ①：什麼時候該寫 class，什麼時候用 dict / 函式就好？",
            [
                ("學了物件導向之後，是不是以後每一支 Python 程式都要寫 <code>class</code>？",
                 "<strong>千萬不要！</strong>如果只是一支 20 行的一次性資料清洗腳本、或純數學轉換（輸入 → 輸出），用函式搭配 <code>dict</code> / <code>list</code> 最快最直覺！當資料有「長期演進的狀態、保護規則、或多種可互換策略（如優惠券）」時，才最適合請出 <code>class</code>！"),
                ("為什麼每個方法都要寫 <code>self</code>，不能像某些語言那樣省略嗎？",
                 "這是 Python《The Zen of Python》的「Explicit is better than implicit（明示勝於暗示）」哲學！看到 <code>self.points</code> 就一眼知道這是物件的屬性，看到 <code>points</code> 就知道是區域變數，完全不會搞混！"),
                ("<code>@dataclass</code> 跟一般 <code>class</code> 可以混用嗎？",
                 "完全可以！<code>@dataclass</code> 本質上就是幫你自動產生 <code>__init__</code>、<code>__repr__</code>、<code>__eq__</code> 的普通 <code>class</code>，裡面一樣可以寫方法、<code>@property</code>、甚至繼承其他類別！"),
            ],
            "好工程師不會硬套 OOP，而是看問題規模挑選最舒服的工具：小腳本用函式、複雜有狀態的系統用物件！",
        )
    )

    # P.18 QA 2
    slides.append(
        qa_slide(
            "深度觀念辨析 ②：為什麼常說「優先用組合，謹慎用繼承」？",
            [
                ("繼承可以省下重複程式碼，為什麼反而要謹慎使用？",
                 "因為繼承會把父類別跟子類別「緊密綁死」！一旦父類別改了一個內部細節，底下 5 個子類別可能全部跟著出錯；而<strong>組合</strong>只依賴公開方法，抽換零件超級自由！"),
                ("那什麼情況下用繼承最漂亮？",
                 "滿足兩個條件時：① 語意上真的是「<strong>是一種（Is-A）</strong>」（如 <code>PercentCoupon</code> 是一種 <code>Coupon</code>）；② 你需要用<strong>多型</strong>讓外層用同一段程式碼統一呼叫所有子類別（如 <code>coupon.discount(sub)</code>）。"),
                ("如果只是想讓不同物件擁有相同的「某個能力」（例如都能 <code>.discount()</code>），Python 一定要繼承同一個父類別嗎？",
                 "其實 Python 支援著名的「<strong>鴨子型別（Duck Typing）</strong>」——只要它走起來像鴨子、叫起來像鴨子（有提供 <code>.discount()</code> 方法），不用繼承也能多型呼叫！不過加上共同父類別（或 <code>Protocol</code>）能讓團隊與 IDE 型別提示更清楚。"),
            ],
            "記住口訣：拼裝零件用「組合（Has-A）」，同家族多型互換用「繼承（Is-A）」！",
        )
    )

    # P.19 Quiz 1
    slides.append(
        quiz_slide(
            "OOP 追蹤測驗 ①：類別屬性共享 vs 實例屬性獨立",
            """class Box:
    shared = []
    def __init__(self, tag):
        self.tag = tag
        self.own = []

a = Box('A')
b = Box('B')
a.shared.append(1)
a.own.append(1)
print(b.shared, b.own)""",
            "請問執行左側程式碼後，<code>b.shared</code> 與 <code>b.own</code> 會印出什麼？",
            [
                ("A", "[] []"),
                ("B", "[1] [1]"),
                ("C", "[1] []"),
                ("D", "[] [1]"),
            ],
            "C",
            "shared 定義在 class 下方是全體共享的類別屬性，所以 a.shared.append(1) 會讓 b.shared 也看到 [1]；而 own 定義在 __init__ 裡各自獨立，所以 b.own 仍是空清單 []！",
            "永遠把每個物件獨立的清單／字典建在 __init__（或 @dataclass 的 default_factory）裡！",
        )
    )

    # P.20 Quiz 2
    slides.append(
        quiz_slide(
            "OOP 追蹤測驗 ②：多型 discount() 與 @property",
            """class Coupon:
    def discount(self, x): return 0

class HalfCap(Coupon):
    def discount(self, x): return min(80, x // 2)

coupons = [Coupon(), HalfCap()]
res = [200 - c.discount(200) for c in coupons]
print(res)""",
            "請追蹤這兩個不同優惠券物件在 <code>subtotal = 200</code> 時的實付金額清單：",
            [
                ("A", "[200, 100]"),
                ("B", "[200, 120]"),
                ("C", "[0, 80]"),
                ("D", "[120, 120]"),
            ],
            "B",
            "Coupon().discount(200) 回傳 0 → 實付 200；HalfCap().discount(200) 計算 min(80, 100) = 80 → 實付 200 - 80 = 120！因此清單為 [200, 120]。",
            "不用任何 if/elif，同一行 200 - c.discount(200) 自動套用各自規則，這就是多型！",
        )
    )

    # P.21 Bridge to Ch 09
    slides.append(f"""<section class="slide" data-title="準備好了嗎？下一章 Ch 09 實戰重構咖啡廳系統！">
  <div class="slide-head">
    <span class="slide-tag tag-manga">NEXT CHAPTER // 迎接 Ch 09 實戰重構</span>
    <h2 class="slide-h2">OOP 武器庫集齊！下一章我們要親手重構 Ch 07 咖啡廳系統</h2>
  </div>
  <div class="slide-body" style="justify-content:center;gap:14px;">
    <div class="manga-grid-2">
      <div class="panel bg-mint">
        <span class="panel-num">WEAPON 01 · @dataclass</span>
        <div style="font-weight:800;font-size:1.05rem;margin-top:4px;">Product 與 OrderItem</div>
        <div style="font-size:0.92rem;color:#334155;">告別鬆散字典，用清楚型別定義商品與訂單明細。</div>
      </div>
      <div class="panel bg-sky">
        <span class="panel-num">WEAPON 02 · 封裝 @property</span>
        <div style="font-weight:800;font-size:1.05rem;margin-top:4px;">Member 與 Inventory</div>
        <div style="font-size:0.92rem;color:#334155;">讓會員自己守住點數上限、庫存自己擋掉超賣負數！</div>
      </div>
      <div class="panel bg-indigo">
        <span class="panel-num">WEAPON 03 · 繼承與多型</span>
        <div style="font-weight:800;font-size:1.05rem;margin-top:4px;">Coupon 多型優惠家族</div>
        <div style="font-size:0.92rem;color:#334155;">徹底消滅 <code>if coupon == ...</code>，新增促銷零修改核心！</div>
      </div>
      <div class="panel bg-amber">
        <span class="panel-num">WEAPON 04 · 物件組合</span>
        <div style="font-weight:800;font-size:1.05rem;margin-top:4px;">CafeStore 商店總管</div>
        <div style="font-size:0.92rem;color:#334155;">把 5 個散落字典收進商店物件，一鍵 <code>store.checkout(...)</code>！</div>
      </div>
    </div>
  </div>
{tip_bar("先完成下一頁的 Ch 08 核心檢核表，就立刻前往 Ch 09 見證同一套系統的華麗蛻變！")}
</section>""")

    # P.22 Summary
    slides.append(
        summary_slide(
            "Ch 08",
            "點擊底線檢核六大物件導向核心觀念",
            [
                ("bg-mint", "<code>class</code> 與實例（Instance）的關係，以及 <code>self</code> 代表什麼？", "class 是藍圖模具、實例是做出來的獨立物件；self 代表該物件自己"),
                ("bg-sky", "想讓外部寫 <code>p.price = -5</code> 時自動觸發驗證防呆，應使用哪個裝飾器？", "@property 搭配 @price.setter（內部資料存 self._price）"),
                ("bg-indigo", "<code>@dataclass</code> 可以自動幫我們生成哪三個常用魔術方法？", "__init__、__repr__ 與 __eq__（清單預設值用 field(default_factory=list)）"),
                ("bg-amber", "「購物車擁有商品」與「滿額折是一種優惠券」分別適用組合還是繼承？", "前者用組合（Has-A），後者用繼承（Is-A）"),
                ("bg-slate", "多型（Polymorphism）如何幫助我們遵守開放封閉原則（OCP）？", "統一呼叫 .discount() 介面，新增優惠券只需加子類別、不用改結帳核心 if/elif"),
                ("bg-mint", "為什麼不可把每個物件各自要修改的清單 <code>[]</code> 寫成類別屬性？", "會導致所有實例共用同一個清單互相污染；應寫在 __init__ 的 self.xxx 裡"),
            ],
            next_href="py09_oop_cafe_redesign.html",
            next_label="下一章：Ch 09 用 OOP 重構 Ch 07 咖啡廳系統 →",
        )
    )

    write_deck(
        Path("Python/Slide/py08_oop_basics.html"),
        "Ch 08：物件導向設計（OOP）",
        "Ch 08：物件導向設計 — 類別、封裝、組合、繼承與多型",
        slides,
    )


if __name__ == "__main__":
    build()
