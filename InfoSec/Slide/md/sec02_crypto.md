---
marp: true
theme: ase-theme
_class: lead
paginate: true
header: '資訊安全 | 第二單元：現代密碼學、雜湊與 PKI 信任體系'
footer: '[nlh·learn](../../../index.html) · [🛡️ 資訊安全 (InfoSec)](../../index.html) <span class="footer-nav-group"><a class="footer-ch-nav" href="sec01_cia_threat.html" title="上一單元：Ch 01 資安基石與威脅建模">‹</a><a class="footer-ch-nav" href="sec03_appsec.html" title="下一單元：Ch 03 Web 與應用程式安全">›</a></span>'
---

# 🛡️ 資訊安全（Information Security）

### 第二單元：現代密碼學、數位簽章與 PKI 信任體系

<strong>個人系統化學習教材（比照 SE 課程規格設計）</strong>  
逢甲大學 資訊工程學系 · nlh-learn

<!--
密碼學是現代網路信任的數學引擎。本單元從柯克霍夫原則出發，深度剖析對稱加密（AES-GCM / ECB 陷阱）、非對稱加密（RSA / ECC）、雜湊與密碼儲存（Argon2id）、數位簽章、PKI 與 TLS 1.3，並銜接量子電腦課程的後量子密碼（PQC）遷移策略。
-->
---
<!-- _class: outline outline-slide -->

## 第二單元：學習藍圖與核心架構

<div class="outline-columns">
  <div>
    <h3>第一部分：密碼學原語與密碼儲存</h3>
    <ul>
      <li><a href="#3"><b>2.1 密碼學第一性原理：</b></a> 柯克霍夫原則與「隱藏即安全」謬誤。</li>
      <li><a href="#4"><b>2.2 對稱加密與分組模式：</b></a> AES-GCM、ChaCha20、ECB 企鵝與 Nonce 陷阱。</li>
      <li><a href="#6"><b>2.3 非對稱加密演進：</b></a> RSA vs. ECC 金鑰強度與效能對照。</li>
      <li><a href="#7"><b>2.4 雜湊、HMAC 與密碼儲存：</b></a> SHA-256、Salt/Pepper 與 Argon2id。</li>
    </ul>
  </div>
  <div>
    <h3>第二部分：PKI、TLS 1.3、PQC 與 Q&amp;A</h3>
    <ul>
      <li><a href="#11"><b>2.5 數位簽章與 PKI 憑證鏈：</b></a> X.509 信任鏈、CT、OCSP 與 Let's Encrypt。</li>
      <li><a href="#14"><b>2.6 TLS 1.3 與前向保密：</b></a> 1-RTT 混合加密握手與 ECDHE。</li>
      <li><a href="#16"><b>2.7 量子衝擊與 PQC 遷移：</b></a> NIST ML-KEM/ML-DSA、CBOM 與密碼敏捷性。</li>
      <li><a href="#17"><b>2.8 常見疑問 Q&amp;A 與 3 CCQ：</b></a> 編碼/加密/雜湊比較與互動測驗。</li>
    </ul>
  </div>
</div>

<!--
軟體工程師不必從零證明橢圓曲線定理，但必須精準掌握每種密碼原語的適用場景、安全邊界與常見誤用（例如重用 Nonce 或誤用 SHA-256 存密碼），方能避免災難性漏洞。
-->
---
<!-- header: '2.1 密碼學第一性原理' -->

## 柯克霍夫原則（Kerckhoffs's Principle）

1883 年荷蘭密碼學家 Auguste Kerckhoffs 提出影響至今的密碼學鐵律：

> **「一個密碼系統即使除了金鑰以外的所有設計細節都完全公開，它依然必須是安全的。」**

- **為何「隱藏即安全（Security through Obscurity）」必然失敗？**
  - 軟體可被逆向工程反組譯、離職員工可能洩密、未經全球密碼學界公開檢驗的自創演算法往往存在致命數學弱點。
  - 一旦隱藏的演算法曝光，整個系統即刻全面崩潰且難以補救；相對地，公開標準演算法（如 AES）若金鑰外洩，只需**輪換金鑰**即可恢復安全。
- **工程師兩大黃金戒律**：
  1. **Don't roll your own crypto**：絕不自行發明加密演算法，一律選用經國際標準（NIST / IETF）長期審查的成熟演算法與主流函式庫。
  2. **把精力花在金鑰管理（KMS / HSM）**：實務上 99% 的密碼學事故不是演算法被攻破，而是金鑰寫死在程式碼、權限外洩或誤用加密模式。

<!--
香農（Claude Shannon）將柯克霍夫原則精練為一句名言：「敵人知道系統（The enemy knows the system）」。公開標準化演算法能匯聚全球密碼學家共同找錯，反而比黑箱私有演算法可靠得多。
-->
---
<!-- header: '2.2 對稱加密與分組模式' -->

## 對稱加密與驗證加密（AEAD）：AES-GCM vs. ChaCha20

對稱加密由通訊雙方共用同一把秘密金鑰，運算極快（硬體 AES-NI 可達數 GB/s），負責加密大量實際傳輸與靜態資料：

| 演算法套件 | 核心架構 | 效能特色 | 實務適用場景 |
| :--- | :--- | :--- | :--- |
| **AES-256-GCM** | 分組加密（CTR）＋ GMAC 驗證 | 具備 AES-NI 硬體加速的伺服器與筆電上**極快** | TLS 1.3、雲端靜態磁碟加密、API 資料加密首選 |
| **ChaCha20-Poly1305** | 串流加密 ＋ Poly1305 驗證 | 純軟體實作高速且天然抗快取側通道（Timing Attack） | 無 AES 硬體加速的行動裝置、IoT 與 TLS 1.3 |

