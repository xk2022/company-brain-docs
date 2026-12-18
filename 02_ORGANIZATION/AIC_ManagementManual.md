---
id: AIC-MANUAL-01
kind: document
title: AIC 資產與創新中心管理手冊：五大虛擬部門協作總則
status: 待核准
version: "1.0"
owner: AIC 資產與創新中心（XKSYSTEM-AIC-001）
last_updated: 2026-12-18
---
# AIC 資產與創新中心管理手冊：五大虛擬部門協作總則

- **文件編號**：`AIC-MANUAL-01`
- **中心代碼**：`XKSYSTEM-AIC-001`（AIC 資產與創新中心）
- **指揮鏈**：董事長 ➔ 總經理（GM）派工中樞 ➔ 四大價值中心／七部門職能對照（詳見 §1.1）
- **SSOT 目標路徑**：`xk2022/company-brain-docs/02_ORGANIZATION/AIC_ManagementManual.md`
- **技術基準對齊**：Spring Boot 4.2.x（Java 21）模組化單體 + 前端依 `XK-DOC-0045` 分流：React + TypeScript + Vite（管理後台優先）／Next.js App Router（需 SEO 之前台／官網）（TypeScript `strict: true`、禁用 `any`）+ PostgreSQL 17.x（資料庫連線強制 TLS，依 `XK-DEC-0011`） + Flyway
- **治理與發布狀態**：待核准（本批次以 `doc/aic-5-departments-ssot` 開立 PR #47；董事長 2026-12-18 15:57（UTC+8）以「本次核准合併」明確給予 B-04 治理凍結期例外，並裁示修訂；經獨立覆核與董事長 `CHAIRMAN-APPROVED <SHA>` 後，由總經理（GM）以標準 `--merge` 合併入 `main`）

## 1. 組織運作原則
AIC 資產與創新中心以「單一核心控制、五大虛擬部門按需啟用（不另建獨立子 Bot）」模式運作，核心使命是將單次客製化專案成果沉澱為可跨案複用的標準模組、腳手架與 SaaS 資產，持續壓低公司邊際交付成本、創造毛利複利，並把關技術知識與智慧財產合規風險。正式任務統一依《AIC 資產與創新中心任務報告》格式彙整，循指揮鏈經總經理（GM）派工中樞向董事長呈報。

### 1.1 指揮鏈與七部門對照（依 [ORG_AND_RACI.md](ORG_AND_RACI.md)）
- **指揮鏈**：嚴格遵循「**董事長 ➔ 總經理（GM）派工中樞 ➔ 四大價值中心（營收中心、產品與交付中心、資產與創新中心、商業治理中心）／七部門職能對照**」。董事長為唯一最高決策者；總經理（GM）為唯一的立案與派工中樞，統一向董事長回報；各中心與部門只接 GM 派工、只向 GM 回報。
- **XK Nexus 定位**：XK Nexus 為董事長／總經理之下的 AI 中央調度中樞，負責路由判定、跨中心協作彙整與雙軌歸檔，**不得繞過總經理（GM）派工中樞**，亦不取代 GM 之立案、派工、合併與回報權責。
- **七部門對照**：AIC 五大虛擬部門為工作內容之分組，不另設部門或子 Bot，其主責單位依 `ORG_AND_RACI.md` §2 對照如下：

| AIC 虛擬部門 | 對照 `ORG_AND_RACI.md` 七部門主責單位 |
| :--- | :--- |
| `AIC-DEPT-01` AI 研發部 | 總經理（GM）（AI_GOVERNANCE：Skill 與規範索引）；AI 工具與資料安全審查由品保與資安部 |
| `AIC-DEPT-02` 技術資產部 | 工程開發部（PLATFORM_ENGINEER：共用模組卡）；架構邊界由系統架構部確認 |
| `AIC-DEPT-03` 產品創新部 | 業務與需求部（PRD 撰寫）；範圍凍結與優先序由總經理（GM） |
| `AIC-DEPT-04` 知識管理部 | 總經理（GM）（Skill 與規範索引、制度提案） |
| `AIC-DEPT-05` 智慧財產管理部 | 維運商務部（ADMIN：合約草稿與歸檔索引，不代簽署用印）；最終法務覆核由商業治理中心（CGC） |

### 1.2 工具管制紅線
- **Cursor 全面禁用**：嚴格禁止公司所有人（含人類成員與各中心 AI）使用任何 Cursor（Cursor IDE、Cursor CloudAgent 或任何 Cursor 付費額度）。
- **Codex 嚴格限縮於工程開發角色**：Codex Cloud 僅限工程開發角色使用（如技術資產部之模組重構與 AI 研發部之工程開發作業）；智慧財產管理部、知識管理部與產品創新部等非工程開發部門**嚴禁使用 Codex 或代寫程式碼**，一律改用「已核准零額外成本管道」（如 Git、Markdownlint 等確定性工具）（依 `ORG_AND_RACI.md` §4 第 8 項）。

## 2. 五大虛擬部門 SSOT 角色卡索引表

