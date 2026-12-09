---
title: 經手紀錄格式與 PR 本文片段
kind: document
status: draft
label: 子手冊缺漏，待董事長確認
version: "0.1"
completeness: 約 80% 草稿
language: zh-TW
related:
  - STAFF_ROSTER.md
  - GM_ROUTING_MANUAL.md
  - AGENTS.md
---

# 經手紀錄格式（Handling Record）與 PR 本文片段

> 狀態：**draft**｜**子手冊缺漏，待董事長確認**｜約 80% 草稿。
> 負責：營運與專案管理部（OPS-PM 維護格式；經手紀錄稽核員 OPS-AUDIT 為提案角色，見 `STAFF_ROSTER.md` 第 7 節）。

## 1. 為什麼需要

目前所有 PR 在 GitHub 上都顯示作者 `xk2022`，看不出是哪個部門、哪個角色、哪個代理做的。為了追溯、成本控管（AI 工具月上限）與驗收，**每個任務一份經手紀錄，每個 PR 本文必須帶第 4 節的片段**。缺少片段的 PR，總經理不得驗收，也不得請董事長核准。

## 2. 適用與例外

- 適用：所有產品（Little Me、隆通／XK Logistics、FoodFlow、Rotaract、LandFlow）、共用底座（XK-BASE、XK-UPMS、XK-ADM）、官網與 Showcase、以及本倉庫與 xplore-kaleidoscope 的文件 PR。
- 歷史 PR（本格式生效前）：**不補造**。欄位填 `UNKNOWN-legacy`，註明「無經手紀錄」；只有能由 PR 連結、commit 或對話紀錄證實的欄位才可回填。
- 不得寫入：憑證、帳密、客戶個資、銀行資料、未公開客戶名稱、報價底價。範例一律合成資料。
- 時間一律標 Asia/Taipei（UTC+8）。

## 3. 每任務經手紀錄範本

存放位置（**待董事長確認**）：建議放在各產品庫的 `docs/handling/<task-id>.md`；文件與治理任務放在對應文件庫。客戶專屬內容不放進 company-brain-docs。以下為範本，`{{ }}` 為待填。

