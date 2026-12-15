---
marp: true
theme: ase-theme
_class: lead
paginate: true
header: '資訊安全 | 第四單元：網路安全、零信任架構與雲端防禦'
footer: '[nlh·learn](../../../index.html) · [🛡️ 資訊安全 (InfoSec)](../../index.html) <span class="footer-nav-group"><a class="footer-ch-nav" href="sec03_appsec.html" title="上一單元：Ch 03 Web 與應用程式安全">‹</a><a class="footer-ch-nav" href="sec05_ai_gov.html" title="下一單元：Ch 05 AI 時代資安與事件應變">›</a></span>'
---

# 🛡️ 資訊安全（Information Security）

### 第四單元：網路安全、零信任架構（Zero Trust）與雲端系統防禦

<strong>個人系統化學習教材（比照 SE 課程規格設計）</strong>  
逢甲大學 資訊工程學系 · nlh-learn

<!--
在遠距辦公、微服務與多雲普及的時代，傳統「內網即安全、外網即危險」的城堡護城河模型已經瓦解。本單元系統化梳理網路防禦設備（NGFW/WAF/IDS/SIEM）、DDoS 與 DNS 防護、NIST SP 800-207 零信任架構、抗釣魚 MFA、mTLS 與雲端容器 K8s 安全。
-->
---
<!-- _class: outline outline-slide -->

## 第四單元：學習藍圖與核心架構

<div class="outline-columns">
  <div>
    <h3>第一部分：網路防禦、DDoS 與 DNS 安全</h3>
    <ul>
      <li><a href="#3"><b>4.1 網路分層防禦與 SIEM/SOAR：</b></a> NGFW、WAF、IDS/IPS 與威脅監控自動化。</li>
      <li><a href="#5"><b>4.2 南–北向 vs. 東–西向流量：</b></a> 網路微分段防堵內網橫向移動。</li>
      <li><a href="#6"><b>4.3 DDoS 三大類型與 DNS 安全：</b></a> Anycast、SYN Cookies、DNSSEC 與 DoH/DoT。</li>
      <li><a href="#8"><b>4.4 邊界瓦解與 NIST 零信任架構：</b></a> 護城河失靈與 ZTA 核心元件圖解。</li>
    </ul>
  </div>
  <div>
    <h3>第二部分：零信任實務、雲端容器與 Q&amp;A</h3>
    <ul>
      <li><a href="#10"><b>4.5 零信任三大支柱與強身分：</b></a> JIT/JEA、抗釣魚 Passkey、mTLS 與 ZTNA。</li>
      <li><a href="#13"><b>4.6 雲端責任共擔與容器 K8s 安全：</b></a> IAM 踩坑、Distroless、NetworkPolicy 與簽章。</li>
      <li><a href="#17"><b>4.7 常見疑問與易混淆觀念 Q&amp;A：</b></a> 防火牆/WAF/IPS、WAF 迷思、ZTNA vs. VPN。</li>
      <li><a href="#20"><b>4.8 觀念檢測（3 CCQ）與填空複習：</b></a> 互動測驗與核心名詞統整。</li>
    </ul>
  </div>
</div>

<!--
現代基礎設施安全的核心演進，是從「依賴靜態網路位置（IP 網段）給予隱含信任」，全面轉型為「以強身分、裝置健康狀態與最小權限作為每一次存取的動態驗證依據」。
-->
---
<!-- header: '4.1 網路分層防禦與 SIEM/SOAR' -->

## 網路防禦守門員：NGFW、WAF 與 IDS / IPS

不同安全設備運作於不同的 OSI 網路層級，各司其職、互為縱深：

| 防護設備 | 運作層級（OSI） | 核心職責與防護重點 |
| :--- | :--- | :--- |
| **次世代防火牆（NGFW）** | L3 / L4 / L7 | 過濾 IP/Port、應用程式識別、深度封包檢測（DPI）、阻擋惡意 C2 外連 |
| **網頁應用防火牆（WAF）** | L7 (HTTP/HTTPS) | 專精解析 HTTP 標頭與 Payload，攔截 SQLi、XSS、異常爬蟲與機器人流量 |
| **IDS（入侵偵測系統）** | L3 – L7（旁路監聽） | 透過特徵碼與異常行為偵測攻擊；**只告警、不阻斷**，不影響網路延遲 |
| **IPS（入侵防禦系統）** | L3 – L7（串接於路徑） | 串接於流量路徑中，偵測到高確信度攻擊特徵時**即時主動丟棄封包** |

<div class="callout">
<strong>部署取捨：</strong>IPS 若規則誤報（False Positive）過高可能錯殺正常業務流量；因此實務上常將新規則先以 <strong>IDS 偵測模式</strong> 觀察一段時間，調校精準後再切換為 IPS 主動阻斷。
</div>

<!--
隨著 TLS 1.3 與 HTTPS 普及率突破 95%，網路層設備若要檢視加密內容，必須在合法授權的邊界（例如反向代理、WAF 或企業出口代理）進行 TLS 終止與檢查。
-->
---
<!-- header: '4.1 網路分層防禦與 SIEM/SOAR' -->

