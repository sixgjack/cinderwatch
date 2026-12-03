#!/usr/bin/env python3
"""Extra questions for Cinderwatch, written for this game (original HKDSE ICT-style practice; the
past papers were used for style and coverage only, never copied). Also fixes a few imported ones.

Writes data/questions-extra.json. tools/build.py merges it over data/questions.json: an entry with an
existing id replaces it, new ids are added.

Kinds: 'm' multiple choice (a = index), 'f' fill in (a = accepted answers),
'm' with yn: True = yes/no or TRUE/FALSE question shown as two big buttons.
"""
import json, os

Q = []


def M(id, t, d, tags, zs, zo, zx, es, eo, ex, a):
    Q.append({'id': id, 't': t, 'd': d, 'k': 'm', 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': a})


def F(id, t, d, tags, zs, zx, es, ex, a):
    Q.append({'id': id, 't': t, 'd': d, 'k': 'f', 'tags': tags, 'zh': {'s': zs, 'x': zx}, 'en': {'s': es, 'x': ex}, 'a': a})


def YN(id, t, d, tags, zs, zx, es, ex, yes, tf=False):
    zo, eo = (['TRUE', 'FALSE'], ['TRUE', 'FALSE']) if tf else (['是', '否'], ['Yes', 'No'])
    Q.append({'id': id, 't': t, 'd': d, 'k': 'm', 'yn': True, 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': 0 if yes else 1})


def code(s):
    return '\n\n```text\n' + s.strip('\n') + '\n```'


# ---------------------------------------------------------------- fixes to imported questions
F('quiz-d1-sentinel-trace', 'D', 1, ['追蹤', '迴圈'],
  '執行以下演算法，依次輸入 `8`、`5`、`12`、`-1`、`7`。輸出是什麼？' + code('total ← 0\n輸入 x\n當 x <> -1 執行\n    total ← total + x\n    輸入 x\n輸出 total'),
  '讀到 −1 時迴圈結束，之後的 7 不會被讀取。8 + 5 + 12 = 25。',
  'Run the algorithm below with the inputs `8`, `5`, `12`, `-1`, `7` in that order. What is the output?' + code('total ← 0\ninput x\nwhile x <> -1 do\n    total ← total + x\n    input x\noutput total'),
  'The loop ends when −1 is read, so the 7 after it is never read. 8 + 5 + 12 = 25.', ['25'])
YN('quiz-c-private-1', 'C', 2, ['IP 地址', '私人地址'], '`192.168.10.25` 是**私人** IP 地址嗎？',
   '私人地址範圍：10.0.0.0/8、172.16.0.0–172.31.255.255、192.168.0.0/16。192.168.10.25 在私人範圍內。',
   'Is `192.168.10.25` a **private** IP address?', 'Private ranges: 10.0.0.0/8, 172.16.0.0–172.31.255.255, 192.168.0.0/16. 192.168.10.25 is inside a private range.', True)
YN('quiz-c-private-2', 'C', 2, ['IP 地址', '私人地址'], '`172.32.1.10` 是**私人** IP 地址嗎？',
   '172 開頭的私人範圍只是 172.16.0.0 至 172.31.255.255。172.32.1.10 在範圍之外，所以不是私人地址。',
   'Is `172.32.1.10` a **private** IP address?', 'The private range starting with 172 is only 172.16.0.0 to 172.31.255.255. 172.32.1.10 is outside it, so it is not private.', False)
YN('quiz-c-private-3', 'C', 2, ['IP 地址', '私人地址'], '`10.250.3.7` 是**私人** IP 地址嗎？',
   '10.0.0.0/8（10.0.0.0 至 10.255.255.255）整段都是私人地址。',
   'Is `10.250.3.7` a **private** IP address?', 'The whole of 10.0.0.0/8 (10.0.0.0 to 10.255.255.255) is private.', True)
YN('quiz-d-logic-1', 'D', 2, ['布林邏輯'], '已知 `a = 5`、`b = 8`。`(a > 3) AND NOT (b < 10)` 的結果是？',
   'a > 3 為 TRUE；b < 10 為 TRUE，NOT 之後是 FALSE；TRUE AND FALSE = FALSE。',
   'Given `a = 5` and `b = 8`, what is `(a > 3) AND NOT (b < 10)`?', 'a > 3 is TRUE; b < 10 is TRUE, so NOT gives FALSE; TRUE AND FALSE = FALSE.', False, tf=True)
YN('quiz-d-logic-2', 'D', 2, ['布林邏輯'], '已知 `p = 2`、`q = 9`。`(p = 2) OR (q < 5)` 的結果是？',
   'p = 2 為 TRUE；OR 只要其中一邊為 TRUE，結果便是 TRUE。',
   'Given `p = 2` and `q = 9`, what is `(p = 2) OR (q < 5)`?', 'p = 2 is TRUE, and OR is TRUE when either side is TRUE.', True, tf=True)

# ---------------------------------------------------------------- A  Information processing
F('x-a-hex2den', 'A', 1, ['數制', '十六進制'], '把十六進制數 **3F** 轉換為十進制數。', '3 × 16 + 15 = 63。', 'Convert the hexadecimal number **3F** to denary.', '3 × 16 + 15 = 63.', ['63'])
F('x-a-den2hex', 'A', 1, ['數制', '十六進制'], '把十進制數 **200** 轉換為十六進制數。', '200 = 12 × 16 + 8，12 即 C，所以是 C8。', 'Convert the denary number **200** to hexadecimal.', '200 = 12 × 16 + 8, and 12 is C, so the answer is C8.', ['C8', 'c8'])
F('x-a-binadd', 'A', 2, ['數制', '二進制加法'], '計算 8 位二進制加法 `01011011` + `00110110`，以 8 位二進制表示答案。', '91 + 54 = 145 = `10010001`。', 'Work out the 8-bit binary sum `01011011` + `00110110`. Give the answer as 8 bits.', '91 + 54 = 145 = `10010001`.', ['10010001'])
F('x-a-twos-neg', 'A', 2, ['二補碼'], '以 8 位二補碼表示 **−20**。', '20 = `00010100`，逐位取反得 `11101011`，再加 1 得 `11101100`。', 'Write **−20** in 8-bit two\'s complement.', '20 = `00010100`; flip every bit to get `11101011`, then add 1: `11101100`.', ['11101100'])
F('x-a-twos-read', 'A', 2, ['二補碼'], '8 位二補碼 `11111010` 代表哪一個十進制數？', '最高位為 1，所以是負數：250 − 256 = −6。', 'Which denary number does the 8-bit two\'s complement value `11111010` stand for?', 'The top bit is 1, so it is negative: 250 − 256 = −6.', ['-6', '−6'])
M('x-a-twos-range', 'A', 1, ['二補碼'], '8 位二補碼可表示的整數範圍是：', ['0 至 255', '−127 至 127', '−128 至 127', '−255 至 255'],
  '8 位共有 256 個組合：−128（`10000000`）至 127（`01111111`）。', 'The range of integers that 8-bit two\'s complement can hold is:', ['0 to 255', '−127 to 127', '−128 to 127', '−255 to 255'],
  '8 bits give 256 patterns: −128 (`10000000`) to 127 (`01111111`).', 2)
M('x-a-image-size', 'A', 2, ['數據表示', '圖像'], '一幅 800 × 600 像素、24 位色彩深度的未壓縮圖像，檔案大小約為：', ['480 000 字節', '1 440 000 字節', '1 920 000 字節', '11 520 000 字節'],
  '800 × 600 × 24 位 = 11 520 000 位 = 1 440 000 字節（每字節 8 位）。', 'An uncompressed 800 × 600 pixel image with 24-bit colour depth takes about:', ['480 000 bytes', '1 440 000 bytes', '1 920 000 bytes', '11 520 000 bytes'],
  '800 × 600 × 24 bits = 11 520 000 bits = 1 440 000 bytes (8 bits per byte).', 1)
M('x-a-sound-size', 'A', 3, ['數據表示', '聲音'], '一段 30 秒、取樣率 44 100 Hz、16 位、單聲道的未壓縮錄音，大小約為：', ['1 323 000 字節', '2 646 000 字節', '5 292 000 字節', '21 168 000 字節'],
  '30 × 44 100 × 16 位 = 21 168 000 位 = 2 646 000 字節。立體聲才會加倍。', 'An uncompressed 30-second mono recording at 44 100 Hz with 16-bit samples takes about:', ['1 323 000 bytes', '2 646 000 bytes', '5 292 000 bytes', '21 168 000 bytes'],
  '30 × 44 100 × 16 bits = 21 168 000 bits = 2 646 000 bytes. Stereo would double it.', 1)
M('x-a-unicode', 'A', 1, ['字符編碼'], '以下哪一項是使用 Unicode 而非 ASCII 儲存中文文字的主要原因？', ['Unicode 檔案一定較小', 'ASCII 只有 128 個字符，不能表示中文字', 'ASCII 只可用於英文大寫字母', 'Unicode 不需要記憶體'],
  '標準 ASCII 只有 7 位、128 個字符；Unicode 可為世界各地的文字（包括中文）編碼。', 'What is the main reason to store Chinese text in Unicode rather than ASCII?', ['Unicode files are always smaller', 'ASCII has only 128 characters and cannot represent Chinese', 'ASCII works only for capital English letters', 'Unicode needs no memory'],
  'Standard ASCII is 7-bit with 128 characters; Unicode encodes scripts from around the world, Chinese included.', 1)
M('x-a-range-check', 'A', 1, ['數據驗證'], '系統只接受 12 至 20 之間的學生年齡。這是哪一種數據驗證？', ['存在檢查', '範圍檢查', '格式檢查', '長度檢查'],
  '檢查數值是否在上下限之內，就是範圍檢查。', 'A system accepts student ages from 12 to 20 only. Which validation check is this?', ['Presence check', 'Range check', 'Format check', 'Length check'],
  'Checking that a value lies between a lower and an upper limit is a range check.', 1)
M('x-a-check-digit', 'A', 1, ['數據驗證', '校驗位'], '在學生編號末端加上校驗位（check digit），主要目的是：', ['加密學生編號', '偵測輸入時的抄寫錯誤', '令編號更容易記憶', '壓縮數據'],
  '校驗位由其他數字計算出來；輸入時若打錯或調換數字，重新計算的結果便會不符。', 'A check digit is added to the end of a student number mainly to:', ['encrypt the number', 'detect copying mistakes when it is typed in', 'make the number easier to remember', 'compress the data'],
  'The check digit is worked out from the other digits; a mistyped or swapped digit makes the recalculated value disagree.', 1)
YN('x-a-double-entry', 'A', 2, ['數據核實'], '把同一份數據輸入兩次，再由電腦比較兩次是否相同。這屬於數據**核實（verification）**嗎？',
   '雙重輸入是核實：確保數據與原本來源一致。驗證（validation）則是檢查數據是否合理，例如範圍檢查。',
   'Typing the same data in twice and letting the computer compare the two copies: is this data **verification**?',
   'Double entry is verification: it checks the data matches the source. Validation checks that data is reasonable, such as a range check.', True)
YN('x-a-jpeg-lossy', 'A', 1, ['壓縮'], 'JPEG 圖像格式通常使用**有損**壓縮嗎？', 'JPEG 會捨棄部分人眼不易察覺的細節，以換取較小的檔案，屬有損壓縮。',
   'Does the JPEG image format normally use **lossy** compression?', 'JPEG throws away detail the eye hardly notices to get smaller files, so it is lossy.', True)
M('x-a-abs-ref', 'A', 1, ['試算表', '絕對參照'], '儲存格 C2 的公式是 `=B2*$E$1`。把它複製到 C3 後，C3 的公式是：', ['`=B2*$E$1`', '`=B3*$E$1`', '`=B3*$E$2`', '`=C3*$E$1`'],
  '相對參照 B2 向下移一行變成 B3；有 $ 號的絕對參照 $E$1 保持不變。', 'Cell C2 holds `=B2*$E$1`. After copying it to C3, the formula in C3 is:', ['`=B2*$E$1`', '`=B3*$E$1`', '`=B3*$E$2`', '`=C3*$E$1`'],
  'The relative reference B2 moves down one row to B3; the absolute reference $E$1 stays fixed.', 1)
M('x-a-countif', 'A', 2, ['試算表', '函數'], '要計算 A1:A30 中**大於 50** 的儲存格數目，應使用：', ['`=COUNT(A1:A30)`', '`=SUM(A1:A30>50)`', '`=COUNTIF(A1:A30,">50")`', '`=IF(A1:A30>50,1,0)`'],
  'COUNTIF 按條件計算符合的儲存格數目。COUNT 只計算數值儲存格的總數。', 'To count the cells in A1:A30 that are **greater than 50**, use:', ['`=COUNT(A1:A30)`', '`=SUM(A1:A30>50)`', '`=COUNTIF(A1:A30,">50")`', '`=IF(A1:A30>50,1,0)`'],
  'COUNTIF counts the cells that meet a condition. COUNT just counts every numeric cell.', 2)
F('x-a-parity', 'A', 2, ['同位位元'], '使用**偶**同位（even parity）。7 位數據 `1011001` 的同位位元應該是 0 還是 1？', '數據中有 4 個 1，已經是偶數，所以同位位元是 0。',
  'Using **even** parity, what should the parity bit be for the 7-bit data `1011001`: 0 or 1?', 'The data already has four 1s, an even number, so the parity bit is 0.', ['0'])

# ---------------------------------------------------------------- B  Computer system fundamentals
YN('x-b-ram-volatile', 'B', 1, ['記憶體'], 'RAM 是**揮發性**記憶體嗎？（即關機後內容會消失）', 'RAM 的內容在斷電後便會消失，所以是揮發性記憶體；ROM 則不會。',
   'Is RAM **volatile** memory (its contents are lost when the power goes off)?', 'RAM loses its contents when power is cut, so it is volatile; ROM keeps its contents.', True)
M('x-b-rom', 'B', 1, ['記憶體', 'ROM'], 'ROM 通常用來儲存：', ['正在編輯的文件', '開機時執行的啟動程式（韌體）', '網頁瀏覽紀錄', '虛擬記憶體'],
  'ROM 的內容不會因斷電消失，適合存放開機時需要的韌體，例如 BIOS／UEFI。', 'ROM is normally used to store:', ['the document being edited', 'the start-up program run at boot (firmware)', 'web browsing history', 'virtual memory'],
  'ROM keeps its contents without power, so it suits the firmware needed at start-up, such as the BIOS/UEFI.', 1)
M('x-b-cache', 'B', 1, ['記憶體', '快取'], 'CPU 快取記憶體（cache）的主要作用是：', ['永久儲存檔案', '減少 CPU 讀取常用數據及指令所需的時間', '增加硬碟容量', '連接網絡'],
  '快取比 RAM 快得多，存放 CPU 常用的數據和指令，減少等待時間。', 'The main purpose of CPU cache memory is to:', ['store files permanently', 'cut the time the CPU takes to fetch frequently used data and instructions', 'add disk space', 'connect to the network'],
  'Cache is much faster than RAM and holds the data and instructions the CPU uses most, so it waits less.', 1)
M('x-b-pc', 'B', 1, ['CPU', '暫存器'], '哪一個暫存器存放**下一條**要執行的指令的地址？', ['程式計數器（PC）', '累加器（ACC）', '記憶體數據暫存器（MDR）', '指令暫存器（IR）'],
  '程式計數器存放下一條指令的地址，每次提取後便會更新。', 'Which register holds the address of the **next** instruction to run?', ['Program counter (PC)', 'Accumulator (ACC)', 'Memory data register (MDR)', 'Instruction register (IR)'],
  'The program counter holds the address of the next instruction and is updated after each fetch.', 0)
M('x-b-mar', 'B', 2, ['CPU', '暫存器'], 'CPU 要讀取記憶體中某個位置時，該位置的**地址**先放在：', ['MDR', 'MAR', 'ACC', 'ALU'],
  '記憶體地址暫存器（MAR）存放要存取的地址；讀出的內容則放進 MDR。', 'When the CPU reads a memory location, the **address** of that location is first placed in the:', ['MDR', 'MAR', 'ACC', 'ALU'],
  'The memory address register (MAR) holds the address to access; the data read goes into the MDR.', 1)
M('x-b-cycle', 'B', 1, ['CPU', '機器週期'], 'CPU 處理每一條指令的正確次序是：', ['解碼 → 提取 → 執行', '提取 → 解碼 → 執行', '執行 → 提取 → 解碼', '提取 → 執行 → 解碼'],
  '機器週期：先從記憶體提取指令，再解碼，然後執行。', 'The correct order in which the CPU handles each instruction is:', ['decode → fetch → execute', 'fetch → decode → execute', 'execute → fetch → decode', 'fetch → execute → decode'],
  'The machine cycle fetches an instruction from memory, decodes it, then executes it.', 1)
M('x-b-ssd', 'B', 1, ['儲存裝置'], '與傳統硬碟（HDD）相比，固態硬碟（SSD）的優點是：', ['每 GB 價格一定較低', '存取速度較快，而且沒有活動部件', '容量一定較大', '不需要電力'],
  'SSD 使用快閃記憶體，沒有轉動的磁碟和讀寫頭，所以較快、較耐震。', 'Compared with a hard disk drive (HDD), a solid-state drive (SSD):', ['is always cheaper per GB', 'is faster and has no moving parts', 'always holds more', 'needs no power'],
  'An SSD uses flash memory with no spinning disk or moving head, so it is faster and handles knocks better.', 1)
F('x-b-gb-mb', 'B', 1, ['儲存單位'], '以 1 GB = 1024 MB 計算，500 GB 等於多少 MB？', '500 × 1024 = 512 000 MB。', 'Taking 1 GB = 1024 MB, how many MB is 500 GB?', '500 × 1024 = 512 000 MB.', ['512000', '512 000', '512,000'])
YN('x-b-os-memory', 'B', 1, ['作業系統'], '分配記憶體給正在執行的程式，是作業系統的功能嗎？', '作業系統負責管理記憶體、處理器時間、檔案和輸入輸出裝置。',
   'Is giving memory to running programs a job of the operating system?', 'The operating system manages memory, processor time, files and input/output devices.', True)
M('x-b-utility', 'B', 1, ['系統軟件'], '磁碟重組工具（disk defragmenter）屬於：', ['應用軟件', '公用程式（utility program）', '程式語言翻譯器', '韌體'],
  '公用程式負責維護電腦系統，例如重組磁碟、防毒、備份。', 'A disk defragmenter is:', ['application software', 'a utility program', 'a language translator', 'firmware'],
  'Utility programs help maintain the system, for example defragmenting, virus scanning and backup.', 1)
M('x-b-clock', 'B', 1, ['CPU', '時脈'], 'CPU 時脈速度為 3.2 GHz，意思是：', ['每秒處理 3.2 個程式', '每秒 32 億個時脈週期', '可存放 3.2 GB 數據', '每秒傳送 3.2 Gb 數據'],
  '1 GHz = 10⁹ Hz，所以 3.2 GHz 即每秒 32 億個週期。', 'A CPU clock speed of 3.2 GHz means:', ['3.2 programs per second', '3.2 billion clock cycles per second', 'it can hold 3.2 GB of data', 'it sends 3.2 Gb of data per second'],
  '1 GHz = 10⁹ Hz, so 3.2 GHz is 3.2 billion cycles per second.', 1)
YN('x-b-cores', 'B', 2, ['CPU', '多核心'], '把 CPU 核心數目加倍，**一定**會令每個程式的速度加倍嗎？', '只有能分拆成並行工作的程式才會受惠；很多程式只用一個核心，速度不會加倍。',
   'Does doubling the number of CPU cores **always** double the speed of every program?', 'Only programs that can split their work in parallel benefit; many use a single core and do not get twice as fast.', False)
M('x-b-vm', 'B', 2, ['記憶體', '虛擬記憶體'], 'RAM 不足時，作業系統把部分硬碟空間當作記憶體使用。這稱為：', ['快取記憶體', '虛擬記憶體', 'ROM', '暫存器'],
  '虛擬記憶體以儲存裝置暫存 RAM 中的數據，但速度比 RAM 慢得多。', 'When RAM runs short, the operating system uses part of the disk as memory. This is called:', ['cache memory', 'virtual memory', 'ROM', 'a register'],
  'Virtual memory keeps some of RAM\'s data on storage, but it is much slower than RAM.', 1)
M('x-b-dpi', 'B', 1, ['輸出裝置'], '打印機的解像度通常以甚麼單位表示？', ['bps', 'dpi', 'Hz', 'rpm'],
  'dpi（dots per inch）是每英寸的點數，數值越高越精細。', 'Printer resolution is usually measured in:', ['bps', 'dpi', 'Hz', 'rpm'],
  'dpi (dots per inch): the higher the number, the finer the print.', 1)
M('x-b-pos', 'B', 1, ['輸入裝置'], '超市收銀處用來快速讀取貨品資料的輸入裝置是：', ['繪圖機', '條碼閱讀器', '投影機', '揚聲器'],
  '條碼閱讀器讀取貨品條碼，再由系統查出名稱和價錢。', 'Which input device does a supermarket checkout use to read product details quickly?', ['Plotter', 'Barcode reader', 'Projector', 'Speaker'],
  'The barcode reader reads the product code and the system looks up the name and price.', 1)

# ---------------------------------------------------------------- C  Internet
M('x-c-dns', 'C', 1, ['DNS'], 'DNS 伺服器的主要功能是：', ['把網域名稱轉換為 IP 地址', '為電腦分配 IP 地址', '傳送電郵', '加密網頁'],
  'DNS 把 `www.example.hk` 這類名稱解析為 IP 地址。自動分配 IP 地址的是 DHCP。', 'The main job of a DNS server is to:', ['turn domain names into IP addresses', 'give computers IP addresses', 'send email', 'encrypt web pages'],
  'DNS resolves names such as `www.example.hk` to IP addresses. DHCP is what hands out IP addresses.', 0)
F('x-c-ipv4-bits', 'C', 1, ['IP 地址'], '一個 IPv4 地址有多少位？', 'IPv4 地址有 32 位，通常寫成 4 個 0–255 的數字。', 'How many bits are in an IPv4 address?', 'An IPv4 address has 32 bits, usually written as four numbers from 0 to 255.', ['32'])
F('x-c-ipv6-bits', 'C', 1, ['IP 地址'], '一個 IPv6 地址有多少位？', 'IPv6 地址有 128 位，可提供遠多於 IPv4 的地址。', 'How many bits are in an IPv6 address?', 'An IPv6 address has 128 bits, giving far more addresses than IPv4.', ['128'])
YN('x-c-private-4', 'C', 2, ['IP 地址', '私人地址'], '`172.20.5.1` 是**私人** IP 地址嗎？', '172.16.0.0 至 172.31.255.255 是私人範圍，172.20.5.1 在其中。',
   'Is `172.20.5.1` a **private** IP address?', '172.16.0.0 to 172.31.255.255 is a private range, and 172.20.5.1 is inside it.', True)
YN('x-c-private-5', 'C', 1, ['IP 地址', '私人地址'], '`8.8.8.8` 是**私人** IP 地址嗎？', '8.8.8.8 不在任何私人範圍內，是互聯網上的公用地址。',
   'Is `8.8.8.8` a **private** IP address?', '8.8.8.8 is in no private range; it is a public address on the internet.', False)
F('x-c-hosts-24', 'C', 2, ['子網'], '子網 `192.168.5.0/24` 最多可分配給多少部主機？', '/24 有 8 位主機部分，共 256 個地址，減去網絡地址和廣播地址，剩 254 個。',
  'How many hosts can be given addresses in the subnet `192.168.5.0/24`?', 'A /24 has 8 host bits, 256 addresses; minus the network and broadcast addresses leaves 254.', ['254'])
F('x-c-https-port', 'C', 1, ['協定', '埠號'], 'HTTPS 預設使用哪一個埠號？', 'HTTP 預設為 80，HTTPS 預設為 443。', 'Which port does HTTPS use by default?', 'HTTP uses 80 by default and HTTPS uses 443.', ['443'])
M('x-c-smtp', 'C', 1, ['協定', '電郵'], '電郵程式**發送**電郵到郵件伺服器時使用的協定是：', ['SMTP', 'POP3', 'IMAP', 'FTP'],
  'SMTP 用於發送電郵；POP3 和 IMAP 用於從伺服器取回電郵。', 'Which protocol does an email program use to **send** mail to the mail server?', ['SMTP', 'POP3', 'IMAP', 'FTP'],
  'SMTP sends mail; POP3 and IMAP fetch mail from the server.', 0)
M('x-c-dhcp', 'C', 1, ['協定', 'DHCP'], 'DHCP 伺服器的作用是：', ['自動為裝置分配 IP 地址等網絡設定', '把網域名稱轉為 IP 地址', '阻擋病毒', '儲存網頁'],
  'DHCP 自動分配 IP 地址、子網遮罩、預設閘道等設定，省卻人手設定。', 'A DHCP server:', ['automatically gives devices an IP address and other network settings', 'turns domain names into IP addresses', 'blocks viruses', 'stores web pages'],
  'DHCP hands out the IP address, subnet mask, default gateway and so on, so no one has to set them by hand.', 0)
M('x-c-router', 'C', 1, ['網絡裝置'], '在**不同網絡**之間轉發數據包的裝置是：', ['集線器', '交換器', '路由器', '數據機'],
  '路由器根據 IP 地址在不同網絡之間選擇路徑；交換器只在同一個網絡內轉發。', 'Which device forwards packets **between different networks**?', ['Hub', 'Switch', 'Router', 'Modem'],
  'A router picks paths between networks by IP address; a switch forwards only inside one network.', 2)
F('x-c-download', 'C', 2, ['頻寬'], '以 8 Mbps 下載一個 60 MB 的檔案（1 MB = 8 Mb，不計其他開銷），需要多少秒？', '60 MB = 480 Mb，480 ÷ 8 = 60 秒。',
  'How many seconds does it take to download a 60 MB file at 8 Mbps (1 MB = 8 Mb, ignore overheads)?', '60 MB = 480 Mb, and 480 ÷ 8 = 60 seconds.', ['60'])
M('x-c-phishing', 'C', 1, ['網絡保安'], '以下哪一項最可能是**網絡釣魚（phishing）**？', ['軟件自動更新', '電郵聲稱帳戶出問題，要求你點擊連結輸入密碼', '防火牆阻擋不明連線', '瀏覽器顯示鎖頭圖示'],
  '網絡釣魚冒充可信機構，誘騙用戶交出密碼或個人資料。', 'Which of these is most likely **phishing**?', ['Software updating itself', 'An email saying your account has a problem and asking you to click a link and enter your password', 'A firewall blocking an unknown connection', 'The browser showing a padlock'],
  'Phishing pretends to be a trusted organisation to trick people into giving away passwords or personal data.', 1)
M('x-c-firewall', 'C', 1, ['網絡保安'], '防火牆的主要功能是：', ['按規則容許或阻擋網絡流量', '加快網絡速度', '自動備份檔案', '刪除電腦病毒'],
  '防火牆根據規則檢查進出的流量，阻擋未經授權的連線。', 'The main job of a firewall is to:', ['allow or block network traffic by rules', 'speed up the network', 'back up files automatically', 'delete computer viruses'],
  'A firewall checks traffic in and out against rules and blocks unauthorised connections.', 0)
M('x-c-symmetric', 'C', 2, ['加密'], '在**對稱加密**中：', ['加密和解密使用同一條密鑰', '加密用公鑰，解密用私鑰', '不需要密鑰', '只可加密文字'],
  '對稱加密雙方共用同一密鑰；非對稱加密則使用公鑰和私鑰一對。', 'In **symmetric encryption**:', ['the same key encrypts and decrypts', 'the public key encrypts and the private key decrypts', 'no key is needed', 'only text can be encrypted'],
  'Symmetric encryption shares one key; asymmetric encryption uses a public/private key pair.', 0)
YN('x-c-public-key', 'C', 2, ['加密'], '用 Bob 的**公鑰**加密的訊息，可以用 Bob 的**私鑰**解密嗎？', '公鑰加密的內容只有對應的私鑰才能解開，所以只有 Bob 能讀取。',
   'Can a message encrypted with Bob\'s **public** key be decrypted with Bob\'s **private** key?', 'Only the matching private key can open what the public key encrypted, so only Bob can read it.', True)
M('x-c-url', 'C', 1, ['URL'], '在 `https://www.example.edu.hk/news/index.html` 中，網域名稱是：', ['`https`', '`www.example.edu.hk`', '`/news/index.html`', '`index.html`'],
  '`https` 是協定，`www.example.edu.hk` 是網域名稱，其後是路徑和檔案名稱。', 'In `https://www.example.edu.hk/news/index.html`, the domain name is:', ['`https`', '`www.example.edu.hk`', '`/news/index.html`', '`index.html`'],
  '`https` is the protocol, `www.example.edu.hk` is the domain name, and the rest is the path and file name.', 1)
M('x-c-2fa', 'C', 1, ['網絡保安', '雙重認證'], '以下哪一項是**雙重認證**（two-factor authentication）？', ['輸入兩次相同密碼', '輸入密碼後，再輸入手機收到的一次性驗證碼', '使用較長的密碼', '每月更改密碼'],
  '雙重認證結合兩類不同的憑證，例如「你知道的」密碼和「你擁有的」手機。', 'Which of these is **two-factor authentication**?', ['Typing the same password twice', 'Entering a password and then a one-time code sent to your phone', 'Using a longer password', 'Changing the password every month'],
  'Two-factor authentication combines two kinds of proof, such as something you know (a password) and something you have (a phone).', 1)

# ---------------------------------------------------------------- D  Computational thinking and programming
F('x-d-trace-while', 'D', 1, ['追蹤', '迴圈'], '執行以下偽代碼後，輸出是甚麼？' + code('n ← 1\ncount ← 0\n當 n < 100 執行\n    n ← n * 3\n    count ← count + 1\n輸出 count'),
  'n 依次變成 3、9、27、81、243，共 5 次；243 不少於 100，迴圈結束。', 'What is the output of the pseudocode below?' + code('n ← 1\ncount ← 0\nwhile n < 100 do\n    n ← n * 3\n    count ← count + 1\noutput count'),
  'n becomes 3, 9, 27, 81, 243: five times. 243 is not below 100, so the loop stops.', ['5'])
F('x-d-trace-max', 'D', 1, ['追蹤', '陣列'], '陣列 A 的內容是 `[4, 9, 2, 7, 5]`（A[1] = 4）。執行以下偽代碼後，輸出是甚麼？' + code('max ← A[1]\n設 i 由 2 至 5 執行\n    如果 A[i] > max 則\n        max ← A[i]\n輸出 max'),
  '這段程式找出最大值：9。', 'Array A holds `[4, 9, 2, 7, 5]` (A[1] = 4). What is the output of the pseudocode below?' + code('max ← A[1]\nfor i from 2 to 5 do\n    if A[i] > max then\n        max ← A[i]\noutput max'),
  'The code finds the largest value: 9.', ['9'])
F('x-d-trace-swap', 'D', 2, ['追蹤', '變數'], '執行以下偽代碼後，x 的值是多少？' + code('x ← 4\ny ← 9\nx ← x + y\ny ← x - y\nx ← x - y'),
  'x = 13，y = 13 − 9 = 4，x = 13 − 4 = 9。這是不用暫存變數交換兩個值的方法。', 'What is the value of x after the pseudocode below runs?' + code('x ← 4\ny ← 9\nx ← x + y\ny ← x - y\nx ← x - y'),
  'x = 13, then y = 13 − 9 = 4, then x = 13 − 4 = 9. This swaps two values without a temporary variable.', ['9'])
F('x-d-mod', 'D', 1, ['運算子'], '`17 MOD 5` 的結果是多少？', 'MOD 取除法的餘數：17 = 3 × 5 + 2。', 'What is `17 MOD 5`?', 'MOD gives the remainder: 17 = 3 × 5 + 2.', ['2'])
F('x-d-div', 'D', 1, ['運算子'], '`17 DIV 5` 的結果是多少？', 'DIV 取整數商：17 ÷ 5 = 3 餘 2。', 'What is `17 DIV 5`?', 'DIV gives the whole-number quotient: 17 ÷ 5 = 3 remainder 2.', ['3'])
M('x-d-datatype', 'D', 1, ['數據類型'], '學生編號的格式是 `S0123`。最適合儲存它的數據類型是：', ['整數', '實數', '字串', '布林'],
  '編號含英文字母和前置的 0，而且不會用來計算，所以用字串。', 'Student IDs look like `S0123`. The most suitable data type is:', ['integer', 'real', 'string', 'Boolean'],
  'The ID has a letter and a leading zero and is never used in arithmetic, so it is a string.', 2)
YN('x-d-bool-or', 'D', 1, ['布林邏輯'], '已知 `x = 7`。`(x > 5) OR (x < 3)` 的結果是？', 'x > 5 為 TRUE，OR 只要一邊為 TRUE 結果便是 TRUE。',
   'Given `x = 7`, what is `(x > 5) OR (x < 3)`?', 'x > 5 is TRUE, and OR is TRUE when either side is TRUE.', True, tf=True)
YN('x-d-bool-not', 'D', 2, ['布林邏輯'], '已知 `x = 7`。`NOT (x = 7) AND (x > 0)` 的結果是？', 'x = 7 為 TRUE，NOT 之後為 FALSE；FALSE AND 任何值都是 FALSE。',
   'Given `x = 7`, what is `NOT (x = 7) AND (x > 0)`?', 'x = 7 is TRUE, so NOT gives FALSE; FALSE AND anything is FALSE.', False, tf=True)
F('x-d-linear-worst', 'D', 1, ['搜尋'], '在 50 個項目中進行線性搜尋，最壞情況下要比較多少次？', '最壞情況是目標在最後或不存在，要逐一比較全部 50 個。',
  'In a linear search of 50 items, how many comparisons are needed in the worst case?', 'In the worst case the target is last or missing, so all 50 items are compared.', ['50'])
M('x-d-binary-pre', 'D', 1, ['搜尋'], '使用二分搜尋前，數據必須：', ['已經排序', '少於 100 項', '全部是整數', '沒有重複'],
  '二分搜尋每次與中間項比較並捨棄一半，只在已排序的數據上才有效。', 'Before a binary search, the data must be:', ['sorted', 'fewer than 100 items', 'all integers', 'free of duplicates'],
  'Binary search compares with the middle item and drops half each time, which only works on sorted data.', 0)
F('x-d-binary-max', 'D', 3, ['搜尋'], '在 31 個已排序項目中進行二分搜尋，最多需要比較多少次？', '每次比較後剩下的項目數：31 → 15 → 7 → 3 → 1，最多 5 次（2⁵ − 1 = 31）。',
  'In a binary search of 31 sorted items, what is the largest number of comparisons needed?', 'Items left after each comparison: 31 → 15 → 7 → 3 → 1, so at most 5 (2⁵ − 1 = 31).', ['5'])
M('x-d-bubble', 'D', 2, ['排序'], '以泡沫排序把 `[5, 1, 4, 2, 8]` 按遞升次序排列。完成**第一輪**後的結果是：', ['`[1, 4, 2, 5, 8]`', '`[1, 2, 4, 5, 8]`', '`[1, 5, 4, 2, 8]`', '`[5, 1, 4, 2, 8]`'],
  '第一輪逐對比較並交換：最大的 8 已在最後，5 被推到 8 之前，得 `[1, 4, 2, 5, 8]`。', 'A bubble sort puts `[5, 1, 4, 2, 8]` in ascending order. After the **first pass** the list is:', ['`[1, 4, 2, 5, 8]`', '`[1, 2, 4, 5, 8]`', '`[1, 5, 4, 2, 8]`', '`[5, 1, 4, 2, 8]`'],
  'The first pass compares and swaps pairs: 8 is already last, and 5 is pushed up to just before it, giving `[1, 4, 2, 5, 8]`.', 0)
F('x-d-nested-count', 'D', 2, ['追蹤', '巢狀迴圈'], '以下偽代碼一共輸出多少個 `*`？' + code('設 i 由 1 至 4 執行\n    設 j 由 i 至 4 執行\n        輸出 "*"'),
  'i = 1 時 4 個，i = 2 時 3 個，i = 3 時 2 個，i = 4 時 1 個：共 10 個。', 'How many `*` does the pseudocode below output?' + code('for i from 1 to 4 do\n    for j from i to 4 do\n        output "*"'),
  'Four when i = 1, three when i = 2, two when i = 3 and one when i = 4: 10 in all.', ['10'])
M('x-d-flowchart', 'D', 1, ['流程圖'], '流程圖中的**菱形**符號代表：', ['開始或結束', '輸入或輸出', '判斷（決策）', '處理步驟'],
  '菱形表示判斷，會按條件分出「是」和「否」兩條路徑。', 'In a flowchart, a **diamond** stands for:', ['start or end', 'input or output', 'a decision', 'a process step'],
  'A diamond is a decision, splitting into "yes" and "no" paths.', 2)
M('x-d-logic-error', 'D', 1, ['錯誤類型'], '程式可以執行，但計算結果錯誤。這屬於：', ['語法錯誤', '邏輯錯誤', '執行時錯誤', '編譯錯誤'],
  '邏輯錯誤不會令程式停止，但結果與預期不同，例如把 + 寫成 −。', 'A program runs but gives the wrong result. This is:', ['a syntax error', 'a logic error', 'a run-time error', 'a compile error'],
  'A logic error does not stop the program but gives the wrong answer, such as writing − instead of +.', 1)
M('x-d-boundary', 'D', 2, ['測試'], '程式只接受 1 至 100 的整數。以下哪一組是最合適的**邊界**測試數據？', ['`50, 60, 70`', '`0, 1, 100, 101`', '`-5, 200`', '`1.5, 2.5`'],
  '邊界測試選取剛好在界限上和剛超出界限的值：0、1、100、101。', 'A program accepts whole numbers from 1 to 100. Which is the best set of **boundary** test data?', ['`50, 60, 70`', '`0, 1, 100, 101`', '`-5, 200`', '`1.5, 2.5`'],
  'Boundary tests use values right on the limits and just outside them: 0, 1, 100 and 101.', 1)
F('x-d-reverse', 'D', 2, ['追蹤', '字串'], '執行以下偽代碼後，輸出是甚麼？（s[1] 是第一個字元）' + code('s ← "ICTDSE"\nr ← ""\n設 i 由 長度(s) 遞減至 1 執行\n    r ← r + s[i]\n輸出 r'),
  '由最後一個字元開始逐個接上，把字串倒轉：ESDTCI。', 'What is the output of the pseudocode below? (s[1] is the first character)' + code('s ← "ICTDSE"\nr ← ""\nfor i from length(s) down to 1 do\n    r ← r + s[i]\noutput r'),
  'Joining the characters from the last one back reverses the string: ESDTCI.', ['ESDTCI', 'esdtci'])
YN('x-d-modules', 'D', 1, ['模組化'], '把大型程式分拆成多個子程式（模組），會令程式較容易測試和維護嗎？', '每個模組可以獨立編寫、測試和重用，出錯時也較易找出問題。',
   'Does breaking a large program into sub-programs (modules) make it easier to test and maintain?', 'Each module can be written, tested and reused on its own, and faults are easier to find.', True)

# ---------------------------------------------------------------- E  Social implications
M('x-e-copyright-video', 'E', 1, ['版權'], '學生把一首流行曲用作校園短片的配樂，並上載到公開網站，但未有取得授權。這最可能：', ['完全合法，因為是學生作品', '侵犯該歌曲的版權', '違反《個人資料（私隱）條例》', '只違反學校校規'],
  '公開發布含受版權保護音樂的作品，需要版權持有人授權，除非屬法例容許的例外情況。', 'A student uses a pop song as background music for a school video and uploads it to a public site without permission. This most likely:', ['is fully legal because it is student work', 'infringes the song\'s copyright', 'breaks the Personal Data (Privacy) Ordinance', 'only breaks school rules'],
  'Publishing a work with copyright music needs the owner\'s permission unless a legal exception applies.', 1)
M('x-e-cc-by-nc', 'E', 2, ['版權', '創用 CC'], '一幅相片採用 **CC BY-NC** 授權。你可以：', ['任意用作商業廣告', '註明作者後作非商業用途', '聲稱是自己的作品', '完全不能使用'],
  'BY 要求註明作者，NC 表示只限非商業用途。', 'A photo is licensed **CC BY-NC**. You may:', ['use it freely in a paid advert', 'use it for non-commercial purposes if you credit the author', 'claim it as your own', 'not use it at all'],
  'BY means you must credit the author; NC means non-commercial use only.', 1)
YN('x-e-open-source', 'E', 1, ['開源軟件'], '開源軟件容許用戶查看其原始碼嗎？', '開源軟件公開原始碼，用戶可按授權條款查看、修改和分發。',
   'Does open-source software let users see its source code?', 'Open-source software publishes its source code, which users can read, change and share under its licence.', True)
M('x-e-rsi', 'E', 1, ['健康'], '長時間使用電腦，以下哪一項最能減低重複性勞損（RSI）的風險？', ['調高屏幕亮度', '使用可調校的椅子和腕墊，並定時休息', '只使用觸控板', '連續工作直至完成'],
  '正確坐姿、合適的設備和定時休息，可減少手腕和頸肩的勞損。', 'For long hours at a computer, which best reduces the risk of repetitive strain injury (RSI)?', ['Turning up screen brightness', 'Using an adjustable chair and wrist rest, and taking regular breaks', 'Only using a touchpad', 'Working without stopping until done'],
  'Good posture, suitable equipment and regular breaks reduce strain on wrists, neck and shoulders.', 1)
M('x-e-digital-divide', 'E', 1, ['數碼鴻溝'], '「數碼鴻溝」是指：', ['電腦之間的網絡連線距離', '能夠和不能夠有效使用資訊科技的人之間的差距', '硬碟空間不足', '不同作業系統之間的差異'],
  '數碼鴻溝來自收入、地區、年齡或技能的差異，令部分人難以獲得資訊科技的好處。', 'The "digital divide" means:', ['the network distance between computers', 'the gap between people who can and cannot use IT effectively', 'running out of disk space', 'differences between operating systems'],
  'Differences in income, location, age or skills leave some people without the benefits of IT.', 1)
M('x-e-dpp3', 'E', 2, ['私隱', '保障資料原則'], '機構收集個人資料作會員登記，之後未經同意便用來推銷其他公司的產品。這違反了哪一項保障資料原則？', ['第 1 原則：收集資料的目的及方式', '第 3 原則：使用資料', '第 4 原則：資料保安', '第 6 原則：查閱及改正'],
  '第 3 原則規定，個人資料只可用於收集時的目的或直接有關的目的，新用途須取得當事人同意。', 'An organisation collects personal data for membership, then uses it to market another company\'s products without consent. Which data protection principle does this break?', ['DPP1: purpose and manner of collection', 'DPP3: use of data', 'DPP4: data security', 'DPP6: access and correction'],
  'DPP3 says personal data may only be used for the purpose it was collected for (or a directly related one); a new use needs consent.', 1)
YN('x-e-dpp6', 'E', 1, ['私隱'], '根據《個人資料（私隱）條例》，市民可以要求機構提供其持有的、關於該市民的個人資料副本嗎？', '這是「查閱資料要求」，屬第 6 原則：當事人有權查閱及改正自己的個人資料。',
   'Under the Personal Data (Privacy) Ordinance, can a person ask an organisation for a copy of the personal data it holds about them?', 'This is a data access request under DPP6: people have the right to see and correct their own personal data.', True)
M('x-e-ai-bias', 'E', 2, ['人工智能', '倫理'], '一個用於篩選求職者的人工智能模型，只用了過去主要聘請男性的數據來訓練。最可能出現的問題是：', ['模型運行速度太慢', '模型對女性求職者產生偏見', '模型無法處理文字', '模型會洩漏密碼'],
  '訓練數據本身有偏差，模型便會學到並延續這些偏見。', 'An AI model for screening job applicants is trained only on past data where mostly men were hired. The most likely problem is:', ['the model runs too slowly', 'the model is biased against women applicants', 'the model cannot handle text', 'the model leaks passwords'],
  'If the training data is biased, the model learns the bias and carries it on.', 1)
M('x-e-deepfake', 'E', 1, ['人工智能', '假資訊'], '「深偽」（deepfake）影片帶來的主要風險是：', ['佔用太多儲存空間', '令人誤信偽造的言行，散播假資訊', '令電腦感染病毒', '影片無法播放'],
  '深偽技術可以偽造逼真的人像和聲音，用來誤導公眾或損害他人聲譽。', 'The main risk of "deepfake" videos is that they:', ['take up too much storage', 'make people believe faked words or actions, spreading misinformation', 'infect computers with viruses', 'cannot be played'],
  'Deepfakes fake realistic faces and voices that can mislead the public or harm someone\'s reputation.', 1)
M('x-e-ewaste', 'E', 1, ['環境', '電子廢物'], '處理舊電腦最環保的做法是：', ['放入一般垃圾桶', '交給認可的電子廢物回收計劃', '在空地焚燒', '埋在花園'],
  '電子廢物含有重金屬等有害物質，應交由認可回收商處理，並先清除數據。', 'The most environmentally friendly way to deal with an old computer is to:', ['put it in the general rubbish', 'hand it to an approved e-waste recycling scheme', 'burn it on open ground', 'bury it in the garden'],
  'E-waste contains harmful materials such as heavy metals; use an approved recycler, after wiping the data.', 1)
M('x-e-cyberbully', 'E', 1, ['網絡欺凌'], '同學在社交平台不斷收到侮辱訊息。最恰當的做法是：', ['以同樣的侮辱訊息回應', '保留證據，封鎖對方，並告訴老師或家長', '刪除自己的帳戶便算', '轉發訊息給更多人'],
  '保留證據、封鎖及向可信任的成年人求助，可以有效處理網絡欺凌。', 'A classmate keeps getting insulting messages on social media. The best response is to:', ['reply with the same insults', 'keep evidence, block the sender and tell a teacher or parent', 'just delete their own account', 'forward the messages to more people'],
  'Keeping evidence, blocking and getting help from a trusted adult deal with cyberbullying effectively.', 1)
M('x-e-site-licence', 'E', 1, ['軟件授權'], '學校只購買了**一份**單機版軟件授權，卻想安裝在 30 部電腦上。應該：', ['直接安裝 30 次', '購買足夠的授權或場地授權（site licence）', '安裝一次後複製到其他電腦', '改用破解版'],
  '每部電腦都需要合法授權；場地授權容許在指定地點的多部電腦上使用。', 'A school bought **one** single-user licence for some software but wants it on 30 computers. It should:', ['install it 30 times anyway', 'buy enough licences or a site licence', 'install once and copy it to the others', 'use a cracked version'],
  'Every computer needs a legal licence; a site licence covers many computers at one place.', 1)
YN('x-e-plagiarism', 'E', 1, ['學術誠信'], '從免費網站複製文字到功課中而不註明出處，是可以接受的嗎？', '即使網站免費，不註明出處仍屬抄襲，違反學術誠信。',
   'Is it acceptable to copy text from a free website into your homework without citing it?', 'Even if the site is free, not citing the source is plagiarism and breaks academic honesty.', False)
M('x-e-telecommute', 'E', 1, ['遙距工作'], '對僱員來說，遙距工作（在家工作）的一項好處是：', ['一定獲得加薪', '節省交通時間和開支', '不再需要互聯網', '不用與同事溝通'],
  '在家工作可減少通勤時間和交通費，但也可能令工作與生活界線模糊。', 'One benefit of teleworking (working from home) for an employee is:', ['a guaranteed pay rise', 'saving commuting time and cost', 'no longer needing the internet', 'never talking to colleagues'],
  'Working from home cuts commuting time and cost, though it can blur work and home life.', 1)
M('x-e-tracking-cookie', 'E', 2, ['私隱', 'Cookie'], '第三方追蹤 cookie 最受關注的問題是：', ['令網頁無法顯示', '在不同網站之間追蹤用戶的瀏覽行為，影響私隱', '刪除用戶的檔案', '加快下載速度'],
  '第三方 cookie 可以跨網站記錄瀏覽習慣，用來建立用戶檔案及投放廣告。', 'The main concern about third-party tracking cookies is that they:', ['stop pages from displaying', 'follow users\' browsing across websites, affecting privacy', 'delete users\' files', 'speed up downloads'],
  'Third-party cookies can record browsing habits across sites to build profiles and target ads.', 1)
YN('x-e-genai-facts', 'E', 1, ['人工智能'], '生成式人工智能工具寫出的文字，內容**一定**正確嗎？', '生成式 AI 可能編造看似合理但錯誤的內容，使用前應查證可靠來源。',
   'Is text written by a generative AI tool **always** factually correct?', 'Generative AI can make up plausible but wrong content; check reliable sources before using it.', False)
M('x-e-verify-info', 'E', 1, ['資訊素養'], '在網上看到一則驚人的新聞，轉發前最恰當的做法是：', ['立即轉發，讓更多人知道', '查看多個可靠來源，核實內容', '只看標題便判斷', '相信留言最多的說法'],
  '核實多個可靠來源，可避免散播假資訊。', 'You see shocking news online. Before sharing it, you should:', ['share it at once so more people know', 'check several reliable sources to verify it', 'judge it by the headline', 'believe whatever most comments say'],
  'Checking several reliable sources avoids spreading misinformation.', 1)

# ---------------------------------------------------------------- EA  Databases
STU_ZH = '數據表 `STUDENT(SID, NAME, CLASS, SCORE)` '
STU_EN = 'The table `STUDENT(SID, NAME, CLASS, SCORE)` '
M('x-ea-pk', 'EA', 1, ['主鍵'], '數據表中**主鍵**的作用是：', ['唯一識別每一個記錄', '把數據加密', '排序數據', '連接互聯網'],
  '主鍵的值不可重複，也不可留空，用來唯一識別記錄。', 'The purpose of a **primary key** in a table is to:', ['uniquely identify each record', 'encrypt the data', 'sort the data', 'connect to the internet'],
  'Primary key values cannot repeat or be empty, so each record is uniquely identified.', 0)
M('x-ea-fk', 'EA', 1, ['外鍵'], '**外鍵**是：', ['數據表中最大的欄位', '參照另一個數據表主鍵的欄位', '用來加密的欄位', '一定是數字的欄位'],
  '外鍵連接兩個數據表，其值必須存在於被參照數據表的主鍵中。', 'A **foreign key** is:', ['the largest field in a table', 'a field that refers to the primary key of another table', 'a field used for encryption', 'a field that must be a number'],
  'A foreign key links two tables; its values must exist in the referenced table\'s primary key.', 1)
M('x-ea-select', 'EA', 1, ['SQL'], STU_ZH + '。列出 5A 班中分數**不少於 60** 的學生姓名，應使用：',
  ["`SELECT NAME FROM STUDENT WHERE CLASS = '5A' AND SCORE >= 60`", "`SELECT NAME FROM STUDENT WHERE CLASS = '5A' OR SCORE >= 60`", "`SELECT * FROM STUDENT WHERE SCORE > 60`", "`SELECT NAME FROM STUDENT ORDER BY SCORE`"],
  '兩個條件都要成立，所以用 AND；「不少於」即 >=。', STU_EN + 'is given. Which query lists the names of 5A students who scored **at least 60**?',
  ["`SELECT NAME FROM STUDENT WHERE CLASS = '5A' AND SCORE >= 60`", "`SELECT NAME FROM STUDENT WHERE CLASS = '5A' OR SCORE >= 60`", "`SELECT * FROM STUDENT WHERE SCORE > 60`", "`SELECT NAME FROM STUDENT ORDER BY SCORE`"],
  'Both conditions must hold, so use AND; "at least" means >=.', 0)
M('x-ea-count', 'EA', 1, ['SQL', '聚合函數'], STU_ZH + '。`SELECT COUNT(*) FROM STUDENT WHERE CLASS = \'5B\'` 會傳回：', ['5B 班學生的分數總和', '5B 班的學生人數', '5B 班的最高分', '所有學生的姓名'],
  'COUNT(*) 計算符合條件的記錄數目。', STU_EN + 'is given. `SELECT COUNT(*) FROM STUDENT WHERE CLASS = \'5B\'` returns:', ['the total score of 5B', 'the number of students in 5B', 'the top score in 5B', 'every student\'s name'],
  'COUNT(*) counts the records that meet the condition.', 1)
M('x-ea-order', 'EA', 1, ['SQL', '排序'], '要把查詢結果按分數由**高至低**排列，應加上：', ['`ORDER BY SCORE`', '`ORDER BY SCORE DESC`', '`GROUP BY SCORE`', '`SORT SCORE DOWN`'],
  'ORDER BY 預設遞升（ASC），加 DESC 便是遞降。', 'To list results from the **highest to the lowest** score, add:', ['`ORDER BY SCORE`', '`ORDER BY SCORE DESC`', '`GROUP BY SCORE`', '`SORT SCORE DOWN`'],
  'ORDER BY is ascending by default (ASC); add DESC for descending.', 1)
M('x-ea-groupby', 'EA', 2, ['SQL', 'GROUP BY'], STU_ZH + '。要列出**每班**的平均分，應使用：',
  ['`SELECT CLASS, AVG(SCORE) FROM STUDENT GROUP BY CLASS`', '`SELECT CLASS, AVG(SCORE) FROM STUDENT ORDER BY CLASS`', '`SELECT AVG(SCORE) FROM STUDENT`', '`SELECT CLASS, SUM(SCORE) FROM STUDENT`'],
  'GROUP BY CLASS 把同一班的記錄歸為一組，再計算每組的 AVG。', STU_EN + 'is given. To list the average score of **each class**, use:',
  ['`SELECT CLASS, AVG(SCORE) FROM STUDENT GROUP BY CLASS`', '`SELECT CLASS, AVG(SCORE) FROM STUDENT ORDER BY CLASS`', '`SELECT AVG(SCORE) FROM STUDENT`', '`SELECT CLASS, SUM(SCORE) FROM STUDENT`'],
  'GROUP BY CLASS puts each class\'s records in one group, then AVG works per group.', 0)
M('x-ea-like', 'EA', 2, ['SQL', 'LIKE'], '要找出姓名以 **C** 開頭的學生，WHERE 子句應是：', ["`WHERE NAME = 'C'`", "`WHERE NAME LIKE 'C%'`", "`WHERE NAME LIKE '%C'`", "`WHERE NAME > 'C'`"],
  '% 代表任意長度的字元；`C%` 即以 C 開頭。`%C` 則是以 C 結尾。', 'To find students whose names start with **C**, the WHERE clause is:', ["`WHERE NAME = 'C'`", "`WHERE NAME LIKE 'C%'`", "`WHERE NAME LIKE '%C'`", "`WHERE NAME > 'C'`"],
  '% matches any number of characters; `C%` means starting with C, while `%C` means ending with C.', 1)
ITEM = '```text\nID  CAT  PRICE\n1   A    30\n2   B    45\n3   A    20\n4   C    60\n5   B    15\n```'
F('x-ea-sum', 'EA', 2, ['SQL', '聚合函數'], '數據表 ITEM 的內容如下：\n\n' + ITEM + '\n\n`SELECT SUM(PRICE) FROM ITEM WHERE CAT = \'B\'` 的結果是多少？', 'CAT 為 B 的記錄是 45 和 15，總和是 60。',
  'Table ITEM holds:\n\n' + ITEM + '\n\nWhat does `SELECT SUM(PRICE) FROM ITEM WHERE CAT = \'B\'` return?', 'The CAT B records are 45 and 15, which add up to 60.', ['60'])
M('x-ea-having', 'EA', 3, ['SQL', 'HAVING'], '數據表 ITEM 的內容如下：\n\n' + ITEM + '\n\n`SELECT CAT FROM ITEM GROUP BY CAT HAVING COUNT(*) >= 2` 會列出：', ['只有 A', 'A 和 B', 'A、B 和 C', '只有 C'],
  'A 有 2 個記錄，B 有 2 個，C 只有 1 個；HAVING 保留記錄數不少於 2 的組別：A 和 B。', 'Table ITEM holds:\n\n' + ITEM + '\n\n`SELECT CAT FROM ITEM GROUP BY CAT HAVING COUNT(*) >= 2` lists:', ['A only', 'A and B', 'A, B and C', 'C only'],
  'A has 2 records, B has 2 and C has 1; HAVING keeps the groups with at least 2: A and B.', 1)
M('x-ea-1nf', 'EA', 2, ['正規化'], '以下哪一項違反**第一正規形式（1NF）**？', ['每個記錄都有主鍵', '「電話」欄位存放了「91234567, 62345678」兩個號碼', '使用外鍵連接兩個數據表', '數據表按姓名排序'],
  '1NF 要求每個欄位只存放單一（原子）值；一個欄位放多個電話號碼便違反 1NF。', 'Which of these breaks **first normal form (1NF)**?', ['Every record has a primary key', 'The "phone" field holds two numbers, "91234567, 62345678"', 'A foreign key links two tables', 'The table is sorted by name'],
  '1NF needs every field to hold a single (atomic) value; two phone numbers in one field breaks it.', 1)
M('x-ea-redundancy', 'EA', 1, ['數據冗餘'], '數據冗餘（同一資料重複儲存在多處）最可能導致：', ['數據不一致', '查詢一定更快', '不需要主鍵', '數據自動加密'],
  '更新時若只改了其中一處，不同副本便會不一致。', 'Data redundancy (the same data stored in many places) most likely leads to:', ['inconsistent data', 'queries that are always faster', 'no need for a primary key', 'data being encrypted automatically'],
  'If an update changes only one copy, the copies disagree.', 0)
M('x-ea-one-many', 'EA', 1, ['實體關係'], '一個班別有很多學生，而每名學生只屬於一個班別。班別與學生的關係是：', ['一對一', '一對多', '多對多', '沒有關係'],
  '一個班別對應多名學生，每名學生只對應一個班別，即一對多。', 'A class has many students, and each student belongs to one class. The class–student relationship is:', ['one-to-one', 'one-to-many', 'many-to-many', 'no relationship'],
  'One class matches many students and each student matches one class: one-to-many.', 1)
M('x-ea-many-many', 'EA', 2, ['實體關係'], '學生可參加多個學會，每個學會也有多名學生。在關係數據庫中，通常需要：', ['把所有資料放在一個數據表', '增加一個連接（中介）數據表', '刪除主鍵', '使用兩個相同的數據表'],
  '多對多關係會拆成兩個一對多關係，中間的連接數據表存放（學生編號，學會編號）。', 'Students can join many clubs and each club has many students. In a relational database this usually needs:', ['all data in one table', 'an extra linking (junction) table', 'removing the primary keys', 'two identical tables'],
  'A many-to-many relationship becomes two one-to-many relationships through a linking table holding (student ID, club ID).', 1)
YN('x-ea-ref-integrity', 'EA', 2, ['參照完整性'], '參照完整性（referential integrity）會阻止外鍵存放一個在被參照數據表中**不存在**的值嗎？', '參照完整性確保每個外鍵值都對應被參照數據表中一個存在的主鍵值。',
   'Does referential integrity stop a foreign key from holding a value that **does not exist** in the referenced table?', 'Referential integrity makes every foreign key value match an existing primary key value in the referenced table.', True)
M('x-ea-delete', 'EA', 1, ['SQL'], '要刪除數據表中的記錄，應使用哪一個 SQL 指令？', ['`DROP`', '`DELETE FROM`', '`REMOVE`', '`ERASE`'],
  '`DELETE FROM 表 WHERE 條件` 刪除記錄；`DROP TABLE` 則會刪除整個數據表。', 'Which SQL command removes records from a table?', ['`DROP`', '`DELETE FROM`', '`REMOVE`', '`ERASE`'],
  '`DELETE FROM table WHERE condition` removes records; `DROP TABLE` removes the whole table.', 1)
M('x-ea-update', 'EA', 1, ['SQL'], "`UPDATE STUDENT SET SCORE = SCORE + 5 WHERE CLASS = '5A'` 的作用是：", ['刪除 5A 班的記錄', '把 5A 班每名學生的分數加 5', '新增 5 名 5A 班學生', '列出 5A 班的分數'],
  'UPDATE 修改符合條件的記錄；SET 指定新的值。', "What does `UPDATE STUDENT SET SCORE = SCORE + 5 WHERE CLASS = '5A'` do?", ['Deletes the 5A records', 'Adds 5 to the score of every 5A student', 'Adds 5 new 5A students', 'Lists the 5A scores'],
  'UPDATE changes the records that match; SET gives the new values.', 1)

# ---------------------------------------------------------------- EB  Web application development
M('x-eb-link', 'EB', 1, ['HTML'], '在 HTML 中建立超連結，應使用：', ['`<link>`', '`<a href="...">`', '`<href>`', '`<url>`'],
  '`<a href="網址">文字</a>` 建立超連結；`<link>` 用於連接 CSS 等外部資源。', 'To make a hyperlink in HTML, use:', ['`<link>`', '`<a href="...">`', '`<href>`', '`<url>`'],
  '`<a href="address">text</a>` makes a hyperlink; `<link>` connects outside resources such as CSS.', 1)
M('x-eb-alt', 'EB', 1, ['HTML', '無障礙'], '`<img>` 標籤中 `alt` 屬性的主要作用是：', ['設定圖像大小', '提供替代文字，供讀屏軟件或圖像無法載入時使用', '加快圖像下載', '為圖像加上邊框'],
  'alt 文字讓視障用戶的讀屏軟件讀出圖像內容，也在圖像載入失敗時顯示。', 'The main purpose of the `alt` attribute in `<img>` is to:', ['set the image size', 'give alternative text for screen readers or when the image fails to load', 'make the image download faster', 'add a border'],
  'Alt text lets screen readers describe the image to visually impaired users and shows when the image fails to load.', 1)
M('x-eb-class', 'EB', 1, ['CSS', '選擇器'], 'CSS 選擇器 `.notice` 會選取：', ['所有 `<notice>` 元素', '`class="notice"` 的元素', '`id="notice"` 的元素', '第一個段落'],
  '句號開頭的選擇器選取 class；井號 # 開頭的選取 id。', 'The CSS selector `.notice` selects:', ['every `<notice>` element', 'elements with `class="notice"`', 'the element with `id="notice"`', 'the first paragraph'],
  'A selector starting with a full stop picks a class; one starting with # picks an id.', 1)
M('x-eb-id', 'EB', 1, ['CSS', '選擇器'], 'CSS 選擇器 `#menu` 會選取：', ['`class="menu"` 的元素', '`id="menu"` 的元素', '所有 `<menu>` 元素', '所有連結'],
  '`#` 選取 id，而同一頁面內每個 id 應該只出現一次。', 'The CSS selector `#menu` selects:', ['elements with `class="menu"`', 'the element with `id="menu"`', 'every `<menu>` element', 'every link'],
  '`#` picks an id, and each id should appear only once on a page.', 1)
YN('x-eb-js-client', 'EB', 1, ['JavaScript', '用戶端'], '網頁中的 JavaScript 通常在**用戶的瀏覽器**內執行嗎？', '一般網頁的 JavaScript 是用戶端程式碼，由瀏覽器下載後執行。',
   'Does JavaScript in a web page normally run in the **user\'s browser**?', 'Ordinary page JavaScript is client-side code that the browser downloads and runs.', True)
M('x-eb-server-side', 'EB', 2, ['伺服器端'], '以下哪一項**必須**在伺服器端進行？', ['改變按鈕顏色', '檢查輸入的密碼是否與數據庫中的記錄相符', '顯示現在時間', '計算表格欄位的總和'],
  '數據庫和密碼記錄存放在伺服器，核對必須在伺服器進行，不能交給可被修改的用戶端程式。', 'Which of these **must** be done on the server?', ['Changing a button\'s colour', 'Checking an entered password against the database', 'Showing the current time', 'Adding up form fields'],
  'The database and password records live on the server, so checking must happen there, not in client code anyone can change.', 1)
M('x-eb-post', 'EB', 2, ['HTTP', '表單'], '登入表單應使用 POST 而不是 GET 傳送密碼，主要原因是：', ['POST 速度一定較快', 'GET 會把數據放在網址中，容易被看見或記錄', 'GET 不能傳送文字', 'POST 會自動加密數據'],
  'GET 的參數會出現在網址和瀏覽紀錄中；POST 把數據放在請求內容。要加密仍需使用 HTTPS。', 'A login form should send the password with POST rather than GET mainly because:', ['POST is always faster', 'GET puts the data in the URL, where it can be seen or logged', 'GET cannot send text', 'POST encrypts data automatically'],
  'GET parameters appear in the URL and browser history; POST puts the data in the request body. Encryption still needs HTTPS.', 1)
M('x-eb-404', 'EB', 1, ['HTTP'], 'HTTP 狀態碼 **404** 代表：', ['成功', '找不到網頁', '伺服器內部錯誤', '需要登入'],
  '404 Not Found：伺服器找不到所要求的資源。', 'HTTP status code **404** means:', ['success', 'page not found', 'internal server error', 'login required'],
  '404 Not Found: the server cannot find the requested resource.', 1)
F('x-eb-200', 'EB', 1, ['HTTP'], '表示請求**成功**的 HTTP 狀態碼是多少？', '200 OK 表示請求成功。', 'Which HTTP status code means the request **succeeded**?', '200 OK means the request succeeded.', ['200'])
M('x-eb-cookie', 'EB', 1, ['Cookie'], 'Cookie 儲存在：', ['網頁伺服器的數據庫', '用戶的瀏覽器', 'DNS 伺服器', '路由器'],
  'Cookie 是網站要求瀏覽器保存的小型數據，之後的請求會再送回網站。', 'Cookies are stored in:', ['the web server\'s database', 'the user\'s browser', 'the DNS server', 'the router'],
  'A cookie is a small piece of data the browser keeps for a site and sends back with later requests.', 1)
M('x-eb-responsive', 'EB', 2, ['響應式設計'], '令同一網頁在手機和電腦上都有合適版面，常用的 CSS 技術是：', ['媒體查詢（media queries）', '`<table>` 版面', '固定像素寬度', '只使用圖片'],
  '媒體查詢按屏幕寬度等條件套用不同樣式，是響應式設計的基礎。', 'Which CSS technique is commonly used so one page lays out well on both phones and computers?', ['Media queries', 'Layout with `<table>`', 'Fixed pixel widths', 'Using only images'],
  'Media queries apply different styles depending on things like screen width; they are the basis of responsive design.', 0)
M('x-eb-validate-both', 'EB', 2, ['數據驗證'], '表單已有 JavaScript 用戶端驗證，為何伺服器仍要再驗證一次？', ['伺服器較慢，需要更多時間', '用戶端驗證可被停用或繞過', '瀏覽器不支援 JavaScript', '法例規定要驗證兩次'],
  '用戶可停用 JavaScript 或直接傳送請求，所以伺服器端驗證才是最後防線。', 'A form already has client-side JavaScript validation. Why must the server validate again?', ['The server is slower and needs more time', 'Client-side validation can be switched off or bypassed', 'Browsers do not support JavaScript', 'The law requires two checks'],
  'Users can turn off JavaScript or send requests directly, so server-side validation is the real safeguard.', 1)
F('x-eb-js-trace', 'EB', 2, ['JavaScript', '追蹤'], '以下 JavaScript 程式顯示甚麼數值？\n\n```js\nlet s = 0;\nfor (let i = 1; i <= 4; i++) {\n  s = s + i * i;\n}\ndocument.write(s);\n```',
  '1 + 4 + 9 + 16 = 30。', 'What number does the JavaScript below display?\n\n```js\nlet s = 0;\nfor (let i = 1; i <= 4; i++) {\n  s = s + i * i;\n}\ndocument.write(s);\n```', '1 + 4 + 9 + 16 = 30.', ['30'])
M('x-eb-onclick', 'EB', 1, ['JavaScript', '事件'], '要在用戶**按下按鈕**時執行 JavaScript 函數，應使用哪一個事件？', ['`onload`', '`onclick`', '`onchange`', '`onmouseover`'],
  'onclick 在元素被點擊時觸發。', 'Which event runs a JavaScript function when the user **clicks a button**?', ['`onload`', '`onclick`', '`onchange`', '`onmouseover`'],
  'onclick fires when the element is clicked.', 1)
M('x-eb-dom', 'EB', 1, ['JavaScript', 'DOM'], '`document.getElementById("total").innerHTML = 5;` 的作用是：', ['建立名為 total 的變數', '把 id 為 total 的元素內容改為 5', '把網頁重新載入 5 次', '刪除 id 為 total 的元素'],
  'getElementById 取得元素，innerHTML 設定其內容。', 'What does `document.getElementById("total").innerHTML = 5;` do?', ['Creates a variable called total', 'Sets the content of the element with id total to 5', 'Reloads the page 5 times', 'Deletes the element with id total'],
  'getElementById finds the element and innerHTML sets its content.', 1)
YN('x-eb-https', 'EB', 1, ['HTTPS', '加密'], 'HTTPS 會把瀏覽器與網頁伺服器之間傳送的數據加密嗎？', 'HTTPS 使用 TLS 加密傳輸，防止數據在途中被竊聽或篡改。',
   'Does HTTPS encrypt the data sent between the browser and the web server?', 'HTTPS uses TLS to encrypt traffic so it cannot be read or changed on the way.', True)
M('x-eb-sqli', 'EB', 3, ['網絡保安', 'SQL 注入'], '要防止登入表單受到 **SQL 注入**攻擊，最有效的做法是：', ['把密碼欄位改為較長', '使用參數化查詢（prepared statements），不直接把輸入拼接到 SQL', '把網頁背景改為黑色', '使用 GET 傳送表單'],
  '參數化查詢把用戶輸入當作數據而非 SQL 指令，攻擊者便無法改變查詢的結構。', 'The most effective way to protect a login form from **SQL injection** is to:', ['make the password field longer', 'use parameterised queries (prepared statements) instead of joining input into the SQL', 'make the page background black', 'send the form with GET'],
  'Parameterised queries treat user input as data, not SQL, so an attacker cannot change the query\'s structure.', 1)

# ---------------------------------------------------------------- EC  Algorithms and programming
M('x-ec-stack', 'EC', 1, ['堆疊'], '堆疊（stack）存取數據的次序是：', ['先進先出（FIFO）', '後進先出（LIFO）', '按大小排序', '隨機'],
  '堆疊只在頂端加入（push）和取出（pop），最後放入的最先取出。', 'A stack handles data in the order:', ['first in, first out (FIFO)', 'last in, first out (LIFO)', 'sorted by size', 'random'],
  'A stack pushes and pops only at the top, so the last item in is the first out.', 1)
M('x-ec-queue', 'EC', 1, ['佇列'], '以下哪一項最適合用**佇列（queue）**處理？', ['瀏覽器的「上一頁」功能', '打印機依次處理打印工作', '復原（undo）上一步', '檢查括號是否配對'],
  '佇列先進先出，適合按到達次序處理工作；上一頁和復原則適合用堆疊。', 'Which of these suits a **queue** best?', ['The browser\'s Back button', 'A printer handling print jobs in turn', 'Undoing the last step', 'Checking that brackets match'],
  'A queue is first in, first out, which suits handling jobs in arrival order; Back and undo suit a stack.', 1)
F('x-ec-stack-trace', 'EC', 2, ['堆疊', '追蹤'], '一個空堆疊依次執行：`push(3)`、`push(7)`、`pop()`、`push(5)`、`push(1)`、`pop()`、`pop()`。**最後一次** `pop()` 取出的數值是多少？',
  '[3,7] → pop 7 → [3] → [3,5,1] → pop 1 → [3,5] → pop 5。', 'An empty stack runs `push(3)`, `push(7)`, `pop()`, `push(5)`, `push(1)`, `pop()`, `pop()` in order. What value does the **last** `pop()` return?',
  '[3,7] → pop 7 → [3] → [3,5,1] → pop 1 → [3,5] → pop 5.', ['5'])
F('x-ec-queue-trace', 'EC', 2, ['佇列', '追蹤'], '一個空佇列依次執行：加入 A、加入 B、加入 C、移除、加入 D、移除。現在排在佇列**最前**的是甚麼？',
  'A、B、C 入列；移除 A；D 入列；移除 B。剩下 C、D，最前的是 C。', 'An empty queue runs: add A, add B, add C, remove, add D, remove. What is now at the **front** of the queue?',
  'A, B, C join; A leaves; D joins; B leaves. C and D remain, with C at the front.', ['C', 'c'])
M('x-ec-insertion', 'EC', 2, ['排序', '插入排序'], '以插入排序把 `[7, 3, 5, 1]` 按遞升次序排列。完成**兩輪**後的結果是：', ['`[3, 7, 5, 1]`', '`[3, 5, 7, 1]`', '`[1, 3, 5, 7]`', '`[3, 5, 1, 7]`'],
  '第一輪把 3 插入 → [3, 7, 5, 1]；第二輪把 5 插入 → [3, 5, 7, 1]。', 'An insertion sort puts `[7, 3, 5, 1]` in ascending order. After **two passes** the list is:', ['`[3, 7, 5, 1]`', '`[3, 5, 7, 1]`', '`[1, 3, 5, 7]`', '`[3, 5, 1, 7]`'],
  'Pass 1 inserts 3 → [3, 7, 5, 1]; pass 2 inserts 5 → [3, 5, 7, 1].', 1)
M('x-ec-selection', 'EC', 2, ['排序', '選擇排序'], '以選擇排序（每輪把最小值交換到前面）把 `[6, 2, 9, 1, 5]` 按遞升次序排列。完成**第一輪**後的結果是：', ['`[1, 2, 9, 6, 5]`', '`[2, 6, 9, 1, 5]`', '`[1, 6, 2, 9, 5]`', '`[1, 2, 5, 6, 9]`'],
  '最小值 1 與第一個元素 6 交換，得 [1, 2, 9, 6, 5]。', 'A selection sort (swapping the smallest value to the front each pass) puts `[6, 2, 9, 1, 5]` in ascending order. After the **first pass** the list is:', ['`[1, 2, 9, 6, 5]`', '`[2, 6, 9, 1, 5]`', '`[1, 6, 2, 9, 5]`', '`[1, 2, 5, 6, 9]`'],
  'The smallest value, 1, swaps with the first element, 6, giving [1, 2, 9, 6, 5].', 0)
M('x-ec-big-o-linear', 'EC', 2, ['時間複雜度'], '線性搜尋的時間複雜度是：', ['O(1)', 'O(log n)', 'O(n)', 'O(n²)'],
  '最壞情況要逐一檢查全部 n 個項目。', 'The time complexity of linear search is:', ['O(1)', 'O(log n)', 'O(n)', 'O(n²)'],
  'In the worst case every one of the n items is checked.', 2)
M('x-ec-big-o-binary', 'EC', 2, ['時間複雜度'], '二分搜尋的時間複雜度是：', ['O(1)', 'O(log n)', 'O(n)', 'O(n²)'],
  '每次比較把範圍減半，所以比較次數約為 log₂ n。', 'The time complexity of binary search is:', ['O(1)', 'O(log n)', 'O(n)', 'O(n²)'],
  'Each comparison halves the range, so it takes about log₂ n comparisons.', 1)
M('x-ec-base-case', 'EC', 1, ['遞歸'], '遞歸函數需要**基本情況（base case）**，因為：', ['令程式碼較短', '令遞歸在某個條件下停止', '令函數可以傳回字串', '令函數執行得較快'],
  '沒有基本情況，函數會不停呼叫自己，直至記憶體（堆疊）耗盡。', 'A recursive function needs a **base case** because it:', ['makes the code shorter', 'stops the recursion under some condition', 'lets the function return a string', 'makes the function faster'],
  'Without a base case the function keeps calling itself until memory (the call stack) runs out.', 1)
F('x-ec-rec-sum', 'EC', 1, ['遞歸', '追蹤'], '以下函數中 `g(5)` 的值是多少？' + code('函數 g(n)\n    如果 n = 0 則\n        傳回 0\n    傳回 n + g(n - 1)'),
  'g(5) = 5 + 4 + 3 + 2 + 1 + 0 = 15。', 'What is `g(5)` for the function below?' + code('function g(n)\n    if n = 0 then\n        return 0\n    return n + g(n - 1)'),
  'g(5) = 5 + 4 + 3 + 2 + 1 + 0 = 15.', ['15'])
F('x-ec-rec-pow', 'EC', 2, ['遞歸', '追蹤'], '以下函數中 `p(2, 5)` 的值是多少？' + code('函數 p(a, b)\n    如果 b = 0 則\n        傳回 1\n    傳回 a * p(a, b - 1)'),
  'p(2, 5) 計算 2⁵ = 32。', 'What is `p(2, 5)` for the function below?' + code('function p(a, b)\n    if b = 0 then\n        return 1\n    return a * p(a, b - 1)'),
  'p(2, 5) works out 2⁵ = 32.', ['32'])
F('x-ec-2d', 'EC', 1, ['二維陣列'], '一個有 4 行（row）和 6 列（column）的二維陣列共有多少個元素？', '4 × 6 = 24。', 'How many elements does a 2D array with 4 rows and 6 columns have?', '4 × 6 = 24.', ['24'])
YN('x-ec-linked-list', 'EC', 2, ['鏈表'], '在鏈表（linked list）的**最前面**加入一個項目，需要把其他所有項目逐一移位嗎？', '鏈表只需建立新節點並改動指標，不必移動其他項目；陣列則需要移位。',
   'Does adding an item at the **front** of a linked list need every other item to be shifted?', 'A linked list just makes a new node and changes pointers; nothing else moves. An array would need shifting.', False)
M('x-ec-merge', 'EC', 2, ['排序', '合併排序'], '合併排序（merge sort）使用的策略是：', ['貪婪法', '分而治之（divide and conquer）', '窮舉法', '隨機抽樣'],
  '合併排序把列表不斷分半，排序後再合併。', 'Merge sort uses the strategy of:', ['greed', 'divide and conquer', 'brute force', 'random sampling'],
  'Merge sort keeps splitting the list in half, sorts the halves, then merges them.', 1)
F('x-ec-nested-ne', 'EC', 2, ['追蹤', '巢狀迴圈'], '執行以下偽代碼後，輸出是甚麼？' + code('c ← 0\n設 i 由 1 至 3 執行\n    設 j 由 1 至 3 執行\n        如果 i <> j 則\n            c ← c + 1\n輸出 c'),
  '共 3 × 3 = 9 個組合，減去 i = j 的 3 個，得 6。', 'What is the output of the pseudocode below?' + code('c ← 0\nfor i from 1 to 3 do\n    for j from 1 to 3 do\n        if i <> j then\n            c ← c + 1\noutput c'),
  'There are 3 × 3 = 9 pairs; removing the 3 where i = j leaves 6.', ['6'])

if __name__ == '__main__':
    ids = [q['id'] for q in Q]
    assert len(ids) == len(set(ids)), 'duplicate ids'
    for q in Q:
        if q['k'] == 'm':
            assert len(q['zh']['o']) == len(q['en']['o']) and 0 <= q['a'] < len(q['zh']['o']), q['id']
        else:
            assert q['a'] and all(isinstance(a, str) for a in q['a']), q['id']
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'questions-extra.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump({'source': 'Cinderwatch extra questions (original HKDSE ICT-style practice)', 'count': len(Q), 'questions': Q}, f, ensure_ascii=False, indent=1)
    print('wrote', len(Q), 'questions to', out)
