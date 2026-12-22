---
name: presentation-script
description: Write a plain-spoken Traditional Chinese 逐字稿 for someone's part of a slide presentation, and turn it into a stage teleprompter HTML (one phrase per line, pause marks, highlighter on key words, full/keyword toggle, dark mode, keyword cue cards on print). Use when writing, timing, simplifying or revising a speech script for slides, or making one easy to follow at the podium.
---

# Presentation Script：上台用的逐字稿

產出兩個檔案，放在使用者的簡報資料夾：

- `逐字稿.md`：稿子本體，使用者會自己改。
- `逐字稿.html`：上台看的提詞頁，由 md 轉出。

## 遠端使用

拿到 repo 或本檔網址時，直接在原處讀本檔；要做提詞頁時只取 [assets/teleprompter.html](assets/teleprompter.html)（示範內容），不要 clone 整個 repo。

## 1. 先確認

- 負責哪幾頁、在**合併後整份簡報**的實際頁碼（各人的頁碼常在合併時位移）、分到幾分鐘。
- 投影片交了沒。交了就只改稿子；投影片上沒有、只用講的內容，在稿裡標「投影片上沒有」。

## 2. 寫 `逐字稿.md`

- **白話**：講給沒學過的同學聽。專有名詞第一次出現就接一句比喻（例：無障礙權限＝「一隻隱形的手」）。
- 每頁一節：`## 06｜頁標題（約 90 秒）`。中文口說約每分鐘 250 字，用字數估秒數，總長對照分到的時間。
- 外文人名、公司名、案例名在後面標中文讀音，例如 GoldPickaxe〔狗德・匹克・艾克斯〕。
- 案例的數字、日期、出處都查證。研判寫成「資安公司研判」；還在爭議的寫「目前還沒有定論」，並把雙方說法列為必講。
- 結尾放「報告提醒」：什麼時候指投影片哪裡、資料來源、讀音、Q&A 備答、時間不夠時刪哪幾句（不可刪到必講句），以及完整版總時長。
- 使用者會自己改 md。每次修改前重讀檔案，只動被要求的句子，使用者寫的字句原樣保留。

## 3. 做 `逐字稿.html`

從 [assets/teleprompter.html](assets/teleprompter.html) 開始，換掉示範內容，樣式與程式照用。

- 每頁投影片一個 `.slide-h`：頁碼、標題、秒數、該頁截圖（沒有就省略 `img`）。
- 每個 `.blk` 是一口氣講完的一個意思：`.cue` 段名，`.point` 要指投影片的動作，`.full` 全文，`.kw` 同一段的關鍵字版。
- `.full` 一行一個短句（`<br>`），句尾標停頓 `<i class="p">/</i>` 短停、`//` 長停；步驟用 `<div class="st"><b class="mk">①</b>…</div>`。
- 標記，全文和關鍵字版都要：
  - `.hl` 螢光筆：每段 2–5 個一眼要看到的詞。
  - `.num`：每個要講慢的數字，自動帶螢光筆。
  - `.must` 底線：一定要講、講錯會出事的定性用語（「假冒」「未定論」）。
  - `.cut` 灰字：時間不夠可跳過；`.alt` 寫跳過時改講的一句。
  - `.pr`：讀音。
- 轉換時文字逐字照 md，只加標記；轉完把兩邊去掉標記後比對，內容要完全相同。
- 樣式維持素淨：米白紙色、微軟正黑體粗體、只有螢光筆一種強調色。使用者要求才改。

頁面功能（範本已有）：→／空白鍵下一段、← 上一段、點段落跳過去，目前段落停在畫面上方三分之一；K 切換全文／關鍵字；D 切換深淺色並記住；Ctrl+P 印出關鍵字提示卡，一頁投影片一張 A4。

## 4. 驗收

1. 用 Chrome headless 截圖檢查淺色、深色 × 全文、關鍵字四種畫面：螢光筆、底線、灰字都分得出來，沒有字被切掉。
   `chrome --headless=new --hide-scrollbars --window-size=1400,1500 --screenshot=out.png file:///.../逐字稿.html`（深色或關鍵字版：另存一份把 `<body>` 改成 `<body class="dark kwmode">`）
2. 列印成 PDF，頁數等於投影片頁數，沒有一段被拆到兩頁。
3. 每個 `.slide-h` 的頁碼對上整份簡報的實際頁碼。
4. 回報各頁秒數與總時長。
