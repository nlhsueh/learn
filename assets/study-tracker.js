/* nLearn Bookmark, Progress Tracker, Mini-Quiz & Unfamiliar Loop Practice (localStorage persisted) */
(function () {
  if (window.NLearnStudy) return;

  const STORAGE_KEY = 'nlh_study_tracker_v1';

  const COURSES = [
    {
      id: 'python',
      cat: 'cs',
      emoji: '🐍',
      name: 'Python 互動講義',
      accent: '#ca8a04',
      indexPath: 'Python/index.html',
      units: [
        { id: 'py01', code: 'Ch01', slides: 25, title: '導論：AI 時代的程式思維、Python 特色與開發環境', path: 'Python/Slide/py01_intro.html' },
        { id: 'py02', code: 'Ch02', slides: 28, title: '基本元素：變數型態、算數、字串、邏輯與檔案讀寫', path: 'Python/Slide/py02_basics.html' },
        { id: 'py03', code: 'Ch03', slides: 29, title: '流程控制與 Pythonic 底層慣用法（if / for / while）', path: 'Python/Slide/py03_control_flow.html' },
        { id: 'py04', code: 'Ch04', slides: 26, title: '資料容器：List、Tuple、Dict 與 Set', path: 'Python/Slide/py04_containers.html' },
        { id: 'py05', code: 'Ch05', slides: 25, title: '函式與模組化：把程式碼變成好用的積木', path: 'Python/Slide/py05_functions_modules.html' },
        { id: 'py06', code: 'Ch06', slides: 27, title: '綜合實戰：用 Python 拆解並解決真實世界的複雜問題', path: 'Python/Slide/py06_problem_solving.html' },
        { id: 'py07', code: 'Ch07', slides: 23, title: '大型系統拆解實戰：精品咖啡廳點餐、庫存與會員系統', path: 'Python/Slide/py07_system_decomposition.html' },
        { id: 'py08', code: 'Ch08', slides: 23, title: '物件導向設計（OOP）：類別、封裝、組合、繼承與多型', path: 'Python/Slide/py08_oop_basics.html' },
        { id: 'py09', code: 'Ch09', slides: 22, title: '物件導向系統重構：用 OOP 重新打造 Ch 07 咖啡廳系統', path: 'Python/Slide/py09_oop_cafe_redesign.html' },
        { id: 'py10', code: 'Ch10', slides: 19, title: '資料持久化與網路 API 串接：JSON、CSV 與 HTTP 實戰', path: 'Python/Slide/py10_data_api.html' },
        { id: 'py11', code: 'Ch11', slides: 19, title: '科學運算與資料視覺化：NumPy、Pandas 與 Matplotlib', path: 'Python/Slide/py11_data_science.html' },
        { id: 'py12', code: 'Ch12', slides: 19, title: 'AI 應用開發實戰：Gemini API、結構化輸出與智慧點餐系統', path: 'Python/Slide/py12_ai_app.html' }
      ]
    },
    {
      id: 'infosec',
      cat: 'cs',
      emoji: '🛡️',
      name: '資訊安全',
      accent: '#0f766e',
      indexPath: 'InfoSec/index.html',
      units: [
        { id: 'sec01', code: 'U01', title: '資安基石、CIA 三要素與 STRIDE 威脅建模', path: 'InfoSec/Slide/html/sec01_cia_threat.html' },
        { id: 'sec02', code: 'U02', title: '現代密碼學、雜湊與 PKI 信任體系', path: 'InfoSec/Slide/html/sec02_crypto.html' },
        { id: 'sec03', code: 'U03', title: 'Web 與應用程式安全（OWASP & SSDLC）', path: 'InfoSec/Slide/html/sec03_appsec.html' },
        { id: 'sec04', code: 'U04', title: '網路安全、零信任架構與雲端防禦', path: 'InfoSec/Slide/html/sec04_netsec_zerotrust.html' },
        { id: 'sec05', code: 'U05', title: 'AI 時代資安、事件應變與資安治理', path: 'InfoSec/Slide/html/sec05_ai_gov.html' }
      ]
    },
    {
      id: 'quantum',
      cat: 'cs',
      emoji: '⚛️',
      name: '量子電腦',
      accent: '#0284c7',
      indexPath: 'Quantum/index.html',
      units: [
        { id: 'qc01', code: 'U01', title: '量子力學直覺與量子位元', path: 'Quantum/Slide/html/qc01_qubits.html' },
        { id: 'qc02', code: 'U02', title: '量子閘、量子電路與糾纏', path: 'Quantum/Slide/html/qc02_gates.html' },
        { id: 'qc03', code: 'U03', title: '經典量子演算法', path: 'Quantum/Slide/html/qc03_algorithms.html' },
        { id: 'qc04', code: 'U04', title: '量子硬體、雜訊與容錯', path: 'Quantum/Slide/html/qc04_hardware.html' },
        { id: 'qc05', code: 'U05', title: '量子應用、Qiskit 實務與後量子密碼', path: 'Quantum/Slide/html/qc05_apps_pqc.html' }
      ]
    },
    {
      id: 'japanese',
      cat: 'lang',
      emoji: '🇯🇵',
      name: '輕鬆學日語',
      accent: '#e11d48',
      indexPath: 'Japanese/index.html',
      units: [
        { id: 'jp01', code: 'U01', title: '初次見面與日常寒暄', path: 'Japanese/Slide/jp01_greetings.html' },
        { id: 'jp02', code: 'U02', title: '日本餐廳點餐與美食', path: 'Japanese/Slide/jp02_restaurant.html' },
        { id: 'jp03', code: 'U03', title: '逛街購物與超商結帳', path: 'Japanese/Slide/jp03_shopping.html' },
        { id: 'jp04', code: 'U04', title: '交通問路與旅遊移動', path: 'Japanese/Slide/jp04_transport.html' },
        { id: 'jp05', code: 'U05', title: '日常聊天、喜好與救急日語', path: 'Japanese/Slide/jp05_daily_smalltalk.html' }
      ]
    },
    {
      id: 'korean',
      cat: 'lang',
      emoji: '🇰🇷',
      name: '輕鬆學韓語',
      accent: '#2563eb',
      indexPath: 'Korean/index.html',
      units: [
        { id: 'kr01', code: 'U01', title: '10 個基本母音與拼字積木', path: 'Korean/Slide/kr01_hangul_vowels.html' },
        { id: 'kr02', code: 'U02', title: '14 個基本子音與組字實戰', path: 'Korean/Slide/kr02_hangul_consonants.html' },
        { id: 'kr03', code: 'U03', title: '收尾音、複合母音、緊音與連音', path: 'Korean/Slide/kr03_batchim_rules.html' },
        { id: 'kr04', code: 'U04', title: '打招呼、感謝、道歉與自我介紹', path: 'Korean/Slide/kr04_greetings_intro.html' },
        { id: 'kr05', code: 'U05', title: '韓國旅遊點餐、逛街、問路與救急', path: 'Korean/Slide/kr05_food_travel.html' }
      ]
    }
  ];

  // Built-in Mini Quiz Bank across all 4 courses
  const QUIZ_BANK = [
    // Python (Ch 01 - Ch 12, 36 questions)
    {
      id: 'q_py_ch01_1', course: 'python',
      q: '🐍 [Ch01] AI 已經能快速產生程式碼，為什麼學習者仍需要學懂 Python？',
      opts: ['因為 AI 不能寫 Python', '為了能拆解問題、審查 AI 的邏輯與資安漏洞並負責除錯', '因為語法規定必須手寫', '只有考證照才需要'],
      ans: 1,
      front: '[Ch01] AI 時代的程式思維',
      meaning: 'AI 是副駕駛，開發者必須懂邏輯與驗證，才能找出 eval() 漏洞與邊界錯誤。'
    },
    {
      id: 'q_py_ch01_2', course: 'python',
      q: '🐍 [Ch01] 同時開發多個 Python 專案時，避免套件版本衝突的最佳做法是？',
      opts: ['全部裝進全域 Python', '為每個專案建立獨立虛擬環境（venv / uv）', '把專案全部合併在同一個資料夾', '關閉所有套件更新'],
      ans: 1,
      front: '[Ch01] 虛擬環境隔離（venv / uv）',
      meaning: '每個專案獨立虛擬環境可隔離不同版本的第三方套件，避免彼此相衝。'
    },
    {
      id: 'q_py_ch01_3', course: 'python',
      q: '🐍 [Ch01] 直接把外部使用者輸入的字串交給 `eval()` 執行，會帶來什麼風險？',
      opts: ['沒有風險', '任意程式碼執行（RCE）重大資安漏洞', '只是速度慢一點', '只會印出亂碼'],
      ans: 1,
      front: '[Ch01] 禁用 eval() 處理外部輸入',
      meaning: 'eval() 會執行任意 Python 運算式，攻擊者可藉此存取檔案或系統指令。'
    },
    {
      id: 'q_py_ch02_1', course: 'python',
      q: '🐍 [Ch02] 變數賦值 `a = [1, 2]; b = a` 的底層機制最接近哪種模型？',
      opts: ['把記憶體盒子完整複製一份給 b', '貼標籤模型：a 與 b 指向同一個 list 物件參考', 'b 變成唯讀常數', '自動轉成 tuple'],
      ans: 1,
      front: '[Ch02] Python 變數＝貼標籤模型',
      meaning: 'b = a 只是多貼一張標籤指向同一個 list，修改 b 也會影響 a。'
    },
    {
      id: 'q_py_ch02_2', course: 'python',
      q: '🐍 [Ch02] 為什麼讀寫檔案時強烈建議使用 `with open(..., encoding="utf-8") as f:`？',
      opts: ['執行速度會快 100 倍', '離開區塊自動關閉檔案資源且跨平台讀寫中文不亂碼', '可以自動加密檔案', '只有 with 才能讀文字檔'],
      ans: 1,
      front: '[Ch02] Context Manager 與 UTF-8',
      meaning: 'with 區塊離開時必定自動關閉檔案，指定 utf-8 則避免中文編碼錯誤。'
    },
    {
      id: 'q_py_ch02_3', course: 'python',
      q: '🐍 [Ch02] 比對浮點數計算結果（如 `0.1 + 0.2` 與 `0.3`）時，較安全的寫法是？',
      opts: ['直接用 == 比較', '使用 math.isclose()（或金額改用 Decimal / 整數分）', '先轉成布林值', '用 is 比較'],
      ans: 1,
      front: '[Ch02] 浮點數精度避雷',
      meaning: '二進位浮點數有微小誤差，應用 math.isclose() 或 Decimal 處理金額。'
    },
    {
      id: 'q_py_ch03_1', course: 'python',
      q: '🐍 [Ch03] Python 的 `for ... else:` 結構中，`else` 區塊什麼時候會執行？',
      opts: ['迴圈一次都沒執行時', '迴圈正常跑完且「沒有被 break 中斷」時', '每次迭代都會執行', '發生例外時'],
      ans: 1,
      front: '[Ch03] for ... else:（無 break 才進 else）',
      meaning: '常用於搜尋情境：找到就 break，整圈跑完沒找到就會進入 else。'
    },
    {
      id: 'q_py_ch03_2', course: 'python',
      q: '🐍 [Ch03] 迴圈中想「跳過本筆資料，繼續跑下一筆」，應使用哪個關鍵字？',
      opts: ['break', 'continue', 'pass', 'stop'],
      ans: 1,
      front: '[Ch03] continue vs break',
      meaning: 'continue 跳過本輪剩餘程式進入下一輪；break 則是直接結束整個迴圈。'
    },
    {
      id: 'q_py_ch03_3', course: 'python',
      q: '🐍 [Ch03] 想要同時取得清單元素的「編號（從 1 開始）」與「元素值」，最推薦的寫法是？',
      opts: ['for i, x in enumerate(items, start=1):', 'for i in range(items):', 'while items.hasNext():', 'for x in items.count():'],
      ans: 0,
      front: '[Ch03] enumerate(items, start=1)',
      meaning: 'enumerate() 直接產生 (索引, 元素) 配對，可讀性高且不易出錯。'
    },
    {
      id: 'q_py_ch04_1', course: 'python',
      q: '🐍 [Ch04] 判斷 `if x in my_set:` 相較於 `if x in my_list:` 的主要優勢是？',
      opts: ['set 的成員檢查平均為 O(1)，可大幅加速大量比對', 'set 會自動排序所有元素', 'list 不能用 in 運算子', 'set 佔用更少程式碼字元'],
      ans: 0,
      front: '[Ch04] Set 雜湊查找 O(1)',
      meaning: 'list 線性掃描為 O(n)，改用 set 雜湊查詢平均僅 O(1)。'
    },
    {
      id: 'q_py_ch04_2', course: 'python',
      q: '🐍 [Ch04] 讀取字典中可能不存在的鍵而不觸發 `KeyError`，應使用？',
      opts: ['d[key]', 'd.get(key, 預設值)', 'd.find(key)', 'd.index(key)'],
      ans: 1,
      front: '[Ch04] dict.get(key, default)',
      meaning: 'get() 在鍵不存在時回傳預設值，避免程式因 KeyError 中斷。'
    },
    {
      id: 'q_py_ch04_3', course: 'python',
      q: '🐍 [Ch04] 複製巢狀清單 `a = [1, [2, 3]]` 時，想讓內層清單也完全獨立互不影響，應使用？',
      opts: ['b = a', 'b = a.copy()', 'copy.deepcopy(a)', 'b = list(a)'],
      ans: 2,
      front: '[Ch04] 淺拷貝 vs copy.deepcopy()',
      meaning: 'a.copy() 只複製外層，內層仍共享；巢狀結構必須用 copy.deepcopy()。'
    },
    {
      id: 'q_py_ch05_1', course: 'python',
      q: '🐍 [Ch05] 為什麼 `def add(item, bag=[]):` 是一個經典地雷？',
      opts: ['list 不能當預設值', '預設的 [] 只建立一次，會跨次呼叫互相污染；應改用 bag=None', 'append 不能在函式裡用', '會導致語法錯誤'],
      ans: 1,
      front: '[Ch05] 避免可變預設參數（改用 None）',
      meaning: '可變物件作為預設參數只會在 def 時建立一次，標準寫法是預設 None 再於內部建新 list。'
    },
    {
      id: 'q_py_ch05_2', course: 'python',
      q: '🐍 [Ch05] 函式內只有 `print(x)` 而沒有 `return x`，呼叫端接收到的回傳值是？',
      opts: ['x 的值', 'None', '0', '空字串'],
      ans: 1,
      front: '[Ch05] print vs return',
      meaning: 'print 只印出給人看，未寫 return 的函式一律回傳 None。'
    },
    {
      id: 'q_py_ch05_3', course: 'python',
      q: '🐍 [Ch05] 在模組檔案底部加上 `if __name__ == "__main__":` 的主要目的是？',
      opts: ['讓程式跑更快', '確保測試或啟動碼只在直接執行該檔時運行，被 import 時不誤觸發', '自動匯出所有函式', '防止語法錯誤'],
      ans: 1,
      front: '[Ch05] __main__ 模組守衛',
      meaning: '讓檔案同時具備「可被他人 import 重用」與「可獨立執行測試」兩種用途。'
    },
    {
      id: 'q_py_ch06_1', course: 'python',
      q: '🐍 [Ch06] 單元測試的 3A 模式（Arrange / Act / Assert）代表哪三個步驟？',
      opts: ['安裝 / 執行 / 移除', '準備輸入資料 / 呼叫待測函式 / 驗證結果是否符合預期', '複製 / 貼上 / 存檔', '編譯 / 連結 / 除錯'],
      ans: 1,
      front: '[Ch06] 單元測試 3A 原則',
      meaning: 'Arrange 備妥測試案例、Act 呼叫目標函式、Assert 斷言輸出是否正確。'
    },
    {
      id: 'q_py_ch06_2', course: 'python',
      q: '🐍 [Ch06] 設計函式測試案例時，除了正常輸入（Happy Path）外，最關鍵要補測的是？',
      opts: ['只測一筆就好', '邊界值與異常輸入（空清單、0、負數、剛好等於門檻）', '把資料放大十倍即可', '測註解字數'],
      ans: 1,
      front: '[Ch06] 邊界條件測試案例',
      meaning: '大多數實務 Bug 都發生在空值、0、邊界剛好相等或格式異常的情境。'
    },
    {
      id: 'q_py_ch06_3', course: 'python',
      q: '🐍 [Ch06] 面對多步驟複雜問題（如自動分帳或區間排程），最建議的解題起手式是？',
      opts: ['直接從第一行硬寫到底', '先確認輸入輸出規格 → 畫流程圖拆步驟 → 分段實作與測試', '先寫美化輸出格式', '把全部變數設成全域變數'],
      ans: 1,
      front: '[Ch06] 需求 → 流程圖 → 實作三部曲',
      meaning: '先拆解問題與流程再動手寫程式，能大幅降低邏輯混亂與返工成本。'
    },
    {
      id: 'q_py_ch07_1', course: 'python',
      q: '🐍 [Ch07] 咖啡廳結帳時「先檢查全部品項庫存都足夠，才一次扣除」的設計原則稱作？',
      opts: ['隨機扣款', '交易原子性（All-or-Nothing），防止扣到一半缺貨造成錯帳', '無限重試', '淺拷貝'],
      ans: 1,
      front: '[Ch07] 交易原子性（All-or-Nothing）',
      meaning: '驗證與核銷分離，確保要嘛整筆成功、要嘛完全不動庫存。'
    },
    {
      id: 'q_py_ch07_2', course: 'python',
      q: '🐍 [Ch07] 三層功能分解中，把「計算優惠金額」做成不改庫存的純函式有什麼好處？',
      opts: ['可重複試算且單元測試極簡單，不會誤扣點數或庫存', '不需要傳任何參數', '只能處理整數', '執行時自動存檔'],
      ans: 0,
      front: '[Ch07] 計算與副作用分離',
      meaning: '純函式只依輸入回傳結果，方便購物車預覽試算與獨立測試。'
    },
    {
      id: 'q_py_ch07_3', course: 'python',
      q: '🐍 [Ch07] 設計多層子系統時，最底層葉子函式最應該遵守哪項原則？',
      opts: ['越長越好，全部寫一起', '單一職責：只做好一件事、輸入輸出明確', '直接依賴多個全域變數', '每顆函式都自己印收據'],
      ans: 1,
      front: '[Ch07] 單一職責與模組化',
      meaning: '單一職責的葉子函式好讀、好測、好抽換，修改單一規則不會波及全系統。'
    },
    {
      id: 'q_py_ch08_1', course: 'python',
      q: '🐍 [Ch08] 想讓 `item.price` 像屬性一樣好讀寫，又能擋下負數設定，最適合用？',
      opts: ['全域常數', '@property 與 @price.setter 封裝防呆', 'tuple 打包', '字串切片'],
      ans: 1,
      front: '[Ch08] @property 封裝與資料驗證',
      meaning: '透過 setter 攔截不合法的賦值，將資料正確性保護鎖在類別內部。'
    },
    {
      id: 'q_py_ch08_2', course: 'python',
      q: '🐍 [Ch08] 咖啡廳「擁有」庫存物件（Has-A）時，為什麼建議優先用組合而非繼承？',
      opts: ['Python 不支援繼承', '組合耦合度更低、職責更清楚且更容易替換元件', '繼承不能寫方法', '組合不需要 __init__'],
      ans: 1,
      front: '[Ch08] 優先組合（Has-A）勝於繼承（Is-A）',
      meaning: '只有在明確屬於「是一種」關係時才用繼承，否則組合更具彈性。'
    },
    {
      id: 'q_py_ch08_3', course: 'python',
      q: '🐍 [Ch08] 多種優惠券各自實作同名 `apply(subtotal)` 方法，讓結帳免寫一堆 `if/elif`，這是？',
      opts: ['多型（Polymorphism）', '全域狀態', '淺拷貝', '遞迴'],
      ans: 0,
      front: '[Ch08] 多型與開放封閉原則（OCP）',
      meaning: '新增優惠券只需新增類別，不必修改既有的結帳主流程。'
    },
    {
      id: 'q_py_ch09_1', course: 'python',
      q: '🐍 [Ch09] 為什麼 `OrderItem` 要記錄結帳當下的 `unit_price` 而不是日後再查最新菜單？',
      opts: ['保留歷史成交快照，避免日後調價改壞過去的收據與營收', '菜單無法被查詢', '為了多佔記憶體', 'dataclass 強制要求'],
      ans: 0,
      front: '[Ch09] 歷史成交快照設計',
      meaning: '歷史訂單屬於不可變事實紀錄，必須與會變動的最新商品價格脫鉤。'
    },
    {
      id: 'q_py_ch09_2', course: 'python',
      q: '🐍 [Ch09] 沒輸入優惠碼時回傳預設折 0 元的 `Coupon()` 而非 `None`，這種設計技巧是？',
      opts: ['空物件模式（Null Object Pattern）', '無窮迴圈模式', '暴力搜尋模式', '深拷貝模式'],
      ans: 0,
      front: '[Ch09] 空物件模式（Null Object）',
      meaning: '用無害的預設物件取代 None，消除四處散落的 if coupon is not None 判斷。'
    },
    {
      id: 'q_py_ch09_3', course: 'python',
      q: '🐍 [Ch09] 從函式版（Ch 07）重構為 OOP 版（Ch 09）時，確保沒改壞商業規則的最佳依據是？',
      opts: ['靠印象檢查', '用同一套自動化單元與整合測試驗證所有商業規則全過綠燈', '刪掉舊測試重寫', '先上線再看報錯'],
      ans: 1,
      front: '[Ch09] 重構的測試安全網',
      meaning: '測試驗證的是外部商業行為，只要測試全綠燈就代表重構維持等價正確性。'
    },
    {
      id: 'q_py_ch10_1', course: 'python',
      q: '🐍 [Ch10] 匯出中文 CSV 讓 Windows Excel 直接雙擊開啟不亂碼，應設定哪種編碼？',
      opts: ['ascii', 'utf-8-sig（並搭配 newline=""）', 'latin-1', '不指定編碼'],
      ans: 1,
      front: '[Ch10] CSV 匯出 utf-8-sig 避雷',
      meaning: 'utf-8-sig 帶 BOM 標記可讓 Excel 正確辨識中文，newline="" 避免空白隔行。'
    },
    {
      id: 'q_py_ch10_2', course: 'python',
      q: '🐍 [Ch10] 使用 `requests.get(url)` 串接外部 API 時，為何務必加上 `timeout` 參數？',
      opts: ['不加會語法錯誤', '避免遠端伺服器無回應時程式永遠卡死不釋放資源', '可以免費提速', '用來驗證 API Key'],
      ans: 1,
      front: '[Ch10] HTTP 請求必設 timeout',
      meaning: 'requests 預設無逾時上限，實務上一定要設 timeout 並處理 Timeout 例外。'
    },
    {
      id: 'q_py_ch10_3', course: 'python',
      q: '🐍 [Ch10] 呼叫 REST API 收到 `response.status_code == 404` 與 `503` 分別代表？',
      opts: ['都代表成功', '404 找不到資源（路徑錯）；503 伺服器暫時過載或維護中', '都是帳密錯', '都是 JSON 解析錯'],
      ans: 1,
      front: '[Ch10] HTTP 狀態碼判讀',
      meaning: '4xx 為請求端問題，5xx 為伺服器端問題，503 常可配合短暫退避重試。'
    },
    {
      id: 'q_py_ch11_1', course: 'python',
      q: '🐍 [Ch11] 處理百萬筆數值轉換時，NumPy 陣列運算比純 Python `for` 迴圈快非常多的主因是？',
      opts: ['NumPy 會自動略過一半資料', '連續記憶體與底層向量化（Vectorization）批次運算', 'for 迴圈不能算浮點數', 'NumPy 不用佔記憶體'],
      ans: 1,
      front: '[Ch11] NumPy 向量化加速',
      meaning: '向量化將大量重複運算交給連續記憶體底層批次執行，快數十倍且語法更精簡。'
    },
    {
      id: 'q_py_ch11_2', course: 'python',
      q: '🐍 [Ch11] 在 Pandas 中計算「各商品分類（category）的營收總和（revenue）」，最精簡寫法是？',
      opts: ['df.groupby("category")["revenue"].sum()', 'df.sort("category").sum()', 'df.dropna("revenue")', 'df.merge("category")'],
      ans: 0,
      front: '[Ch11] Pandas groupby() 分組聚合',
      meaning: 'groupby() 搭配 sum / mean / count 可一行完成樞紐分組統計。'
    },
    {
      id: 'q_py_ch11_3', course: 'python',
      q: '🐍 [Ch11] 用 Matplotlib 繪製多張子圖儀表板時，最推薦的標準起手式是？',
      opts: ['fig, axes = plt.subplots(1, 2) 物件導向 API', '用 print() 畫長條圖', '手動截圖拼貼', '轉成 TXT 檔'],
      ans: 0,
      front: '[Ch11] Matplotlib fig, axes 物件導向繪圖',
      meaning: '明確操作 fig 與每個 ax 物件可精準控制標題、版面與高解析 savefig。'
    },
    {
      id: 'q_py_ch12_1', course: 'python',
      q: '🐍 [Ch12] 管理 Gemini API Key 最安全的做法是？',
      opts: ['直接寫死在程式碼並上傳 GitHub', '放進 .env、將 .env 加入 .gitignore，並用 os.getenv() 讀取', '寫在註解裡', '把金鑰改名成 my_key'],
      ans: 1,
      front: '[Ch12] .env + .gitignore 金鑰防護',
      meaning: '機密金鑰絕不能進版控，應透過環境變數注入，外洩即刻撤銷。'
    },
    {
      id: 'q_py_ch12_2', course: 'python',
      q: '🐍 [Ch12] 開啟 Structured JSON Output 後，為何仍必須在寫入系統前加上 Python 驗證防線？',
      opts: ['JSON 不能被 Python 讀取', '格式合法不代表內容無幻覺，仍需過濾無效品項、異常數量與 Prompt Injection', '為了拖慢執行速度', 'AI 不會回傳中文字'],
      ans: 1,
      front: '[Ch12] LLM 理解 + Python 驗證黃金分工',
      meaning: 'AI 負責語意解析，商業規則、白名單、扣款與權限永遠由確定的 Python 程式碼把關。'
    },
    {
      id: 'q_py_ch12_3', course: 'python',
      q: '🐍 [Ch12] 如何替呼叫付費 AI API 的程式撰寫 0 費用、毫秒跑完且可測幻覺的單元測試？',
      opts: ['每次都真打線上付費 API', '用依賴注入傳入 parse_fn，測試時換成可控的 Mock 假函式', 'AI 程式無法做測試', '拔掉網路線測試'],
      ans: 1,
      front: '[Ch12] 依賴注入 + Mock 單元測試',
      meaning: '將外部 API 呼叫抽成可替換依賴，測試時注入假函式即可穩定驗證正常與異常情境。'
    },
    // Japanese
    {
      id: 'q_jp_1', course: 'japanese',
      q: '🇯🇵 晚上跟日本朋友「見面打招呼」時，應該說哪一句？',
      opts: ['おやすみなさい', 'こんばんは', 'おはよう', 'さようなら'],
      ans: 1,
      front: 'こんばんは (Konbanwa)',
      meaning: '晚安（晚上見面問候）；睡前道別才說 おやすみなさい。',
      audioText: 'こんばんは。',
      langCode: 'ja-JP'
    },
    {
      id: 'q_jp_2', course: 'japanese',
      q: '🇯🇵 在日本餐廳指著菜單點餐「我要這個，麻煩了」，最自然的說法是？',
      opts: ['これをお願いします', 'いくらですか', 'どこですか', 'わかりません'],
      ans: 0,
      front: 'これをお願いします (Kore o onegaishimasu)',
      meaning: '麻煩給我這個（餐廳點餐萬用句）。',
      audioText: 'これをお願いします',
      langCode: 'ja-JP'
    },
    {
      id: 'q_jp_3', course: 'japanese',
      q: '🇯🇵 在日本超商結帳時，店員問需要塑膠袋嗎，想回「不用，謝謝」可以說？',
      opts: ['ください', '大丈夫です (だいじょうぶです)', 'おいしいです', 'はじめまして'],
      ans: 1,
      front: '大丈夫です (Daijōbu desu)',
      meaning: '沒關係／不用了（超商婉拒袋子、加熱或集點卡超好用）。',
      audioText: '大丈夫です',
      langCode: 'ja-JP'
    },
    {
      id: 'q_jp_4', course: 'japanese',
      q: '🇯🇵 聽不懂日本人講太快，想禮貌請對方「再說慢一點」，應該說？',
      opts: ['もう少（すこ）しゆっくりお願いします', 'お会計お願いします', '写真を撮ってもいいですか', '駅はどこですか'],
      ans: 0,
      front: 'もう少しゆっくりお願いします',
      meaning: '請再說慢一點（Mō sukoshi yukkuri onegaishimasu）。',
      audioText: 'もう少しゆっくりお願いします',
      langCode: 'ja-JP'
    },
    {
      id: 'q_jp_5', course: 'japanese',
      q: '🇯🇵 想問路人「請問洗手間在哪裡？」，下列哪句正確？',
      opts: ['トイレはいくらですか', 'トイレはどこですか', 'トイレをお願いします', 'トイレが好きです'],
      ans: 1,
      front: 'トイレはどこですか (Toire wa doko desu ka)',
      meaning: '請問洗手間在哪裡？（〜はどこですか = ～在哪裡？）',
      audioText: 'トイレはどこですか',
      langCode: 'ja-JP'
    },
    // Korean
    {
      id: 'q_kr_1', course: 'korean',
      q: '🇰🇷 韓文母音「우유」的意思與讀音是什麼？',
      opts: ['小黃瓜 (o-i)', '牛奶 (u-yu)', '狐狸 (yeo-u)', '咖啡 (keo-pi)'],
      ans: 1,
      front: '우유 (u-yu)',
      meaning: '牛奶（ㅇ 不發音 + ㅜ(u) + ㅇ + ㅠ(yu)）。',
      audioText: '우유',
      langCode: 'ko-KR'
    },
    {
      id: 'q_kr_2', course: 'korean',
      q: '🇰🇷 韓文「한국어（韓語）」因為連音法則（연음），實際上怎麼唸？',
      opts: ['한-국-어 (han-guk-eo)', '한-구-거 (han-gu-geo)', '하-누-거 (ha-nu-geo)', '한-구-어 (han-gu-eo)'],
      ans: 1,
      front: '한국어 ➔ [한구거] (han-gu-geo)',
      meaning: '收尾音 ㄱ 遇到後面無聲圓圈 ㅇ，會往右連過去發音！',
      audioText: '한국어',
      langCode: 'ko-KR'
    },
    {
      id: 'q_kr_3', course: 'korean',
      q: '🇰🇷 在餐廳吃完飯準備離開，對「留在店裡的老闆」道別該說哪一句？',
      opts: ['안녕히 가세요（請慢走）', '안녕히 계세요（請留步）', '안녕하세요（你好）', '죄송합니다（對不起）'],
      ans: 1,
      front: '안녕히 계세요 (Annyeonghi gyeseyo)',
      meaning: '再見（對留下來的人說「請留步」；對離開的人說 안녕히 가세요）。',
      audioText: '안녕히 계세요',
      langCode: 'ko-KR'
    },
    {
      id: 'q_kr_4', course: 'korean',
      q: '🇰🇷 在首爾餐廳點餐時，想請老闆「做不要太辣」，應該說？',
      opts: ['이거 주세요', '덜 맵게 해 주세요', '얼마예요?', '카드 돼요?'],
      ans: 1,
      front: '덜 맵게 해 주세요 (Deol maepge hae juseyo)',
      meaning: '請幫我做不要太辣（韓國旅遊點餐必備神句！）。',
      audioText: '덜 맵게 해 주세요',
      langCode: 'ko-KR'
    },
    {
      id: 'q_kr_5', course: 'korean',
      q: '🇰🇷 逛街買東西時想問「這個多少錢？」，要說哪一句？',
      opts: ['화장실 어디예요?', '얼마예요?', '감사합니다', '저는 대만 사람이에요'],
      ans: 1,
      front: '얼마예요? (Eolmayeyo?)',
      meaning: '多少錢？（搭配 이거 얼마예요? = 這個多少錢？）',
      audioText: '얼마예요?',
      langCode: 'ko-KR'
    },
    // InfoSec
    {
      id: 'q_sec_1', course: 'infosec',
      q: '🛡️ 在資訊安全 CIA 三要素中，確保資料「不會被未經授權竄改」的是哪一項？',
      opts: ['機密性 (Confidentiality)', '完整性 (Integrity)', '可用性 (Availability)', '不可否認性 (Non-repudiation)'],
      ans: 1,
      front: 'CIA 三要素：完整性 (Integrity)',
      meaning: '確保資料在傳輸與儲存過程中不被未授權修改或破壞（常用雜湊 / HMAC / 數位簽章保護）。'
    },
    {
      id: 'q_sec_2', course: 'infosec',
      q: '🛡️ 儲存使用者密碼時，下列哪一種做法最符合現代安全標準？',
      opts: ['使用 AES-ECB 加密', '直接用 MD5 雜湊', '加鹽 (Salt) 後使用 Argon2id / bcrypt', '用 Base64 編碼'],
      ans: 2,
      front: '密碼儲存：Salt + Argon2id / bcrypt',
      meaning: '密碼應使用慢速、抗 GPU/ASIC 的專用雜湊演算法（Argon2id）並搭配唯一鹽值，切勿使用 MD5 或可逆編碼。'
    },
    {
      id: 'q_sec_3', course: 'infosec',
      q: '🛡️ 防止 SQL Injection（SQL 注入）最根本且有效的防禦方式是？',
      opts: ['只做前端 JavaScript 驗證', '使用參數化查詢 (Parameterized Query / Prepared Statement)', '把錯誤訊息隱藏起來', '改用 HTTPS'],
      ans: 1,
      front: 'SQL Injection 防禦：參數化查詢',
      meaning: 'Parameterized Query 將 SQL 指令結構與使用者資料徹底分離，讓輸入永遠不會被當作程式碼執行。'
    },
    {
      id: 'q_sec_4', course: 'infosec',
      q: '🛡️ 零信任架構（Zero Trust, NIST SP 800-207）的核心原則是什麼？',
      opts: ['內網一律信任、只防外網', '永不信任，永遠驗證（Never Trust, Always Verify）', '所有系統離線運作', '只要有防火牆就足夠'],
      ans: 1,
      front: 'Zero Trust 核心：Never Trust, Always Verify',
      meaning: '不論請求來自內網或外網，每次存取都必須驗證身分、裝置狀態與最小權限。'
    },
    {
      id: 'q_sec_5', course: 'infosec',
      q: '🛡️ 在 LLM / Agentic AI 應用中，攻擊者在外部網頁藏入惡意指令誘使 AI 洩漏資料，稱為什麼攻擊？',
      opts: ['間接提示詞注入 (Indirect Prompt Injection)', '緩衝區溢位 (Buffer Overflow)', 'ARP 欺騙', 'DNS 放大攻擊'],
      ans: 0,
      front: 'Indirect Prompt Injection（間接提示詞注入）',
      meaning: '攻擊者把惡意指令藏在文件、網頁或郵件中，當 LLM 讀取外部內容時誤把資料當作指令執行。'
    },
    // Quantum
    {
      id: 'q_qc_1', course: 'quantum',
      q: '⚛️ 若一個量子位元處於疊加態 |ψ⟩ = α|0⟩ + β|1⟩，則機率幅 α、β 必須滿足什麼條件？',
      opts: ['α + β = 1', '|α|² + |β|² = 1', 'α × β = 1', 'α = β = 1'],
      ans: 1,
      front: '量子態歸一化條件：|α|² + |β|² = 1',
      meaning: '測量得到 |0⟩ 的機率為 |α|²，得到 |1⟩ 的機率為 |β|²，總機率必為 1。'
    },
    {
      id: 'q_qc_2', course: 'quantum',
      q: '⚛️ 哪一個單量子閘能把基底態 |0⟩ 變成均勻疊加態 |+⟩ = (|0⟩ + |1⟩)/√2？',
      opts: ['Pauli-X 閘', 'Hadamard (H) 閘', 'Pauli-Z 閘', 'CNOT 閘'],
      ans: 1,
      front: 'Hadamard (H) 閘',
      meaning: 'H 閘是製造疊加態與量子干涉的核心閘，可將 |0⟩ 映射為 |+⟩、|1⟩ 映射為 |-⟩。'
    },
    {
      id: 'q_qc_3', course: 'quantum',
      q: '⚛️ 哪一個經典量子演算法能在多項式時間內分解大整數，進而威脅現行的 RSA 加密？',
      opts: ['Grover 演算法', 'Shor 演算法', 'Deutsch-Jozsa 演算法', 'VQE 演算法'],
      ans: 1,
      front: 'Shor 演算法（指數加速質因數分解）',
      meaning: 'Shor 演算法利用 QFT 找週期，可有效破解 RSA/ECC，推動全球遷移至 NIST 後量子密碼（PQC）。'
    },
    {
      id: 'q_qc_4', course: 'quantum',
      q: '⚛️ 在無結構資料庫中搜尋 N 筆資料，Grover 演算法的時間複雜度為何？',
      opts: ['O(1)', 'O(log N)', 'O(√N)', 'O(N)'],
      ans: 2,
      front: 'Grover 搜尋：O(√N) 二次加速',
      meaning: '相較古典演算法的 O(N)，Grover 演算法透過振幅放大提供二次方加速，但需注意過度旋轉陷阱。'
    },
    {
      id: 'q_qc_5', course: 'quantum',
      q: '⚛️ 為什麼不能直接把量子位元「複製貼上」來做傳統備份？',
      opts: ['因為量子電腦記憶體太小', '受限於不可複製定理 (No-Cloning Theorem)', '因為沒有 CNOT 閘', '因為退相干太慢'],
      ans: 1,
      front: 'No-Cloning Theorem（不可複製定理）',
      meaning: '量子力學的線性與么正性禁止複製任意未知量子態，因此量子錯誤更正需改用糾纏編碼與症候群測量。'
    }
  ];

  // ===== Storage Helpers =====
  function loadData() {
    const empty = { completedUnits: {}, bookmarkedUnits: {}, unfamiliarItems: [] };
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return empty;
      const p = JSON.parse(raw);
      return {
        completedUnits: p.completedUnits && typeof p.completedUnits === 'object' ? p.completedUnits : {},
        bookmarkedUnits: p.bookmarkedUnits && typeof p.bookmarkedUnits === 'object' ? p.bookmarkedUnits : {},
        unfamiliarItems: Array.isArray(p.unfamiliarItems) ? p.unfamiliarItems : []
      };
    } catch (_) {
      return empty;
    }
  }

  function saveData(data) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
    } catch (_) {}
  }

  function escapeHtml(str) {
    return String(str || '').replace(/[&<>"']/g, (c) => ({
      '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
    }[c]));
  }

  function getTotalUnits() {
    return COURSES.reduce((acc, c) => acc + c.units.length, 0);
  }

  const PY_PROGRESS_KEY = 'nlh_py_chapter_progress_v1';

  function getPythonChapterProgress(unit) {
    const file = (unit && unit.path ? unit.path.split('/').pop() : '').trim();
    const fallbackTotal = (unit && unit.slides) || 20;
    try {
      const all = JSON.parse(localStorage.getItem(PY_PROGRESS_KEY) || '{}');
      const rec = all && all[file];
      if (rec && typeof rec === 'object' && rec.totalInteractive > 0) {
        const doneSlides = Number(rec.doneSlides || 0);
        const totalSlides = Number(rec.totalSlides || fallbackTotal);
        const rawPct = Math.max(0, Math.min(100, Number(rec.rawPct || 0)));
        const activePct = typeof rec.activePct === 'number'
          ? Math.max(0, Math.min(100, rec.activePct))
          : rawPct;
        const score100 = Math.max(0, Math.min(100, Number(rec.score100 || 0)));
        const completed = typeof rec.completed === 'boolean' ? rec.completed : (score100 >= 80 && activePct >= 70);
        const perfect = typeof rec.perfect === 'boolean' ? rec.perfect : (completed && score100 >= 100);
        const started = doneSlides > 0 || Number(rec.doneTotal || 0) > 0;
        return { started, completed, perfect, score100, rawPct, activePct, doneSlides, totalSlides, pct: score100, hasExact: true };
      }
    } catch (_) {}
    // Fallback for chapters visited before PY_PROGRESS_KEY existed (never marks 100% from page-flipping alone)
    try {
      const rawArr = JSON.parse(localStorage.getItem('nlh_py_interact_v1_' + file) || '[]');
      if (Array.isArray(rawArr) && rawArr.length > 0) {
        const slideSet = new Set(rawArr.filter((x) => typeof x === 'string' && x.startsWith('slide-')));
        const activeCount = rawArr.filter((x) => typeof x === 'string' && !x.startsWith('slide-')).length;
        const doneSlides = Math.min(fallbackTotal, slideSet.size);
        const readPart = Math.round((doneSlides / fallbackTotal) * 20);
        const activeEst = Math.min(75, activeCount * 3);
        const pct = Math.min(95, readPart + activeEst);
        return {
          started: true,
          completed: false,
          perfect: false,
          score100: pct,
          rawPct: pct,
          activePct: activeCount > 0 ? activeEst : 0,
          doneSlides,
          totalSlides: fallbackTotal,
          pct,
          hasExact: false
        };
      }
    } catch (_) {}
    return {
      started: false,
      completed: false,
      perfect: false,
      score100: 0,
      rawPct: 0,
      activePct: 0,
      doneSlides: 0,
      totalSlides: fallbackTotal,
      pct: 0,
      hasExact: false
    };
  }

  function isUnitCompleted(data, courseId, unit) {
    if (courseId === 'python') return getPythonChapterProgress(unit).completed;
    return !!data.completedUnits[unit.id];
  }

  function getCourseStats(data, courseId) {
    const c = COURSES.find((x) => x.id === courseId);
    if (!c) return { done: 0, total: 0, pct: 0 };
    const done = c.units.filter((u) => isUnitCompleted(data, c.id, u)).length;
    return { done, total: c.units.length, pct: Math.round((done / c.units.length) * 100) };
  }

  function getOverallStats(data) {
    const total = getTotalUnits();
    let done = 0;
    COURSES.forEach((c) => {
      done += c.units.filter((u) => isUnitCompleted(data, c.id, u)).length;
    });
    const bookmarkedUnitCount = Object.keys(data.bookmarkedUnits).filter((k) => data.bookmarkedUnits[k]).length;
    const unfamiliarCount = data.unfamiliarItems.length + bookmarkedUnitCount;
    return { done, total, pct: total ? Math.round((done / total) * 100) : 0, unfamiliarCount, bookmarkedUnitCount };
  }

  function findUnitById(unitId) {
    for (const c of COURSES) {
      const u = c.units.find((x) => x.id === unitId);
      if (u) return { course: c, unit: u };
    }
    return null;
  }

  function inferUnitIdFromHref(href) {
    if (!href) return null;
    const m = href.match(/(py\d{2}|sec0[1-5]|qc0[1-5]|jp0[1-5]|kr0[1-5])/i);
    return m ? m[1].toLowerCase() : null;
  }

  // ===== Toast =====
  let toastEl = null;
  let toastTimer = null;
  function showToast(msg) {
    if (!toastEl) {
      toastEl = document.createElement('div');
      toastEl.className = 'st-toast';
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = msg;
    toastEl.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove('show'), 2300);
  }

  // ===== Audio Helper for Practice Cards =====
  function playPracticeAudio(item) {
    if (!item || !item.audioText) return;
    const text = item.audioText;
    // Try pre-generated MP3 map if on slide page
    const map = item.course === 'japanese' ? window.JP_AUDIO_MAP : (item.course === 'korean' ? window.KR_AUDIO_MAP : null);
    if (map && map[text]) {
      try {
        const audio = new Audio('../audio/' + map[text]);
        audio.play().catch(() => {});
        return;
      } catch (_) {}
    }
    if ('speechSynthesis' in window) {
      try {
        window.speechSynthesis.cancel();
        const utt = new SpeechSynthesisUtterance(text);
        utt.lang = item.langCode || (item.course === 'japanese' ? 'ja-JP' : 'ko-KR');
        utt.rate = 0.9;
        window.speechSynthesis.speak(utt);
      } catch (_) {}
    }
  }

  // ===== Styles =====
  function injectStyles() {
    if (document.getElementById('nlh-study-tracker-style')) return;
    const style = document.createElement('style');
    style.id = 'nlh-study-tracker-style';
    style.textContent = `
      .st-toast {
        position: fixed; bottom: 24px; left: 50%; transform: translateX(-50%) translateY(16px);
        z-index: 10050; opacity: 0; pointer-events: none;
        background: #1e293b; color: #fde047;
        border: 2px solid #fde047; border-radius: 12px;
        padding: 0.58rem 1.15rem; font-size: 0.88rem; font-weight: 800;
        box-shadow: 4px 4px 0 rgba(15,23,42,0.4);
        transition: opacity 0.2s ease, transform 0.2s ease;
        font-family: 'M PLUS Rounded 1c', 'Noto Sans TC', sans-serif;
      }
      .st-toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }

      /* Nav badge */
      .st-nav-badge {
        display: inline-flex; align-items: center; justify-content: center;
        min-width: 20px; height: 20px; padding: 0 5px;
        border-radius: 999px; background: #fde047; color: #1e293b;
        border: 1.5px solid #1e293b; font-size: 0.72rem; font-weight: 800;
        line-height: 1;
      }
      .st-nav-badge.zero { background: #e2e8f0; color: #64748b; border-color: #94a3b8; }

      /* Inline Progress Dashboard Banner */
      .st-dash {
        background: #ffffff;
        border: 2.5px solid #1e293b;
        border-radius: 16px;
        padding: 1.05rem 1.25rem;
        margin-bottom: 1.5rem;
        box-shadow: 5px 5px 0 #1e293b;
        display: flex;
        flex-direction: column;
        gap: 0.85rem;
      }
      .st-dash-top {
        display: flex; align-items: center; justify-content: space-between;
        gap: 1rem; flex-wrap: wrap;
      }
      .st-dash-title {
        font-size: 1rem; font-weight: 800; color: #1e293b;
        display: flex; align-items: center; gap: 0.5rem; flex-wrap: wrap;
      }
      .st-dash-pct {
        padding: 0.14rem 0.6rem; border-radius: 999px;
        background: #dcfce7; color: #166534; border: 1.5px solid #16a34a;
        font-size: 0.8rem; font-weight: 800;
      }
      .st-dash-actions {
        display: flex; align-items: center; gap: 0.5rem; flex-wrap: wrap;
      }
      .st-pill-btn {
        font-family: inherit; cursor: pointer;
        display: inline-flex; align-items: center; gap: 0.35rem;
        padding: 0.38rem 0.82rem; border-radius: 10px;
        font-size: 0.84rem; font-weight: 800;
        border: 2px solid #1e293b; background: #fff; color: #1e293b;
        box-shadow: 2px 2px 0 #1e293b;
        transition: transform 0.12s ease, background 0.12s ease;
      }
      .st-pill-btn:hover { transform: translate(-1px, -1px); background: #fef9c3; }
      .st-pill-btn.accent { background: #fef08a; }
      .st-pill-btn.primary { background: #4f46e5; color: #fff; }
      .st-pill-btn.primary:hover { background: #3730a3; }

      .st-bar-track {
        width: 100%; height: 14px; border-radius: 999px;
        background: #f1f5f9; border: 2px solid #1e293b; overflow: hidden;
      }
      .st-bar-fill {
        height: 100%; width: 0%;
        background: linear-gradient(90deg, #22c55e, #10b981);
        transition: width 0.25s ease;
      }
      .st-course-pills {
        display: flex; flex-wrap: wrap; gap: 0.5rem;
      }
      .st-mini-stat {
        font-size: 0.78rem; font-weight: 800; color: #334155;
        background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 999px;
        padding: 0.18rem 0.65rem;
      }

      /* Unit Card Check / Bookmark Controls (Index pages) */
      .st-unit-controls {
        display: flex; align-items: center; gap: 0.45rem;
        margin-top: 0.55rem; flex-wrap: wrap;
      }
      .st-toggle-chip {
        font-family: inherit; cursor: pointer;
        display: inline-flex; align-items: center; gap: 0.28rem;
        padding: 0.24rem 0.62rem; border-radius: 8px;
        font-size: 0.78rem; font-weight: 800;
        border: 1.8px solid #94a3b8; background: #f8fafc; color: #475569;
        transition: all 0.12s ease;
      }
      .st-toggle-chip:hover { border-color: #1e293b; background: #fef9c3; color: #1e293b; }
      .st-toggle-chip.done {
        background: #dcfce7; border-color: #16a34a; color: #166534;
      }
      .st-toggle-chip.marked {
        background: #fef3c7; border-color: #d97706; color: #b45309;
      }

      /* Auto Chapter Learning Progress Block (Python Index Cards) */
      .st-py-progress {
        margin-top: 0.65rem;
        padding: 0.55rem 0.7rem;
        border-radius: 10px;
        background: #f8fafc;
        border: 1.5px solid #cbd5e1;
        display: flex;
        flex-direction: column;
        gap: 0.42rem;
      }
      .st-py-progress.is-done {
        background: #f0fdf4;
        border-color: #86efac;
      }
      .st-py-progress.is-perfect {
        background: #fefce8;
        border-color: #facc15;
      }
      .st-py-prog-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.5rem;
        flex-wrap: wrap;
        font-size: 0.78rem;
        font-weight: 800;
      }
      .st-py-status {
        display: inline-flex;
        align-items: center;
        gap: 0.25rem;
        padding: 0.14rem 0.52rem;
        border-radius: 999px;
        font-size: 0.75rem;
        font-weight: 800;
        background: #e2e8f0;
        color: #475569;
      }
      .st-py-status.in-prog {
        background: #dbeafe;
        color: #1d4ed8;
      }
      .st-py-status.done {
        background: #dcfce7;
        color: #15803d;
      }
      .st-py-status.perfect {
        background: #fef08a;
        color: #854d0e;
      }
      .st-py-meta {
        font-size: 0.74rem;
        font-weight: 700;
        color: #64748b;
      }
      .st-py-bar {
        width: 100%;
        height: 7px;
        border-radius: 999px;
        background: #e2e8f0;
        overflow: hidden;
      }
      .st-py-bar-fill {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #3b82f6, #06b6d4);
        transition: width 0.25s ease;
      }
      .st-py-progress.is-done .st-py-bar-fill {
        background: linear-gradient(90deg, #22c55e, #10b981);
      }
      .st-py-progress.is-perfect .st-py-bar-fill {
        background: linear-gradient(90deg, #f59e0b, #eab308);
      }

      /* Hub compact unit row checkbox & star */
      .st-hub-row-btns {
        display: inline-flex; align-items: center; gap: 0.28rem; flex-shrink: 0; margin-right: 0.25rem;
      }
      .st-icon-btn {
        font-family: inherit; cursor: pointer;
        width: 26px; height: 26px; border-radius: 7px;
        display: inline-flex; align-items: center; justify-content: center;
        font-size: 0.78rem; line-height: 1;
        border: 1.5px solid #cbd5e1; background: #fff; color: #64748b;
        transition: all 0.12s ease;
      }
      .st-icon-btn:hover { border-color: #1e293b; background: #fef9c3; transform: scale(1.06); }
      .st-icon-btn.done { background: #dcfce7; border-color: #16a34a; color: #166534; }
      .st-icon-btn.marked { background: #fef08a; border-color: #d97706; color: #b45309; }

      /* Slide deck sentence bookmark button */
      .st-bm-btn {
        font-family: inherit; cursor: pointer;
        padding: 0.18rem 0.48rem; border-radius: 7px;
        font-size: 0.74rem; font-weight: 800;
        border: 1.8px solid #1e293b; background: #ffffff; color: #475569;
        box-shadow: 1.5px 1.5px 0 #1e293b;
        transition: transform 0.1s ease, background 0.1s ease;
        white-space: nowrap;
      }
      .st-bm-btn:hover { background: #fef9c3; transform: translateY(-1px); }
      .st-bm-btn.marked { background: #fde047; color: #1e293b; }

      /* Modal */
      .st-backdrop {
        position: fixed; inset: 0; z-index: 10000;
        background: rgba(15, 23, 42, 0.64);
        backdrop-filter: blur(4px);
        display: none; align-items: center; justify-content: center;
        padding: 1rem;
      }
      .st-backdrop.open { display: flex; }
      .st-modal {
        width: 100%; max-width: 720px; max-height: 90vh;
        background: #fffdf7; color: #1e293b;
        border: 3px solid #1e293b; border-radius: 18px;
        box-shadow: 8px 8px 0 #1e293b;
        display: flex; flex-direction: column; overflow: hidden;
        font-family: 'M PLUS Rounded 1c', 'Noto Sans TC', 'Noto Sans KR', sans-serif;
      }
      .st-head {
        display: flex; align-items: center; justify-content: space-between; gap: 0.75rem;
        padding: 0.95rem 1.25rem;
        background: linear-gradient(135deg, #0f172a 0%, #312e81 55%, #4f46e5 100%);
        color: #fff; border-bottom: 2.5px solid #1e293b;
      }
      .st-head h3 { font-size: 1.12rem; font-weight: 800; margin: 0; }
      .st-close {
        width: 34px; height: 34px; border-radius: 9px; cursor: pointer;
        border: 2px solid #1e293b; background: #fff; color: #1e293b;
        font-weight: 800; font-size: 1rem; box-shadow: 2px 2px 0 #1e293b;
      }
      .st-close:hover { background: #fef9c3; }
      .st-tabs {
        display: flex; gap: 0.45rem; padding: 0.72rem 1.25rem 0;
        background: #f8fafc; border-bottom: 2px solid #e2e8f0; flex-wrap: wrap;
      }
      .st-tab {
        font-family: inherit; cursor: pointer;
        padding: 0.44rem 0.92rem; font-size: 0.88rem; font-weight: 800;
        border: 2px solid #1e293b; border-bottom: none;
        border-radius: 10px 10px 0 0; background: #e2e8f0; color: #475569;
        display: inline-flex; align-items: center; gap: 0.35rem;
      }
      .st-tab.active {
        background: #fffdf7; color: #1e293b;
        position: relative; top: 2px; padding-bottom: calc(0.44rem + 2px);
      }
      .st-body {
        padding: 1.15rem 1.25rem; overflow-y: auto;
        display: flex; flex-direction: column; gap: 1rem;
      }

      /* Flashcard Loop UI */
      .st-flashcard {
        background: #ffffff; border: 2.5px solid #1e293b; border-radius: 16px;
        padding: 1.35rem 1.4rem; box-shadow: 5px 5px 0 #1e293b;
        text-align: center;
      }
      .st-fc-meta {
        display: flex; align-items: center; justify-content: space-between;
        font-size: 0.8rem; font-weight: 800; color: #64748b; margin-bottom: 0.9rem;
      }
      .st-fc-front {
        font-size: 1.42rem; font-weight: 800; color: #1e293b; margin-bottom: 0.45rem; line-height: 1.4;
      }
      .st-fc-romaji {
        font-size: 0.92rem; font-weight: 700; color: #4f46e5; margin-bottom: 0.85rem;
      }
      .st-fc-answer {
        background: #f0fdf4; border: 2px dashed #16a34a; border-radius: 12px;
        padding: 0.85rem 1rem; margin: 0.85rem 0; text-align: left;
        font-size: 0.93rem; font-weight: 700; color: #166534;
      }
      .st-fc-btns {
        display: flex; gap: 0.65rem; justify-content: center; flex-wrap: wrap; margin-top: 1rem;
      }

      /* Unfamiliar List */
      .st-item-list { display: flex; flex-direction: column; gap: 0.55rem; }
      .st-item-row {
        display: flex; align-items: center; justify-content: space-between; gap: 0.75rem;
        background: #fff; border: 2px solid #cbd5e1; border-radius: 12px;
        padding: 0.65rem 0.85rem;
      }
      .st-item-main { min-width: 0; flex: 1; }
      .st-item-title { font-size: 0.93rem; font-weight: 800; color: #1e293b; }
      .st-item-sub { font-size: 0.8rem; font-weight: 600; color: #64748b; margin-top: 0.12rem; }
      .st-item-actions { display: flex; gap: 0.4rem; flex-shrink: 0; }

      /* Quiz UI */
      .st-quiz-filter {
        display: flex; gap: 0.45rem; flex-wrap: wrap;
      }
      .st-qf-btn {
        font-family: inherit; cursor: pointer;
        padding: 0.3rem 0.75rem; border-radius: 999px;
        font-size: 0.82rem; font-weight: 800;
        border: 2px solid #1e293b; background: #fff; color: #1e293b;
      }
      .st-qf-btn.active { background: #1e293b; color: #fde047; }
      .st-quiz-card {
        background: #fff; border: 2.5px solid #1e293b; border-radius: 16px;
        padding: 1.25rem 1.35rem; box-shadow: 5px 5px 0 #1e293b;
      }
      .st-quiz-q { font-size: 1.05rem; font-weight: 800; margin-bottom: 0.9rem; line-height: 1.5; }
      .st-quiz-opts { display: grid; grid-template-columns: 1fr; gap: 0.55rem; }
      .st-quiz-opt {
        font-family: inherit; cursor: pointer; text-align: left;
        padding: 0.65rem 0.9rem; border-radius: 11px;
        border: 2px solid #cbd5e1; background: #f8fafc; color: #1e293b;
        font-size: 0.92rem; font-weight: 700; transition: all 0.12s ease;
      }
      .st-quiz-opt:hover:not(:disabled) { border-color: #1e293b; background: #fef9c3; }
      .st-quiz-opt.correct { background: #dcfce7; border-color: #16a34a; color: #166534; }
      .st-quiz-opt.wrong { background: #fee2e2; border-color: #dc2626; color: #991b1b; }
      .st-quiz-fb {
        margin-top: 0.9rem; padding: 0.8rem 0.95rem; border-radius: 11px;
        font-size: 0.88rem; font-weight: 700;
      }
      .st-quiz-fb.ok { background: #dcfce7; border: 2px solid #16a34a; color: #166534; }
      .st-quiz-fb.no { background: #fef2f2; border: 2px solid #dc2626; color: #991b1b; }

      /* Progress Checklist inside Modal */
      .st-prog-group {
        background: #fff; border: 2px solid #1e293b; border-radius: 14px;
        padding: 0.9rem 1rem; box-shadow: 3px 3px 0 #cbd5e1;
      }
      .st-prog-head {
        display: flex; align-items: center; justify-content: space-between;
        margin-bottom: 0.6rem; font-weight: 800; font-size: 0.95rem;
      }
      .st-prog-list { display: flex; flex-direction: column; gap: 0.42rem; }
      .st-prog-row {
        display: flex; align-items: center; justify-content: space-between; gap: 0.6rem;
        padding: 0.42rem 0.6rem; border-radius: 9px; background: #f8fafc; border: 1.5px solid #e2e8f0;
      }
      .st-prog-check {
        display: flex; align-items: center; gap: 0.5rem; cursor: pointer;
        font-size: 0.86rem; font-weight: 700; color: #1e293b; flex: 1; min-width: 0;
      }
      .st-prog-check input { width: 17px; height: 17px; accent-color: #16a34a; cursor: pointer; }
      .st-prog-row.is-done .st-prog-check span { text-decoration: line-through; color: #64748b; }

      .st-empty {
        text-align: center; padding: 2rem 1rem;
        background: #f8fafc; border: 2px dashed #94a3b8; border-radius: 14px;
        color: #475569; font-weight: 700; font-size: 0.92rem;
      }

      /* Dark mode support inside slide decks */
      body.dark-mode .st-modal { background: #1e293b; color: #f1f5f9; border-color: #94a3b8; }
      body.dark-mode .st-tabs { background: #0f172a; border-color: #334155; }
      body.dark-mode .st-tab { background: #1e293b; color: #94a3b8; border-color: #475569; }
      body.dark-mode .st-tab.active { background: #1e293b; color: #f8fafc; border-color: #94a3b8; }
      body.dark-mode .st-flashcard,
      body.dark-mode .st-quiz-card,
      body.dark-mode .st-prog-group,
      body.dark-mode .st-item-row { background: #0f172a; border-color: #475569; color: #f1f5f9; }
      body.dark-mode .st-fc-front,
      body.dark-mode .st-item-title,
      body.dark-mode .st-prog-check { color: #f8fafc; }
      body.dark-mode .st-prog-row,
      body.dark-mode .st-quiz-opt { background: #1e293b; border-color: #475569; color: #f1f5f9; }
      body.dark-mode .st-pill-btn { background: #1e293b; color: #f8fafc; border-color: #64748b; }
      body.dark-mode .st-pill-btn.accent { background: #ca8a04; color: #fff; }
      body.dark-mode .st-empty { background: #0f172a; border-color: #475569; color: #cbd5e1; }
    `;
    document.head.appendChild(style);
  }

  // ===== Actions =====
  function toggleUnitDone(unitId) {
    const data = loadData();
    data.completedUnits[unitId] = !data.completedUnits[unitId];
    if (!data.completedUnits[unitId]) delete data.completedUnits[unitId];
    saveData(data);
    refreshAllUI();
    showToast(data.completedUnits[unitId] ? '✅ 已勾選完成進度！' : '已取消完成勾選');
  }

  function toggleUnitBookmark(unitId) {
    const data = loadData();
    data.bookmarkedUnits[unitId] = !data.bookmarkedUnits[unitId];
    if (!data.bookmarkedUnits[unitId]) delete data.bookmarkedUnits[unitId];
    saveData(data);
    refreshAllUI();
    showToast(data.bookmarkedUnits[unitId] ? '⭐ 已加入不熟書籤，可隨時反覆複習！' : '已取消此單元書籤');
  }

  function toggleUnfamiliarItem(item) {
    const data = loadData();
    const idx = data.unfamiliarItems.findIndex((x) => x.id === item.id);
    let added = false;
    if (idx >= 0) {
      data.unfamiliarItems.splice(idx, 1);
    } else {
      data.unfamiliarItems.unshift(Object.assign({ addedAt: Date.now() }, item));
      added = true;
    }
    saveData(data);
    refreshAllUI();
    showToast(added ? '⭐ 已加入「不熟反覆練習」清單！' : '✅ 已從不熟清單移除！');
    return added;
  }

  function isItemBookmarked(id) {
    const data = loadData();
    return data.unfamiliarItems.some((x) => x.id === id);
  }

  // ===== Modal State & Rendering =====
  let modalBackdrop = null;
  let activeTab = 'review'; // 'review' | 'quiz' | 'progress'
  let pageBase = './';
  let pageCourse = 'hub';

  // Loop practice state
  let practiceActive = false;
  let practiceIndex = 0;
  let practiceRevealed = false;

  // Quiz state
  let quizFilter = 'all';
  let quizOrder = [];
  let quizIdx = 0;
  let quizAnswered = false;
  let quizScore = { right: 0, total: 0 };

  function buildPracticeDeck(data) {
    const deck = [];
    data.unfamiliarItems.forEach((it) => {
      deck.push({ kind: 'item', data: it });
    });
    Object.keys(data.bookmarkedUnits).forEach((uid) => {
      if (!data.bookmarkedUnits[uid]) return;
      const found = findUnitById(uid);
      if (found) {
        deck.push({ kind: 'unit', course: found.course, unit: found.unit });
      }
    });
    return deck;
  }

  function ensureModal() {
    if (modalBackdrop) return;
    modalBackdrop = document.createElement('div');
    modalBackdrop.className = 'st-backdrop';
    modalBackdrop.innerHTML = `
      <div class="st-modal" role="dialog" aria-modal="true" aria-label="學習進度、書籤與小測驗">
        <div class="st-head">
          <h3>🔖 書籤複習・學習進度・隨堂小測驗</h3>
          <button type="button" class="st-close" aria-label="關閉">✕</button>
        </div>
        <div class="st-tabs">
          <button type="button" class="st-tab" data-st-tab="review">⭐ 不熟反覆練習 <span class="st-nav-badge" id="stTabBadge">0</span></button>
          <button type="button" class="st-tab" data-st-tab="quiz">🧠 隨堂小測驗</button>
          <button type="button" class="st-tab" data-st-tab="progress">📊 學習進度表</button>
        </div>
        <div class="st-body" id="stModalBody"></div>
      </div>
    `;
    document.body.appendChild(modalBackdrop);

    modalBackdrop.querySelector('.st-close').addEventListener('click', closeModal);
    modalBackdrop.addEventListener('click', (e) => {
      if (e.target === modalBackdrop) closeModal();
    });
    modalBackdrop.querySelectorAll('.st-tab').forEach((t) => {
      t.addEventListener('click', () => {
        activeTab = t.dataset.stTab;
        practiceActive = false;
        renderModal();
      });
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && isModalOpen()) {
        e.stopImmediatePropagation();
        closeModal();
      }
    }, true);
  }

  function resetQuizDeck() {
    const pool = quizFilter === 'all'
      ? QUIZ_BANK.slice()
      : QUIZ_BANK.filter((q) => q.course === quizFilter);
    // Fisher-Yates shuffle
    for (let i = pool.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [pool[i], pool[j]] = [pool[j], pool[i]];
    }
    quizOrder = pool;
    quizIdx = 0;
    quizAnswered = false;
    quizScore = { right: 0, total: 0 };
  }

  function renderModal() {
    if (!modalBackdrop) return;
    const data = loadData();
    const stats = getOverallStats(data);
    const badge = modalBackdrop.querySelector('#stTabBadge');
    if (badge) {
      badge.textContent = stats.unfamiliarCount;
      badge.classList.toggle('zero', stats.unfamiliarCount === 0);
    }
    modalBackdrop.querySelectorAll('.st-tab').forEach((t) => {
      t.classList.toggle('active', t.dataset.stTab === activeTab);
    });

    const body = modalBackdrop.querySelector('#stModalBody');
    if (activeTab === 'review') renderReviewTab(body, data);
    else if (activeTab === 'quiz') renderQuizTab(body, data);
    else renderProgressTab(body, data);
  }

  function renderReviewTab(body, data) {
    const deck = buildPracticeDeck(data);
    if (!deck.length) {
      body.innerHTML = `
        <div class="st-empty">
          <div style="font-size:2rem;margin-bottom:0.4rem;">🎉</div>
          <div>目前沒有「不熟書籤」項目！</div>
          <div style="font-size:0.84rem;margin-top:0.45rem;font-weight:600;">
            在任一課程單元點擊 <strong>⭐ 不熟</strong>，或在日／韓語互動句型卡片旁點擊 <strong>⭐</strong>，或在小測驗答錯時加入書籤，就能在這裡無限循環練習直到你親自取消！
          </div>
          <div style="margin-top:1rem;">
            <button type="button" class="st-pill-btn primary" id="stGoQuizBtn">🧠 先去做隨堂小測驗</button>
          </div>
        </div>
      `;
      const btn = body.querySelector('#stGoQuizBtn');
      if (btn) btn.addEventListener('click', () => { activeTab = 'quiz'; renderModal(); });
      return;
    }

    if (practiceActive) {
      if (practiceIndex >= deck.length) practiceIndex = 0;
      const cur = deck[practiceIndex];
      const isUnit = cur.kind === 'unit';
      const courseEmoji = isUnit ? cur.course.emoji : (COURSES.find((c) => c.id === cur.data.course)?.emoji || '⭐');
      const frontText = isUnit ? `${cur.course.name} ${cur.unit.code}：${cur.unit.title}` : cur.data.front;
      const romajiText = isUnit ? '（標記為不熟的課程單元）' : (cur.data.romaji || '');
      const meaningText = isUnit ? `建議重新開啟此單元複習，熟練後即可取消書籤！` : (cur.data.meaning || '請回想此句／觀念的含義與用法');
      const hasAudio = !isUnit && !!cur.data.audioText;

      body.innerHTML = `
        <div class="st-flashcard">
          <div class="st-fc-meta">
            <span>🔁 反覆練習循環中 · 第 ${practiceIndex + 1} / ${deck.length} 張</span>
            <button type="button" class="st-pill-btn" id="stExitLoopBtn">📋 回清單</button>
          </div>
          <div class="st-fc-front">${courseEmoji} ${escapeHtml(frontText)}</div>
          ${romajiText ? `<div class="st-fc-romaji">${escapeHtml(romajiText)}</div>` : ''}
          ${hasAudio ? `<div style="margin-bottom:0.75rem;"><button type="button" class="st-pill-btn accent" id="stLoopSpeakBtn">🔊 播放發音</button></div>` : ''}
          ${practiceRevealed ? `
            <div class="st-fc-answer">
              <div>💡 <strong>重點／中文意思：</strong>${escapeHtml(meaningText)}</div>
              ${isUnit ? `<div style="margin-top:0.5rem;"><a class="st-pill-btn" href="${pageBase}${cur.unit.path}">📖 開啟此單元複習 →</a></div>` : ''}
            </div>
            <div class="st-fc-btns">
              <button type="button" class="st-pill-btn accent" id="stKeepLoopBtn">🔁 還不熟，留著繼續練 →</button>
              <button type="button" class="st-pill-btn primary" id="stMasteredBtn">✅ 我熟了！取消書籤</button>
            </div>
          ` : `
            <div class="st-fc-btns">
              <button type="button" class="st-pill-btn primary" id="stRevealBtn">👀 顯示答案與解析</button>
            </div>
          `}
        </div>
      `;

      body.querySelector('#stExitLoopBtn').addEventListener('click', () => {
        practiceActive = false;
        renderModal();
      });
      const speakBtn = body.querySelector('#stLoopSpeakBtn');
      if (speakBtn) speakBtn.addEventListener('click', () => playPracticeAudio(cur.data));
      const revealBtn = body.querySelector('#stRevealBtn');
      if (revealBtn) {
        revealBtn.addEventListener('click', () => {
          practiceRevealed = true;
          renderModal();
        });
      }
      const keepBtn = body.querySelector('#stKeepLoopBtn');
      if (keepBtn) {
        keepBtn.addEventListener('click', () => {
          practiceIndex = (practiceIndex + 1) % deck.length;
          practiceRevealed = false;
          renderModal();
        });
      }
      const masteredBtn = body.querySelector('#stMasteredBtn');
      if (masteredBtn) {
        masteredBtn.addEventListener('click', () => {
          if (isUnit) toggleUnitBookmark(cur.unit.id);
          else toggleUnfamiliarItem(cur.data);
          practiceRevealed = false;
          renderModal();
        });
      }
      return;
    }

    // List view of all bookmarked unfamiliar items
    body.innerHTML = `
      <div style="display:flex;align-items:center;justify-content:space-between;gap:0.75rem;flex-wrap:wrap;">
        <div style="font-size:0.9rem;font-weight:700;color:#475569;">
          共 <strong>${deck.length}</strong> 個待加強項目（會一直保留在練習循環中，直到你親自點「取消」）
        </div>
        <button type="button" class="st-pill-btn primary" id="stStartLoopBtn">🔁 開始反覆練習 (${deck.length})</button>
      </div>
      <div class="st-item-list">
        ${deck.map((entry, idx) => {
          if (entry.kind === 'unit') {
            return `
              <div class="st-item-row">
                <div class="st-item-main">
                  <div class="st-item-title">${entry.course.emoji} ${entry.course.name} ${entry.unit.code} · ${escapeHtml(entry.unit.title)}</div>
                  <div class="st-item-sub">單元書籤 · 點右側開啟單元或取消標記</div>
                </div>
                <div class="st-item-actions">
                  <a class="st-pill-btn" href="${pageBase}${entry.unit.path}">📖 前往</a>
                  <button type="button" class="st-pill-btn" data-remove-unit="${entry.unit.id}">✅ 熟了取消</button>
                </div>
              </div>
            `;
          }
          const it = entry.data;
          const ce = COURSES.find((c) => c.id === it.course)?.emoji || '⭐';
          return `
            <div class="st-item-row">
              <div class="st-item-main">
                <div class="st-item-title">${ce} ${escapeHtml(it.front)}</div>
                <div class="st-item-sub">${escapeHtml(it.romaji ? it.romaji + ' · ' : '')}${escapeHtml(it.meaning || '')}</div>
              </div>
              <div class="st-item-actions">
                ${it.audioText ? `<button type="button" class="st-pill-btn accent" data-speak-idx="${idx}">🔊</button>` : ''}
                <button type="button" class="st-pill-btn" data-remove-item="${escapeHtml(it.id)}">✅ 熟了取消</button>
              </div>
            </div>
          `;
        }).join('')}
      </div>
    `;

    body.querySelector('#stStartLoopBtn').addEventListener('click', () => {
      practiceActive = true;
      practiceIndex = 0;
      practiceRevealed = false;
      renderModal();
    });
    body.querySelectorAll('[data-remove-unit]').forEach((b) => {
      b.addEventListener('click', () => {
        toggleUnitBookmark(b.getAttribute('data-remove-unit'));
        renderModal();
      });
    });
    body.querySelectorAll('[data-remove-item]').forEach((b) => {
      b.addEventListener('click', () => {
        const id = b.getAttribute('data-remove-item');
        toggleUnfamiliarItem({ id });
        renderModal();
      });
    });
    body.querySelectorAll('[data-speak-idx]').forEach((b) => {
      b.addEventListener('click', () => {
        const entry = deck[parseInt(b.getAttribute('data-speak-idx'), 10)];
        if (entry && entry.data) playPracticeAudio(entry.data);
      });
    });
  }

  function renderQuizTab(body) {
    if (!quizOrder.length) resetQuizDeck();
    const cur = quizOrder[quizIdx];
    const bookmarked = cur ? isItemBookmarked('quiz::' + cur.id) : false;

    const filters = [
      { id: 'all', label: '全部隨機' },
      { id: 'python', label: '🐍 Python' },
      { id: 'japanese', label: '🇯🇵 日語' },
      { id: 'korean', label: '🇰🇷 韓語' },
      { id: 'infosec', label: '🛡️ 資安' },
      { id: 'quantum', label: '⚛️ 量子' }
    ];

    body.innerHTML = `
      <div style="display:flex;align-items:center;justify-content:space-between;gap:0.6rem;flex-wrap:wrap;">
        <div class="st-quiz-filter">
          ${filters.map((f) => `<button type="button" class="st-qf-btn${quizFilter === f.id ? ' active' : ''}" data-qf="${f.id}">${f.label}</button>`).join('')}
        </div>
        <div style="font-size:0.84rem;font-weight:800;color:#475569;">
          得分：${quizScore.right} / ${quizScore.total} · 第 ${quizIdx + 1} / ${quizOrder.length} 題
        </div>
      </div>
      <div class="st-quiz-card">
        <div class="st-quiz-q">${escapeHtml(cur.q)}</div>
        <div class="st-quiz-opts">
          ${cur.opts.map((opt, idx) => `<button type="button" class="st-quiz-opt" data-qopt="${idx}">${String.fromCharCode(65 + idx)}. ${escapeHtml(opt)}</button>`).join('')}
        </div>
        <div id="stQuizFb"></div>
        <div style="display:flex;align-items:center;justify-content:space-between;gap:0.6rem;flex-wrap:wrap;margin-top:0.95rem;">
          <button type="button" class="st-pill-btn${bookmarked ? ' accent' : ''}" id="stQuizBmBtn">
            ${bookmarked ? '⭐ 已在不熟清單（點此取消）' : '⭐ 不太熟？加入反覆練習'}
          </button>
          <div style="display:flex;gap:0.5rem;">
            ${cur.audioText ? `<button type="button" class="st-pill-btn" id="stQuizSpeakBtn">🔊 聽發音</button>` : ''}
            <button type="button" class="st-pill-btn primary" id="stQuizNextBtn">下一題 →</button>
          </div>
        </div>
      </div>
    `;

    body.querySelectorAll('[data-qf]').forEach((b) => {
      b.addEventListener('click', () => {
        quizFilter = b.getAttribute('data-qf');
        resetQuizDeck();
        renderModal();
      });
    });

    const optBtns = body.querySelectorAll('[data-qopt]');
    const fbEl = body.querySelector('#stQuizFb');
    optBtns.forEach((btn) => {
      btn.addEventListener('click', () => {
        if (quizAnswered) return;
        quizAnswered = true;
        quizScore.total += 1;
        const picked = parseInt(btn.getAttribute('data-qopt'), 10);
        const isRight = picked === cur.ans;
        if (isRight) quizScore.right += 1;
        optBtns.forEach((b, i) => {
          b.disabled = true;
          if (i === cur.ans) b.classList.add('correct');
          else if (i === picked && !isRight) b.classList.add('wrong');
        });
        fbEl.className = 'st-quiz-fb ' + (isRight ? 'ok' : 'no');
        fbEl.innerHTML = isRight
          ? `✅ <strong>答對了！</strong> ${escapeHtml(cur.meaning)}`
          : `❌ <strong>答錯囉！正確答案是 ${String.fromCharCode(65 + cur.ans)}。</strong> ${escapeHtml(cur.meaning)}（建議點下方「⭐ 加入反覆練習」加強記憶！）`;
        if (cur.audioText) playPracticeAudio(cur);
      });
    });

    body.querySelector('#stQuizBmBtn').addEventListener('click', () => {
      toggleUnfamiliarItem({
        id: 'quiz::' + cur.id,
        course: cur.course,
        front: cur.front,
        meaning: cur.meaning,
        audioText: cur.audioText || '',
        langCode: cur.langCode || ''
      });
      renderModal();
    });

    const spkBtn = body.querySelector('#stQuizSpeakBtn');
    if (spkBtn) spkBtn.addEventListener('click', () => playPracticeAudio(cur));

    body.querySelector('#stQuizNextBtn').addEventListener('click', () => {
      quizIdx = (quizIdx + 1) % quizOrder.length;
      quizAnswered = false;
      renderModal();
    });
  }

  // Progress tab active course (one course per progress table)
  let progressCourseId = 'python';

  function renderProgressTab(body, data) {
    const isHub = pageCourse === 'hub';
    const targetId = isHub ? progressCourseId : pageCourse;
    const course = COURSES.find((c) => c.id === targetId) || COURSES[0];
    const cs = getCourseStats(data, course.id);

    body.innerHTML = `
      ${isHub ? `
        <div class="st-quiz-filter" style="margin-bottom:0.2rem;">
          ${COURSES.map((c) => `<button type="button" class="st-qf-btn${c.id === course.id ? ' active' : ''}" data-prog-switch="${c.id}">${c.emoji} ${c.name}</button>`).join('')}
        </div>
      ` : ''}
      <div style="display:flex;align-items:center;justify-content:space-between;gap:0.75rem;flex-wrap:wrap;">
        <div style="font-weight:800;font-size:0.98rem;">
          ${course.emoji} ${course.name} 學習進度：${cs.done} / ${cs.total} 單元（${cs.pct}%）
        </div>
        <div style="font-size:0.8rem;font-weight:700;color:#64748b;">勾選進度自動保存在本機瀏覽器</div>
      </div>
      <div class="st-bar-track"><div class="st-bar-fill" style="width:${cs.pct}%;"></div></div>
      <div class="st-prog-group">
        <div class="st-prog-list">
          ${course.units.map((u) => {
            if (course.id === 'python') {
              const p = getPythonChapterProgress(u);
              const statusTxt = p.perfect
                ? '🏆 已完成（滿分 100）'
                : (p.completed ? `✅ 已完成（${p.score100} 分）` : (p.started ? `📖 進行中 ${p.pct}%` : '⬜ 尚未開始'));
              return `
                <div class="st-prog-row${p.completed ? ' is-done' : ''}">
                  <div style="display:flex;flex-direction:column;gap:0.15rem;min-width:0;flex:1;">
                    <span style="font-weight:800;font-size:0.9rem;">${u.code} · ${escapeHtml(u.title)}</span>
                    <span style="font-size:0.76rem;font-weight:700;color:#64748b;">${statusTxt} · 已讀 ${p.doneSlides}/${p.totalSlides} 頁</span>
                  </div>
                  <div style="display:flex;gap:0.35rem;flex-shrink:0;">
                    <a class="st-icon-btn" href="${pageBase}${u.path}" title="開啟此單元" style="text-decoration:none;">→</a>
                  </div>
                </div>
              `;
            }
            const isDone = !!data.completedUnits[u.id];
            const isBm = !!data.bookmarkedUnits[u.id];
            return `
              <div class="st-prog-row${isDone ? ' is-done' : ''}">
                <label class="st-prog-check">
                  <input type="checkbox" data-prog-unit="${u.id}" ${isDone ? 'checked' : ''}>
                  <span>${u.code} · ${escapeHtml(u.title)}</span>
                </label>
                <div style="display:flex;gap:0.35rem;flex-shrink:0;">
                  <button type="button" class="st-icon-btn${isBm ? ' marked' : ''}" data-prog-bm="${u.id}" title="${isBm ? '取消不熟書籤' : '標記為不熟書籤'}">${isBm ? '★' : '☆'}</button>
                  <a class="st-icon-btn" href="${pageBase}${u.path}" title="開啟此單元" style="text-decoration:none;">→</a>
                </div>
              </div>
            `;
          }).join('')}
        </div>
      </div>
    `;

    body.querySelectorAll('[data-prog-switch]').forEach((b) => {
      b.addEventListener('click', () => {
        progressCourseId = b.getAttribute('data-prog-switch');
        renderModal();
      });
    });
    body.querySelectorAll('[data-prog-unit]').forEach((cb) => {
      cb.addEventListener('change', () => {
        toggleUnitDone(cb.getAttribute('data-prog-unit'));
        renderModal();
      });
    });
    body.querySelectorAll('[data-prog-bm]').forEach((btn) => {
      btn.addEventListener('click', () => {
        toggleUnitBookmark(btn.getAttribute('data-prog-bm'));
        renderModal();
      });
    });
  }

  function openModal(tab, filterCourse) {
    injectStyles();
    ensureModal();
    activeTab = tab || 'review';
    practiceActive = false;
    if (filterCourse && filterCourse !== 'hub') {
      quizFilter = filterCourse;
      resetQuizDeck();
    }
    renderModal();
    modalBackdrop.classList.add('open');
  }

  function closeModal() {
    if (modalBackdrop) modalBackdrop.classList.remove('open');
  }

  function isModalOpen() {
    return !!(modalBackdrop && modalBackdrop.classList.contains('open'));
  }

  // ===== Page Enhancements =====
  function renderDashboardBanner(container, courseId) {
    const data = loadData();
    const overall = getOverallStats(data);
    const isHub = courseId === 'hub';
    const curStats = isHub ? overall : getCourseStats(data, courseId);
    const curCourseObj = COURSES.find((c) => c.id === courseId);
    const titleLabel = isHub ? '📊 我的學習進度表' : `📊 ${curCourseObj ? curCourseObj.name : ''}學習進度`;

    container.innerHTML = `
      <div class="st-dash-top">
        <div class="st-dash-title">
          <span>${titleLabel}</span>
          <span class="st-dash-pct">${curStats.done} / ${curStats.total} 單元（${curStats.pct}%）</span>
        </div>
        <div class="st-dash-actions">
          <button type="button" class="st-pill-btn accent" data-open-st="review">
            ⭐ 不熟反覆練習 <span class="st-nav-badge${overall.unfamiliarCount === 0 ? ' zero' : ''}">${overall.unfamiliarCount}</span>
          </button>
          <button type="button" class="st-pill-btn primary" data-open-st="quiz">🧠 隨堂小測驗</button>
          <button type="button" class="st-pill-btn" data-open-st="progress">📋 ${isHub ? '各課進度表' : '本課進度表'}</button>
        </div>
      </div>
      <div class="st-bar-track"><div class="st-bar-fill" style="width:${curStats.pct}%;"></div></div>
      ${isHub ? `
        <div class="st-course-pills">
          ${COURSES.map((c) => {
            const s = getCourseStats(data, c.id);
            return `<span class="st-mini-stat">${c.emoji} ${c.name}：${s.done}/${s.total}</span>`;
          }).join('')}
        </div>
      ` : ''}
    `;
  }

  function enhanceCourseIndexUnitCards() {
    const data = loadData();
    document.querySelectorAll('.unit-card').forEach((card) => {
      const link = card.querySelector('a[href]');
      const uid = inferUnitIdFromHref(link ? link.getAttribute('href') : '');
      if (!uid) return;

      if (pageCourse === 'python') {
        const oldCtrl = card.querySelector('.st-unit-controls');
        if (oldCtrl) oldCtrl.remove();
        const found = findUnitById(uid);
        const p = getPythonChapterProgress(found ? found.unit : null);
        let progBox = card.querySelector('.st-py-progress');
        if (!progBox) {
          progBox = document.createElement('div');
          progBox.className = 'st-py-progress';
          const btnWrap = link ? link.parentElement : null;
          if (btnWrap && btnWrap.parentElement === card) {
            card.insertBefore(progBox, btnWrap);
          } else {
            card.appendChild(progBox);
          }
        }
        progBox.className = 'st-py-progress' + (p.perfect ? ' is-perfect' : (p.completed ? ' is-done' : ''));
        const statusCls = p.perfect ? 'perfect' : (p.completed ? 'done' : (p.started ? 'in-prog' : ''));
        const statusText = p.perfect
          ? '🏆 已完成 · 滿分 100'
          : (p.completed
            ? `✅ 已完成 · ${p.score100} 分`
            : (p.started ? `📖 進行中 · ${p.pct}%` : '⬜ 尚未開始'));
        const metaText = p.hasExact
          ? `已讀 ${p.doneSlides}/${p.totalSlides} 頁 · 互動 ${p.activePct}%`
          : `已讀 ${p.doneSlides}/${p.totalSlides} 頁 · 實作待補`;
        progBox.innerHTML = `
          <div class="st-py-prog-row">
            <span class="st-py-status ${statusCls}">${statusText}</span>
            <span class="st-py-meta">${metaText}</span>
          </div>
          <div class="st-py-bar" title="目前進度 ${p.pct}%（需閱讀 ≥80% 且互動 ≥70% 才算完成）">
            <div class="st-py-bar-fill" style="width:${p.pct}%;"></div>
          </div>
        `;
        return;
      }

      let ctrl = card.querySelector('.st-unit-controls');
      if (!ctrl) {
        ctrl = document.createElement('div');
        ctrl.className = 'st-unit-controls';
        const actions = card.querySelector('.unit-actions');
        if (actions) actions.appendChild(ctrl);
        else card.appendChild(ctrl);
      }
      const isDone = !!data.completedUnits[uid];
      const isBm = !!data.bookmarkedUnits[uid];
      ctrl.innerHTML = `
        <button type="button" class="st-toggle-chip${isDone ? ' done' : ''}" data-st-done="${uid}">
          ${isDone ? '✅ 已完成' : '⬜ 標記完成'}
        </button>
        <button type="button" class="st-toggle-chip${isBm ? ' marked' : ''}" data-st-bm="${uid}">
          ${isBm ? '⭐ 不熟待複習' : '☆ 加入不熟書籤'}
        </button>
      `;
    });
  }

  function enhanceHubUnitRows() {
    const data = loadData();
    document.querySelectorAll('.unit-item').forEach((li) => {
      const link = li.querySelector('a.unit-link');
      const uid = inferUnitIdFromHref(link ? link.getAttribute('href') : '');
      if (!uid) return;
      const isDone = !!data.completedUnits[uid];
      const isBm = !!data.bookmarkedUnits[uid];
      let wrap = li.querySelector('.st-hub-row-btns');
      if (!wrap) {
        wrap = document.createElement('span');
        wrap.className = 'st-hub-row-btns';
        const left = link.querySelector('.unit-link-left');
        if (left) left.insertBefore(wrap, left.firstChild);
      }
      wrap.innerHTML = `
        <button type="button" class="st-icon-btn${isDone ? ' done' : ''}" data-st-done="${uid}" title="${isDone ? '已完成（點此取消）' : '勾選完成進度'}">${isDone ? '✓' : ''}</button>
        <button type="button" class="st-icon-btn${isBm ? ' marked' : ''}" data-st-bm="${uid}" title="${isBm ? '已加入不熟書籤（點此取消）' : '標記不熟書籤'}">${isBm ? '★' : '☆'}</button>
      `;
    });
  }

  function enhanceSlideDeck(courseId, unitId) {
    const data = loadData();
    // 1. Add bookmark star on every speak-bubble & speak-card
    document.querySelectorAll('.speak-bubble, .speak-card').forEach((card) => {
      const sayText = card.getAttribute('data-say') || '';
      if (!sayText) return;
      const itemId = courseId + '::' + sayText;
      const actions = card.querySelector('.spk-actions');
      if (!actions) return;
      let btn = actions.querySelector('.st-bm-btn');
      if (!btn) {
        btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'st-bm-btn';
        btn.dataset.stItemId = itemId;
        btn.addEventListener('click', (e) => {
          e.stopPropagation();
          const mainEl = card.querySelector('.jp-main, .kr-main');
          const romEl = card.querySelector('.romaji');
          const zhEl = card.querySelector('.zh-meaning');
          toggleUnfamiliarItem({
            id: itemId,
            course: courseId,
            unit: unitId || '',
            front: mainEl ? mainEl.textContent.trim() : sayText,
            romaji: romEl ? romEl.textContent.trim() : '',
            meaning: zhEl ? zhEl.textContent.replace(/中文：點擊揭曉意思/, '').trim() : '',
            audioText: sayText,
            langCode: courseId === 'japanese' ? 'ja-JP' : 'ko-KR'
          });
        });
        actions.appendChild(btn);
      }
      const marked = isItemBookmarked(itemId);
      btn.classList.toggle('marked', marked);
      btn.textContent = marked ? '⭐ 不熟' : '☆ 書籤';
      btn.title = marked ? '已加入不熟反覆練習（點此取消）' : '標記為不熟，加入反覆練習清單';
    });

    // 2. Update slide topbar tracker button & unit complete toggle if present
    const topbarRight = document.querySelector('.topbar-right');
    if (topbarRight && !document.getElementById('stSlideBtn')) {
      const btn = document.createElement('button');
      btn.id = 'stSlideBtn';
      btn.type = 'button';
      btn.className = 'tb-btn';
      btn.title = '開啟不熟書籤反覆練習、進度表與小測驗';
      btn.addEventListener('click', () => openModal('review', courseId));
      const counterRef = document.getElementById('slideCounter');
      topbarRight.insertBefore(btn, counterRef || null);
    }

    if (unitId) {
      const lastSlide = document.querySelector('.slide:last-of-type');
      if (lastSlide && !lastSlide.querySelector('.st-slide-done-bar')) {
        const bar = document.createElement('div');
        bar.className = 'st-slide-done-bar';
        bar.style.cssText = 'display:flex;gap:0.6rem;flex-wrap:wrap;margin-top:0.85rem;';
        lastSlide.appendChild(bar);
      }
      const bar = document.querySelector('.st-slide-done-bar');
      if (bar) {
        const isDone = !!data.completedUnits[unitId];
        const isBm = !!data.bookmarkedUnits[unitId];
        bar.innerHTML = `
          <button type="button" class="st-pill-btn${isDone ? '' : ' primary'}" data-st-done="${unitId}">
            ${isDone ? '✅ 本單元已勾選完成（點此取消）' : '☑️ 勾選本單元已完成'}
          </button>
          <button type="button" class="st-pill-btn${isBm ? ' accent' : ''}" data-st-bm="${unitId}">
            ${isBm ? '⭐ 已標記不熟待複習（點此取消）' : '☆ 本單元還不熟，加入書籤'}
          </button>
          <button type="button" class="st-pill-btn" data-open-st="quiz">🧠 做隨堂小測驗</button>
        `;
      }
    }
  }

  function refreshAllUI() {
    const data = loadData();
    const overall = getOverallStats(data);

    // Update all navbar badges
    document.querySelectorAll('[data-st-badge]').forEach((el) => {
      el.textContent = overall.unfamiliarCount;
      el.classList.toggle('zero', overall.unfamiliarCount === 0);
    });

    // Update slide topbar button
    const slideBtn = document.getElementById('stSlideBtn');
    if (slideBtn) {
      slideBtn.innerHTML = `🔖 練習 <span class="st-nav-badge${overall.unfamiliarCount === 0 ? ' zero' : ''}" data-st-badge>${overall.unfamiliarCount}</span>`;
    }

    // Update dashboard banners
    document.querySelectorAll('[data-study-dash]').forEach((el) => {
      renderDashboardBanner(el, el.getAttribute('data-study-dash'));
    });

    if (pageCourse === 'hub') {
      enhanceHubUnitRows();
    } else if (document.querySelector('.unit-grid')) {
      enhanceCourseIndexUnitCards();
    } else if (document.querySelector('.slide')) {
      const uid = inferUnitIdFromHref(location.pathname);
      enhanceSlideDeck(pageCourse, uid);
    }
  }

  // Global delegated clicks
  document.addEventListener('click', (e) => {
    const openBtn = e.target.closest('[data-open-st]');
    if (openBtn) {
      e.preventDefault();
      e.stopPropagation();
      openModal(openBtn.getAttribute('data-open-st'), pageCourse);
      return;
    }
    const doneBtn = e.target.closest('[data-st-done]');
    if (doneBtn) {
      e.preventDefault();
      e.stopPropagation();
      toggleUnitDone(doneBtn.getAttribute('data-st-done'));
      return;
    }
    const bmBtn = e.target.closest('[data-st-bm]');
    if (bmBtn) {
      e.preventDefault();
      e.stopPropagation();
      toggleUnitBookmark(bmBtn.getAttribute('data-st-bm'));
      return;
    }
  });

  window.addEventListener('storage', (e) => {
    if (e.key === STORAGE_KEY || e.key === PY_PROGRESS_KEY || (e.key && e.key.startsWith('nlh_py_interact_v1_'))) {
      refreshAllUI();
    }
  });
  window.addEventListener('pageshow', () => {
    if (pageCourse) refreshAllUI();
  });

  window.NLearnStudy = {
    init(opts) {
      injectStyles();
      pageBase = (opts && opts.base) || './';
      pageCourse = (opts && opts.course) || 'hub';
      refreshAllUI();
    },
    open: openModal,
    isOpen: isModalOpen,
    refresh: refreshAllUI,
    getStats: () => getOverallStats(loadData())
  };
})();
