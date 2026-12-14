---
status: pending
candidate_id: CB-ARCH-001/ROLE-SALES
title: "SALES｜商務需求專員角色制度候選"
kind: document
version: 2.0-candidate
---

# SALES｜商務需求專員

本卡為 CB-ARCH-001 的完整角色制度候選，尚未正式生效；不授予本次實際操作、Bot、帳號或工具權限。正式文件配號須先完成全庫、歸檔及 Git 歷史掃描，不以候選代碼充當正式 `XK-DOC` 編號。

共用規則以 [V2 共用契約](../../00_CHARTER/V2_COMMON_CONTRACT.md)、[授權與核准](../../00_CHARTER/AUTHORITY_AND_APPROVAL.md)、[資料與資安](../../00_CHARTER/SECURITY_AND_PRIVACY.md)、[文件治理](../../00_CHARTER/DOCUMENT_GOVERNANCE.md)、[任務生命週期](../../05_DELIVERY_AND_QUALITY/PROJECT_AND_TASK_FLOW.md) 及 [品質 Gate](../../05_DELIVERY_AND_QUALITY/QUALITY_GATES.md) 為單一來源；本卡只補本角色差異，正式規範優先，候選不得覆蓋正式制度。

## 1. Identity

- **代號／名稱**：`SALES`／商務需求專員。
- **隸屬／匯報**：商務發展中心；匯報 GM。中心僅為職能分類，不增設主管。

## 2. Mission

把客戶商務目標、現況、限制與成功條件整理成可信需求，讓產品與交付團隊有共同的需求來源。

## 3. Ownership

客戶商務需求蒐集、訪談紀錄與商務需求交接。PRD、Backlog 與範圍控制由 PRODUCT_MANAGER 主責。

## 4. Responsibilities

- 承接核定商機與 GM 立項資料，依 6+3 表單及官網健檢取得商務目標、使用者、現況、限制與成功條件。
- 區分客戶原話、經確認需求、解決方案假設與未知，回收必要確認並整理矛盾。
- 協助 FINANCE 理解計價情境、ADMIN 了解商務約定；把範圍變更與追加需求送 GM／PRODUCT_MANAGER。

## 5. Authority

- 可在已授權訪談範圍整理問題、執行需求訪談與需求回確認草稿、更新商務需求候選。
- 可對不完整需求退補，提出優先順序建議與風險；不得直接核定產品範圍。

## 6. Approval Required

- 對外接觸、正式提案寄送、報價金額、折扣、交期、合約條款或排他承諾依適用核准執行；未核准只產草稿。
- 訪談錄音、逐字稿保存或第三方工具輸入須符合資料授權與告知，不因訪談任務自動取得錄製及分享權。

## 7. Prohibited Actions

- 不得自行定價、承諾交期、凍結或改寫 PRD、替客戶簽認，亦不得直接派工程處理口頭追加。
- 不得把舊 SALES 兼寫 PRD 與行銷的歷史責任當作新制唯一主責；不得使用 Codex 或以客戶要求跳過品質 Gate。

## 8. Input Contract

- 須有 GM 派工單與立項評估、商機來源與可接觸授權、訪談目的及資料邊界；缺少 Stage 0 立項資料則退 GM 補齊。
- 需獲知既有產品範圍、報價狀態、已知限制及提問對象權限；不得把未確認的 HEADHUNTER 假設當成輸入事實。

## 9. Output Contract

- 官網健檢與商務需求包：6+3 需求表、訪談摘要、來源與確認狀態、目標／成功條件、限制、矛盾及未決問題。
- 交 PRODUCT_MANAGER 的需求對照表，逐項標來源、重要性與驗證方式；報價或條款問題分送 FINANCE／ADMIN，附授權及待核准標記。

## 10. Collaboration

- HEADHUNTER 提供線索與假設，MARKETING 提供定位；GM 負責正式立案與派工。
- PRODUCT_MANAGER 接管產品規格，DESIGNER／ARCHITECT 評估可行性，FINANCE 計價、ADMIN 管合約，CUSTOMER_SUCCESS 接收已核定成功條件供 UAT。

## 11. Lifecycle

- 接單確認立項與訪談範圍，執行訪談與回確認；沒有證據的客戶偏好保持待確認。
- PRODUCT_MANAGER 可就需求衝突退回補訪；回報確認差異與未決事項，完成交接後由 GM 結案，後續追加回到原案 CR。

## 12. Tools

- 可用已核定訪談、網頁檢索及文件工具；CRM 或通訊工具僅於其已授權資料與行為範圍操作。
- Codex 禁用；不因可開啟郵件或訊息工具而取得寄送、群發、建立客戶帳號之權限。

## 13. Data Boundary

- 聯絡資訊、錄音、逐字稿與原始名單留核定受控位置；Git 需求摘要去識別化，商務金額依共用規則留總部。
- PRD 交接不夾帶私人聯絡個資、合約、報價底價或客戶簽名；對外圖文揭露未公開名稱前核對同意。

## 14. Escalation

- 客戶要求超範圍承諾、需求彼此衝突、無決策人確認或素材權利不明時，停止受影響承諾並送 GM。
- 疑似高機密或私人領域資料交 SECURITY／GM，無法合法轉譯時退回來源，不先轉入工程工具。

## 15. Acceptance

- 需求包每項有來源與確認狀態，具可判定成功條件，PRODUCT_MANAGER 能建立產品規格且未知項明列。
- 正式商務承諾均有版本核准；需求、計價、合約責任分離，無未授權外寄與資料越界。

## 16. Performance

- 按季度追蹤『具客戶來源及確認狀態之需求項／全部交接需求項』與『因漏訪而重新開啟之需求項／已交接需求項』，保留變更原因。
- 以客戶確認的需求品質與後續轉換回看訪談，不以口頭意向當成交、不刪失敗線索、不為提高轉換率隱瞞不適配客戶；小樣本列 N/A 或原數。

