"""
nLearn Python 課程 — Ch 05 完整程式碼範例集
章節：Ch 05：函式與模組化設計
說明：可直接於 VS Code、終端機或 Google Colab 中執行各段範例。
"""

# ============================================================
# P.03 為什麼要寫函式？DRY 原則與「自動販賣機」思維 (dry_discount.py)
# ============================================================
def demo_p03():
    print("\n--- P.03: dry_discount.py ---")
    def calc_final(price: int, rate: float = 0.9) -> int:
    """套用折扣並四捨五入回傳整數售價。"""
    return round(price * rate)

    # 不同商品直接重複呼叫，不用複製貼上公式！
    print('咖啡九折：', calc_final(120))
    print('蛋糕八折：', calc_final(250, rate=0.8))
    print('禮盒八五折：', calc_final(600, rate=0.85))

# ============================================================
# P.04 def 與 return：print() 跟 return 的天壤之別 (print_vs_return.py)
# ============================================================
def demo_p04():
    print("\n--- P.04: print_vs_return.py ---")
    def bad_add(a, b):
    print(a + b)       # 只印在螢幕，沒有 return！

    def good_stats(nums):
    total = sum(nums)
    avg = total / len(nums)
    return total, avg  # 一次回傳多個值（自動打包成 tuple）

    x = bad_add(3, 5)
    print('bad_add 拿到的值是：', x)

    t, m = good_stats([80, 90, 100])
    print(f'總分 {t}，平均 {m:.1f}，加權後 {m * 1.1:.1f}')

# ============================================================
# P.05 參數設計四重奏：位置、關鍵字、預設值與防呆星號 * (shipping_params.py)
# ============================================================
def demo_p05():
    print("\n--- P.05: shipping_params.py ---")
    def calc_shipping(weight, *, express=False, member=False):
    """計算運費（* 後方的參數強制用關鍵字指定，防呆超清楚）。"""
    fee = 60 if weight <= 2 else 100
    if express:
    fee += 50
    if member:
    fee = max(0, fee - 30)
    return fee

    print('一般件 1.5kg：', calc_shipping(1.5))
    print('急件會員 3kg：', calc_shipping(3.0, express=True, member=True))

# ============================================================
# P.07 新手頭號大坑：永遠不要用可變物件當預設參數！ (mutable_default.py)
# ============================================================
def demo_p07():
    print("\n--- P.07: mutable_default.py ---")
    # ❌ 地雷寫法：預設清單只會在 def 那刻建立一次，全體共用！
    def bad_cart(item, bag=[]):
    bag.append(item)
    return bag

    print('客人 A (地雷)：', bad_cart('拿鐵'))
    print('客人 B (地雷)：', bad_cart('紅茶'))   # 竟然出現拿鐵！

    # ✅ 正解寫法：預設用 None，進函式再建新清單！
    def good_cart(item, bag=None):
    if bag is None:
    bag = []
    bag.append(item)
    return bag

    print('客人 A (正解)：', good_cart('拿鐵'))
    print('客人 B (正解)：', good_cart('紅茶'))

# ============================================================
# P.08 不定長度參數：*args 與 **kwargs 實戰 (args_kwargs.py)
# ============================================================
def demo_p08():
    print("\n--- P.08: args_kwargs.py ---")
    def calc_average(*scores):
    """接受任意數量的成績（打包成 tuple）。"""
    return round(sum(scores) / len(scores), 1) if scores else 0.0

    def make_profile(name, **extra):
    """接受任意數量的關鍵字設定（打包成 dict）。"""
    return {'name': name} | extra

    print('3 科平均：', calc_average(80, 90, 95))
    print('5 科平均：', calc_average(70, 75, 80, 85, 90))
    print('個人卡：', make_profile('宇軒', city='台中', hobby='攝影'))

    # 呼叫端反向拆包：把清單拆成獨立參數送進去！
    my_scores = [88, 92, 96]
    print('拆包計算：', calc_average(*my_scores))

# ============================================================
# P.10 變數住在哪裡？LEGB 作用域與「純函式」好習慣 (scope_legb.py)
# ============================================================
def demo_p10():
    print("\n--- P.10: scope_legb.py ---")
    TAX_RATE = 0.05   # Global（全域常數，全檔皆可讀取）

    def calc_tax(amount):
    # Local（區域變數，只活在這函式執行期間）
    tax = round(amount * TAX_RATE)
    return tax

    # 推薦寫法：不靠 global 偷改外面變數，改用「參數進、return 出」
    balance = 1000
    def spend(current_balance, cost):
    return current_balance - cost

    balance = spend(balance, 250)
    print('稅額：', calc_tax(500), '| 剩餘餘額：', balance)

