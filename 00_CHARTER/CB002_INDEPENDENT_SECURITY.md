---
status: pending
candidate_id: CB-ARCH-002/INDEPENDENT-SECURITY
kind: document
title: CB003本機獨立文件安全技術覆核
version: 3.0-local-review
basis_commit: 25d8c063354ef67e2aebc39171a861d0ab3e39fa
---

# CB-ARCH-003本機獨立安全技術覆核

- `local_review: PASS`：限下列固定候選的文件授權、資料最小化、來源效力與變更安全邊界。
- Base：`25d8c063354ef67e2aebc39171a861d0ab3e39fa`／Tree `8043ed7050912e51425d2c465115d3b98d9e88ce`。
- 最終受審核心Head：`745e45fb230cc5729e3014c915e7d1d9483299e9`／Tree `b0fc5e17eba7cf9fbc6e1216e95b15748c968910`。
- 初輪Head：`c9a0da8f9836f1314eda7b88fd503897bf0083a4`／Tree `21ca7c4a967ba0e54d50cff9f66166820b1d6e38`。兩筆新增Commit及原25歷史保留，沒有amend或重寫。
- 評閱任務：`/root/cb003_independent_security`，未參與本輪候選撰寫或修訂；只讀固定Git物件、需求、必要治理來源及原始檢查證據，僅寫本報告與自己的scratch。
- `formal_company_security_gate: NOT_VERIFIED`；`runtime: NOT_VERIFIED`；`release_readiness: NOT_READY_FOR_CHAIRMAN_REVIEW`；制度 `NOT_EFFECTIVE`。

本輪使用者明確授權非作者的本機文件／技術peer覆核，足以在此範圍獨立判定；不授永久公司SECURITY任用或Codex工具資格。共享模型、工具及工作區沒有冒稱實體ACL隔離；本評閱以指定Commit唯讀取證，未改候選，也未以無來源Docker／獨立OS條件新增通用Gate。前版CB002報告完整保留於原25相同路徑，不把舊Head結論移作本輪結果。

## 取證與原始結果

先讀凍結需求 [CB002_REVIEW_REQUIREMENTS](../07_TEMPLATES/CB002_REVIEW_REQUIREMENTS.md)、原25基準、正式資料與核准紅線；實讀17個變更檔的新增／刪改內容及受影響前後文，再核修正Head的6檔增量。作者驗收表、`cb003-author-validation.json`及分工檢查log只作待核輸入，沒有作安全結論本身的證據。

本評閱者自行用connector讀回六庫main ref與git/commit真Tree，原觀測窗口為xplore `064c8fd1ff3f28d3da7421dac6d7d4ae57ec8227`／`085681e4fd6b44bd41d2a49565ad11fb94039f0d`，其餘五庫與來源登錄吻合。另親讀該固定來源的Codex專屬決議、DEC0015載體候選、AGENTS、DOC0077全文與DOC0046 L1–210；Blob分別為`90464dacb689bd0074f1b545832d8c6403ef848f`、`41976ceaf437e3083057e46f636bd7b3d2b2351d`、`21fca27fd96514bfc64dbcf90d41d01e6efe472e`、`93c78c090963802def516989c31e5a7a972e859b`、`a4f172b031472b6c4e2f63bae4e4283962c53a3e`。自行重算共享cache的8份完整必要治理文件，8／8與原Git Blob精確一致；DOC0072摘錄未當完整Blob。

後續最新xplore `7753f87504edbc6d2144185f21f23e4fb83d10b5`／真Tree `d15127f9729d3463f77bcb52e59e7772760135e9`，由獨立QA提供原始connector metadata，本評閱沒有另抓新增evidence正文。親自解析其兩棵未截斷tree與git/commit回應重算：第一父節點為064；14個必要治理Blob全同；45新增檔均在指定evidence前綴，0修改、0刪除。最終候選正確分列latest ref、064正文原證及較早open-PR觀測時間，沒有聲稱新增evidence、Gate或hold內容已驗。

自己的原始證據集中於`/workspace/scratch/cb003-security/`：`independent-source-readback.json`、`source-cache-blobs.json`、`verify-c9a0da8f.json`、`verify-745e45fb.json`、`scan-c9a0da8f.json`、`scan-745e45fb.json`及`manual-classification-745e45fb.json`。後續metadata的原提供者與時間見`/workspace/scratch/cb003-qa-remote-readback.json`及`cb003-qa-source-observation-time.json`；只使用其治理／Git metadata，不讀新增Blob payload或業務patch。上述本機位置不冒稱遠端持久證據。

## 發現、修正與新Head重驗