```markdown
# 經手紀錄｜{{task-id}}

## A. 基本資料
- task_id: {{例 XK-LM-0123；本倉庫範例 XK-GOV-001}}
- 標題: {{一句話}}
- 產品／模組: {{Little Me | 隆通/XK Logistics | FoodFlow | Rotaract | LandFlow | XK-BASE | XK-UPMS | XK-ADM | 官網 | Showcase | 公司治理}}
- 階段: {{6 階段之 1–6 | 上線後維護 | 階段外：開發客戶}}
- 部門: {{SALES 與行銷部 | UI/UX 與視覺設計部 | IT 技術與品保部 | 營運與專案管理部}}
- 派工者: 公司總經理　派工日期: {{YYYY-MM-DD HH:mm Asia/Taipei}}
- 派工單連結: {{連結或「對話紀錄」}}

## B. 經手者
| 順序 | 角色代號 | 執行載體 | 代理識別（agent id／run URL／session） | 起訖時間 | 做了什麼 |
| :-- | :-- | :-- | :-- | :-- | :-- |
| 1 | {{例 IT-BE}} | {{A1 | A2 | A3 | A4}} | {{agent id 或 run URL；不含任何 token}} | {{起}}–{{訖}} | {{一句話}} |
| 2 | {{獨立覆核者角色}} | {{載體}} | {{識別；不得與撰寫者同一執行個體}} | {{起訖}} | 獨立覆核 |

## C. 程式與版本（無程式的文件任務填「不適用」）
- repo: {{owner/repo}}
- 分支: {{例 cursor/xxx、feat/任務編號-主題、doc/任務編號-主題}}
- base 分支與 base SHA: {{dev | main}} / {{sha}}
- head SHA（受測版本）: {{sha}}
- PR: {{連結}}　狀態: {{draft | ready | merged | closed}}
- 合併方式與合併 commit: {{Merge Commit（兩個父節點）| Squash（僅 doc/* 至 main）}} / {{sha}}
- 異動檔案數與 Java 檔案數: {{n}} / {{n}}（Java ≥ 3 且屬重構，必須有【外部 AI 專家派工單】連結）

## D. 工時、Token 與成本
| 角色 | 實際工時（小時） | 輸入 Token | 輸出 Token | 工具與方案 | 本任務現金支出（NT$） | 歸屬的 AI 工具費用（NT$，估算） |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| {{角色}} | {{h}} | {{n 或 UNKNOWN}} | {{n 或 UNKNOWN}} | {{例 免費方案}} | {{必須為 0；非 0 須附董事長核准連結}} | {{估算或 UNKNOWN}} |

- 合計工時: {{h}}　合計 Token: {{n}}　合計新增現金支出: {{NT$0}}
- 本月 AI 工具累計對上限（每月 NT$5,000）: {{由 OPS-FIN 填；未知填 UNKNOWN，不得填 0 假裝}}
- 無法取得的數值一律填 `UNKNOWN`，不估算成實測。

## E. 測試與驗證證據
| 層級／項目 | 實際命令或做法 | 環境與受測 SHA | 結果 | 證據連結 |
| :-- | :-- | :-- | :-- | :-- |
| lint、型別檢查 | {{命令}} | {{環境／sha}} | {{PASS_LOCAL | FAIL | NOT_RUN}} | {{連結}} |
| 自動測試 | {{命令}} | {{...}} | {{...}} | {{...}} |
| 建置（含 Docker） | {{命令}} | {{...}} | {{...}} | {{...}} |
| 資安基礎檢核 | {{項目}} | {{...}} | {{...}} | {{...}} |
| 敏感資料 diff 檢查 | git diff 檢視（憑證、帳密、個資、銀行資料） | {{...}} | {{PASS | FAIL}} | {{連結}} |
| 環境（UAT 等） | {{網址（僅公開測試網址）}} | {{環境／版本}} | {{已運行 | 客戶已開始測試 | 未開始}} | {{連結}} |

- 狀態詞只用既定集合：PASS_LOCAL、DEV_INTEGRATION_PASS、CI_PASS（只限實際 CI）、L3_PASS、RELEASE_READY、L4_PASS、RELEASED、BLOCKED_CI、BLOCKED_SECURITY、RELEASE_HOLD、NOT_RUN、FAIL、WIP。未執行寫 NOT_RUN，不得寫通過。
- 資料庫移轉只在 H2 跑過、尚未在目標資料庫驗證者，必須在此明寫。

## F. 核准紀錄
| 事項 | 需要誰核准 | 核准人 | 核准時間 | 證據（連結或對話位置） |
| :-- | :-- | :-- | :-- | :-- |
| 階段簽核（1–6） | 董事長 | {{...}} | {{...}} | {{...}} |
| 合併至 main／Release／部署（UAT、PROD 各自核准） | 董事長 | {{...}} | {{...}} | {{...}} |
| 新增支出或付費升級 | 董事長 | {{無 | 姓名}} | {{...}} | {{...}} |
| 對外寄送／正式報價金額／Production DB 異動 | 董事長（標「待董事長核准後執行」） | {{...}} | {{...}} | {{...}} |
| 一般 DEV 合併（XK-DOC-0046 §2.1 持續授權） | 免逐案核准 | 持續授權 | — | {{引用 §2.1 與獨立覆核連結}} |

核准欄空白＝尚未核准。AI 角色不得代填「董事長」為核准人。

## G. 決策日誌
| 編號 | 時間 | 決策者（角色或董事長） | 選項與取捨 | 決定 | 依據（文件 ID、對話、證據） |
| :-- | :-- | :-- | :-- | :-- | :-- |
| D-001 | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |

## H. 結案檢查（OPS-PM／OPS-AUDIT 或暫代者填）
- [ ] 經手者欄位完整，且覆核者不是撰寫者
- [ ] PR 本文含第 4 節片段，且與本紀錄一致
- [ ] 工時、Token、成本已回填（缺項為 UNKNOWN 而非留空）
- [ ] 測試證據可回溯，未執行項目標 NOT_RUN
- [ ] 核准欄與實際行動一致（沒有未核准的合併、部署、花費）
- [ ] 無憑證、個資、銀行資料
```

## 4. 每個 PR 必附的本文片段

把下面整段複製到 PR 本文**最前面**。草稿 PR 也要附。填不出的欄位寫 `UNKNOWN`，不得刪欄位。

```markdown
## 經手紀錄（必填）
<!-- 缺此區塊的 PR，總經理不得驗收，也不得請董事長核准 -->
- task_id: 
- 產品／模組: 
- 部門／角色代號: <例 IT-BE>
- 執行載體: <A1 Grok 雲端編碼代理 | A2 Executor | A3 Grok Bot | A4 外部 AI 專家>
- 代理識別（agent id 或 run URL；不含 token）: 
- 派工者與派工單連結: 公司總經理 / 
- 分支: <例 cursor/xxx 或 feat/任務編號-主題> ；base: <dev|main> @ <sha>
- head SHA（受測版本）: 
- 本 PR 含 commit 數／異動檔案數／Java 檔案數: 
- 工時（小時）／Token（輸入、輸出）: 
- 本任務現金支出（NT$）: 0　　AI 工具費用（估算 NT$ 或 UNKNOWN）: 
- 測試證據（命令、環境、結果；未執行填 NOT_RUN）: 
- 資料庫移轉驗證於哪些資料庫: <例 僅 H2 | 目標資料庫已驗證 | 不適用>
- 獨立覆核者（角色、識別；不得是撰寫者）: 
- 核准需求: <無 | 階段簽核 | 合併 main | Release | 部署 | 付費 | 紅線項目>　核准證據連結: 
- 決策紀錄連結（經手紀錄 §G）: 
- 外援派工單（Java ≥ 3 檔重構）: <不適用 | 連結>
- 合併方式（預計）: <Merge Commit | Squash（僅 doc/* 至 main）>
- [ ] 本 PR 無憑證、帳密、客戶個資、銀行資料（已檢視 git diff）
- [ ] 紅線項目（對外寄送、正式報價金額、Production DB 異動）只含草稿並標「待董事長核准後執行」
- [ ] 完整經手紀錄已存放於: 
```

