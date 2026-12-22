---
name: stock-ui-style
description: Design conventions for Taiwan-stock web pages and HTML reports — K-line charts with volume and moving averages, a stock dialog with a switchable side list, red-up/green-down colors, YYYY/MM/DD dates, CSS-variable dark/light themes with one shared toggle, tags instead of long text, sortable data tables and tabbed reports. Use when building or restyling any stock screener, dashboard, watchlist, research report or chart for Taiwanese equities.
---

# Stock UI Style：台股頁面的呈現慣例

這是一套已經用在實際網站與研究報告的偏好。新頁面、新圖表、改版都照這份做；使用者當次另有指示時以指示為準。

## 遠端使用

拿到 repo 或本檔網址時，直接在原處讀本檔；需要起手範本時只取 [assets/demo.html](assets/demo.html)（假資料），不要 clone 整個 repo。

## 顏色與主題

- **台股紅漲綠跌**：漲用 `--up`（紅）、跌用 `--down`（綠），K 線、漲跌幅、成交量柱都一致。不要套美股的綠漲紅跌。
- **顏色一律用 CSS 變數**（`--bg`、`--fg`、`--muted`、`--line`、`--accent`、`--up`、`--down`…），不在元件或圖表裡寫死色碼。深色、淺色各一組變數，用 `<html data-theme="dark|light">` 切換。
- **圖表顏色從 CSS 變數讀**（`getComputedStyle`），切換主題時重畫或 `applyOptions`，不然圖會停在舊主題。
- **深淺切換全站只用一個共用元件**（寫一次、各頁引用，做法見 [assets/demo.html](assets/demo.html) 的 `.theme-btn` 與 `swap`）：一顆 34px 圖示鈕，太陽／月亮旋轉淡入淡出約 0.2 秒；整頁顏色用 View Transitions 交叉淡入淡出；使用者開了「減少動態效果」就直接切換。選擇存 `localStorage`，第一次跟隨系統。各頁不要自己另做按鈕。
- **驗收要深、淺兩種模式都截圖**，淺色模式最常漏看對比不足和寫死的顏色。

## 股價 K 線

- 用 **TradingView Lightweight Charts** v5，固定版本從 CDN 載入：`https://cdn.jsdelivr.net/npm/lightweight-charts@5.0.8/dist/lightweight-charts.standalone.production.js`。
- 日 K 搭配**成交量**柱與 **20、60 日均線**；預設顯示**近 3 個月**（約 60 個交易日），提供近 1 月、3 月、半年、1 年切換。
- 可拖曳、縮放，十字線顯示當天的日期與開高低收量。
- **日期一律 YYYY/MM/DD**：十字線標籤、數值列、圖下表格都一樣；座標軸刻度可縮成「YYYY/MM」「M/D」，不要出現英文月份縮寫。
- 圖下方或角落標明**資料來源與資料截止日**。
- 資料按需讀取並快取；要有逾時、錯誤重試，並防止「舊請求晚回來蓋掉新圖」（每次請求帶序號，回來時比對）。

## 點個股：浮窗＋右側輪選

- 點名單裡的股票，開**中央浮窗**顯示 K 線；浮窗右側是**同一份名單**（沿用目前的篩選與排序），可以點選、滾輪、上下鍵切換股票，不必關掉再開。
- 開啟時鎖住背景捲動、焦點移進浮窗；**Esc、關閉鈕、點外側**都能關閉，關閉後回到原本的名單捲動位置與焦點。
- 桌面與手機都要能操作；手機上右側名單改成浮窗底部的橫向列。

## 表格

- **代號藍字、等寬字型**，名稱用一般字型；**數字靠右**、等寬，對齊小數點。
- 表頭可點擊排序，顯示目前排序方向；滑過與選中的列要有底色。
- 漲跌數字套 `--up`／`--down`，零或缺值用 `--muted`，缺值顯示「—」，不要印出 `null`、`NaN`、`None`。

## 標籤優先於長文字

- 一格裡有多個並列項目、狀態、名次、類別時，**每項做成一個外框標籤**（粗體主名＋淡色副名＋小標記），不要用頓號串成長句。
- 規則、回測數字、注意事項這類長文字，也分組做成標籤，每組一個小標題。
- 只顯示**有差異**的資訊；每列都一樣的放到頁首說明一次。
- 官方已確認與推估的狀態用不同樣式區分（例如實線外框＋強調色 vs. 虛線外框）。

## 報告與長頁面

- **各部分用分頁（標籤列）分類**，不要整份長頁往下捲；第一個分頁放結論與最重要的一張圖。
- 交付時列出各分頁名稱，並逐頁確認每張圖都畫出來、console 沒有錯誤。

## 控制項

- 下拉選單、篩選器**自己繪製**並套主題變數，不用瀏覽器原生 `<select>` 的外觀（深色模式下原生選單很突兀）。
- 需要金鑰或登入的輸入框**預設隱藏**，沒有已存金鑰或收到 401 時才顯示；先顯示再藏會每次載入都閃一下。
- 鍵盤可操作、焦點框清楚（`:focus-visible`），按鈕點擊範圍至少 34px。

## 交付前檢查

1. 深、淺兩種模式各截一張圖，看文字對比、圖表顏色有沒有跟著換。
2. 手機寬度（約 390px）沒有水平捲動。
3. 打開一檔股票的浮窗：K 線、成交量、均線、日期格式、右側切換、Esc 關閉都正常。
4. 搜尋頁面上有沒有 `null`／`NaN`／`undefined`。
