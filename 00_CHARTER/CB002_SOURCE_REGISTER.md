---
status: pending
candidate_id: CB-ARCH-002/SOURCES
kind: document
title: CB002固定來源及效力登錄
version: 3.0-readiness-candidate
revision_task: CB-ARCH-003
basis_commit: 25d8c063354ef67e2aebc39171a861d0ab3e39fa
---

# 固定來源及效力登錄

**CB-ARCH-003 延續同一來源登錄。** 下列 CB002 起點／六庫表及覆核期間漂移為保留的歷史觀測；本輪起點是 `25d8c063354ef67e2aebc39171a861d0ab3e39fa`／Tree `8043ed7050912e51425d2c465115d3b98d9e88ce`。CB003 私人側最新增量見本檔末節；其餘上游本輪 Ref 及適用差異由既有機讀 Ref 清單及共用治理對齊報告集中維護，不以此歷史表冒稱本輪已重讀全部正文。

本輪起點是公司本機候選Commit `62e115833d0cbf47721bc999f78fb201fa827cae`／Tree `3c884711dd06635fc90752c94dbd71f6d061cac9`；公司遠端main不是本機候選Head。重新以GitHub connector讀各庫main、適用PR與必要治理原文；不修改其他庫或任何遠端。固定Ref機讀證據見 [來源Ref清單](CB002_REMOTE_SOURCE_REFS.json)。原CB001來源及報告保留作歷史，不以舊Head評閱套新Head。

| Repository | 本輪main Commit | 真Tree | 適用候選 |
| --- | --- | --- | --- |
| xk2022/company-brain-docs | `3aaa89181347a59e90df83c40074af53b1327930` | `d687fac9b3dd083fdce524ab958453b0819f9028` | PR32 @ `fd7ea86e02341647a01c6762d50e25440a2cedda` |
| xk2022/personal-chief-of-staff | `61a9c99f279882eee8c10d3a359fbd47a526294d` | `b89247206b8c23e87aefd57405dd43531865f42a` | 未見open PR；不等於沒有保存分支 |
| xk2022/xplore-kaleidoscope | `d29780231e9a497edd69f0d1bc73e33a69ed84bc` | `248bdf29d73420d91c006745cc94e3d6c817eee6` | PR105 @ `5ddbad416c532513c452b44611a8c1538b537746`, PR104 @ `ad54cd166ccfbf86b6e40ebe941230531516b12a`, PR103 @ `70b580090ef21a49b9b569c19afd51f67e3cc9a0` |
| xk2022/xk-base | `0ad3599daea29bba2dcc1a2bfb3ef1e993ff9092` | `066d731d51b3da66b23a3a080d71c50103090cc1` | 未見open PR；不等於沒有保存分支 |
| xk2022/xk-upms | `012c17ae72061b51bc6af3e9dce2df8792db4244` | `6429702e1da9557f670d8b7e36691c5bd0dd9c88` | 未見open PR；不等於沒有保存分支 |
| xk2022/xk-adm | `5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a` | `fd6e8b8e280b0526cf7f0bf1100b39c1399e9529` | 未見open PR；不等於沒有保存分支 |

## 狀態、來源可信度及缺口

1. 正式公司權威依xplore適用confirmed規範、有效董事長決議及真實生效條件；私人規範不升為公司上位法。只用文件位於main／status標籤／已合併事實其中一項，不足判定全部適用Gate或Runtime已完成。
2. 私人main、21可見branches、24筆all PR（無open）及必要原文重新讀取；另兩次default-branch code search V3.0／Work Mode為0。可見來源未找到可固定SHA的V3.0已核准候選，狀態 `NOT_FOUND_IN_OBSERVED_REFS`，不推斷未提供的私人空間不存在。
3. 私人APEX v2 Approved制度草案與整體Active不同；README明示保留設計且未啟用。Draft事件協議、v2 Gate與擬議目錄不可覆蓋現行共用權限。PCS自驗／抽查不移植取代公司獨立品質與安全Gate。
4. 本次CB-ARCH-002列明13項治理需求，是本機公司候選修復依據；G09完整六分法、G11 Work Mode統一入口不是本輪查得的私人正式逐項條文，不假冒私人V3核准／SHA。來源狀態與文件實作分欄。
5. xplore PR103、104、105及company PR32均仍open未合併；PR104限案例外不移用，本案不以PR105候選自驗授權。SEC104-001及三庫HIGH、法律／契約／分發／發布hold保留，本輪不處置、不搬受限實值。
6. DOC0077本文殘留draft／待核文字，PR102實際已Merge `66486f1ffdff140e97d9d7d5ed4a0035adc83466`（Head `30eeedcd81310c523dacf1ef5beec188d6e7cfad`）；AGENTS§2第7點已納入四里程碑／原repo及原主Issue分工。按原案適用與過渡證據分流，不以本輪補認全部歷史Gate或全案過渡；未知適用由GM查原紀錄，不新增審批Gate。
7. company本輪不Push／PR／Merge是明確交辦限制，優先於一般安全保存持續授權；並非日常所有doc都要重新請示。無正式XS／XKS配號不阻礙已授權本機工作，也不能冒配或實際改其他庫工單。

## 原文核對界限

