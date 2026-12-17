#!/usr/bin/env python3
"""Local 1-Click Taiwanese Hokkien Recording Studio for oLearn/Taiwanese.

Run: python3 Taiwanese/scripts/tw_record_studio.py
Open: http://localhost:8765
"""
from __future__ import annotations

import http.server
import json
import pathlib
import re
import socketserver
import subprocess
import tempfile
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIO_DIR = ROOT / "audio" / "food"
IMG_DIR = ROOT / "images" / "food"
PORT = 8765

ITEMS = [
    {"slug": "rice", "zhWord": "白飯", "zhSent": "這碗白飯很香。", "twWord": "白飯", "tailo": "pe̍h-pn̄g", "twSent": "這碗白飯足芳。", "twSentTailo": "Tsit uánn pe̍h-pn̄g tsiok phang."},
    {"slug": "noodles", "zhWord": "麵條", "zhSent": "我今天中午吃湯麵。", "twWord": "麵", "tailo": "mī", "twSent": "我今仔日中晝食湯麵。", "twSentTailo": "Guá kin-á-ji̍t tiong-tàu tsia̍h thng-mī."},
    {"slug": "egg", "zhWord": "雞蛋", "zhSent": "早上吃一顆荷包蛋。", "twWord": "雞卵", "tailo": "ke-nn̄g", "twSent": "透早食一粒荷包卵。", "twSentTailo": "Thàu-tsá tsia̍h tsi̍t lia̍p hô-pau-nn̄g."},
    {"slug": "vegetables", "zhWord": "青菜", "zhSent": "每天都要多吃青菜。", "twWord": "青菜", "tailo": "tshenn-tshài", "twSent": "逐工攏愛加食青菜。", "twSentTailo": "Ta̍k-kang lóng ài ke tsia̍h tshenn-tshài."},
    {"slug": "fish", "zhWord": "魚肉", "zhSent": "這條魚很新鮮。", "twWord": "魚", "tailo": "hî", "twSent": "這尾魚足鮮。", "twSentTailo": "Tsit bué hî tsiok tshinn."},
    {"slug": "pork", "zhWord": "豬肉", "zhSent": "這盤滷豬肉很好吃。", "twWord": "豬肉", "tailo": "ti-bah", "twSent": "這盤滷豬肉足好食。", "twSentTailo": "Tsit puânn lóo ti-bah tsiok hó-tsia̍h."},
    {"slug": "soup", "zhWord": "熱湯", "zhSent": "天冷喝一碗熱湯。", "twWord": "湯", "tailo": "thng", "twSent": "天冷啉一碗燒湯。", "twSentTailo": "Thinn líng lim tsi̍t uánn sio-thng."},
    {"slug": "apple", "zhWord": "蘋果", "zhSent": "這顆紅蘋果很甜。", "twWord": "蘋果", "tailo": "phōng-kó", "twSent": "這粒紅蘋果足甜。", "twSentTailo": "Tsit lia̍p âng phōng-kó tsiok tinn."},
    {"slug": "banana", "zhWord": "香蕉", "zhSent": "台灣香蕉又香又甜。", "twWord": "弓蕉", "tailo": "king-tsio", "twSent": "臺灣弓蕉閣芳閣甜。", "twSentTailo": "Tâi-uân king-tsio koh phang koh tinn."},
    {"slug": "watermelon", "zhWord": "西瓜", "zhSent": "夏天吃西瓜最清涼。", "twWord": "西瓜", "tailo": "si-kue", "twSent": "熱天食西瓜上涼。", "twSentTailo": "Jua̍h-thinn tsia̍h si-kue siōng liâng."},
    {"slug": "tea", "zhWord": "茶", "zhSent": "來泡一壺熱茶喝。", "twWord": "茶", "tailo": "tê", "twSent": "來泡一鈷燒茶啉。", "twSentTailo": "Lâi phàu tsi̍t kóo sio-tê lim."},
    {"slug": "water", "zhWord": "開水", "zhSent": "記得每天多喝溫開水。", "twWord": "白滾水", "tailo": "pe̍h-kún-tsuí", "twSent": "會記得逐工加啉燒滾水。", "twSentTailo": "Ē-kì-tit ta̍k-kang ke lim sio-kún-tsuí."},
]

