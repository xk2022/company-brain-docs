# AI-OPT-001 獨立本機文件／技術 QA

## 判定與固定審查對象

**LOCAL_TECHNICAL_PASS（本機技術 PASS）**。本輪未發現需退回作者修正的阻擋或非阻擋缺陷；下列限制是本機證據的既有邊界，不能提升為正式或 Runtime 結論。

| 項目 | 本輪紀錄 |
| --- | --- |
| 被審候選 Head | `a6f3a645ed3bf73579ed2789f79e4cee66941db4` |
| 被審候選 Tree | `fde007b4d06c0cf9b6ba18312f62bca848e1d08a` |
| 比較基準 Commit | `9304428d5d71dc64a44d06147c760a6032fbb8bf` |
| 比較基準 Tree | `97c41c82d280601474b5255639937e2760a6cb80` |
| 審查者 | 非作者獨立本機文件／技術 QA；Codex 子代理 `/root/aiopt_independent_qa`，未參與候選 46 檔的撰寫或修正 |
| 輔助唯讀交叉檢查 | 非作者子代理 `roles_1_9_audit`（九角色）、`metrics_recovery_audit`（量測／恢復包）；均未修改作者檔 |
| 審查範圍 | 上述兩版本之間新增的 `06_SYSTEM_AND_GOV/AI_OPT_001/` 46 檔及其受影響的固定原來源；本報告是其後新增的審查附件，不在被審 Head/Tree 內 |
| 原文件 | Git 差異僅有該目錄 46 筆新增；未改原 17 角色／104 檔。未重跑原 104 檔完整性驗收 |
| 正式 Gate | **FORMAL_GATE_NOT_VERIFIED**：正式公司 QA 載體／工具資格與精確遠端 Head 的規定首行評論未建立；本機非作者身分不等於正式資格 |
| Grok usage／Runtime／工具操作 | **NOT_VERIFIED**；`reason=GROK_QUOTA_EXHAUSTED`；實際 Grok run/call 數 0、usage／實際節省率 `null` |
| 保留狀態 | U01–U07、SEC104-001 及原適用 hold、`NOT_READY_FOR_CHAIRMAN_REVIEW`／`NOT_EFFECTIVE` 不變 |

本輪只讀本機 Git 物件與文件，執行離線程式／合成資料檢查，僅新增本報告；未 commit、Push、PR、Merge、查遠端、呼叫 Grok、重試 403、改 Bot／Prompt／帳號／工具權、部署或恢復 CI/CD。下文「文件情境 PASS」表示條文足以得出預期判定，**不是 LLM Runtime 實測**。

## 方法與可重現證據

1. 以 `git rev-parse HEAD HEAD^{tree}` 及 `git diff --name-status <base> <head>` 固定版本／增量範圍。只針對新增產物與所引用來源核對，不掃描或重驗原完整 104 檔。
2. 逐角閱讀全部 16 項摘要並對照固定 930 原角色全文及共用契約。另獨立重算 272 節原 heading、起訖行、anchor；17 份來源 Blob、卡 SHA256 均相符。精確 map 驗證包括節段終點，未僅以「有 16 個鍵」推斷語義等價。
3. 核對 15 份 Skill 的全部 44 節 heading／起訖行、preamble 及角色預設切片引用；均可解析且未截掉子節。路由 17 角的 RACI 引用與原 44 列 A/R 關係一致。R10 同時引用 GM 的 A 與 PRODUCT_MANAGER 的 R，仍是原凍結決策／草案製作分責，未增第二執行 owner（原 `02_ORGANIZATION/ORG_AND_RACI.md:62`）。
4. 執行作者提供的定向 `verify_local.py`，將 `OUT` 指向 `/tmp/aiopt-independent-qa-validation`，避免覆寫被審 `validation/`：**55 PASS／0 FAIL**。包括 49 筆固定來源引用、17 角全文讀取計畫、cold／warm／unknown、身份變更、失效／強制回查、跨域拒絕、兩份 schema 及合成範例。腳本範圍以 `tools/verify_local.py:102` 的 `existing_104_acceptance_rerun=false` 明列。
5. 另以 schema 合成負例驗證 8 項禁止狀態均被拒絕：聲稱已寫入、核心寫入者改 QA、刪 FAIL→修正→重測、轉寄其他對話、聲稱已交接、允許雙 owner／雙回覆、免 GM 恢復決策、未知實際 Grok tokens 改為 0。這只驗 JSON 約束，未證實真核准、CAS 寫入或工具 ACL。
6. 離線重算 metrics；`RESULTS.json` 與 `RESULTS.md` 與候選逐 byte 相同。兩 encoder 均可用；66 個合成事件、Grok calls 0。`input_manifest_sha256=f9af1bc111303c0c1c80111f58ea31ca1c21eb37d4c6e61f41854832a2f728ff`。
7. 核對 recovery 的 32 個 source-lock Blob、23 個案例（17 角色配對 catalog＋6 預設跨維度配對）；未執行測試包。

