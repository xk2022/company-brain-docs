# 總經理派工路由與 Stage 0–7 對齊候選

> **CB-ARCH-001｜V2.0 文件候選，尚未正式生效。** 既有文件編號 `XK-EXEC-004` 保留追溯；本次不改正式 Bot、不實際派工、不寫其他庫、不部署。17 角色之職能編制方向已核准；文件生效、權限遷移及 Runtime 驗證分別管理。

共用權限、資料及授權邊界以 [V2 共用契約](../00_CHARTER/V2_COMMON_CONTRACT.md)、[董事長核准制度](../00_CHARTER/AUTHORITY_AND_APPROVAL.md)與 `xplore-kaleidoscope` 有效 confirmed 規範為準。任務分級 T0–T4 與有限並行 ≤3 沿用 [經營手冊](GM_OPERATING_MANUAL.md)；狀態流轉只依 [共用生命週期](../05_DELIVERY_AND_QUALITY/PROJECT_AND_TASK_FLOW.md)。本頁配置 owner，不授予工具、帳號、資料或發布權。

## 1. GM 派工羅盤

```mermaid
flowchart TD
    D[董事長直接交辦] --> I[GM 收件、校驗、去重與立案]
    A[Alfred / APEX / 企業窗口必要轉譯與資料檢核] --> B[公司正式收件匣]
    B --> I
    I --> S0[Stage 0 專案夾與立項評估]
    S0 --> S1[Stage 1 SALES需求訪談 / PRODUCT_MANAGER PRD]
    S1 --> T[ARCHITECT 可行性簽核 / GM 凍結]
    T --> S2[Stage 2 DESIGNER提案 / FINANCE報價 / ADMIN合約]
    S2 --> H[GM彙整簽核單 / 董事長核准]
    H --> S3[Stage 3 Repo name確認 / 架構與設計落檔 / SECURITY安檢]
    S3 --> S4[Stage 4 授權工程角色拆卡實作 / GATE 1]
    S4 --> Q[獨立 QA 與 SECURITY GATE 2]
    Q -->|FAIL| R[退件修復 / 達2次熔斷]
    R --> S4
    Q -->|PASS| S5[Stage 5 環境證據 / 全量驗收 / 客戶UAT / GM GATE 3]
    S5 --> P[董事長當次PROD發布核准]
    P --> S6[Stage 6 授權發布與交付結案]
    S6 --> S7[Stage 7 營運與持續改善候選]
```

UAT 部署／發布亦須董事長當次核准，不能等到 PROD 才核准。圖中的環節不表示自動執行或跳過下列子步驟。

## 2. 17 角色受控路由

