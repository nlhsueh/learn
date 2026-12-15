---
marp: true
theme: ase-theme
_class: lead
paginate: true
header: '資訊安全 | 第一單元：資安基石、CIA 三要素與威脅建模'
footer: '[nlh·learn](../../../index.html) · [🛡️ 資訊安全 (InfoSec)](../../index.html) <span class="footer-nav-group"><a class="footer-ch-nav" href="sec02_crypto.html" title="下一單元：Ch 02 現代密碼學與 PKI">›</a></span>'
---

# 🛡️ 資訊安全（Information Security）

### 第一單元：資安基石、CIA 三要素與 STRIDE 威脅建模

<strong>個人系統化學習教材（比照 SE 課程規格設計）</strong>  
逢甲大學 資訊工程學系 · nlh-learn

<!--
本單元建立資訊安全的第一性原理：從 CIA 三要素與 AAA 延伸屬性出發，釐清資產、弱點、威脅與風險的因果鏈，理解 CVE/CWE/CVSS 與 ATT&CK 攻擊視角，並掌握安全設計原則與 STRIDE 系統化威脅建模方法。
-->
---
<!-- _class: outline outline-slide -->

## 第一單元：學習藍圖與核心架構

<div class="outline-columns">
  <div>
    <h3>第一部分：核心安全目標、風險與攻擊視角</h3>
    <ul>
      <li><a href="#3"><b>1.1 CIA 三要素與實務取捨：</b></a> 機密性、完整性、可用性與業務張力。</li>
      <li><a href="#5"><b>1.2 AAA 與不可否認性：</b></a> 鑑別、授權、稽核與法律舉證基礎。</li>
      <li><a href="#6"><b>1.3 風險因果鏈與處置策略：</b></a> 資產、弱點、威脅、Risk 公式與四策略。</li>
      <li><a href="#8"><b>1.4 漏洞分級與攻擊框架：</b></a> CVE/CWE/CVSS、攻擊面、Kill Chain 與 ATT&amp;CK。</li>
    </ul>
  </div>
  <div>
    <h3>第二部分：安全設計、威脅建模與 Q&amp;A</h3>
    <ul>
      <li><a href="#11"><b>1.5 資安設計原則與縱深防禦：</b></a> 最小權限、預設安全與瑞士乳酪模型。</li>
      <li><a href="#13"><b>1.6 STRIDE 威脅建模實戰：</b></a> 六大威脅、DFD 信任邊界與四問框架。</li>
      <li><a href="#16"><b>1.7 常見疑問與易混淆觀念 Q&amp;A：</b></a> 風險三名詞、AuthN/AuthZ、機密性與隱私。</li>
      <li><a href="#19"><b>1.8 觀念檢測（3 CCQ）與填空複習：</b></a> 互動測驗與核心術語檢核。</li>
    </ul>
  </div>
</div>

<!--
安全不是系統上線後才外加的補丁，而是與效能、可靠性並列的第一級軟體品質屬性（Quality Attribute）。本單元先建立共通的安全詞彙、風險衡量語言與架構層威脅分析能力。
-->
---
<!-- header: '1.1 CIA 三要素與實務取捨' -->

## 資訊安全的三大基石：CIA Triad

| 安全屬性 | 核心定義 | 典型遭破壞情境 | 主要防護手段 |
| :--- | :--- | :--- | :--- |
| **機密性**（Confidentiality） | 確保資訊僅供經授權的主體存取 | 資料庫外洩、未加密流量被竊聽、權限設定錯誤 | 加密（AES / TLS）、存取控制（RBAC）、資料遮罩 |
| **完整性**（Integrity） | 確保資訊在儲存、傳輸與處理中未被未授權竄改 | 中間人竄改封包、帳務金額被修改、惡意替換安裝檔 | 雜湊（SHA-256）、數位簽章、HMAC、不可變日誌 |
| **可用性**（Availability） | 確保授權使用者在需要時能穩定存取系統與資料 | 勒索軟體加密主機、大規模 DDoS 癱瘓、單點硬體故障 | 異地備份容錯、負載平衡、DDoS 清洗、自動擴展 |

<div class="callout">
<strong>架構師視角：</strong>每一項系統需求都應明確標註 CIA 優先順序——例如金融帳務首重<strong>完整性</strong>、醫療病歷與國防機密首重<strong>機密性</strong>、急診掛號與電商結帳首重<strong>可用性</strong>。
</div>

<!--
CIA 三要素是評估任何資安事件影響範圍的最小完備座標系。實務上單一攻擊往往同時衝擊多項屬性，例如勒索軟體先竊取資料（破壞機密性）再加密磁碟（破壞可用性）。
-->
---
<!-- header: '1.1 CIA 三要素與實務取捨' -->

