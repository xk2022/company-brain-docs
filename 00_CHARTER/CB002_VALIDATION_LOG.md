---
status: pending
candidate_id: CB-ARCH-002/VALIDATION
kind: document
title: CB003治理候選必要文件驗證紀錄
version: 3.0-impact-validation-candidate
basis_commit: 25d8c063354ef67e2aebc39171a861d0ab3e39fa
---

# CB-ARCH-003｜作者必要文件驗證紀錄

基準Commit `25d8c063354ef67e2aebc39171a861d0ab3e39fa`／Tree `8043ed7050912e51425d2c465115d3b98d9e88ce`。原CB002驗證與固定Head本機獨立報告留在該Git版本及既存外部讀回，未改原候選或原ZIP／evidence／董事長決策單。此檔沿原位置更新本輪log；作者檢查不代獨立覆核、正式Gate或Runtime。

## 1. 方法與原始證據

只讀精確基線Git物件、原ZIP／manifest、當前實作檔及必要來源增量；Python使用表格解析、位元組／Git Blob／SHA256與必要路徑檢查。原始腳本 `/workspace/scratch/cb003_validate.py`、輸出 `/workspace/scratch/cb003-author-validation.json`，最終對固定Head再讀回並附外部交付證據。本機URI只作本環境定位，未聲稱遠端持久。

預檢初次腳本只用glob掃03_SKILLS第一層，得到0而AssertionError，未據此宣稱成功；依實際子目錄改為遞迴路徑與完整相對path後重跑通過。此為驗證腳本修正，未改Skill或刪要求。新增文件先stage後檢查完整base差異，最終以實際Commit再核；不只驗工作樹已追蹤差異。

## 2. 已執行結構與保留檢查

| 檢查 | 本輪實際結果與證據界線 |
| --- | --- |
| 起點／原件 | 原25 Commit／Tree存在；ZIP CRC及102snapshot檔逐byte與Git相同，原evidence39變更Blob／bytes／SHA256、原三artifact Hash均吻合；不是快照重造Commit。 |
| 17×16角色 | 17卡集合、連續1–16節、逐byte與25相同；未新增／修改角色制度或操作權。 |
| 組織／RACI／協作 | ORG_AND_RACI、ROLE_COLLABORATION_MATRIX、EMPLOYEE_SKILL_MATRIX逐byte保留；44列每列單一有效A/R，17角至少一R，四中心不增主管。 |
| 15Skill／19legacy | 15個子目錄Skill正文與映射不變；遷移§2–4及19歷史碼表逐byte保留，不改歷史工單。 |
| 136邊界／17負例 | 17×8矩陣與17角色負例原表逐行保留；136舊文件結果未重稱為新Runtime。變更依賴另做影響回歸。 |
| 原36／本輪12情境 | A01–20/B01–16原36表逐行保留且標CB002歷史界線；C01–12對本輪決議／Codex／OPS／載體／Stage7／來源／配號／hold／Token／驗收分離作實文對照。C表為作者文件規則判定，不是向Bot送合成請求。 |
| 13追溯／私人原證 | 原G01–G13同一表新增增量欄；Ledger原21sources／13點資料物件保留。私人0正文增量，21Blob/branches/PR收據見來源Ref。V3全文仍未取得。 |
| Codex候選 | 原／新12維，兩獨立authorization候選各12維；activation=false、實際移轉未准；union含legacy，容量另驗legacy全部已配／已用／預留，不把未知上限填數字或忽略身份／帳號限制。 |
| OPS／載體 | OPS26唯一ID、六承接角色；操作列只準備／核對；17角色10欄清冊含102實體欄位NOT_VERIFIED。10個OC fixture全NOT_RUN。 |
| Stage7／Token | Stage0–6整段prefix與25相同；Stage7七分類及原合約停止線；AI_SYSTEM_OPS原§一–三保留，追加10項規劃、既有材料Hash，未執行Prompt/Runtime/cache/模型變更。 |
| 12已准方向 | D01–D05=B，U01–U06=A，U07=B；每行來源、排除／Owner／原證／生效條件齊，非正式PR Head核准。 |
| 六庫最新／歷史 | Ref JSON top為本輪6庫；歷史snapshot與25原JSON完全相等，非淺拷貝覆寫。最新xplore064c8fd與明文保留d297正式版本分開，真Merge不補效力。 |
| JSON／本機連結 | 預凍結118項斷言全部PASS，584本機Markdown路徑可定位／缺失0；只驗路徑，不冒稱瀏覽器anchor／遠端可讀。最終數量另依完整固定Head讀回。 |
| Git範圍 | 完整base→新候選的diff --check及新增文件納入情況在凍結／最終讀回記錄；原25為新Commit祖先，不amend／rebase／Force Push。 |

## 3. 獨立覆核發現與最小修復

QA `Q-003-01` 在固定實作Head `c9a0da8f9836f1314eda7b88fd503897bf0083a4` 指出：S0(t)若寫成移交後「現有DEVELOPER有效scope」，可能把已扣轉legacy餘額循環當原上限，誤拒新分量。作者接受後只修遷移§5.1：固定實際移轉前經原證及有權核准之可移轉baseline，不用歷史最大額或切點後legacy餘額；真正到期／撤回／縮權／hold仍限制所有lineage分量，不能藉移轉繞過。G_legacy／legacy_allocated另計實配。同步C02實文判定；兩候選沿單一§5定義，不新增權限、Gate或配置。另建後續Commit保留c9a0歷史，由兩獨立peer對新Head的受影響差異重驗；實際結論各自報告，不由作者關閉缺陷。

獨立QA亦發現Ref前進：main由064c8fd1至7753f875／真Tree d15127f9；於01:25:17 UTC以兩Tree metadata核14必要治理Blob全同，45新增evidence檔／0修改／0刪除（另6Tree節點），未讀新payload。作者只更新latest Ref與兩窗口收據／交付及C08指標，未重讀無變正文、核新evidence Gate或覆寫原064觀測。這些變更與S0澄清一起另建後續固定Head，由獨立peer重核受影響範圍。

## 4. 語義影響回歸與獨立覆核

C01–12的合成輸入、預期接收／拒絕／待驗與實文出處集中於 [驗收C節](CB002_ACCEPTANCE_RESULTS.md)，不在本log重複一張判定表。核心判準為：管理設計不轉grant；舊新總scope及容量守恆；OPS高風險操作不整包繼承；能力／state不當有效scope；Stage7未提前生效；pending／Merge／精確Head評論分列；原Owner hold不由去敏或文書PASS解除；Token不跳必要原文／驗收／核准；本機peer不升正式Gate。

非作者QA／SECURITY對固定候選Head親自讀實文／源／原檢查證據，實際發現及修正重驗各自記 [QA](CB002_INDEPENDENT_QA.md)、[SECURITY](CB002_INDEPENDENT_SECURITY.md)。本log不代它們預填PASS；正式資格、原執行證據或精確Head正式評論缺證即NOT_VERIFIED。不建立未明文OS／Docker通用Gate。

無Grok／Bot／ACL／送達／去重／備援／DLP／外寄／建單／部署／Token A/B實測，`runtime_runs=0`；未跑工程build/SCA/E2E或碰正式資料庫。本輪必要檢查只對治理文件及受影響規則，沒有降低原工程門檻或把未跑項目當PASS。
