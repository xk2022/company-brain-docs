# Stage 0–7 對齊與共用十二狀態生命週期

> **CB-ARCH-001｜V2.0 文件候選，尚未正式生效。** 保留歷史編號 `XK-DEL-001`。17角色均使用本單一生命週期；角色卡只定義角色特有輸入、產出與停止條件，不各創狀態。Stage7為新增營運分類候選，非新增任務狀態。此頁不構成本次對正式系統之操作授權。

共用權限與資料規則見 [V2 共用契約](../00_CHARTER/V2_COMMON_CONTRACT.md)；品質門檻維持 [QUALITY_GATES](QUALITY_GATES.md)；完整Stage必交項見 [GM派工路由](../01_EXECUTIVE/GM_ROUTING_MANUAL.md)。未生效前正式基線適用，不得以候選降低門檻。

## 1. 十二狀態及必要證據

| 狀態 | 進入條件／必要證據 | 可流向及責任 |
|---|---|---|
| `RECEIVED` | GM校驗來源、去重、立唯一編號；來源與關聯索引 | GM → ANALYZING；取消由董事長確認 |
| `ANALYZING` | 需求、範圍、資料、成本與權限缺口分析；Stage0資料夾及立項評估 | GM → ASSIGNED；觸紅線 → APPROVAL_PENDING；依賴不足 → BLOCKED |
| `APPROVAL_PENDING` | GM提出指定範圍／版本／SHA的核准請求，列風險及未完成Gate | 有效核准後由GM回適用階段；未核准維持等待，不預先執行；拒絕依指示修正或取消 |
| `ASSIGNED` | GM正式派工，唯一owner、獨立reviewer、Skill、輸入／輸出、資料／工具界線與期限齊全 | owner確認接受 → IN_PROGRESS；輸入缺漏退回GM分析／BLOCKED |
| `IN_PROGRESS` | owner依授權執行並提交進度／證據變更包 | 完成GATE1及證據 → REVIEW；依賴／安全／權限問題 → BLOCKED或APPROVAL_PENDING |
| `REVIEW` | GATE1原始日誌及產出可追溯，凍結版規格、實際產出、測試日誌交獨立QA／SECURITY | 獨立FAIL → REWORK；Gate2未齊不得接受；GM GATE3及適用核准齊後 → ACCEPTED |
| `REWORK` | reviewer列明缺陷、證據、預期／實際結果；`rework_count + 1` | 原owner修復後重交；累計≥2 → BLOCKED及董事長升級；不得無限重派 |
| `ACCEPTED` | GATE1–3及適用合約／UAT／發布核准均有硬證據；GM正式記錄驗收 | 文件／成本／歸檔／回報齊後 → CLOSED；發現證據失效應重啟關聯任務或依風險BLOCKED，保留原紀錄 |
| `CLOSED` | GM確認交付、成本／有效時薪、知識摘要、後續服務與核准索引已歸檔，原入口已回報 | 後續需求另立關聯任務，不批次改寫歷史工單 |
| `BLOCKED` | 依賴、權限、重大品質／安全風險或返工熔斷；列阻擋ID、影響與恢復條件 | GM暫停受影響工作、升級董事長；具有效解除／修復證據後回適用狀態，GM不能代安全審查PASS |
| `CANCELLED` | 董事長確認取消，附理由、未完責任與資料處置索引 | 保留紀錄，不刪除；再開需新關聯任務 |
| `FAILED` | 不可恢復失敗、影響及根因證據，GM回報董事長 | 保留全部原因與經驗；後續改善另立關聯任務 |

狀態變更包由執行者或審查者提出，**僅GM對公司核心 `20_memory` 工單／看板／核准索引正式寫回**，依 `AI_SYSTEM_OPS.md` 單一寫入者規則；角色不得因「即時回寫」而取得他庫寫權。按 [共用契約§8及§8.1](../00_CHARTER/V2_COMMON_CONTRACT.md) 依專案適用存放規則更新原repo／原主Issue及必要核心摘要，不為每次草稿往返反覆改總部或新建平行看板。GM在必要核心回寫節點同步 `working_memory_summary`：目前狀態、已完成、未完成、重要決策、下一步、檔案路徑、owner/reviewer、相關阻擋與SHA。回報UNKNOWN或NOT_VERIFIED時保留缺口，不虛報已測。

## 2. 接單、退件與跨角色接力

1. 接單先檢查GM派工來源、凍結版本、必要輸入、資料授權與工具權；不合規輸入列缺口退回GM，不私下跨角色補權。
2. 每項交付含需求ID／版本、檔案與SHA、執行紀錄、自測、風險／未驗項；下游核對後接收，缺件可拒收並列補件責任。
3. QA／SECURITY分別對其品質／安全結論負責。參與設計或實作的人員不能審同一產出；不得直接代改，FAIL交原owner修復。GM不能改寫PASS／FAIL。
4. 進入REVIEW只表示送審；文件模擬、技術建議、未具角色工具授權的子代理評論不等於正式GATE2，更不等於Grok Runtime實測。
5. UAT、PROD當次人工核准、合約／外寄／支出、B級制度合併各是獨立授權，不能互相推導或靠前一次核准持續使用。

## 3. PRD凍結與變更控制

PRODUCT_MANAGER 主責 PRD、需求追溯及Backlog，SALES提供客戶商務證據；ARCHITECT必須先填技術可行性PASS／待補充，GM對指定版本凍結。凍結後新增頁面、功能、API或DB結構、驗收條件與交期變更均先記CR，不直接改凍結基線。

GM暫停受影響工作並指派：PRODUCT_MANAGER列需求差異及Out-of-Scope；ARCHITECT評估契約／技術影響；兩工程角色提供各範圍技術估算；PROJECT_MANAGER評估依賴與排程；FINANCE計算追加報價與成本；ADMIN核對合約附件／核准；CUSTOMER_SUCCESS協調UAT變化。QA／SECURITY評估重驗範圍及既有阻擋。董事長核准及客戶確認齊後，PRODUCT_MANAGER才更新版本，GM更新正式派工及關聯；技術估算不授權新工程操作。

## 4. Stage與狀態分離

- Stage0立案、Stage1需求、Stage2商務、Stage3架構設計、Stage4實作、Stage5驗收、Stage6發布交付，強制交付與順序均依GM路由；各Stage可依條件處於上列不同狀態。
- Stage7營運與持續改善只描述售後週期。既有Stage6可結案；後續服務／事件／CR由GM去重後建立關聯任務，不能回頭改歷史的owner或角色代碼。
- 二次返工強制BLOCKED並升級；3%／5%AI成本、75%毛利等觀察指標不自動變為硬熔斷，依正式財務基準及有效董事長決議。
- 重大風險先停止受影響流程、保留證據並按既有事件制度升級；本次不解除任何安全事件、發布阻擋，不撤換憑證、不改Git歷史、不實際回滾或復原系統。
