---
marp: true
theme: ase-theme
_class: lead
paginate: true
header: '量子電腦 | 第三單元：經典量子演算法'
footer: '[nlh·learn](../../../index.html) · [⚛️ 量子電腦 (QC)](../../index.html) <span class="footer-nav-group"><a class="footer-ch-nav" href="qc02_gates.html" title="上一單元：Ch 02 量子閘、量子電路與糾纏">‹</a><a class="footer-ch-nav" href="qc04_hardware.html" title="下一單元：Ch 04 量子硬體、雜訊與容錯">›</a></span>'
---

# ⚛️ 量子電腦（Quantum Computing）

### 第三單元：經典量子演算法（Deutsch-Jozsa · Grover · Shor）

<strong>個人系統化學習教材（大學進階規格 · 含常見疑問 Q&A）</strong>  
逢甲大學 資訊工程學系 · nlh-learn

<!--
本單元剖析量子運算最具代表性的三大演算法家族與複雜度理論：從 P/NP/BQP 版圖出發，深入相位回踢、Deutsch-Jozsa、Bernstein-Vazirani、Grover 振幅放大幾何、QFT、QPE 與 Shor 質因數分解管線。
-->

---

<!-- _class: outline outline-slide -->

## 第三單元：學習藍圖與核心架構

<div class="outline-columns">
  <div>
    <h3>第一部分：複雜度、相位回踢與查詢演算法</h3>
    <ul>
      <li><a href="#3"><b>3.1 複雜度版圖與量子平行性：</b></a> P / NP / BQP 與四段式演算法典範。</li>
      <li><a href="#5"><b>3.2 相位回踢與早期查詢演算法：</b></a> Phase Kickback、Deutsch-Jozsa 與 BV。</li>
      <li><a href="#9"><b>3.3 Grover 搜尋演算法：</b></a> 振幅放大、旋轉幾何與過度旋轉陷阱。</li>
    </ul>
  </div>
  <div>
    <h3>第二部分：QFT、Shor、Q&A 與檢核</h3>
    <ul>
      <li><a href="#12"><b>3.4 QFT 與量子相位估計（QPE）：</b></a> 萃取隱藏週期與特徵值核心引擎。</li>
      <li><a href="#14"><b>3.5 Shor 質因數分解演算法：</b></a> 尋週期管線與 N = 15 手算範例。</li>
      <li><a href="#16"><b>3.6 常見疑問與易混淆觀念：</b></a> 3 頁精選 Q&A 與密碼衝擊辨析。</li>
      <li><a href="#19"><b>3.7 觀念檢測與總表複習：</b></a> 3 題互動 CCQ 與演算法總表。</li>
    </ul>
  </div>
</div>

<!--
理解這三個演算法家族的共同骨架：全都依循「初始化均勻疊加 ➔ 編碼問題至相位 ➔ 干涉或頻域轉換放大目標 ➔ 測量與古典後處理」的四段式典範。
-->

---

<!-- header: '3.1 複雜度版圖與量子平行性' -->

## 計算複雜度版圖：P、NP、NP-Complete 與 BQP

<div class="split55">
<div class="left">

<svg viewBox="0 0 420 260" width="100%">
  <rect x="6" y="6" width="408" height="248" rx="14" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="210" y="28" text-anchor="middle" font-size="13" font-weight="800" fill="#0b3c5d">計算複雜度類別推估關係（PSPACE 內）</text>
  <ellipse cx="185" cy="145" rx="145" ry="92" fill="#e0f2fe" fill-opacity="0.7" stroke="#0284c7" stroke-width="2"/>
  <text x="108" y="84" font-size="13" font-weight="800" fill="#0369a1">NP</text>
  <ellipse cx="265" cy="150" rx="115" ry="74" fill="#dcfce7" fill-opacity="0.6" stroke="#16a34a" stroke-width="2"/>
  <text x="332" y="108" font-size="13" font-weight="800" fill="#15803d">BQP</text>
  <ellipse cx="195" cy="168" rx="58" ry="40" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
  <text x="195" y="173" text-anchor="middle" font-size="14" font-weight="800" fill="#1e3a8a">P</text>
  <ellipse cx="115" cy="126" rx="55" ry="26" fill="#fee2e2" stroke="#dc2626" stroke-width="1.8"/>
  <text x="115" y="130" text-anchor="middle" font-size="11.5" font-weight="800" fill="#b91c1c">NP-Complete</text>
  <circle cx="242" cy="118" r="5" fill="#c2410c"/>
  <text x="248" y="122" font-size="11" font-weight="800" fill="#c2410c">質因數分解 (Shor)</text>
  <circle cx="322" cy="168" r="5" fill="#15803d"/>
  <text x="322" y="186" text-anchor="middle" font-size="10.5" font-weight="700" fill="#15803d">量子多體模擬</text>
</svg>

</div>
<div class="right">

