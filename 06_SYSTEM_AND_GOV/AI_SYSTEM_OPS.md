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
2. **語義化 Commit Message 規範**：
   - 所有寫入記憶庫與專案庫的 Git Commit 必須遵循標準前綴：
     `[任務或專案編號][狀態] 簡明動作說明`
   - 範例：`[XKS-2026-0001][REVIEW] QA 完成首頁 RWD 與表單驗證，附測試日誌`
3. **跨對話狀態恢復（Stateless Session Recovery）**：
   - Grok 每次開啟新對話時，禁止依賴對話歷史猜測進度，必須先讀取 `xplore-kaleidoscope/20_memory/01_COMPANY/operating-status.md` 與目標工單的 `working_memory_summary` 恢復上下文。

---

## 三、 工具權限最小化與實際授權邊界 (Least Privilege)

- **實體授權為準**：Grok Bot 實際能讀取與寫入哪些 Repository 與分支，嚴格以 GitHub App / Personal Access Token 實際配置之權限範圍為準，不得假設擁有未授權之操作能力。
- **環境隔離鐵律**：開發與測試指令僅限在隔離之本地或測試沙盒環境執行；任何涉及 Production 資料庫遷移或正式機部署之指令，一律交由人類董事長核准後執行。
- **Codex（`gpt-relay`）專屬授權（`DEC-2026-1211-04`，2026-12-11 董事長裁示）**：全公司僅工程開發部 `DEVELOPER`／`DEVELOPER_AGENT` 獲准串接使用 Codex，由 `DEVELOPER_AGENT` 自行拆卡、產出交底包並直接發送 Codex 任務；GROK GM 改為覆核與監督，不再代送。其餘 6 位法典按需員工（`SALES`、`DESIGN`、`ARCHITECT`、`QA`、`SECURITY`、`OPS`）與傳產客戶獵頭專員一律禁用 Codex。`DEVELOPER` 獨立透過 `gpt-relay` 送單之載體方案【待董事長核准後執行】。詳見 [`DEC-2026-1211-04`](https://github.com/xk2022/xplore-kaleidoscope/blob/main/20_memory/01_COMPANY/decisions/2026-12-11-developer-codex-direct-authority.md)。
