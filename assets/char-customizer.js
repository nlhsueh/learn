/* nLearn Character Avatar & Name Customizer (localStorage persisted) */
(function () {
  if (window.NLearnCustomizer) return;

  const STORAGE_KEY = 'nlh_char_prefs_v1';

  // ===== SVG Avatar Library (100x100 viewBox inner markup) =====
  const AVATARS = {
    // --- 5 Cute Cats (Japanese Teacher) ---
    'cat-calico': {
      label: '麻糬三花貓',
      svg: `
        <circle cx="50" cy="52" r="44" fill="#fef3c7" stroke="#1e293b" stroke-width="3"/>
        <polygon points="24,34 32,12 45,26" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
        <polygon points="76,34 68,12 55,26" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
        <polygon points="28,31 33,18 41,26" fill="#fda4af"/>
        <polygon points="72,31 67,18 59,26" fill="#fda4af"/>
        <ellipse cx="50" cy="54" rx="31" ry="27" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M24 38 Q35 28 46 33 Q34 40 24 38 Z" fill="#f59e0b"/>
        <circle cx="38" cy="48" r="9" fill="none" stroke="#b45309" stroke-width="2.2"/>
        <circle cx="62" cy="48" r="9" fill="none" stroke="#b45309" stroke-width="2.2"/>
        <line x1="47" y1="48" x2="53" y2="48" stroke="#b45309" stroke-width="2.2"/>
        <circle cx="38" cy="48" r="4" fill="#1e293b"/>
        <path d="M57 48 Q62 43 67 48" stroke="#1e293b" stroke-width="3" fill="none" stroke-linecap="round"/>
        <ellipse cx="30" cy="56" rx="4.5" ry="2.5" fill="#fda4af"/>
        <ellipse cx="70" cy="56" rx="4.5" ry="2.5" fill="#fda4af"/>
        <polygon points="48,54 52,54 50,57" fill="#fb7185"/>
        <path d="M44 58 Q50 64 56 58" stroke="#1e293b" stroke-width="2.5" fill="none" stroke-linecap="round"/>
        <path d="M28 77 Q50 84 72 77" stroke="#e11d48" stroke-width="5" fill="none" stroke-linecap="round"/>
        <circle cx="50" cy="81" r="5" fill="#facc15" stroke="#1e293b" stroke-width="2"/>
      `
    },
    'cat-orange': {
      label: '胖橘虎斑貓',
      svg: `
        <circle cx="50" cy="52" r="44" fill="#ffedd5" stroke="#1e293b" stroke-width="3"/>
        <polygon points="22,36 28,13 44,27" fill="#fb923c" stroke="#1e293b" stroke-width="2.5"/>
        <polygon points="78,36 72,13 56,27" fill="#fb923c" stroke="#1e293b" stroke-width="2.5"/>
        <polygon points="27,32 31,19 40,27" fill="#fed7aa"/>
        <polygon points="73,32 69,19 60,27" fill="#fed7aa"/>
        <ellipse cx="50" cy="55" rx="32" ry="27" fill="#fdba74" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M44 29 L46 37 M50 28 L50 38 M56 29 L54 37" stroke="#c2410c" stroke-width="2.8" stroke-linecap="round"/>
        <ellipse cx="50" cy="63" rx="17" ry="12" fill="#fff7ed"/>
        <circle cx="38" cy="50" r="4.2" fill="#1e293b"/><circle cx="39.4" cy="48.6" r="1.4" fill="#fff"/>
        <circle cx="62" cy="50" r="4.2" fill="#1e293b"/><circle cx="63.4" cy="48.6" r="1.4" fill="#fff"/>
        <ellipse cx="29" cy="58" rx="4.5" ry="2.4" fill="#fda4af"/>
        <ellipse cx="71" cy="58" rx="4.5" ry="2.4" fill="#fda4af"/>
        <polygon points="47.5,55 52.5,55 50,58.5" fill="#fb7185"/>
        <path d="M43 60 Q46.5 64 50 60 Q53.5 64 57 60" stroke="#1e293b" stroke-width="2.3" fill="none" stroke-linecap="round"/>
        <path d="M27 77 Q50 85 73 77" stroke="#16a34a" stroke-width="6" fill="none" stroke-linecap="round"/>
        <ellipse cx="50" cy="82" rx="6" ry="3.5" fill="#38bdf8" stroke="#1e293b" stroke-width="1.8"/>
      `
    },
    'cat-black': {
      label: '星夜小黑貓',
      svg: `
        <circle cx="50" cy="52" r="44" fill="#ede9fe" stroke="#1e293b" stroke-width="3"/>
        <polygon points="23,35 30,11 45,26" fill="#334155" stroke="#1e293b" stroke-width="2.5"/>
        <polygon points="77,35 70,11 55,26" fill="#334155" stroke="#1e293b" stroke-width="2.5"/>
        <polygon points="27,31 32,18 41,26" fill="#a78bfa"/>
        <polygon points="73,31 68,18 59,26" fill="#a78bfa"/>
        <ellipse cx="50" cy="54" rx="30" ry="27" fill="#334155" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="38" cy="49" r="6" fill="#fde047" stroke="#1e293b" stroke-width="1.8"/>
        <circle cx="62" cy="49" r="6" fill="#fde047" stroke="#1e293b" stroke-width="1.8"/>
        <ellipse cx="38" cy="49" rx="2.4" ry="4.4" fill="#1e293b"/>
        <ellipse cx="62" cy="49" rx="2.4" ry="4.4" fill="#1e293b"/>
        <circle cx="39.5" cy="47" r="1.3" fill="#fff"/><circle cx="63.5" cy="47" r="1.3" fill="#fff"/>
        <ellipse cx="29" cy="57" rx="4" ry="2.2" fill="#f472b6" opacity="0.7"/>
        <ellipse cx="71" cy="57" rx="4" ry="2.2" fill="#f472b6" opacity="0.7"/>
        <polygon points="48,55 52,55 50,58" fill="#f472b6"/>
        <path d="M44 60 Q50 65 56 60" stroke="#f8fafc" stroke-width="2.2" fill="none" stroke-linecap="round"/>
        <polygon points="50,24 52,29 57,29 53,32 54.5,37 50,34 45.5,37 47,32 43,29 48,29" fill="#fde047" stroke="#1e293b" stroke-width="1.4"/>
        <polygon points="38,81 50,76 38,72" fill="#a855f7" stroke="#1e293b" stroke-width="1.8"/>
        <polygon points="62,81 50,76 62,72" fill="#a855f7" stroke="#1e293b" stroke-width="1.8"/>
        <circle cx="50" cy="76.5" r="3.2" fill="#fde047" stroke="#1e293b" stroke-width="1.6"/>
      `
    },
    'cat-sakura': {
      label: '櫻花白貓',
      svg: `
        <circle cx="50" cy="52" r="44" fill="#ffe4e6" stroke="#1e293b" stroke-width="3"/>
        <polygon points="24,35 31,12 45,26" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
        <polygon points="76,35 69,12 55,26" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
        <polygon points="28,31 33,18 41,26" fill="#fbcfe8"/>
        <polygon points="72,31 67,18 59,26" fill="#fbcfe8"/>
        <ellipse cx="50" cy="55" rx="31" ry="26" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M33 50 Q38 44 43 50" stroke="#1e293b" stroke-width="2.8" fill="none" stroke-linecap="round"/>
        <path d="M57 50 Q62 44 67 50" stroke="#1e293b" stroke-width="2.8" fill="none" stroke-linecap="round"/>
        <ellipse cx="30" cy="57" rx="5" ry="2.8" fill="#fda4af"/>
        <ellipse cx="70" cy="57" rx="5" ry="2.8" fill="#fda4af"/>
        <polygon points="48,55 52,55 50,58" fill="#fb7185"/>
        <path d="M44 60 Q47 64 50 60 Q53 64 56 60" stroke="#1e293b" stroke-width="2.3" fill="none" stroke-linecap="round"/>
        <g transform="translate(69,28)">
          <circle cx="0" cy="-6" r="5" fill="#fb7185" stroke="#1e293b" stroke-width="1.4"/>
          <circle cx="6" cy="-1" r="5" fill="#fb7185" stroke="#1e293b" stroke-width="1.4"/>
          <circle cx="3.5" cy="5.5" r="5" fill="#fb7185" stroke="#1e293b" stroke-width="1.4"/>
          <circle cx="-3.5" cy="5.5" r="5" fill="#fb7185" stroke="#1e293b" stroke-width="1.4"/>
          <circle cx="-6" cy="-1" r="5" fill="#fb7185" stroke="#1e293b" stroke-width="1.4"/>
          <circle cx="0" cy="0" r="3.2" fill="#fde047"/>
        </g>
        <path d="M29 77 Q50 84 71 77" stroke="#f43f5e" stroke-width="5" fill="none" stroke-linecap="round"/>
        <circle cx="50" cy="80.5" r="4.2" fill="#fff" stroke="#1e293b" stroke-width="1.8"/>
      `
    },
    'cat-siamese': {
      label: '奶茶暹羅貓',
      svg: `
        <circle cx="50" cy="52" r="44" fill="#e0f2fe" stroke="#1e293b" stroke-width="3"/>
        <polygon points="24,35 31,12 45,26" fill="#78350f" stroke="#1e293b" stroke-width="2.5"/>
        <polygon points="76,35 69,12 55,26" fill="#78350f" stroke="#1e293b" stroke-width="2.5"/>
        <ellipse cx="50" cy="55" rx="30" ry="26" fill="#fef3c7" stroke="#1e293b" stroke-width="2.5"/>
        <ellipse cx="50" cy="55" rx="20" ry="15" fill="#92400e" opacity="0.88"/>
        <circle cx="39" cy="51" r="5" fill="#38bdf8" stroke="#1e293b" stroke-width="1.8"/>
        <circle cx="61" cy="51" r="5" fill="#38bdf8" stroke="#1e293b" stroke-width="1.8"/>
        <circle cx="39" cy="51" r="2.4" fill="#1e293b"/><circle cx="61" cy="51" r="2.4" fill="#1e293b"/>
        <circle cx="40.3" cy="49.6" r="1.2" fill="#fff"/><circle cx="62.3" cy="49.6" r="1.2" fill="#fff"/>
        <polygon points="48,57 52,57 50,60" fill="#1e293b"/>
        <path d="M45 62 Q50 66 55 62" stroke="#fef3c7" stroke-width="2.2" fill="none" stroke-linecap="round"/>
        <path d="M31 28 Q50 18 69 28 Q64 34 50 33 Q36 34 31 28 Z" fill="#0284c7" stroke="#1e293b" stroke-width="2"/>
        <circle cx="50" cy="21" r="3" fill="#0284c7" stroke="#1e293b" stroke-width="1.8"/>
        <path d="M30 78 Q50 84 70 78" stroke="#0284c7" stroke-width="5" fill="none" stroke-linecap="round"/>
      `
    },

    // --- 5 Cute Bears (Korean Teacher) ---
    'bear-brown': {
      label: '蜂蜜棕熊',
      svg: `
        <circle cx="50" cy="52" r="44" fill="#fef3c7" stroke="#1e293b" stroke-width="3"/>
        <circle cx="28" cy="27" r="12" fill="#92400e" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="72" cy="27" r="12" fill="#92400e" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="28" cy="27" r="6" fill="#fcd34d"/>
        <circle cx="72" cy="27" r="6" fill="#fcd34d"/>
        <ellipse cx="50" cy="54" rx="30" ry="27" fill="#b45309" stroke="#1e293b" stroke-width="2.5"/>
        <ellipse cx="50" cy="60" rx="14" ry="11" fill="#fef3c7"/>
        <circle cx="38" cy="48" r="8.5" fill="none" stroke="#1e293b" stroke-width="2.2"/>
        <circle cx="62" cy="48" r="8.5" fill="none" stroke="#1e293b" stroke-width="2.2"/>
        <line x1="46.5" y1="48" x2="53.5" y2="48" stroke="#1e293b" stroke-width="2.2"/>
        <circle cx="38" cy="48" r="3.8" fill="#1e293b"/>
        <path d="M57 48 Q62 43 67 48" stroke="#1e293b" stroke-width="2.8" fill="none" stroke-linecap="round"/>
        <ellipse cx="50" cy="56" rx="4.5" ry="3.2" fill="#1e293b"/>
        <path d="M44 63 Q50 68 56 63" stroke="#1e293b" stroke-width="2.4" fill="none" stroke-linecap="round"/>
        <polygon points="36,82 50,77 36,72" fill="#e11d48" stroke="#1e293b" stroke-width="1.8"/>
        <polygon points="64,82 50,77 64,72" fill="#e11d48" stroke="#1e293b" stroke-width="1.8"/>
        <circle cx="50" cy="77" r="3.5" fill="#fde047" stroke="#1e293b" stroke-width="1.6"/>
      `
    },
    'bear-polar': {
      label: '棉花糖白熊',
      svg: `
        <circle cx="50" cy="52" r="44" fill="#e0f2fe" stroke="#1e293b" stroke-width="3"/>
        <circle cx="28" cy="28" r="11.5" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="72" cy="28" r="11.5" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="28" cy="28" r="5.5" fill="#bae6fd"/>
        <circle cx="72" cy="28" r="5.5" fill="#bae6fd"/>
        <ellipse cx="50" cy="54" rx="31" ry="27" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="38" cy="48" r="4" fill="#1e293b"/><circle cx="39.3" cy="46.6" r="1.3" fill="#fff"/>
        <circle cx="62" cy="48" r="4" fill="#1e293b"/><circle cx="63.3" cy="46.6" r="1.3" fill="#fff"/>
        <ellipse cx="29" cy="56" rx="4.8" ry="2.6" fill="#fda4af"/>
        <ellipse cx="71" cy="56" rx="4.8" ry="2.6" fill="#fda4af"/>
        <ellipse cx="50" cy="56" rx="5" ry="3.4" fill="#1e293b"/>
        <path d="M44 62 Q50 67 56 62" stroke="#1e293b" stroke-width="2.4" fill="none" stroke-linecap="round"/>
        <path d="M27 76 Q50 85 73 76" stroke="#2563eb" stroke-width="7" fill="none" stroke-linecap="round"/>
        <rect x="57" y="76" width="9" height="13" rx="3" fill="#3b82f6" stroke="#1e293b" stroke-width="2"/>
      `
    },
    'bear-panda': {
      label: '圓滾滾熊貓',
      svg: `
        <circle cx="50" cy="52" r="44" fill="#dcfce7" stroke="#1e293b" stroke-width="3"/>
        <circle cx="27" cy="27" r="12" fill="#1e293b" stroke="#1e293b" stroke-width="2"/>
        <circle cx="73" cy="27" r="12" fill="#1e293b" stroke="#1e293b" stroke-width="2"/>
        <ellipse cx="50" cy="55" rx="31" ry="27" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
        <ellipse cx="37" cy="49" rx="9" ry="7" transform="rotate(-18 37 49)" fill="#1e293b"/>
        <ellipse cx="63" cy="49" rx="9" ry="7" transform="rotate(18 63 49)" fill="#1e293b"/>
        <circle cx="38" cy="48" r="2.6" fill="#ffffff"/>
        <circle cx="62" cy="48" r="2.6" fill="#ffffff"/>
        <ellipse cx="29" cy="59" rx="4.2" ry="2.3" fill="#fda4af"/>
        <ellipse cx="71" cy="59" rx="4.2" ry="2.3" fill="#fda4af"/>
        <ellipse cx="50" cy="56" rx="4.5" ry="3" fill="#1e293b"/>
        <path d="M44 62 Q47 66 50 62 Q53 66 56 62" stroke="#1e293b" stroke-width="2.3" fill="none" stroke-linecap="round"/>
        <path d="M68 20 Q79 13 84 22 Q74 26 68 20 Z" fill="#22c55e" stroke="#1e293b" stroke-width="1.8"/>
        <path d="M30 78 Q50 85 70 78" stroke="#16a34a" stroke-width="5" fill="none" stroke-linecap="round"/>
      `
    },
    'bear-strawberry': {
      label: '草莓粉粉熊',
      svg: `
        <circle cx="50" cy="52" r="44" fill="#ffe4e6" stroke="#1e293b" stroke-width="3"/>
        <circle cx="28" cy="28" r="12" fill="#fb7185" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="72" cy="28" r="12" fill="#fb7185" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="28" cy="28" r="6" fill="#ffe4e6"/>
        <circle cx="72" cy="28" r="6" fill="#ffe4e6"/>
        <ellipse cx="50" cy="55" rx="30" ry="26" fill="#fda4af" stroke="#1e293b" stroke-width="2.5"/>
        <ellipse cx="50" cy="61" rx="14" ry="10.5" fill="#fff1f2"/>
        <circle cx="38" cy="49" r="3.9" fill="#1e293b"/><circle cx="39.2" cy="47.7" r="1.3" fill="#fff"/>
        <circle cx="62" cy="49" r="3.9" fill="#1e293b"/><circle cx="63.2" cy="47.7" r="1.3" fill="#fff"/>
        <ellipse cx="50" cy="57" rx="4.2" ry="3" fill="#be123c"/>
        <path d="M44 63 Q50 68 56 63" stroke="#1e293b" stroke-width="2.3" fill="none" stroke-linecap="round"/>
        <path d="M67 24 Q74 18 77 27 Q72 34 66 30 Q64 26 67 24 Z" fill="#e11d48" stroke="#1e293b" stroke-width="1.6"/>
        <path d="M68 23 L73 20 L74 24 Z" fill="#22c55e"/>
        <circle cx="40" cy="80" r="3.5" fill="#fff" stroke="#1e293b" stroke-width="1.6"/>
        <circle cx="50" cy="82" r="4" fill="#fde047" stroke="#1e293b" stroke-width="1.6"/>
        <circle cx="60" cy="80" r="3.5" fill="#fff" stroke="#1e293b" stroke-width="1.6"/>
      `
    },
    'bear-latte': {
      label: '奶茶泰迪熊',
      svg: `
        <circle cx="50" cy="52" r="44" fill="#f3e8ff" stroke="#1e293b" stroke-width="3"/>
        <circle cx="28" cy="30" r="11.5" fill="#d6a77a" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="72" cy="30" r="11.5" fill="#d6a77a" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="28" cy="30" r="5.5" fill="#fef3c7"/>
        <circle cx="72" cy="30" r="5.5" fill="#fef3c7"/>
        <ellipse cx="50" cy="56" rx="30" ry="26" fill="#e5c199" stroke="#1e293b" stroke-width="2.5"/>
        <ellipse cx="50" cy="62" rx="14" ry="10.5" fill="#fffbeb"/>
        <path d="M32 31 Q50 18 68 31 Q62 36 50 35 Q38 36 32 31 Z" fill="#7c3aed" stroke="#1e293b" stroke-width="2.2"/>
        <circle cx="50" cy="22" r="3.2" fill="#7c3aed" stroke="#1e293b" stroke-width="1.8"/>
        <circle cx="39" cy="50" r="3.8" fill="#1e293b"/><circle cx="40.2" cy="48.8" r="1.2" fill="#fff"/>
        <circle cx="61" cy="50" r="3.8" fill="#1e293b"/><circle cx="62.2" cy="48.8" r="1.2" fill="#fff"/>
        <ellipse cx="30" cy="57" rx="4.2" ry="2.2" fill="#fda4af"/>
        <ellipse cx="70" cy="57" rx="4.2" ry="2.2" fill="#fda4af"/>
        <ellipse cx="50" cy="58" rx="4.4" ry="3" fill="#78350f"/>
        <path d="M44 64 Q50 69 56 64" stroke="#78350f" stroke-width="2.3" fill="none" stroke-linecap="round"/>
      `
    },

    // --- 6 Learner / Self Avatars ---
    'me-boy-blue': {
      label: '元氣少年',
      svg: `
        <circle cx="50" cy="50" r="46" fill="#e0f2fe" stroke="#1e293b" stroke-width="3"/>
        <path d="M24 79 Q50 96 76 79 L72 93 Q50 98 28 93 Z" fill="#0284c7" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="50" cy="52" r="24" fill="#ffedd5" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M24 46 Q24 20 50 18 Q76 20 76 46 Q68 32 58 37 Q50 26 42 37 Q32 32 24 46 Z" fill="#1e293b" stroke="#1e293b" stroke-width="2"/>
        <circle cx="41" cy="50" r="3.6" fill="#1e293b"/><circle cx="59" cy="50" r="3.6" fill="#1e293b"/>
        <circle cx="42.2" cy="48.8" r="1.2" fill="#fff"/><circle cx="60.2" cy="48.8" r="1.2" fill="#fff"/>
        <ellipse cx="34" cy="57" rx="4" ry="2.2" fill="#fda4af"/>
        <ellipse cx="66" cy="57" rx="4" ry="2.2" fill="#fda4af"/>
        <path d="M42 60 Q50 68 58 60" stroke="#1e293b" stroke-width="2.5" fill="none" stroke-linecap="round"/>
      `
    },
    'me-girl-bob': {
      label: '俏麗短髮女孩',
      svg: `
        <circle cx="50" cy="50" r="46" fill="#dcfce7" stroke="#1e293b" stroke-width="3"/>
        <path d="M22 56 Q22 18 50 18 Q78 18 78 56 L76 72 Q50 78 24 72 Z" fill="#7c2d12" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M25 79 Q50 96 75 79 L71 93 Q50 98 29 93 Z" fill="#10b981" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="50" cy="52" r="23.5" fill="#ffedd5" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M26 45 Q38 30 50 38 Q62 30 74 45 Q74 22 50 21 Q26 22 26 45 Z" fill="#7c2d12"/>
        <circle cx="41" cy="51" r="3.6" fill="#1e293b"/><circle cx="59" cy="51" r="3.6" fill="#1e293b"/>
        <circle cx="42.2" cy="49.8" r="1.2" fill="#fff"/><circle cx="60.2" cy="49.8" r="1.2" fill="#fff"/>
        <ellipse cx="34" cy="57" rx="4.2" ry="2.2" fill="#fda4af"/>
        <ellipse cx="66" cy="57" rx="4.2" ry="2.2" fill="#fda4af"/>
        <path d="M42 61 Q50 68 58 61" stroke="#1e293b" stroke-width="2.4" fill="none" stroke-linecap="round"/>
        <rect x="61" y="29" width="11" height="5" rx="2.5" transform="rotate(-18 66 31)" fill="#fde047" stroke="#1e293b" stroke-width="1.6"/>
      `
    },
    'me-glasses': {
      label: '眼鏡學霸',
      svg: `
        <circle cx="50" cy="50" r="46" fill="#ffedd5" stroke="#1e293b" stroke-width="3"/>
        <path d="M24 79 Q50 96 76 79 L72 93 Q50 98 28 93 Z" fill="#ea580c" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="50" cy="52" r="24" fill="#ffedd5" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M25 46 Q25 19 50 18 Q75 19 75 46 Q65 34 50 36 Q35 34 25 46 Z" fill="#334155" stroke="#1e293b" stroke-width="2"/>
        <circle cx="40" cy="51" r="7.5" fill="rgba(255,255,255,0.45)" stroke="#1e293b" stroke-width="2.2"/>
        <circle cx="60" cy="51" r="7.5" fill="rgba(255,255,255,0.45)" stroke="#1e293b" stroke-width="2.2"/>
        <line x1="47.5" y1="51" x2="52.5" y2="51" stroke="#1e293b" stroke-width="2.2"/>
        <circle cx="40" cy="51" r="3.2" fill="#1e293b"/><circle cx="60" cy="51" r="3.2" fill="#1e293b"/>
        <ellipse cx="33" cy="59" rx="3.8" ry="2" fill="#fda4af"/><ellipse cx="67" cy="59" rx="3.8" ry="2" fill="#fda4af"/>
        <path d="M43 62 Q50 68 57 62" stroke="#1e293b" stroke-width="2.4" fill="none" stroke-linecap="round"/>
      `
    },
    'me-cap': {
      label: '鴨舌帽旅人',
      svg: `
        <circle cx="50" cy="50" r="46" fill="#fef9c3" stroke="#1e293b" stroke-width="3"/>
        <path d="M24 79 Q50 96 76 79 L72 93 Q50 98 28 93 Z" fill="#0d9488" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="50" cy="53" r="23.5" fill="#ffedd5" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M26 42 Q26 19 50 18 Q74 19 74 42 Z" fill="#ef4444" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M22 41 Q50 35 82 42 Q76 47 22 41 Z" fill="#dc2626" stroke="#1e293b" stroke-width="2"/>
        <circle cx="41" cy="52" r="3.6" fill="#1e293b"/><circle cx="59" cy="52" r="3.6" fill="#1e293b"/>
        <circle cx="42.2" cy="50.8" r="1.2" fill="#fff"/><circle cx="60.2" cy="50.8" r="1.2" fill="#fff"/>
        <ellipse cx="34" cy="58" rx="4" ry="2.1" fill="#fda4af"/><ellipse cx="66" cy="58" rx="4" ry="2.1" fill="#fda4af"/>
        <path d="M41 61 Q50 70 59 61 Z" fill="#fb7185" stroke="#1e293b" stroke-width="2"/>
      `
    },
    'me-ponytail': {
      label: '活力馬尾女孩',
      svg: `
        <circle cx="50" cy="50" r="46" fill="#ede9fe" stroke="#1e293b" stroke-width="3"/>
        <path d="M68 25 Q86 22 86 44 Q82 54 72 48 Z" fill="#312e81" stroke="#1e293b" stroke-width="2.4"/>
        <path d="M25 79 Q50 96 75 79 L71 93 Q50 98 29 93 Z" fill="#8b5cf6" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="50" cy="52" r="24" fill="#ffedd5" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M25 46 Q27 20 50 19 Q73 20 75 46 Q62 33 50 38 Q38 33 25 46 Z" fill="#312e81" stroke="#1e293b" stroke-width="2"/>
        <circle cx="70" cy="29" r="5" fill="#f472b6" stroke="#1e293b" stroke-width="1.8"/>
        <circle cx="41" cy="51" r="3.6" fill="#1e293b"/><circle cx="59" cy="51" r="3.6" fill="#1e293b"/>
        <circle cx="42.2" cy="49.8" r="1.2" fill="#fff"/><circle cx="60.2" cy="49.8" r="1.2" fill="#fff"/>
        <ellipse cx="34" cy="58" rx="4" ry="2.2" fill="#fda4af"/><ellipse cx="66" cy="58" rx="4" ry="2.2" fill="#fda4af"/>
        <path d="M42 61 Q50 69 58 61" stroke="#1e293b" stroke-width="2.5" fill="none" stroke-linecap="round"/>
      `
    },
    'me-shiba': {
      label: '柴犬旅行家',
      svg: `
        <circle cx="50" cy="52" r="44" fill="#fef3c7" stroke="#1e293b" stroke-width="3"/>
        <polygon points="24,38 29,14 44,28" fill="#d97706" stroke="#1e293b" stroke-width="2.5"/>
        <polygon points="76,38 71,14 56,28" fill="#d97706" stroke="#1e293b" stroke-width="2.5"/>
        <polygon points="28,34 32,20 40,29" fill="#fef3c7"/>
        <polygon points="72,34 68,20 60,29" fill="#fef3c7"/>
        <ellipse cx="50" cy="55" rx="30" ry="26" fill="#f59e0b" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M23 58 Q36 45 50 53 Q64 45 77 58 Q74 79 50 81 Q26 79 23 58 Z" fill="#fffbeb"/>
        <ellipse cx="40" cy="41" rx="3.2" ry="2" fill="#fffbeb"/>
        <ellipse cx="60" cy="41" rx="3.2" ry="2" fill="#fffbeb"/>
        <circle cx="38" cy="50" r="3.8" fill="#1e293b"/><circle cx="62" cy="50" r="3.8" fill="#1e293b"/>
        <ellipse cx="50" cy="57" rx="4.2" ry="3" fill="#1e293b"/>
        <path d="M43 63 Q50 69 57 63" stroke="#1e293b" stroke-width="2.4" fill="none" stroke-linecap="round"/>
        <polygon points="34,79 66,79 50,90" fill="#ef4444" stroke="#1e293b" stroke-width="2"/>
      `
    },

    // --- 6 Friend Avatars ---
    'fr-sakura-girl': {
      label: '櫻花女孩',
      svg: `
        <circle cx="50" cy="50" r="46" fill="#ffe4e6" stroke="#1e293b" stroke-width="3"/>
        <path d="M20 56 Q20 18 50 18 Q80 18 80 56 L82 76 Q50 86 18 76 Z" fill="#451a03" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M26 78 Q50 96 74 78 L70 92 Q50 97 30 92 Z" fill="#f43f5e" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="50" cy="51" r="24" fill="#ffedd5" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M26 44 Q38 28 50 38 Q62 28 74 44 Q74 23 50 22 Q26 23 26 44 Z" fill="#451a03"/>
        <circle cx="41" cy="50" r="3.6" fill="#1e293b"/><circle cx="59" cy="50" r="3.6" fill="#1e293b"/>
        <circle cx="42.2" cy="48.8" r="1.2" fill="#fff"/><circle cx="60.2" cy="48.8" r="1.2" fill="#fff"/>
        <ellipse cx="34" cy="56" rx="4" ry="2.2" fill="#fda4af"/><ellipse cx="66" cy="56" rx="4" ry="2.2" fill="#fda4af"/>
        <path d="M42 61 Q50 69 58 61" stroke="#1e293b" stroke-width="2.5" fill="#fda4af" stroke-linecap="round"/>
        <polygon points="65,24 77,20 73,32" fill="#fb7185" stroke="#1e293b" stroke-width="1.8"/>
        <circle cx="71" cy="26" r="3" fill="#fde047" stroke="#1e293b" stroke-width="1.5"/>
      `
    },
    'fr-seoul-girl': {
      label: '首爾氣質女孩',
      svg: `
        <circle cx="50" cy="50" r="46" fill="#ede9fe" stroke="#1e293b" stroke-width="3"/>
        <path d="M18 58 Q18 16 50 16 Q82 16 82 58 L84 82 Q50 90 16 82 Z" fill="#1e1b4b" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M26 78 Q50 96 74 78 L70 92 Q50 97 30 92 Z" fill="#7c3aed" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="50" cy="51" r="24" fill="#ffedd5" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M26 43 Q39 27 50 37 Q61 27 74 43 Q74 22 50 21 Q26 22 26 43 Z" fill="#1e1b4b"/>
        <circle cx="41" cy="50" r="3.6" fill="#1e293b"/><circle cx="59" cy="50" r="3.6" fill="#1e293b"/>
        <circle cx="42.2" cy="48.8" r="1.2" fill="#fff"/><circle cx="60.2" cy="48.8" r="1.2" fill="#fff"/>
        <ellipse cx="34" cy="56" rx="4" ry="2.2" fill="#fda4af"/><ellipse cx="66" cy="56" rx="4" ry="2.2" fill="#fda4af"/>
        <path d="M42 61 Q50 69 58 61" stroke="#1e293b" stroke-width="2.5" fill="#fda4af" stroke-linecap="round"/>
        <circle cx="29" cy="30" r="5" fill="#f472b6" stroke="#1e293b" stroke-width="1.8"/>
      `
    },
    'fr-sunny-boy': {
      label: '陽光暖男',
      svg: `
        <circle cx="50" cy="50" r="46" fill="#dcfce7" stroke="#1e293b" stroke-width="3"/>
        <path d="M24 79 Q50 96 76 79 L72 93 Q50 98 28 93 Z" fill="#15803d" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="50" cy="52" r="24" fill="#ffedd5" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M24 47 Q23 19 50 18 Q77 19 76 47 Q67 34 55 37 Q46 28 36 38 Q29 35 24 47 Z" fill="#92400e" stroke="#1e293b" stroke-width="2"/>
        <circle cx="41" cy="51" r="3.6" fill="#1e293b"/><circle cx="59" cy="51" r="3.6" fill="#1e293b"/>
        <circle cx="42.2" cy="49.8" r="1.2" fill="#fff"/><circle cx="60.2" cy="49.8" r="1.2" fill="#fff"/>
        <ellipse cx="34" cy="58" rx="4" ry="2.1" fill="#fda4af"/><ellipse cx="66" cy="58" rx="4" ry="2.1" fill="#fda4af"/>
        <path d="M42 61 Q50 69 58 61" stroke="#1e293b" stroke-width="2.5" fill="none" stroke-linecap="round"/>
      `
    },
    'fr-beret-girl': {
      label: '畫家帽文青',
      svg: `
        <circle cx="50" cy="50" r="46" fill="#fef3c7" stroke="#1e293b" stroke-width="3"/>
        <circle cx="24" cy="65" r="9" fill="#57534e" stroke="#1e293b" stroke-width="2.2"/>
        <circle cx="76" cy="65" r="9" fill="#57534e" stroke="#1e293b" stroke-width="2.2"/>
        <path d="M25 79 Q50 96 75 79 L71 93 Q50 98 29 93 Z" fill="#d97706" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="50" cy="53" r="23.5" fill="#ffedd5" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M27 45 Q38 33 50 38 Q62 33 73 45 Q73 25 50 24 Q27 25 27 45 Z" fill="#57534e"/>
        <path d="M24 31 Q48 12 75 29 Q66 37 24 31 Z" fill="#e11d48" stroke="#1e293b" stroke-width="2.2"/>
        <circle cx="41" cy="52" r="3.6" fill="#1e293b"/><circle cx="59" cy="52" r="3.6" fill="#1e293b"/>
        <circle cx="42.2" cy="50.8" r="1.2" fill="#fff"/><circle cx="60.2" cy="50.8" r="1.2" fill="#fff"/>
        <ellipse cx="34" cy="58" rx="4" ry="2.2" fill="#fda4af"/><ellipse cx="66" cy="58" rx="4" ry="2.2" fill="#fda4af"/>
        <path d="M43 62 Q50 68 57 62" stroke="#1e293b" stroke-width="2.4" fill="none" stroke-linecap="round"/>
      `
    },
    'fr-cool-boy': {
      label: '清爽捲髮好友',
      svg: `
        <circle cx="50" cy="50" r="46" fill="#e0f2fe" stroke="#1e293b" stroke-width="3"/>
        <path d="M24 79 Q50 96 76 79 L72 93 Q50 98 28 93 Z" fill="#2563eb" stroke="#1e293b" stroke-width="2.5"/>
        <polygon points="43,79 50,87 57,79" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
        <circle cx="50" cy="52" r="24" fill="#ffedd5" stroke="#1e293b" stroke-width="2.5"/>
        <path d="M24 46 Q24 19 50 18 Q76 19 76 46 Q65 30 52 38 Q48 27 24 46 Z" fill="#1e293b" stroke="#1e293b" stroke-width="2"/>
        <circle cx="41" cy="51" r="3.6" fill="#1e293b"/>
        <circle cx="42.2" cy="49.8" r="1.2" fill="#fff"/>
        <path d="M55 51 Q59 47 64 51" stroke="#1e293b" stroke-width="2.6" fill="none" stroke-linecap="round"/>
        <ellipse cx="34" cy="58" rx="3.8" ry="2" fill="#fda4af"/><ellipse cx="66" cy="58" rx="3.8" ry="2" fill="#fda4af"/>
        <path d="M43 61 Q50 67 57 61" stroke="#1e293b" stroke-width="2.4" fill="none" stroke-linecap="round"/>
      `
    },
    'fr-bunny': {
      label: '兔兔小嚮導',
      svg: `
        <circle cx="50" cy="54" r="42" fill="#fce7f3" stroke="#1e293b" stroke-width="3"/>
        <ellipse cx="36" cy="24" rx="7.5" ry="18" transform="rotate(-10 36 24)" fill="#ffffff" stroke="#1e293b" stroke-width="2.4"/>
        <ellipse cx="64" cy="24" rx="7.5" ry="18" transform="rotate(10 64 24)" fill="#ffffff" stroke="#1e293b" stroke-width="2.4"/>
        <ellipse cx="36" cy="25" rx="3.6" ry="11" transform="rotate(-10 36 25)" fill="#fbcfe8"/>
        <ellipse cx="64" cy="25" rx="3.6" ry="11" transform="rotate(10 64 25)" fill="#fbcfe8"/>
        <ellipse cx="50" cy="59" rx="28" ry="24" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>
        <circle cx="39" cy="55" r="3.8" fill="#1e293b"/><circle cx="40.2" cy="53.8" r="1.2" fill="#fff"/>
        <circle cx="61" cy="55" r="3.8" fill="#1e293b"/><circle cx="62.2" cy="53.8" r="1.2" fill="#fff"/>
        <ellipse cx="31" cy="62" rx="4.5" ry="2.4" fill="#fda4af"/>
        <ellipse cx="69" cy="62" rx="4.5" ry="2.4" fill="#fda4af"/>
        <polygon points="48,59 52,59 50,62" fill="#fb7185"/>
        <path d="M44 64 Q47 68 50 64 Q53 68 56 64" stroke="#1e293b" stroke-width="2.2" fill="none" stroke-linecap="round"/>
      `
    }
  };

  const ROLE_OPTIONS = {
    jp: {
      teacher: ['cat-calico', 'cat-orange', 'cat-black', 'cat-sakura', 'cat-siamese'],
      friend: ['fr-sakura-girl', 'fr-seoul-girl', 'fr-sunny-boy', 'fr-beret-girl', 'fr-cool-boy', 'fr-bunny'],
      self: ['me-boy-blue', 'me-girl-bob', 'me-glasses', 'me-cap', 'me-ponytail', 'me-shiba']
    },
    kr: {
      teacher: ['bear-brown', 'bear-polar', 'bear-panda', 'bear-strawberry', 'bear-latte'],
      friend: ['fr-seoul-girl', 'fr-sakura-girl', 'fr-sunny-boy', 'fr-beret-girl', 'fr-cool-boy', 'fr-bunny'],
      self: ['me-boy-blue', 'me-girl-bob', 'me-glasses', 'me-cap', 'me-ponytail', 'me-shiba']
    }
  };

  const DEFAULTS = {
    jp: {
      teacher: { avatar: 'cat-calico', name: 'もち老師' },
      friend: { avatar: 'fr-sakura-girl', name: '美咲' },
      self: { avatar: 'me-boy-blue', name: '翔太' }
    },
    kr: {
      teacher: { avatar: 'bear-brown', name: '小熊老師' },
      friend: { avatar: 'fr-seoul-girl', name: '智秀' },
      self: { avatar: 'me-boy-blue', name: '阿明' }
    }
  };

  const ROLE_META = {
    jp: [
      { key: 'teacher', title: '🐱 日文老師（5 款可愛貓咪）', placeholder: '例如：もち老師、麻糬老師' },
      { key: 'friend', title: '🤝 日本朋友', placeholder: '例如：美咲、小櫻、健太' },
      { key: 'self', title: '🙋 本人（自己）', placeholder: '輸入你的名字或暱稱' }
    ],
    kr: [
      { key: 'teacher', title: '🐻 韓文老師（5 款可愛小熊）', placeholder: '例如：小熊老師、蜂蜜老師' },
      { key: 'friend', title: '🤝 韓國朋友', placeholder: '例如：智秀、敏俊、秀智' },
      { key: 'self', title: '🙋 本人（自己）', placeholder: '輸入你的名字或暱稱' }
    ]
  };

  function cloneDefaults() {
    return JSON.parse(JSON.stringify(DEFAULTS));
  }

  function loadPrefs() {
    const base = cloneDefaults();
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return base;
      const parsed = JSON.parse(raw);
      ['jp', 'kr'].forEach((lang) => {
        if (!parsed[lang]) return;
        ['teacher', 'friend', 'self'].forEach((role) => {
          const item = parsed[lang][role];
          if (!item) return;
          if (item.avatar && AVATARS[item.avatar]) {
            base[lang][role].avatar = item.avatar;
          }
          if (typeof item.name === 'string' && item.name.trim()) {
            base[lang][role].name = item.name.trim().slice(0, 16);
          }
        });
      });
    } catch (_) {}
    return base;
  }

  function savePrefs(prefs) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(prefs));
    } catch (_) {}
  }

  function renderAvatarSvg(avatarId, size) {
    const def = AVATARS[avatarId] || AVATARS['cat-calico'];
    const s = size || 56;
    return `<svg viewBox="0 0 100 100" width="${s}" height="${s}" xmlns="http://www.w3.org/2000/svg" style="flex-shrink:0;display:block;">${def.svg}</svg>`;
  }

  // ===== Inject Styles =====
  function injectStyles() {
    if (document.getElementById('nlh-char-customizer-style')) return;
    const style = document.createElement('style');
    style.id = 'nlh-char-customizer-style';
    style.textContent = `
      .cc-backdrop {
        position: fixed; inset: 0; z-index: 9999;
        background: rgba(15, 23, 42, 0.62);
        backdrop-filter: blur(4px);
        display: none; align-items: center; justify-content: center;
        padding: 1rem;
      }
      .cc-backdrop.open { display: flex; }
      .cc-modal {
        width: 100%; max-width: 680px; max-height: 90vh;
        background: #fffdf7; color: #1e293b;
        border: 3px solid #1e293b; border-radius: 18px;
        box-shadow: 8px 8px 0 #1e293b;
        display: flex; flex-direction: column; overflow: hidden;
        font-family: 'M PLUS Rounded 1c', 'Noto Sans TC', 'Noto Sans KR', sans-serif;
      }
      .cc-head {
        display: flex; align-items: center; justify-content: space-between; gap: 0.75rem;
        padding: 0.95rem 1.25rem;
        background: linear-gradient(135deg, #312e81 0%, #4f46e5 100%);
        color: #fff; border-bottom: 2.5px solid #1e293b;
      }
      .cc-head h3 { font-size: 1.12rem; font-weight: 800; margin: 0; }
      .cc-close {
        width: 34px; height: 34px; border-radius: 9px; cursor: pointer;
        border: 2px solid #1e293b; background: #fff; color: #1e293b;
        font-weight: 800; font-size: 1rem; box-shadow: 2px 2px 0 #1e293b;
      }
      .cc-close:hover { background: #fef9c3; }
      .cc-tabs {
        display: flex; gap: 0.5rem; padding: 0.75rem 1.25rem 0;
        background: #f8fafc; border-bottom: 2px solid #e2e8f0;
      }
      .cc-tab {
        font-family: inherit; cursor: pointer;
        padding: 0.45rem 1rem; font-size: 0.9rem; font-weight: 800;
        border: 2px solid #1e293b; border-bottom: none;
        border-radius: 10px 10px 0 0; background: #e2e8f0; color: #475569;
      }
      .cc-tab.active {
        background: #fffdf7; color: #1e293b;
        position: relative; top: 2px; padding-bottom: calc(0.45rem + 2px);
      }
      .cc-body {
        padding: 1.1rem 1.25rem; overflow-y: auto;
        display: flex; flex-direction: column; gap: 1rem;
      }
      .cc-role-card {
        background: #ffffff; border: 2px solid #1e293b; border-radius: 14px;
        padding: 0.95rem 1rem; box-shadow: 3px 3px 0 #cbd5e1;
      }
      .cc-role-top {
        display: flex; align-items: center; justify-content: space-between;
        gap: 0.75rem; flex-wrap: wrap; margin-bottom: 0.75rem;
      }
      .cc-role-title { font-size: 0.96rem; font-weight: 800; color: #1e293b; }
      .cc-name-wrap {
        display: flex; align-items: center; gap: 0.45rem;
      }
      .cc-name-wrap label { font-size: 0.8rem; font-weight: 800; color: #475569; }
      .cc-name-input {
        font-family: inherit; font-size: 0.88rem; font-weight: 700;
        padding: 0.32rem 0.65rem; width: 165px;
        border: 2px solid #1e293b; border-radius: 8px;
        background: #fffdf7; color: #1e293b; outline: none;
      }
      .cc-name-input:focus { border-color: #4f46e5; box-shadow: 2px 2px 0 #4f46e5; }
      .cc-avatar-grid {
        display: grid; grid-template-columns: repeat(auto-fill, minmax(92px, 1fr));
        gap: 0.55rem;
      }
      .cc-avatar-opt {
        font-family: inherit; cursor: pointer;
        display: flex; flex-direction: column; align-items: center; gap: 0.3rem;
        padding: 0.5rem 0.35rem; border-radius: 12px;
        border: 2px solid #cbd5e1; background: #f8fafc; color: #334155;
        transition: transform 0.12s ease, border-color 0.12s ease, background 0.12s ease;
        position: relative;
      }
      .cc-avatar-opt:hover {
        transform: translateY(-2px); border-color: #1e293b; background: #fef9c3;
      }
      .cc-avatar-opt.selected {
        border-color: #e11d48; background: #fff1f2;
        box-shadow: 3px 3px 0 #e11d48; color: #9f1239;
      }
      .cc-modal[data-lang="kr"] .cc-avatar-opt.selected {
        border-color: #2563eb; background: #eff6ff;
        box-shadow: 3px 3px 0 #2563eb; color: #1d4ed8;
      }
      .cc-avatar-opt.selected::after {
        content: "✓"; position: absolute; top: 4px; right: 5px;
        width: 18px; height: 18px; border-radius: 999px;
        background: #1e293b; color: #fde047; font-size: 0.7rem; font-weight: 800;
        display: flex; align-items: center; justify-content: center;
      }
      .cc-avatar-label { font-size: 0.74rem; font-weight: 800; text-align: center; line-height: 1.25; }
      .cc-foot {
        display: flex; align-items: center; justify-content: space-between;
        gap: 0.75rem; flex-wrap: wrap;
        padding: 0.85rem 1.25rem;
        background: #f8fafc; border-top: 2px solid #1e293b;
      }
      .cc-note { font-size: 0.78rem; color: #64748b; font-weight: 700; }
      .cc-foot-btns { display: flex; gap: 0.55rem; }
      .cc-btn {
        font-family: inherit; cursor: pointer;
        padding: 0.48rem 1rem; border-radius: 10px;
        border: 2px solid #1e293b; font-size: 0.88rem; font-weight: 800;
        box-shadow: 2px 2px 0 #1e293b; background: #fff; color: #1e293b;
        transition: transform 0.12s ease;
      }
      .cc-btn:hover { transform: translate(-1px, -1px); background: #fef9c3; }
      .cc-btn.primary { background: #4f46e5; color: #fff; }
      .cc-btn.primary:hover { background: #3730a3; }

      .cc-toast {
        position: fixed; bottom: 24px; left: 50%; transform: translateX(-50%) translateY(16px);
        z-index: 10000; opacity: 0; pointer-events: none;
        background: #1e293b; color: #fde047;
        border: 2px solid #fde047; border-radius: 12px;
        padding: 0.6rem 1.15rem; font-size: 0.88rem; font-weight: 800;
        box-shadow: 4px 4px 0 rgba(15,23,42,0.4);
        transition: opacity 0.2s ease, transform 0.2s ease;
      }
      .cc-toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }

      /* Cast Preview Strip for Index Pages */
      .cc-cast-bar {
        display: flex; align-items: center; justify-content: space-between;
        gap: 1rem; flex-wrap: wrap;
        background: #ffffff; border: 2.5px solid #1e293b; border-radius: 16px;
        padding: 0.9rem 1.2rem; margin-bottom: 1.6rem;
        box-shadow: 5px 5px 0 #1e293b;
      }
      .cc-cast-items { display: flex; align-items: center; gap: 1rem; flex-wrap: wrap; }
      .cc-cast-chip {
        display: inline-flex; align-items: center; gap: 0.5rem;
        padding: 0.28rem 0.7rem 0.28rem 0.35rem;
        background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 999px;
        cursor: pointer; transition: transform 0.12s ease, border-color 0.12s ease;
      }
      .cc-cast-chip:hover { transform: translateY(-2px); border-color: #1e293b; background: #fef9c3; }
      .cc-cast-name { font-size: 0.88rem; font-weight: 800; color: #1e293b; }
      .cc-cast-role { font-size: 0.72rem; font-weight: 700; color: #64748b; }

      /* Dark Mode compatibility for slide decks */
      body.dark-mode .cc-modal { background: #1e293b; color: #f1f5f9; border-color: #94a3b8; box-shadow: 8px 8px 0 #020617; }
      body.dark-mode .cc-tabs { background: #0f172a; border-color: #334155; }
      body.dark-mode .cc-tab { background: #1e293b; color: #94a3b8; border-color: #475569; }
      body.dark-mode .cc-tab.active { background: #1e293b; color: #f8fafc; border-color: #94a3b8; }
      body.dark-mode .cc-role-card { background: #0f172a; border-color: #475569; box-shadow: 3px 3px 0 #020617; }
      body.dark-mode .cc-role-title { color: #f8fafc; }
      body.dark-mode .cc-name-wrap label { color: #cbd5e1; }
      body.dark-mode .cc-name-input { background: #1e293b; color: #f8fafc; border-color: #64748b; }
      body.dark-mode .cc-avatar-opt { background: #1e293b; color: #e2e8f0; border-color: #475569; }
      body.dark-mode .cc-avatar-opt:hover { background: #334155; border-color: #fde047; }
      body.dark-mode .cc-avatar-opt.selected { background: #3b1d2e; border-color: #fb7185; color: #ffe4e6; }
      body.dark-mode .cc-modal[data-lang="kr"] .cc-avatar-opt.selected { background: #172554; border-color: #60a5fa; color: #dbeafe; }
      body.dark-mode .cc-foot { background: #0f172a; border-color: #475569; }
      body.dark-mode .cc-note { color: #94a3b8; }
      body.dark-mode .cc-btn { background: #1e293b; color: #f8fafc; border-color: #64748b; }
      body.dark-mode .cc-btn.primary { background: #4f46e5; color: #fff; }
    `;
    document.head.appendChild(style);
  }

  // ===== Toast =====
  let toastEl = null;
  let toastTimer = null;
  function showToast(msg) {
    if (!toastEl) {
      toastEl = document.createElement('div');
      toastEl.className = 'cc-toast';
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = msg;
    toastEl.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove('show'), 2400);
  }

  // ===== DOM Scanning & Live Replacement =====
  const pageState = {
    lang: null, // 'jp' | 'kr' | 'hub'
    textBindings: [],
    initialized: false,
    onApplyCallbacks: []
  };

  function detectSvgRole(svgEl, lang) {
    if (svgEl.dataset.charRole) return svgEl.dataset.charRole;
    const circle = svgEl.querySelector('circle');
    if (!circle) return null;
    const fill = (circle.getAttribute('fill') || '').toLowerCase();
    if (lang === 'jp') {
      if (fill === '#e0f2fe') return 'self';
      if (fill === '#ffe4e6') return 'friend';
      if (fill === '#fef3c7') return 'teacher';
    } else if (lang === 'kr') {
      if (fill === '#ccfbf1') return 'self';
      if (fill === '#ede9fe') return 'friend';
      if (fill === '#fef3c7') return 'teacher';
    }
    return null;
  }

  function scanPage(lang) {
    if (pageState.initialized) return;
    pageState.initialized = true;
    pageState.lang = lang;

    // 1. Tag all 100x100 character SVGs on JP/KR pages
    if (lang === 'jp' || lang === 'kr') {
      document.querySelectorAll('svg[viewBox="0 0 100 100"]').forEach((svg) => {
        if (svg.closest('.cc-backdrop')) return;
        const role = detectSvgRole(svg, lang);
        if (role) {
          svg.dataset.charRole = role;
          svg.dataset.charLang = lang;
        }
      });

      // 2. Capture all text nodes containing default character names (excluding foreign sentence audio blocks)
      const defaults = DEFAULTS[lang];
      const names = [defaults.teacher.name, defaults.friend.name, defaults.self.name];
      const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
        acceptNode(node) {
          const parent = node.parentElement;
          if (!parent) return NodeFilter.FILTER_REJECT;
          const tag = parent.tagName;
          if (tag === 'SCRIPT' || tag === 'STYLE' || tag === 'INPUT' || tag === 'TEXTAREA') {
            return NodeFilter.FILTER_REJECT;
          }
          if (parent.closest('.cc-backdrop, .jp-main, .kr-main, .romaji, .ipa-line, .cc-cast-bar')) {
            return NodeFilter.FILTER_REJECT;
          }
          const val = node.nodeValue || '';
          if (names.some((n) => val.includes(n))) {
            return NodeFilter.FILTER_ACCEPT;
          }
          return NodeFilter.FILTER_SKIP;
        }
      });
      let n;
      while ((n = walker.nextNode())) {
        pageState.textBindings.push({ node: n, orig: n.nodeValue });
      }
    }
  }

  function applyToPage() {
    const prefs = loadPrefs();
    const lang = pageState.lang;

    if (lang === 'jp' || lang === 'kr') {
      const lp = prefs[lang];
      const defs = DEFAULTS[lang];

      // Update SVGs
      document.querySelectorAll(`svg[data-char-lang="${lang}"]`).forEach((svg) => {
        const role = svg.dataset.charRole;
        if (role && lp[role] && AVATARS[lp[role].avatar]) {
          svg.innerHTML = AVATARS[lp[role].avatar].svg;
        }
      });

      // Update text nodes safely from original text
      pageState.textBindings.forEach((b) => {
        let out = b.orig;
        out = out.split(defs.teacher.name).join(lp.teacher.name);
        out = out.split(defs.friend.name).join(lp.friend.name);
        out = out.split(defs.self.name).join(lp.self.name);
        if (b.node.nodeValue !== out) {
          b.node.nodeValue = out;
        }
      });
    }

    // Update any cast preview bars on the page
    document.querySelectorAll('[data-cast-bar]').forEach((bar) => {
      const barLang = bar.getAttribute('data-cast-bar');
      renderCastBar(bar, barLang, prefs);
    });

    pageState.onApplyCallbacks.forEach((fn) => {
      try { fn(prefs); } catch (_) {}
    });
  }

  function renderCastBar(container, lang, prefs) {
    const lp = prefs[lang];
    const roleLabels = lang === 'jp'
      ? { teacher: '日文老師', friend: '日本朋友', self: '本人' }
      : { teacher: '韓文老師', friend: '韓國朋友', self: '本人' };

    container.innerHTML = `
      <div class="cc-cast-items">
        ${['teacher', 'friend', 'self'].map((role) => `
          <div class="cc-cast-chip" data-open-cc="${lang}" title="點擊更換圖示與名字">
            ${renderAvatarSvg(lp[role].avatar, 38)}
            <div>
              <div class="cc-cast-name">${escapeHtml(lp[role].name)}</div>
              <div class="cc-cast-role">${roleLabels[role]}</div>
            </div>
          </div>
        `).join('')}
      </div>
      <button type="button" class="cc-btn" data-open-cc="${lang}">🎨 更換角色與名字</button>
    `;
  }

  function escapeHtml(str) {
    return String(str).replace(/[&<>"']/g, (c) => ({
      '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
    }[c]));
  }

  // ===== Customization Modal =====
  let modalBackdrop = null;
  let draftPrefs = null;
  let activeModalLang = 'jp';

  function ensureModal() {
    if (modalBackdrop) return;
    modalBackdrop = document.createElement('div');
    modalBackdrop.className = 'cc-backdrop';
    modalBackdrop.innerHTML = `
      <div class="cc-modal" role="dialog" aria-modal="true" aria-label="自訂角色圖示與名字" data-lang="jp">
        <div class="cc-head">
          <h3>🎨 自訂角色圖示與名字</h3>
          <button type="button" class="cc-close" aria-label="關閉">✕</button>
        </div>
        <div class="cc-tabs">
          <button type="button" class="cc-tab" data-tab-lang="jp">🇯🇵 日語課程角色</button>
          <button type="button" class="cc-tab" data-tab-lang="kr">🇰🇷 韓語課程角色</button>
        </div>
        <div class="cc-body" id="ccBody"></div>
        <div class="cc-foot">
          <span class="cc-note">💾 設定會自動儲存在此瀏覽器，下次開啟也會記得</span>
          <div class="cc-foot-btns">
            <button type="button" class="cc-btn" id="ccResetBtn">↺ 恢復預設</button>
            <button type="button" class="cc-btn primary" id="ccSaveBtn">💾 儲存設定</button>
          </div>
        </div>
      </div>
    `;
    document.body.appendChild(modalBackdrop);

    modalBackdrop.querySelector('.cc-close').addEventListener('click', closeModal);
    modalBackdrop.addEventListener('click', (e) => {
      if (e.target === modalBackdrop) closeModal();
    });

    modalBackdrop.querySelectorAll('.cc-tab').forEach((tab) => {
      tab.addEventListener('click', () => {
        syncInputsToDraft();
        activeModalLang = tab.dataset.tabLang;
        renderModalBody();
      });
    });

    modalBackdrop.querySelector('#ccResetBtn').addEventListener('click', () => {
      draftPrefs[activeModalLang] = JSON.parse(JSON.stringify(DEFAULTS[activeModalLang]));
      renderModalBody();
      showToast('已重設為預設角色，點「儲存設定」套用');
    });

    modalBackdrop.querySelector('#ccSaveBtn').addEventListener('click', () => {
      syncInputsToDraft();
      savePrefs(draftPrefs);
      applyToPage();
      closeModal();
      showToast('✅ 角色設定已儲存，本瀏覽器會自動記住！');
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && isModalOpen()) {
        e.stopImmediatePropagation();
        closeModal();
      }
    }, true);
  }

  function syncInputsToDraft() {
    if (!modalBackdrop || !draftPrefs) return;
    modalBackdrop.querySelectorAll('.cc-name-input').forEach((inp) => {
      const role = inp.dataset.role;
      const val = inp.value.trim().slice(0, 16);
      draftPrefs[activeModalLang][role].name = val || DEFAULTS[activeModalLang][role].name;
    });
  }

  function renderModalBody() {
    const modal = modalBackdrop.querySelector('.cc-modal');
    modal.setAttribute('data-lang', activeModalLang);

    modalBackdrop.querySelectorAll('.cc-tab').forEach((t) => {
      t.classList.toggle('active', t.dataset.tabLang === activeModalLang);
    });

    const body = modalBackdrop.querySelector('#ccBody');
    const roles = ROLE_META[activeModalLang];
    const lp = draftPrefs[activeModalLang];

    body.innerHTML = roles.map((r) => {
      const opts = ROLE_OPTIONS[activeModalLang][r.key];
      const current = lp[r.key];
      return `
        <div class="cc-role-card">
          <div class="cc-role-top">
            <div class="cc-role-title">${r.title}</div>
            <div class="cc-name-wrap">
              <label for="ccName_${r.key}">名字：</label>
              <input
                id="ccName_${r.key}"
                class="cc-name-input"
                type="text"
                maxlength="16"
                data-role="${r.key}"
                value="${escapeHtml(current.name)}"
                placeholder="${escapeHtml(r.placeholder)}"
              >
            </div>
          </div>
          <div class="cc-avatar-grid">
            ${opts.map((avId) => `
              <button
                type="button"
                class="cc-avatar-opt${current.avatar === avId ? ' selected' : ''}"
                data-pick-role="${r.key}"
                data-pick-avatar="${avId}"
              >
                ${renderAvatarSvg(avId, 54)}
                <span class="cc-avatar-label">${AVATARS[avId].label}</span>
              </button>
            `).join('')}
          </div>
        </div>
      `;
    }).join('');

    body.querySelectorAll('.cc-avatar-opt').forEach((btn) => {
      btn.addEventListener('click', () => {
        const role = btn.dataset.pickRole;
        const avId = btn.dataset.pickAvatar;
        draftPrefs[activeModalLang][role].avatar = avId;
        btn.parentElement.querySelectorAll('.cc-avatar-opt').forEach((b) => {
          b.classList.toggle('selected', b === btn);
        });
      });
    });
  }

  function openModal(lang) {
    injectStyles();
    ensureModal();
    draftPrefs = loadPrefs();
    activeModalLang = (lang === 'kr' || lang === 'jp') ? lang : (pageState.lang === 'kr' ? 'kr' : 'jp');
    renderModalBody();
    modalBackdrop.classList.add('open');
  }

  function closeModal() {
    if (modalBackdrop) modalBackdrop.classList.remove('open');
  }

  function isModalOpen() {
    return !!(modalBackdrop && modalBackdrop.classList.contains('open'));
  }

  // Delegate clicks on any [data-open-cc] button
  document.addEventListener('click', (e) => {
    const trigger = e.target.closest('[data-open-cc]');
    if (trigger) {
      e.preventDefault();
      e.stopPropagation();
      openModal(trigger.getAttribute('data-open-cc'));
    }
  });

  // Sync across multiple open tabs
  window.addEventListener('storage', (e) => {
    if (e.key === STORAGE_KEY) {
      applyToPage();
    }
  });

  // Public API
  window.NLearnCustomizer = {
    init(lang, onApply) {
      injectStyles();
      if (typeof onApply === 'function') {
        pageState.onApplyCallbacks.push(onApply);
      }
      scanPage(lang);
      applyToPage();
    },
    open(lang) {
      openModal(lang);
    },
    isOpen: isModalOpen,
    getPrefs: loadPrefs,
    renderAvatarSvg
  };
})();
