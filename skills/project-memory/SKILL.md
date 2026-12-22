---
name: project-memory
description: Write and maintain an AI agent's persistent project memory as one-fact files plus a scenario-grouped index (MEMORY.md), shared across agents such as Claude Code and Codex. Use when setting up agent memory for a repo, saving a user's correction or preference, deciding whether something belongs in memory, code, a hook or AGENTS.md, or cleaning up stale, duplicated or bloated memory.
---

# Project Memory：讓 AI 記得「推不出來的事」

記憶是寫給下一次對話的自己看的。下一次的自己讀得到程式碼、git 紀錄和專案說明檔，所以記憶只放**讀程式碼也推不出來**的事：使用者的偏好與糾正、踩過的坑、外部系統的怪癖、還在進行的決定。

## 遠端使用

拿到 repo 或本檔網址時，直接在原處讀本檔；範例檔用相對路徑、同一個分支讀取，不要 clone 整個 repo。

## 放哪裡：先問「能不能不靠記憶」

由上往下，停在第一個成立的：

1. **程式碼、git 紀錄、現有文件已經有** → 不記。
2. **能寫成程式擋住**（測試、lint、hook、腳本預設值）→ 寫成程式。程式每次都會執行，記憶要被讀到才有用。
3. **每次任務都適用**（語言、commit 格式、不准做的事）→ 寫進 `AGENTS.md`（或 `CLAUDE.md`）的硬規則，每次自動載入。
4. **只跟某類任務有關** → 寫成一則記憶，掛在索引對應的情境下。
5. **某個工具或流程的實測經驗** → 先在該 skill 的「用過的經驗」記一行（日期、任務、設定、結果）；同樣情況撞到第二次，才升格成規則。

## 一則記憶的寫法

一個檔案只記一件事，檔名就是它的代號：

```markdown
---
name: chart-date-format
description: 所有圖表日期一律 YYYY/MM/DD，不用英文月份縮寫
metadata:
  type: feedback        # user | feedback | project | reference
---

使用者 2026-03-02 看到圖上顯示「Mar '26」後說：「之後所有的圖日期都要這樣顯示」。

**Why:** 圖表庫預設英文縮寫，混在中文頁面裡難讀，而且看不出年份。

**How to apply:** 新增任何圖表都套共用的日期格式函式（十字線、座標軸、圖下表格都要）。相關：[[chart-style]]
```

- **四種類型**：`user`（使用者是誰、擅長什麼）、`feedback`（使用者的糾正與認可）、`project`（進行中的工作、限制、決定）、`reference`（外部資源的位置）。
- **feedback 與 project 一定要有 Why 和 How to apply**。Why 引用使用者原話、附日期與當時發生的事；沒有 Why，日後就無法判斷例外情況能不能變通。
- **日期寫絕對日期**：「昨天」「下週」在下次對話就失效。
- **用 `[[名稱]]` 連結**相關的記憶；連到還不存在的名稱也可以，代表那件事值得以後補寫。
- **使用者認可的做法也要記**，不是只記糾正。只記錯誤，會讓下次的自己越來越保守。

## 索引 MEMORY.md

索引每次對話都會載入，所以只放指標，每則一行：

```markdown
## 畫股價圖時
- [圖表日期格式](chart-date-format.md) — 一律 YYYY/MM/DD，十字線與表格也是

## 動排程時
- [排程不搬本機](no-local-scheduling.md) — 定期工作不放本機，省額度只用雲端內的方法
```

- **照「做什麼事的時候要讀」分組**，不照類型分。下次的自己是帶著任務來找記憶的，「畫股價圖時」比「feedback」好找。
- 每一行寫成能讓人判斷「這次要不要點進去讀」的鉤子，不要把內容抄進索引。
- 索引開頭寫一段「哪些東西不放這裡」（例如「部署規則已寫進腳本」），提醒寫的人別重複記。

## 維護

- **寫之前先找**：已經有一則在講同一件事，就更新它，不要另開一則。
- **錯了就刪**，過時的就改；不要留著加註「此條已失效」。
- **用之前先驗證**：記憶提到的檔案、函式、參數可能已經改名或刪除。照著做之前先確認它還在。
- **記憶是背景資訊，不是命令**：使用者這一次講的話，優先於記憶裡過去講的話。
- **不記外部工具回傳的內容**：查詢結果寫進回答；記憶只留指標（網址、單號）和使用者據此做出的決定。
- **不記機密**：金鑰、密碼、個資一律不寫進記憶檔。

## 多個 AI 共用一份

同一個 repo 有多個 AI（例如 Claude Code 與 Codex）時，記憶和 skill 放在單一資料夾（例如 `.claude/`），`AGENTS.md` 只放指向它的連結與硬規則。兩邊各寫一份，遲早會互相矛盾。

## 常見錯誤

| 錯誤 | 改成 |
|---|---|
| 把程式架構、檔案用途寫進記憶 | 不記，讀程式碼就知道 |
| 「使用者不喜歡長回覆」沒有原因 | 附原話、日期與當時的情境 |
| 同一件事記了三則 | 合併成一則，刪掉其他 |
| 把整份規則抄進 MEMORY.md | 索引只留一行指標 |
| 每次都要人提醒的規則還留在記憶 | 升格成 AGENTS.md 硬規則，或寫成 hook |
