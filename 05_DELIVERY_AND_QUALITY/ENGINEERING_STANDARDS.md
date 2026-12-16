# 工程開發指引指標頁 (ENGINEERING_STANDARDS.md)

- **文件編號**：XK-DEL-002
- **層級**：C3（工程指引指標頁；本頁不自訂開發鐵律）
- **對齊決議**：DEC-04（開發準則指標化）、DEC-10（技術棧對齊 `XK-DOC-0045`）

---

## 一、 權威來源與效力聲明（DEC-04）

本頁僅為指標頁。**所有開發、分支集與命名（APP／SHOP／SAAS 八分支；LP／CORP／BRAND 精簡版；`<type>/<編號>-<slug>`）、合併與發布鐵律，一律直接引用並服從 `xk2022/xplore-kaleidoscope` 內 `status: confirmed` 之下列文件；凡本庫（`company-brain-docs`）任何文字與之抵觸者無效**，並須依 `DOCUMENT_GOVERNANCE.md` 第 1 節優先順序處理，無法判定時標註「待確認」並請示董事長。

| 主題                                              | 權威文件（`xplore-kaleidoscope`）                     | 路徑                                        |
| :------------------------------------------------ | :----------------------------------------------------- | :------------------------------------------ |
| 任務、分支（含專案類型分支集與命名）、合併與發布晉升 | `XK-DOC-0046`（任務、分支與合併）                      | `06_engineering/development-workflow.md`    |
| AI 跨庫開發與文件維護最高準則                     | `XK-DOC-0017`（`AGENTS.md`）                         | `AGENTS.md`                                 |
| 架構選擇與前端選型                                | `XK-DOC-0045`（架構選擇與系統分工）                    | `06_engineering/architecture.md`            |

引用時一律以上述文件之**現行 `confirmed` 版本**為準，本庫不複製其條文，以免版本漂移。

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
6. **頁尾品牌簽名（2026-12-13 董事長裁示）**：XK SYSTEM 交付的每一套系統（含既有專案補齊與所有新專案）網頁底部須加入「Website design by XK SYSTEM」與外連網址（目標網址待董事長確認）。設計部納入設計系統公版、系統架構部納入 L1 前端共用 Footer 元件、工程開發部套用、品保與資安部於 GATE 2 必查。
