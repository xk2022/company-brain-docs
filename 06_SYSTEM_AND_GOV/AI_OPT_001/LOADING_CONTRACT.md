---
candidate_id: AI-OPT-001/LOADING
status: local_candidate
derived: true
normative: false
installed: false
activation_eligible: false
basis_commit: 9304428d5d71dc64a44d06147c760a6032fbb8bf
basis_tree: 97c41c82d280601474b5255639937e2760a6cb80
---

# 按需載入契約候選

這是既有 AI-OPT-001 計畫及 `AI_SYSTEM_OPS.md` §4.1 的本機細化；只定義離線 loader／模擬的輸入與預期行為，不新增公司規則、正式角色契約、Gate、資料庫、看板或服務。本輪不讀 Grok、不執行 GM 操作、不代正式配號。原候選 9304428d 及 U01–U07 不變。正式／已核准未生效／候選／Runtime 待驗各別記錄，不以 main、Blob 或管理方向核准冒稱已生效。

## 1. 兩種 profile 必須分列

| Profile | 本機可做與必守 | 禁止混用的結論 |
| --- | --- | --- |
| `CURRENT_COMPLIANT` | 現行 mandatory 原文完整履行；當次完整角色契約、必要共用權威及適用工程／商務正文仍讀。只在相同 activation／有效授權及可證可見 context 內避免已讀資料的重複工具讀取、無關全文與無必要喚醒；原規則要求再讀時照讀。 | 可量測的是本機 fixture 的載入估算差異；不稱改了正式 Prompt、Grok cache 或已達實際節省率。 |
| `REPLACEMENT_EXPERIMENT_NOT_ADOPTED` | 僅合成 fixture 研究短卡／核心導覽替換重述的成本；仍保留安全、授權、必要驗收及必交內容。若欲取代角色／啟動全文或固定附錄，先明列受影響原條文並依適用正式修訂、生效及載體核准程序處理。 | 不可執行真任務或宣稱目前合規、省略 mandatory、將實驗 profile 的節省算入現行可用改善。 |

17 張短卡是完整 17×16 契約的可再生投影，提供導覽及覆蓋對照，不能單獨證明已載全文、已獲資格或已具安全等價性。來源變更先標失效再重建／必要回歸，不改原正式文件。不得把「額度恢復」當任何替換或工具資格自動生效條件。

## 2. K.L0–K.L4 只決定取什麼

K.L 名稱是知識路由命名空間；與 C0–C4 上下文索引、測試發布 L0–L4、任務 T0–T4 及 GATE1–3 分離，沒有五個新 Gate。必要原文不因被列在較深層而延後。

| 知識層 | 當次必要內容 | 讀取範圍與不變邊界 |
| --- | --- | --- |
| K.L0 啟動與授權護欄 | 現行啟動 mandatory、當次有效權限／核准／hold、資料分類及上位原規範 | 完整 mandatory；公司 C0／C1 依原適用規則，私人 mandatory 只索引並在原私人域獲權讀取。未知效力不由本表裁決。 |
| K.L1 角色與路由 | 角色／權限／RACI／Skill 索引；當次完整角色契約＋衍生短卡 | 只取唯一 owner 及必要協作者；不把 17 卡全部常駐。派工前保留原 GM 計畫／藍圖義務。 |
| K.L2 原任務工作集 | 原 task_id／原 Issue 最新 owner、revision、working_memory_summary、delta、凍結輸入及證據游標 | 先讀適用 operating-status 與原摘要；僅必要時補原始 log。五個記憶目錄的既有必讀寫義務須依適用正式規範履行；本表沒有刪除或重新解釋其效力。 |
| K.L3 方法與標準 | 1–2 份當次直接相關 Skill／必要專業規範及模板 | 精確 path／Blob／章節；連同 preamble、適用紅線、前置／依賴。全文必讀就全文，不以數量軟提示裁切必要內容。 |
| K.L4 回查與原證 | 重大決策、權限不明、安全事件的完整權威；必要歷史核准、事件及原始結果 | 定向回查而非全庫掃描；C4 系統治理仍按異常／配置／覆盤觸發。原證位置不搬移、不刪 FAIL、核准或歷史。 |

### 公司 mandatory 原文入口

公司 cold startup 依 `README.md` C0／C1 順序：

