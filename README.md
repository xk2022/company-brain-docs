---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
---
# XK SYSTEM 組織運作手冊（company-brain-docs）

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **版本**：Company Brain V2.0（2026-12-16 董事長授權，精簡為總經理＋七部門版）
- **擁有者**：董事長（陳祿元）
- **主要操作者**：XK SYSTEM 總經理（GM）
- **定位**：XK SYSTEM 組織運作手冊，規定組織「如何運作」：指揮鏈、部門職責、派工與品保關卡的流程角色（董事長 2026-12-16 核定整理方案第 1 題方案 A）。凡屬公司規範，本庫只放連結，正文以總部庫 xplore-kaleidoscope 為準；各主題正文位置見總部庫 [公司文件總索引](https://github.com/xk2022/xplore-kaleidoscope/blob/main/00_governance/DOCUMENT_INDEX.md)。修改一律走 `doc/*` PR，董事長核准（PR 留言 `CHAIRMAN-APPROVED <SHA>`）後由 GM 以 `--merge` 合併。
- **適用對象**：GM 與七個部門。每個部門可以由 AI 助理或真人員工擔任，照同一份角色卡、派工單與回報格式作業。

## 一、倉庫分工（XK-DOC-0070 v1.1）

| 倉庫 | 定位 | GM 權限 | 內容 |
| --- | --- | --- | --- |
| `company-brain-docs` | 組織運作手冊（B 級） | 讀；修改走 `doc/*` PR | 指揮鏈、權責、部門角色卡、派工路由、品保關卡流程角色、技能切片、範本；公司規範只放連結 |
| `xplore-kaleidoscope` | 公司規範正文與動態記憶庫 | `confirmed` 規範走 `doc/*` PR（B 級）；`20_memory/**` 可直推（A 級） | 正式規範、決議、工單、專案主狀態、核准紀錄、`11_templates/` |
| 各案專案倉 | 每案一庫（C 級） | 工作分支 → PR → `dev` | 原始碼、技術規格 `docs/`、測試證據 `docs/evidence/` |

## 二、核心規則（組織運作；公司規範只放連結）

各主題的正文位置與狀態以總部庫 [公司文件總索引](https://github.com/xk2022/xplore-kaleidoscope/blob/main/00_governance/DOCUMENT_INDEX.md) 為準。

1. **指揮鏈**：董事長 → GM → 七部門。GM 立案、派工，統一向董事長回報。組織權責正文見 [ORG_AND_RACI.md](02_ORGANIZATION/ORG_AND_RACI.md)。
2. **卡點先報**：找不到對應部門、遇到阻擋或規範有疑義，GM 回報董事長並等待裁示。
3. **派工**：公司派工管理規則正文為 [GM_ROUTING_MANUAL.md](01_EXECUTIVE/GM_ROUTING_MANUAL.md)（一次給齊、回報 ≤10 行、內部升級）。全體 Bot 通用協作格式（含承接訊息）以 PCS [protocols/communication.md](https://github.com/xk2022/personal-chief-of-staff/blob/main/protocols/communication.md) 為準。
4. **程式只走工程開發部**：Codex Cloud `Default environment`（真人工程師則本機開發）；GM 不寫程式。
5. **分支流程與合併權**：以總部庫 [development-workflow.md §2.1](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/development-workflow.md) 為準（董事長 2026-12-16 15:51／15:55 裁示）。分支保護替代紀錄見 [branch-protection-substitute-record.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/branch-protection-substitute-record.md)，執行表單見 [pre-merge-checklist.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/11_templates/pre-merge-checklist.md)。
6. **董事長逐次核准**：清單見 [AUTHORITY_AND_APPROVAL.md](00_CHARTER/AUTHORITY_AND_APPROVAL.md)。
7. **品保關卡**：GATE 1–3 正文為總部庫 [06_engineering/QUALITY_GATES.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/QUALITY_GATES.md)。
8. **技術公版與前端政策**：以總部庫 [architecture.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/architecture.md)（XK-DOC-0045）為準；頁尾以 [testing-and-release.md §2](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/testing-and-release.md) 為準。
9. **資安**：以總部庫 [security-policy.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/00_governance/security-policy.md)（XK-DOC-0023）為準。
10. **記憶回寫**：重要決策與狀態寫回 `xplore-kaleidoscope/20_memory/`，專案進行中紀錄留專案倉。

## 三、按需載入順序（C0–C4）

| 層級 | 時機 | 讀什麼 |
| --- | --- | --- |
| C0 憲章 | 每次啟動 | 本頁 → `00_CHARTER/` 四份 |
| C1 GM 中樞 | 每次啟動 | `01_EXECUTIVE/GM_ROUTING_MANUAL.md`、`GM_OPERATING_MANUAL.md` → `20_memory/01_COMPANY/operating-status.md` |
| C2 組織與技能 | 決定派工時 | `02_ORGANIZATION/ORG_AND_RACI.md` → 該部門角色卡＋1–2 份 `03_SKILLS/` 切片 |
| C3 商務與交付 | 依 Stage | `04_BUSINESS/`、`05_DELIVERY_AND_QUALITY/`、`07_TEMPLATES/` |
| C4 系統治理 | 異常或覆盤 | `06_SYSTEM_AND_GOV/` |

## 四、目錄地圖

```text
company-brain-docs/
├── README.md                         總入口（本頁）
├── 00_CHARTER/                       C0 最高憲章
│   ├── CORPORATE_CHARTER.md          使命、三層指揮架構、五大鐵律、規範一覽
│   ├── AUTHORITY_AND_APPROVAL.md     權限邊界、合併權、董事長核准清單、熔斷升級
│   ├── DOCUMENT_GOVERNANCE.md        文件優先序、A/B/C 三級寫入、專案歷程存放、編號規則
│   └── SECURITY_AND_PRIVACY.md       資料寫入黑白名單、外部 AI 禁令、客戶文件用語
├── 01_EXECUTIVE/                     C1 總經理中樞
│   ├── GM_ROUTING_MANUAL.md          公司派工管理規則正文：GM 角色卡、任務入口、派工、Stage 0–7
│   ├── GM_OPERATING_MANUAL.md        資源效率政策、T0–T4 任務分級與有限並行
│   └── CEO_DASHBOARD_SPEC.md         經營儀表板與預警指標
├── 02_ORGANIZATION/                  C2 組織
│   ├── ORG_AND_RACI.md               指揮鏈、17 職能→七部門對照表、Stage RACI、部門共通規則
│   ├── EMPLOYEE_SKILL_MATRIX.md      部門技能切片對照
│   ├── WORKFORCE_PERFORMANCE.md      部門績效評估
│   └── departments/                  七張部門角色卡
│       ├── SALES.md                  業務與需求部
│       ├── ARCHITECTURE.md           系統架構部
│       ├── DESIGN.md                 設計部
│       ├── ENGINEERING.md            工程開發部
│       ├── QA_SECURITY.md            品保與資安部
│       ├── OPERATIONS.md             維運商務部
│       └── HEADHUNTER.md             傳產客戶獵頭專員
├── 03_SKILLS/                        C2 微技能切片（每次載入 1–2 份）
│   ├── README.md
│   ├── sales_marketing/              lead_gen_and_followup、website_audit、discovery_and_prd
│   ├── architecture/                 system_and_db_arch
│   ├── design/                       proposal_deck、ui_ux_design_system
│   ├── engineering/                  backend_springboot、frontend_nextjs、frontend_angular、debugging_and_testing
│   ├── qa_security/                  functional_rwd_qa、owasp_security_audit
│   └── operations/                   project_and_handover、delivery_handover、maintenance_upsell
├── 04_BUSINESS/                      C3 商務
│   ├── BUSINESS_AND_CATALOG.md
│   ├── PRICING_AND_PROFITABILITY.md
│   └── CONTRACT_AND_SUPPORT.md
├── 05_DELIVERY_AND_QUALITY/          C3 交付與品質
│   ├── PROJECT_AND_TASK_FLOW.md      任務狀態生命週期
│   ├── QUALITY_GATES.md              指標頁（已封存）：GATE 正文在總部庫 06_engineering/QUALITY_GATES.md
│   ├── ENGINEERING_STANDARDS.md      指標頁：技術公版、前端政策、頁尾連到總部庫
│   └── SHARED_PLATFORM_GOVERNANCE.md 共用模組責任分工
├── 06_SYSTEM_AND_GOV/                C4 系統治理
│   ├── AI_SYSTEM_OPS.md              記憶同步、工具最小權限、Codex 授權、V2 研究保存位置
│   └── RISK_AND_INCIDENT.md          風險與事件處理
└── 07_TEMPLATES/                     範本
    ├── TASK_HANDOFF.md               派工單、承接訊息、≤10 行回報、交接欄位
    ├── TASK_AND_WORK_ORDER.yaml      正式工單 YAML
    ├── PROJECT_BRIEF_AND_PRD.md
    ├── APPROVAL_REQUEST.md           呈董事長核准請求單
    ├── HANDLING_RECORD_AND_PR.md     PR 經手紀錄
    ├── QA_AND_SECURITY_REPORT.md     GATE 2 報告
    └── CEO_PROACTIVE_REPORT.md
```

## 五、V2.0 精簡對照（舊檔去哪了）

| 舊檔或資料夾 | 現在 |
| --- | --- |
| `01_EXECUTIVE/GM_SYSTEM_PROMPT.md`、`TASK_INTAKE_GATE.md` | 併入 [GM_ROUTING_MANUAL.md](01_EXECUTIVE/GM_ROUTING_MANUAL.md) §1–2 |
| `02_ORGANIZATION/prompts/`（7 份）、`departments/MARKETING.md` | 併入七張 [部門角色卡](02_ORGANIZATION/ORG_AND_RACI.md)（行銷併入業務與需求部） |
| V2 `roles/`（17 職能卡）、角色權限／協作矩陣、舊角色遷移、Codex 授權候選 | 收斂為 [ORG_AND_RACI.md](02_ORGANIZATION/ORG_AND_RACI.md) §2 對照表與 §4 共通規則 |
| V2 共用契約、商務交接、任務交接 | 併入 GM 派工路由、維運商務部角色卡、[TASK_HANDOFF.md](07_TEMPLATES/TASK_HANDOFF.md) |
| V2／CB002 來源登錄、驗收結果、獨立覆核、驗證紀錄；`06_SYSTEM_AND_GOV/AI_OPT_001/`（含測試程式）；私人跨系統交接 | 不進 main，原樣保存於分支 `archive/XKS-2026-0012-company-brain-v2-candidate`（commit `e6683a6`），說明見 [AI_SYSTEM_OPS §四](06_SYSTEM_AND_GOV/AI_SYSTEM_OPS.md) |

## 六、修改本手冊

1. 從最新 `main` 開 `doc/<XS或XKS編號>-<slug>` 分支；Commit 採 Conventional Commits。
2. PR 描述最前面附經手紀錄（[範本](07_TEMPLATES/HANDLING_RECORD_AND_PR.md)）。
3. 董事長於 PR 留言 `CHAIRMAN-APPROVED <SHA>` 後，由 GM 以 `--merge` 合併；保留分支。
