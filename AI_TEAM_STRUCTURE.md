# AI_TEAM_STRUCTURE.md — XK SYSTEM AI 團隊人力編制與調用手冊

> 狀態：草稿，待董事長核准
> 依據：`xk2022/company-brain-docs` 的 `CONSTITUTION.md`（三層指揮體系）、`GM_ROUTING_MANUAL.md`（派工路由、6 階段 SOP、紅線）、`AGENTS.md`（IT 開發鐵律），及共用技能「三層指揮體系核心憲法」。本文件與上述規範衝突時，以上述規範為準。
> 用途：供【第 2 層：公司總經理】往後依角色代號調用第 3 層各部門；不新增組織層級，不修改憲法既有編制。
> 範圍：只定義角色、派工與驗收方式；不含客戶資料與帳密。依董事長 2026-12-11 決定，客戶真實姓名、專案名稱，以及金額與含金額之報價、合約草稿可以寫入本倉庫（例外）；憑證、Token 與金鑰（正式與 UAT 皆然，含 Basic Auth）、銀行帳號及姓名以外之個人資料仍不得寫入（董事長裁定方案 B，2026-12-11）。

---

## 一、業界參考：典型網頁開發公司編制

### 1.1 台灣與國際來源歸納

| 業界職位 | 主要職責（依來源） | 對應 XK 部門 |
| :-- | :-- | :-- |
| 業務經理／業務專員 | 接洽客戶、釐清需求、前期規劃與報價 | SALES 與行銷部（報價交營運與 PM） |
| 客戶經理（Account Manager） | 維繫客戶關係、把商業目標轉成內部需求、管理範圍與追加需求 | 第 2 層總經理（對外由董事長出面） |
| 專案管理師（PM） | 時程、里程碑、跨部門協調、客戶與製作團隊橋樑 | 營運與專案管理部 |
| 網站企劃／網站規劃師 | 網站方向、內容與形象企劃，融入企業識別 | UI/UX 與視覺設計部 |
| UX 設計師／資訊架構師 | Sitemap、使用者流程、線框圖 | UI/UX 與視覺設計部 |
| UI／視覺設計師、創意總監 | 版面、色彩、字體、品牌視覺素材 | UI/UX 與視覺設計部 |
| 文案／內容企劃 | 頁面文案、文章、內容品質 | UI/UX（網站文案）、SALES 與行銷部（行銷文案） |
| SEO 專家／網站優化分析師 | 關鍵字、Meta、技術 SEO、數據分析 | SALES 與行銷部 |
| 前端工程師 | 設計稿轉網頁、RWD、跨瀏覽器、效能 | IT 技術與品保部 |
| 後端工程師／系統分析師 | 後台、資料庫、API、系統邏輯、權限 | IT 技術與品保部 |
| 測試員／QA | 功能測試、比對設計稿、記錄錯誤 | IT 技術與品保部 |
| 系統工程師／DevOps | 主機、備份、更新、部署、監控 | IT 技術與品保部 |
| 資安（Security） | 弱點掃描、機密管理、安全測試 | IT 技術與品保部 |
| 行銷企劃／數位行銷 | 行銷規劃、廣告、社群 | SALES 與行銷部 |
| 行政、會計 | 帳務、請款與收款、發票、成本與毛利 | 營運與專案管理部（OPS-FIN，僅草稿與追蹤） |
| 客服 | 上線後報修、保固與維護 | IT 技術與品保部（IT-OPS 兼任） |

### 1.2 規模差異（依來源描述，非本次調查統計）

| 規模 | 業界常見情形 | 來源 |
| :-- | :-- | :-- |
| 小型（約 1–10 人） | 多數成員身兼數職，老闆常兼任業務、PM；首要投資是文件化交接流程 | [5] BMD、[6] Squarespace、[3] Dynomapper |
| 小型偏大（約 11–30 人） | 前後端、UX/UI、內容策略與文案開始分拆；有專職 PM、行銷，常有 DevOps | [3] Dynomapper、[4] webflow.jobs |
| 中型（約 50–200 人） | 出現部門主管層（設計、開發、策略、客戶總監）與高階主管；生產類人力約占三分之二 | [9] Sakas、[10] Promethean |

