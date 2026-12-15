# AI-OPT-001 Runtime角色投影候選

本目錄是固定Company Brain候選 `9304428d5d71dc64a44d06147c760a6032fbb8bf`（Tree `97c41c82d280601474b5255639937e2760a6cb80`）完整17角色契約的衍生摘要及稽核索引。完整卡仍是 `02_ORGANIZATION/roles/<ROLE>.md`；均為 `pending`、`2.0-candidate`。本包不建立第二套正式角色契約、不配置或啟用Bot，也不新增工具權限。

每張 `<ROLE>.json` 含16條實質摘要（`contract_briefs["1".."16"]`），以及固定來源Commit／Tree／Blob、原candidate_id與version。`index.json.source_section_maps[ROLE]` 逐項記錄原16節標題、精確行號及anchor；與卡的來源path/blob共同解析，不能當作全文已載入證明。共有16節回查條件、來源集、三類行為、備援及資料安全護欄集中於 `index.json.runtime_shared_payload`，不在17卡重複制定。

原啟動、角色全文、附件及當次必要原文必讀要求完整保留。摘要只做導航；必要原文無權可取、未實讀、缺段或不在當前context時，停止相依操作並精準回查。相同SHA、Hash、TTL及載入清單不證內容仍在context、授權有效或hold已解。重大決策、權限不明、安全事件、來源／效力／owner／目的／資料域／環境變更或核准撤回到期均失效回查。完整禁止、核准、驗收與原始證據不能因Token軟預算被截斷。

`effective_authorization`、`content_loaded`與Runtime驗證各自獨立；`null`表示未知，不能讀成無hold、空權限或已授權。所有實際Grok用量、行為及工具操作驗收均為 `NOT_VERIFIED`，原因 `GROK_QUOTA_EXHAUSTED`；宿主與四項能力亦未驗。本機角色投影／格式化不宣稱Runtime測試、正式QA／SECURITY Gate、節省率達標或制度生效。U01–U07與既有事件／發布hold依原證據範圍保留。

## 可量測投影

`render_payload.py` 只讀本機候選與manifest，使用Python標準函式庫，不呼模型／網路／工具、不寫工作記憶、不安裝配置。它輸出 `measurement_only=true` 的JSON，卡保留source、16條摘要、性質與各類未驗標記，共有護欄一次送入；16節行號、逐卡SHA、未知Bot／帳號／scope細欄留稽核索引，不在投影中重複。正式原文與必要核准／hold補讀仍須另外計入，不能拿投影替代原mandatory。

```sh
python 06_SYSTEM_AND_GOV/AI_OPT_001/runtime_roles/render_payload.py --role PRODUCT_ENGINEER
python 06_SYSTEM_AND_GOV/AI_OPT_001/runtime_roles/render_payload.py --all
python 06_SYSTEM_AND_GOV/AI_OPT_001/runtime_roles/render_payload.py --all --component card
python 06_SYSTEM_AND_GOV/AI_OPT_001/runtime_roles/render_payload.py --component shared
```

`card`及`shared`單獨輸出僅供拆分估算，不是可執行封包；沒有第二個開關可以解除護欄或啟用載體。實際傳輸component為卡投影加共有護欄一次，再加當次必要原文、核准、hold與原工作記錄。冷啟動依原規範讀完整來源，不承諾必然減少用量；合成warm估算必須證明原mandatory已履行及正文當前可見性，不能假設未知宿主支援cache。

## 維護與覆核

原完整卡有變更時，僅由有權維護者對照影響節段更新投影、來源Blob、精確16節map及manifest，再做必要非作者品質／安全覆核。新投影版本不沿用舊Head結論。17張卡不代表17常駐Bot，也不把現有Codex子代理視為正式公司載體或正式Gate資格。歷史alias／工單Owner／操作授權、完整17角色責任與所有既有門檻均沿原來源。
