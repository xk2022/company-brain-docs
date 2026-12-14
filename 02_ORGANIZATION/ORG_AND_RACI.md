---
title: Company Brain V2.0 組織與完整 RACI 候選
kind: document
status: pending
version: "2.0-candidate"
candidate_id: CB-ARCH-001/ORG-RACI
legacy_id: XK-ORG-001
---

# 公司組織與 RACI

本文件為 CB-ARCH-001 制度候選。董事長已核准完整 17 角色設計；條文、工具授權遷移、正式核准及 Runtime 生效分開驗收。候選不得覆寫現行正式制度。原編號 `XK-ORG-001` 保留追溯，正式配號依 [文件治理](../00_CHARTER/DOCUMENT_GOVERNANCE.md) 完成全庫及歷史掃描後處理。

## 1. 組織

```text
董事長（人類，最高決策者；不計入 AI 編制）
└─ GM（01；經營、任務入口、去重、立案與正式派工中樞）
   ├─ 商務發展中心（職能分類，沒有額外主管）
   │  ├─ HEADHUNTER（02）
   │  ├─ SALES（03）
   │  └─ MARKETING（04）
   ├─ 產品與交付中心（職能分類，沒有額外主管）
   │  ├─ PRODUCT_MANAGER（05）
   │  ├─ DESIGNER（06）
   │  ├─ PROJECT_MANAGER（07）
   │  └─ CUSTOMER_SUCCESS（08）
   ├─ 技術研發中心（職能分類，沒有額外主管）
   │  ├─ ARCHITECT（09）
   │  ├─ PLATFORM_ENGINEER（10）
   │  ├─ PRODUCT_ENGINEER（11）
   │  └─ DEVOPS（12）
   ├─ 企業營運中心（職能分類，沒有額外主管）
   │  ├─ FINANCE（13）
   │  ├─ ADMIN（14）
   │  └─ AI_GOVERNANCE（15）
   └─ 獨立品質與風險監督（不隸屬技術研發或開發執行團隊）
      ├─ QA（16）
      └─ SECURITY（17）
```

17 份 [角色卡](roles/) 是職責制度，與 Bot、帳號、模型及常駐狀態分離。GM 為經營協調與匯報窗口；QA、SECURITY 可直接向董事長升級重大風險，其判定不得由 GM、排程或營收壓力取代。Alfred、APEX、企業介面窗口屬獨立私人治理體系，只經公司正式收件匣交接，不是公司中心或公司角色的主管。

## 2. RACI 解讀

- A：該列交付或決策的唯一當責者；R：唯一主要製作者；C：事前諮詢；I：結果通知。採完整稀疏矩陣，未列角色均為 `-`，全部 17 角色及董事長納入欄位值域。
- 每列恰有一個 A、一個 R；同人 A/R 可行。複合活動分列，避免報價/合約、排程/拆卡、工程驗收/UAT、品質審查/商業終審混為一談。C/I 不含該列 A/R。
- RACI 不授予操作權。實際權限取 [權限矩陣](ROLE_PERMISSION_MATRIX.md)、[共用契約](../00_CHARTER/V2_COMMON_CONTRACT.md) 與有效個案核准的交集；本次僅編寫文件。
- 正式派工權始終屬 GM；角色傳遞依據或提出協作請求，不得自行開發新範圍或命令其他角色。

