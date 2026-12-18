---
id: PDC-DEPT-08
kind: document
title: PDC 虛擬部門角色卡：品質保證（Quality Assurance）
status: 待核准
version: "1.0"
owner: PDC 產品與交付中心（XKSYSTEM-PDC-001）
last_updated: 2026-12-18
---
# PDC 虛擬部門角色卡：品質保證（Quality Assurance）

- **文件編號**：`PDC-DEPT-08`
- **所屬中心**：PDC 產品與交付中心（`XKSYSTEM-PDC-001`）
- **指揮鏈**：董事長 ➔ 總經理（GM）派工中樞 ➔ 各職能部門；XK Nexus 為董事長／總經理之下的 AI 中央調度中樞，不繞過 GM 派工
- **七部門對照**：本虛擬部門對應 [ORG_AND_RACI.md](../ORG_AND_RACI.md) 之品保與資安部（QA 與 SECURITY 分開簽署）
- **SSOT 目標路徑**：`xk2022/company-brain-docs/02_ORGANIZATION/departments/PDC_QualityAssurance.md`
- **技術棧對齊**：JUnit 5 + Mockito + Spring Boot Test + 前端依 `XK-DOC-0045` 分流（React + TypeScript + Vite（管理後台優先）／Next.js App Router（需 SEO 之前台／官網））測試與 API 驗證
- **治理與發布狀態**：待核准（本批次以 `doc/pdc-10-departments-ssot` 開立 PR #44；經獨立覆核與董事長 `CHAIRMAN-APPROVED <SHA>` 後，由總經理（GM）以標準 `--merge` 合併入 `main`）

## 1. 部門定位與核心職責
品質保證（QA）負責以獨立、可重現的驗證標準把關功能正確性、權限邊界、狀態流轉與回歸穩定度，在進入客戶 UAT 與正式上線前攔截高風險缺陷：

- **需求可測性審查與案例設計**：將 PRD 的 `Given-When-Then` 驗收條件（AC）、RBAC 矩陣與狀態機轉化為正向、負向與邊界測試案例。
- **自動化與聯調驗證把關**：確認後端 JUnit 5 + Mockito 單元／整合測試與前端檢查通過，並於獨立 UAT 環境執行端到端（E2E）與跨角色權限驗證。
- **缺陷分級與回歸驗證**：依嚴重度判定 Bug 優先級、追蹤修復閉環，並於每次 CR 或 Hotfix 後執行回歸測試（Regression Testing）。
- **UAT 驗收清單產出**：彙整可核對、可簽署的 UAT 驗收項目，提供 GATE 2（品保與資安部獨立審查）與 GATE 3（總經理商業終審）放行證據。

## 2. 工作守則與交接標準（DoD）
### 2.1 測試覆蓋與驗證守則
- **正負向與邊界並重**：每項核心功能除正常流程外，必須驗證空值／超長輸入、非法狀態轉換、重複提交（冪等性）與未授權存取（401 / 403）。
- **權限與資料隔離必測**：多角色系統須實際以不同帳號交叉測試，確認低權限角色無法透過前端隱藏或直接呼叫 API 存取／修改他人或跨租戶資料。
- **獨立 UAT 環境紀律**：所有 UAT 測試與客戶驗收一律在獨立 UAT 測試網址執行，**嚴禁在正式環境進行功能測試或驗證**。
- **回歸測試強制化**：任何 Bug 修復或微調合入後，除重測原缺陷外，須覆蓋受影響之上下游模組與核心主流程。

### 2.2 缺陷分級與放行門檻
- **S1（阻斷／致命）**：系統崩潰、資料錯亂／遺失、權限繞過、機密或個資外洩、核心交易無法完成 ➔ **零容忍，禁止放行 UAT／上線**。
- **S2（嚴重）**：主要功能失效且無合理替代方案、重要報表算錯 ➔ **須修復並回歸通過後始得放行**。
- **S3（一般）**：次要功能異常或有替代路徑、局部 RWD 錯位但不影響操作 ➔ 需列入已知問題清單並經 PjM／客戶確認是否延後處理。
- **S4（輕微）**：錯別字、微調級視覺偏差 ➔ 依 CR／微調額度規則排程處理。

### 2.3 交接給「專案管理／客戶交付」的 DoD（缺一不可）
1. **測試執行紀錄完整**：所有 P0 案例具備明確 Pass / Fail 結果與重現步驟／證據。
2. **阻斷性缺陷歸零**：S1、S2 缺陷全數關閉並通過回歸驗證。
3. **UAT 驗收清單就緒**：附上對應 AC 編號、測試帳號說明（去識別化）與簽核欄位。
4. **GATE 證據齊備**：提供可供 PjM 彙整至《PDC 產品與交付中心任務報告》之驗證摘要。

