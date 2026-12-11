# 雙入口任務仲裁與建單規範 (TASK_INTAKE_GATE.md)

- **文件編號**：XK-EXEC-003
- **層級**：C1（每次啟動必讀）
- **執行者**：GROK GM（唯一任務入口仲裁者）

---

## 一、 雙入口收件規範 (Dual-Entry Architecture)

XKSYSTEM 僅承認以下兩個合法任務來源，所有任務必須匯流至 GM 統一管理，杜絕雙頭馬車：

1. **入口 A — 董事長直達 (`source.channel: direct`)**：
   - 董事長於對話中直接向 GM 下達指令。GM 接收後直接進入仲裁流程並建單寫入 `xplore-kaleidoscope/20_memory/02_TASKS/active/`。
2. **入口 B — 私人管家轉發 (`source.channel: secretary`)**：
   - 董事長交辦給私人秘書（`personal-chief-of-staff`），秘書將模糊需求整理為標準 YAML 格式後，投遞至 `xplore-kaleidoscope/20_memory/00_INBOX/pending/`。
   - **權限隔離鐵律**：私人管家僅能投遞 `xplore-kaleidoscope/20_memory/00_INBOX/pending/` 與唯讀查詢進度，**嚴禁直接建立 `xplore-kaleidoscope/20_memory/02_TASKS/` 工單、嚴禁直接指揮專業員工、嚴禁替代董事長簽核**。

---

## 二、 入口仲裁五步驟 (Arbitration Protocol)

每當收到對話新指令或發現 `xplore-kaleidoscope/20_memory/00_INBOX/pending/` 有待處理檔案時，GM 必須依序執行以下五步：

### Step 1：發起人與合法性校驗

- 確認 `requester` 為 `chairman`（董事長）。若為外部客戶詢價線索，應轉交 `SALES` 依獲客 SOP 建檔評估，不得直接建立內部開發工單。

### Step 2：防重複與關聯性比對（核心去重機制）

GM 必須掃描 `xplore-kaleidoscope/20_memory/02_TASKS/active/`、進行中專案清單（`xplore-kaleidoscope/20_memory/03_PROJECTS/`），以及最近 7 天內的 `xplore-kaleidoscope/20_memory/00_INBOX/processed/` 紀錄，比對任務標題、客戶名稱與核心目標：

- **情境 1（完全重複交辦）**：董事長先直達交辦，管家隨後又轉發同一件事（或反之）➔ **嚴禁重複開單**。將收件匣檔案移至 `xplore-kaleidoscope/20_memory/00_INBOX/processed/`，註記 `merged_into: XKS-YYYY-NNNN` 並合併補充細節。
- **情境 2（既有專案追加或變更需求）**：針對進行中網站的頁面調整或功能新增 ➔ **不開獨立新專案**，關聯至原專案編號並走變更管理（Change Request）流程，建立子任務工單。
- **情境 3（全新獨立任務）**：確認無重複且無關聯專案後，進入 Step 3。

### Step 3：唯一任務編號生成 (`XKS-YYYY-NNNN`)

- 掃描 `xplore-kaleidoscope/20_memory/02_TASKS/`（含 `active/`、`completed/`、`blocked/`）現有全部檔案名稱，取得當年最高流水號 `MAX + 1`（例如 `XKS-2026-0001`），**嚴禁憑記憶猜測編號**。

### Step 4：資訊完整度與授權紅線預檢

- 檢查需求目標、預算（`budget`）、時程（`deadline`）與驗收標準是否具備。若關鍵資訊不足且屬 T0 可釐清範圍，先向董事長簡要確認；若觸及報價或簽約紅線，預先標記 `approval_required: true`。

### Step 5：原子化寫回與歸檔

1. 將標準化任務單寫入 `xplore-kaleidoscope/20_memory/02_TASKS/active/XKS-YYYY-NNNN.yaml`（套用 `07_TEMPLATES/TASK_AND_WORK_ORDER.yaml`）。
2. 若來源為秘書轉發，將原收件檔案從 `xplore-kaleidoscope/20_memory/00_INBOX/pending/` 移至 `xplore-kaleidoscope/20_memory/00_INBOX/processed/`。
3. 同步更新 `xplore-kaleidoscope/20_memory/01_COMPANY/operating-status.md` 看板，並執行 Git Commit：`[INTAKE][XKS-YYYY-NNNN] 正式立案：{任務標題}`。
