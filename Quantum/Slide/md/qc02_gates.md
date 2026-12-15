---
marp: true
theme: ase-theme
_class: lead
paginate: true
header: '量子電腦 | 第二單元：量子閘、量子電路與糾纏'
footer: '[nlh·learn](../../../index.html) · [⚛️ 量子電腦 (QC)](../../index.html) <span class="footer-nav-group"><a class="footer-ch-nav" href="qc01_qubits.html" title="上一單元：Ch 01 量子力學直覺與量子位元">‹</a><a class="footer-ch-nav" href="qc03_algorithms.html" title="下一單元：Ch 03 經典量子演算法">›</a></span>'
---

# ⚛️ 量子電腦（Quantum Computing）

### 第二單元：量子閘、量子電路與量子糾纏

<strong>個人系統化學習教材（大學進階規格 · 含常見疑問 Q&A）</strong>  
逢甲大學 資訊工程學系 · nlh-learn

<!--
本單元從單量子閘的么正矩陣與旋轉意義出發，進入電路閱讀與矩陣乘法順序、受控閘家族、貝爾態完整代數推導、超密編碼、量子隱形傳態與不可複製定理。
-->

---

<!-- _class: outline outline-slide -->

## 第二單元：學習藍圖與核心架構

<div class="outline-columns">
  <div>
    <h3>第一部分：量子邏輯閘與電路模型</h3>
    <ul>
      <li><a href="#3"><b>2.1 么正性與可逆運算：</b></a> 為何量子閘必為 U<sup>†</sup>U = I 與手算驗證。</li>
      <li><a href="#5"><b>2.2 單量子位元閘：</b></a> Pauli-X/Y/Z、Hadamard、S/T 與旋轉閘。</li>
      <li><a href="#7"><b>2.3 電路規則與受控閘：</b></a> 矩陣乘法順序、CNOT、CZ、SWAP 與 Toffoli。</li>
    </ul>
  </div>
  <div>
    <h3>第二部分：糾纏、協定、Q&A 與檢核</h3>
    <ul>
      <li><a href="#9"><b>2.4 量子糾纏與四大貝爾態：</b></a> H + CNOT 逐步推導與不可分離證明。</li>
      <li><a href="#12"><b>2.5 超密編碼、傳態與不可複製：</b></a> 量子通訊兩大經典協定。</li>
      <li><a href="#16"><b>2.6 常見疑問與易混淆觀念：</b></a> 3 頁精選 Q&A 與迷思辨析。</li>
      <li><a href="#19"><b>2.7 觀念檢測與填空複習：</b></a> 3 題互動 CCQ 與重點複習。</li>
    </ul>
  </div>
</div>

<!--
理解「單量子閘（H, T）＋ 雙量子糾纏閘（CNOT）」即可構成通用量子計算集合（Universal Gate Set），如同古典電路中的 NAND 閘一樣能以任意精度逼近任何量子演算法。
-->

---

<!-- header: '2.1 么正性與可逆運算' -->

## 為什麼所有量子閘都必須是「可逆的」？

- <strong>古典邏輯閘多半不可逆</strong>：例如 `AND(a, b) = 0`，無法從輸出 `0` 反推輸入是 `(0,0)`、`(0,1)` 還是 `(1,0)`——資訊在運算中被丟棄（依 Landauer 原理必然伴隨熱耗散）。
- <strong>量子封閉演化必須保持機率總和為 1</strong>：
  - 任何量子閘在數學上都是<strong>么正矩陣（Unitary Matrix）U</strong>，滿足：  
    <strong>U<sup>†</sup>U = UU<sup>†</sup> = I</strong>（其中 <code>U<sup>†</sup></code> 為共軛轉置）。
  - 幾何意義：么正變換是複數空間中的<strong>保長旋轉／反射</strong>，保證 <code>‖U|ψ⟩‖ = ‖|ψ⟩‖ = 1</code>。
  - 直接推論：每個量子閘都存在精確反閘 <strong>U<sup>-1</sup> = U<sup>†</sup></strong>，且<strong>輸入與輸出量子位元數必須完全相等</strong>！
- <strong>唯一不可逆的操作</strong>：僅發生在電路末端的「測量（Measurement）」。

<!--
么正性確保任意量子子電路皆可在理論上透過逆向施作還原（Uncomputation），這在量子演算法清除輔助位元（Ancilla Qubits）以避免殘留糾纏破壞干涉時極為關鍵。
-->

---

<!-- header: '2.1 么正性與可逆運算' -->

## 實戰檢驗：么正矩陣與可逆性手算驗證

<div class="split55">
<div class="left">

### 🧮 驗證 Hadamard 閘 `H` 的么正性
<code>H = (1/√2) · [[1, 1], [1, −1]]</code>
1. <strong>求共軛轉置 H<sup>†</sup></strong>：因元素皆為實數且對稱，故 <code>H<sup>†</sup> = H</code>（稱為厄米矩陣 Hermitian）。
2. <strong>計算 H<sup>†</sup>H</strong>：  
   <code>(1/2) · [[1, 1], [1, −1]] · [[1, 1], [1, −1]]</code>  
   <code>= (1/2) · [[2, 0], [0, 2]] = [[1, 0], [0, 1]] = I</code> ✅
3. <strong>結論</strong>：連續施作兩次 H 閘會完全還原：<code>H(H|ψ⟩) = |ψ⟩</code>！

</div>
<div class="right">

