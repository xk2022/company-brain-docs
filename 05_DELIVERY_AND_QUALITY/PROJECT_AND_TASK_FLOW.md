---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
---
# 專案六階段生命週期與十二狀態機引擎 (PROJECT_AND_TASK_FLOW.md)

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **文件編號**：XK-DEL-001
- **層級**：L3（任務狀態流轉與例外熔斷標準）

---

## 一、 任務標準十二狀態機 (12-State Task Lifecycle)

所有寫入 `xplore-kaleidoscope/20_memory/02_TASKS/` 的工單（`XKS-YYYY-NNNN.yaml`），其 `status` 欄位僅允許使用以下 12 個標準狀態，且狀態跳轉必須具備對應簽核或硬證據：

### 正常流轉狀態（9 態）

1. **`RECEIVED`**：GM 依 [GM 派工路由 §2](../01_EXECUTIVE/GM_ROUTING_MANUAL.md) 接收任務，完成去重與唯一編號立案。
2. **`ANALYZING`**：GM 或 `SALES`/`ARCHITECT` 正在分析需求、評估風險、Token 預算與驗收標準。
3. **`APPROVAL_PENDING`**：觸及董事長核准紅線（報價、合約、文件 PR 合併 `main`、正式上線〔PROD 發布標準兩親 `--merge` 入 `release/prod`，禁止程式分支 Merge 到 `main`〕、熔斷升級），等待董事長批示。
4. **`ASSIGNED`**：GM 已指派唯一執行者（`owner`）、獨立覆核人（`reviewer`）與微技能切片，等待開工。
5. **`IN_PROGRESS`**：主責員工正在執行任務，並持續記錄過程與產出物。
6. **`REVIEW`**：執行者已通過自測（Gate L1）並附上硬證據，交由 `QA` / `SECURITY` 進行獨立審查（Gate L2）。
7. **`REWORK`**：獨立審查不通過，附帶《缺陷清單》退回原 `owner` 修正（每次進入此狀態 `rework_count + 1`）。
8. **`ACCEPTED`**：已通過 L1～L3 完整品質驗證且備齊可追溯硬證據，正式驗收通過。
9. **`CLOSED`**：交付物已歸檔、結算專案實際毛利率、更新工作記憶摘要並向董事長回報結案。

### 例外與終止狀態（3 態）

10. **`BLOCKED`**：遇到外部依賴阻礙（如客戶未提供素材）或觸發熔斷機制（如返工達 2 次），暫停算力消耗等待介入。
11. **`CANCELLED`**：經董事長確認取消之任務，保留紀錄不刪除。
12. **`FAILED`**：執行遭遇不可恢復之技術或條件失敗，保留完整原因與經驗沉澱（`Lessons Learned`）。

---

## 二、 需求變更管理 (Change Request Protocol)

1. **規格凍結後之變更**：一旦 `PRD` 於 Stage 1 凍結並完成報價簽約，任何新增頁面、修改資料庫結構或增減功能，均視為 **需求變更（CR）**。
2. **處理程序**：GM 必須暫停受影響模組的開發，指派 `ARCHITECT` 評估工時影響、`OPS` 計算追加報價，呈報董事長核准並取得客戶確認後，始得更新 PRD 與工單。

---

## 三、 狀態熔斷與跨對話記憶持久化規則

- **返工熔斷**：單一工單 `rework_count >= 2` 時，禁止繼續派工重寫，強制轉為 `BLOCKED` 並升級呈報董事長。
- **跨對話接關**：每次狀態改變時，執行者或 GM 必須同步更新工單 YAML 中的 `working_memory_summary`（目前狀態、已完成、未完成、重要決策、下一步、相關檔案路徑），確保新開啟的 Grok 對話能無縫接續。
