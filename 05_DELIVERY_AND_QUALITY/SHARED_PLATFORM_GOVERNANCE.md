---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
---
# 共用平台治理（SHARED_PLATFORM_GOVERNANCE.md）

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **文件編號**：XK-DEL-004
- **層級**：L3（共用模組責任分工）

共用工程規範以 `xplore-kaleidoscope` 正式文件為準，本頁只分配責任，不另訂第二套工程標準：

| 正式來源 | 用途 |
| --- | --- |
| XK-DOC-0066 `06_engineering/shared-modules.md` | BASE／UPMS／ADM 模組邊界、共用與產品分工 |
| XK-DOC-0071 `06_engineering/shared-module-development-standard.md` | 三振原則與例外、模組分層、SemVer、相依、Migration 與驗收契約 |
| XK-DOC-0069 `06_engineering/shared-module-roadmap.md` | 共用優先序與階段（不是開發或發布授權） |
| XK-DOC-0072 `06_engineering/shared-module-inventory.md` | 舊資產盤點索引 |

## 1. 責任分工

| 單位 | 唯一主責 | 不得做 |
| --- | --- | --- |
| 系統架構部 | 共用化判斷、模組邊界、契約、相依與 Migration 設計、ADR | 代工程實作、送 Codex、代 QA PASS |
| 工程開發部（共用模組卡） | 依已核准契約實作共用模組，附版本與升級說明 | 吸收客戶專屬業務邏輯 |
| 工程開發部（產品卡） | 產品整合、客戶專案實作、提供使用回饋與重現證據 | 直接改共用庫 |
| 品保與資安部 | 契約相容、回歸、反向案例；依賴與權限安全審查 | 代改程式、批准重大例外 |
| 維運商務部 | 環境、備份／復原與發布證據；合約 IP 與成本索引 | 自行操作正式資料庫 |
| GM | 公司級優先序、正式派工、合併、呈董事長核准 | 改寫技術、品質或安全結論 |

## 2. 共用化流程

1. 產品端提出去識別化需求、重複使用證據、現有模組／版本與預期效益，交 GM；不直接向共用庫提交產品功能。
2. GM 去重後派系統架構部依三振原則判定：重用既有／留在產品內／共用候選／不適合共用，並記錄原因。
3. 邊界：**BASE** 放通用型別、回應／分頁／錯誤與技術底座；**UPMS** 放身分、認證、角色、權限、組織；**ADM** 放後台登入框架、參數／字典與 UI 骨架。客戶定價、配送、審批、產業流程留在產品域。共用模組不得反向依賴產品或循環依賴；前端 Guard 不能取代後端授權。
4. 正式套件不可變，正式環境不使用 SNAPSHOT 或動態版本；Migration 由模組提供設計、產品統籌唯一執行順序。
5. 共用模組變更同樣走 [分支流程](../01_EXECUTIVE/GM_ROUTING_MANUAL.md)；Head 變動須重審，產品本機 PASS 不等於共用模組正式發布。
