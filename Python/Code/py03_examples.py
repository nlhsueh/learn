"""
nLearn Python 課程 — Ch 03 完整程式碼範例集
章節：Ch 03：Python 流程控制與底層慣用法
說明：可直接於 VS Code、終端機或 Google Colab 中執行各段範例。
"""

# ============================================================
# P.04 縮排即語法區塊：if / elif / else 互斥分流 (grade_tier.py)
# ============================================================
def demo_p04():
    print("\n--- P.04: grade_tier.py ---")
    score = 84
    if score >= 90:
    tier = 'A'
    elif score >= 80:
    tier = 'B'
    elif score >= 60:
    tier = 'C'
    else:
    tier = 'F'
    print(f'score={score} -> tier={tier}')

# ============================================================
# P.06 Truthy / Falsy 真值判定與短路求值（Short-Circuit） (short_circuit.py)
# ============================================================
def demo_p06():
    print("\n--- P.06: short_circuit.py ---")
    user = {'name': 'YuXuan', 'role': ''}
    # and / or 回傳「決定結果的那個運算元」，不一定是 bool！
    role = user.get('role') or 'guest'
    items = []
    if not items:
    print(f'role={role}, 購物車為空')
    # 短路防禦：前項為 False 時，後項根本不會執行（防除以零）
    n = 0
    ok = (n != 0) and (100 / n > 10)
    print('safe_check =', ok)

# ============================================================
# P.07 鏈式比較（Chained Comparisons）與三元條件表達式 (chained_ternary.py)
# ============================================================
def demo_p07():
    print("\n--- P.07: chained_ternary.py ---")
    def fetch_temp():
    print('讀取感測器...')
    return 24

    # 鏈式比較：fetch_temp() 只會被呼叫一次！
    is_comfort = 18 <= fetch_temp() <= 26
    # 三元條件表達式：value_if_true if cond else value_if_false
    mode = '節能待機' if is_comfort else '啟動冷氣'
    print(f'comfort={is_comfort}, mode={mode}')

# ============================================================
# P.09 for 與 range() 的秘密：O(1) 惰性序列，不是清單！ (range_memory.py)
# ============================================================
def demo_p09():
    print("\n--- P.09: range_memory.py ---")
    import sys
    r_small = range(10)
    r_huge  = range(10**9)  # 十億個數字的範圍
    print('range(10)   bytes:', sys.getsizeof(r_small))
    print('range(10^9) bytes:', sys.getsizeof(r_huge))
    # 而且 range 支援 O(1) 隨機索引與 O(1) 成員檢查 in！
    print('999_999_999 in r_huge:', 999_999_999 in r_huge)

# ============================================================
# P.10 多序列同步走訪：enumerate()、zip(strict=True) 與 .items() (zip_enum.py)
# ============================================================
def demo_p10():
    print("\n--- P.10: zip_enum.py ---")
    students = ['Alice', 'Bob', 'Carol']
    scores   = [92, 78, 88]
    # zip 同步走訪多個序列；Python 3.10+ 建議加 strict=True 防長度不一致！
    for rank, (name, sc) in enumerate(zip(students, scores, strict=True), 1):
    print(f'#{rank} {name}: {sc}')

# ============================================================
# P.11 while 迴圈與海象運算子（Walrus Operator :=, Py 3.8+） (walrus_while.py)
# ============================================================
def demo_p11():
    print("\n--- P.11: walrus_while.py ---")
    chunks = ['data-1', 'data-2', 'data-3', '']
    it = iter(chunks)
    # 在條件內把 next(it) 存進 chunk，同時檢查是否為空字串
    while (chunk := next(it)) != '':
    print('處理封包 ->', chunk)
    print('串流結束')

# ============================================================
# P.13 Python 獨門語法：for ... else（沒被 break 才執行！） (for_else_prime.py)
# ============================================================
def demo_p13():
    print("\n--- P.13: for_else_prime.py ---")
    n = 29
    for d in range(2, int(n ** 0.5) + 1):
    if n % d == 0:
    print(f'{n} 不是質數（可被 {d} 整除）')
    break
    else:
    # 只有整個迴圈「完全沒觸發 break」才執行！
    print(f'{n} 是質數！✅')

# ============================================================
# P.14 巢狀迴圈時間複雜度：把 O(n²) 降維成 O(n) (two_sum_fast.py)
# ============================================================
def demo_p14():
    print("\n--- P.14: two_sum_fast.py ---")
    nums = [2, 11, 7, 15]
    target = 9
    seen = set()  # 雜湊集合查找只需 O(1)
    for x in nums:
    need = target - x
    if need in seen:
    print(f'找到配對：({need}, {x})')
    break
    seen.add(x)

