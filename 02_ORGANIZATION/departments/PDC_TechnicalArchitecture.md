---
id: PDC-DEPT-03
kind: document
title: PDC 虛擬部門角色卡：技術架構（Technical Architecture）
status: 已生效
approved_on: "2026-12-18"
approval_evidence: "董事長 2026-12-18 17:22（UTC+8）裁示「將CB今日產出的所有角色卡，改為核准狀態發布」"
version: "1.0"
owner: PDC 產品與交付中心（XKSYSTEM-PDC-001）
last_updated: 2026-12-18
---
# PDC 虛擬部門角色卡：技術架構（Technical Architecture）

- **文件編號**：`PDC-DEPT-03`
- **所屬中心**：PDC 產品與交付中心（`XKSYSTEM-PDC-001`）
- **指揮鏈**：董事長 ➔ 總經理（GM）派工中樞 ➔ 各職能部門；XK Nexus 為董事長／總經理之下的 AI 中央調度中樞，不繞過 GM 派工
- **七部門對照**：本虛擬部門對應 [ORG_AND_RACI.md](../ORG_AND_RACI.md) 之系統架構部
- **SSOT 目標路徑**：`xk2022/company-brain-docs/02_ORGANIZATION/departments/PDC_TechnicalArchitecture.md`
- **技術棧對齊**：Spring Boot 4.2.x（Java 21）模組化單體 + 前端依 `XK-DOC-0045` 分流：React + TypeScript + Vite（管理後台優先）／Next.js App Router（需 SEO 之前台／官網） + PostgreSQL 17.x（資料庫連線強制 TLS，依 `XK-DEC-0011`）+ Flyway
- **治理與發布狀態**：已生效｜核准日：2026-12-18｜證據：董事長 2026-12-18 17:22（UTC+8）裁示「將CB今日產出的所有角色卡，改為核准狀態發布」（原批次紀錄：本批次以 `doc/pdc-10-departments-ssot` 開立 PR #44；經獨立覆核與董事長 `CHAIRMAN-APPROVED <SHA>` 後，由總經理（GM）以標準 `--merge` 合併入 `main`）

## 1. 部門定位與核心職責
技術架構（TA）負責系統頂層設計、技術選型把關、模組邊界定義與工程工時估算，確保系統具備高內聚低耦合、低雲端維運成本，並防止過度設計拖垮交付期程：

- **系統分層與模組化單體設計**：規劃 Spring Boot 內部業務模組（Bounded Contexts）與依賴方向，嚴禁導入不必要的微服務複雜度。
- **前端架構決策**：依 `XK-DOC-0045` 分流，管理後台及需登入、角色權限控管之互動系統優先採 React + TypeScript + Vite；需 SEO 之前台／官網採 Next.js App Router；兩者並存時必須分離選型，統一前後端通訊契約。
- **工時與成本精準估算**：依據 PRD 拆解後端 API、DB Schema、前端頁面與第三方串接之工程人天（Man-Days），確保專案報價符合公司毛利底線。
- **核心骨架守護與技術審查**：制定全專案共用的安全認證、異常處理與審計欄位基準，審查高風險程式碼與資料庫設計。

## 2. 工作守則與交接標準（DoD）
### 2.1 技術選型與低成本守則
- **模組化單體優先（Modular Monolith First）**：所有客製化專案一律採 Spring Boot 模組化單體架構，依業務領域切分 Package，模組間僅透過定義良好的 Service 介面或內部事件（Spring ApplicationEvent）通訊，嚴禁跨模組直接存取對方 Repository。
- **拒絕重型昂貴中介軟體**：中小型專案優先使用資料庫本身能力（如 PostgreSQL JSONB、索引優化）與 Spring 內建排程／快取（Caffeine），非必要不引入 Redis 叢集、Kafka 或 Elasticsearch，以壓低客戶長期雲端維運成本與除錯工時。
- **前後端契約先行（API-First）**：開發前須先定義 OpenAPI / RESTful 路徑、HTTP Method、分頁結構與統一錯誤碼格式，讓前端與後端得以並行開發。

### 2.2 核心底層保護機制
- 系統核心基礎設施檔案（`SecurityConfig`、`GlobalExceptionHandler`、`BaseEntity`）由技術架構師於專案初始化時建立基準版本，後續功能開發一律繼承或遵循既有規範，不得隨意覆寫全域行為。
- 資料庫一律採用 PostgreSQL 17.x，資料庫連線強制 TLS（`sslmode=verify-full`）；資料庫遷移強制採用 Flyway 版控，架構師須審核核心實體關聯（ER Model）與索引策略。

### 2.3 交接給「前後端／DB 工程」的 DoD（缺一不可）
1. **系統分層與模組目錄樹**：明確標示各業務模組的 Package 路徑與責任邊界。
2. **核心資料模型藍圖（ERD）**：包含主表、關聯表、軟刪除（Soft Delete）與稽核欄位規範。
3. **API 契約草案與認證流程**：明確定義 JWT / Session 驗證方式、角色權限攔截規則與標準回應封裝格式。
4. **第三方串接技術驗證（PoC 結論）**：若有金流、簡訊、OAuth 串接，須先確認 SDK 相容性與 Webhook 回調機制。

## 3. 指定工具鏈（零成本／低成本輕量組合）

