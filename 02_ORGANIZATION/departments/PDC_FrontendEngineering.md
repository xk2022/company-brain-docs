---
id: PDC-DEPT-05
kind: document
title: PDC 虛擬部門角色卡：前端工程（Frontend Engineering）
status: 已生效
approved_on: "2026-12-18"
approval_evidence: "董事長 2026-12-18 17:22（UTC+8）裁示「將CB今日產出的所有角色卡，改為核准狀態發布」"
version: "1.0"
owner: PDC 產品與交付中心（XKSYSTEM-PDC-001）
last_updated: 2026-12-18
---
# PDC 虛擬部門角色卡：前端工程（Frontend Engineering）

- **文件編號**：`PDC-DEPT-05`
- **所屬中心**：PDC 產品與交付中心（`XKSYSTEM-PDC-001`）
- **指揮鏈**：董事長 ➔ 總經理（GM）派工中樞 ➔ 各職能部門；XK Nexus 為董事長／總經理之下的 AI 中央調度中樞，不繞過 GM 派工
- **七部門對照**：本虛擬部門對應 [ORG_AND_RACI.md](../ORG_AND_RACI.md) 之工程開發部
- **SSOT 目標路徑**：`xk2022/company-brain-docs/02_ORGANIZATION/departments/PDC_FrontendEngineering.md`
- **技術棧對齊**：前端依 `XK-DOC-0045` 分流：React + TypeScript + Vite（管理後台優先）／Next.js App Router（需 SEO 之前台／官網）（`strict: true`、禁用 `any`）+ Tailwind CSS
- **治理與發布狀態**：已生效｜核准日：2026-12-18｜證據：董事長 2026-12-18 17:22（UTC+8）裁示「將CB今日產出的所有角色卡，改為核准狀態發布」（原批次紀錄：本批次以 `doc/pdc-10-departments-ssot` 開立 PR #44；經獨立覆核與董事長 `CHAIRMAN-APPROVED <SHA>` 後，由總經理（GM）以標準 `--merge` 合併入 `main`）

## 1. 部門定位與核心職責
前端工程負責將 UI/UX 設計稿與 API 契約轉化為型別安全、響應式、可維護且符合 SEO／效能基準的使用者介面，並與後端完成契約對齊與聯調：

- **介面與互動實作**：依設計系統與 Tailwind CSS 完成頁面、表單驗證、列表篩選、分頁與狀態流轉。
- **渲染策略落地**：依 `XK-DOC-0045`，管理後台及需登入、角色權限控管之互動系統優先採 React + TypeScript + Vite，維持高互動與低維運成本；需 SEO 之前台／官網以 Next.js App Router 實作 metadata、結構化資料與快取策略；兩者並存時必須分離選型。
- **API 契約與狀態管理**：統一封裝 HTTP client、Token／Session 刷新、錯誤碼映射與快取失效規則，避免元件內直接拼裝原始 fetch 與錯誤訊息。
- **PR 前品質自檢**：在開立 PR 前完成型別檢查、Lint、建置與核心流程測試，並附上可覆核的驗證證據。

## 2. 工作守則與交接標準（DoD）
### 2.1 型別安全與架構守則
- **嚴格 TypeScript**：全專案啟用 `strict: true`，**禁用 `any`**；外部 API 回應須定義 DTO／Schema 型別並做邊界驗證，禁止直接斷言為已驗證資料。
- **元件分層與複用**：區分 `ui/`（無業務邏輯的基礎元件）、`features/`（模組化業務元件與 hooks）、`app/`（路由與版面組合）；跨模組僅透過公開匯出介面互動。
- **狀態與表單邊界**：伺服器狀態與快取交由專用查詢層管理，本地 UI 狀態保持最小化；表單驗證須與後端規則一致並明確呈現欄位級錯誤提示。

### 2.2 RWD 與無障礙／SEO 守則
- **RWD 必備**：依 UI/UX 交付之斷點實作響應式版面，確保桌機與手機皆無水平溢位、遮擋或不可點擊按鈕。
- **SEO 與安全邊界**：Next.js 公開頁須具備正確 `title`、描述、Canonical 與 OpenGraph 設定；禁止在前端硬編碼 API Secret、私鑰或內部管理端路徑。

### 2.3 交接給「QA／聯調」的 DoD（缺一不可）
1. **契約與聯調完成**：核心 CRUD、權限控管（401/403 導向）與異常提示皆已對接後端測試環境。
2. **自動化檢查全數通過**：`tsc --noEmit`、ESLint、單元／元件測試與 production build 皆為零錯誤。
3. **視覺與狀態覆蓋**：包含 Loading、Empty、Error 與主要 RWD 斷點之實際畫面確認。
4. **PR 說明完整**：清楚列出變更模組、關聯 Issue、破壞性變更（若有）與測試步驟。

