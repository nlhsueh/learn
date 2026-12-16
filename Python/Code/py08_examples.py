"""
nLearn Python 課程 — Ch 08 完整程式碼範例集
章節：Ch 08：物件導向設計（OOP）
說明：可直接於 VS Code、終端機或 Google Colab 中執行各段範例。
"""

# ============================================================
# P.04 class、__init__ 與 self：餅乾模具與每塊餅乾的專屬資料 (cookie_class.py)
# ============================================================
def demo_p04():
    print("\n--- P.04: cookie_class.py ---")
    class Member:
    """咖啡廳會員藍圖（餅乾模具）。"""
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
    print('是同一個物件嗎？', m1 is m2)

# ============================================================
# P.05 方法（Method）與狀態守護：讓物件自己把關規則 (member_methods.py)
# ============================================================
def demo_p05():
    print("\n--- P.05: member_methods.py ---")
    class Member:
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
    print(f'{m.name} 折抵 {used} 點、新贈 {gained} 點 → 剩餘 {m.points} 點')

# ============================================================
# P.06 封裝（Encapsulation）與 @property：替重要屬性裝上安全門 (property_guard.py)
# ============================================================
def demo_p06():
    print("\n--- P.06: property_guard.py ---")
    class Product:
    def __init__(self, name: str, price: int):
    self.name = name
    self._price = 0
    self.price = price          # 故意走下面的 setter 驗證！

    @property
    def price(self) -> int:
    """外部讀取 p.price 時自動呼叫。"""
    return self._price

    @price.setter
    def price(self, value: int) -> None:
    """外部設定 p.price = ... 時自動把關！"""
    if value < 0:
    raise ValueError(f'價格不可為負數：{value}')
    self._price = value

    latte = Product('拿鐵', 120)
    latte.price = 130                   # 合法調價
    print(f'{latte.name} 目前售價：{latte.price} 元')
    try:
    latte.price = -50               # 觸發安全門攔截！
    except ValueError as e:
    print('🛡️ 安全門攔截：', e)

# ============================================================
# P.07 魔術方法：__str__、__repr__ 與 __eq__ 讓物件融入 Python (dunder_methods.py)
# ============================================================
def demo_p07():
    print("\n--- P.07: dunder_methods.py ---")
    class Drink:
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
    print('內容相等嗎 (==)：', d1 == d2)

# ============================================================
# P.08 現代 Python 神器：@dataclass 五行搞定資料類別 (dataclass_demo.py)
# ============================================================
def demo_p08():
    print("\n--- P.08: dataclass_demo.py ---")
    from dataclasses import dataclass, field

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
    print('小計：', a.subtotal, '| 自動支援 ==：', a == b)

# ============================================================
# P.10 物件組合（Composition）：把小物件拼裝成大系統 (composition_cart.py)
# ============================================================
def demo_p10():
    print("\n--- P.10: composition_cart.py ---")
    from dataclasses import dataclass

    @dataclass
    class Product:
    name: str
    price: int

    class Cart:
    """購物車透過「組合」管理多個 (Product, qty) 項目。"""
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
    print('購物車品項數：', len(cart.items), '| 總金額：', cart.total(), '元')

# ============================================================
# P.11 繼承（Inheritance）與 super()：共享骨架、特化規則 (inheritance_coupon.py)
# ============================================================
def demo_p11():
    print("\n--- P.11: inheritance_coupon.py ---")
    class Coupon:
    """所有優惠券的共同父類別。"""
    def __init__(self, code: str):
    self.code = code

    def discount(self, subtotal: int) -> int:
    return 0  # 預設不折抵

    class ThresholdCoupon(Coupon):
    """滿額折現券（繼承 Coupon）。"""
    def __init__(self, code: str, min_spend: int, off: int):
    super().__init__(code)     # 呼叫父類別設定 self.code
    self.min_spend = min_spend
    self.off = off

    def discount(self, subtotal: int) -> int:
    return self.off if subtotal >= self.min_spend else 0

    class PercentCoupon(Coupon):
    """打折券（繼承 Coupon）。"""
    def __init__(self, code: str, rate: float):
    super().__init__(code)
    self.rate = rate

    def discount(self, subtotal: int) -> int:
    return round(subtotal * self.rate)

    c1 = ThresholdCoupon('SAVE40', min_spend=300, off=40)
    c2 = PercentCoupon('VIP15', rate=0.15)
    print(c1.code, '折抵：', c1.discount(390), '元')
    print(c2.code, '折抵：', c2.discount(390), '元')

# ============================================================
# P.12 多型（Polymorphism）的威力：徹底消滅滿滿的 if / elif！ (polymorphism_magic.py)
# ============================================================
def demo_p12():
    print("\n--- P.12: polymorphism_magic.py ---")
    class Coupon:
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
    print(f'{type(c).__name__:<15} -> 實付 {checkout_price(390, c)} 元')

# ============================================================
# P.13 類別屬性 vs 實例屬性：別讓所有物件共用同一個清單！ (class_vs_instance.py)
# ============================================================
def demo_p13():
    print("\n--- P.13: class_vs_instance.py ---")
    class CafeMember:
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
    print('目前總會員數：', CafeMember.total_members)

# ============================================================
# P.16 單元測試實戰：如何替一個 Class 寫完整的測試案例？ (test_oop_units.py)
# ============================================================
def demo_p16():
    print("\n--- P.16: test_oop_units.py ---")
    class Member:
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
    print(f'✅ PASS: {fn.__name__}')

# ============================================================
# P.19 OOP 追蹤測驗 ①：類別屬性共享 vs 實例屬性獨立 (challenge.py)
# ============================================================
def demo_p19():
    print("\n--- P.19: challenge.py ---")
    class Box:
    shared = []
    def __init__(self, tag):
    self.tag = tag
    self.own = []

    a = Box('A')
    b = Box('B')
    a.shared.append(1)
    a.own.append(1)
    print(b.shared, b.own)

# ============================================================
# P.20 OOP 追蹤測驗 ②：多型 discount() 與 @property (challenge.py)
# ============================================================
def demo_p20():
    print("\n--- P.20: challenge.py ---")
    class Coupon:
    def discount(self, x): return 0

    class HalfCap(Coupon):
    def discount(self, x): return min(80, x // 2)

    coupons = [Coupon(), HalfCap()]
    res = [200 - c.discount(200) for c in coupons]
    print(res)

if __name__ == "__main__":
    demo_p04()
    demo_p05()
    demo_p06()
    demo_p07()
    demo_p08()
    demo_p10()
    demo_p11()
    demo_p12()
    demo_p13()
    demo_p16()
    demo_p19()
    demo_p20()