### 🧮 驗證相位閘 `S` 的反運算
<code>S = [[1, 0], [0, i]]</code>（繞 Z 軸旋轉 90°）
1. <strong>求共軛轉置 S<sup>†</sup></strong>：虛數 <code>i</code> 取共軛變 <code>−i</code>，故  
   <code>S<sup>†</sup> = [[1, 0], [0, −i]]</code>（繞 Z 軸反向轉 −90°）。
2. <strong>計算 S<sup>†</sup>S</strong>：  
   <code>[[1, 0], [0, −i]] · [[1, 0], [0, i]] = [[1, 0], [0, 1]] = I</code> ✅
3. <strong>重要提醒</strong>：<code>S · S = Z ≠ I</code>，並非所有量子閘都是自己的反閘（如 <code>S<sup>†</sup> ≠ S</code>、<code>T<sup>†</sup> ≠ T</code>）。

</div>
</div>

<!--
區分「么正矩陣（U†U = I，所有量子閘皆滿足）」與「自反厄米矩陣（U† = U，僅 X, Y, Z, H, CNOT 等特定閘滿足）」能避免初學者在設計逆電路（Uncomputation）時寫錯反閘。
-->

---

<!-- header: '2.2 單量子位元閘' -->

## 核心單量子位元閘總覽

| 量子閘 | 符號 | 作用於基底態 | 布洛赫球幾何意義 | 核心用途 |
| :--- | :---: | :--- | :--- | :--- |
| <strong>Pauli-X</strong> | `X` | <code>&#124;0⟩ ⇄ &#124;1⟩</code> | 繞 X 軸旋轉 180° | 量子版 `NOT` 位元翻轉閘 |
| <strong>Pauli-Y</strong> | `Y` | <code>&#124;0⟩ ➔ i&#124;1⟩</code>, <code>&#124;1⟩ ➔ −i&#124;0⟩</code> | 繞 Y 軸旋轉 180° | 同時翻轉位元與相位 |
| <strong>Pauli-Z</strong> | `Z` | <code>&#124;0⟩ ➔ &#124;0⟩</code>, <code>&#124;1⟩ ➔ −&#124;1⟩</code> | 繞 Z 軸旋轉 180° | 相位翻轉（Phase Flip） |
| <strong>Hadamard</strong> | `H` | <code>&#124;0⟩ ➔ &#124;+⟩</code>, <code>&#124;1⟩ ➔ &#124;−⟩</code> | 繞 X+Z 軸旋轉 180° | <strong>製造均勻疊加態與基底切換</strong> |
| <strong>Phase (S)</strong> | `S` | <code>&#124;1⟩ ➔ i&#124;1⟩</code> (<code>Z<sup>1/2</sup></code>) | 繞 Z 軸旋轉 90° | Clifford 群關鍵相位閘 |
| <strong>T 閘 (π/8)</strong> | `T` | <code>&#124;1⟩ ➔ e<sup>iπ/4</sup>&#124;1⟩</code> (<code>S<sup>1/2</sup></code>) | 繞 Z 軸旋轉 45° | <strong>達成通用量子計算的非 Clifford 閘</strong> |

<div class="callout">
<strong>重要恆等式：</strong><code>HZH = X</code>、<code>HXH = Z</code>——Hadamard 閘就像翻譯官，能把 Z 軸的相位翻轉轉換為 X 軸的位元翻轉！
</div>

<!--
Clifford 閘集合（H, S, CNOT）單獨使用時可由古典電腦在多項式時間高效模擬（Gottesman-Knill 定理）；唯有加入非 Clifford 閘（如 T 閘），量子電腦才具備超越古典模擬的通用計算能力。
-->

---

<!-- header: '2.2 單量子位元閘' -->

## 連續參數旋轉閘與通用量子閘集（Universal Gate Set）

- <strong>參數化旋轉閘（Parametric Rotation Gates）</strong>：
  - <code>R<sub>x</sub>(θ)</code>、<code>R<sub>y</sub>(θ)</code>、<code>R<sub>z</sub>(θ)</code> 分別將布洛赫向量繞 X、Y、Z 軸旋轉任意連續角度 `θ`。
  - 例如：<code>R<sub>z</sub>(π) = Z</code>（差全域相位）、<code>R<sub>z</sub>(π/2) = S</code>、<code>R<sub>z</sub>(π/4) = T</code>。
  - 這是 Unit 05 變分量子演算法（VQE / QAOA）與量子機器學習中可訓練參數的核心元件！
- <strong>通用量子閘集（Solovay-Kitaev 定理）</strong>：
  - 就像古典電路只靠 `{NAND}` 就能打造整個 CPU；
  - 量子電腦只要具備 <strong>`{H, T, CNOT}`</strong>（僅三種離散閘！），就能以多項式數量的閘<strong>任意精確逼近任何 n 位元么正矩陣</strong>！

<div class="callout">
<strong>容錯工程意義：</strong>硬體不必為無限多種旋轉角度逐一校準，只要把 <code>H</code>、<code>T</code> 與 <code>CNOT</code> 做成高保真容錯邏輯閘，就能執行一切量子演算法。
</div>

<!--
Solovay-Kitaev 定理保證逼近誤差 ε 所需的離散閘數僅隨 log^c(1/ε) 溫和成長，這使得離散容錯閘集在理論與工程上都具備可行性。
-->

---

<!-- header: '2.3 電路規則與受控閘' -->

