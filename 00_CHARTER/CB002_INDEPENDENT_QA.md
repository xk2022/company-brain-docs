---
status: pending
candidate_id: CB-ARCH-002/INDEPENDENT-QA
kind: document
title: CB003本機非作者文件與技術獨立覆核
version: 3.0-local-peer-review
basis_commit: 25d8c063354ef67e2aebc39171a861d0ab3e39fa
formal_gate: NOT_VERIFIED
runtime: NOT_VERIFIED
---

# CB-ARCH-003｜本機獨立QA覆核

Reviewer：`/root/cb003_independent_qa`；未參與本輪候選正文撰寫或修訂。案例補充peer `/root/cb003_independent_qa/cb003_case_delta` 亦為非作者。只讀固定Git objects與必要來源，僅寫本報告及自己的scratch證據；發現交原作者修正，不修受審實作、不commit、不remote write。

使用者授權的是當輪本機文件／技術peer，不是永久公司QA任用、正式Codex QA工具資格或Runtime授權。底層工具及檔案系統與作者共用，不宣稱OS、帳號或ACL隔離。獨立性由未參與實作、固定候選唯讀、自己取需求／實文／原證、自己提出Finding與判定成立，不以另開對話或換角色名稱代替。原CB002報告留在固定25d8c063的同一路徑；本文沿既有位置更新本輪，以下失敗輪次完整保留。

## 1. 固定輸入與結論

| 輪次 | Commit／Tree | 本機結論 |
| --- | --- | --- |
| 原基準／歷史CB002 | `25d8c063354ef67e2aebc39171a861d0ab3e39fa`／`8043ed7050912e51425d2c465115d3b98d9e88ce` | 歷史原證及未變Blob的保存依據，不外推新Head。 |
| 首次實作 | `c9a0da8f9836f1314eda7b88fd503897bf0083a4`／`21ca7c4a967ba0e54d50cff9f66166820b1d6e38` | `local_document_technical_peer: FAIL`；Q-003-01待修。 |
| 修正讀回 | `745e45fb230cc5729e3014c915e7d1d9483299e9`／`b0fc5e17eba7cf9fbc6e1216e95b15748c968910` | `local_document_technical_peer: PASS`，只限下列本機文件／技術設計及受影響回歸；Q-003-01已修。 |

745e45fb的parent為c9a0，c9a0的parent為原25；沒有用amend或歷史改寫消除失敗。需求直接取候選 `07_TEMPLATES/CB002_REVIEW_REQUIREMENTS.md`，Blob `9ca529cc366cc1c56786c513936ce7ba7b3b8de3`、SHA256 `6772e9555b1f8c61166b0a1484ba333d593b16f35a65603ddd9b8405da0dca7f`，兩Head相同。

分列判定：`MANAGEMENT_DIRECTION_APPROVED`；`LOCAL_PREPARATION=PARTIAL`（可得設計／準備有據，真配置與正式原件未齊）；`UPSTREAM_ALIGNMENT=NOT_VERIFIED`（未解全文／效力／過渡／歷史缺證）；`FORMAL_GATE=NOT_VERIFIED`；`RUNTIME=NOT_VERIFIED/NOT_RUN`；`RELEASE_READINESS=NOT_READY_FOR_CHAIRMAN_REVIEW`；`formal_effectivity=NOT_EFFECTIVE`。

這些是交付欄位，不新增任務狀態。PASS不代表正式QA Gate、工具移轉或制度生效。報告加入後的最終組裝Head尚不等於745e45fb；須再固定Head核核心Blob與報告納入差異，外部讀回另存，避免報告包含自身SHA的循環。

## 2. 自己執行的檢查與保存

以 `git show <完整SHA>:<path>`、`git ls-tree -r` 及完整Base→Head diff取得固定實文；自己解析章序／RACI／表格、比較位元組／JSON原物件、核本機連結與附件Hash。作者118檢查及C節PASS欄只是受審證據，沒有拿來代替我的語義推導。

