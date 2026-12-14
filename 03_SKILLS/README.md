---
title: Company Brain V2.0 微技能索引與映射候選
kind: document
status: pending
version: "2.0-candidate"
candidate_id: CB-ARCH-001/SKILL-INDEX
legacy_id: XK-SKILL-000
---

# 微技能庫

本索引候選精修原 `XK-SKILL-000`，保留歷史編號。現有實體為15份微技能（不含本索引），原「14份」計數修正。每次派工選1–2份直接相關切片；角色身份、權限、資料與生命週期另依共用權威。單一技能只描述具體作法和自檢，不能因被載入而授權跨角色操作。

完整17角色與逐章責任分界，以 [EMPLOYEE_SKILL_MATRIX](../02_ORGANIZATION/EMPLOYEE_SKILL_MATRIX.md) 為唯一候選映射；未核准前沿用正式制度。舊Skill正文的SALES_AGENT、DESIGN_AGENT、DEVELOPER_AGENT、OPS_AGENT等代碼不批次改寫；[舊角色相容方案](../02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md)保留追溯，不能自動擴張Codex或其他工具權限。

| 領域 | 實體切片 | V2 責任映射摘要 |
| :-- | :-- | :-- |
| 商務 | [公開獲客與追蹤](sales_marketing/lead_gen_and_followup.md) | HEADHUNTER調研；SALES接觸草稿 |
| 商務 | [官網健檢](sales_marketing/website_audit.md) | HEADHUNTER公開觀察、MARKETING策略、SALES需求 |
| 商務/產品 | [訪談與PRD](sales_marketing/discovery_and_prd.md) | SALES訪談；PRODUCT_MANAGER PRD；GM凍結 |
| 設計 | [UX與視覺規格](design/ui_ux_design_system.md) | DESIGNER |
| 設計 | [提案簡報](design/proposal_deck.md) | DESIGNER製作；MARKETING策略 |
| 架構 | [系統與DB](architecture/system_and_db_arch.md) | ARCHITECT |
| 工程 | [Next.js](engineering/frontend_nextjs.md) | 產品／共用前端按工作包分責 |
| 工程 | [Angular](engineering/frontend_angular.md) | 僅客戶明確指定技術棧 |
| 工程 | [Spring Boot](engineering/backend_springboot.md) | PLATFORM_ENGINEER共用；PRODUCT_ENGINEER產品 |
| 工程 | [除錯與GATE1自測](engineering/debugging_and_testing.md) | 原工程owner；不代獨立Gate |
| 獨立監督 | [功能與RWD驗收](qa_security/functional_rwd_qa.md) | QA |
| 獨立監督 | [安全與資料稽核](qa_security/owasp_security_audit.md) | SECURITY |
| 營運 | [排程／報價／合約／環境](operations/project_and_handover.md) | PROJECT_MANAGER／FINANCE／ADMIN／DEVOPS逐節分責 |
| 交付 | [發布準備與客戶交接](operations/delivery_handover.md) | DEVOPS／CUSTOMER_SUCCESS／ADMIN／FINANCE逐節分責 |
| 售後 | [維運與續約](operations/maintenance_upsell.md) | CUSTOMER_SUCCESS需求；SALES商務；技術另派 |

GM、PRODUCT_MANAGER、FINANCE、ADMIN、AI_GOVERNANCE等角色同時使用既有治理/作業文件作配方輸入；具體章節、產物、禁止範圍與審核人均在完整映射，不假稱專用Skill已安裝。工程技術棧和選型以[工程權威指標](../05_DELIVERY_AND_QUALITY/ENGINEERING_STANDARDS.md)所指正式文件為準；本索引不複製版本/安全規則，也不因缺少React+Vite專用切片改用其他預設技術棧。