### 核心類別定義
- <strong>P</strong>：古典電腦可在多項式時間內求解的問題（如排序、最短路徑）。
- <strong>NP</strong>：給定答案可在多項式時間內驗證的問題。
- <strong>BQP（Bounded-Error Quantum Polynomial Time）</strong>：量子電腦可在多項式時間內以錯誤率 ≤ 1/3 求解的問題。
- <strong>關鍵認知</strong>：
  - `P ⊆ BQP ⊆ PSPACE` 已嚴格證明。
  - 質因數分解屬於 <strong>NP ∩ BQP</strong>（但學界普遍相信它<strong>不是</strong> NP-Complete）。
  - 學界普遍推測 <strong>NP-Complete ⊄ BQP</strong>！

</div>
</div>

<!--
理解 BQP 與 NP-Complete 的分離推測是避免過度神化量子電腦的關鍵：量子電腦並非萬能的 NP-Complete 終結者，其真正的指數威力集中在具代數結構或物理對稱性的 BQP 問題。
-->

---

<!-- header: '3.1 複雜度版圖與量子平行性' -->

## 量子平行性（Quantum Parallelism）與四段式演算法典範

給定古典函式 `f(x)`，我們可建構可逆的量子神諭 <code>U<sub>f</sub> |x⟩|y⟩ = |x⟩|y ⊕ f(x)⟩</code>。當輸入均勻疊加態時：

- <strong>一步計算全部輸入</strong>：  
  <code>U<sub>f</sub> ( (1/√2<sup>n</sup>) ∑ |x⟩ ) |0⟩ = (1/√2<sup>n</sup>) ∑ |x⟩ |f(x)⟩</code>
- <strong>但「平行計算」本身還不夠！</strong> 直接測量只會隨機吐出<strong>唯一一組</strong> `(x, f(x))`。
- <strong>所有經典量子演算法的共同四段式骨架</strong>：
  1. <strong>初始化均勻疊加</strong>：用 <code>H<sup>⊗n</sup></code> 將所有候選輸入鋪平。
  2. <strong>相位編碼（Oracle + Kickback）</strong>：將目標結構或函式值寫入各態的<strong>複數相位</strong>。
  3. <strong>干涉／頻域放大</strong>：透過 <code>H<sup>⊗n</sup></code>、Grover 擴散算子或 <strong>QFT</strong> 讓正確答案建設性干涉、錯誤答案抵銷。
  4. <strong>測量與古典後處理</strong>：以高機率測得關鍵特徵（如週期 `r` 或目標 `x*`），再用古典電腦完成最終求解。

<!--
這套「疊加 ➔ 相位標記 ➔ 干涉放大 ➔ 測量」四段式架構可統一理解本單元所有演算法，大幅減輕記憶負擔。
-->

---

<!-- header: '3.2 相位回踢與早期查詢演算法' -->

## 秘密武器：相位回踢（Phase Kickback）逐步推演

<div class="split55">
<div class="left">

### 🧮 為什麼目標位元會「反過來影響控制位元」？
將輔助目標位元預先製備在 <strong>|−⟩ = (1/√2)(|0⟩ − |1⟩)</strong>，再送入 <code>U<sub>f</sub> |x⟩|y⟩ = |x⟩|y ⊕ f(x)⟩</code>：
- **當 `f(x) = 0`**：  
  `|x⟩ · (|0⊕0⟩ − |1⊕0⟩)/√2 = (+1)|x⟩|−⟩`
- **當 `f(x) = 1`**：  
  `|x⟩ · (|0⊕1⟩ − |1⊕1⟩)/√2`  
  `= |x⟩ · (|1⟩ − |0⟩)/√2 = (−1)|x⟩|−⟩`
- <strong>合併寫成精簡通式</strong>：  
  <strong>U<sub>f</sub> |x⟩|−⟩ = (−1)<sup>f(x)</sup> |x⟩|−⟩</strong>

</div>
<div class="right">

### 💡 工程直覺與實戰範例（以 CNOT 為例）
- 輔助位元 `|−⟩` 看起來<strong>紋絲不動</strong>，實際上卻把 `f(x)` 的值「回踢」成輸入暫存器 `|x⟩` 前方的<strong>正負相位</strong>！
- <strong>CNOT 實例驗證</strong>：對 `|+⟩ ⊗ |−⟩` 施作 `CNOT(q0 ➔ q1)`：
  - `|0⟩|−⟩ ➔ +|0⟩|−⟩`
  - `|1⟩|−⟩ ➔ −|1⟩|−⟩`
  - 結果變為 <strong>|−⟩ ⊗ |−⟩</strong>——控制位元 `q0` 竟然從 `|+⟩` 被翻轉成 `|−⟩`！

</div>
</div>

<!--
相位回踢打破了古典電路中「控制線絕對不會被目標線改變」的直覺；它正是 Deutsch-Jozsa、Grover Oracle 與量子相位估計（QPE）的共同底層引擎。
-->

---

<!-- header: '3.2 相位回踢與早期查詢演算法' -->

## Deutsch 演算法（1985）：單一位元 1 次查詢的歷史起點

<strong>問題</strong>：給定黑箱函式 `f: {0, 1} ➔ {0, 1}`，共有 4 種可能，分為兩類：
- <strong>常數函式（Constant）</strong>：`f(0) = f(1)`（全 0 或全 1）。
- <strong>平衡函式（Balanced）</strong>：`f(0) ≠ f(1)`（恆等或反相）。
- <strong>古典最少需 2 次查詢</strong>（同時看 `f(0)` 與 `f(1)`）；<strong>Deutsch 演算法只需 1 次查詢！</strong>