<div class="callout">
<strong>為何必須選用 AEAD（Authenticated Encryption with Associated Data）？</strong><br>
傳統加密模式（如單純 AES-CBC）只防「偷看」卻不防「竄改」，容易遭受<strong>填充預言機攻擊（Padding Oracle Attack）</strong>；AEAD 一次輸出「密文 ＋ 驗證標籤（Auth Tag）」，同時保證<strong>機密性與完整性</strong>！
</div>

<!--
AEAD 中的「Associated Data（AAD）」允許將不需要加密、但絕不能被竄改的標頭資訊（例如封包序號、HTTP 標頭或使用者 ID）一併納入完整性驗證，避免密文被移花接木到別的欄位。
-->
---
<!-- header: '2.2 對稱加密與分組模式' -->

## 分組加密模式陷阱：為何 ECB 失敗？與 Nonce 重用災難

<div class="split">
  <div>
    <ul>
      <li><strong>❌ 嚴禁使用 ECB（Electronic Codebook）</strong>：每個 128-bit 明文區塊各自獨立加密，<strong>相同明文永遠對應相同密文</strong>，完全保留原始資料的統計與視覺輪廓（著名的「ECB 企鵝」效應）。</li>
      <li><strong>⚠️ Nonce / IV 絕對不可重用</strong>：在 AES-GCM 或 ChaCha20 中，若同一把金鑰重複使用同一個 Nonce（Number used once），攻擊者只需將兩份密文做 XOR 即可消去金鑰流，<strong>直接還原明文並偽造驗證標籤</strong>！</li>
      <li><strong>✅ 正確做法</strong>：每次加密皆以 CSPRNG 產生全新 96-bit 隨機 Nonce，或使用嚴格遞增計數器搭配定期金鑰輪換。</li>
    </ul>
  </div>
  <div style="text-align:center;">
    <svg viewBox="0 0 360 250" width="345" height="240" xmlns="http://www.w3.org/2000/svg" style="background:#f8fafc;border-radius:12px;border:1px solid #cbd5e1;">
      <text x="180" y="24" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">ECB vs. GCM 視覺直覺對比</text>
      <!-- Plaintext block pattern -->
      <rect x="20" y="42" width="94" height="110" rx="8" fill="#ffffff" stroke="#64748b"/>
      <text x="67" y="60" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">原始明文影像</text>
      <circle cx="67" cy="94" r="18" fill="#1e293b"/>
      <ellipse cx="67" cy="126" rx="24" ry="18" fill="#1e293b"/>
      <ellipse cx="67" cy="126" rx="13" ry="11" fill="#f8fafc"/>
      <!-- ECB output -->
      <rect x="133" y="42" width="94" height="110" rx="8" fill="#fef2f2" stroke="#dc2626" stroke-width="1.8"/>
      <text x="180" y="60" text-anchor="middle" font-size="11" font-weight="700" fill="#991b1b">❌ ECB 加密</text>
      <circle cx="180" cy="94" r="18" fill="#b91c1c"/>
      <ellipse cx="180" cy="126" rx="24" ry="18" fill="#b91c1c"/>
      <ellipse cx="180" cy="126" rx="13" ry="11" fill="#fecaca"/>
      <!-- GCM output -->
      <rect x="246" y="42" width="94" height="110" rx="8" fill="#f0fdf4" stroke="#16a34a" stroke-width="1.8"/>
      <text x="293" y="60" text-anchor="middle" font-size="11" font-weight="700" fill="#166534">✅ GCM 加密</text>
      <rect x="260" y="72" width="12" height="12" fill="#475569"/><rect x="276" y="72" width="12" height="12" fill="#cbd5e1"/>
      <rect x="292" y="72" width="12" height="12" fill="#0f172a"/><rect x="308" y="72" width="12" height="12" fill="#94a3b8"/>
      <rect x="260" y="88" width="12" height="12" fill="#94a3b8"/><rect x="276" y="88" width="12" height="12" fill="#1e293b"/>
      <rect x="292" y="88" width="12" height="12" fill="#e2e8f0"/><rect x="308" y="88" width="12" height="12" fill="#334155"/>
      <rect x="260" y="104" width="12" height="12" fill="#1e293b"/><rect x="276" y="104" width="12" height="12" fill="#cbd5e1"/>
      <rect x="292" y="104" width="12" height="12" fill="#64748b"/><rect x="308" y="104" width="12" height="12" fill="#0f172a"/>
      <rect x="260" y="120" width="12" height="12" fill="#cbd5e1"/><rect x="276" y="120" width="12" height="12" fill="#334155"/>
      <rect x="292" y="120" width="12" height="12" fill="#94a3b8"/><rect x="308" y="120" width="12" height="12" fill="#1e293b"/>
      <text x="180" y="182" text-anchor="middle" font-size="11" font-weight="700" fill="#991b1b">ECB 暴露重複規律與輪廓</text>
      <text x="180" y="204" text-anchor="middle" font-size="11" font-weight="700" fill="#166534">GCM（含唯一 Nonce）輸出形同純隨機雜訊</text>
      <text x="180" y="230" text-anchor="middle" font-size="10.5" fill="#475569">提示：AES-GCM-SIV 可額外緩衝意外 Nonce 重用風險</text>
    </svg>
  </div>
</div>

<!--
許多老舊程式庫預設的 AES 參數竟然是 ECB 模式，若未顯式指定 GCM 或 CBC，就會在不自覺中落入 ECB 陷阱。實務上建議使用高階密碼封裝庫（如 libsodium 或 Tink）以避免誤設底層參數。
-->
---
<!-- header: '2.3 非對稱加密演進' -->

## 非對稱加密：RSA vs. ECC（橢圓曲線密碼學）

非對稱加密使用一對數學關聯的**公鑰（Public Key）**與**私鑰（Private Key）**，解決開放網路中的金鑰配送與身分簽章問題：

