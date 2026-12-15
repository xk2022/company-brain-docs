# 原工作紀錄增量記憶與交接候選

`derived=true / normative=false / activation_eligible=false`。本目錄是 AI-OPT-001 本機文書候選，不安裝 loader、不修改正式工單 schema、不建立第二套記憶庫、任務、看板或狀態機。完整原角色契約、正式規範、有效工具 scope、當次核准與原始證據仍是權威。固定基準為 `9304428d5d71dc64a44d06147c760a6032fbb8bf`／Tree `97c41c82d280601474b5255639937e2760a6cb80`。本輪 Runtime／工具操作／實際 Grok 用量均 `NOT_VERIFIED`，原因 `GROK_QUOTA_EXHAUSTED`。

## 1. 原紀錄與唯一寫入者

沿用 [共用契約§8–9](../../../00_CHARTER/V2_COMMON_CONTRACT.md)、[AI_SYSTEM_OPS§二／四](../../AI_SYSTEM_OPS.md) 與 [原摘要模板](../../../07_TEMPLATES/TASK_AND_WORK_ORDER.yaml)。`INCREMENTAL_RECORD.schema.json` 僅描述**提供給原獲權寫入者的衍生狀態變更包**；實際映射到原工單既有 `working_memory_summary`、原主 Issue 或原 repo 的既有紀錄／附件，不能憑本 schema 建新存放區或改欄位。

原 task_id、project/repo、原主追蹤 Issue、唯一 owner 及原回覆窗口必須相同。適用 DOC0077 且有過渡證據者，工程原始紀錄留原 repo／原主 Issue，總部只依原里程碑薄索引；未適用舊案續原方式，不由本案搬移。公司核心狀態／核准索引由**已有正式資格的 GM**單一寫入；工程作者依原 scope 留本案原證，不因 single-writer 被收回。此候選不授予任何人實際寫入權。

## 2. 最小更新程序

1. 讀原任務定位、最新 owner、原紀錄 revision、原 reply-window 與適用核准／hold 原件。沒有既有原案可核對時交 GM 查找，不自行配正式 XS/XKS 或重立案。
2. 以原紀錄原生版本（如 Issue 更新版本／原檔 Commit）作 `base_revision`，以上次已處理原證序列位置作 `cursor.from`。游標不是已讀全文、完整性或核准證據；需能在原紀錄核對區間與遺漏。沒有可驗原生版本時不盲寫，先由原獲權寫入者核對。
3. 只列自 base 起新增／更正的決策、交付、阻擋、核准／hold索引、下一步與證據；正常微小草稿不另抄一份日誌。重要決策、需交接受阻、成果交付／驗收依原制度回寫；核准只在真核准點記，沒有核准不能造一列 PASS。
4. 原寫入者以 compare-and-set 意義核對最新 revision、owner、來源及 cursor；一致才將 delta 映射到原欄位。失配保留原包，重讀競爭變更並生成有關聯的新包，不覆寫、不把舊摘要當最新，不啟動第二個 owner。
5. 成功後保留 `applied_revision_ref` 及原紀錄連結；仍由原窗口一次整合回報。不能回原對話時只留原獲權紀錄等待，不轉寄、不新開外部收件、不逐角發「收到」。本輪不執行這些寫入。

`delta_id`、`base_revision`、`cursor` 與 supersedes 連結只是既有紀錄附件的去重／審計欄位，不是新的正式事件總線。重送相同 delta 不重做、不重回覆。更正用明確 supersedes／原因連結，保留舊值與證明範圍。

## 3. 摘要內容與不變條件

摘要僅保留目前狀態說明、已完成、未完成、重要決策、下一步唯一 owner、相關原件及核准／hold索引。它不能改正式十二狀態名稱、標準或結案條件。所有 token／費用未知值為 `null`／`UNKNOWN`，不繼承舊模板示例的 0.00；實際 Grok 用量不是摘要長度或字元估算。

每個執行成果同時只有一名有效 owner。備援接手需原制度指定、有原角色／工具／資料資格，記原主責停止點、未完、已交付版本、核准／hold及原窗口；不能因 Bot 掉線或時間經過自動接手。原主責回復先讀原案，由 GM 記保留接手或交還；有效交還後另一方停止同範圍執行。QA／SECURITY仍需作者隔離與各自資格，交接不產生 grant。

語義摘要、過期或失效標記**永不刪除原 Log、失敗→修正→重測、原核准／撤回、hold、事件或原 reply-window 的一次回報義務**。原證留原獲權域；跨域只帶必要去敏索引。不能為省 token 壓成「完成」而失去失敗與缺證，不以新看板／Bot idle 蓋過原證。不在本案清 cache、操作宿主或聲稱已刪除所有副本。

## 4. 使用前有效性與失效

每次重用都要分別核對：內容版本、正式效力、實際 scope、核准／hold、新舊原紀錄 revision、當前 context 可見性。`loaded_sources`、Blob／Hash、TTL、cache-hit、模型自稱記得或同一聊天 UI **都不是內容仍在 context 的證據，也不是 ACL 或操作授權**。

以下事件使相依摘要／讀取收據失效：

- 同 Blob 但核准撤回／到期、hold 新增或無法查明；來源效力或適用範圍改變。
- 新 session、context 截斷／缺段、可見性未知；Git 記憶不等於模型上下文持久化。
- role、owner、目的、資料域、repo/ref、環境、工具／模型 profile 改變；來源更新或權威衝突。
- 權限不明、重大決策、安全事件，或原紀錄 revision／cursor 無法對上。

只停受影響動作，回查原權威／原核准／hold與原紀錄，重新取得必要正文並核對 scope；未受影響且已授權的文書繼續。新 session／冷啟動仍完整履行原 mandatory；不能以「只重取 changed Blob」跳過未在當前 context 的必要正文。已有有效同 context 正文且各維度無變時才可避免同一段重讀。read receipt 只陳述可驗的當次事實，不能自證效力。

## 5. 結構化交接

`HANDOFF.schema.json` 只收原案定位、交出／接收角色、唯一 owner、範圍／排除、必要輸入／缺件、必交／驗收、source-set、工具／資料 scope證據、核准／hold、delta與原證、下一步及原回覆窗口。只抽 schema／合成例，無真私人／客戶／本業值，不貼整段聊天。`from_role` 不能自行派 `to_role`；正式派工／owner 變更需 GM 原案紀錄。接收者先核對輸入與現有資格，缺權只代查整理或回原 Owner；不得借共用 Bot／Skill／工具連線跨角色操作。

## 6. 本機驗證界線

`SYNTHETIC_EXAMPLE.json` 純 schema 合成例，不是 GM 操作、核准、Issue 更新或 Grok 執行紀錄。schema validation／文件情境可記本機結果，Runtime、正式 Gate、宿主 scope、usage 分別未驗。這些候選若未通過適用生效程序，只能供審閱；不降低 U01–U07 或改成 READY。
