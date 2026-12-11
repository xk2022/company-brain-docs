# 工程開發鐵律、Git 工作流與部署規範 (ENGINEERING_STANDARDS.md)

- **文件編號**：XK-DEL-002
- **層級**：L3（整合原 `AGENTS.md` 核心技術標準與 `XK-DOC-0046` 分支規範）

---

## 一、 公司標準技術棧 (Standard Tech Stack)

除非取得董事長或架構師專案特批，所有新開發網站與數位化系統一律採用以下標準技術棧，以確保共用元件可複用與長期可維護性：

- **前端框架**：**Angular**（最新穩定版，採 Standalone Components、TypeScript Strict Mode、Tailwind CSS / SCSS、支援 SSR/SSG 以滿足企業官網 SEO 需求）。
- **後端框架**：**Java 17/21 + Spring Boot 3.x**（Spring Web、Spring Data JPA、Spring Security、Jakarta Validation）。
- **資料庫與快取**：**PostgreSQL**（主力關聯式資料庫，必要時搭配 Redis）。
- **部署與容器化**：Docker / Docker Compose，搭配自動化 CI/CD 建置檢查。

---

## 二、 工程開發防偷懶與程式碼品質鐵律

1. **禁止佔位符與省略程式碼**：嚴禁在交付的程式碼中留下 `// TODO: implement later`、`...rest of code` 或假資料敷衍核心邏輯；所有函數與 API 必須完整實作。
2. **禁止吞掉例外（Empty Catch）**：前後端所有錯誤處理必須具備明確的錯誤日誌記錄與友善的使用者提示。
3. **強制參數與型別安全**：Angular 端嚴禁濫用 `any` 型別；Spring Boot 端所有外部輸入必須經過 DTO Validation 校驗。
4. **環境組態分離**：嚴禁在程式碼中寫死網域、Port、API Key 或資料庫帳密，一律透過環境變數注入。

---

## 三、 Git 分支管理、PR 與發布回復規範 (XK-DOC-0046)

1. **分支隔離鐵律**：
   - 開發人員僅能在從最新基準切出的工作分支（`feat/任務編號-主題`、`fix/任務編號-主題`、`hotfix/任務編號-主題`；或雲端代理指定之 `cursor/*` 分支）進行開發。
   - **嚴禁直接推送（Push）至 `dev` 或 `main` 分支，嚴禁執行 `git push --force`**。
2. **Pull Request 強制規範**：
   - 每個 PR 的本文最前面必須包含 `HANDLING_RECORD` 經手紀錄片段。
   - 必須通過 CI 自動化建置（`ng build` 與 `./mvnw test`）及獨立 `QA` / `SECURITY` 審查後，始得請求合併。
3. **正式環境部署與回復（Rollback）**：
   - 合併 `main` 與部署至 Production 環境**必須取得董事長正式核准**。
   - 每次正式發布前必須備妥資料庫快照與上一版穩定映像檔（Rollback Tag）；若上線後健康檢查異常，立即執行回滾並通報總經理。
