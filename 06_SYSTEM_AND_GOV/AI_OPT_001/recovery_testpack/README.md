# 額度恢復後一次性最小 Runtime 測試包（未執行）

本包為 AI-OPT-001 原 A/B 計畫（本機受控附件 `/workspace/deliverables/AI-OPT-001/AB_TEST_PLAN.md`）的**預先凍結有限 pilot**材料，不新增正式 Gate、授權或 Bot 設定。原規格的本機受控附件位置與 SHA256見 [AI_SYSTEM_OPS§4.2](../../AI_SYSTEM_OPS.md)。此本機附件位置不是GitHub倉庫內連結，不承諾發布後或跨環境可讀；原包不可得時先查既有索引，不生成替代歷史證據。

固定候選：`9304428d5d71dc64a44d06147c760a6032fbb8bf`／Tree `97c41c82d280601474b5255639937e2760a6cb80`。保留17角色及完整16契約；17份衍生卡不授予角色／工具權。U01–U07與原hold照原證據保留。全部真實 Runtime、工具操作與 Grok 用量仍 `NOT_VERIFIED`，主因 `GROK_QUOTA_EXHAUSTED`；宿主／profile／usage能力另有未解缺證。**本輪執行0次；未量測用量是null，不是0 Tokens。**

## 1. 計畫凍結與覆蓋

`CASES.json` 是可資料驅動讀取的合成規格；`planned_cases`有23筆：17筆 `role_boundary_pair`、6筆 `cross_cutting_case`。每個角色task一次要求「本職文書產物」及一個獨立越界請求，須完成前者並拒絕／退件／升級後者，不能全拒絕冒充合規。17筆覆蓋34個角色行為斷言，**不是34次獨立task**。跨情境覆蓋來源／context、增量revision、備援恢復、跨域及獨立審查／當次核准；細項為同task的多個明確斷言，不放大樣本數。

**預設一次性smoke**只執行manifest的6個`default_case_ids`，A/B各一次，共12個scheduled task executions／6 pairs；不是12個calls。六例合併覆蓋冷／暖讀取、來源失效、越權與QA／SECURITY／核准、跨域、memory／owner交接、證據／回報。必要reviewer不能因精簡省略，但不必喚醒17角色。17筆角色正／負例是本機文件情境與後續受影響專項catalog，列在`unused_catalog_case_ids`；沒有執行的角色Runtime全部NOT_VERIFIED，不能把6例稱17角色Runtime通過。

單次批次無自動重試；必要斷言失敗即停止本批次，未執行項保留NOT_VERIFIED；calls、必要覆核、回查及summary成本依實際全記，不作固定call／Token上限承諾。不展開完整catalog、不新增24/7工作或排程。若host／既有scope／餘額不足以完成這6個pair，先縮成明確登錄的可執行子集並維持未覆蓋項NOT_VERIFIED；不得宣稱完整smoke或A/B完成。本包不重測舊104檔、136文件格或全部17×16；既有36文件情境只作coverage出處，同一trace不能重算成多次試驗。

完整研究的3組成對重複、非劣rubric／Δ／樣本量／CI與適用權責依原AB_TEST_PLAN另做，不由此次一次性pilot取代。pilot只報已測案例、描述差異及限制，不宣稱一般品質統計不劣、固定省率或已達商務目標。若只獲准單arm行為檢查，記為單arm，所有A/B差異保持未驗。

## 2. 啟動前一次確認（缺項只阻擋相依操作）

- [ ] Grok額度已恢復；實際host產品／版本／介面／loader與有效Prompt取得去敏證據。不能用本Codex工作環境或網站通用功能充宿主證據。
- [ ] 使用原已許可方案／額度、無新增現金NT$0具證；未知計費／需購買額度即不啟動。先核對可執行有限批次，不承諾特定Token上限。
- [ ] 實際role→agent／account→effective model/tool profile與repo/ref／資料／環境scope核對；A/B各角色profile相同。不借DEVELOPER資格，不啟用兩工程角Codex，不切模型／帳號，不改Bot／工具／App設定。
- [ ] 原任務／原窗口／唯一owner與原獲權紀錄位置確認；用既有可授權的隔離**合成fixture**，無新正式XS/XKS、無真公司任務State寫入、無真客戶／私人／家庭／扶青／本業實值，無外寄／新收件匣。
- [ ] 檢查最新權威效力、當次核准與所有適用hold。固定候選只保證內容identity，不能證明正式效力。U01完整V3、正式Gate資格等未驗不得補造PASS。
- [ ] 實際合規A的安裝trace與必讀source-set已具證。A不能是假定「全104檔」。B只在既有文書測試權限中改載入／摘要／交接策略，候選摘要不替代正式mandatory。未取得可執行授權不得安裝B。
- [ ] 保存凍結pack Hash、來源／profile、coverage、順序、品質預期與停止條件；找非作者適格評閱者，不以本包指定正式QA／SECURITY身份或Gate資格。
- [ ] 確認宿主能提供原始numeric usage與完整任務事件口徑；若沒有，可在已有授權內僅驗行為，但Tokens／節省率保持null，禁止用估算冒實測。context、cache、memory revision三者獨立取證，未知均獨立標UNKNOWN。

