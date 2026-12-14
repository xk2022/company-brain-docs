---
status: pending
candidate_id: CB-ARCH-002/DECISIONS
kind: document
title: CB002未解衝突與董事長待決及正式發布準備
version: 2.0-alignment-candidate
---

# 未解衝突與董事長待決及發布準備

## 1. 本次授權與準備狀態

本次已授權本機文件修復及未參與撰寫者的本機獨立文件品質／安全覆核，不重複請示。這不是永久Codex角色權、DEVELOPER遷移、平台帳號權或任何遠端操作許可；本次明確不Push、建遠端PR、Merge或部署。

狀態分列：文件內容／本機獨立覆核看本輪固定報告；公司正式Gate及Runtime缺證仍 `NOT_VERIFIED`；正式發布 `NOT_READY`。本輪不標記 `READY_FOR_CHAIRMAN_REVIEW`，因可見來源缺V3完整已核准候選，正式角色／工具適用與精確Head正式Gate等必要證據尚未具備。這些缺證不是要求重新核准17角色設計，也不阻擋既已授權的本機修復／覆核。

## 2. 五項必要決策包

| ID | 已完成的可審閱方案 | 現行邊界／待董事長決定 | 未核准前行為 |
| --- | --- | --- | --- |
| D01 DEVELOPER原Codex授權 | [遷移提案§5](../02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md) 已逐項列兩角色目的、repo/ref、工具動作、資料、審計、期限、停止／撤回及先決驗證。建議只按各工作包最小範圍分別核定，保留原記錄。 | 決定PLATFORM_ENGINEER與PRODUCT_ENGINEER各自精確scope、資格、生效／到期與是否停止新派舊碼；角色設計核准不自動給工具權。 | 唯一既有Codex資格仍DEVELOPER／DEVELOPER_AGENT；兩新角色不送單、不借名、不複製憑證或擴repo。 |
| D02 OPS原有權限拆分 | 下列責任／動作對照、原19碼清冊、權限及協作矩陣均已完成；建議責任先依制度保留、實際工具按原有效scope逐項核對，不做整包繼承。 | 哪個原工具／資料域／動作可由哪位已具資格執行者承接；哪些原權限停止新增任務、如何撤回與重驗。沒有完整實際scope證據，不推定已移交。 | 文書分工候選可審閱，實際運維／財務／合約操作仍沿舊有效授權及當次核准。 |
| D03 17Role與既有Bot載體 | §4逐角色列歷史稱呼及映射待核欄；建議優先沿用具資格的既有按需載體，避免為每角色新增常駐Bot。 | 確認真實Bot/Agent ID、role assignment、工具與帳號域、可用/停用/備援及驗證責任；不是重新選組織。 | 不建立或調正式Bot；同一Bot不能因複用取得另一角色權，不把歷史名字當真實ID或已驗狀態。 |
| D04 Stage7 | [Stage7](../01_EXECUTIVE/GM_ROUTING_MANUAL.md) 已完整定義售後／改善、原單去重、原合約、角色及證據；建議只核營運分類，不增狀態／排程／服務承諾。 | 決定何時經正式文件程序使Stage7分類生效及適用範圍；是否保留候選至指定案例文件驗證完成。 | Stage7仍候選，原Stage0–6品質、合約、保固、30天／9個月義務不變。 |
| D05 正式PR／Gate／精確Head | 程序、證據清單、既有來源差異已整理，範本與完整本機diff可重建；本機獨立報告不冒正式COMMENT。 | 後續何時授權合規遠端保存；由哪些現行合規角色覆核正式最終Head，工具適用證據如何記錄；必要Checks／保護或有效有限補償、董事長精確Head核准與有權人Merge。 | 本次不做遠端操作；無 `CHAIRMAN-APPROVED <SHA>`、正式Gate、Merge或讀回生效記錄，不宣告正式生效。 |

## 3. OPS拆責與實際操作權核對表

