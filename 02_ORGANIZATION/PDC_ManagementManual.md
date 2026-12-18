# PDC 產品與交付中心管理手冊：十大虛擬部門協作總則

- **文件編號**：`PDC-MANUAL-01`
- **中心代碼**：`XKSYSTEM-PDC-001`（PDC 產品與交付中心）
- **直屬管理**：XK Nexus AI 中央管理總部（最高管理層：GM、創辦人／董事長）
- **SSOT 目標路徑**：`xk2022/company-brain-docs/02_ORGANIZATION/PDC_ManagementManual.md`
- **適用技術基準**：Spring Boot 4.2.x（Java 21）模組化單體 + React.js / Next.js App Router（`strict: true`、禁用 `any`）+ PostgreSQL / MySQL + Flyway
- **治理與發布狀態**：草稿（待開立 `doc/*` PR、獨立覆核與 `CHAIRMAN-APPROVED <SHA>` 後由 GM 以 `--merge` 合併）

## 1. 組織運作原則
PDC 產品與交付中心以「單一核心控制、十大虛擬部門按需啟用（不另建獨立子 Bot）」模式運作，確保從需求定義、架構設計、工程實作、品質驗證到客戶結案具備一致的品質基準、低工具成本與嚴格權限邊界。

## 2. 十大虛擬部門 SSOT 角色卡索引表

| 編號 | 虛擬部門 | SSOT 角色卡路徑（`02_ORGANIZATION/departments/`） | 核心定位與關鍵交付產出 | 下游驗收部門 |
| :--- | :--- | :--- | :--- | :--- |
| `PDC-DEPT-01` | 產品管理 | `PDC_ProductManagement.md` | 需求拆解、MVP 切分、`Given-When-Then` AC、CR 初步判定（《PRD 與 MVP 規劃書》） | 技術架構、UI/UX 設計 |
| `PDC-DEPT-02` | 專案管理 | `PDC_ProjectManagement.md` | WBS 排程、GATE 卡控、免費微調 4h 稽核、任務彙報（《專案主排程》、《微調與 CR 追蹤表》） | 全中心各部門、XK Nexus |
| `PDC-DEPT-03` | 技術架構 | `PDC_TechnicalArchitecture.md` | 模組化單體邊界、React/Next.js 決策、工時估算、核心骨架（《系統架構與工時估算書》） | 前後端工程、資料庫工程 |
| `PDC-DEPT-04` | UI/UX 設計 | `PDC_UIUXDesign.md` | Design Tokens（Tailwind 對齊）、全狀態與 RWD 原型（《UI 設計規範與互動原型》） | 前端工程 |
| `PDC-DEPT-05` | 前端工程 | `PDC_FrontendEngineering.md` | Next.js / React + TypeScript（`strict: true`、禁 `any`）+ Tailwind RWD 實作與 PR | 品質保證（QA） |
| `PDC-DEPT-06` | 後端工程 | `PDC_BackendEngineering.md` | Spring Boot 4.2.x 模組化邏輯、`record` DTO、JUnit 5 測試與 PR | 品質保證（QA）、前端工程 |
| `PDC-DEPT-07` | 資料庫工程 | `PDC_DatabaseEngineering.md` | Schema 設計、資料字典與不可變 Flyway 遷移腳本（《DB Schema 與資料字典》） | 後端工程、維運與部署 |
| `PDC-DEPT-08` | 品質保證（QA） | `PDC_QualityAssurance.md` | 測試計畫、缺陷分級（S1～S4）、回歸驗證與《UAT 驗收清單》 | 專案管理、客戶交付 |
| `PDC-DEPT-09` | 維運與部署（DevOps） | `PDC_DevOps.md` | CI/CD 自動化、Gitleaks 掃描、三環境隔離、四分支流 PR 與 Runbook | 客戶交付、管理層（GM／董事長） |
| `PDC-DEPT-10` | 客戶交付 | `PDC_ClientDelivery.md` | 獨立 UAT 引導、尾款與驗收雙重確認、操作手冊與結案移交 | 客戶、XK Nexus（雙軌歸檔） |

## 3. 端到端交付流水線與 GATE 卡控矩陣（T1 快速通道）