## 資安維運大腦：SIEM 與 SOAR 監控自動化

單靠各設備各自產生日誌無法看見完整攻擊鏈，現代 SOC（資安維運中心）依賴 **SIEM + SOAR** 協作：

- **SIEM（Security Information and Event Management）**：
  - 集中收集來自防火牆、雲端 IAM（CloudTrail）、伺服器、EDR 與應用程式的海量日誌。
  - 透過<strong>關聯分析規則（Correlation Rules）</strong>偵測跨系統異常——例如「同一帳號 1 分鐘內從台北與歐洲登入 ➔ 隨即大量下載機密檔案」。
- **SOAR（Security Orchestration, Automation and Response）**：
  - 接在 SIEM 告警之後，執行預先編排好的**自動化劇本（Playbooks）**。
  - 例如：偵測到端點中勒索軟體 ➔ 5 秒內自動呼叫 EDR 隔離該主機網路、強制吊銷該帳號 Session、並開立高優先事件工單通知分析師。

<!--
在警報疲勞（Alert Fatigue）日益嚴重的今日，SOAR 將重複性的情資查詢、惡意 IP 封鎖與帳號停權自動化，讓資安分析師能把寶貴時間專注於高複雜度的威脅獵捕（Threat Hunting）。
-->
---
<!-- header: '4.2 南–北向 vs. 東–西向流量' -->

## 南–北向 vs. 東–西向流量與網路微分段

- **南–北向流量（North-South Traffic）**：外部網際網路進出企業資料中心或雲端邊界的流量（傳統防火牆防守重點）。
- **東–西向流量（East-West Traffic）**：內網伺服器、微服務與資料庫之間的橫向通訊（往往占現代雲端資料中心總流量的 **70%–80%** 以上！）。
- **扁平內網的致命危機**：攻擊者只要釣魚攻陷一台客服筆電或對外網站主機，在缺乏內部隔離的扁平網路中，就能暢行無阻地<strong>橫向移動（Lateral Movement）</strong>掃描並接管核心資料庫與網域控管（AD）。
- **網路微分段（Micro-segmentation）**：
  - 將內網細切至單一工作負載（主機／Pod）層級的隔離區，嚴格定義「**只有訂單服務能連訂單資料庫的 5432 埠**」，預設封鎖其他所有東–西向通訊。

<div class="callout">
<strong>潛艇隔艙比喻：</strong>微分段就像現代潛艇的水密隔艙——即使單一艙室遭魚雷擊穿進水，只要立刻封閉隔艙門，就能防止整艘船沉沒！
</div>

<!--
傳統硬體防火牆難以處理動態伸縮的雲端容器東–西向流量，因此現代微分段多採軟體定義方式落實，例如主機防火牆、雲端 Security Groups、Kubernetes NetworkPolicy 與 Service Mesh。
-->
---
<!-- header: '4.3 DDoS 三大類型與 DNS 安全' -->

## 分散式阻斷服務攻擊（DDoS）三大類型與緩解防線

| DDoS 類型 | 攻擊層級 | 典型手法 | 核心緩解對策 |
| :--- | :--- | :--- | :--- |
| **1. 流量／頻寬耗盡型（Volumetric）** | L3 / L4 | 殭屍網路、DNS / NTP / UDP 反射放大，以數百 Gbps 垃圾封包塞爆頻寬 | 上游 ISP 或雲端 CDN（Cloudflare / AWS Shield）**Anycast 流量清洗** |
| **2. 協定資源耗盡型（Protocol）** | L3 / L4 | **SYN Flood**（只送 SYN 不回 ACK 耗盡半開連線表）、Ping of Death | 啟用 **SYN Cookies**、無狀態封包過濾、邊界連線狀態保護 |
| **3. 應用層攻擊（Application Layer）** | **L7** (HTTP) | 模擬正常瀏覽器大量呼叫耗資源的搜尋／登入 API，流量不大卻打垮 DB | CDN 靜態快取、**API 速率限制（Rate Limiting）**、WAF 行為指紋挑戰 |

<div class="callout">
<strong>為何單靠自家防火牆擋不住頻寬型 DDoS？</strong>當 500 Gbps 的攻擊流量湧向只有 10 Gbps 的公司專線時，封包在抵達你家防火牆之前就已經把線路塞爆了，必須依靠<strong>上游雲端 Anycast 網路</strong>在全球邊緣節點分散吸收！
</div>

<!--
應用層（L7）DDoS 因為每個 TCP 與 TLS 連線都完全合法，最難與真實搶購人潮區分；結合邊緣快取、令牌桶限流（Token Bucket）與針對昂貴查詢的降級保護是高可用網站必備設計。
-->
---
<!-- header: '4.3 DDoS 三大類型與 DNS 安全' -->

## 網際網路通訊錄的防線：DNS 安全（DNSSEC / DoH / DoT）

<strong>DNS（Domain Name System）</strong>負責將網域解析為 IP；傳統 DNS 採明文 UDP 傳輸且缺乏驗證，面臨兩大威脅：

