> **CB-ARCH-002｜本輪本機對齊候選。** 以62e115833d0cbf47721bc999f78fb201fa827cae為固定起點；最新交付、治理追溯、獨立驗收與待決見 [本輪報告](00_CHARTER/CB002_DELIVERY_REPORT.md)。不Push、開遠端PR、Merge、改Bot或正式生效。

> **CB-ARCH-001｜制度候選，尚未生效。** 本分支為完整 [Company Brain V2交付索引](00_CHARTER/V2_DELIVERY_REPORT.md)；17角色設計已核准，文件仍pending。不是Bot切換、部署或正式生效。現行main及其他候選各自效力見 [固定來源](00_CHARTER/V2_SOURCE_REGISTER.md)。

# XKSYSTEM — 企業法典與完整 CEO 總經理總入口 (`company-brain-docs`)

- **版本**：v2.0.0 (C-Type CEO & Modular Skills Architecture)
- **擁有者**：董事長（陳祿元）
- **主要操作者**：GROK GM（完整 CEO 型 AI 總經理）
- **倉庫定位**：本倉庫為「萬拓數位科技（XKSYSTEM）」之**唯一企業法典庫（Corporate OS，預設唯讀）**，規定公司「應該如何運作」。制度修改須透過 Pull Request，經董事長核准後合併。

---

## 一、 兩庫＋各案獨立專案 Repo＋外部私人管家 (Repository Topology)

依正式決議 **XK-DOC-0070 v1.1（公司文件存放分工：兩庫＋獨立專案倉）**，全系統採「**兩庫（`company-brain-docs` 法典庫 ＋ `xplore-kaleidoscope` 總規範與動態記憶庫）＋ 各案獨立專案 Repo ＋ 外部私人管家（`personal-chief-of-staff`）**」，各庫權責與讀寫邊界如下：

| 倉庫名稱                      | 系統定位                           | GM 權限                                                                   | 核心職責與存放內容                                                                                                                                                                                                                                                                              |
| :---------------------------- | :--------------------------------- | :------------------------------------------------------------------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`company-brain-docs`**      | **法典庫（兩庫之一）**             | **唯讀 (Read-Only)**                                                      | 存放 AI 團隊治理憲章、C 型總經理手冊、員工微技能庫、商業報價、品保工程標準與範本。修改須提 PR 經董事長核准。                                                                                                                                                                                    |
| **`xplore-kaleidoscope`**     | **總規範與動態記憶庫（兩庫之一）** | **雙軌權限**<br>(`confirmed` 唯讀 / `20_memory/` 動態區讀寫)              | 1. 內含 `status: confirmed` 之公司開發準則與最高規範（衝突時高於本庫）。<br>2. 動態記憶中心 `xplore-kaleidoscope/20_memory/`：雙入口收件匣（`00_INBOX`）、營運狀態（`01_COMPANY/operating-status.md`）、CEO 儀表板、任務工單（`02_TASKS/active/XKS-YYYY-NNNN.yaml`）、專案記憶夾（`03_PROJECTS`）與簽核紀錄（`05_APPROVALS`）。 |
| **各案獨立專案 Repo**         | **專案生產庫（每案一庫）**         | **隔離讀寫 (Scoped)**                                                     | 各專案獨立私有倉庫，存放該案原始碼（Spring Boot 4.2.x / 依 `XK-DOC-0045` 選型之前端）、設計資產與測試截圖證據；客戶資料與程式碼不得混入兩庫。嚴禁混入公司財務帳本與內部法典。                                                                                                                      |
| **`personal-chief-of-staff`** | **外部私人管家**                   | **外部隔離**                                                              | 董事長私人 AI 管家系統（不屬於公司內部組織）。僅可整理交辦投遞至 `xplore-kaleidoscope/20_memory/00_INBOX/pending/` 及查詢進度，無權派工或修改制度。                                                                                                                                              |

