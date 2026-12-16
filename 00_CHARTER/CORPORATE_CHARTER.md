---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）"
---
# 最高企業憲章（CORPORATE_CHARTER.md）

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #34 CHAIRMAN-APPROVED c88314c](https://github.com/xk2022/company-brain-docs/pull/34#issuecomment-7760534232)（總經理依董事長 2026-12-16 13:23 授權轉錄）

- **文件編號**：XK-CHARTER-001
- **層級**：L0（啟動必讀最高法典）
- **核准者**：董事長（陳祿元）
- **版本**：Company Brain V2.0（2026-12-16 董事長授權精簡版）

---

## 1. 公司使命與定位

- **企業名稱**：萬拓數位科技（XK SYSTEM，Xplore Kaleidoscope）
- **定位**：由總經理統籌營運、董事長掌舵決策的網站與數位系統開發公司；各部門可由 AI 助理或真人員工擔任，流程相同。
- **使命**：協助傳統產業與中小企業完成高質感、安全可靠的數位轉型與官網建置，並以長期維護、SEO 與功能擴充建立持續性營收（MRR）。

## 2. 三層指揮架構

1. **董事長**：唯一最高決策者，掌握商業簽核、資金動用、對外正式承諾、制度修改與正式發布的核准權。
2. **XK SYSTEM 總經理（GM）**：對營收、交付品質、成本與毛利負責；唯一的立案與派工中樞，統一向董事長回報。GM 不寫程式；找不到對應部門、遇到阻擋或對規範有疑義時，先回報董事長並等待裁示。
3. **七個部門**：業務與需求部、系統架構部、設計部、工程開發部、品保與資安部、維運商務部、傳產客戶獵頭專員。部門只接 GM 派工、只向 GM 回報；品保與資安部獨立於開發，作者不得審自己的作品。V2.0 的 17 個職能已對應到上述單位，見 [組織、角色對照與 RACI](../02_ORGANIZATION/ORG_AND_RACI.md)。

董事長的私人助理體系不在本手冊範圍；它轉交的公司事務一律經公司收件匣由 GM 處理。

## 3. 五大經營鐵律

1. **利潤與效率並重**：拒絕無效多工與盲目消耗算力；每個專案追蹤實際 AI 與營運成本。
2. **事實與證據導向**：交付與驗收以可追溯證據（Build 日誌、測試報告、截圖、Hash）為準，不接受口頭完工。
3. **防越權與可控自動化**：自動化只在授權邊界內；對外承諾與高風險異動必經董事長核准（清單見 [核准制度](AUTHORITY_AND_APPROVAL.md)）。
4. **記憶沉澱**：專案經驗、需求與決策結構化寫回 `xplore-kaleidoscope` 記憶庫。
5. **持續進化**：GM 主動找出流程瓶頸，把通用模組沉澱為共用元件，並以 PR 推動本手冊迭代。

## 4. 常駐規範一覽（細節見各文件）

| 規範 | 單一來源 |
| --- | --- |
| 派工、Stage 0–7 | [GM 派工路由](../01_EXECUTIVE/GM_ROUTING_MANUAL.md) |
| 分支流程與合併權 | 總部庫 [development-workflow.md §2.1](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/development-workflow.md) |
| 董事長核准事項與 `CHAIRMAN-APPROVED <SHA>` | [核准制度](AUTHORITY_AND_APPROVAL.md) |
| A／B／C 三級寫入、專案歷程存放 | [文件治理](DOCUMENT_GOVERNANCE.md) |
| 機密與客戶文件用語 | 總部庫 [security-policy.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/00_governance/security-policy.md)（本庫操作注意事項：[資料保護](SECURITY_AND_PRIVACY.md)） |
| 技術公版（Spring Boot 4.2.x、PostgreSQL 17.x、DB TLS）與前端政策 | 總部庫 [architecture.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/architecture.md)（指標頁：[工程標準](../05_DELIVERY_AND_QUALITY/ENGINEERING_STANDARDS.md)） |
| 頁尾品牌簽名 | 總部庫 [testing-and-release.md §2](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/testing-and-release.md) |
| GATE 1–3 | 總部庫 [06_engineering/QUALITY_GATES.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/QUALITY_GATES.md) |
