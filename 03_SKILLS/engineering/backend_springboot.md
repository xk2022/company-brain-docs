# 技能切片：Spring Boot 3.x 後端 API 與資料存取開發 (backend_springboot.md)

- **適用角色**：`DEVELOPER_AGENT`｜**配合架構**：Java 17/21 + Spring Boot 3.x

## 1. 開發實作鐵律

1. **分層與 DTO 隔離**：嚴禁將資料庫 `Entity` 直接暴露給 `Controller` 回傳；所有輸入請求必須使用 `RequestDTO` 並加上 Jakarta Validation（`@NotBlank`、`@Email`、`@Size`）參數校驗。
2. **全域例外處理**：統一透過 `@RestControllerAdvice` 攔截業務例外與系統錯誤，回傳結構化錯誤代碼，**嚴禁將 Java Stack Trace 堆疊訊息直接回傳給前端**。
3. **資料存取安全**：使用 Spring Data JPA / MyBatis 參數化查詢，杜絕 SQL Injection；涉及多表寫入的操作必須加上 `@Transactional` 確保資料一致性。
4. **組態與機密隔離**：`application.yml` 內的資料庫密碼、SMTP 帳密與 JWT Secret 一律使用 `${ENV_VAR}` 環境變數佔位符，嚴禁寫入明文機密。

## 2. 提交審查前自測清單 (Quality Gate L1)

- 核心 Service 邏輯與 API 端點必須撰寫 JUnit 5 + MockMvc 單元/整合測試。
- 執行 `./mvnw test` 與 `./mvnw clean package -DskipTests` 全部通過，並附上完整測試報告 Log。
