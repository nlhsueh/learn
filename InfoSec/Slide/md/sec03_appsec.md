---
marp: true
theme: ase-theme
_class: lead
paginate: true
header: '資訊安全 | 第三單元：Web 與應用程式安全（OWASP & SSDLC）'
footer: '[nlh·learn](../../../index.html) · [🛡️ 資訊安全 (InfoSec)](../../index.html) <span class="footer-nav-group"><a class="footer-ch-nav" href="sec02_crypto.html" title="上一單元：Ch 02 現代密碼學與 PKI">‹</a><a class="footer-ch-nav" href="sec04_netsec_zerotrust.html" title="下一單元：Ch 04 網路安全與零信任架構">›</a></span>'
---

# 🛡️ 資訊安全（Information Security）

### 第三單元：Web 與應用程式安全、OWASP Top 10 與 SSDLC

<strong>個人系統化學習教材（比照 SE 課程規格設計）</strong>  
逢甲大學 資訊工程學系 · nlh-learn

<!--
絕大多數企業資料外洩事件都源於應用程式層的邏輯與實作缺陷。本單元以軟體工程師視角深入拆解 OWASP Top 10 核心漏洞（IDOR、SQLi、Command Injection、XSS、CSRF、SSRF）、Cookie 安全旗標、OAuth 2.0/PKCE 與 JWT，並落實安全左移（SSDLC / DevSecOps）。
-->
---
<!-- _class: outline outline-slide -->

## 第三單元：學習藍圖與核心架構

<div class="outline-columns">
  <div>
    <h3>第一部分：高風險 Web 漏洞攻防實戰</h3>
    <ul>
      <li><a href="#3"><b>3.1 OWASP Top 10 與 A01 存取控制：</b></a> IDOR / BOLA 實戰 API 漏洞剖析。</li>
      <li><a href="#5"><b>3.2 A03 注入攻擊與路徑遍歷：</b></a> SQLi 參數化查詢、指令注入與 Path Traversal。</li>
      <li><a href="#7"><b>3.3 XSS 跨站腳本與縱深防禦：</b></a> Stored / Reflected / DOM XSS 與 CSP 標頭。</li>
      <li><a href="#9"><b>3.4 CSRF、SSRF 與 Cookie 旗標：</b></a> 跨站偽造、雲端 Metadata 防禦與 <code>__Host-</code>。</li>
    </ul>
  </div>
  <div>
    <h3>第二部分：身分驗證、SSDLC 與 Q&amp;A</h3>
    <ul>
      <li><a href="#12"><b>3.5 OAuth 2.0 + PKCE、OIDC 與 JWT：</b></a> 現代授權流程與三大 JWT 踩坑。</li>
      <li><a href="#15"><b>3.6 安全左移（SSDLC / DevSecOps）：</b></a> Secret Scanning、SAST/SCA/DAST 與 AI Coding 風險。</li>
      <li><a href="#17"><b>3.7 常見疑問與易混淆觀念 Q&amp;A：</b></a> XSS vs. CSRF、OAuth/OIDC/SAML、JWT 儲存。</li>
      <li><a href="#20"><b>3.8 觀念檢測（3 CCQ）與填空複習：</b></a> 互動測驗與防禦口訣檢核。</li>
    </ul>
  </div>
</div>

<!--
理解攻擊者的思維不是為了破壞，而是讓開發者在寫下每一行程式碼時，自然養成「所有外部輸入皆不可信（Never Trust User Input）」與「資料與指令嚴格分離」的安全工程直覺。
-->
---
<!-- header: '3.1 OWASP Top 10 與 A01 存取控制' -->

## OWASP Top 10 漏洞全景：軟體工程師必防的頭號風險

<strong>OWASP（Open Worldwide Application Security Project）</strong>彙整全球真實滲透與事故數據，列出最具威脅的十大 Web 安全風險：

| 排名 | 風險類別 | 核心成因與代表案例 |
| :--- | :--- | :--- |
| **A01** | **存取控制失效**（Broken Access Control） | <strong>長年榜首！</strong>未驗證物件所有權（IDOR / BOLA）、垂直提權 |
| **A02** | **密碼學失效**（Cryptographic Failures） | 明文傳輸、弱雜湊存密碼、金鑰硬編碼進 Git 儲存庫 |
| **A03** | **注入攻擊**（Injection） | SQLi、NoSQLi、OS Command Injection——把資料拼接成指令 |
| **A04** | **不安全設計**（Insecure Design） | 缺乏威脅建模（如未對 OTP 驗證或優惠券兌換設次數限制） |
| **A05** | **安全組態錯誤**（Security Misconfiguration） | 正式環境開 Debug 模式、預設帳密未改、CORS 濫設 `*` |
| **A06** | **危險或過時的元件** | 第三方開源套件含已知高危漏洞（如 Log4Shell `CVE-2021-44228`） |

<!--
存取控制失效之所以成為第一名，是因為自動化靜態掃描工具難以理解複雜的業務角色邏輯，必須仰賴清晰的授權中間件（Middleware）設計與自動化權限單元測試。
-->
---
<!-- header: '3.1 OWASP Top 10 與 A01 存取控制' -->

