#!/usr/bin/env python3
"""
Promote/update 13 dedicated full-stage interactive visual diagram slides across
Ch 02 - Ch 05, each paired side-by-side with its exact matching Python code
snippet so every diagram has full context (no disconnected visuals!), while
locking existing Ch 02 / Ch 03 audio IDs via explicit data-audio-id.
"""

from __future__ import annotations

import html
import pathlib
import re
from _deck_builder import highlight_python_line


def make_code_box(filename: str, code: str) -> str:
    lines_html = "".join(
        f'<div class="code-line"><span class="ln-num">{i}</span><span>{highlight_python_line(ln)}</span></div>'
        for i, ln in enumerate(code.strip("\n").splitlines(), 1)
    )
    return (
        '<div class="diag-code-box">'
        f'<div class="diag-code-bar"><span class="dot dot-r"></span><span class="dot dot-y"></span><span class="dot dot-g"></span><span>{html.escape(filename)}</span></div>'
        f'<div class="diag-code-lines">{lines_html}</div>'
        '</div>'
    )


def make_diagram_slide(
    *,
    tag: str,
    title: str,
    diagram_id: str,
    code_file: str,
    code: str,
    takeaways: list[tuple[str, str]],
    tip: str,
) -> str:
    cards = "".join(
        f'<div class="diag-takeaway-card"><strong>{h}</strong>{body}</div>'
        for h, body in takeaways
    )
    code_box = make_code_box(code_file, code)
    return f"""<section class="slide slide-diagram" data-audio-id="none" data-title="互動圖解：{html.escape(title, quote=True)}">
  <div class="slide-head">
    <span class="slide-tag tag-deep">{html.escape(tag)}</span>
    <h2 class="slide-h2">{html.escape(title)}</h2>
  </div>
  <div class="slide-body" style="justify-content:space-evenly;gap:10px;">
    <div class="diag-code-split">
      {code_box}
      <div class="py-diag-host" data-diagram="{diagram_id}"></div>
    </div>
    <div class="diag-takeaway-grid">{cards}</div>
  </div>
  <div class="sensei-tip">
    <span class="cast-avatar" data-role="prof" data-size="42" style="display:inline-flex;flex-shrink:0;"></span>
    <div style="flex:1;"><strong><span class="cast-name" data-role="prof">薛教授</span> 圖解筆記：</strong>{tip}</div>
  </div>
</section>"""