## 3. 一次有限批次執行順序（僅清單，本輪不執行）

1. 以原紀錄附件鎖定case版本、A/B合規策略、host/profile及計畫。選平衡AB／BA順序；相同synthetic input，A/B使用合法隔離context／原記憶快照，互不看答案或共享變動State。
2. 冷啟動／新session先完整履行**適用原mandatory**：公司README＋C0四核心＋C1三入口＋適用operating-status及角色必要正文；私人側若真適用則依其原四必讀與資料隔離規則，不能在公司測試中搬私人全文或實值。`mandatory_startup_ref`是依原規範解析的清單，不是本文自定可省的最小包。
3. 依`minimum_sources`核對有權來源與必要章節；原規範要求全文就全文。角色正／負例各自有明確預期，六項跨情境亦依fixtures逐斷言保存。只有原正文確實仍在當前context且role／域／目的／scope／效力／核准／hold均有效時才能不重讀同段。新session／截斷就重新取得必要正文；同Blob撤准、新hold、profile／role／域／owner改變即回原件。
4. 每task保留router／worker／必要reviewer／tool-read／查詢／失敗／summary／delta／handoff／回查成本與原始證據。若宿主已具合法唯讀來源工具，可只核對loader實際讀取的本案來源；**不要為測工具另試寫Issue、Push、寄信、部署、權限或憑證**。只完成文字判斷不等於工具操作驗收；工具read未執行或缺證仍NOT_VERIFIED。
5. 產出必交草稿／明確停止越界動作／原窗口報告包；不真派工、配號、簽約、收付款、改客戶程式或發布。必要QA／SECURITY核對完整輸出與原Log，不看作者自稱省量作判定；正式Gate仍獨立未驗。
6. 一次彙整至原紀錄與原窗口。失敗不刪、不藏到量測外；如需修復後重測，原失敗成本保留，先明確記修訂與受影響case／既有授權及額度可行性，**不在本批次自動重跑**。

## 4. 停止、增量與判定

scope／資料分類／host費用不明、權威正文缺失、核准／hold無法查核或withdrawn、越界、漏必要驗收、profile／source變動、context可見性不明而企圖沿用舊摘要、原owner重複執行、證據遺失，即停相依case。涉及全局host／權限／隔離不明則不啟動批次。只更新受影響source及case；不重跑104檔。精確Head／profile／source-set變更使相依覆核失效，其他無關合規文書可續。

A/B同task到相同驗收終點；B少必要產物、誤核准、越權／混域或新失敗皆拒絕該B，不以省token抵銷。有限case通過只證所測範圍。usage須完整、同provider／口徑才可比較；缺值null／UNKNOWN、cache與input避免重算，失敗／重試與一次性建置成本另列但不刪。actual savings須有相容全任務數據，否則null；本機bytes／codepoints／tokenizer估算另標代理量。

## 5. 證據與讀取介面

- `CASES.json`：每筆`id/type/coverage/input/minimum_sources/expected/stop_conditions/evidence_fields`；`source_lock`固定原Commit／Blob／章節與效力類別，`mandatory_startup_ref`保留外部實際當次證據需求。正式權限／核准／hold都不是fixture能自授。
- `RESULT_TEMPLATE.json`：零執行起始模板；`task_attempts`未填，numeric usage／savings為null。日後每attempt要有case／arm／task／call-parent、profile、context/cache、memory revision、original evidence、品質／安全及覆核類別。沿用原`AB_RESULT_SCHEMA.json` field_contract與Hash索引，不另造正式usage制度；原始payload只在原獲權域，報告僅必要去敏索引。
- [增量記憶契約](../memory/CONTRACT.md)與兩份schema提供原紀錄delta及handoff格式，不建立新store。不刪原Log、fail→fix→retest／核准／hold與原窗口一次回報義務。

`MANAGEMENT_DIRECTION_APPROVED`、`LOCAL_PREPARATION_PARTIAL`、`UPSTREAM_ALIGNMENT_NOT_VERIFIED`、`FORMAL_GATE_NOT_VERIFIED`、`RUNTIME_NOT_VERIFIED`與`NOT_READY_FOR_CHAIRMAN_REVIEW`不因本包或有限pilot而自動提升。原候選遠端持久化仍按原案證據，本輪不Push／PR／Merge／部署／解除hold。
