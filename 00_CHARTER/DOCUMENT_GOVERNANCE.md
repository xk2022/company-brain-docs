# 文件層級優先順序與版本治理規範 (DOCUMENT_GOVERNANCE.md)

- **文件編號**：XK-CHARTER-004
- **層級**：C0（啟動必讀最高法典）
- **依據決議**：`XK-DOC-0070 v1.1`（公司文件存放分工：兩庫＋各案獨立專案倉）、`XK-DOC-0046 v1.11`（任務、分支與合併）、`XK-DOC-0020`（命名與編號）、`XK-DOC-0021`（文件欄位）。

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

## 2. Git 分支管理與 Pull Request 修改規範 (XK-DOC-0046 v1.11)

本倉庫（`company-brain-docs`）為純法典與規則庫，預設分支為 `main`，任何修改必須嚴格遵守以下流程：

1. **工作分支鐵律**：
   - 必須從最新 `main` 切出獨立工作分支，**嚴禁直接推送（Push）至 `main` 或 `dev`，嚴禁執行 `Force Push`**。
   - 分支命名格式：`feat/任務編號-主題`、`fix/任務編號-主題`、`doc/任務編號-主題`、`ci/任務編號-主題`、`hotfix/任務編號-主題`（註：Grok 雲端代理若受平台限制固定使用 `cursor/*` 分支，得依實際平台機制辦理）。
2. **PR 必附經手紀錄**：
   - 每個 Pull Request 的本文（Description）最前面，**必須附上標準經手紀錄片段**（見 `07_TEMPLATES/HANDLING_RECORD_AND_PR.md`）。
   - **硬性門檻**：缺少經手紀錄片段的 PR，總經理不得驗收，也不得呈報董事長核准。
3. **獨立覆核與合併**：
   - 涉及技術或制度變更的 PR，必須經過獨立角色覆核（撰寫者不得覆核自己的 PR），最終由**董事長核准後合併進 `main`**（全公司所有分支含純文件分支 `doc/*` 一律採**標準 Merge Commit（`--merge`）**合併進 `main`，保留完整分支合併軌跡，禁用 Squash Merge／Rebase；AI 代理一律不得自行合併，須由董事長核准後執行）。
4. **GM 動態記憶區特批寫入權**：依 `XK-DOC-0046 v1.11` 特批，授權 GM 對 `xplore-kaleidoscope/20_memory/**` 具備直接寫入 `main` 之權限；此特批**僅限 `20_memory/**` 動態記憶區**，不及於 `xplore-kaleidoscope` 內 `status: confirmed` 規範文件、本倉庫（`company-brain-docs`）或任何專案 Repo，上述範圍仍須走 PR 與董事長核准。

---

## 3. 文件編號與 YAML 標頭規範 (XK-DOC-0020 / XK-DOC-0021)

1. **兩庫與專案倉分工 (`XK-DOC-0070 v1.1`)**：AI 部門派工與日常文件以 `company-brain-docs` 為準；開發準則與公司規範以 `xplore-kaleidoscope`（`status: confirmed`）為準；各案程式碼與客戶資料留在各自獨立專案 Repo。兩庫衝突時以 `xplore-kaleidoscope` 之 `confirmed` 文件為準，無法判定時標註「待確認」並請示董事長。
2. **文件編號前綴規則 (`XK-DOC-0020`)**：所有正式文件之 `id` 必須符合正則 `^XK-(DOC|DEC|SVC|PRJ)-\d{4}$`，並與 `kind` 對應：`XK-DOC-` ＝ `document`（治理規範、SOP、技術與品牌指引）、`XK-DEC-` ＝ `decision`（正式決議紀錄）、`XK-SVC-` ＝ `service`（服務項目定義）、`XK-PRJ-` ＝ `project`（專案總覽）。配號前須掃描全庫（含歸檔與 Git 歷史）確認最大流水號，嚴禁重複使用；檔案搬移或更名時必須保留原 `id`。
3. **YAML 標頭必填欄位 (`XK-DOC-0020` / `XK-DOC-0021`)**：新增或修訂之正式 Markdown 文件，檔首須有 YAML front matter，其中 **`id`** 與 **`status`** 為必填；`status` 僅限 `reference`、`pending`、`confirmed`（現行有效）及 `superseded`、`deprecated`、`archived`（排除檢索）。另依 `XK-DOC-0021`：`title`、`kind` 必填，`version` 於新正式文件必填，`status: confirmed` 時 `source` 必填。
4. **現況註記【待董事長核准後執行】**：本倉庫現有文件仍沿用 `XK-CHARTER-NNN`、`XK-EXEC-NNN`、`XK-BIZ-NNN`、`XK-DEL-NNN` 等歷史編號，且尚無 YAML 標頭，與上列規則不符；是否統一改號並補標頭，待董事長確認後另案處理，本 PR 不變更既有文件編號。
