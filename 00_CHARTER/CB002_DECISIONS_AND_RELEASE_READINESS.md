---
status: pending
candidate_id: CB-ARCH-002/DECISIONS
kind: document
title: Company Brain V2管理決議落實與治理發布準備
version: 3.0-preparation-candidate
basis_commit: 25d8c063354ef67e2aebc39171a861d0ab3e39fa
basis_tree: 8043ed7050912e51425d2c465115d3b98d9e88ce
management_direction: MANAGEMENT_DIRECTION_APPROVED
formal_effectivity: NOT_EFFECTIVE
---

# CB-ARCH-003｜管理決議落實、缺證及發布準備

## 1. 決議來源、範圍及版本

決議來源為本對話董事長／使用者 **CB-ARCH-003 §03「董事長正式管理決議」**：D01–D05均B、U01–U06均A、U07為B，共12項已核准方向。這是當次交辦的管理方向及本機文書授權，不是新發布的XK-DEC、不授永久工具權、正式Gate資格、遠端或正式制度生效；**不將其轉寫為 `CHAIRMAN-APPROVED <SHA>`**。已核准方向不再另設選項或請示。

固定起點為 `25d8c063354ef67e2aebc39171a861d0ab3e39fa`／Tree `8043ed7050912e51425d2c465115d3b98d9e88ce`。原CB001／002 Commit、17×16角色契約、4中心／44RACI／15Skill／19歷史碼與原本機獨立讀回保留。原 [董事長決策單](/workspace/deliverables/CB-ARCH-002-CHAIRMAN-DECISION-SHEET.md) 是核准前A/B/C歷史資料，SHA256 `4b849245b8216287725222f05a493faf1867be8b1bb899291ce10c30986b16e3` 不改；其「全部待決」及no-remote記錄是前次時點。本檔是既有受控決策SSOT的本輪更新，不另建決策單或平行看板。

CB-ARCH-002R的條件式遠端保存沒有執行；本次CB-ARCH-003明確只做本機，故本輪不Push、開遠端PR或Merge。不因新方向已准而自動沿用前輪保存授權進行遠端操作。

## 2. 十二項已核准決議及落實契約

