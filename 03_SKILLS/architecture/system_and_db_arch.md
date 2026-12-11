# 技能切片：Spring Boot 3.x + Angular 系統架構設計 (system_and_db_arch.md)

- **適用角色**：`ARCHITECT_AGENT`｜**產出物**：《系統架構與資料庫設計規格書》

## 1. 標準技術棧選型基準

- **前端框架**：Angular（採 Standalone Components 架構、TypeScript 嚴格模式、SSR/SSG 優化官網 SEO）。
- **後端框架**：Java 17/21 + Spring Boot 3.x（RESTful API 分層架構：`Controller ➔ Service ➔ Repository`）。
- **資料庫與快取**：PostgreSQL / MySQL（關聯式主資料），視流量需求搭配 Redis 快取。

## 2. 架構設計強制規範

1. **API 契約先行**：必須定義統一回傳信封格式 `{ code, message, data, timestamp }` 與標準 HTTP 狀態碼，明確區分公開官網 API（`/api/public/**`）與後台管理 API（`/api/admin/**`）。
2. **資料庫設計鐵律**：所有資料表必須包含 `id`、`created_at`、`updated_at` 與軟刪除標記 `is_deleted`；高頻查詢欄位（如產品分類、語系代碼）必須建立複合索引。
3. **資安預設**：後台 API 強制採 Spring Security + JWT 驗證，公開詢價表單必須設計 Rate Limiting 與驗證碼防機器人灌水機制。
