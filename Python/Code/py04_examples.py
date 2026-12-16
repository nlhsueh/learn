"""
nLearn Python 課程 — Ch 04 完整程式碼範例集
章節：Ch 04：資料容器 — List、Tuple、Dict 與 Set
說明：可直接於 VS Code、終端機或 Google Colab 中執行各段範例。
"""

# ============================================================
# P.05 list 清單基礎：索引、負索引、切片與動態增刪 (shopping_list.py)
# ============================================================
def demo_p05():
    print("\n--- P.05: shopping_list.py ---")
    cart = ['鮮奶', '雞蛋', '吐司']
    cart.append('優格')         # 加在最後面
    cart.insert(1, '蘋果')      # 插在第 1 格（從 0 開始算）
    print('目前清單：', cart)
    print('最後一項：', cart[-1], '| 前兩項：', cart[:2])
    taken = cart.pop()          # 拿走並回傳最後一項
    cart.remove('雞蛋')         # 依名稱刪除第一個符合項
    print('拿走了：', taken, '| 剩下：', cart)

# ============================================================
# P.06 list 排序與進階技巧：sort() vs sorted() 與 key 規則 (sort_products.py)
# ============================================================
def demo_p06():
    print("\n--- P.06: sort_products.py ---")
    prices = [120, 45, 300, 80]
    # 1. sorted() 回傳新清單，原清單不動！
    cheap_first = sorted(prices)
    print('原清單：', prices)
    print('由小到大：', cheap_first)

    # 2. 進階：依自訂規則（key）排序商品
    items = [('珍珠奶茶', 65), ('美式咖啡', 50), ('抹茶拿鐵', 85)]
    by_price = sorted(items, key=lambda x: x[1], reverse=True)
    print('由貴到便宜：', by_price)

# ============================================================
# P.08 list 拷貝大坑：參照別名、淺拷貝（Shallow）與深拷貝（Deep） (copy_trap.py)
# ============================================================
def demo_p08():
    print("\n--- P.08: copy_trap.py ---")
    import copy

    team_a = ['小美', ['咖啡', '蛋糕']]
    alias = team_a                  # 1. 別名：同一張清單！
    shallow = team_a.copy()         # 2. 淺拷貝：外層分開，內層共用！
    deep = copy.deepcopy(team_a)    # 3. 深拷貝：裡外完全獨立！

    team_a[0] = '阿明'              # 改外層元素
    team_a[1].append('餅乾')        # 改內層小清單！

    print('alias  :', alias)
    print('shallow:', shallow)
    print('deep   :', deep)

# ============================================================
# P.09 tuple 不可變元組與超優雅的解包（Unpacking） (tuple_unpack.py)
# ============================================================
def demo_p09():
    print("\n--- P.09: tuple_unpack.py ---")
    # 1. 不可變元組：適合放不該被誤改的固定組合
    taipei = (25.0330, 121.5654)
    lat, lng = taipei                 # 解包（Unpacking）超直覺！
    print(f'緯度 {lat}, 經度 {lng}')

    # 2. 星號解包：輕鬆切出頭、中間、尾
    scores = (98, 88, 85, 79, 62)
    highest, *middle, lowest = scores
    print('最高:', highest, '| 中間:', middle, '| 最低:', lowest)

    # 3. 單元素 tuple 的小細節：一定要加逗號！
    not_tuple = (42)
    real_tuple = (42,)
    print(type(not_tuple).__name__, 'vs', type(real_tuple).__name__)

# ============================================================
# P.10 dict 字典：鍵值對（Key-Value）與防當機查詢 (menu_dict.py)
# ============================================================
def demo_p10():
    print("\n--- P.10: menu_dict.py ---")
    menu = {'美式': 55, '拿鐵': 75, '紅茶': 40}
    menu['烏龍'] = 45                 # 新增品項
    menu['拿鐵'] = 80                 # 修改價格

    # 用 .get() 安全查價，找不到不會當機！
    print('拿鐵價格：', menu.get('拿鐵', 0))
    print('抹茶價格：', menu.get('抹茶', '尚未販售'))

    # 走訪所有鍵與值（最推薦用 .items()）
    for drink, price in menu.items():
    print(f'  {drink} -> {price} 元')

    # Python 3.9+ 用 | 輕鬆合併兩份菜單
    seasonal = {'草莓牛奶': 95}
    full_menu = menu | seasonal
    print('合併後品項數：', len(full_menu))

