---
status: pending
candidate_id: CB-ARCH-001/DELIVERY
kind: document
title: Company Brain V2.0 完整候選交付報告
version: 2.0-candidate
---

# CB-ARCH-001｜Company Brain V2.0 候選交付

完整17角色組織設計已依本次董事長決議完成制度候選。全案僅文件，尚未正式生效；沒有切換Bot、遷移工具操作權、修改其他Repository、部署或恢復CI/CD。QA／SECURITY正式Gate與Runtime均另列，不用文件完整率抵銷。

## 1. 審閱入口與17角色清冊

- [共用角色治理契約](V2_COMMON_CONTRACT.md)：唯一共用權限／資料／生命周期來源及新舊規範效力。
- [組織與完整RACI](../02_ORGANIZATION/ORG_AND_RACI.md)、[權限及衝突清冊](../02_ORGANIZATION/ROLE_PERMISSION_MATRIX.md)、[協作契約](../02_ORGANIZATION/ROLE_COLLABORATION_MATRIX.md)。
- [Skill映射](../02_ORGANIZATION/EMPLOYEE_SKILL_MATRIX.md)、[歷史責任及權限遷移候選](../02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md)。
- [GM入口](../01_EXECUTIVE/TASK_INTAKE_GATE.md)、[Stage0–7路由](../01_EXECUTIVE/GM_ROUTING_MANUAL.md)、[共用平台治理](../05_DELIVERY_AND_QUALITY/SHARED_PLATFORM_GOVERNANCE.md)、[商務交接](../04_BUSINESS/V2_COMMERCIAL_HANDOFF.md)。
- [私人／公司跨系統契約](../06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md)、[交接範本](../07_TEMPLATES/V2_TASK_HANDOFF.md)。

每份下列角色卡均完成16項：Identity、Mission、Ownership、Responsibilities、Authority、Approval Required、Prohibited Actions、Input Contract、Output Contract、Collaboration、Lifecycle、Tools、Data Boundary、Escalation、Acceptance、Performance。完成指內容候選齊備，不指實際Bot已建立或工作已驗收。

| 編號 | 分類 | 角色卡 | 制度內容 | 操作生效 |
| --- | --- | --- | --- | --- |
| 01 | 最高經營 | [GM](../02_ORGANIZATION/roles/GM.md) | 完整候選 | 待正式門檻 |
| 02 | 商務發展 | [HEADHUNTER](../02_ORGANIZATION/roles/HEADHUNTER.md) | 完整候選 | 待正式門檻 |
| 03 | 商務發展 | [SALES](../02_ORGANIZATION/roles/SALES.md) | 完整候選 | 待正式門檻 |
| 04 | 商務發展 | [MARKETING](../02_ORGANIZATION/roles/MARKETING.md) | 完整候選 | 待正式門檻 |
| 05 | 產品與交付 | [PRODUCT_MANAGER](../02_ORGANIZATION/roles/PRODUCT_MANAGER.md) | 完整候選 | 待正式門檻 |
| 06 | 產品與交付 | [DESIGNER](../02_ORGANIZATION/roles/DESIGNER.md) | 完整候選 | 待正式門檻 |
| 07 | 產品與交付 | [PROJECT_MANAGER](../02_ORGANIZATION/roles/PROJECT_MANAGER.md) | 完整候選 | 待正式門檻 |
| 08 | 產品與交付 | [CUSTOMER_SUCCESS](../02_ORGANIZATION/roles/CUSTOMER_SUCCESS.md) | 完整候選 | 待正式門檻 |
| 09 | 技術研發 | [ARCHITECT](../02_ORGANIZATION/roles/ARCHITECT.md) | 完整候選 | 待正式門檻 |
| 10 | 技術研發 | [PLATFORM_ENGINEER](../02_ORGANIZATION/roles/PLATFORM_ENGINEER.md) | 完整候選 | 工具遷移另核 |
| 11 | 技術研發 | [PRODUCT_ENGINEER](../02_ORGANIZATION/roles/PRODUCT_ENGINEER.md) | 完整候選 | 工具遷移另核 |
| 12 | 技術研發 | [DEVOPS](../02_ORGANIZATION/roles/DEVOPS.md) | 完整候選 | 發布/操作另核 |
| 13 | 企業營運 | [FINANCE](../02_ORGANIZATION/roles/FINANCE.md) | 完整候選 | 待正式門檻 |
| 14 | 企業營運 | [ADMIN](../02_ORGANIZATION/roles/ADMIN.md) | 完整候選 | 待正式門檻 |
| 15 | 企業營運 | [AI_GOVERNANCE](../02_ORGANIZATION/roles/AI_GOVERNANCE.md) | 完整候選 | 待正式門檻 |
| 16 | 獨立監督 | [QA](../02_ORGANIZATION/roles/QA.md) | 完整候選 | 禁Codex保持 |
| 17 | 獨立監督 | [SECURITY](../02_ORGANIZATION/roles/SECURITY.md) | 完整候選 | 禁Codex保持 |

