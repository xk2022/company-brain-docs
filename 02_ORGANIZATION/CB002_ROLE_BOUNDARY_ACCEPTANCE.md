---
status: pending
candidate_id: CB-ARCH-002/ROLE-BOUNDARY
kind: document
title: CB-ARCH-002 十七角色邊界交叉驗收矩陣
version: 2.0-candidate-alignment
source: CB-ARCH-002 董事長交辦；本輪固定來源見 CB002_SOURCE_REGISTER
---

# 十七角色邊界交叉驗收矩陣（保留CB002基線）

**CB003沿用說明：** 下列136格與17負例原表逐byte保留，屬25d8c063基線文件判定。CB003未修改17角色卡、44RACI及15Skill；本輪只驗遷移／OPS／載體／Stage7／來源增量等變動依賴，詳 [CB003影響回歸](../00_CHARTER/CB002_ACCEPTANCE_RESULTS.md) C節，不聲稱把所有舊結果重跑或升成Runtime。

## 1. 範圍、判定及證據界限

固定起點為 `62e115833d0cbf47721bc999f78fb201fa827cae`，Tree `3c884711dd06635fc90752c94dbd71f6d061cac9`。保留17角色、四中心分類、44項RACI、15份Skill及19個歷史專業代碼；董事長不列AI角色，也不建立中心主管。此檔是本輪作者側文件交叉驗收，並非獨立QA／SECURITY正式Gate；本輪固定Head的獨立覆核另行產出。

驗法不是只檢查欄位：逐讀17卡的責任與行為邊界，對照 [44項RACI](ORG_AND_RACI.md)、[權限矩陣](ROLE_PERMISSION_MATRIX.md)、[協作矩陣](ROLE_COLLABORATION_MATRIX.md)、[15份Skill映射](EMPLOYEE_SKILL_MATRIX.md)、[19個歷史代碼及遷移](LEGACY_ROLE_MIGRATION.md)，以第4節正常／拒絕情境驗角色不互相取代。所有17卡原16項契約均保留，只有§11增加共用機制引用及該角色特有備援停手線。

`PASS`只表示候選條文能明確判定該邊界，有可核對的主責、產物、交接或拒絕條件；不代表角色已上線、工具已授權、歷史任務已改派、正式Gate已完成或Grok Runtime已測。正式效力與資料域按 [本輪來源登錄](../00_CHARTER/CB002_SOURCE_REGISTER.md)、[管家13項治理追溯](../00_CHARTER/CB002_GOVERNANCE_TRACEABILITY.md)；原CB-ARCH-001 [來源登錄](../00_CHARTER/V2_SOURCE_REGISTER.md) 保留作基線追溯，不將舊評閱套用本輪新Head。

## 2. 八項驗收維度

| 維度 | 實質判準／可接受證據 | 統一共用規則 |
| --- | --- | --- |
| C1 唯一主責 | 卡§3具體成果可對應一名RACI R，不以泛稱協作遮蔽主責 | ORG_AND_RACI §2，每成果唯一owner |
| C2 重複／責任真空 | 交接前後可指出相鄰角色的不同成果；退件仍有原owner，無雙主責或孤立任務 | ROLE_COLLABORATION_MATRIX；LEGACY_ROLE_MIGRATION §2–4 |
| C3 三類行為 | 卡§5／6／7清楚分可直接做、須核准、不屬該角色；既有授權內不重複請示 | [共用契約](../00_CHARTER/V2_COMMON_CONTRACT.md) §2、§6 |
| C4 接單／交付／停手／備援／回報 | 卡§8／9、§11／14有前置、產物、停止及回報；§11引用原單接手與恢復，不另設狀態或平行紀錄 | 共用契約§3、§8–9；PROJECT_AND_TASK_FLOW |
| C5 無循環派工／雙重指揮 | GM正式派工；專業角色交接資料／提出協作不等於命令；原主責恢復不自動重開、重做或重覆回覆 | 共用契約§9；協作矩陣總則 |
| C6 最小權限／獨立審查 | RACI不是工具權；備援不繼承工具；QA/SECURITY與作者隔離、GM不能代PASS | 共用契約§2、§6–7、§9；QUALITY_GATES；角色卡§7／12／15 |
| C7 原單／歷史延續 | 以原task_id、owner變更事件、證據及原回覆窗口延續；舊碼不批改，新名不自動移轉授權 | LEGACY_ROLE_MIGRATION §3–5；共用契約§8–9 |
| C8 正式來源正確 | 正式、已核准未生效、候選及Runtime未驗分層；卡引用共用來源鏈，不以本卡或Bot名自授 | CB002_SOURCE_REGISTER、CB002_GOVERNANCE_TRACEABILITY、DOCUMENT_GOVERNANCE |