## A01 實戰剖析：IDOR / BOLA 物件級授權漏洞

<strong>IDOR（不安全的直接物件參照）</strong>在 API 安全領域又稱 **BOLA（Broken Object Level Authorization）**，是微服務與 REST API 最常見的外洩主因：

<div class="split">
  <div>
    <h4>❌ 危險寫法：只檢查「有無登入」，沒檢查「歸屬權」</h4>
    <pre><code class="language-python">@app.get("/api/orders/{order_id}")
@login_required
def get_order(order_id):
    # 僅用 URL 傳入的 order_id 直接查詢！
    return db.query_order(order_id)</code></pre>
    <p style="font-size:0.84rem;color:#b91c1c;">攻擊者登入後把 <code>/api/orders/1001</code> 改成 <code>1002</code>、<code>1003</code>，即可批次爬光全站他人訂單！</p>
  </div>
  <div>
    <h4>✅ 根治寫法：強制比對 Session 主體所有權</h4>
    <pre><code class="language-python">@app.get("/api/orders/{order_id}")
@login_required
def get_order(order_id):
    uid = current_user.id  # 來自後端驗證過的 Session
    order = db.query_order_by_owner(order_id, uid)
    if not order:
        abort(403)
    return order</code></pre>
    <p style="font-size:0.84rem;color:#15803d;">永遠從後端可信 Session 取得使用者身分，並在資料查詢條件中強制綁定 <code>owner_id = uid</code>。</p>
  </div>
</div>

<!--
有人誤以為把流水號 ID 換成 UUID 就能根治 IDOR：UUID 雖然可防猜測，但若該 UUID 曾出現在分享連結、日誌或前端狀態中，缺乏後端所有權檢查依然構成嚴重授權漏洞。
-->
---
<!-- header: '3.2 A03 注入攻擊與路徑遍歷' -->

## A03 SQL 注入（SQLi）解剖：參數化查詢 vs. ORM

SQL 注入的本質是<strong>「不可信資料」改變了原本「指令語法樹（AST）」的結構</strong>：

<div class="split">
  <div>
    <h4>❌ 危險寫法：字串直接拼接</h4>
    <pre><code class="language-python"># 若輸入 user = "admin' --"
sql = f"SELECT * FROM users WHERE name = '{user}'"
cursor.execute(sql)</code></pre>
    <p style="font-size:0.84rem;color:#b91c1c;">單引號閉合字串、<code>--</code> 註解掉後續密碼條件，直接免密碼登入管理者帳號！</p>
  </div>
  <div>
    <h4>✅ 根治寫法：參數化查詢（Prepared Statement）</h4>
    <pre><code class="language-python"># 語法模板與資料值完全隔離傳輸
sql = "SELECT * FROM users WHERE name = %s"
cursor.execute(sql, (user,))</code></pre>
    <p style="font-size:0.84rem;color:#15803d;">資料庫先編譯查詢模板，再把 <code>user</code> 純粹當成字串常數代入，徹底免疫 SQLi。</p>
  </div>
</div>

<div class="callout">
<strong>ORM 安全注意事項：</strong>使用 ORM（如 SQLAlchemy、Prisma、Django ORM）一般預設採用參數化查詢；但若開發者呼叫 <code>raw()</code>、<code>extra()</code> 或動態拼接 <code>ORDER BY</code> 欄位名，SQLi 仍會重現！動態欄位名必須採<strong>嚴格白名單對照</strong>。
</div>

<!--
千萬不要企圖靠自己寫黑名單正則表達式（例如濾掉 OR、UNION 或單引號）來防禦 SQLi：攻擊者可利用雙重編碼、註解切斷關鍵字或大小寫變化輕易繞過。
-->
---
<!-- header: '3.2 A03 注入攻擊與路徑遍歷' -->

## 作業系統指令注入（Command Injection）與路徑遍歷

除了資料庫，任何把使用者輸入交給 **Shell** 或 **檔案系統** 的介面同樣極度危險：

- **1. 作業系統指令注入（OS Command Injection, CWE-78）**：
  - ❌ 危險：`os.system(f"ping -c 1 {host}")` ➔ 若輸入 `8.8.8.8; cat /etc/passwd`，Shell 直接執行任意系統指令！
  - ✅ 根治：優先使用程式語言原生網路函式庫；非得呼叫外部程式時，**嚴禁 `shell=True`**，改傳**參數陣列**：`subprocess.run(["ping", "-c", "1", host], shell=False)` 並驗證 `host` 格式白名單。
- **2. 路徑遍歷（Path Traversal, CWE-22）**：
  - ❌ 危險：`open("/var/uploads/" + filename)` ➔ 若輸入 `../../etc/shadow` 即可逃逸出上傳目錄讀取敏感檔案！
  - ✅ 根治：只允許純檔名（如 UUID 映射表），並用 `Path.resolve()` 正規化路徑後，強制檢查最終路徑**確實位於允許的基準目錄之內**（`resolved.is_relative_to(BASE_DIR)`）。