| 場景 | 唯一主責 | 上下游與交付 | 審查／核准邊界 |
|---|---|---|---|
| 正式收件、去重、立案、資源與公司優先序 | GM | [入口規範](TASK_INTAKE_GATE.md)；任務及專案索引、正式派工單 | 制度／支出／對外承諾仍呈董事長；不得代專業審查 PASS |
| 商機調研、來源可靠度與官網初檢 | HEADHUNTER | 脫敏商機摘要 → GM → SALES | 名單本體不上 Git；不得自動聯絡或承諾 |
| 商務需求訪談、6+3 彙整、客戶確認 | SALES | 需求及訪談證據 → GM／PRODUCT_MANAGER | 不獨占 PRD、不核定金額交期；外寄先核准 |
| 品牌、SEO 與 Showcase 策略 | MARKETING | 策略、授權檢核 → SALES／DESIGNER | 使用客戶名稱或截圖須客戶同意及董事長核准 |
| PRD、產品範圍、Backlog、Roadmap | PRODUCT_MANAGER | 需求追溯、範圍、驗收條件 → ARCHITECT／DESIGNER／PROJECT_MANAGER | ARCHITECT 技術可行性簽核、GM 凍結；範圍變更走 CR |
| UX、視覺提案、設計系統與線框 | DESIGNER | Stage 2 提案、Stage 3 規格 → 工程／QA | 不核定技術契約、不自行改凍結範圍 |
| 排程、依賴、風險與交付協調 | PROJECT_MANAGER | WBS、關鍵路徑、風險表 → GM及各 owner | 不代工程技術拆卡或發送 Codex；不另派正式工單 |
| 客戶 UAT、教育訓練與售後 | CUSTOMER_SUCCESS | UAT 案例、操作手冊、服務工單 → QA／GM／SALES | 不代客戶簽認、不代工程 PASS、不自行部署 |
| 技術選型、架構、模組邊界及契約 | ARCHITECT | ER／業務狀態圖／API時序圖及契約 → SECURITY／工程 | 不代工程實作拆卡或發送 Codex |
| 共用平台與模組實作 | PLATFORM_ENGINEER | 相容性設計、共用實作、遷移說明 → QA／PRODUCT_ENGINEER | 工具權限遷移待核准；不得吸收客戶專屬邏輯 |
| 產品功能與客戶專案實作 | PRODUCT_ENGINEER | 產品 PR、自測、整合回饋 → QA／SECURITY／PLATFORM_ENGINEER | 工具權限遷移待核准；不得直接改共用庫 |
| 基建、CI/CD、備份、復原與發布準備 | DEVOPS | 環境證據、備份／復原與回滾計畫 → QA／SECURITY／GM | 部署、復原、CI/CD 及帳號變更各依有效授權，本案不執行 |
| 報價計算、成本毛利與請款 | FINANCE | 報價草稿、里程碑與成本證據 → ADMIN／GM | 金額／折讓／付款／發票均不得自行批准 |
| 合約、行政與核准紀錄 | ADMIN | 合約草稿、附件及核准稽核索引 → GM | 不代董事長用印簽署；不代律師或會計師作專業判斷 |
| AI 角色、Skill、知識與工具治理 | AI_GOVERNANCE | 規則衝突、Skill版本與權限提案 → GM／QA／SECURITY | 不自行開工具、改 Bot 或擴張其他角色權限 |
| 獨立品質驗收 | QA | 規格逐條覆核、反向案例、缺陷與品質結論 → owner／GM | 唯讀審查，獨立退件；不得改工程或用 Codex |
| 獨立安全、隱私與合規審查 | SECURITY | 安全風險、資料／權限結論與阻擋 → owner／GM／董事長 | 不自行解除重大阻擋、撤憑證或改歷史；不得用 Codex |

具體 Skill 只由 [技能映射](../02_ORGANIZATION/EMPLOYEE_SKILL_MATRIX.md)選 1–2 個；現有切片含舊角色名只作技能內容參考，不能推導舊角色工具權。無有效能力切片時，AI_GOVERNANCE 提交治理補充、GM 決定受控文件任務，不以缺切片為理由跨權執行。

## 3. Stage 0–6 必交項目與新主責

### Stage 0：GM 立案與前置評估

沿用 `XK-DEC-0010`：GM 必須先成立專屬專案資料夾，並套用 `xplore-kaleidoscope/11_templates/project-initiation-assessment.md` 建立《新案件立項評估檔》。檔案含專案識別、6+3 需求摘要、範圍初判、成本時程初估、分級派工、資安及治理紅線、待裁示事項。兩項均為必做；缺一不得進入 Stage 1。任務／專案編號均須掃描既有資料後編列，不能憑記憶或由私人窗口代編。

董事長直達與窗口轉交同一目標只立一案。商機調研可在正式開發立案前形成脫敏評估材料；外部線索不得自動視為董事長已核准開發。

### Stage 1：商機、訪談與 PRD 凍結

HEADHUNTER 提交可驗來源與不含名單本體的商機摘要；SALES 主責官網健檢、6+3 客戶商務訪談與確認記錄；PRODUCT_MANAGER 依證據主責 PRD，明列 In-Scope、Out-of-Scope、需求ID、流程、驗收條件及版本。MARKETING 提供品牌／SEO需求，DESIGNER 與 ARCHITECT 協作。

**原門檻保留**：ARCHITECT 於 PRD 第五節「規格凍結簽核」填 `PASS` 或 `待補充`；未簽或待補充不得凍結。GM 凍結指定版本與證據後才進 Stage 2。SALES 不再同時主責 PRD，但既有訪談與健檢責任不遺失。

### Stage 2：提案、報價與合約

必做且保留三份附件：DESIGNER 的《Stage 2 視覺提案簡報》（六大章節＋首頁視覺概念圖）、FINANCE 的《報價單草稿》、ADMIN 的《委託開發合約草稿》。分別沿用 `11_templates/stage2-design-mandatory-proposal-deck-template.md`、`proposal-and-quotation.md` 與 `stage2-ops-mandatory-contract-template.md`。PROJECT_MANAGER 依架構／工程估算整合 WBS 與排程；不得把排程估算當已拆妥技術卡。

