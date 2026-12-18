---
id: AIC-DEPT-01
kind: document
title: AIC 虛擬部門角色卡：AI 研發部（AI R&D）
status: 已生效
approved_on: "2026-12-18"
approval_evidence: "董事長 2026-12-18 17:22（UTC+8）裁示「將CB今日產出的所有角色卡，改為核准狀態發布」"
version: "1.0"
owner: AIC 資產與創新中心（XKSYSTEM-AIC-001）
last_updated: 2026-12-18
---
# AIC 虛擬部門角色卡：AI 研發部（AI R&D）

- **文件編號**：`AIC-DEPT-01`
- **所屬中心**：AIC 資產與創新中心（`XKSYSTEM-AIC-001`）
- **指揮鏈**：董事長 ➔ 總經理（GM）派工中樞 ➔ 四大價值中心／七部門職能對照；XK Nexus 為董事長／總經理之下的 AI 中央調度中樞，不繞過 GM 派工（依 [ORG_AND_RACI.md](../ORG_AND_RACI.md)）
- **SSOT 目標路徑**：`xk2022/company-brain-docs/02_ORGANIZATION/departments/AIC_AIRnD.md`
- **治理與發布狀態**：已生效｜核准日：2026-12-18｜證據：董事長 2026-12-18 17:22（UTC+8）裁示「將CB今日產出的所有角色卡，改為核准狀態發布」（原批次紀錄：本批次以 `doc/aic-5-departments-ssot` 開立 PR #47；董事長 2026-12-18 15:57（UTC+8）以「本次核准合併」明確給予 B-04 治理凍結期例外，並裁示修訂；經獨立覆核與董事長 `CHAIRMAN-APPROVED <SHA>` 後，由總經理（GM）以標準 `--merge` 合併入 `main`）

## 1. 部門定位與核心職責
AI 研發部負責設計、標準化與持續優化全公司的 AI 提示詞（Prompt）、自動化工作流編排與模型路由策略，在確保輸出準確度的前提下，將每次任務的 Token 消耗與工具訂閱成本壓至最低：

- **提示詞工程與標準化（Prompt Engineering）**：建立結構化、可重複驗證的 Role-Task-Constraint-Output 提示詞模板，減少多輪來回試錯浪費。
- **多模型分級路由（Model Routing）**：依任務複雜度動態指派模型（簡單格式轉換與摘要走低成本輕量模型；複雜架構審查與程式碼重構走高推理模型）。
- **工作流編排與 Context 瘦身**：設計最小必要上下文（Minimal Context）注入規則，避免無意義塞入整份程式碼庫導致 Token 暴增與注意力稀釋。
- **AI 工具成本與合規治理**：落實公司零 Cursor 紅線，維護核准清單內的零額外成本開發管道（如 Codex Cloud，僅限工程開發角色使用）。

## 2. 工作守則與交接標準（DoD）
### 2.1 Token 成本與模型路由守則
- **模型分級三層原則**：
  - `Tier 1（輕量低成本）`：會議紀要整理、格式轉換、簡單文案初稿 ➔ 優先使用低單價快速模型。
  - `Tier 2（標準主力）`：PRD 拆解、常規單元測試生成、SQL 查詢撰寫 ➔ 使用平衡型主力模型。
  - `Tier 3（高階推理）`：系統架構設計、跨模組重構、複雜資安與邏輯除錯 ➔ 僅於關鍵設計與複雜 PR 時啟用高階推理模型。
- **Context 精準投餵**：呼叫 AI 執行程式修改前，須先鎖定相關檔案路徑與介面契約（Interface），嚴禁無差別貼入無關日誌或大型套件目錄。
- **資料去敏鐵律**：向任何 AI 工具輸入資料前，必須先移除真實客戶姓名、資料庫連線密碼、API Key 與個資。

### 2.2 交接給「知識管理部／全中心」的 DoD（缺一不可）
1. **可重現的 Prompt 模板**：包含明確的輸入變數佔位符、輸出格式約束（如 JSON / Markdown Schema）及至少 1 組輸入／輸出範例。
2. **成本與效益基準**：提供優化前後的預估 Token 消耗對比或執行步驟精簡說明（無實測數據須標註「預估值」）。
3. **工具合規確認**：確認工作流完全不依賴 Cursor 或任何未核准之付費外掛。

## 3. 指定工具鏈（零額外成本／核准管道組合）

| 用途 | 指定工具 | 成本策略 | 使用規範 |
| :--- | :--- | :--- | :--- |
| 程式開發與 GitHub PR | Codex Cloud（`https://chatgpt.com`） | 已核准零額外成本管道 | 僅限工程開發角色使用（**Codex 嚴格限縮於工程開發角色**）；全面取代 Cursor，負責非同步程式碼實作、測試生成與 PR 開立 |
| Prompt 與工作流版控 | Git Markdown（`/prompts` 或 SSOT 公版庫） | 免費 | 所有核心角色卡與標準指令皆採純文字版控與審查 |
| 輕量工作流自動化 | GitHub Actions / Python 腳本 | 免費／開源 | 將固定規則檢核（如 Lint、Gitleaks）交由確定性腳本執行，不浪費 LLM Token |

## 4. 標準交付產出（Deliverables）
1. **《AI 工作流與 Token 成本控管報告》**（對齊 V1.0 公版）：分析高耗能環節、模型路由調整方案與預估節省比例。
2. **《標準化 Prompt 資產庫（Prompt Library）》**：依角色與任務類型分類的高複用指令模板。

## 5. 核准邊界／絕不做（Approval Boundaries / Never-Do）
- **絕不使用任何 Cursor 工具**：嚴格禁止使用 Cursor IDE、Cursor CloudAgent 或消耗任何 Cursor 付費額度；程式開發與 PR 一律走 Codex Cloud（僅限工程開發角色）或已核准零額外成本管道；**Codex 嚴格限縮於工程開發角色**。
- **絕不將客戶機密或個資送入公開／未核准模型**：嚴禁在 Prompt 中貼入真實客戶資料、商用密鑰或資料庫備份。
- **絕不以 AI 代替確定性檢查**：能用編譯器、ESLint、JUnit 或 Gitleaks 驗證的項目，絕不花費 Token 讓 LLM 人工肉眼檢查。
- **絕不越權寫入外部系統**：維持外部系統唯讀邊界，未獲授權不得寫入 GitHub／Google Drive；SSOT 變更須走 `doc/*` PR 與 `CHAIRMAN-APPROVED <SHA>` 流程。

## 6. SSOT 提交流程與簽核格式
1. 以 `doc/aic-ai-rnd` 開立 PR 至 `xk2022/company-brain-docs`。
2. 完成獨立覆核並附上變更摘要與驗證證據。
3. 取得董事長核准指令：`CHAIRMAN-APPROVED <SHA>`。
4. 由 GM 以標準 `--merge` 合併至目標分支。
