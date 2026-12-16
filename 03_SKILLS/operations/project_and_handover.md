---
status: 已生效
approved_on: "2026-12-12"
approval_evidence: "[PR #23 CHAIRMAN-APPROVED 120800a](https://github.com/xk2022/company-brain-docs/pull/23#issuecomment-7643794712)"
---
# 技能切片：專案排程、報價草擬與合約檢核 (project_and_handover.md)

> **狀態：已生效**｜核准日：2026-12-12｜證據：[PR #23 CHAIRMAN-APPROVED 120800a](https://github.com/xk2022/company-brain-docs/pull/23#issuecomment-7643794712)

- **適用角色**：`OPS_AGENT`｜**依據規範**：`XK-DOC-0031`、`XK-DOC-0023` 方案 B、`XK-BIZ-003`
- **Stage 2 必做檔案清單（並列，必須製作）**：
  1. 報價母版：`xk2022/xplore-kaleidoscope` `11_templates/proposal-and-quotation.md`
  2. 合約公版：`xk2022/xplore-kaleidoscope` `11_templates/stage2-ops-mandatory-contract-template.md`

## 1. 專案啟動與 WBS 排程規劃

- 專案確立後，產出精簡 **Mermaid 甘特圖（`gantt`）** 與 WBS 工作分解表，明確標註六階段里程碑與客戶素材提供截止日。
- 建立專案記憶夾 `xplore-kaleidoscope/20_memory/03_PROJECTS/PROJ-YYYY-NNN-{slug}/` 並初始化 `env-links.md`（僅放 Google Drive 憑證連結，嚴禁明文帳密）。

## 2. Stage 2 必做雙檔（報價母版＋合約公版）與檢核紅線

1. **Stage 2 必做雙檔並列**：凡案件進入 Stage 2，`OPS_AGENT` **必須製作**兩份並列之獨立檔案——（1）套用報價母版 `11_templates/proposal-and-quotation.md` 之《報價單草稿》，與（2）套用合約公版 `11_templates/stage2-ops-mandatory-contract-template.md` 之《委託開發合約草稿》；未完成並經董事長核准前，不得對外寄出或逕行簽約。
2. **報價與請款基準**：依 `XK-DOC-0031` 既有規則計算報價，標準請款比例採 **「50% 專案啟動訂金 / 40% 階段性交付款 / 10% 最終驗收款」**、有效期 **14 天**，並並行觀察 **毛利率 ≥ 75%**（不觸發硬熔斷）。
3. **草稿標註與底價保密**：所有報價單與合約草稿必須於頂部標註 **「【草稿待董事長核准後執行】」**；**嚴禁將公司內部「報價底價」寫入經手紀錄或 PR**，對外寄出前須移除內部檢核欄。
4. **合約必查條款**：PRD 規格凍結範圍、客戶延遲提供素材順延條款、尾款付清始移轉智財權（保留乙方共用骨架 IP）、私有庫存放客戶/專案名稱授權（`XK-DOC-0023` 方案 B）、賠償責任上限與 **臺灣新北地方法院** 管轄條款。

## 3. Stage 5 第一步｜整合凍結與 UAT 環境備妥：OPS 強制必交文件

- **執行階段**：Stage 5 第一步（整合凍結與 UAT 環境備妥）；由 GM 下指令、核對與驗收，OPS 執行並記錄。
- **對齊母版**：`xk2022/xplore-kaleidoscope` `11_templates/stage5-step1-freeze-and-uat-env-template.md`（PR #60，第 3.2–3.4 節）。
- **強制必交（非選填）**：下列三項為 OPS 於 Stage 5 第一步之**強制必交文件（非選填）**：**缺一不可，未齊則 Stage 5 第二步不得啟動**：
   1. **① 連線核對紀錄**：核對資料庫（DB）、前後端與第三方服務連線是否正常，記錄結果與 `Asia/Taipei` ISO 8601 時間（`YYYY-MM-DDTHH:MM:SS+08:00`）；**不含任何帳密、連線字串實值或金鑰**（對應模板第 3.2 節）。
   2. **② 受控 Drive 存取連結核對**：確認憑證檔與受控設定檔存放於 `system.xk2022` 受控 Google Drive 指定資料夾，且 OPS 可正常存取；**repo 僅留受控 Drive 連結**（呼應 `env-links.md`），帳密與憑證本體絕不入檔（對應模板第 3.3 節）。
   3. **③ 部署註冊表**：記錄本案伺服器／託管平台、前端與後端部署環境、對應分支／建置識別與環境註冊資訊；**僅記位置與環境識別，不含帳密與私鑰**（對應模板第 3.4 節）。
- **完成判定**：三項皆已填寫且經 GM 核對通過，方可進入 Stage 5 第二步（上線前全量驗收與資安總檢）。
- **合規紅線**：全程遵守 `XK-DOC-0023` Plan B 零敏感資料原則；合併僅限標準兩親 `--merge`，禁止 Squash／Rebase 並保留原分支；**不擅自部署正式環境、不產生費用**。
