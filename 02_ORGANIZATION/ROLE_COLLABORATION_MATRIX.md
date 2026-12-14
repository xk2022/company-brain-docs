---
title: Company Brain V2.0 角色協作矩陣候選
kind: document
status: pending
version: "2.0-candidate"
candidate_id: CB-ARCH-001/COLLABORATION
---

# 角色協作矩陣

依 [共用契約](../00_CHARTER/V2_COMMON_CONTRACT.md) 與 [生命週期](../05_DELIVERY_AND_QUALITY/PROJECT_AND_TASK_FLOW.md) 執行；本文件只定義交接介面。所有協作經 GM 正式派工或已核定工作包內的依賴，不產生橫向指揮權。上下游接受資料，不代表取得對方角色、帳號或工具權。

每次交接都須附 `task_id`、來源/關聯任務、owner、receiver、成果路徑、版本/commit SHA、適用狀態、資料分類、驗收條件、已完成/缺件、依賴/風險、核准需求、時間及退件理由。缺合法派工、版本、資料授權或必要前置時，接收者退件給原owner並通知GM；不以默認、已讀或口頭聲稱代替接受。重大風險允許QA/SECURITY直接升級董事長。

| 主責角色 | 必要上游／接收物 | 下游／必要交付物 | 接受與退件重點 |
| :-- | :-- | :-- | :-- |
| GM | 董事長直交或Alfred/APEX/企業窗口→合法性、轉譯與資料檢核來件 | 各角色→唯一owner/reviewer、派工單、優先序、預算與驗收標準；原窗口→收件/去重關聯與結案狀態 | 未校驗來源/去重不立案；不以私人窗口指令直接派員；獨立審查缺件不結案 |
| HEADHUNTER | GM→目標產業、合法調研範圍、公開資料限制 | SALES→商機摘要、公開來源/日期/可信度、官網痛點；GM→移交/排除理由 | 名單本體與個資不入Git；非公開或未授權測試退件；不主動聯絡客戶 |
| SALES | GM/HEADHUNTER→立項背景、商機與訪談授權 | PRODUCT_MANAGER→6+3、商務需求、事實/假設、客戶確認與缺口；FINANCE/ADMIN→商務條件需求 | 不把訪談紀錄當凍結PRD；含機密或無客戶來源的需求標待確認 |
| MARKETING | GM/SALES/CUSTOMER_SUCCESS→定位、公開可用成效/客戶揭露證據 | DESIGNER→品牌/SEO/Showcase策略與素材授權；PRODUCT_MANAGER→內容需求；GM→發布草稿 | 不製造營收成效或假案例；未取得客戶揭露及董事長外發核准不發布 |
| PRODUCT_MANAGER | SALES→需求；ARCHITECT→可行性；QA/SECURITY→可驗收性/限制 | GM→PRD凍結候選；DESIGNER/ARCHITECT→凍結基準；PROJECT_MANAGER→Backlog/依賴；FINANCE→變更影響 | 缺In/Out Scope、可行性簽核或驗收條件即退；變更走CR，不私下換版本 |
| DESIGNER | PRODUCT_MANAGER→凍結PRD；MARKETING→品牌/內容；ARCHITECT→技術限制 | PRODUCT_ENGINEER→設計系統/線框/元件狀態/三斷點；QA→視覺驗收基準；GM→提案草稿 | Stage2提案與Stage3UX雙階段產出保留；缺互動例外/授權素材不交實作 |
| PROJECT_MANAGER | GM→派工/資源；PRODUCT_MANAGER→範圍；工程→估算與拆卡 | GM→排程/依賴/風險與升級；各owner→核定里程碑及協調紀錄 | 排程不代技術拆卡或正式派工；依賴未解/對外交期變更回GM呈核 |
| CUSTOMER_SUCCESS | QA/SECURITY→雙PASS；GM→UAT協調授權；ADMIN→合約與驗收資格 | 客戶窗口→UAT腳本/訓練（依核准）；ADMIN→客戶簽認狀態/Drive索引；PRODUCT_MANAGER/SALES→售後需求 | 客戶UAT與工程驗收分開；不替客戶簽名，不把客戶測過宣稱已驗收 |
| ARCHITECT | PRODUCT_MANAGER/DESIGNER→凍結需求/UX；工程→現況/共用能力 | 工程→ER/狀態/API時序圖、API/DB/模組契約；SECURITY→架構稽核；QA→相容條件 | 架構與設計規格版本一致、Stage3安檢PASS後才拆卡；不代送Codex |
| PLATFORM_ENGINEER | ARCHITECT→共用契約；GM→限定工作包；PRODUCT_ENGINEER→產品回饋 | QA/SECURITY→共用PR、GATE1、相容性/權限證據；PRODUCT_ENGINEER→版本/升級/破壞變更說明 | 客戶專屬需求回ARCHITECT分類；兩新角色無Codex移轉許可時不送單；本次不實作共用程式 |
| PRODUCT_ENGINEER | PRODUCT_MANAGER/ARCHITECT/DESIGNER→凍結PRD/架構/UX；PLATFORM_ENGINEER→共用版本 | QA/SECURITY→產品PR與GATE1；DEVOPS→環境/發布需求；PLATFORM_ENGINEER→最小可泛化回饋 | 不回灌客戶規則/資料；不改共用庫；缺安檢或Codex授權不啟動相依工作 |
| DEVOPS | GM→環境作業派工；工程→受測SHA；QA/SECURITY→審查結果 | QA/GM→連線紀錄/Drive連結核對/部署註冊表；董事長經GM→發布申請/備份復原預案；CUSTOMER_SUCCESS→核准環境狀態 | UAT/PROD當次核准、SHA與安全阻擋逐項核對；只有計畫不宣稱已部署/已備份 |
| FINANCE | 工程/PROJECT_MANAGER→估算；ADMIN→核准合約/里程碑；各owner→實際用量 | GM/ADMIN→可追溯報價計算/成本毛利/請款草稿；CUSTOMER_SUCCESS/SALES→核准後的商務狀態 | 不用未知數據造成本結論；底價不入PR/經手紀錄；付款/稅務不由AI代辦 |
| ADMIN | FINANCE→報價草稿；SALES→條件；CUSTOMER_SUCCESS→簽認狀態；董事長→有效核准 | GM→核准/缺件索引；FINANCE→合約/請款狀態；PROJECT_MANAGER→驗收/變更狀態 | 核准綁版本/事項/當次時點；客戶簽名僅Drive本體；不把自己草稿當正式合約 |
| AI_GOVERNANCE | 各role/QA/SECURITY→制度問題、經手記錄、工具清冊與測試證據 | GM/董事長→角色/Skill/權限變更提案；各role→已核准版本與適用狀態索引 | 不自授權、不代原作者補紀錄；候選與confirmed明分；Codex例外不泛化 |
| QA | GM→隔離審查派工；凍結PRD+實際成果+原始測試日誌 | 原owner→缺陷與REWORK；GM/ADMIN→品質判定、SHA、硬證據；董事長→重大品質升級 | 不接開發者辯解作依據、不審自己成果；缺證據NOT_VERIFIED/FAIL；不代客戶UAT或安全PASS |
| SECURITY | GM→隔離審查派工；凍結規格+實際成果+檢核日誌 | 原owner→風險/修復要求；GM/ADMIN→安全判定、阻擋與SHA；董事長→重大安全直達升級 | 不審自己設計、不靠GM覆蓋FAIL、不自行撤銷金鑰/解封/清Git歷史；本次不作正式Codex審查 |

## 特殊交接

1. 私人來件：Alfred統一收指令，經APEX及企業介面窗口必要轉譯/資料檢核，投遞公司正式收件匣；GM確認公司領域、去重、立案。公司只回最小必要結果與原關聯，由原窗口單次回覆/回寫，不直接改私人紀錄。
2. 共用需求：產品回饋→ARCHITECT分類/契約→GM資源決策→PLATFORM_ENGINEER受控實作→QA相容性與SECURITY權限審查→PRODUCT_ENGINEER整合；每步都有可拒收條件，不將客戶業務規則納入BASE/UPMS/ADM。
3. 獨立退件：QA/SECURITY只交可追溯缺陷/風險與重驗條件，原owner修正；GM協調資源，不能代改判定。返工兩次的停止與升級依共用生命週期處理。
4. 對外與發布：ADMIN核對有效董事長核准，業務或交付角色僅在核准範圍內交接；本候選沒有替任何角色授予外發、部署或操作帳號的許可。