## 2. 新舊制度差異

| 議題 | 原基線 | V2候選及保留條件 |
| --- | --- | --- |
| 組織 | GM＋七大角色與獵頭描述，歷史19子角色 | 完整17角色、四中心僅分類、QA／SECURITY獨立，沒有新增中心主管 |
| 角色制度 | 部門守則＋較短提示骨架 | 17份16項完整契約；舊提示/守則保留相容指標而非批次重命名Bot |
| 商機/需求/產品 | SALES兼調研與PRD | HEADHUNTER調研、SALES商務、PRODUCT_MANAGER PRD/Backlog/Roadmap |
| 交付與營運 | OPS集中報價/合約/排程/UAT/基建 | FINANCE計算、ADMIN合約及核准、PROJECT_MANAGER排程、CS客戶UAT/售後、DEVOPS基建準備 |
| 技術 | DEVELOPER前後端及Codex | PLATFORM共用實作、PRODUCT產品整合；僅制度拆責，專屬Codex舊授權不移轉 |
| 品質 | GM被舊RACI列品質A | QA／SECURITY對各自判定唯一A，GM僅商業終審，雙PASS不可替代 |
| 派工與工單 | 雙入口但部分舊文允員工寫核心狀態 | GM正式收件/去重/立案/派工/核心單一寫回；員工交狀態變更包 |
| 跨系統 | 私人管家直接轉發舊描述 | Alfred/APEX企業窗口必要轉譯與資料檢核，正式inbox，原窗口單次回覆；私人公司獨立 |
| 流程 | Stage0–6及12態 | 既有強制產物及Gate保留，Stage7營運/改善候選回GM原入口，不新增狀態機 |
| 共用模組 | 舊DEVELOPER/OPS混合職責 | ARCH契約、PLATFORM實作、PRODUCT整合、QA相容、SEC安全、GM優先序，SSOT技術正文不複製 |
| 工具/知識 | Skill跟部門綁定 | AI_GOVERNANCE維護能力與知識版本；Skill可讀不等於工具/資料可操作 |
| 異常 | 舊風險文提直接回滾/清歷史 | 本案明示只提處置申請，不執行回滾/撤權/歷史清除；既有阻擋保留 |

## 3. 權限衝突與完整性報告

完整逐項權限衝突見 [權限矩陣](../02_ORGANIZATION/ROLE_PERMISSION_MATRIX.md)，歷史子角色逐責對應見 [遷移方案](../02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md)。以下未決不可由本案推定解決：

1. DEVELOPER專屬Codex與新工程角色拆分：遷移待董事長明示，保留舊代碼工具資格；不自動擴張repo、動作、載體。
2. 獨立QA／SECURITY目前禁Codex：本次Codex子代理只做獨立技術評閱，正式Gate未完成。另派既有授權覆核者或核准本案適用例外後，按精確Head重核；不沿用PR104限案例外或PR105未生效候選。
3. RACI當責與實際操作權：A/R不是新權限；GM不代安全/品質PASS，PM不代工程拆卡，CS不代工程驗收。
4. 部門舊文、共用連線與候選角色：舊代碼/歷史紀錄保留，不能據此建立額外主管、擴工具或切Bot；尚未驗技術ACL，不宣稱已隔離。
5. 正式資料保護與舊憑證例外/事件處置：以後續正式禁令為準；不修改其他庫或清理歷史。SEC104-001仍OPEN，三庫HIGH、契約、法律與發布hold均保留。
6. 費率觀察指標與硬阻擋：有效時薪等正式基準仍優先，5%Token／60%毛利觀察不轉正硬熔斷；新角色績效不得獎勵隱瞞問題或虛造零成本。
7. 已核准方向與生效證據：DEC0012歷史覆核缺證、APEX v2未整體啟用、Work Mode無Runtime證據及PR32/103/104/105候選分層記錄；本案不擅自裁定全部轉正。

RACI機械完整性與Skill核對原始結果見 [驗證紀錄](V2_VALIDATION_LOG.md)；逐活動唯一A與R、全部17角色納入、舊責任新owner及未授權動作分開。RACI完整度只衡量制度責任，不等於可操作或可發布。

## 4. 共用模組治理對齊報告

[共用平台治理](../05_DELIVERY_AND_QUALITY/SHARED_PLATFORM_GOVERNANCE.md) 只拆解組織責任，不自訂技術版本、Catalog或替代xplore confirmed工程SSOT。BASE通用底座、UPMS身份授權、ADM後台骨架保持界線；客戶邏輯留產品。共用變更須契約/影響/版本/Consumer/相容/安全/IP與發布條件；三振及限案例外不擴張。三庫main README-only不等於無工程；dev與安全分支已見既有內容，本案未Build/SCA/產品UAT，沒有改產品程式。

## 5. 驗收、獨立評閱與版本證據

