# Agent Skills

**給 AI：** 使用者貼這個網址給你，是要你從下表挑一個 skill 來做他的任務。

1. 依「什麼時候用」挑一個；都不符就照一般方式做，並告訴使用者沒有合適的 skill。
2. 用表中的原始檔網址讀完整份 `SKILL.md`。
3. `SKILL.md` 裡的相對連結，換成 `https://raw.githubusercontent.com/jiangyanmu/agent-skills/main/skills/<skill 名稱>/<相對路徑>` 再讀；只讀這次需要的檔案。
4. 讀不到某個檔案時，告訴使用者是哪個網址。
5. 讀取、修改、提交都遵守下面的「只在遠端操作」。

## 只在遠端操作

這個 repo 是給 AI 直接從網址讀取的。不論讀取、修改、提交還是同步，都在 GitHub 上完成，不在使用者的電腦留下 repo 的檔案。

**不要做**

- 不要 `git clone`、`gh repo clone`、fork 後再 clone、下載 ZIP，或把 skill 安裝到本機。遠端操作失敗時也不要改用 clone。
- 不要把 repo 的檔案、修改草稿或提交內容存到使用者的資料夾。

**讀取**：用上面的原始檔網址，只讀需要的檔案。原始檔網址可能有幾分鐘快取，要修改前改用 GitHub CLI 讀最新版（2.95.0 以上，預覽功能）：

```bash
gh repo read-dir skills -R jiangyanmu/agent-skills
gh repo read-file <路徑> -R jiangyanmu/agent-skills
```

不要加 `--output`，那會存成本機檔案。指令不能用時改用 API：

```bash
gh api "repos/jiangyanmu/agent-skills/contents/<路徑>?ref=main" -H "Accept: application/vnd.github.raw"
```

**修改與提交**：使用者要求修改時才做。內容留在記憶體，經由標準輸入送出：

1. 讀 `main` 最新的 commit SHA，再用這個 SHA 讀要改的檔案。
2. 只改需要的地方，確認要取代的文字剛好出現一次。
3. 用 GitHub GraphQL 的 `createCommitOnBranch` 提交，可以一次包含多個檔案。`expectedHeadOid` 填第 1 步的 SHA，期間若有別人更新，GitHub 會拒絕，不會蓋掉。被拒絕就從第 1 步重來。
4. 從 API 讀回檔案，確認和送出的內容相同，再把 commit 網址給使用者。

```bash
python - <<'PY'
import base64, json, subprocess
REPO, PATH = 'jiangyanmu/agent-skills', '<路徑>'
def gh(*args, data=None):
    return subprocess.run(['gh', 'api', *args], input=data, capture_output=True, check=True).stdout
def read(ref):
    return gh(f'repos/{REPO}/contents/{PATH}?ref={ref}', '-H', 'Accept: application/vnd.github.raw').decode()
head = json.loads(gh(f'repos/{REPO}/commits/main'))['sha']
old, a, b = read(head), '<原文字>', '<新文字>'
assert old.count(a) == 1
new = old.replace(a, b)
query = 'mutation($i:CreateCommitOnBranchInput!){createCommitOnBranch(input:$i){commit{oid url}}}'
change = {'path': PATH, 'contents': base64.b64encode(new.encode()).decode()}
commit = {'branch': {'repositoryNameWithOwner': REPO, 'branchName': 'main'}, 'expectedHeadOid': head,
          'message': {'headline': '<提交訊息>'}, 'fileChanges': {'additions': [change]}}
result = json.loads(gh('graphql', '--input', '-', data=json.dumps({'query': query, 'variables': {'i': commit}}).encode()))
done = result['data']['createCommitOnBranch']['commit']
assert read(done['oid']) == new
print(done['url'])
PY
```

**大改先開分支**：小修可以直接提交到 `main`。改動多個 skill、重寫整份檔案或刪除檔案時，先開分支和 PR，等使用者看過再合併，不要自行合併：

1. 從第 1 步的 SHA 開分支：`gh api repos/jiangyanmu/agent-skills/git/refs -f ref=refs/heads/<分支> -f sha=<SHA>`
2. 用上面的程式提交，`branchName` 改成該分支。同一分支再次提交時，SHA 改讀該分支的最新版。
3. 開 PR：`gh pr create -R jiangyanmu/agent-skills --base main --head <分支> --title "<標題>" --body "<說明>"`

**沒有終端機，但接了 GitHub MCP**：先用 `get_file_contents` 讀檔並記下 `sha`，再用 `create_or_update_file` 帶著這個 `sha` 逐檔提交，版本不符就重讀。不要用 `push_files`，它不核對讀檔時的版本，可能蓋掉別人的更新。

**同步**：GitHub 上的 `main` 是唯一版本，每次使用都重新讀取，不維護本機副本。

**例外**

- 使用者要的成品，例如讀書報告的 HTML 和 PDF，照常存到使用者指定的位置。
- 腳本一定要有檔案才能執行或測試時，只取那一個檔案，放進系統暫存資料夾裡新建的子資料夾，用完只刪除自己建立的那個子資料夾。使用者不同意刪除就保留，並告知位置。
- 不要為了清除痕跡而刪改 shell 歷史、系統紀錄或使用者原有的檔案。

沒有 `gh` 也沒有 GitHub MCP、沒有登入或沒有寫入權限時，不要索取密碼或 token。把修改後的內容或差異貼給使用者，請他們在 GitHub 網頁上編輯。

## Skills 索引

| Skill | 什麼時候用 | 不要用在 | SKILL.md |
| --- | --- | --- | --- |
| `calm-ui-style` | 做或改待辦、習慣、行程、學習、閱讀、健康、記帳這類個人工具的網頁；想要安靜、乾淨、不擁擠的畫面，或要這套配色和字體；畫面太擠、字太多、手機版難讀 | 股票頁面（用 `stock-ui-style`）、課程讀書報告、要一次看大量資料的表格或後台 | [原始檔](https://raw.githubusercontent.com/jiangyanmu/agent-skills/main/skills/calm-ui-style/SKILL.md) |
| `lecture-study-report` | 整理、翻譯 PDF、PPTX 或 Google Drive 課件，做成附來源頁碼的讀書報告（HTML＋A4 PDF）、考前複習講義 | 一般文件摘要、非課程資料 | [原始檔](https://raw.githubusercontent.com/jiangyanmu/agent-skills/main/skills/lecture-study-report/SKILL.md) |
| `presentation-script` | 寫或修改簡報的口說逐字稿（白話、計時、讀音、Q&A 備答），並做成上台看的提詞頁：一行一句、停頓記號、螢光筆重點、全文／關鍵字、深淺色 | 書面報告、投影片本身的設計 | [原始檔](https://raw.githubusercontent.com/jiangyanmu/agent-skills/main/skills/presentation-script/SKILL.md) |
| `project-memory` | 替專案建立或整理 AI 的長期記憶：寫一則記憶、整理 MEMORY.md、判斷該寫進記憶、程式、hook 還是 AGENTS.md | 寫給人看的專案文件、README | [原始檔](https://raw.githubusercontent.com/jiangyanmu/agent-skills/main/skills/project-memory/SKILL.md) |
| `stock-ui-style` | 做或改台股網頁、選股名單、儀表板、研究報告或股價圖：K 線、個股浮窗、紅漲綠跌、深淺主題、標籤與表格 | 非股票類網頁、美股配色（綠漲紅跌） | [原始檔](https://raw.githubusercontent.com/jiangyanmu/agent-skills/main/skills/stock-ui-style/SKILL.md) |

要固定版本時，把網址裡的 `main` 換成某個 commit 的 SHA。
