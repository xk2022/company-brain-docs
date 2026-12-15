> **CB-ARCH-006｜Company Brain V2.0＋AI-OPT-001 發布前候選。** 完整17角色設計及12項管理方向已核准；文件仍為候選，**NOT_EFFECTIVE**。治理基準 `9304428d5d71dc64a44d06147c760a6032fbb8bf` 與 Token 優化基準 `4f9145e76e5bcb951ac910f0d2ed80447d505f05` 永久保留；本 README 的導航修訂沿其後續 Commit 追溯，不改寫原候選或原證據。
>
> 遠端保存及 main 整合程序已獲 CB-ARCH-006／006R 核准；實際保存仍待 **P01 人工原案／配號與權威讀回、P02 App 整合安全基線**。正式 Gate、精確 Head 核准及適用 hold 另行處理。目前 **LOCAL_ONLY／NOT_READY_FOR_CHAIRMAN_REVIEW**，沒有以管理方向核准宣告制度生效、Bot 啟用或工具權限移轉。
>
> 歷史與固定證據：[CB-ARCH-001 交付](00_CHARTER/V2_DELIVERY_REPORT.md)、[CB-ARCH-002／003 交付與補證](00_CHARTER/CB002_DELIVERY_REPORT.md)、[管理決議與發布準備](00_CHARTER/CB002_DECISIONS_AND_RELEASE_READINESS.md)、[AI-OPT-001](06_SYSTEM_AND_GOV/AI_OPT_001/README.md)。原報告的固定 Head、FAIL／PASS／NOT_VERIFIED 與當時限制保留，不自動套用後續 Head。

# XKSYSTEM — 企業法典與完整 CEO 總經理總入口 (`company-brain-docs`)

- **文件版本**：Company Brain `2.0-candidate` ＋ AI-OPT-001 本機衍生候選；不是正式發布版本。
- **擁有者**：董事長（陳祿元）
- **經營與派工中樞**：GM；正式載體及工具資格依有效原授權，17角色不等於17個常駐 Bot。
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

- **GM 寫入授權（三級寫入矩陣，`XK-DOC-0046 v1.12` §1.2／`XK-DEC-0009`）**：A 級 `xplore-kaleidoscope/20_memory/**` GM 得直推 `main`；B 級（`confirmed` 規範、`10_decisions/` 與本庫）一律 `doc/<有效XS或XKS>-<slug>` PR，由獨立覆核（固定首行 PR COMMENT）與董事長 `CHAIRMAN-APPROVED <SHA>` 後以 `--merge` 合併；C 級專案倉 PR 進 `dev`。

---

## 二、 總經理八大核心鐵律 (Core Principles)

1. **董事長為唯一最高決策者**：涉及正式報價發送、合約簽署、動用資金、**UAT 與正式環境（Production）發布**、合併 `main` 與修改企業法典，必須呈報董事長核准。
2. **雙入口仲裁 (`TASK_INTAKE_GATE`)**：無論任務來自董事長直接交辦（`direct`）或私人管家轉發（`secretary`），統一由 GM 進行去重仲裁、賦予唯一編號 `XKS-YYYY-NNNN` 並立案。
3. **單一總經理中樞**：GM 是唯一派工與任務負責中樞，杜絕雙頭馬車與重複派工。
4. **極致資源效率 (`RESOURCE_EFFICIENCY_POLICY`)**：簡單查詢與初步分析（**T0 級任務**）由 GM 親自讀記憶庫完成；調用專業員工採「單任務、單主責、有限並行（最多 2~3 人）」，**依當次有效制度選定角色入口及1～2個必要 `03_SKILLS/` 切片**；V2完整角色契約、mandatory原文及必要審查不能被精簡卡省略。任務結束按原紀錄回寫規則處理，再釋放上下文。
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
| **C2：組織與微技能層**   | **僅在決定派工時按需載入** | 查 [角色／Skill矩陣](02_ORGANIZATION/EMPLOYEE_SKILL_MATRIX.md)，只取當次角色與1～2份必要Skill；V2以 [17份完整契約](02_ORGANIZATION/roles/) 對照，精簡卡僅導覽。既有 `prompts/` 資格與原啟動必讀仍按適用正式制度履行，不自動切換載體                                                               |
| **C3：商業與交付標準層** | **依任務階段按需載入**     | 報價合約讀 `04_BUSINESS/`；開發與驗收讀 `05_DELIVERY_AND_QUALITY/`；產出文件套用 `07_TEMPLATES/`                                                                                   |
| **C4：系統治理與稽核層** | **異常熔斷或覆盤時載入**   | 發生預算超支、安全事件或系統配置調整時，讀取 `06_SYSTEM_AND_GOV/`                                                                                                                   |

