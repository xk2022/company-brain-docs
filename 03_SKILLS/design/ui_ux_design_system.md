---
status: 已生效
approved_on: "2026-12-12"
approval_evidence: "[PR #21 CHAIRMAN-APPROVED 01c3bf5](https://github.com/xk2022/company-brain-docs/pull/21#issuecomment-7630401278)"
---
# 技能切片：UI/UX 視覺設計系統與 RWD 線框規範 (ui_ux_design_system.md)

> **狀態：已生效**｜核准日：2026-12-12｜證據：[PR #21 CHAIRMAN-APPROVED 01c3bf5](https://github.com/xk2022/company-brain-docs/pull/21#issuecomment-7630401278)

- **適用角色**：`DESIGN_AGENT`｜**階段定位**：**Stage 3 必須製作（必做產出檔案）**
- **標準模板**：`xk2022/xplore-kaleidoscope` `11_templates/stage3-design-mandatory-uiux-template.md`（實作檔依 R2 落於專案倉 `docs/`）
- **產出物**：《UI/UX 設計系統與頁面線框規格書》

## 0. Stage 3 必做規範

- 凡案件進入 Stage 3，`DESIGN_AGENT` **必須製作**獨立之《UI/UX 設計系統與頁面線框規格書》，並以總部庫 `11_templates/stage3-design-mandatory-uiux-template.md` 作為標準模板（包含設計系統與頁面線框兩大區塊）；未完成此必做檔案並經 `GM` 審查對齊凍結版 PRD 前，不得交付 `DEVELOPER` 拆卡或切版。

## 1. 傳產 B2B 官網視覺設計原則

1. **品牌信任感優先**：主色調建議採用「工業深藍、科技灰、金屬銀」搭配高對比行動呼籲色（如琥珀橘或亮藍），展現精密製造與企業穩重感。
2. **字體與層級規範**：繁體中文採用 `Noto Sans TC`，英文與數據採用 `Inter` 或 `Roboto`；內文字級不小於 `16px`，行高 `1.6`，確保長輩與採購主管閱讀無負擔。
3. **詢價轉換動線（Conversion UX）**：
   - 桌面版右上角固定顯示「立即詢價 / 聯絡我們」按鈕。
   - 手機版（`375px`）底部固定配置「一鍵撥號 ＋ 官方 LINE ＋ 快速詢價」三合一浮動導覽列（須預留安全邊距避免遮擋頁尾資訊）。

## 2. 交付與工程對齊規範

- 必須定義清楚 `375px`（手機）、`768px`（平板）與 `1440px`（桌面）的排版網格（Grid）與元件狀態（Hover / Focus / Error）。
- 設計元件必須符合 `Next.js + Tailwind CSS` 標準實作邏輯，避免不可控的複雜動畫。
