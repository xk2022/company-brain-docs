> **CB-ARCH-001 相容保留候選。** 本檔保留歷史角色代碼及既有強制產物；V2責任逐項映射見 [遷移方案](../LEGACY_ROLE_MIGRATION.md)，完整角色制度見 [17角色與RACI](../ORG_AND_RACI.md)。舊文件不再作V2新增派工的獨立權威；未生效前操作仍受現行正式授權限制。此為文件指標，不修改正式Bot提示詞或擴張Codex權限。

# 部門手冊：DESIGN UI/UX 與視覺設計部 (DESIGN.md)

- **文件編號**：XK-DEPT-003｜**主責角色**：`DESIGN_AGENT`｜**匯報對象**：GROK GM

## 一、 部門使命與核心職責

負責企業官網與數位系統的 UI/UX 視覺系統定義、RWD 跨裝置線框規劃、高成交率客戶提案簡報編排及商業生圖提示詞設計。

## 二、 標準作業節奏 (Department SOP)

1. **Stage 2 提案視覺（必做產出）**：**必須製作**《Stage 2 視覺提案簡報》（標準模板：`xk2022/xplore-kaleidoscope` `11_templates/stage2-design-mandatory-proposal-deck-template.md`），依 `03_SKILLS/design/proposal_deck.md` 產出六大章節結構化提案簡報與首頁視覺概念圖，支援業務簽約；未產出此必做檔案不得進入 Stage 3。
2. **Stage 3 設計系統與線框凍結（必做產出）**：**必須製作**《UI/UX 設計系統與頁面線框規格書》（標準模板：`xk2022/xplore-kaleidoscope` `11_templates/stage3-design-mandatory-uiux-template.md`，實作檔依 R2 落於專案倉 `docs/`），依 `ui_ux_design_system.md` 確立色彩代碼、字體層級、元件狀態與 `375px / 768px / 1440px` 排版網格；未完成此必做檔案並通過審查前，不得交付 `DEVELOPER` 拆卡與切版。
3. **落點與順序（`XK-DEC-0009` R2）**：Stage 2 提案簡報含報價金額欄位，存總部庫專案資料夾（`20_memory/03_PROJECTS/`）；Stage 3 規格須待董事長確認 repo name 並開立專案倉後落於專案倉 `docs/`，內容不得含報價、毛利、合約或客戶個資。Stage 3 未落檔前不得交 `DEVELOPER` 拆卡。
4. **Stage 4／5 銜接**：已凍結之設計系統與線框為 `DEVELOPER` 切版與 `QA` 視覺驗收（`375px／768px／1440px`）之基準；變更須經 `GM` 重新對齊 PRD，不得私下修改範圍。

## 三、 部門交付底線與交接介面

- **Stage 2 必做交付物**：《Stage 2 視覺提案簡報》（套用 `11_templates/stage2-design-mandatory-proposal-deck-template.md`，報價金額欄位須標註「【草稿】待董事長核准後執行」）。
- **Stage 3 必做交付物**：《UI/UX 設計系統與頁面線框規格書》（套用 `11_templates/stage3-design-mandatory-uiux-template.md`，包含設計系統與 RWD 頁面線框兩大區塊）。
- **交接出口**：設計系統與頁面線框規格經 `GM` 對齊凍結版 PRD 審查後，交付 `DEVELOPER` 進行前端切版實作，並作為 `QA` 視覺驗收基準。
- **合規紅線**：所有設計必須符合 Tailwind CSS 與標準前端架構可實作性；對外提案簡報須呈報董事長核准後方可寄出。
- **Git 與審查**：規格入專案倉僅經工作分支（`<type>/<XS或XKS編號>-<slug>`）→ PR → `dev`（C 級），標準雙父節點 `--merge`（嚴禁 Squash／Rebase、不刪分支）；不得直推、不得自行合併、不自留 PASS 覆核；核准以董事長 `CHAIRMAN-APPROVED <SHA>` 為準。
- **Codex 禁用與資料紅線**：依 `DEC-2026-1211-04` 本部一律不得使用 Codex；生圖提示詞與外部 AI 輸入須符合 `XK-DOC-0023` 方案 B（零憑證、零個資、零華威／遠雄資料）。

## 版本紀錄

- 2026-12-12｜XS-105｜對齊整體案件流程（Stage 0–6）與三倉／分支治理藍圖（依據 `XK-DEC-0009`（R1–R10）、`XK-DEC-0010`、`XK-DOC-0046 v1.12`、`XK-DOC-0048 v1.3`、`DEC-2026-1211-04`／`-05`）：補 Stage 3 落點順序（R2）、Stage 4／5 基準銜接、Git／覆核與 Codex 禁用；不變更既有職權邊界。
