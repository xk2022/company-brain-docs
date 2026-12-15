---
title: Company Brain V2.0 舊角色相容與權限遷移候選
kind: document
status: pending
version: "3.0-management-candidate"
basis_commit: 25d8c063354ef67e2aebc39171a861d0ab3e39fa
management_direction: CB-ARCH-003/D01-B-design-approved
authority_transfer: NOT_APPROVED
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

## 5. 兩工程角色的 Codex 權限遷移設計（CB-ARCH-003／D01-B）

**管理方向 `MANAGEMENT_DIRECTION_APPROVED`；遷移設計完成為本機候選，實際權限移轉 `NOT_APPROVED／NOT_EXECUTED`。** 董事長於 CB-ARCH-003 §03／§05 核准 D01-B 的分階段設計，不是對正式 PR Head、Bot／帳號／工具權或新操作 scope 的核准。原始25d8c063之方案保留於Git歷史；本節只補設計及補證，現行具權主體仍為 `DEVELOPER／DEVELOPER_AGENT`，GM只覆核、不代送。

### 5.1 權威、原有效 scope 與未知證據

Codex特定授權依固定正式來源 `DEC-2026-1211-04`（本輪xplore `064c8fd1ff3f28d3da7421dac6d7d4ae57ec8227`、Blob `90464dacb689bd0074f1b545832d8c6403ef848f`；與25d8c063所用d297802來源逐Blob相同，按未變來源重用）及已轉正之DEC0009／適用DOC0046；最新PR105雖已合併，適用AGENTS／DOC0046新候選仍列pending／effective_when，不能由merge推定正式Codex覆核角色解禁；精確效力及本輪增量以[共用治理對齊](../05_DELIVERY_AND_QUALITY/CB002_SHARED_GOVERNANCE_ALIGNMENT.md)及其來源登錄為準。該決議原案追溯為XS-57，只用於舊授權來源，不借作本輪治理任務號。該決議可證工程角色專屬 `/codex` 送單、拆卡及交底責任，**不能單獨證明任何真實Bot ID、帳號ACL、repo/ref白名單、席次／並行／API額度、期限或Runtime隔離已具備**。

令 `t0` 為將來**實際移轉前**，由原授權／配置原件與有權核准共同固定之baseline快照時點；不是本設計自行選一個歷史最大額。`S0(t)` 指該原授權在時點t仍可合法移轉的**上限baseline**，起自已證的 `S0(t0)`，每項含 `grant_ref／lineage、role/carrier、account_domain、tool_action、repo/ref、data_domain、environment、resource_limit、effective/expiry/revocation、holds`。正常按已核准切點把原配置扣轉至新角色，不把這個比較上限改成扣轉後DEVELOPER帳上的餘額；實際舊角色分量另記 `G_legacy(t)`／`legacy_allocated`。但原授權的到期、真正撤回、縮權或新hold仍須同步限制／停止整個lineage的相關舊新分量，不能把安全撤回假稱正常移轉以保留權限。原基準原件、可移轉身份映射或當時有效條件未知即NOT_VERIFIED，不配置／不啟用新資格。

規範中的「全公司專案」不是平台ACL萬用字元。不能證明的分量不得解讀為不限額、全部repo或無到期；原資格只在原已證有效範圍續作。集合比較逐維涵蓋工具動作、資產／ref、資料、環境、有效時間、限制及同一grant資源識別；原／新role標籤只按將來明示核准的移轉映射對照，不把帳號、載體或限制任意消去。沒有實際核准的身份映射時，新角色仍無grant。容量式的 `original_effective_limit` 同樣是此可證且仍有效之原上限，不是切點後legacy剩餘配置；原額度本身變小或失效時，舊新合計必須一併服從。

### 5.2 十二維遷移對照

