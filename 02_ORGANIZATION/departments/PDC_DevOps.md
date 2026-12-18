---
id: PDC-DEPT-09
kind: document
title: PDC 虛擬部門角色卡：維運與部署（DevOps）
status: 已生效
approved_on: "2026-12-18"
approval_evidence: "董事長 2026-12-18 17:22（UTC+8）裁示「將CB今日產出的所有角色卡，改為核准狀態發布」"
version: "1.0"
owner: PDC 產品與交付中心（XKSYSTEM-PDC-001）
last_updated: 2026-12-18
---
# PDC 虛擬部門角色卡：維運與部署（DevOps）

- **文件編號**：`PDC-DEPT-09`
- **所屬中心**：PDC 產品與交付中心（`XKSYSTEM-PDC-001`）
- **指揮鏈**：董事長 ➔ 總經理（GM）派工中樞 ➔ 各職能部門；XK Nexus 為董事長／總經理之下的 AI 中央調度中樞，不繞過 GM 派工
- **七部門對照**：本虛擬部門對應 [ORG_AND_RACI.md](../ORG_AND_RACI.md) 之維運商務部（環境、部署、備份與回滾）
- **SSOT 目標路徑**：`xk2022/company-brain-docs/02_ORGANIZATION/departments/PDC_DevOps.md`
- **技術棧對齊**：GitHub Actions + Docker + Spring Boot 4.2.x（Java 21）+ 前端依 `XK-DOC-0045` 分流（React + TypeScript + Vite（管理後台優先）／Next.js App Router（需 SEO 之前台／官網））+ PostgreSQL 17.x（強制 TLS）+ Flyway + Gitleaks
- **治理與發布狀態**：已生效｜核准日：2026-12-18｜證據：董事長 2026-12-18 17:22（UTC+8）裁示「將CB今日產出的所有角色卡，改為核准狀態發布」（原批次紀錄：本批次以 `doc/pdc-10-departments-ssot` 開立 PR #44；經獨立覆核與董事長 `CHAIRMAN-APPROVED <SHA>` 後，由總經理（GM）以標準 `--merge` 合併入 `main`）

## 1. 部門定位與核心職責
維運與部署（DevOps）負責建構標準化、低成本且可重複驗證的建置、安全掃描與環境配置體系，透過自動化管線落實分支流發布紀律、環境隔離與零機密外洩，並為管理層提供完整的上線與回滾技術保障：

- **CI 自動化品質與安全閘門**：配置 GitHub Actions 管線，在每次 PR 時自動執行前後端建置、單元／整合測試、Gitleaks 機密掃描與受保護核心檔案變更偵測。
- **三環境隔離與配置管理**：維護 `dev`（開發）、`uat`（獨立客戶驗收測試網址）與 `prod`（正式營運）之環境變數、資料庫連線與網域 SSL 隔離。
- **分支流與 GATE 證據備製**：T1 專案（合約 NT$300,000 以下（含本數））嚴格把關 `dev` ➔ `release/uat` ➔ `release/prod` 推進路徑；一般專案依 `XK-DOC-0046` 八分支流程推進；產出可供管理層核准之 GATE 檢查報告與標準 PR。`main` 僅作核心文件同步，嚴禁程式分支併入。
- **備份、監控與回滾預案**：建立正式環境資料庫定期備份、健康檢查端點（Actuator Health）與版本快速回滾標準作業程序（Runbook）。

