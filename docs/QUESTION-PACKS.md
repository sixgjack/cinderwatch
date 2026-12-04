# 題包 Question packs

學生每次開局前先選一個「題包」（例如 HKDSE ICT、中一數學），之後每個指令都問該題包的題目。
Before every run, students choose a question pack (for example HKDSE ICT or S1 Maths); every command then asks a question from that pack.

- 每個題包是 `data/packs/` 裏的一個 JSON 檔：`data/packs/<題包編號>.json`。
  Each pack is one JSON file: `data/packs/<pack id>.json`.
- `hkdse-ict.json` 是內置題包：題目仍在 `data/questions*.json`，建置時嵌入 `index.html`，所以離線或單一檔案也能玩。
  `hkdse-ict.json` is the built-in pack. Its questions stay in `data/questions*.json` and are embedded in `index.html`, so the game works offline as a single file.
- `s1-computing-sample.json` 是 20 題的示範題包（由 `tools/samples/s1-s3-computing.csv` 轉換）。
  `s1-computing-sample.json` is a 20-question sample pack, converted from `tools/samples/s1-s3-computing.csv`.

---

## 中文：老師怎樣加一個題包

### 方法一：用 Excel／Google 試算表（建議）

1. 開一張試算表，第一行寫標題（次序不限）：

   | topic | difficulty | question_zh | question_en | a_zh | a_en | b_zh | b_en | c_zh | c_en | d_zh | d_en | answer | explanation_zh | explanation_en |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

   - 標題也可以用中文：`課題`、`難度`、`題目`、`題目英文`、`A`、`B`、`C`、`D`、`A英文`…、`答案`、`解說`、`解說英文`。
   - `topic` 課題：寫課題名稱，例如「代數」。同名的題目歸入同一課題（遊戲內可勾選）。可另加 `topic_en` 欄寫英文課題名。
   - `difficulty` 難度：1／2／3 或 易／中／難（留空 = 1）。建塔問易題，升級問中、難題。
   - 英文欄可以留空，遊戲會顯示中文。
   - 選擇題：填 A、B（最多 D），`answer` 寫字母 A–D。
   - 填充題：選項全部留空，`answer` 寫所有可接受答案，用 `|` 分隔，例如 `14|十四`（不分大小寫、忽略空格）。
   - `explanation_zh` 解說必須填寫：學生答完一定會看到。
   - 可選欄：`id` 編號（固定編號；留空則自動由題目文字產生）、`tags` 標籤。
   - 題目和解說可用 `**粗體**`、`` `程式碼` ``，以及用三個反引號包住的程式碼區塊。
2. 另存為 CSV：Excel 用「CSV UTF-8（逗號分隔）」；Google 試算表用「檔案 → 下載 → CSV」。
3. 轉換、檢查、建置：

   ```sh
   python3 tools/pack_from_csv.py 中一數學.csv --id s1-maths --name "中一數學|S1 Maths" \
       --subject "數學|Maths" --level S1 --icon star --colour "#7fc8ff"
   python3 tools/check_questions.py data/packs/s1-maths.json
   python3 tools/build.py
   ```

   - `--id` 只可用小寫英文、數字和 `-`，例如 `s1-maths`、`s3-chi-history`。
   - 之後修改試算表，再執行同一條指令即可；題包的名稱、說明、圖示會保留。
   - **改了題目文字而沒有 `id` 欄，該題的編號會改變，學生在該題的紀錄會重新計算。** 想保留紀錄，請加 `id` 欄。

### 方法二：直接寫 JSON

最少要有 `id`、`name`、`topics`、`questions`：

```json
{
  "id": "s1-maths",
  "name": { "zh": "中一數學", "en": "S1 Maths" },
  "subject": { "zh": "數學", "en": "Maths" },
  "level": "S1",
  "description": { "zh": "整數、代數入門。", "en": "Integers and first steps in algebra." },
  "icon": "star",
  "colour": "#7fc8ff",
  "topics": [
    { "code": "T1", "zh": "整數", "en": "Integers" },
    { "code": "T2", "zh": "代數", "en": "Algebra" }
  ],
  "questions": [
    { "id": "s1m-int-001", "t": "T1", "d": 1, "k": "m", "tags": ["整數"],
      "zh": { "s": "(-3) + 5 = ?", "o": ["-8", "-2", "2", "8"], "x": "由 -3 向右數 5 格，得 2。" },
      "en": { "s": "(-3) + 5 = ?", "o": ["-8", "-2", "2", "8"], "x": "Count 5 steps right from -3 to reach 2." },
      "a": 2 },
    { "id": "s1m-alg-001", "t": "T2", "d": 2, "k": "f", "tags": ["代數"],
      "zh": { "s": "若 x + 4 = 9，x = ?", "x": "兩邊減 4：x = 5。" },
      "a": ["5"] }
  ]
}
```

| 欄位 | 說明 |
|---|---|
| `id` | 題包編號，須與檔名相同（`s1-maths` → `s1-maths.json`）。 |
| `name` / `short` | 名稱；`short` 是題目卡上的短名（可省略）。 |
| `subject`、`level`、`description` | 科目、級別（例如 `S1–S3`）、一句說明。 |
| `icon` | 遊戲像素圖示名稱，例如 `star`、`crystal`、`core`、`lantern`、`flame`、`coin`、`helm`、`hourglass`、`bell`、`prism`、`frost`、`gale`、`meteor`、`ore`。 |
| `colour` | 題包顏色，例如 `#7fc8ff`。 |
| `sample` | `true` 時顯示「示範」標籤。 |
| `order` | 排列次序（數字小者在前）。 |
| `topics` | 課題：`code`（1–6 個英文字母或數字，只在本題包內使用）、`zh`、`en`。 |
| `questions` | 題目。`t` 課題代號、`d` 難度 1–3、`k`：`m` 選擇題（`o` 選項 2–5 個，`a` 為正確選項的位置，0 = 第一個）或 `f` 填充題（`a` 為可接受答案的列表）、`tags`、`zh`／`en` 各有 `s` 題目、`x` 解說。`en` 可省略。 |

