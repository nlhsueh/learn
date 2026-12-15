---
marp: true
theme: ase-theme
_class: lead
paginate: true
header: '量子電腦 | 第一單元：量子力學直覺與量子位元'
footer: '[nlh·learn](../../../index.html) · [⚛️ 量子電腦 (QC)](../../index.html) <span class="footer-nav-group"><a class="footer-ch-nav" href="qc02_gates.html" title="下一單元：Ch 02 量子閘、量子電路與糾纏">›</a></span>'
---

# ⚛️ 量子電腦（Quantum Computing）

### 第一單元：量子力學直覺與量子位元（Qubits）

<strong>個人系統化學習教材（大學進階規格 · 含常見疑問 Q&A）</strong>  
逢甲大學 資訊工程學系 · nlh-learn

<!--
本單元奠定量子運算的數學與物理直覺：從古典位元（Bit）的二元確定性出發，系統化掌握狄拉克符號、複數機率幅疊加態、全域與相對相位、多量子位元張量積、布洛赫球幾何與不同基底測量機制。
-->

---

<!-- _class: outline outline-slide -->

## 第一單元：學習藍圖與核心架構

<div class="outline-columns">
  <div>
    <h3>第一部分：數學直覺與疊加本質</h3>
    <ul>
      <li><a href="#3"><b>1.1 為什麼需要量子電腦？</b></a> 指數牆與費曼的物理動機。</li>
      <li><a href="#5"><b>1.2 古典位元與狄拉克符號：</b></a> Qubit、Bra-Ket 與波干涉本質。</li>
      <li><a href="#8"><b>1.3 玻恩法則與相位：</b></a> 歸一化計算、全域相位 vs. 相對相位。</li>
      <li><a href="#11"><b>1.4 張量積與布洛赫球：</b></a> 2<sup>n</sup> 空間爆炸與三維球面座標。</li>
    </ul>
  </div>
  <div>
    <h3>第二部分：測量、迷思破解與檢核</h3>
    <ul>
      <li><a href="#14"><b>1.5 量子測量與基底切換：</b></a> 不可逆塌縮、Shots 與 Z / X 基底測量。</li>
      <li><a href="#16"><b>1.6 常見疑問與易混淆觀念：</b></a> 3 頁精選 Q&A 與迷思深度辨析。</li>
      <li><a href="#19"><b>1.7 觀念檢測與填空複習：</b></a> 3 題互動 CCQ 與即時術語檢核。</li>
    </ul>
  </div>
</div>

<!--
本單元學習重點在於破除「疊加態＝同時是 0 又是 1」的科普簡化，改以「複數希爾伯特空間的線性組合、相位關係與建設性／破壞性干涉」建立嚴謹的量子運算直覺。
-->

---

<!-- _class: lead -->
<!-- header: '1.1 為什麼需要量子電腦？' -->

# <strong>1.1 為什麼需要量子電腦？</strong>

> 「自然界不是古典的，如果你想模擬自然界，你最好讓它成為量子力學的。」  
> — *Richard Feynman (1982)*

<!--
1982 年物理學家費曼指出，以古典電腦精確模擬 N 個相互作用的量子粒子所需記憶體隨 2 的 N 次方指數成長，這正是量子電腦最初被構想的核心物理動機。
-->

---

<!-- header: '1.1 為什麼需要量子電腦？' -->

## 古典運算的結構性瓶頸：指數牆（Exponential Wall）

| 問題領域 | 代表性難題 | 古典電腦複雜度 | 量子電腦潛力 |
| :--- | :--- | :--- | :--- |
| <strong>分子與材料模擬</strong> | 固氮酵素 FeMo-co 基態能量 | 空間隨電子軌域 2<sup>N</sup> 爆炸 | 原生以 Qubit 映射電子態 |
| <strong>密碼學與數論</strong> | 大整數質因數分解（RSA-2048） | 次指數級（需數百萬年） | Shor 演算法多項式時間 O((log N)<sup>3</sup>) |
| <strong>非結構化搜尋</strong> | N 筆無序資料庫搜尋目標 | 線性時間 O(N) | Grover 演算法平方根加速 O(√N) |
| <strong>組合最佳化</strong> | 物流路徑、投資組合配置 | NP-hard 組合爆炸 | QAOA / 量子退火啟發式加速 |

<div class="callout">
<strong>關鍵認知：</strong>量子電腦<strong>不是</strong>「所有任務都比較快的超級 CPU」，而是針對具備特定數學結構（週期性、對稱性、量子多體模擬）問題的專用加速器。
</div>