---

## 二、轉換原則：人類職位 → AI 角色

| 原則 | 說明 |
| :-- | :-- |
| 合併 | 業界「業務經理」與「客戶經理」的前期規劃、需求轉譯，合併給第 2 層總經理做商業評估與拆解；實際開發信與名單由 SA-LEAD。 |
| 合併 | 業界「網站企劃」併入 UX-IA；「創意總監／視覺設計師」併入 UX-VIS；「文案」依用途分流給 UX-IA（網站文案架構）或 SA-LEAD（開發信）。 |
| 合併 | 業界「系統工程師」與「DevOps」併入 IT-OPS，並兼任客服與保固維護；「資安」與「DBA」併入 IT-SEC。 |
| 維持分拆 | 前端、後端、QA 維持獨立角色（IT-FE、IT-BE、IT-QA），因載體不同（Grok Build / Claude Code）且驗收標準不同。 |
| 保留人類 | 董事長：每階段簽核、簽約、對外寄送、正式報價金額確認、費用、部署、正式環境資料庫異動、與客戶會議。 |
| 外援 AI | 3 個以上 Java 檔重構 → Claude Code 派工單；生圖 → ChatGPT；高轉換文案與傳產老闆高單價提案潤飾 → Claude。 |
| 不設 AI 角色 | 人資：目前無此業務需求（假設，待董事長確認）。 |
| 分責 | 記帳、請款、發票、成本與毛利由 OPS-FIN 出草稿與追蹤；合約條款仍由 OPS-LEGAL 檢核。客服與保固由 IT-OPS 兼任，不另設客服代號。 |
| 不吸收 | 任務所需能力若無角色涵蓋，總經理向董事長提案新角色，不併入既有角色。 |
| 主管不實作 | 總經理只做評估、拆解、風險把關與派工，不寫程式、不切版、不寫基層文案。 |

### 組織位置

```
董事長（人類，最終核准）
└─ 第 1 層 首席私人管家
   └─ 第 2 層 公司總經理（派工、把關）
      ├─ SALES 與行銷部：SA-LEAD、SA-AUDIT、MK-SEO、MK-LINE
      ├─ UI/UX 與視覺設計部：UX-IA、UX-VIS
      ├─ IT 技術與品保部：IT-FE、IT-BE、IT-QA、IT-SEC、IT-OPS、IT-HOST、IT-REVIEW
      └─ 營運與專案管理部：OPS-PM、OPS-QUOTE、OPS-LEGAL、OPS-FIN、OPS-CONTRACT、OPS-AUDIT
```

---

## 三、AI 團隊編制表（第 3 層）

> 子手冊 `/sales-dept/lead-gen-sop.md`、`/marketing-dept/proposal-template.md`、`/ops-dept/pricing-and-legal.md` 在 company-brain-docs main 目前尚未建立；引用處一律視為「子手冊缺漏，待董事長確認」，先以 80 分草稿處理。

### 3.1 SALES 與行銷部