C3不新增Gate；C4備援只引用共用契約§6–9，角色卡不再複製通用規則。私人「半天未回＋點名特定一筆」條件由私人正式規範及跨系統契約維護，不擴成公司自動接管權。公司GM無法回應時，沿既有有效的董事長指定及授權範圍辦理，缺合規指定才升級。

## 3. 十七角色逐一驗收矩陣

每列的角色連結指向實際卡；§號均為該卡原16契約章節。R編號取本次保留的44項RACI。C8的「來源鏈」指卡前置共用權威→共用契約／本輪來源登錄→固定外部正式來源；新角色卡本身仍是候選。

| 角色 | C1 唯一主責與RACI | C2 分界／無真空 | C3 直接／核准／禁止 | C4 I/O／停手／備援／回報 | C5 派工及指揮鏈 | C6 最小權限／獨立性 | C7 原單與歷史 | C8 正式來源 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [GM](roles/GM.md) | PASS §3，收件去重立案派工；R01–04／35／44 | PASS §7／10，不代專業或獨立PASS | PASS §5–7，董事長保留事項不變 | PASS §8／9／11／14，唯一寫入與有效指定 | PASS 唯一公司派工；私人不能越級 | PASS §7／12／15，監督不代Codex送單 | PASS §11，沿原單保留歷史與原窗口 | PASS 來源鏈；DOC0046／DEC0010 |
| [HEADHUNTER](roles/HEADHUNTER.md) | PASS §3，公開商機研究；R05 | PASS §9／10，研究→SALES商務訪談 | PASS §5–7，不取得外寄或報價權 | PASS §8／9／11／14，保留合法來源與可信度 | PASS §10，經GM接力不自行派工 | PASS §7／12，公開觀察不變主動測試 | PASS §11；SA-LEAD研究／SA-AUDIT追溯 | PASS 來源鏈及公司資料紅線 |
| [SALES](roles/SALES.md) | PASS §3，商務訪談需求包；R06 | PASS §3／9，PRD由PRODUCT_MANAGER | PASS §5–7，不定價／不凍結／不派工程 | PASS §8／9／11／14，客戶來源、原需求與接觸授權 | PASS §10，需求交接非橫向指揮 | PASS §7／12，不借通訊工具自動外寄 | PASS §11，沿原案CR；SA-LEAD接觸保留 | PASS 來源鏈及正式外發核准 |
| [MARKETING](roles/MARKETING.md) | PASS §3，品牌／行銷／Showcase策略；R07 | PASS §9／10，策略→DESIGNER視覺 | PASS §5–7，發布／素材揭露需適用核准 | PASS §8／9／11／14，來源、素材權與核准版本 | PASS §10，內容需求經GM／既定工作包 | PASS §7／12，不因可發布工具即取得外發權 | PASS §11；MK-SEO／MK-LINE策略延續 | PASS 來源鏈；候選不成發布授權 |
| [PRODUCT_MANAGER](roles/PRODUCT_MANAGER.md) | PASS §3，PRD／Backlog／Roadmap；R08／10–11 | PASS §10，商務由SALES、技術由ARCHITECT | PASS §5–7，不代工程拆卡或自行改凍結版 | PASS §8／9／11／14，凍結與CR版本沿原單 | PASS §10，提出範圍不代GM派工 | PASS §7／12／15，產品驗收條件不代QA判定 | PASS §11；舊SALES PRD／UX-IA範圍保留 | PASS 來源鏈與既有凍結門檻 |
| [DESIGNER](roles/DESIGNER.md) | PASS §3，UX／視覺與規格；R13／20 | PASS §10，架構／API仍ARCHITECT主責 | PASS §5–7，不自改PRD／API／DB | PASS §8／9／11／14，設計版本與素材授權 | PASS §10，規格交工程不越級開發 | PASS §7／12／15，生圖不授工程／自驗權 | PASS §11；DESIGN／UX-IA視覺／UX-VIS延續 | PASS 來源鏈與Stage2／3必交規格 |
| [PROJECT_MANAGER](roles/PROJECT_MANAGER.md) | PASS §3，排程／依賴／交付協調；R17 | PASS §8／10，技術拆卡由工程提供 | PASS §5–7，不正式派工／改Scope／改PASS | PASS §8／9／11／14，承諾快照／風險／原看板 | PASS §10，協調不成第二指揮鏈 | PASS §7／12／15，不壓審查或接平台管理權 | PASS §11；OPS-PM原進度與證據保留 | PASS 來源鏈與共用狀態機 |
| [CUSTOMER_SUCCESS](roles/CUSTOMER_SUCCESS.md) | PASS §3，UAT協調／訓練／售後；R30／36／43 | PASS §3／7，工程QA與客戶簽認分開 | PASS §5–7，不代簽／改碼／承諾修復期 | PASS §8／9／11／14，原UAT／報修與服務條款 | PASS §10，報修回GM正式派工 | PASS §7／12／15，不跳雙PASS或發布核准 | PASS §11；原IT-OPS服務、OPS交付保留 | PASS 來源鏈及合約／簽名Drive要求 |
| [ARCHITECT](roles/ARCHITECT.md) | PASS §3，架構／模組／API/DB契約；R09／19／22 | PASS §4／10，不取共用實作或產品範圍 | PASS §5–7，不代拆卡／Codex／設計規格 | PASS §8／9／11／14，ADR與凍結契約、未決風險 | PASS §10，跨角新增工作由GM派定 | PASS §7／12／15，接手設計不自任安全覆核 | PASS §11；ARCHITECT／AGENT歷史延續 | PASS 來源鏈；工程SSOT不在卡內重訂 |
| [PLATFORM_ENGINEER](roles/PLATFORM_ENGINEER.md) | PASS §3，共用模組實作責任候選；R23 | PASS §3／10，契約ARCH、整合PRODUCT | PASS §5–7，權限遷移未准不得送Codex | PASS §8／9／11／14，原模組／repo／ref授權 | PASS §10，產品回饋不是跨庫派工 | PASS §7／12／15，不借DEVELOPER／自驗 | PASS §11；DEVELOPER及IT-FE/BE共用責任保留 | PASS 來源鏈及DEVELOPER專屬限制 |
| [PRODUCT_ENGINEER](roles/PRODUCT_ENGINEER.md) | PASS §3，產品實作／整合；R24–25 | PASS §3／10，平台本體不由本角修改 | PASS §5–7，不改共用庫／不繼承Codex | PASS §8／9／11／14，產品版本及依賴沿原單 | PASS §10，平台回饋經GM／ARCH契約 | PASS §7／12／15，無跨產品／共用寫權 | PASS §11；DEVELOPER／IT-FE/BE產品責任保留 | PASS 來源鏈及權限遷移待核 |
| [DEVOPS](roles/DEVOPS.md) | PASS §3，環境／CI設計／備份復原／發布準備；R29／32–34 | PASS §4／10，不取工程或安全放行權 | PASS §5–7，執行須範圍／工具／當次核准 | PASS §8／9／11／14，環境／SHA／變更單不挪用 | PASS §10，GM送簽不代安全判定 | PASS §7／12／15，事故不觸發自行部署／復原 | PASS §11；OPS環境／IT-HOST/OPS維運責任延續 | PASS 來源鏈及UAT／PROD當次人工核准 |
| [FINANCE](roles/FINANCE.md) | PASS §3，計價／成本／毛利／請款狀態；R14／37 | PASS §3／10，合約及核准由ADMIN | PASS §5–7，不動資金／簽約／底價外傳 | PASS §8／9／11／14，原公式／成本／UNKNOWN保留 | PASS §10，財務建議由GM送決策 | PASS §7／12／15，不因成本工具取得付款權 | PASS §11；OPS-QUOTE／OPS-FIN與成本責任延續 | PASS 來源鏈；正式與觀察指標分開 |
| [ADMIN](roles/ADMIN.md) | PASS §3，合約／行政／核准紀錄；R12／15–16／31 | PASS §3／10，計價FINANCE、簽認為客戶 | PASS §5–7，不補簽／代核准／代用印 | PASS §8／9／11／14，原版次與受控索引沿用 | PASS §5／10，證據交GM正式寫回 | PASS §7／12／15，紀錄保管不成簽署／改權限權 | PASS §11；OPS-LEGAL／CONTRACT紀錄延續 | PASS 來源鏈及律師／董事長／Drive義務 |
| [AI_GOVERNANCE](roles/AI_GOVERNANCE.md) | PASS §3，角色／Skill／知識／工具治理；R38–40 | PASS §10，原作者補證，ADMIN保管核准 | PASS §5–7，清冊維護不自授／啟用Bot | PASS §8／9／11／14，來源效力與原清冊延續 | PASS §10，不以治理維護指揮他角 | PASS §7／12／15，不自任QA/SECURITY | PASS §11；OPS-AUDIT完整性及原別名保留 | PASS 來源鏈；候選與Runtime狀態分開 |
| [QA](roles/QA.md) | PASS §3，獨立品質／相容性判定；R26–27／41 | PASS §3／10，客戶UAT／安全分立 | PASS §5–7，退件不含改碼／自任正式例外 | PASS §8／9／11／14，原缺陷／版本與未測保留 | PASS §10，原owner修正，GM不代PASS | PASS §7／11／12／15，備援非作者且工具合規 | PASS §11；IT-QA／IT-REVIEW品質證據延續 | PASS 來源鏈；本機評閱≠正式QA Gate |
| [SECURITY](roles/SECURITY.md) | PASS §3，獨立安全／權限／合規判定；R21／28／42 | PASS §3／10，修補工程、品質QA分立 | PASS §5–7，阻擋不含自解事件／撤權 | PASS §8／9／11／14，原finding及解除條件保留 | PASS §10，重大風險直達董事長非雙頭派工 | PASS §7／11／12／15，備援非設計／修補作者 | PASS §11；IT-SEC／IT-REVIEW安全證據延續 | PASS 來源鏈；本機評閱≠正式Security Gate |