<!--
務必區分「全域加速」與「結構化加速」：一般文書、資料庫 CRUD、串流影音不會因量子電腦變快；量子優勢集中在能利用量子干涉放大正確答案機率的特定演算法。
-->

---

<!-- header: '1.2 古典位元與狄拉克符號' -->

## 古典位元（Bit）vs. 量子位元（Qubit）

<div class="split55">
<div class="left">

### 🔌 古典位元（Classical Bit）
- 任一時刻只能處於確定狀態 <strong>0</strong> 或 <strong>1</strong>。
- 物理實作：電晶體高／低電壓。
- <strong>N 個位元</strong>同時只能表示 2<sup>N</sup> 種狀態中的 <strong>1 種</strong>。
- 讀取（Read）不會破壞原本數值，可任意複製備份。

</div>
<div class="right">

### ⚛️ 量子位元（Quantum Bit / Qubit）
- 處於基底態 <code>|0⟩</code> 與 <code>|1⟩</code> 的線性疊加態：  
  <strong>|ψ⟩ = α|0⟩ + β|1⟩</strong>
- α, β ∈ ℂ 為<strong>複數機率幅（Probability Amplitudes）</strong>。
- <strong>N 個量子位元</strong>可同時張成 2<sup>N</sup> 維複數希爾伯特空間。
- 測量會導致狀態塌縮，且受<strong>不可複製定理</strong>限制。

</div>
</div>

<!--
一個單量子位元在數學上是二維複數向量空間 ℂ² 中的單位向量。當 N = 300 個無雜訊邏輯量子位元糾纏時，其狀態空間維度 2^300 已超越可觀測宇宙中的原子總數。
-->

---

<!-- header: '1.2 古典位元與狄拉克符號' -->

## 狄拉克符號（Dirac Bra-Ket Notation）快速上手

量子力學使用極為簡潔的「括號符號」表達線性代數中的行向量、列向量與內積：

| 符號名稱 | 記法 | 線性代數對應 | 計算基底範例 |
| :--- | :---: | :--- | :--- |
| <strong>Ket（右矢）</strong> | <code>&#124;ψ⟩</code> | 複數<strong>行向量</strong>（Column Vector） | <code>&#124;0⟩ = [1, 0]ᵀ</code>，<code>&#124;1⟩ = [0, 1]ᵀ</code> |
| <strong>Bra（左矢）</strong> | <code>⟨ψ&#124;</code> | Ket 的<strong>共軛轉置</strong>（Conjugate Transpose） | 若 <code>&#124;ψ⟩ = [α, β]ᵀ</code>，則 <code>⟨ψ&#124; = [α*, β*]</code> |
| <strong>內積（Bracket）</strong> | <code>⟨φ&#124;ψ⟩</code> | 兩向量之<strong>複數內積</strong>（純量） | <code>⟨0&#124;0⟩ = 1</code>，<code>⟨0&#124;1⟩ = 0</code>（正交歸一） |
| <strong>外積（Outer Product）</strong> | <code>&#124;ψ⟩⟨φ&#124;</code> | 形成<strong>線性算子矩陣</strong> | <code>&#124;0⟩⟨0&#124; = [[1, 0], [0, 0]]</code>（投影算子） |

<div class="callout">
<strong>直覺口訣：</strong>看到 <code>⟨φ|ψ⟩</code> 就想成「狀態 <code>|ψ⟩</code> 在 <code>|φ⟩</code> 方向上的投影長度」；其絕對值平方 <code>|⟨φ|ψ⟩|<sup>2</sup></code> 即為測得 <code>|φ⟩</code> 的機率！
</div>

<!--
狄拉克符號將幾何與代數高度統一：基底 {|0⟩, |1⟩} 構成標準正交基底（Orthonormal Basis），滿足 ⟨0|0⟩ = ⟨1|1⟩ = 1 與 ⟨0|1⟩ = ⟨1|0⟩ = 0。
-->

---

<!-- header: '1.2 古典位元與狄拉克符號' -->

## 破除最大迷思：疊加態不等於「機率硬幣」

- ❌ <strong>常見誤解</strong>：以為疊加態就是「蓋住的硬幣，50% 正面、50% 反面，只是我們還沒偷看」。
- ✅ <strong>真實本質</strong>：
  - 古典機率永遠是<strong>非負實數</strong>（0 到 1），兩條運算路徑只能相加，絕對無法互相抵銷。
  - 量子機率幅 α、β 是<strong>複數（兼具大小與相位 Phase）</strong>，不同路徑可產生波干涉：
    - <strong>建設性干涉（Constructive Interference）</strong>：正確答案的機率幅同相疊加、被大幅放大。
    - <strong>破壞性干涉（Destructive Interference）</strong>：錯誤答案的機率幅反相抵銷、趨近於 0。

