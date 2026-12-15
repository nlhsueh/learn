---
marp: true
theme: ase-theme
_class: lead
paginate: true
header: '量子電腦 | 第四單元：量子硬體、雜訊與容錯'
footer: '[nlh·learn](../../../index.html) · [⚛️ 量子電腦 (QC)](../../index.html) <span class="footer-nav-group"><a class="footer-ch-nav" href="qc03_algorithms.html" title="上一單元：Ch 03 經典量子演算法">‹</a><a class="footer-ch-nav" href="qc05_apps_pqc.html" title="下一單元：Ch 05 量子應用、Qiskit 與後量子密碼">›</a></span>'
---

# ⚛️ 量子電腦（Quantum Computing）

### 第四單元：量子硬體平台、雜訊與容錯量子運算

<strong>個人系統化學習教材（大學進階規格 · 含常見疑問 Q&A）</strong>  
逢甲大學 資訊工程學系 · nlh-learn

<!--
本單元探討從理想演算法到實用量子電腦的工程鴻溝：涵蓋 DiVincenzo 準則、NISQ 指標、退相干雜訊解剖、五大硬體平台比較、稀釋製冷機堆疊、位元／相位翻轉症候群查錯、Shor 碼與表面碼容錯門檻。
-->

---

<!-- _class: outline outline-slide -->

## 第四單元：學習藍圖與核心架構

<div class="outline-columns">
  <div>
    <h3>第一部分：硬體條件、雜訊與五大平台</h3>
    <ul>
      <li><a href="#3"><b>4.1 DiVincenzo 準則與 NISQ：</b></a> 實用硬體門檻、QV 與 CLOPS 指標。</li>
      <li><a href="#5"><b>4.2 量子雜訊解剖學：</b></a> T<sub>1</sub> 弛豫、T<sub>2</sub> 去相位、讀取誤差與串擾。</li>
      <li><a href="#7"><b>4.3 五大物理硬體平台深度比較：</b></a> 超導、離子阱、中性原子、光子與自旋。</li>
    </ul>
  </div>
  <div>
    <h3>第二部分：錯誤更正、表面碼、Q&A 與檢核</h3>
    <ul>
      <li><a href="#10"><b>4.4 量子錯誤更正（QEC）：</b></a> 3-Qubit 症候群表、Shor 9-Qubit 碼與穩定子。</li>
      <li><a href="#14"><b>4.5 表面碼與容錯路線圖：</b></a> 門檻定理、邏輯位元與 2024–2026 突破。</li>
      <li><a href="#16"><b>4.6 常見疑問與易混淆觀念：</b></a> 3 頁精選 Q&A 與迷思辨析。</li>
      <li><a href="#19"><b>4.7 觀念檢測與填空複習：</b></a> 3 題互動 CCQ 與重點複習。</li>
    </ul>
  </div>
</div>

<!--
理解硬體工程瓶頸與容錯門檻，是專業資工學者判讀新聞「突破千位元」與評估密碼學遷移時程的核心素養。
-->

---

<!-- header: '4.1 DiVincenzo 準則與 NISQ' -->

## 打造實用量子電腦的入場券：DiVincenzo 5+2 準則

物理學家 David DiVincenzo (2000) 提出任何候選硬體必須滿足的 <strong>5 項運算準則 ＋ 2 項通訊準則</strong>：

1. <strong>可擴展且定義明確的 Qubit 系統</strong>：能穩定擴充至成千上萬個獨立可定址的二能階系統。
2. <strong>可靠初始化能力</strong>：能快速且高純度地將所有位元重置為 `|00…0⟩` 基態。
3. <strong>夠長的相干時間（Coherence Time）</strong>：<code>T<sub>1</sub>, T<sub>2</sub></code> 必須比單次閘操作時間長上 <code>10<sup>4</sup></code> 倍以上。
4. <strong>通用量子閘集</strong>：能精準實作單量子旋轉與高保真雙量子糾纏閘（如 `CNOT` / `CZ`）。
5. <strong>高效率個別位元測量</strong>：能快速且低誤判地讀出特定位元的 `0` 或 `1`。
- <strong>（+2 通訊準則）</strong>：⑥ 靜態位元與飛行位元（光子）間可互相轉換；⑦ 飛行位元可高保真遠距傳輸。

<!--
這 5+2 條準則至今仍是全球評估超導、離子阱、中性原子、光子與拓撲位元成熟度的黃金標準。
-->

---

<!-- header: '4.1 DiVincenzo 準則與 NISQ' -->

## NISQ 時代的工程現實與三大效能指標

John Preskill (2018) 定義當前的 <strong>NISQ（Noisy Intermediate-Scale Quantum）</strong> 過渡時代：擁有數十至數千個<strong>有雜訊的物理位元</strong>，尚未實現大規模全面容錯。