1. **DNS 欺騙／快取投毒（DNS Spoofing / Cache Poisoning）**：
   - 攻擊者偽造假的 DNS 回應，將 `bank.com` 指向釣魚伺服器 IP，誘騙受害者把帳號密碼送給駭客。
   - **對策 — DNSSEC**：透過非對稱數位簽章建立從 DNS 根區（Root Zone）向下延伸的信任鏈，讓解析器能驗證收到的 DNS 紀錄**確實來自權威網域且未被竄改**（保障**完整性**）。
2. **DNS 查詢內容遭竊聽與審查**：
   - 傳統 UDP 53 埠明文查詢會讓 ISP 或公共 Wi-Fi 監聽者看見你造訪的每一個網站網域。
   - **對策 — DoH（DNS over HTTPS）與 DoT（DNS over TLS）**：將 DNS 查詢封裝進 TLS / HTTPS 加密通道中傳輸（保障**機密性**）。

<!--
注意兩者互補而非互相取代：DoH/DoT 保護「用戶到遞迴解析器之間」不被竊聽，而 DNSSEC 確保「權威伺服器回應的紀錄本身」未遭偽造或快取投毒。
-->
---
<!-- header: '4.4 邊界瓦解與 NIST 零信任架構' -->

## 為什麼傳統「城堡與護城河」邊界防禦不再夠用？

過去企業的網路安全假設：「**公司內網（城堡裡）都是自己人、預設可信；外網（護城河外）才是敵人**」。但現代工作型態已徹底瓦解這個前提：

- **1. 遠距與混合辦公（WFH / BYOD）**：員工在咖啡廳、家中用筆電與手機直連系統，實體辦公室邊界已消失。
- **2. SaaS 與多雲普及**：核心資料不再全放公司機房，而是分散在 AWS / GCP / Azure、Microsoft 365、GitHub 與 Salesforce。
- **3. 釣魚與供應鏈入侵常態化**：一旦單一員工筆電中招或 VPN 帳密外洩，攻擊者就站在「護城河裡面」，傳統邊界防禦完全形同虛設！

<div class="callout">
<strong>典範轉移：</strong>從「<strong>先信任、少驗證</strong>（Trust by Network Location）」全面轉向 <strong>零信任架構（Zero Trust Architecture）——「永不信任、始終驗證（Never Trust, Always Verify）」</strong>。
</div>

<!--
零信任（Zero Trust）不是某一家廠商賣的單一硬體盒子，而是一套貫穿身分、裝置、網路、應用與資料五個面向的現代安全架構哲學。
-->
---
<!-- header: '4.4 邊界瓦解與 NIST 零信任架構' -->

## NIST SP 800-207 零信任架構（ZTA）核心元件

<div style="text-align:center;margin:0.2rem 0 0.6rem 0;">
  <svg viewBox="0 0 820 226" width="790" height="218" xmlns="http://www.w3.org/2000/svg" style="background:#f8fafc;border-radius:12px;border:1px solid #cbd5e1;">
    <defs>
      <marker id="arr-zt" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#0f766e"/>
      </marker>
    </defs>
    <!-- Control Plane -->
    <rect x="210" y="14" width="400" height="92" rx="12" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="410" y="34" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">控制平面（Control Plane：策略決策點 PDP）</text>
    <rect x="228" y="46" width="174" height="46" rx="8" fill="#dbeafe" stroke="#1d4ed8"/>
    <text x="315" y="67" text-anchor="middle" font-size="12" font-weight="800" fill="#1e3a8a">策略引擎（PE）</text>
    <text x="315" y="84" text-anchor="middle" font-size="10.5" fill="#334155">依身分/裝置/風險即時算分</text>
    <rect x="418" y="46" width="174" height="46" rx="8" fill="#dbeafe" stroke="#1d4ed8"/>
    <text x="505" y="67" text-anchor="middle" font-size="12" font-weight="800" fill="#1e3a8a">策略管理員（PA）</text>
    <text x="505" y="84" text-anchor="middle" font-size="10.5" fill="#334155">下達放行／切斷指令給 PEP</text>
    <!-- Data Plane -->
    <rect x="20" y="138" width="146" height="66" rx="10" fill="#ffffff" stroke="#475569" stroke-width="2"/>
    <text x="93" y="166" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">主體與裝置</text>
    <text x="93" y="186" text-anchor="middle" font-size="11" fill="#64748b">員工 + 受管筆電</text>
    <line x1="166" y1="171" x2="296" y2="171" stroke="#0f766e" stroke-width="2.5" marker-end="url(#arr-zt)"/>
    <text x="231" y="162" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e">未受信任網路</text>
    <rect x="302" y="136" width="216" height="70" rx="10" fill="#f0fdf4" stroke="#16a34a" stroke-width="2.2"/>
    <text x="410" y="165" text-anchor="middle" font-size="13" font-weight="800" fill="#166534">策略執行點（PEP）</text>
    <text x="410" y="185" text-anchor="middle" font-size="11" fill="#15803d">動態驗證並建立單次加密通道</text>
    <line x1="518" y1="171" x2="646" y2="171" stroke="#0f766e" stroke-width="2.5" marker-end="url(#arr-zt)"/>
    <text x="582" y="162" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e">最小權限放行</text>
    <rect x="652" y="138" width="148" height="66" rx="10" fill="#115e59" stroke="#0f172a" stroke-width="2"/>
    <text x="726" y="166" text-anchor="middle" font-size="13" font-weight="800" fill="#ffffff">企業核心資源</text>
    <text x="726" y="186" text-anchor="middle" font-size="11" fill="#99f6e4">單一 App / API / DB</text>
    <!-- Vertical link -->
    <line x1="410" y1="106" x2="410" y2="132" stroke="#2563eb" stroke-width="2.2" marker-end="url(#arr-zt)"/>
    <!-- External signals -->
    <rect x="20" y="28" width="168" height="64" rx="8" fill="#fefce8" stroke="#ca8a04"/>
    <text x="104" y="53" text-anchor="middle" font-size="11.5" font-weight="800" fill="#854d0e">即時輸入訊號</text>
    <text x="104" y="72" text-anchor="middle" font-size="10.5" fill="#713f12">IdP 身分 · EDR 健康 · 威脅情資</text>
    <line x1="188" y1="60" x2="208" y2="60" stroke="#ca8a04" stroke-width="2" marker-end="url(#arr-zt)"/>
    <rect x="632" y="28" width="168" height="64" rx="8" fill="#fef2f2" stroke="#dc2626"/>
    <text x="716" y="53" text-anchor="middle" font-size="11.5" font-weight="800" fill="#991b1b">持續遙測與稽核</text>
    <text x="716" y="72" text-anchor="middle" font-size="10.5" fill="#7f1d1d">SIEM 日誌 · 異常行為即時降權</text>
    <line x1="632" y1="60" x2="612" y2="60" stroke="#dc2626" stroke-width="2" marker-end="url(#arr-zt)"/>
  </svg>