## 真實世界的張力：CIA 之間的權衡（Trade-offs）

安全性無法無代價地同時拉滿，架構設計必須在 **CIA、效能與使用體驗** 之間取得平衡：

- **機密性 vs. 可用性**：
  - 過度嚴格的帳號鎖定策略（例如輸錯 2 次密碼即鎖帳 24 小時）雖能防暴力破解，卻易被攻擊者濫用來刻意癱瘓合法用戶登入（帳號阻斷服務）。
  - 過多層的驗證與靜態加密加解密會增加延遲，影響高併發交易吞吐量。
- **完整性 vs. 效能／彈性**：
  - 每一筆資料寫入皆強制數位簽章與多節點共識驗證，雖具極高防竄改能力，卻大幅提高系統延遲與維運成本。
- **可用性 vs. 機密性**：
  - 為了災難復原而在多地建立大量副本與快取，會同步擴大機密資料外洩的潛在暴露面。

<div class="callout">
<strong>決策準則：</strong>以業務風險為依歸，對「核心高價值資產」施加最高強度防護，而非對所有非敏感靜態頁面套用相同的高摩擦控制。
</div>

<!--
資安工程的本質是風險最佳化（Risk Optimization）而非絕對安全。忽略可用性與體驗的安全措施，往往會迫使員工繞過規範（Shadow IT），反而製造更大的安全漏洞。
-->
---
<!-- header: '1.2 AAA 與不可否認性' -->

## 延伸安全屬性：AAA 框架與不可否認性

除了 CIA 三要素，現代企業身分與稽核體系高度依賴 **AAA** 與 **不可否認性**：

| 屬性 | 英文名稱 | 核心問題 | 典型實作技術 |
| :--- | :--- | :--- | :--- |
| **鑑別／認證** | Authentication (AuthN) | 「你是誰？」驗證主體宣稱的身分 | 密碼、FIDO2 / Passkey、X.509 憑證、生物辨識 |
| **授權** | Authorization (AuthZ) | 「你能做什麼？」決定主體的存取權限 | RBAC（角色存取控制）、ABAC（屬性存取控制）、OAuth Scopes |
| **稽核／記帳** | Accounting / Auditing | 「你做了什麼？」記錄操作軌跡供追蹤 | 集中式日誌（SIEM）、CloudTrail、不可竄改稽核軌跡 |
| **不可否認性** | Non-repudiation | 「你能否抵賴？」確保行為者無法事後否認 | 非對稱私鑰數位簽章、受信任時間戳記（TSA） |

<div class="callout">
<strong>關鍵區分：</strong>認證通過（系統知道你是張三）<strong>不代表</strong>你被授權（張三未必能刪除他人訂單）；兩者必須各自獨立且在後端嚴格驗證。
</div>

<!--
在金融交易、電子合約與醫療醫囑系統中，不可否認性具有法律舉證效力，必須仰賴僅行為者本人持有的私鑰進行數位簽章，單純的資料庫操作紀錄容易遭內部高權限管理員竄改。
-->
---
<!-- header: '1.3 風險因果鏈與處置策略' -->

## 資產、弱點、威脅與風險的因果鏈

資安風險管理建立在一條嚴謹的因果鏈上，四個名詞各自對應不同維度：

- **資產（Asset）**：對組織具價值的保護標的（客戶個資、原始碼、簽章私鑰、關鍵服務、商譽）。
- **弱點（Vulnerability）**：系統設計、實作、組態或人員流程中的缺陷（如未修補的 CVE、弱密碼、未加密備份）。
- **威脅（Threat）**：可能利用弱點對資產造成損害的潛在來源或事件（勒索集團、惡意內部人、天災斷電）。
- **風險（Risk）**：威脅成功利用弱點造成業務衝擊的綜合度量：
  - **Risk = 發生機率（Likelihood） × 衝擊程度（Impact）**
- **固有風險 vs. 殘餘風險**：
  - **固有風險（Inherent Risk）**：尚未部署任何安全控制前的原始風險。
  - **殘餘風險（Residual Risk）**：導入控制措施後仍然留存的風險，須低於組織的**風險胃納（Risk Appetite）**。

<!--
若系統存在某個弱點，但該主機完全斷網且無任何威脅能觸及，則發生機率趨近於零、風險極低；反之，即使弱點本身技術門檻不低，若暴露在公網且保護核心金流，風險便極高。
-->
---
<!-- header: '1.3 風險因果鏈與處置策略' -->

## 風險處置四大策略（Risk Treatment）

識別出高風險項目後，管理層並非只有「花錢修補」一條路，而是依成本效益選擇四種策略之一：

