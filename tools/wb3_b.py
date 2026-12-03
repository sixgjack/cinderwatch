#!/usr/bin/env python3
"""Workbook-aligned questions for Cinderwatch, Compulsory Part B (Computer system fundamentals).

Every question here is ORIGINAL: written for this game in our own words, with our own scenarios,
numbers, data, options and diagrams. The exercise lists of a set of HKDSE ICT workbooks (Compulsory
Part B, chapters 1-4 and the integrated exercise) were used only as a coverage checklist: for each
exercise item we wrote a new question that tests the same concept or skill at a similar level. No
stem, option, passage, scenario, table, figure or code was copied or translated from them, and every
diagram is our own SVG drawing.

Writes data/questions-extra3-b.json in the same shape as data/questions-extra2.json.
Ids: x-b1-..., x-b2-..., x-b3-..., x-b4-... (chapters 1-4) and x-bi-... (integrated exercise).

Kinds: 'm' multiple choice (a = index), 'f' fill in (a = accepted answers),
'm' with yn: True = yes/no or TRUE/FALSE question shown as two big buttons.
"""
import hashlib, json, math, os

Q = []


def _fig(q, fig, zf, ef):
    if fig: q['fig'] = fig
    if zf: q['zh']['fig'] = zf
    if ef: q['en']['fig'] = ef
    return q


