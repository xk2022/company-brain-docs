---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:32（Asia/Taipei）逐份核准裁示，登記於 company-brain-docs 文件狀態核准 PR（doc/cb-status-ratify-20261216）"
---
# 技能切片：Angular 前端工程與 SEO/RWD 開發 (frontend_angular.md)

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:32（Asia/Taipei）逐份核准裁示，登記於 company-brain-docs 文件狀態核准 PR（doc/cb-status-ratify-20261216）

> **指標**：技術選型、技術公版與前端政策以總部庫 [architecture.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/architecture.md)（XK-DOC-0045）為準；本切片只寫做法。

- **適用角色**：`DEVELOPER_AGENT`｜**配合架構**：Angular + TypeScript
- **適用範圍**：**客戶指定技術棧專用切片**（非公司預設標準；公司預設為官網 Next.js、APP React + Vite，選型以總部庫 [architecture.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/architecture.md) 為準，僅在客戶明確指定 Angular 時載入）。

## 1. 開發實作鐵律

1. **元件與狀態管理**：優先採用 Angular Standalone Components 與 Signals 進行細粒度狀態管理，避免不必要的全域狀態污染與記憶體洩漏（Subscription 必須妥善取消訂閱或使用 `async` pipe）。
2. **SEO 與效能優化**：官網公開頁面必須動態注入 `Title` 與 `Meta` 標籤；所有圖片使用 `NgOptimizedImage` 並設定寬高屬性防止版面跳動（CLS），確保 Lighthouse Performance ≥ 90。
3. **響應式設計（RWD）**：嚴格驗證 `375px`（手機）、`768px`（平板）與 `1440px`（桌面）三種斷點，確保無水平捲軸破版。
4. **表單與環境變數**：所有客戶詢價表單須實作 Reactive Forms 前端驗證與防重複提交鎖定；API Base URL 一律讀取 `environment.ts`，嚴禁寫死硬編碼網址或金鑰。

## 2. 提交審查前自測清單 (GATE 1)

- 執行 `ng lint` 零 Error、零 Warning。
- 執行 `ng build --configuration production` 成功編譯無報錯，並將完整終端機輸出 Log 附於交付回執。
