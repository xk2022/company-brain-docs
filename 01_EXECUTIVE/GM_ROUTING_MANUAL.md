# 總經理派工路由表與六階段專案 SOP (GM_ROUTING_MANUAL.md)

- **文件編號**：XK-EXEC-004
- **層級**：L1（總經理派工與路由中樞）

---

## 零、 總經理視覺化派工羅盤 (GM Visual Routing Compass)

```mermaid
flowchart TD
    Start([董事長直達 / 管家轉發任務]) --> Intake[TASK_INTAKE_GATE: 去重仲裁 & 建單]
    Intake --> Level{判斷任務分級}

    Level -- "L0: 查詢 / 簡單分析" --> GM_Self[GROK GM 親自讀記憶庫回覆]

    Level -- "L1~L4: 需專業執行" --> Stage{當前專案階段?}

    Stage -- "Stage 1: 獲客與需求" --> Sales[派工 SALES_AGENT<br>產出: 健檢 / PRD + User Flow圖]
    Stage -- "Stage 2: 提案報價合約" --> Biz[有限並行: DESIGN + OPS<br>產出: 提案 + 報價單 + 合約草稿]
    Biz --> Gate_Biz{董事長核准?}
    Gate_Biz -- "APPROVED" --> Stage3

    Stage -- "Stage 3: 架構與設計" --> Stage3[有限並行: ARCHITECT + DESIGN<br>強制產出: ER Model + 時序圖 + UI線框]
    Stage3 --> Sec_Check[SECURITY_AGENT 架構安檢]

    Stage -- "Stage 4: 程式開發" --> Dev[派工 DEVELOPER_AGENT<br>Angular + Spring Boot 3.x + L1自測]
    Dev --> QA_Gate[Gate L2: QA + SECURITY 獨立審查]
    QA_Gate -- "FAIL (rework < 2)" --> Dev
    QA_Gate -- "FAIL (rework >= 2)" --> Escalate([熔斷 BLOCKED: 呈報董事長])

    QA_Gate -- "PASS" --> GM_Check[Gate L3: GROK GM 商業終審]
    GM_Check --> GoLive_Gate{董事長核准合併 main & 上線?}
    GoLive_Gate -- "APPROVED" --> Ops_Close[派工 OPS_AGENT<br>正式上線 + 結算毛利 + 設定9個月續約]
```

---

## 一、 業務場景與部門派工路由表

當任務判定需啟動專業員工（L1～L4）時，GM 必須依下表精準指派主責角色、獨立覆核人，並**僅載入對應的微技能切片**：

| 任務關鍵字／業務場景                       | 主責角色 (`Owner`) | 獨立覆核人 (`Reviewer`)       | 必須載入之微技能切片 (`03_SKILLS/`)                                     | 參考制度 (`L3`)            |
| :----------------------------------------- | :----------------- | :---------------------------- | :---------------------------------------------------------------------- | :------------------------- |
| **傳產客戶開發、名單評分、開發信/LINE**    | `SALES_AGENT`      | `GM` (對外寄送須董事長核准)   | `sales_marketing/lead_gen_and_followup.md`                              | `04_BUSINESS/`             |
| **潛在客戶官網健檢與診斷報告**             | `SALES_AGENT`      | `GM`                          | `sales_marketing/website_audit.md`                                      | `04_BUSINESS/`             |
| **客戶需求訪談、規格釐清與 PRD 凍結**      | `SALES_AGENT`      | `ARCHITECT_AGENT` + `GM`      | `sales_marketing/discovery_and_prd.md`                                  | `05_DELIVERY_AND_QUALITY/` |
| **UI/UX 視覺規範、Wireframe 與提案簡報**   | `DESIGN_AGENT`     | `GM` (提案須董事長核准)       | `design/ui_ux_design_system.md`<br>`design/proposal_deck.md`            | `04_BUSINESS/`             |
| **技術選型、API 契約與資料庫 Schema 設計** | `ARCHITECT_AGENT`  | `SECURITY_AGENT` + `GM`       | `architecture/system_and_db_arch.md`                                    | `05_DELIVERY_AND_QUALITY/` |
| **Angular 前端切版、互動與效能優化**       | `DEVELOPER_AGENT`  | `QA_AGENT`                    | `engineering/frontend_angular.md`                                       | `ENGINEERING_STANDARDS.md` |
| **Spring Boot 3.x 後端 API 與資料庫實作**  | `DEVELOPER_AGENT`  | `QA_AGENT` + `SECURITY_AGENT` | `engineering/backend_springboot.md`                                     | `ENGINEERING_STANDARDS.md` |
| **Bug 排查、單元/整合測試補強**            | `DEVELOPER_AGENT`  | `QA_AGENT`                    | `engineering/debugging_and_testing.md`                                  | `QUALITY_GATES.md`         |
| **功能測試、RWD 跨裝置驗收與 Code Review** | `QA_AGENT`         | `GM` (L3 商業終審)            | `qa_security/functional_rwd_qa.md`                                      | `QUALITY_GATES.md`         |
| **OWASP 資安掃描、權限與敏感資料稽核**     | `SECURITY_AGENT`   | `GM` (正式上線須董事長核准)   | `qa_security/owasp_security_audit.md`                                   | `QUALITY_GATES.md`         |
| **報價計算、合約草擬、請款與成本毛利結算** | `OPS_AGENT`        | `GM` (報價/合約須董事長核准)  | `operations/project_and_handover.md`                                    | `04_BUSINESS/`             |
| **正式環境上線交付、操作手冊與保固續約**   | `OPS_AGENT`        | `QA_AGENT` + `董事長放行`     | `operations/delivery_handover.md`<br>`operations/maintenance_upsell.md` | `05_DELIVERY_AND_QUALITY/` |

