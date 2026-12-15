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
        { id: 'py01', code: 'Ch01', title: '導論：AI 時代的程式思維、Python 特色與開發環境', path: 'Python/Slide/py01_intro.html' },
        { id: 'py02', code: 'Ch02', title: '基本元素：變數型態、算數、字串、邏輯與檔案讀寫', path: 'Python/Slide/py02_basics.html' },
        { id: 'py03', code: 'Ch03', title: '流程控制與 Pythonic 底層慣用法（if / for / while）', path: 'Python/Slide/py03_control_flow.html' }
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
    // Python
    {
      id: 'q_py_1', course: 'python',
      q: '🐍 在 Python 中，變數賦值 `a = [1, 2]; b = a` 的底層機制最接近哪種模型？',
      opts: ['把記憶體盒子完整複製一份給 b', '貼標籤模型：a 與 b 指向同一個 list 物件參考', 'b 變成唯讀常數', '自動轉成 tuple'],
      ans: 1,
      front: 'Python 變數＝物件參考（貼標籤模型）',
      meaning: 'Python 變數是貼在物件上的名稱標籤，b = a 只是多貼一張標籤指向同一個 list，修改 b 也會影響 a。'
    },
    {
      id: 'q_py_2', course: 'python',
      q: '🐍 為什麼讀寫檔案時強烈建議使用 `with open(...) as f:`？',
      opts: ['執行速度會快 100 倍', '離開區塊時會自動關閉檔案資源，即使發生例外也不會漏關', '可以自動加密檔案', '只有 with 才能讀取 UTF-8'],
      ans: 1,
      front: 'Context Manager：with open(...) as f:',
      meaning: 'with 語句保證離開區塊（無論正常結束或拋出例外）都會自動呼叫 __exit__ 關閉檔案句柄。'
    },
    {
      id: 'q_py_3', course: 'python',
      q: '🐍 Python 的 `for ... else:` 結構中，`else` 區塊什麼時候會執行？',
      opts: ['迴圈一次都沒執行時', '迴圈正常跑完且「沒有被 break 中斷」時', '每次迭代都會執行', '發生例外時'],
      ans: 1,
      front: 'for ... else:（無 break 才執行 else）',
      meaning: 'for...else 常用於搜尋情境：找到目標就 break；如果整圈跑完都沒觸發 break，就會進入 else。'
    },
    {
      id: 'q_py_4', course: 'python',
      q: '🐍 在 Python 中，判斷 `if x in my_set:` 相較於 `if x in my_list:` 的主要優勢是？',
      opts: ['set 的成員檢查平均為 O(1)，可將 O(n²) 降維成 O(n)', 'set 會自動排序所有元素', 'list 不能用 in 運算子', 'set 佔用更少程式碼字元'],
      ans: 0,
      front: 'Hash Set 查詢 O(1) 降維優化',
      meaning: 'list 線性掃描為 O(n)，改用 set 雜湊表查詢平均僅 O(1)，能大幅優化雙層迴圈效能。'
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

  function getCourseStats(data, courseId) {
    const c = COURSES.find((x) => x.id === courseId);
    if (!c) return { done: 0, total: 0, pct: 0 };
    const done = c.units.filter((u) => !!data.completedUnits[u.id]).length;
    return { done, total: c.units.length, pct: Math.round((done / c.units.length) * 100) };
  }

  function getOverallStats(data) {
    const total = getTotalUnits();
    let done = 0;
    COURSES.forEach((c) => {
      done += c.units.filter((u) => !!data.completedUnits[u.id]).length;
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
    const m = href.match(/(py0[1-3]|sec0[1-5]|qc0[1-5]|jp0[1-5]|kr0[1-5])/i);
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
    if (e.key === STORAGE_KEY) refreshAllUI();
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
