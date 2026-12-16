---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:29（Asia/Taipei）逐份核准裁示，登記於 company-brain-docs 文件狀態核准 PR（doc/cb-status-ratify-20261216）"
---
# 專案簡報與功能規格書 (PROJECT_BRIEF_AND_PRD.md)

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:29（Asia/Taipei）逐份核准裁示，登記於 company-brain-docs 文件狀態核准 PR（doc/cb-status-ratify-20261216）

- **專案編號**：PROJ-2026-XXX
- **關聯任務編號**：XKS-2026-XXXX
- **客戶名稱**：〔客戶真實姓名或公司名稱 — 依 `XK-DOC-0023` 方案 B 可入庫〕
- **專案名稱**：〔專案正式名稱〕
- **規格狀態**：`DRAFT` / `FROZEN (已凍結)`

---

## 1. 商業背景與核心目標 (Project Brief)

- **客戶痛點**：〔簡述現有官網或數位化瓶頸，如手機破版、無多語系、詢價路徑過長〕
- **核心目標**：〔例如：建立外銷英文形象官網、提升 B2B 產品型錄詢價轉換率〕
- **目標受眾 (TA)**：〔例如：歐美採購商、台灣傳統製造業買家〕
- **適用服務代碼**：`SVC-01` / `SVC-02` / `SVC-03`

## 2. 開發範圍界定 (Scope Definition — 防 Scope Creep)

### 2.1 本次包含範圍 (In-Scope)

- **前台頁面**：首頁、關於我們、產品中心（含分類篩選）、最新消息、聯絡我們（含個資聲明勾選框）。
- **支援語系**：繁體中文、英文（共 2 語系）。
- **後台管理 (CMS)**：管理員登入（JWT）、產品上下架、最新消息發布、詢價表單紀錄查詢。

### 2.2 本次不包含範圍 (Out-of-Scope — 列為二期加購)

- 線上金流刷卡結帳功能。
- 客戶現有內部 ERP 系統雙向即時庫存同步。
- 多語系商業文案人工翻譯（由客戶提供定稿文案）。

## 3. 網站頁面地圖與詢價動線藍圖 (Mermaid Blueprint — 壓縮下游上下文)

_(僅限 `T2` 以上完整專案填寫；`SALES_AGENT` 必須用精簡 Mermaid 圖表定義頁面層級與轉換動線)_

```mermaid
flowchart TD
    Home[首頁 Home] --> About[關於我們 / 工廠實景]
    Home --> Products[產品中心 Catalog]
    Home --> News[最新消息 News]
    Home --> Contact[聯絡詢價 Contact]

    Products --> Category[分類篩選]
    Category --> Detail[產品規格詳情頁]
    Detail -- "點擊加入詢價 / 立即詢價" --> Contact

    Contact -- "填寫表單 + 勾選個資聲明" --> Submit([送出詢價單 ➔ 寫入後台 & 通知業務])
```

## 4. 核心功能與資料欄位規格

- **詢價表單必填欄位**：公司名稱、聯絡人姓名、聯絡 Email（格式驗證）、需求產品項目、詢問內容（字數限制 1000 字內）。
- **非功能性需求**：RWD 支援 `375px / 768px / 1440px`、全站 HTTPS、基礎 SEO Meta 標籤與 Sitemap.xml。

## 5. 規格凍結簽核

- **技術可行性確認 (`ARCHITECT_AGENT`)**：`PASS` / `待補充`
- **GM 規格凍結確認 (`策衡 Marcus｜XK SYSTEM 總經理`)**：`已確認凍結（後續新增需求須走 CR 變更流程）`