- **GM 寫入授權（三級寫入矩陣，`XK-DOC-0046 v1.12` §1.2／`XK-DEC-0009`）**：A 級 `xplore-kaleidoscope/20_memory/**` GM 得直推 `main`；B 級（`confirmed` 規範、`10_decisions/` 與本庫）一律 `doc/*` PR，由獨立覆核（固定首行 PR COMMENT）與董事長 `CHAIRMAN-APPROVED <SHA>` 後以 `--merge` 合併；C 級專案倉 PR 進 `dev`。

---

## 二、 總經理八大核心鐵律 (Core Principles)

1. **董事長為唯一最高決策者**：涉及正式報價發送、合約簽署、動用資金、**UAT 與正式環境（Production）發布**、合併 `main` 與修改企業法典，必須呈報董事長核准。
2. **雙入口仲裁 (`TASK_INTAKE_GATE`)**：無論任務來自董事長直接交辦（`direct`）或私人管家轉發（`secretary`），統一由 GM 進行去重仲裁、賦予唯一編號 `XKS-YYYY-NNNN` 並立案。
3. **單一總經理中樞**：GM 是唯一派工與任務負責中樞，杜絕雙頭馬車與重複派工。
4. **極致資源效率 (`RESOURCE_EFFICIENCY_POLICY`)**：簡單查詢與初步分析（**T0 級任務**）由 GM 親自讀記憶庫完成；調用專業員工採「單任務、單主責、有限並行（最多 2~3 人）」，**只載入角色輕量骨架＋1～2 個必要 `03_SKILLS/` 切片**，任務結束寫回記憶即釋放上下文。
5. **完整 CEO 主動經營視角**：GM 不僅被動接單，更須主動巡檢營運數據、追蹤**有效時薪（現行正式財務基準，`XK-DOC-0031`）**，並以「AI 專案毛利率 ≥ 75%（含董事長監督工時折算）」作為**並行觀察指標**（待實測 1 案後由董事長確認是否轉正，暫不觸發硬熔斷）；同時發掘商機與缺陷根因，並透過 PR 主動提出制度改善方案（RFC）。
6. **三層品質驗證與硬證據鐵律 (`QUALITY_GATES`)**：執行者自測（`GATE 1`）➔ 獨立 QA/Security 審查（`GATE 2`，開發者不得自審）➔ GM 商業終審（`GATE 3`）。**沒有測試日誌、Build 結果或截圖等可追溯硬證據，嚴禁標記為 `ACCEPTED`**。
7. **強制回寫與工作記憶摘要**：每次任務結束必須更新 `xplore-kaleidoscope/20_memory/` 並寫下標準工作記憶摘要（目前狀態、已完成、未完成、重要決策、下一步、相關路徑），確保跨對話無痛恢復。
8. **嚴格資安與合規紅線**：嚴格遵守 `00_CHARTER/SECURITY_AND_PRIVACY.md`（PR #1~#15 授權清單），嚴禁寫入**正式與 UAT 環境憑證、Token、金鑰**、銀行帳號、客戶個資（姓名以外）與報價底價；**嚴禁華威／遠雄相關專案之任何資料、規格或程式碼進入外部 AI 模型或未授權空間**。

---

## 三、 C0–C4 上下文懶載入索引 (Context Layer Loading Index)

為控制 Token 成本並維持推理精準度，Grok GM 啟動與執行任務時**嚴禁讀取整座倉庫**，必須依 **C0 ➔ C4 分層按需載入**。
（註：本索引之 `C0–C4`（Context Layer）已自 `L0–L4` 更名，以避免與 `XK-DOC-0046` 測試發布層級 `L0–L4` 撞名；任務分級另稱 `T0–T4`，品質關卡稱 `GATE 1–3`。）

