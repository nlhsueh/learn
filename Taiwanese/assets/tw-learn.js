/* oLearn Taiwanese -> Mandarin Tablet Flashcard Runtime */
(function () {
  const deck = window.TW_DECK;
  if (!deck || !Array.isArray(deck.items) || !deck.items.length) return;

  const TW_UNITS = [
    { id: 'tw01_food', file: 'tw01_food.html', title: '單元 01：日常食物' },
    { id: 'tw02_stocks', file: 'tw02_stocks.html', title: '單元 02：台灣股票與理財' },
    { id: 'tw03_home', file: 'tw03_home.html', title: '單元 03：家中物品' }
  ];
  const PROGRESS_KEY = 'tw_progress_v1';

  const items = deck.items;
  const unitId = deck.unitId || 'tw_unit';
  const unitIdx = TW_UNITS.findIndex(u => u.id === unitId);
  const nextUnit = unitIdx >= 0 && unitIdx < TW_UNITS.length - 1 ? TW_UNITS[unitIdx + 1] : null;
  const totalPages = items.length + 1; // +1 final listening review page
  let current = 0;

  function loadAllProgress() {
    try {
      const raw = JSON.parse(localStorage.getItem(PROGRESS_KEY) || '{}');
      return raw && typeof raw === 'object' ? raw : {};
    } catch (_) {
      return {};
    }
  }

  function loadUnitVisited() {
    const all = loadAllProgress();
    const rec = all[unitId];
    if (rec && Array.isArray(rec.visited)) {
      return new Set(rec.visited.filter(n => typeof n === 'number' && n >= 0 && n < items.length));
    }
    return new Set();
  }

  const visited = loadUnitVisited();

  function saveUnitProgress() {
    const all = loadAllProgress();
    const arr = Array.from(visited).filter(n => n < items.length).sort((a, b) => a - b);
    all[unitId] = {
      visited: arr,
      count: arr.length,
      total: items.length,
      completed: arr.length >= items.length,
      updatedAt: Date.now()
    };
    try { localStorage.setItem(PROGRESS_KEY, JSON.stringify(all)); } catch (_) {}
  }

  let activeAudio = null;
  let seqTimer = null;
  let playToken = 0;

  let showZhuyin = localStorage.getItem('tw_show_zhuyin') !== '0';
  let autoPlay = localStorage.getItem('tw_auto_play') === '1';

  const stage = document.getElementById('twStage');
  const counterEl = document.getElementById('twCounter');
  const prevBtn = document.getElementById('twPrevBtn');
  const nextBtn = document.getElementById('twNextBtn');
  const dotsWrap = document.getElementById('twDots');
  const zhuyinBtn = document.getElementById('twZhuyinBtn');
  const autoBtn = document.getElementById('twAutoBtn');

  function syncPrefsUI() {
    document.body.classList.toggle('hide-zhuyin', !showZhuyin);
    if (zhuyinBtn) {
      zhuyinBtn.classList.toggle('active', showZhuyin);
      zhuyinBtn.textContent = showZhuyin ? '注音：開' : '注音：關';
    }
    if (autoBtn) {
      autoBtn.classList.toggle('active', autoPlay);
      autoBtn.textContent = autoPlay ? '自動唸：開' : '自動唸：關';
    }
  }
  syncPrefsUI();

  if (zhuyinBtn) {
    zhuyinBtn.addEventListener('click', () => {
      showZhuyin = !showZhuyin;
      try { localStorage.setItem('tw_show_zhuyin', showZhuyin ? '1' : '0'); } catch (_) {}
      syncPrefsUI();
    });
  }
  if (autoBtn) {
    autoBtn.addEventListener('click', () => {
      autoPlay = !autoPlay;
      try { localStorage.setItem('tw_auto_play', autoPlay ? '1' : '0'); } catch (_) {}
      syncPrefsUI();
    });
  }

  function clearHighlights() {
    document.querySelectorAll('.is-speaking, .is-waiting').forEach((el) => {
      el.classList.remove('is-speaking', 'is-waiting');
    });
    const statusEl = document.getElementById('twSentStatus');
    if (statusEl) statusEl.textContent = '👆 點這裡聽造句';
  }

  function stopAudio() {
    playToken++;
    if (seqTimer) { clearTimeout(seqTimer); seqTimer = null; }
    if (activeAudio) {
      try { activeAudio.pause(); activeAudio.currentTime = 0; } catch (_) {}
      activeAudio = null;
    }
    if (window.speechSynthesis) {
      try { window.speechSynthesis.cancel(); } catch (_) {}
    }
    clearHighlights();
  }

  function playClip(src, fallbackText, rate, onEnd) {
    const myToken = playToken;
    const finish = () => {
      if (myToken !== playToken) return;
      if (typeof onEnd === 'function') onEnd();
    };
    if (src) {
      const a = new Audio(src);
      a.playbackRate = rate || 1.0;
      activeAudio = a;
      let done = false;
      const doneOnce = () => {
        if (done) return;
        done = true;
        finish();
      };
      a.addEventListener('ended', doneOnce, { once: true });
      a.addEventListener('error', () => {
        if (done || myToken !== playToken) return;
        speakFallback(fallbackText, rate, doneOnce);
      }, { once: true });
      a.play().catch(() => {
        if (done || myToken !== playToken) return;
        speakFallback(fallbackText, rate, doneOnce);
      });
    } else {
      speakFallback(fallbackText, rate, finish);
    }
  }

  function speakFallback(text, rate, onEnd) {
    if (!text || !window.speechSynthesis) {
      if (typeof onEnd === 'function') onEnd();
      return;
    }
    const u = new SpeechSynthesisUtterance(text);
    u.lang = 'zh-TW';
    u.rate = (rate || 1.0) * 0.9;
    u.onend = () => { if (typeof onEnd === 'function') onEnd(); };
    u.onerror = () => { if (typeof onEnd === 'function') onEnd(); };
    window.speechSynthesis.speak(u);
  }

  const ZH_DEFAULT_RATE = 0.80; // Slow, clear Mandarin by default for seniors
  const TW_DEFAULT_RATE = 1.05; // Natural brisk Taiwanese Hokkien

  // Click Chinese word / button: Mandarin word (slow) -> pause 1.0s -> Mandarin sentence (slow)
  function playChineseOnly(item) {
    stopAudio();
    const myToken = playToken;
    const wordBox = document.getElementById('twWordBox');
    const sentBox = document.getElementById('twSentBox');
    const sentStatus = document.getElementById('twSentStatus');

    if (wordBox) wordBox.classList.add('is-speaking');

    playClip(item.zhWordAudio, item.zhWord, ZH_DEFAULT_RATE, () => {
      if (myToken !== playToken) return;
      if (wordBox) wordBox.classList.remove('is-speaking');
      if (sentBox) sentBox.classList.add('is-waiting');
      if (sentStatus) sentStatus.textContent = '⏳ 停頓一下，唸中文造句…';

      seqTimer = setTimeout(() => {
        if (myToken !== playToken) return;
        if (sentBox) {
          sentBox.classList.remove('is-waiting');
          sentBox.classList.add('is-speaking');
        }
        if (sentStatus) sentStatus.textContent = '🔊 正在唸中文造句…';

        playClip(item.zhSentAudio, item.zhSent, ZH_DEFAULT_RATE, () => {
          if (myToken !== playToken) return;
          clearHighlights();
        });
      }, 1000);
    });
  }

  // Click Left Photo: Full 4-step sequence -> 中文詞 -> 中文造句 -> 台語詞 -> 台語造句
  function playFullSequence(item) {
    stopAudio();
    const myToken = playToken;
    const photoPane = document.getElementById('twPhotoPane');
    const wordBox = document.getElementById('twWordBox');
    const sentBox = document.getElementById('twSentBox');
    const cmpBtn = document.getElementById('twCompareBtn');
    const twSentEl = document.getElementById('twSentTw');
    const sentStatus = document.getElementById('twSentStatus');

    if (photoPane) photoPane.classList.add('is-speaking');
    if (wordBox) wordBox.classList.add('is-speaking');

    // Step 1: Mandarin word (slow)
    playClip(item.zhWordAudio, item.zhWord, ZH_DEFAULT_RATE, () => {
      if (myToken !== playToken) return;
      if (wordBox) wordBox.classList.remove('is-speaking');
      if (sentBox) sentBox.classList.add('is-waiting');
      if (sentStatus) sentStatus.textContent = '⏳ 停頓一下，唸中文造句…';

      // Step 2: Mandarin sentence (slow)
      seqTimer = setTimeout(() => {
        if (myToken !== playToken) return;
        if (sentBox) {
          sentBox.classList.remove('is-waiting');
          sentBox.classList.add('is-speaking');
        }
        if (sentStatus) sentStatus.textContent = '🔊 正在唸中文造句…';

        playClip(item.zhSentAudio, item.zhSent, ZH_DEFAULT_RATE, () => {
          if (myToken !== playToken) return;
          if (sentBox) sentBox.classList.remove('is-speaking');
          if (sentStatus) sentStatus.textContent = '🗣️ 接著唸台語對照…';

          // Step 3: Taiwanese word (normal/brisk)
          seqTimer = setTimeout(() => {
            if (myToken !== playToken) return;
            if (cmpBtn) cmpBtn.classList.add('is-speaking');

            playClip(item.twAudio, item.twWord, TW_DEFAULT_RATE, () => {
              if (myToken !== playToken) return;
              if (cmpBtn) cmpBtn.classList.remove('is-speaking');
              if (!item.twSentAudio) { clearHighlights(); return; }

              // Step 4: Taiwanese sentence (normal/brisk)
              seqTimer = setTimeout(() => {
                if (myToken !== playToken) return;
                if (twSentEl) twSentEl.classList.add('is-speaking');
                if (sentStatus) sentStatus.textContent = '🗣️ 正在唸台語造句…';

                playClip(item.twSentAudio, item.twSent, TW_DEFAULT_RATE, () => {
                  if (myToken !== playToken) return;
                  clearHighlights();
                });
              }, 650);
            });
          }, 850);
        });
      }, 1000);
    });
  }

  function playSentenceOnly(item) {
    stopAudio();
    const myToken = playToken;
    const sentBox = document.getElementById('twSentBox');
    const sentStatus = document.getElementById('twSentStatus');
    if (sentBox) sentBox.classList.add('is-speaking');
    if (sentStatus) sentStatus.textContent = '🔊 正在唸中文造句…';
    playClip(item.zhSentAudio, item.zhSent, ZH_DEFAULT_RATE, () => {
      if (myToken !== playToken) return;
      clearHighlights();
    });
  }

  function playTaiwaneseOnly(item) {
    stopAudio();
    const myToken = playToken;
    const cmpBtn = document.getElementById('twCompareBtn');
    const twSentEl = document.getElementById('twSentTw');
    const sentStatus = document.getElementById('twSentStatus');
    if (cmpBtn) cmpBtn.classList.add('is-speaking');
    playClip(item.twAudio, item.twWord, TW_DEFAULT_RATE, () => {
      if (myToken !== playToken) return;
      if (cmpBtn) cmpBtn.classList.remove('is-speaking');
      if (!item.twSentAudio) { clearHighlights(); return; }
      seqTimer = setTimeout(() => {
        if (myToken !== playToken) return;
        if (twSentEl) twSentEl.classList.add('is-speaking');
        if (sentStatus) sentStatus.textContent = '🗣️ 正在唸台語造句…';
        playClip(item.twSentAudio, item.twSent, TW_DEFAULT_RATE, () => {
          if (myToken !== playToken) return;
          clearHighlights();
        });
      }, 650);
    });
  }

  function playTaiwaneseSentenceOnly(item) {
    if (!item.twSentAudio) return;
    stopAudio();
    const myToken = playToken;
    const twSentEl = document.getElementById('twSentTw');
    const sentStatus = document.getElementById('twSentStatus');
    if (twSentEl) twSentEl.classList.add('is-speaking');
    if (sentStatus) sentStatus.textContent = '🗣️ 正在唸台語造句…';
    playClip(item.twSentAudio, item.twSent, TW_DEFAULT_RATE, () => {
      if (myToken !== playToken) return;
      clearHighlights();
    });
  }

  // Review Quiz State
  let quizOrder = [];
  let quizPos = 0;
  let quizTarget = null;

  function startQuizRound() {
    if (!quizOrder.length) {
      quizOrder = items.map((_, i) => i).sort(() => Math.random() - 0.5);
      quizPos = 0;
    }
    const targetIdx = quizOrder[quizPos % quizOrder.length];
    quizTarget = items[targetIdx];
    const others = items.filter((_, i) => i !== targetIdx).sort(() => Math.random() - 0.5).slice(0, 3);
    const choices = [quizTarget, ...others].sort(() => Math.random() - 0.5);

    stage.innerHTML = `
      <div class="tw-quiz-wrap">
        <div class="tw-quiz-head">
          <h2 class="tw-quiz-title">🎉 輕鬆小複習：聽聲音，點出對的食物！</h2>
          <div style="display:flex;gap:10px;flex-wrap:wrap;">
            <button type="button" class="tw-act-btn zh-main" id="twQuizListen" style="min-height:54px;padding:0 22px;">🔊 再聽一次中文</button>
            <button type="button" class="tw-act-btn tw-btn" id="twQuizHint" style="min-height:54px;padding:0 18px;">🗣️ 聽台語提示</button>
          </div>
        </div>
        <div class="tw-quiz-grid">
          ${choices.map((c) => `
            <button type="button" class="tw-q-opt" data-slug="${c.slug}">
              <img src="${c.img}" alt="${c.zhWord}">
              <div>
                <div class="tw-q-opt-word">${c.zhWord}</div>
                <div class="tw-q-opt-tw">台語：${c.twWord}</div>
              </div>
            </button>
          `).join('')}
        </div>
        <div class="tw-quiz-fb" id="twQuizFb">👆 請聽聲音，點選上面的大圖片卡片</div>
      </div>
    `;

    const listenBtn = document.getElementById('twQuizListen');
    const hintBtn = document.getElementById('twQuizHint');
    const fb = document.getElementById('twQuizFb');

    const playPrompt = () => {
      stopAudio();
      playClip(quizTarget.zhWordAudio, quizTarget.zhWord, ZH_DEFAULT_RATE);
    };
    listenBtn.addEventListener('click', playPrompt);
    hintBtn.addEventListener('click', () => {
      stopAudio();
      playClip(quizTarget.twAudio, quizTarget.twWord, TW_DEFAULT_RATE);
    });

    stage.querySelectorAll('.tw-q-opt').forEach((btn) => {
      btn.addEventListener('click', () => {
        const slug = btn.getAttribute('data-slug');
        if (slug === quizTarget.slug) {
          btn.classList.add('correct');
          fb.style.color = '#15803d';
          fb.innerHTML = `<span>👏 答對了！這就是「${quizTarget.zhWord}」（台語：${quizTarget.twWord}）！</span>
            <button type="button" class="tw-chip-btn active" id="twQuizNext">下一題 ➡</button>`;
          stopAudio();
          playClip(quizTarget.zhSentAudio, quizTarget.zhSent, ZH_DEFAULT_RATE);
          const nbtn = document.getElementById('twQuizNext');
          if (nbtn) {
            nbtn.addEventListener('click', () => {
              quizPos++;
              startQuizRound();
            });
          }
        } else {
          btn.classList.add('wrong');
          fb.style.color = '#b45309';
          fb.textContent = '沒關係，再聽一次聲音試試看！';
          playPrompt();
        }
      });
    });

    // Auto play the prompt audio once
    setTimeout(playPrompt, 260);
  }

  function renderDots() {
    if (!dotsWrap) return;
    dotsWrap.innerHTML = '';
    for (let i = 0; i < totalPages; i++) {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'tw-dot' + (visited.has(i) ? ' visited' : '') + (i === current ? ' current' : '');
      b.title = i < items.length ? `${i + 1}. ${items[i].zhWord}` : '輕鬆小複習';
      b.addEventListener('click', () => goTo(i));
      dotsWrap.appendChild(b);
    }
  }

  function renderSlide(idx) {
    stopAudio();
    const wasAlreadyRead = idx < items.length && visited.has(idx);
    if (idx < items.length) {
      visited.add(idx);
      saveUnitProgress();
    }
    if (counterEl) {
      counterEl.textContent = idx < items.length ? `${idx + 1} / ${items.length}` : '🎉 複習';
    }
    if (prevBtn) prevBtn.disabled = idx === 0;
    if (nextBtn) {
      if (idx === totalPages - 1) {
        nextBtn.disabled = false;
        nextBtn.textContent = nextUnit ? `下一單元 ➡` : '🏠 回主題首頁';
        nextBtn.title = nextUnit ? `前往 ${nextUnit.title}` : '回到主題首頁';
      } else {
        nextBtn.disabled = false;
        nextBtn.textContent = idx === items.length - 1 ? '去小複習 ➡' : '下一個 ➡';
        nextBtn.title = '';
      }
    }
    renderDots();

    if (idx === items.length) {
      startQuizRound();
      return;
    }

    const item = items[idx];
    stage.innerHTML = `
      <div class="tw-card${wasAlreadyRead ? ' is-read' : ''}" id="twCard">
        <div class="tw-photo-pane" id="twPhotoPane" role="button" tabindex="0" aria-label="點照片依序聽中文、中文造句、台語、台語造句">
          <img src="${item.img}" alt="${item.zhWord}">
          ${wasAlreadyRead ? '<div class="tw-read-pill">✅ 已讀過</div>' : ''}
          <div class="tw-photo-hint">👆 點圖片：唸中文＋台語全套</div>
        </div>
        <div class="tw-info-pane">
          <div class="tw-word-box" id="twWordBox" role="button" tabindex="0" aria-label="${item.zhWord}，點擊再聽中文與造句">
            <div class="tw-zhuyin">${item.zhuyin}</div>
            <div class="tw-word">${item.zhWord}</div>
            <button type="button" class="tw-compare-btn" id="twCompareBtn" aria-label="聽台語對照與台語造句">
              <span>🗣️ 台語：${item.twWord}</span>
              <span class="tw-tailo">（${item.tailo}）</span>
            </button>
          </div>
          <div class="tw-sent-box" id="twSentBox" role="button" tabindex="0" aria-label="造句：${item.zhSent}">
            <div class="tw-sent-label">
              <span>💬 生活造句</span>
              <span id="twSentStatus">👆 點這裡聽造句</span>
            </div>
            <div class="tw-sent-text">${item.zhSent}</div>
            ${item.twSent ? `<div class="tw-sent-tw" id="twSentTw" role="button" tabindex="0">🗣️ 台語：${item.twSent}</div>` : ''}
          </div>
          <div class="tw-actions">
            <button type="button" class="tw-act-btn zh-main" id="twBtnZh">🔊 聽中文＋造句</button>
            <button type="button" class="tw-act-btn tw-btn" id="twBtnTw">🗣️ 聽台語＋造句</button>
          </div>
        </div>
      </div>
    `;

    document.getElementById('twPhotoPane').addEventListener('click', () => playFullSequence(item));
    document.getElementById('twWordBox').addEventListener('click', (e) => {
      if (e.target.closest('#twCompareBtn')) return;
      playChineseOnly(item);
    });
    document.getElementById('twCompareBtn').addEventListener('click', (e) => {
      e.stopPropagation();
      playTaiwaneseOnly(item);
    });
    document.getElementById('twSentBox').addEventListener('click', (e) => {
      if (e.target.closest('#twSentTw')) return;
      playSentenceOnly(item);
    });
    const twSentEl = document.getElementById('twSentTw');
    if (twSentEl) {
      twSentEl.addEventListener('click', (e) => {
        e.stopPropagation();
        playTaiwaneseSentenceOnly(item);
      });
    }
    document.getElementById('twBtnZh').addEventListener('click', () => playChineseOnly(item));
    document.getElementById('twBtnTw').addEventListener('click', () => playTaiwaneseOnly(item));

    if (autoPlay) {
      setTimeout(() => playFullSequence(item), 220);
    }
  }

  function goTo(idx) {
    if (idx < 0) idx = 0;
    if (idx >= totalPages) idx = totalPages - 1;
    current = idx;
    renderSlide(current);
  }

  if (prevBtn) prevBtn.addEventListener('click', () => goTo(current - 1));
  if (nextBtn) {
    nextBtn.addEventListener('click', () => {
      if (current === totalPages - 1) {
        location.href = nextUnit ? nextUnit.file : '../index.html';
        return;
      }
      goTo(current + 1);
    });
  }

  // Keyboard shortcuts
  document.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight') goTo(current + 1);
    else if (e.key === 'ArrowLeft') goTo(current - 1);
    else if (e.key === ' ' && current < items.length) {
      e.preventDefault();
      playFullSequence(items[current]);
    }
  });

  // Tablet swipe gestures
  let touchX = 0;
  let touchY = 0;
  document.addEventListener('touchstart', (e) => {
    if (e.touches.length !== 1) return;
    touchX = e.touches[0].clientX;
    touchY = e.touches[0].clientY;
  }, { passive: true });
  document.addEventListener('touchend', (e) => {
    if (e.changedTouches.length !== 1) return;
    const dx = e.changedTouches[0].clientX - touchX;
    const dy = e.changedTouches[0].clientY - touchY;
    if (Math.abs(dx) > 65 && Math.abs(dx) > Math.abs(dy) * 1.4) {
      if (dx < 0) goTo(current + 1);
      else goTo(current - 1);
    }
  }, { passive: true });

  goTo(0);
})();