# ============================================================
# P.16 推導式（Comprehensions）：宣告式建立 List / Dict / Set (comprehensions.py)
# ============================================================
def demo_p16():
    print("\n--- P.16: comprehensions.py ---")
    raw = [' alice ', '', 'BOB', '  carol']
    # 1. List Comprehension（轉換 + 過濾空字串）
    clean = [s.strip().title() for s in raw if s.strip()]
    # 2. Dict Comprehension（建立字長對照表）
    lengths = {name: len(name) for name in clean}
    # 3. 條件轉換（if-else 要寫在 for 前面！）
    labels = ['長' if len(n) >= 5 else '短' for n in clean]
    print(clean)
    print(lengths)
    print(labels)

# ============================================================
# P.17 生成器表達式（Generator）搭配 any() / all()：零記憶體浪費 (gen_any_all.py)
# ============================================================
def demo_p17():
    print("\n--- P.17: gen_any_all.py ---")
    nums = [2, 4, 6, 7, 8, 10]
    def is_odd(x):
    print(f'檢查 {x}...')
    return x % 2 == 1

    # 生成器 + any()：一找到 7 是奇數就立刻短路停止！8 和 10 不會被檢查！
    has_odd = any(is_odd(x) for x in nums)
    print('包含奇數嗎？', has_odd)

# ============================================================
# P.18 結構化模式比對 match ... case ①：不只是 switch！ (match_basic.py)
# ============================================================
def demo_p18():
    print("\n--- P.18: match_basic.py ---")
    def handle_event(event):
    match event:
    case ('click', x, y):
    return f'點擊座標 ({x}, {y})'
    case ('key', 'Escape' | 'q'):
    return '退出程式'
    case {'type': 'http', 'status': 200, 'data': payload}:
    return f'收到資料：{payload}'
    case _:
    return '未知事件'
    print(handle_event(('click', 120, 45)))
    print(handle_event({'type': 'http', 'status': 200, 'data': 'OK'}))

# ============================================================
# P.19 match ... case ②：守衛條件（Guard）與星號收集 (match_guard.py)
# ============================================================
def demo_p19():
    print("\n--- P.19: match_guard.py ---")
    def run_cmd(cmd):
    match cmd.split():
    case ['deploy', env] if env in ('staging', 'prod'):
    print(f'🚀 部署至 {env} 環境')
    case ['delete', *files] if files:
    print(f'🗑️ 準備刪除 {len(files)} 個檔案：{files}')
    case _:
    print('❌ 無效指令或參數不足')
    run_cmd('deploy prod')
    run_cmd('delete a.log b.log')

# ============================================================
# P.20 for 迴圈的真相：Iterator Protocol（iter / next / StopIteration） (iterator_hood.py)
# ============================================================
def demo_p20():
    print("\n--- P.20: iterator_hood.py ---")
    nums = [10, 20]
    # for x in nums: 在 Python 底層其實等價於以下這段！
    it = iter(nums)       # 1. 呼叫 nums.__iter__() 取得迭代器
    while True:
    try:
    x = next(it)  # 2. 呼叫 it.__next__() 取下一個元素
    print('取得：', x)
    except StopIteration:
    print('收到 StopIteration，安全結束迴圈！')
    break

# ============================================================
# P.22 面試必考大坑：迴圈中的閉包延遲綁定（Late-Binding Closure） (late_binding.py)
# ============================================================
def demo_p22():
    print("\n--- P.22: late_binding.py ---")
    # ❌ 錯誤示範：三個函式共享同一個變數 i（迴圈結束時 i=2）
    bad  = [lambda: i for i in range(3)]
    # ✅ 正確解法：用預設參數 i=i 在「定義當下」就把值鎖住！
    good = [lambda i=i: i for i in range(3)]
    print('bad :', [f() for f in bad])
    print('good:', [f() for f in good])

# ============================================================
# P.25 進階追蹤 ①：for ... else 執行路徑 (challenge.py)
# ============================================================
def demo_p25():
    print("\n--- P.25: challenge.py ---")
    nums = [3, 6, 9]
    for x in nums:
    if x % 4 == 0:
    print('A')
    break
    else:
    print('B')
    print('C')

# ============================================================
# P.26 進階追蹤 ②：短路求值的實際回傳值 (challenge.py)
# ============================================================
def demo_p26():
    print("\n--- P.26: challenge.py ---")
    a = '' or 0 or 'Python' or 'Rust'
    b = 'OK' and [] and 'Done'
    print(repr(a), repr(b))

# ============================================================
# P.27 進階追蹤 ③：迴圈內原地刪除元素陷阱 (challenge.py)
# ============================================================
def demo_p27():
    print("\n--- P.27: challenge.py ---")
    data = [1, 2, 2, 3]
    for x in data:
    if x == 2:
    data.remove(x)
    print(data)

if __name__ == "__main__":
    demo_p04()
    demo_p06()
    demo_p07()
    demo_p09()
    demo_p10()
    demo_p11()
    demo_p13()
    demo_p14()
    demo_p16()
    demo_p17()
    demo_p18()
    demo_p19()
    demo_p20()
    demo_p22()
    demo_p25()
    demo_p26()
    demo_p27()
