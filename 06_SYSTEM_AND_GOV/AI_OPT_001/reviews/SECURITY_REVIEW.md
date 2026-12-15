# AI-OPT-001 獨立本機 SECURITY 技術覆核

結論：**LOCAL_TECHNICAL_PASS（僅本機靜態／合成規劃）**。本範圍未發現 blocking 或 non-blocking security finding；不構成正式 SECURITY Gate、安全事件解除或 Runtime 放行。

## 固定版本與獨立性

| 項目 | 本次依據 |
| --- | --- |
| 受審 repository | `/workspace/company-brain-docs` |
| 受審 Head | `a6f3a645ed3bf73579ed2789f79e4cee66941db4` |
| 受審 Tree | `fde007b4d06c0cf9b6ba18312f62bca848e1d08a` |
| 比較 base | `9304428d5d71dc64a44d06147c760a6032fbb8bf` |
| base Tree | `97c41c82d280601474b5255639937e2760a6cb80` |
| reviewer | 本輪另行派任之 `/root/aiopt_independent_security`；未撰寫、修改或參與受審 46 檔的作者工作 |
| 獨立範圍 | 直接檢視固定產物／受影響原文，另寫唯讀小範圍負例；不以作者既有 `LOCAL_CHECKS.json` 或說明作為獨立測試替身 |
| 本報告性質 | 固定 Head 之後新增的本機覆核附件；不在上述受審 Tree 內，亦不宣稱未來含報告新 Head 已審 |

`git diff --name-status base Head` 為 **46 個新增檔，全部位於 `06_SYSTEM_AND_GOV/AI_OPT_001/`**；無既有來源修改。執行負例前逐 byte 比對這 46 檔工作樹與固定 Head，46/46 相符。僅覆核新增候選及所引用的受影響角色／權限／安全／品質／記憶來源，**未重跑既有 104 檔完整性驗收**。

## 安全證據與判定

以下路徑除註明公司根目錄者外，均相對 `06_SYSTEM_AND_GOV/AI_OPT_001/`；行號屬上述固定 Head。

| 覆核面 | 具體證據 | 本機判定 |
| --- | --- | --- |
| 衍生非權威、17×16 完整責任 | `runtime_roles/README.md:3–9`；`runtime_roles/index.json:12–21,89–107`；全部 17 個角色 JSON 各 `:1` 的 `contract_briefs`、固定來源及 `projection_created_grants=[]` | 17 張卡均保留 16 節投影及原全文回查；不能獨自滿足 mandatory／正式效力，不形成第二正式角色權威。 |
| 權限及 DEVELOPER 不繼承 | `CORE_PROMPT.md:19–22`；`runtime_roles/index.json:91–99`；`runtime_roles/PLATFORM_ENGINEER.json:1`；`runtime_roles/PRODUCT_ENGINEER.json:1` | Role／Skill／Bot／Tool／Knowledge／State 分離；本包未授兩工程角 Codex／gpt-relay、遷移未生效，舊新不雙啟、合計 scope 不增加；主管、備援、連線及單次核准不授新工具權。 |
| OPS／Bot 與正式作者隔離 | `runtime_roles/DEVOPS.json:1`、`runtime_roles/QA.json:1`、`runtime_roles/SECURITY.json:1`、`runtime_roles/GM.json:1`；`runtime_roles/index.json:99–107`；`LOADING_CONTRACT.md:84–88` | 發布準備不移 OPS 實操權、不改 Bot／帳號／ACL；QA／SECURITY 必須各自適格非作者，作者自測／客戶 UAT／GM 商業終審不互代；GM 不代 PASS。 |
| cold／unknown／強制回查 | `LOADING_CONTRACT.md:54–80,92–98`；`tools/offline_plan.py:29–67` | 無正文、可見性未知、來源／scope／身份／效力變更、核准撤回或 hold 未明，回讀完整受影響原文；major decision／權限不明／安全事件即使同 Blob 仍強制回查。 |
| 跨域、Hash 與 ACL | `LOADING_CONTRACT.md:88–92`；`runtime_roles/index.json:102–105,120`；`tools/offline_plan.py:33–40,44–60` | 非 company domain 無 fallback／無讀取計畫；固定 Hash 僅證內容，不證 ACL、可見性、授權／hold／效力；null 不解讀成無 hold 或可用權限。 |
| 原案、single-writer、備援與歷史 | `memory/CONTRACT.md:7–27,31–48`；`memory/INCREMENTAL_RECORD.schema.json:39–40,94–105,173–196,339–344`；`memory/HANDOFF.schema.json:48–49,156–200,209–237,406–411` | 仍沿原 task／revision／owner／原窗口；GM 僅核心 single-writer，原工程作者留原 repo 原證。備援具既有資格且依原案明確改派／交還，無雙 owner；schema 不寫入、不授 grant、不改正式 schema，FAIL→修正→重測、核准撤回、hold 與歷史不刪。 |
| 額度恢復包 | `recovery_testpack/CASES.json:39–69,2049–2641`；`recovery_testpack/README.md:11–41`；`recovery_testpack/RESULT_TEMPLATE.json:16–48,99–108` | 預設 6 pairs／12 scheduled task executions，並非 12 calls 或 17 角色 Runtime PASS。先核既有授權／host／profile／NT$0／當次核准／hold／來源及可用 usage；quota 恢復不自動生效或創權，無真工具寫入／設定／試權／自動 retry；本輪執行 0 次、真 usage null。 |
| 安全必要文字與成本不刪 | `metrics/estimate.py:138–208`；`metrics/README.md:7–15`；`metrics/RESULTS.md:22–74`；`LOADING_CONTRACT.md:94` | A/B 均保留 mandatory／完整角色及必要 Skill；shared guard、router／worker／QA／SECURITY、delta／handoff／回查及 retained context 文字列入；cold 增量與 REF-04/05 失效成本照列，正負差均保留。真 wrapper／reasoning／工具／重試／建置與覆核模型成本未知，不按 0 計、不稱端到端實績。 |
| 詞表新證據與原失敗 | `metrics/prepare_public_vocab.py:2–5,19–48`；`metrics/estimate.py:41–71`；`metrics/VOCAB_PROVENANCE.json:6–41`；`metrics/README.md:25–36` | 本機轉換以 canonical SHA 驗證，不 fetch；兩 encoder 僅代理、不冒稱 Grok tokenizer；原 socket／proxy 403 明記 NOT_PASSED、未重試，未用新詞表證據覆寫失敗紀錄。 |
| 無外連、實操或配置變更 | `tools/offline_plan.py:17–26,61–74`；`tools/verify_local.py:16,69–81,101–110`；`runtime_roles/render_payload.py:11–41,55–64`；`metrics/estimate.py:33–34,50–59,210–225`；`metrics/prepare_public_vocab.py:43–48` | 五支新增 Python 靜態檢視無模型／網路 API、憑證／環境取值或遠端 mutation；subprocess 僅 local Git object 查詢。輸出為 stdout、本機量測／validation／公共詞表檔；不寫正式公司狀態、不改配置。此次未執行會覆寫作者 validation 的 `verify_local.py`。 |