## 量子電路閱讀規則與「矩陣乘法順序」陷阱

<div class="split55">
<div class="left">

### 📖 電路圖：由左至右依時間閱讀
- 每一條水平線代表 1 個 <strong>Qubit</strong>（非實體銅線，而是該位元的時間軸）。
- 假設輸入態 `|ψ⟩` 先經過閘 `A`，再經過閘 `B`：
  - 電路圖順序：`|ψ⟩ ──[ A ]──[ B ]──`
- <strong>⚠️ 矩陣乘法順序相反（由右至左）！</strong>
  - 先算 `A|ψ⟩`，再套用 `B`，故等效矩陣為：  
    <strong>U<sub>total</sub> = B · A</strong>（先作用的放右邊！）

</div>
<div class="right">

### 🧮 反例驗證：順序錯，結果全錯
矩陣乘法<strong>不滿足交換律</strong>（`X · H ≠ H · X`）：
- <strong>先 H 後 Z</strong>（`Z · H |0⟩`）：  
  `|0⟩ ➔ |+⟩ ➔ |−⟩`（赤道 −X 軸）
- <strong>先 Z 後 H</strong>（`H · Z |0⟩`）：  
  `|0⟩ ➔ |0⟩ ➔ |+⟩`（赤道 +X 軸）
- <strong>並行閘規則</strong>：上下同時對 `q0` 施作 `A`、對 `q1` 施作 `B`，等效矩陣為張量積 <strong>A ⊗ B</strong>！

</div>
</div>

<!--
「電路從左讀到右、矩陣從右乘到左」以及「多條線並聯用張量積、單條線串聯用矩陣乘法」是手算與驗證量子電路最核心的兩條語法規則。
-->

---

<!-- header: '2.3 電路規則與受控閘' -->

## 多量子位元受控閘家族比較

| 量子閘 | 位元數 | 運作規則與真值映射 | 核心角色與實務用途 |
| :--- | :---: | :--- | :--- |
| <strong>CNOT (CX)</strong> | 2 | 控制位元為 <code>&#124;1⟩</code> 時翻轉目標位元：<code>&#124;10⟩ ⇄ &#124;11⟩</code> | 最經典糾纏閘，相當於可逆 `XOR` |
| <strong>CZ (Controlled-Z)</strong> | 2 | 僅當兩位元皆為 <code>&#124;11⟩</code> 時加上負號 <code>−&#124;11⟩</code> | <strong>控制與目標完全對稱</strong>；超導硬體原生常用閘 |
| <strong>SWAP</strong> | 2 | 交換兩位元狀態：<code>&#124;01⟩ ⇄ &#124;10⟩</code>（可用 3 個 CNOT 合成） | 晶片拓撲中搬運遠距離非相鄰位元 |
| <strong>Toffoli (CCX)</strong> | 3 | 兩控制位元皆為 <code>&#124;1⟩</code> 時才翻轉目標位元 | <strong>古典可逆計算通用閘</strong>（能實作可逆 `AND`） |

<div class="callout">
<strong>關鍵洞見：</strong>僅靠單量子閘永遠無法創造量子糾纏；必須透過 <code>CNOT</code> 或 <code>CZ</code> 等雙量子交互作用閘，才能把個別位元鎖成不可分離的糾纏整體。
</div>

<!--
許多現代超導與中性原子晶片（如 Google Sycamore/Willow、QuEra）底層原生支援的是 CZ 閘而非 CNOT，編譯器會自動利用 CNOT = (I ⊗ H) · CZ · (I ⊗ H) 進行等效轉換。
-->

---

<!-- header: '2.4 量子糾纏與四大貝爾態' -->

## 用兩道閘製造量子糾纏：貝爾態（Bell State）電路

<div class="split55">
<div class="left">

<svg viewBox="0 0 420 210" width="100%">
  <rect x="8" y="8" width="404" height="194" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="26" y="68" font-size="16" font-weight="800" fill="#0b3c5d">q0: |0⟩</text>
  <text x="26" y="148" font-size="16" font-weight="800" fill="#0b3c5d">q1: |0⟩</text>
  <line x1="92" y1="62" x2="365" y2="62" stroke="#334155" stroke-width="2.2"/>
  <line x1="92" y1="142" x2="365" y2="142" stroke="#334155" stroke-width="2.2"/>
  <rect x="132" y="38" width="48" height="48" rx="8" fill="#0284c7"/>
  <text x="156" y="69" text-anchor="middle" font-size="20" font-weight="800" fill="#fff">H</text>
  <circle cx="246" cy="62" r="8" fill="#0b3c5d"/>
  <line x1="246" y1="62" x2="246" y2="160" stroke="#0b3c5d" stroke-width="2.5"/>
  <circle cx="246" cy="142" r="16" fill="#fff" stroke="#0b3c5d" stroke-width="2.5"/>
  <line x1="230" y1="142" x2="262" y2="142" stroke="#0b3c5d" stroke-width="2.5"/>
  <line x1="246" y1="126" x2="246" y2="158" stroke="#0b3c5d" stroke-width="2.5"/>
  <text x="330" y="106" text-anchor="middle" font-size="14" font-weight="800" fill="#c2410c">|Φ⁺⟩</text>
  <text x="210" y="190" text-anchor="middle" font-size="12" font-weight="700" fill="#475569">|Φ⁺⟩ = (1/√2)(|00⟩ + |11⟩)</text>
</svg>

</div>
<div class="right">

