---
title: Company Brain V2.0 舊角色相容與權限遷移候選
kind: document
status: pending
version: "2.0-candidate"
candidate_id: CB-ARCH-001/MIGRATION
---

# 舊角色相容與權限遷移

此方案保留舊代碼、原工單、派工、審查與核准紀錄。新代碼是未生效制度候選，不是帳號別名或工具權限繼承。沒有批次改寫歷史工單、改Git歷史、移動客戶資料、建立Bot或操作憑證。

## 1. 固定依據與適用性

- 現行基線：`xk2022/company-brain-docs@3aaa89181347a59e90df83c40074af53b1327930` 的 `02_ORGANIZATION/ORG_AND_RACI.md`、`EMPLOYEE_SKILL_MATRIX.md`、`departments/*.md`、`prompts/*.md`、`03_SKILLS/*`、`00_CHARTER/*`。
- 歷史責任盤點：[STAFF_ROSTER.md@3fc0885e371145e187ec4a95bf5a12fd6bdf8b83](https://github.com/xk2022/company-brain-docs/blob/3fc0885e371145e187ec4a95bf5a12fd6bdf8b83/STAFF_ROSTER.md)（PR12之v1.0名冊，19個專業舊代碼及外援/載體）。只用於追溯職責，不復活其中已被後續正式決議取代的權限、資料例外、技術版本與合併規則。
- Codex現行特定授權：`xplore-kaleidoscope@d29780231e9a497edd69f0d1bc73e33a69ed84bc` 的 `20_memory/01_COMPANY/decisions/2026-12-11-developer-codex-direct-authority.md`、`2026-12-11-multi-pr-staged-sop.md`，及 `10_decisions/2026-12-11-git-governance-fixes.md`、`06_engineering/development-workflow.md`。
- 來源狀態與未生效候選按 [來源登錄](../00_CHARTER/V2_SOURCE_REGISTER.md)；PR105長期覆核載體候選、PR104限案例外均不能替本案授權。共用規則按 [V2共用契約](../00_CHARTER/V2_COMMON_CONTRACT.md)。

## 2. 現行七大角色與獵頭的責任分解

同一舊角色可有多項責任，但每項新成果只有唯一主責；跨域工作包必須拆子任務，不設「兩人共同主責」。此處為制度映射，未生效前原owner/授權仍有效。

| 舊代碼／來源 | 原責任項 | V2 唯一成果主責 | 保留的關卡／協作邊界 |
| :-- | :-- | :-- | :-- |
| GROK GM／公司總經理 | 入口、去重、立案、派工、資源、經營與終審 | GM | 不代專業實作或獨立PASS；董事長保留核准 |
| SALES／SALES_AGENT | 潛客公開調研、官網公開觀察 | HEADHUNTER | 不外寄、不入庫名單；SALES接商務 |
| SALES／SALES_AGENT | 客戶訪談、6+3、商務條件 | SALES | 不承諾金額或時程 |
| SALES／SALES_AGENT | PRD、範圍與凍結前資料整合 | PRODUCT_MANAGER | ARCHITECT可行性、GM凍結；CR不省略 |
| SALES_AGENT行銷任務／MARKETING部門 | 品牌、SEO、內容與案例策略 | MARKETING | DESIGNER視覺；客戶揭露與外發核准保留 |
| DESIGN／DESIGN_AGENT／DESIGNER_AGENT | 提案、UX/視覺、設計系統/線框 | DESIGNER | Stage2與Stage3必做檔保留，非產品範圍權 |
| ARCHITECT／ARCHITECT_AGENT | 技術可行性、架構、API/DB及模組契約 | ARCHITECT | Stage3三圖/安檢保留；不代拆卡或Codex |
| DEVELOPER／DEVELOPER_AGENT | 共用模組工程、對應技術拆卡/交底/GATE1 | PLATFORM_ENGINEER | 僅責任候選；工具權限不自動遷移 |
| DEVELOPER／DEVELOPER_AGENT | 產品前後端、客戶功能、整合/拆卡/交底/GATE1 | PRODUCT_ENGINEER | 僅責任候選；QA/SECURITY仍獨立 |
| QA／QA_AGENT | 獨立功能/RWD/E2E、PR範圍/證據、相容性驗收 | QA | 不能審自己、不能修被審程式；禁Codex |
| SECURITY／SECURITY_AGENT | 架構安檢、安全/資料/權限審查、阻擋 | SECURITY | 不能自解風險例外、不能審自己設計；禁Codex |
| OPS／OPS_AGENT | 專案排程、依賴、風險、交付協調 | PROJECT_MANAGER | 不代正式派工或技術拆卡 |
| OPS／OPS_AGENT | 報價計算、成本、毛利、請款與結算 | FINANCE | 不簽合約、不付款；未知成本不捏造 |
| OPS／OPS_AGENT | 合約、核准、驗收紀錄與缺件行政 | ADMIN | 律師/董事長/客戶簽認保留，簽名本體不入Git |
| OPS／OPS_AGENT | 環境、連線三檔、發布準備、備份/復原 | DEVOPS | 不部署/自動回滾/恢復CI/CD；當次核准保留 |
| OPS／OPS_AGENT | 客戶UAT、訓練、手冊、保固報修與續約需求 | CUSTOMER_SUCCESS | 不替客戶驗收；正式商務轉SALES/FINANCE/ADMIN |
| GM制度改善／原分散維護 | 角色/Skill/知識/工具清冊與經手完整性治理 | AI_GOVERNANCE | GM協調、QA/SECURITY覆核、董事長制度核准 |
| 傳產客戶獵頭專員（既有Bot稱呼） | 合法公開商機與官網調研 | HEADHUNTER | 僅角色映射；原Bot保留，不新增/改設定/擴權 |

## 3. 歷史19個代碼逐項相容

| 歷史代碼 | 原責任／V2承接主責 | 不可遺失或誤移的責任 |
| :-- | :-- | :-- |
| SA-LEAD | 名單/評分→HEADHUNTER；開發信/LINE接觸草稿→SALES | 合法公開來源、日期、停止利用要求、名單不入Git、未核准不發送 |
| SA-AUDIT | 公開官網健檢→HEADHUNTER | 只觀察公開頁面；缺資料標未觀察；不做未授權掃描/壓測 |
| MK-SEO | 關鍵字/Meta/JSON-LD/主題規格→MARKETING | 規格交DESIGNER/PRODUCT_ENGINEER實作，不能自行改碼或承諾排名 |
| MK-LINE | 訊息/品牌轉換策略→MARKETING；客戶商務腳本→SALES | 產品流程需求由PRODUCT_MANAGER納PRD；PRODUCT_ENGINEER實作；不群發、不申請付費或存Secret |
| UX-IA | 需求範圍→PRODUCT_MANAGER；Sitemap/轉換路徑/低保真線框→DESIGNER | 客戶事實由SALES確認；不能臆造或跳凍結。每個產物分子任務單主責 |
| UX-VIS | 色彩/字體/RWD/首頁概念提示詞→DESIGNER | 品牌依據、素材授權、提案核准保留；不因生圖取得工程權 |
| IT-FE | 產品前端/RWD/SEO實作→PRODUCT_ENGINEER；共用UI能力→PLATFORM_ENGINEER | 元件歸屬先ARCHITECT判；測試/預覽/效能證據、獨立審查保留 |
| IT-BE | 產品領域/API/整合→PRODUCT_ENGINEER；通用底座→PLATFORM_ENGINEER | Schema契約ARCHITECT；Migration/自測/授權範圍/外援門檻保留；不碰PROD |
| IT-QA | 整合/回歸/UAT腳本技術基準、合成資料隔離與證據→QA | 不把未執行標通過；客戶測試協調另CUSTOMER_SUCCESS，不混同正式客戶簽認 |
| IT-SEC | SQLi/XSS/限流/機密/Schema安全檢核→SECURITY | Migration安全意見不等於PROD操作權；不做未授權滲透/回顯秘密 |
| IT-OPS | 網域/SSL/巡檢/技術維護→DEVOPS；報修受理/保固服務→CUSTOMER_SUCCESS | 新scope需GM派工；技術修碼由工程owner；不丟失到期提醒、維護月報 |
| IT-HOST | 環境/免費方案/超額行為/回滾停用方案→DEVOPS；費用會計結算→FINANCE | 技術逐日用量DEVOPS供原始證據；FINANCE算成本；零新增支出、部署核准保留 |
| IT-REVIEW | PR範圍/diff/測試證據獨立檢核→QA；敏感資料/安全→SECURITY | 兩類判定分列，不能以行為測試取代diff覆核，也不能作者自審；GM不代PASS |
| OPS-PM | 里程碑/進度/風險/待辦→PROJECT_MANAGER | 原作者負責經手紀錄，PROJECT_MANAGER只追缺件；歷史不刪 |
| OPS-QUOTE | 估算來源/報價/變更計算→FINANCE | 合約變更狀態ADMIN，需求變更PRODUCT_MANAGER；金額/外寄須董事長 |
| OPS-LEGAL | 合約條款/頁尾隱私條款完整性檢核→ADMIN；資料/權限合規風險→SECURITY | 不宣稱法律意見、不代律師定稿；產品工程依核准條款實作 |
| OPS-FIN | 記帳/請款/發票草稿、Token/工時/月費/毛利→FINANCE | 付款/發票/新增支出及稅務會計人類核准保留；銀行/統編不入庫 |
| OPS-CONTRACT | 合約/驗收/變更狀態與缺件/簽認索引→ADMIN | 客戶UAT執行協調CUSTOMER_SUCCESS；不代客戶簽認、不把簽名檔入Git |
| OPS-AUDIT | PR/結案經手完整性、費用工時回填稽核/月度摘要→AI_GOVERNANCE | ADMIN保管核准索引；FINANCE作成本結論；稽核者不替作者補寫，與進度追蹤分離 |

歷史外援 `EXT-CLAUDE` 與載體 `A1/A2/A3/A4/A5` 不是新增AI角色：只記錄當時實際執行載體，未來仍按有效外援授權及經手紀錄處理。A5生圖是工具，不計角色。ARCHITECTURE、ENGINEERING、OPERATIONS、QA_SECURITY等舊部門名稱只是檔案/職能標籤，不另創主管；QA_SECURITY不得合併兩個獨立判定。未在此表的真實舊碼保持原值，GM核對來源後補映射，不猜測、不刪紀錄。

## 4. 存量任務與新任務切換

1. 本候選未生效：所有存量工單保留原owner、reviewer、核准、SHA與工具範圍。只可在治理映射中顯示「建議承接」，不能假裝已改派。
2. 制度生效後的新工單：GM按成果責任選新角色並核對其實際授權。缺工具遷移時維持BLOCKED/APPROVAL_PENDING，或另派具現行授權且範圍相符的舊DEVELOPER，不把他記成兩新角色的代理權繼承。
3. 存量需要續作：由GM逐案建立關聯/改派決策包（原task_id、legacy_owner、擬new_owner、成果/資料/工具範圍、未完成事項、既有承諾與阻擋、reviewer、核准）；只新增可追溯事件，不改原歷史欄位或批改所有工單。新核准也不能追認先前未授權操作。
4. 跨角色舊任務：依第二、三節拆成單主責子成果；原任務留總索引。PRD凍結、合約、QA/SECURITY判定、客戶UAT及發布核准逐項保留；不可因換角色減掉Stage必做檔。
5. 舊案如含家庭/扶青/本業來源，只保留既有合法公司任務之歷史關聯；新需求仍須跨系統資料檢核與GM立案，不因曾有專案同名而讓公司接管私人職責。Little Me、FoodFlow、物流等原專案的合約、IP、UAT/PROD、安全/發布hold各自續存，不被本組織遷移解除。

## 5. 兩工程角色的正式權限遷移提案

以下為可逐條核准的完整候選方案，狀態 **PENDING／未授予／未執行**。董事長的17角色設計核准並非本節Codex授權核准；現行唯一使用者仍為 `DEVELOPER/DEVELOPER_AGENT`，不自動複製、合併或擴張。

| 授權要素 | PLATFORM_ENGINEER 擬授範圍 | PRODUCT_ENGINEER 擬授範圍 |
| :-- | :-- | :-- |
| 目的 | 共用技術模組工作包的技術拆卡、交底、實作與GATE1 | 產品/客戶工作包的技術拆卡、交底、整合/實作與GATE1 |
| 工具能力候選 | 既有核准載體中使用`gpt-relay`發送Codex；本地隔離Shell/Git/測試 | 同左能力，獨立任務作用域；不共享對方任務上下文 |
| Repo/ref允許清單 | 明確被董事長列名的公司共用repo及該task工作分支；本案不包含任何三庫寫入 | 明確被董事長列名的各案repo及該task工作分支；預設排除BASE/UPMS/ADM |
| 允許動作 | 讀核准技術規格、建立本scope工作分支候選、提交/保存PR及GATE1；送單只限GM既定工作包 | 同左，限產品業務與整合；共用需求只提回饋，不跨庫實作 |
| 拆卡/交底 | ARCHITECT架構、DESIGNER規格、SECURITY架構安檢及GM派工齊備後對真repo技術拆卡；按現行多PR SOP/XK-DOC-0056 | 同左；PROJECT_MANAGER管理排程依賴，不代技術拆卡；GM監督不代送Codex |
| 永久排除 | 獨立QA/SECURITY審查、自己PASS、直接推dev/main、正式合併、UAT/PROD發布、帳號/憑證變更、CI/CD恢復、付費、Git歷史重寫 | 同左；另排除自行修改共用repo、跨產品讀寫或將客戶邏輯回灌共用 |
| 單次送單記錄 | task_id、legacy/new_role、實際代理識別、授權紀錄、repo/ref、base/head SHA、檔案白名單、資料分類、目標/排除、驗收、預算、reviewer及時間 | 相同欄位；不可借另一角色核准或共用帳號省略角色識別 |
| 資料隔離 | 技術最小必要、無憑證/名單/禁放個資/客戶業務本體；無被禁止的外部AI資料 | 相同；合約/報價/毛利不進產品程式repo或Codex交底包 |
| 生效界線 | 董事長核准此精確版本並指定角色、工具、repo/ref範圍、生效日與到期/撤回條件；AI_GOVERNANCE登錄、ADMIN留核准索引，GM派工才啟用 | 各自核准，不能用PLATFORM_ENGINEER批准代替；沒有期限或scope不啟用 |
| 先決驗證 | QA/SECURITY以現行合規載體驗證角色隔離、越界拒絕、送單審計與兩方工程成果相互不越權；未驗即NOT_VERIFIED | 同左；需測試產品工作包無共用寫權且舊DEVELOPER授權不被複製 |
| 撤回/停止 | 到期、撤回、安全阻擋、越界/資料疑義或無適用核准即停止送單；保留證據、GM升級，帳號撤權由獲權者另案操作 | 同左；失敗不得切換角色名、借舊DEVELOPER或改工具繞過 |

遷移可被拆成兩張明確授權紀錄；任一未核准者繼續無Codex。遷移生效後仍保留舊 `DEVELOPER` 授權紀錄及既有任務關聯，是否停止新派舊碼須董事長明示，不可默認撤銷舊授權。本節不新增常駐Bot、API/CLI載體、訂閱、平台scope或憑證；若未來必要，另案候選及核准。

## 6. 責任完整性結論與待驗

現行七大角色/獵頭/分散治理責任已逐項分解；歷史19代碼及EXT-CLAUDE、A1–A5均有去向。每個具體成果只有一個新主責，分拆的舊職責以工作包/子成果界定，沒有把排程交給工程師或把QA合併進開發。原模板、合約義務、資料/工具禁令、品質Gate、安全hold與歷史SHA均續存。

文件盤點可驗映射完整性；未查閱全部歷史工單或Runtime，不宣稱存量任務已遷移或技術隔離已通過。待驗包括：逐案owner清冊、舊碼查詢可追溯、新工單角色白名單、兩工程角色越界拒絕、Codex送單主體/授權/期限稽核、QA/SECURITY獨立與非Codex載體、原合約/發布hold繼承。全數適用核准與實測完成前，不宣告權限遷移生效。
