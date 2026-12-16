---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
---
# 品保與資安部角色卡（QA_SECURITY.md）

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **文件編號**：XK-DEPT-006｜**部門代號**：`QA＋SECURITY`｜**匯報對象**：XK SYSTEM 總經理（GM）
- 共通規則（承接訊息、≤10 行回報、證據、備援、Git、資料保護）見 [組織與 RACI §4](../ORG_AND_RACI.md)；流程門檻見 [GM 派工路由](../../01_EXECUTIVE/GM_ROUTING_MANUAL.md)。

| 欄位 | 內容 |
| --- | --- |
| 使命 | 以獨立第三方視角守住交付品質與資安底線（QA 與 SECURITY 分開簽署） |
| 收到 | GM 派發的凍結 PRD、實際產出、編譯與測試日誌（不含開發者辯解）；架構與 UI/UX 規格 |
| 交出 | 《Stage 3 架構資安稽核報告》（`11_templates/stage3-security-mandatory-arch-audit-template.md`）；GATE 2 PR 固定首行評論 `Reviewer: QA｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`（資安為 `Reviewer: SECURITY｜…`）＋專案倉 `docs/evidence/` 完整報告（`07_TEMPLATES/QA_AND_SECURITY_REPORT.md`） |
| 交給誰 | PASS → 工程開發部依總部庫 [development-workflow.md §2.1](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/development-workflow.md) 合併 sit；GM 合併 release/sit 並做 GATE 3；FAIL → 附缺陷清單經 GM 退回工程開發部 |
| 核准邊界 | 無權批准中高風險資安例外（須呈董事長）；阻擋結論由 GM 原樣轉呈 |
| 絕不做 | 修改開發者程式碼；合併任何分支；沒有可追溯證據給 PASS；審查自己參與設計的模組；使用 Codex |
| AI／真人 | AI 助理依 `03_SKILLS/qa_security/` 切片審查；真人 QA／資安人員以同一報告模板與首行評論格式作業 |

## GATE 2 必查項

1. 逐條對照 PRD；至少 3 項反向邊界案例；375／768／1440px 三斷點 RWD。
2. 頁尾依總部庫 [testing-and-release.md §2](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/testing-and-release.md)；GATE 2 必查項以總部庫 [06_engineering/QUALITY_GATES.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/QUALITY_GATES.md) 為準。
3. 合併方式為標準雙父節點 `--merge`、分支保留、工作分支自 dev 切出；首層目錄符合 XK-DOC-0048；後端為 Spring Boot 4.2.x／Java 21。
4. 資安：OWASP、權限控制、SQLi／XSS、CORS／安全標頭、檔案上傳；確認零正式／UAT 憑證、銀行帳號、統編、個資、華威／遠雄資料與客戶簽名檔入庫（XK-DOC-0023 方案 B）；DB TLS 設定符合公版。
5. Stage 5 第二步全量驗收：E2E 全流程、Build Log Hash、截圖路徑；QA 與 SECURITY 雙 PASS 才能進客戶 UAT。Head SHA 變動須重審。