</div>

- **核心精神**：**控制平面（PE + PA）** 負責依據身分、裝置健康度與風險分數做動態決策；**資料平面（PEP）** 嚴格執行每一次單一請求的放行或即時切斷。

<!--
NIST SP 800-207 強調：存取授權是「針對單一會話與單一資源（Per-Session, Per-Resource）」動態評估的，即使剛剛放行了，若過程中端點 EDR 回報裝置異常，PA 可立即通知 PEP 中斷連線。
-->
---
<!-- header: '4.5 零信任三大支柱與強身分' -->

## 零信任三大指導原則（Zero Trust 3 Pillars）

微軟與 NIST 皆將零信任落地歸納為三大核心實踐支柱：

1. **明確驗證（Verify Explicitly）**：
   - 每次存取都必須依據所有可用訊號進行身分與情境認證：使用者身分、抗釣魚 MFA、裝置合規狀態（是否有裝 EDR、作業系統是否已更新）、地理位置與異常行為分數。
2. **採用最小權限存取（Use Least Privilege Access）**：
   - 落實 **JIT（Just-In-Time，即時權限）** 與 **JEA（Just-Enough-Access，剛好足夠的權限）**。
   - 例如：維運工程師平時沒有正式機資料庫寫入權限；緊急修 Bug 時透過工單申請「30 分鐘臨時權限」，時間一到自動收回，徹底消除「常駐高權限帳號（Standing Privileges）」風險。
3. **假設已被入侵（Assume Breach）**：
   - 預設攻擊者已經身處內網！全面落實網路微分段、端到端加密（含內網 mTLS）、持續遙測與異常行為偵測，將任何入侵的爆炸半徑壓到最小。

<!--
JIT（即時權限）是防範內部帳密遭竊最有效的控制之一：即使駭客深夜偷走 SRE 工程師的電腦，因為該帳號當下沒有常駐管理員權限，也無法直接刪除雲端生產環境。
-->
---
<!-- header: '4.5 零信任三大支柱與強身分' -->

## 身分即新邊界：抗釣魚多因素驗證（Phishing-Resistant MFA）

傳統密碼容易被撞庫與釣魚，多因素驗證（MFA）結合「你知道的（密碼）＋ 你擁有的（硬體金鑰／手機）＋ 你是誰（生物辨識）」，但**並非所有 MFA 都能防釣魚**：

| MFA 方式 | 防撞庫能力 | 防即時中間人釣魚（AiTM） | 安全性評估與建議 |
| :--- | :--- | :--- | :--- |
| **簡訊驗證碼（SMS OTP）** | 中 | ❌ **極易被釣魚與 SIM 卡劫持** | 僅作最低底線，高風險系統應淘汰 |
| **驗證器 App（TOTP 6 碼）** | 強 | ❌ **易遭反向代理釣魚網站即時轉發** | 適合一般應用，但無法防進階釣魚 |
| **推播通知（Push MFA）** | 強 | ⚠️ 易遭 **MFA 疲勞轟炸（Fatigue）** 誤按 | 須強制搭配「數字比對（Number Matching）」 |
| **FIDO2 / WebAuthn / Passkey** | ⭐⭐⭐ **極強** | ✅ **完全抗釣魚（綁定來源網域）** | **零信任與企業管理員帳號唯一首選** |