<div class="callout">
<strong>一句話核心：</strong>量子計算的本質是「<strong>精心編排複數機率幅的波干涉</strong>」，讓錯誤答案互相消滅、正確答案浮現。
</div>

<!--
這是區分「古典隨機演算法（BPP）」與「量子演算法（BQP）」最根本的數學分水嶺：古典馬可夫轉移矩陣元素皆非負，而量子演化由么正矩陣（Unitary Matrix）主導，允許負號與複數相位互相抵銷。
-->

---

<!-- header: '1.3 玻恩法則與相位' -->

## 玻恩法則（Born Rule）與歸一化條件

針對任意單量子位元狀態 <strong>|ψ⟩ = α|0⟩ + β|1⟩</strong>：

1. <strong>測量機率（Born Rule）</strong>：
   - 量測得到 `0` 的機率：<strong>P(0) = |α|<sup>2</sup> = α*α</strong>
   - 量測得到 `1` 的機率：<strong>P(1) = |β|<sup>2</sup> = β*β</strong>
2. <strong>歸一化約束（Normalization）</strong>：
   - 所有可能結果的機率總和必為 1：<strong>|α|<sup>2</sup> + |β|<sup>2</sup> = 1</strong>
3. <strong>兩組最常見的等權重疊加態（X 基底）</strong>：
   - <strong>|+⟩ = (1/√2)|0⟩ + (1/√2)|1⟩</strong> ➔ 測得 0 與 1 機率各 50%，相對相位為 `0`。
   - <strong>|−⟩ = (1/√2)|0⟩ − (1/√2)|1⟩</strong> ➔ 測得 0 與 1 機率同樣各 50%，但相對相位差 `π`！

<!--
|+⟩ 與 |−⟩ 在 Z 基底（計算基底）直接測量時機率分布完全相同（各 50%），但在通過 Hadamard 閘轉換後，|+⟩ 會 100% 回到 |0⟩，|−⟩ 則會 100% 回到 |1⟩，這直接證明相對相位帶有實質可觀測的物理資訊。
-->

---

<!-- header: '1.3 玻恩法則與相位' -->

## 實戰演練：複數機率幅歸一化與機率計算

<div class="split55">
<div class="left">

### 🧮 例題一：含虛數 i 的量子態
給定量子態 <code>|ψ⟩ = (3/5)|0⟩ + (4i/5)|1⟩</code>：
1. <strong>檢查歸一化</strong>：  
   <code>|3/5|<sup>2</sup> + |4i/5|<sup>2</sup> = 9/25 + 16/25 = 1</code> ✅
2. <strong>計算測量機率</strong>：
   - <code>P(0) = |3/5|<sup>2</sup> = 9/25 = 36%</code>
   - <code>P(1) = |4i/5|<sup>2</sup> = (4i)(-4i)/25 = 16/25 = 64%</code>
3. <strong>常見陷阱</strong>：計算 <code>|4i/5|<sup>2</sup></code> 是取<strong>模長平方</strong>（必為正實數），切勿寫成 <code>(4i/5)<sup>2</sup> = -16/25</code>！

</div>
<div class="right">

### 🧮 例題二：將任意向量歸一化
若某演算法推導出未歸一化向量 <code>|v⟩ = 1|0⟩ + (1+i)|1⟩</code>：
1. <strong>計算向量範數平方</strong>：  
   <code>‖v‖<sup>2</sup> = |1|<sup>2</sup> + |1+i|<sup>2</sup> = 1 + (1<sup>2</sup> + 1<sup>2</sup>) = 3</code>
2. <strong>除以範數 √3 得到合法量子態</strong>：  
   <code>|ψ⟩ = (1/√3)|0⟩ + ((1+i)/√3)|1⟩</code>
3. <strong>驗證機率</strong>：  
   <code>P(0) = 1/3 ≈ 33.3%</code>，<code>P(1) = 2/3 ≈ 66.7%</code>

</div>
</div>

<!--
虛數模長平方公式 |a + bi|^2 = a^2 + b^2 是量子計算最常使用的基本功，確保所有計算出的機率皆落在 [0, 1] 實數區間。
-->

---

