---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
---
# 文件層級優先順序與版本治理規範 (DOCUMENT_GOVERNANCE.md)

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **文件編號**：XK-CHARTER-004
- **層級**：C0（啟動必讀最高法典）
- **依據決議**：`XK-DOC-0070 v1.1`（公司文件存放分工：兩庫＋各案獨立專案倉）、`XK-DOC-0046 v1.12`（任務、分支與合併，含 `XK-DEC-0009` 三級寫入矩陣）、`XK-DOC-0020`（命名與編號）、`XK-DOC-0021`（文件欄位）。

---

## 1. 文件層級與衝突仲裁優先順序

當不同文件或倉庫之間出現規則差異時，全體 AI 角色必須嚴格依以下順位判定有效性：

| 優先順位              | 來源與狀態                                                           | 效力說明                                                                                            |
| :-------------------- | :------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------- |
| **第 1 順位（最高）** | **`xk2022/xplore-kaleidoscope` 內標記為 `status: confirmed` 之文件** | 具最高約束力（涵蓋開發準則、發布、定價決策、資料保護、AI 使用規範）；同一議題以時間較新之決議為準。 |
| **第 2 順位**         | **`company-brain-docs/00_CHARTER/` 最高憲章與核心手冊**              | 組織憲法、權限紅線、派工路由、品保與工程鐵律。                                                      |
| **第 3 順位**         | **`company-brain-docs/02_ORGANIZATION/` 與 `03_SKILLS/`**            | 員工名冊（v1.0 已核准）、技能矩陣與各部門微技能切片。                                               |
| **第 4 順位**         | **各類 `draft`（草稿）文件**                                         | 僅供作業參考，**不得以草稿狀態覆寫上列第 1～3 順位之正式規範**。AI 自行產生的草稿不構成公司決議。   |

---

## 2. Git 分支管理與 Pull Request 修改規範 (XK-DOC-0046 v1.12／XK-DEC-0009)

本倉庫（`company-brain-docs`）為組織運作手冊，預設分支為 `main`，任何修改必須嚴格遵守以下流程：

1. **工作分支鐵律**：
   - 必須從最新 `main` 切出獨立工作分支，**嚴禁直接推送（Push）至 `main` 或 `dev`，嚴禁執行 `Force Push`**。
   - 分支命名統一為 `<type>/<XS或XKS編號>-<slug>`（`type` 限 `feat`、`fix`、`doc`、`ci`、`hotfix`；例：`doc/XS-62-git-governance-fixes`、`feat/XKS-2026-0002-auth-skeleton`）；舊命名保留歷史、不追溯改名。Commit 統一採 Conventional Commits（`feat`、`fix`、`docs`、`ci`、`chore`、`refactor`、`test`；例：`docs(governance): …（XS-62）`）（註：Grok 雲端代理若受平台限制固定使用 `cursor/*` 分支，得依實際平台機制辦理）。
2. **PR 必附經手紀錄**：
   - 每個 Pull Request 的本文（Description）最前面，**必須附上標準經手紀錄片段**（見 `07_TEMPLATES/HANDLING_RECORD_AND_PR.md`）。
   - **硬性門檻**：缺少經手紀錄片段的 PR，總經理不得驗收，也不得呈報董事長核准。
3. **獨立覆核與合併**：
   - 涉及技術或制度變更的 PR，必須經過獨立角色覆核（撰寫者不得覆核自己的 PR）。**單帳號（`xk2022`）下，獨立覆核以固定首行 PR COMMENT 為依據：`Reviewer: ROLE｜Head SHA｜PASS/FAIL｜GATE2 隔離`，不以 GitHub Approved 綠勾為依據；Head SHA 變動即須重新覆核**（`XK-DOC-0046 v1.12` §1.3）。最終由**董事長核准後，由總經理合併進 `main`**（全公司所有分支含純文件分支 `doc/*` 一律採**標準 Merge Commit（`--merge`）**合併進 `main`，保留完整分支合併軌跡，禁用 Squash Merge／Rebase；合併權依總部庫 [development-workflow.md §2.1](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/development-workflow.md)；**董事長核准以 PR COMMENT `CHAIRMAN-APPROVED <SHA>` 記錄，`<SHA>` 須等於合併時的 PR Head SHA**）。