<!--
路徑遍歷若結合「檔案上傳」功能，攻擊者甚至可將惡意腳本寫入網站根目錄或覆蓋 SSH authorized_keys，直接升級為遠端程式碼執行（RCE）。
-->
---
<!-- header: '3.3 XSS 跨站腳本與縱深防禦' -->

## XSS（跨站腳本攻擊）三大型態比較

**XSS（Cross-Site Scripting）**讓攻擊者的惡意 JavaScript 在**受害者的瀏覽器**內、以目標網站的身分執行，可竊取未設保護的憑證、篡改畫面或代發請求：

| XSS 型態 | 惡意腳本藏身處 | 典型攻擊情境 | 危害範圍 |
| :--- | :--- | :--- | :--- |
| **儲存型（Stored XSS）** | **伺服器資料庫**（留言板、商品評價、個人簡介） | 攻擊者寫入惡意留言，之後每位瀏覽該頁的使用者都會自動中招 | **最高**（全站自動擴散） |
| **反射型（Reflected XSS）** | **惡意 URL 參數**（如 `?q=<script>...`） | 誘騙受害者點擊釣魚連結，伺服器未跳脫就直接把查詢詞印回 HTML | 中高（針對點擊連結者） |
| **DOM 型（DOM-based XSS）** | **前端 JS 直接操作 DOM**（`innerHTML`、`location.hash`） | 惡意內容完全不經後端，直接由前端程式碼寫入網頁 DOM 觸發執行 | 中高（傳統 WAF 難攔截） |

<div class="callout">
<strong>現代框架的陷阱：</strong>React、Vue、Angular 預設模板插值會自動跳脫 HTML；但一旦使用 <code>dangerouslySetInnerHTML</code>、<code>v-html</code> 或未驗證 <code>javascript:</code> 協定的 <code>href</code> 屬性，XSS 就會立刻復活！
</div>

<!--
防禦 XSS 時必須注意「情境（Context）」：插入 HTML 本文、HTML 屬性、JavaScript 字串或 URL 參數各自需要不同的編碼規則，不能把 HTML 跳脫直接套用在 JS 字串裡。
-->
---
<!-- header: '3.3 XSS 跨站腳本與縱深防禦' -->

## XSS 縱深防禦：輸出編碼、清洗與 CSP 安全標頭

1. **第一道防線 — 情境式輸出編碼（Context-Aware Output Encoding）**：
   - 在資料渲染進瀏覽器前，將 `<`、`>`、`&`、`"`、`'` 轉換為安全字元實體（如 `&lt;`），確保瀏覽器只將其視為純文字而非標籤。
   - 若業務真的需要支援富文本 HTML（如部落格編輯器），必須使用經安全驗證的清洗庫（如 **DOMPurify**）移除 `<script>` 與 `onerror=` 等危險屬性。
2. **第二道防線 — 內容安全政策（Content Security Policy, CSP）**：
   - 透過 HTTP 回應標頭告訴瀏覽器「**只准執行來自白名單或帶一次性隨機 `nonce` 的腳本**」，徹底封殺內嵌惡意腳本：
   ```http
   Content-Security-Policy: default-src 'self'; script-src 'self' 'nonce-rAnd0mVal'; object-src 'none'; base-uri 'self';
   ```
   - 即使網站不幸出現 XSS 注入漏洞，嚴格的 CSP 仍能阻斷惡意腳本執行與資料外傳！

<!--
實務導入 CSP 時建議先使用 Content-Security-Policy-Report-Only 模式收集違規回報，確認不影響現有合法功能與第三方分析腳本後，再切換為強制阻斷模式。
-->
---
<!-- header: '3.4 CSRF、SSRF 與 Cookie 旗標' -->

## CSRF（跨站請求偽造）：借刀殺人的瀏覽器攻擊

- **攻擊原理**：當受害者已登入 `bank.com`（瀏覽器存有有效 Session Cookie），接著誤點攻擊者架設的 `evil.com`；惡意網頁暗中送出一個指向 `bank.com/transfer` 的隱藏表單，**瀏覽器會自動附上 `bank.com` 的 Cookie**，讓銀行誤以為是本人授權轉帳！
- **兩大標準防禦機制**：
  1. **設定 `SameSite` Cookie 屬性**：設為 `SameSite=Lax`（現代瀏覽器預設，阻擋跨站 POST 表單帶 Cookie）或 `SameSite=Strict`（任何跨站導向皆不帶 Cookie）。
  2. **Anti-CSRF Token（同步器權杖模式）**：伺服器在合法表單或標頭中嵌入不可預測的隨機 Token；由於同源政策（SOP）限制，`evil.com` 無法讀取該 Token，後端驗證缺漏或不符即拒絕請求。
  - **輔助守則**：嚴格遵守 HTTP 語意——`GET` 請求必須為唯讀冪等，絕不可用 `GET` 執行刪除或轉帳等狀態變更！

<!--
若 Web API 完全不依賴 Cookie 自動攜帶驗證，而是透過 JavaScript 明確放在自訂 HTTP 標頭（如 Authorization: Bearer ...）中，瀏覽器不會在跨站表單自動附加該標頭，天然免疫傳統 CSRF。
-->
---
<!-- header: '3.4 CSRF、SSRF 與 Cookie 旗標' -->