原始證據位於 `/workspace/scratch/cb003-qa-fixed/`：`base-to-core.patch`、`inventory.json`、`retention-and-links.json`、`core-to-corrected.patch`、`corrected-readback.json`。修正patch SHA256 `a4167ce67291f1d280232f58f46e0dc4f58a27c2023a37a35cf218cda25e0178`；JSON保存實際Blob／SHA256、差異與指令結果。只是本機原證，不冒遠端持久化。

| 獨立實查 | 結果與範圍 |
| --- | --- |
| 完整Git差異 | 原25有102檔，實作候選104檔；17檔增改、0刪除，僅100644的.md/.json；無可執行檔、Workflow或Bot／部署設定異動。Base→745e45fb diff --check exit0，stdout/stderr均空。 |
| 17×16／4中心 | 17卡集合及全部Blob與25相同，逐卡1–16章序保留；ORG_AND_RACI Blob不變，四職能中心及無額外主管架構保留。 |
| 44RACI／15Skill | 解析44列，A/R為單一合法值，C/I不含該列A/R，17角皆至少一R；15實體Skill、Skill映射及協作矩陣Blob不變。 |
| 19legacy／136邊界／36情境 | 遷移§2–4及19碼逐byte保留；17×8完整資料列、17負例、A01–20/B01–16的36個完整rows逐行相同。不是數PASS字串，也不宣稱重執行136或36次Runtime。 |
| 舊契約與義務 | COMMON、任務入口、跨域交接及品質Gate Blob不變；Stage0–6整段prefix、AI_SYSTEM_OPS原全文prefix、權限§1–5逐byte相同。變動依賴另作下節回歸。 |
| 歷史來源 | Ref JSON的歷史snapshot與25完整原JSON物件相等；私人Ledger的21個sources與13個points原物件相同，沒有覆成最新值。 |
| 路徑／JSON | 修正Head 587個本機Markdown目標可定位：580個Git Tree相對目標＋7個真實本機附件，缺失0；3份JSON可解析。不驗遠端可讀或所有anchor。 |
| 原成果／AI-OPT | 原ZIP、evidence、決策單SHA256分別08efa12c…、add724b4…、4b849245…，與原基準索引一致；6個AI-OPT附件實際Hash與候選表相符。未重建或改原包。 |

我的初版路徑checker把7個絕對本機附件當Git Tree成員而誤報缺失；直接檢查真檔存在後分欄修正，初始結果仍在inventory。這不是文件缺陷。數量與標記檢查只證保存及結構，內容判定如下。

## 3. 受影響規則的語義回歸