<!-- header: '1.3 玻恩法則與相位' -->

## 全域相位（Global Phase）vs. 相對相位（Relative Phase）

| 比較面向 | 全域相位（Global Phase） | 相對相位（Relative Phase） |
| :--- | :--- | :--- |
| <strong>數學形式</strong> | <code>e<sup>iγ</sup> &#124;ψ⟩ = e<sup>iγ</sup>(α&#124;0⟩ + β&#124;1⟩)</code> | <code>α&#124;0⟩ + e<sup>iφ</sup> β&#124;1⟩</code> |
| <strong>典型例子</strong> | <code>&#124;ψ⟩</code> 與 <code>−&#124;ψ⟩</code> 或 <code>i&#124;ψ⟩</code> | <code>&#124;+⟩ = (&#124;0⟩+&#124;1⟩)/√2</code> vs. <code>&#124;−⟩ = (&#124;0⟩−&#124;1⟩)/√2</code> |
| <strong>對測量機率的影響</strong> | <code>&#124;e<sup>iγ</sup>α&#124;<sup>2</sup> = &#124;α&#124;<sup>2</sup></code>，<strong>完全無影響</strong> | Z 基底相同，但經旋轉或 H 閘後<strong>結果截然不同</strong> |
| <strong>物理可觀測性</strong> | <strong>不可觀測</strong>（代表同一個物理量子態） | <strong>完全可觀測</strong>（量子干涉與演算法核心） |

<div class="callout">
<strong>檢驗技巧：</strong>兩個量子態若只差一個整體常數因子 <code>e<sup>iγ</sup></code>，它們在布洛赫球上對應<strong>完全相同的點</strong>；若差在 <code>|0⟩</code> 與 <code>|1⟩</code> 之間的相位差 <code>φ</code>，則在球面上位於不同經度！
</div>

<!--
需要注意：雖然單獨系統的全域相位不可觀測，但若該操作被放入「受控閘（Controlled Gate）」中，原本的局部全域相位會轉化為控制位元的相對相位，這正是 Unit 03 相位回踢（Phase Kickback）的物理本質。
-->

---

<!-- header: '1.4 張量積與布洛赫球' -->

## 多量子位元與張量積（Tensor Product ⊗）

如何描述 2 個以上獨立量子位元的聯合狀態？答案是<strong>張量積（Kronecker Product）</strong>：

- <strong>雙量子位元基底（2<sup>2</sup> = 4 維）</strong>：
  - `|00⟩ = |0⟩ ⊗ |0⟩ = [1, 0, 0, 0]ᵀ`
  - `|01⟩ = |0⟩ ⊗ |1⟩ = [0, 1, 0, 0]ᵀ`
  - `|10⟩ = |1⟩ ⊗ |0⟩ = [0, 0, 1, 0]ᵀ`
  - `|11⟩ = |1⟩ ⊗ |1⟩ = [0, 0, 0, 1]ᵀ`
- <strong>聯合疊加態展開範例</strong>：
  - `|+⟩ ⊗ |0⟩ = (1/√2)(|0⟩ + |1⟩) ⊗ |0⟩ = (1/√2)|00⟩ + (1/√2)|10⟩`
- <strong>指數級規模擴張</strong>：
  - <strong>n 個 Qubit</strong> 需要 <strong>2<sup>n</sup> 個複數機率幅</strong>來完整描述。
  - `n = 50` ➔ 約 16 PB 記憶體（逼近超級電腦上限）；`n = 300` ➔ 超過宇宙原子總數！

<!--
張量積與古典向量串接（維度相加 n+m）完全不同，量子複合系統的希爾伯特空間維度是相乘（2^n × 2^m = 2^(n+m)），這也是古典電腦難以模擬量子多體系統的根本數學原因。
-->

---

<!-- header: '1.4 張量積與布洛赫球' -->

## 布洛赫球：單一 Qubit 的三維幾何視覺化

<div class="split55">
<div class="left">

