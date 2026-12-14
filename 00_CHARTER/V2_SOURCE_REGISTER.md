---
status: pending
candidate_id: CB-ARCH-001/SOURCES
kind: document
title: V2 固定來源與效力登錄
version: 2.0-candidate
---

# 固定來源與效力登錄

查核時間：2026-12-14 UTC。GitHub connector唯讀取得下列main、適用PR及AGENTS。無原始憑證、客戶資料、識別欄位實值入本案；來源安全事件只記去敏索引。

## 公司法典基線

`xk2022/company-brain-docs` main Commit `3aaa89181347a59e90df83c40074af53b1327930`，真Tree `d687fac9b3dd083fdce524ab958453b0819f9028`。完整recursive tree 57 blobs，無AGENTS.md；本庫舊AGENTS已移為工程指標，不擅自新建覆蓋。57份原文由connector按固定Commit下載，逐blob hash與真Tree重建一致；在本機重建同SHA簽章commit並以shallow parent界線保留原作者簽章，不改寫遠端歷史。本機執行環境Git clone因proxy不可達，未用該失敗推認無權限。

本次CB-ARCH-001董事長交辦核准17角色方向及文件候選範圍；不等於精確候選Head合併、正式Bot或工具遷移授權。正式制度基線以固定main現行內容與上位來源為準。本分支修改均待生效，不以候選自授。

公司PR列表回傳32筆（未達100上限），唯一open PR32 Shared Foundation候選：Head `fd7ea86e02341647a01c6762d50e25440a2cedda`，Tree `3b327f091e43ef622b1381d6bd085871cf0c80e3`。PR與評論已讀；仍未合併，正式QA／Security因工具授權FAIL，不納入本案正式權限。與本案ENGINEERING_STANDARDS有交疊，後續保存／合併需重比對，不覆寫PR32。

已合併公司治理PR17（Git治理）、28（GM入口）、29（Stage0–6／角色守則）、30（DB/TLS）及24／25（QA強制產物／簽名Drive）由main內容保留。PR11／13的UAT憑證例外已被後續PR15撤回，不作現行授權。已合併狀態不掩蓋本文仍標pending或候選的內容；適用生效條件須另核。

## 效力分類規則

| 類別 | 本案判定 |
| --- | --- |
| 正式生效 | 已確認適用的confirmed規範、實際Merge／決議生效證據；相互衝突時按較高及較新權威，無法判定升級 |
| 已核准未完全生效／缺證 | 已核准方向但Merge、獨立覆核、讀回或整體啟用條件未具；明列缺項，不推定全部完成 |
| 候選 | open PR、publication_status candidate、Draft／pending、未啟用制度；不得覆蓋正式制度 |
| 待實測 | 文件推演或README規劃與Runtime／工程能力分開；沒有本次原始證據均NOT_VERIFIED／NOT_RUN |

以下兩節保存本次唯讀盤點摘要與精確SHA。引用固定Commit路徑，不自動追隨main的未來內容。

## 私人治理來源附錄

### Personal Chief of Staff 唯讀治理來源盤點

- 盤點日期：2026-12-14 UTC。
- Repository：`xk2022/personal-chief-of-staff`；default branch `main`。
- 固定 Commit SHA：`61a9c99f279882eee8c10d3a359fbd47a526294d`。
- Commit tree SHA：`b89247206b8c23e87aefd57405dd43531865f42a`。
- GitHub recursive tree endpoint 的頂層 `sha` 回傳 ref/commit SHA；本報告 tree 證據採 branch.commit.commit.tree.sha，避免誤用。
- AGENTS.md：recursive tree 完整（truncated=false）查無任何 AGENTS.md。
- 全部 PR 列表：`pulls?state=all&per_page=100`，回傳 24 筆、無 open PR，未達分頁上限。閉合未合併 #2/#10/#11/#12 不作制度授權來源。
- 未遠端寫入、未變更 Bot、帳號、排程、平台權限或公司工單。引用檔案唯讀快照位於 `/workspace/scratch/private-source/`，不是來源庫修改。

## 正式來源與狀態裁定