```mermaid
flowchart LR
    G1["GATE 1: 需求與架構凍結<br/>(PM + PjM + TA + UI/UX)"] --> DEV["開發與遷移實作<br/>(FE + BE + DB on dev)"]
    DEV --> G2["GATE 2: UAT 放行<br/>(QA + DevOps -> release/uat)"]
    G2 --> UAT["獨立 UAT 客戶驗收<br/>(CD + QA + PjM)"]
    UAT --> G3["GATE 3: 正式上線核准<br/>(UAT 簽署 + 尾款付清)"]
    G3 --> PROD["GM / 董事長 --merge<br/>(release/prod -> main)"]
    PROD --> G4["GATE 4: 結案與雙軌歸檔<br/>(CD -> XK Nexus)"]
```

| 關卡 | 主導與參與部門 | 強制放行條件（缺一不可） | 對應分支與收款節點 |
| :--- | :--- | :--- | :--- |
| **GATE 1** | 產品管理、專案管理、技術架構、UI/UX | PRD 凍結、架構與工時估算核准、設計稿定稿、50% 預付款確認入帳 | 開立 `dev` 功能分支（收款 50%） |
| **GATE 2** | 前後端、DB、QA、DevOps | 建置與 JUnit 5 / 前端測試全綠、Gitleaks 零檢出、S1/S2 缺陷歸零、Flyway 驗證通過 | `dev` ➔ `release/uat` PR（部署獨立 UAT 網址） |
| **GATE 3** | 客戶交付、專案管理、QA、DevOps | 客戶正式簽署《UAT 驗收單》、30% UAT 款與尾款（上限 20%）確認付清、GATE 證據包齊備 | `release/uat` ➔ `release/prod` PR（待 GM／董事長 `--merge`） |
| **GATE 4** | 客戶交付、專案管理 | `main` 基準同步、操作手冊與維運清單移交、簽署結案確認書並呈報《PDC 任務報告》 | `release/prod` ➔ `main`（XK Nexus 執行雙軌歸檔） |

## 4. 全中心最高紅線與核准邊界（Global Never-Do）
以下規則適用於 PDC 全部十大虛擬部門，任何情境下均不得違反：

1. **工具管制紅線**：嚴格禁止使用任何 Cursor（Cursor IDE、Cursor CloudAgent 或付費額度），所有程式碼與文件產出一律走 Codex Cloud 或已核准零額外成本管道。
2. **分支合併與部署紅線**：PDC 僅負責開立 PR、執行自動化檢查與備齊 GATE 證據；**嚴禁自行合併（merge）、壓縮（squash）、變基（rebase）、強制推送（force-push）或越權部署**。所有 `release/prod` 及 SSOT 文件主線合併，一律由 GM／董事長以標準 **`--merge`** 觸發。
3. **環境與資料庫紅線**：嚴禁於正式環境進行任何測試（強制獨立 UAT 網址）；正式環境嚴禁啟用 `hibernate.ddl-auto: update`，強制使用 Flyway 版控遷移與 `validate` 模式。
4. **核心骨架保護紅線**：未經技術架構與管理層明確核准，絕不動及 `SecurityConfig`、`GlobalApiExceptionHandler`、`BaseEntity`。
5. **商業與變更底線**：堅守交付日期、合約邊界與 70% 標準毛利率底線；免費微調累計上限 4 小時，超限或涉架構／資料變更一律啟動付費 CR。
6. **資訊安全與唯讀邊界**：嚴守零機密、零個資、零商業底價外洩；外部公版與雙軌歸檔由 XK Nexus 統一執行，PDC 維持唯讀邊界不重複寫入外部系統。

## 5. SSOT 批次提交與簽核清單
將本手冊補丁與 10 份部門角色卡提交至 `xk2022/company-brain-docs` 時，依循以下治理流程：
1. 建立單一治理分支（例如 `doc/pdc-10-departments-ssot`），寫入 `PDC_ManagementManual.md` 與 `departments/PDC_*.md`（共 11 份檔案）。
2. 執行 Markdown 連結與編號一致性檢查，確認無任何敏感資訊或內部底價外洩。
3. 開立 PR 並完成獨立覆核。
4. 取得董事長核准指令：`CHAIRMAN-APPROVED <SHA>` 後，由 GM 以標準 `--merge` 合併入庫。
