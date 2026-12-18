/* oLearn Japanese & Korean Visual Flashcard Runtime */
(function () {
  const deck = window.LANG_DECK;
  if (!deck || !Array.isArray(deck.items) || !deck.items.length) return;

  const lang = deck.lang === 'kr' ? 'kr' : (deck.lang === 'cz' ? 'cz' : 'jp');
  document.body.dataset.lang = lang;

  const UNITS = lang === 'kr' ? [
    { id: 'kr_card_01_food', file: 'kr_card_01_food.html', title: '圖卡 01：日常食物' },
    { id: 'kr_card_02_stocks', file: 'kr_card_02_stocks.html', title: '圖卡 02：台灣企業與理財' },
    { id: 'kr_card_03_home', file: 'kr_card_03_home.html', title: '圖卡 03：家中物品' },
    { id: 'kr_card_04_places', file: 'kr_card_04_places.html', title: '圖卡 04：台灣地名與世界國家' },
    { id: 'kr_card_05_jobs', file: 'kr_card_05_jobs.html', title: '圖卡 05：各行各業' },
    { id: 'kr_card_06_seafood', file: 'kr_card_06_seafood.html', title: '圖卡 06：各式海鮮' },
    { id: 'kr_card_07_time', file: 'kr_card_07_time.html', title: '圖卡 07：日常時間用語' },
    { id: 'kr_card_08_physio', file: 'kr_card_08_physio.html', title: '圖卡 08：物理治療常用語' },
    { id: 'kr_card_09_physio2', file: 'kr_card_09_physio2.html', title: '圖卡 09：物理治療 II' }
  ] : lang === 'cz' ? [
    { id: 'cz_card_01_food', file: 'cz_card_01_food.html', title: '圖卡 01：日常食物' },
    { id: 'cz_card_02_stocks', file: 'cz_card_02_stocks.html', title: '圖卡 02：台灣企業與理財' },
    { id: 'cz_card_03_home', file: 'cz_card_03_home.html', title: '圖卡 03：家中物品' },
    { id: 'cz_card_04_places', file: 'cz_card_04_places.html', title: '圖卡 04：台灣地名與世界國家' },
    { id: 'cz_card_05_jobs', file: 'cz_card_05_jobs.html', title: '圖卡 05：各行各業' },
    { id: 'cz_card_06_seafood', file: 'cz_card_06_seafood.html', title: '圖卡 06：各式海鮮' },
    { id: 'cz_card_07_time', file: 'cz_card_07_time.html', title: '圖卡 07：日常時間用語' },
    { id: 'cz_card_08_physio', file: 'cz_card_08_physio.html', title: '圖卡 08：物理治療常用語' },
    { id: 'cz_card_09_physio2', file: 'cz_card_09_physio2.html', title: '圖卡 09：物理治療 II' }
  ] : [
    { id: 'jp_card_01_food', file: 'jp_card_01_food.html', title: '圖卡 01：日常食物' },
    { id: 'jp_card_02_stocks', file: 'jp_card_02_stocks.html', title: '圖卡 02：台灣企業與理財' },
    { id: 'jp_card_03_home', file: 'jp_card_03_home.html', title: '圖卡 03：家中物品' },
    { id: 'jp_card_04_places', file: 'jp_card_04_places.html', title: '圖卡 04：台灣地名與世界國家' },
    { id: 'jp_card_05_jobs', file: 'jp_card_05_jobs.html', title: '圖卡 05：各行各業' },
    { id: 'jp_card_06_seafood', file: 'jp_card_06_seafood.html', title: '圖卡 06：各式海鮮' },
    { id: 'jp_card_07_time', file: 'jp_card_07_time.html', title: '圖卡 07：日常時間用語' },
    { id: 'jp_card_08_physio', file: 'jp_card_08_physio.html', title: '圖卡 08：物理治療常用語' },
    { id: 'jp_card_09_physio2', file: 'jp_card_09_physio2.html', title: '圖卡 09：物理治療 II' }
  ];

  const LANG_META = lang === 'kr' ? {
    name: '韓語',
    speechLang: 'ko-KR',
    progressKey: 'kr_cards_progress_v1',
    praise: [
      { src: '../audio/cards/common/praise_1.mp3', text: '정답이에요! 정말 잘했어요!' },
      { src: '../audio/cards/common/praise_2.mp3', text: '와, 대단해요! 맞았어요!' },
      { src: '../audio/cards/common/praise_3.mp3', text: '최고예요! 아주 정확해요!' }
    ],
    retry: [
      { src: '../audio/cards/common/retry_1.mp3', text: '아쉬워요, 다시 한 번 들어 보세요!' },
      { src: '../audio/cards/common/retry_2.mp3', text: '괜찮아요, 다시 골라 보세요!' }
    ]
  } : lang === 'cz' ? {
    name: '捷克語',
    speechLang: 'cs-CZ',
    progressKey: 'cz_cards_progress_v1',
    praise: [
      { src: '../audio/cards/common/praise_1.mp3', text: 'Výborně! To je správně!' },
      { src: '../audio/cards/common/praise_2.mp3', text: 'Skvělá práce! Přesně tak!' },
      { src: '../audio/cards/common/praise_3.mp3', text: 'Super! Jde vám to skvěle!' }
    ],
    retry: [
      { src: '../audio/cards/common/retry_1.mp3', text: 'Nevadí, zkuste si to poslechnout ještě jednou!' },
      { src: '../audio/cards/common/retry_2.mp3', text: 'Skoro! Zkuste vybrat jiný obrázek!' }
    ]
  } : {
    name: '日語',
    speechLang: 'ja-JP',
    progressKey: 'jp_cards_progress_v1',
    praise: [
      { src: '../audio/cards/common/praise_1.mp3', text: 'せいかい！とてもじょうずです！' },
      { src: '../audio/cards/common/praise_2.mp3', text: 'すごいですね！そのとおりです！' },
      { src: '../audio/cards/common/praise_3.mp3', text: 'バッチリです！よくできました！' }
    ],
    retry: [
      { src: '../audio/cards/common/retry_1.mp3', text: 'おしい！もういちどきいてみましょう！' },
      { src: '../audio/cards/common/retry_2.mp3', text: 'だいじょうぶ、もういっかいやってみましょう！' }
    ]
  };

  const items = deck.items;
  const hasStory = !!(deck.story && Array.isArray(deck.story.panels) && deck.story.panels.length === 4);
  const storyIdx = hasStory ? items.length : -1;
  const listenQuizIdx = hasStory ? items.length + 1 : items.length;
  const speakQuizIdx = hasStory ? items.length + 2 : items.length + 1;
  const unitId = deck.unitId || UNITS[0].id;
  const unitIdx = UNITS.findIndex(u => u.id === unitId);
  const nextUnit = unitIdx >= 0 && unitIdx < UNITS.length - 1 ? UNITS[unitIdx + 1] : null;
  const totalPages = items.length + (hasStory ? 3 : 2); // optional 4-panel story + listening quiz + speaking quiz

  let current = 0;
  let autoPlay = true;
  let unitAutoPlay = false; // 單元自動播放（預設關閉）
  let slowMode = false;
  let showRomaji = true;
  let activeAudio = null;
  let seqTimer = null;
  let autoTimer = null;
  let nextCardTimer = null;
  let speakTimer = null;
  let playToken = 0;

  // Quiz states
  let listenOrder = [];
  let listenIdx = 0;
  let listenLocked = false;
  let speakOrder = [];
  let speakIdx = 0;
  let speakSec = 6;
  let speakRevealed = false;

  const stage = document.getElementById('lcStage');
  const dotsEl = document.getElementById('lcDots');
  const counterEl = document.getElementById('lcCounter');
  const prevBtn = document.getElementById('lcPrevBtn');
  const nextBtn = document.getElementById('lcNextBtn');
  const romajiBtn = document.getElementById('lcRomajiBtn');
  const speedBtn = document.getElementById('lcSpeedBtn');
  const autoBtn = document.getElementById('lcAutoBtn');

  // Inject Unit Auto-Play button (default OFF; plays from page 1 to last card)
  let unitAutoBtn = null;
  const topRight = document.querySelector('.lc-top-right');
  if (topRight) {
    unitAutoBtn = document.createElement('button');
    unitAutoBtn.type = 'button';
    unitAutoBtn.id = 'lcUnitAutoBtn';
    unitAutoBtn.className = 'lc-chip-btn lc-unit-auto-btn';
    unitAutoBtn.textContent = '▶ 自動播放';
    unitAutoBtn.title = '從第 1 頁自動連續播放至最後一頁（預設關閉）';
    if (autoBtn && autoBtn.parentNode === topRight) {
      topRight.insertBefore(unitAutoBtn, autoBtn.nextSibling);
    } else if (counterEl && counterEl.parentNode === topRight) {
      topRight.insertBefore(unitAutoBtn, counterEl);
    } else {
      topRight.appendChild(unitAutoBtn);
    }
  }

  function setUnitAutoPlay(on) {
    unitAutoPlay = !!on;
    if (unitAutoBtn) {
      unitAutoBtn.textContent = unitAutoPlay ? '⏹ 停止播放' : '▶ 自動播放';
      unitAutoBtn.classList.toggle('is-playing', unitAutoPlay);
      unitAutoBtn.setAttribute('aria-pressed', unitAutoPlay ? 'true' : 'false');
    }
  }

  // Desktop/tablet quick-switch buttons to the other languages' matching topic
  const topicSuffix = unitId.replace(/^(jp|kr|cz)_card_/, ''); // e.g. '01_food'
  let langLinks = [];
  const topLeft = document.querySelector('.lc-top-left');
  if (topLeft && /^\d{2}_[a-z0-9]+$/.test(topicSuffix)) {
    const sw = document.createElement('div');
    sw.className = 'lc-lang-switch';
    const allTargets = [
      { id: 'tw', label: '🇹🇼 台語版', base: `../../Taiwanese/Slide/tw${topicSuffix}.html` },
      { id: 'jp', label: '🇯🇵 日語版', base: `../../Japanese/Slide/jp_card_${topicSuffix}.html` },
      { id: 'kr', label: '🇰🇷 韓語版', base: `../../Korean/Slide/kr_card_${topicSuffix}.html` },
      { id: 'cz', label: '🇨🇿 捷克語版', base: `../../Czech/Slide/cz_card_${topicSuffix}.html` }
    ];
    const targets = allTargets.filter(t => t.id !== lang);
    targets.forEach((t) => {
      const a = document.createElement('a');
      a.className = 'lc-lang-link';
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

  function loadAllProgress() {
    try {
      const raw = JSON.parse(localStorage.getItem(LANG_META.progressKey) || '{}');
      return raw && typeof raw === 'object' ? raw : {};
    } catch (_) {
      return {};
    }
  }

  function getUnitReadSet() {
    const all = loadAllProgress();
    const u = all[unitId];
    return new Set(Array.isArray(u && u.read) ? u.read : []);
  }

  function markCardRead(slug) {
    if (!slug) return;
    const all = loadAllProgress();
    const u = all[unitId] || { read: [], total: items.length };
    const set = new Set(Array.isArray(u.read) ? u.read : []);
    set.add(slug);
    all[unitId] = { read: Array.from(set), total: items.length, updatedAt: Date.now() };
    try { localStorage.setItem(LANG_META.progressKey, JSON.stringify(all)); } catch (_) {}
    renderDots();
  }

  function stopAllTimersAndAudio() {
    playToken++;
    if (seqTimer) { clearTimeout(seqTimer); seqTimer = null; }
    if (autoTimer) { clearTimeout(autoTimer); autoTimer = null; }
    if (nextCardTimer) { clearTimeout(nextCardTimer); nextCardTimer = null; }
    if (speakTimer) { clearInterval(speakTimer); speakTimer = null; }
    if (activeAudio) {
      try { activeAudio.pause(); activeAudio.currentTime = 0; } catch (_) {}
      activeAudio = null;
    }
    if (window.speechSynthesis) {
      try { window.speechSynthesis.cancel(); } catch (_) {}
    }
    clearHighlights();
  }

  function clearHighlights() {
    document.querySelectorAll('.is-speaking, .is-waiting').forEach(el => {
      el.classList.remove('is-speaking', 'is-waiting');
    });
    const status = document.getElementById('lcSentStatus');
    if (status) status.textContent = `👆 點例句看逐詞與文法解析`;
  }

  function playClip(src, fallbackText, rate, onEnd) {
    const myToken = playToken;
    let done = false;
    const finish = () => {
      if (done) return;
      done = true;
      if (myToken === playToken && typeof onEnd === 'function') onEnd();
    };

    if (src) {
      const audio = new Audio(src);
      audio.playbackRate = rate || 1.0;
      activeAudio = audio;
      audio.onended = finish;
      audio.onerror = () => speakFallback(fallbackText, rate, finish);
      const p = audio.play();
      if (p && typeof p.catch === 'function') {
        p.catch(() => speakFallback(fallbackText, rate, finish));
      }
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
    u.lang = LANG_META.speechLang;
    u.rate = rate || 1.0;
    u.onend = () => { if (typeof onEnd === 'function') onEnd(); };
    u.onerror = () => { if (typeof onEnd === 'function') onEnd(); };
    window.speechSynthesis.speak(u);
  }

  function currentRate() {
    return slowMode ? 0.58 : 0.76;
  }

  function playWordAndSentence(item, onComplete) {
    stopAllTimersAndAudio();
    const myToken = playToken;
    const photoPane = document.getElementById('lcPhotoPane');
    const wordBox = document.getElementById('lcWordBox');
    const sentBox = document.getElementById('lcSentBox');
    const status = document.getElementById('lcSentStatus');

    if (photoPane) photoPane.classList.add('is-speaking');
    if (wordBox) wordBox.classList.add('is-speaking');
    if (status) status.textContent = `🔊 正在朗讀${LANG_META.name}單字…`;

    playClip(item.wordAudio, item.word, currentRate(), () => {
      if (myToken !== playToken) return;
      if (wordBox) wordBox.classList.remove('is-speaking');
      if (sentBox) sentBox.classList.add('is-waiting');
      if (status) status.textContent = `⏳ 停頓一下，朗讀${LANG_META.name}例句…`;

      seqTimer = setTimeout(() => {
        if (myToken !== playToken) return;
        if (sentBox) {
          sentBox.classList.remove('is-waiting');
          sentBox.classList.add('is-speaking');
        }
        if (status) status.textContent = `🔊 正在朗讀${LANG_META.name}例句…`;

        playClip(item.sentAudio, item.sent, currentRate(), () => {
          if (myToken !== playToken) return;
          clearHighlights();
          if (typeof onComplete === 'function') onComplete();
        });
      }, 750);
    });
  }

  function playSentenceOnly(item) {
    stopAllTimersAndAudio();
    const myToken = playToken;
    const sentBox = document.getElementById('lcSentBox');
    const status = document.getElementById('lcSentStatus');
    if (sentBox) sentBox.classList.add('is-speaking');
    if (status) status.textContent = `🔊 正在朗讀${LANG_META.name}例句…`;
    playClip(item.sentAudio, item.sent, currentRate(), () => {
      if (myToken !== playToken) return;
      clearHighlights();
    });
  }

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function renderDots() {
    if (!dotsEl) return;
    const readSet = getUnitReadSet();
    dotsEl.innerHTML = '';
    for (let i = 0; i < totalPages; i++) {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'lc-dot';
      if (i < items.length && readSet.has(items[i].slug)) btn.classList.add('read');
      if (i === current) btn.classList.add('active');
      btn.title = i < items.length
        ? items[i].zhWord
        : (i === storyIdx ? '📖 四格生活小劇場' : (i === listenQuizIdx ? '聽音找圖測驗' : '看圖開口說測驗'));
      btn.addEventListener('click', () => goTo(i));
      dotsEl.appendChild(btn);
    }
  }

  function renderCard(idx) {
    const item = items[idx];
    markCardRead(item.slug);
    const readSet = getUnitReadSet();
    const isRead = readSet.has(item.slug);

    stage.innerHTML = `
      <article class="lc-card ${isRead ? 'is-read' : ''}">
        <div class="lc-photo-pane" id="lcPhotoPane" role="button" tabindex="0" aria-label="點擊朗讀${item.zhWord}">
          <img src="${item.img}" alt="${item.zhWord}">
          ${isRead ? '<span class="lc-read-pill">✓ 已學習</span>' : ''}
          <span class="lc-photo-hint">🔊 點照片聽${LANG_META.name}＋例句</span>
        </div>
        <div class="lc-text-pane">
          <div class="lc-word-box" id="lcWordBox" role="button" tabindex="0">
            ${item.reading ? `<div class="lc-reading">${item.reading}</div>` : ''}
            <div class="lc-word-main">${item.word}</div>
            <div class="lc-romaji">${item.romaji || ''}</div>
            <div class="lc-zh-meaning">${item.zhWord}</div>
          </div>
          <div class="lc-sent-box" id="lcSentBox" role="button" tabindex="0" aria-label="點擊查看例句解析說明">
            <div class="lc-sent-top">
              <div class="lc-sent-status" id="lcSentStatus">👆 點例句看逐詞與文法解析</div>
              <span class="lc-explain-pill">📖 點擊看解析</span>
            </div>
            <div class="lc-sent-target">${item.sent}</div>
            ${item.sentReading ? `<div class="lc-sent-reading">${item.sentReading}</div>` : ''}
            <div class="lc-sent-romaji">${item.sentRomaji || ''}</div>
            <div class="lc-sent-zh">中文：${item.zhSent}</div>
          </div>
          <div class="lc-actions">
            <button type="button" class="lc-action-btn primary" id="lcPlayFullBtn">🔊 再聽一次（詞＋句）</button>
            <button type="button" class="lc-action-btn" id="lcPlaySentBtn">💬 只聽例句</button>
          </div>
        </div>
      </article>
    `;

    document.getElementById('lcPhotoPane').addEventListener('click', () => playWordAndSentence(item));
    document.getElementById('lcWordBox').addEventListener('click', () => playWordAndSentence(item));
    const sentBoxEl = document.getElementById('lcSentBox');
    sentBoxEl.addEventListener('click', () => openExplainModal(item));
    sentBoxEl.addEventListener('keydown', (ev) => {
      if (ev.key === 'Enter' || ev.key === ' ') {
        ev.preventDefault();
        openExplainModal(item);
      }
    });
    document.getElementById('lcPlayFullBtn').addEventListener('click', () => playWordAndSentence(item));
    document.getElementById('lcPlaySentBtn').addEventListener('click', () => playSentenceOnly(item));

    if (unitAutoPlay) {
      const myToken = playToken;
      autoTimer = setTimeout(() => {
        if (!unitAutoPlay || myToken !== playToken || current !== idx) return;
        playWordAndSentence(item, () => {
          if (!unitAutoPlay || current !== idx) return;
          const statusEl = document.getElementById('lcSentStatus');
          if (idx < items.length - 1) {
            if (statusEl) statusEl.textContent = `⏭️ 即將自動前往第 ${idx + 2} / ${items.length} 頁…`;
            nextCardTimer = setTimeout(() => {
              if (unitAutoPlay && current === idx) {
                goTo(idx + 1, { keepUnitAutoPlay: true });
              }
            }, 1100);
          } else {
            setUnitAutoPlay(false);
            if (statusEl) statusEl.textContent = `✅ 本單元 ${items.length} 頁已自動播放完成！`;
          }
        });
      }, 500);
    } else if (autoPlay) {
      const myToken = playToken;
      autoTimer = setTimeout(() => {
        if (myToken === playToken && current === idx) {
          playWordAndSentence(item);
        }
      }, 900);
    }
  }

  function renderListenQuiz() {
    listenOrder = shuffle(items).slice(0, Math.min(6, items.length));
    listenIdx = 0;
    renderListenQuestion();
  }

  function renderListenQuestion() {
    stopAllTimersAndAudio();
    listenLocked = false;
    if (listenIdx >= listenOrder.length) {
      stage.innerHTML = `
        <section class="lc-quiz-card">
          <div class="lc-done-box">
            <h2>🎉 聽音找圖小測驗全部答對！</h2>
            <p class="lc-quiz-prompt">太厲害了！點下方繼續挑戰「看圖開口說」測驗，或再玩一次。</p>
            <div class="lc-done-actions">
              <button type="button" class="lc-action-btn" id="lcReplayListen">🔄 再測驗一次</button>
              <button type="button" class="lc-action-btn primary" id="lcGoSpeak">🗣️ 進入看圖開口說 ➡</button>
            </div>
          </div>
        </section>
      `;
      document.getElementById('lcReplayListen').addEventListener('click', renderListenQuiz);
      document.getElementById('lcGoSpeak').addEventListener('click', () => goTo(items.length + 1));
      return;
    }

    const target = listenOrder[listenIdx];
    const distractors = shuffle(items.filter(x => x.slug !== target.slug)).slice(0, 3);
    const options = shuffle([target, ...distractors]);

    stage.innerHTML = `
      <section class="lc-quiz-card">
        <div class="lc-quiz-head">
          <div>
            <div class="lc-quiz-title">👂 聽音找圖小測驗（第 ${listenIdx + 1} / ${listenOrder.length} 題）</div>
            <div class="lc-quiz-prompt">聽聽看${LANG_META.name}唸的是哪一張照片，直接點選圖片！</div>
          </div>
          <button type="button" class="lc-chip-btn active" id="lcListenReplay">🔊 再聽一次題目</button>
        </div>
        <div class="lc-quiz-grid" id="lcQuizGrid">
          ${options.map(opt => `
            <button type="button" class="lc-quiz-opt" data-slug="${opt.slug}">
              <img src="${opt.img}" alt="選項">
            </button>
          `).join('')}
        </div>
        <div class="lc-quiz-feedback" id="lcQuizFeedback">🔊 正在播放題目…</div>
      </section>
    `;

    const feedbackEl = document.getElementById('lcQuizFeedback');
    const playTarget = () => {
      playClip(target.wordAudio, target.word, currentRate(), () => {
        if (feedbackEl && !listenLocked) feedbackEl.textContent = '👆 請點選正確的照片！';
      });
    };

    document.getElementById('lcListenReplay').addEventListener('click', () => {
      if (!listenLocked) playTarget();
    });

    document.querySelectorAll('.lc-quiz-opt').forEach(btn => {
      btn.addEventListener('click', () => {
        if (listenLocked) return;
        const slug = btn.dataset.slug;
        if (slug === target.slug) {
          listenLocked = true;
          btn.classList.add('is-correct');
          feedbackEl.className = 'lc-quiz-feedback ok';
          feedbackEl.textContent = `⭕ 答對了！${target.word}（${target.zhWord}）— ${target.sent}`;
          const praise = LANG_META.praise[Math.floor(Math.random() * LANG_META.praise.length)];
          const myToken = playToken;
          playClip(praise.src, praise.text, 0.85, () => {
            if (myToken !== playToken) return;
            seqTimer = setTimeout(() => {
              if (myToken !== playToken) return;
              playClip(target.sentAudio, target.sent, currentRate(), () => {
                if (myToken !== playToken) return;
                seqTimer = setTimeout(() => {
                  if (myToken !== playToken) return;
                  listenIdx++;
                  renderListenQuestion();
                }, 1000);
              });
            }, 350);
          });
        } else {
          btn.classList.add('is-wrong');
          feedbackEl.className = 'lc-quiz-feedback';
          feedbackEl.textContent = '❌ 不太對喔，再聽一次試試看！';
          const retry = LANG_META.retry[Math.floor(Math.random() * LANG_META.retry.length)];
          const myToken = playToken;
          playClip(retry.src, retry.text, 0.85, () => {
            if (myToken !== playToken) return;
            seqTimer = setTimeout(() => {
              if (myToken !== playToken && !listenLocked) return;
              playTarget();
            }, 400);
          });
        }
      });
    });

    const myToken = playToken;
    autoTimer = setTimeout(() => {
      if (myToken === playToken) playTarget();
    }, 500);
  }

  function renderSpeakQuiz() {
    speakOrder = shuffle(items).slice(0, Math.min(6, items.length));
    speakIdx = 0;
    renderSpeakQuestion();
  }

  function renderSpeakQuestion() {
    stopAllTimersAndAudio();
    if (speakIdx >= speakOrder.length) {
      stage.innerHTML = `
        <section class="lc-quiz-card">
          <div class="lc-done-box">
            <h2>🏆 本單元全部完成！</h2>
            <p class="lc-quiz-prompt">恭喜您完成了「${deck.title}」全部 ${items.length} 張寫真圖卡與兩項互動測驗！</p>
            <div class="lc-done-actions">
              <button type="button" class="lc-action-btn" id="lcReplaySpeak">🔄 再練一次口說</button>
              <a class="lc-action-btn" href="../index.html" style="display:inline-flex;align-items:center;text-decoration:none;">🏠 回課程首頁</a>
              ${nextUnit ? `<a class="lc-action-btn primary" href="./${nextUnit.file}" style="display:inline-flex;align-items:center;text-decoration:none;">➡ ${nextUnit.title}</a>` : ''}
            </div>
          </div>
        </section>
      `;
      document.getElementById('lcReplaySpeak').addEventListener('click', renderSpeakQuiz);
      return;
    }

    const item = speakOrder[speakIdx];
    speakSec = 6;
    speakRevealed = false;

    stage.innerHTML = `
      <section class="lc-quiz-card">
        <div class="lc-quiz-head">
          <div>
            <div class="lc-quiz-title">🗣️ 看圖開口說${LANG_META.name}（第 ${speakIdx + 1} / ${speakOrder.length} 題）</div>
            <div class="lc-quiz-prompt">看著照片與中文，大聲唸出${LANG_META.name}！6 秒後自動公布答案並播音。</div>
          </div>
          <button type="button" class="lc-chip-btn" id="lcRevealNowBtn">👀 立即看答案</button>
        </div>
        <div class="lc-speak-body">
          <div class="lc-speak-photo">
            <img src="${item.img}" alt="${item.zhWord}">
          </div>
          <div class="lc-speak-panel">
            <div class="lc-speak-zh">${item.zhWord}</div>
            <div class="lc-speak-timer" id="lcSpeakTimer">⏱️ 剩餘 6 秒…</div>
            <div class="lc-speak-answer is-hidden" id="lcSpeakAnswer">
              想一想，用${LANG_META.name}怎麼說？
            </div>
          </div>
        </div>
      </section>
    `;

    const timerEl = document.getElementById('lcSpeakTimer');
    const ansEl = document.getElementById('lcSpeakAnswer');

    const revealAnswer = () => {
      if (speakRevealed) return;
      speakRevealed = true;
      if (speakTimer) { clearInterval(speakTimer); speakTimer = null; }
      if (timerEl) timerEl.textContent = `🔊 ${LANG_META.name}解答`;
      if (ansEl) {
        ansEl.classList.remove('is-hidden');
        ansEl.innerHTML = `
          ${item.reading ? `<div class="lc-reading" style="font-size:1.05rem;">${item.reading}</div>` : ''}
          <div style="font-size:2rem;font-weight:900;color:var(--ink);">${item.word}</div>
          <div class="lc-romaji" style="margin-top:2px;">${item.romaji || ''}</div>
        `;
      }
      const myToken = playToken;
      playClip(item.wordAudio, item.word, currentRate(), () => {
        if (myToken !== playToken) return;
        seqTimer = setTimeout(() => {
          if (myToken !== playToken) return;
          speakIdx++;
          renderSpeakQuestion();
        }, 1800);
      });
    };

    document.getElementById('lcRevealNowBtn').addEventListener('click', revealAnswer);

    speakTimer = setInterval(() => {
      speakSec--;
      if (speakSec <= 0) {
        revealAnswer();
      } else if (timerEl) {
        timerEl.textContent = `⏱️ 剩餘 ${speakSec} 秒…`;
      }
    }, 1000);
  }

  function renderStoryPage() {
    stopAllTimersAndAudio();
    const story = deck.story;
    if (!story) return;
    stage.innerHTML = `
      <section class="lc-story-card">
        <div class="lc-story-head">
          <h2 class="lc-story-title">📖 ${story.title || '四格生活小劇場'}</h2>
          <button type="button" class="lc-story-playall" id="lcStoryPlayAll">🔊 連播四格對話</button>
        </div>
        <div class="lc-story-stage">
          <div class="lc-story-frame">
            <img src="${story.img}" alt="${story.title || '四格生活小劇場'}">
            <div class="lc-story-grid">
              ${story.panels.map((p, i) => `
                <button type="button" class="lc-story-quad" data-panel-idx="${i}" aria-label="第 ${i + 1} 格：${p.zh}">
                  <div class="lc-sb pos-${p.pos || 'tr'}">
                    <div class="lc-sb-main">${p.text}</div>
                  </div>
                  <span class="lc-story-num">${i + 1}</span>
                </button>
              `).join('')}
            </div>
          </div>
        </div>
        <div class="lc-story-sub" id="lcStorySub">👆 點圖上任一格聽${LANG_META.name}對話與中文翻譯，或按「🔊 連播四格對話」</div>
      </section>
    `;

    const subEl = document.getElementById('lcStorySub');
    const quads = Array.from(stage.querySelectorAll('.lc-story-quad'));

    function playPanel(idx, onDone) {
      const p = story.panels[idx];
      if (!p) return;
      stopAllTimersAndAudio();
      const myToken = playToken;
      quads.forEach((q, k) => q.classList.toggle('is-speaking', k === idx));
      if (subEl) {
        const extra = [p.reading, showRomaji ? p.romaji : ''].filter(Boolean).join(' · ');
        subEl.textContent = `🔊 第 ${idx + 1} 格：${p.text}${extra ? `（${extra}）` : ''}｜中文：${p.zh}`;
      }
      playClip(p.audio, p.text, currentRate(), () => {
        if (myToken !== playToken) return;
        quads.forEach((q) => q.classList.remove('is-speaking'));
        if (typeof onDone === 'function') onDone();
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
        }, 700);
      });
    }

    quads.forEach((btn, i) => btn.addEventListener('click', () => playPanel(i)));
    const playAllBtn = document.getElementById('lcStoryPlayAll');
    if (playAllBtn) playAllBtn.addEventListener('click', () => playAllPanels(0));
  }

  function goTo(idx, opts) {
    const clamped = Math.max(0, Math.min(totalPages - 1, idx));
    if (!(opts && opts.keepUnitAutoPlay) && unitAutoPlay) {
      setUnitAutoPlay(false);
    }
    if (typeof closeExplainModal === 'function') closeExplainModal();
    stopAllTimersAndAudio();
    current = clamped;
    syncLangSwitchLinks(current);

    if (counterEl) {
      if (current < items.length) {
        counterEl.textContent = `${current + 1} / ${items.length}`;
      } else if (current === storyIdx) {
        counterEl.textContent = '📖 劇場';
      } else if (current === listenQuizIdx) {
        counterEl.textContent = '聽力測驗';
      } else {
        counterEl.textContent = '口說測驗';
      }
    }

    if (prevBtn) prevBtn.disabled = current === 0;
    if (nextBtn) {
      if (current === totalPages - 1) {
        nextBtn.textContent = nextUnit ? '下一單元 ➡' : '回首頁 🏠';
      } else if (current === items.length - 1) {
        nextBtn.textContent = hasStory ? '📖 四格劇場 ➡' : '聽力測驗 ➡';
      } else if (current === storyIdx) {
        nextBtn.textContent = '聽力測驗 ➡';
      } else if (current === listenQuizIdx) {
        nextBtn.textContent = '口說測驗 ➡';
      } else {
        nextBtn.textContent = '下一個 ➡';
      }
    }

    renderDots();
    if (current < items.length) {
      renderCard(current);
    } else if (current === storyIdx) {
      renderStoryPage();
    } else if (current === listenQuizIdx) {
      renderListenQuiz();
    } else {
      renderSpeakQuiz();
    }
  }

  if (prevBtn) prevBtn.addEventListener('click', () => goTo(current - 1));
  if (nextBtn) nextBtn.addEventListener('click', () => {
    if (current === totalPages - 1) {
      window.location.href = nextUnit ? `./${nextUnit.file}` : '../index.html';
    } else {
      goTo(current + 1);
    }
  });

  if (romajiBtn) {
    romajiBtn.classList.add('active');
    romajiBtn.addEventListener('click', () => {
      showRomaji = !showRomaji;
      document.body.classList.toggle('hide-romaji', !showRomaji);
      romajiBtn.textContent = showRomaji ? '拼音：開' : '拼音：關';
      romajiBtn.classList.toggle('active', showRomaji);
    });
  }

  if (speedBtn) {
    speedBtn.textContent = '🐇 正常';
    speedBtn.addEventListener('click', () => {
      slowMode = !slowMode;
      speedBtn.textContent = slowMode ? '🐢 更慢速' : '🐇 正常';
      speedBtn.classList.toggle('active', slowMode);
      if (activeAudio) activeAudio.playbackRate = currentRate();
    });
  }

  if (autoBtn) {
    autoBtn.classList.add('active');
    autoBtn.addEventListener('click', () => {
      autoPlay = !autoPlay;
      autoBtn.textContent = autoPlay ? '自動唸：開' : '自動唸：關';
      autoBtn.classList.toggle('active', autoPlay);
    });
  }

  if (unitAutoBtn) {
    unitAutoBtn.addEventListener('click', () => {
      if (unitAutoPlay) {
        setUnitAutoPlay(false);
        stopAllTimersAndAudio();
      } else {
        setUnitAutoPlay(true);
        goTo(0, { keepUnitAutoPlay: true });
      }
    });
  }

  // Sentence Explanation Modal
  const expBackdrop = document.createElement('div');
  expBackdrop.className = 'lc-exp-backdrop';
  expBackdrop.setAttribute('aria-hidden', 'true');
  expBackdrop.innerHTML = `
    <div class="lc-exp-modal" role="dialog" aria-modal="true" aria-labelledby="lcExpTitle">
      <div class="lc-exp-head">
        <h3 id="lcExpTitle">📖 ${LANG_META.name}例句解析</h3>
        <button type="button" class="lc-exp-close" id="lcExpClose" aria-label="關閉">✕</button>
      </div>
      <div class="lc-exp-body">
        <div class="lc-exp-hero">
          <div class="lc-exp-hero-top">
            <div class="lc-exp-sent" id="lcExpSent"></div>
            <button type="button" class="lc-exp-speak-btn" id="lcExpSpeakBtn">🔊 聽例句</button>
          </div>
          <div class="lc-exp-reading" id="lcExpReading"></div>
          <div class="lc-exp-romaji" id="lcExpRomaji"></div>
          <div class="lc-exp-zh" id="lcExpZh"></div>
        </div>
        <div class="lc-exp-section">
          <div class="lc-exp-section-title">🔍 逐詞拆解</div>
          <div class="lc-exp-section-text" id="lcExpBreakdown"></div>
        </div>
        <div class="lc-exp-section">
          <div class="lc-exp-section-title">📘 文法重點</div>
          <div class="lc-exp-section-text" id="lcExpGrammar"></div>
        </div>
        <div class="lc-exp-section">
          <div class="lc-exp-section-title">💡 生活應用與替換</div>
          <div class="lc-exp-section-text" id="lcExpUsage"></div>
        </div>
      </div>
    </div>
  `;
  document.body.appendChild(expBackdrop);

  let modalItem = null;
  const expSentEl = expBackdrop.querySelector('#lcExpSent');
  const expReadingEl = expBackdrop.querySelector('#lcExpReading');
  const expRomajiEl = expBackdrop.querySelector('#lcExpRomaji');
  const expZhEl = expBackdrop.querySelector('#lcExpZh');
  const expBreakdownEl = expBackdrop.querySelector('#lcExpBreakdown');
  const expGrammarEl = expBackdrop.querySelector('#lcExpGrammar');
  const expUsageEl = expBackdrop.querySelector('#lcExpUsage');
  const expSpeakBtn = expBackdrop.querySelector('#lcExpSpeakBtn');
  const expCloseBtn = expBackdrop.querySelector('#lcExpClose');

  function lookupExplain(item) {
    const db = (window.LANG_CARDS_EXPLAIN && window.LANG_CARDS_EXPLAIN[lang]) || {};
    const key = `${unitId}:${item.slug}`;
    return db[key] || db[item.sent] || null;
  }

  function openExplainModal(item) {
    if (!item) return;
    if (unitAutoPlay) {
      setUnitAutoPlay(false);
      stopAllTimersAndAudio();
    }
    modalItem = item;
    expSentEl.textContent = item.sent || '';
    if (item.sentReading) {
      expReadingEl.textContent = item.sentReading;
      expReadingEl.style.display = '';
    } else {
      expReadingEl.textContent = '';
      expReadingEl.style.display = 'none';
    }
    expRomajiEl.textContent = item.sentRomaji || '';
    expZhEl.textContent = `中文：${item.zhSent || ''}`;

    const info = lookupExplain(item);
    if (info) {
      expBreakdownEl.textContent = info.breakdown || '—';
      expGrammarEl.textContent = info.grammar || '—';
      expUsageEl.textContent = info.usage || '—';
    } else {
      expBreakdownEl.textContent = `${item.word}（${item.zhWord}）— ${item.sent}`;
      expGrammarEl.textContent = `此句圍繞核心單字「${item.word}（${item.zhWord}）」構成，建議搭配上方朗讀按鈕反覆跟讀語調。`;
      expUsageEl.textContent = `可嘗試將句中的「${item.word}」替換成本單元其他單字，練習造出屬於自己的生活例句。`;
    }

    expBackdrop.classList.add('open');
    expBackdrop.setAttribute('aria-hidden', 'false');
  }

  function closeExplainModal() {
    expBackdrop.classList.remove('open');
    expBackdrop.setAttribute('aria-hidden', 'true');
  }

  expCloseBtn.addEventListener('click', closeExplainModal);
  expBackdrop.addEventListener('click', (e) => {
    if (e.target === expBackdrop) closeExplainModal();
  });
  expSpeakBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    if (modalItem) playSentenceOnly(modalItem);
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && expBackdrop.classList.contains('open')) {
      e.preventDefault();
      closeExplainModal();
      return;
    }
    if (expBackdrop.classList.contains('open')) return;
    if (e.key === 'ArrowRight') {
      e.preventDefault();
      if (current < totalPages - 1) goTo(current + 1);
    } else if (e.key === 'ArrowLeft') {
      e.preventDefault();
      if (current > 0) goTo(current - 1);
    } else if (e.key === ' ' && current < items.length) {
      e.preventDefault();
      playWordAndSentence(items[current]);
    } else if ((e.key === 'r' || e.key === 'R') && romajiBtn) {
      e.preventDefault();
      romajiBtn.click();
    }
  });

  const initSlug = new URLSearchParams(window.location.search).get('card');
  const initIdx = initSlug ? items.findIndex((it) => it.slug === initSlug) : -1;
  goTo(initIdx >= 0 ? initIdx : 0);
})();