- <strong>為何「只看 Qubit 數量」極易被誤導？</strong> 就像買電腦不能只看核心數，還得看品質與速度：
  1. <strong>規模（Scale）</strong>：實體物理位元數與晶片連接拓撲（Connectivity）。
  2. <strong>品質（Quality — Quantum Volume, QV）</strong>：綜合考量位元數、閘保真度、串擾與編譯器效率；若 <code>QV = 2<sup>d</sup></code>，代表機器能可靠執行寬度 `d`、深度 `d` 的隨機方陣電路。
  3. <strong>速度（Speed — CLOPS）</strong>：每秒可執行的電路層數（Circuit Layer Operations Per Second），決定 VQE／QAOA 與即時解碼的吞吐量。

<div class="callout">
<strong>現實尺度對照：</strong>執行 Shor 破解 RSA-2048 估計需數千個高純度<strong>邏輯位元</strong>，依現有錯誤率換算約需<strong>數十萬至數百萬個物理位元</strong>！
</div>

<!--
除了 QV 與 CLOPS，近年學界也更常使用「雙量子閘保真度（2Q Gate Fidelity）」與「邏輯錯誤率壓低因子 Λ」來衡量是否逼近容錯門檻。
-->

---

<!-- header: '4.2 量子雜訊解剖學' -->

## 量子雜訊解剖（一）：退相干 T<sub>1</sub> 弛豫 vs. T<sub>2</sub> 去相位

量子位元對環境極度敏感，任何微弱的熱震動、磁場波動或宇宙射線都會引發<strong>退相干（Decoherence）</strong>：

<div class="split55">
<div class="left">

### 📉 T<sub>1</sub>（能量弛豫時間 / Relaxation）
- <strong>物理機制</strong>：高能態 `|1⟩` 自發放出能量，衰變回低能基態 `|0⟩`（Amplitude Damping）。
- <strong>布洛赫球畫面</strong>：向量從南極 `|1⟩` 逐漸**往上收縮至北極 `|0⟩`**。
- <strong>典型數值</strong>：超導晶片約 `100 – 400 μs`；離子阱可達數秒至數分鐘。

</div>
<div class="right">

### 🌀 T<sub>2</sub>（去相位時間 / Dephasing）
- <strong>物理機制</strong>：即使能量沒流失，`|0⟩` 與 `|1⟩` 之間的**相對相位 `φ` 發生隨機漂移**，疊加干涉能力瓦解！
- <strong>布洛赫球畫面</strong>：赤道上的 `|+⟩` 向量<strong>水平向球心內縮</strong>，退化為古典 50/50 混合態。
- <strong>物理鐵律</strong>：<strong>T<sub>2</sub> ≤ 2 T<sub>1</sub></strong>（任何能量流失必然同時破壞相位，但去相位可在無能量流失下單獨發生）。

</div>
</div>

<!--
因為 T2 決定了相位干涉能維持多久，實務上整個量子電路的總執行時間必須遠小於 T2，否則輸出會退化為無意義的均勻白雜訊。
-->

---

<!-- header: '4.2 量子雜訊解剖學' -->

## 量子雜訊解剖（二）：閘誤差、讀取誤差與串擾

除了靜置時的 <code>T<sub>1</sub> / T<sub>2</sub></code> 退相干，主動操作量子位元時還會引入三大誤差：

| 誤差類型 | 物理成因 | 典型錯誤率（NISQ） | 工程緩解方向 |
| :--- | :--- | :---: | :--- |
| <strong>單量子閘誤差</strong> | 微波／雷射脈衝時間或振幅微幅過轉（Over/Under-rotation） | `0.01% – 0.1%` | 脈衝整形（DRAG）與自動化校準 |
| <strong>雙量子閘誤差</strong> | `CNOT / CZ` 需耦合兩位元、耗時更長，是<strong>最大誤差瓶頸</strong> | `0.1% – 1%` | 減少電路 `CNOT` 深度與優化耦合器 |
| <strong>讀取誤差（Readout）</strong> | 測量階段發生誤判（特別是 <code>&#124;1⟩</code> 測量中途衰變成 <code>&#124;0⟩</code>） | `0.5% – 3%` | 混淆矩陣反推（Readout Mitigation） |
| <strong>串擾（Crosstalk）</strong> | 操控 `q0` 的微波／雷射意外干擾到相鄰未操作的 `q1` | 視拓撲而定 | 動態去耦（Dynamical Decoupling）與稀疏排程 |

<div class="callout">
<strong>關鍵認知：</strong>雙量子閘錯誤率是否能穩定壓低至 <strong>0.1%（99.9% 保真度）以下</strong>，是決定表面碼容錯成本能否從「千換一」降到「百換一」的勝負關鍵！
</div>

<!--
這也是為何在 Qiskit 編譯（Transpile）時，最核心的最佳化目標往往是「最小化雙量子閘（CX / CZ / ECR）總數與深度」。
-->

---

<!-- header: '4.3 五大物理硬體平台深度比較' -->

## 五大主流物理量子硬體平台全面對決

