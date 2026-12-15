/* nlh-learn Japanese Manga Interactive Deck Runtime (Pre-generated Kyoko MP3 + Chapter Nav + Grammar Modal + Quiz) */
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
      audio.playbackRate = slowMode ? 0.72 : 1.0;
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
      utt.rate = slowMode ? 0.72 : 0.96;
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

  // ===== 1. Inject Previous / Next Chapter buttons in bottom bar =====
  const bottomBar = document.querySelector('.deck-bottombar');
  const prevBtn = document.getElementById('prevBtn');
  const nextBtn = document.getElementById('nextBtn');
  const curFile = (location.pathname.split('/').pop() || '').trim();
  const chIdx = CHAPTERS.findIndex(c => c.file === curFile);

  if (bottomBar && prevBtn && nextBtn && chIdx !== -1) {
    const leftGroup = document.createElement('div');
    leftGroup.className = 'bottom-nav-group';
    const prevCh = document.createElement('a');
    prevCh.className = 'tb-btn ch-btn' + (chIdx === 0 ? ' disabled' : '');
    prevCh.textContent = '« 上一章';
    if (chIdx > 0) {
      prevCh.href = CHAPTERS[chIdx - 1].file;
      prevCh.title = '前往 ' + CHAPTERS[chIdx - 1].label;
    } else {
      prevCh.href = '#';
      prevCh.title = '已經是第一章';
    }
    prevBtn.parentNode.insertBefore(leftGroup, prevBtn);
    leftGroup.appendChild(prevCh);
    leftGroup.appendChild(prevBtn);

    const rightGroup = document.createElement('div');
    rightGroup.className = 'bottom-nav-group';
    const nextCh = document.createElement('a');
    nextCh.className = 'tb-btn ch-btn' + (chIdx === CHAPTERS.length - 1 ? ' disabled' : '');
    nextCh.textContent = '下一章 »';
    if (chIdx < CHAPTERS.length - 1) {
      nextCh.href = CHAPTERS[chIdx + 1].file;
      nextCh.title = '前往 ' + CHAPTERS[chIdx + 1].label;
    } else {
      nextCh.href = '#';
      nextCh.title = '已經是最後一章';
    }
    nextBtn.parentNode.insertBefore(rightGroup, nextBtn);
    rightGroup.appendChild(nextBtn);
    rightGroup.appendChild(nextCh);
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

  // ===== 3. Grammar Explanation Modal =====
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
            <div class="jp-main" id="mJpMain" style="font-size:1.22rem;"></div>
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

  // UI controls
  const counterEl = document.getElementById('slideCounter');
  const progressFill = document.getElementById('progressFill');
  const progressTrack = document.getElementById('progressTrack');
  const speedBtn = document.getElementById('speedBtn');
  const romajiBtn = document.getElementById('romajiBtn');
  const speakSlideBtn = document.getElementById('speakSlideBtn');
  const jumpBtn = document.getElementById('jumpBtn');
  const jumpMenu = document.getElementById('jumpMenu');

  // Dark / Light mode toggle (persisted across Japanese & Korean courses)
  const topbarRight = document.querySelector('.topbar-right');
  let themeBtn = null;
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
      const charBtn = document.createElement('button');
      charBtn.type = 'button';
      charBtn.className = 'tb-btn';
      charBtn.textContent = '🎨 角色';
      charBtn.title = '自訂老師、朋友與本人的頭像與名字';
      charBtn.addEventListener('click', () => window.NLearnCustomizer.open('jp'));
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

  // Inject large side < and > arrows flanking the slide card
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
      btn.className = 'jump-item';
      btn.innerHTML = '<span class="jump-num">' + (i + 1) + '</span><span>' + title + '</span>';
      btn.addEventListener('click', () => {
        goTo(i);
        jumpMenu.classList.remove('open');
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
    slides.forEach((s, i) => s.classList.toggle('active', i === idx));
    current = idx;
    if (counterEl) counterEl.textContent = (current + 1) + ' / ' + slides.length;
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
      speedBtn.textContent = slowMode ? '🐢 慢速 (0.7x)' : '🐇 標準語速';
      speedBtn.classList.toggle('active', slowMode);
      if (currentAudio) currentAudio.playbackRate = slowMode ? 0.72 : 1.0;
    });
  }

  if (romajiBtn) {
    romajiBtn.addEventListener('click', () => {
      document.body.classList.toggle('hide-romaji');
      const hidden = document.body.classList.contains('hide-romaji');
      romajiBtn.textContent = hidden ? 'Aa 顯示拼音' : 'Aa 隱藏拼音';
      romajiBtn.classList.toggle('active', hidden);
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
      jumpMenu.classList.toggle('open');
    });
    document.addEventListener('click', () => jumpMenu.classList.remove('open'));
  }

  // Keyboard shortcuts
  document.addEventListener('keydown', (e) => {
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
    if (e.key === 'Escape') {
      if (modalBackdrop.classList.contains('open')) {
        closeExplainModal();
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
