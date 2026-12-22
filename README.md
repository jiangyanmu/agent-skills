# Agent Skills

可直接從 GitHub 閱讀的 Agent Skills。把 repo 網址、要做的事和原始資料一起交給 AI，它就能按需查閱對應的 Skill。

## 貼網址使用

> 請讀取 https://github.com/jiangyanmu/agent-skills 的 README，找到適合這個任務的 SKILL.md。用該 Skill 整理我附上的投影片，輸出繁體中文 HTML 和 A4 PDF。請透過網頁讀取所需檔案，不要 git clone 或下載整個 repo。

想指定這個 Skill 時，可直接提供它的 [SKILL.md 網址](skills/lecture-study-report/SKILL.md)。其他任務也可用同一個 repo 網址，並附上你要達成的結果與資料。

## Skills 索引

| Skill | 什麼時候用 | 入口 |
| --- | --- | --- |
| `lecture-study-report` | 整理或翻譯 PDF、PPTX、Google Drive 課件，保留觀念、公式、原文線索與來源定位。 | [SKILL.md](skills/lecture-study-report/SKILL.md) |
| `project-memory` | 替專案建立或整理 AI 的長期記憶：一則一事的記憶檔、依情境分組的 MEMORY.md 索引，判斷該寫進記憶、程式、hook 還是 AGENTS.md。 | [SKILL.md](skills/project-memory/SKILL.md) |
| `stock-ui-style` | 做台股網頁、名單、儀表板或研究報告時的呈現慣例：K 線、個股浮窗、紅漲綠跌、深淺主題、標籤與表格。 | [SKILL.md](skills/stock-ui-style/SKILL.md) |

## 遠端讀取方式

1. 從這份 README 的索引選一個符合任務的 Skill，讀完整的 `SKILL.md`。若收到的是 `SKILL.md` 連結，可直接從該檔開始。
2. 依 Skill 的相對連結，只讀本次需要的參考、模板和腳本。使用同一個 GitHub 分支或 commit，以免混用不同版本。GitHub 檔案頁可用 **Raw** 取得單一檔案。需要執行腳本時，可取回該檔供本次使用，或採用 Skill 說明的替代工具。
3. 使用使用者提供或授權的原始資料完成任務。如果讀不到必要的來源，指出是哪個檔案或網址。整個 repo 保持遠端，成品依使用者指定的位置輸出。

要求固定版本時，請提供某一個 commit 的 GitHub 網址。平常用 repo 首頁即可讀取預設分支上的內容。

## 報告版型

- [HTML 版型與自製示例](skills/lecture-study-report/assets/report.html)
- [內容整理、圖解與輸出指引](skills/lecture-study-report/references/report-design.md)

風格參考 [visual-explainer 的 Paper 指引](https://github.com/nicobailon/visual-explainer/blob/main/plugins/visual-explainer/references/style-guide.md)。內附版型使用自製練習資料。