| 硬體路線 | 代表團隊 | 運作環境 | 核心優勢 | 主要工程挑戰 |
| :--- | :--- | :--- | :--- | :--- |
| <strong>超導電路 (Superconducting)</strong> | IBM, Google, Rigetti | ~15 mK 極低溫 | 閘極快（ns 級）、相容半導體微影製程 | <code>T<sub>1</sub>/T<sub>2</sub></code> 較短（μs 級）、僅平面近鄰連線 |
| <strong>離子阱 (Trapped Ions)</strong> | IonQ, Quantinuum | 超高真空室 | 保真度最高（>99.9%）、<strong>全連接拓撲</strong> | 閘速度較慢（μs–ms）、大規模擴展難度高 |
| <strong>中性原子 (Neutral Atoms)</strong> | QuEra, Atom Computing | 雷射光鑷陣列 | 易擴展至數千位元、可<strong>動態移動重排</strong> | 原子遺失補充與中段讀取速度 |
| <strong>光子量子 (Photonic)</strong> | PsiQuantum, Xanadu | 常溫光學晶片 | 幾乎無退相干、天然適合量子通訊網路 | 雙光子確定性交互作用與光子損耗 |
| <strong>矽自旋 (Silicon Spin)</strong> | Intel, Diraq | ~100 mK – 1 K | 尺寸奈米級、可沿用成熟 CMOS 晶圓廠 | 奈米尺度個別控制與位元間均勻性 |

<!--
目前硬體界呈現百花齊放：超導與中性原子在規模與容錯實驗進展領先，離子阱在邏輯位元保真度表現頂尖，而光子與矽自旋則具備長遠的網路與半導體整合潛力。
-->

---

<!-- header: '4.3 五大物理硬體平台深度比較' -->

## 超導量子電腦解剖：15 mK 稀釋製冷機與控制堆疊

大眾最常看到的金色「吊燈（Chandelier）」其實是<strong>稀釋製冷機（Dilution Refrigerator）</strong>的多層冷卻與微波傳輸線路：

- <strong>分層降溫架構（由上而下）</strong>：
  1. <strong>室溫層（300 K）</strong>：古典控制伺服器、FPGA／AWG（任意波形產生器），負責產生精準微波脈衝與高速解碼。
  2. <strong>50 K ➔ 4 K ➔ 0.8 K 層</strong>：多級衰減器（Attenuators）逐層濾除室溫導線傳來的熱雜訊，同時部署低雜訊放大器（HEMT）放大微弱讀取訊號。
  3. <strong>混合室底層（~10–15 mK）</strong>：比外太空微波背景（2.7 K）還冷 <strong>180 倍</strong>！超導 Transmon 晶片即懸掛於此，壓抑熱光子避免誤激發 `|0⟩ ➔ |1⟩`。
- <strong>核心擴展瓶頸（Wiring Bottleneck）</strong>：每顆物理位元需要多條同軸電纜控制，當規模邁向百萬位元時，必須發展<strong>低溫 CMOS 控制晶片（Cryo-CMOS）</strong>與模組化晶片互連！

<!--
Transmon 超導位元本質上是由約瑟夫森接面（Josephson Junction）構成的非線性 LC 振盪器，利用能階間距不均勻的特性，單獨挑選最低兩個能階作為 |0⟩ 與 |1⟩。
-->

---

<!-- header: '4.3 五大物理硬體平台深度比較' -->

## 原子系雙雄：離子阱 vs. 中性原子的拓撲優勢

<div class="split55">
<div class="left">

### ⚡ 離子阱（Trapped Ions）
- <strong>位元本質</strong>：以電磁場懸浮於真空中的帶電離子（如 Yb<sup>+</sup>、Ba<sup>+</sup>），天然完全一致（無製造誤差！）。
- <strong>核心殺手鐧</strong>：離子透過庫侖排斥力共享集體振動模態，可直接在任意兩顆離子間執行雙量子閘（<strong>All-to-All 全連接</strong>），大幅省去 `SWAP` 路由開銷。
- <strong>擴展路線</strong>：QCCD（量子電荷耦合架構），像微流道一樣在晶片區域間搬運離子。

</div>
<div class="right">

### 🔦 中性原子（Neutral Atoms）
- <strong>位元本質</strong>：以雷射「光鑷（Optical Tweezers）」在真空室中夾住數百至數千顆中性原子（如 Rb、Yb）。
- <strong>核心殺手鐧</strong>：透過激發<strong>芮得柏態（Rydberg State）</strong>瞬間開啟強耦合執行 `CZ` 閘；更可在計算中途<strong>用光鑷直接搬動原子位置</strong>，動態重構非區域連線！
- <strong>最新進展</strong>：QuEra 與哈佛團隊已展示 48 個可程式邏輯量子位元與 transversal 容錯操作。

</div>
</div>

<!--
超導晶片受限於平面固定佈線（每個位元僅連 3–4 個鄰居），而原子系平台的長距離動態重排特性，使其特別適合實作高編碼效率的新一代 qLDPC 量子糾錯碼。
-->

---

<!-- header: '4.4 量子錯誤更正（QEC）' -->

## 為什麼古典「三份拷貝多數決」在量子世界徹底失效？

