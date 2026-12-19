/* PromptCraft Interactive Handbook Runtime */
(function () {
  // 1. Mobile sidebar toggle
  const sidebar = document.getElementById('pcSidebar');
  const menuBtn = document.getElementById('pcMenuBtn');
  if (menuBtn && sidebar) {
    menuBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      sidebar.classList.toggle('open');
    });
    document.addEventListener('click', (e) => {
      if (sidebar.classList.contains('open') && !sidebar.contains(e.target) && e.target !== menuBtn) {
        sidebar.classList.remove('open');
      }
    });
    sidebar.querySelectorAll('.pc-nav-link').forEach((link) => {
      link.addEventListener('click', () => sidebar.classList.remove('open'));
    });
  }

  // 2. Scroll-spy active link in left index
  const navLinks = Array.from(document.querySelectorAll('.pc-nav-link[href^="#"]'));
  const sections = navLinks.map((a) => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  if ('IntersectionObserver' in window && sections.length) {
    const obs = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          const id = '#' + entry.target.id;
          navLinks.forEach((a) => a.classList.toggle('active', a.getAttribute('href') === id));
        }
      });
    }, { rootMargin: '-18% 0px -68% 0px', threshold: 0.01 });
    sections.forEach((s) => obs.observe(s));
  }

  // 3. Instant keyword search across all cards
  const searchInput = document.getElementById('pcSearch');
  const allCards = Array.from(document.querySelectorAll('.pc-card'));
  if (searchInput) {
    searchInput.addEventListener('input', () => {
      const q = searchInput.value.trim().toLowerCase();
      allCards.forEach((card) => {
        const hay = (card.textContent + ' ' + (card.getAttribute('data-tags') || '')).toLowerCase();
        card.classList.toggle('is-hidden', !!q && !hay.includes(q));
      });
    });
  }

  // 4. One-click copy prompt buttons
  document.addEventListener('click', (e) => {
    const btn = e.target.closest('.pc-copy-btn');
    if (!btn) return;
    const box = btn.closest('.pc-prompt-box');
    const txtEl = box && box.querySelector('.pc-prompt-text');
    if (!txtEl) return;
    const text = txtEl.textContent.trim();
    const finish = () => {
      const orig = btn.textContent;
      btn.textContent = '✅ 已複製';
      btn.classList.add('copied');
      setTimeout(() => {
        btn.textContent = orig;
        btn.classList.remove('copied');
      }, 1500);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(finish).catch(() => {});
    } else {
      const ta = document.createElement('textarea');
      ta.value = text;
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand('copy'); } catch (_) {}
      ta.remove();
      finish();
    }
  });

  // 5. Web Speech Voice Preview buttons (Chapter 5)
  document.addEventListener('click', (e) => {
    const vBtn = e.target.closest('.pc-voice-btn');
    if (!vBtn || !('speechSynthesis' in window)) return;
    const text = vBtn.getAttribute('data-speak') || '';
    const rate = parseFloat(vBtn.getAttribute('data-rate') || '1.0');
    const pitch = parseFloat(vBtn.getAttribute('data-pitch') || '1.0');
    window.speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(text);
    u.lang = 'zh-TW';
    u.rate = rate;
    u.pitch = pitch;
    window.speechSynthesis.speak(u);
  });

  // 6. Interactive Prompt Builder
  const bMode = document.getElementById('bMode');
  const bTopic = document.getElementById('bTopic');
  const bStyle = document.getElementById('bStyle');
  const bMood = document.getElementById('bMood');
  const bOut = document.getElementById('bOutput');

  function updateBuilder() {
    if (!bMode || !bTopic || !bStyle || !bMood || !bOut) return;
    const mode = bMode.value;
    const topic = (bTopic.value || '台灣九份老街下午茶').trim();
    const style = bStyle.value;
    const mood = bMood.value;

    let prompt = '';
    if (mode === 'image') {
      prompt = `請繪製一張「${topic}」的視覺作品。\n風格設定：${style}。\n光影與色調：${mood}。\n構圖要求：4:3 橫式比例、視覺焦點清晰、留白自然、無多餘亂碼文字與浮水印。`;
    } else if (mode === 'web') {
      prompt = `請設計一個主題為「${topic}」的響應式網頁介面（HTML + CSS）。\n設計流派：${style}。\n配色與氛圍：${mood}。\n排版要求：清楚的視覺層級、卡片間距舒適、支援桌機與手機瀏覽、互動按鈕具備 hover 回饋。`;
    } else if (mode === 'slide') {
      prompt = `請為「${topic}」規劃一頁簡報版面設計與配圖建議。\n簡報風格：${style}。\n色調與質感：${mood}。\n版面規範：每頁不超過 3 個重點、保留 35% 以上留白、標題大字清楚易讀、數據或步驟以視覺圖表呈現。`;
    } else if (mode === 'voice') {
      prompt = `請以「${style}」的口吻，為「${topic}」撰寫並朗讀一段 45 秒自然口語講稿。\n語氣與節奏：${mood}。\n規則：禁止照唸條列符號，用生活化比喻開場，關鍵字放慢並留 0.5 秒自然停頓。`;
    } else {
      prompt = `請生成一段 6 秒電影感短片，主題為「${topic}」。\n鏡頭與視覺風格：${style}。\n光影色調：${mood}。\n動作與節奏：主體動作流暢自然、運鏡平穩不晃動、淺景深突顯主角、高畫質電影質感。`;
    }
    bOut.textContent = prompt;
  }

  [bMode, bTopic, bStyle, bMood].forEach((el) => {
    if (el) el.addEventListener('input', updateBuilder);
    if (el) el.addEventListener('change', updateBuilder);
  });
  updateBuilder();
})();