def M(id, t, d, tags, zs, zo, zx, es, eo, ex, a, fig=None, zf=None, ef=None):
    # The game shows options in the order given, so spread the right answer over A-D with a fixed,
    # id-based rotation (stable across runs). None of these options depend on their position.
    n = len(zo)
    r = int(hashlib.md5(id.encode('utf-8')).hexdigest(), 16) % n
    zo, eo, a = zo[r:] + zo[:r], eo[r:] + eo[:r], (a - r) % n
    Q.append(_fig({'id': id, 't': t, 'd': d, 'k': 'm', 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': a}, fig, zf, ef))


def F(id, t, d, tags, zs, zx, es, ex, a, fig=None, zf=None, ef=None):
    Q.append(_fig({'id': id, 't': t, 'd': d, 'k': 'f', 'tags': tags, 'zh': {'s': zs, 'x': zx}, 'en': {'s': es, 'x': ex}, 'a': a}, fig, zf, ef))


def YN(id, t, d, tags, zs, zx, es, ex, yes, tf=False, fig=None, zf=None, ef=None):
    zo, eo = (['TRUE', 'FALSE'], ['TRUE', 'FALSE']) if tf else (['是', '否'], ['Yes', 'No'])
    Q.append(_fig({'id': id, 't': t, 'd': d, 'k': 'm', 'yn': True, 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': 0 if yes else 1}, fig, zf, ef))


def code(s):
    return '\n\n```text\n' + s.strip('\n') + '\n```'


# ---------------------------------------------------------------- small SVG helpers (our own drawings)
GOLD, BLUE, GREEN, RED, BOX, BOX2 = '#e8b04a', '#6fb3ff', '#8fd46a', '#ff7a5a', '#1d2130', '#151925'


def _esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def svg(w, h, body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif" font-size="14">' % (w, h)) + body + '</svg>'


def T(x, y, s, anchor='middle', size=14, fill='currentColor', bold=False):
    return '<text x="%g" y="%g" text-anchor="%s" font-size="%d" fill="%s"%s>%s</text>' % (
        x, y, anchor, size, fill, ' font-weight="bold"' if bold else '', _esc(s))


def R(x, y, w, h, fill=BOX, stroke='currentColor', rx=6, sw=1.5, dash=False):
    return '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" stroke="%s" stroke-width="%g"%s/>' % (
        x, y, w, h, rx, fill, stroke, sw, ' stroke-dasharray="6 4"' if dash else '')


def L(x1, y1, x2, y2, color='currentColor', sw=1.5, dash=False):
    return '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="%g"%s/>' % (
        x1, y1, x2, y2, color, sw, ' stroke-dasharray="5 4"' if dash else '')


def A(x1, y1, x2, y2, color='currentColor', sw=1.8, both=False):
    # A line with a drawn arrow head (markers would need url(), which the game does not allow).
    def head(xa, ya, xb, yb):
        ang = math.atan2(yb - ya, xb - xa); s = 9
        p1 = (xb - s * math.cos(ang - 0.45), yb - s * math.sin(ang - 0.45))
        p2 = (xb - s * math.cos(ang + 0.45), yb - s * math.sin(ang + 0.45))
        return '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s"/>' % (xb, yb, p1[0], p1[1], p2[0], p2[1], color)
    out = L(x1, y1, x2, y2, color, sw) + head(x1, y1, x2, y2)
    if both: out += head(x2, y2, x1, y1)
    return out


def table(rows, widths, rh=30, x0=6, y0=6, size=14, hl=None):
    """rows[0] is the header. hl = {(r, c): colour} to colour some cell texts."""
    hl = hl or {}
    W, H = sum(widths), rh * len(rows)
    b = R(x0, y0, W, rh, fill=BOX, rx=0, sw=1) + R(x0, y0 + rh, W, H - rh, fill=BOX2, rx=0, sw=1)
    for i in range(1, len(rows)):
        b += L(x0, y0 + i * rh, x0 + W, y0 + i * rh, sw=1)
    x = x0
    for w in widths[:-1]:
        x += w; b += L(x, y0, x, y0 + H, sw=1)
    for r, row in enumerate(rows):
        x = x0
        for c, cell in enumerate(row):
            fill = hl.get((r, c), GOLD if r == 0 else 'currentColor')
            b += T(x + widths[c] / 2, y0 + r * rh + rh / 2 + size * 0.36, cell, size=size, fill=fill, bold=(r == 0))
            x += widths[c]
    return svg(W + 2 * x0, H + 2 * y0, b)


# ================================================================ Chapter 1: the system unit
# ---------------------------------------------------------------- multiple choice
M("x-b1-output-set", 'B', 1, ['輸出裝置'], "以下哪些是**輸出**裝置？\n\n(1) 揚聲器\n(2) 條碼閱讀器\n(3) 觸式屏幕\n(4) 數碼輸入板",
   ["只有 (1) 和 (3)", "只有 (1) 和 (2)", "只有 (2) 和 (4)", "只有 (1)、(3) 和 (4)"],
   "揚聲器輸出聲音；觸式屏幕既顯示影像（輸出）亦接收觸控（輸入）。條碼閱讀器和數碼輸入板都是輸入裝置。",
   "Which of these are **output** devices?\n\n(1) Speaker\n(2) Barcode reader\n(3) Touch screen\n(4) Graphics tablet",
   ["(1) and (3) only", "(1) and (2) only", "(2) and (4) only", "(1), (3) and (4) only"],
   "A speaker outputs sound, and a touch screen shows images (output) as well as taking touches (input). A barcode reader and a graphics tablet are both input devices.", 0)
M("x-b1-expansion-slot", 'B', 1, ['主機板'], "小敏想在桌上電腦加裝一張獨立音效卡。這張卡應插在主機板的哪裏？",
  ["PCIe 擴展槽", "DIMM 記憶體插槽", "連接儲存裝置的 SATA 埠", "M.2 SSD 插槽"],
  "擴展槽用來安裝額外的電路板，例如音效卡、顯示卡或網絡卡。DIMM 插槽只插 RAM 模組，SATA 埠和 M.2 插槽用於連接儲存裝置。",
  "Mandy wants to add a separate sound card to her desktop computer. Where on the motherboard does the card go?",
  ["A PCIe expansion slot", "A DIMM memory slot", "A SATA port for storage drives", "An M.2 SSD slot"],
  "Expansion slots take extra circuit boards such as sound, graphics or network cards. DIMM slots only take RAM modules, and SATA ports and M.2 slots are for storage drives.", 0)
M("x-b1-device-classes", 'B', 1, ['輸入裝置', '輸出裝置'], "以下哪一組把裝置正確分類為「輸入／輸出／通訊」？",
  ["掃描器／繪圖儀／數據機", "揚聲器／掃描器／路由器", "掃描器／繪圖儀／USB 快閃記憶體", "麥克風／觸控板／Wi-Fi 路由器"],
  "掃描器是輸入、繪圖儀是輸出、數據機用於通訊。揚聲器是輸出而不是輸入；USB 快閃記憶體是儲存裝置；觸控板是輸入裝置。",
  "Which set correctly classifies the devices as 'input / output / communication'?",
  ["Scanner / plotter / modem", "Speaker / scanner / router", "Scanner / plotter / USB flash drive", "Microphone / touchpad / Wi-Fi router"],
  "A scanner is input, a plotter is output and a modem is for communication. A speaker is output, not input; a USB flash drive is storage; a touchpad is an input device.", 0)
M("x-b1-register-fact", 'B', 2, ['暫存器', 'CPU'], "以下哪一項關於 CPU **寄存器**的陳述是正確的？",
  ["存取寄存器比存取快取記憶體更快", "寄存器的總容量比 RAM 更大", "關機後寄存器仍保留內容", "所有寄存器都可以被任何程式指令直接使用"],
  "寄存器位於 CPU 內，是電腦中最快的儲存，但容量極小、屬揮發性。部分寄存器（例如 MAR、MDR）只供 CPU 內部使用。",
  "Which statement about CPU **registers** is correct?",
  ["Registers are faster to access than cache memory", "Registers hold more in total than RAM", "Registers keep their contents after shutdown", "Every register can be used directly by any program instruction"],
  "Registers sit inside the CPU and are the fastest storage, but they are tiny and volatile. Some (such as the MAR and MDR) are only used internally by the CPU.", 0)
M("x-b1-cache-loop", 'B', 2, ['快取', 'CPU'], "一個程式在迴圈中反覆讀取同一組數值。第一次讀取後，哪個部件讓 CPU 之後能最快取得這些數值，而不用每次都到 RAM 讀取？",
  ["快取記憶體", "ROM", "SSD", "虛擬記憶體"],
  "快取記憶體存放最近使用過的數據和指令，比 RAM 快得多；虛擬記憶體在磁碟上，反而更慢。",
  "A program reads the same set of values again and again in a loop. After the first read, which part lets the CPU get them fastest without going to RAM each time?",
  ["Cache memory", "ROM", "SSD", "Virtual memory"],
  "Cache keeps recently used data and instructions and is much faster than RAM; virtual memory lives on the disk and is slower still.", 0)
M("x-b1-upgrade-table", 'B', 3, ['CPU', 'GPU'], "阿謙記錄了他的電腦表現（見下表）。他應優先升級哪個部件？",
  ["CPU", "顯示卡", "網絡介面卡", "SSD"],
  "重算大型試算表主要靠 CPU 運算，所以很慢代表 CPU 不足；從 SSD 開檔快表示儲存正常，下載快表示網絡正常，3D 遊戲流暢表示顯示卡足夠。",
  "Hin recorded how his computer performs (see the table). Which part should he upgrade first?",
  ["The CPU", "The display card", "The network interface card", "The SSD"],
  "Recalculating a huge spreadsheet is CPU work, so slowness there points to the CPU. Fast file opening shows the SSD is fine, fast downloads show the network is fine and a smooth 3D game shows the display card is enough.", 0,
  zf=table([["工作", "表現"], ["重新計算大型試算表模型", "非常慢"], ["從 SSD 開啟 2 GB 檔案", "快"], ["下載 4 GB 遊戲更新", "快"], ["玩 3D 賽車遊戲", "流暢"]], [250, 120]),
  ef=table([["Task", "Performance"], ["Recalculate a huge spreadsheet model", "Very slow"], ["Open a 2 GB file from the SSD", "Fast"], ["Download a 4 GB game update", "Fast"], ["Play a 3D racing game", "Smooth"]], [290, 130]))
YN("x-b1-gpu-no-cpu", 'B', 2, ['GPU', 'CPU'], "一部電腦只要有強大的 GPU，便可以完全不需要 CPU 而運作嗎？",
   "CPU 負責執行操作系統和協調整部電腦，GPU 只是輔助處理大量並行運算，不能取代 CPU。反過來，很多 CPU 內已整合 GPU。",
   "Can a computer work with no CPU at all, as long as it has a powerful GPU?",
   "The CPU runs the operating system and coordinates the whole computer; a GPU only helps with massively parallel work and cannot replace it. Many CPUs, on the other hand, have a GPU built in.", False)
M("x-b1-gpu-least", 'B', 2, ['GPU'], "以下哪項工作**最不會**因加裝強大的 GPU 而明顯加快？",
  ["在電郵程式中打字", "訓練圖像識別模型", "渲染 3D 動畫場景", "把影片編碼成另一種格式"],
  "AI 訓練、3D 渲染和影片編碼都涉及大量可並行的運算，適合 GPU；打字幾乎不需要運算。",
  "Which task would gain **least** from adding a powerful GPU?",
  ["Typing in an email program", "Training an image-recognition model", "Rendering a 3D animation scene", "Encoding a video into another format"],
  "AI training, 3D rendering and video encoding involve huge amounts of parallel calculation that suit a GPU; typing needs almost none.", 0)
M("x-b1-load-buses", 'B', 2, ['匯流排'], "CPU 把主記憶體中某個位置的數值**載入**寄存器。以下哪一項正確描述各匯流排傳送的內容？",
  ["位址匯流排：位置；控制匯流排：讀取訊號；數據匯流排：數值", "位址匯流排：數值；數據匯流排：位置；控制匯流排：讀取訊號", "只用數據匯流排，把數值送回 CPU", "位址匯流排：讀取訊號；控制匯流排：位置；數據匯流排：數值"],
  "三條匯流排都要用：位址匯流排送出記憶體位置，控制匯流排送出「讀取」訊號，數據匯流排把數值送回 CPU。",
  "The CPU **loads** a value from a main-memory location into a register. Which correctly describes what each bus carries?",
  ["Address bus: location; control bus: read signal; data bus: the value", "Address bus: the value; data bus: location; control bus: read signal", "Only the data bus is used, carrying the value back to the CPU", "Address bus: read signal; control bus: location; data bus: the value"],
  "All three buses are used: the address bus gives the location, the control bus sends the 'read' signal and the data bus brings the value back to the CPU.", 0)
YN("x-b1-cache-optional", 'B', 2, ['快取', 'CPU'], "每一部 CPU 都**必須**有快取記憶體才能運作嗎？",
   "CPU 運作必須有控制器、算術及邏輯單元（ALU）和寄存器；快取只是提升速度的部件，一些簡單的微控制器並沒有快取。",
   "Must every CPU have cache memory in order to work?",
   "A CPU needs a control unit, an arithmetic and logic unit (ALU) and registers to work; cache only speeds things up, and some simple microcontrollers have none.", False)
F("x-b1-word-bytes", 'B', 1, ['字長'], "一部 32 位元電腦每次傳送一個字（word）的數據。這相當於多少字節（byte）？",
  "1 字節 = 8 位元，32 ÷ 8 = 4 字節。",
  "A 32-bit computer moves one word of data in each transfer. How many bytes is that?",
  "1 byte = 8 bits, so 32 ÷ 8 = 4 bytes.", ['4', '4 bytes', '4字節', '4 字節'])
M("x-b1-overclock", 'B', 2, ['時脈', 'CPU'], "以下哪一項**不是**CPU 超頻可能帶來的結果？",
  ["快取記憶體容量增加", "處理速度提高", "產生更多熱量", "CPU 壽命縮短"],
  "超頻是把時鐘頻率調高至原廠設定以上：速度提高，但發熱更多、壽命可能縮短；快取容量是硬件固定的，不會改變。",
  "Which is **not** a possible result of overclocking a CPU?",
  ["A larger cache memory", "Faster processing", "More heat produced", "A shorter CPU lifespan"],
  "Overclocking runs the clock faster than the maker's setting: it speeds things up but gives more heat and may shorten the CPU's life. Cache size is fixed in hardware and does not change.", 0)
M("x-b1-decode-cu", 'B', 2, ['機器週期', '控制器'], "在機器周期的哪一個階段，控制器（CU）會**解讀**指令的位元模式，以確定要做甚麼？",
  ["譯碼", "提取", "執行", "儲存"],
  "提取把指令從記憶體取到 CPU；譯碼由控制器解讀指令；執行時（如涉及計算）由 ALU 運算；最後儲存結果。",
  "In which stage of the machine cycle does the control unit (CU) **interpret** the bit pattern of an instruction to work out what to do?",
  ["Decode", "Fetch", "Execute", "Store"],
  "Fetch brings the instruction from memory; decode is the CU interpreting it; execute (for calculations) is done by the ALU; then the result is stored.", 0)
M("x-b1-cpu-trend", 'B', 2, ['最新技術', 'CPU'], "以下哪一項**不是**CPU 技術的發展趨勢？",
  ["把字長減回 16 位元", "在每塊晶片放入越來越多核心", "使用越來越細小的電晶體", "加入更大的多層快取"],
  "CPU 一直朝更多核心、更細製程、更高頻率、更大快取和更長字長（今天已是 64 位元）發展；把字長減回 16 位元是倒退。",
  "Which is **not** a development trend in CPU technology?",
  ["Going back to 16-bit word lengths", "Putting more and more cores on each chip", "Using ever smaller transistors", "Adding bigger multi-level caches"],
  "CPUs keep moving to more cores, smaller transistors, higher clock rates, bigger caches and longer words (64-bit today); going back to 16 bits would be a step backwards.", 0)
M("x-b1-cache-levels", 'B', 1, ['快取', '最新技術'], "某 CPU 的規格列出「L1：640 KB、L2：10 MB、L3：24 MB」。這說明該 CPU 採用了哪項技術？",
  ["多層快取記憶體", "三個大小不同的 CPU 核心", "主機板上的三組 RAM", "磁碟上的三層虛擬記憶體"],
  "L1、L2、L3 是不同層級的快取：L1 最小最快，L3 最大但較慢，通常由多個核心共用。它們都在 CPU 晶片內，不是核心、RAM 或虛擬記憶體。",
  "A CPU's specification lists 'L1: 640 KB, L2: 10 MB, L3: 24 MB'. Which technology does this show?",
  ["Several levels of cache", "Three CPU cores of different sizes", "Three banks of RAM on the motherboard", "Three levels of virtual memory on disk"],
  "L1, L2 and L3 are levels of cache: L1 is the smallest and fastest, L3 the largest and slowest, usually shared by the cores. All are inside the CPU chip; they are not cores, RAM or virtual memory.", 0)
M("x-b1-word-length-adv", 'B', 2, ['字長'], "把 CPU 的字長由 32 位元增加至 64 位元，主要好處是：",
  ["每次運算可以處理更多位元", "每條指令都必定用較少時間完成", "程式佔用的記憶體一定更少", "CPU 不再需要快取"],
  "字長越長，每次可處理的位元越多，指令集亦可加入更多、更複雜的指令；但單一指令不一定更快，程式反而可能更大。",
  "Increasing a CPU's word length from 32 to 64 bits mainly lets it:",
  ["process more bits in each operation", "always finish every instruction in less time", "always make programs use less memory", "work without any cache"],
  "A longer word lets the CPU handle more bits at once and allows more and richer instructions; a single instruction is not necessarily faster, and programs may even get bigger.", 0)

# ---------------------------------------------------------------- short questions
M("x-b1-usb-input", 'B', 1, ['輸入裝置'], "以下哪一個 USB 裝置是**輸入**裝置？",
  ["網絡攝影機", "USB 揚聲器", "標籤打印機", "USB 外置 SSD"],
  "網絡攝影機把影像輸入電腦；揚聲器和打印機是輸出裝置，外置 SSD 是儲存裝置。",
  "Which of these USB devices is an **input** device?",
  ["Webcam", "USB speaker", "Label printer", "External USB SSD"],
  "A webcam sends images into the computer; speakers and printers are output devices and an external SSD is storage.", 0)
M("x-b1-usb-output", 'B', 1, ['輸出裝置'], "以下哪一個 USB 裝置是**輸出**裝置？",
  ["USB 耳機", "USB 網絡攝影機", "USB 條碼掃描器", "USB 數碼輸入板"],
  "耳機把聲音輸出給用戶；網絡攝影機雖然與影像有關，但它是把影像輸入電腦，條碼掃描器和數碼輸入板亦是輸入裝置。",
  "Which of these USB devices is an **output** device?",
  ["USB headphones", "USB webcam", "USB barcode scanner", "USB drawing tablet"],
  "Headphones send sound out to the user; a webcam deals with pictures but sends them into the computer, and barcode scanners and drawing tablets are input devices too.", 0)
M("x-b1-usb-storage", 'B', 1, ['儲存'], "以下哪一個裝置插入 USB 埠後，本身便可為電腦提供額外的**輔助儲存**？",
  ["USB 快閃記憶體", "有四個額外連接埠的 USB 集線器", "未插卡的 USB 讀卡器", "USB Wi-Fi 接收器"],
  "USB 快閃記憶體本身有儲存空間。集線器只增加連接埠；讀卡器本身沒有容量，要插入記憶卡才行；Wi-Fi 接收器用於通訊。",
  "Which device, plugged into a USB port, gives a computer extra **secondary storage** by itself?",
  ["A USB flash drive", "A USB hub with four extra ports", "A USB card reader with no card in it", "A USB Wi-Fi adapter"],
  "A USB flash drive has storage of its own. A hub only adds ports; a card reader has no capacity until a memory card is inserted; a Wi-Fi adapter is for communication.", 0)
M("x-b1-speaker-link", 'B', 1, ['通訊'], "一部筆記簿電腦沒有空置的 USB 埠，也沒有 3.5 mm 音訊插孔。它可用哪種**無線**方式連接揚聲器？",
  ["藍牙", "NFC", "紅外線（IrDA）", "RFID"],
  "藍牙是連接揚聲器、耳機的常用短距離無線技術。NFC 和 RFID 距離只有數厘米，只傳少量數據；紅外線要對準，速度慢，筆記簿電腦亦少有配備。",
  "A notebook computer has no free USB port and no 3.5 mm audio jack. Which **wireless** way can it use to connect a speaker?",
  ["Bluetooth", "NFC", "Infrared (IrDA)", "RFID"],
  "Bluetooth is the usual short-range wireless link for speakers and headphones. NFC and RFID work over a few centimetres and carry little data; infrared needs line of sight, is slow and is rare on notebooks.", 0)
_role_zh = svg(440, 250, R(20, 85, 120, 50) + T(80, 115, '輸入裝置') + R(170, 70, 100, 80, fill=BOX2, stroke=GOLD) + T(220, 115, 'CPU', size=16, fill=GOLD, bold=True)
               + R(300, 85, 120, 50) + T(360, 115, '輸出裝置') + R(170, 195, 100, 45, dash=True, stroke=BLUE) + T(220, 223, '？', size=16, fill=BLUE, bold=True)
               + A(140, 110, 168, 110) + A(272, 110, 298, 110) + A(220, 152, 220, 193, both=True) + T(220, 40, '數據在電腦內的流動', fill=GOLD))
_role_en = svg(440, 250, R(20, 85, 120, 50) + T(80, 115, 'Input device') + R(170, 70, 100, 80, fill=BOX2, stroke=GOLD) + T(220, 115, 'CPU', size=16, fill=GOLD, bold=True)
               + R(300, 85, 120, 50) + T(360, 115, 'Output device') + R(170, 195, 100, 45, dash=True, stroke=BLUE) + T(220, 223, '?', size=16, fill=BLUE, bold=True)
               + A(140, 110, 168, 110) + A(272, 110, 298, 110) + A(220, 152, 220, 193, both=True) + T(220, 40, 'How data flows in a computer', fill=GOLD))
M("x-b1-role-diagram", 'B', 1, ['CPU'], "下圖顯示 CPU 在電腦系統中的角色。標示「？」、與 CPU 之間有**雙向**數據流動的方格應是：",
  ["儲存裝置", "輸入裝置", "輸出裝置", "控制器"],
  "CPU 會把數據寫入儲存裝置，也會從中讀回數據，所以箭咀是雙向的；輸入只流入 CPU，輸出只流出 CPU，而控制器在 CPU 之內。",
  "The diagram shows the role of the CPU in a computer system. The box marked '?', with data flowing **both ways** between it and the CPU, should be:",
  ["Storage device", "Input device", "Output device", "Control unit"],
  "The CPU both writes data to storage and reads it back, so the arrow goes both ways; input only flows into the CPU, output only flows out, and the control unit is inside the CPU.", 0, zf=_role_zh, ef=_role_en)
M("x-b1-cu-not", 'B', 2, ['控制器', 'CPU'], "以下哪一項**不是**控制器（CU）的功能？",
  ["把兩個數相加", "從主記憶體提取指令", "為指令譯碼", "協調輸入／輸出及其他部件的運作"],
  "加法等算術及邏輯運算由 ALU 進行；控制器負責提取、譯碼、指示 ALU 工作及協調各部件。",
  "Which is **not** a function of the control unit (CU)?",
  ["Adding two numbers together", "Fetching instructions from main memory", "Decoding instructions", "Coordinating input/output and the other parts"],
  "Arithmetic and logic such as addition is done by the ALU; the CU fetches and decodes instructions, tells the ALU what to do and coordinates the other parts.", 0)
M("x-b1-cpu-parts", 'B', 1, ['CPU'], "以下哪一組**全部**都是 CPU 內的組件？",
  ["ALU、寄存器、快取記憶體", "RAM、ROM、ALU", "寄存器、SSD、控制器", "快取記憶體、硬碟、ALU"],
  "CPU 由控制器、ALU、寄存器和快取記憶體組成；RAM、ROM、SSD 和硬碟都在 CPU 以外。",
  "Which group lists **only** parts found inside a CPU?",
  ["ALU, registers, cache memory", "RAM, ROM, ALU", "Registers, SSD, control unit", "Cache memory, hard disk, ALU"],
  "A CPU contains the control unit, ALU, registers and cache; RAM, ROM, SSDs and hard disks are outside it.", 0)
M("x-b1-more-cores", 'B', 2, ['多核心'], "一個影片轉檔程式會把影片分成多段同時處理。把 CPU 由 4 核心升級至 8 核心，主要好處是：",
  ["可並行執行更多指令", "時鐘頻率會自動加倍", "字長會倍增至 128 位元", "每條指令所需的時鐘周期減少"],
  "核心越多，可同時處理的指令越多；時鐘頻率、字長和每條指令的周期數都不會因核心數目而改變。",
  "A video converter splits each video into parts and processes them at the same time. Upgrading the CPU from 4 to 8 cores mainly helps because:",
  ["more instructions can run in parallel", "the clock rate doubles automatically", "the word length doubles to 128 bits", "each instruction needs fewer clock cycles"],
  "More cores mean more instructions can be processed at the same time; the clock rate, word length and cycles per instruction do not change with the core count.", 0)
M("x-b1-cpu-specs", 'B', 2, ['CPU', '時脈'], "除了核心數目外，以下哪**兩項** CPU 規格最直接影響處理速度？",
  ["時鐘頻率和快取容量", "RAM 容量和 SSD 容量", "插座類型和晶片尺寸", "硬碟速度和 RAM 類型"],
  "時鐘頻率越高，每秒周期越多；快取越大，CPU 越少需要等待 RAM。RAM、SSD 和硬碟並非 CPU 規格；插座類型只決定配合哪塊主機板。",
  "Besides the number of cores, which **two** CPU specifications most directly affect processing speed?",
  ["Clock rate and cache size", "RAM size and SSD capacity", "Socket type and chip size", "Hard disk speed and RAM type"],
  "A higher clock rate gives more cycles per second, and a larger cache means the CPU waits for RAM less often. RAM, SSDs and hard disks are not CPU specs, and the socket type only decides which motherboard fits.", 0)
M("x-b1-gpu-render", 'B', 2, ['GPU'], "為甚麼加裝 GPU 可以大幅縮短 3D 渲染的時間？",
  ["它有大量核心可並行處理像素", "它的時鐘頻率一定遠高於 CPU", "它的字長比 CPU 長", "它讓 CPU 使用更大的快取"],
  "GPU 每個核心較簡單、頻率通常比 CPU 低，但核心數以千計，非常適合同時處理大量像素和頂點。",
  "Why can adding a GPU cut 3D rendering time a lot?",
  ["Its many cores process pixels in parallel", "Its clock rate is always far higher than a CPU's", "It has a longer word length than the CPU", "It gives the CPU a larger cache to use"],
  "Each GPU core is simple and usually clocked lower than a CPU, but there are thousands of them, ideal for working on many pixels and vertices at once.", 0)
M("x-b1-gpu-science", 'B', 2, ['GPU'], "天文台要在模擬天氣時，對數以百萬計的格點進行相同的計算。以下哪種硬件最能加快模擬？",
  ["GPU", "時鐘頻率稍高的 CPU", "更快的 SSD", "更多 RAM"],
  "對大量數據重複同一種計算正是 GPU 擅長的並行運算，所以 GPU 亦廣泛用於科學模擬、AI 和加密貨幣挖礦；稍高的 CPU 頻率只帶來少許提升。",
  "A weather service runs the same calculation on millions of grid points in its simulations. Which hardware would speed this up most?",
  ["A GPU", "A CPU with a slightly higher clock rate", "A faster SSD", "More RAM"],
  "Repeating one calculation over huge amounts of data is exactly the parallel work a GPU is built for, which is why GPUs are also used in science, AI and crypto mining; a slightly faster CPU clock helps only a little.", 0)
F("x-b1-machine-cycle-term", 'B', 1, ['機器週期'], "CPU 執行**一條**指令時重複進行的一連串步驟（提取、譯碼、執行、儲存）統稱為甚麼？",
  "這一連串步驟稱為機器周期（又叫指令周期）。",
  "What is the name for the series of steps (fetch, decode, execute, store) the CPU goes through to carry out **one** instruction?",
  "This series of steps is the machine cycle (also called the instruction cycle).",
  ['machine cycle', '機器周期', '機器週期', 'instruction cycle', '指令周期', '指令週期', 'fetch-execute cycle', 'fetch-decode-execute cycle'])
F("x-b1-missing-stage", 'B', 1, ['機器週期'], "填寫機器周期中欠缺的階段：提取 → 譯碼 → ？ → 儲存",
  "四個階段依次是提取、譯碼、執行和儲存結果。",
  "Fill in the missing stage of the machine cycle: fetch → decode → ? → store",
  "The four stages are fetch, decode, execute and store the result.", ['execute', '執行', 'execution'])
M("x-b1-alu-stage", 'B', 1, ['機器週期', 'ALU'], "CPU 執行指令 `ADD R1, R2`（把兩個寄存器的值相加）。ALU 在哪一個階段計算總和？",
  ["執行", "提取", "譯碼", "儲存"],
  "計算在執行階段由 ALU 完成；之後的儲存階段才把結果寫回寄存器或記憶體。",
  "The CPU runs the instruction `ADD R1, R2` (add two registers). In which stage does the ALU work out the sum?",
  ["Execute", "Fetch", "Decode", "Store"],
  "The ALU does the calculation in the execute stage; the store stage then writes the result back to a register or memory.", 0)
F("x-b1-data-bus-word", 'B', 2, ['匯流排', '字長'], "某處理器的字長是 32 位元。若要在**一次**傳送中搬運一個字，數據匯流排應有多少位元闊？",
  "數據匯流排的闊度通常與字長相同，所以是 32 位元。",
  "A processor has a word length of 32 bits. To move one word in a **single** transfer, how many bits wide should the data bus be?",
  "The data bus is normally as wide as the word length: 32 bits.", ['32', '32 bits', '32位元', '32 位元', '32bit'])
F("x-b1-mcu-ips", 'B', 2, ['時脈', 'CPU'], "某微控制器的時鐘頻率是 8 MHz，每條指令需要 4 個時鐘周期。它每秒能完成多少條指令？",
  "8 MHz = 8 000 000 周期／秒；8 000 000 ÷ 4 = 2 000 000 條指令。",
  "A microcontroller runs at 8 MHz and needs 4 clock cycles per instruction. How many instructions can it run per second?",
  "8 MHz = 8 000 000 cycles per second; 8 000 000 ÷ 4 = 2 000 000 instructions.",
  ['2000000', '2 000 000', '2,000,000', '2 million', '2百萬', '200萬'])
F("x-b1-mcu-time", 'B', 2, ['時脈'], "承上題，該微控制器每秒可執行 2 000 000 條指令。一個有 800 條指令的程式執行一次需要多少**毫秒**（ms）？",
  "800 ÷ 2 000 000 = 0.0004 秒 = 0.4 毫秒。",
  "The same microcontroller runs 2 000 000 instructions per second. How many **milliseconds** (ms) does a program of 800 instructions take to run once?",
  "800 ÷ 2 000 000 = 0.0004 s = 0.4 ms.", ['0.4', '0.4ms', '0.4 ms', '.4'])
F("x-b1-times-faster", 'B', 3, ['時脈', '多核心'], "CPU Y 是 4 核心、3 GHz，每個核心每個時鐘周期執行 1 條指令。一部微控制器每秒執行 2 000 000 條指令。CPU Y 的速度是該微控制器的多少倍？（假設所有核心同時工作）",
  "CPU Y：4 × 3 000 000 000 × 1 = 12 000 000 000 條／秒；12 000 000 000 ÷ 2 000 000 = 6000 倍。",
  "CPU Y has 4 cores at 3 GHz, and each core runs 1 instruction per clock cycle. A microcontroller runs 2 000 000 instructions per second. How many times faster is CPU Y? (Assume all cores work at once.)",
  "CPU Y: 4 × 3 000 000 000 × 1 = 12 000 000 000 per second; 12 000 000 000 ÷ 2 000 000 = 6000 times.",
  ['6000', '6 000', '6,000', '6000倍', '6000 times'])
YN("x-b1-word-instr-set", 'B', 2, ['字長'], "把微控制器的字長由 8 位元增至 16 位元，可以讓指令集容納更多、更複雜的指令嗎？",
   "字長越長，每條指令可用的位元越多，可編碼的指令種類亦越多，同時每次可處理更多數據。",
   "If a microcontroller's word length goes from 8 to 16 bits, can its instruction set hold more and more complex instructions?",
   "A longer word gives each instruction more bits, so more kinds of instruction can be encoded, and more data is handled at once.", True)
M("x-b1-word-disadv", 'B', 2, ['字長'], "把微控制器的字長由 8 位元增至 16 位元，以下哪一項是可能的**缺點**？",
  ["硬件更複雜、成本更高", "每次運算處理的數據更少", "指令集變得更小", "可定址的記憶體更少"],
  "較長字長需要更闊的寄存器和匯流排，硬件更複雜、成本更高，程式和數據也可能佔用更多記憶體。其餘三項其實是較長字長的相反——都是它的優點。",
  "Raising a microcontroller's word length from 8 to 16 bits has which possible **disadvantage**?",
  ["More costly, complex hardware", "Less data handled per operation", "A smaller instruction set", "Less memory can be addressed"],
  "A longer word needs wider registers and buses, so the hardware is more complex and costly, and programs and data may take more memory. The other three are the opposite of the truth: they are advantages of a longer word.", 0)

# ---------------------------------------------------------------- long question
M("x-b1-cache-why", 'B', 2, ['快取'], "以下哪一項最能解釋快取記憶體為何可以提升 CPU 的效能？",
  ["它比 RAM 快，存放最近用過的數據", "它比 RAM 大，可容納更多程式", "斷電後它仍保留數據", "它存放下一條指令的位址"],
  "快取速度比 RAM 快得多，存放最近或經常用到的數據和指令，減少 CPU 等待 RAM 的時間；它容量細小、屬揮發性。下一條指令的位址放在程式計數器。",
  "Which best explains why cache memory improves CPU performance?",
  ["It is faster than RAM and keeps recent data", "It is bigger than RAM, so more programs fit", "It keeps its data after the power goes off", "It holds the address of the next instruction"],
  "Cache is much faster than RAM and holds recently or frequently used data and instructions, so the CPU waits for RAM less; it is small and volatile. The next instruction's address is in the program counter.", 0)
F("x-b1-acc", 'B', 1, ['暫存器'], "哪一個通用寄存器常用來暫存 ALU 計算的中間結果？（寫出全名或英文縮寫）",
  "累加器（ACC）是常見的通用寄存器，用來存放 ALU 運算的數據和結果。",
  "Which general-purpose register commonly holds the intermediate results of the ALU's calculations? (Give its name or abbreviation.)",
  "The accumulator (ACC) is a common general-purpose register that holds data and results for the ALU.",
  ['accumulator', 'ACC', '累加器', 'AC'])
M("x-b1-cores-multitask", 'B', 2, ['多核心'], "一部電視盒的 CPU 由 2 核心升級為 4 核心。在播放串流影片的同時，背景仍在下載更新。這次升級如何改善整體效能？",
  ["兩項工作可在不同核心上同時進行", "每個核心的時鐘頻率自動加倍", "影片改由 ALU 而不是 GPU 解碼", "下載的數據改存於快取而非 RAM"],
  "多個核心可並行處理不同的工作（執行緒），前台播放和背景下載互不拖慢；核心數目不會改變時鐘頻率或數據存放的位置。",
  "A TV box's CPU is upgraded from 2 cores to 4. It streams a video while downloading an update in the background. How does the upgrade improve overall performance?",
  ["The two tasks can run on different cores at once", "Every core's clock rate doubles automatically", "The video is decoded by the ALU instead of the GPU", "Downloads are kept in cache instead of RAM"],
  "Several cores can work on different tasks (threads) in parallel, so playback and the background download do not slow each other; the core count does not change the clock rate or where data is kept.", 0)
M("x-b1-vr-gpu", 'B', 2, ['GPU'], "一部 VR 頭戴裝置在顯示精細的 3D 場景時畫面不流暢。以下哪個改善方法最有效？",
  ["換上效能更高的 GPU", "增加 CPU 核心數目", "把 CPU 快取由 4 MB 增至 6 MB", "增加儲存容量"],
  "3D 場景需要大量圖像運算，主要由 GPU 負責；提升 GPU 直接加快圖像處理。增加核心和快取只有間接幫助，儲存容量則無關。",
  "A VR headset stutters when it shows detailed 3D scenes. Which fix is most effective?",
  ["Fit a higher-performance GPU", "Add more CPU cores", "Grow the CPU cache from 4 MB to 6 MB", "Add more storage"],
  "Detailed 3D scenes need heavy graphics work, which the GPU does; a better GPU speeds that up directly. More cores or cache help only indirectly, and storage is irrelevant.", 0)
M("x-b1-rank-fixes", 'B', 3, ['GPU', 'CPU'], "承上題，按改善 3D 遊戲流暢度的**效果由高至低**排列以下方法：\n\n(1) 增加儲存容量\n(2) 換上更強的 GPU\n(3) 增加 CPU 核心數目",
   ["(2) > (3) > (1)", "(3) > (2) > (1)", "(2) > (1) > (3)", "(1) > (3) > (2)"],
   "GPU 直接處理圖像，效果最大；更多 CPU 核心可分擔遊戲邏輯等工作，有一定幫助；儲存容量與運算速度幾乎無關。",
   "Rank these fixes for smoother 3D games, from **most to least effective**:\n\n(1) Add more storage\n(2) Fit a stronger GPU\n(3) Add more CPU cores",
   ["(2) > (3) > (1)", "(3) > (2) > (1)", "(2) > (1) > (3)", "(1) > (3) > (2)"],
   "The GPU does the graphics, so it helps most; extra CPU cores share work such as game logic and help somewhat; storage capacity has almost nothing to do with processing speed.", 0)


# ================================================================ Chapter 2: primary memory and secondary storage
# ---------------------------------------------------------------- multiple choice
M("x-b2-volatile-set", 'B', 1, ['記憶體'], "一個數碼相架拔掉電源後，仍要保留已載入的相片。這些相片應存放在哪種記憶體？",
  ["快閃記憶體", "RAM", "快取記憶體", "寄存器"],
  "快閃記憶體屬非揮發性，斷電後仍保留數據；RAM、快取和寄存器都屬揮發性，斷電便失去內容。",
  "A digital photo frame must keep its loaded photos after it is unplugged. In which kind of memory should the photos be kept?",
  ["Flash memory", "RAM", "Cache memory", "Registers"],
  "Flash memory is non-volatile and keeps data without power; RAM, cache and registers are volatile and lose their contents when power is cut.", 0)
YN("x-b2-rom-write", 'B', 1, ['記憶體', 'ROM'], "一個遊戲在運行時要把新的最高分寫入主記憶體。這個數值會被寫入 ROM 嗎？",
   "ROM 在正常運作時只能讀取，存放韌體；運行中的數據會寫入 RAM（及快取）。",
   "A running game writes a new high score to main memory. Is this value written into ROM?",
   "ROM is read-only in normal use and holds firmware; data from running programs goes to RAM (and cache).", False)
M("x-b2-capacity-order", 'B', 1, ['記憶體', '儲存'], "在一部典型的桌上電腦中，以下哪一項把容量由**小至大**正確排列？",
  ["寄存器 < 快取 < RAM < SSD", "快取 < 寄存器 < SSD < RAM", "RAM < 快取 < 寄存器 < SSD", "SSD < RAM < 快取 < 寄存器"],
  "寄存器只有數百字節，快取以 MB 計，RAM 以數十 GB 計，SSD 則以 TB 計。",
  "In a typical desktop computer, which list orders capacity from **smallest to largest**?",
  ["Registers < cache < RAM < SSD", "Cache < registers < SSD < RAM", "RAM < cache < registers < SSD", "SSD < RAM < cache < registers"],
  "Registers hold a few hundred bytes, cache a few MB, RAM tens of GB and an SSD terabytes.", 0)
YN("x-b2-rom-speed", 'B', 2, ['記憶體', 'ROM'], "在一部典型的桌上電腦中，讀取主機板上的韌體 ROM 晶片比讀取 RAM 更快嗎？",
   "ROM（韌體晶片）的速度遠低於 RAM，所以開機時常把韌體內容複製到 RAM 再執行。速度由快至慢大致是：快取 > RAM > ROM。",
   "In a typical desktop computer, is reading the firmware ROM chip on the motherboard faster than reading RAM?",
   "The ROM (firmware chip) is far slower than RAM, which is why firmware is often copied into RAM at start-up. Roughly: cache > RAM > ROM.", False)
YN("x-b2-cache-module", 'B', 1, ['快取'], "用戶可以像加裝 RAM 一樣，把快取記憶體模組插到主機板上，以增加 CPU 快取嗎？",
   "CPU 快取建在 CPU 晶片內，不能另行加裝；要更大的快取只能更換 CPU。",
   "Can a user add more CPU cache by plugging a cache module into the motherboard, as with RAM?",
   "CPU cache is built into the CPU chip and cannot be added separately; more cache means a different CPU.", False)
M("x-b2-word-address", 'B', 2, ['字長'], "以下哪一項是較長字長的好處？",
  ["可定址更多記憶體", "每條指令一定執行得更快", "程式一定佔用更少記憶體", "不再需要快取記憶體"],
  "較長的字長可處理更大的數值和位址，所以能定址更多記憶體，例如 64 位元系統可使用遠超 4 GB 的 RAM；但單一指令不一定更快，程式亦可能更大。",
  "Which is an advantage of a longer word length?",
  ["More memory can be addressed", "Each instruction always runs faster", "Programs always take less memory", "Cache memory is no longer needed"],
  "A longer word handles bigger numbers and addresses, so more memory can be addressed (a 64-bit system can use far more than 4 GB of RAM); a single instruction is not necessarily faster, and programs may get bigger.", 0)
M("x-b2-drone-ssd", 'B', 2, ['儲存', 'SSD'], "一家航拍機公司為航拍機的機載錄影選用 SSD 而不用硬碟。以下哪些是合理的原因？\n\n(1) 沒有活動部件，較能抵受震動\n(2) 每 GB 成本較低\n(3) 耗電量較低",
  ["只有 (1) 和 (3)", "只有 (1) 和 (2)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "SSD 沒有轉動的碟片，耐震、輕巧、省電；但每 GB 的成本比硬碟高。",
  "A drone company chooses an SSD instead of a hard disk for the drone's on-board recording. Which are sound reasons?\n\n(1) No moving parts, so it copes better with vibration\n(2) Lower cost per GB\n(3) Lower power consumption",
  ["(1) and (3) only", "(1) and (2) only", "(2) and (3) only", "(1), (2) and (3)"],
  "An SSD has no spinning platters, so it is shock-resistant, light and power-saving; but it costs more per GB than a hard disk.", 0)
M("x-b2-optical-decline", 'B', 2, ['儲存', '光碟'], "以下哪一項**不是**光碟（例如 DVD-R）現在較少使用的原因？",
  ["磁鐵很容易洗去光碟的數據", "很多新款筆記簿電腦已沒有光碟機", "容量比快閃記憶體細", "數據傳輸速度較慢"],
  "光碟用激光讀寫，不受磁場影響，所以第一項說法本身是錯的；其餘三項都是光碟式微的原因。",
  "Which is **not** a reason why optical discs (such as DVD-R) are used less today?",
  ["Magnets can easily wipe their data", "Many new notebooks have no optical drive", "Their capacity is small next to flash drives", "Their data transfer is relatively slow"],
  "Optical discs are read and written with a laser and are not affected by magnets, so that statement is false; the other three are real reasons for their decline.", 0)
YN("x-b2-tape-backup", 'B', 1, ['備份', '儲存'], "現今仍有機構使用磁帶來備份大型伺服器的數據嗎？",
   "磁帶每 TB 成本低、可長期保存，又可離線存放於異地，所以仍常用於伺服器備份；NAS 和雲端儲存亦是常見的備份方法。",
   "Do organisations still use magnetic tape today to back up large servers?",
   "Tape is cheap per TB, lasts a long time and can be stored offline and off-site, so it is still common for server backups, alongside NAS and cloud storage.", True)
F("x-b2-bluray-count", 'B', 2, ['儲存單位', '光碟'], "要把 1 TB 的數據備份到容量為 25 GB 的藍光光碟上，最少需要多少張光碟？（以 1 TB = 1024 GB 計算）",
  "1024 ÷ 25 = 40.96，不足一張也要多用一張，所以最少要 41 張。",
  "To back up 1 TB of data onto Blu-ray discs of 25 GB each, at least how many discs are needed? (Take 1 TB = 1024 GB.)",
  "1024 ÷ 25 = 40.96; a part-filled disc still counts, so at least 41 discs.", ['41', '41張', '41 discs'])
M("x-b2-hdd-adv", 'B', 1, ['儲存', '硬碟'], "以下哪一項是硬碟（HDD）相對於 SSD 的優點？",
  ["每 GB 的成本較低", "存取速度較快", "耗電量較低", "較能抵受撞擊"],
  "硬碟每 GB 較便宜，最大容量也較高，損壞時亦較有機會救回部分數據；但速度、耗電和耐撞擊都不及 SSD。",
  "Which is an advantage of a hard disk drive (HDD) over an SSD?",
  ["Lower cost per GB", "Faster access", "Lower power use", "Better shock resistance"],
  "A hard disk is cheaper per GB, comes in higher maximum capacities and a failed one often allows partial recovery; but it is slower, uses more power and is less shock-resistant.", 0)
M("x-b2-capacity-media", 'B', 2, ['儲存'], "把以下儲存媒體按容量由**小至大**排列：\n\n(1) 4.7 GB DVD-R\n(2) 128 GB SD 卡\n(3) 2 TB 硬碟\n(4) 50 GB 雙層藍光光碟",
  ["(1) < (4) < (2) < (3)", "(1) < (2) < (4) < (3)", "(4) < (1) < (2) < (3)", "(1) < (4) < (3) < (2)"],
  "4.7 GB < 50 GB < 128 GB < 2 TB（2048 GB）。",
  "Order these media by capacity from **smallest to largest**:\n\n(1) 4.7 GB DVD-R\n(2) 128 GB SD card\n(3) 2 TB hard disk\n(4) 50 GB dual-layer Blu-ray disc",
  ["(1) < (4) < (2) < (3)", "(1) < (2) < (4) < (3)", "(4) < (1) < (2) < (3)", "(1) < (4) < (3) < (2)"],
  "4.7 GB < 50 GB < 128 GB < 2 TB (2048 GB).", 0)
M("x-b2-usb-vs-cloud", 'B', 2, ['儲存', '雲端'], "以下哪一項是 USB 快閃記憶體相對於雲端儲存的優點？",
  ["沒有互聯網也可開啟檔案", "可在任何地方的任何裝置存取檔案", "即使遺失了快閃記憶體，數據仍在", "可即時增加儲存容量"],
  "USB 快閃記憶體不用上網，數據亦不經網上平台，被黑客入侵的風險較低；其餘三項是雲端儲存的優點。",
  "Which is an advantage of a USB flash drive over cloud storage?",
  ["Files open with no Internet access", "Files can be reached from any device anywhere", "Data survives even if the drive is lost", "Capacity can be increased instantly"],
  "A USB drive needs no Internet and its data never passes through an online platform, so the hacking risk is lower; the other three are advantages of cloud storage.", 0)
M("x-b2-boot-causes", 'B', 3, ['啟動', '儲存'], "電腦室有一部電腦開機特別慢（它的 RAM 很少，系統裝在舊硬碟上）。以下哪些升級**可能**令它開機更快？\n\n(1) 把硬碟換成 SSD\n(2) 換一部解像度更高的顯示器\n(3) 增加 RAM",
  ["只有 (1) 和 (3)", "只有 (1) 和 (2)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "開機要從輔助儲存把操作系統載入 RAM：儲存越快、RAM 越充裕（較少用虛擬記憶體），開機越快。顯示器解像度與開機速度無關。",
  "One computer in the lab boots especially slowly (it has very little RAM and its system is on an old hard disk). Which upgrades **could** make it boot faster?\n\n(1) Replace the hard disk with an SSD\n(2) Fit a higher-resolution monitor\n(3) Add more RAM",
  ["(1) and (3) only", "(1) and (2) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Booting loads the operating system from secondary storage into RAM: faster storage and enough RAM (less virtual memory) mean a faster start. Monitor resolution has nothing to do with it.", 0)
M("x-b2-firmware-update", 'B', 2, ['ROM', '記憶體'], "電腦完成主機板韌體（BIOS／UEFI）更新後，新的韌體儲存在哪裏？",
  ["主機板上的快閃 ROM", "靠電池維持的 CMOS RAM 晶片", "主記憶體（RAM）", "CPU 的 L3 快取"],
  "韌體存於主機板上的 ROM 晶片；現代的 ROM 是快閃 ROM，可在更新時重寫，斷電後仍保留內容。CMOS 只存放日期、開機次序等設定，並非韌體本身。",
  "After a motherboard firmware (BIOS/UEFI) update, where is the new firmware stored?",
  ["Flash ROM on the motherboard", "The battery-backed CMOS RAM chip", "Main memory (RAM)", "The CPU's L3 cache"],
  "Firmware lives in the motherboard's ROM chip; modern ROM is flash ROM, which can be rewritten during an update and keeps its contents without power. CMOS only holds settings such as the date and boot order, not the firmware itself.", 0)
M("x-b2-more-programs", 'B', 1, ['記憶體'], "要讓更多程式可**同時**放在主記憶體中運行，應增加哪一項的容量？",
  ["RAM", "ROM", "CMOS", "CPU 快取"],
  "運行中的程式和數據都要載入 RAM；RAM 越大，可同時開啟的程式越多，也較少用到慢速的虛擬記憶體。快取只存放少量常用數據，不能容納整個程式。",
  "To let more programs sit in main memory and run **at the same time**, which capacity should be increased?",
  ["RAM", "ROM", "CMOS", "CPU cache"],
  "Running programs and their data must be loaded into RAM; more RAM means more programs open at once and less use of slow virtual memory. Cache only holds a little frequently used data, not whole programs.", 0)

# ---------------------------------------------------------------- short questions
M("x-b2-after-post", 'B', 2, ['啟動'], "電腦開機後先進行開機自我測試（POST），檢查主要部件。之後在載入操作系統**之前**，電腦會執行哪個程式？",
  ["啟動程式（bootstrap loader）", "打印機及顯示器驅動程式", "BIOS 設定工具", "全面防毒掃描"],
  "POST 完成後，ROM 中的啟動程式會找出儲存裝置上的操作系統並把它載入 RAM。驅動程式要待操作系統載入後才執行；BIOS 設定工具只在用戶按鍵進入時才出現。",
  "When a computer is switched on it first runs the power-on self-test (POST) to check the main parts. Which program runs next, **before** the operating system is loaded?",
  ["The bootstrap loader", "The printer and display drivers", "The BIOS setup utility", "A full anti-virus scan"],
  "After POST, the bootstrap program in ROM finds the operating system on a storage device and loads it into RAM. Drivers are loaded by the OS afterwards, and the BIOS setup utility only appears if the user presses a key for it.", 0)
F("x-b2-bios", 'B', 1, ['ROM', '啟動'], "存放在 ROM 中、負責開機時測試硬件和啟動電腦的韌體，常用的英文縮寫是甚麼？（4 個字母，或其新一代名稱）",
  "傳統的是 BIOS（基本輸入輸出系統），新一代是 UEFI。",
  "The firmware kept in ROM that tests the hardware and starts the computer is usually known by which abbreviation? (4 letters, or its newer replacement.)",
  "The traditional one is BIOS (Basic Input/Output System); its newer replacement is UEFI.", ['BIOS', 'UEFI'])
YN("x-b2-ram-replace-rom", 'B', 1, ['ROM', '記憶體'], "可以把啟動程式只存放在 RAM 而不用 ROM 嗎？",
   "RAM 屬揮發性，關機後內容消失，下次開機時便沒有程式可執行；啟動程式必須放在非揮發性的 ROM。",
   "Could the start-up (bootstrap) program be kept only in RAM instead of ROM?",
   "RAM is volatile, so its contents vanish at power-off and there would be nothing to run at the next start; the bootstrap program must sit in non-volatile ROM.", False)
_spec_zh = table([["部件", "規格"], ["CPU", "4.2 GHz、6 核心、12 MB"], ["記憶體", "32 GB DDR5 5600 MT/s"], ["儲存", "1 TB NVMe SSD"], ["顯示", "整合式 GPU"]], [110, 260])
_spec_en = table([["Part", "Specification"], ["CPU", "4.2 GHz, 6 cores, 12 MB"], ["Memory", "32 GB DDR5 5600 MT/s"], ["Storage", "1 TB NVMe SSD"], ["Graphics", "Integrated GPU"]], [110, 260])
M("x-b2-spec-12mb", 'B', 1, ['快取', 'CPU'], "下表是一部桌上電腦的部分規格。CPU 一欄中的「12 MB」是指甚麼？",
  ["CPU 快取記憶體", "RAM", "ROM", "SSD 的緩衝區"],
  "CPU 規格中的 MB 數值是快取記憶體的容量；RAM 以 GB 計，列在「記憶體」一欄。",
  "The table shows part of a desktop computer's specification. What does '12 MB' in the CPU row refer to?",
  ["CPU cache memory", "RAM", "ROM", "The SSD's buffer"],
  "The MB figure in a CPU spec is the cache size; RAM is measured in GB and listed in the 'Memory' row.", 0, zf=_spec_zh, ef=_spec_en)
F("x-b2-spec-32gb", 'B', 1, ['記憶體'], "承上表，「記憶體：32 GB DDR5」指的是哪一種主記憶體？（寫出英文縮寫）",
  "DDR5 是 RAM（隨機存取記憶體）的一種，32 GB 是 RAM 的容量。",
  "In the same table, which kind of main memory does 'Memory: 32 GB DDR5' describe? (Give the abbreviation.)",
  "DDR5 is a type of RAM (random access memory), and 32 GB is the RAM capacity.", ['RAM', 'DRAM', 'SDRAM', 'DDR5 RAM'], zf=_spec_zh, ef=_spec_en)
M("x-b2-spec-missing", 'B', 2, ['記憶體', 'ROM'], "承上表，哪一種**主記憶體**沒有列在規格中？",
  ["ROM", "RAM", "快取記憶體"],
  "快取（12 MB）和 RAM（32 GB）都已列出；ROM 雖然每部電腦都有，但一般不列在規格中。",
  "In the same table, which type of **primary memory** is not listed?",
  ["ROM", "RAM", "Cache memory"],
  "Cache (12 MB) and RAM (32 GB) are both listed; every computer has ROM, but it is normally left out of the spec.", 0, zf=_spec_zh, ef=_spec_en)
M("x-b2-rom-omitted", 'B', 2, ['ROM'], "為甚麼電腦規格通常不會列出 ROM？",
  ["它固定在主機板上，不能升級", "每次關機它都會被清空", "它已計入 SSD 的容量", "它的容量已包括在 RAM 數字內"],
  "ROM 焊在主機板上，只存放韌體，容量對用戶選擇電腦沒有影響，也不能升級，所以通常不列出。ROM 是非揮發性的，亦與 SSD、RAM 分開。",
  "Why do computer specifications usually leave out the ROM?",
  ["It is fixed on the board and not upgradable", "It is erased every time the PC shuts down", "It is counted as part of the SSD capacity", "Its size is already included in the RAM figure"],
  "ROM is fixed onto the motherboard and only holds firmware; its size does not matter to buyers and it cannot be upgraded, so it is usually not listed. ROM is non-volatile and separate from the SSD and RAM.", 0)
M("x-b2-ram-holds", 'B', 1, ['記憶體'], "你正在玩一個遊戲。以下哪一項最能描述 RAM 此刻存放的內容？",
  ["CPU 現正使用的指令和數據", "啟動電腦用的韌體", "所有已安裝程式的永久副本", "只有下一條指令的位址"],
  "RAM 暫時存放操作系統和應用程式正在使用的指令與數據；韌體在 ROM，永久副本在輔助儲存，下一條指令的位址在程式計數器。",
  "You are playing a game. Which best describes what the RAM is holding right now?",
  ["Instructions and data the CPU is using now", "The firmware that starts up the computer", "A permanent copy of every installed program", "The address of the next instruction only"],
  "RAM temporarily holds the instructions and data in use by the operating system and apps; firmware is in ROM, permanent copies are on secondary storage and the next address is in the program counter.", 0)
YN("x-b2-ram-less-swap", 'B', 2, ['記憶體', '虛擬記憶體'], "為一部經常開啟大量程式的電腦增加 RAM，可以減少操作系統把數據搬到磁碟上的虛擬記憶體嗎？",
   "RAM 不足時，操作系統會把部分數據搬到磁碟（虛擬記憶體），速度很慢；RAM 增加後可同時容納更多程式，較少需要這樣做。",
   "For a computer that often has many programs open, does adding RAM reduce how much the operating system moves data out to virtual memory on the disk?",
   "When RAM runs short the OS moves data out to the disk (virtual memory), which is slow; with more RAM more programs fit at once, so this happens less.", True)
M("x-b2-ram-match", 'B', 2, ['記憶體'], "一部筆記簿電腦的主機板上焊有 8 GB DDR4-3200 RAM，另有一個空置的 SO-DIMM 插槽。以下哪一條新 RAM 模組最合適？",
  ["8 GB DDR4-3200 SO-DIMM", "16 GB DDR5-5600 SO-DIMM", "8 GB DDR3-1600 SO-DIMM", "8 GB DDR4-3200 桌上電腦 DIMM"],
  "新模組的類型（DDR4）、速度和尺寸（筆記簿電腦用 SO-DIMM）都要與現有 RAM 及插槽相容；DDR3／DDR5 和桌上電腦用的 DIMM 都插不進去。",
  "A notebook has 8 GB of DDR4-3200 RAM soldered to the motherboard and one empty SO-DIMM slot. Which new RAM module is the best choice?",
  ["An 8 GB DDR4-3200 SO-DIMM", "A 16 GB DDR5-5600 SO-DIMM", "An 8 GB DDR3-1600 SO-DIMM", "An 8 GB DDR4-3200 desktop DIMM"],
  "The new module's type (DDR4), speed and size (SO-DIMM for notebooks) must match the existing RAM and slot; DDR3/DDR5 modules and desktop DIMMs will not fit.", 0)
M("x-b2-ssd-what", 'B', 2, ['儲存', 'SSD'], "一部電腦有一個 256 GB SSD 和一個 2 TB 硬碟。以下哪些內容最適合放在 SSD 上？",
  ["操作系統和常用程式", "過去多年的相片封存", "影片的備份副本", "已下載的安裝檔"],
  "SSD 存取速度快，放操作系統和常用程式可縮短開機和載入時間；不常用的大型檔案放在便宜而大容量的硬碟便可。",
  "A computer has a 256 GB SSD and a 2 TB hard disk. Which should go on the SSD?",
  ["The OS and everyday apps", "Photo archives from past years", "Backup copies of videos", "Downloaded installer files"],
  "The SSD is fast, so the OS and common apps start and load quicker; rarely used large files can sit on the cheaper, bigger hard disk.", 0)
M("x-b2-combo-adv", 'B', 2, ['儲存'], "相比只裝一個 4 TB SSD，「1 TB SSD + 3 TB 硬碟」的組合有甚麼主要好處？",
  ["總成本較低", "總容量較大", "所有檔案的存取都更快", "耗電量較低"],
  "兩者總容量相同；組合方案以較便宜的硬碟提供大容量，同時保留 SSD 放操作系統，日後亦可分開升級。硬碟較慢、較耗電。",
  "Compared with a single 4 TB SSD, what is the main benefit of a '1 TB SSD + 3 TB hard disk' combination?",
  ["Lower total cost", "More total capacity", "Faster access to every file", "Lower power use"],
  "Both give the same capacity; the combination uses the cheaper hard disk for bulk space while the SSD still holds the OS, and each can be upgraded separately. The hard disk is slower and uses more power.", 0)
M("x-b2-opt-new-ssd", 'B', 2, ['儲存', 'SSD'], "一位動畫師的內置硬碟快滿了，他考慮加裝一個**內置 SSD**。以下哪一組「優點／缺點」是正確的？",
  ["優點：存取速度快；缺點：每 GB 成本較高", "優點：每 GB 成本最低；缺點：存取速度慢", "優點：可在任何地方上網存取；缺點：需要月費", "優點：存取速度快；缺點：屬揮發性，斷電便失去數據"],
  "SSD 速度快，但每 GB 較貴，而且要花時間把數據搬到新硬碟。SSD 是快閃記憶體，屬非揮發性；「每 GB 最便宜」是硬碟，「上網存取」是雲端。",
  "An animator's internal hard disk is nearly full and he considers adding an **internal SSD**. Which 'advantage / disadvantage' pair is correct?",
  ["Advantage: fast access; disadvantage: higher cost per GB", "Advantage: lowest cost per GB; disadvantage: slow access", "Advantage: reachable anywhere online; disadvantage: monthly fee", "Advantage: fast access; disadvantage: data is lost at power-off"],
  "An SSD is fast but costs more per GB, and moving data across takes time. It uses flash memory, which is non-volatile; 'lowest cost per GB' describes a hard disk and 'reachable online' describes cloud storage.", 0)
M("x-b2-opt-ext-hdd", 'B', 2, ['儲存', '硬碟'], "同一位動畫師考慮改用**外置硬碟**存放舊專案。以下哪一組「優點／缺點」是正確的？",
  ["優點：以低成本得到大容量；缺點：較慢，跌撞會損壞", "優點：比內置 SSD 更快；缺點：容量很小", "優點：沒有活動部件，不怕碰撞；缺點：每 GB 成本高", "優點：自動同步到所有裝置；缺點：必須上網"],
  "外置硬碟每 GB 便宜、容量大，但經 USB 傳輸較慢，而且有轉動的碟片，跌撞會損壞。不怕碰撞的是 SSD，自動同步的是雲端儲存。",
  "The same animator considers an **external hard disk** for old projects. Which 'advantage / disadvantage' pair is correct?",
  ["Advantage: cheap large capacity; disadvantage: slower, damaged if dropped", "Advantage: faster than an internal SSD; disadvantage: small capacity", "Advantage: shock-proof with no moving parts; disadvantage: high cost per GB", "Advantage: syncs to all devices; disadvantage: needs the Internet"],
  "An external hard disk is cheap per GB and large, but slower over USB and, with spinning platters, can be damaged if dropped. Shock-proof describes an SSD and syncing describes cloud storage.", 0)
M("x-b2-opt-cloud", 'B', 2, ['儲存', '雲端'], "同一位動畫師亦考慮訂閱**雲端儲存**服務。以下哪一組「優點／缺點」是正確的？",
  ["優點：有網絡便可隨處存取；缺點：要持續付費", "優點：比內置 SSD 更快；缺點：容量固定", "優點：完全可離線使用；缺點：要購買硬件", "優點：沒有數據外洩風險；缺點：需要網絡"],
  "雲端儲存隨時隨地可用、容量有彈性，但需要網絡、有持續費用，速度受網速限制，數據放在外部平台亦有保安風險。",
  "The same animator also considers subscribing to **cloud storage**. Which 'advantage / disadvantage' pair is correct?",
  ["Advantage: reachable anywhere online; disadvantage: ongoing fees", "Advantage: faster than an internal SSD; disadvantage: capacity is fixed", "Advantage: works fully offline; disadvantage: hardware must be bought", "Advantage: no risk of data leaks; disadvantage: needs the Internet"],
  "Cloud storage works anywhere and scales easily, but it needs the Internet, has ongoing fees, is limited by network speed and, being on an outside platform, carries security risks.", 0)
M("x-b2-tape-offsite", 'B', 2, ['備份'], "一間公司除了把備份放在伺服器房的 NAS 外，每星期還把一盒磁帶送到另一地點存放。這樣做的主要好處是：",
  ["離線異地副本可避過勒索軟件或火災", "磁帶隨機讀取單一檔案比 NAS 快", "磁帶備份每隔數秒自動更新", "職員在家存取磁帶比存取 NAS 方便"],
  "磁帶便宜、適合長期保存，而且離線存放在異地，網絡攻擊或同一地點的災難都不會同時毀掉它；但磁帶只能順序存取，還原單一檔案較慢。",
  "Besides keeping backups on a NAS in the server room, a company sends a box of tapes to another site every week. The main benefit is that:",
  ["offline, off-site copies survive ransomware or fire", "tape gives faster random access to single files than a NAS", "tape backups update automatically every few seconds", "staff can reach tapes from home more easily than a NAS"],
  "Tape is cheap and lasts long, and being offline and elsewhere it cannot be hit by the same cyber-attack or local disaster; but tape is sequential-access, so restoring one file is slow.", 0)
YN("x-b2-nas-offline", 'B', 1, ['網絡儲存', '備份'], "公司的互聯網連線中斷時，職員仍可經辦公室的區域網絡從 NAS 還原檔案嗎？",
   "NAS 位於公司的區域網絡內，不需互聯網；它也沒有長期訂閱費，敏感數據不用交給外部平台。",
   "When the office's Internet connection is down, can staff still restore files from a NAS over the office LAN?",
   "A NAS sits on the local network and needs no Internet; it also has no ongoing subscription and keeps sensitive data away from outside platforms.", True)

# ---------------------------------------------------------------- long question
F("x-b2-read-time", 'B', 3, ['儲存', '硬碟'], "一個硬碟的平均存取時間是 8 ms，數據傳輸率是 150 MB/s。讀取 40 個各 45 MB 的音訊檔案（每個檔案都要一次存取時間）預計共需多少**秒**？",
  "每個檔案：0.008 + 45 ÷ 150 = 0.008 + 0.3 = 0.308 秒；40 × 0.308 = 12.32 秒。",
  "A hard disk has an average access time of 8 ms and a data transfer rate of 150 MB/s. About how many **seconds** does it take to read 40 audio files of 45 MB each (one access time per file)?",
  "Per file: 0.008 + 45 ÷ 150 = 0.008 + 0.3 = 0.308 s; 40 × 0.308 = 12.32 s.", ['12.32', '12.32s', '12.32 s', '12.32秒'])
F("x-b2-card-photos", 'B', 2, ['儲存單位'], "一張 64 GB 的記憶卡最多可以存放多少張 24 MB 的 RAW 相片？（以 1 GB = 1024 MB 計算，只計完整的相片）",
  "64 × 1024 = 65 536 MB；65 536 ÷ 24 = 2730.67，只計完整相片，所以是 2730 張。",
  "At most how many 24 MB RAW photos fit on a 64 GB memory card? (Take 1 GB = 1024 MB and count whole photos only.)",
  "64 × 1024 = 65 536 MB; 65 536 ÷ 24 = 2730.67, so 2730 whole photos.", ['2730', '2 730', '2,730'])
YN("x-b2-dvd-fit", 'B', 3, ['儲存', '光碟'], "一位攝影師要把 70 段各 80 MB 的影片寄給客戶。這些影片可以全部放進**一張** 4.7 GB 的 DVD-R 嗎？（1 GB = 1024 MB）",
   "70 × 80 = 5600 MB = 5600 ÷ 1024 ≈ 5.47 GB，大於 4.7 GB，一張單層 DVD-R 放不下。",
   "A photographer wants to post 70 video clips of 80 MB each to a client. Do they all fit on **one** 4.7 GB DVD-R? (1 GB = 1024 MB)",
   "70 × 80 = 5600 MB = 5600 ÷ 1024 ≈ 5.47 GB, more than 4.7 GB, so one single-layer DVD-R is not enough.", False)
M("x-b2-dvd-against", 'B', 2, ['光碟'], "以下哪一項是**反對**用 DVD-R 把檔案寄給客戶的最有力理由？",
  ["很多客戶的電腦已沒有光碟機", "一張 DVD-R 比 USB 快閃記憶體更貴", "DVD-R 斷電後會失去數據", "收件人可隨意改寫 DVD-R 的內容"],
  "DVD-R 便宜、輕巧，寫入後不能改寫，亦不需電力保存數據；但現今很多電腦沒有光碟機，客戶未必能讀取。",
  "Which is the strongest argument **against** posting files to clients on DVD-R?",
  ["Many clients' PCs no longer have an optical drive", "A DVD-R costs more than a USB flash drive", "DVD-R data is lost when the power is off", "The receiver can freely rewrite a DVD-R's contents"],
  "A DVD-R is cheap and light, cannot be rewritten once burnt and needs no power to keep data; but many computers today have no optical drive, so the client may not be able to read it.", 0)
M("x-b2-cloud-share-risk", 'B', 2, ['雲端'], "攝影師改用雲端儲存，把分享連結傳給客戶下載相片。以下哪一項是這個方法的**缺點**？",
  ["連結外洩，外人亦可下載相片", "每下載一次，相片質素便下降少許", "客戶必須使用與攝影師相同的操作系統", "相片只可在一部裝置上開啟"],
  "雲端分享快捷、成本低，任何裝置都可下載，數碼副本亦不會因下載而變差；但數據放在網上平台，連結外洩或帳戶被入侵都會造成數據保安問題。",
  "The photographer switches to cloud storage and sends clients a share link to download photos. Which is a **disadvantage** of this method?",
  ["A leaked link lets outsiders download the photos", "Each download lowers the photos' quality a little", "Clients must use the same OS as the photographer", "The photos can only be opened on one device"],
  "Cloud sharing is fast and cheap, works on any device, and digital copies do not degrade when downloaded; but the data sits on an online platform, so a leaked link or hacked account becomes a data-security problem.", 0)


# ================================================================ Chapter 3: input and output devices
# ---------------------------------------------------------------- multiple choice
M("x-b3-not-pointing", 'B', 1, ['輸入裝置'], "以下哪一項**不是**指向裝置？",
  ["條碼閱讀器", "數碼輸入板", "軌跡球", "觸式屏幕"],
  "指向裝置用來移動屏幕指標或選取位置，數碼輸入板和觸式屏幕也屬此類；條碼閱讀器只把條碼讀成數字，不能控制指標。",
  "Which of these is **not** a pointing device?",
  ["Barcode reader", "Graphics tablet", "Trackball", "Touch screen"],
  "Pointing devices move an on-screen pointer or pick a position, and graphics tablets and touch screens count too; a barcode reader only turns a barcode into digits and cannot control a pointer.", 0)
M("x-b3-online-lesson", 'B', 1, ['輸入裝置'], "上網課時，老師要聽到學生的提問。這主要靠哪一個裝置？",
  ["學生電腦的麥克風", "學生電腦的揚聲器", "學生電腦的網絡攝影機", "老師電腦的麥克風"],
  "學生的聲音要先由學生那邊的麥克風輸入，再經網絡傳到老師；揚聲器是輸出裝置，網絡攝影機只拍攝影像。",
  "In an online lesson, the teacher needs to hear a student's question. Which device mainly makes this possible?",
  ["The student's microphone", "The student's speakers", "The student's webcam", "The teacher's microphone"],
  "The student's voice must first be input by the microphone on the student's side and then sent over the network; speakers are output devices and a webcam only captures pictures.", 0)
M("x-b3-ocr-dpi", 'B', 2, ['OCR', '輸入裝置'], "用 OCR 把一份字體細小、印刷模糊的舊單張轉成文字時錯漏很多。以下哪項改動最能提高準確度？",
  ["以較高的解像度（dpi）重新掃描", "把影像另存為另一種檔案格式", "改用 48 位元色深掃描", "把影像檔再壓縮得更小"],
  "OCR 要辨認每個字的形狀，解像度越高，細小字體的筆畫越清楚；檔案格式和壓縮對準確度幫助不大，過度壓縮更會降低質素。",
  "OCR on an old leaflet with small, faded print makes many mistakes. Which change helps accuracy most?",
  ["Rescan at a higher resolution (dpi)", "Save the image in another file format", "Scan with 48-bit colour depth", "Compress the image file even more"],
  "OCR must recognise each character's shape, and a higher resolution makes small print sharper; file format barely matters, and heavy compression makes quality worse.", 0)
M("x-b3-pad-controller", 'B', 1, ['輸入裝置', '通訊'], "要把無線遊戲手掣連接到平板電腦，最常用的方式是：",
  ["藍牙", "NFC", "紅外線", "RFID 標籤"],
  "藍牙是平板電腦連接鍵盤、手掣、耳機等周邊裝置最常用的短距離無線技術。NFC 和 RFID 距離只有數厘米，紅外線要對準而且平板很少配備。",
  "The most common way to connect a wireless game controller to a tablet is:",
  ["Bluetooth", "NFC", "Infrared link", "RFID tag"],
  "Bluetooth is the usual short-range wireless link between a tablet and keyboards, controllers or headphones. NFC and RFID only reach a few centimetres, and infrared needs line of sight and is rare on tablets.", 0)
YN("x-b3-webcam-qr", 'B', 1, ['輸入裝置', '二維碼'], "安裝了合適的軟件後，可以用筆記簿電腦的網絡攝影機掃描二維碼（QR code）嗎？",
   "二維碼只是一幅圖案，任何能拍攝影像的裝置（網絡攝影機、數碼相機、手機鏡頭或二維碼閱讀器）配合解碼軟件都能讀取。光標閱讀機則不能。",
   "With suitable software, can a notebook's webcam be used to scan a QR code?",
   "A QR code is just a picture, so any camera (webcam, digital camera, phone camera or a QR reader) with decoding software can read it. An optical mark reader cannot.", True)
M("x-b3-qr-content", 'B', 2, ['二維碼'], "博物館展品說明牌上的二維碼可以**直接**載有甚麼內容？",
  ["一段簡短文字和網址", "一段兩分鐘的高清影片", "一個 50 MB 的 3D 模型檔", "一張原尺寸相片"],
  "二維碼只能容納數千個字元，適合存放文字和 URL；影片、模型或相片要經二維碼中的網址連到網上下載。",
  "A QR code on a museum exhibit label can **directly** contain:",
  ["A short text and a URL", "A two-minute HD video clip", "A 50 MB 3D model file", "A full-resolution photo"],
  "A QR code holds only a few thousand characters, enough for text and a URL; videos, models or photos must be fetched online through a link in the code.", 0)
M("x-b3-bt-mouse", 'B', 2, ['輸入裝置', '通訊'], "小明打算把使用 USB 接收器的 2.4 GHz 無線滑鼠換成藍牙滑鼠。換用後的一個好處是：",
  ["不需要 USB 接收器", "耗電量較低", "永遠不需要配對", "完全沒有輸入延遲"],
  "很多電腦和平板已內置藍牙，藍牙滑鼠可直接配對，不用佔用 USB 埠；但它首次使用要配對，耗電通常亦較高。",
  "Ming is replacing his 2.4 GHz wireless mouse (which uses a USB receiver) with a Bluetooth mouse. One benefit of the switch is:",
  ["No USB receiver is needed", "It uses less battery power", "It never needs to be paired", "It has zero input delay"],
  "Many computers and tablets have Bluetooth built in, so the mouse connects without taking a USB port; it must be paired first and usually uses more battery.", 0)
M("x-b3-plotter-what", 'B', 1, ['打印機', '輸出裝置'], "以下哪種輸出裝置專門製作大幅面的硬複本，例如 A0 尺寸的工程圖？",
  ["繪圖儀", "感熱式打印機", "點陣式打印機", "標籤打印機"],
  "繪圖儀可處理闊幅紙卷，適合列印工程圖、建築圖則和大型海報。",
  "Which output device is made for large-format hardcopies such as A0-size engineering drawings?",
  ["Plotter", "Thermal printer", "Dot-matrix printer", "Label printer"],
  "A plotter takes wide paper rolls and suits engineering drawings, building plans and big posters.", 0)
_scr = svg(420, 270, R(40, 30, 320, 200, fill=BOX2, stroke='currentColor') + R(40, 30, 240, 150, fill=BOX, stroke=GOLD, rx=0)
           + T(160, 110, '1920 × 1200', fill=GOLD, size=15, bold=True) + T(200, 260, '2560', size=14)
           + L(40, 240, 360, 240) + L(40, 234, 40, 246) + L(360, 234, 360, 246) + L(372, 30, 372, 230) + L(366, 30, 378, 30) + L(366, 230, 378, 230)
           + T(395, 135, '1600', size=14))
F("x-b3-screen-area", 'B', 2, ['輸出裝置', '解像度'], "一張 1920 × 1200 的截圖以原尺寸（不縮放）在 2560 × 1600 的屏幕上打開（見下圖）。截圖覆蓋屏幕面積的百分之幾？",
  "(1920 × 1200) ÷ (2560 × 1600) = 2 304 000 ÷ 4 096 000 = 0.5625，即 56.25%。",
  "A 1920 × 1200 screenshot is opened at its actual size (no scaling) on a 2560 × 1600 screen (see the diagram). What percentage of the screen area does it cover?",
  "(1920 × 1200) ÷ (2560 × 1600) = 2 304 000 ÷ 4 096 000 = 0.5625, i.e. 56.25%.", ['56.25', '56.25%'], fig=_scr)
M("x-b3-mfp-spec", 'B', 2, ['打印機'], "以下哪一項**不會**出現在新款多功能打印機的規格表上？",
  ["更新頻率 144 Hz", "支援 Wi-Fi Direct", "掃描色深 48 位元", "列印解像度 1200 dpi"],
  "多功能打印機的規格包括連接方式、掃描色深、列印解像度和速度；更新頻率是顯示器的規格。",
  "Which would **not** appear in a modern multifunction printer's specification?",
  ["Refresh rate 144 Hz", "Wi-Fi Direct support", "Scanning colour depth 48-bit", "Print resolution 1200 dpi"],
  "MFP specs cover connections, scanning colour depth, print resolution and speed; refresh rate is a monitor spec.", 0)
M("x-b3-ppm", 'B', 1, ['打印機'], "學校校務處每天早上 8 時前要印好 3000 頁通告。選購激光打印機時，哪一項規格最重要？",
  ["列印速度（ppm）", "列印解像度（dpi）", "像素密度（ppi）", "對比度"],
  "要在短時間內印大量頁數，最關鍵的是每分鐘可印多少頁（ppm）；dpi 影響質素而非速度，像素密度和對比度是顯示器的規格。",
  "A school office must print 3000 pages of notices before 8 a.m. each day. Which specification matters most when choosing a laser printer?",
  ["Printing speed (ppm)", "Print resolution (dpi)", "Pixel density (ppi)", "Contrast ratio"],
  "Printing many pages quickly depends on pages per minute (ppm); dpi affects quality rather than speed, and pixel density and contrast ratio are monitor specs.", 0)
YN("x-b3-dotmatrix-speed", 'B', 1, ['打印機'], "點陣式打印機的列印速度通常比激光打印機快嗎？",
   "點陣式打印機用針頭逐點撞擊色帶，速度最慢；感熱式較快；激光打印機一次處理整頁，最快。",
   "Is a dot-matrix printer usually faster than a laser printer?",
   "A dot-matrix printer strikes a ribbon dot by dot and is the slowest; thermal is faster, and a laser printer, working a whole page at a time, is fastest.", False)
M("x-b3-ppi-order", 'B', 3, ['輸出裝置', '解像度'], "以下三個顯示器的解像度都是 3840 × 2160。按像素密度（ppi）由**低至高**排列：\n\n(1) 27 吋電腦顯示器\n(2) 13 吋筆記簿電腦屏幕\n(3) 65 吋電視",
  ["(3) < (1) < (2)", "(2) < (1) < (3)", "(1) < (2) < (3)", "(3) < (2) < (1)"],
  "像素數目相同時，屏幕越大，每吋的像素越少：65 吋 < 27 吋 < 13 吋。",
  "All three displays below have a resolution of 3840 × 2160. Order them by pixel density (ppi) from **lowest to highest**:\n\n(1) 27-inch computer monitor\n(2) 13-inch notebook screen\n(3) 65-inch TV",
  ["(3) < (1) < (2)", "(2) < (1) < (3)", "(1) < (2) < (3)", "(3) < (2) < (1)"],
  "With the same number of pixels, a bigger screen has fewer pixels per inch: 65-inch < 27-inch < 13-inch.", 0)
M("x-b3-return-kiosk", 'B', 2, ['輸入裝置', '輸出裝置'], "圖書館的自助還書機最可能使用以下哪些周邊裝置？\n\n(1) RFID 閱讀器\n(2) 感熱式收據打印機\n(3) 觸式屏幕\n(4) 繪圖儀",
  ["只有 (1)、(2) 和 (3)", "只有 (1) 和 (4)", "只有 (2) 和 (3)", "(1)、(2)、(3) 和 (4)"],
  "RFID 閱讀器讀取書內的標籤，觸式屏幕供讀者操作，感熱式打印機列印還書收據；繪圖儀用於大幅面圖則。",
  "Which peripherals would a library's self-service book-return machine most likely use?\n\n(1) RFID reader\n(2) Thermal receipt printer\n(3) Touch screen\n(4) Plotter",
  ["(1), (2) and (3) only", "(1) and (4) only", "(2) and (3) only", "(1), (2), (3) and (4)"],
  "The RFID reader reads the book tags, the touch screen lets readers operate it and the thermal printer prints the receipt; a plotter is for large-format drawings.", 0)
M("x-b3-order-kiosk", 'B', 2, ['輸入裝置', '輸出裝置'], "快餐店的自助點餐機上，哪一個裝置**只**是輸出裝置？",
  ["感熱式取餐單打印機", "非接觸式付款讀卡器", "掃描優惠券的二維碼閱讀器", "觸式屏幕"],
  "打印機只把資料輸出到紙上；讀卡器和二維碼閱讀器是輸入裝置；觸式屏幕既顯示（輸出）又接收觸控（輸入），所以不是「只」輸出。",
  "On a fast-food self-ordering kiosk, which device is **only** an output device?",
  ["Thermal order-slip printer", "Contactless card reader", "Coupon QR-code scanner", "Touch screen"],
  "The printer only puts information onto paper; the card reader and QR scanner are input devices; the touch screen both displays (output) and takes touches (input), so it is not output only.", 0)
M("x-b3-both-io", 'B', 2, ['輸入輸出裝置'], "以下哪些裝置**同時**是輸入及輸出裝置？\n\n(1) 有頭部追蹤功能的 VR 頭戴裝置\n(2) 附有屏幕的繪圖板（手寫屏）\n(3) 外置 SSD\n(4) 實物投影機（文件鏡頭）",
  ["只有 (1) 和 (2)", "只有 (2) 和 (4)", "只有 (1)、(2) 和 (3)", "只有 (3) 和 (4)"],
  "VR 頭戴裝置追蹤頭部動作（輸入）並顯示影像（輸出）；手寫屏接收筆觸（輸入）並顯示畫面（輸出）。外置 SSD 是儲存裝置，實物投影機只把影像輸入電腦。",
  "Which of these are **both** input and output devices?\n\n(1) A VR headset with head tracking\n(2) A pen display (drawing tablet with a screen)\n(3) An external SSD\n(4) A document camera (visualiser)",
  ["(1) and (2) only", "(2) and (4) only", "(1), (2) and (3) only", "(3) and (4) only"],
  "A VR headset tracks head movement (input) and shows images (output); a pen display takes pen strokes (input) and shows the picture (output). An external SSD is storage, and a document camera only sends images in.", 0)

# ---------------------------------------------------------------- short questions
M("x-b3-handwriting-chinese", 'B', 1, ['輸入裝置', '中文輸入'], "相比鍵盤，用手寫板輸入中文的主要優點是：",
  ["不用先學會中文輸入法", "比熟練打字員打字更快", "永遠不會認錯字", "不需要任何辨識軟件"],
  "手寫輸入讓用戶直接寫出字形，由軟件辨認，適合不懂倉頡、速成等輸入法的人；但它通常比熟練打字慢，亦可能認錯字。",
  "Compared with a keyboard, the main advantage of a handwriting pad for entering Chinese is that:",
  ["no Chinese input method must be learnt", "it is faster than a skilled typist", "it never misreads a character", "it needs no recognition software"],
  "Handwriting lets users simply write the character for software to recognise, which suits people who know no input method such as Cangjie; it is usually slower than skilled typing and can misread characters.", 0)
M("x-b3-phone-text-input", 'B', 1, ['輸入裝置'], "以下哪一組「智能手機文字輸入方法 — 所需裝置」的配對是正確的？",
  ["語音輸入 — 麥克風", "語音輸入 — 揚聲器", "手寫輸入 — 鏡頭", "OCR 辨識印刷文字 — 觸式屏幕"],
  "語音輸入用麥克風（揚聲器是輸出）；手寫和虛擬鍵盤用觸式屏幕；OCR 用鏡頭拍攝印刷文字再辨識。",
  "Which pairing of 'smartphone text-input method — device needed' is correct?",
  ["Voice input — microphone", "Voice input — speaker", "Handwriting input — camera", "OCR of printed text — touch screen"],
  "Voice input uses the microphone (the speaker is output); handwriting and the virtual keyboard use the touch screen; OCR uses the camera to capture printed text.", 0)
M("x-b3-voice-weak", 'B', 1, ['輸入裝置', '語音輸入'], "以下哪一項是在手機上使用語音輸入文字的**缺點**？",
  ["在嘈雜的環境中準確度下降", "比手寫輸入更慢", "必須先學會中文輸入法", "必須配合觸式屏幕和觸控筆使用"],
  "語音辨識容易受背景噪音、口音影響；它通常比手寫快，也不用學輸入法或觸控筆。",
  "Which is a **disadvantage** of entering text on a phone by voice?",
  ["Accuracy drops in noisy places", "It is slower than handwriting", "A Chinese input method must be learnt", "It needs a touch screen and stylus"],
  "Speech recognition is thrown off by background noise and accents; it is usually faster than handwriting and needs no input method or stylus.", 0)
M("x-b3-biometric-strong", 'B', 2, ['生物認證'], "以下哪一項是**生物認證**方法，而且一般被視為比聲音識別更安全？",
  ["虹膜識別", "簽名識別", "按鍵節奏識別", "智能咭核對"],
  "虹膜的紋理極獨特又難以複製，比聲音更安全；簽名和按鍵節奏屬行為特徵，較易被模仿；智能咭不是生物特徵。",
  "Which is a **biometric** method generally regarded as more secure than voice recognition?",
  ["Iris recognition", "Signature recognition", "Keystroke-rhythm recognition", "Smart-card check"],
  "An iris pattern is highly unique and hard to copy, so it is more secure than a voice; signatures and typing rhythm are behaviours that are easier to imitate, and a smart card is not biometric.", 0)
YN("x-b3-voice-replay", 'B', 2, ['生物認證', '語音輸入'], "有人播放預先錄下的用戶聲音，有時可以騙過聲音識別門鎖嗎？",
   "這是聲音識別作保安措施的弱點之一；此外，用戶喉嚨痛、聲線改變或環境嘈雜，都可能令系統認不出本人。",
   "Can playing a recording of the user's voice sometimes fool a voice-recognition door lock?",
   "That is one weakness of voice recognition for security; a sore throat, a changed voice or a noisy place can also stop the system recognising the real user.", True)
_mon_rows_zh = [["規格", "型號 P", "型號 Q"], ["屏幕尺寸", "24 吋", "27 吋"], ["(1)", "250 cd/m²", "400 cd/m²"], ["(2)", "92 ppi", "163 ppi"],
                ["更新頻率", "60 Hz", "165 Hz"], ["(3)", "1920 × 1080", "3840 × 2160"], ["反應時間", "5 ms", "1 ms"], ["內置揚聲器", "有", "沒有"]]
_mon_rows_en = [["Spec", "Model P", "Model Q"], ["Screen size", "24 inches", "27 inches"], ["(1)", "250 cd/m²", "400 cd/m²"], ["(2)", "92 ppi", "163 ppi"],
                ["Refresh rate", "60 Hz", "165 Hz"], ["(3)", "1920 × 1080", "3840 × 2160"], ["Response time", "5 ms", "1 ms"], ["Speakers", "Yes", "No"]]
_hl = {(2, 0): BLUE, (3, 0): BLUE, (5, 0): BLUE}
_mon_zh, _mon_en = table(_mon_rows_zh, [130, 150, 150], hl=_hl), table(_mon_rows_en, [130, 150, 150], hl=_hl)
M("x-b3-monitor-terms", 'B', 2, ['輸出裝置', '顯示器'], "下表比較兩款 LED 顯示器。規格 (1)、(2)、(3) 的正確名稱依次是：",
  ["亮度、像素密度、解像度", "對比度、更新頻率、解像度", "亮度、解像度、像素密度", "色深、點距、長寬比"],
  "cd/m² 是亮度單位；ppi（每吋像素）是像素密度；「寬 × 高」像素數目是解像度。",
  "The table compares two LED monitors. The correct names of specs (1), (2) and (3) are:",
  ["brightness, pixel density, resolution", "contrast ratio, refresh rate, resolution", "brightness, resolution, pixel density", "colour depth, dot pitch, aspect ratio"],
  "cd/m² is the unit of brightness; ppi (pixels per inch) is pixel density; 'width × height' in pixels is resolution.", 0, zf=_mon_zh, ef=_mon_en)
F("x-b3-ppi-meaning", 'B', 1, ['顯示器', '解像度'], "承上表，規格 (2) 以「ppi」為單位。ppi 是哪三個英文字的縮寫？",
  "ppi = pixels per inch（每吋像素），用來量度像素密度；數值越高，畫面越細緻。",
  "In the same table, spec (2) is measured in 'ppi'. What does ppi stand for?",
  "ppi = pixels per inch, the unit of pixel density; the higher it is, the finer the picture.",
  ['pixels per inch', 'pixel per inch', '每吋像素', '每英吋像素'], zf=_mon_zh, ef=_mon_en)
M("x-b3-gaming-monitor", 'B', 2, ['顯示器'], "承上表，哪款顯示器較適合玩節奏急速的電腦遊戲？最關鍵的理由是：",
  ["型號 Q：更新頻率較高", "型號 Q：亮度較高", "型號 P：有內置揚聲器", "型號 Q：解像度較高"],
  "快速遊戲最重視更新頻率：165 Hz 每秒可更新 165 次畫面，動作更流暢；亮度、解像度和揚聲器都不是流暢度的關鍵。",
  "In the same table, which monitor suits fast-paced computer games better, and what is the key reason?",
  ["Model Q: higher refresh rate", "Model Q: higher brightness", "Model P: it has built-in speakers", "Model Q: higher resolution"],
  "For fast games the refresh rate matters most: 165 Hz redraws the picture 165 times a second, so motion is smoother; brightness, resolution and speakers are not what makes motion smooth.", 0, zf=_mon_zh, ef=_mon_en)
M("x-b3-car-park-printer", 'B', 1, ['打印機'], "停車場的自助繳費機要列印小張收據。最合適的打印機是：",
  ["感熱式打印機", "噴墨打印機", "激光打印機", "點陣式打印機"],
  "感熱式打印機體積小、不用墨水或色帶，可快速而寧靜地列印小張收據；點陣式需要色帶而且嘈吵，噴墨和激光打印機體積大、要換墨水或碳粉。",
  "A car park's self-service pay station must print small receipts. The most suitable printer is a:",
  ["Thermal printer", "Inkjet printer", "Laser printer", "Dot-matrix printer"],
  "A thermal printer is small, needs no ink or ribbon and prints small receipts quickly and quietly; dot-matrix needs a ribbon and is noisy, and inkjet and laser printers are bulky and need ink or toner.", 0)
M("x-b3-photo-printer", 'B', 1, ['打印機'], "一位插畫家每月只印十多張高質素的彩色作品樣本，並使用專用相紙。最合適的打印機是：",
  ["噴墨打印機", "點陣式打印機", "感熱式打印機", "黑白激光打印機"],
  "噴墨打印機配合專用相紙，可印出色彩細膩的高質素圖像。",
  "An illustrator prints a dozen or so high-quality colour samples of her artwork each month on special photo paper. The most suitable printer is a:",
  ["inkjet printer", "dot-matrix printer", "thermal printer", "black-and-white laser printer"],
  "An inkjet printer on special photo paper gives fine, high-quality colour images.", 0)
M("x-b3-laser-why", 'B', 2, ['打印機'], "一間保險公司每日要列印數千頁黑白文件。選用激光打印機的主要理由是：",
  ["列印速度快，每頁成本低", "可以列印多聯複寫表格", "不需要碳粉", "最適合列印闊幅工程圖"],
  "激光打印機速度高、每頁成本低，適合大量列印；多聯表格要用點陣式，闊幅圖則要用繪圖儀。",
  "An insurance company prints thousands of black-and-white pages every day. The main reason to choose a laser printer is:",
  ["fast printing at a low cost per page", "it can print multi-part carbon forms", "it needs no toner", "it is best for wide engineering drawings"],
  "A laser printer is fast with a low cost per page, ideal for high volumes; multi-part forms need dot-matrix and wide drawings need a plotter.", 0)
M("x-b3-site-plan", 'B', 1, ['打印機'], "一間建築公司要列印 1 米闊的地盤平面圖。應選用：",
  ["繪圖儀", "感熱式打印機", "點陣式打印機", "激光打印機"],
  "繪圖儀可用闊幅紙卷列印大型圖則；一般激光、點陣式和感熱式打印機的紙張闊度都遠遠不足。",
  "A construction company needs to print 1-metre-wide site plans. It should use a:",
  ["plotter", "thermal printer", "dot-matrix printer", "laser printer"],
  "A plotter prints large plans on wide paper rolls; ordinary laser, dot-matrix and thermal printers cannot take paper anywhere near that wide.", 0)
M("x-b3-barcode-data", 'B', 2, ['條碼'], "貨品上的一維條碼（例如 EAN-13）主要儲存甚麼？",
  ["由數字組成的貨品編號", "貨品現時的售價", "貨品名稱及簡短說明", "貨品的細小相片"],
  "一維條碼只儲存一串數字（貨品編號）；售價和說明由 POS 系統按編號在數據庫中查出，所以改價不用重印條碼。",
  "What does a one-dimensional product barcode (such as EAN-13) mainly store?",
  ["A product number made of digits", "The current selling price of the item", "The product name and a short description", "A small photo of the product"],
  "A 1D barcode just stores a string of digits (the product code); the POS system looks up the price and description in its database, so prices change without reprinting barcodes.", 0)
YN("x-b3-qr-more", 'B', 1, ['二維碼', '條碼'], "二維碼可以比一維條碼儲存更多數據，而且可包括英文字母和符號嗎？",
   "二維碼在兩個方向都有資料，可存數千個字元，包括數字、字母和符號；一維條碼通常只存十多個數字。",
   "Can a QR code hold more data than a 1D barcode, including letters and symbols?",
   "A QR code stores data in two directions and can hold thousands of characters, including digits, letters and symbols; a 1D barcode usually holds only a dozen or so digits.", True)
M("x-b3-thermal-pos", 'B', 2, ['打印機'], "一間便利店的收銀機要列印收據。選用**感熱式**打印機的理由是：",
  ["不需更換墨水或色帶", "可列印多聯複寫單據", "印出的字永不褪色", "每頁成本是所有打印機中最低"],
  "感熱式打印機只靠加熱感熱紙顯字，不需墨水，易於維護、寧靜又快；但字跡會隨時間褪色，感熱紙亦不便宜，也不能印複寫單據（那是點陣式的強項）。",
  "A convenience store's till must print receipts. A reason to choose a **thermal** printer is that:",
  ["No ink or ribbon to replace", "It can print multi-part carbon forms", "Its printouts never fade", "It has the lowest cost per page"],
  "A thermal printer just heats special paper, so it needs no ink, is easy to maintain, quiet and fast; but its print fades over time, the paper is not cheap and it cannot do carbon copies (a dot-matrix strength).", 0)
M("x-b3-dotmatrix-why", 'B', 2, ['打印機'], "一間物流公司的送貨單需要一式三份（多聯複寫紙）。應選用哪種打印機？",
  ["點陣式打印機", "感熱式打印機", "噴墨打印機", "激光打印機"],
  "點陣式打印機以針頭撞擊色帶，力度可穿透多聯複寫紙，一次印出多份副本，而且每頁成本低。",
  "A logistics company's delivery notes must come in three copies on multi-part carbon paper. Which printer should it use?",
  ["Dot-matrix printer", "Thermal printer", "Inkjet printer", "Laser printer"],
  "A dot-matrix printer's pins strike the ribbon hard enough to print through multi-part forms in one go, at a low cost per page.", 0)
M("x-b3-kiosk-touch", 'B', 2, ['輸入裝置'], "學校要在禮堂外設一部供訪客查詢的資訊站。相比鍵盤和滑鼠，使用觸式屏幕的優點是：",
  ["易學易用，又節省桌面空間", "輸入長篇文字較快", "可做出滑鼠懸停等更多輸入動作", "比任何鍵盤和滑鼠都便宜"],
  "觸式屏幕直接點選，容易上手又節省空間；鍵盤和滑鼠則打字較快、輸入動作較多（例如懸停），成本亦較低。",
  "A school sets up an information kiosk for visitors outside its hall. An advantage of a touch screen over a keyboard and mouse is that:",
  ["Easy to learn and saves desk space", "Faster for typing long messages", "Allows more actions, such as mouse-over", "Cheaper than any keyboard and mouse"],
  "With a touch screen you tap directly, which is easy to learn and saves space; a keyboard and mouse type faster, allow more actions (such as hovering) and cost less.", 0)
M("x-b3-kbd-mouse-adv", 'B', 2, ['輸入裝置'], "學校的寫作練習工作站需要學生輸入大量英文文字。相比觸式屏幕，使用鍵盤和滑鼠的優點是：",
  ["打字較快、長時間使用較舒適", "佔用較少桌面空間", "初次使用者較易上手", "學生可直接點按屏幕上的答案"],
  "實體鍵盤打字快，手腕較舒適，適合輸入大量文字；觸式屏幕則較節省空間、易學，亦可直接點按。",
  "A school's writing-practice workstations need students to type a lot of English text. An advantage of a keyboard and mouse over a touch screen is that:",
  ["Faster, more comfortable typing", "Takes up less space on the desk", "Easier for first-time users to learn", "Lets pupils tap answers directly"],
  "A physical keyboard is faster and more comfortable for long typing; a touch screen saves space, is easier to learn and lets you tap directly.", 0)
M("x-b3-ai-speaking", 'B', 1, ['輸入裝置', '輸出裝置'], "圖書館的 AI 英語會話練習系統讓學生跟電腦對話。除了顯示器外，哪一組裝置是必需的？",
  ["麥克風和耳機", "網絡攝影機和揚聲器", "麥克風和打印機", "網絡攝影機和耳機"],
  "學生用麥克風把說話輸入系統，用耳機收聽 AI 的回應；網絡攝影機不能收音，揚聲器在圖書館會騷擾別人。",
  "A library's AI English-conversation practice system lets students talk with the computer. Besides the monitor, which pair of devices is essential?",
  ["Microphone and headphones", "Webcam and speakers", "Microphone and printer", "Webcam and headphones"],
  "Students speak into the microphone and hear the AI's replies through headphones; a webcam does not capture speech, and speakers would disturb others in the library.", 0)

# ---------------------------------------------------------------- long question
M("x-b3-tablet-inputs", 'B', 1, ['輸入裝置'], "以下哪一組**只**包括平板電腦上常見的輸入裝置？",
  ["麥克風、鏡頭、光感應器", "麥克風、鏡頭、揚聲器", "鏡頭、閃光燈、光感應器", "麥克風、揚聲器、震動摩打"],
  "麥克風、鏡頭和感應器都把數據輸入平板電腦；揚聲器、震動摩打和閃光燈是輸出；觸式屏幕則兼具輸入和輸出。",
  "Which group contains **only** input devices commonly found on a tablet?",
  ["Microphone, camera, light sensor", "Microphone, camera, speaker", "Camera, flash, light sensor", "Microphone, speaker, vibration motor"],
  "The microphone, camera and sensors send data into the tablet; the speaker, vibration motor and flash are outputs, and the touch screen is both.", 0)
M("x-b3-mirror-wifi", 'B', 2, ['通訊'], "老師想把手機畫面以高清影片質素無線投放到課室另一端的大型顯示屏。最合適的無線技術是：",
  ["Wi-Fi", "藍牙", "NFC", "紅外線"],
  "投放高清畫面需要高頻寬，Wi-Fi 最合適；藍牙頻寬不足以傳送高清影片，NFC 距離只有數厘米，紅外線要對準而且速度慢。",
  "A teacher wants to mirror her phone screen wirelessly, at HD video quality, to a large display across the classroom. The most suitable technology is:",
  ["Wi-Fi", "Bluetooth", "NFC", "Infrared"],
  "Mirroring HD video needs high bandwidth, which Wi-Fi provides; Bluetooth's bandwidth is too low for HD video, NFC only reaches a few centimetres, and infrared needs line of sight and is slow.", 0)
M("x-b3-ext-keyboard", 'B', 1, ['輸入裝置'], "在平板電腦上改用外接藍牙鍵盤，而不用屏幕上的虛擬鍵盤，有甚麼好處？",
  ["整個屏幕都可用來顯示內容", "鍵盤不用電池或充電", "不用配對便能連接", "平板電腦會更省電"],
  "虛擬鍵盤會遮蓋約半個屏幕；外接鍵盤讓整個屏幕顯示內容，打字亦更快、更舒適。不過藍牙鍵盤要配對、要充電，平板的藍牙亦會耗用少許電力。",
  "What is the benefit of using an external Bluetooth keyboard on a tablet instead of the on-screen keyboard?",
  ["The whole screen stays visible", "The keyboard needs no battery or charging", "It connects without any pairing", "The tablet's battery lasts longer"],
  "The on-screen keyboard covers about half the screen; an external one leaves the whole screen for content and is faster and more comfortable. But a Bluetooth keyboard must be paired and charged, and the tablet's Bluetooth uses a little power.", 0)
M("x-b3-face-unlock", 'B', 1, ['生物認證', '輸入裝置'], "平板電腦的「面容解鎖」需要用到哪一個輸入裝置？",
  ["前置鏡頭", "指紋感應器", "麥克風", "距離感應器"],
  "面部識別用前置鏡頭（有些配合紅外線感應器）拍攝用戶面部；指紋感應器用於指紋識別，距離感應器只偵測物件是否靠近。",
  "Which input device does 'face unlock' on a tablet need?",
  ["The front camera", "The fingerprint sensor", "The microphone", "The proximity sensor"],
  "Face recognition uses the front camera (sometimes with an infrared sensor) to capture the face; the fingerprint sensor is for fingerprint recognition and the proximity sensor only detects that something is near.", 0)
M("x-b3-biometric-steps", 'B', 2, ['生物認證'], "以下哪一項正確描述指紋解鎖如何核實用戶身分？",
  ["把指紋特徵轉成數碼數據，再與已儲存的紀錄比對", "把指紋影像傳送到網上資料庫比對", "顯示已儲存的指紋相片讓用戶確認", "把指紋特徵轉成數碼數據，並取代舊紀錄"],
  "生物認證先把身體特徵轉成數碼代碼，再與預先登記並儲存在裝置內的紀錄比較，吻合便解鎖。取代舊紀錄是「登記」而不是「核實」。",
  "Which correctly describes how a fingerprint unlock checks who the user is?",
  ["Features are digitised and matched to a stored template", "The fingerprint image is sent online to a database to match", "The stored fingerprint photo is shown for the user to confirm", "Features are digitised and stored, replacing the old record"],
  "Biometric checks turn a body feature into a digital code and compare it with the record enrolled and stored on the device; a match unlocks it. Replacing the old record would be enrolment, not verification.", 0)


# ================================================================ Chapter 4: system software
# ---------------------------------------------------------------- multiple choice
M("x-b4-cli-disadv", 'B', 1, ['用戶介面'], "以下哪一項是命令行界面（CLI）的**缺點**？",
  ["用戶要記住指令", "它比 GUI 用更多 RAM", "它不能執行批次腳本", "它不能處理複雜的工作"],
  "CLI 學習時間長，用戶要記住指令和格式；但它佔用資源少、方便寫批次腳本，熟手更可用一條指令完成複雜工作。",
  "Which is a **disadvantage** of a command-line interface (CLI)?",
  ["Commands must be memorised", "It uses more RAM than a GUI", "It cannot run batch scripts", "It cannot handle complex tasks"],
  "A CLI takes longer to learn because users must remember commands and their format; but it uses few resources, is easy to script in batches and lets experts do complex jobs with one command.", 0)


def _layers(lab, q):
    b = ''
    for i, t in enumerate(lab):
        y = 10 + i * 62
        is_q = (i == 2)
        b += R(130, y, 220, 34, fill=BOX2 if is_q else BOX, stroke=BLUE if is_q else 'currentColor', dash=is_q)
        b += T(240, y + 22, q if is_q else t, fill=BLUE if is_q else ('currentColor' if i else GOLD), bold=is_q or i == 0)
        if i < len(lab) - 1: b += A(240, y + 36, 240, y + 61, both=True)
    return svg(480, 302, b)


_lay_zh = _layers(["用戶", "用戶界面", "", "操作系統", "硬件"], "？")
_lay_en = _layers(["User", "User interface", "", "Operating system", "Hardware"], "?")
M("x-b4-layers", 'B', 1, ['系統軟件', '應用軟件'], "下圖顯示用戶與電腦硬件之間的層次。標示「？」的一層應是：",
  ["應用軟件", "裝置驅動程式", "韌體（BIOS／UEFI）", "實用程式"],
  "用戶經用戶界面使用應用軟件，應用軟件再經操作系統使用硬件。驅動程式和韌體位於操作系統與硬件之間，實用程式則是協助維護系統的系統軟件。",
  "The diagram shows the layers between a user and the computer hardware. The layer marked '?' should be:",
  ["Application software", "Device driver software", "Firmware (BIOS/UEFI)", "Utility program"],
  "The user works through the user interface with application software, which uses the hardware through the operating system. Drivers and firmware sit between the OS and the hardware, and utilities are system software for maintenance.", 0, zf=_lay_zh, ef=_lay_en)
M("x-b4-software-pick", 'B', 1, ['應用軟件'], "一間診所要：\n\n任務 A：儲存並搜尋過去 20 年的病人預約紀錄\n任務 B：為健康講座製作投影片\n\n最合適的軟件分別是：",
  ["A：數據庫；B：簡報軟件", "A：試算表；B：文書處理", "A：文書處理；B：簡報軟件", "A：數據庫；B：試算表"],
  "大量紀錄的儲存和搜尋要用數據庫；製作投影片用簡報軟件。試算表適合計算和製圖，文書處理適合撰寫文件。",
  "A clinic needs to:\n\nTask A: store and search 20 years of patient appointment records\nTask B: make slides for a health talk\n\nThe most suitable software is:",
  ["A: database; B: presentation", "A: spreadsheet; B: word processor", "A: word processor; B: presentation", "A: database; B: spreadsheet"],
  "Storing and searching many records calls for a database; slides are made with presentation software. Spreadsheets suit calculations and charts, and word processors suit documents.", 0)
M("x-b4-gui-adv", 'B', 1, ['用戶介面'], "以下哪一項是圖形用戶界面（GUI）的優點？",
  ["新用戶學習所需時間較短", "佔用較少系統資源", "較容易以批次腳本自動化", "熟手處理複雜工作較快"],
  "GUI 以圖示和選單操作，新手容易上手；其餘三項都是 CLI 的優點。",
  "Which is an advantage of a graphical user interface (GUI)?",
  ["Shorter learning time for new users", "Uses fewer system resources", "Easier to automate in batch scripts", "Faster for experts doing complex jobs"],
  "A GUI works with icons and menus, so beginners pick it up quickly; the other three are advantages of a CLI.", 0)
YN("x-b4-linux-gui", 'B', 1, ['作業系統', '用戶介面'], "Linux 只有命令行界面，不能使用圖形桌面，對嗎？",
   "Linux 可配合多種圖形桌面環境使用（例如 GNOME、KDE），亦保留命令行；Android 亦是以 Linux 為核心的圖形操作系統。",
   "Linux only has a command-line interface and cannot use a graphical desktop. Is that right?",
   "Linux can run many graphical desktop environments (such as GNOME and KDE) as well as the command line; Android is also a graphical OS built on Linux.", False)
M("x-b4-utility-not-os", 'B', 2, ['公用程式', '作業系統'], "以下哪一項工作是由**實用程式**而不是操作系統的核心功能完成的？",
  ["把檔案壓縮成 ZIP", "把記憶體分配給程式", "安排各程序使用 CPU", "控制周邊裝置"],
  "記憶體管理、程序排程和裝置管理都是操作系統的功能；檔案壓縮、防毒、磁碟重組等則由實用程式負責。",
  "Which job is done by a **utility program** rather than by the operating system's core functions?",
  ["Compressing files into ZIP", "Allocating memory to programs", "Scheduling processes on the CPU", "Controlling peripheral devices"],
  "Memory management, process scheduling and device management are OS functions; file compression, anti-virus and defragmenting are done by utility programs.", 0)
M("x-b4-disk-scan", 'B', 2, ['公用程式'], "某程式檢查磁碟的檔案系統，找出邏輯錯誤（例如遺失的叢集）並加以修正。這是：",
  ["磁碟掃描程式", "磁碟重組程式", "磁碟清理工具", "檔案壓縮程式"],
  "磁碟掃描程式偵測並修正磁碟上的邏輯錯誤；磁碟重組把分散的數據集中存放，磁碟清理刪除不需要的檔案。",
  "A program checks a disk's file system for logical errors (such as lost clusters) and fixes them. It is a:",
  ["disk scanning program", "disk defragmenter", "disk clean-up tool", "file compression utility"],
  "A disk scanner finds and fixes logical errors on a disk; a defragmenter gathers scattered data together, and disk clean-up deletes unneeded files.", 0)
M("x-b4-utility-task", 'B', 2, ['公用程式'], "以下哪一項工作是由**實用程式**完成的？",
  ["把新記憶卡格式化", "把 WAV 歌曲轉換為 MP3", "讓操作系統與新打印機溝通", "調整一張相片的亮度"],
  "格式化（初始化）磁碟或記憶卡是實用程式的工作；音訊格式轉換和修相屬應用軟件，與打印機溝通則靠驅動程式。",
  "Which task is done by a **utility program**?",
  ["Formatting a new memory card", "Converting a WAV song to MP3", "Letting the OS talk to a new printer", "Adjusting a photo's brightness"],
  "Formatting (initialising) a disk or memory card is a utility's job; converting audio formats and editing photos are application software, and talking to a printer needs a driver.", 0)
M("x-b4-abs-realtime", 'B', 2, ['操作模式'], "汽車的防鎖死煞車系統（ABS）必須是實時處理系統，主要原因是：",
  ["對感應器輸入的反應必須即時", "它需要極高的運算能力", "它要處理大量已儲存的駕駛數據", "它要同時處理多段影片"],
  "實時系統的重點是反應時間：車輪感應器的輸入要在數毫秒內處理，否則來不及防止車輪鎖死。運算能力高不等於實時。",
  "A car's anti-lock braking system (ABS) must be a real-time system mainly because:",
  ["its response to sensor input must be immediate", "it needs very high computing power", "it must process a huge amount of stored driving data", "it runs several video streams at once"],
  "Real-time is about response time: wheel-sensor input must be handled within milliseconds or the wheels lock. High computing power alone does not make a system real-time.", 0)
M("x-b4-night-split", 'B', 3, ['操作模式'], "每晚凌晨 1 時，大學系統會自動把當日的研究數據分給 40 部經網絡連接的電腦一同分析。這用了哪些處理模式？\n\n(1) 分散式處理\n(2) 實時處理\n(3) 批次處理",
  ["只有 (1) 和 (3)", "只有 (1)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "把一天的數據累積起來、定時一次處理，是批次處理；由多部聯網電腦協作完成同一工作，是分散式處理。這工作不需即時回應，所以不是實時處理。",
  "Every night at 1 a.m., a university system automatically shares out the day's research data among 40 networked computers that analyse it together. Which processing modes are used?\n\n(1) Distributed processing\n(2) Real-time processing\n(3) Batch processing",
  ["(1) and (3) only", "(1) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Collecting a day's data and processing it at a set time in one go is batch processing; several networked computers working on one job is distributed processing. No instant response is needed, so it is not real-time.", 0)
M("x-b4-parallel-least", 'B', 2, ['操作模式'], "以下哪項工作**最不會**因並行處理而得益？",
  ["用一部打印機逐張列印發票", "為 3D 電影渲染數以千計的畫面", "訓練語音識別模型", "搜尋數十億個網頁"],
  "並行處理把工作分給多個處理器同時進行；逐張經同一部打印機輸出的工作受打印機限制，無法拆開同時做。",
  "Which task would benefit **least** from parallel processing?",
  ["Printing invoices on one printer", "Rendering thousands of frames for a 3D film", "Training a speech-recognition model", "Searching billions of web pages"],
  "Parallel processing splits work across many processors at once; jobs that go one by one through a single printer are limited by the printer and cannot be split.", 0)
M("x-b4-app-sw", 'B', 1, ['應用軟件'], "以下哪一項是**應用軟件**？",
  ["簡報程式", "打印機驅動程式", "防毒及防火牆套件", "磁碟重組程式"],
  "應用軟件讓用戶完成特定工作，例如簡報、文書處理、瀏覽網頁；防毒、防火牆和磁碟重組屬實用程式，驅動程式亦是系統軟件。",
  "Which of these is **application software**?",
  ["A presentation program", "A printer driver", "Anti-virus and firewall suite", "A disk defragmenter"],
  "Application software helps users do a specific job such as presentations, word processing or browsing; anti-virus, firewalls and defragmenters are utilities, and drivers are system software too.", 0)
M("x-b4-server-os", 'B', 2, ['作業系統'], "學校網頁伺服器上的 Linux 同時為大量用戶提供服務，並同時運行多個服務程式。它最適合被描述為：",
  ["多工及多用戶", "多工及單用戶", "單工及多用戶", "單工及單用戶"],
  "多個用戶可同時登入使用（多用戶），而且同時運行多個程式（多工）。一般智能手機的操作系統則屬多工但單用戶。",
  "Linux on a school's web server serves many users at once and runs several services at the same time. It is best described as:",
  ["multi-tasking and multi-user", "multi-tasking and single-user", "single-tasking and multi-user", "single-tasking and single-user"],
  "Many users can use it at the same time (multi-user) and it runs many programs at once (multi-tasking). A typical smartphone OS, by contrast, is multi-tasking but single-user.", 0)
M("x-b4-cross-platform", 'B', 1, ['作業系統', '應用軟件'], "一個筆記程式可在 Windows、macOS、Android 和 iOS 上運行。這種軟件被稱為：",
  ["跨平台", "多工", "向下相容", "開放源碼"],
  "跨平台指同一軟件可在多種操作系統上運行；向下相容指新版本能讀取舊版本的檔案或運行舊程式。",
  "A note-taking app runs on Windows, macOS, Android and iOS. Software like this is described as:",
  ["cross-platform", "multi-tasking", "backward-compatible", "open-source"],
  "Cross-platform means the same software runs on several operating systems; backward-compatible means a new version still works with old files or programs.", 0)

# ---------------------------------------------------------------- short questions
M("x-b4-gui-menus", 'B', 1, ['用戶介面'], "GUI 的哪一項特點讓初次使用的用戶不用記住指令也能找到所需功能？",
  ["選單和圖示", "指令歷史紀錄", "按 Tab 自動完成指令", "批次腳本"],
  "GUI 把功能以選單、圖示和按鈕顯示出來，用戶看見便可點選；指令歷史、自動完成和腳本都是 CLI 的功能，仍要先懂指令。",
  "Which GUI feature lets a first-time user find a function without memorising any command?",
  ["Menus and icons", "Command history", "Tab auto-completion", "Batch scripts"],
  "A GUI shows functions as menus, icons and buttons that users can simply click; command history, auto-completion and scripts are CLI features that still need command knowledge.", 0)
M("x-b4-cli-expert", 'B', 2, ['用戶介面'], "為甚麼經驗豐富的技術員可能偏好使用 CLI？",
  ["輸入指令可更快完成複雜工作", "每個系統設定都有清楚的圖示", "不需要任何指令知識", "它是唯一能開啟檔案的方法"],
  "熟手輸入一條指令（或腳本）便可完成需要在 GUI 中多次點選的複雜工作，而且 CLI 佔用的系統資源較少。",
  "Why might an experienced technician prefer a CLI?",
  ["Typed commands do complex jobs faster", "It shows a clear icon for every system setting", "It needs no knowledge of commands", "It is the only way to open files"],
  "An expert can type one command (or script) to do a complex job that would take many clicks in a GUI, and a CLI uses fewer system resources.", 0)
M("x-b4-cli-job", 'B', 2, ['用戶介面'], "以下哪項工作最適合用 CLI 腳本完成？",
  ["按規則重新命名 5000 張相片", "為開放日設計海報", "以拖放方式剪輯影片", "為通訊挑選字型"],
  "大量重複、有規律的工作（例如批量改名、批量開設帳戶）用一條指令或腳本便可完成；設計和剪輯需要看到畫面，較適合 GUI。",
  "Which job is best done with a CLI script?",
  ["Renaming 5000 photos by a pattern", "Designing a poster for open day", "Trimming a video by dragging clips", "Choosing fonts for a newsletter"],
  "Large, repetitive, rule-based jobs (such as bulk renaming or creating many accounts) take one command or script; design and editing need to see the result, which suits a GUI.", 0)
M("x-b4-canteen-os", 'B', 2, ['作業系統'], "學校的網上訂飯系統要同時接收訂單、列印廚房單和更新存貨。為甚麼它的伺服器需要**多工**操作系統？",
  ["要同時處理多項工作", "很多用戶共用同一個帳戶", "要在多種硬件平台上運行", "需要圖形用戶界面"],
  "多工指同時運行多個程式或工作；容許大量學生同時登入則是「多用戶」。在多種平台運行是跨平台，與多工無關。",
  "A school's online lunch-ordering system must take orders, print kitchen slips and update stock at the same time. Why does its server need a **multi-tasking** operating system?",
  ["It must handle several jobs at once", "Many users share one account", "It must run on many hardware platforms", "It needs a graphical interface"],
  "Multi-tasking means running several programs or jobs at the same time; letting many students log in at once is 'multi-user'. Running on many platforms is cross-platform, a different idea.", 0)
M("x-b4-app-versions", 'B', 2, ['作業系統', '應用軟件'], "為甚麼學校的流動應用程式要分別推出 Android 版和 iOS 版？",
  ["不同的流動操作系統需要各自的版本", "一個版本給老師，一個給學生", "iOS 不能安裝任何第三方應用程式", "每個版本支援不同的語言"],
  "Android 和 iOS 是不同的操作系統，程式要分別為它們編譯（或用跨平台工具製作）才能運行。",
  "Why does a school release separate Android and iOS versions of its mobile app?",
  ["Each mobile OS needs its own build", "One is for teachers, one for students", "iOS cannot install third-party apps", "Each version supports a different language"],
  "Android and iOS are different operating systems, so an app must be built for each (or made with a cross-platform tool) to run.", 0)
M("x-b4-os-functions", 'B', 2, ['作業系統'], "以下哪一組**全部**都是操作系統的功能？",
  ["記憶體、檔案及裝置管理", "檔案管理、掃描病毒、磁碟清理", "裝置管理、瀏覽網頁、文書處理", "記憶體管理、檔案壓縮、磁碟重組"],
  "操作系統負責記憶體、檔案、裝置、網絡和用戶界面管理；掃描病毒、磁碟清理、壓縮和重組是實用程式，瀏覽網頁和文書處理是應用軟件。",
  "Which list contains **only** operating system functions?",
  ["Memory, file and device management", "File management, virus scanning, disk clean-up", "Device management, web browsing, word processing", "Memory management, file compression, defragmenting"],
  "The OS manages memory, files, devices, networking and the user interface; virus scanning, clean-up, compression and defragmenting are utilities, and browsing and word processing are applications.", 0)
M("x-b4-old-program", 'B', 2, ['作業系統'], "一個為 16 位元舊版 Windows 編寫的程式，無法在新電腦的 64 位元 Windows 上安裝。最可能的原因是：",
  ["它與新的操作系統不相容", "新電腦的 RAM 太大", "新 CPU 的時鐘頻率太高", "SSD 比舊硬碟快太多"],
  "軟件是為某個操作系統而寫的；64 位元 Windows 不能執行 16 位元程式，所以是相容性問題，與硬件規格高低無關。",
  "A program written for an old 16-bit version of Windows will not install on a new computer running 64-bit Windows. The most likely reason is:",
  ["it does not support the new OS", "the new computer has too much RAM", "the new CPU's clock rate is too high", "the SSD is much faster than the old hard disk"],
  "Software is written for a particular operating system; 64-bit Windows cannot run 16-bit programs, so this is a compatibility problem, not one of hardware being too powerful.", 0)
M("x-b4-jvm", 'B', 2, ['系統軟件'], "Java 虛擬機（JVM）的主要功能是：",
  ["在不同操作系統上執行 Java 位元組碼", "讓任何舊程式都能在新操作系統上運行", "建立可安裝客體操作系統的虛擬機", "用 GPU 加快所有程式的速度"],
  "Java 程式先編譯成位元組碼，再由各平台上的 JVM 執行，所以同一 Java 程式毋須修改便可在不同操作系統上運行。建立虛擬機器的是虛擬化軟件。",
  "The main function of a Java Virtual Machine (JVM) is to:",
  ["run Java bytecode on different operating systems", "let any old program run on a new OS", "create virtual machines for guest OSs", "speed up all programs using the GPU"],
  "Java programs are compiled to bytecode, which the JVM on each platform runs, so one Java program works on different OSs without changes. Creating virtual machines is what virtualisation software does.", 0)
YN("x-b4-jvm-fix", 'B', 2, ['系統軟件', '作業系統'], "一個以 C++ 為舊版操作系統編寫的遊戲無法在新操作系統上運行。安裝 JVM 可以解決這個問題嗎？",
   "JVM 只執行 Java 位元組碼；這個遊戲不是 Java 程式，安裝 JVM 不能解決它與操作系統不相容的問題。",
   "A game written in C++ for an old operating system will not run on a new one. Will installing a JVM fix this?",
   "A JVM only runs Java bytecode; this game is not a Java program, so a JVM does nothing for its incompatibility with the OS.", False)
M("x-b4-data-recovery", 'B', 1, ['公用程式'], "你不小心清空了資源回收筒，刪除了重要檔案。哪一種實用程式**有機會**把檔案救回？",
  ["數據恢復程式", "磁碟重組程式", "磁碟清理工具", "檔案壓縮程式"],
  "數據恢復程式可救回誤刪或損壞的數據；磁碟重組和清理反而可能覆寫舊數據，降低救回的機會。",
  "You accidentally emptied the recycle bin and deleted important files. Which utility **might** get them back?",
  ["Data recovery utility", "Disk defragmenter", "Disk clean-up tool", "File compression utility"],
  "A data recovery utility can restore deleted or corrupted data; defragmenting or cleaning up may overwrite the old data and make recovery less likely.", 0)
YN("x-b4-uninstaller", 'B', 1, ['公用程式'], "解除安裝程式會把應用程式連同相關的系統檔案和設定一併移除，而不只是刪除桌面捷徑嗎？",
   "只刪除捷徑，程式本身和相關檔案仍留在磁碟上；解除安裝程式會移除程式及其相關檔案和設定。",
   "Does a program uninstaller remove an application together with its related system files and settings, rather than just deleting its desktop shortcut?",
   "Deleting a shortcut leaves the program and its files on the disk; an uninstaller removes the program along with its related files and settings.", True)
M("x-b4-firewall", 'B', 1, ['公用程式', '保安'], "哪一種軟件監察電腦的網絡傳入及傳出流量，並阻擋未經授權的連線？",
  ["軟件防火牆", "防毒掃描程式", "數據恢復程式", "網絡卡驅動程式"],
  "防火牆按規則控制網絡流量，阻止未經授權的存取；防毒程式掃描檔案中的惡意軟件，驅動程式只讓操作系統使用網絡卡。",
  "Which software monitors a computer's incoming and outgoing network traffic and blocks unauthorised connections?",
  ["Software firewall", "Anti-virus scanner", "Data recovery utility", "Network card driver"],
  "A firewall controls network traffic by rules and blocks unauthorised access; anti-virus scans files for malware, and a driver only lets the OS use the network card.", 0)
M("x-b4-sysmon", 'B', 1, ['公用程式'], "哪一種工具顯示每個運行中的程式使用了多少 CPU、記憶體和磁碟資源？",
  ["系統監控軟件", "磁碟掃描程式", "磁碟清理工具", "磁碟重組程式"],
  "系統監控軟件（例如工作管理員）監察系統效能和資源使用情況，方便找出拖慢電腦的程式。",
  "Which tool shows how much CPU, memory and disk each running program is using?",
  ["System monitor", "Disk scanner", "Disk clean-up", "Disk defragmenter"],
  "A system monitor (such as Task Manager) tracks performance and resource use, helping to find the programs that slow the computer down.", 0)
M("x-b4-virtualisation", 'B', 2, ['系統軟件', '虛擬化'], "虛擬化軟件讓一部實體電腦可以：",
  ["以虛擬機器同時運行多個操作系統", "以比實體硬件更快的速度運行程式", "把磁碟當作額外的 RAM 使用", "在任何操作系統上執行 Java 程式"],
  "虛擬化軟件建立多部虛擬機器，各自運行一個客體操作系統。把磁碟當 RAM 用是虛擬記憶體，執行 Java 程式的是 JVM，虛擬機器亦不會比實體硬件更快。",
  "Virtualisation software lets one physical computer:",
  ["run several OSs as virtual machines", "run programs faster than on real hardware", "use the disk as extra RAM", "run Java programs on any OS"],
  "Virtualisation software creates virtual machines, each running a guest OS. Using the disk as RAM is virtual memory, running Java is the JVM's job, and a VM is not faster than the real hardware.", 0)
M("x-b4-guest-os", 'B', 2, ['虛擬化'], "老師的 Mac 電腦（macOS）已安裝虛擬化軟件。她想在課堂上示範 Windows 和 Linux，還需要安裝甚麼？",
  ["Windows 和 Linux 作為客體操作系統", "甚麼都不用，虛擬化軟件已包括所有操作系統", "為每個操作系統加裝一顆 CPU", "Windows、Linux 和 macOS 作為客體操作系統"],
  "虛擬化軟件只提供虛擬機器，客體操作系統要另外安裝；macOS 是主機操作系統，已經在運行，不用再裝。",
  "A teacher's Mac (running macOS) has virtualisation software installed. To demonstrate Windows and Linux in class, what else must she install?",
  ["Windows and Linux as guest OSs", "Nothing; the software includes every OS", "An extra CPU for each OS", "Windows, Linux and macOS as guest OSs"],
  "Virtualisation software only provides the virtual machines; each guest OS must be installed separately. macOS is the host OS and is already running.", 0)

# ---------------------------------------------------------------- long question
M("x-b4-av-steps", 'B', 2, ['防毒軟件'], "把防毒軟件處理一個檔案的步驟按次序排列：\n\n(1) 清除檔案中的惡意軟件；如未能清除，便隔離或刪除檔案\n(2) 掃描檔案，與病毒定義檔案中的特徵比對\n(3) 發現吻合的特徵，向用戶報告",
  ["(2) → (3) → (1)", "(3) → (2) → (1)", "(2) → (1) → (3)", "(1) → (2) → (3)"],
  "先掃描比對病毒定義檔案，找到吻合便報告，再嘗試清除；清除不了才隔離或刪除受感染的檔案。",
  "Put the steps anti-virus software takes with a file in order:\n\n(1) Remove the malware from the file, or quarantine/delete the file if it cannot be removed\n(2) Scan the file and compare it with the signatures in the virus definition file\n(3) Find a matching signature and report it to the user",
  ["(2) → (3) → (1)", "(3) → (2) → (1)", "(2) → (1) → (3)", "(1) → (2) → (3)"],
  "First scan and compare with the virus definitions, report a match, then try to clean the file; only if that fails is the infected file quarantined or deleted.", 0)
M("x-b4-av-update", 'B', 1, ['防毒軟件'], "為甚麼要經常更新防毒軟件？",
  ["令它認得最近出現的惡意軟件", "令它可修復因磁碟錯誤而損壞的檔案", "令它比舊版本運行得更快", "令它可在掃描時順便重組檔案"],
  "新的惡意軟件不斷出現，防毒軟件要靠最新的病毒定義（特徵）才能認出它們；修復磁碟錯誤是磁碟掃描程式的工作。",
  "Why must anti-virus software be updated often?",
  ["So its definitions include the newest malware", "So it can repair files damaged by disk errors", "So it runs faster than the old version", "So it can defragment files while scanning"],
  "New malware appears all the time, and anti-virus software can only recognise it with up-to-date virus definitions (signatures); fixing disk errors is a disk scanner's job.", 0)
M("x-b4-weekly-batch", 'B', 2, ['操作模式'], "每逢星期五晚上，技術員讓腳本為全部電腦一次過安裝所有待安裝的更新，並進行全面掃描。這屬於哪種處理模式？",
  ["批次處理", "實時處理", "分散式處理", "並行處理"],
  "把一段時間累積的工作集中在指定時間一次過完成，就是批次處理；這些工作不需即時回應。",
  "Every Friday night a technician lets a script install all waiting updates and run full scans on every computer in one go. Which processing mode is this?",
  ["Batch processing", "Real-time processing", "Distributed processing", "Parallel processing"],
  "Collecting jobs over a period and running them together at a set time is batch processing; none of it needs an instant response.", 0)
M("x-b4-cleanup", 'B', 1, ['公用程式'], "哪一種實用程式會刪除暫存檔案和清空快取，以騰出儲存空間？",
  ["磁碟清理", "磁碟重組程式", "磁碟掃描程式", "檔案壓縮程式"],
  "磁碟清理找出並刪除暫存檔案、回收筒內容等不需要的檔案；壓縮只把檔案縮小，並不刪除它們。",
  "Which utility deletes temporary files and empties caches to free up storage space?",
  ["Disk clean-up", "Disk defragmenter", "Disk scanning program", "File compression"],
  "Disk clean-up finds and deletes unneeded files such as temporary files and the recycle bin; compression only makes files smaller without removing them.", 0)
YN("x-b4-defrag-logical", 'B', 2, ['公用程式'], "要修正 SSD 上檔案系統的邏輯錯誤，應使用磁碟重組程式嗎？",
   "修正邏輯錯誤要用磁碟掃描程式；磁碟重組只把分散的數據重新集中，而且 SSD 根本不需要重組。",
   "To fix logical errors in an SSD's file system, should you use a disk defragmenter?",
   "Fixing logical errors needs a disk scanning program; a defragmenter only gathers scattered data together, and SSDs do not need defragmenting anyway.", False)
M("x-b4-32-64", 'B', 2, ['作業系統', '字長'], "同一個操作系統的 32 位元版本和 64 位元版本，主要分別是：",
  ["兩者為不同字長的 CPU 而設計", "64 位元版本只可安裝在伺服器", "64 位元版本需要 64 核心的 CPU", "32 位元版本不能使用圖形界面"],
  "32／64 位元指操作系統配合的字長；64 位元版本可處理更大的數值，並使用遠超 4 GB 的 RAM。位元數與核心數無關。",
  "The main difference between the 32-bit and 64-bit versions of the same OS is that:",
  ["they are built for CPUs of different word lengths", "the 64-bit version can only be installed on servers", "the 64-bit version needs a 64-core CPU", "the 32-bit version cannot use a GUI"],
  "32/64-bit refers to the word length the OS is built for; the 64-bit version handles bigger values and can use far more than 4 GB of RAM. Bits have nothing to do with the number of cores.", 0)
M("x-b4-macos-linux", 'B', 1, ['作業系統'], "以下哪一項關於 macOS 和 Linux 的陳述是正確的？",
  ["Linux 是開放源碼，macOS 是專有軟件", "macOS 是開放源碼，Linux 是專有軟件", "兩者都是由 Apple 出售的專有軟件", "兩者都只有命令行界面"],
  "Linux 的源碼公開，任何人可修改和發布；macOS 由 Apple 擁有，源碼不公開。兩者都有圖形界面。",
  "Which statement about macOS and Linux is correct?",
  ["Linux is open-source; macOS is proprietary", "macOS is open-source; Linux is proprietary", "Both are proprietary products sold by Apple", "Both only have a command-line interface"],
  "Linux's source code is public and anyone may modify and share it; macOS is owned by Apple and its source is closed. Both have graphical interfaces.", 0)
M("x-b4-win-mac", 'B', 2, ['作業系統'], "以下哪一項關於 Windows 和 macOS 的陳述是正確的？",
  ["macOS 正式只支援 Apple 的電腦", "Windows 只能安裝在微軟自家的電腦上", "macOS 沒有圖形用戶界面", "Windows 是免費的開放源碼軟件"],
  "Windows 可安裝在不同品牌的電腦上；macOS 只正式支援 Apple 自家硬件。兩者都是有圖形界面的專有操作系統。",
  "Which statement about Windows and macOS is correct?",
  ["macOS officially runs only on Apple computers", "Windows can only be installed on Microsoft's own computers", "macOS has no graphical user interface", "Windows is free, open-source software"],
  "Windows can be installed on computers from many brands; macOS is only officially supported on Apple's own hardware. Both are proprietary OSs with graphical interfaces.", 0)


# ================================================================ Integrated exercise (chapters 1-4)
# ---------------------------------------------------------------- multiple choice
M("x-bi-clock-unit", 'B', 1, ['時脈'], "某 CPU 的規格寫着「時鐘頻率：4.5 ___」。空格應填哪個單位？",
  ["GHz", "GB", "GBps", "MIPS"],
  "時鐘頻率以赫茲（Hz）量度，4.5 GHz 即每秒 45 億個周期。GB 是容量，GBps 是傳輸率，MIPS 是每秒百萬條指令。",
  "A CPU's specification says 'Clock rate: 4.5 ___'. Which unit fills the blank?",
  ["GHz", "GB", "GBps", "MIPS"],
  "Clock rate is measured in hertz (Hz); 4.5 GHz is 4.5 billion cycles a second. GB is capacity, GBps is transfer rate and MIPS is millions of instructions per second.", 0)
M("x-bi-before-decode", 'B', 1, ['機器週期'], "在機器周期中，緊接在「譯碼」**之前**的是哪一個階段？",
  ["提取", "執行", "儲存"],
  "次序是提取 → 譯碼 → 執行 → 儲存，所以譯碼之前是提取。",
  "In the machine cycle, which stage comes immediately **before** decode?",
  ["Fetch", "Execute", "Store"],
  "The order is fetch → decode → execute → store, so fetch comes before decode.", 0)
M("x-bi-ips-factors", 'B', 2, ['CPU', '時脈'], "以下哪些因素**直接**決定 CPU 每秒可執行的指令總數？\n\n(1) SSD 容量\n(2) 核心數目\n(3) 時鐘頻率\n(4) 顯示器解像度",
  ["只有 (2) 和 (3)", "只有 (3)", "只有 (1)、(2) 和 (3)", "只有 (2)、(3) 和 (4)"],
  "時鐘頻率決定每秒的周期數，核心數目決定可同時執行的指令數；SSD 容量只影響可儲存多少數據，顯示器解像度與 CPU 無關。",
  "Which factors **directly** set the total number of instructions a CPU can execute per second?\n\n(1) SSD capacity\n(2) Number of cores\n(3) Clock rate\n(4) Monitor resolution",
  ["(2) and (3) only", "(3) only", "(1), (2) and (3) only", "(2), (3) and (4) only"],
  "The clock rate sets the cycles per second and the number of cores sets how many instructions run at once; SSD capacity only affects how much can be stored, and monitor resolution has nothing to do with the CPU.", 0)
YN("x-bi-gpu-typing", 'B', 1, ['GPU'], "加裝了獨立顯示卡（GPU）後，在文書處理軟件中打字會明顯變快嗎？",
   "GPU 加快的是圖像渲染、影片剪輯等大量並行運算；打字幾乎不需要運算，所以分別不大。",
   "After fitting a dedicated graphics card (GPU), will typing in a word processor become noticeably faster?",
   "A GPU speeds up heavy parallel work such as rendering and video editing; typing needs almost no processing, so it makes little difference.", False)
F("x-bi-addr-24", 'B', 2, ['匯流排'], "某電腦的位址匯流排有 24 條線，每個記憶體位置存放 1 字節。它最多可定址多少 **MB** 記憶體？（1 MB = 2²⁰ 字節）",
  "2²⁴ 個位置 × 1 字節 = 2²⁴ 字節；2²⁴ ÷ 2²⁰ = 2⁴ = 16 MB。",
  "A computer's address bus has 24 lines, and each memory location holds 1 byte. At most how many **MB** of memory can it address? (1 MB = 2²⁰ bytes)",
  "2²⁴ locations × 1 byte = 2²⁴ bytes; 2²⁴ ÷ 2²⁰ = 2⁴ = 16 MB.", ['16', '16MB', '16 MB'])
M("x-bi-direct-access", 'B', 2, ['儲存', '存取方式'], "以下哪些儲存媒體支援**直接存取**？\n\n(1) 藍光光碟\n(2) 磁帶\n(3) SD 記憶卡",
  ["只有 (1) 和 (3)", "只有 (2)", "只有 (1) 和 (2)", "(1)、(2) 和 (3)"],
  "光碟的讀寫頭可直接移到所需位置，快閃記憶卡亦可直接讀取任何位置；磁帶要由頭捲到所需位置，只能順序存取。",
  "Which of these storage media support **direct access**?\n\n(1) Blu-ray disc\n(2) Magnetic tape\n(3) SD memory card",
  ["(1) and (3) only", "(2) only", "(1) and (2) only", "(1), (2) and (3)"],
  "An optical drive's head can jump straight to any position and a flash card can read any location directly; tape must be wound along, so it is sequential-access only.", 0)
YN("x-bi-blockchain", 'B', 2, ['區塊鏈'], "一筆交易記錄在區塊鏈後，單一參與者可以輕易修改它嗎？",
   "區塊鏈的數據分散儲存在很多節點，每個區塊又連着前一個區塊的雜湊值，改動一筆紀錄會被其他節點發現，所以交易記錄後幾乎不能被竄改。",
   "Once a transaction is recorded in a blockchain, can a single participant easily change it?",
   "Blockchain data is spread across many nodes and each block is linked to the previous block's hash, so a changed record would be spotted by the others; recorded transactions are practically tamper-proof.", False)
M("x-bi-usb-vs-hdd", 'B', 2, ['儲存'], "學生每天把檔案帶來帶去學校。相比便攜式硬碟，選用 USB 快閃記憶體的主要原因是：",
  ["它較能抵受碰撞", "它的容量一定比硬碟大", "它每 GB 的成本較低", "只有快閃記憶體可以重寫"],
  "快閃記憶體沒有活動部件，放在書包中較不怕跌撞；但硬碟每 GB 較便宜、容量較大，而且兩者都可重寫。",
  "A student carries files between home and school every day. The main reason to choose a USB flash drive over a portable hard disk is that:",
  ["it copes better with knocks", "it always holds more data than a hard disk", "it costs less per GB of storage", "only a flash drive can be rewritten"],
  "Flash memory has no moving parts, so it survives a school bag better; but a hard disk is cheaper per GB and larger, and both can be rewritten.", 0)
M("x-bi-editor-storage", 'B', 2, ['儲存'], "一位影片剪接師每天都要剪輯合共 3 TB 的高清片段。以下哪一個儲存方案最合適？",
  ["一個 4 TB 外置硬碟", "一盒 20 TB 的磁帶", "一個 512 GB USB 快閃記憶體", "剩餘空間剛好 3 TB 的內置硬碟"],
  "每天要存取的大量數據需要直接存取而且有足夠空間的裝置。磁帶只能順序存取，不適合日常剪輯；快閃記憶體容量不足；剛好 3 TB 的空間沒有餘地存放新片段。",
  "A video editor works every day with 3 TB of HD footage in total. Which storage option is most suitable?",
  ["A 4 TB external hard disk", "A 20 TB tape cartridge", "A 512 GB USB flash drive", "An internal disk with exactly 3 TB free"],
  "Daily work on lots of data needs direct access and enough room. Tape is sequential-access and unsuited to daily editing, the flash drive is too small, and exactly 3 TB free leaves no space for new footage.", 0)
YN("x-bi-ssd-programs", 'B', 2, ['SSD', '記憶體'], "把筆記簿電腦的硬碟換成 SSD 後，便可以同時開啟更多程式嗎？",
   "SSD 令開機和載入程式更快，亦較省電；但可同時開啟多少程式取決於 RAM 的容量。",
   "If a notebook's hard disk is replaced with an SSD, can it keep more programs open at the same time?",
   "An SSD makes booting and loading faster and saves power; how many programs can be open at once depends on the amount of RAM.", False)
M("x-bi-accurate-entry", 'B', 2, ['輸入裝置'], "以下哪一種數據輸入方法通常最準確？",
  ["掃描二維碼", "用鍵盤打字", "以 OCR 辨識手寫文字", "語音識別"],
  "二維碼由機器直接解碼，並帶有錯誤校正，準確度最高；打字會有人為錯誤，手寫 OCR 和語音識別的錯誤率更高。",
  "Which data-entry method is usually the most accurate?",
  ["Scanning a QR code", "Typing on a keyboard", "OCR of handwritten text", "Speech recognition"],
  "A QR code is decoded by machine and has built-in error correction, so it is the most accurate; typing has human errors, and handwriting OCR and speech recognition make even more.", 0)
YN("x-bi-poster-dotmatrix", 'B', 1, ['打印機'], "點陣式打印機適合用來列印大幅彩色海報嗎？",
   "點陣式打印機適合多聯複寫單據，列印質素低、紙張闊度有限；大幅海報應用繪圖儀（闊幅打印機）。",
   "Is a dot-matrix printer a good choice for printing large colour posters?",
   "A dot-matrix printer suits multi-part forms, with low print quality and limited paper width; large posters need a plotter (wide-format printer).", False)
M("x-bi-wired-panel", 'B', 1, ['通訊'], "以下哪一種是把筆記簿電腦連接到課室互動顯示屏的**有線**方式？",
  ["HDMI 線", "Wi-Fi 畫面投放", "藍牙", "NFC 輕觸"],
  "HDMI 線直接傳送影像和聲音；Wi-Fi 投放、藍牙和 NFC 都是無線技術。",
  "Which is a **wired** way to connect a notebook to a classroom interactive display?",
  ["An HDMI cable", "Wi-Fi screen casting", "Bluetooth", "An NFC tap"],
  "An HDMI cable carries picture and sound directly; Wi-Fi casting, Bluetooth and NFC are all wireless.", 0)
YN("x-bi-checkout-laser", 'B', 1, ['打印機'], "超級市場的自助收銀機通常用激光打印機列印收據嗎？",
   "收據一般用感熱式打印機：體積小、不用墨水碳粉、速度快。激光打印機體積大，適合大量 A4 文件。",
   "Does a supermarket self-checkout usually print receipts with a laser printer?",
   "Receipts are usually printed by a thermal printer: small, no ink or toner, and fast. A laser printer is bulky and suits large volumes of A4 documents.", False)
M("x-bi-noisy-biometric", 'B', 1, ['生物認證'], "在嘈雜的列車車廂內，以下哪一種生物認證方法最不適合用來解鎖手機？",
  ["聲音識別", "指紋識別", "面部識別", "虹膜掃描"],
  "聲音識別容易受背景噪音干擾；指紋、面部和虹膜識別都不受聲音影響。",
  "In a noisy train carriage, which biometric method is least practical for unlocking a phone?",
  ["Voice recognition", "Fingerprint recognition", "Face recognition", "Iris scanning"],
  "Voice recognition is easily upset by background noise; fingerprint, face and iris recognition are not affected by sound.", 0)
YN("x-bi-mobile-multitask", 'B', 1, ['作業系統'], "Android 和 iOS 都是多工操作系統嗎？",
   "它們可同時運行多個程式，例如一邊播放音樂一邊瀏覽網頁；Linux 和 Windows 亦是多工操作系統。",
   "Are Android and iOS multi-tasking operating systems?",
   "They run several programs at once, for example playing music while browsing; Linux and Windows are multi-tasking too.", True)
M("x-bi-compress", 'B', 1, ['公用程式'], "要把 200 張相片合成一個較小的檔案再以電郵附件寄出，應使用哪一種實用程式？",
  ["ZIP 壓縮工具", "磁碟清理工具", "磁碟重組程式", "數據恢復程式"],
  "檔案壓縮程式可把多個檔案打包成一個壓縮檔並縮小體積；磁碟清理是刪除不需要的檔案，而不是縮小檔案。",
  "To bundle 200 photos into one smaller file for an email attachment, which utility should be used?",
  ["A ZIP compression tool", "A disk clean-up tool", "A disk defragmenter", "A data recovery utility"],
  "A file compression utility packs many files into one smaller archive; disk clean-up deletes unneeded files rather than shrinking them.", 0)
M("x-bi-card-gate", 'B', 1, ['操作模式'], "乘客在車站閘機輕觸儲值交通卡，閘機要即時判斷是否開閘並扣除車費。這屬於哪種處理模式？",
  ["實時處理", "批次處理", "分散式處理", "並行處理"],
  "每筆交易都要在一瞬間處理並回應，否則乘客無法通過，所以是實時處理。",
  "A passenger taps a stored-value transport card at a station gate, and the gate must decide at once whether to open and deduct the fare. Which processing mode is this?",
  ["Real-time processing", "Batch processing", "Distributed processing", "Parallel processing"],
  "Each transaction must be processed and answered instantly or the passenger cannot pass, so it is real-time processing.", 0)
M("x-bi-server-nogui", 'B', 2, ['用戶介面'], "為甚麼很多網頁伺服器不安裝圖形用戶界面，只用命令行界面？",
  ["節省 RAM 和 CPU 給伺服器服務使用", "伺服器硬件不能運行 GUI", "CLI 對初學者較容易使用", "GUI 不能使用網絡卡"],
  "CLI 佔用的記憶體和處理器資源遠少於 GUI，伺服器可把資源留給網頁服務；伺服器硬件其實可以運行 GUI。",
  "Why do many web servers run with only a command-line interface and no GUI?",
  ["To save RAM and CPU for services", "Server hardware cannot run a GUI", "A CLI is easier for beginners", "A GUI cannot use network cards"],
  "A CLI uses far less memory and processor time than a GUI, leaving resources for the web services; server hardware could run a GUI if needed.", 0)
YN("x-bi-vm-faster", 'B', 2, ['虛擬化'], "在虛擬機器中運行應用程式，會比直接在實體硬件上運行更快嗎？",
   "虛擬機器要經虛擬化軟件分享實體硬件，會有額外負擔，通常較慢；虛擬化的用途是開發、測試和同時運行多個平台。",
   "Does running an app inside a virtual machine make it faster than running it directly on the real hardware?",
   "A virtual machine shares the real hardware through the virtualisation software, which adds overhead, so it is usually slower; virtualisation is used for development, testing and running several platforms at once.", False)

# ---------------------------------------------------------------- short questions
M("x-bi-single-thread", 'B', 3, ['CPU', '多核心'], "CPU A 有 2 個核心、4.2 GHz；CPU B 有 6 個核心、3.0 GHz（其他設計相同）。執行一個只能使用一個核心的舊程式，哪一部較快？",
  ["CPU A，因其時鐘頻率較高", "CPU B，因 6 × 3.0 GHz 大於 2 × 4.2 GHz", "CPU B，因核心較多", "兩者一樣快"],
  "程式只用一個核心時，多出來的核心幫不上忙，速度取決於單一核心的時鐘頻率：4.2 GHz > 3.0 GHz。把各核心的頻率相加並無意義。",
  "CPU A has 2 cores at 4.2 GHz; CPU B has 6 cores at 3.0 GHz (otherwise the same design). Which runs an old program that can only use one core faster?",
  ["CPU A, thanks to its higher clock", "CPU B, since 6 × 3.0 GHz beats 2 × 4.2 GHz", "CPU B, because it has more cores", "Both are equally fast"],
  "With only one core in use, extra cores do not help, so speed depends on one core's clock rate: 4.2 GHz > 3.0 GHz. Adding up the cores' GHz means nothing here.", 0)
F("x-bi-ips-6core", 'B', 3, ['CPU', '時脈'], "一部 6 核心、3.0 GHz 的 CPU，每條指令需要 4 個時鐘周期。若所有核心同時工作，它每秒共可執行多少**百萬**條指令？",
  "每核心：3000 百萬周期 ÷ 4 = 750 百萬條；6 × 750 = 4500 百萬條。",
  "A 6-core CPU runs at 3.0 GHz and takes 4 clock cycles for each instruction. With every core busy, how many **million** instructions can it complete per second in total?",
  "Per core: 3000 million cycles ÷ 4 = 750 million; 6 × 750 = 4500 million.", ['4500', '4 500', '4,500'])
M("x-bi-nas-security", 'B', 2, ['網絡儲存', '雲端'], "一間牙科診所要擴充儲存 X 光片的空間，考慮自設 NAS 或訂閱雲端儲存。如果**保護病人私隱**是首要考慮，應選哪一個？為甚麼？",
  ["NAS：數據留在診所內部網絡", "雲端：數據存放在別人的伺服器", "NAS：可在任何地方經互聯網存取", "雲端：服務供應商永遠不會被入侵"],
  "NAS 在診所的區域網絡內，敏感數據不用交給外部平台，減少外洩風險；雲端供應商同樣可能被入侵。",
  "A dental clinic needs more space for X-ray images and is choosing between its own NAS and a cloud storage subscription. If **protecting patient privacy** comes first, which should it choose, and why?",
  ["NAS: data stays inside the clinic's network", "Cloud: data sits on someone else's servers", "NAS: reachable anywhere over the Internet", "Cloud: providers can never be hacked"],
  "A NAS sits on the clinic's local network, so sensitive data is never handed to an outside platform, lowering the risk of leaks; cloud providers can be breached too.", 0)
M("x-bi-cloud-scale", 'B', 2, ['雲端', '網絡儲存'], "同一間診所預計所需的儲存空間會時多時少、變化很快。如果**容量彈性**最重要，應選哪一個？",
  ["雲端：不用買硬件便可調整容量", "NAS：數分鐘內便可免費加裝硬碟", "NAS：容量會自動增長", "雲端：容量固定，所以費用穩定"],
  "雲端儲存的容量幾乎可即時調高或調低，按用量付費；NAS 要購買和安裝新硬碟才能擴充。",
  "The same clinic expects its storage needs to rise and fall quickly. If **flexible capacity** matters most, which should it choose?",
  ["Cloud: capacity scales without buying hardware", "NAS: add disks within minutes at no cost", "NAS: its capacity grows automatically", "Cloud: fixed capacity keeps costs steady"],
  "Cloud capacity can be raised or lowered within minutes and you pay for what you use; a NAS needs new disks to be bought and fitted.", 0)
M("x-bi-ransomware-backup", 'B', 3, ['備份', '雲端'], "診所要每日備份，並要在勒索軟件攻擊診所網絡後仍能還原數據。以下哪個方案較好？",
  ["有異地版本紀錄的雲端備份", "與受感染電腦在同一網絡的 NAS", "長期插在電腦上的 USB 硬碟", "每部電腦 SSD 上的第二個分割區"],
  "勒索軟件會加密同一網絡或同一部電腦上可存取的檔案；異地並保留多個版本的雲端備份，可還原到受攻擊前的版本。",
  "The clinic needs daily backups that can still be restored after ransomware attacks its network. Which option is better?",
  ["Cloud backup with off-site version history", "A NAS on the same network as the infected PCs", "A USB disk left plugged in all the time", "A second partition on each PC's own SSD"],
  "Ransomware encrypts whatever it can reach on the same network or computer; an off-site cloud backup that keeps several versions can be rolled back to before the attack.", 0)
M("x-bi-label-thermal", 'B', 1, ['打印機'], "一間速遞店每日要用感熱標籤紙卷列印大量貼紙式運單。應選用哪種打印機？",
  ["感熱式打印機", "噴墨打印機", "激光打印機", "點陣式打印機"],
  "感熱式打印機以加熱方式在感熱標籤上顯字，不用墨水，快速而且標籤不怕水。",
  "A courier shop prints large numbers of sticky shipping labels on rolls of heat-sensitive labels every day. Which printer should it use?",
  ["Thermal printer", "Inkjet printer", "Laser printer", "Dot-matrix printer"],
  "A thermal printer makes marks on heat-sensitive labels by heating them, needs no ink, is fast and gives water-resistant labels.", 0)
M("x-bi-receipt-why", 'B', 2, ['打印機'], "一間麵包店用感熱式打印機列印收據。這樣選擇的理由是：",
  ["細小、快速，又不用買墨水", "印出的收據可保存數十年", "可印出相片質素的彩色標誌", "可一次印出多份複寫副本"],
  "感熱式打印機體積小、速度快、不用墨水或碳粉，成本效益高；但字跡會褪色，一般只印單色，也不能印複寫副本。",
  "A bakery prints receipts on a thermal printer. A reason for this choice is that it is:",
  ["Small, fast and needs no ink", "Its receipts last for decades", "It prints photo-quality colour logos", "It prints carbon copies in one go"],
  "A thermal printer is compact, fast and needs no ink or toner, so it is cost-effective; but its print fades, is usually one colour and cannot make carbon copies.", 0)
M("x-bi-colour-laser", 'B', 2, ['打印機'], "一間小型辦公室每月只印少量彩色宣傳單張。為甚麼選擇彩色激光打印機而不選噴墨打印機？",
  ["噴墨打印機久不使用，墨水會乾涸堵塞", "激光打印機的相片質素一定較好", "激光打印機的售價較便宜", "噴墨打印機不能列印彩色"],
  "噴墨打印機長時間不用，噴嘴的墨水容易乾涸；碳粉不會乾，適合列印次數少的情況。噴墨打印機其實常常較便宜，相片質素亦往往較好。",
  "A small office prints only a few colour flyers each month. Why choose a colour laser printer rather than an inkjet?",
  ["Inkjet ink may dry and clog when rarely used", "A laser printer always gives better photo quality", "A laser printer is cheaper to buy", "Inkjet printers cannot print in colour"],
  "Inkjet nozzles tend to dry out and clog when unused for long; toner does not dry, so it suits occasional printing. Inkjets are often cheaper to buy and frequently better at photos.", 0)
M("x-bi-os-job", 'B', 1, ['作業系統'], "操作系統的主要功能是：",
  ["管理系統資源", "清除惡意軟件和清理磁碟", "讓某部打印機與電腦溝通", "幫助用戶製作文件"],
  "操作系統管理 CPU、記憶體、檔案和裝置等資源，讓應用程式有效運行；清除惡意軟件是實用程式、與打印機溝通靠驅動程式、製作文件是應用軟件。",
  "The main function of an operating system is to:",
  ["manage the system's resources", "remove malware and clean the disk", "let one printer talk to the computer", "help users create documents"],
  "The OS manages resources such as the CPU, memory, files and devices so applications run efficiently; removing malware is a utility's job, talking to a printer needs a driver, and creating documents is application software.", 0)
YN("x-bi-utility-job", 'B', 1, ['公用程式'], "實用程式的主要作用是協助維護、保護或優化電腦系統，例如防毒、備份和磁碟清理，對嗎？",
   "實用程式是系統軟件的一種，負責保持電腦有效運作；它們不是讓用戶完成日常工作的應用軟件。",
   "Is the main role of a utility program to help maintain, protect or tune the computer system, for example anti-virus, backup and disk clean-up?",
   "Utilities are system software that keep the computer running efficiently; they are not application software for users' everyday tasks.", True)
M("x-bi-driver-job", 'B', 1, ['驅動程式'], "一塊新的繪圖板插上電腦後毫無反應，要安裝製造商提供的軟件後才可使用。這軟件是：",
  ["裝置驅動程式", "實用程式", "應用程式", "韌體更新"],
  "驅動程式讓操作系統與某一款周邊裝置溝通；沒有合適的驅動程式，操作系統便不知道如何使用該裝置。",
  "A new drawing tablet does nothing when plugged in until software from its maker is installed. This software is a:",
  ["device driver", "utility program", "application program", "firmware update"],
  "A driver lets the operating system communicate with a particular peripheral; without the right driver the OS does not know how to use the device.", 0)
M("x-bi-os-update", 'B', 1, ['作業系統', '保安'], "為甚麼應盡快安裝操作系統的保安更新？",
  ["修補保安漏洞", "提高屏幕解像度", "刪除舊檔案以騰出空間", "令所有程式快一倍"],
  "保安更新修補已發現的漏洞，防止惡意軟件和黑客利用；更新亦可能改善效能，但不會提高解像度或令程式快一倍。",
  "Why should operating system security updates be installed promptly?",
  ["To patch security holes", "To raise the screen resolution", "To delete old files and free space", "To make every program twice as fast"],
  "Security updates fix known vulnerabilities so malware and hackers cannot use them; updates may also improve performance, but they do not raise resolution or double program speed.", 0)
M("x-bi-driver-after-update", 'B', 2, ['驅動程式', '作業系統'], "操作系統大型更新後，一個 USB 音訊介面停止運作，但硬件本身沒有問題。最合適的解決方法是：",
  ["為新操作系統安裝最新的驅動程式", "重新安裝使用該裝置的音樂程式", "執行磁碟清理刪除舊檔案", "為系統磁碟進行重組"],
  "舊驅動程式可能與更新後的操作系統不相容；應移除舊驅動程式，再安裝製造商為該型號提供的最新版本。",
  "After a major OS update, a USB audio interface stops working, although the hardware is fine. The best fix is to:",
  ["install an updated driver for the new OS", "reinstall the music app that uses the device", "run disk clean-up to remove old files", "defragment the system disk"],
  "The old driver may not be compatible with the updated OS; remove it and install the maker's latest driver for that model.", 0)
F("x-bi-quarantine", 'B', 1, ['防毒軟件'], "防毒軟件把受感染的檔案移到一個隔開的區域，令它不能執行，但日後仍可還原或刪除。這個動作叫做甚麼？",
  "這叫隔離（quarantine）；防毒軟件亦可清除惡意軟件或直接刪除受感染檔案。",
  "Anti-virus software moves an infected file into a separate area where it cannot run but can later be restored or deleted. What is this action called?",
  "This is quarantine; anti-virus software can also clean the malware out or delete the infected file.", ['quarantine', '隔離', 'quarantining', 'quarantined'])
M("x-bi-av-practice", 'B', 2, ['防毒軟件'], "以下哪一項**不是**保持防毒軟件有效的好習慣？",
  ["玩遊戲時關閉實時掃描", "每日更新病毒定義檔案", "開啟 USB 手指的檔案前先掃描", "每星期安排一次全面掃描"],
  "關閉實時掃描會讓惡意軟件有機可乘；應保持開機時自動執行、定期更新定義檔案、掃描外來檔案並定期全面掃描。",
  "Which is **not** a good habit for keeping anti-virus protection effective?",
  ["Disabling real-time scans during games", "Updating virus definitions daily", "Scanning USB drives before opening any files", "Scheduling a weekly full system scan"],
  "Turning off real-time scanning gives malware an opening; keep it running from start-up, update the definitions regularly, scan incoming files and run regular full scans.", 0)

# ---------------------------------------------------------------- long questions
YN("x-bi-cloud-stolen", 'B', 1, ['雲端'], "筆記簿電腦被盜後，只存放在雲端儲存帳戶的檔案仍可在另一部裝置上存取嗎？",
   "雲端檔案存放在服務供應商的伺服器上，與裝置無關，只要登入帳戶便可存取；這亦是雲端儲存可防止本機故障而失去數據的原因。",
   "After a notebook is stolen, can files kept only in a cloud storage account still be reached from another device?",
   "Cloud files live on the provider's servers, not on the device, so logging in to the account reaches them; this is also why cloud storage protects against local device failure.", True)
M("x-bi-card-vs-cloud", 'B', 2, ['儲存', '雲端'], "學生用記憶卡存放影片，而不用雲端儲存。記憶卡的優點是：",
  ["無需上網，傳輸亦較快", "可在任何地方的任何裝置存取", "容量可按需要即時增加", "供應商會自動為檔案備份"],
  "記憶卡離線也能用，經讀卡器傳輸通常比上網快，數據亦留在自己手上；其餘三項是雲端儲存的優點。",
  "A student keeps videos on a memory card rather than in cloud storage. An advantage of the memory card is that it:",
  ["Works offline with fast transfers", "Can be reached from any device anywhere", "Capacity grows instantly on demand", "Is backed up automatically by the provider"],
  "A memory card works offline, its card-reader transfers are usually faster than the Internet, and the data stays with the owner; the other three are advantages of cloud storage.", 0)
M("x-bi-battery", 'B', 1, ['流動裝置'], "以下哪一項設定改動有助延長手機的電池壽命？",
  ["不用時關閉 GPS 和藍牙", "把屏幕更新頻率調高至 120 Hz", "容許所有程式在背景更新", "使用動態桌布"],
  "關閉不用的無線功能、降低屏幕亮度和關閉背景程式都可省電；提高更新頻率、背景更新和動態桌布都會耗用更多電力。",
  "Which settings change helps a phone's battery last longer?",
  ["Turn off GPS and Bluetooth when unused", "Raise the screen refresh rate to 120 Hz", "Let every app refresh in the background", "Use an animated live wallpaper"],
  "Turning off unused radios, lowering brightness and closing background apps save power; a higher refresh rate, background refresh and live wallpapers all use more.", 0)
YN("x-bi-cleanup-ssd", 'B', 1, ['公用程式'], "筆記簿電腦的 SSD 只剩 2 GB。執行磁碟清理可以騰出儲存空間嗎？",
   "磁碟清理找出並刪除暫存檔案、回收筒內容等不需要的檔案，直接騰出空間。",
   "A notebook's SSD has only 2 GB left. Can running disk clean-up free up storage space?",
   "Disk clean-up finds and deletes unneeded files such as temporary files and the recycle bin, directly freeing space.", True)
YN("x-bi-defrag-ssd", 'B', 2, ['公用程式', 'SSD'], "應該定期為 SSD 進行磁碟重組，以提升速度嗎？",
   "SSD 存取任何位置的速度一樣快，檔案分散也不會變慢；重組反而增加寫入次數、縮短 SSD 壽命，而且不會騰出空間。",
   "Should an SSD be defragmented regularly to speed it up?",
   "An SSD reaches every location equally fast, so scattered files do not slow it; defragmenting only adds writes that shorten its life, and it frees no space.", False)
YN("x-bi-sysmon-space", 'B', 2, ['公用程式'], "系統監控軟件（例如工作管理員）本身可以騰出磁碟空間嗎？",
   "系統監控軟件只顯示 CPU、記憶體和磁碟的使用情況，幫助找出問題，但不會刪除檔案。",
   "Can a system monitor (such as Task Manager) free up disk space by itself?",
   "A system monitor only shows CPU, memory and disk use to help find problems; it does not delete any files.", False)
M("x-bi-gym-batch", 'B', 1, ['操作模式'], "每逢星期日晚上，一間連鎖健身中心的總部伺服器收集所有分店的會費紀錄，一次過更新全部會員帳戶。這屬於哪種處理模式？",
  ["批次處理", "實時處理", "分散式處理", "並行處理"],
  "把一段時間累積的交易集中在指定時間一次過處理，就是批次處理。",
  "Every Sunday night a gym chain's head-office server collects all branches' membership payments and updates every member account in one run. Which processing mode is this?",
  ["Batch processing", "Real-time processing", "Distributed processing", "Parallel processing"],
  "Collecting transactions over a period and processing them together at a set time is batch processing.", 0)
M("x-bi-batch-adv", 'B', 2, ['操作模式'], "承上題，在晚間以批次方式處理這項工作的主要好處是：",
  ["利用伺服器原本閒置的時間", "會員付款後立即看到更新", "每筆付款由多部電腦一同處理", "完全不需要電腦資源"],
  "批次處理可把需時較長的工作留到夜深人少時執行，用上原本閒置的電腦資源，不會拖慢日間系統。立即更新是實時處理的特點。",
  "Following on, the main advantage of running this job as a night-time batch is that it:",
  ["uses the server when it is otherwise idle", "shows members each payment the instant they pay", "has each payment handled by many computers", "needs no computer resources at all"],
  "Batch processing schedules time-consuming work for off-peak hours, making use of idle resources without slowing daytime systems. Instant updates are a feature of real-time processing.", 0)
M("x-bi-cinema-realtime", 'B', 2, ['操作模式'], "戲院的訂票程式必須在有人訂座的一刻，把該座位標示為「已售」。最合適的處理模式及理由是：",
  ["實時處理，以免同一座位售出兩次", "批次處理，晚上才一次過儲存所有訂座", "分散式處理，讓每間戲院各自保存副本", "批次處理，因為它用的資源較少"],
  "座位狀態要即時更新，否則兩名顧客可能同時買到同一座位；批次處理會延遲更新。",
  "A cinema booking app must mark a seat as 'sold' the moment someone books it. The most suitable processing mode, and why:",
  ["Real-time, so no seat is sold twice", "Batch, so all bookings are saved at night", "Distributed, so each cinema keeps its own copy", "Batch, because it uses fewer resources"],
  "Seat status must update instantly or two customers could buy the same seat; batch processing would delay the update.", 0)
M("x-bi-genome-distributed", 'B', 1, ['操作模式'], "大學把實驗室 80 部電腦經網絡連接，一同分析基因數據，而不購買一部超級電腦。這屬於哪種處理模式？",
  ["分散式處理", "批次處理", "實時處理", "單一電腦的並行處理"],
  "多部經網絡連接的電腦協作完成同一項工作，就是分散式處理；單一電腦內多個處理器同時工作才是並行處理。",
  "A university links 80 lab computers over the network to analyse genome data together instead of buying one supercomputer. Which processing mode is this?",
  ["Distributed processing", "Batch processing", "Real-time processing", "Parallel processing on one computer"],
  "Several networked computers working together on one job is distributed processing; many processors inside a single computer working at once is parallel processing.", 0)
YN("x-bi-distributed-fault", 'B', 2, ['操作模式'], "在分散式處理系統中，若其中一部電腦故障，其他電腦通常仍可繼續完成工作嗎？",
   "工作分散在多部電腦上，一部故障可把它的部分交給其他電腦，所以比單一部強大電腦更能容錯；系統亦容易擴充，成本效益較高。",
   "In a distributed processing system, if one of the computers fails, can the others usually carry on with the job?",
   "The work is spread across many computers, so a failed one's share can be passed to others, making it more fault-tolerant than one powerful machine; it is also easy to scale and cost-effective.", True)
_ws_zh = table([["項目", "工作站", "筆記簿電腦"], ["CPU", "12 核心／3.2 GHz／24 MB", "6 核心／3.2 GHz／12 MB"], ["RAM", "96 GB", "16 GB"],
                ["儲存", "C：1 TB SSD；D：12 TB 硬碟", "1 TB SSD"], ["顯示", "獨立顯示卡", "整合式 GPU"],
                ["屏幕", "27 吋 16:9，2560 × 1440", "15.6 吋 16:9，1920 × 1080"], ["對比／更新", "1000:1，165 Hz", "800:1，60 Hz"]], [96, 226, 210])
_ws_en = table([["Item", "Workstation", "Notebook"], ["CPU", "12 cores / 3.2 GHz / 24 MB", "6 cores / 3.2 GHz / 12 MB"], ["RAM", "96 GB", "16 GB"],
                ["Storage", "C: 1 TB SSD; D: 12 TB HDD", "1 TB SSD"], ["Graphics", "Dedicated card", "Integrated GPU"],
                ["Screen", "27\" 16:9, 2560 × 1440", "15.6\" 16:9, 1920 × 1080"], ["Contrast/Hz", "1000:1, 165 Hz", "800:1, 60 Hz"]], [96, 226, 210])
M("x-bi-ssd-hdd-split", 'B', 2, ['儲存', 'SSD'], "一名電影系學生買了下表的兩部電腦。在工作站上，他把操作系統和程式裝在 C 碟（SSD），數據檔案則放在 D 碟（硬碟）。以下哪一項最能支持這個安排？",
  ["系統和程式載入快；硬碟以低成本提供大容量", "SSD 較輕，方便搬動工作站", "數據檔案在硬碟上運行得比在 SSD 上快", "操作系統不能安裝在硬碟上"],
  "經常使用的操作系統和程式放在 SSD 可大大縮短載入時間；對速度要求較低的大量數據放在便宜的大容量硬碟。工作站不常搬動，重量不是考慮因素。",
  "A film student bought the two computers in the table. On the workstation he installs the OS and apps on drive C: (SSD) and keeps data files on drive D: (HDD). Which best supports this plan?",
  ["OS and apps load fast; the HDD gives cheap bulk space", "The SSD is lighter, so the workstation is easier to move", "Data files run faster from an HDD than from an SSD", "An operating system cannot be installed on an HDD"],
  "The frequently used OS and apps load much faster from the SSD, while bulky data that needs less speed sits on the cheap, large HDD. A workstation is rarely moved, so weight is not the point.", 0, zf=_ws_zh, ef=_ws_en)
YN("x-bi-12-vs-6", 'B', 2, ['多核心'], "承上表，工作站的 CPU 有 12 個核心，筆記簿電腦有 6 個。工作站每秒**一定**可以執行兩倍數量的指令嗎？",
   "不一定：很多程式部分步驟必須順序執行，不能分給多個核心；核心之間同步和共用數據亦有額外負擔。",
   "In the same table, the workstation's CPU has 12 cores and the notebook's has 6. Will the workstation **always** get through double the number of instructions each second?",
   "Not always: many programs have steps that must run in sequence and cannot be split across cores, and cores spend extra time synchronising and sharing data.", False, zf=_ws_zh, ef=_ws_en)
F("x-bi-24mb", 'B', 1, ['快取'], "承上表，CPU 規格中的「24 MB」和「12 MB」是指哪一種記憶體？",
  "CPU 規格中以 MB 計的是快取記憶體的容量。",
  "In the same table, which kind of memory do '24 MB' and '12 MB' in the CPU row refer to?",
  "The MB figure in a CPU specification is the cache memory size.",
  ['cache', 'cache memory', '快取', '快取記憶體', 'CPU cache', 'L3 cache', 'cache memories'], zf=_ws_zh, ef=_ws_en)
YN("x-bi-bigger-cache", 'B', 2, ['快取'], "快取記憶體越大，CPU 通常越少需要到 RAM 讀取數據嗎？",
   "快取存放最近使用的數據和指令；容量越大，CPU 要找的數據越有機會已在快取中，便少花時間等待較慢的 RAM。",
   "Does a larger cache usually mean the CPU has to fetch data from RAM less often?",
   "Cache keeps recently used data and instructions; the bigger it is, the more likely the data the CPU needs is already there, so it waits for the slower RAM less often.", True)
_diag = svg(440, 250, R(60, 30, 288, 162, fill=BOX2, stroke='currentColor', rx=2) + L(60, 192, 348, 30, color=GOLD, sw=2, dash=True)
            + T(186, 94, '27"', fill=GOLD, size=16, bold=True) + T(290, 172, '16 : 9', size=14)
            + L(60, 212, 348, 212) + L(60, 206, 60, 218) + L(348, 206, 348, 218) + T(204, 236, '? (16x)', fill=BLUE, size=15, bold=True)
            + L(364, 30, 364, 192) + L(358, 30, 370, 30) + L(358, 192, 370, 192) + T(398, 116, '9x', size=15))
F("x-bi-monitor-width", 'B', 3, ['顯示器', '計算'], "承上表，工作站的屏幕是 27 吋、長寬比 16:9（27 吋是對角線長度）。屏幕的實際闊度約是多少吋？（答案準確至 1 位小數）",
  "設闊 16x、高 9x：(16x)² + (9x)² = 27²，337x² = 729，x ≈ 1.471；闊度 = 16 × 1.471 ≈ 23.5 吋（高度約 13.2 吋）。",
  "In the same table, the workstation's screen is 27 inches with a 16:9 aspect ratio (27 inches is the diagonal). About how wide is the screen in inches? (Give 1 decimal place.)",
  "Let the width be 16x and the height 9x: (16x)² + (9x)² = 27², so 337x² = 729 and x ≈ 1.471; width = 16 × 1.471 ≈ 23.5 inches (height about 13.2 inches).",
  ['23.5', '23.5"', '23.5吋', '23.5 inches', '23.53'], fig=_diag)
M("x-bi-ppi-compare", 'B', 3, ['顯示器', '計算'], "承上表，哪一個屏幕的像素密度較高？（提示：15.6 吋 16:9 屏幕闊約 13.6 吋）",
  ["筆記簿電腦：約 141 ppi，工作站約 109 ppi", "工作站：約 141 ppi，筆記簿電腦約 109 ppi", "工作站：因為它的像素總數較多", "兩者相同：因為長寬比都是 16:9"],
  "工作站：2560 ÷ 23.5 ≈ 109 ppi；筆記簿電腦：1920 ÷ 13.6 ≈ 141 ppi。像素總數多不代表密度高，還要看屏幕尺寸。",
  "In the same table, which screen has the higher pixel density? (Hint: a 15.6-inch 16:9 screen is about 13.6 inches wide.)",
  ["Notebook: about 141 ppi vs about 109 ppi", "Workstation: about 141 ppi vs about 109 ppi", "Workstation, because it has more pixels in total", "Equal, because both are 16:9"],
  "Workstation: 2560 ÷ 23.5 ≈ 109 ppi; notebook: 1920 ÷ 13.6 ≈ 141 ppi. More pixels in total does not mean higher density; the screen size matters too.", 0, zf=_ws_zh, ef=_ws_en)
M("x-bi-monitor-specs", 'B', 2, ['顯示器'], "承上表，除尺寸和像素密度外，以下哪一組「工作站屏幕較佳的規格 — 對畫面的影響」是正確的？",
  ["對比度較高：影像較逼真；更新頻率較高：動作較流暢", "對比度較高：動作較流暢；更新頻率較高：畫面較光", "更新頻率較高：文字較銳利；對比度較高：像素較多", "對比度較高：較省電；更新頻率較高：屏幕壽命較長"],
  "對比度是最亮與最暗的比例，越高影像越有層次、越逼真；更新頻率是每秒更新畫面的次數，越高動作越流暢、拖影越少。",
  "In the same table, apart from size and pixel density, which 'better workstation screen spec — effect on the picture' pairing is correct?",
  ["Higher contrast: more lifelike image; higher refresh rate: smoother motion", "Higher contrast: smoother motion; higher refresh rate: brighter picture", "Higher refresh rate: sharper text; higher contrast: more pixels", "Higher contrast: lower power use; higher refresh rate: longer screen life"],
  "Contrast ratio compares the brightest and darkest levels, so higher contrast looks richer and more lifelike; refresh rate is how often the picture is redrawn each second, so higher means smoother motion with less blur.", 0, zf=_ws_zh, ef=_ws_en)
YN("x-bi-laptop-lowspec", 'B', 2, ['顯示器', '流動裝置'], "筆記簿電腦的屏幕常用較低的更新頻率和亮度，其中一個原因是為了延長電池使用時間嗎？",
   "更新頻率越高、屏幕越亮，耗電越多；筆記簿電腦靠電池運作，所以常用較低規格的屏幕來省電。",
   "Is saving battery life one reason notebooks often use screens with a lower refresh rate and brightness?",
   "A higher refresh rate and a brighter screen use more power; a notebook runs on battery, so it often uses a lower-spec screen to save energy.", True)
M("x-bi-igpu", 'B', 2, ['GPU'], "以下哪一項關於**整合式 GPU** 的陳述是正確的？",
  ["它建在 CPU 晶片內，與系統共用 RAM", "它有獨立的顯示記憶體和散熱風扇", "它可像顯示卡一樣拆出來更換", "它的 3D 效能通常勝過獨立顯示卡"],
  "整合式 GPU 與 CPU 在同一晶片上並共用主記憶體，不能單獨更換；獨立顯示卡是另一塊電路板，配有專用顯示記憶體和風扇，效能通常較高。",
  "Which statement about an **integrated GPU** is correct?",
  ["It is built into the CPU and shares system RAM", "It has its own video memory and cooling fan", "It can be swapped out like a graphics card", "It usually beats a dedicated card at 3D work"],
  "An integrated GPU sits on the CPU chip and shares main memory, and cannot be replaced on its own; a dedicated card is a separate board with its own video memory and fans, and is usually faster.", 0)
YN("x-bi-render-ram", 'B', 3, ['GPU', '記憶體'], "渲染影片時，工作管理員顯示 GPU 使用率 100%，而 RAM 只用了 30%。加裝 RAM 會大幅加快渲染嗎？",
   "瓶頸在 GPU（及 CPU）的運算能力；RAM 還有大量空間，加裝 RAM 不會令運算加快。",
   "While rendering a video, Task Manager shows the GPU at 100% and only 30% of RAM in use. Will adding RAM greatly speed up the rendering?",
   "The bottleneck is the GPU's (and CPU's) processing power; RAM still has plenty of room, so more of it will not speed up the work.", False)


if __name__ == '__main__':
    ids = [q['id'] for q in Q]
    assert len(ids) == len(set(ids)), 'duplicate ids'
    for q in Q:
        assert q['id'].startswith('x-b'), q['id']
        if q['k'] == 'm':
            assert len(q['zh']['o']) == len(q['en']['o']) and 0 <= q['a'] < len(q['zh']['o']), q['id']
        else:
            assert q['a'] and all(isinstance(a, str) for a in q['a']), q['id']
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'questions-extra3-b.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump({'source': 'Cinderwatch workbook-aligned questions (original HKDSE ICT-style practice, written for this game)', 'count': len(Q), 'questions': Q}, f, ensure_ascii=False, indent=1)
    print('wrote', len(Q), 'questions to', out)