| 等效安全強度 | 對稱加密（AES） | RSA 金鑰長度 | ECC（橢圓曲線）金鑰長度 | 實務建議 |
| :--- | :--- | :--- | :--- | :--- |
| **80-bit**（已不安全） | 跳過 | 1024-bit ❌ | 160-bit ❌ | 全面淘汰，嚴禁使用 |
| **112-bit**（最低底線） | — | 2048-bit ⚠️ | 224-bit | 舊系統相容，不建議新系統長用 |
| **128-bit**（現代主流） | **AES-128** | **3072-bit** | **256-bit**（P-256 / Curve25519） | 現代 TLS / SSH / JWT 主力 |
| **256-bit**（高機密） | **AES-256** | 15360-bit（過慢） | **512-bit**（P-521 / Ed448） | 搭配 PQC 混合遷移 |

- **為何現代協定全面轉向 ECC（如 X25519、Ed25519）？**
  - 在相同 128-bit 安全強度下，ECC 金鑰僅 **256-bit**（RSA 需 **3072-bit**），簽章與金鑰交換速度更快、憑證體積更小、行動裝置耗電更低。
- **數學困難問題**：RSA 依賴**大整數質因數分解**；ECC 依賴**橢圓曲線離散對數問題（ECDLP）**。

<!--
由於非對稱加密運算成本比對稱加密慢上數百至數千倍，實務上絕不會用 RSA 或 ECC 直接加密大型檔案，而是採用「混合加密（Hybrid Encryption）」：以非對稱協商對稱金鑰，再用對稱加密本體資料。
-->
---
<!-- header: '2.4 雜湊、HMAC 與密碼儲存' -->

## 單向密碼雜湊函數（Cryptographic Hash）

雜湊函數將任意長度的輸入訊息壓縮為固定長度的「數位指紋（Digest）」（例如 SHA-256 固定輸出 256 位元 = 64 個十六進位字元），須滿足三大數學特性：

1. **抗原像性／單向性（Pre-image Resistance）**：給定雜湊值 `H(m)`，實務上無法反推出原始輸入 `m`。
2. **雪崩效應（Avalanche Effect）**：輸入僅改動 1 個位元，輸出雜湊值平均約有 50% 的位元翻轉，毫無規律可循。
3. **抗碰撞性（Collision Resistance）**：計算上幾乎不可能找到兩個不同輸入 `m1 ≠ m2` 卻產生相同雜湊值 `H(m1) = H(m2)`。

| 演算法 | 輸出長度 | 目前安全狀態 | 實務建議 |
| :--- | :--- | :--- | :--- |
| **MD5 / SHA-1** | 128 / 160-bit | ❌ **已遭實際碰撞攻破** | 嚴禁用於簽章、憑證與安全校驗 |
| **SHA-256 / SHA-512** | 256 / 512-bit | ✅ 安全（SHA-2 家族） | 檔案校驗、數位簽章、HMAC 廣泛使用 |
| **SHA-3 / BLAKE3** | 256 / 512-bit | ✅ 安全（海綿結構 / 現代高效） | 新架構與高效能雜湊首選 |

<!--
2017 年 Google 與 CWI 公開發表 SHAttered 攻擊，成功製作出兩份內容完全不同但 SHA-1 雜湊值一模一樣的 PDF 檔案，正式宣告 SHA-1 在安全領域走入歷史。
-->
---
<!-- header: '2.4 雜湊、HMAC 與密碼儲存' -->

## 訊息驗證碼：為何需要 HMAC 而不只用 SHA-256？

- **單純雜湊的盲點**：若只附帶 `SHA-256(Message)` 一起傳送，中間人只要**同時篡改訊息並重新計算雜湊值**，接收方完全無法察覺！
- **HMAC（Hash-based Message Authentication Code）**：
  - 將**共享秘密金鑰 K** 與訊息透過雙層雜湊結構結合：`HMAC(K, M) = H((K ⊕ opad) || H((K ⊕ ipad) || M))`。
  - 只有持有金鑰 `K` 的雙方才能產生與驗證正確的 HMAC，同時確保**資料完整性**與**來源驗證**。
- **為何不直接寫 `SHA-256(K || M)`？**
  - SHA-256 採 Merkle–Damgård 迭代結構，直接把金鑰接在訊息前面會遭受**長度延伸攻擊（Length Extension Attack）**——攻擊者不知金鑰也能在原訊息尾端附加任意資料並算出合法雜湊；**HMAC 的雙層巢狀結構完美免疫此攻擊**！

<div class="callout">
<strong>常見實務應用：</strong>API Webhook 簽章驗證（如 GitHub、Stripe Webhook 的 <code>X-Hub-Signature-256</code>）、JWT 的 <code>HS256</code> 演算法，以及 TLS 內部金鑰衍生（HKDF）。
</div>

<!--
驗證 HMAC 時務必使用常數時間比對函式（如 Python 的 hmac.compare_digest()），絕不可用一般字串的 == 比對，以免洩漏位元組比對時間差而遭受時序側通道攻擊（Timing Attack）。
-->
---
<!-- header: '2.4 雜湊、HMAC 與密碼儲存' -->

## 使用者密碼儲存深度解析：彩虹表、Salt 與 Pepper

資料庫一旦遭 SQLi 或備份外洩，使用者密碼的防護強度決定了是否引發「撞庫（Credential Stuffing）」連鎖災難：

