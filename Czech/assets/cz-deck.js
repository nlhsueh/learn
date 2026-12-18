/* nLearn Czech Interactive Deck Runtime (Pre-generated Vlasta MP3 + Chapter Nav + Grammar Modal + Quiz) */
(function () {
  const slides = Array.from(document.querySelectorAll('.slide'));
  if (!slides.length) return;

  const CHAPTERS = [
    { file: 'cz01_alphabet_vowels.html', label: 'Unit 01：捷克語字母與長短母音密碼' },
    { file: 'cz02_diacritics_consonants.html', label: 'Unit 02：小勾勾 Háček 與捲舌音 ř' },
    { file: 'cz03_greetings_intro.html', label: 'Unit 03：打招呼、感謝、道歉與自我介紹' },
    { file: 'cz04_numbers_time_money.html', label: 'Unit 04：數字、點餐與克朗結帳' },
    { file: 'cz05_travel_survival.html', label: 'Unit 05：布拉格旅遊、搭車、問路與救急' }
  ];

  let current = 0;
  let slowMode = false;
  let activeEl = null;
  let currentAudio = null;
  let seqCancelled = false;

  function stopAudio() {
    if (currentAudio) {
      try { currentAudio.pause(); currentAudio.currentTime = 0; } catch (_) {}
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

  function speakCZ(text, el, onEnd) {
    if (!text) return;
    stopAudio();

    const map = window.CZ_AUDIO_MAP || {};
    const fname = map[text];
    if (fname) {
      const audio = new Audio('../audio/' + fname);
      audio.playbackRate = slowMode ? 0.72 : 0.95;
      currentAudio = audio;
      if (el) { activeEl = el; el.classList.add('speaking'); }
      audio.onended = audio.onerror = () => {
        if (currentAudio === audio) currentAudio = null;
        if (activeEl === el) { el.classList.remove('speaking'); activeEl = null; }
        if (onEnd) onEnd();
      };
      audio.play().catch(() => { if (onEnd) onEnd(); });
      return;
    }

    if ('speechSynthesis' in window) {
      const voices = window.speechSynthesis.getVoices();
      const yuna = voices.find(v => /yuna|google 한국의|sunhi/i.test(v.name));
      const utt = new SpeechSynthesisUtterance(text);
      utt.lang = 'cs-CZ';
      if (yuna) utt.voice = yuna;
      utt.rate = slowMode ? 0.58 : 0.75;
      if (el) { activeEl = el; el.classList.add('speaking'); }
      utt.onend = utt.onerror = () => {
        if (activeEl === el) { el.classList.remove('speaking'); activeEl = null; }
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
      speakCZ(el.getAttribute('data-say'), el, () => {
        if (!seqCancelled) setTimeout(next, 280);
      });
    }
    next();
  }

  // 1. Chapter Navigation buttons in bottom bar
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
    prevCh.href = chIdx > 0 ? CHAPTERS[chIdx - 1].file : '#';
    prevCh.title = chIdx > 0 ? ('前往 ' + CHAPTERS[chIdx - 1].label) : '已經是第一章';
    prevBtn.parentNode.insertBefore(leftGroup, prevBtn);
    leftGroup.appendChild(prevCh);
    leftGroup.appendChild(prevBtn);

    const rightGroup = document.createElement('div');
    rightGroup.className = 'bottom-nav-group';
    const nextCh = document.createElement('a');
    nextCh.className = 'tb-btn ch-btn' + (chIdx === CHAPTERS.length - 1 ? ' disabled' : '');
    nextCh.textContent = '下一章 »';
    nextCh.href = chIdx < CHAPTERS.length - 1 ? CHAPTERS[chIdx + 1].file : '#';
    nextCh.title = chIdx < CHAPTERS.length - 1 ? ('前往 ' + CHAPTERS[chIdx + 1].label) : '已經是最後一章';
    nextBtn.parentNode.insertBefore(rightGroup, nextBtn);
    rightGroup.appendChild(nextBtn);
    rightGroup.appendChild(nextCh);
  }

  // 2. Inject IPA phonetic line + "📖 解析" button on every speak-bubble & speak-card
  const ipaMap = window.CZ_IPA_MAP || {};
  document.querySelectorAll('.speak-bubble, .speak-card').forEach(card => {
    const sayText = card.getAttribute('data-say') || '';
    const ipaText = ipaMap[sayText];
    const romEl = card.querySelector('.romaji');
    if (ipaText && romEl && !card.querySelector('.ipa-line')) {
      const ipaDiv = document.createElement('div');
      ipaDiv.className = 'ipa-line';
      ipaDiv.innerHTML = '<span class="ipa-tag">音標</span><span>' + ipaText + '</span>';
      romEl.insertAdjacentElement('afterend', ipaDiv);
    }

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
    expBtn.title = '查看拼讀拆解與文法說明';
    wrap.appendChild(expBtn);
  });

  // 3. Grammar & Pronunciation Modal
  const modalBackdrop = document.createElement('div');
  modalBackdrop.className = 'cz-modal-backdrop';
  modalBackdrop.innerHTML = `
    <div class="cz-modal-card" role="dialog" aria-modal="true" aria-label="捷克語拼讀與文法解析">
      <div class="cz-modal-head">
        <h3>🐻 小熊老師（곰쌤）拼讀與文法解析</h3>
        <button type="button" class="cz-modal-close" aria-label="關閉">✕</button>
      </div>
      <div class="cz-modal-body">
        <div class="cz-modal-sentence">
          <div>
            <div class="kr-main" id="mKrMain" style="font-size:1.25rem;"></div>
            <div class="romaji" id="mRomaji" style="display:block;"></div>
            <div class="ipa-line" id="mIpa" style="display:none;"></div>
            <div class="zh-meaning" id="mZh"></div>
          </div>
          <button type="button" class="tb-btn primary" id="mSpeakBtn">🔊 朗讀</button>
        </div>
        <div class="cz-modal-sec">
          <div class="cz-modal-sec-title">🧩 拼字／逐詞拆解</div>
          <div class="cz-modal-sec-text" id="mBreakdown"></div>
        </div>
        <div class="cz-modal-sec">
          <div class="cz-modal-sec-title">📘 發音嘴型與文法重點</div>
          <div class="cz-modal-sec-text" id="mGrammar"></div>
        </div>
        <div class="cz-modal-sec">
          <div class="cz-modal-sec-title">💬 實用記憶與情境小撇步</div>
          <div class="cz-modal-sec-text" id="mUsage"></div>
        </div>
      </div>
    </div>
  `;
  document.body.appendChild(modalBackdrop);

  const mKrMain = modalBackdrop.querySelector('#mKrMain');
  const mRomaji = modalBackdrop.querySelector('#mRomaji');
  const mIpa = modalBackdrop.querySelector('#mIpa');
  const mZh = modalBackdrop.querySelector('#mZh');
  const mSpeakBtn = modalBackdrop.querySelector('#mSpeakBtn');
  const mBreakdown = modalBackdrop.querySelector('#mBreakdown');
  const mGrammar = modalBackdrop.querySelector('#mGrammar');
  const mUsage = modalBackdrop.querySelector('#mUsage');
  const mClose = modalBackdrop.querySelector('.cz-modal-close');
  let modalSayText = '';

  function openExplainModal(card) {
    const sayText = card.getAttribute('data-say') || '';
    modalSayText = sayText;
    const krEl = card.querySelector('.cz-main');
    const romEl = card.querySelector('.romaji');
    const zhEl = card.querySelector('.zh-meaning');
    mKrMain.innerHTML = krEl ? krEl.innerHTML : sayText;
    mRomaji.textContent = romEl ? romEl.textContent : '';
    const ipaVal = (window.CZ_IPA_MAP || {})[sayText];
    if (ipaVal) {
      mIpa.innerHTML = '<span class="ipa-tag">音標</span><span>' + ipaVal + '</span>';
      mIpa.style.display = 'inline-flex';
    } else {
      mIpa.style.display = 'none';
    }
    mZh.textContent = zhEl ? zhEl.textContent.replace(/中文：點擊揭曉意思/, '') : '';

    const expMap = window.CZ_EXPLAIN_MAP || {};
    const info = expMap[sayText];
    if (info) {
      mBreakdown.textContent = info.breakdown || '—';
      mGrammar.textContent = info.grammar || '—';
      mUsage.textContent = info.usage || '—';
    } else {
      mBreakdown.textContent = sayText;
      mGrammar.textContent = '點擊右上角「🐢 慢速」放慢語速，觀察每個捷克語方塊由「子音＋母音（＋收尾音）」拼合而成的聲音。';
      mUsage.textContent = '跟著朗讀 3 遍，一邊看字形一邊聽發音，就能快速建立捷克語直覺！';
    }
    modalBackdrop.classList.add('open');
  }

  function closeExplainModal() { modalBackdrop.classList.remove('open'); }
  mClose.addEventListener('click', closeExplainModal);
  modalBackdrop.addEventListener('click', (e) => { if (e.target === modalBackdrop) closeExplainModal(); });
  mSpeakBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    seqCancelled = true;
    speakCZ(modalSayText, mSpeakBtn);
  });

  const prevUnit = chIdx > 0 ? { file: CHAPTERS[chIdx - 1].file, label: 'Unit 0' + chIdx } : null;
  const nextUnit = chIdx >= 0 && chIdx < CHAPTERS.length - 1 ? { file: CHAPTERS[chIdx + 1].file, label: 'Unit 0' + (chIdx + 2) } : null;

  // 3b. Czech Pronunciation Quick-Reference Chart Modal
  const ipaRefBackdrop = document.createElement('div');
  ipaRefBackdrop.className = 'cz-modal-backdrop';
  ipaRefBackdrop.innerHTML = `
    <div class="cz-modal-card" role="dialog" aria-modal="true" aria-label="捷克語發音速查表">
      <div class="cz-modal-head">
        <h3>🔤 捷克語發音速查表（一字一音・重音永遠在第一音節）</h3>
        <button type="button" class="cz-modal-close" aria-label="關閉">✕</button>
      </div>
      <div class="cz-modal-body">
        <div class="cz-modal-sec">
          <div class="cz-modal-sec-title">🅰️ 短母音 vs 長母音（加一撇 čárka 拉長兩拍）</div>
          <div class="ipa-ref-grid">
            <div class="ipa-ref-item"><span><strong>a / á</strong> <span class="ipa-ref-sym">/a, aː/</span></span><span>像注音 <b>ㄚ</b>（á 拉長）</span></div>
            <div class="ipa-ref-item"><span><strong>e / é</strong> <span class="ipa-ref-sym">/ɛ, ɛː/</span></span><span>像 <b>ㄝ</b>（é 拉長）</span></div>
            <div class="ipa-ref-item"><span><strong>i, y / í, ý</strong> <span class="ipa-ref-sym">/ɪ, iː/</span></span><span>像 <b>ㄧ</b>（í/ý 拉長）</span></div>
            <div class="ipa-ref-item"><span><strong>o / ó</strong> <span class="ipa-ref-sym">/o, oː/</span></span><span>像 <b>ㄛ</b>（ó 拉長）</span></div>
            <div class="ipa-ref-item"><span><strong>u / ú, ů</strong> <span class="ipa-ref-sym">/u, uː/</span></span><span>像 <b>ㄨ</b>（ú/ů 拉長）</span></div>
            <div class="ipa-ref-item"><span><strong>ě</strong> <span class="ipa-ref-sym">/jɛ/</span></span><span>軟化前音：dě=<b>ㄉㄧㄝ</b>、mě=<b>ㄇㄋㄧㄝ</b></span></div>
          </div>
        </div>
        <div class="cz-modal-sec">
          <div class="cz-modal-sec-title">🅱️ 小勾勾 Háček（ˇ）與台灣人最易混淆字母</div>
          <div class="ipa-ref-grid">
            <div class="ipa-ref-item"><span><strong>č</strong> <span class="ipa-ref-sym">/tʃ/</span></span><span>像 <b>ㄑ / ch</b>（čaj 茶）</span></div>
            <div class="ipa-ref-item"><span><strong>š</strong> <span class="ipa-ref-sym">/ʃ/</span></span><span>像 <b>ㄕ / sh</b>（škola 學校）</span></div>
            <div class="ipa-ref-item"><span><strong>ž</strong> <span class="ipa-ref-sym">/ʒ/</span></span><span>像 <b>ㄖ / zh</b>（žena 女人）</span></div>
            <div class="ipa-ref-item"><span><strong>c</strong> <span class="ipa-ref-sym">/ts/</span></span><span>永遠唸 <b>ㄘ / ts</b>（cena 價格）</span></div>
            <div class="ipa-ref-item"><span><strong>j</strong> <span class="ipa-ref-sym">/j/</span></span><span>永遠唸 <b>ㄧ / y</b>（já 我）</span></div>
            <div class="ipa-ref-item"><span><strong>ch</strong> <span class="ipa-ref-sym">/x/</span></span><span>像 <b>ㄏ / kh</b>（chléb 麵包）</span></div>
            <div class="ipa-ref-item"><span><strong>r / ř</strong> <span class="ipa-ref-sym">/r, r̝/</span></span><span>輕彈舌／邊彈舌邊帶 <b>ㄖ</b>（tři 三）</span></div>
            <div class="ipa-ref-item"><span><strong>重音規則</strong></span><span>永遠落在<b>第一個音節</b>！</span></div>
          </div>
        </div>
      </div>
    </div>
  `;
  document.body.appendChild(ipaRefBackdrop);
  ipaRefBackdrop.querySelector('.cz-modal-close').addEventListener('click', () => ipaRefBackdrop.classList.remove('open'));
  ipaRefBackdrop.addEventListener('click', (e) => { if (e.target === ipaRefBackdrop) ipaRefBackdrop.classList.remove('open'); });

  const topbarRight = document.querySelector('.topbar-right');
  const romBtnRef = document.getElementById('romajiBtn');
  let themeBtn = null;
  function applyTheme(isDark) {
    document.body.classList.toggle('dark-mode', isDark);
    if (themeBtn) {
      themeBtn.textContent = isDark ? '☀️ 淺色' : '🌙 深色';
      themeBtn.classList.toggle('active', isDark);
    }
  }
  if (topbarRight && romBtnRef) {
    const ipaRefBtn = document.createElement('button');
    ipaRefBtn.type = 'button';
    ipaRefBtn.className = 'tb-btn';
    ipaRefBtn.textContent = '🔤 音標表';
    ipaRefBtn.title = '查看捷克語 ↔ 英文音標（KK/IPA）速查表';
    ipaRefBtn.addEventListener('click', () => ipaRefBackdrop.classList.add('open'));
    topbarRight.insertBefore(ipaRefBtn, romBtnRef);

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
      charBtn.addEventListener('click', () => window.NLearnCustomizer.open('kr'));
      topbarRight.insertBefore(charBtn, counterRef || null);
    }
    topbarRight.insertBefore(themeBtn, counterRef || null);
    let savedDark = false;
    try { savedDark = localStorage.getItem('nlh_lang_theme') === 'dark'; } catch (_) {}
    applyTheme(savedDark);
  }

  if (window.NLearnCustomizer) {
    const modalHeadTitle = modalBackdrop.querySelector('.cz-modal-head h3');
    window.NLearnCustomizer.init('kr', (prefs) => {
      if (modalHeadTitle) {
        modalHeadTitle.textContent = '🐻 ' + prefs.kr.teacher.name + '（곰쌤）拼讀與文法解析';
      }
    });
  }
  if (window.NLearnStudy) {
    window.NLearnStudy.init({ base: '../../', course: 'korean' });
  }

  // 4. Click handlers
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
      const items = Array.from(slides[current].querySelectorAll('[data-say]'));
      playSequence(items);
      return;
    }
    const spkEl = e.target.closest('[data-say]');
    if (spkEl) {
      e.stopPropagation();
      seqCancelled = true;
      speakCZ(spkEl.getAttribute('data-say'), spkEl);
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
        if (fb) { fb.className = 'quiz-fb show ok'; fb.innerHTML = '✅ <strong>答對了！</strong> ' + explain; }
      } else {
        opt.classList.add('wrong');
        const rightBtn = box.querySelector('.quiz-opt[data-opt="' + ans + '"]');
        if (rightBtn) rightBtn.classList.add('correct');
        if (fb) { fb.className = 'quiz-fb show no'; fb.innerHTML = '❌ <strong>差一點！正確答案是 ' + ans + '。</strong> ' + explain; }
      }
      if (sayAfter) { seqCancelled = true; speakCZ(sayAfter, opt); }
    }
  });

  // 5. Navigation & controls
  const counterEl = document.getElementById('slideCounter');
  const progressFill = document.getElementById('progressFill');
  const progressTrack = document.getElementById('progressTrack');
  const speedBtn = document.getElementById('speedBtn');
  const romajiBtn = document.getElementById('romajiBtn');
  const speakSlideBtn = document.getElementById('speakSlideBtn');
  const jumpBtn = document.getElementById('jumpBtn');
  const jumpMenu = document.getElementById('jumpMenu');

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
      btn.addEventListener('click', () => { goTo(i); jumpMenu.classList.remove('open'); });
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
    if (prevBtn) {
      prevBtn.disabled = current === 0 && !prevUnit;
      prevBtn.textContent = (current === 0 && prevUnit) ? ('← 上一單元（' + prevUnit.label + '）') : '← 上一頁';
    }
    if (nextBtn) {
      nextBtn.disabled = false;
      if (current === slides.length - 1) {
        nextBtn.textContent = nextUnit ? ('下一單元（' + nextUnit.label + '）→') : '🖼️ 進入寫真圖卡 →';
      } else {
        nextBtn.textContent = '下一頁 →';
      }
    }
    if (sidePrevBtn) sidePrevBtn.disabled = current === 0;
    if (sideNextBtn) sideNextBtn.disabled = current === slides.length - 1;
    if (jumpMenu) jumpMenu.querySelectorAll('.jump-item').forEach((it, i) => it.classList.toggle('current', i === current));
    history.replaceState(null, '', '#' + (current + 1));
  }

  if (prevBtn) prevBtn.addEventListener('click', () => {
    if (current === 0 && prevUnit) { window.location.href = prevUnit.file; return; }
    goTo(current - 1);
  });
  if (nextBtn) nextBtn.addEventListener('click', () => {
    if (current === slides.length - 1) {
      window.location.href = nextUnit ? nextUnit.file : 'cz_card_01_food.html';
      return;
    }
    goTo(current + 1);
  });
  if (progressTrack) {
    progressTrack.addEventListener('click', (e) => {
      const rect = progressTrack.getBoundingClientRect();
      goTo(Math.min(slides.length - 1, Math.max(0, Math.floor(((e.clientX - rect.left) / rect.width) * slides.length))));
    });
  }
  if (speedBtn) {
    speedBtn.addEventListener('click', () => {
      slowMode = !slowMode;
      speedBtn.textContent = slowMode ? '🐢 慢速 (0.72x)' : '🐇 標準語速';
      speedBtn.classList.toggle('active', slowMode);
      if (currentAudio) currentAudio.playbackRate = slowMode ? 0.72 : 0.95;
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
    jumpBtn.addEventListener('click', (e) => { e.stopPropagation(); jumpMenu.classList.toggle('open'); });
    document.addEventListener('click', () => jumpMenu.classList.remove('open'));
  }

  document.addEventListener('keydown', (e) => {
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
    if (e.key === 'Escape') {
      if (ipaRefBackdrop.classList.contains('open')) ipaRefBackdrop.classList.remove('open');
      else if (modalBackdrop.classList.contains('open')) closeExplainModal();
      else window.location.href = '../index.html';
      return;
    }
    if (modalBackdrop.classList.contains('open') || ipaRefBackdrop.classList.contains('open') || (window.NLearnCustomizer && window.NLearnCustomizer.isOpen()) || (window.NLearnStudy && window.NLearnStudy.isOpen())) return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') { e.preventDefault(); goTo(current + 1); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); goTo(current - 1); }
    else if (e.key === 'Home') goTo(0);
    else if (e.key === 'End') goTo(slides.length - 1);
    else if (e.key === 'r' || e.key === 'R') { if (romajiBtn) romajiBtn.click(); }
    else if (e.key === 's' || e.key === 'S') { if (speakSlideBtn) speakSlideBtn.click(); }
    else if (e.key === 'd' || e.key === 'D') { if (themeBtn) themeBtn.click(); }
  });

  const hashNum = parseInt((location.hash || '').replace('#', ''), 10);
  goTo(!isNaN(hashNum) && hashNum >= 1 && hashNum <= slides.length ? hashNum - 1 : 0);
})();
