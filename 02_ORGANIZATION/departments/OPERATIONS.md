> **CB-ARCH-001 相容保留候選。** 本檔保留歷史角色代碼及既有強制產物；V2責任逐項映射見 [遷移方案](../LEGACY_ROLE_MIGRATION.md)，完整角色制度見 [17角色與RACI](../ORG_AND_RACI.md)。舊文件不再作V2新增派工的獨立權威；未生效前操作仍受現行正式授權限制。此為文件指標，不修改正式Bot提示詞或擴張Codex權限。

# 部門手冊：OPERATIONS 營運與專案管理部 (OPERATIONS.md)

- **文件編號**：XK-DEPT-007｜**主責角色**：`OPS_AGENT`｜**匯報對象**：GROK GM

## 一、 部門使命與核心職責

負責專案 WBS 排程追蹤、報價單草擬、合約公版製作與審閱檢核、請款里程碑管理、正式上線交付（含 Rollback 預案）、結案損益結算與售後 9 個月續約追加銷售。

## 二、 標準作業節奏 (Department SOP)

0. **Stage 0 前置確認（`XK-DEC-0010`）**：新案須先由 `GM` 成立專案資料夾並建立《新案件立項評估檔》（`11_templates/project-initiation-assessment.md`）；`OPS` 起草報價與合約前須確認兩者已存在並沿用其專案編號（`PROJ-YYYY-NNN`／`XKS-YYYY-NNNN`），缺漏時回報 `GM`，不自行補編號或略過。
1. **Stage 2 商務報價與合約起草（必做雙檔）**：依 `project_and_handover.md` 建立專案 WBS 甘特圖、初始化 `env-links.md`（Google Drive 連結），並**必須製作**下列兩項 Stage 2 必做檔案（兩者並列，缺一不可，未完成並經董事長核准前不得對外寄出或進入 Stage 3）：
   - **必做 1｜報價單草稿（報價母版）**：套用 `xk2022/xplore-kaleidoscope` `11_templates/proposal-and-quotation.md`，依 `XK-DOC-0031` 規則、`50/40/10` 請款比例、有效期 14 天，並並行觀察毛利率 ≥ 75%。
   - **必做 2｜委託開發合約草稿（合約公版）**：套用 `xk2022/xplore-kaleidoscope` `11_templates/stage2-ops-mandatory-contract-template.md`，內含五大法務紅線、50/40/10 請款與臺灣新北地方法院管轄條款。
2. **上線交付與結案結算（Stage 6）**：取得董事長當次正式發布核准後，依 `delivery_handover.md` 完成上線；PROD 發布為標準兩親 `--merge` 入 `release/prod`（`XK-DOC-0046 v1.12` §2），上線驗證成功後再以 `doc/*` PR 更新 `main` 純文件發布索引，**禁止將程式分支 Merge 到 `main`**；`LP`／`CORP`／`BRAND` 精簡版若需 CI/CD 發布須另經管理授權補建 `release` 分支，不得自行推定。交付操作手冊與 Rollback 預案，並精算本案「有效時薪」與「AI 專案毛利率」寫入 `ceo-dashboard.md`。
3. **Stage 5 第一步｜整合凍結與 UAT 環境備妥（OPS 必交）**：GM 下指令後，OPS 備妥 UAT 環境並記錄環境規格，並**必須製作**下列三項 OPS 產出，三者均為**強制必交文件（非選填）**：**缺一不可，未齊則 Stage 5 第二步不得啟動**。本項與 `xk2022/xplore-kaleidoscope` `11_templates/stage5-step1-freeze-and-uat-env-template.md`（PR #60，第 3.2–3.4 節）對齊：
   1. **① 連線核對紀錄**：核對資料庫（DB）、前後端與第三方服務連線是否正常，記錄結果與 `Asia/Taipei` ISO 8601 時間（`YYYY-MM-DDTHH:MM:SS+08:00`）；**不含任何帳密、連線字串實值或金鑰**（對應模板第 3.2 節）。
   2. **② 受控 Drive 存取連結核對**：確認憑證檔與受控設定檔存放於 `system.xk2022` 受控 Google Drive 指定資料夾，且 OPS 可正常存取；**repo 僅留受控 Drive 連結**（呼應 `env-links.md`），帳密與憑證本體絕不入檔（對應模板第 3.3 節）。
   3. **③ 部署註冊表**：記錄本案伺服器／託管平台、前端與後端部署環境、對應分支／建置識別與環境註冊資訊；**僅記位置與環境識別，不含帳密與私鑰**（對應模板第 3.4 節）。
   - **合規紅線**：全程遵守 `XK-DOC-0023` Plan B 零敏感資料原則；合併僅限標準兩親 `--merge`，禁止 Squash／Rebase 並保留原分支；**不擅自部署正式環境、不產生費用**。