- **❌ 錯誤 1：明文儲存或可逆加密（AES）** ➔ 資料庫與金鑰若同時淪陷，全站密碼立刻曝光；且系統本質上根本不需要「還原」使用者密碼。
- **❌ 錯誤 2：直接存 `SHA-256(password)`** ➔ 相同密碼產生相同雜湊，攻擊者可用預先算好的<strong>彩虹表（Rainbow Table）</strong>秒查，且現代 GPU 每秒可暴力嘗試數百億次 SHA-256！
- **✅ 正確關鍵 1：鹽值（Salt）**：
  - 為**每位使用者**產生獨立的 128-bit 隨機字串，與密碼混合後再雜湊，並明文存於該帳號欄位旁。
  - 效果：徹底使彩虹表失效，且兩位設相同密碼的使用者雜湊值完全不同。
- **✅ 正確關鍵 2：胡椒值（Pepper，進階強化）**：
  - 存放在資料庫之外（如 KMS / 環境變數）的全站高熵秘密字串；即使資料庫單獨被拖庫，攻擊者缺了 Pepper 也無法離線破解。

<!--
Salt 不需要保密，它的核心職責是「唯一性（Uniqueness）」以防止批次預先計算；真正用來大幅拖慢攻擊者離線暴力猜測速度的，是專門設計的慢速密碼雜湊演算法（如 Argon2id 與 bcrypt）。
-->
---
<!-- header: '2.4 雜湊、HMAC 與密碼儲存' -->

## 現代密碼雜湊演算法比較：Argon2id vs. bcrypt vs. SHA-256

專用密碼雜湊函數（Password Hashing / KDF）刻意設計為「<strong>運算慢、耗資源、可隨硬體進步調升難度</strong>」：

| 演算法 | 抗 GPU / ASIC 能力 | 核心特色與設計原理 | OWASP 實務建議 |
| :--- | :--- | :--- | :--- |
| **Argon2id** | ⭐⭐⭐ **最強（記憶體困難）** | 2015 密碼雜湊競賽冠軍，同時消耗大量 **RAM + CPU**，混合抗側通道與抗 GPU 破解 | **新系統首選**（OWASP 頭號推薦） |
| **scrypt** | ⭐⭐ 強（記憶體困難） | 需大量記憶體，但參數調整較不直覺 | 無法使用 Argon2id 時的良好替代 |
| **bcrypt** | ⭐⭐ 中強（CPU 困難） | 內建 Salt 與 Cost Factor，但有 **72 bytes 密碼長度上限**且較不抗 FPGA | 既有成熟系統廣泛採用，依然安全 |
| **PBKDF2** | ⭐ 偏弱（易遭 GPU 加速） | 單純重複計算數十萬次 HMAC-SHA256 | 僅於需符合特定舊法規（FIPS-140）時使用 |
| **單次 SHA-256** | ❌ **極弱** | 專為高速運算設計，完全不適合存密碼 | **嚴禁用於使用者密碼儲存** |

<!--
驗證密碼時，伺服器只需跑一次 Argon2id（約 100–300 毫秒），對合法登入體驗毫無影響；但對企圖暴力猜測 10 億組密碼的攻擊者而言，耗費的記憶體與算力成本卻會暴增百萬倍。
-->
---
<!-- header: '2.5 數位簽章與 PKI 憑證鏈' -->

## 數位簽章（Digital Signature）如何保障完整性與不可否認性？

<div style="text-align:center;margin:0.35rem 0 0.75rem 0;">
  <svg viewBox="0 0 820 215" width="790" height="205" xmlns="http://www.w3.org/2000/svg" style="background:#f8fafc;border-radius:12px;border:1px solid #cbd5e1;">
    <defs>
      <marker id="arr-s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
    </defs>
    <!-- Signer side -->
    <rect x="20" y="18" width="355" height="178" rx="12" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.8"/>
    <text x="197" y="40" text-anchor="middle" font-size="14" font-weight="800" fill="#1e3a8a">簽署端（Alice）</text>
    <rect x="36" y="56" width="96" height="44" rx="8" fill="#ffffff" stroke="#64748b"/>
    <text x="84" y="83" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">原始文件 M</text>
    <line x1="132" y1="78" x2="162" y2="78" stroke="#334155" stroke-width="2" marker-end="url(#arr-s)"/>
    <rect x="166" y="56" width="84" height="44" rx="8" fill="#dbeafe" stroke="#2563eb"/>
    <text x="208" y="83" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">SHA-256</text>
    <line x1="250" y1="78" x2="278" y2="78" stroke="#334155" stroke-width="2" marker-end="url(#arr-s)"/>
    <rect x="282" y="56" width="78" height="44" rx="8" fill="#fef3c7" stroke="#d97706"/>
    <text x="321" y="75" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">私鑰簽章</text>
    <text x="321" y="92" text-anchor="middle" font-size="11" fill="#b45309">Sign(H)</text>
    <text x="197" y="138" text-anchor="middle" font-size="12" fill="#334155">傳送：原始文件 M ＋ 數位簽章 S</text>
    <text x="197" y="160" text-anchor="middle" font-size="11" fill="#475569">（私鑰僅 Alice 持有 ➔ 具備不可否認性）</text>
    <!-- Middle arrow -->
    <line x1="378" y1="107" x2="436" y2="107" stroke="#1d4ed8" stroke-width="3" marker-end="url(#arr-s)"/>
    <text x="407" y="96" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8">M + S</text>
    <!-- Verifier side -->
    <rect x="442" y="18" width="358" height="178" rx="12" fill="#f0fdf4" stroke="#16a34a" stroke-width="1.8"/>
    <text x="621" y="40" text-anchor="middle" font-size="14" font-weight="800" fill="#166534">驗證端（Bob）</text>
    <rect x="458" y="54" width="126" height="40" rx="8" fill="#ffffff" stroke="#64748b"/>
    <text x="521" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">重算 H1 = SHA-256(M)</text>
    <rect x="458" y="106" width="126" height="40" rx="8" fill="#dcfce7" stroke="#16a34a"/>
    <text x="521" y="131" text-anchor="middle" font-size="12" font-weight="700" fill="#166534">以 Alice 公鑰驗證 S</text>
    <line x1="584" y1="74" x2="628" y2="96" stroke="#334155" stroke-width="2" marker-end="url(#arr-s)"/>
    <line x1="584" y1="126" x2="628" y2="108" stroke="#334155" stroke-width="2" marker-end="url(#arr-s)"/>
    <rect x="634" y="74" width="150" height="54" rx="10" fill="#166534"/>
    <text x="709" y="98" text-anchor="middle" font-size="13" font-weight="800" fill="#ffffff">比對完全一致？</text>
    <text x="709" y="117" text-anchor="middle" font-size="11" fill="#bbf7d0">✅ 完整未竄改且為真</text>
    <text x="621" y="176" text-anchor="middle" font-size="11" fill="#166534">先雜湊再簽章（Hash-then-Sign）：兼顧高速與任意文件長度</text>
  </svg>