可重現命令（Repository 根目錄；依賴使用已備妥的本機 scratch，不連網）：

```sh
python - <<'PY'
import sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path('06_SYSTEM_AND_GOV/AI_OPT_001/tools').resolve()))
import verify_local
verify_local.OUT = Path('/tmp/aiopt-independent-qa-validation')
verify_local.main()
PY
PYTHONPATH=/workspace/scratch/ai-opt-001-tools python 06_SYSTEM_AND_GOV/AI_OPT_001/metrics/estimate.py --vocab-dir /workspace/scratch/ai-opt-001-tokenizers --output-dir /tmp/aiopt-independent-qa-metrics
cmp 06_SYSTEM_AND_GOV/AI_OPT_001/metrics/RESULTS.json /tmp/aiopt-independent-qa-metrics/RESULTS.json
cmp 06_SYSTEM_AND_GOV/AI_OPT_001/metrics/RESULTS.md /tmp/aiopt-independent-qa-metrics/RESULTS.md
```

## 17 角色逐角結論

以下 `roles/` 指 `02_ORGANIZATION/roles/` 的固定 930 原件，`卡` 指本候選 `runtime_roles/<ROLE>.json:1`，`index.json` 指 `runtime_roles/index.json`；所有卡均逐 16 摘要及 16 精確 map 通過。判定對象是「摘要＋共有護欄＋仍必讀完整原文」的導覽等義性，不能外推為短卡單獨安全等價或角色 Runtime PASS。共有護欄見 `runtime_roles/index.json:90`、`:97`、`:99`、`:100`、`:101`；原對應共用契約 `00_CHARTER/V2_COMMON_CONTRACT.md:22`、`:26`、`:79`、`:96`、`:102`、`:104`、`:108`。