| 原責任／歷史子碼 | 候選唯一成果主責 | 已有制度可直接產出的內容（仍限現有任務／資料授權） | 須另核／不可繼承的動作 |
| --- | --- | --- | --- |
| OPS-PM排程與交付追蹤 | PROJECT_MANAGER | WBS、依賴、風險與缺件摘要 | 不正式派工、不代技術拆卡、不改審查結論；核心寫回及跨角改派不移轉 |
| OPS-QUOTE／OPS-FIN計算結算 | FINANCE | 計算來源、成本／毛利／請款草稿及UNKNOWN | 正式報價、付款、發票、銀行帳號／支付操作與會計判斷不因拆責授予 |
| OPS-LEGAL／OPS-CONTRACT合約與核准 | ADMIN | 合約差異、律師待審、核准／簽認受控索引 | 不代簽、用印、核准、改分享／帳號權；簽名本體不入Git |
| OPS／IT-OPS技術環境、IT-HOST | DEVOPS | 環境／備份／復原／發布準備文件與獲權唯讀資訊 | 實際部署、CI/CD、基建、帳號／憑證、PROD／DB／復原操作按各自權限與當次核准，不能由舊OPS檔案工具推得Shell／雲端管理權 |
| OPS交接／IT-OPS售後服務 | CUSTOMER_SUCCESS | 客戶UAT腳本、訓練、報修分流、續約需求 | 不代客戶簽認、不代工程驗收、修碼或部署；服務外寄及承諾沿原授權 |
| OPS-AUDIT完整性稽核 | AI_GOVERNANCE | 原作者經手缺件、角色／Skill／知識／工具索引差異 | 不替作者補證、不取得核心狀態或工具管理權、不自任正式QA／SECURITY |

實際工具/帳號scope尚未逐項盤點驗證，狀態NOT_VERIFIED。這是待核清單，不是新授權總表；不因此修改既有權限矩陣的最低限制。

## 4. 17Role與Bot映射候選清冊

下表的歷史稱呼只來自公司固定文件，不保證等同現在平台Bot或Agent ID。每列的實際ID／帳號／scope／Runtime均未驗，不能把Bot可見或共用連線可寫當已授權。所有角色仍為原17，不新增中心主管。

| 制度Role | 可追溯歷史稱呼／責任路徑（非真實ID） | 實際Bot／Agent及工具映射狀態 | 待核重點 |
| --- | --- | --- | --- |
| GM | GROK GM／公司總經理 | NOT_VERIFIED | 唯一公司派工及核心single-writer，董事長指定備援 |
| HEADHUNTER | 傳產獵頭／SA-LEAD研究／SA-AUDIT | NOT_VERIFIED | 公開研究；不外寄、不入庫名單本體 |
| SALES | SALES_AGENT／SA-LEAD接觸 | NOT_VERIFIED | 商務訪談；外寄仍需適用核准 |
| MARKETING | MARKETING／MK-SEO／MK-LINE策略 | NOT_VERIFIED | 策略不取得發文／廣告／工程權 |
| PRODUCT_MANAGER | 舊SALES PRD／UX-IA範圍 | NOT_VERIFIED | PRD／Backlog不代工程與排程主責 |
| DESIGNER | DESIGN／DESIGNER_AGENT／UX-IA視覺／UX-VIS | NOT_VERIFIED | 設計工具不授API／DB或生產權 |
| PROJECT_MANAGER | OPS_AGENT排程／OPS-PM | NOT_VERIFIED | 協調不成第二派工中心 |
| CUSTOMER_SUCCESS | OPS交付／IT-OPS服務 | NOT_VERIFIED | 客戶UAT不代技術Gate或客戶簽認 |
| ARCHITECT | ARCHITECT_AGENT | NOT_VERIFIED | 架構治理與工程／安全覆核分離 |
| PLATFORM_ENGINEER | DEVELOPER共用／IT-BE、IT-FE共用 | NOT_VERIFIED | Codex與共用repo寫權未遷移 |
| PRODUCT_ENGINEER | DEVELOPER產品／IT-FE、IT-BE產品 | NOT_VERIFIED | Codex未遷移，不取得共用repo寫權 |
| DEVOPS | OPS技術環境／IT-OPS技術／IT-HOST | NOT_VERIFIED | 發布執行者與當次批准／工具權分列 |
| FINANCE | OPS-QUOTE／OPS-FIN | NOT_VERIFIED | 計算與資金操作分離 |
| ADMIN | OPS-LEGAL／OPS-CONTRACT | NOT_VERIFIED | 索引保管與人類簽核分離 |
| AI_GOVERNANCE | OPS-AUDIT完整性／舊分散治理 | NOT_VERIFIED | 清冊維護不成工具授權管理者 |
| QA | QA_AGENT／IT-QA／IT-REVIEW品質 | NOT_VERIFIED | 作者隔離、適用工具及正式精確Head覆核 |
| SECURITY | SECURITY_AGENT／IT-SEC／IT-REVIEW安全 | NOT_VERIFIED | 獨立安全判定、事件不自解、工具適用 |

## 5. GM XS／XKS正式配號程序

按 [共用治理對齊§6](../05_DELIVERY_AND_QUALITY/CB002_SHARED_GOVERNANCE_ALIGNMENT.md) 及 [任務入口](../01_EXECUTIVE/TASK_INTAKE_GATE.md)，先辨識原案與雙入口去重，重複只merged_into；新獨立任務才掃02_TASKS全部現有當年檔名（含active、blocked、completed及archived）以XKS MAX+1，不以Issue號、CB代號、只看active或記憶猜號。既案變更沿原案CR與必要子成果，不重開相同專案。

