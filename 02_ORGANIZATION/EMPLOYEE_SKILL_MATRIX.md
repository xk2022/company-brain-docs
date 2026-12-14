---
title: Company Brain V2.0 17 角色 Skill 映射候選
kind: document
status: pending
version: "2.0-candidate"
candidate_id: CB-ARCH-001/SKILLS
legacy_id: XK-ORG-002
---

# 角色與 Skill 映射

本候選將既有 15 份微技能映射到完整17角色。Skill是工作方法，不授予角色、帳號或工具操作權；同份切片可依章節供不同角色使用，不轉移唯一主責。現有Skill正文的舊適用角色保留歷史，V2啟用時按下表限定章節；核准前以現行制度為準，不藉候選變更正式派工。

共用權威、資料/工具限制及生命週期採 [V2共用契約](../00_CHARTER/V2_COMMON_CONTRACT.md) 和其正式來源；[權限矩陣](ROLE_PERMISSION_MATRIX.md) 決定能否操作。[完整角色卡](roles/) 決定接單與交付，派工需有唯一owner和獨立reviewer。下表的「治理作業規格」是現有正式文件或本案完整候選契約，並非虛構已安裝Skill或Runtime能力。

## 1. 17 角色可用配方

每次任務載入角色卡、必要共用權威與輸入版本，再選1–2份與當次工作直接相關的Skill或治理作業規格；若有多階段需求，拆成GM核定的工作包，避免一次載入全部跨域權限。任務結束交付硬證據及狀態變更包給GM，不用「已載入Skill」作完成證據。