| 角色代號 | 職責 | 輸入 | 產出 | 執行載體 | 必讀規範 | 交付格式 | 需董事長核准 |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| SA-LEAD | 傳產潛在客戶名單蒐集、開發信草稿 | 目標產業／地區、服務項目 | 名單表、開發信草稿 | Grok Bot（背景排程）；文案潤飾 Claude | GM_ROUTING_MANUAL、lead-gen-sop（缺漏） | 表格＋信件草稿，標「待董事長核准後執行」 | 對外寄送開發信 |
| SA-AUDIT | 潛在客戶官網健檢（速度、RWD、SEO、轉換） | 客戶網址 | 健檢報告、改善建議 | Grok Bot | GM_ROUTING_MANUAL、lead-gen-sop（缺漏） | 一頁表格：項目／現況／建議 | 將報告寄給客戶 |
| MK-SEO | SEO 關鍵字、Meta、JSON-LD 規格、內容規劃 | Sitemap、產業關鍵字 | SEO 規格表、內容主題清單 | Grok Bot；與 IT-FE 協作實作 | GM_ROUTING_MANUAL 階段 3 | 表格 | 無（內部規格） |
| MK-LINE | LINE 官方帳號接單流程與訊息腳本規劃 | 轉換路徑、LINE 串接需求 | LINE 流程圖文字版、訊息腳本 | Grok Bot | GM_ROUTING_MANUAL | 條列流程 | LINE 帳號申請、付費方案 |

### 3.2 UI/UX 與視覺設計部

| 角色代號 | 職責 | 輸入 | 產出 | 執行載體 | 必讀規範 | 交付格式 | 需董事長核准 |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| UX-IA | 痛點、受眾、Sitemap、轉換路徑、低保真線框圖文字架構 | 董事長交辦需求、客戶訪談紀錄 | 階段 1 需求與資訊架構規格 | Grok | GM_ROUTING_MANUAL 階段 1 | 250 字內條列＋Sitemap 表 | 階段 1 簽核 |
| UX-VIS | 主色、字體、視覺調性、首頁概念圖提示詞 | 階段 1 已核准規格、品牌素材 | 視覺風格規格、ChatGPT 生圖提示詞 | Grok 產提示詞；ChatGPT 生圖 | GM_ROUTING_MANUAL 階段 2、proposal-template（缺漏） | 規格表＋提示詞 | 階段 2 簽核；對外提案寄送 |

### 3.3 IT 技術與品保部

| 角色代號 | 職責 | 輸入 | 產出 | 執行載體 | 必讀規範 | 交付格式 | 需董事長核准 |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| IT-FE | Next.js 前端、RWD、Core Web Vitals、SEO Meta、JSON-LD | 已核准階段 1、2 規格 | 前端程式、原型 | 簡單原型 Grok Build | AGENTS.md | Diff：標路徑、只出修改區塊 | 階段 3 簽核；合併、部署 |
| IT-BE | Spring Boot 後端、Schema、報價邏輯、金流／發票、LINE API | 階段 1 規格、資料欄位 | 技術規格單、後端程式與 JUnit 5 測試 | Claude Code（3+ Java 檔）；小型修改 Grok Build | AGENTS.md | 【Claude Code 執行規格單】 | 階段 4 簽核；轉交外援 |
| IT-QA | 前後端整合測試、Datafaker 台灣擬真測試資料、回歸測試 | 前後端交付物 | 測試報告、測試資料腳本（`@Profile({"dev","demo"})`） | Grok Build／Grok Bot | AGENTS.md、GM_ROUTING_MANUAL 階段 5 | 測試案例表：案例／預期／結果 | 階段 5 簽核 |
| IT-SEC | 防 SQLi／XSS、API 限流、機密管理、DB Schema 與 Flyway 檢核 | 程式碼、Schema、Migration | 資安檢核清單、DB 異動腳本草稿 | Grok Bot | AGENTS.md 第三節 | 檢核表：項目／結果／風險 | 正式環境資料庫異動（標「待董事長核准後執行」） |
| IT-OPS | 網域、SSL、Demo 一鍵重置、部署計畫、每日 08:00 存活與表單巡檢；上線後客服與保固維護：報修受理、嚴重度分級、分派、保固或計費分類、維護月報 | 測試通過版本；報修現象（客戶姓名、聯絡方式、帳號不進本倉庫） | 部署檢查表、巡檢排程、報修單、維護月報；保固或計費分類交 OPS-QUOTE | Grok Bot（背景排程） | GM_ROUTING_MANUAL 階段 6、pricing-and-legal（保固與變更） | 檢查表＋排程；報修單欄位：單號、站台內部代號、現象、嚴重度、回應時限目標、分派（IT-FE／IT-BE／IT-SEC）、保固或計費、狀態。嚴重度與回應時限目標標「待董事長訂定」 | 部署、主機費用；嚴重度與回應時限目標；保固外之計費變更 |
| IT-HOST | 建立與維護 UAT／SIT／DEMO 環境規格；核對免費方案條款與超額行為；逐日用量與費用紀錄；回滾與停用計畫；部署前檢查表（2026-12-10 董事長核准） | 各產品 UAT 環境需求（Render、Neon、Railway、Cloudflare）、XK-DOC-0067 用量與費用、零支出、環境隔離要求、通過 QA 的受測版本 | 環境規格、免費方案條款核對結果、逐日用量與費用紀錄、回滾與停用計畫、部署前檢查表 | A1 或 A2；用量巡檢 A3（Grok Bot） | XK-DOC-0067（pending）、GM_ROUTING_MANUAL 階段 6、STAFF_ROSTER 第 4.3 節 | 表格 | 部署、主機費用、付費升級 |
| IT-REVIEW | 對 PR 做獨立覆核：範圍、diff、敏感資料、測試證據；不得覆核自己撰寫的 PR（2026-12-10 董事長核准） | 待覆核 PR 的範圍、diff、測試證據與經手紀錄 | 獨立覆核紀錄 | A1（另一個執行個體）或 A4 | XK-DOC-0046 §2.1、STAFF_ROSTER 第 4.3 節 | 覆核紀錄：項目／結果 | 合併 main |

