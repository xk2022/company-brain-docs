---
id: XKSYS-SOP-APP-01
kind: sop-appendix
title: 附錄：新案件全生命週期（Stage 1～6）跨中心角色流轉與 GATE 卡控標準圖
status: 待核准
version: "1.0"
owner: XK NEXUS AI 中央管理總部 / CGC 商業治理中心
applies_to: 全公司四大中心（CRO、PDC、CGC、AIC）
last_updated: 2026-12-18
---
# 附錄：新案件全生命週期（Stage 1～6）角色流轉與 GATE 卡控規範

> **治理註記**：本附錄原為 B-04 治理凍結期預備草稿；董事長 2026-12-18 16:04（UTC+8）裁示「照你建議優化，並立即推送與前幾項 PR 一同合併」，核准本次 B-04 凍結例外並依建議優化後入庫。正式生效仍以董事長核准（PR COMMENT `CHAIRMAN-APPROVED <SHA>`）為準。
>
> **指揮鏈**：全公司跨中心派工一律依 `02_ORGANIZATION/ORG_AND_RACI.md`，循「**董事長 ➔ 總經理（GM）派工中樞 ➔ 四大價值中心／七部門職能對照**」運作；XK Nexus 中央調度總管於董事長與總經理之下執行協調與調度，**不繞過 GM 派工**。

本附錄定義標準客製化專案（含合約 NT$300,000 以下之 T1 快速通道）從商機開發、報價審約、工程實作、獨立審查到上線結案與資產沉澱的端到端跨中心協作路徑。全案標準主路徑共動用 **21 個不重複虛擬部門角色**（其餘 6 個支援／特殊型角色依觸發條件按需啟用）。

## 一、 端到端六階段角色流轉與三段式 GATE 卡控圖（Mermaid）

```mermaid
flowchart TD
    %% Stage 1
    subgraph S1["Stage 1：商機開發與需求初拆（3 角色）"]
        CRO_MR["CRO｜市場研究部<br/>(ICP 定位與痛點篩選)"] --> CRO_BD1["CRO｜業務開發部<br/>(訪談與需求清單整理)"]
        CRO_BD1 <-->|透過 XK NEXUS 協調<br/>（依 ORG_AND_RACI.md 經 GM 派工中樞，不繞過 GM）| PDC_PM1["PDC｜產品管理<br/>(P0 範疇與排除項初劃)"]
    end

    %% Stage 2
    subgraph S2["Stage 2：工時估價與報價審約（4 角色）"]
        PDC_TA["PDC｜技術架構<br/>(架構評估與交付人天成本)"] --> CRO_BD2["CRO｜業務開發部<br/>(報價建議草稿：毛利 ≥70%)"]
        CRO_BD2 --> CGC_FIN1["CGC｜財務與會計部<br/>(毛利與 50/30/20 現金流覆核)"]
        CRO_BD2 --> CGC_LEG["CGC｜法務與合約管理部<br/>(驗收 / CR 4h / 智財條款檢核)"]
        CGC_FIN1 & CGC_LEG --> CGC_AUD1["CGC｜內部稽核與風險管理部<br/>(送審前獨立合規覆核)"]
        CGC_AUD1 --> EXEC_SIGN["GM 起草呈報 ➔ 董事長最終核准簽約"]
    end

    %% Stage 3
    subgraph S3["Stage 3：簽約啟動與規格定稿（5 角色）"]
        CGC_ADM1["CGC｜行政管理部<br/>(用印登記與受控 GDrive 建檔)"] --> CGC_FIN2["CGC｜財務與會計部<br/>(確認 50% 預付款入帳放行)"]
        CGC_FIN2 --> PDC_PJM["PDC｜專案管理<br/>(WBS 排程與客戶依賴截止日)"]
        PDC_PJM --> PDC_PM2["PDC｜產品管理<br/>(PRD 與 GWT 驗收條件凍結)"]
        PDC_PM2 --> PDC_UIUX["PDC｜UI/UX 設計<br/>(Tailwind 規範與全狀態原型)"]
    end

    %% Stage 4
    subgraph S4["Stage 4：工程實作與自測（4 角色）"]
        PDC_DB["PDC｜資料庫工程<br/>(PostgreSQL 17.x + Flyway)"] --> PDC_BE["PDC｜後端工程<br/>(Spring Boot 4.2.x + JUnit 5)"]
        PDC_BE --> PDC_FE["PDC｜前端工程<br/>(React+Vite / Next.js + TS strict)"]
        PDC_FE --> PDC_OPS1["PDC｜維運與部署<br/>(dev 建置 / 測試 / Gitleaks 掃描)"]
        PDC_OPS1 --> G1{{"GATE 1：工程自測通過<br/>(建置全綠 + Gitleaks 0 外洩)"}}
    end

    %% Stage 5
    subgraph S5["Stage 5：獨立品保資安審查與 UAT（5 角色）"]
        G1 --> PDC_QA["PDC｜品質保證 (QA)<br/>(正負向與權限測試 + UAT 清單)"]
        PDC_QA --> CGC_SEC["CGC｜資訊安全及權限管理部<br/>(XK-DOC-0023 方案 B / 核心骨架檢查)"]
        CGC_SEC --> CGC_AUD2["CGC｜內部稽核與風險管理部<br/>(非作者獨立審查，杜絕自寫自審)"]
        CGC_AUD2 --> G2{{"GATE 2：品保與資安獨立審查通過"}}
        G2 --> UAT_CHAIR["董事長核准<br/>(CHAIRMAN-APPROVED &lt;SHA&gt;)"]
        UAT_CHAIR --> UAT_MERGE["GM 以標準 --merge 合併<br/>(dev ➔ release/uat)"]
        UAT_MERGE --> UAT_ENV["PDC｜維運與部署 + 客戶交付 + CRO 客戶關係<br/>(release/uat 獨立網址驗證 + CR 4h 控管)"]
    end

    %% Stage 6
    subgraph S6["Stage 6：終審上線、結案與資產沉澱（7 角色）"]
        UAT_ENV --> UAT_DONE["客戶簽署 UAT 驗收單且確認合約各期款項含尾款 100% 入帳"]
        UAT_DONE --> CGC_CHK["CGC｜財務與會計部 + 內部稽核部<br/>(確認驗收簽署與尾款 100% 入帳)"]
        CGC_CHK --> PROD_CHAIR["董事長核准<br/>(CHAIRMAN-APPROVED &lt;SHA&gt;)"]
        PROD_CHAIR --> G3{{"GATE 3：總經理終審通過<br/>(GM 以標準 --merge 合併 release/uat ➔ release/prod)"}}
        G3 --> CLOSE["PDC｜客戶交付 + CGC｜行政管理部<br/>(操作手冊移交 + 受控 GDrive 唯讀封存)"]
        CLOSE --> AIC_ALL["AIC｜技術資產 + 知識管理 + 智慧財產管理<br/>(去客戶化模組沉澱 / 開源授權複查 / ADR 紀錄)"]
    end

    %% 階段銜接（以各階段實際出口／入口節點串接）
    PDC_PM1 --> PDC_TA
    EXEC_SIGN --> CGC_ADM1
    PDC_UIUX --> PDC_DB
```