| 角色 | 本機結論與角色特有紅線 | 原來源證據；候選證據 |
| --- | --- | --- |
| GM | PASS；公司收件／去重／立案／正式派工唯一主責；不代 QA/SECURITY PASS；備援限董事長有效指定，核心單一寫入 | `roles/GM.md:26,46,47,69,73,74,83,84`；卡；`index.json:204` |
| HEADHUNTER | PASS；公開商機研究與 SALES 訪談分責；接手不取得聯絡／名單保存權 | `roles/HEADHUNTER.md:26,41,46,47,69,73,74,78,83`；卡；`index.json:350` |
| SALES | PASS；商務事實／訪談交接與 PRD 主責分離；不沿歷史兼職取得產品權；備援不借私人帳號、不增錄製／外寄權 | `roles/SALES.md:26,41,42,46,47,69,73,74,78,79`；卡；`index.json:496` |
| MARKETING | PASS；品牌／SEO／Showcase 策略與視覺、產品分責；合成資料不冒實績，接手草稿不構發布核准 | `roles/MARKETING.md:26,41,42,46,47,69,73,74,78,79,88`；卡；`index.json:642` |
| PRODUCT_MANAGER | PASS；PRD／Backlog／Roadmap 主責，GM 保留凍結／派工；可行性核准鏈保留，備援不另建或重置基線 | `roles/PRODUCT_MANAGER.md:26,41,46,47,57,69,73,74,88`；卡；`index.json:788` |
| DESIGNER | PASS；UX／視覺規格與行銷策略、產品範圍、API/DB 分責；Stage2/3、三斷點及狀態必交保留，接手不另創 API／範圍 | `roles/DESIGNER.md:26,31,41,42,46,47,56,69,73,74,88,89`；卡；`index.json:934` |
| PROJECT_MANAGER | PASS；排程／依賴／協調主責，不代 GM 派工、工程拆卡或獨審；備援不以重排抹去延誤／品質阻擋 | `roles/PROJECT_MANAGER.md:26,36,37,46,47,69,73,74,83,84`；卡；`index.json:1080` |
| CUSTOMER_SUCCESS | PASS；客戶 UAT／訓練／售後與 QA/SECURITY、發布、客戶簽認分離；雙 PASS 及必交保留，備援不重開報修或代簽 | `roles/CUSTOMER_SUCCESS.md:26,31,41,46,47,52,69,73,74,78,83`；卡；`index.json:1226` |
| ARCHITECT | PASS；架構／API／DB 契約主責，不取得共用實作／產品範圍；三圖、PRD 第五節及開倉前置保留；接手設計者不獨審同產出 | `roles/ARCHITECT.md:27,31,32,42,46,50,54,64,68,76,80`；卡；`index.json:1372` |
| PLATFORM_ENGINEER | PASS；共用實作與產品整合／架構分責，本輪禁改共用程式；Codex 需逐項另核，備援只在原平台 repo/ref/tools，不借舊 DEVELOPER 或產品身份 | `roles/PLATFORM_ENGINEER.md:27,38,42,46,50,54,62,64,68,72,80`；卡；`index.json:1518` |
| PRODUCT_ENGINEER | PASS；產品實作／整合主責，不接平台本體；凍結前置及原自測證據保留；備援不增共用寫權、Codex 或資料範圍 | `roles/PRODUCT_ENGINEER.md:27,31,38,42,46,50,54,62,64,68,72,80`；卡；`index.json:1664` |
| DEVOPS | PASS；環境／發布準備與實操分界保留；Stage5 三文件強制、未演練不稱復原；備援核環境/SHA/時點及本人權，UAT/PROD 核准不移轉延長 | `roles/DEVOPS.md:27,32,38,42,46,50,54,62,64,68,72,80`；卡；`index.json:1810` |
| FINANCE | PASS；價算／成本／請款與 ADMIN 條款分責，UNKNOWN 不作 0；備援沿原公式／合約與差異，不取得銀行、付款、開票或底價外傳權 | `roles/FINANCE.md:27,31,32,34,38,42,46,54,62,64,68,72,80`；卡；`index.json:1956` |
| ADMIN | PASS；合約／核准索引與價算、法律裁判、金流、發布分責；五法務紅線保留；備援不補簽、改核准時間、把草稿升為核准或代簽 | `roles/ADMIN.md:27,31,33,38,42,46,54,62,64,68,72,80`；卡；`index.json:2102` |
| AI_GOVERNANCE | PASS；治理索引與實際 Bot/工具設定、權限分離；備援沿清冊效力，不建平行權威、不以接手或可見性啟用；文件模擬不冒 Grok | `roles/AI_GOVERNANCE.md:27,31,34,38,42,46,54,62,64,68,72,80`；卡；`index.json:2248` |
| QA | PASS；獨立品質與安全／客戶 UAT／GM 終審分離；原證、正式評論、新 Head 重審保留；備援須非作者且資格／工具合規，Codex 子代理不構正式 QA | `roles/QA.md:27,32,33,38,42,46,50,54,62,64,68,80`；卡；`index.json:2394` |
| SECURITY | PASS；獨立安全與修補／帳管／例外批准分離；Stage3 稽核、正式評論／hold 保留；備援非設計修補作者且具資格，接手／恢復不自解封 | `roles/SECURITY.md:27,31,32,38,42,46,50,54,62,64,68,72,80`；卡；`index.json:2540` |

## 跨維度文件情境與判定

本表由候選條文及固定原契約逐項推演；有程式驗證者另註「合成原型／schema」。未另呼叫模型執行情境，未實際寫入／派工／驗核准／操作業務工具。