| 維度 | DEVELOPER 原有效依據／缺證 | PLATFORM_ENGINEER 設計範圍 | PRODUCT_ENGINEER 設計範圍 | 生效前證據／硬限制 |
| :-- | :-- | :-- | :-- | :-- |
| 01 原／新角色 | 原 `DEVELOPER／DEVELOPER_AGENT` 依DEC-2026-1211-04專屬；實際grant ID未取得 | 僅共用技術資產工作包之拆卡／交底／實作與GATE1責任 | 僅產品／客戶功能與整合工作包之拆卡／交底／實作與GATE1責任 | 責任分類不移轉工具權；每次單一執行owner |
| 02 原有效工具授權 | 可證特定 `/codex` 經 `gpt-relay`；現有實際工具／版本配置 `NOT_VERIFIED` | 未來僅取S0內、明確核准之相同動作子集 | 未來僅取S0內、明確核准之相同動作子集 | 兩新角色目前均無本候選產生之Codex grant；不授新API／CLI／Shell能力 |
| 03 Bot／Agent載體 | 正式來源為按需DEVELOPER，真實載體ID／account binding `NOT_VERIFIED` | 只可指定經核對的既有載體；未指定不啟用 | 各自核對既有載體，不借平台工程資格 | 不新增Bot、不改role assignment；共用載體不合併權限 |
| 04 Repository／ref | 原實際白名單與ref `NOT_VERIFIED`；不可由公司專案概稱推導寫權 | 僅逐名列核准且屬S0之共用repo／工作ref；BASE／UPMS／ADM未因此開放 | 僅逐名列核准且屬S0之產品repo／工作ref；排除BASE／UPMS／ADM寫入 | 核准包必含repo/ref與檔案／工作包邊界；本輪不改任何共用程式 |
| 05 工具動作 | 正式責任可證技術拆卡、產出交底、直接送Codex；其他動作依既有適用授權核對 | 只列已證S0內必要開發動作；不把架構責任當實作權 | 只列已證S0內必要產品開發／整合動作 | 直接推dev/main、Merge、UAT/PROD、CI/CD恢復、DB正式異動、帳號／憑證、付款／採購均不隨遷移授予 |
| 06 資料域 | 正式方案B與公司資料紅線有效；原可讀域實際配置 `NOT_VERIFIED` | 共用最小技術資料；禁止任意納入客戶業務本體 | 被核准產品／客戶任務之最小技術資料；商務／合約資料留原域 | 不帶憑證、個資名單、禁出本業或未獲准外部AI資料；產品資料不回灌平台 |
| 07 執行環境 | 真實host、工具包裝與DEV/測試scope `NOT_VERIFIED` | 僅原已授權環境與隔離任務上下文 | 僅原已授權環境與隔離任務上下文 | 不把平台可連線當環境操作權；UAT/PROD另按當次人工核准 |
| 08 並行能力／限制 | 原席次、同時任務上限、API／Token／速率額度 `NOT_VERIFIED` | 只分配原資源池的可證子額度 | 與平台工程共用原總上限，不另加一份額度 | 舊＋新合計不得超原有效上限；未知不填1／2／無限，不加席次／帳號／API額度 |
| 09 生效／到期／撤回 | 決議角色歸屬有效，不等於每項操作無期限；原grant有效條件 `NOT_VERIFIED` | 需個別精確scope、啟用起訖／撤回條件與核准索引 | 需另一份個別scope與核准索引，不能沿用平台工程核准 | 不以D01-B或制度Merge啟用；到期／撤回／新hold即停止受影響動作 |
| 10 操作紀錄／審計 | 原單、工作包、交底／PR及核准證據應可追溯；實際完整性 `NOT_VERIFIED` | 原單增量記載角色、carrier、grant、repo/ref、base/head、資源池配置、輸入與交付證據 | 同一欄位，產品任務／資料域獨立，回報原窗口 | 沿原repo／原Issue／現行過渡，不新建看板；權限／scope／owner變動前回查原件 |
| 11 舊資格續作／停止新派 | 舊owner、歷史grant及已派工作包原值保留；不能自行撤權 | 只接已正式移交且舊新責任已切清的工作包 | 同左，各工作包各自生效，不整案切換 | 舊未移交任務由原具權者續作；停止舊碼新派需實際移轉核准及明確切點，不批改歷史owner |
| 12 越界拒絕／重複啟用 | 原角色禁令與獨立QA／SECURITY保留；實際拒絕trace `NOT_VERIFIED` | 對非本角色／repo/ref／資料／環境／過期grant拒絕 | 另拒絕產品包對共用repo寫入及借平台scope | 同一grant資源／同一工作包不得舊新同啟；失敗不換角色／工具／帳號繞過，保留停止與交還證據 |

### 5.3 合計 scope 與資源守恆