古典通訊只要把 `0` 抄成 `000`，就算 1 位元翻轉成 `010`，直接讀取取多數決就能還原；但量子世界撞上<strong>三大物理高牆</strong>：

1. <strong>不可複製定理（No-Cloning）</strong>：無法將未知疊加態 `α|0⟩ + β|1⟩` 拷貝成 `|ψ⟩|ψ⟩|ψ⟩`！
2. <strong>誤差是連續的（Continuous Errors）</strong>：古典位元只有「0 變 1」一種翻轉；量子態在布洛赫球上可能發生<strong>任意微小角度旋轉</strong>，且同時包含<strong>位元翻轉（X 錯誤）</strong>與<strong>相位翻轉（Z 錯誤）</strong>！
3. <strong>直接讀取即破壞（Measurement Collapse）</strong>：只要測量資料位元本身想看它有沒有錯，疊加態就會瞬間塌縮毀滅！

<div class="callout">
<strong>QEC 的天才解法（三大核心洞見）：</strong>① 用<strong>糾纏編碼</strong>取代複製（<code>α|000⟩ + β|111⟩</code>）；② 用輔助位元測<strong>同位症候群（Parity）</strong>不偷看資料；③ 症候群測量會自動把連續小誤差<strong>離散化</strong>投影成「無錯」或「純 X / Z 翻轉」！
</div>

<!--
「誤差離散化（Digitization of Errors）」是量子錯誤更正最神奇的數學奇蹟：任何微小角度誤差 ε 的態 (cos ε·I + i sin ε·X)|ψ⟩，在測量同位症候群的瞬間，會以高機率塌縮回完全無錯態，或以極小機率塌縮為確定的 X 錯誤而被精準修正！
-->

---

<!-- header: '4.4 量子錯誤更正（QEC）' -->

## 實戰追蹤：3-Qubit 位元翻轉碼（Bit-Flip Code）症候群查錯

將 1 個邏輯態編碼至 3 個糾纏資料位元：<strong>|ψ<sub>L</sub>⟩ = α|000⟩ + β|111⟩</strong>。  
不直接測資料位元，而是用 2 個輔助位元測量相鄰兩對的 <strong>Z 同位（<code>Z<sub>1</sub>Z<sub>2</sub></code> 與 <code>Z<sub>2</sub>Z<sub>3</sub></code>）</strong>——只問「兩者是否相同」（同為 `+1`，異為 `−1`）：

| 發生的物理錯誤 | 編碼後狀態變為 | 症候群 <code>Z<sub>1</sub>Z<sub>2</sub></code> | 症候群 <code>Z<sub>2</sub>Z<sub>3</sub></code> | 解碼器診斷與修正閘 |
| :--- | :--- | :---: | :---: | :--- |
| <strong>無錯誤</strong> | <code>α&#124;000⟩ + β&#124;111⟩</code> | `+1` (同) | `+1` (同) | 無需修正 ✅ |
| <strong>q1 位元翻轉 (<code>X<sub>1</sub></code>)</strong> | <code>α&#124;100⟩ + β&#124;011⟩</code> | <strong>−1 (異)</strong> | `+1` (同) | 對 `q1` 施作 <code>X<sub>1</sub></code> 還原！ |
| <strong>q2 位元翻轉 (<code>X<sub>2</sub></code>)</strong> | <code>α&#124;010⟩ + β&#124;101⟩</code> | <strong>−1 (異)</strong> | <strong>−1 (異)</strong> | 對 `q2` 施作 <code>X<sub>2</sub></code> 還原！ |
| <strong>q3 位元翻轉 (<code>X<sub>3</sub></code>)</strong> | <code>α&#124;001⟩ + β&#124;110⟩</code> | `+1` (同) | <strong>−1 (異)</strong> | 對 `q3` 施作 <code>X<sub>3</sub></code> 還原！ |

<div class="callout">
<strong>注意奇蹟：</strong>在所有四種情況下，我們完全不知道 <code>α</code> 與 <code>β</code> 是多少，邏輯疊加態毫髮無傷，卻精準定位並修好了出錯的那一顆位元！
</div>

<!--
3-Qubit 位元翻轉碼假設單一週期內最多只發生 1 個位元翻轉（若同時錯 2 個會誤判）；它只能修正 X 錯誤，尚無法偵測 Z 相位翻轉錯誤。
-->

---

<!-- header: '4.4 量子錯誤更正（QEC）' -->

## 從相位翻轉碼到 Shor 9-Qubit 碼：同時防禦 X 與 Z 錯誤

- <strong>3-Qubit 相位翻轉碼（Phase-Flip Code）</strong>：
  - 因為 `HZH = X`，只要把邏輯基底改編碼到 X 基底：<code>|0<sub>L</sub>⟩ = |+++⟩</code>、<code>|1<sub>L</sub>⟩ = |−−−⟩</code>。
  - 此時任何 `Z` 相位翻轉都會把 `|+⟩ ⇄ |−⟩`，再透過測量 <code>X<sub>1</sub>X<sub>2</sub></code> 與 <code>X<sub>2</sub>X<sub>3</sub></code> 同位症候群即可精準修復！