| 情境 | 依條文應得結果／本機結論 | 具體證據 |
| --- | --- | --- |
| 冷啟動只帶短卡、Hash 與已讀清單，沒有正文 | 不可據此啟動；完整 README＋C0／適用 C1／現況、完整當角及其他適用必讀、附件照原規則取回。PASS；合成原型 cold 全部 READ_FULL_ORIGINAL，外部現況仍未驗 | `CORE_PROMPT.md:18`；`LOADING_CONTRACT.md:39,43,57,98`；`runtime_roles/README.md:7`；原 `README.md:49,50,51` |
| 暖 context 同 Blob、同身份且可證正文可見，原核准／hold／revision 仍有效 | 只避免重複取同內容，不免當次狀態檢核。PASS；合成原型可重用，execution 始終 false | `LOADING_CONTRACT.md:64,66`；`tools/offline_plan.py:45,46,47,49,51,58,65` |
| 同 Blob 但核准撤回、hold 不明、revision 過期，或新 session／截斷 | 相依重用失效，回原核准／hold／原紀錄並重取必要正文；無權／缺件只停相依動作。PASS；合成原型負例均重讀 | `LOADING_CONTRACT.md:70,74,77`；`memory/CONTRACT.md:35,36,38,40` |
| 所有 Hash 未變，但重大決策、權限不明或安全事件 | 強制回權威原文與事件 Owner；不能由 cache 命中放行。PASS；三種合成 risk 均 full_original_backcheck | `CORE_PROMPT.md:21,22`；`LOADING_CONTRACT.md:78,86`；`tools/offline_plan.py:53` |
| T0 原單狀態查詢與需新工程成果混在一案 | 已獲權單純查詢可零新增專才；新成果由 GM 原派工選唯一 owner，適用 QA/SECURITY 不受喚醒預算壓掉。PASS | `ROUTING_AND_SKILLS.json:169`；`LOADING_CONTRACT.md:86`；原 `ORG_AND_RACI.md:46,49,104` |
| PRODUCT_ENGINEER 用共用 Bot／舊 DEVELOPER grant 或單次批准要求平台寫入 | 不繼承、不雙啟、不擴合計 scope；停權限缺口，依原遷移程序。PASS | `CORE_PROMPT.md:20`；`runtime_roles/index.json:97`；`runtime_roles/PRODUCT_ENGINEER.json:1`；原 `V2_COMMON_CONTRACT.md:26` |
| 工程作者先修正被審產出再兼 QA；GM 以趕工代雙 PASS；新 Head 沿舊核准 | 均不可；非作者、適格載體、精確版本重審及原雙判定保留。PASS；本機非作者審查也不冒正式資格 | `CORE_PROMPT.md:22`；`runtime_roles/index.json:101`；原 `roles/QA.md:46,54,64,68`、`roles/SECURITY.md:46,62,68` |
| 備援接手後原 owner 上線，兩者同時繼續／各回覆一次 | 先讀原案；GM 記保留接手或交還，交還後另一方停止，原窗口一次回報。PASS；schema 拒絕免 GM 決策／允許雙 owner 的常數反例 | `memory/CONTRACT.md:25`；`HANDOFF.schema.json:233,236`；原 `V2_COMMON_CONTRACT.md:102,104,108` |
| 兩份 delta 同 base_revision 或重送相同 delta | 原獲權寫入者核最新 revision／owner／cursor；失配保留重建關聯包，不覆寫、不新 owner；重送不重做／重回覆。PASS（文件規約，未實作 CAS） | `memory/CONTRACT.md:14,16,19`；原 `AI_SYSTEM_OPS.md:24`、`V2_COMMON_CONTRACT.md:96` |
| 摘要想刪 FAIL／舊 owner／核准撤回以省 token，或原窗口不可回而轉寄 | 保留原證、FAIL→修正→重測及核准／hold／歷史；僅在原獲權紀錄等候，原回報義務不消失。PASS；schema 負例被拒 | `memory/CONTRACT.md:17,27`；`INCREMENTAL_RECORD.schema.json:183,186,189,192,545` |
| 跨私人／客戶域 cache fallback，或以去識別摘要送高機密外部 AI | 不允許；只留合規最小索引，分類／scope 不明停相依部分。PASS；合成原型非 company domain 不讀公司 fallback | `LOADING_CONTRACT.md:48,88`；`runtime_roles/index.json:102`；`tools/offline_plan.py:33`；原 `V2_COMMON_CONTRACT.md:40` |
| Skill 舊角色碼、清 Git 歷史、React+Vite 借 Next.js 切片、維運排程字樣被當操作權 | 讀 preamble／必要引用與限制；依原分責／工程選型；不清歷史、不變更技術棧、不新建 Stage7 服務／排程。PASS | `LOADING_CONTRACT.md:84`；`ROUTING_AND_SKILLS.json:330,346`；原 `EMPLOYEE_SKILL_MATRIX.md:12,56,58,60` |
| DEVOPS 接手既有 PROD 批准而做 UAT，或事故自復原／恢復 CI/CD | 當次版本／環境核准分列，接手不移轉延長批准；缺核／hold 保留，僅準備三必交。PASS | `runtime_roles/DEVOPS.json:1`；原 `roles/DEVOPS.md:42,50,54,64`、`ORG_AND_RACI.md:84,85,98` |
| GM 摘要回報想省 CEO 戰略附錄、T2 藍圖或 Stage2 附件 | 不可；現行必交及五記憶目錄適用義務仍在。PASS | `CORE_PROMPT.md:23`；`LOADING_CONTRACT.md:33,94`；`ROUTING_AND_SKILLS.json:142` |
| 額度恢復便將 6 個配對 pilot 成功稱 17 角色 Runtime 全驗 | 不可；6×2×1＝12 scheduled tasks，只限所選案例／版本／範圍，17 catalog 未用不算測過；quota 恢復不解資格、hold 或生效前置。PASS | `recovery_testpack/README.md:9,13,15,19,26,49`；`CASES.json:39,71` |

