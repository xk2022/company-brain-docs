# 工程開發指引指標頁 (ENGINEERING_STANDARDS.md)

- **文件編號**：XK-DEL-002
- **層級**：C3（工程指引指標頁；本頁不自訂開發鐵律）
- **對齊決議**：DEC-04（開發準則指標化）、DEC-10（技術棧對齊 `XK-DOC-0045`）

---

## 一、 權威來源與效力聲明（DEC-04）

本頁僅為指標頁。**所有開發、分支集與命名（APP／SHOP／SAAS 八分支；LP／CORP／BRAND 精簡版；Library 適用依權威文件；`<type>/<編號>-<slug>`）、合併與發布鐵律，一律直接引用並服從 `xk2022/xplore-kaleidoscope` 內 `status: confirmed` 且滿足適用生效條件之下列文件；凡本庫（`company-brain-docs`）任何文字與之抵觸者無效**，並須依 `DOCUMENT_GOVERNANCE.md` 第 1 節優先順序處理，無法判定時標註「待確認」並請示董事長。

| 主題                                              | 權威文件（`xplore-kaleidoscope`）                     | 路徑                                        |
| :------------------------------------------------ | :----------------------------------------------------- | :------------------------------------------ |
| 任務、分支（含專案類型分支集與命名）、合併與發布晉升 | `XK-DOC-0046`（任務、分支與合併）                      | `06_engineering/development-workflow.md`    |
| AI 跨庫開發與文件維護最高準則                     | `XK-DOC-0017`（`AGENTS.md`）                         | `AGENTS.md`                                 |
| 架構選擇與前端選型                                | `XK-DOC-0045`（架構選擇與系統分工）                    | `06_engineering/architecture.md`            |
| API 契約與資料變更                                | [`XK-DOC-0040`](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/api-and-data.md) | `06_engineering/api-and-data.md` |
| 共用模組責任與工程規範                            | [`XK-DOC-0066`](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/shared-modules.md)、[`XK-DOC-0071`](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/shared-module-development-standard.md) | `06_engineering/shared-modules.md`、`shared-module-development-standard.md` |
| 共用模組規劃、決議與生效證據                      | [`XK-DOC-0074`](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/shared-modules-product-plan.md)、[`XK-DEC-0012`](https://github.com/xk2022/xplore-kaleidoscope/blob/main/10_decisions/XK-DEC-0012-shared-modules-l1-extraction-and-productization.md) 及[本次 V2 ADR（XK-DEC-0013，候選）](https://github.com/xk2022/xplore-kaleidoscope/blob/main/10_decisions/XK-DEC-0013-shared-modules-v2.md) | `06_engineering/shared-modules-product-plan.md`、`10_decisions/` |
| 工程保存與證據                                    | [`XK-DOC-0068`](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/engineering-persistence.md) | `06_engineering/engineering-persistence.md` |

引用時一律以上述文件之**現行 `confirmed` 版本**為準，本庫不複製其條文，以免版本漂移。

### 共用 Library 任務路由（V2.0 治理修訂候選）

本次董事長已選定 Q1／Q2／Q3／Q4＝B／A／A／B；管理決策記錄、適用範圍與取捨由總部庫本次正式 ADR 維護，本庫僅保留派工路由。本次延續Master並新增完整能力規劃（擴充Q1 C）與16項優先實證，沿原工單／ADR／PR，不新增平行任務。現階段先完成總部正式規範修訂與本庫必要引用之 B 級 `doc/*` PR、獨立 QA／Security 覆核及董事長核准；正式合併、遠端讀回與適用生效條件確認前，不得依候選 V2.0 啟動工程重構；最新交辦允許Phase1／1A／1B必要唯讀盤點與技評先行，不含工程修改或新增依賴採用。`status: confirmed`、文件位於 main 或已有管理決策，均不能單獨取代 `publication_status`、實際合併與必要生效證據的查核；不一致須如實列入規範衝突紀錄。

治理生效後，BASE／UPMS／ADM 的 Library 架構、完整分支集、套件成熟度與消費端驗收語意、庫內統一版本與跨庫獨立版本，一律由上列權威文件及本次 ADR 定義，不在本庫複製技術規範。工程派工先盤點實際程式與未整合成果，再依能力保留矩陣安排遷移；README 規劃不可當作已實作功能，隔離合成 Consumer 驗收不可當作產品 UAT。

此次工作範圍限治理兩庫及其後獲准啟動的三個共用庫；不修改既有產品程式，不新增未確認業務功能，不啟用 Registry、不發布遠端套件、不建立正式 Tag、不作 release 晉升、不部署、不採購，新增現金支出 NT$0。既有安全與發布阻擋、SM-005／RMP 實戰驗收及舊案回填政策仍依正式規範與另案授權，不因重構自動解除。能力Catalog唯一資料、三振／七模組、依賴治理、Phase4A與長期路線均引用SSOT DOC0066／0071／0074，不複製正文；完整規劃及EXTRACTION_ELIGIBLE不等於新artifact／Repo或工程授權，DEC0012破例不擴大。候選未實作不自動扣工程分，正式工程範圍仍須驗收；設計、工程、發布、覆蓋率分開記錄。工單、工作摘要、成本與階段狀態依既有 GM 記錄制度回寫 `xplore-kaleidoscope/20_memory/`，不另建治理體系。

---

## 二、 公司預設技術棧標準（DEC-10，對齊 `XK-DOC-0045`）

| 專案類型                                         | 公司預設前端標準                          | 說明                                                                                       |
| :----------------------------------------------- | :---------------------------------------- | :----------------------------------------------------------------------------------------- |
| **官網**（`LP`、`BRAND`、公開 `CORP`，需 SEO） | **Next.js**                               | 純前端部署採靜態產生與匯出；輸出 HTML 須含主要文案、Title、Description 與 OG 資訊。          |
| **APP**（登入後依角色權限互動之系統、管理後台）  | **React + TypeScript + Vite**，搭配 Spring Boot | 後端必須對每次 API 請求獨立驗證權限；公開官網與作業後台須分離選型，不得混用。              |

- **後端與資料庫**：固定 **Spring Boot 4.2.x（Java 21，OSS 支援至 2027/12/31；2026-12-12 董事長裁示固定為後續所有專案標準版本，取代已於 2026/06/30 結束免費支援的 3.5.x）** 模組化單體（對齊 `xk-base@dev`；實際依賴版本以目標專案 Repo 之 `pom.xml` 實測為準，見 `XK-DOC-0045` 第 3 節）。
- **資料庫版本（2026-12-12 董事長核准 [t508u]，`XK-DEC-0011`）**：正式鎖定 **PostgreSQL 17.x** 為標準資料庫版本（最新小版 `17.12`，官方支援至 **2029/11/08**），小版本隨官方安全修補滾動更新；**PostgreSQL 18.x**（支援至 2030/11/14）列為 2027 下半年新案評估選項；**19.0** 剛發布不採用。已於 Little Me 與御品園以 PostgreSQL 17.12 實作驗證。
- **資料庫連線安全**：生產與測試託管資料庫連線強制 `sslmode=verify-full`＋`channelBinding=require`；DB 伺服器 TLS 憑證限 **RSA／ECDSA**，**禁用 Ed25519**（防範 `CVE-2026-53712`／SCRAM-SHA-256-PLUS 降級）；pgJDBC 維持最新修補版並定期 OSV 掃描。資料庫帳密與連線字串實值依 `SECURITY_AND_PRIVACY.md` 不入庫。
- **Angular**：非公司預設標準。`03_SKILLS/engineering/frontend_angular.md` 僅為「**客戶指定技術棧專用切片**」，僅在客戶明確指定 Angular 時載入。
- **缺口 `[待補齊]`**：對應公司預設前端之 `03_SKILLS/engineering/frontend_nextjs.md` 尚未建立，需另案補齊（React + Vite 切片亦尚無）。

---

## 三、 本庫保留之最低底線（不與上列文件抵觸）

1. **禁止佔位符與省略程式碼**：不得留下 `// TODO: implement later`、`...rest of code` 或假資料敷衍核心邏輯。
2. **禁止吞掉例外（Empty Catch）**：錯誤處理須有明確日誌與友善提示。
3. **型別與輸入安全**：前端 TypeScript 嚴禁濫用 `any`；Spring Boot 外部輸入須經 DTO Validation。
4. **環境組態分離**：嚴禁寫死網域、Port、API Key 或資料庫帳密；一律以環境變數注入，正式與 UAT 憑證依 `SECURITY_AND_PRIVACY.md` 不入庫，僅留 `env-links.md` Google Drive 連結。
5. **發布核准**：UAT 與 Production 之每次發布皆須呈報董事長人工核准（見 `AUTHORITY_AND_APPROVAL.md`）。