### 4.1 Commit 結尾（建議）

每個 commit 訊息結尾加兩行，讓 `git log` 也能追溯經手者（PR 作者顯示 `xk2022` 時仍有效）：

```text
Task-Id: <task_id>
Handled-By: <角色代號>/<載體代號>/<代理識別>
```

### 4.2 範例（合成資料，非真實任務）

```markdown
## 經手紀錄（必填）
- task_id: XK-DEMO-0001
- 產品／模組: 範例產品
- 部門／角色代號: IT 技術與品保部 / IT-FE
- 執行載體: A1 Grok 雲端編碼代理
- 代理識別（agent id 或 run URL；不含 token）: agent-demo-0001（範例）
- 派工者與派工單連結: 公司總經理 / （範例，無連結）
- 分支: cursor/demo-0001 ；base: dev @ 0000000
- head SHA（受測版本）: 1111111
- 本 PR 含 commit 數／異動檔案數／Java 檔案數: 3 / 5 / 0
- 工時（小時）／Token（輸入、輸出）: 2.0 / UNKNOWN、UNKNOWN
- 本任務現金支出（NT$）: 0　　AI 工具費用（估算 NT$ 或 UNKNOWN）: UNKNOWN
- 測試證據: npm run lint 通過（PASS_LOCAL）；npm test 通過（PASS_LOCAL）；建置 NOT_RUN
- 資料庫移轉驗證於哪些資料庫: 不適用
- 獨立覆核者: IT-REVIEW（提案角色，暫代：IT-SEC）/ agent-demo-0002（範例）
- 核准需求: 無（一般 DEV 合併，XK-DOC-0046 §2.1）　核准證據連結: 不適用
- 決策紀錄連結: （範例）
- 外援派工單: 不適用
- 合併方式（預計）: Merge Commit
- [x] 本 PR 無憑證、帳密、客戶個資、銀行資料（已檢視 git diff）
- [x] 紅線項目只含草稿並標「待董事長核准後執行」
- [x] 完整經手紀錄已存放於: （範例）
```

## 5. 誰來填、誰來查

| 動作 | 角色 | 時點 |
| :-- | :-- | :-- |
| 開任務、填 A 區與派工單連結 | 公司總經理 | 派工時 |
| 填 B、C、D、E 區與 PR 片段 | 實作角色（IT／UX／SA／OPS 各角色） | 開 PR 當下與每次重要推送後 |
| 獨立覆核並填 B 區第二列 | 覆核者（IT-REVIEW 提案；核准前暫代見名冊） | 合併前 |
| 填 F 區核准紀錄 | 總經理轉錄董事長的核准；AI 不得代填核准人 | 核准後即時 |
| 填 D 區累計與 AI 工具月上限 | OPS-FIN | 每月結 |
| 結案檢查 H 區、抽查缺漏 | OPS-PM；OPS-AUDIT 核准後接手 | 結案時與每週 |

總經理驗收 PR 時先看片段是否齊全；缺漏就退回，不替實作者補寫。

## 6. 倉庫層級落實（**待董事長核准後**才由 IT 部門執行，本 PR 不包含）

- 在各產品庫與文件庫新增 `.github/pull_request_template.md`，內容為第 4 節片段。
- 不新增 GitHub Actions 檢查（V8／V9 規範：工作分支與 dev 不觸發 CI；不新增 App、PAT 或憑證）；片段是否齊全由總經理與 OPS-AUDIT 人工核對。
- 是否把此格式升級為 xplore-kaleidoscope 正式規範（需 `pending` 流程與 XK 文件 ID），由董事長決定。

## 7. 待確認

- 經手紀錄存放位置與保存期限。
- 代理識別的標準寫法（agent id、run URL 或 session 名稱）。
- task_id 編碼規則（現行任務單編號是否沿用）。
- Token 與費用如何取得（各平台是否提供用量報表）；取得前一律填 `UNKNOWN`。

## 變更紀錄

- 2026-12-10 初稿（draft，約 80%），待董事長確認。