</div>

- **核心特性**：數位簽章提供**完整性**、**來源鑑別**與**不可否認性**，但**不提供機密性**（文件 `M` 本身仍是明文；若需保密須另行加密）。

<!--
代表性數位簽章演算法包含 RSA-PSS、ECDSA（P-256）與 EdDSA（Ed25519）；在電子公文、軟體安裝包簽章、Git Commit 簽章與區塊鏈交易皆為核心機制。
-->
---
<!-- header: '2.5 數位簽章與 PKI 憑證鏈' -->

## PKI 公鑰基礎建設與 X.509 憑證信任鏈

非對稱密碼學有個關鍵前提：**「我怎麼確定收到的公鑰真的屬於 `bank.com`，而不是中間人偽造的？」**

- **X.509 數位憑證**：由受信任的<strong>憑證機構（CA）</strong>以私鑰簽發的電子身分證，綁定「網域名稱（SAN）＋ 網站公鑰 ＋ 有效期限 ＋ CA 數位簽章」。
- **三層憑證信任鏈（Chain of Trust）**：
  1. **根憑證（Root CA）**：離線保存於最高等級硬體金庫（HSM），其公鑰預先內建於作業系統與瀏覽器的信任清單（Trust Store）。
  2. **中繼憑證（Intermediate CA）**：由 Root CA 簽發，負責日常簽發網站憑證，隔離 Root CA 風險。
  3. **終端憑證（Leaf / Server Cert）**：安裝在網站伺服器上，瀏覽器逐層向上驗簽直到信任的 Root CA。

<div class="callout">
<strong>瀏覽器驗證清單：</strong>連線 HTTPS 時，瀏覽器會同時核對 ① 憑證簽章鏈有效、② 仍在效期內、③ 憑證網域（SAN）完全符合網址列、④ 憑證未被撤銷。
</div>

<!--
透過中繼 CA 分層設計，即使某張中繼憑證不幸遭駭客盜用，Root CA 只需撤銷該中繼憑證即可止損，不必強迫全球數十億台裝置緊急更新作業系統的 Root Trust Store。
-->
---
<!-- header: '2.5 數位簽章與 PKI 憑證鏈' -->

## 憑證生命週期治理：CT、OCSP 與 Let's Encrypt

- **憑證透明度（Certificate Transparency, CT）**：
  - 所有公開信任的 CA 簽發憑證時，必須同步將紀錄寫入全球公開、僅可附加（Append-only）的 **CT Log**。
  - 網域管理者可即時監控是否有人惡意或誤發自家網域的假憑證，徹底防範「流氓 CA」暗中發證。
- **憑證撤銷檢查（CRL vs. OCSP Stapling）**：
  - 若網站私鑰外洩，須於到期前提前撤銷憑證。傳統線上查詢（OCSP）會拖慢連線並洩漏瀏覽隱私；現代改採 **OCSP Stapling**，由網站伺服器定期向 CA 取得已簽章的有效證明並隨 TLS 握手一併附上。
- **Let's Encrypt 與 ACME 自動化**：
  - 透過 **ACME 協定**自動化驗證網域所有權並簽發免費憑證，推動短效期憑證（90 天甚至朝 47 天邁進）與全自動續期，大幅降低憑證過期斷線與私鑰長期暴露風險。

<!--
短效期憑證結合自動化續期（如 Certbot、cert-manager）已成現代雲原生標配：憑證效期越短，私鑰外洩後的影響視窗越小，也能逐步減輕對複雜撤銷機制的依賴。
-->
---
<!-- header: '2.6 TLS 1.3 與前向保密' -->

## 現代 HTTPS 的心臟：TLS 1.3 1-RTT 握手流程

