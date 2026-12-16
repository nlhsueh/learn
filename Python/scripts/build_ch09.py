#!/usr/bin/env python3
"""
Build Ch 09: OOP Redesign of the Ch 07 Cafe Order, Inventory & Member System (21 slides).
Directly contrasts Procedural/Functional Decomposition (Ch 07) with Object-Oriented
Design (Ch 09) on the EXACT SAME domain, showcasing Class Diagram SVG, Object
Collaboration Flow SVG, Encapsulation, Composition, Polymorphism (OCP), and
per-class Unit + Integration Testing.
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


def svg_cafe_class_diagram() -> str:
    return """<svg viewBox="0 0 1020 345" width="100%" style="max-height:min(46vh, 330px);display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <marker id="cdarr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
          <path d="M0 1L10 5L0 9z" fill="#0f766e"/>
        </marker>
        <marker id="inharr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
          <path d="M0 1L10 5L0 9z" fill="#ffffff" stroke="#4f46e5" stroke-width="1.5"/>
        </marker>
      </defs>

      <!-- CafeStore (Center Top) -->
      <rect x="355" y="10" width="310" height="86" rx="11" fill="#0f766e" stroke="#115e59" stroke-width="2.4"/>
      <text x="510" y="33" text-anchor="middle" font-size="14.5" font-weight="900" fill="#fff" font-family="JetBrains Mono,monospace">CafeStore（商店總管）</text>
      <line x1="365" y1="42" x2="655" y2="42" stroke="rgba(255,255,255,0.35)" stroke-width="1.2"/>
      <text x="370" y="61" font-size="11" fill="#ccfbf1" font-family="JetBrains Mono,monospace">- inventory, members, orders</text>
      <text x="370" y="80" font-size="11" font-weight="700" fill="#fde047" font-family="JetBrains Mono,monospace">+ checkout(), daily_summary()</text>

      <!-- Composition Arrows from CafeStore -->
      <path d="M 355 56 L 140 56 L 140 124" fill="none" stroke="#0f766e" stroke-width="2.2" marker-end="url(#cdarr)"/>
      <text x="235" y="48" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0f766e">擁有（Has-A）</text>

      <path d="M 440 96 L 385 124" fill="none" stroke="#0f766e" stroke-width="2.2" marker-end="url(#cdarr)"/>
      <path d="M 580 96 L 635 124" fill="none" stroke="#0f766e" stroke-width="2.2" marker-end="url(#cdarr)"/>

      <path d="M 665 56 L 875 56 L 875 124" fill="none" stroke="#4f46e5" stroke-width="2.2" stroke-dasharray="5 3" marker-end="url(#cdarr)"/>
      <text x="775" y="48" text-anchor="middle" font-size="10.5" font-weight="800" fill="#4f46e5">多型使用（Uses）</text>

      <!-- Inventory -->
      <rect x="24" y="128" width="232" height="92" rx="10" fill="#f0fdfa" stroke="#0f766e" stroke-width="2.2"/>
      <text x="140" y="150" text-anchor="middle" font-size="13" font-weight="900" fill="#115e59" font-family="JetBrains Mono,monospace">Inventory（庫存）</text>
      <line x1="34" y1="158" x2="246" y2="158" stroke="#99f6e4" stroke-width="1.2"/>
      <text x="36" y="177" font-size="10.8" fill="#334155" font-family="JetBrains Mono,monospace">- _products, _stock</text>
      <text x="36" y="195" font-size="10.8" fill="#0f766e" font-family="JetBrains Mono,monospace">+ check_all(), deduct_all()</text>
      <text x="36" y="211" font-size="10.5" fill="#0f766e" font-family="JetBrains Mono,monospace">+ low_stock_items()</text>

      <!-- Member -->
      <rect x="274" y="128" width="222" height="92" rx="10" fill="#fffbeb" stroke="#d97706" stroke-width="2.2"/>
      <text x="385" y="150" text-anchor="middle" font-size="13" font-weight="900" fill="#92400e" font-family="JetBrains Mono,monospace">Member（會員）</text>
      <line x1="284" y1="158" x2="486" y2="158" stroke="#fde68a" stroke-width="1.2"/>
      <text x="286" y="177" font-size="10.8" fill="#334155" font-family="JetBrains Mono,monospace">- member_id, name, _points</text>
      <text x="286" y="195" font-size="10.8" fill="#b45309" font-family="JetBrains Mono,monospace">+ calc_redeem(amt, want)</text>
      <text x="286" y="211" font-size="10.5" fill="#b45309" font-family="JetBrains Mono,monospace">+ apply_points(used, paid)</text>

      <!-- Order -->
      <rect x="514" y="128" width="232" height="92" rx="10" fill="#f8fafc" stroke="#334155" stroke-width="2.2"/>
      <text x="630" y="150" text-anchor="middle" font-size="13" font-weight="900" fill="#0f172a" font-family="JetBrains Mono,monospace">Order（訂單）</text>
      <line x1="524" y1="158" x2="736" y2="158" stroke="#cbd5e1" stroke-width="1.2"/>
      <text x="526" y="177" font-size="10.8" fill="#334155" font-family="JetBrains Mono,monospace">- member, items, final_total</text>
      <text x="526" y="195" font-size="10.8" fill="#334155" font-family="JetBrains Mono,monospace">+ subtotal (property)</text>
      <text x="526" y="211" font-size="10.5" fill="#334155" font-family="JetBrains Mono,monospace">+ format_receipt()</text>

      <!-- Coupon Base -->
      <rect x="766" y="128" width="230" height="72" rx="10" fill="#eef2ff" stroke="#4f46e5" stroke-width="2.2"/>
      <text x="881" y="150" text-anchor="middle" font-size="13" font-weight="900" fill="#312e81" font-family="JetBrains Mono,monospace">Coupon（優惠券父類別）</text>
      <line x1="776" y1="158" x2="986" y2="158" stroke="#c7d2fe" stroke-width="1.2"/>
      <text x="780" y="182" font-size="11" font-weight="700" fill="#4f46e5" font-family="JetBrains Mono,monospace">+ discount(subtotal) -&gt; int</text>

      <!-- Product (under Inventory) -->
      <line x1="140" y1="220" x2="140" y2="256" stroke="#0f766e" stroke-width="2" marker-end="url(#cdarr)"/>
      <rect x="44" y="260" width="192" height="58" rx="9" fill="#ffffff" stroke="#2dd4bf" stroke-width="2"/>
      <text x="140" y="282" text-anchor="middle" font-size="12" font-weight="800" fill="#115e59" font-family="JetBrains Mono,monospace">@dataclass Product</text>
      <text x="140" y="302" text-anchor="middle" font-size="10.5" fill="#475569" font-family="JetBrains Mono,monospace">name: str, price: int</text>

      <!-- Coupon Subclasses -->
      <line x1="825" y1="258" x2="860" y2="202" stroke="#4f46e5" stroke-width="2" marker-end="url(#inharr)"/>
      <line x1="940" y1="258" x2="905" y2="202" stroke="#4f46e5" stroke-width="2" marker-end="url(#inharr)"/>
      <rect x="744" y="260" width="128" height="58" rx="9" fill="#ffffff" stroke="#818cf8" stroke-width="2"/>
      <text x="808" y="282" text-anchor="middle" font-size="11" font-weight="800" fill="#312e81" font-family="JetBrains Mono,monospace">ThresholdCoupon</text>
      <text x="808" y="301" text-anchor="middle" font-size="10" fill="#475569">滿 300 折 40</text>
      <rect x="882" y="260" width="122" height="58" rx="9" fill="#ffffff" stroke="#818cf8" stroke-width="2"/>
      <text x="943" y="282" text-anchor="middle" font-size="11" font-weight="800" fill="#312e81" font-family="JetBrains Mono,monospace">PercentCoupon</text>
      <text x="943" y="301" text-anchor="middle" font-size="10" fill="#475569">打 85 折</text>

      <!-- Caption Pill -->
      <rect x="274" y="268" width="440" height="44" rx="9" fill="#0f172a"/>
      <text x="494" y="295" text-anchor="middle" font-size="12" font-weight="800" fill="#5eead4">⭐ 5 個職責分明的物件各司其職，彼此用清楚的方法對話！</text>
    </svg>"""


def svg_collab_flow() -> str:
    return """<svg viewBox="0 0 960 162" width="100%" style="max-height:158px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
      <defs><marker id="seqarr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 1L10 5L0 9z" fill="#0f766e"/></marker></defs>
      <rect x="10" y="30" width="150" height="96" rx="11" fill="#0f766e"/>
      <text x="85" y="62" text-anchor="middle" font-size="13" font-weight="900" fill="#fff">store.checkout()</text>
      <text x="85" y="84" text-anchor="middle" font-size="10.5" fill="#ccfbf1">總指揮入口</text>
      <text x="85" y="106" text-anchor="middle" font-size="10" fill="#fde047">只需傳訂單請求</text>

      <line x1="162" y1="78" x2="198" y2="78" stroke="#0f766e" stroke-width="2.8" class="flow-dash" marker-end="url(#seqarr)"/>

      <rect x="204" y="30" width="166" height="96" rx="11" fill="#f0fdfa" stroke="#0f766e" stroke-width="2.2"/>
      <text x="287" y="58" text-anchor="middle" font-size="12.5" font-weight="800" fill="#115e59">① Inventory 驗庫存</text>
      <text x="287" y="80" text-anchor="middle" font-size="10.5" fill="#0f766e" font-family="JetBrains Mono,monospace">inv.check_all(items)</text>
      <text x="287" y="104" text-anchor="middle" font-size="10" fill="#dc2626">不足即丟 ValueError</text>

      <line x1="372" y1="78" x2="408" y2="78" stroke="#4f46e5" stroke-width="2.8" class="flow-dash" marker-end="url(#seqarr)"/>

      <rect x="414" y="30" width="166" height="96" rx="11" fill="#eef2ff" stroke="#4f46e5" stroke-width="2.2"/>
      <text x="497" y="58" text-anchor="middle" font-size="12.5" font-weight="800" fill="#312e81">② Coupon 多型算折</text>
      <text x="497" y="80" text-anchor="middle" font-size="10.5" fill="#4f46e5" font-family="JetBrains Mono,monospace">coupon.discount(sub)</text>
      <text x="497" y="104" text-anchor="middle" font-size="10" fill="#475569">零 if/elif 分支！</text>

      <line x1="582" y1="78" x2="618" y2="78" stroke="#d97706" stroke-width="2.8" class="flow-dash" marker-end="url(#seqarr)"/>

      <rect x="624" y="30" width="152" height="96" rx="11" fill="#fffbeb" stroke="#d97706" stroke-width="2.2"/>
      <text x="700" y="58" text-anchor="middle" font-size="12.5" font-weight="800" fill="#92400e">③ 原子提交狀態</text>
      <text x="700" y="80" text-anchor="middle" font-size="10" fill="#b45309" font-family="JetBrains Mono,monospace">inv.deduct_all()</text>
      <text x="700" y="100" text-anchor="middle" font-size="10" fill="#b45309" font-family="JetBrains Mono,monospace">member.apply_pts()</text>

      <line x1="778" y1="78" x2="812" y2="78" stroke="#16a34a" stroke-width="2.8" class="flow-dash" marker-end="url(#seqarr)"/>

      <rect x="818" y="30" width="132" height="96" rx="11" fill="#dcfce7" stroke="#16a34a" stroke-width="2.2"/>
      <text x="884" y="60" text-anchor="middle" font-size="12.5" font-weight="800" fill="#15803d">④ 回傳 Order</text>
      <text x="884" y="82" text-anchor="middle" font-size="10" fill="#166534" font-family="JetBrains Mono,monospace">.format_receipt()</text>
      <text x="884" y="104" text-anchor="middle" font-size="10" fill="#166534">存入 store.orders</text>
    </svg>"""


def build():
    slides = []

    # P.01 Cover
    slides.append(
        cover_slide(
            "CH 09",
            "物件導向系統重構：用 OOP 重新打造 Ch 07 咖啡廳系統",
            "Domain Modeling · Class Diagram · Encapsulation · Polymorphic Coupons · CafeStore · Full Comparison",
            "同一個咖啡廳點餐、庫存與會員系統，在 Ch 07 我們用「三層函式分解＋字典」寫過一次；本章我們換上 <strong>物件導向（OOP）</strong> 視角重新設計，讓你親眼對比兩種典範的差異，感受封裝、組合與多型如何讓複雜系統瞬間變得優雅好擴充！",
        )
    )

    # P.02 Roadmap
    slides.append(
        roadmap_slide(
            "Ch 09",
            21,
            [
                ("bg-mint", "STAGE 1 · 對照總覽與類別設計（P.3–5）", "Ch 07 vs Ch 09 對決 ＋ 類別圖 ＋ 協作流", "先比對兩種架構差異，再用「名詞找類別、動詞找方法」畫出完整 5 大物件類別圖與互動時序。"),
                ("bg-sky", "STAGE 2 · 核心領域物件實作（P.6–10）", "Product/Inventory → Member → Coupon → Order → Store", "逐一打造 5 個各司其職的類別，體驗封裝防呆、多型消滅 <code>if/elif</code> 與清爽的 <code>store.checkout()</code>。"),
                ("bg-indigo", "STAGE 3 · 端對端運行、測試與前後比拚（P.11–14）", "完整實跑 ＋ 類別單元測試 ＋ 前後程式碼對比", "一次跑通 OOP 版結帳與日報、寫完各類別 3A 單元測試，並並排對照 Ch 07 與 Ch 09 差異！"),
                ("bg-amber", "STAGE 4 · 擴充實戰、反思與全課總結（P.15–21）", "新增促銷劇本、防過度設計與全九章大檢核", "感受開放封閉原則的爽感、學會何時不用硬寫 OOP、完成 3 題綜合測驗與全課程 9 章總檢核！"),
            ],
            "把同一個系統用「函式分解」與「物件導向」各做一次，是建立軟體架構直覺最快、最深刻的方法！",
        )
    )

    # P.03 Ch 07 vs Ch 09 Comparison Table
    slides.append("""<section class="slide" data-title="設計思維大對決：Ch 07（函式＋字典）vs Ch 09（物件導向）">
  <div class="slide-head">
    <span class="slide-tag tag-deep">COMPARE // 同一個系統，兩種架構思維</span>
    <h2 class="slide-h2">Ch 07（功能分解＋字典）vs Ch 09（物件導向設計）全面對比</h2>
  </div>
  <div class="slide-body" style="justify-content:center;gap:12px;">
    <table class="py-table" style="font-size:0.88rem;">
      <thead>
        <tr>
          <th style="width:20%;">比較面向</th>
          <th style="width:40%;">Ch 07：函式分解 ＋ 字典</th>
          <th style="width:40%;">Ch 09：物件導向（OOP）</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>資料存放方式</strong></td>
          <td>三個裸字典 <code>menu</code>、<code>inv</code>、<code>members</code></td>
          <td>封裝在 <code>Inventory</code>、<code>Member</code>、<code>CafeStore</code> 物件內部</td>
        </tr>
        <tr>
          <td><strong>結帳呼叫介面</strong></td>
          <td><code>run_checkout(req, menu, inv, members, log)</code>（傳 5 參數！）</td>
          <td><code>store.checkout('M01', '拿鐵x2, 司康x2', coupon, 50)</code></td>
        </tr>
        <tr>
          <td><strong>防呆保護力</strong></td>
          <td>任何外部檔案都能直接改 <code>inv['拿鐵'] = -5</code></td>
          <td>透過 <code>_stock</code> / <code>_points</code> 與方法把關，絕不產生負庫存！</td>
        </tr>
        <tr>
          <td><strong>新增一種優惠券</strong></td>
          <td>必須打開核心 <code>apply_coupon()</code> 加新 <code>elif</code></td>
          <td>新增 4 行 <code>Coupon</code> 子類別，<strong>核心程式零修改（OCP）</strong>！</td>
        </tr>
        <tr>
          <td><strong>收據與報表歸屬</strong></td>
          <td>獨立函式需傳入 5 個參數拼收據</td>
          <td><code>order.format_receipt()</code>、<code>store.daily_summary()</code> 直接問物件！</td>
        </tr>
      </tbody>
    </table>
  </div>