| 狀態 | 文件／依據 | 對 Company Brain 的適用方式 |
| --- | --- | --- |
| 正式生效 | README、ROUTING、chief-of-staff、共用 permission-matrix、task-lifecycle、communication；#21/#22/#23/#24 均已合併，以下條文優先 | 角色先於工具、核准與操作分離、已交辦／已執行／已驗收分開、公司獨立治理 |
| 正式生效 | identity.md、escalation.md 明載 v1.0 正式生效（2026-12-14 董事長核准） | 最高決策權為董事長；私人跨翼衝突由 Alfred 協調，不因此取得公司派工權 |
| 正式生效 | privacy-and-security、business-interface；#20 已合併；客戶資料例外 #4 已合併且 decision-log 記生效 | 三資料域、預設阻斷清單、帳號及儲存邊界保持 |
| 已核准文件、未證實整體 v2 啟用 | external-angel/governance/cross-system-protocol.md 標 Approved，但文件性質仍為正式制度草案；README 明示保留 v2 設計，不宣告 v2 上線 | 僅引用與正式共用矩陣／現行入口一致的獨立性及最小交換原則；不得據此啟用擬議目錄、Campaign、額外權限或 Gate |
| 候選／未核准 | external-angel/README 的「保留的黑天使 v2 設計草案」、external-angel/protocols/incident-response.md Draft、protocols/incident-response.md Draft、apex-v2-gate1-acceptance.md Draft/Pending Review | 不以檔案在 main 為由宣告生效；不以候選的新增權限、事件碼、Gate 覆蓋公司正式制度 |
| 待實測 | 共用矩陣「僅守則／流程限制（技術隔離未驗）」；#23/#24 說明送達、接手、技術去重及 Grok 實測未完成 | 只能記錄文件對齊；不得宣稱角色技術隔離、Bot 送達、Runtime 去重已驗證 |

### 近期適用 PR 固定證據