<div style="text-align:center;margin:0.2rem 0 0.6rem 0;">
  <svg viewBox="0 0 820 218" width="790" height="210" xmlns="http://www.w3.org/2000/svg" style="background:#f8fafc;border-radius:12px;border:1px solid #cbd5e1;">
    <defs>
      <marker id="arr-r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1d4ed8"/>
      </marker>
      <marker id="arr-l" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#0f766e"/>
      </marker>
    </defs>
    <!-- Client & Server headers -->
    <rect x="34" y="14" width="140" height="34" rx="8" fill="#1e3a8a"/>
    <text x="104" y="36" text-anchor="middle" font-size="13" font-weight="800" fill="#ffffff">用戶端（瀏覽器）</text>
    <rect x="646" y="14" width="140" height="34" rx="8" fill="#115e59"/>
    <text x="716" y="36" text-anchor="middle" font-size="13" font-weight="800" fill="#ffffff">伺服器（HTTPS）</text>
    <line x1="104" y1="48" x2="104" y2="204" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,4"/>
    <line x1="716" y1="48" x2="716" y2="204" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,4"/>
    <!-- Step 1 -->
    <line x1="108" y1="74" x2="708" y2="74" stroke="#1d4ed8" stroke-width="2.4" marker-end="url(#arr-r)"/>
    <text x="410" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">1. ClientHello ＋ 支援加密套件 ＋ ECDHE 臨時公鑰（Key Share）</text>
    <!-- Step 2 -->
    <line x1="712" y1="118" x2="112" y2="118" stroke="#0f766e" stroke-width="2.4" marker-end="url(#arr-l)"/>
    <text x="410" y="108" text-anchor="middle" font-size="12" font-weight="700" fill="#115e59">2. ServerHello ＋ 伺服器臨時公鑰 ＋ { X.509 憑證 ＋ 私鑰簽章 ＋ Finished }</text>
    <text x="410" y="133" text-anchor="middle" font-size="11" fill="#475569">（雙方已算出共享會談金鑰；花括號內訊息皆已即時加密！）</text>
    <!-- Step 3 -->
    <line x1="108" y1="168" x2="708" y2="168" stroke="#1d4ed8" stroke-width="2.4" marker-end="url(#arr-r)"/>
    <text x="410" y="160" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">3. { Finished } ＋ { HTTP 請求資料（AES-256-GCM / ChaCha20 加密）}</text>
    <rect x="260" y="182" width="300" height="24" rx="6" fill="#dcfce7" stroke="#16a34a"/>
    <text x="410" y="198" text-anchor="middle" font-size="11.5" font-weight="800" fill="#166534">僅需 1-RTT 即完成握手並開始安全傳輸！</text>
  </svg>
</div>

- **TLS 1.3（RFC 8446）大幅瘦身**：徹底移除不安全的 RSA 靜態金鑰交換、RC4、SHA-1、CBC 模式與壓縮功能，只保留現代 AEAD 加密套件。

<!--
TLS 1.3 也支援 0-RTT Early Data 恢復連線，但因 0-RTT 資料缺乏抗重放攻擊（Replay Attack）保障，實務上僅允許用於冪等（Idempotent）的唯讀 GET 請求，絕不可用於轉帳或下單。
-->
---
<!-- header: '2.6 TLS 1.3 與前向保密' -->

## 前向保密（Perfect Forward Secrecy, PFS）與 ECDHE

- **舊版靜態 RSA 金鑰交換的致命弱點**：
  - 過去若攻擊者持續竊聽並錄存網路加密封包，只要幾年後設法偷到網站的**長期 RSA 私鑰**，就能把過去數年錄下的所有歷史連線全部解開！
- **TLS 1.3 強制導入 ECDHE（臨時橢圓曲線迪菲–赫爾曼）**：
  - 每一次新連線，雙方都各自臨時產生一對<strong>一次性金鑰（Ephemeral Keys）</strong>來協商會談金鑰，連線結束即徹底銷毀記憶體中的臨時私鑰。
  - 網站的長期私鑰**只負責簽章證明身分**，完全不參與會談金鑰的加密計算。
- **PFS 的安全保證**：即使伺服器長期私鑰未來某天外洩，攻擊者也**無法回溯解密**任何過去錄存的歷史加密流量！

<div class="callout">
<strong>一句話看懂 HTTPS：</strong>透過 <strong>PKI 憑證</strong>確認網站真偽 ➔ 以 <strong>ECDHE</strong> 協商具前向保密的一次性金鑰 ➔ 再用 <strong>AES-256-GCM</strong> 高速加解密所有網頁資料。
</div>

<!--
「先竊取、後解密（Harvest Now, Decrypt Later）」是國家級威脅最常使用的手法：PFS 抵禦了長期私鑰外洩的回溯風險，但面對未來量子電腦對 ECDHE 的威脅，則需進一步導入後量子密碼（PQC）。
-->
---
<!-- header: '2.7 量子衝擊與 PQC 遷移' -->

## 跨課程連結：量子威脅與後量子密碼（PQC）遷移

呼應 **[⚛️ 量子電腦課程 Ch 03 & Ch 05](../../../Quantum/index.html)**，資安架構師須區分不同密碼原語的抗量子能力：

| 密碼類型 | 代表演算法 | 面對容錯量子電腦的命運 | 資安架構師的因應對策 |
| :--- | :--- | :--- | :--- |
| **對稱加密** | AES-128 / AES-256 | Grover 演算法使搜尋強度減半 | 全面採用 **AES-256** 即具充裕量子安全邊際 |
| **密碼雜湊** | SHA-256 / SHA-384 | 量子搜尋略降碰撞與原像難度 | 採用 **SHA-256 / SHA-384** 維持足夠強度 |
| **非對稱加密與簽章** | RSA、ECDHE、ECDSA | **遭 Shor 演算法多項式時間徹底攻破** | 導入 **NIST FIPS 203 (ML-KEM)** 與 **FIPS 204 (ML-DSA)** |

- **企業立即行動三步驟**：
  1. **盤點 CBOM（Cryptography Bill of Materials）**：建立密碼物料清單，找出所有系統與微服務仍在使用的舊演算法與憑證。
  2. **建構密碼敏捷性（Crypto-Agility）**：將加密演算法抽離為可組態模組，避免寫死演算法導致日後升級癱瘓。
  3. **導入混合金鑰交換（Hybrid Key Exchange）**：如 Chrome 與 Cloudflare 已啟用的 **X25519 + ML-KEM-768**，同時防範古典與量子威脅。

<!--
NIST 於 2024 年 8 月正式發布首批後量子密碼標準（FIPS 203 ML-KEM、FIPS 204 ML-DSA、FIPS 205 SLH-DSA），基於晶格數學問題（Lattice-based），能在現行古典電腦上高速運作。
-->
---
<!-- header: '2.8 常見疑問與易混淆觀念 Q&A' -->

## 常見疑問與易混淆觀念 Q&A（一）：編碼、加密與雜湊

