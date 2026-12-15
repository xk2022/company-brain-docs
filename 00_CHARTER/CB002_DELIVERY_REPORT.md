---
status: pending
candidate_id: CB-ARCH-002/DELIVERY
kind: document
title: Company Brain V2管理決議與治理驗收準備交付
version: 3.0-preparation-candidate
basis_commit: 25d8c063354ef67e2aebc39171a861d0ab3e39fa
basis_tree: 8043ed7050912e51425d2c465115d3b98d9e88ce
---

# CB-ARCH-003｜管理決議落實與本機治理驗收準備

從精確起點 `25d8c063354ef67e2aebc39171a861d0ab3e39fa`／Tree `8043ed7050912e51425d2c465115d3b98d9e88ce` 接續，原Commit／歷史分支、102檔ZIP及manifest／patch／原固定Head本機獨立覆核、董事長決策單均恢復並核對，沒有重生原成果。原決策單為核准前歷史快照，不修改其原SHA；本輪12項已核准方向保存於既有 [受控決議紀錄](CB002_DECISIONS_AND_RELEASE_READINESS.md) §1–2。

本輪只新增後續本機候選Commit，實際Head／Tree／變更／原件Hash／讀回在外部 `CB-ARCH-003-evidence.json`，避免把文件自身Git Hash循環寫入正文。CB001／CB002舊交付及覆核可從原固定25版本同路徑追溯；本文沿既有位置更新本輪交付，不另建相同報告或平行看板。

## 1. 十二項決議及本輪成果

D01–D05均B、U01–U06均A、U07-B，來源為本對話董事長CB-ARCH-003 §03。管理方向 **MANAGEMENT_DIRECTION_APPROVED**；全部方向直接落實，不再請示相同選項。核准不包含實際Codex移轉、Bot配置、正式Gate資格、遠端／發布、精確PR Head或風險接受。