<strong>三步代數追蹤</strong>（輸入 `|0⟩|1⟩` ➔ 經 `H⊗H` 變 `|+⟩|−⟩` ➔ 經 <code>U<sub>f</sub></code>）：
1. <strong>相位回踢後</strong>：<code>(1/√2)[ (−1)<sup>f(0)</sup>|0⟩ + (−1)<sup>f(1)</sup>|1⟩ ] ⊗ |−⟩</code>
2. <strong>提出共同相位 <code>(-1)<sup>f(0)</sup></code></strong>：
   - 若為<strong>常數</strong>（`f(0) = f(1)`）：第一位元為 `±|+⟩` ➔ 再過 `H` 閘 ➔ **100% 測得 `|0⟩`**！
   - 若為<strong>平衡</strong>（`f(0) ≠ f(1)`）：第一位元為 `±|−⟩` ➔ 再過 `H` 閘 ➔ **100% 測得 `|1⟩`**！

<!--
Deutsch 演算法雖然無法得知 f(0) 或 f(1) 各自的值，但卻用 1 次查詢直接萃取出全域性質 f(0) ⊕ f(1)，首次證明量子干涉可減少查詢次數。
-->

---

<!-- header: '3.2 相位回踢與早期查詢演算法' -->

## Deutsch-Jozsa 演算法（1992）：指數級查詢次數差距

將 Deutsch 問題推廣至 <strong>n 個輸入位元</strong> <code>f: {0, 1}<sup>n</sup> ➔ {0, 1}</code>，保證函式非<strong>常數</strong>即<strong>平衡</strong>：

- <strong>古典確定性演算法</strong>：最壞情況必須查詢 <strong>2<sup>n-1</sup> + 1</strong> 次（例如 `n = 50` 需超過 5 × 10<sup>14</sup> 次才能 100% 確定）。
- <strong>Deutsch-Jozsa 量子演算法（依然只需 1 次查詢！）</strong>：
  1. 對 n 個輸入位元施作 <code>H<sup>⊗n</sup></code>，輔助位元置於 `|−⟩`。
  2. 呼叫 <strong>1 次</strong> Oracle <code>U<sub>f</sub></code>，透過 Phase Kickback 寫入相位 <code>(−1)<sup>f(x)</sup></code>。
  3. 再對輸入暫存器施作 <code>H<sup>⊗n</sup></code> 並測量：
     - 計算測得全零態 `|00…0⟩` 的振幅：<strong>(1/2<sup>n</sup>) ∑<sub>x</sub> (−1)<sup>f(x)</sup></strong>
     - <strong>常數函式</strong>：所有項同號（全 +1 或全 −1）➔ 建設性干涉，測得 `|00…0⟩` 機率 <strong>100%</strong>！
     - <strong>平衡函式</strong>：一半 +1、一半 −1 完美抵銷 ➔ 破壞性干涉，測得 `|00…0⟩` 機率 <strong>0%</strong>！

<!--
雖然古典隨機演算法（BPP）只需查詢常數次就能以極高機率判斷常數或平衡，但 Deutsch-Jozsa 在「確定性 100% 無誤差」設定下首次展示了 O(1) vs O(2^n) 的指數分離。
-->

---

<!-- header: '3.2 相位回踢與早期查詢演算法' -->

## Bernstein-Vazirani 演算法：1 次查詢解出整串隱藏密鑰 `s`

- <strong>問題定義</strong>：黑箱函式隱藏了一組 n 位元秘密字串 <code>s ∈ {0, 1}<sup>n</sup></code>，定義為內積模 2：  
  <strong>f(x) = s · x (mod 2) = s<sub>0</sub>x<sub>0</sub> ⊕ s<sub>1</sub>x<sub>1</sub> ⊕ … ⊕ s<sub>n-1</sub>x<sub>n-1</sub></strong>
- <strong>古典解法</strong>：必須逐一輸入 `100…0`、`010…0` 等標準基底測試，最少需要 <strong>n 次查詢</strong>才能還原全部 n 個位元。
- <strong>量子解法（與 Deutsch-Jozsa 電路幾乎一模一樣！）</strong>：
  1. <code>H<sup>⊗n</sup></code> 建立均勻疊加 ➔ 呼叫 <strong>1 次</strong> Oracle 產生相位 <code>(−1)<sup>s·x</sup></code>。
  2. 再施作一次 <code>H<sup>⊗n</sup></code>：因為對任意 `s` 皆滿足 <code>H<sup>⊗n</sup> |s⟩ = (1/√2<sup>n</sup>) ∑ (−1)<sup>s·x</sup> |x⟩</code>，而 <code>H<sup>⊗n</sup></code> 是自己的反閘！
  3. <strong>結果</strong>：測量瞬間以 **100% 機率直接吐出完整隱藏密鑰 `|s⟩`**！

<div class="callout">
<strong>教學價值：</strong>Bernstein-Vazirani 示範了「將隱藏線性結構編碼進傅立葉／Hadamard 相位，再用逆轉換一次讀出整組秘密」的威力——這正是 Simon 與 Shor 演算法的前導思維！
</div>

