/* nLearn Shared Category Hover-Dropdown Navigation */
(function () {
  if (window.NLearnNav) return;

  const CATEGORIES = [
    {
      id: 'cs',
      label: '💻 電腦類',
      courses: [
        {
          id: 'infosec',
          emoji: '🛡️',
          title: '資訊安全',
          sub: '5 單元 · 114 頁互動簡報 · STRIDE / OWASP / AI 資安',
          path: 'InfoSec/index.html',
          accent: '#0f766e'
        },
        {
          id: 'quantum',
          emoji: '⚛️',
          title: '量子電腦',
          sub: '5 單元 · 110 頁互動簡報 · Qubit / 演算法 / PQC',
          path: 'Quantum/index.html',
          accent: '#0284c7'
        },
        {
          id: 'promptcraft',
          emoji: '✨',
          title: 'AI 風格與提示詞圖鑑',
          sub: '網頁圖鑑 · 繪圖 / 網頁 UI / 簡報 / 語音 / 運鏡範例',
          path: 'PromptCraft/index.html',
          accent: '#6d28d9'
        }
      ]
    },
    {
      id: 'lang',
      label: '🌍 語文類',
      courses: [
        {
          id: 'japanese',
          emoji: '🇯🇵',
          title: '輕鬆學日語（初級會話）',
          sub: '5 單元 · 100+ 頁有聲互動 · 五十音友善',
          path: 'Japanese/index.html',
          accent: '#e11d48'
        },
        {
          id: 'korean',
          emoji: '🇰🇷',
          title: '輕鬆學韓語（零基礎）',
          sub: '5 單元 · 100 頁有聲互動 · 積木拼字入門',
          path: 'Korean/index.html',
          accent: '#2563eb'
        },
        {
          id: 'czech',
          emoji: '🇨🇿',
          title: '輕鬆學捷克語（零基礎＋圖卡）',
          sub: '5 單元入門簡報 ＋ 9 單元有聲寫真圖卡',
          path: 'Czech/index.html',
          accent: '#11457e'
        },
        {
          id: 'taiwanese',
          emoji: '🗣️',
          title: '台語學中文（大字有聲圖卡）',
          sub: '平板友善 · 大照片＋中文造句＋台語真人對照',
          path: 'Taiwanese/index.html',
          accent: '#c2410c'
        }
      ]
    }
  ];

  function injectStyles() {
    if (document.getElementById('nlh-site-nav-style')) return;
    const style = document.createElement('style');
    style.id = 'nlh-site-nav-style';
    style.textContent = `
      .nav-dropdown-wrap {
        position: relative;
        display: inline-block;
      }
      .nav-drop-btn {
        display: inline-flex;
        align-items: center;
        gap: 0.35rem;
        padding: 0.4rem 0.85rem;
        border-radius: 10px;
        font-family: inherit;
        font-size: 0.86rem;
        font-weight: 800;
        color: #1e293b;
        background: #ffffff;
        border: 2px solid #1e293b;
        box-shadow: 2px 2px 0 #1e293b;
        cursor: pointer;
        transition: transform 0.12s ease, background 0.12s ease;
      }
      .nav-drop-btn .nav-caret {
        font-size: 0.72rem;
        transition: transform 0.16s ease;
        display: inline-block;
      }
      .nav-dropdown-wrap:hover .nav-drop-btn,
      .nav-dropdown-wrap.open .nav-drop-btn,
      .nav-dropdown-wrap:focus-within .nav-drop-btn {
        transform: translate(-1px, -1px);
        background: #fef9c3;
      }
      .nav-dropdown-wrap:hover .nav-caret,
      .nav-dropdown-wrap.open .nav-caret,
      .nav-dropdown-wrap:focus-within .nav-caret {
        transform: rotate(180deg);
      }
      .nav-drop-btn.has-current {
        background: #eef2ff;
      }
      .nav-drop-menu {
        position: absolute;
        top: calc(100% + 8px);
        right: 0;
        min-width: 288px;
        background: #fffdf7;
        border: 2.5px solid #1e293b;
        border-radius: 14px;
        box-shadow: 5px 5px 0 #1e293b;
        padding: 0.5rem;
        z-index: 300;
        opacity: 0;
        visibility: hidden;
        transform: translateY(-6px);
        pointer-events: none;
        transition: opacity 0.16s ease, transform 0.16s ease, visibility 0.16s ease;
      }
      /* Invisible hover bridge so moving mouse to dropdown stays open */
      .nav-drop-menu::before {
        content: "";
        position: absolute;
        top: -12px;
        left: 0;
        right: 0;
        height: 12px;
      }
      .nav-dropdown-wrap:hover .nav-drop-menu,
      .nav-dropdown-wrap.open .nav-drop-menu,
      .nav-dropdown-wrap:focus-within .nav-drop-menu {
        opacity: 1;
        visibility: visible;
        transform: translateY(0);
        pointer-events: auto;
      }
      .nav-drop-header {
        font-size: 0.74rem;
        font-weight: 800;
        color: #64748b;
        padding: 0.25rem 0.55rem 0.4rem;
        border-bottom: 1.5px dashed #cbd5e1;
        margin-bottom: 0.35rem;
      }
      .nav-drop-item {
        display: flex;
        align-items: flex-start;
        gap: 0.6rem;
        padding: 0.55rem 0.65rem;
        border-radius: 10px;
        text-decoration: none;
        color: #1e293b;
        border: 1.5px solid transparent;
        transition: background 0.12s ease, border-color 0.12s ease, transform 0.12s ease;
      }
      .nav-drop-item:hover {
        background: #fef9c3;
        border-color: #1e293b;
        transform: translateX(2px);
      }
      .nav-drop-item.current {
        background: #f1f5f9;
        border-color: #94a3b8;
      }
      .nav-drop-emoji {
        font-size: 1.3rem;
        line-height: 1.2;
        flex-shrink: 0;
      }
      .nav-drop-info {
        min-width: 0;
        flex: 1;
      }
      .nav-drop-title {
        font-size: 0.88rem;
        font-weight: 800;
        color: #1e293b;
        display: flex;
        align-items: center;
        gap: 0.4rem;
        flex-wrap: wrap;
      }
      .nav-drop-badge {
        font-size: 0.68rem;
        font-weight: 800;
        padding: 0.05rem 0.42rem;
        border-radius: 999px;
        background: #fde047;
        color: #1e293b;
        border: 1.5px solid #1e293b;
      }
      .nav-drop-sub {
        font-size: 0.74rem;
        font-weight: 600;
        color: #64748b;
        margin-top: 0.12rem;
        line-height: 1.35;
      }
      @media (max-width: 640px) {
        .nav-drop-menu {
          left: 0;
          right: auto;
          min-width: 260px;
        }
      }
    `;
    document.head.appendChild(style);
  }

  function renderNav(container, opts) {
    injectStyles();
    const base = opts.base || './';
    const current = opts.current || 'hub';
    const showCharBtn = opts.charLang || null;

    let html = '';

    if (current !== 'hub') {
      html += `<a class="nav-btn" href="${base}index.html">🏠 學習中心</a>`;
    }

    CATEGORIES.forEach((cat) => {
      const hasCurrent = cat.courses.some((c) => c.id === current);
      html += `
        <div class="nav-dropdown-wrap">
          <button type="button" class="nav-drop-btn${hasCurrent ? ' has-current' : ''}" aria-haspopup="true" aria-expanded="false">
            <span>${cat.label}</span>
            <span class="nav-caret" aria-hidden="true">▾</span>
          </button>
          <div class="nav-drop-menu" role="menu">
            <div class="nav-drop-header">${cat.label}課程快速切換</div>
            ${cat.courses.map((c) => {
              const isCur = c.id === current;
              return `
                <a class="nav-drop-item${isCur ? ' current' : ''}" href="${base}${c.path}" role="menuitem">
                  <span class="nav-drop-emoji">${c.emoji}</span>
                  <span class="nav-drop-info">
                    <span class="nav-drop-title">
                      <span>${c.title}</span>
                      ${isCur ? '<span class="nav-drop-badge">目前</span>' : ''}
                    </span>
                    <span class="nav-drop-sub">${c.sub}</span>
                  </span>
                </a>
              `;
            }).join('')}
          </div>
        </div>
      `;
    });

    html += `<button type="button" class="nav-btn" data-open-st="review" style="cursor:pointer;font-family:inherit;">🔖 書籤＆測驗 <span class="st-nav-badge zero" data-st-badge>0</span></button>`;

    if (showCharBtn) {
      html += `<button type="button" class="nav-btn" data-open-cc="${showCharBtn}" style="cursor:pointer;font-family:inherit;">🎨 角色設定</button>`;
    }

    container.innerHTML = html;

    // Touch/click toggle support alongside CSS hover
    const wraps = container.querySelectorAll('.nav-dropdown-wrap');
    wraps.forEach((wrap) => {
      const btn = wrap.querySelector('.nav-drop-btn');
      btn.addEventListener('click', (e) => {
        e.stopPropagation();
        const willOpen = !wrap.classList.contains('open');
        wraps.forEach((w) => {
          w.classList.remove('open');
          w.querySelector('.nav-drop-btn').setAttribute('aria-expanded', 'false');
        });
        if (willOpen) {
          wrap.classList.add('open');
          btn.setAttribute('aria-expanded', 'true');
        }
      });
    });

    document.addEventListener('click', () => {
      wraps.forEach((w) => {
        w.classList.remove('open');
        w.querySelector('.nav-drop-btn').setAttribute('aria-expanded', 'false');
      });
    });
  }

  window.NLearnNav = {
    mount(selector, opts) {
      const el = typeof selector === 'string' ? document.querySelector(selector) : selector;
      if (!el) return;
      renderNav(el, opts || {});
    }
  };
})();