| ID | 選項 | 核准範圍 | 不授權事項 | 後續主責 | 待補原始證據 | 生效／執行條件 |
| --- | --- | --- | --- | --- | --- | --- |
| D01 | B | 分階段、等權或縮權設計 DEVELOPER→兩新工程角色；兩份獨立授權候選及合計scope守恆。 | 不移轉工具、不增加席次／並行／帳號／API額度／repo／資料，舊新同一授權不得重複啟用。 | AI_GOVERNANCE整理；GM資源；原授權權責及適格QA／SECURITY核對。 | 原有效scope與配置、逐筆前後對照、啟停／撤回／審計原證。 | 遷移設計依本交辦可完成；實際移轉另須精確範圍核准及必要驗證。 |
| D02 | B | 核准OPS責任拆分與逐動作核對；文書／協調／操作分列。 | 不整包繼承權限、不改歷史Owner；缺移交原證的存量由原具權者續承。 | 六承接角色各自成果；GM去重派工，原Owner提供操作scope。 | 原動作／Owner、現有資格、必要核准、交接與未交證據。 | 文書對照本輪可完成；相應操作移交仍按原有效授權及專項核准。 |
| D03 | B | 只讀核對既有Bot／Agent配置與有效scope。 | 不新增／啟停Bot、不改role assignment／帳號／ACL；17角色不等於17常駐Bot。 | AI_GOVERNANCE清冊；GM核對唯一owner；原載體管理者提供原證。 | 實際ID／帳號域／能力與grant／狀態／備援／版本證據；未知逐欄NOT_VERIFIED。 | 確認映射不等於啟用；實際變更另具授權，本輪不執行。 |
| D04 | B | 核准Stage7營運與持續改善分類方向，七類成果按原單與合約銜接。 | 不新任務狀態／排程／24x7／免費維護承諾；Stage0–6及原合約義務保留。 | CUSTOMER_SUCCESS受理／GM優先序；各既有專業角色按成果承接。 | 精確版本、適用客戶／合約／範圍、正式文件程序及生效讀回。 | 目前NOT_EFFECTIVE；完成適用正式制度程序後才按明列範圍生效。 |
| D05 | B | 核准分階段補證及正式發布準備。 | 本輪不Push／開遠端PR／Merge／正式發布；管理方向不作CHAIRMAN-APPROVED <Head>。 | GM彙整；ADMIN核准索引；AI_GOVERNANCE來源；適格QA／SECURITY獨立覆核。 | 原案配號、正式範圍、經手／平台／資格／固定Head及後續核准與讀回。 | 本輪可備齊可得材料；遠端及正式發布須另具適用授權。 |
| U01 | A | 取得完整V3核准原件後，固定SHA做受影響增量比對。 | 不以APEXv2、摘要、候選或13點文件PASS冒V3全文一致性。 | Alfred／私人來源權責提供；AI_GOVERNANCE比對。 | 完整原件、版本／Commit／Tree、核准及適用效力。 | 原件與有效核准未取得前U01維持NOT_VERIFIED，其他文書照行。 |
| U02 | A | 由具適用資格且非作者的QA／SECURITY完成授權範圍獨立覆核。 | 本機peer不自授正式公司角色／Codex工具權，不以local PASS代精確Head正式評論。 | 適格QA／SECURITY；GM確認資格證據，不代PASS。 | 角色／工具資格、作者及輸入隔離、原始記錄、正式固定Head評論。 | 可授權本機技術覆核獨立判定；正式Gate缺證持續NOT_VERIFIED。 |
| U03 | A | 核對DOC0077／DEC0012原案、真實效力、過渡及歷史證據。 | 不補造歷史覆核、不裁決未解規範衝突、不搬他庫資料。 | 原規範權責澄清；AI_GOVERNANCE列來源／差異。 | 真Merge、正文條件、過渡適用、精確Head核准與歷史雙覆核原證。 | 事實與效力分層；只更新可證明判定，未解部分保留。 |
| U04 | A | GM優先查已有治理原案與正式XS／XKS，避免重複立案。 | 不以CB／Issue冒號、不借他案、不代寫他庫單或遠端配號。 | GM查原案／去重；ADMIN留索引。 | 適用原案連結及正式號；新案必要性、防撞範圍與配號證據。 | 僅在既有權內整理；需正式寫單／配號時保留後續待授權動作。 |
| U05 | A | 完成正式發布準備清單，遠端流程另具適用授權。 | 不把本機完整度或本次管理核准作正式發布許可。 | GM、ADMIN、AI_GOVERNANCE及適格獨立審查接口。 | 範圍、分支、PR經手、Checks／保護或有效有限補償、精確Head、Merge及生效讀回。 | 只準備可審材料；本輪no-remote，正式Head核准與平台程序未執行。 |
| U06 | A | 核對既有載體／工具scope／配置，規劃合成Runtime測試。 | 不以寄信／建單／改排程／部署試權限；不跑Runtime或改真State。 | AI_GOVERNANCE／GM整理；適格QA／SECURITY規劃。 | 受控原配置／有效grant／版本／域與原始Log；合成fixture及另案啟動條件。 | 無實證逐欄NOT_VERIFIED；測試須另具權限、隔離及NT$0可行性。 |
| U07 | B | 由原Owner按原流程處理既有事件／法律／契約／發布hold；本案只追去敏索引。 | 不接管、不接受殘留／降級／撤憑證／清史／解除hold；不擴成無關文書禁令。 | 原事件／法律／合約／發布Owner；SECURITY保持獨立升級。 | 逐項Owner、受影響範圍、原依據、處置／解除條件與已具／缺證索引。 | 各hold依原Owner原正式流程解除；本輪未解除任何一項。 |

D01–D05的設計／準備與U項補證方向已核准；未知實際scope或原件不是未選管理方向。真正缺證按下列受影響操作保留，不重新開同一組董事長選擇題。

## 3. OPS責任拆分與操作權

逐動作唯一核對清冊集中於 [權限矩陣§6](../02_ORGANIZATION/ROLE_PERMISSION_MATRIX.md)，涵蓋PROJECT_MANAGER、FINANCE、ADMIN、CUSTOMER_SUCCESS、DEVOPS、AI_GOVERNANCE，以及原動作→原Owner→新主責→現有資格→必要核准→證據。此處不複製第二張有效scope表。

D02-B確認責任拆分及核對方向；報價計算不等付款、合約草擬不等簽署、請款追蹤不等資金操作、環境準備不等部署、CI／DB／權威紀錄操作仍需原有效scope及當次核准。缺移交原證的存量工作留原具權者，不批改歷史Owner或停其已授權服務。