本評閱未另確認未修的安全缺陷。初輪固定物件檢查18項通過，只證保留與結構，沒有據此先給最終安全PASS。獨立QA後來提出下列語義缺陷，作者修正後，本評閱重新取固定實文及完整歷史掃描才作最終判定。

| 來源／位置 | 初輪問題 | 最終固定Head獨立安全重驗 |
| --- | --- | --- |
| QA `Q-003-01`；遷移§5.1及驗收C02 | S0(t)若解為切換後DEVELOPER剩餘scope，會把legacy餘額循環當上限，誤拒合法移轉。此項由QA發現，不冒稱安全首次發現。 | FIXED。t0須為真正移轉前由原授權／配置原件與有權核准固定的可移轉baseline；正常扣轉不把上限縮成legacy餘額。原期限、真正撤回、縮權或新hold仍限制整個lineage，不能用歷史最高額、假稱移轉或身份映射消掉限制。原值未知仍不啟用；G_legacy及全部legacy_allocated另計。兩候選引用同一§5定義，不分裂成第二套上限。 |
| QA來源漂移；Ref／共用對齊§12 | 064之後main前進，需分開最新可見ref與原正文取證時點。 | FIXED。以原始tree metadata重算14／14同Blob與45／0／0檔案增量；原窗口與較後收據均留存，沒有藉新增evidence補認正式PASS或事件解除。 |

## 實文授權及資料邊界判定

以下PASS只指文件對正常／越界輸入有明確的責任、原證、拒絕及交還條件，不是操作測試。

| 要求 | 固定實文及獨立判定 |
| --- | --- |
| 12方向與正式Head | 決議§1–2逐列D01–D05=B、U01–U06=A、U07=B，保存來源、排除、Owner、缺證及生效條件。方向核准不變grant、正式Head COMMENT或遠端授權，不再重問同一選項。PASS。 |
| 兩工程角12維／兩候選 | 遷移§5及兩份permissions候選各12維；`activation_eligible=false`、實際移轉未准。原DEVELOPER專屬決議仍有效，兩份需各自精確核准及必要權威更新／效力讀回；產品角不借平台grant寫共用庫。PASS。 |
| scope及容量守恆 | scope聯集含legacy且逐維含帳號、載體、資料、repo/ref、環境、期限及grant lineage；另對席次／帳號／並行／API／Token／速率逐項加總。legacy包含全部保留可用、已用及預留配置；未知不填數、不配置，同grant／資源槽／工作包不得舊新雙啟。S0修正亦未放鬆真正縮權。PASS。 |
| OPS六角色逐26動作 | 權限§6逐列原動作／Owner、成果主責、文書／協調／操作邊界、資格、核准及缺證。付款、簽約／用印、資金／開票、部署／復原、CI、正式DB與GM核心write不整包繼承；存量由原具權者在仍有效scope續作，過期／hold仍停相依動作。PASS。 |
| 17角色真實載體 | 權限§7的17×10欄明分Role/history、真ID、帳號、能力、grant、啟停、備援及原證。102個實體證據格皆NOT_VERIFIED；state schema／名字／共用連線與本Codex環境不充Grok配置。未知不推空grant、停用或允許；本輪未改配置。PASS。 |
| Stage7與合約 | GM路由§4七類各有成果主責／交接／停手，方向已准但制度未效；不新狀態、排程、24x7或免費承諾。Stage0–6、合約、保固與原30天／9個月節點保留。PASS。 |
| 六庫、pending與真Merge | 來源Ref／共用對齊§9–12分latest、正文Blob、效力、精確Head原評論及過渡；DOC0046／AGENTS／DEC0015的pending新增不自授角色工具資格。DOC0077／DEC0012真Merge與原核准不被抹除，歷史雙覆核缺證、逐案過渡及契約衝突不自行裁決或補PASS。PASS。 |
| U07原Owner與hold | 共用對齊§11逐H01–H04／E01保留原Owner位置、範圍、依據、處置與解除原證；身份缺證明列未驗。SEC104、UPMS HIGH、ADM法律／契約／分發／後端與發布條件未由Merge／去敏解除；不接受殘留、不撤憑證或清史，也不擴為無關文書禁令。PASS。 |
| private／company隔離 | 私人Ledger只增版本／比較收據，原21來源與13點資料物件不變；不重搬私人正文、任務／state實值。原交接契約與資料紅線逐Blob保留，原始Blob與去敏摘要不混稱；V3完整核准原件仍NOT_VERIFIED，不以APEXv2／13點PASS代替。PASS。 |
| Token十項 | AI_SYSTEM_OPS§四沿AI-OPT既有附件，不建第二正式角色契約。mandatory／必要全文、安全、驗收、核准、失敗→修正→重測及原證不得因省Token省略；Hash／cache不代ACL、撤回或hold。宿主四能力未驗、usage缺值用null，實際省率NOT_MEASURED；無Prompt／Runtime／A/B實作。PASS。 |
| 正式發布與四類驗收 | 決議§5／8／9先GM原案與正式號，不借CB／Issue或他案號；Checks未知不視未設定，有限補償需原核准／範圍／期限與前後驗收。正式資格、精確Head COMMENT／董事長核准、當時有效Merge及生效讀回缺證不填PASS；本機peer、文件、正式Gate、Runtime分開。PASS。 |

