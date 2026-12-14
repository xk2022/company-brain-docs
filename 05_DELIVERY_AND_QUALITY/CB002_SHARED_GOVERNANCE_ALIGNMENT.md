---
status: pending
candidate_id: CB-ARCH-002/SHARED
kind: document
title: CB-ARCH-002 共用模組治理對齊與權限界線報告
version: 1.1-candidate
---

# CB-ARCH-002 共用模組治理對齊

本輪以公司腦庫本機起始 Commit `62e115833d0cbf47721bc999f78fb201fa827cae` 為基準，重新用 GitHub connector 唯讀核對四庫正式來源、現役候選、必要安全及發布阻擋。保留17角色、四中心、44項RACI、15份Skill及19歷史角色相容方案；沒有重新設計組織或修改三庫程式。本報告只記來源與文件責任對齊，不新增工程規則、平台權限或獨立Gate。

## 1. 固定來源與效力

本次重新讀取的 main Commit 與真 Tree 如下；真 Tree 取 `branches/main` 的 commit metadata，不把 recursive tree 請求值誤當根Tree。

| Repository/ref | Commit SHA | 真 Tree SHA |
| --- | --- | --- |
| xk-adm main | `5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a` | `fd6e8b8e280b0526cf7f0bf1100b39c1399e9529` |
| xk-base main | `0ad3599daea29bba2dcc1a2bfb3ef1e993ff9092` | `066d731d51b3da66b23a3a080d71c50103090cc1` |
| xk-upms main | `012c17ae72061b51bc6af3e9dce2df8792db4244` | `6429702e1da9557f670d8b7e36691c5bd0dd9c88` |
| xplore-kaleidoscope main | `d29780231e9a497edd69f0d1bc73e33a69ed84bc` | `248bdf29d73420d91c006745cc94e3d6c817eee6` |

四庫 main 均與CB-ARCH-001固定來源一致，這是本次重新讀回的結果，不是沿用舊摘要。三共用庫main README各僅入口一行、AGENTS均指向公司SSOT；不能據main文檔入口推定無程式或已正式驗收。另唯讀讀取BASE dev `fae0903732a39b7275b1ad4b39cea6380ac732aa`、UPMS dev `87ecc19f200ea1bde366edf3680e0dd42cd63e8a`／安全候選 `91dcb1a8a94c92a36320443705f6ab337af3a128`、ADM dev `f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded` 的必要README／AGENTS／去敏安全報告。未Build、連DB、掃描漏洞重現、執行Migration或產品UAT。

本次三庫open PR均為0，分支列表分別BASE 16、UPMS 10、ADM 9；無open PR不等於無保存分支。xplore分支清單回傳93筆（未達100上限）；main及本輪適用open PR均以精確ref另核，不以分支存在推定正式發布或驗收。

| 來源類別 | 本輪裁定與不能推導的事項 |
| --- | --- |
| 現行正式工程權威 | SG01 `AGENTS` v1.7、SG03 `XK-DOC-0046` v1.12、SG04 `XK-DOC-0066` v1.2、SG05 `XK-DOC-0071` v1.2，以及SG06／SG07存放及安全。工程/資料/發布正文留xplore，本庫角色文件只作職責及引用。 |
| 已核准內容／已Merge但存在歷史缺證 | SG10 DEC0012的5/5內容及PR90董事長精確Head核准、實際Merge可追溯；文件仍publication_status:candidate，PR90現有comments僅核准，未找到QA／SECURITY固定首行，不能補認歷史雙PASS或工程驗收。數字碼／語意碼、首驗順序等同步差異保留待決。 |
| 未合併候選 | PR103／104／105與brain PR32各自保留，不能覆蓋正式制度或借作本案工具授權；候選Catalog不授予工程、Registry或新Artifact範圍。 |
| 待實測 | 本報告的角色文件對齊不是三庫Build、SCA、ACL、Consumer、DB/TLS/RLS或Runtime實測；這些均NOT_VERIFIED／NOT_RUN。 |

### 適用候選的新讀回

