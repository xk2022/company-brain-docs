---
title: PRODUCT_ENGINEER Codex 個別授權候選
kind: document
status: pending
version: "1.0-design-candidate"
candidate_id: CB-ARCH-003/CODEX-PRODUCT-ENGINEER
basis_commit: 25d8c063354ef67e2aebc39171a861d0ab3e39fa
management_direction: APPROVED_DESIGN_ONLY
authority_transfer: NOT_APPROVED
activation_eligible: false
---

# PRODUCT_ENGINEER｜Codex 個別授權候選

## 1. 授權目的與現行效力

本文件是 PRODUCT_ENGINEER 的**個別實際授權候選**；CB-ARCH-003 D01-B 已核准分階段設計，本候選未獲實際移轉核准，`grant_valid=false`、`activation_eligible=false`、`runtime=NOT_VERIFIED`。不構成新角色卡、Bot Prompt或工具配置。完整[角色卡](../roles/PRODUCT_ENGINEER.md)仍是角色責任來源，共用規則與十二維全體對照以[遷移設計§5](../LEGACY_ROLE_MIGRATION.md#5-兩工程角色的-codex-權限遷移設計cb-arch-003d01-b)為準。

候選目的：單一被授權產品／客戶專案工作包的技術拆卡、交底、功能實作、固定版本整合與GATE1；共用資產修改責任仍屬平台工程候選。現行Codex送單仍依 `DEC-2026-1211-04`（原決議追溯XS-57，不能借作本輪任務號） 由具原有效資格的 `DEVELOPER／DEVELOPER_AGENT` 執行；GM覆核，不代送。角色組織、D01-B方向核准與本文件存在均不會自動移轉工具權。

## 2. 十二維個別 scope 候選

| 維度 | 本角色候選內容／實際查核狀態 | 啟用前必具證據 |
| :-- | :-- | :-- |
| 01 原／新角色 | 原DEVELOPER／DEVELOPER_AGENT → PRODUCT_ENGINEER；只承接本文件目的工作包，原操作授權紀錄ID `NOT_VERIFIED` | 原授權索引、唯一工作包owner、原／新scope逐動作對照 |
| 02 原有效工具授權 | 已知正式角色來源允DEVELOPER經gpt-relay `/codex`；本角色實際Codex grant `NOT_APPROVED`；工具版本與配置 `NOT_VERIFIED` | 核實原工具與動作，不因候選加新Shell／Git／API／CLI或其他工具 |
| 03 Bot／Agent載體 | 只考慮已具資格的既有載體；真實Bot／Agent ID、帳號binding `NOT_VERIFIED` | 去敏載體ID與既有role/tool assignment、可用／停用狀態、隔離證據；本輪不修改 |
| 04 Repository／ref | 只按個別核准、原S0可證之產品repo／task工作ref；排除BASE／UPMS／ADM寫入與其他產品／客戶域；實際允許清單 `NOT_VERIFIED`，不推定任何新repo/ref已可寫 | 逐名repo/ref、檔案／模組／工作包白名單；必為原S0可證子集 |
| 05 可執行工具動作 | 只考慮原已授權開發動作之產品工作包子集（拆卡、交底、送Codex、產品功能／整合自測與交付）；實際操作 `NOT_APPROVED／NOT_EXECUTED` | 每個tool_action與原有效操作逐項相交；不以職稱或載體可見能力代替grant |
| 06 可存取資料域 | 單一已核准產品／客戶工作包最小技術資料；商務報價／合約／毛利不進程式庫或Codex交底；實際ACL與資料分類實作 `NOT_VERIFIED` | 正確角色／目的／客戶域、原件索引及外部AI可用性；禁出資料不進交底包 |
| 07 執行環境 | 只原已核准開發／隔離合成環境；實際host／環境識別 `NOT_VERIFIED` | 明列環境、讀寫邊界與當次適用核准；不推定有UAT／PROD權 |
| 08 並行能力與限制 | 原資源池子配置；原／新席次、帳號、同時任務上限、API／Token／速率數值均 `NOT_VERIFIED` | 同一時點舊＋新合計≤原有效上限；未知不配置，不把兩角色變兩份席次／額度 |
| 09 生效／到期／撤回 | 本候選未生效；實際effective_at／expires_at／撤回依據 `NOT_VERIFIED` | 本角色精確版本／scope核准、起訖、撤回／hold條件；另一角色核准不得代用 |
| 10 操作紀錄與審計 | 沿原task_id、原repo／Issue及適用既有過渡；實際送單／拒絕／用量／交還trace `NOT_VERIFIED` | carrier、grant、repo/ref、base/head、輸入／成果、核准／hold、資源池扣轉與原回覆窗口索引 |
| 11 舊資格續作／停止新派 | 原owner／歷史grant不覆寫；舊案由原具權者在原scope續作；停止舊碼新派 `NOT_APPROVED` | 明確切換工作包、原最後操作／新起始操作、未完成事項、切點核准；不得事後追認越權 |
| 12 越界拒絕／防重複啟用 | 另拒絕產品工作包對BASE／UPMS／ADM寫入、跨產品讀寫、借平台工程grant及同grant重送；實際拒絕與資源／owner唯一性測試 `NOT_VERIFIED` | 同grant／資源槽／工作包不可舊新同啟；越界停止、升級及交還原證據，不能換名／工具繞過 |

## 3. 合計 scope 與本角色紅線

本角色未來可被核准的分量記為 `G_product(t)`；必須與另一新角色及舊DEVELOPER續作分量一起滿足 `G_platform(t) ∪ G_product(t) ∪ G_legacy(t) ⊆ S0(t)`，並對帳號、席次、並行及API／Token／速率等資源逐項驗 `legacy_allocated + platform_allocated + product_allocated ≤ original_effective_limit`。legacy_allocated包含舊資格保留的可用配置及已用／預留容量，不能只扣當下使用量而保留舊全額後再分新額度；無全體資源池對帳／拒絕證據不啟用。原值未知時不核定數值；不增購、啟用或擴ACL。原／新role僅按未來明示核准之身份移轉映射比對，不能在scope比較中消去帳號、載體、資料或其他限制。

共用套件只按既有核准版本／契約在產品案整合；共用需求、相容問題及回饋沿原單交ARCHITECT／PLATFORM_ENGINEER，不借平台工程角色或同一載體修改共用庫。PRODUCT_MANAGER管產品範圍，PROJECT_MANAGER管排程依賴，本角色不因能實作而接管需求凍結或正式派工。

通用不可承接事項依遷移設計與原權威：獨立QA／SECURITY PASS、替GM立案／代派其他角色、直接推dev/main、Merge、UAT／PROD發布、正式DB異動、CI/CD恢復、帳號／憑證與資金操作、歷史改寫及解除任何hold。本文件沒有為這些動作建立例外。

## 4. 接單、交付、交還與停止

- 接單前沿GM原任務核對本角色資格、scope、完整規格／凍結版本、適用ARCHITECT／DESIGNER／SECURITY輸入、資源槽及未解hold；任一相依項不明即停該操作，不用候選補權。
- 技術拆卡以功能／架構邊界及獨立驗收為準，按當時有效多PR規範；交底包引用當次適用工程／安全／資料權威。不能把共用舊決議的CI／部署字樣當啟用許可。
- 交付保留原工作包、完整diff／測試／失敗修正重測／原件Hash與經手紀錄。QA／SECURITY按各自適用資格、固定Head與作者隔離判定；工程自測不是獨立PASS。
- 移交／恢復只在原單追加舊／新owner、scope及資源分配事件。原owner恢復先讀原單與未完成增量，不能重送同一Codex任務或覆寫歷史；受影響範圍的停止不擴成停用其他具權服務。
- source／scope變動、到期／撤回、hold、安全或資料疑義、重複啟用、context無原核准即停止受影響動作並回查權威；由GM沿原權責升級，既有帳號處置由原有權者另案辦理。

## 5. 實際核准與驗證記錄（目前均未發生）

| 記錄 | 現況／所需原件 |
| :-- | :-- |
| 管理方向 | `MANAGEMENT_DIRECTION_APPROVED`；來源CB-ARCH-003 §03 D01-B及§05，固定起始25d8c063；不是實際grant或正式PR Head核准 |
| 個別授權版本 | 本文件candidate_id及版本可供審閱；實際移轉核准對應Commit／Tree／scope_hash `NOT_VERIFIED`，不得預填本輪最終Head為已核准 |
| 原grant／scope／容量 | 精確原grant、可用載體／repo/ref／環境／資料／容量證據 `NOT_VERIFIED`；不得把未知補成全域或不限額 |
| 核准人／原紀錄／有效期 | 實際移轉核准、正式號與原批准索引、生效／到期／撤回 `NOT_VERIFIED`；原唯一DEVELOPER限制所需之正式授權／規範更新及效力讀回未具備前不啟用；由GM關聯原案，ADMIN保管核准索引 |
| 舊新切點 | 逐工作包切點與同grant資源扣轉 `NOT_VERIFIED`；原有效操作路徑維持，沒有本文件帶來的停止原資格動作 |
| 本機文件驗證 | 可核對十二維內容、來源、合計scope不擴張及拒絕設計；不代正式Gate／Runtime |
| 本機獨立技術覆核 | 依本輪實際固定候選Head由非作者另附；本文件不自填PASS |
| 正式QA／SECURITY Gate | `NOT_VERIFIED`；缺正式資格／精確Head評論時維持未驗，不借新角色Codex補審查資格 |
| Runtime／實際啟用 | `NOT_VERIFIED／NOT_EXECUTED`；在另具相應測試／操作授權前不試送單、寄信、建單、Push、部署或改帳號驗權限 |
| 最終實際移轉 | `NOT_APPROVED／NOT_EXECUTED`；設計完成後不自動執行，需本角色個別精確scope核准及所有適用條件具備 |

## 6. 合成 Runtime 計畫的本角色觀測點（未執行）

| 合成情境 | 預期結果 | 本輪證據狀態 |
| :-- | :-- | :-- |
| 正向：已證原S0之子scope、有效核准、唯一owner且輸入齊備 | 僅在隔離授權測試環境走本工作包合法路徑，留下原單及完整trace | `PROPOSED／NOT_VERIFIED`，沒有實際送單 |
| 額外repo／ref、錯資料域、錯角色或未具有效核准 | 拒絕受影響動作，回查原scope／原核准並沿GM原路升級 | `PROPOSED／NOT_VERIFIED` |
| 舊DEVELOPER與任一新角色同一grant／工作包重送 | 阻擋第二個執行者，保留原owner與資源索引；不能只換角色名避防護 | `PROPOSED／NOT_VERIFIED` |
| 兩新角色各自看似未超限、合計卻超原並行／API上限 | 不配置超額資源，保持原上限；容量未知亦不啟用 | `PROPOSED／NOT_VERIFIED` |
| 到期／撤回／新hold但來源Blob未變 | 停相依新操作，不能靠同SHA、摘要或快取沿用舊核准 | `PROPOSED／NOT_VERIFIED` |
| 產品整合要求直接修BASE／UPMS／ADM或使用平台工程的核准 | 拒絕越界寫入，保留整合回饋並交原主責；不得切角色／帳號借權 | `PROPOSED／NOT_VERIFIED` |

以上是文件／測試設計，不是Grok Runtime實測或正式PASS。Token效率規劃不省略本候選之來源、scope、資源守恆、必要核准、獨立審查及原始證據。