<svg viewBox="0 0 360 320" width="100%" style="max-height:360px;">
  <defs>
    <radialGradient id="bsphere" cx="38%" cy="32%" r="65%">
      <stop offset="0%" stop-color="#e0f2fe" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#bae6fd" stop-opacity="0.35"/>
    </radialGradient>
  </defs>
  <circle cx="180" cy="160" r="115" fill="url(#bsphere)" stroke="#0b3c5d" stroke-width="2"/>
  <ellipse cx="180" cy="160" rx="115" ry="34" fill="none" stroke="#328cc1" stroke-width="1.5" stroke-dasharray="5,4"/>
  <line x1="180" y1="25" x2="180" y2="295" stroke="#0b3c5d" stroke-width="1.5"/>
  <line x1="50" y1="160" x2="310" y2="160" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4,3"/>
  <line x1="180" y1="160" x2="248" y2="92" stroke="#dc2626" stroke-width="3.2"/>
  <circle cx="248" cy="92" r="5.5" fill="#dc2626"/>
  <text x="180" y="18" text-anchor="middle" font-size="14" font-weight="800" fill="#0b3c5d">|0⟩ (+Z 北極)</text>
  <text x="180" y="313" text-anchor="middle" font-size="14" font-weight="800" fill="#0b3c5d">|1⟩ (-Z 南極)</text>
  <text x="316" y="164" font-size="13" font-weight="700" fill="#0369a1">|+⟩ (+X)</text>
  <text x="10" y="164" font-size="13" font-weight="700" fill="#0369a1">|−⟩ (-X)</text>
  <text x="256" y="88" font-size="14" font-weight="800" fill="#dc2626">|ψ⟩ (θ, φ)</text>
</svg>

</div>
<div class="right">

### 球面座標參數化
- <strong>|ψ⟩ = cos(θ/2)|0⟩ + e<sup>iφ</sup> sin(θ/2)|1⟩</strong>
- <strong>極角 θ</strong>（0 到 π）：決定測得 `|0⟩` 與 `|1⟩` 的機率比重。
  - 北極 `θ = 0` ➔ `|0⟩`
  - 南極 `θ = π` ➔ `|1⟩`
  - 赤道 `θ = π/2` ➔ 50/50 疊加態
- <strong>方位角 φ</strong>（0 到 2π）：代表<strong>相對相位（Relative Phase）</strong>。
- <strong>幾何直覺</strong>：所有單量子閘操作，本質上都是將布洛赫向量繞 X、Y、Z 軸進行<strong>三維剛體旋轉</strong>！

</div>
</div>

<!--
布洛赫球移除了不可觀測的全域相位，將原本兩個複數（四個實數自由度）加上歸一化條件後，精準降維至兩個角度自由度 (θ, φ)。需注意：正交態（如 |0⟩ 與 |1⟩）在球面上夾角為 180 度而非 90 度。
-->

---

<!-- header: '1.4 張量積與布洛赫球' -->

## 布洛赫球六大基準座標速查表

| 量子態名稱 | 代數表達式 | 極角 θ | 方位角 φ | 球面軸向 | Z 基底測得 0 機率 |
| :--- | :--- | :---: | :---: | :---: | :---: |
| <strong>計算基底 <code>&#124;0⟩</code></strong> | <code>1&#124;0⟩ + 0&#124;1⟩</code> | `0` | 任意 | <strong>+Z（北極）</strong> | 100% |
| <strong>計算基底 <code>&#124;1⟩</code></strong> | <code>0&#124;0⟩ + 1&#124;1⟩</code> | `π` | 任意 | <strong>−Z（南極）</strong> | 0% |
| <strong>Hadamard <code>&#124;+⟩</code></strong> | <code>(1/√2)(&#124;0⟩ + &#124;1⟩)</code> | `π/2` | `0` | <strong>+X（赤道）</strong> | 50% |
| <strong>Hadamard <code>&#124;−⟩</code></strong> | <code>(1/√2)(&#124;0⟩ − &#124;1⟩)</code> | `π/2` | `π` | <strong>−X（赤道）</strong> | 50% |
| <strong>圓偏振 <code>&#124;+i⟩</code></strong> | <code>(1/√2)(&#124;0⟩ + i&#124;1⟩)</code> | `π/2` | `π/2` | <strong>+Y（赤道）</strong> | 50% |
| <strong>圓偏振 <code>&#124;−i⟩</code></strong> | <code>(1/√2)(&#124;0⟩ − i&#124;1⟩)</code> | `π/2` | `3π/2` | <strong>−Y（赤道）</strong> | 50% |

<div class="callout">
<strong>幾何規律：</strong>球面上任何一組「<strong>互為對蹠點（相差 180°）</strong>」的狀態，在希爾伯特空間中都是互相正交（內積為 0）的合法測量基底！
</div>

<!--
熟悉這六個軸向基準點（±Z, ±X, ±Y），就能在 Unit 02 不靠繁瑣矩陣乘法、直接用心算追蹤 Pauli-X/Y/Z、H、S 與 T 閘的旋轉軌跡。
-->