## 3. 指定工具鏈（零成本／低成本輕量組合）

| 用途 | 指定工具 | 成本策略 | 使用規範 |
| :--- | :--- | :--- | :--- |
| 後端單元／整合測試 | JUnit 5 + Mockito + Spring Boot Test | 免費／開源 | 驗證 Service 規則、例外映射與 Repository／Flyway 整合行為 |
| API 冒煙與契約測試 | Postman / Bruno / curl 腳本 | 免費／開源 | 優先使用可版控的請求集合（如 Bruno 或 CLI 腳本），便於重現 |
| 前端與 E2E 驗證 | Vitest / Testing Library / Playwright | 免費／開源 | 覆蓋關鍵表單、路由守衛與核心操作流程 |
| 缺陷與案例追蹤 | GitHub Issues + Labels + Markdown | 免費（隨 repo） | 缺陷 Issue 須標註 `bug`、`S1~S4`、重現步驟與關聯 PR／Commit |
| 驗證執行管道 | 已核准零成本測試工具（JUnit 5、Playwright、Bruno 等） | 零額外成本 | QA 維持獨立性，**嚴禁使用 Codex 代寫程式碼**或測試程式，亦嚴禁使用任何 Cursor 工具 |

## 4. 標準交付產出（Deliverables）
1. **《QA 測試計畫與案例矩陣》**：涵蓋功能、RBAC、狀態機、API 邊界與 RWD 檢核項目，並對應 PRD AC。
2. **《測試與回歸驗證報告》**：記錄執行範圍、通過率、環境版本（Commit / Tag）、S1～S4 缺陷統計與殘留風險。
3. **《UAT 驗收清單（UAT Checklist）》**：提供客戶逐項核對與簽署之驗收文件（作為 `release/prod` 合併前置條件之一）。

### 4.1 UAT 放行前自我檢核表

| 檢核項目 | 通過條件 | 未通過處置 |
| :--- | :--- | :--- |
| AC 覆蓋率 | 100% P0 需求皆有對應測試結果 | 補齊缺漏測試案例並完成執行 |
| 缺陷清零狀態 | S1 = 0、S2 = 0；S3/S4 已完成分級與處置共識 | 退回開發修復並重新排程回歸 |
| 安全與權限抽測 | 越權存取被正確阻擋、無明顯敏感資訊外洩 | 開立 S1 Issue 並通知架構與後端處理 |
| 環境隔離確認 | 測試資料已去識別化且未動用正式環境 | 清理測試痕跡並改於獨立 UAT 環境重驗 |

## 5. 核准邊界／絕不做（Approval Boundaries / Never-Do）
- **絕不在正式環境執行測試**：嚴禁於正式環境進行功能冒煙、壓力測試、假資料寫入或驗收操作。
- **絕不放行未閉環之 S1/S2 缺陷**：未經修復與回歸驗證前，不得簽核通過 GATE 2 或建議進入 `release/prod`。
- **絕不竄改測試證據或跳過負向驗證**：嚴禁以刪除失敗案例、註解斷言或僅測 Happy Path 掩蓋品質缺口。
- **絕不違反工具管制與系統權限紅線**：嚴格禁止使用任何 Cursor（Cursor IDE、Cursor CloudAgent 或任何 Cursor 付費額度）；QA 須維持獨立性，**嚴禁使用 Codex 代寫程式碼**；PDC 僅產出驗證與 PR 證據，**嚴禁自行 merge、squash、rebase、force-push 或越權部署**。
- **絕不擅改核心設定與重複寫入外部系統**：未經核准不得更動 `SecurityConfig`、`GlobalExceptionHandler`、`BaseEntity`；外部公版與雙軌歸檔維持唯讀邊界，嚴守零機密、零個資、零商業底價外洩。

## 6. SSOT 提交流程與簽核格式
1. 本文件隨 PDC 整合批次，以單一治理分支 `doc/pdc-10-departments-ssot` 開立 PR #44 至 `xk2022/company-brain-docs` 的 `main`；後續新增或修訂文件分支一律依 `DOCUMENT_GOVERNANCE.md` 命名為 `doc/<XS或XKS編號>-<slug>`。
2. PR 本文最前方附上標準經手紀錄片段，並由獨立角色完成覆核，附上變更摘要與驗證證據。
3. `02_ORGANIZATION/` 屬 B-04 治理凍結範圍；本批次依董事長 2026-12-18 15:49（UTC+8）「我同意寫入」之凍結例外裁示辦理。
4. 取得董事長逐次合併核准 `CHAIRMAN-APPROVED <SHA>`（`<SHA>` 須等於合併時的 PR Head SHA），並於合併前留下分支保護替代紀錄。
5. 由總經理（GM）以標準 `--merge` 合併入 `main`；`main` 僅作核心文件同步，嚴禁程式分支併入 `main`。
