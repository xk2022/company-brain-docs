---
status: 已生效
approved_on: "2026-12-12"
approval_evidence: "[PR #18 CHAIRMAN-APPROVED 402766b](https://github.com/xk2022/company-brain-docs/pull/18#issuecomment-7626682305)"
---
# 技能切片：Spring Boot 4.2.x 後端 API 與資料存取開發 (backend_springboot.md)

> **狀態：已生效**｜核准日：2026-12-12｜證據：[PR #18 CHAIRMAN-APPROVED 402766b](https://github.com/xk2022/company-brain-docs/pull/18#issuecomment-7626682305)

> **指標**：技術選型、技術公版與前端政策以總部庫 [architecture.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/architecture.md)（XK-DOC-0045）為準；本切片只寫做法。

- **適用角色**：`DEVELOPER_AGENT`｜**配合架構**：Java 21 + Spring Boot 4.2.x

## 0. 版本鐵律（2026-12-12 董事長裁示）

- 後端固定 **Spring Boot 4.2.x（Java 21，OSS 支援至 2027/12/31；2026-12-12 董事長裁示固定為後續所有專案標準版本，取代已於 2026/06/30 結束免費支援的 3.5.x）**；新案與既有專案之新增開發一律以此為準，對齊 `xk-base@dev`（parent 4.2.x、Java 21）。
- 不得回退 3.x；實際依賴版本仍須以目標專案 Repo 之 `pom.xml` 實測並於 PR 附證據。
- 4.x 套件相容性（Jakarta／Hibernate／驅動）有疑義時，先回報 `ARCHITECT_AGENT` 評估，不自行降版。

## 1. 開發實作鐵律

1. **分層與 DTO 隔離**：嚴禁將資料庫 `Entity` 直接暴露給 `Controller` 回傳；所有輸入請求必須使用 `RequestDTO` 並加上 Jakarta Validation（`@NotBlank`、`@Email`、`@Size`）參數校驗。
2. **全域例外處理**：統一透過 `@RestControllerAdvice` 攔截業務例外與系統錯誤，回傳結構化錯誤代碼，**嚴禁將 Java Stack Trace 堆疊訊息直接回傳給前端**。
3. **資料存取安全**：使用 Spring Data JPA / MyBatis 參數化查詢，杜絕 SQL Injection；涉及多表寫入的操作必須加上 `@Transactional` 確保資料一致性。
4. **組態與機密隔離**：`application.yml` 內的資料庫密碼、SMTP 帳密與 JWT Secret 一律使用 `${ENV_VAR}` 環境變數佔位符，嚴禁寫入明文機密。

## 2. 提交審查前自測清單 (Quality Gate L1)

- 核心 Service 邏輯與 API 端點必須撰寫 JUnit 5 + MockMvc 單元/整合測試。
- 執行 `./mvnw test` 與 `./mvnw clean package -DskipTests` 全部通過，並附上完整測試報告 Log。
