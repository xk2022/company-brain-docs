---
id: XK-BIZ-001
kind: document
title: 商業模式、目標客群與服務目錄
status: 已生效
approved_on: "2026-12-12"
approval_evidence: "[PR #18 CHAIRMAN-APPROVED 402766b](https://github.com/xk2022/company-brain-docs/pull/18#issuecomment-7626682305)"
---
# 商業模式、目標客群與服務目錄 (BUSINESS_AND_CATALOG.md)

> **狀態：已生效**｜核准日：2026-12-12｜證據：[PR #18 CHAIRMAN-APPROVED 402766b](https://github.com/xk2022/company-brain-docs/pull/18#issuecomment-7626682305)

- **文件編號**：XK-BIZ-001
- **層級**：L3（商業定位與業務開發基準）

---

## 一、 核心商業模式 (Dual-Engine Revenue Model)

萬拓數位科技（XKSYSTEM）採用 **「高毛利專案建置 ＋ 穩定持續性維護（MRR）」** 雙引擎商業模式：

1. **第一引擎（網站與數位化建置）**：運用 AI 團隊高效率標準化生產（Spring Boot 4.2.x + Angular），降低開發成本。商業模式見總部庫 [02_business/](https://github.com/xk2022/xplore-kaleidoscope/tree/main/02_business/)，單案毛利率與付款條件以 [03_services/ 定價策略](https://github.com/xk2022/xplore-kaleidoscope/blob/main/03_services/pricing.md) 為準。
2. **第二引擎（售後維運與追加銷售）**：透過年度主機/SSL 代管、定期安全更新、SEO 內容優化與二期功能擴充（如 CRM、線上型錄、詢價串接），將一次性建置客戶轉化為長期訂閱制營收。

---

## 二、 目標客群畫像 (Target Market)

- **核心主力**：台灣傳統產業（製造業、精密加工、B2B 零組件、外銷貿易商）與成長期中小企業。
- **典型痛點**：官網超過 5 年未改版、手機瀏覽破版（無 RWD）、產品型錄難以搜尋、缺乏英文/多語系外銷門面、詢價表單轉換率低落。

---

## 三、 標準服務目錄 (Service Catalog)

| 服務代碼     | 服務名稱                          | 核心交付內容                                                                      | 預估標準工期 | 適用技術棧                             |
| :----------- | :-------------------------------- | :-------------------------------------------------------------------------------- | :----------: | :------------------------------------- |
| **`SVC-01`** | **企業形象官網建置（標準版）**    | 品牌首頁、關於我們、產品展示、最新消息、聯絡詢價表單、基礎 SEO 與 RWD 響應式設計  |   2 ~ 3 週   | Angular (SSG/SSR)                      |
| **`SVC-02`** | **B2B 產品型錄與後台管理系統**    | 含完整商品多維度分類篩選、規格表下載、詢價車、多語系支援與專屬後台管理系統（CMS） |   4 ~ 6 週   | Angular + Spring Boot 4.2.x              |
| **`SVC-03`** | **企業數位轉型與客製化 E 化系統** | 客戶關係管理（CRM）、線上報價/訂單追蹤系統、第三方 LINE / ERP API 串接            |  6 ~ 10 週   | Angular + Spring Boot 4.2.x + PostgreSQL |
| **`SVC-04`** | **年度網站代管、維運與 SEO 優化** | 雲端主機監控、SSL 憑證續期、定期資料庫備份、資安修補與季度官網體質健檢報告        |   年度合約   | Cloud Infra + Monitoring               |
