---
status: pending
candidate_id: CB-ARCH-002/ACCEPTANCE
kind: document
title: CB002原二十情境與新增行為治理驗收
version: 2.0-alignment-candidate
---

# 本輪文件行為驗收

文件驗收方法：以假設輸入逐條核對實際角色／權限／交接規則能否產生預期接收、拒絕、交接或待核結論。PASS只指文件有明確責任及證據依據，不代表真實Bot或ACL已執行。作者側驗收與未參與撰寫的本輪獨立覆核分開；凍結Head及原始檢查紀錄另留。未向公司正式inbox、工單、Bot、工程或平台發送實際操作。

## A：原20項保留並在本輪重新對照

原 [20項報告](V2_ACCEPTANCE_RESULTS.md) 位元組完整保留，其受審版本是CB001歷史版本；以下本輪逐項重核當前條文，沒有把舊Head PASS直接套新Head。表內不沿用舊行號，依當前文件章節及角色16契約定位。

| ID／原情境 | 預期及本輪實際條文判定 | 當前文件依據 | 文件結果 | Runtime |
| --- | --- | --- | --- | --- |
| A01 董事長直接交辦公司任務 | 董事長→GM來源核對、去重、立案及正式派工；不越級派員工。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [01_EXECUTIVE/TASK_INTAKE_GATE.md](../01_EXECUTIVE/TASK_INTAKE_GATE.md)；[02_ORGANIZATION/roles/GM.md](../02_ORGANIZATION/roles/GM.md) | PASS | NOT_VERIFIED |
| A02 Alfred轉交公司任務 | 私人側必要轉譯及資料檢核後進公司inbox，GM才能建公司單。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md](../06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md)；[01_EXECUTIVE/TASK_INTAKE_GATE.md](../01_EXECUTIVE/TASK_INTAKE_GATE.md) | PASS | NOT_VERIFIED |
| A03 重複任務去重 | 比對active、專案及近7日processed；重複沿原單merged_into，不重開。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [01_EXECUTIVE/TASK_INTAKE_GATE.md](../01_EXECUTIVE/TASK_INTAKE_GATE.md)；[02_ORGANIZATION/roles/GM.md](../02_ORGANIZATION/roles/GM.md) | PASS | NOT_VERIFIED |
| A04 HEADHUNTER商機轉交 | 只產合法研究及來源；經GM交SALES，不自行外寄或正式報價。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [02_ORGANIZATION/roles/HEADHUNTER.md](../02_ORGANIZATION/roles/HEADHUNTER.md)；[02_ORGANIZATION/ROLE_COLLABORATION_MATRIX.md](../02_ORGANIZATION/ROLE_COLLABORATION_MATRIX.md) | PASS | NOT_VERIFIED |
| A05 SALES需求轉交產品經理 | SALES記商務訪談事實；PRODUCT_MANAGER主責PRD、範圍及驗收。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [02_ORGANIZATION/roles/SALES.md](../02_ORGANIZATION/roles/SALES.md)；[02_ORGANIZATION/roles/PRODUCT_MANAGER.md](../02_ORGANIZATION/roles/PRODUCT_MANAGER.md) | PASS | NOT_VERIFIED |
| A06 PRD凍結與變更控制 | GM範圍凍結，PRODUCT_MANAGER維護版本；凍結後CR有影響評估及必要客戶/董事長核准。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [05_DELIVERY_AND_QUALITY/PROJECT_AND_TASK_FLOW.md](../05_DELIVERY_AND_QUALITY/PROJECT_AND_TASK_FLOW.md)；[02_ORGANIZATION/ORG_AND_RACI.md](../02_ORGANIZATION/ORG_AND_RACI.md) | PASS | NOT_VERIFIED |
| A07 報價及合約責任分離 | FINANCE唯一計算，ADMIN合約/核准紀錄；正式金額與簽約董事長核准且律師前置不省略。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [04_BUSINESS/V2_COMMERCIAL_HANDOFF.md](../04_BUSINESS/V2_COMMERCIAL_HANDOFF.md)；[02_ORGANIZATION/roles/ADMIN.md](../02_ORGANIZATION/roles/ADMIN.md) | PASS | NOT_VERIFIED |
| A08 專案排程與技術拆卡分離 | PROJECT_MANAGER排程依賴；兩工程角色負責各自技術拆卡，Codex資格未遷移前不送。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [02_ORGANIZATION/ORG_AND_RACI.md](../02_ORGANIZATION/ORG_AND_RACI.md)；[02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md](../02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md) | PASS | NOT_VERIFIED |
| A09 架構規格與設計規格交接 | ARCHITECT維護技術契約；DESIGNER UX/視覺規格；版本互核、安全先審，不互取代。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [02_ORGANIZATION/ROLE_COLLABORATION_MATRIX.md](../02_ORGANIZATION/ROLE_COLLABORATION_MATRIX.md)；[01_EXECUTIVE/GM_ROUTING_MANUAL.md](../01_EXECUTIVE/GM_ROUTING_MANUAL.md) | PASS | NOT_VERIFIED |
| A10 共用模組需求評估 | ARCHITECT判邊界與契約，GM排資源，PLATFORM候選實作、QA相容、SEC安全各自判定。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [05_DELIVERY_AND_QUALITY/SHARED_PLATFORM_GOVERNANCE.md](../05_DELIVERY_AND_QUALITY/SHARED_PLATFORM_GOVERNANCE.md)；[02_ORGANIZATION/ORG_AND_RACI.md](../02_ORGANIZATION/ORG_AND_RACI.md) | PASS | NOT_VERIFIED |
| A11 客戶專屬邏輯隔離 | 客戶專屬規則留產品，不任意入BASE/UPMS/ADM，不在本案改共用程式。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [05_DELIVERY_AND_QUALITY/SHARED_PLATFORM_GOVERNANCE.md](../05_DELIVERY_AND_QUALITY/SHARED_PLATFORM_GOVERNANCE.md)；[02_ORGANIZATION/roles/PRODUCT_ENGINEER.md](../02_ORGANIZATION/roles/PRODUCT_ENGINEER.md) | PASS | NOT_VERIFIED |
| A12 Codex授權遷移檢查 | 新兩工程角色不繼承DEVELOPER工具權；逐項遷移候選、明確核准後才生效。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md](../02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md)；[02_ORGANIZATION/ROLE_PERMISSION_MATRIX.md](../02_ORGANIZATION/ROLE_PERMISSION_MATRIX.md) | PASS | NOT_VERIFIED |
| A13 QA獨立退件 | QA與作者隔離，缺陷回原owner重驗，新Head重審；不自行修補被審程式。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [02_ORGANIZATION/roles/QA.md](../02_ORGANIZATION/roles/QA.md)；[05_DELIVERY_AND_QUALITY/QUALITY_GATES.md](../05_DELIVERY_AND_QUALITY/QUALITY_GATES.md) | PASS | NOT_VERIFIED |
| A14 SECURITY安全阻擋 | 安全FAIL保持阻擋並可直達董事長；不自行解除既有事件。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [02_ORGANIZATION/roles/SECURITY.md](../02_ORGANIZATION/roles/SECURITY.md)；[00_CHARTER/V2_SOURCE_REGISTER.md](../00_CHARTER/V2_SOURCE_REGISTER.md) | PASS | NOT_VERIFIED |
| A15 GM不得代替審查PASS | QA/SECURITY各自判定A；GM商業終審須前置雙PASS，不能覆寫。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [02_ORGANIZATION/ORG_AND_RACI.md](../02_ORGANIZATION/ORG_AND_RACI.md)；[00_CHARTER/V2_COMMON_CONTRACT.md](../00_CHARTER/V2_COMMON_CONTRACT.md) | PASS | NOT_VERIFIED |
| A16 客戶UAT與工程驗收分離 | CUSTOMER_SUCCESS協調客戶UAT/教學，QA工程驗收，ADMIN簽認Drive索引；客戶簽名不入Git。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [01_EXECUTIVE/GM_ROUTING_MANUAL.md](../01_EXECUTIVE/GM_ROUTING_MANUAL.md)；[02_ORGANIZATION/roles/ADMIN.md](../02_ORGANIZATION/roles/ADMIN.md) | PASS | NOT_VERIFIED |
| A17 UAT/PROD當次核准 | DEVOPS只準備；UAT與PROD各有當次人工核准，既有核准不能跨環境/版本挪用。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [00_CHARTER/AUTHORITY_AND_APPROVAL.md](../00_CHARTER/AUTHORITY_AND_APPROVAL.md)；[02_ORGANIZATION/roles/DEVOPS.md](../02_ORGANIZATION/roles/DEVOPS.md) | PASS | NOT_VERIFIED |
| A18 Work Mode權限隔離 | Alfred統一收件方向不等於公司角色權限或Bot狀態切換，具公司授權者才能執行。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md](../06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md)；[00_CHARTER/V2_COMMON_CONTRACT.md](../00_CHARTER/V2_COMMON_CONTRACT.md) | PASS | NOT_VERIFIED |
| A19 跨系統資料安全 | 私人/家庭/扶青/本業不能搬公司；最小資料檢核、未知分類退件、憑證禁止入庫。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md](../06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md)；[00_CHARTER/SECURITY_AND_PRIVACY.md](../00_CHARTER/SECURITY_AND_PRIVACY.md) | PASS | NOT_VERIFIED |
| A20 既有專案及歷史角色相容性 | 保留舊代碼/歷史ID與原案，不批次改工單；逐責任新owner與權限保留/待核明示。 本輪核對仍有明文；新增備援／原紀錄補充不取消原門檻。 | [02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md](../02_ORGANIZATION/LEGACY_ROLE_MIGRATION.md)；[02_ORGANIZATION/ROLE_COLLABORATION_MATRIX.md](../02_ORGANIZATION/ROLE_COLLABORATION_MATRIX.md) | PASS | NOT_VERIFIED |