4. **三級寫入矩陣（`XK-DOC-0046 v1.12` §1.2，2026-12-11 董事長拍板）**：
   - **A 級**：`xplore-kaleidoscope/20_memory/**` 動態記憶區，授權 GM 直推 `main`（僅限 `20_memory/**`，不得夾帶 B 級檔案；既有凍結範圍如 `02_TASKS/legacy/` 非董事長另行裁示不得修改）。
   - **B 級**：`xplore-kaleidoscope` 內 `status: confirmed` 規範與 `10_decisions/`、本倉庫（`company-brain-docs`）全庫，一律 `doc/<XS或XKS編號>-<slug>` 分支 → PR → `main`，依上列第 3 點覆核與核准，**不再有直推例外**（2026-12-11 當日 9 筆 B 級直推（含 `ad6dfa6`、`0c486cf`、`ace7d98`）已由董事長追認，見 `XK-DEC-0009`）。
   - **C 級**：各案專案倉、共用庫等程式倉，工作分支 → PR → `dev`；嚴禁直推 `dev`／`main`。
   - **新倉初始化 1 次直推例外**：新建（空）專案倉於建倉當下得直推 1 次僅含 `README.md`、`AGENTS.md`、LICENSE、`.gitignore` 等文件之初始化提交並記錄 SHA；程式骨架經 PR #1 進 `dev`；其後一律走 A／B／C 路徑。
5. **專案歷程存放（2026-12-13 董事長核定方案 A）**：① Stage 1–2 開倉前文件暫放總部庫 `xplore-kaleidoscope`；② Stage 3 開專案倉時，工程規格、PRD、UI/UX 整批移入專案倉，之後的進行中紀錄（UAT 變更單、排查、迭代）一律在專案倉；③ 總部庫 `20_memory/03_PROJECTS/<專案>/` 只留一張薄指標索引頁並同步 `PROJECT_MASTER_STATUS.md`；④ 報價單與合約草稿留在私有總部庫；⑤ 總部庫只在 Stage 1 立項、Stage 3 開倉搬遷、UAT 完整部署驗收、正式上線／結案四個里程碑開 PR 登記。
6. **重大裁示兩邊並記（R10）**：重大裁示於 `xplore-kaleidoscope/20_memory` 留日常討論過程（A 級）；定案後再經 B 級 PR 以 `XK-DEC-NNNN` 寫入 `xplore-kaleidoscope/10_decisions/`。`20_memory` 的 `DEC-2026-MMDD-NN` 不單獨作為 `confirmed` 規範依據。
7. **平台設定（R7）**：三座核心倉已關閉 `allow_squash_merge`、`allow_rebase_merge`（保留 `allow_merge_commit=true`、`delete_branch_on_merge=false`），從平台端鎖定僅允許兩親 `--merge`。

---

## 3. 文件編號與 YAML 標頭規範 (XK-DOC-0020 / XK-DOC-0021)

1. **兩庫與專案倉分工 (`XK-DOC-0070 v1.1`)**：AI 部門派工與日常文件以 `company-brain-docs` 為準；開發準則與公司規範以 `xplore-kaleidoscope`（`status: confirmed`）為準；各案程式碼與客戶資料留在各自獨立專案 Repo。兩庫衝突時以 `xplore-kaleidoscope` 之 `confirmed` 文件為準，無法判定時標註「待確認」並請示董事長。
2. **文件編號前綴規則 (`XK-DOC-0020`)**：所有正式文件之 `id` 必須符合正則 `^XK-(DOC|DEC|SVC|PRJ)-\d{4}$`，並與 `kind` 對應：`XK-DOC-` ＝ `document`（治理規範、SOP、技術與品牌指引）、`XK-DEC-` ＝ `decision`（正式決議紀錄）、`XK-SVC-` ＝ `service`（服務項目定義）、`XK-PRJ-` ＝ `project`（專案總覽）。配號前須掃描全庫（含歸檔與 Git 歷史）確認最大流水號，嚴禁重複使用；檔案搬移或更名時必須保留原 `id`。
3. **YAML 標頭必填欄位 (`XK-DOC-0020` / `XK-DOC-0021`)**：新增或修訂之正式 Markdown 文件，檔首須有 YAML front matter，其中 **`id`** 與 **`status`** 為必填；`status` 僅限 `已生效`、`待核准`、`已封存`，並附 `approved_on`（核准日）與 `approval_evidence`（證據連結），寫法依總部庫 [metadata-schema.md §4](https://github.com/xk2022/xplore-kaleidoscope/blob/main/00_governance/metadata-schema.md)（董事長 2026-12-16 核定）。另依 `XK-DOC-0021`：`title`、`kind` 必填，`version` 於新正式文件必填，`status: confirmed` 時 `source` 必填。
4. **現況註記【待董事長核准後執行】**：本倉庫現有文件仍沿用 `XK-CHARTER-NNN`、`XK-EXEC-NNN`、`XK-BIZ-NNN`、`XK-DEL-NNN` 等歷史編號，且尚無 YAML 標頭，與上列規則不符；是否統一改號並補標頭，待董事長確認後另案處理，本 PR 不變更既有文件編號。