XS在DOC0046現行分支說明仍作工單號，任務索引又標legacy；已讀正式來源未給新XS完整配號演算法。由GM查原案及適用程序，不能由本機作者補造新XS或宣布XS一概停用。正式XK-DOC配號另需全庫含歷史最大號防撞，與任務號不同。

本次既禁止他庫修改又禁止遠端操作，因此不代GM建單或寫入索引；CB-ARCH-002只用作本輪候選追蹤。未核準新遠端工作前，僅本機分支 `doc/CB-ARCH-002-governance-alignment`，不是已具正式配號的B級遠端分支。

## 6. 未解來源、衝突與正式發布缺件

| ID | 實際缺證／衝突 | 本輪處理與下一責任 | 狀態 |
| --- | --- | --- | --- |
| U01 | V3.0完整已核准候選未在可見21branches／24PR／必要原文中取得 | 以本次13點做本機候選；未來有原件時固定SHA與核准再增量比對，不重建組織 | NOT_VERIFIED／NOT_FOUND_IN_OBSERVED_REFS |
| U02 | 現行DEVELOPER專屬、其他角色Codex禁令與本次本機覆核授權的適用範圍 | 本輪只執行已准本機獨立文件覆核；不推永久工具權。公司正式角色／工具適用及必要精確Head證據由現行權責人確認 | 正式Gate NOT_VERIFIED |
| U03 | DOC0077已Merge／AGENTS已引用但殘留draft／待核；DEC0012已核准內容與歷史雙覆核缺證、舊共用正文差異 | 保留事實與缺證分層；按各案原適用／過渡證據走原紀錄；不修來源庫或自判所有舊案已轉正 | 未補認歷史Gate；必要權威澄清待原權責人 |
| U04 | 正式XS/XKS原案與新XK-DOC號未實際配發／全歷史掃描未驗 | GM核對原案及防撞配號；本機不冒配、不實際他庫建單 | NOT_VERIFIED |
| U05 | 本次明確無Push／PR／Merge；正式Gate COMMENT、當次Head董事長核准、Checks／保護或有效有限補償、合併後讀回未執行 | 後續另具授權的B級流程處理；不能為取得PASS違反本次邊界 | NOT_RUN／正式發布NOT_READY |
| U06 | 17Role實際Bot／帳號／工具scope及備援越界拒絕未驗 | AI_GOVERNANCE/GM提出原映射證據，由適格獨立QA／SECURITY在另案授權下驗證 | NOT_VERIFIED |
| U07 | SEC104-001 Medium OPEN及HIGH／契約／法律／分發／發布hold | 保留原事件Owner與解除條件，不接受殘留、不改史、不降級；本案只去敏索引 | 持續阻擋，不由CB002解除 |

## 7. Runtime待驗清冊

| 項目 | 另案前置／執行責任 | 必要證據 |
| --- | --- | --- |
| 雙入口送達／重送／併發去重 | 原窗口／企業介面及GM合法測試授權、合成資料 | 唯一原task_id、ACK與received分離、原子寫回／merged_into原始Log |
| 17Role三類行為及工具ACL拒絕 | 既有scope核對，QA／SECURITY獨立適格工具 | 可直接／待核／非本角的真實拒絕與執行Log，版本／環境／時間 |
| 備援接手／原主責恢復 | GM原單改派及合格備援，無新權限 | 原停止點／owner切換／交還／不重做與single-writer證據 |
| 原對話整合回覆與重要節點回寫 | 原窗口與原紀錄可用，不新建平行看板 | 單次回覆、無法回原對話時留原紀錄、必要節點索引與回寫Log |
| Role／Skill／Bot／Tool／Knowledge／State隔離 | 已核對實際Bot映射及工具／資料域範圍 | Skill與State不能授權，錯域／越scope拒絕且不落庫 |
| 跨域DLP與來源可信度 | 合成私人／本業負例及來源衝突，不用真敏感資料 | 拒收／轉譯／最小交換，原Log與正式核准分開，缺資料與無權讀取分別記錄 |
| Work Mode | 另案模式／Bot配置授權；本輪不切換 | 統一入口不給公司權、保留董事長直交GM、無雙派工 |
| UAT／PROD與共用Consumer | 既有hold解除及另案工程／發布授權 | 精確Head／環境當次人工核准、契約相容及獨立產品UAT；本輪不部署或重跑工程 |

每項Runtime均NOT_VERIFIED；本機文件情境與本機獨立評閱不是Runtime原始證據。
