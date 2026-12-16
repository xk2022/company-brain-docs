---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
points_to: "xk2022/xplore-kaleidoscope 06_engineering/architecture.md"
---
# 工程開發指引指標頁 (ENGINEERING_STANDARDS.md)

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **文件編號**：XK-DEL-002
- **層級**：C3（工程指引指標頁；本頁不自訂開發鐵律）
- **對齊決議**：DEC-04（開發準則指標化）、DEC-10（技術棧對齊 `XK-DOC-0045`）

---

## 一、 權威來源與效力聲明（DEC-04）

本頁僅為指標頁。**所有開發、分支集與命名（APP／SHOP／SAAS 八分支；LP／CORP／BRAND 精簡版；`<type>/<編號>-<slug>`）、合併與發布鐵律，一律直接引用並服從 `xk2022/xplore-kaleidoscope` 內 `status: confirmed` 之下列文件；凡本庫（`company-brain-docs`）任何文字與之抵觸者無效**，並須依 `DOCUMENT_GOVERNANCE.md` 第 1 節優先順序處理，無法判定時標註「待確認」並請示董事長。

| 主題                                              | 權威文件（`xplore-kaleidoscope`）                     | 路徑                                        |
| :------------------------------------------------ | :----------------------------------------------------- | :------------------------------------------ |
| 任務、分支（含專案類型分支集與命名）、合併與發布晉升 | `XK-DOC-0046`（任務、分支與合併）                      | `06_engineering/development-workflow.md`    |
| AI 跨庫開發與文件維護最高準則                     | `XK-DOC-0017`（`AGENTS.md`）                         | `AGENTS.md`                                 |
| 架構選擇與前端選型                                | `XK-DOC-0045`（架構選擇與系統分工）                    | `06_engineering/architecture.md`            |

引用時一律以上述文件之**現行 `confirmed` 版本**為準，本庫不複製其條文，以免版本漂移。

---

## 二、 技術公版與前端政策（指標）

> **指標**：技術公版（Spring Boot 4.2.x／Java 21、PostgreSQL 17.x、DB TLS）與前端技術治理政策以總部庫 [architecture.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/architecture.md)（XK-DOC-0045）為準；本頁不重述版本號或選型。

---

## 三、 本庫保留之最低底線（不與上列文件抵觸）

1. **禁止佔位符與省略程式碼**：不得留下 `// TODO: implement later`、`...rest of code` 或假資料敷衍核心邏輯。
2. **禁止吞掉例外（Empty Catch）**：錯誤處理須有明確日誌與友善提示。
3. **型別與輸入安全**：前端 TypeScript 嚴禁濫用 `any`；Spring Boot 外部輸入須經 DTO Validation。
4. **環境組態分離**：嚴禁寫死網域、Port、API Key 或資料庫帳密；一律以環境變數注入，正式與 UAT 憑證依 `SECURITY_AND_PRIVACY.md` 不入庫，僅留 `env-links.md` Google Drive 連結。
5. **發布核准**：UAT 與 Production 之每次發布皆須呈報董事長人工核准（見 `AUTHORITY_AND_APPROVAL.md`）。
6. **頁尾品牌簽名**：以總部庫 [testing-and-release.md §2](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/testing-and-release.md) 為準。
