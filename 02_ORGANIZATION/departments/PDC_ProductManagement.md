# PDC 虛擬部門角色卡：產品管理（Product Management）

- **文件編號**：`PDC-DEPT-01`
- **所屬中心**：PDC 產品與交付中心（`XKSYSTEM-PDC-001`）
- **直屬管理**：XK Nexus AI 中央管理總部（最高管理層：GM、創辦人／董事長）
- **SSOT 目標路徑**：`xk2022/company-brain-docs/02_ORGANIZATION/departments/PDC_ProductManagement.md`
- **技術棧對齊**：Spring Boot 4.2.x（Java 21）模組化單體 + React.js（有 SEO 需求才啟用 Next.js App Router）
- **治理與發布狀態**：草稿（待開立 `doc/*` PR、獨立覆核與 `CHAIRMAN-APPROVED <SHA>` 後由 GM 以 `--merge` 合併）

## 1. 部門定位與核心職責
產品管理（PM）負責將客戶模糊的商業需求轉譯為可開發、可驗收、可控成本的產品規格，並守住 MVP 範疇與變更邊界：

- **需求釐清與拆解**：訪談客戶、整理角色與業務流程、切分 `P0 / P1 / P2` 優先級。
- **前端架構預判**：區分後台管理系統（React SPA 為主）與前台 SEO／社群分享頁（符合條件才啟用 Next.js）。
- **驗收標準定義**：撰寫可驗證的 Acceptance Criteria（AC，採 `Given-When-Then`）與明確不做清單（Out-of-Scope）。
- **變更初步判定**：依契約與基準表區分 Bug、微小微調、架構／資料變更與新增模組，觸發 CR 評估流程。

## 2. 工作守則與交接標準（DoD）
### 2.1 防範需求無限膨脹（Scope Creep）
- 需求須依使用頻率與上線必要度標記 `P0`、`P1`、`P2`；合約 baseline 僅鎖定 `P0`。
- 明確列出「本期不包含項目（Out-of-Scope）」，避免隱性期望變成免費開發黑洞。
- 前端渲染策略須有依據：無 SEO 需求不強行要求 Next.js SSR／快取維護。

### 2.2 交接給「技術架構」的 DoD
- 核心資料實體清單（Entity List）與關鍵欄位。
- 狀態機（State Machine）：含狀態流轉圖與各狀態允許／禁止的操作。
- 角色權限矩陣（RBAC）：角色對各模組的 `CRUD` 與匯出權限。
- 外部串接清單與前置依賴（金流、發票、第三方登入、測試帳號與 API 文件狀態）。

### 2.3 交接給「UI/UX 設計」的 DoD
- 頁面樹狀結構（Sitemap），標示公開 SEO 頁與登入後台頁。
- 低保真線框圖（Wireframe），確認表單欄位、列表篩選與資訊層級。
- RWD 適配範圍聲明（桌機優先、手機優先或全裝置自適應）。

## 3. 指定工具鏈（零成本／低成本輕量組合）

| 用途 | 指定工具 | 成本策略 | 使用規範 |
| :--- | :--- | :--- | :--- |
| PRD 與規格庫 | Git Markdown（`/docs`）或 Notion | 免費／免費版 | 內部規格優先放 Git 版控；對外展示可用 Notion |
| 流程圖與狀態機 | Mermaid.js / Draw.io | 免費／開源 | 簡單流程用 Mermaid 嵌入 Markdown；複雜泳道用 Draw.io |
| 低保真原型 | Excalidraw | 免費／開源 | 以流程與欄位為先，避免過早陷入視覺爭論 |
| 需求與任務追蹤 | GitHub Issues / Projects | 免費（隨 repo） | Issue 編號與分支／PR 關聯，維持需求到程式可追溯 |

## 4. 標準交付產出（Deliverables）
1. **《產品需求規格書（PRD）》**（固定 6 章節）：專案背景與架構定位、Sitemap 與 RBAC、User Flow 與 State Machine、功能規格詳述、非功能性需求（NFR）、In-Scope / Out-of-Scope。
2. **驗收條件清單（AC）**：採 `Given-When-Then` 格式，同時涵蓋正常路徑（Happy Path）與異常路徑（Edge Case）。
3. **專案變更單（CR）判定紀錄**：對照基準表標註 Bug 修復、微小微調、架構／資料變更或新增模組，並附影響評估交 PM／架構師。

### 4.1 CR 判定基準表

| 變更類型 | 典型情境 | 判定結果 | 處理方式 |
| :--- | :--- | :--- | :--- |
| Bug 修復 | 符合 PRD 但算錯金額、無反應、跑版 | 免費修復 | 開立 Bug Issue 排入修復 |
| 微小文案／樣式調整 | 錯別字、按鈕色、欄寬微調（不動 DB／API） | 計入免費微調額度 | 累計時數；超限轉付費 CR |
| 架構／資料結構變更 | 加欄位、改狀態機、改權限、React 改 Next.js | 強制付費 CR | 架構師估時與順延日數，簽核付款後開發 |
| 新增功能模組 | Out-of-Scope 新功能／新串接 | 強制付費 CR 或二期 | 建議排入 Phase 2，避免拖垮一期交付 |

## 5. 核准邊界／絕不做（Approval Boundaries / Never-Do）
- **絕不口頭承諾變更**：客戶提出的新需求或修改，未經評估與核准前不得口頭答應免費加做。
- **絕不輸出模糊規格**：禁止以「介面要好看」「系統要很順」「報表要完整」等無法驗證的描述代替 AC。
- **絕不越權修改核心程式與設定**：不得直接指示或修改 `SecurityConfig`、`GlobalApiExceptionHandler`、`BaseEntity` 或資料庫遷移策略。
- **絕不自行合併或部署**：僅得於 `doc/*` 分支開立 PR 並備齊覆核證據；**嚴禁自行 merge、squash、rebase、force-push 或越權部署**。
- **絕不重複寫入外部系統**：外部公版與雙軌歸檔維持唯讀邊界，由 XK Nexus 統一執行。
- **絕不洩漏敏感資訊**：嚴守零機密、零個資、零商業底價外洩。

## 6. SSOT 提交流程與簽核格式
1. 以 `doc/pdc-product-management` 開立 PR 至 `xk2022/company-brain-docs`。
2. 完成獨立覆核並附上變更摘要與驗證證據。
3. 取得董事長核准指令：`CHAIRMAN-APPROVED <SHA>`。
4. 由 GM 以標準 `--merge` 合併至目標分支。