<div class="callout">
<strong>為何 Passkey / FIDO2 天生抗釣魚？</strong>驗證簽章時，作業系統與硬體安全晶片會將<strong>瀏覽器真實網域（Origin）</strong>寫入加密挑戰中；面對假網域（如 <code>micros0ft-login.com</code>），硬體金鑰直接拒絕回應簽章！
</div>

<!--
近年大量企業入侵事件（如 Uber、MGM 案）皆利用中間人釣魚套件（Evilginx）或 MFA 推播疲勞轟炸繞過傳統 MFA，因此美國 CISA 與 NIST 已明確要求高權限帳號導入 FIDO2 / Passkey。
-->
---
<!-- header: '4.5 零信任三大支柱與強身分' -->

## 服務間雙向驗證（mTLS）與 ZTNA vs. 傳統 VPN

- **mTLS（Mutual TLS，雙向 TLS 驗證）**：
  - 一般 HTTPS 只由「瀏覽器驗證伺服器憑證」（單向）；微服務內網通訊導入 **mTLS** 後，**用戶端與伺服器雙方都必須出示短期 X.509 憑證互相驗身**（常由 Service Mesh 如 Istio / SPIFFE 自動簽發與每小時輪換）。
  - 價值：內網全面加密且防範未經授權的微服務冒充呼叫核心 API。
- **ZTNA（Zero Trust Network Access）取代傳統 VPN**：
  - **傳統 VPN**：連上後取得整個內網 IP 網段的 L3 存取權，容易成為橫向移動跳板，且開放在公網的 VPN 閘道常成高危 CVE 攻擊標靶。
  - **ZTNA**：不暴露內網 IP，由身分代理（Identity-Aware Proxy）在確認身分與裝置健康後，**僅建立通往「單一授權應用程式」的加密通道**（隱藏所有其他內網資源）。

<!--
Google 著名的 BeyondCorp 專案正是 ZTNA 的先驅：員工在全球任何咖啡廳打開受管筆電，不需手動連 VPN，直接透過身分感知代理安全存取有權限的內部 Web 工具。
-->
---
<!-- header: '4.6 雲端責任共擔與容器 K8s 安全' -->

## 雲端安全基石：責任共擔模型（Shared Responsibility Model）

把系統搬上 AWS / GCP / Azure 後，**雲端商負責「雲端本身的安全（Security OF the Cloud）」，客戶仍須負責「雲端內部的安全（Security IN the Cloud）」**：

| 安全防護層級 | 自建機房（On-Prem） | IaaS（EC2 / GCE） | PaaS（Cloud Run / RDS） | SaaS（M365 / Gmail） |
| :--- | :---: | :---: | :---: | :---: |
| **客戶資料、帳號與 IAM 權限** | 👤 客戶 | 👤 客戶 | 👤 客戶 | 👤 客戶 |
| **應用程式碼與設定安全** | 👤 客戶 | 👤 客戶 | 👤 客戶 | ☁️ 雲端商 |
| **作業系統修補與防火牆組態** | 👤 客戶 | 👤 客戶 | ☁️ 雲端商 | ☁️ 雲端商 |
| **實體機房、硬體與虛擬化層** | 👤 客戶 | ☁️ 雲端商 | ☁️ 雲端商 | ☁️ 雲端商 |

<div class="callout">
<strong>永恆不變的鐵律：</strong>無論選用 IaaS、PaaS 還是 SaaS，<strong>「資料保護、身分存取權限（IAM）與端點安全」永遠都是客戶自己的責任</strong>，無法外包給雲端供應商！
</div>

<!--
絕大多數雲端資料外洩都不是 AWS 或 GCP 機房被攻破，而是客戶端自己將權限開太大或忘記關閉公開存取設定所致。
-->
---
<!-- header: '4.6 雲端責任共擔與容器 K8s 安全' -->

## 雲端 IAM 四大高危錯誤設定（Misconfigurations）

雲端環境的一切操作皆透過 API 完成，<strong>IAM（Identity and Access Management）</strong>組態疏失往往造成瞬間全盤淪陷：

1. **過度授權的萬用權限（`Action: "*"` / `Resource: "*"`）**：給微服務帳號開了 Administrator 權限，一旦應用程式存在漏洞，攻擊者即可直接刪除整個雲端帳號資料或開滿 GPU 礦機。
2. **物件儲存桶（S3 Bucket / GCS）誤設公開存取**：導致百萬筆客戶個資、備份檔或內部合約直接被網路爬蟲收割。
3. **長期靜態存取金鑰（Static Access Keys）**：將永不過期的 `AWS_SECRET_ACCESS_KEY` 寫死在設定檔或 Git 中；**正確做法**應全面改用<strong>雲端工作負載身分（IAM Role / Workload Identity Federation）</strong>自動派發短期憑證。
4. **缺乏組態漂移監控（CSPM）**：未啟用雲端安全態勢管理（CSPM）與 IaC（Terraform）掃描，導致工程師手動改設定開了 `0.0.0.0/0` 卻無人察覺。

