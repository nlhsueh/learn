# 台語學中文（Taiwanese）教材維護與錄音筆記

## 1. 如何啟動「台語一鍵錄音室」重新錄製或補錄

1. **開啟終端機並啟動本機錄音室**：
   ```bash
   cd ~/oLearn && python3 Taiwanese/scripts/tw_record_studio.py
   ```
2. **用瀏覽器（Chrome / Safari）打開**：
   - 網址：http://localhost:8765
   - **快捷鍵**：
     - `空白鍵`：開始錄音 ／ 停止錄音
     - `Enter`：存檔並自動跳下一句
   - 可點底部題號直接跳到想重錄的句子，或點右上角切換「只錄台語造句」／「台語單詞＋造句」。
   - 每次存檔會自動以 `ffmpeg` 修剪前後靜音、統一音量（`-16 LUFS`）並覆蓋對應的 `Taiwanese/audio/<topic>/*.mp3`。
3. **錄完後關閉並推送上線**：
   - 在終端機按 `Ctrl + C` 關閉錄音室。
   - 推送至 GitHub Pages：
     ```bash
     cd ~/oLearn && git add Taiwanese/audio && git commit -m "chore(taiwanese): update voice recordings" && git push
     ```

## 2. 單元語音與圖片結構
- **單元 01（日常食物）**：`Taiwanese/Slide/tw01_food.html`
  - 圖片：`Taiwanese/images/food/<slug>.jpg`（12 張）
  - 語音：`Taiwanese/audio/food/`
    - `<slug>_zh_word.mp3`：中文單詞（`edge-tts`，網頁預設 `0.80x` 慢速播放）
    - `<slug>_zh_sent.mp3`：中文造句（`edge-tts`，網頁預設 `0.80x` 慢速播放）
    - `<slug>_tw.mp3`：台語單詞（教育部臺灣台語常用詞辭典真人錄音，`1.05x` 自然語速）
    - `<slug>_tw_sent.mp3`：台語造句（家人真人錄製，`1.05x` 自然語速）
- **互動操作設計（長輩平板友善）**：
  - 點左邊大照片：依序連播「中文詞 → 停頓 → 中文造句 → 停頓 → 台語詞 → 停頓 → 台語造句」。
  - 點右邊中文字：只重播「中文詞 → 停頓 → 中文造句」。
  - 點造句區：點中文造句唸中文；點琥珀色台語造句條唸台語。
