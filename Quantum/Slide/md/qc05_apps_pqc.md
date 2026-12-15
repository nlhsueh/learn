---
marp: true
theme: ase-theme
_class: lead
paginate: true
header: '量子電腦 | 第五單元：量子應用、Qiskit 實務與後量子密碼'
footer: '[nlh·learn](../../../index.html) · [⚛️ 量子電腦 (QC)](../../index.html) <span class="footer-nav-group"><a class="footer-ch-nav" href="qc04_hardware.html" title="上一單元：Ch 04 量子硬體、雜訊與容錯">‹</a><a class="footer-ch-nav" href="../../../InfoSec/index.html" title="下一單元：延伸課程：資訊安全 (InfoSec)">›</a></span>'
---

# ⚛️ 量子電腦（Quantum Computing）

### 第五單元：量子運算應用、Qiskit 實務與後量子密碼衝擊

<strong>個人系統化學習教材（大學進階規格 · 含常見疑問 Q&A）</strong>  
逢甲大學 資訊工程學系 · nlh-learn

<!--
最終單元聚焦實務應用、軟體工程與資安防禦：深入 VQE/QAOA 變分演算法、量子軟體堆疊與 Transpiler、Qiskit 2.x Primitives 實作、錯誤緩解 vs 錯誤更正、量子軟體測試（QSE），以及 HNDL 威脅與 NIST 後量子密碼（FIPS 203/204/205）。
-->

---

<!-- _class: outline outline-slide -->

## 第五單元：學習藍圖與核心架構

<div class="outline-columns">
  <div>
    <h3>第一部分：近期應用、Qiskit 與量子軟工</h3>
    <ul>
      <li><a href="#3"><b>5.1 量子模擬、最佳化與 QML：</b></a> VQE、QAOA 與貧瘠高原現實。</li>
      <li><a href="#5"><b>5.2 量子軟體堆疊與 Qiskit 2.x：</b></a> Transpiler、Bell/GHZ 與 Primitives。</li>
      <li><a href="#9"><b>5.3 量子軟體工程（QSE）：</b></a> 統計斷言與量子不穩定測試。</li>
    </ul>
  </div>
  <div>
    <h3>第二部分：後量子密碼、Q&A 與總結</h3>
    <ul>
      <li><a href="#11"><b>5.4 HNDL 威脅與晶格密碼：</b></a> Mosca 不等式與 LWE 難題直覺。</li>
      <li><a href="#13"><b>5.5 NIST PQC 正式標準與遷移：</b></a> FIPS 203/204/205 與混合模式。</li>
      <li><a href="#15"><b>5.6 常見疑問與易混淆觀念：</b></a> 3 頁精選 Q&A（PQC vs. QKD、QEM vs. QEC）。</li>
      <li><a href="#18"><b>5.7 觀念檢測與全課程總結：</b></a> 3 題互動 CCQ 與五單元全景回顧。</li>
    </ul>
  </div>
</div>

<!--
將量子運算帶回軟體工程師與資安專家的日常視角：今天就能寫量子程式、測試量子電路，並著手規劃企業系統的後量子密碼敏捷性（Crypto-Agility）。
-->

---

<!-- header: '5.1 量子模擬、最佳化與 QML' -->

## 量子化學與模擬：VQE 混合量子–古典工作流程

<div class="split55">
<div class="left">

<svg viewBox="0 0 420 250" width="100%">
  <rect x="6" y="6" width="408" height="238" rx="14" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="210" y="28" text-anchor="middle" font-size="13" font-weight="800" fill="#0b3c5d">變分量子特徵值求解器（VQE 閉迴路）</text>
  <rect x="26" y="48" width="166" height="90" rx="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
  <text x="109" y="72" text-anchor="middle" font-size="13" font-weight="800" fill="#0369a1">⚛️ QPU（量子端）</text>
  <text x="109" y="95" text-anchor="middle" font-size="11.5" fill="#0f172a">參數化電路 Ansatz |ψ(θ)⟩</text>
  <text x="109" y="116" text-anchor="middle" font-size="11.5" fill="#0f172a">量測期望值 ⟨ψ(θ)|H|ψ(θ)⟩</text>
  <rect x="228" y="48" width="166" height="90" rx="10" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>
  <text x="311" y="72" text-anchor="middle" font-size="13" font-weight="800" fill="#15803d">💻 CPU（古典端）</text>
  <text x="311" y="95" text-anchor="middle" font-size="11.5" fill="#0f172a">計算總能量 E(θ)</text>
  <text x="311" y="116" text-anchor="middle" font-size="11.5" fill="#0f172a">最佳化器更新參數 θ ➔ θ'</text>
  <path d="M 192 78 L 224 78" stroke="#0284c7" stroke-width="2.5" marker-end="url(#arr)"/>
  <text x="210" y="71" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0284c7">能量</text>
  <path d="M 228 114 L 196 114" stroke="#16a34a" stroke-width="2.5"/>
  <text x="210" y="130" text-anchor="middle" font-size="10.5" font-weight="800" fill="#15803d">新 θ</text>
  <rect x="46" y="164" width="328" height="60" rx="10" fill="#fff7ed" stroke="#fb923c" stroke-width="1.5"/>
  <text x="210" y="188" text-anchor="middle" font-size="12" font-weight="800" fill="#c2410c">變分原理保證：E(θ) ≥ E₀（真實基態能量）</text>
  <text x="210" y="210" text-anchor="middle" font-size="11.5" fill="#475569">應用：新藥分子結合能 · 固氮催化劑 · 電池電解質設計</text>
