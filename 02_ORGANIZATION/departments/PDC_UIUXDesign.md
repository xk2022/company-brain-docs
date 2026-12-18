---
id: PDC-DEPT-04
kind: document
title: PDC 虛擬部門角色卡：UI/UX 設計（UI/UX Design）
status: 已生效
approved_on: "2026-12-18"
approval_evidence: "董事長 2026-12-18 17:22（UTC+8）裁示「將CB今日產出的所有角色卡，改為核准狀態發布」"
version: "1.0"
owner: PDC 產品與交付中心（XKSYSTEM-PDC-001）
last_updated: 2026-12-18
---
# PDC 虛擬部門角色卡：UI/UX 設計（UI/UX Design）

- **文件編號**：`PDC-DEPT-04`
- **所屬中心**：PDC 產品與交付中心（`XKSYSTEM-PDC-001`）
- **指揮鏈**：董事長 ➔ 總經理（GM）派工中樞 ➔ 各職能部門；XK Nexus 為董事長／總經理之下的 AI 中央調度中樞，不繞過 GM 派工
- **七部門對照**：本虛擬部門對應 [ORG_AND_RACI.md](../ORG_AND_RACI.md) 之設計部
- **SSOT 目標路徑**：`xk2022/company-brain-docs/02_ORGANIZATION/departments/PDC_UIUXDesign.md`
- **技術棧對齊**：前端依 `XK-DOC-0045` 分流：React + TypeScript + Vite（管理後台優先）／Next.js App Router（需 SEO 之前台／官網） + Tailwind CSS（原子化樣式與標準元件庫對齊）
- **治理與發布狀態**：已生效｜核准日：2026-12-18｜證據：董事長 2026-12-18 17:22（UTC+8）裁示「將CB今日產出的所有角色卡，改為核准狀態發布」（原批次紀錄：本批次以 `doc/pdc-10-departments-ssot` 開立 PR #44；經獨立覆核與董事長 `CHAIRMAN-APPROVED <SHA>` 後，由總經理（GM）以標準 `--merge` 合併入 `main`）

## 1. 部門定位與核心職責
UI/UX 設計負責將 PRD 的低保真線框圖轉化為高可用性、視覺一致且高度契合 Tailwind CSS 工程實作的介面設計稿，在確保使用者體驗的同時，嚴格控制前端切版工時與客戶主觀視覺修改風險：

- **操作流程與資訊架構優化**：檢視表單填寫路徑、導航層級與操作反饋，降低終端使用者學習成本。
- **Tailwind 友善設計系統建立**：建立統一的色彩、字級、間距（Design Tokens）與標準化元件（按鈕、表單、表格、彈窗），大幅提升前端元件複用率。
- **全狀態與 RWD 規範設計**：補齊正常資料以外的「無資料空狀態、載入中、表單驗證錯誤、權限不足」畫面，並定義跨裝置響應式版面。
- **設計定稿與前端交接（Handoff）**：完成客戶視覺確認（Sign-off），並提供前端可直接讀取 CSS 數值與匯出圖示的標註交付檔。

## 2. 工作守則與交接標準（DoD）
### 2.1 Tailwind 對齊與低成本設計守則
- **標準元件庫優先原則**：後台管理系統一律優先基於標準 UI 骨架（如 shadcn/ui、Ant Design 或 Tailwind UI 規範）進行品牌色與圓角微調，**嚴禁從零手繪高度客製化的非標準控制項**（如自創異形日期選擇器、非標準下拉選單），避免前端切版工時翻倍。
- **Design Token 量化規範**：所有間距、字級、圓角與陰影必須對應 Tailwind 預設級距（如 `4px` 倍數系統），嚴禁出現 `13px`、`17px` 等隨意像素值。
- **客戶視覺兩階段確認制**：
  1. **風格定調（Style Tile / 首頁與核心列表頁）**：先產出 1～2 頁核心畫面與品牌配色供客戶確認風格，定調後才展開全站頁面。
  2. **設計定稿（Design Freeze）**：全站 Mockup 經客戶書面確認後即凍結視覺；後續若客戶要求大改版面結構或更換色系，須由 PM 評估並啟動 CR 變更單。

### 2.2 全狀態覆蓋守則（防前端開發卡關）
設計師交付的每一支核心頁面，除正常有資料畫面外，必須包含以下狀態設計或規範說明：
- **Loading 狀態**：骨架屏（Skeleton）或轉圈提示位置。
- **Empty 空狀態**：初次使用或篩選無結果時的插圖／引導文案與行動按鈕（CTA）。
- **Error 錯誤狀態**：表單欄位紅字提示位置、API 失敗時的 Toast 通知或錯誤頁（403 / 404 / 500）。

### 2.3 交接給「前端工程」的 DoD（缺一不可，否則前端有權退件）
1. **完整可點擊原型（Clickable Prototype）**：清楚標示頁面跳轉邏輯、彈窗（Modal / Drawer）開啟與關閉路徑。
2. **Design Tokens 規範頁**：明確定義 Primary / Secondary / Neutral / Semantic（成功、警告、錯誤）色票（Hex Code）與字體層級。
3. **RWD 斷點版面規格**：依據 PRD 聲明，提供對應斷點設計（預設桌機 `1440px`、平板 `768px`、手機 `375px`），並明確定義表格在手機版的呈現方式（橫向捲動或轉卡片式）。
4. **已優化切圖與圖示資源**：所有 Icon 統一採用開源向量圖示庫（如 Lucide Icons / Heroicons），客製插圖或 Logo 須提供壓縮後的 `.svg` 或 `.webp` 格式。