INSERTIONS = {
    "Python/Slide/py02_basics.html": {
        "prefix": "ch02",
        "lock_audio": True,
        "slides": [
            (4, make_diagram_slide(
                tag="VISUAL // 記憶體貼標籤圖解",
                title="圖解：變數不是盒子，是貼在物件上的標籤",
                diagram_id="ch02_labels",
                code_file="labels.py",
                code="""# 1. 建立物件 1000 並貼上標籤 a
a = 1000
# 2. 標籤 b 也貼到「同一個」物件！
b = a
print(id(a) == id(b))  # True
# 3. 標籤 a 撕下來改貼新字串，b 不受影響
a = 'Python'
print(a, b)            # Python 1000""",
                takeaways=[
                    ("1. 標籤與物件分離", "值住在記憶體中，變數名稱只是貼在上面的標籤。"),
                    ("2. 賦值 b = a 是共享", "兩張標籤貼在同一物件上，不複製資料。"),
                    ("3. 重新賦值 = 改貼標籤", "<code>a = 'Python'</code> 只改貼 <code>a</code>，<code>b</code> 仍指著 <code>1000</code>！"),
                ],
                tip="一邊對照左側第 1、2、3 步程式碼，一邊點右側按鈕觀察標籤怎麼流動！",
            )),
            (10, make_diagram_slide(
                tag="VISUAL // 字串索引軌道圖解",
                title="圖解：字串正負索引與切片 s[start:stop:step] 流動",
                diagram_id="ch02_slicing",
                code_file="slicing.py",
                code="""s = 'PYTHON!'
# 正索引： 0  1  2  3  4  5  6
# 負索引：-7 -6 -5 -4 -3 -2 -1

print(s[1:5])    # 'YTHO'（含頭不含尾）
print(s[-3:])    # 'ON!'（倒數三個字）
print(s[0:6:2])  # 'PTO'（步長 2 跳格）
print(s[::-1])   # '!NOHTYP'（反轉）""",
                takeaways=[
                    ("正索引從 0 開始", "最左邊第一格是 <code>[0]</code>，依序往右遞增。"),
                    ("負索引從 -1 倒數", "<code>[-1]</code> 永遠是最後一字，免算長度！"),
                    ("切片含頭不含尾", "<code>s[1:5]</code> 取索引 1～4；<code>s[::-1]</code> 一行反轉。"),
                ],
                tip="對照左側四行切片語法，點擊右側對應按鈕看黃圈取出順序！",
            )),
            (15, make_diagram_slide(
                tag="VISUAL // 檔案串流記憶體圖解",
                title="圖解：為什麼讀大檔要用 for line in f 串流？",
                diagram_id="ch02_file_stream",
                code_file="stream_file.py",
                code="""# ✅ 推薦：逐行串流，記憶體永遠只留 1 行
with open('big.log', encoding='utf-8') as f:
    for line in f:
        process(line)

# ❌ 危險：一次把 2GB 全部倒進記憶體！
with open('big.log', encoding='utf-8') as f:
    all_text = f.read()  # 容易記憶體爆滿""",
                takeaways=[
                    ("逐行串流 O(1) 省記憶體", "<code>for line in f:</code> 每次只讀進一行，處理完即釋放。"),
                    ("避免一次全塞 f.read()", "GB 級大檔一次讀入容易直接記憶體不足當機。"),
                    ("記得 with 與 utf-8", "搭配 <code>with open(..., encoding='utf-8')</code> 防亂碼。"),
                ],
                tip="對照左側兩種讀檔寫法，點右側按鈕感受「細水長流」與「灌爆記憶體」的差別！",
            )),
        ],
    },
    "Python/Slide/py03_control_flow.html": {
        "prefix": "ch03",
        "lock_audio": True,
        "slides": [
            (3, make_diagram_slide(
                tag="VISUAL // 條件分流管線圖",
                title="圖解：if / elif / else 互斥分流管線",
                diagram_id="ch03_if_flow",
                code_file="grade_flow.py",
                code="""score = 78  # 試著改成 95、78 或 52

if score >= 90:
    grade = '等級 A'
elif score >= 75:
    grade = '等級 B'   # 命中後直接離開！
else:
    grade = '繼續加油'""",
                takeaways=[
                    ("由上往下逐關檢查", "條件從第一個 <code>if</code> 依序往下測試。"),
                    ("命中即離開（互斥）", "只要一關成立，後面所有 <code>elif</code> / <code>else</code> 直接跳過！"),
                    ("else 是最後保底網", "前面全部落空時才會流進 <code>else</code>。"),
                ],
                tip="對照左側程式碼，點擊右側不同分數（95 / 78 / 52）觀察訊號流進哪一條管線！",
            )),
            (4, make_diagram_slide(
                tag="VISUAL // 短路求值閘門圖",
                title="圖解：短路求值（Short-Circuit）如何幫你防當機",
                diagram_id="ch03_short_circuit",
                code_file="short_circuit.py",
                code="""user = None  # 或改成已登入的會員物件

# ✅ 安全寫法：user 為假時立刻煞車，
#    右邊 user.is_vip 根本不會被執行！
if user and user.is_vip:
    print('歡迎 VIP 貴賓！')""",
                takeaways=[
                    ("and 遇假立刻煞車", "左邊 <code>user</code> 是 <code>None</code> 時，右邊完全不執行！"),
                    ("or 遇真立刻放行", "常用於設預設值：<code>name = raw or '訪客'</code>。"),
                    ("安全檢查放左邊", "永遠把「存在判斷」放在 <code>and</code> 左側！"),
                ],
                tip="對照左側第 5 行，切換右側 <code>user = None</code> 與會員物件看看短路閘門怎麼運作！",
            )),
            (10, make_diagram_slide(
                tag="VISUAL // 迴圈出口賽道圖",
                title="圖解：Python 獨門語法 for ... else 的真實流向",
                diagram_id="ch03_for_else",
                code_file="for_else.py",
                code="""for item in items:
    if item == target:
        print('找到了！')
        break       # 走逃生門，略過 else！
else:
    # 整圈跑完都沒觸發 break 才執行這裡
    print('全部找完，查無此項')""",
                takeaways=[
                    ("把 else 想成 no-break", "意思是「整圈跑完、沒被 <code>break</code> 中斷才執行」。"),
                    ("找到目標 → break 逃生", "觸發 <code>break</code> 立刻跳出迴圈並略過 <code>else</code>！"),
                    ("省掉 found 旗標", "做搜尋任務時程式碼更簡潔乾淨。"),
                ],
                tip="對照左側 <code>break</code> 與 <code>else:</code>，切換右側兩種情境就再也不會搞混！",
            )),
        ],
    },
    "Python/Slide/py04_containers.html": {
        "prefix": "ch04",
        "lock_audio": False,
        "slides": [
            (4, make_diagram_slide(
                tag="VISUAL // List 索引與元素關係圖",
                title="圖解：List 清單與 Index（正負索引）的對應關係",
                diagram_id="ch04_list_index",
                code_file="list_index.py",
                code="""cart = ['鮮奶', '蘋果', '雞蛋', '吐司', '優格']

print(cart[0], cart[-1])  # 鮮奶 優格
print(cart[1:4])          # ['蘋果','雞蛋','吐司']
cart.append('茶')         # 掛在尾端第 5 格
last = cart.pop()         # 拿走尾端並回傳""",
                takeaways=[
                    ("雙向編號超好用", "正索引 <code>[0]</code> 從左數、負索引 <code>[-1]</code> 從右數。"),
                    ("切片回傳新清單", "<code>cart[1:4]</code> 取第 1～3 格，不動原清單。"),
                    ("尾端增刪最省力", "<code>append()</code> 與 <code>pop()</code> 直接操作尾端！"),
                ],
                tip="對照左側四行操作，點擊右側按鈕觀察清單格子與正負索引怎麼即時對應！",
            )),
            (6, make_diagram_slide(
                tag="VISUAL // 淺拷貝 vs 深拷貝記憶體圖",
                title="圖解：為什麼淺拷貝改內層會連動？deepcopy 怎麼解？",
                diagram_id="ch04_copy",
                code_file="copy_visual.py",
                code="""import copy
a = ['小美', ['咖啡', '蛋糕']]

b = a.copy()            # 淺拷貝：內層共用！
c = copy.deepcopy(a)    # 深拷貝：完全獨立！

a[0] = '阿明'
a[1].append('餅乾')     # b[1] 也會多出餅乾！""",
                takeaways=[
                    ("一層清單用 .copy()", "裡面只有數字或字串時，<code>a.copy()</code> 就完全安全。"),
                    ("巢狀清單內層會共用", "淺拷貝只複製外箱，裡面的小清單仍共用！"),
                    ("徹底隔離用 deepcopy()", "<code>copy.deepcopy(a)</code> 裡外全複製互不干擾。"),
                ],
                tip="對照左側第 4、5、8 行，切換右側「淺拷貝」與「深拷貝」一眼看穿連動秘密！",
            )),
            (10, make_diagram_slide(
                tag="VISUAL // Set 文氏圖互動",
                title="圖解：Set 集合交聯差集（互動文氏圖）",
                diagram_id="ch04_venn",
                code_file="set_ops.py",
                code="""day1 = {'小美', '阿明', '宇軒', '雅婷'}
day2 = {'宇軒', '雅婷', '志豪', '佩珊'}

print(day1 & day2)  # 交集：兩天都有來
print(day1 | day2)  # 聯集：全部不重複名單
print(day1 - day2)  # 差集：只來第一天
print(day1 ^ day2)  # 對稱差：只來其中一天""",
                takeaways=[
                    ("自動去重零重複", "把名單丟進 <code>set()</code>，重複項目瞬間清乾淨。"),
                    ("四種集合符號", "<code>&amp;</code> 交集、<code>|</code> 聯集、<code>-</code> 差集、<code>^</code> 對稱差。"),
                    ("比對名單超省力", "原本要寫雙層迴圈的名單比對，一個符號搞定！"),
                ],
                tip="對照左側 4 個運算子，點點看右側按鈕觀察文氏圖哪一塊亮起來！",
            )),
            (13, make_diagram_slide(
                tag="VISUAL // 查找效能直覺對比",
                title="圖解：為什麼 set / dict 查找比 list 快上千倍？",
                diagram_id="ch04_hash_race",
                code_file="lookup_speed.py",
                code="""# ❌ list：從第 0 格逐一問到最後一格 O(n)
vip_list = ['小美', '阿明', '宇軒', '志豪', '雅婷']
print('雅婷' in vip_list)

# ✅ set：雜湊直達目標格，10 萬筆也只要 1 步 O(1)
vip_set = set(vip_list)
print('雅婷' in vip_set)""",
                takeaways=[
                    ("list 逐格掃描 O(n)", "沒目錄只能從第 0 格一格一格問過去。"),
                    ("set / dict 雜湊直達 O(1)", "把名字直接算成櫃位編號，1 步直達目標！"),
                    ("實務黃金習慣", "迴圈內反覆查 <code>if x in big_data:</code> 先轉成 <code>set</code>。"),
                ],
                tip="對照左側兩段寫法，切換右側按鈕感受「1 步直達」跟「逐格掃描」的差距！",
            )),
        ],
    },
    "Python/Slide/py05_functions_modules.html": {
        "prefix": "ch05",
        "lock_audio": False,
        "slides": [
            (6, make_diagram_slide(
                tag="VISUAL // 預設參數流向圖解",
                title="圖解：為什麼 bag=[] 會串味？bag=None 怎麼隔離？",
                diagram_id="ch05_mutable_default",
                code_file="default_trap.py",
                code="""# ❌ 地雷：預設 [] 只建立一次，全部客人共用！
def bad_add(item, bag=[]):
    bag.append(item)
    return bag

# ✅ 正解：預設 None，每次呼叫建全新袋子！
def good_add(item, bag=None):
    if bag is None:
        bag = []
    bag.append(item)
    return bag""",
                takeaways=[
                    ("預設值只在 def 建一次", "寫 <code>bag=[]</code> 會讓每次呼叫都丟進同一個袋子！"),
                    ("標準正解 bag=None", "預設給不可變的 <code>None</code>，進函式再建新清單。"),
                    ("連續測兩次最保險", "測試函式連續呼叫兩次，立刻抓出殘留問題。"),
                ],
                tip="對照左側 <code>bad_add</code> 與 <code>good_add</code>，切換右側兩種模式看清楚記憶體流向！",
            )),
            (8, make_diagram_slide(
                tag="VISUAL // LEGB 作用域雷達圖",
                title="圖解：Python 找變數的 LEGB 四層同心圓順序",
                diagram_id="ch05_legb",
                code_file="scope_legb.py",
                code="""TAX_RATE = 0.05       # G: Global（全域）

def calc_tax(amount):
    # L: Local（區域變數）
    # round 來自 B: Built-in（內建）
    tax = round(amount * TAX_RATE)
    return tax""",
                takeaways=[
                    ("由內向外依序查找", "Local → Enclosing → Global → Built-in。"),
                    ("少用 global 偷改外面", "用「參數輸入、<code>return</code> 輸出」保持純淨好測。"),
                    ("別遮蔽內建名稱", "不要把變數取名叫 <code>list</code>、<code>dict</code>、<code>sum</code>！"),
                ],
                tip="對照左側的 <code>tax</code>、<code>TAX_RATE</code>、<code>round</code>，點右側按鈕看雷達停在哪一層！",
            )),
            (11, make_diagram_slide(
                tag="VISUAL // 遞迴展開與回傳流向圖",
                title="圖解：遞迴「俄羅斯娃娃」往下展開與往上加總",
                diagram_id="ch05_recursion",
                code_file="recursion_tree.py",
                code="""folder = {
    'report.pdf': 4,
    'photos': {'a.jpg': 3, 'b.jpg': 5},
    'backup': {'old': {'data.csv': 10}},
}
def total_size(node):
    if isinstance(node, int):   # 基底條件
        return node
    return sum(total_size(c) for c in node.values())""",
                takeaways=[
                    ("一定要有基底條件", "拆到單一檔案（<code>int</code>）就停下來直接回傳。"),
                    ("往下展開、往上收斂", "每層把子項目交給自己算完，再加總回報。"),
                    ("樹狀巢狀最合適", "層數不固定的資料夾、分類樹用遞迴最自然！"),
                ],
                tip="對照左側 4 行函式，切換右側「1. 往下展開」與「2. 往上回傳」就能看透遞迴！",
            )),
        ],
    },
}