# ============================================================
# P.11 函式也能當資料傳：lambda 匿名函式與高階函式 (lambda_hof.py)
# ============================================================
def demo_p11():
    print("\n--- P.11: lambda_hof.py ---")
    products = [
    {'name': '藍牙耳機', 'price': 1290, 'rating': 4.8},
    {'name': '滑鼠墊',   'price': 290,  'rating': 4.5},
    {'name': '機械鍵盤', 'price': 2490, 'rating': 4.9},
    ]

    # 1. lambda 臨時小函式：依評分由高到低排序
    by_rating = sorted(products, key=lambda p: p['rating'], reverse=True)
    print('最高評價：', by_rating[0]['name'])

    # 2. 篩選千元以上商品（推導式通常比 filter 更直覺！）
    premium = [p['name'] for p in products if p['price'] >= 1000]
    print('千元以上：', premium)

    # 3. 函式本身也能存進字典，變成指令分派表！
    ops = {'double': lambda x: x * 2, 'square': lambda x: x ** 2}
    print('套用 square(5)：', ops['square'](5))

# ============================================================
# P.14 遞迴（Recursion）的直覺：打開一層層俄羅斯娃娃 (recursion_demo.py)
# ============================================================
def demo_p14():
    print("\n--- P.14: recursion_demo.py ---")
    # 情境：計算「巢狀資料夾」裡所有檔案的總大小 (MB)
    folder = {
    'report.pdf': 4,
    'photos': {'trip1.jpg': 3, 'trip2.jpg': 5},
    'backup': {'old': {'data.csv': 10}},
    }

    def total_size(node):
    if isinstance(node, int):           # 1. 基底條件：遇到單一檔案，直接回傳大小
    return node
    # 2. 遞迴步驟：遇到資料夾，把裡頭每一項交給自己加總！
    return sum(total_size(child) for child in node.values())

    print('資料夾總大小：', total_size(folder), 'MB')

# ============================================================
# P.15 防禦性設計：raise 主動把關與 try / except 優雅容錯 (safe_parse.py)
# ============================================================
def demo_p15():
    print("\n--- P.15: safe_parse.py ---")
    def calc_unit_price(total: float, qty: int) -> float:
    if qty <= 0:
    raise ValueError(f'數量必須大於 0，收到：{qty}')
    return round(total / qty, 2)

    # 外層用 try / except 優雅接住錯誤，不讓整個程式崩潰！
    samples = [(300, 4), (500, 0), (180, 3)]
    for total, qty in samples:
    try:
    unit = calc_unit_price(total, qty)
    print(f'{total} / {qty} -> 單價 {unit} 元')
    except ValueError as err:
    print(f'[略過異常資料] {err}')

# ============================================================
# P.16 模組（Module）基礎：import 寫法與內建標準函式庫寶庫 (stdlib_showcase.py)
# ============================================================
def demo_p16():
    print("\n--- P.16: stdlib_showcase.py ---")
    import math
    import random
    from datetime import date, timedelta

    # 1. math：無條件進位算需要幾個包裝箱
    items = 25
    boxes = math.ceil(items / 6)
    print(f'{items} 件商品（每箱 6 件）需要 {boxes} 箱')

    # 2. random：固定隨機種子，從名單公平抽獎
    random.seed(42)
    members = ['小美', '阿明', '宇軒', '雅婷', '志豪']
    winners = random.sample(members, k=2)
    print('抽獎得主：', winners)

    # 3. datetime：計算 14 天後的截止日
    start = date(2026, 12, 16)
    deadline = start + timedelta(days=14)
    print('繳交截止日：', deadline.isoformat())

# ============================================================
# P.17 打造自己的模組架構：拆檔案與 __main__ 守門員 (modular_preview.py)
# ============================================================
def demo_p17():
    print("\n--- P.17: modular_preview.py ---")
    # 模擬 main.py 串接「計算模組」與「輸出模組」的清爽寫法
    def calc_total(price, qty, discount=0.9):
    return round(price * qty * discount)

    def format_receipt(item, total):
    return f'【收據】{item} 實付 NT$ {total:,}'

    if __name__ == '__main__':
    amt = calc_total(350, 3)
    print(format_receipt('手沖咖啡豆', amt))

# ============================================================
# P.21 預測輸出測驗 ①：可變預設參數連續呼叫追蹤 (challenge.py)
# ============================================================
def demo_p21():
    print("\n--- P.21: challenge.py ---")
    def collect(x, box=[]):
    box.append(x)
    return box

    a = collect(1)
    b = collect(2)
    c = collect(3, [])
    print(a, b, c)

# ============================================================
# P.22 預測輸出測驗 ②：LEGB 作用域與 print vs return (challenge.py)
# ============================================================
def demo_p22():
    print("\n--- P.22: challenge.py ---")
    rate = 10

    def compute(x):
    rate = 2
    return x * rate

    def show(x):
    print(x * rate)

    r1 = compute(5)
    r2 = show(5)
    print(r1, r2, rate)

# ============================================================
# P.23 預測輸出測驗 ③：*args 與 lambda 排序 (challenge.py)
# ============================================================
def demo_p23():
    print("\n--- P.23: challenge.py ---")
    def pick_longest(*words):
    return max(words, key=lambda w: len(w))

    ans = pick_longest('tea', 'latte', 'mocha', 'americano')
    print(ans, len(ans))

if __name__ == "__main__":
    demo_p03()
    demo_p04()
    demo_p05()
    demo_p07()
    demo_p08()
    demo_p10()
    demo_p11()
    demo_p14()
    demo_p15()
    demo_p16()
    demo_p17()
    demo_p21()
    demo_p22()
    demo_p23()
