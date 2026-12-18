/* oLearn Taiwanese -> Mandarin Tablet Flashcard Runtime */
(function () {
  const deck = window.TW_DECK;
  if (!deck || !Array.isArray(deck.items) || !deck.items.length) return;

  const TW_UNITS = [
    { id: 'tw00_daily_phrases', file: 'tw00_daily_phrases.html', title: '入門 01：日常短句開口說' },
    { id: 'tw00b_life_signs', file: 'tw00b_life_signs.html', title: '入門 02：生活看圖認字' },
    { id: 'tw01_food', file: 'tw01_food.html', title: '單元 01：日常食物' },
    { id: 'tw02_stocks', file: 'tw02_stocks.html', title: '單元 02：台灣股票與理財' },
    { id: 'tw03_home', file: 'tw03_home.html', title: '單元 03：家中物品' },
    { id: 'tw04_places', file: 'tw04_places.html', title: '單元 04：台灣地名與世界國家' },
    { id: 'tw05_jobs', file: 'tw05_jobs.html', title: '單元 05：各行各業' },
    { id: 'tw06_seafood', file: 'tw06_seafood.html', title: '單元 06：各式海鮮' },
    { id: 'tw07_time', file: 'tw07_time.html', title: '單元 07：日常時間用語' },
    { id: 'tw08_health', file: 'tw08_health.html', title: '單元 08：看醫生與身體' },
    { id: 'tw08_physio', file: 'tw08_physio.html', title: '單元 09：物理治療常用語' },
    { id: 'tw09_physio2', file: 'tw09_physio2.html', title: '單元 10：物理治療 II' }
  ];
  const PROGRESS_KEY = 'tw_progress_v1';

  const items = deck.items;
  const hasStory = !!(deck.story && Array.isArray(deck.story.panels) && deck.story.panels.length === 4);
  const storyIdx = hasStory ? items.length : -1;
  const listenQuizIdx = hasStory ? items.length + 1 : items.length;
  const speakQuizIdx = hasStory ? items.length + 2 : items.length + 1;
  const unitId = deck.unitId || 'tw_unit';
  const unitIdx = TW_UNITS.findIndex(u => u.id === unitId);
  const nextUnit = unitIdx >= 0 && unitIdx < TW_UNITS.length - 1 ? TW_UNITS[unitIdx + 1] : null;
  const totalPages = items.length + (hasStory ? 3 : 2); // optional 4-panel story + listening review + speaking quiz
  const COMMON_LISTEN_PROMPT_AUDIO = '../audio/common/listen_quiz_prompt_tw.mp3';
  const COMMON_PROMPT_AUDIO = '../audio/common/quiz_prompt_tw.mp3';
  const GUIDE_WELCOME_AUDIO = '../audio/common/guide_welcome_tw.mp3';
  const GUIDE_REPEAT_AUDIO = '../audio/common/guide_repeat_tw.mp3';
  const PRAISE_CLIPS = [
    { src: '../audio/common/praise_1.mp3', text: '太棒了，答對了！' },
    { src: '../audio/common/praise_2.mp3', text: '好厲害喔，答對了！' },
    { src: '../audio/common/praise_3.mp3', text: '真棒，完全正確！' }
  ];
  const RETRY_CLIPS = [
    { src: '../audio/common/retry_1.mp3', text: '哎呀，答錯了，再聽一次試試看！' },
    { src: '../audio/common/retry_2.mp3', text: '沒關係，不對喔，再試試看！' }
  ];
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
  let repeatTimer = null;
  let nextCardTimer = null;
  let speakAutoTimer = null;
  let speakAnsTimer = null;
  let playToken = 0;

  let showZhuyin = localStorage.getItem('tw_show_zhuyin') === '1'; // 預設隱藏注音與台羅，保持版面乾淨
  let autoPlay = localStorage.getItem('tw_auto_play') !== '0';
  let unitAutoPlay = false; // 單元自動播放（預設關閉）
  let slowZh = localStorage.getItem('tw_slow_zh') === '1';

  const stage = document.getElementById('twStage');
  const counterEl = document.getElementById('twCounter');
  const prevBtn = document.getElementById('twPrevBtn');
  const nextBtn = document.getElementById('twNextBtn');
  const dotsWrap = document.getElementById('twDots');
  const zhuyinBtn = document.getElementById('twZhuyinBtn');
  const autoBtn = document.getElementById('twAutoBtn');

  // Tap left/right blank side margins of stage to hide/restore top & bottom bars for maximum readability
  let barsHidden = false;
  const restoreBarsBtn = document.createElement('button');
  restoreBarsBtn.type = 'button';
  restoreBarsBtn.className = 'tw-bars-restore-btn';
  restoreBarsBtn.textContent = '↕ 顯示工具列';
  restoreBarsBtn.title = '恢復上下工具列（或再點左右空白處）';
  document.body.appendChild(restoreBarsBtn);

  function setBarsHidden(hidden) {
    barsHidden = !!hidden;
    document.body.classList.toggle('bars-hidden', barsHidden);
  }
  function enterFullScreenMode() {
    setBarsHidden(true);
    if (!document.fullscreenElement && document.documentElement.requestFullscreen) {
      document.documentElement.requestFullscreen().catch(() => {});
    }
  }
  function exitFullScreenMode() {
    setBarsHidden(false);
    if (document.fullscreenElement && document.exitFullscreen) {
      document.exitFullscreen().catch(() => {});
    }
  }
  document.addEventListener('fullscreenchange', () => {
    if (!document.fullscreenElement && barsHidden) {
      setBarsHidden(false);
    }
  });
  restoreBarsBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    exitFullScreenMode();
  });
  if (stage) {
    stage.title = '點左右空白處可隱藏或恢復上下工具列';
    stage.addEventListener('click', (e) => {
      if (e.target === stage) {
        setBarsHidden(!barsHidden);
      }
    });
  }

  // Desktop/tablet quick-switch buttons to Japanese & Korean matching topic
  const twSuffix = unitId.replace(/^tw/, ''); // e.g. '01_food'
  let langLinks = [];
  const topLeft = document.querySelector('.tw-top-left');
  if (topLeft && /^\d{2}_[a-z0-9]+$/.test(twSuffix)) {
    const sw = document.createElement('div');
    sw.className = 'tw-lang-switch';
    const targets = [
      { label: '🇯🇵 日語版', base: `../../Japanese/Slide/jp_card_${twSuffix}.html` },
      { label: '🇰🇷 韓語版', base: `../../Korean/Slide/kr_card_${twSuffix}.html` },
      { label: '🇨🇿 捷克語版', base: `../../Czech/Slide/cz_card_${twSuffix}.html` }
    ];
    targets.forEach((t) => {
      const a = document.createElement('a');
      a.className = 'tw-lang-link';
      a.href = t.base;
      a.dataset.base = t.base;
      a.textContent = t.label;
      sw.appendChild(a);
      langLinks.push(a);
    });
    topLeft.appendChild(sw);
  }
  function syncLangSwitchLinks(idx) {
    if (!langLinks.length) return;
    const slug = idx < items.length ? items[idx].slug : '';
    langLinks.forEach((a) => {
      a.href = slug ? `${a.dataset.base}?card=${encodeURIComponent(slug)}` : a.dataset.base;
    });
  }

  // Inject Taiwanese spoken guide button so non-literate elders can hear how to use the page
  let guideBtn = document.getElementById('twGuideBtn');
  if (!guideBtn && zhuyinBtn && zhuyinBtn.parentElement) {
    guideBtn = document.createElement('button');
    guideBtn.type = 'button';
    guideBtn.className = 'tw-chip-btn tw-guide-btn';
    guideBtn.id = 'twGuideBtn';
    guideBtn.textContent = '🗣️ 聽說明';
    guideBtn.title = '用台語語音說明如何操作本頁';
    zhuyinBtn.parentElement.insertBefore(guideBtn, zhuyinBtn);
  }

  let slowBtn = document.getElementById('twSlowBtn');
  if (!slowBtn && autoBtn && autoBtn.parentElement) {
    slowBtn = document.createElement('button');
    slowBtn.type = 'button';
    slowBtn.className = 'tw-chip-btn';
    slowBtn.id = 'twSlowBtn';
    autoBtn.parentElement.insertBefore(slowBtn, autoBtn);
  }

  // Inject Unit Auto-Play button (default OFF; plays from page 1 to last card)
  let unitAutoBtn = document.getElementById('twUnitAutoBtn');
  if (!unitAutoBtn && autoBtn && autoBtn.parentElement) {
    unitAutoBtn = document.createElement('button');
    unitAutoBtn.type = 'button';
    unitAutoBtn.className = 'tw-chip-btn tw-unit-auto-btn';
    unitAutoBtn.id = 'twUnitAutoBtn';
    unitAutoBtn.textContent = '▶ 自動播放';
    unitAutoBtn.title = '從第 1 頁自動連續播放至最後一頁（預設關閉）';
    autoBtn.parentElement.insertBefore(unitAutoBtn, autoBtn.nextSibling);
  }

  function setUnitAutoPlay(on) {
    unitAutoPlay = !!on;
    if (unitAutoBtn) {
      unitAutoBtn.textContent = unitAutoPlay ? '⏹ 停止播放' : '▶ 自動播放';
      unitAutoBtn.classList.toggle('is-playing', unitAutoPlay);
      unitAutoBtn.setAttribute('aria-pressed', unitAutoPlay ? 'true' : 'false');
    }
  }

  function syncPrefsUI() {
    document.body.classList.toggle('hide-zhuyin', !showZhuyin);
    if (zhuyinBtn) {
      zhuyinBtn.classList.toggle('active', showZhuyin);
      zhuyinBtn.textContent = showZhuyin ? '注音：開' : '注音：關';
    }
    if (slowBtn) {
      slowBtn.classList.toggle('active', slowZh);
      slowBtn.textContent = slowZh ? '🐢 更慢速' : '🐇 正常';
    }
    if (autoBtn) {
      autoBtn.classList.toggle('active', autoPlay);
      autoBtn.textContent = autoPlay ? '自動唸：開' : '自動唸：關';
    }
  }
  syncPrefsUI();

  if (guideBtn) {
    guideBtn.addEventListener('click', () => {
      if (unitAutoPlay) setUnitAutoPlay(false);
      stopAudio();
      const statusEl = document.getElementById('twSentStatus');
      if (statusEl) statusEl.textContent = '🗣️ 正在播台語操作說明…';
      playClip(GUIDE_WELCOME_AUDIO, '', TW_DEFAULT_RATE, () => {
        clearHighlights();
      });
    });
  }

  if (zhuyinBtn) {
    zhuyinBtn.addEventListener('click', () => {
      showZhuyin = !showZhuyin;
      try { localStorage.setItem('tw_show_zhuyin', showZhuyin ? '1' : '0'); } catch (_) {}
      syncPrefsUI();
    });
  }
  if (slowBtn) {
    slowBtn.addEventListener('click', () => {
      slowZh = !slowZh;
      try { localStorage.setItem('tw_slow_zh', slowZh ? '1' : '0'); } catch (_) {}
      syncPrefsUI();
      if (activeAudio && activeAudio.src && activeAudio.src.includes('_zh_')) {
        activeAudio.playbackRate = activeAudio.src.includes('_zh_sent') ? zhSentRate() : zhWordRate();
      }
    });
  }
  if (autoBtn) {
    autoBtn.addEventListener('click', () => {
      autoPlay = !autoPlay;
      try { localStorage.setItem('tw_auto_play', autoPlay ? '1' : '0'); } catch (_) {}
      syncPrefsUI();
    });
  }
  if (unitAutoBtn) {
    unitAutoBtn.addEventListener('click', () => {
      if (unitAutoPlay) {
        setUnitAutoPlay(false);
        stopAudio();
      } else {
        setUnitAutoPlay(true);
        goTo(0, { keepUnitAutoPlay: true });
      }
    });
  }

  function clearHighlights() {
    document.querySelectorAll('.is-speaking, .is-waiting, .is-repeating').forEach((el) => {
      el.classList.remove('is-speaking', 'is-waiting', 'is-repeating');
    });
    const statusEl = document.getElementById('twSentStatus');
    if (statusEl) statusEl.textContent = '🔊 點一下聽造句';
  }

  function stopAudio() {
    playToken++;
    if (seqTimer) { clearTimeout(seqTimer); seqTimer = null; }
    if (repeatTimer) { clearInterval(repeatTimer); repeatTimer = null; }
    if (nextCardTimer) { clearTimeout(nextCardTimer); nextCardTimer = null; }
    if (speakAutoTimer) { clearTimeout(speakAutoTimer); speakAutoTimer = null; }
    if (speakAnsTimer) { clearTimeout(speakAnsTimer); speakAnsTimer = null; }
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
  function zhWordRate() { return slowZh ? 0.62 : ZH_DEFAULT_RATE; }
  function zhSentRate() { return slowZh ? 0.58 : ZH_DEFAULT_RATE; }

  // Click Chinese word / button: Mandarin word -> pause 1.0s -> Mandarin sentence
  function playChineseOnly(item) {
    stopAudio();
    const myToken = playToken;
    const wordBox = document.getElementById('twWordBox');
    const sentBox = document.getElementById('twSentBox');
    const sentStatus = document.getElementById('twSentStatus');

    if (wordBox) wordBox.classList.add('is-speaking');

    playClip(item.zhWordAudio, item.zhWord, zhWordRate(), () => {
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

        playClip(item.zhSentAudio, item.zhSent, zhSentRate(), () => {
          if (myToken !== playToken) return;
          clearHighlights();
        });
      }, 1000);
    });
  }

  function runRepeatPause(myToken, onComplete) {
    const sentBox = document.getElementById('twSentBox');
    const sentStatus = document.getElementById('twSentStatus');
    if (sentBox) sentBox.classList.add('is-repeating');
    if (sentStatus) sentStatus.textContent = '🎤 換你唸看覓…';

    const startCountdown = () => {
      if (myToken !== playToken) return;
      let sec = 3;
      if (sentStatus) sentStatus.textContent = `🎤 換你唸看覓！（${sec}）`;
      repeatTimer = setInterval(() => {
        if (myToken !== playToken) {
          clearInterval(repeatTimer);
          repeatTimer = null;
          return;
        }
        sec--;
        if (sec > 0) {
          if (sentStatus) sentStatus.textContent = `🎤 換你唸看覓！（${sec}）`;
        } else {
          clearInterval(repeatTimer);
          repeatTimer = null;
          clearHighlights();
          if (typeof onComplete === 'function') onComplete();
        }
      }, 1000);
    };

    // Play spoken Taiwanese prompt ("換你唸看覓！") so non-literate elders hear the cue
    playClip(GUIDE_REPEAT_AUDIO, '', TW_DEFAULT_RATE, startCountdown);
  }

  // Click Left Photo: Unified Taiwanese-first sequence
  // 台語詞 -> 慢速國語詞 -> 台語造句 -> 慢速國語造句 -> 台語語音「換你唸看覓！」+ 3 秒跟讀倒數
  function playFullSequence(item, onComplete) {
    stopAudio();
    const myToken = playToken;
    const photoPane = document.getElementById('twPhotoPane');
    const wordBox = document.getElementById('twWordBox');
    const sentBox = document.getElementById('twSentBox');
    const cmpBtn = document.getElementById('twCompareBtn');
    const twSentEl = document.getElementById('twSentTw');
    const sentStatus = document.getElementById('twSentStatus');

    const playMandarinSent = () => {
      if (myToken !== playToken) return;
      if (twSentEl) twSentEl.classList.remove('is-speaking');
      if (sentBox) {
        sentBox.classList.remove('is-waiting');
        sentBox.classList.add('is-speaking');
      }
      if (sentStatus) sentStatus.textContent = '🔊 正在唸國語造句…';

      playClip(item.zhSentAudio, item.zhSent, zhSentRate(), () => {
        if (myToken !== playToken) return;
        if (photoPane) photoPane.classList.remove('is-speaking');
        if (sentBox) sentBox.classList.remove('is-speaking');
        runRepeatPause(myToken, onComplete);
      });
    };

    const playSentPair = () => {
      if (myToken !== playToken) return;
      if (item.twSentAudio) {
        if (sentBox) sentBox.classList.remove('is-waiting');
        if (twSentEl) twSentEl.classList.add('is-speaking');
        if (sentStatus) sentStatus.textContent = '🗣️ 先聽台語造句…';
        playClip(item.twSentAudio, '', TW_DEFAULT_RATE, () => {
          if (myToken !== playToken) return;
          if (twSentEl) twSentEl.classList.remove('is-speaking');
          if (sentBox) sentBox.classList.add('is-waiting');
          if (sentStatus) sentStatus.textContent = '⏳ 停一下，聽國語造句…';
          seqTimer = setTimeout(playMandarinSent, 750);
        });
      } else {
        playMandarinSent();
      }
    };

    const playMandarinWord = () => {
      if (myToken !== playToken) return;
      if (cmpBtn) cmpBtn.classList.remove('is-speaking');
      if (wordBox) wordBox.classList.add('is-speaking');
      if (sentStatus) sentStatus.textContent = '🔊 聽國語怎麼說…';

      playClip(item.zhWordAudio, item.zhWord, zhWordRate(), () => {
        if (myToken !== playToken) return;
        if (wordBox) wordBox.classList.remove('is-speaking');
        if (sentBox) sentBox.classList.add('is-waiting');
        if (sentStatus) sentStatus.textContent = item.twSentAudio ? '⏳ 停一下，先聽台語造句…' : '⏳ 停一下，聽國語造句…';
        seqTimer = setTimeout(playSentPair, 850);
      });
    };

    if (photoPane) photoPane.classList.add('is-speaking');
    if (item.twAudio) {
      if (cmpBtn) cmpBtn.classList.add('is-speaking');
      if (sentStatus) sentStatus.textContent = '🗣️ 先聽熟悉的台語…';
      playClip(item.twAudio, '', TW_DEFAULT_RATE, () => {
        if (myToken !== playToken) return;
        if (cmpBtn) cmpBtn.classList.remove('is-speaking');
        seqTimer = setTimeout(playMandarinWord, 750);
      });
    } else {
      playMandarinWord();
    }
  }

  function playSentenceOnly(item) {
    stopAudio();
    const myToken = playToken;
    const sentBox = document.getElementById('twSentBox');
    const sentStatus = document.getElementById('twSentStatus');
    if (sentBox) sentBox.classList.add('is-speaking');
    if (sentStatus) sentStatus.textContent = '🔊 正在唸中文造句…';
    playClip(item.zhSentAudio, item.zhSent, zhSentRate(), () => {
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
  let listenPromptPlayed = false;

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
          <h2 class="tw-quiz-title">🎉 輕鬆小複習：聽聲音，點出對的圖片！</h2>
          <div style="display:flex;gap:10px;flex-wrap:wrap;">
            <button type="button" class="tw-chip-btn" id="twQuizRuleBtn">🗣️ 重聽說明</button>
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

    const ruleBtn = document.getElementById('twQuizRuleBtn');
    const listenBtn = document.getElementById('twQuizListen');
    const hintBtn = document.getElementById('twQuizHint');
    const fb = document.getElementById('twQuizFb');

    const playPrompt = () => {
      stopAudio();
      playClip(quizTarget.zhWordAudio, quizTarget.zhWord, zhWordRate());
    };
    ruleBtn.addEventListener('click', () => {
      stopAudio();
      const myToken = playToken;
      playClip(COMMON_LISTEN_PROMPT_AUDIO, '聽看看這個國語是什麼，點出對的圖', TW_DEFAULT_RATE, () => {
        if (myToken !== playToken) return;
        seqTimer = setTimeout(() => {
          if (myToken !== playToken) return;
          playClip(quizTarget.zhWordAudio, quizTarget.zhWord, zhWordRate());
        }, 450);
      });
    });
    listenBtn.addEventListener('click', playPrompt);
    hintBtn.addEventListener('click', () => {
      stopAudio();
      playClip(quizTarget.twAudio, quizTarget.twWord, TW_DEFAULT_RATE);
    });

    let roundSolved = false;
    stage.querySelectorAll('.tw-q-opt').forEach((btn) => {
      btn.addEventListener('click', () => {
        if (roundSolved) return;
        const slug = btn.getAttribute('data-slug');
        if (slug === quizTarget.slug) {
          roundSolved = true;
          btn.classList.add('correct');
          const praise = PRAISE_CLIPS[Math.floor(Math.random() * PRAISE_CLIPS.length)];
          fb.style.color = '#15803d';
          fb.innerHTML = `<span>👏 ${praise.text} 這就是「${quizTarget.zhWord}」（台語：${quizTarget.twWord}）！</span>
            <button type="button" class="tw-chip-btn active" id="twQuizNext">下一題 ➡</button>`;
          stopAudio();
          const myToken = playToken;
          playClip(praise.src, praise.text, 0.96, () => {
            if (myToken !== playToken) return;
            seqTimer = setTimeout(() => {
              if (myToken !== playToken) return;
              playClip(quizTarget.zhSentAudio, quizTarget.zhSent, zhSentRate(), () => {
                if (myToken !== playToken) return;
                seqTimer = setTimeout(() => {
                  if (myToken !== playToken) return;
                  quizPos++;
                  startQuizRound();
                }, 1000);
              });
            }, 350);
          });
          const nbtn = document.getElementById('twQuizNext');
          if (nbtn) {
            nbtn.addEventListener('click', () => {
              stopAudio();
              quizPos++;
              startQuizRound();
            });
          }
        } else {
          btn.classList.add('wrong');
          const retry = RETRY_CLIPS[Math.floor(Math.random() * RETRY_CLIPS.length)];
          fb.style.color = '#b45309';
          fb.textContent = retry.text;
          stopAudio();
          const myToken = playToken;
          playClip(retry.src, retry.text, 0.96, () => {
            if (myToken !== playToken) return;
            seqTimer = setTimeout(() => {
              if (myToken !== playToken) return;
              playClip(quizTarget.zhWordAudio, quizTarget.zhWord, zhWordRate());
            }, 350);
          });
        }
      });
    });

    // Play Taiwanese instruction on first entry, then play the question Mandarin word
    setTimeout(() => {
      if (!listenPromptPlayed) {
        listenPromptPlayed = true;
        stopAudio();
        const myToken = playToken;
        playClip(COMMON_LISTEN_PROMPT_AUDIO, '聽看看這個國語是什麼，點出對的圖', TW_DEFAULT_RATE, () => {
          if (myToken !== playToken) return;
          seqTimer = setTimeout(() => {
            if (myToken !== playToken) return;
            playClip(quizTarget.zhWordAudio, quizTarget.zhWord, zhWordRate());
          }, 450);
        });
      } else {
        playPrompt();
      }
    }, 260);
  }

  // Speaking Quiz (Random Word + Taiwanese Audio -> Learner Speaks Mandarin -> 6s Auto-Next)
  let speakOrder = [];
  let speakPos = 0;
  let speakRunning = false;
  let speakStartedOnce = false;

  function pickNextSpeakItem() {
    if (!speakOrder.length || speakPos >= speakOrder.length) {
      speakOrder = items.map((_, i) => i).sort(() => Math.random() - 0.5);
      speakPos = 0;
    }
    const item = items[speakOrder[speakPos]];
    speakPos++;
    return item;
  }

  function renderSpeakQuiz(autoStart) {
    stopAudio();
    speakRunning = !!autoStart;
    const item = pickNextSpeakItem();
    const myToken = playToken;

    stage.innerHTML = `
      <div class="tw-speak-wrap">
        <div class="tw-quiz-head">
          <h2 class="tw-quiz-title">🎤 開口唸中文測驗（隨機出題 · 每題 6 秒自動換題）</h2>
          <button type="button" class="tw-chip-btn" id="twSpeakPromptBtn">🗣️ 重聽台語說明</button>
        </div>
        <div class="tw-speak-main">
          <div class="tw-speak-photo">
            <img src="${item.img}" alt="${item.zhWord}">
          </div>
          <div class="tw-speak-word-area">
            <span class="tw-speak-badge">🗣️ 台語：${item.twWord}（${item.tailo}）</span>
            <div class="tw-zhuyin">${item.zhuyin}</div>
            <div class="tw-speak-word" id="twSpeakWord">${item.zhWord}</div>
            <div class="tw-speak-hint" id="twSpeakHint">${speakRunning ? '請聽台語，大聲唸出它的中文！' : '按下方「▶ 開始測驗」就會自動隨機出題喔'}</div>
          </div>
        </div>
        <div class="tw-speak-progress" aria-hidden="true">
          <div class="tw-speak-progress-fill" id="twSpeakBar"></div>
        </div>
        <div class="tw-speak-ctrls">
          <button type="button" class="tw-act-btn zh-main" id="twSpeakToggle">${speakRunning ? '⏸ 暫停自動換題' : '▶ 開始隨機測驗'}</button>
          <button type="button" class="tw-act-btn tw-btn" id="twSpeakAns">🔊 聽中文答案</button>
          <button type="button" class="tw-act-btn slow-btn" id="twSpeakNext">下一題 ➡</button>
        </div>
      </div>
    `;

    const barEl = document.getElementById('twSpeakBar');
    const hintEl = document.getElementById('twSpeakHint');
    const toggleBtn = document.getElementById('twSpeakToggle');
    const ansBtn = document.getElementById('twSpeakAns');
    const nextQBtn = document.getElementById('twSpeakNext');
    const promptBtn = document.getElementById('twSpeakPromptBtn');

    function startSixSecondCycle() {
      if (myToken !== playToken || !speakRunning) return;
      if (barEl) {
        barEl.style.transition = 'none';
        barEl.style.width = '0%';
        requestAnimationFrame(() => {
          requestAnimationFrame(() => {
            if (myToken !== playToken || !speakRunning) return;
            barEl.style.transition = 'width 6s linear';
            barEl.style.width = '100%';
          });
        });
      }
      if (hintEl) hintEl.textContent = '🎤 請大聲唸出這個字的中文…';

      // At 4.2s gently play Mandarin answer so the learner can check their pronunciation
      speakAnsTimer = setTimeout(() => {
        if (myToken !== playToken || !speakRunning) return;
        if (hintEl) hintEl.textContent = `🔊 中文唸作：「${item.zhWord}」`;
        playClip(item.zhWordAudio, item.zhWord, zhWordRate());
      }, 4200);

      // At 6.0s smoothly advance to the next random word
      speakAutoTimer = setTimeout(() => {
        if (myToken !== playToken || !speakRunning) return;
        renderSpeakQuiz(true);
      }, 6000);
    }

    function runRoundAudio() {
      if (myToken !== playToken) return;
      if (!speakStartedOnce) {
        speakStartedOnce = true;
        if (hintEl) hintEl.textContent = '🗣️ 請聽題目說明…';
        playClip(COMMON_PROMPT_AUDIO, '看著這字，用國語唸出來', TW_DEFAULT_RATE, () => {
          if (myToken !== playToken || !speakRunning) return;
          if (hintEl) hintEl.textContent = '⏳ 準備開始…';
          seqTimer = setTimeout(() => {
            if (myToken !== playToken || !speakRunning) return;
            playClip(item.twAudio, item.twWord, TW_DEFAULT_RATE, startSixSecondCycle);
          }, 1000);
        });
      } else {
        playClip(item.twAudio, item.twWord, TW_DEFAULT_RATE, startSixSecondCycle);
      }
    }

    if (speakRunning) {
      setTimeout(runRoundAudio, 180);
    }

    promptBtn.addEventListener('click', () => {
      stopAudio();
      speakRunning = false;
      toggleBtn.textContent = '▶ 繼續隨機測驗';
      if (barEl) { barEl.style.transition = 'none'; barEl.style.width = '0%'; }
      playClip(COMMON_PROMPT_AUDIO, '看著這字，用國語唸出來', TW_DEFAULT_RATE);
    });

    toggleBtn.addEventListener('click', () => {
      if (speakRunning) {
        stopAudio();
        speakRunning = false;
        toggleBtn.textContent = '▶ 繼續隨機測驗';
        if (hintEl) hintEl.textContent = '⏸ 已暫停，準備好再按「繼續隨機測驗」';
        if (barEl) {
          const w = barEl.getBoundingClientRect().width;
          const pw = barEl.parentElement.getBoundingClientRect().width || 1;
          barEl.style.transition = 'none';
          barEl.style.width = Math.round((w / pw) * 100) + '%';
        }
      } else {
        renderSpeakQuiz(true);
      }
    });

    ansBtn.addEventListener('click', () => {
      stopAudio();
      speakRunning = false;
      toggleBtn.textContent = '▶ 繼續隨機測驗';
      if (hintEl) hintEl.textContent = `🔊 中文唸作：「${item.zhWord}」`;
      playClip(item.zhWordAudio, item.zhWord, zhWordRate());
    });

    nextQBtn.addEventListener('click', () => {
      renderSpeakQuiz(true);
    });
  }

  function renderStoryPage() {
    stopAudio();
    const story = deck.story;
    if (!story) return;
    stage.innerHTML = `
      <div class="tw-story-card">
        <div class="tw-story-head">
          <h2 class="tw-story-title">📖 ${story.title || '四格生活小劇場'}</h2>
          <button type="button" class="tw-story-playall" id="twStoryPlayAll">🔊 連播四格對話</button>
        </div>
        <div class="tw-story-stage">
          <div class="tw-story-frame">
            <img src="${story.img}" alt="${story.title || '四格生活小劇場'}">
            <div class="tw-story-grid">
              ${story.panels.map((p, i) => `
                <button type="button" class="tw-story-quad" data-panel-idx="${i}" aria-label="第 ${i + 1} 格：${p.zh}">
                  <span class="tw-story-num">${i + 1}</span>
                </button>
              `).join('')}
            </div>
          </div>
        </div>
        <div class="tw-story-sub" id="twStorySub">👆 點圖上任一格聽台語＋國語對話，或按上方「🔊 連播四格對話」</div>
      </div>
    `;

    const subEl = document.getElementById('twStorySub');
    const quads = Array.from(stage.querySelectorAll('.tw-story-quad'));

    function playPanel(idx, onDone) {
      const p = story.panels[idx];
      if (!p) return;
      stopAudio();
      const myToken = playToken;
      quads.forEach((q, k) => q.classList.toggle('is-speaking', k === idx));
      if (subEl) subEl.textContent = `🗣️ 第 ${idx + 1} 格（台語）：${p.tw}`;
      playClip(p.twAudio, '', TW_DEFAULT_RATE, () => {
        if (myToken !== playToken) return;
        seqTimer = setTimeout(() => {
          if (myToken !== playToken) return;
          if (subEl) subEl.textContent = `🔊 第 ${idx + 1} 格（國語）：${p.zh}`;
          playClip(p.zhAudio, p.zh, zhSentRate(), () => {
            if (myToken !== playToken) return;
            quads.forEach((q) => q.classList.remove('is-speaking'));
            if (typeof onDone === 'function') onDone();
          });
        }, 450);
      });
    }

    function playAllPanels(startIdx) {
      if (startIdx >= story.panels.length) {
        if (subEl) subEl.textContent = '✅ 四格故事播放完成！點任一格可以再聽一次';
        return;
      }
      playPanel(startIdx, () => {
        const myToken = playToken;
        seqTimer = setTimeout(() => {
          if (myToken !== playToken) return;
          playAllPanels(startIdx + 1);
        }, 650);
      });
    }

    quads.forEach((btn, i) => {
      btn.addEventListener('click', () => playPanel(i));
    });
    const playAllBtn = document.getElementById('twStoryPlayAll');
    if (playAllBtn) {
      playAllBtn.addEventListener('click', () => playAllPanels(0));
    }
  }

  function renderDots() {
    if (!dotsWrap) return;
    dotsWrap.innerHTML = '';
    for (let i = 0; i < totalPages; i++) {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'tw-dot' + (visited.has(i) ? ' visited' : '') + (i === current ? ' current' : '');
      b.title = i < items.length
        ? `${i + 1}. ${items[i].zhWord}`
        : (i === storyIdx ? '📖 四格生活小劇場' : (i === listenQuizIdx ? '聽音選圖複習' : '開口唸中文測驗'));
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
      counterEl.textContent = idx < items.length
        ? `${idx + 1} / ${items.length}`
        : (idx === storyIdx ? '📖 劇場' : (idx === listenQuizIdx ? '🎉 聽音' : '🎤 測驗'));
    }
    if (prevBtn) prevBtn.disabled = idx === 0;
    if (nextBtn) {
      if (idx === totalPages - 1) {
        nextBtn.disabled = false;
        nextBtn.textContent = nextUnit ? `下一單元 ➡` : '🏠 回主題首頁';
        nextBtn.title = nextUnit ? `前往 ${nextUnit.title}` : '回到主題首頁';
      } else if (idx === listenQuizIdx) {
        nextBtn.disabled = false;
        nextBtn.textContent = '開口唸測驗 ➡';
        nextBtn.title = '前往隨機看字唸中文測驗';
      } else if (idx === storyIdx) {
        nextBtn.disabled = false;
        nextBtn.textContent = '去小複習 ➡';
        nextBtn.title = '前往聽音選圖複習';
      } else {
        nextBtn.disabled = false;
        nextBtn.textContent = idx === items.length - 1 ? (hasStory ? '📖 四格劇場 ➡' : '去小複習 ➡') : '下一個 ➡';
        nextBtn.title = '';
      }
    }
    renderDots();

    if (idx === storyIdx) {
      renderStoryPage();
      return;
    }
    if (idx === listenQuizIdx) {
      listenPromptPlayed = false;
      startQuizRound();
      return;
    }
    if (idx === speakQuizIdx) {
      speakStartedOnce = false;
      renderSpeakQuiz(true);
      return;
    }

    const item = items[idx];
    stage.innerHTML = `
      <div class="tw-card${wasAlreadyRead ? ' is-read' : ''}" id="twCard">
        <div class="tw-photo-pane" id="twPhotoPane" role="button" tabindex="0" aria-label="點照片依序聽台語、國語、台語造句、國語造句">
          <img src="${item.img}" alt="${item.zhWord}">
          <div class="tw-photo-hint">🔊 點大圖朗讀（先台語→再國語）</div>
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

    if (unitAutoPlay) {
      const myToken = playToken;
      seqTimer = setTimeout(() => {
        if (!unitAutoPlay || myToken !== playToken || current !== idx) return;
        playFullSequence(item, () => {
          if (!unitAutoPlay || current !== idx) return;
          const statusEl = document.getElementById('twSentStatus');
          if (idx < items.length - 1) {
            if (statusEl) statusEl.textContent = `⏭️ 即將自動前往第 ${idx + 2} / ${items.length} 頁…`;
            nextCardTimer = setTimeout(() => {
              if (unitAutoPlay && current === idx) {
                goTo(idx + 1, { keepUnitAutoPlay: true });
              }
            }, 1200);
          } else {
            setUnitAutoPlay(false);
            if (statusEl) statusEl.textContent = `✅ 本單元 ${items.length} 頁已自動播放完成！`;
          }
        });
      }, 600);
    } else if (autoPlay) {
      const myToken = playToken;
      seqTimer = setTimeout(() => {
        if (myToken !== playToken) return;
        playFullSequence(item);
      }, 1000);
    }
  }

  function goTo(idx, opts) {
    if (idx < 0) idx = 0;
    if (idx >= totalPages) idx = totalPages - 1;
    if (!(opts && opts.keepUnitAutoPlay) && unitAutoPlay) {
      setUnitAutoPlay(false);
    }
    current = idx;
    syncLangSwitchLinks(current);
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
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key === 'ArrowRight') goTo(current + 1);
    else if (e.key === 'ArrowLeft') goTo(current - 1);
    else if (e.key === ' ' && current < items.length) {
      e.preventDefault();
      playFullSequence(items[current]);
    } else if (e.key === 'f' || e.key === 'F') {
      e.preventDefault();
      if (barsHidden || document.fullscreenElement) exitFullScreenMode();
      else enterFullScreenMode();
    } else if (e.key === 'Escape') {
      if (barsHidden || document.fullscreenElement) {
        e.preventDefault();
        exitFullScreenMode();
      }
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

  const initSlug = new URLSearchParams(window.location.search).get('card');
  const initIdx = initSlug ? items.findIndex((it) => it.slug === initSlug) : -1;
  goTo(initIdx >= 0 ? initIdx : 0);
})();