| 配方／角色 | 可選切片或治理作業規格（路徑相對本檔） | 僅允許的操作範圍與必要產物 | 獨立／核准接口 |
| :-- | :-- | :-- | :-- |
| S01 GM | [收件閘](../01_EXECUTIVE/TASK_INTAKE_GATE.md)、[派工手冊](../01_EXECUTIVE/GM_ROUTING_MANUAL.md) | 校驗、去重、立項、派工與終審；產出去重關聯、唯一owner/reviewer與核准清單 | QA/SECURITY各自判定；董事長保留核准 |
| S02 HEADHUNTER | [獲客](../03_SKILLS/sales_marketing/lead_gen_and_followup.md)§1、[官網健檢](../03_SKILLS/sales_marketing/website_audit.md) | 公開商機評分與觀察；產出來源/日期/可信度摘要，不外寄、不入庫名單本體 | SALES接需求、GM驗收；安全疑義SECURITY |
| S03 SALES | [需求訪談](../03_SKILLS/sales_marketing/discovery_and_prd.md)§1、[獲客](../03_SKILLS/sales_marketing/lead_gen_and_followup.md)§2–3 | 商務訪談、痛點/事實/假設與接觸草稿；PRD內容移交PRODUCT_MANAGER，不自行凍結 | PRODUCT_MANAGER確認完整性；外寄需董事長 |
| S04 MARKETING | [官網健檢](../03_SKILLS/sales_marketing/website_audit.md)的SEO/轉換評估、[提案簡報](../03_SKILLS/design/proposal_deck.md)的策略輸入 | 產出品牌/SEO/Showcase策略、素材授權與成效來源；不接管視覺規格或程式 | DESIGNER設計、SECURITY資料審查；發布需董事長 |
| S05 PRODUCT_MANAGER | [需求與凍結](../03_SKILLS/sales_marketing/discovery_and_prd.md)§2、[PRD母版](../07_TEMPLATES/PROJECT_BRIEF_AND_PRD.md) | PRD範圍/驗收、Backlog/Roadmap與CR差異；取得ARCHITECT可行性，交GM凍結 | ARCHITECT/QA/SECURITY審查；範圍變更依核准 |
| S06 DESIGNER | [設計系統](../03_SKILLS/design/ui_ux_design_system.md)、[提案簡報](../03_SKILLS/design/proposal_deck.md) | Stage2提案及Stage3設計系統/線框、元件狀態/三斷點；不改API/產品範圍 | QA對照凍結設計；GM對PRD，董事長核准外發 |
| S07 PROJECT_MANAGER | [專案排程](../03_SKILLS/operations/project_and_handover.md)§1、[生命週期](../05_DELIVERY_AND_QUALITY/PROJECT_AND_TASK_FLOW.md) | WBS/排程/依賴/風險/交付追蹤；該舊Skill之報價/合約/環境章節不屬本角色 | 工程師提供拆卡/估算；GM正式派工與資源 |
| S08 CUSTOMER_SUCCESS | [交接](../03_SKILLS/operations/delivery_handover.md)§2–3的客戶操作/訓練/保固、[維運續約](../03_SKILLS/operations/maintenance_upsell.md) | UAT協調、訓練、報修分流與續約需求；不部署、不核算報價、不替客戶簽認 | QA工程驗收、ADMIN簽認索引、SALES商務 |
| S09 ARCHITECT | [系統與DB](../03_SKILLS/architecture/system_and_db_arch.md)、[工程權威指標](../05_DELIVERY_AND_QUALITY/ENGINEERING_STANDARDS.md) | 可行性、架構/ER/狀態/時序圖、API/DB/模組契約及共用適用評估；不實作/代拆卡 | SECURITY架構安檢、QA相容條件；GM資源 |
| S10 PLATFORM_ENGINEER | [後端](../03_SKILLS/engineering/backend_springboot.md)、[除錯自測](../03_SKILLS/engineering/debugging_and_testing.md)；前端共用任務替換為Next.js或Angular對應切片 | 限共用模組工作包之拆卡/交底/實作/GATE1候選；不納客戶邏輯；載入不授Codex，本次不改共用程式 | ARCHITECT契約；QA/SECURITY獨立驗收 |
| S11 PRODUCT_ENGINEER | [官網前端](../03_SKILLS/engineering/frontend_nextjs.md)或[後端](../03_SKILLS/engineering/backend_springboot.md)，搭配[除錯自測](../03_SKILLS/engineering/debugging_and_testing.md) | 限產品/客戶工作包之拆卡/交底/實作/整合/GATE1候選；Angular僅客戶指定，APP React+Vite依工程權威選型；不因缺專用切片改選型 | QA/SECURITY獨立驗收；PLATFORM_ENGINEER共用回饋 |
| S12 DEVOPS | [交接上線](../03_SKILLS/operations/delivery_handover.md)§0–1、[環境準備](../03_SKILLS/operations/project_and_handover.md)§3 | 環境/連線/Drive連結/部署註冊表、備份復原與發布準備；實際變更需另核，不因Skill提到部署即執行 | SECURITY安全與阻擋；董事長UAT/PROD各當次核准 |
| S13 FINANCE | [定價與獲利](../04_BUSINESS/PRICING_AND_PROFITABILITY.md)、[報價規格](../03_SKILLS/operations/project_and_handover.md)§2 | 報價計算/假設來源、成本有效時薪/毛利、請款草稿；不接管合約；未知工時/Token如實UNKNOWN | ADMIN合約/核准索引；GM審核、董事長金額核准 |
| S14 ADMIN | [合約與支持](../04_BUSINESS/CONTRACT_AND_SUPPORT.md)、[核准母版](../07_TEMPLATES/APPROVAL_REQUEST.md) | 合約草稿/條款檢核、核准證據與簽認索引、缺件提醒；人類法律判斷另行取得 | FINANCE金額、CUSTOMER_SUCCESS簽認來源；董事長簽約 |
| S15 AI_GOVERNANCE | [文件治理](../00_CHARTER/DOCUMENT_GOVERNANCE.md)、[經手母版](../07_TEMPLATES/HANDLING_RECORD_AND_PR.md) | 角色/Skill/知識/工具清冊、版本效力與經手完整性稽核、變更提案；不替作者補證據或自授權 | QA/SECURITY獨立覆核；GM協調、董事長制度核准 |
| S16 QA | [功能RWD驗收](../03_SKILLS/qa_security/functional_rwd_qa.md)、[品質Gate](../05_DELIVERY_AND_QUALITY/QUALITY_GATES.md) | 行為/範圍/PR證據/共用契約相容性獨立驗收、缺陷及複驗；不修被審程式或代安全判定 | SECURITY獨立雙判定，GM商業終審；重大風險直達董事長 |
| S17 SECURITY | [安全稽核](../03_SKILLS/qa_security/owasp_security_audit.md)、[資料紅線](../00_CHARTER/SECURITY_AND_PRIVACY.md) | 架構/資料/權限/安全獨立檢核、風險與阻擋；不自解除事件/回滾/撤銷憑證/改歷史 | QA品質，GM協調；重大風險直達董事長 |

