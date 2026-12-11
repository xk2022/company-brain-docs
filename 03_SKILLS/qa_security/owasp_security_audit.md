# 技能切片：OWASP 資安審查與敏感資料掃描 (owasp_security_audit.md)

- **適用角色**：`SECURITY_AGENT`｜**執行關卡**：**Stage 3 架構安檢（必須製作）**、Quality Gate L2 & 上線前安檢
- **Stage 3 必做標準模板**：`xk2022/xplore-kaleidoscope` `11_templates/stage3-security-mandatory-arch-audit-template.md`（實作檔依 R2 落於專案倉 `docs/`）
- **產出物**：《資安稽核報告》（含漏洞風險等級、敏感資料掃描結果與修復建議）

## 0. Stage 3 架構安檢必做規範

- 凡案件進入 Stage 3，`SECURITY_AGENT` **必須製作**獨立之《Stage 3 架構資安稽核報告》，並以總部庫 `11_templates/stage3-security-mandatory-arch-audit-template.md` 作為標準模板，逐項審查架構設計書與 UI/UX 規格書；未產出並通過此必做安檢報告前，不得交付 `DEVELOPER` 拆卡與開發。

## 1. 程式碼與架構資安檢查清單

1. **存取控制與認證（Broken Access Control）**：確認 `/api/admin/**` 所有端點皆受 Spring Security 角色權限保護，無未授權存取（IDOR）漏洞。
2. **注入與跨站攻擊（Injection & XSS）**：確認後端無原生字串拼接 SQL；Angular 前端無濫用 `bypassSecurityTrustHtml` 導致 DOM XSS 風險。
3. **CORS 與安全標頭**：確認後端 CORS 僅允許指定正式網域（禁止生產環境使用 `*`），並配置 CSP、X-Frame-Options 等基本安全標頭。
4. **檔案上傳限制**：若系統具備圖片/型錄上傳功能，必須驗證副檔名白名單、MIME Type 與檔案大小上限。

## 2. Git 倉庫敏感資料掃描（對照 `SECURITY_AND_PRIVACY.md`）

- 掃描本次變更的所有檔案，確認**零出現** Production 憑證、資料庫密碼、JWT Secret、銀行帳號、公司統編或客戶個資（姓名以外）。若發現任何違規，立即判定 `FAIL` 並要求清除 Git 歷史紀錄。
