/* nlh-learn Python Cast Customizer (100% client-side via localStorage, persists across all chapters) */
(function () {
  const STORAGE_KEY = 'nlh_py_cast_v1';

  const PROF_OUTFITS = [
    {
      id: 'blazer', label: '經典西裝',
      svg: `<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="92" height="92" rx="16" fill="#0f172a" stroke="#334155" stroke-width="2.5"/><path d="M16 94 Q50 75 84 94 Z" fill="#1e293b"/><polygon points="44,81 56,81 50,94" fill="#14b8a6"/><circle cx="50" cy="49" r="23" fill="#f5d0b5" stroke="#0f172a" stroke-width="2"/><path d="M27 45 Q28 22 50 22 Q72 22 73 45 Q65 32 50 32 Q35 32 27 45 Z" fill="#334155"/><rect x="33" y="44" width="14" height="9" rx="2" fill="rgba(255,255,255,0.18)" stroke="#0f172a" stroke-width="2"/><rect x="53" y="44" width="14" height="9" rx="2" fill="rgba(255,255,255,0.18)" stroke="#0f172a" stroke-width="2"/><line x1="47" y1="48" x2="53" y2="48" stroke="#0f172a" stroke-width="2"/><circle cx="40" cy="48.5" r="2.3" fill="#0f172a"/><circle cx="60" cy="48.5" r="2.3" fill="#0f172a"/><path d="M44 61 Q50 64 56 61" stroke="#0f172a" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`
    },
    {
      id: 'sweater', label: '學院針織',
      svg: `<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="92" height="92" rx="16" fill="#3f1d2b" stroke="#9f1239" stroke-width="2.5"/><path d="M16 94 Q50 75 84 94 Z" fill="#881337"/><polygon points="42,79 50,87 58,79" fill="#ffffff"/><circle cx="50" cy="49" r="23" fill="#f5d0b5" stroke="#0f172a" stroke-width="2"/><path d="M27 45 Q28 22 50 22 Q72 22 73 45 Q65 32 50 32 Q35 32 27 45 Z" fill="#334155"/><circle cx="40" cy="48.5" r="6.5" fill="none" stroke="#b45309" stroke-width="2"/><circle cx="60" cy="48.5" r="6.5" fill="none" stroke="#b45309" stroke-width="2"/><line x1="46.5" y1="48.5" x2="53.5" y2="48.5" stroke="#b45309" stroke-width="2"/><circle cx="40" cy="48.5" r="2.3" fill="#0f172a"/><circle cx="60" cy="48.5" r="2.3" fill="#0f172a"/><path d="M44 61 Q50 65 56 61" stroke="#0f172a" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`
    },
    {
      id: 'hoodie', label: '矽谷連帽',
      svg: `<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="92" height="92" rx="16" fill="#1e293b" stroke="#64748b" stroke-width="2.5"/><path d="M16 94 Q50 73 84 94 Z" fill="#475569"/><line x1="44" y1="81" x2="44" y2="93" stroke="#e2e8f0" stroke-width="2.2"/><line x1="56" y1="81" x2="56" y2="93" stroke="#e2e8f0" stroke-width="2.2"/><circle cx="50" cy="49" r="23" fill="#f5d0b5" stroke="#0f172a" stroke-width="2"/><path d="M27 45 Q28 22 50 22 Q72 22 73 45 Q65 32 50 32 Q35 32 27 45 Z" fill="#334155"/><rect x="33" y="44" width="14" height="9" rx="2" fill="rgba(255,255,255,0.18)" stroke="#0f172a" stroke-width="2"/><rect x="53" y="44" width="14" height="9" rx="2" fill="rgba(255,255,255,0.18)" stroke="#0f172a" stroke-width="2"/><line x1="47" y1="48" x2="53" y2="48" stroke="#0f172a" stroke-width="2"/><circle cx="40" cy="48.5" r="2.3" fill="#0f172a"/><circle cx="60" cy="48.5" r="2.3" fill="#0f172a"/><path d="M44 60 Q50 65 56 60" stroke="#0f172a" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`
    },
    {
      id: 'cyber', label: '極客高領',
      svg: `<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="92" height="92" rx="16" fill="#020617" stroke="#0ea5e9" stroke-width="2.5"/><path d="M16 94 Q50 75 84 94 Z" fill="#0f172a"/><rect x="39" y="72" width="22" height="12" rx="3" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/><circle cx="50" cy="48" r="23" fill="#f5d0b5" stroke="#0f172a" stroke-width="2"/><path d="M27 44 Q28 21 50 21 Q72 21 73 44 Q65 31 50 31 Q35 31 27 44 Z" fill="#334155"/><rect x="32" y="43" width="15" height="9" rx="2" fill="rgba(56,189,248,0.28)" stroke="#38bdf8" stroke-width="2"/><rect x="53" y="43" width="15" height="9" rx="2" fill="rgba(56,189,248,0.28)" stroke="#38bdf8" stroke-width="2"/><line x1="47" y1="47" x2="53" y2="47" stroke="#38bdf8" stroke-width="2"/><circle cx="40" cy="47.5" r="2.3" fill="#0f172a"/><circle cx="60" cy="47.5" r="2.3" fill="#0f172a"/><path d="M44 60 Q50 63 56 60" stroke="#0f172a" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`
    }
  ];

  // 5 distinct TA styles (no adjective labels, just clean names)
  const TA_OPTIONS = [
    {
      id: 'ta1', name: '陳助教',
      svg: `<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="92" height="92" rx="16" fill="#1e1b4b" stroke="#6366f1" stroke-width="2.5"/><path d="M20 58 Q20 18 50 18 Q80 18 80 58 L78 82 Q50 88 22 82 Z" fill="#1e1b4b"/><path d="M20 94 Q50 76 80 94 Z" fill="#4338ca"/><circle cx="50" cy="50" r="22" fill="#fce1cb" stroke="#0f172a" stroke-width="2"/><path d="M28 44 Q40 28 50 37 Q60 28 72 44 Q72 24 50 23 Q28 24 28 44 Z" fill="#0f172a"/><circle cx="41" cy="50" r="2.8" fill="#0f172a"/><circle cx="59" cy="50" r="2.8" fill="#0f172a"/><circle cx="42" cy="49" r="0.9" fill="#fff"/><circle cx="60" cy="49" r="0.9" fill="#fff"/><ellipse cx="34" cy="56" rx="3.5" ry="2" fill="#fda4af"/><ellipse cx="66" cy="56" rx="3.5" ry="2" fill="#fda4af"/><path d="M44 61 Q50 65 56 61" stroke="#0f172a" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`
    },
    {
      id: 'ta2', name: '蘇助教',
      svg: `<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="92" height="92" rx="16" fill="#4c1d2e" stroke="#fb7185" stroke-width="2.5"/><circle cx="23" cy="50" r="11" fill="#451a03"/><circle cx="77" cy="50" r="11" fill="#451a03"/><path d="M24 52 Q24 20 50 20 Q76 20 76 52 Z" fill="#451a03"/><path d="M20 94 Q50 76 80 94 Z" fill="#e11d48"/><circle cx="50" cy="51" r="22" fill="#ffedd5" stroke="#0f172a" stroke-width="2"/><path d="M28 45 Q40 31 50 39 Q60 31 72 45 Q72 24 50 23 Q28 24 28 45 Z" fill="#451a03"/><circle cx="41" cy="51" r="3.2" fill="#0f172a"/><circle cx="59" cy="51" r="3.2" fill="#0f172a"/><circle cx="42" cy="49.7" r="1.1" fill="#fff"/><circle cx="60" cy="49.7" r="1.1" fill="#fff"/><ellipse cx="34" cy="57" rx="4" ry="2.2" fill="#fda4af"/><ellipse cx="66" cy="57" rx="4" ry="2.2" fill="#fda4af"/><path d="M43 62 Q50 67 57 62" stroke="#0f172a" stroke-width="2.2" fill="#fda4af" stroke-linecap="round"/></svg>`
    },
    {
      id: 'ta3', name: '周助教',
      svg: `<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="92" height="92" rx="16" fill="#0c4a6e" stroke="#38bdf8" stroke-width="2.5"/><path d="M20 94 Q50 75 80 94 Z" fill="#0f172a"/><polygon points="44,80 56,80 50,90" fill="#e2e8f0"/><circle cx="50" cy="50" r="22" fill="#f5d0b5" stroke="#0f172a" stroke-width="2"/><path d="M26 48 Q26 19 50 18 Q74 19 74 48 Q62 32 50 38 Q38 32 26 48 Z" fill="#0f172a"/><path d="M36 46 L45 47" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><path d="M55 47 L64 46" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><circle cx="41" cy="51" r="2.5" fill="#0f172a"/><circle cx="59" cy="51" r="2.5" fill="#0f172a"/><path d="M45 62 Q51 64 56 60" stroke="#0f172a" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`
    },
    {
      id: 'ta4', name: '林助教',
      svg: `<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="92" height="92" rx="16" fill="#134e4a" stroke="#2dd4bf" stroke-width="2.5"/><path d="M22 56 Q22 20 50 20 Q78 20 78 56 L74 72 Q50 78 26 72 Z" fill="#1e293b"/><path d="M20 94 Q50 76 80 94 Z" fill="#0f766e"/><circle cx="50" cy="50" r="22" fill="#fce1cb" stroke="#0f172a" stroke-width="2"/><path d="M28 44 Q38 28 52 36 Q66 28 72 44 Q72 24 50 23 Q28 24 28 44 Z" fill="#1e293b"/><circle cx="41" cy="50" r="6" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="59" cy="50" r="6" fill="none" stroke="#0f172a" stroke-width="1.8"/><line x1="47" y1="50" x2="53" y2="50" stroke="#0f172a" stroke-width="1.8"/><circle cx="41" cy="50" r="2.3" fill="#0f172a"/><circle cx="59" cy="50" r="2.3" fill="#0f172a"/><path d="M44 61 Q50 64 56 61" stroke="#0f172a" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`
    },
    {
      id: 'ta5', name: '吳助教',
      svg: `<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="92" height="92" rx="16" fill="#312e81" stroke="#a78bfa" stroke-width="2.5"/><path d="M20 94 Q50 76 80 94 Z" fill="#f59e0b"/><circle cx="50" cy="51" r="22" fill="#f7d5bc" stroke="#0f172a" stroke-width="2"/><path d="M25 46 Q27 18 50 18 Q73 18 75 46 Q67 30 57 35 Q50 23 43 35 Q33 30 25 46 Z" fill="#1e293b"/><circle cx="41" cy="51" r="2.8" fill="#0f172a"/><circle cx="59" cy="51" r="2.8" fill="#0f172a"/><circle cx="42" cy="50" r="0.9" fill="#fff"/><circle cx="60" cy="50" r="0.9" fill="#fff"/><path d="M42 61 Q50 68 58 61" stroke="#0f172a" stroke-width="2.2" fill="none" stroke-linecap="round"/></svg>`
    }
  ];

  const STUDENT_AVATARS = [
    {
      id: 'st1', label: 'A',
      svg: `<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="92" height="92" rx="16" fill="#115e59" stroke="#14b8a6" stroke-width="2.5"/><path d="M20 94 Q50 76 80 94 Z" fill="#0f766e"/><circle cx="50" cy="50" r="22" fill="#f7d5bc" stroke="#0f172a" stroke-width="2"/><path d="M26 46 Q27 21 50 20 Q73 21 74 46 Q64 33 50 35 Q36 33 26 46 Z" fill="#1e293b"/><circle cx="41" cy="50" r="2.6" fill="#0f172a"/><circle cx="59" cy="50" r="2.6" fill="#0f172a"/><path d="M44 60 Q50 65 56 60" stroke="#0f172a" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`
    },
    {
      id: 'st2', label: 'B',
      svg: `<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="92" height="92" rx="16" fill="#3b0764" stroke="#c084fc" stroke-width="2.5"/><path d="M21 58 Q21 19 50 19 Q79 19 79 58 L77 80 Q50 86 23 80 Z" fill="#1e1b4b"/><path d="M20 94 Q50 76 80 94 Z" fill="#7e22ce"/><circle cx="50" cy="50" r="22" fill="#ffedd5" stroke="#0f172a" stroke-width="2"/><path d="M28 45 Q40 29 50 37 Q60 29 72 45 Q72 24 50 23 Q28 24 28 45 Z" fill="#1e1b4b"/><circle cx="41" cy="50" r="2.8" fill="#0f172a"/><circle cx="59" cy="50" r="2.8" fill="#0f172a"/><path d="M44 61 Q50 66 56 61" stroke="#0f172a" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`
    },
    {
      id: 'st3', label: 'C',
      svg: `<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="92" height="92" rx="16" fill="#1e3a8a" stroke="#60a5fa" stroke-width="2.5"/><path d="M20 94 Q50 76 80 94 Z" fill="#2563eb"/><circle cx="50" cy="50" r="22" fill="#f5d0b5" stroke="#0f172a" stroke-width="2"/><path d="M26 45 Q28 20 50 19 Q72 20 74 45 Q62 34 50 34 Q38 34 26 45 Z" fill="#0f172a"/><rect x="33" y="45" width="14" height="8" rx="2" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="53" y="45" width="14" height="8" rx="2" fill="none" stroke="#0f172a" stroke-width="1.8"/><line x1="47" y1="49" x2="53" y2="49" stroke="#0f172a" stroke-width="1.8"/><circle cx="40" cy="49" r="2.2" fill="#0f172a"/><circle cx="60" cy="49" r="2.2" fill="#0f172a"/><path d="M44 61 Q50 65 56 61" stroke="#0f172a" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`
    },
    {
      id: 'st4', label: 'D',
      svg: `<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="92" height="92" rx="16" fill="#7c2d12" stroke="#fb923c" stroke-width="2.5"/><path d="M20 94 Q50 76 80 94 Z" fill="#ea580c"/><circle cx="50" cy="51" r="22" fill="#ffedd5" stroke="#0f172a" stroke-width="2"/><path d="M24 44 Q50 16 76 44 Z" fill="#0f172a"/><rect x="24" y="39" width="52" height="6" rx="3" fill="#facc15"/><circle cx="41" cy="52" r="2.6" fill="#0f172a"/><circle cx="59" cy="52" r="2.6" fill="#0f172a"/><path d="M43 62 Q50 67 57 62" stroke="#0f172a" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`
    },
    {
      id: 'st5', label: 'E',
      svg: `<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="92" height="92" rx="16" fill="#064e3b" stroke="#34d399" stroke-width="2.5"/><path d="M20 94 Q50 76 80 94 Z" fill="#10b981"/><ellipse cx="50" cy="53" rx="25" ry="22" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/><polygon points="28,38 34,18 46,32" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/><polygon points="72,38 66,18 54,32" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/><circle cx="40" cy="51" r="3" fill="#0f172a"/><circle cx="60" cy="51" r="3" fill="#0f172a"/><path d="M45 60 Q50 65 55 60" stroke="#0f172a" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`
    }
  ];

  function loadCast() {
    const def = { profId: 'blazer', taId: 'ta1', taName: '陳助教', studentId: 'st1', studentName: '宇軒', studentNo: '', studentPhoto: '' };
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) return Object.assign(def, JSON.parse(raw));
    } catch (_) {}
    return def;
  }

  function saveCast(cfg) {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(cfg)); } catch (_) {}
    window.dispatchEvent(new CustomEvent('nlh:cast-updated', { detail: cfg }));
  }

  function renderAvatarHtml(role, cfg, size) {
    if (role === 'prof') {
      const item = PROF_OUTFITS.find(x => x.id === cfg.profId) || PROF_OUTFITS[0];
      return item.svg.replace('<svg ', `<svg width="${size}" height="${size}" style="display:block;flex-shrink:0;" `);
    }
    if (role === 'ta') {
      const item = TA_OPTIONS.find(x => x.id === cfg.taId) || TA_OPTIONS[0];
      return item.svg.replace('<svg ', `<svg width="${size}" height="${size}" style="display:block;flex-shrink:0;" `);
    }
    if (cfg.studentPhoto) {
      return `<img src="${cfg.studentPhoto}" alt="${cfg.studentName}" style="width:${size}px;height:${size}px;border-radius:14px;object-fit:cover;border:2.5px solid #14b8a6;display:block;flex-shrink:0;">`;
    }
    const item = STUDENT_AVATARS.find(x => x.id === cfg.studentId) || STUDENT_AVATARS[0];
    return item.svg.replace('<svg ', `<svg width="${size}" height="${size}" style="display:block;flex-shrink:0;" `);
  }

  function applyCastToDeck(cfg) {
    document.querySelectorAll('.cast-avatar[data-role]').forEach(el => {
      const role = el.getAttribute('data-role');
      const size = parseInt(el.getAttribute('data-size') || '76', 10);
      el.innerHTML = renderAvatarHtml(role, cfg, size);
    });
    const taLabel = (cfg.taName || '陳助教').trim();
    const stLabel = (cfg.studentName || '宇軒').trim();
    document.querySelectorAll('.cast-name[data-role]').forEach(el => {
      const role = el.getAttribute('data-role');
      if (role === 'prof') el.textContent = '薛教授';
      else if (role === 'ta') el.textContent = taLabel;
      else if (role === 'student') el.textContent = stLabel;
    });
  }

  // Build Cast Customizer Modal
  const backdrop = document.createElement('div');
  backdrop.className = 'py-modal-backdrop';
  backdrop.id = 'castModal';
  backdrop.innerHTML = `
    <div class="py-modal-card" style="max-width:680px;" role="dialog" aria-modal="true" aria-label="自訂課程角色">
      <div class="py-modal-head">
        <h3>🎭 自訂課程角色與姓名（自動記憶跨章節）</h3>
        <button type="button" class="py-modal-close" aria-label="關閉">✕</button>
      </div>
      <div class="py-modal-body" style="gap:14px;">
        <div class="cast-sec">
          <div class="cast-sec-title">1. 薛教授的裝扮</div>
          <div class="cast-grid" id="pickProf"></div>
        </div>
        <div class="cast-sec">
          <div class="cast-sec-title">2. 選擇助教（可自訂稱呼）</div>
          <div class="cast-grid" id="pickTa"></div>
          <div style="margin-top:8px;display:flex;align-items:center;gap:8px;">
            <label style="font-size:0.84rem;font-weight:700;">助教稱呼：</label>
            <input type="text" id="inputTaName" class="cast-input" maxlength="12" placeholder="例如：陳助教、小晴">
          </div>
        </div>
        <div class="cast-sec">
          <div class="cast-sec-title">3. 你自己的學號、姓名與頭像（顯示於章末閱讀證明）</div>
          <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;flex-wrap:wrap;">
            <label style="font-size:0.84rem;font-weight:800;color:#b91c1c;">學號*：</label>
            <input type="text" id="inputStudentNo" class="cast-input" maxlength="16" placeholder="例：D1234567" style="width:130px;font-family:'JetBrains Mono',monospace;font-weight:700;text-transform:uppercase;">
            <label style="font-size:0.84rem;font-weight:700;">姓名／小名：</label>
            <input type="text" id="inputStudentName" class="cast-input" maxlength="12" placeholder="輸入你的名字" style="width:120px;">
            <label class="tb-btn" style="cursor:pointer;font-size:0.78rem;">
              📷 上傳照片
              <input type="file" id="uploadStudentPhoto" accept="image/*" style="display:none;">
            </label>
            <button type="button" id="clearPhotoBtn" class="tb-btn" style="font-size:0.76rem;display:none;">移除照片</button>
          </div>
          <div class="cast-grid" id="pickStudent"></div>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;font-size:0.8rem;color:#64748b;">
          <span>💾 設定儲存在你的瀏覽器本機（localStorage），不需登入，跨章節自動保留！</span>
          <button type="button" id="castDoneBtn" class="tb-btn primary">完成套用</button>
        </div>
      </div>
    </div>
  `;
  document.body.appendChild(backdrop);

  let cfg = loadCast();
  const pickProf = backdrop.querySelector('#pickProf');
  const pickTa = backdrop.querySelector('#pickTa');
  const pickStudent = backdrop.querySelector('#pickStudent');
  const inputTaName = backdrop.querySelector('#inputTaName');
  const inputStudentNo = backdrop.querySelector('#inputStudentNo');
  const inputStudentName = backdrop.querySelector('#inputStudentName');
  const uploadInput = backdrop.querySelector('#uploadStudentPhoto');
  const clearPhotoBtn = backdrop.querySelector('#clearPhotoBtn');

  function renderPickerUI() {
    pickProf.innerHTML = PROF_OUTFITS.map(o => `
      <button type="button" class="cast-opt ${cfg.profId === o.id ? 'selected' : ''}" data-prof="${o.id}">
        ${o.svg.replace('<svg ', '<svg width="56" height="56" ')}
        <span>${o.label}</span>
      </button>`).join('');

    pickTa.innerHTML = TA_OPTIONS.map(o => `
      <button type="button" class="cast-opt ${cfg.taId === o.id ? 'selected' : ''}" data-ta="${o.id}">
        ${o.svg.replace('<svg ', '<svg width="56" height="56" ')}
        <span>${o.name}</span>
      </button>`).join('');

    pickStudent.innerHTML = STUDENT_AVATARS.map(o => `
      <button type="button" class="cast-opt ${!cfg.studentPhoto && cfg.studentId === o.id ? 'selected' : ''}" data-st="${o.id}">
        ${o.svg.replace('<svg ', '<svg width="56" height="56" ')}
      </button>`).join('');

    inputTaName.value = cfg.taName;
    if (inputStudentNo) {
      inputStudentNo.value = cfg.studentNo || '';
      const isLocked = !!(cfg.studentIdLocked || (window.OLearnCloud && window.OLearnCloud.isStudentIdLocked()));
      inputStudentNo.disabled = isLocked;
      inputStudentNo.title = isLocked ? '🔒 此學號已透過 Google 帳號鎖定，無法自行修改' : '';
      inputStudentNo.placeholder = isLocked ? '🔒 已由 Google 帳號鎖定' : '例：D1234567';
    }
    inputStudentName.value = cfg.studentName;
    clearPhotoBtn.style.display = cfg.studentPhoto ? 'inline-flex' : 'none';
  }

  function updateAndSync() {
    saveCast(cfg);
    applyCastToDeck(cfg);
    renderPickerUI();
    if (window.OLearnCloud && window.OLearnCloud.schedulePush) window.OLearnCloud.schedulePush();
  }

  pickProf.addEventListener('click', e => {
    const btn = e.target.closest('[data-prof]');
    if (!btn) return;
    cfg.profId = btn.getAttribute('data-prof');
    updateAndSync();
  });

  pickTa.addEventListener('click', e => {
    const btn = e.target.closest('[data-ta]');
    if (!btn) return;
    const id = btn.getAttribute('data-ta');
    cfg.taId = id;
    const found = TA_OPTIONS.find(x => x.id === id);
    if (found) cfg.taName = found.name;
    updateAndSync();
  });

  pickStudent.addEventListener('click', e => {
    const btn = e.target.closest('[data-st]');
    if (!btn) return;
    cfg.studentId = btn.getAttribute('data-st');
    cfg.studentPhoto = '';
    updateAndSync();
  });

  inputTaName.addEventListener('input', () => {
    cfg.taName = inputTaName.value.trim() || '陳助教';
    saveCast(cfg);
    applyCastToDeck(cfg);
  });

  if (inputStudentNo) {
    inputStudentNo.addEventListener('input', () => {
      if (cfg.studentIdLocked || (window.OLearnCloud && window.OLearnCloud.isStudentIdLocked())) {
        inputStudentNo.value = cfg.studentNo || '';
        return;
      }
      cfg.studentNo = inputStudentNo.value.trim().toUpperCase();
      saveCast(cfg);
      if (window.OLearnCloud && window.OLearnCloud.schedulePush) window.OLearnCloud.schedulePush();
    });
  }

  window.addEventListener('olearn-cloud-synced', () => {
    cfg = loadCast();
    applyCastToDeck(cfg);
    renderPickerUI();
  });

  inputStudentName.addEventListener('input', () => {
    cfg.studentName = inputStudentName.value.trim() || '宇軒';
    saveCast(cfg);
    applyCastToDeck(cfg);
  });

  uploadInput.addEventListener('change', () => {
    const file = uploadInput.files && uploadInput.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = ev => {
      const img = new Image();
      img.onload = () => {
        // Resize to crisp 128x128 square JPEG (~6KB) so localStorage stays tiny
        const c = document.createElement('canvas');
        c.width = 128; c.height = 128;
        const ctx = c.getContext('2d');
        const minSide = Math.min(img.width, img.height);
        const sx = (img.width - minSide) / 2;
        const sy = (img.height - minSide) / 2;
        ctx.drawImage(img, sx, sy, minSide, minSide, 0, 0, 128, 128);
        cfg.studentPhoto = c.toDataURL('image/jpeg', 0.82);
        updateAndSync();
      };
      img.src = ev.target.result;
    };
    reader.readAsDataURL(file);
  });

  clearPhotoBtn.addEventListener('click', () => {
    cfg.studentPhoto = '';
    uploadInput.value = '';
    updateAndSync();
  });

  function openCastModal() {
    renderPickerUI();
    backdrop.classList.add('open');
  }
  function closeCastModal() { backdrop.classList.remove('open'); }

  backdrop.querySelector('.py-modal-close').addEventListener('click', closeCastModal);
  backdrop.querySelector('#castDoneBtn').addEventListener('click', closeCastModal);
  backdrop.addEventListener('click', e => { if (e.target === backdrop) closeCastModal(); });

  document.addEventListener('click', e => {
    if (e.target.closest('[data-open-cast]')) {
      e.stopPropagation();
      openCastModal();
    }
  });

  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && backdrop.classList.contains('open')) {
      e.stopImmediatePropagation();
      closeCastModal();
    }
  }, true);

  // Add compact "🎭 角色" button in topbar
  const topbarRight = document.querySelector('.topbar-right');
  const counterRef = document.getElementById('slideCounter');
  if (topbarRight) {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'tb-btn';
    btn.textContent = '🎭 角色';
    btn.title = '自訂薛教授裝扮、助教與你的頭像姓名';
    btn.addEventListener('click', openCastModal);
    topbarRight.insertBefore(btn, counterRef || null);
  }

  // Expose helper API for Reading Certificate & other widgets
  window.NLH_CAST = {
    get: () => loadCast(),
    renderAvatar: (role, size) => renderAvatarHtml(role, loadCast(), size || 72),
    open: openCastModal
  };

  // Initial render across all slides
  applyCastToDeck(cfg);
})();
