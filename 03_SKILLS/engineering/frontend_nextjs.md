---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:32（Asia/Taipei）逐份核准裁示，登記於 company-brain-docs 文件狀態核准 PR（doc/cb-status-ratify-20261216）"
---
# 技能切片：Next.js 前端工程與 SEO/RWD 開發 (frontend_nextjs.md)

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:32（Asia/Taipei）逐份核准裁示，登記於 company-brain-docs 文件狀態核准 PR（doc/cb-status-ratify-20261216）

> **指標**：技術選型、技術公版與前端政策以總部庫 [architecture.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/architecture.md)（XK-DOC-0045）為準；本切片只寫做法。

- **適用角色**：`DEVELOPER_AGENT`｜**定位**：**【公司官網預設標準技術棧 (`XK-DOC-0045`)】**

## 1. 開發實作鐵律

1. **架構與渲染策略**：採用 Next.js App Router 與 TypeScript 嚴格模式（嚴禁濫用 `any`）；企業官網公開頁面優先採用 **SSG（靜態生成）或 SSR**，確保搜尋引擎爬蟲完整索引。
2. **SEO 與效能優化**：每個頁面必須配置動態 `Metadata`（Title、Description、OpenGraph）與語義化 HTML 標籤（單頁唯一 `<h1>`）；圖片一律使用 `next/image` 並設定寬高屬性，確保 Lighthouse Performance ≥ 90。
3. **響應式設計（RWD）**：嚴格驗證 `375px`、`768px` 與 `1440px` 三種斷點，確保手機版底部浮動詢價列不遮擋內容且無水平捲軸破版。
4. **表單與環境變數**：詢價表單須實作客戶端欄位驗證、個資聲明勾選框與防連點鎖定；API 端點一律讀取 `process.env.NEXT_PUBLIC_*`，嚴禁寫死硬編碼網址或任何憑證。

## 2. 提交審查前自測清單 (Quality Gate 1)

- 執行 `npm run lint` 零 Error、零 Warning。
- 執行 `npm run build` 成功編譯無報錯，並將完整終端機輸出 Log 附於交付回執。