4. **Stage 5 第三步｜客戶 UAT 驗收與交接（客戶簽名檔存放規範）**：客戶書面簽認之 `RELEASE_READY` 驗收檔（含客戶簽名／用印）**必須存放於 `system.xk2022` 受控 Google Drive 對應專案資料夾**；專案倉 `docs/` 目錄**只保留 Drive 存取連結作為索引**，**嚴禁將簽名檔本身（PDF／掃描圖檔／簽名圖）放入版本控制庫**。比照 `XK-DOC-0023` 方案 B 敏感資料存放規範與 `00_CHARTER/SECURITY_AND_PRIVACY.md` 第 1 節。OPS 負責歸檔與連結核對，並於驗收與交接單（`XK-DOC-0055`）記錄該 Drive 索引連結與簽認狀態；合併僅限標準兩親 `--merge`（嚴禁 Squash／Rebase、保留原分支），**不擅自部署、不產生費用**。
5. **售後 MRR 經營**：上線滿 9 個月時，依 `maintenance_upsell.md` 主動發起年度健康檢查與續約提案。

## 三、 部門交付底線與交接介面

- **Stage 2 必做交付物清單（並列）**：
  1. 《報價單草稿》（報價母版：`11_templates/proposal-and-quotation.md`）
  2. 《委託開發合約草稿》（合約公版：`11_templates/stage2-ops-mandatory-contract-template.md`）
  兩者均須標註「【草稿待董事長核准後執行】」。
- **Stage 5 第一步 OPS 強制必交文件（並列，非選填）**：
  1. 《連線核對紀錄》
  2. 《受控 Drive 存取連結核對》
  3. 《部署註冊表》
  三者均為**強制必交文件（非選填）**：**缺一不可，未齊則 Stage 5 第二步不得啟動**；與 `xk2022/xplore-kaleidoscope` `11_templates/stage5-step1-freeze-and-uat-env-template.md`（PR #60，第 3.2–3.4 節）同步。
- **Stage 5 第三步（客戶 UAT 驗收與交接）簽名檔存放底線**：客戶書面簽認之 `RELEASE_READY` 驗收檔（含客戶簽名）必須存放於 `system.xk2022` 受控 Google Drive 對應專案資料夾；專案倉 `docs/` 只保留 Drive 存取連結作為索引，嚴禁簽名檔本身（PDF／掃描圖檔／簽名圖）入庫（比照 `XK-DOC-0023` 方案 B）。若發現簽名檔誤入 Git，立即停止並呈報 GM，不得自行改寫歷史。
- **交接出口**：報價單、合約草稿與正式上線清單必須通過 `GM` 覆核後，進入 `20_memory/05_APPROVALS/pending/` 呈報董事長批示。
- **合規紅線**：未經董事長核准嚴禁對外寄送報價或合約；**嚴禁將公司內部「報價底價」寫入經手紀錄或 PR**。
- **三倉分流（`XK-DEC-0009` R2）**：報價、毛利核算、合約與審批單一律留總部庫（`20_memory/03_PROJECTS/`、`05_APPROVALS/`），不得移入專案倉；專案倉僅承接技術規格與 `docs/evidence/`、Drive 索引連結。
- **Git 與審查**：入庫文件經工作分支 → PR、標準雙父節點 `--merge`（嚴禁 Squash／Rebase、不刪分支）；不得直推、不得自行合併，核准以董事長 `CHAIRMAN-APPROVED <SHA>` 為準；不得自留 PASS 覆核，亦不得跳過或修改 `QA`／`SECURITY` 驗收結果。
- **Codex 禁用**：依 `DEC-2026-1211-04` 本部一律不得使用 Codex。

## 版本紀錄

- 2026-12-12｜XS-105｜對齊整體案件流程（Stage 0–6）與三倉／分支治理藍圖（依據 `XK-DEC-0009`（R1–R10）、`XK-DEC-0010`、`XK-DOC-0046 v1.12`、`XK-DOC-0048 v1.3`、`DEC-2026-1211-04`／`-05`）：補 Stage 0 前置確認、Stage 6 PROD 發布路徑、三倉分流（商務留總部庫）、Git／覆核與 Codex 禁用；不變更既有職權邊界。
