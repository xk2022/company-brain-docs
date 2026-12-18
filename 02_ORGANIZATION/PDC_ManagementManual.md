---
id: PDC-MANUAL-01
kind: document
title: PDC 產品與交付中心管理手冊：十大虛擬部門協作總則
status: 待核准
version: "1.0"
owner: PDC 產品與交付中心（XKSYSTEM-PDC-001）
last_updated: 2026-12-18
---
# PDC 產品與交付中心管理手冊：十大虛擬部門協作總則

- **文件編號**：`PDC-MANUAL-01`
- **中心代碼**：`XKSYSTEM-PDC-001`（PDC 產品與交付中心）
- **指揮鏈**：董事長 ➔ 總經理（GM）派工中樞 ➔ 各職能部門（詳見 §1.1）
- **SSOT 目標路徑**：`xk2022/company-brain-docs/02_ORGANIZATION/PDC_ManagementManual.md`
- **適用技術基準**：Spring Boot 4.2.x（Java 21）模組化單體 + 前端依 `XK-DOC-0045` 分流（React + TypeScript + Vite（管理後台優先）／Next.js App Router（需 SEO 之前台／官網））（`strict: true`、禁用 `any`）+ PostgreSQL 17.x（資料庫連線強制 TLS，依 `XK-DEC-0011`）+ Flyway
- **治理與發布狀態**：待核准（本批次以 `doc/pdc-10-departments-ssot` 開立 PR #44；經獨立覆核與董事長 `CHAIRMAN-APPROVED <SHA>` 後，由總經理（GM）以標準 `--merge` 合併入 `main`）

## 1. 組織運作原則
PDC 產品與交付中心以「單一核心控制、十大虛擬部門按需啟用（不另建獨立子 Bot）」模式運作，確保從需求定義、架構設計、工程實作、品質驗證到客戶結案具備一致的品質基準、低工具成本與嚴格權限邊界。

### 1.1 指揮鏈與七部門對照（依 [ORG_AND_RACI.md](ORG_AND_RACI.md)）
- **指揮鏈**：嚴格遵循「**董事長 ➔ 總經理（GM）派工中樞 ➔ 各職能部門**」。董事長為唯一最高決策者；總經理（GM）為唯一的立案與派工中樞，統一向董事長回報；各職能部門只接 GM 派工、只向 GM 回報。
- **XK Nexus 定位**：XK Nexus 為董事長／總經理之下的 AI 中央調度中樞，負責路由判定、跨中心協作彙整與雙軌歸檔，**不得繞過總經理（GM）派工中樞**，亦不取代 GM 之立案、派工、合併與回報權責。
- **七部門對照**：PDC 十大虛擬部門為工作內容之分組，不另設部門或子 Bot，其主責單位依 `ORG_AND_RACI.md` §2 對照如下：

| PDC 虛擬部門 | 對照 `ORG_AND_RACI.md` 七部門主責單位 |
| :--- | :--- |
| `PDC-DEPT-01` 產品管理 | 業務與需求部（PRD 撰寫）；範圍凍結、優先序與 CR 判定由總經理（GM） |
| `PDC-DEPT-02` 專案管理 | 維運商務部（排程、WBS、風險） |
| `PDC-DEPT-03` 技術架構 | 系統架構部 |
| `PDC-DEPT-04` UI/UX 設計 | 設計部 |
| `PDC-DEPT-05` 前端工程 | 工程開發部 |
| `PDC-DEPT-06` 後端工程 | 工程開發部 |
| `PDC-DEPT-07` 資料庫工程 | 工程開發部 |
| `PDC-DEPT-08` 品質保證（QA） | 品保與資安部（QA 與 SECURITY 分開簽署） |
| `PDC-DEPT-09` 維運與部署（DevOps） | 維運商務部（環境、部署、備份與回滾） |
| `PDC-DEPT-10` 客戶交付 | 維運商務部（UAT 協調、訓練、售後、續約） |

