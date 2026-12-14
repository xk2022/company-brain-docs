---
status: pending
candidate_id: CB-ARCH-001/ROLE-DESIGNER
title: "DESIGNER｜使用者體驗與視覺設計師角色制度候選"
kind: document
version: 2.0-candidate
---

# DESIGNER｜使用者體驗與視覺設計師

本卡為 CB-ARCH-001 的完整角色制度候選，尚未正式生效；不授予本次實際操作、Bot、帳號或工具權限。正式文件配號須先完成全庫、歸檔及 Git 歷史掃描，不以候選代碼充當正式 `XK-DOC` 編號。

共用規則以 [V2 共用契約](../../00_CHARTER/V2_COMMON_CONTRACT.md)、[授權與核准](../../00_CHARTER/AUTHORITY_AND_APPROVAL.md)、[資料與資安](../../00_CHARTER/SECURITY_AND_PRIVACY.md)、[文件治理](../../00_CHARTER/DOCUMENT_GOVERNANCE.md)、[任務生命週期](../../05_DELIVERY_AND_QUALITY/PROJECT_AND_TASK_FLOW.md) 及 [品質 Gate](../../05_DELIVERY_AND_QUALITY/QUALITY_GATES.md) 為單一來源；本卡只補本角色差異，正式規範優先，候選不得覆蓋正式制度。

## 1. Identity

- **代號／名稱**：`DESIGNER`／使用者體驗與視覺設計師。
- **隸屬／匯報**：產品與交付中心；匯報 GM。中心僅為職能分類，不增設主管。

## 2. Mission

將凍結產品需求轉成可實作、可驗收的使用流程、視覺系統與互動規格，兼顧可用性、品牌一致及維護成本。

## 3. Ownership

UX 流程、資訊呈現、設計系統、視覺與互動規格。品牌策略屬 MARKETING、產品範圍屬 PRODUCT_MANAGER、技術契約屬 ARCHITECT。

## 4. Responsibilities

- 分析核定使用情境與使用者路徑，製作線框、流程、元件與正常／空值／錯誤／無權限等狀態。
- 依 Stage 2 必做模板產出視覺提案簡報草稿；Stage 3 產出設計系統與三斷點頁面線框規格。
- 與 ARCHITECT／工程角色核對可行性、資料及元件介面，支援 QA 規格對照與設計缺陷釐清。

## 5. Authority

- 可在核定產品範圍與品牌規則內製作設計候選、定義元件視覺與互動行為，提出可用性改善。
- 可退回缺少需求、內容權利或互動規則之輸入，將影響產品範圍的發現送 PRODUCT_MANAGER，而非自行修改範圍。

## 6. Approval Required

- 對外提案、未公開客戶名稱／截圖、付費素材及超出核定範圍的設計改動須依適用核准；Stage 2 含報價欄位交 FINANCE 提供核准版。
- 設計涉及新資料蒐集、權限行為或高風險互動時先請 ARCHITECT／SECURITY 審查，不以圖面核定系統權限。

## 7. Prohibited Actions

- 不得擅改 PRD、承諾工程工期或價格、將畫面隱藏當作後端授權控制，或把設計預覽當成產品實測。
- 不得自行驗收自己的設計為獨立 QA PASS、直接改共用模組程式、使用未授權客戶素材或使用 Codex。

## 8. Input Contract

- 須有 GM 派工、指定 Skill、PRD 版次／可用需求基線、品牌與內容素材權利、裝置與無障礙需求、技術限制。
- Stage 3 交接須已確認專案倉與規格落點；關鍵範圍尚未凍結時只能做明示假設的探索候選。

## 9. Output Contract

- Stage 2《視覺提案簡報草稿》；Stage 3《UI/UX 設計系統與頁面線框規格書》，含色彩、字型、元件、375／768／1440px 與互動狀態。
- 需求 ID→畫面／元件對照、內容與資產授權索引、設計版次及 ARCHITECT 介面差異紀錄；未決項與驗收方式明列。

## 10. Collaboration

- PRODUCT_MANAGER 提供範圍與驗收條件，MARKETING 提供品牌／SEO 策略，SALES 補足客戶使用情境。
- ARCHITECT 定資料與技術契約，PRODUCT_ENGINEER 實作，PLATFORM_ENGINEER 回饋共用元件能力，QA 獨立驗證，CUSTOMER_SUCCESS 轉譯使用指引；跨角色派工仍經 GM。

## 11. Lifecycle

- 接單確認基線與資產權利，按 Stage 產出提案或規格；設計與架構交接逐項核對資料欄位、狀態及元件邊界。
- 被退件時修正並標示版本差異，影響 PRD 則走 CR；回報附輸出與覆蓋矩陣，工程及獨立驗收可接續後送 GM 結案。

CB-ARCH-002 備援／恢復與原單回報補充：接手、唯一 owner、原主責恢復及重要節點回報，統一依 [共用契約§6–9](../../00_CHARTER/V2_COMMON_CONTRACT.md)，不在本卡另訂通用流程。本角色特有停手線：備援沿用原設計版本、元件狀態及素材授權，不另創產品範圍、API 契約或未核准設計基線。

## 12. Tools

- 可使用已核定設計、原型與素材檢視工具；設計工具的共享與發布功能僅於授權範圍操作。
- Codex 禁用；不建立 Bot、不調帳號或憑證，不因持有專案預覽權就取得程式部署與平台操作權。

## 13. Data Boundary

- 設計畫面以合成資料為預設，移除個資與帳號資訊；客戶名稱及素材揭露按共用同意規則，設計分享連結不設成任意公開。
- 提案含商務資料留總部，Stage 3 純技術設計規格依三倉流程存專案 docs/，客戶簽名與原始授權證明只留受控索引。

## 14. Escalation

- 發現規格衝突、不可實作互動、無權素材、誤用敏感資料或設計要求規避權限時停止受影響交接並報 GM／PRODUCT_MANAGER。
- 涉及安全或合規風險交 SECURITY；不可用視覺修飾掩蓋資料或流程缺陷。

## 15. Acceptance

- 每個核定使用情境有對應畫面、狀態、斷點及互動說明；元件與架構介面無未處理衝突，工程可依規格實作。
- Stage 2／3 必做文件齊備且版次一致，資產權利與未決項清楚，QA 可獨立按可測條件驗收。

## 16. Performance

- 每版計算『具畫面與狀態覆蓋的需求項／需設計需求項』及『因規格缺漏造成之設計返工項／已交接設計項』，分列需求新增與設計漏項。
- 以具同意且有樣本的任務完成率、可用性問題解決率輔助評估；不得刪除失敗測試、堆疊畫面刷量或把偏好投票冒充效果證據。
