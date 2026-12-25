---
name: calm-ui-style
description: Design conventions for calm, low-density web apps — soft palette, rounded typeface, generous spacing and gentle motion, in light and dark, on desktop and phone. Use when building or restyling a to-do, habit, schedule, study, reading, health, budget or other personal tool; when the user wants a calm, clean or uncluttered look, or this palette and these fonts; or when a page feels too dense, too wordy or cramped on a phone.
---

# Calm UI Style：安靜、好讀的介面

核心只有一條：**一個畫面只請使用者看一件事**，其他的收起來、畫成圖形，或等點了才出現。這套偏好已經用在實際網站上，照使用者的回饋逐輪改出來；使用者當次另有指示時以指示為準。

## 遠端使用

拿到 repo 或本檔網址時，直接在原處讀本檔。動手寫頁面時再取 [assets/demo.html](assets/demo.html)（假資料，可直接執行），挑需要的元件來改；不要 clone 整個 repo。

## 先決定套用多少

| 專案的狀況 | 套用 |
| --- | --- |
| 新專案，或使用者說要這套風格 | 全部 |
| 已有自己的品牌色、字體或元件庫 | 保留原本的顏色、字體和元件，只套「資訊密度」「手機」「動畫」 |
| 使用者只要配色或字體 | 只取「色票」和「字體」 |

## 色票

```css
:root{
  color-scheme:light;
  --bg:#f4f4f6; --surface:#fff; --inset:#f1f2f6; --line:#dddde5; --edge:#85868f;
  --text:#1d1d24; --muted:#62636e;
  --accent:#364ba8; --accent-fill:#e9ecfa; --on-accent:#fff;
  --teal:#135953; --teal-fill:#dcefe9;
  --clay:#874522; --clay-fill:#f6e4d8;
  --violet:#63508f; --violet-fill:#eee8f8;
  --good:#216247; --warn:#805017; --danger:#a13244;
  --glass:#f9f9fbd9; --shadow:0 1px 2px #22274a0a,0 18px 65px #22274a0c;
  --ui:Huninn,'PingFang TC','Microsoft JhengHei',system-ui,sans-serif;
  --display:'Space Grotesk',Huninn,'PingFang TC','Microsoft JhengHei',sans-serif;
  --ease:cubic-bezier(.22,1,.36,1);
}
:root[data-theme=dark]{
  color-scheme:dark;
  --bg:#111217; --surface:#1b1d25; --inset:#15161d; --line:#373945; --edge:#7c7e8c;
  --text:#f5f5fa; --muted:#aeafbe;
  --accent:#b7c3ff; --accent-fill:#292f4a; --on-accent:#1a2150;
  --teal:#a5e8da; --teal-fill:#1d3836;
  --clay:#ffbd96; --clay-fill:#412e27;
  --violet:#d3c1ff; --violet-fill:#352b48;
  --good:#a2d8ba; --warn:#f0cb8e; --danger:#ffb1c0;
  --glass:#15161de6; --shadow:0 1px 2px #0004,0 18px 65px #0003;
}
[data-tone=accent]{--tone:var(--accent);--fill:var(--accent-fill)}
[data-tone=teal]{--tone:var(--teal);--fill:var(--teal-fill)}
[data-tone=clay]{--tone:var(--clay);--fill:var(--clay-fill)}
[data-tone=violet]{--tone:var(--violet);--fill:var(--violet-fill)}
```

- **一個類別一個顏色，全站固定。** 類別在資料裡對應到 `data-tone`，元件只使用 `--tone`（深）和 `--fill`（淡），不直接寫某個色名。
- `--tone` 用在圖示、標籤文字和實心按鈕，按鈕上的字用 `--surface`；`--fill` 用在卡片底色。
- `--accent` 代表現在的位置、選取和主要動作，也可以當第四種類別色。類別更多時共用顏色，靠圖示和名稱區分，不再加新的色相。
- 沒做完或錯過的項目用灰色（`--line`、`--muted`）；`--danger` 只給真正的錯誤和刪除。
- 顏色旁邊一定有圖示或文字。上面的文字配色在兩種主題都算過，對比至少 4.5:1；改了色票要重算。
- 深淺用 `<html data-theme="dark|light">` 切換，第一次跟隨系統，選擇存 `localStorage`。

## 字體

- 中文和介面用 **Huninn（粉圓）**，數字和英文標題用 **Space Grotesk**，數字加 `tabular-nums`。兩者都在 Google Fonts，採 OFL 開放授權。
- **Huninn 只有一種粗細，中文不加粗。** 標題也是 `font-weight:400`，層級靠字級和顏色；硬加粗會變成瀏覽器描出來的假粗體。
- 字級：頁標題 34–56px（字距 .035em）、卡片標題 20–24px、內文 16px、輔助文字 13–14px，最小 12px。手機的清單文字放大到 17px。
- Next.js 用 `next/font/google` 時，Huninn 設 `weight:'400'`、`preload:false`；中文字型分成很多檔，不要預先載入。