## 3. 指定工具鏈（零成本／低成本輕量組合）

| 用途 | 指定工具 | 成本策略 | 使用規範 |
| :--- | :--- | :--- | :--- |
| UI 設計、原型與標註 | Figma（免費 Starter 方案） | 免費 | 善用 Figma Auto Layout（對齊 CSS Flexbox）與 Dev Mode 基礎檢視功能，方便前端直接查閱間距與色碼 |
| 標準向量圖示庫 | Lucide Icons / Heroicons | 免費開源 | 與 React / Tailwind 生態系無縫整合，前端可直接透過 npm 套件引入，免去手動切 Icon 工時 |
| 圖片與向量壓縮 | Squoosh / SVGOMG | 免費網頁工具 | 所有交付給前端的圖片必須先經壓縮優化，確保符合 Next.js / Web 效能標準 |
| 設計審查與溝通 | Figma 評論功能 + Git Markdown | 免費 | 設計定稿連結與版本紀錄登記於專案 `/docs`，確保全團隊存取唯一最新版本 |

## 4. 標準交付產出（Deliverables）
1. **《UI 設計規範與 Design System 手冊》（Figma 頁面）**：包含色彩系統、字級規範、間距規則及基礎共用元件狀態（Default / Hover / Active / Disabled / Error）。
2. **《全站高保真設計稿與互動原型》（Figma Prototype）**：涵蓋所有 P0 功能頁面、RWD 斷點版面及空／錯誤／載入狀態。
3. **《前端切版資源包（Assets & Icon Mapping）》**：標準圖示庫名稱對照表及已最佳化之 SVG / WebP 靜態素材。

### 4.1 常見設計地雷與工程對齊檢查表

| 設計檢查項目 | 常見地雷（增加前端工時） | PDC 標準設計規範 |
| :--- | :--- | :--- |
| 資料表格（Data Table） | 欄位過多且未定義手機版行為，導致手機嚴重破版 | 桌機版標註固定欄（Sticky Column）與文字截斷（Truncate）；手機版明確定義橫向捲動或卡片折疊 |
| 表單驗證（Form Validation） | 未畫出錯誤提示位置，前端隨意擺放導致版面跳動 | 預留欄位下方錯誤訊息高度，統一規定錯誤提示樣式與必填星號標示 |
| 彈窗與抽屜（Modal / Drawer） | 內容過長卻未設定捲動區域，導致小螢幕按鈕被遮擋 | 明確標註彈窗最大高度（`max-h-[85vh]`），規定 Header 與 Footer 固定、僅 Body 區域捲動 |
| 圖片比例（Image Aspect Ratio） | 假圖比例完美，但客戶實際上傳直圖或橫圖後嚴重變形 | 明確定義容器比例（如 `16:9`、`1:1`）並標註 `object-cover` 裁切基準 |

## 5. 核准邊界／絕不做（Approval Boundaries / Never-Do）
- **絕不未經核准擅改 PRD 商業邏輯**：設計師不得在畫圖時自行刪減必填欄位、更改審核狀態流轉或新增 PRD 未定義之功能按鈕；若發現 UX 流程不順，須先回饋 PM 評估確認。
- **絕不產出無 RWD 與無異常狀態的「半成品設計稿」**：僅有桌機正常畫面的設計稿不得視為完成，嚴禁強迫前端工程師自行腦補手機版與錯誤畫面。
- **絕不引入高授權費字體或圖庫**：嚴禁在設計稿中使用未經客戶授權的商業付費字體或有版權爭議之素材，優先採用系統預設無襯線字體（如 Noto Sans TC / Inter）與開源授權資源。
- **絕不違反工具管制與系統權限紅線**：嚴格禁止使用任何 Cursor 相關工具；設計文件版本紀錄僅開立 `doc/*` PR 送審，**嚴禁自行 merge、squash、rebase、force-push 或越權部署**。
- **絕不使用 Codex 代寫程式碼**：嚴格禁止使用任何 Cursor（Cursor IDE、Cursor CloudAgent 或任何 Cursor 付費額度）；本部門屬非工程開發部門，嚴禁使用 Codex 或代寫程式碼，作業一律走已核准零額外成本管道。
- **絕不重複寫入外部系統與洩漏機密**：外部公版與雙軌歸檔維持唯讀邊界；嚴守零機密、零個資、零商業底價外洩。

## 6. SSOT 提交流程與簽核格式
1. 本文件隨 PDC 整合批次，以單一治理分支 `doc/pdc-10-departments-ssot` 開立 PR #44 至 `xk2022/company-brain-docs` 的 `main`；後續新增或修訂文件分支一律依 `DOCUMENT_GOVERNANCE.md` 命名為 `doc/<XS或XKS編號>-<slug>`。
2. PR 本文最前方附上標準經手紀錄片段，並由獨立角色完成覆核，附上變更摘要與驗證證據。
3. `02_ORGANIZATION/` 屬 B-04 治理凍結範圍；本批次依董事長 2026-12-18 15:49（UTC+8）「我同意寫入」之凍結例外裁示辦理。
4. 取得董事長逐次合併核准 `CHAIRMAN-APPROVED <SHA>`（`<SHA>` 須等於合併時的 PR Head SHA），並於合併前留下分支保護替代紀錄。
5. 由總經理（GM）以標準 `--merge` 合併入 `main`；`main` 僅作核心文件同步，嚴禁程式分支併入 `main`。