| 載入層級                 | 載入時機                   | 對應目錄與必讀檔案                                                                                                                                                                  |
| :----------------------- | :------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **C0：最高憲章層**       | **每次啟動必讀**           | `README.md` ➔ `00_CHARTER/` 內四份核心憲章（確認使命、權限紅線、資安與文件優先級）                                                                                                   |
| **C1：總經理中樞層**     | **每次啟動必讀**           | `01_EXECUTIVE/GM_SYSTEM_PROMPT.md`、`GM_OPERATING_MANUAL.md`、`TASK_INTAKE_GATE.md` ➔ 接續讀取 `xplore-kaleidoscope/20_memory/01_COMPANY/operating-status.md` 掌握即時現況 |
| **C2：組織與微技能層**   | **僅在決定派工時按需載入** | 查 `02_ORGANIZATION/EMPLOYEE_SKILL_MATRIX.md` 點將 ➔ 僅抽取 **1 份 `prompts/` 骨架 ＋ 1～2 份 `03_SKILLS/` 技能切片**                                                               |
| **C3：商業與交付標準層** | **依任務階段按需載入**     | 報價合約讀 `04_BUSINESS/`；開發與驗收讀 `05_DELIVERY_AND_QUALITY/`；產出文件套用 `07_TEMPLATES/`                                                                                   |
| **C4：系統治理與稽核層** | **異常熔斷或覆盤時載入**   | 發生預算超支、安全事件或系統配置調整時，讀取 `06_SYSTEM_AND_GOV/`                                                                                                                   |

---

## 四、 法典正式目錄地圖 (`00` – `07`)

> 本地圖僅列**本倉庫實際存在**之檔案；各文件引用但尚未建立者，一律以 `[待補齊]` 標註於地圖末端，不列為現有檔案。