### 奇蹟般的跨位元關聯
- <strong>電路的極致簡潔</strong>：僅需 1 個 `H` 閘 ＋ 1 個 `CNOT` 閘。
- <strong>測量行為</strong>：
  - 單獨看 `q0`：50% 得 `0`、50% 得 `1`。
  - 單獨看 `q1`：也是 50% 得 `0`、50% 得 `1`。
  - <strong>但兩者永遠完美同步</strong>：一旦測得 `q0 = 0`，`q1` 必瞬間為 `0`；測得 `q0 = 1`，`q1` 必為 `1`——無論相距多遠！

</div>
</div>

<!--
貝爾態 |Φ+⟩ 是所有量子糾纏實驗的基準態（相當於量子世界的 Hello World），同時也是驗證硬體雙量子閘保真度與糾纏能力的標準測試電路。
-->

---

<!-- header: '2.4 量子糾纏與四大貝爾態' -->

## 貝爾態逐步代數推導與「不可分離性」證明

<div class="split55">
<div class="left">

### 🧮 逐步代數追蹤
1. <strong>初始態</strong>：  
   <code>|ψ<sub>0</sub>⟩ = |0⟩ ⊗ |0⟩ = |00⟩</code>
2. **施作 `H ⊗ I`（僅對 q0 做 H）**：  
   <code>|ψ<sub>1</sub>⟩ = (1/√2)(|0⟩ + |1⟩) ⊗ |0⟩</code>  
   <code>= (1/√2)|00⟩ + (1/√2)|10⟩</code>
3. **施作 `CNOT(q0 ➔ q1)`**：  
   `|00⟩` 不變；`|10⟩` 翻轉目標位元變 `|11⟩`  
   <strong>|Φ<sup>+</sup>⟩ = (1/√2)|00⟩ + (1/√2)|11⟩</strong>

</div>
<div class="right">

### 🔍 證明為何它「無法拆開」
假設存在單獨狀態能寫成張量積：  
<code>(a|0⟩ + b|1⟩) ⊗ (c|0⟩ + d|1⟩)</code>  
<code>= ac|00⟩ + ad|01⟩ + bc|10⟩ + bd|11⟩</code>

比對 <code>|Φ<sup>+</sup>⟩</code> 係數可得：
- `ac = 1/√2` 且 `bd = 1/√2` ➔ <strong>a, b, c, d 皆不為 0</strong>
- 但 `|01⟩` 係數 `ad = 0` ➔ <strong>產生矛盾！</strong>
- <strong>得證</strong>：<code>|Φ<sup>+</sup>⟩</code> 絕非獨立狀態的乘積，必為<strong>糾纏態（Entangled State）</strong>！

</div>
</div>

<!--
一般判別雙量子位元純態 c00|00⟩ + c01|01⟩ + c10|10⟩ + c11|11⟩ 是否糾纏的快速公式為檢查行列式：若 c00·c11 ≠ c01·c10，則必為糾纏態。
-->

---

<!-- header: '2.4 量子糾纏與四大貝爾態' -->

## 四大貝爾態（Bell Basis）：雙量子位元最大糾纏基底

只要改變輸入 `|q0 q1⟩` 再通過相同的 `H + CNOT` 電路，就能生成四個兩兩正交的最大糾纏態：

| 輸入態 | 貝爾態符號 | 輸出糾纏態表達式 | 兩位元測量關聯 | 相對相位 |
| :---: | :---: | :--- | :--- | :---: |
| <code>&#124;00⟩</code> | <strong>&#124;Φ<sup>+</sup>⟩</strong> | <code>(1/√2)(&#124;00⟩ + &#124;11⟩)</code> | 永遠<strong>相同</strong>（同 0 或同 1） | `+` |
| <code>&#124;10⟩</code> | <strong>&#124;Φ<sup>−</sup>⟩</strong> | <code>(1/√2)(&#124;00⟩ − &#124;11⟩)</code> | 永遠<strong>相同</strong>（同 0 或同 1） | `−` |
| <code>&#124;01⟩</code> | <strong>&#124;Ψ<sup>+</sup>⟩</strong> | <code>(1/√2)(&#124;01⟩ + &#124;10⟩)</code> | 永遠<strong>相反</strong>（一 0 一 1） | `+` |
| <code>&#124;11⟩</code> | <strong>&#124;Ψ<sup>−</sup>⟩</strong> | <code>(1/√2)(&#124;01⟩ − &#124;10⟩)</code> | 永遠<strong>相反</strong>（一 0 一 1） | `−` |

<div class="callout">
<strong>重要應用：</strong>將貝爾電路倒過來施作（先 <code>CNOT</code> 再 <code>H</code> 後測量），即可將四個貝爾態 100% 精準區分並還原為 2 個古典位元——這就是<strong>貝爾態測量（Bell Measurement）</strong>！
</div>

<!--
四個貝爾態彼此正交歸一，構成雙量子位元 4 維空間的一組完整基底（Bell Basis），也是超密編碼與量子隱形傳態的核心解碼工具。
-->

---

<!-- header: '2.5 超密編碼、傳態與不可複製' -->

## 超密編碼（Superdense Coding）：1 個 Qubit 傳 2 個古典位元

在古典資訊論中，傳送 1 個位元最多攜帶 1 bit 資訊；但若 Alice 與 Bob <strong>預先共享一對糾纏態 <code>|Φ<sup>+</sup>⟩</code></strong>：