<div style="background:#ffffff;border:1.5px solid #cbd5e1;border-left:5px solid #0f766e;border-radius:10px;padding:10px 16px;margin-bottom:10px;">
  <div style="font-weight:800;color:#0f766e;margin-bottom:4px;">Q1：Base64 編碼（Encoding）、加密（Encryption）與雜湊（Hash）到底差在哪？</div>
  <div style="font-size:0.88em;color:#1e293b;"><strong>答：</strong>三者目的截然不同，<strong>只有加密是為了保密，編碼完全不具任何安全性！</strong></div>
</div>

| 比較維度 | 編碼（Encoding） | 加密（Encryption） | 雜湊（Hashing） |
| :--- | :--- | :--- | :--- |
| **核心目的** | **格式轉換**，方便跨系統安全傳輸 | **保護機密性**，防止未授權偷看 | **產生唯一指紋**，驗證完整性或存密碼 |
| **是否可逆** | ✅ **完全可逆**（人人皆可解碼） | ✅ **憑金鑰可逆**（無金鑰不可解） | ❌ **不可逆**（單向函數） |
| **是否需金鑰** | 不需要 | **必須使用金鑰** | 一般雜湊不需（HMAC 才需） |
| **代表範例** | Base64、URL Encoding、UTF-8 | AES-256-GCM、ChaCha20、RSA | SHA-256、SHA-3、Argon2id |

<!--
實務中最常見的初學者錯誤就是「把敏感 Token 或密碼做 Base64 就以為加密了」——JWT 的 Payload 就是 Base64Url 編碼，任何人貼到解碼網站都能一秒看光所有內容。
-->
---
<!-- header: '2.8 常見疑問與易混淆觀念 Q&A' -->

## 常見疑問與易混淆觀念 Q&A（二）：公鑰與私鑰方向怎麼記？

<div style="background:#ffffff;border:1.5px solid #cbd5e1;border-left:5px solid #0284c7;border-radius:10px;padding:11px 16px;margin-bottom:12px;">
  <div style="font-weight:800;color:#0369a1;margin-bottom:4px;">Q2：公鑰加密 vs. 數位簽章，每次都搞混該用誰的公鑰、誰的私鑰，有口訣嗎？</div>
  <div style="font-size:0.9em;color:#1e293b;"><strong>答：</strong>記住一句黃金口訣——<strong>「誰要保密就用誰的公鑰鎖；誰要擔保就用誰的私鑰簽！」</strong></div>
</div>

| 應用目標 | 使用哪把金鑰操作？ | 驗證／解開使用哪把金鑰？ | 達成的安全屬性 |
| :--- | :--- | :--- | :--- |
| **公鑰加密（保密傳訊）** | **接收者（Bob）的公鑰**加密 | **接收者（Bob）的私鑰**解密 | **機密性**（只有 Bob 解得開） |
| **數位簽章（身分背書）** | **簽署者（Alice）的私鑰**簽章 | **簽署者（Alice）的公鑰**驗證 | **完整性 ＋ 不可否認性**（只有 Alice 簽得出來） |

<div class="callout">
<strong>物理比喻：</strong>公鑰就像打開的「掛鎖」可以到處發給別人（讓別人把信鎖起來寄給你）；私鑰就像「親筆印鑑」永遠鎖在自己保險箱裡（蓋下去就代表你本人擔保）。
</div>

<!--
切記：用私鑰「加密」文件本身無法保密，因為公鑰是公開的、全天下都能解開；私鑰操作的真正意義在於證明「這份簽章必定出自私鑰持有者本人」。
-->
---
<!-- header: '2.8 常見疑問與易混淆觀念 Q&A' -->

## 常見疑問與易混淆觀念 Q&A（三）：HTTPS 綠鎖頭迷思破解

<div style="background:#ffffff;border:1.5px solid #cbd5e1;border-left:5px solid #dc2626;border-radius:10px;padding:11px 16px;margin-bottom:12px;">
  <div style="font-weight:800;color:#b91c1c;margin-bottom:4px;">Q3：瀏覽器網址列顯示 HTTPS 鎖頭圖示，就代表這個網站絕對安全、不是詐騙釣魚網站嗎？</div>
  <div style="font-size:0.9em;color:#1e293b;"><strong>答：</strong><strong>大錯特錯！</strong>HTTPS 憑證只保證兩件事：① <strong>你與該網域之間的傳輸過程是加密防竊聽的</strong>；② <strong>對方確實擁有該網域的控制權</strong>。駭客只要註冊假網域（如 <code>paypa1-login.com</code>）並免費申請 Let's Encrypt 憑證，釣魚網站照樣會有合法的 HTTPS 鎖頭！</div>
</div>

<div style="background:#ffffff;border:1.5px solid #cbd5e1;border-left:5px solid #0f766e;border-radius:10px;padding:11px 16px;">
  <div style="font-weight:800;color:#0f766e;margin-bottom:4px;">Q4：既然 HTTPS 已經加密了，為什麼網站後端還要防 SQL 注入或 XSS？</div>
  <div style="font-size:0.9em;color:#1e293b;"><strong>答：</strong>HTTPS 保護的是「<strong>傳輸通道（Data in Transit）</strong>」，就像裝甲運鈔車保護信件不被中途攔截；但如果信件裡面本來就裝著炸彈（惡意 SQL 語句），伺服器安全解密後照樣會引爆！</div>
</div>

<!--
正因為大眾常誤把鎖頭當成「網站可信徽章」，Chrome 等主流瀏覽器近年已將鎖頭改為中性的「網站設定調整圖示」，並改以明確警示「不安全（HTTP）」來提醒缺乏加密的連線。
-->
---
<!-- header: '2.9 觀念檢測與填空複習' -->

### 觀念檢測：密碼儲存最佳實務 (CCQ 1)