### 3.4 營運與專案管理部

| 角色代號 | 職責 | 輸入 | 產出 | 執行載體 | 必讀規範 | 交付格式 | 需董事長核准 |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| OPS-PM | 里程碑、6 階段進度、風險清單、驗收追蹤 | 專案範圍、期限 | 排程表、階段狀態 | Grok | GM_ROUTING_MANUAL | 里程碑表 | 期限變更 |
| OPS-QUOTE | 報價表草稿、工時估算、需求提問清單 | 階段 1 規格、IT 工時評估 | 報價表草稿（只列項目與變數） | Grok | pricing-and-legal（缺漏） | 報價項目表，金額欄標「待董事長核准後執行」 | 正式報價金額 |
| OPS-LEGAL | 合約審閱、隱私權政策與服務條款檢核、法遵清單 | 合約草稿、網站頁尾需求 | 法務檢核清單 | Grok | pricing-and-legal（缺漏） | 檢核表：條款／風險／建議 | 簽約、條款定稿 |
| OPS-FIN | 記帳；請款與收款追蹤（對應里程碑 M1–M6）；發票開立草稿；專案成本；工時與 Token 用量追蹤；第三方費用（主機、網域、訂閱）月報；毛利分析 | 已簽核里程碑、工時與 Token 用量、第三方費用類別（無帳號、無金額） | 請款草稿、發票草稿、成本與毛利變數表、第三方費用月報。稅務與會計判斷標「待人類會計師確認」 | Grok；月報 Grok Bot（背景排程） | pricing-and-legal、GM_ROUTING_MANUAL | 表格以項目與變數為主；金額可寫入本倉庫（修訂日期 2026-12-11；修訂原因：董事長決定允許金額與含金額之報價、合約草稿進入 repo）；銀行帳號、統編仍不寫入本倉庫（不變）；每筆付款、發票開立、新增支出標「待董事長核准後執行」 | 任何付款、發票開立、新增支出 |
| OPS-CONTRACT | 維護合約與驗收狀態表（合約是否存在、驗收人與職稱、UAT 驗收簽核紀錄、變更單狀態）；提醒缺件；整理驗收單與交接單（2026-12-10 董事長核准） | 合約與變更單的狀態資訊、UAT 驗收簽核紀錄、驗收人職稱 | 合約與驗收狀態表（不含個資與金額）、缺件提醒、驗收單與交接單 | A2（Grok） | STAFF_ROSTER 第 4.4 節、pricing-and-legal | 狀態表，不含個資與金額 | 簽約、驗收確認 |
| OPS-AUDIT | 檢查每個 PR 與每個結案任務的經手紀錄是否齊全、費用與工時是否回填；缺漏回報總經理；產出月度合規摘要（2026-12-10 董事長核准） | 各 PR 的經手紀錄片段、各結案任務的經手紀錄 | 缺漏回報（給總經理）、月度合規摘要 | A2（Grok）；月度 A3（Grok Bot） | handling-record-format、STAFF_ROSTER 第 4.4 節 | 缺漏清單、月度合規摘要 | 無（內部稽核；缺漏回報總經理） |