<!--
將 1 次查詢讀出 n 個位元的秘密，展示量子演算法擅長抓取函式的「全域線性或週期結構」，而非逐筆窮舉。
-->

---

<!-- header: '3.3 Grover 搜尋演算法' -->

## Grover 演算法：非結構化搜尋的 O(√N) 平方根加速

<div class="split55">
<div class="left">

<svg viewBox="0 0 420 230" width="100%">
  <rect x="6" y="6" width="408" height="218" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="210" y="30" text-anchor="middle" font-size="13" font-weight="800" fill="#0b3c5d">振幅放大（Amplitude Amplification）兩步驟</text>
  <text x="108" y="54" text-anchor="middle" font-size="11.5" font-weight="700" fill="#475569">① Oracle 標記目標為負號</text>
  <line x1="26" y1="130" x2="190" y2="130" stroke="#64748b" stroke-width="1.5"/>
  <rect x="38" y="102" width="22" height="28" fill="#94a3b8"/>
  <rect x="70" y="102" width="22" height="28" fill="#94a3b8"/>
  <rect x="102" y="130" width="22" height="28" fill="#dc2626"/>
  <rect x="134" y="102" width="22" height="28" fill="#94a3b8"/>
  <text x="113" y="174" text-anchor="middle" font-size="11" font-weight="800" fill="#dc2626">目標 x*</text>
  <text x="208" y="126" text-anchor="middle" font-size="22" font-weight="800" fill="#0284c7">➔</text>
  <text x="312" y="54" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f766e">② 對平均值反轉（大幅放大！）</text>
  <line x1="230" y1="130" x2="394" y2="130" stroke="#64748b" stroke-width="1.5"/>
  <line x1="230" y1="114" x2="394" y2="114" stroke="#0284c7" stroke-width="1.2" stroke-dasharray="4,3"/>
  <rect x="242" y="118" width="22" height="12" fill="#cbd5e1"/>
  <rect x="274" y="118" width="22" height="12" fill="#cbd5e1"/>
  <rect x="306" y="64" width="22" height="66" fill="#0f766e"/>
  <rect x="338" y="118" width="22" height="12" fill="#cbd5e1"/>
  <text x="317" y="150" text-anchor="middle" font-size="11" font-weight="800" fill="#0f766e">機率暴增!</text>
  <text x="210" y="206" text-anchor="middle" font-size="11.5" font-weight="700" fill="#334155">重複約 (π/4)√N 次 ➔ 測得目標機率趨近 100%</text>
</svg>

</div>
<div class="right">

### 核心直覺與威力
- <strong>問題場景</strong>：在無排序的 <code>N = 2<sup>n</sup></code> 筆項目中，找出唯一滿足 `f(x*) = 1` 的目標 `x*`。
- <strong>Grover 迭代子 <code>G = D · U<sub>f</sub></code></strong>：
  1. <strong>Oracle <code>U<sub>f</sub></code></strong>：將目標 `|x*⟩` 振幅翻為負號（`−α`），其餘不變。
  2. **擴散算子 `D = 2|s⟩⟨s| − I`**：將所有振幅對平均值 `μ` 做鏡射反轉（<code>α<sub>i</sub> ➔ 2μ − α<sub>i</sub></code>），把負號的目標大幅推高！
- <strong>查詢次數</strong>：搜尋 100 萬筆資料，古典平均需 500,000 次，Grover 僅需約 <strong>785 次</strong>！

</div>
</div>

<!--
Grover 演算法不僅用於資料庫搜尋，更廣義的「振幅放大（Amplitude Amplification）」可將任何成功機率為 p 的隨機演算法從 O(1/p) 次重複加速至 O(1/√p) 次。
-->

---

<!-- header: '3.3 Grover 搜尋演算法' -->

## Grover 的二維旋轉幾何與「過度旋轉（Over-Rotation）」陷阱

把全部 `N` 個狀態簡化成二維平面上的兩個正交方向：橫軸為所有非目標態 <code>|w<sup>⊥</sup>⟩</code>，縱軸為目標態 `|w⟩`：

- **初始均勻疊加態 `|s⟩`**：與橫軸夾角為極小的 `θ`，其中 `sin(θ) = 1/√N ≈ θ`。
- <strong>兩次鏡射 ＝ 一次旋轉</strong>：
  - 每次 Grover 迭代（先對橫軸反射、再對 `|s⟩` 反射），都會把狀態向量朝目標軸 `|w⟩` **精準旋轉 `2θ` 角度**！
- <strong>最佳迭代次數推導</strong>：
  - 要從 `θ` 轉到縱軸 `π/2`（90°），需滿足 `(2k + 1)θ ≈ π/2` ➔ <strong>k ≈ (π/4)√N</strong>！
- <strong>⚠️ 過度旋轉陷阱（Over-Rotation）</strong>：
  - 如果你貪心多跑幾次迭代，向量就會<strong>轉過頭超過 90°</strong>，目標機率反而開始<strong>周期性下降</strong>甚至歸零！

<div class="callout">
<strong>工程實務提醒：</strong>與古典迭代「跑越久越準」截然不同，Grover 必須精準估算目標個數 M（最佳次數約 <code>(π/4)√(N/M)</code>），否則多算反而更差！
</div>

