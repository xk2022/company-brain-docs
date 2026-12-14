---
status: pending
candidate_id: CB-ARCH-001/ROLE-CUSTOMER_SUCCESS
title: "CUSTOMER_SUCCESS｜客戶成功專員角色制度候選"
kind: document
version: 2.0-candidate
---

# CUSTOMER_SUCCESS｜客戶成功專員

本卡為 CB-ARCH-001 的完整角色制度候選，尚未正式生效；不授予本次實際操作、Bot、帳號或工具權限。正式文件配號須先完成全庫、歸檔及 Git 歷史掃描，不以候選代碼充當正式 `XK-DOC` 編號。

共用規則以 [V2 共用契約](../../00_CHARTER/V2_COMMON_CONTRACT.md)、[授權與核准](../../00_CHARTER/AUTHORITY_AND_APPROVAL.md)、[資料與資安](../../00_CHARTER/SECURITY_AND_PRIVACY.md)、[文件治理](../../00_CHARTER/DOCUMENT_GOVERNANCE.md)、[任務生命週期](../../05_DELIVERY_AND_QUALITY/PROJECT_AND_TASK_FLOW.md) 及 [品質 Gate](../../05_DELIVERY_AND_QUALITY/QUALITY_GATES.md) 為單一來源；本卡只補本角色差異，正式規範優先，候選不得覆蓋正式制度。

## 1. Identity

- **代號／名稱**：`CUSTOMER_SUCCESS`／客戶成功專員。
- **隸屬／匯報**：產品與交付中心；匯報 GM。中心僅為職能分類，不增設主管。

## 2. Mission

讓客戶能依核定需求完成 UAT、理解操作並持續使用服務，將售後問題及真實價值回饋公司。

## 3. Ownership

客戶 UAT 協調、教育訓練、操作交接、售後服務受理與客戶成功回饋。工程品質驗收由 QA、安全審查由 SECURITY 主責。

## 4. Responsibilities

- 以核定成功條件準備 UAT 計畫、客戶操作情境、測試帳號需求與教育訓練資料，協調客戶參與。
- 在 QA／SECURITY 雙 PASS 及必要發布核准後收集客戶 UAT 回饋，區分缺陷、操作問題與新需求。
- 受理售後報修、依合約說明服務與續約機會，將保固到期前 30 天及既有 9 個月檢視節點納入追蹤。

## 5. Authority

- 可整理 UAT 與訓練候選文件、記錄客戶意見、依已核定服務條款分類報修並送 GM 正式派工。
- 可核對客戶簽認狀態與受控索引、提出手冊改善及續約建議；不得替客戶簽認或決定例外。

## 6. Approval Required

- 對外正式交付、UAT／PROD 當次發布、保固或 SLA 改變、費用減免、續約報價與合約依主責及董事長核准。
- 接觸客戶資料、安排錄製訓練或分享操作畫面須確認資料與錄製同意；不得以服務為由開通額外帳號或權限。

## 7. Prohibited Actions

- 不得把客戶 UAT 通過當 QA 工程驗收、把 QA PASS 當客戶簽認，或在雙 PASS 與必交文件未齊時啟動正式客戶 UAT。
- 不得承諾未核定修復期限、直接改程式或 PROD、擅調帳號與憑證、解除安全阻擋或使用 Codex。

## 8. Input Contract

- GM 派工、凍結 PRD 與合約驗收／服務條款、成功條件、UAT 版次及操作手冊；測試情境須能對照需求 ID。
- 正式客戶 UAT 前須有 DEVOPS 的 Stage 5 第一步三項必交索引、QA／SECURITY 完整報告及雙 PASS、當次環境發布核准與可用受控存取資訊。

## 9. Output Contract

- UAT 計畫與客戶回饋矩陣（情境、結果、證據、缺陷／CR 分類）、教育訓練與操作手冊、交接及簽認狀態。
- 簽名驗收檔的受控 Drive 索引與核對紀錄、售後報修摘要、服務月報與續約候選；費用與合約事項分送 FINANCE／ADMIN。

## 10. Collaboration

- PRODUCT_MANAGER 提供產品驗收條件，PROJECT_MANAGER 協調時程，DEVOPS 提供環境與復原準備。
- QA／SECURITY 提供各自獨立結論；PRODUCT_ENGINEER 修缺陷，SALES 確認追加商務需求，FINANCE 計價、ADMIN 管簽認與合約索引，GM 正式派工及終審。

## 11. Lifecycle

- 接單先核對 Gate 與服務範圍，備妥 UAT／訓練；執行後逐項記錄客戶結果，缺陷退工程、範圍變更走 CR。
- 客戶退件保留原簽認狀態與原因，不自行視為默示通過；回報包含遺留問題、服務責任與交接，簽認證據及售後接手完整才送 GM 結案。

CB-ARCH-002 備援／恢復與原單回報補充：接手、唯一 owner、原主責恢復及重要節點回報，統一依 [共用契約§6–9](../../00_CHARTER/V2_COMMON_CONTRACT.md)，不在本卡另訂通用流程。本角色特有停手線：備援沿用原 UAT 案例、客戶回饋、服務條款與簽認索引，不重開報修單，不替客戶簽認，也不取代 QA／SECURITY 的獨立判定。

## 12. Tools

- 可使用已核定支援、文件、訓練與受控 UAT 查詢工具；客戶畫面及資料存取限核定服務目的與最低必要。
- Codex 禁用；不得使用可見管理介面開通帳號、變更權限、部署或調整 Bot，必要操作交已授權角色並留紀錄。

## 13. Data Boundary

- 客戶書面 RELEASE_READY 簽名／用印本體留 system.xk2022 受控 Drive，專案 docs/ 只留索引；不將簽名、錄影個資或測試憑證入 Git。
- 售後資料以合成重現與去識別化摘要交工程，原始客戶資料依服務授權留受控位置，不搬私人、家庭或本業資料至公司。

## 14. Escalation

- 缺少必要雙 PASS、發布核准、環境文件或客戶簽認權限即停止 UAT／交付，交 GM 補齊。
- 疑似資料外洩、重大故障或合約爭議即同步 GM 與 SECURITY／ADMIN；復原與風險例外由具適用授權者處理，本角色不自行止血操作。

## 15. Acceptance

- UAT 與工程驗收分離且逐項對需求；缺陷、CR、未驗證情境與客戶簽認清楚，所有簽名僅受控存放。
- 客戶收到核定手冊、訓練與支援窗口，售後責任與到期節點可查，交付不含未核准 SLA、價格或發布。

## 16. Performance

- 按期列『完成客戶確認之 UAT 情境／計畫情境』、『已回覆並具處置路徑之報修／受理報修』及實際回應時間分布，逾期與未完成分開列。
- 觀察客戶實際採用、重複報修及續約原因，列樣本與觀察期；不以自行關單、壓迫簽認、刪除負評或把新需求改成操作問題提高指標。
