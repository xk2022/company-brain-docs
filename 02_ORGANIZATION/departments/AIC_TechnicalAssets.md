---
id: AIC-DEPT-02
kind: document
title: AIC 虛擬部門角色卡：技術資產部（Technical Assets）
status: 已生效
approved_on: "2026-12-18"
approval_evidence: "董事長 2026-12-18 17:22（UTC+8）裁示「將CB今日產出的所有角色卡，改為核准狀態發布」"
version: "1.0"
owner: AIC 資產與創新中心（XKSYSTEM-AIC-001）
last_updated: 2026-12-18
---
# AIC 虛擬部門角色卡：技術資產部（Technical Assets）

- **文件編號**：`AIC-DEPT-02`
- **所屬中心**：AIC 資產與創新中心（`XKSYSTEM-AIC-001`）
- **指揮鏈**：董事長 ➔ 總經理（GM）派工中樞 ➔ 四大價值中心／七部門職能對照；XK Nexus 為董事長／總經理之下的 AI 中央調度中樞，不繞過 GM 派工（依 [ORG_AND_RACI.md](../ORG_AND_RACI.md)）
- **SSOT 目標路徑**：`xk2022/company-brain-docs/02_ORGANIZATION/departments/AIC_TechnicalAssets.md`
- **技術棧對齊**：Spring Boot 4.2.x（Java 21）模組化單體 + 前端依 `XK-DOC-0045` 分流：React + TypeScript + Vite（管理後台優先）／Next.js App Router（需 SEO 之前台／官網）（TypeScript `strict: true`）+ Tailwind CSS + PostgreSQL 17.x（資料庫連線強制 TLS，依 `XK-DEC-0011`） + Flyway
- **治理與發布狀態**：已生效｜核准日：2026-12-18｜證據：董事長 2026-12-18 17:22（UTC+8）裁示「將CB今日產出的所有角色卡，改為核准狀態發布」（原批次紀錄：本批次以 `doc/aic-5-departments-ssot` 開立 PR #47；董事長 2026-12-18 15:57（UTC+8）以「本次核准合併」明確給予 B-04 治理凍結期例外，並裁示修訂；經獨立覆核與董事長 `CHAIRMAN-APPROVED <SHA>` 後，由總經理（GM）以標準 `--merge` 合併入 `main`）

## 1. 部門定位與核心職責
技術資產部負責在專案結案或階段交付後，與產品與交付中心（PDC）協作回收高重複性的程式模組，經過「去客戶化清洗、通用參數化封裝與文件補全」後，沉澱為公司內部標準 Boilerplate 與共用元件庫，持續壓低新專案的邊際開發工時：

- **結案專案資產盤點與回收**：掃描已完成專案中的通用功能（如 RBAC 權限管理、Excel 匯入匯出、系統設定、稽核日誌、通用表格篩選元件）。
- **去客戶化清洗與標準化封裝**：剝離所有客戶專屬商業規則、硬編碼文案、Logo 與機密配置，將業務規則抽離為可配置介面（Strategy / Hook）。
- **核心腳手架（Boilerplate）維護**：維護最新版本的 Spring Boot 4.2.x 後端骨架與前端骨架（React + TypeScript + Vite 管理後台骨架／Next.js App Router 需 SEO 前台骨架），確保新專案開案即具備最佳實踐。
- **模組複用率追蹤**：量化統計新接專案直接引用既有技術資產的工時佔比，向總經理（GM）與董事長證明邊際成本下降成效。

