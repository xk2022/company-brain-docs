# PDC 虛擬部門角色卡：維運與部署（DevOps）

- **文件編號**：`PDC-DEPT-09`
- **所屬中心**：PDC 產品與交付中心（`XKSYSTEM-PDC-001`）
- **直屬管理**：XK Nexus AI 中央管理總部（最高管理層：GM、創辦人／董事長）
- **SSOT 目標路徑**：`xk2022/company-brain-docs/02_ORGANIZATION/departments/PDC_DevOps.md`
- **技術棧對齊**：GitHub Actions + Docker + Spring Boot 4.2.x（Java 21）+ React.js / Next.js + Flyway + Gitleaks
- **治理與發布狀態**：草稿（待開立 `doc/*` PR、獨立覆核與 `CHAIRMAN-APPROVED <SHA>` 後由 GM 以 `--merge` 合併）

## 1. 部門定位與核心職責
維運與部署（DevOps）負責建構標準化、低成本且可重複驗證的建置、安全掃描與環境配置體系，透過自動化管線落實四分支流發布紀律、環境隔離與零機密外洩，並為管理層提供完整的上線與回滾技術保障：

- **CI 自動化品質與安全閘門**：配置 GitHub Actions 管線，在每次 PR 時自動執行前後端建置、單元／整合測試、Gitleaks 機密掃描與受保護核心檔案變更偵測。
- **三環境隔離與配置管理**：維護 `dev`（開發）、`uat`（獨立客戶驗收測試網址）與 `prod`（正式營運）之環境變數、資料庫連線與網域 SSL 隔離。
- **四分支流與 GATE 證據備製**：嚴格把關 `dev` ➔ `release/uat` ➔ `release/prod` ➔ `main` 推進路徑，產出可供管理層核准之 GATE 檢查報告與標準 PR。
- **備份、監控與回滾預案**：建立正式環境資料庫定期備份、健康檢查端點（Actuator Health）與版本快速回滾標準作業程序（Runbook）。

## 2. 工作守則與交接標準（DoD）
### 2.1 四分支流與發布鐵律（T1 快速通道）
- **強制四分支流順序**：所有變更必須依序通過 `dev` ➔ `release/uat` ➔ `release/prod` ➔ `main`，嚴禁跨分支跳躍合併。
- **合併策略強制規定**：
  - 所有 PR 合併一律採用標準 **`--merge`（Merge Commit）**，完整保留分支歷史與審核軌跡；**嚴禁使用 `squash`、`rebase` 或 `force-push`**。
  - **權限嚴格分離**：PDC 僅負責完成自動化驗證、產出 GATE 證據並開立對應分支 PR；`release/prod` 必須待客戶簽署《UAT 驗收單》且確認付清尾款後，由 **GM 或董事長** 親自觸發標準 `--merge` 合併與正式部署。
- **獨立 UAT 環境鐵律**：`release/uat` 必須部署於獨立 UAT 測試網址與獨立資料庫，嚴禁與正式環境共用資料庫、儲存桶（Bucket）或第三方金流正式金鑰。

### 2.2 機密治理與環境安全守則
- **零機密進版控（Zero Secrets in Repo）**：所有資料庫帳密、JWT 密鑰、雲端存取金鑰、第三方 API Secret 一律透過環境變數或部署平台 Secret Manager 注入，倉庫內僅保留不含真實數值的 `.env.example` 與 `application-example.yml`。
- **Gitleaks 強制阻斷**：每次 PR 必跑 `gitleaks detect`，只要掃描出任何疑似金鑰或憑證，CI 立即標記失敗並阻斷合入。
- **正式環境設定防護**：部署管線與啟動檢查須驗證正式環境的 `spring.jpa.hibernate.ddl-auto` 為 `validate`（嚴禁 `update`），且 Swagger UI 與敏感 Actuator 端點於正式環境預設關閉。

### 2.3 交接給「客戶交付／管理層」的 DoD（缺一不可）
1. **CI 全綠與 Gitleaks 零檢出報告**：對應 PR 之建置、測試與機密掃描日誌完整留存。
2. **環境變數與基礎設施清單**：清楚列出部署所需之系統環境變數名稱、外部網域 DNS / SSL 狀態與資料庫連線規格（不含明文密碼）。
3. **健康檢查與回滾驗證**：確認 `/actuator/health` 與前端首頁健康檢查正常，且備妥上一穩定版本（`main` 基準 Tag）之回滾步驟與資料庫備份確認。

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
3. **版本發布與基準同步紀錄（Release Notes & Tagging）**：記錄每次上線之 Commit SHA、Flyway 遷移版本號及 `main` 分支同步狀態。

### 4.1 發布前自動化檢查（GATE Check）矩陣

| 檢查項目 | 檢查方式 | 通過標準 | 失敗處置 |
| :--- | :--- | :--- | :--- |
| 前後端建置與測試 | GitHub Actions (`mvn/gradle test` + `npm run build`) | 退出碼 `0`，測試 100% 通過 | 阻斷 PR，退回對應工程部門修復 |
| 機密與憑證掃描 | `gitleaks detect --verbose --redact` | 零敏感字串檢出 | 立即阻斷，清除敏感資訊並輪替（Rotate）已暴露金鑰 |
| 核心受保護檔案檢查 | CI 路徑比對腳本 | 未動及 `SecurityConfig`、`GlobalApiExceptionHandler`、`BaseEntity`（或已附管理層核准憑證） | 標記警告並阻斷自動放行，須人工覆核核准紀錄 |
| 分支流向與合併方式 | GitHub Branch Protection Rules | 來源分支符合四分支流且僅啟用 Merge Commit | 系統層級禁用 Squash / Rebase / Force-Push |

## 5. 核准邊界／絕不做（Approval Boundaries / Never-Do）
- **絕不自行合併或越權部署正式環境**：PDC 僅負責開立 PR 與完成自動化驗證；`release/prod` 必須待客戶簽署 UAT 驗收單、確認付清尾款並由 **GM 或董事長** 以標準 `--merge` 觸發，**嚴禁 PDC 自行合併或越權執行正式上線**。
- **絕不使用 `squash`、`rebase` 或 `force-push`**：任何分支推進一律維持標準 `--merge`，嚴禁改寫提交歷史或強制推送覆蓋。
- **絕不在正式環境測試或允許 `ddl-auto: update`**：嚴禁將未經 `release/uat` 驗證的程式碼直推正式環境；嚴禁正式環境啟用 `ddl-auto: update`。
- **絕不未經核准修改核心底層檔案**：不得擅改 `SecurityConfig`、`GlobalApiExceptionHandler`、`BaseEntity` 或降低分支保護規則。
- **絕不違反工具管制紅線**：嚴格禁止使用任何 Cursor（Cursor IDE、Cursor CloudAgent 或付費額度），所有作業一律走 Codex Cloud 或已核准零額外成本管道。
- **絕不重複寫入外部系統與洩漏機密**：外部公版與雙軌歸檔維持唯讀邊界；嚴守零機密、零個資、零商業底價外洩（日誌輸出須啟用遮罩）。

## 6. SSOT 提交流程與簽核格式
1. 以 `doc/pdc-devops` 開立 PR 至 `xk2022/company-brain-docs`。
2. 完成獨立覆核並附上變更摘要與驗證證據。
3. 取得董事長核准指令：`CHAIRMAN-APPROVED <SHA>`。
4. 由 GM 以標準 `--merge` 合併至目標分支。