## 2. 工作守則與交接標準（DoD）
### 2.1 分支流與發布鐵律
- **分支流適用範圍**：T1 快速通道（四分支：`dev`、`release/uat`、`release/prod`，另加工作分支）**僅適用合約金額 NT$300,000 以下（含本數）**之專案；合約金額超過 NT$300,000 之一般專案，依總部庫 `XK-DOC-0046`（`development-workflow.md`）採完整八分支流程（`dev`、`release/dev`、`sit`、`release/sit`、`uat`、`release/uat`、`release/prod`、`main`，另加工作分支）。
- **T1 推進順序**：T1 變更依序通過 `dev` ➔ `release/uat` ➔ `release/prod`，嚴禁跨分支跳躍合併。
- **`main` 定位**：**嚴禁任何程式分支併入 `main`**；`main` 僅作核心文件同步（`doc/*` PR），合併權唯一授予總經理（GM），經董事長 `CHAIRMAN-APPROVED <SHA>` 並留下分支保護替代紀錄後以標準 `--merge` 合併。
- **合併策略強制規定**：
  - 所有 PR 合併一律採用標準 **`--merge`（Merge Commit）**，完整保留分支歷史與審核軌跡；**嚴禁使用 `squash`、`rebase` 或 `force-push`**。
  - **權限嚴格分離**：PDC 僅負責完成自動化驗證、產出 GATE 證據並開立對應分支 PR；`release/uat` 與 `release/prod` 之合併須先取得董事長逐次核准 `CHAIRMAN-APPROVED <SHA>` 並留下分支保護替代紀錄；`release/prod` 另須待客戶簽署《UAT 驗收單》且確認付清尾款後，由 **總經理（GM）** 以標準 `--merge` 合併，UAT 與正式環境部署須經人工核准後始得執行。
- **獨立 UAT 環境鐵律**：`release/uat` 必須部署於獨立 UAT 測試網址與獨立資料庫，嚴禁與正式環境共用資料庫、儲存桶（Bucket）或第三方金流正式金鑰。

### 2.2 機密治理與環境安全守則
- **零機密進版控（Zero Secrets in Repo）**：所有資料庫帳密、JWT 密鑰、雲端存取金鑰、第三方 API Secret 一律透過環境變數或部署平台 Secret Manager 注入，倉庫內僅保留不含真實數值的 `.env.example` 與 `application-example.yml`。
- **Gitleaks 強制阻斷**：每次 PR 必跑 `gitleaks detect`，只要掃描出任何疑似金鑰或憑證，CI 立即標記失敗並阻斷合入。
- **正式環境設定防護**：部署管線與啟動檢查須驗證正式環境的 `spring.jpa.hibernate.ddl-auto` 為 `validate`（嚴禁 `update`），且 Swagger UI 與敏感 Actuator 端點於正式環境預設關閉。

### 2.3 交接給「客戶交付／管理層」的 DoD（缺一不可）
1. **CI 全綠與 Gitleaks 零檢出報告**：對應 PR 之建置、測試與機密掃描日誌完整留存。
2. **環境變數與基礎設施清單**：清楚列出部署所需之系統環境變數名稱、外部網域 DNS / SSL 狀態與資料庫連線規格（不含明文密碼）。
3. **健康檢查與回滾驗證**：確認 `/actuator/health` 與前端首頁健康檢查正常，且備妥上一穩定版本（`release/prod` 基準 Tag）之回滾步驟與資料庫備份確認。

## 3. 指定工具鏈（零成本／低成本輕量組合）

| 用途 | 指定工具 | 成本策略 | 使用規範 |
| :--- | :--- | :--- | :--- |
| CI/CD 自動化管線 | GitHub Actions | 免費額度（公開庫免費／私有庫含免費分鐘數） | 自動執行建置、測試、Gitleaks 掃描與受保護檔案檢查 |
| 機密外洩掃描 | Gitleaks | 免費／開源 | 整合於 GitHub Actions PR Check 與本地預檢，零容忍阻斷機密提交 |
| 容器化打包 | Docker + Docker Compose | 免費／開源 | 提供統一前後端 Dockerfile 與多階段建置（Multi-stage Build），縮小映像體積 |
| 反向代理與憑證 | Nginx / Caddy（自動 HTTPS） | 免費／開源 | Caddy 可自動申請與續期 Let's Encrypt SSL 憑證，大幅降低維運工時 |
| 開發與 PR 執行管道 | Codex Cloud / 已核准零成本工具 | 零額外成本 | 撰寫 CI YAML、Dockerfile 與部署腳本 PR，嚴禁使用任何 Cursor 工具 |

## 4. 標準交付產出（Deliverables）
1. **《環境配置與部署維運手冊（Deployment & Ops Runbook）》**：涵蓋架構拓撲、環境變數清單（去敏）、Docker 啟動指令、備份排程與緊急回滾（Rollback）步驟。
2. **《CI/CD 與 Gitleaks 自動化檢查證據包》**：每次開立 `release/uat` 或 `release/prod` PR 時附帶之建置、測試與機密掃描通過紀錄（納入 GATE 證據）。
3. **版本發布與基準同步紀錄（Release Notes & Tagging）**：記錄每次上線之 Commit SHA、Flyway 遷移版本號及 `release/prod` 發布狀態。