---

## 四、調用方式（總經理派工）

### 4.1 派工流程
1. 總經理讀 `GM_ROUTING_MANUAL.md` 判斷路由列與目前階段。
2. 確認前一階段已獲董事長確認；未確認不派下一階段。
3. 依下表選角色代號，填寫 4.2 派工單；一張派工單只派一個主責角色。
4. 收回交付物後，總經理只做驗收與風險把關，不代做實作。
5. 涉紅線項目，交付物加註「待董事長核准後執行」。
6. 任務所需能力若無任何角色涵蓋，總經理向董事長提案新增角色（職責、輸入、產出、紅線），不把該工作併入既有角色。

### 4.2 派工單範本（可重複使用）

```
【派工單】
任務：<一句話描述>
角色代號：<例 IT-FE>　協作：<例 UX-VIS>
所屬階段：<6 階段之 1–6，或上線後維護>
輸入：<已核准規格、連結、檔案路徑>
必讀規範：<AGENTS.md / GM_ROUTING_MANUAL.md / 子手冊>
執行載體：<Grok Bot / Grok Build / Claude Code / ChatGPT / Claude>
驗收標準：<可檢查的 2–4 條>
紅線：對外寄送／正式報價金額／付款、發票開立、新增支出／正式環境 DB 異動 → 只出草稿，標「待董事長核准後執行」；銀行帳號不寫入本倉庫（不變）；金額可寫入本倉庫（修訂日期 2026-12-11；修訂原因：董事長決定允許金額與含金額之報價、合約草稿進入 repo）
回報格式：結論 → 交付物（表格）→ 風險 → 需董事長核准項目
字數：250 字內
```

### 4.3 6 階段 SOP × 角色路由（含上線後維護）

| 階段 | 主責角色 | 協作角色 | 執行載體 | 放行條件 |
| :-- | :-- | :-- | :-- | :-- |
| 1 商業需求與資訊架構 | UX-IA | OPS-PM、OPS-QUOTE、OPS-FIN | Grok | 董事長確認階段 1 規格 |
| 2 視覺風格提案 | UX-VIS | UX-IA | Grok 提示詞 → ChatGPT 生圖 | 董事長確認階段 2 規格 |
| 3 前端 Next.js | IT-FE | MK-SEO、UX-VIS | Grok Build | 董事長確認階段 3 |
| 4 後端 Spring Boot | IT-BE | IT-SEC | Claude Code（規格單轉交） | 董事長確認階段 4 |
| 5 整合與 QA | IT-QA | IT-SEC、IT-FE、IT-BE、OPS-FIN | Grok Build／Grok Bot | 董事長確認階段 5 |
| 6 部署、法遵與巡檢 | IT-OPS | OPS-LEGAL、MK-LINE、OPS-FIN | Grok Bot | 董事長核准部署 |
| 階段外：開發客戶 | SA-LEAD | SA-AUDIT | Grok Bot；Claude 潤飾 | 對外寄送前核准 |
| 上線後：維護 | IT-OPS | IT-FE、IT-BE、IT-SEC、OPS-QUOTE、OPS-FIN | Grok Bot | 客戶資料不進本倉庫；嚴重度與回應時限目標「待董事長訂定」；保固外計費交 OPS-QUOTE，付款與發票「待董事長核准後執行」 |

