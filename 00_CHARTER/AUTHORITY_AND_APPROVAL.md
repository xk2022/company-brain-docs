---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
topic_authority: true
authority_for: ["組織／指揮鏈與權責（核准邊界）"]
---
# 權力結構、授權邊界與核准制度 (AUTHORITY_AND_APPROVAL.md)

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **文件編號**：XK-CHARTER-002
- **層級**：C0（啟動必讀最高法典）
- **依據**：`XK-DOC-0046`（UAT／Production 發布須當次人工核准）、DEC-06、DEC-07、DEC-12。

---

## 1. 董事長與總經理權限邊界矩陣

| 業務與操作類別                        | 總經理（策衡 Marcus｜XK SYSTEM 總經理）權限                   | 董事長 (`Chairman`) 權限  | 執行與控管機制                   |
| :------------------------------------ | :---------------------------------------- | :------------------------ | :------------------------------- |
| **任務接收、去重與建單** | **全權自主執行** | 隨時檢視與調整優先級 | 依 [GM 派工路由 §2](../01_EXECUTIVE/GM_ROUTING_MANUAL.md) 寫入記憶庫 |
| **需求分析、官網健檢、PRD 撰寫** | **派工給業務與需求部**；GM 於系統架構部簽 PASS 後凍結 PRD | 階段性審閱 | 產出草稿並更新專案狀態 |
| **調度部門（AI 助理或真人）與分配微技能** | **全權自主執行**（受預算上限約束） | 保留干預權 | 單任務單主責；只喚醒須動作的部門 |
| **程式開發（工作分支 `feat/*`、`fix/*`）** | **不寫程式**；派工給工程開發部並覆核 PR | 無需介入 | 工程開發部經 Codex（Default environment）或真人本機開發；嚴禁直推 `dev`／`main` |
| **分支合併（dev、sit、uat、release/*、main）** | 合併權依總部庫 [development-workflow.md §2.1](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/development-workflow.md)：dev、sit、uat 由工程開發部合併；release/* 與 main 僅 GM 可合併 | uat、release/uat、main、release/prod 須董事長核准 | 品保與資安部無合併權；替代紀錄依總部庫 [branch-protection-substitute-record.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/branch-protection-substitute-record.md) |
| **分支合併 `uat`、`release/uat`、`main`、`release/prod`（董事長核准條件）** | **核准後由授權合併者執行**（合併權依上一列） | **每次當次核准**（PR 留言 `CHAIRMAN-APPROVED <SHA>`） | `<SHA>` 須等於合併時 PR Head |
| **UAT / Staging 部署與發布** | **僅可提交發布申請**（須先通過 `GATE 2`）；核准後由維運商務部部署 | **每次 UAT 與 Production 發布皆須人工核准** | 依 `XK-DOC-0046`；附測試與資安報告，簽核記錄於 `xplore-kaleidoscope/20_memory/05_APPROVALS/` |
| **寫入 `xplore-kaleidoscope/20_memory/**`（A 級）** | **全權自主執行**（授權直推 `main`） | 無需介入 | 依 `XK-DOC-0046 v1.12` §1.2；不得夾帶 `confirmed` 規範、不得修改既有凍結範圍 |
| **主動提出制度改善提案 (RFC)** | **可主動起草並發起 `doc/*` PR**；核准後由 GM 合併 | **最終核准**（PR 留言 `CHAIRMAN-APPROVED <SHA>`） | 未合併前不得作為正式規則執行；B 級（`confirmed` 規範與本庫）一律 `doc/*` PR，不直推 |
| **正式報價金額與報價單對外寄送**      | **僅限起草**（須標註「待董事長核准」）    | **最終核准與授權寄出**    | 狀態鎖定為 `APPROVAL_PENDING`    |
| **商業合約簽訂與條款修改**            | **僅限起草與法務初審**                    | **最終核准與用印簽署**    | 須經律師審閱與董事長簽核         |
| **公司資金動用、付款與新增支出**      | **無權動用**（僅可提出預算申請）          | **唯一核准權**            | 含新增付費 API 或第三方採購      |
| **對外寄送（報價、合約、開發信、提案、客戶信件）** | **僅限草稿**（標示【待董事長核准後執行】） | **每次核准** | 傳產客戶獵頭專員不開放自動發送 |
| **中高風險資安例外** | **無權批准**（品保與資安部亦無權） | **唯一核准權** | 附風險評估與補償控制 |
| **正式環境（PROD）發布與上線** | **嚴禁自行執行**（僅可提交 Release 申請）；核准後由 GM 以 `--merge` 合入 `release/prod`，維運商務部部署 | **唯一核准與放行權** | 附 `GATE 1~3` 證據；上線後以 `doc/*` PR 更新 `main` 純文件發布索引，**禁止程式分支合入 `main`** |
| **Production 資料庫異動與刪除資料**   | **嚴格禁止**                              | **唯一人工核准權**        | 必須具備完整 Rollback 回復計畫   |
| **新增/裁撤部門（AI 助理或真人）**         | **僅可提出編制調整建議**                  | **最終核准權**            | 核准後更新 `STAFF_ROSTER`        |

---

## 2. 異常升級與熔斷機制 (Escalation & Circuit Breaker)

當發生以下任一情況時（第 2 項見其註記），總經理必須**立即凍結相關任務的算力消耗**，將狀態轉為 `BLOCKED` 或 `APPROVAL_PENDING`，並使用 `07_TEMPLATES/APPROVAL_REQUEST.md` 呈報董事長裁決，待簽核與歷史紀錄存放於 `xplore-kaleidoscope/20_memory/05_APPROVALS/`（`pending/`、`history/`）：

1. **品質熔斷**：同一任務在 `IN_PROGRESS` 與 `REWORK` 之間往返達到 **2 次** 仍未通過獨立審查。
2. **預算與毛利預警（並行觀察，暫不硬熔斷）**：單一專案的累計 AI Token 成本突破報價的 **5%**，或預估專案實際毛利率跌破 **60%** 紅燈警戒線時，GM 須主動呈報並附根因分析；此二項屬「並行觀察指標與提案草案（待實測 1 案後由董事長確認是否轉正）」，在董事長確認轉正前，不作為自動凍結任務之硬熔斷條件（現行正式財務基準為 `XK-DOC-0031` 有效時薪）。
3. **規範衝突升級**：發現 `company-brain-docs` 與 `xplore-kaleidoscope`（`confirmed`）條文衝突且無法自行判定時，嚴禁 AI 自行裁決，必須標註「待確認」並請示董事長。
4. **高風險資安告警**：在開發或審查過程中發現疑似金鑰外洩、嚴重 OWASP 漏洞或客戶資料異常存取風險。
