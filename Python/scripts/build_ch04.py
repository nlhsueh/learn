#!/usr/bin/env python3
"""Build Ch 04: Data Containers (List, Tuple, Dict, Set)."""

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
            "CH 04",
            "資料容器：List、Tuple、Dict 與 Set",
            "List · Slicing · Shallow/Deep Copy · Tuple Unpacking · Dict · Set · Comprehensions",
            "當資料從「一個數字」變成「一百筆訂單、一萬筆名單」時，選對收納工具就能讓程式又快又好懂！本章用生活化比喻帶你精通 Python 四大資料容器、避開拷貝連動地雷，並學會一眼判斷該用哪一種容器。",
        )
    )

    # P.02 Roadmap
    slides.append(
        roadmap_slide(
            "Ch 04",
            21,
            [
                ("bg-mint", "STAGE 1 · 清單與拷貝直覺（P.3–6）", "List 動態操作、排序與淺／深拷貝", "認識四大容器全家福，熟練 <code>list</code> 增刪切片、<code>sort()</code> vs <code>sorted()</code>，徹底搞懂參照別名與 <code>deepcopy()</code>。"),
                ("bg-sky", "STAGE 2 · 元組與字典實戰（P.7–9）", "Tuple 解包、Dict 快速查找與統計", "用不可變 <code>tuple</code> 保護座標與設定，掌握 <code>dict.get()</code>、<code>.items()</code> 與 <code>Counter</code> 一行做統計。"),
                ("bg-indigo", "STAGE 3 · 集合、巢狀與選型（P.10–14）", "Set 去重交集、表格資料與選型心法", "用 <code>set</code> 秒速去重與比對名單，操作最常見的 <code>list[dict]</code> 表格資料，建立容器選型決策樹與推導式技巧。"),
                ("bg-amber", "STAGE 4 · 踩雷劇本、Q&A 與測驗（P.15–21）", "兩大實戰劇場、深度辨析與 3 題追蹤", "咖啡店訂單連動驚魂記、十萬筆報到加速實錄、雜湊與可變性辨析、3 題預測輸出測驗與 6 張檢核卡。"),
            ],
            "學資料容器最大的秘訣不是死背方法名稱，而是記住每種容器的「個性」：有序嗎？能修改嗎？能重複嗎？查找快不快？",
        )
    )

    # P.03 Four Containers Overview (Prof)
    table_html = """<table class="py-table">
      <thead>
        <tr>
          <th style="width:18%;">容器</th>
          <th style="width:20%;">生活比喻</th>
          <th style="width:14%;">可修改</th>
          <th style="width:14%;">可重複</th>
          <th style="width:34%;">最擅長的任務</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong><code>list</code></strong><br><code>[1, 2]</code></td>
          <td>有編號的置物櫃</td>
          <td>✅ 可以</td>
          <td>✅ 可以</td>
          <td>依順序存放會增刪的資料（購物車、待辦清單）</td>
        </tr>
        <tr>
          <td><strong><code>tuple</code></strong><br><code>(1, 2)</code></td>
          <td>封口透明夾鏈袋</td>
          <td>❌ 不可</td>
          <td>✅ 可以</td>
          <td>固定不變的組合（座標、日期、RGB 顏色）</td>
        </tr>
        <tr>
          <td><strong><code>dict</code></strong><br><code>{"a": 1}</code></td>
          <td>電話簿／標籤櫃</td>
          <td>✅ 可以</td>
          <td>鍵不可重複</td>
          <td>用名稱（鍵）秒速查對應資料（價目表、設定檔）</td>
        </tr>
        <tr>
          <td><strong><code>set</code></strong><br><code>{1, 2}</code></td>
          <td>不重複簽到表</td>
          <td>✅ 可以</td>
          <td>❌ 自動去重</td>
          <td>去除重複、比對共同名單、超快檢查是否存在</td>
        </tr>
      </tbody>
    </table>
    <div class="panel bg-mint" style="padding:12px 15px;">
      <div style="font-weight:800;font-size:0.96rem;color:#0f766e;">📌 記住這句口訣</div>
      <div style="font-size:0.92rem;color:#334155;line-height:1.6;">要排隊找 <strong><code>list</code></strong>、要鎖死找 <strong><code>tuple</code></strong>、要查表找 <strong><code>dict</code></strong>、要去重找 <strong><code>set</code></strong>！</div>
    </div>"""
    slides.append(
        split_code_slide(
            tag="STAGE 1 · 容器全家福",
            tag_cls="tag-deep",
            title="為什麼需要資料容器？四大家族全景比較",
            bg="bg-indigo",
            sfx="4 CONTAINERS",
            role="prof",
            bubble_html="想像你開了一間飲料店，如果每杯客人的訂單都要取一個新變數 <code>order1</code>、<code>order2</code>…寫到第一百杯一定崩潰！<strong>資料容器</strong>就是幫你把一整批資料收進同一個盒子裡管理；Python 內建四種最常用的容器，各有專長。",
            kp_title="選擇容器的三個關鍵問題：",
            kp_items=[
                "<strong>需要順序嗎？</strong><code>list</code> 與 <code>tuple</code> 都有編號索引（0, 1, 2…）。",
                "<strong>需要防呆鎖死嗎？</strong>資料不該被意外改動時，選不可變的 <code>tuple</code>。",
                "<strong>需要快速查詢或去重嗎？</strong>找 <code>dict</code>（鍵查值）或 <code>set</code>（判斷在不在）效率最高。",
            ],
            right_html=table_html,
            tip="從 Python 3.7 起，<code>dict</code> 也會保留你新增鍵值的順序，但查資料時依然是用「鍵（key）」而不是位置編號！",
        )
    )

    # P.04 List basics (Prof)
    r4 = render_runner(
        "shopping_list.py",
        """cart = ['鮮奶', '雞蛋', '吐司']
cart.append('優格')         # 加在最後面
cart.insert(1, '蘋果')      # 插在第 1 格（從 0 開始算）
print('目前清單：', cart)
print('最後一項：', cart[-1], '| 前兩項：', cart[:2])
taken = cart.pop()          # 拿走並回傳最後一項
cart.remove('雞蛋')         # 依名稱刪除第一個符合項
print('拿走了：', taken, '| 剩下：', cart)""",
        [
            {"line": 1, "vars": ["cart=['鮮奶','雞蛋','吐司']"], "note": "用中括號 [] 建立初始清單，編號分別是 0, 1, 2"},
            {"line": 2, "vars": ["cart 新增 '優格'"], "note": "append() 把新項目加到清單尾端，速度最快"},
            {"line": 3, "vars": ["index 1 插入 '蘋果'"], "note": "insert(1, ...) 插隊進第 1 格，後面元素自動往右移"},
            {"line": 5, "vars": ["cart[-1]='優格'", "cart[:2]=['鮮奶','蘋果']"], "note": "負索引 -1 永遠指向最後一項；切片 [:2] 取索引 0 和 1"},
            {"line": 6, "vars": ["taken='優格'"], "note": "pop() 會把最後一項拿出來並交給你，清單同時縮短"},
            {"line": 7, "vars": ["移除 '雞蛋'"], "note": "remove() 依內容刪除（若找不到會報 ValueError）"},
        ],
        [
            "<strong><code>append</code> vs <code>extend</code></strong>：<code>append(['茶', '糖'])</code> 會把整個小清單當成「單一元素」塞進去；若想把另一個清單的元素逐一接上，請用 <code>extend(['茶', '糖'])</code>！",
            "<strong><code>pop()</code> vs <code>remove()</code></strong>：<code>pop(索引)</code> 依位置拿走且會回傳該元素（不填索引預設拿最後一個）；<code>remove(值)</code> 依內容刪除且不回傳值。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 1 · List 基礎",
            tag_cls="tag-code",
            title="list 清單基礎：索引、負索引、切片與動態增刪",
            bg="bg-mint",
            sfx="LIST OPS",
            role="prof",
            bubble_html="<code>list</code> 是 Python 使用率最高的萬用清單！你可以把它想成一排可以隨時加掛新格子的購物籃：用中括號 <code>[]</code> 建立，編號一樣從 <code>0</code> 開始，而且支援用 <code>-1</code> 直接拿最後一項，超方便！",
            kp_title="日常最常用的五大 List 操作：",
            kp_items=[
                "<strong>尾端加入</strong>：<code>cart.append(x)</code>，最常用也最省力。",
                "<strong>指定插隊</strong>：<code>cart.insert(idx, x)</code>，把項目插在指定位置。",
                "<strong>拿走項目</strong>：<code>cart.pop()</code> 依位置拿出；<code>cart.remove(x)</code> 依名字刪掉。",
            ],
            right_html=r4,
            tip="切片 <code>cart[:2]</code> 永遠會產生一份「新清單」，不會改動原本的 <code>cart</code>；這點跟字串切片完全一致！",
        )
    )

    # P.05 List sorting (TA)
    r5 = render_runner(
        "sort_products.py",
        """prices = [120, 45, 300, 80]
# 1. sorted() 回傳新清單，原清單不動！
cheap_first = sorted(prices)
print('原清單：', prices)
print('由小到大：', cheap_first)

# 2. 進階：依自訂規則（key）排序商品
items = [('珍珠奶茶', 65), ('美式咖啡', 50), ('抹茶拿鐵', 85)]
by_price = sorted(items, key=lambda x: x[1], reverse=True)
print('由貴到便宜：', by_price)""",
        [
            {"line": 1, "vars": ["prices=[120, 45, 300, 80]"], "note": "建立價格清單"},
            {"line": 3, "vars": ["cheap_first=[45, 80, 120, 300]"], "note": "sorted() 會回傳排好的新清單，原本的 prices 保持不變"},
            {"line": 8, "vars": ["items=3筆飲料元組"], "note": "每筆資料是 (品名, 價格)"},
            {"line": 9, "vars": ["key=lambda x: x[1]", "reverse=True"], "note": "告訴 Python 拿每筆的第 1 格（價格）來比大小，並由大到小排"},
        ],
        [
            "<strong>新手最常踩的 <code>None</code> 地雷</strong>：寫 <code>a = prices.sort()</code> 時，<code>a</code> 會變成 <code>None</code>！因為 <code>.sort()</code> 是直接「原地改動」原本清單，不回傳任何東西。",
            "<strong><code>key=</code> 參數超好用</strong>：不管是依字數 <code>key=len</code>、依價格 <code>key=lambda x: x[1]</code>，只要告訴 Python「要用什麼基準比大小」，它就會穩穩幫你排好。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 1 · 排序避雷",
            tag_cls="tag-code",
            title="list 排序與進階技巧：sort() vs sorted() 與 key 規則",
            bg="bg-sky",
            sfx="SORT KEY",
            role="ta",
            bubble_html="大家寫程式時超常把 <code>.sort()</code> 跟 <code>sorted()</code> 搞混！最常見的災難就是寫成 <code>new_list = data.sort()</code>，結果印出來竟然是 <code>None</code>！記住：想保留原資料就用 <strong><code>sorted()</code></strong>，想直接改原清單才用 <strong><code>.sort()</code></strong>。",
            kp_title="排序兩大心法：",
            kp_items=[
                "<strong><code>sorted(data)</code></strong>：回傳「排好的新清單」，原清單不受影響，最安全。",
                "<strong><code>data.sort()</code></strong>：原地把 <code>data</code> 排好，回傳值是 <code>None</code>（千萬別賦值！）。",
                "<strong><code>key=</code> 客製化排序</strong>：加上 <code>reverse=True</code> 由大到小，配 <code>key=</code> 可依任意欄位排序。",
            ],
            right_html=r5,
            tip="Python 內建的排序演算法（Timsort）是「穩定排序」，意思是當兩個商品價格相同時，它們原本的先後順序會被完整保留。",
        )
    )

    # P.06 Shallow vs Deep Copy (Prof)
    r6 = render_runner(
        "copy_trap.py",
        """import copy

team_a = ['小美', ['咖啡', '蛋糕']]
alias = team_a                  # 1. 別名：同一張清單！
shallow = team_a.copy()         # 2. 淺拷貝：外層分開，內層共用！
deep = copy.deepcopy(team_a)    # 3. 深拷貝：裡外完全獨立！

team_a[0] = '阿明'              # 改外層元素
team_a[1].append('餅乾')        # 改內層小清單！

print('alias  :', alias)
print('shallow:', shallow)
print('deep   :', deep)""",
        [
            {"line": 3, "vars": ["team_a 含內層 list"], "note": "外層有名字 '小美'，裡面還包了一個下午茶清單"},
            {"line": 4, "vars": ["alias 與 team_a 同物件"], "note": "直接 = 只是多貼一張標籤，改哪邊都會連動"},
            {"line": 5, "vars": ["shallow 外層獨立, 內層共享"], "note": ".copy() 只複製最外層，裡面的 ['咖啡','蛋糕'] 還是共用同一個"},
            {"line": 6, "vars": ["deep 完全獨立"], "note": "deepcopy() 會一層一層全部複製成全新物件"},
            {"line": 8, "vars": ["改外層 [0]='阿明'"], "note": "shallow 與 deep 外層都不受影響，但 alias 變了"},
            {"line": 9, "vars": ["內層加入 '餅乾'"], "note": "震撼點：shallow 裡面的餐點也多出了 '餅乾'！只有 deep 毫髮無傷"},
        ],
        [
            "<strong>一層清單用 <code>.copy()</code> 就夠</strong>：如果清單裡面只有數字或字串（如 <code>[10, 20, 30]</code>），用 <code>a.copy()</code> 或 <code>a[:]</code> 就完全安全。",
            "<strong>巢狀清單（清單包清單、清單包字典）請用 <code>copy.deepcopy()</code></strong>：只要內層還有可變容器，淺拷貝仍會共享內層參照！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 1 · 拷貝核心",
            tag_cls="tag-deep",
            title="list 拷貝大坑：參照別名、淺拷貝（Shallow）與深拷貝（Deep）",
            bg="bg-amber",
            sfx="DEEP COPY",
            role="prof",
            bubble_html="還記得 Ch 02 說的「變數是貼標籤」嗎？當你寫 <code>b = a</code>，你並沒有複製清單，只是在同一個箱子上貼了兩張名字！更微妙的是：如果箱子裡還裝著小盒子（巢狀清單），普通的 <code>.copy()</code> 只會換新外箱，裡面的小盒子還是共用的喔！",
            kp_title="三種複製層級一次看懂：",
            kp_items=[
                "<strong>直接賦值 <code>b = a</code></strong>：同一物件，改外層、改內層都會互相影響。",
                "<strong>淺拷貝 <code>a.copy()</code></strong>：外層獨立，但內層的小清單／字典依然共享。",
                "<strong>深拷貝 <code>copy.deepcopy(a)</code></strong>：裡外徹底複製，互不干擾。",
            ],
            right_html=r6,
            tip="也千萬別用 <code>grid = [[0] * 3] * 3</code> 來建二維表格！這會讓三列指向同一個小清單，改第一格整欄全變；請改用 <code>[[0] * 3 for _ in range(3)]</code>。",
        )
    )

    # P.07 Tuple & Unpacking (TA)
    r7 = render_runner(
        "tuple_unpack.py",
        """# 1. 不可變元組：適合放不該被誤改的固定組合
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
print(type(not_tuple).__name__, 'vs', type(real_tuple).__name__)""",
        [
            {"line": 2, "vars": ["taipei=(25.033, 121.5654)"], "note": "用小括號建立元組，之後無法 append 或修改內容"},
            {"line": 3, "vars": ["lat=25.033", "lng=121.5654"], "note": "一口氣把元組裡的值拆給對應變數，程式瞬間好讀"},
            {"line": 8, "vars": ["highest=98", "middle=[88,85,79]", "lowest=62"], "note": "星號 *middle 會自動把中間剩餘元素收集成一個 list"},
            {"line": 12, "vars": ["not_tuple=42 (int)", "real_tuple=(42,) (tuple)"], "note": "只有一個元素時，(42) 只是數學括號，必須寫 (42,) 才是 tuple！"},
        ],
        [
            "<strong>為什麼要故意用「不能改」的 <code>tuple</code>？</strong>第一能防呆（避免程式某處不小心改壞座標或設定），第二比 <code>list</code> 更省記憶體，第三可以當作字典的鍵（Key）！",
            "<strong>星號解包 <code>*</code></strong> 不只適用 <code>tuple</code>，對任何 <code>list</code> 都能用，例如 <code>header, *rows = csv_lines</code> 一行切開表頭與資料列！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 2 · 元組與解包",
            tag_cls="tag-code",
            title="tuple 不可變元組與超優雅的解包（Unpacking）",
            bg="bg-sky",
            sfx="UNPACK!",
            role="ta",
            bubble_html="很多同學問：「既然 <code>list</code> 什麼都能改，幹嘛還需要不能改的 <code>tuple</code>？」想像一下裝重要證件的「密封夾鏈袋」——放進去就鎖死不能亂改，不但能防止自己手誤改壞座標或設定，搭配<strong>解包（Unpacking）</strong>寫起來更是優雅到不行！",
            kp_title="Tuple 三大超實用場合：",
            kp_items=[
                "<strong>防呆固定資料</strong>：經緯度、RGB 色碼 <code>(255, 128, 0)</code>、資料庫一筆唯讀紀錄。",
                "<strong>優雅解包</strong>：<code>first, *rest = data</code> 一行拆開資料，不必寫一堆 <code>[0]</code>、<code>[1]</code>。",
                "<strong>單元素逗號陷阱</strong>：只有一項時一定要寫 <code>(42,)</code>，漏掉逗號會變成普通數字！",
            ],
            right_html=r7,
            tip="在 Python 裡，函式一次回傳多個值（例如 <code>return total, count</code>）其實就是偷偷幫你打包成一個 <code>tuple</code>！",
        )
    )

    # P.08 Dict basics (Prof)
    r8 = render_runner(
        "menu_dict.py",
        """menu = {'美式': 55, '拿鐵': 75, '紅茶': 40}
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
print('合併後品項數：', len(full_menu))""",
        [
            {"line": 1, "vars": ["menu 含 3 項飲品"], "note": "用大括號 {鍵: 值} 建立字典，鍵必須唯一"},
            {"line": 2, "vars": ["新增 '烏龍': 45"], "note": "鍵不存在就新增，鍵已存在就更新值"},
            {"line": 6, "vars": ["menu.get('抹茶', '尚未販售')"], "note": "如果直接寫 menu['抹茶'] 會炸出 KeyError；改用 .get() 安全又優雅"},
            {"line": 10, "vars": ["drink, price 依序解包"], "note": ".items() 每次吐出一組 (鍵, 值)，搭配 for 迴圈最乾淨"},
            {"line": 15, "vars": ["full_menu 共 5 項"], "note": "用 | 運算子產生合併後的新字典，不會改壞原本的 menu"},
        ],
        [
            "<strong>永遠優先考慮 <code>d.get(key, default)</code></strong>：當你不確定某個鍵存不存在（例如使用者表單、API 回傳資料），用 <code>.get()</code> 可以省去繁瑣的 <code>if key in d:</code> 判斷。",
            "<strong>字典查找極快</strong>：不管字典裡有 10 筆還是 100 萬筆資料，用鍵找值幾乎都是瞬間完成（平均 <code>O(1)</code>），就像直接翻到電話簿對應索引頁一樣。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 2 · 字典核心",
            tag_cls="tag-code",
            title="dict 字典：鍵值對（Key-Value）與防當機查詢",
            bg="bg-mint",
            sfx="KEY : VALUE",
            role="prof",
            bubble_html="<code>list</code> 要靠位置編號（0、1、2）找資料，但現實生活中我們更常「靠名字找資料」——例如查商品價格、查會員點數、查字詞翻譯！這時候 <strong><code>dict</code>（字典）</strong>就是主角：幫每筆資料貼上專屬標籤（Key），一查就秒出結果。",
            kp_title="字典防雷與常用三寶：",
            kp_items=[
                "<strong>安全查詢 <code>.get(k, 預設值)</code></strong>：鍵不存在時回傳預設值，不會拋出 <code>KeyError</code> 當機。",
                "<strong>完整走訪 <code>.items()</code></strong>：同時拿到鍵與值，搭配 <code>for k, v in d.items():</code> 最清爽。",
                "<strong>現代合併 <code>d1 | d2</code></strong>：Python 3.9+ 支援用 <code>|</code> 合併成新字典，重複鍵以後者為準。",
            ],
            right_html=r8,
            tip="字典的「鍵（Key）」必須是不可變型態（例如字串、數字、元組）；而「值（Value）」沒有限制，可以是清單、甚至另一個字典！",
        )
    )

    # P.09 Dict counting & grouping (TA)
    r9 = render_runner(
        "vote_stats.py",
        """from collections import Counter, defaultdict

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
print('分類明細：', dict(by_cat))""",
        [
            {"line": 3, "vars": ["votes 共 6 票"], "note": "模擬社團午餐投票原始名單"},
            {"line": 6, "vars": ["tally={'拉麵':3,'咖哩':2,'壽司':1}"], "note": "Counter 自動幫你數好每一項出現幾次，不必手寫 if/else"},
            {"line": 8, "vars": ["most_common(2)"], "note": "直接取出票數最高的前 2 名，做排行榜神器！"},
            {"line": 12, "vars": ["by_cat=defaultdict(list)"], "note": "遇到新分類時自動幫你建立空清單 []，直接 append 不怕 KeyError"},
            {"line": 15, "vars": ["餐飲:[120, 85]..."], "note": "印出按分類整理好的開銷明細"},
        ],
        [
            "<strong>內建標準庫 <code>collections</code> 是你的好朋友</strong>：很多初學者會寫 6 行 <code>if k in d: d[k] += 1 else: d[k] = 1</code>，其實用 <code>Counter(votes)</code> 一行就乾淨搞定！",
            "<strong>不想匯入模組也能寫</strong>：用普通字典的 <code>d[k] = d.get(k, 0) + 1</code> 或 <code>by_cat.setdefault(cat, []).append(cost)</code> 一樣很簡潔。",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 2 · 統計神器",
            tag_cls="tag-code",
            title="字典實戰統計術：Counter 排行榜與 defaultdict 分組",
            bg="bg-indigo",
            sfx="COUNTER!",
            role="ta",
            bubble_html="做資料整理最常寫兩種程式：一是「數每個項目出現幾次」（投票、詞頻），二是「把資料依分類歸檔」（記帳分類、名單分組）。Python 標準庫內建的 <strong><code>Counter</code></strong> 和 <strong><code>defaultdict</code></strong> 可以幫你省下一大半煩人的 <code>if/else</code>！",
            kp_title="兩大資料整理神技：",
            kp_items=[
                "<strong>計數排行榜</strong>：<code>Counter(data).most_common(3)</code> 一行算出前三名。",
                "<strong>自動歸檔分組</strong>：<code>defaultdict(list)</code> 遇到沒看過的新分類會自動開空清單。",
                "<strong>原生替代技</strong>：普通字典也能用 <code>d[k] = d.get(k, 0) + 1</code> 累加次數。",
            ],
            right_html=r9,
            tip="<code>Counter</code> 甚至支援加減運算！例如 <code>Counter(這週銷售) + Counter(上週銷售)</code> 會自動把同商品數量加總起來。",
        )
    )

    # P.10 Set basics (Prof)
    r10 = render_runner(
        "event_set.py",
        """day1_raw = ['小美', '阿明', '小美', '宇軒', '雅婷']
day1 = set(day1_raw)               # 自動去除重複！
day2 = {'宇軒', '雅婷', '志豪', '佩珊'}

print('第一天不重複人數：', len(day1))
print('兩天都有來（交集 &）：', sorted(day1 & day2))
print('只來第一天（差集 -）：', sorted(day1 - day2))
print('兩天總名單（聯集 |）：', sorted(day1 | day2))
print('阿明有參加嗎？', '阿明' in day1)""",
        [
            {"line": 2, "vars": ["day1 剩 4 人"], "note": "把清單轉成 set，重複報名的 '小美' 瞬間只留一筆"},
            {"line": 6, "vars": ["day1 & day2 -> ['宇軒','雅婷']"], "note": "& 交集：找出兩邊同時存在的人"},
            {"line": 7, "vars": ["day1 - day2 -> ['小美','阿明']"], "note": "- 差集：在左邊有、但右邊沒有的人"},
            {"line": 8, "vars": ["day1 | day2 -> 6 人"], "note": "| 聯集：兩天名單合併並自動去重"},
            {"line": 9, "vars": ["'阿明' in day1 -> True"], "note": "set 內部採用雜湊索引，判斷成員存在與否幾乎零延遲！"},
        ],
        [
            "<strong>空集合一定要寫 <code>set()</code></strong>：寫成 <code>{}</code> 會建立一個「空字典 <code>dict</code>」而不是集合！這是 Python 裡最經典的小陷阱之一。",
            "<strong>為什麼 <code>x in set</code> 比 <code>x in list</code> 快這麼多？</strong><code>list</code> 像從第一頁翻到最後一頁逐一比對；<code>set</code> 像直接看書末索引直接跳到該頁，資料量上萬筆時差距可達數千倍！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 3 · 集合運算",
            tag_cls="tag-deep",
            title="set 集合：自動去重、交聯差集與極速查詢",
            bg="bg-sky",
            sfx="SET MATH",
            role="prof",
            bubble_html="當你拿到兩份活動報名表，想知道「總共有幾位不重複的人」、「誰兩場都參加了」、「誰報名了第一場卻沒來第二場」——用迴圈慢慢比對太累了！交給 <strong><code>set</code>（集合）</strong>，一個符號 <code>&</code>、<code>|</code>、<code>-</code> 就優雅解完。",
            kp_title="Set 四大超能力：",
            kp_items=[
                "<strong>一秒去重</strong>：<code>set(raw_list)</code> 直接濾掉重複資料。",
                "<strong>集合運算</strong>：<code>&</code> 交集（都有）、<code>|</code> 聯集（全部）、<code>-</code> 差集（左有右無）、<code>^</code> 對稱差（只來一場）。",
                "<strong>極速 <code>in</code> 查找</strong>：檢查黑名單、敏感詞、已處理 ID 時，務必用 <code>set</code> 取代 <code>list</code>！",
            ],
            right_html=r10,
            tip="因為 <code>set</code> 沒有固定順序，如果你需要「去重又保留原本出現順序」，可以用 <code>list(dict.fromkeys(raw_list))</code> 這招小密技！",
        )
    )

    # P.11 Scenario 1: Cafe Order Bug (Prof)
    slides.append(
        scenario_slide(
            "咖啡店點餐系統驚魂記：改了 A 桌訂單，B 桌竟然跟著換成去冰！",
            [
                ("bg-amber", "BUG ALERT!", "student", "", "救命啊！我寫了一個點餐系統，先做了一份預設範本 <code>base = ['拿鐵', ['正常冰', '半糖']]</code>，再用 <code>table_b = base.copy()</code> 複製給 B 桌，結果 A 桌改成去冰，B 桌也變去冰了！"),
                ("bg-indigo", "SHALLOW!", "ta", "", "抓到兇手了！<code>base[1]</code> 是一個<strong>內層小清單</strong>。<code>base.copy()</code> 是「淺拷貝」，外層雖然分開了，但 A 桌跟 B 桌的客製化選項還是共用同一個小清單！"),
                ("bg-sky", "WAIT A SEC", "student", "", "難怪我之前用 <code>orders = [base] * 3</code> 更慘，連品名改一個全部三桌都跟著改……那要怎麼複製才不會互相污染？"),
                ("bg-mint", "DEEPCOPY!", "prof", "", "兩個做法：複製已有巢狀範本時用 <strong><code>copy.deepcopy(base)</code></strong>；若是初始化多份空清單，用推導式 <strong><code>[[] for _ in range(3)]</code></strong>，每次都生出獨立的新盒子！"),
            ],
            "只要看到「修改一筆資料，其他筆莫名其妙跟著變」，99% 都是共享參照（Aliasing）或淺拷貝惹的禍！",
        )
    )

    # P.12 Nested Data: List of Dicts (TA)
    r12 = render_runner(
        "orders_table.py",
        """orders = [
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
print('最高金額訂單：', top_order['id'], top_order['item'])""",
        [
            {"line": 1, "vars": ["orders=list of 3 dicts"], "note": "每一列是一個 dict（代表一筆訂單），整張表就是一個 list"},
            {"line": 8, "vars": ["revenue=390"], "note": "搭配 sum() 與生成器表達式，一行算出總營收"},
            {"line": 12, "vars": ["latte_ids=[101, 103]"], "note": "用列表推導式快速過濾出特定商品"},
            {"line": 16, "vars": ["top_order=id 102 (165元)"], "note": "max() 也能傳入 key=lambda，直接找到總價最高的那一筆！"},
        ],
        [
            "<strong><code>list[dict]</code> 是真實世界最常見的資料形狀</strong>：無論你讀 CSV 試算表、抓網站 JSON API、還是整理問卷資料，幾乎都會長成「一個清單包著許多字典」。",
            "<strong>善用 <code>sum()</code> / <code>max()</code> / <code>sorted()</code> 搭配 <code>key=</code></strong>，你就能像在操作輕量版 Excel 一樣輕鬆做篩選、排序與統計！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 3 · 表格資料實戰",
            tag_cls="tag-code",
            title="巢狀資料實戰：List of Dicts（最常見的表格與 JSON 格式）",
            bg="bg-mint",
            sfx="JSON TABLE",
            role="ta",
            bubble_html="學完四種容器後，實務上最常把 <strong><code>list</code> 和 <code>dict</code> 合體</strong>！把每一筆訂單做成一個字典（有欄位名），再把全部訂單收進清單，就變成一張超好操作的資料表——篩選、加總、找最高分都能幾行搞定！",
            kp_title="操作表格資料的三個黃金招式：",
            kp_items=[
                "<strong>彙總計算</strong>：<code>sum(row['qty'] * row['price'] for row in orders)</code>。",
                "<strong>條件篩選</strong>：<code>[row for row in orders if row['price'] >= 60]</code>。",
                "<strong>極值與排行</strong>：<code>max(orders, key=lambda r: r['price'])</code>。",
            ],
            right_html=r12,
            tip="後面讀 CSV 檔用 <code>csv.DictReader</code> 或讀 JSON 檔用 <code>json.load()</code> 時，拿到的資料結構就是這種 <code>list[dict]</code>！",
        )
    )

    # P.13 Decision Tree (Prof)
    decision_html = """<table class="py-table">
      <thead>
        <tr>
          <th style="width:36%;">你遇到的實務需求</th>
          <th style="width:20%;">最佳容器</th>
          <th style="width:44%;">為什麼選它？</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>紀錄有先後順序、會增減的待辦事項</td>
          <td><strong><code>list</code></strong></td>
          <td>支援索引切片、排序與彈性增刪</td>
        </tr>
        <tr>
          <td>回傳座標、日期或當字典的複合鍵</td>
          <td><strong><code>tuple</code></strong></td>
          <td>不可變能防呆，且可雜湊（Hashable）</td>
        </tr>
        <tr>
          <td>依商品編號查庫存、依帳號查設定</td>
          <td><strong><code>dict</code></strong></td>
          <td>鍵查值瞬間完成，語意一目了然</td>
        </tr>
        <tr>
          <td>過濾重複 Email、快速檢查是否在白名單</td>
          <td><strong><code>set</code></strong></td>
          <td>自動去重、交聯差集與極速 <code>in</code> 查找</td>
        </tr>
        <tr>
          <td>統計詞頻、投票排行榜</td>
          <td><strong><code>Counter</code></strong></td>
          <td>專為計數設計，內建 <code>most_common()</code></td>
        </tr>
      </tbody>
    </table>
    <div class="panel bg-amber" style="padding:12px 15px;">
      <div style="font-weight:800;font-size:0.96rem;color:#b45309;">⚡ 效能直覺小提醒</div>
      <div style="font-size:0.92rem;color:#334155;line-height:1.6;">在 10 萬筆資料裡找一個名字：<code>list</code> 平均要檢查 <strong>50,000 次</strong>，而 <code>set</code> 或 <code>dict</code> 只需要 <strong>1 次</strong>！選對容器就是最划算的程式加速術。</div>
    </div>"""
    slides.append(
        split_code_slide(
            tag="STAGE 3 · 容器選型",
            tag_cls="tag-deep",
            title="容器選型決策樹：什麼情境該用哪一種容器？",
            bg="bg-indigo",
            sfx="PICK RIGHT",
            role="prof",
            bubble_html="很多初學者學完四種容器後，寫程式還是「萬事都用 <code>list</code>」。其實只要動手前多想三秒鐘：<strong>「我這批資料最常做什麼操作？」</strong>選對容器，程式不但縮短一半，速度還能快上百倍！",
            kp_title="寫程式前的三秒健檢：",
            kp_items=[
                "<strong>會一直問「這東西在不在裡面」嗎？</strong>→ 立刻把清單轉成 <code>set</code>。",
                "<strong>需要「用名稱查對應數值」嗎？</strong>→ 用 <code>dict</code>，別建兩條平行 <code>list</code>！",
                "<strong>這組資料不該被中途修改嗎？</strong>→ 裝進 <code>tuple</code> 鎖起來。",
            ],
            right_html=decision_html,
            tip="避免維護兩條「平行清單」（例如 <code>names = [...]</code> 配 <code>scores = [...]</code>），只要少刪一格就會整個錯位；請用 <code>dict</code> 或 <code>list[dict]</code> 把相關欄位綁在一起！",
        )
    )

    # P.14 Comprehensions (Prof)
    r14 = render_runner(
        "comprehensions.py",
        """raw_tags = ['  Python ', 'AI', 'python', ' Data ', 'ai']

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
print('反查表：', city_to_code)""",
        [
            {"line": 4, "vars": ["clean_tags={'python','ai','data'}"], "note": "大括號只有單一值就是 Set 推導式：清洗加去重一次到位"},
            {"line": 9, "vars": ["sale={'拿鐵':72,'司康':54}"], "note": "大括號有 k: v 就是 Dict 推導式，尾端還能加 if 條件篩選"},
            {"line": 14, "vars": ["city_to_code={'台北':'TPE',...}"], "note": "當值也唯一時，一行就能把查表方向反轉過來"},
        ],
        [
            "<strong>三種推導式長相比較</strong>：<code>[x for x in ...]</code> 產出 <code>list</code>、<code>{x for x in ...}</code> 產出 <code>set</code>、<code>{k: v for k, v in ...}</code> 產出 <code>dict</code>。",
            "<strong>可讀性優先原則</strong>：如果一行推導式塞了超過兩層迴圈或複雜條件，讀起來像天書，請大方拆回一般 <code>for</code> 迴圈——好讀比炫技更重要！",
        ],
    )
    slides.append(
        split_code_slide(
            tag="STAGE 3 · 推導式實戰",
            tag_cls="tag-code",
            title="推導式進階：一行打造乾淨的 List / Dict / Set",
            bg="bg-mint",
            sfx="ONE-LINER",
            role="prof",
            bubble_html="在 Ch 03 我們見過列表推導式，其實 <code>dict</code> 和 <code>set</code> 也有專屬的推導式寫法！清洗文字標籤、批次打折、建立反查表，原本要寫五六行的迴圈，現在一行就能把「轉換＋過濾」表達得清清楚楚。",
            kp_title="推導式三大高頻用途：",
            kp_items=[
                "<strong>集合清洗去重</strong>：<code>{s.strip().lower() for s in raw}</code>。",
                "<strong>字典篩選轉換</strong>：<code>{k: v * 0.9 for k, v in menu.items() if v >= 50}</code>。",
                "<strong>建立反查字典</strong>：<code>{v: k for k, v in mapping.items()}</code>。",
            ],
            right_html=r14,
            tip="記得：推導式是用來「建立新容器」的！千萬不要為了執行 <code>print()</code> 等副作用而寫推導式。",
        )
    )

    # P.15 Scenario 2: Slow Check-in (Prof)
    slides.append(
        scenario_slide(
            "活動報到系統大卡頓：十萬筆名單比對竟然跑了半分鐘！",
            [
                ("bg-amber", "SO SLOW...", "student", "", "老師，我寫了一個檢查 VIP 報到的程式：<code>for user in checkins: if user in vip_list:</code>，測試 100 筆秒過，結果正式匯入 10 萬筆資料竟然卡住半分鐘！"),
                ("bg-indigo", "LIST TRAP!", "ta", "", "因為 <code>vip_list</code> 是清單！每來一位報到者，Python 都要把 VIP 清單從頭翻到尾比對一次；10 萬人 × 10 萬筆 VIP，總共做了快 <strong>100 億次</strong>比較！"),
                ("bg-sky", "CONVERT IT", "student", "", "天啊！難怪風扇狂轉……那我只要在迴圈外面多加一行 <code>vip_set = set(vip_list)</code> 就好了嗎？"),
                ("bg-mint", "0.01 SEC!", "prof", "", "完全正確！轉成 <code>set</code> 後，每次 <code>user in vip_set</code> 都是直接透過雜湊索引定位，半分鐘瞬間縮短成 <strong>0.01 秒</strong>——這就是選對資料容器的威力！"),
            ],
            "只要看到「迴圈裡面寫 <code>if x in big_list:</code>」，腦中就要亮起黃燈：立刻思考能不能先把 <code>big_list</code> 轉成 <code>set</code>！",
        )
    )

    # P.16 QA 1
    slides.append(
        qa_slide(
            "深度觀念辨析 ①：為什麼 list 不能當字典的鍵？空集合為什麼不能寫 {}？",
            [
                ("把 <code>list</code> 當成 <code>dict</code> 的鍵（或塞進 <code>set</code>）時，為什麼會跳出 <code>TypeError: unhashable type: 'list'</code>？",
                 "因為 <code>dict</code> 和 <code>set</code> 靠「雜湊值（Hash，就像固定不變的指紋）」決定資料要放進哪一格！如果鍵是可變的 <code>list</code>，放進去後內容改了、指紋就對不上，系統會再也找不到它。解法：改用不可變的 <strong><code>tuple</code></strong>（例如用 <code>(25.0, 121.5)</code> 當座標鍵）！"),
                ("我想建立一個空集合，寫 <code>s = {}</code> 為什麼跑 <code>s.add(1)</code> 會報錯？",
                 "因為 Python 歷史上把空大括號 <code>{}</code> 保留給了更常用的<strong>空字典 <code>dict</code></strong>！所以建立空集合一定要寫 <strong><code>s = set()</code></strong>，有初始元素時才可以用 <code>{1, 2, 3}</code>。"),
                ("那 <code>tuple</code> 裡面如果包了一個 <code>list</code>，例如 <code>([1, 2], 3)</code>，它能當字典的鍵嗎？",
                 "不行喔！一個元組必須「裡面每一層元素都不可變」，才能擁有穩定的雜湊指紋。只要裡面混進可變的 <code>list</code>，一樣會報 <code>unhashable type</code>。"),
            ],
            "簡單記法：不可變（<code>int</code>、<code>str</code>、<code>tuple</code>）就能當鍵、能進集合；可變（<code>list</code>、<code>dict</code>、<code>set</code>）就不行！",
        )
    )

    # P.17 QA 2
    slides.append(
        qa_slide(
            "深度觀念辨析 ②：append vs extend、in 查字典到底在查什麼？",
            [
                ("對清單做 <code>a.append([3, 4])</code> 跟 <code>a.extend([3, 4])</code> 差在哪？",
                 "假設 <code>a = [1, 2]</code>：<code>a.append([3, 4])</code> 會把整個小清單當成一格塞進去，變成 <code>[1, 2, [3, 4]]</code>（長度變 3）；而 <code>a.extend([3, 4])</code> 是把裡面的元素逐一接在後面，變成 <code>[1, 2, 3, 4]</code>（長度變 4）！"),
                ("對字典寫 <code>'台北' in code_to_city</code> 時，Python 是在查鍵（Key）還是查值（Value）？",
                 "永遠是查<strong>鍵（Key）</strong>！如果你真的要檢查某個值存不存在，要明確寫 <code>'台北' in code_to_city.values()</code>（注意查值會逐一掃描，速度比查鍵慢）。"),
                ("刪除字典裡的某個鍵，用 <code>del d[k]</code> 跟 <code>d.pop(k, None)</code> 哪個比較安全？",
                 "<code>del d[k]</code> 如果鍵不存在會直接噴 <code>KeyError</code> 當機；<code>d.pop(k, None)</code> 不但能順便拿回被刪掉的值，鍵不存在時也只會安靜回傳 <code>None</code>，在實務上安全得多！"),
            ],
            "不確定某個容器方法會「改動原物件」還是「回傳新物件」時，直接在 Colab 或終端機印出來測兩行，是最快的確認方式。",
        )
    )

    # P.18 Quiz 1
    slides.append(
        quiz_slide(
            "預測輸出測驗 ①：清單參照與淺拷貝追蹤",
            """a = [1, [2, 3]]
b = a.copy()
a[0] = 99
a[1].append(4)
print(b)""",
            "請問執行左側程式碼後，<code>b</code> 會印出什麼結果？",
            [
                ("A", "[1, [2, 3]]"),
                ("B", "[99, [2, 3, 4]]"),
                ("C", "[1, [2, 3, 4]]"),
                ("D", "[99, [2, 3]]"),
            ],
            "C",
            "b = a.copy() 是淺拷貝：外層獨立，所以改 a[0] = 99 不影響 b[0]（仍是 1）；但內層小清單 [2, 3] 是共享的，所以 a[1].append(4) 會讓 b[1] 也變成 [2, 3, 4]！答案是 [1, [2, 3, 4]]。",
            "先在腦中畫出外層箱子與內層小盒子的箭頭，淺拷貝陷阱再也騙不到你！",
        )
    )

    # P.19 Quiz 2
    slides.append(
        quiz_slide(
            "預測輸出測驗 ②：字典 .get() 與集合差集",
            """stock = {'蘋果': 5, '香蕉': 0}
x = stock.get('香蕉', 10)
y = stock.get('芒果', 10)
s = {1, 2, 3} - {2, 3, 4}
print(x, y, s)""",
            "請追蹤 <code>.get()</code> 在值為 <code>0</code> 時的行為，以及集合差集結果：",
            [
                ("A", "10 10 {1}"),
                ("B", "0 10 {1}"),
                ("C", "0 10 {1, 4}"),
                ("D", "0 None {1}"),
            ],
            "B",
            "'香蕉' 這個鍵確實存在於 stock 中（只是值為 0），所以 .get('香蕉', 10) 會回傳 0；'芒果' 不存在才回傳預設值 10；差集 {1, 2, 3} - {2, 3, 4} 留下左邊獨有的 {1}！",
            "記住：.get() 只在「鍵完全不存在」時才會啟用預設值，值為 0 或空字串時都不會被蓋掉！",
        )
    )

    # P.20 Quiz 3
    slides.append(
        quiz_slide(
            "預測輸出測驗 ③：sort() 回傳值與單元素 Tuple",
            """nums = [3, 1, 2]
res = nums.sort()
t = (5)
print(res, nums, type(t).__name__)""",
            "仔細看 <code>nums.sort()</code> 的回傳值與 <code>(5)</code> 的型態，會印出哪一組？",
            [
                ("A", "[1, 2, 3] [1, 2, 3] tuple"),
                ("B", "None [1, 2, 3] tuple"),
                ("C", "None [1, 2, 3] int"),
                ("D", "[1, 2, 3] [3, 1, 2] int"),
            ],
            "C",
            "nums.sort() 會原地排好 nums（變成 [1, 2, 3]），但回傳值是 None；而 (5) 沒有逗號只是一般整數 int，寫成 (5,) 才是 tuple！",
            "這兩題都是真實專案裡最常讓人抓頭的小細節，測完就牢牢記住了！",
        )
    )

    # P.21 Summary
    slides.append(
        summary_slide(
            "Ch 04",
            "點擊底線檢核六大資料容器核心心法",
            [
                ("bg-mint", "想保留原清單不動、取得排好序的新清單，要用 <code>sort()</code> 還是 <code>sorted()</code>？", "sorted(data)（.sort() 會原地修改並回傳 None）"),
                ("bg-sky", "複製「清單包清單」或「清單包字典」避免內層連動，應該用？", "copy.deepcopy(data)"),
                ("bg-indigo", "建立只有一個元素的 <code>tuple</code> 與建立空 <code>set</code>，正確寫法分別是？", "(42,) 與 set()（注意 {} 是空字典）"),
                ("bg-amber", "查詢字典鍵值時，避免鍵不存在噴出 <code>KeyError</code> 的安全寫法？", "d.get(key, 預設值)"),
                ("bg-slate", "在十萬筆名單裡反覆檢查 <code>if x in data:</code>，應該先轉成哪種容器提速？", "set（雜湊查找平均 O(1)，比 list 快數千倍）"),
                ("bg-mint", "一句話快速統計清單中每個項目出現次數並取前三名？", "Counter(data).most_common(3)"),
            ],
            next_href="py05_functions_modules.html",
            next_label="下一章：Ch 05 函式與模組化設計 →",
        )
    )

    write_deck(
        Path("Python/Slide/py04_containers.html"),
        "Ch 04：資料容器 — List、Tuple、Dict 與 Set",
        "Ch 04：資料容器 — List、Tuple、Dict 與 Set",
        slides,
    )


if __name__ == "__main__":
    build()
