# 技能切片：專案排程、報價草擬與合約檢核 (project_and_handover.md)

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