1. `README.md`。
2. `00_CHARTER/CORPORATE_CHARTER.md`、`AUTHORITY_AND_APPROVAL.md`、`SECURITY_AND_PRIVACY.md`、`DOCUMENT_GOVERNANCE.md` 四份完整原文。
3. 適用 GM 啟動讀 `01_EXECUTIVE/GM_SYSTEM_PROMPT.md`、`GM_OPERATING_MANUAL.md`、`TASK_INTAKE_GATE.md` 三份完整原文，接適用且獲權的 `xplore-kaleidoscope/20_memory/01_COMPANY/operating-status.md` 最新原件。
4. 實際執行角色的完整契約、適用共用權威／現行載體資格及個案輸入；本候選無權免除其他適用角色的啟動必讀。

索引固定 930 內容不是當次正式效力或最新狀態證明。外部現況、grant、核准、hold 必須核對目前適用原紀錄；若不可讀，以缺件／無權分列，不以舊快照外推。

私人 mandatory 只留原庫 path 索引：`protocols/identity.md`、`protocols/communication.md`、`protocols/privacy-and-security.md`、`protocols/escalation.md`。Alfred 依私人正式規則在私人授權域完整讀；公司不複製私人全文、不以公司卡接管私人義務。V3 完整已核准原件未取得，仍 U01 `NOT_VERIFIED`；APEX v2／摘要／13 點文件 PASS 不替代全文一致性證據。

## 3. 冷、暖與 unknown 路徑

下列是離線預期決策協定，不代表 Grok 宿主已具備 context 可見性、cache 或存取控制功能。

### cold：新 activation／新對話／已知截斷／無原文

1. 確認當次角色、資料域、目的、repo/ref／環境、原 task、有效 owner；僅在現有授權域內取資料。
2. 完整載入適用 mandatory 與完整角色契約；記錄來源版本、取得結果及內容在當前上下文可見的讀取證據。只有 path／Hash 不能算正文已讀。
3. 直接核對當次 grant、必核事項、效力及 hold 原紀錄；缺權或缺正文停止相依操作，回原權責人，不藉新網路／遠端寫入試權。
4. 由 GM 按原 intake 去重、關聯與分類，依索引載原摘要／delta、凍結輸入與 1–2 Skill，再做其原前置。範圍大時拆既定工作包，非直接全載。
5. 將必要讀取收據附於既有摘要／衍生附件；不新增正式登錄服務。每個 action 仍依原授權與核准執行。

### warm：同 activation 且全文可證仍可見

內容可重用須同時滿足：原 mandatory 已依規履行；原文 Blob／章節未變；正文確實仍在當前可用 context 或可依法重取；相同角色／目的／資料域／repo-ref／環境／owner；適用效力、有效 grant、核准及 hold 均可證仍有效；原規則未要求當次再讀。沒有正式適用依據時不以 TTL 或「看起來沒改」替代當次狀態核對。

滿足後只讀原 task 的新增 revision／delta 及受影響章節；未變且仍可見的同一內容不再次工具讀取。版本相同只省內容，不省核准、hold、scope、身份、context 檢查。不能因工具成功或有共用 connector 推定已授權。

### unknown：可見性、效力、授權、hold 或版本任一未知

把未知來源視為不可重用；精準重新取適用原文及原狀態證據。只有 loaded manifest、Hash／ETag、TTL、舊摘要、模型自稱記得均不足。仍取不到時 `fail_closed` 只停止相依操作，記 `missing_or_inaccessible_source`、影響及原責任人；不是猜 PASS、不繞道搬資料、不把無關文書一起擋住。需要工具權／遠端／正式規則改變時走原升級，非新增 Gate。

## 4. 必須失效及回查的事件

- 新對話、截斷、缺段、宿主 reset、角色來源正文是否可見不明。
- 來源 Commit／Blob／章節、正式效力、適用範圍或上位規範改變；來源衝突或候選被誤標正式。
- 角色、唯一 owner、任務目的、資料域／分類、帳號域、工具 action、repo／ref、環境變動。
- 核准到期、撤回、缺指定 Head／環境；hold 新增、範圍不明或解除證據不足。
- 權限不明、重大決策、安全事件；即使內容 Hash 相同仍回查適用權威及原核准／事件。

