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

  // 0a. Inject Voice & Demo icon buttons into every content slide's .slide-head
  const deckFile = (location.pathname.split('/').pop() || '').trim();
  const deckMatch = deckFile.match(/^py(\d+)/i);
  const deckPrefix = deckMatch ? ('ch' + deckMatch[1].padStart(2, '0')) : '';
  const audioMapInit = window.PY_AUDIO_MAP || {};

  slides.forEach((slide, idx) => {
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

    const speakerRoles = Array.from(slide.querySelectorAll('.speaker-name .cast-name[data-role]'))
      .map(el => el.getAttribute('data-role'));
    const isTaSlide = speakerRoles.length === 1 && speakerRoles[0] === 'ta';

    const explicitAudioId = slide.getAttribute('data-audio-id');
    const pageAudioId = explicitAudioId === 'none'
      ? ''
      : (explicitAudioId || (deckPrefix ? `${deckPrefix}_p${String(idx + 1).padStart(2, '0')}` : ''));
    const hasPageAudio = !!(pageAudioId && audioMapInit[pageAudioId]);
    const voiceBtn = document.createElement('button');
    voiceBtn.type = 'button';
    if (hasPageAudio) {
      const baseLabel = isTaSlide ? '🎙️ 助教講解 (P)' : '🎙️ 老師講解 (P)';
      voiceBtn.className = 'head-media-btn voice-page-btn voice-btn' + (isTaSlide ? ' ta-voice' : '');
      voiceBtn.setAttribute('data-audio-id', pageAudioId);
      voiceBtn.setAttribute('data-label', baseLabel);
      voiceBtn.title = isTaSlide
        ? '[快捷鍵 P 播放／暫停] 點擊收聽助教自然語音講解（播滿 80% 計完成，可暫停／加速 20%）'
        : '[快捷鍵 P 播放／暫停] 點擊收聽薛教授自然語音講解（播滿 80% 計完成，可暫停／加速 20%）';
      voiceBtn.textContent = baseLabel;
      actions.appendChild(voiceBtn);

      const speedBtn = document.createElement('button');
      speedBtn.type = 'button';
      speedBtn.className = 'head-media-btn voice-speed-btn';
      speedBtn.title = '切換語音播放速度（1.0x / 1.2x 加速 20%）';
      speedBtn.textContent = '1.0x';
      actions.appendChild(speedBtn);

      if (window.PY_TRANSCRIPT_MAP && window.PY_TRANSCRIPT_MAP[pageAudioId]) {
        const tsBtn = document.createElement('button');
        tsBtn.type = 'button';
        tsBtn.className = 'head-media-btn voice-transcript-btn';
        tsBtn.setAttribute('data-transcript-id', pageAudioId);
        tsBtn.title = '開啟／收起右側語音逐字講稿側邊欄（方便閱讀與點擊跳句）';
        tsBtn.textContent = '📝 講稿';
        actions.appendChild(tsBtn);
      }
    } else {
      voiceBtn.className = 'head-media-btn voice-page-btn is-disabled';
      voiceBtn.disabled = true;
      voiceBtn.title = '本頁語音講解（錄製中，即將上線）';
      voiceBtn.innerHTML = '🎙️ 語音講解 <span class="soon-chip">待上線</span>';
      actions.appendChild(voiceBtn);
    }

    head.appendChild(actions);
  });

  // 0. Natural Voice Explanation Player (Prof & TA MP3s: Pause/Resume, 1.0x/1.2x, 80% Completion)
  let currentAudio = null;
  let activeVoiceBtn = null;
  let voiceRate = 1.0;
  try {
    const savedRate = parseFloat(localStorage.getItem('nlh_py_voice_rate') || '1.0');
    if (savedRate === 1.2) voiceRate = 1.2;
  } catch (_) {}

  function syncSpeedButtons() {
    const label = voiceRate === 1.2 ? '1.2x' : '1.0x';
    document.querySelectorAll('.voice-speed-btn').forEach(b => {
      b.textContent = label;
      b.classList.toggle('is-fast', voiceRate === 1.2);
    });
  }
  syncSpeedButtons();

  function toggleVoiceSpeed() {
    voiceRate = voiceRate === 1.0 ? 1.2 : 1.0;
    try { localStorage.setItem('nlh_py_voice_rate', String(voiceRate)); } catch (_) {}
    syncSpeedButtons();
    if (currentAudio) {
      try { currentAudio.playbackRate = voiceRate; } catch (_) {}
    }
  }

  function isVoiceDone(btn) {
    return !!(btn && btn.dataset.iid && typeof completedInteractions !== 'undefined' && completedInteractions.has(btn.dataset.iid));
  }

  function setVoiceIdleLabel(btn) {
    if (!btn) return;
    const baseLbl = btn.getAttribute('data-label') || btn.textContent;
    const done = isVoiceDone(btn);
    btn.classList.toggle('is-done', done);
    btn.textContent = done ? `${baseLbl} ✓` : baseLbl;
  }

  function refreshAllVoiceDoneUI() {
    document.querySelectorAll('.voice-btn[data-audio-id]').forEach(btn => {
      if (btn !== activeVoiceBtn) setVoiceIdleLabel(btn);
    });
  }

  // 0b. Single-Line Synced Subtitles + Right-Side Transcript Reading Sidebar
  let subtitleEnabled = true;
  try { subtitleEnabled = localStorage.getItem('nlh_py_subtitle_off') !== '1'; } catch (_) {}

  const subtitleBar = document.createElement('div');
  subtitleBar.id = 'pySubtitleBar';
  subtitleBar.className = 'py-subtitle-bar';
  subtitleBar.setAttribute('aria-live', 'polite');
  document.body.appendChild(subtitleBar);

  const tsSidebar = document.createElement('aside');
  tsSidebar.id = 'pyTranscriptSidebar';
  tsSidebar.className = 'py-transcript-sidebar';
  tsSidebar.setAttribute('aria-label', '本頁語音講稿側邊欄');
  tsSidebar.innerHTML = `
    <div class="ts-head">
      <h4 id="tsHeadTitle">📝 本頁語音講稿</h4>
      <div class="ts-head-actions">
        <button type="button" class="ts-cc-switch" id="tsCcToggleBtn" role="switch" aria-checked="true" title="顯示或隱藏底部單行字幕">
          <span class="ts-cc-label">CC</span>
          <span class="ts-switch-track" aria-hidden="true"><span class="ts-switch-thumb"></span></span>
        </button>
        <button type="button" class="ts-mini-btn" id="tsCloseBtn" aria-label="關閉">✕</button>
      </div>
    </div>
    <div class="ts-subbar">
      <span>點擊任一句可跳轉語音位置</span>
      <span id="tsCountInfo"></span>
    </div>
    <div class="ts-body" id="tsBody"></div>
  `;
  document.body.appendChild(tsSidebar);

  const tsHeadTitle = tsSidebar.querySelector('#tsHeadTitle');
  const tsBody = tsSidebar.querySelector('#tsBody');
  const tsCountInfo = tsSidebar.querySelector('#tsCountInfo');
  const tsCcToggleBtn = tsSidebar.querySelector('#tsCcToggleBtn');
  const tsCloseBtn = tsSidebar.querySelector('#tsCloseBtn');

  function syncCcBtn() {
    if (tsCcToggleBtn) {
      tsCcToggleBtn.classList.toggle('on', subtitleEnabled);
      tsCcToggleBtn.setAttribute('aria-checked', subtitleEnabled ? 'true' : 'false');
      tsCcToggleBtn.title = subtitleEnabled ? '單行字幕：已開啟（點擊關閉）' : '單行字幕：已關閉（點擊開啟）';
    }
    if (!subtitleEnabled) subtitleBar.classList.remove('show');
  }
  syncCcBtn();

  tsCcToggleBtn.addEventListener('click', () => {
    subtitleEnabled = !subtitleEnabled;
    try { localStorage.setItem('nlh_py_subtitle_off', subtitleEnabled ? '0' : '1'); } catch (_) {}
    syncCcBtn();
  });
  tsCloseBtn.addEventListener('click', () => closeTranscriptSidebar());

  const TRANSCRIPT_DOCK_MIN_W = 1380;
  function isTranscriptDockable() {
    return window.innerWidth >= TRANSCRIPT_DOCK_MIN_W;
  }

  let tsLayoutTimer = null;
  function syncTranscriptLayout() {
    const isOpen = tsSidebar.classList.contains('open');
    const shouldDock = isOpen && isTranscriptDockable();
    document.body.classList.toggle('transcript-docked', shouldDock);
    if (isOpen) {
      if (shouldDock) {
        tsSidebar.style.top = '';
      } else {
        positionTranscriptSidebar();
      }
    }
    if (tsLayoutTimer) clearTimeout(tsLayoutTimer);
    tsLayoutTimer = setTimeout(() => {
      if (typeof realignFloatDock === 'function') realignFloatDock();
      if (typeof autoCompactBubblesOnSlide === 'function' && slides[current]) {
        autoCompactBubblesOnSlide(slides[current]);
      }
    }, 260);
  }

  function positionTranscriptSidebar() {
    if (document.body.classList.contains('transcript-docked')) {
      tsSidebar.style.top = '';
      return;
    }
    const curHead = slides[current] && slides[current].querySelector('.slide-head');
    if (curHead) {
      const rect = curHead.getBoundingClientRect();
      if (rect.bottom > 0) {
        const targetTop = Math.max(122, Math.min(196, Math.round(rect.bottom + 8)));
        tsSidebar.style.top = targetTop + 'px';
        return;
      }
    }
    tsSidebar.style.top = '136px';
  }
  window.addEventListener('resize', () => {
    if (tsSidebar.classList.contains('open')) syncTranscriptLayout();
  });

  // In narrow overlay mode, clicking outside auto-closes the transcript sidebar;
  // in wide docked split mode (>= 1380px), keep it open until the user explicitly closes it!
  document.addEventListener('click', (e) => {
    if (!tsSidebar.classList.contains('open')) return;
    if (document.body.classList.contains('transcript-docked')) return;
    if (tsSidebar.contains(e.target)) return;
    if (e.target.closest('.voice-transcript-btn, .voice-btn, .voice-speed-btn')) return;
    closeTranscriptSidebar();
  }, true);

  const cueCache = new Map();
  function buildSubtitleCues(audioId) {
    if (cueCache.has(audioId)) return cueCache.get(audioId);
    const raw = (window.PY_TRANSCRIPT_MAP && window.PY_TRANSCRIPT_MAP[audioId]) || '';
    if (!raw) return [];
    // Split cleanly into natural single-line clauses (~14-28 chars each)
    const rough = raw.replace(/\s+/g, ' ').trim().split(/(?<=[。！？；，、!?])/);
    const lines = [];
    let buf = '';
    rough.forEach((seg) => {
      const s = seg.trim();
      if (!s) return;
      if (buf && (buf.length + s.length > 26 || /[。！？!?]$/.test(buf))) {
        lines.push(buf);
        buf = s;
      } else {
        buf += s;
      }
    });
    if (buf) lines.push(buf);

    // Weight each line by character length + pause weight for sentence-ending punctuation
    const weights = lines.map((ln) => ln.length + (/[。！？!?]$/.test(ln) ? 4.5 : 1.5));
    const totalW = weights.reduce((a, b) => a + b, 0) || 1;
    let acc = 0;
    const cues = lines.map((text, idx) => {
      const startRatio = acc / totalW;
      acc += weights[idx];
      const endRatio = acc / totalW;
      return { idx, text, startRatio, endRatio };
    });
    cueCache.set(audioId, cues);
    return cues;
  }

  let activeTranscriptAudioId = '';
  let activeCueIdx = -1;

  function renderTranscriptSidebar(audioId) {
    activeTranscriptAudioId = audioId || '';
    const cues = audioId ? buildSubtitleCues(audioId) : [];
    const slideTitle = slides[current]?.getAttribute('data-title') || `第 ${current + 1} 頁`;
    if (tsHeadTitle) tsHeadTitle.textContent = `📝 語音講稿 · P.${current + 1}`;
    if (tsCountInfo) tsCountInfo.textContent = cues.length ? `共 ${cues.length} 句` : '';

    if (!cues.length) {
      tsBody.innerHTML = `<div class="ts-empty">本頁（${slideTitle}）目前尚無語音講稿。</div>`;
      return;
    }

    tsBody.innerHTML = cues.map((c) => `
      <div class="ts-cue${c.idx === activeCueIdx ? ' active' : ''}" data-cue-idx="${c.idx}" data-cue-ratio="${c.startRatio.toFixed(4)}">
        ${c.text}
      </div>
    `).join('');

    tsBody.querySelectorAll('.ts-cue').forEach((el) => {
      el.addEventListener('click', () => {
        const ratio = parseFloat(el.getAttribute('data-cue-ratio') || '0');
        const curSlide = slides[current];
        const vBtn = curSlide && curSlide.querySelector(`.voice-btn[data-audio-id="${audioId}"]`);
        if (!vBtn) return;
        if (activeVoiceBtn === vBtn && currentAudio && currentAudio.duration > 0) {
          currentAudio.currentTime = Math.max(0, Math.min(currentAudio.duration - 0.1, currentAudio.duration * ratio));
          if (currentAudio.paused) toggleVoice(vBtn, autoQueueVoice);
        } else {
          toggleVoice(vBtn, false);
          const seekOnReady = () => {
            if (currentAudio && currentAudio.duration > 0) {
              currentAudio.currentTime = Math.max(0, Math.min(currentAudio.duration - 0.1, currentAudio.duration * ratio));
            }
          };
          if (currentAudio) currentAudio.addEventListener('loadedmetadata', seekOnReady, { once: true });
        }
      });
    });
  }

  function openTranscriptSidebar(audioId) {
    renderTranscriptSidebar(audioId);
    tsSidebar.classList.add('open');
    syncTranscriptLayout();
    document.querySelectorAll('.voice-transcript-btn').forEach(b => b.classList.toggle('active', b.getAttribute('data-transcript-id') === audioId));
  }

  function closeTranscriptSidebar() {
    tsSidebar.classList.remove('open');
    syncTranscriptLayout();
    document.querySelectorAll('.voice-transcript-btn').forEach(b => b.classList.remove('active'));
  }

  function updateSubtitleAndSidebar(audioId, ratio, isTa) {
    const cues = buildSubtitleCues(audioId);
    if (!cues.length) {
      subtitleBar.classList.remove('show');
      return;
    }
    const found = cues.find((c) => ratio >= c.startRatio && ratio < c.endRatio) || cues[cues.length - 1];
    if (found) {
      if (subtitleEnabled) {
        const who = isTa ? '助教' : '老師';
        subtitleBar.innerHTML = `<span class="py-subtitle-tag">${who}</span>${found.text}`;
        subtitleBar.classList.add('show');
      }
      if (activeCueIdx !== found.idx) {
        activeCueIdx = found.idx;
        if (tsSidebar.classList.contains('open') && activeTranscriptAudioId === audioId) {
          tsBody.querySelectorAll('.ts-cue').forEach((el, k) => {
            const isCur = k === activeCueIdx;
            el.classList.toggle('active', isCur);
            if (isCur) el.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
          });
        }
      }
    }
  }

  let autoQueueVoice = false;

  function stopVoice() {
    autoQueueVoice = false;
    activeCueIdx = -1;
    subtitleBar.classList.remove('show');
    tsBody.querySelectorAll('.ts-cue.active').forEach(el => el.classList.remove('active'));
    if (currentAudio) {
      try { currentAudio.pause(); currentAudio.currentTime = 0; } catch (_) {}
      currentAudio = null;
    }
    if (activeVoiceBtn) {
      activeVoiceBtn.classList.remove('playing', 'paused');
      setVoiceIdleLabel(activeVoiceBtn);
      activeVoiceBtn = null;
    }
  }

  function toggleVoice(btn, enableQueue) {
    const id = btn.getAttribute('data-audio-id');
    if (!id) return;

    // Clicking the currently active button toggles Pause <-> Resume without resetting progress
    if (activeVoiceBtn === btn && currentAudio) {
      const pct = currentAudio.duration > 0
        ? Math.min(100, Math.round((currentAudio.currentTime / currentAudio.duration) * 100))
        : 0;
      const mark = isVoiceDone(btn) ? ' ✓' : '';
      if (!currentAudio.paused) {
        currentAudio.pause();
        btn.classList.remove('playing');
        btn.classList.add('paused');
        btn.textContent = `▶ 繼續 · ${pct}%${mark}`;
      } else {
        currentAudio.playbackRate = voiceRate;
        btn.classList.remove('paused');
        btn.classList.add('playing');
        btn.textContent = `⏸ 暫停 · ${pct}%${mark}`;
        currentAudio.play().catch(() => stopVoice());
      }
      return;
    }

    stopVoice();
    autoQueueVoice = Boolean(enableQueue);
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
    if (!btn.getAttribute('data-label')) btn.setAttribute('data-label', btn.textContent.replace(/\s*✓$/, ''));
    const audio = new Audio('../audio/' + fname);
    audio.playbackRate = voiceRate;
    currentAudio = audio;
    activeVoiceBtn = btn;
    btn.classList.remove('paused');
    btn.classList.add('playing');
    btn.textContent = `⏸ 暫停 · 0%${isVoiceDone(btn) ? ' ✓' : ''}`;

    const isTaBtn = btn.classList.contains('ta-voice');
    const updateProgress = () => {
      if (currentAudio !== audio || !audio.duration || !isFinite(audio.duration)) return;
      const ratio = audio.currentTime / audio.duration;
      const pct = Math.min(100, Math.round(ratio * 100));
      updateSubtitleAndSidebar(id, ratio, isTaBtn);
      if (pct >= 80 && btn.dataset.iid && !completedInteractions.has(btn.dataset.iid)) {
        recordInteraction(btn.dataset.iid);
        btn.classList.add('is-done');
      }
      const mark = isVoiceDone(btn) ? ' ✓' : '';
      if (!audio.paused) {
        btn.textContent = `⏸ 暫停 · ${pct}%${mark}`;
      }
    };
    updateSubtitleAndSidebar(id, 0, isTaBtn);

    audio.addEventListener('timeupdate', updateProgress);
    audio.onended = () => {
      if (currentAudio === audio) {
        const shouldContinue = autoQueueVoice;
        const finishedBtn = btn;
        if (btn.dataset.iid && !completedInteractions.has(btn.dataset.iid)) {
          recordInteraction(btn.dataset.iid);
        }
        stopVoice();
        if (shouldContinue && slides[current]) {
          const curVoices = Array.from(slides[current].querySelectorAll('.voice-btn[data-audio-id]:not(:disabled)'));
          const nextIdx = curVoices.indexOf(finishedBtn) + 1;
          if (nextIdx > 0 && nextIdx < curVoices.length) {
            setTimeout(() => toggleVoice(curVoices[nextIdx], true), 260);
          }
        }
      }
    };
    audio.onerror = () => {
      if (currentAudio === audio) stopVoice();
    };
    audio.play().catch(() => stopVoice());
  }

  // 1. Live Python Code Runner & Step-by-Step Debugger
  const runnerStates = new WeakMap();
  const useFloatingOutput = document.body.getAttribute('data-floating-output') !== '0';

  // Floating Output Dock (Option A: non-overlapping terminal popup)
  let floatDock = null;
  let floatDragged = false;
  let floatActiveRunner = null;

  function ensureFloatDock() {
    if (floatDock) return floatDock;
    const el = document.createElement('div');
    el.id = 'pyFloatingOut';
    el.className = 'py-float-dock';
    el.setAttribute('role', 'region');
    el.setAttribute('aria-label', '程式執行輸出視窗');
    el.innerHTML = `
      <div class="py-float-head" title="可拖曳移動位置">
        <div class="py-float-title">
          <span class="dot dot-r"></span><span class="dot dot-y"></span><span class="dot dot-g"></span>
          <span class="py-float-fname">output</span>
          <span class="py-float-badge">▶ 執行結果</span>
        </div>
        <div class="py-float-head-btns">
          <button type="button" class="py-float-step-btn" data-step-dir="-1" title="上一步">◀</button>
          <button type="button" class="py-float-step-btn" data-step-dir="1" title="下一步">▶</button>
          <button type="button" class="py-float-close" aria-label="關閉輸出視窗" title="關閉（Esc）">✕</button>
        </div>
      </div>
      <div class="py-float-body">
        <div class="py-float-zone py-float-note-zone">
          <span class="py-float-sec-label">💡 步驟說明</span>
          <div class="py-float-note"></div>
        </div>
        <div class="py-float-zone py-float-vars-zone">
          <span class="py-float-sec-label">📦 變數狀態 <span class="py-float-scope-tag"></span></span>
          <div class="py-float-vars"></div>
        </div>
        <div class="py-float-zone py-float-console-zone">
          <span class="py-float-sec-label">🖥️ 螢幕輸出</span>
          <div class="py-float-console"></div>
        </div>
      </div>
    `;
    document.body.appendChild(el);

    el.querySelectorAll('.py-float-step-btn').forEach(btn => {
      btn.addEventListener('click', (e) => {
        e.stopPropagation();
        if (!floatActiveRunner) return;
        const dir = parseInt(btn.getAttribute('data-step-dir') || '1', 10);
        const steps = getRunnerSteps(floatActiveRunner);
        if (!steps.length) return;
        const cur = runnerStates.has(floatActiveRunner) ? runnerStates.get(floatActiveRunner) : -1;
        const nextIdx = Math.max(0, Math.min(steps.length - 1, cur + dir));
        renderStep(floatActiveRunner, nextIdx);
      });
    });

    el.querySelector('.py-float-close').addEventListener('click', (e) => {
      e.stopPropagation();
      closeFloatDock();
    });

    // Pointer drag on header
    const head = el.querySelector('.py-float-head');
    let dragStart = null;
    head.addEventListener('pointerdown', (e) => {
      if (e.target.closest('.py-float-close')) return;
      const rect = el.getBoundingClientRect();
      dragStart = { x: e.clientX, y: e.clientY, left: rect.left, top: rect.top };
      head.setPointerCapture(e.pointerId);
      el.classList.add('dragging');
    });
    head.addEventListener('pointermove', (e) => {
      if (!dragStart) return;
      floatDragged = true;
      const nx = Math.max(8, Math.min(window.innerWidth - el.offsetWidth - 8, dragStart.left + (e.clientX - dragStart.x)));
      const ny = Math.max(54, Math.min(window.innerHeight - el.offsetHeight - 54, dragStart.top + (e.clientY - dragStart.y)));
      el.style.left = nx + 'px';
      el.style.top = ny + 'px';
      el.style.right = 'auto';
      el.style.bottom = 'auto';
    });
    const endDrag = () => {
      if (!dragStart) return;
      dragStart = null;
      el.classList.remove('dragging');
    };
    head.addEventListener('pointerup', endDrag);
    head.addEventListener('pointercancel', endDrag);

    floatDock = el;
    return el;
  }

  function closeFloatDock() {
    if (!floatDock) return;
    floatDock.classList.remove('open');
    floatDragged = false;
    floatActiveRunner = null;
    floatDock.style.left = '';
    floatDock.style.top = '';
    floatDock.style.right = '';
    floatDock.style.bottom = '';
    floatDock.style.width = '';
    floatDock.style.maxHeight = '';
  }

  function escHtml(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  function showFloatDock(runner, { badge, noteText, localsObj, changedList, varsList, scopeLabel, consoleText, showStepNav }) {
    const el = ensureFloatDock();
    const fnameEl = runner.querySelector('.py-dots span:last-child');
    el.querySelector('.py-float-fname').textContent = fnameEl ? fnameEl.textContent : 'output';
    el.querySelector('.py-float-badge').textContent = badge || '▶ 執行結果';
    el.querySelectorAll('.py-float-step-btn').forEach(b => {
      b.style.display = showStepNav ? 'inline-flex' : 'none';
    });

    const noteZone = el.querySelector('.py-float-note-zone');
    const noteEl = el.querySelector('.py-float-note');
    if (noteText) {
      noteEl.textContent = noteText;
      noteZone.classList.add('show');
    } else {
      noteEl.textContent = '';
      noteZone.classList.remove('show');
    }

    const varsZone = el.querySelector('.py-float-vars-zone');
    const varsEl = el.querySelector('.py-float-vars');
    const scopeTag = el.querySelector('.py-float-scope-tag');
    if (scopeTag) scopeTag.textContent = scopeLabel || '';

    if (localsObj && typeof localsObj === 'object') {
      const entries = Object.entries(localsObj);
      const changedSet = new Set(changedList || []);
      if (entries.length) {
        varsEl.innerHTML = entries.map(([k, v]) => {
          const chgCls = changedSet.has(k) ? ' is-changed' : '';
          return `<span class="var-item${chgCls}"><span class="var-k">${escHtml(k)}</span><span class="var-eq">=</span><span class="var-v">${escHtml(v)}</span></span>`;
        }).join('');
      } else {
        varsEl.innerHTML = '<span class="var-empty">（尚無已建立的變數）</span>';
      }
      varsZone.classList.add('show');
    } else if (Array.isArray(varsList) && varsList.length) {
      varsEl.innerHTML = varsList
        .map(v => '<span class="var-pill">' + escHtml(v) + '</span>')
        .join('');
      varsZone.classList.add('show');
    } else {
      varsEl.innerHTML = '';
      varsZone.classList.remove('show');
    }

    const conEl = el.querySelector('.py-float-console');
    conEl.textContent = consoleText || '(尚未輸出任何文字)';
    el.querySelector('.py-float-console-zone').classList.add('show');

    // Align to the bottom of the opposite card in .manga-split (e.g., Prof/TA panel on the left)
    if (!floatDragged || floatActiveRunner !== runner) {
      floatDragged = false;
      el.style.left = '';
      el.style.top = '';
      el.style.right = '';
      el.style.bottom = '';
      el.style.width = '';
      el.classList.remove('dock-left', 'dock-right');

      const split = runner.closest('.manga-split');
      const sibling = split
        ? Array.from(split.children).find(ch => !ch.contains(runner))
        : null;

      if (sibling && window.innerWidth > 900) {
        const sr = sibling.getBoundingClientRect();
        const bottomGap = Math.max(58, window.innerHeight - sr.bottom);
        el.style.left = Math.round(sr.left) + 'px';
        el.style.width = Math.round(sr.width) + 'px';
        el.style.bottom = Math.round(bottomGap) + 'px';
        el.style.maxHeight = Math.max(180, Math.round(sr.height)) + 'px';
        el.style.right = 'auto';
        el.style.top = 'auto';
      } else {
        el.style.maxHeight = '52vh';
        const rect = runner.getBoundingClientRect();
        const runnerCenterX = rect.left + rect.width / 2;
        const dockOnLeft = runnerCenterX > window.innerWidth * 0.48;
        el.classList.toggle('dock-left', dockOnLeft);
        el.classList.toggle('dock-right', !dockOnLeft);
      }
    }
    floatActiveRunner = runner;
    el.classList.add('open');
  }

  function realignFloatDock() {
    if (!floatDock || !floatDock.classList.contains('open') || !floatActiveRunner || floatDragged) return;
    const el = floatDock;
    const runner = floatActiveRunner;
    el.style.left = '';
    el.style.top = '';
    el.style.right = '';
    el.style.bottom = '';
    el.style.width = '';
    el.classList.remove('dock-left', 'dock-right');

    const split = runner.closest('.manga-split');
    const sibling = split
      ? Array.from(split.children).find(ch => !ch.contains(runner))
      : null;

    if (sibling && window.innerWidth > 900) {
      const sr = sibling.getBoundingClientRect();
      const bottomGap = Math.max(58, window.innerHeight - sr.bottom);
      el.style.left = Math.round(sr.left) + 'px';
      el.style.width = Math.round(sr.width) + 'px';
      el.style.bottom = Math.round(bottomGap) + 'px';
      el.style.maxHeight = Math.max(180, Math.round(sr.height)) + 'px';
      el.style.right = 'auto';
      el.style.top = 'auto';
    } else {
      el.style.maxHeight = '52vh';
      const rect = runner.getBoundingClientRect();
      const runnerCenterX = rect.left + rect.width / 2;
      const dockOnLeft = runnerCenterX > window.innerWidth * 0.48;
      el.classList.toggle('dock-left', dockOnLeft);
      el.classList.toggle('dock-right', !dockOnLeft);
    }
  }

  function getRunnerSteps(runner) {
    try {
      return JSON.parse(runner.getAttribute('data-steps') || '[]');
    } catch (_) {
      return [];
    }
  }

  function resetRunner(runner) {
    runnerStates.set(runner, -1);
    runner.querySelectorAll('.code-line').forEach(l => l.classList.remove('hl', 'hl-prev'));
    const codeBox = runner.querySelector('.py-code-lines');
    if (codeBox) codeBox.scrollTo({ top: 0, behavior: 'smooth' });
    if (useFloatingOutput) {
      if (floatActiveRunner === runner) closeFloatDock();
      return;
    }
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
    const isRealTrace = s && typeof s.locals === 'object' && s.locals !== null;

    let activeLineEl = null;
    runner.querySelectorAll('.code-line').forEach((lineEl, i) => {
      const lno = i + 1;
      const isHit = s.line > 0 && lno === s.line;
      const isPrev = isRealTrace && s.prevLine > 0 && lno === s.prevLine && !isHit;
      lineEl.classList.toggle('hl', isHit);
      lineEl.classList.toggle('hl-prev', isPrev);
      if (isHit) activeLineEl = lineEl;
    });
    if (activeLineEl) {
      const codeBox = runner.querySelector('.py-code-lines');
      if (codeBox && codeBox.scrollHeight > codeBox.clientHeight) {
        const targetTop = activeLineEl.offsetTop - codeBox.offsetTop - (codeBox.clientHeight / 2) + (activeLineEl.offsetHeight / 2);
        codeBox.scrollTo({ top: Math.max(0, targetTop), behavior: 'smooth' });
      }
    }

    if (useFloatingOutput) {
      if (isRealTrace) {
        const badgeTxt = s.done
          ? `✅ 執行完畢（共 ${steps.length - 1} 步）`
          : `👣 第 ${stepIdx + 1}/${steps.length - 1} 步 · 即將執行 L${s.line}`;
        const scopeLabel = s.func ? `（${s.func}() 區域）` : '（主程式）';
        showFloatDock(runner, {
          badge: badgeTxt,
          noteText: s.note || '',
          localsObj: s.locals,
          changedList: s.changed || [],
          scopeLabel,
          consoleText: s.stdout || '',
          showStepNav: true
        });
      } else {
        const outLines = [];
        for (let i = 0; i <= stepIdx; i++) {
          if (steps[i].out) outLines.push(steps[i].out);
        }
        showFloatDock(runner, {
          badge: `👣 步驟 ${stepIdx + 1}/${steps.length}`,
          noteText: s.note || `執行第 ${s.line} 行`,
          varsList: s.vars || [],
          consoleText: outLines.join('\n'),
          showStepNav: true
        });
      }
      return;
    }

    const varsHtml = (s.vars || []).map(v => '<span class="var-pill">' + v + '</span>').join('');
    const stateHtml = '<span>👣 步驟 ' + (stepIdx + 1) + '/' + steps.length + '：' + (s.note || '') + '</span>' + varsHtml;
    const outLines = [];
    for (let i = 0; i <= stepIdx; i++) {
      if (steps[i].out) outLines.push(steps[i].out);
    }
    const st = runner.querySelector('.py-state-bar');
    if (st) {
      st.innerHTML = stateHtml;
      st.classList.add('show');
    }
    const con = runner.querySelector('.py-console');
    if (con) {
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
    runner.querySelectorAll('.code-line').forEach(l => l.classList.remove('hl', 'hl-prev'));
    const lastStep = steps.length ? steps[steps.length - 1] : null;
    const isRealTrace = lastStep && typeof lastStep.locals === 'object' && lastStep.locals !== null;
    const consoleText = fullOut || (isRealTrace ? (lastStep.stdout || '') : steps.filter(s => s.out).map(s => s.out).join('\n')) || '(無輸出)';
    runnerStates.set(runner, steps.length - 1);
    if (useFloatingOutput) {
      if (isRealTrace) {
        showFloatDock(runner, {
          badge: '▶ 執行結果',
          noteText: '✅ 執行完成！點「👣 逐步追蹤」可像 IDE 一樣在每行執行前單步檢視變數',
          localsObj: lastStep.locals,
          changedList: [],
          scopeLabel: '（最終狀態）',
          consoleText,
          showStepNav: steps.length > 0
        });
      } else {
        const lastVars = lastStep && Array.isArray(lastStep.vars) ? lastStep.vars : [];
        showFloatDock(runner, {
          badge: '▶ 執行結果',
          noteText: '✅ 執行完成！可點「👣 逐步追蹤」逐行觀察變數變化',
          varsList: lastVars,
          consoleText,
          showStepNav: steps.length > 0
        });
      }
      return;
    }
    const stateHtml = '<span>✅ 執行完成！可點「👣 逐步追蹤」觀察每一行變數變化</span>';
    const st = runner.querySelector('.py-state-bar');
    if (st) {
      st.innerHTML = stateHtml;
      st.classList.add('show');
    }
    const con = runner.querySelector('.py-console');
    if (con) {
      con.textContent = consoleText;
      con.classList.add('show');
    }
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
  const allDiagrams = Array.from(document.querySelectorAll('.py-diag-host[data-diagram]'));
  allDiagrams.forEach((d, i) => { d.dataset.iid = 'diag-' + i; });
  const allVoices = Array.from(document.querySelectorAll('.voice-btn[data-audio-id]'));
  allVoices.forEach((v, i) => { v.dataset.iid = 'voice-' + i; });
  refreshAllVoiceDoneUI();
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
  const TOTAL_VOICE_DUR_SEC = allVoices.reduce((sum, v) => {
    const aid = v.getAttribute('data-audio-id') || '';
    const d = (window.PY_AUDIO_DURATIONS && Number(window.PY_AUDIO_DURATIONS[aid])) || 0;
    return sum + (d > 0 ? d : 0);
  }, 0);
  const TOTAL_CHECK_ACTS = allRevealCards.length + allRevealPills.length + allQuizzes.length + allDiagrams.length;
  const TOTAL_INTERACTIVE = TOTAL_SLIDES + TOTAL_CODE_ACTS + TOTAL_YT_ACTS + TOTAL_VOICE_ACTS + TOTAL_CHECK_ACTS;

  function fmtMediaDuration(sec) {
    const s = Math.max(0, Math.round(Number(sec) || 0));
    if (s <= 0) return '';
    const m = Math.floor(s / 60);
    const r = s % 60;
    if (m <= 0) return `${r} 秒`;
    return r > 0 ? `${m} 分 ${r} 秒` : `${m} 分鐘`;
  }

  // Inject Chapter Interaction Overview strip onto Slide 1 (Cover)
  const coverSlide = document.querySelector('.slide-cover');
  if (coverSlide && !coverSlide.querySelector('.cover-interact-summary')) {
    const pills = [];
    pills.push(`📄 共 ${TOTAL_SLIDES} 頁`);
    if (TOTAL_CODE_ACTS > 0) pills.push(`💻 程式實作 ${TOTAL_CODE_ACTS} 項`);
    if (allQuizzes.length > 0) pills.push(`📝 選擇測驗 ${allQuizzes.length} 題`);
    if (allDiagrams.length > 0) pills.push(`✨ 互動圖解 ${allDiagrams.length} 組`);
    if (allRevealPills.length + allRevealCards.length > 0) {
      pills.push(`🎯 觀念檢核 ${allRevealPills.length + allRevealCards.length} 項`);
    }
    if (TOTAL_VOICE_ACTS > 0) {
      const vDurStr = fmtMediaDuration(TOTAL_VOICE_DUR_SEC);
      pills.push(`🎙️ 語音講解 ${TOTAL_VOICE_ACTS} 段${vDurStr ? `（約 ${vDurStr}）` : ''}`);
    }
    if (allYtTriggers.length > 0) pills.push(`🎬 Demo 影片 ${allYtTriggers.length} 部`);

    const strip = document.createElement('div');
    strip.className = 'cover-interact-summary';
    strip.innerHTML = `<span class="cis-title">📊 本章互動總覽</span>` + pills.map(p => `<span class="cis-pill">${p}</span>`).join('');
    coverSlide.appendChild(strip);
  }

  const CHAPTER_PROGRESS_KEY = 'nlh_py_chapter_progress_v1';
  const DWELL_KEY = 'nlh_py_dwell_v1_' + curFileForStats;
  const MIN_READ_SEC = 5;
  const FAST_SKIP_SEC = 3;
  const MAX_STAY_SEC = 180;
  const ACTIVE_TOTAL = TOTAL_CODE_ACTS + TOTAL_YT_ACTS + TOTAL_VOICE_ACTS + TOTAL_CHECK_ACTS;

  let dwellState = { sec: {}, fastSkips: [] };
  try {
    const rawDwell = JSON.parse(localStorage.getItem(DWELL_KEY) || '{}');
    if (rawDwell && typeof rawDwell === 'object') {
      dwellState = {
        sec: rawDwell.sec && typeof rawDwell.sec === 'object' ? rawDwell.sec : {},
        fastSkips: Array.isArray(rawDwell.fastSkips) ? rawDwell.fastSkips : []
      };
    }
  } catch (_) {}

  let activeTrackedSlide = -1;
  let slideEnterTs = null;
  let dwellTimer = null;

  function saveDwellState() {
    try { localStorage.setItem(DWELL_KEY, JSON.stringify(dwellState)); } catch (_) {}
  }

  function getDwellMetrics() {
    const vals = Object.values(dwellState.sec).map(v => Math.max(0, Math.round(Number(v) || 0)));
    const totalStudySec = vals.reduce((a, b) => a + b, 0);
    const trackedCount = vals.filter(v => v > 0).length;
    const avgSecPerSlide = trackedCount ? Math.round(totalStudySec / trackedCount) : 0;
    const fastSkipCount = Array.isArray(dwellState.fastSkips) ? dwellState.fastSkips.length : 0;
    const slideDwellSec = slides.map((_, i) => Math.max(0, Math.round(Number(dwellState.sec[i] || 0))));
    return { totalStudySec, avgSecPerSlide, fastSkipCount, slideDwellSec };
  }

  function flushSlideDwell(isLeavingSlide) {
    if (activeTrackedSlide < 0 || slideEnterTs === null) return;
    const now = Date.now();
    const elapsed = Math.min(MAX_STAY_SEC, Math.max(0, Math.round((now - slideEnterTs) / 1000)));
    const prev = Number(dwellState.sec[activeTrackedSlide] || 0);
    const total = prev + elapsed;
    if (elapsed > 0) dwellState.sec[activeTrackedSlide] = total;
    slideEnterTs = isLeavingSlide ? null : now;

    if (isLeavingSlide) {
      const sEl = slides[activeTrackedSlide];
      const isSpecial = !!(sEl && (sEl.classList.contains('slide-cover') || sEl.classList.contains('slide-badges')));
      if (!isSpecial && total < FAST_SKIP_SEC && !completedInteractions.has('slide-' + activeTrackedSlide)) {
        if (!dwellState.fastSkips.includes(activeTrackedSlide)) {
          dwellState.fastSkips.push(activeTrackedSlide);
        }
      }
    }
    saveDwellState();
    syncChapterProgressSummary();
  }

  function startSlideDwell(idx) {
    if (dwellTimer) { clearTimeout(dwellTimer); dwellTimer = null; }
    activeTrackedSlide = idx;
    slideEnterTs = document.visibilityState === 'hidden' ? null : Date.now();
    const sEl = slides[idx];
    const isSpecial = !!(sEl && (sEl.classList.contains('slide-cover') || sEl.classList.contains('slide-badges')));
    if (isSpecial || completedInteractions.has('slide-' + idx)) {
      recordInteraction('slide-' + idx);
      return;
    }
    const prevSec = Number(dwellState.sec[idx] || 0);
    if (prevSec >= MIN_READ_SEC) {
      recordInteraction('slide-' + idx);
      return;
    }
    if (document.visibilityState === 'hidden') return;
    const remMs = Math.max(200, (MIN_READ_SEC - prevSec) * 1000);
    dwellTimer = setTimeout(() => {
      dwellTimer = null;
      if (document.visibilityState === 'visible' && current === idx) {
        flushSlideDwell(false);
        recordInteraction('slide-' + idx);
      }
    }, remMs);
  }

  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'hidden') {
      if (dwellTimer) { clearTimeout(dwellTimer); dwellTimer = null; }
      flushSlideDwell(false);
      slideEnterTs = null;
    } else if (activeTrackedSlide >= 0) {
      startSlideDwell(current);
    }
  });
  window.addEventListener('pagehide', () => {
    if (dwellTimer) { clearTimeout(dwellTimer); dwellTimer = null; }
    flushSlideDwell(false);
  });

  function computeChapterMetrics() {
    const validIds = Array.from(completedInteractions);
    const doneSlides = Math.min(TOTAL_SLIDES, validIds.filter(x => x.startsWith('slide-')).length);
    const doneCode = Math.min(TOTAL_CODE_ACTS, validIds.filter(x => x.startsWith('runner-')).length);
    const doneYt = Math.min(TOTAL_YT_ACTS, validIds.filter(x => x.startsWith('yt-')).length);
    const doneVoice = Math.min(TOTAL_VOICE_ACTS, validIds.filter(x => x.startsWith('voice-')).length);
    const doneCheck = Math.min(TOTAL_CHECK_ACTS, validIds.filter(x => x.startsWith('rcard-') || x.startsWith('rpill-') || x.startsWith('quiz-') || x.startsWith('diag-')).length);
    const doneActive = Math.min(ACTIVE_TOTAL, doneCode + doneYt + doneVoice + doneCheck);
    const doneTotal = Math.min(TOTAL_INTERACTIVE, doneSlides + doneActive);

    const slidePctExact = TOTAL_SLIDES ? Math.min(100, (doneSlides / TOTAL_SLIDES) * 100) : 100;
    const activePctExact = ACTIVE_TOTAL ? Math.min(100, (doneActive / ACTIVE_TOTAL) * 100) : slidePctExact;
    // Weighted progress: 20% page reading + 80% active interactions (code, quiz, reveal, media)
    const rawPct = ACTIVE_TOTAL > 0
      ? (slidePctExact * 0.2 + activePctExact * 0.8)
      : slidePctExact;
    const rawPctInt = Math.round(rawPct);
    const score100 = Math.min(100, Math.round((rawPct / 90) * 100));
    // Dual completion threshold: read >= 80% slides AND complete >= 70% active interactions
    const completed = slidePctExact >= 80 && activePctExact >= 70;
    const perfect = completed && score100 >= 100;
    return {
      doneSlides, doneCode, doneYt, doneVoice, doneCheck, doneActive, doneTotal,
      slidePct: Math.round(slidePctExact),
      activePct: Math.round(activePctExact),
      rawPct, rawPctInt, score100, completed, perfect
    };
  }

  function syncChapterProgressSummary() {
    if (TOTAL_INTERACTIVE <= 0) return;
    const m = computeChapterMetrics();
    const dm = getDwellMetrics();
    try {
      const all = JSON.parse(localStorage.getItem(CHAPTER_PROGRESS_KEY) || '{}');
      all[curFileForStats] = {
        file: curFileForStats,
        doneSlides: m.doneSlides,
        totalSlides: TOTAL_SLIDES,
        doneActive: m.doneActive,
        totalActive: ACTIVE_TOTAL,
        doneTotal: m.doneTotal,
        totalInteractive: TOTAL_INTERACTIVE,
        slidePct: m.slidePct,
        activePct: m.activePct,
        rawPct: m.rawPctInt,
        score100: m.score100,
        completed: m.completed,
        perfect: m.perfect,
        totalStudySec: dm.totalStudySec,
        avgSecPerSlide: dm.avgSecPerSlide,
        fastSkipCount: dm.fastSkipCount,
        slideDwellSec: dm.slideDwellSec,
        updatedAt: Date.now()
      };
      localStorage.setItem(CHAPTER_PROGRESS_KEY, JSON.stringify(all));
    } catch (_) {}
  }

  function saveStats() {
    try { localStorage.setItem(STATS_KEY, JSON.stringify(Array.from(completedInteractions))); } catch (_) {}
    syncChapterProgressSummary();
    if (window.OLearnCloud && window.OLearnCloud.schedulePush) window.OLearnCloud.schedulePush();
  }
  syncChapterProgressSummary();

  window.addEventListener('olearn-cloud-synced', () => {
    try {
      const merged = JSON.parse(localStorage.getItem(STATS_KEY) || '[]');
      if (Array.isArray(merged)) {
        merged.forEach(x => completedInteractions.add(x));
      }
    } catch (_) {}
    syncChapterProgressSummary();
    refreshAllVoiceDoneUI();
    refreshPageStatusIndicators();
    renderChapterStats();
  });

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
    s.querySelectorAll('.reveal-card[data-iid], .reveal-pill[data-iid], .quiz-box[data-iid], .py-diag-host[data-iid], .voice-btn[data-iid]').forEach(el => {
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
      pageStatusPill.innerHTML = `<span class="status-dot status-${curSt.color}"></span><span>${curSt.label}</span><button type="button" class="status-info-btn" aria-label="學習紀錄說明" title="點擊查看學習進度與儲存說明">i</button>`;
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
    let added = false;
    if (!completedInteractions.has(id)) {
      completedInteractions.add(id);
      added = true;
    }
    // Active engagement on the current slide immediately credits the slide as read
    if (!id.startsWith('slide-') && !completedInteractions.has('slide-' + current)) {
      completedInteractions.add('slide-' + current);
      added = true;
    }
    if (added) saveStats();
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
    const m = computeChapterMetrics();
    const { doneSlides, doneCode, doneYt, doneVoice, doneCheck, rawPctInt, score100, completed, perfect } = m;

    const ytInfo = getYtSummary();

    // Build distinct Badges for each interaction type present in this chapter
    const badges = [];
    const slidePct = m.slidePct;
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

    if (TOTAL_CHECK_ACTS > 0) {
      const checkPct = Math.round((doneCheck / TOTAL_CHECK_ACTS) * 100);
      badges.push({
        icon: '🎯',
        cA: '#fbbf24', cB: '#ea580c',
        title: '觀念檢核達人',
        unlocked: checkPct >= 80,
        pct: checkPct,
        desc: `測驗／互動圖解／檢核 ${doneCheck} / ${TOTAL_CHECK_ACTS} 項（達 80% 解鎖）`
      });
    }

    // Unified Media Badge: Video & Voice at the exact same tier (each requires 80% playback)
    const ytCount = allYtTriggers.length;
    const totalMedia = ytCount + TOTAL_VOICE_ACTS;
    if (totalMedia > 0) {
      const doneMedia = ytInfo.doneVideos + doneVoice;
      const mediaPct = Math.round((doneMedia / totalMedia) * 100);
      const totalMediaSec = TOTAL_VOICE_DUR_SEC + (ytInfo.totalDurSec || 0);
      const voiceDurTxt = fmtMediaDuration(TOTAL_VOICE_DUR_SEC);
      const totalDurTxt = fmtMediaDuration(totalMediaSec);
      const durHint = ytCount > 0 && TOTAL_VOICE_ACTS > 0
        ? (ytInfo.totalDurSec > 0 ? `，影音總長約 ${totalDurTxt}` : (voiceDurTxt ? `，語音總長約 ${voiceDurTxt}` : ''))
        : (TOTAL_VOICE_ACTS > 0 ? (voiceDurTxt ? `，總長約 ${voiceDurTxt}` : '') : (ytInfo.totalDurSec > 0 ? `，總長約 ${fmtMediaDuration(ytInfo.totalDurSec)}` : ''));
      let mediaDesc = '';
      if (ytCount > 0 && TOTAL_VOICE_ACTS > 0) {
        mediaDesc = `影音達標 ${doneMedia} / ${totalMedia} 項（影片 ${ytInfo.doneVideos}/${ytCount}、語音 ${doneVoice}/${TOTAL_VOICE_ACTS}${durHint}，各播滿 80% 計完成，達 80% 解鎖）`;
      } else if (TOTAL_VOICE_ACTS > 0) {
        mediaDesc = `語音講解達標 ${doneVoice} / ${TOTAL_VOICE_ACTS} 段（${voiceDurTxt ? `總長約 ${voiceDurTxt}，` : ''}每段播滿 80% 計完成，達 80% 解鎖）`;
      } else {
        mediaDesc = `教學影片達標 ${ytInfo.doneVideos} / ${ytCount} 部（${ytInfo.totalDurSec > 0 ? `總長約 ${fmtMediaDuration(ytInfo.totalDurSec)}，` : ''}每部看滿 80% 計完成，達 80% 解鎖）`;
      }
      badges.push({
        icon: '🎬',
        cA: '#fb7185', cB: '#7c3aed',
        title: '影音專注學者',
        unlocked: mediaPct >= 80,
        pct: mediaPct,
        desc: mediaDesc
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
    const crestTier = perfect ? 'perfect' : (completed ? 'cert' : 'progress');
    const now = new Date();
    const stampDate = `${now.getFullYear()}-${String(now.getMonth()+1).padStart(2,'0')}-${String(now.getDate()).padStart(2,'0')} ${String(now.getHours()).padStart(2,'0')}:${String(now.getMinutes()).padStart(2,'0')}`;
    const ytScan = TOTAL_YT_ACTS > 0 ? ` | YT:${ytInfo.avgPct}%(${ytInfo.totalWatchedSec}s)` : '';
    const scanStr = `NLH-CERT | ${chCode} | ID:${sNo || 'UNSET'} | NAME:${sName} | SCORE:${score100}/100 (RAW:${rawPctInt}%) | BADGES:${unlockedCount}/${badges.length}${ytScan} | ${stampDate}`;

    const CHAPTER_NEXT = {
      'py01_intro.html': { href: 'py02_basics.html', label: '前往 Ch 02：基本元素與檔案讀寫 →' },
      'py02_basics.html': { href: 'py03_control_flow.html', label: '前往 Ch 03：流程控制與底層慣用法 →' },
      'py03_control_flow.html': { href: 'py04_containers.html', label: '前往 Ch 04：資料容器（List / Tuple / Dict / Set）→' },
      'py04_containers.html': { href: 'py05_functions_modules.html', label: '前往 Ch 05：函式與模組化設計 →' },
      'py05_functions_modules.html': { href: 'py06_problem_solving.html', label: '前往 Ch 06：綜合實戰解題 →' },
      'py06_problem_solving.html': { href: 'py07_system_decomposition.html', label: '前往 Ch 07：大型系統多層功能分解 →' },
      'py07_system_decomposition.html': { href: 'py08_oop_basics.html', label: '前往 Ch 08：物件導向設計（OOP）→' },
      'py08_oop_basics.html': { href: 'py09_oop_cafe_redesign.html', label: '前往 Ch 09：用 OOP 重構咖啡廳系統 →' },
      'py09_oop_cafe_redesign.html': { href: 'py10_data_api.html', label: '前往 Ch 10：資料持久化與網路 API 串接 →' },
      'py10_data_api.html': { href: 'py11_data_science.html', label: '前往 Ch 11：科學運算與資料視覺化 →' },
      'py11_data_science.html': { href: 'py12_ai_app.html', label: '前往 Ch 12：AI 應用開發實戰 →' }
    };
    const nextInfo = CHAPTER_NEXT[curFileForStats];

    badgeSlideBody.innerHTML = `
      <div class="badge-split-layout">
        <div class="badge-left-panel">
          <span class="cert-stamp">${perfect ? '🏆 CHAPTER MASTER 100!' : (completed ? 'CERTIFIED! 🎓' : 'IN PROGRESS 📖')}</span>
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
        dwellState = { sec: {}, fastSkips: [] };
        try { localStorage.removeItem(DWELL_KEY); } catch (_) {}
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
          <div class="yt-prog-note" id="ytProgNote">系統以每 2 秒為單位記錄實際看過的區段（直接拉動進度條不會計分），看滿 80% 計入 🎬 影音專注學者徽章！</div>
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
        ? `✅ 已看 ${pct}% ${secInfo} · 已達標（計入 🎬 影音專注學者徽章）`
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
        progStatus.textContent = done ? '✅ 已達標！計入 🎬 影音專注學者徽章' : `尚未達標（目標 ${goal}%）`;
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
        statusEl.textContent = done ? '✅ 已達標！計入 🎬 影音專注學者徽章' : `尚未達標（目標 ${goal}% 計入 🎬 影音專注學者徽章）`;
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

  // 2.65 Tabbed Quiz Pack Transformer (turns 4-in-1 quiz-pack slides into clean Tabs)
  function initQuizPackTabs() {
    document.querySelectorAll('section.slide[data-quiz-pack]').forEach(slide => {
      const body = slide.querySelector('.slide-body');
      if (!body || body.dataset.qpTabbed === '1') return;
      const grid = body.firstElementChild;
      if (!grid) return;
      const panels = Array.from(grid.children).filter(el => el.querySelector('.quiz-box'));
      if (panels.length < 2) return;
      body.dataset.qpTabbed = '1';

      const tabBar = document.createElement('div');
      tabBar.className = 'qp-tab-bar';
      const stageWrap = document.createElement('div');
      stageWrap.className = 'qp-stage';
      const navRow = document.createElement('div');
      navRow.className = 'qp-nav-row';
      const prevQ = document.createElement('button');
      prevQ.type = 'button';
      prevQ.className = 'tb-btn';
      prevQ.textContent = '← 上一題';
      const nextQ = document.createElement('button');
      nextQ.type = 'button';
      nextQ.className = 'tb-btn primary';
      nextQ.textContent = '下一題 →';
      navRow.appendChild(prevQ);
      navRow.appendChild(nextQ);

      let activeQ = 0;
      const tabBtns = [];

      function showQ(idx, fromUser) {
        activeQ = Math.max(0, Math.min(panels.length - 1, idx));
        panels.forEach((p, i) => p.classList.toggle('active', i === activeQ));
        tabBtns.forEach((b, i) => b.classList.toggle('active', i === activeQ));
        prevQ.disabled = activeQ === 0;
        nextQ.disabled = activeQ === panels.length - 1;
        if (fromUser) hideQuizToast();
      }

      panels.forEach((p, i) => {
        p.classList.add('qp-panel-item');
        stageWrap.appendChild(p);
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'qp-tab-btn';
        btn.textContent = `第 ${i + 1} 題`;
        btn.dataset.qidx = String(i);
        btn.addEventListener('click', (e) => {
          e.stopPropagation();
          showQ(i, true);
        });
        tabBar.appendChild(btn);
        tabBtns.push(btn);

        const qbox = p.querySelector('.quiz-box');
        if (qbox && qbox.dataset.iid) {
          btn.dataset.quizIid = qbox.dataset.iid;
        }
      });

      prevQ.addEventListener('click', (e) => { e.stopPropagation(); showQ(activeQ - 1, true); });
      nextQ.addEventListener('click', (e) => { e.stopPropagation(); showQ(activeQ + 1, true); });

      grid.remove();
      body.insertBefore(tabBar, body.firstChild);
      body.appendChild(stageWrap);
      body.appendChild(navRow);
      showQ(0, false);
    });
  }
  initQuizPackTabs();

  function refreshQuizPackTabs() {
    document.querySelectorAll('.qp-tab-btn[data-quiz-iid]').forEach(btn => {
      const solved = completedInteractions.has(btn.dataset.quizIid);
      const idx = parseInt(btn.dataset.qidx || '0', 10) + 1;
      btn.classList.toggle('is-solved', solved);
      btn.textContent = solved ? `第 ${idx} 題 ✓` : `第 ${idx} 題`;
    });
  }
  refreshQuizPackTabs();

  // 2.66 Traditional PowerPoint-style Progressive Reveal (clean whitespace, Space / → advances)
  function getStepItems(slide) {
    if (!slide) return [];
    const mode = slide.getAttribute('data-step-reveal');
    if (mode === 'panels') return Array.from(slide.querySelectorAll('.manga-grid-2 > .panel'));
    if (mode === 'qa') return Array.from(slide.querySelectorAll('.qa-stack > .qa-card'));
    return [];
  }

  function initStepReveals() {
    slides.forEach(slide => {
      const items = getStepItems(slide);
      if (items.length > 1) {
        items.forEach((el, i) => {
          if (i === 0) el.classList.add('step-shown');
          else el.classList.add('step-hidden');
        });
      }
    });
  }
  initStepReveals();

  function advanceSlideOrStep() {
    const curSlide = slides[current];
    if (curSlide) {
      const mode = curSlide.getAttribute('data-step-reveal');
      if (mode === 'panels' || mode === 'qa') {
        const nextHidden = getStepItems(curSlide).find(el => el.classList.contains('step-hidden'));
        if (nextHidden) {
          nextHidden.classList.remove('step-hidden');
          nextHidden.classList.add('step-shown');
          return;
        }
      } else if (mode === 'pills') {
        const nextPill = Array.from(curSlide.querySelectorAll('.reveal-pill')).find(p => !p.classList.contains('revealed'));
        if (nextPill) {
          nextPill.textContent = nextPill.getAttribute('data-answer') || nextPill.textContent;
          nextPill.classList.add('revealed');
          recordInteraction(nextPill.dataset.iid);
          return;
        }
      }
    }
    goTo(current + 1);
  }

  // 3. Global click bindings
  document.addEventListener('click', (e) => {
    const ytBtn = e.target.closest('.yt-video-trigger[data-yt-id]');
    if (ytBtn) {
      e.stopPropagation();
      openYtModal(ytBtn);
      return;
    }
    const speedBtn = e.target.closest('.voice-speed-btn');
    if (speedBtn) {
      e.stopPropagation();
      toggleVoiceSpeed();
      return;
    }
    const tsBtn = e.target.closest('.voice-transcript-btn[data-transcript-id]');
    if (tsBtn) {
      e.stopPropagation();
      const tid = tsBtn.getAttribute('data-transcript-id');
      if (tsSidebar.classList.contains('open') && activeTranscriptAudioId === tid) {
        closeTranscriptSidebar();
      } else {
        openTranscriptSidebar(tid);
      }
      return;
    }
    const vBtn = e.target.closest('.voice-btn[data-audio-id]');
    if (vBtn) {
      e.stopPropagation();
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
    const diagCtrl = e.target.closest('.diag-btn, .py-diag-zoom-btn');
    if (diagCtrl) {
      const host = diagCtrl.closest('.py-diag-host[data-iid]');
      if (host) {
        recordInteraction(host.dataset.iid);
      } else if (diagCtrl.closest('#diagZoomBody')) {
        const curDiag = slides[current] && slides[current].querySelector('.py-diag-host[data-iid]');
        if (curDiag) recordInteraction(curDiag.dataset.iid);
      }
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
      if (chosen === ans) {
        opt.classList.add('correct');
        recordInteraction(box.dataset.iid);
        refreshQuizPackTabs();
        showQuizToast('ok', '✅ <strong>答對了！</strong> ' + explain);
      } else {
        opt.classList.add('wrong');
        showQuizToast('no', '❌ <strong>答錯了，再仔細想想看！</strong> 請重新選擇其他選項。');
      }
    }
  });

  // 3.5 Non-Jumping Floating Quiz Toast
  const quizToast = document.createElement('div');
  quizToast.id = 'pyQuizToast';
  quizToast.className = 'py-quiz-toast';
  quizToast.setAttribute('role', 'status');
  quizToast.innerHTML = '<div id="pyQuizToastText"></div><button type="button" class="py-quiz-toast-close" aria-label="關閉">✕</button>';
  document.body.appendChild(quizToast);
  const quizToastText = quizToast.querySelector('#pyQuizToastText');
  quizToast.querySelector('.py-quiz-toast-close').addEventListener('click', () => hideQuizToast());

  function showQuizToast(kind, htmlMsg) {
    if (quizToastText) quizToastText.innerHTML = htmlMsg;
    quizToast.className = 'py-quiz-toast show ' + kind;
  }
  function hideQuizToast() {
    quizToast.classList.remove('show');
  }

  // 3.6 Learning Progress Info Modal (triggered by (i) on status pill)
  const infoModal = document.createElement('div');
  infoModal.className = 'py-modal-backdrop';
  infoModal.innerHTML = `
    <div class="py-modal-card" style="max-width:560px;" role="dialog" aria-modal="true" aria-label="學習紀錄與進度說明">
      <div class="py-modal-head">
        <h3>ℹ️ 學習進度與紀錄儲存說明</h3>
        <button type="button" class="py-modal-close" aria-label="關閉">✕</button>
      </div>
      <div class="py-modal-body">
        <div class="py-info-list">
          <div><strong>🚦 燈號意義（每頁即時更新）：</strong></div>
          <div>🟢 <strong>綠燈（已完成）</strong>：本頁所有互動（程式執行／單步追蹤／解析／測驗／語音／影片）皆已完成，純閱讀頁造訪後即變綠燈。</div>
          <div>🟡 <strong>黃燈（進行中）</strong>：本頁已完成部分互動，仍有互動項目可體驗。</div>
          <div>🔴 <strong>紅燈（待互動）</strong>：本頁尚有未體驗的互動元件，點底部圓點可隨時跳回補做。</div>
          <div>🏆 <strong>90% 滿分機制</strong>：不強迫 100% 全數點擊，本章整體互動完成率達 <strong>90%</strong> 以上，最後一頁總分即為 <strong>100 分</strong>！</div>
          <div>⌨️ <strong>快捷鍵提示</strong>：按 <code>P</code> 播放／暫停本頁語音（多段語音會依序自動接續播放）；按 <code>← / →</code> 翻頁；按 <code>D</code> 切換深淺色模式。</div>
          <div class="py-info-warn">
            💾 <strong>重要提醒：學習進度儲存在「您的瀏覽器」，不是伺服器！</strong><br>
            所有進度、徽章、學號與自訂頭像皆存放在目前電腦的瀏覽器本機（<code>localStorage</code>），無須登入也不會上傳個資。若更換電腦、更換瀏覽器、使用無痕視窗或清除瀏覽器資料，紀錄將不會自動保留；建議完成本章後，在最後一頁點擊 <strong>📥 下載證書 PNG</strong> 留存！
          </div>
        </div>
      </div>
    </div>
  `;
  document.body.appendChild(infoModal);
  infoModal.querySelector('.py-modal-close').addEventListener('click', () => infoModal.classList.remove('open'));
  infoModal.addEventListener('click', (e) => { if (e.target === infoModal) infoModal.classList.remove('open'); });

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
    sideNextBtn.title = '下一頁 / 顯示下一項 (→)';
    sideNextBtn.addEventListener('click', () => advanceSlideOrStep());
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
    pageStatusPill.title = '點擊查看學習進度與瀏覽器儲存說明';
    pageStatusPill.addEventListener('click', (e) => {
      e.stopPropagation();
      infoModal.classList.add('open');
    });
    topbarRight.insertBefore(pageStatusPill, counterEl || null);

    // Quick Handout & Code links for current chapter in topbar-left
    const topbarLeft = document.querySelector('.topbar-left');
    const chMatch = (location.pathname.split('/').pop() || '').match(/^(py\d+)_/i);
    if (topbarLeft && chMatch) {
      const cid = chMatch[1].toLowerCase();
      const titlePill = topbarLeft.querySelector('.deck-title-pill');
      const handoutLink = document.createElement('a');
      handoutLink.className = 'tb-btn';
      handoutLink.href = `../Handout/${cid}_handout.html`;
      handoutLink.target = '_blank';
      handoutLink.rel = 'noopener';
      handoutLink.textContent = '📄 講義';
      handoutLink.title = '開啟本章可列印閱讀版講義';
      const codeLink = document.createElement('a');
      codeLink.className = 'tb-btn';
      codeLink.href = `../Code/${cid}_examples.py`;
      codeLink.setAttribute('download', '');
      codeLink.textContent = '💻 程式碼';
      codeLink.title = '下載本章完整 Python 程式碼範例 (.py)';
      topbarLeft.insertBefore(handoutLink, titlePill || null);
      topbarLeft.insertBefore(codeLink, titlePill || null);
    }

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

    // Mount Firebase Cloud Sync button in topbar (loads shared ../../assets/firebase-sync.js lazily)
    const cloudMount = document.createElement('span');
    cloudMount.id = 'pyCloudMount';
    topbarRight.insertBefore(cloudMount, themeBtn);
    const mountCloudWidget = () => {
      if (window.OLearnCloud && window.OLearnCloud.mount) {
        window.OLearnCloud.mount(cloudMount, 'compact');
      }
    };
    if (window.OLearnCloud) {
      mountCloudWidget();
    } else if (!document.querySelector('script[data-olearn-cloud]')) {
      const sc = document.createElement('script');
      sc.src = '../../assets/firebase-sync.js';
      sc.setAttribute('data-olearn-cloud', '1');
      sc.onload = mountCloudWidget;
      document.body.appendChild(sc);
    }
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

  // Chapter navigation (Ch 01 <-> Ch 12)
  const CHAPTERS = [
    { file: 'py01_intro.html', label: 'Ch 01：導論、AI 時代與開發環境' },
    { file: 'py02_basics.html', label: 'Ch 02：基本元素、型態、字串與檔案讀寫' },
    { file: 'py03_control_flow.html', label: 'Ch 03：流程控制與 Pythonic 底層慣用法' },
    { file: 'py04_containers.html', label: 'Ch 04：資料容器（List / Tuple / Dict / Set）' },
    { file: 'py05_functions_modules.html', label: 'Ch 05：函式與模組化設計' },
    { file: 'py06_problem_solving.html', label: 'Ch 06：綜合實戰 — 拆解並解決複雜問題' },
    { file: 'py07_system_decomposition.html', label: 'Ch 07：大型系統拆解 — 咖啡廳點餐、庫存與會員系統' },
    { file: 'py08_oop_basics.html', label: 'Ch 08：物件導向設計（OOP）' },
    { file: 'py09_oop_cafe_redesign.html', label: 'Ch 09：OOP 系統重構 — 重解 Ch 07 咖啡廳系統' },
    { file: 'py10_data_api.html', label: 'Ch 10：資料持久化（JSON/CSV）與網路 API 串接' },
    { file: 'py11_data_science.html', label: 'Ch 11：科學運算與資料視覺化（NumPy / Pandas / Matplotlib）' },
    { file: 'py12_ai_app.html', label: 'Ch 12：AI 應用開發實戰（Gemini SDK / 驗證防線 / Mock 測試）' }
  ];
  const curFile = (location.pathname.split('/').pop() || '').trim();
  const chIdx = CHAPTERS.findIndex(c => c.file === curFile);
  if (prevBtn && nextBtn && chIdx !== -1) {
    const prevCh = document.createElement('a');
    prevCh.className = 'tb-btn ch-btn' + (chIdx === 0 ? ' disabled' : '');
    prevCh.textContent = '« 上一章';
    prevCh.href = chIdx > 0 ? CHAPTERS[chIdx - 1].file : '#';
    prevCh.title = chIdx > 0 ? ('前往 ' + CHAPTERS[chIdx - 1].label) : '已經是第一章';
    prevBtn.parentNode.replaceChild(prevCh, prevBtn);

    const nextCh = document.createElement('a');
    nextCh.className = 'tb-btn ch-btn' + (chIdx === CHAPTERS.length - 1 ? ' disabled' : '');
    nextCh.textContent = '下一章 »';
    nextCh.href = chIdx < CHAPTERS.length - 1 ? CHAPTERS[chIdx + 1].file : '#';
    nextCh.title = chIdx < CHAPTERS.length - 1 ? ('前往 ' + CHAPTERS[chIdx + 1].label) : '已經是最後一章';
    nextBtn.parentNode.replaceChild(nextCh, nextBtn);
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

  function autoCompactBubblesOnSlide(slide) {
    if (!slide) return;
    const panel = slide.querySelector('.manga-split > .panel');
    if (!panel) return;
    const bubble = panel.querySelector('.comic-bubble');
    const avatar = panel.querySelector('.cast-avatar');
    if (!bubble || bubble.dataset.userToggled === '1') return;

    // Reset first to measure true natural height with avatar & bubble visible
    if (avatar) avatar.classList.remove('is-hidden-tight');
    bubble.classList.remove('is-collapsed');
    let toggleBtn = panel.querySelector('.bubble-toggle-btn');
    if (toggleBtn) toggleBtn.style.display = 'none';

    // Step 1: Only if the slide actually overflows, hide the left panel avatar first
    if (slide.scrollHeight > slide.clientHeight + 8 && avatar) {
      avatar.classList.add('is-hidden-tight');
    }

    // Step 2: Only if it STILL overflows after hiding avatar, collapse the bubble into a click pill
    if (slide.scrollHeight > slide.clientHeight + 8) {
      const roleEl = bubble.querySelector('.cast-name[data-role]');
      const role = roleEl ? roleEl.getAttribute('data-role') : 'prof';
      const who = role === 'ta' ? '助教' : '老師';
      if (!toggleBtn) {
        toggleBtn = document.createElement('button');
        toggleBtn.type = 'button';
        toggleBtn.className = 'bubble-toggle-btn' + (role === 'ta' ? ' is-ta' : '');
        toggleBtn.addEventListener('click', (e) => {
          e.stopPropagation();
          bubble.dataset.userToggled = '1';
          const collapsed = bubble.classList.toggle('is-collapsed');
          toggleBtn.textContent = collapsed ? `💬 點擊看${who}說明 ▾` : `💬 收起${who}說明 ▴`;
        });
        bubble.parentNode.insertBefore(toggleBtn, bubble);
      }
      bubble.classList.add('is-collapsed');
      toggleBtn.textContent = `💬 點擊看${who}說明 ▾`;
      toggleBtn.style.display = 'inline-flex';
    }
  }

  function goTo(idx) {
    if (idx < 0) idx = 0;
    if (idx >= slides.length) idx = slides.length - 1;
    if (activeTrackedSlide >= 0 && activeTrackedSlide !== idx) {
      flushSlideDwell(true);
    }
    stopVoice();
    hideQuizToast();
    closeFloatDock();
    pauseAllInlineYt();
    modal.classList.remove('open');
    infoModal.classList.remove('open');
    slides.forEach((s, i) => s.classList.toggle('active', i === idx));
    current = idx;
    requestAnimationFrame(() => autoCompactBubblesOnSlide(slides[current]));
    mountInlineYtOnSlide(slides[current]);
    if (counterEl) counterEl.textContent = (current + 1) + ' / ' + slides.length;
    if (progressFill) progressFill.style.width = (((current + 1) / slides.length) * 100) + '%';
    if (prevBtn) prevBtn.disabled = current === 0;
    if (nextBtn) nextBtn.disabled = current === slides.length - 1;
    if (sidePrevBtn) sidePrevBtn.disabled = current === 0;
    if (sideNextBtn) sideNextBtn.disabled = current === slides.length - 1;
    if (jumpMenu) jumpMenu.querySelectorAll('.jump-item').forEach((it, i) => it.classList.toggle('current', i === current));
    startSlideDwell(current);
    refreshPageStatusIndicators();
    if (tsSidebar.classList.contains('open')) {
      syncTranscriptLayout();
      const nextTsBtn = slides[current] && slides[current].querySelector('.voice-transcript-btn[data-transcript-id]');
      const nextTid = nextTsBtn ? nextTsBtn.getAttribute('data-transcript-id') : '';
      renderTranscriptSidebar(nextTid);
      document.querySelectorAll('.voice-transcript-btn').forEach(b => b.classList.toggle('active', !!nextTid && b.getAttribute('data-transcript-id') === nextTid));
    }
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
      if (tsSidebar.classList.contains('open')) closeTranscriptSidebar();
      else if (infoModal.classList.contains('open')) infoModal.classList.remove('open');
      else if (ytModal.classList.contains('open')) closeYtModal();
      else if (modal.classList.contains('open')) modal.classList.remove('open');
      else if (floatDock && floatDock.classList.contains('open')) closeFloatDock();
      else window.location.href = '../index.html';
      return;
    }
    if (modal.classList.contains('open') || ytModal.classList.contains('open') || infoModal.classList.contains('open')) return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') { e.preventDefault(); advanceSlideOrStep(); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); goTo(current - 1); }
    else if (e.key === 'd' || e.key === 'D') { if (themeBtn) themeBtn.click(); }
    else if (e.key === 'p' || e.key === 'P') {
      e.preventDefault();
      const curSlide = slides[current];
      if (!curSlide) return;
      if (activeVoiceBtn && curSlide.contains(activeVoiceBtn)) {
        toggleVoice(activeVoiceBtn, autoQueueVoice);
      } else {
        const curVoices = Array.from(curSlide.querySelectorAll('.voice-btn[data-audio-id]:not(:disabled)'));
        if (curVoices.length > 0) toggleVoice(curVoices[0], true);
      }
    }
  });

  const hashNum = parseInt((location.hash || '').replace('#', ''), 10);
  goTo(!isNaN(hashNum) && hashNum >= 1 && hashNum <= slides.length ? hashNum - 1 : 0);
})();
