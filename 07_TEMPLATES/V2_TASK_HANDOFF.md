---
status: pending
candidate_id: CB-ARCH-001/TASK-HANDOFF
kind: document
title: V2任務交接欄位與接收驗證契約
version: 2.0-candidate
---

# V2任務交接欄位與接收驗證契約

本文件為完整欄位契約與合成範例，尚未正式生效；不是正式工單或核准紀錄。本案不於其他庫立單。正式任務沿用既有 `TASK_AND_WORK_ORDER.yaml` 格式；本補充只定義17角色交接內容，不新增狀態或自行改官方schema。欄位可映射至既有摘要／附件；工具無法表達時交GM受控索引，不擅改Runtime。

共用規則依 [V2共用契約](../00_CHARTER/V2_COMMON_CONTRACT.md)、[GM入口](../01_EXECUTIVE/TASK_INTAKE_GATE.md)、[共用生命週期](../05_DELIVERY_AND_QUALITY/PROJECT_AND_TASK_FLOW.md)；私人交接另依 [跨系統契約](../06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md)。

## 1. 接單欄位及拒收規則

| 欄位群 | 必填內容 | 驗證／拒收條件 |
|---|---|---|
| 識別與來源 | 原始來源ID、direct／secretary、真正發起人、來源索引、handoff_id；正式任務ID與專案ID由GM填 | 非GM編號、來源不可核對、外部線索冒充董事長交辦則退件 |
| 目標與範圍 | 可驗交付物、業務目的、In-Scope／Out-of-Scope、關聯任務及CR | 目標矛盾、模糊或凍結後私改範圍則退件 |
| 主責與覆核 | 唯一owner、獨立reviewer、角色與載體分列、正式派工來源、協作者 | 同一產出自寫自審、用共用帳號推導角色權、未正式派工則阻擋 |
| 輸入與依賴 | 凍結PRD／契約／設計版本、檔案及SHA、依賴ID與接收條件 | 前置未完成或版本不明則不得開始受影響工作 |
| 工具與資料 | 允許的工具／動作／repo-ref／帳號域、資料classification、最小必要檢核與禁止範圍 | 缺授權或敏感資料未檢核則BLOCKED；不得透過角色改名補權 |
| 時程與成本 | 期限及其依據、交付節點、現金與Token/API上限、實際成本證據 | 未知列UNKNOWN及補件者，不填假零成本／毛利；新增支出須核准 |
| 驗收與證據 | 需求ID對應、檢查方法、預期結果、原始Log／Hash／截圖或文件依據、未驗項 | 只有口頭完成、模擬冒充實測、缺Gate所需證據則不PASS |
| 核准與阻擋 | 必要核准類型、當次範圍、指定SHA／版本／環境、核准索引、既有hold及解除條件 | 缺核准留未核准；舊核准不可套新發布或新Head；hold未解不推進 |
| 回報與歸檔 | 原窗口、callback索引、狀態變更包、下一主責、產物儲存域 | 私人窗口改公司工單、多頭通知、敏資跨域複製則退回 |

缺件的回覆須明列缺哪個欄位、正式依據、補件責任與可繼續的無依賴工作；不因退件自行擴張owner範圍。ACK只表示收件，不表示立案、執行、驗收或發布完成。

## 2. 合成示例：商務需求轉PRD

以下識別全為文件模擬，不是真實工單／客戶；例子不允實際外寄、工具執行、他庫寫回或Runtime切換。

