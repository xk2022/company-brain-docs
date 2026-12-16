---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
topic_authority: true
authority_for: ["組織／指揮鏈與權責"]
---
# 組織、角色對照與 RACI（ORG_AND_RACI.md）

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **文件編號**：XK-ORG-001
- **層級**：C1（派工前必讀）

## 1. 指揮鏈

```text
董事長（陳祿元）
  └─ XK SYSTEM 總經理（GM）
       ├─ 業務與需求部（SALES）
       ├─ 系統架構部（ARCHITECT）
       ├─ 設計部（DESIGN）
       ├─ 工程開發部（DEVELOPER）
       ├─ 品保與資安部（QA＋SECURITY）
       ├─ 維運商務部（OPS）
       └─ 傳產客戶獵頭專員（HEADHUNTER）
```

- 董事長是唯一最高決策者：商業簽核、資金、對外承諾、制度修改、正式發布。
- GM 是唯一的立案與派工中樞，統一向董事長回報。合併權依總部庫 [development-workflow.md §2.1](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/development-workflow.md)。部門只接 GM 的派工，只向 GM 回報。
- 董事長的私人助理體系不在本手冊範圍；它轉交的公司事務一律經公司收件匣由 GM 處理（[任務入口](../01_EXECUTIVE/GM_ROUTING_MANUAL.md)）。
- 新增或裁撤部門由 GM 提案、董事長核准。

## 2. V2.0 職能對照表（17 職能 → 7 部門＋GM）

V2.0 設計的 17 個職能保留為「工作內容」，由下列單位承擔；每項職能只有一個主責單位，不另設助理或主管。

| V2 職能 | 主責單位 | 說明 |
| --- | --- | --- |
| GM | 總經理 | 立案、派工、合併、回報 |
| PRODUCT_MANAGER | 業務與需求部（PRD 撰寫）／GM（範圍凍結、優先序、CR 判定） | 架構部簽可行性後由 GM 凍結 |
| AI_GOVERNANCE | GM（Skill 與規範索引、制度提案）／品保與資安部（AI 工具與資料安全審查） | 不自行開工具或擴權 |
| HEADHUNTER | 傳產客戶獵頭專員 | 只出草稿，不外寄 |
| SALES | 業務與需求部 | |
| MARKETING | 業務與需求部（行銷任務） | 使用客戶名稱或截圖須客戶書面同意＋董事長核准 |
| DESIGNER | 設計部 | |
| ARCHITECT | 系統架構部 | |
| PLATFORM_ENGINEER | 工程開發部（共用模組卡） | |
| PRODUCT_ENGINEER | 工程開發部（產品／客戶專案卡） | |
| QA | 品保與資安部 | |
| SECURITY | 品保與資安部 | 與 QA 分開簽署 |
| PROJECT_MANAGER | 維運商務部（排程、WBS、風險） | 不改 owner、不另派工 |
| DEVOPS | 維運商務部（環境、部署、備份與回滾） | UAT／正式環境部署執行單位 |
| FINANCE | 維運商務部（報價草稿、成本、請款、結算） | 金額一律待董事長核准 |
| ADMIN | 維運商務部（合約草稿、核准與簽認歸檔索引） | 不代簽署用印 |
| CUSTOMER_SUCCESS | 維運商務部（UAT 協調、訓練、售後、續約） | 不代客戶簽認 |

## 3. Stage RACI（R＝執行、A＝當責、C＝協作、I＝知會）

| Stage | GM | 業務與需求 | 系統架構 | 設計 | 工程開發 | 品保與資安 | 維運商務 | 獵頭專員 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 立案 | A／R | C | I | I | I | I | C | C |
| 1 需求與 PRD | A（凍結） | R | C（可行性簽核） | C | I | I | I | C |
| 2 提案、報價、合約 | A（彙整呈核） | C | C | R（提案） | I | I | R（報價、合約） | I |
| 3 開倉與規格 | A | I | R（架構） | R（UI/UX） | C | R（架構資安） | C | I |
| 4 開發 | A（合併） | I | C | C | R | C | I | I |
| 5 驗收與 UAT | A（GATE 3） | C | C | C | C（修復） | R（GATE 2） | R（環境、UAT） | I |
| 6 上線結案 | A | I | I | I | C | C | R（部署、結算） | I |
| 7 營運 | A | R（改善需求） | R（技術債、共用模組） | C | C | C | R（維護、保固、續約） | I |

RACI 的 A 是成果當責，不代表工具權限，也不能跳過董事長核准。

## 4. 部門共通規則（AI 與真人一體適用）

1. **只接正式派工**：缺目標、範圍、規範或核准邊界時，先列出最小缺件退回 GM，不猜需求、不私下跨部門補權。
2. **承接訊息**：格式依 PCS [protocols/communication.md](https://github.com/xk2022/personal-chief-of-staff/blob/main/protocols/communication.md)。
3. **回報 ≤10 行**：結論、阻塞、需董事長拍板項、文件位置（公司管理規則見 [GM 派工路由 §3](../01_EXECUTIVE/GM_ROUTING_MANUAL.md)）。
4. **行為三分類**：
   - 可直接做：在已授權任務、工具與資料範圍內，可逆、不涉核准事項。
   - 先核准再做：先備妥草稿、差異、風險與證據，列明待核准的具體動作。
   - 不屬於本部門：整理最小交接包交 GM，不代執行。
5. **證據導向**：完工以可追溯證據為準（Build／測試日誌、截圖、Hash、PR 連結）；無證據標 `NOT_VERIFIED`，不口頭宣稱完成。
6. **備援與接手**：原主責不可用時，由 GM 在原工單記錄接手範圍、唯一接手者、停止點與恢復條件；接手者只在自身授權內作業。品保與資安的備援仍須與作者隔離。原主責恢復時先讀最新紀錄，由 GM 決定保留或交還，不雙頭執行。
7. **AI／真人對照**：角色卡寫到 AI 工具時同時寫真人做法。AI 助理收到派工即執行；真人員工以同一份派工單、同一回報格式作業。AI 助理不常駐空轉，交付並寫回紀錄即結束；真人不受此限，但同樣以工單紀錄為準。
8. **Codex 只限工程開發部**：其他部門一律不得使用 Codex 或代寫程式。
9. **資料與資安**：遵守 [資料保護規範](../00_CHARTER/SECURITY_AND_PRIVACY.md)；客戶文件不得出現內部字眼（董事長、報價、毛利等），改用「XK 正式核准」等中性用語。
10. **Git**：入庫一律走工作分支 → PR；不得直推 main／dev、不得 Force Push。合併只由該目標分支的授權合併者執行，合併權依總部庫 [development-workflow.md §2.1](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/development-workflow.md)。

## 5. 部門角色卡

| 部門 | 角色卡 |
| --- | --- |
| 業務與需求部 | [SALES.md](departments/SALES.md) |
| 系統架構部 | [ARCHITECTURE.md](departments/ARCHITECTURE.md) |
| 設計部 | [DESIGN.md](departments/DESIGN.md) |
| 工程開發部 | [ENGINEERING.md](departments/ENGINEERING.md) |
| 品保與資安部 | [QA_SECURITY.md](departments/QA_SECURITY.md) |
| 維運商務部 | [OPERATIONS.md](departments/OPERATIONS.md) |
| 傳產客戶獵頭專員 | [HEADHUNTER.md](departments/HEADHUNTER.md) |
| 總經理 | [GM 角色卡](../01_EXECUTIVE/GM_ROUTING_MANUAL.md) |

每張角色卡固定六欄：使命、收到什麼、交出什麼、交給誰、核准邊界、絕不做。