| 處置策略 | 核心做法 | 實務案例 | 適用情境 |
| :--- | :--- | :--- | :--- |
| **規避（Avoid）** | 停止產生風險的業務或移除功能 | 不自行儲存信用卡號，全面改用第三方支付代收 | 風險過高且非核心業務，防護成本大於收益 |
| **緩解（Mitigate）** | 部署技術或管理控制以降低機率或衝擊 | 修補漏洞、導入 MFA、加密資料庫、加裝 WAF | 大多數核心系統的標準處理方式 |
| **轉移（Transfer）** | 將部分財務或維運衝擊轉嫁給第三方 | 投保資安險（Cyber Insurance）、委託專業 SOC 託管 | 發生機率低但單次衝擊極大之災難性事件 |
| **接受（Accept）** | 經正式評估與簽核後承擔殘餘風險 | 接受舊版非關鍵內網報表系統的輕微低風險弱點 | 防護成本遠高於資產本身價值，須由管理層背書 |

<div class="callout">
<strong>治理重點：</strong>「風險轉移」轉移的是<strong>財務損失</strong>，組織對客戶的商譽損害與法律合規責任仍無法完全外包；「風險接受」必須有書面核准與定期複審期限。
</div>

<!--
將信用卡資料處理委外給通過 PCI-DSS 認證的金流商，是軟體工程中最經典的「風險規避」案例：只要自家伺服器完全不經手卡號，就能將合規範圍與外洩風險大幅縮減。
-->
---
<!-- header: '1.4 漏洞分級與攻擊框架' -->

## 漏洞標準語言：CVE vs. CWE 與 CVSS 評分

全球資安團隊依靠三套國際標準來精確溝通弱點與排定修補優先序：

- **CVE（Common Vulnerabilities and Exposures）**：
  - 針對**特定產品、特定版本**的「具體漏洞事件」編號，例如 Log4Shell 為 `CVE-2021-44228`。
- **CWE（Common Weakness Enumeration）**：
  - 針對「抽象弱點類型／成因」的分類字典，例如 `CWE-89`（SQL 注入）、`CWE-79`（XSS）。
  - 關係記憶：**CWE 是病名（病因分類），CVE 是某病人的確診病例編號**。
- **CVSS（Common Vulnerability Scoring System, 0.0 – 10.0）**：
  - 量化漏洞嚴重等級：低（0.1–3.9）、中（4.0–6.9）、高（7.0–8.9）、嚴重（9.0–10.0）。
  - 考量指標包含**攻擊途徑（網路／本地）**、**是否需權限或使用者互動**，以及對 **C / I / A** 的衝擊。

<div class="callout">
<strong>實務提醒：</strong>修補排程不能只看 CVSS 基礎分數！須結合 <strong>EPSS（被利用機率預測）</strong> 與 <strong>CISA KEV（已知遭野外利用清單）</strong>，優先修補已出現公開攻擊程式的公網暴露元件。
</div>

<!--
CVSS v4.0 進一步強化了環境指標（Environmental Metrics）與威脅情資（Threat Metrics）的權重，強調同樣一個 9.8 分漏洞，位在對外 API 閘道與位在斷網測試機的真實風險截然不同。
-->
---
<!-- header: '1.4 漏洞分級與攻擊框架' -->

## 攻擊面（Attack Surface）與網路殺傷鏈（Cyber Kill Chain）

- **攻擊面（Attack Surface）**：系統暴露給未受信任主體互動的所有入口總和：
  - 網路層（開放 Port、未關閉的除錯端點）、應用層（API、檔案上傳、第三方套件）、人員層（客服與員工釣魚入口）。
  - **最小化攻擊面**（關閉非必要服務、移除無用相依套件）是最具成本效益的防禦手段。
- **Lockheed Martin 網路殺傷鏈（Cyber Kill Chain）七階段**：
  1. **偵察（Reconnaissance）** ➔ 2. **武器化（Weaponization）** ➔ 3. **遞送（Delivery）** ➔ 4. **利用（Exploitation）** ➔ 5. **安裝（Installation）** ➔ 6. **命令與控制（C2）** ➔ 7. **達成目標（Actions on Objectives）**。

<div class="callout">
<strong>防禦者的不對稱優勢：</strong>攻擊者必須讓殺傷鏈的<strong>每一個環節都成功</strong>才能得手；防禦者只要在任意一個階段偵測並斬斷鏈結，就能阻止最終損害！
</div>

<!--
殺傷鏈模型幫助藍隊跳脫「只防入口」的盲點：即使員工不小心點了釣魚信（第 3 階段失守），只要端點偵測攔截惡意程式安裝（第 5 階段）或防火牆阻斷外連 C2（第 6 階段），仍能成功止損。
-->
---
<!-- header: '1.4 漏洞分級與攻擊框架' -->

## 現代攻防共通語言：MITRE ATT&CK 框架