""" + tip_bar("先看完這張對比表，接下來我們就親手畫出 Ch 09 的物件類別圖並一步步實作出來！") + "\n</section>")

    # P.04 Class Relationship Diagram SVG
    slides.append(f"""<section class="slide" data-title="架構設計 ①：OOP 咖啡廳系統類別關係圖（Class Diagram）">
  <div class="slide-head">
    <span class="slide-tag tag-deep">DESIGN 01 // 物件類別圖（Class Diagram）</span>
    <h2 class="slide-h2">架構設計 ①：從需求找出 5 個核心物件與它們的關係</h2>
  </div>
  <div class="slide-body" style="justify-content:space-evenly;gap:8px;">
    <div class="panel bg-slate" style="padding:10px 12px;">
      {svg_cafe_class_diagram()}
    </div>
    <div class="diag-takeaway-grid">
      <div class="diag-takeaway-card"><strong>名詞找類別</strong>需求裡的「商品、庫存、會員、優惠券、訂單、商店」自然變成 6 個清晰類別！</div>
      <div class="diag-takeaway-card"><strong>組合（Has-A）為主</strong><code>CafeStore</code> 擁有 <code>Inventory</code>、<code>Member</code> 字典與 <code>Order</code> 清單。</div>
      <div class="diag-takeaway-card"><strong>繼承（Is-A）用在多型</strong>只有 <code>Coupon</code> 家族使用繼承，讓所有折價券能無縫互換！</div>
    </div>
  </div>
{tip_bar("比較一下 Ch 07 的「功能分解樹」與這張「類別關係圖」：前者以「動作步驟」為中心，後者以「有責任意識的物件」為中心！")}
</section>""")

    # P.05 Object Collaboration Sequence SVG
    slides.append(f"""<section class="slide" data-title="架構設計 ②：物件協作流程圖（store.checkout 幕後對話）">
  <div class="slide-head">
    <span class="slide-tag tag-deep">DESIGN 02 // 物件協作時序</span>
    <h2 class="slide-h2">架構設計 ②：呼叫 store.checkout() 時，各物件如何分工合作？</h2>
  </div>
  <div class="slide-body" style="justify-content:space-evenly;gap:10px;">
    <div class="panel bg-slate" style="padding:10px 12px;">
      {svg_collab_flow()}
    </div>
    <div class="diag-takeaway-grid">
      <div class="diag-takeaway-card"><strong>依然守住原子性！</strong>先叫 <code>inv.check_all()</code> 全數驗完、再請 <code>coupon</code> 與 <code>member</code> 試算，最後才一起提交！</div>
      <div class="diag-takeaway-card"><strong>各管各的細節</strong><code>CafeStore</code> 不用知道優惠券怎麼算、也不用懂點數上限 50%，直接問對應物件就對了！</div>
      <div class="diag-takeaway-card"><strong>回傳完整 <code>Order</code> 物件</strong>結帳成功後回傳一張 <code>Order</code>，外部只要 <code>order.format_receipt()</code> 就印出收據。</div>
    </div>
  </div>
{tip_bar("物件導向有個優美的說法叫做「Tell, Don't Ask」——叫物件自己做它分內的事，而不是把它的資料挖出來自己算！")}
</section>""")

    # P.06 Class 1: Product & Inventory
    r6 = render_runner(
        "inventory_oop.py",
        """from dataclasses import dataclass