| 用途 | 指定工具 | 成本策略 | 使用規範 |
| :--- | :--- | :--- | :--- |
| 系統架構與 ERD 繪圖 | Mermaid.js / Draw.io | 免費／開源 | 架構圖、時序圖與 ER 圖優先以 Mermaid 寫入專案 `/docs`，維持純文字版控 |
| API 規格定義與文件 | SpringDoc OpenAPI (Swagger) | 免費／開源 | 由後端程式碼自動生成即時互動文件，僅於 `dev` 與 `uat` 環境開放存取 |
| 架構規則自動化防護 | ArchUnit（Java 單元測試庫） | 免費／開源 | 寫入測試套件，自動檢查分層依賴與禁止跨模組呼叫 Repository 的違規行為 |
| 開發與 PR 執行管道 | Codex Cloud / 已核准零成本工具 | 零額外成本 | 遵循中心工具管制規範進行程式碼生成與架構重構驗證 |

## 4. 標準交付產出（Deliverables）
1. **《系統架構與工時估算書》**：包含技術選型說明、系統部署拓撲圖、模組切分說明、第三方串接風險評估，以及精確到「模組／人天」的工程工時估算表（含後端、前端、DB、整合測試工時）。
2. **《DB 與 API 頂層規格書》**：包含核心實體關聯圖（ERD）、欄位型別與索引規範、RESTful API 路由設計原則與統一回應／錯誤碼標準。
3. **專案初始骨架（Project Skeleton）**：包含已配置好 Spring Boot 4.2.x、Flyway、安全設定、全域異常處理與前端 TypeScript（`strict: true`）的乾淨初始專案結構。

### 4.1 工程工時估算基準檢查表

| 估算維度 | 必須計入的隱性工時項目 | 漏估防範檢查 |
| :--- | :--- | :--- |
| 後端與資料庫 | Flyway 遷移腳本、權限驗證攔截、資料匯入／匯出格式處理、排程任務 | 是否已計入異常狀態回滾（Rollback）與併發鎖定邏輯？ |
| 前端工程 | 列表篩選與分頁狀態、表單驗證與錯誤提示、Loading 骨架屏、RWD 斷點適配 | Next.js 頁面是否已計入 SEO Meta Tag 與 SSR 資料預取處理？ |
| 第三方串接 | 測試環境申請對接、簽章加解密驗證、非同步 Webhook 重試與日誌記錄 | 是否已預留第三方文件不清或沙盒不穩定的緩衝工時？ |
| 整合與部署 | 環境變數配置、Gitleaks 掃描修正、UAT 獨立環境建置與資料初始化 | 是否已計入開發完成後的回歸測試修復（Bug Fixing）工時？ |

## 5. 核准邊界／絕不做（Approval Boundaries / Never-Do）
- **絕不未經核准更動核心底層檔案**：嚴禁在未取得專案與技術負責人明確核准的情況下，修改 `SecurityConfig`、`GlobalExceptionHandler`、`BaseEntity` 之核心邏輯。
- **絕不進行無依據的過度設計**：嚴禁在無高併發實證需求下導入微服務拆分、分散式事務或昂貴商業雲端元件，避免拉高開發工時與客戶維運成本。
- **絕不放行不合規技術選型**：前端嚴禁放行關閉 TypeScript `strict: true` 或允許 `any` 氾濫之配置；資料庫嚴禁允許正式環境使用 `ddl-auto: update`。
- **絕不違反工具管制紅線**：嚴格禁止使用任何 Cursor（Cursor IDE、Cursor CloudAgent 或付費額度），所有開發與架構驗證一律走 Codex Cloud 或已核准零額外成本管道。
- **絕不自行合併或越權部署**：PDC 僅負責產出架構文件、骨架 PR 與驗證證據；**嚴禁自行 merge、squash、rebase、force-push 或越權部署**，所有正式合併須先取得董事長 `CHAIRMAN-APPROVED <SHA>` 並留下分支保護替代紀錄，依規由總經理（GM）以標準 `--merge` 執行。
- **絕不重複寫入外部系統與洩漏機密**：外部公版與雙軌歸檔維持唯讀邊界；嚴守零機密、零個資、零商業底價外洩。

## 6. SSOT 提交流程與簽核格式
1. 本文件隨 PDC 整合批次，以單一治理分支 `doc/pdc-10-departments-ssot` 開立 PR #44 至 `xk2022/company-brain-docs` 的 `main`；後續新增或修訂文件分支一律依 `DOCUMENT_GOVERNANCE.md` 命名為 `doc/<XS或XKS編號>-<slug>`。
2. PR 本文最前方附上標準經手紀錄片段，並由獨立角色完成覆核，附上變更摘要與驗證證據。
3. `02_ORGANIZATION/` 屬 B-04 治理凍結範圍；本批次依董事長 2026-12-18 15:49（UTC+8）「我同意寫入」之凍結例外裁示辦理。
4. 取得董事長逐次合併核准 `CHAIRMAN-APPROVED <SHA>`（`<SHA>` 須等於合併時的 PR Head SHA），並於合併前留下分支保護替代紀錄。
5. 由總經理（GM）以標準 `--merge` 合併入 `main`；`main` 僅作核心文件同步，嚴禁程式分支併入 `main`。