現行財務基準仍是 `XK-DOC-0031` 有效時薪與 **50/40/10**；報價有效期及合約五大紅線依既有商務規範。毛利率 ≥75%、AI成本3%／5%、新公式與4-4-2僅並行觀察，待實測及正式確認，不得藉本候選轉正或硬熔斷。

GM **必須製作** `07_TEMPLATES/APPROVAL_REQUEST.md`，彙整三附件與風險，存正式核准索引；不得刪掉原附件。維持 `APPROVAL_PENDING`，董事長未核准前不得對外寄送報價合約或進 Stage 3。詳見 [商務交接](../04_BUSINESS/V2_COMMERCIAL_HANDOFF.md)。

### Stage 3：開倉門檻、架構與設計交底

1. GM 先依 `XK-DOC-0049` 八步驟向董事長確認 repo name（沿用既有倉亦須確認），未確認不得建倉。
2. 開倉後，技術規格（PRD、架構、API、DB、UI/UX）移入專案倉 `docs/`，總部僅留索引、不雙頭維護；報價、毛利、合約與審批單留總部庫，不能進開發倉。
3. ARCHITECT **必交**《系統架構與資料庫設計規格書》，含 ER Model、業務狀態圖、前後端 API 時序圖三張 Mermaid 藍圖，以及完整 API／DB 契約；沿用 `11_templates/stage3-architect-mandatory-architecture-template.md`。
4. DESIGNER **必交**《UI/UX 設計系統與頁面線框規格書》，含色彩、字體、元件狀態及 **375／768／1440px** 規格；沿用 `11_templates/stage3-design-mandatory-uiux-template.md`。架構與設計各有唯一版本，API狀態／互動狀態／權限及錯誤呈現交叉核對。
5. SECURITY **必交**《Stage 3 架構資安稽核報告》，沿用 `11_templates/stage3-security-mandatory-arch-audit-template.md`。未通過不得交工程拆卡。
6. 規格均已落真實 repo、SECURITY 安檢及 GM 需求對齊審查完成後，才由具有效授權之工程角色依真實 repo 技術拆卡。PROJECT_MANAGER 維護依賴與里程碑；ARCHITECT 不代拆卡，GM 不代送 Codex。

專案類型分支集與 `XK-DOC-0048` 目錄適用表必載入交底；不在本頁複製或另訂工程標準。

### Stage 4：實作與 GATE 1

PLATFORM_ENGINEER 候選責任限共用平台／模組；PRODUCT_ENGINEER 候選責任限產品／客戶專案。兩者依架構契約拆技術卡、自測、記錄交底與依賴，不因角色已定義就取得 Codex；正式權限遷移前，**既有 DEVELOPER／DEVELOPER_AGENT 專屬送單權保持原狀**，不得把一個授權複製給兩角色。各卡須經 GM 正式派工及唯一 owner 鎖定。

依 `DEC-2026-1211-05` 保留九卡參考序列：Repo骨架、資料模型／Migration、認證權限、核心API、前端基礎／設計系統、核心前台流程、管理後台、整合E2E／安檢、部署驗收文件。按功能／架構邊界調整，單一小修可單PR，`doc/*`／`hotfix/*` 沿原規範；第1與9卡不自動建CI或部署。

各卡依正式工程標準從受控分支產出 PR，必先完成 GATE 1：完整 lint／build／單元及適用整合測試原始輸出、自測結果與 Hash，無證據不得進 REVIEW。每張 PR 維持獨立 QA／SECURITY 與標準固定首行評論；Head SHA 改變即重審。既有任務卡、進度、審查、日誌及階段驗收／核准五點連動依 [共用契約§8.1](../00_CHARTER/V2_COMMON_CONTRACT.md) 保留必要原紀錄及索引；已適用DOC0077者以原repo／原主Issue及四里程碑薄索引承接，GM只對必要核心摘要單一寫回，`05_APPROVALS` 不因每卡而濫建，不重抄五份成果。

### Stage 5：整合凍結、獨立驗收與客戶 UAT

**第一步：環境與整合凍結。** DEVOPS 承接原 OPS 技術環境責任；PROJECT_MANAGER 協調完成時間，ADMIN 核對歸檔索引，不接管憑證。DEVOPS 依 `11_templates/stage5-step1-freeze-and-uat-env-template.md` 必交三份：①連線核對紀錄（DB／前後端／第三方結果及 `Asia/Taipei` ISO 8601時間）；②受控 Drive 存取連結核對（只記權限驗證與索引，無憑證本體）；③部署註冊表（環境、分支／建置識別、託管位置，無帳密）。缺一不得進第二步。環境準備不授權部署；任何 UAT／Staging 部署發布須先取得董事長**當次人工核准**，並符合既有 Gate 與發布阻擋。