<div class="ccq-box" data-answer="C" data-explain="資料庫儲存使用者密碼時，應為每位使用者搭配唯一隨機 Salt，並使用具記憶體消耗與可調計算成本的專用密碼雜湊函數（如 Argon2id 或 bcrypt），以抵禦彩虹表與 GPU 高速暴力破解。">

**某新創團隊正在設計會員登入系統的資料庫，關於「使用者密碼儲存」的作法，下列哪一項最符合現代資安最佳實務？**

- **A.** 使用 AES-256 對稱加密把所有密碼存進資料庫，方便客服在用戶忘記密碼時解密告知。
- **B.** 直接對明文密碼計算單次 SHA-256 雜湊值後儲存，因為 SHA-256 運算速度快且不可逆。
- **C.** 為每位使用者產生獨立隨機鹽值（Salt），再透過 Argon2id 或 bcrypt 計算雜湊後儲存。
- **D.** 將所有使用者密碼加上同一組全站固定的隱藏字串後，改用 MD5 雜湊以節省儲存空間。

</div>

<!--
客服人員絕不應能看到使用者的明文密碼；忘記密碼流程應透過有時效性、一次性隨機 Token 的重設連結處理，而非寄送原密碼。
-->
---
<!-- header: '2.9 觀念檢測與填空複習' -->

### 觀念檢測：數位簽章與金鑰方向辨析 (CCQ 2)

<div class="ccq-box" data-answer="B" data-explain="數位簽章的目的是證明文件出自 Alice 且未被竄改，因此必須由簽署者 Alice 以只有自己持有的「Alice 私鑰」對文件雜湊值簽署，驗證者 Bob 再以公開的「Alice 公鑰」驗證。">

**Alice 欲傳送一份電子採購合約給 Bob，希望讓 Bob 能確信合約確實由 Alice 簽發且傳輸途中未被任何人竄改。進行數位簽章時，雙方應如何正確使用金鑰？**

- **A.** Alice 使用 Bob 的公鑰對合約雜湊值簽章，Bob 收到後使用自己的私鑰進行驗證。
- **B.** Alice 使用自己的私鑰對合約雜湊值簽章，Bob 收到後使用 Alice 的公鑰進行驗證。
- **C.** Alice 使用自己的公鑰對合約雜湊值簽章，Bob 收到後使用 Alice 的私鑰進行驗證。
- **D.** Alice 使用雙方的對稱金鑰對合約進行 Base64 編碼，Bob 收到後再進行反向解碼。

</div>

<!--
若合約同時需要「保密」與「不可否認性」，實務上會先用 Alice 私鑰簽章，再以混合加密（臨時 AES 金鑰 ＋ Bob 公鑰加密該金鑰）保護整份文件與簽章。
-->
---
<!-- header: '2.9 觀念檢測與填空複習' -->

### 觀念檢測：TLS 1.3 前向保密與後量子對策 (CCQ 3)

<div class="ccq-box" data-answer="D" data-explain="前向保密（PFS）透過 ECDHE 為每次連線協商一次性會談金鑰並在連線結束後銷毀，因此即便伺服器長期私鑰日後遭竊，歷史錄存的加密流量依然無法被回溯解密。">

**TLS 1.3 強制採用 ECDHE 臨時金鑰交換以實現「前向保密（Perfect Forward Secrecy, PFS）」。這項機制最核心的安全保障為何？**

- **A.** 確保瀏覽器連線到釣魚網站時，憑證機構會自動在背景封鎖對方的伺服器 IP 位址。
- **B.** 確保資料傳輸完全不需使用對稱加密演算法，改由橢圓曲線直接加密所有網頁內容。
- **C.** 確保網路封包在傳輸過程中即使完全不經過任何驗證，也能自動免疫量子電腦破解。
- **D.** 確保即使網站長期私鑰未來外洩，攻擊者仍無法回溯解密過去錄存的歷史加密流量。

</div>

<!--
若要進一步防禦未來容錯量子電腦對 ECDHE 的「先竊取、後解密」威脅，現代瀏覽器與伺服器已開始部署 X25519 + ML-KEM 混合後量子金鑰交換。
-->
---
<!-- header: '2.9 觀念檢測與填空複習' -->

## 第二單元：核心名詞填空複習與單元銜接

- **互動填空複習**（點擊藍色底線揭曉答案）：
  1. 主張「密碼系統即使演算法完全公開，只要金鑰保密就應安全」的鐵律稱為 <span class="quiz-blank" data-answer="柯克霍夫原則（Kerckhoffs's Principle）">點擊顯示答案</span>。
  2. 同時提供資料機密性與密文完整性驗證的對稱加密模式（如 AES-GCM）稱為 <span class="quiz-blank" data-answer="驗證加密（AEAD）">點擊顯示答案</span>。
  3. 即使伺服器長期私鑰未來外洩，歷史錄存的加密連線仍無法被回溯解密的特性稱為 <span class="quiz-blank" data-answer="前向保密（Perfect Forward Secrecy, PFS）">點擊顯示答案</span>。
  4. 盤點企業所有系統使用之演算法與憑證、以利後量子密碼遷移的清單稱為 <span class="quiz-blank" data-answer="CBOM（密碼物料清單）">點擊顯示答案</span>。

<div class="callout">
<strong>下一單元預告（Ch 03 Web 與應用程式安全）：</strong>即使傳輸層已全線加密（TLS 1.3），絕大多數資料外洩仍發生在應用程式層！接下來我們將拆解 OWASP Top 10、SQLi / XSS / CSRF / SSRF、OAuth 2.0 / JWT 與 SSDLC。
</div>

<!--
密碼學解決了傳輸與儲存的數學防護，但應用程式邏輯漏洞（如授權繞過、注入攻擊）發生在合法解密之後，這正是第三單元 Web 與應用程式安全的戰場。
-->