相較於線性的殺傷鏈，**MITRE ATT&CK** 以真實世界駭客組織的行為為基礎，建立「戰術（Tactics）× 技術（Techniques）」矩陣：

| 常見戰術階段（Why） | 典型攻擊技術（How） | 防禦與偵測重點 |
| :--- | :--- | :--- |
| **初始存取（Initial Access）** | 魚叉式釣魚（T1566）、利用對外應用漏洞（T1190） | 抗釣魚 MFA、定期漏洞修補、郵件沙盒 |
| **權限提升（Privilege Escalation）** | 濫用 Sudo / Token 竊取、核心漏洞提權 | 最小權限原則、端點偵測回應（EDR） |
| **憑證存取（Credential Access）** | 傾印記憶體密碼（LSASS）、暴力破解 | 禁用明文快取、Credential Guard、異常登入告警 |
| **橫向移動（Lateral Movement）** | 透過 SMB / RDP / SSH 跳板擴散至其他主機 | 網路微分段、禁用共用本地管理員密碼 |
| **資料外洩（Exfiltration）** | 透過加密通道或雲端硬碟暗中傳送機密檔案 | 出口流量監控（DLP）、異常大流量偵測 |

<!--
紅隊演練（Red Teaming）與藍隊偵測規則（如 Sigma 規則）皆以 ATT&CK 編號作為共通語言，讓組織能系統化盤點：「面對這 14 項戰術，我們目前的偵測涵蓋率有哪些盲區？」
-->
---
<!-- header: '1.5 資安設計原則與縱深防禦' -->

## 資安設計基本原則（Saltzer & Schroeder 經典準則）

1975 年 Saltzer 與 Schroeder 提出的資安設計原則至今仍是系統架構的黃金標準：

- **最小權限原則（Least Privilege）**：每個帳號、微服務或容器只擁有完成任務所需的**最低權限**，將單點淪陷的爆炸半徑（Blast Radius）降至最小。
- **預設安全（Fail-Safe Defaults）**：權限判定預設為**拒絕（Deny by Default）**，採白名單明確放行；當驗證服務發生異常時，必須失敗於關閉（Fail-Closed）而非放行。
- **職責分離（Separation of Duties）**：高風險操作必須由兩人以上分權完成（例如開發者寫程式、另一位同事 Code Review、CI/CD 自動部署），防範單一內部人舞弊或誤操作。
- **機制精簡（Economy of Mechanism）**：安全機制越簡單、程式碼越精煉，越容易審查與驗證，隱藏未知漏洞的機率也越低。
- **開放設計（Open Design）**：安全不應依賴演算法或架構的秘密（呼應密碼學柯克霍夫原則）。

<!--
「預設拒絕」在實務上極易被疏忽：例如撰寫授權函式時，若在 try-catch 捕捉到資料庫連線逾時例外後回傳 true 或略過檢查，就會造成嚴重的 Fail-Open 授權繞過漏洞。
-->
---
<!-- header: '1.5 資安設計原則與縱深防禦' -->

## 縱深防禦（Defense in Depth）與瑞士乳酪模型

<div class="split">
  <div>
    <ul>
      <li><strong>不依賴單一銀彈</strong>：任何單一防線（無論防火牆或密碼檢查）都可能存在零日漏洞或人為設定疏失。</li>
      <li><strong>多層異質控制</strong>：由外而內串聯網路、主機、身分、應用與資料層的獨立防護與偵測機制。</li>
      <li><strong>瑞士乳酪效應</strong>：每層防線各有盲點（孔洞），但多層疊加後，攻擊者要同時穿透所有孔洞的機率會呈指數下降，並大幅增加被偵測的機會。</li>
    </ul>
  </div>
  <div style="text-align:center;">
    <svg viewBox="0 0 380 270" width="360" height="255" xmlns="http://www.w3.org/2000/svg" style="background:#f8fafc;border-radius:12px;border:1px solid #cbd5e1;">
      <rect x="18" y="14" width="344" height="242" rx="18" fill="#dbeafe" stroke="#2563eb" stroke-width="2"/>
      <text x="190" y="36" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">網路與邊界層（NGFW / WAF / DDoS）</text>
      <rect x="46" y="48" width="288" height="192" rx="16" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>
      <text x="190" y="70" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">主機與端點層（EDR / 修補管理 / 最小權限）</text>
      <rect x="74" y="84" width="232" height="140" rx="14" fill="#93c5fd" stroke="#1e40af" stroke-width="2"/>
      <text x="190" y="106" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">應用與身分層（MFA / 參數化查詢 / RBAC）</text>
      <rect x="108" y="122" width="164" height="84" rx="12" fill="#1e3a8a" stroke="#0f172a" stroke-width="2"/>
      <text x="190" y="157" text-anchor="middle" font-size="14" font-weight="800" fill="#ffffff">核心資料資產</text>
      <text x="190" y="179" text-anchor="middle" font-size="12" fill="#bae6fd">靜態加密 · 不可變備份</text>
    </svg>
  </div>