@dataclass(frozen=True)
class Product:
    name: str
    price: int

class Inventory:
    \"\"\"封裝商品目錄與庫存：外部無法把庫存改為負數！\"\"\"
    def __init__(self):
        self._products: dict[str, Product] = {}
        self._stock: dict[str, int] = {}

    def register(self, product: Product, qty: int) -> None:
        if qty < 0:
            raise ValueError('初始庫存不可為負數')
        self._products[product.name] = product
        self._stock[product.name] = qty

    def get_product(self, name: str) -> Product:
        if name not in self._products:
            raise ValueError(f'菜單無此商品：{name}')
        return self._products[name]

    def check_all(self, items: dict[str, int]) -> None:
        for name, qty in items.items():
            self.get_product(name)
            if self._stock.get(name, 0) < qty:
                raise ValueError(f'庫存不足：{name}（需 {qty}，剩 {self._stock.get(name, 0)}）')

    def deduct_all(self, items: dict[str, int]) -> None:
        self.check_all(items)           # 扣前再把關一次，保證絕不出現負庫存！
        for name, qty in items.items():
            self._stock[name] -= qty

    def low_stock_items(self, limit: int = 3) -> list[str]:
        return [n for n, q in self._stock.items() if q < limit]

inv = Inventory()
inv.register(Product('拿鐵', 120), 5)
inv.register(Product('司康', 75), 3)
inv.deduct_all({'拿鐵': 2, '司康': 2})
print('低庫存警示：', inv.low_stock_items())""",
        [
            {"line": 3, "vars": [], "note": "@dataclass(frozen=True) 讓 Product 不可隨意亂改"},
            {"line": 8, "vars": [], "note": "Inventory 把 _products 與 _stock 封裝在內部"},
            {"line": 31, "vars": [], "note": "deduct_all() 扣前自動先呼叫 check_all() 確保原子性！"},
        ],
        [
            "<strong>看 <code>deduct_all()</code> 第 32 行</strong>：就算別的程式忘記先查庫存就直接呼叫 <code>deduct_all()</code>，<code>Inventory</code> 物件內部也會自己先跑 <code>self.check_all(items)</code> 把關——這就是封裝帶來的安全感！",
            "<strong><code>@dataclass(frozen=True)</code></strong>：商品價格與名稱建好後鎖定為不可變，防止中途不小心被改壞。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="CLASS 01 // Product & Inventory",
            tag_cls="tag-code",
            title="類別 ①：Product 與 Inventory（自己擋掉超賣與負庫存！）",
            bg="bg-mint",
            sfx="INVENTORY!",
            role="prof",
            bubble_html="在 Ch 07 裡，<code>menu</code> 跟 <code>inventory</code> 是兩張分開的裸字典；現在我們把商品做成唯讀的 <code>Product</code>，再交給 <strong><code>Inventory</code></strong> 統一管理——查菜單、查庫存、原子扣減、低庫存警示全部收在一起！",
            kp_title="Inventory 物件的四大職責：",
            kp_items=[
                "<strong><code>register(product, qty)</code></strong>：上架商品並驗證初始庫存非負。",
                "<strong><code>check_all(items)</code></strong>：一次檢查全部品項存在且數量足夠。",
                "<strong><code>deduct_all(items)</code> / <code>low_stock_items()</code></strong>：安全扣庫存與補貨警示。",
            ],
            right_html=r6,
            tip="現在不管系統多龐大，全專案只有 <code>Inventory</code> 內部能碰到 <code>_stock</code>，徹底告別負庫存幽靈 Bug！",
        )
    )

    # P.07 Class 2: Member
    r7 = render_runner(
        "member_oop.py",
        """class Member:
    \"\"\"封裝會員點數：自己守護 50% 折抵上限與每滿 50 元贈 1 點規則。\"\"\"
    def __init__(self, member_id: str, name: str, points: int = 0):
        self.member_id = member_id
        self.name = name
        self._points = max(0, points)

    @property
    def points(self) -> int:
        return self._points

    def calc_redeem(self, payable_amount: int, want_pts: int) -> int:
        \"\"\"純試算：回傳本次實際可折抵點數（不改動餘額）。\"\"\"
        return max(0, min(want_pts, self._points, payable_amount // 2))

    def apply_points(self, used_pts: int, final_paid: int) -> int:
        \"\"\"正式提交：扣掉已折抵點數並加上新贈點數。\"\"\"
        if used_pts < 0 or used_pts > self._points:
            raise ValueError('點數異動不合法')
        earned = final_paid // 50
        self._points = self._points - used_pts + earned
        return earned

u = Member('M01', '宇軒', points=80)
usable = u.calc_redeem(payable_amount=350, want_pts=50)
earned = u.apply_points(used_pts=usable, final_paid=350 - usable)
print(f'{u.name} 折 {usable} 點、贈 {earned} 點 → 最新點數：{u.points}')""",
        [
            {"line": 12, "vars": [], "note": "calc_redeem() 負責純試算可折抵點數（不改狀態）"},
            {"line": 16, "vars": [], "note": "apply_points() 負責正式扣舊點、贈新點並保護餘額"},
            {"line": 25, "vars": [], "note": "350 元想折 50 點 → 實折 50 點、實付 300 贈 6 點 → 剩 36 點"},
        ],
        [
            "<strong>唯讀 <code>@property def points</code></strong>：外部可以讀取 <code>u.points</code> 印在收據上，但如果外部試圖寫 <code>u.points = -99</code> 會直接噴 <code>AttributeError</code> 被擋下！",
            "<strong>把試算與扣點留在 <code>Member</code> 裡</strong>：未來如果要推出「VIP 金卡會員每 30 元就贈 1 點」，只要繼承 <code>Member</code> 覆寫 <code>apply_points()</code> 就搞定！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="CLASS 02 // Member 封裝",
            tag_cls="tag-code",
            title="類別 ②：Member 會員物件（點數規則與唯讀 @property）",
            bg="bg-sky",
            sfx="MEMBER!",
            role="ta",
            bubble_html="把會員從 Ch 07 的字典升級成 <strong><code>Member</code> 類別</strong>後，點數藏在 <code>_points</code> 裡並只提供唯讀 <code>@property</code>——外部看得到、改不壞！試算用 <code>calc_redeem()</code>、正式入帳用 <code>apply_points()</code>。",
            kp_title="Member 的設計亮點：",
            kp_items=[
                "<strong>唯讀點數屬性</strong>：<code>u.points</code> 可讀不可亂賦值。",
                "<strong>試算與提交分離</strong>：<code>calc_redeem()</code> 零副作用，方便結帳前預覽。",
                "<strong>規則內聚</strong>：50% 上限與滿 50 贈 1 點全收在 <code>Member</code> 自己家裡！",
            ],
            right_html=r7,
            tip="如果未來想支援「VIP 會員點數折抵上限提高到 70%」，物件導向只要寫一個 <code>VipMember(Member)</code> 就能無痛擴充！",
        )
    )

    # P.08 Class 3: Polymorphic Coupons
    r8 = render_runner(
        "coupons_oop.py",
        """class Coupon:
    \"\"\"無優惠（空物件預設）與所有優惠券的共同介面。\"\"\"
    code = 'NONE'
    def discount(self, subtotal: int) -> int:
        return 0

class ThresholdCoupon(Coupon):
    def __init__(self, code: str, min_spend: int, off: int):
        self.code = code
        self.min_spend = min_spend
        self.off = off

    def discount(self, subtotal: int) -> int:
        return self.off if subtotal >= self.min_spend else 0

class PercentCoupon(Coupon):
    def __init__(self, code: str, rate: float):
        self.code = code
        self.rate = rate

    def discount(self, subtotal: int) -> int:
        return round(subtotal * self.rate)

# 優惠券註冊表：用代碼直接取出對應的優惠券物件！
COUPON_BOOK: dict[str, Coupon] = {
    'SAVE40': ThresholdCoupon('SAVE40', min_spend=300, off=40),
    'VIP15':  PercentCoupon('VIP15', rate=0.15),
    'BIG100': ThresholdCoupon('BIG100', min_spend=500, off=100),  # 隨加即用！
}

for code in ['SAVE40', 'VIP15', 'UNKNOWN']:
    c = COUPON_BOOK.get(code, Coupon())
    print(f'優惠碼 {code:<7} -> 390 元折抵 {c.discount(390)} 元')""",
        [
            {"line": 1, "vars": [], "note": "Coupon 既是父類別，也是『無折扣』空物件"},
            {"line": 7, "vars": [], "note": "ThresholdCoupon 可重複實體化成 SAVE40、BIG100 等不同門檻券！"},
            {"line": 32, "vars": [], "note": "查不到優惠碼就回傳 Coupon()（折 0 元），完全不需寫 if c is None！"},
        ],
        [
            "<strong>空物件模式（Null Object Pattern）</strong>：當客人沒填優惠碼或填錯時，<code>COUPON_BOOK.get(code, Coupon())</code> 直接交給一個預設折 0 元的 <code>Coupon()</code>，後面統一呼叫 <code>c.discount(sub)</code> 完全不用判斷 <code>None</code>！",
            "<strong>一個類別產出無數張活動券</strong>：<code>ThresholdCoupon</code> 只要傳不同參數就能生出「滿 300 折 40」、「滿 500 折 100」，再也不用一直改核心 <code>if/elif</code>！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="CLASS 03 // 多型優惠券家族",
            tag_cls="tag-deep",
            title="類別 ③：Coupon 多型家族（一招消滅所有 if / elif！）",
            bg="bg-indigo",
            sfx="POLYMORPHISM",
            role="prof",
            bubble_html="還記得 Ch 07 裡寫死在 <code>apply_coupon()</code> 的那串 <code>if coupon == 'SAVE40': ... elif ...</code> 嗎？現在我們用兩個小類別 <code>ThresholdCoupon</code> 和 <code>PercentCoupon</code> 搭配註冊表 <code>COUPON_BOOK</code>，以後加十種活動都不用動結帳主程式！",
            kp_title="這頁藏了兩個高級實務技巧：",
            kp_items=[
                "<strong>多型介面</strong>：所有券都實作 <code>.discount(subtotal)</code>。",
                "<strong>空物件模式</strong>：找不到券就給 <code>Coupon()</code>（折 0 元），消除 <code>if None</code>。",
                "<strong>參數化重用</strong>：<code>ThresholdCoupon</code> 一套類別就能建出任意滿額折活動！",
            ],
            right_html=r8,
            tip="這就是開放封閉原則（OCP）最漂亮的生活示範：新增活動只需往 <code>COUPON_BOOK</code> 註冊一個新物件！",
        )
    )

    # P.09 Class 4: Order
    r9 = render_runner(
        "order_oop.py",
        """from dataclasses import dataclass

@dataclass(frozen=True)
class OrderItem:
    name: str
    unit_price: int
    qty: int

    @property
    def line_total(self) -> int:
        return self.unit_price * self.qty

@dataclass
class Order:
    member_name: str
    items: list[OrderItem]
    coupon_disc: int
    points_used: int
    earned_points: int
    member_points_after: int

    @property
    def subtotal(self) -> int:
        return sum(it.line_total for it in self.items)

    @property
    def final_total(self) -> int:
        return self.subtotal - self.coupon_disc - self.points_used

    def format_receipt(self) -> str:
        lines = [f'=== 收據（會員：{self.member_name}）===']
        for it in self.items:
            lines.append(f'  {it.name} x{it.qty} = {it.line_total:,} 元')
        lines.append(f'  小計 {self.subtotal} - 券折 {self.coupon_disc} - 點折 {self.points_used}')
        lines.append(f'  ▶ 實付：{self.final_total:,} 元（最新點數：{self.member_points_after}）')
        return '\\n'.join(lines)

o = Order('宇軒', [OrderItem('拿鐵', 120, 2), OrderItem('司康', 75, 2)], 40, 50, 6, 36)
print(o.format_receipt())""",
        [
            {"line": 4, "vars": [], "note": "OrderItem 紀錄單一商品成交快照（就算未來漲價，舊收據金額也不會變！）"},
            {"line": 23, "vars": [], "note": "subtotal 與 final_total 用 @property 即時計算，絕不矛盾"},
            {"line": 30, "vars": [], "note": "訂單自己會印自己的收據：o.format_receipt()！"},
        ],
        [
            "<strong>為什麼 <code>OrderItem</code> 要記下當下的 <code>unit_price</code>？</strong>因為下個月拿鐵漲價成 130 元時，今天的歷史訂單依然應該保留當時的 120 元成交價！",
            "<strong>呼叫變得多清爽</strong>：Ch 07 要寫 <code>format_receipt(name, items, menu, pricing, new_pts)</code>，Ch 09 只要優雅地寫一行 <strong><code>order.format_receipt()</code></strong>！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="CLASS 04 // Order 物件",
            tag_cls="tag-code",
            title="類別 ④：Order 與 OrderItem（讓訂單自己會算金額、會印收據！）",
            bg="bg-mint",
            sfx="SELF-RECEIPT",
            role="ta",
            bubble_html="你看 Ch 07 印收據時要塞 5 個參數給 <code>format_receipt(...)</code>，但在 Ch 09 裡，<code>Order</code> 物件身上本來就有明細、折扣與會員名，所以只要呼叫 <strong><code>order.format_receipt()</code></strong>，一個參數都不用傳！",
            kp_title="Order 類別三大巧思：",
            kp_items=[
                "<strong>成交價快照</strong>：<code>OrderItem</code> 記下當下單價，日後調價不影響歷史帳。",
                "<strong><code>@property</code> 動態計算</strong>：<code>subtotal</code> 與 <code>final_total</code> 永遠保持一致。",
                "<strong>零參數印收據</strong>：<code>order.format_receipt()</code> 簡潔好讀。",
            ],
            right_html=r9,
            tip="把「相關的資料」和「處理這份資料的函式」放進同一個類別，這就是 OOP 最迷人的高內聚力！",
        )
    )

    # P.10 Class 5 & P.11 End-to-End CafeStore OOP System
    r10 = render_runner(
        "cafe_store_oop.py",
        """from collections import Counter
from dataclasses import dataclass

@dataclass(frozen=True)
class Product:
    name: str
    price: int

class Inventory:
    def __init__(self):
        self._products, self._stock = {}, {}
    def register(self, p: Product, qty: int):
        self._products[p.name], self._stock[p.name] = p, qty
    def get_product(self, name: str) -> Product:
        if name not in self._products: raise ValueError(f'無此商品：{name}')
        return self._products[name]
    def check_all(self, items: dict[str, int]):
        for n, q in items.items():
            self.get_product(n)
            if self._stock.get(n, 0) < q: raise ValueError(f'庫存不足：{n}')
    def deduct_all(self, items: dict[str, int]):
        self.check_all(items)
        for n, q in items.items(): self._stock[n] -= q
    def low_stock(self, limit: int = 3) -> list[str]:
        return [n for n, q in self._stock.items() if q < limit]

class Member:
    def __init__(self, mid: str, name: str, points: int = 0):
        self.mid, self.name, self._points = mid, name, max(0, points)
    @property
    def points(self) -> int: return self._points
    def calc_redeem(self, amt: int, want: int) -> int:
        return max(0, min(want, self._points, amt // 2))
    def apply_points(self, used: int, paid: int) -> int:
        earned = paid // 50
        self._points = self._points - used + earned
        return earned

class Coupon:
    def discount(self, sub: int) -> int: return 0

class Save40(Coupon):
    def discount(self, sub: int) -> int: return 40 if sub >= 300 else 0

@dataclass
class Order:
    member_name: str
    items: dict[str, int]
    final_total: int
    points_after: int

class CafeStore:
    \"\"\"商店總管：組合 Inventory、Members 與 Orders，對外只提供乾淨介面！\"\"\"
    def __init__(self):
        self.inventory = Inventory()
        self.members: dict[str, Member] = {}
        self.orders: list[Order] = []

    def add_member(self, m: Member): self.members[m.mid] = m

    def parse_text(self, raw: str) -> dict[str, int]:
        res = {}
        for part in raw.split(','):
            if part.strip():
                n, q = part.split('x', 1)
                n, q = n.strip(), int(q.strip())
                if q <= 0: raise ValueError('數量須 > 0')
                res[n] = res.get(n, 0) + q
        return res

    def checkout(self, mid: str, raw_text: str, coupon: Coupon | None = None, want_pts: int = 0) -> Order:
        member = self.members[mid]
        items = self.parse_text(raw_text)
        self.inventory.check_all(items)                       # ① 原子驗庫存
        sub = sum(self.inventory.get_product(n).price * q for n, q in items.items())
        c_disc = (coupon or Coupon()).discount(sub)           # ② 多型算折價券
        p_used = member.calc_redeem(sub - c_disc, want_pts)   # ③ 會員試算折點
        final_total = sub - c_disc - p_used
        self.inventory.deduct_all(items)                      # ④ 正式扣庫存
        member.apply_points(p_used, final_total)              # ⑤ 正式更新點數
        order = Order(member.name, items, final_total, member.points)
        self.orders.append(order)
        return order

    def daily_summary(self) -> str:
        rev = sum(o.final_total for o in self.orders)
        sold = Counter()
        for o in self.orders: sold.update(o.items)
        return f'📊 今日 {len(self.orders)} 筆｜營收 {rev} 元｜熱銷 {sold.most_common(2)}｜補貨 {self.inventory.low_stock()}'

store = CafeStore()
store.inventory.register(Product('拿鐵', 120), 5)
store.inventory.register(Product('司康', 75), 3)
store.add_member(Member('M01', '宇軒', points=80))

o1 = store.checkout('M01', '拿鐵x2, 司康x2', coupon=Save40(), want_pts=50)
print(f'✅ 訂單 1：{o1.member_name} 實付 {o1.final_total} 元（點數剩 {o1.points_after}）')
try:
    store.checkout('M01', '拿鐵x1, 司康x2')
except ValueError as e:
    print('❌ 訂單 2 攔截：', e)
print(store.daily_summary())""",
        [
            {"line": 52, "vars": [], "note": "CafeStore 把庫存、會員與歷史訂單收進自己身上"},
            {"line": 71, "vars": [], "note": "checkout() 只需傳會員編號、點單文字、優惠券物件與折點！"},
            {"line": 96, "vars": [], "note": "第 1 單成功結帳，第 2 單因司康缺貨被安全攔截！"},
        ],
        [
            "<strong>看第 96 行的呼叫體驗</strong>：<code>store.checkout('M01', '拿鐵x2, 司康x2', coupon=Save40(), want_pts=50)</code>——再也不用把 <code>menu</code>、<code>inv</code>、<code>members</code>、<code>orders_log</code> 到處傳來傳去！",
            "<strong>同時保留 Ch 07 的所有優點</strong>：原子性驗證、多層優惠順序、點數上限 50% 與低庫存補貨警示，一條都沒少，程式碼卻更內聚更安全！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="CLASS 05 // CafeStore 端對端總裝",
            tag_cls="tag-deep",
            title="OOP 版咖啡廳系統完整實跑：store.checkout() 與日報表！",
            bg="bg-amber",
            sfx="OOP LIVE!",
            role="prof",
            bubble_html="全部 5 個物件組裝完成！看第 71–83 行的 <code>CafeStore.checkout()</code>——像指揮家一樣依序叫 <code>inventory</code> 驗貨、<code>coupon</code> 算折、<code>member</code> 扣點，最後吐出一張完整的 <code>Order</code> 物件！",
            kp_title="OOP 重構後的三大爽感：",
            kp_items=[
                "<strong>呼叫極簡</strong>：不用再傳 5 個字典，直接對 <code>store</code> 下指令。",
                "<strong>狀態受保護</strong>：<code>_stock</code> 與 <code>_points</code> 都被封裝守護。",
                "<strong>多型免改核心</strong>：傳進任何 <code>Coupon</code> 子類別都能直接算折！",
            ],
            right_html=r10,
            tip="按「▶ 執行」驗證輸出跟 Ch 07 完全一致，而且第 2 筆缺貨單一樣零誤扣庫存！",
        )
    )

    # P.11 Before vs After Side-by-Side Code Comparison
    slides.append("""<section class="slide" data-title="前後大比拚：Ch 07 函式版 vs Ch 09 物件導向版呼叫對照">
  <div class="slide-head">
    <span class="slide-tag tag-manga">BEFORE vs AFTER // 程式碼質感直接對照</span>
    <h2 class="slide-h2">前後大比拚：看看呼叫端與擴充新活動的差異有多大！</h2>
  </div>
  <div class="slide-body">
    <div class="manga-split">
      <div class="panel bg-amber" style="gap:8px;justify-content:center;">
        <div style="font-weight:900;font-size:0.96rem;color:#92400e;">📌 Ch 07：函式分解 ＋ 字典版</div>
        <div style="background:#0f172a;color:#e2e8f0;border-radius:9px;padding:10px 12px;font-family:'JetBrains Mono',monospace;font-size:0.78rem;line-height:1.58;white-space:pre-wrap;"><span style="color:#94a3b8;"># 1. 呼叫時每次要傳 5 個散落變數</span>
run_checkout(req, menu, inv, members, log)

<span style="color:#94a3b8;"># 2. 新增「買 500 折 100」要改核心函式！</span>
def apply_coupon(sub, code):
    if code == 'SAVE40' and sub >= 300: ...
    elif code == 'VIP15': ...
    <span style="color:#fca5a5;">elif code == 'BIG100' and sub >= 500: ...</span>

<span style="color:#94a3b8;"># 3. 外部容易不小心改壞裸字典</span>
inv['拿鐵'] = -99   <span style="color:#fca5a5;"># 沒人擋得住！</span></div>
      </div>
      <div class="panel bg-mint" style="gap:8px;justify-content:center;">
        <div style="font-weight:900;font-size:0.96rem;color:#115e59;">✨ Ch 09：物件導向（OOP）重構版</div>
        <div style="background:#0f172a;color:#e2e8f0;border-radius:9px;padding:10px 12px;font-family:'JetBrains Mono',monospace;font-size:0.78rem;line-height:1.58;white-space:pre-wrap;"><span style="color:#94a3b8;"># 1. 狀態收在商店裡，呼叫像說人話</span>
order = store.checkout('M01', '拿鐵x2', Save40(), 50)

<span style="color:#94a3b8;"># 2. 新增活動：建立新物件即可，核心零修改！</span>
<span style="color:#4ade80;">big100 = ThresholdCoupon('BIG100', 500, 100)</span>
order = store.checkout('M01', '拿鐵x5', big100)

<span style="color:#94a3b8;"># 3. 封裝保護：不合法操作立刻被物件擋下</span>
member.points = -99  <span style="color:#4ade80;"># 🛡️ AttributeError 攔截！</span></div>
      </div>
    </div>
  </div>
""" + tip_bar("把這兩格並排一看，物件導向「封裝保護、組合降雜亂、多型易擴充」三大價值瞬間無比清晰！") + "\n</section>")

    # P.12 Scenario 1: Adding a New Promo Campaign (OCP in Action)
    slides.append(
        scenario_slide(
            "老闆臨時加碼「週年慶全館滿 500 打 8 折」：30 秒無痛上線！",
            [
                ("bg-amber", "NEW PROMO!", "student", "", "老闆剛衝進來說今晚 6 點要加開「週年慶滿 500 打 8 折」！如果是 Ch 07 的寫法，我得去改 <code>apply_coupon()</code> 的 <code>if/elif</code>，超怕不小心改壞原本的 <code>SAVE40</code>……"),
                ("bg-indigo", "ADD CLASS!", "ta", "", "現在是 Ch 09 的 OOP 架構，你根本不用打開 <code>CafeStore</code> 或舊優惠券！直接寫一個 4 行的 <code>class Party80(Coupon):</code>，實作 <code>discount(sub)</code> 就完工！"),
                ("bg-sky", "SO CLEAN!", "student", "", "真的耶！原本的 <code>Save40</code>、<code>Vip15</code> 跟 <code>store.checkout()</code> 一行都沒動到，我只要多寫 2 行單元測試測 <code>Party80</code> 就能安心上線了！"),
                ("bg-mint", "OCP POWER", "prof", "", "這就是好架構的回報——初期多花 10 分鐘設計多型介面，後面每一次需求變更都能從容應對、零回歸風險！"),
            ],
            "衡量一個系統設計得好不好，最好的標準就是：「當需求增加一項新規則時，你需要修改幾個舊檔案？」越少越好！",
        )
    )

    # P.13 Unit & Integration Tests for OOP Cafe System
    r13 = render_runner(
        "test_oop_cafe.py",
        """class Coupon:
    def discount(self, sub: int) -> int: return 0

class ThresholdCoupon(Coupon):
    def __init__(self, min_spend: int, off: int):
        self.min_spend, self.off = min_spend, off
    def discount(self, sub: int) -> int:
        return self.off if sub >= self.min_spend else 0

class Member:
    def __init__(self, name: str, points: int = 0):
        self.name, self._points = name, max(0, points)
    @property
    def points(self) -> int: return self._points
    def calc_redeem(self, amt: int, want: int) -> int:
        return max(0, min(want, self._points, amt // 2))
    def apply_points(self, used: int, paid: int) -> int:
        earned = paid // 50
        self._points = self._points - used + earned
        return earned

# === 針對每個物件類別寫獨立單元測試 ===
def test_threshold_coupon():
    c = ThresholdCoupon(min_spend=300, off=40)
    assert c.discount(300) == 40          # 剛好達標
    assert c.discount(299) == 0           # 差 1 元未達標

def test_member_cap_and_earn():
    m = Member('宇軒', points=500)
    used = m.calc_redeem(200, want=500)   # 觸發 50% 上限 → 最多折 100
    assert used == 100
    earned = m.apply_points(used, paid=100)
    assert earned == 2 and m.points == 402

for fn in [test_threshold_coupon, test_member_cap_and_earn]:
    fn()
    print(f'✅ PASS: {fn.__name__}')""",
        [
            {"line": 23, "vars": [], "note": "單獨測試 ThresholdCoupon 的 300 / 299 邊界"},
            {"line": 28, "vars": [], "note": "單獨測試 Member 的 50% 上限與贈點狀態更新"},
            {"line": 35, "vars": [], "note": "全部類別單元測試秒速通過！"},
        ],
        [
            "<strong>OOP 測試的快樂</strong>：想測優惠券就只建一個 <code>ThresholdCoupon</code>，想測點數上限就只建一個 <code>Member</code>——完全不需要把整個 <code>CafeStore</code> 搬出來！",
            "<strong>單元測試 ＋ 整合測試雙保險</strong>：每個小類別各自有單元測試，最後再寫 2 條 <code>store.checkout()</code> 整合測試驗證全串起來也無誤。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="TESTING // OOP 單元測試",
            tag_cls="tag-code",
            title="OOP 測試實戰：替每個類別建立獨立的自動測試安全網",
            bg="bg-sky",
            sfx="OOP TESTS!",
            role="ta",
            bubble_html="把 Ch 06 學的 3A 單元測試套用在 Ch 09 的類別上：<code>test_threshold_coupon()</code> 只測優惠券、<code>test_member_cap_and_earn()</code> 只測會員點數——各測各的、清清爽爽！",
            kp_title="OOP 測試三大優勢：",
            kp_items=[
                "<strong>極度隔離</strong>：測 <code>Member</code> 不必準備菜單或庫存。",
                "<strong>驗證狀態封裝</strong>：確認 <code>m.points</code> 每次異動都精準無誤。",
                "<strong>重構底氣</strong>：有這組測試在，將來優化內部演算法完全不怕改壞！",
            ],
            right_html=r13,
            tip="你可以發現：Ch 07 跟 Ch 09 的測試思路完全相通——先測最小單元、再測端對端整合！",
        )
    )

    # P.14 Scenario 2: Avoiding Over-Engineering
    slides.append(
        scenario_slide(
            "過度設計警報：寫一支 15 行小工具，需要硬拆成 5 個 Class 嗎？",
            [
                ("bg-amber", "TOO MUCH!", "student", "", "老師，我學完 OOP 好興奮，剛才寫一支「幫資料夾裡的照片批次重新命名」的小腳本，硬拆了 <code>Photo</code>、<code>Renamer</code>、<code>NamePolicy</code>、<code>FolderManager</code> 四個類別，結果寫了 120 行……"),
                ("bg-indigo", "KISS RULE!", "ta", "", "哈哈這叫做<strong>過度設計（Over-Engineering）</strong>！如果只是一次性 15 行腳本，用 <code>pathlib</code> 配一個 <code>for</code> 迴圈跟 1 個函式就搞定了，硬寫 4 個 Class 反而變難讀！"),
                ("bg-sky", "WHEN OOP?", "student", "", "原來如此！所以像 Ch 06 的單次資料清洗用「函式」最清爽，像 Ch 09 這種有庫存、會員、多優惠、會持續擴充的系統才用「OOP」？"),
                ("bg-mint", "RIGHT TOOL", "prof", "", "完全抓到精髓！Python 最棒的地方就是<strong>不強迫你選邊站</strong>——小工具用函式、大系統用 OOP＋純函式混搭，選讓程式碼最清楚的那把刀就對了！"),
            ],
            "還記得 Ch 01 的《The Zen of Python》嗎？「Simple is better than complex」——簡單夠用永遠勝過為了炫技而複雜！",
        )
    )

    # P.15 Deep Q&A 1
    slides.append(
        qa_slide(
            "深度觀念辨析 ①：Ch 07（函式）與 Ch 09（OOP）實務上怎麼選、怎麼混搭？",
            [
                ("現實中的大型 Python 專案，是不是 100% 全部都寫成 Class？",
                 "<strong>不是喔！</strong>最常見也最舒服的寫法是「<strong>OOP 管有狀態的領域模型 ＋ 純函式管工具計算</strong>」。例如我們在 Ch 09 裡，<code>Member</code>、<code>Inventory</code>、<code>CafeStore</code> 用類別保護狀態，而像解析點單文字、格式化報表文字依然可以寫成清爽的獨立函式！"),
                ("如果我一開始用 Ch 07 的函式寫法寫了一個小系統，後來系統變大時可以再改寫成 OOP 嗎？",
                 "<strong>當然可以，而且這正是業界最常做的「漸進式重構」！</strong>當你發現某幾個字典開始在 5 個函式之間傳來傳去（像 Ch 07 的 <code>inv</code> 與 <code>member</code>），再把它們收攏成類別就剛剛好，完全不必第一天就猜未來！"),
                ("重構（Refactoring）時怎麼確保自己沒有把原本正確的功能改壞？",
                 "靠你在 Ch 06、07、08 學的<strong>自動化測試</strong>！只要重構前後跑過同一批測試案例全部綠燈通過，就能百分百確定行為沒跑掉！"),
            ],
            "能同時駕馭「功能分解（Ch 07）」與「物件導向（Ch 08–09）」，你就擁有了設計各種規模 Python 程式的完整工具箱！",
        )
    )

    # P.16 Deep Q&A 2
    slides.append(
        qa_slide(
            "深度觀念辨析 ②：拿到一個全新需求，怎麼決定該設計哪些 Class？",
            [
                ("面對空白紙，怎麼知道系統應該拆出哪幾個類別？",
                 "試試超好用的<strong>「名詞與動詞拆解法」</strong>：把需求說明念一遍，圈出重複出現且有自己資料的<strong>名詞</strong>（商品、庫存、會員、優惠券、訂單、商店）→ 候選類別；再把每個動作<strong>動詞</strong>（扣庫存、算折扣、集點、印收據）歸給擁有那份資料的類別！"),
                ("如果某個類別寫完發現裡面「只有一個方法、沒有任何資料」，這樣合理嗎？",
                 "如果它是為了<strong>多型互換</strong>（例如 <code>Save40(Coupon)</code>），非常合理！如果不是為了多型，那它其實只需要寫成一個普通函式（<code>def</code>）就好，不必硬包成類別！"),
                ("一個物件應該把所有功能都包在自己身上（超級大物件）嗎？",
                 "千萬別寫出「什麼都做的上帝物件（God Object）」！像 <code>CafeStore</code> 只負責協調流程，把庫存細節交給 <code>Inventory</code>、把點數規則交給 <code>Member</code>、把折價算式交給 <code>Coupon</code>，每個類別維持在 20～60 行最好讀！"),
            ],
            "名詞找物件、動詞找方法、單一職責不貪心——這三句話能幫你設計出 90% 的日常專案架構！",
        )
    )

    # P.17 Quiz 1
    slides.append(
        quiz_slide(
            "OOP 系統追蹤測驗 ①：空物件模式與多型折抵",
            """class Coupon:
    def discount(self, sub): return 0

class Save40(Coupon):
    def discount(self, sub): return 40 if sub >= 300 else 0

book = {'SAVE40': Save40()}
c1 = book.get('SAVE40', Coupon())
c2 = book.get('EXPIRED', Coupon())
print(c1.discount(350), c2.discount(350))""",
            "當傳入有效碼 <code>'SAVE40'</code> 與無效碼 <code>'EXPIRED'</code> 時，會印出什麼？",
            [
                ("A", "40 None"),
                ("B", "40 0"),
                ("C", "0 0"),
                ("D", "跳出 KeyError"),
            ],
            "B",
            "book.get('SAVE40', Coupon()) 拿到 Save40 實例，350 >= 300 折 40 元；book.get('EXPIRED', Coupon()) 查無此碼回傳預設空物件 Coupon()，呼叫 .discount(350) 安全回傳 0 元！",
            "空物件模式讓外部完全不必寫 if coupon is None，程式碼乾淨又防呆！",
        )
    )

    # P.18 Quiz 2
    slides.append(
        quiz_slide(
            "OOP 設計判斷測驗 ②：開放封閉原則（OCP）實戰",
            """# 系統已上線，現在老闆想新增「買 1000 折 150」活動：
# 做法 A：修改 CafeStore.checkout()，在裡面加 elif code == 'VIP150':
# 做法 B：新增 ThresholdCoupon('VIP150', 1000, 150) 註冊進 COUPON_BOOK
print('哪一種做法最符合開放封閉原則（OCP）？')""",
            "依據 Ch 08–09 學過的物件導向設計原則，哪一種做法最不容易改壞現有系統？",
            [
                ("A", "做法 A：全部寫在 checkout() 裡比較集中"),
                ("B", "做法 B：零修改舊核心，透過多型物件直接擴充"),
                ("C", "兩種做法完全沒有差別"),
                ("D", "應該把整個系統刪掉重寫"),
            ],
            "B",
            "做法 B 遵守開放封閉原則（OCP）：對擴充新優惠開放（新增實例或子類別即可），對修改已測試通過的 checkout() 核心封閉，大幅降低改壞舊功能的風險！",
            "每次新增規則時都問自己：「我能用『加一個新物件』取代『改舊的 if/elif』嗎？」",
        )
    )

    # P.19 Quiz 3
    slides.append(
        quiz_slide(
            "OOP 職責歸屬測驗 ③：方法應該放在哪一個類別？",
            """# 在咖啡廳 OOP 系統中，我們有以下類別：
# Product, Inventory, Member, Coupon, Order, CafeStore
# 問題：「檢查某商品目前庫存是否 < 3（需要補貨）」
# 這個方法 low_stock_items() 最適合放在哪個類別？
print('Think: 誰擁有 _stock 字典？')""",
            "依照「把行為放在擁有該資料的物件身上（高內聚）」原則，<code>low_stock_items()</code> 應該放在哪裡？",
            [
                ("A", "Product（單一商品不知道總庫存表）"),
                ("B", "Member（會員不管店內補貨）"),
                ("C", "Inventory（庫存物件直接管理 _stock 字典）"),
                ("D", "Coupon（優惠券只管折扣）"),
            ],
            "C",
            "Inventory 類別直接封裝管理全店 _stock 字典，由 Inventory.low_stock_items() 回答哪些商品快沒貨，最符合高內聚與封裝原則！",
            "口訣：「誰保管這份資料，就由誰提供操作這份資料的方法！」",
        )
    )

    # P.20 Learning Journey Map (Ch 01 - Ch 09)
    slides.append("""<section class="slide" data-title="全課回顧：從零基礎到物件導向系統設計（Ch 01–Ch 09）">
  <div class="slide-head">
    <span class="slide-tag tag-manga">MILESTONE // 全九章完整學習地圖</span>
    <h2 class="slide-h2">🎉 恭喜完成 Python 零基礎到系統架構全九章旅程！</h2>
  </div>
  <div class="slide-body" style="justify-content:center;gap:10px;">
    <div style="display:grid;grid-template-columns:repeat(3, 1fr);gap:10px;">
      <div class="panel bg-mint" style="padding:10px 12px;">
        <span class="panel-num">Ch 01–03 · 地基與思維</span>
        <div style="font-weight:800;font-size:0.95rem;margin-top:4px;">環境、型態與流程控制</div>
        <div style="font-size:0.84rem;color:#334155;">AI 時代程式思維、貼標籤模型、字串切片、檔案串流與 Pythonic 迴圈。</div>
      </div>
      <div class="panel bg-sky" style="padding:10px 12px;">
        <span class="panel-num">Ch 04–06 · 工具與實戰</span>
        <div style="font-weight:800;font-size:0.95rem;margin-top:4px;">容器、函式、解題與測試</div>
        <div style="font-size:0.84rem;color:#334155;">四大容器選型、函式模組化、五步拆題解決 5 大實務難題與 3A 單元測試！</div>
      </div>
      <div class="panel bg-indigo" style="padding:10px 12px;">
        <span class="panel-num">Ch 07–09 · 系統架構進化</span>
        <div style="font-weight:800;font-size:0.95rem;margin-top:4px;">功能分解 ➔ 物件導向重構</div>
        <div style="font-size:0.84rem;color:#334155;">親手用「三層函式拆解」與「OOP 類別重構」完成同一套咖啡廳營運系統！</div>
      </div>
    </div>
    <div class="panel bg-amber" style="padding:12px 16px;">
      <div style="font-weight:800;font-size:0.96rem;color:#92400e;">🚀 下一步可以往哪裡走？</div>
      <div style="font-size:0.9rem;color:#334155;line-height:1.58;">帶著這九章打下的扎實底子，你可以無縫接軌任何領域：<strong>資料分析（Pandas / Matplotlib）</strong>、<strong>日常自動化與爬蟲</strong>、<strong>網站與 API 開發（FastAPI / Streamlit）</strong>，或是 <strong>AI 應用開發（Gemini API）</strong>！</div>
    </div>
  </div>
""" + tip_bar("寫程式最好的學習方式永遠是「做一個解決自己真實問題的小專案」——祝你在 Python 的世界玩得開心！") + "\n</section>")

    # P.21 Summary
    slides.append(
        summary_slide(
            "Ch 09",
            "點擊底線檢核六大 OOP 系統重構心法",
            [
                ("bg-mint", "從需求文字出發，快速找出候選類別與方法的口訣是？", "名詞找類別（商品、會員、庫存、訂單），動詞找方法（扣庫存、算折、印收據）"),
                ("bg-sky", "把 <code>Inventory</code> 的 <code>_stock</code> 封裝並由 <code>deduct_all()</code> 內部呼叫 <code>check_all()</code> 的好處？", "保證交易原子性與防超賣，任何外部程式都無法把庫存改為負數"),
                ("bg-indigo", "為什麼 <code>OrderItem</code> 要記錄交易當下的 <code>unit_price</code> 而非直接讀最新菜單？", "保留歷史成交快照，日後商品漲價不會改壞過去的收據與營收報表"),
                ("bg-amber", "沒填優惠碼時回傳預設折 0 元的 <code>Coupon()</code>，這招設計技巧叫什麼？", "空物件模式（Null Object Pattern），省去到處判斷 if coupon is None"),
                ("bg-slate", "同樣一套咖啡廳系統，Ch 07 與 Ch 09 各自最擅長什麼場景？", "Ch 07 適合輕量腳本與快速原型；Ch 09（OOP）適合有狀態保護與持續擴充的長期系統"),
                ("bg-mint", "重構系統架構時，最可靠確保「沒把原本對的功能改壞」的武器是？", "自動化單元測試與整合測試（3A 模式 + assert / pytest）"),
            ],
            next_href=None,
            next_label=None,
        )
    )

    write_deck(
        Path("Python/Slide/py09_oop_cafe_redesign.html"),
        "Ch 09：物件導向系統重構 — 用 OOP 重新打造咖啡廳系統",
        "Ch 09：OOP 系統重構 — 用物件導向重解 Ch 07 咖啡廳系統",
        slides,
    )


if __name__ == "__main__":
    build()