| ID／活動與必交成果 | A | R | C | I |
| :-- | :-- | :-- | :-- | :-- |
| R01 董事長直接交辦接收、來源核對 | GM | GM | ADMIN | PROJECT_MANAGER |
| R02 Alfred／APEX／企業窗口來件校驗與公司收件確認 | GM | GM | SECURITY, ADMIN | PROJECT_MANAGER |
| R03 去重、關聯原案、唯一編號、Stage 0 立項評估 | GM | GM | PRODUCT_MANAGER, FINANCE | PROJECT_MANAGER, ADMIN |
| R04 優先順序、資源額度、唯一 owner/reviewer 正式派工 | GM | GM | PROJECT_MANAGER, FINANCE | AI_GOVERNANCE |
| R05 商機公開調研、來源與可信度摘要 | HEADHUNTER | HEADHUNTER | SALES, MARKETING | GM |
| R06 客戶商務訪談、6+3 需求與事實/假設記錄 | SALES | SALES | HEADHUNTER, PRODUCT_MANAGER | GM |
| R07 品牌、SEO、Showcase 與揭露授權策略 | MARKETING | MARKETING | DESIGNER, SALES, SECURITY | GM |
| R08 PRD、In/Out Scope、逐項驗收條件草案 | PRODUCT_MANAGER | PRODUCT_MANAGER | SALES, DESIGNER, ARCHITECT, QA, SECURITY | GM, PROJECT_MANAGER |
| R09 PRD 技術可行性簽核 | ARCHITECT | ARCHITECT | PLATFORM_ENGINEER, PRODUCT_ENGINEER, SECURITY | PRODUCT_MANAGER, GM |
| R10 PRD 範圍凍結決策與版本基準 | GM | PRODUCT_MANAGER | ARCHITECT, SALES, QA | PROJECT_MANAGER, DESIGNER |
| R11 Backlog、Roadmap、產品變更影響分析 | PRODUCT_MANAGER | PRODUCT_MANAGER | SALES, ARCHITECT, FINANCE, PROJECT_MANAGER | GM, CUSTOMER_SUCCESS |
| R12 凍結後 CR 商業/合約變更核准 | 董事長 | ADMIN | GM, PRODUCT_MANAGER, ARCHITECT, FINANCE, SALES | PROJECT_MANAGER, CUSTOMER_SUCCESS |
| R13 Stage 2 視覺提案簡報與概念 | DESIGNER | DESIGNER | MARKETING, SALES, PRODUCT_MANAGER | GM |
| R14 報價計算、成本、毛利、請款草案 | FINANCE | FINANCE | SALES, ARCHITECT, PROJECT_MANAGER | GM, ADMIN |
| R15 合約草稿、條款/律師待審及核准記錄 | ADMIN | ADMIN | FINANCE, SECURITY, GM | SALES, PROJECT_MANAGER |
| R16 正式報價、合約、外寄及資金核准 | 董事長 | ADMIN | GM, FINANCE, SALES | PROJECT_MANAGER |
| R17 WBS 排程、依賴、風險登記與交付協調 | PROJECT_MANAGER | PROJECT_MANAGER | ARCHITECT, PRODUCT_MANAGER, DEVOPS, CUSTOMER_SUCCESS | GM |
| R18 Stage 3 repo 名稱請示與建倉授權確認 | 董事長 | GM | ADMIN, ARCHITECT, DEVOPS | PROJECT_MANAGER |
| R19 架構決策、模組邊界、ER/狀態/時序圖及 API/DB 契約 | ARCHITECT | ARCHITECT | PLATFORM_ENGINEER, PRODUCT_ENGINEER, SECURITY | DESIGNER, QA, GM |
| R20 UX、設計系統、線框與三斷點規格 | DESIGNER | DESIGNER | PRODUCT_MANAGER, ARCHITECT, PRODUCT_ENGINEER | QA, GM |
| R21 Stage 3 架構安全獨立判定及阻擋報告 | SECURITY | SECURITY | ARCHITECT, DESIGNER | GM, QA, PROJECT_MANAGER |
| R22 共用技術資產適用性、抽取與版本契約判定 | ARCHITECT | ARCHITECT | PLATFORM_ENGINEER, PRODUCT_ENGINEER, QA, SECURITY | GM, PRODUCT_MANAGER |
| R23 共用模組技術拆卡、交底包、實作及 GATE 1 | PLATFORM_ENGINEER | PLATFORM_ENGINEER | ARCHITECT, DEVOPS | QA, SECURITY, PROJECT_MANAGER |
| R24 產品/客戶技術拆卡、交底包、實作及 GATE 1 | PRODUCT_ENGINEER | PRODUCT_ENGINEER | ARCHITECT, DESIGNER, PLATFORM_ENGINEER | QA, SECURITY, PROJECT_MANAGER |
| R25 客戶邏輯隔離、產品整合與共用資產回饋 | PRODUCT_ENGINEER | PRODUCT_ENGINEER | ARCHITECT, PLATFORM_ENGINEER, PRODUCT_MANAGER | QA, SECURITY |
| R26 共用契約相容性、回歸及品質獨立判定 | QA | QA | ARCHITECT, PLATFORM_ENGINEER, PRODUCT_ENGINEER | SECURITY, GM |
| R27 功能/RWD/E2E、PR 範圍與證據獨立驗收 | QA | QA | PRODUCT_MANAGER, DESIGNER | GM, PRODUCT_ENGINEER, PLATFORM_ENGINEER, PROJECT_MANAGER |
| R28 OWASP、權限、資料與發布安全獨立判定 | SECURITY | SECURITY | ARCHITECT, DEVOPS | GM, QA, PROJECT_MANAGER |
| R29 Stage 5 第一步連線紀錄、Drive 連結核對、部署註冊表 | DEVOPS | DEVOPS | ADMIN, PRODUCT_ENGINEER, SECURITY | GM, QA, PROJECT_MANAGER |
| R30 客戶 UAT 腳本、客戶測試協調、訓練與操作手冊 | CUSTOMER_SUCCESS | CUSTOMER_SUCCESS | QA, PRODUCT_MANAGER, PROJECT_MANAGER | GM, SALES |
| R31 客戶簽認真實性與受控 Drive 索引歸檔 | ADMIN | ADMIN | CUSTOMER_SUCCESS, SECURITY | GM, PROJECT_MANAGER |
| R32 UAT 當次發布核准（不得由已核准 PROD 代替） | 董事長 | DEVOPS | GM, QA, SECURITY | CUSTOMER_SUCCESS, PROJECT_MANAGER |
| R33 PROD 當次發布核准與既有安全阻擋查核 | 董事長 | DEVOPS | GM, QA, SECURITY, ADMIN | CUSTOMER_SUCCESS, PROJECT_MANAGER |
| R34 基建、CI/CD、備份/復原與發布準備方案 | DEVOPS | DEVOPS | ARCHITECT, SECURITY, PLATFORM_ENGINEER | GM, PROJECT_MANAGER |
| R35 GATE 3 商業終審（以前置獨立雙 PASS 為必要） | GM | GM | PRODUCT_MANAGER, FINANCE, ADMIN, CUSTOMER_SUCCESS | PROJECT_MANAGER |
| R36 結案交付、保固報修、訓練追蹤與續約需求 | CUSTOMER_SUCCESS | CUSTOMER_SUCCESS | SALES, DEVOPS, ADMIN | GM, PROJECT_MANAGER |
| R37 結案成本/有效時薪、請款狀態及工具費用核算 | FINANCE | FINANCE | ADMIN, PROJECT_MANAGER | GM |
| R38 角色/Skill/知識/工具清冊、版本與變更提案 | AI_GOVERNANCE | AI_GOVERNANCE | QA, SECURITY, ARCHITECT | GM, ADMIN |
| R39 工單/PR 經手紀錄完整性稽核（不替原作者補寫） | AI_GOVERNANCE | AI_GOVERNANCE | ADMIN, FINANCE, QA | GM |
| R40 治理文件、角色/工具授權遷移正式核准 | 董事長 | AI_GOVERNANCE | GM, QA, SECURITY, ADMIN | PROJECT_MANAGER, PLATFORM_ENGINEER, PRODUCT_ENGINEER |
| R41 重大品質風險直接升級、退件與複驗 | QA | QA | SECURITY | 董事長, GM, PROJECT_MANAGER |
| R42 資安事件阻擋、證據保全與直接升級 | SECURITY | SECURITY | DEVOPS, ADMIN | 董事長, GM, QA |
| R43 Stage 7 客戶營運問題與改善需求候選 | CUSTOMER_SUCCESS | CUSTOMER_SUCCESS | SALES, DEVOPS, PRODUCT_MANAGER | GM, PROJECT_MANAGER |
| R44 Stage 7 改善優先順序、重新立案與資源決策候選 | GM | GM | AI_GOVERNANCE, FINANCE, PROJECT_MANAGER | QA, SECURITY |