</div>

<!--
有效的縱深防禦強調「控制機制的多樣性」與「預防搭配偵測」：例如資料庫即使外圍有 WAF 保護，程式層仍須採參數化查詢，且資料庫帳密採最小權限、資料欄位加密，同時監控異常大量查詢告警。
-->
---
<!-- header: '1.6 STRIDE 威脅建模實戰' -->

## 在寫程式前找出弱點：Microsoft STRIDE 威脅建模

針對資料流圖（DFD）中的每個元件與信任邊界（Trust Boundary），逐一檢視六類威脅：

| 代號 | 威脅類別 | 破壞的安全屬性 | 具體攻擊範例 | 常見緩解對策 |
| :--- | :--- | :--- | :--- | :--- |
| **S** | **Spoofing（偽冒）** | 鑑別性 | 竊取 Session Cookie 冒充管理員 | MFA、強驗證、短期 Token |
| **T** | **Tampering（竄改）** | 完整性 | 修改 HTTP 請求中的商品價格欄位 | 數位簽章、伺服器端重新驗算 |
| **R** | **Repudiation（否認）** | 不可否認性 | 使用者否認曾執行大額轉帳 | 不可竄改稽核日誌、數位簽章 |
| **I** | **Information Disclosure（資訊洩漏）** | 機密性 | 錯誤訊息暴露資料庫結構與堆疊 | 加密傳輸、關閉除錯細節輸出 |
| **D** | **Denial of Service（阻斷服務）** | 可用性 | 惡意送出超大請求耗盡 CPU / 記憶體 | 速率限制（Rate Limiting）、快取 |
| **E** | **Elevation of Privilege（權限提升）** | 授權 | 一般會員透過修改 ID 存取後台管理 | 嚴格伺服器端權限檢查（RBAC） |

<!--
威脅建模（Threat Modeling）是安全軟體開發生命週期（SSDLC）中最具投資報酬率的活動之一：在架構設計階段修復設計缺陷的成本，往往不到系統上線後遭入侵才緊急修補的十分之一。
-->
---
<!-- header: '1.6 STRIDE 威脅建模實戰' -->

## DFD 資料流圖與信任邊界（Trust Boundary）演練

<div style="text-align:center;margin:0.25rem 0 0.65rem 0;">
  <svg viewBox="0 0 820 220" width="790" height="212" xmlns="http://www.w3.org/2000/svg" style="background:#f8fafc;border-radius:12px;border:1px solid #cbd5e1;">
    <defs>
      <marker id="arr-dfd" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e3a8a"/>
      </marker>
    </defs>
    <!-- External Entity -->
    <rect x="24" y="72" width="128" height="64" rx="8" fill="#ffffff" stroke="#475569" stroke-width="2"/>
    <text x="88" y="100" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">外部使用者</text>
    <text x="88" y="120" text-anchor="middle" font-size="11" fill="#64748b">瀏覽器 / App</text>
    <!-- Trust Boundary 1 -->
    <line x1="196" y1="18" x2="196" y2="202" stroke="#dc2626" stroke-width="2.5" stroke-dasharray="7,5"/>
    <text x="196" y="34" text-anchor="middle" font-size="11" font-weight="800" fill="#dc2626">信任邊界 1（公網）</text>
    <!-- Arrow 1 -->
    <line x1="152" y1="104" x2="246" y2="104" stroke="#1e3a8a" stroke-width="2.2" marker-end="url(#arr-dfd)"/>
    <text x="199" y="94" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8">HTTPS + JWT</text>
    <!-- Process 1 -->
    <circle cx="310" cy="104" r="56" fill="#dbeafe" stroke="#2563eb" stroke-width="2"/>
    <text x="310" y="99" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">API 閘道</text>
    <text x="310" y="118" text-anchor="middle" font-size="11" fill="#1d4ed8">驗簽與限流</text>
    <!-- Arrow 2 -->
    <line x1="366" y1="104" x2="442" y2="104" stroke="#1e3a8a" stroke-width="2.2" marker-end="url(#arr-dfd)"/>
    <text x="404" y="94" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8">mTLS</text>
    <!-- Process 2 -->
    <circle cx="502" cy="104" r="56" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
    <text x="502" y="99" text-anchor="middle" font-size="13" font-weight="800" fill="#0c4a6e">訂單服務</text>
    <text x="502" y="118" text-anchor="middle" font-size="11" fill="#0369a1">權限與驗算</text>
    <!-- Trust Boundary 2 -->
    <line x1="598" y1="18" x2="598" y2="202" stroke="#d97706" stroke-width="2.5" stroke-dasharray="7,5"/>
    <text x="598" y="34" text-anchor="middle" font-size="11" font-weight="800" fill="#b45309">信任邊界 2（資料層）</text>
    <!-- Arrow 3 -->
    <line x1="558" y1="104" x2="646" y2="104" stroke="#1e3a8a" stroke-width="2.2" marker-end="url(#arr-dfd)"/>
    <text x="602" y="94" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8">參數化 SQL</text>
    <!-- Data Store -->
    <line x1="652" y1="74" x2="796" y2="74" stroke="#0f766e" stroke-width="2.5"/>
    <line x1="652" y1="134" x2="796" y2="134" stroke="#0f766e" stroke-width="2.5"/>
    <rect x="652" y="76" width="144" height="56" fill="#f0fdfa"/>
    <text x="724" y="101" text-anchor="middle" font-size="13" font-weight="800" fill="#115e59">訂單資料庫</text>
    <text x="724" y="120" text-anchor="middle" font-size="11" fill="#0f766e">靜態加密 + 稽核</text>
    <!-- Bottom caption -->
    <text x="410" y="196" text-anchor="middle" font-size="12" font-weight="700" fill="#334155">凡資料流「跨越紅色／橘色虛線（信任邊界）」之處，即為 STRIDE 威脅審查的重中之重！</text>
  </svg>