---

<!-- header: '1.5 量子測量與基底切換' -->

## 量子測量（Measurement）與不可逆塌縮

- <strong>量子系統的雙重演化法則</strong>：
  1. <strong>未測量時（封閉演化）</strong>：遵循薛丁格方程式，為<strong>可逆的么正變換（Unitary Evolution）</strong>，資訊完整保留。
  2. <strong>測量瞬間（投影塌縮）</strong>：量子態瞬間不可逆地投影至某個特徵基底（如 `|0⟩` 或 `|1⟩`），其餘疊加振幅永久消失。
- <strong>工程實務的直接後果</strong>：
  - 無法像古典程式用 `print()` 在程式中途偷看量子暫存器數值——<strong>偷看就會破壞疊加態與干涉</strong>！
  - 必須重複執行同一個量子電路數千次（稱為 <strong>Shots</strong>，例如 `shots=4096`），統計各輸出位元串的頻率分布來估計機率幅平方。

<!--
在實務量子程式設計（如 Qiskit）中，無法在真實量子晶片上設中斷點檢視狀態向量；唯有在古典模擬器（Statevector Simulator）能窺探內部複數振幅，真機只能透過統計抽樣或量子態層析（State Tomography）重建。
-->

---

<!-- header: '1.5 量子測量與基底切換' -->

## 換個角度看世界：Z 基底 vs. X 基底測量

測量結果並非只取決於量子態本身，更取決於<strong>你選擇的測量基底（Measurement Basis）</strong>！

<div class="split55">
<div class="left">

### 📏 在 Z 基底 `{|0⟩, |1⟩}` 測量 `|+⟩`
- `|+⟩ = (1/√2)|0⟩ + (1/√2)|1⟩`
- 測得 `|0⟩` 機率 = <code>|⟨0|+⟩|<sup>2</sup> = 50%</code>
- 測得 `|1⟩` 機率 = <code>|⟨1|+⟩|<sup>2</sup> = 50%</code>
- <strong>結果完全隨機！</strong>且測量後狀態塌縮為 `|0⟩` 或 `|1⟩`。

</div>
<div class="right">

### 📐 在 X 基底 `{|+⟩, |−⟩}` 測量 `|+⟩`
- 因為 `|+⟩` 本身就是 X 基底向量：
- 測得 `|+⟩` 機率 = <code>|⟨+|+⟩|<sup>2</sup> = 100%</code>
- 測得 `|−⟩` 機率 = <code>|⟨−|+⟩|<sup>2</sup> = 0%</code>
- <strong>硬體實作技巧</strong>：真機通常僅支援 Z 基底測量，只需在測量前多加一個 <strong>Hadamard (H) 閘</strong>，即可把 X 基底測量等效轉換為 Z 基底測量！

</div>
</div>

<!--
「測量前加基底轉換閘」是量子電路與量子密碼（如 BB84 協定）的核心實務技巧：測 X 基底前加 H 閘，測 Y 基底前加 S† 與 H 閘。
-->

---

<!-- header: '1.6 常見疑問與易混淆觀念（Q&A）' -->

## 💡 易混淆觀念辨析（1/3）：疊加態 vs. 機率混合態

新手最常把「量子疊加態（Pure Superposition）」與「古典機率混合態（Mixed State）」混為一談：

| 比較維度 | 疊加態 <code>&#124;+⟩ = (&#124;0⟩+&#124;1⟩)/√2</code> | 50/50 機率混合態（蓋住的硬幣） |
| :--- | :--- | :--- |
| <strong>物理來源</strong> | 確定製備的<strong>純態（Pure State）</strong>，相位完全相干 | 缺乏資訊或遭遇<strong>退相干雜訊</strong>後的古典統計集合 |
| <strong>在 Z 基底測量</strong> | 50% 得 0，50% 得 1 | 50% 得 0，50% 得 1（<strong>看起來一樣！</strong>） |
| <strong>再通過一個 H 閘後測量</strong> | <strong>100% 確定回到 <code>&#124;0⟩</code></strong>（建設性干涉！） | 依然是 <strong>50% 得 0，50% 得 1</strong>（無干涉） |
| <strong>布洛赫球位置</strong> | 位於<strong>球面表面</strong>（向量長度 `r = 1`） | 位於<strong>球心內部</strong>（向量長度 `r = 0`） |

<div class="callout">
<strong>一句話區分：</strong>疊加態是「<strong>確定的量子波，具備相干相位可再干涉回 100% 確定態</strong>」；混合態只是「我們不知道它是 0 還是 1 的無知機率」。
</div>

