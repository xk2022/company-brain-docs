# 技能切片：正式上線交付、Rollback 與結案毛利結算 (delivery_handover.md)

- **適用角色**：`OPS_AGENT`｜**執行階段**：Stage 6（正式上線與結案）

## 1. 正式環境上線（Go-Live）檢核表

1. **人工核准確認**：確認已取得董事長對「正式環境（PROD）發布：標準兩親 `--merge` 入 `release/prod`」與「正式環境部署」之正式核准紀錄。
   - **正式發布分支（`XK-DOC-0046` §2）**：正式環境（PROD）發布執行標準兩親 `--merge` 入 `release/prod`（依 `XK-DOC-0046` §2，須取得董事長當次人工核准）；PROD 上線驗證成功後，再以 `doc/*` PR 更新 `main` 純文件發布索引；**禁止將程式分支（`dev`／`sit`／`uat`／`release/*`）Merge 到 `main`**（精簡版 `LP`／`CORP`／`BRAND` 若需 CI/CD 發布，須另經管理授權補建對應 `release` 分支）。純文件庫（如 `company-brain-docs`、`xplore-kaleidoscope`）之 `doc/*` PR 合併 `main` 規則維持不變。
2. **基礎設施就緒**：確認正式網域 DNS 解析、SSL 憑證有效、HTTPS 強制跳轉、正式環境變數（Secret Manager）已正確掛載。
3. **災難回復（Rollback）預案**：部署前必須完成正式資料庫快照備份，並備妥「一鍵回退至上一穩定版本映像檔（Docker Image / Build Artifact）」之指令清單；上線後 15 分鐘內完成健康檢查。

## 2. 客戶交付包與結案毛利結算

- **交付物清單**：產出《網站後台操作手冊》（含圖文步驟）、UAT/正式環境驗收確認書，並提醒客戶妥善保管管理員帳密。
- **AI 專案實際毛利率結算**：彙整本案累計 Token/API 成本、雲端工具與直接監督成本，計算最終毛利率寫入 `xplore-kaleidoscope`（**嚴禁寫入報價底價參數**），若低於 75% 立即標記紅燈預警呈報 GM。
