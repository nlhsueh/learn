/* nLearn Manga Interactive Runtime for InfoSec & Quantum Marp Slides */
(function () {
  const path = (location.pathname || '').toLowerCase();
  const isQuantum = path.includes('/quantum/') || /qc0[1-5]/.test(path);
  const courseId = isQuantum ? 'quantum' : 'infosec';
  document.body.setAttribute('data-cs-theme', courseId);

  const CHAPTERS = isQuantum
    ? [
        { id: 'qc01', file: 'qc01_qubits.html', label: 'Unit 01：量子力學直覺與量子位元' },
        { id: 'qc02', file: 'qc02_gates.html', label: 'Unit 02：量子閘、量子電路與糾纏' },
        { id: 'qc03', file: 'qc03_algorithms.html', label: 'Unit 03：經典量子演算法' },
        { id: 'qc04', file: 'qc04_hardware.html', label: 'Unit 04：量子硬體、雜訊與容錯' },
        { id: 'qc05', file: 'qc05_apps_pqc.html', label: 'Unit 05：量子應用、Qiskit 與後量子密碼' }
      ]
    : [
        { id: 'sec01', file: 'sec01_cia_threat.html', label: 'Unit 01：資安基石、CIA 與 STRIDE' },
        { id: 'sec02', file: 'sec02_crypto.html', label: 'Unit 02：現代密碼學、雜湊與 PKI' },
        { id: 'sec03', file: 'sec03_appsec.html', label: 'Unit 03：Web 與應用程式安全' },
        { id: 'sec04', file: 'sec04_netsec_zerotrust.html', label: 'Unit 04：網路安全、零信任與雲端' },
        { id: 'sec05', file: 'sec05_ai_gov.html', label: 'Unit 05：AI 時代資安與事件應變治理' }
      ];

  const curFile = (location.pathname.split('/').pop() || '').trim();
  const chIdx = CHAPTERS.findIndex((c) => c.file === curFile);
  const curUnitId = chIdx >= 0 ? CHAPTERS[chIdx].id : '';

  // Cute SVG Mascots
  const MASCOT_HTML = isQuantum
    ? `<div class="cs-mascot-corner">
         <svg viewBox="0 0 100 100" width="38" height="38" xmlns="http://www.w3.org/2000/svg">
           <circle cx="50" cy="52" r="44" fill="#e0f2fe" stroke="#1e293b" stroke-width="3.5"/>
           <polygon points="24,35 31,12 45,26" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
           <polygon points="76,35 69,12 55,26" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
           <ellipse cx="50" cy="55" rx="30" ry="26" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
           <circle cx="38" cy="50" r="8.5" fill="rgba(14,165,233,0.22)" stroke="#0284c7" stroke-width="2.4"/>
           <circle cx="62" cy="50" r="8.5" fill="rgba(14,165,233,0.22)" stroke="#0284c7" stroke-width="2.4"/>
           <line x1="46.5" y1="50" x2="53.5" y2="50" stroke="#0284c7" stroke-width="2.4"/>
           <circle cx="38" cy="50" r="3.6" fill="#1e293b"/><circle cx="62" cy="50" r="3.6" fill="#1e293b"/>
           <path d="M44 62 Q50 67 56 62" stroke="#1e293b" stroke-width="2.4" fill="none" stroke-linecap="round"/>
           <circle cx="50" cy="80" r="4.5" fill="#0ea5e9" stroke="#1e293b" stroke-width="1.8"/>
         </svg>
         <span>⚛️ 量子貓博士</span>
       </div>`
    : `<div class="cs-mascot-corner">
         <svg viewBox="0 0 100 100" width="38" height="38" xmlns="http://www.w3.org/2000/svg">
           <circle cx="50" cy="52" r="44" fill="#ccfbf1" stroke="#1e293b" stroke-width="3.5"/>
           <polygon points="24,38 29,14 44,28" fill="#d97706" stroke="#1e293b" stroke-width="2.5"/>
           <polygon points="76,38 71,14 56,28" fill="#d97706" stroke="#1e293b" stroke-width="2.5"/>
           <ellipse cx="50" cy="55" rx="30" ry="26" fill="#f59e0b" stroke="#1e293b" stroke-width="2.5"/>
           <path d="M23 58 Q36 45 50 53 Q64 45 77 58 Q74 79 50 81 Q26 79 23 58 Z" fill="#fffbeb"/>
           <circle cx="38" cy="50" r="3.8" fill="#1e293b"/><circle cx="62" cy="50" r="3.8" fill="#1e293b"/>
           <ellipse cx="50" cy="57" rx="4.2" ry="3" fill="#1e293b"/>
           <path d="M43 63 Q50 69 57 63" stroke="#1e293b" stroke-width="2.4" fill="none" stroke-linecap="round"/>
           <path d="M39 76 L50 72 L61 76 L59 86 L50 91 L41 86 Z" fill="#0f766e" stroke="#1e293b" stroke-width="2"/>
         </svg>
         <span>🛡️ 資安柴犬警長</span>
       </div>`;

  // Inject mascot badge on lead/cover slides
  document.querySelectorAll('section.lead').forEach((sec) => {
    if (!sec.querySelector('.cs-mascot-corner')) {
      sec.insertAdjacentHTML('beforeend', MASCOT_HTML);
    }
  });

  // ===== 1. Build Floating Manga Topbar =====
  const sections = Array.from(document.querySelectorAll('div[id=":$p"] > svg > foreignObject > section'));
  const topbar = document.createElement('header');
  topbar.className = 'cs-topbar';

  const prevChHref = chIdx > 0 ? CHAPTERS[chIdx - 1].file : '#';
  const nextChHref = chIdx >= 0 && chIdx < CHAPTERS.length - 1 ? CHAPTERS[chIdx + 1].file : '#';

  topbar.innerHTML = `
    <div class="cs-tb-left">
      <a class="cs-tb-btn" href="../../index.html">← ${isQuantum ? '量子首頁' : '資安首頁'}</a>
      <div class="cs-jump-wrap">
        <button type="button" class="cs-tb-btn" id="csJumpBtn">📑 章節跳頁 ▾</button>
        <div class="cs-jump-menu" id="csJumpMenu"></div>
      </div>
      <a class="cs-tb-btn${chIdx <= 0 ? ' disabled' : ''}" href="${prevChHref}" title="上一章">« 上一章</a>
      <a class="cs-tb-btn${chIdx < 0 || chIdx >= CHAPTERS.length - 1 ? ' disabled' : ''}" href="${nextChHref}" title="下一章">下一章 »</a>
    </div>
    <div class="cs-tb-right">
      <button type="button" class="cs-tb-btn" id="csBmSlideBtn" title="將目前這頁標記為不熟，加入反覆練習清單">☆ 收藏本頁</button>
      ${curUnitId ? `<button type="button" class="cs-tb-btn" id="csDoneUnitBtn" data-st-done="${curUnitId}">⬜ 完成本章</button>` : ''}
      <button type="button" class="cs-tb-btn" data-open-st="review" title="開啟不熟書籤反覆練習與小測驗">🔖 練習 <span class="st-nav-badge zero" data-st-badge>0</span></button>
      <button type="button" class="cs-tb-btn" id="csThemeBtn" title="深色／淺色切換 (快捷鍵 D)">🌙 深色</button>
    </div>
  `;
  document.body.appendChild(topbar);

  // Populate slide jump menu
  const jumpBtn = topbar.querySelector('#csJumpBtn');
  const jumpMenu = topbar.querySelector('#csJumpMenu');
  sections.forEach((sec, idx) => {
    const h = sec.querySelector('h1, h2, h3');
    const title = (h ? h.textContent.trim() : '') || sec.getAttribute('data-header') || ('第 ' + (idx + 1) + ' 頁');
    const item = document.createElement('button');
    item.type = 'button';
    item.className = 'cs-jump-item';
    item.innerHTML = `<span class="cs-jump-num">${idx + 1}</span><span>${title.slice(0, 32)}</span>`;
    item.addEventListener('click', () => {
      location.hash = '#' + (idx + 1);
      jumpMenu.classList.remove('open');
    });
    jumpMenu.appendChild(item);
  });

  jumpBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    jumpMenu.classList.toggle('open');
  });
  document.addEventListener('click', () => jumpMenu.classList.remove('open'));

  // Large Side Manga Navigation Arrows
  const prevArrow = document.createElement('button');
  prevArrow.type = 'button';
  prevArrow.className = 'cs-side-arrow cs-side-prev';
  prevArrow.innerHTML = '&#8249;';
  prevArrow.title = '上一頁 (←)';
  prevArrow.addEventListener('click', () => {
    document.dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowLeft', keyCode: 37, which: 37, bubbles: true }));
  });
  document.body.appendChild(prevArrow);

  const nextArrow = document.createElement('button');
  nextArrow.type = 'button';
  nextArrow.className = 'cs-side-arrow cs-side-next';
  nextArrow.innerHTML = '&#8250;';
  nextArrow.title = '下一頁 (→)';
  nextArrow.addEventListener('click', () => {
    document.dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowRight', keyCode: 39, which: 39, bubbles: true }));
  });
  document.body.appendChild(nextArrow);

  // Dark / Light Mode Toggle
  const themeBtn = topbar.querySelector('#csThemeBtn');
  function applyTheme(isDark) {
    document.body.classList.toggle('dark-mode', isDark);
    themeBtn.textContent = isDark ? '☀️ 淺色' : '🌙 深色';
    themeBtn.classList.toggle('active', isDark);
  }
  themeBtn.addEventListener('click', () => {
    const next = !document.body.classList.contains('dark-mode');
    try { localStorage.setItem('nlh_lang_theme', next ? 'dark' : 'light'); } catch (_) {}
    applyTheme(next);
  });
  try { applyTheme(localStorage.getItem('nlh_lang_theme') === 'dark'); } catch (_) {}

  // Helper: get current active slide section
  function getActiveSlideInfo() {
    const activeSvg = document.querySelector('svg.bespoke-marp-slide.bespoke-marp-active');
    const sec = activeSvg ? activeSvg.querySelector('section') : sections[0];
    const pageNum = sec ? (sec.getAttribute('data-marpit-pagination') || '1') : '1';
    const h = sec ? sec.querySelector('h1, h2, h3') : null;
    const heading = (h ? h.textContent.trim() : '') || (sec ? sec.getAttribute('data-header') : '') || ('第 ' + pageNum + ' 頁');
    const firstP = sec ? sec.querySelector('.callout, blockquote, p, li') : null;
    const summary = firstP ? firstP.textContent.trim().slice(0, 90) : (CHAPTERS[chIdx]?.label || '');
    return { pageNum, heading, summary };
  }

  // Bookmark current slide into NLearnStudy unfamiliar loop
  const bmSlideBtn = topbar.querySelector('#csBmSlideBtn');
  bmSlideBtn.addEventListener('click', () => {
    if (!window.NLearnStudy) return;
    const info = getActiveSlideInfo();
    const itemId = `${courseId}::${curUnitId}::p${info.pageNum}`;
    // Toggle via localStorage & refresh through NLearnStudy
    const STORAGE_KEY = 'nlh_study_tracker_v1';
    let data = { completedUnits: {}, bookmarkedUnits: {}, unfamiliarItems: [] };
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) data = Object.assign(data, JSON.parse(raw));
    } catch (_) {}
    const idx = data.unfamiliarItems.findIndex((x) => x.id === itemId);
    if (idx >= 0) {
      data.unfamiliarItems.splice(idx, 1);
      bmSlideBtn.textContent = '☆ 收藏本頁';
      bmSlideBtn.classList.remove('active');
    } else {
      data.unfamiliarItems.unshift({
        id: itemId,
        course: courseId,
        unit: curUnitId,
        front: `[${curUnitId.toUpperCase()} P.${info.pageNum}] ${info.heading}`,
        meaning: info.summary,
        addedAt: Date.now()
      });
      bmSlideBtn.textContent = '⭐ 已收藏本頁';
      bmSlideBtn.classList.add('active');
    }
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(data)); } catch (_) {}
    window.NLearnStudy.refresh();
  });

  function syncTopbarButtons() {
    if (!curUnitId) return;
    let data = { completedUnits: {}, unfamiliarItems: [] };
    try {
      const raw = localStorage.getItem('nlh_study_tracker_v1');
      if (raw) data = Object.assign(data, JSON.parse(raw));
    } catch (_) {}
    const doneBtn = document.getElementById('csDoneUnitBtn');
    if (doneBtn) {
      const isDone = !!(data.completedUnits && data.completedUnits[curUnitId]);
      doneBtn.classList.toggle('done', isDone);
      doneBtn.textContent = isDone ? '✅ 本章已完成' : '⬜ 完成本章';
    }
    const info = getActiveSlideInfo();
    const itemId = `${courseId}::${curUnitId}::p${info.pageNum}`;
    const marked = Array.isArray(data.unfamiliarItems) && data.unfamiliarItems.some((x) => x.id === itemId);
    bmSlideBtn.classList.toggle('active', marked);
    bmSlideBtn.textContent = marked ? '⭐ 已收藏本頁' : '☆ 收藏本頁';
  }

  window.addEventListener('hashchange', () => setTimeout(syncTopbarButtons, 80));
  document.addEventListener('click', () => setTimeout(syncTopbarButtons, 60));

  // ===== 2. Interactive CCQ Quizzes inside Marp Slides =====
  document.querySelectorAll('.ccq-box').forEach((box, boxIdx) => {
    const answer = (box.getAttribute('data-answer') || '').trim().toUpperCase();
    const explain = box.getAttribute('data-explain') || '';
    const qText = (box.querySelector('p') ? box.querySelector('p').textContent.trim() : 'CCQ 觀念檢測');
    const items = Array.from(box.querySelectorAll('li'));

    items.forEach((li) => {
      li.addEventListener('click', (e) => {
        e.stopPropagation();
        const txt = li.textContent.trim();
        const letterMatch = txt.match(/^([A-D])[\.\s、]/i);
        const picked = letterMatch ? letterMatch[1].toUpperCase() : '';
        items.forEach((el) => el.classList.remove('ccq-correct', 'ccq-wrong'));

        const isRight = picked === answer;
        if (isRight) {
          li.classList.add('ccq-correct');
        } else {
          li.classList.add('ccq-wrong');
          items.forEach((el) => {
            const m = el.textContent.trim().match(/^([A-D])[\.\s、]/i);
            if (m && m[1].toUpperCase() === answer) el.classList.add('ccq-correct');
          });
        }

        let fb = box.querySelector('.ccq-feedback');
        if (!fb) {
          fb = document.createElement('div');
          fb.className = 'ccq-feedback';
          box.appendChild(fb);
        }
        fb.className = 'ccq-feedback ' + (isRight ? 'ok' : 'no');
        fb.innerHTML = `
          <div>${isRight ? '✅ <strong>答對了！</strong>' : `❌ <strong>答錯了，正確答案是 ${answer}。</strong>`} ${explain}</div>
          <button type="button" class="ccq-bm-btn">⭐ 加入不熟練習</button>
        `;
        const bmBtn = fb.querySelector('.ccq-bm-btn');
        bmBtn.addEventListener('click', (ev) => {
          ev.stopPropagation();
          const STORAGE_KEY = 'nlh_study_tracker_v1';
          let data = { completedUnits: {}, bookmarkedUnits: {}, unfamiliarItems: [] };
          try {
            const raw = localStorage.getItem(STORAGE_KEY);
            if (raw) data = Object.assign(data, JSON.parse(raw));
          } catch (_) {}
          const cid = `${courseId}::ccq::${curUnitId}::${boxIdx}`;
          if (!data.unfamiliarItems.some((x) => x.id === cid)) {
            data.unfamiliarItems.unshift({
              id: cid,
              course: courseId,
              unit: curUnitId,
              front: qText.slice(0, 75),
              meaning: `正確答案：${answer}。${explain}`,
              addedAt: Date.now()
            });
            try { localStorage.setItem(STORAGE_KEY, JSON.stringify(data)); } catch (_) {}
            if (window.NLearnStudy) window.NLearnStudy.refresh();
          }
          bmBtn.textContent = '⭐ 已加入清單';
        });
      });
    });
  });

  // ===== 3. Interactive Fill-in-the-Blank Reveal Pills =====
  document.querySelectorAll('.quiz-blank').forEach((span) => {
    span.addEventListener('click', (e) => {
      e.stopPropagation();
      const ans = span.getAttribute('data-answer');
      if (ans) {
        span.textContent = ans;
        span.classList.add('revealed');
      }
    });
  });

  // ===== 4. Keyboard Shortcuts (Esc to index, D for dark mode) =====
  document.addEventListener('keydown', (e) => {
    if (e.target && (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA')) return;
    if (e.key === 'Escape') {
      if (window.NLearnStudy && window.NLearnStudy.isOpen()) return;
      if (jumpMenu.classList.contains('open')) {
        jumpMenu.classList.remove('open');
        return;
      }
      window.location.href = '../../index.html';
    } else if (e.key === 'd' || e.key === 'D') {
      if (window.NLearnStudy && window.NLearnStudy.isOpen()) return;
      themeBtn.click();
    }
  });

  // Initialize study tracker on CS slides
  if (window.NLearnStudy) {
    window.NLearnStudy.init({ base: '../../../', course: courseId });
  }
  setTimeout(syncTopbarButtons, 120);
})();