### 1.2 工具權限邊界
- **Cursor 全面禁令**：公司所有人類成員與 AI 一律禁止使用任何 Cursor（Cursor IDE、Cursor CloudAgent 或任何 Cursor 付費額度），適用 PDC 全部十大虛擬部門。
- **Codex 僅限工程開發角色**：Codex Cloud 僅限工程開發角色使用，即技術架構（`PDC-DEPT-03`）、前端工程（`PDC-DEPT-05`）、後端工程（`PDC-DEPT-06`）、資料庫工程（`PDC-DEPT-07`）與維運與部署（`PDC-DEPT-09`）之工程開發作業。產品管理、專案管理、UI/UX 設計、品質保證（QA）與客戶交付等非工程開發部門**嚴禁使用 Codex 或代寫程式碼**；QA 須維持獨立性，嚴禁使用 Codex 代寫程式碼（依 `ORG_AND_RACI.md` §4 第 8 項）。

## 2. 十大虛擬部門 SSOT 角色卡索引表

| 編號 | 虛擬部門 | SSOT 角色卡路徑（`02_ORGANIZATION/departments/`） | 核心定位與關鍵交付產出 | 下游驗收部門 |
| :--- | :--- | :--- | :--- | :--- |
| `PDC-DEPT-01` | 產品管理 | `PDC_ProductManagement.md` | 需求拆解、MVP 切分、`Given-When-Then` AC、CR 初步判定（《PRD 與 MVP 規劃書》） | 技術架構、UI/UX 設計 |
| `PDC-DEPT-02` | 專案管理 | `PDC_ProjectManagement.md` | WBS 排程、GATE 卡控、免費微調 4h 稽核、任務彙報（《專案主排程》、《微調與 CR 追蹤表》） | 全中心各部門、總經理（GM） |
| `PDC-DEPT-03` | 技術架構 | `PDC_TechnicalArchitecture.md` | 模組化單體邊界、前端分流決策（React + Vite／Next.js）、工時估算、核心骨架（《系統架構與工時估算書》） | 前後端工程、資料庫工程 |
| `PDC-DEPT-04` | UI/UX 設計 | `PDC_UIUXDesign.md` | Design Tokens（Tailwind 對齊）、全狀態與 RWD 原型（《UI 設計規範與互動原型》） | 前端工程 |
| `PDC-DEPT-05` | 前端工程 | `PDC_FrontendEngineering.md` | React + TypeScript + Vite（管理後台）／Next.js App Router（需 SEO 前台）（`strict: true`、禁 `any`）+ Tailwind RWD 實作與 PR | 品質保證（QA） |
| `PDC-DEPT-06` | 後端工程 | `PDC_BackendEngineering.md` | Spring Boot 4.2.x 模組化邏輯、`record` DTO、JUnit 5 測試與 PR | 品質保證（QA）、前端工程 |
| `PDC-DEPT-07` | 資料庫工程 | `PDC_DatabaseEngineering.md` | PostgreSQL 17.x Schema 設計、資料字典與不可變 Flyway 遷移腳本（《DB Schema 與資料字典》） | 後端工程、維運與部署 |
| `PDC-DEPT-08` | 品質保證（QA） | `PDC_QualityAssurance.md` | 測試計畫、缺陷分級（S1～S4）、回歸驗證與《UAT 驗收清單》 | 專案管理、客戶交付 |
| `PDC-DEPT-09` | 維運與部署（DevOps） | `PDC_DevOps.md` | CI/CD 自動化、Gitleaks 掃描、三環境隔離、分支流 PR 與 Runbook | 客戶交付、管理層（GM／董事長） |
| `PDC-DEPT-10` | 客戶交付 | `PDC_ClientDelivery.md` | 獨立 UAT 引導、尾款與驗收雙重確認、操作手冊與結案移交 | 客戶、總經理（GM）與 XK Nexus（雙軌歸檔） |

## 3. 端到端交付流水線與 GATE 卡控矩陣

### 3.1 GATE 定義（嚴格對齊總部庫 `XK-DOC-0083`）
公司品保關卡僅有三層，本手冊不得另行增訂或改寫：

| 關卡 | 定義（`XK-DOC-0083`） | 執行角色 |
| :--- | :--- | :--- |
| **GATE 1** | **執行者自測** | 工程開發部（設計類產出為設計部） |
| **GATE 2** | **品保與資安部獨立審查** | XK 品保與資安部 |
| **GATE 3** | **總經理商業終審** | XK SYSTEM 總經理 |