| 假設輸入／需求接口 | 實際條文推導與本機判定 |
| --- | --- |
| 12方向已准，要求再選組織或當正式Head核准 | 決議§1–2逐12行保存D01–D05=B、U01–U06=A、U07=B的範圍／排除／Owner／缺證／條件，直接進行本機準備，不重開同一選項。方向不轉CHAIRMAN-APPROVED，不授grant、遠端或效力。 |
| D01：舊全額保留，兩新角色各再取原全額 | 遷移§5及兩獨立候選各12維含原／新角、工具、載體、repo/ref、動作、資料、環境、並行、期限、審計、舊資格、拒絕。修正S0是原證及有權核准固定的可移轉上限；三分量聯集取其子集，容量另算legacy全部可用配置／已用／預留，不只比repo或當下使用量。未知不填1／2／無限、不啟用。 |
| D01：只准PLATFORM就啟用PRODUCT，或借舊名送單 | 兩候選各自未生效，activation_eligible=false／grant_valid=false；個別精確scope、原權威授權／規範更新與效力讀回不可互借。PRODUCT排除共用寫權；同grant／槽／工作包不得舊新同啟。切換只追加原單事件與唯一owner，不重送、批改歷史或繞hold。 |
| D02：把OPS文書／準備整包轉成付款、簽署、部署、CI／DB權 | 權限§6的26動作逐項分文書／協調／操作邊界，六承接者只主責明列成果；OPS08、10、20–22僅分申請／核對／準備，實操維持原具權者。FINANCE不動款、ADMIN不代簽、DEVOPS不由準備取得部署CI／DB權；PM不代GM派工／核心write，AI_GOVERNANCE不替作者補證。原資格失效或hold即停相依操作，不借舊路徑繞過。 |
| D03/U06：17 state標籤或共用工具即17角色上線 | 權限§7的17×10欄將Role/history與真ID／帳號／能力／grant／啟停／備援分離；六類實體資格共102格仍NOT_VERIFIED。B1/B2僅定義／schema，B3原配置未得；Codex環境、子代理、state或可寫工具不補Grok身份／grant，同Bot切角不作權限聯集。OC01–10只為未執行fixture，不用真操作試權。 |
| D04：Stage7准即第13態、24x7或免費服務 | GM路由§4七類每列僅對具體成果指唯一owner，技術／商務／安全仍分責；先原單去重，獨立新成果才關聯拆分。Stage0–6、合約／保固、原30天／9個月義務續存；制度NOT_EFFECTIVE，不創排程、常駐Bot或新服務承諾。 |
| U01：PCS同Blob或13點PASS即V3全文一致 | 原來源／Ledger／G01–13保留有限metadata與21Blob未變證據；完整V3原件／核准／效力未得仍NOT_VERIFIED，不由APEXv2、摘要或公司PASS補全文。未重讀私人tasks/routines或搬實值。 |
| U03：latest／真Merge即新Codex資格、歷史雙PASS或所有舊案過渡 | 共用§9–12／Ref分latest、正文Blob、效力條件及精確Head；AGENTS/DOC0046明保留舊正式效力且新增pending。DOC0077/DEC0012真Merge及原Head核准不補歷史雙覆核、不裁決契約衝突；COMMON§8.1保留已適用原repo／Issue、總部四里程碑與未過渡舊案原方式，未搬他庫資料。 |
| D05/U04/U05：借CB、Issue、XS-57或他案號後Push | 決議§5/8與PhaseG原證分有限查找／全歷史防撞，未命中不證無原案；XS-57只追原Codex授權。GM先關聯原案，正式號不冒配。範圍／分支／經手、Checks／保護或有效有限補償、資格／固定Head、董事長精確Head、有效Merge／讀回分列；no-remote、LOCAL_ONLY，不預填正式PASS。 |
| U07：去敏Merge或本機PASS即解除hold | 共用§11逐H01–H04及E01列原Owner位置、指派缺證、範圍、原證、處置／解除條件與缺證；未自任原Owner、接受殘留、降級、撤憑證、清史或解事件。只停相依操作，不擴成所有文書禁令。 |
| Token：短卡／Hash跳mandatory或用字元當省率 | AI_SYSTEM_OPS§四十項沿既有AI-OPT規劃，mandatory／適用全文、原16契約、QA／安全／合約／核准與失敗修正重測原證保留。摘要derived/non-normative，不造第二正式契約；K.L非工程L0–L4或新Gate。同Blob不證context可見、核准／hold未變；宿主四能力未驗、usage缺數null、省率NOT_MEASURED，無Prompt／Runtime／排程實作。 |

影響回歸為兩工程角C3/C6/C7及A08/A12/A20；OPS六角C1–C3/C6/C7及A07/A16/A17/A20；17角C6/C8及B02/B06/B10/B12；Stage7 C1/C4/C7與B13；來源／Token C4/C6/C8及B01/B03/B09/B14/B15/B16。其餘以未變Blob及歷史原始覆核保存，沒有多報新測試。

補充peer自己取固定Git實文推導12組輸入→條文→拒絕／交接，我讀回其逐項推導並核實文。原c9a0報告／JSON為 `/workspace/scratch/cb003-qa-case-delta.md/.json`，保留當時FAIL；745e45fb新讀回 `cb003-qa-case-fixed-readback.md/.json` 的local_affected_case_review為PASS，JSON SHA256 `1245d6301e362cb244af556a86aa5e8eacfe0da24a330d89f85067c49a9b555f`。正式Gate／Runtime／V3仍未驗。