</svg>

</div>
<div class="right">

### 為什麼 VQE 適合 NISQ 時代？
- <strong>把淺層留給 QPU、把迭代留給 CPU</strong>：
  - 容錯時代的 QPE 需極深電路；VQE 改用淺層可調參數電路 `U(θ)`，在退相干前完成量測。
- <strong>計算流程</strong>：
  1. 將分子電子哈密頓量 `H` 透過 Jordan-Wigner 轉換成 Pauli 字串之和。
  2. QPU 量測各 Pauli 項期望值；CPU 彙總能量 `E(θ)` 並以梯度／COBYLA 更新 `θ`。
  3. 反覆收斂逼近分子最低基態能量 <code>E<sub>0</sub></code>！

</div>
</div>

<!--
量子化學模擬被公認為最有可能率先實現商業實用量子優勢的領域，因為分子電子結構本身即為指數維度的量子多體問題，不需載入龐大古典資料集。
-->

---

<!-- header: '5.1 量子模擬、最佳化與 QML' -->

## 組合最佳化（QAOA）與量子機器學習（QML）：炒作 vs. 現實

<div class="split55">
<div class="left">

### 📊 QAOA（量子近似最佳化演算法）
- <strong>適用問題</strong>：Max-Cut、排程、物流路徑與投資組合配置（皆可轉為 QUBO / Ising 模型）。
- <strong>核心機制</strong>：交替施作「問題成本層 <code>e<sup>−iγH<sub>C</sub></sup></code>」與「混合驅動層 <code>e<sup>−iβH<sub>M</sub></sup></code>」，由古典最佳化器微調 `(γ, β)`。
- <strong>現實評估</strong>：淺層 QAOA 在多數問題上仍面臨頂尖古典啟發式演算法的激烈競爭，尚未證明全域指數優勢。

</div>
<div class="right">

### 🤖 量子機器學習（QML）的理性審視
- <strong>主流路線</strong>：量子核方法（Quantum Kernels）與變分量子神經網路（QNN）。
- <strong>兩大核心瓶頸（避免過度炒作）</strong>：
  1. <strong>資料載入瓶頸</strong>：把海量古典大數據編碼成量子態的成本極易吃掉計算加速。
  2. <strong>貧瘠高原（Barren Plateaus）</strong>：當電路隨位元數變深且過於隨機時，目標函數梯度隨 <code>2<sup>-n</sup></code> <strong>指數級歸零</strong>，訓練徹底卡死！

</div>
</div>

<!--
理解「貧瘠高原（Barren Plateaus）」與「資料載入瓶頸」能幫助工程師理性判斷 QML 的研究邊界：QML 最具潛力的場域其實是「輸入本身就是量子態（來自量子感測器或量子模擬）」的學習任務。
-->

---

<!-- header: '5.2 量子軟體堆疊與 Qiskit 2.x' -->

## 完整量子軟體堆疊與 Transpiler（轉譯最佳化器）

從你寫的 Python 程式碼到實體晶片發射微波脈衝，中間經過四層精密轉換：

1. <strong>應用與演算法層</strong>：Qiskit / PennyLane / Cirq 撰寫邏輯電路（如 `H`, `CCX`, `QFT`）。
2. <strong>量子編譯器（Transpiler）——效能勝負關鍵！</strong>：
   - <strong>基底閘分解（Basis Decomposition）</strong>：把高階閘（如 Toffoli）拆解成該晶片原生支援的閘集（例如 IBM Heron 的 `{CZ, ID, RZ, SX, X}`）。
   - <strong>佈局與路由（Layout & SWAP Routing）</strong>：若邏輯電路要對 `q0` 與 `q5` 做 `CNOT`，但晶片上兩者不相鄰，Transpiler 必須自動插入 `SWAP` 閘搬運（每個 `SWAP` = 3 個雙量子閘！）。
   - <strong>閘化簡最佳化</strong>：消去相鄰互逆閘（如 `H·H = I`）、合併連續旋轉角度，盡力壓低電路深度！