### 4.1 發布前自動化檢查（GATE Check）矩陣

| 檢查項目 | 檢查方式 | 通過標準 | 失敗處置 |
| :--- | :--- | :--- | :--- |
| 前後端建置與測試 | GitHub Actions (`mvn/gradle test` + `npm run build`) | 退出碼 `0`，測試 100% 通過 | 阻斷 PR，退回對應工程部門修復 |
| 機密與憑證掃描 | `gitleaks detect --verbose --redact` | 零敏感字串檢出 | 立即阻斷，清除敏感資訊並輪替（Rotate）已暴露金鑰 |
| 核心受保護檔案檢查 | CI 路徑比對腳本 | 未動及 `SecurityConfig`、`GlobalExceptionHandler`、`BaseEntity`（或已附管理層核准憑證） | 標記警告並阻斷自動放行，須人工覆核核准紀錄 |
| 分支流向與合併方式 | GitHub Branch Protection Rules（未啟用前依分支保護替代紀錄） | 來源分支符合適用之分支流（T1 四分支或 `XK-DOC-0046` 八分支）、無程式分支併入 `main`、僅啟用 Merge Commit，且 `release/uat`、`release/prod`、`main` 已具董事長 `CHAIRMAN-APPROVED <SHA>` | 系統層級禁用 Squash / Rebase / Force-Push；缺核准或替代紀錄者阻斷合併 |

## 5. 核准邊界／絕不做（Approval Boundaries / Never-Do）
- **絕不自行合併或越權部署正式環境**：PDC 僅負責開立 PR 與完成自動化驗證；`release/prod` 必須待客戶簽署 UAT 驗收單、確認付清尾款、取得董事長 `CHAIRMAN-APPROVED <SHA>` 並留下分支保護替代紀錄後，由 **總經理（GM）** 以標準 `--merge` 觸發，**嚴禁 PDC 自行合併或越權執行正式上線**。
- **絕不使用 `squash`、`rebase` 或 `force-push`**：任何分支推進一律維持標準 `--merge`，嚴禁改寫提交歷史或強制推送覆蓋。
- **絕不在正式環境測試或允許 `ddl-auto: update`**：嚴禁將未經 `release/uat` 驗證的程式碼直推正式環境；嚴禁正式環境啟用 `ddl-auto: update`。
- **絕不未經核准修改核心底層檔案**：不得擅改 `SecurityConfig`、`GlobalExceptionHandler`、`BaseEntity` 或降低分支保護規則。
- **絕不違反工具管制紅線**：嚴格禁止使用任何 Cursor（Cursor IDE、Cursor CloudAgent 或付費額度），所有作業一律走 Codex Cloud 或已核准零額外成本管道。
- **絕不重複寫入外部系統與洩漏機密**：外部公版與雙軌歸檔維持唯讀邊界；嚴守零機密、零個資、零商業底價外洩（日誌輸出須啟用遮罩）。

## 6. SSOT 提交流程與簽核格式
1. 本文件隨 PDC 整合批次，以單一治理分支 `doc/pdc-10-departments-ssot` 開立 PR #44 至 `xk2022/company-brain-docs` 的 `main`；後續新增或修訂文件分支一律依 `DOCUMENT_GOVERNANCE.md` 命名為 `doc/<XS或XKS編號>-<slug>`。
2. PR 本文最前方附上標準經手紀錄片段，並由獨立角色完成覆核，附上變更摘要與驗證證據。
3. `02_ORGANIZATION/` 屬 B-04 治理凍結範圍；本批次依董事長 2026-12-18 15:49（UTC+8）「我同意寫入」之凍結例外裁示辦理。
4. 取得董事長逐次合併核准 `CHAIRMAN-APPROVED <SHA>`（`<SHA>` 須等於合併時的 PR Head SHA），並於合併前留下分支保護替代紀錄。
5. 由總經理（GM）以標準 `--merge` 合併入 `main`；`main` 僅作核心文件同步，嚴禁程式分支併入 `main`。