<!--
建議一律為雲端 Root 帳號啟用硬體 FIDO2 MFA 並鎖進實體保險箱，日常維運嚴禁使用 Root 帳號，並開啟預算異常告警（Billing Alert）以便第一時間發現遭盜用挖礦。
-->
---
<!-- header: '4.6 雲端責任共擔與容器 K8s 安全' -->

## 容器安全最佳實務：Non-root、Distroless 與 Secret 管理

Docker 容器共享宿主機作業系統核心（Kernel），若配置不當，攻擊者可能透過<strong>容器逃逸（Container Escape）</strong>接管整台節點：

- **1. 絕不以 `root` 執行容器程序**：
  - 在 `Dockerfile` 中建立專屬低權限帳號並切換 `USER appuser`；設定 `readOnlyRootFilesystem: true`（唯讀根檔案系統），阻止攻擊者寫入惡意程式。
- **2. 採用極簡基礎映像（Distroless / Alpine）**：
  - 移除 `curl`、`bash`、`gcc` 等正式執行期不需要的工具，大幅縮小攻擊面與套件 CVE 數量（即使被注入也無 Shell 可用！）。
- **3. 嚴禁把密鑰打包進映像層或寫死在環境變數**：
  - 改透過 **Secret Manager（如 AWS Secrets Manager / HashiCorp Vault）** 在執行期動態掛載注入，並避免密鑰殘留於容器映像歷史層（Image Layers）。

<!--
在 CI/CD 建置容器映像後，務必以 Trivy 或 Grype 執行映像漏洞掃描，並設定「存在 Critical 且已有修補版本之 CVE 時阻斷部署」的品質閘門。
-->
---
<!-- header: '4.6 雲端責任共擔與容器 K8s 安全' -->

## Kubernetes 執行期防護：NetworkPolicy、RBAC 與映像簽章

在 Kubernetes（K8s）叢集環境中，須從「網路、權限與供應鏈」三面落實防禦：

- **預設拒絕的 `NetworkPolicy`**：
  - K8s 預設允許叢集內所有 Pod 彼此任意連線（扁平網路）！必須針對每個 Namespace 套用「預設拒絕所有入／出站」規則，再採白名單開放必要微服務之間的通訊。
- **嚴格限制 Pod 安全標準（Pod Security Standards）與 RBAC**：
  - 禁止掛載宿主機根目錄、禁用 `privileged: true` 特權容器、移除非必要 Linux Capabilities（`drop: ["ALL"]`），並為每個工作負載配置獨立且最小權限的 `ServiceAccount`。
- **准入控制與映像數位簽章（Admission Control + Sigstore Cosign）**：
  - 透過 **Kyverno** 或 **OPA Gatekeeper** 驗證每個即將部署的容器映像，**只允許通過 CI 管線數位簽章的受信任映像啟動**，杜絕遭竄改或不明來源的惡意容器進入正式叢集。

<!--
Pod Security Admission 與 Policy Engine（Kyverno / OPA）能將安全規範程式碼化（Policy as Code），確保任何違反最小權限或未簽章的 YAML 部署檔在進入叢集前就被自動攔截。
-->
---
<!-- header: '4.7 常見疑問與易混淆觀念 Q&A' -->

## 常見疑問與易混淆觀念 Q&A（一）：防火牆、WAF 與 IDS/IPS

<div style="background:#ffffff;border:1.5px solid #cbd5e1;border-left:5px solid #0f766e;border-radius:10px;padding:10px 16px;margin-bottom:10px;">
  <div style="font-weight:800;color:#0f766e;margin-bottom:4px;">Q1：已經買了次世代防火牆（NGFW），為什麼還要裝 WAF 和 IDS/IPS？三者怎麼分工？</div>
  <div style="font-size:0.88em;color:#1e293b;"><strong>答：</strong>用大樓安管來比喻最清楚——<strong>防火牆（NGFW）</strong>是<strong>大門警衛</strong>，檢查誰能進哪層樓（IP/Port/協定）；<strong>WAF</strong> 是<strong>銀行櫃檯防彈玻璃與驗鈔機</strong>，專門檢查透過合法 443 埠進來的 HTTP 請求裡有沒有藏 SQLi/XSS 炸彈；<strong>IDS/IPS</strong> 則是<strong>走廊監視器與機動保全</strong>，監控各種已知與異常入侵行為。</div>
</div>

| 防護問題 | NGFW | WAF | IDS / IPS |
| :--- | :---: | :---: | :---: |
| 封鎖非必要 Port（例如對外關掉 3306 MySQL） | ✅ 主力 | ❌ | 輔助 |
| 攔截 HTTPS 內的 SQLi / XSS / 惡意 API 參數 | 有限 | ✅ 主力 | 輔助 |
| 偵測內網異常掃描、惡意軟體橫向移動特徵 | 輔助 | ❌ | ✅ 主力 |

