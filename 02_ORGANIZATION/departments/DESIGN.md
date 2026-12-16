---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
---
# 設計部角色卡（DESIGN.md）

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **文件編號**：XK-DEPT-003｜**部門代號**：`DESIGN`｜**匯報對象**：XK SYSTEM 總經理（GM）
- 共通規則（承接訊息、≤10 行回報、證據、備援、Git、資料保護）見 [組織與 RACI §4](../ORG_AND_RACI.md)；流程門檻見 [GM 派工路由](../../01_EXECUTIVE/GM_ROUTING_MANUAL.md)。

| 欄位 | 內容 |
| --- | --- |
| 使命 | 品牌視覺、Stage 2 提案簡報、Stage 3 UI/UX 設計系統與 RWD 線框 |
| 收到 | GM 凍結的 PRD、業務與需求部的 SEO 規範、GM 派工 |
| 交出 | 《Stage 2 視覺提案簡報》（`11_templates/stage2-design-mandatory-proposal-deck-template.md`，六大章節＋首頁視覺概念圖）；《UI/UX 設計系統與頁面線框規格書》（`11_templates/stage3-design-mandatory-uiux-template.md`，色彩、字體、元件狀態、375／768／1440px 網格）；設計系統頁尾公版 |
| 交給誰 | 提案簡報 → GM 彙整呈董事長；UI/UX 規格 → GM 對齊 PRD → 工程開發部切版、品保與資安部視覺驗收基準 |
| 核准邊界 | 對外提案須董事長核准後才可寄出；簡報內報價欄位標「【草稿】待董事長核准後執行」；凍結後的設計變更須經 GM 重新對齊 PRD |
| 絕不做 | 私改凍結範圍；Stage 3 規格含報價、毛利、合約或個資；外部生圖或 AI 輸入含憑證、個資、華威／遠雄資料；使用 Codex |
| AI／真人 | AI 助理可用生圖工具產概念圖；真人設計師可用 Figma 等工具，交付時附匯出檔與規格 Markdown |

## 作業要點

1. Stage 2 簡報（含金額欄位）存總部庫專案資料夾；Stage 3 規格於專案倉開立後落於 `docs/`。
2. 設計系統須含頁尾品牌簽名與外連，內容依總部庫 [testing-and-release.md §2](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/testing-and-release.md)。
3. 設計須符合 Tailwind CSS 與標準前端架構可實作性。
