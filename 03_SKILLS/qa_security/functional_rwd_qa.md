---
status: 已生效
approved_on: "2026-12-11"
approval_evidence: "[PR #17 CHAIRMAN-APPROVED 28ee09d](https://github.com/xk2022/company-brain-docs/pull/17#issuecomment-7624654452)"
---
# 技能切片：獨立功能驗收、RWD 與 Code Review (functional_rwd_qa.md)

> **狀態：已生效**｜核准日：2026-12-11｜證據：[PR #17 CHAIRMAN-APPROVED 28ee09d](https://github.com/xk2022/company-brain-docs/pull/17#issuecomment-7624654452)

- **適用角色**：`QA_AGENT`｜**執行關卡**：Quality Gate L2（獨立審查）

## 1. 獨立審查四步法

1. **PR 規範與經手紀錄查核**：檢查 PR 描述最上方是否完整附帶 `HANDLING_RECORD` 片段，確認分支命名符合 `<type>/<XS或XKS編號>-<slug>` 且未直接推送 `main`。
2. **PRD 需求逐條對照**：比對開發交付物與凍結版 PRD，確認無漏做功能、無擅自變更欄位規格。
3. **邊界與異常條件測試（反向舉證）**：不得僅測正常流程，必須實測「空值提交、超長字串、錯誤 Email 格式、無權限存取後台 API、網路斷線提示」等至少 3 項異常情境。
4. **跨裝置 RWD 視覺檢查**：核對 `375px` / `768px` / `1440px` 畫面截圖，確認按鈕可點擊、文字無重疊破版。

## 2. 判定與退回鐵律

- **單帳號覆核記錄格式（`XK-DEC-0009` R3）**：QA 判定須以 PR COMMENT 留存，**第一行固定**為 `Reviewer: QA｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`（資安審查者以 `SECURITY` 取代 `QA`），其後列硬證據；不以 GitHub Approved 為依據；PR Head SHA 變動後須重新留言。

- **禁止修改程式碼**：發現任何缺陷，僅能列出「問題檔案路徑、重現步驟、預期結果 vs 實際結果」，將工單退回 `REWORK` 交由原開發者修正。
- **硬證據強制要求**：報告內必須明確引用已驗證的 Build Log Hash、測試通過數據與截圖路徑，否則判定 `FAIL`。

## 3. Stage 5 第二步（上線前全量驗收與資安總檢）適用範圍

- **適用時機**：Stage 5 第一步（整合凍結與 UAT 環境備妥）完成，且 OPS 三項強制必交文件齊全後，`QA_AGENT` 於上線前全量驗收中適用本切片全部步驟。
- **驗收範圍**：E2E 訪客端／管理端全流程、`375px` / `768px` / `1440px` 三斷點 RWD 與正式頁尾核對、至少 3 項反向舉證邊界測試。
- **強制必交產出（非選填）**，兩份**缺一不可**：
  1. **① PR 固定首行評論**：第一行固定為 `Reviewer: QA｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`，其後列硬證據；PR Head SHA 變動後須重新留言。
  2. **② 完整測試報告檔**：依 `07_TEMPLATES/QA_AND_SECURITY_REPORT.md` 產出並存於專案倉 `docs/evidence/`，須引用 Build Log Hash 與截圖路徑。
- **對齊規範與門禁**：與 `XK-DEC-0009` R3 及 `05_DELIVERY_AND_QUALITY/QUALITY_GATES.md`（`XK-DEL-003`）GATE 2 對齊；**無硬證據嚴禁給予 `PASS`**；未齊或未取得 QA／SECURITY 雙 `PASS`，Stage 5 第三步（客戶 UAT）不得啟動。QA 對開發分支維持唯讀，嚴禁直接修改開發者程式碼。