- <strong>Shor 9-Qubit 碼（1995，史上第一個完整 QEC 碼）</strong>：
  - 將兩種碼<strong>巢狀串接（Concatenation）</strong>：先做 3-Qubit 相位編碼，再把每一顆各自做 3-Qubit 位元編碼（共 `3 × 3 = 9` 顆物理位元）：
    - <code>|0<sub>L</sub>⟩ = (1/2√2)(|000⟩ + |111⟩)<sup>⊗3</sup></code>
    - <code>|1<sub>L</sub>⟩ = (1/2√2)(|000⟩ − |111⟩)<sup>⊗3</sup></code>
  - <strong>突破性結果</strong>：因為任何單量子錯誤皆可分解為 `I, X, Z, Y(=iXZ)` 的線性組合，能同時修好 `X` 與 `Z`，就代表<strong>能修正任意單量子位元連續雜訊</strong>！

<!--
Shor 9-Qubit 碼（以及後續更緊湊的 Steane 7-Qubit 碼與 Laflamme 5-Qubit 碼）證明了容錯量子運算在物理上是可行的，徹底反駁了早期「量子電腦永遠會被類比雜訊淹沒」的悲觀論點。
-->

---

<!-- header: '4.4 量子錯誤更正（QEC）' -->

## 穩定子形式（Stabilizer Formalism）的統一視角

Daniel Gottesman 提出以群論統一描述幾乎所有現代量子糾錯碼（包含 Shor 碼、表面碼與 qLDPC）：

- <strong>什麼是穩定子（Stabilizer）<code>S<sub>i</sub></code>？</strong>
  - 一組互相交換（可同時測量）的 Pauli 張量積算子（如 <code>Z<sub>1</sub>Z<sub>2</sub></code>、<code>X<sub>1</sub>X<sub>2</sub>X<sub>3</sub>X<sub>4</sub></code>）。
  - 所有合法的編碼態 <code>|ψ<sub>L</sub>⟩</code> 都必須是它們的 `+1` 特徵態：<strong><code>S<sub>i</sub> |ψ<sub>L</sub>⟩ = +|ψ<sub>L</sub>⟩</code></strong>。
- <strong>偵錯原理（反交換觸發警報）</strong>：
  - 若發生某個 Pauli 錯誤 `E`，當 `E` 與某個穩定子 <code>S<sub>i</sub></code> <strong>反交換</strong>（<code>S<sub>i</sub> E = −E S<sub>i</sub></code>）時：
    - <code>S<sub>i</sub> (E|ψ<sub>L</sub>⟩) = −E S<sub>i</sub> |ψ<sub>L</sub>⟩ = −(E|ψ<sub>L</sub>⟩)</code> ➔ 該穩定子測量值瞬間從 `+1` 翻成 **`−1`（亮紅燈！）**。
- <strong>系統持續運作</strong>：在整場演算法執行期間，硬體以微秒為週期<strong>不斷反覆測量穩定子並即時解碼</strong>，把雜訊在累積成邏輯錯誤前持續清除！

<!--
穩定子架構將量子糾錯轉化為古典圖論與編碼理論問題（如最小權重完美匹配 MWPM 解碼演算法），讓軟硬體團隊可以分工優化量子晶片與古典高速解碼器。
-->

---

<!-- header: '4.5 表面碼與容錯路線圖' -->

## 表面碼（Surface Code）與容錯門檻定理

<div class="split55">
<div class="left">

<svg viewBox="0 0 380 240" width="100%">
  <rect x="8" y="8" width="364" height="224" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="190" y="30" text-anchor="middle" font-size="13" font-weight="800" fill="#0b3c5d">二維棋盤式表面碼（Surface Code）</text>
  <rect x="75" y="48" width="60" height="52" fill="#dbeafe" stroke="#93c5fd"/>
  <rect x="135" y="48" width="60" height="52" fill="#dcfce7" stroke="#86efac"/>
  <rect x="195" y="48" width="60" height="52" fill="#dbeafe" stroke="#93c5fd"/>
  <rect x="255" y="48" width="60" height="52" fill="#dcfce7" stroke="#86efac"/>
  <rect x="75" y="100" width="60" height="52" fill="#dcfce7" stroke="#86efac"/>
  <rect x="135" y="100" width="60" height="52" fill="#dbeafe" stroke="#93c5fd"/>
  <rect x="195" y="100" width="60" height="52" fill="#dcfce7" stroke="#86efac"/>
  <rect x="255" y="100" width="60" height="52" fill="#dbeafe" stroke="#93c5fd"/>
  <rect x="75" y="152" width="60" height="52" fill="#dbeafe" stroke="#93c5fd"/>
  <rect x="135" y="152" width="60" height="52" fill="#dcfce7" stroke="#86efac"/>
  <rect x="195" y="152" width="60" height="52" fill="#dbeafe" stroke="#93c5fd"/>
  <rect x="255" y="152" width="60" height="52" fill="#dcfce7" stroke="#86efac"/>
  <g fill="#0f172a">
    <circle cx="135" cy="100" r="6"/><circle cx="195" cy="100" r="6"/><circle cx="255" cy="100" r="6"/>
    <circle cx="135" cy="152" r="6"/><circle cx="195" cy="152" r="6"/><circle cx="255" cy="152" r="6"/>
  </g>
  <text x="105" y="79" text-anchor="middle" font-size="11" font-weight="800" fill="#1d4ed8">Z-Check</text>
  <text x="165" y="79" text-anchor="middle" font-size="11" font-weight="800" fill="#15803d">X-Check</text>
  <text x="190" y="222" text-anchor="middle" font-size="11.5" font-weight="700" fill="#334155">黑點＝資料位元 ｜ 藍綠格＝X/Z 穩定子檢查</text>
