> **CB-ARCH-002 原紀錄銜接候選。** 下列GM核心single-writer不接管工程作者原repo證據責任；已適用DOC0077專案進行中狀態／四里程碑索引依 [共用契約§8.1](../00_CHARTER/V2_COMMON_CONTRACT.md) 及固定來源分流，不新增平行看板。未實際更動任何狀態或整合。

> **CB-ARCH-001｜制度候選，尚未生效。** V2只作 [角色與載體分離](../00_CHARTER/V2_COMMON_CONTRACT.md)、[跨系統契約](PRIVATE_COMPANY_HANDOFF.md) 與權限遷移候選；以下DEVELOPER專屬及GM single-writer不自動轉移。17份角色卡不建立17個Bot。

# AI 系統底層運作、記憶同步與工具權限規範 (AI_SYSTEM_OPS.md)

- **文件編號**：XK-GOV-002
- **層級**：L4（Grok 中樞與 GitHub 協作之技術運作規範）

---

## 一、 Grok 平台與多模型協作策略 (Execution Platform Strategy)

1. **主力中樞（Primary Engine）**：以 **Grok** 作為總經理（GM）與日常專業角色任務的核心執行平台，直接串接 GitHub 進行法典讀取與記憶寫回。
2. **跨模型交叉審查（Multi-Model Fallback & Cross-Review）**：
   - 遇到高複雜度架構疑難、或執行高風險專案之 `GATE 2` 獨立審查時，得按需接入異質模型（如 Claude / OpenAI / Gemini）執行交叉覆核，避免單一模型家族的盲點重疊。

---

## 二、 GitHub 持久化記憶與並發寫入規則 (GitHub Memory Sync)

GitHub 是企業的持久化記憶與版本紀錄庫，為避免多入口或跨對話寫入衝突，強制執行以下規則：

1. **單一寫入者原則（Single-Writer Principle）**：
   - 只有 **GROK GM** 擁有對 `xplore-kaleidoscope` 核心狀態區（`xplore-kaleidoscope/20_memory/01_COMPANY/`、`02_TASKS/`、`03_PROJECTS/`、`05_APPROVALS/`）的正式寫入權。
   - 私人管家（`personal-chief-of-staff`）僅能寫入 `xplore-kaleidoscope/20_memory/00_INBOX/pending/` 獨立檔案（檔名須含時間戳記），徹底避免檔案覆寫衝突。
2. **Commit Message 規範（`XK-DEC-0009` R9，2026-12-11 起統一）**：
   - 所有 Git Commit 一律採 Conventional Commits：`<type>(<scope>): <摘要>（<XS或XKS編號>）`，`type` 為 `feat`、`fix`、`docs`、`ci`、`chore`、`refactor`、`test`。
   - 範例：`docs(memory): record GitHub governance deliberation (XS-62)`、`feat(frontend): add RWD header (XKS-2026-0001)`
   - 舊格式 `[任務或專案編號][狀態] 簡明動作說明` 停用，不追溯改寫歷史；任務狀態改記於工單 YAML 與 PR 描述。
3. **三級寫入矩陣（`XK-DOC-0046 v1.12` §1.2）**：A 級 `20_memory/**` 授權直推 `main`；B 級 `confirmed` 規範與 `company-brain-docs` 一律 `doc/<XS或XKS編號>-<slug>` PR（覆核與核准格式見 `DOCUMENT_GOVERNANCE.md` §2）；C 級程式倉 PR 進 `dev`。重大裁示兩邊並記：`20_memory` 留討論過程，定案後經 PR 寫入 `xplore-kaleidoscope/10_decisions/XK-DEC-NNNN`。
4. **跨對話狀態恢復（Stateless Session Recovery）**：
   - Grok 每次開啟新對話時，禁止依賴對話歷史猜測進度，必須先讀取 `xplore-kaleidoscope/20_memory/01_COMPANY/operating-status.md` 與目標工單的 `working_memory_summary` 恢復上下文。

---

## 三、 工具權限最小化與實際授權邊界 (Least Privilege)