3. <strong>脈衝控制層（Pulse / OpenQASM 3）</strong>：將原生閘編譯為奈秒級微波或雷射波形。
4. <strong>物理硬體層（QPU）</strong>：於極低溫或真空腔體中執行演化並回傳統計計數。

<!--
在 Qiskit 中設定 optimization_level=3 可啟用進階路由與閘化簡；在 NISQ 硬體上，好的 Transpiler 往往能把電路總錯誤率壓低數倍。
-->

---

<!-- header: '5.2 量子軟體堆疊與 Qiskit 2.x' -->

## Qiskit 2.x 實戰（一）：建構貝爾態與三量子位元 GHZ 糾纏態

```python
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

# 建立 3-Qubit GHZ 最大糾纏態：(|000⟩ + |111⟩) / √2
qc = QuantumCircuit(3)
qc.h(0)              # q0 進入 |+⟩ 疊加態
qc.cx(0, 1)          # q0 ➔ q1 建立貝爾糾纏
qc.cx(1, 2)          # q1 ➔ q2 擴展為三體 GHZ 糾纏
qc.measure_all()     # 加入全部位元測量

# 使用 Qiskit 2.x 標準 Sampler Primitive 執行 1024 次抽樣
sampler = StatevectorSampler()
job = sampler.run([qc], shots=1024)
counts = job.result()[0].data.meas.get_counts()
print(counts)        # 約 {'000': 518, '111': 506}
```

<div class="callout">
<strong>程式觀察：</strong>理想模擬下只會出現 <code>000</code> 與 <code>111</code>（各約 50%）；若放到真實 IBM QPU 執行，則會因退相干與讀取雜訊出現少量的 <code>001</code>、<code>010</code> 等錯誤位元串！
</div>

<!--
GHZ 態（Greenberger-Horne-Zeilinger State）是貝爾態向多體的自然推廣，常作為基準電路來驗證硬體多量子位元糾纏品質與串擾程度。
-->

---

<!-- header: '5.2 量子軟體堆疊與 Qiskit 2.x' -->

## Qiskit 2.x 實戰（二）：Primitives 核心架構（Sampler vs. Estimator）

Qiskit 1.x/2.x 全面導入雲端原生的 <strong>Primitives（原語介面）</strong>，將「怎麼執行電路」與「演算法需要什麼統計量」乾淨解耦：

| Primitive 原語 | 輸出的核心結果 | 適用演算法場景 | 內建支援能力 |
| :--- | :--- | :--- | :--- |
| <strong>Sampler</strong> | 測量位元串的<strong>抽樣計數（Bitstring Counts）</strong> | Grover、Shor、貝爾／GHZ 態、QAOA 抽樣 | 動態去耦（DD）、雲端批次排程 |
| <strong>Estimator</strong> | 可觀測量算子 `O` 的<strong>期望值 <code>⟨ψ&#124;O&#124;ψ⟩</code></strong> | <strong>VQE 分子能量</strong>、QML 損失函數、物理模擬 | 自動基底切換 ＋ <strong>內建錯誤緩解（ZNE / TREX）</strong> |

```python
from qiskit.quantum_info import SparsePauliOp
from qiskit.primitives import StatevectorEstimator

observable = SparsePauliOp.from_list([("ZZZ", 1.0)])  # 測量三體 ZZZ 關聯期望值
result = StatevectorEstimator().run([(qc_no_meas, observable)]).result()
print("Expectation ⟨ZZZ⟩ =", result[0].data.evs)
```

<!--
Primitives 讓開發者不必手動撰寫繁瑣的基底旋轉與雜訊外推程式碼，只需宣告「要抽樣（Sampler）」或「要算期望值（Estimator）」，由 Runtime 後端自動處理最佳化與錯誤緩解。
-->

---

<!-- header: '5.2 量子軟體堆疊與 Qiskit 2.x' -->

## NISQ 生存工具箱：錯誤緩解（QEM）vs. 錯誤更正（QEC）

在百萬物理位元容錯機問世前，<strong>量子錯誤緩解（Quantum Error Mitigation, QEM）</strong> 是從有雜訊硬體榨出準確期望值的關鍵技術：