<!--
若未知解的數量 M，實務上可搭配量子計數（Quantum Counting，結合 QPE 與 Grover）或指數遞增步長策略來避免過度旋轉。
-->

---

<!-- header: '3.3 Grover 搜尋演算法' -->

## Grover 實戰數值推演（N = 4）與 BBBV 理論極限

<div class="split55">
<div class="left">

### 🧮 N = 4 資料庫（目標 `x* = |11⟩`）
1. <strong>初始均勻疊加</strong>：  
   四態振幅皆為 `[0.5, 0.5, 0.5, 0.5]`（機率各 25%）。
2. **① Oracle 反相目標 `|11⟩`**：  
   振幅變為 `[0.5, 0.5, 0.5, −0.5]`。  
   此時平均振幅 `μ = (0.5+0.5+0.5−0.5)/4 = 0.25`。
3. **② 對平均值 `μ = 0.25` 反轉（`2μ − α`）**：
   - 非目標態：`2(0.25) − 0.5 = 0`（<strong>完全抵銷！</strong>）
   - 目標態 `|11⟩`：`2(0.25) − (−0.5) = 1.0`
4. <strong>結果</strong>：僅 <strong>1 次</strong>查詢就以 <strong>100% 機率</strong>精準命中！

</div>
<div class="right">

### 🛡️ 嚴格最優性（BBBV 定理, 1997）
- Bennett、Bernstein、Brassard 與 Vazirani 已從資訊論嚴格證明：
  - 任何針對無結構黑箱的量子搜尋演算法，至少需要 <strong>Ω(√N)</strong> 次查詢。
- <strong>意義</strong>：
  - Grover 已達到理論極限，<strong>不可能</strong>存在 `O(log N)` 的通用黑箱量子搜尋！
  - 這也解釋了為何對稱加密（如 AES）面對量子電腦只需<strong>金鑰長度加倍</strong>（AES-128 ➔ AES-256）即可維持 128-bit 量子安全等級。

</div>
</div>

<!--
N = 4 時 sin(θ) = 1/2 對應 θ = 30°，經過 1 次迭代旋轉 2θ = 60° 恰好到達 30° + 60° = 90°，因此是唯一能以 100% 精準命中的特殊尺寸。
-->

---

<!-- header: '3.4 QFT 與量子相位估計（QPE）' -->

## 量子傅立葉轉換（QFT）vs. 古典快速傅立葉轉換（FFT）

| 比較項目 | 古典 FFT | 量子傅立葉轉換（QFT） |
| :--- | :--- | :--- |
| <strong>輸入規模</strong> | 長度 <code>N = 2<sup>n</sup></code> 的複數陣列 | `n` 個量子位元的 <code>2<sup>n</sup></code> 維機率幅向量 |
| <strong>運算複雜度</strong> | <code>O(N log N) = O(n · 2<sup>n</sup>)</code> 次算術 | <strong>O(n<sup>2</sup>)</strong> 個基本閘（近似版可降至 `O(n log n)`） |
| <strong>電路結構</strong> | 蝶形運算（Butterfly Network） | 僅由 `H` 閘 ＋ 受控相位旋轉閘 <code>CR<sub>k</sub></code> ＋ 末端 SWAP |
| <strong>輸出讀取限制</strong> | 可完整存於記憶體、讀取全部 `N` 個頻譜值 | 測量僅能抽樣 <strong>1 個頻率索引</strong>（無法印出完整頻譜） |

<div class="callout">
<strong>關鍵認知：</strong>QFT <strong>不能</strong>用來加速音訊／影像處理（因為光把資料載入量子態就要 O(N) 時間）；它的真正主戰場是<strong>從週期態中瞬間鎖定隱藏頻率 `k/r`</strong>！
</div>

<!--
QFT 將計算基底 |x⟩ 映射至 (1/√N) ∑ e^(2πi xk / N) |k⟩；在 n = 1000 個量子位元上，QFT 僅需約百萬個閘，而古典 FFT 則超過宇宙尺度。
-->

---

<!-- header: '3.4 QFT 與量子相位估計（QPE）' -->

## 量子相位估計（QPE）：量子演算法的瑞士刀引擎

<strong>核心問題</strong>：已知么正算子 `U` 及其特徵態 `|u⟩`，滿足 <code>U|u⟩ = e<sup>2πiφ</sup> |u⟩</code>（其中 `0 ≤ φ < 1`），如何高精準度估計未知相位 `φ`？

1. <strong>疊加計數暫存器</strong>：準備 `t` 個輔助位元（決定二進位精準度 `t` 位）施作 <code>H<sup>⊗t</sup></code>。
2. <strong>受控冪次演化（Phase Kickback）</strong>：依序對 `|u⟩` 施作受控 <code>U<sup>1</sup>, U<sup>2</sup>, U<sup>4</sup>, …, U<sup>2^(t-1)</sup></code>，把 `φ` 的二進位小數編碼成傅立葉基底相位！
3. <strong>逆量子傅立葉轉換（QFT<sup>†</sup>）</strong>：將相位資訊一口氣轉換回計算基底並測量，即得 `φ` 的 `t` 位元二進位近似值！