| Alice 想傳的 2 位元訊息 | Alice 只對自己那顆 Qubit 做的單閘操作 | 整體共享態變為 | Bob 收到後做 `CNOT + H` 測得 |
| :---: | :---: | :---: | :---: |
| `00` | `I`（不做任何操作） | <code>&#124;Φ<sup>+</sup>⟩</code> | `00` |
| `01` | `X`（位元翻轉） | <code>&#124;Ψ<sup>+</sup>⟩</code> | `01` |
| `10` | `Z`（相位翻轉） | <code>&#124;Φ<sup>−</sup>⟩</code> | `10` |
| `11` | `ZX`（先翻轉再反相） | <code>&#124;Ψ<sup>−</sup>⟩</code> | `11` |

- <strong>神奇之處</strong>：Alice 只需實際寄送<strong>自己手上的 1 顆 Qubit</strong> 給 Bob，Bob 就能解出 2 個古典位元！
- <strong>沒有違反物理定律</strong>：因為整個過程實際動用了 2 顆糾纏位元（1 顆事前分發 ＋ 1 顆現場寄送），總容量上限仍遵守 Holevo 界限。

<!--
超密編碼與量子隱形傳態互為對偶協定：超密編碼用「1 對糾纏 ＋ 1 個量子位元通道」傳送「2 個古典位元」；隱形傳態則用「1 對糾纏 ＋ 2 個古典位元通道」傳送「1 個未知量子位元」。
-->

---

<!-- header: '2.5 超密編碼、傳態與不可複製' -->

## 量子隱形傳態（Quantum Teleportation）完整電路圖解

<svg viewBox="0 0 880 265" width="100%" style="max-height:310px;">
  <rect x="6" y="6" width="868" height="253" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="20" y="64" font-size="14" font-weight="800" fill="#dc2626">q0 (待傳態 |ψ⟩)</text>
  <text x="20" y="138" font-size="14" font-weight="800" fill="#0b3c5d">q1 (Alice 糾纏)</text>
  <text x="20" y="212" font-size="14" font-weight="800" fill="#0f766e">q2 (Bob 糾纏)</text>
  <line x1="150" y1="58" x2="620" y2="58" stroke="#334155" stroke-width="2"/>
  <line x1="150" y1="132" x2="620" y2="132" stroke="#334155" stroke-width="2"/>
  <line x1="150" y1="206" x2="840" y2="206" stroke="#334155" stroke-width="2"/>
  <rect x="175" y="110" width="42" height="42" rx="7" fill="#0284c7"/>
  <text x="196" y="137" text-anchor="middle" font-size="17" font-weight="800" fill="#fff">H</text>
  <circle cx="250" cy="132" r="7" fill="#0b3c5d"/>
  <line x1="250" y1="132" x2="250" y2="220" stroke="#0b3c5d" stroke-width="2.2"/>
  <circle cx="250" cy="206" r="14" fill="#fff" stroke="#0b3c5d" stroke-width="2.2"/>
  <line x1="236" y1="206" x2="264" y2="206" stroke="#0b3c5d" stroke-width="2.2"/>
  <line x1="250" y1="192" x2="250" y2="220" stroke="#0b3c5d" stroke-width="2.2"/>
  <text x="220" y="246" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">① 預先共享貝爾態 |Φ⁺⟩</text>
  <line x1="300" y1="22" x2="300" y2="230" stroke="#94a3b8" stroke-dasharray="5,4"/>
  <circle cx="355" cy="58" r="7" fill="#0b3c5d"/>
  <line x1="355" y1="58" x2="355" y2="146" stroke="#0b3c5d" stroke-width="2.2"/>
  <circle cx="355" cy="132" r="14" fill="#fff" stroke="#0b3c5d" stroke-width="2.2"/>
  <line x1="341" y1="132" x2="369" y2="132" stroke="#0b3c5d" stroke-width="2.2"/>
  <line x1="355" y1="118" x2="355" y2="146" stroke="#0b3c5d" stroke-width="2.2"/>
  <rect x="410" y="37" width="42" height="42" rx="7" fill="#0284c7"/>
  <text x="431" y="64" text-anchor="middle" font-size="17" font-weight="800" fill="#fff">H</text>
  <rect x="495" y="37" width="46" height="42" rx="7" fill="#1e293b"/>
  <text x="518" y="64" text-anchor="middle" font-size="15" font-weight="800" fill="#fff">M0</text>
  <rect x="495" y="111" width="46" height="42" rx="7" fill="#1e293b"/>
  <text x="518" y="138" text-anchor="middle" font-size="15" font-weight="800" fill="#fff">M1</text>
  <text x="435" y="246" text-anchor="middle" font-size="11.5" font-weight="700" fill="#334155">② Alice 執行貝爾測量並塌縮原態</text>
  <line x1="541" y1="56" x2="730" y2="56" stroke="#c2410c" stroke-width="1.6"/>
  <line x1="541" y1="60" x2="730" y2="60" stroke="#c2410c" stroke-width="1.6"/>
  <line x1="730" y1="58" x2="730" y2="185" stroke="#c2410c" stroke-width="2" stroke-dasharray="4,3"/>
  <line x1="541" y1="130" x2="660" y2="130" stroke="#c2410c" stroke-width="1.6"/>
  <line x1="541" y1="134" x2="660" y2="134" stroke="#c2410c" stroke-width="1.6"/>
  <line x1="660" y1="132" x2="660" y2="185" stroke="#c2410c" stroke-width="2" stroke-dasharray="4,3"/>
  <text x="645" y="42" text-anchor="middle" font-size="11.5" font-weight="800" fill="#c2410c">③ 古典通道傳 2 bits (m0, m1)</text>
  <rect x="639" y="185" width="42" height="42" rx="7" fill="#0f766e"/>
  <text x="660" y="212" text-anchor="middle" font-size="17" font-weight="800" fill="#fff">X</text>
  <rect x="709" y="185" width="42" height="42" rx="7" fill="#0f766e"/>
  <text x="730" y="212" text-anchor="middle" font-size="17" font-weight="800" fill="#fff">Z</text>
  <text x="805" y="200" text-anchor="middle" font-size="15" font-weight="800" fill="#dc2626">完美重建</text>
  <text x="805" y="220" text-anchor="middle" font-size="15" font-weight="800" fill="#dc2626">|ψ⟩ !</text>
  <text x="710" y="246" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f766e">④ Bob 依 (m1, m0) 修正</text>
