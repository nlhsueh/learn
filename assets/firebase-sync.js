/* oLearn Firebase Cloud Sync (Google Sign-In + Locked Student ID + Cross-Browser Progress Sync) */
(function () {
  if (window.OLearnCloud) return;

  const FIREBASE_CONFIG = {
    projectId: 'olearn-nlh',
    appId: '1:31525792922:web:7b9a319374fe2ded164323',
    storageBucket: 'olearn-nlh.firebasestorage.app',
    apiKey: 'AIzaSyAKKao2IeHzR4K23fmLwckgh-Pfi2GxTI8',
    authDomain: 'olearn-nlh.firebaseapp.com',
    messagingSenderId: '31525792922'
  };

  const SDK_VER = '11.6.1';
  const CAST_KEY = 'nlh_py_cast_v1';
  const PY_PROGRESS_KEY = 'nlh_py_chapter_progress_v1';
  const INTERACT_PREFIX = 'nlh_py_interact_v1_';

  let sdkPromise = null;
  let fb = null; // { app, auth, db, mods }
  let currentUser = null;
  let cloudProfile = null; // { studentId, studentName, studentIdLocked, ... }
  let syncStatus = 'idle'; // idle | syncing | synced | error
  let pushTimer = null;
  let stylesInjected = false;
  let bindModalEl = null;
  const mountedContainers = new Set();

  function injectStyles() {
    if (stylesInjected) return;
    stylesInjected = true;
    const style = document.createElement('style');
    style.id = 'olearn-cloud-styles';
    style.textContent = `
      .olc-bar {
        display: inline-flex; align-items: center; gap: 6px; flex-wrap: wrap;
        font-family: 'Noto Sans TC', system-ui, sans-serif;
      }
      .olc-btn {
        font-family: inherit; cursor: pointer;
        display: inline-flex; align-items: center; gap: 5px;
        padding: 4px 10px; border-radius: 8px;
        font-size: 0.78rem; font-weight: 800; line-height: 1.2;
        border: 1.8px solid #1e293b; background: #ffffff; color: #1e293b;
        box-shadow: 2px 2px 0 #1e293b;
        transition: transform 0.1s ease, background 0.12s ease;
        white-space: nowrap;
      }
      .olc-btn:hover { background: #fef9c3; transform: translate(-1px, -1px); }
      .olc-btn.primary { background: #2563eb; color: #ffffff; border-color: #1e293b; }
      .olc-btn.primary:hover { background: #1d4ed8; }
      .olc-btn.warn { background: #f59e0b; color: #1e293b; border-color: #1e293b; }
      .olc-btn.warn:hover { background: #fbbf24; }
      .olc-btn.ghost { background: #f1f5f9; color: #475569; box-shadow: none; border-color: #cbd5e1; }
      .olc-btn.ghost:hover { background: #e2e8f0; color: #1e293b; transform: none; }
      .olc-pill {
        display: inline-flex; align-items: center; gap: 5px;
        padding: 3px 9px; border-radius: 999px;
        font-size: 0.76rem; font-weight: 800;
        background: #ecfdf5; color: #065f46; border: 1.5px solid #10b981;
        white-space: nowrap;
      }
      .olc-pill.syncing { background: #eff6ff; color: #1d4ed8; border-color: #60a5fa; }
      .olc-pill.err { background: #fef2f2; color: #b91c1c; border-color: #f87171; }
      .olc-avatar {
        width: 22px; height: 22px; border-radius: 50%;
        border: 1.5px solid #1e293b; object-fit: cover; flex-shrink: 0;
      }
      .olc-index-banner {
        display: flex; align-items: center; justify-content: space-between;
        gap: 0.75rem; flex-wrap: wrap;
        background: #ffffff; border: 2px solid #1e293b; border-radius: 12px;
        padding: 0.72rem 1rem; margin-bottom: 1rem;
        box-shadow: 4px 4px 0 #1e293b;
      }
      .olc-index-info {
        display: flex; align-items: center; gap: 0.55rem; flex-wrap: wrap;
        font-size: 0.88rem; font-weight: 700; color: #1e293b;
      }
      .olc-backdrop {
        position: fixed; inset: 0; z-index: 10050;
        background: rgba(15, 23, 42, 0.58); backdrop-filter: blur(4px);
        display: none; align-items: center; justify-content: center; padding: 1rem;
      }
      .olc-backdrop.open { display: flex; }
      .olc-modal {
        width: min(440px, 94vw); background: #fffdf7; color: #1e293b;
        border: 2.5px solid #1e293b; border-radius: 16px;
        box-shadow: 6px 6px 0 #1e293b; padding: 1.25rem 1.35rem;
        font-family: 'Noto Sans TC', system-ui, sans-serif;
      }
      .olc-modal h3 { margin: 0 0 0.45rem; font-size: 1.12rem; font-weight: 900; }
      .olc-modal p { margin: 0 0 0.85rem; font-size: 0.86rem; line-height: 1.55; color: #475569; }
      .olc-field { display: flex; flex-direction: column; gap: 0.3rem; margin-bottom: 0.75rem; }
      .olc-field label { font-size: 0.82rem; font-weight: 800; color: #334155; }
      .olc-field input {
        font-family: inherit; font-size: 0.94rem; font-weight: 700;
        padding: 0.5rem 0.7rem; border-radius: 9px;
        border: 2px solid #1e293b; background: #ffffff; color: #0f172a;
      }
      .olc-err {
        font-size: 0.82rem; font-weight: 700; color: #dc2626;
        margin-bottom: 0.65rem; min-height: 1.1em;
      }
      .olc-modal-actions { display: flex; justify-content: flex-end; gap: 0.5rem; margin-top: 0.4rem; }
      body.dark-mode .olc-btn { background: #1e293b; color: #f8fafc; border-color: #64748b; box-shadow: 2px 2px 0 #020617; }
      body.dark-mode .olc-btn.primary { background: #2563eb; color: #ffffff; }
      body.dark-mode .olc-btn.warn { background: #d97706; color: #ffffff; }
      body.dark-mode .olc-btn.ghost { background: #0f172a; color: #cbd5e1; border-color: #334155; }
      body.dark-mode .olc-modal { background: #0f172a; color: #f1f5f9; border-color: #64748b; }
      body.dark-mode .olc-modal p { color: #cbd5e1; }
      body.dark-mode .olc-field label { color: #e2e8f0; }
      body.dark-mode .olc-field input { background: #1e293b; color: #f8fafc; border-color: #64748b; }
    `;
    document.head.appendChild(style);
  }

  function loadSdk() {
    if (sdkPromise) return sdkPromise;
    sdkPromise = (async () => {
      const [appMod, authMod, fsMod] = await Promise.all([
        import(`https://www.gstatic.com/firebasejs/${SDK_VER}/firebase-app.js`),
        import(`https://www.gstatic.com/firebasejs/${SDK_VER}/firebase-auth.js`),
        import(`https://www.gstatic.com/firebasejs/${SDK_VER}/firebase-firestore.js`)
      ]);
      const app = appMod.getApps().length ? appMod.getApps()[0] : appMod.initializeApp(FIREBASE_CONFIG);
      const auth = authMod.getAuth(app);
      const db = fsMod.getFirestore(app);
      fb = { app, auth, db, appMod, authMod, fsMod };
      return fb;
    })();
    return sdkPromise;
  }

  function readLocalCast() {
    try {
      const raw = JSON.parse(localStorage.getItem(CAST_KEY) || '{}');
      return raw && typeof raw === 'object' ? raw : {};
    } catch (_) {
      return {};
    }
  }

  function writeLocalCast(next) {
    try { localStorage.setItem(CAST_KEY, JSON.stringify(next)); } catch (_) {}
  }

  function collectLocalSnapshot() {
    const interactions = {};
    try {
      for (let i = 0; i < localStorage.length; i++) {
        const k = localStorage.key(i);
        if (!k || !k.startsWith(INTERACT_PREFIX)) continue;
        const fname = k.slice(INTERACT_PREFIX.length);
        if (!fname || !fname.endsWith('.html')) continue;
        const arr = JSON.parse(localStorage.getItem(k) || '[]');
        if (Array.isArray(arr) && arr.length > 0) {
          interactions[fname] = Array.from(new Set(arr.filter(x => typeof x === 'string'))).slice(0, 400);
        }
      }
    } catch (_) {}

    let chapters = {};
    try {
      const raw = JSON.parse(localStorage.getItem(PY_PROGRESS_KEY) || '{}');
      if (raw && typeof raw === 'object') chapters = raw;
    } catch (_) {}

    const cast = readLocalCast();
    return { interactions, chapters, cast };
  }

  function mergeCloudIntoLocal(cloudData) {
    if (!cloudData || typeof cloudData !== 'object') return false;
    let changed = false;

    // 1. Union merge interactions per chapter
    if (cloudData.interactions && typeof cloudData.interactions === 'object') {
      Object.entries(cloudData.interactions).forEach(([fname, cloudArr]) => {
        if (!Array.isArray(cloudArr)) return;
        const key = INTERACT_PREFIX + fname;
        let localArr = [];
        try { localArr = JSON.parse(localStorage.getItem(key) || '[]'); } catch (_) {}
        if (!Array.isArray(localArr)) localArr = [];
        const merged = Array.from(new Set([...localArr, ...cloudArr.filter(x => typeof x === 'string')]));
        if (merged.length !== localArr.length) {
          try { localStorage.setItem(key, JSON.stringify(merged)); } catch (_) {}
          changed = true;
        }
      });
    }

    // 2. Merge chapter progress summaries (keep higher progress / score)
    if (cloudData.chapters && typeof cloudData.chapters === 'object') {
      let localMap = {};
      try { localMap = JSON.parse(localStorage.getItem(PY_PROGRESS_KEY) || '{}'); } catch (_) {}
      if (!localMap || typeof localMap !== 'object') localMap = {};
      Object.entries(cloudData.chapters).forEach(([fname, cRec]) => {
        if (!cRec || typeof cRec !== 'object') return;
        const lRec = localMap[fname];
        const cScore = Number(cRec.score100 || 0);
        const lScore = lRec ? Number(lRec.score100 || 0) : -1;
        const cDone = Number(cRec.doneTotal || 0);
        const lDone = lRec ? Number(lRec.doneTotal || 0) : -1;
        const maxStudySec = Math.max(Number(cRec.totalStudySec || 0), Number((lRec && lRec.totalStudySec) || 0));
        if (!lRec || cDone > lDone || (cDone === lDone && cScore > lScore)) {
          localMap[fname] = Object.assign({}, cRec, { totalStudySec: maxStudySec });
          changed = true;
        } else if (lRec && maxStudySec > Number(lRec.totalStudySec || 0)) {
          localMap[fname] = Object.assign({}, lRec, { totalStudySec: maxStudySec });
          changed = true;
        }
      });
      if (changed) {
        try { localStorage.setItem(PY_PROGRESS_KEY, JSON.stringify(localMap)); } catch (_) {}
      }
    }

    // 3. Merge cast & locked studentId
    const localCast = readLocalCast();
    const nextCast = Object.assign({}, cloudData.cast && typeof cloudData.cast === 'object' ? cloudData.cast : {}, localCast);
    if (cloudData.studentIdLocked && cloudData.studentId) {
      nextCast.studentNo = String(cloudData.studentId).toUpperCase();
      if (cloudData.studentName) nextCast.studentName = String(cloudData.studentName);
      nextCast.studentIdLocked = true;
      changed = true;
    } else if (cloudData.studentName && !nextCast.studentName) {
      nextCast.studentName = String(cloudData.studentName);
      changed = true;
    }
    writeLocalCast(nextCast);
    return changed;
  }

  function buildUserPayload(user, existingProfile) {
    const snap = collectLocalSnapshot();
    const locked = !!(existingProfile && existingProfile.studentIdLocked && existingProfile.studentId);
    const payload = {
      email: String(user.email || '').slice(0, 120),
      displayName: String(user.displayName || '').slice(0, 60),
      photoURL: String(user.photoURL || '').slice(0, 500),
      studentName: String((locked && existingProfile.studentName) || snap.cast.studentName || user.displayName || '').slice(0, 40),
      cast: sanitizeCast(snap.cast),
      chapters: snap.chapters,
      interactions: snap.interactions,
      updatedAt: Date.now()
    };
    if (locked) {
      payload.studentId = String(existingProfile.studentId).toUpperCase();
      payload.studentIdLocked = true;
    } else {
      payload.studentId = '';
      payload.studentIdLocked = false;
    }
    return payload;
  }

  function sanitizeCast(cast) {
    const out = {};
    if (!cast || typeof cast !== 'object') return out;
    const allowed = ['profId', 'taId', 'taName', 'studentId', 'studentName', 'studentNo', 'studentIdLocked'];
    allowed.forEach((k) => {
      if (cast[k] !== undefined && cast[k] !== null) out[k] = cast[k];
    });
    return out;
  }

  function emitSynced(reason) {
    renderAllBars();
    window.dispatchEvent(new CustomEvent('olearn-cloud-synced', {
      detail: { user: currentUser, profile: cloudProfile, status: syncStatus, reason }
    }));
    if (window.NLearnStudy && typeof window.NLearnStudy.refresh === 'function') {
      window.NLearnStudy.refresh();
    }
  }

  async function pullAndMerge(user) {
    if (!fb || !user) return;
    syncStatus = 'syncing';
    renderAllBars();
    try {
      const { doc, getDoc, setDoc } = fb.fsMod;
      const uRef = doc(fb.db, 'users', user.uid);
      const snap = await getDoc(uRef);
      if (snap.exists()) {
        const data = snap.data();
        cloudProfile = {
          studentId: data.studentId || '',
          studentName: data.studentName || '',
          studentIdLocked: !!data.studentIdLocked
        };
        mergeCloudIntoLocal(data);
        // Push merged union back so cloud also gets any local progress made before login
        const payload = buildUserPayload(user, cloudProfile);
        await setDoc(uRef, payload, { merge: true });
      } else {
        cloudProfile = { studentId: '', studentName: user.displayName || '', studentIdLocked: false };
        const payload = buildUserPayload(user, cloudProfile);
        payload.createdAt = Date.now();
        await setDoc(uRef, payload);
      }
      syncStatus = 'synced';
      emitSynced('pull');
    } catch (err) {
      console.warn('[OLearnCloud] sync error:', err);
      syncStatus = 'error';
      renderAllBars();
    }
  }

  async function pushNow() {
    if (!fb || !currentUser) return;
    syncStatus = 'syncing';
    renderAllBars();
    try {
      const { doc, setDoc } = fb.fsMod;
      const uRef = doc(fb.db, 'users', currentUser.uid);
      const payload = buildUserPayload(currentUser, cloudProfile);
      await setDoc(uRef, payload, { merge: true });
      syncStatus = 'synced';
      renderAllBars();
    } catch (err) {
      console.warn('[OLearnCloud] push error:', err);
      syncStatus = 'error';
      renderAllBars();
    }
  }

  function schedulePush(immediate) {
    if (!currentUser) return;
    if (pushTimer) clearTimeout(pushTimer);
    if (immediate) {
      pushNow();
      return;
    }
    pushTimer = setTimeout(() => { pushNow(); }, 3000);
  }

  async function signInWithGoogle() {
    const sdk = await loadSdk();
    const { GoogleAuthProvider, signInWithPopup } = sdk.authMod;
    const provider = new GoogleAuthProvider();
    provider.setCustomParameters({ prompt: 'select_account' });
    try {
      const res = await signInWithPopup(sdk.auth, provider);
      if (res && res.user) {
        currentUser = res.user;
        await pullAndMerge(res.user);
        if (!cloudProfile || !cloudProfile.studentIdLocked) {
          openBindModal();
        }
      }
    } catch (err) {
      const code = err && err.code ? err.code : '';
      if (code === 'auth/popup-closed-by-user' || code === 'auth/cancelled-popup-request') return;
      if (code === 'auth/unauthorized-domain') {
        alert('目前網域尚未加入 Firebase 授權網域（Authorized Domains），請聯絡老師於 Firebase Console 新增網域。');
      } else {
        alert('Google 登入失敗：' + (err.message || code || '請稍後再試'));
      }
    }
  }

  async function signOutUser() {
    if (!fb) return;
    if (pushTimer) { clearTimeout(pushTimer); await pushNow(); }
    await fb.authMod.signOut(fb.auth);
    currentUser = null;
    cloudProfile = null;
    syncStatus = 'idle';
    // Clear locked flag locally on sign-out so another user on shared lab PC isn't stuck with previous ID
    const cast = readLocalCast();
    if (cast.studentIdLocked) {
      delete cast.studentIdLocked;
      writeLocalCast(cast);
    }
    emitSynced('signout');
  }

  async function bindStudentId(rawId, rawName) {
    if (!fb || !currentUser) throw new Error('請先使用 Google 帳號登入。');
    if (cloudProfile && cloudProfile.studentIdLocked && cloudProfile.studentId) {
      throw new Error(`您的帳號已鎖定學號 ${cloudProfile.studentId}，無法自行修改。`);
    }
    const sid = String(rawId || '').trim().toUpperCase();
    const sname = String(rawName || '').trim();
    if (!/^[A-Z0-9_-]{3,24}$/.test(sid)) {
      throw new Error('學號格式須為 3–24 碼英數字（例如 D1234567）。');
    }
    if (!sname || sname.length > 40) {
      throw new Error('請輸入姓名（1–40 字）。');
    }

    const { doc, getDoc, writeBatch } = fb.fsMod;
    const idRef = doc(fb.db, 'student_ids', sid);
    const existing = await getDoc(idRef);
    if (existing.exists() && existing.data().uid !== currentUser.uid) {
      throw new Error(`學號 ${sid} 已被其他 Google 帳號綁定！若為本人誤綁，請聯絡老師後台解鎖。`);
    }

    const uRef = doc(fb.db, 'users', currentUser.uid);
    const nextProfile = { studentId: sid, studentName: sname, studentIdLocked: true };
    const payload = buildUserPayload(currentUser, nextProfile);
    payload.studentId = sid;
    payload.studentName = sname;
    payload.studentIdLocked = true;
    payload.cast = Object.assign({}, payload.cast, { studentNo: sid, studentName: sname, studentIdLocked: true });

    const batch = writeBatch(fb.db);
    if (!existing.exists()) {
      batch.set(idRef, {
        uid: currentUser.uid,
        email: String(currentUser.email || '').slice(0, 120),
        studentName: sname,
        lockedAt: Date.now()
      });
    }
    batch.set(uRef, payload, { merge: true });
    await batch.commit();

    cloudProfile = nextProfile;
    const cast = readLocalCast();
    cast.studentNo = sid;
    cast.studentName = sname;
    cast.studentIdLocked = true;
    writeLocalCast(cast);

    syncStatus = 'synced';
    emitSynced('bind');
    return nextProfile;
  }

  function ensureBindModal() {
    if (bindModalEl) return bindModalEl;
    injectStyles();
    const bd = document.createElement('div');
    bd.className = 'olc-backdrop';
    bd.innerHTML = `
      <div class="olc-modal" role="dialog" aria-modal="true" aria-label="綁定並鎖定學號">
        <h3>🔒 綁定學號（跨裝置同步與證書認證）</h3>
        <p>每個 Google 帳號僅能綁定<strong>一次</strong>學號，送出後將<strong>永久鎖定不可自行修改</strong>，且同一學號無法被其他帳號重複綁定。請仔細確認後送出！</p>
        <div class="olc-field">
          <label for="olcInputId">學號（英文自動大寫，例：D1234567）</label>
          <input id="olcInputId" type="text" maxlength="24" autocomplete="off" placeholder="例：D1234567">
        </div>
        <div class="olc-field">
          <label for="olcInputName">顯示姓名（將印於學習證書）</label>
          <input id="olcInputName" type="text" maxlength="40" autocomplete="off" placeholder="例：王小明">
        </div>
        <div class="olc-err" id="olcBindErr"></div>
        <div class="olc-modal-actions">
          <button type="button" class="olc-btn ghost" id="olcBindCancel">稍後再填</button>
          <button type="button" class="olc-btn primary" id="olcBindSubmit">🔒 確認綁定並鎖定</button>
        </div>
      </div>
    `;
    document.body.appendChild(bd);

    const idInput = bd.querySelector('#olcInputId');
    const nameInput = bd.querySelector('#olcInputName');
    const errEl = bd.querySelector('#olcBindErr');
    const cancelBtn = bd.querySelector('#olcBindCancel');
    const submitBtn = bd.querySelector('#olcBindSubmit');

    cancelBtn.addEventListener('click', () => bd.classList.remove('open'));
    bd.addEventListener('click', (e) => { if (e.target === bd) bd.classList.remove('open'); });
    submitBtn.addEventListener('click', async () => {
      errEl.textContent = '';
      submitBtn.disabled = true;
      submitBtn.textContent = '驗證鎖定中…';
      try {
        await bindStudentId(idInput.value, nameInput.value);
        bd.classList.remove('open');
      } catch (e) {
        errEl.textContent = e.message || '綁定失敗，請再試一次。';
      } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = '🔒 確認綁定並鎖定';
      }
    });

    bindModalEl = bd;
    return bd;
  }

  function openBindModal() {
    const bd = ensureBindModal();
    const cast = readLocalCast();
    bd.querySelector('#olcInputId').value = (cast.studentNo || '').toUpperCase();
    bd.querySelector('#olcInputName').value = cast.studentName || (currentUser && currentUser.displayName) || '';
    bd.querySelector('#olcBindErr').textContent = '';
    bd.classList.add('open');
  }

  function renderBar(el) {
    const mode = el.getAttribute('data-olc-mode') || 'compact';
    if (!currentUser) {
      if (mode === 'banner') {
        el.innerHTML = `
          <div class="olc-index-banner">
            <div class="olc-index-info">
              <span>☁️ <strong>雲端跨瀏覽器同步</strong>：使用 Google 帳號登入並綁定學號，即可跨電腦／手機自動同步全部 12 章學習進度與徽章！</span>
            </div>
            <div class="olc-bar">
              <button type="button" class="olc-btn primary" data-olc-signin>🔑 Google 登入同步</button>
            </div>
          </div>
        `;
      } else {
        el.innerHTML = `<button type="button" class="olc-btn primary" data-olc-signin title="使用 Google 登入以跨瀏覽器同步學習進度">☁️ 登入同步</button>`;
      }
      return;
    }

    const photo = currentUser.photoURL ? `<img class="olc-avatar" src="${currentUser.photoURL}" alt="">` : '';
    const locked = !!(cloudProfile && cloudProfile.studentIdLocked && cloudProfile.studentId);
    const idLabel = locked
      ? `🔒 ${cloudProfile.studentId}${cloudProfile.studentName ? ' ' + cloudProfile.studentName : ''}`
      : (currentUser.email || '已登入');
    const stCls = syncStatus === 'syncing' ? ' syncing' : (syncStatus === 'error' ? ' err' : '');
    const stTxt = syncStatus === 'syncing' ? '同步中…' : (syncStatus === 'error' ? '同步異常' : '☁️ 已同步');

    if (mode === 'banner') {
      el.innerHTML = `
        <div class="olc-index-banner">
          <div class="olc-index-info">
            ${photo}
            <span>${idLabel}</span>
            <span class="olc-pill${stCls}">${stTxt}</span>
          </div>
          <div class="olc-bar">
            ${locked ? '' : '<button type="button" class="olc-btn warn" data-olc-bind>🔒 綁定學號</button>'}
            <button type="button" class="olc-btn" data-olc-syncnow title="立即與雲端同步">🔄 立即同步</button>
            <button type="button" class="olc-btn ghost" data-olc-signout>登出</button>
          </div>
        </div>
      `;
    } else {
      el.innerHTML = `
        <span class="olc-bar">
          ${locked
            ? `<span class="olc-pill${stCls}" title="${currentUser.email || ''} · ${stTxt}">${photo} ${cloudProfile.studentId}</span>`
            : `<button type="button" class="olc-btn warn" data-olc-bind title="點擊綁定並鎖定學號">${photo} 🔒 綁定學號</button>`}
          <button type="button" class="olc-btn ghost" data-olc-signout title="登出 Google 帳號">登出</button>
        </span>
      `;
    }
  }

  function renderAllBars() {
    mountedContainers.forEach((el) => {
      if (document.body.contains(el)) renderBar(el);
    });
  }

  document.addEventListener('click', (e) => {
    if (e.target.closest('[data-olc-signin]')) {
      e.preventDefault();
      e.stopPropagation();
      signInWithGoogle();
    } else if (e.target.closest('[data-olc-signout]')) {
      e.preventDefault();
      e.stopPropagation();
      signOutUser();
    } else if (e.target.closest('[data-olc-bind]')) {
      e.preventDefault();
      e.stopPropagation();
      openBindModal();
    } else if (e.target.closest('[data-olc-syncnow]')) {
      e.preventDefault();
      e.stopPropagation();
      if (currentUser) pullAndMerge(currentUser);
    }
  });

  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'hidden' && currentUser && pushTimer) {
      clearTimeout(pushTimer);
      pushNow();
    }
  });

  let initialized = false;
  function initAuthListener() {
    if (initialized) return;
    initialized = true;
    injectStyles();
    loadSdk().then((sdk) => {
      sdk.authMod.onAuthStateChanged(sdk.auth, (user) => {
        currentUser = user || null;
        if (user) {
          pullAndMerge(user);
        } else {
          cloudProfile = null;
          syncStatus = 'idle';
          renderAllBars();
        }
      });
    }).catch((err) => {
      console.warn('[OLearnCloud] SDK load failed:', err);
    });
  }

  window.OLearnCloud = {
    mount(elOrSelector, mode) {
      injectStyles();
      const el = typeof elOrSelector === 'string' ? document.querySelector(elOrSelector) : elOrSelector;
      if (!el) return;
      el.setAttribute('data-olc-mode', mode || 'compact');
      mountedContainers.add(el);
      renderBar(el);
      initAuthListener();
    },
    schedulePush,
    pushNow,
    signIn: signInWithGoogle,
    signOut: signOutUser,
    openBindModal,
    isSignedIn: () => !!currentUser,
    isStudentIdLocked: () => !!(cloudProfile && cloudProfile.studentIdLocked && cloudProfile.studentId),
    getProfile: () => cloudProfile
  };
})();