- <strong>兩大殺手級應用</strong>：
  - <strong>Shor 演算法</strong>：將模乘算子 `U|y⟩ = |a·y mod N⟩` 丟進 QPE，直接解出週期 `r`！
  - <strong>量子化學（容錯時代）</strong>：將分子哈密頓演化 <code>U = e<sup>−iHt</sup></code> 丟進 QPE，以指數精度算出分子基態能量！

<!--
QPE 是連接 QFT 與實務演算法的關鍵積木：只要能把問題轉化為某個么正矩陣的特徵值相位，QPE 就能成為高效的通用求解器。
-->

---

<!-- header: '3.5 Shor 質因數分解演算法' -->

## Shor 演算法（1994）：破解 RSA 的古典＋量子混合管線

<strong>天才歸約（數論）</strong>：將「大整數質因數分解 `N = p × q`」轉化為「**尋找模冪函式 <code>f(x) = a<sup>x</sup> mod N</code> 的最小正週期 `r`**」！

1. <strong>步驟 ①（古典前處理）</strong>：隨機選取 `1 < a < N`；先算 `gcd(a, N)`，若 `> 1` 則直接中獎！
2. <strong>步驟 ②（量子尋週期 Order Finding）</strong>：
   - 利用均勻疊加態計算模冪函式 <code>a<sup>x</sup> mod N</code>（或透過 QPE 估計模乘算子相位 `s/r`）。
   - 套用 <strong>QFT / QFT<sup>†</sup></strong> 並測量，測得值高度集中在 `s/r` 的附近峰值。
   - 用古典<strong>連分數展開（Continued Fractions）</strong>從測得的小數還原出週期 `r`。
3. <strong>步驟 ③（古典後處理）</strong>：
   - 檢查 `r` 為偶數且 <code>a<sup>r/2</sup> ≢ −1 (mod N)</code>（成功機率 ≥ 50%）。
   - 因為 <code>a<sup>r</sup> − 1 = (a<sup>r/2</sup> − 1)(a<sup>r/2</sup> + 1)</code> 必被 `N` 整除，計算 <strong>gcd(a<sup>r/2</sup> ± 1, N)</strong> 即得質因數 `p, q`！

<!--
Shor 演算法的複雜度僅為 O((log N)^3)，而目前已知最強的古典質因數分解演算法（通用數域篩法 GNFS）為次指數級；這也是 RSA、Diffie-Hellman 與橢圓曲線（ECC）面臨根本性威脅的原因。
-->

---

<!-- header: '3.5 Shor 質因數分解演算法' -->

## Shor 演算法手算小範例：分解 `N = 15`

讓我們親手追蹤一次完整流程，親眼見證「尋週期」如何神奇地吐出質因數：

1. **隨機選取 `a = 7`**（檢查 `gcd(7, 15) = 1`，互質）。
2. <strong>觀察模冪數列 <code>f(x) = 7<sup>x</sup> mod 15</code></strong>（由量子 QPE / QFT 高速找出週期）：
   - `x = 0`: <code>7<sup>0</sup> mod 15 = 1</code>
   - `x = 1`: <code>7<sup>1</sup> mod 15 = 7</code>
   - `x = 2`: <code>7<sup>2</sup> mod 15 = 49 mod 15 = 4</code>
   - `x = 3`: <code>7<sup>3</sup> mod 15 = 28 mod 15 = 13</code>
   - `x = 4`: <code>7<sup>4</sup> mod 15 = 91 mod 15 = 1</code> ➔ **發現週期 `r = 4`！**
3. <strong>古典後處理計算最大公因數</strong>：
   - `r = 4` 為偶數，且 <code>7<sup>4/2</sup> = 7<sup>2</sup> = 49 ≢ −1 (mod 15)</code> ✅
   - <code>gcd(7<sup>2</sup> − 1, 15) = gcd(48, 15) = 3</code>
   - <code>gcd(7<sup>2</sup> + 1, 15) = gcd(50, 15) = 5</code> ➔ **成功分解 `15 = 3 × 5`！**

<!--
對 2048 位元的 RSA 模數 N，古典電腦無法把 a^x mod N 展開找出週期（因為週期 r 可能大到 2^1000），但量子電腦透過 QPE 加上模冪電路只需多項式層級的閘數就能鎖定 s/r。
-->

---

<!-- header: '3.6 常見疑問與易混淆觀念（Q&A）' -->

## ❓ 常見疑問 Q&A（1/3）：量子電腦能多項式解 NP-Complete 嗎？

<div class="callout">
<strong>Q1：既然量子電腦這麼神，能用多項式時間破解旅行推銷員問題（TSP）或 3-SAT 等 NP-Complete 問題嗎？</strong><br>
<strong>A：學界普遍認為「不能」！</strong><br>
多數媒體誤把「質因數分解」當成 NP-Complete，其實質因數分解具備極特殊的<strong>數論週期結構</strong>（讓 QFT 得以產生尖銳干涉峰），但它被推測落在 P 與 NP-Complete 之間的 NP-Intermediate 區域。對於缺乏全域週期結構的 NP-Complete 問題，目前已知最通用的量子方法仍是 Grover 搜尋，只能把指數時間 <code>O(2<sup>n</sup>)</code> 降為 <code>O(2<sup>n/2</sup>)</code>——雖然快很多，本質上仍是<strong>指數級</strong>！
</div>