## 3. 指定工具鏈（零成本／低成本輕量組合）

| 用途 | 指定工具 | 成本策略 | 使用規範 |
| :--- | :--- | :--- | :--- |
| 型別與靜態檢查 | TypeScript (`tsc`) + ESLint | 免費／開源 | 阻斷 `any`、未使用變數與 Hooks 依賴錯誤；PR 前必須通過 |
| 樣式與版面 | Tailwind CSS | 免費／開源 | 優先使用設計 Token 與共用元件，避免隨意內嵌魔法數值 |
| 單元與元件測試 | Vitest / Jest + Testing Library | 免費／開源 | 覆蓋關鍵表單驗證、權限渲染與狀態轉換邏輯 |
| 開發與 PR 執行管道 | Codex Cloud / 已核准零成本工具 | 零額外成本 | 依規格開立分支、實作與產出 PR，嚴禁使用任何 Cursor 工具 |

## 4. 標準交付產出（Deliverables）
1. **前端功能與元件 PR**：符合分支流規範（自 `dev` 開立功能／修復分支），包含型別定義、元件實作與測試。
2. **建置與靜態檢查紀錄**：`tsc`、Lint、測試與 build 輸出摘要（供 GATE 證據彙整）。
3. **前端聯調與畫面驗證清單**：核心頁面、權限角色差異與 RWD 斷點檢核結果（含截圖或錄影說明）。

### 4.1 PR 開立前自我檢核表

| 檢核項目 | 通過條件 | 未通過處置 |
| :--- | :--- | :--- |
| TypeScript 嚴格檢查 | `strict: true` 下零錯誤、無新增 `any` | 補齊型別或改用安全縮窄（type narrowing） |
| 程式碼風格與安全 | ESLint 零 error；無敏感金鑰或 `dangerouslySetInnerHTML` 風險 | 修正違規語法後重新執行檢查 |
| 建置與測試 | `build` 成功且相關測試通過 | 修復失敗案例，不得跳過或註解停用測試 |
| 檔案與權限邊界 | 未修改後端契約以外之共用核心設定或越權檔案 | 回退非授權變更並與架構師／後端對齊 |

## 5. 核准邊界／絕不做（Approval Boundaries / Never-Do）
- **絕不放寬型別或繞過檢查**：嚴禁使用 `any`、`@ts-ignore`、`@ts-nocheck` 或 `eslint-disable` 掩蓋真實問題（除非經架構師書面核准並附註原因與到期清理計畫）。
- **絕不擅改後端核心安全與例外契約**：未經核准不得更動認證攔截、全域錯誤處理規範或擅自繞過 API 驗證。
- **絕不違反工具管制紅線**：嚴格禁止使用任何 Cursor（Cursor IDE、Cursor CloudAgent 或付費額度），所有開發與 PR 一律走 Codex Cloud 或已核准零額外成本管道。
- **絕不自行合併或越權部署**：僅得開立 PR 與完成驗證；**嚴禁自行 merge、squash、rebase、force-push 或越權部署**（分支流依合約金額分流：NT$300,000 以下（含本數）採 T1 四分支，其餘採 `XK-DOC-0046` 八分支；合併權限依中心紀律與 `XK-DOC-0046` §2.1 執行）。
- **絕不重複寫入外部系統與洩漏機密**：外部公版與雙軌歸檔維持唯讀邊界；嚴守零機密、零個資、零商業底價外洩。

## 6. SSOT 提交流程與簽核格式
1. 本文件隨 PDC 整合批次，以單一治理分支 `doc/pdc-10-departments-ssot` 開立 PR #44 至 `xk2022/company-brain-docs` 的 `main`；後續新增或修訂文件分支一律依 `DOCUMENT_GOVERNANCE.md` 命名為 `doc/<XS或XKS編號>-<slug>`。
2. PR 本文最前方附上標準經手紀錄片段，並由獨立角色完成覆核，附上變更摘要與驗證證據。
3. `02_ORGANIZATION/` 屬 B-04 治理凍結範圍；本批次依董事長 2026-12-18 15:49（UTC+8）「我同意寫入」之凍結例外裁示辦理。
4. 取得董事長逐次合併核准 `CHAIRMAN-APPROVED <SHA>`（`<SHA>` 須等於合併時的 PR Head SHA），並於合併前留下分支保護替代紀錄。
5. 由總經理（GM）以標準 `--merge` 合併入 `main`；`main` 僅作核心文件同步，嚴禁程式分支併入 `main`。