<!--
因為網站對外一定必須開放 80 / 443 埠，傳統防火牆無法靠封鎖埠號來阻擋透過合法 HTTPS 通道送進來的 Web 應用攻擊，這正是 WAF 不可或缺的原因。
-->
---
<!-- header: '4.7 常見疑問與易混淆觀念 Q&A' -->

## 常見疑問與易混淆觀念 Q&A（二）：裝了 WAF 就不用修漏洞嗎？

<div style="background:#ffffff;border:1.5px solid #cbd5e1;border-left:5px solid #dc2626;border-radius:10px;padding:11px 16px;margin-bottom:12px;">
  <div style="font-weight:800;color:#b91c1c;margin-bottom:4px;">Q2：網站前面已經架了頂級雲端 WAF，程式碼裡的 SQLi 或 IDOR 漏洞是不是可以晚點再修，甚至不用修？</div>
  <div style="font-size:0.89em;color:#1e293b;"><strong>答：</strong><strong>絕對不行！</strong>WAF 只是爭取緊急修補時間的「<strong>虛擬補丁（Virtual Patching）</strong>」，絕不能取代安全程式開發，原因有三：<br>
  1. <strong>規則可被繞過</strong>：熟練攻擊者常能透過特殊編碼、分塊傳輸或變形語法繞過 WAF 特徵碼。<br>
  2. <strong>WAF 看不懂業務邏輯</strong>：面對 IDOR（拿自己的合法 Token 去查別人訂單編號），HTTP 格式完全正常，WAF 幾乎無法辨識！<br>
  3. <strong>源站 IP 暴露風險</strong>：一旦攻擊者找出真實後端 IP 繞過雲端 WAF 直連，所有未修補漏洞會瞬間裸奔。</div>
</div>

<!--
正確的縱深防禦心態是：WAF 幫你擋掉 95% 的自動化噪音掃描與已知特徵攻擊，並在零日漏洞爆發時提供即時喘息視窗，但開發團隊仍須從原始碼徹底根治漏洞。
-->
---
<!-- header: '4.7 常見疑問與易混淆觀念 Q&A' -->

## 常見疑問與易混淆觀念 Q&A（三）：ZTNA vs. 傳統 VPN

<div style="background:#ffffff;border:1.5px solid #cbd5e1;border-left:5px solid #0284c7;border-radius:10px;padding:10px 16px;margin-bottom:10px;">
  <div style="font-weight:800;color:#0369a1;margin-bottom:4px;">Q3：零信任網路存取（ZTNA）和公司原本的 SSL VPN 看起來都是遠距連線加密，實質差別在哪？</div>
  <div style="font-size:0.88em;color:#1e293b;"><strong>答：</strong>最大差別在於<strong>「連線粒度（整個網段 vs. 單一應用）」與「持續驗證」</strong>：</div>
</div>

| 比較維度 | 傳統 VPN（SSL / IPsec） | 零信任網路存取（ZTNA） |
| :--- | :--- | :--- |
| **授權範圍** | 連上後往往可存取**整個內網子網（L3 網路層）** | 僅能存取**明確授權的單一應用（L7 應用層）** |
| **信任驗證頻率** | 登入連上時驗證一次，之後預設長期信任 | **每次請求皆持續評估**身分、裝置健康與異常行為 |
| **橫向移動風險** | **高**（筆電中毒即可掃描整個內網主機） | **極低**（使用者看不見也連不到未授權的其他內網資產） |
| **公網暴露面** | VPN 閘道暴露公網，常遭勒索集團鎖定零日漏洞 | 採「由內向外」建立通道（Dark Cloud），**公網零暴露埠** |

<!--
對於多雲與 SaaS 混合架構，傳統 VPN 還存在「髮夾彎繞路（Hairpinning）」導致延遲飆高的效能痛點；ZTNA 則讓流量就近經由邊緣節點驗證後直達目標雲端應用。
-->
---
<!-- header: '4.8 觀念檢測與填空複習' -->

### 觀念檢測：零信任架構核心原則 (CCQ 1)

<div class="ccq-box" data-answer="B" data-explain="零信任架構（NIST SP 800-207）的核心是「永不信任、始終驗證」：不因連線來自公司內網 IP 就給予隱含信任，而是對每次存取動態驗證強身分、裝置健康狀態與單一資源最小權限。">

**企業推動「零信任架構（Zero Trust Architecture）」轉型時，下列哪一項做法最能體現零信任的核心精神？**

- **A.** 凡是連線來源為公司辦公室固定 IP 網段的電腦，即可免除 MFA 並直連所有內網資料庫。
- **B.** 不論內外網來源，每次存取皆動態驗證身分、裝置健康狀態，並僅授予單一應用最小權限。
- **C.** 只要在公司對外邊界採購最頂級的硬體防火牆，內網微服務之間即可維持明文通訊以提升速度。
- **D.** 為提升維運團隊搶修效率，將所有工程師帳號預設加入永久最高管理員群組以減少申請流程。

