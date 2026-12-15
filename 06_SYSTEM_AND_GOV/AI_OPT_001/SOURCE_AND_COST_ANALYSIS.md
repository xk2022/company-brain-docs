---
candidate_id: AI-OPT-001/LOCAL-SOURCE-ANALYSIS
status: local_candidate
normative: false
basis_commit: 9304428d5d71dc64a44d06147c760a6032fbb8bf
---

# 載入與成本來源增量分析

本輪沿用既有唯讀 AI-OPT-001 盤點，將公司側設計落成本機候選；沒有重新盤查私人任務、實際 Bot Prompt 或整庫 104 檔。固定來源為 Company Brain 9304428d／Tree 97c41c82；這是內容基準，不證明候選已生效。原 V2 完整角色、17×16 契約、44 RACI、15 Skill、19 相容映射及 CB003 成果不修改。U01–U07 與原 FAIL／PASS／NOT_VERIFIED 保留。

| 成本來源與已知依據 | 本輪處理 | 不可推定的部分 |
| --- | --- | --- |
| README §3 的 README＋四份 C0＋三份 C1 mandatory；GM_SYSTEM_PROMPT 的策略附錄與工作記憶義務 | 精確白名單、冷啟動完整讀；核心短 Prompt 只作衍生導覽 | 不假設宿主實際已安裝哪份 Prompt，不把整個00_CHARTER當mandatory，不自行免除附錄 |
| README §2/§3、GM_OPERATING_MANUAL、EMPLOYEE_SKILL_MATRIX 已有單主責與1–2 Skill按需規則 | 本機路由表、17張導覽卡、15 Skill固定Blob與章節；必要獨立覆核另觸發 | 不設全17角色每次醒來的高成本baseline，不把C/I自動變成喚醒 |
| 完整17角色及共用權威已有重複責任／紅線敘述 | 可再生的短投影與16節索引；原完整文仍保留及按需／必讀回查 | 重複紅線並非都可刪，短卡不是另一套正式Authority或Acceptance |
| 同一原文在工具結果／交接／多輪可能重複 | 只有同一context可見且身份、scope、效力、核准、hold與revision證據完整時重用；不明就回原件 | Hash、TTL或loaded清單不證可見性；沒有實際read log，不稱已證浪費或cache命中 |
| 長篇聊天、重抄歷史、派工與回報 | 原任務revision＋delta＋證據游標、結構化handoff；原窗口整合回覆 | 不建立平行記憶庫／看板，不刪核准、失敗、重測、原始log或歷史owner |
| router、摘要、回寫、reviewer、返工、工具結果 | 估算分開記成本與未量項；必要QA／SECURITY不作可省對象 | 較少讀取不等於provider總input下降；仍在context的全文可能繼續被計費 |
| 私人管家及跨公司邊界 | 只沿舊盤點的治理路徑索引；Alfred／APEX／公司inbox／GM分離 | 不把私人內容或PCS V3全文搬入公司；V3原件未取得維持U01未驗 |

舊規劃原件為本機 `/workspace/deliverables/AI-OPT-001/` 的 REPORT、SOURCE_REFS、COMPANY_INVENTORY、PERSONAL_INVENTORY、XPLORE_GOVERNANCE 等；這些是先前時間點觀測，不稱本輪最新上游正式規範證明。新卡與路由索引另固定930來源；上游正式效力、角色工具scope與原hold仍由既有權威判定。本輪沒有遠端查詢、沒有重試已知403、沒有代GM正式配號。

## 可量測與待量測

1. 17完整卡與17衍生投影的文字／proxy token表面量：只證組件尺寸，不是端到端Grok節省。
2. 冷啟動合規包：完整mandatory與當角原文均保留，B加新索引／卡可能更大，負值照報。
3. 合成暖context重複工具讀取：固定明示的reference workload，按可證同context條件省重傳；不是已安裝A的觀測，也不是Grokcache或帳務輸入量。
4. 真實A/B：宿主、有效model、usage欄位、完整調用圖及工具／review／摘要／retry成本具備後才可比較；缺失值用null，不當0。沒有以字元÷4冒稱Tokens。

Grok宿主名稱／版本仍未知。Prompt Cache、context持久化、usage統計及模型選擇均未驗；額度耗盡期間實際Token、Runtime、工具操作驗收為 **NOT_VERIFIED／GROK_QUOTA_EXHAUSTED**。不得宣稱達成節省率。本機免費依賴安裝與離線運算不呼叫Grok，新增現金NT$0。