正式上線後之交付與結案作業稱為「**專案交付里程碑（結案驗收）**」，不屬於 GATE，亦不另設其他 GATE（`XK-DOC-0083` 僅定義 GATE 1 至 GATE 3）。

### 3.2 分支流適用範圍
- **T1 快速通道（四分支）**：僅適用**合約金額 NT$300,000 以下（含本數）**之中小型專案，分支為 `dev`、`release/uat`、`release/prod`（另加工作分支），推進路徑為 `dev` ➔ `release/uat` ➔ `release/prod`；豁免 `sit`、`release/dev`、`release/sit` 與 `uat` 分支（依總部庫 `XK-DOC-0046` T1 快速通道）。
- **一般專案（八分支）**：合約金額超過 NT$300,000 或其他一般專案，依總部庫 `XK-DOC-0046`（`development-workflow.md`）採完整八分支流程：`feat/*` ➔ `dev` ➔ `release/dev` ➔ `sit` ➔ `release/sit` ➔ `uat` ➔ `release/uat` ➔ `release/prod`。
- **`main` 定位**：`main` **僅作核心文件同步**（`doc/*` PR），**嚴禁任何程式分支併入 `main`**；`main` 合併權唯一授予總經理（GM），須先取得董事長 `CHAIRMAN-APPROVED <SHA>` 並留下分支保護替代紀錄後，以標準 `--merge` 合併。

### 3.3 T1 快速通道流程圖

```mermaid
flowchart LR
    DEV["開發與遷移實作<br/>(FE + BE + DB on dev)<br/>GATE 1: 執行者自測"] --> G2["GATE 2: 品保與資安部獨立審查"]
    G2 --> UAT["總經理（GM）--merge<br/>(dev -> release/uat)<br/>董事長 CHAIRMAN-APPROVED SHA"]
    UAT --> CUAT["獨立 UAT 客戶驗收<br/>(客戶正式簽署 UAT 驗收單)"]
    CUAT --> G3["GATE 3: 總經理商業終審<br/>(UAT 簽署 + 尾款付清)"]
    G3 --> PROD["總經理（GM）--merge<br/>(release/uat -> release/prod)<br/>董事長 CHAIRMAN-APPROVED SHA"]
    PROD --> CLOSE["專案交付里程碑（結案驗收）<br/>(CD 交付與雙軌歸檔呈報)"]
```

### 3.4 GATE 卡控矩陣（T1 快速通道）

| 關卡 | 主導與參與部門 | 強制放行條件（缺一不可） | 對應分支與收款節點 |
| :--- | :--- | :--- | :--- |
| **GATE 1（執行者自測）** | 工程開發部（前端、後端、資料庫工程；設計類產出為設計部） | 可正常編譯與建置、無 Lint／型別錯誤、基本業務邏輯可運行、需求項目無遺漏，附完整原始日誌與受測 Head SHA | 工作分支 ➔ `dev` PR（PRD 凍結與 50% 預付款確認入帳後啟動開發） |
| **GATE 2（品保與資安部獨立審查）** | 品保與資安部（QA、DevOps 協作提供證據） | 功能逐條對照 PRD、邊界與異常測試、RWD 跨裝置、OWASP 資安與敏感資料掃描；建置與測試全綠、Gitleaks 零檢出、S1/S2 缺陷歸零、Flyway 驗證通過 | `dev` ➔ `release/uat` PR（經董事長 `CHAIRMAN-APPROVED <SHA>` 後由總經理 `--merge`，部署獨立 UAT 網址） |
| **GATE 3（總經理商業終審）** | 總經理（客戶交付、專案管理、QA、DevOps 備齊證據） | 商業需求完整性與交付文件齊備度核對；客戶正式簽署《UAT 驗收單》、30% UAT 款與尾款（上限 20%）確認付清、GATE 證據包齊備 | `release/uat` ➔ `release/prod` PR（經董事長 `CHAIRMAN-APPROVED <SHA>` 後由總經理 `--merge`，並經人工核准後部署正式環境） |
| **專案交付里程碑（結案驗收，非 GATE）** | 客戶交付、專案管理 | 正式環境穩定、操作手冊與維運清單移交、客戶正式簽署結案確認書並呈報《PDC 任務報告》 | 不涉及程式併入 `main`；`main` 僅接受 `doc/*` 核心文件同步 PR（XK Nexus 依核准執行雙軌歸檔） |