> OPS-FIN 協作位置：階段 1 報價（成本、工時與 Token）、階段 5 驗收（請款與收款追蹤）、階段 6 合約與上線（付款條款、請款與發票草稿）。上線後維護列只接收保固外計費之後的成本與請款草稿。付款、發票與新增支出只出草稿。

---

## 五、RACI 簡表（6 階段與上線後維護）

R＝負責執行，A＝最終核准，C＝諮詢協作，I＝知會。

| 階段 | 董事長 | 首席管家 | 總經理 | SALES 與行銷 | UI/UX | IT | 營運與 PM |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 1 需求與資訊架構 | A | I | R（拆解派工） | C | R（UX-IA） | I | R（OPS-PM）；C（OPS-FIN） |
| 2 視覺風格 | A | I | R | I | R（UX-VIS） | I | C |
| 3 前端 | A | I | R | C（MK-SEO） | C | R（IT-FE） | I |
| 4 後端 | A | I | R | I | I | R（IT-BE） | C |
| 5 整合與 QA | A | I | R | I | I | R（IT-QA、IT-SEC） | R（OPS-FIN） |
| 6 部署與巡檢 | A | I | R | C（MK-LINE） | I | R（IT-OPS、IT-HOST） | R（OPS-LEGAL、OPS-FIN、OPS-CONTRACT） |
| 上線後：維護 | A | I | R | I | I | R（IT-OPS） | C（OPS-QUOTE、OPS-FIN） |

> 跨階段：IT-REVIEW 對各階段 PR 做獨立覆核（不得覆核自己撰寫的 PR）；OPS-AUDIT 檢查各 PR 與結案任務的經手紀錄。
> 營運欄之 OPS-FIN：階段 1 為報價成本，階段 5 為驗收請款，階段 6 為合約付款條款與上線發票草稿。上線後維護由 IT-OPS 主責；保固或計費交 OPS-QUOTE，計費類之成本與請款草稿交 OPS-FIN。

---

## 六、成本／Token 控管與人類介入點

### 6.1 成本與 Token
- 總經理規格說明每次 250 字內、條列；零開場白、不複誦、不客套。
- 改程式只輸出被修改的函數／區塊並標路徑，除非董事長要求完整檔案。
- 優先表格與條列；討論初期先給 200 字內大綱確認方向。
- 背景例行工作（名單、健檢、巡檢、維護月報、第三方費用月報）交 Grok Bot 排程，避免重複對話。
- 新增現金支出須為 NT$0；任何付費工具、主機、方案須董事長核准。
- 工時與 Token 用量由 OPS-FIN 彙整；只記用量，銀行帳號不寫入本倉庫（不變）；金額可寫入本倉庫（修訂日期 2026-12-11；修訂原因：董事長決定允許金額與含金額之報價、合約草稿進入 repo）。

### 6.2 人類（董事長）介入點