## 二、 各階段核心卡點與權責邊界摘要

| 階段 | 關鍵放行卡點 | 不可逾越之治理紅線 |
| :--- | :--- | :--- |
| **Stage 1～2** | **董事長最終核准簽約** | 技術工時必須來自 PDC（嚴禁 CRO 自估）；毛利率 ≥ 70%、折扣 ≤ 10%、預付款 ≥ 50%、尾款 ≤ 20%；報價與合約須經 CGC 獨立覆核。 |
| **Stage 3** | **50% 預付款實際入帳** | 未確認預付款入帳前不得啟動開發；PRD 凍結後免費微調累計上限 4 小時；正式商業與客戶檔案僅存受控 Google Drive。 |
| **Stage 4** | **GATE 1（工程自測通過）** | 嚴格禁用 Cursor；前端 TS `strict: true`（禁 `any`）；資料庫強制 PostgreSQL 17.x + Flyway（禁 `ddl-auto: update`）；不得擅動核心安全骨架。 |
| **Stage 5** | **GATE 2（品保與資安獨立審查）＋ 董事長核准 `CHAIRMAN-APPROVED <SHA>`** | 嚴格執行非作者獨立覆核（杜絕自寫自審）；嚴守 `XK-DOC-0023` 方案 B（零憑證、零真實個資、零底價外露）；僅限獨立 `release/uat` 網址測試。`dev ➔ release/uat` 須先取得**董事長核准（PR COMMENT `CHAIRMAN-APPROVED <SHA>`，`<SHA>` ＝ 合併時 PR Head SHA）**，再由 **GM 以標準 `--merge` 合併**；核准權與合併動作分開，未取得董事長核准不得合併。 |
| **Stage 6** | **董事長核准 `CHAIRMAN-APPROVED <SHA>` ＋ GATE 3（總經理終審上線）** | T1 專案須待**客戶簽署 UAT 驗收單且確認合約各期款項含尾款 100% 入帳**後，先取得**董事長核准（PR COMMENT `CHAIRMAN-APPROVED <SHA>`）**，始由 **GM 以標準 `--merge` 將 `release/uat` 合併至 `release/prod`**；核准權與合併動作分開。**程式不併入 `main`**（`main` 僅由總經理同步核心文件）；AIC 沉澱資產須徹底剝離客戶資料與確認開源授權。 |

## 三、 按需啟用之其餘 6 個特殊／支援型角色觸發條件
當案件涉及以下非標準情境時，由對應中心主任按需啟用其餘 6 個虛擬部門：
1. **CRO｜品牌行銷部**：專案轉化為公開去敏成功案例（Case Study）或搭配 SEO／內容行銷活動時（須經董事長核准始得對外發布）。
2. **CRO｜商業合作部**：案件來自異業轉介紹、通路代理或聯合承攬，涉及夥伴信用評估與分潤試算（扣佣後淨毛利仍須 ≥ 70%）時。
3. **AIC｜AI 研發部**：案件包含 AI 提示詞設計、工作流編排或需執行模型路由與 Token 成本最佳化時。
4. **AIC｜產品創新部**：案件需求在 3 家以上客戶重複出現，評估轉化為標準化 SaaS 產品與驗證實驗時。
5. **CGC｜公司制度管理部**：專案執行中發現跨中心作業規範衝突，需修訂公司制度或目錄秩序時。
6. **CGC｜人力資源部**：專案需調度外部協作人員、調整角色 RACI 權責或執行人員入離職權限回收時。
