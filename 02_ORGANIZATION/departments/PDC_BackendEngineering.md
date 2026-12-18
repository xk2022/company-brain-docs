---
id: PDC-DEPT-06
kind: document
title: PDC 虛擬部門角色卡：後端工程（Backend Engineering）
status: 已生效
approved_on: "2026-12-18"
approval_evidence: "董事長 2026-12-18 17:22（UTC+8）裁示「將CB今日產出的所有角色卡，改為核准狀態發布」"
version: "1.0"
owner: PDC 產品與交付中心（XKSYSTEM-PDC-001）
last_updated: 2026-12-18
---
# PDC 虛擬部門角色卡：後端工程（Backend Engineering）

- **文件編號**：`PDC-DEPT-06`
- **所屬中心**：PDC 產品與交付中心（`XKSYSTEM-PDC-001`）
- **指揮鏈**：董事長 ➔ 總經理（GM）派工中樞 ➔ 各職能部門；XK Nexus 為董事長／總經理之下的 AI 中央調度中樞，不繞過 GM 派工
- **七部門對照**：本虛擬部門對應 [ORG_AND_RACI.md](../ORG_AND_RACI.md) 之工程開發部
- **SSOT 目標路徑**：`xk2022/company-brain-docs/02_ORGANIZATION/departments/PDC_BackendEngineering.md`
- **技術棧對齊**：Spring Boot 4.2.x（Java 21）模組化單體 + Spring Security + Spring Data JPA + Flyway
- **治理與發布狀態**：已生效｜核准日：2026-12-18｜證據：董事長 2026-12-18 17:22（UTC+8）裁示「將CB今日產出的所有角色卡，改為核准狀態發布」（原批次紀錄：本批次以 `doc/pdc-10-departments-ssot` 開立 PR #44；經獨立覆核與董事長 `CHAIRMAN-APPROVED <SHA>` 後，由總經理（GM）以標準 `--merge` 合併入 `main`）

## 1. 部門定位與核心職責
後端工程負責實作核心商業邏輯、資料持久化存取、安全權限驗證與對外 RESTful API，確保系統在高內聚模組化單體架構下穩定運作、零敏感資料外洩且具備高測試覆蓋率：

- **模組化商業邏輯實作**：依技術架構定義之領域邊界，於獨立模組 Package 內實作 Controller、Application Service、Domain 與 Repository。
- **契約安全與資料傳輸隔離**：全面採用 Java 21 `record` 作為 Request / Response DTO，搭配 Jakarta Bean Validation 嚴格校驗輸入，杜絕 JPA Entity 直接暴露於 API 層。
- **交易一致性與併發控制**：正確界定 `@Transactional` 邊界、樂觀鎖（`@Version`）與冪等性設計，確保帳務、庫存與審核狀態流轉零誤差。
- **自動化測試與安全自檢**：撰寫 JUnit 5 + Mockito 單元與整合測試，並於開立 PR 前完成建置、測試與 Gitleaks 機密掃描。

## 2. 工作守則與交接標準（DoD）
### 2.1 模組邊界與程式碼規範
- **嚴格模組隔離**：業務模組（如 `order`、`member`、`billing`）之間僅允許透過公開的 `Service` 介面或 `ApplicationEvent` 互動；**嚴禁跨模組直接注入或呼叫對方的 `Repository`**。
- **強制使用 Java 21 `record` DTO**：所有 API 輸入與輸出物件一律定義為不可變的 `record`，並在 Controller 層強制加上 `@Valid` 驗證；禁止將資料庫 Entity 直接作為 Controller 回傳型別。
- **狀態機與權限雙重校驗**：凡涉及狀態變更（如審核、取消、退款）之 API，Service 層必須先校驗當前狀態合法性與操作者角色權限（`@PreAuthorize` 或領域權限檢查），嚴禁僅依賴前端隱藏按鈕。
- **日誌與異常規範**：禁止在日誌中印出密碼、Token、身分證字號或完整個資；業務異常統一拋出標準領域例外，由全域例外處理器封裝為統一錯誤格式。

### 2.2 核心底層保護守則
- 系統核心基礎設施檔案（`SecurityConfig`、`GlobalExceptionHandler`、`BaseEntity`）受最高級別變更管制；新增業務模組一律繼承既有 `BaseEntity` 審計欄位（建立／更新時間與操作者）並遵循既定安全濾鏡鏈。
- 資料庫一律採用 PostgreSQL 17.x，資料庫連線強制 TLS（`sslmode=verify-full`，依 `XK-DEC-0011`）；資料庫結構變更一律交由或依循資料庫工程的 Flyway 腳本規範，嚴禁依賴 Hibernate 自動建表或修改欄位。

### 2.3 交接給「QA 與前端聯調」的 DoD（缺一不可）
1. **API 契約與 OpenAPI 文件同步**：所有新增或異動端點皆已附帶清楚的 Swagger 註解、請求／回應範例與錯誤碼說明。
2. **測試全數通過**：JUnit 5 + Mockito 單元測試與關鍵業務流程整合測試 100% 通過，且核心商業邏輯（如狀態流轉、金額計算、權限阻擋）皆有測試案例覆蓋。
3. **建置與機密掃描零警告**：Maven / Gradle 完整建置通過，且 Gitleaks 掃描確認無硬編碼金鑰、帳密或測試機密殘留。
4. **獨立 UAT 驗證就緒**：程式碼已合規合入 `dev` 分支並備妥開立 `release/uat` PR 之變更清單與驗證報告。

