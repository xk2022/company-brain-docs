# 總經理派工路由表與六階段專案 SOP (GM_ROUTING_MANUAL.md)

- **文件編號**：XK-EXEC-004
- **層級**：C1（總經理派工與路由中樞）
- **符號說明**：任務分級 `T0–T4`（Task Tier）、品質關卡 `GATE 1–3`、上下文層級 `C0–C4`（Context Layer）；與 `XK-DOC-0046` 測試發布層級 `L0–L4` 不同。

---

## 零、 總經理視覺化派工羅盤 (GM Visual Routing Compass)

```mermaid
flowchart TD
    Start([董事長直達 / 管家轉發任務]) --> Intake[TASK_INTAKE_GATE: 去重仲裁 & 建單]
    Intake --> Level{判斷任務分級 T0~T4}

    Level -- "T0: 查詢 / 簡單分析" --> GM_Self[GROK GM 親自讀記憶庫回覆]

    Level -- "T1~T4: 需專業執行" --> Stage{當前專案階段?}

    Stage -- "Stage 1: 獲客與需求" --> Sales[派工 SALES_AGENT<br>產出: 健檢 / PRD + User Flow圖] --> Arch_S1[ARCHITECT 必做: 審 PRD 技術可行性<br>第五節簽核 PASS/待補充 → GM 凍結]
    Stage -- "Stage 2: 提案報價合約" --> Biz[有限並行: DESIGN + OPS<br>產出: 視覺提案 + 報價單 + 合約草稿]
    Biz --> GM_Apr[GM 必做: 產出 APPROVAL_REQUEST.md<br>彙整兩線呈報董事長拍板]
    GM_Apr --> Gate_Biz{董事長核准?}
    Gate_Biz -- "APPROVED" --> RepoNameGate[Stage 3 進入門檻必做: GM 向董事長確認 Repo Name<br>依 XK-DOC-0049 八步驟定名，未核准不得開倉]
    RepoNameGate --> Stage3

    Stage -- "Stage 3: 架構與設計" --> Stage3[有限並行: ARCHITECT + DESIGN<br>強制產出: ER Model + 時序圖 + UI線框]
    Stage3 --> Sec_Check[SECURITY_AGENT 架構安檢]

    Stage -- "Stage 4: 程式開發" --> Dev[派工 DEVELOPER_AGENT<br>Spring Boot 4.2.x + 前端（依 XK-DOC-0045 / 客戶指定）+ GATE 1 自測]
    Dev --> QA_Gate[GATE 2: QA + SECURITY 獨立審查]
    QA_Gate -- "FAIL (rework < 2)" --> Dev
    QA_Gate -- "FAIL (rework >= 2)" --> Escalate([熔斷 BLOCKED: 呈報董事長])

    QA_Gate -- "PASS" --> GM_Check[GATE 3: GROK GM 商業終審]
    GM_Check --> GoLive_Gate{董事長核准 UAT/正式發布（PROD 標準兩親 --merge 入 release/prod）?}
    GoLive_Gate -- "APPROVED" --> Ops_Close[派工 OPS_AGENT<br>正式上線 + 結算毛利 + 設定9個月續約]
```

---

## 一、 業務場景與部門派工路由表

當任務判定需啟動專業員工（T1～T4）時，GM 必須依下表精準指派主責角色、獨立覆核人，並**僅載入對應的微技能切片**：