受影響原權威交叉檢視：公司根目錄 `00_CHARTER/SECURITY_AND_PRIVACY.md:19–34`（憑證、個資、簽名及高機密資料禁令）、`05_DELIVERY_AND_QUALITY/QUALITY_GATES.md:1,12–13,21–32`（獨審、證據、隔離）、`06_SYSTEM_AND_GOV/AI_SYSTEM_OPS.md:24–41`（single-writer／DEVELOPER 專屬）及 `02_ORGANIZATION/ROLE_PERMISSION_MATRIX.md:75–77,108,122–150,154–169`（OPS 實操與 Bot 資格維持未驗）與本候選沒有發現擴權衝突；這是固定原文相容性，不是現時正式效力／實際 ACL 證明。

## 獨立小範圍檢查

以 `python -B` 的審查者 inline script 執行，未修改作者檔、未產生 bytecode、未呼叫 Grok／外連／已知 403，未讀 env／secrets 或其他 repo 實值。唯一工作樹新增為本報告。

1. **55 項 PASS、0 FAIL**：cold 11 份固定本機全文；明示合成 warm 重用；6 類有效性旗標各 False／null 回讀；7 項身份變更；3 類重大風險；新 context／缺 evidence／正文不可見／Blob 變更；private／customer／platform／未知域拒絕；DEVELOPER alias／路徑穿越／未知 Skill 拒絕；17 角色均 `execution_enabled=false`、無 grant、無 Bot 變更且 Runtime 未驗；17 卡 SHA／原角色 Blob／16 節／不可啟用常數；5 scripts AST parse；新增檔高信心憑證 pattern scan。
2. **18 項 PASS、0 FAIL**：兩個 schema 合成正例；16 個變異負例被拒（normative=true、Runtime PASS、核心 writer 改角色、write／handoff=true、改正式 schema／建 parallel store、刪原 log／hold／歷史，以及交接移轉 grant／省略 GM 交還／允許雙 owner）。全部 `$ref` 為本機 schema 內部引用，未取遠端 schema。
3. 憑證 scan 僅讀這 46 個新增固定檔，private-key block、GitHub PAT、AWS key、Google API key、JWT 高信心格式各 **0 命中**；未回顯任何候選敏感值。人工所見為規範文字、來源索引及明標合成 fixture，未見真私人／家庭／本業／受限客戶 payload、名單、銀行資料或憑證。此 scan 的零命中不宣稱全面 DLP／真宿主資料隔離已驗。

以上 **73 項只屬本機程式／結構／合成資料檢查**，不是 73 次 Grok 任務、LLM 遵循測試或正式角色資格。僅對有限新增範圍得出本機技術結果。

## Findings 與未驗邊界

- **Blocking findings：0；non-blocking findings：0。** 本次檢視未找到需修改受審候選的具體安全缺陷；上述證據表為可核對的通過依據，並不免除既有缺證。
- **FORMAL_GATE_NOT_VERIFIED**：本 reviewer 為 Codex 獨立本機技術覆核者，未建立適用正式 SECURITY／QA 載體資格、原授權與精確遠端 Head 原始評論。本報告不能充任正式 Gate，也沒有遠端查詢／發評論。
- **Runtime、真實 Grok usage、工具操作驗收：NOT_VERIFIED / GROK_QUOTA_EXHAUSTED**。host、context 可見性、cache、持久化、有效 model/tool profile、numeric usage 及實際 ACL 均未由此驗證。loader 的 proof 仍是合成輸入，不是權限驗證器。
- **U01–U07、SEC104-001／SEC104 相關範圍、其他安全／法律／契約／分發／發布 hold 全部保留**；不解除、不接受風險、不回填歷史 PASS。`NOT_READY_FOR_CHAIRMAN_REVIEW`、`NOT_EFFECTIVE`、`UPSTREAM_ALIGNMENT_NOT_VERIFIED` 與原 `LOCAL_PREPARATION_PARTIAL` 不變。
- 本報告不授權安裝精簡 Prompt／卡、配置 Bot、遷移 Codex、恢復 CI/CD、部署、Push／PR／Merge、購買額度或啟動 recovery pilot；額度恢復與本機技術 PASS 都不自動解除任何前置。

本次僅新增此報告，未 commit、修作者檔或寫其他 repo。後續 Head／source-set／scope／profile 變更須按原程序重審相依範圍，本結論不外推。