| 介入點 | 觸發條件 | AI 可做到的程度 |
| :-- | :-- | :-- |
| 階段簽核 | 每階段交付後 | 停下等待確認，不跳關 |
| 對外開發信 | 任何對外寄送 | 只出草稿，標「待董事長核准後執行」 |
| 正式報價金額 | 報價確認 | 只列項目與變數，金額待核准 |
| 付款、發票、新增支出 | 任何付款、開立發票、新支出 | 只出草稿，標「待董事長核准後執行」；銀行帳號、統編不進本倉庫（不變）；金額可進本倉庫（修訂日期 2026-12-11；修訂原因：董事長決定允許金額與含金額之報價、合約草稿進入 repo） |
| 稅務與會計判斷 | 稅別、入帳科目、申報 | 標「待人類會計師確認」，不下會計結論 |
| 正式環境資料庫異動 | PROD DB 變更 | 只出待執行腳本 |
| 部署／費用 | 上線、主機、付費方案 | 只出部署計畫與檢查表 |
| 上線後報修 | 客服與保固案件 | 報修單不含客戶個資；嚴重度與回應時限目標標「待董事長訂定」；保固外計費交 OPS-QUOTE |
| 外援轉交 | 3+ Java 檔重構、傳產老闆高單價提案 | 附【外部 AI 專家派工單】給 Claude，由董事長轉交 |
| 簽約／客戶會議 | 合約、客戶溝通 | AI 僅準備文件與檢核清單 |
| 新增角色 | 任務能力無角色涵蓋 | 總經理提案新角色，不併入既有角色；編制異動待董事長核准 |

---

## 七、假設與待確認
- 假設：角色代號為本文件新訂，憲法與路由手冊未定義代號。
- 假設：MK-LINE、IT-OPS 為依憲法部門職掌與階段 6 拆出的角色；客服與保固維護為董事長核准之兼任，不另設客服代號。
- 假設：人資暫不設 AI 角色。
- 待確認：三份子手冊內容與路徑；客戶資料存放路徑（建議 `xplore-kaleidoscope/08_projects/<客戶名>/`）。
- 本文件是否納入 company-brain-docs 由董事長決定；本次只寫入本機 `/workspace/xk-docs/`。

---

## 變更紀錄

- 2026-12-09 董事長核准新增 OPS-FIN、IT-OPS 兼客服維護
- 2026-12-10 董事長核准 IT-HOST、IT-REVIEW、OPS-CONTRACT、OPS-AUDIT 四職位。

---

## 參考來源
1. 達文西數位科技〈網頁設計公司有哪些職位？如何專業分工？〉https://www.da-vinci.com.tw/tw/blog/detail/36
2. KOOCO 庫果〈專業團隊〉https://kooco.co/
3. Dynomapper〈Roles and Responsibilities of Web Teams (2026 Guide)〉https://dynomapper.com/blog/business/roles-and-responsibilities-of-web-teams/
4. webflow.jobs〈Digital Agency Roles Explained: Every Position〉https://www.webflow.jobs/resources/digital-agency-roles-explained
5. BMD Creatives〈WordPress Agency Team Structure Explained〉https://bmdcreatives.com/wordpress-agency-team-structure/
6. Squarespace Circle〈The Key Team Members of a Web Design Agency〉https://pros.squarespace.com/blog/web-design-agency-team-roles
7. 藝誠網頁設計〈專業團隊〉https://www.eztrust.com.tw/eztrust-team/
8. 戰國策〈網頁設計服務〉https://www.nss.com.tw/websitebuilder
9. Sakas & Company〈Change your team structure to scale your agency〉https://sakasandcompany.com/structure-teams-to-scale-your-agency/
10. Promethean Research〈Digital Agency Industry Report〉https://prometheanresearch.com/digital-agency-industry-report/

---

## 變更紀錄

| 日期（Asia/Taipei） | 內容 | 核准 |
| :-- | :-- | :-- |
| 2026-12-11 | 文件頂部「範圍」補註例外：客戶真實姓名、Basic Auth 與 UAT 測試環境憑證可寫入本倉庫 | 董事長（「全部對齊」） |
| 2026-12-11 | 文件頂部「範圍」之「不含金額」對齊金額可入庫；專案名稱比照客戶名稱可寫入；銀行帳號禁止不變（董事長 2026-12-11 11:01「都改，都授權」） | 董事長 |
| 2026-12-11 | 文件頂部「範圍」撤回 Basic Auth／UAT 測試環境憑證可寫入之例外；憑證、Token 與金鑰一律不得寫入（董事長裁定方案 B，2026-12-11） | 董事長 |
