---
status: 已生效
approved_on: "2026-12-12"
approval_evidence: "[PR #21 CHAIRMAN-APPROVED 01c3bf5](https://github.com/xk2022/company-brain-docs/pull/21#issuecomment-7630401278)"
---
# 技能切片：系統架構設計與技術棧自動選型 (system_and_db_arch.md)

> **狀態：已生效**｜核准日：2026-12-12｜證據：[PR #21 CHAIRMAN-APPROVED 01c3bf5](https://github.com/xk2022/company-brain-docs/pull/21#issuecomment-7630401278)

> **指標**：技術選型、技術公版與前端政策以總部庫 [architecture.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/architecture.md)（XK-DOC-0045）為準；本切片只寫做法。

- **適用角色**：`ARCHITECT_AGENT`｜**階段定位**：**Stage 3 必須製作（必做產出檔案）**
- **標準模板**：`xk2022/xplore-kaleidoscope` `11_templates/stage3-architect-mandatory-architecture-template.md`（實作檔依 R2 落於專案倉 `docs/`）
- **依據規範**：`XK-DOC-0045`（前端技術標準）、`XK-DOC-0023` 方案 B（資安與高機密客戶隔離）

---

## 0. Stage 1 PRD 技術可行性審查與簽核（必做項目）

收到 `SALES_AGENT` 提交之《專案簡報與功能規格書（PRD）》後，`ARCHITECT_AGENT` **必須執行技術可行性評估**，確認需求無架構衝突、技術棧可落地且非功能性需求明確，並於 **PRD 第五節「規格凍結簽核」欄**填寫 `PASS` 或 `待補充`（若為 `待補充`，須具體列出技術前提與調整建議退回 `SALES` 補齊）。未取得此項 `PASS`，`GM` 不得凍結規格。

---

## 1. 前端技術棧商業自動選型決策矩陣 (`XK-DOC-0045` & `DEC-10`)

`ARCHITECT_AGENT` 必須根據專案商業屬性與客戶條件，自動判定前端技術棧並指定後續 `DEVELOPER_AGENT` 應掛載的微技能切片：

| 專案類型與商業情境                                                                    | 選定前端技術棧           | 後續派工掛載之技能切片                               | 商業與技術決策理由                                                            |
| :------------------------------------------------------------------------------------ | :----------------------- | :--------------------------------------------------- | :---------------------------------------------------------------------------- |
| **1. 企業形象官網 / B2B 產品型錄**<br>_(預設標準主力：`SVC-01`、`SVC-02`)_            | **Next.js** (SSR/SSG)    | `engineering/frontend_nextjs.md`                     | 拚高毛利、強 SEO 索引與快速交付，最大化外銷買家搜尋曝光。                     |
| **2. 純互動型 Web APP / 內部操作工具**<br>_(無公開 SEO 需求之 SPA)_                   | **React + Vite**         | `engineering/frontend_nextjs.md` _(沿用 React 規範)_ | 輕量、編譯極速，專注於流暢的單頁互動與操作體驗。                              |
| **3. 大型企業指定 / 高度複雜 E 化系統**<br>_(客戶指定或配合內部 Java 團隊：`SVC-03`)_ | **Angular** (Standalone) | `engineering/frontend_angular.md`                    | 嚴格強型別架構、易於大型企業內部 IT 團隊接手維護（高機密專案嚴禁進外部 AI）。 |

- **後端與資料庫預設標準**：**Java 21 + Spring Boot 4.2.x（Java 21，OSS 支援至 2027/12/31；2026-12-12 董事長裁示固定為後續所有專案標準版本，取代已於 2026/06/30 結束免費支援的 3.5.x）**（`Controller ➔ Service ➔ Repository` 分層）＋ **PostgreSQL 17.x**（主力資料庫，**2026-12-12 董事長核准 [t508u] 正式鎖定**；最新小版 `17.12`，官方支援至 **2029/11/08**；視流量搭配 Redis 快取）。

---

### 1.1 資料庫版本鎖定與升級原則（2026-12-12 董事長核准 [t508u]）

1. **版本鎖定**：標準資料庫版本為 **PostgreSQL 17.x**；架構規格書與專案倉 `pom.xml`／容器映像須標明 17.x，不得逕自改用其他大版本。
2. **小版本升級原則**：17.x 內小版本隨官方安全修補滾動更新；升級後須重跑該專案既有測試與 SCA 掃描並留存證據。
3. **大版本路線**：**PostgreSQL 18.x**（官方支援至 2030/11/14）列為 **2027 下半年新案評估選項**，升版須另呈董事長核准；**19.0** 剛發布，不採用。
4. **實作驗證**：Little Me（`XKS-2026-0002`）與御品園便當（`XKS-2026-0003`）已以 PostgreSQL 17.12 完成整合測試驗證。

## 2. Token 節約鐵律：藍圖先行（Blueprint-First）

在 `DEVELOPER_AGENT` 撰寫任何程式碼前，`ARCHITECT_AGENT` **必須套用 `11_templates/stage3-architect-mandatory-architecture-template.md`** 產出以下三張精簡 **Mermaid 圖表**（取代冗長文字描述，壓縮下游上下文）：

1. **ER Model (`erDiagram`)**：明確定義資料表名稱、主鍵/外鍵關聯與核心欄位型別。
2. **業務狀態圖 (`stateDiagram-v2`)**：定義核心單據狀態流轉（如詢價單：待處理 ➔ 已聯繫 ➔ 已報價）。
3. **前後端交互時序圖 (`sequenceDiagram`)**：明確定義前端呼叫 Spring Boot API 的順序與驗證節點。

---

## 3. 資料庫與 API 強制安全規範

1. **API 契約統一**：統一回傳格式 `{ code, message, data, timestamp }`，嚴格區分公開 API（`/api/public/**`）與管理後台 API（`/api/admin/**`）。
2. **資料庫設計鐵律**：所有資料表必備 `id`、`created_at`、`updated_at` 與軟刪除標記 `is_deleted`；高頻查詢欄位（分類、語系）必須建立複合索引。
3. **資安內建**：後台 API 強制採 Spring Security + JWT 驗證；公開詢價表單必須配置 Rate Limiting 與驗證碼防機器人灌水機制。
4. **資料庫連線 TLS 與憑證演算法檢查**：
   - [ ] 生產與測試託管資料庫連線是否強制 `sslmode=verify-full`（驗證憑證鏈與主機名稱）？
   - [ ] 是否強制 `channelBinding=require`（防止 SCRAM 認證遭中間人降級）？
   - [ ] DB 伺服器 TLS 憑證是否為 **RSA 或 ECDSA**，且**未使用 Ed25519**（防範 `CVE-2026-53712`／SCRAM-SHA-256-PLUS 降級）？
   - [ ] pgJDBC 是否為最新修補版並已執行 OSV 掃描？現行 `42.7.15` 內嵌 SCRAM 之 `CVE-2026-53712` 依各案已核准風險接受單（`SCA-EX-001`）以上述補償控制管理，修補版（預期 `42.7.16`）釋出後 14 天內升版。
   - [ ] 資料庫帳密、連線字串實值與憑證是否未寫入儲存庫（`XK-DOC-0023` 方案 B）？

---

## 參考

- `XK-DEC-0011`（`xplore-kaleidoscope/10_decisions/XK-DEC-0011-postgresql-17-and-db-tls-standard.md`）：PostgreSQL 17.x 鎖版與資料庫連線 TLS／憑證安全標準（2026-12-12 董事長核准 [t508u]；候選，待該 PR 合併生效）。

- [XK SYSTEM 公司級核心 ER 藍圖](https://github.com/xk2022/xplore-kaleidoscope/blob/main/20_memory/01_COMPANY/company-core-er-blueprint.md)：公司核心實體與關聯、PM 快速派工判定矩陣（存於 `xplore-kaleidoscope/20_memory/01_COMPANY/`，XS-53）。
