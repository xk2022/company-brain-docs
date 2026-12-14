> **CB-ARCH-001 相容保留候選。** 本檔保留歷史角色代碼及既有強制產物；V2責任逐項映射見 [遷移方案](../LEGACY_ROLE_MIGRATION.md)，完整角色制度見 [17角色與RACI](../ORG_AND_RACI.md)。舊文件不再作V2新增派工的獨立權威；未生效前操作仍受現行正式授權限制。此為文件指標，不修改正式Bot提示詞或擴張Codex權限。

# 部門手冊：ARCHITECTURE 系統架構部 (ARCHITECTURE.md)

- **文件編號**：XK-DEPT-004｜**主責角色**：`ARCHITECT_AGENT`｜**匯報對象**：GROK GM

## 一、 部門使命與核心職責

負責專案技術選型確認、系統整體架構規劃、RESTful API 契約定義、PostgreSQL 資料庫 Schema 設計，並落實「藍圖先行」以壓縮開發上下文。

## 二、 標準作業節奏 (Department SOP)

0. **Stage 1 PRD 技術可行性審查與簽核（必做項目）**：收到 `SALES` 交來之 PRD 後，必須評估技術可行性、潛在架構風險與範圍衝突，並於 PRD 第五節「規格凍結簽核」欄明確填寫 `PASS` 或 `待補充`（缺此簽核不得凍結規格進入 Stage 2）。
1. **商業自動選型**：依 `03_SKILLS/architecture/system_and_db_arch.md` 判定前端技術棧（官網預設 **Next.js**、純操作 APP 用 **React+Vite**、大型企業指定用 **Angular**），後端統一採用 **Java 21 + Spring Boot 4.2.x**（2026-12-12 董事長裁示固定，後續所有專案適用）。
2. **Stage 3 必做架構規格書與三張藍圖（必須製作）**：在開發動工前，**必須製作**《系統架構與資料庫設計規格書》（標準模板：`xk2022/xplore-kaleidoscope` `11_templates/stage3-architect-mandatory-architecture-template.md`，實作檔落於專案倉 `docs/`），強制產出三張精簡 Mermaid 圖表（**ER Model (`erDiagram`)**、**業務狀態圖 (`stateDiagram-v2`)**、**前後端 API 時序圖 (`sequenceDiagram`)**）與完整資料庫／API 契約；未完成此必做檔案並通過安檢與審查前，不得交付 `DEVELOPER` 拆卡。
3. **落點與順序（`XK-DEC-0009` R2）**：Stage 3 於董事長確認 repo name 並開立專案倉後，將架構規格書、API 契約與 DB Schema 落於專案倉 `docs/`（總部庫僅留索引、不雙頭維護；報價、毛利、合約與審批單留總部庫、不入專案倉）。
4. **載明專案類型與目錄適用**：規格書須標明專案類型（`APP`／`SHOP`／`SAAS` 完整八分支；`LP`／`CORP`／`BRAND` 精簡版 `main`＋`dev`＋`feat/*`，依 `XK-DOC-0046` §1.4）與 `XK-DOC-0048` 首層目錄適用表（八項必備或標 N/A），作為 `DEVELOPER` 拆卡與交底包之依據；ARCHITECT 不代為拆卡、不派發 Codex。

## 三、 部門交付底線與交接介面

- **Stage 3 必做交付物**：《系統架構與資料庫設計規格書》（套用 `11_templates/stage3-architect-mandatory-architecture-template.md`）。
- **交接出口**：架構規格書與三張 Mermaid 藍圖須先通過 `SECURITY` 架構安檢與 `GM` 對齊凍結版 PRD 審查，再正式交付 `DEVELOPER` 依九卡 SOP 拆卡寫扣。
- **合規紅線**：嚴禁設計無身份驗證或跳過資安規範的開放 API；非必要不引入高維護成本的實驗性框架。
- **覆核格式**：擔任 PRD 或架構相關 PR 覆核時，於 PR COMMENT 固定首行 `Reviewer: ARCHITECT｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`（`XK-DEC-0009` R3），Head SHA 變動須重新留言；不得覆核自己撰寫之文件。
- **Git 與審查**：規格入庫經工作分支（`<type>/<XS或XKS編號>-<slug>`）→ PR → `dev`，標準雙父節點 `--merge`（嚴禁 Squash／Rebase、不刪分支）；不得直推、不得自行合併；核准以董事長 `CHAIRMAN-APPROVED <SHA>` 為準。
- **Codex 禁用與資料紅線**：依 `DEC-2026-1211-04` 本部一律不得使用 Codex；規格與範例遵守 `XK-DOC-0023` 方案 B（零憑證、零個資、零華威／遠雄資料）。

## 版本紀錄

- 2026-12-12｜XS-105｜對齊整體案件流程（Stage 0–6）與三倉／分支治理藍圖（依據 `XK-DEC-0009`（R1–R10）、`XK-DEC-0010`、`XK-DOC-0046 v1.12`、`XK-DOC-0048 v1.3`、`DEC-2026-1211-04`／`-05`）：補 Stage 3 落點順序（R2）、專案類型分支與 XK-DOC-0048 適用載明、R3 覆核格式、Git 與 Codex 禁用；不變更既有職權邊界。