## SSRF（伺服器端請求偽造）與雲端 Metadata 防禦

- **攻擊原理**：當 Web 功能允許使用者提供 URL 讓後端代為抓取（例如網頁預覽圖、Webhook 回呼、PDF 轉檔），攻擊者將目標網址改為**內網位址**或**雲端中繼資料端點**：
  - 例如：`http://169.254.169.254/latest/meta-data/iam/security-credentials/`
  - 若後端照單全收並回傳結果，攻擊者就能直接偷走該台雲端主機的 **IAM 臨時存取金鑰**，接管整個雲端帳戶！
- **四大標準防禦手段**：
  1. **嚴格網域與協定白名單**：僅允許 `https://` 與業務明確核准的外部網域。
  2. **解析後封鎖私有／保留 IP**：DNS 解析後明確阻擋 `127.0.0.0/8`、`10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16` 與 `169.254.169.254`（並防範 HTTP 302 重導向與 DNS Rebinding）。
  3. **強制啟用雲端 IMDSv2**：AWS IMDSv2 要求先透過 `PUT` 取得 Session Token 才能讀取 Metadata，大幅阻斷單純 GET 型 SSRF。
  4. **隔離出口網路**：將抓圖／爬蟲服務部署在無法存取內網的獨立子網（DMZ）。

<!--
2019 年美國 Capital One 資料外洩事件（逾 1 億名客戶個資外洩），正是源於錯誤設定的 WAF 遭攻擊者利用 SSRF 存取 AWS EC2 Metadata 並竊取過高權限的 IAM Role 憑證。
-->
---
<!-- header: '3.4 CSRF、SSRF 與 Cookie 旗標' -->

## Cookie 安全旗標全攻略與 `__Host-` 前綴

登入 Session Cookie 一旦遭竊，攻擊者即可直接冒充使用者（Session Hijacking）。以下為必須落實的安全設定：

```http
Set-Cookie: __Host-session_id=9f8a7b...; Secure; HttpOnly; SameSite=Lax; Path=/; Max-Age=3600
```

| 安全屬性 | 核心防護作用 | 防範的攻擊類型 |
| :--- | :--- | :--- |
| **`HttpOnly`** | 禁止前端 JavaScript 透過 `document.cookie` 讀取 | 防止 **XSS** 腳本直接偷走 Session Cookie |
| **`Secure`** | 強制瀏覽器僅在 **HTTPS** 加密連線下才傳送此 Cookie | 防止明文 HTTP 連線遭**中間人竊聽** |
| **`SameSite=Lax / Strict`** | 限制跨站請求時是否自動攜帶 Cookie | 有效阻斷大多數 **CSRF** 跨站偽造攻擊 |
| **`__Host-` 名稱前綴** | 瀏覽器強制要求必須具備 `Secure`、`Path=/` 且**不可設 `Domain`** | 防範遭攻陷的子網域植入偽造 Cookie（Cookie Tossing） |

<!--
Session 生命週期管理同樣關鍵：使用者登入成功後必須重新產生全新的 Session ID（防範 Session Fixation 固定攻擊），登出時則須在伺服器端立即作廢該 Session。
-->
---
<!-- header: '3.5 OAuth 2.0 + PKCE、OIDC 與 JWT' -->

## OAuth 2.0 授權碼模式＋PKCE 流程圖解

現代 Web App 與行動裝置應一律採用 **Authorization Code Flow with PKCE**（取代已淘汰的 Implicit Flow）：

<div style="text-align:center;margin:0.2rem 0 0.55rem 0;">
  <svg viewBox="0 0 820 220" width="790" height="212" xmlns="http://www.w3.org/2000/svg" style="background:#f8fafc;border-radius:12px;border:1px solid #cbd5e1;">
    <defs>
      <marker id="arr-o" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e3a8a"/>
      </marker>
    </defs>
    <rect x="24" y="14" width="150" height="34" rx="8" fill="#1e3a8a"/>
    <text x="99" y="36" text-anchor="middle" font-size="12.5" font-weight="800" fill="#ffffff">用戶端 App（Client）</text>
    <rect x="335" y="14" width="150" height="34" rx="8" fill="#0f766e"/>
    <text x="410" y="36" text-anchor="middle" font-size="12.5" font-weight="800" fill="#ffffff">授權伺服器（IdP）</text>
    <rect x="646" y="14" width="150" height="34" rx="8" fill="#475569"/>
    <text x="721" y="36" text-anchor="middle" font-size="12.5" font-weight="800" fill="#ffffff">資源伺服器（API）</text>
    <line x1="99" y1="48" x2="99" y2="205" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,4"/>
    <line x1="410" y1="48" x2="410" y2="205" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,4"/>
    <line x1="721" y1="48" x2="721" y2="205" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,4"/>
    <!-- Steps -->
    <line x1="103" y1="74" x2="404" y2="74" stroke="#1e3a8a" stroke-width="2.2" marker-end="url(#arr-o)"/>
    <text x="254" y="66" text-anchor="middle" font-size="11" font-weight="700" fill="#1e3a8a">1. 導向登入 ＋ code_challenge = SHA256(verifier)</text>
    <line x1="406" y1="106" x2="105" y2="106" stroke="#0f766e" stroke-width="2.2" marker-end="url(#arr-o)"/>
    <text x="254" y="98" text-anchor="middle" font-size="11" font-weight="700" fill="#115e59">2. 使用者同意後回傳短期 Authorization Code</text>
    <line x1="103" y1="138" x2="404" y2="138" stroke="#1e3a8a" stroke-width="2.2" marker-end="url(#arr-o)"/>
    <text x="254" y="130" text-anchor="middle" font-size="11" font-weight="700" fill="#1e3a8a">3. 以 Code ＋ 原始 code_verifier 換取 Token</text>
    <line x1="406" y1="168" x2="105" y2="168" stroke="#0f766e" stroke-width="2.2" marker-end="url(#arr-o)"/>
    <text x="254" y="160" text-anchor="middle" font-size="11" font-weight="700" fill="#115e59">4. 驗算雜湊無誤 ➔ 核發 Access Token（+ ID Token）</text>
    <line x1="103" y1="196" x2="715" y2="196" stroke="#2563eb" stroke-width="2.4" marker-end="url(#arr-o)"/>
    <text x="565" y="188" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1d4ed8">5. 攜帶 Bearer Access Token 存取受保護 API</text>
  </svg>
