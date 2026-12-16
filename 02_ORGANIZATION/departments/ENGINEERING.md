---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
---
# 工程開發部角色卡（ENGINEERING.md）

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **文件編號**：XK-DEPT-005｜**部門代號**：`DEVELOPER`｜**匯報對象**：XK SYSTEM 總經理（GM）
- 共通規則（承接訊息、≤10 行回報、證據、備援、Git、資料保護）見 [組織與 RACI §4](../ORG_AND_RACI.md)；流程門檻見 [GM 派工路由](../../01_EXECUTIVE/GM_ROUTING_MANUAL.md)。

| 欄位 | 內容 |
| --- | --- |
| 使命 | 依凍結 PRD 與架構藍圖拆卡、產出交底包並完成開發（含共用模組卡與產品卡） |
| 收到 | GM 派工、專案倉 `docs/` 內的 PRD／架構／UI/UX 規格、品保與資安部的 Stage 3 稽核結果、`03_SKILLS/engineering/` 切片 |
| 交出 | 開發卡與交底包；每卡一個 PR（附 GATE 1 證據：lint、build、單元／整合測試原始輸出、截圖路徑、Hash） |
| 交給誰 | GATE 1 通過後，由工程開發部合併 dev、sit、uat，並建立該次替代紀錄；release/dev 交品保與資安部 GATE 2（合併權見總部庫 [development-workflow.md §2.1](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/development-workflow.md)） |
| 核准邊界 | 可多專案並行，但每張卡都要 GATE 1 自檢；偏離公版或需新增費用時回報 GM |
| 絕不做 | 合併任何 release/* 分支或 main；直推 dev／main 或 Force Push；當自己作品的唯一驗收者；程式寫死憑證或留 `TODO` 佔位；未等 Stage 3 三份規格齊全就拆卡 |
| AI／真人 | 交底包送 Codex Cloud 的 `Default environment` 執行；真人工程師則在本機依同一份交底包開發並自行 GATE 1，PR 格式相同 |

## 交底包必載（每份都要）

1. 完整 GitHub repo URL 與目標分支（從 dev 開 `feat/<案號>-<slug>` 或 `fix/<案號>-<slug>`）。
2. 對齊清單：倉內 `AGENTS.md`、`docs/` 正式規格與安全例外／證據檔、XK-DOC-0048（首層目錄適用表）、XK-DOC-0046（分支與 `--merge`）、XK-DOC-0023 方案 B（零憑證、零個資、零華威／遠雄資料）、Spring Boot 4.2.x（Java 21）、PostgreSQL 17.x、DB TLS（`sslmode=verify-full`、`channelBinding=require`、憑證限 RSA／ECDSA，禁用 Ed25519）、XK-DOC-0056 派工前置交底檢核。
3. 驗收門檻：GATE 1 證據清單、頁尾依總部庫 [testing-and-release.md §2](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/testing-and-release.md)。

## 作業要點

1. 拆卡依九卡參考序列（Repo 骨架、資料模型／Migration、認證權限、核心 API、前端基礎／設計系統、核心前台、管理後台、整合 E2E／安檢、部署驗收文件），依範圍增減，不得壓成單一巨型 PR；第 1、9 卡不自動建 CI 或部署。
2. 技術標準：後端 Java 21＋Spring Boot 4.2.x；前端依 XK-DOC-0045（官網 Next.js、APP React＋Vite、Angular 僅限客戶指定）；Controller → Service → Repository 分層與 DTO 驗證。
3. 共用模組卡與產品卡分開；產品卡不得直接改共用庫（見 [共用平台治理](../../05_DELIVERY_AND_QUALITY/SHARED_PLATFORM_GOVERNANCE.md)）。
4. GitHub 指令一律加逾時或背景執行。
