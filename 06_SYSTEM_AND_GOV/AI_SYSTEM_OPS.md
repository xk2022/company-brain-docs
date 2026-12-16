---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
---
# AI 系統底層運作、記憶同步與工具權限規範 (AI_SYSTEM_OPS.md)

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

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
   - 只有 **策衡 Marcus｜XK SYSTEM 總經理** 擁有對 `xplore-kaleidoscope` 核心狀態區（`xplore-kaleidoscope/20_memory/01_COMPANY/`、`02_TASKS/`、`03_PROJECTS/`、`05_APPROVALS/`）的正式寫入權。
   - 其他助理轉交公司事務時僅能寫入 `xplore-kaleidoscope/20_memory/00_INBOX/pending/` 獨立檔案（檔名須含時間戳記），徹底避免檔案覆寫衝突。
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
- **環境隔離鐵律**：開發與測試指令僅限在隔離之本地或測試沙盒環境執行；任何涉及 Production 資料庫遷移或正式機部署之指令，一律須董事長當次核准，核准後由維運商務部執行。
- **Codex（`gpt-relay`）專屬授權（`DEC-2026-1211-04`，2026-12-11 董事長裁示）**：全公司僅工程開發部 `DEVELOPER`／`DEVELOPER_AGENT` 獲准串接使用 Codex，由 `DEVELOPER_AGENT` 自行拆卡、產出交底包並直接發送 Codex 任務；送單一律選 Codex Cloud `Default environment`，指令須含完整 GitHub repo URL 與對齊清單（見 [工程開發部角色卡](../02_ORGANIZATION/departments/ENGINEERING.md)）；部門由真人工程師擔任時，於本機依同一份交底包開發。策衡 Marcus｜XK SYSTEM 總經理改為覆核與監督，不再代送。其餘 6 位法典按需員工（`SALES`、`DESIGN`、`ARCHITECT`、`QA`、`SECURITY`、`OPS`）與傳產客戶獵頭專員一律禁用 Codex。`DEVELOPER` 獨立透過 `gpt-relay` 送單之載體方案【待董事長核准後執行】。詳見 [`DEC-2026-1211-04`](https://github.com/xk2022/xplore-kaleidoscope/blob/main/20_memory/01_COMPANY/decisions/2026-12-11-developer-codex-direct-authority.md)。

---

## 四、 V2.0 AI 載入最佳化研究（AI-OPT-001）保存位置

Company Brain V2.0 的 AI 載入最佳化研究（核心提示、載入契約、交接 JSON Schema、17 職能執行卡、Token 量測與驗證腳本）含測試程式與產物，依 `XK-DOC-0046` §1「main 只放文件，不含原始碼、測試程式、建置設定或產物」不進 main，完整保存於分支 `archive/XKS-2026-0012-company-brain-v2-candidate`（`06_SYSTEM_AND_GOV/AI_OPT_001/`，commit `e6683a6`）。V2.0 候選期的來源登錄、驗收結果與 QA／資安覆核紀錄也在同一分支。日後若要啟用，須另立工單、重新覆核並經董事長核准；本法典採用的原則（按需載入角色卡＋1–2 份技能切片、單一主責、交接欄位）已寫入 [組織與 RACI](../02_ORGANIZATION/ORG_AND_RACI.md) 與 [任務交接範本](../07_TEMPLATES/TASK_HANDOFF.md)。

