/* nlh-learn Japanese Interactive Deck Runtime (Mobile-First Responsive + Kyoko MP3 + Swipe + Container Tables + Grammar Modal) */
(function () {
  const slides = Array.from(document.querySelectorAll('.slide'));
  if (!slides.length) return;

  const CHAPTERS = [
    { file: 'jp01_greetings.html', label: 'Unit 01：初次見面與日常寒暄' },
    { file: 'jp02_restaurant.html', label: 'Unit 02：日本餐廳點餐與美食' },
    { file: 'jp03_shopping.html', label: 'Unit 03：逛街購物與超商結帳' },
    { file: 'jp04_transport.html', label: 'Unit 04：交通問路與旅遊移動' },
    { file: 'jp05_daily_smalltalk.html', label: 'Unit 05：日常聊天與救急日語' }
  ];

  let current = 0;
  let slowMode = false;
  let activeEl = null;
  let currentAudio = null;
  let seqCancelled = false;

  function stopAudio() {
    if (currentAudio) {
      try {
        currentAudio.pause();
        currentAudio.currentTime = 0;
      } catch (_) {}
      currentAudio = null;
    }
    if ('speechSynthesis' in window) {
      try { window.speechSynthesis.cancel(); } catch (_) {}
    }
    if (activeEl) {
      activeEl.classList.remove('speaking');
      activeEl = null;
    }
  }

  function speakJP(text, el, onEnd) {
    if (!text) return;
    stopAudio();

    const map = window.JP_AUDIO_MAP || {};
    const fname = map[text];

    if (fname) {
      const audio = new Audio('../audio/' + fname);
      audio.playbackRate = slowMode ? 0.58 : 0.75;
      currentAudio = audio;
      if (el) {
        activeEl = el;
        el.classList.add('speaking');
      }
      audio.onended = () => {
        if (currentAudio === audio) currentAudio = null;
        if (activeEl === el) {
          el.classList.remove('speaking');
          activeEl = null;
        }
        if (onEnd) onEnd();
      };
      audio.onerror = () => {
        if (currentAudio === audio) currentAudio = null;
        if (activeEl === el) {
          el.classList.remove('speaking');
          activeEl = null;
        }
        if (onEnd) onEnd();
      };
      audio.play().catch(() => {
        if (onEnd) onEnd();
      });
      return;
    }

    if ('speechSynthesis' in window) {
      const voices = window.speechSynthesis.getVoices();
      const kyoko = voices.find(v => /kyoko|google 日本語|nanami/i.test(v.name));
      const utt = new SpeechSynthesisUtterance(text);
      utt.lang = 'ja-JP';
      if (kyoko) utt.voice = kyoko;
      utt.rate = slowMode ? 0.58 : 0.75;
      if (el) {
        activeEl = el;
        el.classList.add('speaking');
      }
      utt.onend = utt.onerror = () => {
        if (activeEl === el) {
          el.classList.remove('speaking');
          activeEl = null;
        }
        if (onEnd) onEnd();
      };
      window.speechSynthesis.speak(utt);
    }
  }

  function playSequence(items) {
    if (!items.length) return;
    seqCancelled = false;
    let idx = 0;
    function next() {
      if (seqCancelled || idx >= items.length) return;
      const el = items[idx++];
      const txt = el.getAttribute('data-say');
      speakJP(txt, el, () => {
        if (!seqCancelled) setTimeout(next, 260);
      });
    }
    next();
  }

  // ===== 0. Responsive Table Wrapping & Column Labels (for @container stacked cards) =====
  document.querySelectorAll('.jp-table').forEach((table) => {
    const headers = Array.from(table.querySelectorAll('thead th')).map((th) => th.textContent.trim());
    if (headers.length) {
      table.querySelectorAll('tbody tr').forEach((tr) => {
        Array.from(tr.children).forEach((cell, colIdx) => {
          if (cell.tagName === 'TD' && headers[colIdx]) {
            cell.setAttribute('data-label', headers[colIdx]);
          }
        });
      });
    }
    if (!table.parentElement || !table.parentElement.classList.contains('table-wrapper')) {
      const wrap = document.createElement('div');
      wrap.className = 'table-wrapper';
      wrap.setAttribute('tabindex', '0');
      wrap.setAttribute('role', 'region');
      const slideTitle = table.closest('.slide')?.getAttribute('data-title') || '對照表';
      wrap.setAttribute('aria-label', slideTitle);
      table.parentNode.insertBefore(wrap, table);
      wrap.appendChild(table);
    }
  });

  // Mark final slide footer link row for clean mobile wrapping
  const lastSlide = slides[slides.length - 1];
  if (lastSlide) {
    const endLink = lastSlide.querySelector('a.tb-btn[href="../index.html"]');
    if (endLink && endLink.parentElement && endLink.parentElement.parentElement === lastSlide) {
      endLink.parentElement.classList.add('slide-end-nav');
      endLink.parentElement.removeAttribute('style');
    }
  }

  // ===== 1. Mobile-First Bottom Bar Structure (Progress on top, thumb controls below) =====
  const bottomBar = document.querySelector('.deck-bottombar');
  const prevBtn = document.getElementById('prevBtn');
  const nextBtn = document.getElementById('nextBtn');
  const progressTrack = document.getElementById('progressTrack');
  const curFile = (location.pathname.split('/').pop() || '').trim();
  const chIdx = CHAPTERS.findIndex(c => c.file === curFile);

  if (prevBtn) {
    prevBtn.innerHTML = '<span class="tb-label-short">‹ 上頁</span><span class="tb-label-full">← 上一頁</span>';
    prevBtn.setAttribute('aria-label', '上一頁');
  }
  if (nextBtn) {
    nextBtn.innerHTML = '<span class="tb-label-short">下頁 ›</span><span class="tb-label-full">下一頁 →</span>';
    nextBtn.setAttribute('aria-label', '下一頁');
  }

  if (bottomBar && prevBtn && nextBtn) {
    const controlsWrap = document.createElement('div');
    controlsWrap.className = 'bottom-controls';

    const leftGroup = document.createElement('div');
    leftGroup.className = 'bottom-nav-group nav-left';

    const rightGroup = document.createElement('div');
    rightGroup.className = 'bottom-nav-group nav-right';

    if (chIdx !== -1) {
      const prevCh = document.createElement('a');
      prevCh.className = 'tb-btn ch-btn' + (chIdx === 0 ? ' disabled' : '');
      prevCh.innerHTML = '<span class="tb-label-short">« 上章</span><span class="tb-label-full">« 上一章</span>';
      if (chIdx > 0) {
        prevCh.href = CHAPTERS[chIdx - 1].file;
        prevCh.title = '前往 ' + CHAPTERS[chIdx - 1].label;
      } else {
        prevCh.href = '#';
        prevCh.title = '已經是第一章';
        prevCh.setAttribute('aria-disabled', 'true');
      }
      leftGroup.appendChild(prevCh);
    }
    leftGroup.appendChild(prevBtn);

    rightGroup.appendChild(nextBtn);
    if (chIdx !== -1) {
      const nextCh = document.createElement('a');
      nextCh.className = 'tb-btn ch-btn' + (chIdx === CHAPTERS.length - 1 ? ' disabled' : '');
      nextCh.innerHTML = '<span class="tb-label-short">下章 »</span><span class="tb-label-full">下一章 »</span>';
      if (chIdx < CHAPTERS.length - 1) {
        nextCh.href = CHAPTERS[chIdx + 1].file;
        nextCh.title = '前往 ' + CHAPTERS[chIdx + 1].label;
      } else {
        nextCh.href = '#';
        nextCh.title = '已經是最後一章';
        nextCh.setAttribute('aria-disabled', 'true');
      }
      rightGroup.appendChild(nextCh);
    }

    controlsWrap.appendChild(leftGroup);
    controlsWrap.appendChild(rightGroup);

    // Put progressTrack first for mobile thumb ergonomics; desktop CSS uses order: 1/2/3
    if (progressTrack) {
      bottomBar.insertBefore(progressTrack, bottomBar.firstChild);
    }
    bottomBar.appendChild(controlsWrap);
  }

  // ===== 2. Inject "📖 解析" button on every speak-bubble & speak-card =====
  document.querySelectorAll('.speak-bubble, .speak-card').forEach(card => {
    const spkIcon = card.querySelector('.spk-icon');
    if (!spkIcon || card.querySelector('.explain-btn')) return;
    const wrap = document.createElement('div');
    wrap.className = 'spk-actions';
    spkIcon.parentNode.insertBefore(wrap, spkIcon);
    wrap.appendChild(spkIcon);

    const expBtn = document.createElement('button');
    expBtn.type = 'button';
    expBtn.className = 'explain-btn';
    expBtn.textContent = '📖 解析';
    expBtn.title = '查看逐詞拆解與文法說明';
    wrap.appendChild(expBtn);
  });

  // ===== 3. Grammar Explanation Modal (Mobile Bottom Sheet) =====
  const modalBackdrop = document.createElement('div');
  modalBackdrop.className = 'jp-modal-backdrop';
  modalBackdrop.innerHTML = `
    <div class="jp-modal-card" role="dialog" aria-modal="true" aria-label="句型與文法解析">
      <div class="jp-modal-head">
        <h3>🐱 もち老師句型與文法解析</h3>
        <button type="button" class="jp-modal-close" aria-label="關閉">✕</button>
      </div>
      <div class="jp-modal-body">
        <div class="jp-modal-sentence">
          <div>
            <div class="jp-main" id="mJpMain"></div>
            <div class="romaji" id="mRomaji" style="display:block;"></div>
            <div class="zh-meaning" id="mZh"></div>
          </div>
          <button type="button" class="tb-btn primary" id="mSpeakBtn">🔊 朗讀</button>
        </div>
        <div class="jp-modal-sec">
          <div class="jp-modal-sec-title">🧩 逐詞拆解（單字與助詞）</div>
          <div class="jp-modal-sec-text" id="mBreakdown"></div>
        </div>
        <div class="jp-modal-sec">
          <div class="jp-modal-sec-title">📘 文法重點與句型結構</div>
          <div class="jp-modal-sec-text" id="mGrammar"></div>
        </div>
        <div class="jp-modal-sec">
          <div class="jp-modal-sec-title">💬 實用情境與替換小撇步</div>
          <div class="jp-modal-sec-text" id="mUsage"></div>
        </div>
      </div>
    </div>
  `;
  document.body.appendChild(modalBackdrop);

  const mJpMain = modalBackdrop.querySelector('#mJpMain');
  const mRomaji = modalBackdrop.querySelector('#mRomaji');
  const mZh = modalBackdrop.querySelector('#mZh');
  const mSpeakBtn = modalBackdrop.querySelector('#mSpeakBtn');
  const mBreakdown = modalBackdrop.querySelector('#mBreakdown');
  const mGrammar = modalBackdrop.querySelector('#mGrammar');
  const mUsage = modalBackdrop.querySelector('#mUsage');
  const mClose = modalBackdrop.querySelector('.jp-modal-close');
  let modalSayText = '';

  function openExplainModal(card) {
    closeToolsPanel();
    if (jumpMenu) jumpMenu.classList.remove('open');
    const sayText = card.getAttribute('data-say') || '';
    modalSayText = sayText;
    const jpEl = card.querySelector('.jp-main');
    const romEl = card.querySelector('.romaji');
    const zhEl = card.querySelector('.zh-meaning');
    mJpMain.innerHTML = jpEl ? jpEl.innerHTML : sayText;
    mRomaji.textContent = romEl ? romEl.textContent : '';
    mZh.textContent = zhEl ? zhEl.textContent.replace(/中文：點擊揭曉意思/, '') : '';

    const expMap = window.JP_EXPLAIN_MAP || {};
    const info = expMap[sayText];
    if (info) {
      mBreakdown.textContent = info.breakdown || '—';
      mGrammar.textContent = info.grammar || '—';
      mUsage.textContent = info.usage || '—';
    } else {
      mBreakdown.textContent = sayText;
      mGrammar.textContent = '此句為初級高頻實用句型，建議搭配假名注音與標準／慢速音檔反覆跟讀。';
      mUsage.textContent = '可直接套用於本單元的日本日常或旅遊情境。';
    }
    modalBackdrop.classList.add('open');
    const bodyEl = modalBackdrop.querySelector('.jp-modal-body');
    if (bodyEl) bodyEl.scrollTop = 0;
  }

  function closeExplainModal() {
    modalBackdrop.classList.remove('open');
  }

  mClose.addEventListener('click', closeExplainModal);
  modalBackdrop.addEventListener('click', (e) => {
    if (e.target === modalBackdrop) closeExplainModal();
  });
  mSpeakBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    seqCancelled = true;
    speakJP(modalSayText, mSpeakBtn);
  });

  // ===== 4. Bind click-to-speak & interactions =====
  document.addEventListener('click', (e) => {
    const expBtn = e.target.closest('.explain-btn');
    if (expBtn) {
      e.stopPropagation();
      const card = expBtn.closest('.speak-bubble, .speak-card');
      if (card) openExplainModal(card);
      return;
    }

    const playAllBtn = e.target.closest('[data-play-all]');
    if (playAllBtn) {
      e.stopPropagation();
      const slide = slides[current];
      const items = Array.from(slide.querySelectorAll('[data-say]'));
      playSequence(items);
      return;
    }

    const spkEl = e.target.closest('[data-say]');
    if (spkEl) {
      e.stopPropagation();
      seqCancelled = true;
      speakJP(spkEl.getAttribute('data-say'), spkEl);
      return;
    }

    const revEl = e.target.closest('.reveal-pill');
    if (revEl) {
      e.stopPropagation();
      revEl.textContent = revEl.getAttribute('data-answer') || revEl.textContent;
      revEl.classList.add('revealed');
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
      const sayAfter = opt.getAttribute('data-say-opt');
      box.querySelectorAll('.quiz-opt').forEach(b => b.classList.remove('correct', 'wrong'));
      const fb = box.querySelector('.quiz-fb');
      if (chosen === ans) {
        opt.classList.add('correct');
        if (fb) {
          fb.className = 'quiz-fb show ok';
          fb.innerHTML = '✅ <strong>答對了！</strong> ' + explain;
        }
      } else {
        opt.classList.add('wrong');
        const rightBtn = box.querySelector('.quiz-opt[data-opt="' + ans + '"]');
        if (rightBtn) rightBtn.classList.add('correct');
        if (fb) {
          fb.className = 'quiz-fb show no';
          fb.innerHTML = '❌ <strong>差一點！正確答案是 ' + ans + '。</strong> ' + explain;
        }
      }
      if (sayAfter) {
        seqCancelled = true;
        speakJP(sayAfter, opt);
      }
      return;
    }
  });

  // ===== 5. Topbar Controls, Mobile Tools Panel & Shared Scripts =====
  const counterEl = document.getElementById('slideCounter');
  const progressFill = document.getElementById('progressFill');
  const speedBtn = document.getElementById('speedBtn');
  const romajiBtn = document.getElementById('romajiBtn');
  const speakSlideBtn = document.getElementById('speakSlideBtn');
  const jumpBtn = document.getElementById('jumpBtn');
  const jumpMenu = document.getElementById('jumpMenu');
  const homeLink = document.querySelector('.topbar-left > a.tb-btn');

  if (homeLink) {
    homeLink.classList.add('tb-home-btn');
    homeLink.innerHTML = '←<span class="tb-label-full"> 日語首頁</span>';
    homeLink.setAttribute('aria-label', '返回日語課程首頁');
  }

  let jumpCounterInline = null;
  if (jumpBtn) {
    jumpBtn.innerHTML = '📑 <span class="tb-label-full">章節跳頁</span><span class="jump-counter-inline" id="jumpCounterInline">1 / ' + slides.length + '</span> ▾';
    jumpBtn.setAttribute('aria-haspopup', 'true');
    jumpBtn.setAttribute('aria-expanded', 'false');
    jumpCounterInline = document.getElementById('jumpCounterInline');
  }

  if (speakSlideBtn) {
    speakSlideBtn.innerHTML = '🔊 <span class="tb-label-short">朗讀</span><span class="tb-label-full">朗讀本頁</span>';
  }

  const topbarRight = document.querySelector('.topbar-right');
  let themeBtn = null;
  let charBtn = null;

  function applyTheme(isDark) {
    document.body.classList.toggle('dark-mode', isDark);
    if (themeBtn) {
      themeBtn.textContent = isDark ? '☀️ 淺色' : '🌙 深色';
      themeBtn.classList.toggle('active', isDark);
    }
  }

  if (topbarRight) {
    themeBtn = document.createElement('button');
    themeBtn.type = 'button';
    themeBtn.className = 'tb-btn';
    themeBtn.title = '切換深色／淺色模式 (快捷鍵 D)';
    themeBtn.addEventListener('click', () => {
      const next = !document.body.classList.contains('dark-mode');
      try { localStorage.setItem('nlh_lang_theme', next ? 'dark' : 'light'); } catch (_) {}
      applyTheme(next);
    });

    const counterRef = document.getElementById('slideCounter');
    if (window.NLearnCustomizer) {
      charBtn = document.createElement('button');
      charBtn.type = 'button';
      charBtn.className = 'tb-btn';
      charBtn.textContent = '🎨 角色';
      charBtn.title = '自訂老師、朋友與本人的頭像與名字';
      charBtn.addEventListener('click', () => {
        closeToolsPanel();
        window.NLearnCustomizer.open('jp');
      });
      topbarRight.insertBefore(charBtn, counterRef || null);
    }
    topbarRight.insertBefore(themeBtn, counterRef || null);

    let savedDark = false;
    try { savedDark = localStorage.getItem('nlh_lang_theme') === 'dark'; } catch (_) {}
    applyTheme(savedDark);
  }

  if (window.NLearnCustomizer) {
    const modalHeadTitle = modalBackdrop.querySelector('.jp-modal-head h3');
    window.NLearnCustomizer.init('jp', (prefs) => {
      if (modalHeadTitle) {
        modalHeadTitle.textContent = '🐱 ' + prefs.jp.teacher.name + '句型與文法解析';
      }
    });
  }
  if (window.NLearnStudy) {
    window.NLearnStudy.init({ base: '../../', course: 'japanese' });
  }

  // Group secondary toolbar buttons into a mobile-first popover panel
  let toolsToggleBtn = null;
  let toolsPanel = null;

  function closeToolsPanel() {
    if (toolsPanel) toolsPanel.classList.remove('open');
    if (toolsToggleBtn) toolsToggleBtn.setAttribute('aria-expanded', 'false');
  }

  function updateToolsDot() {
    if (!toolsToggleBtn) return;
    const active = slowMode || document.body.classList.contains('hide-romaji');
    toolsToggleBtn.classList.toggle('has-active-setting', active);
  }

  if (topbarRight) {
    toolsToggleBtn = document.createElement('button');
    toolsToggleBtn.type = 'button';
    toolsToggleBtn.id = 'toolsToggleBtn';
    toolsToggleBtn.className = 'tb-btn topbar-tools-toggle';
    toolsToggleBtn.setAttribute('aria-expanded', 'false');
    toolsToggleBtn.setAttribute('aria-controls', 'topbarToolsPanel');
    toolsToggleBtn.setAttribute('aria-label', '開啟學習設定與工具');
    toolsToggleBtn.innerHTML = '⚙️<span class="tb-label-short"> 設定</span><span class="tools-dot" aria-hidden="true"></span>';

    toolsPanel = document.createElement('div');
    toolsPanel.id = 'topbarToolsPanel';
    toolsPanel.className = 'topbar-tools-panel';
    toolsPanel.innerHTML = '<div class="topbar-tools-title"><span>⚙️ 學習設定與工具</span><span>點選即可即時切換</span></div><div class="topbar-tools-grid"></div>';
    const toolsGrid = toolsPanel.querySelector('.topbar-tools-grid');

    const secondaryBtns = [
      speedBtn,
      romajiBtn,
      charBtn,
      themeBtn,
      document.getElementById('stSlideBtn')
    ].filter(Boolean);

    secondaryBtns.forEach((btn) => toolsGrid.appendChild(btn));

    const stBtn = document.getElementById('stSlideBtn');
    if (stBtn) {
      stBtn.addEventListener('click', () => closeToolsPanel());
    }

    const counterRef = document.getElementById('slideCounter');
    topbarRight.insertBefore(toolsToggleBtn, counterRef || null);
    topbarRight.insertBefore(toolsPanel, counterRef || null);

    toolsToggleBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      const willOpen = !toolsPanel.classList.contains('open');
      if (jumpMenu) {
        jumpMenu.classList.remove('open');
        if (jumpBtn) jumpBtn.setAttribute('aria-expanded', 'false');
      }
      toolsPanel.classList.toggle('open', willOpen);
      toolsToggleBtn.setAttribute('aria-expanded', willOpen ? 'true' : 'false');
    });

    toolsPanel.addEventListener('click', (e) => {
      e.stopPropagation();
    });
  }

  // ===== 6. Side Navigation Arrows (Desktop only via CSS) =====
  const stage = document.querySelector('.deck-stage');
  let sidePrevBtn = null;
  let sideNextBtn = null;
  if (stage) {
    sidePrevBtn = document.createElement('button');
    sidePrevBtn.type = 'button';
    sidePrevBtn.className = 'side-nav-btn side-prev';
    sidePrevBtn.innerHTML = '&#8249;';
    sidePrevBtn.title = '上一頁 (←)';
    sidePrevBtn.setAttribute('aria-label', '上一頁');
    sidePrevBtn.addEventListener('click', () => goTo(current - 1));
    stage.insertBefore(sidePrevBtn, stage.firstChild);

    sideNextBtn = document.createElement('button');
    sideNextBtn.type = 'button';
    sideNextBtn.className = 'side-nav-btn side-next';
    sideNextBtn.innerHTML = '&#8250;';
    sideNextBtn.title = '下一頁 (→)';
    sideNextBtn.setAttribute('aria-label', '下一頁');
    sideNextBtn.addEventListener('click', () => goTo(current + 1));
    stage.appendChild(sideNextBtn);
  }

  if (jumpMenu) {
    slides.forEach((s, i) => {
      const title = s.getAttribute('data-title') || ('第 ' + (i + 1) + ' 頁');
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'jump-item';
      btn.innerHTML = '<span class="jump-num">' + (i + 1) + '</span><span>' + title + '</span>';
      btn.addEventListener('click', () => {
        goTo(i);
        jumpMenu.classList.remove('open');
        if (jumpBtn) jumpBtn.setAttribute('aria-expanded', 'false');
      });
      jumpMenu.appendChild(btn);
    });
  }

  function goTo(idx) {
    if (idx < 0) idx = 0;
    if (idx >= slides.length) idx = slides.length - 1;
    seqCancelled = true;
    stopAudio();
    closeExplainModal();
    closeToolsPanel();
    slides.forEach((s, i) => s.classList.toggle('active', i === idx));
    current = idx;
    slides[current].scrollTop = 0;

    const label = (current + 1) + ' / ' + slides.length;
    if (counterEl) counterEl.textContent = label;
    if (jumpCounterInline) jumpCounterInline.textContent = label;
    if (progressFill) progressFill.style.width = (((current + 1) / slides.length) * 100) + '%';
    if (prevBtn) prevBtn.disabled = current === 0;
    if (nextBtn) nextBtn.disabled = current === slides.length - 1;
    if (sidePrevBtn) sidePrevBtn.disabled = current === 0;
    if (sideNextBtn) sideNextBtn.disabled = current === slides.length - 1;
    if (jumpMenu) {
      jumpMenu.querySelectorAll('.jump-item').forEach((it, i) => {
        it.classList.toggle('current', i === current);
      });
    }
    history.replaceState(null, '', '#' + (current + 1));
  }

  if (prevBtn) prevBtn.addEventListener('click', () => goTo(current - 1));
  if (nextBtn) nextBtn.addEventListener('click', () => goTo(current + 1));

  if (progressTrack) {
    progressTrack.addEventListener('click', (e) => {
      const rect = progressTrack.getBoundingClientRect();
      const ratio = (e.clientX - rect.left) / rect.width;
      goTo(Math.min(slides.length - 1, Math.max(0, Math.floor(ratio * slides.length))));
    });
  }

  if (speedBtn) {
    speedBtn.addEventListener('click', () => {
      slowMode = !slowMode;
      speedBtn.textContent = slowMode ? '🐢 更慢速 (0.58x)' : '🐇 標準語速';
      speedBtn.classList.toggle('active', slowMode);
      if (currentAudio) currentAudio.playbackRate = slowMode ? 0.58 : 0.75;
      updateToolsDot();
    });
  }

  if (romajiBtn) {
    romajiBtn.addEventListener('click', () => {
      document.body.classList.toggle('hide-romaji');
      const hidden = document.body.classList.contains('hide-romaji');
      romajiBtn.textContent = hidden ? 'Aa 顯示拼音' : 'Aa 隱藏拼音';
      romajiBtn.classList.toggle('active', hidden);
      updateToolsDot();
    });
  }

  if (speakSlideBtn) {
    speakSlideBtn.addEventListener('click', () => {
      const items = Array.from(slides[current].querySelectorAll('[data-say]'));
      if (items.length) playSequence(items);
    });
  }

  if (jumpBtn && jumpMenu) {
    jumpBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      closeToolsPanel();
      const willOpen = !jumpMenu.classList.contains('open');
      jumpMenu.classList.toggle('open', willOpen);
      jumpBtn.setAttribute('aria-expanded', willOpen ? 'true' : 'false');
    });
  }

  document.addEventListener('click', () => {
    if (jumpMenu) {
      jumpMenu.classList.remove('open');
      if (jumpBtn) jumpBtn.setAttribute('aria-expanded', 'false');
    }
    closeToolsPanel();
  });

  // ===== 7. Mobile Touch Swipe Navigation =====
  if (stage) {
    let touchStartX = 0;
    let touchStartY = 0;
    let touchStartTime = 0;
    let swipeIgnored = false;

    stage.addEventListener('touchstart', (e) => {
      if (e.touches.length !== 1) {
        swipeIgnored = true;
        return;
      }
      const isAnyModalOpen =
        modalBackdrop.classList.contains('open') ||
        (toolsPanel && toolsPanel.classList.contains('open')) ||
        (jumpMenu && jumpMenu.classList.contains('open')) ||
        (window.NLearnCustomizer && window.NLearnCustomizer.isOpen()) ||
        (window.NLearnStudy && window.NLearnStudy.isOpen());

      if (isAnyModalOpen) {
        swipeIgnored = true;
        return;
      }

      // Allow native horizontal scroll if inside an actually-scrollable table wrapper
      const tblWrap = e.target.closest('.table-wrapper');
      if (tblWrap && tblWrap.scrollWidth > tblWrap.clientWidth + 4) {
        swipeIgnored = true;
        return;
      }

      swipeIgnored = false;
      touchStartX = e.touches[0].clientX;
      touchStartY = e.touches[0].clientY;
      touchStartTime = Date.now();
    }, { passive: true });

    stage.addEventListener('touchend', (e) => {
      if (swipeIgnored || !e.changedTouches.length) return;
      const dx = e.changedTouches[0].clientX - touchStartX;
      const dy = e.changedTouches[0].clientY - touchStartY;
      const dt = Date.now() - touchStartTime;

      if (dt < 650 && Math.abs(dx) > 56 && Math.abs(dx) > Math.abs(dy) * 1.45) {
        if (dx < 0 && current < slides.length - 1) {
          goTo(current + 1);
        } else if (dx > 0 && current > 0) {
          goTo(current - 1);
        }
      }
    }, { passive: true });

    // One-time subtle swipe hint on touch screens
    try {
      const isCoarse = window.matchMedia && window.matchMedia('(pointer: coarse)').matches;
      if (isCoarse && !sessionStorage.getItem('jp_swipe_hint_shown')) {
        sessionStorage.setItem('jp_swipe_hint_shown', '1');
        const hint = document.createElement('div');
        hint.className = 'swipe-hint-pill';
        hint.textContent = '👈 左右滑動或點下方按鈕翻頁 👉';
        document.body.appendChild(hint);
        requestAnimationFrame(() => hint.classList.add('show'));
        setTimeout(() => {
          hint.classList.remove('show');
          setTimeout(() => hint.remove(), 400);
        }, 2600);
      }
    } catch (_) {}
  }

  // ===== 8. Keyboard shortcuts (Desktop) =====
  document.addEventListener('keydown', (e) => {
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
    if (e.key === 'Escape') {
      if (modalBackdrop.classList.contains('open')) {
        closeExplainModal();
      } else if (toolsPanel && toolsPanel.classList.contains('open')) {
        closeToolsPanel();
      } else if (jumpMenu && jumpMenu.classList.contains('open')) {
        jumpMenu.classList.remove('open');
        if (jumpBtn) jumpBtn.setAttribute('aria-expanded', 'false');
      } else {
        window.location.href = '../index.html';
      }
      return;
    }
    if (modalBackdrop.classList.contains('open') || (window.NLearnCustomizer && window.NLearnCustomizer.isOpen()) || (window.NLearnStudy && window.NLearnStudy.isOpen())) return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {
      e.preventDefault();
      goTo(current + 1);
    } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
      e.preventDefault();
      goTo(current - 1);
    } else if (e.key === 'Home') {
      goTo(0);
    } else if (e.key === 'End') {
      goTo(slides.length - 1);
    } else if (e.key === 'r' || e.key === 'R') {
      if (romajiBtn) romajiBtn.click();
    } else if (e.key === 's' || e.key === 'S') {
      if (speakSlideBtn) speakSlideBtn.click();
    } else if (e.key === 'd' || e.key === 'D') {
      if (themeBtn) themeBtn.click();
    }
  });

  const hashNum = parseInt((location.hash || '').replace('#', ''), 10);
  if (!isNaN(hashNum) && hashNum >= 1 && hashNum <= slides.length) {
    goTo(hashNum - 1);
  } else {
    goTo(0);
  }
})();
