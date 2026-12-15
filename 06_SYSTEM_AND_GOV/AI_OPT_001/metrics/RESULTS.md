# 本機靜態代理文量結果

不是 Grok 實測；實際用量、Runtime、工具操作為 NOT_VERIFIED / GROK_QUOTA_EXHAUSTED。固定來源930不變。

A_REFERENCE_REPLAY 是明示合成的重送參考，沒有現行安裝 baseline 證據。全部適用 mandatory／完整角色原文保留；不使用替換 profile。

## 17角 component（不是每任務成本）

| 量測口徑 | 17完整角色 | 17精簡卡 | 卡＋共享政策 | 卡＋共享政策＋核心＋載入契約＋完整索引 |
| --- | ---: | ---: | ---: | ---: |
| utf8_bytes | 101044 | 57432 | 67261 | 147409 |
| unicode_codepoints | 48531 | 33216 | 39666 | 107886 |
| cl100k_base | 44854 | 23868 | 27467 | 53767 |
| o200k_base | 31602 | 18014 | 20922 | 44500 |

完整原檔直接相加為 100436 bytes／47923 codepoints；表中17件串接皆額外計相同16個分隔符（608 bytes/codepoints）。卡採render_payload.card_payload的確定性投影，保留來源／16欄摘要／安全nature／NOT_VERIFIED，欄位按固定JSON序列化；儲存版完整JSON另留逐卡量測。共享政策計一次；不把完整稽核index當Runtime常駐。

每角色明細、精確payload SHA與完整事件在RESULTS.json。選取索引由本機程式取條目，計入送入模型的條目文字；完整索引送入版另表計入全部索引。機器解析JSON不虛構模型Token；若實際模型讀全索引須用完整索引版。

## cold 已知文字包

包含所有本機固定啟動／完整角色／適用Skill／共用正文。外部現況與真授權缺證，所以此表是 selected-known-text partial packet，不是完整合規Runtime用量。B可能增加成本，照實保留。

| 情境 | 口徑 | A合成參考 | B選取entry | B完整索引 | B選entry−A |
| --- | --- | ---: | ---: | ---: | ---: |
| REF-01 | utf8_bytes | 92180 | 124769 | 185541 | +32589 |
| REF-01 | unicode_codepoints | 50338 | 69874 | 126944 | +19536 |
| REF-01 | cl100k_base | 39452 | 52041 | 70727 | +12589 |
| REF-01 | o200k_base | 28985 | 38702 | 56513 | +9717 |
| REF-02 | utf8_bytes | 380435 | 513413 | 754222 | +132978 |
| REF-02 | unicode_codepoints | 208605 | 289155 | 515308 | +80550 |
| REF-02 | cl100k_base | 162855 | 214072 | 288133 | +51217 |
| REF-02 | o200k_base | 119939 | 159618 | 230221 | +39679 |
| REF-03 | utf8_bytes | 373804 | 505687 | 747556 | +131883 |
| REF-03 | unicode_codepoints | 204362 | 283961 | 511018 | +79599 |
| REF-03 | cl100k_base | 160044 | 210833 | 285278 | +50789 |
| REF-03 | o200k_base | 117751 | 157025 | 227970 | +39274 |
| REF-04 | utf8_bytes | 92180 | 124769 | 185541 | +32589 |
| REF-04 | unicode_codepoints | 50338 | 69874 | 126944 | +19536 |
| REF-04 | cl100k_base | 39452 | 52041 | 70727 | +12589 |
| REF-04 | o200k_base | 28985 | 38702 | 56513 | +9717 |
| REF-05 | utf8_bytes | 92171 | 124760 | 185532 | +32589 |
| REF-05 | unicode_codepoints | 50329 | 69865 | 126935 | +19536 |
| REF-05 | cl100k_base | 39451 | 52040 | 70726 | +12589 |
| REF-05 | o200k_base | 28984 | 38701 | 56512 | +9717 |

## conditional same-context reference（含首次載入）

每 actor 兩個合成turn；第二turn輸入代理仍完整計入前文及固定output，沒有把retained context當免費。計router／worker／QA／SECURITY、原摘要、delta、handoff及可見性收據；不明host wrapper、reasoning、實際output、重試／工具usage與建置模型calls皆null，故不報actual saving。REF-04/05為失效及重載負例，照列不剔除。

| 情境 | 口徑 | A輸入＋固定output | B選entry | B完整索引 | B選entry−A |
| --- | --- | ---: | ---: | ---: | ---: |
| REF-01 | utf8_bytes | 284449 | 265252 | 386796 | -19197 |
| REF-01 | unicode_codepoints | 157991 | 153730 | 267870 | -4261 |
| REF-01 | cl100k_base | 120705 | 108729 | 146101 | -11976 |
| REF-01 | o200k_base | 89113 | 81698 | 117320 | -7415 |
| REF-02 | utf8_bytes | 1172941 | 1089698 | 1571316 | -83243 |
| REF-02 | unicode_codepoints | 653723 | 634254 | 1086560 | -19469 |
| REF-02 | cl100k_base | 497961 | 446724 | 594846 | -51237 |
| REF-02 | o200k_base | 368449 | 336404 | 477610 | -32045 |
| REF-03 | utf8_bytes | 1153048 | 1074202 | 1557940 | -78846 |
| REF-03 | unicode_codepoints | 640994 | 623822 | 1077936 | -17172 |
| REF-03 | cl100k_base | 489528 | 440258 | 589148 | -49270 |
| REF-03 | o200k_base | 361885 | 331234 | 473124 | -30651 |
| REF-04 | utf8_bytes | 284449 | 356762 | 478306 | +72313 |
| REF-04 | unicode_codepoints | 157991 | 203398 | 317538 | +45407 |
| REF-04 | cl100k_base | 120705 | 148045 | 185417 | +27340 |
| REF-04 | o200k_base | 89113 | 110542 | 146164 | +21429 |
| REF-05 | utf8_bytes | 191916 | 264229 | 385773 | +72313 |
| REF-05 | unicode_codepoints | 107300 | 152707 | 266847 | +45407 |
| REF-05 | cl100k_base | 81177 | 108517 | 145889 | +27340 |
| REF-05 | o200k_base | 60051 | 81480 | 117102 | +21429 |

各層不能互相加成Grok Tokens；兩encoder分開看。正差表示B更多文字，負差只表示本合成參考較少，不能外推每日／每月或真Grok節省率。setup/control文本另列RESULTS.json，不將未知的生成、驗證或覆核模型費用當0。

## 再現

使用metrics/README.md命令；manifest凍結輸入bytes、固定Git Blob、合成字串、packet排序／分隔、encoder套件版本及官方詞表hash。此腳本不讀網路，不呼叫模型，不重跑既有104檔驗收。

input_manifest_sha256: `f9af1bc111303c0c1c80111f58ea31ca1c21eb37d4c6e61f41854832a2f728ff`