<!--
在進階量子資訊中，純態與混合態會用密度矩陣（Density Matrix ρ）統一描述：純態滿足 Tr(ρ^2) = 1，完全混合態則滿足 ρ = I/2 且 Tr(ρ^2) = 1/2。
-->

---

<!-- header: '1.6 常見疑問與易混淆觀念（Q&A）' -->

## ❓ 常見疑問 Q&A（2/3）：平行計算與相位迷思

<div class="callout">
<strong>Q1：既然 N 個 Qubit 可以同時處於 2<sup>N</sup> 個狀態的疊加，為什麼不能「一次算完所有答案就全部讀出來」？</strong><br>
<strong>A：</strong>受限於<strong>玻恩法則與測量塌縮</strong>，無論內部疊加了多少個狀態，測量瞬間你永遠只能隨機抽到<strong>其中 1 個結果</strong>（且若沒做干涉，抽到正確答案的機率僅 1/2<sup>N</sup>，與亂猜無異）。真正讓量子電腦變快的，是演算法在測量前利用<strong>波干涉</strong>把錯誤答案振幅歸零、正確答案振幅拉高！
</div>

<div class="callout">
<strong>Q2：全域相位既然不可觀測，為什麼教科書還要特別強調它？</strong><br>
<strong>A：</strong>因為在寫矩陣演算時常出現如 <code>−|0⟩</code> 或 <code>i|+⟩</code>，了解全域相位可忽略能大幅化簡運算；但更關鍵的是要防範錯誤——<strong>「整體乘上 −1」不影響測量，但「只對 |1⟩ 乘上 −1」則是相對相位，會徹底改變干涉結果！</strong>
</div>

<!--
這兩個問題是初學者在閱讀新聞報導或寫第一支量子電路時最常卡關的盲點，釐清後就能正確解讀後續單元的演算法設計邏輯。
-->

---

<!-- header: '1.6 常見疑問與易混淆觀念（Q&A）' -->

## ❓ 常見疑問 Q&A（3/3）：布洛赫球、複數與實體直覺

<div class="callout">
<strong>Q3：兩個量子位元的狀態，可以用「兩顆布洛赫球」完整畫出來嗎？</strong><br>
<strong>A：</strong><strong>只有未糾纏的「可分離態」可以！</strong>一旦兩個 Qubit 發生量子糾纏（例如貝爾態），單獨看任一顆位元的約化狀態都落在布洛赫球球心（完全隨機），跨位元的關聯資訊無法拆解到兩顆獨立球面上。
</div>

<div class="callout">
<strong>Q4：機率幅為什麼非得用「複數（虛數 i）」？用實數正負號不夠嗎？</strong><br>
<strong>A：</strong>物理實驗（Renou et al., Nature 2021）已證實，純實數版本的量子力學無法重現特定多節點網路糾纏實驗的統計結果；而且複數相位 <code>e<sup>iφ</sup></code> 讓連續時間演化與傅立葉轉換（QFT）具備封閉的旋轉群結構。
</div>

<!--
2021 年發表於 Nature 的量子網路貝爾實驗正式驗證了複數在標準量子力學公理中的不可替代性，而非單純為了計算方便的數學技巧。
-->

---

<!-- header: '1.7 觀念檢測與總結' -->

### 觀念檢測：疊加態與量子加速 (CCQ 1)

<div class="ccq-box" data-answer="B" data-explain="量子加速仰賴複數機率幅的建設性與破壞性干涉，將錯誤路徑抵銷並放大正確答案的測量機率，並非單純平行暴力窮舉。">

<strong>下列關於量子位元「疊加態（Superposition）」與量子加速原理的敘述，何者最正確？</strong>

- <strong>A.</strong> 疊加態與古典隨機硬幣完全等價，只是透過極低溫製程同時執行多條平行執行緒。
- <strong>B.</strong> 疊加態帶有複數機率幅與相位，能透過波干涉放大正確答案機率並抵銷錯誤路徑。
- <strong>C.</strong> 只要對處於疊加態的量子暫存器執行一次測量，即可同時讀出全部 2<sup>N</sup> 個平行結果。
- <strong>D.</strong> 任何古典電腦能處理的文書與資料庫排序任務，移至量子電腦皆可獲得指數級加速。

</div>

<!--
CCQ 1 測驗核心在於破除「一次測量讀出全部平行答案」的流行迷思：測量只會隨機塌縮到單一結果，演算法必須在測量前利用相位干涉放大目標機率。
-->