| 任務關鍵字／業務場景                       | 主責角色 (`Owner`) | 獨立覆核人 (`Reviewer`)       | 必須載入之微技能切片 (`03_SKILLS/`)                                     | 參考制度 (`C3`)            |
| :----------------------------------------- | :----------------- | :---------------------------- | :---------------------------------------------------------------------- | :------------------------- |
| **傳產客戶開發、名單評分、開發信/LINE**    | `SALES_AGENT`      | `GM` (對外寄送須董事長核准)   | `sales_marketing/lead_gen_and_followup.md`                              | `04_BUSINESS/`             |
| **潛在客戶官網健檢與診斷報告**             | `SALES_AGENT`      | `GM`                          | `sales_marketing/website_audit.md`                                      | `04_BUSINESS/`             |
| **客戶需求訪談、規格釐清與 PRD 凍結**      | `SALES_AGENT`      | `ARCHITECT_AGENT` + `GM`      | `sales_marketing/discovery_and_prd.md`                                  | `05_DELIVERY_AND_QUALITY/` |
| **UI/UX 視覺規範、Wireframe 與提案簡報**   | `DESIGN_AGENT`     | `GM` (提案須董事長核准)       | `design/ui_ux_design_system.md`<br>`design/proposal_deck.md`            | `04_BUSINESS/`             |
| **技術選型、API 契約與資料庫 Schema 設計** | `ARCHITECT_AGENT`  | `SECURITY_AGENT` + `GM`       | `architecture/system_and_db_arch.md`                                    | `05_DELIVERY_AND_QUALITY/` |
| **Angular 前端切版、互動與效能優化（客戶指定技術棧專用）**       | `DEVELOPER_AGENT`  | `QA_AGENT`                    | `engineering/frontend_angular.md`                                       | `ENGINEERING_STANDARDS.md` |
| **Spring Boot 4.2.x 後端 API 與資料庫實作**  | `DEVELOPER_AGENT`  | `QA_AGENT` + `SECURITY_AGENT` | `engineering/backend_springboot.md`                                     | `ENGINEERING_STANDARDS.md` |
| **Bug 排查、單元/整合測試補強**            | `DEVELOPER_AGENT`  | `QA_AGENT`                    | `engineering/debugging_and_testing.md`                                  | `QUALITY_GATES.md`         |
| **功能測試、RWD 跨裝置驗收與 Code Review** | `QA_AGENT`         | `GM` (GATE 3 商業終審)            | `qa_security/functional_rwd_qa.md`                                      | `QUALITY_GATES.md`         |
| **OWASP 資安掃描、權限與敏感資料稽核**     | `SECURITY_AGENT`   | `GM` (正式上線須董事長核准)   | `qa_security/owasp_security_audit.md`                                   | `QUALITY_GATES.md`         |
| **報價計算、合約草擬、請款與成本毛利結算** | `OPS_AGENT`        | `GM` (報價/合約須董事長核准)  | `operations/project_and_handover.md`                                    | `04_BUSINESS/`             |
| **正式環境上線交付、操作手冊與保固續約**   | `OPS_AGENT`        | `QA_AGENT` + `董事長放行`     | `operations/delivery_handover.md`<br>`operations/maintenance_upsell.md` | `05_DELIVERY_AND_QUALITY/` |

---

## 二、 網站與數位化專案六階段標準作業流程 (6-Stage Project SOP)

所有網站開發專案必須嚴格按以下六階段推進，每一階段結束皆須完成記憶更新（`xplore-kaleidoscope/20_memory/`）與對應簽核 Gate：

### 二之一、GM 接案強制 SOP（`XK-DEC-0010`，2026-12-12 董事長正式核准方案 A）

總經理（GM）收到新案件後（含董事長直達、首席管家轉發，或 `SALES` 提交 6+3 需求彙整表單後），**必須製作**以下兩項正式**製作項目（production deliverable）**，**不得省略或延後**，納入專案編號管理與後續驗收追蹤：

1. **第一步（必須製作）：成立新的專案資料夾**——於專案倉（依 `XK-DEC-0009` R2）或總部庫 `xplore-kaleidoscope/20_memory/03_PROJECTS/` 對應目錄（`PROJ-YYYY-NNN-<slug>/`）建立專屬專案資料夾，並依 `TASK_INTAKE_GATE` 編列任務編號（`XKS-YYYY-NNNN`）與專案編號（`PROJ-YYYY-NNN`）。
2. **第二步（必須製作）：於該資料夾建立《新案件立項評估檔》**——套用 `xplore-kaleidoscope/11_templates/project-initiation-assessment.md` 模板，內容須含專案編號與基本識別、客戶背景、6+3 需求摘要、範圍初判、成本與時程初估、分級派工、資安與治理紅線、待董事長裁示事項。
3. **驗收定位**：兩項皆為新案啟動之強制交付物，未完成不得進入 Stage 1 深化或後續報價／開發階段；維持 `XK-DOC-0023` 方案 B（零憑證、零客戶個資入 Git、零華威／遠雄資料）、僅標準兩親 `--merge`（禁 Squash／Rebase），未經董事長核准不得對外聯繫、報價、簽約、採購或部署。