---

## 四、 文件目錄地圖 (`00` – `07`)

> 以下列主要現有入口，並非逐一展開全部檔案。文件存在不代表已生效；角色候選、歷史相容與Runtime衍生內容各守其效力與權限邊界。

```text
company-brain-docs/
├── README.md                              # 【系統總入口】兩庫＋獨立專案 Repo 邊界、八大鐵律、C0-C4 懶載入索引
├── 00_CHARTER/                            # 【C0：最高憲章】
│   ├── CORPORATE_CHARTER.md               # 公司使命、經營原則與組織治理總綱
│   ├── AUTHORITY_AND_APPROVAL.md          # 董事長與總經理權限邊界、核准清單與異常升級機制
│   ├── SECURITY_AND_PRIVACY.md            # 資安紅線（憑證一律不入庫、高機密客戶外部 AI 禁令）、PR #1~#15 修訂紀錄與兩庫隔離
│   ├── DOCUMENT_GOVERNANCE.md             # 文件權威、效力、三級寫入與 PR／配號規範
│   ├── V2_COMMON_CONTRACT.md              # 角色共用權限、生命週期與資料護欄候選
│   ├── V2_SOURCE_REGISTER.md              # 正式／候選來源及原生效證據
│   └── CB002_*.md                        # 002／003補證、決議、驗收及獨立技術報告
├── 01_EXECUTIVE/                          # 【C1：C 型完整 CEO 總經理中樞】
│   ├── GM_SYSTEM_PROMPT.md                # Grok GM 核心身份、C型主動雙迴圈思維與標準輸出格式
│   ├── GM_OPERATING_MANUAL.md             # 8步接單協議、資源效率政策 (RESOURCE_EFFICIENCY_POLICY)、T0–T4 任務分級與有限並行
│   ├── TASK_INTAKE_GATE.md                # 雙入口仲裁（董事長直達 vs 私人管家轉發）、去重比對與建單標準
│   ├── GM_ROUTING_MANUAL.md               # Stage 0–6既有流程與跨部門路由
│   └── CEO_DASHBOARD_SPEC.md              # 經營儀表板指標、有效時薪（XK-DOC-0031）、並行觀察指標（毛利率 ≥75%）與紅綠燈預警
├── 02_ORGANIZATION/                       # 【C2：組織編制與員工手冊】
│   ├── ORG_AND_RACI.md                    # 17角色、四職能中心與44項RACI候選
│   ├── ROLE_PERMISSION_MATRIX.md          # 角色可做／須核准／禁止及資格邊界
│   ├── ROLE_COLLABORATION_MATRIX.md       # 上下游交接、備援與回報
│   ├── EMPLOYEE_SKILL_MATRIX.md           # 17角色／15 Skill逐章映射
│   ├── LEGACY_ROLE_MIGRATION.md           # 19歷史角色相容及原資格保留
│   ├── WORKFORCE_PERFORMANCE.md           # 反造假績效及工作品質
│   ├── roles/                            # 17份完整角色契約，每份16項
│   ├── permissions/                      # 兩份Codex授權遷移候選，未授實權
│   ├── departments/                      # 既有部門手冊／歷史相容來源
│   └── prompts/                          # 既有七份骨架；數量不代表V2編制或資格移轉
├── 03_SKILLS/                             # 【C2：15份實體Skill，按需選1～2份及必要依賴】
│   ├── README.md                          # 微技能庫索引與載入規則
│   ├── sales_marketing/                   # 公開獲客、官網健檢、訪談／PRD（3份）
│   ├── design/                            # UX／視覺、提案簡報（2份）
│   ├── architecture/                      # 系統與DB（1份）
│   ├── engineering/                       # Spring Boot、Angular、Next.js、除錯自測（4份）
│   ├── qa_security/                       # 品質與安全獨審（2份）
│   └── operations/                        # 專案、交付、維運續約（3份）
├── 04_BUSINESS/                           # 【C3：商業經營、合約與財務制度】
│   ├── BUSINESS_AND_CATALOG.md            # 商業模式、目標客群、服務目錄與成長機會評估
│   ├── PRICING_AND_PROFITABILITY.md       # 報價公式（符號版）、50/40/10 請款基準、並行觀察指標與提案草案
│   └── CONTRACT_AND_SUPPORT.md            # 合約審閱紅線、委託開發合約通用範本、個資法與售後規範
├── 05_DELIVERY_AND_QUALITY/               # 【C3：交付流程、工程指標頁與硬證據品保】
│   ├── PROJECT_AND_TASK_FLOW.md           # Stage 0–6原程序、Stage 7分類候選；不新增任務狀態
│   ├── ENGINEERING_STANDARDS.md           # 工程開發指引指標頁（直接引用 xplore-kaleidoscope 之 XK-DOC-0046 / XK-DOC-0017 / XK-DOC-0045）
│   ├── QUALITY_GATES.md                   # 三層品質驗證與硬證據，GM不代雙PASS
│   └── SHARED_PLATFORM_GOVERNANCE.md       # 共用架構／實作／整合及獨審分責
├── 06_SYSTEM_AND_GOV/                     # 【C4：風險稽核與 AI 系統底層運作規範】
│   ├── RISK_AND_INCIDENT.md               # 風險登記、異常事件應變與持續改善制度 (Lessons Learned)
│   ├── AI_SYSTEM_OPS.md                   # 原紀錄single-writer、工具權與Token規劃
│   ├── PRIVATE_COMPANY_HANDOFF.md         # Alfred／APEX到公司GM的正式交接
│   └── AI_OPT_001/                        # 衍生候選；不是正式契約或已部署Prompt
│       ├── README.md                     # 優化候選入口及未驗邊界
│       ├── CORE_PROMPT.md                 # 精簡核心導覽，未替換GM_SYSTEM_PROMPT
│       ├── LOADING_CONTRACT.md            # K.L0–K.L4、cold/warm/unknown及回查
│       ├── ROUTING_AND_SKILLS.json        # 最小角色路由、15 Skill固定版本索引
│       ├── runtime_roles/                 # 17張精簡卡、16節map及shared guard
│       ├── memory/                        # 原紀錄增量／交接契約、schema、合成例
│       ├── metrics/                       # cl100k/o200k代理估算及固定輸入證據
│       ├── recovery_testpack/             # 6組A/B、12次任務；尚未執行
│       ├── tools/                         # 離線讀取計畫與定向驗證工具
│       ├── validation/                    # 固定原Head的本機靜態／合成證據
│       └── reviews/                       # 固定原Head的非作者技術覆核
└── 07_TEMPLATES/                          # 【標準輸出模板庫】
    ├── TASK_AND_WORK_ORDER.yaml           # 雙入口工單與派工單標準 YAML（含跨對話工作記憶摘要欄位）
    ├── PROJECT_BRIEF_AND_PRD.md           # 專案簡報與功能規格書標準模板
    ├── QA_AND_SECURITY_REPORT.md          # 獨立測試與資安覆核報告模板（強制附硬證據欄位）
    ├── HANDLING_RECORD_AND_PR.md          # 經手紀錄標準格式、PR 必附片段與結案毛利結算表
    ├── APPROVAL_REQUEST.md                # 呈報董事長簽核標準卡片格式
    ├── CEO_PROACTIVE_REPORT.md            # C型總經理主動巡檢、市場機會與 RFC 制度改善提案模板
    └── V2_TASK_HANDOFF.md                 # 既有工單的角色交接及證據欄位
```

