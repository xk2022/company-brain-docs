---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
---
# 任務派工與交接範本（TASK_HANDOFF.md）

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **用途**：GM 派工給部門、部門之間經 GM 交接時使用。AI 助理與真人員工同一格式。
- 正式工單 YAML 仍用 [TASK_AND_WORK_ORDER.yaml](TASK_AND_WORK_ORDER.yaml)；本頁是派工訊息與交接包的最小欄位。

## 1. 派工單（GM → 部門，一次給齊）

```text
【派工】<任務編號> <任務名稱>
指派部門：<部門>（唯一主責）｜獨立覆核：<部門或 N/A>
1. 目標與驗收標準：
2. 範圍／檔案路徑（含完整 repo URL 與分支）：
3. 要對齊的規範：
4. 核准邊界（不可做／須先核准）：
5. 期限與預算上限：
6. 回報：≤10 行（結論、阻塞、需董事長拍板項、文件位置）
```

## 2. 承接訊息（部門 → 自己的視窗或原派工管道）

> **指標**：承接訊息格式屬全體 Bot 通用協作協定，以 PCS [protocols/communication.md](https://github.com/xk2022/personal-chief-of-staff/blob/main/protocols/communication.md) 為準；以下為範例，衝突時依 PCS。

```text
[接收到<派工者>指派的任務]
<30–50 字簡述任務與預計交付>
```

## 3. 回報（部門 → GM，≤10 行）

```text
結論：
阻塞：
需董事長拍板：
文件／PR 位置：
證據：<日誌、截圖、Hash 或 NOT_VERIFIED>
```

## 4. 交接包欄位與退件條件

| 欄位 | 必填內容 | 缺件時 |
| --- | --- | --- |
| 識別與來源 | 任務編號（GM 配號）、來源、關聯任務 | 非 GM 編號或來源不明 → 退回 GM |
| 目標與範圍 | 可驗交付物、In-Scope／Out-of-Scope | 目標模糊或私改凍結範圍 → 退件 |
| 主責與覆核 | 唯一 owner、獨立 reviewer | 自寫自審 → 阻擋 |
| 輸入與依賴 | 凍結 PRD／契約／設計版本、檔案與 SHA | 前置未完成 → 不得開始受影響工作 |
| 工具與資料 | 允許的工具、repo／分支、資料分類 | 缺授權或敏感資料未檢核 → BLOCKED |
| 時程與成本 | 期限、預算上限、實際成本 | 未知寫 UNKNOWN，不填假數字 |
| 驗收與證據 | 檢查方法、預期結果、原始日誌／Hash／截圖 | 只有口頭完成 → 不得 PASS |
| 核准與阻擋 | 必要核准、指定 SHA／環境、既有阻擋 | 舊核准不可套用新 Head |

缺件回覆須列明缺哪個欄位、依據與補件者，以及可先做的無依賴工作。承接訊息只代表收件，不代表完成或驗收。
