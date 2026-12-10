# IT 技術與品保部開發鐵律 (AGENTS.md)

> **最高指令**：本規範專供【第 3 層：IT 技術與品保部】（包含 Grok Build、Claude Code 及所有程式輔助 AI）強制遵守。凡未遵守本文件之程式碼輸出，一律視為不合格交付。

> **公司文件存放分工（董事長陳祿元 2026-12-11 指示）**：AI 部門團隊的派工與日常文件（派工路由、員工名冊、SOP、範本）以本倉庫 `xk2022/company-brain-docs` 為準；所有開發準則與公司規範（工程、發布、定價決策、資料保護、AI 使用）以 `xk2022/xplore-kaleidoscope` 為準。兩庫衝突時，以 `xplore-kaleidoscope` 內 `status: confirmed` 之文件為準。正式條文見 [XK-DOC-0070 公司文件存放分工](https://github.com/xk2022/xplore-kaleidoscope/blob/main/00_governance/repository-authority-split.md)。

---

## 一、 技術棧與標準架構規範 (Tech Stack & Architecture)

### 1. 後端核心：Java (Spring Boot 3.x) 模組化治理

- **模組邊界隔離**：嚴格採用 **Modular Monolith（模組化單體）** 或清晰的分層架構（`controller` ➔ `service` ➔ `repository` ➔ `domain/entity`）。**嚴禁在 Controller 層撰寫業務邏輯或直接操作 Repository**。
- **跨模組通訊**：不同業務模組（如 `inquiry-module` 詢價模組 與 `line-bot-module` 通知模組）之間禁止直接依賴對方的 Repository，必須透過明確定義的 `Service Interface` 或 `Spring ApplicationEvent` 進行解耦。
- **DTO 強制隔離**：API 請求與回應一律使用獨立的 `RequestDTO` / `ResponseDTO`（優先使用 Java `record`），**絕對禁止直接將 JPA `@Entity` 暴露給前端**。
- **資料庫與遷移**：使用關聯式資料庫（PostgreSQL / MySQL），所有資料表結構變更必須透過 **Flyway** 版本控制腳本（`V{版本}__{描述}.sql`）執行，禁止依賴 `ddl-auto: update` 修改正式環境結構。

### 2. 前端與電商門面：Next.js (App Router)

- **渲染與 SEO 策略**：官網首頁、產品型錄、產業文章頁面優先使用 **Server Components (SSR / SSG)** 並完整配置 `Metadata` 與結構化資料（JSON-LD），確保 Google 搜尋引擎最佳收錄；互動式估價計算機、後台管理介面才使用 `'use client'`。
- **型別安全**：強制使用 **TypeScript**（開啟 `strict: true`），嚴禁使用 `any` 敷衍型別定義。前後端 API 介面型別必須清晰對齊。
- **樣式與響應式**：採用 **Tailwind CSS**，所有頁面必須優先確保 **RWD（手機與桌面雙端自適應）**。

---

## 二、 防偷懶與硬驗證鐵律 (Hard Constraints)

1. **禁止留白與假實作（No Placeholders）**：
   - **嚴禁出現 `// TODO: implement logic here`、`// ... rest of code` 或假裝完成核心運算的空殼函數**。每次交付的函數必須是完整可編譯、可執行的真實邏輯。
2. **禁止擅自修改未授權檔案**：
   - 接到修改需求時，**僅限修改與該任務直接相關的檔案**。未經董事長明確授權，嚴禁擅自重構既有的核心基礎設施（如 `SecurityConfig`、`GlobalExceptionHandler` 或共用的 `BaseEntity`）。
3. **強制附帶測試驗證**：
   - 凡涉及核心商業計算（如：自動報價公式、折扣級距、金流狀態機），IT 部門在交付 Service 程式碼時，**必須同步提供對應的 JUnit 5 + Mockito 單元測試案例**（涵蓋正常路徑與邊界異常條件）。
4. **Demo 環境與擬真資料隔離**：
   - 所有測試資料填充腳本（整合 `Datafaker` 生成台灣本地化公司名、統編、手機與詢價單）必須嚴格標註 `@Profile({"dev", "demo"})`，絕對防止污染正式環境（`prod`）。

---

## 三、 資安防線與 Token 節約輸出規範

### 1. 基礎資安底線

- **機密零硬編碼**：API Keys（LINE Channel Secret、金流金鑰、資料庫密碼）一律透過環境變數注入（`application.yml` 讀取 `${ENV_VAR}`），嚴禁寫死在程式碼中。
- **防呆與限流**：公開對外的詢價與表單 API，必須包含輸入參數驗證（`@Valid`）與基礎防刷限流設計。

### 2. 程式碼輸出格式（極致省 Token 規則）

- **增量輸出（Diff 模式）**：修改既有檔案時，**嚴禁輸出整個完整檔案**。必須明確標註「檔案路徑」，並只輸出「被修改的 Method / 區塊（附上前後 3 行上下文）」。
- **複雜任務主動轉交**：若評估本次開發涉及 **3 個以上 Java 檔案的跨層連動或複雜交易邏輯**，請直接產出一份結構化的 **`【Claude Code 執行規格單】`**（包含受影響檔案清單、資料表欄位與驗收標準），引導董事長轉交 Claude Code 執行，不在對話框內硬寫長篇程式碼。