## 五、 17角色、完整契約與授權分界

董事長不計入AI編制；GM為最高經營及正式派工中樞。四中心只作職能分類，沒有新增主管。下列為已核准組織方向的制度候選，正式資格／載體仍取原有效授權與個案scope。

| 分類 | 角色 |
| --- | --- |
| 最高經營 | GM |
| 商務發展中心 | HEADHUNTER、SALES、MARKETING |
| 產品與交付中心 | PRODUCT_MANAGER、DESIGNER、PROJECT_MANAGER、CUSTOMER_SUCCESS |
| 技術研發中心 | ARCHITECT、PLATFORM_ENGINEER、PRODUCT_ENGINEER、DEVOPS |
| 企業營運中心 | FINANCE、ADMIN、AI_GOVERNANCE |
| 獨立品質與風險監督 | QA、SECURITY；不隸屬開發執行團隊，保有退件及重大風險直達董事長的權責 |

[17份完整角色卡](02_ORGANIZATION/roles/)各具16項契約，共272欄：Identity、Mission、Ownership、Responsibilities、Authority、Approval Required、Prohibited Actions、Input Contract、Output Contract、Collaboration、Lifecycle、Tools、Data Boundary、Escalation、Acceptance、Performance。共用內容以 [V2_COMMON_CONTRACT](00_CHARTER/V2_COMMON_CONTRACT.md) 為候選單一來源，不在短卡另訂權限或較低驗收。