私人已讀21份原文的Commit／Blob、行號及13點來源只保留去敏條文摘要與索引，見 [來源Ledger](CB002_PRIVATE_GOVERNANCE_SOURCES.json) 及 [追溯矩陣](CB002_GOVERNANCE_TRACEABILITY.md)。原blob SHA是遠端原文證據；scratch去敏副本不冒稱與原blob位元組相同，不整包提交私人原文。公司沒有帶入私人帳號、親友姓名或個人日期。

各共用庫正式／工程分支與本輪重讀明細見 [共用治理對齊](../05_DELIVERY_AND_QUALITY/CB002_SHARED_GOVERNANCE_ALIGNMENT.md)；其README與文件計畫不代表工程已驗收。公司法典recursive tree無AGENTS.md；依原正式工程指標引用xplore AGENTS，未自建覆蓋規範。

新文件沿用candidate_id，不冒正式XK-DOC號；完整歷史配號掃描未執行。source_ref及候選Head有變即做受影響增量核對，不因版本差異重建組織或平行任務。

## 覆核期間候選來源漂移

獨立QA重新讀回後，PR104由初讀 `26c03e0e5ea21a61899e4f03b2ffe54a8cfa02ae` 更新為 `ad54cd166ccfbf86b6e40ebe941230531516b12a`（Tree `0e79d64d10a08ff0cab90471ef311b4045f6b65d`）；PR105由初讀 `63842b22299fa0dd6926aaa30b31b676a5d39b05` 更新為 `5ddbad416c532513c452b44611a8c1538b537746`（Tree `ab206b79ae68adfae16b3c1f5e116b9e19306927`）。兩PR均open／draft／未merge；新版不因本次重讀變成正式規範。原觀測及最新Ref同時保留於機讀清單；最新候選增量與適用界限見共用治理對齊報告的漂移節。沒有將先前Head上的覆核套新Head。

## CB-ARCH-003 私人治理來源增量核對

核對時間：`2026-12-15 01:07:25 UTC`。董事長於本次 CB-ARCH-003 正式交辦核准 U01-A 與既有 13 點增量對齊方向；這是取得原件／本機補證路線的管理核准，不是私人 V3 原件、正式 PR Head 核准或任何工具／載體啟用依據。

| 核對範圍 | CB002 固定來源 → 本輪新讀 | 增量處理及證據界線 |
| --- | --- | --- |
| personal-chief-of-staff main／Tree | `61a9c99f279882eee8c10d3a359fbd47a526294d`／`b89247206b8c23e87aefd57405dd43531865f42a` → 相同 Commit／Tree | 新讀 branch metadata 與完整 recursive tree（73 blobs，truncated=false）；未變更，不製造新版本差異 |
| 原 Ledger 21 份必要治理來源 | 21／21 路徑與 Blob 完全相同；新增／變更／遺失 0 | 本輪新增遠端正文讀取 0，沿用已固定原文行號／摘要；原始 Blob 證據與去敏副本仍分開 |
| 可見 branches | 21 → 21；逐 name／head SHA 增量 0 | 無新可見候選分支；此為 metadata 範圍，不證其他私人空間不存在原件 |
| all PR metadata | 24 → 24，open 0；逐 number／title／state／merged_at／head／head_ref 增量 0 | 最新仍 PR24 已合併至固定 main；不重讀未變 PR 正文，不以 closed 或 main 一項推導整體 Active／Runtime |
| 13 點公司治理追溯 | 原 G01–G13 來源映射保留；本輪來源變動影響 0 | 更新同一追溯表的 CB003 增量欄；原 document PASS 只保留已驗範圍，最終新 Head 由本輪必要回歸／獨立覆核另判 |
| V3 完整已核准原件 | 仍 `NOT_FOUND_IN_OBSERVED_REFS`；U01=`NOT_VERIFIED` | 未取得完整版本、核准及適用效力；APEX v2、歷史摘要、本次 12 項管理方向及 13 點文件 PASS 均不代替 V3 全文一致性證據 |

這是針對原來源的版本感知增量核對，沒有重建組織、平行 Ledger 或第二個營運看板。可見來源未變，故本輪沒有私人正文變更需要公司條款修復；無實際證據的 Work Mode／載體／ACL／Runtime 仍待驗。遇到未提供原件或無權存取時分列缺證，其他已授權文書工作繼續。

`state/bots/README.md` Blob 仍為 `5d7426b19f09c19e0fb8540cf49124970bc18ee3`（L3–5、L28–44）。它是 schema／名冊／狀態投影，17 個 state 標籤不是公司 17 角色的實際 Bot 啟用證據；無法由其推導真 Bot ID、帳號域、工具動作、有效 scope 或備援資格。本輪未讀 state JSON 的 tasks／routines 值，也未將本次 Codex 工具／子代理當作 Grok 載體。

本輪增量收據保存在同一 [私人來源 Ledger](CB002_PRIVATE_GOVERNANCE_SOURCES.json) 的 `incremental_verifications`，13 點實作及本輪判定見 [原治理追溯矩陣](CB002_GOVERNANCE_TRACEABILITY.md)。U01-A 的後續主責為 Alfred／原私人治理權責人提供可核對的完整 V3 原件與核准／效力索引，AI_GOVERNANCE 僅對受影響條款比對；GM 排資源，適格 QA／SECURITY 按實際最終版本覆核。未提供前不重新詢問已核准方向，不補造原件或宣稱上游全文已對齊。