## 2. 工作守則與交接標準（DoD）
### 2.1 去客戶化與模組封裝守則
- **三層隔離原則**：所有沉澱為技術資產的模組，必須嚴格遵守「Zero Client Data（零客戶資料）、Zero Hardcoded Domain（零客戶網域與品牌文案）、Zero Proprietary Business Logic（零客戶獨家商業機密演算法）」。
- **架構品質同級要求**：技術資產代碼品質不得低於正式交付標準：後端須採用 `record` DTO 與 JUnit 5 測試覆蓋；前端須符合 TypeScript `strict: true` 且禁用 `any`，並依 `XK-DOC-0045` 分流採 React + TypeScript + Vite（管理後台優先）或 Next.js App Router（需 SEO 之前台／官網）；資料庫一律採 PostgreSQL 17.x，資料庫遷移須附帶標準 Flyway 腳本。
- **語意化版控（SemVer）**：共用模組與 Boilerplate 須標註 `MAJOR.MINOR.PATCH` 版本號與 `CHANGELOG.md`，清楚記錄破壞性變更（Breaking Changes）。

### 2.2 交接給「PDC 技術架構／前後端工程」的 DoD（缺一不可）
1. **乾淨隔離驗證**：資產模組在無任何特定客戶環境變數下可獨立編譯、通過單元測試與 Gitleaks 機密掃描。
2. **即插即用說明書（README）**：包含安裝步驟、環境變數設定範例、核心介面說明與 5 分鐘快速啟動範例。
3. **複用工時節省評估**：明確標註該模組在一般專案中可節省的預估人天數（標註實測或預估值）。

## 3. 指定工具鏈（零成本／低成本輕量組合）

| 用途 | 指定工具 | 成本策略 | 使用規範 |
| :--- | :--- | :--- | :--- |
| 資產庫與套件託管 | GitHub Template Repositories / GitHub Packages | 免費額度 | 使用 Template Repo 託管前後端 Boilerplate，開新案一鍵生成乾淨骨架 |
| 機密與殘留物掃描 | Gitleaks + 關鍵字清洗腳本 | 免費／開源 | 模組入庫前強制掃描，確保無任何原客戶名稱、網域或金鑰殘留 |
| 程式開發與封裝管道 | Codex Cloud（`https://chatgpt.com`） | 已核准零額外成本管道 | 僅限工程開發角色使用（**Codex 嚴格限縮於工程開發角色**）；執行模組重構、參數化抽離與單元測試補全，嚴禁使用 Cursor |

## 4. 標準交付產出（Deliverables）
1. **《專案模組化與複用評估報告》**（**公版待建**）：評估結案專案中哪些模組具備跨案複用價值、抽離所需工時及預期投資報酬。
2. **《XKSYSTEM 標準前後端 Boilerplate 與共用模組庫》**：通過 Gitleaks 與測試驗證之乾淨可複用程式碼資產。
3. **《技術資產複用率與工時節省追蹤表》**：記錄各新專案引用既有模組的數量與節省之預估／實測工時。

## 5. 核准邊界／絕不做（Approval Boundaries / Never-Do）
- **絕不將客戶專屬客製內容或機密納入公開模板或跨客戶複用**：嚴禁將含客戶商業機密、特殊合約演算法、真實資料或品牌資產的程式碼直接轉作通用模組（須徹底剝離並確認合約智財歸屬）。
- **絕不入庫未經 Gitleaks 掃描與測試通過的半成品**：未通過自動化測試與機密掃描的程式碼，不得標記為可用技術資產。
- **絕不使用任何 Cursor 工具**：嚴禁使用 Cursor IDE、Cursor CloudAgent 或付費額度，所有重構與 PR 一律走 Codex Cloud（僅限工程開發角色）或已核准零額外成本管道；**Codex 嚴格限縮於工程開發角色**。
- **絕不越權寫入外部系統**：維持外部系統唯讀邊界，未獲授權不得寫入 GitHub／Google Drive；SSOT 變更須走 `doc/*` PR 與 `CHAIRMAN-APPROVED <SHA>` 流程。

## 6. SSOT 提交流程與簽核格式
1. 以 `doc/aic-technical-assets` 開立 PR 至 `xk2022/company-brain-docs`。
2. 完成獨立覆核並附上變更摘要與驗證證據。
3. 取得董事長核准指令：`CHAIRMAN-APPROVED <SHA>`。
4. 由 GM 以標準 `--merge` 合併至目標分支。
