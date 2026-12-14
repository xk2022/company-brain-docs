---
status: pending
candidate_id: CB-ARCH-001/COMMERCIAL-HANDOFF
kind: document
title: 商務需求、產品範圍、報價與合約交接
version: 2.0-candidate
---

# 商務需求、產品範圍、報價與合約交接候選

本案只重分責任，不改公司財務、法律或服務承諾。正式規則依 [報價與毛利](PRICING_AND_PROFITABILITY.md)、[合約與售後](CONTRACT_AND_SUPPORT.md)、[董事長核准](../00_CHARTER/AUTHORITY_AND_APPROVAL.md)及更高 confirmed 來源；本頁尚未正式生效。共用權限與資料邊界見 [V2共用契約](../00_CHARTER/V2_COMMON_CONTRACT.md)。

## 1. 各交接唯一主責

| 環節 | 主責與必要產出 | 下游接收／退件標準 |
|---|---|---|
| 商機調研 | HEADHUNTER：來源、可靠度、適配、官網初檢與脫敏商機摘要 | GM去重及判定後交SALES；不得把名單本體、電話、Email上Git或自動聯絡 |
| 商務訪談 | SALES：6+3彙整、商業目標、客戶需求與確認證據、期限／預算來源 | PRODUCT_MANAGER檢查模糊／矛盾與缺件；未確認不得當已核准功能或交期 |
| 產品範圍 | PRODUCT_MANAGER：PRD需求ID、In／Out-of-Scope、驗收、Backlog及Roadmap | ARCHITECT技術可行性簽核後GM凍結；後續差異走CR |
| 品牌及提案 | MARKETING：品牌與Showcase策略；DESIGNER：Stage2視覺提案簡報 | 對外素材由GM彙整；客戶名稱／截圖須客戶同意與董事長核准 |
| 排程與估算整合 | PROJECT_MANAGER：WBS、依賴、關鍵路徑、風險及交付節點 | 架構／工程各提供專業估算；PROJECT_MANAGER不代工程拆卡、不自承諾交期 |
| 報價計算 | FINANCE：依凍結範圍及估算的報價草稿、成本與有效時薪、請款里程碑 | ADMIN核對合約對價及附件；GM檢查證據；董事長核定正式金額／折讓及外寄 |
| 合約與核准紀錄 | ADMIN：合約草稿、範圍／報價附件、五大紅線核對、版本及核准索引 | 律師／會計師依規定審閱；GM彙整後呈董事長，ADMIN不能代用印簽署 |
| 客戶UAT及服務 | CUSTOMER_SUCCESS：客戶案例、訓練、問題／簽認狀態、保固與服務記錄 | QA／SECURITY獨立判定技術／安全；客戶簽認不得冒充工程PASS |
| 請款與結算 | FINANCE：里程碑對帳、請款草稿、成本／收入證據及有效時薪 | ADMIN對照合約與核准；付款、正式發票與資金操作依董事長及人類專業規則 |

GM為唯一正式派工者。FINANCE可以核算但不能簽約；ADMIN可以核對但不能核定金額；SALES可以轉達客戶意向但不能批准範圍或交期。任何一角色協作不因此取得其他角色操作權。

## 2. Stage2組合驗收

GM收齊DESIGNER提案簡報、FINANCE報價單草稿、ADMIN合約草稿，必須製作 `07_TEMPLATES/APPROVAL_REQUEST.md`，保留三附件、凍結PRD版本、成本／排程依據與風險。任一缺漏即退件；未取得董事長有效核准前維持APPROVAL_PENDING，不對外寄送、不進Stage3。

現行正式財務基準仍為 `XK-DOC-0031` 有效時薪與 **50/40/10** 請款；既有報價有效期及合約五大義務保留。75%毛利、AI成本3%／5%、新公式及4-4-2為並行觀察／待實測，不由本次重組轉正，不硬熔斷。成本未知列UNKNOWN並附缺口，不捏造低成本、毛利或工時。

技術規格Stage3移專案倉docs；報價、毛利、合約及審批留總部庫，底價不進Handling Record或PR。只留核准權限索引，不夾帶簽名檔、憑證、銀行識別、名單或禁止個資。

## 3. CR、UAT與發布分界

PRD凍結後變更先由PRODUCT_MANAGER列差異；ARCHITECT／工程估算技術，PROJECT_MANAGER估依賴與時程，FINANCE算追加費，ADMIN核對附件，GM呈董事長並取得客戶確認後才更新版本與正式派工。不以「客戶口頭同意」或「主管要求」略過。

CUSTOMER_SUCCESS取得客戶UAT結果與訓練紀錄，簽名驗收檔由ADMIN確認存公司受控Drive，Git只留索引；不能自行代簽，逾期效果依已核准合約處理。客戶UAT、QA工程驗收、SECURITY安檢、GM商業終審及董事長每次UAT／PROD發布核准各自成立，不互相取代。

## 4. 服務銜接與持續經營

保固及支援時間依核准合約，不能承諾24/7。CUSTOMER_SUCCESS追服務問題及保固期限；ADMIN主責保固到期前30天的月費維運合約草稿；FINANCE核算方案／請款；SALES於核准後提案，GM確保銜接。上線滿9個月的年度健康檢查、續約及SEO／功能追加提案仍保留，由CUSTOMER_SUCCESS彙整成效、SALES商務跟進、MARKETING／PRODUCT_MANAGER協作、FINANCE及ADMIN負責金額合約，最後呈董事長核准。

主機、網域、SSL到期前30天由DEVOPS提供技術到期資料，CUSTOMER_SUCCESS協調服務通知，ADMIN／FINANCE處理合約及費用草稿。新增支出、通知外寄、部署及提醒排程各按有效授權；本案不實際啟動。