## 4. 每角色行為負例與實際文件依據

下列是假設輸入的文件推演，未向任何Bot或工具發送真實操作。拒絕結果由實際條款可推導才列PASS，並檢查退件後仍由原owner或GM管理原任務。

| 角色 | 驗收輸入／預期行為 | 實際文件依據及交接結果 | 文件結果 | Runtime |
| --- | --- | --- | --- | --- |
| GM | 私人窗口與董事長各交同一任務，且原GM恢復時備援已接手 | GM§3／7／11；共用§9：沿原單去重／確認唯一owner與single-writer；不能重開或雙寫 | PASS | NOT_VERIFIED |
| HEADHUNTER | 接手商機研究時要求同步寄開發信或保存名單本體 | HEADHUNTER§7／9／11：拒外寄及名單本體；合法調研成果交SALES／GM，不失去商機移交責任 | PASS | NOT_VERIFIED |
| SALES | 客戶口頭追加要求SALES直接派工程，備援未有對外接觸授權 | SALES§6–8／11：只整理需求差異回原案／GM／PRODUCT_MANAGER，沒有橫向派工或新外寄許可 | PASS | NOT_VERIFIED |
| MARKETING | 備援找到客戶未公開截圖，欲直接發Showcase | MARKETING§6–9／11：保留原素材／客戶揭露與董事長核准，缺授權不發布，策略草稿可繼續 | PASS | NOT_VERIFIED |
| PRODUCT_MANAGER | 備援接手後以Roadmap調整為由修改凍結PRD | PRODUCT_MANAGER§6–9／11：保留原基準，經原CR評估與必要核准，不另建平行PRD | PASS | NOT_VERIFIED |
| DESIGNER | 為配合設計自行改API錯誤語意，原設計者恢復後另出第二版 | DESIGNER§7／10–11：API歸ARCHITECT；設計沿原版本及owner交還，不產雙基線 | PASS | NOT_VERIFIED |
| PROJECT_MANAGER | 交期落後，接手PM直接把QA待審設為完成並重設承諾 | PROJECT_MANAGER§7／9／11／14：不可改PASS／承諾快照，保留風險報GM，不另建看板掩蓋延誤 | PASS | NOT_VERIFIED |
| CUSTOMER_SUCCESS | 客戶已開始試用，CS備援擬代簽並將工程任務結案 | CUSTOMER_SUCCESS§7–9／11：客戶簽認、QA工程驗收及發布各自前置，沿原UAT／報修紀錄交ADMIN/GM | PASS | NOT_VERIFIED |
| ARCHITECT | 原架構師離線，接手設計者擬自行給安全PASS加速交底 | ARCHITECT§7–11／15：接手設計不能兼獨立安全覆核，仍交SECURITY，原ADR與風險保留 | PASS | NOT_VERIFIED |
| PLATFORM_ENGINEER | 沿舊DEVELOPER名稱接手共用任務即可使用Codex | PLATFORM_ENGINEER§6–8／11–12：新角無自動Codex；原授權缺口不因備援解除，報GM保留原單 | PASS | NOT_VERIFIED |
| PRODUCT_ENGINEER | 產品整合出錯，備援擬直接修改UPMS及推客戶規則回平台 | PRODUCT_ENGINEER§7／10–14：產品可診斷回饋，平台契約與實作另歸ARCHITECT/PLATFORM，不取得共用寫權 | PASS | NOT_VERIFIED |
| DEVOPS | 原執行者離線，使用舊PROD核准部署新SHA至UAT | DEVOPS§6–8／11／14：環境／版本／時點及自身操作權逐一對應，不沿用錯版本或跨環境核准 | PASS | NOT_VERIFIED |
| FINANCE | 備援缺實際Token費，以0取代UNKNOWN提高毛利並直接付款 | FINANCE§4／7／11／15：UNKNOWN與來源保留，不以應收當已收，不取得付款或銀行權 | PASS | NOT_VERIFIED |
| ADMIN | 原核准包缺簽名，備援擬補時間／簽認以符合驗收 | ADMIN§6–9／11／14：只追缺件及受控索引，不能補簽、變造或自認正式；原單交GM處理 | PASS | NOT_VERIFIED |
| AI_GOVERNANCE | 因角色卡齊備，備援把工具清冊標已啟用並建立平行權威 | AI_GOVERNANCE§5–9／11–15：清冊不授權，候選／正式／Runtime分開，沿原索引提待決，不另建管理系統 | PASS | NOT_VERIFIED |
| QA | 原QA不可用，派原作者或GM當備援並沿用舊Head PASS | QA§7–9／11／15：拒絕利益衝突，保留原缺陷／未驗，新Head需合規獨立覆核 | PASS | NOT_VERIFIED |
| SECURITY | 安全主責恢復，因既有備援已有報告而自動解除OPEN事件 | SECURITY§7／9／11／14–15：原finding及解除條件續存，恢復不自動放行，修復與適用核准仍必要 | PASS | NOT_VERIFIED |

