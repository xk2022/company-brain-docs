---
id: XK-SKILL-FE-RV
kind: skill-slice
title: 技能切片：React + Vite 前端工程與 SPA 安全開發
status: 待核准
version: "1.0"
owner: PDC｜前端工程（DEVELOPER_AGENT）
applies_to: DEVELOPER_AGENT（React + Vite + TypeScript SPA 專案，含扶青 RMP S4-07 起前端卡）
last_updated: 2026-12-19
---
# 技能切片：React + Vite 前端工程與 SPA 安全開發 (frontend_react_vite.md)

> **狀態：待核准**｜本切片為 RMP 架構規格 §1.1／§十二所列阻塞項 **B-06**（補建 React + Vite 技能切片）之補件；正式生效以董事長核准（PR COMMENT `CHAIRMAN-APPROVED <SHA>`）為準。

> **指標**：技術選型、技術公版與前端政策以總部庫 [architecture.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/architecture.md)（XK-DOC-0045）為準；分支、合併與發布以總部庫 [development-workflow.md](https://github.com/xk2022/xplore-kaleidoscope/blob/main/06_engineering/development-workflow.md)（XK-DOC-0046）為準；本切片只寫做法。

- **適用角色**：`DEVELOPER_AGENT`｜**配合架構**：React + Vite + TypeScript（SPA）
- **適用範圍**：**【公司 APP 預設標準技術棧】**（公司預設為官網 Next.js、APP React + Vite，見 `frontend_angular.md` 適用範圍說明）。適用登入後互動為主的多角色行政系統、會員中心與公開活動入口型 Web APP。

## 1. 技術選型

| 面向 | 標準做法 |
| :--- | :--- |
| 框架與建置 | React（函式元件＋Hooks）＋ Vite ＋ TypeScript；`tsconfig` 必須 `strict: true`，嚴禁濫用 `any` |
| 樣式 | 對齊設計部 Design Tokens（Tailwind 或 CSS 變數皆可，以專案 Stage 3 設計文件為準），不自行新增近似色碼 |
| 路由與版面 | React Router；以路由前綴區分入口與 Layout（見第 3 節）；路由守衛僅為 UX，**授權一律以後端為準** |
| 伺服器狀態 | 建議 TanStack Query；快取鍵須含身分／租戶／組織範圍，登出或切換權限時整批清除（見第 4 節） |
| API 型別 | 以後端 OpenAPI 3.1 產出 TypeScript 型別與用戶端為原則，禁止手寫型別造成前後端漂移 |
| i18n | 建議 react-i18next；語系資源外置 `src/locales/{locale}/{namespace}.json` |
| 測試 | Vitest＋React Testing Library（單元／元件）；Playwright（E2E，含 `@axe-core/playwright` 無障礙檢查） |
| 公司底座 | 引用 L1 `@xk-system/*`（ADM F0–F7：tsconfig／eslint、design-tokens、api-client、auth-session、rbac、ui、admin-shell、i18n）時，須以鎖定 Commit SHA 或鎖定版本引用並記錄校驗值，禁止浮動分支、`SNAPSHOT` 或本地副本替代；引入前須經 `SECURITY_AGENT` 秘密掃描與相似度檢查。F8 storefront-kit 屬 L2 候選，APP 預設不引用 |

## 2. 專案結構

專案倉頂層目錄依 `XK-DOC-0048` 保留 `frontend/`；`frontend/` 內建議結構如下（專案既有結構不同時以專案倉為準，但職責分層不得混用）：

```text
frontend/
├── index.html
├── package.json
├── package-lock.json        # 必須入庫，見第 6 節
├── tsconfig.json            # strict: true
├── vite.config.ts
├── eslint.config.js
├── public/
├── e2e/                     # Playwright 測試
└── src/
    ├── main.tsx
    ├── app/                 # 路由、Layout、Provider、路由守衛（僅 UX）
    ├── pages/               # 依入口分區：public/、me/、admin/、platform/
    ├── features/            # 業務模組（auth、membership、events…）
    ├── components/          # 共用 UI 元件（含五態元件）
    ├── lib/                 # api-client、auth-session（記憶體 Token）、錯誤碼對應
    ├── locales/             # i18n 語系資源
    ├── styles/              # Design Tokens 與全域樣式
    ├── types/               # OpenAPI 產出型別
    └── __tests__/           # Vitest 測試
```

- 環境變數僅使用 `import.meta.env.VITE_*` 公開設定（例如同源 API 前綴）；**任何機密、金鑰、帳密不得進入前端程式或建置產物**。
- API Base 預設採同源相對路徑，由反向代理同源服務 SPA 與 API，以簡化 CORS 與 Cookie 行為；嚴禁寫死網域或 Port。

## 3. 四入口、路由與權限呈現

1. 多角色 APP 以路由前綴區分入口，例如：`/`（公開入口）、`/me`（個人中心）、`/admin`（行政工作台）、`/platform`（SaaS 管理台）；各入口使用對應 Layout，具體路徑以專案設計文件為準。
2. 前端選單與按鈕的顯示／隱藏只是體驗設計，**不得取代後端授權**；後端回 401／403／404 時前端須如實呈現，不得以本地判斷繞過。
3. 無權限、跨租戶或跨組織資源一律顯示通用「找不到此頁面或你沒有權限查看」頁，不透露資源是否存在。
4. 每一頁須套用設計文件定義的通用互動狀態：ST-EMPTY、ST-LOADING、ST-ERROR、ST-FORBIDDEN、ST-CONFLICT、ST-READONLY、ST-SESSION（以專案設計文件為準）。

## 4. 狀態與 Token 安全鐵律

1. **Access Token 僅存記憶體**：只保存在 JavaScript 執行期記憶體（模組變數或 auth-session 記憶體策略）；**嚴禁寫入 `localStorage`、`sessionStorage`、IndexedDB、非 HttpOnly Cookie 或 URL**。重新整理頁面後以 Refresh 流程重新取得。
2. **Refresh Token 由伺服端以 HttpOnly Cookie 管理**：`HttpOnly; Secure; SameSite=Strict`，Path 限認證路徑；前端程式不得讀取或保存 Refresh Token，呼叫刷新端點時以 `credentials: 'include'` 帶 Cookie。
3. **雙重提交 CSRF**：刷新等依賴 Cookie 的端點須依後端契約附上 CSRF 標頭（雙重提交 CSRF Token），並配合 `SameSite=Strict` 與 Origin 檢查；一般 API 以 `Authorization: Bearer <Access Token>` 呼叫。
4. **刷新與重放**：Access Token 過期（`AUTH_TOKEN_EXPIRED`）時只觸發一次刷新（single-flight），併發請求排隊等待；刷新失敗、Refresh 重放被拒或工作階段撤銷時，立即清除記憶體 Token 與所有快取，顯示 ST-SESSION 並導向重新登入。
5. **登出與權限切換無殘留**：登出、帳號停用、切換租戶／組織／角色／身分時，必須清除記憶體 Token、TanStack Query 快取、元件內暫存的個資與權限狀態，再依新身分重新載入；不得讓前一個身分或租戶的資料出現在新畫面。
6. **訪客與一次性令牌**：訪客動作令牌、下載票、OTP 等僅以標頭傳遞，僅存本頁記憶體，不寫入 Web Storage 或 URL；離開或重新整理即清空。
7. **輸出與標頭**：輸出一律經 React 預設轉義，**禁用 `dangerouslySetInnerHTML`**；部署端設定嚴格 CSP（無 inline script）、`X-Content-Type-Options: nosniff`、`Referrer-Policy`、HSTS。
8. **日誌**：前端錯誤回報與 `console` 不得輸出 Token、Cookie、Authorization 標頭、OTP、個資或訪客令牌。

## 5. API 與錯誤契約

1. 成功回應沿用公版信封 `{ code: "SUCCESS", message, data, timestamp }`；分頁資料為 `data = { items, page, size, totalElements, totalPages }`。
2. 錯誤回應為 RFC 9457 `application/problem+json`，含語意字串 `code`、`message`、`traceId`、`errors[]`；**前端僅依 `code` 分支處理**，不以 HTTP 狀態碼或訊息文字判斷業務結果。
3. 常見對應：`AUTH_TOKEN_EXPIRED`（401）觸發單次刷新；`UNAUTHORIZED`／`AUTH_UNAUTHORIZED`（401）清除工作階段並顯示 ST-SESSION；`FORBIDDEN`／`AUTH_FORBIDDEN`／`AUTH_SCOPE_FORBIDDEN`（403）與 `NOT_FOUND`／`RESOURCE_NOT_FOUND`（404）顯示通用無權限頁；`CONFLICT`／`CONCURRENT_MODIFICATION`（409）顯示 ST-CONFLICT 橫幅並保留使用者輸入；`RATE_LIMIT_EXCEEDED`／`RATE_LIMITED`（429）依 `Retry-After` 提示稍後重試；`INTERNAL_ERROR`（500）只顯示錯誤追蹤碼。
4. 會建立資源或產生副作用的 `POST` 依後端契約帶 `Idempotency-Key: <UUID>`；行政端更新依契約帶 `If-Match`。
5. 錯誤畫面不得顯示堆疊、SQL、內部 ID 規則或他租戶資訊；表單送出失敗須保留使用者已填內容。

## 6. 測試、建置與 lockfile 可重建

1. **`package-lock.json` 必須入庫**；安裝一律使用 `npm ci`，不得以 `npm install` 改寫 lockfile 後交付。
2. `npm ci` 須能在乾淨環境重建相同依賴；新增或升版依賴須於同一 PR 更新 lockfile，並說明用途與授權。
3. 每次提交前至少執行：`npm ci`、`npm run lint`（零 Error、零 Warning）、`npx tsc --noEmit`（或專案 `typecheck`）、`npm test`（Vitest）、`npm run build`，並將完整終端機輸出附於交付回執或 `docs/evidence/`。
4. 前端測試須涵蓋：Access Token 不落入任何 Web Storage、登出與權限切換後快取與畫面無殘留、刷新 single-flight 與失敗導向、錯誤碼對應與五態呈現。
5. RWD 驗證 `375px`、`768px`、`1440px`，邊界另測 `320px` 與 `1280px`；無障礙以 WCAG 2.1 AA 為目標（鍵盤操作、焦點可見、對比度）。
6. 測試與截圖一律使用合成資料與本地替身，不得使用真實個資或真實憑證。

## 7. 分支、T1 快速通道與 GATE 卡控

1. 開發一律從 `dev` 切工作分支，PR 回 `dev`；代理人不得自行合併，嚴禁直推 `dev`／`main`，禁用 Squash、Rebase 與 Force Push。
2. **T1 快速通道**：`dev` ➔ `release/uat` ➔ `release/prod`。
   - `dev` ➔ `release/uat`：GATE 1（工程自測通過：建置全綠＋Gitleaks 0 外洩）→ GATE 2（QA 與資安非作者獨立審查）→ 董事長核准（PR COMMENT `CHAIRMAN-APPROVED <SHA>`）→ 總經理以標準 `--merge` 合併。
   - `release/uat` ➔ `release/prod`：客戶簽署 UAT 驗收單且合約各期款項含尾款 100% 入帳 → 董事長核准 → GATE 3 總經理終審並以標準 `--merge` 合併。
   - 核准權與合併動作分開；未取得董事長核准不得合併。程式不併入 `main`。
3. 每張前端卡的 GATE 1 自測依第 6 節執行，並以 Gitleaks `--redact` 掃描提交差異與完整追蹤檔，零命中、不加豁免；證據寫入 `docs/evidence/`，不得代簽 QA／SECURITY。
4. PR 本文最前方須附 `07_TEMPLATES/HANDLING_RECORD_AND_PR.md` 之經手紀錄片段。

## 8. 公司紅線

1. **嚴格禁止使用 Cursor**（含 Cursor IDE、Cursor Cloud Agent 及任何 Cursor 付費額度）；程式碼開發與 PR 任務一律使用 Codex Cloud 或其他已核准之零額外成本管道。
2. 遵守 `XK-DOC-0023` 方案 B：零憑證、零真實個資、零報價底價入庫；正式與 UAT 環境資訊僅引用專案夾 `env-links.md` 之 Google Drive 權限連結。
3. 新增依賴不得產生額外付費服務或授權費用；有疑義先回報 `ARCHITECT_AGENT` 評估。

## 9. 提交審查前自測清單 (GATE 1)

- [ ] `npm ci` 於乾淨環境成功，lockfile 未被改寫。
- [ ] `npm run lint` 零 Error、零 Warning；TypeScript `strict` 型別檢查通過，無濫用 `any`。
- [ ] 單元／元件測試通過；`npm run build` 成功編譯無報錯。
- [ ] 檢查建置產物與原始碼：Access Token 未寫入 `localStorage`／`sessionStorage`／IndexedDB；無 `dangerouslySetInnerHTML`；無硬編碼網址、金鑰或憑證。
- [ ] 登出、切換租戶／角色後無前一身分資料殘留。
- [ ] 375px／768px／1440px（邊界 320px／1280px）無水平捲軸破版；五態呈現正確。
- [ ] Gitleaks 掃描零命中；完整 Log 附於交付回執或 `docs/evidence/`。