[44項RACI](02_ORGANIZATION/ORG_AND_RACI.md) 每列保留唯一A及主責R；[權限矩陣](02_ORGANIZATION/ROLE_PERMISSION_MATRIX.md)、[協作矩陣](02_ORGANIZATION/ROLE_COLLABORATION_MATRIX.md)及 [19歷史映射](02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md)分開描述責任、交接與操作資格。RACI、Skill、主管身分、共用Bot、備援或單次核准不自動授予其他角色操作權。PLATFORM_ENGINEER／PRODUCT_ENGINEER不繼承DEVELOPER的Codex；[兩份權限遷移候選](02_ORGANIZATION/permissions/)及OPS逐動作拆分仍待適用原證與核准，不批改歷史工單Owner。

## 六、 AI-OPT-001與文件權威

| 文件類別 | 入口及使用邊界 |
| --- | --- |
| 適用正式治理來源 | 依 [DOCUMENT_GOVERNANCE](00_CHARTER/DOCUMENT_GOVERNANCE.md)、[固定來源登錄](00_CHARTER/V2_SOURCE_REGISTER.md)與 [002／003來源登錄](00_CHARTER/CB002_SOURCE_REGISTER.md)核原生效依據；本地分支或main可見不等於每段條文均已生效。 |
| V2完整制度候選 | 組織、完整16契約、RACI及矩陣為pending，不能覆寫現行正式制度；管理方向核准與正式生效分開。 |
| 核心Prompt與17張精簡卡 | [CORE_PROMPT](06_SYSTEM_AND_GOV/AI_OPT_001/CORE_PROMPT.md)、[runtime_roles/README](06_SYSTEM_AND_GOV/AI_OPT_001/runtime_roles/README.md)及 [16節來源map](06_SYSTEM_AND_GOV/AI_OPT_001/runtime_roles/index.json)是 `derived=true`／`normative=false` 的導覽。未安裝、未授權，不取代 [原GM_SYSTEM_PROMPT](01_EXECUTIVE/GM_SYSTEM_PROMPT.md)、完整契約或mandatory正文。 |
| 按需知識與Skill | [載入契約](06_SYSTEM_AND_GOV/AI_OPT_001/LOADING_CONTRACT.md)的K.L0–K.L4是知識路由，與C0–C4、測試L0–L4、任務T0–T4及Gate分開；[15份Skill](03_SKILLS/README.md)與 [版本／角色路由索引](06_SYSTEM_AND_GOV/AI_OPT_001/ROUTING_AND_SKILLS.json)按需選取，不全包常駐、不授工具權。 |
| 增量工作記憶 | [memory/CONTRACT](06_SYSTEM_AND_GOV/AI_OPT_001/memory/CONTRACT.md)沿原task／原repo／原Issue與revision、delta及證據游標；不建第二套權威紀錄。保留歷史、核准撤回、FAIL→修正→重測及原窗口回報。 |
| 量測與覆核證據 | [metrics/README](06_SYSTEM_AND_GOV/AI_OPT_001/metrics/README.md)、[QA技術報告](06_SYSTEM_AND_GOV/AI_OPT_001/reviews/QA_REVIEW.md)、[SECURITY技術報告](06_SYSTEM_AND_GOV/AI_OPT_001/reviews/SECURITY_REVIEW.md)各依原固定來源／Head解讀。代理Token估算與文件模擬不是Grok實測，也不替代正式Gate或後續新Head覆核。 |