HTML_PAGE = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>🎙️ 台語一鍵錄音室｜單元 01：日常食物</title>
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0; font-family: 'Noto Sans TC', 'PingFang TC', sans-serif;
      background: #faf6ee; color: #1c1917; min-height: 100vh;
      display: flex; flex-direction: column; align-items: center; padding: 20px;
    }
    .wrap {
      width: min(860px, 96vw); background: #fff; border: 3px solid #1c1917;
      border-radius: 22px; box-shadow: 7px 7px 0 rgba(28,25,23,0.14);
      padding: 22px 26px; display: flex; flex-direction: column; gap: 16px;
    }
    .head { display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; }
    .head h1 { margin: 0; font-size: 1.45rem; color: #c2410c; }
    .mode-bar { display: flex; gap: 8px; flex-wrap: wrap; }
    .pill {
      padding: 7px 14px; border-radius: 999px; border: 2px solid #1c1917;
      background: #fff; font-weight: 800; cursor: pointer; font-size: 0.92rem;
    }
    .pill.active { background: #fef08a; }
    .card {
      display: grid; grid-template-columns: 220px 1fr; gap: 20px; align-items: center;
      background: #fffaf0; border: 2.5px solid #e7e5e4; border-radius: 18px; padding: 18px;
    }
    .card img {
      width: 220px; height: 220px; object-fit: cover; border-radius: 14px; border: 2px solid #1c1917;
    }
    .meta { font-size: 1.05rem; font-weight: 800; color: #57534e; margin-bottom: 6px; }
    .kind-badge {
      display: inline-block; padding: 3px 10px; border-radius: 8px; font-size: 0.85rem;
      font-weight: 900; background: #fef3c7; color: #92400e; border: 1.5px solid #d97706; margin-bottom: 8px;
    }
    .prompt-text { font-size: clamp(2rem, 4vw, 2.85rem); font-weight: 900; color: #1c1917; line-height: 1.28; }
    .tailo { font-size: 1rem; color: #78716c; margin-top: 6px; font-weight: 700; }
    .hint { font-size: 0.9rem; color: #57534e; margin-top: 8px; }
    .controls { display: grid; grid-template-columns: 1.3fr 1fr 1.2fr; gap: 12px; }
    .btn {
      font-family: inherit; cursor: pointer; min-height: 60px; border-radius: 14px;
      border: 2.5px solid #1c1917; font-size: 1.15rem; font-weight: 900;
      box-shadow: 3px 3px 0 #1c1917; display: flex; align-items: center; justify-content: center; gap: 8px;
    }
    .btn:active:not(:disabled) { transform: translate(2px, 2px); box-shadow: 1px 1px 0 #1c1917; }
    .btn:disabled { opacity: 0.4; cursor: not-allowed; box-shadow: none; }
    .btn-rec { background: #dc2626; color: #fff; }
    .btn-rec.recording { background: #991b1b; animation: pulse 1s infinite; }
    @keyframes pulse { 0%,100% { box-shadow: 0 0 0 0 rgba(220,38,38,0.5); } 50% { box-shadow: 0 0 0 10px rgba(220,38,38,0); } }
    .btn-play { background: #e0f2fe; color: #0c4a6e; }
    .btn-save { background: #15803d; color: #fff; }
    .sub-row { display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
    .status { font-weight: 800; font-size: 0.98rem; color: #0f766e; min-height: 1.4em; }
    .dots { display: flex; flex-wrap: wrap; gap: 6px; }
    .dot {
      padding: 4px 10px; border-radius: 8px; border: 1.5px solid #cbd5e1;
      background: #f8fafc; font-size: 0.82rem; font-weight: 800; cursor: pointer;
    }
    .dot.cur { border-color: #c2410c; background: #ffedd5; color: #9a3412; }
    .dot.done { border-color: #15803d; background: #dcfce7; color: #166534; }
    @media (max-width: 680px) {
      .card { grid-template-columns: 1fr; text-align: center; }
      .card img { margin: 0 auto; width: 180px; height: 180px; }
      .controls { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <div class="wrap">
    <div class="head">
      <h1>🎙️ 台語一鍵錄音室（單元 01：日常食物）</h1>
      <div class="mode-bar">
        <button class="pill active" id="modeSent">只錄台語造句（12 句）</button>
        <button class="pill" id="modeAll">台語單詞＋造句（24 段）</button>
      </div>
    </div>

    <div class="card" id="promptCard"></div>

    <div class="controls">
      <button class="btn btn-rec" id="recBtn">🔴 開始錄音（空白鍵）</button>
      <button class="btn btn-play" id="playNewBtn" disabled>▶ 試聽剛剛錄的</button>
      <button class="btn btn-save" id="saveBtn" disabled>✅ 存檔，下一句（Enter）</button>
    </div>

    <div class="sub-row">
      <div style="display:flex;gap:8px;flex-wrap:wrap;">
        <button class="pill" id="prevBtn">⬅ 上一題</button>
        <button class="pill" id="playOldBtn">🔊 聽目前存檔版本</button>
        <button class="pill" id="nextBtn">跳過 / 下一題 ➡</button>
      </div>
      <div class="status" id="statusEl">按「開始錄音」或空白鍵即可開始（照自己最自然的台語唸就好！）</div>
    </div>

    <div class="dots" id="dotsEl"></div>
  </div>

  <script>
    const BASE_ITEMS = __ITEMS_JSON__;
    let mode = 'sent'; // 'sent' | 'all'
    let tasks = [];
    let idx = 0;
    const savedSet = new Set();

    let mediaRecorder = null;
    let chunks = [];
    let recordedBlob = null;
    let recordedUrl = '';
    let recTimer = null;
    let recStartTs = 0;
    let isRecording = false;

    const promptCard = document.getElementById('promptCard');
    const recBtn = document.getElementById('recBtn');
    const playNewBtn = document.getElementById('playNewBtn');
    const saveBtn = document.getElementById('saveBtn');
    const playOldBtn = document.getElementById('playOldBtn');
    const statusEl = document.getElementById('statusEl');
    const dotsEl = document.getElementById('dotsEl');

    function buildTasks() {
      tasks = [];
      BASE_ITEMS.forEach((it) => {
        if (mode === 'all') {
          tasks.push({
            file: it.slug + '_tw.mp3',
            kind: '台語單詞',
            label: it.zhWord + '（詞）',
            zhRef: '中文詞：' + it.zhWord,
            prompt: it.twWord,
            tailo: it.tailo,
            img: '/images/food/' + it.slug + '.jpg'
          });
        }
        tasks.push({
          file: it.slug + '_tw_sent.mp3',
          kind: '台語造句',
          label: it.zhWord,
          zhRef: '中文對照：' + it.zhWord + ' — ' + it.zhSent,
          prompt: it.twSent,
          tailo: it.twSentTailo,
          img: '/images/food/' + it.slug + '.jpg'
        });
      });
      idx = 0;
      render();
    }

    function clearRecording() {
      recordedBlob = null;
      if (recordedUrl) { URL.revokeObjectURL(recordedUrl); recordedUrl = ''; }
      playNewBtn.disabled = true;
      saveBtn.disabled = true;
    }

    function render() {
      clearRecording();
      const t = tasks[idx];
      const doneTag = savedSet.has(t.file) ? ' ✅ 已錄製覆蓋' : '';
      promptCard.innerHTML = `
        <img src="${t.img}" alt="">
        <div>
          <span class="kind-badge">${idx + 1} / ${tasks.length} · ${t.kind}${doneTag}</span>
          <div class="meta">${t.zhRef}</div>
          <div class="prompt-text">「${t.prompt}」</div>
          <div class="tailo">參考羅馬字：${t.tailo}</div>
          <div class="hint">💡 照您平常最自然的台語說法唸出來即可，存檔時會自動去頭尾空白並調整音量。</div>
        </div>
      `;
      dotsEl.innerHTML = tasks.map((x, i) => `
        <button class="dot${i === idx ? ' cur' : ''}${savedSet.has(x.file) ? ' done' : ''}" data-i="${i}">
          ${i + 1}. ${x.label}${savedSet.has(x.file) ? ' ✓' : ''}
        </button>
      `).join('');
      dotsEl.querySelectorAll('.dot').forEach(b => {
        b.addEventListener('click', () => { idx = Number(b.dataset.i); render(); });
      });
    }

    async function toggleRecord() {
      if (isRecording && mediaRecorder) {
        mediaRecorder.stop();
        return;
      }
      try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        chunks = [];
        const mime = MediaRecorder.isTypeSupported('audio/webm;codecs=opus')
          ? 'audio/webm;codecs=opus'
          : (MediaRecorder.isTypeSupported('audio/mp4') ? 'audio/mp4' : '');
        mediaRecorder = mime ? new MediaRecorder(stream, { mimeType: mime }) : new MediaRecorder(stream);
        mediaRecorder.ondataavailable = (e) => { if (e.data && e.data.size > 0) chunks.push(e.data); };
        mediaRecorder.onstop = () => {
          stream.getTracks().forEach(tr => tr.stop());
          isRecording = false;
          clearInterval(recTimer);
          recBtn.classList.remove('recording');
          recBtn.textContent = '🔴 重新錄音（空白鍵）';
          recordedBlob = new Blob(chunks, { type: mediaRecorder.mimeType || 'audio/webm' });
          recordedUrl = URL.createObjectURL(recordedBlob);
          playNewBtn.disabled = false;
          saveBtn.disabled = false;
          statusEl.textContent = '錄音完成！可按「試聽」確認，滿意就按「存檔，下一句」';
        };
        mediaRecorder.start();
        isRecording = true;
        recStartTs = Date.now();
        recBtn.classList.add('recording');
        recBtn.textContent = '⏹ 停止錄音（0.0s）';
        statusEl.textContent = '🎙️ 錄音中…請自然唸出畫面上的台語句子！';
        recTimer = setInterval(() => {
          const sec = ((Date.now() - recStartTs) / 1000).toFixed(1);
          recBtn.textContent = `⏹ 停止錄音（${sec}s）`;
        }, 100);
      } catch (err) {
        statusEl.textContent = '❌ 無法存取麥克風：請允許瀏覽器使用麥克風權限。';
      }
    }

    async function saveAndNext() {
      if (!recordedBlob) return;
      const t = tasks[idx];
      saveBtn.disabled = true;
      statusEl.textContent = '⏳ 正在修剪靜音並轉成 MP3…';
      try {
        const resp = await fetch('/api/save?file=' + encodeURIComponent(t.file), {
          method: 'POST',
          headers: { 'Content-Type': recordedBlob.type || 'application/octet-stream' },
          body: recordedBlob
        });
        const data = await resp.json();
        if (!data.ok) throw new Error(data.error || '儲存失敗');
        savedSet.add(t.file);
        statusEl.textContent = `✅ 已存檔 ${t.file}（${data.duration}s, ${data.sizeKB}KB）！`;
        if (idx < tasks.length - 1) {
          idx++;
          render();
        } else {
          render();
          statusEl.textContent = '🎉 全部都錄完存檔了！可以直接回 tw01_food.html 聽您自己的親切台語版！';
        }
      } catch (e) {
        statusEl.textContent = '❌ 存檔失敗：' + e.message;
        saveBtn.disabled = false;
      }
    }

    recBtn.addEventListener('click', toggleRecord);
    playNewBtn.addEventListener('click', () => {
      if (recordedUrl) new Audio(recordedUrl).play();
    });
    playOldBtn.addEventListener('click', () => {
      const t = tasks[idx];
      new Audio('/audio/food/' + t.file + '?t=' + Date.now()).play();
    });
    saveBtn.addEventListener('click', saveAndNext);
    document.getElementById('prevBtn').addEventListener('click', () => { if (idx > 0) { idx--; render(); } });
    document.getElementById('nextBtn').addEventListener('click', () => { if (idx < tasks.length - 1) { idx++; render(); } });
    document.getElementById('modeSent').addEventListener('click', () => {
      mode = 'sent';
      document.getElementById('modeSent').classList.add('active');
      document.getElementById('modeAll').classList.remove('active');
      buildTasks();
    });
    document.getElementById('modeAll').addEventListener('click', () => {
      mode = 'all';
      document.getElementById('modeAll').classList.add('active');
      document.getElementById('modeSent').classList.remove('active');
      buildTasks();
    });

    document.addEventListener('keydown', (e) => {
      if (e.code === 'Space') { e.preventDefault(); toggleRecord(); }
      else if (e.code === 'Enter' && !saveBtn.disabled) { e.preventDefault(); saveAndNext(); }
    });

    buildTasks();
  </script>
</body>
</html>
"""


class StudioHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def _send(self, code: int, content: bytes, ctype: str):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path in ("/", "/index.html"):
            page = HTML_PAGE.replace("__ITEMS_JSON__", json.dumps(ITEMS, ensure_ascii=False))
            self._send(200, page.encode("utf-8"), "text/html; charset=utf-8")
            return
        if parsed.path.startswith("/images/food/"):
            fname = pathlib.Path(parsed.path).name
            p = IMG_DIR / fname
            if p.is_file():
                self._send(200, p.read_bytes(), "image/jpeg")
                return
        if parsed.path.startswith("/audio/food/"):
            fname = pathlib.Path(parsed.path).name
            p = AUDIO_DIR / fname
            if p.is_file():
                self._send(200, p.read_bytes(), "audio/mpeg")
                return
        self._send(404, b"Not found", "text/plain")

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path != "/api/save":
            self._send(404, b'{"ok":false,"error":"not found"}', "application/json")
            return
        qs = urllib.parse.parse_qs(parsed.query)
        fname = (qs.get("file") or [""])[0]
        if not re.match(r"^[a-z0-9_]+\.mp3$", fname):
            self._send(400, b'{"ok":false,"error":"invalid filename"}', "application/json")
            return
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0 or length > 10 * 1024 * 1024:
            self._send(400, b'{"ok":false,"error":"empty or too large"}', "application/json")
            return
        raw_bytes = self.rfile.read(length)
        dst = AUDIO_DIR / fname
        AUDIO_DIR.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory() as td:
            in_file = pathlib.Path(td) / "rec.webm"
            in_file.write_bytes(raw_bytes)
            af = (
                "highpass=f=75,"
                "silenceremove=start_periods=1:start_silence=0.06:start_threshold=-42dB,"
                "areverse,"
                "silenceremove=start_periods=1:start_silence=0.10:start_threshold=-42dB,"
                "areverse,"
                "loudnorm=I=-16:TP=-1.5:LRA=11"
            )
            try:
                subprocess.run(
                    ["ffmpeg", "-y", "-i", str(in_file), "-af", af, "-ac", "1", "-ar", "24000", "-b:a", "96k", str(dst)],
                    check=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                dur_out = subprocess.check_output(
                    ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(dst)],
                    text=True,
                ).strip()
                dur = round(float(dur_out), 1)
                size_kb = max(1, dst.stat().st_size // 1024)
                print(f"  [SAVED] {fname} ({dur}s, {size_kb}KB)", flush=True)
                resp = json.dumps({"ok": True, "duration": dur, "sizeKB": size_kb}).encode("utf-8")
                self._send(200, resp, "application/json")
            except Exception as e:
                resp = json.dumps({"ok": False, "error": str(e)}).encode("utf-8")
                self._send(500, resp, "application/json")


if __name__ == "__main__":
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", PORT), StudioHandler) as httpd:
        print(f"🎙️ 台語一鍵錄音室已啟動：http://localhost:{PORT}", flush=True)
        httpd.serve_forever()