- **實體授權為準**：Grok Bot 實際能讀取與寫入哪些 Repository 與分支，嚴格以 GitHub App / Personal Access Token 實際配置之權限範圍為準，不得假設擁有未授權之操作能力。
- **環境隔離鐵律**：開發與測試指令僅限在隔離之本地或測試沙盒環境執行；任何涉及 Production 資料庫遷移或正式機部署之指令，一律交由人類董事長核准後執行。
- **Codex（`gpt-relay`）專屬授權（`DEC-2026-1211-04`，2026-12-11 董事長裁示）**：全公司僅工程開發部 `DEVELOPER`／`DEVELOPER_AGENT` 獲准串接使用 Codex，由 `DEVELOPER_AGENT` 自行拆卡、產出交底包並直接發送 Codex 任務；GROK GM 改為覆核與監督，不再代送。其餘 6 位法典按需員工（`SALES`、`DESIGN`、`ARCHITECT`、`QA`、`SECURITY`、`OPS`）與傳產客戶獵頭專員一律禁用 Codex。`DEVELOPER` 獨立透過 `gpt-relay` 送單之載體方案【待董事長核准後執行】。詳見 [`DEC-2026-1211-04`](https://github.com/xk2022/xplore-kaleidoscope/blob/main/20_memory/01_COMPANY/decisions/2026-12-11-developer-codex-direct-authority.md)。

---

## 四、 CB-ARCH-003 Token效率相容性規劃（未實作）

本節依CB-ARCH-003§12，在原有文書範圍內整理AI-OPT-001既有計畫與相容性，**不構成新增管理決議、正式治理規則或發布Gate**。AI_GOVERNANCE主責公司規劃、GM定資源與優先序；Alfred只協調私人側治理；QA負責後續品質回歸、SECURITY負責授權及資料隔離覆核。本節不調Prompt、Bot、模型、工具、帳號、排程或服務，也不執行Runtime／A/B。

### 4.1 十項規劃與不變的治理邊界

| 項目 | 沿用的最小設計／後續材料 | 必須維持的限制及待驗 |
| --- | --- | --- |
| 1 精簡常駐Prompt | 先盤點實際已安裝Prompt／loader，減少同版本重述、無關規則與非必要輸出；完整分析沿用AI-OPT-001 REPORT§2–3／§10 | 未取得安裝trace前不稱已證浪費；公司README、C0四核心、C1三入口與適用operating-status，以及私人四份mandatory按原規定完整讀。現行強制全文／固定策略附錄未依適用正式程序修訂前照行，不以本規劃省略。 |
| 2 K.L0–K.L4按需載入 | K.L0治理與啟動護欄；K.L1角色與路由索引；K.L2原任務當前工作集；K.L3任務Skill／專業規範；K.L4完整權威／原始證據。沿用REPORT§4 | K.L是知識路由名稱，不是測試發布L0–L4、任務T0–T4、C0–C4權威層級或五個新Gate。C1必要現況仍讀，C4仍為異常／配置／覆盤；必要全文不因層級延後。 |
| 3 完整契約衍生Runtime摘要 | 由17份完整角色契約及共用權威產生可再生、`derived=true`／`normative=false`的導覽投影；原16項逐項映射，固定來源id／path／version／Commit／Blob，沿用RUNTIME_CARD_STANDARD | 不建第二套正式角色契約、不創grant；內容已讀、授權有效與hold各自驗證。未經適用授權／效力與必要正文驗證，不可啟用；權限不明、重大決策、安全事件強制回查原權威。 |
| 4 最小角色喚醒 | 依原分類與交付物選唯一owner；已具獲權狀態與原證的查詢可零新增專才喚醒，沿用ROLE_WAKE_MATRIX／REPORT§6 | 不把所有查詢廣播給17角；資料缺失或需專業判斷仍找原owner。必要QA／SECURITY、合約、核准與安全升級不得因喚醒預算省略；不設硬人數上限。 |
| 5 Skill按需載入 | 依實際交付物選1–2份適用Skill及必要前置，沿原技能矩陣，跨階段由GM既定工作包銜接；沿用REPORT§5 | Skill不是工具權，舊角色名不授舊權；正式規定全文時仍全文。沒有切片先補治理文書，不借他角色工具或自開新技能服務。 |
| 6 SHA感知／增量讀取 | 既有來源指標記章節、Commit／Blob、效力、scope、內容可見性、核准及hold；僅重取有變及受影響部分；沿用Runtime標準§3 | 同Blob不證核准未撤回、hold未變或context仍可見。角色／域／目的／環境／owner變動、新session／截斷、來源衝突或可見性不明即失效並精準回查；Hash／TTL／loaded清單不代ACL或必要正文。 |
| 7 原工作紀錄增量更新 | 原task_id／原repo／原主Issue及既有摘要欄位保存base_revision、delta、游標、核准／hold與證據索引；沿用REPORT§7及本頁§二 | 不建第二套正式記憶／工單／看板，不改正式schema或狀態；GM核心single-writer不接管工程原證。並行revision失配先核對，摘要失效不刪Log、失敗→修正→重測、核准或歷史。 |
| 8 結構化角色交接 | 原任務／版本、唯一owner、目標、輸入／缺件、必交／驗收、資料與權限、核准／hold、delta／證據、下位owner與原回覆窗口；沿用REPORT§7 | 不貼整段聊天或逐跳重述；接手不授權，備援／恢復讀原單避免雙執行，重要節點回寫及原窗口整合一次。私人／公司／客戶／本業域各自隔離，私人模板只抽schema／合成例，不跨域帶實值。 |
| 9 Grok宿主能力查證計畫 | 有權管理者提供去敏產品／版本／interface、有效設定、對應官方功能及既有usage schema／完整性，沿用HOST_CAPABILITIES | Prompt Cache、上下文持久化、數值Token統計與模型選擇均NOT_VERIFIED；Git記憶非模型context、state token_risk非usage、此Codex環境非Grok宿主。namespace／Hash非cache ACL；隔離／保留未驗不送敏感內容。未索憑證、真聊天或新付費請求。 |
| 10 相同任務A/B方案 | A為實際且合規baseline，B只改載入／記憶／交接；相同任務／資料域／各角色有效model與工具profile，保留完整必要審核。沿用AB_TEST_PLAN及欄位草案 | Runtime run=0，實際節省率NOT_MEASURED／NOT_VERIFIED。逐case必交、正確性、引證及交接無新增失敗；若要統計品質不劣，先凍結rubric／Δ／樣本／CI。全任務含router／worker／reviewer／工具／失敗／重試／摘要／建置及記憶成本，缺usage用null，不拿bytes或字元充Tokens。 |

讀取／摘要／cache／轉述的預算只作軟提示；不能截斷紅線、核准、必要驗收或證據，不新建正式Registry、向量庫、RAG、輪詢服務或常駐Bot。現有正式規範若須改變，另走最小正式文件候選與適用生效程序；本節只保留提案，不授實作。

### 4.2 既有材料索引、可信度及後續前置

以下為AI-OPT-001既存**本機規劃附件**的固定SHA256，不是正式上游原件、Git Blob或本輪Head，也不聲稱遠端可讀。原計畫以公司25d8c063／PCS61a9c99／xplore d297802快照為基準；本輪最新上游效力與增量仍以 [既有來源登錄](../00_CHARTER/CB002_SOURCE_REGISTER.md) 及 [共用對齊](../05_DELIVERY_AND_QUALITY/CB002_SHARED_GOVERNANCE_ALIGNMENT.md) 為準。相同來源版本可沿用既有規劃，來源變更或缺附件只核對受影響部分，不重生另一套計畫。

| 本機材料 | SHA256 | 用途／證據界線 |
| --- | --- | --- |
| [AI-OPT-001/REPORT.md](/workspace/deliverables/AI-OPT-001/REPORT.md) | `7ffee5460784d53137eddb2c112db93ed924ca52080a13c274bd5e3e83269112` | 十項規劃、消耗／重複分析與限制 |
| [AI-OPT-001/RUNTIME_CARD_STANDARD.md](/workspace/deliverables/AI-OPT-001/RUNTIME_CARD_STANDARD.md) | `bdc633dfe3e8ee83af46c34199f93e573c145f876689c375632fdcb4b427bb0c` | 16項覆蓋及失效／隔離標準，非正式角色契約 |
| [AI-OPT-001/ROLE_WAKE_MATRIX.csv](/workspace/deliverables/AI-OPT-001/ROLE_WAKE_MATRIX.csv) | `c2407afce1b535af70c172c956532b0a014d59d2d9060578aca6f5268373e0c6` | 17角喚醒建議，非載體啟用或派工 |
| [AI-OPT-001/AB_TEST_PLAN.md](/workspace/deliverables/AI-OPT-001/AB_TEST_PLAN.md) | `b2d0bfbfd1cf896bc259def2f3b0db47445ceefddee9a3be02649258e44b7d12` | 待宿主／fixture／欄位凍結的試驗規格，未執行 |
| [AI-OPT-001/HOST_CAPABILITIES.md](/workspace/deliverables/AI-OPT-001/HOST_CAPABILITIES.md) | `42ad1856defc164ed562b062ab0825f854a9ed7b12a085455430b7d2ff590485` | 宿主四能力NOT_VERIFIED及最小去敏取證包 |
| [AI-OPT-001/SOURCE_REFS.json](/workspace/deliverables/AI-OPT-001/SOURCE_REFS.json) | `48c308e2ac383a3dc117e233fb44b016b5ea19c10ebfe73e6d0e687ce4ba83dc` | 舊計畫固定來源索引，非最新效力證明 |

原材料及其local設計peer結論可供本機審閱；未隨候選保存至適當持久媒介前，不能把上述`/workspace`連結當作跨環境／遠端證據。後續依既有授權保存原包與Hash，不用此索引自授遠端寫入或新增系統。本節已列本輪必要相容性邊界，不以附件不可取得停止無關已授權文書。

後續真正試驗前須具備宿主／有效profile與資料隔離證據、完整typed task／attempt／event／metric結構及合成fixtures、預先凍結coverage／品質與停止條件、適用獨立覆核資格，以及可證新增現金NT$0的既有額度；未知計費／需新付費就不啟動。context、cache與原記憶revision／reset分列，UNKNOWN不能互推；必要成本／事件不完整則節省率保持null，品質／安全退步即拒絕B。

本輪只完成相容性文件規劃；沒有Prompt變更、角色喚醒部署、Cache／模型切換、Runtime、A/B、新排程或服務。`token_plan=DOCUMENT_PLANNING_ONLY`、`host_capabilities=NOT_VERIFIED`、`actual_token_saving=NOT_MEASURED`，不是新的任務生命週期狀態、正式Gate或管理選擇題。