</svg>

<div class="callout">
<strong>核心洞察：</strong>傳送的不是實體粒子，而是未知量子態 <code>|ψ⟩ = α|0⟩ + β|1⟩</code> 的精確複數振幅資訊——即便 Alice 自己都不知道 α 與 β 是多少！
</div>

<!--
量子隱形傳態是未來量子網際網路（Quantum Internet）、量子中繼器（Quantum Repeaters）與分散式量子運算的核心底層協定。
-->

---

<!-- header: '2.5 超密編碼、傳態與不可複製' -->

## 隱形傳態：Bob 如何依 2 個古典位元重建 `|ψ⟩`？

經過步驟 ② 的貝爾測量後，Alice 會等機率（各 25%）得到四組古典位元 `(m0, m1)`，對應 Bob 手上 `q2` 的即時狀態與修正方式如下：

| Alice 測得 `(m0, m1)` | Bob 手上 `q2` 此刻的狀態 | Bob 須施作的修正閘 | 修正後 `q2` 狀態 |
| :---: | :--- | :---: | :---: |
| `00` | <code>α&#124;0⟩ + β&#124;1⟩</code> | `I`（無需修正） | <strong>&#124;ψ⟩</strong> ✅ |
| `01` | <code>α&#124;1⟩ + β&#124;0⟩</code> | `X`（位元翻轉） | <strong>&#124;ψ⟩</strong> ✅ |
| `10` | <code>α&#124;0⟩ − β&#124;1⟩</code> | `Z`（相位翻轉） | <strong>&#124;ψ⟩</strong> ✅ |
| `11` | <code>α&#124;1⟩ − β&#124;0⟩</code> | 先 `X` 再 `Z`（`ZX`） | <strong>&#124;ψ⟩</strong> ✅ |

- <strong>雙重物理鐵律完美守護</strong>：
  1. <strong>不超光速</strong>：在收到 Alice 透過古典網路傳來的 `(m0, m1)` 之前，Bob 手上 `q2` 處於四種狀態的等權重混合，無法擷取任何關於 `|ψ⟩` 的資訊。
  2. <strong>不違反不可複製</strong>：Alice 的 `q0` 在步驟 ② 測量瞬間已經塌縮，世上始終只有一份 `|ψ⟩`。

<!--
注意順序：當 (m0, m1) = (1, 1) 時，Bob 手上為 α|1⟩ − β|0⟩，先施作 X 變為 α|0⟩ − β|1⟩，再施作 Z 變為 α|0⟩ + β|1⟩ = |ψ⟩。
-->

---

<!-- header: '2.5 超密編碼、傳態與不可複製' -->

## 不可複製定理（No-Cloning Theorem）三行直覺證明

<strong>定理（Wootters & Zurek, 1982）</strong>：不存在任何么正閘 `U`，能將<strong>任意未知</strong>量子態 `|ψ⟩` 複製成 `|ψ⟩ ⊗ |ψ⟩`。

1. **假設存在萬能複製機 `U`**，滿足對任意態皆有 `U(|ψ⟩|0⟩) = |ψ⟩|ψ⟩`：
   - 對 `|0⟩`：`U(|0⟩|0⟩) = |00⟩`
   - 對 `|1⟩`：`U(|1⟩|0⟩) = |11⟩`
2. **代入疊加態 `|ψ⟩ = α|0⟩ + β|1⟩`**：
   - <strong>依量子力學線性性（Linearity）</strong>：`U(|ψ⟩|0⟩) = α|00⟩ + β|11⟩`（產生糾纏態！）
   - <strong>但複製機的期望輸出卻是</strong>：<code>|ψ⟩ ⊗ |ψ⟩ = α<sup>2</sup>|00⟩ + αβ|01⟩ + βα|10⟩ + β<sup>2</sup>|11⟩</code>
3. <strong>兩者相等的唯一條件</strong>：`αβ = 0`（亦即只能複製已知的正交基底 `|0⟩` 或 `|1⟩`，無法複製任意疊加態！）。

<div class="callout">
<strong>一體兩面的衝擊：</strong>（壞消息）無法用「拷貝三份」做傳統備份容錯；（好消息）這正是<strong>量子金鑰分發（QKD）</strong>能防範竊聽者偷偷複製訊號的物理護城河！
</div>

<!--
常被誤解的一點：不可複製定理「允許」複製已知的古典基底 |0⟩ 與 |1⟩（CNOT 就能做到 CNOT|00⟩=|00⟩, CNOT|10⟩=|11⟩），它禁止的是對「未知任意疊加態」的通用複製機。
-->