</svg>

</div>
<div class="right">

### 為什麼表面碼是超導陣營的首選？
- <strong>僅需二維近鄰連線</strong>：每個位元只需連 4 個鄰居，完美契合平面超導晶片製程。
- <strong>高容錯門檻（Threshold <code>p<sub>th</sub> ≈ 1%</code>）</strong>：
  - <strong>容錯門檻定理</strong>：只要物理錯誤率 <code>p < p<sub>th</sub></code>，加大碼距 `d`（耗用約 <code>2d<sup>2</sup> − 1</code> 顆物理位元）就能讓邏輯錯誤率<strong>指數下降</strong>：  
    <code>p<sub>L</sub> ∝ (p / p<sub>th</sub>)<sup>(d+1)/2</sup></code>
- <strong>代價</strong>：單 1 顆超可靠邏輯位元（<code>p<sub>L</sub> ≈ 10<sup>-12</sup></code>）往往需要數百至上千顆物理位元支撐！

</div>
</div>

<!--
若物理錯誤率高於門檻（Above Threshold），增加碼距反而引入更多雜訊源使邏輯錯誤率惡化；唯有突破門檻（Below Threshold），規模擴張才會真正轉化為可靠性提升。
-->

---

<!-- header: '4.5 表面碼與容錯路線圖' -->

## 從 NISQ 跨入早期容錯時代：2024–2026 全球突破

| 領先團隊 | 硬體平台 | 關鍵容錯里程碑 | 技術戰略亮點 |
| :--- | :--- | :--- | :--- |
| <strong>Google Quantum AI</strong> | 超導（Willow 105-Q） | 表面碼 `d=3 ➔ d=5 ➔ d=7` 邏輯錯誤率<strong>每次減半</strong>（Λ ≈ 2.14） | 首度在真實晶片達成 Below-Threshold 指數抑錯 |
| <strong>IBM Quantum</strong> | 超導（Heron / Starling） | 發表 <strong>Gross Code（qLDPC）</strong>，以 288 物理位元編碼 12 邏輯位元 | 目標將物理／邏輯開銷壓低 10 倍，2029 推 200 邏輯位元 |
| <strong>Quantinuum + Microsoft</strong> | 離子阱（H2） | 展示高保真邏輯位元糾纏，錯誤率較物理位元降低 800 倍 | 結合全連接離子阱與高階錯誤偵測／更正軟體層 |
| <strong>QuEra / Harvard</strong> | 中性原子 | 48 邏輯量子位元與可重排橫向容錯閘（Transversal Gates） | 善用光鑷動態搬運，天然契合長距 qLDPC 碼 |

<div class="callout">
<strong>時代分水嶺：</strong>過去十年競爭的是「誰的物理位元多」；2025 年起的真正戰場已經轉向「<strong>誰能做出最多、最可靠的邏輯量子位元（Logical Qubits）</strong>」！
</div>

<!--
qLDPC（Quantum Low-Density Parity-Check）碼透過引入少量非近鄰長程連線，能以遠低於傳統表面碼的物理位元數量編碼多個邏輯位元，成為近年容錯領域最火熱的架構突破。
-->

---

<!-- header: '4.6 常見疑問與易混淆觀念（Q&A）' -->

## 💡 易混淆觀念辨析（1/3）：物理位元 vs. 邏輯位元

<div class="callout">
<strong>Q1：新聞常報導「某公司發表 1,000 個量子位元晶片」，這代表明天 RSA 就要被破解了嗎？</strong><br>
<strong>A：完全不是！</strong>新聞標題說的幾乎都是未糾錯的<strong>物理量子位元（Physical Qubits）</strong>，就像有大量雜訊與壞軌的原始硬碟磁區。要運行 Shor 演算法這種深層電路，必須靠數百到數千個物理位元合體並持續糾錯，才能換出 <strong>1 個高可靠的邏輯量子位元（Logical Qubit）</strong>！
</div>