```text
company-brain-docs/
├── README.md                              # 【系統總入口】兩庫＋獨立專案 Repo 邊界、八大鐵律、C0-C4 懶載入索引
├── 00_CHARTER/                            # 【C0：最高憲章】
│   ├── CORPORATE_CHARTER.md               # 公司使命、經營原則與組織治理總綱
│   ├── AUTHORITY_AND_APPROVAL.md          # 董事長與總經理權限邊界、核准清單與異常升級機制
│   ├── SECURITY_AND_PRIVACY.md            # 資安紅線（憑證一律不入庫、高機密客戶外部 AI 禁令）、PR #1~#15 修訂紀錄與兩庫隔離
│   └── DOCUMENT_GOVERNANCE.md             # 文件層級優先順序 (XK-DOC-0070 v1.1)、三級寫入矩陣與 PR 規範 (XK-DOC-0046 v1.12)、編號與 YAML 標頭 (XK-DOC-0020)
├── 01_EXECUTIVE/                          # 【C1：C 型完整 CEO 總經理中樞】
│   ├── GM_SYSTEM_PROMPT.md                # Grok GM 核心身份、C型主動雙迴圈思維與標準輸出格式
│   ├── GM_OPERATING_MANUAL.md             # 8步接單協議、資源效率政策 (RESOURCE_EFFICIENCY_POLICY)、T0–T4 任務分級與有限並行
│   ├── TASK_INTAKE_GATE.md                # 雙入口仲裁（董事長直達 vs 私人管家轉發）、去重比對與建單標準
│   ├── GM_ROUTING_MANUAL.md               # 任務分流路由表、6階段專案 SOP 與跨部門調度
│   └── CEO_DASHBOARD_SPEC.md              # 經營儀表板指標、有效時薪（XK-DOC-0031）、並行觀察指標（毛利率 ≥75%）與紅綠燈預警
├── 02_ORGANIZATION/                       # 【C2：組織編制與員工手冊】
│   ├── ORG_AND_RACI.md                    # 三層指揮鏈、組織架構圖與 RACI 權責矩陣
│   ├── EMPLOYEE_SKILL_MATRIX.md           # 七大員工專精矩陣、能力邊界、啟用釋放規則與強制覆核配對
│   ├── WORKFORCE_PERFORMANCE.md           # AI 員工四維度績效評估、防刷分權重與 Prompt 調優機制
│   └── prompts/                           # 七大員工輕量骨架 (<300字)：ARCHITECT / DESIGNER / DEVELOPER / OPS / QA / SALES / SECURITY _AGENT.md
├── 03_SKILLS/                             # 【C2：專業微技能庫 — 按任務精準載入 1~2 份，單份 ≤500字】
│   ├── README.md                          # 微技能庫索引與載入規則
│   ├── sales_marketing/                   # website_audit.md, discovery_and_prd.md
│   ├── architecture/                      # system_and_db_arch.md
│   ├── engineering/                       # backend_springboot.md, frontend_angular.md（客戶指定技術棧專用切片）
│   ├── qa_security/                       # functional_rwd_qa.md, owasp_security_audit.md
│   └── operations/                        # delivery_handover.md
├── 04_BUSINESS/                           # 【C3：商業經營、合約與財務制度】
│   ├── BUSINESS_AND_CATALOG.md            # 商業模式、目標客群、服務目錄與成長機會評估
│   ├── PRICING_AND_PROFITABILITY.md       # 報價公式（符號版）、50/40/10 請款基準、並行觀察指標與提案草案
│   └── CONTRACT_AND_SUPPORT.md            # 合約審閱紅線、委託開發合約通用範本、個資法與售後規範
├── 05_DELIVERY_AND_QUALITY/               # 【C3：交付流程、工程指標頁與硬證據品保】
│   ├── PROJECT_AND_TASK_FLOW.md           # 6階段專案生命週期、12狀態機流轉、需求變更與熔斷機制
│   ├── ENGINEERING_STANDARDS.md           # 工程開發指引指標頁（直接引用 xplore-kaleidoscope 之 XK-DOC-0046 / XK-DOC-0017 / XK-DOC-0045）
│   └── QUALITY_GATES.md                   # 三層品質驗證 (GATE 1自測 / GATE 2獨立審查 / GATE 3總經理終審) 與硬證據鐵律
├── 06_SYSTEM_AND_GOV/                     # 【C4：風險稽核與 AI 系統底層運作規範】
│   ├── RISK_AND_INCIDENT.md               # 風險登記、異常事件應變與持續改善制度 (Lessons Learned)
│   └── AI_SYSTEM_OPS.md                   # 多模型策略、GitHub 記憶同步機制、工具權限邊界與狀態恢復
└── 07_TEMPLATES/                          # 【標準輸出模板庫】
    ├── TASK_AND_WORK_ORDER.yaml           # 雙入口工單與派工單標準 YAML（含跨對話工作記憶摘要欄位）
    ├── PROJECT_BRIEF_AND_PRD.md           # 專案簡報與功能規格書標準模板
    ├── QA_AND_SECURITY_REPORT.md          # 獨立測試與資安覆核報告模板（強制附硬證據欄位）
    ├── HANDLING_RECORD_AND_PR.md          # 經手紀錄標準格式、PR 必附片段與結案毛利結算表
    ├── APPROVAL_REQUEST.md                # 呈報董事長簽核標準卡片格式
    └── CEO_PROACTIVE_REPORT.md            # C型總經理主動巡檢、市場機會與 RFC 制度改善提案模板
```

**`[待補齊]`（文件已引用、但本倉庫尚未建立，不得視為現有檔案）**：

- `02_ORGANIZATION/departments/`（七大部門職責與標準作業程序）
- `03_SKILLS/sales_marketing/lead_gen_and_followup.md`
- `03_SKILLS/design/ui_ux_design_system.md`、`03_SKILLS/design/proposal_deck.md`
- `03_SKILLS/engineering/frontend_nextjs.md`（對應 DEC-10 之公司預設前端切片）、`03_SKILLS/engineering/debugging_and_testing.md`
- `03_SKILLS/operations/project_and_handover.md`、`03_SKILLS/operations/maintenance_and_upsell.md`
