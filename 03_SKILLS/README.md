---
status: 已生效
approved_on: "2026-12-12"
approval_evidence: "[PR #18 CHAIRMAN-APPROVED 402766b](https://github.com/xk2022/company-brain-docs/pull/18#issuecomment-7626682305)"
---
# XKSYSTEM 微模組技能庫總索引 (03_SKILLS/README.md)

> **狀態：已生效**｜核准日：2026-12-12｜證據：[PR #18 CHAIRMAN-APPROVED 402766b](https://github.com/xk2022/company-brain-docs/pull/18#issuecomment-7626682305)

- **文件編號**：XK-SKILL-000
- **層級**：C2（按需懶載入 — 每次派工僅允許載入 1～2 份切片）
- **設計規範**：單一技能檔控制在 500 字內，只寫「具體操作標準、技術棧規範與自檢清單」，嚴格遵守 `XK-DOC-0045`（技術棧）與 `XK-DOC-0023` 方案 B（資安）。

---

## 技能切片完整導航表 (14 份標準微技能)

| 業務領域       | 技能檔案路徑                               | 適用角色          | 觸發任務情境                                                       |
| :------------- | :----------------------------------------- | :---------------- | :----------------------------------------------------------------- |
| **業務與行銷** | `sales_marketing/lead_gen_and_followup.md` | `SALES_AGENT`     | 傳產客戶開發、名單評分、開發信與 LINE 追蹤節奏                     |
| **業務與行銷** | `sales_marketing/website_audit.md`         | `SALES_AGENT`     | 潛在客戶官網體質健檢與評分診斷報告                                 |
| **業務與行銷** | `sales_marketing/discovery_and_prd.md`     | `SALES_AGENT`     | 客戶需求訪談、功能邊界界定與 PRD 規格凍結                          |
| **視覺設計**   | `design/ui_ux_design_system.md`            | `DESIGN_AGENT`    | 品牌視覺規範、色彩字體系統與 RWD 線框規格                          |
| **視覺設計**   | `design/proposal_deck.md`                  | `DESIGN_AGENT`    | 客戶提案簡報結構編排與 AI 視覺生圖提示詞規範                       |
| **系統架構**   | `architecture/system_and_db_arch.md`       | `ARCHITECT_AGENT` | Spring Boot 4.2.x + Next.js/React 架構、Mermaid ER Model 與 API 契約 |
| **程式開發**   | `engineering/frontend_nextjs.md`           | `DEVELOPER_AGENT` | **【公司官網預設標準】** Next.js 前端切版、SSR/SEO 與效能優化      |
| **程式開發**   | `engineering/frontend_angular.md`          | `DEVELOPER_AGENT` | **【客戶指定技術棧專用】** Angular 前端元件開發與 RWD 實作         |
| **程式開發**   | `engineering/frontend_react_vite.md`       | `DEVELOPER_AGENT` | **【公司 APP 預設標準・待核准】** React + Vite + TypeScript SPA、Token 記憶體策略與 RWD 實作（B-06 補件） |
| **程式開發**   | `engineering/backend_springboot.md`        | `DEVELOPER_AGENT` | Spring Boot 4.2.x RESTful API、資料存取與安全性實作                  |
| **程式開發**   | `engineering/debugging_and_testing.md`     | `DEVELOPER_AGENT` | Bug 根因排查、JUnit/前端單元測試與 `GATE 1` 自測驗證               |
| **品保與資安** | `qa_security/functional_rwd_qa.md`         | `QA_AGENT`        | 獨立功能驗收、跨裝置 RWD 測試、Code Review 與硬證據核查            |
| **品保與資安** | `qa_security/owasp_security_audit.md`      | `SECURITY_AGENT`  | OWASP Top 10 漏洞審查、Drive 憑證規範與敏感資料掃描                |
| **營運與交付** | `operations/project_and_handover.md`       | `OPS_AGENT`       | 專案 WBS 排程、報價單草擬（`0031` 公式與 50/40/10 請款）、合約檢核 |
| **營運與交付** | `operations/delivery_handover.md`          | `OPS_AGENT`       | 正式環境上線檢查、Rollback 預案、操作手冊與結案時薪/毛利結算       |
| **營運與交付** | `operations/maintenance_upsell.md`         | `OPS_AGENT`       | 售後保固維運、季度健檢與上線滿 9 個月續約追加銷售 SOP              |