- <strong>兩大主流 QEM 技術</strong>：
  1. <strong>零雜訊外推（Zero-Noise Extrapolation, ZNE）</strong>：故意把同一電路放大雜訊 `1×, 3×, 5×`（例如插入互逆閘 <code>G·G<sup>†</sup></code> 拉伸脈衝），量測不同雜訊強度下的期望值，再用古典曲線<strong>外推回「雜訊 = 0」的理想值</strong>！
  2. <strong>讀取錯誤緩解（Readout Mitigation / TREX）</strong>：預先量測晶片把 `0` 誤讀成 `1` 的混淆矩陣，再以反矩陣修正最終統計分布。
- <strong>QEM 的天生天花板</strong>：
  - QEM <strong>不耗額外物理位元</strong>，但隨著電路深度增加，為了維持統計精度所需的抽樣次數（Shots）會<strong>指數爆炸</strong>；因此長遠來看仍必須依賴 <strong>QEC（容錯糾錯）</strong>！

<!--
ZNE 與 TREX 已被整合進 IBM Qiskit Runtime 的 resilience_level 設定中，讓研究人員在不增加實體位元數的情況下，於 100+ Qubit 淺層物理模擬實驗中獲得接近精確解的期望值。
-->

---

<!-- header: '5.3 量子軟體工程（QSE）' -->

## 當軟體工程遇上量子電腦（Quantum SE 新挑戰）

把古典軟體工程（SE）的開發、測試與除錯方法搬到量子程式上，傳統假設會面臨四重衝擊：

| 軟體工程環節 | 古典軟體開發 | 量子軟體工程（QSE）新挑戰 |
| :--- | :--- | :--- |
| <strong>程式斷言（Assertion）</strong> | 確定性比對 `assert y == 42` | 輸出本質為機率分布，須改用<strong>統計假設檢定</strong>（如卡方檢定 χ<sup>2</sup>、KS 檢定） |
| <strong>除錯（Debugging）</strong> | 設中斷點、`print()` 檢視變數 | 真機中途觀測即破壞疊加態，僅能靠模擬器或非破壞性投影斷言 |
| <strong>測試預言（Oracle）</strong> | 輸入規模小可手算預期輸出 | 大規模量子態無法以古典電腦精算標準答案（須用蛻變測試 Metamorphic Testing） |
| <strong>版本與硬體漂移</strong> | 同一份執行檔行為完全固定 | QPU 每日校準漂移、不同拓撲 Transpile 結果差異大 |

<!--
量子軟體工程（QSE / QST）已成為 ICSE、FSE、ASE、TSE 等軟體工程頂會的熱門研究子領域，核心在於建立可擴展、具統計嚴謹性的量子驗證與測試框架。
-->

---

<!-- header: '5.3 量子軟體工程（QSE）' -->

## 量子不穩定測試（Quantum Flaky Tests）與實務治理

在軟體測試研究中，<strong>不穩定測試（Flaky Tests）</strong>指的是「程式碼沒改，但同一個測試有時通過、有時失敗」——而在量子軟體中，不穩定性是<strong>與生俱來的物理特性</strong>！

- <strong>三大成因分類</strong>：
  1. <strong>有限抽樣隨機性（Finite-Shot Variance）</strong>：即使在無雜訊理想模擬器上，`shots = 100` 測貝爾態偶爾也會出現 `62:38`，若斷言門檻設太死板就會誤報失敗！
  2. <strong>硬體雜訊與時間漂移（Hardware Noise Drift）</strong>：同一支電路在上午與下午跑在同台 QPU 上，因 <code>T<sub>1</sub>/T<sub>2</sub></code> 漂移可能讓統計檢定失敗。
  3. <strong>隨機編譯器種子（Stochastic Transpiler）</strong>：SABRE 等啟發式路由演算法具隨機性，每次編譯產出的 `SWAP` 數與深度不同！
- <strong>工程緩解最佳實務</strong>：
  - 固定模擬器與 Transpiler 隨機種子（`seed_transpiler`）；
  - 依統計檢定力（Statistical Power）合理拉高 `shots` 並採用顯著水準控制（如 Holm-Bonferroni 校正）；
  - 區分「功能邏輯回歸測試（跑無雜訊模擬器）」與「硬體效能監控測試（跑真機）」。

<!--
結合古典軟體測試中的 Flaky Test 治理經驗與量子統計檢定，是跨領域軟體工程師切入量子研究極具價值的切入點。
-->

---

<!-- header: '5.4 HNDL 威脅與晶格密碼' -->

## 「先竊取、後解密（HNDL）」與 Mosca 不等式數值評估

<div class="callout">
<strong>先竊取、後解密（Harvest Now, Decrypt Later, HNDL）：</strong><br>
國家級或進階攻擊者<strong>今天</strong>就能截獲並長期儲存您以 RSA／ECC 加密的機密流量（醫療病歷、金融交易、國防情資、商業專利），靜待未來容錯量子電腦問世，再用 Shor 演算法一次性全部解密！
</div>

