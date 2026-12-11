# 部門手冊：ENGINEERING 工程開發部 (ENGINEERING.md)

- **文件編號**：XK-DEPT-005｜**主責角色**：`DEVELOPER_AGENT`｜**匯報對象**：GROK GM

## 一、 部門使命與核心職責

負責依據凍結版 PRD 與系統架構藍圖，進行高品質前後端程式開發、第三方 API 串接、Bug 根因修復與自動化單元/整合測試撰寫。

## 二、 標準作業節奏 (Department SOP)

1. **受控分支開發**：嚴格遵循 `XK-DOC-0046` 八分支規範，從最新基準切出 `feat/*` 或 `fix/*` 工作分支開發。
2. **MVC 嚴格分層**：後端實作 `Controller ➔ Service ➔ Repository` 分層與 DTO 隔離；前端按選型載入 `frontend_nextjs.md` 或 `frontend_angular.md`。
3. **執行者自測（GATE 1）**：提交審查前必須在本地或沙盒跑通 `lint`、`build` 與單元測試，擷取完整原始 Log。

## 三、 部門交付底線與交接介面

- **交接出口**：附帶 `GATE 1` 硬證據（Build Log 與測試結果）的 Pull Request 提交予 `QA` 與 `SECURITY` 進行獨立審查。
- **合規紅線**：**嚴禁擔任自己作品的唯一驗收者**；嚴禁直推 `dev`/`main`；嚴禁程式碼寫死任何憑證或佔位符 `TODO`。