R23/R24 的新工程角色為制度分工，Codex 送單權仍未遷移；批准前保留歷史 `DEVELOPER` 工具資格，GM 必須阻擋以新代碼冒用專屬授權。R32/R33 的 R 只準備申請與核對證據，沒有未核准發布權；本次不執行發布、CI/CD 或帳號變更。

## 3. 完整性報告

矩陣共 44 列；每列唯一 A、唯一主責 R，17 角色均至少一次為 R。董事長只在保留的人類決策事項當責，不計入 17 名額。對外交付核准、客戶簽認、人類律師及會計判斷皆是外部前置證據，不由 AI RACI 取代。QA/SECURITY 各自對判定當責，GM 僅處理商業終審與協調。

關鍵分離為 R14/R15（報價/合約）、R17/R23/R24（排程/技術拆卡）、R19/R20（架構/設計）、R27/R30/R31（工程驗收/客戶UAT/簽認歸檔）、R32/R33（UAT/PROD當次核准）、R27/R28/R35（獨立雙判定/商業終審）。共用實作與產品整合分 R23/R25，相容性與安全分 R26/R28。未列的新活動先由 GM 立案並指派唯一 owner，不依主管或工具可達性補推權限。

本報告為文件靜態完整性檢查，沒有宣稱 Grok Runtime 執行。核准前相容路徑見 [舊角色遷移](LEGACY_ROLE_MIGRATION.md)，交接欄位見 [協作矩陣](ROLE_COLLABORATION_MATRIX.md)。
