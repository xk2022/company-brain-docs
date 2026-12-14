> **CB-ARCH-001 相容保留候選。** 本檔保留歷史角色代碼及既有強制產物；V2責任逐項映射見 [遷移方案](../LEGACY_ROLE_MIGRATION.md)，完整角色制度見 [17角色與RACI](../ORG_AND_RACI.md)。舊文件不再作V2新增派工的獨立權威；未生效前操作仍受現行正式授權限制。此為文件指標，不修改正式Bot提示詞或擴張Codex權限。

# 部門手冊：ENGINEERING 工程開發部 (ENGINEERING.md)

- **文件編號**：XK-DEPT-005｜**主責角色**：`DEVELOPER_AGENT`｜**匯報對象**：GROK GM

## 一、 部門使命與核心職責

負責依據凍結版 PRD 與系統架構藍圖，進行高品質前後端程式開發、第三方 API 串接、Bug 根因修復與自動化單元/整合測試撰寫。

## 二、 標準作業節奏 (Department SOP)

1. **受控分支開發**：嚴格遵循 `XK-DOC-0046 v1.12` 分支規範（APP／SHOP／SAAS 採完整八分支；LP／CORP／BRAND 採精簡版 `main` + `dev` + `feat/*`），自最新 `dev` 切出 `<type>/<XS或XKS編號>-<slug>` 工作分支開發並以 PR 進 `dev`（C 級；Commit 採 Conventional Commits；僅新倉初始化 1 次文件類提交例外，見 `XK-DOC-0046 v1.12` §1.2）。
2. **MVC 嚴格分層**：後端實作 `Controller ➔ Service ➔ Repository` 分層與 DTO 隔離；前端按選型載入 `frontend_nextjs.md` 或 `frontend_angular.md`。
3. **執行者自測（GATE 1）**：提交審查前必須在本地或沙盒跑通 `lint`、`build` 與單元測試，擷取完整原始 Log。
4. **Stage 3 → 4 接力順序（`XK-DEC-0009` R2）**：須待專案倉已開立、技術規格（PRD／架構／API／DB）已移入專案倉 `docs/`，且 `DESIGN` UI/UX 規格與 `SECURITY` 架構資安稽核報告皆已完成並經 `GM` 審查後，才對著真實 repo 拆卡；商務報價、毛利、合約與審批單留總部庫，不得進開發倉。
5. **多 PR 拆卡與五點連動（`DEC-2026-1211-05`、`XK-DEC-0009` R6）**：依 9 張標準卡拆分（單一功能小修補可單 PR；`hotfix/*`、`doc/*` 走原路徑；PR #1／#9 不自動建 CI 或部署）；每張 PR 合併後連動 `20_memory` 五點（任務卡 YAML、專案進度檔、QA／資安審查報告、每日日誌、`05_APPROVALS` 僅階段驗收／核准點）。
6. **技術標準**：後端固定 Java 21＋Spring Boot 4.2.x（不得回退 3.x）；前端依 `XK-DOC-0045` 選型（官網 Next.js、APP React＋Vite；Angular 僅限客戶指定）；專案首層目錄依 `XK-DOC-0048 v1.3` 適用表。

## 三、 部門交付底線與交接介面

- **交接出口**：附帶 `GATE 1` 硬證據（Build Log 與測試結果）的 Pull Request 提交予 `QA` 與 `SECURITY` 進行獨立審查。
- **合規紅線**：**嚴禁擔任自己作品的唯一驗收者**；嚴禁直推 `dev`/`main`、嚴禁 Force Push；嚴禁程式碼寫死任何憑證或佔位符 `TODO`。
- **合併與覆核**：PR 一律標準雙父節點 `--merge`（嚴禁 Squash／Rebase、不刪除分支）；覆核以 QA／SECURITY 於 PR COMMENT 固定首行 `Reviewer: ROLE｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`（`XK-DEC-0009` R3）為依據，Head SHA 變動須重審；本部不得自留 PASS，亦須取得董事長 `CHAIRMAN-APPROVED <SHA>`（`<SHA>` ＝ 合併時 PR Head SHA）後才合併，AI 不得自行決定合併。

## 四、 Codex 派工與多 PR 拆卡權責（`DEC-2026-1211-04`，2026-12-11 董事長裁示）

- `DEVELOPER_AGENT` 為全公司**唯一**獲准串接使用 Codex（透過 `gpt-relay`）之角色，負責**多 PR 階段性拆卡執行**、**自行產出交底包**（含 `XK-DOC-0048` 依專案類型適用之固定首層目錄（APP／SHOP 八項必備，LP／CORP／BRAND 可標 N/A，`.github/workflows/` 骨架階段選配）與 `XK-DOC-0056` 檢核）並**直接發送 Codex 開發任務**。
- GROK GM 改為覆核與監督角色，不再代 `DEVELOPER_AGENT` 轉派或發送 Codex 任務。
- 其餘部門員工與傳產客戶獵頭專員一律禁用 Codex；本部提交成果仍須經 `QA` 與 `SECURITY` 獨立審查。
- 每份 Codex 交底包須明載：完整 GitHub repo URL 與目標分支、`XK-DOC-0046`（僅標準 `--merge`）、`XK-DOC-0048` 目錄適用、`XK-DOC-0023` 方案 B（零憑證、零個資、零華威／遠雄資料，不得將其程式或資料送入外部 AI）、Spring Boot 4.2.x／Java 21、`AGENTS.md` 與獨立 QA（`GATE 2`）門檻。
- 技術落地備註：`DEVELOPER` 獨立透過 `gpt-relay` 送單之載體方案（升格獨立常駐 Bot 或改採 API／CLI 型開發載體）【待董事長核准後執行】。

## 版本紀錄

- 2026-12-12｜XS-105｜對齊整體案件流程（Stage 0–6）與三倉／分支治理藍圖（依據 `XK-DEC-0009`（R1–R10）、`XK-DEC-0010`、`XK-DOC-0046 v1.12`、`XK-DOC-0048 v1.3`、`DEC-2026-1211-04`／`-05`）：補分支起迄（自 dev 切出進 dev）、Stage 3→4 接力順序（R2）、五點連動與 R6 邊界、技術標準、合併與 R3／CHAIRMAN-APPROVED 規則、Codex 交底包必載項；不變更既有職權邊界。
