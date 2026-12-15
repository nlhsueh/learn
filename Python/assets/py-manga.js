/* nlh-learn Python Manga Interactive Deck Runtime (Live Step-by-Step Runner + Quiz + Dark Mode) */
(function () {
  const stageForBadge = document.querySelector('.deck-stage');
  if (stageForBadge && !document.querySelector('.slide-badges')) {
    const badgeSec = document.createElement('section');
    badgeSec.className = 'slide slide-badges';
    badgeSec.setAttribute('data-title', '🏆 本章學習徽章與總分');
    badgeSec.innerHTML = `
      <div class="slide-head">
        <span class="slide-tag tag-quiz">LEARNING BADGES // 本章互動學習紀錄與總分</span>
        <h2 class="slide-h2">🏆 本章學習徽章與閱讀證明（互動達 90% 即滿分 100）</h2>
      </div>
      <div class="slide-body" id="badgeSlideBody"></div>
    `;
    stageForBadge.appendChild(badgeSec);
  }

  const slides = Array.from(document.querySelectorAll('.slide'));
  if (!slides.length) return;
  let current = 0;

  // 0a. Inject preview Voice & Demo icon buttons into every content slide's .slide-head
  slides.forEach((slide) => {
    if (slide.classList.contains('slide-cover') || slide.classList.contains('slide-video') || slide.classList.contains('slide-badges')) return;
    const head = slide.querySelector('.slide-head');
    if (!head || head.querySelector('.slide-head-actions')) return;
    const actions = document.createElement('div');
    actions.className = 'slide-head-actions';

    const demoYtId = slide.getAttribute('data-yt-id');
    const demoTitle = slide.getAttribute('data-demo-title') || slide.getAttribute('data-yt-title');
    if (demoYtId) {
      const demoBtn = document.createElement('button');
      demoBtn.type = 'button';
      demoBtn.className = 'head-media-btn demo-btn yt-video-trigger';
      demoBtn.setAttribute('data-yt-id', demoYtId);
      demoBtn.setAttribute('data-yt-title', slide.getAttribute('data-yt-title') || demoTitle || 'Demo 影片');
      demoBtn.setAttribute('data-yt-goal', slide.getAttribute('data-yt-goal') || '80');
      demoBtn.title = `點擊開啟滿版 Demo 影片：${demoTitle || '教學影片'}`;
      demoBtn.textContent = '🎬 Demo（已看 0%）';
      actions.appendChild(demoBtn);
    } else if (demoTitle) {
      const demoBtn = document.createElement('button');
      demoBtn.type = 'button';
      demoBtn.className = 'head-media-btn demo-btn is-disabled';
      demoBtn.disabled = true;
      demoBtn.title = `${demoTitle}（影片錄製中，即將上線）`;
      demoBtn.innerHTML = '🎬 Demo <span class="soon-chip">待上傳</span>';
      actions.appendChild(demoBtn);
    }

    const voiceBtn = document.createElement('button');
    voiceBtn.type = 'button';
    voiceBtn.className = 'head-media-btn voice-page-btn is-disabled';
    voiceBtn.disabled = true;
    voiceBtn.title = '本頁語音講解（錄製中，即將上線）';
    voiceBtn.innerHTML = '🎙️ 語音講解 <span class="soon-chip">待上線</span>';
    actions.appendChild(voiceBtn);

    head.appendChild(actions);
  });

  // 0. Natural Voice Explanation Player (Prof & TA MP3s)
  let currentAudio = null;
  let activeVoiceBtn = null;

  function stopVoice() {
    if (currentAudio) {
      try { currentAudio.pause(); currentAudio.currentTime = 0; } catch (_) {}
      currentAudio = null;
    }
    if (activeVoiceBtn) {
      activeVoiceBtn.classList.remove('playing');
      const baseLbl = activeVoiceBtn.getAttribute('data-label');
      if (baseLbl) activeVoiceBtn.textContent = baseLbl;
      activeVoiceBtn = null;
    }
  }

  function toggleVoice(btn) {
    const id = btn.getAttribute('data-audio-id');
    if (!id) return;
    if (activeVoiceBtn === btn && currentAudio) {
      stopVoice();
      return;
    }
    stopVoice();
    const map = window.PY_AUDIO_MAP || {};
    let fname = map[id];
    if (!fname) {
      // TA voice auto-matches selected TA gender in localStorage (ta3=周助教, ta5=吳助教 -> male)
      let gender = 'f';
      try {
        const cast = JSON.parse(localStorage.getItem('nlh_py_cast_v1') || '{}');
        if (cast.taId === 'ta3' || cast.taId === 'ta5') gender = 'm';
      } catch (_) {}
      fname = map[id + '_' + gender] || map[id + '_f'];
    }
    if (!fname) return;
    if (!btn.getAttribute('data-label')) btn.setAttribute('data-label', btn.textContent);
    const audio = new Audio('../audio/' + fname);
    currentAudio = audio;
    activeVoiceBtn = btn;
    btn.classList.add('playing');
    btn.textContent = '⏹ 停止講解';
    audio.onended = audio.onerror = () => {
      if (currentAudio === audio) stopVoice();
    };
    audio.play().catch(() => stopVoice());
  }

  // 1. Live Python Code Runner & Step-by-Step Debugger
  const runnerStates = new WeakMap();

  function getRunnerSteps(runner) {
    try {
      return JSON.parse(runner.getAttribute('data-steps') || '[]');
    } catch (_) {
      return [];
    }
  }

  function resetRunner(runner) {
    runnerStates.set(runner, -1);
    runner.querySelectorAll('.code-line').forEach(l => l.classList.remove('hl'));
    const st = runner.querySelector('.py-state-bar');
    const con = runner.querySelector('.py-console');
    if (st) { st.classList.remove('show'); st.innerHTML = ''; }
    if (con) { con.classList.remove('show'); con.textContent = ''; }
  }

  function renderStep(runner, stepIdx) {
    const steps = getRunnerSteps(runner);
    if (!steps.length) return;
    if (stepIdx >= steps.length) stepIdx = 0;
    runnerStates.set(runner, stepIdx);
    const s = steps[stepIdx];

    runner.querySelectorAll('.code-line').forEach((lineEl, i) => {
      lineEl.classList.toggle('hl', (i + 1) === s.line);
    });
    const st = runner.querySelector('.py-state-bar');
    if (st) {
      const varsHtml = (s.vars || []).map(v => '<span class="var-pill">' + v + '</span>').join('');
      st.innerHTML = '<span>👣 步驟 ' + (stepIdx + 1) + '/' + steps.length + '：' + (s.note || '') + '</span>' + varsHtml;
      st.classList.add('show');
    }
    const con = runner.querySelector('.py-console');
    if (con) {
      const outLines = [];
      for (let i = 0; i <= stepIdx; i++) {
        if (steps[i].out) outLines.push(steps[i].out);
      }
      if (outLines.length) {
        con.textContent = outLines.join('\n');
        con.classList.add('show');
      } else {
        con.classList.remove('show');
      }
    }
  }

  function runFull(runner) {
    const steps = getRunnerSteps(runner);
    const fullOut = runner.getAttribute('data-output') || '';
    runner.querySelectorAll('.code-line').forEach(l => l.classList.remove('hl'));
    const st = runner.querySelector('.py-state-bar');
    if (st) {
      st.innerHTML = '<span>✅ 執行完成！可點「👣 逐步追蹤」觀察每一行變數變化</span>';
      st.classList.add('show');
    }
    const con = runner.querySelector('.py-console');
    if (con) {
      con.textContent = fullOut || steps.filter(s => s.out).map(s => s.out).join('\n') || '(無輸出)';
      con.classList.add('show');
    }
    runnerStates.set(runner, steps.length - 1);
  }

  // 2. Upgraded Interactive Line-by-Line Code Inspector Modal
  const modal = document.createElement('div');
  modal.className = 'py-modal-backdrop';
  modal.innerHTML = `
    <div class="py-modal-card" role="dialog" aria-modal="true" aria-label="逐行程式碼解析">
      <div class="py-modal-head">
        <h3 id="pyModalTitle">薛教授 逐行技術解析</h3>
        <button type="button" class="py-modal-close" aria-label="關閉">✕</button>
      </div>
      <div class="py-modal-body" id="pyModalBody"></div>
    </div>
  `;
  document.body.appendChild(modal);
  const modalBody = modal.querySelector('#pyModalBody');
  const modalTitle = modal.querySelector('#pyModalTitle');
  modal.querySelector('.py-modal-close').addEventListener('click', () => modal.classList.remove('open'));
  modal.addEventListener('click', (e) => { if (e.target === modal) modal.classList.remove('open'); });

  function autoExplainLine(raw) {
    const t = raw.trim();
    if (!t) return null;
    if (t.startsWith('#')) return { badge: '💬 註解', text: '程式碼說明註解，直譯器會忽略此行，主要給人類閱讀。' };
    if (/^(from\s+\S+\s+)?import\s+/.test(t)) return { badge: '📥 匯入模組', text: '載入標準函式庫或外部套件，讓本程式能使用其函式與物件。' };
    if (/^(async\s+)?def\s+/.test(t)) return { badge: '🧩 定義函式', text: '宣告函式名稱、參數與（若有）型別標註，封裝可重用邏輯。' };
    if (/^class\s+/.test(t)) return { badge: '🏗️ 定義類別', text: '建立自訂資料藍圖，封裝屬性與方法。' };
    if (/^return\b/.test(t)) return { badge: '↩️ 回傳結果', text: '結束函式執行並將計算結果回傳給呼叫端。' };
    if (/^(if|elif|else)\b/.test(t)) return { badge: '🔀 條件分支', text: '依布林條件真假決定程式接下來要走哪一條分支。' };
    if (/^(for|while)\b/.test(t)) return { badge: '🔁 迴圈控制', text: '重複執行縮排區塊，直到走訪完畢或條件不成立。' };
    if (/^(try|except|finally)\b/.test(t)) return { badge: '🛡️ 例外處理', text: '攔截執行期錯誤，避免整個程式直接崩潰並進行安全處理。' };
    if (/^with\s+/.test(t)) return { badge: '📂 Context Manager', text: '自動管理檔案或資源的生命週期，離開區塊後保證自動關閉。' };
    if (/^assert\b/.test(t)) return { badge: '✅ 斷言驗證', text: '自動化檢查預期條件是否成立，不成立時立即拋出 AssertionError。' };
    if (/^print\s*\(/.test(t)) return { badge: '🖨️ 輸出結果', text: '將運算結果或變數值印出到終端機畫面，方便即時觀察。' };
    if (/^(python3?|pip|uv|source|cd|mkdir|git)\b/.test(t)) return { badge: '💻 終端機指令', text: '在命令列執行的環境或套件管理指令。' };
    if (/^[A-Za-z_]\w*(\s*:\s*[^=]+)?\s*=/.test(t)) return { badge: '📦 變數賦值', text: '將右側計算出的物件綁定到左側變數名稱（標籤）。' };
    return { badge: '⚡ 敘述執行', text: '執行此行運算或方法呼叫。' };
  }

  function openCodeExplain(runner) {
    const fname = (runner.querySelector('.py-dots span:last-child')?.textContent || 'code.py').trim();
    if (modalTitle) modalTitle.textContent = `📖 逐行技術解析 — ${fname}`;
    const steps = getRunnerSteps(runner);
    const stepByLine = new Map();
    steps.forEach((s, i) => {
      if (!stepByLine.has(s.line)) stepByLine.set(s.line, []);
      stepByLine.get(s.line).push({ ...s, stepNum: i + 1 });
    });

    const lineEls = Array.from(runner.querySelectorAll('.py-code-lines .code-line'));
    const rows = [];
    lineEls.forEach((el, idx) => {
      const ln = idx + 1;
      const codeSpan = el.querySelector('span:last-child');
      const rawText = (codeSpan ? codeSpan.textContent : el.textContent).trim();
      if (!rawText) return;
      const codeHtml = codeSpan ? codeSpan.innerHTML : rawText;
      const matchedSteps = stepByLine.get(ln) || [];
      if (matchedSteps.length) {
        const s = matchedSteps[0];
        const varsHtml = (s.vars || []).map(v => `<span class="lbl-var">${v}</span>`).join('');
        const outHtml = s.out ? `<div class="lbl-out">▶ ${s.out}</div>` : '';
        rows.push({
          ln, codeHtml,
          annoHtml: `<span class="lbl-badge step">👣 步驟 ${s.stepNum} · 重點執行行</span><div>${s.note || ''}</div>${varsHtml ? `<div class="lbl-vars">${varsHtml}</div>` : ''}${outHtml}`
        });
      } else {
        const auto = autoExplainLine(rawText);
        rows.push({
          ln, codeHtml,
          annoHtml: `<span class="lbl-badge">${auto.badge}</span><div>${auto.text}</div>`
        });
      }
    });

    let notes = [];
    try { notes = JSON.parse(runner.getAttribute('data-explain') || '[]'); } catch (_) {}

    let activeRow = 0;
    modalBody.innerHTML = `
      <div class="lbl-toolbar">
        <span id="lblCounter">共 ${rows.length} 行程式（點擊任一行或按上下鍵聚焦檢視）</span>
        <div class="lbl-nav-btns">
          <button type="button" class="lbl-nav-btn" id="lblPrev">◀ 上一行</button>
          <button type="button" class="lbl-nav-btn" id="lblNext">下一行 ▶</button>
        </div>
      </div>
      <div class="lbl-list" id="lblList">
        ${rows.map((r, i) => `
          <div class="lbl-row ${i === 0 ? 'active' : ''}" data-ridx="${i}">
            <div class="lbl-ln">L${r.ln}</div>
            <div class="lbl-code">${r.codeHtml}</div>
            <div class="lbl-anno">${r.annoHtml}</div>
          </div>
        `).join('')}
      </div>
      ${notes.length ? `
        <div class="lbl-summary-box">
          <div class="lbl-summary-title">💡 薛教授重點整理</div>
          ${notes.map(n => `<div class="py-modal-line">${n}</div>`).join('')}
        </div>
      ` : ''}
    `;

    const rowNodes = Array.from(modalBody.querySelectorAll('.lbl-row'));
    const prevL = modalBody.querySelector('#lblPrev');
    const nextL = modalBody.querySelector('#lblNext');
    const ctr = modalBody.querySelector('#lblCounter');

    function focusRow(i) {
      if (!rowNodes.length) return;
      activeRow = Math.max(0, Math.min(rowNodes.length - 1, i));
      rowNodes.forEach((n, k) => n.classList.toggle('active', k === activeRow));
      rowNodes[activeRow].scrollIntoView({ block: 'nearest', behavior: 'smooth' });
      if (prevL) prevL.disabled = activeRow === 0;
      if (nextL) nextL.disabled = activeRow === rowNodes.length - 1;
      if (ctr) ctr.textContent = `目前聚焦：第 ${activeRow + 1} / ${rowNodes.length} 行（L${rows[activeRow].ln}）`;
    }

    rowNodes.forEach((n, i) => n.addEventListener('click', () => focusRow(i)));
    if (prevL) prevL.addEventListener('click', () => focusRow(activeRow - 1));
    if (nextL) nextL.addEventListener('click', () => focusRow(activeRow + 1));
    focusRow(0);
    modal.classList.add('open');
  }

  // 2.5 Chapter Interaction Stats Tracker (capped at 100/100)
  const curFileForStats = (location.pathname.split('/').pop() || 'chapter').trim();
  const STATS_KEY = 'nlh_py_interact_v1_' + curFileForStats;
  const completedInteractions = new Set();
  try {
    const saved = JSON.parse(localStorage.getItem(STATS_KEY) || '[]');
    if (Array.isArray(saved)) saved.forEach(x => completedInteractions.add(x));
  } catch (_) {}

  // Assign deterministic interaction IDs to every interactive widget in this chapter
  const allRunners = Array.from(document.querySelectorAll('.py-runner'));
  allRunners.forEach((r, i) => { r.dataset.iid = 'runner-' + i; });
  const allRevealCards = Array.from(document.querySelectorAll('.reveal-card'));
  allRevealCards.forEach((c, i) => { c.dataset.iid = 'rcard-' + i; });
  const allRevealPills = Array.from(document.querySelectorAll('.reveal-pill'));
  allRevealPills.forEach((p, i) => { p.dataset.iid = 'rpill-' + i; });
  const allQuizzes = Array.from(document.querySelectorAll('.quiz-box'));
  allQuizzes.forEach((q, i) => { q.dataset.iid = 'quiz-' + i; });
  const allVoices = Array.from(document.querySelectorAll('.voice-btn[data-audio-id]'));
  allVoices.forEach((v, i) => { v.dataset.iid = 'voice-' + i; });
  const allYtTriggers = Array.from(document.querySelectorAll('.yt-video-trigger[data-yt-id]'));
  allYtTriggers.forEach((y, i) => { y.dataset.iid = 'yt-' + i; });

  const TOTAL_SLIDES = slides.length;
  const TOTAL_CODE_ACTS = allRunners.reduce((sum, r) => (
    sum
    + (r.querySelector('.run-btn') ? 1 : 0)
    + (r.querySelector('.step-btn') ? 1 : 0)
    + (r.querySelector('.code-explain-btn') ? 1 : 0)
  ), 0);
  const TOTAL_YT_ACTS = allYtTriggers.length * 2; // start + watched >= goal%
  const TOTAL_VOICE_ACTS = allVoices.length;
  const TOTAL_CHECK_ACTS = allRevealCards.length + allRevealPills.length + allQuizzes.length;
  const TOTAL_INTERACTIVE = TOTAL_SLIDES + TOTAL_CODE_ACTS + TOTAL_YT_ACTS + TOTAL_VOICE_ACTS + TOTAL_CHECK_ACTS;

  function saveStats() {
    try { localStorage.setItem(STATS_KEY, JSON.stringify(Array.from(completedInteractions))); } catch (_) {}
  }

  function getSlideStatus(idx) {
    const s = slides[idx];
    if (!s) return { color: 'red', label: '未閱讀', done: 0, total: 0 };
    const ids = [];
    s.querySelectorAll('.py-runner[data-iid]').forEach(el => {
      if (el.querySelector('.run-btn')) ids.push(el.dataset.iid + '-run');
      if (el.querySelector('.step-btn')) ids.push(el.dataset.iid + '-step');
      if (el.querySelector('.code-explain-btn')) ids.push(el.dataset.iid + '-explain');
    });
    s.querySelectorAll('.yt-video-trigger[data-iid]').forEach(el => {
      ids.push(el.dataset.iid + '-start', el.dataset.iid + '-done');
    });
    s.querySelectorAll('.reveal-card[data-iid], .reveal-pill[data-iid], .quiz-box[data-iid], .voice-btn[data-iid]').forEach(el => {
      ids.push(el.dataset.iid);
    });
    const visited = completedInteractions.has('slide-' + idx);
    if (ids.length === 0) {
      return visited
        ? { color: 'green', label: '本頁已完成', done: 1, total: 1 }
        : { color: 'red', label: '本頁未讀', done: 0, total: 1 };
    }
    const done = ids.filter(id => completedInteractions.has(id)).length;
    if (done >= ids.length) return { color: 'green', label: `本頁完成 ${done}/${ids.length}`, done, total: ids.length };
    if (done > 0) return { color: 'yellow', label: `進行中 ${done}/${ids.length}`, done, total: ids.length };
    return { color: 'red', label: `待互動 0/${ids.length}`, done: 0, total: ids.length };
  }

  let pageStatusPill = null;
  let pageDotBtns = [];

  function refreshPageStatusIndicators() {
    const curSt = getSlideStatus(current);
    if (pageStatusPill) {
      pageStatusPill.className = 'page-status-pill status-' + curSt.color;
      pageStatusPill.innerHTML = `<span class="status-dot status-${curSt.color}"></span><span>${curSt.label}</span>`;
    }
    if (jumpMenu) {
      jumpMenu.querySelectorAll('.jump-item').forEach((btn, i) => {
        const st = getSlideStatus(i);
        let dot = btn.querySelector('.status-dot');
        if (!dot) {
          dot = document.createElement('span');
          btn.appendChild(dot);
        }
        dot.className = 'status-dot status-' + st.color;
        dot.title = st.label;
      });
    }
    pageDotBtns.forEach((btn, i) => {
      const st = getSlideStatus(i);
      btn.className = 'page-dot-btn status-' + st.color + (i === current ? ' current' : '');
      const title = slides[i]?.getAttribute('data-title') || ('第 ' + (i + 1) + ' 頁');
      btn.title = `P.${i + 1} ${title} — ${st.label}`;
    });
  }

  function recordInteraction(id) {
    if (!id) return;
    if (!completedInteractions.has(id)) {
      completedInteractions.add(id);
      saveStats();
    }
    renderChapterStats();
    refreshPageStatusIndicators();
  }

  // Dedicated Final Badge Slide Mount
  const badgeSlideBody = document.getElementById('badgeSlideBody');

  function getChapterCode() {
    const m = curFileForStats.match(/py(\d+)/i);
    return m ? ('PY-CH' + m[1]) : curFileForStats.replace(/\.html$/i, '').toUpperCase();
  }

  function getYtSummary() {
    let totalPct = 0;
    let totalWatchedSec = 0;
    let totalDurSec = 0;
    let doneVideos = 0;
    allYtTriggers.forEach((btn) => {
      const ytId = btn.getAttribute('data-yt-id');
      const goal = parseInt(btn.getAttribute('data-yt-goal') || '80', 10);
      const iid = btn.dataset.iid;
      const buckets = loadYtBuckets(ytId);
      let dur = 0;
      try { dur = Number(localStorage.getItem('nlh_py_yt_dur_' + curFileForStats + '_' + ytId) || 0); } catch (_) {}
      const totalBuckets = dur > 0 ? Math.max(1, Math.ceil(dur / 2)) : 0;
      const pct = totalBuckets > 0 ? Math.min(100, Math.round((buckets.size / totalBuckets) * 100)) : (completedInteractions.has(iid + '-done') ? 100 : 0);
      const watchedSec = dur > 0 ? Math.min(Math.round(dur), buckets.size * 2) : buckets.size * 2;
      totalPct += pct;
      totalWatchedSec += watchedSec;
      totalDurSec += Math.round(dur);
      if (pct >= goal || completedInteractions.has(iid + '-done')) doneVideos += 1;
    });
    const avgPct = allYtTriggers.length ? Math.round(totalPct / allYtTriggers.length) : 0;
    return { count: allYtTriggers.length, doneVideos, avgPct, totalWatchedSec, totalDurSec };
  }

  function renderChapterCrest(chCode, tier) {
    const isPerfect = tier === 'perfect';
    const isCert = tier === 'cert';
    const fill = isPerfect ? 'url(#crestGold)' : (isCert ? 'url(#crestTeal)' : '#e2e8f0');
    const txtColor = isPerfect ? '#78350f' : (isCert ? '#ffffff' : '#64748b');
    const starColor = isPerfect ? '#fef08a' : (isCert ? '#5eead4' : '#cbd5e1');
    return `
      <svg class="chapter-crest-svg ${isPerfect ? 'mastered' : ''}" viewBox="0 0 100 100" width="84" height="84" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="crestGold" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#fef08a"/><stop offset="50%" stop-color="#f59e0b"/><stop offset="100%" stop-color="#d97706"/>
          </linearGradient>
          <linearGradient id="crestTeal" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#2dd4bf"/><stop offset="100%" stop-color="#0f766e"/>
          </linearGradient>
        </defs>
        <path d="M50 6 L88 20 L84 62 Q82 82 50 95 Q18 82 16 62 L12 20 Z" fill="${fill}" stroke="#0f172a" stroke-width="4" stroke-linejoin="round"/>
        <path d="M50 14 L80 25 L77 60 Q75 76 50 86 Q25 76 23 60 L20 25 Z" fill="none" stroke="${starColor}" stroke-width="2" stroke-dasharray="${isPerfect || isCert ? 'none' : '4 3'}"/>
        <polygon points="50,20 53.5,28 62,28.5 55.5,34 57.5,42 50,37.5 42.5,42 44.5,34 38,28.5 46.5,28" fill="${starColor}" stroke="#0f172a" stroke-width="1.6"/>
        <text x="50" y="61" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="${txtColor}">${chCode}</text>
        <text x="50" y="75" text-anchor="middle" font-family="Noto Sans TC, sans-serif" font-size="9.5" font-weight="900" fill="${txtColor}">${isPerfect ? 'PERFECT' : (isCert ? 'CERTIFIED' : 'IN PROG')}</text>
      </svg>
    `;
  }

  function renderSkillEmblem(icon, colorA, colorB, unlocked) {
    const uid = 'bg_' + Math.random().toString(36).slice(2, 8);
    return `
      <svg viewBox="0 0 100 100" width="92" height="92" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="${uid}" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="${colorA}"/><stop offset="100%" stop-color="${colorB}"/>
          </linearGradient>
        </defs>
        <polygon points="50,4 90,27 90,73 50,96 10,73 10,27" fill="url(#${uid})" stroke="#0f172a" stroke-width="3.5" stroke-linejoin="round"/>
        <polygon points="50,12 82,31 82,69 50,88 18,69 18,31" fill="none" stroke="rgba(255,255,255,0.65)" stroke-width="2"/>
        <text x="50" y="61" text-anchor="middle" font-size="35">${icon}</text>
        ${unlocked ? '<circle cx="80" cy="20" r="9.5" fill="#fde047" stroke="#0f172a" stroke-width="2.2"/><text x="80" y="24" text-anchor="middle" font-size="11.5" font-weight="900" fill="#0f172a">★</text>' : ''}
      </svg>
    `;
  }

  function renderChapterStats() {
    if (!badgeSlideBody || TOTAL_INTERACTIVE <= 0) return;
    const validIds = Array.from(completedInteractions);
    const doneSlides = validIds.filter(x => x.startsWith('slide-')).length;
    const doneCode = validIds.filter(x => x.startsWith('runner-')).length;
    const doneYt = validIds.filter(x => x.startsWith('yt-')).length;
    const doneVoice = validIds.filter(x => x.startsWith('voice-')).length;
    const doneCheck = validIds.filter(x => x.startsWith('rcard-') || x.startsWith('rpill-') || x.startsWith('quiz-')).length;
    const doneTotal = Math.min(TOTAL_INTERACTIVE, doneSlides + doneCode + doneYt + doneVoice + doneCheck);

    // 90% overall interaction -> full 100 score!
    const rawPct = Math.min(100, (doneTotal / TOTAL_INTERACTIVE) * 100);
    const rawPctInt = Math.round(rawPct);
    const score100 = Math.min(100, Math.round((rawPct / 90) * 100));

    const ytInfo = getYtSummary();

    // Build distinct Badges for each interaction type present in this chapter
    const badges = [];
    const slidePct = TOTAL_SLIDES ? Math.round((doneSlides / TOTAL_SLIDES) * 100) : 100;
    badges.push({
      icon: '📖',
      cA: '#2dd4bf', cB: '#0f766e',
      title: '頁面探索者',
      unlocked: slidePct >= 90,
      pct: slidePct,
      desc: `已閱讀 ${doneSlides} / ${TOTAL_SLIDES} 頁（達 90% 解鎖）`
    });

    if (TOTAL_CODE_ACTS > 0) {
      const codePct = Math.round((doneCode / TOTAL_CODE_ACTS) * 100);
      badges.push({
        icon: '💻',
        cA: '#38bdf8', cB: '#4f46e5',
        title: '程式除錯大師',
        unlocked: codePct >= 80,
        pct: codePct,
        desc: `執行／單步／解析 ${doneCode} / ${TOTAL_CODE_ACTS} 次（達 80% 解鎖）`
      });
    }

    if (TOTAL_YT_ACTS > 0) {
      const ytUnlocked = ytInfo.doneVideos >= ytInfo.count;
      const secText = ytInfo.totalDurSec > 0
        ? `實看 ${ytInfo.totalWatchedSec}s / ${ytInfo.totalDurSec}s（${ytInfo.avgPct}%）`
        : (ytInfo.totalWatchedSec > 0 ? `實看約 ${ytInfo.totalWatchedSec}s（${ytInfo.avgPct}%）` : '尚未開始觀看（看滿 80% 解鎖）');
      badges.push({
        icon: '🎬',
        cA: '#fb7185', cB: '#dc2626',
        title: '專注觀影者',
        unlocked: ytUnlocked,
        pct: ytInfo.avgPct,
        desc: secText
      });
    }

    if (TOTAL_CHECK_ACTS > 0) {
      const checkPct = Math.round((doneCheck / TOTAL_CHECK_ACTS) * 100);
      badges.push({
        icon: '🎯',
        cA: '#fbbf24', cB: '#ea580c',
        title: '觀念檢核達人',
        unlocked: checkPct >= 80,
        pct: checkPct,
        desc: `翻牌／測驗／填空 ${doneCheck} / ${TOTAL_CHECK_ACTS} 項（達 80% 解鎖）`
      });
    }

    if (TOTAL_VOICE_ACTS > 0) {
      const voicePct = Math.round((doneVoice / TOTAL_VOICE_ACTS) * 100);
      badges.push({
        icon: '🎙️',
        cA: '#c084fc', cB: '#7c3aed',
        title: '聽覺專注學者',
        unlocked: voicePct >= 50,
        pct: voicePct,
        desc: `收聽語音導讀 ${doneVoice} / ${TOTAL_VOICE_ACTS} 段（達 50% 解鎖）`
      });
    }

    const unlockedCount = badges.filter(b => b.unlocked).length;

    let cast = { studentName: '宇軒', studentNo: '' };
    if (window.NLH_CAST && window.NLH_CAST.get) {
      cast = window.NLH_CAST.get();
    } else {
      try {
        const rawCast = JSON.parse(localStorage.getItem('nlh_py_cast_v1') || '{}');
        if (rawCast && typeof rawCast === 'object') cast = Object.assign(cast, rawCast);
      } catch (_) {}
    }
    const avatarHtml = (window.NLH_CAST && window.NLH_CAST.renderAvatar) ? window.NLH_CAST.renderAvatar('student', 58) : '';
    const sName = (cast.studentName || '宇軒').trim();
    const sNo = (cast.studentNo || '').trim().toUpperCase();
    const chCode = getChapterCode();
    const crestTier = score100 >= 100 ? 'perfect' : (score100 >= 80 ? 'cert' : 'progress');
    const now = new Date();
    const stampDate = `${now.getFullYear()}-${String(now.getMonth()+1).padStart(2,'0')}-${String(now.getDate()).padStart(2,'0')} ${String(now.getHours()).padStart(2,'0')}:${String(now.getMinutes()).padStart(2,'0')}`;
    const ytScan = TOTAL_YT_ACTS > 0 ? ` | YT:${ytInfo.avgPct}%(${ytInfo.totalWatchedSec}s)` : '';
    const scanStr = `NLH-CERT | ${chCode} | ID:${sNo || 'UNSET'} | NAME:${sName} | SCORE:${score100}/100 (RAW:${rawPctInt}%) | BADGES:${unlockedCount}/${badges.length}${ytScan} | ${stampDate}`;

    const CHAPTER_NEXT = {
      'py01_intro.html': { href: 'py02_basics.html', label: '前往 Ch 02：基本元素與檔案讀寫 →' },
      'py02_basics.html': { href: 'py03_control_flow.html', label: '前往 Ch 03：流程控制與底層慣用法 →' }
    };
    const nextInfo = CHAPTER_NEXT[curFileForStats];

    badgeSlideBody.innerHTML = `
      <div class="badge-split-layout">
        <div class="badge-left-panel">
          <span class="cert-stamp">${score100 >= 100 ? '🏆 CHAPTER MASTER 100!' : (score100 >= 80 ? 'CERTIFIED! 🎓' : 'IN PROGRESS 📖')}</span>
          <div class="badge-left-crest-row">
            ${renderChapterCrest(chCode, crestTier)}
            <div style="text-align:left;">
              <div class="cert-title-tag">CHAPTER BADGE // 章節總徽章</div>
              <div style="font-size:1.18rem;font-weight:900;color:#0f172a;margin-top:2px;">${chCode} 通關認證</div>
              <div style="font-size:0.8rem;font-weight:800;color:#475569;margin-top:2px;">已解鎖 ${unlockedCount} / ${badges.length} 枚技能徽章</div>
            </div>
          </div>
          <div class="badge-left-student">
            ${avatarHtml}
            <div class="cert-id-box">
              <div class="cert-name-line">
                <span class="cert-name">${sName}</span>
                ${sNo
                  ? `<span class="cert-sid">學號：${sNo}</span>`
                  : `<span class="cert-sid missing" data-open-cast="1" title="點此補填學號">⚠️ 點此填寫學號</span>`}
              </div>
              <div style="font-size:0.74rem;font-weight:700;color:#64748b;margin-top:2px;">${stampDate}</div>
            </div>
          </div>
          <div class="badge-left-score">
            <div class="badge-score-big">${score100} <span style="font-size:0.95rem;color:#cbd5e1;">/ 100</span></div>
            <div class="badge-score-meta" style="text-align:right;">
              <strong>本章學習總分</strong>
              <span>實際互動率 ${rawPctInt}%（90% 即滿分）</span>
            </div>
          </div>
          <div style="margin-top:6px;">
            <div class="badge-bar-wrap">
              <div class="badge-bar-fill" style="width:${rawPctInt}%;"></div>
              <div class="badge-bar-marker" title="互動達 90% 即得 100 分"></div>
            </div>
          </div>
          <div class="cert-scan-row">
            <span class="cert-scan-code" style="font-size:0.68rem;">${scanStr}</span>
          </div>
          <div class="cert-actions" style="justify-content:center;flex-wrap:wrap;">
            <button type="button" class="cs-reset-btn" id="csDownloadBtn" style="background:#0f766e;color:#fff;border-color:#0f172a;">📥 下載證書 PNG</button>
            <button type="button" class="cs-reset-btn" data-open-cast="1">✏️ 改學號／頭像</button>
            <button type="button" class="cs-reset-btn" id="csResetBtn">↺ 重置統計</button>
          </div>
        </div>

        <div class="badge-right-grid">
          ${badges.map(b => `
            <div class="cool-badge-card trophy-open ${b.unlocked ? 'unlocked' : ''}">
              <div class="cool-emblem">${renderSkillEmblem(b.icon, b.cA, b.cB, b.unlocked)}</div>
              <span class="trophy-status-pill">${b.unlocked ? '★ UNLOCKED' : '進度 ' + b.pct + '%'}</span>
              <div class="cool-badge-name">${b.title}</div>
              <div class="cool-badge-desc">${b.desc}</div>
              <div class="cool-badge-bar"><div class="cool-badge-fill" style="width:${b.pct}%;"></div></div>
            </div>
          `).join('')}
        </div>
      </div>

      <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;">
        <a class="tb-btn" href="../index.html">← 回 Python 課程首頁</a>
        ${nextInfo ? `<a class="tb-btn primary" href="${nextInfo.href}">${nextInfo.label}</a>` : `<a class="tb-btn primary" href="../index.html">🎉 完成全部章節！回課程首頁</a>`}
      </div>
    `;

    const dlBtn = badgeSlideBody.querySelector('#csDownloadBtn');
    if (dlBtn) {
      dlBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        downloadCertificatePng({
          chCode, sName, sNo, score100, rawPctInt, unlockedCount, badges, scanStr, stampDate, crestTier
        });
      });
    }

    const rbtn = badgeSlideBody.querySelector('#csResetBtn');
    if (rbtn) {
      rbtn.addEventListener('click', (e) => {
        e.stopPropagation();
        completedInteractions.clear();
        allYtTriggers.forEach((btn) => {
          const ytId = btn.getAttribute('data-yt-id');
          try {
            localStorage.removeItem('nlh_py_yt_' + curFileForStats + '_' + ytId);
            localStorage.removeItem('nlh_py_yt_dur_' + curFileForStats + '_' + ytId);
          } catch (_) {}
          updateYtTriggerLabel(btn, 0, false, 0, 0);
        });
        completedInteractions.add('slide-' + current);
        saveStats();
        renderChapterStats();
        refreshPageStatusIndicators();
      });
    }
  }

  function downloadCertificatePng(info) {
    const W = 1280, H = 760;
    const canvas = document.createElement('canvas');
    canvas.width = W;
    canvas.height = H;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    function roundRect(x, y, w, h, r) {
      ctx.beginPath();
      ctx.moveTo(x + r, y);
      ctx.arcTo(x + w, y, x + w, y + h, r);
      ctx.arcTo(x + w, y + h, x, y + h, r);
      ctx.arcTo(x, y + h, x, y, r);
      ctx.arcTo(x, y, x + w, y, r);
      ctx.closePath();
    }

    // Background paper + subtle halftone dots
    const bgGrad = ctx.createLinearGradient(0, 0, W, H);
    bgGrad.addColorStop(0, '#fffdf7');
    bgGrad.addColorStop(0.55, '#f0fdfa');
    bgGrad.addColorStop(1, '#fef9c3');
    ctx.fillStyle = bgGrad;
    ctx.fillRect(0, 0, W, H);

    ctx.fillStyle = 'rgba(15, 23, 42, 0.045)';
    for (let x = 18; x < W; x += 24) {
      for (let y = 18; y < H; y += 24) {
        ctx.beginPath();
        ctx.arc(x, y, 1.5, 0, Math.PI * 2);
        ctx.fill();
      }
    }

    // Outer double certificate frame
    roundRect(24, 24, W - 48, H - 48, 26);
    ctx.fillStyle = 'rgba(255,255,255,0.88)';
    ctx.fill();
    ctx.lineWidth = 6;
    ctx.strokeStyle = '#0f172a';
    ctx.stroke();

    roundRect(38, 38, W - 76, H - 76, 18);
    ctx.lineWidth = 2;
    ctx.setLineDash([8, 6]);
    ctx.strokeStyle = '#0f766e';
    ctx.stroke();
    ctx.setLineDash([]);

    // Top Header Ribbon
    ctx.fillStyle = '#0f766e';
    ctx.font = '800 18px "JetBrains Mono", monospace';
    ctx.fillText('nLearn // PYTHON INTERACTIVE LEARNING CERTIFICATE', 72, 90);

    // Status Stamp top-right
    const stampTxt = info.score100 >= 100 ? '🏆 CHAPTER MASTER 100!' : (info.score100 >= 80 ? '🎓 CERTIFIED!' : '📖 IN PROGRESS');
    ctx.save();
    ctx.translate(W - 220, 78);
    ctx.rotate(0.04);
    roundRect(-125, -24, 250, 44, 10);
    ctx.fillStyle = info.score100 >= 100 ? '#d97706' : '#0f766e';
    ctx.fill();
    ctx.lineWidth = 3;
    ctx.strokeStyle = '#0f172a';
    ctx.stroke();
    ctx.fillStyle = '#ffffff';
    ctx.font = '900 18px "Noto Sans TC", sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText(stampTxt, 0, 5);
    ctx.restore();

    // Left Card: Chapter Crest + Student Info + Score
    // Shield Crest
    ctx.save();
    ctx.translate(148, 225);
    ctx.beginPath();
    ctx.moveTo(0, -68);
    ctx.lineTo(58, -46);
    ctx.lineTo(52, 18);
    ctx.quadraticCurveTo(48, 50, 0, 70);
    ctx.quadraticCurveTo(-48, 50, -52, 18);
    ctx.lineTo(-58, -46);
    ctx.closePath();
    const crestGrad = ctx.createLinearGradient(-50, -60, 50, 60);
    if (info.crestTier === 'perfect') {
      crestGrad.addColorStop(0, '#fef08a');
      crestGrad.addColorStop(0.5, '#f59e0b');
      crestGrad.addColorStop(1, '#d97706');
    } else if (info.crestTier === 'cert') {
      crestGrad.addColorStop(0, '#2dd4bf');
      crestGrad.addColorStop(1, '#0f766e');
    } else {
      crestGrad.addColorStop(0, '#e2e8f0');
      crestGrad.addColorStop(1, '#cbd5e1');
    }
    ctx.fillStyle = crestGrad;
    ctx.fill();
    ctx.lineWidth = 4.5;
    ctx.strokeStyle = '#0f172a';
    ctx.stroke();
    // Inner shield outline + top 5-pointed star (matching on-screen SVG crest)
    const starColor = info.crestTier === 'perfect' ? '#fef08a' : (info.crestTier === 'cert' ? '#5eead4' : '#cbd5e1');
    ctx.beginPath();
    ctx.moveTo(0, -56);
    ctx.lineTo(47, -38);
    ctx.lineTo(42, 16);
    ctx.quadraticCurveTo(38, 42, 0, 58);
    ctx.quadraticCurveTo(-38, 42, -42, 16);
    ctx.lineTo(-47, -38);
    ctx.closePath();
    ctx.lineWidth = 2.2;
    ctx.strokeStyle = starColor;
    if (info.crestTier === 'progress') ctx.setLineDash([5, 4]);
    ctx.stroke();
    ctx.setLineDash([]);

    // 5-pointed star at top of shield
    ctx.beginPath();
    for (let s = 0; s < 10; s++) {
      const r = s % 2 === 0 ? 13 : 5.5;
      const a = (Math.PI / 5) * s - Math.PI / 2;
      const sx = Math.cos(a) * r;
      const sy = -34 + Math.sin(a) * r;
      if (s === 0) ctx.moveTo(sx, sy);
      else ctx.lineTo(sx, sy);
    }
    ctx.closePath();
    ctx.fillStyle = starColor;
    ctx.fill();
    ctx.lineWidth = 1.8;
    ctx.strokeStyle = '#0f172a';
    ctx.stroke();

    ctx.fillStyle = info.crestTier === 'perfect' ? '#78350f' : (info.crestTier === 'cert' ? '#ffffff' : '#475569');
    ctx.textAlign = 'center';
    ctx.font = '900 20px "JetBrains Mono", monospace';
    ctx.fillText(info.chCode, 0, 12);
    ctx.font = '800 12.5px "Noto Sans TC", sans-serif';
    ctx.fillText(info.crestTier === 'perfect' ? 'PERFECT' : (info.crestTier === 'cert' ? 'CERTIFIED' : 'IN PROG'), 0, 34);
    ctx.restore();

    // Student Name & ID
    ctx.textAlign = 'left';
    ctx.fillStyle = '#0f172a';
    ctx.font = '900 34px "Noto Sans TC", sans-serif';
    ctx.fillText(info.sName, 232, 198);

    roundRect(232, 214, 230, 38, 10);
    ctx.fillStyle = '#0f172a';
    ctx.fill();
    ctx.fillStyle = '#fde047';
    ctx.font = '900 19px "JetBrains Mono", monospace';
    ctx.fillText('學號：' + (info.sNo || '未填寫'), 248, 240);

    ctx.fillStyle = '#475569';
    ctx.font = '700 16px "Noto Sans TC", sans-serif';
    ctx.fillText(`簽發時間：${info.stampDate}`, 232, 278);

    // Big Score Box
    roundRect(72, 330, 430, 128, 18);
    ctx.fillStyle = '#0f172a';
    ctx.fill();
    ctx.lineWidth = 4;
    ctx.strokeStyle = '#f59e0b';
    ctx.stroke();

    ctx.fillStyle = '#fde047';
    ctx.font = '900 68px "JetBrains Mono", monospace';
    ctx.fillText(String(info.score100), 102, 412);
    ctx.fillStyle = '#cbd5e1';
    ctx.font = '800 24px "JetBrains Mono", monospace';
    ctx.fillText('/ 100', 228, 412);

    ctx.fillStyle = '#ffffff';
    ctx.font = '800 19px "Noto Sans TC", sans-serif';
    ctx.fillText('本章學習總分', 322, 378);
    ctx.fillStyle = '#94a3b8';
    ctx.font = '700 15px "Noto Sans TC", sans-serif';
    ctx.fillText(`互動率 ${info.rawPctInt}%（90% 滿分）`, 322, 408);
    ctx.fillText(`已解鎖 ${info.unlockedCount}/${info.badges.length} 徽章`, 322, 432);

    // 90% Progress Bar
    roundRect(72, 488, 430, 18, 9);
    ctx.fillStyle = '#e2e8f0';
    ctx.fill();
    ctx.lineWidth = 2;
    ctx.strokeStyle = '#0f172a';
    ctx.stroke();
    const fillW = Math.max(8, Math.round((430 * Math.min(100, info.rawPctInt)) / 100));
    roundRect(72, 488, fillW, 18, 9);
    const barG = ctx.createLinearGradient(72, 0, 502, 0);
    barG.addColorStop(0, '#14b8a6');
    barG.addColorStop(1, '#f59e0b');
    ctx.fillStyle = barG;
    ctx.fill();

    // 90% marker
    const mX = 72 + Math.round(430 * 0.9);
    ctx.fillStyle = '#dc2626';
    ctx.fillRect(mX, 480, 4, 34);
    ctx.font = '800 13px "Noto Sans TC", sans-serif';
    ctx.fillText('90% 滿分線', mX - 32, 530);

    // Right Side: Skill Badges (2x2 Trophy Grid)
    const gridX = 560, gridY = 148, colW = 325, rowH = 220;
    info.badges.slice(0, 4).forEach((b, idx) => {
      const col = idx % 2;
      const row = Math.floor(idx / 2);
      const cx = gridX + col * colW + 155;
      const cy = gridY + row * rowH + 62;

      // Ambient gold glow if unlocked
      if (b.unlocked) {
        const rg = ctx.createRadialGradient(cx, cy, 10, cx, cy, 74);
        rg.addColorStop(0, 'rgba(250, 204, 21, 0.36)');
        rg.addColorStop(1, 'rgba(250, 204, 21, 0)');
        ctx.fillStyle = rg;
        ctx.beginPath();
        ctx.arc(cx, cy, 74, 0, Math.PI * 2);
        ctx.fill();
      }

      // Hexagon emblem
      ctx.save();
      ctx.translate(cx, cy);
      ctx.beginPath();
      for (let k = 0; k < 6; k++) {
        const ang = (Math.PI / 3) * k - Math.PI / 2;
        const px = Math.cos(ang) * 52;
        const py = Math.sin(ang) * 52;
        if (k === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.closePath();
      if (b.unlocked) {
        const hg = ctx.createLinearGradient(-45, -45, 45, 45);
        hg.addColorStop(0, b.cA);
        hg.addColorStop(1, b.cB);
        ctx.fillStyle = hg;
      } else {
        ctx.fillStyle = '#e2e8f0';
      }
      ctx.fill();
      ctx.lineWidth = 3.8;
      ctx.strokeStyle = b.unlocked ? '#0f172a' : '#94a3b8';
      ctx.stroke();

      // Inner white hexagon line (matching on-screen SVG)
      ctx.beginPath();
      for (let k = 0; k < 6; k++) {
        const ang = (Math.PI / 3) * k - Math.PI / 2;
        const px = Math.cos(ang) * 43;
        const py = Math.sin(ang) * 43;
        if (k === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.closePath();
      ctx.lineWidth = 2.2;
      ctx.strokeStyle = 'rgba(255, 255, 255, 0.72)';
      ctx.stroke();

      ctx.font = '38px sans-serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.globalAlpha = b.unlocked ? 1 : 0.45;
      ctx.fillText(b.icon, 0, 2);
      ctx.globalAlpha = 1;

      // Top-right golden star circle when unlocked (matching on-screen SVG)
      if (b.unlocked) {
        ctx.beginPath();
        ctx.arc(32, -32, 11, 0, Math.PI * 2);
        ctx.fillStyle = '#fde047';
        ctx.fill();
        ctx.lineWidth = 2.4;
        ctx.strokeStyle = '#0f172a';
        ctx.stroke();
        ctx.fillStyle = '#0f172a';
        ctx.font = '900 13px sans-serif';
        ctx.fillText('★', 32, -31.5);
      }
      ctx.restore();

      // Status pill
      ctx.textAlign = 'center';
      ctx.textBaseline = 'alphabetic';
      roundRect(cx - 58, cy + 60, 116, 24, 12);
      ctx.fillStyle = b.unlocked ? '#0f172a' : '#e2e8f0';
      ctx.fill();
      ctx.fillStyle = b.unlocked ? '#fde047' : '#64748b';
      ctx.font = '900 12px "JetBrains Mono", monospace';
      ctx.fillText(b.unlocked ? '★ UNLOCKED' : `進度 ${b.pct}%`, cx, cy + 76);

      // Title & description
      ctx.fillStyle = '#0f172a';
      ctx.font = '900 20px "Noto Sans TC", sans-serif';
      ctx.fillText(b.title, cx, cy + 105);

      ctx.fillStyle = '#475569';
      ctx.font = '700 13.5px "Noto Sans TC", sans-serif';
      ctx.fillText(b.desc.slice(0, 28), cx, cy + 127);

      // Slim progress bar under badge
      roundRect(cx - 80, cy + 138, 160, 7, 3.5);
      ctx.fillStyle = 'rgba(148, 163, 184, 0.35)';
      ctx.fill();
      const miniW = Math.max(4, Math.round((160 * Math.min(100, b.pct)) / 100));
      roundRect(cx - 80, cy + 138, miniW, 7, 3.5);
      if (b.unlocked) {
        const mg = ctx.createLinearGradient(cx - 80, 0, cx + 80, 0);
        mg.addColorStop(0, '#10b981');
        mg.addColorStop(1, '#f59e0b');
        ctx.fillStyle = mg;
      } else {
        ctx.fillStyle = '#64748b';
      }
      ctx.fill();
    });

    // Bottom verification strip
    roundRect(72, H - 122, W - 144, 52, 12);
    ctx.fillStyle = '#ffffff';
    ctx.fill();
    ctx.lineWidth = 2;
    ctx.setLineDash([6, 4]);
    ctx.strokeStyle = '#334155';
    ctx.stroke();
    ctx.setLineDash([]);

    ctx.textAlign = 'center';
    ctx.fillStyle = '#0f172a';
    ctx.font = '800 15px "JetBrains Mono", monospace';
    ctx.fillText(info.scanStr, W / 2, H - 90);

    // Trigger download
    const a = document.createElement('a');
    const safeId = (info.sNo || info.sName || 'student').replace(/[^A-Za-z0-9_\-\u4e00-\u9fff]/g, '');
    a.download = `nLearn_${info.chCode}_${safeId}.png`;
    a.href = canvas.toDataURL('image/png');
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
  }

  window.addEventListener('nlh:cast-updated', () => renderChapterStats());
  window.addEventListener('load', () => renderChapterStats());
  setTimeout(() => renderChapterStats(), 60);

  // 2.55 Anti-Skip YouTube IFrame Player Modal Tracker
  let ytApiLoaded = false;
  let ytApiReady = Boolean(window.YT && window.YT.Player);
  const ytReadyQueue = [];
  const prevYtCb = window.onYouTubeIframeAPIReady;
  window.onYouTubeIframeAPIReady = function () {
    ytApiReady = true;
    if (typeof prevYtCb === 'function') prevYtCb();
    while (ytReadyQueue.length) ytReadyQueue.shift()();
  };

  function ensureYtApi(cb) {
    if (ytApiReady && window.YT && window.YT.Player) { cb(); return; }
    ytReadyQueue.push(cb);
    if (!ytApiLoaded) {
      ytApiLoaded = true;
      const s = document.createElement('script');
      s.src = 'https://www.youtube.com/iframe_api';
      document.head.appendChild(s);
    }
  }

  const ytModal = document.createElement('div');
  ytModal.className = 'py-modal-backdrop yt-fullscreen-backdrop';
  ytModal.innerHTML = `
    <div class="py-modal-card yt-fullscreen-card" role="dialog" aria-modal="true" aria-label="教學影片播放器">
      <div class="py-modal-head">
        <h3 id="ytModalTitle">🎬 教學影片（滿版防快轉學習追蹤）</h3>
        <button type="button" class="py-modal-close" aria-label="關閉">✕</button>
      </div>
      <div class="py-modal-body yt-fullscreen-body">
        <div class="yt-modal-player-wrap yt-fullscreen-player"><div id="ytPlayerMount"></div></div>
        <div class="yt-progress-panel">
          <div class="yt-prog-head">
            <span id="ytProgText">有效觀看進度：0%</span>
            <span id="ytProgStatus" style="color:#b91c1c;">尚未達標（目標 80%）</span>
          </div>
          <div class="yt-prog-bar"><div class="yt-prog-fill" id="ytProgFill" style="width:0%;"></div></div>
          <div class="yt-prog-note" id="ytProgNote">系統以每 2 秒為單位記錄實際看過的區段（直接拉動進度條不會計分），看滿 80% 自動解鎖 🎬 專注觀影徽章！</div>
        </div>
      </div>
    </div>
  `;
  document.body.appendChild(ytModal);

  let activeYtPlayer = null;
  let activeYtTimer = null;

  function loadYtBuckets(ytId) {
    try {
      const arr = JSON.parse(localStorage.getItem('nlh_py_yt_' + curFileForStats + '_' + ytId) || '[]');
      return new Set(Array.isArray(arr) ? arr : []);
    } catch (_) { return new Set(); }
  }
  function saveYtBuckets(ytId, set) {
    try { localStorage.setItem('nlh_py_yt_' + curFileForStats + '_' + ytId, JSON.stringify(Array.from(set))); } catch (_) {}
  }

  function updateYtTriggerLabel(btn, pct, done, watchedSec, dur) {
    const base = btn.getAttribute('data-yt-title') || '教學影片';
    btn.classList.toggle('done', done);
    const subEl = btn.querySelector('.yt-card-sub');
    if (btn.classList.contains('head-media-btn')) {
      btn.textContent = done ? `✅ Demo（${pct}%）` : `🎬 Demo（${pct}%）`;
    } else if (subEl) {
      const secInfo = dur > 0 ? `（實看 ${watchedSec}s / ${Math.round(dur)}s）` : (watchedSec > 0 ? `（實看約 ${watchedSec}s）` : '');
      subEl.textContent = done
        ? `✅ 已看 ${pct}% ${secInfo} · 🎬 專注觀影徽章已解鎖！`
        : `📊 目前有效觀看 ${pct}% ${secInfo} · 目標 80% 解鎖觀影徽章`;
    } else {
      btn.textContent = done ? `✅ ${base}（已看 ${pct}%）` : `🎬 ${base}（已看 ${pct}%）`;
    }
  }

  function closeYtModal() {
    if (activeYtTimer) { clearInterval(activeYtTimer); activeYtTimer = null; }
    if (activeYtPlayer && typeof activeYtPlayer.destroy === 'function') {
      try { activeYtPlayer.destroy(); } catch (_) {}
      activeYtPlayer = null;
    }
    const wrap = ytModal.querySelector('.yt-modal-player-wrap');
    if (wrap) wrap.innerHTML = '<div id="ytPlayerMount"></div>';
    ytModal.classList.remove('open');
  }
  ytModal.querySelector('.py-modal-close').addEventListener('click', closeYtModal);
  ytModal.addEventListener('click', (e) => { if (e.target === ytModal) closeYtModal(); });

  function openYtModal(btn) {
    pauseAllInlineYt();
    const ytId = btn.getAttribute('data-yt-id');
    const title = btn.getAttribute('data-yt-title') || '教學影片';
    const goal = parseInt(btn.getAttribute('data-yt-goal') || '80', 10);
    const iid = btn.dataset.iid;
    if (!ytId) return;

    closeYtModal();
    ytModal.querySelector('#ytModalTitle').textContent = '🎬 ' + title;
    ytModal.classList.add('open');

    const buckets = loadYtBuckets(ytId);
    const progText = ytModal.querySelector('#ytProgText');
    const progStatus = ytModal.querySelector('#ytProgStatus');
    const progFill = ytModal.querySelector('#ytProgFill');

    function refreshProgress(dur) {
      if (dur > 0) {
        try { localStorage.setItem('nlh_py_yt_dur_' + curFileForStats + '_' + ytId, String(Math.round(dur))); } catch (_) {}
      }
      const totalBuckets = dur > 0 ? Math.max(1, Math.ceil(dur / 2)) : 0;
      const pct = totalBuckets > 0 ? Math.min(100, Math.round((buckets.size / totalBuckets) * 100)) : 0;
      const watchedSec = Math.min(Math.round(dur || 0), buckets.size * 2);
      const done = pct >= goal || completedInteractions.has(iid + '-done');
      if (progText) progText.textContent = dur > 0
        ? `有效觀看進度：${pct}%（已實看約 ${watchedSec} 秒 / 總長 ${Math.round(dur)} 秒）`
        : `有效觀看進度：${pct}%`;
      if (progFill) progFill.style.width = pct + '%';
      if (progStatus) {
        progStatus.textContent = done ? '✅ 已達標！已解鎖 🎬 專注觀影徽章' : `尚未達標（目標 ${goal}%）`;
        progStatus.style.color = done ? '#15803d' : '#b91c1c';
      }
      updateYtTriggerLabel(btn, pct, done, watchedSec, dur);
      if (pct >= goal) recordInteraction(iid + '-done');
      else renderChapterStats();
    }

    ensureYtApi(() => {
      activeYtPlayer = new window.YT.Player('ytPlayerMount', {
        videoId: ytId,
        playerVars: { rel: 0, modestbranding: 1, origin: location.origin },
        events: {
          onReady: (ev) => refreshProgress(ev.target.getDuration()),
          onStateChange: (ev) => {
            if (ev.data === window.YT.PlayerState.PLAYING) {
              recordInteraction(iid + '-start');
              if (!activeYtTimer) {
                activeYtTimer = setInterval(() => {
                  if (!activeYtPlayer || typeof activeYtPlayer.getCurrentTime !== 'function') return;
                  if (activeYtPlayer.getPlayerState() !== window.YT.PlayerState.PLAYING) return;
                  const t = activeYtPlayer.getCurrentTime();
                  const d = activeYtPlayer.getDuration();
                  buckets.add(Math.floor(t / 2));
                  saveYtBuckets(ytId, buckets);
                  refreshProgress(d);
                }, 1000);
              }
            } else if (ev.data === window.YT.PlayerState.ENDED) {
              refreshProgress(ev.target.getDuration());
            }
          }
        }
      });
    });
  }

  // 2.56 Inline Full-Slide YouTube Player Support
  const inlineYtPlayers = new Map();
  let inlineYtTimers = new Map();

  function mountInlineYtOnSlide(slideEl) {
    const panel = slideEl && slideEl.querySelector('.yt-slide-panel[data-yt-inline]');
    if (!panel) return;
    const ytId = panel.getAttribute('data-yt-inline');
    const goal = parseInt(panel.getAttribute('data-yt-goal') || '80', 10);
    const mountId = 'ytInlinePlayer_' + ytId;
    const matchTrigger = allYtTriggers.find(b => b.getAttribute('data-yt-id') === ytId);
    const iid = matchTrigger ? matchTrigger.dataset.iid : ('yt-inline-' + ytId);

    const textEl = panel.querySelector('.yt-inline-text');
    const statusEl = panel.querySelector('.yt-inline-status');
    const fillEl = panel.querySelector('.yt-inline-fill');

    function refreshInline(dur) {
      if (dur > 0) {
        try { localStorage.setItem('nlh_py_yt_dur_' + curFileForStats + '_' + ytId, String(Math.round(dur))); } catch (_) {}
      }
      const buckets = loadYtBuckets(ytId);
      const totalBuckets = dur > 0 ? Math.max(1, Math.ceil(dur / 2)) : 0;
      const pct = totalBuckets > 0 ? Math.min(100, Math.round((buckets.size / totalBuckets) * 100)) : 0;
      const watchedSec = dur > 0 ? Math.min(Math.round(dur), buckets.size * 2) : buckets.size * 2;
      const done = pct >= goal || completedInteractions.has(iid + '-done');
      if (textEl) textEl.textContent = dur > 0
        ? `有效觀看進度：${pct}%（已實看約 ${watchedSec} 秒 / 總長 ${Math.round(dur)} 秒 · 快轉不計分）`
        : `有效觀看進度：${pct}%`;
      if (fillEl) fillEl.style.width = pct + '%';
      if (statusEl) {
        statusEl.textContent = done ? '✅ 已達標！已解鎖 🎬 專注觀影徽章' : `尚未達標（目標 ${goal}% 解鎖 🎬 專注觀影徽章）`;
        statusEl.style.color = done ? '#15803d' : '#b91c1c';
      }
      if (pct >= goal) recordInteraction(iid + '-done');
      else renderChapterStats();
    }

    if (inlineYtPlayers.has(ytId)) {
      const p = inlineYtPlayers.get(ytId);
      if (p && typeof p.getDuration === 'function') refreshInline(p.getDuration());
      return;
    }

    ensureYtApi(() => {
      if (inlineYtPlayers.has(ytId)) return;
      const player = new window.YT.Player(mountId, {
        videoId: ytId,
        playerVars: { rel: 0, modestbranding: 1, origin: location.origin },
        events: {
          onReady: (ev) => refreshInline(ev.target.getDuration()),
          onStateChange: (ev) => {
            if (ev.data === window.YT.PlayerState.PLAYING) {
              recordInteraction(iid + '-start');
              if (!inlineYtTimers.has(ytId)) {
                const timer = setInterval(() => {
                  if (!player || typeof player.getCurrentTime !== 'function') return;
                  if (player.getPlayerState() !== window.YT.PlayerState.PLAYING) return;
                  const t = player.getCurrentTime();
                  const d = player.getDuration();
                  const b = loadYtBuckets(ytId);
                  b.add(Math.floor(t / 2));
                  saveYtBuckets(ytId, b);
                  refreshInline(d);
                }, 1000);
                inlineYtTimers.set(ytId, timer);
              }
            } else if (ev.data === window.YT.PlayerState.ENDED) {
              refreshInline(ev.target.getDuration());
            }
          }
        }
      });
      inlineYtPlayers.set(ytId, player);
    });
  }

  function pauseAllInlineYt() {
    inlineYtPlayers.forEach((p) => {
      try { if (p && typeof p.pauseVideo === 'function') p.pauseVideo(); } catch (_) {}
    });
  }

  window.addEventListener('nlh:jump-yt', () => {
    const idx = slides.findIndex(s => s.querySelector('.yt-slide-panel'));
    if (idx >= 0) goTo(idx);
  });

  // Restore saved YouTube button badges on load
  allYtTriggers.forEach(btn => {
    const ytId = btn.getAttribute('data-yt-id');
    const goal = parseInt(btn.getAttribute('data-yt-goal') || '80', 10);
    const iid = btn.dataset.iid;
    const buckets = loadYtBuckets(ytId);
    let dur = 0;
    try { dur = Number(localStorage.getItem('nlh_py_yt_dur_' + curFileForStats + '_' + ytId) || 0); } catch (_) {}
    const totalBuckets = dur > 0 ? Math.max(1, Math.ceil(dur / 2)) : 0;
    const pct = totalBuckets > 0 ? Math.min(100, Math.round((buckets.size / totalBuckets) * 100)) : (completedInteractions.has(iid + '-done') ? 100 : 0);
    const watchedSec = dur > 0 ? Math.min(Math.round(dur), buckets.size * 2) : buckets.size * 2;
    const done = pct >= goal || completedInteractions.has(iid + '-done');
    if (pct > 0 || done) {
      updateYtTriggerLabel(btn, pct, done, watchedSec, dur);
    }
  });

  // 2.6 Progressive Reveal Card Decks (.reveal-deck)
  function initRevealDecks() {
    document.querySelectorAll('.reveal-deck').forEach(deck => {
      const cards = Array.from(deck.querySelectorAll('.reveal-card'));
      if (!cards.length) return;
      const ctrl = deck.querySelector('.reveal-controls');
      const nextBtn = ctrl?.querySelector('.reveal-next-btn');
      const allBtn = ctrl?.querySelector('.reveal-all-btn');
      const pill = ctrl?.querySelector('.reveal-progress-pill');

      function updateDeckUI() {
        const revealedCnt = cards.filter(c => !c.classList.contains('is-locked')).length;
        if (pill) pill.textContent = `已揭曉 ${revealedCnt} / ${cards.length} 張`;
        if (nextBtn) nextBtn.disabled = revealedCnt >= cards.length;
      }

      function revealCard(card) {
        if (!card.classList.contains('is-locked')) return;
        card.classList.remove('is-locked');
        card.classList.add('is-revealed');
        recordInteraction(card.dataset.iid);
        updateDeckUI();
      }

      cards.forEach((c, i) => {
        if (i === 0 && !c.classList.contains('is-locked')) {
          recordInteraction(c.dataset.iid);
        }
        c.addEventListener('click', (e) => {
          e.stopPropagation();
          revealCard(c);
        });
      });

      if (nextBtn) {
        nextBtn.addEventListener('click', (e) => {
          e.stopPropagation();
          const locked = cards.find(c => c.classList.contains('is-locked'));
          if (locked) revealCard(locked);
        });
      }
      if (allBtn) {
        allBtn.addEventListener('click', (e) => {
          e.stopPropagation();
          cards.forEach(c => revealCard(c));
        });
      }
      updateDeckUI();
    });
  }
  initRevealDecks();

  // 3. Global click bindings
  document.addEventListener('click', (e) => {
    const ytBtn = e.target.closest('.yt-video-trigger[data-yt-id]');
    if (ytBtn) {
      e.stopPropagation();
      openYtModal(ytBtn);
      return;
    }
    const vBtn = e.target.closest('.voice-btn[data-audio-id]');
    if (vBtn) {
      e.stopPropagation();
      recordInteraction(vBtn.dataset.iid);
      toggleVoice(vBtn);
      return;
    }
    const runBtn = e.target.closest('.run-btn');
    if (runBtn) {
      e.stopPropagation();
      const r = runBtn.closest('.py-runner');
      if (r) { recordInteraction(r.dataset.iid + '-run'); runFull(r); }
      return;
    }
    const stepBtn = e.target.closest('.step-btn');
    if (stepBtn) {
      e.stopPropagation();
      const r = stepBtn.closest('.py-runner');
      if (r) {
        recordInteraction(r.dataset.iid + '-step');
        const prev = runnerStates.has(r) ? runnerStates.get(r) : -1;
        renderStep(r, prev + 1);
      }
      return;
    }
    const resetBtn = e.target.closest('.reset-btn');
    if (resetBtn) {
      e.stopPropagation();
      const r = resetBtn.closest('.py-runner');
      if (r) resetRunner(r);
      return;
    }
    const expBtn = e.target.closest('.code-explain-btn');
    if (expBtn) {
      e.stopPropagation();
      const r = expBtn.closest('.py-runner');
      if (r) { recordInteraction(r.dataset.iid + '-explain'); openCodeExplain(r); }
      return;
    }
    const rev = e.target.closest('.reveal-pill');
    if (rev) {
      e.stopPropagation();
      rev.textContent = rev.getAttribute('data-answer') || rev.textContent;
      rev.classList.add('revealed');
      recordInteraction(rev.dataset.iid);
      return;
    }
    const opt = e.target.closest('.quiz-opt');
    if (opt) {
      e.stopPropagation();
      const box = opt.closest('.quiz-box');
      if (!box) return;
      const ans = box.getAttribute('data-answer');
      const chosen = opt.getAttribute('data-opt');
      const explain = box.getAttribute('data-explain') || '';
      box.querySelectorAll('.quiz-opt').forEach(b => b.classList.remove('correct', 'wrong'));
      const fb = box.querySelector('.quiz-fb');
      if (chosen === ans) {
        opt.classList.add('correct');
        recordInteraction(box.dataset.iid);
        if (fb) { fb.className = 'quiz-fb show ok'; fb.innerHTML = '✅ <strong>答對了！</strong> ' + explain; }
      } else {
        opt.classList.add('wrong');
        if (fb) { fb.className = 'quiz-fb show no'; fb.innerHTML = '❌ <strong>答錯了，再仔細想想看！</strong> 請重新選擇其他選項。'; }
      }
    }
  });

  // 4. Side < > arrows + Dark mode toggle + Jump menu
  const stage = document.querySelector('.deck-stage');
  let sidePrevBtn = null, sideNextBtn = null;
  if (stage) {
    sidePrevBtn = document.createElement('button');
    sidePrevBtn.type = 'button';
    sidePrevBtn.className = 'side-nav-btn side-prev';
    sidePrevBtn.innerHTML = '&#8249;';
    sidePrevBtn.title = '上一頁 (←)';
    sidePrevBtn.addEventListener('click', () => goTo(current - 1));
    stage.insertBefore(sidePrevBtn, stage.firstChild);

    sideNextBtn = document.createElement('button');
    sideNextBtn.type = 'button';
    sideNextBtn.className = 'side-nav-btn side-next';
    sideNextBtn.innerHTML = '&#8250;';
    sideNextBtn.title = '下一頁 (→)';
    sideNextBtn.addEventListener('click', () => goTo(current + 1));
    stage.appendChild(sideNextBtn);
  }

  const topbarRight = document.querySelector('.topbar-right');
  const counterEl = document.getElementById('slideCounter');
  let themeBtn = null;
  function applyTheme(isDark) {
    document.body.classList.toggle('dark-mode', isDark);
    if (themeBtn) {
      themeBtn.textContent = isDark ? '☀️ 淺色' : '🌙 深色';
      themeBtn.classList.toggle('active', isDark);
    }
  }
  if (topbarRight) {
    pageStatusPill = document.createElement('span');
    pageStatusPill.className = 'page-status-pill status-red';
    pageStatusPill.title = '本頁互動完成狀態（🟢已完成 / 🟡進行中 / 🔴待互動）';
    topbarRight.insertBefore(pageStatusPill, counterEl || null);

    themeBtn = document.createElement('button');
    themeBtn.type = 'button';
    themeBtn.className = 'tb-btn';
    themeBtn.title = '切換深色／淺色模式 (快捷鍵 D)';
    themeBtn.addEventListener('click', () => {
      const next = !document.body.classList.contains('dark-mode');
      try { localStorage.setItem('nlh_lang_theme', next ? 'dark' : 'light'); } catch (_) {}
      applyTheme(next);
    });
    topbarRight.insertBefore(themeBtn, counterEl || null);
    let savedDark = false;
    try { savedDark = localStorage.getItem('nlh_lang_theme') === 'dark'; } catch (_) {}
    applyTheme(savedDark);
  }

  const progressFill = document.getElementById('progressFill');
  const progressTrack = document.getElementById('progressTrack');
  if (progressTrack) {
    const strip = document.createElement('div');
    strip.className = 'page-dots-strip';
    slides.forEach((s, i) => {
      const dot = document.createElement('button');
      dot.type = 'button';
      dot.className = 'page-dot-btn status-red';
      dot.addEventListener('click', () => goTo(i));
      strip.appendChild(dot);
      pageDotBtns.push(dot);
    });
    progressTrack.parentNode.replaceChild(strip, progressTrack);
  }
  const prevBtn = document.getElementById('prevBtn');
  const nextBtn = document.getElementById('nextBtn');
  const jumpBtn = document.getElementById('jumpBtn');
  const jumpMenu = document.getElementById('jumpMenu');

  // Chapter navigation (Ch 01 <-> Ch 02 <-> Ch 03)
  const CHAPTERS = [
    { file: 'py01_intro.html', label: 'Ch 01：導論、AI 時代與開發環境' },
    { file: 'py02_basics.html', label: 'Ch 02：基本元素、型態、字串與檔案讀寫' },
    { file: 'py03_control_flow.html', label: 'Ch 03：流程控制與 Pythonic 底層慣用法' }
  ];
  const curFile = (location.pathname.split('/').pop() || '').trim();
  const chIdx = CHAPTERS.findIndex(c => c.file === curFile);
  if (prevBtn && nextBtn && chIdx !== -1) {
    const lg = document.createElement('div');
    lg.className = 'bottom-nav-group';
    const prevCh = document.createElement('a');
    prevCh.className = 'tb-btn ch-btn' + (chIdx === 0 ? ' disabled' : '');
    prevCh.textContent = '« 上一章';
    prevCh.href = chIdx > 0 ? CHAPTERS[chIdx - 1].file : '#';
    prevCh.title = chIdx > 0 ? ('前往 ' + CHAPTERS[chIdx - 1].label) : '已經是第一章';
    prevBtn.parentNode.insertBefore(lg, prevBtn);
    lg.appendChild(prevCh);
    lg.appendChild(prevBtn);

    const rg = document.createElement('div');
    rg.className = 'bottom-nav-group';
    const nextCh = document.createElement('a');
    nextCh.className = 'tb-btn ch-btn' + (chIdx === CHAPTERS.length - 1 ? ' disabled' : '');
    nextCh.textContent = '下一章 »';
    nextCh.href = chIdx < CHAPTERS.length - 1 ? CHAPTERS[chIdx + 1].file : '#';
    nextCh.title = chIdx < CHAPTERS.length - 1 ? ('前往 ' + CHAPTERS[chIdx + 1].label) : '已經是最後一章';
    nextBtn.parentNode.insertBefore(rg, nextBtn);
    rg.appendChild(nextBtn);
    rg.appendChild(nextCh);
  }

  if (jumpMenu) {
    slides.forEach((s, i) => {
      const title = s.getAttribute('data-title') || ('第 ' + (i + 1) + ' 頁');
      const btn = document.createElement('button');
      btn.className = 'jump-item';
      btn.innerHTML = '<span class="jump-num">' + (i + 1) + '</span><span>' + title + '</span>';
      btn.addEventListener('click', () => { goTo(i); jumpMenu.classList.remove('open'); });
      jumpMenu.appendChild(btn);
    });
  }

  function goTo(idx) {
    if (idx < 0) idx = 0;
    if (idx >= slides.length) idx = slides.length - 1;
    stopVoice();
    pauseAllInlineYt();
    modal.classList.remove('open');
    slides.forEach((s, i) => s.classList.toggle('active', i === idx));
    current = idx;
    mountInlineYtOnSlide(slides[current]);
    if (counterEl) counterEl.textContent = (current + 1) + ' / ' + slides.length;
    if (progressFill) progressFill.style.width = (((current + 1) / slides.length) * 100) + '%';
    if (prevBtn) prevBtn.disabled = current === 0;
    if (nextBtn) nextBtn.disabled = current === slides.length - 1;
    if (sidePrevBtn) sidePrevBtn.disabled = current === 0;
    if (sideNextBtn) sideNextBtn.disabled = current === slides.length - 1;
    if (jumpMenu) jumpMenu.querySelectorAll('.jump-item').forEach((it, i) => it.classList.toggle('current', i === current));
    recordInteraction('slide-' + current);
    refreshPageStatusIndicators();
    history.replaceState(null, '', '#' + (current + 1));
  }

  if (prevBtn) prevBtn.addEventListener('click', () => goTo(current - 1));
  if (nextBtn) nextBtn.addEventListener('click', () => goTo(current + 1));
  if (progressTrack) {
    progressTrack.addEventListener('click', (e) => {
      const rect = progressTrack.getBoundingClientRect();
      goTo(Math.min(slides.length - 1, Math.max(0, Math.floor(((e.clientX - rect.left) / rect.width) * slides.length))));
    });
  }
  if (jumpBtn && jumpMenu) {
    jumpBtn.addEventListener('click', (e) => { e.stopPropagation(); jumpMenu.classList.toggle('open'); });
    document.addEventListener('click', () => jumpMenu.classList.remove('open'));
  }

  document.addEventListener('keydown', (e) => {
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
    if (e.key === 'Escape') {
      if (ytModal.classList.contains('open')) closeYtModal();
      else if (modal.classList.contains('open')) modal.classList.remove('open');
      else window.location.href = '../index.html';
      return;
    }
    if (modal.classList.contains('open') || ytModal.classList.contains('open')) return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') { e.preventDefault(); goTo(current + 1); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); goTo(current - 1); }
    else if (e.key === 'd' || e.key === 'D') { if (themeBtn) themeBtn.click(); }
  });

  const hashNum = parseInt((location.hash || '').replace('#', ''), 10);
  goTo(!isNaN(hashNum) && hashNum >= 1 && hashNum <= slides.length ? hashNum - 1 : 0);
})();
