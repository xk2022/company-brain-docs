# company-brain-docs

XK SYSTEM 的「AI 部門團隊」規則庫：存放 AI 部門團隊的派工路由、員工名冊與角色職責、日常作業 SOP、部門子手冊與工作範本（含合約範本樣板）。

> **公司文件存放分工（董事長陳祿元 2026-12-11 指示）**：AI 部門團隊的派工與日常文件（派工路由、員工名冊、SOP、範本）以本倉庫 `xk2022/company-brain-docs` 為準；所有開發準則與公司規範（工程、發布、定價決策、資料保護、AI 使用）以 `xk2022/xplore-kaleidoscope` 為準。兩庫衝突時，以 `xplore-kaleidoscope` 內 `status: confirmed` 之文件為準。正式條文見 [XK-DOC-0070 公司文件存放分工](https://github.com/xk2022/xplore-kaleidoscope/blob/main/00_governance/repository-authority-split.md)。（原文出自 [GM_ROUTING_MANUAL.md](GM_ROUTING_MANUAL.md)、[AGENTS.md](AGENTS.md)）

## 目錄

1. [這個倉庫是什麼、誰在用](#1-這個倉庫是什麼誰在用)
2. [文件層級與優先順序](#2-文件層級與優先順序)
3. [目錄地圖](#3-目錄地圖)
4. [使用方式：不同任務先讀哪份文件](#4-使用方式不同任務先讀哪份文件)
5. [文件如何修改](#5-文件如何修改)
6. [不得寫入本倉庫的內容](#6-不得寫入本倉庫的內容)
7. [部門子手冊狀態](#7-部門子手冊狀態)
8. [修訂紀錄](#8-修訂紀錄)

---

## 1. 這個倉庫是什麼、誰在用

- 依 [CONSTITUTION.md](CONSTITUTION.md) 第二節：各部門詳細 SOP、報價公式與開發鐵律存放在 GitHub 私有倉庫 `company-brain-docs`。
- 本庫為私有倉庫，預設分支為 `main`。

| 使用者 | 與本倉庫的關係（依庫內文件） |
| :-- | :-- |
| 董事長（人類，最終核准） | 階段簽核、對外寄送、正式報價金額、簽約、付款與新增支出、合併 main、Release、部署、Production DB 異動、新角色核准（[STAFF_ROSTER.md](STAFF_ROSTER.md) 第 4.5 節） |
| 第 1 層　首席私人管家 | 轉達董事長意圖、彙整與提醒；不替董事長核准（[STAFF_ROSTER.md](STAFF_ROSTER.md) 第 4.5 節） |
| 第 2 層　公司總經理 | 接到公司專案任務時，先讀 [GM_ROUTING_MANUAL.md](GM_ROUTING_MANUAL.md) 決定派工路線（[CONSTITUTION.md](CONSTITUTION.md) 第二節） |
| 第 3 層　IT 技術與品保部 | 需寫程式時，先讀 [AGENTS.md](AGENTS.md) 再動工，嚴禁憑空猜測（[CONSTITUTION.md](CONSTITUTION.md) 第二節） |
| 第 3 層　SALES 與行銷部、UI/UX 與視覺設計部、營運與專案管理部 | 依派工路由調閱各部門子手冊（[GM_ROUTING_MANUAL.md](GM_ROUTING_MANUAL.md) 第一節） |

部門與角色代號的完整編制見 [AI_TEAM_STRUCTURE.md](AI_TEAM_STRUCTURE.md) 與 [STAFF_ROSTER.md](STAFF_ROSTER.md)。底層員工全部是 AI 角色（[STAFF_ROSTER.md](STAFF_ROSTER.md) 第 2 節）。

## 2. 文件層級與優先順序

正式文件與最新核准決議優先。依庫內文件記載：

| 順位 | 來源 | 說明 |
| :-- | :-- | :-- |
| 1 | `xk2022/xplore-kaleidoscope` 內 `status: confirmed` 之文件；同一議題以後決議為準 | 具約束力（[STAFF_ROSTER.md](STAFF_ROSTER.md) 第 1 節；XK-DOC-0070 第 3 節） |
| 2 | 本倉庫 [CONSTITUTION.md](CONSTITUTION.md)、[GM_ROUTING_MANUAL.md](GM_ROUTING_MANUAL.md)、[AGENTS.md](AGENTS.md) | 組織憲法、派工、IT 鐵律（[STAFF_ROSTER.md](STAFF_ROSTER.md) 第 1 節） |
| 3 | [AI_TEAM_STRUCTURE.md](AI_TEAM_STRUCTURE.md) | 角色代號與派工單範本（[STAFF_ROSTER.md](STAFF_ROSTER.md) 第 1 節） |
| 4 | [STAFF_ROSTER.md](STAFF_ROSTER.md) | 名冊細節；v1.0 正式／已核准（2026-12-11 董事長核准）（[STAFF_ROSTER.md](STAFF_ROSTER.md) 第 1 節） |

- 本倉庫文件不得以草稿狀態覆寫上列 confirmed 規範（[STAFF_ROSTER.md](STAFF_ROSTER.md) 第 1 節）。
- [AI_TEAM_STRUCTURE.md](AI_TEAM_STRUCTURE.md) 與憲法、派工手冊、AGENTS.md 衝突時，以該三份規範為準。
- AI 產生的規範草稿不構成決議（[STAFF_ROSTER.md](STAFF_ROSTER.md) 第 8 節第 7 點）。
- 發現衝突無法判定時，不自行裁決，標註待確認並請示董事長（XK-DOC-0070 第 3 節）。

各文件目前記載的狀態：

| 文件 | 庫內記載的狀態 |
| :-- | :-- |
| [CONSTITUTION.md](CONSTITUTION.md) | 【最高組織憲法】 |
| [GM_ROUTING_MANUAL.md](GM_ROUTING_MANUAL.md) | 公司總經理派工路由手冊 |
| [AGENTS.md](AGENTS.md) | IT 技術與品保部開發鐵律 |
| [AI_TEAM_STRUCTURE.md](AI_TEAM_STRUCTURE.md) | 草稿，待董事長核准 |
| [STAFF_ROSTER.md](STAFF_ROSTER.md) | v1.0 正式／已核准（董事長 2026-12-11 核准） |
| [sales-dept/lead-gen-sop.md](sales-dept/lead-gen-sop.md) | v1.0 正式／已核准（董事長 2026-12-11 核准） |
| [marketing-dept/proposal-template.md](marketing-dept/proposal-template.md) | v1.0 正式／已核准（董事長 2026-12-11 核准） |
| [ops-dept/pricing-and-legal.md](ops-dept/pricing-and-legal.md) | v1.0 正式／已核准（董事長 2026-12-11 核准） |
| [ops-dept/handling-record-format.md](ops-dept/handling-record-format.md) | draft｜子手冊缺漏，待董事長確認｜約 80% 草稿 |
| [ops-dept/contract-template.md](ops-dept/contract-template.md) | 範本 v1.0（草稿）；不是已簽署之合約，亦非法律意見 |

## 3. 目錄地圖

```text
company-brain-docs/
├── README.md
├── CONSTITUTION.md
├── GM_ROUTING_MANUAL.md
├── AGENTS.md
├── AI_TEAM_STRUCTURE.md
├── STAFF_ROSTER.md
├── sales-dept/
│   └── lead-gen-sop.md
├── marketing-dept/
│   └── proposal-template.md
└── ops-dept/
    ├── pricing-and-legal.md
    ├── contract-template.md
    └── handling-record-format.md
```

| 檔案 | 用途（依檔案本身內容） |
| :-- | :-- |
| [README.md](README.md) | 本倉庫入口：用途、文件層級、目錄、使用方式、修改方式與禁止寫入內容 |
| [CONSTITUTION.md](CONSTITUTION.md) | 最高組織憲法：三層指揮架構與防越級鐵律、GitHub 外部知識庫連動規則、Token 成本與精簡輸出準則 |
| [GM_ROUTING_MANUAL.md](GM_ROUTING_MANUAL.md) | 公司總經理派工路由手冊：接單與任務分流路由表、網站與 E 化專案 6 階段 SOP、跨 AI 協作與高風險防呆紅線；開頭加註公司文件存放分工 |
| [AGENTS.md](AGENTS.md) | IT 技術與品保部開發鐵律：技術棧與標準架構（Spring Boot 3.x、Next.js）、防偷懶與硬驗證鐵律、資安防線與 Token 節約輸出規範；開頭加註公司文件存放分工 |
| [AI_TEAM_STRUCTURE.md](AI_TEAM_STRUCTURE.md) | AI 團隊人力編制與調用手冊：角色代號、各部門角色表、派工流程與派工單範本、6 階段 × 角色路由、RACI 簡表、成本與人類介入點 |
| [STAFF_ROSTER.md](STAFF_ROSTER.md) | 員工名冊（AI 角色編制）：優先順序、組織與指揮鏈、執行載體 A1–A5、各角色卡、產品與角色責任對照、核准與升級總表、人力缺口與新角色、通用紅線、衝突與待確認 |
| [sales-dept/lead-gen-sop.md](sales-dept/lead-gen-sop.md) | SALES 與行銷部｜傳產客戶獲客 SOP：目標產業與地區、名單欄位、官網健檢、評分、開發信與 LINE 結構、追蹤節奏、個資法注意、核准流程 |
| [marketing-dept/proposal-template.md](marketing-dept/proposal-template.md) | 客戶提案模板（UI/UX 與視覺設計部＋營運）：提案章節填空、六階段對照與董事長簽核、時程與報價佔位、驗收與保固、ChatGPT 生圖提示詞、高單價提案派工單 |
| [ops-dept/pricing-and-legal.md](ops-dept/pricing-and-legal.md) | 營運與專案管理部｜報價公式與法務檢核：報價公式（符號）、報價單欄位、里程碑與請款、變更請求、合約審閱清單、紅線、報價與合約核准流程 |
| [ops-dept/contract-template.md](ops-dept/contract-template.md) | XK SYSTEM 委託開發服務合約範本（通用空白樣板，OPS-LEGAL 起草） |
| [ops-dept/handling-record-format.md](ops-dept/handling-record-format.md) | 經手紀錄格式與 PR 本文片段：每個任務的經手紀錄範本、每個 PR 必附片段、填寫與查核分工 |

## 4. 使用方式：不同任務先讀哪份文件

依 [GM_ROUTING_MANUAL.md](GM_ROUTING_MANUAL.md) 第一節路由表：

| 任務關鍵字／業務場景 | 主責部門 | 協作部門 | 必須調閱的規範檔案 |
| :-- | :-- | :-- | :-- |
| 開發新網站／寫功能／修 Bug／串 API | IT 技術與品保部 | UI/UX 設計部 | [AGENTS.md](AGENTS.md) |
| 客戶提案／官網改版規劃／視覺風格 | UI/UX 與視覺設計部 | 營運與專案管理部 | [marketing-dept/proposal-template.md](marketing-dept/proposal-template.md) |
| 找傳產客戶／官網健檢／寫開發信 | SALES 與行銷部 | 無 | [sales-dept/lead-gen-sop.md](sales-dept/lead-gen-sop.md) |
| 報價單／合約審閱／專案排程（PM） | 營運與專案管理部 | IT／UI/UX 部門 | [ops-dept/pricing-and-legal.md](ops-dept/pricing-and-legal.md) |

其他情境：

| 情境 | 先讀 |
| :-- | :-- |
| 任何公司任務 | 總經理先讀 [GM_ROUTING_MANUAL.md](GM_ROUTING_MANUAL.md) 決定派工路線（[CONSTITUTION.md](CONSTITUTION.md) 第二節） |
| 依角色代號派工、填派工單 | [AI_TEAM_STRUCTURE.md](AI_TEAM_STRUCTURE.md) 第四節；角色細節見 [STAFF_ROSTER.md](STAFF_ROSTER.md) 第 4 節 |
| 準備合約草稿 | [ops-dept/contract-template.md](ops-dept/contract-template.md)（使用前須經律師審閱；發票、稅務及印花稅事項須經會計師確認） |
| 開 PR、記錄經手者與成本 | [ops-dept/handling-record-format.md](ops-dept/handling-record-format.md)（每個 PR 本文最前面須帶第 4 節片段） |
| 開發準則、發布、定價決策、資料保護、AI 使用 | `xk2022/xplore-kaleidoscope`（XK-DOC-0070 第 2 節） |

## 5. 文件如何修改

以下只整理庫內與正式規範已寫明的內容；未寫明者標〔待董事長確認〕。

| 項目 | 規定 | 出處 |
| :-- | :-- | :-- |
| 工作分支 | 工作分支，不得直接推送 dev，不得 Force Push | [STAFF_ROSTER.md](STAFF_ROSTER.md) 第 8 節第 5 點（引用 XK-DOC-0046） |
| 分支命名 | XK-DOC-0046 要求 feat／fix／doc／ci／hotfix／任務編號-主題；Grok 雲端代理固定使用 `cursor/*`；是否列為例外待董事長確認 | [STAFF_ROSTER.md](STAFF_ROSTER.md) 第 9 節第 2 項 |
| PR 內容 | 每個 PR 本文最前面須帶經手紀錄片段；缺少片段的 PR，總經理不得驗收，也不得請董事長核准 | [ops-dept/handling-record-format.md](ops-dept/handling-record-format.md) 第 1、4 節 |
| 獨立覆核 | IT-REVIEW 對 PR 做獨立覆核（範圍、diff、敏感資料、測試證據），不得覆核自己撰寫的 PR | [STAFF_ROSTER.md](STAFF_ROSTER.md) 第 4.3 節 |
| 合併核准 | 合併 main 須董事長核准 | [STAFF_ROSTER.md](STAFF_ROSTER.md) 第 4.5、6 節 |
| 合併方式 | XK-DOC-0046：doc/* 進 main 用 Squash Merge；本倉庫是純文件庫，合併時採哪種方式待董事長指定 | [STAFF_ROSTER.md](STAFF_ROSTER.md) 第 9 節第 9 項 |

- 歷史紀錄（僅供參考，非規定）：本倉庫 PR #1～#6 合併後為單一父節點 commit；PR #7～#9 為兩個父節點的 merge commit。
- 本倉庫的分支命名慣例、README 維護者：〔待董事長確認〕。

## 6. 不得寫入本倉庫的內容

現行規則（修訂日期 2026-12-11；修訂原因：董事長決定允許金額與含金額之報價、合約草稿進入 repo）：

| 類別 | 可否寫入 | 出處 |
| :-- | :-- | :-- |
| 金額（含報價金額、合約金額）與含金額之報價、合約草稿 | **可以**（自 2026-12-11 起） | [ops-dept/contract-template.md](ops-dept/contract-template.md) 使用說明第 2 點；[ops-dept/pricing-and-legal.md](ops-dept/pricing-and-legal.md) 第 9.3 節 C1；[AI_TEAM_STRUCTURE.md](AI_TEAM_STRUCTURE.md) |
| 憑證、密碼、權杖 | **不得**（正式與 UAT 皆然，含 Basic Auth 與金鑰；董事長裁定方案 B，2026-12-11）；UAT 測試憑證存放於公司 Drive 內僅董事長可存取之 Google 文件，本倉庫只放該文件連結 | [ops-dept/contract-template.md](ops-dept/contract-template.md) 使用說明第 2 點 |
| 銀行帳號 | **不得** | 同上；[AI_TEAM_STRUCTURE.md](AI_TEAM_STRUCTURE.md) |
| 個人資料／客戶個資 | **不得**（姓名以外之個人資料，如身分證字號、電話、Email、地址）；例外：客戶真實姓名**可以**（董事長決定，2026-12-11） | 同上；[STAFF_ROSTER.md](STAFF_ROSTER.md) 第 8 節第 3 點 |
| 帳密 | **不得**（含 Basic Auth 與 UAT 測試環境帳密，董事長裁定方案 B，2026-12-11）；UAT 測試帳密存放方式同上，正式環境與後台管理帳號密碼同樣不得 | [STAFF_ROSTER.md](STAFF_ROSTER.md) 第 8 節第 3 點；[ops-dept/handling-record-format.md](ops-dept/handling-record-format.md) 第 2 節 |
| 未公開客戶名稱 | **可以**（客戶真實姓名，董事長決定，2026-12-11 起） | 同上 |
| 統編 | **不得** | [AI_TEAM_STRUCTURE.md](AI_TEAM_STRUCTURE.md) OPS-FIN 列 |
| 報價底價 | **不得寫入經手紀錄** | [ops-dept/handling-record-format.md](ops-dept/handling-record-format.md) 第 2 節 |
| 客戶資料、客戶專屬內容、名單本體 | **不得**；客戶資料不進本倉庫，客戶資料存放路徑仍待確認；名單本體不得提交進本倉庫，存放位置待董事長指定 | [AI_TEAM_STRUCTURE.md](AI_TEAM_STRUCTURE.md) 第 4.3 節、第七節；[ops-dept/handling-record-format.md](ops-dept/handling-record-format.md) 第 3 節；[sales-dept/lead-gen-sop.md](sales-dept/lead-gen-sop.md) 第 2 節 |

- 依 XK-DOC-0070 第 4 節與 XK-DOC-0023（資料保護）：兩庫皆不得寫入憑證、密碼或權杖；測試環境或後台管理帳號與明文密碼屬禁止項；銀行帳號與個人資料同樣不得寫入。依董事長裁定方案 B（2026-12-11），客戶真實姓名、專案名稱與金額可以寫入本倉庫；憑證、Token 與金鑰（正式與 UAT 皆然，含 Basic Auth）一律不得寫入，UAT 測試憑證存放於公司 Google Drive（system.xk2022）內僅董事長可存取之 Google 文件，本倉庫只保留該文件的連結。
- 範例一律使用合成資料（[STAFF_ROSTER.md](STAFF_ROSTER.md) 第 8 節第 3 點）。
- 允許金額進庫，不改變「正式報價金額只出草稿並標『待董事長核准後執行』」的紅線（[GM_ROUTING_MANUAL.md](GM_ROUTING_MANUAL.md) 第三節）。
- 客戶真實姓名、專案名稱與金額**可以**寫入本倉庫；憑證、Token 與金鑰（正式與 UAT 皆然）**不得**寫入，UAT 測試憑證只存於董事長專屬之 Google 文件，本倉庫僅留連結（董事長裁定方案 B，2026-12-11）；上列其他禁止項不變。

## 7. 部門子手冊狀態

[GM_ROUTING_MANUAL.md](GM_ROUTING_MANUAL.md) 第一節引用的三份部門子手冊，目前**都已存在於 main**，並已於 2026-12-11 經董事長核准轉正為 **v1.0（正式／已核准）**：

| 子手冊 | 狀態 |
| :-- | :-- |
| [sales-dept/lead-gen-sop.md](sales-dept/lead-gen-sop.md) | v1.0 正式／已核准（董事長 2026-12-11 核准） |
| [marketing-dept/proposal-template.md](marketing-dept/proposal-template.md) | v1.0 正式／已核准（董事長 2026-12-11 核准） |
| [ops-dept/pricing-and-legal.md](ops-dept/pricing-and-legal.md) | v1.0 正式／已核准（董事長 2026-12-11 核准） |

- [AI_TEAM_STRUCTURE.md](AI_TEAM_STRUCTURE.md) 第三節仍寫三份子手冊「在 company-brain-docs main 目前尚未建立」，與現況不符（[STAFF_ROSTER.md](STAFF_ROSTER.md) 第 9 節第 4 項已指出）。
- UI/UX 與視覺設計部沒有獨立的部門子手冊資料夾；其提案工作使用 [marketing-dept/proposal-template.md](marketing-dept/proposal-template.md)。

## 8. 修訂紀錄

| 日期（Asia/Taipei） | 內容 | PR |
| :-- | :-- | :-- |
| 2026-12-09 | 初始提交；建置 GM_ROUTING_MANUAL.md；新增 AGENTS.md | — |
| 2026-12-09 | 新增 CONSTITUTION.md（最高組織憲法） | #1 |
| 2026-12-09 | 補齊三份部門子手冊（80 分草稿） | #2 |
| 2026-12-09 | 新增 AI_TEAM_STRUCTURE.md（AI 團隊人力架構） | #3 |
| 2026-12-09 | AI 團隊新增 OPS-FIN 與客服維護 | #4 |
| 2026-12-10 | 員工名冊、子手冊補強、經手紀錄格式（草稿，待董事長確認） | #5 |
| 2026-12-10 | 董事長核准四個新職位（IT-HOST、IT-REVIEW、OPS-CONTRACT、OPS-AUDIT） | #6 |
| 2026-12-11 | 新增通用委託開發服務合約範本 | #7 |
| 2026-12-11 | 加註公司文件存放分工（對應 xplore-kaleidoscope XK-DOC-0070） | #8 |
| 2026-12-11 | 允許金額與含金額之報價、合約草稿進入 repo（董事長 2026-12-11 決定） | #9 |
| 2026-12-11 | 補齊 README.md：用途、文件層級、目錄地圖、使用方式、修改方式、禁止寫入內容、子手冊狀態與修訂紀錄 | #10 |
| 2026-12-11 | 第 6 節：客戶真實姓名、Basic Auth 與 UAT 測試環境憑證改為可以寫入本倉庫（董事長決定，2026-12-11） | #11 |
| 2026-12-11 | 員工名冊與三份部門子手冊（獲客、提案、報價）核准轉正為 v1.0（董事長 2026-12-11 核准） | #12 |
| 2026-12-11 | 第 6 節四列與各文件禁止條文補註例外（客戶真實姓名、Basic Auth 與 UAT 測試環境憑證可寫入；董事長 2026-12-11「全部對齊」） | #13 |
| 2026-12-11 | 專案名稱比照客戶名稱可入庫；對外提案／設計圖未公開客戶名稱須經該客戶同意；合約條款同意乙方私有版本控制儲存庫存放客戶名稱、專案名稱及 Basic Auth／UAT 測試憑證；「不填價格／無金額」對齊金額可入庫（董事長 2026-12-11 11:01「都改，都授權」） | #14 |
| 2026-12-11 | 第 6 節：撤回「Basic Auth 與 UAT 測試環境憑證可寫入本倉庫」；憑證、Token 與金鑰（正式與 UAT 皆然）一律不得寫入，UAT 測試憑證存於董事長專屬之 Google 文件、本倉庫只留連結；客戶真實姓名、專案名稱與金額維持可寫入（董事長裁定方案 B，2026-12-11） | 〔本 PR〕 |