- <strong>實務啟示</strong>：
  - 遇到組合最佳化（TSP、排程、Max-Cut）時，量子電腦不是「瞬間精準秒殺」，而是透過 QAOA 或量子啟發式演算法尋求<strong>更佳近似解或平方根級加速</strong>。

<!--
這是資工領域最常被誤傳的量子神話之一；清楚區分「質因數分解 ∈ BQP」與「NP-Complete ⊄ BQP（推測）」是判斷量子商業宣傳真偽的試金石。
-->

---

<!-- header: '3.6 常見疑問與易混淆觀念（Q&A）' -->

## ❓ 常見疑問 Q&A（2/3）：Grover 過度旋轉與 QFT 應用限制

<div class="callout">
<strong>Q2：為什麼 Grover 演算法「多跑幾次迭代」反而讓正確率變差？</strong><br>
<strong>A：</strong>因為 Grover 迭代在幾何上不是「收斂到穩定點」，而是<strong>在二維圓周上做等速旋轉</strong>！每次迭代固定往前轉 <code>2θ</code> 角度，當轉到 90°（<code>k ≈ (π/4)√N</code>）時機率最高；若繼續多轉，向量就會越過 90° 往 180° 走，目標機率就像正弦波 <code>sin<sup>2</sup>((2k+1)θ)</code> 一樣重新跌回 0！
</div>

<div class="callout">
<strong>Q3：既然 QFT 是 O(n<sup>2</sup>) 而古典 FFT 是 O(n·2<sup>n</sup>)，以後可以用量子電腦超高速做 MP3 壓縮或影像 FFT 嗎？</strong><br>
<strong>A：不行！</strong>原因有二：① <strong>資料載入瓶頸（Input Bottleneck）</strong>：把 <code>N = 2<sup>n</sup></code> 筆古典音訊樣本載入量子振幅本身就要 O(N) 時間；② <strong>輸出讀取瓶頸</strong>：測量一次 QFT 只能讀出 1 個頻率點，無法把完整頻譜輸出存檔。
</div>

<!--
「載入與讀出瓶頸（Data Loading / Readout Bottleneck）」是評估所有宣稱指數加速的量子訊號處理或量子機器學習論文時，必須第一時間檢查的關鍵前提。
-->

---

<!-- header: '3.6 常見疑問與易混淆觀念（Q&A）' -->

## 💡 易混淆觀念辨析（3/3）：Shor 對 RSA vs. Grover 對 AES 的不同衝擊

| 比較面向 | 非對稱密碼（RSA / DH / ECC） | 對稱密碼與雜湊（AES / SHA-256） |
| :--- | :--- | :--- |
| <strong>主要量子威脅</strong> | <strong>Shor 演算法</strong>（指數加速） | <strong>Grover 演算法</strong>（平方根加速） |
| <strong>破解複雜度變化</strong> | 次指數級 ➔ <strong>多項式時間 O((log N)<sup>3</sup>)</strong> | <code>O(2<sup>k</sup>)</code> ➔ <strong>O(2<sup>k/2</sup>)</strong>（有效位元減半） |
| <strong>單純加長金鑰有效嗎？</strong> | <strong>無效！</strong> RSA-2048 加倍到 4096 僅多 8 倍運算 | <strong>完全有效！</strong> AES-128 升級為 <strong>AES-256</strong> 即具 128-bit 量子安全 |
| <strong>資安防禦策略</strong> | 必須<strong>徹底更換數學基礎</strong>（遷移至 NIST PQC） | 維持現有標準並採用 <strong>AES-256 / SHA-384</strong> 即可 |

<div class="callout">
<strong>核心結論：</strong>量子電腦<strong>不會</strong>讓所有加密都失效！它徹底擊垮的是仰賴「質因數分解與離散對數」的公開金鑰體系，而對稱加密與雜湊函數只要加倍金鑰長度便安然無恙。
</div>

<!--
此表直接銜接 Unit 05 的 NIST 後量子密碼標準化決策：NIST 優先標準化的是取代 RSA/ECC 的金鑰封裝（ML-KEM）與數位簽章（ML-DSA），而非取代 AES。
-->

---

<!-- header: '3.7 觀念檢測與總表複習' -->

### 觀念檢測：Grover vs. Shor 對資安的衝擊 (CCQ 1)

<div class="ccq-box" data-answer="A" data-explain="Shor 演算法在多項式時間內破解 RSA 與 ECC（指數加速），因此必須更換為後量子密碼；Grover 僅提供平方根加速，對稱加密將 AES-128 升級為 AES-256 即可保持 128-bit 量子安全強度。">

<strong>比較 Shor 演算法與 Grover 演算法對現行密碼系統的威脅程度，下列何者最精確？</strong>

