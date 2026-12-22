# Agent Skills

**給 AI：** 使用者貼這個網址給你，是要你從下表挑一個 skill 來做他的任務。

1. 依「什麼時候用」挑一個；都不符就照一般方式做，並告訴使用者沒有合適的 skill。
2. 用表中的原始檔網址讀完整份 `SKILL.md`。
3. `SKILL.md` 裡的相對連結，換成 `https://raw.githubusercontent.com/jiangyanmu/agent-skills/main/skills/<skill 名稱>/<相對路徑>` 再讀；只讀這次需要的檔案。
4. 不要 clone 或下載整個 repo。讀不到某個檔案時，告訴使用者是哪個網址。

## Skills 索引

| Skill | 什麼時候用 | 不要用在 | SKILL.md |
| --- | --- | --- | --- |
| `lecture-study-report` | 整理、翻譯 PDF、PPTX 或 Google Drive 課件，做成附來源頁碼的讀書報告（HTML＋A4 PDF）、考前複習講義 | 一般文件摘要、非課程資料 | [原始檔](https://raw.githubusercontent.com/jiangyanmu/agent-skills/main/skills/lecture-study-report/SKILL.md) |
| `project-memory` | 替專案建立或整理 AI 的長期記憶：寫一則記憶、整理 MEMORY.md、判斷該寫進記憶、程式、hook 還是 AGENTS.md | 寫給人看的專案文件、README | [原始檔](https://raw.githubusercontent.com/jiangyanmu/agent-skills/main/skills/project-memory/SKILL.md) |
| `stock-ui-style` | 做或改台股網頁、選股名單、儀表板、研究報告或股價圖：K 線、個股浮窗、紅漲綠跌、深淺主題、標籤與表格 | 非股票類網頁、美股配色（綠漲紅跌） | [原始檔](https://raw.githubusercontent.com/jiangyanmu/agent-skills/main/skills/stock-ui-style/SKILL.md) |

要固定版本時，把網址裡的 `main` 換成某個 commit 的 SHA。