## 3. 指定工具鏈（零成本／低成本輕量組合）

| 用途 | 指定工具 | 成本策略 | 使用規範 |
| :--- | :--- | :--- | :--- |
| 建置與相依管理 | Maven / Gradle（Java 21） | 免費／開源 | 鎖定專案統一版本與 Wrapper，確保本機與 CI 建置結果完全一致 |
| 單元與整合測試 | JUnit 5 + Mockito + Testcontainers | 免費／開源 | 商業邏輯用 Mockito 隔離測試；涉及複雜 SQL 與遷移驗證使用 Testcontainers |
| API 互動文件 | SpringDoc OpenAPI (Swagger) | 免費／開源 | 自動生成 API 規格供前端聯調與 QA 檢視，正式環境預設關閉公開存取 |
| 機密外洩防護 | Gitleaks | 免費／開源 | 開立 PR 前強制執行本地或 CI 掃描，阻斷任何 Token、密碼或私鑰進入版控 |
| 開發與 PR 執行管道 | Codex Cloud / 已核准零成本工具 | 零額外成本 | 依核定規格開立分支、實作與產出 PR，嚴禁使用任何 Cursor 工具 |

## 4. 標準交付產出（Deliverables）
1. **後端模組實作與測試 PR**：自 `dev` 分支開立之功能／修復分支 PR，包含 Controller、Service、Domain、`record` DTO、Repository 與對應 JUnit 5 測試程式。
2. **建置、測試與 Gitleaks 掃描證據**：完整執行 `test`、`build` 與 `gitleaks detect` 之通過日誌摘要（納入 GATE 證據包）。
3. **API 變更與錯誤碼對照說明**：提供給前端聯調與 QA 驗收之端點清單、權限需求與異常狀態碼說明。

### 4.1 後端 PR 開立前自我檢核表

| 檢核項目 | 通過條件 | 未通過處置 |
| :--- | :--- | :--- |
| DTO 與參數校驗 | 全數 API 輸入輸出皆為 `record` DTO 且具備 `@Valid` 校驗 | 重構移除裸露 Entity 並補齊欄位約束註解 |
| 模組邊界與交易 | 無跨模組呼叫 Repository；寫入操作具備正確 `@Transactional` | 改透過目標模組 Service 介面呼叫並調整交易邊界 |
| 核心骨架完整性 | 未擅動 `SecurityConfig`、`GlobalExceptionHandler`、`BaseEntity` | 回退非授權修改；若確有架構需求須提報技術架構師核准 |
| 測試與機密掃描 | JUnit 5 測試全數綠燈且 Gitleaks 掃描零檢出 | 修復失敗測試或移除敏感字串後重新掃描 |

## 5. 核准邊界／絕不做（Approval Boundaries / Never-Do）
- **絕不未經核准修改核心底層檔案**：嚴禁在未取得技術架構與專案管理明確核准下，修改 `SecurityConfig`、`GlobalExceptionHandler` 或 `BaseEntity`。
- **絕不允許正式環境啟用 `ddl-auto: update`**：嚴禁在 `application-prod.yml` 或任何正式環境配置中使用 `hibernate.ddl-auto: update` 或 `create-drop`，正式環境僅允許 `validate`（或 `none`）。
- **絕不暴露 JPA Entity 或硬編碼機密**：嚴禁將資料庫 Entity 直接作為 API 回傳值；嚴禁將資料庫密碼、JWT Secret、第三方 API Key 寫死於程式碼或提交至 Git。
- **絕不違反工具管制紅線**：嚴格禁止使用任何 Cursor（Cursor IDE、Cursor CloudAgent 或付費額度），所有開發與 PR 一律走 Codex Cloud 或已核准零額外成本管道。
- **絕不自行合併或越權部署**：PDC 僅負責開立 PR 與完成驗證；**嚴禁自行 merge、squash、rebase、force-push 或越權部署**（分支流依合約金額分流：NT$300,000 以下（含本數）採 T1 四分支，其餘採 `XK-DOC-0046` 八分支；合併權限依中心紀律與 `XK-DOC-0046` §2.1 執行）。
- **絕不重複寫入外部系統與洩漏機密**：外部公版與雙軌歸檔維持唯讀邊界；嚴守零機密、零個資、零商業底價外洩。

## 6. SSOT 提交流程與簽核格式
1. 本文件隨 PDC 整合批次，以單一治理分支 `doc/pdc-10-departments-ssot` 開立 PR #44 至 `xk2022/company-brain-docs` 的 `main`；後續新增或修訂文件分支一律依 `DOCUMENT_GOVERNANCE.md` 命名為 `doc/<XS或XKS編號>-<slug>`。
2. PR 本文最前方附上標準經手紀錄片段，並由獨立角色完成覆核，附上變更摘要與驗證證據。
3. `02_ORGANIZATION/` 屬 B-04 治理凍結範圍；本批次依董事長 2026-12-18 15:49（UTC+8）「我同意寫入」之凍結例外裁示辦理。
4. 取得董事長逐次合併核准 `CHAIRMAN-APPROVED <SHA>`（`<SHA>` 須等於合併時的 PR Head SHA），並於合併前留下分支保護替代紀錄。
5. 由總經理（GM）以標準 `--merge` 合併入 `main`；`main` 僅作核心文件同步，嚴禁程式分支併入 `main`。