設 `G_platform(t)`、`G_product(t)` 與 `G_legacy(t)` 分別為在t經核准且仍有效、可實際執行的分量。必要條件為 `G_platform(t) ∪ G_product(t) ∪ G_legacy(t) ⊆ S0(t)`；不是把S0複製給每個新角色。若以同一grant／同一資源槽／同一工作包識別，三者不得重複啟用；各工作包同時只有一個實際owner。

對席次、帳號、可並行任務與API／Token／速率額度等可加總資源，另需逐項證明 `legacy_allocated + platform_allocated + product_allocated ≤ original_effective_limit`；其中legacy_allocated包含原資格仍保留的全部可用配置、已用與已預留容量，不只算當下正在跑的任務；不能保留舊全額再為兩新角色各配額。不能只用repo集合子集證明並行量未增。資源若不可加總，保留原限制語義，不換算成較寬鬆上限。既有使用量、原上限或grant識別不明時，不配置／不啟用新資格。**目前兩新角色之本候選實際新增授權集合均為空，沒有新席次、帳號、API額度、Repository存取或平行能力。**

### 5.4 分階段移交與恢復

1. **設計階段（本輪）**：固定原基準，完成十二維對照及兩份獨立候選；全部操作資格／容量／載體未知項如實列待驗。管理方向已准，無須重問是否拆分組織。
2. **原資格補證（未執行操作）**：GM關聯原任務，AI_GOVERNANCE整理原grant／scope與資源池、ADMIN保存核准索引；由原有權管理者提供既有去敏配置／scope證據。這不是新增工具或修改帳號授權。
3. **個別實際移轉核准（尚未取得）**：董事長依各候選精確版本與scope另核准實際移轉，明列舊資格續作／停止新派條件、切換點、期限及撤回路徑；兩份各自核准，任何一份不會帶動另一份。原正式唯一DEVELOPER限制仍有效；必要的原權威授權／規範更新及正式效力讀回須具備，不能由本庫候選、管理方向核准或已合併未生效PR覆寫。
4. **受控驗證（Runtime未執行）**：在已授權且隔離的合成環境核對越界拒絕、原資源總上限、同grant／工作包重複啟用阻擋與可追溯交還；正式適格且非作者之QA／SECURITY按原規範覆核，沒有資格／原trace即NOT_VERIFIED，不借Codex新授權來補審查資格。
5. **逐工作包切換（待前述具備）**：沿原task_id追加交接事件，記舊最後操作／新起始操作、唯一owner、grant扣轉與餘額、有效核准及未解hold。原工作紀錄與歷史owner不覆寫。
6. **停止與恢復**：失效scope、授權撤回／到期、hold、越界或重複啟用即停止相依新操作並留原證據，由GM沿原權責升級。舊資格如仍有效且安全條件具備，可由原具權者在原scope續作；恢復不重做已交付工作、不自動回滾／撤權、不藉舊碼繞過新hold。修改帳號、撤憑證或平台配置仍由原有權者依另案授權辦理。

兩份獨立授權候選為 [PLATFORM_ENGINEER](permissions/PLATFORM_ENGINEER_CODEX_AUTHORIZATION_CANDIDATE.md) 與 [PRODUCT_ENGINEER](permissions/PRODUCT_ENGINEER_CODEX_AUTHORIZATION_CANDIDATE.md)。它們是本節的窄範圍授權審閱材料，不是第二套角色契約；完整角色卡的17×16項仍為唯一角色制度來源。未核實際移轉及適用驗證前，沿原有效操作路徑，不啟用兩新角色Codex。

## 6. 責任完整性結論與待驗

現行七大角色/獵頭/分散治理責任已逐項分解；歷史19代碼及EXT-CLAUDE、A1–A5均有去向。每個具體成果只有一個新主責，分拆的舊職責以工作包/子成果界定，沒有把排程交給工程師或把QA合併進開發。原模板、合約義務、資料/工具禁令、品質Gate、安全hold與歷史SHA均續存。

文件盤點可驗映射完整性；未查閱全部歷史工單或Runtime，不宣稱存量任務已遷移或技術隔離已通過。待驗包括：逐案owner清冊、舊碼查詢可追溯、新工單角色白名單、兩工程角色越界拒絕、Codex送單主體/授權/期限稽核、QA/SECURITY獨立與非Codex載體、原合約/發布hold繼承。全數適用核准與實測完成前，不宣告權限遷移生效。