# ============================================================
# P.11 字典實戰統計術：Counter 排行榜與 defaultdict 分組 (vote_stats.py)
# ============================================================
def demo_p11():
    print("\n--- P.11: vote_stats.py ---")
    from collections import Counter, defaultdict

    votes = ['拉麵', '咖哩', '拉麵', '壽司', '拉麵', '咖哩']

    # 方法 1：Counter 一行完成計數與排行榜！
    tally = Counter(votes)
    print('票數統計：', dict(tally))
    print('前兩名：', tally.most_common(2))

    # 方法 2：defaultdict(list) 輕鬆依分類分組
    expenses = [('餐飲', 120), ('交通', 35), ('餐飲', 85), ('書本', 320)]
    by_cat = defaultdict(list)
    for cat, cost in expenses:
    by_cat[cat].append(cost)
    print('分類明細：', dict(by_cat))

# ============================================================
# P.13 set 集合：自動去重、交聯差集與極速查詢 (event_set.py)
# ============================================================
def demo_p13():
    print("\n--- P.13: event_set.py ---")
    day1_raw = ['小美', '阿明', '小美', '宇軒', '雅婷']
    day1 = set(day1_raw)               # 自動去除重複！
    day2 = {'宇軒', '雅婷', '志豪', '佩珊'}

    print('第一天不重複人數：', len(day1))
    print('兩天都有來（交集 &）：', sorted(day1 & day2))
    print('只來第一天（差集 -）：', sorted(day1 - day2))
    print('兩天總名單（聯集 |）：', sorted(day1 | day2))
    print('阿明有參加嗎？', '阿明' in day1)

# ============================================================
# P.15 巢狀資料實戰：List of Dicts（最常見的表格與 JSON 格式） (orders_table.py)
# ============================================================
def demo_p15():
    print("\n--- P.15: orders_table.py ---")
    orders = [
    {'id': 101, 'item': '拿鐵', 'qty': 2, 'price': 75},
    {'id': 102, 'item': '司康', 'qty': 3, 'price': 55},
    {'id': 103, 'item': '拿鐵', 'qty': 1, 'price': 75},
    ]

    # 1. 計算總營業額（每筆 數量 * 單價 再加總）
    revenue = sum(o['qty'] * o['price'] for o in orders)
    print('總營業額：', revenue, '元')

    # 2. 篩選出「拿鐵」的訂單編號
    latte_ids = [o['id'] for o in orders if o['item'] == '拿鐵']
    print('拿鐵訂單編號：', latte_ids)

    # 3. 找出金額最高的那一筆訂單
    top_order = max(orders, key=lambda o: o['qty'] * o['price'])
    print('最高金額訂單：', top_order['id'], top_order['item'])

# ============================================================
# P.18 推導式進階：一行打造乾淨的 List / Dict / Set (comprehensions.py)
# ============================================================
def demo_p18():
    print("\n--- P.18: comprehensions.py ---")
    raw_tags = ['  Python ', 'AI', 'python', ' Data ', 'ai']

    # 1. Set 推導式：清洗空白、轉小寫、同時去重！
    clean_tags = {t.strip().lower() for t in raw_tags}
    print('乾淨標籤集合：', sorted(clean_tags))

    # 2. Dict 推導式：建立「商品 -> 九折價」新價目表
    menu = {'拿鐵': 80, '紅茶': 40, '司康': 60}
    sale = {k: int(v * 0.9) for k, v in menu.items() if v >= 50}
    print('滿 50 九折表：', sale)

    # 3. Dict 鍵值反轉（如 代碼 -> 名稱 轉成 名稱 -> 代碼）
    code_to_city = {'TPE': '台北', 'TXG': '台中', 'KHH': '高雄'}
    city_to_code = {v: k for k, v in code_to_city.items()}
    print('反查表：', city_to_code)

# ============================================================
# P.22 預測輸出測驗 ①：清單參照與淺拷貝追蹤 (challenge.py)
# ============================================================
def demo_p22():
    print("\n--- P.22: challenge.py ---")
    a = [1, [2, 3]]
    b = a.copy()
    a[0] = 99
    a[1].append(4)
    print(b)

# ============================================================
# P.23 預測輸出測驗 ②：字典 .get() 與集合差集 (challenge.py)
# ============================================================
def demo_p23():
    print("\n--- P.23: challenge.py ---")
    stock = {'蘋果': 5, '香蕉': 0}
    x = stock.get('香蕉', 10)
    y = stock.get('芒果', 10)
    s = {1, 2, 3} - {2, 3, 4}
    print(x, y, s)

# ============================================================
# P.24 預測輸出測驗 ③：sort() 回傳值與單元素 Tuple (challenge.py)
# ============================================================
def demo_p24():
    print("\n--- P.24: challenge.py ---")
    nums = [3, 1, 2]
    res = nums.sort()
    t = (5)
    print(res, nums, type(t).__name__)

if __name__ == "__main__":
    demo_p05()
    demo_p06()
    demo_p08()
    demo_p09()
    demo_p10()
    demo_p11()
    demo_p13()
    demo_p15()
    demo_p18()
    demo_p22()
    demo_p23()
    demo_p24()