人工用反例重核：保留舊全額再配兩新額度、只核平台即啟產品、同grant重送、只有UAT批准卻部署PROD、OPS草稿變付款／代簽、state working變有效grant、同SHA但撤准／新增hold、以合併／去敏解除事件、短卡跳mandatory與字元冒Token。固定條文均要求停止相依越界動作、回查原證與原Owner，合法文書可續作；未向真工具或Bot送測試請求。

## 固定物件保留與新增歷史敏感分類

自行執行`verify_fixed.py <Head> <output>`，最終19項固定物件檢查全通過：17角色×16章、15Skill、組織／RACI／協作、原安全／核准與共用／跨域契約、19legacy所在§2–4、權限§1–5、Stage0–6 prefix與AI原§一–三、原36情境逐byte／逐行保留；原私人Ledger及完整遠端歷史snapshot相等。原三個CB002 artifact SHA256重算不變。結構檢查另證OPS26、17列102實體未知及兩個12維非生效候選；語義判定另由上表實讀完成，沒有用欄數代替安全分析。

掃描Base→最終Head完整17檔、1,894新增行，含兩個新增候選；並分別掃兩筆新增reachable Commit相對第一父節點的全部新增行及Commit message，涵蓋中途加入後刪除內容。初Commit 1,853新增行；修正Commit 50新增行，後者13類模式皆0。完整diff SHA256為`2e56cfaa7126ac55b20e6dde90add2efa3e871260ba1f8a9e8371efce4a95829`；`git diff --check <Base> <Head>` exit0、輸出0行。

| 類別 | 最終新增差異命中／人工分類 |
| --- | --- |
| 私鑰／供應商Token／URL內憑證／JWT／秘密賦值 | 五類各0。 |
| Email／身分格式／手機／IPv4 | 四類各0。 |
| 八位數識別形狀 | 2；私人來源Ledger治理branch日期後綴，非個人日期或識別實值。 |
| 長數字識別形狀 | 19；18個GitHub來源評論／review URL組件及1個Repo metadata識別，無銀行帳號實值。 |
| 私人帳號標籤形狀 | 7；4個既有治理basename連結與3個JSON schema key，無私人帳號身份。 |
| 受限客戶標記 | 新增差異0；正式資料禁令原Blob保留。 |

每筆分類、Commit／Blob、path及line保存在自己的去敏JSON，沒有輸出秘密／個資命中值；人工另核私人帳號、親友姓名／個人日期、家庭健康財務及客戶簽名／名單本體，未確認新增受限實值。掃描不是全歷史／外部來源鑑識或供應商留存清除證明；沒有遠端驗憑證、重取受限業務patch或擴讀新evidence payload。

## 最終界限與報告組裝

`MANAGEMENT_DIRECTION_APPROVED`；`LOCAL_PREPARATION=PARTIAL`；`UPSTREAM_ALIGNMENT=NOT_VERIFIED`；`FORMAL_GATE=NOT_VERIFIED`；`RUNTIME=NOT_VERIFIED`；`RELEASE_READINESS=NOT_READY_FOR_CHAIRMAN_REVIEW`。本機安全技術PASS不改任何缺證、事件或正式資格。真scope／容量／載體／ACL、V3全文、GM原案／配號、平台有效基線與正式精確Head流程仍待原證；本評閱未執行Runtime、部署、恢復CI、帳號／憑證異動或hold處置。

本報告對固定核心745e45fb作結論；兩獨立報告納入後的組裝Head，須另以外部讀回記錄核核心Blob未變、兩報告實際納入、完整Base差異及新增reachable歷史敏感分類。本文不循環嵌入自身Hash，也不預填尚未產生的組裝結果；原始腳本與分類可在該新Head重跑。沒有Push／PR／Merge或其他repo寫入，新增現金NT$0；既有實際模型帳務UNKNOWN。
