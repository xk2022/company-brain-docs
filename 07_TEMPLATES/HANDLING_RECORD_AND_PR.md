---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
---
# 經手紀錄標準格式、PR 必附片段與結案毛利結算 (HANDLING_RECORD_AND_PR.md)

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **依據規範**：`ops-dept/handling-record-format.md`（升級 v1.0 正式版）、`SECURITY_AND_PRIVACY.md`（嚴禁寫入報價底價）。

---

## 一、 Pull Request 本文最前方必附片段 (PR Header Snippet)

所有提交至 `company-brain-docs`、`xplore-kaleidoscope` 或各案獨立專案 Repo 的 Pull Request，**本文最上方必須貼上以下片段**（缺少此片段者，總經理不得驗收，亦不得呈報董事長合併 `main`）：

```markdown
### 📋 XKSYSTEM 任務經手與稽核紀錄 (Handling Record)

- **任務編號 (Task ID)**：`XKS-2026-XXXX`
- **關聯專案 (Project)**：`PROJ-2026-XXX`（〔專案名稱〕）
- **任務主責 (Owner)**：`DEVELOPER_AGENT`（載入技能：〔技能切片檔名，例：`backend_springboot.md`〕）
- **獨立覆核 (Reviewer)**：`QA_AGENT` / `SECURITY_AGENT`（審查結論：`PASS`；另以 PR COMMENT 固定首行 `Reviewer: ROLE｜Head SHA｜PASS/FAIL｜GATE2 隔離` 留存，`XK-DEC-0009` R3）
- **董事長核准**：PR COMMENT `CHAIRMAN-APPROVED <SHA>`（`<SHA>` ＝ 合併時 PR Head SHA；合併一律 `--merge`）；適用 `uat`、`release/uat`、`main`、`release/prod` 合併，其餘分支的合併權與合併前紀錄依總部庫 [development-workflow.md §2.1](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/development-workflow.md) 與 [branch-protection-substitute-record.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/branch-protection-substitute-record.md)
- **累計 AI 成本 / 返工次數**：`$0.45 USD` / `0 次返工`
- **硬證據索引 (Evidence)**：`Build Log Passed` ｜ `Unit Tests 18/18 Passed` ｜ `RWD Screenshots Verified`
- **資安自檢聲明**：已確認本次變更未包含正式與 UAT 環境之帳密／憑證／Token（環境資訊僅引用專案夾 `env-links.md` 之 Google Drive 權限連結）、銀行帳號、統編、客戶個資（姓名以外）及公司報價底價，且未包含華威／遠雄相關專案之任何資料、規格或程式碼進入外部 AI 或未授權空間。
```

---

## 二、 專案結案毛利結算表 (Project Closure Profitability Summary)

_(於 Stage 6 結案時由 `OPS_AGENT` 填寫並寫入 `xplore-kaleidoscope/20_memory/03_PROJECTS/` 專案紀錄，供 `CEO_DASHBOARD` 彙整)_

- **專案編號與名稱**：`PROJ-2026-XXX` — 〔專案名稱〕
- **客戶簽約報價金額**：NT$ **\_\_**
- **直接成本明細**：
  1. AI Token / API 累計實際成本：NT$ **\_\_**（約 $\_\_\_\_ USD）
  2. 雲端主機 / 網域 / 第三方工具直接成本：NT$ **\_\_**
  3. 人工監督與外部協作直接成本：NT$ **\_\_**
- **專案實際毛利額**：NT$ **\_\_**
- **AI 專案實際毛利率**：**\_\_\_\_%**（健康燈號：🟢 ≥ 75% / 🟡 60%~74% / 🔴 < 60%）
- **售後維運提醒設定**：已設定於 `YYYY-MM-DD`（上線滿 9 個月）自動觸發年度續約與 SEO/功能追加銷售提案。
- **保固到期銜接提醒設定**：已設定於 `YYYY-MM-DD`（**3 個月免費保固到期前 30 天，即正式上線滿 2 個月**）自動觸發「月費維運合約草稿產出與提案提醒」：由 `OPS`（`OPS_AGENT`）產出《月費維運合約草稿》（服務範圍、支援時數、回應時間依個案約定，不承諾 24/7，依 `XK-DOC-0043`）→ 呈 GM 審核 → 呈董事長核准 → 核准後由 `OPS` 聯同 `SALES` 主動向客戶提案簽署，**不得出現保固到期後之維運空窗**。