| PR | 結果 | Merge commit | Head commit |
| --- | --- | --- | --- |
| [#24](https://github.com/xk2022/personal-chief-of-staff/pull/24) docs: 整合原紀錄回寫、來源核對與指定備援 | merged 2026-12-14T11:36:22Z | `61a9c99f279882eee8c10d3a359fbd47a526294d` | `6e98b79b4f26869477a8230bfa8d0fbe269e7812` |
| [#23](https://github.com/xk2022/personal-chief-of-staff/pull/23) docs: 釐清私人管家分流、共用授權與原窗口回覆 | merged 2026-12-14T10:42:49Z | `fb026a467596cf5d642887d6bd199b234a60b1a2` | `98a66ed2e9b40d0f3649caa94b5937fd90b5f427` |
| [#22](https://github.com/xk2022/personal-chief-of-staff/pull/22) docs: 治理第二階段第 1 批——權限矩陣、任務生命週期、Agent 交接範本 | merged 2026-12-14T03:07:25Z | `4124569bb37ee625f7276e1904e9d8660fcc42f9` | `368e03d5901b214f03778c41e5ad60ef26b995d5` |
| [#21](https://github.com/xk2022/personal-chief-of-staff/pull/21) docs(chief-of-staff): 新增自主治理與授權執行章節 | merged 2026-12-14T03:06:56Z | `9a6b5743309a7e9ea6c6810939ef7893a1f6ec97` | `c084881ebf18befa887e612ffbe3ac994d58e0b8` |
| [#20](https://github.com/xk2022/personal-chief-of-staff/pull/20) docs: 採購紅線加註日常家庭採買基準、去識別化補定義前預設阻斷清單（審查第 1、2 項） | merged 2026-12-14T03:06:51Z | `97cc6cbf346fea1ee880ae6ab3ee320e7fc832f6` | `b829c2419912eaf16e0a293c1a825a4dc20b2558` |
| [#16](https://github.com/xk2022/personal-chief-of-staff/pull/16) docs: 統一 business-interface.md 稱呼為「企業介面窗口」 | merged 2026-12-14T03:06:31Z | `6d75a06dfa115225371d49f7fc4b5337908ae161` | `96d8ba2c081b84ddc00dcbb8f9c1748e9276faa0` |
| [#15](https://github.com/xk2022/personal-chief-of-staff/pull/15) docs: 明定首席管家跨工具權限與公司交接 | merged 2026-12-13T15:15:21Z | `df472414d5ddca82a2a833401ccf71b85dab2627` | `15519fe849c08f27b2e097348ed1f90c7a7728b2` |

PR body 中舊「待 merge」敘述與目前 merged_at 同時保留；以實際已合併狀態及固定 main 的現行條文裁定，不沿用過期草稿敘述。反之，主文仍標 Draft／README 明定未啟用的 v2 設計，不能僅憑 merged 推定整體正式啟用。

## 公司／私人交接契約必保留

1. 董事長可直接交辦公司 GM；私人來源指揮鏈不是公司內部指揮鏈。公司不屬私人幕僚下屬部門，私人側不得接管公司經營、指揮工程角色、代驗或代核准。
2. 私人側公司需求經 Alfred 協調、APEX 所屬企業介面窗口必要轉譯與資料檢核，依既有交接授權投遞 `xplore-kaleidoscope/20_memory/00_INBOX/pending/`。收件是公司既有 `TASK_INTAKE_GATE`，`company-brain-docs` 為法典庫，不是收件匣。
3. GM 才執行去重、公司編號、立案、正式派工。私人側投遞不等於公司已接收／立案／執行；不直接建立或修改公司工單。
4. 交接不代表授權，接收不代表核准；主管、共用連線、單次核准不會自動取得角色操作權。私人公司個別改派必須同時有當次範圍、公司角色授權及工具操作權，不形成永久通用例外。
5. 回報保留原窗口：使用者最初找的 Bot 於原交辦對話彙整，同一結果一次；中間 Bot 不重述。公司 QA 在原公司工單回報一次，企業介面只轉述獲准結論。正常待公司簽核只記工單；需使用者決策或承諾時間可能失守才提前通知。
6. 原 Bot 不可用時，備援僅在既有授權內代查整理；半天未回且使用者點名特定一筆後才移交該筆執行。沿原工單記接手者與單一窗口，不因時限自動接管、不重開重派。原 Bot 恢復先讀原紀錄。
7. 重要決策、受阻交接、成果交付或驗收時，主責更新獲准原工單／索引：目前狀態、已定決策、下一步與主責、證據連結。公司動態工單由具權公司角色更新，原始工程證據留各案 repo，總部僅收摘要及索引。
8. 進度比對原始執行證據的版本、環境與時間；核准／正式驗收比對權責紀錄。來源落差列明版本、時間、環境與證明範圍；無證據標待驗，不用快照取代原始證據／正式核准、不重派。
9. 私人 Task ID 為中文單字格式，只適用私人系統；公司沿用公司既有工單編號，不能為對齊而批次改寫歷史。

## Work Mode／管家 V3.0 證據界限

固定 main 中未找到名為 Work Mode／V3.0 的正式治理段落。已確認的是：

- `protocols/communication.md` v0.7 規範「董事長上班了／下班了」的 Icon 色彩切換；它不能證明公司角色權限有任何切換。
- `chief-of-staff.md` 明定角色先於工具、工具／帳號更換不自動移轉權限。
- `protocols/permission-matrix.md` 明定公司事項由具公司授權角色依公司程序執行。

因此本次「Alfred 統一接收指令，由具公司授權角色執行」可依 CB-ARCH-001 第 7 節作已核准方向的制度對齊候選；須明列來源是本次董事長指示，不能虛稱私人 repo 已完成 V3.0 切換或 Runtime 實測。既有多 Bot 與 icon 狀態本次不實際修改。

## 資料安全條件

- Personal、本業、XK SYSTEM 三資料域隔離；董事長兼任不同身份不構成資料跨域授權。
- 私人、家庭、扶青使用既有私人帳號（識別實值不帶入公司候選）；公司已指定工作使用 `system.xk2022`；不得為取得資料擅自切換帳號、改登入、改憑證或分享設定。
- 個人／家庭／健康／財務識別資料、本業資產不得進公司 repo。欄位正式定義前預設阻斷：本人及親友真名、地址／地標、醫療院所／日期、精確金額、本業專有名詞。不確定先遮蔽並回報。
- XK 自有客戶真名、專案名與金額之例外僅適用公司自有私有 repo；不放寬本業 Air-Gap，不放寬憑證禁止入庫。
- 帳密、UAT／測試憑證、token、金鑰不得進任何 Git repo。公司限制分享的 Drive 只留索引，不能把私人 Drive 當公司原始證據空間。
- 共用連線目前不能依助理細分；矩陣只是守則／流程限制（技術隔離未驗）。不能宣稱個別角色技術唯讀；不以試寄郵件、改排程、建單、部署來測權限。
- 發現疑似污染先停止受影響資料處理，保留最小證據並交資料域正式權責人；不能以本次公司組織重構宣告既有事件解除或安全限制取消。

## 來源差異及未決事項

| 差異 | 裁定 |
| --- | --- |
| logs/decision-log 有舊「PR未merge」；pending-items 有舊 GM SOP、優先順序待核描述 | 這些是歷史／摘要入口；以最新正式規範、公司權威及 PR 實際合併狀態裁定，禁止自行改唯讀來源 |
| privacy-and-security 舊句「進入 company-brain-docs」 | 依更具體且較新的共用 permission-matrix 與 business-interface，只把法典庫當制度來源，任務投正式待處理收件匣 |
| external-angel/governance 文件含擬議 interface/departments/templates 路徑 | 固定 tree 未提供全部擬議檔案；日常引用現行 business-interface.md，不當作已建成介面 |
| Approved 標籤與 v2 設計未啟用聲明並存 | 明列已核准文件／未證實整體啟用，不能以候選覆蓋正式共用規範 |
| Runtime、資料隔離、送達及去重能力 | NOT_VERIFIED；文件模擬不是 Grok Runtime 測試 |

## 已讀文件 Blob 證據

以下全部固定同一 commit，URL 可將路徑接至 `https://github.com/xk2022/personal-chief-of-staff/blob/61a9c99f279882eee8c10d3a359fbd47a526294d/`。

| 路徑 | Blob SHA |
| --- | --- |
| `README.md` | `d2e8a1e1c67e923aa7d792682f7d2739293f2394` |
| `ROUTING.md` | `b9319148aba8d8b11a2c5208f4cdf2cf61b16914` |
| `chief-of-staff.md` | `03c3dd623a095cff65176201bf97b5cc7ebd99c4` |
| `protocols/permission-matrix.md` | `5cec101e146f830b0eebd41e49a2e66c7bc70b22` |
| `protocols/privacy-and-security.md` | `e607c160d0a0b8cffed21bef7b260f4a6ce1fbb1` |
| `protocols/task-lifecycle.md` | `a99b2304dff7d2b7b7f2901f45fffecdb603ea8b` |
| `protocols/communication.md` | `a042e7fe61354b5984ce56f090ce537ea8eb7e09` |
| `protocols/escalation.md` | `c42ea4dce8387e7441d6d8294f753e31b9be739d` |
| `protocols/identity.md` | `5bde47e14ce88f491a3af3d1d8ec055a70646b9c` |
| `external-angel/business-interface.md` | `4e2fc58aba678a7995e3321ea2e5a416038438ec` |
| `external-angel/README.md` | `b3e6ebf2f0f9918c07180fcb739b21ed415ac7a1` |
| `external-angel/governance/cross-system-protocol.md` | `928f02206cfdad51cbdf8741233369c5197b7d45` |
| `external-angel/governance/security-and-privacy.md` | `d1ea17108eb589a7d2c110453905c1a083a70de6` |
| `external-angel/governance/responsibility-matrix.md` | `2b403280ae8115342693699e556936149af59d9d` |
| `logs/decision-log.md` | `1518a6303d4e36c3789c394512abb6d6db0bd7b3` |
| `external-angel/audits/apex-v2-gate1-acceptance.md` | `f796978dc07cf98f6eaf8d9248abba80766721df` |
| `external-angel/protocols/incident-response.md` | `e91f5f0db90b452ca6912bea178d501b18bbe1a6` |
| `protocols/incident-response.md` | `977476213104a5c3260b12bbc3a98e13c093997e` |
| `state/bots/README.md` | `5d7426b19f09c19e0fb8540cf49124970bc18ee3` |
| `logs/pending-items.md` | `1085c424afa567214861e425a0da5d05b782cf51` |
| `logs/daily/2026-12-14.md` | `de035bd8ef45fdff239215d616097166a07c656a` |


## 共用平台治理來源附錄

### 共用平台與治理來源盤點

查核日期：2026-12-14 UTC。執行者：platform_governance（唯讀來源研究；不是公司正式 QA／SECURITY 簽核）。本報告未執行程式、Build、CI、部署、憑證操作或遠端異動。原文快照暫存於 scratch/platform-sources，僅供主代理對照；不得連同敏感來源全文批次推送公司腦庫。

## 1. 固定來源

| Repository/ref | Commit SHA | Commit metadata 的 Tree SHA | 用途 |
| --- | --- | --- | --- |
| xk2022/xplore-kaleidoscope main | d29780231e9a497edd69f0d1bc73e33a69ed84bc | 248bdf29d73420d91c006745cc94e3d6c817eee6 | 公司正式治理 SSOT |
| xk2022/xk-base main | 0ad3599daea29bba2dcc1a2bfb3ef1e993ff9092 | 066d731d51b3da66b23a3a080d71c50103090cc1 | 正式文件入口；不能據 main README-only 推定無工程 |
| xk2022/xk-upms main | 012c17ae72061b51bc6af3e9dce2df8792db4244 | 6429702e1da9557f670d8b7e36691c5bd0dd9c88 | 同上 |
| xk2022/xk-adm main | 5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a | fd6e8b8e280b0526cf7f0bf1100b39c1399e9529 | 同上 |
| xk-base dev | fae0903732a39b7275b1ad4b39cea6380ac732aa | 本次未獨立核對 commit metadata tree | 工程 README／AGENTS，非正式發布 |
| xk-upms dev | 87ecc19f200ea1bde366edf3680e0dd42cd63e8a | 同上 | 架構規劃，不能代表全部現役候選 |
| xk-upms fix/SM-004C-upms-security | 91dcb1a8a94c92a36320443705f6ab337af3a128 | 同上 | 現役安全阻擋候選 README／安全公告報告 |
| xk-adm dev | f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded | 同上 | 已整合但仍含候選／歷史描述的工程入口 |

注意：GitHub connector 的 git/trees/{commit} 回傳頂層 sha 可等於請求 commit，不能當成真 root tree。本表真 Tree 僅由 branches/main 的 commit.commit.tree.sha 取得。固定 blob URL 模式： https://github.com/xk2022/REPO/blob/COMMIT/PATH 。

三共用庫 open PR 列表各為 []（查核時點，非證明沒有保存分支）。三庫分支列表分別16／10／9，包含dev、release/dev與歷史／現役工作分支。未修改任何分支或其他庫。

## 2. 正式權威、保存與發布規範

全部下列路徑以 xplore main 上述 SHA 固定：

| 路徑／識別 | 本次讀取結論／落文約束 |
| --- | --- |
| AGENTS.md（XK-DOC-0017 v1.7）§1–3 | xplore為唯一正式公司及工程SSOT；只動授權範圍；組織文件屬B級；保留品質、安全及發布hold。不能用本次重組替代現行授權。 |
| AI_RULES.md v1.1 | 授權不等於完成，未測不標PASS；私有工程資料不能公開；現行工程規範優先。 |
| 00_governance/repository-authority-split.md（XK-DOC-0070 v1.0）§1–4 | company-brain：AI團隊派工／角色／日常SOP；xplore：所有開發準則及公司規範。衝突以xplore confirmed及後決議優先。存放分工不新增合併／發布權。 |
| 06_engineering/development-workflow.md（XK-DOC-0046 v1.12）§1.2 | company-brain全庫B級；doc/<XS或XKS編號>-<slug> → PR → main；董事長精確Head核准後標準Merge Commit；AI不得自行合併。既有追認直推不是永久例外。 |
| 同檔§1.3 | 正式獨立覆核固定首行 Reviewer: ROLE｜完整Head SHA｜PASS/FAIL｜GATE2 隔離；Head變動失效；董事長 CHAIRMAN-APPROVED <SHA>。不能由起草者代替獨立角色。 |
| 同檔§3／3.1 | 授權範圍工作分支安全Commit／Push持續授權；WIP／FAIL／BLOCKED也要安全保存讀回SHA／Tree。有效未變外部基線沿用；未知保持UNKNOWN，具體阻擋精確列出，不擅改整合設定。company-brain自身基線不得由主庫移植。 |
| 同檔§1.1、§4.1 | Required Checks未知不能推定不存在；平台保護或有限已驗補償分別驗收；十三控制不能冒稱原生保護。公司文件候選不跑非必要CI，更不等於產品L3/L4。 |
| 同檔§2、§4.2–4.3 | 所有release晉升／CI/CD／套件／部署另需環境授權；UAT／PROD分別當次人工核准；日常保存或DEV不能推定發布。PASS_LOCAL、CI_PASS、L3_PASS、L4_PASS、RELEASED語意分開。 |
| 同檔§1.6 | Stage3先開／沿用真正專案repo，再搬PRD／架構／API／DB至docs，總部留索引；商務報價／成本／合約／審批留總部，最後工程師對真實repo拆卡。 |
| 00_governance/security-policy.md（XK-DOC-0023 v1.0）§1–3 | 零憑證／Token／金鑰（UAT亦同）、銀行帳號及姓名以外個資入庫；客戶名／專案名／金額僅私有庫例外；內部成本／底價不得對外。範例用合成資料。事件不能只刪文字，按類型通報與處置。 |
| 06_engineering/testing-and-release.md | 品質門檻保留；其歷史版本引用不覆蓋0046現行正式規則。 |

### 正式生效實證與殘留metadata

- V9：PR43 merged=true，Head 2f37b55a99b8e44ba7fed95023170b76a64cc59d，Merge c6663118ad290793cbd19b3cb00167610b852b21，merged_at 2026-12-08T06:42:39Z。0046／AGENTS均明載正式生效。PR44補標準Merge策略，Head cddb20ae3ef99961f18c627c7dfda0d08af1e83a，Merge 24e00d84372678f83a6c70a3e1c73d82dc3f4cd9，merged_at 2026-12-08T07:33:55Z。
- Git治理DEC0009：PR52 merged=true，Head e8c30bdd0c8042a0970998ffbd616f010698a9a2，Merge 80a68f60ecdb5c2a1a0ea249357c5e695458e8fb，merged_at 2026-12-11T15:05:00Z；QA／Security／董事長精確Head留言具備：
  - QA https://github.com/xk2022/xplore-kaleidoscope/pull/52#issuecomment-7623068113
  - SECURITY https://github.com/xk2022/xplore-kaleidoscope/pull/52#issuecomment-7623069128
  - CHAIRMAN https://github.com/xk2022/xplore-kaleidoscope/pull/52#issuecomment-7624651963
  - 歷史覆核對追認delta的隔離限制已由原評論揭露；不由本次補認更高品質。
- 10_decisions/2026-12-11-git-governance-fixes.md仍publication_status:candidate；不能僅看殘留metadata否認0046已合併實施，也不能擅改其他庫。正式條文和真Merge證據分列。另須由主代理核對對應brain治理PR實際生效資料。

## 3. Codex／派工限制（本次不可遷移）

正式記憶決議：20_memory/01_COMPANY/decisions/2026-12-11-developer-codex-direct-authority.md（DEC-2026-1211-04，CONFIRMED即日起生效），並由DEC0009 §三轉正；dev-dispatch-governance及multi-pr-staged-sop已讀。

- 唯一Codex/gpt-relay發送主體為DEVELOPER／DEVELOPER_AGENT；自行技術拆卡、交底包、發送；GM只覆核與監督，不代送。
- SALES、DESIGN、ARCHITECT、QA、SECURITY、OPS、獵頭禁用；新角色不能由主管／協作／共用工具或歷史代碼自動繼承。
- Stage3+不能略過DEVELOPER交底；工程拆卡與PROJECT_MANAGER排程可分責，正式權限交接未核准前保留舊載體作授權閘。
- DEVELOPER暫維持按需；新增常駐Bot／API/CLI載體方案是另案評估，不能因本次17角色制度設計立即切換。
- 建議PLATFORM_ENGINEER／PRODUCT_ENGINEER權限遷移候選逐項列工具、repo/ref、動作、授權人、期限、撤回、隔離與重驗；狀態PENDING，不得複製DEVELOPER既有Codex授權。
- 本次使用Codex子代理可形成隔離技術評閱，不能自稱公司正式QA／SECURITY PASS。正式角色必須現行非Codex載體，或另有明確適用本工單的角色／工具例外。使用者已核准17角色不等於解除既有工具禁令。

## 4. 共用模組正式邊界與責任對齊

正式來源：06_engineering/shared-modules.md（XK-DOC-0066 v1.2）、shared-module-development-standard.md（XK-DOC-0071 v1.2）、shared-module-roadmap.md（0069 v1.1）、shared-module-inventory.md（0072 v1.1）。

- BASE：通用型別、回應／分頁／錯誤、底座技術能力；不可收客戶業務規則。
- UPMS：身份／認證／角色／權限／組織；產品業務角色、資料範圍與流程留產品；不提供全域越權。
- ADM：後台登入框架、系統參數／字典、UI骨架；前端Guard不取代後端授權；TOM/FMS為ADMIN平級獨立領域，不納入ADM。
- ADMIN核心3＋擴充4上限7僅ADMIN規劃口徑，不能用本次組織中心分類改動模組範圍。
- 共用底座優先、三振法則、Modular Monolith優先；不預設Registry；禁止反向依賴產品／循環依賴、客戶名稱／憑證／業務硬編碼。
- Contract/Core/Persistence/Starter分界、SemVer／不可變正式套件／固定版本；正式環境禁SNAPSHOT／動態版本。Migration由模組設計、產品統籌唯一執行來源與順序，備份復原及升級驗證不能省略。
- ARCHITECT：架構／契約；PLATFORM_ENGINEER：共用實作候選；PRODUCT_ENGINEER：產品整合及回饋；QA：相容／品質；SECURITY：安全／授權；GM：資源／優先序。這是CB制度候選責任分解，不額外授權工程。
- 本案不得修改三庫產品程式；共用治理對齊只能引用正式規範及記錄候選衝突。
- 0072是2026-12-01舊快照，不可據它宣稱目前三庫無程式；本次已見非main工程與候選，但未重跑任何工程驗收。

## 5. 已核准內容／實際合併但發布證據不完整

DEC0012（10_decisions/XK-DEC-0012-shared-modules-l1-extraction-and-productization.md v1.0）及DOC0074已在固定main；仍publication_status:candidate，effective_when要求核准、標準雙親Merge、讀回。PR90事實為：

- Head 6df458dc69855a3db5591b641efa6ed65a26a2fe；merged=true；Merge f776049faab5b33529f6376b64af7802bbe0d1d5；2026-12-13T03:32:13Z。
- 董事長精確Head核准 https://github.com/xk2022/xplore-kaleidoscope/pull/90#issuecomment-7665203537 。
- comments僅該核准，未找到QA／Security首行；不能補認正式雙PASS／完整發布Gate。PR103、104亦明列此歷史缺證。
- 5/5內容方向可追溯：RMP第三案同步L1／快照先行Registry後／語意字串碼／舊案漸進替換／UPMS單租戶預設tenant選配FORCE RLS。不得宣稱工程已驗。
- 與0066數字碼、0071 LeadFlow首驗等舊正文尚有衝突；在新制度候選列正式內容核准與發布／同步缺口，不能以未解候選批次改工程規範。
- 合約/IP複用權、LeadFlow/RMP首驗先後、JWT/Refresh差異、B10 ADM-backend另核、SM005與Registry放行、真TLS／17RLS實測均維持待決或待驗。

## 6. 適用 open 候選（均不能覆蓋正式制度）

| PR | Base／Head | 本次固定狀態及適用性 |
| --- | --- | --- |
| xplore #103 | Base 63c8584a6e0133a313a72ffe245a948fad693b01；Head70b580090ef21a49b9b569c19afd51f67e3cc9a0；Tree6d45975f25bd50ee263400480c0904a368eec416（PR原證據，本次未重算） | 未合併，Shared V2 Master／138能力候選；舊內容保留，不當正式工程令；brain32交疊須協調。 |
| xplore #104 | Base d29780231e9a497edd69f0d1bc73e33a69ed84bc；Head26c03e0e5ea21a61899e4f03b2ffe54a8cfa02ae；Tree1ec9af432dd4ede05cf494172bc50663d1bce5a3（原證據） | Draft/open/未合併；三階段策略／139能力候選；正式QA PASS但Security FAIL，BLOCKED。限案C不適用本案。 |
| xplore #105 | Base同main；Head63842b22299fa0dd6926aaa30b31b676a5d39b05；Treeb83b533ecdf30d08857932e87486872f80bec4b0（原證據） | Draft/open/未合併；文件獨立覆核載體長期B候選，正式QA/Security NOT_RUN；不能用候選驗收自己，也不能解鎖CB正式Codex QA/Security。 |
| 三共用庫 | 目前無open PR；多保存分支仍存在 | branch存在不等於正式發布或通過；本案只讀README／AGENTS與必要去敏安全報告。 |

PR104 C來源 https://github.com/xk2022/xplore-kaleidoscope/pull/104#issuecomment-7706240387 ：僅原工單／repo／受審候選，最長2026-12-14T16:30:15Z至12-21同時，實際覆核2026-12-14T16:54:47Z完成後停止；不是可重用七日全公司例外。

## 7. 必須保留之安全／合約／平台阻擋（去敏索引）

1. SEC104-001 Medium／OPEN：PR104正式Security仍FAIL，main／可達歷史與部分非changed文件含公司政策禁止識別資料。最新去敏分類、處置規劃與平台缺證：
   https://github.com/xk2022/xplore-kaleidoscope/pull/104#issuecomment-7716379581 。
   本研究沒有讀取／複製實值，不把資料刪除等同事件結案，也不改歷史。必要處置由Owner／有權者另核；CB重組不能解除既有finding。
2. 三庫既有HIGH、契約、法律／分發hold保留。UPMS fix91dcb1a README與 docs/evidence/sm004/security-advisories/review.md明載BLOCKED_SECURITY（官方pgJDBC42.7.15嵌入SCRAM3.2 HIGH未解除）；不可用功能本機PASS或新版角色命名抵銷。
3. BASE dev README只交G0/W1-A範圍、JDBC42.7.10僅版本宣告、PostgreSQL未連線；PR103對該版本的HIGH觀察不是本次新掃描。新候選測試／Build／SCA不能寫成已完成。
4. ADM dev README的CONTRACT_PENDING、法律／分發與安全／管理發布Gate保留；歷史Squash描述按歷史留存，日後現行標準Merge優先，不改歷史。
5. xplore main protected=false為摘要；protection與Required Checks細項403／UNKNOWN，rulesets方案限制，不等於無Checks。PR42/43歷史補償不能套本次候選。company-brain外部基線UNKNOWN須由主代理確認或列具體缺證，不移植主庫PASS。
6. 事件受限值不應進本次17角色範例／驗收情境／報告；採TaskID、固定URL、無實值hash／索引即可。

## 8. 可直接用於CB驗收之判準

- 共用模組需求：ARCHITECT出契約／邊界及三振／例外證據；GM排優先序；平台工程候選不自動開發；QA／Security各自必要判定；客戶專屬規則退回產品。
- Codex遷移：PLATFORM_ENGINEER／PRODUCT_ENGINEER新角色文件若寫「既有DEVELOPER授權已繼承」即FAIL；寫清PENDING候選、舊權限不擴張及當次核准證據才可文件PASS。
- GM不可代QA／SECURITY PASS、不可越過安全blocker；Reviewer與作者分離且精確Head綁定。子代理評閱只能NOT_FORMAL_GATE，直到適用工具授權成立。
- UAT與PROD各自當次核准；本案沒有運行環境，runtime行為一律NOT_VERIFIED，不把文件模擬稱Grok Runtime實測。
- 本案新增現金0；安全保存、合併、Bot、平台帳密、CI/CD、Registry、部署是各自授權，不能由17角色管理決議推得。

## 9. 已讀來源清單（非全庫／全歷史審查）

xplore固定main：AGENTS、AI_RULES、README、repository-authority-split、security-policy、development-workflow、testing-and-release、shared-modules、shared-module-development-standard、shared-module-inventory、shared-module-roadmap、shared-modules-product-plan、DEC0009／V9／DEC0012、DEC-2026-1211-01／04／05／06。另讀PR43／44／52／90 metadata及留言，openPR103／104／105 metadata，PR104去敏留言。
三庫：main README／AGENTS；dev README／AGENTS；UPMS fix91dcb1a README及安全公告review；ADM dev ci-governance（歷史，不能作現行授權）。
未讀秘密、未跑攻擊或漏洞重現、未改其他repo、未處置安全事件、未出正式角色PASS。

