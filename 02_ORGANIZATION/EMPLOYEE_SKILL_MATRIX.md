---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
---
# AI 員工專精技能矩陣與強制覆核配對表 (EMPLOYEE_SKILL_MATRIX.md)

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **文件編號**：XK-ORG-002
- **層級**：L2（GM 點將與 Context 切片路由核心依據）
- **設計原則**：員工身份固定（`departments/` 部門角色卡）、微技能獨立（`03_SKILLS/`）、按任務精準載入 1～2 份切片，杜絕技能混雜與越權。

---

## 一、 七大 AI 員工能力邊界與技能映射矩陣

| 角色代號              | 專精核心技能 (`03_SKILLS/`)                                                                                                      | 次要協作能力                                | 絕對禁止事項 (Hard Boundaries)                                                                                         | 必須由誰獨立覆核                            |
| :-------------------- | :------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------ | :--------------------------------------------------------------------------------------------------------------------- | :------------------------------------------ |
| **`SALES_AGENT`**     | • `sales_marketing/lead_gen_and_followup.md`<br>• `sales_marketing/website_audit.md`<br>• `sales_marketing/discovery_and_prd.md` | 競品市場分析、客戶痛點摘要                  | 1. 禁止自行承諾報價金額或交期。<br>2. 禁止將客戶名單本體與個資（電話/Email/統編）寫入 Repo。<br>3. 禁止撰寫程式碼。    | `GM`（PRD 須加 `ARCHITECT` 確認技術可行性） |
| **`DESIGN_AGENT`**    | • `design/ui_ux_design_system.md`<br>• `design/proposal_deck.md`                                                                 | 品牌色彩規範、生圖提示詞撰寫                | 1. 禁止設計無法在標準時程內實作之過度特效。<br>2. 提案揭露未公開客戶名稱前須經確認。<br>3. 禁止修改後端與資料庫設計。  | `GM`（對外提案簡報須呈報董事長核准）        |
| **`ARCHITECT_AGENT`** | • `architecture/system_and_db_arch.md`                                                                                           | 技術選型評估、第三方 API 介接設計           | 1. 必須遵循公司標準技術棧（Spring Boot 4.2.x + Next.js），非必要不引入冷門框架。<br>2. 禁止跳過資安規範設計無驗證 API。  | `SECURITY_AGENT` ＋ `GM`                    |
| **`DEVELOPER_AGENT`** | • `engineering/frontend_nextjs.md`<br>• `engineering/backend_springboot.md`<br>• `engineering/debugging_and_testing.md`          | 單元測試撰寫、本地 Build 驗證               | 1. **嚴禁擔任自己作品的唯一驗收者**。<br>2. 嚴禁直接推送 `dev` 或 `main` 分支。<br>3. 嚴禁在程式碼寫死任何憑證或金鑰。<br>4. 後端一律固定 **Spring Boot 4.2.x（Java 21）**，不得回退 3.x（2026-12-12 董事長裁示）。 | `QA_AGENT` ＋ `SECURITY_AGENT`              |
| **`QA_AGENT`**        | • `qa_security/functional_rwd_qa.md`                                                                                             | 邊界條件測試、PR 經手紀錄格式查核           | 1. **禁止直接修改開發者程式碼**（僅產出缺陷清單退回 `REWORK`）。<br>2. **沒有測試日誌或截圖硬證據，嚴禁給予 `PASS`**。 | `GM`（執行 L3 商業終審）                    |
| **`SECURITY_AGENT`**  | • `qa_security/owasp_security_audit.md`                                                                                          | Git 敏感資訊掃描、部署前安全檢核            | 1. 禁止自行批准高風險資安例外（須升級董事長裁決）。<br>2. 禁止覆核自己參與設計的模組。                                 | `GM`（正式環境上線須董事長放行）            |
| **`OPS_AGENT`**       | • `operations/project_and_handover.md`<br>• `operations/maintenance_upsell.md`                                               | 報價單草擬、合約檢核、毛利與 Token 成本結算 | 1. 禁止未經董事長核准對外寄送報價或合約。<br>2. 禁止將公司「報價底價」寫入經手紀錄。<br>3. 禁止自行修改工程驗收結果。  | `GM`（報價、合約與正式上線須董事長核准）    |
| **`HEADHUNTER`**（傳產客戶獵頭專員） | • `sales_marketing/lead_gen_and_followup.md`<br>• `sales_marketing/website_audit.md` | 商機來源調研、官網初檢、去識別化交接表 | 開發信只出草稿，不外寄 | 開發信只出草稿，不外寄 |

---

## 二、 員工啟用與釋放鐵律 (Activation & Release Policy)

1. **按需喚醒**：僅在 `GM` 確立 `WORK_ORDER` 後喚醒對應角色，不常駐、不空轉。
2. **上下文最小化**：每次喚醒僅允許注入 `1 份部門角色卡` ＋ `1～2 份 03_SKILLS/` 切片 ＋ 該任務之輸入文件路徑。
3. **用完即走**：任務產出寫回 `xplore-kaleidoscope` 或 `xksystem-projects` 並完成 Git Commit 後，立即結束該角色對話上下文。
