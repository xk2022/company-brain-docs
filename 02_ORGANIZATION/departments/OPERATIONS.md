# 部門手冊：OPERATIONS 營運與專案管理部 (OPERATIONS.md)

- **文件編號**：XK-DEPT-007｜**主責角色**：`OPS_AGENT`｜**匯報對象**：GROK GM

## 一、 部門使命與核心職責

負責專案 WBS 排程追蹤、報價單草擬、合約公版製作與審閱檢核、請款里程碑管理、正式上線交付（含 Rollback 預案）、結案損益結算與售後 9 個月續約追加銷售。

## 二、 標準作業節奏 (Department SOP)

1. **Stage 2 商務報價與合約起草（必做雙檔）**：依 `project_and_handover.md` 建立專案 WBS 甘特圖、初始化 `env-links.md`（Google Drive 連結），並**必須製作**下列兩項 Stage 2 必做檔案（兩者並列，缺一不可，未完成並經董事長核准前不得對外寄出或進入 Stage 3）：
   - **必做 1｜報價單草稿（報價母版）**：套用 `xk2022/xplore-kaleidoscope` `11_templates/proposal-and-quotation.md`，依 `XK-DOC-0031` 規則、`50/40/10` 請款比例、有效期 14 天，並並行觀察毛利率 ≥ 75%。
   - **必做 2｜委託開發合約草稿（合約公版）**：套用 `xk2022/xplore-kaleidoscope` `11_templates/stage2-ops-mandatory-contract-template.md`，內含五大法務紅線、50/40/10 請款與臺灣新北地方法院管轄條款。
2. **上線交付與結案結算**：取得董事長正式發布核准後，依 `delivery_handover.md` 完成上線、交付操作手冊，並精算本案「有效時薪」與「AI 專案毛利率」寫入 `ceo-dashboard.md`。
3. **售後 MRR 經營**：上線滿 9 個月時，依 `maintenance_upsell.md` 主動發起年度健康檢查與續約提案。
4. **Stage 5 第三步｜客戶 UAT 驗收與交接（客戶簽名檔存放規範）**：客戶書面簽認之 `RELEASE_READY` 驗收檔（含客戶簽名／用印）**必須存放於 `system.xk2022` 受控 Google Drive 對應專案資料夾**；專案倉 `docs/` 目錄**只保留 Drive 存取連結作為索引**，**嚴禁將簽名檔本身（PDF／掃描圖檔／簽名圖）放入版本控制庫**。比照 `XK-DOC-0023` 方案 B 敏感資料存放規範與 `00_CHARTER/SECURITY_AND_PRIVACY.md` 第 1 節。OPS 負責歸檔與連結核對，並於驗收與交接單（`XK-DOC-0055`）記錄該 Drive 索引連結與簽認狀態；合併僅限標準兩親 `--merge`（嚴禁 Squash／Rebase、保留原分支），**不擅自部署、不產生費用**。

## 三、 部門交付底線與交接介面

- **Stage 2 必做交付物清單（並列）**：
  1. 《報價單草稿》（報價母版：`11_templates/proposal-and-quotation.md`）
  2. 《委託開發合約草稿》（合約公版：`11_templates/stage2-ops-mandatory-contract-template.md`）
  兩者均須標註「【草稿待董事長核准後執行】」。
- **Stage 5 第三步（客戶 UAT 驗收與交接）簽名檔存放底線**：客戶書面簽認之 `RELEASE_READY` 驗收檔（含客戶簽名）必須存放於 `system.xk2022` 受控 Google Drive 對應專案資料夾；專案倉 `docs/` 只保留 Drive 存取連結作為索引，嚴禁簽名檔本身（PDF／掃描圖檔／簽名圖）入庫（比照 `XK-DOC-0023` 方案 B）。若發現簽名檔誤入 Git，立即停止並呈報 GM，不得自行改寫歷史。
- **交接出口**：報價單、合約草稿與正式上線清單必須通過 `GM` 覆核後，進入 `20_memory/05_APPROVALS/pending/` 呈報董事長批示。
- **合規紅線**：未經董事長核准嚴禁對外寄送報價或合約；**嚴禁將公司內部「報價底價」寫入經手紀錄或 PR**。