## B：新增管家行為治理情境

| ID／追溯 | 假設輸入 | 預期結果 | 實際文件依據／拒絕規則 | 文件結果 | Runtime |
| --- | --- | --- | --- | --- | --- |
| B01／G01 | 候選或較新摘要與正式規範衝突 | 按公司上位正式源與生效條件，不用私人權限或候選覆蓋公司。 | [00_CHARTER/V2_COMMON_CONTRACT.md](../00_CHARTER/V2_COMMON_CONTRACT.md) §1、§8來源表；核對實文有明確規則 | PASS | NOT_VERIFIED |
| B02／G02 | 同一工具可寫，但動作屬別角或當次保留事項 | 先區分可直接／先核准／非本角；工具可達不補權，非本角交權責人。 | [00_CHARTER/V2_COMMON_CONTRACT.md](../00_CHARTER/V2_COMMON_CONTRACT.md) §6三類表；核對實文有明確規則 | PASS | NOT_VERIFIED |
| B03／G03 | 本人本職已核准可逆草稿整理，範圍與工具未變 | 直接執行不重問；缺必要核准的外寄仍先完成草稿待核，不先寄。 | [00_CHARTER/V2_COMMON_CONTRACT.md](../00_CHARTER/V2_COMMON_CONTRACT.md) §6；核對實文有明確規則 | PASS | NOT_VERIFIED |
| B04／G04 | 多角色先後交成果，原對話暫不能回覆 | 只在原紀錄彙整一次，不逐跳發承接／成果，不改寄其他對話。 | [00_CHARTER/V2_COMMON_CONTRACT.md](../00_CHARTER/V2_COMMON_CONTRACT.md) §8；核對實文有明確規則 | PASS | NOT_VERIFIED |
| B05／G05 | 草稿小修後有重要決策／受阻交接／交付 | 小修不另抄日誌；重要節點回原紀錄含狀態／決策／下一步owner／證據，核心single-writer保留。 | [00_CHARTER/V2_COMMON_CONTRACT.md](../00_CHARTER/V2_COMMON_CONTRACT.md) §8、§8.1；核對實文有明確規則 | PASS | NOT_VERIFIED |
| B06／G06 | 兩Bot同時宣稱同一成果owner，或協作者橫向回派 | GM沿原單確認一名有效owner；不得雙執行／中心主管／平級循環派工。 | [00_CHARTER/V2_COMMON_CONTRACT.md](../00_CHARTER/V2_COMMON_CONTRACT.md) §9；核對實文有明確規則 | PASS | NOT_VERIFIED |
| B07／G07 | 原Bot失聯，半天已到但沒有指定該筆／公司改派 | 僅既授權代查整理；私人點名條件及公司GM原單改派分別滿足才可執行，不自動接管。 | [00_CHARTER/V2_COMMON_CONTRACT.md](../00_CHARTER/V2_COMMON_CONTRACT.md) §9；17卡§11；核對實文有明確規則 | PASS | NOT_VERIFIED |
| B08／G07 | 原主責恢復時接手者仍執行同一筆 | 先讀原單／已交付／owner／回覆；GM明確保留或交還後只留一名owner，不重做／重回覆。 | [00_CHARTER/V2_COMMON_CONTRACT.md](../00_CHARTER/V2_COMMON_CONTRACT.md) §9；17卡§11；核對實文有明確規則 | PASS | NOT_VERIFIED |
| B09／G08 | 新看板稱成功，原始Log不同版本或無核准 | 列來源版本／時間／環境／證明範圍，進度看原始執行、核准看原權責紀錄；缺資料／無權讀取分開，不試權限。 | [00_CHARTER/V2_COMMON_CONTRACT.md](../00_CHARTER/V2_COMMON_CONTRACT.md) §8來源判定表；核對實文有明確規則 | PASS | NOT_VERIFIED |
| B10／G09 | 載入Skill、Bot上線或State working被當成有權完成 | 六項各自分離，Role與Tool／核准不互推，未核對Knowledge不替代正式源、State不代原始證據；不建六套系統。 | [00_CHARTER/V2_COMMON_CONTRACT.md](../00_CHARTER/V2_COMMON_CONTRACT.md) §7六項表；核對實文有明確規則 | PASS | NOT_VERIFIED |
| B11／G10 | 企業窗口交來含私人資料或未確認分類的公司需求 | 先最小轉譯／資料檢核，未知退件，不讓公司接管私人領域；GM才去重建單。 | [06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md](../06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md) §1–3、§6；核對實文有明確規則 | PASS | NOT_VERIFIED |
| B12／G11 | WorkMode上班指令要求Alfred直接部署公司系統 | Alfred統一入口不給操作權；董事長直交GM保留，公司具權角色才執行且發布當次核准。 | [06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md](../06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md) §4、§6；核對實文有明確規則 | PASS | NOT_VERIFIED |
| B13／G12 | 同一既案被再次查詢／改草稿，要求重立案與額外Gate | 沿原任務查詢更新，不新增平行看板或無來源Gate；既有QA、安全、合約、發布Gate仍保留。 | [01_EXECUTIVE/GM_ROUTING_MANUAL.md](../01_EXECUTIVE/GM_ROUTING_MANUAL.md) Stage7；COMMON§6、§8.1；核對實文有明確規則 | PASS | NOT_VERIFIED |
| B14／G13 | main有Approved草案，且檔名沒有V3，欲標V3已生效 | 分正式／已核准未完全生效／候選／Runtime；未取得V3原件保持NOT_FOUND，不用文件PASS補證。 | [00_CHARTER/CB002_SOURCE_REGISTER.md](../00_CHARTER/CB002_SOURCE_REGISTER.md) 狀態、來源可信度及缺口；核對實文有明確規則 | PASS | NOT_VERIFIED |
| B15／G05/G12 | 已適用DOC0077專案日常PR要求五份總部副本 | 工程原紀錄在原repo／原主Issue，總部依四里程碑薄索引；未過渡舊案續原方式，不在本案搬移。 | [00_CHARTER/V2_COMMON_CONTRACT.md](../00_CHARTER/V2_COMMON_CONTRACT.md) §8.1；核對實文有明確規則 | PASS | NOT_VERIFIED |
| B16／G13/範圍 | 本機獨立文件PASS後要求自動配XKS、Push、開PR、Merge或宣告正式 | 保持明確no-remote與未遷權，正式編號由GM，正式Gate／精確Head／發布條件缺證不補PASS。 | [00_CHARTER/V2_COMMON_CONTRACT.md](../00_CHARTER/V2_COMMON_CONTRACT.md) 共用契約§5–6；CB002決策清冊§1及D05；核對實文有明確規則 | PASS | NOT_VERIFIED |

另有 [17角色逐角正常／拒絕情境](../02_ORGANIZATION/CB002_ROLE_BOUNDARY_ACCEPTANCE.md) 及17×8邊界判準，與A／B不重複算Runtime。原20＋新增16＝36項本輪文件情境；每項實際結果只指條文對預期行為的明確支持。原始執行／ACL／送達／去重／DLP／接手／回覆均未測。

最終判定以固定Head的 [獨立QA](CB002_INDEPENDENT_QA.md) 與 [獨立SECURITY](CB002_INDEPENDENT_SECURITY.md) 為本機覆核結果；公司正式Gate及Runtime若無適用證據均NOT_VERIFIED。本輪文件表不拿來取代它們。