</div>

- **四種 DFD 基本元素**：外部實體（矩形）、處理程序（圓形）、資料流（箭頭）、資料儲存（雙橫線）。
- **實戰心法**：優先盤點所有**跨越信任邊界**的資料流——例如使用者輸入跨入 API 閘道（防 S / T / D / E）、訂單服務存取資料庫（防 T / I / R）。

<!--
信任邊界代表系統中「特權等級改變」的介面。只要跨過信任邊界，接收端就必須假設傳入的資料可能已被竄改或偽造，並重新執行驗證、授權與輸入檢核。
-->
---
<!-- header: '1.6 STRIDE 威脅建模實戰' -->

## 威脅建模的四個核心問題（Shostack Framework）

微軟資安專家 Adam Shostack 將威脅建模濃縮為團隊每次設計評審都能套用的四個問題：

1. **我們正在建構什麼？（What are we working on?）**
   - 繪製系統架構圖與 DFD，標出核心資產、外部依賴與所有信任邊界。
2. **可能會出什麼錯？（What can go wrong?）**
   - 沿著信任邊界系統化套用 **STRIDE** 檢核表，列出具體的濫用情境（Abuse Cases）。
3. **我們要如何因應？（What are we going to do about it?）**
   - 為每項高風險威脅指派具體緩解設計（加密、授權檢查、限流）並寫入開發工單（User Story / Ticket）。
4. **我們做得夠好嗎？（Did we do a good enough job?）**
   - 上線前透過安全測試與滲透檢核驗證緩解措施確實生效，並在架構變更時持續迭代更新模型。

<!--
威脅建模不需等到整份百頁規格書寫完才做；現代敏捷團隊常在每個 Sprint 規劃新功能時，花 30 分鐘白板畫出資料流與信任邊界，即可提前攔截絕大多數架構級漏洞。
-->
---
<!-- header: '1.7 常見疑問與易混淆觀念 Q&A' -->

## 常見疑問與易混淆觀念 Q&A（一）：威脅、弱點與風險

<div style="background:#ffffff;border:1.5px solid #cbd5e1;border-left:5px solid #0f766e;border-radius:10px;padding:12px 16px;margin-bottom:12px;">
  <div style="font-weight:800;color:#0f766e;margin-bottom:4px;">Q1：「威脅（Threat）」、「弱點（Vulnerability）」與「風險（Risk）」常混為一談，怎麼一句話分清楚？</div>
  <div style="font-size:0.9em;color:#1e293b;"><strong>答：</strong>用房屋防盜來比喻最直覺——<strong>家裡現金</strong>是「資產」，<strong>一樓窗戶沒上鎖</strong>是「弱點」，<strong>巷口徘徊的小偷</strong>是「威脅」，而「<strong>小偷從沒鎖的窗戶爬進來偷走現金的可能性與損失</strong>」才是「風險」。三者缺一不可，風險才會成立。</div>
</div>

<div style="background:#ffffff;border:1.5px solid #cbd5e1;border-left:5px solid #0284c7;border-radius:10px;padding:12px 16px;">
  <div style="font-weight:800;color:#0369a1;margin-bottom:4px;">Q2：只要把所有弱點都修完，風險就能降到 0 嗎？</div>
  <div style="font-size:0.9em;color:#1e293b;"><strong>答：</strong>不可能達到絕對的「零風險」。軟體必然存在尚未被發現的零日漏洞（Zero-day），且人為失誤與天災無法完全消除；資安管理的真實目標是把<strong>殘餘風險</strong>壓低到組織可承受的範圍，並做好偵測與復原準備。</div>
