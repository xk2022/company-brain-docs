---
status: pending
candidate_id: CB-ARCH-001/SHARED-PLATFORM
kind: document
title: 共用平台治理責任與正式規範對齊
version: 2.0-candidate
---

# 共用平台治理責任與正式規範對齊

本文件完整定義17角色下的共用資產責任與交接候選，尚未正式生效。共用工程規範保持在 `xplore-kaleidoscope`，本頁只引用並分配治理責任，不複製成第二套工程標準。本案不修改 BASE、UPMS、ADM 的產品程式、不合併、不部署、不建Registry、不解除既有阻擋。工具與資料權限依 [V2共用契約](../00_CHARTER/V2_COMMON_CONTRACT.md)；固定來源見 [來源登錄](../00_CHARTER/V2_SOURCE_REGISTER.md)。

## 1. 權威來源與效力

以下公司正式來源固定於 `xk2022/xplore-kaleidoscope@d29780231e9a497edd69f0d1bc73e33a69ed84bc`：

| 正式來源 | 本案沿用範圍 |
|---|---|
| [XK-DOC-0066 shared-modules.md](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/06_engineering/shared-modules.md) | BASE／UPMS／ADM 模組邊界、共用／產品分工 |
| [XK-DOC-0071 shared-module-development-standard.md](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/06_engineering/shared-module-development-standard.md) | 三振與例外、模組分層、SemVer、相依、Migration及驗收契約 |
| [XK-DOC-0069 shared-module-roadmap.md](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/06_engineering/shared-module-roadmap.md) | 共用優先序與階段；不是當次開發或發布授權 |
| [XK-DOC-0072 shared-module-inventory.md](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/06_engineering/shared-module-inventory.md) | 舊資產盤點的來源索引；2026-12-01快照不能證明現有工程不存在或已驗收 |

正式工程來源有版本差異時，依 [文件治理](../00_CHARTER/DOCUMENT_GOVERNANCE.md)及最新有效決議處理；不能把open PR、分支README、候選內容或本次組織方案覆蓋正式規範。無法判定的契約、法律／分發、版本或首驗順序須停止受影響項並交GM呈董事長。

## 2. 六方唯一責任及介面

| 角色 | 唯一主責產出 | 輸入與交接 | 不得取代的權責 |
|---|---|---|---|
| ARCHITECT | 共用技術資產架構、模組邊界、契約與ADR | 接產品重複需求與來源版本；輸出共用化判斷、契約／相依／相容／Migration設計給平台及產品工程 | 不代工程實作、不發送Codex、不代QA／SECURITY PASS |
| PLATFORM_ENGINEER | 符合已核准契約的共用模組實作候選 | 接凍結契約及GM派工；交共用PR、自測、版本與升級說明給QA／SECURITY及產品工程 | 不自行吸收客戶業務、不直接改產品、不因角色映射繼承Codex |
| PRODUCT_ENGINEER | 產品整合、客戶專案實作及使用回饋 | 交使用案例、產品差異、相容需求及重現證據；接固定共用版本做產品整合 | 不直接改共用庫、不以客戶需求重定共用契約 |
| QA | 契約相容、回歸與品質驗收 | 依凍結契約及實際產出獨立核對相容矩陣、升降級與反向案例；出PASS／FAIL及缺陷 | 唯讀，不代改、不自驗、不因GM優先序放行 |
| SECURITY | 安全、權限、資料與分發風險審查 | 核對資料域、授權邊界、依賴掃描／公告及有效例外；出安全判定與阻擋 | 不自行批准重大例外、不解除他案安全／法律hold |
| GM | 公司級資源、優先序與正式派工 | 彙整六方證據、成本及業務影響；依權限呈董事長核准 | 不改技術／品質／安全結論，不以排程壓力代PASS |

上述職責均屬制度候選；實際程式操作須另有該角色、工具、repo/ref及當次動作的有效授權。PLATFORM_ENGINEER與PRODUCT_ENGINEER權限遷移見 [遷移候選](../02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md)。