### 🧮 Mosca 不等式實戰數值評估
令 <strong>X</strong> = 資料需保密年限、<strong>Y</strong> = 企業完成密碼遷移所需年限、<strong>Z</strong> = 容錯量子電腦問世年限。  
<strong>風險判定鐵律</strong>：只要 <strong>X + Y > Z</strong>，代表您的系統<strong>今天就已經處於風險之中</strong>！

- <strong>實務案例（醫院電子病歷系統）</strong>：
  - 病歷依法需保密 `X = 15 年`；大型醫院清查與升級所有系統與憑證需 `Y = 5 年`。
  - 合計 `X + Y = 20 年` ➔ 只要容錯量子電腦在未來 <strong>20 年內</strong>問世（`Z < 20`），<strong>現在立刻啟動 PQC 遷移就已經迫在眉睫</strong>！

<!--
Mosca 不等式（由量子密碼學者 Michele Mosca 提出）將抽象的未來科技威脅轉化為企業資安長（CISO）可量化的風險決策公式。
-->

---

<!-- header: '5.4 HNDL 威脅與晶格密碼' -->

## 晶格密碼學（Lattice & LWE）直覺：為何連量子電腦都難解？

RSA 依賴「質因數分解」，因為具備週期結構而被 Shor 的 QFT 一擊瓦解；後量子密碼改用<strong>缺乏週期性的高維幾何難題</strong>：

- <strong>高維晶格（High-Dimensional Lattice）</strong>：
  - 想像在 <strong>500 到 1,000 維空間</strong>中無限延伸的規則網格點陣。
  - <strong>最短向量問題（SVP）</strong>：給定一組歪斜的「壞基底（公鑰）」，要在上千維空間中找出離原點最近的格點——連量子電腦也找不到有效率的週期捷徑！
- <strong>帶雜訊線性方程組（Learning With Errors, LWE）</strong>：
  - 古典線性方程組 `A · s = b` 用高斯消去法瞬間就解出來了；
  - 但只要在等號右邊加上一點微小的**隨機雜訊 `e`**：<strong>A · s + e = b (mod q)</strong>，高斯消去法在消元過程中會把雜訊指數放大，讓還原秘密向量 `s` 瞬間變成極端困難的晶格難題！

<div class="callout">
<strong>核心直覺：</strong>LWE 的優點在於「<strong>加解密只需單純的矩陣乘法與加法（在古典 CPU 上跑得極快！）</strong>」，卻能抵禦已知的所有古典與量子攻擊！
</div>

<!--
NIST 最終選定的 ML-KEM 與 ML-DSA 採用的是結構化模組晶格（Module-LWE / Module-SIS），在安全性、運算速度與金鑰尺寸之間取得了極佳的工程平衡。
-->

---

<!-- header: '5.5 NIST PQC 正式標準與遷移' -->

## NIST 後量子密碼（PQC）正式標準（2024 發布）

| NIST 標準編號 | 原演算法名稱 | 功能定位 | 數學基礎 | 取代對象 |
| :--- | :--- | :--- | :--- | :--- |
| <strong>FIPS 203 (ML-KEM)</strong> | CRYSTALS-Kyber | <strong>金鑰封裝機制（KEM）</strong> | 模組晶格（Module-LWE） | RSA / ECDH 金鑰交換 |
| <strong>FIPS 204 (ML-DSA)</strong> | CRYSTALS-Dilithium | <strong>數位簽章（主要標準）</strong> | 模組晶格（Module-LWE/SIS） | RSA / ECDSA 數位簽章 |
| <strong>FIPS 205 (SLH-DSA)</strong> | SPHINCS+ | <strong>無狀態雜湊數位簽章</strong> | 純雜湊函數（高保守備案） | RSA / ECDSA（防晶格萬一遭破） |
| <strong>未來 FIPS 206 (FN-DSA)</strong> | FALCON | 精簡型數位簽章（制定中） | NTRU 晶格（簽章尺寸更小） | 頻寬受限之憑證／物聯網 |

- <strong>2025 新增備援</strong>：NIST 亦選定 <strong>HQC</strong>（基於錯誤更正碼 Code-Based）作為 ML-KEM 的非晶格備援金鑰封裝標準，分散單一數學家族風險！

<!--
多元數學基礎策略（晶格 ＋ 雜湊 ＋ 編碼理論）是 NIST 十年評選最核心的風險控管思維，確保不會把全球網際網路的雞蛋全放在同一個籃子裡。
-->

---

<!-- header: '5.5 NIST PQC 正式標準與遷移' -->

## 企業遷移實務：混合模式（Hybrid Mode）與密碼敏捷性