## 形狀與背景

- 圓角：主面板 32px、卡片 22px、小元件 12–16px，按鈕和切換鈕用膠囊形。
- 框線 1px `--line`，陰影只用 `--shadow`。
- 頁面底色加兩團很淡的色暈；寬螢幕兩側加緩慢外擴的弧線，不留一片空白。
- 圖示用同一套線條圖：`viewBox` 24、線寬 1.6、圓角端點。

## 資訊密度

1. **先全貌，點了才看細節。** 總覽只放圖形和數字；選了某一項，細節出現在旁邊，不換頁。
2. **一次只展開一件。** 清單裡只有「現在」那件是色塊卡片，其他都是一行；完成後自動展開下一件。
3. **圖示配 2–4 個字**，取代長句。完整說明放在點開後的細節。
4. **小圖形裡不塞字。** 日期在上、圓環在下；直徑 90px 以上的大圓環，中間只放一個主要數字。
5. **位置也帶資訊。** 小圓環裡每個類別固定在同一段，缺哪一段就是沒有那件事；連續的一段日子畫成一條色帶。
6. **切換檢視用分段控制**：圖示加短標籤，每頁都在標題列右側同一個位置。
7. **影片、文章用縮圖卡片**，不用純文字連結。
8. **左右欄高度相稱。** 左欄只有一個圓環時，下面補「這週」和一項進度。

## 手機（760px 以下）：重新取捨，不是縮小

| 桌面 | 手機 |
| --- | --- |
| 外框面板包住全部 | 拿掉外框，只有「現在」是一張卡 |
| 做完的項目逐列顯示 | 收成一行「做完 2 件」，點了展開 |
| 多張縮圖並排 | 一次一張，標「第 1 / 2 集」 |
| 大圓環寫「2 / 5」 | 縮到標題旁，只寫「2」 |
| 日曆每天一個多色小圓環 | 只留放大的日期，過去的日子下面一條短線 |
| 完整圖例 | 只留畫面上還看得到的符號 |
| 左欄放幾塊輔助資訊 | 只留最重要的一塊，排到清單後面 |
| 細節在旁邊 | 細節在下面，選了之後自動捲到看得見的位置 |

## 文字

- 用使用者平常的說法，一句能說完就不寫兩句。
- 不寫系統正在做什麼（讀取中、已儲存）。等待用骨架或轉場，真的失敗才提示。
- 錯過的事寫下一步（「明天接著看」），不寫警告，也不累積成一長串。

## 動畫

預設就有，跟隨系統的「減少動態效果」，不另外做開關。

| 動作 | 時間 |
| --- | --- |
| 滑過、按下 | 120ms，按下時縮到 .98 |
| 選取狀態改變 | 200ms，`--ease` |
| 切換檢視 | 260ms 淡入 |
| 清單展開收合 | 380ms，`--ease` |
| 環境動態 | 卡片光暈 8 秒、兩側弧線 14 秒、刻度旋轉 56 秒，慢到不會分心 |

**清單展開收合只動高度。** 重畫前記下每一列的高度，重畫後只替高度有變的列播放 `height` 動畫，並加 `overflow:clip`，其他列會自然被推開（見範例的 `update()`）。不要用 View Transitions 替每一列命名，列會浮到固定頁首上面。

## 操作

- 手機上每個按鈕至少 44×44px；焦點框 3px，看得清楚。
- 切換鈕用 `aria-pressed`，目前項目用 `aria-current="step"`；月曆按一次 Tab 進入，用方向鍵換日期。
- 圓環對報讀軟體隱藏，同樣的資訊寫進按鈕的 `aria-label`。
- 下拉選單、核取方塊、日期選擇自己繪製並套色票，保留鍵盤操作。

## 常見錯誤

| 錯誤 | 改成 |
| --- | --- |
| 用「看全部 →」這種文字連結切換檢視 | 標題列右側的分段控制 |
| 計畫頁寫成一整頁條列文字 | 日曆加小圓環，點了才看細節 |
| 日期塞在小圓環裡 | 日期在上、圓環在下 |
| 手機版只把桌面縮小 | 照「手機」的表逐項取捨 |
| 每張卡片都上色 | 只有「現在」那張 |
| 點一下，其他卡片浮到頁首上面 | 只替高度有變的列播動畫 |

## 交付前檢查

1. 深色、淺色各截桌面和手機（390px），共四張圖，逐張看。
2. 手機沒有水平捲動，按鈕至少 44px。
3. 展開收合的動畫停在中間看：列與列不重疊，也不蓋住頁首。
4. 還沒做、做到一半、全部完成、休息日都畫得出來，頁面上沒有 `undefined`、`NaN`、`null`。
5. 打開「減少動態效果」後動畫都停，功能照常。