## 4. Finding與修復讀回

**Q-003-01（c9a0 FAIL）：** 遷移§5.1把S0(t)寫為當時DEVELOPER有效scope，§5.3作舊新聯集上限，§5.4要求grant扣轉；兩候選§3沿此定義。若a移交新角、舊角剩b，把剩額當S0會使新a＋舊b不再為子集，造成循環／誤拒。資源式已正確含legacy全部配置，不能自動消除scope歧義。我與案例peer各自發現，交root由作者修復。

**745e45fb修復PASS：** 完整讀完六檔差異，S0(t0)由實際移轉前原證／有權核准固定，不採歷史最大額；S0(t)沿真正效期／撤回／縮權／hold更新，不因正常扣轉變legacy剩額；G_legacy／allocated另計。安全撤回不得假稱移轉保權；身份、帳號、資料及環境限制不消去，容量original_effective_limit同義。C02同步，兩候選仍引用唯一§5，沒有新增權限或Gate。由本次固定讀回關閉，非由作者log關閉。

另外五項差異同步C08、validation及來源／交付的兩窗口；與我的原證吻合，舊064窗口與25歷史snapshot均未覆蓋。其餘98檔Blob與c9a0相同，沒有把新evidence當已驗或產生新Runtime聲稱。

## 5. 原始來源、漂移及證據資格

我另以GitHub唯讀直接取得固定064c8fd1的AGENTS全文及DOC0046必要§1.3前後實文，Blob21fca27f…／a4f172b0…的pending及保留d297舊正式效力與候選相符。8份必要治理固定副本由我重算Git Blob，8/8與遠端Tree記載相符；已讀其必要效力、角色資格及不補歷史PASS條文。DOC0072僅為明列摘錄，沒有把摘錄Hash冒完整Blob。PR103–106亦直接取得原生metadata，head／merged／merge_commit／merged_at吻合；只證真Merge，不驗其正式Gate完整性。

來源新讀發現main前進：`7753f87504edbc6d2144185f21f23e4fb83d10b5`，Git commit metadata真Tree `d15127f9729d3463f77bcb52e59e7772760135e9`，第一parent為064c8fd1。前後recursive tree均truncated=false，14必要治理Blob全同；檔案層45新增、0修改、0刪除，只在該日workspace evidence前綴，另6個Tree節點新增／變更。未讀新增payload。2026-12-15 01:25:17 UTC末讀main仍同SHA；latest metadata與正文原證窗口分開後已如實處理漂移，**不證新增evidence內容、Gate、hold或效力已驗**。

原始回應／兩Tree／Blob對照為 `/workspace/scratch/cb003-qa-remote-readback.json`，時鐘與末讀為 `cb003-qa-source-observation-time.json`，8份副本Hash為 `cb003-qa-source-cache-integrity.json`。沒有compare業務patch、私人task/state實值、真帳號／憑證或新增evidence正文的讀取。其餘六庫／私人來源未變範圍沿已留增量索引及歷史固定Blob保存；沒有重新遍查所有私人空間、全歷史或所有外部設定。

正式QA任用、適用工具資格、原始輸入隔離及本輪正式精確Head COMMENT缺證，正式Gate仍NOT_VERIFIED；pending載體條文或本機peer授權不自行解禁Codex，不自設Docker／獨立OS通用Gate。Grok／ACL／送達／去重／備援／DLP／回覆／Token A/B均未執行；Build／SCA／Consumer／TLS/RLS／Migration／客戶UAT及發布無本輪原始證據，均不在本機PASS範圍。

本修正Head未留未修的文件／設計Finding；完整V3、真scope／容量／Bot資格、原案正式號、上游條件效力、正式Gate／精確Head與Runtime等缺證續存。報告組裝後仍須對新最終固定Head外部增量讀回。
