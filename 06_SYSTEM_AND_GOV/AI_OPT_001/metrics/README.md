# 本機靜態估算的重現與解讀

這裡量固定文字的 UTF-8 bytes、Unicode codepoints 與兩套 tiktoken 代理編碼器。沒有呼叫 Grok、Bot、模型或正式工具；沒有實際 installed A baseline。不是 Grok 實測，實際節省率為 null，Runtime 與工具操作仍 `NOT_VERIFIED / GROK_QUOTA_EXHAUSTED`。宿主／模型／tokenizer 未知另列限制。

## 三張表的含義

`RESULTS.md` 分開呈現：17完整角色與17衍生卡的 component；保留全文的 cold 已知文字包；有條件的 same-context 合成參考。完整17只是 component 清冊，不是17角同醒，也不是104檔整庫日常基線。card 的必要 shared policy 已加計；card不能取代17×16完整契約。component aggregate 使用相同明示分隔符，故與原檔 bytes 直接相加略異。

所有 cold 原文在 A/B 完整保留，B 再加 core、完整 loading contract、所選 card＋共享政策及路由條目，因此 cold 是增加成本。保守 reference profile 為每 actor 配同一組八份公司入口＋共用契約＋矩陣＋當角角色＋必要Skill；這是兩臂一致的合成配置，不是裁決每個 worker 的正式 GM C1 適用性。外部 operating-status／原任務與真grant/approval/hold缺證，所以結果不能稱完整合規 Runtime用量。

warm 表保留首次 setup 並把每次下一turn完整 retained context 再計入輸入文字代理；沒有假定保留context免費。A_REFERENCE_REPLAY 為明示合成的重送文字參考，不能冒充實際現行A。每 actor 的context獨立，必要來源內容仍可見、七項身份與效力／scope／grant／approval／hold／原record revision不變時，B才能省重送。REF-04撤回授權及REF-05新session／截斷負例照列重載成本。

`B_SELECTED_ENTRY` 以本機 JSON 選取確定的角色／Skill entry送入固定字串包；完整索引的機器解析不虛構模型Token。若實際由模型讀完整索引，要採 `B_FULL_INDEX_DELIVERY` 成本；這一版本也完整列出，不能挑有利數字當實績。兩版都含核心、完整loading、當角card與shared policy；沒有用未採用的 replacement profile產生合規節省聲稱。

各事件清冊涵蓋router／worker／QA／SECURITY、固定預期輸出、memory delta／handoff與可見性收據。固定預期輸出只是合成字串，不是生成品質PASS。實際宿主wrapper、reasoning、生成／摘要／覆核／重試與工具usage未知仍null；既有工作記憶summary的 A fixture也不是實際 trace。建置／控制面文本另列，真生成成本未知。負差只表示此reference文字較少，正差照實列出；不能用這些差值推論日／月實際效益、帳務cache折扣或節省達標。

## 完全離線重算

此環境已安裝的免費公共套件位置與詞表暫存如下；命令只讀本機與固定Git物件，不用網路。可將工具／詞表放其他獲權路徑，再改 `PYTHONPATH` 及 `--vocab-dir`。缺套件／詞表時仍輸出bytes/codepoints，Token欄不捏造數字。

```sh
PYTHONPATH=/workspace/scratch/ai-opt-001-tools python 06_SYSTEM_AND_GOV/AI_OPT_001/metrics/estimate.py --vocab-dir /workspace/scratch/ai-opt-001-tokenizers
```

要比對重現而不覆寫既有結果，可加 `--output-dir /workspace/scratch/ai-opt-estimate-reproduction`。`RESULTS.json` 保存來源 commit／Blob／SHA256、候選輸入SHA、全部合成字串、排序／分隔符、每包payload SHA、套件版本與詞表hash。固定文本編碼為確定性運算，不反覆計數假造統計樣本。重算的是新增候選及相關少量來源，不重跑既有104檔完整性驗收。

兩套詞表原本的預設公共下載遇網路proxy403，該失敗永久保留於 `VOCAB_PROVENANCE.json`，未改為PASS也不重試。另取得公開HuggingFace的JSON，離線還原ByteLevel詞表後，完整檔hash與tiktoken0.12.0官方 expected hash逐byte吻合。沒有以另一套近似分詞器冒充 cl100k/o200k。兩者仍非經驗證的Grok tokenizer，分開呈現，差異也不是Grok真值的統計區間。

詞表需恢復時，在適用網路／文書授權範圍先取得公開檔並核對 provenance 的 SHA，再離線轉換。大檔不整包入候選：

```sh
python 06_SYSTEM_AND_GOV/AI_OPT_001/metrics/prepare_public_vocab.py cl100k_base /workspace/scratch/ai-opt-001-tokenizers/gpt-4-tokenizer.json /workspace/scratch/ai-opt-001-tokenizers
python 06_SYSTEM_AND_GOV/AI_OPT_001/metrics/prepare_public_vocab.py o200k_base /workspace/scratch/ai-opt-001-tokenizers/gpt-4o-tokenizer.json /workspace/scratch/ai-opt-001-tokenizers
```

如果無法取得已核對詞表，只做bytes/codepoints，不用char/4。兩encoder口徑不得互相加總成Grok Tokens；U01–U07、獨立正式Gate、既有安全／法律／契約／分發／發布hold保持原狀。