| 交付要求 | 本輪實際成果／唯一位置 | 判定與仍缺原證 |
| --- | --- | --- |
| 1 十二決議 | [決議§1–2](CB002_DECISIONS_AND_RELEASE_READINESS.md)：來源／基準／選項／核准與排除／後續Owner／缺證／生效條件12行 | 方向APPROVED；正式Head核准未發生。 |
| 2 組織／既有治理保留 | 17角色卡、4中心、44RACI、15Skill正文與映射、19歷史碼、136邊界、13追溯、36文件情境；原Blob／表格及依賴檢查見 [原始驗證](CB002_VALIDATION_LOG.md) | 未改17角色卡與RACI/Skill；矩陣未變欄位以原25證據保留，不重算Runtime。 |
| 3 Codex遷移 | [遷移§5](../02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md)、[PLATFORM個別候選](../02_ORGANIZATION/permissions/PLATFORM_ENGINEER_CODEX_AUTHORIZATION_CANDIDATE.md)、[PRODUCT個別候選](../02_ORGANIZATION/permissions/PRODUCT_ENGINEER_CODEX_AUTHORIZATION_CANDIDATE.md) | 12維與兩份獨立設計齊；合計scope及舊新保留容量不超原值，同grant／工作包不重啟。原真scope/配額未得，實際移轉NOT_APPROVED/NOT_EXECUTED。 |
| 4 OPS承接 | [權限§6](../02_ORGANIZATION/ROLE_PERMISSION_MATRIX.md)：26逐動作、六角色、文書／協調／操作邊界、原Owner／資格／核准／證據 | 報價不變付款、草擬不變簽署、請款不變資金操作、準備不變部署CI/DB／GM核心write；無移交原證留原具權者。 |
| 5 Bot／scope | [權限§7](../02_ORGANIZATION/ROLE_PERMISSION_MATRIX.md)：17角10欄，Role/history、真ID、帳號、能力、grant、啟停、備援、原證／未驗 | 17角色路徑可追；實體資格／配置共102格仍NOT_VERIFIED。不是17常駐Bot；未取得宿主配置，不試權限。 |
| 6 Stage7 | [GM路由§4](../01_EXECUTIVE/GM_ROUTING_MANUAL.md)：維護、保固、售後、產品改善、技術債、共用演進、續約／持續收入七類 | 方向APPROVED、制度NOT_EFFECTIVE；Stage0–6及合約／保固／原30天/9個月節點保留，不新狀態、排程、24x7或免費承諾。 |
| 7 V3增量對齊 | [來源](CB002_SOURCE_REGISTER.md)、[原13行追溯](CB002_GOVERNANCE_TRACEABILITY.md)、[原來源Ledger](CB002_PRIVATE_GOVERNANCE_SOURCES.json) | PCS main/tree、21來源Blob、21branch及24PR metadata無變；未重讀正文。完整V3核准原件仍未取得，U01 NOT_VERIFIED。 |
| 8 DOC0077／DEC0012 | [共用治理對齊](../05_DELIVERY_AND_QUALITY/CB002_SHARED_GOVERNANCE_ALIGNMENT.md) CB003增量與效力判斷 | 最新main及真Merge可證；正文pending/effective_when、精確Head覆核／核准與歷史缺證分列，未自授新權或補歷史PASS。逐案過渡／未解衝突仍留原權責。 |
| 9 原案／配號 | [決議§5/8](CB002_DECISIONS_AND_RELEASE_READINESS.md) 與來源Ref之PhaseG證據 | 有限查證未取得適用原案／XS/XKS；不證不存在、不冒CB/Issue／他案號；全歷史XK-DOC防撞及正式寫單未完成。 |
| 10 U01–U07 | [決議§6](CB002_DECISIONS_AND_RELEASE_READINESS.md)、共用對齊hold索引 | 各原證／缺證／受影響操作分列；12方向已選不等七項缺證已解除。 |
| 11 發布準備 | [決議§8](CB002_DECISIONS_AND_RELEASE_READINESS.md)：範圍、分支、PR經手、Checks/保護或有效有限補償、資格、精確Head、董事長核准、當時有效Merge與生效讀回 | 可得準備材料已齊；實際遠端、正式Head、正式Gate、平台未驗證據及生效讀回未執行，不預填PASS。 |
| 12 Token規劃 | [AI_SYSTEM_OPS§四](../06_SYSTEM_AND_GOV/AI_SYSTEM_OPS.md) 十項相容性及既有AI-OPT材料Hash索引 | 只沿既有規劃，不再造權威角色契約，不改Prompt/Runtime/Cache/模型；mandatory／安全／驗收原證照留。四宿主能力NOT_VERIFIED，實際省率NOT_MEASURED。 |
| 13 必要回歸／獨立覆核 | [驗收C節](CB002_ACCEPTANCE_RESULTS.md)12項變更影響文件回歸；[QA](CB002_INDEPENDENT_QA.md)／[SECURITY](CB002_INDEPENDENT_SECURITY.md) 固定Head及最終外部讀回 | 作者文件驗證與非作者本機peer分開。原36表／136格保留不當Runtime；正式資格／COMMENT／Runtime缺證仍NOT_VERIFIED。 |
| 14 Commit／Tree／變更 | 外部CB-ARCH-003 evidence、patch、changed-files與SHA256清單；起點／原件Hash見本輪驗證 | 新本機Commit為原25後代，不amend/rebase/ForcePush。原25 SHA／Tree不變。 |
| 15 持久化 | 本機Git候選、必要證據包／原件及Hash；外部最終讀回 | **LOCAL_ONLY；REMOTE_NOT_SAVED**。原ZIP不含Git歷史，本輪若附Git bundle須列正式base prerequisite及驗證；不把本機附件稱跨環境遠端已保存。 |
| 16 再決策 | 本檔§4及決議§8–9 | 本輪無新管理選擇題。先補原證；真正工具移轉、遠端／正式發布或無法澄清的規範裁決等另按原權責／授權處理。 |

## 2. 最新來源與效力增量

固定最新可見公司main `3aaa89181347a59e90df83c40074af53b1327930`／Tree `d687fac9b3dd083fdce524ab958453b0819f9028`；PCS仍 `61a9c99f279882eee8c10d3a359fbd47a526294d`／Tree `b89247206b8c23e87aefd57405dd43531865f42a`。BASE／UPMS／ADM main及必要dev/security治理ref未變，沿已核原Blob只做metadata收據。

