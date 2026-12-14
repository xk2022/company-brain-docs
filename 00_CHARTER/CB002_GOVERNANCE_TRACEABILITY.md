---
status: pending
candidate_id: CB-ARCH-002/TRACEABILITY
kind: document
title: 管家V3.0要求治理追溯矩陣
version: 2.0-alignment-candidate
---

# Governance Traceability Matrix

G01–G13逐一對應本次交辦13點；本表是本機候選審閱證據，不是新營運看板或日常Gate。私人固定Commit `61a9c99f279882eee8c10d3a359fbd47a526294d`，各來源行號／Blob完整保存在 [機讀Ledger](CB002_PRIVATE_GOVERNANCE_SOURCES.json)。下列URL已固定Commit，不能自動追隨main。公司上位治理仍依 [本輪來源](CB002_SOURCE_REGISTER.md) 與既有DOCUMENT_GOVERNANCE。

本次未取得可固定SHA的V3.0完整已核准候選，來源狀態NOT_FOUND_IN_OBSERVED_REFS；下表document_result只驗公司候選已實作本次列明要求，不是證明與未取得V3原件完全相同或Runtime通過。G09/G11完整新增方向的直接依據為 [本次交辦需求](../07_TEMPLATES/CB002_REVIEW_REQUIREMENTS.md)，不虛配外部來源SHA。

