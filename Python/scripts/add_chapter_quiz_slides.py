#!/usr/bin/env python3
"""Insert a dedicated, idempotent '隨堂實戰測驗' slide into all 12 Python chapters (Ch 01–Ch 12).

- Locks explicit data-audio-id on py01_intro.html before insertion (py02/py03 already locked).
- Inserts 1 compact quiz slide (data-quiz-pack="v1", data-audio-id="none") right before the final
  '總結：Ch XX 核心檢核表' slide in each chapter so Ch 01–12 all have 5–6 quiz-box questions.
- Enforces AGENTS.md cross-disciplinary lint rules.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

SLIDE_DIR = Path(__file__).resolve().parent.parent / "Slide"

FORBIDDEN_PATTERNS = [
    r"C\s*語言",
    r"C\+\+",
    r"\bJava\b",
    r"資工系",
    r"大學資工",
    r"CS CORE",
]

# Each entry: (filename, chapter_label, subtitle, list of (q, [optA, optB, optC, optD], ans, explain))
QUIZ_PACKS: list[tuple[str, str, str, list[tuple[str, list[str], str, str]]]] = [
    (
        "py01_intro.html",
        "Ch 01",
        "AI 時代程式思維、開發環境與專案隔離實戰檢核",
        [
            (
                "AI 工具已經能秒寫程式，為什麼學習者仍必須看懂並掌握 Python 邏輯？",
                [
                    "因為 AI 完全不能寫出可執行的 Python",
                    "為了拆解需求、驗證 AI 產出的漏洞並負起除錯責任",
                    "因為 Python 規定每行都要手寫不能複製",
                    "只有考試時才需要自己寫程式",
                ],
                "B",
                "AI 是加速器而非替身：唯有自己懂邏輯與除錯，才能審核 AI 寫出的安全漏洞與邊界錯誤。",
            ),
            (
                "在電腦上同時開發兩個專案，分別需要不同版本的套件時，最正確的做法是？",
                [
                    "全部裝在全域系統 Python 裡，祈禱不會衝突",
                    "為每個專案建立獨立的虛擬環境（venv 或 uv）",
                    "每次切換專案都重新安裝作業系統",
                    "把兩個專案的程式碼全部合併成同一個檔案",
                ],
                "B",
                "虛擬環境能幫每個專案隔離獨立的套件版本，避免「在我電腦能跑、到別人電腦就壞」的相依性災難。",
            ),
            (
                "關於《The Zen of Python》的核心精神，下列哪一項最符合 Pythonic 風格？",
                [
                    "把所有邏輯硬塞進同一行越短越好",
                    "可讀性很重要（Readability counts），清楚勝過隱晦",
                    "變數全部取名 a、b、c 最節省空間",
                    "能用複雜寫法就絕不用簡單寫法",
                ],
                "B",
                "Python 強調程式碼是寫給人讀的，清楚直覺、好維護遠比炫技重要。",
            ),
            (
                "剛開始體驗 Python，想在瀏覽器免安裝就能跑資料分析筆記本，哪種工具最合適？",
                [
                    "Google Colab",
                    "記事本（Notepad）",
                    "小畫家",
                    "PDF 閱讀器",
                ],
                "A",
                "Google Colab 是雲端 Jupyter Notebook 環境，打開瀏覽器即可執行 Python 與視覺化。",
            ),
        ],
    ),
    (
        "py02_basics.html",
        "Ch 02",
        "型態轉換、浮點數精度與檔案安全讀寫檢核",
        [
            (
                "<code>x = input('請輸入數量：')</code> 若使用者輸入 <code>5</code>，執行 <code>x * 3</code> 會得到什麼？",
                [
                    "15",
                    "'555'",
                    "8",
                    "跳出 TypeError",
                ],
                "B",
                "input() 回傳的永遠是字串 str，因此 '5' * 3 會變成字串重複 '555'；要算術需先 int(x)。",
            ),
            (
                "處理金額計算時，為什麼不建議直接寫 <code>if 0.1 + 0.2 == 0.3:</code>？",
                [
                    "Python 不支援小數加法",
                    "二進位浮點數有微小誤差，應改用 math.isclose() 或 Decimal",
                    "== 只能用來比較字串",
                    "0.1 + 0.2 在 Python 會變成整數 0",
                ],
                "B",
                "0.1 + 0.2 在二進位浮點數下約為 0.30000000000000004，比對小數應使用 math.isclose()，金額則建議用 Decimal 或整數分。",
            ),
            (
                "讀寫中文文字檔時，哪一種寫法最安全且不會亂碼、不會漏關檔案？",
                [
                    "f = open('note.txt'); f.read()",
                    "with open('note.txt', 'r', encoding='utf-8') as f:",
                    "open('note.txt', 'w').close()",
                    "read('note.txt')",
                ],
                "B",
                "with 區塊離開時會自動關閉檔案，指定 encoding='utf-8' 則能確保跨系統讀寫中文不亂碼。",
            ),
        ],
    ),
    (
        "py03_control_flow.html",
        "Ch 03",
        "條件順序、迴圈控制與 Pythonic 慣用法檢核",
        [
            (
                "用 <code>if/elif</code> 判定成績等級（90分A、80分B、60分C），若把 <code>if score >= 60:</code> 寫在最上面會怎樣？",
                [
                    "系統會自動由大到小重排條件",
                    "95 分也會先命中 >= 60 而誤判成 C，後面 elif 永遠進不去",
                    "會跳出 SyntaxError",
                    "所有分數都會變成 A",
                ],
                "B",
                "if/elif 由上往下配對，命中第一個成立的條件就會離開，因此範圍判斷必須從最嚴格（最高門檻）往下寫。",
            ),
            (
                "在 <code>for</code> 迴圈中想要「跳過這一筆不處理，但繼續處理下一筆」，應該用哪個關鍵字？",
                [
                    "break",
                    "continue",
                    "pass",
                    "return",
                ],
                "B",
                "continue 會略過本輪剩餘程式碼並進入下一輪；break 則是直接中斷整個迴圈。",
            ),
            (
                "需要同時取得清單元素的「編號（從 1 開始）」與「內容」，最 Pythonic 的寫法是？",
                [
                    "for i, item in enumerate(items, start=1):",
                    "for i in items.index():",
                    "for item in range(len(items)):",
                    "while items.next():",
                ],
                "A",
                "enumerate(items, start=1) 可一次解包編號與元素，乾淨又不容易算錯索引。",
            ),
        ],
    ),
    (
        "py04_containers.html",
        "Ch 04",
        "四大容器選型、切片與效能避雷檢核",
        [
            (
                "系統有 10 萬筆黑名單帳號，需要頻繁檢查「某帳號是否在黑名單中」，選哪種容器最快？",
                [
                    "list",
                    "tuple",
                    "set",
                    "str",
                ],
                "C",
                "set 透過雜湊查找，平均時間複雜度為 O(1)，比 list/tuple 逐筆掃描快上數千倍。",
            ),
            (
                "安全讀取字典 <code>user = {'name': '小安'}</code> 中可能不存在的 <code>'phone'</code> 欄位，不讓程式崩潰的寫法是？",
                [
                    "user['phone']",
                    "user.get('phone', '未填寫')",
                    "user.find('phone')",
                    "user.pop('phone')",
                ],
                "B",
                "dict.get(key, default) 在鍵不存在時會安全回傳預設值，不會丟出 KeyError。",
            ),
            (
                "執行 <code>nums = [10, 20, 30, 40, 50]</code> 後，切片 <code>nums[1:4]</code> 與 <code>nums[-2:]</code> 分別是？",
                [
                    "[10, 20, 30] 與 [40, 50]",
                    "[20, 30, 40] 與 [40, 50]",
                    "[20, 30, 40, 50] 與 [30, 40]",
                    "[10, 20, 30, 40] 與 [50]",
                ],
                "B",
                "切片 [start:stop] 採「含頭不含尾」，所以 [1:4] 取索引 1、2、3；[-2:] 取最後兩個元素。",
            ),
        ],
    ),
    (
        "py05_functions_modules.html",
        "Ch 05",
        "回傳值、預設參數地雷與模組化檢核",
        [
            (
                "函式裡只寫了 <code>print(a + b)</code> 卻忘記寫 <code>return</code>，呼叫 <code>total = add(3, 5)</code> 後 <code>total</code> 的值是？",
                [
                    "8",
                    "None",
                    "0",
                    "'8'",
                ],
                "B",
                "print() 只負責把字印在畫面上；沒有 return 的函式預設回傳 None，無法把結果交給後續運算。",
            ),
            (
                "為什麼寫 <code>def add_item(item, cart=[]):</code> 是經典大雷？該如何修正？",
                [
                    "list 不能當參數，必須改用 tuple",
                    "預設 list 只建立一次會跨次共用；應改寫成 cart=None 再於函式內建立新 list",
                    "函式內不能呼叫 append()",
                    "會導致程式跑得非常慢",
                ],
                "B",
                "可變預設參數在 def 定義當下只建立一次，會在不同次呼叫之間互相污染；標準解法是設為 None。",
            ),
            (
                "檔案底部常看到 <code>if __name__ == '__main__':</code>，它的主要用途是？",
                [
                    "讓程式加速執行",
                    "確保測試或啟動碼只在「直接執行本檔」時跑，被其他檔案 import 時不會誤觸發",
                    "宣告這是一個主函式庫",
                    "自動安裝缺少的套件",
                ],
                "B",
                "加上 __main__ 守衛後，同一支檔案既能單獨執行測試，又能安全地被其他模組 import 重用。",
            ),
        ],
    ),
    (
        "py06_problem_solving.html",
        "Ch 06",
        "問題拆解、邊界條件與 3A 單元測試檢核",
        [
            (
                "面對複雜需求時，動手寫程式前最有效率的標準流程是？",
                [
                    "直接從第 1 行憑感覺硬寫，遇到錯再改",
                    "釐清輸入／輸出與規則 → 畫流程圖拆步驟 → 寫獨立函式並補測試",
                    "把整份需求貼成一整段 300 行的主程式",
                    "先美化印出排版，最後再想演算法",
                ],
                "B",
                "先釐清規格與流程再動手，能大幅降低邏輯漏洞並讓每個步驟容易單獨驗證。",
            ),
            (
                "撰寫單元測試的 <strong>3A 原則（Arrange / Act / Assert）</strong>，順序代表什麼？",
                [
                    "安裝套件 → 啟動伺服器 → 關閉程式",
                    "準備測試資料 → 呼叫待測函式 → 用 assert 驗證結果是否符合預期",
                    "複製程式碼 → 貼上執行 → 截圖存檔",
                    "自動排版 → 自動補全 → 自動上傳",
                ],
                "B",
                "3A 結構讓每個測試案例都像一份可自動執行的規格書，一眼看懂「給什麼輸入、應該得到什麼輸出」。",
            ),
            (
                "替「旅遊分帳／區間重疊」這類函式設計測試案例時，除了正常情境，最不能漏掉哪一種測試？",
                [
                    "邊界與異常情境（如空清單、0 人分帳、剛好相接不重疊的區間）",
                    "只測一組快樂路徑（Happy Path）就夠了",
                    "把測試資料全部寫成一樣的數字",
                    "測試函式名稱必須全部大寫",
                ],
                "A",
                "真實世界的 Bug 幾乎都藏在邊界值（空資料、0、負數、剛好等於門檻）裡！",
            ),
        ],
    ),
    (
        "py07_system_decomposition.html",
        "Ch 07",
        "多層功能分解、資料流與交易原子性檢核",
        [
            (
                "在咖啡廳系統中，為什麼要把「檢查所有品項庫存」與「實際扣庫存」分成兩階段，且全部通過才扣？",
                [
                    "只是為了讓程式碼看起來比較長",
                    "確保交易原子性（All-or-Nothing），避免第一杯扣了、第二杯缺貨卻留下半套錯帳",
                    "因為 Python 字典一次只能減 1",
                    "為了讓迴圈多跑幾次",
                ],
                "B",
                "先完整驗證再一次性核銷，是商業系統防止資料不一致與超賣的黃金原則。",
            ),
            (
                "將系統拆成「主控 → 子系統 → 葉子函式」三層結構時，每一顆葉子函式最理想的設計原則是？",
                [
                    "單一職責：只做好一件明確的事，輸入輸出清楚、好單獨測試",
                    "把驗證、算錢、扣庫存、印收據全寫在同一顆函式裡",
                    "大量使用全域變數偷偷互相修改狀態",
                    "每顆函式都直接呼叫 input() 問使用者",
                ],
                "A",
                "單一職責的葉子函式最容易重用與單元測試，改一個規則時不會牽一髮動全身。",
            ),
            (
                "在資料流設計中，為什麼優惠計價子系統應該做成「純函式（只算錢、不改庫存與點數）」？",
                [
                    "因為純函式不能使用字典",
                    "方便重複試算與測試，不用擔心試算一次就把客人點數扣光",
                    "純函式執行時不需要參數",
                    "純函式只能回傳字串",
                ],
                "B",
                "將計算邏輯與狀態修改（副作用）分離，能大幅降低除錯難度並支援購物車即時試算。",
            ),
        ],
    ),
    (
        "py08_oop_basics.html",
        "Ch 08",
        "封裝防呆、@dataclass、組合與多型檢核",
        [
            (
                "想限制商品價格 <code>item.price</code> 絕不能被外部設成負數，同時保持像屬性一樣好讀寫，應該用？",
                [
                    "把價格存成字串",
                    "使用 @property 與 @price.setter 加上防呆驗證",
                    "用註解提醒大家不要設負數就好",
                    "每次讀取前都重新建一個物件",
                ],
                "B",
                "@property 封裝能把驗證規則鎖在類別裡，任何外部指派都會經過防呆閘門。",
            ),
            (
                "設計「咖啡廳（Cafe）」與「庫存（Inventory）」的關係時，為什麼優先用<strong>組合（Has-A）</strong>而不是繼承（Is-A）？",
                [
                    "因為 Python 不支援繼承",
                    "咖啡廳是「擁有」庫存而非「是一種」庫存，組合耦合更低、替換更彈性",
                    "繼承不能使用 __init__",
                    "組合寫出來的類別不能加方法",
                ],
                "B",
                "「優先使用組合而非繼承」能避免過度深層的繼承樹，讓模組彼此保持鬆耦合。",
            ),
            (
                "不同優惠券（折現金、打八折、滿額折）都實作同名的 <code>apply(subtotal)</code> 方法，結帳時不需寫一堆 <code>if/elif</code>，這體現了哪個 OOP 特性？",
                [
                    "多型（Polymorphism）",
                    "全域變數共享",
                    "遞迴呼叫",
                    "字串切片",
                ],
                "A",
                "多型讓呼叫端只需面對統一介面，未來新增優惠券種類時不必修改原本的結帳主流程（開放封閉原則）。",
            ),
        ],
    ),
    (
        "py09_oop_cafe_redesign.html",
        "Ch 09",
        "OOP 系統重構、類別協作與架構對決檢核",
        [
            (
                "在 Ch 09 重構中，<code>OrderItem</code> 刻意保存結帳當下的 <code>unit_price</code>，而不是日後再去查最新菜單，目的是？",
                [
                    "省下查詢菜單的時間",
                    "保留歷史交易快照，避免未來商品漲價把過去的訂單收據與營收算錯",
                    "因為菜單字典不能被讀取",
                    "dataclass 規定一定要存價格",
                ],
                "B",
                "訂單明細屬於歷史事實快照，必須與會變動的最新商品目錄脫鉤。",
            ),
            (
                "當客人沒有輸入優惠碼時，系統回傳一張折 0 元的預設 <code>Coupon()</code> 而不是 <code>None</code>，這招叫什麼模式？",
                [
                    "空物件模式（Null Object Pattern），消除滿街的 if coupon is not None",
                    "無窮迴圈模式",
                    "淺拷貝模式",
                    "強制轉型模式",
                ],
                "A",
                "提供安全的預設行為物件，可讓主流程保持直線乾淨，大幅減少 None 造成的 AttributeError。",
            ),
            (
                "將 Ch 07 函式版重構為 Ch 09 OOP 版時，如何最有把握確保「原本所有商業規則都沒被改壞」？",
                [
                    "用肉眼把 200 行程式碼從頭看一遍",
                    "沿用同一套商業規則自動化單元測試，重構後全部跑過綠燈",
                    "刪掉所有舊規則重新猜一遍",
                    "等客人結帳出錯再修",
                ],
                "B",
                "自動化測試網是重構時最強的安全繩，確保外部行為 100% 等價。",
            ),
        ],
    ),
    (
        "py10_data_api.html",
        "Ch 10",
        "JSON / CSV 持久化與 REST API 防禦檢核",
        [
            (
                "用 Python 匯出 CSV 報表給同事直接用 Windows Excel 雙擊打開，最不容易變中文亂碼的編碼設定是？",
                [
                    "encoding='ascii'",
                    "encoding='utf-8-sig'（並搭配 newline=''）",
                    "不指定任何 encoding",
                    "encoding='latin-1'",
                ],
                "B",
                "utf-8-sig 會加上 BOM 標記，讓 Excel 正確識別 UTF-8 中文；newline='' 則避免 Windows 出現空白隔行。",
            ),
            (
                "在實務專案中呼叫 <code>requests.get(url)</code> 時，為什麼幾乎一定要帶上 <code>timeout=5</code>？",
                [
                    "沒有 timeout 會直接語法錯誤",
                    "防止對方伺服器卡死無回應時，你的程式永遠掛住不結束",
                    "可以讓下載速度變快 5 倍",
                    "用來設定 API 金鑰有效時間",
                ],
                "B",
                "requests 預設沒有逾時上限！永遠要加上 timeout 並搭配 try/except 處理網路異常。",
            ),
            (
                "呼叫 REST API 收到 HTTP 狀態碼 <code>404</code> 與 <code>503</code>，分別代表什麼意義？",
                [
                    "兩者都代表請求成功",
                    "404 是找不到指定資源（路徑錯）；503 是對方伺服器暫時忙碌或維護中",
                    "404 是密碼錯誤；503 是電腦沒電",
                    "代表 JSON 格式語法錯誤",
                ],
                "B",
                "4xx 通常是請求端問題（如路徑、權限）；5xx 則是伺服器端異常，503 常可透過短暫退避重試恢復。",
            ),
        ],
    ),
    (
        "py11_data_science.html",
        "Ch 11",
        "NumPy 向量化、Pandas 聚合與視覺化檢核",
        [
            (
                "有一百萬筆溫度感測數據要全部轉成華氏 <code>c * 1.8 + 32</code>，為什麼用 NumPy 陣列比 Python <code>for</code> 迴圈快非常多？",
                [
                    "因為 NumPy 會自動跳過一半資料不計算",
                    "NumPy 採連續記憶體與底層向量化批次運算，大幅減少逐筆直譯開銷",
                    "因為 NumPy 只支援整數加法",
                    "for 迴圈無法處理超過一萬筆資料",
                ],
                "B",
                "向量化（Vectorization）不只跑得快數十倍，程式碼也從多行迴圈精簡成直覺的一行數學式。",
            ),
            (
                "在 Pandas DataFrame <code>df</code> 中，想統計「每個商品分類（category）的總營收（revenue）」，最簡潔的寫法是？",
                [
                    "df.groupby('category')['revenue'].sum()",
                    "df.sort('category').add('revenue')",
                    "df.merge('category', 'revenue')",
                    "df.dropna('revenue')",
                ],
                "A",
                "groupby() 搭配聚合函式（sum / mean / count）就是資料分析裡最強大的分組樞紐分析。",
            ),
            (
                "使用 Matplotlib 繪製多張子圖儀表板並儲存成高解析度圖片時，最推薦的物件導向起手式是？",
                [
                    "fig, axes = plt.subplots(1, 2) 搭配 fig.savefig(..., dpi=150)",
                    "直接印出文字表格再截圖",
                    "用 print(plt) 輸出圖片",
                    "把圖表轉成 CSV 檔",
                ],
                "A",
                "使用 fig, axes 物件導向介面能精準控制每一張子圖的標題、座標軸與版面，避免多圖互相覆蓋。",
            ),
        ],
    ),
    (
        "py12_ai_app.html",
        "Ch 12",
        "金鑰資安、Structured Output 與 AI 驗證防線檢核",
        [
            (
                "把 Gemini API Key 寫死在程式碼並 push 到公開 GitHub 倉庫，最大的風險與正確做法是？",
                [
                    "沒什麼風險，別人看不到程式碼",
                    "金鑰會在數分鐘內被掃描盜刷；應放入 .env、加入 .gitignore 並用 os.getenv() 讀取",
                    "只要把變數改名叫 secret_key 就安全了",
                    "把金鑰改成小寫就不會被盜",
                ],
                "B",
                "機密金鑰絕不能進版控！一律透過環境變數注入，若不慎外洩需立刻撤銷重發。",
            ),
            (
                "即使已開啟 AI 的 <strong>Structured JSON Output</strong>，為什麼在交給 <code>CafeStore</code> 扣庫存前仍必須經過 Python 驗證防線？",
                [
                    "JSON 格式無法轉成 Python 字典",
                    "Structured Output 只保證格式合法，仍可能出現 AI 幻覺（無此品項、負數量）或 Prompt Injection",
                    "Python 不能直接讀 JSON",
                    "為了故意拖慢回應速度",
                ],
                "B",
                "黃金分工：讓 LLM 理解自然語言，但菜單白名單、數量上限、價格與權限永遠由確定的 Python 程式碼把關！",
            ),
            (
                "如何替串接 AI API 的點餐系統寫出「0 費用、毫秒跑完、且可重現幻覺情境」的單元測試？",
                [
                    "每次測試都真的呼叫付費雲端 AI 祈禱它剛好出錯",
                    "用依賴注入把 AI 解析函式當參數傳入，測試時替換成可控的 Mock 假函式",
                    "AI 系統無法寫單元測試",
                    "把斷網當成唯一的測試方式",
                ],
                "B",
                "透過依賴注入 + Mock，可以精準模擬正常回傳、幻覺商品、異常數量與 API 逾時，穩定又免費。",
            ),
        ],
    ),
]


def lock_py01_audio_ids(text: str) -> str:
    """Lock explicit data-audio-id on py01_intro.html slides so inserting a slide never shifts audio."""
    parts = re.split(r"(<section\b[^>]*>)", text)
    slide_idx = 0
    out = []
    for part in parts:
        if part.startswith("<section"):
            slide_idx += 1
            if "data-audio-id=" not in part:
                is_special = (
                    "slide-cover" in part
                    or "slide-video" in part
                    or "slide-badges" in part
                )
                if not is_special:
                    aid = f"ch01_p{slide_idx:02d}"
                    part = part[:-1] + f' data-audio-id="{aid}">'
        out.append(part)
    return "".join(out)


def build_quiz_slide(ch_label: str, subtitle: str, questions: list[tuple[str, list[str], str, str]]) -> str:
    cols = 2 if len(questions) == 4 else 3
    cards_html = []
    letters = ["A", "B", "C", "D"]
    for idx, (q, opts, ans, explain) in enumerate(questions, start=1):
        opt_btns = "".join(
            f'<button type="button" class="quiz-opt" data-opt="{letters[i]}" style="padding:0.42rem 0.58rem;font-size:0.82rem;line-height:1.35;">'
            f'<strong>{letters[i]}.</strong> {html.escape(opt)}</button>'
            for i, opt in enumerate(opts)
        )
        cards_html.append(
            f'      <div class="panel bg-white" style="padding:0.7rem 0.8rem;display:flex;flex-direction:column;gap:0.45rem;">\n'
            f'        <div style="font-size:0.74rem;font-weight:900;color:#4f46e5;letter-spacing:0.04em;">實戰題 {idx} / {len(questions)}</div>\n'
            f'        <div class="quiz-box" data-answer="{ans}" data-explain="{html.escape(explain, quote=True)}" style="border:none;padding:0;margin:0;box-shadow:none;background:transparent;">\n'
            f'          <div class="quiz-q" style="font-size:0.88rem;line-height:1.42;margin-bottom:0.45rem;">{q}</div>\n'
            f'          <div class="quiz-opts" style="gap:0.35rem;">{opt_btns}</div>\n'
            f'          <div class="quiz-fb" style="font-size:0.8rem;margin-top:0.4rem;"></div>\n'
            f'        </div>\n'
            f'      </div>'
        )
    grid_html = "\n".join(cards_html)
    return (
        f'<section class="slide" data-audio-id="none" data-quiz-pack="v1" data-title="隨堂實戰測驗：{ch_label} 綜合演練">\n'
        f'  <div class="slide-head">\n'
        f'    <span class="slide-tag tag-quiz">QUIZ PACK // {ch_label} 隨堂實戰測驗（全數作答計入本章互動進度）</span>\n'
        f'    <h2 class="slide-h2">{ch_label} 隨堂實戰測驗：{html.escape(subtitle)}</h2>\n'
        f'  </div>\n'
        f'  <div class="slide-body">\n'
        f'    <div style="display:grid;grid-template-columns:repeat({cols},minmax(0,1fr));gap:0.75rem;align-items:stretch;">\n'
        f'{grid_html}\n'
        f'    </div>\n'
        f'  </div>\n'
        f'</section>\n'
    )


def main() -> None:
    for fname, ch_label, subtitle, questions in QUIZ_PACKS:
        path = SLIDE_DIR / fname
        text = path.read_text(encoding="utf-8")

        # Lint generated quiz slide against AGENTS.md
        slide_html = build_quiz_slide(ch_label, subtitle, questions)
        for pat in FORBIDDEN_PATTERNS:
            if re.search(pat, slide_html):
                raise RuntimeError(f"AGENTS.md lint failed in {fname} quiz pack: {pat}")

        # Remove previous injected quiz pack if re-running
        text = re.sub(
            r'<section\b[^>]*data-quiz-pack="v1"[^>]*>.*?</section>\s*',
            "",
            text,
            flags=re.S,
        )

        # Lock py01 audio IDs before inserting
        if fname == "py01_intro.html":
            text = lock_py01_audio_ids(text)

        # Insert right before the final summary slide ("總結：Ch XX")
        m = re.search(r'<section\b[^>]*data-title="總結：', text)
        if m:
            text = text[: m.start()] + slide_html + text[m.start() :]
        else:
            # Fallback: before </main>
            idx = text.rfind("</main>")
            if idx == -1:
                raise RuntimeError(f"Could not find insertion point in {fname}")
            text = text[:idx] + slide_html + text[idx:]

        path.write_text(text, encoding="utf-8")
        total_q = len(re.findall(r'class="[^"]*\bquiz-box\b', text))
        total_s = len(re.findall(r'<section\b[^>]*\bclass="[^"]*\bslide\b', text))
        print(f"Updated {fname:32s} | slides={total_s:2d} | quiz-box={total_q}")


if __name__ == "__main__":
    main()