- <strong>過渡期黃金標準：混合金鑰交換（Hybrid Key Exchange）</strong>：
  - Google Chrome、Cloudflare、Apple iMessage（PQ3）與 Signal（PQXDH）已全面部署 <strong>X25519 + ML-KEM-768</strong> 混合模式！
  - <strong>雙重保險邏輯</strong>：同時用傳統 ECC 與後量子 ML-KEM 各產生一把共享金鑰，再透過 KDF 混合成最終會話金鑰——<strong>只要兩者其中之一沒被攻破，連線就絕對安全！</strong>
- <strong>密碼敏捷性（Crypto-Agility）四步驟</strong>：
  1. <strong>盤點清查（CBOM）</strong>：建立「密碼物料清單（Cryptographic Bill of Materials）」，找出系統中所有寫死的 RSA/ECC 憑證與 API。
  2. <strong>分級優先遷移</strong>：依 Mosca 不等式優先保護高機密、長壽命資料與 TLS 外部通道。
  3. <strong>抽象解耦架構</strong>：將加密實作從業務邏輯抽離為可插拔元件（支援設定檔切換演算法）。
  4. <strong>效能壓測</strong>：留意 PQC 公鑰／簽章變大對 TLS 握手封包分片與嵌入式設備記憶體的影響。

<!--
在企業實務上，TLS 1.3 導入 X25519MLKEM768 的額外延遲微乎其微（常在數毫秒內），但數位簽章鏈（憑證層級）因體積顯著增大，仍是基礎設施遷移中挑戰最大的環節。
-->

---

<!-- header: '5.6 常見疑問與易混淆觀念（Q&A）' -->

## ❓ 常見疑問 Q&A（1/3）：PQC 需要買量子電腦才能跑嗎？

<div class="callout">
<strong>Q1：導入「後量子密碼（PQC）」，是不是代表企業要花大錢買量子電腦或拉量子光纖？</strong><br>
<strong>A：完全不用！（這是最常見的字面誤解！）</strong><br>
「後量子（Post-Quantum）」的意思是「<strong>在量子時代依然安全的古典密碼演算法</strong>」。ML-KEM、ML-DSA 與 SLH-DSA 全都是純軟體／數學演算法，直接跑在你現在的 <strong>x86 / ARM 手機、筆電與伺服器</strong>上，只需更新 OpenSSL、瀏覽器與 TLS 設定即可無縫部署！
</div>

<div class="callout">
<strong>Q2：為什麼 PQC 的公鑰和簽章比 ECC 大那麼多？會拖垮網速嗎？</strong><br>
<strong>A：</strong>ECC-256 公鑰僅 32 bytes，而 ML-KEM-768 公鑰約 1,184 bytes、密文約 1,088 bytes（大數十倍），因為它需要傳遞高維晶格矩陣／向量；但 ML-KEM 的<strong>加減乘運算極快</strong>，在現代寬頻網路下實測對 TLS 握手時間幾乎無感，僅在極低頻寬物聯網（IoT）需要特別最佳化。
</div>

<!--
釐清「後量子密碼 ＝ 跑在古典電腦上對抗量子攻擊的新數學」能立刻消除多數工程主管對 PQC 遷移成本的恐懼。
-->

---

<!-- header: '5.6 常見疑問與易混淆觀念（Q&A）' -->

## 💡 易混淆觀念辨析（2/3）：QKD（量子金鑰分發）vs. PQC（後量子密碼）

許多人常把「量子密碼（QKD）」與「後量子密碼（PQC）」混在一起，兩者其實是<strong>截然不同的技術路線</strong>：

| 比較維度 | PQC（後量子密碼，如 ML-KEM） | QKD（量子金鑰分發，如 BB84） |
| :--- | :--- | :--- |
| <strong>安全基礎</strong> | <strong>數學計算難度</strong>（高維晶格、雜湊） | <strong>物理定律</strong>（不可複製定理、觀測塌縮） |
| <strong>所需硬體</strong> | <strong>現有古典電腦與網際網路</strong>（純軟體升級） | 專用<strong>單光子發射器、偵測器與光纖／衛星</strong> |
| <strong>傳輸距離與擴展</strong> | 全球網際網路無距離限制、支援所有端點 | 光纖損耗限制（百公里級，需可信中繼節點） |
| <strong>能否做數位簽章／身分驗證？</strong> | <strong>可以</strong>（ML-DSA / SLH-DSA 完整涵蓋） | <strong>不行！</strong> 仍需搭配古典／PQC 認證防中間人攻擊 |
| <strong>NSA / NIST 官方立場</strong> | <strong>全球網際網路唯一主力遷移標準</strong> | 僅限極特殊點對點專線，不建議用於一般網路 |