- <strong>A.</strong> Shor 對 RSA／ECC 具指數級威脅須全面汰換；Grover 僅使對稱金鑰強度減半，改用 AES-256 即可防禦。
- <strong>B.</strong> Grover 可在多項式時間內直接破解 AES-256，而 Shor 僅能對 RSA 提供平方根等級的微幅加速。
- <strong>C.</strong> 兩者皆僅能加速雜湊函數的暴力碰撞搜尋，對公開金鑰密碼學（RSA／ECC）並無實質威脅。
- <strong>D.</strong> 只要將 RSA 金鑰長度從 2048 位元加倍至 4096 位元，即可完全免疫 Shor 演算法的多項式攻擊。

</div>

<!--
此題直接連結量子演算法複雜度與資安實務決策：RSA-4096 面對 O((log N)^3) 僅增加 8 倍運算量，遠不足以防禦 Shor。
-->

---

<!-- header: '3.7 觀念檢測與總表複習' -->

### 觀念檢測：相位回踢與 Deutsch-Jozsa (CCQ 2)

<div class="ccq-box" data-answer="B" data-explain="相位回踢將輔助目標位元設為 |−⟩，使 Oracle 輸出變為 (−1)^f(x) |x⟩|−⟩，讓函式值轉化為輸入態的正負相對相位，供後續 Hadamard 干涉放大。">

<strong>在 Deutsch-Jozsa 與 Bernstein-Vazirani 演算法中，將輔助目標位元初始化為 |−⟩ 的核心目的是什麼？</strong>

- <strong>A.</strong> 為了在呼叫 Oracle 之前就先對輸入暫存器進行測量，避免多量子位元之間產生糾纏。
- <strong>B.</strong> 為了觸發相位回踢，將黑箱函式值 f(x) 寫成輸入疊加態的正負相位 (−1)<sup>f(x)</sup> 供干涉使用。
- <strong>C.</strong> 為了將不可逆的古典黑箱函式強制降維，使輸出位元數減少為原本的一半以節省硬體。
- <strong>D.</strong> 為了讓後續的 Hadamard 閘把所有輸入狀態都轉換為古典混合態，確保每次測量隨機分布。

</div>

<!--
CCQ 2 檢核是否真正理解 Phase Kickback 在量子查詢演算法中的關鍵地位。
-->

---

<!-- header: '3.7 觀念檢測與總表複習' -->

### 觀念檢測：BQP 複雜度與 Grover 過度旋轉 (CCQ 3)

<div class="ccq-box" data-answer="C" data-explain="Grover 每次迭代皆朝目標向量固定旋轉 2θ，超過最佳次數 (π/4)√N 後會發生過度旋轉（Over-rotation），導致測得目標的機率反而下降。">

<strong>關於 Grover 演算法的迭代特性與理論極限，下列敘述何者最正確？</strong>

- <strong>A.</strong> 只要不斷增加 Grover 迭代次數，測得正確目標的機率就會單調遞增並穩定收斂至 100%。
- <strong>B.</strong> 透過結合 QFT 優化擴散算子，可將無結構黑箱搜尋的量子複雜度進一步推進至 O(log N)。
- <strong>C.</strong> 迭代次數約為 (π/4)√N 時目標機率最高，若繼續過度旋轉反而會讓目標測量機率下降。
- <strong>D.</strong> Grover 演算法已嚴格證明所有 NP-Complete 問題皆屬於 BQP，能在多項式時間內精準求解。

</div>

<!--
CCQ 3 同時檢核 Grover 的旋轉幾何直覺、BBBV 理論下界與 BQP vs NP-Complete 的邊界認知。
-->

---

<!-- header: '3.7 觀念檢測與總表複習' -->

## 第三單元演算法總表與即時填空複習

| 演算法 | 核心問題 | 古典複雜度 | 量子複雜度 | 加速等級 |
| :--- | :--- | :--- | :--- | :--- |
| <strong>Deutsch-Jozsa</strong> | 判別常數／平衡函式 | O(2<sup>n</sup>) | <strong>O(1)</strong> | 指數加速（確定性） |
| <strong>Bernstein-Vazirani</strong> | 還原隱藏密鑰 `s` | O(n) | <strong>O(1)</strong> | 線性至常數加速 |
| <strong>Grover</strong> | 非結構化搜尋 | O(N) | <strong>O(√N)</strong> | 平方根加速（BBBV 最優） |
| <strong>Shor</strong> | 大整數質因數分解 | 次指數級 | <strong>O((log N)<sup>3</sup>)</strong> | 指數加速（破 RSA/ECC） |

1. 將 Oracle 函式值寫入輸入態正負號的技巧稱為 <span class="quiz-blank" data-answer="相位回踢 (Phase Kickback)"></span>。
2. Grover 演算法迭代過多導致目標機率反降的現象稱為 <span class="quiz-blank" data-answer="過度旋轉 (Over-rotation)"></span>。
3. Shor 演算法將質因數分解歸約為尋找模冪函式的 <span class="quiz-blank" data-answer="週期 (Period / Order)"></span>，並以 <span class="quiz-blank" data-answer="量子傅立葉轉換 (QFT)"></span> 與 QPE 求解。

> ➡️ <strong>下一單元預告（Unit 04）</strong>：既然 Shor 威力如此驚人，為什麼今天 RSA 還沒被破解？答案就在<strong>量子雜訊、NISQ 硬體與表面碼容錯（QEC）</strong>！

<!--
完成經典演算法後，下一單元將進入真實世界的物理硬體與容錯工程。
-->
