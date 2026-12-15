---
candidate_id: AI-OPT-001/LOCAL-QUOTA-EXHAUSTED
status: local_candidate
derived: true
normative: false
installed: false
activation_eligible: false
basis_commit: 9304428d5d71dc64a44d06147c760a6032fbb8bf
basis_tree: 97c41c82d280601474b5255639937e2760a6cb80
---

# AI-OPT-001 本機 Token 效率候選

此目錄是在 Grok 額度耗盡期間完成的離線工程候選。由930固定候選增量新增，沒有改寫原始角色、制度、歷史或證據。短卡與核心 Prompt 是完整原契約的衍生導覽，未安裝，也不構成第二套正式角色權威。原候選仍 NOT_READY_FOR_CHAIRMAN_REVIEW／NOT_EFFECTIVE；U01–U07與現行安全、法律、契約及發布hold均保留。

| 交付 | 位置與用途 |
| --- | --- |
| 成本來源與重複載入分析 | [SOURCE_AND_COST_ANALYSIS.md](SOURCE_AND_COST_ANALYSIS.md)，沿既有唯讀盤點作增量分析 |
| 精簡核心與按需載入 | [CORE_PROMPT.md](CORE_PROMPT.md)、[LOADING_CONTRACT.md](LOADING_CONTRACT.md)，冷／暖／未知與K.L0–K.L4；mandatory不省略 |
| 17衍生短卡與16契約映射 | [runtime_roles/](runtime_roles/)，角色本職與審計映射分離，按單一角色選用 |
| 最小角色路由與15 Skill | [ROUTING_AND_SKILLS.json](ROUTING_AND_SKILLS.json)，精確來源Blob／節段，控制面索引不可整包常駐 |
| 增量原工作記憶與交接 | [memory/CONTRACT.md](memory/CONTRACT.md)、兩份衍生JSON Schema與合成範例；不新建正式紀錄、狀態或編號 |
| 離線讀取原型 | [tools/offline_plan.py](tools/offline_plan.py)，僅輸出讀取計畫，不連模型或執行工具、不核發授權 |
| 可重現代理量測 | [metrics/](metrics/)，組件、合規cold、合成warm分開列；不當Grok用量 |
| 新增範圍驗證 | [validation/LOCAL_CHECKS.json](validation/LOCAL_CHECKS.json) 及獨立覆核引用；未重跑104檔驗收 |
| 額度恢復一次性測試包 | [recovery_testpack/README.md](recovery_testpack/README.md)，先過既有必要前置，再限定合成pilot；無自動retry |
| 獨立技術覆核 | [reviews/](reviews/)，以固定候選Head為準；不等於正式Gate資格與Head評論 |

## 可採用範圍

`CURRENT_COMPLIANT` 保留完整mandatory與當角原文；只研究不做無關全文讀取／喚醒、在可證相同context內不重複取同一內容、精確Skill及原紀錄delta。初次合規載入可能因新增短卡／檢查而增加成本，必須照報。單張短卡變小不證端到端節省。合成warm避免重傳不等於provider不再計費仍在context的原文。

`REPLACEMENT_EXPERIMENT_NOT_ADOPTED` 不具運作資格。若未來要替換現行啟動全文或固定策略附錄，必須依原正式修規／生效及載體程序；本輪不執行，也不把其假設收益混入合規成效。最低喚醒不能省略QA、SECURITY、必核事項、客戶UAT或原始證據；主管、協作者、共用Bot或Skill不授其他角色工具權。新工程角色Codex遷移未生效。

## 本機重現

在Repository根目錄執行（僅讀固定Git物件與新增JSON）：

```sh
python 06_SYSTEM_AND_GOV/AI_OPT_001/tools/verify_local.py
python 06_SYSTEM_AND_GOV/AI_OPT_001/tools/offline_plan.py 06_SYSTEM_AND_GOV/AI_OPT_001/validation/SYNTHETIC_REQUEST.json
```

驗證需要Python 3及jsonschema；代理量測另依metrics說明使用tiktoken0.12.0與已核對雜湊的cl100k_base詞表。套件／詞表不併入法典，不依賴Grok。缺工具時清楚報未估算，不用字元÷4填Token。腳本與合成fixture驗證資料結構與讀取決策，並沒有測試LLM的實際遵循行為、context可見性或工具ACL。

## 目前判定

| 類別 | 判定 |
| --- | --- |
| 管理方向 | MANAGEMENT_DIRECTION_APPROVED（既有12決議；不新增選擇題） |
| AI-OPT本機候選 | 僅限新增文件、原型、靜態量測、合成情境及本機獨立技術覆核 |
| 原CB003本機準備 | LOCAL_PREPARATION_PARTIAL（原補證範圍不變） |
| 上游完整對齊 | UPSTREAM_ALIGNMENT_NOT_VERIFIED；U01完整V3原件等缺證保留 |
| 正式Gate | FORMAL_GATE_NOT_VERIFIED；本機審查不替代正式資格與精確Head程序 |
| Grok實際Token、Runtime行為、工具操作 | NOT_VERIFIED；reason=GROK_QUOTA_EXHAUSTED，實際run數0、usage與節省率null |
| 宿主cache／context持久化／usage／model能力 | NOT_VERIFIED；宿主名稱與版本亦未知，不據一般供應商功能推定 |
| 正式發布 | NOT_READY_FOR_CHAIRMAN_REVIEW／NOT_EFFECTIVE |
| 持久化 | LOCAL_ONLY；未Push／開PR／Merge |

額度恢復只解除quota限制，不自動解除上游、資格、scope、發布或hold阻擋，不自動啟用短卡與Prompt。恢復包的合成文書可在取得適用宿主操作授權並具必要證據後執行；真實工具操作仍須原有效授權與個案前置，不用無害fixture成功代替。NT$0新增現金；未購買額度、呼叫Grok、改Bot／帳號／工具權、部署或恢復CI/CD。