<div class="callout">
<strong>一句話區分：</strong><strong>PQC</strong> 是用新數學全面升級整個網際網路；<strong>QKD</strong> 是用實體量子光學設備在點對點專線上分發對稱金鑰！
</div>

<!--
美國國安局（NSA）與英國 NCSC 皆明確建議一般企業與政府優先投資 PQC 遷移，而非昂貴且無法取代數位簽章的 QKD 硬體。
-->

---

<!-- header: '5.6 常見疑問與易混淆觀念（Q&A）' -->

## 💡 易混淆觀念辨析（3/3）：QEM vs. QEC ＆ 學習時機

<div class="callout">
<strong>Q3：錯誤緩解（QEM）跟錯誤更正（QEC）聽起來很像，兩者到底差在哪？</strong><br>
<strong>A：</strong><br>
• <strong>QEC（錯誤更正，如表面碼）</strong>＝「<strong>即時醫療手術</strong>」：多花大量物理位元，在電路執行<strong>中途</strong>偵測並修好每一筆錯誤，能讓深層電路（如 Shor）真正跑完。<br>
• <strong>QEM（錯誤緩解，如 ZNE）</strong>＝「<strong>事後濾鏡修圖</strong>」：不增加物理位元，改用多跑幾次電路做古典統計後處理把期望值估準——適合淺層 VQE，但無法取代 QEC 跑超深演算法！
</div>

<div class="callout">
<strong>Q4：容錯量子電腦可能還要 10 年才普及，現在學量子運算會不會太早？</strong><br>
<strong>A：一點都不早！</strong>① <strong>PQC 遷移現在就在發生</strong>（Chrome/Cloudflare 已上線，資安與後端工程師即刻受影響）；② <strong>Qiskit 雲端真機與模擬器免費開放</strong>，現在建立線性代數、量子軟工與演算法直覺，就像 1980 年代提前掌握網路協定與平行計算一樣具備長期複利優勢！
</div>

<!--
這兩組對比為整個五單元課程畫下務實的工程定位：既不盲目追捧過度炒作，也不低估未來十年的典範轉移。
-->

---

<!-- header: '5.7 觀念檢測與全課程總結' -->

### 觀念檢測：HNDL 威脅與 NIST PQC (CCQ 1)

<div class="ccq-box" data-answer="C" data-explain="「先竊取、後解密（HNDL）」攻擊讓長期機密資料在今天就被錄存，等待未來量子電腦解密；因此 NIST 已標準化基於晶格與雜湊的 ML-KEM 與 ML-DSA 供企業提前遷移。">

<strong>既然目前尚未出現能破解 RSA-2048 的容錯量子電腦，為何 Chrome 與 NIST 已經開始部署後量子密碼（ML-KEM / ML-DSA）？</strong>

- <strong>A.</strong> 因為後量子密碼必須運行在專屬量子晶片上，無法相容於現有的古典 CPU 與網路協定。
- <strong>B.</strong> 因為目前的 NISQ 量子電腦已經能在數秒內用 Grover 演算法破解所有 TLS 1.3 連線。
- <strong>C.</strong> 因為攻擊者可「先竊取加密流量、未來再解密」，且大型企業遷移密碼架構需要數年時間。
- <strong>D.</strong> 因為 ML-KEM 的金鑰與密文長度比傳統 ECC 更短，純粹是為了節省網路頻寬而升級。

</div>

<!--
事實上後量子密碼（PQC）完全運行在傳統古典電腦上，且其金鑰與簽章尺寸通常比 ECC 更大（而非更小），部署的核心驅動力正是防範 HNDL 與提前建立密碼敏捷性。
-->

---

<!-- header: '5.7 觀念檢測與全課程總結' -->

### 觀念檢測：VQE、Transpiler 與 Qiskit Primitives (CCQ 2)

<div class="ccq-box" data-answer="A" data-explain="在 Qiskit 2.x 中，Estimator 專門用來計算可觀測量（如分子哈密頓量）的期望值並整合錯誤緩解，而 Sampler 則用來回傳測量位元串的抽樣計數。">

<strong>在 Qiskit 2.x 開發 VQE 分子能量模擬程式並部署至實體超導晶片時，下列哪項工程決策最正確？</strong>

- <strong>A.</strong> 使用 Estimator 計算哈密頓期望值，並透過 Transpiler 將電路映射至晶片原生閘與拓撲。
- <strong>B.</strong> 在執行中途對量子位元使用 print() 檢視複數振幅，以取代古典最佳化器的參數更新。
- <strong>C.</strong> 直接跳過 Transpiler 的 SWAP 路由步驟，因為超導晶片天生具備全連接（All-to-All）拓撲。
- <strong>D.</strong> 刻意加深隨機參數化電路的層數，以消除貧瘠高原現象並讓梯度隨位元數指數級放大。