</div>

- **PKCE（Proof Key for Code Exchange）的精妙處**：即使惡意 App 在手機上攔截了第 2 步的 Authorization Code，因為它沒有第 1 步留在原 App 記憶體中的 `code_verifier`，依然無法換取 Access Token！

<!--
實作 OAuth 2.0 時也務必驗證 state 參數以防止登入流程遭 CSRF 劫持，並嚴格比對 redirect_uri 白名單，避免授權碼被重導向至攻擊者網域。
-->
---
<!-- header: '3.5 OAuth 2.0 + PKCE、OIDC 與 JWT' -->

## OAuth 2.0 vs. OpenID Connect (OIDC)：清楚劃分授權與鑑別

- **OAuth 2.0 處理的是「委託授權（Delegated Authorization）」**：
  - 情境：你授權第三方排程 App「僅能讀取你的 Google 行事曆（`scope=calendar.readonly`）」，而**不需要把 Google 帳號密碼交給第三方 App**。
  - 產物：**Access Token**（給資源伺服器 API 看的通行證，客戶端不應假設能解讀其內容）。
- **OpenID Connect（OIDC）建構於 OAuth 2.0 之上，補齊「身分鑑別（Authentication）」**：
  - 情境：點擊「使用 Google / Apple 帳號登入（SSO）」，讓第三方網站確信「目前這位使用者的真實身分」。
  - 產物：額外核發標準化的 **ID Token（JWT 格式）**，內含 `sub`（唯一用戶識別碼）、`email`、`iss`（核發者）、`aud`（目標應用）與 `exp`（過期時間）。

<div class="callout">
<strong>飯店房卡比喻：</strong><strong>OAuth 2.0 Access Token</strong> 就像飯店房卡（只決定你能刷開哪幾間房門與健身房，卡片上沒印你名字）；<strong>OIDC ID Token</strong> 則像護照（清楚證明你是誰）。
</div>

<!--
許多早期系統誤把單純的 OAuth 2.0 當成登入認證協定，導致出現帳號接管漏洞；現代單一登入（SSO）一律應採用標準的 OpenID Connect (OIDC) 並嚴格驗證 ID Token 簽章與 aud/iss 欄位。
-->
---
<!-- header: '3.5 OAuth 2.0 + PKCE、OIDC 與 JWT' -->

## JWT（JSON Web Token）結構剖析與三大經典踩坑

JWT 由三段以點號分隔的 **Base64Url** 字串組成：`Header.Payload.Signature`

```text
eyJhbGciOiJSUzI1NiJ9 . eyJzdWIiOiJ1MTIzIiwicm9sZSI6InVzZXIiLCJleHAiOjE3MzU2ODk2MDB9 . SflKxwRJSMeKKF2QT4fw...
      [ Header ]                       [ Payload (明文編碼！) ]                              [ Signature ]
```

- **實務最常見三大踩坑**：
  1. **誤把 JWT 當加密**：Payload 只是 **Base64Url 編碼**（人人皆可一秒解碼），簽章只保證**不可竄改**，**絕不可在 Payload 中放密碼、身分證字號或機密金鑰**！
  2. **信任 Header 指定的演算法**：若伺服器未強制鎖定驗簽演算法，攻擊者可能竄改 Header 為 `"alg": "none"`（免驗簽）或將 `RS256` 改為 `HS256`（誘使伺服器拿公開公鑰當 HMAC 密鑰驗簽）！
  3. **Access Token 效期過長且無法撤銷**：JWT 為無狀態設計，一旦外洩在過期前難以即時收回。標準解方：**超短效期 Access Token（5–15 分鐘）＋ 可在後端撤銷並輪換（Rotation）的 Refresh Token**。

<!--
若系統本身就是單體架構或共享高速 Redis，傳統伺服器端 Session（搭配 HttpOnly Cookie）往往比無狀態 JWT 更簡單、也更容易實現「即時強制登出所有裝置」。
-->
---
<!-- header: '3.6 安全左移（SSDLC / DevSecOps）' -->