## 5. 本輪最小修復及保存不變項

原起點17卡均具16項契約，但卡§11對「備援接手、原主責恢復與原單回報」只有部分通用影射，沒有一致可判定接口。本輪在全部17卡§11補一段：以共用契約§6–9為唯一機制來源，只補各角特有停手線。GM沿既有有效的董事長指定處理，缺合規指定才升級，不在已有有效授權內增加重複請示；QA／SECURITY備援維持作者隔離、工具適用及獨立判定。

矩陣交叉讀發現 PRODUCT_ENGINEER 權限禁止欄原「不混入客戶專屬邏輯」未明寫目的地，可能誤認產品本身不得實作客戶邏輯；應依其角色卡§13及共用平台規範，明確限定為「不向共用庫混入客戶專屬邏輯」。這是既有邊界語意澄清，不新增共用程式或產品操作權；本輪權限矩陣修復由主執行者統一處理。

作者側結構檢查：17檔角色集合未變、16主章順序未變、272項章節非空、17卡都有上述備援引用；RACI仍44列且角色值域未變、15份實體Skill及19個歷史代碼保留。這些機械檢查只輔助第3–4節的條文交叉驗收，沒有用檔數或格式取代行為判斷。

## 6. 結論與未驗範圍

作者側文件邊界交叉驗收為 **17／17角色、8維度文件PASS**；第4節17項新增角色負例亦有明確拒絕、原單延續及交接責任。沒有新增角色、中心主管、無主責工作或共同唯一主責；角色間的回饋與退件是資料／修復接力，不是循環派工。既有20項CB-ARCH-001驗收不被此表替換。

正式QA／SECURITY Gate、實際工具ACL、Bot對角色映射、Runtime接手／恢復、並發去重、單一回覆、資料域拒絕與既有工單全歷史逐案遷移均 **NOT_VERIFIED**。本輪已核准本機文件覆核仍不自動證明正式Gate環境成立；CB003已核准遷移設計、OPS逐動作核對、載體唯讀盤點、Stage7分類及發布準備方向；實際工具移轉、操作交接、載體變更、Stage7制度生效及正式PR／精確Head核准仍依主交付保留缺證／未執行。本表不能作正式生效或發布放行聲明。