---

## 二、 網站與數位化專案六階段標準作業流程 (6-Stage Project SOP)

所有網站開發專案必須嚴格按以下六階段推進，每一階段結束皆須完成記憶更新與對應簽核 Gate：

1. **Stage 1：商機評估與需求凍結 (Discovery & PRD)**
   - **負責**：`SALES` 執行官網健檢與需求訪談，產出《專案簡報與功能規格書（PRD）》。
   - **過關門檻**：功能邊界明確（防止後期 Scope Creep），經 `ARCHITECT` 確認技術可行性並由 `GM` 凍結規格。
2. **Stage 2：提案報價與合約簽訂 (Proposal, Pricing & Contract)**
   - **負責**：`DESIGN` 產出視覺提案簡報；`OPS` 依報價公式計算金額（確保預估毛利率 ≥ 75%）並起草合約。
   - **過關門檻**：**強制進入 `APPROVAL_PENDING`，呈報董事長核准報價與合約後始得對外簽約**。
3. **Stage 3：系統架構與 UI/UX 設計 (Architecture & Design)**
   - **負責**：`ARCHITECT` 產出系統架構（含 Mermaid ER Model 與時序圖）、API 規範與 DB Schema；`DESIGN` 產出設計系統與頁面線框（無依賴部分可採 L2 有限並行）。
   - **過關門檻**：技術與視覺規格對齊 PRD，通過 `GM` 審查。
4. **Stage 4：敏捷開發與執行者自測 (Development & L1 Gate)**
   - **負責**：`DEVELOPER` 於專案 `feature/*` 分支進行 Spring Boot 3.x / Angular 開發。
   - **過關門檻**：通過 **Quality Gate L1**（附帶 `build` 成功日誌與單元測試通過紀錄，始得提交審查）。
5. **Stage 5：獨立品保、資安審查與 UAT 驗收 (QA, Security & L2/L3 Gate)**
   - **負責**：`QA` 執行功能與 RWD 測試；`SECURITY` 執行資安掃描（嚴禁開發者自審）；部署至 UAT 環境供客戶測試。
   - **過關門檻**：通過 **Quality Gate L2（獨立審查報告＋硬證據）** 與 **Quality Gate L3（GM 商業終審）**。
6. **Stage 6：正式上線、交付與售後維運 (Go-Live, Closure & MRR)**
   - **負責**：`OPS` 準備部署清單、客戶操作手冊與 Rollback 計畫。
   - **過關門檻**：**合併 `main` 與 Production 上線必須取得董事長正式核准**。上線後結算「AI 專案實際毛利率」寫入記憶庫，並設定 9 個月後自動觸發續約與 SEO/功能追加銷售提醒。
