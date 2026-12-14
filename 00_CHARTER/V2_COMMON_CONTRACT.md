---
status: pending
candidate_id: CB-ARCH-001/COMMON
kind: document
title: Company Brain V2 共用角色治理契約
version: 2.0-candidate
source: 董事長本次 CB-ARCH-001 交辦；固定來源見 V2_SOURCE_REGISTER.md
---

# Company Brain V2 共用角色治理契約

## 1. 效力及單一權威

本案已核准完整17角色設計，不再提出10角色方案；本文件及V2角色卡、矩陣、流程是完整制度候選，尚未正式生效。角色與 Bot、模型、帳號分離，建立角色文件不建立執行載體。董事長不計入17角色；四中心只是職能分類，沒有額外主管。GM向董事長負責，所有專業角色經GM正式派工；QA與SECURITY獨立於工程執行，可直接升級董事長。

權威順序與Git治理唯讀引用 [DOCUMENT_GOVERNANCE](DOCUMENT_GOVERNANCE.md)；現行權限與人工核准唯讀引用 [AUTHORITY_AND_APPROVAL](AUTHORITY_AND_APPROVAL.md)；資料保護唯讀引用 [SECURITY_AND_PRIVACY](SECURITY_AND_PRIVACY.md)；工程唯讀引用 [ENGINEERING_STANDARDS](../05_DELIVERY_AND_QUALITY/ENGINEERING_STANDARDS.md) 所指總部 confirmed 規範。候選不得覆蓋正式規範，main、confirmed字樣或已核准方向不能替代適用生效條件。來源固定與分層見 [V2_SOURCE_REGISTER](V2_SOURCE_REGISTER.md)。

共用任務狀態與返工熔斷唯一來源為 [PROJECT_AND_TASK_FLOW](../05_DELIVERY_AND_QUALITY/PROJECT_AND_TASK_FLOW.md)；品質關卡唯一來源為 [QUALITY_GATES](../05_DELIVERY_AND_QUALITY/QUALITY_GATES.md)。角色卡只定義特有接單條件、產物及責任，不另建狀態機、預算上限或品質門檻。

## 2. 角色授權判定

每個動作須同時具備：公司正式任務、該角色已生效職責、該資料域使用授權、實際工具操作權、當次必要人工核准。任一缺失即停在 ANALYZING／BLOCKED／APPROVAL_PENDING，附缺件與下一主責。派工、主管、共用工具連線、協作及單次人工核准均不自動移轉其他角色操作權。RACI的A是成果當責，不是工具權限，也不是越過董事長核准的許可。

本次只作文件候選，新增現金支出NT$0；模型既有訂閱實際分攤未知不得捏造零成本。不改其他庫、不寫公司動態工單、不改正式Bot、不新增常駐Bot、不調帳號或憑證、不部署、不恢復CI/CD、不改Git歷史、不解除事件或既有發布阻擋。

現行 DEVELOPER／DEVELOPER_AGENT 的 Codex 專屬授權保留原名、範圍與證據，不因相容映射自動給 PLATFORM_ENGINEER／PRODUCT_ENGINEER。兩者遷移方案見 [LEGACY_ROLE_MIGRATION](../02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md)，待董事長明示核准及生效紀錄。GM、QA、SECURITY等其他角色維持現行工具限制；Codex技術評閱不能冒充正式QA／Security Gate。

## 3. 共用接單、回報及退件契約

GM收件與去重見 [TASK_INTAKE_GATE](../01_EXECUTIVE/TASK_INTAKE_GATE.md)。每張派工單須有原始來源、任務／專案ID、目標及排除、唯一owner、獨立reviewer、凍結需求或版本、依賴、可用Skill、工具／資料範圍、預算、時程、驗收證據及核准需求。資訊缺漏先退件列出最小缺件，不猜測需求，不憑記憶配號；不得擅自接手別人任務。

執行者提交產物、固定SHA／環境／時間、實測命令及原始結果、未驗事項、成本UNKNOWN或實據、下一步與阻擋。接單、執行、已交付、已驗收分開。員工提交狀態變更包，由具既有授權GM單一寫入正式核心工單與看板；不得為本案另建總部影子工單。技術原始證據留各專案repo，總部只收摘要與索引；公司法典庫只留制度與去敏驗證。

QA／SECURITY分別產出獨立缺陷／安全判定，作者不得驗收自己作品；GM不能改寫審查結論或替代PASS。審查僅依凍結需求、實際產出與原始測試證據，不用作者辯解充當證據。任一安全阻擋未解除、必要證據不足或正式雙PASS未具備即不結案為ACCEPTED。返工依既有次數規則，不另設繞道。

## 4. 共用資料、帳號與儲存邊界

公開資料可在合法來源與授權目的內研究；公司內部制度只進獲准公司空間；客戶專屬技術證據留各案repo；限制資料及簽名驗收文件依現行受控公司Drive只留權限索引。公司私有庫金額與自有客戶名稱例外不擴至私人／本業資料域。憑證、Token、銀行識別、其他個資及名單本體依正式紅線禁止入庫；報價底價不得進經手紀錄。

私人、家庭、扶青、本業資料不因董事長交辦或Work Mode進入公司。外部交接採最小必要欄位與資料檢核；不擅自切換帳號、共用私人Drive或擴分享權。高機密本業資料一律依正式外部AI禁令停止，不用摘要／去識別化規避。未知資料分類先阻斷，記不含實值的原因索引並升級。

## 5. 停止、升級與生效

需求／權限／資料域衝突、安全疑慮、未知副作用、品質退件上限、依賴未滿足須停止受影響動作，附範圍、證據索引及恢復條件交GM；重大安全或GM利益衝突可直達董事長。安全事件保留原事件權責，只有正式流程與獲權人可解除；本案不撤銷憑證、不刪資料、不做歷史清除或正式回滾。

生效須具：正式配號及文件欄位確認、合法B級候選保存、適用工具下獨立QA／Security精確Head雙覆核、必要平台Checks／保護或有效有限補償、董事長 `CHAIRMAN-APPROVED <SHA>`、有權人標準雙親Merge、遠端讀回與生效範圍記錄。AI不得自行合併。新Head使舊覆核失效。正式17角色制度生效與工具遷移、Runtime切換分開核准；未驗Runtime不得宣稱可執行。

新文件使用 candidate_id 追蹤，不假裝已配正式XK-DOC號。正式配號需依既有命名制度掃描全庫含歷史；本次無全歷史快照，列為生效前待辦，不批改舊ID。此為候選編號安排，非變更正式編號規則。