---

<!-- header: '2.6 常見疑問與易混淆觀念（Q&A）' -->

## ❓ 常見疑問 Q&A（1/3）：量子糾纏能用來超光速傳訊嗎？

<div class="callout">
<strong>Q1：既然測了地球上的 q0，火星上的 q1 會「瞬間」塌縮成相同結果，難道不能用它做超光速通訊機？</strong><br>
<strong>A：完全不行！（無訊號定理 No-Communication Theorem）</strong><br>
理由極為直觀：地球上的 Alice <strong>無法控制</strong>自己量測 q0 會得到 0 還是 1（永遠是 50/50 隨機）；因此火星上的 Bob 不論 Alice 有沒有偷測、或用什麼角度測，Bob 單獨看手上的 q1 永遠只會看到 <strong>50% 0、50% 1 的純隨機雜訊</strong>！唯有等兩方用傳統光速通道把紀錄寄過去比對，才會驚覺兩串隨機數列 100% 吻合。
</div>

- <strong>形象比喻</strong>：就像事先把一雙手套分別裝進兩個不透明箱子寄往地球與火星——打開地球箱子看到左手套的瞬間，你就立刻知道火星上是右手套，但你<strong>無法藉此向火星傳送任何自訂訊息</strong>。
- <strong>量子更奇妙之處</strong>：手套比喻是「裝箱時就已決定左右」（隱變數）；貝爾不等式實驗（2022 諾貝爾物理獎）證明量子糾纏在測量前<strong>並不存在預設的隱變數</strong>，關聯性遠強於古典手套！

<!--
區分「超距關聯（Correlation）」與「因果訊號傳遞（Signaling）」是理解量子力學與狹義相對論和平共存的核心關鍵。
-->

---

<!-- header: '2.6 常見疑問與易混淆觀念（Q&A）' -->

## ❓ 常見疑問 Q&A（2/3）：可逆性與通用閘迷思

<div class="callout">
<strong>Q2：既然所有量子閘都必須是可逆的，為什麼電路最後的「測量」卻不可逆？這不矛盾嗎？</strong><br>
<strong>A：</strong>不矛盾！么正可逆演化僅適用於<strong>與外界完全隔絕的封閉量子系統</strong>。當執行測量時，量子位元與龐大的巨觀測量儀器及環境發生劇烈交互作用（形成開放系統與退相干），資訊擴散至環境的無數自由度中，從單一量子位元視角來看就表現為不可逆的投影塌縮。
</div>

<div class="callout">
<strong>Q3：只有 H、T、CNOT 三種閘，真的就能寫出 Shor 演算法或分子模擬電路嗎？</strong><br>
<strong>A：</strong>是的！正如古典晶片裡所有複雜的 AI 模型與作業系統，追根究柢都只是數十億個 <code>NAND</code> 閘的組合；在量子世界，任何多量子位元么正操作都能拆解為單量子旋轉與 <code>CNOT</code>，而單量子旋轉又能由 <code>H</code> 與 <code>T</code> 精確逼近。
</div>

<!--
在實際編譯流程中，開發者會寫高階閘（如 Toffoli、QFT、多控閘），再交由 Transpiler 自動分解成硬體原生支援的單閘與雙閘序列。
-->

---

<!-- header: '2.6 常見疑問與易混淆觀念（Q&A）' -->

## 💡 易混淆觀念辨析（3/3）：SWAP vs. CNOT 與古典邏輯閘

| 比較項目 | 古典邏輯閘（AND / OR / XOR） | 量子邏輯閘（CNOT / SWAP / Toffoli） |
| :--- | :--- | :--- |
| <strong>輸出入位元數</strong> | 常為 2 進 1 出（丟失資訊、不可逆） | 必須 <strong>N 進 N 出</strong>（嚴格可逆、資訊守恆） |
| <strong>CNOT vs. SWAP</strong> | 古典無對應糾纏行為 | `CNOT` 會<strong>改變目標位元並製造糾纏</strong>；`SWAP` 只是<strong>交換兩條線的位置</strong>，本身不產生糾纏！ |
| <strong>扇出複製（Fan-out）</strong> | 電線可直接分叉把訊號複製給多個閘 | <strong>禁止任意分叉複製</strong>（受限不可複製定理） |
| <strong>古典計算能力</strong> | 任何布林函式皆可實作 | 加入 `Toffoli` 閘即可完全模擬任意古典電路（故 <strong>P ⊆ BQP</strong>） |

<div class="callout">
<strong>考試／實務常見陷阱：</strong>對 <code>|+⟩ ⊗ |0⟩</code> 施作 <code>SWAP</code> 只會得到 <code>|0⟩ ⊗ |+⟩</code>（依然可分離）；但施作 <code>CNOT</code> 則會得到糾纏的貝爾態 <code>|Φ<sup>+</sup>⟩</code>！
</div>

<!--
理解 SWAP 可由 3 個方向交替的 CNOT 合成（CNOT(0,1) · CNOT(1,0) · CNOT(0,1)），也能解釋為何晶片佈線中每插入一次 SWAP 都會大幅增加雙量子閘雜訊。
-->

---

<!-- header: '2.7 觀念檢測與總結' -->

### 觀念檢測：量子閘與貝爾糾纏 (CCQ 1)