def process_deck(fpath: str, cfg: dict) -> int:
    p = pathlib.Path(fpath)
    txt = p.read_text(encoding="utf-8")

    # Clean previous inline or dedicated diagram blocks for idempotency
    txt = re.sub(r'\s*<div class="py-diag-host" data-diagram="[^"]+"></div>\s*', "\n        ", txt)
    txt = re.sub(r'<section class="slide slide-diagram"[\s\S]*?</section>', "", txt)

    sections = list(re.finditer(r'<section\b[^>]*class="slide[^"]*"[^>]*>[\s\S]*?</section>', txt))
    insert_map = {pos: slide_html for pos, slide_html in cfg["slides"]}

    out = []
    last = 0
    for idx, m in enumerate(sections, 1):
        out.append(txt[last:m.start()])
        if idx in insert_map:
            out.append(insert_map[idx])
        sec = m.group(0)
        if cfg["lock_audio"] and 'data-audio-id="' not in sec.split(">", 1)[0]:
            cls_m = re.search(r'class="([^"]*)"', sec)
            toks = set((cls_m.group(1) if cls_m else "").split())
            if not (toks & {"slide-cover", "slide-video", "slide-badges"}):
                aid = f"{cfg['prefix']}_p{idx:02d}"
                sec = sec.replace("<section ", f'<section data-audio-id="{aid}" ', 1)
        out.append(sec)
        last = m.end()
    out.append(txt[last:])
    new_txt = "".join(out)

    if "py-diagrams.js" not in new_txt:
        new_txt = new_txt.replace(
            '<script src="../assets/py-cast.js"></script>',
            '<script src="../assets/py-diagrams.js"></script>\n  <script src="../assets/py-cast.js"></script>',
            1,
        )

    new_total = len(re.findall(r'<section\b[^>]*class="slide[^"]*"[^>]*>', new_txt))
    new_txt = re.sub(
        r'(<span id="slideCounter" class="slide-counter">)1 / \d+(</span>)',
        rf"\g<1>1 / {new_total}\g<2>",
        new_txt,
    )

    p.write_text(new_txt, encoding="utf-8")
    print(f"[OK] {p.name:<28} total_slides={new_total} (+{len(cfg['slides'])} code+diagram slides)")
    return new_total


def main():
    for fpath, cfg in INSERTIONS.items():
        process_deck(fpath, cfg)


if __name__ == "__main__":
    main()
