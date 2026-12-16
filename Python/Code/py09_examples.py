"""
nLearn Python 課程 — Ch 09 完整程式碼範例集
章節：Ch 09：物件導向系統重構 — 用 OOP 重新打造咖啡廳系統
說明：可直接於 VS Code、終端機或 Google Colab 中執行各段範例。
"""

# ============================================================
# P.06 類別 ①：Product 與 Inventory（自己擋掉超賣與負庫存！） (inventory_oop.py)
# ============================================================
def demo_p06():
    print("\n--- P.06: inventory_oop.py ---")
    from dataclasses import dataclass

    @dataclass(frozen=True)
    class Product:
    name: str
    price: int

    class Inventory:
    """封裝商品目錄與庫存：外部無法把庫存改為負數！"""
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
    print('低庫存警示：', inv.low_stock_items())

# ============================================================
# P.07 類別 ②：Member 會員物件（點數規則與唯讀 @property） (member_oop.py)
# ============================================================
def demo_p07():
    print("\n--- P.07: member_oop.py ---")
    class Member:
    """封裝會員點數：自己守護 50% 折抵上限與每滿 50 元贈 1 點規則。"""
    def __init__(self, member_id: str, name: str, points: int = 0):
    self.member_id = member_id
    self.name = name
    self._points = max(0, points)

    @property
    def points(self) -> int:
    return self._points

    def calc_redeem(self, payable_amount: int, want_pts: int) -> int:
    """純試算：回傳本次實際可折抵點數（不改動餘額）。"""
    return max(0, min(want_pts, self._points, payable_amount // 2))

    def apply_points(self, used_pts: int, final_paid: int) -> int:
    """正式提交：扣掉已折抵點數並加上新贈點數。"""
    if used_pts < 0 or used_pts > self._points:
    raise ValueError('點數異動不合法')
    earned = final_paid // 50
    self._points = self._points - used_pts + earned
    return earned

    u = Member('M01', '宇軒', points=80)
    usable = u.calc_redeem(payable_amount=350, want_pts=50)
    earned = u.apply_points(used_pts=usable, final_paid=350 - usable)
    print(f'{u.name} 折 {usable} 點、贈 {earned} 點 → 最新點數：{u.points}')

# ============================================================
# P.08 類別 ③：Coupon 多型家族（一招消滅所有 if / elif！） (coupons_oop.py)
# ============================================================
def demo_p08():
    print("\n--- P.08: coupons_oop.py ---")
    class Coupon:
    """無優惠（空物件預設）與所有優惠券的共同介面。"""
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
    print(f'優惠碼 {code:<7} -> 390 元折抵 {c.discount(390)} 元')

# ============================================================
# P.09 類別 ④：Order 與 OrderItem（讓訂單自己會算金額、會印收據！） (order_oop.py)
# ============================================================
def demo_p09():
    print("\n--- P.09: order_oop.py ---")
    from dataclasses import dataclass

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
    return '\n'.join(lines)

    o = Order('宇軒', [OrderItem('拿鐵', 120, 2), OrderItem('司康', 75, 2)], 40, 50, 6, 36)
    print(o.format_receipt())

# ============================================================
# P.10 OOP 版咖啡廳系統完整實跑：store.checkout() 與日報表！ (cafe_store_oop.py)
# ============================================================
def demo_p10():
    print("\n--- P.10: cafe_store_oop.py ---")
    from collections import Counter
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
    """商店總管：組合 Inventory、Members 與 Orders，對外只提供乾淨介面！"""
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
    print(store.daily_summary())

# ============================================================
# P.13 OOP 測試實戰：替每個類別建立獨立的自動測試安全網 (test_oop_cafe.py)
# ============================================================
def demo_p13():
    print("\n--- P.13: test_oop_cafe.py ---")
    class Coupon:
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
    print(f'✅ PASS: {fn.__name__}')

# ============================================================
# P.17 OOP 系統追蹤測驗 ①：空物件模式與多型折抵 (challenge.py)
# ============================================================
def demo_p17():
    print("\n--- P.17: challenge.py ---")
    class Coupon:
    def discount(self, sub): return 0

    class Save40(Coupon):
    def discount(self, sub): return 40 if sub >= 300 else 0

    book = {'SAVE40': Save40()}
    c1 = book.get('SAVE40', Coupon())
    c2 = book.get('EXPIRED', Coupon())
    print(c1.discount(350), c2.discount(350))

# ============================================================
# P.18 OOP 設計判斷測驗 ②：開放封閉原則（OCP）實戰 (challenge.py)
# ============================================================
def demo_p18():
    print("\n--- P.18: challenge.py ---")
    # 系統已上線，現在老闆想新增「買 1000 折 150」活動：
    # 做法 A：修改 CafeStore.checkout()，在裡面加 elif code == 'VIP150':
    # 做法 B：新增 ThresholdCoupon('VIP150', 1000, 150) 註冊進 COUPON_BOOK
    print('哪一種做法最符合開放封閉原則（OCP）？')

# ============================================================
# P.19 OOP 職責歸屬測驗 ③：方法應該放在哪一個類別？ (challenge.py)
# ============================================================
def demo_p19():
    print("\n--- P.19: challenge.py ---")
    # 在咖啡廳 OOP 系統中，我們有以下類別：
    # Product, Inventory, Member, Coupon, Order, CafeStore
    # 問題：「檢查某商品目前庫存是否 < 3（需要補貨）」
    # 這個方法 low_stock_items() 最適合放在哪個類別？
    print('Think: 誰擁有 _stock 字典？')

if __name__ == "__main__":
    demo_p06()
    demo_p07()
    demo_p08()
    demo_p09()
    demo_p10()
    demo_p13()
    demo_p17()
    demo_p18()
    demo_p19()