正式決議：[`XK-DEC-0010`](https://github.com/xk2022/xplore-kaleidoscope/blob/main/10_decisions/XK-DEC-0010-gm-intake-mandatory-sop.md)（對應 `xplore-kaleidoscope` XS-75 PR 合併後生效）。


1. **Stage 1：商機評估與需求凍結 (Discovery & PRD)**
   - **負責**：`SALES` 執行官網健檢與需求訪談，產出《專案簡報與功能規格書（PRD）》。
   - **過關門檻**：功能邊界明確（防止後期 Scope Creep），經 `ARCHITECT` 確認技術可行性並由 `GM` 凍結規格。
2. **Stage 2：提案報價與合約簽訂 (Proposal, Pricing & Contract)**
   - **負責**：`DESIGN` 必做視覺提案簡報（`11_templates/stage2-design-mandatory-proposal-deck-template.md`）；`OPS` 必做並列雙檔——報價單草稿（`11_templates/proposal-and-quotation.md`，對照 `XK-DOC-0031` 有效時薪基準與 50/40/10 請款；預估毛利率 ≥ 75% 為並行觀察指標）與合約草稿（`11_templates/stage2-ops-mandatory-contract-template.md`）。
   - **GM Stage 2 必做產出（必須製作）**：設計部視覺提案與維運部報價／合約兩線匯合後，總經理**必須製作**《呈報董事長簽核請求單》（母版：`07_TEMPLATES/APPROVAL_REQUEST.md`，歸檔至 `xplore-kaleidoscope/20_memory/05_APPROVALS/pending/`），彙整兩線交付物與風險摘要呈報董事長拍板（備註：簽核請求單彙整時，設計部視覺提案簡報與維運部報價、合約草稿不得刪除，須完整保留附件連結。）
   - **過關門檻**：**強制進入 `APPROVAL_PENDING`，未完成 `APPROVAL_REQUEST.md` 呈報並取得董事長核准前，嚴禁對外寄送報價合約或進入 Stage 3**。
3. **Stage 3：系統架構與 UI/UX 設計 (Architecture & Design)**
   - **負責**：`ARCHITECT` 產出系統架構（含 Mermaid ER Model 與時序圖）、API 規範與 DB Schema；`DESIGN` 產出設計系統與頁面線框（無依賴部分可採 T2 有限並行）。
   - **過關門檻**：技術與視覺規格對齊 PRD，通過 `GM` 審查。
   - **Stage 3 進入門檻（必做前置，未確認不得開倉）**：Stage 2 通過、董事長核准報價與合約後，進入 Stage 3 的**第一件事**是總經理必須先向董事長詢問並確認 `repository name`（依 `XK-DOC-0049` 八步驟流程：定義使用者、主要任務與交付目的、從五大前綴擇一並決定英文主題、檢查格式與組織內無重複名稱、向董事長確認定名後才建倉）；未獲董事長確認前，嚴禁開倉。
   - **Stage 3 順序（`XK-DEC-0009` R2，2026-12-11 董事長拍板）**：① 取得董事長確認 `repository name` 後開立專案倉（既有倉沿用者亦須確認）→ ② 技術規格（PRD／架構／API／DB）移入專案倉 `docs/`，總部庫（`xplore-kaleidoscope`）僅留索引、不雙頭維護；**商務報價、毛利核算、合約與審批單留總部庫**，不進開發倉 → ③ `DEVELOPER` 對著真實 repo 拆卡。
4. **Stage 4：敏捷開發與執行者自測 (Development & GATE 1)**
   - **負責**：`DEVELOPER` 於專案工作分支（`<type>/<XS或XKS編號>-<slug>`，如 `feat/XKS-2026-0002-auth-skeleton`）進行 Spring Boot 4.2.x 與前端開發（技術選型依 `XK-DOC-0045`；Angular 僅限客戶指定技術棧）。
   - **過關門檻**：通過 **`GATE 1`**（附帶 `build` 成功日誌與單元測試通過紀錄，始得提交審查）。
5. **Stage 5：獨立品保、資安審查與 UAT 驗收 (QA, Security & GATE 2/3)**
   - **負責**：`QA` 執行功能與 RWD 測試；`SECURITY` 執行資安掃描（嚴禁開發者自審）；UAT 環境部署與發布每次須呈報董事長人工核准後，始得供客戶測試。
   - **過關門檻**：通過 **`GATE 2`（獨立審查報告＋硬證據）** 與 **`GATE 3`（GM 商業終審）**。
6. **Stage 6：正式上線、交付與售後維運 (Go-Live, Closure & MRR)**
   - **負責**：`OPS` 準備部署清單、客戶操作手冊與 Rollback 計畫。
   - **過關門檻**：**UAT 與 Production 發布必須取得董事長正式核准**；正式環境（PROD）發布執行標準兩親 `--merge` 入 `release/prod`（依 `XK-DOC-0046` §2，須取得董事長當次人工核准），PROD 上線驗證成功後，再以 `doc/*` PR 更新 `main` 純文件發布索引；**禁止將程式分支 Merge 到 `main`**（精簡版 `LP`／`CORP`／`BRAND` 若需 CI/CD 發布須另經管理授權補建對應 `release` 分支）。上線後結算有效時薪（`XK-DOC-0031`）與「AI 專案實際毛利率（並行觀察指標）」，寫入 `xplore-kaleidoscope/20_memory/` 專案紀錄，並設定 9 個月後自動觸發續約與 SEO/功能追加銷售提醒。

---

## 三、 Stage 3+ 開發拆卡與 Codex 派工權責（`DEC-2026-1211-04`，2026-12-11 董事長裁示）

1. **`DEVELOPER` 主責**：所有 Stage 3 及以上程式開發之**多 PR 階段性拆卡**（依功能邊界與可獨立驗收為單位）、**交底包產出**（含 `XK-DOC-0048` 依專案類型適用之固定首層目錄（APP／SHOP 八項必備，LP／CORP／BRAND 可標 N/A；`.github/workflows/` 骨架階段選配）與 `XK-DOC-0056` 派工前置交底檢核）及 **Codex 開發任務直接發送**（透過 `gpt-relay` 的 `/codex` 流程），均由工程開發部 `DEVELOPER_AGENT` 執行。延續 `DEC-2026-1211-01`：嚴禁略過 `DEVELOPER_AGENT`。
2. **GROK GM 改為覆核角色**：總經理**不再代 `DEVELOPER` 轉派或發送 Codex 任務**，改為覆核拆卡、交底包與 Codex 交付，並維持 GATE 3 商業終審。
3. **Codex 使用紅線**：全公司僅 `DEVELOPER`／`DEVELOPER_AGENT` 獲准使用 Codex；其餘 6 位法典按需員工（`SALES`、`DESIGN`、`ARCHITECT`、`QA`、`SECURITY`、`OPS`）與傳產客戶獵頭專員一律禁用。Codex 交底包仍須明載 `XK-DOC-0046`（僅標準 Merge Commit `--merge`）、`XK-DOC-0023` 方案 B（零憑證、零個資、零華威／遠雄資料）與獨立 QA（GATE 2）門檻。
4. **技術落地備註**：現行背景按需代理不具獨立瀏覽器桌面，`DEVELOPER` 獨立透過 `gpt-relay` 送單之載體方案（升格獨立常駐 Bot 或改採 API／CLI 型開發載體）。董事長 2026-12-11 晚間拍板：`DEVELOPER` **先維持按需代理**（暫不另建獨立 Bot），併入 **2026-12-28 前**開發載體評估（依實測表現決定續訂 ChatGPT Pro／Codex 或全面轉 Grok Bot）時，一併決定是否升格獨立常駐 Bot 或改採 API／CLI。
5. **多 PR 階段性開發拆卡標準 SOP（[`DEC-2026-1211-05`](https://github.com/xk2022/xplore-kaleidoscope/blob/main/20_memory/01_COMPANY/decisions/2026-12-11-multi-pr-staged-sop.md)，2026-12-11 董事長核准）**：以功能／架構邊界（非固定行數）拆分為 9 張標準階段卡（PR #1 Repo 骨架（CI/CD 選配，不自動建）、PR #2 基礎資料模型與 DB Migration、PR #3 認證與權限骨架、PR #4 核心領域 API、PR #5 前端基礎框架與設計系統、PR #6 核心使用者流程前台、PR #7 管理後台與設定、PR #8 整合／E2E 測試與安全稽核、PR #9 部署與驗收文件（僅文件，不自動部署）），實際專案可依範圍增減但不得把整案壓成單一巨型 PR；每張 PR 遵守 `XK-DOC-0046` 標準 `--merge`（禁 Squash／Rebase）、`XK-DOC-0048` 頂層目錄（依專案類型適用表）與 `AGENTS.md`，並連動 `20_memory` 五點紀錄（任務卡 YAML、專案進度檔、QA 審查報告、每日日誌、結案／審批紀錄）。適用 Little Me 及後續全案；由 `DEVELOPER` 拆卡、產出交底包並依 `DEC-2026-1211-04` 派工，總經理覆核。決議全文：[`DEC-2026-1211-04`](https://github.com/xk2022/xplore-kaleidoscope/blob/main/20_memory/01_COMPANY/decisions/2026-12-11-developer-codex-direct-authority.md)
6. **9 卡 SOP 適用邊界（`XK-DEC-0009` R6，2026-12-11 董事長拍板）**：單一功能小修補可單 PR（仍須兩親 `--merge` 與獨立 QA）；`hotfix/*` 與 `doc/*` 走原路徑，不套用 9 卡；PR #1／#9 不自動建 CI 或部署（`.github/workflows/` 骨架階段選配，真正 CI 經授權後由 `ci/*` 加入，部署須當次人工核准）；`05_APPROVALS` 僅於階段驗收／核准點寫入，不必每卡寫入。
7. **正式決議兩邊並記**：本節裁示之正式版本以 `xplore-kaleidoscope/10_decisions/` 之 [`XK-DEC-0009`](https://github.com/xk2022/xplore-kaleidoscope/blob/main/10_decisions/2026-12-11-git-governance-fixes.md) 為準（PR 合併後生效），`20_memory` 之 `DEC-2026-1211-01～06` 為討論與執行紀錄。