## 4. 17角色與既有載體scope

唯一清冊見 [權限矩陣§7](../02_ORGANIZATION/ROLE_PERMISSION_MATRIX.md)。Role ID、歷史代碼、真實載體／帳號域、可達工具能力、有效操作grant、啟停／備援、原證及未驗項分列；無實際配置與授權原件即NOT_VERIFIED。現有來源名稱／state snapshot、此工作環境的Codex工具與臨時覆核代理都不當作Grok正式Bot或公司工具grant。

Role／Skill／Bot／Tool／Knowledge／State分離，17角色不等17常駐Bot；同一載體複用不合併跨角權限。D03-B/U06-A只准唯讀核對與合成測試規劃，不改role assignment、啟停、帳號或權限。

## 5. GM原案、配號及正式發布前置

沿正式任務入口先去重、查適用原治理任務；原案追加沿原案／CR，不重立相同專案。查無關聯且確認新獨立任務後，才由GM依完整適用掃描配號；CB代號、Issue號及別案XS/XKS都不能替代。正式XK-DOC防撞與任務號不同，含全庫、歸檔及Git歷史；本機shallow／有限metadata查找不冒稱已完成全歷史防撞。

本輪本機分支 `doc/CB-ARCH-003-management-readiness` 僅是本機候選追蹤，不聲稱合規遠端正式分支。既有正式號／原案未取得時保留NOT_VERIFIED；正式寫單或配號若需他庫／遠端寫入，本輪不執行。詳本檔§8發布準備及 [共用對齊](../05_DELIVERY_AND_QUALITY/CB002_SHARED_GOVERNANCE_ALIGNMENT.md) 的當次有效正式來源。

## 6. U01–U07證據與剩餘阻擋

| ID | 本輪已完成／可證範圍 | 尚未取得的原件／執行證據 | 本輪判定與受影響範圍 |
| --- | --- | --- | --- |
| U01 | 私人main／Tree、既有21來源Blob與可見branch／PR增量核對，13點SSOT保留。 | V3完整原件、固定版本與完整核准／適用證據仍未取得。 | V3全文一致性NOT_VERIFIED；不擋其他已授權文書。 |
| U02 | 依本輪明確授權做非作者的本機文件／技術peer；四種驗收分列。 | 正式角色／工具資格、輸入隔離與當次正式精確Head COMMENT原證。 | 正式Gate NOT_VERIFIED；本機結果見兩份覆核報告，不能自授正式資格。 |
| U03 | 最新上游Commit／真Tree、治理Blob差異、真Merge、正文效力條件與歷史缺證分列，見共用對齊更新。 | 受條件約束的正式適用、逐案DOC0077過渡、DEC0012歷史雙覆核及未解衝突澄清。 | 只接受可證明事實，不補歷史PASS或裁決所有舊案已轉正。 |
| U04 | 既有原案／正式號有限查證、GM程序與任務／文件配號分開整理。 | 可適用原案關聯／正式號、正式文件全歷史防撞及原子寫單原證。 | NOT_VERIFIED；不自配號、不寫他庫。 |
| U05 | 正式發布範圍、PR候選／經手／平台／資格／Head／Merge／讀回清單已備。 | 遠端操作授權、正式PR與固定Head評論、董事長精確Head核准及生效讀回未執行。 | NOT_EXECUTED；RELEASE_READINESS仍NOT_READY_FOR_CHAIRMAN_REVIEW。 |
| U06 | 17角scope清冊與合成測試計畫完成，無證據逐欄未驗。 | 真實載體／ACL／配置／有效scope與原始Runtime Log。 | RUNTIME_NOT_VERIFIED；不靠state、名稱或文件PASS補證。 |
| U07 | 依原Owner／原事件規則追去敏索引，最新來源變動與未解條件見共用對齊hold表。 | 各項處置、獨立驗證與原流程解除原證。 | 所有原適用hold維持；Merge／去敏或管理方向不自解除事件。 |

## 7. 合成Runtime待驗清冊（只規劃）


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

本輪不執行上述測試。依D01／OPS／載體新增設計的具體合成fixture、前置／預期拒絕與必留原證索引集中 [權限矩陣§8](../02_ORGANIZATION/ROLE_PERMISSION_MATRIX.md) 及 [遷移§5](../02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md)。可重用同一case覆多項需求，不新建第二套工單。任何真實執行須另具適用工具／資料域／隔離與NT$0可行性；不以寄信、建單、改真State或部署試權限。