| 比較面向 | 物理量子位元（Physical Qubit） | 邏輯量子位元（Logical Qubit） |
| :--- | :--- | :--- |
| <strong>實體本質</strong> | 單一超導電路、離子或原子 | 由數十至上千個物理位元<strong>糾纏編碼＋即時糾錯</strong>構成 |
| <strong>典型錯誤率</strong> | <code>10<sup>-3</sup></code> 至 <code>10<sup>-2</sup></code>（算百步就崩潰） | 目標 <code>10<sup>-9</sup></code> 至 <code>10<sup>-12</sup></code>（可跑億級深層電路） |
| <strong>當前規模（2026）</strong> | 數百至逾千個 | 數十個早期容錯邏輯位元 |

<!--
看到量子新聞時養成第一個反射動作：問自己「這數字是物理位元還是邏輯位元？雙量子閘保真度有沒有過 99.5%？」就能瞬間看穿誇大宣傳。
-->

---

<!-- header: '4.6 常見疑問與易混淆觀念（Q&A）' -->

## ❓ 常見疑問 Q&A（2/3）：為何不能拷貝備份？症候群為何不破壞疊加？

<div class="callout">
<strong>Q2：在 3-Qubit 碼中，把 <code>α|0⟩ + β|1⟩</code> 變成 <code>α|000⟩ + β|111⟩</code>，這難道不算「複製了 3 份」嗎？</strong><br>
<strong>A：不算！這是一個關鍵差別！</strong><br>
真正的複製應該是 <code>(α|0⟩ + β|1⟩)<sup>⊗3</sup></code>（展開後會有 8 個項、包含 <code>|010⟩</code> 等混合項，違反不可複製定理）；而 <code>α|000⟩ + β|111⟩</code> 只是用兩個 <code>CNOT</code> 把原本的疊加態<strong>糾纏擴散到 3 顆位元的子空間</strong>，完全合法且遵守線性演化！
</div>

<div class="callout">
<strong>Q3：測量不是會導致量子態塌縮嗎？那症候群測量為何不會毀掉資料？</strong><br>
<strong>A：</strong>因為測量只會塌縮「<strong>你所詢問的那個資訊</strong>」！症候群 <code>Z<sub>1</sub>Z<sub>2</sub></code> 只問「q1 與 q2 是一樣還是不一樣？」——無論狀態是 <code>|000⟩</code> 還是 <code>|111⟩</code>，答案都是「一樣（+1）」！既然測量結果對 <code>|000⟩</code> 與 <code>|111⟩</code> 完全相同，就沒有洩漏任何關於 <code>α</code> 與 <code>β</code> 的資訊，疊加態得以完整保存！
</div>

<!--
「只測同位、不測單值」是量子錯誤更正最優雅的資訊論技巧，同時避開了不可複製定理與測量塌縮兩大難關。
-->

---

<!-- header: '4.6 常見疑問與易混淆觀念（Q&A）' -->

## ❓ 常見疑問 Q&A（3/3）：T<sub>1</sub> vs. T<sub>2</sub> 與低溫之謎

<div class="callout">
<strong>Q4：T<sub>1</sub> 與 T<sub>2</sub> 都是退相干時間，實務上要怎麼直覺區分兩者？</strong><br>
<strong>A：</strong>用「漏電」與「走音」來記：<br>
• <strong>T<sub>1</sub>（能量弛豫）＝ 漏電</strong>：原本充飽電的 <code>|1⟩</code> 能量漏光掉回 <code>|0⟩</code>（影響機率比重）。<br>
• <strong>T<sub>2</sub>（去相位）＝ 走音</strong>：電量還在，但 <code>|0⟩</code> 與 <code>|1⟩</code> 之間的波相位節拍亂掉了（破壞干涉）。因為「只要漏電就一定會走音」，所以物理上必然滿足 <code>T<sub>2</sub> ≤ 2T<sub>1</sub></code>！
</div>

<div class="callout">
<strong>Q5：為什麼超導量子電腦需要 15 mK 極低溫，而離子阱和光子不用？</strong><br>
<strong>A：</strong>超導位元使用微波頻率（~5 GHz），對應的能階間距極小，室溫熱光子就能輕易把它撞翻，必須降到 15 mK 讓熱能 <code>k<sub>B</sub>T ≪ hf</code>；相對地，離子阱與光子採用光學頻率（數百 THz），室溫熱雜訊根本不足以激發光學能階，因此只需真空或常溫即可！
</div>

<!--
能階頻率與熱能量 k_B T 的比值決定了不同物理平台對溫度的敏感程度，這是物理學決定工程外觀（是否需要大型製冷機）的絕佳範例。
-->

---

<!-- header: '4.7 觀念檢測與總結' -->

### 觀念檢測：量子錯誤更正與症候群測量 (CCQ 1)

<div class="ccq-box" data-answer="B" data-explain="量子錯誤更正透過輔助位元測量相鄰資料位元之間的同位（Parity / Syndrome），只得知「是否出錯」而不讀取資料位元本身狀態，因此不會導致邏輯疊加態塌縮。">

<strong>量子錯誤更正（QEC）如何在不違反不可複製定理、且不破壞邏輯疊加態的前提下偵測錯誤？</strong>