**第二步：獨立全量品質與資安總檢。** QA 與 SECURITY 各自獨立簽署；GM 只提供凍結規格、實際產出、測試日誌，不傳開發者辯解。保留 **QA兩份必交產出**：① PR固定首行 `Reviewer: QA｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`；②專案 `docs/evidence/` 完整測試報告。SECURITY 亦須對應固定首行 `Reviewer: SECURITY｜<Head SHA>｜PASS/FAIL｜GATE2 隔離` 與獨立安檢報告。報告含 E2E 全流程、**375／768／1440px** 與頁尾核對、至少 **3項反向邊界案例**、Build Log Hash、截圖路徑、OWASP與權限／資料掃描。無證據或缺任一產出不得 PASS；未取得 QA及SECURITY **雙PASS** 不得進第三步。獨立審查者唯讀，不直接改開發者程式碼。

**第三步：客戶 UAT、訓練與交接。** CUSTOMER_SUCCESS 主責客戶案例、訓練、問題回收與書面確認；PRODUCT_MANAGER 判別缺陷／新需求，工程修復，QA／SECURITY 對變更重審。ADMIN 負責核准及簽認歸檔索引，簽名／用印的 `RELEASE_READY` 驗收檔只存 `system.xk2022` 受控 Drive，Git `docs/` 只留索引。簽認不能由 CS、GM 或 AI 代客戶完成；逾期效果只能依已核准合約，不能自創默示通過。

GM GATE 3 檢查商業需求、合約、交付與前述證據，不取代獨立雙PASS。UAT客戶簽認不等於工程驗收或PROD發布授權。任一重大安全／品質阻擋未解除即停止推進。

### Stage 6：當次發布、交付與結案

DEVOPS 備妥發布清單、備份／復原與 Rollback 計畫及結果驗證方法；GM 彙整品質、安全、UAT及合約證據呈董事長當次 PROD 發布核准。僅在有效授權與全部既有門檻滿足後，由被授權執行者依 `XK-DOC-0046` 作業：標準兩親 `--merge` 入 `release/prod`；PROD成功後走 `doc/*` PR 更新 `main` 純文件索引；**禁止程式分支 merge 到main**。精簡版專案若需CI/CD及release分支須另經授權，不自動補建。

CUSTOMER_SUCCESS 交操作手冊及訓練；ADMIN 保管交付／合約核准索引；FINANCE 結算有效時薪、實際成本、請款及毛利觀察數據；PROJECT_MANAGER 核對交付與未解事項；GM 全部證據齊備後依生命週期結案。保固依合約（通常3個月），既有「到期前30天月費維運合約銜接」及「上線9個月年度健康檢查與續約」義務保留，不能以Stage7取代。

## 4. Stage 7：營運與持續改善候選

Stage 7 是營運週期分類，**不新增第13個任務狀態**、不回頭改寫已結案歷史。售後、事件、更新或改善先由GM去重，優先更新原案既有適用工單；只有獨立新成果或須受控拆分時才建立關聯子任務，不因一次查詢／草稿／狀態更新重開同一任務。明列合約依據、資料與權限；新範圍走CR，不默認免費。

- CUSTOMER_SUCCESS 受理服務問題、訓練回饋、服務時限與保固／付費分類；依約回報，不承諾24/7。
- DEVOPS 提交環境健康、備份／復原驗證與發布準備證據；無當次操作權時僅提案，不自行復原、改CI/CD或輪替憑證。
- FINANCE 核對請款與實際成本；ADMIN 核對到期及合約索引；SALES 協助核准後續約；MARKETING 只在客戶同意及董事長核准後做Showcase。
- PRODUCT_MANAGER 整理產品回饋與Backlog；ARCHITECT 審共用化契約；PLATFORM_ENGINEER 及PRODUCT_ENGINEER依各自範圍提改進卡；QA／SECURITY維持獨立再驗及阻擋權。
- AI_GOVERNANCE 整理Skill、知識與工具權限落差；GM 彙整每次1–3條可追溯經驗，經B級PR提制度改善，不把經驗直接當正式規則。

觸發點沿既有保固、到期前30天、9個月節點與事件回顧；本次只定義責任及證據，沒有新增排程、支出、Bot或服務。