| 候選 | 固定Head／實際狀態 | 本案適用界線 |
| --- | --- | --- |
| [xplore PR103](https://github.com/xk2022/xplore-kaleidoscope/pull/103) | `70b580090ef21a49b9b569c19afd51f67e3cc9a0`；open、未Merge；Tree `6d45975f25bd50ee263400480c0904a368eec416`為原PR證據 | Shared V2 Master等候選；正式角色工具Gate仍FAIL／待適用決策，不沿用其內容作工程令。 |
| [xplore PR104](https://github.com/xk2022/xplore-kaleidoscope/pull/104) | 最新唯讀觀測Head `ad54cd166ccfbf86b6e40ebe941230531516b12a`；open/Draft、未Merge；真Tree `0e79d64d10a08ff0cab90471ef311b4045f6b65d` | 原QA PASS／Security FAIL綁初讀舊Head `26c03e0e5ea21a61899e4f03b2ffe54a8cfa02ae`，不套新Head；新Head正式覆核NOT_VERIFIED。SEC104-001 Medium/OPEN與平台缺證維持，未取得解除證據。已停止C例外不移植或重啟。 |
| [xplore PR105](https://github.com/xk2022/xplore-kaleidoscope/pull/105) | 最新唯讀觀測Head `5ddbad416c532513c452b44611a8c1538b537746`；open/Draft、未Merge；真Tree `ab206b79ae68adfae16b3c1f5e116b9e19306927` | SG24/SG25按新Head讀回治理正文，Blob與初讀候選相同；仍pending，新Head正式QA／SECURITY NOT_VERIFIED。初讀 `63842b22299fa0dd6926aaa30b31b676a5d39b05`只作歷史快照，不稱最新或自行生效。 |
| [brain PR32](https://github.com/xk2022/company-brain-docs/pull/32) | 沿本輪主來源登錄固定 `fd7ea86e02341647a01c6762d50e25440a2cedda`；未Merge | 舊共享治理引用交疊候選，不在本輪Push／改PR或假稱已同步。 |

### 遠端候選漂移及重新固定

本輪初讀後，獨立覆核發現兩個open候選推進，已重新讀取PR原生metadata、完整遞迴Tree清冊及新Commit metadata。xplore main仍為上表 `d29780231e9a497edd69f0d1bc73e33a69ed84bc`／Tree `248bdf29d73420d91c006745cc94e3d6c817eee6`，沒有把遠端工作分支變動當main已生效。

| 候選 | 初讀歷史Head／Tree | 最新唯讀觀測Head／Tree | 受影響範圍及本案處置 |
| --- | --- | --- | --- |
| PR104 | `26c03e0e5ea21a61899e4f03b2ffe54a8cfa02ae`／`1ec9af432dd4ede05cf494172bc50663d1bce5a3` | `ad54cd166ccfbf86b6e40ebe941230531516b12a`／`0e79d64d10a08ff0cab90471ef311b4045f6b65d` | Tree metadata顯示3份業務／任務記錄Blob變動；不讀業務正文或patch，不複製受限商業識別實值，不據此宣稱事件已處置完畢。 |
| PR105 | `63842b22299fa0dd6926aaa30b31b676a5d39b05`／`b83b533ecdf30d08857932e87486872f80bec4b0` | `5ddbad416c532513c452b44611a8c1538b537746`／`ab206b79ae68adfae16b3c1f5e116b9e19306927` | Tree metadata顯示4份業務／任務記錄Blob變動；必要治理兩文件按新Head重新讀回，SG24／SG25 Blob完全相同。未擴讀業務資料。 |

兩PR原生 `head.sha` 已推進，但正文仍記載初讀舊Head及其舊覆核敘述；最新來源版本以原生metadata與Commit/Tree讀回為準，正文敘述只對其原版本負責。依SG03 §1.3，新Head必須重核，不能把舊QA／SECURITY或原C限例套用新版本。新觀測沒有新增本案工具、工程或發布授權；安全事件及平台／法律／契約hold均未自行解除。本輪只修正來源追溯，不套用候選為正式規範。

DEC0009殘留publication_status:candidate與實際現行規則分列：本輪另讀PR52及精確Head QA／SECURITY／董事長評論，已Merge Commit `80a68f60ecdb5c2a1a0ea249357c5e695458e8fb`，merged_at `2026-12-11T15:05:00Z`；原評論已揭露機械delta由同代理撰寫的隔離限制，不由本案補認更高證據。PR90實際Merge `f776049faab5b33529f6376b64af7802bbe0d1d5`、merged_at `2026-12-13T03:32:13Z`及核准評論僅證其事實，不抹除上述缺證。

## 2. 八角色責任與實際操作權交叉核對

下表PASS僅表示候選文件內的主責及界線明確；不能讀為角色任用、工具帳號已授權或Runtime PASS。每次操作仍取有效公司角色、既有任務範圍、工具與資料權、當次必要核准之交集。源自共用工程的技術正文只引用SG04／05，不在本報告複製為第二份權威。

| 角色 | 唯一主責及交接 | 候選實作與RACI依據 | 真實操作權限制／本輪文件結果 |
| --- | --- | --- | --- |
| ARCHITECT | 架構決策、模組邊界、API/DB／版本與相容契約；輸入產品需求，輸出凍結技術契約 | [角色卡](../02_ORGANIZATION/roles/ARCHITECT.md) Ownership/Input/Output；R19/R22；[共用治理](SHARED_PLATFORM_GOVERNANCE.md) §2–4 | 不代PRODUCT_MANAGER定產品範圍、不代工程實作或QA／SECURITY判定；架構治理責任不授Codex或跨repo寫權。PASS。 |
| PLATFORM_ENGINEER | 共用模組工作包的技術拆卡、交底、實作／自測及版本升級證據 | [角色卡](../02_ORGANIZATION/roles/PLATFORM_ENGINEER.md)；R23；[遷移候選](../02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md) §5 | 新角色只承接責任候選，DEVELOPER原Codex／送單授權不自動移轉；個別共用repo/ref／動作尚需適用工程授權。本輪不寫共用程式。PASS。 |
| PRODUCT_ENGINEER | 產品／客戶功能及共用固定版本整合、產品差異／契約回饋 | [角色卡](../02_ORGANIZATION/roles/PRODUCT_ENGINEER.md)；R24/R25；共用治理§3 | 不自行改BASE/UPMS/ADM或把客戶業務回灌共用；不把平台工程授權借給產品工程，不繼承Codex。PASS。 |
| PRODUCT_MANAGER | PRD、In/Out Scope、Backlog/Roadmap、驗收需求與CR產品影響；與SALES商務及ARCH技術可行性接力 | [角色卡](../02_ORGANIZATION/roles/PRODUCT_MANAGER.md)；R08/R10/R11；[生命週期](PROJECT_AND_TASK_FLOW.md) PRD凍結與CR | 不以產品優先序改API／DB契約、代工程拆卡或正式派工；GM範圍凍結與董事長商務／合約核准各自保留。PASS。 |
| PROJECT_MANAGER | WBS／排程、依賴、交付風險協調與進度缺口；工程師提供技術拆卡／估算 | [角色卡](../02_ORGANIZATION/roles/PROJECT_MANAGER.md)；R17，與R23/R24分列 | 不因追進度而直接派公司員工、替作者補證據、改凍結範圍或覆寫獨立結論；GM唯一正式派工，無循環指揮。PASS。 |
| DEVOPS | 基建、環境、CI/CD設計、備份復原與發布準備；另案獲權才依變更單執行 | [角色卡](../02_ORGANIZATION/roles/DEVOPS.md)；R29/R32/R33/R34；[GM路由](../01_EXECUTIVE/GM_ROUTING_MANUAL.md) Stage5/6 | 可執行發布的責任不等於本案已授發布權；核對操作者、repo/ref、環境、SHA、動作及當次核准。UAT／PROD各次人工核准、其他release環境管理授權保留，不自動恢復CI／復原。PASS。 |
| QA | 契約相容性、功能／範圍／品質獨立驗收及退件 | [角色卡](../02_ORGANIZATION/roles/QA.md)；R26/R27/R41；[品質Gate](QUALITY_GATES.md) | 不實作被審成果、不審自己、不代安全PASS。作者/審查者隔離、固定版本與原始證據必要；新Head重審。GM不能代簽。PASS。 |
| SECURITY | 安全、資料、權限及合規獨立判定與重大風險升級 | [角色卡](../02_ORGANIZATION/roles/SECURITY.md)；R21/R28/R42；權限矩陣P04/P06 | 不自接受中高風險例外、不解除他案事件、不實際撤憑證／改帳號／重寫歷史；安全FAIL不被品質或GM商業終審抵銷。PASS。 |

八角色與GM資源／正式派工分開；產品需求→架構契約→共用或產品工程→獨立品質／安全→GM商業終審是成果接力，不是上下游角色彼此取得派工權。回饋／退件回GM及原owner，不重建同任務或平行看板。具體共享或產品工作包的輸入、輸出、停手、備援與原單回報仍服從 [共用契約](../00_CHARTER/V2_COMMON_CONTRACT.md) 及 [協作矩陣](../02_ORGANIZATION/ROLE_COLLABORATION_MATRIX.md)，不另增主管。

## 3. 共用資產及品質門檻保持

1. SG04／05維持BASE通用底座、UPMS身份授權、ADM後台骨架；客戶專屬定價、流程及產品資料範圍留產品域。ADMIN角色與ADM模組不是相同資產，FINANCE角色不使FMS併入ADM，組織中心不改ADMIN七模組口徑。
2. SG04 L25–30、SG05 L36–48為共用優先、三振／限案例外、相依方向、版本／Consumer、Migration唯一執行來源、資料隔離與最小授權的權威。整合與回饋不授予抽共用、Registry、遠端套件、Tag或release權；DEC0012限案條件不擴張。
3. 品質、自測、相容、安全、法律/IP與發布條件各自驗收；文件或合成Consumer測試不代產品UAT、真TLS／RLS、工程SCA或正式發布。工程輸入變更後重驗受影響範圍；有效未變證據可沿用，不強迫重跑無關測試。
4. 本次實際僅讀AGENTS／README／必要規範與去敏安全索引，不把舊README內Build PASS或依賴版本宣告當本次實測。

## 4. 既有安全與發布阻擋

- [SEC104-001最新去敏索引](https://github.com/xk2022/xplore-kaleidoscope/pull/104#issuecomment-7716379581)：Medium／OPEN、PR104正式Security FAIL。這是資料入庫政策事件，本案不帶入受限實值、不降低嚴重度、不自行接受殘留、清歷史或解除事件。已知索引不是全庫鑑識PASS。
- SG20／21的UPMS安全候選明列 `FUNCTIONAL_LOCAL_PASS／BLOCKED_SECURITY`，官方依賴內嵌元件HIGH未解除；本次只核對該阻擋仍在，不新掃描或重現漏洞，也不宣告依賴已修正。
- SG17 BASE dev只證G0/W1-A交付範圍，資料庫主版本為契約／未連線；版本宣告不代真DB、TLS、RLS或工程成熟度驗證。
- SG22／23 ADM dev保留 `CONTRACT_PENDING`、後端安全、法律／分發及管理／發布Gate；UI Guard不取代後端授權。舊Squash文字是歷史批次記錄，當前依SG03標準Merge規則，不重寫歷史。
- 平台Required Checks、有效保護／有限補償與外部基線按適用repo及精確候選核對，不把主庫歷史PASS移植本案、不把0 Checks／403／工具allowlist限制當無整合或安全PASS；本輪未更改任何設定。

## 5. 本機獨立文件覆核與正式Gate界線

本次CB-ARCH-002已明示核准本機候選的獨立文件品質及安全覆核，應在既有範圍內直接執行，不重複請示。此指示不新增永久Codex角色授權、不遷移DEVELOPER原操作權，也不開放其他repo、產品工程、部署或遠端寫入。

SG03現行§1.3要求角色／作者隔離、固定完整Head及硬證據；未明訂所有純文件審查必須Docker、namespace或獨立OS，不能自行增加該通用Gate。SG24／25的更多純文件載體條款仍為PR105候選，不作自我生效依據。實際審查以本案適用授權、未參與撰寫的評閱者、固定需求／來源及唯讀候選、獨立Finding與原始證據核對實質獨立性；共享底層工具能力須如實揭露，不能只換角色名稱、另開對話或只轉述作者結論。

若正式角色／工具適用範圍、必要輸入隔離或證據仍無法證明，正式Gate保持NOT_VERIFIED；不得用文件情境推演當正式PASS。若本機獨立文件覆核成立，也僅該固定本機候選及明示範圍；遠端B級精確Head評論、董事長核准、標準Merge及讀回的正式條件仍未執行。使用者本次禁止Push／PR／Merge，沒有為取得綠勾而例外寫遠端，也不因此恢復C例外或啟用PR105。

## 6. GM配號與正式發布準備

GM先驗來源及去重，才依現行 [任務入口](../01_EXECUTIVE/TASK_INTAKE_GATE.md) 對全部 `20_memory/02_TASKS/` 現有檔名（含active、blocked、completed、archived）掃當年XKS最大流水號+1；完全重複沿原單，既案增修走原關聯／CR。來源格式文檔SG03 L49稱XS為工單、XKS為客戶案；現行任務索引另以XS標legacy，因此不宣告XS全停用，也不捏造新XS演算法或用Issue號／CB代號冒正式號。正式文件XK-DOC配號另須掃全庫、歸檔與Git歷史，不由任務號替代。

新讀來源：company正式main `3aaa89181347a59e90df83c40074af53b1327930` 的 `01_EXECUTIVE/TASK_INTAKE_GATE.md` Blob `8595baef96b2256630b10a884e0f40c5ab397909` L5／17／31–49；xplore `00_governance/naming-conventions.md` Blob `1796b5c1848397ec32f8a64a6c8c6c34ce9165f5` L22／34–35；`XK-DEC-0010` Blob `4f0ade756011a5e5e29afb034be3b7f6c749f5b8` L20–28。DEC0010殘留candidate與PR66真Merge分列，不以標籤否定現行GM程序，也不補認歷史全部Gate。

原工作紀錄以適用專案repo、原主追蹤Issue及總部薄索引分工銜接，不因本次治理重建平行看板。SG01 L33及 `00_governance/project-lifecycle-record-standard.md` Blob `93c78c090963802def516989c31e5a7a972e859b` L40–45／57–59已有四里程碑及原記錄分工；DOC0077仍draft字樣但PR102已Merge，實際事實與殘留metadata分列，不能以舊標籤要求全部進行中紀錄回總部或新增多餘Gate。

本輪僅整理程序，沒有讀取受限個案實值、掃全任務實際配號、建公司工單或更改他庫。遠端保存／正式發布準備仍需GM核對原案與適用正式號、角色/工具授權及精確Head正式覆核／核准；本報告不自行標記 READY_FOR_CHAIRMAN_REVIEW、RELEASE_READY或正式生效。

## 7. 待董事長決策及待驗

| 項目 | 待決／待驗的精確界線 |
| --- | --- |
| DEVELOPER原Codex授權 | 兩新工程角色的repo/ref、工具、動作、期限、撤回與審計逐項核准；未核前保持原權限，不共用或複製既有資格。 |
| OPS責任與操作拆分 | PROJECT_MANAGER排程、FINANCE計算、ADMIN合約／核准、CUSTOMER_SUCCESS客戶UAT／售後、DEVOPS環境／發布準備已有制度拆責；舊帳號／工具／環境操作scope逐項確認，不因職責映射自動授予。 |
| 角色與載體 | 17角色不等於17Bot；既有Bot只記能力／限制候選，未任用與未驗分開，不能因共用連線自動獲其他角色操作權。本次不新增／調Bot。 |
| Stage7 | 僅營運／持續改善候選，沿原任務與合約，不新增任務狀態、排程或永久服務承諾；正式生效待董事長決定。 |
| 來源衝突 | DEC0012內容核准／Merge與舊0066數字碼、0071首驗等差異保留；PR103／104／105及brain32互相不能代正式發布或解鎖。 |
| 正式PR／Gate／Head | 本次no-Push／no-PR／no-Merge，正式編號、適用載體／隔離及精確Head覆核與核准按各自原規範完成，不偽造平台Checks。 |
| Runtime／工程 | 角色ACL／備援交回、送單審計、資料拒絕、真Consumer契約、TLS/RLS/Migration、客戶UAT及發布門檻均待另案原始執行證據；本次NOT_VERIFIED。 |

## 8. 來源Blob追溯附錄

SG01–SG16為本次新讀固定main；SG17–SG23為工程候選／dev必要入口，SG24–SG25為未生效PR105。附錄只登記路徑與雜湊，不把原始工程或敏感資料搬入腦庫。

| Source ID | 固定來源路徑 | Commit SHA | Blob SHA |
| --- | --- | --- | --- |
| SG01 | [xplore-kaleidoscope/AGENTS.md](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/AGENTS.md) | `d29780231e9a497edd69f0d1bc73e33a69ed84bc` | `470848698de92354371e717c2dd5ec1648762de9` |
| SG02 | [xplore-kaleidoscope/AI_RULES.md](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/AI_RULES.md) | `d29780231e9a497edd69f0d1bc73e33a69ed84bc` | `d978fad5749686b03c25efb2a173903519973ee4` |
| SG03 | [xplore-kaleidoscope/06_engineering/development-workflow.md](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/06_engineering/development-workflow.md) | `d29780231e9a497edd69f0d1bc73e33a69ed84bc` | `ca5e43796fcdb15b188cedac869a9490017a3962` |
| SG04 | [xplore-kaleidoscope/06_engineering/shared-modules.md](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/06_engineering/shared-modules.md) | `d29780231e9a497edd69f0d1bc73e33a69ed84bc` | `e19737b3a4875cd32d4b238417e4e61d8708a58e` |
| SG05 | [xplore-kaleidoscope/06_engineering/shared-module-development-standard.md](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/06_engineering/shared-module-development-standard.md) | `d29780231e9a497edd69f0d1bc73e33a69ed84bc` | `8fc70d1231db75421e1342f5d5ae9eed443f3132` |
| SG06 | [xplore-kaleidoscope/00_governance/repository-authority-split.md](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/00_governance/repository-authority-split.md) | `d29780231e9a497edd69f0d1bc73e33a69ed84bc` | `e2fbf30811452059418c9fa5b4eb7137dbe1f143` |
| SG07 | [xplore-kaleidoscope/00_governance/security-policy.md](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/00_governance/security-policy.md) | `d29780231e9a497edd69f0d1bc73e33a69ed84bc` | `8b422e74616406a24667256e31bc20cdefd46c64` |
| SG08 | [xplore-kaleidoscope/20_memory/01_COMPANY/decisions/2026-12-11-developer-codex-direct-authority.md](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/20_memory/01_COMPANY/decisions/2026-12-11-developer-codex-direct-authority.md) | `d29780231e9a497edd69f0d1bc73e33a69ed84bc` | `90464dacb689bd0074f1b545832d8c6403ef848f` |
| SG09 | [xplore-kaleidoscope/10_decisions/2026-12-11-git-governance-fixes.md](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/10_decisions/2026-12-11-git-governance-fixes.md) | `d29780231e9a497edd69f0d1bc73e33a69ed84bc` | `3879e46d3bf73202d8337a6ab6e586ea4c0ae3ca` |
| SG10 | [xplore-kaleidoscope/10_decisions/XK-DEC-0012-shared-modules-l1-extraction-and-productization.md](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/10_decisions/XK-DEC-0012-shared-modules-l1-extraction-and-productization.md) | `d29780231e9a497edd69f0d1bc73e33a69ed84bc` | `b942c92cc48bb467827d9c37d48eae0745907089` |
| SG11 | [xk-base/AGENTS.md](https://github.com/xk2022/xk-base/blob/0ad3599daea29bba2dcc1a2bfb3ef1e993ff9092/AGENTS.md) | `0ad3599daea29bba2dcc1a2bfb3ef1e993ff9092` | `6090946ea412ddb1a50b15f17e9f8422dfceed00` |
| SG12 | [xk-base/README.md](https://github.com/xk2022/xk-base/blob/0ad3599daea29bba2dcc1a2bfb3ef1e993ff9092/README.md) | `0ad3599daea29bba2dcc1a2bfb3ef1e993ff9092` | `3d93104e58f0c37dc64c207e3e0cc96b47174584` |
| SG13 | [xk-upms/AGENTS.md](https://github.com/xk2022/xk-upms/blob/012c17ae72061b51bc6af3e9dce2df8792db4244/AGENTS.md) | `012c17ae72061b51bc6af3e9dce2df8792db4244` | `6090946ea412ddb1a50b15f17e9f8422dfceed00` |
| SG14 | [xk-upms/README.md](https://github.com/xk2022/xk-upms/blob/012c17ae72061b51bc6af3e9dce2df8792db4244/README.md) | `012c17ae72061b51bc6af3e9dce2df8792db4244` | `cdcd4ec6e240d76d47a6f1def3e09fd375dc77b7` |
| SG15 | [xk-adm/AGENTS.md](https://github.com/xk2022/xk-adm/blob/5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a/AGENTS.md) | `5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a` | `6090946ea412ddb1a50b15f17e9f8422dfceed00` |
| SG16 | [xk-adm/README.md](https://github.com/xk2022/xk-adm/blob/5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a/README.md) | `5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a` | `944be6728a4e5adfaf81156cc5bc09f03a7f12b8` |
| SG17 | [xk-base/README.md](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/README.md) | `fae0903732a39b7275b1ad4b39cea6380ac732aa` | `23ded5a040f508906c4b9187b8171176745949bb` |
| SG18 | [xk-base/AGENTS.md](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/AGENTS.md) | `fae0903732a39b7275b1ad4b39cea6380ac732aa` | `d85da78faf9df2109a9a68f66302722f39d427c8` |
| SG19 | [xk-upms/README.md](https://github.com/xk2022/xk-upms/blob/87ecc19f200ea1bde366edf3680e0dd42cd63e8a/README.md) | `87ecc19f200ea1bde366edf3680e0dd42cd63e8a` | `8ef6b178f50b5e6882d3f2f24c55d07eb54803ce` |
| SG20 | [xk-upms/README.md](https://github.com/xk2022/xk-upms/blob/91dcb1a8a94c92a36320443705f6ab337af3a128/README.md) | `91dcb1a8a94c92a36320443705f6ab337af3a128` | `9c9b5539e4f42ce3858d03e05219cc18ddd7fc6d` |
| SG21 | [xk-upms/docs/evidence/sm004/security-advisories/review.md](https://github.com/xk2022/xk-upms/blob/91dcb1a8a94c92a36320443705f6ab337af3a128/docs/evidence/sm004/security-advisories/review.md) | `91dcb1a8a94c92a36320443705f6ab337af3a128` | `0bf50147da0ee7e33e69e0bc60eb92397bd49fd4` |
| SG22 | [xk-adm/README.md](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/README.md) | `f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded` | `d6e1454fcadec0db6d7be2e86ec24037746700f9` |
| SG23 | [xk-adm/AGENTS.md](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/AGENTS.md) | `f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded` | `f01b4d1fc313f31678f99119a9e2b34a12dac988` |
| SG24 | [xplore-kaleidoscope/06_engineering/development-workflow.md](https://github.com/xk2022/xplore-kaleidoscope/blob/5ddbad416c532513c452b44611a8c1538b537746/06_engineering/development-workflow.md) | `5ddbad416c532513c452b44611a8c1538b537746` | `4ec868d22b26e5d43e78b0a1a2840be4ba213a59` |
| SG25 | [xplore-kaleidoscope/10_decisions/2026-12-14-independent-document-review-carriers.md](https://github.com/xk2022/xplore-kaleidoscope/blob/5ddbad416c532513c452b44611a8c1538b537746/10_decisions/2026-12-14-independent-document-review-carriers.md) | `5ddbad416c532513c452b44611a8c1538b537746` | `41976ceaf437e3083057e46f636bd7b3d2b2351d` |

查核限制：必要來源原文與候選PR metadata已新讀；沒有重跑全歷史、全工程能力、平台設定或受限資料鑑識。新增現金支出NT$0；沒有其他repo、refs、設定、帳號或憑證異動，沒有部署、CI/CD、產品程式及事件處置。