| ID／要求 | 來源文件／固定SHA及效力 | 適用角色 | 實作位置及基線缺口對照 | 驗收證據／文件結果 | Runtime／來源缺證 |
| --- | --- | --- | --- | --- | --- |
| G01 單一權威來源 | [protocols/permission-matrix.md L3–11](https://github.com/xk2022/personal-chief-of-staff/blob/61a9c99f279882eee8c10d3a359fbd47a526294d/protocols/permission-matrix.md#L3)；Commit `61a9c99f279882eee8c10d3a359fbd47a526294d`；Blob `5cec101e146f830b0eebd41e49a2e66c7bc70b22`；私人現行正式原則；不凌駕公司權威 | 全17角色 | [V2_COMMON_CONTRACT.md §1](V2_COMMON_CONTRACT.md)；基線缺口：CB001已引用共用來源；應為13點新增集中追溯入口，保留既有正式/候選/歷史層次。 | [B01](CB002_ACCEPTANCE_RESULTS.md)；PASS（文件條文） | NOT_VERIFIED |
| G02 三級行為權限 | [protocols/permission-matrix.md L7–11](https://github.com/xk2022/personal-chief-of-staff/blob/61a9c99f279882eee8c10d3a359fbd47a526294d/protocols/permission-matrix.md#L7)；Commit `61a9c99f279882eee8c10d3a359fbd47a526294d`；Blob `5cec101e146f830b0eebd41e49a2e66c7bc70b22`；私人現行正式原則；不凌駕公司權威 | 全17角色 | [V2_COMMON_CONTRACT.md §6](V2_COMMON_CONTRACT.md)；基線缺口：CB001每卡有Authority/Approval/Prohibited；共用契約宜明示三類決策，不因核准而吞掉第三類的角色邊界。 | [B02](CB002_ACCEPTANCE_RESULTS.md)；PASS（文件條文） | NOT_VERIFIED |
| G03 既有授權內自主、不重複請示 | [chief-of-staff.md L51–55](https://github.com/xk2022/personal-chief-of-staff/blob/61a9c99f279882eee8c10d3a359fbd47a526294d/chief-of-staff.md#L51)；Commit `61a9c99f279882eee8c10d3a359fbd47a526294d`；Blob `03c3dd623a095cff65176201bf97b5cc7ebd99c4`；私人現行正式原則；不凌駕公司權威 | 全17角色／GM | [V2_COMMON_CONTRACT.md §6](V2_COMMON_CONTRACT.md)；基線缺口：CB001共用契約偏重缺權停止，應補正面自主執行及既核准不重問；不是擴張候選角色權。 | [B03](CB002_ACCEPTANCE_RESULTS.md)；PASS（文件條文） | NOT_VERIFIED |
| G04 單一對話整合回報 | [protocols/communication.md L63–75](https://github.com/xk2022/personal-chief-of-staff/blob/61a9c99f279882eee8c10d3a359fbd47a526294d/protocols/communication.md#L63)；Commit `61a9c99f279882eee8c10d3a359fbd47a526294d`；Blob `a042e7fe61354b5984ce56f090ce537ea8eb7e09`；私人現行正式原則；不凌駕公司權威 | GM／公司原窗口／QA／SECURITY | [V2_COMMON_CONTRACT.md §8](V2_COMMON_CONTRACT.md)；基線缺口：CB001已有原窗口一次回覆；補明無法回原對話時不擅換管道、指定接手後原單唯一回覆窗口。 | [B04](CB002_ACCEPTANCE_RESULTS.md)；PASS（文件條文） | NOT_VERIFIED |
| G05 重要節點回寫原始工作紀錄 | [protocols/communication.md L79–81](https://github.com/xk2022/personal-chief-of-staff/blob/61a9c99f279882eee8c10d3a359fbd47a526294d/protocols/communication.md#L79)；Commit `61a9c99f279882eee8c10d3a359fbd47a526294d`；Blob `a042e7fe61354b5984ce56f090ce537ea8eb7e09`；私人現行正式原則；不凌駕公司權威 | 全owner／GM | [V2_COMMON_CONTRACT.md §8、§8.1](V2_COMMON_CONTRACT.md)；基線缺口：CB001原紀錄回寫已有；需避免每次小步驟另建日誌成果副本或平行總覽，表明僅更新同一權威紀錄。 | [B05、B15](CB002_ACCEPTANCE_RESULTS.md)；PASS（文件條文） | NOT_VERIFIED |
| G06 單一任務、唯一執行主責 | [ROUTING.md L3–11](https://github.com/xk2022/personal-chief-of-staff/blob/61a9c99f279882eee8c10d3a359fbd47a526294d/ROUTING.md#L3)；Commit `61a9c99f279882eee8c10d3a359fbd47a526294d`；Blob `b9319148aba8d8b11a2c5208f4cdf2cf61b16914`；私人現行正式原則；不凌駕公司權威 | 全17角色／GM | [V2_COMMON_CONTRACT.md §9及ORG/RACI](V2_COMMON_CONTRACT.md)；基線缺口：CB00117角色與44RACI已具單主責；逐角色交叉驗收應檢查沒有循環請示、雙重派工或分拆製造重單。 | [B06](CB002_ACCEPTANCE_RESULTS.md)；PASS（文件條文） | NOT_VERIFIED |
| G07 備援接手及原主責恢復 | [protocols/communication.md L64–64](https://github.com/xk2022/personal-chief-of-staff/blob/61a9c99f279882eee8c10d3a359fbd47a526294d/protocols/communication.md#L64)；Commit `61a9c99f279882eee8c10d3a359fbd47a526294d`；Blob `a042e7fe61354b5984ce56f090ce537ea8eb7e09`；私人現行正式原則；不凌駕公司權威 | 全17角色／GM；跨系統原窗口 | [V2_COMMON_CONTRACT.md §9；各卡§11](V2_COMMON_CONTRACT.md)；基線缺口：CB001跨系統已有泛用備援引用，但17角色輸入/退件/備援/回報的統一handover/resume契約可再具體補齊；不需要指定每角色新Bot。 | [B07、B08](CB002_ACCEPTANCE_RESULTS.md)；PASS（文件條文） | NOT_VERIFIED |
| G08 證據來源與可信度判定 | [protocols/task-lifecycle.md L80–86](https://github.com/xk2022/personal-chief-of-staff/blob/61a9c99f279882eee8c10d3a359fbd47a526294d/protocols/task-lifecycle.md#L80)；Commit `61a9c99f279882eee8c10d3a359fbd47a526294d`；Blob `a99b2304dff7d2b7b7f2901f45fffecdb603ea8b`；私人現行正式原則；不凌駕公司權威 | 全17角色／QA／SECURITY／GM | [V2_COMMON_CONTRACT.md §8來源判定表](V2_COMMON_CONTRACT.md)；基線缺口：CB001已有版本/時間/環境回報，宜補來源類型、可證範圍及衝突裁定欄；不要自訂沒有來源的可信度分數。 | [B09](CB002_ACCEPTANCE_RESULTS.md)；PASS（文件條文） | NOT_VERIFIED |
| G09 Role/Skill/Bot/Tool/Knowledge/State分離 | [chief-of-staff.md L30–46](https://github.com/xk2022/personal-chief-of-staff/blob/61a9c99f279882eee8c10d3a359fbd47a526294d/chief-of-staff.md#L30)；Commit `61a9c99f279882eee8c10d3a359fbd47a526294d`；Blob `03c3dd623a095cff65176201bf97b5cc7ebd99c4`；私人現行正式原則；完整方向另依CB002需求 | 全17角色／AI_GOVERNANCE | [V2_COMMON_CONTRACT.md §7](V2_COMMON_CONTRACT.md)；基線缺口：CB001角色/Bot/Skill及工具大致分開；需最小新增六概念定義/單一責任/不得互推權限的表，標本次交辦候選而非來源已生效。 | [B10](CB002_ACCEPTANCE_RESULTS.md)；PASS（文件條文） | NOT_VERIFIED；V3完整原件未取得 |
| G10 跨系統資料隔離與正式交接 | [external-angel/business-interface.md L10–31](https://github.com/xk2022/personal-chief-of-staff/blob/61a9c99f279882eee8c10d3a359fbd47a526294d/external-angel/business-interface.md#L10)；Commit `61a9c99f279882eee8c10d3a359fbd47a526294d`；Blob `4e2fc58aba678a7995e3321ea2e5a416038438ec`；私人現行正式原則；不凌駕公司權威 | GM／SECURITY／交接窗口 | [../06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md §1–3、§6](../06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md)；基線缺口：CB001交接契約已具；追溯時只引用規則/去敏摘要及原始索引，不複製私人帳號、親友姓名、個人日期或領域細節。 | [B11](CB002_ACCEPTANCE_RESULTS.md)；PASS（文件條文） | NOT_VERIFIED |
| G11 Work Mode統一入口與操作權分離 | [ROUTING.md L3–11](https://github.com/xk2022/personal-chief-of-staff/blob/61a9c99f279882eee8c10d3a359fbd47a526294d/ROUTING.md#L3)；Commit `61a9c99f279882eee8c10d3a359fbd47a526294d`；Blob `b9319148aba8d8b11a2c5208f4cdf2cf61b16914`；私人現行正式原則；完整方向另依CB002需求 | GM／全公司執行角色／Alfred原入口 | [../06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md §4、§6](../06_SYSTEM_AND_GOV/PRIVATE_COMPANY_HANDOFF.md)；基線缺口：CB001已列WorkMode來源限制；補明模式方向與既有直接交辦/公司正式派工共存、未實際切Bot或操作ACL。 | [B12](CB002_ACCEPTANCE_RESULTS.md)；PASS（文件條文） | NOT_VERIFIED；V3完整原件未取得 |
| G12 避免重單、平行看板、不必要Gate | [ROUTING.md L3–11](https://github.com/xk2022/personal-chief-of-staff/blob/61a9c99f279882eee8c10d3a359fbd47a526294d/ROUTING.md#L3)；Commit `61a9c99f279882eee8c10d3a359fbd47a526294d`；Blob `b9319148aba8d8b11a2c5208f4cdf2cf61b16914`；私人現行正式原則；不凌駕公司權威 | GM／PROJECT_MANAGER／AI_GOVERNANCE | [V2_COMMON_CONTRACT.md §6、§8及§8.1；GM入口](V2_COMMON_CONTRACT.md)；基線缺口：CB001去重/無影子工單已有；本輪追溯/驗收矩陣是本機文件審閱證據，不是新增日常營運看板、輪詢排程或角色必經Gate。 | [B13、B15](CB002_ACCEPTANCE_RESULTS.md)；PASS（文件條文） | NOT_VERIFIED |
| G13 正式/候選/Runtime狀態分離 | [protocols/task-lifecycle.md L82–86](https://github.com/xk2022/personal-chief-of-staff/blob/61a9c99f279882eee8c10d3a359fbd47a526294d/protocols/task-lifecycle.md#L82)；Commit `61a9c99f279882eee8c10d3a359fbd47a526294d`；Blob `a99b2304dff7d2b7b7f2901f45fffecdb603ea8b`；私人現行正式原則；不凌駕公司權威 | 全17角色／QA／SECURITY／ADMIN | [CB002_SOURCE_REGISTER.md 狀態及缺口；COMMON§8](CB002_SOURCE_REGISTER.md)；基線缺口：CB001有分層與全Runtime NOT_VERIFIED；本輪正式獨立環境不符仍NOT_VERIFIED，獨立技術文件PASS不能自授正式Gate。 | [B14、B16](CB002_ACCEPTANCE_RESULTS.md)；PASS（文件條文） | NOT_VERIFIED；V3完整原件未取得 |

## 補充適用來源

- 公司單一主責、44RACI與權限矩陣不變；三類行為與T0–T4複雜度不混用。G06/G07由GM原單改派、獨立適格備援實作，不能以私人半天時限啟動公司自動接管。
- G05/G12另核對公司xplore `AGENTS.md@d29780231e9a497edd69f0d1bc73e33a69ed84bc` Blob `470848698de92354371e717c2dd5ec1648762de9` L30–33及DOC0077 Blob `93c78c090963802def516989c31e5a7a972e859b` L40–59；原repo／原主Issue、四里程碑與舊案過渡分開，不把每個草稿變成總部PR。
- G08比對版本、時間、環境、證明範圍；原始執行證據與權責核准來源分工，不自訂信心分數、不以看板凌駕原文。原紀錄缺資料與無權讀取分列，不寄信／建單／部署試權限。
- G13正式效力查核、文件行為測試、本機獨立覆核、公司正式Gate及Runtime各自記錄，無一可互代。正式環境及核准證據不足保留NOT_VERIFIED；本次禁止遠端寫入。

## 結論界限

13項均已落公司候選的集中共用契約與角色／交接接口；原無具體備援、正面自主、六分法及可信度判定的缺口以最小補段修復。這是文件覆蓋結論，最終以固定Head獨立重驗為準。未取得V3完整已核准原件的來源缺口保持未解，不用文件PASS補認V3正式一致性或Runtime。
