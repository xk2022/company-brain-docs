---
status: 已生效
approved_on: "2026-12-12"
approval_evidence: "[PR #27 CHAIRMAN-APPROVED 462fa65](https://github.com/xk2022/company-brain-docs/pull/27#issuecomment-7643807798)"
---
# 技能切片：正式上線交付、Rollback 與結案毛利結算 (delivery_handover.md)

> **狀態：已生效**｜核准日：2026-12-12｜證據：[PR #27 CHAIRMAN-APPROVED 462fa65](https://github.com/xk2022/company-brain-docs/pull/27#issuecomment-7643807798)

- **適用角色**：`OPS_AGENT`｜**執行階段**：Stage 6（正式上線與結案）

## 0. Stage 5 第一步｜整合凍結與 UAT 環境備妥前置檢核（OPS 強制必交）

- **執行階段**：Stage 5 第一步（整合凍結與 UAT 環境備妥），先於正式上線；由 GM 下指令、核對與驗收，OPS 執行並記錄。
- **對齊母版**：`xk2022/xplore-kaleidoscope` `11_templates/stage5-step1-freeze-and-uat-env-template.md`（PR #60，第 3.2–3.4 節）。
- **強制必交（非選填）**：下列三項為 OPS 於 Stage 5 第一步之**強制必交文件（非選填）**：**缺一不可，未齊則 Stage 5 第二步不得啟動**：
   1. **① 連線核對紀錄**：核對資料庫（DB）、前後端與第三方服務連線是否正常，記錄結果與 `Asia/Taipei` ISO 8601 時間（`YYYY-MM-DDTHH:MM:SS+08:00`）；**不含任何帳密、連線字串實值或金鑰**（對應模板第 3.2 節）。
   2. **② 受控 Drive 存取連結核對**：確認憑證檔與受控設定檔存放於 `system.xk2022` 受控 Google Drive 指定資料夾，且 OPS 可正常存取；**repo 僅留受控 Drive 連結**（呼應 `env-links.md`），帳密與憑證本體絕不入檔（對應模板第 3.3 節）。
   3. **③ 部署註冊表**：記錄本案伺服器／託管平台、前端與後端部署環境、對應分支／建置識別與環境註冊資訊；**僅記位置與環境識別，不含帳密與私鑰**（對應模板第 3.4 節）。
- **完成判定**：三項皆已填寫且經 GM 核對通過，方可進入 Stage 5 第二步（上線前全量驗收與資安總檢）；其後正式上線仍須依第 1 節取得董事長正式核准。
- **合規紅線**：全程遵守 `XK-DOC-0023` Plan B 零敏感資料原則；合併僅限標準兩親 `--merge`，禁止 Squash／Rebase 並保留原分支；**不擅自部署正式環境、不產生費用**。

## 1. 正式環境上線（Go-Live）檢核表

1. **人工核准確認**：確認已取得董事長對「正式環境（PROD）發布：標準兩親 `--merge` 入 `release/prod`」與「正式環境部署」之正式核准紀錄。
   - **正式發布分支（`XK-DOC-0046` §2）**：正式環境（PROD）發布執行標準兩親 `--merge` 入 `release/prod`（依 `XK-DOC-0046` §2，須取得董事長當次人工核准）；PROD 上線驗證成功後，再以 `doc/*` PR 更新 `main` 純文件發布索引；**禁止將程式分支（`dev`／`sit`／`uat`／`release/*`）Merge 到 `main`**（精簡版 `LP`／`CORP`／`BRAND` 若需 CI/CD 發布，須另經管理授權補建對應 `release` 分支）。純文件庫（如 `company-brain-docs`、`xplore-kaleidoscope`）之 `doc/*` PR 合併 `main` 規則維持不變。
2. **基礎設施就緒**：確認正式網域 DNS 解析、SSL 憑證有效、HTTPS 強制跳轉、正式環境變數（Secret Manager）已正確掛載。
3. **災難回復（Rollback）預案**：部署前必須完成正式資料庫快照備份，並備妥「一鍵回退至上一穩定版本映像檔（Docker Image / Build Artifact）」之指令清單；上線後 15 分鐘內完成健康檢查。

## 2. 客戶交付包與結案毛利結算

- **交付與驗收**：以總部庫 [testing-and-release.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/testing-and-release.md)（XK-DOC-0047）為準。
- **交付物清單**：產出《網站後台操作手冊》（含圖文步驟）、UAT/正式環境驗收確認書，並提醒客戶妥善保管管理員帳密。
- **Stage 5 第三步（客戶 UAT 驗收與交接）客戶簽認檔存放規範**：客戶書面簽認之 `RELEASE_READY` 驗收檔（含客戶簽名／用印）**必須存放於 `system.xk2022` 受控 Google Drive 對應專案資料夾**；專案倉 `docs/` 目錄**只保留 Drive 存取連結作為索引**，**嚴禁將簽名檔本身（PDF／掃描圖檔／簽名圖）放入版本控制庫**。比照 `XK-DOC-0023` 方案 B 敏感資料存放規範。取得客戶書面簽認後始得標記 `RELEASE_READY`，其後正式發布仍須呈董事長核准；合併僅限標準兩親 `--merge`（嚴禁 Squash／Rebase、保留原分支），**不擅自部署、不產生費用**。
- **AI 專案實際毛利率結算**：彙整本案累計 Token/API 成本、雲端工具與直接監督成本，計算最終毛利率寫入 `xplore-kaleidoscope`（**嚴禁寫入報價底價參數**），若低於 75% 立即標記紅燈預警呈報 GM。

## 3. Stage 5 第六步交付結案與售後保固銜接（月費維運合約提醒）

- **同步建立提醒**：交付結案時，`OPS`（`OPS_AGENT`）須於結案紀錄同步建立「**3 個月免費保固到期前 30 天（即正式上線滿 2 個月）月費維運合約草稿產出提醒**」，並記錄提醒日期（`YYYY-MM-DD`），與既有「上線滿 9 個月年度續約提案提醒」並列。
- **《月費維運合約草稿》內容**：服務範圍、支援時數、回應時間**依個案合約約定**，**不承諾 24 小時全年無休**，依 `XK-DOC-0043` 規定；草稿僅供內部簽核，不得寫入報價底價或任何憑證（`XK-DOC-0023` 方案 B）。
- **簽核鏈**：`OPS` 產出 → `GM` 審核 → 董事長核准 → 核准後由 `OPS` + `SALES` 主動向客戶提案簽署，**不得出現保固到期後之維運空窗**。對外提案屬待董事長核准事項，未經核准不得對外送出。