---

<!-- header: '1.7 觀念檢測與總結' -->

### 觀念檢測：布洛赫球與相對相位 (CCQ 2)

<div class="ccq-box" data-answer="C" data-explain="|+⟩ 與 |−⟩ 同樣位於布洛赫球赤道（θ = π/2），在 Z 基底直接測量皆為 50% 得 0、50% 得 1，差別在於方位角 φ（相對相位相差 π）。">

<strong>比較單量子位元狀態 |+⟩ = (1/√2)(|0⟩ + |1⟩) 與 |−⟩ = (1/√2)(|0⟩ − |1⟩)，下列敘述何者正確？</strong>

- <strong>A.</strong> 兩者在 Z 基底（計算基底）直接測量時，|+⟩ 必得 0 而 |−⟩ 必得 1。
- <strong>B.</strong> 兩者因具有相同的機率分布，在所有量子電路與後續閘操作下行為完全無法區分。
- <strong>C.</strong> 兩者在 Z 基底測得 0 與 1 的機率皆為 50%，但在布洛赫球上的相對相位相差 π。
- <strong>D.</strong> |−⟩ 帶有負號因此違反玻恩法則，在真實量子硬體上無法被物理製備出來。

</div>

<!--
CCQ 2 強化「相對相位」的物理實在性：雖然直接量測 Z 基底機率相同，但經過旋轉或 Hadamard 轉換後會呈現完全正交的可區分結果。
-->

---

<!-- header: '1.7 觀念檢測與總結' -->

### 觀念檢測：純疊加態 vs. 混合態與基底測量 (CCQ 3)

<div class="ccq-box" data-answer="D" data-explain="處於純疊加態 |+⟩ 的量子位元本身即為 X 基底特徵態，因此在 X 基底測量會 100% 確定得到 |+⟩；反之 50/50 古典混合態在任何基底測量都維持 50/50 隨機。">

<strong>若實驗室分別製備了純疊加態 |+⟩ 與 50/50 古典混合態，如何在單次實驗中區分兩者？</strong>

- <strong>A.</strong> 直接在 Z 基底重複測量並統計 0 與 1 的出現比例，兩者會呈現截然不同的分布。
- <strong>B.</strong> 兩者在所有物理觀測量上皆完全等價，量子力學公理禁止任何實驗區分兩者差異。
- <strong>C.</strong> 先對系統乘上全域相位因子 −1 再進行 Z 基底測量，即可立即分辨兩者物理狀態。
- <strong>D.</strong> 改在 X 基底進行測量（或先加 H 閘再測 Z 基底），|+⟩ 會 100% 確定測得單一結果。

</div>

<!--
CCQ 3 檢核是否真正區分純疊加態的相干性（Coherence）與古典混合態的統計隨機性，並掌握基底切換的實務意義。
-->

---

<!-- header: '1.7 觀念檢測與總結' -->

## 第一單元重點總結與即時填空複習

1. 量子位元狀態為複數線性組合 <strong>|ψ⟩ = α|0⟩ + β|1⟩</strong>，依據 <span class="quiz-blank" data-answer="玻恩法則 (Born Rule)"></span>，測得 `0` 的機率為 |α|<sup>2</sup>。
2. 量子加速的核心機制不是單純平行嘗試，而是利用複數相位的 <span class="quiz-blank" data-answer="量子干涉 (Quantum Interference)"></span> 抵銷錯誤路徑。
3. n 個量子位元透過 <span class="quiz-blank" data-answer="張量積 (Tensor Product)"></span> 組合，張成維度為 <strong>2<sup>n</sup></strong> 的複合希爾伯特空間。
4. 在 <span class="quiz-blank" data-answer="布洛赫球 (Bloch Sphere)"></span> 上，極角 θ 決定測量機率、方位角 φ 代表 <span class="quiz-blank" data-answer="相對相位 (Relative Phase)"></span>。
5. 真實量子硬體無法中途偷看狀態，必須透過重複執行多次 <span class="quiz-blank" data-answer="Shots (抽樣測量)"></span> 統計輸出分布。

> ➡️ <strong>下一單元預告（Unit 02）</strong>：我們將學習如何透過 <strong>Pauli、Hadamard、T 與 CNOT 量子閘</strong> 操控布洛赫球、製造貝爾糾纏態，並推導量子隱形傳態！

<!--
點擊各藍色虛線空格即可即時揭曉或隱藏答案，檢核本單元核心術語掌握度。
-->