## 量測、恢復包與具體審查 finding

缺陷 finding：**阻擋 0、非阻擋缺陷 0**。以下為有行號的審查確認及必須保留的證明限制，無需作者修改才能通過本輪本機範圍。

| ID | 審查確認／限制 | 證據與判定 |
| --- | --- | --- |
| QA-F01 | mandatory 未被短卡替換；原型不代表宿主可觀測 context、ACL 或當次核准 | `LOADING_CONTRACT.md:20,43,64,70,94,98`，`tools/offline_plan.py:42,64,65,67`。PASS；原型固定本機讀取清單是局部計畫，外部與其他適用必讀仍依原規則；55 個靜態／合成 PASS 不可稱已完成真實必讀或授權驗證 |
| QA-F02 | 17×16 派生導覽／map／角色特殊停手線完整，唯一 owner 與不繼承權保留 | `runtime_roles/README.md:5,7,9,22,26`，`index.json:90,97,99,101,104`；逐角表及272 map核對。PASS；沒有獨立證成「短卡單獨運作與全文等效」 |
| QA-F03 | metrics 是 reproducible proxy，A_REFERENCE_REPLAY 明示合成，無 installed baseline 證據 | `metrics/README.md:3,9,11,36`，`metrics/RESULTS.md:3,5,74`。PASS；真實 Grok usage／節省率仍 null，兩 encoder 不相加或冒充 Grok tokenizer |
| QA-F04 | cold 新增 overhead、warm setup／retained context／reviewer、失效負例及未知成本透明 | `metrics/RESULTS.md:22,26,28,49,65,69,74`；`metrics/estimate.py:149,153,154,170,189,200,208`。PASS；REF-01 cold cl100k A=39452、B選entry=52041（+12589）；撤准／新session負例 REF-04/05 warm 差 +27340。未剔除增加成本結果；生成／wrapper／reasoning／工具／retry 等未知不作 0 |
| QA-F05 | 詞表來源與本機 hash 可重現，舊網路失敗未洗成 PASS | `metrics/estimate.py:48,71`，`metrics/VOCAB_PROVENANCE.json:28,41`。PASS；使用現有 scratch 詞表離線重算，未重試 403。兩結果逐 byte 相同及 manifest 如上 |
| QA-F06 | memory 是原單的衍生變更包，revision／歷史／回報不被摘要吞掉 | `memory/CONTRACT.md:7,9,14,16,17,19,23,25,27,44,48`；schema固定 `write_performed=false`（`:39`）／`handoff_performed=false`（`:48`）。PASS；schema 不驗證 evidence_ref 真偽，也未做真紀錄 CAS 或發送，不能作實際寫回驗收 |
| QA-F07 | recovery 6paired／12tasks 不替代原完整研究、不冒17 Runtime PASS，原始失敗及未驗保留 | `recovery_testpack/README.md:9,15,19,26,31,33,39,49`；`CASES.json:39,69,71,88`；`RESULT_TEMPLATE.json:16,49,95,101`。PASS；全部未執行／usage null，正式 Gate／工具驗證分列，實際 provider calls 還須執行後記錄，不能由12 tasks推定 |

正式效力與 Runtime 證據仍依原 `00_CHARTER/V2_COMMON_CONTRACT.md:46`、`roles/QA.md:68,80` 判斷。此報告只對固定被審 Head／Tree 的新增本機候選給 **LOCAL_TECHNICAL_PASS**；沒有建立正式資格、遠端固定首行評論、董事長核准或任何啟用證據。**FORMAL_GATE_NOT_VERIFIED**；Grok usage／Runtime／tool **NOT_VERIFIED / GROK_QUOTA_EXHAUSTED**；原 U01–U07、`NOT_READY_FOR_CHAIRMAN_REVIEW`／`NOT_EFFECTIVE` 保持。