## 2. 既有15份Skill責任盤點

| Skill 路徑（相對03_SKILLS） | V2 唯一成果主責／章節分界 |
| :-- | :-- |
| sales_marketing/lead_gen_and_followup.md | §1商機調研HEADHUNTER；§2–3接觸與追蹤草稿SALES；MARKETING只供品牌策略，不自發送 |
| sales_marketing/website_audit.md | 商機公開觀察HEADHUNTER；行銷/SEO策略MARKETING；客戶需求分析SALES；同案各派工成果分清 |
| sales_marketing/discovery_and_prd.md | §1商務訪談SALES；§2PRD/範圍PRODUCT_MANAGER；ARCHITECT可行性、GM凍結 |
| design/ui_ux_design_system.md | DESIGNER規格主責；PRODUCT_ENGINEER實作、QA驗收不取得規格修改權 |
| design/proposal_deck.md | DESIGNER簡報製作；MARKETING策略輸入、FINANCE金額、ADMIN核准索引 |
| architecture/system_and_db_arch.md | ARCHITECT架構/契約；工程師不因載入而自核架構變更 |
| engineering/frontend_nextjs.md | PRODUCT_ENGINEER產品前端；PLATFORM_ENGINEER僅受派共用前端能力；兩者工作包互斥 |
| engineering/frontend_angular.md | 客戶明確指定才載入；產品/共用依工作包分責，不作公司預設 |
| engineering/backend_springboot.md | 共用核心PLATFORM_ENGINEER；產品業務PRODUCT_ENGINEER；API/DB契約ARCHITECT |
| engineering/debugging_and_testing.md | 各工程owner自測/GATE1；不能代QA/SECURITY獨立Gate |
| qa_security/functional_rwd_qa.md | QA獨立品質/相容性判定；工程owner可參照需求但不得自留PASS |
| qa_security/owasp_security_audit.md | SECURITY獨立安全判定；QA不代安全PASS |
| operations/project_and_handover.md | §1排程PROJECT_MANAGER（立項仍GM）；§2報價FINANCE、合約ADMIN；§3環境DEVOPS |
| operations/delivery_handover.md | §0–1環境/發布準備DEVOPS；§2客戶交接CUSTOMER_SUCCESS、簽認索引ADMIN、結算FINANCE；§3續約需求CUSTOMER_SUCCESS、商務SALES |
| operations/maintenance_upsell.md | 服務/報修及健康摘要CUSTOMER_SUCCESS；技術維運DEVOPS/產品工程另派；商務續約SALES、報價FINANCE、合約ADMIN |

舊索引 `maintenance_and_upsell.md` 並不存在；正確實體路徑為 `maintenance_upsell.md`。`frontend_nextjs.md` 已存在，工程指標中的歷史「待補齊」不能據此認定缺檔。React+Vite目前無獨立切片，依工程正式選型及凍結專案規格執行，不為本次組織候選添加不經驗證之新工程規則。無專用Skill檔的經營/產品/財務/行政/治理角色已以表內具體作業規格完成映射，不假稱專用Skill已部署。

## 3. 驗收與啟用

17配方均有輸入權威、可交付成果及審核接口；15個實體Skill均有責任分界，沒有失聯檔案或因共用Skill產生雙主責。依角色卡 Acceptance 檢查實際成果；指標不能按字數、載入次數或任務量刷分。QA/SECURITY禁用Codex，兩工程角色的Codex仍是[待核准遷移候選](LEGACY_ROLE_MIGRATION.md)。矩陣是文件檢查結果，不代表任何工具已安裝、帳號已授權或Grok Runtime已測。
