#!/usr/bin/env python3
"""Build Ch 05: Functions & Modularity."""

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
    write_deck,
)


def build():
    slides = []

    # P.01 Cover
    slides.append(
        cover_slide(
            "CH 05",
            "函式與模組化：把程式碼變成好用的積木",
            "def / return · Parameters · Mutable Default Trap · *args / **kwargs · Scope · Lambda · Modules",
            "當程式從 20 行長大到 200 行，複製貼上只會讓維護變成惡夢！本章帶你把重複邏輯封裝成清晰好測的「函式積木」、避開可變預設參數與作用域陷阱，並學會善用模組與標準函式庫打造整齊的專案結構。",
        )
    )

    # P.02 Roadmap
    slides.append(
        roadmap_slide(
            "Ch 05",
            21,
            [
                ("bg-mint", "STAGE 1 · 函式基礎與參數設計（P.3–6）", "DRY 思維、return 與預設參數避雷", "理解為什麼要拆函式、分辨 <code>print</code> 與 <code>return</code>、設計好讀的預設與關鍵字參數，徹底避開 <code>items=[]</code> 大坑。"),
                ("bg-sky", "STAGE 2 · 彈性參數與作用域（P.7–10）", "*args/**kwargs、LEGB 與 Lambda", "掌握不定長度參數、搞懂變數住在哪層作用域、用 <code>lambda</code> 搭配高階函式，加上團購購物車踩雷劇場 ①。"),
                ("bg-indigo", "STAGE 3 · 遞迴、防錯與模組化（P.11–15）", "遞迴直覺、例外處理與模組架構", "用俄羅斯娃娃理解遞迴、用 <code>try/except</code> 與 <code>raise</code> 做防禦檢查、拆分 <code>.py</code> 模組與避開撞名地雷劇場 ②。"),
                ("bg-amber", "STAGE 4 · 深度辨析與追蹤測驗（P.16–21）", "傳參機制、拆解心法與 3 題測驗", "一次釐清函式改動外部清單的秘密、單一職責命名心法、3 題預測輸出測驗與 6 張核心檢核卡。"),
            ],
            "好的函式就像好用的家電：你只需要知道「插進什麼輸入、拿到什麼輸出」，內部細節整齊收在盒子裡！",
        )
    )

    # P.03 Why Functions / DRY (Prof)
    r3 = render_runner(
        "dry_discount.py",
        """def calc_final(price: int, rate: float = 0.9) -> int:
    \"\"\"套用折扣並四捨五入回傳整數售價。\"\"\"
    return round(price * rate)

# 不同商品直接重複呼叫，不用複製貼上公式！
print('咖啡九折：', calc_final(120))
print('蛋糕八折：', calc_final(250, rate=0.8))
print('禮盒八五折：', calc_final(600, rate=0.85))""",
        [
            {"line": 1, "vars": ["定義函式 calc_final"], "note": "def 只「登記」這台機器，還沒真的執行裡面的計算"},
            {"line": 6, "vars": ["price=120, rate=0.9 -> 108"], "note": "未傳 rate 時自動套用預設 0.9"},
            {"line": 7, "vars": ["price=250, rate=0.8 -> 200"], "note": "用關鍵字 rate=0.8 呼叫，意思一目了然"},
            {"line": 8, "vars": ["price=600, rate=0.85 -> 510"], "note": "未來改折扣進位規則，只要改函式裡那一行就全體生效！"},
        ],
        [
            "<strong>DRY 原則（Don't Repeat Yourself）</strong>：只要發現自己在複製貼上同一段邏輯超過兩次，就是把它抽成函式的最佳時機。",
            "<strong>好函式的三大好處</strong>：① 改規則只需改一處、② 幫複雜步驟取一個看得懂的名字、③ 可以單獨拿出來測試有沒有算錯！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 1 · 為什麼寫函式",
            tag_cls="tag-deep",
            title="為什麼要寫函式？DRY 原則與「自動販賣機」思維",
            bg="bg-mint",
            sfx="DRY PRINCIPLE",
            role="prof",
            bubble_html="想像你在做團購結帳，如果在十個地方都手寫 <code>round(price * 0.9)</code>，哪天老闆改成「滿額打 85 折」，你得翻遍整份程式改十次、還可能漏掉一處！把這段邏輯包成<strong>函式</strong>，就像做一台販賣機：投入參數、吐出結果。",
            kp_title="函式積木的四大部位：",
            kp_items=[
                "<strong>名稱</strong>：用動詞開頭的 <code>snake_case</code>（如 <code>calc_final</code>、<code>clean_text</code>）。",
                "<strong>參數（Input）</strong>：從外部送進機器的材料。",
                "<strong>回傳值（Output）</strong>：用 <code>return</code> 把成品交回給呼叫端。",
            ],
            right_html=r3,
            tip="幫函式取好名字非常重要！看到 <code>calc_shipping_fee()</code> 就懂它在做什麼，根本不需要額外寫註解解釋。",
        )
    )

    # P.04 print vs return & multiple returns (Prof)
    r4 = render_runner(
        "print_vs_return.py",
        """def bad_add(a, b):
    print(a + b)       # 只印在螢幕，沒有 return！

def good_stats(nums):
    total = sum(nums)
    avg = total / len(nums)
    return total, avg  # 一次回傳多個值（自動打包成 tuple）

x = bad_add(3, 5)
print('bad_add 拿到的值是：', x)

t, m = good_stats([80, 90, 100])
print(f'總分 {t}，平均 {m:.1f}，加權後 {m * 1.1:.1f}')""",
        [
            {"line": 1, "vars": ["bad_add 只 print 沒 return"], "note": "沒寫 return 的函式，執行完預設回傳 None"},
            {"line": 9, "vars": ["螢幕印 8", "x=None"], "note": "x 拿到的是 None，完全沒辦法拿去做後續計算！"},
            {"line": 12, "vars": ["t=270, m=90.0"], "note": "good_stats 用 return 回傳兩個結果，呼叫端直接解包接住"},
            {"line": 13, "vars": ["m * 1.1 = 99.0"], "note": "因為真的拿回了數值，才能繼續做加權、存檔或畫圖"},
        ],
        [
            "<strong><code>print()</code> 是給人看的，<code>return</code> 才是給程式接力用的</strong>！實務上計算函式應該專心 <code>return</code> 結果，把 <code>print()</code> 留給最外層主程式決定要不要印。",
            "<strong>遇到 <code>return</code> 會立刻結束函式</strong>：寫在 <code>return</code> 後面的同一區塊程式碼永遠不會被執行，因此也能用來做提早返回（Early Return）減少巢狀。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 1 · 回傳值核心",
            tag_cls="tag-code",
            title="def 與 return：print() 跟 return 的天壤之別",
            bg="bg-sky",
            sfx="RETURN!",
            role="prof",
            bubble_html="新手寫函式最常疑惑：「我明明看到螢幕印出 <code>8</code> 了，為什麼外面接到的變數卻是 <code>None</code>？」因為 <code>print()</code> 只是把答案貼在公告欄上，沒有把錢交到你手上；只有寫 <strong><code>return</code></strong>，呼叫端才能真的把結果接回去繼續算！",
            kp_title="掌握 return 的兩個重點：",
            kp_items=[
                "<strong>沒有 <code>return</code> 就是回傳 <code>None</code></strong>：導致外面拿去加減乘除直接報 <code>TypeError</code>。",
                "<strong>一次回傳多個值</strong>：<code>return total, avg</code> 會自動打包成元組，外面直接 <code>t, m = ...</code> 接住。",
                "<strong>職責分離</strong>：算資料的函式負責 <code>return</code>，印畫面的工作交給外層。",
            ],
            right_html=r4,
            tip="如果函式需要回傳超過 3 個欄位，建議改成回傳一個有欄位名的 <code>dict</code>，呼叫端才不會搞混順序！",
        )
    )

    # P.05 Parameters (TA)
    r5 = render_runner(
        "shipping_params.py",
        """def calc_shipping(weight, *, express=False, member=False):
    \"\"\"計算運費（* 後方的參數強制用關鍵字指定，防呆超清楚）。\"\"\"
    fee = 60 if weight <= 2 else 100
    if express:
        fee += 50
    if member:
        fee = max(0, fee - 30)
    return fee

print('一般件 1.5kg：', calc_shipping(1.5))
print('急件會員 3kg：', calc_shipping(3.0, express=True, member=True))""",
        [
            {"line": 1, "vars": ["weight(位置)", "*, express, member(強制關鍵字)"], "note": "放一個單獨的 *，後面的布林開關就必須寫名稱才能傳"},
            {"line": 10, "vars": ["weight=1.5 -> fee=60"], "note": "只傳必填參數，其餘自動用預設值 False"},
            {"line": 11, "vars": ["weight=3.0, +50, -30 -> 120"], "note": "呼叫端寫 express=True, member=True，半年後回來看依然一眼看懂！"},
        ],
        [
            "<strong>為什麼推薦布林開關用關鍵字傳參？</strong>比較 <code>calc_shipping(3.0, True, False)</code> 跟 <code>calc_shipping(3.0, express=True, member=False)</code>——前者根本看不出 <code>True/False</code> 是什麼意思！",
            "<strong>預設參數必須放在必填參數後面</strong>：<code>def f(a=1, b):</code> 是語法錯誤，Python 規定有預設值的參數要排在後面。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 1 · 參數設計",
            tag_cls="tag-code",
            title="參數設計四重奏：位置、關鍵字、預設值與防呆星號 *",
            bg="bg-indigo",
            sfx="CLEAN API",
            role="ta",
            bubble_html="大家有沒有看過那種呼叫起來寫著 <code>send_mail(u, True, False, 3)</code> 的程式？過兩天連自己都忘記那兩個布林值是什麼！只要善用<strong>預設值</strong>和<strong>強制關鍵字參數 <code>*</code></strong>，就能讓你的函式呼叫讀起來像自然語言一樣清楚。",
            kp_title="設計好用參數的三大習慣：",
            kp_items=[
                "<strong>必填放前面、預設放後面</strong>：讓常用情境只需傳 1～2 個參數就能跑。",
                "<strong>關鍵字呼叫</strong>：呼叫時寫出 <code>express=True</code>，順序對調也不怕傳錯。",
                "<strong>用 <code>*</code> 強制命名</strong>：在布林選項前放一個 <code>*</code>，強迫呼叫端寫出參數名防呆。",
            ],
            right_html=r5,
            tip="這也是為什麼 Python 內建的 <code>sorted(items, key=..., reverse=True)</code> 都把選項設計成強制關鍵字參數！",
        )
    )

    # P.06 Mutable Default Argument Trap (Prof)
    r6 = render_runner(
        "mutable_default.py",
        """# ❌ 地雷寫法：預設清單只會在 def 那刻建立一次，全體共用！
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
print('客人 B (正解)：', good_cart('紅茶'))""",
        [
            {"line": 2, "vars": ["預設 bag=[] 建立於定義時"], "note": "這份空清單被綁死在 bad_cart 函式物件上，不會每次呼叫都重建"},
            {"line": 6, "vars": ["bag=['拿鐵']"], "note": "第一次呼叫把 '拿鐵' 塞進那份共用清單"},
            {"line": 7, "vars": ["bag=['拿鐵', '紅茶']"], "note": "第二次呼叫沒傳 bag，又拿到同一個清單，直接串味！"},
            {"line": 10, "vars": ["bag=None"], "note": "None 是不可變的，安全無副作用"},
            {"line": 11, "vars": ["if bag is None: bag = []"], "note": "每次呼叫才各自建立全新空清單，兩位客人徹底隔離！"},
        ],
        [
            "<strong>為什麼 Python 會這樣設計？</strong>因為函式在 <code>def</code> 執行當下就會把預設參數的值算好並存起來（提升效能），之後每次呼叫都直接拿來用。如果預設值是 <code>int</code>、<code>str</code>、<code>None</code> 等不可變物件就沒事，但如果是 <code>[]</code> 或 <code>{}</code> 就會一路累積！",
            "<strong>鐵律記起來</strong>：預設參數永遠只放不可變物件（<code>None</code>、數字、字串、布林、元組），需要空清單或空字典時一律寫 <code>param=None</code>！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 1 · 頭號大坑",
            tag_cls="tag-deep",
            title="新手頭號大坑：永遠不要用可變物件當預設參數！",
            bg="bg-amber",
            sfx="TRAP ALERT",
            role="prof",
            bubble_html="如果你問有經驗的 Python 開發者「哪個 Bug 最容易讓人懷疑人生」，前五名一定有 <code>def add(item, bag=[]):</code>！因為預設清單只在 <code>def</code> 定義那刻建立<strong>一次</strong>，後續每次不傳參數呼叫都會共用同一個清單！",
            kp_title="一眼識破與標準解法：",
            kp_items=[
                "<strong>看到 <code>=[]</code> 或 <code>={}</code> 立刻拉警報</strong>：這會導致前一次呼叫的資料殘留到下一次。",
                "<strong>標準黃金寫法</strong>：預設改寫成 <code>bag=None</code>，函式第一行寫 <code>if bag is None: bag = []</code>。",
                "<strong>不可變預設值則完全安全</strong>：<code>rate=0.9</code>、<code>title=''</code>、<code>flag=False</code> 都很 OK。",
            ],
            right_html=r6,
            tip="VS Code 搭配 Ruff 或 Pylint 外掛時，只要你一寫 <code>bag=[]</code> 就會立刻跳出黃色波浪線提醒你！",
        )
    )

    # P.07 *args and **kwargs (TA)
    r7 = render_runner(
        "args_kwargs.py",
        """def calc_average(*scores):
    \"\"\"接受任意數量的成績（打包成 tuple）。\"\"\"
    return round(sum(scores) / len(scores), 1) if scores else 0.0

def make_profile(name, **extra):
    \"\"\"接受任意數量的關鍵字設定（打包成 dict）。\"\"\"
    return {'name': name} | extra

print('3 科平均：', calc_average(80, 90, 95))
print('5 科平均：', calc_average(70, 75, 80, 85, 90))
print('個人卡：', make_profile('宇軒', city='台中', hobby='攝影'))

# 呼叫端反向拆包：把清單拆成獨立參數送進去！
my_scores = [88, 92, 96]
print('拆包計算：', calc_average(*my_scores))""",
        [
            {"line": 1, "vars": ["*scores 收集位置參數成 tuple"], "note": "不管呼叫端傳 2 個還是 10 個數字，都會收進 scores 元組"},
            {"line": 5, "vars": ["**extra 收集關鍵字成 dict"], "note": "沒事先宣告的 key=value 都會自動收進 extra 字典"},
            {"line": 9, "vars": ["scores=(80, 90, 95) -> 88.3"], "note": "傳 3 個數字直接算平均"},
            {"line": 11, "vars": ["extra={'city':'台中','hobby':'攝影'}"], "note": "彈性附加任意欄位，寫報表或設定工具超方便"},
            {"line": 15, "vars": ["*my_scores 拆成 88, 92, 96"], "note": "在呼叫時加 *，可以把現有清單拆開送進函式"},
        ],
        [
            "<strong>重點是星號 <code>*</code> 與 <code>**</code>，名字可以自訂</strong>：業界習慣叫 <code>*args</code>、<code>**kwargs</code>，但取更有意義的名字如 <code>*scores</code>、<code>**options</code> 可讀性更高！",
            "<strong>參數順序規則</strong>：<code>def f(一般參數, *args, 關鍵字參數=預設, **kwargs):</code>，單星號永遠在雙星號前面。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 2 · 彈性參數",
            tag_cls="tag-code",
            title="不定長度參數：*args 與 **kwargs 實戰",
            bg="bg-sky",
            sfx="*ARGS **KW",
            role="ta",
            bubble_html="你有沒有好奇過，為什麼內建的 <code>print(a, b, c, d)</code> 不管你塞幾個東西進去都吃得下？秘密就是 <strong><code>*args</code></strong>（把多出來的位置參數收成 <code>tuple</code>）與 <strong><code>**kwargs</code></strong>（把多出來的命名參數收成 <code>dict</code>）！",
            kp_title="一顆星 vs 兩顆星：",
            kp_items=[
                "<strong><code>*args</code>（收集成 tuple）</strong>：不知道會傳幾個值時使用（如算平均、求最大）。",
                "<strong><code>**kwargs</code>（收集成 dict）</strong>：不知道會傳哪些設定選項時使用（如自訂標籤、設定檔）。",
                "<strong>呼叫端也能拆包</strong>：<code>fn(*my_list)</code> 與 <code>fn(**my_dict)</code> 把容器拆開傳入。",
            ],
            right_html=r7,
            tip="如果函式參數數量其實是固定的（例如固定要 3 個欄位），就直接明確列出名字，不要濫用 <code>**kwargs</code>，否則 IDE 沒辦法幫你自動提示參數名稱喔！",
        )
    )

    # P.08 Scope LEGB & Pure Functions (Prof)
    r8 = render_runner(
        "scope_legb.py",
        """TAX_RATE = 0.05   # Global（全域常數，全檔皆可讀取）

def calc_tax(amount):
    # Local（區域變數，只活在這函式執行期間）
    tax = round(amount * TAX_RATE)
    return tax

# 推薦寫法：不靠 global 偷改外面變數，改用「參數進、return 出」
balance = 1000
def spend(current_balance, cost):
    return current_balance - cost

balance = spend(balance, 250)
print('稅額：', calc_tax(500), '| 剩餘餘額：', balance)""",
        [
            {"line": 1, "vars": ["TAX_RATE=0.05 (Global)"], "note": "定義在最外層的全域常數，任何函式都能「讀取」"},
            {"line": 5, "vars": ["tax=25 (Local)"], "note": "函式裡建立的 tax 只存在函式內，外面存取不到"},
            {"line": 10, "vars": ["純函式 spend(1000, 250) -> 750"], "note": "不直接修改外面的 balance，而是把新結果 return 回來更新"},
            {"line": 14, "vars": ["稅額=25, 餘額=750"], "note": "資料流向一清二楚，除錯與測試都超輕鬆！"},
        ],
        [
            "<strong>LEGB 搜尋順序</strong>：Python 找一個變數時會依序找 <strong>L</strong>ocal（自家函式內）→ <strong>E</strong>nclosing（外層包住的函式）→ <strong>G</strong>lobal（整個檔案最外層）→ <strong>B</strong>uilt-in（內建如 <code>len</code>、<code>sum</code>）。",
            "<strong>不要拿內建函式當變數名</strong>：如果你寫了 <code>list = [1, 2]</code> 或 <code>sum = 100</code>，會把 Built-in 遮蔽掉，後面呼叫 <code>sum([1, 2])</code> 就會爆炸！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 2 · 作用域觀念",
            tag_cls="tag-deep",
            title="變數住在哪裡？LEGB 作用域與「純函式」好習慣",
            bg="bg-mint",
            sfx="LEGB SCOPE",
            role="prof",
            bubble_html="把變數想成你家裡的東西：函式裡建立的變數（<strong>Local</strong>）就像你房間裡的私人物品，走出房門就看不到；寫在檔案最外層的（<strong>Global</strong>）像客廳公告欄，大家都能看。實務上最穩的習慣是：<strong>讀全域常數 OK，但盡量別用 <code>global</code> 偷改外部變數</strong>！",
            kp_title="寫出好除錯函式的關鍵：",
            kp_items=[
                "<strong>LEGB 查找順序</strong>：先找自己函式（L）→ 外層函式（E）→ 全域（G）→ 內建（B）。",
                "<strong>擁抱「純函式」思維</strong>：相同輸入永遠給相同輸出，不偷改外面狀態，超好測試。",
                "<strong>別遮蔽內建名</strong>：避免取名 <code>list</code>、<code>dict</code>、<code>str</code>、<code>sum</code>、<code>id</code>。",
            ],
            right_html=r8,
            tip="如果在函式內想「直接改寫」外面的同名變數卻沒宣告 <code>global</code>，Python 會拋出 <code>UnboundLocalError</code>——這正好提醒你改用參數與 <code>return</code>！",
        )
    )

    # P.09 Lambda & Higher-Order Functions (TA)
    r9 = render_runner(
        "lambda_hof.py",
        """products = [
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
print('套用 square(5)：', ops['square'](5))""",
        [
            {"line": 8, "vars": ["lambda p: p['rating']"], "note": "lambda 是一個免取名的單行小函式，專門配給 key= 使用"},
            {"line": 12, "vars": ["premium=['藍牙耳機','機械鍵盤']"], "note": "對清單做篩選與轉換時，推導式往往比 filter/map 更好讀"},
            {"line": 16, "vars": ["ops 字典存著兩個函式"], "note": "在 Python 裡函式跟數字一樣，可以放進字典或當參數傳遞！"},
            {"line": 17, "vars": ["ops['square'](5) -> 25"], "note": "查字典拿到函式後直接加括號呼叫"},
        ],
        [
            "<strong>什麼時候用 <code>lambda</code>，什麼時候用 <code>def</code>？</strong>只在需要「一次性的極短運算」（特別是 <code>sorted</code> / <code>max</code> / <code>min</code> 的 <code>key=</code>）時用 <code>lambda</code>；只要超過一行或想重複用，一律用 <code>def</code> 取個好名字！",
            "<strong>函式是一等公民（First-Class Function）</strong>：可以當參數傳、可以存進清單或字典、也可以當成另一個函式的回傳值。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 2 · 高階函式",
            tag_cls="tag-code",
            title="函式也能當資料傳：lambda 匿名函式與高階函式",
            bg="bg-sky",
            sfx="LAMBDA!",
            role="ta",
            bubble_html="在 Python 裡，函式跟數字、字串一樣，都可以放進變數、塞進字典、甚至當成參數傳給另一個函式！當你只需要一個超短的臨時規則（像是排序時告訴 <code>sorted()</code> 要比哪個欄位），寫 <strong><code>lambda</code></strong> 一行就收工。",
            kp_title="Lambda 使用黃金守則：",
            kp_items=[
                "<strong>語法結構</strong>：<code>lambda 參數: 回傳運算式</code>（只能寫單一運算式，自動回傳）。",
                "<strong>最佳舞台</strong>：<code>sorted(..., key=lambda x: ...)</code>、<code>max()</code>、<code>min()</code>。",
                "<strong>別寫太長</strong>：需要多步驟或想重用時，寫 <code>def</code> 永遠更清楚！",
            ],
            right_html=r9,
            tip="用「字典存函式」（分派表）常常能取代一長串重複的 <code>if/elif/elif</code>，程式碼會瞬間俐落很多！",
        )
    )

    # P.10 Scenario 1: Group Buy Cart Disaster (Prof)
    slides.append(
        scenario_slide(
            "團購系統大烏龍：昨天客人的便當竟然跑進今天客人的購物車！",
            [
                ("bg-amber", "MYSTERY!", "student", "", "慘了！我寫的團購下單函式 <code>def add_order(item, cart=[]):</code> 剛上線，結果第一位客人點了雞腿便當，第二位沒傳購物車的客人竟然也多出一個雞腿便當！"),
                ("bg-indigo", "MUTABLE!", "ta", "", "這是 Python 經典頭號地雷！預設參數 <code>cart=[]</code> 只在程式啟動、定義函式時建立了一次，之後所有沒傳 <code>cart</code> 的客人都在用同一個袋子！"),
                ("bg-sky", "FIX IT!", "student", "", "原來如此！難怪我在本機只測一次都沒發現，測第二次才炸開！所以我該把預設值改成 <code>None</code> 對吧？"),
                ("bg-mint", "CART=NONE", "prof", "", "沒錯！改成 <code>def add_order(item, cart=None):</code>，進去後寫 <code>if cart is None: cart = []</code>。以後寫完函式，養成習慣連續呼叫兩次測試看看！"),
            ],
            "測試任何函式時，務必「連續呼叫兩次」以上，才能立刻抓出狀態殘留或預設參數污染！",
        )
    )

    # P.11 Recursion Intuition (Prof)
    r11 = render_runner(
        "recursion_demo.py",
        """# 情境：計算「巢狀資料夾」裡所有檔案的總大小 (MB)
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

print('資料夾總大小：', total_size(folder), 'MB')""",
        [
            {"line": 2, "vars": ["folder 含 3 層巢狀"], "note": "資料夾裡可能還有資料夾，層數事先不知道有幾層"},
            {"line": 9, "vars": ["基底條件 isinstance(..., int)"], "note": "拆到最裡層是數字（檔案大小）就停下來直接回傳"},
            {"line": 12, "vars": ["遞迴展開 photos(8) 與 backup(10)"], "note": "每一層只管把子項目交給 total_size 算完相加，邏輯超精簡！"},
            {"line": 14, "vars": ["4 + (3+5) + 10 = 22 MB"], "note": "不管資料夾藏了幾層，短短 5 行全都能算出來"},
        ],
        [
            "<strong>遞迴的兩大必備元件</strong>：① <strong>基底條件（Base Case）</strong>——什麼時候停下來；② <strong>遞迴步驟</strong>——每次呼叫都必須把問題「縮小」一步，否則會無限呼叫做爆堆疊（<code>RecursionError</code>）！",
            "<strong>何時用遞迴、何時用迴圈？</strong>一般線性計數用 <code>for</code> / <code>while</code> 最快最省記憶體；但遇到「不知道有幾層的樹狀／巢狀結構」（資料夾、分類樹、JSON 巢狀）時，遞迴最自然好寫！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 3 · 遞迴直覺",
            tag_cls="tag-deep",
            title="遞迴（Recursion）的直覺：打開一層層俄羅斯娃娃",
            bg="bg-indigo",
            sfx="RECURSION",
            role="prof",
            bubble_html="很多人聽到「函式自己呼叫自己」會覺得很玄，其實就像打開<strong>俄羅斯娃娃</strong>：如果手上是最小的那顆，就直接停下；如果裡面還有娃娃，就打開來用一樣的方法繼續拆！處理「層數不固定的資料夾或巢狀分類」時，遞迴比寫五層迴圈優雅一百倍。",
            kp_title="寫對遞迴的兩個保命符：",
            kp_items=[
                "<strong>先寫停止條件（Base Case）</strong>：沒寫煞車就會無限呼叫直到噴 <code>RecursionError</code>。",
                "<strong>每次呼叫都要縮小規模</strong>：確保一定會走到停止條件。",
                "<strong>簡單計數仍用迴圈</strong>：Python 預設遞迴深度上限約 1000 層，線性任務用 <code>for</code> 更穩。",
            ],
            right_html=r11,
            tip="想驗證遞迴對不對，先用最簡單的小例子（只有 1 個檔案、只有 1 層空資料夾）手工跑一遍！",
        )
    )

    # P.12 Defensive Programming & Exceptions (Prof)
    r12 = render_runner(
        "safe_parse.py",
        """def calc_unit_price(total: float, qty: int) -> float:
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
        print(f'[略過異常資料] {err}')""",
        [
            {"line": 2, "vars": ["防禦檢查 qty <= 0"], "note": "在函式入口主動把關，遇到不合理輸入直接 raise ValueError"},
            {"line": 9, "vars": ["try 區塊保護呼叫"], "note": "第一筆 (300, 4) 順利算出 75.0 元"},
            {"line": 12, "vars": ["攔截 (500, 0) 的 ValueError"], "note": "印出清楚錯誤原因並略過，程式繼續順利處理下一筆 (180, 3)！"},
        ],
        [
            "<strong>千萬不要寫空的 <code>except:</code>（Bare Except）</strong>！把所有錯誤全吞掉會讓你連拼字錯誤都看不到；請精準捕捉預期錯誤（如 <code>ValueError</code>、<code>FileNotFoundError</code>、<code>ZeroDivisionError</code>）。",
            "<strong>提早報錯（Fail Fast）</strong>：與其讓錯誤數字默默流到最後把報表算歪，不如在函式開頭用 <code>raise ValueError('清楚原因')</code> 提早喊停！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 3 · 防錯護欄",
            tag_cls="tag-code",
            title="防禦性設計：raise 主動把關與 try / except 優雅容錯",
            bg="bg-mint",
            sfx="TRY / EXCEPT",
            role="prof",
            bubble_html="真實世界的使用者輸入常常充滿驚喜——把數量打成 0、把金額打成中文、把檔案刪掉。好的函式會先在入口檢查輸入合不合理（不合理就 <code>raise ValueError</code>），再由外層用 <code>try / except</code> 接住，讓單筆錯誤不會弄垮整批作業！",
            kp_title="例外處理三大好習慣：",
            kp_items=[
                "<strong>精準捕捉型別</strong>：寫 <code>except ValueError as e:</code>，不要什麼錯都一網打盡。",
                "<strong>只包最小範圍</strong>：<code>try</code> 裡面只放真的可能出錯的那一兩行。",
                "<strong>錯誤訊息要能救命</strong>：<code>raise ValueError</code> 時把收到的異常值一起印出來。",
            ],
            right_html=r12,
            tip="<code>try / except</code> 還可以搭配 <code>else</code>（完全沒出錯才跑）與 <code>finally</code>（不管有沒有出錯最後都一定會跑，例如清理資源）。",
        )
    )

    # P.13 Modules & Standard Library (TA)
    r13 = render_runner(
        "stdlib_showcase.py",
        """import math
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
print('繳交截止日：', deadline.isoformat())""",
        [
            {"line": 1, "vars": ["匯入 math, random, datetime"], "note": "Python 內建『自帶電池』標準函式庫，完全免安裝就能 import"},
            {"line": 7, "vars": ["math.ceil(25/6) -> 5"], "note": "算箱數、頁數必備的無條件進位"},
            {"line": 13, "vars": ["random.sample 不重複抽 2 人"], "note": "抽獎用 sample 保證不重複；抽可重複才用 choices"},
            {"line": 18, "vars": ["2026-12-30"], "note": "timedelta 自動幫你算跨月、跨年與閏年，別自己手算日期！"},
        ],
        [
            "<strong>四種常見 <code>import</code> 寫法</strong>：① <code>import math</code>（推薦，來源最清楚）、② <code>from datetime import date</code>（常用小工具）、③ <code>import pandas as pd</code>（長名字取簡稱）、④ <code>from math import *</code>（❌ 避免！容易撞名覆蓋）。",
            "<strong>善用「自帶電池（Batteries Included）」</strong>：寫工具前先想一下標準庫有沒有——日期用 <code>datetime</code>、路徑用 <code>pathlib</code>、表格用 <code>csv</code>、資料交換用 <code>json</code>、統計用 <code>statistics</code>！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 3 · 模組與標準庫",
            tag_cls="tag-code",
            title="模組（Module）基礎：import 寫法與內建標準函式庫寶庫",
            bg="bg-sky",
            sfx="IMPORT!",
            role="ta",
            bubble_html="寫 Python 最棒的福利就是「不用什麼都從零手刻」！任何一個 <code>.py</code> 檔就是一個<strong>模組</strong>，Python 還內建了一整座超好用的「標準函式庫工具箱」——算數學、抽獎、算日期、讀 CSV／JSON，只要一行 <code>import</code> 就能直接拿來用！",
            kp_title="四大必認識內建神器：",
            kp_items=[
                "<strong><code>math</code> / <code>statistics</code></strong>：進位、開根號、平均數、中位數。",
                "<strong><code>random</code></strong>：抽獎 <code>sample()</code>、洗牌 <code>shuffle()</code>、亂數。",
                "<strong><code>datetime</code> / <code>pathlib</code> / <code>json</code> / <code>csv</code></strong>：日期、跨平台路徑與檔案格式。",
            ],
            right_html=r13,
            tip="千萬別用 <code>from xxx import *</code>！它會把整個模組上百個名字全倒進來，很容易不知不覺蓋掉你自己的變數或函式。",
        )
    )

    # P.14 Building Your Own Modular Architecture (Prof)
    arch_html = """<div class="panel bg-slate" style="padding:14px 16px;font-family:'JetBrains Mono',monospace;font-size:0.86rem;line-height:1.7;">
      <div style="font-weight:800;color:#0f766e;margin-bottom:6px;font-family:'Noto Sans TC',sans-serif;">📁 清楚的模組化小專案結構</div>
      <div>my_shop/</div>
      <div>├── <strong>pricing.py</strong> &nbsp;&nbsp;&nbsp;<span style="color:#64748b;"># 純計算：折扣、運費、稅額（零 print）</span></div>
      <div>├── <strong>formatter.py</strong> &nbsp;<span style="color:#64748b;"># 排版輸出：產生收據文字、金額格式</span></div>
      <div>├── <strong>main.py</strong> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span style="color:#64748b;"># 主流程：import 上面兩個並串起流程</span></div>
      <div>└── <strong>test_pricing.py</strong> <span style="color:#64748b;"># 驗證測試：assert 檢查邊界條件</span></div>
    </div>
    """ + render_runner(
        "modular_preview.py",
        """# 模擬 main.py 串接「計算模組」與「輸出模組」的清爽寫法
def calc_total(price, qty, discount=0.9):
    return round(price * qty * discount)

def format_receipt(item, total):
    return f'【收據】{item} 實付 NT$ {total:,}'

if __name__ == '__main__':
    amt = calc_total(350, 3)
    print(format_receipt('手沖咖啡豆', amt))""",
        [
            {"line": 2, "vars": ["計算層 calc_total"], "note": "只做數學運算，不碰螢幕或檔案，最容易單獨驗證"},
            {"line": 5, "vars": ["呈現層 format_receipt"], "note": "專心管文字排版與千分位格式"},
            {"line": 8, "vars": ["__main__ 主程式入口"], "note": "加上守門員，讓檔案既能直接執行，也能被其他檔案安全 import"},
        ],
        [
            "<strong>為什麼要分檔案？</strong>把「計算」跟「排版／讀檔」分開後，哪天你想把終端機介面換成網頁版或 LINE Bot，<code>pricing.py</code> 一行都不用改就能直接沿用！",
            "<strong>單向相依原則</strong>：讓 <code>main.py</code> 去匯入 <code>pricing.py</code>，不要讓兩個檔案互相匯入（否則會造成循環匯入 <code>ImportError</code>）。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 3 · 模組化架構",
            tag_cls="tag-deep",
            title="打造自己的模組架構：拆檔案與 __main__ 守門員",
            bg="bg-indigo",
            sfx="MODULAR!",
            role="prof",
            bubble_html="把所有功能塞進一支 500 行的 <code>app.py</code>，就像把衣服、鍋碗、工具全倒進同一個衣櫃！只要依照職責拆成 <strong>計算模組</strong>、<strong>排版模組</strong>、<strong>主流程</strong>，每支檔案短短幾十行，找問題跟加新功能都輕鬆十倍。",
            kp_title="拆分模組的三個黃金原則：",
            kp_items=[
                "<strong>邏輯與介面分離</strong>：算錢的歸 <code>pricing.py</code>，印畫面的歸 <code>formatter.py</code>。",
                "<strong>加上 <code>if __name__ == '__main__':</code></strong>：保護測試碼不在被 <code>import</code> 時亂跑。",
                "<strong>保持單向匯入</strong>：主程式匯入工具模組，避免 A 匯入 B、B 又匯入 A。",
            ],
            right_html=arch_html,
            tip="小提醒：當多個模組放在同一個資料夾裡被當成「套件（Package）」匯入時，可以在資料夾裡放一個空的 <code>__init__.py</code> 讓結構更明確！",
        )
    )

    # P.15 Scenario 2: Shadowing random.py (Prof)
    slides.append(
        scenario_slide(
            "神秘的 AttributeError：我只是把練習檔取名叫 random.py！",
            [
                ("bg-amber", "WHAT?!", "student", "", "老師，我的程式明明只寫了 <code>import random</code> 跟 <code>random.randint(1, 6)</code>，竟然跳出 <code>AttributeError: module 'random' has no attribute 'randint'</code>！Python 壞掉了嗎？"),
                ("bg-indigo", "FILENAME!", "ta", "", "哈哈這題我超熟！快看一下你左側資料夾——你是不是把這支練習檔取名叫 <strong><code>random.py</code></strong>？"),
                ("bg-sky", "OH NO...", "student", "", "對耶！我練習抽獎就順手存成 <code>random.py</code>……所以它 <code>import random</code> 時其實匯入了我自己？！"),
                ("bg-mint", "SHADOWING", "prof", "", "完全答對！Python 匯入模組時會「先找目前資料夾」，結果找到了你自己的 <code>random.py</code>（模組遮蔽）。只要改名成 <code>dice_demo.py</code> 並刪掉舊的 <code>__pycache__</code> 就立刻恢復正常！"),
            ],
            "檔案命名避雷清單：絕對不要把自己的 <code>.py</code> 檔命名成 <code>random.py</code>、<code>math.py</code>、<code>json.py</code>、<code>csv.py</code>、<code>test.py</code>！",
        )
    )

    # P.16 QA 1
    slides.append(
        qa_slide(
            "深度觀念辨析 ①：在函式裡改了外面的清單，為什麼外面真的變了？",
            [
                ("呼叫函式把一個 <code>list</code> 傳進去，在裡面做 <code>data.append(99)</code>，為什麼函式結束後外面的清單也多出 <code>99</code>？",
                 "因為 Python 傳參數是「傳物件參考（Pass by Object Reference）」——函式裡拿到的參數跟外面變數貼在<strong>同一個清單物件</strong>上！做「原地修改（<code>.append()</code>、<code>.sort()</code>）」就會改到同一個物件；但如果做「重新綁定（<code>data = [1, 2]</code>）」就只會影響函式內部。"),
                ("如果我希望函式「不要不小心改壞呼叫端的原始清單」，該怎麼寫？",
                 "最乾淨的做法是在函式內建立新清單（例如用 <code>sorted(data)</code>、推導式 <code>[...]</code>，或先寫 <code>result = data.copy()</code> 再改 <code>result</code>），最後把新清單 <code>return</code> 出去！"),
                ("那傳入整數或字串（如 <code>def inc(n): n += 1</code>）為什麼不會改到外面的 <code>n</code>？",
                 "因為整數 <code>int</code> 和字串 <code>str</code> 是不可變物件！<code>n += 1</code> 其實是建立新數字並把區域標籤 <code>n</code> 改貼過去，外面的標籤完全沒動。"),
            ],
            "一個好習慣：如果函式會「原地修改」傳入的清單，請在函式名字或 Docstring 寫清楚；否則預設都應該「不改原資料、回傳新結果」。",
        )
    )

    # P.17 QA 2
    slides.append(
        qa_slide(
            "深度觀念辨析 ②：函式要拆多細才剛好？命名與單一職責心法",
            [
                ("一支程式裡，什麼時候代表一個函式「寫太長了，該拆開」？",
                 "三個明顯訊號：① 超過約 25～30 行，一個螢幕塞不下；② 你很難用「一個簡短動詞短語」形容它做什麼（得說「讀取並清洗並計算並寄信」）；③ 裡面縮排超過 3 層！"),
                ("函式命名有什麼實用的好技巧？",
                 "一律用<strong>動詞開頭</strong>表達動作：計算用 <code>calc_...</code>、檢查真假用 <code>is_...</code> 或 <code>has_...</code>（如 <code>is_valid_email</code>）、轉換資料用 <code>parse_...</code> 或 <code>format_...</code>、讀取用 <code>load_...</code>。"),
                ("拆成很多小函式會不會讓程式變慢？",
                 "對 99% 的日常工具、資料分析與網站應用來說，呼叫函式的時間成本微乎其微（奈秒等級），但換來的「易讀、好除錯、可重用」價值卻是百倍以上！"),
            ],
            "記住單一職責原則（SRP）：讓每個小函式只專心把一件事做到滿分，再由主流程把它們串成一條流暢的管線！",
        )
    )

    # P.18 Quiz 1
    slides.append(
        quiz_slide(
            "預測輸出測驗 ①：可變預設參數連續呼叫追蹤",
            """def collect(x, box=[]):
    box.append(x)
    return box

a = collect(1)
b = collect(2)
c = collect(3, [])
print(a, b, c)""",
            "請追蹤三次呼叫 <code>collect</code> 後，<code>a</code>、<code>b</code>、<code>c</code> 分別是什麼？",
            [
                ("A", "[1] [2] [3]"),
                ("B", "[1, 2] [1, 2] [3]"),
                ("C", "[1] [1, 2] [1, 2, 3]"),
                ("D", "[1, 2, 3] [1, 2, 3] [3]"),
            ],
            "B",
            "a 與 b 都沒傳第二個參數，所以共用同一個預設清單，先加 1 再加 2，兩者都指向 [1, 2]；第三次 c 明確傳入全新的 []，所以 c 是獨立的 [3]！",
            "再強調一次：實務上永遠寫 box=None 並在函式裡建新清單！",
        )
    )

    # P.19 Quiz 2
    slides.append(
        quiz_slide(
            "預測輸出測驗 ②：LEGB 作用域與 print vs return",
            """rate = 10

def compute(x):
    rate = 2
    return x * rate

def show(x):
    print(x * rate)

r1 = compute(5)
r2 = show(5)
print(r1, r2, rate)""",
            "注意最後一行 <code>print(r1, r2, rate)</code> 會印出什麼？",
            [
                ("A", "10 50 2"),
                ("B", "10 None 10"),
                ("C", "50 None 10"),
                ("D", "10 50 10"),
            ],
            "B",
            "compute 內的區域變數 rate=2 只活在函式裡，不影響外面的全域 rate=10，回傳 10；show 沒有寫 return（只印出 50），所以 r2 是 None；最後印出 10 None 10！",
            "分清楚「函式裡 print 出的字」跟「函式真正 return 回來的值」，就不會再被 None 嚇到了！",
        )
    )

    # P.20 Quiz 3
    slides.append(
        quiz_slide(
            "預測輸出測驗 ③：*args 與 lambda 排序",
            """def pick_longest(*words):
    return max(words, key=lambda w: len(w))

ans = pick_longest('tea', 'latte', 'mocha', 'americano')
print(ans, len(ans))""",
            "請問執行左側程式碼後，會印出哪個結果？",
            [
                ("A", "tea 3"),
                ("B", "latte 5"),
                ("C", "americano 9"),
                ("D", "跳出 TypeError"),
            ],
            "C",
            "*words 把四個字串收成元組，max() 搭配 key=lambda w: len(w) 依字串長度比大小，找出最長的 'americano'（長度 9）！",
            "其實這裡直接寫 key=len 更精簡喔——因為 len 本身就是一個函式！",
        )
    )

    # P.21 Summary
    slides.append(
        summary_slide(
            "Ch 05",
            "點擊底線檢核六大函式與模組化核心心法",
            [
                ("bg-mint", "函式裡只寫了 <code>print(x)</code> 沒有寫 <code>return</code>，呼叫端會拿到什麼？", "None"),
                ("bg-sky", "避免「可變預設參數」讓多次呼叫互相污染的標準寫法是？", "def f(item, bag=None): if bag is None: bag = []"),
                ("bg-indigo", "<code>*args</code> 與 <code>**kwargs</code> 分別會把多餘參數收集成哪兩種容器？", "*args 收集成 tuple；**kwargs 收集成 dict"),
                ("bg-amber", "Python 查找變數名稱的 LEGB 順序分別代表什麼？", "Local（區域）→ Enclosing（外層函式）→ Global（全域）→ Built-in（內建）"),
                ("bg-slate", "在函式參數列放一個單獨的 <code>*</code>（如 <code>def f(a, *, flag=False):</code>）有何作用？", "強制 * 後方的參數在呼叫時必須寫出關鍵字名稱"),
                ("bg-mint", "為什麼不可以把自己的練習檔取名叫 <code>random.py</code> 或 <code>json.py</code>？", "會發生模組遮蔽（Shadowing），import 時匯入到自己而非標準庫"),
            ],
            next_href="py06_problem_solving.html",
            next_label="下一章：Ch 06 綜合實戰 — 拆解並解決複雜問題 →",
        )
    )

    write_deck(
        Path("Python/Slide/py05_functions_modules.html"),
        "Ch 05：函式與模組化設計",
        "Ch 05：函式與模組化 — 把程式碼變成好用的積木",
        slides,
    )


if __name__ == "__main__":
    build()