</div>

<!--
CCQ 2 綜合檢核 Qiskit Primitives 分工、Transpiler 角色、不可中途觀測與貧瘠高原（Barren Plateaus）四項實務概念。
-->

---

<!-- header: '5.7 觀念檢測與全課程總結' -->

### 觀念檢測：量子軟體測試與 QKD vs. PQC (CCQ 3)

<div class="ccq-box" data-answer="D" data-explain="PQC 基於數學難題且可直接透過軟體部署於現有網際網路並提供數位簽章；QKD 則需專用量子光學硬體且無法單獨完成身分驗證與數位簽章。">

<strong>關於後量子密碼（PQC）與量子金鑰分發（QKD）兩大安全技術的比較，下列敘述何者最正確？</strong>

- <strong>A.</strong> QKD 僅需純軟體更新即可在現有手機與瀏覽器上運行，無須任何額外光學硬體設備。
- <strong>B.</strong> PQC 的安全性完全建立在不可複製定理等物理定律之上，不仰賴任何數學計算難題。
- <strong>C.</strong> QKD 能同時取代 RSA 金鑰交換與 ECDSA 數位簽章，因此被 NIST 定為全球網路唯一標準。
- <strong>D.</strong> PQC 可直接部署於現有古典網路並支援數位簽章；QKD 需專用光學硬體且受距離限制。

</div>

<!--
CCQ 3 檢核是否清楚區分 PQC 與 QKD 的技術本質、硬體需求與資安適用邊界。
-->

---

<!-- header: '5.7 觀念檢測與全課程總結' -->

## 第五單元重點即時填空複習

1. 結合淺層參數化量子電路與古典最佳化器來求解分子基態能量的混合演算法稱為 <span class="quiz-blank" data-answer="VQE (變分量子特徵值求解器)"></span>。
2. 負責將高階量子電路分解為硬體原生閘並插入 SWAP 路由的編譯元件稱為 <span class="quiz-blank" data-answer="Transpiler (量子轉譯最佳化器)"></span>。
3. 透過故意放大雜訊再外推回零雜訊的 NISQ 後處理技術稱為 <span class="quiz-blank" data-answer="ZNE (零雜訊外推 / 錯誤緩解 QEM)"></span>。
4. 評估系統是否已暴露於 HNDL 威脅的公式 <strong>X + Y > Z</strong> 稱為 <span class="quiz-blank" data-answer="Mosca 不等式"></span>。
5. NIST 2024 正式標準化的晶格金鑰封裝機制為 <span class="quiz-blank" data-answer="FIPS 203 (ML-KEM / Kyber)"></span>，主要數位簽章標準為 <span class="quiz-blank" data-answer="FIPS 204 (ML-DSA / Dilithium)"></span>。

<!--
點擊各藍色虛線空格即時檢核本單元核心名詞掌握度。
-->

---

<!-- header: '5.7 觀念檢測與全課程總結' -->

## ⚛️ 量子電腦五單元全景回顧與延伸學習

1. <strong>Unit 01 量子位元</strong>：狄拉克符號、複數機率幅疊加、全域／相對相位、張量積、布洛赫球與波干涉本質。
2. <strong>Unit 02 量子閘與糾纏</strong>：么正可逆閘、矩陣乘法順序、`H + CNOT` 四大貝爾態、超密編碼、不可複製定理與隱形傳態。
3. <strong>Unit 03 經典演算法</strong>：P/NP/BQP 版圖、Phase Kickback、Deutsch-Jozsa、Grover 振幅放大 `O(√N)`、QFT/QPE 與 Shor 破 RSA。
4. <strong>Unit 04 硬體與容錯</strong>：DiVincenzo 準則、NISQ 退相干 <code>T<sub>1</sub>/T<sub>2</sub></code>、五大硬體平台、症候群測量與表面碼容錯門檻。
5. <strong>Unit 05 應用與 PQC</strong>：VQE/QAOA、Qiskit 2.x Primitives、量子軟體不穩定測試、HNDL 與 NIST ML-KEM / ML-DSA 遷移。

> 🛡️ <strong>無縫銜接下一門課</strong>：想更深入掌握對稱／非對稱密碼、TLS 1.3、OWASP 安全開發與 AI 時代資安治理？歡迎前往 <strong>[資訊安全（InfoSec）課程](../../../InfoSec/index.html)</strong>！

<!--
五個單元完整串起物理直覺、電路數學、演算法、硬體容錯、軟體實作與資安防禦，構成現代資工學者必備的量子素養全景圖。
-->
