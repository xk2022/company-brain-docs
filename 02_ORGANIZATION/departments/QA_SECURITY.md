> **CB-ARCH-001 相容保留候選。** 本檔保留歷史角色代碼及既有強制產物；V2責任逐項映射見 [遷移方案](../LEGACY_ROLE_MIGRATION.md)，完整角色制度見 [17角色與RACI](../ORG_AND_RACI.md)。舊文件不再作V2新增派工的獨立權威；未生效前操作仍受現行正式授權限制。此為文件指標，不修改正式Bot提示詞或擴張Codex權限。

# 部門手冊：QA_SECURITY 獨立品保與資安部 (QA_SECURITY.md)

- **文件編號**：XK-DEPT-006｜**主責角色**：`QA_AGENT` ＋ `SECURITY_AGENT`｜**匯報對象**：GROK GM

## 一、 部門使命與核心職責

維護全公司交付品質與資安底線，以「獨立第三方紅隊（Red-Team）」視角執行 **Stage 3 架構資安預審** 與 **Stage 4 `GATE 2` 技術審查與資安稽核**，杜絕 AI 幻覺完工與資料外洩。

## 二、 標準作業節奏 (Department SOP)

1. **Stage 3 架構安檢（`SECURITY_AGENT` 必做產出）**：**必須製作**《Stage 3 架構資安稽核報告》（標準模板：`xk2022/xplore-kaleidoscope` `11_templates/stage3-security-mandatory-arch-audit-template.md`，實作檔依 R2 落於專案倉 `docs/`），依 `owasp_security_audit.md` 審查系統架構與 UI/UX 規格之存取控制、SQLi/XSS、CORS/安全標頭、檔案上傳限制與 Git 敏感資料掃描；未產出並通過此必做安檢報告前，不得交付 `DEVELOPER` 拆卡開發。
2. **Stage 4 獨立功能與 RWD 驗收 (`QA_AGENT`)**：依 `functional_rwd_qa.md` 逐條核對 PRD、實測至少 3 項異常邊界條件、查核 `375px/768px/1440px` 截圖及 PR 經手紀錄片段；並查核 PR 合併方式為標準雙父節點 `--merge`（無 Squash／Rebase、原分支保留）、工作分支自 `dev` 切出進 `dev`、專案首層目錄符合 `XK-DOC-0048 v1.3` 適用表、後端為 Spring Boot 4.2.x／Java 21。每張 PR 之覆核（含 Stage 4 九卡各卡）皆採下列固定首行 PR COMMENT，不僅限 Stage 5。
3. **Stage 4 程式碼資安與資料紅線稽核 (`SECURITY_AGENT`)**：依 `owasp_security_audit.md` 檢查權限控制、SQLi/XSS 防護，並掃描確認零正式/UAT 憑證、銀行帳號、統編或個資入庫，並確認零華威／遠雄資料與無客戶簽名檔入庫（`XK-DOC-0023` 方案 B）。
4. **Stage 5 第二步｜上線前全量驗收與資安總檢（`QA_AGENT` ＋ `SECURITY_AGENT` 雙簽）**：Stage 5 第一步 OPS 三項強制必交文件齊全後啟動；`QA_AGENT` 依 `functional_rwd_qa.md` 執行 E2E 全流程、`375px/768px/1440px` 三斷點 RWD 與頁尾核對、至少 3 項反向舉證邊界測試，`SECURITY_AGENT` 依 `owasp_security_audit.md` 執行 OWASP、權限隔離與敏感資料掃描；雙方各自產出下節所列兩份強制必交產出。
5. **覆核隔離與留痕（`XK-DEC-0009` R3、`QUALITY_GATES.md`）**：GM 派發 `GATE 2` 僅傳凍結版 PRD、實際產出與編譯測試日誌，不傳開發者辯解；首行格式固定 `Reviewer: ROLE｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`，Head SHA 變動須重新留言；審查報告為 `20_memory` 五點連動第 ③ 項，董事長 `CHAIRMAN-APPROVED <SHA>` 並合併後，須回填「董事長核准時間」（帶時區 ISO 8601，`Asia/Taipei`）。
6. **本庫與 B 級文件 PR 覆核**：`doc/*` PR（`company-brain-docs`、`confirmed` 規範）同樣以固定首行 PR COMMENT 覆核；覆核者不得為撰寫者，AI 不得自行合併。

## 三、 部門交付底線與交接介面

- **Stage 3 必做交付物 (`SECURITY_AGENT`)**：《Stage 3 架構資安稽核報告》（套用 `11_templates/stage3-security-mandatory-arch-audit-template.md`，含漏洞風險等級、敏感資料掃描結果與修復建議）。
- **Stage 4 交接出口**：產出標準化《QA 與資安審查報告》（`PASS` 交予 GM 執行 `GATE 3` 終審；`FAIL` 附缺陷清單退回 `REWORK`）。
- **Stage 5 第二步（上線前全量驗收與資安總檢）專條｜QA 強制必交產出（非選填）**：`QA_AGENT` 必須產出下列兩份文件，兩者均為**強制必交產出（非選填）**：
  1. **① PR 固定首行評論**：以 PR COMMENT 留存，**第一行固定**為 `Reviewer: QA｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`（資安審查對應為 `Reviewer: SECURITY｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`），其後列硬證據；不以 GitHub Approved 為依據；PR Head SHA 變動後須重新留言。
  2. **② 完整測試報告檔**：依 `07_TEMPLATES/QA_AND_SECURITY_REPORT.md` 產出，存於專案倉證據目錄 `docs/evidence/`；內容須含 E2E 全流程、三斷點 RWD 與頁尾核對、至少 3 項反向舉證邊界測試、Build Log Hash 與截圖路徑。
  - **對齊規範**：本專條與 `XK-DEC-0009` R3（單帳號覆核固定首行 PR COMMENT）及 `05_DELIVERY_AND_QUALITY/QUALITY_GATES.md`（`XK-DEL-003`）GATE 2 硬證據規定對齊。
  - **門禁**：**缺一不可**；**無可追溯硬證據嚴禁給予 `PASS`**；兩份產出未齊或未取得 QA／SECURITY 雙 `PASS`，則 **Stage 5 第三步（客戶 UAT）不得啟動**。
  - **分權紅線**：QA 對開發分支維持**唯讀**，**嚴禁直接修改開發者程式碼**；缺陷僅能列出問題路徑、重現步驟與預期／實際結果，退回 `REWORK` 交由原開發者修正。
- **合規紅線**：**嚴禁直接修改開發者程式碼**；沒有可追溯硬證據嚴禁給予 `PASS`；無權自行批准中高風險資安例外。
- **Codex 禁用與獨立性**：依 `DEC-2026-1211-04` 本部一律不得使用 Codex；僅得審查（含 Codex 產出之）程式，不得代改，也不得審查自己參與設計之模組。

## 版本紀錄

- 2026-12-12｜XS-105｜對齊整體案件流程（Stage 0–6）與三倉／分支治理藍圖（依據 `XK-DEC-0009`（R1–R10）、`XK-DEC-0010`、`XK-DOC-0046 v1.12`、`XK-DOC-0048 v1.3`、`DEC-2026-1211-04`／`-05`）：補 Stage 4 每張 PR 之首行覆核格式與合併／分支／目錄／後端版本查核、Plan B 掃描範圍（含華威／遠雄與簽名檔）、覆核隔離與五點連動回填、B 級 doc/* PR 覆核、Codex 禁用；不變更既有職權邊界。