### 3.5 合併核准與分支保護替代紀錄
- **董事長逐次合併核准**：`release/uat`、`release/prod` 與 `main` 之每次合併，皆須董事長於 PR 留下 `CHAIRMAN-APPROVED <SHA>`（`<SHA>` 須等於合併時的 PR Head SHA）；UAT 與正式環境部署亦須經人工核准後始得執行。
- **分支保護替代紀錄**：GitHub 原生分支保護未啟用前，合併 `dev`、`release/*`、`main` 前均須依 `XK-DOC-0083` 與總部庫分支保護替代紀錄規範（`XK-DOC-0081`）於 PR 留下替代紀錄，由該次合併目標分支之授權合併者建立。
- **合併方式**：所有合併一律採用標準 `--merge`（Merge Commit），嚴禁 squash、rebase 或 force-push。

## 4. 全中心最高紅線與核准邊界（Global Never-Do）
以下規則適用於 PDC 全部十大虛擬部門，任何情境下均不得違反：

1. **工具管制紅線**：嚴格禁止使用任何 Cursor（Cursor IDE、Cursor CloudAgent 或付費額度）。Codex Cloud 僅限工程開發角色（技術架構、前端工程、後端工程、資料庫工程、維運與部署）使用；QA 與非工程開發部門嚴禁使用 Codex 或代寫程式碼，文件與非開發作業一律走已核准零額外成本管道。
2. **分支合併與部署紅線**：PDC 僅負責開立 PR、執行自動化檢查與備齊 GATE 證據；**嚴禁自行合併（merge）、壓縮（squash）、變基（rebase）、強制推送（force-push）或越權部署**。`release/uat`、`release/prod` 及 `main` 之合併，須先取得董事長 `CHAIRMAN-APPROVED <SHA>` 並留下分支保護替代紀錄，由總經理（GM）以標準 **`--merge`** 執行；**嚴禁程式分支併入 `main`**。
3. **環境與資料庫紅線**：嚴禁於正式環境進行任何測試（強制獨立 UAT 網址）；資料庫一律採用 PostgreSQL 17.x 並強制 TLS 連線；正式環境嚴禁啟用 `hibernate.ddl-auto: update`，強制使用 Flyway 版控遷移與 `validate` 模式。
4. **核心骨架保護紅線**：未經技術架構與管理層明確核准，絕不動及 `SecurityConfig`、`GlobalExceptionHandler`、`BaseEntity`。
5. **商業與變更底線**：堅守交付日期、合約邊界與 70% 標準毛利率底線；免費微調累計上限 4 小時，超限或涉架構／資料變更一律啟動付費 CR。
6. **資訊安全與唯讀邊界**：嚴守零機密、零個資、零商業底價外洩；外部公版與雙軌歸檔由 XK Nexus 統一執行，PDC 維持唯讀邊界不重複寫入外部系統。客戶文件一律存放於受控 Google Drive（限權限分享），嚴禁對外公開連結分享。

## 5. SSOT 批次提交與簽核清單
將本手冊與 10 份部門角色卡提交至 `xk2022/company-brain-docs` 時，依循以下治理流程：
1. 建立單一治理分支 `doc/pdc-10-departments-ssot`（PR #44）寫入 `PDC_ManagementManual.md` 與 `departments/PDC_*.md`（共 11 份檔案）；後續新增或修訂分支一律依 `DOCUMENT_GOVERNANCE.md` 命名為 `doc/<XS或XKS編號>-<slug>`。
2. PR 本文最前方附上標準經手紀錄片段，執行 Markdown 連結與編號一致性檢查，確認無任何敏感資訊或內部底價外洩。
3. 由獨立角色完成覆核，並以固定首行 PR COMMENT 留存覆核結論。
4. `02_ORGANIZATION/` 屬 B-04 治理凍結範圍（2026-12-17 至 2026-12-31）；本批次依董事長 2026-12-18 15:49（UTC+8）「我同意寫入」之凍結例外裁示辦理。
5. 取得董事長核准 `CHAIRMAN-APPROVED <SHA>`、留下分支保護替代紀錄後，由總經理（GM）以標準 `--merge` 合併入 `main`。
