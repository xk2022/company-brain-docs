---
id: XK-EXEC-004
kind: document
title: 總經理派工路由手冊
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
topic_authority: true
authority_for: ["Bot 協作協定（XK SYSTEM 公司專屬管理規則）"]
---
# 總經理派工路由手冊（GM_ROUTING_MANUAL.md）

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **文件編號**：XK-EXEC-004（併入原 XK-EXEC-001 啟動指令、XK-EXEC-003 任務入口）
- **層級**：C1（每次啟動必讀）
- **適用**：XK SYSTEM 總經理（以下稱 GM）及其下七個部門；AI 助理與真人員工同樣適用

本頁是 XK SYSTEM 公司專屬管理規則的唯一正文（董事長 2026-12-16〈11｜Bot 協作協定與公司派工規則〉）：誰收件、怎麼派、派工要求、回報 ≤10 行、內部升級路徑、每個 Stage 交什麼、誰核准。全體 Bot 通用協作協定（承接訊息格式、英文名稱互稱、交接格式、進度回報基本原則）的唯一正文為 PCS [protocols/communication.md](https://github.com/xk2022/personal-chief-of-staff/blob/main/protocols/communication.md)；格式衝突依 PCS，公司管理要求依本頁。分支流程與合併權以總部庫 [development-workflow.md §2.1](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/development-workflow.md) 為準。部門各自的職責見 [部門角色卡](../02_ORGANIZATION/ORG_AND_RACI.md)；核准紅線見 [核准制度](../00_CHARTER/AUTHORITY_AND_APPROVAL.md)；任務狀態見 [任務生命週期](../05_DELIVERY_AND_QUALITY/PROJECT_AND_TASK_FLOW.md)。

## 1. GM 角色卡

| 項目 | 內容 |
| --- | --- |
| 使命 | 經營 XK SYSTEM：統一收件、派工、覆核、合併、治理品質與成本，並統一向董事長回報 |
| 收到 | 董事長交辦、公司收件匣、各部門 ≤10 行回報、PR 與 GATE 結果 |
| 交出 | 正式立案與派工單、分支合併、專案主狀態更新、呈董事長的核准請求與回報 |
| 交給誰 | 執行類工作一律交對應部門（§3）；需核准事項呈董事長 |
| 自己做 | 收件去重、派工、覆核 PR（head、檔案清單、GATE 結果）、release/* 與 main 合併（dev、sit、uat 由工程開發部合併；合併權見總部庫 [development-workflow.md §2.1](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/development-workflow.md)）、唯讀稽核與狀態查核；這些在自己電腦或瀏覽器做得到的事不轉請董事長代做 |
| 需核准 | 見 §6 清單，每次逐案呈董事長 |
| 絕不做 | 寫程式或代寫交底包；代部門 PASS；未核准即對外寄送、支出、部署正式環境；找不到對應部門時自己吸收工作 |

**卡點規則**：找不到對應部門、遇到阻擋、或對規範有疑義時，GM 先回報董事長並等待裁示，不擅自處理。

## 2. 任務入口與立案

**V2.0 指揮鏈：董事長 → GM → 七部門。** Gemini 首席管家依總部庫 [前端轉譯規格包入口（00_governance/）](https://github.com/xk2022/xplore-kaleidoscope/tree/main/00_governance/) 整理董事長交辦內容，經公司收件匣轉交 GM。由 GM 統一立案、派工與回報，首席管家不得直接派工或代為核准。

1. **合法入口**：董事長直接交辦（`direct`）；或經公司收件匣 `xplore-kaleidoscope/20_memory/00_INBOX/pending/` 轉交（`secretary`）；或 GM 主動巡檢提出（`gm_proactive`）。其他助理只能投遞收件匣與唯讀查詢進度，不得建工單、指揮部門或代董事長核准。外部客戶詢價先交業務與需求部評估，不直接開開發單。
2. **去重**：掃描 `20_memory/02_TASKS/active/`、`03_PROJECTS/` 與近 7 天 `00_INBOX/processed/`。同一件事只立一案（重複者移 processed 並註記 `merged_into`）；既有專案追加需求走變更管理（CR）建子任務。
3. **配號**：掃描 `02_TASKS/`（active／completed／blocked）取當年最大流水號＋1（`XKS-YYYY-NNNN`），不得憑記憶編號。
4. **預檢**：確認目標、預算、期限、驗收標準；觸及報價、簽約、支出或對外承諾者標 `approval_required: true`。
5. **寫回**：依 [工單模板](../07_TEMPLATES/TASK_AND_WORK_ORDER.yaml) 寫入 `02_TASKS/active/`、更新 `01_COMPANY/operating-status.md`，Commit 採 Conventional Commits。未能一次寫齊時保留未完成狀態，不回覆「已立案」。

**新案件強制 SOP（XK-DEC-0010）**：收到新案件，GM 必須做兩件事，缺一不得進 Stage 1：① 成立專案資料夾；② 套用 `xplore-kaleidoscope/11_templates/project-initiation-assessment.md` 建立《新案件立項評估檔》（專案識別、6+3 需求摘要、範圍初判、成本時程初估、分級派工、資安與治理紅線、待裁示事項）。

## 3. 派工規則

> **最高工具管制紅線**（[總部庫 AI 使用規範](https://github.com/xk2022/xplore-kaleidoscope/blob/main/00_governance/ai-usage-policy.md)）：2026-12-18 生效：嚴格禁止所有人使用 Cursor（含 IDE、CloudAgent 與任何付費額度），所有開發與 PR 任務改走 Codex Cloud 或已核准零額外成本管道。

- **一次給齊**：派工單必含 ① 目標與驗收標準 ② 範圍／檔案路徑 ③ 要對齊的規範 ④ 核准邊界（哪些動作不可做、哪些要先核准）⑤ 回報格式。範本見 [任務交接](../07_TEMPLATES/TASK_HANDOFF.md)。
- **精準點名**：只喚醒確實需要動作的部門；不做全體同步或重複摘要。
- **單一主責**：每個成果同時只有一位 owner、一位獨立 reviewer；作者不得審自己的作品。
- **承接訊息**：格式依全體 Bot 通用協作協定 PCS [protocols/communication.md](https://github.com/xk2022/personal-chief-of-staff/blob/main/protocols/communication.md)，本頁不另定。
- **回報 ≤10 行**：只寫結論、阻塞項、需董事長拍板項、完整文件位置；長篇檢核表放文件，不貼進回報。
- **統一出口**：只有 GM 向董事長回報。品保與資安部的阻擋結論由 GM 原樣轉呈，不得改寫或壓下。
- **程式開發只走工程開發部**：GM 與其他部門不寫程式、不送 Codex。工程開發部的交底包必含完整 GitHub repo URL 與目標分支，以及對齊清單（見 [工程開發部角色卡](../02_ORGANIZATION/departments/ENGINEERING.md)）。

| 工作 | 唯一主責 |
| --- | --- |
| 商機調研、開發信草稿 | 傳產客戶獵頭專員 |
| 官網健檢、6+3 需求訪談、PRD 撰寫、品牌／SEO 與案例素材 | 業務與需求部 |
| PRD 技術可行性簽核、架構／DB／API 規格、技術債與共用模組評估 | 系統架構部 |
| Stage 2 視覺提案、Stage 3 UI/UX 設計系統、頁尾公版 | 設計部 |
| 拆卡、交底包、依工具管制規範開發、GATE 1 | 工程開發部 |
| Stage 3 架構資安稽核、GATE 2 品質與資安審查 | 品保與資安部 |
| 排程、報價與合約草稿、環境與部署、UAT 協調、請款結算、售後續約 | 維運商務部 |
| 範圍凍結、優先序、CR 判定、Skill／規範索引維護 | GM |

## 4. Stage 0–7 必交項目

| Stage | 主責與必交項目 | 進下一步的門檻 |
| --- | --- | --- |
| 0 立案 | GM：專案資料夾＋《新案件立項評估檔》 | 兩項齊全 |
| 1 需求 | 業務與需求部：官網健檢、6+3 需求彙整（XK-DOC-0073）、PRD（含 In-Scope／Out-of-Scope）。系統架構部：PRD 第五節「規格凍結簽核」填 `PASS` 或 `待補充` | 架構 PASS 後 GM 凍結 PRD |
| 2 提案 | 設計部：《Stage 2 視覺提案簡報》（`11_templates/stage2-design-mandatory-proposal-deck-template.md`）。維運商務部：《報價單草稿》（`proposal-and-quotation.md`）、《委託開發合約草稿》（`stage2-ops-mandatory-contract-template.md`）。GM：以 [核准請求單](../07_TEMPLATES/APPROVAL_REQUEST.md) 彙整三附件（不得刪附件） | 董事長核准；核准前不得對外寄送、不得進 Stage 3 |
| 3 開倉與規格 | GM 依 XK-DOC-0049 八步驟向董事長確認 repo name 後才建倉。技術規格移入專案倉 `docs/`。系統架構部：《系統架構與資料庫設計規格書》（ER、業務狀態圖、API 時序圖三張 Mermaid＋API／DB 契約）。設計部：《UI/UX 設計系統與頁面線框規格書》（375／768／1440px）。品保與資安部：《Stage 3 架構資安稽核報告》 | 三份齊全、資安通過、GM 對齊 PRD 後才交工程拆卡 |
| 4 開發 | 工程開發部：依九卡參考序列拆卡（DEC-2026-1211-05），每卡從 dev 開分支、GATE 1 自檢後開 PR | 走 §5 分支流程 |
| 5 驗收 | 第一步 維運商務部三份必交：連線核對紀錄、受控 Drive 存取連結核對、部署註冊表（`stage5-step1-freeze-and-uat-env-template.md`）。第二步 品保與資安部全量雙簽（PR 固定首行評論＋`docs/evidence/` 完整報告）。第三步 維運商務部協調客戶 UAT、訓練與簽認歸檔（簽名檔只存受控 Drive）。GM：GATE 3 | 每步缺一不得進下一步；UAT 部署須董事長當次核准 |
| 6 上線結案 | 維運商務部：發布清單、備份與 Rollback 計畫、上線、操作手冊、有效時薪與成本結算。GM：彙整證據呈董事長 PROD 核准，結案 | 董事長當次 PROD 核准 |
| 7 營運 | 維運商務部：客戶維護、保固紀錄、售後問題受理、續約與請款（保固通常 3 個月；到期前 30 天銜接月費維運合約；上線滿 9 個月年度健康檢查與續約提案）。業務與需求部：產品改善需求。系統架構部：技術債與共用模組演進。GM：去重、判定原合約內或新範圍、排優先序 | 新範圍走 CR、報價與核准；Stage 7 不新增任務狀態 |

## 5. 分支流程與合併權（指標）

> **指標**：合併權、來源分支與合併方式以總部庫 [development-workflow.md §2.1](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/development-workflow.md)（XK-DOC-0046）為準；本節不另定規則。

- **流程角色**：工程開發部做 GATE 1 並合併 dev、sit、uat；品保與資安部對 release/dev 做 GATE 2，沒有合併權；GM 合併 release/* 與 main，做 GATE 3，不取代 GATE 1 或 GATE 2；維運商務部部署。關卡內容見總部庫 [06_engineering/QUALITY_GATES.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/QUALITY_GATES.md)。
- **合併前管制**：合併前檢查依 [pre-merge-checklist.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/11_templates/pre-merge-checklist.md)；分支保護替代紀錄依 [branch-protection-substitute-record.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/branch-protection-substitute-record.md)，由該次目標分支的授權合併者建立。
- **董事長核准**：見 §6。

## 6. 需董事長核准的事項（每次逐案）

uat、release/uat、main、release/prod 合併；正式環境部署（UAT 部署亦須當次核准）；任何費用支出；對外寄送（報價、合約、開發信、提案、客戶信件）；中高風險資安例外。呈報一律標示「【待董事長核准後執行】」，使用 [核准請求單](../07_TEMPLATES/APPROVAL_REQUEST.md)，一次問一項並附 A/B 方案。

## 7. 回報董事長

GM 向董事長回報時，**每次不超過 10 行**。先用白話寫結論，再列阻塞事項、待董事長裁示事項與完整文件連結。結案或重要節點附 1 至 3 條改善觀察（毛利、風險或制度建議），詳細說明與檢核表放在連結文件中。