## 安全左移（Shift-Left）：CI/CD 自動化安全檢測管線

在軟體開發生命週期（SSDLC）越早期發現漏洞，修復成本越低；現代 DevSecOps 將四類自動化掃描直接整合進 Git 與 CI/CD：

| CI/CD 階段 | 自動化檢測類型 | 代表開源／主流工具 | 核心偵測目標與價值 |
| :--- | :--- | :--- | :--- |
| **本地提交（Pre-commit / Git）** | **Secret Scanning** | Gitleaks、TruffleHog | 攔截 API Key、私鑰、資料庫密碼誤推至 Git 歷史紀錄 |
| **建置階段（Build / PR）** | **SAST**（靜態分析） | Semgrep、CodeQL、SonarQube | 不執行程式，直接追蹤原始碼汙點資料流（Taint Analysis）找 SQLi / XSS |
| **建置階段（Build / PR）** | **SCA**（軟體組成分析） | Dependabot、Trivy、Snyk | 掃描 `package.json` / `requirements.txt` 與容器映像中的已知 CVE |
| **測試環境（Staging）** | **DAST**（動態掃描） | OWASP ZAP、Nuclei | 對執行中的站台發動黑箱測試，驗證 HTTP 標頭、CORS 與實際設定 |

<div class="callout">
<strong>互補關係：</strong>SAST 看得到原始碼但容易有誤報；DAST 驗證真實執行環境卻看不到底層邏輯；SCA 專管第三方開源套件——三者搭配 Secret Scanning 才能構成完整防線。
</div>

<!--
一旦私鑰或 API Key 不慎推送到公開 GitHub 儲存庫，自動化掃描機器人通常在數十秒內就會竊取並開始濫用；正確處置是「立刻撤銷並輪換金鑰」，而非只做一次 git commit 刪除檔案。
-->
---
<!-- header: '3.6 安全左移（SSDLC / DevSecOps）' -->

## AI 輔助開發（AI Coding）的新興安全陷阱

使用 GitHub Copilot、Cursor 或 LLM 加速寫程式時，研究顯示未經審查的 AI 產出程式碼常暗藏四類高危風險：

1. **沿用過時或不安全寫法**：為求快速跑通，AI 可能直接生成字串拼接 SQL、關閉 TLS 憑證驗證（`verify=False`）或使用弱雜湊 MD5。
2. **套件幻覺攻擊（Slopsquatting）**：LLM 偶爾會「幻覺」出不存在的開源套件名稱；攻擊者刻意搶註這些常被 AI 捏造的套件名並植入惡意程式，誘使開發者執行 `pip install` / `npm install` 中招！
3. **不當權限與過度暴露**：生成的雲端設定檔（Terraform / Docker）可能預設開 `0.0.0.0/0` 或以 `root` 執行。
4. **敏感商業邏輯與金鑰外洩**：開發者把公司專有原始碼或內部帳密直接貼進未簽署企業零保留協議的公用 AI 對話框。

<div class="callout">
<strong>AI Coding 鐵律：</strong>把 AI 視為「寫字很快的初級工程師」——所有產出程式碼都必須通過 <strong>SAST / SCA 自動化掃描</strong>、驗證每個新裝套件的真實來源，並經由人類完成安全 Code Review！
</div>

<!--
Slopsquatting 是 2024–2025 年資安界高度關注的新型供應鏈威脅：因為 LLM 在特定語境下重複幻覺出同一個虛構套件名稱的機率相當高，讓攻擊者得以精準設伏。
-->
---
<!-- header: '3.7 常見疑問與易混淆觀念 Q&A' -->

## 常見疑問與易混淆觀念 Q&A（一）：XSS vs. CSRF

<div style="background:#ffffff;border:1.5px solid #cbd5e1;border-left:5px solid #0f766e;border-radius:10px;padding:10px 16px;margin-bottom:10px;">
  <div style="font-weight:800;color:#0f766e;margin-bottom:4px;">Q1：XSS 和 CSRF 都是瀏覽器端攻擊，到底差別在哪？</div>
  <div style="font-size:0.88em;color:#1e293b;"><strong>答：</strong>核心差別在於<strong>「信任方向相反」</strong>——XSS 濫用的是<strong>使用者對目標網站的信任</strong>（在目標網站注入並執行惡意腳本）；CSRF 濫用的是<strong>目標網站對使用者瀏覽器的信任</strong>（從外部惡意網站借用已登入 Cookie 送出偽造請求）。</div>
</div>

| 比較維度 | XSS（跨站腳本） | CSRF（跨站請求偽造） |
| :--- | :--- | :--- |
| **攻擊者能否讀取回應？** | ✅ **可以**（在目標同源內執行 JS，可讀頁面與資料） | ❌ **不能**（受瀏覽器同源政策 SOP 阻擋，只能盲送請求） |
| **是否需在目標網站找漏洞？** | ✅ 必須找到輸出未編碼的注入點 | 不一定（只要目標站沒防跨站請求即可從外部發動） |
| **核心防禦手段** | 輸出編碼 ＋ DOMPurify ＋ **CSP** | **`SameSite` Cookie** ＋ **Anti-CSRF Token** |