- <strong>A.</strong> 先將資料量子位元複製成三份相同副本，再直接測量三份副本取多數決作為正確值。
- <strong>B.</strong> 將邏輯態分散編碼至多個糾纏資料位元，並以輔助位元測量相鄰位元的同位症候群。
- <strong>C.</strong> 在每次量子閘執行完畢後，直接讀取並記錄每個物理位元的 0 或 1 數值存於記憶體。
- <strong>D.</strong> 透過將晶片加熱至室溫來消除所有相鄰量子位元間的電磁串擾與能量弛豫現象。

</div>

<!--
此題檢核是否真正理解「同位症候群測量」與古典「三副本多數決」的本質差異。
-->

---

<!-- header: '4.7 觀念檢測與總結' -->

### 觀念檢測：T<sub>1</sub> / T<sub>2</sub> 雜訊與硬體平台特性 (CCQ 2)

<div class="ccq-box" data-answer="C" data-explain="離子阱利用共享集體振動模態提供極高保真度與全連接（All-to-All）拓撲，但閘操作速度較慢；超導電路閘速極快（ns 級）但受限於極低溫與平面近鄰連線。">

<strong>比較超導電路（Superconducting）與離子阱（Trapped Ions）兩大硬體平台，下列敘述何者正確？</strong>

- <strong>A.</strong> 超導電路可在常溫大氣下穩定運行，而離子阱必須懸掛於 15 mK 稀釋製冷機中。
- <strong>B.</strong> 超導電路具備全連接（All-to-All）拓撲，完全不需要編譯器插入 SWAP 閘路由。
- <strong>C.</strong> 超導電路閘操作極快但僅近鄰連線；離子阱保真度極高且具全連接，但閘速較慢。
- <strong>D.</strong> 兩大平台的能量弛豫時間 T<sub>1</sub> 與去相位時間 T<sub>2</sub> 恆滿足物理關係 T<sub>2</sub> ≥ 2T<sub>1</sub>。

</div>

<!--
CCQ 2 同時檢核兩大主流硬體的取捨（速度 vs 連接度與保真度），以及 T2 ≤ 2T1 的物理不等式方向。
-->

---

<!-- header: '4.7 觀念檢測與總結' -->

### 觀念檢測：表面碼容錯門檻與邏輯位元 (CCQ 3)

<div class="ccq-box" data-answer="D" data-explain="根據容錯門檻定理，唯有當底層物理錯誤率低於門檻（Below Threshold，表面碼約 1%）時，增加碼距 d 才能讓邏輯錯誤率隨規模指數下降。">

<strong>Google Willow 等實驗強調突破表面碼「容錯門檻（Below Threshold）」的真正工程意義為何？</strong>

- <strong>A.</strong> 代表單一物理量子位元從此不再發生任何退相干，無需任何輔助位元與古典解碼器。
- <strong>B.</strong> 代表只要將物理位元總數擴增至 100 個以上，不論物理錯誤率多高都能自動完成糾錯。
- <strong>C.</strong> 代表表面碼已經能用 1 個物理位元同時編碼出 100 個互不干擾的高可靠邏輯位元。
- <strong>D.</strong> 代表物理錯誤率已低於臨界門檻，此時加大碼距可讓邏輯錯誤率隨規模指數級下降。

</div>

<!--
CCQ 3 強化容錯門檻定理（Threshold Theorem）的核心概念：門檻之上「越加越吵」，門檻之下「越加越準」。
-->

---

<!-- header: '4.7 觀念檢測與總結' -->

## 第四單元重點總結與即時填空複習

1. 當前具備數十至數千個有雜訊物理位元的過渡階段稱為 <span class="quiz-blank" data-answer="NISQ 時代"></span>，常以 Quantum Volume 與 CLOPS 衡量效能。
2. 量子態與環境作用喪失疊加與相位的現象稱為 <span class="quiz-blank" data-answer="退相干 (Decoherence)"></span>，包含能量弛豫 T<sub>1</sub> 與去相位 <span class="quiz-blank" data-answer="T2 (滿足 T2 ≤ 2T1)"></span>。
3. 透過多個物理位元糾纏編碼並持續執行 <span class="quiz-blank" data-answer="症候群測量 (Syndrome Measurement)"></span> 所保護的高可靠位元稱為邏輯位元。
4. 最具代表性的二維近鄰糾錯架構為 <span class="quiz-blank" data-answer="表面碼 (Surface Code)"></span>，物理錯誤率低於門檻時加大碼距可使邏輯錯誤率指數下降。

> ➡️ <strong>下一單元預告（Unit 05）</strong>：最後一單元將帶你看 <strong>VQE/QAOA 近期應用、Qiskit 2.x 實作、量子軟體工程（QSE）以及全球資安界正全力推動的 NIST 後量子密碼（PQC）遷移</strong>！

<!--
硬體與容錯是連接理論演算法與工程落地的橋樑；下一單元將聚焦應用、軟體開發與密碼防禦。
-->