## 8. 正式發布準備清單（本輪不執行遠端）

| 準備項 | 本輪材料／判定 | 後續啟動／放行條件 |
| --- | --- | --- |
| 範圍／版本 | 公司治理文件候選；完整17角色保留；Stage7僅分類，未含工具／載體啟用；本機精確Head／Tree見外部最終證據。 | 正式版本明列適用範圍及所有缺證；管理方向不作版本核准。 |
| 工作分支 | doc/<適用XS或XKS>-<slug>，從當時最新正式main起源；原候選歷史保留。 | GM原案／正式號及適用保存授權；本機CB代碼分支不冒已配號。 |
| PR候選／經手 | 可用完整base→candidate diff與 [經手範本](../07_TEMPLATES/HANDLING_RECORD_AND_PR.md)；本文首段如實記作者、範圍、結果、缺證及NT$0。 | 不預填PASS／COMMENT／核准或假PR號，遠端另具授權。 |
| Checks／分支保護 | 公司main最新metadata與當次有效上游規範分列於共用對齊及來源Ref；未驗設定不推無整合。 | 適用必跑Checks／保護；如制度明許有限補償，具原權責、精確repo/ref/版本、期限、範圍／驗證且仍有效才可用；缺原證不自授豁免。 |
| 保存觸發／計費 | 002R曾證workflow/runs0而hooks／Actions權限403，仍無本repo有效完整外部整合基線。 | 沿用已核實且未變的受控基線，或有權管理者去敏現有設定證據；不要求每輪全重查、不以[skip ci]保證無外部副作用。 |
| QA／SECURITY資格 | 本機非作者技術peer可做；正式角色／工具資格不由此授予。 | 當時有效正式來源、適格非作者、固定輸入／實文／原Log、兩種獨立結論；缺條件NOT_VERIFIED。 |
| 精確Head覆核 | 原25固定本機讀回保留；本輪對新Head覆核與最終報告納入後外部讀回另存。 | 正式PR按當時規範首行Reviewer ROLE／Head／PASS或FAIL／隔離證據；Head變動對受影響差異重驗，不挪舊PASS。 |
| 董事長核准 | 本輪只有12項管理方向；沒有CHAIRMAN-APPROVED <最終PR Head>。 | 正式COMMENT精確等於當次Head；不是用本對話方向或較舊Head代替。 |
| Merge策略 | 以本輪上游核對的有效正式規範為準，來源／效力條件見共用對齊；實際操作前再核當時版本。 | 僅按有效策略及有權人、精確Head核准；不依歷史記憶、不用pending新版本自解鎖。 |
| 生效讀回 | 尚無遠端Merge或正式效力。 | 合併後原repo main的Commit／Tree、精確檔案／狀態、核准與適用範圍讀回；文書生效不授工具／部署。 |
| 持久化 | 原25及新本機Commit保留，原ZIP／決策單不改；本輪交付另有檔案Hash／證據包。 | 遠端未保存；需另具遠端授權與適用分支／安全前置，不把本機／ZIP稱遠端持久化。 |

Checks、正式資格及實際Head材料不能由作者範本或本機peer模擬補PASS。缺一項只停相依發布／操作，不停已授權的無關文書。權限／Bot／正式規範衝突／重大風險／遠端／發布／新增支出才需升級；若沒有新增實質管理取捨，不再另建董事長選擇題。

## 9. 分列交付判定

`MANAGEMENT_DIRECTION_APPROVED`；整體 `LOCAL_PREPARATION_PARTIAL`（可得的設計／準備文件已完成，實際配置、原件及資格補證仍缺）；`UPSTREAM_ALIGNMENT_NOT_VERIFIED`（觀測來源增量已核，V3全文／條件效力與歷史缺證未全滿足）；`FORMAL_GATE_NOT_VERIFIED`；`RUNTIME_NOT_VERIFIED`；`RELEASE_READINESS=NOT_READY_FOR_CHAIRMAN_REVIEW`；`formal_effectivity=NOT_EFFECTIVE`。

這些是交付報告欄位，不新增任務生命週期狀態。本機文件驗證、本機獨立技術覆核、正式Gate、Runtime四類結果分開；任何PASS不跨類替代。完整結果、影響回歸與尚缺原證見 [交付](CB002_DELIVERY_REPORT.md)、[驗收](CB002_ACCEPTANCE_RESULTS.md) 與兩份本輪獨立報告。