</div>

<!--
清楚區分威脅、弱點與風險有助於向非技術主管簡報：高層關心的不是「Apache 套件有個 CWE-502」，而是「該弱點可能導致外洩 50 萬筆客戶資料的業務風險與修補預算」。
-->
---
<!-- header: '1.7 常見疑問與易混淆觀念 Q&A' -->

## 常見疑問與易混淆觀念 Q&A（二）：AuthN、AuthZ 與不可否認性

<div style="background:#ffffff;border:1.5px solid #cbd5e1;border-left:5px solid #0f766e;border-radius:10px;padding:10px 16px;margin-bottom:10px;">
  <div style="font-weight:800;color:#0f766e;margin-bottom:4px;">Q3：認證（Authentication）和授權（Authorization）差別在哪？常聽到的 401 和 403 錯誤怎麼對應？</div>
  <div style="font-size:0.88em;color:#1e293b;"><strong>答：</strong><strong>認證（AuthN）</strong>確認「你是誰」（驗護照），失敗通常回傳 HTTP <code>401 Unauthorized</code>（未登入或憑證無效）；<strong>授權（AuthZ）</strong>確認「你能進哪個區域」（驗登機證艙等），已登入但權限不足則回傳 HTTP <code>403 Forbidden</code>。</div>
</div>

<div style="background:#ffffff;border:1.5px solid #cbd5e1;border-left:5px solid #d97706;border-radius:10px;padding:10px 16px;">
  <div style="font-weight:800;color:#b45309;margin-bottom:4px;">Q4：系統有記錄登入 Log，這樣就具備「不可否認性（Non-repudiation）」了嗎？</div>
  <div style="font-size:0.88em;color:#1e293b;"><strong>答：</strong>未必！若只是一般文字檔或可被 DBA 修改的資料表，事後當事人可主張「是系統管理員竄改紀錄」或「帳號密碼被共用」。嚴格的不可否認性必須搭配<strong>僅本人持有的私鑰數位簽章</strong>與<strong>防竄改稽核軌跡（WORM / 雜湊鏈）</strong>。</div>
</div>

<!--
HTTP 規範中 401 雖然字面寫作 Unauthorized，但在語意上其實對應的是 Unauthenticated（未通過身分認證），這是開發 Web API 時極容易混淆的歷史遺留命名。
-->
---
<!-- header: '1.7 常見疑問與易混淆觀念 Q&A' -->

## 常見疑問與易混淆觀念 Q&A（三）：機密性 vs. 隱私權與迷思破解

| 比較維度 | 機密性（Confidentiality） | 隱私權（Privacy） |
| :--- | :--- | :--- |
| **關注焦點** | 保護**所有機密資訊**（含商業機密、金鑰、個資）免於未授權存取 | 聚焦<strong>個人識別資訊（PII）</strong>的蒐集、使用、告知同意與刪除權 |
| **合法使用者濫用** | 授權員工合法查閱客戶個資 ➔ **未違反**機密性 | 員工將合法取得之個資挪作未經同意的行銷 ➔ **嚴重違反**隱私權 |
| **主要落實機制** | 加密、存取控制、網路隔離 | 最小化蒐集、去識別化、使用者同意管理、GDPR 合規 |

<div class="callout">
<strong>迷思破解：「我們只是小公司／內部系統，駭客不會盯上我們！」</strong><br>
現代攻擊高度自動化——掃描機器人每天 24 小時無差別掃描整個 IPv4 網段尋找已知 CVE 與弱密碼；且小公司常被當作入侵大企業供應鏈的跳板，<strong>沒有系統小到可以忽視基本資安</strong>。
</div>

<!--
機密性是實現隱私保護的必要技術條件，但不是充分條件：即使資料庫全程加密且無人駭入，若企業未經當事人同意就販售其消費紀錄，依然構成重大隱私侵權。
-->
---
<!-- header: '1.8 觀念檢測與填空複習' -->

### 觀念檢測：CIA 三要素實務判讀 (CCQ 1)

<div class="ccq-box" data-answer="B" data-explain="攻擊者未經授權修改了軟體更新檔的內容，導致使用者下載到被植入惡意程式碼的檔案，這直接破壞了資料的「完整性（Integrity）」。">

**某開源軟體的下載伺服器遭入侵，攻擊者暗中替換了官方安裝檔並植入後門，導致用戶下載後仍能正常安裝但暗中受害。這起事件最直接破壞了 CIA 中的哪一項屬性？**

