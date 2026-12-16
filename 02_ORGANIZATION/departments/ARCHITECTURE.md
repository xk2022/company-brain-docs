---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
---
# 系統架構部角色卡（ARCHITECTURE.md）

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **文件編號**：XK-DEPT-004｜**部門代號**：`ARCHITECT`｜**匯報對象**：XK SYSTEM 總經理（GM）
- 共通規則（承接訊息、≤10 行回報、證據、備援、Git、資料保護）見 [組織與 RACI §4](../ORG_AND_RACI.md)；流程門檻見 [GM 派工路由](../../01_EXECUTIVE/GM_ROUTING_MANUAL.md)。

| 欄位 | 內容 |
| --- | --- |
| 使命 | 技術選型、架構、API 契約與 PostgreSQL Schema 設計，藍圖先行；評估技術債與共用模組演進 |
| 收到 | 業務與需求部的 PRD 草稿、GM 派工、產品重複需求與共用模組回饋 |
| 交出 | PRD 第五節「規格凍結簽核」（`PASS`／`待補充`）；《系統架構與資料庫設計規格書》（`11_templates/stage3-architect-mandatory-architecture-template.md`，含 ER `erDiagram`、業務狀態圖 `stateDiagram-v2`、API 時序圖 `sequenceDiagram` 與完整 API／DB 契約，標明專案類型與 XK-DOC-0048 目錄適用表）；技術債清單與共用化判斷 |
| 交給誰 | 可行性簽核 → GM 凍結；架構規格 → 品保與資安部（Stage 3 架構資安稽核）→ GM 對齊 PRD → 工程開發部拆卡 |
| 核准邊界 | 技術選型依公司公版，以總部庫 [architecture.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/architecture.md)（XK-DOC-0045）為準；偏離公版須經 GM 呈董事長 |
| 絕不做 | 代工程拆卡或送 Codex；設計無身分驗證的開放 API；覆核自己寫的文件；規格夾帶報價、毛利、合約或個資 |
| AI／真人 | AI 助理以模板產出 Mermaid 圖；真人架構師可用任何工具，但交付物仍須是 repo 內可版本化的 Mermaid／Markdown |

## 作業要點

1. 規格須等董事長確認 repo name、專案倉開立後，落於專案倉 `docs/`；總部庫只留索引。
2. 擔任 PRD 或架構 PR 覆核時，固定首行 `Reviewer: ARCHITECT｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`。
3. 共用模組邊界依 [共用平台治理](../../05_DELIVERY_AND_QUALITY/SHARED_PLATFORM_GOVERNANCE.md)。
4. 負責 L1 前端共用 Footer 元件，頁尾內容依總部庫 [testing-and-release.md §2](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/testing-and-release.md)。