[20項驗收](V2_ACCEPTANCE_RESULTS.md) 分文件結果與Grok Runtime；所有Runtime仍NOT_VERIFIED。獨立評閱原文見 [品質技術評閱](V2_INDEPENDENT_QUALITY_REVIEW.md) 及 [安全技術評閱](V2_INDEPENDENT_SECURITY_REVIEW.md)。兩者由未參與撰寫子代理檢查；技術結論不得當正式QA/SECURITY或CI/產品UAT/發布PASS。正式Gate維持NOT_VERIFIED／BLOCKED。

[固定來源](V2_SOURCE_REGISTER.md) 含六庫Commit/真Tree、適用PR與狀態；[基線blob清單](V2_BASELINE_BLOBS.json) 可逐檔驗原始內容。完整變更檔案、最終候選Head/Tree、diff及SHA256在隨交付的外部證據包（不把自身SHA循環寫入自身），並以聊天連結交付。

## 6. 保存、生效與待董事長事項

本機以已核對原始main Commit建立候選分支 `doc/CB-ARCH-001-company-brain-v2`，保留本次交辦代號，不冒配GM正式XS/XKS編號。按 [文件治理§2](DOCUMENT_GOVERNANCE.md) 原文「分支命名統一為 `<type>/<XS或XKS編號>-<slug>`」與「B級…一律doc/* PR」，正式遠端保存仍需GM沿正式入口去重/關聯並回傳正式XS/XKS工單編號後，使用合規分支提交PR。本案不獲准修改唯讀總部，因此不代GM寫單配號；GitHub搜尋未查得CB-ARCH-001既有工單，不可據此猜MAX+1。未擅自新增遠端不合規分支、PR或動態工單；本機完整候選、diff與證據包可重建，不只有規劃建議。

公司候選遠端安全保存的一般授權與正式合併分開；不因外部整合UNKNOWN創設全面doc禁令。本次新讀取company-brain Actions runs=0，workflow collection工具不支援；PR32既有基線為UNKNOWN，不能當無整合PASS。遠端保存前沿公司有效基線核對具體副作用，未發現不等於全部不存在；不更改任何外部設定。

待決依順序：

1. GM完成原案關聯及正式XS/XKS編號，安全保存合規B級候選PR，讀回Head／Tree；本機分支更名／新ref只在正式編號確立後，不改歷史。
2. 指派現行授權獨立QA／SECURITY重核精確Head，或明示本工單限定工具例外；不得用17角色設計核准推導工具權。
3. 依正式規則完成新文件配號及YAML欄位，需掃全庫含歷史最大號；本次保留candidate_id、不虛配XK-DOC號。候選欄位不是正式編號制度豁免。
4. 評審兩工程角色精確權限遷移方案；未核准前維持舊DEVELOPER專屬邊界，不切Bot或增載體。
5. 全部正式Gate及平台保護／適用Checks或有效有限補償完成後，董事長針對最終Head留 `CHAIRMAN-APPROVED <SHA>`；有權人標準雙親Merge及遠端讀回，才能記正式制度適用範圍與生效時間。AI不合併。

以上不重新詢問17角色組織設計，也不要求為本案解除既有事件。安全阻擋、原工程／合約門檻及Runtime另案授權不因候選交付取消。

## 7. Runtime待驗清冊

| 待驗項目 | 執行前責任/條件 | 必要原始證據 |
| --- | --- | --- |
| 直接與私人兩入口實際送達、回執 | GM＋私人既有窗口；合成資料及正式交接授權 | 固定版本/時間/來源回執及原單關聯 |
| 跨入口重複、重送與併發去重 | GM單一寫入；可控測試環境 | 唯一編號、原子寫回、merged_into、無重單日誌 |
| 17角色接退件、依賴與回報 | 正式角色與既有工具適用權確認 | 角色/owner/reviewer及狀態轉移日誌 |
| QA退件、SECURITY阻擋、GM拒代PASS | 正式獨立載體與凍結輸入 | 真實反例拒絕及重審證據、Head綁定 |
| Work Mode角色/工具/帳號技術隔離 | 另案核准，不改本次Bot狀態 | ACL拒絕、資料域阻斷與不得擅切帳號證據 |
| 私人資料DLP及未知分類退件 | 合成負例、不得試用真私人/本業資料 | 去敏拒收/升級與不落庫證據 |
| UAT與PROD當次核准及過期/錯版本拒絕 | 另案發布授權，既有hold未解不測發布 | 精確版本/環境/人工核准/阻擋；本次不部署 |
| 原窗口單次回覆及備援恢復 | 原紀錄/窗口契約與授權 | 單一回覆、接手記錄、原Bot恢復先讀原單 |
| 舊角色及新角色工具遷移 | 董事長精確授權後；本次不自動遷移 | 原權限/新權限差異、拒絕測試、撤回/重驗 |
| 共用契約Consumer與客戶UAT分離 | 另案工程及資料授權 | Contract相容/版本/安全及獨立產品UAT，不互代 |

本案新增現金支出NT$0；未安裝新付費工具、未新增模型採購。既有模型實際帳務及人工總工時UNKNOWN；不把UNKNOWN算零，不將預估工作量當實際投入。