<!--
注意兩者的致命連動：如果網站存在 XSS 漏洞，攻擊者的惡意腳本可以直接讀取頁面上合法的 Anti-CSRF Token 再代送請求，因此 XSS 能夠直接擊穿所有 CSRF 防禦！
-->
---
<!-- header: '3.7 常見疑問與易混淆觀念 Q&A' -->

## 常見疑問與易混淆觀念 Q&A（二）：OAuth 2.0 vs. OIDC vs. SAML

<div style="background:#ffffff;border:1.5px solid #cbd5e1;border-left:5px solid #0284c7;border-radius:10px;padding:10px 16px;margin-bottom:10px;">
  <div style="font-weight:800;color:#0369a1;margin-bottom:4px;">Q2：面試與架構設計常問 OAuth 2.0、OIDC 與 SAML 2.0，三者如何清楚區分與選型？</div>
  <div style="font-size:0.88em;color:#1e293b;"><strong>答：</strong>先分「授權 vs. 認證」，再分「現代 JSON/API vs. 傳統企業 XML」：</div>
</div>

| 協定標準 | 主要職責 | 資料格式 | 典型應用場景 |
| :--- | :--- | :--- | :--- |
| **OAuth 2.0** | **委託授權（AuthZ）** | JSON / HTTP | 授權第三方 App 存取 API 資源（Access Token） |
| **OpenID Connect (OIDC)** | **身分鑑別（AuthN）**＋ 授權 | JSON / **JWT** | 現代 Web、SPA、行動 App 單一登入（Google / Apple 登入） |
| **SAML 2.0** | **企業身分鑑別（AuthN）** | **XML** 數位簽章 | 傳統大型企業 B2B SSO（Okta / Entra ID 串接 ERP、HR 系統） |

<!--
新開發的雲端原生應用與行動 App 幾乎一律優先選擇 OIDC（基於 OAuth 2.0 + JWT），因其輕量且對 REST API 友善；SAML 2.0 則因歷史相容性仍在大型企業內部 SSO 廣泛運作。
-->
---
<!-- header: '3.7 常見疑問與易混淆觀念 Q&A' -->

## 常見疑問與易混淆觀念 Q&A（三）：JWT 該存哪裡？

<div style="background:#ffffff;border:1.5px solid #cbd5e1;border-left:5px solid #d97706;border-radius:10px;padding:11px 16px;margin-bottom:12px;">
  <div style="font-weight:800;color:#b45309;margin-bottom:4px;">Q3：前端 SPA 拿到的 JWT Token，究竟應該存在 <code>localStorage</code> 還是 <code>HttpOnly</code> Cookie？</div>
  <div style="font-size:0.89em;color:#1e293b;"><strong>答：</strong><strong>安全首選是 <code>HttpOnly + Secure + SameSite</code> Cookie（或搭配 BFF 後端代理模式）！</strong><br>
  • 存在 <code>localStorage</code>：雖然不怕 CSRF，但<strong>任何一段 XSS 腳本或遭汙染的第三方 npm 套件都能一行 JS 直接偷走 Token</strong>，後果極為嚴重。<br>
  • 存在 <code>HttpOnly</code> Cookie：前端 JS 完全讀不到 Token（大幅緩解 XSS 竊取），只要同時搭配 <code>SameSite=Lax/Strict</code> 與 CSRF 防護，整體安全性遠高於 <code>localStorage</code>。</div>
</div>

<div class="callout">
<strong>進階實務模式（BFF, Backend for Frontend）：</strong>高機密系統（如金融 Web App）會將 OAuth Token 全程留在自家 BFF 伺服器記憶體／Redis 中，瀏覽器與 BFF 之間只傳遞加密且設為 <code>__Host-</code> + <code>HttpOnly</code> 的 Session Cookie！
</div>

<!--
如果因為跨域或純前端架構限制而不得不短暫持有 Access Token，可考慮「Refresh Token 存於 HttpOnly Cookie，超短效期 Access Token 僅存於 JavaScript 記憶體變數（不寫入 localStorage）」的折衷做法。
-->
---
<!-- header: '3.8 觀念檢測與填空複習' -->

### 觀念檢測：SQL 注入根治策略 (CCQ 1)

<div class="ccq-box" data-answer="A" data-explain="參數化查詢（Prepared Statements）讓資料庫在執行前就固定好 SQL 語法結構，使用者輸入只會被當作純資料值處理，無法改變原本的 SQL 指令語意，是根治 SQL 注入的標準做法。">

**為徹底防範 Web 系統遭受 SQL 注入（SQL Injection）攻擊，下列哪一項後端開發策略最為根本且有效？**

- **A.** 使用參數化查詢（Prepared Statements）或安全 ORM 綁定參數，將指令與資料分離。
- **B.** 在前端瀏覽器用 JavaScript 檢查輸入框，若包含單引號或分號就跳出警告視窗。
- **C.** 將整個網頁連線全面升級為 HTTPS (TLS 1.3)，確保使用者送出的表單在網路中被加密。
- **D.** 在資料庫伺服器外層加裝高頻寬 DDoS 防護設備，限制每秒鐘能建立的連線總數。

