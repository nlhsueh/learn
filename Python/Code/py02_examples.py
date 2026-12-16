"""
nLearn Python 課程 — Ch 02 完整程式碼範例集
章節：Ch 02：Python 基本元素、變數型態、字串與檔案 I/O
說明：可直接於 VS Code、終端機或 Google Colab 中執行各段範例。
"""

# ============================================================
# P.03 程式的基本架構：PEP 8 命名規範與 __main__ 模組入口點 (invoice_app.py)
# ============================================================
def demo_p03():
    print("\n--- P.03: invoice_app.py ---")
    import math  # 1. 模組匯入一律放檔案最上方

    TAX_RATE = 0.05  # 2. 全大寫 UPPER_CASE 表示常數

    def calc_total(unit_price, qty):  # 3. snake_case 命名
    subtotal = unit_price * qty
    return math.ceil(subtotal * (1 + TAX_RATE))

    if __name__ == '__main__':  # 4. 僅直接執行此檔時才跑
    total = calc_total(120, 3)
    print(f'含稅總額：{total} 元')

# ============================================================
# P.05 變數的本質：不是裝值的盒子，是「貼在物件上的標籤」 (object_labels.py)
# ============================================================
def demo_p05():
    print("\n--- P.05: object_labels.py ---")
    a = 1000
    b = a          # 不是複製盒子，是把標籤 b 也貼到同一個物件！
    print('同一個物件嗎？', id(a) == id(b), type(a))
    a = 'Python'   # 動態型別：標籤 a 改貼到新的 str 物件
    print('a =', a, '| b =', b)
    # 多重賦值（Tuple Unpacking）：免 temp 變數直接交換！
    x, y = 10, 20
    x, y = y, x
    print(f'交換後：x={x}, y={y}')

# ============================================================
# P.06 基本資料型態全景表與 isinstance() 嚴謹型態檢查 (core_types.py)
# ============================================================
def demo_p06():
    print("\n--- P.06: core_types.py ---")
    huge = 2 ** 100          # 任意精度整數，絕不溢位！
    pi = 3.14159             # IEEE 754 雙精度浮點數
    is_ok = True             # 布林值（其實是 int 的子類別！）
    msg = '資工系'            # Unicode 字串（UTF-8 支援多語）
    empty = None             # NoneType，代表「尚無值」
    print('2^100 =', huge)
    print('isinstance(is_ok, int):', isinstance(is_ok, int))
    print('True + True =', True + True)
    print('empty is None:', empty is None)

# ============================================================
# P.07 浮點數精度陷阱（IEEE 754）：為什麼 0.1 + 0.2 != 0.3？ (float_precision.py)
# ============================================================
def demo_p07():
    print("\n--- P.07: float_precision.py ---")
    import math
    from decimal import Decimal

    raw = 0.1 + 0.2
    print('0.1 + 0.2 =', repr(raw))
    print('直接用 == 比對：', raw == 0.3)
    # 解法 1：科學運算用 math.isclose() 設定誤差容忍度
    print('math.isclose：', math.isclose(raw, 0.3))
    # 解法 2：金融帳務用 Decimal('字串') 精確十進位！
    exact = Decimal('0.1') + Decimal('0.2')
    print('Decimal 精確比對：', exact == Decimal('0.3'), exact)

