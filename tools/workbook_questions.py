#!/usr/bin/env python3
"""Workbook-aligned questions for Cinderwatch.

Every question here is ORIGINAL: written for this game in our own words, with our own numbers,
scenarios and options. The chapter list of a set of HKDSE ICT workbooks (Compulsory Parts A-E) was
used only as a checklist of which concepts to cover and at what level; no question, passage, table
or wording was copied from them.

Writes data/questions-extra2.json in the same shape as data/questions-extra.json.
Ids use the prefix `w-` plus the part and chapter, e.g. `w-a3-...` = Compulsory A, chapter 3.

Kinds: 'm' multiple choice (a = index), 'f' fill in (a = accepted answers),
'm' with yn: True = yes/no or TRUE/FALSE question shown as two big buttons.
"""
import hashlib, json, os

Q = []


def M(id, t, d, tags, zs, zo, zx, es, eo, ex, a):
    # The game shows options in the order given, so spread the right answer over A-D with a fixed,
    # id-based rotation (stable across runs). None of these options depend on their position.
    n = len(zo)
    r = int(hashlib.md5(id.encode('utf-8')).hexdigest(), 16) % n
    zo, eo, a = zo[r:] + zo[:r], eo[r:] + eo[:r], (a - r) % n
    Q.append({'id': id, 't': t, 'd': d, 'k': 'm', 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': a})


def F(id, t, d, tags, zs, zx, es, ex, a):
    Q.append({'id': id, 't': t, 'd': d, 'k': 'f', 'tags': tags, 'zh': {'s': zs, 'x': zx}, 'en': {'s': es, 'x': ex}, 'a': a})


def YN(id, t, d, tags, zs, zx, es, ex, yes, tf=False):
    zo, eo = (['TRUE', 'FALSE'], ['TRUE', 'FALSE']) if tf else (['是', '否'], ['Yes', 'No'])
    Q.append({'id': id, 't': t, 'd': d, 'k': 'm', 'yn': True, 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': 0 if yes else 1})


def code(s):
    return '\n\n```text\n' + s.strip('\n') + '\n```'


# ================================================================ A  Information processing
# ---------------------------------------------------------------- A1 Introduction to information processing
M("w-a1-is-components", 'A', 1, ['資訊系統'], "以下哪一項**不是**資訊系統的組成部分？",
  ["硬件和軟件", "數據", "使用者和程序", "公司的廣告預算"],
  "資訊系統由數據、處理程序、資訊科技（硬件和軟件）及使用者組成；廣告預算與系統本身無關。",
  "Which of these is **not** a part of an information system?",
  ["Hardware and software", "Data", "People and procedures", "The company's advertising budget"],
  "An information system is made of data, processes, IT (hardware and software) and the people who use it; an advertising budget is not part of it.", 3)
M("w-a1-collect-survey", 'A', 1, ['數據收集'], "學生會想知道全校同學最喜歡小食部的哪款午餐。最合適的數據收集方法是：",
  ["網上問卷調查", "在實驗室進行實驗", "閱讀政府統計報告", "觀察天氣"],
  "要收集大量同學的意見，網上問卷既快又方便統計。",
  "The student union wants to know which tuck-shop lunch the whole school likes best. The most suitable way to collect the data is:",
  ["an online questionnaire", "a laboratory experiment", "reading a government statistics report", "watching the weather"],
  "An online questionnaire collects many students' opinions quickly and is easy to tally.", 0)
YN("w-a1-raw-data", 'A', 1, ['數據與資訊'], "感應器記錄了一串數字 `23, 24, 24, 26`，沒有任何單位或說明。這是未經處理的**數據**，而不是資訊嗎？",
   "沒有上下文和意義的數字只是數據；經處理、加上意義（例如「課室溫度上升了 3°C」）才成為資訊。",
   "A sensor records the numbers `23, 24, 24, 26` with no units or labels. Is this raw **data** rather than information?",
   "Numbers with no context or meaning are data; once processed and given meaning (for example 'the classroom warmed up by 3 °C') they become information.", True)
M("w-a1-transmission", 'A', 1, ['資訊處理'], "學校每天把出席紀錄經網絡傳送到教育局的伺服器。這屬於哪一個資訊處理步驟？",
  ["收集", "傳送", "排序", "儲存"],
  "把數據由一處送到另一處，就是傳送（transmission）。",
  "Every day a school sends its attendance records over the network to the Education Bureau's server. Which information process is this?",
  ["Collection", "Transmission", "Sorting", "Storage"],
  "Moving data from one place to another is transmission.", 1)
M("w-a1-systems-analyst", 'A', 1, ['資訊科技專業人員'], "誰主要負責研究員工現時的工作方式，並為新系統訂出需求？",
  ["系統分析員", "網絡管理員", "數據輸入員", "技術員"],
  "系統分析員了解用戶需要，分析現有系統，再設計新系統的規格。",
  "Who mainly studies how staff work now and writes the requirements for a new system?",
  ["Systems analyst", "Network administrator", "Data entry clerk", "Technician"],
  "A systems analyst finds out what users need, studies the current system and specifies the new one.", 0)
YN("w-a1-iot", 'A', 1, ['資訊年代', '物聯網'], "「物聯網」（IoT）是指日常物件裝上感應器，並經網絡互相交換數據嗎？",
   "例如智能電錶、智能門鎖和可穿戴裝置，都會經網絡傳送和接收數據。",
   "Does the 'Internet of Things' (IoT) mean everyday objects fitted with sensors that exchange data over a network?",
   "Smart meters, smart door locks and wearables, for example, all send and receive data over a network.", True)

# ---------------------------------------------------------------- A2 Data organisation and data control
M("w-a2-transcription", 'A', 1, ['數據控制', '錯誤類型'], "職員把手寫表格上的「7」看成「1」，並輸入了「1」。這屬於哪一類錯誤？",
  ["抄寫錯誤", "截斷錯誤", "溢出錯誤", "語法錯誤"],
  "把來源數據抄錯（看錯、打錯）屬於抄寫錯誤（transcription error）。",
  "A clerk misreads a handwritten '7' as '1' and types '1'. What kind of error is this?",
  ["Transcription error", "Truncation error", "Overflow error", "Syntax error"],
  "Copying the source data wrongly (misreading or mistyping) is a transcription error.", 0)
YN("w-a2-barcode-entry", 'A', 1, ['數據控制'], "以條碼閱讀器代替鍵盤輸入貨品編號，可以減少抄寫錯誤嗎？",
   "條碼由機器直接讀取，不用人手逐個字輸入，因此較少出錯。",
   "Does using a barcode reader instead of a keyboard to enter product codes reduce transcription errors?",
   "The machine reads the code directly instead of a person typing each digit, so there are fewer mistakes.", True)
F("w-a2-odd-parity", 'A', 1, ['同位檢查'], "使用**奇**同位（odd parity）。7 位數據 `1101001` 的同位位元應是 0 還是 1？",
  "數據中有 4 個 1（偶數），要令 1 的總數變成奇數，同位位元須為 1。",
  "Using **odd** parity, what should the parity bit be for the 7-bit data `1101001`: 0 or 1?",
  "The data has four 1s (even), so the parity bit must be 1 to make the total number of 1s odd.", ['1'])
YN("w-a2-parity-error", 'A', 2, ['同位檢查'], "系統使用**偶**同位。接收到的 8 位數據（已包括同位位元）是 `10110110`。接收方會偵測到錯誤嗎？",
   "數一數 1 的數目：共 5 個，是奇數，不符合偶同位，所以會偵測到錯誤。",
   "A system uses **even** parity. The 8 bits received (parity bit included) are `10110110`. Will the receiver detect an error?",
   "Count the 1s: there are five, an odd number, which breaks even parity, so an error is detected.", True)
YN("w-a2-parity-two-bits", 'A', 2, ['同位檢查'], "如果傳送時剛好有**兩個**位元同時出錯，同位檢查能偵測到嗎？",
   "兩個位元同時改變，1 的數目的奇偶性不變，所以同位檢查偵測不到。",
   "If exactly **two** bits are flipped during transmission, can a parity check detect it?",
   "Flipping two bits leaves the count of 1s odd or even as before, so parity cannot detect it.", False)
M("w-a2-length-check", 'A', 1, ['數據驗證'], "註冊表格拒絕少於 8 個字元的密碼。這是哪一種數據驗證？",
  ["長度檢查", "範圍檢查", "類型檢查", "存在檢查"],
  "檢查輸入的字元數目是否符合要求，就是長度檢查。",
  "A sign-up form rejects passwords shorter than 8 characters. Which validation check is this?",
  ["Length check", "Range check", "Type check", "Presence check"],
  "Checking how many characters were entered is a length check.", 0)
YN("w-a2-type-check", 'A', 1, ['數據驗證'], "「數量」欄只接受數字，輸入 `abc` 便會被拒絕。這是**類型檢查**嗎？",
   "檢查數據是否屬於正確的數據類型（例如整數），就是類型檢查。",
   "A 'Quantity' field only accepts numbers, so `abc` is rejected. Is this a **type check**?",
   "Checking that data is of the right data type (such as an integer) is a type check.", True)
M("w-a2-hierarchy", 'A', 1, ['數據組織'], "以下哪一項把數據組織的單位由**小至大**正確排列？",
  ["字符 → 欄位 → 記錄 → 檔案", "欄位 → 字符 → 檔案 → 記錄", "記錄 → 欄位 → 字符 → 檔案", "檔案 → 記錄 → 欄位 → 字符"],
  "字符組成欄位，欄位組成記錄，多個記錄組成檔案（或數據表）。",
  "Which list puts the units of data organisation from **smallest to largest**?",
  ["Character → field → record → file", "Field → character → file → record", "Record → field → character → file", "File → record → field → character"],
  "Characters make up a field, fields make up a record, and records make up a file (or table).", 0)
M("w-a2-sequential-job", 'A', 2, ['檔案存取'], "以下哪一項工作最適合使用**順序存取**？",
  ["按員工編號次序列印全公司的月薪單", "在櫃檯即時查詢某位顧客的戶口結餘", "在提款機核對某張卡的密碼", "查找圖書館中某一本書的位置"],
  "順序存取由頭到尾逐個記錄處理，適合要處理全部記錄的工作；只找某一個記錄則應用直接存取。",
  "Which job is best suited to **sequential access**?",
  ["Printing every employee's monthly payslip in staff-number order", "Looking up one customer's balance at a counter", "Checking one card's PIN at an ATM", "Finding where one particular library book is"],
  "Sequential access goes through records from first to last, which suits jobs that process every record; finding a single record calls for direct access.", 0)

# ---------------------------------------------------------------- A3 Data representation
F("w-a3-bin2hex", 'A', 1, ['數制', '十六進制'], "把二進制數 `10111110` 轉換為十六進制數。",
  "每 4 位一組：`1011` = B，`1110` = E，所以是 BE。",
  "Convert the binary number `10111110` to hexadecimal.",
  "Split into groups of 4 bits: `1011` = B and `1110` = E, giving BE.", ['BE', 'be', 'Be'])
F("w-a3-unsigned-10bit", 'A', 1, ['數制', '無號整數'], "10 位**無號**二進制整數可表示的最大十進制數是多少？",
  "n 位無號整數的最大值是 2ⁿ − 1：2¹⁰ − 1 = 1023。",
  "What is the largest denary value a 10-bit **unsigned** binary integer can hold?",
  "The largest n-bit unsigned value is 2ⁿ − 1: 2¹⁰ − 1 = 1023.", ['1023'])
F("w-a3-sign-magnitude", 'A', 2, ['數制', '符號數值'], "8 位**符號及數值**（sign-and-magnitude）表示法中，`10001011` 代表哪一個十進制數？",
  "最左一位是符號位（1 = 負），其餘 7 位 `0001011` = 11，所以是 −11。",
  "In 8-bit **sign-and-magnitude**, which denary number does `10001011` stand for?",
  "The leftmost bit is the sign (1 = negative) and the other 7 bits `0001011` = 11, so it is −11.", ['-11', '−11'])
F("w-a3-hex-add", 'A', 2, ['數制', '十六進制'], "計算十六進制加法 `2B` + `1C`，以十六進制表示答案。",
  "2B = 43，1C = 28，43 + 28 = 71 = 4 × 16 + 7，即 47。",
  "Work out the hexadecimal sum `2B` + `1C`. Give the answer in hexadecimal.",
  "2B = 43 and 1C = 28; 43 + 28 = 71 = 4 × 16 + 7, which is 47.", ['47'])
F("w-a3-hex-digits-24", 'A', 1, ['數制', '十六進制'], "一個 24 位的顏色代碼，以十六進制書寫需要多少個數位？",
  "每個十六進制數位代表 4 位：24 ÷ 4 = 6，例如 `#3A7F2C`。",
  "How many hexadecimal digits are needed to write a 24-bit colour code?",
  "Each hex digit stands for 4 bits: 24 ÷ 4 = 6, as in `#3A7F2C`.", ['6'])
YN("w-a3-4bit-32", 'A', 1, ['數制'], "4 個位元可以表示 32 個不同的值嗎？",
   "每個位元有 2 種狀態，4 位只有 2⁴ = 16 個組合（`0000` 至 `1111`）；32 個值需要 5 位。",
   "Can 4 bits represent 32 different values?",
   "Each bit has 2 states, so 4 bits give only 2⁴ = 16 patterns (`0000` to `1111`); 32 values need 5 bits.", False)
F("w-a3-twos-subtract", 'A', 3, ['二補碼'], "以 8 位二補碼計算 `00010010` − `00011001`，以 8 位二進制表示答案。",
  "18 − 25 = −7。7 = `00000111`，取反得 `11111000`，加 1 得 `11111001`。",
  "Using 8-bit two's complement, work out `00010010` − `00011001`. Give the answer as 8 bits.",
  "18 − 25 = −7. 7 = `00000111`; flip the bits to get `11111000` and add 1: `11111001`.", ['11111001'])
F("w-a3-ascii-digit", 'A', 1, ['字符編碼', 'ASCII'], "字符 `0` 的 ASCII 碼是 48。字符 `7` 的 ASCII 碼是多少？",
  "數字字符在 ASCII 中是連續的：48 + 7 = 55。注意字符 `7` 的編碼不是數值 7。",
  "The ASCII code of the character `0` is 48. What is the ASCII code of the character `7`?",
  "Digit characters are consecutive in ASCII: 48 + 7 = 55. Note that the code for the character `7` is not the number 7.", ['55'])
F("w-a3-utf8-bytes", 'A', 2, ['字符編碼', 'Unicode'], "在 UTF-8 中，每個英文字母佔 1 字節，每個常用中文字佔 3 字節。字串 `ICT課程` 共佔多少字節？",
  "3 個英文字母 × 1 + 2 個中文字 × 3 = 3 + 6 = 9 字節。",
  "In UTF-8 each English letter takes 1 byte and each common Chinese character takes 3 bytes. How many bytes does the string `ICT課程` take?",
  "3 letters × 1 + 2 Chinese characters × 3 = 3 + 6 = 9 bytes.", ['9'])
YN("w-a3-ascii-case", 'A', 1, ['字符編碼', 'ASCII'], "在 ASCII 中，每個英文大楷字母的編碼都比對應的細楷字母**大** 32 嗎？",
   "剛好相反：大楷較小。例如 `A` = 65、`a` = 97，大楷比細楷小 32。",
   "In ASCII, is the code of each capital letter 32 **more** than the code of the same small letter?",
   "It is the other way round: capitals are lower. For example `A` = 65 and `a` = 97, so the capital is 32 less.", False)
F("w-a3-unsigned-overflow", 'A', 3, ['溢出', '無號整數'], "一個 8 位**無號**暫存器計算 200 + 100，只保留最低的 8 位。暫存器中的十進制值是多少？",
  "300 超出 8 位上限 255，第 9 位被捨棄：300 − 256 = 44。這就是溢出。",
  "An 8-bit **unsigned** register works out 200 + 100 and keeps only the lowest 8 bits. What denary value is left in the register?",
  "300 is above the 8-bit limit of 255, so the 9th bit is lost: 300 − 256 = 44. This is overflow.", ['44'])

# ---------------------------------------------------------------- A4 Multimedia elements and digitalisation
YN("w-a4-bitmap-zoom", 'A', 1, ['多媒體', '點陣圖'], "把一幅點陣圖放大很多倍，畫面會出現鋸齒或格仔（像素化）嗎？",
   "點陣圖由固定數目的像素組成，放大後每個像素變大，便會見到格仔；向量圖則不會。",
   "If you enlarge a bitmap image many times, will it look blocky (pixelated)?",
   "A bitmap has a fixed number of pixels; enlarging makes each pixel bigger and the blocks show. Vector graphics do not have this problem.", True)
F("w-a4-video-size", 'A', 2, ['多媒體', '檔案大小'], "一段影片的位元率是 5 Mbps，長 2 分鐘。檔案大小約為多少 **MB**？（1 MB = 8 Mb）",
  "5 Mbps × 120 秒 = 600 Mb；600 ÷ 8 = 75 MB。",
  "A video has a bitrate of 5 Mbps and lasts 2 minutes. About how many **MB** is the file? (1 MB = 8 Mb)",
  "5 Mbps × 120 s = 600 Mb; 600 ÷ 8 = 75 MB.", ['75'])
F("w-a4-colour-bits", 'A', 2, ['多媒體', '色彩深度'], "一幅圖像要能顯示**最少 1000 種**顏色，色彩深度最少需要多少位？",
  "2⁹ = 512 不足，2¹⁰ = 1024 足夠，所以最少要 10 位。",
  "An image must be able to show **at least 1000** colours. What is the smallest colour depth, in bits?",
  "2⁹ = 512 is not enough and 2¹⁰ = 1024 is, so at least 10 bits are needed.", ['10'])
M("w-a4-gif", 'A', 1, ['多媒體', '檔案格式'], "網頁上一個顏色不多的小型循環動畫圖示，最適合用哪種格式？",
  ["GIF", "TXT", "MP3", "CSV"],
  "GIF 支援簡單動畫和最多 256 色，適合小型循環動畫。",
  "Which format best suits a small looping animated icon with few colours on a web page?",
  ["GIF", "TXT", "MP3", "CSV"],
  "GIF supports simple animation with up to 256 colours, which suits small looping animations.", 0)
M("w-a4-mp3", 'A', 1, ['多媒體', '壓縮'], "MP3 是：",
  ["有損壓縮的聲音格式", "無損壓縮的圖像格式", "未經壓縮的影片格式", "向量圖形格式"],
  "MP3 捨棄人耳不易察覺的聲音細節，以有損壓縮大幅縮小檔案。",
  "MP3 is:",
  ["a lossy compressed audio format", "a lossless compressed image format", "an uncompressed video format", "a vector graphics format"],
  "MP3 throws away sound detail the ear hardly notices, using lossy compression to shrink files a lot.", 0)
M("w-a4-adc", 'A', 1, ['模擬與數碼'], "把歌手經咪高峰傳來的聲音轉換為電腦可儲存的數據，需要用到：",
  ["模擬－數碼轉換器（ADC）", "數碼－模擬轉換器（DAC）", "繪圖機", "數據機"],
  "聲音是連續的模擬訊號，要經 ADC 取樣後才變成數碼數據；DAC 則把數碼轉回模擬（例如揚聲器輸出）。",
  "To turn a singer's voice from a microphone into data a computer can store, you need:",
  ["an analogue-to-digital converter (ADC)", "a digital-to-analogue converter (DAC)", "a plotter", "a modem"],
  "Sound is a continuous analogue signal; an ADC samples it into digital data. A DAC goes the other way, e.g. for speaker output.", 0)
YN("w-a4-sample-size", 'A', 2, ['多媒體', '聲音'], "其他設定不變，把錄音的取樣大小由 8 位改為 16 位，未壓縮檔案的大小會加倍嗎？",
   "檔案大小 = 取樣率 × 取樣大小 × 時間 × 聲道數，取樣大小加倍，檔案大小便加倍。",
   "With all other settings unchanged, does changing a recording's sample size from 8 bits to 16 bits double the uncompressed file size?",
   "File size = sampling rate × sample size × time × channels, so doubling the sample size doubles the size.", True)
M("w-a4-txt", 'A', 1, ['多媒體', '檔案格式'], "哪一種檔案格式只儲存純文字，不包含字型、格式或圖像？",
  ["TXT", "DOCX", "PDF", "PPTX"],
  "TXT 是純文字檔，幾乎任何程式都能開啟，但不保存格式。",
  "Which file format stores plain text only, with no fonts, formatting or images?",
  ["TXT", "DOCX", "PDF", "PPTX"],
  "TXT is plain text that almost any program can open, but it keeps no formatting.", 0)
F("w-a4-pixels", 'A', 1, ['多媒體', '解像度'], "一幅 1920 × 1080 的圖像共有多少個像素？",
  "1920 × 1080 = 2 073 600 個像素。",
  "How many pixels are in a 1920 × 1080 image?",
  "1920 × 1080 = 2 073 600 pixels.", ['2073600', '2 073 600', '2,073,600'])

# ---------------------------------------------------------------- A5 Spreadsheet
M("w-a5-mixed-ref", 'A', 2, ['試算表', '混合參照'], "儲存格 D3 的公式是 `=$B3*C$1`。把它**複製**到 E5 後，E5 的公式是：",
  ["`=$B5*D$1`", "`=$B3*C$1`", "`=$C5*D$1`", "`=$B5*D$3`"],
  "由 D3 到 E5：欄向右移 1、列向下移 2。`$B3` 的欄固定、列變成 5；`C$1` 的列固定、欄變成 D。",
  "Cell D3 holds `=$B3*C$1`. After it is **copied** to E5, the formula in E5 is:",
  ["`=$B5*D$1`", "`=$B3*C$1`", "`=$C5*D$1`", "`=$B5*D$3`"],
  "From D3 to E5 is one column right and two rows down. In `$B3` the column is fixed and the row becomes 5; in `C$1` the row is fixed and the column becomes D.", 0)
F("w-a5-precedence", 'A', 1, ['試算表', '運算次序'], "A1 = 6，A2 = 3。公式 `=A1+A2^2/3` 的結果是多少？",
  "先計算次方：3² = 9；再除：9 ÷ 3 = 3；最後加：6 + 3 = 9。",
  "A1 = 6 and A2 = 3. What is the result of `=A1+A2^2/3`?",
  "Powers first: 3² = 9; then divide: 9 ÷ 3 = 3; then add: 6 + 3 = 9.", ['9'])
F("w-a5-average-blank", 'A', 2, ['試算表', '函數'], "B1 至 B4 依次是 10、20、（空白）、30。`=AVERAGE(B1:B4)` 的結果是多少？",
  "AVERAGE 會忽略空白儲存格：(10 + 20 + 30) ÷ 3 = 20。",
  "B1 to B4 hold 10, 20, (blank), 30. What is the result of `=AVERAGE(B1:B4)`?",
  "AVERAGE ignores blank cells: (10 + 20 + 30) ÷ 3 = 20.", ['20'])
F("w-a5-round", 'A', 1, ['試算表', '函數'], "`=ROUND(7.26,1)` 的結果是多少？",
  "保留 1 位小數：第 2 位小數是 6，向上進位，得 7.3。",
  "What is the result of `=ROUND(7.26,1)`?",
  "Keep 1 decimal place: the second decimal digit is 6, so round up to 7.3.", ['7.3'])
M("w-a5-pie", 'A', 1, ['試算表', '圖表'], "要顯示陸運會上各社所得分數佔總分的**比例**，最合適的圖表是：",
  ["圓形圖（餅圖）", "折線圖", "散點圖", "雷達圖"],
  "圓形圖顯示各部分佔整體的百分比。折線圖則適合顯示隨時間的變化。",
  "To show each house's **share** of the total points at sports day, the most suitable chart is:",
  ["a pie chart", "a line chart", "a scatter chart", "a radar chart"],
  "A pie chart shows each part as a share of the whole. A line chart suits change over time.", 0)
M("w-a5-filter", 'A', 1, ['試算表', '篩選'], "工作表有全級學生的資料。要暫時只顯示 4A 班的列，而不刪除其他列，應使用：",
  ["篩選（filter）", "刪除列", "合併儲存格", "凍結窗格"],
  "篩選按條件隱藏不符合的列，取消篩選後所有數據仍在。",
  "A worksheet holds the whole form's data. To show only class 4A's rows for now, without deleting the others, use:",
  ["a filter", "delete rows", "merge cells", "freeze panes"],
  "A filter hides rows that do not match; clear it and all the data is still there.", 0)
F("w-a5-sumif", 'A', 2, ['試算表', '函數'], "A2:A5 依次是 `4A`、`4B`、`4A`、`4C`；B2:B5 依次是 12、8、5、9。`=SUMIF(A2:A5,\"4A\",B2:B5)` 的結果是多少？",
  "只把 A 欄是 4A 的列的 B 欄數值相加：12 + 5 = 17。",
  "A2:A5 hold `4A`, `4B`, `4A`, `4C` and B2:B5 hold 12, 8, 5, 9. What is the result of `=SUMIF(A2:A5,\"4A\",B2:B5)`?",
  "Add the B values only on rows where column A is 4A: 12 + 5 = 17.", ['17'])
M("w-a5-div0", 'A', 1, ['試算表', '錯誤值'], "儲存格顯示 `#DIV/0!`，最可能的原因是：",
  ["公式除以 0 或除以空白儲存格", "欄寬太窄", "輸入了文字", "檔案已損毀"],
  "`#DIV/0!` 表示除數是 0（空白儲存格亦當作 0）。欄寬太窄通常顯示 `####`。",
  "A cell shows `#DIV/0!`. The most likely cause is:",
  ["the formula divides by 0 or by a blank cell", "the column is too narrow", "text was typed in", "the file is damaged"],
  "`#DIV/0!` means the divisor is 0 (a blank cell counts as 0). A column that is too narrow usually shows `####`.", 0)
YN("w-a5-range-formula", 'A', 1, ['試算表', '函數'], "`=MAX(C2:C9)-MIN(C2:C9)` 會得出 C2:C9 中最高值與最低值的差嗎？",
   "MAX 找最高值，MIN 找最低值，兩者相減就是差距（全距）。",
   "Does `=MAX(C2:C9)-MIN(C2:C9)` give the difference between the highest and lowest values in C2:C9?",
   "MAX finds the highest value and MIN the lowest; subtracting gives the spread (range).", True)

# ---------------------------------------------------------------- A6 Database management system
BOOK_ZH = "數據表 BOOK 有以下記錄（BID, PRICE）：(B1, 88)、(B2, 120)、(B3, 100)、(B4, 150)、(B5, 95)。"
BOOK_EN = "The table BOOK holds these records (BID, PRICE): (B1, 88), (B2, 120), (B3, 100), (B4, 150), (B5, 95)."
M("w-a6-report", 'A', 1, ['數據庫', 'DBMS'], "在數據庫管理系統（DBMS）中，哪一種物件主要用來把結果以整齊的版面列印出來？",
  ["報表（report）", "表單（form）", "數據表（table）", "巨集（macro）"],
  "報表用來格式化地輸出和列印結果；表單則方便輸入數據。",
  "In a database management system (DBMS), which object is mainly used to print results in a neat layout?",
  ["Report", "Form", "Table", "Macro"],
  "A report formats and prints output; a form makes data entry easier.", 0)
M("w-a6-date-type", 'A', 1, ['數據庫', '數據類型'], "會員數據表中的「入會日期」欄位，最合適的數據類型是：",
  ["日期／時間", "文字", "貨幣", "是／否"],
  "日期類型可以正確排序和計算日期差，文字類型則不行。",
  "For a 'date joined' field in a members table, the most suitable data type is:",
  ["Date/Time", "Text", "Currency", "Yes/No"],
  "A date type sorts correctly and lets you work out the days between dates; text cannot.", 0)
M("w-a6-validation-rule", 'A', 1, ['數據庫', '數據驗證'], "「SCORE」欄位只可存放 0 至 100（包括 0 和 100）的分數。合適的驗證規則是：",
  ["`>= 0 And <= 100`", "`> 0 And < 100`", "`<= 100`", "`Is Not Null`"],
  "要包括兩端的 0 和 100，所以用 >= 和 <=。只寫 <= 100 會接受負數。",
  "The SCORE field may only hold marks from 0 to 100 (0 and 100 included). A suitable validation rule is:",
  ["`>= 0 And <= 100`", "`> 0 And < 100`", "`<= 100`", "`Is Not Null`"],
  "Both ends, 0 and 100, must be allowed, so use >= and <=. `<= 100` alone would let negative numbers in.", 0)
F("w-a6-sql-count", 'A', 2, ['SQL'], BOOK_ZH + "`SELECT COUNT(*) FROM BOOK WHERE PRICE > 100` 的結果是多少？",
  "PRICE 大於 100 的只有 B2（120）和 B4（150）；100 本身不大於 100。結果是 2。",
  BOOK_EN + " What is the result of `SELECT COUNT(*) FROM BOOK WHERE PRICE > 100`?",
  "Only B2 (120) and B4 (150) have PRICE above 100; 100 itself is not above 100. The result is 2.", ['2'])
F("w-a6-sql-and", 'A', 2, ['SQL'], BOOK_ZH + "`SELECT BID FROM BOOK WHERE PRICE >= 95 AND PRICE <= 120` 會傳回多少個記錄？",
  "符合 95 ≤ PRICE ≤ 120 的有 B2（120）、B3（100）、B5（95），共 3 個。",
  BOOK_EN + " How many records does `SELECT BID FROM BOOK WHERE PRICE >= 95 AND PRICE <= 120` return?",
  "B2 (120), B3 (100) and B5 (95) satisfy 95 ≤ PRICE ≤ 120: 3 records.", ['3'])
M("w-a6-order-by", 'A', 1, ['SQL'], "SQL 查詢中，哪一個子句用來把結果**排序**？",
  ["`ORDER BY`", "`GROUP BY`", "`WHERE`", "`FROM`"],
  "`ORDER BY` 排序（預設遞升，加 DESC 為遞降）；`WHERE` 篩選記錄；`GROUP BY` 分組。",
  "In an SQL query, which clause **sorts** the results?",
  ["`ORDER BY`", "`GROUP BY`", "`WHERE`", "`FROM`"],
  "`ORDER BY` sorts (ascending by default, DESC for descending); `WHERE` filters records; `GROUP BY` groups them.", 0)
YN("w-a6-pk-empty", 'A', 1, ['數據庫', '主鍵'], "某些記錄的主鍵欄位可以留空嗎？",
   "主鍵用來唯一識別每個記錄，所以每個記錄都必須有值，而且不可重複。",
   "Can the primary key field be left empty in some records?",
   "A primary key uniquely identifies each record, so every record must have a value and no two may be the same.", False)
M("w-a6-like", 'A', 2, ['SQL'], "`SELECT * FROM MEMBER WHERE NAME LIKE 'Ch%'` 會選出以下哪一個名字？",
  ["`Chow Ka Yan`", "`Ho Chi Wai`", "`Lee Ching`", "` CH`（前面有一個空格）"],
  "`'Ch%'` 表示以 Ch 開頭、其後任意字元。只有 Chow Ka Yan 以 Ch 開頭；其他名字的 Ch 在中間，或前面有空格。",
  "Which name does `SELECT * FROM MEMBER WHERE NAME LIKE 'Ch%'` select?",
  ["`Chow Ka Yan`", "`Ho Chi Wai`", "`Lee Ching`", "` CH` (a space before the letters)"],
  "`'Ch%'` means starting with Ch followed by anything. Only Chow Ka Yan starts with Ch; the others have Ch in the middle or a space in front.", 0)

# ================================================================ B  Computer system fundamentals
# ---------------------------------------------------------------- B1 System unit
M("w-b1-address-bus", 'B', 1, ['匯流排'], "CPU 要讀取某個記憶體位置時，用哪一條匯流排送出該位置的地址？",
  ["地址匯流排", "數據匯流排", "控制匯流排", "USB"],
  "地址匯流排傳送地址；數據匯流排傳送數據；控制匯流排傳送讀／寫等控制訊號。",
  "When the CPU reads a memory location, which bus carries the address of that location?",
  ["Address bus", "Data bus", "Control bus", "USB"],
  "The address bus carries addresses, the data bus carries data, and the control bus carries signals such as read/write.", 0)
F("w-b1-address-lines", 'B', 2, ['匯流排'], "地址匯流排有 20 條線。CPU 最多可以定址多少個不同的記憶體位置？",
  "每條線代表 1 位，20 位地址共有 2²⁰ = 1 048 576 個組合。",
  "An address bus has 20 lines. What is the largest number of different memory locations the CPU can address?",
  "Each line is one bit, and 20 address bits give 2²⁰ = 1 048 576 patterns.", ['1048576', '1 048 576', '1,048,576', '2^20'])
F("w-b1-mips", 'B', 2, ['CPU', '時脈'], "一部 CPU 的時脈速度是 3 GHz，平均每條指令需要 2 個時脈週期。它每秒大約可執行多少**百萬**條指令？",
  "3 GHz = 3000 百萬週期／秒；3000 ÷ 2 = 1500 百萬條指令。",
  "A CPU runs at 3 GHz and needs 2 clock cycles per instruction on average. About how many **million** instructions can it run per second?",
  "3 GHz = 3000 million cycles per second; 3000 ÷ 2 = 1500 million instructions.", ['1500', '1 500', '1,500'])
M("w-b1-data-bus-width", 'B', 2, ['匯流排'], "把數據匯流排由 32 位加闊至 64 位，主要好處是：",
  ["每次傳送可搬運更多數據", "可安裝更多應用程式", "硬碟容量增加", "螢幕解像度提高"],
  "數據匯流排越闊，每次可同時傳送的位元越多，傳送數據便越快。",
  "Widening the data bus from 32 bits to 64 bits mainly lets the computer:",
  ["move more data in each transfer", "install more apps", "store more on the hard disk", "show a higher screen resolution"],
  "A wider data bus carries more bits at once, so data moves faster.", 0)
M("w-b1-gpu", 'B', 1, ['處理器', 'GPU'], "哪一種處理器專為大量**並行**運算而設計，常用於繪圖及訓練人工智能模型？",
  ["圖形處理器（GPU）", "數據機", "網絡介面卡", "ROM 晶片"],
  "GPU 有數以千計的小型核心，適合同時處理大量相同類型的計算。",
  "Which processor is designed for huge numbers of **parallel** calculations and is widely used for graphics and training AI models?",
  ["Graphics processing unit (GPU)", "Modem", "Network interface card", "ROM chip"],
  "A GPU has thousands of small cores, good at doing many similar calculations at the same time.", 0)
YN("w-b1-ir", 'B', 2, ['CPU', '暫存器'], "指令暫存器（IR）存放的是**正在**解碼和執行的指令嗎？",
   "提取後，指令被放入 IR 讓控制單元解碼；下一條指令的地址則放在程式計數器。",
   "Does the instruction register (IR) hold the instruction **currently** being decoded and executed?",
   "After fetching, the instruction is placed in the IR for the control unit to decode; the address of the next one is in the program counter.", True)
M("w-b1-soc", 'B', 1, ['處理器', '最新技術'], "智能手機把 CPU、GPU、記憶體控制器等放在同一塊晶片上，這種設計稱為：",
  ["系統單晶片（SoC）", "主機板", "外置硬碟", "擴充卡"],
  "SoC 把多個部件整合在一塊晶片上，體積小、耗電少，適合流動裝置。",
  "A smartphone puts the CPU, GPU, memory controller and more on one chip. This design is called:",
  ["a system on a chip (SoC)", "a motherboard", "an external hard disk", "an expansion card"],
  "An SoC combines many parts on one chip, making it small and power-efficient for mobile devices.", 0)

# ---------------------------------------------------------------- B2 Primary memory and secondary storage
M("w-b2-speed-order", 'B', 1, ['記憶體', '儲存'], "以下哪一項把存取速度由**最快至最慢**正確排列？",
  ["暫存器 → 快取 → RAM → SSD", "RAM → 暫存器 → SSD → 快取", "SSD → RAM → 快取 → 暫存器", "快取 → SSD → 暫存器 → RAM"],
  "暫存器在 CPU 內，最快；其次是快取、主記憶體 RAM，最後是輔助儲存。",
  "Which list orders access speed from **fastest to slowest**?",
  ["Registers → cache → RAM → SSD", "RAM → registers → SSD → cache", "SSD → RAM → cache → registers", "Cache → SSD → registers → RAM"],
  "Registers are inside the CPU and fastest, then cache, then main memory (RAM), then secondary storage.", 0)
M("w-b2-flash", 'B', 1, ['儲存'], "USB 手指使用哪一種儲存技術？",
  ["快閃記憶體", "磁性儲存", "光學儲存", "磁帶"],
  "USB 手指、SD 卡和 SSD 都使用快閃記憶體，沒有活動部件。",
  "Which storage technology does a USB flash drive use?",
  ["Flash memory", "Magnetic storage", "Optical storage", "Magnetic tape"],
  "USB drives, SD cards and SSDs all use flash memory and have no moving parts.", 0)
M("w-b2-cloud", 'B', 1, ['儲存', '雲端'], "把檔案存放在雲端儲存的一項主要好處是：",
  ["可在任何連接互聯網的裝置上存取", "不需要互聯網連線", "檔案永遠不會外洩", "一定比本機硬碟快"],
  "雲端儲存可隨時隨地經互聯網存取，但要依賴網絡，也要注意私隱和保安。",
  "A main benefit of keeping files in cloud storage is that:",
  ["they can be reached from any internet-connected device", "no internet connection is needed", "the files can never leak", "it is always faster than a local disk"],
  "Cloud storage is reachable anywhere over the internet, but it depends on the network and raises privacy and security points.", 0)
YN("w-b2-hdd-head", 'B', 1, ['儲存', '硬碟'], "傳統硬碟（HDD）是靠讀寫頭在轉動的磁碟上移動來存取數據嗎？",
   "HDD 有轉動的磁碟和讀寫頭等活動部件，所以較 SSD 慢，也較怕震動。",
   "Does a hard disk drive (HDD) read and write data with a head moving over spinning platters?",
   "An HDD has moving parts such as spinning platters and a read/write head, so it is slower than an SSD and more easily damaged by knocks.", True)
YN("w-b2-l1-l2", 'B', 2, ['記憶體', '快取'], "第一級快取（L1）通常比第二級快取（L2）容量**較大**而且速度**較慢**嗎？",
   "相反：L1 最接近 CPU 核心，容量最小但最快；L2、L3 依次較大、較慢。",
   "Is L1 cache usually **larger** and **slower** than L2 cache?",
   "The reverse: L1 is closest to the CPU core, smallest and fastest; L2 and L3 are larger and slower in turn.", False)
M("w-b2-load-ram", 'B', 1, ['記憶體'], "開啟一份儲存在 SSD 上的文件時，作業系統會先把它載入：",
  ["RAM", "ROM", "光碟", "BIOS"],
  "CPU 只能直接處理主記憶體中的數據，所以文件要先由輔助儲存載入 RAM。",
  "When you open a document stored on the SSD, the operating system first loads it into:",
  ["RAM", "ROM", "an optical disc", "the BIOS"],
  "The CPU works directly only on data in main memory, so the file is first loaded from secondary storage into RAM.", 0)
M("w-b2-nas", 'B', 2, ['儲存', '網絡儲存'], "學校想在校內網絡設置一部共用儲存裝置，讓老師存放和分享檔案。最合適的是：",
  ["網絡附加儲存（NAS）", "藍光光碟", "電腦的 ROM", "CPU 快取"],
  "NAS 連接區域網絡，提供集中、可共用的檔案儲存空間。",
  "A school wants a shared storage device on its LAN where teachers can keep and share files. The most suitable choice is:",
  ["network-attached storage (NAS)", "a Blu-ray disc", "the computer's ROM", "CPU cache"],
  "A NAS sits on the local network and provides central, shared file storage.", 0)
YN("w-b2-flash-wear", 'B', 2, ['儲存', '快閃記憶體'], "快閃記憶體的每個儲存單元只可以寫入有限次數嗎？",
   "快閃記憶體會因反覆寫入而損耗，所以 SSD 會平均分配寫入位置（wear levelling）以延長壽命。",
   "Can each cell of flash memory be written only a limited number of times?",
   "Flash wears out with repeated writes, so SSDs spread writes evenly (wear levelling) to last longer.", True)

# ---------------------------------------------------------------- B3 Input and output devices
M("w-b3-ocr", 'B', 1, ['輸入裝置', 'OCR'], "把一頁印刷文件掃描後轉換成**可編輯的文字**，需要用到：",
  ["光學字符識別（OCR）", "光學標記識別（OMR）", "磁墨字符識別（MICR）", "射頻識別（RFID）"],
  "OCR 辨認圖像中的字符，轉成可編輯文字。OMR 只讀取塗黑的位置，例如答題紙。",
  "To turn a scanned printed page into **editable text**, you need:",
  ["optical character recognition (OCR)", "optical mark recognition (OMR)", "magnetic ink character recognition (MICR)", "radio-frequency identification (RFID)"],
  "OCR recognises the characters in an image and turns them into editable text. OMR only reads shaded marks, as on answer sheets.", 0)
YN("w-b3-touchscreen", 'B', 1, ['輸入輸出裝置'], "觸控螢幕同時是輸入裝置和輸出裝置嗎？",
   "它顯示畫面（輸出），同時感應手指的觸碰（輸入）。",
   "Is a touchscreen both an input device and an output device?",
   "It displays images (output) and senses finger touches (input).", True)
M("w-b3-3d-printer", 'B', 1, ['輸出裝置'], "哪一種輸出裝置可以把材料一層一層地疊起，製作出立體實物？",
  ["3D 打印機", "雷射打印機", "繪圖機", "投影機"],
  "3D 打印機按數碼模型逐層堆疊材料（例如塑膠），製作立體物件。",
  "Which output device builds a solid object by adding material layer by layer?",
  ["3D printer", "Laser printer", "Plotter", "Projector"],
  "A 3D printer stacks material (such as plastic) layer by layer following a digital model.", 0)
M("w-b3-rfid", 'B', 1, ['輸入裝置', 'RFID'], "圖書館的自助借書機可以一次過讀取一疊書的資料，不用逐本對準掃描。它最可能使用：",
  ["RFID 閱讀器", "條碼閱讀器", "OMR 閱讀器", "數碼相機"],
  "RFID 標籤以無線電波讀取，不需要直接對準，也能同時讀取多個標籤。",
  "A library self-checkout machine can read a whole pile of books at once without lining each one up. It most likely uses:",
  ["an RFID reader", "a barcode reader", "an OMR reader", "a digital camera"],
  "RFID tags are read by radio waves, need no line of sight, and many can be read at the same time.", 0)
M("w-b3-laser", 'B', 1, ['輸出裝置', '打印機'], "要快速印製 2000 份黑白講義，而且每頁成本要低，最合適的是：",
  ["雷射打印機", "噴墨打印機", "3D 打印機", "熱感打印機"],
  "雷射打印機速度快，大量列印時每頁成本較噴墨打印機低。",
  "To print 2000 black-and-white handouts quickly at a low cost per page, the most suitable device is:",
  ["a laser printer", "an inkjet printer", "a 3D printer", "a thermal printer"],
  "A laser printer is fast and costs less per page than an inkjet for large print runs.", 0)
YN("w-b3-sensor", 'B', 1, ['輸入裝置', '感應器'], "智能冷氣機內量度室溫的溫度感應器屬於**輸出**裝置嗎？",
   "感應器把外界的量度數據送入系統處理，所以是輸入裝置，不是輸出裝置。",
   "Is the temperature sensor in a smart air conditioner an **output** device?",
   "A sensor feeds measurements from the outside world into the system, so it is an input device, not an output device.", False)
M("w-b3-accessibility", 'B', 1, ['輸出裝置', '無障礙'], "哪一種裝置最能幫助視障用戶閱讀螢幕上的文字？",
  ["點字顯示器", "繪圖板", "網絡攝影機", "條碼閱讀器"],
  "點字顯示器以凸起的點把螢幕文字轉為點字，配合讀屏軟件使用。",
  "Which device helps a blind user read on-screen text best?",
  ["A braille display", "A graphics tablet", "A webcam", "A barcode reader"],
  "A braille display raises pins to show screen text as braille, working with screen-reader software.", 0)

# ---------------------------------------------------------------- B4 System software
M("w-b4-not-system", 'B', 1, ['系統軟件', '應用軟件'], "以下哪一項**不是**系統軟件？",
  ["相片編輯程式", "作業系統", "裝置驅動程式", "磁碟檢查公用程式"],
  "相片編輯程式是讓用戶完成特定工作的應用軟件；其餘三項都用來管理或維護電腦系統。",
  "Which of these is **not** system software?",
  ["A photo editor", "An operating system", "A device driver", "A disk-checking utility"],
  "A photo editor is application software for a user's task; the other three manage or maintain the computer.", 0)
M("w-b4-cli", 'B', 2, ['作業系統', '用戶介面'], "與圖形用戶介面（GUI）相比，命令行介面（CLI）：",
  ["要用戶記住指令，但佔用較少系統資源", "一定較容易學習", "只可以用滑鼠操作", "不能執行任何程式"],
  "CLI 以文字輸入指令，對新手較難，但很省資源，而且方便寫成腳本自動執行。",
  "Compared with a graphical user interface (GUI), a command-line interface (CLI):",
  ["needs users to remember commands but uses fewer system resources", "is always easier to learn", "is used only with a mouse", "cannot run any programs"],
  "A CLI takes typed commands; it is harder for beginners but light on resources and easy to script.", 0)
M("w-b4-multitasking", 'B', 1, ['作業系統'], "一邊聽音樂，一邊用文書處理程式寫報告。這是作業系統的哪一項功能？",
  ["多工處理", "批次處理", "磁碟重組", "數據壓縮"],
  "多工處理讓多個程式看似同時執行，作業系統在它們之間分配處理器時間。",
  "You listen to music while writing a report in a word processor. Which operating system feature is this?",
  ["Multitasking", "Batch processing", "Disk defragmentation", "Data compression"],
  "Multitasking lets several programs appear to run at once, with the OS sharing processor time among them.", 0)
M("w-b4-time-sharing", 'B', 2, ['操作模式'], "一部伺服器讓多名用戶輪流使用處理器，每人每次獲分配很短的時間，令每位用戶都覺得自己獨佔電腦。這是：",
  ["分時處理", "批次處理", "離線處理", "單工處理"],
  "分時處理把處理器時間切成短時段，輪流分給各用戶。",
  "A server gives the processor to many users in turn, each for a very short slice of time, so each user feels they have the computer to themselves. This is:",
  ["time-sharing", "batch processing", "offline processing", "single-tasking"],
  "Time-sharing cuts processor time into short slices handed to each user in turn.", 0)
YN("w-b4-boot", 'B', 2, ['作業系統', '啟動'], "電腦開機時，儲存在韌體中的啟動程式會把作業系統載入 RAM 嗎？",
   "開機時 CPU 先執行 ROM／快閃韌體（BIOS／UEFI）中的程式，它檢查硬件後由儲存裝置載入作業系統。",
   "When a computer starts, does a start-up program stored in firmware load the operating system into RAM?",
   "At power-on the CPU runs firmware (BIOS/UEFI) in ROM or flash; it checks the hardware and then loads the OS from storage.", True)
M("w-b4-incremental", 'B', 2, ['公用程式', '備份'], "**遞增備份**（incremental backup）只會複製：",
  ["自上一次備份以來有改動的檔案", "硬碟上的所有檔案", "作業系統檔案", "已刪除的檔案"],
  "遞增備份只處理新增或改動過的檔案，所以較快，佔用空間也較少。",
  "An **incremental backup** copies only:",
  ["files changed since the last backup", "every file on the disk", "operating system files", "deleted files"],
  "An incremental backup handles only new or changed files, so it is quicker and uses less space.", 0)
M("w-b4-mobile-os", 'B', 1, ['作業系統'], "以下哪一個是流動裝置的作業系統？",
  ["Android", "Microsoft Excel", "Google Chrome", "Adobe Photoshop"],
  "Android 是流動作業系統；其餘三個是應用程式。",
  "Which of these is a mobile operating system?",
  ["Android", "Microsoft Excel", "Google Chrome", "Adobe Photoshop"],
  "Android is a mobile operating system; the other three are applications.", 0)
M("w-b4-file-mgmt", 'B', 1, ['作業系統'], "記錄每個檔案存放在磁碟哪個位置，並管理資料夾，是作業系統的哪一項功能？",
  ["檔案管理", "記憶體管理", "用戶介面", "網絡管理"],
  "檔案管理負責建立、命名、存放、搜尋和刪除檔案及資料夾。",
  "Keeping track of where each file is stored on the disk and managing folders is which operating system function?",
  ["File management", "Memory management", "User interface", "Network management"],
  "File management creates, names, stores, finds and deletes files and folders.", 0)

# ================================================================ C  Internet and its applications
# ---------------------------------------------------------------- C1 Networking and internet basics (I)
M("w-c1-p2p", 'C', 1, ['網絡', '點對點'], "在**點對點**（peer-to-peer）網絡中：",
  ["每部電腦都可以同時是客戶端和伺服器", "必須有一部專用伺服器", "只可以有兩部電腦", "不能分享檔案"],
  "點對點網絡沒有中央伺服器，各電腦地位相同，可以互相分享資源。",
  "In a **peer-to-peer** network:",
  ["every computer can act as both client and server", "there must be a dedicated server", "only two computers are allowed", "files cannot be shared"],
  "A peer-to-peer network has no central server; computers are equal and share resources with one another.", 0)
M("w-c1-client-server", 'C', 1, ['網絡', '客戶端伺服器'], "學校採用客戶端／伺服器網絡的一項好處是：",
  ["可集中管理用戶帳戶、保安和備份", "完全不需要網絡設備", "伺服器故障不會有任何影響", "每部電腦都要自行備份"],
  "伺服器集中處理帳戶、權限和備份，方便管理；但伺服器故障會影響所有用戶。",
  "A benefit of a client-server network for a school is that:",
  ["user accounts, security and backups can be managed centrally", "no network equipment is needed", "a server failure has no effect", "every computer has to back itself up"],
  "The server handles accounts, permissions and backups in one place; but if it fails, every user is affected.", 0)
M("w-c1-modem", 'C', 1, ['網絡裝置'], "哪一種裝置把電腦的數碼訊號轉換成可在電話線或同軸電纜上傳送的訊號，反之亦然？",
  ["數據機（modem）", "集線器", "網絡介面卡", "交換器"],
  "Modem = modulator–demodulator：調制及解調訊號，讓數據在傳輸線路上傳送。",
  "Which device converts a computer's digital signals into signals that can travel over a phone line or cable, and back again?",
  ["Modem", "Hub", "Network interface card", "Switch"],
  "Modem = modulator-demodulator: it modulates and demodulates signals so data can travel over the line.", 0)
YN("w-c1-hub", 'C', 1, ['網絡裝置'], "集線器（hub）會把收到的數據傳送到**所有**連接埠嗎？",
   "集線器不會分辨目的地，只會廣播到所有埠；交換器則按 MAC 地址只送往目標埠。",
   "Does a hub send the data it receives out of **all** its ports?",
   "A hub does not look at the destination and broadcasts to every port; a switch sends only to the target port using MAC addresses.", True)
M("w-c1-access-point", 'C', 1, ['網絡裝置', '無線網絡'], "讓手提電腦和手機以無線方式接入學校有線區域網絡的裝置是：",
  ["無線接入點（WAP）", "數據機", "投影機", "集線器"],
  "無線接入點連接有線網絡，並發出 Wi-Fi 訊號讓無線裝置接入。",
  "Which device lets laptops and phones join the school's wired LAN without cables?",
  ["Wireless access point (WAP)", "Modem", "Projector", "Hub"],
  "A wireless access point connects to the wired network and sends out Wi-Fi for wireless devices to join.", 0)
M("w-c1-resource-share", 'C', 1, ['網絡服務'], "電腦室 40 部電腦經網絡共用 1 部打印機，這體現了網絡的哪一項好處？",
  ["資源共享", "數據加密", "多媒體製作", "離線處理"],
  "網絡讓多部電腦共用打印機、檔案和互聯網連線等資源，節省成本。",
  "Forty computers in a computer room share one printer over the network. Which network benefit is this?",
  ["Resource sharing", "Data encryption", "Multimedia production", "Offline processing"],
  "A network lets many computers share printers, files and an internet connection, saving money.", 0)
YN("w-c1-intranet", 'C', 1, ['網絡', '內聯網'], "內聯網（intranet）是只供機構內部成員使用的私人網絡嗎？",
   "內聯網使用互聯網技術（例如網頁），但只限機構內部存取。",
   "Is an intranet a private network that only members of an organisation can use?",
   "An intranet uses internet technologies such as web pages, but access is limited to the organisation.", True)

# ---------------------------------------------------------------- C2 Networking and internet basics (II)
M("w-c2-bluetooth", 'C', 1, ['無線通訊'], "無線耳機與手機配對，通常使用：",
  ["藍牙", "光纖", "以太網線", "紅外線遙控"],
  "藍牙是短距離、低功耗的無線技術，常用於耳機、鍵盤和滑鼠。",
  "Wireless earbuds normally pair with a phone using:",
  ["Bluetooth", "optical fibre", "an Ethernet cable", "an infrared remote"],
  "Bluetooth is short-range and low-power wireless, common for earbuds, keyboards and mice.", 0)
M("w-c2-80211", 'C', 2, ['無線通訊', '行業標準'], "Wi-Fi 屬於哪一系列的 IEEE 標準？",
  ["802.11", "802.3", "802.15", "1394"],
  "Wi-Fi 是 IEEE 802.11 系列（如 802.11ax 即 Wi-Fi 6）；802.3 是有線以太網。",
  "Wi-Fi belongs to which family of IEEE standards?",
  ["802.11", "802.3", "802.15", "1394"],
  "Wi-Fi is the IEEE 802.11 family (802.11ax is Wi-Fi 6); 802.3 is wired Ethernet.", 0)
M("w-c2-nfc", 'C', 1, ['無線通訊', 'NFC'], "把手機貼近收銀機數厘米便可付款，這使用了：",
  ["近場通訊（NFC）", "衞星通訊", "Wi-Fi 6", "光纖"],
  "NFC 只在數厘米內運作，適合流動支付和拍卡。",
  "Paying by holding your phone a few centimetres from the till uses:",
  ["near-field communication (NFC)", "satellite links", "Wi-Fi 6", "optical fibre"],
  "NFC works only over a few centimetres, which suits mobile payment and card tapping.", 0)
YN("w-c2-interference", 'C', 1, ['無線通訊'], "厚牆和微波爐等可能會減弱 Wi-Fi 訊號，令連線質素下降嗎？",
   "無線訊號會被障礙物阻擋，也會受其他使用相同頻段的裝置干擾。",
   "Can thick walls and microwave ovens weaken Wi-Fi signals and lower connection quality?",
   "Wireless signals are blocked by obstacles and disturbed by other devices using the same frequency band.", True)
M("w-c2-5g", 'C', 1, ['流動網絡'], "與 4G 相比，5G 流動網絡的主要優點是：",
  ["速度更高、延遲更低", "不需要基站", "覆蓋範圍一定較大", "只可傳送文字"],
  "5G 提供更高頻寬和更低延遲，有利於高清串流、物聯網和自動駕駛等應用。",
  "Compared with 4G, the main advantage of 5G mobile networks is:",
  ["higher speed and lower latency", "no need for base stations", "always a larger coverage area", "sending text only"],
  "5G gives more bandwidth and lower latency, helping HD streaming, IoT and self-driving uses.", 0)
YN("w-c2-5ghz", 'C', 2, ['無線通訊'], "與 2.4 GHz 頻段相比，5 GHz Wi-Fi 的訊號通常較能穿過牆壁、覆蓋範圍較遠嗎？",
   "相反：5 GHz 速度通常較快，但較易被牆壁阻擋，覆蓋範圍較短；2.4 GHz 覆蓋較遠。",
   "Compared with the 2.4 GHz band, does 5 GHz Wi-Fi usually get through walls better and reach further?",
   "The reverse: 5 GHz is usually faster but more easily blocked by walls, so its range is shorter; 2.4 GHz reaches further.", False)
M("w-c2-hotspot", 'C', 1, ['互聯網連線'], "在戶外沒有 Wi-Fi，想讓手提電腦經手機的流動數據上網，可以：",
  ["開啟手機的個人熱點（網絡共享）", "用 USB 手指連接", "安裝防毒軟件", "調高螢幕亮度"],
  "個人熱點把手機變成無線接入點，分享其流動數據連線。",
  "Outdoors with no Wi-Fi, how can a laptop get online through a phone's mobile data?",
  ["Turn on the phone's personal hotspot (tethering)", "Plug in a USB flash drive", "Install antivirus software", "Turn up the screen brightness"],
  "A personal hotspot turns the phone into a wireless access point sharing its mobile data connection.", 0)

# ---------------------------------------------------------------- C3 Communication software and protocols (TCP/IP)
M("w-c3-tcp", 'C', 1, ['TCP/IP', '通訊協定'], "TCP 的主要作用是：",
  ["確保數據包完整並按次序到達，遺失的會重新傳送", "把網域名稱轉換為 IP 地址", "為裝置自動分配 IP 地址", "加密電郵內容"],
  "TCP 為數據包編號、確認收妥，並重傳遺失的數據包，提供可靠的傳送。",
  "The main job of TCP is to:",
  ["make sure packets arrive complete and in order, resending lost ones", "turn domain names into IP addresses", "give devices IP addresses automatically", "encrypt email content"],
  "TCP numbers packets, acknowledges them and resends lost ones, giving reliable delivery.", 0)
M("w-c3-ip", 'C', 1, ['TCP/IP', '通訊協定'], "在 TCP/IP 中，IP 協定主要負責：",
  ["為數據包加上地址，並選擇路徑送往目的地", "檢查用戶密碼", "顯示網頁", "壓縮影片"],
  "IP 負責定址和路由，把數據包由來源送到目的地；可靠性則由 TCP 處理。",
  "In TCP/IP, the IP protocol is mainly responsible for:",
  ["addressing packets and routing them to their destination", "checking user passwords", "displaying web pages", "compressing video"],
  "IP handles addressing and routing from source to destination; TCP takes care of reliability.", 0)
YN("w-c3-udp", 'C', 2, ['TCP/IP', 'UDP'], "視像通話常使用 UDP，是因為它不會等待重傳遺失的數據包，延遲較低嗎？",
   "即時通話寧願略掉少量數據，也不想因等待重傳而停頓，所以 UDP 較合適。",
   "Do video calls often use UDP because it does not wait to resend lost packets, keeping delay low?",
   "A live call would rather skip a little data than freeze while waiting for a resend, so UDP suits it.", True)
F("w-c3-network-16", 'C', 2, ['IP 地址', '子網掩碼'], "IP 地址是 `10.20.130.5`，子網掩碼是 `255.255.0.0`。網絡地址是甚麼？",
  "掩碼為 255 的部分保留，為 0 的部分變成 0：`10.20.0.0`。",
  "An IP address is `10.20.130.5` with subnet mask `255.255.0.0`. What is the network address?",
  "Keep the parts where the mask is 255 and set the parts where it is 0 to 0: `10.20.0.0`.", ['10.20.0.0'])
F("w-c3-broadcast", 'C', 2, ['IP 地址', '子網掩碼'], "網絡 `192.168.8.0`，子網掩碼 `255.255.255.0`。這個網絡的廣播地址是甚麼？",
  "主機部分（最後 8 位）全部設為 1，即 255：`192.168.8.255`。",
  "A network is `192.168.8.0` with subnet mask `255.255.255.0`. What is its broadcast address?",
  "Set every host bit (the last 8 bits) to 1, which is 255: `192.168.8.255`.", ['192.168.8.255'])
YN("w-c3-same-subnet", 'C', 2, ['IP 地址', '子網掩碼'], "子網掩碼是 `255.255.255.0`。`192.168.3.10` 和 `192.168.4.10` 在同一個子網內嗎？",
   "掩碼要求前三組數字相同；第三組一個是 3、一個是 4，所以屬於不同子網，要經路由器才能互通。",
   "With subnet mask `255.255.255.0`, are `192.168.3.10` and `192.168.4.10` on the same subnet?",
   "The mask needs the first three numbers to match; the third is 3 in one and 4 in the other, so they are on different subnets and need a router.", False)
M("w-c3-first-step", 'C', 2, ['網頁瀏覽', 'DNS'], "在瀏覽器輸入一個從未瀏覽過的網址後，首先發生的是：",
  ["查詢 DNS，取得伺服器的 IP 地址", "伺服器傳回 HTML 檔案", "瀏覽器顯示網頁", "瀏覽器關閉連線"],
  "瀏覽器要先知道伺服器的 IP 地址，才可建立連線、發出 HTTP 請求，最後顯示網頁。",
  "After you type the address of a site you have never visited into a browser, what happens first?",
  ["A DNS lookup gets the server's IP address", "The server sends back the HTML file", "The browser displays the page", "The browser closes the connection"],
  "The browser must first know the server's IP address before it can connect, send the HTTP request and finally show the page.", 0)
M("w-c3-gateway", 'C', 2, ['網絡設定'], "電腦網絡設定中的「預設閘道」（default gateway）是：",
  ["把數據包送往其他網絡時使用的路由器地址", "DNS 伺服器的網域名稱", "電腦自己的 MAC 地址", "Wi-Fi 密碼"],
  "目的地不在同一子網時，數據包會先送到預設閘道（通常是路由器），再轉發出去。",
  "In a computer's network settings, the 'default gateway' is:",
  ["the router address used to send packets to other networks", "the domain name of the DNS server", "the computer's own MAC address", "the Wi-Fi password"],
  "When the destination is not on the same subnet, packets go to the default gateway (usually a router), which forwards them on.", 0)
F("w-c3-http-port", 'C', 1, ['通訊協定', '埠號'], "HTTP 預設使用哪一個埠號？",
  "HTTP 預設是 80；加密的 HTTPS 預設是 443。",
  "Which port does HTTP use by default?",
  "HTTP uses port 80 by default; encrypted HTTPS uses 443.", ['80'])

# ---------------------------------------------------------------- C4 Internet services and applications
M("w-c4-streaming", 'C', 1, ['互聯網服務', '串流'], "以串流方式觀看影片，相比先完整下載的主要好處是：",
  ["不用等整個檔案下載完便可開始播放", "完全不需要網絡", "影片一定是最高畫質", "影片會永久儲存在裝置上"],
  "串流一邊接收一邊播放，所以可以很快開始觀看，但需要穩定網絡。",
  "The main advantage of streaming a video rather than downloading it first is that:",
  ["playback starts before the whole file has arrived", "no network is needed at all", "it is always the highest quality", "the video is kept on the device for ever"],
  "Streaming plays while it receives, so viewing starts quickly, but it needs a steady connection.", 0)
M("w-c4-ftp", 'C', 1, ['互聯網服務', '通訊協定'], "把整個網站的檔案上載到網頁伺服器，常用哪一種協定？",
  ["FTP（或加密的 SFTP）", "SMTP", "POP3", "DHCP"],
  "FTP 專門用來在電腦和伺服器之間傳送檔案；SFTP 是加密版本。",
  "Which protocol is commonly used to upload a whole website's files to a web server?",
  ["FTP (or encrypted SFTP)", "SMTP", "POP3", "DHCP"],
  "FTP is made for moving files between a computer and a server; SFTP is the encrypted version.", 0)
M("w-c4-imap", 'C', 2, ['互聯網服務', '電郵'], "陳老師在手機和電腦都會看電郵，並希望兩邊的「已讀／未讀」狀態保持一致。應使用哪一種協定收取電郵？",
  ["IMAP", "POP3（下載後刪除伺服器副本）", "FTP", "SMTP"],
  "IMAP 讓郵件留在伺服器並同步狀態，適合多部裝置；POP3 通常把郵件下載到單一裝置。",
  "Ms Chan reads email on both her phone and her computer and wants read/unread status to match on both. Which protocol should she use to receive mail?",
  ["IMAP", "POP3 (deleting the server copy after download)", "FTP", "SMTP"],
  "IMAP keeps mail on the server and syncs its status across devices; POP3 usually downloads mail to one device.", 0)
M("w-c4-web2", 'C', 1, ['互聯網發展'], "Web 2.0 的主要特點是：",
  ["用戶可以自行製作和分享內容，例如網誌、維基和社交媒體", "網頁只可以閱讀，不可以互動", "只可以傳送文字", "不需要瀏覽器"],
  "Web 2.0 強調用戶參與、互動和分享，不再只是單向閱讀。",
  "The main feature of Web 2.0 is that:",
  ["users create and share content, such as blogs, wikis and social media", "pages can only be read, not interacted with", "only text can be sent", "no browser is needed"],
  "Web 2.0 is about users taking part, interacting and sharing instead of just reading.", 0)
YN("w-c4-saas", 'C', 2, ['雲端服務'], "在瀏覽器中使用網上文書處理服務（不用安裝軟件），屬於「軟件即服務」（SaaS）嗎？",
   "SaaS 由供應商在雲端運行軟件，用戶經瀏覽器使用，不需在本機安裝。",
   "Is using an online word processor in a browser (with nothing installed) an example of Software as a Service (SaaS)?",
   "With SaaS the provider runs the software in the cloud and users reach it through a browser, with nothing installed locally.", True)
M("w-c4-voip", 'C', 1, ['互聯網服務'], "經互聯網進行語音通話（例如即時通訊程式的通話功能）所用的技術稱為：",
  ["VoIP", "FTP", "OCR", "RSS"],
  "VoIP（Voice over IP）把聲音轉成數據包經互聯網傳送。",
  "The technology for voice calls over the internet (such as calls in messaging apps) is called:",
  ["VoIP", "FTP", "OCR", "RSS"],
  "VoIP (Voice over IP) turns voice into packets sent over the internet.", 0)
M("w-c4-rss", 'C', 2, ['互聯網服務'], "訂閱網站的 RSS feed，可以：",
  ["自動收到網站的最新內容更新", "加快網站的載入速度", "封鎖網站的廣告", "把網站翻譯成其他語言"],
  "RSS 以標準格式列出網站的新內容，閱讀器會定期檢查並顯示更新。",
  "Subscribing to a website's RSS feed lets you:",
  ["get the site's new content automatically", "load the site faster", "block the site's adverts", "translate the site into other languages"],
  "RSS lists a site's new content in a standard format, which a reader checks regularly to show updates.", 0)

# ---------------------------------------------------------------- C5 Elementary web authoring
M("w-c5-link", 'C', 1, ['HTML', '超連結'], "哪一個 HTML 標籤用來建立超連結？",
  ["`<a href=\"...\">`", "`<img src=\"...\">`", "`<link>`", "`<p>`"],
  "`<a>` 配合 `href` 屬性建立超連結。`<link>` 用於連結 CSS 等外部資源，不會顯示可點擊的連結。",
  "Which HTML tag makes a hyperlink?",
  ["`<a href=\"...\">`", "`<img src=\"...\">`", "`<link>`", "`<p>`"],
  "`<a>` with an `href` attribute makes a hyperlink. `<link>` attaches resources such as CSS and shows no clickable link.", 0)
M("w-c5-alt", 'C', 1, ['HTML', '圖像'], "`<img>` 標籤中 `alt` 屬性的作用是：",
  ["提供替代文字，在圖像無法顯示時出現，亦供讀屏軟件讀出", "設定圖像的闊度", "令圖像變成超連結", "壓縮圖像"],
  "alt 文字讓視障用戶和搜尋器知道圖像內容，圖像載入失敗時也會顯示。",
  "The `alt` attribute of an `<img>` tag:",
  ["gives alternative text shown if the image cannot load and read out by screen readers", "sets the image width", "turns the image into a link", "compresses the image"],
  "Alt text tells blind users and search engines what the image shows, and appears if the image fails to load.", 0)
F("w-c5-h1", 'C', 1, ['HTML'], "HTML 中哪一個標籤代表**最高級別**（通常字體最大）的標題？只寫標籤名稱，例如 `p`。",
  "標題由 `h1`（最高級）至 `h6`（最低級）。",
  "Which HTML tag is the **top-level** heading (usually the largest)? Give just the tag name, for example `p`.",
  "Headings go from `h1` (top level) to `h6` (lowest).", ['h1', '<h1>'])
YN("w-c5-relative", 'C', 1, ['HTML', '超連結'], "`<a href=\"about.html\">` 是絕對連結嗎？",
   "它沒有寫出協定和網域，只按目前網頁所在位置尋找 about.html，所以是相對連結，不是絕對連結。",
   "Is `<a href=\"about.html\">` an absolute link?",
   "It has no protocol or domain and finds about.html relative to the current page, so it is a relative link, not an absolute one.", False)
M("w-c5-ol", 'C', 1, ['HTML', '清單'], "要在網頁顯示 1、2、3… 編號的清單，應使用：",
  ["`<ol>` 配合 `<li>`", "`<ul>` 配合 `<li>`", "`<table>`", "`<br>`"],
  "`<ol>` 是有序（編號）清單；`<ul>` 是無序（圓點）清單；每一項都用 `<li>`。",
  "To show a numbered list (1, 2, 3 …) on a web page, use:",
  ["`<ol>` with `<li>`", "`<ul>` with `<li>`", "`<table>`", "`<br>`"],
  "`<ol>` is an ordered (numbered) list and `<ul>` an unordered (bulleted) one; each item uses `<li>`.", 0)
M("w-c5-tr", 'C', 1, ['HTML', '表格'], "在 HTML 表格中，`<tr>` 代表：",
  ["表格的一列（row）", "一個儲存格", "表格標題", "整個表格"],
  "`<tr>` 是一列，列內的每個儲存格用 `<td>`（或標題儲存格 `<th>`）。",
  "In an HTML table, `<tr>` stands for:",
  ["a table row", "a single cell", "the table caption", "the whole table"],
  "`<tr>` is a row; each cell in it uses `<td>` (or `<th>` for a heading cell).", 0)
M("w-c5-external-css", 'C', 1, ['CSS', '網頁設計'], "網站所有頁面共用一個外部 CSS 檔案，主要好處是：",
  ["只需修改一個檔案，便可改變全部頁面的外觀", "網頁不再需要 HTML", "網頁內容會自動翻譯", "伺服器不需要儲存空間"],
  "外部樣式表把外觀與內容分開，修改一次便可套用到所有連結它的頁面，風格也一致。",
  "The main benefit of every page of a site sharing one external CSS file is that:",
  ["editing one file changes the look of every page", "the pages no longer need HTML", "page content is translated automatically", "the server needs no storage"],
  "An external stylesheet separates look from content; one edit applies to every linked page and keeps the style consistent.", 0)
YN("w-c5-dns-publish", 'C', 2, ['網站發布'], "網站上載到網頁伺服器後，要讓訪客以網域名稱瀏覽，該網域名稱必須經 DNS 指向伺服器的 IP 地址嗎？",
   "訪客輸入網域名稱時，瀏覽器靠 DNS 查出 IP 地址；若 DNS 紀錄未設定，便找不到伺服器。",
   "After a site is uploaded to a web server, must its domain name point to the server's IP address through DNS for visitors to reach it by name?",
   "When visitors type the name, the browser uses DNS to find the IP address; without the DNS record the server cannot be found.", True)

# ---------------------------------------------------------------- C6 Threats and security on the internet (I)
M("w-c6-worm", 'C', 1, ['網絡保安', '惡意軟件'], "哪一種惡意軟件可以**自行**經網絡複製和散播，不需要依附其他檔案？",
  ["蠕蟲（worm）", "木馬程式", "廣告軟件", "鍵盤記錄程式"],
  "蠕蟲利用網絡漏洞自行傳播；病毒則需要依附在其他程式或檔案上。",
  "Which kind of malware copies and spreads **by itself** across networks without attaching to other files?",
  ["Worm", "Trojan horse", "Adware", "Keylogger"],
  "A worm spreads itself through network weaknesses; a virus needs to attach to another program or file.", 0)
M("w-c6-trojan", 'C', 1, ['網絡保安', '惡意軟件'], "一個看似正常的免費遊戲，安裝後暗中開了後門讓黑客遙距控制電腦。這是：",
  ["木馬程式（Trojan horse）", "蠕蟲", "垃圾郵件", "防火牆"],
  "木馬偽裝成有用的軟件，誘使用戶安裝，再暗中進行惡意活動。",
  "A free game that looks harmless secretly opens a back door so a hacker can control the computer. This is:",
  ["a Trojan horse", "a worm", "spam", "a firewall"],
  "A Trojan pretends to be useful software so users install it, then does harm in secret.", 0)
M("w-c6-ddos", 'C', 1, ['網絡保安', '攻擊'], "大量受感染的電腦同時向一個網站發出請求，令真正的用戶無法使用該網站。這是：",
  ["分散式阻斷服務攻擊（DDoS）", "網絡釣魚", "中間人攻擊", "社交工程"],
  "DDoS 利用大量電腦（殭屍網絡）癱瘓伺服器或網絡。",
  "Huge numbers of infected computers send requests to a website at the same time, so real users cannot use it. This is:",
  ["a distributed denial-of-service (DDoS) attack", "phishing", "a man-in-the-middle attack", "social engineering"],
  "A DDoS uses many computers (a botnet) to overwhelm a server or network.", 0)
M("w-c6-keylogger", 'C', 1, ['網絡保安', '惡意軟件'], "暗中記錄用戶每一下按鍵（包括密碼）並傳給攻擊者的程式是：",
  ["鍵盤記錄程式（keylogger）", "磁碟重組程式", "瀏覽器", "裝置驅動程式"],
  "鍵盤記錄程式屬於間諜軟件，可竊取密碼和其他輸入的資料。",
  "A program that secretly records every key a user presses (passwords included) and sends it to an attacker is a:",
  ["keylogger", "disk defragmenter", "web browser", "device driver"],
  "A keylogger is a kind of spyware that steals passwords and other typed data.", 0)
YN("w-c6-patch", 'C', 1, ['網絡保安'], "盡快安裝作業系統和軟件的保安更新，可以修補攻擊者可利用的漏洞嗎？",
   "保安更新修補已知漏洞；延遲更新會令電腦較易受攻擊。",
   "Does installing security updates for the operating system and software promptly close holes that attackers could use?",
   "Security updates fix known weaknesses; delaying them leaves the computer easier to attack.", True)
M("w-c6-offline-backup", 'C', 1, ['網絡保安', '備份'], "防止因勒索軟件而永久失去檔案，最有效的措施是：",
  ["定期把檔案備份到與電腦分開存放的地方", "把螢幕保護程式設為一分鐘", "使用較大的硬碟", "關閉電腦的喇叭"],
  "即使檔案被加密，仍可由分開存放（離線）的備份還原，不必向勒索者付款。",
  "The most effective way to avoid losing files for good to ransomware is to:",
  ["back files up regularly to storage kept apart from the computer", "set the screensaver to one minute", "use a bigger hard disk", "turn off the computer's speakers"],
  "Even if files are encrypted, they can be restored from a separate (offline) backup without paying the criminals.", 0)
M("w-c6-public-wifi", 'C', 2, ['網絡保安', '無線網絡'], "在沒有密碼的公共 Wi-Fi 上登入未經加密（HTTP）的網站，最主要的風險是：",
  ["同一網絡上的人可能截取傳送中的數據", "手機電池會損壞", "網頁會變成黑白", "螢幕解像度下降"],
  "開放網絡上的未加密數據可被竊聽，甚至被中間人攻擊竄改；應使用 HTTPS 或 VPN。",
  "On a password-free public Wi-Fi, the biggest risk of logging in to an unencrypted (HTTP) website is that:",
  ["others on the network may intercept the data in transit", "the phone battery gets damaged", "pages turn black and white", "the screen resolution drops"],
  "Unencrypted data on an open network can be eavesdropped on or altered by a man-in-the-middle; use HTTPS or a VPN.", 0)
YN("w-c6-signature-av", 'C', 2, ['網絡保安', '防毒軟件'], "只靠病毒特徵碼（signature）偵測的防毒軟件，可能偵測不到特徵碼尚未加入數據庫的全新惡意軟件嗎？",
   "特徵碼偵測只認得已知的惡意軟件，所以要經常更新，並配合行為分析等方法。",
   "Can antivirus software that relies only on virus signatures miss brand-new malware whose signature is not in its database yet?",
   "Signature detection recognises only known malware, so it needs frequent updates and other methods such as behaviour analysis.", True)

# ---------------------------------------------------------------- C7 Threats and security on the internet (II): privacy
M("w-c7-dpp4", 'C', 2, ['私隱', '保障資料原則'], "老師把印有學生地址和電話的名單留在無人看管、沒有上鎖的課室。這最可能違反哪一項保障資料原則？",
  ["第 4 原則：資料保安", "第 1 原則：收集資料的目的及方式", "第 5 原則：透明度", "第 6 原則：查閱及改正"],
  "第 4 原則要求採取切實可行的步驟，保障個人資料不會被未經授權查閱或洩漏。",
  "A teacher leaves a list of students' addresses and phone numbers in an empty, unlocked classroom. Which data protection principle is most likely broken?",
  ["DPP4: data security", "DPP1: purpose and manner of collection", "DPP5: openness", "DPP6: access and correction"],
  "DPP4 requires practical steps to protect personal data from unauthorised access or leaks.", 0)
M("w-c7-dpp2", 'C', 3, ['私隱', '保障資料原則'], "一間公司在活動完結多年後，仍無故保留所有參加者的身份證號碼。這最可能違反哪一項保障資料原則？",
  ["第 2 原則：資料準確及保留期間", "第 3 原則：使用資料", "第 5 原則：透明度", "第 6 原則：查閱及改正"],
  "第 2 原則要求個人資料準確，而且保留時間不得超過達到目的所需的時間。",
  "Years after an event ended, a company still keeps every participant's ID card number for no reason. Which data protection principle is most likely broken?",
  ["DPP2: accuracy and retention", "DPP3: use of data", "DPP5: openness", "DPP6: access and correction"],
  "DPP2 requires personal data to be accurate and kept no longer than needed for its purpose.", 0)
YN("w-c7-friends-only", 'C', 1, ['私隱'], "把社交媒體帖文設為「只限朋友」可見，有助保護個人私隱嗎？",
   "限制觀看對象可減少陌生人取得你的個人資料，但朋友仍可轉發，所以發布前仍要小心。",
   "Does setting social media posts to 'friends only' help protect your privacy?",
   "Limiting the audience keeps strangers from your personal details, though friends can still pass posts on, so think before posting.", True)
M("w-c7-incognito", 'C', 2, ['私隱', '瀏覽器'], "使用瀏覽器的私密（無痕）瀏覽模式時：",
  ["瀏覽器不在本機保留瀏覽紀錄，但網站和網絡供應商仍可看到你的活動", "沒有任何人可以知道你瀏覽了甚麼網站", "所有網站會自動加密", "可防止所有惡意軟件"],
  "私密模式只是不在本機保存紀錄和 cookie；網站、學校網絡或互聯網服務供應商仍可記錄連線。",
  "When you use a browser's private (incognito) mode:",
  ["the browser keeps no local history, but websites and the network provider can still see your activity", "nobody can know which sites you visit", "every website is encrypted automatically", "all malware is blocked"],
  "Private mode only skips saving history and cookies on the device; sites, the school network or the ISP can still log the connection.", 0)
YN("w-c7-doxxing", 'C', 2, ['私隱', '法律'], "在香港，未經同意披露他人的個人資料，意圖令對方或其家人受到傷害（「起底」），是刑事罪行嗎？",
   "2021 年修訂的《個人資料（私隱）條例》把起底行為訂為罪行。",
   "In Hong Kong, is disclosing someone's personal data without consent, intending to harm them or their family ('doxxing'), a criminal offence?",
   "The Personal Data (Privacy) Ordinance, amended in 2021, made doxxing an offence.", True)
M("w-c7-app-permission", 'C', 1, ['私隱', '流動應用程式'], "一個計算機應用程式要求存取你的位置和通訊錄。最恰當的做法是：",
  ["拒絕不必要的權限，或改用其他應用程式", "全部允許，否則不能使用", "把手機重新開機", "把通訊錄刪除"],
  "應用程式只應取得功能所需的權限；與功能無關的權限可能被用來收集個人資料。",
  "A calculator app asks for access to your location and contacts. The best response is to:",
  ["refuse the unneeded permissions or use another app", "allow everything or it will not work", "restart the phone", "delete your contacts"],
  "An app should only get the permissions its job needs; unrelated ones may be used to harvest personal data.", 0)
YN("w-c7-guess-login", 'C', 1, ['網絡保安', '道德'], "猜中同學的密碼後，未經許可登入對方帳戶「看看」，是可以接受的嗎？",
   "這屬未經授權存取，侵犯他人私隱，亦可能觸犯法例。",
   "After guessing a classmate's password, is it acceptable to log in to their account without permission 'just to look'?",
   "It is unauthorised access, invades their privacy and may break the law.", False)

# ---------------------------------------------------------------- C8 Threats and security on the internet (III): encryption and authentication
F("w-c8-caesar", 'C', 1, ['加密'], "使用凱撒密碼，每個字母向後移 3 位（A→D，B→E…）。把 `ICT` 加密後得到甚麼？",
  "I→L，C→F，T→W，所以是 LFW。",
  "Using a Caesar cipher that shifts each letter 3 places forward (A→D, B→E …), what does `ICT` become?",
  "I→L, C→F, T→W, giving LFW.", ['LFW', 'lfw'])
M("w-c8-authorisation", 'C', 2, ['認證', '授權'], "老師登入學校系統後，系統檢查她可以開啟哪些資料夾。這一步稱為：",
  ["授權（authorisation）", "認證（authentication）", "加密", "備份"],
  "認證是確認「你是誰」（例如密碼）；授權是決定「你可以做甚麼」。",
  "After a teacher logs in to the school system, it checks which folders she may open. This step is called:",
  ["authorisation", "authentication", "encryption", "backup"],
  "Authentication confirms who you are (e.g. by password); authorisation decides what you may do.", 0)
M("w-c8-biometric", 'C', 1, ['認證', '生物認證'], "以下哪一項屬於生物認證？",
  ["指紋辨識", "四位數 PIN", "保安問題", "智能咭"],
  "生物認證使用身體特徵（指紋、面容、虹膜）。PIN 和保安問題是「你知道的」，智能咭是「你擁有的」。",
  "Which of these is biometric authentication?",
  ["Fingerprint recognition", "A four-digit PIN", "A security question", "A smart card"],
  "Biometrics use body features (fingerprint, face, iris). A PIN and security questions are things you know; a smart card is something you have.", 0)
M("w-c8-certificate", 'C', 2, ['加密', '數碼證書'], "由核證機關（CA）簽發的網站數碼證書，主要證明：",
  ["證書中的公鑰確實屬於該網站的擁有者", "網站從不會發生故障", "網站的內容全部正確", "網站速度很快"],
  "瀏覽器檢查證書，確認正與真正的網站通訊，並用證書中的公鑰建立加密連線。",
  "A website's digital certificate issued by a certificate authority (CA) mainly proves that:",
  ["the public key in it really belongs to the site's owner", "the site never goes down", "everything on the site is true", "the site is fast"],
  "The browser checks the certificate to confirm it is talking to the real site, and uses its public key to set up the encrypted connection.", 0)
YN("w-c8-plaintext-pw", 'C', 1, ['網絡保安', '密碼'], "網站應該以明文（未經處理的原文）方式把用戶密碼儲存在數據庫嗎？",
   "若數據庫外洩，明文密碼會被直接盜用；應以加鹽雜湊等方式儲存。",
   "Should a website store users' passwords in its database as plain text?",
   "If the database leaks, plain-text passwords can be used at once; they should be stored salted and hashed.", False)
M("w-c8-sign-key", 'C', 2, ['加密', '數碼簽署'], "Amy 要為文件加上數碼簽署，她應使用：",
  ["自己的私鑰", "自己的公鑰", "收件人的公鑰", "收件人的私鑰"],
  "以自己的私鑰簽署，任何人都可用 Amy 的公鑰驗證，證明文件出自她且未被改動。",
  "Amy wants to add a digital signature to a document. She should use:",
  ["her own private key", "her own public key", "the recipient's public key", "the recipient's private key"],
  "She signs with her private key; anyone can check it with her public key, proving it came from her and was not changed.", 0)
M("w-c8-have-factor", 'C', 1, ['認證', '雙重認證'], "以下哪一項屬於「你擁有的東西」（something you have）這類認證因素？",
  ["會顯示一次性密碼的保安編碼器", "密碼", "生日日期", "指紋"],
  "保安編碼器或手機是你擁有的；密碼和生日是你知道的；指紋是你本身的特徵。",
  "Which of these is a 'something you have' authentication factor?",
  ["A security token that shows one-time passwords", "A password", "Your date of birth", "Your fingerprint"],
  "A token or phone is something you have; a password or birthday is something you know; a fingerprint is something you are.", 0)
M("w-c8-card-otp", 'C', 1, ['電子交易', '認證'], "網上用信用卡付款時，銀行以短訊發出一次性驗證碼。這主要是為了：",
  ["確認付款的人是真正的持卡人", "加快網頁載入", "減少運費", "把貨品退回"],
  "即使卡號被盜，沒有持卡人手機上的驗證碼仍難以完成交易。",
  "When paying online by credit card, the bank sends a one-time code by SMS. This is mainly to:",
  ["confirm the person paying is the real cardholder", "make the page load faster", "cut the delivery charge", "return the goods"],
  "Even if the card number is stolen, the payment is hard to complete without the code on the cardholder's phone.", 0)

# ================================================================ D  Computational thinking and programming
# ---------------------------------------------------------------- D1 Problem formulation and analysis
M("w-d1-ipo", 'D', 1, ['問題分析', '輸入處理輸出'], "一個程式按用戶輸入的體重和身高計算體重指數（BMI）。以下哪一項屬於**處理**？",
  ["BMI ← 體重 ÷ (身高 × 身高)", "輸入體重和身高", "在螢幕顯示 BMI", "按「開始」按鈕"],
  "處理是把輸入轉化為結果的步驟；輸入是體重和身高，輸出是顯示 BMI。",
  "A program works out body mass index (BMI) from the weight and height a user enters. Which of these is the **process**?",
  ["BMI ← weight ÷ (height × height)", "Enter weight and height", "Show the BMI on screen", "Press the Start button"],
  "The process turns input into a result; the input is weight and height, and the output is showing the BMI.", 0)
M("w-d1-pattern", 'D', 1, ['計算思維', '模式識別'], "Ken 發現計算五個班的旅行費用都用相同的步驟，只是人數和車費不同，於是寫成一個可重用的子程式。這主要運用了：",
  ["模式識別", "加密", "數據核實", "壓縮"],
  "找出多個問題的共同步驟（模式），便可用同一個方法處理。",
  "Ken notices that working out the trip cost for five classes uses the same steps, with only the head count and coach fare changing, so he writes one reusable sub-program. This mainly uses:",
  ["pattern recognition", "encryption", "data verification", "compression"],
  "Spotting the steps several problems share (a pattern) lets one method handle them all.", 0)
M("w-d1-scope", 'D', 1, ['問題分析', '範圍'], "學校要開發一個圖書館借還書系統。以下哪一項**不屬於**這個系統的範圍？",
  ["編排小食部的餐單", "記錄借書日期", "計算逾期罰款", "搜尋館藏"],
  "界定範圍時，只包括與借還書有關的功能；小食部餐單與系統目標無關。",
  "A school is building a library loan system. Which of these is **outside** the system's scope?",
  ["Planning the tuck-shop menu", "Recording the loan date", "Working out overdue fines", "Searching the catalogue"],
  "Scope covers only what the loan system is for; the tuck-shop menu has nothing to do with it.", 0)
M("w-d1-constraint", 'D', 2, ['問題分析', '限制'], "以下哪一項是開發新系統時的**限制**（constraint）？",
  ["系統必須能在學校現有、只有 8 GB RAM 的電腦上運行", "系統可以列印報告", "系統的主要用戶是老師", "系統會顯示學生名單"],
  "限制是解決方案必須遵守的條件，例如硬件、預算或時間；其他選項是功能或用戶描述。",
  "Which of these is a **constraint** on a new system?",
  ["It must run on the school's existing computers, which have only 8 GB of RAM", "It can print reports", "Its main users are teachers", "It shows a list of students"],
  "A constraint is a condition the solution must meet, such as hardware, budget or time; the others describe features or users.", 0)
YN("w-d1-decompose-team", 'D', 1, ['計算思維', '分解'], "把問題分解成較小的部分後，不同的組員可以同時處理不同部分嗎？",
   "分解後每個部分較獨立，可分工並行，最後再組合起來。",
   "After a problem is broken down into smaller parts, can different team members work on different parts at the same time?",
   "Once decomposed, the parts are fairly independent, so work can be shared out in parallel and combined at the end.", True)
M("w-d1-irrelevant-input", 'D', 1, ['問題分析'], "一個程式計算手機月費（基本月費加上超額數據費）。以下哪一項是**不需要**的輸入？",
  ["手機外殼的顏色", "本月已用數據量", "計劃包含的數據量", "每 GB 超額收費"],
  "只需要與計算有關的數據；外殼顏色不影響月費。",
  "A program works out a mobile phone bill (base fee plus charges for extra data). Which input is **not** needed?",
  ["The colour of the phone case", "Data used this month", "Data included in the plan", "Charge per extra GB"],
  "Only data that affects the calculation is needed; the case colour does not change the bill.", 0)

# ---------------------------------------------------------------- D2 Algorithm design (I)
M("w-d2-parallelogram", 'D', 1, ['流程圖'], "流程圖中的**平行四邊形**代表：",
  ["輸入或輸出", "判斷", "開始或結束", "子程式"],
  "平行四邊形表示輸入／輸出；菱形是判斷；圓角長方形是開始／結束。",
  "In a flowchart, a **parallelogram** stands for:",
  ["input or output", "a decision", "start or end", "a sub-program"],
  "A parallelogram is input/output; a diamond is a decision; a rounded rectangle is start/end.", 0)
F("w-d2-dry-run", 'D', 1, ['追蹤', '變數'], "執行以下偽代碼後，輸出是甚麼？" + code("a ← 3\nb ← 5\na ← a + b\nb ← a * 2\na ← b - a\n輸出 a"),
  "逐行追蹤：a = 3 + 5 = 8；b = 8 × 2 = 16；a = 16 − 8 = 8。",
  "What is the output of the pseudocode below?" + code("a ← 3\nb ← 5\na ← a + b\nb ← a * 2\na ← b - a\noutput a"),
  "a = 3 + 5 = 8; b = 8 × 2 = 16; a = 16 − 8 = 8.", ['8'])
M("w-d2-real", 'D', 1, ['數據類型'], "要儲存氣溫，例如 `23.5`，最合適的數據類型是：",
  ["實數（浮點數）", "整數", "布林", "字元"],
  "帶小數的數值要用實數；整數會失去小數部分。",
  "To store a temperature such as `23.5`, the most suitable data type is:",
  ["real (floating point)", "integer", "Boolean", "character"],
  "A value with decimals needs a real type; an integer would lose the decimal part.", 0)
M("w-d2-array", 'D', 1, ['數據結構', '陣列'], "要儲存全班 40 位學生的分數，以便用迴圈逐一處理，最合適的數據結構是：",
  ["一維陣列（列表）", "40 個名稱不同的變數", "一個布林變數", "一個字串常數"],
  "陣列用同一個名稱和索引存放多個同類數據，方便用迴圈處理。",
  "To store the marks of all 40 students in a class so a loop can process them one by one, the most suitable data structure is:",
  ["a one-dimensional array (list)", "40 separately named variables", "one Boolean variable", "one string constant"],
  "An array holds many values of the same kind under one name with an index, which suits loops.", 0)
F("w-d2-trace-if", 'D', 2, ['追蹤', '選擇'], "執行以下偽代碼後，輸出是甚麼？" + code("x ← 14\n如果 x MOD 2 = 0 則\n    x ← x / 2\n否則\n    x ← 3 * x + 1\n如果 x > 5 則\n    x ← x - 5\n輸出 x"),
  "14 是偶數，x = 7；7 > 5，x = 7 − 5 = 2。",
  "What is the output of the pseudocode below?" + code("x ← 14\nif x MOD 2 = 0 then\n    x ← x / 2\nelse\n    x ← 3 * x + 1\nif x > 5 then\n    x ← x - 5\noutput x"),
  "14 is even, so x = 7; 7 > 5, so x = 7 − 5 = 2.", ['2', '2.0'])
M("w-d2-radio", 'D', 1, ['用戶介面'], "網上表格要用戶在三款固定的午餐中**只選一款**，最合適的輸入控制項是：",
  ["單選按鈕（radio buttons）", "多行文字框", "密碼框", "多個核取方塊（checkboxes）"],
  "單選按鈕只容許選一項，也避免了打錯字；核取方塊可選多項。",
  "An online form lets users pick **exactly one** of three fixed lunch choices. The most suitable input control is:",
  ["radio buttons", "a multi-line text box", "a password box", "several checkboxes"],
  "Radio buttons allow only one choice and avoid typing mistakes; checkboxes allow several.", 0)
YN("w-d2-finite", 'D', 1, ['演算法'], "一個演算法必須在有限的步驟內完成嗎？",
   "演算法的特點之一是有限性：步驟明確，並會在有限步驟後結束。",
   "Must an algorithm finish after a finite number of steps?",
   "One property of an algorithm is finiteness: its steps are clear and it ends after a finite number of them.", True)
M("w-d2-record", 'D', 2, ['數據結構', '記錄'], "要把一位學生的姓名（字串）、班別（字串）和年齡（整數）組合成一個單位來處理，最合適的是：",
  ["記錄（record）", "一維整數陣列", "布林變數", "常數"],
  "記錄可以把不同數據類型的欄位組合在一起；陣列一般存放同一類型的數據。",
  "To group one student's name (string), class (string) and age (integer) into a single unit, the most suitable choice is:",
  ["a record", "a one-dimensional integer array", "a Boolean variable", "a constant"],
  "A record groups fields of different data types; an array usually holds values of one type.", 0)

# ---------------------------------------------------------------- D3 Algorithm design (II)
F("w-d3-count", 'D', 1, ['追蹤', '陣列'], "陣列 A 的內容是 `[3, 8, 1, 8, 5, 8]`（A[1] = 3）。執行以下偽代碼後，輸出是甚麼？" + code("c ← 0\n設 i 由 1 至 6 執行\n    如果 A[i] = 8 則\n        c ← c + 1\n輸出 c"),
  "這段程式數算 8 出現的次數：A[2]、A[4]、A[6]，共 3 次。",
  "Array A holds `[3, 8, 1, 8, 5, 8]` (A[1] = 3). What is the output of the pseudocode below?" + code("c ← 0\nfor i from 1 to 6 do\n    if A[i] = 8 then\n        c ← c + 1\noutput c"),
  "The code counts how many times 8 appears: A[2], A[4] and A[6], so 3.", ['3'])
F("w-d3-min-pos", 'D', 2, ['追蹤', '陣列'], "陣列 A 的內容是 `[6, 2, 9, 2, 7]`（A[1] = 6）。執行以下偽代碼後，輸出是甚麼？" + code("p ← 1\n設 i 由 2 至 5 執行\n    如果 A[i] < A[p] 則\n        p ← i\n輸出 p"),
  "程式找最小值的位置。A[2] = 2 時 p 變成 2；A[4] 也是 2，但 2 < 2 不成立，所以 p 保持 2。",
  "Array A holds `[6, 2, 9, 2, 7]` (A[1] = 6). What is the output of the pseudocode below?" + code("p ← 1\nfor i from 2 to 5 do\n    if A[i] < A[p] then\n        p ← i\noutput p"),
  "The code finds the position of the smallest value. At A[2] = 2, p becomes 2; A[4] is also 2, but 2 < 2 is false, so p stays 2.", ['2'])
F("w-d3-average", 'D', 1, ['追蹤', '陣列'], "陣列 M 的內容是 `[4, 7, 10, 3]`（M[1] = 4）。執行以下偽代碼後，輸出是甚麼？" + code("t ← 0\n設 i 由 1 至 4 執行\n    t ← t + M[i]\n輸出 t / 4"),
  "程式計算平均值：4 + 7 + 10 + 3 = 24，24 ÷ 4 = 6。",
  "Array M holds `[4, 7, 10, 3]` (M[1] = 4). What is the output of the pseudocode below?" + code("t ← 0\nfor i from 1 to 4 do\n    t ← t + M[i]\noutput t / 4"),
  "4 + 7 + 10 + 3 = 24; 24 ÷ 4 = 6.", ['6', '6.0'])
M("w-d3-max-init", 'D', 2, ['除錯', '陣列'], "以下偽代碼用來找出陣列 A（共 3 項）的最大值。輸入哪一組數據時，它會輸出**錯誤**的結果？" + code("max ← 0\n設 i 由 1 至 3 執行\n    如果 A[i] > max 則\n        max ← A[i]\n輸出 max"),
  ["`[-5, -2, -9]`", "`[4, 9, 1]`", "`[7, 7, 7]`", "`[0, 3, 2]`"],
  "max 由 0 開始；若全部都是負數，沒有一項大於 0，輸出 0 而不是 −2。應改為 max ← A[1]。",
  "The pseudocode below should find the largest value in array A (3 items). For which data does it give a **wrong** result?" + code("max ← 0\nfor i from 1 to 3 do\n    if A[i] > max then\n        max ← A[i]\noutput max"),
  ["`[-5, -2, -9]`", "`[4, 9, 1]`", "`[7, 7, 7]`", "`[0, 3, 2]`"],
  "max starts at 0; if every value is negative, none is above 0 and it outputs 0 instead of −2. Start with max ← A[1] instead.", 0)
F("w-d3-rotate", 'D', 2, ['追蹤', '陣列'], "陣列 A 的內容是 `[1, 2, 3, 4, 5]`（A[1] = 1）。執行以下偽代碼後，依次寫出 A[1] 至 A[5]（不用空格，例如 `12345`）。" + code("t ← A[1]\n設 i 由 1 至 4 執行\n    A[i] ← A[i + 1]\nA[5] ← t"),
  "每項向前移一位，原本的第一項放到最後：2, 3, 4, 5, 1。",
  "Array A holds `[1, 2, 3, 4, 5]` (A[1] = 1). After the pseudocode below runs, write A[1] to A[5] in order with no spaces (e.g. `12345`)." + code("t ← A[1]\nfor i from 1 to 4 do\n    A[i] ← A[i + 1]\nA[5] ← t"),
  "Every item moves forward one place and the old first item goes to the end: 2, 3, 4, 5, 1.", ['23451', '2,3,4,5,1', '[2,3,4,5,1]'])
M("w-d3-parameter", 'D', 1, ['模組化', '參數'], "子程式 `area(w, h)` 傳回 `w * h`。`w` 和 `h` 稱為：",
  ["參數", "常數", "陣列", "註解"],
  "參數讓呼叫者把數值傳入子程式，同一子程式便可處理不同數據。",
  "The sub-program `area(w, h)` returns `w * h`. `w` and `h` are called:",
  ["parameters", "constants", "arrays", "comments"],
  "Parameters let the caller pass values in, so one sub-program can work on different data.", 0)
F("w-d3-trace-while", 'D', 2, ['追蹤', '迴圈'], "執行以下偽代碼後，輸出是甚麼？" + code("s ← 0\nk ← 1\n當 k <= 10 執行\n    s ← s + k\n    k ← k + 3\n輸出 s"),
  "k 依次是 1、4、7、10，加起來 s = 22；k 變成 13 時迴圈結束。",
  "What is the output of the pseudocode below?" + code("s ← 0\nk ← 1\nwhile k <= 10 do\n    s ← s + k\n    k ← k + 3\noutput s"),
  "k takes the values 1, 4, 7, 10, so s = 22; the loop stops when k becomes 13.", ['22'])

# ---------------------------------------------------------------- D4 Program development (I): Python variables and operators
F("w-d4-floordiv-neg", 'D', 3, ['Python', '運算子'], "Python 中 `-7 // 2` 的結果是多少？",
  "`//` 是向下取整的除法：−3.5 向下取整得 −4，而不是 −3。",
  "In Python, what is `-7 // 2`?",
  "`//` is floor division: −3.5 rounded down is −4, not −3.", ['-4', '−4'])
F("w-d4-power", 'D', 1, ['Python', '運算子'], "Python 中 `2 ** 3 * 2` 的結果是多少？",
  "`**`（次方）先計算：2³ = 8，再乘 2 得 16。",
  "In Python, what is `2 ** 3 * 2`?",
  "`**` (power) comes first: 2³ = 8, then times 2 gives 16.", ['16'])
M("w-d4-constant", 'D', 1, ['常數', '變數'], "程式中的稅率 `TAX_RATE = 0.15` 在執行期間不應改變。它最適合定義為：",
  ["常數", "迴圈計數器", "輸入變數", "陣列"],
  "不會改變的固定值應定義為常數，方便閱讀，日後亦只需在一處修改。",
  "In a program, the tax rate `TAX_RATE = 0.15` should never change while it runs. It is best defined as:",
  ["a constant", "a loop counter", "an input variable", "an array"],
  "A fixed value that never changes should be a constant: clearer to read, and only one place to edit later.", 0)
F("w-d4-concat", 'D', 1, ['Python', '字串'], "Python 中 `print('3' + '4')` 的輸出是甚麼？",
  "兩個都是字串，`+` 把它們連接起來，得 `34`，而不是 7。",
  "In Python, what does `print('3' + '4')` output?",
  "Both are strings, so `+` joins them to give `34`, not 7.", ['34'])
F("w-d4-input-str", 'D', 2, ['Python', '輸入'], "以下 Python 程式執行時，用戶輸入 `5`。輸出是甚麼？" + code("x = input()\nprint(x * 2)"),
  "`input()` 傳回字串 `'5'`，字串乘 2 是重複兩次：`55`。要先用 `int()` 轉換才會得 10。",
  "When the Python code below runs, the user types `5`. What is the output?" + code("x = input()\nprint(x * 2)"),
  "`input()` returns the string `'5'`, and a string times 2 repeats it: `55`. Convert with `int()` first to get 10.", ['55'])
F("w-d4-neg-index", 'D', 1, ['Python', '列表'], "`nums = [10, 20, 30, 40]`。`nums[-1]` 的值是多少？",
  "索引 −1 代表最後一項，即 40。",
  "`nums = [10, 20, 30, 40]`. What is `nums[-1]`?",
  "Index −1 means the last item, which is 40.", ['40'])
F("w-d4-tuple-assign", 'D', 2, ['Python', '賦值'], "執行以下 Python 程式後，輸出是甚麼？（以空格分隔兩個數）" + code("a = 2\nb = 9\na, b = b, a + b\nprint(a, b)"),
  "右邊先全部計算：(9, 2 + 9) = (9, 11)，再同時賦值，所以 a = 9、b = 11。",
  "What does the Python code below output? (two numbers separated by a space)" + code("a = 2\nb = 9\na, b = b, a + b\nprint(a, b)"),
  "The right side is worked out first: (9, 2 + 9) = (9, 11), then both are assigned together, so a = 9 and b = 11.", ['9 11', '9,11'])
YN("w-d4-true-div", 'D', 1, ['Python', '運算子'], "在 Python 3 中，`7 / 2` 的結果是 `3` 嗎？",
   "`/` 一定得出浮點數 3.5；要得到整數 3 須用 `//`。",
   "In Python 3, is `7 / 2` equal to `3`?",
   "`/` always gives a float, 3.5; use `//` to get the whole number 3.", False)

# ---------------------------------------------------------------- D5 Program development (II): sequence, selection, iteration
F("w-d5-range-step", 'D', 2, ['Python', '迴圈'], "以下 Python 程式會印出多少行？" + code("for i in range(3, 15, 4):\n    print(i)"),
  "i 依次是 3、7、11；下一個 15 不包括在內，所以共 3 行。",
  "How many lines does the Python code below print?" + code("for i in range(3, 15, 4):\n    print(i)"),
  "i takes 3, 7, 11; the next value, 15, is excluded, so 3 lines.", ['3'])
F("w-d5-elif", 'D', 1, ['Python', '選擇'], "執行以下 Python 程式後，輸出是甚麼？" + code("m = 68\nif m >= 80:\n    g = 'A'\nelif m >= 65:\n    g = 'B'\nelif m >= 50:\n    g = 'C'\nelse:\n    g = 'D'\nprint(g)"),
  "68 不少於 80？否；不少於 65？是，所以 g = 'B'，之後的條件不再檢查。",
  "What does the Python code below output?" + code("m = 68\nif m >= 80:\n    g = 'A'\nelif m >= 65:\n    g = 'B'\nelif m >= 50:\n    g = 'C'\nelse:\n    g = 'D'\nprint(g)"),
  "Is 68 ≥ 80? No. Is 68 ≥ 65? Yes, so g = 'B' and the later conditions are not checked.", ['B', 'b'])
F("w-d5-while-div", 'D', 2, ['Python', '迴圈', '追蹤'], "執行以下 Python 程式後，輸出是甚麼？" + code("n = 50\nc = 0\nwhile n > 1:\n    n = n // 3\n    c = c + 1\nprint(c)"),
  "n 依次變成 16、5、1，共 3 次；n = 1 時條件不成立，迴圈結束。",
  "What does the Python code below output?" + code("n = 50\nc = 0\nwhile n > 1:\n    n = n // 3\n    c = c + 1\nprint(c)"),
  "n becomes 16, 5, 1: three times; when n = 1 the condition fails and the loop ends.", ['3'])
F("w-d5-break", 'D', 2, ['Python', '迴圈'], "執行以下 Python 程式後，輸出是甚麼？" + code("for i in range(1, 10):\n    if i * i > 20:\n        break\nprint(i)"),
  "i = 5 時 25 > 20，break 跳出迴圈，i 保持 5。",
  "What does the Python code below output?" + code("for i in range(1, 10):\n    if i * i > 20:\n        break\nprint(i)"),
  "At i = 5, 25 > 20, so break leaves the loop with i still 5.", ['5'])
YN("w-d5-while-unknown", 'D', 1, ['迴圈'], "若不知道迴圈要重複多少次（例如一直讀取輸入，直至用戶輸入 `quit`），通常用 while 迴圈比固定次數的 for 迴圈更合適嗎？",
   "while 迴圈按條件決定是否繼續，適合次數未知的情況；for 迴圈適合次數已知的情況。",
   "When you do not know how many times a loop must repeat (for example reading input until the user types `quit`), is a while loop usually more suitable than a counted for loop?",
   "A while loop continues based on a condition, which suits an unknown count; a for loop suits a known count.", True)
F("w-d5-nested-product", 'D', 3, ['Python', '巢狀迴圈', '追蹤'], "執行以下 Python 程式後，輸出是甚麼？" + code("t = 0\nfor i in range(1, 4):\n    for j in range(i):\n        t = t + i * j\nprint(t)"),
  "i = 1：j = 0，加 0；i = 2：j = 0, 1，加 0 + 2；i = 3：j = 0, 1, 2，加 0 + 3 + 6。總和 0 + 2 + 9 = 11。",
  "What does the Python code below output?" + code("t = 0\nfor i in range(1, 4):\n    for j in range(i):\n        t = t + i * j\nprint(t)"),
  "i = 1: j = 0 adds 0; i = 2: j = 0, 1 adds 0 + 2; i = 3: j = 0, 1, 2 adds 0 + 3 + 6. Total 0 + 2 + 9 = 11.", ['11'])
M("w-d5-sequence", 'D', 1, ['控制結構'], "程式中的步驟由上而下逐一執行，沒有判斷也沒有重複。這種控制結構稱為：",
  ["順序", "選擇", "迭代", "遞歸"],
  "三種基本控制結構：順序（逐步執行）、選擇（if）、迭代（迴圈）。",
  "Steps run one after another from top to bottom, with no decisions and no repetition. This control structure is called:",
  ["sequence", "selection", "iteration", "recursion"],
  "The three basic control structures are sequence (step by step), selection (if) and iteration (loops).", 0)

# ---------------------------------------------------------------- D6 Program development (III): strings, searching, order checking
F("w-d6-slice", 'D', 2, ['Python', '字串'], "`s = 'HONGKONG'`。`s[2:5]` 的值是甚麼？",
  "索引由 0 開始，取索引 2、3、4（不包括 5）：N、G、K，即 `NGK`。",
  "`s = 'HONGKONG'`. What is `s[2:5]`?",
  "Indexes start at 0; take indexes 2, 3, 4 (not 5): N, G, K, giving `NGK`.", ['NGK', 'ngk'])
F("w-d6-slice-tail", 'D', 2, ['Python', '字串'], "`'COMPUTER'[-3:]` 的值是甚麼？",
  "由倒數第 3 個字元取到最後：`TER`。",
  "What is `'COMPUTER'[-3:]`?",
  "Take from the third-last character to the end: `TER`.", ['TER', 'ter'])
YN("w-d6-is-sorted", 'D', 2, ['Python', '檢查次序', '追蹤'], "以下 Python 程式會印出 True 還是 False？" + code("A = [2, 5, 5, 9, 7]\nok = True\nfor i in range(len(A) - 1):\n    if A[i] > A[i + 1]:\n        ok = False\nprint(ok)"),
   "程式檢查列表是否遞升。5 和 5 相等沒問題，但 9 > 7，所以 ok 變成 False。",
   "Does the Python code below print True or False?" + code("A = [2, 5, 5, 9, 7]\nok = True\nfor i in range(len(A) - 1):\n    if A[i] > A[i + 1]:\n        ok = False\nprint(ok)"),
   "It checks whether the list is in ascending order. The equal 5s are fine, but 9 > 7, so ok becomes False.", False, tf=True)
YN("w-d6-in-case", 'D', 2, ['Python', '搜尋'], "Python 中 `'cat' in ['dog', 'Cat', 'bird']` 的結果是 True 還是 False？",
   "字串比較區分大小寫，`'cat'` 與 `'Cat'` 不同，所以是 False。",
   "In Python, is `'cat' in ['dog', 'Cat', 'bird']` True or False?",
   "String comparison is case-sensitive, so `'cat'` is not `'Cat'`, giving False.", False, tf=True)
F("w-d6-find", 'D', 2, ['Python', '字串', '搜尋'], "Python 中 `'banana'.find('an')` 的結果是多少？",
  "`find` 傳回第一次出現的索引（由 0 開始）：b 是 0，a 是 1，`an` 由索引 1 開始。",
  "In Python, what is `'banana'.find('an')`?",
  "`find` returns the index of the first match (starting at 0): b is 0, a is 1, and `an` starts at index 1.", ['1'])
F("w-d6-vowels", 'D', 1, ['Python', '字串', '追蹤'], "執行以下 Python 程式後，輸出是甚麼？" + code("w = 'EDUCATION'\nc = 0\nfor ch in w:\n    if ch in 'AEIOU':\n        c = c + 1\nprint(c)"),
  "程式數元音：E、U、A、I、O，共 5 個。",
  "What does the Python code below output?" + code("w = 'EDUCATION'\nc = 0\nfor ch in w:\n    if ch in 'AEIOU':\n        c = c + 1\nprint(c)"),
  "It counts vowels: E, U, A, I, O, so 5.", ['5'])
F("w-d6-binary-steps", 'D', 2, ['二分搜尋', '追蹤'], "在已排序列表 `[3, 8, 12, 19, 25, 31, 40]`（索引 0 至 6）中，用二分搜尋找 31。每次取 `mid = (low + high) // 2` 並檢查該項。共要檢查多少次中間項（包括找到 31 的那一次）？",
  "第 1 次：mid = 3，19 < 31，low = 4；第 2 次：mid = 5，找到 31。共 2 次。",
  "Binary search for 31 in the sorted list `[3, 8, 12, 19, 25, 31, 40]` (indexes 0 to 6). Each step takes `mid = (low + high) // 2` and checks that item. How many middle items are checked in total, including the one that is 31?",
  "Step 1: mid = 3, 19 < 31, so low = 4. Step 2: mid = 5, found 31. That is 2 checks.", ['2'])
F("w-d6-len", 'D', 1, ['Python', '字串'], "Python 中 `len('Hello, HK!')` 的結果是多少？",
  "逗號、空格和感嘆號都算字元：H-e-l-l-o-,-空格-H-K-! 共 10 個。",
  "In Python, what is `len('Hello, HK!')`?",
  "The comma, space and exclamation mark all count: H-e-l-l-o-,-space-H-K-! makes 10.", ['10'])

# ---------------------------------------------------------------- D7 Program testing and debugging (I)
M("w-d7-syntax", 'D', 1, ['錯誤類型'], "Python 程式中有一行 `print('Hi'`（缺少右括號），程式完全不能開始執行。這是：",
  ["語法錯誤", "邏輯錯誤", "執行時錯誤", "數據核實錯誤"],
  "違反程式語言的書寫規則就是語法錯誤，翻譯程式會在執行前指出。",
  "A Python program has the line `print('Hi'` (missing the closing bracket) and cannot start at all. This is:",
  ["a syntax error", "a logic error", "a run-time error", "a verification error"],
  "Breaking the language's grammar rules is a syntax error, reported before the program runs.", 0)
M("w-d7-index-error", 'D', 1, ['錯誤類型'], "`nums = [1, 2, 3]` 之後執行 `print(nums[3])`，程式在執行途中停止並顯示 IndexError。這是：",
  ["執行時錯誤", "語法錯誤", "邏輯錯誤", "沒有錯誤"],
  "語法正確，但執行時存取了不存在的索引（只有 0 至 2），所以是執行時錯誤。",
  "After `nums = [1, 2, 3]`, the line `print(nums[3])` stops the program mid-run with an IndexError. This is:",
  ["a run-time error", "a syntax error", "a logic error", "not an error"],
  "The syntax is fine, but at run time it reads an index that does not exist (only 0 to 2), so it is a run-time error.", 0)
M("w-d7-abnormal", 'D', 1, ['測試'], "一個程式只接受 12 至 18 的整數年齡。以下哪一個是**異常（無效類型）**測試數據？",
  ["`twelve`", "`12`", "`15`", "`18`"],
  "`twelve` 是文字，不是整數，用來測試程式能否處理錯誤類型的輸入；其餘是正常或邊界數據。",
  "A program accepts whole-number ages from 12 to 18. Which is **abnormal (wrong type)** test data?",
  ["`twelve`", "`12`", "`15`", "`18`"],
  "`twelve` is text, not a whole number, testing how the program copes with the wrong type; the others are normal or boundary data.", 0)
M("w-d7-breakpoint", 'D', 1, ['除錯', 'IDE'], "在整合開發環境（IDE）中，令程式在指定的一行暫停，方便檢查變數的值，要設定：",
  ["中斷點（breakpoint）", "註解", "常數", "縮排"],
  "程式執行到中斷點便會暫停，讓程式員查看當時各變數的值。",
  "In an IDE, to make a program pause at a chosen line so you can inspect variables, you set a:",
  ["breakpoint", "comment", "constant", "indent"],
  "When execution reaches a breakpoint it pauses, letting the programmer see the variables' values at that moment.", 0)
M("w-d7-step", 'D', 1, ['除錯', 'IDE'], "除錯時讓程式**每次只執行一行**，以觀察每一步的變化，這功能稱為：",
  ["逐步執行（stepping）", "編譯", "壓縮", "格式化"],
  "逐步執行配合觀察變數（watch），可準確找出出錯的那一步。",
  "While debugging, running the program **one line at a time** to watch each step is called:",
  ["stepping", "compiling", "compressing", "formatting"],
  "Stepping, together with watching variables, pins down the exact step where things go wrong.", 0)
M("w-d7-try", 'D', 2, ['Python', '錯誤處理'], "Python 的 `try ... except` 主要用來：",
  ["處理執行時錯誤，令程式不會直接崩潰", "修正語法錯誤", "加快程式速度", "把程式翻譯成機器碼"],
  "例如用戶輸入文字令 `int()` 出錯時，可在 except 中提示重新輸入。",
  "Python's `try ... except` is mainly used to:",
  ["handle run-time errors so the program does not just crash", "fix syntax errors", "make the program faster", "translate the program into machine code"],
  "For example, when a user types text and `int()` fails, the except block can ask them to try again.", 0)
YN("w-d7-prove", 'D', 2, ['測試'], "用大量測試數據測試後，便可以證明程式完全沒有錯誤嗎？",
   "測試只能顯示找到的錯誤，不能證明沒有錯誤；未測試的情況仍可能出錯。",
   "After testing with lots of test data, can you prove a program has no errors at all?",
   "Testing shows the errors it finds; it cannot prove there are none, since untested cases may still fail.", False)
M("w-d7-range-loop", 'D', 1, ['數據驗證', 'Python'], "以下 Python 程式碼進行的是哪一種數據驗證？" + code("age = int(input())\nwhile age < 12 or age > 18:\n    age = int(input('Re-enter: '))"),
  ["範圍檢查", "長度檢查", "格式檢查", "存在檢查"],
  "迴圈不斷要求重新輸入，直至年齡在 12 至 18 之內，這是範圍檢查。",
  "Which kind of validation does the Python code below carry out?" + code("age = int(input())\nwhile age < 12 or age > 18:\n    age = int(input('Re-enter: '))"),
  ["Range check", "Length check", "Format check", "Presence check"],
  "The loop keeps asking until the age is between 12 and 18, which is a range check.", 0)

# ---------------------------------------------------------------- D8 Program testing and debugging (II): performance
M("w-d8-linear-double", 'D', 2, ['算法效率', '搜尋'], "列表的項目數目加倍後，線性搜尋在最壞情況下的比較次數會：",
  ["大約加倍", "保持不變", "只增加 1 次", "減半"],
  "線性搜尋最壞要逐一比較所有項目，比較次數與項目數目成正比（O(n)）。",
  "If a list doubles in length, the worst-case number of comparisons in a linear search:",
  ["roughly doubles", "stays the same", "goes up by just 1", "halves"],
  "A linear search may have to check every item, so comparisons grow in proportion to the length (O(n)).", 0)
M("w-d8-early-exit", 'D', 1, ['算法效率', '搜尋'], "在線性搜尋中，一找到目標便用 `break` 離開迴圈，主要好處是：",
  ["減少平均比較次數", "令程式可以搜尋更多種類的數據", "減少程式碼的行數至零", "令搜尋一定只需一次比較"],
  "找到後便不再檢查餘下項目，平均可節省不少比較；最壞情況（目標在最後或不存在）則沒有分別。",
  "In a linear search, leaving the loop with `break` as soon as the target is found mainly:",
  ["cuts the average number of comparisons", "lets it search more kinds of data", "reduces the code to zero lines", "means every search takes one comparison"],
  "Once found, the remaining items are skipped, saving comparisons on average; the worst case (target last or missing) is unchanged.", 0)
M("w-d8-space", 'D', 1, ['算法效率', '資源使用'], "「空間複雜度」是用來衡量：",
  ["演算法所需的記憶體如何隨輸入大小增加", "原始碼佔多少行", "螢幕有多大", "程式員打字有多快"],
  "時間複雜度衡量執行時間的增長，空間複雜度衡量記憶體用量的增長。",
  "'Space complexity' measures:",
  ["how the memory an algorithm needs grows with the input size", "how many lines the source code has", "how big the screen is", "how fast the programmer types"],
  "Time complexity measures how running time grows; space complexity measures how memory use grows.", 0)
F("w-d8-nested-count", 'D', 2, ['算法效率', '巢狀迴圈'], "`n = 20`。以下 Python 程式中，`c = c + 1` 一共執行多少次？" + code("c = 0\nfor i in range(n):\n    for j in range(n):\n        c = c + 1"),
  "外層 20 次，每次內層 20 次：20 × 20 = 400。這是 O(n²)。",
  "`n = 20`. How many times does `c = c + 1` run in the Python code below?" + code("c = 0\nfor i in range(n):\n    for j in range(n):\n        c = c + 1"),
  "The outer loop runs 20 times and the inner 20 times each: 20 × 20 = 400. This is O(n²).", ['400'])
YN("w-d8-nested-slower", 'D', 1, ['算法效率'], "當 n 很大時，對 n 個項目做雙重巢狀迴圈，通常比單一迴圈慢得多嗎？",
   "雙重迴圈約做 n² 次工作，單一迴圈約 n 次；n = 1000 時相差 1000 倍。",
   "For large n, does a double nested loop over n items usually take much longer than a single loop over them?",
   "A nested loop does about n² steps and a single loop about n; at n = 1000 that is 1000 times as many.", True)
M("w-d8-binary-vs-linear", 'D', 2, ['算法效率', '二分搜尋'], "在 1 000 000 個已排序項目中搜尋，最壞情況下二分搜尋和線性搜尋大約各要比較多少次？",
  ["約 20 次；約 1 000 000 次", "約 1000 次；約 1 000 000 次", "約 500 000 次；約 1 000 000 次", "兩者都約 20 次"],
  "二分搜尋每次減半：2²⁰ ≈ 1 048 576，約 20 次；線性搜尋最壞要逐一比較全部項目。",
  "Searching 1 000 000 sorted items, about how many comparisons do binary search and linear search each need in the worst case?",
  ["About 20; about 1 000 000", "About 1000; about 1 000 000", "About 500 000; about 1 000 000", "About 20 for both"],
  "Binary search halves the range each time: 2²⁰ ≈ 1 048 576, so about 20. Linear search may check every item.", 0)
M("w-d8-formula", 'D', 3, ['算法效率'], "計算 1 + 2 + … + n 時，以公式 `n * (n + 1) // 2` 代替迴圈逐個相加，主要好處是：",
  ["無論 n 多大，只需固定的幾步計算", "可以處理負數", "減少記憶體至零", "令結果更準確"],
  "迴圈要做 n 次加法（O(n)），公式只需固定的幾次運算（O(1)）。",
  "To work out 1 + 2 + … + n, using the formula `n * (n + 1) // 2` instead of a loop mainly means:",
  ["only a fixed few steps however large n is", "negative numbers can be handled", "memory use drops to zero", "the result is more accurate"],
  "The loop does n additions (O(n)); the formula needs a fixed few operations (O(1)).", 0)

# ================================================================ E  Social implications
# ---------------------------------------------------------------- E1 Technological innovations
M("w-e1-supervised", 'E', 1, ['人工智能', '機器學習'], "用大量已標示「貓」或「狗」的相片訓練模型，令它學會分辨新相片。這屬於：",
  ["監督式學習", "非監督式學習", "強化學習", "區塊鏈"],
  "監督式學習使用附有正確答案（標籤）的數據來訓練。",
  "A model is trained on many photos labelled 'cat' or 'dog' so it can tell new photos apart. This is:",
  ["supervised learning", "unsupervised learning", "reinforcement learning", "blockchain"],
  "Supervised learning trains on data that comes with the right answers (labels).", 0)
M("w-e1-unsupervised", 'E', 2, ['人工智能', '機器學習'], "超市把顧客按購物習慣自動分成幾組，事前沒有任何分組標籤。這最可能使用：",
  ["非監督式學習（聚類）", "監督式學習", "強化學習", "光學字符識別"],
  "沒有標籤，由模型自行找出相似的組別，就是非監督式學習中的聚類。",
  "A supermarket automatically sorts customers into groups by shopping habits, with no group labels given beforehand. This most likely uses:",
  ["unsupervised learning (clustering)", "supervised learning", "reinforcement learning", "optical character recognition"],
  "With no labels, the model finds similar groups by itself: clustering, a form of unsupervised learning.", 0)
M("w-e1-reinforcement", 'E', 2, ['人工智能', '機器學習'], "一個機械人在模擬環境中不斷嘗試走路，保持平衡便得到獎勵，跌倒便被扣分，逐漸學會走路。這是：",
  ["強化學習", "監督式學習", "非監督式學習", "數據壓縮"],
  "強化學習透過與環境互動，按獎勵和懲罰的回饋改善行動。",
  "A robot keeps trying to walk in a simulation, gaining rewards for staying balanced and losing points for falling, until it learns to walk. This is:",
  ["reinforcement learning", "supervised learning", "unsupervised learning", "data compression"],
  "Reinforcement learning improves actions through rewards and penalties from interacting with an environment.", 0)
M("w-e1-velocity", 'E', 2, ['大數據'], "描述大數據時，「速度」（velocity）是指：",
  ["數據產生和需要處理的速度很快", "數據的總量很大", "數據的種類很多", "網絡連線很快"],
  "例如社交媒體帖文和感應器讀數每秒都大量產生，需要即時處理。數量是 volume，種類是 variety。",
  "When describing big data, 'velocity' means:",
  ["data is produced and must be processed very quickly", "the total amount of data is huge", "there are many kinds of data", "the network connection is fast"],
  "Social posts and sensor readings, for instance, pour in every second and need handling at once. Amount is volume; kinds is variety.", 0)
M("w-e1-ar", 'E', 1, ['擴增實境'], "用手機鏡頭對着客廳，螢幕便顯示虛擬梳化放在真實地板上的效果。這是：",
  ["擴增實境（AR）", "虛擬實境（VR）", "3D 打印", "區塊鏈"],
  "AR 在真實環境的畫面上加入虛擬物件；VR 則讓用戶完全置身虛擬世界。",
  "Pointing a phone camera at a living room shows a virtual sofa sitting on the real floor. This is:",
  ["augmented reality (AR)", "virtual reality (VR)", "3D printing", "blockchain"],
  "AR adds virtual objects to a view of the real world; VR puts the user entirely inside a virtual one.", 0)
M("w-e1-iot-bin", 'E', 1, ['物聯網'], "街上的智能垃圾桶會經網絡報告有多滿，讓清潔隊只在需要時才收集。這是哪一種科技的應用？",
  ["物聯網（IoT）", "虛擬實境", "光學標記識別", "數碼相機"],
  "裝有感應器並連接網絡、自動傳送數據的日常物件，正是物聯網。",
  "Smart rubbish bins on the street report over the network how full they are, so crews collect only when needed. Which technology is this?",
  ["Internet of Things (IoT)", "Virtual reality", "Optical mark recognition", "Digital cameras"],
  "Everyday objects with sensors that send data over a network automatically are the Internet of Things.", 0)
M("w-e1-blockchain", 'E', 2, ['區塊鏈'], "區塊鏈的一項主要特點是：",
  ["記錄由多方共同保存，寫入後很難被竄改", "所有數據都儲存在一部中央伺服器", "記錄可隨時被任何人刪改", "不需要任何電腦"],
  "每個區塊包含前一區塊的雜湊值並分散儲存，改動一筆記錄便會與其他副本不符。",
  "A key feature of blockchain is that:",
  ["records are kept by many parties and are very hard to alter once written", "all data sits on one central server", "anyone can edit or delete records at any time", "no computers are needed"],
  "Each block holds the hash of the previous one and copies are spread out, so changing a record makes it disagree with the others.", 0)
YN("w-e1-nlp", 'E', 1, ['人工智能', '自然語言處理'], "聊天機械人理解用戶輸入的問題，屬於自然語言處理（NLP）的應用嗎？",
   "NLP 讓電腦理解和產生人類語言，例如聊天機械人、翻譯和語音助理。",
   "Is a chatbot understanding a user's typed question an application of natural language processing (NLP)?",
   "NLP lets computers understand and produce human language, as in chatbots, translation and voice assistants.", True)

# ---------------------------------------------------------------- E2 Health and ethical issues
YN("w-e2-monitor-height", 'E', 1, ['健康'], "使用電腦時，螢幕頂部應大約與眼睛同高或略低嗎？",
   "這樣可令頸部保持自然，減少頸痛和眼睛疲勞。",
   "When using a computer, should the top of the screen be at about eye level or slightly below?",
   "That keeps the neck in a natural position and reduces neck pain and eye strain.", True)
M("w-e2-text-neck", 'E', 1, ['健康'], "長時間低頭看手機，最容易引致：",
  ["頸部和肩膊痛", "聽力增強", "視力自動改善", "手指變長"],
  "長時間低頭令頸椎承受額外壓力，應把手機舉高並定時休息。",
  "Looking down at a phone for long periods most easily causes:",
  ["neck and shoulder pain", "better hearing", "improved eyesight", "longer fingers"],
  "Bending the head down for long periods strains the neck; hold the phone higher and take regular breaks.", 0)
YN("w-e2-accessibility", 'E', 1, ['平等使用'], "提供讀屏軟件和影片字幕，有助殘疾人士平等地使用資訊科技嗎？",
   "無障礙設計讓視障、聽障等人士也能取得資訊，是平等使用的重要一環。",
   "Do screen readers and video captions help people with disabilities use IT on an equal footing?",
   "Accessible design lets people with visual or hearing impairments get the information too, a key part of equal access.", True)
M("w-e2-it-ethics", 'E', 1, ['資訊科技道德'], "學校的資訊科技技術員因為好奇，偷看老師的電郵。這最主要違反了：",
  ["專業操守及他人的私隱", "版權", "數據壓縮原則", "網絡頻寬限制"],
  "擁有系統權限的人員應只按工作需要存取資料，偷看他人電郵侵犯私隱。",
  "A school IT technician reads teachers' emails out of curiosity. This mainly breaks:",
  ["professional ethics and other people's privacy", "copyright", "data compression rules", "network bandwidth limits"],
  "Staff with system access should only use it as their job requires; reading others' emails invades privacy.", 0)
M("w-e2-caps", 'E', 1, ['網絡禮儀'], "在網上訊息中全部用英文大楷字母書寫，一般被視為：",
  ["大聲呼喝", "表示尊重", "表示正式", "表示同意"],
  "按網絡禮儀，全大楷像在大叫，容易令人反感。",
  "Writing online messages ALL IN CAPITAL LETTERS is usually seen as:",
  ["shouting", "being respectful", "being formal", "agreeing"],
  "In netiquette, all capitals reads as shouting and can upset people.", 0)
M("w-e2-ai-accountability", 'E', 2, ['人工智能', '道德'], "一輛自動駕駛汽車發生意外。這帶出的主要道德問題是：",
  ["應由誰負上責任（車主、製造商還是軟件開發者）", "汽車的顏色是否合適", "車內音響的音質", "汽車的油耗"],
  "人工智能自動作出決定時，問責誰屬並不清晰，是重要的道德及法律議題。",
  "A self-driving car is involved in an accident. The main ethical issue this raises is:",
  ["who is responsible (the owner, the maker or the software developer)", "whether the car's colour is suitable", "the sound quality of the car stereo", "the car's fuel use"],
  "When AI makes decisions on its own, who is accountable is unclear, an important ethical and legal question.", 0)
YN("w-e2-night-screen", 'E', 1, ['健康'], "睡前長時間使用發出強光的螢幕，可能會影響睡眠質素嗎？",
   "螢幕光線（特別是藍光）可能延遲睡意，睡前應減少使用或開啟夜間模式。",
   "Can long use of a bright screen just before bed affect sleep quality?",
   "Screen light, blue light especially, can delay sleepiness; cut use before bed or turn on night mode.", True)
M("w-e2-footprint", 'E', 1, ['數碼足跡'], "中學生在網上發布不雅相片和攻擊性言論，將來最可能帶來的影響是：",
  ["這些數碼足跡可能被日後的僱主或學校看到", "帖文一定會在一天後自動消失", "可以提升網速", "沒有任何影響"],
  "網上內容可被截圖和轉發，很難完全刪除，會長期影響個人聲譽。",
  "A secondary student posts embarrassing photos and offensive comments online. The most likely future effect is that:",
  ["this digital footprint may be seen by future employers or schools", "the posts always vanish after a day", "network speed improves", "there is no effect at all"],
  "Online content can be screenshotted and shared and is hard to remove completely, affecting reputation for a long time.", 0)

# ---------------------------------------------------------------- E3 Intellectual property
M("w-e3-shareware", 'E', 1, ['軟件授權'], "可免費試用一段時間，之後須付費才能繼續使用的軟件稱為：",
  ["共享軟件（shareware）", "公共領域軟件", "開源軟件", "韌體"],
  "共享軟件讓用戶先試後買；免費軟件（freeware）則一直免費，但不一定開放原始碼。",
  "Software you may try free for a limited time but must pay for to keep using is called:",
  ["shareware", "public-domain software", "open-source software", "firmware"],
  "Shareware is try-before-you-buy; freeware stays free but does not necessarily share its source code.", 0)
M("w-e3-public-domain", 'E', 2, ['知識產權', '版權'], "一部版權保護期已屆滿的古典文學作品，屬於公共領域。這表示：",
  ["任何人都可以自由使用，無須取得許可", "只可以私人閱讀", "必須向作者的後人付費", "不可以翻印"],
  "公共領域作品不再受版權保護，可自由複製、改編和發布。",
  "A classic novel whose copyright has expired is in the public domain. This means:",
  ["anyone may use it freely without permission", "it may only be read privately", "the author's descendants must be paid", "it may not be reprinted"],
  "Public-domain works are no longer under copyright and may be copied, adapted and published freely.", 0)
YN("w-e3-fair-dealing", 'E', 2, ['版權', '公平處理'], "香港的《版權條例》容許在某些情況下為教育、評論或報道時事等目的，有限度地「公平處理」版權作品嗎？",
   "公平處理是法例訂明的例外，但要考慮用途、使用份量及對市場的影響等因素，並非任意使用。",
   "Does Hong Kong's Copyright Ordinance allow limited 'fair dealing' with copyright works for purposes such as education, criticism or news reporting in some situations?",
   "Fair dealing is a legal exception, but factors such as purpose, amount used and effect on the market are weighed; it is not a free-for-all.", True)
M("w-e3-trademark", 'E', 1, ['知識產權'], "保護一個品牌的名稱和標誌，以免被其他公司冒用，應申請：",
  ["商標註冊", "專利", "創用 CC 授權", "域名伺服器"],
  "商標保護品牌名稱和標誌；專利保護發明；版權保護文學、藝術及軟件等作品。",
  "To protect a brand's name and logo from being copied by other companies, you should register a:",
  ["trademark", "patent", "Creative Commons licence", "domain name server"],
  "A trademark protects a brand name and logo; a patent protects an invention; copyright protects works such as writing, art and software.", 0)
M("w-e3-patent", 'E', 1, ['知識產權'], "一位工程師發明了一種新的電池充電技術，想防止他人未經許可使用。應申請：",
  ["專利", "商標", "版權登記", "公共領域聲明"],
  "專利保護新發明，在指定年期內給予發明人專有權利。",
  "An engineer invents a new battery-charging technique and wants to stop others using it without permission. She should apply for a:",
  ["patent", "trademark", "copyright registration", "public-domain notice"],
  "A patent protects a new invention, giving the inventor exclusive rights for a set period.", 0)
YN("w-e3-auto-copyright", 'E', 2, ['版權'], "在香港，作品必須先登記，才會受版權保護嗎？",
   "版權在原創作品創作完成時便自動產生，不需要登記。",
   "In Hong Kong, must a work be registered before it is protected by copyright?",
   "Copyright arises automatically when an original work is created; no registration is needed.", False)
M("w-e3-cc-sa", 'E', 2, ['版權', '創用 CC'], "一篇文章採用 **CC BY-SA** 授權。如果你改編它，你必須：",
  ["註明原作者，並以相同的授權條款發布你的改編作品", "把改編作品出售", "不可註明原作者", "把它設為不可再改編"],
  "BY 要求署名；SA（相同方式分享）要求衍生作品採用相同授權。",
  "An article is licensed **CC BY-SA**. If you adapt it, you must:",
  ["credit the author and release your adaptation under the same licence", "sell your adaptation", "leave the author uncredited", "forbid any further adaptation"],
  "BY requires credit; SA (ShareAlike) requires adaptations to use the same licence.", 0)
YN("w-e3-share-movie", 'E', 1, ['版權'], "自己付費買了一部電影，就可以把它上載到公開的分享網站讓其他人免費下載嗎？",
   "購買只取得個人觀看的權利，未經版權擁有人許可公開發布，屬侵犯版權。",
   "If you paid for a movie, may you upload it to a public sharing site for others to download free?",
   "Buying gives you the right to watch it yourself; publishing it without the copyright owner's permission infringes copyright.", False)


if __name__ == '__main__':
    ids = [q['id'] for q in Q]
    assert len(ids) == len(set(ids)), 'duplicate ids'
    for q in Q:
        assert q['id'].startswith('w-'), q['id']
        if q['k'] == 'm':
            assert len(q['zh']['o']) == len(q['en']['o']) and 0 <= q['a'] < len(q['zh']['o']), q['id']
        else:
            assert q['a'] and all(isinstance(a, str) for a in q['a']), q['id']
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'questions-extra2.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump({'source': 'Cinderwatch workbook-aligned questions (original HKDSE ICT-style practice, written for this game)', 'count': len(Q), 'questions': Q}, f, ensure_ascii=False, indent=1)
    print('wrote', len(Q), 'questions to', out)