```yaml
candidate_case: SIM-CB-05
source:
  channel: direct
  requester: chairman
  source_record: simulation-only
  handoff_id: SIM-HANDOFF-05
  company_task_id: NOT_ALLOCATED_SIMULATION
  project_id: NOT_ALLOCATED_SIMULATION
objective: 將已整理的合成官網需求轉為可驗PRD候選
in_scope:
  - 整理需求ID、使用流程、範圍及驗收條件
  - 列出技術可行性待審項
out_of_scope:
  - 正式報價、外寄、簽約、建倉、程式開發或部署
owner_role: PRODUCT_MANAGER
executor_carrier: NOT_ASSIGNED_DOCUMENT_SIMULATION
collaborators:
  - SALES
  - ARCHITECT
  - DESIGNER
reviewer_requirement: 具有效授權且未參與撰寫的覆核者
input_contract:
  sales_evidence: synthetic-6plus3-summary-v1
  requirement_version: simulation-v1
  unresolved_input: 合成案例只驗文件路由，不假設客戶已確認
output_contract:
  - PRD需求ID、In-Scope與Out-of-Scope
  - 驗收對照與User Flow
  - ARCHITECT技術可行性PASS或待補充欄
  - GM凍結版本及證據索引要求
permissions:
  allowed: 文件內推演與既有治理來源唯讀比對
  forbidden: 真實工具送單、跨庫寫入、Bot與帳號變更
  codex_migration: NOT_GRANTED
budget:
  new_cash_ntd: 0
  model_subscription_allocation: UNKNOWN
acceptance:
  expected: SALES交訪談、PRODUCT_MANAGER主責PRD、ARCHITECT簽可行性、GM才凍結
  document_result: 角色交接與凍結門檻可追溯
  runtime_result: NOT_VERIFIED
approval:
  document_effective: NOT_APPROVED_FOR_EFFECT
  release: NOT_REQUESTED
  external_message: NOT_REQUESTED
return_contract:
  recipient: GM原派工窗口
  state_write: GM_ONLY_IF_FORMALLY_AUTHORIZED
  evidence_domain: company-governance-candidate
```

文件檢查可判此例的責任分離成立；正式QA／SECURITY需在有效工具與獨立授權下覆核指定Head。本例任何模擬欄位不得寫成Grok Runtime實測PASS。

## 3. 交付、退件、覆核與結案回報

交付包固定包含：原任務／handoff關聯、產物與版本／SHA、逐條需求對照、自測原始結果及Hash、風險與未驗、成本實據或UNKNOWN、適用核准及阻擋、下一主責。專業角色將包交GM，由GM依正式單一寫入者規則更新核心工單及看板。

退件包固定包含：缺陷ID、角色責任、文件／檔案位置、重現方法或條文依據、預期／實際結果、風險、修復接收條件；QA及SECURITY不直接代改原產出。返工與升級沿共用生命週期，不自創重試次數。

正式獨立PR覆核仍須使用 `Reviewer: ROLE｜<完整Head SHA>｜PASS/FAIL｜GATE2 隔離` 固定首行、附原始證據並保持角色與工具有效授權；Head變動即重審。子代理技術評閱只能標示非正式Gate，不可套上述格式冒認正式角色PASS。董事長精確Head核准、標準Merge及讀回證據各自留存，AI不能自行合併。

結案回報需區分「已交付文件候選」「正式驗收」「制度生效」「Runtime可用」；缺任何必要Gate時只回報完成範圍與未完成條件，不將ACCEPTED／CLOSED當作方便的文字結尾。

## 4. CB-ARCH-002按需欄位對照（不改Runtime schema）

原交接包可在既有摘要／附件記下：行為分類與既有授權索引；role、skill、bot／代理識別、tool動作／帳號域、knowledge來源與效力、state原單索引；證據的版本／環境／時間／證明範圍／缺資料或無權讀取；原單唯一owner、有效接手者、停止點、交還條件與單一回覆窗口。欄位只按當次工作必要附記，不新建六套登錄系統、不改官方schema、不批改歷史工單。

備援／恢復及重要節點回寫採 [共用契約§8–9](../00_CHARTER/V2_COMMON_CONTRACT.md)。接收方核對已有資料即可承接，禁止要求無關欄位或額外Gate；若欠的是既有必要授權／Gate證據，明列缺件和原責任人，不用「避免Gate」取消正式門檻。