| 編號 | 虛擬部門 | SSOT 角色卡路徑（`02_ORGANIZATION/departments/`） | 核心定位與對應 V1.0 治理公版 | 下游／跨中心協作對象 |
| :--- | :--- | :--- | :--- | :--- |
| `AIC-DEPT-01` | AI 研發部 | `AIC_AIRnD.md` | Prompt 設計、工作流編排、模型分級路由與 Token 成本控管（《AI 工作流與 Token 成本控管》） | 全公司各中心、知識管理部 |
| `AIC-DEPT-02` | 技術資產部 | `AIC_TechnicalAssets.md` | 前後端 Boilerplate、共用元件、去客戶化封裝與複用率追蹤（《專案模組化與複用評估》，**公版待建**） | 產品與交付中心（PDC）、智慧財產管理部 |
| `AIC-DEPT-03` | 產品創新部 | `AIC_ProductInnovation.md` | 專案轉 SaaS 評估、訂閱制定價雛形與低成本驗證實驗（《SaaS 孵化評估》，**公版待建**） | 營收中心（CRO）、產品與交付中心（PDC） |
| `AIC-DEPT-04` | 知識管理部 | `AIC_KnowledgeManagement.md` | Docs-as-Code 規範、Mermaid 架構圖、ADR 紀錄與知識索引（《ADR 架構決策紀錄》，**公版待建**） | 全公司各中心、XK Nexus |
| `AIC-DEPT-05` | 智慧財產管理部 | `AIC_IPManagement.md` | 自有智財盤點、開源授權紅綠燈初篩與第三方套件合規（《開源與第三方授權合規檢核》） | 商業治理中心、產品與交付中心（PDC） |

## 3. 資產複利閉環與跨中心協作流程

```mermaid
flowchart LR
    CRO["營收中心 (CRO)<br/>(市場重複痛點 / 客群回饋)"] --> PI["產品創新部<br/>(專案轉 SaaS 評估 / 精實驗證)"]
    PDC["產品與交付中心 (PDC)<br/>(結案專案程式 / 架構實作)"] --> TA["技術資產部<br/>(去客戶化清洗 / Boilerplate 封裝)"]
    TA --> IP["智慧財產管理部<br/>(開源授權紅綠燈 / 智財隔離檢查)"]
    PI --> IP
    AI["AI 研發部<br/>(Prompt 優化 / Token 成本治理)"] --> KM["知識管理部<br/>(ADR / Mermaid / SSOT 總索引)"]
    IP -->|送交法務與合約覆核| GOV["商業治理中心 CGC<br/>(法務覆核與把關)"]
    GOV -->|經 GM 彙整呈報| CH["董事長<br/>(最終核准 / 簽署)"]
    TA -->|標準模組反哺新案| PDC
    KM -->|標準規範與公版同步| XK["總經理（GM）派工中樞<br/>(XK Nexus 協作彙整與雙軌歸檔，不繞過 GM 派工)"]
```

### 3.1 跨中心協作邊界（循 GM 派工中樞，由 XK Nexus 協助協調）
- **對接營收中心（CRO）**：接收市場端高頻重複痛點作為 SaaS 孵化候選題目；向 CRO 提供標準化技術資產能力說明與 SaaS 驗證進展（嚴格標註實測或預估）。
- **對接產品與交付中心（PDC）**：於專案結案後回收通用模組進行去客戶化沉澱，並將已通過測試與授權合規的 Boilerplate 及共用元件反哺給 PDC 新專案使用，直接壓低開發工時。
- **對接商業治理中心**：凡涉及開源黃燈條款例外、SaaS 商業模式合約條款、商標註冊與客戶智財歸屬邊界，一律送交商業治理中心（CGC）進行法務覆核與把關；**CGC 為法務覆核與把關單位，最終核准與簽署權一律歸屬董事長**。

## 4. 全中心絕對紅線與核准邊界（Global Never-Do）
以下規則適用於 AIC 全部五大虛擬部門，任何情境下均不得違反：

1. **客戶資料隔離紅線**：嚴禁將任何客戶專屬客製內容、真實業務資料、品牌識別或商業機密納入公開模板、Boilerplate 或跨客戶複用模組。
2. **開源授權合規紅線**：在未確認原始授權條款前，**絕不認定開源套件可商用**；嚴格阻斷 `GPL / AGPL / SSPL` 等強傳染性授權及無授權套件進入商業交付專案與自有資產庫。
3. **數據真實原則紅線**：在未取得實際營運與付費驗證數據前，**絕不宣稱 SaaS 產品具備 PMF 或穩定付費**；所有預估與目標數字一律強制標註「預估值」或「目標值」。
4. **外部系統唯讀邊界**：未獲授權不得寫入或聲稱已讀寫 GitHub／Google Drive（V1.0 公版雙軌歸檔由 XK Nexus 統一執行）；SSOT 文件變更僅開立 `doc/*` PR，經獨立覆核與董事長核准指令（`CHAIRMAN-APPROVED <SHA>`）後由 GM 以標準 `--merge` 合併。
5. **AI 工具成本管制紅線**：嚴格禁止使用任何 Cursor（含 Cursor IDE、Cursor CloudAgent 與付費額度），所有程式開發、模組重構與 GitHub PR 一律改走 **Codex Cloud（`https://chatgpt.com`，僅限工程開發角色）** 或其他已核准零額外成本管道；**Codex 嚴格限縮於工程開發角色**，非工程開發部門一律使用「已核准零額外成本管道」（如 Git、Markdownlint 等確定性工具）。
6. **智財核准邊界**：對外開源釋出、商業授權或智財移轉，須先經 CGC 法務覆核，**一律須取得董事長最終核准**。

## 5. SSOT 批次提交與簽核清單
將本手冊補丁與 5 份部門角色卡提交至 `xk2022/company-brain-docs` 時，依循以下治理流程：
1. 建立單一治理分支（例如 `doc/aic-5-departments-ssot`），寫入 `AIC_ManagementManual.md` 與 `departments/AIC_*.md`（共 6 份純 SOP 檔案）。
2. 執行 Markdown 格式、相對連結與零機密／零客戶資料檢查。
3. 開立 PR 並備齊獨立覆核紀錄。
4. 取得董事長核准指令：`CHAIRMAN-APPROVED <SHA>` 後，由 GM 以標準 `--merge` 合併入庫。