</div>

<!--
「內網免 MFA」與「常駐最高權限」正是傳統城堡護城河模型最致命的兩個弱點；零信任透過明確驗證、JIT 即時最小權限與內網 mTLS 徹底翻轉這些假設。
-->
---
<!-- header: '4.8 觀念檢測與填空複習' -->

### 觀念檢測：DDoS 攻擊類型與防禦對應 (CCQ 2)

<div class="ccq-box" data-answer="C" data-explain="攻擊者以合法 HTTPS 連線高頻呼叫耗費資料庫運算的搜尋 API，屬於應用層（L7）DDoS；最適合以 CDN 快取、API 速率限制（Rate Limiting）與 WAF 行為偵測進行緩解。">

**某電商網站頻寬使用率不到 5%，卻因為大量來自不同 IP 的正常 HTTPS 請求瘋狂呼叫「複雜商品全文搜尋 API」，導致後端資料庫 CPU 飆到 100% 癱瘓。這屬於何種 DDoS？最適合的防禦手段為何？**

- **A.** 屬於頻寬耗盡型 DDoS，應立即向電信商加購十倍以上的實體光纖對外專線頻寬。
- **B.** 屬於協定層 SYN Flood 攻擊，應在作業系統核心參數中調整並啟用 SYN Cookies。
- **C.** 屬於應用層（L7）DDoS，應結合快取策略、API 速率限制與 WAF 異常行為偵測。
- **D.** 屬於 DNS 快取投毒攻擊，應為網站網域全面啟用 DNSSEC 數位簽章以驗證紀錄。

</div>

<!--
L7 應用層 DDoS 是現代 API 服務最常遇到的可用性挑戰，除了邊緣 WAF 與 Rate Limiting 外，應用程式設計本身也應避免無分頁限制或無索引的高成本查詢暴露給匿名用戶。
-->
---
<!-- header: '4.8 觀念檢測與填空複習' -->

### 觀念檢測：雲端責任共擔與容器安全 (CCQ 3)

<div class="ccq-box" data-answer="D" data-explain="在雲端責任共擔模型下，無論使用 IaaS、PaaS 或 SaaS，客戶資料、身分權限（IAM）與安全組態始終是客戶責任；容器亦應以非 root 身分搭配極簡映像與 Secret Manager 執行。">

**關於雲端「責任共擔模型」與容器／Kubernetes 安全實務，下列哪一項敘述最為正確？**

- **A.** 只要將資料庫託管至雲端 PaaS 服務，資料表權限設定與 IAM 帳密外洩便由雲端商負全責。
- **B.** Kubernetes 預設已自動封鎖所有 Pod 之間的網路連線，無需另外撰寫 NetworkPolicy 隔離。
- **C.** 為方便除錯，正式環境的 Docker 容器應一律以 root 身分執行並保留完整的系統開發工具。
- **D.** 客戶永遠須負責自身資料與 IAM 權限設定，容器應採非 root、極簡映像並由 Secret Manager 掛載密鑰。

</div>

<!--
雲端與容器大幅降低了硬體維運門檻，但同時讓「組態即程式碼（IaC）」的錯誤能瞬間放大，因此將安全檢查嵌入 Terraform 與 Kubernetes 部署管線至關重要。
-->
---
<!-- header: '4.8 觀念檢測與填空複習' -->

## 第四單元：核心名詞填空複習與單元銜接

- **互動填空複習**（點擊藍色底線揭曉答案）：
  1. 將內網細切為隔離區、防範攻擊者得手單一主機後在東–西向擴散的技術稱為 <span class="quiz-blank" data-answer="網路微分段（Micro-segmentation）">點擊顯示答案</span>。
  2. 透過將真實網域綁定進加密挑戰、天生免疫中間人釣魚的現代 MFA 標準為 <span class="quiz-blank" data-answer="FIDO2 / WebAuthn / Passkey">點擊顯示答案</span>。
  3. 僅在需要時核發短效期高權限、時間到自動收回的零信任權限實踐稱為 <span class="quiz-blank" data-answer="JIT（Just-In-Time 即時權限）">點擊顯示答案</span>。
  4. 要求通訊雙方皆出示 X.509 憑證互相驗證身分的微服務加密協定稱為 <span class="quiz-blank" data-answer="mTLS（雙向 TLS）">點擊顯示答案</span>。

<div class="callout">
<strong>下一單元預告（Ch 05 AI 時代資安、事件應變與資安治理）：</strong>最後一個單元我們將邁入最前沿的 AI / LLM / Agentic AI 資安戰場（提示詞注入、MCP 工具權限、模型供應鏈），並學會事件應變（NIST IR）、勒索軟體防禦與國際資安治理！
</div>

<!--
第四單元築起了網路、身分與雲端容器的立體防線；但當組織大規模導入大型語言模型與自主 AI 代理後，自然語言本身成為新的攻擊平面，這正是第五單元的核心焦點。
-->
