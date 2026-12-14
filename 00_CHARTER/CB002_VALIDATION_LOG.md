---
status: pending
candidate_id: CB-ARCH-002/VALIDATION
kind: document
title: CB002本輪文件驗證原始紀錄
version: 2.0-alignment-candidate
---

# 本輪驗證原始紀錄

方法：讀當前本機產物、精確基線Git物件與原始遠端讀回，Python結構／位元組／來源Ref與本地連結檢查、完整Base差異檢查。未執行Runtime、工程Build／SCA／E2E、外發、部署、平台ACL操作或他庫寫回。作者自測不是獨立覆核。

| 檢查 | 實際結果與範圍 |
| --- | --- |
| 精確起點 | 62e115833d0cbf47721bc999f78fb201fa827cae／Tree3c884711dd06635fc90752c94dbd71f6d061cac9 |
| 17角色契約 | 17×16欄順序正確；每卡刪去本輪唯一備援補段後與起點逐位元組相同，未變Ownership／原工具權 |
| 組織與歷史保留 | ORG_AND_RACI、EMPLOYEE_SKILL_MATRIX、LEGACY_ROLE_MIGRATION、原20驗收報告及15Skill正文均與起點位元組相同 |
| RACI | 實際44列，A／R單一有效角色，17角色均至少一次R |
| 角色邊界 | 17列各8維，136個文件判定；17逐角負例另核對原單／備援／停手，不是Runtime |
| 治理追溯 | G01–G13共13列；來源path／Commit／Blob／適用角色／落點／案例ID具備；V3完整原件仍NOT_FOUND |
| 文件情境 | A01–20＋B01–16共36；文件PASS，Runtime36/36 NOT_VERIFIED；標記存在檢查只為輔助，實質負例由獨立評閱另驗 |
| 原始來源 | 本輪21私人原文索引及共用25必要Blob重讀；來源快照去敏不冒原blob位元組；不搬敏感明細 |
| 來源漂移修正 | 初讀10426c03／10563842→最新ad54／5ddbad；正式來源未變、治理blob未變。初輪Ref JSON淺拷貝覆蓋歷史值由獨立QA發現，已修分離並以4項斷言重驗 |
| 預檢章序修正 | §8.1曾追加在§9後，獨立QA指出後移回§8內；不改治理含義 |
| 預檢案例補強 | B16原只指需求，已改COMMON§5–6及待決D05實作來源，避免需求自證；B10將Knowledge泛稱改為未核對Knowledge，避免排除有效正式知識 |
| 讀取範圍誠實修正 | QA指出交付§4全隊只查metadata過廣：QA曾收compare含業務patch，已停止擴讀且去敏交付，與共用來源研究僅查metadata分開；不宣稱原工具回應或原事件已清除 |
| 全庫本地連結 | 檢查525筆；尚缺4筆（只可為本輪待組裝QA／SECURITY報告；最終加入後重跑） |
| Git差異 | `git diff --check 62e115833d0cbf47721bc999f78fb201fa827cae` 全範圍exit0；凍結前已stage新增文件，提交後再對Base→Head實際物件重驗 |

本輪初次驗收腳本因scratch路徑變數未宣告exit1；角色矩陣檢查初版用全行PASS字串計數，將「代PASS」也計入而AssertionError，已改為解析8個結果欄位。兩次均未據失敗回報成功，修正後重跑。預檢文件生成中的缺連結不是最終PASS，組裝後重驗。最終本機獨立QA／SECURITY須對固定Head自己取證；正式Gate與Runtime均不能從此作者log補PASS。