</div>

<!--
前端驗證極易被攻擊者用 curl 或 Burp Suite 直接繞過；HTTPS 保護的是傳輸通道免於竊聽，無法阻擋透過合法加密通道送進來的 SQLi 惡意內容。
-->
---
<!-- header: '3.8 觀念檢測與填空複習' -->

### 觀念檢測：XSS、CSRF 與 Cookie 旗標判讀 (CCQ 2)

<div class="ccq-box" data-answer="C" data-explain="受害者登入網站後，造訪第三方惡意網頁並被暗中誘導送出自動攜帶 Session Cookie 的跨站請求，這是標準的 CSRF 攻擊；設定 SameSite Cookie 屬性與驗證 Anti-CSRF Token 是最有效的根治對策。">

**小明登入公司內部簽核系統後未登出，接著在同一個瀏覽器點開外部釣魚網頁，該網頁暗中向公司系統送出隱藏 POST 表單並因瀏覽器自動附上 Cookie 而完成核准。這屬於何種攻擊？應如何防禦？**

- **A.** 屬於 SQL 注入攻擊，應於後端資料庫查詢全面改用參數化查詢與嚴格型別檢查。
- **B.** 屬於 SSRF 攻擊，應在公司伺服器端封鎖對雲端中繼資料與私有網段的存取。
- **C.** 屬於 CSRF 攻擊，應設定 Cookie 的 SameSite 屬性並於表單強制驗證 CSRF Token。
- **D.** 屬於路徑遍歷攻擊，應在讀取檔案前先正規化路徑並比對是否位於允許目錄內。

</div>

<!--
若該系統同時有設定 HttpOnly 旗標，請注意 HttpOnly 只能防止 JS 讀取 Cookie（防 XSS 竊取），並無法阻止瀏覽器在跨站表單時自動附上 Cookie（防 CSRF 須靠 SameSite 與 CSRF Token）。
-->
---
<!-- header: '3.8 觀念檢測與填空複習' -->

### 觀念檢測：JWT 安全實務判讀 (CCQ 3)

<div class="ccq-box" data-answer="B" data-explain="JWT 的 Payload 僅經過 Base64Url 編碼而非加密，任何取得該 Token 的人皆可直接解碼檢視內容；數位簽章只保證資料未被竄改，絕不可在 Payload 放置敏感機密資訊。">

**開發團隊使用 JWT（採用 RS256 演算法簽章）作為 API 登入憑證。關於 JWT 的安全性，下列哪一項敘述最為正確？**

- **A.** 由於已採用 RS256 非對稱演算法，因此 Payload 中的資料皆已加密且外部無法讀取。
- **B.** Payload 僅經 Base64Url 編碼，任何人皆可解碼檢視，因此絕不可存放密碼等機密。
- **C.** 伺服器驗簽時應直接信任 JWT Header 中的 alg 欄位，以支援任意演算法動態切換。
- **D.** 為減少使用者重新登入的麻煩，應將無狀態 Access Token 有效期限設為至少一年。

</div>

<!--
若確實有「加密 Token 內容」的需求，IETF 另訂有 JWE（JSON Web Encryption）標準；但多數 Web 情境只需在 JWT 中放非敏感識別碼（如 user_id 與角色），無須過度複雜化。
-->
---
<!-- header: '3.8 觀念檢測與填空複習' -->

## 第三單元：核心名詞填空複習與單元銜接

- **互動填空複習**（點擊藍色底線揭曉答案）：
  1. 僅修改 API 網址中的編號參數（如 `/orders/1002`）就能讀取他人資料的授權缺陷稱為 <span class="quiz-blank" data-answer="IDOR / BOLA（物件級授權失效）">點擊顯示答案</span>。
  2. 為避免瀏覽器中的惡意腳本透過 `document.cookie` 竊取登入憑證，Cookie 必須加上 <span class="quiz-blank" data-answer="HttpOnly">點擊顯示答案</span> 旗標。
  3. 透過 HTTP 回應標頭限制瀏覽器僅能載入受信任來源腳本的 XSS 縱深防線稱為 <span class="quiz-blank" data-answer="CSP（內容安全政策）">點擊顯示答案</span>。
  4. 在 CI/CD 建置階段不執行程式、直接掃描原始碼資料流找出漏洞的工具類型稱為 <span class="quiz-blank" data-answer="SAST（靜態應用程式安全測試）">點擊顯示答案</span>。

<div class="callout">
<strong>下一單元預告（Ch 04 網路安全、零信任架構與雲端防禦）：</strong>把應用程式本身寫安全後，接著把視野拉高到系統所處的網路與雲端環境——拆解防火牆 / WAF / DDoS、零信任架構（ZTA）、抗釣魚 MFA、雲端責任共擔與容器 K8s 防護。
</div>

<!--
應用程式安全與基礎設施安全相輔相成：程式碼負責消除注入與授權邏輯缺陷，而第四單元的網路微分段、零信任與容器隔離則負責在單一服務不幸淪陷時限制爆炸半徑。
-->