**題目編號（`id`）在所有題包之間都不可重複**，因為學生的紀錄是按編號保存的。建議用題包縮寫作開頭，例如 `s1m-…`。

### 檢查

`python3 tools/check_questions.py` 會檢查所有題包；加上檔名只檢查那一個。每個問題一行，例如：

```
data/packs/s1-maths.json s1m-int-001: a must be the index of the right option (0 = the first option, 1 = the second, ...)
data/packs/s1-maths.json s1m-alg-002: this id is already used in data/packs/s2-maths.json; ids must be unique across all packs
```

有問題的題包在建置時會被略過（會顯示 WARNING），其他題包不受影響。

### 給老師的連結

- `#pack=s1-maths`：開局時預先選好該題包。
- `#pack=s1-maths&topics=T2`：同時只勾選某些課題（逗號分隔）。
- 例：`https://tower.sixgjack.com/#pack=s1-computing-sample&topics=T3,T4`
- 題包編號不存在時，遊戲會提示並改用 HKDSE ICT。

### 學生的紀錄：分題包或共用

| 分題包 | 共用 |
|---|---|
| 每題的答題紀錄、答對進度條、錯題、「錯題特訓」、勾選的課題 | 累計答對／答題數（用來解鎖塔、護符）、守城者等級、烽火、成就、排行榜、圖鑑 |

---

## English: adding a pack

### Route 1: a spreadsheet (recommended)

1. First row = headings (any order): `topic, difficulty, question_zh, question_en, a_zh, a_en, b_zh, b_en, c_zh, c_en, d_zh, d_en, answer, explanation_zh, explanation_en`, optionally `topic_en`, `id`, `tags`. Chinese headings (`課題`, `難度`, `題目`, `答案`, `解說`, `A`–`D` …) work too.
   - `topic`: the topic name; rows with the same name form one topic, which students can tick on or off.
   - `difficulty`: 1/2/3 or 易/中/難 (empty = 1). Building asks easy questions, upgrades ask medium and hard ones.
   - English columns may be empty; the game then shows the Chinese.
   - Multiple choice: fill options A, B (up to D); `answer` is the letter.
   - Short answer: leave every option empty; `answer` lists the accepted answers separated by `|`, e.g. `14|fourteen` (case and spaces are ignored).
   - `explanation_zh` is required: students always see it after answering.
   - Text may use `**bold**`, `` `code` `` and fenced code blocks.
2. Save as CSV (Excel: "CSV UTF-8 (Comma delimited)"; Google Sheets: File → Download → CSV).
3. Convert, check, build:

   ```sh
   python3 tools/pack_from_csv.py s1-maths.csv --id s1-maths --name "中一數學|S1 Maths" \
       --subject "數學|Maths" --level S1 --icon star --colour "#7fc8ff"
   python3 tools/check_questions.py data/packs/s1-maths.json
   python3 tools/build.py
   ```

   Re-running after editing the sheet keeps the pack's name, description and icon. Without an `id` column a question's id comes from its Chinese text, so **editing the text restarts that question's history**; add an `id` column to avoid that.

### Route 2: JSON by hand

See the example above. Required: `id` (same as the file name), `name`, `topics` (each with a `code` of 1–6 letters or digits, `zh`, `en`) and `questions` in the game's usual shape (`id, t, d, k, tags, zh {s, x, o?, fig?}, en? {…}, a, yn?`; full rules in the docstring of `tools/check_questions.py`). **Question ids must be unique across every pack**, because player progress is stored by id.

### Checking

`python3 tools/check_questions.py` checks every pack (or only the files you name) and prints one actionable line per problem. A pack with problems is skipped by `tools/build.py` with a WARNING; the rest of the build carries on.

### Teacher links

`#pack=<id>` preselects a pack; `&topics=T1,T2` also ticks just those topics. An unknown id shows a short notice and falls back to HKDSE ICT.

### What is per pack and what is shared

Per pack: each question's history, the progress bar (questions answered right at least once), missed questions and the review run, and the ticked topics. Shared: the all-time right/answered counters (they unlock towers and charms), warden level, beacon, achievements, codex and the leaderboard.

## How loading works / 載入與部署

- `tools/build.py` embeds the built-in pack (`"embed": true`, HKDSE ICT) as `QBANK` and a small manifest of every pack (`QPACKS`: names, counts, topics, file hash) in `index.html`. Every other pack is written to `packs/<id>.json` **next to each built `index.html`**.
- The game fetches `packs/<id>.json?v=<hash>` only when a student picks that pack (or it was their last pack), keeps it in memory, and lets the browser cache it. `server/app.py` serves `/packs/<id>.json` with an ETag and `Cache-Control: public, max-age=86400`; a rebuild changes the hash, so students get the new version at once.
- **Deploy = copy `index.html` and the whole `packs/` folder side by side** (plus `server/app.py` when the server changed). Any static host works too. Opened straight from a file (`file://`), only the built-in HKDSE ICT pack can load; choosing another pack shows a message and offers HKDSE ICT.
- 部署時要把 `index.html` 和整個 `packs/` 資料夾放在同一位置（伺服器有改動時亦要更新 `server/app.py`）。