## 3. 共用化入口與客戶邏輯隔離

1. PRODUCT_ENGINEER 或 PRODUCT_MANAGER 提供脫敏需求、重複使用證據、現有模組／版本、產品差異、資料分類、合約/IP複用權與預期效益，送GM，不直接向共用庫提交產品功能。
2. GM去重、關聯原專案並指派ARCHITECT評估。ARCHITECT依正式三振原則或有效例外判定：重用既有／產品內保留／共用候選／不適合共用，記錄原因。未滿條件不強制抽共用。
3. **BASE**維持通用型別、回應／分頁／錯誤及技術底座；**UPMS**維持身份、認證、角色、權限、組織；**ADM**維持後台登入框架、參數／字典及UI骨架。客戶定價、配送、單據審批、產業流程、產品資料範圍等留產品域。TOM／FMS為ADM平級領域，不因企業營運中心含ADMIN／FINANCE就納入ADM。
4. ARCHITECT提出Contract／Core／Persistence／Starter邊界及依賴方向，不允共用反向依賴產品或循環依賴；產品專屬角色與流程不變成全域越權。前端Guard不能取代後端授權。
5. QA／SECURITY分別提出相容、品質、安全與授權判定，ADMIN核對合約/IP索引，FINANCE提供成本證據，GM排優先並按有效權限呈核。未過門檻不開共用實作；本次只完成此契約文件。

## 4. 版本、Migration與發布驗收責任

平台工程候選須附正式規範要求的固定版本、變更類別、API／資料契約、相容矩陣、破壞性變更、升級及回退說明；正式套件不可變，正式環境不使用SNAPSHOT或動態版本。模組提供Migration設計，產品統籌唯一實際執行來源與順序，避免重複跑Migration。DEVOPS負責準備備份／復原、環境及發布證據，不因Migration設計完成而自行操作資料庫。

QA以契約相容、回歸與反向測試驗收；SECURITY依依賴公告與實測證據審查；GM核對業務範圍。新版本或Head變動要重審，產品本機PASS不等於共用正式發布、L3／L4或UAT／PROD授權。任何正式套件、Registry、CI/CD及部署仍各依原Gate及當次核准，本案不執行。

## 5. 本次對齊報告與保留差異

| 項目 | 對齊結果與處置 |
|---|---|
| 原DEVELOPER包辦共用與產品 | 由兩工程角色分責候選；舊Codex授權保留、不擴張，待董事長另核正式遷移 |
| 共用架構與資源混合 | ARCHITECT定技術契約、GM定公司資源；不能互代 |
| 共用模組名稱與組織名稱混淆 | ADMIN角色不等於ADM模組，FINANCE不代表FMS併入ADM；維持正式模組邊界 |
| DEC0012／DOC0074內容方向 | 固定main可追溯PR90 Head `6df458dc69855a3db5591b641efa6ed65a26a2fe` 及董事長核准／Merge，但正式雙覆核／同步證據缺口仍在；語意碼、首驗順序等衝突列待決，不逕改0066／0071 |
| [xplore PR103](https://github.com/xk2022/xplore-kaleidoscope/pull/103)、[PR104](https://github.com/xk2022/xplore-kaleidoscope/pull/104)、[brain PR32](https://github.com/xk2022/company-brain-docs/pull/32) | Shared Foundation／能力目錄等未合併候選；引用可評估，不當正式工程令，不重複實作或默認解除hold |
| 安全阻擋 | PR104 Security FAIL／SEC104-001、UPMS `BLOCKED_SECURITY`、三庫HIGH／法律／契約及分發hold均維持；組織重構不能抵銷 |
| 工程驗證 | 本次未跑三庫build、SCA、DB／真TLS、RLS、Migration或發布驗證，全部列Runtime／工程待驗，不寫已通過 |

只以去敏索引及固定來源描述，未搬運私有工程原件、客戶資料或安全事件實值。獨立QA／SECURITY正式覆核與平台Checks證據未完成前，本對齊候選不能宣告生效。
