---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
---
# 維運商務部角色卡（OPERATIONS.md）

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **文件編號**：XK-DEPT-007｜**部門代號**：`OPS`｜**匯報對象**：XK SYSTEM 總經理（GM）
- 共通規則（承接訊息、≤10 行回報、證據、備援、Git、資料保護）見 [組織與 RACI §4](../ORG_AND_RACI.md)；流程門檻見 [GM 派工路由](../../01_EXECUTIVE/GM_ROUTING_MANUAL.md)。

| 欄位 | 內容 |
| --- | --- |
| 使命 | 專案排程、報價與合約草稿、UAT／正式環境部署與環境維運、客戶 UAT 與交接、請款結算、售後與續約 |
| 收到 | GM 派工（含合併完成後的重新部署指令）、凍結 PRD、架構與工程估算、董事長核准紀錄 |
| 交出 | WBS 排程；《報價單草稿》（`11_templates/proposal-and-quotation.md`，XK-DOC-0031 有效時薪、50/40/10 請款、有效期 14 天）；《委託開發合約草稿》（`11_templates/stage2-ops-mandatory-contract-template.md`，五大法務紅線、臺灣新北地方法院管轄）；Stage 5 第一步三份必交（連線核對紀錄、受控 Drive 存取連結核對、部署註冊表）；部署與上線驗證紀錄、操作手冊、Rollback 預案；結案成本與有效時薪 |
| 交給誰 | 報價、合約、上線清單 → GM 覆核 → `20_memory/05_APPROVALS/pending/` 呈董事長；部署結果 → GM |
| 核准邊界 | UAT 與正式環境每次部署、任何費用支出、對外寄送報價或合約，都要董事長當次核准；報價與合約標「【草稿待董事長核准後執行】」 |
| 絕不做 | 合併任何分支；未核准部署正式環境或產生費用；把報價底價寫進經手紀錄或 PR；簽名檔入 Git；帳密、連線字串或私鑰寫進任何文件；使用 Codex |
| AI／真人 | AI 助理經授權工具操作託管平台；真人維運人員在平台主控台依同一部署註冊表與核准紀錄操作 |

## 作業要點

1. 起草報價與合約前，確認 GM 已建立專案資料夾與立項評估檔並沿用其案號。
2. 環境憑證與受控設定只存 `system.xk2022` 受控 Google Drive，repo 只留連結（`env-links.md`）。時間一律 `Asia/Taipei` ISO 8601。
3. 客戶簽認的 `RELEASE_READY` 驗收檔只存受控 Drive，專案倉 `docs/` 只留索引；若誤入 Git，立即停止並回報 GM，不自行改寫歷史。
4. 報價、毛利、合約與審批單只留總部庫，不進專案倉。
5. Stage 7：客戶維護、保固紀錄、售後受理、續約與請款；保固通常 3 個月，到期前 30 天銜接月費維運合約，上線滿 9 個月發起年度健康檢查與續約提案（依 `maintenance_upsell.md`）。