# ============================================================
# P.08 算數運算子與優先權：/ 永遠是 float、// 地板除法與負數取餘 (arithmetic_ops.py)
# ============================================================
def demo_p08():
    print("\n--- P.08: arithmetic_ops.py ---")
    print('8 / 2  =', 8 / 2, type(8 / 2))    # 永遠是 float！
    print('7 // 2 =', 7 // 2)                # 地板除法 -> 3
    print('-7 // 2 =', -7 // 2)              # 向負無窮取整 -> -4！
    print('-7 % 2  =', -7 % 2)               # 餘數與除數同號 -> 1
    # 優先權陷阱：** 優先於一元負號 -
    print('-3 ** 2   =', -3 ** 2)            # 等價於 -(3 ** 2)
    print('(-3) ** 2 =', (-3) ** 2)          # 加括號才是 9
    print('2 ** 3 ** 2 =', 2 ** 3 ** 2)      # 右結合：2 ** (3 ** 2)

# ============================================================
# P.09 型態轉換與隱性風險：為什麼 bool("False") 竟然是 True？ (type_casting.py)
# ============================================================
def demo_p09():
    print("\n--- P.09: type_casting.py ---")
    # 1. 強型別：拒絕「字串 + 數字」隱性轉型
    price_str = '120'
    print('顯式轉型相加：', int(price_str) + 30)
    # 2. int() 轉浮點字串會炸掉，需先轉 float 再 int
    print('先 float 再 int：', int(float('3.9')))  # 無條件捨去小數！
    # 3. 最經典大坑：任何「非空字串」轉 bool 都是 True！
    print('bool("False") =', bool('False'))
    print('bool("0")     =', bool('0'))
    print('bool("")      =', bool(''))
    # 正確解析設定檔布林字串的方式：
    flag = 'False'.strip().lower() == 'true'
    print('安全解析結果：', flag)

# ============================================================
# P.12 字串索引、負索引、切片（Slicing）與不可變性（Immutability） (str_slicing.py)
# ============================================================
def demo_p12():
    print("\n--- P.12: str_slicing.py ---")
    s = 'PYTHON-CS'
    print('首字 / 尾字：', s[0], s[-1])
    print('前 6 字 s[:6]：', s[:6])       # 索引 0..5（不含 6）
    print('後 2 字 s[-2:]：', s[-2:])     # 從倒數第 2 個到結尾
    print('跳步取字 s[::2]：', s[::2])    # 步長 2：P, T, O, -, S
    print('反轉字串 s[::-1]：', s[::-1])  # 步長 -1 瞬間反轉！
    # 字串不可變：s[0] = 'J' 會報 TypeError，必須建新字串！
    s2 = 'J' + s[1:]
    print('新字串 s2：', s2, '| 原字串不變：', s)

# ============================================================
# P.13 現代 f-string 格式化神器：對齊、千分位、小數位與 f"{x=}" 除錯 (fstring_power.py)
# ============================================================
def demo_p13():
    print("\n--- P.13: fstring_power.py ---")
    item = 'GPU-Server'
    price = 128500
    ratio = 0.87654
    # 1. 千分位逗號與指定小數位數
    print(f'品項：{item:<12} | 價格：TWD {price:>10,}')
    print(f'良率：{ratio:.2%}（取兩位小數百分比）')
    # 2. 補零（常用於檔名編號、時間戳記）
    slide_no = 7
    print(f'檔名：ch02_slide_{slide_no:03d}.png')
    # 3. Python 3.8+ 除錯神器：自動印出「表達式=結果」
    x, y = 15, 4
    print(f'{x=}, {y=}, {x / y=:.2f}')

# ============================================================
# P.14 高頻字串方法實戰與 Raw String 防跳脫字元雷區 (str_methods.py)
# ============================================================
def demo_p14():
    print("\n--- P.14: str_methods.py ---")
    raw_line = '  alice, bob , carol\n'
    # 1. 鏈式清洗：去頭尾空白/換行 -> 用逗號切開
    names = [n.strip().title() for n in raw_line.strip().split(',')]
    print('清洗後清單：', names)
    # 2. 用 ' | ' 高效串接清單（O(n) 線性時間！）
    report = ' | '.join(names).replace('Bob', 'Robert')
    print('串接並取代：', report)
    # 3. Raw String：讓 \n 與 \t 保持原本字元，不被當成換行！
    win_path = r'C:\new_project\temp\data.csv'
    print('安全路徑：', win_path)

# ============================================================
# P.15 比較運算、邏輯優先權（not > and > or）與 is vs == (logic_identity.py)
# ============================================================
def demo_p15():
    print("\n--- P.15: logic_identity.py ---")
    # 1. 優先權：not > and > or
    # 等價於 True or (False and False) -> True or False -> True
    res = True or False and False
    print('True or False and False =', res)
    # 2. 鏈式比較（數學不等式直覺寫法）
    score = 85
    print('及格區間：', 60 <= score < 100)
    # 3. == 比值，is 比記憶體位址 id()
    a = [1, 2, 3]
    b = [1, 2, 3]
    print('a == b (值相同):', a == b)
    print('a is b (同物件):', a is b)
    token = None
    print('檢查 None 一律用 is:', token is None)

# ============================================================
# P.16 標準輸入與輸出：input() 必轉型、print(sep, end) 與 sys.stdin (std_io_demo.py)
# ============================================================
def demo_p16():
    print("\n--- P.16: std_io_demo.py ---")
    # 模擬使用者輸入：raw = input('請輸入兩科成績：') -> '85 92'
    raw = '85 92'
    # 一次拆開並轉成整數（解題與讀資料必備起手式！）
    math_sc, cs_sc = map(int, raw.split())
    avg = (math_sc + cs_sc) / 2
    # print() 的 sep（分隔符）與 end（結尾字元）參數
    print('Math', math_sc, 'CS', cs_sc, sep=' | ', end=' -> ')
    print(f'平均 {avg:.1f} 分')
    # 進階提示：大量輸入時用 sys.stdin.readline() 比 input() 快 5~10 倍

# ============================================================
# P.18 檔案讀取實戰：with open() Context Manager 與大檔迭代策略 (read_file_demo.py)
# ============================================================
def demo_p18():
    print("\n--- P.18: read_file_demo.py ---")
    # 1. 檔案小（幾 KB ~ 幾 MB）：可一次讀取，但記得指定 UTF-8！
    # with open('notes.txt', 'r', encoding='utf-8') as f:
    #     full_text = f.read()

    # 2. 最佳實務（適用任何大小，含 2GB 超大 Log 檔）：逐行惰性迭代！
    mock_file = ['ERROR 資料庫連線逾時\n', 'INFO 啟動完成\n', 'ERROR 權限不足\n']
    error_count = 0
    for line_no, line in enumerate(mock_file, 1):
    clean = line.strip()  # 去掉每行尾端的 \n
    if clean.startswith('ERROR'):
    error_count += 1
    print(f'第 {line_no} 行異常：{clean}')
    print(f'掃描完畢，共 {error_count} 筆錯誤')

# ============================================================
# P.19 檔案寫入模式（w / a / x）、pathlib 跨平台路徑與 JSON 實戰 (pathlib_json.py)
# ============================================================
def demo_p19():
    print("\n--- P.19: pathlib_json.py ---")
    from pathlib import Path
    import json

    # 1. pathlib 用 / 運算子組路徑，自動相容 Windows 與 macOS/Linux！
    base_dir = Path('data') / 'logs'
    cfg_path = base_dir / 'config.json'
    print('跨平台路徑：', cfg_path, '| 副檔名：', cfg_path.suffix)
    # 2. 序列化為 JSON 字串（ensure_ascii=False 讓中文正常顯示！）
    record = {'course': 'Python 資工', 'week': 2, 'active': True}
    payload = json.dumps(record, ensure_ascii=False, indent=2)
    print(payload)
    # 實務寫檔：cfg_path.write_text(payload, encoding='utf-8')

# ============================================================
# P.21 註解的藝術、三引號 Docstring 與現代 Type Hints 型別提示 (docstring_typing.py)
# ============================================================
def demo_p21():
    print("\n--- P.21: docstring_typing.py ---")
    def calc_final_price(price: float, tax: float = 0.05) -> float:
    """計算含稅最終售價（四捨五入至小數第 2 位）。

    Args:
    price: 未稅原價（不可為負數）
    tax: 營業稅率，預設為 5% (0.05)
    """
    # 台灣統一發票營業稅採四捨五入，先算稅後總額再取兩位
    return round(price * (1 + tax), 2)

    print('含稅價：', calc_final_price(1000.0))
    print('註解文件：', calc_final_price.__doc__.splitlines()[0])
    print('型別標註：', calc_final_price.__annotations__)

# ============================================================
# P.24 預測輸出測驗 ①：算數 / vs //、字串乘法與 bool("False") (challenge.py)
# ============================================================
def demo_p24():
    print("\n--- P.24: challenge.py ---")
    a = 10 / 2
    b = -7 // 2
    c = '2' * 3
    d = bool('False')
    print(type(a).__name__, b, c, d)

# ============================================================
# P.25 預測輸出測驗 ②：字串切片 s[1:6:2] 與輸入型態陷阱 (challenge.py)
# ============================================================
def demo_p25():
    print("\n--- P.25: challenge.py ---")
    s = 'ABCDEFG'
    part = s[1:6:2]
    x = '10'   # 模擬 input() 回傳值
    y = '5'
    print(f'{part=}, {x + y=}')

# ============================================================
# P.26 預測輸出測驗 ③：檔案模式 "w" vs "a" 與 with open 行為 (challenge.py)
# ============================================================
def demo_p26():
    print("\n--- P.26: challenge.py ---")
    with open('demo.txt', 'w', encoding='utf-8') as f:
    f.write('A\n')
    with open('demo.txt', 'w', encoding='utf-8') as f:
    f.write('B\n')
    with open('demo.txt', 'a', encoding='utf-8') as f:
    f.write('C\n')
    with open('demo.txt', 'r', encoding='utf-8') as f:
    print(f.read().splitlines())

if __name__ == "__main__":
    demo_p03()
    demo_p05()
    demo_p06()
    demo_p07()
    demo_p08()
    demo_p09()
    demo_p12()
    demo_p13()
    demo_p14()
    demo_p15()
    demo_p16()
    demo_p18()
    demo_p19()
    demo_p21()
    demo_p24()
    demo_p25()
    demo_p26()
