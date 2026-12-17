# Python 課程證書上傳、Google 登入與學號鎖定架構筆記

> 紀錄日期：2026-12-17  
> 狀態：規劃備忘（尚未實作）

## 1. 目標需求
- 讓學生於各章證書頁可一鍵上傳證書（PNG＋結構化學習紀錄）至老師指定的 **Google Drive** 資料夾。
- 系統自動解析並登記於成績總表（Google Sheet），並即時於網頁回饋「✅ 已收到」與查詢各章繳交狀態。
- 加上 **Google 登入認證**，並做到「Google 帳號 ↔ 學號」綁定鎖定，防止學生任意修改或冒用他人學號。

## 2. 學號鎖定模式（二擇一）
- **模式 A｜事前名冊對應（最嚴謹）**
  - 老師於 Google Sheet 建置 `Roster (Email, 學號, 姓名)`。
  - 後端驗證 Google `id_token` 取得真實 `email`，由後端直接查表帶出學號與姓名，完全忽略前端傳入的學號。
  - 前端學號欄位顯示為 `🔒 已綁定（不可修改）`。
- **模式 B｜首次登入綁定即鎖定（免事先收名單）**
  - 學生首次 Google 登入時填寫一次學號與姓名，寫入 `Roster` 後立即鎖定（`locked = TRUE`）。
  - 雙向防呆：同一 Google 帳號無法再修改學號；同一學號不可被第二個 Google 帳號重複綁定（填錯由老師於 Sheet 手動解鎖）。

## 3. 後端方案比較（皆免租主機）
| 方案 | 架構 | 適用情境 |
| :--- | :--- | :--- |
| **方案 1（推薦先做）** | Google Identity Services (GIS) ＋ **Google Apps Script (GAS)** ＋ Google Drive / Sheet | 專注收證書 PNG 存進 Google Drive、自動登記 Google Sheet 成績總表、提供依登入帳號查詢繳交狀態 |
| **方案 2（進階擴充）** | **Firebase Auth (Google 登入) ＋ Firestore**（可選搭 GAS 存 Drive） | 除了交證書，未來還想讓學生跨裝置雲端同步每章學習進度，取代單純本機 `localStorage` |

## 4. 下一步實作清單（啟用時執行）
1. 於 Google Cloud Console 建立 OAuth 2.0 Web Client ID，將 GitHub Pages 網域加入 Authorized JavaScript origins。
2. 建立 Google Drive 目標資料夾與 Google Sheet（`Roster`、`Submissions` 兩張工作表）。
3. 部署 `Code.gs`（GAS Web App）：驗證 `id_token` → 檢查／鎖定學號 → 存證書 PNG 至 Drive → 寫入 `Submissions` → 回傳收件狀態與該生 12 章總覽。
4. 前端整合：於 `Python/assets/py-manga.js` 證書頁加入「Google 登入＋🔒 學號鎖定＋📤 上傳繳交證書」，並於 `Python/index.html` 加入「📋 我的繳交紀錄」面板。