實作取證窗口的xplore main為 `064c8fd1ff3f28d3da7421dac6d7d4ae57ec8227`／Tree `085681e4fd6b44bd41d2a49565ad11fb94039f0d`；獨立QA於01:25:17 UTC另固定最新可見main `7753f87504edbc6d2144185f21f23e4fb83d10b5`／真Tree `d15127f9729d3463f77bcb52e59e7772760135e9`，14必要治理Blob全同，45新增僅evidence檔metadata、無正文修改／刪除，未讀新payload。latest Ref與正文原證據窗口分列，未將新evidence當已驗。PR103/104/105/106實際已Merge；這不等於所有新正文條件與正式Gate已滿足。新DOC0046 v1.14及AGENTS v1.8仍明列pending／生效條件並保留舊d297802的v1.12/v1.7正式效力；目前不能由新Merge自解鎖Codex覆核資格或抹掉舊精確Head FAIL／歷史雙覆核缺證。DEC-2026-1211-04之Codex Blob90464dac與DOC0077 Blob93c78未變；DEC0012等新增邊界依實文、原案與過渡證據個別處理。

詳 [最新六庫Ref／增量與歷史快照](CB002_REMOTE_SOURCE_REFS.json) 及共用對齊；原CB002來源快照深拷貝保留為歷史，不覆寫成「從來就是最新」。只讀必要治理差異及metadata／首行評論，未擴讀受限業務patch／私人任務payload；去敏索引不證供應商留存或事件已清除。

## 3. 四類驗收與交付狀態

| 報告欄位 | 本輪判定 | 實際證明界線 |
| --- | --- | --- |
| MANAGEMENT_DIRECTION_APPROVED | 已成立 | 本對話12選項及本機文書範圍，非正式Head核准／工具grant。 |
| LOCAL_PREPARATION | PARTIAL | 可得的治理候選、設計、清冊與準備材料已完成；真配置、完整V3、正式號／資格／平台等原證未全取得。 |
| UPSTREAM_ALIGNMENT | NOT_VERIFIED | 已觀測來源增量與責任對齊完成；完整V3及條件效力／過渡與歷史缺證未全證。 |
| 本機文件驗證 | 以原始驗證及C節結果為準 | 結構／原Blob保留與文件拒絕／交接規則，不是實際Grok行為。 |
| 本機獨立技術覆核 | 以本輪兩份固定Head報告及最終外部讀回為準 | reviewer未撰寫實作；報告加入後的最終Head只對未改核心及報告納入範圍再讀回，不聲稱新Runtime。 |
| FORMAL_GATE | NOT_VERIFIED | 缺適用正式角色／工具資格、原始輸入隔離與精確Head正式COMMENT，不由本機peer補PASS。 |
| RUNTIME | NOT_VERIFIED／NOT_RUN | 載體/ACL/拒絕/去重/備援/交還/回覆及A/B均未執行。 |
| RELEASE_READINESS | NOT_READY_FOR_CHAIRMAN_REVIEW | 適用原件、正式號、平台、正式Gate／精確Head與發布程序仍缺；不將「可讀此候選」冒READY。 |
| 正式效力 | NOT_EFFECTIVE | Company Brain V2與Stage7制度尚未正式生效，實際Codex移轉未核准／未執行。 |

這些是交付欄位，不新增正式任務生命週期狀態；四種驗收PASS不可相互代替。本機覆核工具／子代理使用限本輪user已准文件技術範圍，不自授公司永久QA／SECURITY Codex資格。

## 4. 尚需原證、授權或原權責處理的事項

目前沒有新增組織設計或管理方向取捨，故不另開董事長A/B/C選擇。後續先提供V3完整核准原件、原DEVELOPER實際scope與資源配置、既有Bot/Agent有效授權、GM原案／正式號、有效平台基線及適格覆核證據；未取得前不請空白scope核准或虛構Runtime PASS。

需要另案執行時，再由原權責依具體精確版本處理：實際Codex個別移轉及必要權威更新、正式建單／配號與遠端保存／PR、正式精確Head核准及發布、或經原來源權責補證後仍無法判定的規範衝突。安全、法律、契約及發布hold只由原Owner依原解除流程處理，本案不代接受風險。

本輪新增現金NT$0；既有模型實際帳務UNKNOWN。沒有他庫修改、Push／遠端PR／Merge、Bot／工具／帳號／憑證異動、實際Codex移轉、Runtime、部署／恢復CI、改Git歷史或解除hold。缺證只停止相依操作，無關已授權本機文書已繼續完成。