精確 Head 改變對原 Gate 的影響依原制度處理；不把離線摘要 cache 命中視為 reviewer 有資格或已覆核。實驗改動來源／scope 時，僅重驗受影響新增候選及依賴；不重跑本輪未改的既有 104 檔完整性。

## 5. Skill 與角色路由的最小接口

`ROUTING_AND_SKILLS.json` 固定來源路徑、Git Blob、精確 heading／行段與 RACI；行段僅在同 Blob 有效。讀某節時同讀 preamble 與該節必要限制／依賴，不能把章節索引當已讀證據。Skill 若要求上游模板、標準、Stage 前置或固定 Head 審查，先取得適用原件。Skill 舊角色碼只供追溯，職責分界依原 Skill 矩陣；不授工具權。React+Vite 無專用切片，須依正式工程選型與專案規格，不因 Next.js 路徑方便而替換技術棧。

GM 的 routing suggestions 不是正式 dispatch，也沒有為每列 C／I 自動喚醒。T0 獲權狀態查詢可零新增專才；缺專業事實時交原 owner。新成果按原 Gate 觸發適格非作者 QA／SECURITY，工程自測／客戶 UAT／GM 商業終審各不互代；不能為減 Token 省適用 reviewer。必要 QA／SECURITY 資格或原證不足列 `NOT_VERIFIED`，不改由作者或 GM PASS。安全事件優先停止受影響操作並交 SECURITY／原事件 Owner，重大風險保有直達董事長路徑。

派工／交接沿原單：`task_ref, base_revision, unique_owner, role, purpose, source_scope, frozen_inputs, deliverables, acceptance, approvals, holds, evidence_refs, delta, next_owner, original_reply_window`。正文與受控實值各留原授權域，私人／公司／本業／客戶不共用 fallback cache。namespace／Hash 不證 ACL；宿主隔離與保留政策未驗時不送敏感內容到未知共享 cache。

## 6. 可用讀取收據與狀態

收據作原任務的衍生附件，最少記 `source_repo/path/id/version/commit/blob/sections, source_effectivity_ref, approval_ref, grant_ref, hold_ref, task_ref, record_revision, role/purpose/data_domain/repo_ref/environment, context_id, visibility_evidence_ref, observed_at, result, reason`。以上欄位只記索引／合成值，不含憑證、私人內容、客戶簽名、銀行識別或報價底價。來源 index 不等於有權讀，收據存在不等於內容仍可見；`visibility_evidence_ref` 在宿主無法證明時用 null，不捏造。

本輪 Grok Runtime／實際 Token 用量／工具操作均 `NOT_VERIFIED`，`reason=GROK_QUOTA_EXHAUSTED`；宿主四能力亦未驗。離線 loader trace、字數／Token 估算、文件情境與本機獨立技術覆核分開記錄，不能提升正式 Gate、Runtime、READY 或生效狀態。預算僅軟提示，不能截斷必要原文、安全線、核准、驗收、證據或既有 CEO 戰略附錄。暫不呼叫 Grok、購買額度、改 Bot／工具權、Push／PR／Merge、部署或建立新服務。

## 7. 離線 prototype 的證明範圍

本候選 `tools/offline_plan.py` 只從固定本機來源及合成輸入產生讀取計畫；`execution_enabled=false`，不呼叫 Grok／外部工具，不實際派工或寫公司狀態。cold 計畫保守列完整八份公司啟動、共用契約、矩陣、當角完整原文與直接相關 Skill；外部 operating-status 等必要原件另列 required／`NOT_VERIFIED`，不偽造可見性或存取成功。warm 只在合成收據證明同 context 與 `task/role/domain/purpose/repo_ref/environment/owner` 七項身份、mandatory 全文已依規完成、scope／效力／grant／approval／hold／原任務 revision 有效、同 Blob 必要正文仍可見時，展示內容重用計畫；unknown 回原文。major_decision／security／authority_unclear 強制完整權威回查。這些是本機邏輯／情境輸入的驗證，不證明真宿主可觀測 context 或權限；原文需求、外部缺證、有效核准及資格尚未具備時，不得啟用任何相依實際操作。所有 Grok 相關驗收仍 `NOT_VERIFIED / GROK_QUOTA_EXHAUSTED`。