`CURRENT_COMPLIANT` 保留適用啟動必讀及當角完整原文；只有同context正文可證仍可見，且來源、身份／目的／資料域／scope、效力、核准、hold及原紀錄revision均仍有效時，才避免重複取同內容。Hash／loaded清單不證ACL或可見性；來源變更、權限不明、重大決策、安全事件或必要原文不可取得時，回查原權威並停止相依動作。替換全文的 `REPLACEMENT_EXPERIMENT_NOT_ADOPTED` 尚未採用，不因本README更新而啟用。

## 七、 快速使用指南

1. **先核版本與效力。** 以本README所在Commit查看內容，再依上述來源核適用正式制度、任務及權限；沿C0／C1履行必要原文，不把候選摘要當授權。
2. **公司任務走GM原入口。** 依 [TASK_INTAKE_GATE](01_EXECUTIVE/TASK_INTAKE_GATE.md)先去重、關聯原案及正式派工，保持唯一owner。私人任務經 [正式跨系統交接](06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md)，不混資料域或接管私人治理。
3. **按交付物選角色與Skill。** 對照完整角色、RACI／權限及Skill矩陣，取當次1～2份必要Skill與依賴；進度查詢不廣播喚醒，QA／SECURITY及適用核准不因節省Token而省略。
4. **查AI-OPT候選時按需導航。** 先讀 [AI_OPT_001/README](06_SYSTEM_AND_GOV/AI_OPT_001/README.md)，再選單角精簡卡及必要原文、路由entry、原任務摘要／delta；metadata或摘要失效即補受影響來源，不重讀整庫。
5. **回原紀錄及原窗口。** 按增量／交接契約由原具權者處理revision、唯一owner及必要節點，不改寫歷史、平行建單或以備援取得新權。
6. **只執行當次獲權驗收。** 恢復後 [最小測試包](06_SYSTEM_AND_GOV/AI_OPT_001/recovery_testpack/README.md)預設6組配對A/B、12次scheduled task executions（不是12次模型calls）；先具備宿主／usage／原授權等前置，失敗即停、不自動retry。17角色catalog不自動展開；按當次實際變更及授權選必要驗證。

## 八、 當前版本、驗收與生效狀態

| 項目 | 狀態及依據 |
| --- | --- |
| 組織與管理方向 | 完整17角色及既有12項方向 `MANAGEMENT_DIRECTION_APPROVED`；不是實際工具授權或制度發布核准。 |
| 固定候選 | 930治理104檔；4f Token候選在其上新增48檔，共152檔。README修訂沿新Commit追溯，兩原始SHA／Tree及舊報告不改寫。 |
| 本機驗證／技術覆核 | 原136角色邊界、13治理追溯、36文件情境及AI-OPT定向檢查／非作者技術覆核留於各固定Head；本機PASS不替代正式Gate。後續README變更的受影響覆核以新Head另記於CB-ARCH-006既有受控紀錄，不倒填舊報告。 |
| Grok Runtime／工具操作／實際Token | `NOT_VERIFIED`，原因 `GROK_QUOTA_EXHAUSTED`；宿主與usage等缺證保留。cl100k／o200k僅對既有固定輸入作代理估算，沒有實際節省率達標聲稱；本次README文字成本未重新估算。 |
| 上游及正式Gate | `UPSTREAM_ALIGNMENT_NOT_VERIFIED`／`FORMAL_GATE_NOT_VERIFIED`，U01–U07依範圍保留；新Head需適用精確Head覆核及主席核准，原技術報告不自動覆蓋。 |
| 候選保存／main整合 | 程序已核准，P01人工程序已批准、待實際原案／防撞／配號及權威讀回；P02 App觸發／資料／費用基線仍待原證。本機 `LOCAL_ONLY`，未Push／PR／Merge。正式Gate未驗不全面阻擋符合安全條件的WIP保存。 |
| 正式效力／啟用 | `NOT_READY_FOR_CHAIRMAN_REVIEW`／`NOT_EFFECTIVE`；Role／Skill／Bot／Tool／Knowledge／State分離。Stage7仍為營運分類候選，不新增任務狀態、排程、24/7或免費維護承諾。 |
| 安全與支出 | 既有SEC104及安全／法律／契約／分發／發布hold不解除；新增現金NT$0，不購額度、不呼叫Grok、不改Bot／帳號／工具權、不部署或恢復CI/CD。 |