<div class="ccq-box" data-answer="C" data-explain="單量子閘只能分別旋轉各自位元而保持可分離性；將 q0 置於疊加態（H 閘）後再施加 CNOT 雙量子閘，即可產生貝爾態 (1/√2)(|00⟩ + |11⟩)。">

<strong>從初始態 |00⟩ 出發，下列哪一組量子電路操作能成功產生量子糾纏態（Bell State）？</strong>

- <strong>A.</strong> 對 q0 與 q1 分別各施作一次 Hadamard (H) 閘，但不使用任何雙量子閘。
- <strong>B.</strong> 直接對 q0 與 q1 施作 CNOT(q0 ➔ q1) 閘，之後再對 q1 施作 Pauli-X 閘。
- <strong>C.</strong> 先對 q0 施作 Hadamard (H) 閘建立疊加態，再施作 CNOT(q0 ➔ q1) 閘。
- <strong>D.</strong> 對 q0 連續施作兩次 Hadamard (H) 閘後，再對 q1 施作一次 Pauli-Z 閘。

</div>

<!--
選項 A 產出的是均勻疊加態 |+⟩⊗|+⟩，屬於可分離態而非糾纏態；選項 B 因控制位元為 |0⟩ 不會觸發翻轉。
-->

---

<!-- header: '2.7 觀念檢測與總結' -->

### 觀念檢測：不可複製與量子隱形傳態 (CCQ 2)

<div class="ccq-box" data-answer="D" data-explain="量子隱形傳態必須透過古典通道傳送 2 個測量位元，Bob 才能執行對應的 X/Z 修正，因此受限於光速且不違反相對論。">

<strong>關於「量子隱形傳態（Quantum Teleportation）」的運作特性，下列敘述何者正確？</strong>

- <strong>A.</strong> 它能透過量子糾纏實現超光速即時通訊，無需任何古典網路或訊號輔助。
- <strong>B.</strong> 傳態完成後，Alice 與 Bob 雙方都會各自擁有一份完全相同的未知量子態。
- <strong>C.</strong> 過程僅需單量子閘即可完成，不需要事先共享糾纏的貝爾態量子位元對。
- <strong>D.</strong> Alice 須傳送 2 位元古典測量結果給 Bob 進行修正，且原端量子態會塌縮。

</div>

<!--
確認兩大物理鐵律：不可超光速傳遞資訊（必須傳送 2 個古典位元）與不可複製定理（Alice 端原態在測量時已塌縮）。
-->

---

<!-- header: '2.7 觀念檢測與總結' -->

### 觀念檢測：矩陣乘法順序與通用閘集 (CCQ 3)

<div class="ccq-box" data-answer="A" data-explain="電路圖由左至右依時間執行，但線性代數向量運算中先作用的矩陣須緊貼狀態向量右側，因此先 H 後 Z 對應 Z·H，將 |0⟩ 轉為 |−⟩。">

<strong>在單量子位元電路上，初始態 |0⟩ 依序先通過 H 閘、再通過 Z 閘，其等效矩陣與輸出態為何？</strong>

- <strong>A.</strong> 等效矩陣為 Z · H，輸出狀態為位於布洛赫球 −X 軸上的疊加態 |−⟩。
- <strong>B.</strong> 等效矩陣為 H · Z，輸出狀態為位於布洛赫球 +X 軸上的疊加態 |+⟩。
- <strong>C.</strong> 因所有單量子閘皆滿足矩陣交換律，故 Z · H 與 H · Z 皆輸出相同結果。
- <strong>D.</strong> 由於 Z 閘僅改變全域相位，因此輸出狀態會直接還原為原始計算基底 |0⟩。

</div>

<!--
CCQ 3 檢核矩陣乘法順序（由右至左）與非交換性，同時複習 H 閘與 Z 閘對 |0⟩ 的連續作用結果。
-->

---

<!-- header: '2.7 觀念檢測與總結' -->

## 第二單元重點總結與即時填空複習

1. 所有量子邏輯閘在數學上都必須是可逆的 <span class="quiz-blank" data-answer="么正矩陣 (Unitary Matrix)"></span>，以確保機率總和維持為 1。
2. 量子電路圖由左至右閱讀，但對應的矩陣乘法必須由 <span class="quiz-blank" data-answer="右至左 (先作用放右邊)"></span> 相乘。
3. 透過 `H` 加上 <span class="quiz-blank" data-answer="CNOT 閘 (受控反閘)"></span>，可將 `|00⟩` 轉化為不可分離的經典糾纏態 <span class="quiz-blank" data-answer="貝爾態 (Bell State)"></span>。
4. 僅憑 `{H, T, CNOT}` 即可逼近任意量子電路，稱為 <span class="quiz-blank" data-answer="通用量子閘集 (Universal Gate Set)"></span>。
5. 受限於 <span class="quiz-blank" data-answer="不可複製定理 (No-Cloning Theorem)"></span>，未知量子態無法任意拷貝；遠端傳輸須仰賴 <span class="quiz-blank" data-answer="量子隱形傳態 (Teleportation)"></span>。

> ➡️ <strong>下一單元預告（Unit 03）</strong>：掌握了疊加與糾纏積木後，我們將深入三大改寫計算歷史的經典量子演算法——<strong>Deutsch-Jozsa、Grover 與 Shor</strong>！

<!--
本單元建立了電路模型的完整積木塊；接下來 Unit 03 將展示如何把這些閘組合成超越古典極限的演算法。
-->
