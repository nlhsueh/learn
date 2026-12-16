/* nlh-learn Python Interactive Flowing SVG Concept Diagrams (Ch 02 - Ch 05) */
(function () {
  const SVG_NS = 'http://www.w3.org/2000/svg';

  function mountAll() {
    document.querySelectorAll('.py-diag-host[data-diagram]').forEach((host) => {
      const id = host.getAttribute('data-diagram');
      const builder = DIAGRAMS[id];
      if (!builder || host.dataset.mounted === '1') return;
      host.dataset.mounted = '1';
      builder(host);
    });
  }

  let zoomModal = null;
  function openDiagZoom(diagId, title) {
    if (!zoomModal) {
      zoomModal = document.createElement('div');
      zoomModal.className = 'py-modal-backdrop';
      zoomModal.innerHTML = `
        <div class="py-modal-card py-diag-modal-card" style="max-width:780px;" role="dialog" aria-modal="true">
          <div class="py-modal-head">
            <h3 id="diagZoomTitle">✨ 互動圖解</h3>
            <button type="button" class="py-modal-close" aria-label="關閉">✕</button>
          </div>
          <div class="py-modal-body" id="diagZoomBody"></div>
        </div>
      `;
      document.body.appendChild(zoomModal);
      const closeZoom = () => zoomModal.classList.remove('open');
      zoomModal.querySelector('.py-modal-close').addEventListener('click', closeZoom);
      zoomModal.addEventListener('click', (e) => { if (e.target === zoomModal) closeZoom(); });
      document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && zoomModal.classList.contains('open')) {
          e.stopImmediatePropagation();
          closeZoom();
        }
      }, true);
    }
    zoomModal.querySelector('#diagZoomTitle').textContent = '✨ 互動圖解：' + title;
    const body = zoomModal.querySelector('#diagZoomBody');
    body.innerHTML = '';
    const host = document.createElement('div');
    host.className = 'py-diag-host';
    host.setAttribute('data-diagram', diagId);
    host.dataset.inModal = '1';
    body.appendChild(host);
    if (DIAGRAMS[diagId]) DIAGRAMS[diagId](host);
    zoomModal.classList.add('open');
  }

  function shell(host, title, controlsHtml, svgHtml, caption) {
    const diagId = host.getAttribute('data-diagram') || '';
    const zoomBtn = host.dataset.inModal === '1'
      ? ''
      : `<button type="button" class="py-diag-zoom-btn" title="放大檢視互動圖解">⛶ 放大</button>`;
    host.innerHTML = `
      <div class="py-diag-card">
        <div class="py-diag-head">
          <span class="py-diag-title">✨ 互動圖解：${title}</span>
          <div class="py-diag-ctrls">${controlsHtml}${zoomBtn}</div>
        </div>
        <div class="py-diag-stage">${svgHtml}</div>
        <div class="py-diag-cap">${caption || ''}</div>
      </div>
    `;
    const zb = host.querySelector('.py-diag-zoom-btn');
    if (zb) {
      zb.addEventListener('click', (e) => {
        e.stopPropagation();
        openDiagZoom(diagId, title);
      });
    }
    return {
      stage: host.querySelector('.py-diag-stage'),
      cap: host.querySelector('.py-diag-cap'),
      ctrls: host.querySelector('.py-diag-ctrls')
    };
  }

  const DIAGRAMS = {
    /* ================= CH 02: BASICS ================= */
    ch02_labels(host) {
      const steps = [
        {
          label: '1. a = 1000',
          cap: '在記憶體建立整數物件 1000，把標籤 a 貼上去。',
          svg: `<svg viewBox="0 0 480 145" width="100%" height="142">
            <defs><marker id="da1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 1L10 5L0 9z" fill="#0f766e"/></marker></defs>
            <rect x="20" y="22" width="84" height="36" rx="8" fill="#ccfbf1" stroke="#0f766e" stroke-width="2.2"/>
            <text x="62" y="45" text-anchor="middle" font-size="14" font-weight="800" fill="#115e59" font-family="JetBrains Mono,monospace">a</text>
            <path d="M 106 40 C 170 40, 200 40, 266 40" fill="none" stroke="#0f766e" stroke-width="3" class="flow-dash" marker-end="url(#da1)"/>
            <rect x="274" y="16" width="176" height="48" rx="12" fill="#f0fdfa" stroke="#0f766e" stroke-width="2.4"/>
            <text x="362" y="38" text-anchor="middle" font-size="14" font-weight="800" fill="#0f172a" font-family="JetBrains Mono,monospace">int (1000)</text>
            <text x="362" y="55" text-anchor="middle" font-size="10.5" fill="#0f766e" font-weight="700">refcount = 1</text>
          </svg>`
        },
        {
          label: '2. b = a',
          cap: '沒有複製盒子！標籤 b 也貼到「同一個」1000 物件（id(a) == id(b)）。',
          svg: `<svg viewBox="0 0 480 145" width="100%" height="142">
            <defs><marker id="da2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 1L10 5L0 9z" fill="#4f46e5"/></marker></defs>
            <rect x="20" y="18" width="84" height="36" rx="8" fill="#ccfbf1" stroke="#0f766e" stroke-width="2.2"/>
            <text x="62" y="41" text-anchor="middle" font-size="14" font-weight="800" fill="#115e59" font-family="JetBrains Mono,monospace">a</text>
            <rect x="20" y="82" width="84" height="36" rx="8" fill="#e0e7ff" stroke="#4f46e5" stroke-width="2.2"/>
            <text x="62" y="105" text-anchor="middle" font-size="14" font-weight="800" fill="#3730a3" font-family="JetBrains Mono,monospace">b</text>
            <path d="M 106 36 C 175 36, 200 36, 266 36" fill="none" stroke="#0f766e" stroke-width="2.6"/>
            <path d="M 106 100 C 185 100, 205 56, 266 48" fill="none" stroke="#4f46e5" stroke-width="3" class="flow-dash" marker-end="url(#da2)"/>
            <rect x="274" y="16" width="176" height="52" rx="12" fill="#eef2ff" stroke="#4f46e5" stroke-width="2.6"/>
            <text x="362" y="39" text-anchor="middle" font-size="14" font-weight="800" fill="#0f172a" font-family="JetBrains Mono,monospace">int (1000)</text>
            <text x="362" y="57" text-anchor="middle" font-size="10.5" fill="#4f46e5" font-weight="800">共享參考！id(a) == id(b)</text>
          </svg>`
        },
        {
          label: "3. a = 'Python'",
          cap: "標籤 a 撕下來改貼到新字串 'Python'，標籤 b 仍穩穩指著 1000！",
          svg: `<svg viewBox="0 0 480 145" width="100%" height="142">
            <defs>
              <marker id="da3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 1L10 5L0 9z" fill="#d97706"/></marker>
              <marker id="da3b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 1L10 5L0 9z" fill="#4f46e5"/></marker>
            </defs>
            <rect x="20" y="18" width="84" height="36" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="2.2"/>
            <text x="62" y="41" text-anchor="middle" font-size="14" font-weight="800" fill="#92400e" font-family="JetBrains Mono,monospace">a</text>
            <rect x="20" y="84" width="84" height="36" rx="8" fill="#e0e7ff" stroke="#4f46e5" stroke-width="2.2"/>
            <text x="62" y="107" text-anchor="middle" font-size="14" font-weight="800" fill="#3730a3" font-family="JetBrains Mono,monospace">b</text>
            <path d="M 106 36 C 180 36, 195 102, 266 102" fill="none" stroke="#d97706" stroke-width="3" class="flow-dash" marker-end="url(#da3)"/>
            <path d="M 106 102 C 180 102, 195 36, 266 36" fill="none" stroke="#4f46e5" stroke-width="2.4" marker-end="url(#da3b)"/>
            <rect x="274" y="14" width="176" height="44" rx="11" fill="#eef2ff" stroke="#4f46e5" stroke-width="2"/>
            <text x="362" y="41" text-anchor="middle" font-size="13.5" font-weight="800" fill="#0f172a" font-family="JetBrains Mono,monospace">int (1000) ← b 不變</text>
            <rect x="274" y="80" width="176" height="46" rx="11" fill="#fffbeb" stroke="#d97706" stroke-width="2.4"/>
            <text x="362" y="108" text-anchor="middle" font-size="13.5" font-weight="800" fill="#92400e" font-family="JetBrains Mono,monospace">str ('Python') ← 新物件</text>
          </svg>`
        }
      ];
      let cur = 0;
      const btns = steps.map((s, i) => `<button type="button" class="diag-btn${i === 0 ? ' active' : ''}" data-idx="${i}">${s.label}</button>`).join('');
      const ui = shell(host, '變數貼標籤流動模型', btns, steps[0].svg, steps[0].cap);
      ui.ctrls.addEventListener('click', (e) => {
        const b = e.target.closest('[data-idx]');
        if (!b) return;
        cur = parseInt(b.dataset.idx, 10);
        ui.ctrls.querySelectorAll('.diag-btn').forEach((x, i) => x.classList.toggle('active', i === cur));
        ui.stage.innerHTML = steps[cur].svg;
        ui.cap.textContent = steps[cur].cap;
      });
    },

    ch02_slicing(host) {
      const chars = ['P', 'Y', 'T', 'H', 'O', 'N', '!'];
      const presets = [
        { label: 's[1:5]', picks: [1, 2, 3, 4], desc: "從索引 1 ('Y') 取到 4（不含 5）→ 'YTHO'" },
        { label: 's[-3:]', picks: [4, 5, 6], desc: "從倒數第 3 格 (-3) 取到尾端 → 'ON!'" },
        { label: 's[0:6:2]', picks: [0, 2, 4], desc: "步長 2 跳格取值（0 → 2 → 4）→ 'PTO'" },
        { label: 's[::-1]', picks: [6, 5, 4, 3, 2, 1, 0], desc: "步長 -1 從尾到頭反向流動 → '!NOHTYP'" }
      ];
      function render(p) {
        const pickSet = new Set(p.picks);
        const cells = chars.map((ch, i) => {
          const x = 18 + i * 64;
          const hit = pickSet.has(i);
          const order = p.picks.indexOf(i);
          return `
            <text x="${x + 26}" y="16" text-anchor="middle" font-size="11" font-weight="800" fill="#0f766e" font-family="JetBrains Mono,monospace">${i}</text>
            <rect x="${x}" y="24" width="52" height="44" rx="9" fill="${hit ? '#0f766e' : '#f8fafc'}" stroke="${hit ? '#0f766e' : '#94a3b8'}" stroke-width="2.2"/>
            <text x="${x + 26}" y="52" text-anchor="middle" font-size="18" font-weight="900" fill="${hit ? '#ffffff' : '#334155'}" font-family="JetBrains Mono,monospace">${ch}</text>
            ${hit ? `<circle cx="${x + 44}" cy="32" r="8" fill="#fde047"/><text x="${x + 44}" y="35.5" text-anchor="middle" font-size="9.5" font-weight="900" fill="#0f172a">${order + 1}</text>` : ''}
            <text x="${x + 26}" y="84" text-anchor="middle" font-size="11" font-weight="700" fill="#64748b" font-family="JetBrains Mono,monospace">${i - chars.length}</text>
          `;
        }).join('');
        const res = p.picks.map(i => chars[i]).join('');
        return `<svg viewBox="0 0 480 124" width="100%" height="122">
          ${cells}
          <rect x="18" y="94" width="444" height="24" rx="7" fill="#0f172a"/>
          <text x="240" y="110" text-anchor="middle" font-size="12.5" font-weight="800" fill="#4ade80" font-family="JetBrains Mono,monospace">結果：'${res}'（黃圈數字 = 取出順序）</text>
        </svg>`;
      }
      const btns = presets.map((p, i) => `<button type="button" class="diag-btn${i === 0 ? ' active' : ''}" data-idx="${i}">${p.label}</button>`).join('');
      const ui = shell(host, '字串正負索引與切片流動', btns, render(presets[0]), presets[0].desc);
      ui.ctrls.addEventListener('click', (e) => {
        const b = e.target.closest('[data-idx]');
        if (!b) return;
        const idx = parseInt(b.dataset.idx, 10);
        ui.ctrls.querySelectorAll('.diag-btn').forEach((x, i) => x.classList.toggle('active', i === idx));
        ui.stage.innerHTML = render(presets[idx]);
        ui.cap.textContent = presets[idx].desc;
      });
    },

    ch02_file_stream(host) {
      const modes = [
        {
          label: '✅ for line in f（串流）',
          cap: '每次只流進 1 行到記憶體，讀完即釋放——就算 20GB 大檔也穩穩不爆 RAM！',
          svg: `<svg viewBox="0 0 480 120" width="100%" height="118">
            <rect x="14" y="24" width="112" height="72" rx="10" fill="#f1f5f9" stroke="#334155" stroke-width="2"/>
            <text x="70" y="54" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">💾 2GB 大檔</text>
            <text x="70" y="74" text-anchor="middle" font-size="10.5" fill="#64748b">硬碟檔案</text>
            <line x1="128" y1="60" x2="342" y2="60" stroke="#0f766e" stroke-width="4" class="flow-dash"/>
            <rect x="194" y="42" width="84" height="36" rx="8" fill="#0f766e"/>
            <text x="236" y="64" text-anchor="middle" font-size="11.5" font-weight="800" fill="#fff">每次 1 行</text>
            <rect x="348" y="24" width="118" height="72" rx="10" fill="#dcfce7" stroke="#16a34a" stroke-width="2.2"/>
            <text x="407" y="54" text-anchor="middle" font-size="13" font-weight="800" fill="#15803d">🧠 記憶體</text>
            <text x="407" y="74" text-anchor="middle" font-size="11" font-weight="800" fill="#16a34a">穩定 O(1)</text>
          </svg>`
        },
        {
          label: '❌ f.read()（一次全塞）',
          cap: '把整個 2GB 檔案一口氣倒進記憶體，極容易直接 OOM 記憶體不足當機！',
          svg: `<svg viewBox="0 0 480 120" width="100%" height="118">
            <rect x="14" y="24" width="112" height="72" rx="10" fill="#f1f5f9" stroke="#334155" stroke-width="2"/>
            <text x="70" y="54" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">💾 2GB 大檔</text>
            <text x="70" y="74" text-anchor="middle" font-size="10.5" fill="#64748b">硬碟檔案</text>
            <line x1="128" y1="60" x2="342" y2="60" stroke="#dc2626" stroke-width="14" class="flow-dash"/>
            <rect x="178" y="40" width="114" height="40" rx="8" fill="#dc2626"/>
            <text x="235" y="64" text-anchor="middle" font-size="11.5" font-weight="800" fill="#fff">整份 2GB 灌入</text>
            <rect x="348" y="24" width="118" height="72" rx="10" fill="#fee2e2" stroke="#dc2626" stroke-width="2.6"/>
            <text x="407" y="54" text-anchor="middle" font-size="13" font-weight="800" fill="#991b1b">💥 記憶體爆滿</text>
            <text x="407" y="74" text-anchor="middle" font-size="11" font-weight="800" fill="#dc2626">膨脹 4~6 GB</text>
          </svg>`
        }
      ];
      const btns = modes.map((m, i) => `<button type="button" class="diag-btn${i === 0 ? ' active' : ''}" data-idx="${i}">${m.label}</button>`).join('');
      const ui = shell(host, '串流讀檔 vs 一次全讀', btns, modes[0].svg, modes[0].cap);
      ui.ctrls.addEventListener('click', (e) => {
        const b = e.target.closest('[data-idx]');
        if (!b) return;
        const idx = parseInt(b.dataset.idx, 10);
        ui.ctrls.querySelectorAll('.diag-btn').forEach((x, i) => x.classList.toggle('active', i === idx));
        ui.stage.innerHTML = modes[idx].svg;
        ui.cap.textContent = modes[idx].cap;
      });
    },

    /* ================= CH 03: CONTROL FLOW ================= */
    ch03_if_flow(host) {
      const cases = [
        { score: 95, branch: 0, cap: '95 >= 90 成立！直接走進 A 等第並跳過後面所有 elif / else。' },
        { score: 78, branch: 1, cap: '78 >= 90 不成立 → 流向下一關 78 >= 75 成立！進入 B 等第後離開。' },
        { score: 52, branch: 2, cap: '前面兩個條件都不成立 → 最後流進 else 保底分支（加油）。' }
      ];
      function render(c) {
        const b0 = c.branch === 0, b1 = c.branch === 1, b2 = c.branch === 2;
        return `<svg viewBox="0 0 480 132" width="100%" height="130">
          <rect x="12" y="46" width="84" height="40" rx="20" fill="#0f172a"/>
          <text x="54" y="71" text-anchor="middle" font-size="13" font-weight="800" fill="#fde047" font-family="JetBrains Mono,monospace">score=${c.score}</text>
          <path d="M 96 66 L 146 30" fill="none" stroke="${b0 ? '#0f766e' : '#94a3b8'}" stroke-width="${b0 ? 3.2 : 1.6}" class="${b0 ? 'flow-dash' : ''}"/>
          <path d="M 96 66 L 146 66" fill="none" stroke="${b1 ? '#0f766e' : '#94a3b8'}" stroke-width="${b1 ? 3.2 : 1.6}" class="${b1 ? 'flow-dash' : ''}"/>
          <path d="M 96 66 L 146 102" fill="none" stroke="${b2 ? '#d97706' : '#94a3b8'}" stroke-width="${b2 ? 3.2 : 1.6}" class="${b2 ? 'flow-dash' : ''}"/>
          <rect x="148" y="12" width="144" height="32" rx="8" fill="${b0 ? '#ccfbf1' : '#f8fafc'}" stroke="${b0 ? '#0f766e' : '#cbd5e1'}" stroke-width="2"/>
          <text x="220" y="33" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a" font-family="JetBrains Mono,monospace">if score &gt;= 90</text>
          <rect x="148" y="50" width="144" height="32" rx="8" fill="${b1 ? '#ccfbf1' : '#f8fafc'}" stroke="${b1 ? '#0f766e' : '#cbd5e1'}" stroke-width="2"/>
          <text x="220" y="71" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a" font-family="JetBrains Mono,monospace">elif score &gt;= 75</text>
          <rect x="148" y="88" width="144" height="32" rx="8" fill="${b2 ? '#fef3c7' : '#f8fafc'}" stroke="${b2 ? '#d97706' : '#cbd5e1'}" stroke-width="2"/>
          <text x="220" y="109" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a" font-family="JetBrains Mono,monospace">else (保底)</text>
          <line x1="294" y1="${b0 ? 28 : b1 ? 66 : 104}" x2="344" y2="${b0 ? 28 : b1 ? 66 : 104}" stroke="${b2 ? '#d97706' : '#0f766e'}" stroke-width="3" class="flow-dash"/>
          <rect x="348" y="12" width="120" height="32" rx="8" fill="${b0 ? '#0f766e' : '#f1f5f9'}"/><text x="408" y="33" text-anchor="middle" font-size="12.5" font-weight="800" fill="${b0 ? '#fff' : '#94a3b8'}">等級 A 🏆</text>
          <rect x="348" y="50" width="120" height="32" rx="8" fill="${b1 ? '#0f766e' : '#f1f5f9'}"/><text x="408" y="71" text-anchor="middle" font-size="12.5" font-weight="800" fill="${b1 ? '#fff' : '#94a3b8'}">等級 B 👍</text>
          <rect x="348" y="88" width="120" height="32" rx="8" fill="${b2 ? '#d97706' : '#f1f5f9'}"/><text x="408" y="109" text-anchor="middle" font-size="12.5" font-weight="800" fill="${b2 ? '#fff' : '#94a3b8'}">繼續加油 💪</text>
        </svg>`;
      }
      const btns = cases.map((c, i) => `<button type="button" class="diag-btn${i === 0 ? ' active' : ''}" data-idx="${i}">分數 ${c.score}</button>`).join('');
      const ui = shell(host, 'if / elif / else 互斥分流', btns, render(cases[0]), cases[0].cap);
      ui.ctrls.addEventListener('click', (e) => {
        const b = e.target.closest('[data-idx]');
        if (!b) return;
        const idx = parseInt(b.dataset.idx, 10);
        ui.ctrls.querySelectorAll('.diag-btn').forEach((x, i) => x.classList.toggle('active', i === idx));
        ui.stage.innerHTML = render(cases[idx]);
        ui.cap.textContent = cases[idx].cap;
      });
    },

    ch03_short_circuit(host) {
      const cases = [
        {
          label: 'user = None（觸發短路！）',
          cap: '第一關 user 為 False，and 立刻「短路剎車」不執行右邊的 user.is_vip，成功避開當機！',
          svg: `<svg viewBox="0 0 480 112" width="100%" height="110">
            <rect x="14" y="34" width="136" height="44" rx="10" fill="#fee2e2" stroke="#dc2626" stroke-width="2.4"/>
            <text x="82" y="54" text-anchor="middle" font-size="12.5" font-weight="800" fill="#991b1b" font-family="JetBrains Mono,monospace">user (None)</text>
            <text x="82" y="70" text-anchor="middle" font-size="10.5" font-weight="800" fill="#dc2626">Falsy → 立即停止!</text>
            <line x1="152" y1="56" x2="210" y2="56" stroke="#dc2626" stroke-width="3" stroke-dasharray="4 4"/>
            <text x="182" y="46" text-anchor="middle" font-size="14" font-weight="900" fill="#dc2626">⛔</text>
            <rect x="214" y="34" width="144" height="44" rx="10" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="5 3"/>
            <text x="286" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#94a3b8" font-family="JetBrains Mono,monospace">user.is_vip</text>
            <text x="286" y="70" text-anchor="middle" font-size="10" fill="#94a3b8">完全不會被執行</text>
            <rect x="376" y="34" width="90" height="44" rx="10" fill="#0f172a"/>
            <text x="421" y="61" text-anchor="middle" font-size="13" font-weight="800" fill="#fca5a5">回傳 None</text>
          </svg>`
        },
        {
          label: 'user = 會員物件（通過）',
          cap: '第一關為 Truthy，訊號繼續流向第二關檢查 user.is_vip 並回傳 True！',
          svg: `<svg viewBox="0 0 480 112" width="100%" height="110">
            <rect x="14" y="34" width="136" height="44" rx="10" fill="#dcfce7" stroke="#16a34a" stroke-width="2.4"/>
            <text x="82" y="54" text-anchor="middle" font-size="12.5" font-weight="800" fill="#15803d" font-family="JetBrains Mono,monospace">user (存在)</text>
            <text x="82" y="70" text-anchor="middle" font-size="10.5" font-weight="800" fill="#16a34a">Truthy → 放行</text>
            <line x1="152" y1="56" x2="212" y2="56" stroke="#0f766e" stroke-width="3.2" class="flow-dash"/>
            <rect x="214" y="34" width="144" height="44" rx="10" fill="#ccfbf1" stroke="#0f766e" stroke-width="2.4"/>
            <text x="286" y="54" text-anchor="middle" font-size="12.5" font-weight="800" fill="#115e59" font-family="JetBrains Mono,monospace">user.is_vip</text>
            <text x="286" y="70" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0f766e">檢查結果：True</text>
            <line x1="360" y1="56" x2="374" y2="56" stroke="#0f766e" stroke-width="3.2" class="flow-dash"/>
            <rect x="376" y="34" width="90" height="44" rx="10" fill="#0f766e"/>
            <text x="421" y="61" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">回傳 True</text>
          </svg>`
        }
      ];
      const btns = cases.map((c, i) => `<button type="button" class="diag-btn${i === 0 ? ' active' : ''}" data-idx="${i}">${c.label}</button>`).join('');
      const ui = shell(host, '短路求值電流閘門', btns, cases[0].svg, cases[0].cap);
      ui.ctrls.addEventListener('click', (e) => {
        const b = e.target.closest('[data-idx]');
        if (!b) return;
        const idx = parseInt(b.dataset.idx, 10);
        ui.ctrls.querySelectorAll('.diag-btn').forEach((x, i) => x.classList.toggle('active', i === idx));
        ui.stage.innerHTML = cases[idx].svg;
        ui.cap.textContent = cases[idx].cap;
      });
    },

    ch03_for_else(host) {
      const cases = [
        {
          label: '中途觸發 break',
          cap: '找到目標立刻走 break 逃生門離開，直接「略過」else 區塊！',
          svg: `<svg viewBox="0 0 480 124" width="100%" height="122">
            <rect x="16" y="36" width="140" height="50" rx="12" fill="#e0e7ff" stroke="#4f46e5" stroke-width="2.2"/>
            <text x="86" y="58" text-anchor="middle" font-size="13" font-weight="800" fill="#312e81">🔁 for 迴圈搜尋</text>
            <text x="86" y="75" text-anchor="middle" font-size="10.5" fill="#4f46e5">找到目標 → break!</text>
            <path d="M 156 50 C 210 18, 280 18, 344 34" fill="none" stroke="#d97706" stroke-width="3.2" class="flow-dash"/>
            <rect x="346" y="14" width="118" height="38" rx="9" fill="#fef3c7" stroke="#d97706" stroke-width="2.2"/>
            <text x="405" y="38" text-anchor="middle" font-size="12.5" font-weight="800" fill="#92400e">🚪 直接離開！</text>
            <rect x="210" y="76" width="136" height="36" rx="9" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.8" stroke-dasharray="4 3"/>
            <text x="278" y="99" text-anchor="middle" font-size="12" font-weight="700" fill="#94a3b8">else:（被跳過）</text>
          </svg>`
        },
        {
          label: '跑完全程沒 break',
          cap: '整圈找完都沒遇到 break，自然結束後就會「流進 else 區塊」執行收尾！',
          svg: `<svg viewBox="0 0 480 124" width="100%" height="122">
            <rect x="16" y="36" width="140" height="50" rx="12" fill="#ccfbf1" stroke="#0f766e" stroke-width="2.2"/>
            <text x="86" y="58" text-anchor="middle" font-size="13" font-weight="800" fill="#115e59">🔁 for 迴圈跑完</text>
            <text x="86" y="75" text-anchor="middle" font-size="10.5" fill="#0f766e">全程未觸發 break</text>
            <line x1="156" y1="68" x2="208" y2="90" stroke="#0f766e" stroke-width="3.2" class="flow-dash"/>
            <rect x="210" y="72" width="136" height="40" rx="9" fill="#0f766e"/>
            <text x="278" y="97" text-anchor="middle" font-size="12.5" font-weight="800" fill="#fff">✅ 執行 else: !</text>
            <line x1="346" y1="92" x2="378" y2="92" stroke="#0f766e" stroke-width="3" class="flow-dash"/>
            <rect x="380" y="74" width="84" height="36" rx="9" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>
            <text x="422" y="97" text-anchor="middle" font-size="12" font-weight="800" fill="#15803d">結束</text>
          </svg>`
        }
      ];
      const btns = cases.map((c, i) => `<button type="button" class="diag-btn${i === 0 ? ' active' : ''}" data-idx="${i}">${c.label}</button>`).join('');
      const ui = shell(host, 'for ... else 出口流向', btns, cases[0].svg, cases[0].cap);
      ui.ctrls.addEventListener('click', (e) => {
        const b = e.target.closest('[data-idx]');
        if (!b) return;
        const idx = parseInt(b.dataset.idx, 10);
        ui.ctrls.querySelectorAll('.diag-btn').forEach((x, i) => x.classList.toggle('active', i === idx));
        ui.stage.innerHTML = cases[idx].svg;
        ui.cap.textContent = cases[idx].cap;
      });
    },

    /* ================= CH 04: CONTAINERS ================= */
    ch04_list_index(host) {
      const base = ['鮮奶', '蘋果', '雞蛋', '吐司', '優格'];
      const modes = [
        {
          label: '正負索引總覽',
          items: base,
          hl: [0, 4],
          arrow: '第 0 格 = cart[0] = cart[-5] ｜ 最後一格 = cart[4] = cart[-1]',
          cap: '每個元素都有兩組地址：上方是從左數的「正索引 (0, 1, 2…)」，下方是從右數的「負索引 (-1 永遠是最後一項)」！'
        },
        {
          label: '切片 cart[1:4]',
          items: base,
          hl: [1, 2, 3],
          arrow: "切片 [1:4]：從索引 1 取到 3（不含 4）→ ['蘋果', '雞蛋', '吐司']",
          cap: '切片 [start:stop] 採「含頭不含尾」，而且會回傳一份全新清單，完全不會改動原本的 cart！'
        },
        {
          label: "append('茶')",
          items: [...base, '茶'],
          hl: [5],
          arrow: "append('茶') 直接掛在尾端第 5 格，前面所有索引完全不用搬家！",
          cap: 'append() 永遠加在清單最後一格（索引變為 len-1），速度最快也最常用。'
        },
        {
          label: 'pop() 拿走尾端',
          items: base.slice(0, 4),
          hl: [3],
          arrow: "pop() 拿走最後的 '優格'，現在新的最後一格 cart[-1] 變成 '吐司'（索引 3）",
          cap: 'pop() 會把最後一項拿出來交給你，清單長度減 1，原本的倒數第二項變成新的 [-1]！'
        }
      ];
      function render(m) {
        const n = m.items.length;
        const hlSet = new Set(m.hl);
        const slotW = Math.min(76, Math.floor(440 / n) - 8);
        const gap = 8;
        const totalW = n * slotW + (n - 1) * gap;
        const startX = Math.round((520 - totalW) / 2);
        const cells = m.items.map((val, i) => {
          const x = startX + i * (slotW + gap);
          const hit = hlSet.has(i);
          return `
            <text x="${x + slotW / 2}" y="22" text-anchor="middle" font-size="12.5" font-weight="900" fill="${hit ? '#0f766e' : '#475569'}" font-family="JetBrains Mono,monospace">[${i}]</text>
            <line x1="${x + slotW / 2}" y1="27" x2="${x + slotW / 2}" y2="39" stroke="${hit ? '#0f766e' : '#94a3b8'}" stroke-width="${hit ? 2.4 : 1.4}" class="${hit ? 'flow-dash' : ''}"/>
            <rect x="${x}" y="42" width="${slotW}" height="52" rx="10" fill="${hit ? '#0f766e' : '#ffffff'}" stroke="${hit ? '#0f766e' : '#334155'}" stroke-width="2.2"/>
            <text x="${x + slotW / 2}" y="73" text-anchor="middle" font-size="14" font-weight="800" fill="${hit ? '#ffffff' : '#0f172a'}" font-family="Noto Sans TC,sans-serif">${val}</text>
            <line x1="${x + slotW / 2}" y1="96" x2="${x + slotW / 2}" y2="108" stroke="${hit ? '#4f46e5' : '#94a3b8'}" stroke-width="${hit ? 2.2 : 1.3}"/>
            <text x="${x + slotW / 2}" y="124" text-anchor="middle" font-size="12" font-weight="800" fill="${hit ? '#4f46e5' : '#64748b'}" font-family="JetBrains Mono,monospace">[${i - n}]</text>
          `;
        }).join('');
        return `<svg viewBox="0 0 520 166" width="100%" height="164">
          <text x="14" y="22" font-size="10.5" font-weight="800" fill="#0f766e">正索引 →</text>
          <text x="14" y="124" font-size="10.5" font-weight="800" fill="#4f46e5">← 負索引</text>
          ${cells}
          <rect x="16" y="136" width="488" height="24" rx="7" fill="#0f172a"/>
          <text x="260" y="152" text-anchor="middle" font-size="11.5" font-weight="800" fill="#4ade80" font-family="JetBrains Mono,Noto Sans TC,sans-serif">${m.arrow}</text>
        </svg>`;
      }
      const btns = modes.map((m, i) => `<button type="button" class="diag-btn${i === 0 ? ' active' : ''}" data-idx="${i}">${m.label}</button>`).join('');
      const ui = shell(host, 'List 索引、負索引與動態增刪關係圖', btns, render(modes[0]), modes[0].cap);
      ui.ctrls.addEventListener('click', (e) => {
        const b = e.target.closest('[data-idx]');
        if (!b) return;
        const idx = parseInt(b.dataset.idx, 10);
        ui.ctrls.querySelectorAll('.diag-btn').forEach((x, i) => x.classList.toggle('active', i === idx));
        ui.stage.innerHTML = render(modes[idx]);
        ui.cap.textContent = modes[idx].cap;
      });
    },

    ch04_copy(host) {
      const modes = [
        {
          label: '淺拷貝 a.copy()',
          cap: '外層分開了，但內層小清單仍共用！對 a[1] 加餅乾，訊號沿著共享箭頭讓 b[1] 也變了！',
          svg: `<svg viewBox="0 0 480 132" width="100%" height="130">
            <rect x="14" y="14" width="150" height="42" rx="9" fill="#ccfbf1" stroke="#0f766e" stroke-width="2.2"/>
            <text x="89" y="40" text-anchor="middle" font-size="13" font-weight="800" fill="#115e59" font-family="JetBrains Mono,monospace">a = ['阿明', ↗]</text>
            <rect x="14" y="74" width="150" height="42" rx="9" fill="#e0e7ff" stroke="#4f46e5" stroke-width="2.2"/>
            <text x="89" y="100" text-anchor="middle" font-size="13" font-weight="800" fill="#312e81" font-family="JetBrains Mono,monospace">b = ['小美', ↗]</text>
            <path d="M 166 35 C 220 35, 220 64, 266 64" fill="none" stroke="#dc2626" stroke-width="3" class="flow-dash"/>
            <path d="M 166 95 C 220 95, 220 66, 266 66" fill="none" stroke="#dc2626" stroke-width="3" class="flow-dash"/>
            <rect x="270" y="34" width="196" height="62" rx="12" fill="#fee2e2" stroke="#dc2626" stroke-width="2.4"/>
            <text x="368" y="60" text-anchor="middle" font-size="12.5" font-weight="800" fill="#991b1b" font-family="JetBrains Mono,monospace">['咖啡','蛋糕','餅乾']</text>
            <text x="368" y="80" text-anchor="middle" font-size="10.5" font-weight="800" fill="#dc2626">⚠️ 內層共用 → 兩邊一起變！</text>
          </svg>`
        },
        {
          label: '深拷貝 deepcopy()',
          cap: '裡外全部複製成全新獨立物件！改動 a[1] 完全不會影響 b[1]！',
          svg: `<svg viewBox="0 0 480 132" width="100%" height="130">
            <rect x="14" y="14" width="150" height="42" rx="9" fill="#ccfbf1" stroke="#0f766e" stroke-width="2.2"/>
            <text x="89" y="40" text-anchor="middle" font-size="13" font-weight="800" fill="#115e59" font-family="JetBrains Mono,monospace">a = ['阿明', →]</text>
            <rect x="14" y="74" width="150" height="42" rx="9" fill="#e0e7ff" stroke="#4f46e5" stroke-width="2.2"/>
            <text x="89" y="100" text-anchor="middle" font-size="13" font-weight="800" fill="#312e81" font-family="JetBrains Mono,monospace">b = ['小美', →]</text>
            <line x1="166" y1="35" x2="266" y2="35" stroke="#0f766e" stroke-width="3" class="flow-dash"/>
            <line x1="166" y1="95" x2="266" y2="95" stroke="#4f46e5" stroke-width="2.4"/>
            <rect x="270" y="14" width="196" height="42" rx="10" fill="#dcfce7" stroke="#16a34a" stroke-width="2.2"/>
            <text x="368" y="40" text-anchor="middle" font-size="12" font-weight="800" fill="#15803d" font-family="JetBrains Mono,monospace">['咖啡','蛋糕','餅乾']</text>
            <rect x="270" y="74" width="196" height="42" rx="10" fill="#eef2ff" stroke="#4f46e5" stroke-width="2.2"/>
            <text x="368" y="100" text-anchor="middle" font-size="12" font-weight="800" fill="#312e81" font-family="JetBrains Mono,monospace">['咖啡','蛋糕'] ✅ 獨立</text>
          </svg>`
        }
      ];
      const btns = modes.map((m, i) => `<button type="button" class="diag-btn${i === 0 ? ' active' : ''}" data-idx="${i}">${m.label}</button>`).join('');
      const ui = shell(host, '淺拷貝 vs 深拷貝參照流動', btns, modes[0].svg, modes[0].cap);
      ui.ctrls.addEventListener('click', (e) => {
        const b = e.target.closest('[data-idx]');
        if (!b) return;
        const idx = parseInt(b.dataset.idx, 10);
        ui.ctrls.querySelectorAll('.diag-btn').forEach((x, i) => x.classList.toggle('active', i === idx));
        ui.stage.innerHTML = modes[idx].svg;
        ui.cap.textContent = modes[idx].cap;
      });
    },

    ch04_venn(host) {
      const ops = [
        { label: '& 交集', l: false, m: true, r: false, res: "{'宇軒', '雅婷'}", cap: '交集 &：只留下兩天「都有參加」的人。' },
        { label: '| 聯集', l: true, m: true, r: true, res: "{'小美','阿明','宇軒','雅婷','志豪','佩珊'}", cap: '聯集 |：兩天所有名單合併並自動去重。' },
        { label: '- 差集', l: true, m: false, r: false, res: "{'小美', '阿明'}", cap: '差集 day1 - day2：只來第一天、沒來第二天的人。' },
        { label: '^ 對稱差', l: true, m: false, r: true, res: "{'小美','阿明','志豪','佩珊'}", cap: '對稱差 ^：只參加其中一場、沒有兩場全勤的人。' }
      ];
      function render(o) {
        return `<svg viewBox="0 0 480 126" width="100%" height="124">
          <circle cx="178" cy="54" r="44" fill="${o.l ? 'rgba(20,184,166,0.38)' : 'rgba(148,163,184,0.14)'}" stroke="#0f766e" stroke-width="2.4"/>
          <circle cx="242" cy="54" r="44" fill="${o.r ? 'rgba(99,102,241,0.36)' : 'rgba(148,163,184,0.14)'}" stroke="#4f46e5" stroke-width="2.4"/>
          ${o.m ? '<ellipse cx="210" cy="54" rx="14" ry="34" fill="rgba(245,158,11,0.58)" stroke="#d97706" stroke-width="2"/>' : ''}
          <text x="152" y="50" text-anchor="middle" font-size="11" font-weight="800" fill="#0f172a">小美</text>
          <text x="152" y="66" text-anchor="middle" font-size="11" font-weight="800" fill="#0f172a">阿明</text>
          <text x="210" y="50" text-anchor="middle" font-size="11" font-weight="900" fill="#0f172a">宇軒</text>
          <text x="210" y="66" text-anchor="middle" font-size="11" font-weight="900" fill="#0f172a">雅婷</text>
          <text x="268" y="50" text-anchor="middle" font-size="11" font-weight="800" fill="#0f172a">志豪</text>
          <text x="268" y="66" text-anchor="middle" font-size="11" font-weight="800" fill="#0f172a">佩珊</text>
          <text x="92" y="24" font-size="11.5" font-weight="800" fill="#0f766e">day1</text>
          <text x="304" y="24" font-size="11.5" font-weight="800" fill="#4f46e5">day2</text>
          <rect x="20" y="102" width="440" height="21" rx="6" fill="#0f172a"/>
          <text x="240" y="116.5" text-anchor="middle" font-size="11.5" font-weight="700" fill="#4ade80" font-family="JetBrains Mono,monospace">結果 = ${o.res}</text>
        </svg>`;
      }
      const btns = ops.map((o, i) => `<button type="button" class="diag-btn${i === 0 ? ' active' : ''}" data-idx="${i}">${o.label}</button>`).join('');
      const ui = shell(host, 'Set 互動文氏圖', btns, render(ops[0]), ops[0].cap);
      ui.ctrls.addEventListener('click', (e) => {
        const b = e.target.closest('[data-idx]');
        if (!b) return;
        const idx = parseInt(b.dataset.idx, 10);
        ui.ctrls.querySelectorAll('.diag-btn').forEach((x, i) => x.classList.toggle('active', i === idx));
        ui.stage.innerHTML = render(ops[idx]);
        ui.cap.textContent = ops[idx].cap;
      });
    },

    ch04_hash_race(host) {
      const modes = [
        {
          label: '⚡ set / dict 雜湊直達',
          cap: '透過雜湊函數直接算出櫃位編號，不管有 10 筆還是 100 萬筆，1 步直達目標！',
          svg: `<svg viewBox="0 0 480 112" width="100%" height="110">
            <rect x="14" y="34" width="94" height="42" rx="10" fill="#0f766e"/>
            <text x="61" y="60" text-anchor="middle" font-size="12.5" font-weight="800" fill="#fff">找 '雅婷'</text>
            <path d="M 110 55 C 190 12, 260 12, 340 50" fill="none" stroke="#0f766e" stroke-width="3.5" class="flow-dash"/>
            <text x="225" y="24" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0f766e">hash('雅婷') → 直達第 4 格（1 步！）</text>
            ${['小美', '阿明', '宇軒', '志豪', '雅婷'].map((n, i) => {
              const x = 140 + i * 64;
              const hit = i === 4;
              return `<rect x="${x}" y="52" width="56" height="40" rx="8" fill="${hit ? '#dcfce7' : '#f8fafc'}" stroke="${hit ? '#16a34a' : '#cbd5e1'}" stroke-width="2.2"/><text x="${x + 28}" y="77" text-anchor="middle" font-size="12" font-weight="800" fill="${hit ? '#15803d' : '#64748b'}">${n}</text>`;
            }).join('')}
          </svg>`
        },
        {
          label: '🐢 list 從頭逐格掃描',
          cap: '清單沒有索引地圖，只能從第 0 格一格一格問過去，資料量大時會慢上千倍！',
          svg: `<svg viewBox="0 0 480 112" width="100%" height="110">
            <rect x="14" y="34" width="94" height="42" rx="10" fill="#d97706"/>
            <text x="61" y="60" text-anchor="middle" font-size="12.5" font-weight="800" fill="#fff">找 '雅婷'</text>
            <path d="M 110 55 L 166 55 L 230 55 L 294 55 L 358 55 L 422 55" fill="none" stroke="#d97706" stroke-width="3" class="flow-dash"/>
            <text x="285" y="24" text-anchor="middle" font-size="11.5" font-weight="800" fill="#b45309">逐格比對：0 ❌ → 1 ❌ → 2 ❌ → 3 ❌ → 4 ✅（5 步）</text>
            ${['小美', '阿明', '宇軒', '志豪', '雅婷'].map((n, i) => {
              const x = 140 + i * 64;
              const hit = i === 4;
              return `<rect x="${x}" y="52" width="56" height="40" rx="8" fill="${hit ? '#fef3c7' : '#fff7ed'}" stroke="${hit ? '#d97706' : '#fdba74'}" stroke-width="2.2"/><text x="${x + 28}" y="77" text-anchor="middle" font-size="12" font-weight="800" fill="#92400e">${n}</text>`;
            }).join('')}
          </svg>`
        }
      ];
      const btns = modes.map((m, i) => `<button type="button" class="diag-btn${i === 0 ? ' active' : ''}" data-idx="${i}">${m.label}</button>`).join('');
      const ui = shell(host, 'list 掃描 vs set 雜湊直達', btns, modes[0].svg, modes[0].cap);
      ui.ctrls.addEventListener('click', (e) => {
        const b = e.target.closest('[data-idx]');
        if (!b) return;
        const idx = parseInt(b.dataset.idx, 10);
        ui.ctrls.querySelectorAll('.diag-btn').forEach((x, i) => x.classList.toggle('active', i === idx));
        ui.stage.innerHTML = modes[idx].svg;
        ui.cap.textContent = modes[idx].cap;
      });
    },

    /* ================= CH 05: FUNCTIONS ================= */
    ch05_mutable_default(host) {
      const modes = [
        {
          label: '❌ bag=[]（共用地雷）',
          cap: '兩次呼叫的飲料全部流進「同一個」預設袋子，客人 B 竟然收到客人 A 的拿鐵！',
          svg: `<svg viewBox="0 0 480 120" width="100%" height="118">
            <rect x="14" y="14" width="142" height="36" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
            <text x="85" y="37" text-anchor="middle" font-size="12" font-weight="800" fill="#92400e">呼叫 1: add('拿鐵')</text>
            <rect x="14" y="68" width="142" height="36" rx="8" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>
            <text x="85" y="91" text-anchor="middle" font-size="12" font-weight="800" fill="#991b1b">呼叫 2: add('紅茶')</text>
            <path d="M 158 32 C 215 32, 220 56, 268 58" fill="none" stroke="#dc2626" stroke-width="3" class="flow-dash"/>
            <path d="M 158 86 C 215 86, 220 62, 268 62" fill="none" stroke="#dc2626" stroke-width="3" class="flow-dash"/>
            <rect x="272" y="26" width="194" height="68" rx="12" fill="#fee2e2" stroke="#dc2626" stroke-width="2.4"/>
            <text x="369" y="54" text-anchor="middle" font-size="13" font-weight="800" fill="#991b1b" font-family="JetBrains Mono,monospace">['拿鐵', '紅茶']</text>
            <text x="369" y="76" text-anchor="middle" font-size="10.5" font-weight="800" fill="#dc2626">⚠️ 兩位客人共用同一個袋子！</text>
          </svg>`
        },
        {
          label: '✅ bag=None（正解隔離）',
          cap: '每次進函式都各自建一個全新袋子，兩位客人的購物車完全乾淨隔離！',
          svg: `<svg viewBox="0 0 480 120" width="100%" height="118">
            <rect x="14" y="14" width="142" height="36" rx="8" fill="#ccfbf1" stroke="#0f766e" stroke-width="2"/>
            <text x="85" y="37" text-anchor="middle" font-size="12" font-weight="800" fill="#115e59">呼叫 1: add('拿鐵')</text>
            <rect x="14" y="68" width="142" height="36" rx="8" fill="#e0e7ff" stroke="#4f46e5" stroke-width="2"/>
            <text x="85" y="91" text-anchor="middle" font-size="12" font-weight="800" fill="#312e81">呼叫 2: add('紅茶')</text>
            <line x1="158" y1="32" x2="268" y2="32" stroke="#0f766e" stroke-width="3" class="flow-dash"/>
            <line x1="158" y1="86" x2="268" y2="86" stroke="#4f46e5" stroke-width="3" class="flow-dash"/>
            <rect x="272" y="14" width="194" height="36" rx="9" fill="#dcfce7" stroke="#16a34a" stroke-width="2.2"/>
            <text x="369" y="37" text-anchor="middle" font-size="12.5" font-weight="800" fill="#15803d" font-family="JetBrains Mono,monospace">['拿鐵'] ✅ 獨立</text>
            <rect x="272" y="68" width="194" height="36" rx="9" fill="#eef2ff" stroke="#4f46e5" stroke-width="2.2"/>
            <text x="369" y="91" text-anchor="middle" font-size="12.5" font-weight="800" fill="#312e81" font-family="JetBrains Mono,monospace">['紅茶'] ✅ 獨立</text>
          </svg>`
        }
      ];
      const btns = modes.map((m, i) => `<button type="button" class="diag-btn${i === 0 ? ' active' : ''}" data-idx="${i}">${m.label}</button>`).join('');
      const ui = shell(host, '預設參數記憶體流向', btns, modes[0].svg, modes[0].cap);
      ui.ctrls.addEventListener('click', (e) => {
        const b = e.target.closest('[data-idx]');
        if (!b) return;
        const idx = parseInt(b.dataset.idx, 10);
        ui.ctrls.querySelectorAll('.diag-btn').forEach((x, i) => x.classList.toggle('active', i === idx));
        ui.stage.innerHTML = modes[idx].svg;
        ui.cap.textContent = modes[idx].cap;
      });
    },

    ch05_legb(host) {
      const lookups = [
        { label: '找 tax (Local)', hit: 0, cap: '先在自家函式（Local）一找就中，立刻回傳 25！' },
        { label: '找 TAX_RATE (Global)', hit: 2, cap: 'Local 沒有 → Enclosing 沒有 → 往外找到檔案最外層 Global 的 0.05！' },
        { label: '找 round (Built-in)', hit: 3, cap: '前三層都沒有 → 最後在 Python 內建區（Built-in）找到 round()！' }
      ];
      function render(lk) {
        const rings = [
          { x: 14, y: 8, w: 452, h: 114, lbl: 'B · Built-in（len, round, sum）', idx: 3, c: '#64748b', bg: '#f1f5f9' },
          { x: 42, y: 26, w: 396, h: 88, lbl: 'G · Global（TAX_RATE = 0.05）', idx: 2, c: '#4f46e5', bg: '#eef2ff' },
          { x: 74, y: 46, w: 332, h: 60, lbl: 'E · Enclosing（外層函式）', idx: 1, c: '#d97706', bg: '#fffbeb' },
          { x: 112, y: 66, w: 256, h: 34, lbl: 'L · Local（tax = 25）', idx: 0, c: '#0f766e', bg: '#ccfbf1' }
        ];
        return `<svg viewBox="0 0 480 130" width="100%" height="128">
          ${rings.map(r => {
            const active = lk.hit === r.idx;
            return `<rect x="${r.x}" y="${r.y}" width="${r.w}" height="${r.h}" rx="11" fill="${active ? r.bg : '#ffffff'}" stroke="${active ? r.c : '#cbd5e1'}" stroke-width="${active ? 3 : 1.5}" class="${active ? 'flow-dash' : ''}"/>
            <text x="${r.x + 12}" y="${r.y + 18}" font-size="11.5" font-weight="${active ? 900 : 700}" fill="${active ? r.c : '#64748b'}" font-family="JetBrains Mono,Noto Sans TC,sans-serif">${active ? '🎯 ' : ''}${r.lbl}</text>`;
          }).join('')}
        </svg>`;
      }
      const btns = lookups.map((l, i) => `<button type="button" class="diag-btn${i === 0 ? ' active' : ''}" data-idx="${i}">${l.label}</button>`).join('');
      const ui = shell(host, 'LEGB 由內向外查找雷達', btns, render(lookups[0]), lookups[0].cap);
      ui.ctrls.addEventListener('click', (e) => {
        const b = e.target.closest('[data-idx]');
        if (!b) return;
        const idx = parseInt(b.dataset.idx, 10);
        ui.ctrls.querySelectorAll('.diag-btn').forEach((x, i) => x.classList.toggle('active', i === idx));
        ui.stage.innerHTML = render(lookups[idx]);
        ui.cap.textContent = lookups[idx].cap;
      });
    },

    ch05_recursion(host) {
      const phases = [
        {
          label: '1. 往下展開拆開',
          cap: '遇到資料夾就呼叫自己往裡鑽，直到拆出最內層的單一檔案（基底條件）。',
          svg: `<svg viewBox="0 0 480 124" width="100%" height="122">
            <rect x="16" y="38" width="108" height="44" rx="10" fill="#eef2ff" stroke="#4f46e5" stroke-width="2.2"/>
            <text x="70" y="65" text-anchor="middle" font-size="12.5" font-weight="800" fill="#312e81">📁 folder</text>
            <line x1="126" y1="50" x2="184" y2="28" stroke="#4f46e5" stroke-width="2.6" class="flow-dash"/>
            <line x1="126" y1="60" x2="184" y2="60" stroke="#4f46e5" stroke-width="2.6" class="flow-dash"/>
            <line x1="126" y1="70" x2="184" y2="94" stroke="#4f46e5" stroke-width="2.6" class="flow-dash"/>
            <rect x="188" y="10" width="112" height="30" rx="8" fill="#ccfbf1" stroke="#0f766e" stroke-width="2"/>
            <text x="244" y="30" text-anchor="middle" font-size="11.5" font-weight="800" fill="#115e59">📄 report (4MB)</text>
            <rect x="188" y="46" width="112" height="30" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
            <text x="244" y="66" text-anchor="middle" font-size="11.5" font-weight="800" fill="#92400e">📁 photos → 3+5</text>
            <rect x="188" y="82" width="112" height="30" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
            <text x="244" y="102" text-anchor="middle" font-size="11.5" font-weight="800" fill="#92400e">📁 backup → old</text>
            <line x1="302" y1="97" x2="344" y2="97" stroke="#d97706" stroke-width="2.6" class="flow-dash"/>
            <rect x="348" y="82" width="116" height="30" rx="8" fill="#ccfbf1" stroke="#0f766e" stroke-width="2"/>
            <text x="406" y="102" text-anchor="middle" font-size="11.5" font-weight="800" fill="#115e59">📄 data (10MB)</text>
          </svg>`
        },
        {
          label: '2. 往上回傳加總',
          cap: '最內層依序把數字往回傳：4 + 8 + 10 = 22 MB，完美收斂！',
          svg: `<svg viewBox="0 0 480 124" width="100%" height="122">
            <rect x="16" y="38" width="118" height="46" rx="10" fill="#0f766e"/>
            <text x="75" y="59" text-anchor="middle" font-size="13" font-weight="900" fill="#fff">總計 22 MB</text>
            <text x="75" y="76" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fde047">4 + 8 + 10</text>
            <line x1="186" y1="26" x2="136" y2="50" stroke="#16a34a" stroke-width="3" class="flow-dash"/>
            <line x1="186" y1="61" x2="136" y2="61" stroke="#16a34a" stroke-width="3" class="flow-dash"/>
            <line x1="186" y1="96" x2="136" y2="72" stroke="#16a34a" stroke-width="3" class="flow-dash"/>
            <rect x="188" y="10" width="122" height="30" rx="8" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>
            <text x="249" y="30" text-anchor="middle" font-size="12" font-weight="800" fill="#15803d">↩ 回傳 4 MB</text>
            <rect x="188" y="46" width="122" height="30" rx="8" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>
            <text x="249" y="66" text-anchor="middle" font-size="12" font-weight="800" fill="#15803d">↩ 回傳 8 MB</text>
            <rect x="188" y="82" width="122" height="30" rx="8" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>
            <text x="249" y="102" text-anchor="middle" font-size="12" font-weight="800" fill="#15803d">↩ 回傳 10 MB</text>
          </svg>`
        }
      ];
      const btns = phases.map((p, i) => `<button type="button" class="diag-btn${i === 0 ? ' active' : ''}" data-idx="${i}">${p.label}</button>`).join('');
      const ui = shell(host, '遞迴展開與回傳流向', btns, phases[0].svg, phases[0].cap);
      ui.ctrls.addEventListener('click', (e) => {
        const b = e.target.closest('[data-idx]');
        if (!b) return;
        const idx = parseInt(b.dataset.idx, 10);
        ui.ctrls.querySelectorAll('.diag-btn').forEach((x, i) => x.classList.toggle('active', i === idx));
        ui.stage.innerHTML = phases[idx].svg;
        ui.cap.textContent = phases[idx].cap;
      });
    }
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mountAll);
  } else {
    mountAll();
  }
})();