- **A.** 機密性（Confidentiality），因為開源軟體的原始碼被公開在網際網路上供人下載。
- **B.** 完整性（Integrity），因為官方釋出的安裝檔內容在未授權情況下遭到惡意竄改。
- **C.** 可用性（Availability），因為所有使用者都無法再連上下載伺服器取得任何檔案。
- **D.** 不可否認性（Non-repudiation），因為使用者事後無法證明自己曾經下載過這份軟體。

</div>

<!--
這也是典型的軟體供應鏈攻擊（Supply Chain Attack）情境，因此現代軟體發行皆會搭配 SHA-256 校驗碼與數位簽章（如 Sigstore / GPG）來確保完整性。
-->
---
<!-- header: '1.8 觀念檢測與填空複習' -->

### 觀念檢測：風險處置策略判斷 (CCQ 2)

<div class="ccq-box" data-answer="A" data-explain="主動決定完全不在自家系統儲存與經手信用卡號，從源頭消除了該項資料外洩的風險來源，這屬於「風險規避（Risk Avoidance）」。">

**某新創電商評估後認為自行儲存顧客信用卡號的合規與外洩風險過高，因此決定系統完全不接收也不存放卡號，改由第三方金流頁面直接完成扣款。這屬於哪一種風險處置策略？**

- **A.** 風險規避（Avoid），因為組織主動移除會產生該項高風險的資料處理流程。
- **B.** 風險接受（Accept），因為組織決定不採取任何技術變更並自行承擔潛在損失。
- **C.** 風險緩解（Mitigate），因為組織在自家資料庫加裝了更高強度的硬體加密卡。
- **D.** 風險監控（Monitor），因為組織僅透過日誌記錄刷卡行為但未改變原有架構。

</div>

<!--
風險規避與風險轉移常被混淆：若自家系統仍收卡號但買資安險賠償外洩罰款，屬於風險轉移；完全不經手、消除風險源頭本身，才屬於風險規避。
-->
---
<!-- header: '1.8 觀念檢測與填空複習' -->

### 觀念檢測：STRIDE 威脅分類實戰 (CCQ 3)

<div class="ccq-box" data-answer="D" data-explain="一般使用者透過變更 API 參數取得管理員專屬操作權限，屬於授權機制失效所導致的「權限提升（Elevation of Privilege, E）」。">

**某購物網站的後台 API 僅在前端隱藏按鈕，卻未在伺服器端驗證呼叫者角色，導致一般會員直接呼叫刪除商品 API 成功。在 STRIDE 框架中這最精確歸類為哪一種威脅？**

- **A.** 否認（Repudiation），因為伺服器沒有記錄一般會員刪除商品的操作時間。
- **B.** 阻斷服務（Denial of Service），因為商品被刪除後首頁載入速度明顯變慢。
- **C.** 偽冒（Spoofing），因為該名會員在網路層偽造了另一個網段的來源 IP 位址。
- **D.** 權限提升（Elevation of Privilege），因為低權限主體成功執行了高權限操作。

</div>

<!--
在實務中，前端介面隱藏按鈕從來不是安全控制（Security Control），所有授權驗證皆必須在後端伺服器跨越信任邊界時強制執行。
-->
---
<!-- header: '1.8 觀念檢測與填空複習' -->

## 第一單元：核心名詞填空複習與單元銜接

- **互動填空複習**（點擊藍色底線揭曉答案）：
  1. 系統暴露給外部互動的所有入口總和稱為 <span class="quiz-blank" data-answer="攻擊面（Attack Surface）">點擊顯示答案</span>。
  2. 不依賴單一防線、而是層層堆疊獨立防護機制的設計哲學稱為 <span class="quiz-blank" data-answer="縱深防禦（Defense in Depth）">點擊顯示答案</span>。
  3. 針對特定產品版本的具體漏洞編號是 CVE，而抽象弱點類型的分類字典則是 <span class="quiz-blank" data-answer="CWE（Common Weakness Enumeration）">點擊顯示答案</span>。
  4. 權限檢查失敗或系統異常時預設拒絕存取的設計原則稱為 <span class="quiz-blank" data-answer="預設安全（Fail-Safe Defaults）">點擊顯示答案</span>。

<div class="callout">
<strong>下一單元預告（Ch 02 現代密碼學與 PKI）：</strong>掌握了 CIA 與 STRIDE 後，我們將深入支撐機密性、完整性與不可否認性的數學引擎——對稱／非對稱加密、雜湊、數位簽章、TLS 1.3 與後量子密碼（PQC）。
</div>

<!--
第一單元建立的是「設計與風險思維」，後續四個單元的每項技術防禦（密碼學、Web 安全、零信任、AI 防護）都能直接映射回 CIA、最小權限、縱深防禦與 STRIDE 框架。
-->
