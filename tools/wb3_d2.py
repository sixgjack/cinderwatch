#!/usr/bin/env python3
"""Workbook-aligned questions for Cinderwatch, Compulsory Part D (second half): chapters 5-8 and the
Part D integrated exercise.

Every question here is ORIGINAL: written for this game in our own words, with our own scenarios,
numbers, data, code and option sets. The exercise lists of a set of HKDSE ICT workbooks were used
only as a coverage checklist (which concept or skill each item practises, and at what level); no
stem, option, passage, scenario, table, code or figure was copied or translated from them. Every
diagram is drawn here as our own SVG.

Writes data/questions-extra3-d2.json in the same shape as data/questions-extra2.json.
Ids: x-d5- / x-d6- / x-d7- / x-d8- = chapters 5 to 8, x-di- = the Part D integrated exercise.

Kinds: 'm' multiple choice (a = index), 'f' fill in (a = accepted answers),
'm' with yn: True = yes/no or TRUE/FALSE question shown as two big buttons.
Figures: fig = one SVG for both languages; zfig / efig = separate Chinese / English SVGs.
"""
import hashlib, json, math, os

Q = []


def _figs(q, fig, zfig, efig):
    if fig: q['fig'] = fig
    if zfig: q['zh']['fig'] = zfig
    if efig: q['en']['fig'] = efig
    return q


def M(id, t, d, tags, zs, zo, zx, es, eo, ex, a, fig=None, zfig=None, efig=None):
    # The game shows options in the order given, so spread the right answer over A-D with a fixed,
    # id-based rotation (stable across runs). None of these options depend on their position.
    n = len(zo)
    r = int(hashlib.md5(id.encode('utf-8')).hexdigest(), 16) % n
    zo, eo, a = zo[r:] + zo[:r], eo[r:] + eo[:r], (a - r) % n
    Q.append(_figs({'id': id, 't': t, 'd': d, 'k': 'm', 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': a}, fig, zfig, efig))


def F(id, t, d, tags, zs, zx, es, ex, a, fig=None, zfig=None, efig=None):
    Q.append(_figs({'id': id, 't': t, 'd': d, 'k': 'f', 'tags': tags, 'zh': {'s': zs, 'x': zx}, 'en': {'s': es, 'x': ex}, 'a': a}, fig, zfig, efig))


def YN(id, t, d, tags, zs, zx, es, ex, yes, tf=False, fig=None, zfig=None, efig=None):
    zo, eo = (['TRUE', 'FALSE'], ['TRUE', 'FALSE']) if tf else (['是', '否'], ['Yes', 'No'])
    Q.append(_figs({'id': id, 't': t, 'd': d, 'k': 'm', 'yn': True, 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': 0 if yes else 1}, fig, zfig, efig))


def code(s):
    return '\n\n```text\n' + s.strip('\n') + '\n```'


# ---------------------------------------------------------------- tiny SVG kit (our own drawings)
GOLD, BLUE, GREEN, RED, BOX, BOX2 = '#e8b04a', '#6fb3ff', '#8fd46a', '#ff7a5a', '#1d2130', '#151925'


def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def SVG(w, h, body):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif">%s</svg>' % (w, h, body)


def TX(x, y, s, size=14, anchor='middle', fill='currentColor', bold=False, mono=False):
    a = '<text x="%g" y="%g" font-size="%d" text-anchor="%s" fill="%s"' % (x, y, size, anchor, fill)
    if bold: a += ' font-weight="bold"'
    if mono: a += ' font-family="monospace"'
    return a + '>' + esc(s) + '</text>'


def RC(x, y, w, h, fill=BOX, stroke='currentColor', rx=0, sw=1.5):
    return '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" stroke="%s" stroke-width="%g"/>' % (x, y, w, h, rx, fill, stroke, sw)


def LN(x1, y1, x2, y2, stroke='currentColor', sw=1.5):
    return '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="%g"/>' % (x1, y1, x2, y2, stroke, sw)


def PL(pts, stroke='currentColor', sw=1.5):
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%g"/>' % (' '.join('%g,%g' % p for p in pts), stroke, sw)


def AR(x1, y1, x2, y2, color='currentColor'):
    """Line from (x1,y1) ending in a small filled triangle whose tip is at (x2,y2)."""
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy) or 1
    ux, uy = dx / n, dy / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    px, py = -uy * 4.5, ux * 4.5
    return LN(x1, y1, bx, by, color) + '<polygon points="%g,%g %g,%g %g,%g" fill="%s"/>' % (
        x2, y2, bx + px, by + py, bx - px, by - py, color)


def ARRAY(vals, x0, y0, cw=44, ch=34, hi=None, idx=True, size=15, idx_label=None):
    """A row of boxes with index numbers above. hi = {index: colour}."""
    hi = hi or {}
    out = []
    if idx_label: out.append(TX(x0 - 8, y0 - 8, idx_label, 12, 'end', BLUE))
    for i, v in enumerate(vals):
        x = x0 + i * cw
        c = hi.get(i)
        out.append(RC(x, y0, cw, ch, BOX, c or 'currentColor', 0, 2 if c else 1.5))
        out.append(TX(x + cw / 2, y0 + ch / 2 + 5, v, size, 'middle', c or 'currentColor', False, True))
        if idx: out.append(TX(x + cw / 2, y0 - 8, i, 12, 'middle', BLUE, False, True))
    return ''.join(out)


def TABLE(x0, y0, widths, rh, rows, hi=None, size=14):
    """rows[0] is the header row. hi = {(r, c): colour} for highlighted cells."""
    hi = hi or {}
    out = []
    y = y0
    for r, row in enumerate(rows):
        x = x0
        for c, cell in enumerate(row):
            col = hi.get((r, c))
            out.append(RC(x, y, widths[c], rh, BOX2 if r == 0 else BOX, col or 'currentColor', 0, 2 if col else 1.2))
            out.append(TX(x + widths[c] / 2, y + rh / 2 + 5, cell, size, 'middle', GOLD if r == 0 else (col or 'currentColor'), r == 0, r > 0))
            x += widths[c]
        y += rh
    return ''.join(out)


# Flowchart symbols: (cx, cy) is the centre of the symbol.
def TERM(cx, cy, w, h, s, size=14):
    return RC(cx - w / 2, cy - h / 2, w, h, BOX, 'currentColor', h / 2) + TX(cx, cy + 5, s, size)


def PROC(cx, cy, w, h, s, size=14):
    return RC(cx - w / 2, cy - h / 2, w, h, BOX) + TX(cx, cy + 5, s, size)


def IO(cx, cy, w, h, s, size=14):
    k = 12
    pts = [(cx - w / 2 + k, cy - h / 2), (cx + w / 2 + k, cy - h / 2), (cx + w / 2 - k, cy + h / 2), (cx - w / 2 - k, cy + h / 2)]
    return '<polygon points="%s" fill="%s" stroke="currentColor" stroke-width="1.5"/>' % (' '.join('%g,%g' % p for p in pts), BOX) + TX(cx, cy + 5, s, size)


def DEC(cx, cy, w, h, s, size=14):
    pts = [(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy)]
    return '<polygon points="%s" fill="%s" stroke="currentColor" stroke-width="1.5"/>' % (' '.join('%g,%g' % p for p in pts), BOX) + TX(cx, cy + 5, s, size)


# ================================================================ Chapter 5: program development (II) - sequence, selection, iteration
# ---------------------------------------------------------------- 5 multiple choice
M("x-d5-structures", 'D', 1, ['控制結構'],
  "任何程式都可以由三種基本控制結構組成。以下哪一項**不是**其中之一？",
  ["宣告", "順序", "選擇", "迭代"],
  "三種基本控制結構是順序、選擇（if）和迭代（迴圈）；宣告變數只是一個語句，不是控制結構。",
  "Any program can be built from three basic control structures. Which of these is **not** one of them?",
  ["Declaration", "Sequence", "Selection", "Iteration"],
  "The three basic control structures are sequence, selection (if) and iteration (loops); declaring a variable is just a statement, not a control structure.", 0)
F("x-d5-indent-block", 'D', 1, ['Python', '迴圈'],
  "以下 Python 程式會印出多少行？" + code("total = 0\nfor n in [4, 5, 6]:\n    total = total + n\n    print(total)"),
  "`print(total)` 有縮排，屬於 for 迴圈的區塊，每次迴圈都會執行，共印出 3 行（4、9、15）。若把它取消縮排，便只會在迴圈完結後印出 1 行。",
  "How many lines does the Python code below print?" + code("total = 0\nfor n in [4, 5, 6]:\n    total = total + n\n    print(total)"),
  "`print(total)` is indented, so it belongs to the for loop's block and runs on every pass: 3 lines (4, 9, 15). Without the indent it would print once, after the loop.", ['3'])
M("x-d5-function-return", 'D', 1, ['子程式'],
  "與只執行一連串步驟的程序（procedure）相比，**函數**（function）通常：",
  ["會把一個值傳回給呼叫它的程式", "必須接受最少一個參數", "只可用於數學計算", "會在程式開始時自動執行"],
  "函數和程序都是子程式；函數通常以 return 傳回一個結果，例如 `len()` 傳回長度。函數可以沒有參數，也可處理文字等非數學工作，而且要被呼叫才會執行。",
  "Compared with a procedure that just carries out some steps, a **function** usually:",
  ["returns a value to the code that called it", "must take at least one parameter", "is only used for mathematical calculations", "runs automatically when the program starts"],
  "Functions and procedures are both subroutines; a function normally hands back a result with return, as `len()` returns a length. A function may have no parameters, can work on text as well as numbers, and runs only when called.", 0)
M("x-d5-call-precedence", 'D', 2, ['子程式', '運算子'],
  "以下 Python 程式的輸出是甚麼？" + code("def g(p, q):\n    return p - q * 3\n\nprint(g(20, 4))"),
  ["8", "48", "-56", "12"],
  "p = 20，q = 4。先乘後減：4 × 3 = 12，20 − 12 = 8。48 是錯誤地先計算 20 − 4；-56 是把兩個引數對調；12 只計算了 q * 3。",
  "What does the Python code below output?" + code("def g(p, q):\n    return p - q * 3\n\nprint(g(20, 4))"),
  ["8", "48", "-56", "12"],
  "p = 20 and q = 4. Multiplication comes first: 4 × 3 = 12, then 20 − 12 = 8. 48 wrongly does 20 − 4 first, -56 swaps the two arguments, and 12 is only q * 3.", 0)
M("x-d5-modular-claim", 'D', 2, ['模組化'],
  "一個團隊把大型應用程式分拆成多個模組（函數）。以下哪一項說法**不合理**？",
  ["程式一定比寫成一整段時使用較少記憶體", "每個模組可以獨立測試", "不同程式員可以同時編寫不同模組", "模組可以在其他程式中重用"],
  "模組化令測試、分工和重用更容易，但不保證較省記憶體：呼叫函數本身也要用記憶體，用量要視乎算法和數據。",
  "A team splits a large app into separate modules (functions). Which claim is **not** justified?",
  ["It will always use less memory than one long program", "Each module can be tested on its own", "Several programmers can write different modules at once", "A module can be reused in another program"],
  "Modules make testing, sharing the work and reuse easier, but they do not guarantee less memory: calling functions uses memory too, and usage depends on the algorithm and data.", 0)
M("x-d5-public-system", 'D', 1, ['算法效率'],
  "一個城市的水浸警告系統每分鐘要處理數千個雨量計的讀數。為甚麼高效、結構良好的程式對這類公共系統很重要？",
  ["能更快、更少出錯地發出警告", "較快的程式能令雨量計的讀數更準確", "高效的程式不再需要檢驗輸入數據", "結構良好的程式不再需要備份數據"],
  "處理大量數據時，程式愈高效、結構愈清晰，警告便愈快發出，也較少出錯；但程式速度不能改變感應器本身的準確度，數據驗證和備份仍然需要。",
  "A city's flood-warning system must process readings from thousands of rain gauges every minute. Why does efficient, well-structured code matter for a public system like this?",
  ["Warnings come out sooner and with fewer errors", "Faster code makes the gauge readings more accurate", "Efficient code no longer needs to validate input", "Well-structured code no longer needs data backups"],
  "With so much data, efficient and clearly structured code issues warnings faster and with fewer mistakes; speed cannot make the sensors more accurate, and validation and backups are still needed.", 0)
M("x-d5-else-keyword", 'D', 1, ['Python', '選擇'],
  "要令 `Closed` 只在 `is_open` 為 False 時印出，空格應填哪一個關鍵字？" + code("if is_open:\n    print('Welcome')\n____:\n    print('Closed')"),
  ["else", "elif", "elif not", "except"],
  "else 在 if 的條件不成立時執行，後面不需要再寫條件；elif（包括 elif not）後面必須接一個條件，except 只用於 try 區塊。",
  "Which keyword fills the blank so that `Closed` is printed only when `is_open` is False?" + code("if is_open:\n    print('Welcome')\n____:\n    print('Closed')"),
  ["else", "elif", "elif not", "except"],
  "else runs when the if condition is not met and takes no condition of its own; elif (and elif not) must be followed by a condition, and except belongs to a try block.", 0)
M("x-d5-elif-flat", 'D', 2, ['選擇'],
  "程式員把多層巢狀的 if-else 改寫成一條 if-elif-else，條件和結果不變。主要的好處是：",
  ["程式碼層次較少，較易閱讀和維護", "每次執行都會明顯快很多", "可以處理兩個以上的條件", "即使前面的條件成立，所有條件仍會逐一檢查"],
  "兩種寫法結果相同，速度亦相若；巢狀 if 同樣可處理多個條件。if-elif-else 不用一層層縮排下去，結構較平，較易閱讀、修改和找錯；而且一旦有條件成立，其餘的便不再檢查。",
  "A programmer rewrites a deeply nested if-else ladder as one if-elif-else chain with the same conditions and results. What is the main gain?",
  ["The code is flatter, so easier to read and maintain", "Every run of the program becomes much faster", "It can now handle more than two conditions", "Every condition is checked, even after one is true"],
  "Both versions give the same results at about the same speed, and nested ifs can handle many conditions too. The elif chain avoids indenting deeper and deeper, so it is easier to read, change and debug; once one condition is true the rest are skipped.", 0)
M("x-d5-definite-loop", 'D', 1, ['迴圈'],
  "以下哪一項工作最適合使用**確定迴圈**（重複次數固定的迴圈）？",
  ["印出 7 的乘數表，由 1 × 7 至 12 × 7", "不斷要求輸入密碼，直至輸入正確", "不斷擲骰子，直至擲出 6", "不斷讀取感應器數值，直至電池耗盡"],
  "乘數表剛好重複 12 次，次數事先已知；其餘三項要視乎條件何時成立，次數未知，較適合用 while 迴圈。",
  "Which task is best done with a **definite** loop (one that repeats a fixed number of times)?",
  ["Printing the 7 times table from 1 × 7 to 12 × 7", "Asking for a password until the right one is typed", "Rolling a dice until a 6 comes up", "Reading a sensor until its battery runs out"],
  "The times table repeats exactly 12 times, known in advance; the other three depend on when a condition comes true, so a while loop suits them better.", 0)
M("x-d5-range-step", 'D', 1, ['Python', '迴圈'],
  "`range(1, 12, 3)` 會產生哪些值？",
  ["1, 4, 7, 10", "1, 4, 7, 10, 13", "3, 6, 9", "1, 4, 7"],
  "由 1 開始，每次加 3：1、4、7、10；下一個是 13，已超過終值 12（終值本身亦不包括在內）。",
  "Which values does `range(1, 12, 3)` produce?",
  ["1, 4, 7, 10", "1, 4, 7, 10, 13", "3, 6, 9", "1, 4, 7"],
  "Start at 1 and add 3 each time: 1, 4, 7, 10; the next, 13, is past the stop value 12 (which is never included anyway).", 0)
M("x-d5-underscore", 'D', 1, ['Python', '迴圈'],
  "程式員為甚麼會寫 `for _ in range(5):`，而不是 `for i in range(5):`？",
  ["表示迴圈主體不會用到計數器的值", "防止計數器在迴圈主體內被修改", "令迴圈由 1 而不是由 0 開始數", "令 Python 建立較快、不計數的迴圈"],
  "`_` 只是普通的變數名稱，按慣例表示「這個值用不着」；它不會保護變數、不改變開始值，也不會加快速度，迴圈仍然照樣執行 5 次。",
  "Why might a programmer write `for _ in range(5):` instead of `for i in range(5):`?",
  ["To show the counter's value is not used in the body", "To stop the counter being changed inside the body", "To make the loop start counting from 1, not 0", "To make Python build a faster, uncounted loop"],
  "`_` is an ordinary variable name used by convention to mean 'this value is not needed'; it does not protect the variable, change the start or speed anything up, and the loop still runs 5 times.", 0)
F("x-d5-pretest-zero", 'D', 2, ['Python', '迴圈', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("k = 12\nwhile k < 10:\n    k = k + 5\nprint(k)"),
  "while 是前測迴圈，先檢查條件才執行主體。12 < 10 不成立，主體一次也不執行，k 保持 12。",
  "What does the Python code below output?" + code("k = 12\nwhile k < 10:\n    k = k + 5\nprint(k)"),
  "A while loop is pre-test: the condition is checked before the body runs. 12 < 10 is false, so the body never runs and k stays 12.", ['12'])
F("x-d5-break-count", 'D', 2, ['Python', '迴圈', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("readings = [7, 3, -2, 5, -8, 4]\nchecks = 0\nfor r in readings:\n    checks = checks + 1\n    if r < 0:\n        break\nprint(checks)"),
  "檢查 7、3、-2 後便找到第一個負數，break 立即離開迴圈，餘下 3 個讀數不用再檢查。這就是以「提早退出」優化迴圈。",
  "What does the Python code below output?" + code("readings = [7, 3, -2, 5, -8, 4]\nchecks = 0\nfor r in readings:\n    checks = checks + 1\n    if r < 0:\n        break\nprint(checks)"),
  "After checking 7, 3 and -2 the first negative is found and break leaves the loop at once, skipping the other 3 readings. This is an early exit that saves work.", ['3'])
M("x-d5-loop-terminate", 'D', 1, ['Python', '迴圈'],
  "空格應填哪一行，才能確保迴圈最終會結束？" + code("lives = 5\nwhile lives > 0:\n    print('Play')\n    ____"),
  ["lives = lives - 1", "lives = lives + 1", "lives == lives - 1", "print(lives - 1)"],
  "條件是 lives > 0，所以 lives 必須逐步減少至 0。`lives == lives - 1` 只是比較，`print(lives - 1)` 只是顯示，兩者都沒有改變 lives；`+ 1` 更令它愈來愈大，都會造成無限迴圈。",
  "Which line in the blank makes sure the loop eventually ends?" + code("lives = 5\nwhile lives > 0:\n    print('Play')\n    ____"),
  ["lives = lives - 1", "lives = lives + 1", "lives == lives - 1", "print(lives - 1)"],
  "The condition is lives > 0, so lives must count down to 0. `lives == lives - 1` only compares and `print(lives - 1)` only displays, so neither changes lives, and `+ 1` makes it grow: all three loop forever.", 0)
F("x-d5-continue-break", 'D', 3, ['Python', '迴圈', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("count = 0\nfor n in [9, 2, 6, 15, 4, 20, 3]:\n    if n % 3 != 0:\n        continue\n    if n > 12:\n        break\n    count = count + 1\nprint(count)"),
  "9 是 3 的倍數且不大於 12，count = 1；2 不是 3 的倍數，continue 跳過；6 令 count = 2；15 大於 12，break 結束整個迴圈，之後的 4、20、3 不再處理。",
  "What does the Python code below output?" + code("count = 0\nfor n in [9, 2, 6, 15, 4, 20, 3]:\n    if n % 3 != 0:\n        continue\n    if n > 12:\n        break\n    count = count + 1\nprint(count)"),
  "9 is a multiple of 3 and not over 12, so count = 1; 2 is skipped by continue; 6 makes count = 2; 15 is over 12, so break ends the whole loop and 4, 20, 3 are never looked at.", ['2'])

# ---------------------------------------------------------------- 5 short questions
M("x-d5-const-name", 'D', 1, ['Python', '常數'],
  "按 Python 的慣例，一個在程式執行期間永不改變的 10% 服務費率應寫成：",
  ["SERVICE_RATE = 0.1", "serviceRate = 0.1", "Service_Rate = 0.1", "const service_rate = 0.1"],
  "Python 沒有真正的常數，慣例是用全大寫字母加底線命名，提醒程式員不要修改它。Python 沒有 const 關鍵字（那是其他語言的寫法），會出現語法錯誤。",
  "By Python convention, how should a 10% service rate that never changes while the program runs be written?",
  ["SERVICE_RATE = 0.1", "serviceRate = 0.1", "Service_Rate = 0.1", "const service_rate = 0.1"],
  "Python has no true constants; the convention is a name in capitals with underscores, warning programmers not to change it. Python has no const keyword (that comes from other languages), so that line is a syntax error.", 0)
F("x-d5-total-periods", 'D', 1, ['Python', '運算'],
  "一個健身會籍為期 3 年，每季（每 3 個月）付款一次。程式中 `YEARS = 3`。要計算付款總次數，`PAYMENTS = YEARS * ____` 的空格應填甚麼數字？",
  "每年有 4 季，所以 PAYMENTS = 3 × 4 = 12 次。",
  "A gym plan lasts 3 years and is paid every quarter (every 3 months). The program has `YEARS = 3`. To work out the number of payments, what number fills the blank in `PAYMENTS = YEARS * ____`?",
  "A year has 4 quarters, so PAYMENTS = 3 × 4 = 12.", ['4'])
F("x-d5-percent-format", 'D', 2, ['Python', '字串'],
  "以下 Python 程式的輸出是甚麼？" + code("ANNUAL = 0.06\nmonthly = ANNUAL / 12\nprint(f'{monthly:.2%}')"),
  "0.06 ÷ 12 = 0.005。格式 `.2%` 會把數值乘以 100、保留 2 位小數並加上 % 號，所以輸出 0.50%。",
  "What does the Python code below output?" + code("ANNUAL = 0.06\nmonthly = ANNUAL / 12\nprint(f'{monthly:.2%}')"),
  "0.06 ÷ 12 = 0.005. The `.2%` format multiplies by 100, keeps 2 decimal places and adds a % sign: 0.50%.", ['0.50%'])
F("x-d5-slice-start", 'D', 2, ['Python', '字串'],
  "`book = 'SCI-0472-B'`。要令 `book[__:8]` 得出 `'0472'`，空格應填甚麼數字？",
  "索引由 0 開始：S = 0、C = 1、I = 2、'-' = 3，所以 '0' 在索引 4；切片 [4:8] 取索引 4 至 7。",
  "`book = 'SCI-0472-B'`. What number fills the blank so that `book[__:8]` gives `'0472'`?",
  "Indexes start at 0: S = 0, C = 1, I = 2, '-' = 3, so '0' is at index 4; the slice [4:8] takes indexes 4 to 7.", ['4'])
F("x-d5-fstring", 'D', 1, ['Python', '字串'],
  "以下 Python 程式的輸出是甚麼？" + code("floor = 3\nroom = 'B'\nprint(f'Room {floor}{room}, floor {floor}')"),
  "f-string 會把大括號內的變數換成它的值：`{floor}` 是 3，`{room}` 是 B。",
  "What does the Python code below output?" + code("floor = 3\nroom = 'B'\nprint(f'Room {floor}{room}, floor {floor}')"),
  "An f-string replaces each name in braces with its value: `{floor}` is 3 and `{room}` is B.", ['Room 3B, floor 3'])
M("x-d5-elif-order", 'D', 2, ['Python', '選擇'],
  "為甚麼以下程式必須先測試 `units > 400`，然後才測試 `units > 200`？" + code("units = int(input())\nif units > 400:\n    rate = 1.5\nelif units > 200:\n    rate = 1.2\nelse:\n    rate = 1.0"),
  ["否則 500 度會得到 1.2 的收費率", "否則 300 度會得到 1.5 的收費率", "否則 else 部分永遠不會執行", "Python 規定要先測試較大的數字"],
  "if-elif-else 由上而下檢查，第一個成立的條件便會執行，其餘全部略過。若先測 > 200，500 度會先符合它，被錯誤地歸入 1.2；300 度兩種次序都得 1.2，200 度或以下仍會執行 else。",
  "Why must the code below test `units > 400` before `units > 200`?" + code("units = int(input())\nif units > 400:\n    rate = 1.5\nelif units > 200:\n    rate = 1.2\nelse:\n    rate = 1.0"),
  ["Otherwise 500 units would get rate 1.2", "Otherwise 300 units would get rate 1.5", "Otherwise the else branch would never run", "Python requires larger numbers to be tested first"],
  "An if-elif-else chain is checked top-down and only the first true branch runs. Testing > 200 first, 500 units would match it and wrongly get 1.2; 300 units gets 1.2 either way, and 200 or less still reaches else.", 0)
M("x-d5-discount-expr", 'D', 1, ['Python', '運算'],
  "`d = 0.15` 是折扣率。以下哪一個運算式能計算打折後的價錢？",
  ["price * (1 - d)", "price - d", "price * d", "price / (1 + d)"],
  "減價 15% 即付原價的 85%：price × (1 − 0.15)。`price * d` 只是折扣金額；`price - d` 只減去 0.15 元。",
  "`d = 0.15` is the discount rate. Which expression gives the price after the discount?",
  ["price * (1 - d)", "price - d", "price * d", "price / (1 + d)"],
  "15% off means paying 85% of the price: price × (1 − 0.15). `price * d` is only the amount saved; `price - d` takes off just $0.15.", 0)
M("x-d5-isdigit-check", 'D', 3, ['Python', '字串', '數據驗證'],
  "在 `['7', '3.5', 'abc', '-2']` 之中，哪些項目令 `s.replace('.', '', 1).isdigit()` 的結果為 True？",
  ["只有 '7' 和 '3.5'", "只有 '7'", "'7'、'3.5' 和 '-2'", "全部四項"],
  "'3.5' 去掉一個小數點變成 '35'，全是數字，所以是 True；'-2' 的減號不是數字，'abc' 也不是，兩者都是 False。",
  "For which items in `['7', '3.5', 'abc', '-2']` is `s.replace('.', '', 1).isdigit()` True?",
  ["'7' and '3.5' only", "'7' only", "'7', '3.5' and '-2'", "All four"],
  "Removing one dot turns '3.5' into '35', all digits, so it is True; the minus sign in '-2' is not a digit, and neither is 'abc', so both give False.", 0)
M("x-d5-keyerror", 'D', 1, ['錯誤類型'],
  "`marks = {'Amy': 78}` 之後執行 `print(marks['Ben'])`，程式停止並顯示 KeyError。這屬於哪一類錯誤？",
  ["執行時錯誤", "語法錯誤", "邏輯錯誤"],
  "語法正確，程式也開始了執行，但執行到這一行時字典中找不到鍵 'Ben'，程式中途停止，所以是執行時錯誤。",
  "After `marks = {'Amy': 78}`, running `print(marks['Ben'])` stops the program with a KeyError. What type of error is this?",
  ["Run-time error", "Syntax error", "Logic error"],
  "The syntax is fine and the program starts, but at that line the dictionary has no key 'Ben', so it stops mid-run: a run-time error.", 0)
M("x-d5-flag-set", 'D', 2, ['Python', '搜尋'],
  "空格應填哪一行，才能令迴圈在找到座位後立即停止？" + code("seats = [4, 9, 13, 21, 30]\nwant = 13\nfound = False\ni = 0\nwhile i < len(seats) and not found:\n    if seats[i] == want:\n        ____\n    i = i + 1"),
  ["found = True", "found = False", "found == True", "i = i + 1"],
  "把旗標 found 設為 True 後，while 條件中的 `not found` 便不成立，迴圈結束。`found == True` 只是比較，沒有改變 found；多加一次 `i = i + 1` 只會跳過下一項。",
  "Which line fills the blank so the loop stops right after the seat is found?" + code("seats = [4, 9, 13, 21, 30]\nwant = 13\nfound = False\ni = 0\nwhile i < len(seats) and not found:\n    if seats[i] == want:\n        ____\n    i = i + 1"),
  ["found = True", "found = False", "found == True", "i = i + 1"],
  "Setting the flag found to True makes `not found` false, so the while loop ends. `found == True` only compares and leaves found unchanged; an extra `i = i + 1` just skips the next item.", 0)
F("x-d5-early-exit-count", 'D', 2, ['搜尋', '算法效率'],
  "一個搜尋由索引 0 開始逐項檢查，一找到目標便停止。在下圖的列表中找 8，共要檢查多少個項目？（不提早退出的 for 迴圈會檢查全部 10 個。）",
  "8 在索引 2，所以檢查索引 0、1、2 共 3 個項目便停止，比檢查全部 10 個少了 7 次比較。",
  "A search checks items from index 0 and stops as soon as it finds the target. How many items does it check to find 8 in the list below? (A for loop with no early exit would check all 10.)",
  "8 is at index 2, so it checks indexes 0, 1 and 2, three items, then stops: 7 fewer comparisons than checking all 10.", ['3'],
  fig=SVG(500, 80, ARRAY([15, 22, 8, 41, 37, 19, 26, 50, 11, 33], 30, 30, 44, 36)))

# ---------------------------------------------------------------- 5 long questions
F("x-d5-max-index-tie", 'D', 3, ['Python', '子程式', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("def pos_of_max(L):\n    best = 0\n    for i in range(1, len(L)):\n        if L[i] > L[best]:\n            best = i\n    return best\n\nprint(pos_of_max([4, 9, 2, 9, 5]))"),
  "i = 1 時 9 > 4，best = 1；i = 3 時 9 > 9 不成立（用的是 >，不是 >=），best 保持 1。所以函數傳回**第一個**最大值的索引 1。",
  "What does the Python code below output?" + code("def pos_of_max(L):\n    best = 0\n    for i in range(1, len(L)):\n        if L[i] > L[best]:\n            best = i\n    return best\n\nprint(pos_of_max([4, 9, 2, 9, 5]))"),
  "At i = 1, 9 > 4 so best = 1; at i = 3, 9 > 9 is false (the test is >, not >=), so best stays 1. The function returns the index of the **first** largest value: 1.", ['1'])
F("x-d5-drop-extremes", 'D', 2, ['Python', '追蹤'],
  "七位評判的分數如下。去掉最高分和最低分後，取其餘五個分數的平均。以下 Python 程式的輸出是甚麼？" + code("s = [7.5, 8.0, 6.5, 9.0, 8.5, 7.0, 8.0]\nmid = sum(s) - max(s) - min(s)\nprint(mid / 5)"),
  "總和 54.5，減去最高 9.0 和最低 6.5，得 39.0；39.0 ÷ 5 = 7.8。",
  "Seven judges give the scores below. The highest and lowest are dropped and the other five averaged. What does the Python code output?" + code("s = [7.5, 8.0, 6.5, 9.0, 8.5, 7.0, 8.0]\nmid = sum(s) - max(s) - min(s)\nprint(mid / 5)"),
  "The total is 54.5; removing the highest 9.0 and lowest 6.5 leaves 39.0, and 39.0 ÷ 5 = 7.8.", ['7.8'])
F("x-d5-early-exit-million", 'D', 2, ['算法效率', '搜尋'],
  "程式逐一檢查 1 000 000 個讀數，一找到讀數 0 便立即停止。第一個 0 是第 250 000 個讀數。程式共檢查了多少個讀數？",
  "提早退出：找到後即停止，只檢查 250 000 個，省下 750 000 次比較；若每次都掃描整個列表，便要檢查全部 1 000 000 個。",
  "A program checks 1 000 000 readings one by one and stops as soon as it finds a reading of 0. The first 0 is the 250 000th reading. How many readings does it check?",
  "Early exit stops once it is found, so only 250 000 are checked, saving 750 000 comparisons; always scanning the whole list would check all 1 000 000.", ['250000', '250,000'])
M("x-d5-modular-pair", 'D', 1, ['模組化'],
  "比賽程式把「找出最高和最低分」和「計算平均分」寫成兩個獨立的函數。以下哪一組**都是**這樣做的好處？",
  ["每個函數可獨立測試，也可在其他程式重用", "每個函數可獨立測試，而且程式一定較省記憶體", "每個函數可在別處重用，而且程式一定執行得較快", "每個函數可在別處重用，而且不可能有邏輯錯誤"],
  "模組化的好處是易於測試、除錯、維護和重用；其餘三項的後半句都不成立：它不保證較省記憶體、較快或沒有錯誤。",
  "A competition program puts 'find the highest and lowest' and 'work out the average' in two separate functions. Which pair are **both** benefits of this?",
  ["Each can be tested on its own and reused in other programs", "Each can be tested on its own and the program needs less memory", "Each can be reused elsewhere and the program always runs faster", "Each can be reused elsewhere and logic errors become impossible"],
  "Modules are easier to test, debug, maintain and reuse; the second half of each other option is false, since modules guarantee neither less memory, more speed nor freedom from bugs.", 0)
M("x-d5-abstraction", 'D', 1, ['計算思維'],
  "一個跑步程式只按完成時間為跑手排名，而不理會他們的運動衣顏色和居住地區。這是計算思維的哪一個步驟？",
  ["抽象化", "分解", "模式識別", "算法設計"],
  "抽象化是只保留解決問題所需的重要資料（完成時間），略去無關的細節（衣服顏色、居住地區）。",
  "A running app ranks runners only by finishing time and ignores their shirt colour and home district. Which computational-thinking step is this?",
  ["Abstraction", "Decomposition", "Pattern recognition", "Algorithm design"],
  "Abstraction keeps only the details the problem needs (finishing time) and leaves out the irrelevant ones (shirt colour, district).", 0)
M("x-d5-len-reject", 'D', 2, ['Python', '數據驗證'],
  "會員編號必須剛好是 6 個字元。空格應填哪一個條件？" + code("def check_code(code):\n    if ____:\n        return False\n    return True"),
  ["len(code) != 6", "len(code) > 6", "len(code) < 6", "code != 6"],
  "長度不等於 6（太短或太長）都要拒絕。`> 6` 會接受太短的編號，`< 6` 會接受太長的；`code != 6` 把字串與數字比較，永遠成立，會拒絕所有編號。",
  "A membership code must be exactly 6 characters long. Which condition fills the blank?" + code("def check_code(code):\n    if ____:\n        return False\n    return True"),
  ["len(code) != 6", "len(code) > 6", "len(code) < 6", "code != 6"],
  "Any length other than 6, too short or too long, must be rejected. `> 6` lets short codes through and `< 6` lets long ones through; `code != 6` compares a string with a number, is always true and rejects everything.", 0)
M("x-d5-floor-slice", 'D', 2, ['Python', '字串'],
  "房間編號的格式如 `R0712`：先是 `R`，然後是 2 位數的樓層（`07`），最後是 2 位數的房號（`12`）。以下哪一個切片可取出樓層數字？",
  ["code[1:3]", "code[0:2]", "code[1:2]", "code[2:4]"],
  "R 在索引 0，樓層數字在索引 1 和 2；切片 [1:3] 由索引 1 取到索引 3 之前。",
  "Room codes look like `R0712`: an `R`, then a 2-digit floor (`07`), then a 2-digit room number (`12`). Which slice gives the floor digits?",
  ["code[1:3]", "code[0:2]", "code[1:2]", "code[2:4]"],
  "R is at index 0 and the floor digits are at indexes 1 and 2; the slice [1:3] runs from index 1 up to, but not including, index 3.", 0)
FLOOR_CODE = "floor = int(code[1:3])\nif floor >= 1 and floor <= 12:\n    print('Valid floor')\nelse:\n    print('Invalid floor')"
M("x-d5-floor-normal", 'D', 1, ['測試', '數據驗證'],
  "以下程式檢查樓層。哪一個 floor 值會印出 `Valid floor`，但**不是**邊界值？" + code(FLOOR_CODE),
  ["7", "1", "12", "13"],
  "有效範圍是 1 至 12。1 和 12 是邊界值，13 是無效值；7 在範圍中間，是正常數據。",
  "The code below checks the floor. Which floor value prints `Valid floor` but is **not** a boundary value?" + code(FLOOR_CODE),
  ["7", "1", "12", "13"],
  "The valid range is 1 to 12. 1 and 12 are the boundaries and 13 is invalid; 7 sits inside the range, so it is normal data.", 0)
M("x-d5-floor-invalid", 'D', 1, ['測試', '數據驗證'],
  "以下程式檢查樓層。哪一個 floor 值會印出 `Invalid floor`？" + code(FLOOR_CODE),
  ["0", "1", "6", "12"],
  "0 小於 1，條件 `floor >= 1` 不成立，所以執行 else。1、6、12 都在 1 至 12 之內。",
  "The code below checks the floor. Which floor value prints `Invalid floor`?" + code(FLOOR_CODE),
  ["0", "1", "6", "12"],
  "0 is below 1, so `floor >= 1` fails and the else branch runs. 1, 6 and 12 are all within 1 to 12.", 0)
F("x-d5-floor-max", 'D', 1, ['測試', '邊界值'],
  "以下程式檢查樓層。會印出 `Valid floor` 的**最大** floor 值是多少？" + code(FLOOR_CODE),
  "條件 `floor <= 12` 包括 12，所以 12 是上邊界值；13 便會印出 `Invalid floor`。",
  "The code below checks the floor. What is the **largest** floor value that still prints `Valid floor`?" + code(FLOOR_CODE),
  "The test `floor <= 12` includes 12, so 12 is the upper boundary; 13 would print `Invalid floor`.", ['12'])
M("x-d5-pattern-reuse", 'D', 2, ['計算思維'],
  "學校已有一個檢查房間編號的程式（檢查長度、切出數字、檢查是否數字、檢查範圍）。開發者發現儲物櫃編號也可用相同的步驟檢查，於是重用這些步驟，只修改字首和範圍。這是計算思維的哪一個步驟？",
  ["模式識別", "抽象化", "分解", "算法設計"],
  "模式識別是找出新問題與已解決問題之間的相似之處，再把現有的解法套用過來。",
  "A school already has a checker for room codes (check length, slice out the digits, check they are numeric, check the range). A developer sees that locker codes can be checked with the same steps, so reuses them and only changes the prefix and the limits. Which computational-thinking step is this?",
  ["Pattern recognition", "Abstraction", "Decomposition", "Algorithm design"],
  "Pattern recognition means spotting what a new problem shares with one already solved, then adapting the existing solution; no new algorithm is designed here.", 0)
M("x-d5-id-string", 'D', 2, ['數據類型'],
  "為甚麼 `00451` 這類編號應儲存為字串，而不是整數？",
  ["存成整數會失去前面的 0", "字串一定比整數使用較少記憶體", "整數無法儲存這樣的 5 位數", "只有字串才可以作為字典的鍵"],
  "編號不用作計算，而且前面的 0 有意義；存成整數會變成 451。整數可以儲存大得多的數，也可以作為字典的鍵。",
  "Why should an ID such as `00451` be stored as a string rather than an integer?",
  ["As an integer it would lose its leading zeros", "Strings always take less memory than integers", "An integer cannot hold a 5-digit value like this", "Only strings can be used as dictionary keys"],
  "IDs are not used in calculations and their leading zeros matter; as an integer it would become 451. Integers can hold far bigger values and can also be dictionary keys.", 0)


# ================================================================ Chapter 6: program development (III) - basic programs, searching, checking order
# ---------------------------------------------------------------- 6 multiple choice
M("x-d6-slice-first3", 'D', 1, ['Python', '字串'],
  "`word = 'Typhoon'`。以下哪一個運算式得出 `'Typ'`？",
  ["word[0:3]", "word[1:3]", "word[:2]", "word[3:]"],
  "[0:3] 取索引 0、1、2，即 'Typ'；[1:3] 是 'yp'，[:2] 是 'Ty'，[3:] 是 'hoon'。",
  "`word = 'Typhoon'`. Which expression gives `'Typ'`?",
  ["word[0:3]", "word[1:3]", "word[:2]", "word[3:]"],
  "[0:3] takes indexes 0, 1, 2, giving 'Typ'; [1:3] is 'yp', [:2] is 'Ty' and [3:] is 'hoon'.", 0)
F("x-d6-neg-index", 'D', 1, ['Python', '字串'],
  "`code = 'HK852'`。`code[-2]` 的值是甚麼？",
  "負索引由尾數起：-1 是 '2'，-2 是 '5'。",
  "`code = 'HK852'`. What is `code[-2]`?",
  "Negative indexes count from the end: -1 is '2' and -2 is '5'.", ['5'])
M("x-d6-os-module", 'D', 1, ['Python'],
  "Python 哪一個標準模組提供 `listdir()` 和 `rename()`，用來處理檔案和資料夾（例如把一批相片逐一改名）？",
  ["os", "sys", "io", "glob"],
  "os 模組提供與作業系統互動的功能，例如列出資料夾內容（os.listdir）和為檔案改名（os.rename）。glob 只能按模式找出檔案名稱，不能改名。",
  "Which Python standard module provides `listdir()` and `rename()` for working with files and folders (for example, renaming a batch of photos)?",
  ["os", "sys", "io", "glob"],
  "The os module talks to the operating system, for example listing a folder (os.listdir) and renaming files (os.rename). glob only finds file names matching a pattern and cannot rename.", 0)
F("x-d6-mean", 'D', 1, ['Python', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("marks = [12, 15, 9, 20]\nprint(sum(marks) / len(marks))"),
  "總和 56，共 4 個數，56 ÷ 4 = 14.0（`/` 的結果是浮點數）。",
  "What does the Python code below output?" + code("marks = [12, 15, 9, 20]\nprint(sum(marks) / len(marks))"),
  "The total is 56 over 4 numbers: 56 ÷ 4 = 14.0 (`/` always gives a float).", ['14.0', '14'])
F("x-d6-step-slice", 'D', 2, ['Python', '字串'],
  "`'ABCDEFGHI'[1::3]` 的值是甚麼？",
  "由索引 1 開始，每次跳 3 個：索引 1、4、7，即 B、E、H。",
  "What is `'ABCDEFGHI'[1::3]`?",
  "Start at index 1 and step by 3: indexes 1, 4, 7, giving B, E, H.", ['BEH'])
F("x-d6-loop-iterations", 'D', 2, ['Python', '迴圈', '子程式'],
  "呼叫 `power_of_two(5)` 時，迴圈主體共執行多少次？" + code("def power_of_two(n):\n    r = 1\n    for i in range(1, n):\n        r = r * 2\n    return r"),
  "range(1, 5) 產生 1、2、3、4，共 4 次；r 由 1 變成 16。",
  "When `power_of_two(5)` is called, how many times does the loop body run?" + code("def power_of_two(n):\n    r = 1\n    for i in range(1, n):\n        r = r * 2\n    return r"),
  "range(1, 5) gives 1, 2, 3, 4: 4 times, and r goes from 1 to 16.", ['4'])
M("x-d6-lut-benefit", 'D', 2, ['查找表'],
  "程式要把月份名稱轉換為數字。它沒有寫 12 個 if-elif 分支，而是使用查找表 `MONTH = {'Jan': 1, 'Feb': 2, ...}`。主要的好處是：",
  ["程式較短，要修改只需改動表中的項目", "數據不佔記憶體，不像 if-elif 分支那樣", "拼錯的月份名稱會自動被更正", "從此不再需要檢驗用戶的輸入"],
  "查找表把數據和程式邏輯分開：一次查閱（如 `MONTH['Mar']`）便得到結果，要修改只需改動表中的數據。表本身仍佔記憶體，拼錯的名稱（如 'Mrch'）只會找不到，所以輸入仍要檢驗。",
  "A program turns month names into numbers. Instead of 12 if-elif branches it uses the lookup table `MONTH = {'Jan': 1, 'Feb': 2, ...}`. What is the main benefit?",
  ["Shorter code; changes only mean editing the table", "The data takes no memory, unlike if-elif branches", "Misspelt month names are corrected automatically", "User input no longer needs to be validated at all"],
  "A lookup table keeps the data apart from the logic: one lookup such as `MONTH['Mar']` gives the answer, and changes only mean editing the table. The table still uses memory, and a misspelt name like 'Mrch' is simply not found, so input still needs checking.", 0)
F("x-d6-reverse", 'D', 1, ['Python', '字串'],
  "`'LIVE'[::-1]` 的值是甚麼？",
  "步長 -1 由最後一個字元倒序取到第一個：E、V、I、L。",
  "What is `'LIVE'[::-1]`?",
  "A step of -1 walks from the last character back to the first: E, V, I, L.", ['EVIL'])
M("x-d6-sequence-next", 'D', 3, ['Python', '迴圈', '追蹤'],
  "以下 Python 程式依次印出哪三個數？" + code("a, b = 2, 1\nfor _ in range(3):\n    a, b = b, a + b\n    print(b)"),
  ["3, 4, 7", "1, 3, 4", "3, 5, 8", "2, 3, 5"],
  "每次新的 a 是舊的 b，新的 b 是舊的 a + b（右邊的值同時計算）：(1, 3)、(3, 4)、(4, 7)，印出 3、4、7。",
  "Which three numbers does the Python code below print, in order?" + code("a, b = 2, 1\nfor _ in range(3):\n    a, b = b, a + b\n    print(b)"),
  ["3, 4, 7", "1, 3, 4", "3, 5, 8", "2, 3, 5"],
  "Each pass the new a is the old b and the new b is old a + old b (the right side is worked out first): (1, 3), (3, 4), (4, 7), so it prints 3, 4, 7.", 0)
YN("x-d6-builtin-sum", 'D', 1, ['算法效率', 'Python'],
  "要把列表中 1 000 000 個數相加，`sum(nums)` 通常比自己用 Python 寫的 for 迴圈快嗎？",
  "內置函數以經過優化的 C 語言實作，省去 Python 逐句執行迴圈的額外開銷，所以通常較快。",
  "To add up 1 000 000 numbers in a list, is `sum(nums)` usually faster than a for loop you write yourself in Python?",
  "Built-in functions are written in optimised C, avoiding the overhead of Python running the loop statement by statement, so they are usually faster.", True)
F("x-d6-pad-zeros", 'D', 2, ['Python', '字串'],
  "`f'photo_{7:03}.png'` 的結果是甚麼？",
  "`:03` 表示至少 3 位寬，不足的在前面補 0：7 變成 007。",
  "What does `f'photo_{7:03}.png'` produce?",
  "`:03` means at least 3 digits wide, padded with leading zeros: 7 becomes 007.", ['photo_007.png'])
M("x-d6-in-bool", 'D', 1, ['Python', '搜尋'],
  "`'z' in 'pizza'` 的結果是甚麼？",
  ["True", "2", "'z'", "出現錯誤"],
  "in 運算子只回答「有沒有」，結果是布林值 True 或 False，不會給出位置；要位置可用 find() 或 index()。",
  "What does `'z' in 'pizza'` give?",
  ["True", "2", "'z'", "An error"],
  "The in operator only answers 'is it there?', giving the Boolean True or False, not a position; use find() or index() for that.", 0)
F("x-d6-last-match", 'D', 2, ['Python', '搜尋', '追蹤'],
  "列表 A 如下圖所示。以下 Python 程式的輸出是甚麼？" + code("pos = -1\nfor i in range(len(A)):\n    if A[i] == 7:\n        pos = i\nprint(pos)"),
  "迴圈沒有 break，每次找到 7 都會更新 pos：0 → 2 → 4，最後保留**最後一次**出現的索引 4。",
  "List A is shown below. What does the Python code output?" + code("pos = -1\nfor i in range(len(A)):\n    if A[i] == 7:\n        pos = i\nprint(pos)"),
  "There is no break, so every 7 updates pos: 0 → 2 → 4. It ends with the index of the **last** match, 4.", ['4'],
  fig=SVG(320, 80, ARRAY([7, 2, 7, 9, 7, 4], 40, 30, 44, 36, idx_label='i') + TX(20, 54, 'A', 15, 'middle', GOLD, True, True)))
M("x-d6-min-zero-init", 'D', 2, ['Python', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("temps = [18, 22, 15, 27]\nlow = 0\nfor t in temps:\n    if t < low:\n        low = t\nprint(low)"),
  ["0", "15", "18", "27"],
  "所有溫度都大於 0，`t < low` 永遠不成立，low 保持 0，而 0 根本不在數據中。應以 temps[0] 作初始值。",
  "What does the Python code below output?" + code("temps = [18, 22, 15, 27]\nlow = 0\nfor t in temps:\n    if t < low:\n        low = t\nprint(low)"),
  ["0", "15", "18", "27"],
  "Every temperature is above 0, so `t < low` is never true and low stays 0, a value not even in the data. Start with temps[0] instead.", 0)
M("x-d6-descending", 'D', 2, ['檢查次序'],
  "列表 L 是**遞減**排列（容許相鄰兩項相等），當且僅當每一對相鄰項目都符合：",
  ["L[i] >= L[i+1]", "L[i] < L[i+1]", "L[i] == L[i+1]", "L[i] <= L[i+1]"],
  "遞減即每一項都不小於下一項；`<=` 是遞增的條件，`==` 只適用於全部相等的列表。",
  "A list L is in **descending** order (equal neighbours allowed) exactly when every adjacent pair satisfies:",
  ["L[i] >= L[i+1]", "L[i] < L[i+1]", "L[i] == L[i+1]", "L[i] <= L[i+1]"],
  "Descending means no item is smaller than the next one; `<=` is the ascending test and `==` only fits a list of equal values.", 0)

# ---------------------------------------------------------------- 6 short questions
M("x-d6-ipo-output", 'D', 1, ['問題分析', '輸入處理輸出'],
  "一個程式根據行車距離和等候時間計算的士車費。以下哪一項是**輸出**？",
  ["要付的車費", "行車距離", "等候時間", "每公里的收費（程式內的常數）"],
  "距離和等候時間是輸入，每公里收費是程式內固定的常數，計算出來的車費才是輸出。",
  "A program works out a taxi fare from the distance travelled and the waiting time. Which is the **output**?",
  ["The fare to pay", "The distance travelled", "The waiting time", "The charge per km (a constant in the program)"],
  "The distance and waiting time are inputs and the charge per km is a fixed constant; the fare worked out is the output.", 0)
F("x-d6-plan-payments", 'D', 1, ['Python', '運算'],
  "一個儲蓄計劃每 2 星期供款一次，為期 3 年（每年以 52 星期計）。`YEARS = 3`。`YEARS * 52 // 2` 的值是多少？",
  "每年 52 星期，每 2 星期一次即 26 次；3 年共 3 × 52 ÷ 2 = 78 次。",
  "A savings plan takes a payment every 2 weeks for 3 years (52 weeks a year). `YEARS = 3`. What is `YEARS * 52 // 2`?",
  "52 weeks a year with a payment every 2 weeks is 26 a year; over 3 years that is 3 × 52 ÷ 2 = 78.", ['78'])
F("x-d6-income-func", 'D', 2, ['Python', '子程式', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("def after_discount(prices, d):\n    total = 0\n    for p in prices:\n        total = total + p * (1 - d)\n    return total\n\nprint(after_discount([40, 60, 100], 0.25))"),
  "每項都打 75 折：30 + 45 + 75 = 150.0（乘以小數，結果是浮點數）。",
  "What does the Python code below output?" + code("def after_discount(prices, d):\n    total = 0\n    for p in prices:\n        total = total + p * (1 - d)\n    return total\n\nprint(after_discount([40, 60, 100], 0.25))"),
  "Each price is cut by 25%: 30 + 45 + 75 = 150.0 (multiplying by a decimal gives a float).", ['150.0', '150'])
F("x-d6-income-calls", 'D', 2, ['Python', '子程式', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("def income(sales, d):\n    return sum(sales) * (1 - d)\n\nday = income([30, 70], 0) + income([50, 150], 0.2)\nprint(day)"),
  "第一次呼叫：100 × 1 = 100；第二次：200 × 0.8 = 160.0。100 + 160.0 = 260.0。同一個函數以不同引數呼叫兩次。",
  "What does the Python code below output?" + code("def income(sales, d):\n    return sum(sales) * (1 - d)\n\nday = income([30, 70], 0) + income([50, 150], 0.2)\nprint(day)"),
  "First call: 100 × 1 = 100; second call: 200 × 0.8 = 160.0. 100 + 160.0 = 260.0. One function, called twice with different arguments.", ['260.0', '260'])
F("x-d6-slice-indices", 'D', 2, ['Python', '字串'],
  "`ref = 'HK-TSW-0091'`。要令 `ref[__:__]` 得出 `'TSW'`，兩個索引應是甚麼？（以「開始:結束」格式作答，例如 `1:2`）",
  "H = 0、K = 1、'-' = 2，T 在索引 3，W 在索引 5；結束索引要多 1，所以是 [3:6]。",
  "`ref = 'HK-TSW-0091'`. Which two indexes make `ref[__:__]` give `'TSW'`? (Answer as start:end, for example `1:2`.)",
  "H = 0, K = 1, '-' = 2, so T is at index 3 and W at index 5; the end index is one past the last, giving [3:6].", ['3:6'])
M("x-d6-fstring-slice", 'D', 2, ['Python', '字串'],
  "`d = '2026-09-30'`。以下哪一句會印出 `Month: 09, Day: 30`？",
  ["print(f'Month: {d[5:7]}, Day: {d[8:10]}')", "print(f'Month: {d[4:6]}, Day: {d[7:9]}')", "print('Month: {d[5:7]}, Day: {d[8:10]}')", "print(f'Month: d[5:7], Day: d[8:10]')"],
  "月份在索引 5、6，日子在索引 8、9。字串前面要有 f，而且運算式要放在大括號內才會被計算；第二項的切片會取到減號。",
  "`d = '2026-09-30'`. Which statement prints `Month: 09, Day: 30`?",
  ["print(f'Month: {d[5:7]}, Day: {d[8:10]}')", "print(f'Month: {d[4:6]}, Day: {d[7:9]}')", "print('Month: {d[5:7]}, Day: {d[8:10]}')", "print(f'Month: d[5:7], Day: d[8:10]')"],
  "The month is at indexes 5-6 and the day at 8-9. The string needs the f prefix and the expressions must be inside braces; the second option's slices pick up the dashes.", 0)
M("x-d6-min-init", 'D', 2, ['算法'],
  "要找出非空列表 `prices` 的最小值，`low` 以下列哪一個作初始值一定正確？",
  ["prices[0]", "0", "-999999", "prices[len(prices)]"],
  "以列表的第一項作初始值，起點必定是真實數據；0 或 -999999 可能比所有數據都小，令結果出錯；`prices[len(prices)]` 超出了最後的索引，會出現執行時錯誤。",
  "To find the minimum of a non-empty list `prices`, which starting value for `low` always works?",
  ["prices[0]", "0", "-999999", "prices[len(prices)]"],
  "Starting from the first item guarantees a real data value; 0 or -999999 may be smaller than everything, giving a wrong result, and `prices[len(prices)]` is one past the last index, a run-time error.", 0)
M("x-d6-longest-jump", 'D', 2, ['Python', '算法'],
  "要在列表 `d` 中找出**最遠**的跳遠成績，兩個空格（A、B）應分別填甚麼？" + code("best = d[0]\nfor i in range(1, len(d)):\n    if d[i] __A__ best:\n        best = __B__"),
  ["A：`>`，B：`d[i]`", "A：`<`，B：`d[i]`", "A：`>`，B：`i`", "A：`==`，B：`best`"],
  "要找最大值，遇到比 best 更大的便更新；best 儲存的是數值 d[i]，不是索引 i。",
  "To find the **longest** jump in list `d`, what fills blanks A and B?" + code("best = d[0]\nfor i in range(1, len(d)):\n    if d[i] __A__ best:\n        best = __B__"),
  ["A: `>`, B: `d[i]`", "A: `<`, B: `d[i]`", "A: `>`, B: `i`", "A: `==`, B: `best`"],
  "For a maximum, update whenever an item is bigger than best; best holds the value d[i], not the index i.", 0)
YN("x-d6-sorted-stop", 'D', 2, ['搜尋', '排序'],
  "線性搜尋由左至右在下圖已排序的列表中找 5。到達 6 時仍未找到 5。它可以立即停止並報告「找不到」嗎？",
  "列表按遞增排序，6 之後的數只會更大，5 不可能在後面出現，所以可以提早停止。若列表未排序，便必須檢查到最後。",
  "A linear search goes left to right through the sorted list below looking for 5. On reaching 6 it still has not found 5. Can it stop now and report 'not found'?",
  "The list is in ascending order, so everything after 6 is bigger and 5 cannot appear later; the search can stop early. An unsorted list would have to be checked to the end.", True,
  fig=SVG(360, 80, ARRAY([1, 3, 4, 6, 8, 9, 12], 26, 30, 44, 36, hi={3: GOLD})))
M("x-d6-average-checks", 'D', 3, ['搜尋', '算法效率'],
  "列表有 1000 個不同的項目，目標在每個位置的機會相同。若目標在列表內，具提早退出的線性搜尋**平均**約要檢查多少個項目？",
  ["約 500 個", "1000 個", "約 10 個", "約 250 個"],
  "目標可能在第 1 至第 1000 個位置，平均約在中間，即約 500 次；不提早退出則每次都要檢查全部 1000 個。約 10 次是已排序列表用二分搜尋的情況。",
  "A list holds 1000 different items and the target is equally likely to be at any position. When the target is in the list, about how many items does an early-exit linear search check **on average**?",
  ["About 500", "1000", "About 10", "About 250"],
  "The target could be anywhere from position 1 to 1000, so on average about halfway: about 500 checks. Without early exit it always checks all 1000; about 10 is what binary search needs on a sorted list.", 0)
M("x-d6-while-condition", 'D', 2, ['Python', '搜尋', '布林邏輯'],
  "空格應填哪一個條件，令迴圈在 `found` 變成 True **或**到達列表 L 的末端時停止？" + code("found = False\ni = 0\nwhile ____:\n    if L[i] == target:\n        found = True\n    i = i + 1"),
  ["i < len(L) and not found", "i < len(L) or not found", "i <= len(L) and not found", "i < len(L) and found"],
  "兩個條件都成立才繼續，所以用 and。用 or 的話，找不到時會越過末端；`<=` 會讀取不存在的 L[len(L)]；`and found` 一開始便不成立，迴圈一次也不執行。",
  "Which condition fills the blank so the loop stops when `found` becomes True **or** the end of list L is reached?" + code("found = False\ni = 0\nwhile ____:\n    if L[i] == target:\n        found = True\n    i = i + 1"),
  ["i < len(L) and not found", "i < len(L) or not found", "i <= len(L) and not found", "i < len(L) and found"],
  "Keep going only while both hold, so use and. With or, a missing target runs past the end; `<=` reads the non-existent L[len(L)]; `and found` is false at the start, so the loop never runs.", 0)

# ---------------------------------------------------------------- 6 long questions
M("x-d6-abstraction-drop", 'D', 1, ['計算思維'],
  "一個程式為游泳比賽的選手排名。運用抽象化時，應**略去**以下哪一項資料？",
  ["每位選手的身高", "每位選手的完成時間", "每個時間屬於哪個項目（泳式和距離）", "哪些選手被取消資格"],
  "排名需要時間、項目和資格等資料；身高或許影響表現，但排名只按時間決定，所以屬可略去的細節。",
  "A program ranks swimmers in a race. Using abstraction, which detail should be **left out**?",
  ["Each swimmer's height", "Each swimmer's finishing time", "Which event (stroke and distance) each time is for", "Which swimmers were disqualified"],
  "Ranking needs the times, the event and who is disqualified; height may affect performance, but the ranking depends only on time, so it can be left out.", 0)
M("x-d6-loop-from-1", 'D', 2, ['Python', '算法'],
  "在以下函數中，為甚麼迴圈由索引 1 而不是 0 開始？" + code("def top_index(L):\n    m = 0\n    for i in range(1, len(L)):\n        if L[i] > L[m]:\n            m = i\n    return m"),
  ["L[0] 已是起始的最大值，不用再比較", "Python 列表的索引由 1 開始", "由 0 開始會讀取到列表末端之外", "由 0 開始會傳回錯誤的索引"],
  "m 的初始值已是 0，由 1 開始便省去 L[0] 與自己比較的一次；由 0 開始結果也不會錯，只是多做一次比較。Python 的索引由 0 開始。",
  "In the function below, why does the loop start at index 1 rather than 0?" + code("def top_index(L):\n    m = 0\n    for i in range(1, len(L)):\n        if L[i] > L[m]:\n            m = i\n    return m"),
  ["L[0] is already the starting best, so skip it", "Python list indexes start at 1, not 0", "Starting at 0 would read past the end of the list", "Starting at 0 would make it return the wrong index"],
  "m already starts at 0, so starting the loop at 1 saves comparing L[0] with itself; starting at 0 would still be correct, just one comparison longer. Python indexes start at 0.", 0)
F("x-d6-middle-avg", 'D', 2, ['Python', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("r = [72, 95, 81, 64, 88]\nmiddle = sum(r) - max(r) - min(r)\nprint(round(middle / 3, 2))"),
  "總和 400，減去最高 95 和最低 64 得 241；241 ÷ 3 = 80.333…，取 2 位小數為 80.33。",
  "What does the Python code below output?" + code("r = [72, 95, 81, 64, 88]\nmiddle = sum(r) - max(r) - min(r)\nprint(round(middle / 3, 2))"),
  "The total is 400; taking away the highest 95 and lowest 64 leaves 241, and 241 ÷ 3 = 80.333…, which rounds to 80.33.", ['80.33'])
M("x-d6-div-float", 'D', 2, ['Python', '數據類型'],
  "在 Python 3 中，`print(12 / 4)` 的輸出是甚麼？",
  ["3.0", "3", "3.00"],
  "`/` 一定得出浮點數，即使能整除也是 3.0；要整數商應用 `//`。所以平均分這類變數應是浮點數（實數）。",
  "In Python 3, what does `print(12 / 4)` output?",
  ["3.0", "3", "3.00"],
  "`/` always gives a float, even when it divides exactly, so 3.0; use `//` for a whole-number quotient. That is why an average should be a float (real).", 0)
M("x-d6-cu-role", 'D', 1, ['中央處理器'],
  "執行 `avg = total / 3` 時，中央處理器哪一個部件負責擷取和解碼指令，並指揮其他部件執行？",
  ["控制單元（CU）", "算術邏輯單元（ALU）", "暫存器", "主記憶體（RAM）"],
  "控制單元負責擷取、解碼指令並協調整個執行過程；真正進行除法運算的是算術邏輯單元，暫存器只暫存數據和指令，主記憶體則在 CPU 之外儲存程式和數據。",
  "While `avg = total / 3` runs, which part of the CPU fetches and decodes the instruction and directs the other parts to carry it out?",
  ["Control unit (CU)", "Arithmetic and logic unit (ALU)", "Registers", "Main memory (RAM)"],
  "The control unit fetches and decodes instructions and coordinates their execution; the ALU actually does the division, registers only hold data and instructions briefly, and RAM sits outside the CPU.", 0)
F("x-d6-retry-count", 'D', 2, ['Python', '迴圈', '數據驗證'],
  "用戶依次輸入 `12`、`12345`、`7788`。以下 Python 程式的輸出是甚麼？" + code("code = ''\ntries = 0\nwhile len(code) != 4:\n    code = input('4-digit code: ')\n    tries = tries + 1\nprint(tries)"),
  "`12` 長 2，`12345` 長 5，都不是 4，迴圈繼續；`7788` 長 4，條件不成立，迴圈結束。共輸入 3 次。",
  "The user types `12`, then `12345`, then `7788`. What does the Python code below output?" + code("code = ''\ntries = 0\nwhile len(code) != 4:\n    code = input('4-digit code: ')\n    tries = tries + 1\nprint(tries)"),
  "`12` has length 2 and `12345` length 5, neither is 4, so the loop goes on; `7788` has length 4, so the loop stops. That is 3 tries.", ['3'])
M("x-d6-test-0000", 'D', 2, ['測試'],
  "大門密碼必須剛好是 4 位數字（`0000` 至 `9999`）。測試值 `0000` 屬於哪一類測試數據？",
  ["邊界數據", "無效數據", "錯誤類型的數據", "正常數據"],
  "`0000` 是有效範圍的最小值，屬邊界（極端）數據；像 `4821` 這類才是正常數據，`58a1` 或 `123` 是無效數據。",
  "A door code must be exactly 4 digits (`0000` to `9999`). What kind of test data is the value `0000`?",
  ["Boundary data", "Invalid data", "Wrong-type data", "Normal data"],
  "`0000` is the smallest valid value, so it is boundary (extreme) data; something like `4821` is normal data, while `58a1` or `123` is invalid.", 0)
M("x-d6-test-invalid", 'D', 1, ['測試'],
  "大門密碼必須剛好是 4 位數字。以下哪一個是**無效**的測試數據？",
  ["58a1", "9999", "0000", "4821"],
  "`58a1` 含有字母，不符合「全是數字」的規則；`0000` 和 `9999` 是邊界數據，`4821` 是正常數據。",
  "A door code must be exactly 4 digits. Which is **invalid** test data?",
  ["58a1", "9999", "0000", "4821"],
  "`58a1` contains a letter, breaking the all-digits rule; `0000` and `9999` are boundary data and `4821` is normal data.", 0)
M("x-d6-adapt-alnum", 'D', 2, ['Python', '數據驗證', '計算思維'],
  "密碼檢查 `len(p) == 6 and p.isdigit()` 要改為檢查剛好 8 個字元、只含字母或數字的職員編號。以下哪一個條件正確？",
  ["len(c) == 8 and c.isalnum()", "len(c) == 8 and c.isdigit()", "len(c) >= 8 or c.isalnum()", "len(c) == 6 and c.isalpha()"],
  "沿用相同的模式（長度檢查 + 字元檢查），只把長度改為 8，並改用 isalnum() 接受字母和數字。這正是模式識別的應用。",
  "The PIN check `len(p) == 6 and p.isdigit()` is to be adapted for staff codes of exactly 8 letters or digits. Which condition is right?",
  ["len(c) == 8 and c.isalnum()", "len(c) == 8 and c.isdigit()", "len(c) >= 8 or c.isalnum()", "len(c) == 6 and c.isalpha()"],
  "Keep the same pattern (a length check plus a character check), change the length to 8 and use isalnum() to allow letters and digits. This is pattern recognition at work.", 0)
YN("x-d6-modular-reuse", 'D', 2, ['模組化'],
  "提款機程式的三個畫面都會呼叫函數 `check_length(pin)`。三個畫面仍未完成時，可以先直接以 '123456'、'12345' 等引數呼叫這個函數來測試它嗎？",
  "可以。函數是獨立的模組，只要給它引數便能執行並檢查傳回值，不必等其他部分完成；這是模組化易於測試的好處。規則改變時亦只需修改這一個函數。",
  "Three screens of an ATM program will all call the function `check_length(pin)`. While the screens are still unfinished, can the function be tested by calling it directly with arguments such as '123456' and '12345'?",
  "Yes. A function is a self-contained module: give it arguments and check what it returns, without waiting for the rest of the program. That ease of testing is a benefit of modules, and a rule change needs only this one function edited.", True)


# ================================================================ Chapter 7: program testing and debugging (I) - validation, errors, IDE tools
# ---------------------------------------------------------------- 7 multiple choice
YN("x-d7-valid-not-correct", 'D', 2, ['數據驗證', '數據核實'],
  "表格會檢查生日是否 2005 至 2015 年之間的真實日期。一名學生的生日是 21/03/2010，但他誤輸入了 12/03/2010。數據驗證能找出這個錯誤嗎？",
  "數據驗證只檢查數據是否合理、符合規則；12/03/2010 是合理的日期，所以會被接受。要找出這類錯誤須靠核實，例如與原本文件對照。",
  "A form checks that a birthday is a real date between 2005 and 2015. A student born on 21/03/2010 types 12/03/2010 by mistake. Will validation catch this?",
  "Validation only checks that data is reasonable and follows the rules; 12/03/2010 is a reasonable date, so it is accepted. Catching this needs verification, such as checking against the original document.", False)
M("x-d7-input-str-compare", 'D', 2, ['Python', '數據類型'],
  "`age = input('Age: ')`，用戶輸入 15，之後 `if age > 12:` 令程式出現 TypeError。原因是：",
  ["input() 傳回字串，不能與數字 12 比較", "input() 傳回浮點數，不能與整數 12 比較", "age 必須先宣告為整數才能接收輸入", "提示字 'Age: ' 成為了 age 的一部分"],
  "input() 永遠傳回字串（這裏是 '15'），Python 不容許用 > 比較字串和整數；應寫 `age = int(input('Age: '))`。提示字只會顯示，不會存入變數。",
  "`age = input('Age: ')`, the user types 15, and then `if age > 12:` stops the program with a TypeError. Why?",
  ["input() gives a string, which can't be compared with 12", "input() gives a float, which can't be compared with 12", "age must be declared as an integer before input", "The prompt 'Age: ' becomes part of the value of age"],
  "input() always returns a string (here '15'), and Python will not compare a string with an integer using >; write `age = int(input('Age: '))`. The prompt is only displayed, never stored.", 0)
M("x-d7-presence", 'D', 1, ['數據驗證'],
  "登記表格在「電郵」欄留空時不能提交。這是哪一種檢查？",
  ["存在檢查", "格式檢查", "長度檢查", "類型檢查"],
  "存在檢查確保必填欄位不是空白；格式檢查才會檢查電郵是否有 @ 等正確格式。",
  "A sign-up form will not submit while the 'Email' box is blank. Which check is this?",
  ["Presence check", "Format check", "Length check", "Type check"],
  "A presence check makes sure a required field is not empty; a format check is what would test for an @ and the right pattern.", 0)
M("x-d7-chained-range", 'D', 2, ['Python', '數據驗證'],
  "以下哪一個 Python 條件剛好在 `t` 介乎 35 至 42（包括兩端）時才是 True？",
  ["35 <= t <= 42", "35 < t < 42", "t in range(35, 42)", "t >= 35 or t <= 42"],
  "`35 <= t <= 42` 包括兩端；`<` 排除了 35 和 42；range(35, 42) 不包括 42；用 or 時任何數都至少符合其中一邊，永遠是 True。",
  "Which Python condition is True exactly when `t` is from 35 to 42 inclusive?",
  ["35 <= t <= 42", "35 < t < 42", "t in range(35, 42)", "t >= 35 or t <= 42"],
  "`35 <= t <= 42` includes both ends; `<` leaves out 35 and 42; range(35, 42) stops before 42; with or, every number satisfies one side, so it is always True.", 0)
YN("x-d7-lut-add", 'D', 2, ['查找表', '數據驗證'],
  "程式以查找表 `VALID = {'HK', 'MO', 'SG'}` 和 `code in VALID` 檢查地區代碼。要多接受代碼 'TW'，是否只需把它加入表中，而不用修改檢查的程式碼？",
  "查找表把有效值與檢查邏輯分開；`code in VALID` 會自動包括新加入的項目。若用一連串 if-else，便要多寫一個分支。",
  "A program checks region codes with the lookup table `VALID = {'HK', 'MO', 'SG'}` and `code in VALID`. To accept the new code 'TW' as well, is adding it to the table enough, with no change to the checking code?",
  "A lookup table keeps the valid values apart from the checking logic; `code in VALID` automatically covers new entries. A chain of if-else would need another branch.", True)
M("x-d7-test-set", 'D', 2, ['測試'],
  "訂票系統每次接受 1 至 50 張票。以下哪一組測試數據同時包括正常、邊界和無效數據？",
  ["0, 1, 25, 50, 51", "1, 25, 50", "0, 25, 51", "10, 20, 30, 40, 50"],
  "25 是正常數據，1 和 50 是邊界數據，0 和 51 是剛超出範圍的無效數據；其他選項都缺少其中一類。",
  "A ticket system accepts 1 to 50 tickets per booking. Which test set includes normal, boundary and invalid data?",
  ["0, 1, 25, 50, 51", "1, 25, 50", "0, 25, 51", "10, 20, 30, 40, 50"],
  "25 is normal, 1 and 50 are the boundaries, and 0 and 51 are invalid values just outside; every other option misses one kind.", 0)
M("x-d7-valid-boundary-pair", 'D', 1, ['測試', '邊界值'],
  "樓層數字必須是 2 至 9（包括兩端）。要測試**有效**的邊界值，應選哪一對？",
  ["2 和 9", "1 和 10", "3 和 8", "2 和 10"],
  "有效範圍的兩端 2 和 9 是有效邊界值；1 和 10 是剛在範圍外的無效值，也值得測試，但不是有效的邊界。",
  "A floor number must be from 2 to 9 inclusive. Which pair are the **valid** boundary values to test?",
  ["2 and 9", "1 and 10", "3 and 8", "2 and 10"],
  "The two ends of the valid range, 2 and 9, are the valid boundaries; 1 and 10 are invalid values just outside, worth testing too, but not valid boundaries.", 0)
M("x-d7-dict-vs-lists", 'D', 2, ['查找表', 'Python'],
  "程式原本以列表 `codes` 存產品代碼、以另一個對應的列表 `names` 存名稱。改用字典 `d = {'K3': 'Kettle', ...}` 的主要好處是：",
  ["可直接查 d['K3']，不用先找索引", "同一個代碼可儲存兩個不同的名稱", "一定比兩個列表使用較少記憶體", "代碼會自動排序，方便二分搜尋"],
  "用兩個列表時，要先在 codes 中逐一搜尋 'K3' 的索引，再到 names 取名稱；字典以鍵直接取值。字典的鍵不能重複，也不保證較省記憶體或會排序。",
  "A program kept product codes in a list `codes` and names in a matching list `names`. What is the main gain of switching to a dictionary `d = {'K3': 'Kettle', ...}`?",
  ["Look up d['K3'] directly, with no index search", "One code can store two different names", "It always uses less memory than two lists", "The codes are kept sorted for binary search"],
  "With two lists you first search codes for the index of 'K3', then read names; a dictionary gets the value straight from the key. Keys cannot repeat, and a dictionary is neither guaranteed smaller nor sorted.", 0)
F("x-d7-try-flow", 'D', 2, ['Python', '錯誤處理', '追蹤'],
  "以下 Python 程式會印出哪些字母？（按次序寫出，不要空格）" + code("try:\n    n = int('4a')\n    print('A')\nexcept ValueError:\n    print('B')\nprint('C')"),
  "`int('4a')` 出現 ValueError，try 區塊中餘下的 `print('A')` 被略過，跳到 except 印出 B；之後程式繼續，印出 C。",
  "Which letters does the Python code below print? (Write them in order with no spaces.)" + code("try:\n    n = int('4a')\n    print('A')\nexcept ValueError:\n    print('B')\nprint('C')"),
  "`int('4a')` raises ValueError, so the rest of the try block (`print('A')`) is skipped and except prints B; the program then carries on and prints C.", ['BC'])
M("x-d7-eafp", 'D', 2, ['Python', '錯誤處理'],
  "以下哪一段程式碼採用「請求原諒比請求許可更容易」（EAFP）的風格？",
  ["`try: n = int(s)` … `except ValueError: n = 0`", "`if s.isdigit(): n = int(s)` … `else: n = 0`", "`while not s.isdigit(): s = input()`", "`n = int(s) if s != '' else 0`"],
  "EAFP 是先直接嘗試，出錯時才用 except 處理；其餘三項都是先檢查才行動，屬「三思而後行」（LBYL）的風格。",
  "Which code follows the EAFP style ('Easier to Ask Forgiveness than Permission')?",
  ["`try: n = int(s)` … `except ValueError: n = 0`", "`if s.isdigit(): n = int(s)` … `else: n = 0`", "`while not s.isdigit(): s = input()`", "`n = int(s) if s != '' else 0`"],
  "EAFP just tries the operation and handles any failure in except; the other three check first and act afterwards, the 'Look Before You Leap' (LBYL) style.", 0)
M("x-d7-syntax-line", 'D', 1, ['錯誤類型', 'Python'],
  "以下哪一行有**語法**錯誤？",
  ["`while n > 0`", "`n = n / 0`", "`n += 1`", "`print(n, end='')`"],
  "while 語句後面缺少冒號，違反 Python 的書寫規則。`n / 0` 語法正確，執行時才出錯（執行時錯誤）；`+=` 和 `end=''` 都是合法寫法。",
  "Which line contains a **syntax** error?",
  ["`while n > 0`", "`n = n / 0`", "`n += 1`", "`print(n, end='')`"],
  "The while statement is missing its colon, breaking Python's grammar. `n / 0` is valid syntax that fails only when run (a run-time error); `+=` and `end=''` are both legal.", 0)
M("x-d7-runtime-file", 'D', 1, ['錯誤類型'],
  "以下哪一種情況屬於**執行時錯誤**？",
  ["開啟不存在的檔案，程式停止", "字串缺少了結尾的引號", "應寫 `<=` 卻寫成 `<`，令總數出錯", "變數命名為 `2nd_mark`，以數字開頭"],
  "程式能開始執行，到開啟檔案那一刻才出錯（FileNotFoundError），屬執行時錯誤。缺引號和以數字開頭的變數名稱是語法錯誤；`<` 與 `<=` 之誤是邏輯錯誤。",
  "Which situation is a **run-time** error?",
  ["Opening a missing file stops the program", "A string is missing its closing quote mark", "`<` is used where `<=` was needed, so a total is wrong", "A variable is named `2nd_mark`, starting with a digit"],
  "The program starts and only fails when it tries to open the file (FileNotFoundError): a run-time error. A missing quote and a name starting with a digit are syntax errors; `<` for `<=` is a logic error.", 0)
F("x-d7-off-by-one", 'D', 2, ['Python', '迴圈', '除錯'],
  "以下程式本來要印出 10, 9, …, 1。它實際印出的最後一個數是甚麼？" + code("i = 10\nwhile i > 1:\n    print(i)\n    i = i - 1"),
  "i = 1 時條件 `i > 1` 不成立，迴圈結束，所以 1 沒有印出，最後一個是 2。應改為 `i >= 1`。這是邏輯錯誤中常見的「差一」錯誤。",
  "The code below is meant to print 10, 9, …, 1. What is the last number it actually prints?" + code("i = 10\nwhile i > 1:\n    print(i)\n    i = i - 1"),
  "When i = 1 the test `i > 1` fails and the loop ends, so 1 is never printed and the last is 2. It should be `i >= 1`: a classic off-by-one logic error.", ['2'])
M("x-d7-threshold-test", 'D', 2, ['測試', '邊界值'],
  "訂單滿 $300（包括 $300）可免運費。以下哪一組測試數據最能檢查這個門檻？",
  ["299, 300, 301", "100, 200, 400", "300, 600, 900", "0, 300, 1000"],
  "邊界錯誤多數出現在門檻附近（例如把 `>=` 寫成 `>`），所以應測試門檻本身和緊貼它兩邊的值。",
  "Orders of $300 or more get free delivery. Which test set checks this threshold best?",
  ["299, 300, 301", "100, 200, 400", "300, 600, 900", "0, 300, 1000"],
  "Boundary bugs (such as `>` written for `>=`) show up right at the threshold, so test the threshold itself and the values just either side.", 0)
M("x-d7-watch", 'D', 1, ['除錯', 'IDE'],
  "程式在中斷點暫停了。逐步執行時，要隨時看到變數 `total` 的當前值，應使用 IDE 的哪一項功能？",
  ["監看視窗（watch）", "語法突顯", "自動完成程式碼", "編譯器的錯誤清單"],
  "監看視窗（變數檢查器）會顯示指定變數在每一步的值；語法突顯和自動完成只幫助編寫程式碼，錯誤清單列出的是語法錯誤。",
  "A program is paused at a breakpoint. Which IDE feature shows the current value of `total` as you step through the code?",
  ["The watch window", "Syntax highlighting", "Code completion", "The compiler's error list"],
  "A watch window (variable inspector) shows the chosen variables' values at each step; highlighting and completion only help you write code, and the error list shows syntax errors.", 0)

M("x-d7-validation-goal", 'D', 1, ['數據驗證'],
  "網上報名表格會先檢查輸入的數據，才把它們存入數據庫。這種數據驗證的主要目的是：",
  ["拒絕不合理或不符合規則的數據，令儲存的數據更可靠", "保證每項輸入都與原本的紙本文件逐字完全相同", "自動修正程式碼中的語法錯誤", "減少數據庫所佔的儲存空間"],
  "驗證按預設規則（範圍、格式、存在等）拒絕不合理的數據；它不能保證數據與來源相同（那要靠核實），也與語法錯誤或儲存空間無關。",
  "An online application form checks what is typed before saving it to the database. The main purpose of this data validation is to:",
  ["reject unreasonable or rule-breaking data so stored data is more reliable", "guarantee every entry matches the original paper document, letter for letter", "fix syntax errors in the program code automatically", "cut down the storage space the database takes up"],
  "Validation applies set rules (range, format, presence and so on) to reject unreasonable data; it cannot guarantee the data matches its source (that needs verification) and has nothing to do with syntax errors or storage space.", 0)
M("x-d7-breakpoint", 'D', 1, ['除錯', 'IDE'],
  "程式員在 IDE 中於某一行設定**中斷點**（breakpoint），主要是為了：",
  ["令程式執行到該行時暫停，以便檢查變數的值", "令程式執行到該行時永久終止，並從檔案中刪除有問題的那一行", "令 IDE 自動找出並修正該行的邏輯錯誤", "令程式略過該行，以便更快完成執行"],
  "中斷點令程式在該行暫停，程式員可查看變數、再逐步執行，找出邏輯錯誤；它不會刪除或略過程式碼，也不會自動修正錯誤。",
  "A programmer sets a **breakpoint** on a line in the IDE. The main purpose is to:",
  ["pause the program at that line so variable values can be inspected", "end the program for good at that line and delete the faulty line from the file", "make the IDE find and fix the logic error on that line", "make the program skip that line so it finishes sooner"],
  "A breakpoint pauses the run at that line so the programmer can inspect variables and step on from there to hunt down logic errors; it does not delete or skip code, nor fix anything by itself.", 0)

# ---------------------------------------------------------------- 7 short questions
M("x-d7-verification", 'D', 1, ['數據核實'],
  "護士把剛輸入的血壓數值與監測器的螢幕再對照一次，確認相同才儲存。這是：",
  ["數據核實", "數據驗證", "範圍檢查", "存在檢查"],
  "核實是確認輸入的數據與原本來源相同；驗證（例如範圍檢查）只檢查數據是否合理，看不出抄錯了一個合理的數值。",
  "A nurse checks a blood-pressure value she has just typed against the monitor's screen before saving it. This is:",
  ["verification", "validation", "a range check", "a presence check"],
  "Verification confirms the entered data matches the original source; validation (such as a range check) only checks the data is reasonable and cannot spot a mistyped but reasonable value.", 0)
M("x-d7-reprompt-cond", 'D', 2, ['Python', '數據驗證', '布林邏輯'],
  "水溫設定必須是 30 至 60（包括兩端）。空格應填哪一個條件，才會在輸入無效時不斷要求重新輸入？" + code("t = int(input())\nwhile ____:\n    t = int(input('Again: '))"),
  ["t < 30 or t > 60", "t < 30 and t > 60", "t >= 30 and t <= 60", "t <= 30 or t >= 60"],
  "無效即太低**或**太高，所以用 or。`and` 的條件永遠不成立；第三項在數值**有效**時才重複；第四項把有效的 30 和 60 也當作無效。",
  "A water temperature setting must be 30 to 60 inclusive. Which condition fills the blank so the program keeps asking again while the value is invalid?" + code("t = int(input())\nwhile ____:\n    t = int(input('Again: '))"),
  ["t < 30 or t > 60", "t < 30 and t > 60", "t >= 30 and t <= 60", "t <= 30 or t >= 60"],
  "Invalid means too low **or** too high, so use or. The and version can never be true; the third repeats while the value is **valid**; the fourth wrongly rejects the valid 30 and 60.", 0)
F("x-d7-len-boundary", 'D', 1, ['測試', '邊界值'],
  "用戶名稱必須有 5 至 10 個字元。剛超出上邊界的無效測試數據應有多少個字元？",
  "上邊界是 10 個字元（有效），剛超出的是 11 個字元（無效）；同樣地，下邊界附近應測試 5 和 4。",
  "Usernames must be 5 to 10 characters long. How many characters should the invalid test value just above the upper boundary have?",
  "The upper boundary is 10 characters (valid), so the value just outside has 11 (invalid); near the lower boundary test 5 and 4.", ['11'])
YN("x-d7-len-space", 'D', 2, ['Python', '字串', '數據驗證'],
  "以下 Python 程式會印出 True 還是 False？" + code("def ok(s):\n    return len(s) == 6\n\nprint(ok('HK 852'))"),
  "空格也是一個字元：H、K、空格、8、5、2 共 6 個，所以 len 是 6，印出 True。長度檢查不會理會字元是甚麼。",
  "Does the Python code below print True or False?" + code("def ok(s):\n    return len(s) == 6\n\nprint(ok('HK 852'))"),
  "A space is a character too: H, K, space, 8, 5, 2 makes 6, so it prints True. A length check does not care what the characters are.", True, tf=True)
YN("x-d7-dict-dup-key", 'D', 2, ['Python', '查找表'],
  "執行 `d = {'A1': 10, 'B2': 15, 'A1': 12}` 後，字典 d 會保留兩個鍵同樣是 'A1' 的項目嗎？",
  "字典的鍵必須唯一；後面的 'A1': 12 會取代前面的值，所以 d 只有兩個項目，d['A1'] 是 12。這正是查找表能直接以鍵取值的原因。",
  "After `d = {'A1': 10, 'B2': 15, 'A1': 12}`, does the dictionary d keep two separate entries with the key 'A1'?",
  "Dictionary keys are unique; the later 'A1': 12 replaces the earlier value, so d has two entries and d['A1'] is 12. Unique keys are what let a lookup table go straight to a value.", False)
F("x-d7-fare-lookup", 'D', 2, ['Python', '查找表', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("FARE = {'A': 4.5, 'B': 6.0, 'C': 8.2}\n\ndef fare(zone):\n    if zone in FARE:\n        return FARE[zone]\n    return -1\n\nprint(fare('b'))"),
  "字典的鍵區分大小寫，'b' 不等於 'B'，`zone in FARE` 是 False，所以傳回 -1。",
  "What does the Python code below output?" + code("FARE = {'A': 4.5, 'B': 6.0, 'C': 8.2}\n\ndef fare(zone):\n    if zone in FARE:\n        return FARE[zone]\n    return -1\n\nprint(fare('b'))"),
  "Dictionary keys are case-sensitive: 'b' is not 'B', so `zone in FARE` is False and the function returns -1.", ['-1'])
M("x-d7-presence-code", 'D', 2, ['Python', '數據驗證'],
  "`qty = input('Quantity: ')`。以下哪一個條件能偵測欄位被留空（即存在檢查）？",
  ["qty == ''", "qty.isdigit()", "len(qty) > 3", "int(qty) > 0"],
  "留空時 input() 傳回空字串 ''。isdigit() 是類型檢查，len(qty) > 3 是長度檢查；int(qty) 遇上空字串會直接出現 ValueError。",
  "`qty = input('Quantity: ')`. Which condition detects that the field was left empty (a presence check)?",
  ["qty == ''", "qty.isdigit()", "len(qty) > 3", "int(qty) > 0"],
  "An empty entry makes input() return the empty string ''. isdigit() is a type check and len(qty) > 3 a length check; int(qty) on an empty string raises ValueError.", 0)
M("x-d7-except-name", 'D', 1, ['Python', '錯誤處理'],
  "要捕捉 `int('two')` 失敗所產生的錯誤，`except ____:` 的空格應填：",
  ["ValueError", "TypeError", "ZeroDivisionError", "SyntaxError"],
  "傳給 int() 的是字串（類型正確），但內容不是數字，所以是 ValueError。TypeError 用於類型本身不合適，例如 `'3' + 4`；語法錯誤不能用 except 捕捉。",
  "To catch the error when `int('two')` fails, what goes in the blank of `except ____:`?",
  ["ValueError", "TypeError", "ZeroDivisionError", "SyntaxError"],
  "int() is given a string (the right type) whose content is not a number, so it is a ValueError. TypeError is for an unsuitable type, such as `'3' + 4`; syntax errors cannot be caught by except.", 0)
F("x-d7-strict-ineq", 'D', 2, ['測試', '邏輯錯誤'],
  "`if 10 < n < 20:` 本來要接受 10 至 20（包括兩端）的整數。它錯誤地拒絕了多少個有效的整數？",
  "嚴格不等號 `<` 排除了兩端的 10 和 20，共 2 個；應改為 `10 <= n <= 20`。程式能執行，只是結果不對，屬邏輯錯誤。",
  "`if 10 < n < 20:` is meant to accept whole numbers from 10 to 20 inclusive. How many valid whole numbers does it wrongly reject?",
  "The strict `<` leaves out both ends, 10 and 20: 2 numbers. It should be `10 <= n <= 20`. The code runs but gives wrong results, a logic error.", ['2'])
M("x-d7-fix-test", 'D', 1, ['測試', '邊界值'],
  "條件已修正為 `1 <= g <= 50`。要測試剛超出上邊界的無效輸入，應使用哪一個值？",
  ["51", "50", "49", "100"],
  "51 剛在上邊界 50 之外，最能顯示程式是否錯誤地接受它；50 和 49 是有效值，100 雖無效但離邊界太遠。",
  "The condition has been fixed to `1 <= g <= 50`. Which value tests invalid input just above the upper boundary?",
  ["51", "50", "49", "100"],
  "51 is just past the upper boundary 50, so it best shows whether the program wrongly accepts it; 50 and 49 are valid, and 100, though invalid, is far from the edge.", 0)

# ---------------------------------------------------------------- 7 long questions
F("x-d7-check-digit", 'D', 3, ['數據驗證', '檢查數位'],
  "一個 4 位數編號加上檢查數位的方法：把各數字依次乘以 4、3、2、1，再相加，取除以 10 的餘數。編號 `5172` 的檢查數位是甚麼？",
  "5 × 4 + 1 × 3 + 7 × 2 + 2 × 1 = 20 + 3 + 14 + 2 = 39，39 除以 10 餘 9。",
  "A 4-digit number gets a check digit like this: multiply the digits by 4, 3, 2, 1 in order, add the results and take the remainder after dividing by 10. What is the check digit for `5172`?",
  "5 × 4 + 1 × 3 + 7 × 2 + 2 × 1 = 20 + 3 + 14 + 2 = 39, and 39 divided by 10 leaves 9.", ['9'])
YN("x-d7-check-transpose", 'D', 3, ['數據驗證', '檢查數位'],
  "沿用上述方法（各數字乘以 4、3、2、1，相加後取除以 10 的餘數）。`5172` 的檢查數位是 9。職員把頭兩個數字調轉，輸入了 `1572`，檢查數位仍寫 9。檢查數位能發現這個錯誤嗎？",
  "1 × 4 + 5 × 3 + 7 × 2 + 2 × 1 = 35，餘數 5，與輸入的 9 不符，所以能發現。不同位置用不同的權重，正是為了偵測數字調換的錯誤。",
  "Using the same rule (multiply the digits by 4, 3, 2, 1, add, take the remainder after dividing by 10), `5172` has check digit 9. A clerk swaps the first two digits and types `1572`, still with check digit 9. Will the check digit reveal the mistake?",
  "1 × 4 + 5 × 3 + 7 × 2 + 2 × 1 = 35, remainder 5, which does not match the 9 typed, so yes. Giving each position a different weight is exactly what lets it catch swapped digits.", True)
M("x-d7-nameerror", 'D', 2, ['錯誤類型', 'Python'],
  "一個 Python 程式執行了幾行後，在 `n = lenght(name)` 停止並顯示 NameError。這屬於哪一類錯誤？",
  ["執行時錯誤", "語法錯誤", "邏輯錯誤"],
  "`lenght(name)` 的寫法合乎語法，Python 要到執行這一行時才發現沒有叫 lenght 的函數，所以是執行時錯誤（程式已執行了前面幾行）。",
  "A Python program runs a few lines, then stops at `n = lenght(name)` with a NameError. What type of error is this?",
  ["Run-time error", "Syntax error", "Logic error"],
  "`lenght(name)` is grammatically valid; Python only discovers there is no function called lenght when it runs that line, so it is a run-time error (the earlier lines already ran).", 0)
YN("x-d7-int-float-input", 'D', 2, ['錯誤類型'],
  "程式執行 `n = int(input())`，用戶輸入 `3.5`，程式隨即停止。這是邏輯錯誤嗎？",
  "不是。int() 不能把 '3.5' 轉為整數，在執行期間產生 ValueError 令程式停止，屬執行時錯誤。邏輯錯誤是程式能完成執行但結果不正確。",
  "A program runs `n = int(input())`, the user types `3.5`, and the program stops. Is this a logic error?",
  "No. int() cannot turn '3.5' into an integer, so a ValueError stops the program while it runs: a run-time error. A logic error lets the program finish but gives a wrong result.", False)
M("x-d7-wrong-formula", 'D', 1, ['錯誤類型'],
  "八折優惠被寫成 `final = price * 0.2`。程式沒有任何錯誤訊息，但顧客只需付原價的五分之一。這屬於哪一類錯誤？",
  ["邏輯錯誤", "執行時錯誤", "語法錯誤"],
  "程式能順利執行，只是公式錯了（應是 `price * 0.8`），結果不正確，所以是邏輯錯誤。",
  "A 20% discount is coded as `final = price * 0.2`. The program shows no error message, but customers pay only a fifth of the price. What type of error is this?",
  ["Logic error", "Run-time error", "Syntax error"],
  "The program runs fine but the formula is wrong (it should be `price * 0.8`), giving a wrong result: a logic error.", 0)
F("x-d7-count-invalid", 'D', 2, ['測試', '數據驗證'],
  "一次旅行可接受 1 至 45 名學生。以下測試數據中，有多少個是**無效**的？\n\n−3, 0, 1, 23, 45, 46",
  "−3、0 和 46 都在 1 至 45 之外，共 3 個無效；1 和 45 是有效的邊界值，23 是正常數據。",
  "A trip can take 1 to 45 students. How many of these test values are **invalid**?\n\n−3, 0, 1, 23, 45, 46",
  "−3, 0 and 46 are outside 1 to 45: 3 invalid values. 1 and 45 are valid boundaries and 23 is normal data.", ['3'])
F("x-d7-code-check", 'D', 3, ['Python', '數據驗證', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("def check(c):\n    if len(c) != 9:\n        return 'Bad length'\n    part = c[0:3]\n    if part in ['ICT', 'BAF']:\n        return 'OK'\n    return 'Bad subject'\n\nprint(check('ict-26-A1'))"),
  "'ict-26-A1' 長 9 個字元，通過長度檢查；c[0:3] 是 'ict'，但列表中的是大寫 'ICT'，比較區分大小寫，所以傳回 Bad subject。",
  "What does the Python code below output?" + code("def check(c):\n    if len(c) != 9:\n        return 'Bad length'\n    part = c[0:3]\n    if part in ['ICT', 'BAF']:\n        return 'OK'\n    return 'Bad subject'\n\nprint(check('ict-26-A1'))"),
  "'ict-26-A1' has 9 characters, so it passes the length check; c[0:3] is 'ict', but the list holds upper-case 'ICT' and the comparison is case-sensitive, so it returns Bad subject.", ['Bad subject'])
M("x-d7-code-slice", 'D', 2, ['Python', '字串'],
  "課程代碼的格式如 `ICT-26-A1`（科目、年份、班別）。以下哪一個切片可取出 2 位數的年份？",
  ["c[4:6]", "c[3:5]", "c[4:5]", "c[5:7]"],
  "I、C、T 在索引 0 至 2，'-' 在 3，年份的兩個數字在索引 4 和 5；切片取到結束索引之前，所以是 [4:6]。",
  "Course codes look like `ICT-26-A1` (subject, year, class). Which slice gives the 2-digit year?",
  ["c[4:6]", "c[3:5]", "c[4:5]", "c[5:7]"],
  "I, C, T are at indexes 0 to 2 and '-' is at 3, so the year digits are at 4 and 5; a slice stops before its end index, giving [4:6].", 0)
M("x-d7-why-boundary", 'D', 2, ['測試', '邊界值'],
  "分數範圍是 0 至 100。為甚麼要特別測試 0 和 100 這類邊界值？",
  ["錯誤常出現在邊緣，例如把 `<=` 寫成 `<`", "它們是用戶最常輸入的數值", "它們能測試輸入文字時程式會怎樣", "測試過它們便能證明程式沒有錯誤"],
  "比較運算子用錯（`<` 與 `<=`、`>` 與 `>=`）只會在邊界上露出來。輸入文字屬錯誤類型的測試；任何測試都不能證明程式完全沒有錯誤。",
  "Marks range from 0 to 100. Why are boundary values such as 0 and 100 tested specially?",
  ["Bugs often sit at the edges, e.g. `<` written for `<=`", "They are the values users type most often", "They show what happens when text is typed", "Testing them proves the program has no errors"],
  "A wrong comparison (`<` for `<=`, `>` for `>=`) only shows up at the boundary. Typing text is a wrong-type test, and no amount of testing proves a program bug-free.", 0)
YN("x-d7-ide-logic", 'D', 2, ['除錯', 'IDE', '邏輯錯誤'],
  "平均分本應是 `total / 3`，卻寫成 `avg = total / 4`。IDE 的錯誤檢查能自動發現這個問題嗎？",
  "不能。這行語法完全正確，執行時也不會出錯；IDE 不知道程式員的原意，這類邏輯錯誤要靠測試（比較預期與實際結果）才能找到。",
  "An average should be `total / 3` but was written `avg = total / 4`. Can the IDE's error checking find this automatically?",
  "No. The line is perfectly valid and does not crash; the IDE cannot know what the programmer meant, so a logic error like this is found only by testing (comparing expected and actual results).", False)
TRACE_CODE = "max_m = M[0]\nmin_m = M[0]\ntotal = 0\nfor i in range(5):\n    if M[i] > max_m:\n        max_m = M[i]\n    if M[i] < min_m:\n        min_m = M[i]\n    total += M[i]"
M("x-d7-trace-partial", 'D', 3, ['追蹤', 'Python'],
  "`M = [55, 83, 47, 91, 70]`。下圖是以下程式的追蹤表。處理完 i = 2 那一次後，max_m 和 min_m 分別是多少？" + code(TRACE_CODE),
  ["83 和 47", "91 和 47", "83 和 55", "55 和 47"],
  "i = 0：55；i = 1：83 > 55，max_m = 83；i = 2：47 < 55，min_m = 47。91 要到 i = 3 才出現。",
  "`M = [55, 83, 47, 91, 70]`. The figure is a trace table for the code below. After the pass with i = 2, what are max_m and min_m?" + code(TRACE_CODE),
  ["83 and 47", "91 and 47", "83 and 55", "55 and 47"],
  "i = 0: 55; i = 1: 83 > 55 so max_m = 83; i = 2: 47 < 55 so min_m = 47. 91 does not appear until i = 3.", 0,
  fig=SVG(380, 145, TABLE(30, 8, [60, 80, 100, 100], 32, [['i', 'M[i]', 'max_m', 'min_m'], ['0', '55', '55', '55'], ['1', '83', '83', '55'], ['2', '47', '?', '?']], hi={(3, 2): GOLD, (3, 3): GOLD})))
F("x-d7-trimmed-total", 'D', 2, ['追蹤'],
  "`M = [55, 83, 47, 91, 70]`。以下程式執行完畢後，`total - max_m - min_m` 的值是多少？" + code(TRACE_CODE),
  "total = 55 + 83 + 47 + 91 + 70 = 346；max_m = 91，min_m = 47；346 − 91 − 47 = 208（即 55 + 83 + 70）。",
  "`M = [55, 83, 47, 91, 70]`. After the code below finishes, what is `total - max_m - min_m`?" + code(TRACE_CODE),
  "total = 55 + 83 + 47 + 91 + 70 = 346; max_m = 91 and min_m = 47; 346 − 91 − 47 = 208 (that is 55 + 83 + 70).", ['208'])
M("x-d7-general-divisor", 'D', 2, ['Python', '算法'],
  "函數從 n 個分數中去掉一個最高分和一個最低分再求平均。`final = (total - hi - lo) / ____` 的空格應填：",
  ["(n - 2)", "n", "(n - 1)", "3"],
  "去掉兩個分數後只剩 n − 2 個；寫死 3 只適用於 n = 5，用 n 或 n − 1 會把平均算小。",
  "A function drops one highest and one lowest mark from n marks and averages the rest. What fills the blank in `final = (total - hi - lo) / ____`?",
  ["(n - 2)", "n", "(n - 1)", "3"],
  "Removing two marks leaves n − 2; a fixed 3 only works when n = 5, and n or n − 1 would make the average too small.", 0)


# ================================================================ Chapter 8: program testing and debugging (II) - speed, performance, resource usage
# ---------------------------------------------------------------- 8 multiple choice
M("x-d8-measure", 'D', 1, ['算法效率'],
  "兩個程式的結果完全相同。要比較它們的效率，開發者主要應比較：",
  ["數據量增加時，執行時間和記憶體用量如何增長", "每個程式有多少行程式碼", "兩者各執行一次小型測試檔案時哪個先完成", "每個程式宣告了多少個變數"],
  "效率以時間複雜度和空間複雜度衡量，即資源用量隨輸入大小增長的情況；只測一個小輸入看不出大數據時的表現，程式碼行數也不代表速度。",
  "Two programs give exactly the same results. To compare their efficiency, a developer should mainly compare:",
  ["how running time and memory grow with the data size", "how many lines of code each program has", "which one finishes first when both run once on a small test file", "how many variables each program declares"],
  "Efficiency is measured by time and space complexity: how resource use grows with the input size. One small input says little about large data, and line count does not show speed.", 0)
M("x-d8-in-fast", 'D', 2, ['算法效率', 'Python'],
  "`target in nums` 和自己寫的 for 迴圈都是逐一檢查未排序列表中的項目。為甚麼 `in` 通常較快？",
  ["它的迴圈在直譯器內以優化的 C 程式碼執行", "它用二分搜尋，每次把列表減半", "它會先把列表排序，然後才搜尋", "它找到後便停止，for 迴圈卻不能這樣做"],
  "兩者都是線性搜尋，比較次數相若；`in` 較快是因為迴圈在 C 中執行，省去 Python 逐句執行的開銷。未排序的列表不能用二分搜尋，而 for 迴圈也可以用 break 提早退出。",
  "Both `target in nums` and a hand-written for loop check the items of an unsorted list one by one. Why is `in` usually faster?",
  ["Its loop runs as optimised C code inside the interpreter", "It uses binary search, halving the list each time", "It sorts the list first and then searches it", "It stops at the first match, which a for loop cannot do"],
  "Both are linear searches with similar numbers of comparisons; `in` wins because its loop runs in C, avoiding Python's per-statement overhead. An unsorted list cannot be binary searched, and a for loop can exit early with break.", 0)
F("x-d8-stop-after-two", 'D', 2, ['Python', '迴圈', '算法效率'],
  "列表 A 如下圖所示。以下 Python 程式的輸出是甚麼？" + code("count = 0\ni = 0\nwhile i < len(A) and count < 2:\n    if A[i] == 1:\n        count += 1\n    i += 1\nprint(i)"),
  "索引 0 是 1（count = 1），索引 1 是 0，索引 2 是 1（count = 2）；之後 i 變成 3，`count < 2` 不成立，迴圈停止。只檢查了 3 項，用固定次數的 for 迴圈則要檢查全部 7 項。",
  "List A is shown below. What does the Python code output?" + code("count = 0\ni = 0\nwhile i < len(A) and count < 2:\n    if A[i] == 1:\n        count += 1\n    i += 1\nprint(i)"),
  "Index 0 is 1 (count = 1), index 1 is 0, index 2 is 1 (count = 2); then i becomes 3 and `count < 2` fails, so the loop stops after checking 3 items. A fixed for loop would check all 7.", ['3'],
  fig=SVG(380, 80, ARRAY([1, 0, 1, 1, 0, 1, 1], 40, 30, 44, 36, idx_label='i') + TX(20, 54, 'A', 15, 'middle', GOLD, True, True)))
M("x-d8-palindrome", 'D', 2, ['陣列', '算法'],
  "把陣列「就地反轉」：由兩端向中間逐對交換項目。以下哪一個陣列反轉後保持不變？",
  ["[5, 8, 8, 5]", "[5, 8, 5, 8]", "[5, 5, 8, 8]", "[8, 8, 5, 5]"],
  "只有左右對稱（回文）的陣列反轉後才不變：[5, 8, 8, 5] 反轉仍是 [5, 8, 8, 5]；[5, 8, 5, 8] 反轉後變成 [8, 5, 8, 5]。",
  "An array is reversed in place by swapping items in pairs from both ends towards the middle. Which array is unchanged afterwards?",
  ["[5, 8, 8, 5]", "[5, 8, 5, 8]", "[5, 5, 8, 8]", "[8, 8, 5, 5]"],
  "Only a symmetric (palindromic) array stays the same: [5, 8, 8, 5] reversed is still [5, 8, 8, 5], whereas [5, 8, 5, 8] becomes [8, 5, 8, 5].", 0)
F("x-d8-first-match", 'D', 2, ['Python', '搜尋', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("A = [4, 9, 4, 9, 4]\npos = -1\nfor i in range(len(A)):\n    if A[i] == 9:\n        pos = i\n        break\nprint(pos)"),
  "第一次找到 9 是索引 1，break 立即離開迴圈，所以 pos 是第一次出現的位置 1。沒有 break 的話，pos 會變成最後一次出現的 3。",
  "What does the Python code below output?" + code("A = [4, 9, 4, 9, 4]\npos = -1\nfor i in range(len(A)):\n    if A[i] == 9:\n        pos = i\n        break\nprint(pos)"),
  "The first 9 is at index 1 and break leaves the loop at once, so pos is the first position, 1. Without break, pos would end as the last position, 3.", ['1'])
M("x-d8-store-vs-print", 'D', 2, ['資源使用', '算法效率'],
  "程式產生 1 000 000 個結果。它不再每得到一個便立即印出，而是先全部存入列表，最後才一次輸出。主要的取捨是：",
  ["用多了記憶體，但整體輸出可能較快", "用少了記憶體，但程式會較慢", "記憶體和時間一定同時減少", "記憶體用量不變，但程式會較慢"],
  "列表要容納全部 1 000 000 個結果，空間複雜度增加；但減少了大量逐次輸出的開銷，整體往往較快。這是以空間換取時間。",
  "A program produces 1 000 000 results. Instead of printing each one as soon as it is ready, it stores them all in a list and outputs them at the end. The main trade-off is:",
  ["More memory is used, but output can be faster overall", "Less memory is used, but the program runs slower", "Memory use and time both always go down", "Memory use is unchanged, but the program runs slower"],
  "The list must hold all 1 000 000 results, so space use rises, but it avoids the overhead of a million separate outputs, often making it faster overall: trading space for time.", 0)
YN("x-d8-alu-compare", 'D', 2, ['中央處理器'],
  "計算 `A[i] > A[i + 1]` 時，比較本身是由控制單元（CU）進行的嗎？",
  "不是。控制單元負責擷取、解碼指令和協調；算術運算和比較等邏輯運算由算術邏輯單元（ALU）進行。",
  "When `A[i] > A[i + 1]` is evaluated, is the comparison itself carried out by the control unit (CU)?",
  "No. The control unit fetches, decodes and coordinates; arithmetic and logical operations such as comparisons are done by the arithmetic and logic unit (ALU).", False)
F("x-d8-swap-tuple", 'D', 1, ['Python', '變數'],
  "以下 Python 程式的輸出是甚麼？" + code("x = 4\ny = 9\nx, y = y, x\nprint(x - y)"),
  "`x, y = y, x` 同時交換兩個值：x = 9，y = 4，所以 9 − 4 = 5。",
  "What does the Python code below output?" + code("x = 4\ny = 9\nx, y = y, x\nprint(x - y)"),
  "`x, y = y, x` swaps both values at once: x = 9 and y = 4, so 9 − 4 = 5.", ['5'])
M("x-d8-sorted-benefit", 'D', 1, ['排序', '搜尋'],
  "把通訊錄按姓名排序後儲存，主要能幫助程式：",
  ["更快找到某個姓名，例如用二分搜尋", "在相同記憶體中儲存更多聯絡人", "在用戶輸入時便自動找出並拒絕拼錯的姓名", "自動避免出現重複的姓名"],
  "已排序的數據可用二分搜尋或提早停止的搜尋，大大減少比較次數；排序不會節省空間、檢查拼寫或刪除重複項。",
  "Keeping a contact list sorted by name mainly helps a program to:",
  ["find a name faster, for example by binary search", "store more contacts in the same memory", "reject misspelt names automatically as soon as they are typed in", "avoid duplicate names automatically"],
  "Sorted data allows binary search or a search that stops early, cutting comparisons a lot; sorting does not save space, check spelling or remove duplicates.", 0)
YN("x-d8-print-overhead", 'D', 2, ['算法效率'],
  "對 100 000 個數字逐一呼叫 print()，通常比先把它們合併成一個字串、再只呼叫一次 print() 慢嗎？",
  "是。每次呼叫 print() 都有輸出到螢幕或主控台的額外開銷，呼叫 100 000 次便累積很大的時間；一次輸出只付出一次開銷（但要多用記憶體存放字串）。",
  "Is calling print() once for each of 100 000 numbers usually slower than joining them into one string and calling print() once?",
  "Yes. Every print() call has the overhead of writing to the screen or console, and 100 000 calls add up; a single output pays that cost once (at the price of memory for the string).", True)
F("x-d8-count-evals", 'D', 2, ['迴圈', '算法效率'],
  "以下 Python 程式中，條件 `B[i] > 0` 一共被計算了多少次？" + code("B = [3, -1, 0, 4, 0, 2, -5, 1]\ncount = 0\nfor i in range(8):\n    if B[i] > 0:\n        count += 1"),
  "迴圈執行 8 次，每次都要計算一次條件，不論結果是真或假，所以是 8 次；count 的值（4）只是條件成立的次數。",
  "In the Python code below, how many times is the condition `B[i] > 0` evaluated?" + code("B = [3, -1, 0, 4, 0, 2, -5, 1]\ncount = 0\nfor i in range(8):\n    if B[i] > 0:\n        count += 1"),
  "The loop runs 8 times and the condition is evaluated on every pass, true or false, so 8 times; count (4) is only how often it was true.", ['8'])
YN("x-d8-more-ram", 'D', 2, ['算法效率', '資源使用'],
  "程式要對 5000 萬項紀錄進行線性搜尋，速度很慢，但記憶體從未接近用盡。把 RAM 加倍會令它明顯加快嗎？",
  "不會。瓶頸是要逐一比較大量項目的 CPU 工作（時間複雜度），而不是記憶體容量；應改用更好的算法，例如先排序再用二分搜尋，或使用索引。",
  "A program does a linear search through 50 million records. It is slow, but memory is never close to full. Will doubling the RAM make it much faster?",
  "No. The bottleneck is the CPU work of comparing a huge number of items (time complexity), not memory capacity; a better algorithm is needed, such as sorting and binary search, or an index.", False)
M("x-d8-dedup-set", 'D', 3, ['算法效率', 'Python'],
  "以下程式從 `data` 中刪除重複項。`data` 很大時程式非常慢。哪一項修改最能加快速度？" + code("result = []\nfor x in data:\n    if x not in result:\n        result.append(x)"),
  ["另設集合 seen，改為檢查 `x not in seen`", "把 for 迴圈改為以索引計數的 while 迴圈", "每次 append 後把 result 排序", "改用 `result.insert(0, x)` 代替 append"],
  "`x not in result` 每次都要線性掃描愈來愈長的 result，整體約 n² 次比較；集合以雜湊直接查找，每次檢查近乎一步。換迴圈類型不會減少工作，排序和 insert(0, …) 反而更慢。",
  "The code below removes duplicates from `data`. When `data` is large it is very slow. Which change speeds it up most?" + code("result = []\nfor x in data:\n    if x not in result:\n        result.append(x)"),
  ["Keep a set seen as well and test `x not in seen`", "Change the for loop into a while loop with an index counter", "Sort result after every append", "Use `result.insert(0, x)` instead of append"],
  "`x not in result` scans the ever-growing result list each time, about n² comparisons in all; a set finds items by hashing in roughly one step. Changing the loop type saves nothing, and sorting or insert(0, …) is even slower.", 0)
M("x-d8-security-scan", 'D', 1, ['算法效率'],
  "一個政府系統要掃描來自數千部電腦的網絡流量，以找出攻擊跡象。為甚麼高效的程式在這裏很重要？",
  ["可以更快發現並阻截威脅", "高效的程式會令流量的加密更強", "可以略過部分電腦不檢查以節省時間", "系統從此不需要安裝保安修補程式"],
  "數據量龐大時，處理得愈快，愈早發現攻擊，損害愈小。但效率不等於安全：它不會加強加密，也不應靠略過檢查來「加快」，修補程式仍然需要。",
  "A government system scans network traffic from thousands of computers for signs of attack. Why does efficient code matter here?",
  ["Threats can be spotted and blocked sooner", "Efficient code makes the traffic's encryption stronger", "Some computers can be skipped to save time", "The system no longer needs security patches"],
  "With so much data, faster processing means attacks are found sooner and do less harm. But efficiency is not security: it does not strengthen encryption, skipping checks is not a speed-up, and patches are still needed.", 0)
M("x-d8-scaling", 'D', 2, ['算法效率'],
  "下表是算法 P 和 Q 處理 n 項數據所需的時間。對於要處理數百萬項紀錄的系統，以下哪一個結論正確？",
  ["Q 較好，因為 n 增大時它的時間增長慢得多", "P 較好，因為處理 1 000 項時它較快", "Q 較好，因為它一定使用較少記憶體", "兩者效率相同，因為 n 增大時兩者所需的時間都會增加"],
  "n 增加 1000 倍時，P 的時間增加 100 萬倍（約 n²），Q 只增加約 1200 倍；大數據時 Q 遠勝 P。表中沒有任何記憶體資料，小數據時的速度也不代表大數據時的表現。",
  "The table shows the time algorithms P and Q take for n items. For a system handling millions of records, which conclusion is right?",
  ["Q, because its time grows far more slowly as n grows", "P, because it is faster for 1 000 items", "Q, because it must use less memory", "They are equally efficient, since both take longer as n gets bigger"],
  "When n grows 1000 times, P's time grows a million times (about n²) while Q's grows only about 1200 times, so Q wins on big data. The table says nothing about memory, and speed on small inputs does not predict large ones.", 0,
  fig=SVG(420, 120, TABLE(20, 10, [140, 130, 110], 32, [['n', 'P', 'Q'], ['1 000', '0.02 s', '0.05 s'], ['1 000 000', '20 000 s', '60 s']])))

# ---------------------------------------------------------------- 8 short questions
F("x-d8-early-index", 'D', 1, ['搜尋', '算法效率'],
  "陣列 B 存有 5000 個書籍編號，目標在索引 120（索引由 0 開始）。具提早退出的線性搜尋共要檢查多少個項目？",
  "要檢查索引 0 至 120，共 121 個項目便找到並停止；不提早退出則要檢查全部 5000 個。",
  "Array B holds 5000 book IDs and the target is at index 120 (indexes start at 0). How many items does a linear search with early exit check?",
  "It checks indexes 0 to 120, which is 121 items, then stops; without early exit it would check all 5000.", ['121'])
M("x-d8-missing-increment", 'D', 2, ['Python', '迴圈', '除錯'],
  "以下函數漏寫了 `i += 1`。若 B[0] 不是目標，會發生甚麼事？" + code("def search_book(B, target):\n    found = False\n    i = 0\n    while i < len(B) and not found:\n        if B[i] == target:\n            found = True\n    return found"),
  ["迴圈永遠不會結束", "函數立即傳回 False", "程式出現 IndexError 而停止", "函數只檢查最後一個項目"],
  "i 一直是 0，`i < len(B)` 永遠成立，而 B[0] 不是目標，found 永遠是 False，所以迴圈不斷重複檢查 B[0]，成為無限迴圈。",
  "The function below is missing `i += 1`. What happens if B[0] is not the target?" + code("def search_book(B, target):\n    found = False\n    i = 0\n    while i < len(B) and not found:\n        if B[i] == target:\n            found = True\n    return found"),
  ["The loop never ends", "It returns False straight away", "It stops with an IndexError", "It checks only the last item"],
  "i stays 0, so `i < len(B)` is always true, and since B[0] is not the target, found stays False: the loop checks B[0] forever, an infinite loop.", 0)
M("x-d8-time-complexity", 'D', 2, ['算法效率'],
  "存貨程式逐一掃描陣列 P 中各產品的數量。以下哪一句描述的是它的**時間**複雜度？",
  ["產品數目加倍，比較次數也約加倍", "60 件產品的陣列所佔記憶體是 30 件的兩倍", "掃描時只多用了一個旗標變數", "程式檔案的大小是 2 KB"],
  "時間複雜度描述運算次數（時間）如何隨輸入增長；陣列佔多少記憶體、多用一個變數屬空間複雜度；程式檔案大小與兩者都無關。",
  "A stock program scans array P of product quantities one by one. Which statement describes its **time** complexity?",
  ["Doubling the products roughly doubles the comparisons", "An array of 60 products takes twice the memory of 30", "The scan uses just one extra flag variable", "The program file is 2 KB in size"],
  "Time complexity is how the number of operations (time) grows with the input; the array's memory and an extra variable are space complexity, and the file size is neither.", 0)
M("x-d8-break-place", 'D', 1, ['Python', '迴圈', '算法效率'],
  "空格應填甚麼，才能在找到售罄產品後立即停止掃描？" + code("sold_out = False\nfor q in P:\n    if q == 0:\n        sold_out = True\n        ____"),
  ["break", "continue", "pass", "return"],
  "break 立即離開迴圈（提早退出）。continue 只跳到下一次迴圈，pass 甚麼也不做；return 只能用在函數內，這段程式碼不在函數中。",
  "What fills the blank so the scan stops as soon as a sold-out product is found?" + code("sold_out = False\nfor q in P:\n    if q == 0:\n        sold_out = True\n        ____"),
  ["break", "continue", "pass", "return"],
  "break leaves the loop at once (early exit). continue only jumps to the next pass and pass does nothing; return works only inside a function, and this code is not in one.", 0)
YN("x-d8-max-vs-sort", 'D', 2, ['算法效率', 'Python'],
  "對一個很大的列表，`max(nums)` 通常比 `sorted(nums)[-1]` 快嗎？",
  "是。max() 只需掃描一次（約 n 次比較）；排序整個列表需要約 n log n 次比較，再取最後一項，做了許多不必要的工作。",
  "For a large list, is `max(nums)` normally faster than `sorted(nums)[-1]`?",
  "Yes. max() makes one pass (about n comparisons); sorting the whole list takes about n log n comparisons just to read the last item, a lot of unneeded work.", True)
F("x-d8-fstring-range", 'D', 1, ['Python', '字串'],
  "以下 Python 程式的輸出是甚麼？" + code("scores = [64, 89, 72]\nprint(f'Range: {max(scores) - min(scores)}')"),
  "max 是 89，min 是 64，89 − 64 = 25；f-string 把大括號內運算式的結果放入字串。",
  "What does the Python code below output?" + code("scores = [64, 89, 72]\nprint(f'Range: {max(scores) - min(scores)}')"),
  "max is 89 and min is 64, so 89 − 64 = 25; the f-string puts the result of the expression in braces into the text.", ['Range: 25'])
M("x-d8-speedup-choice", 'D', 2, ['算法效率'],
  "程式用一個自己寫的慢速迴圈，數算 1 000 000 個位元中有多少個 1。以下哪一項改動最可能令它明顯加快？",
  ["改用內置函數，例如 `T.count(1)`", "為電腦加裝更多 RAM", "把位元改為字串 '0' 和 '1' 儲存", "把 for 迴圈改為 while 迴圈"],
  "瓶頸是 CPU 逐項處理的工作；內置函數以 C 執行，大幅減少開銷。記憶體未滿時加 RAM 沒有幫助；改用字串只會更佔空間；換迴圈類型工作量不變。",
  "A program counts the 1s among 1 000 000 bits with a slow hand-written loop. Which change is most likely to make it clearly faster?",
  ["Use a built-in such as `T.count(1)`", "Install more RAM in the computer", "Store the bits as the strings '0' and '1'", "Change the for loop into a while loop"],
  "The bottleneck is CPU work per item; a built-in runs in C with far less overhead. More RAM does not help when memory is not full, strings only take more space, and a different loop type does the same work.", 0)
F("x-d8-count-ones", 'D', 1, ['Python', '迴圈', '追蹤'],
  "列表 T 如下圖所示。以下 Python 程式的輸出是甚麼？" + code("count = 0\nfor i in range(len(T)):\n    if T[i] == 1:\n        count = count + 1\nprint(count)"),
  "逐一數 1：索引 0、2、3、5、8、9、10，共 7 個。",
  "List T is shown below. What does the Python code output?" + code("count = 0\nfor i in range(len(T)):\n    if T[i] == 1:\n        count = count + 1\nprint(count)"),
  "Count the 1s: at indexes 0, 2, 3, 5, 8, 9 and 10, which makes 7.", ['7'],
  fig=SVG(510, 80, ARRAY([1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0], 42, 30, 38, 36, idx_label='i') + TX(20, 54, 'T', 15, 'middle', GOLD, True, True)))
M("x-d8-tuple-advantage", 'D', 1, ['Python', '變數'],
  "在 Python 中交換兩個變數，與使用暫存變數 `t = x; x = y; y = t` 相比，`x, y = y, x` 的主要優點是：",
  ["只需一行，較簡潔易讀，也不用另設暫存變數", "它不需要任何記憶體便能完成交換", "在 Python 中只有它才可以交換兩個字串變數的值", "它會把兩個值按大小排好次序"],
  "元組拆包（tuple unpacking）一行便完成交換，意圖清楚，也不用自己管理暫存變數；Python 在背後仍要用少量記憶體。暫存變數的方法同樣能交換字串，兩者都不會排序。",
  "To swap two variables in Python, what is the main advantage of `x, y = y, x` over using a temporary variable, `t = x; x = y; y = t`?",
  ["It is one short, readable line with no extra temporary variable", "It completes the swap without using any memory at all", "It is the only way to swap the values of two string variables in Python", "It puts the two values into order of size"],
  "Tuple unpacking swaps in one line whose intent is obvious, with no temporary variable to manage; Python still uses a little memory behind the scenes. The temporary-variable method swaps strings just as well, and neither sorts anything.", 0)
YN("x-d8-naive-swap", 'D', 2, ['Python', '變數'],
  "`x = 3`，`y = 8`。依次執行 `x = y` 和 `y = x` 之後，x 和 y 的值會互換（x = 8，y = 3）嗎？",
  "不會。`x = y` 後 x 已變成 8，原來的 3 已失去；`y = x` 只把 8 複製回 y，兩者都是 8。所以要用暫存變數，或 Python 的 `x, y = y, x`。",
  "`x = 3` and `y = 8`. After running `x = y` and then `y = x`, are the values swapped (x = 8, y = 3)?",
  "No. After `x = y`, x is 8 and the original 3 is lost; `y = x` just copies 8 back into y, so both are 8. That is why you need a temporary variable, or Python's `x, y = y, x`.", False)
M("x-d8-arith-swap", 'D', 3, ['變數', '追蹤'],
  "以下哪一組語句能交換 a 和 b 的值（不使用暫存變數）？",
  ["`a = a - b`；`b = a + b`；`a = b - a`", "`a = a - b`；`b = a - b`；`a = a + b`", "`a = a + b`；`b = a + b`；`a = a - b`", "`a = a + b`；`a = a - b`；`b = a - b`"],
  "設 a = 7、b = 2：a = 5；b = 5 + 2 = 7（原來的 a）；a = 7 − 5 = 2（原來的 b）。用相同數值逐一追蹤，其餘三組都得不到 a = 2、b = 7。",
  "Which set of statements swaps the values of a and b (without a temporary variable)?",
  ["`a = a - b`; `b = a + b`; `a = b - a`", "`a = a - b`; `b = a - b`; `a = a + b`", "`a = a + b`; `b = a + b`; `a = a - b`", "`a = a + b`; `a = a - b`; `b = a - b`"],
  "Try a = 7, b = 2: a = 5; b = 5 + 2 = 7 (the old a); a = 7 − 5 = 2 (the old b). Tracing the same values through the other three never gives a = 2, b = 7.", 0)

# ---------------------------------------------------------------- 8 long questions
DRY_CODE = "M = [66, 72, 35, 90, 58]\nhi = M[0]\nlo = M[0]\ni = 0\nlow_found = False\nwhile i < len(M) and not low_found:\n    if M[i] > hi:\n        hi = M[i]\n    if M[i] < lo:\n        lo = M[i]\n    if M[i] < 40:\n        low_found = True\n    i += 1"
F("x-d8-dry-count", 'D', 3, ['追蹤', '算法效率'],
  "以下程式執行完畢後，i 的值是多少？" + code(DRY_CODE),
  "處理 66、72、35：35 < 40，low_found 變成 True，之後 i 增至 3；while 條件 `not low_found` 不成立，迴圈結束。90 和 58 沒有被處理。",
  "What is the value of i when the code below finishes?" + code(DRY_CODE),
  "It processes 66, 72 and 35: 35 < 40 sets low_found to True and i becomes 3; then `not low_found` fails and the loop ends. 90 and 58 are never processed.", ['3'])
M("x-d8-dry-hilo", 'D', 3, ['追蹤'],
  "以下程式執行完畢後，hi 和 lo 分別是多少？" + code(DRY_CODE),
  ["72 和 35", "90 和 35", "72 和 66", "90 和 58"],
  "迴圈在處理 35 後便因提早退出而停止：hi 由 66 更新為 72，lo 由 66 更新為 35；90 從未被檢查，所以 hi 不是 90。",
  "What are hi and lo when the code below finishes?" + code(DRY_CODE),
  ["72 and 35", "90 and 35", "72 and 66", "90 and 58"],
  "The loop exits early right after 35: hi went from 66 to 72 and lo from 66 to 35; 90 was never checked, so hi is not 90.", 0)
M("x-d8-binary-unsorted", 'D', 3, ['二分搜尋'],
  "在**未排序**的列表 `[8, 3, 11, 5, 14]` 中用二分搜尋找 3（mid = (low + high) // 2）。最可能的結果是：",
  ["報告「找不到」，雖然 3 其實在列表中", "仍然找到 3，只是比在已排序列表中需要更多次比較", "先自動把列表排序，再找到 3", "出現語法錯誤而停止"],
  "mid = 2，11 > 3，只保留左半；mid = 0，8 > 3，再往左，範圍變空，報告找不到。二分搜尋靠次序決定捨棄哪一半，列表必須已排序。",
  "Binary search (mid = (low + high) // 2) is run on the **unsorted** list `[8, 3, 11, 5, 14]` to find 3. What is the most likely result?",
  ["It reports 'not found' although 3 is in the list", "It still finds 3, but needs more comparisons than on a sorted list", "It sorts the list itself first, then finds 3", "It stops with a syntax error"],
  "mid = 2: 11 > 3, so keep the left half; mid = 0: 8 > 3, go left again and the range is empty: 'not found'. Binary search uses the order to discard halves, so the list must be sorted.", 0)
F("x-d8-fair-avg", 'D', 2, ['Python', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("def fair_avg(M):\n    n = len(M)\n    return (sum(M) - max(M) - min(M)) / (n - 2)\n\nprint(fair_avg([12, 18, 15, 30, 9, 16]))"),
  "總和 100，減去最高 30 和最低 9 得 61；剩下 6 − 2 = 4 個分數，61 ÷ 4 = 15.25。",
  "What does the Python code below output?" + code("def fair_avg(M):\n    n = len(M)\n    return (sum(M) - max(M) - min(M)) / (n - 2)\n\nprint(fair_avg([12, 18, 15, 30, 9, 16]))"),
  "The total is 100; removing the highest 30 and lowest 9 leaves 61 over 6 − 2 = 4 marks: 61 ÷ 4 = 15.25.", ['15.25'])
F("x-d8-order-break", 'D', 2, ['檢查次序', '陣列'],
  "陣列 W 如下圖所示，應按遞增次序排列。第一個令 `W[i] > W[i + 1]` 成立的索引 i 是甚麼？",
  "逐對比較：0.8 ≤ 1.1、1.1 ≤ 1.9、1.9 ≤ 2.4，但 W[3] = 2.4 > W[4] = 2.2，所以 i = 3。",
  "Array W, shown below, should be in ascending order. What is the first index i for which `W[i] > W[i + 1]` is true?",
  "Compare neighbours: 0.8 ≤ 1.1, 1.1 ≤ 1.9, 1.9 ≤ 2.4, but W[3] = 2.4 > W[4] = 2.2, so i = 3.", ['3'],
  fig=SVG(380, 80, ARRAY(['0.8', '1.1', '1.9', '2.4', '2.2', '3.0'], 44, 30, 52, 36, idx_label='i') + TX(22, 54, 'W', 15, 'middle', GOLD, True, True)))
M("x-d8-use-len", 'D', 2, ['Python', '迴圈'],
  "`for i in range(5):` 用來比較 6 件包裹重量中每一對相鄰的項目 W[i] 和 W[i + 1]。下星期每批包裹的數目不定。最好的修改是：",
  ["range(len(W) - 1)", "range(len(W))", "range(6)", "range(len(W) + 1)"],
  "n 個項目只有 n − 1 對相鄰項目；用 len(W) 便適用於任何大小。range(len(W)) 在最後一次會讀取不存在的 W[i + 1]，出現 IndexError。",
  "`for i in range(5):` compares each adjacent pair W[i] and W[i + 1] in a batch of 6 parcel weights. From next week the batch size will vary. What is the best change?",
  ["range(len(W) - 1)", "range(len(W))", "range(6)", "range(len(W) + 1)"],
  "n items have n − 1 adjacent pairs, and len(W) makes it work for any size. range(len(W)) would read the non-existent W[i + 1] on the last pass, an IndexError.", 0)
M("x-d8-cu-alu", 'D', 2, ['中央處理器'],
  "在「擷取—解碼—執行」週期中處理 `W[i] > W[i + 1]`，以下哪一項描述正確？",
  ["CU 擷取和解碼指令，ALU 進行比較", "ALU 擷取和解碼指令，CU 進行比較", "CU 負責解碼，也負責進行比較", "RAM 進行比較，ALU 儲存結果"],
  "控制單元負責擷取、解碼指令並協調各部件；算術邏輯單元在執行階段進行比較等運算。RAM 只儲存程式和數據。",
  "When `W[i] > W[i + 1]` goes through the fetch-decode-execute cycle, which statement is right?",
  ["The CU fetches and decodes; the ALU compares", "The ALU fetches and decodes; the CU compares", "The CU decodes and also does the comparison", "RAM does the comparison; the ALU stores the result"],
  "The control unit fetches and decodes instructions and coordinates the parts; the ALU does operations such as the comparison in the execute stage. RAM only stores programs and data.", 0)
F("x-d8-early-order-count", 'D', 3, ['檢查次序', '算法效率', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("def check_order(W):\n    ok = True\n    i = 0\n    comps = 0\n    while i < len(W) - 1 and ok:\n        comps += 1\n        if W[i] > W[i + 1]:\n            ok = False\n        i += 1\n    return comps\n\nprint(check_order([2, 4, 9, 7, 8, 10]))"),
  "比較 (2, 4)、(4, 9)、(9, 7)：第 3 次發現 9 > 7，ok 變成 False，迴圈停止。共 3 次比較，而不是全部 5 次。",
  "What does the Python code below output?" + code("def check_order(W):\n    ok = True\n    i = 0\n    comps = 0\n    while i < len(W) - 1 and ok:\n        comps += 1\n        if W[i] > W[i + 1]:\n            ok = False\n        i += 1\n    return comps\n\nprint(check_order([2, 4, 9, 7, 8, 10]))"),
  "It compares (2, 4), (4, 9), (9, 7): the third finds 9 > 7, sets ok to False and the loop stops. That is 3 comparisons instead of all 5.", ['3'])


# ================================================================ Part D integrated exercise
def _tree_fig(root, mids, leaves):
    """Our own hierarchy chart: root -> three parts -> the third part split into two."""
    b = [PROC(270, 28, 170, 34, root, 14)]
    xs = [95, 270, 445]
    b.append(LN(270, 45, 270, 64) + LN(95, 64, 445, 64))
    for x, t in zip(xs, mids):
        b.append(LN(x, 64, x, 82) + PROC(x, 99, 140, 34, t, 13))
    b.append(LN(445, 116, 445, 134) + LN(375, 134, 495, 134))
    for x, t in zip([375, 495], leaves):
        b.append(LN(x, 134, x, 150) + PROC(x, 167, 108, 34, t, 13))
    return SVG(560, 195, ''.join(b))


def _post_test_fig(lab):
    s, inp, cond, yes, no, out, end = lab
    b = [TERM(170, 24, 110, 32, s), AR(170, 40, 170, 66), IO(170, 84, 130, 34, inp), AR(170, 101, 170, 128),
         DEC(170, 158, 130, 60, cond), AR(170, 188, 170, 216), TX(182, 207, yes, 13, 'start', GREEN),
         IO(170, 234, 130, 34, out), AR(170, 251, 170, 274), TERM(170, 290, 110, 32, end),
         PL([(105, 158), (45, 158), (45, 53)]), AR(45, 53, 168, 53), TX(75, 150, no, 13, 'middle', RED)]
    return SVG(340, 312, ''.join(b))


# ---------------------------------------------------------------- integrated multiple choice
M("x-di-top-down", 'D', 1, ['計算思維', '分解'],
  "下圖把一個問題一層一層地拆分成更小的部分。這是哪一種方法？",
  ["由上而下設計（逐步求精）", "模式識別（重用相似問題的解法）", "抽象化（隱藏不需要的細節）", "由下而上設計（先做細小部分）"],
  "由上而下設計先看整體，再把每部分逐層細分（例如把「攤位」再分成兩個攤位）；由下而上則是先做好細小部分再組合起來。",
  "The chart below breaks a problem into smaller and smaller parts, level by level. Which approach is this?",
  ["Top-down design (stepwise refinement)", "Pattern recognition (reusing a similar solution)", "Abstraction (hiding unneeded details)", "Bottom-up design (building small parts first)"],
  "Top-down design starts from the whole and refines each part level by level (here 'Booths' is split again); bottom-up builds the small parts first and then combines them.", 0,
  zfig=_tree_fig('學校開放日', ['宣傳', '參觀路線', '攤位'], ['資訊科技攤位', '科學攤位']),
  efig=_tree_fig('School open day', ['Publicity', 'Visitor route', 'Booths'], ['ICT booth', 'Science booth']))
M("x-di-bool-expr", 'D', 2, ['布林邏輯'],
  "`t = 31`，`w = \"storm\"`。以下哪一個運算式的值是 TRUE？",
  ["(t > 30) AND NOT (w = \"sunny\")", "(t < 30) OR (w = \"sunny\")", "NOT (t > 30) OR (w = \"rain\")", "(t > 35) AND (w = \"storm\")"],
  "t > 30 是 TRUE，w 不是 \"sunny\"，NOT 之後也是 TRUE，TRUE AND TRUE = TRUE。其餘：FALSE OR FALSE、FALSE OR FALSE、FALSE AND TRUE，都是 FALSE。",
  "`t = 31` and `w = \"storm\"`. Which expression is TRUE?",
  ["(t > 30) AND NOT (w = \"sunny\")", "(t < 30) OR (w = \"sunny\")", "NOT (t > 30) OR (w = \"rain\")", "(t > 35) AND (w = \"storm\")"],
  "t > 30 is TRUE and w is not \"sunny\", so the NOT part is TRUE too: TRUE AND TRUE = TRUE. The others are FALSE OR FALSE, FALSE OR FALSE and FALSE AND TRUE, all FALSE.", 0)
YN("x-di-array-fixed", 'D', 1, ['陣列', '數據結構'],
  "一個陣列宣告為固定大小 10 個元素（索引 0 至 9）。不建立更大的陣列，可以把數值存入索引 10 嗎？",
  "不可以。固定大小的陣列只有索引 0 至 9；存取索引 10 已超出範圍，會出錯。要多存一項，便要建立更大的陣列。",
  "An array is declared with a fixed size of 10 elements (indexes 0 to 9). Can a value be stored at index 10 without creating a bigger array?",
  "No. A fixed-size array only has indexes 0 to 9; index 10 is out of range and causes an error. Storing more needs a bigger array.", False)
M("x-di-post-test", 'D', 2, ['迴圈', '流程圖'],
  "下圖的流程圖顯示的是哪一類迴圈？",
  ["後測迴圈：先執行主體，再檢查條件", "前測迴圈：先檢查條件，條件成立才執行主體", "確定迴圈：重複固定的次數", "無限迴圈：永遠不會結束"],
  "「輸入 X」在判斷之前，所以主體最少執行一次，然後才檢查 X > 0，這是後測迴圈（如 repeat…until）。重複次數視乎輸入，不固定；輸入正數便會結束。",
  "What kind of loop does the flowchart below show?",
  ["Post-test: the body runs, then the condition is checked", "Pre-test: the condition is checked first, then the body runs", "Definite: it repeats a fixed number of times", "Infinite: it can never come to an end"],
  "'Input X' comes before the decision, so the body runs at least once before X > 0 is checked: a post-test loop (like repeat…until). The number of repeats depends on the input, and a positive input ends it.", 0,
  zfig=_post_test_fig(['開始', '輸入 X', 'X > 0？', '是', '否', '輸出 X', '結束']),
  efig=_post_test_fig(['Start', 'Input X', 'X > 0?', 'Yes', 'No', 'Output X', 'End']))
F("x-di-precedence", 'D', 2, ['Python', '運算子'],
  "在 Python 中，`30 - 2 ** 3 * 7 % 5` 的值是多少？",
  "先計算 `**`：`2 ** 3` = 8；再由左至右計算 * 和 %：8 * 7 = 56，56 % 5 = 1；最後 30 − 1 = 29。",
  "In Python, what is `30 - 2 ** 3 * 7 % 5`?",
  "`**` first: `2 ** 3` = 8; then * and % from left to right: 8 * 7 = 56 and 56 % 5 = 1; finally 30 − 1 = 29.", ['29'])
M("x-di-var-name", 'D', 1, ['Python', '變數'],
  "以下哪一個是 Python 中**無效**的變數名稱？",
  ["total-marks", "_count", "mark2", "averageScore"],
  "`-` 會被當作減號，所以 `total-marks` 不能作名稱。名稱可用字母、數字和底線，但不能以數字開頭；`_count` 以底線開頭是合法的。",
  "Which is an **invalid** variable name in Python?",
  ["total-marks", "_count", "mark2", "averageScore"],
  "The `-` is read as a minus sign, so `total-marks` cannot be a name. Names may use letters, digits and underscores but not start with a digit; `_count`, starting with an underscore, is legal.", 0)
M("x-di-logic-tf", 'D', 2, ['布林邏輯', 'Python'],
  "`p = False`，`q = True`。以下哪一個運算式的結果是 True？",
  ["(p or q) and not p", "p and q", "not q or p", "(p or not q) and q"],
  "(False or True) = True，not p = True，True and True = True。p and q = False；not q or p = False or False；(False or False) and True = False。",
  "`p = False` and `q = True`. Which expression is True?",
  ["(p or q) and not p", "p and q", "not q or p", "(p or not q) and q"],
  "(False or True) = True and not p = True, so True and True = True. p and q = False; not q or p = False or False; (False or False) and True = False.", 0)
M("x-di-range-neg", 'D', 1, ['Python', '迴圈'],
  "`list(range(9, 0, -3))` 的結果是甚麼？",
  ["[9, 6, 3]", "[9, 6, 3, 0]", "[6, 3, 0]", "[9, 6]"],
  "由 9 開始，每次減 3：9、6、3；下一個 0 是終值，不包括在內。",
  "What is `list(range(9, 0, -3))`?",
  ["[9, 6, 3]", "[9, 6, 3, 0]", "[6, 3, 0]", "[9, 6]"],
  "Start at 9 and subtract 3 each time: 9, 6, 3; the next, 0, is the stop value and is not included.", 0)
F("x-di-continue-break", 'D', 2, ['Python', '迴圈', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("out = ''\nfor ch in 'ROBOTIC':\n    if ch == 'O':\n        continue\n    if ch == 'I':\n        break\n    out = out + ch\nprint(out)"),
  "R 加入；O 被 continue 跳過；B 加入；O 跳過；T 加入；遇到 I 時 break 結束迴圈，C 不會處理。結果是 RBT。",
  "What does the Python code below output?" + code("out = ''\nfor ch in 'ROBOTIC':\n    if ch == 'O':\n        continue\n    if ch == 'I':\n        break\n    out = out + ch\nprint(out)"),
  "R is added; O is skipped by continue; B is added; O skipped; T added; at I, break ends the loop, so C is never reached. The result is RBT.", ['RBT'])
YN("x-di-arguments", 'D', 2, ['子程式', '參數'],
  "函數定義為 `def fee(hours, rate):`，並以 `fee(3, 25)` 呼叫。3 和 25 是 fee 的**參數**（parameter）嗎？",
  "不是。定義中的 hours 和 rate 是參數；呼叫時實際傳入的值 3 和 25 稱為引數（argument）。",
  "A function is defined as `def fee(hours, rate):` and called as `fee(3, 25)`. Are 3 and 25 the **parameters** of fee?",
  "No. hours and rate in the definition are the parameters; the actual values passed in the call, 3 and 25, are the arguments.", False)
M("x-di-strict-asc", 'D', 2, ['檢查次序'],
  "列表必須**嚴格**遞增（不容許相鄰兩項相等）。在檢查相鄰項目的迴圈中，哪一個條件成立便表示列表**不**符合要求？",
  ["L[i] >= L[i+1]", "L[i] > L[i+1]", "L[i] <= L[i+1]", "L[i] < L[i+1]"],
  "嚴格遞增要求 L[i] < L[i+1]；相反情況是 L[i] >= L[i+1]。只用 `>` 會漏掉相等的情況，例如 [2, 5, 5, 8]。",
  "A list must be **strictly** ascending (equal neighbours not allowed). In a loop over adjacent pairs, which condition, when true, shows the list fails?",
  ["L[i] >= L[i+1]", "L[i] > L[i+1]", "L[i] <= L[i+1]", "L[i] < L[i+1]"],
  "Strictly ascending needs L[i] < L[i+1], so the failing case is L[i] >= L[i+1]. Using only `>` misses equal neighbours, as in [2, 5, 5, 8].", 0)
F("x-di-step-slice", 'D', 2, ['Python', '字串'],
  "`'KEYBOARD'[0:7:3]` 的值是甚麼？",
  "取索引 0、3、6（7 不包括在內）：K、B、R，即 KBR。",
  "What is `'KEYBOARD'[0:7:3]`?",
  "Take indexes 0, 3 and 6 (7 is excluded): K, B, R, giving KBR.", ['KBR'])
YN("x-di-lower-in", 'D', 2, ['Python', '字串', '搜尋'],
  "以下 Python 程式會印出 True 還是 False？" + code("name = 'TOM'\nusers = ['tom', 'amy']\nprint(name.lower() in users)"),
  "`name.lower()` 是 'tom'，列表中有 'tom'，所以是 True。先統一大小寫，便可避免區分大小寫的比較令搜尋失敗。",
  "Does the Python code below print True or False?" + code("name = 'TOM'\nusers = ['tom', 'amy']\nprint(name.lower() in users)"),
  "`name.lower()` is 'tom', which is in the list, so True. Converting the case first stops a case-sensitive comparison from making the search fail.", True, tf=True)
M("x-di-logic-error", 'D', 2, ['錯誤類型'],
  "以下哪一個錯誤是**邏輯錯誤**？",
  ["想求 a 和 b 的平均，卻寫成 `avg = a + b / 2`", "`if x > 3` 後面漏了冒號", "`int('x')` 令程式執行到一半便停止，沒有任何輸出", "變數叫 total，卻寫成 `print(totl)`"],
  "`a + b / 2` 先除後加，程式能執行但結果錯誤，是邏輯錯誤。漏冒號是語法錯誤；`int('x')` 和打錯的名稱 totl 都在執行時才出錯（ValueError、NameError）。",
  "Which bug is a **logic** error?",
  ["`avg = a + b / 2` when the mean of a and b is wanted", "`if x > 3` with the colon missing", "`int('x')` making the program stop part-way through, with no output", "`print(totl)` when the variable is called total"],
  "`a + b / 2` divides before adding, so it runs but gives a wrong answer: a logic error. The missing colon is a syntax error; `int('x')` and the misspelt totl fail only when run (ValueError, NameError).", 0)
M("x-di-lookup-check", 'D', 1, ['數據驗證', '查找表'],
  "訂購表格只在 `size in ['S', 'M', 'L', 'XL']` 時才接受恤衫尺碼。這是哪一種數據驗證？",
  ["查表檢查", "範圍檢查", "格式檢查", "長度檢查"],
  "輸入必須與預先定義的有效值清單之一完全相同，這是查表檢查；範圍檢查用於有上下限的數值。",
  "An order form accepts a shirt size only if `size in ['S', 'M', 'L', 'XL']`. Which kind of validation is this?",
  ["Lookup (table) check", "Range check", "Format check", "Length check"],
  "The input must exactly match one value in a predefined list of valid values: a lookup check. A range check is for numbers with upper and lower limits.", 0)
F("x-di-try-loop", 'D', 2, ['Python', '錯誤處理', '追蹤'],
  "以下 Python 程式依次輸出甚麼？（把所有輸出連在一起寫，不要空格）" + code("for d in [2, 0, 5]:\n    try:\n        print(10 // d)\n    except ZeroDivisionError:\n        print('X')"),
  "10 // 2 = 5；10 // 0 引發 ZeroDivisionError，印出 X；程式沒有停止，繼續 10 // 5 = 2。所以是 5X2。",
  "What does the Python code below output? (Join all the output together with no spaces.)" + code("for d in [2, 0, 5]:\n    try:\n        print(10 // d)\n    except ZeroDivisionError:\n        print('X')"),
  "10 // 2 = 5; 10 // 0 raises ZeroDivisionError, so X is printed; the program does not stop and goes on to 10 // 5 = 2. So 5X2.", ['5X2'])
M("x-di-len-instant", 'D', 3, ['算法效率', 'Python'],
  "比較 `len(L)` 與用迴圈逐一數算 L 的項目，以下哪一項正確？",
  ["`len(L)` 讀取已儲存的大小，迴圈卻要走遍每一項", "兩者都要走遍每一項，所以時間相同", "迴圈較快，因為省去了呼叫函數", "列表排序後，`len(L)` 才會比迴圈快"],
  "Python 的列表會記錄自己的長度，len() 一步便取得（不論列表多長）；自己寫的迴圈要逐項數算，時間與項目數目成正比。這與列表是否已排序無關。",
  "Comparing `len(L)` with counting L's items in a loop, which statement is correct?",
  ["`len(L)` reads a stored size; the loop visits every item", "Both have to visit every item, so they take the same time", "The loop is faster because it avoids a function call", "`len(L)` is faster only once L has been sorted"],
  "A Python list keeps track of its own length, so len() gets it in one step however long the list is; a hand-written loop counts item by item, taking time in proportion to the length. Sorting has nothing to do with it.", 0)
F("x-di-wasted-comparisons", 'D', 2, ['算法效率', '搜尋'],
  "列表有 2000 個項目，目標在索引 4。沒有 break 的 for 迴圈會檢查每一項。找到目標**之後**，還進行了多少次多餘的比較？",
  "索引 0 至 4 共 5 次比較便找到目標；之後索引 5 至 1999 還有 2000 − 5 = 1995 次比較，全是浪費。",
  "A list has 2000 items and the target is at index 4. A for loop with no break checks every item. How many comparisons are made **after** the target has already been found?",
  "Indexes 0 to 4 take 5 comparisons to find it; indexes 5 to 1999 then add 2000 − 5 = 1995 wasted comparisons.", ['1995'])

# ---------------------------------------------------------------- integrated short questions
M("x-di-scope-when", 'D', 1, ['問題分析', '範圍'],
  "為「智能儲物櫃」計劃界定問題範圍時，要問「誰」、「在哪裏」和「何時」。以下哪一個問題屬於「何時」？",
  ["儲物櫃只在上課日使用，還是週末也要開放？", "儲物櫃只供學生使用，還是教職員也可以使用？", "哪幾層樓會安裝儲物櫃？", "每名學生可以預約多少個儲物櫃？"],
  "「何時」關乎使用的時間；第二項屬「誰」，第三項屬「在哪裏」，第四項是系統的規則細節。",
  "Defining the scope of a 'smart locker' project asks who, where and when. Which question is about **when**?",
  ["Are lockers used on school days only, or at weekends too?", "Will the lockers be used by students only, or by teaching staff as well?", "Which floors of the building will have lockers?", "How many lockers may each student book?"],
  "'When' is about the time of use; the second is 'who', the third is 'where', and the fourth is a detailed system rule.", 0)
M("x-di-ipo-process", 'D', 1, ['輸入處理輸出'],
  "在飯堂自助點餐機上，學生拍卡並選擇套餐；點餐機從卡的餘額扣除價錢，然後列印收據。以下哪一項是**處理**？",
  ["從卡的餘額扣除價錢", "學生拍卡", "列印收據", "在觸控螢幕顯示的餐牌上選擇套餐"],
  "拍卡和選擇套餐是輸入，扣除餘額是處理，列印收據是輸出。",
  "At a canteen kiosk, a student taps a card and picks a meal; the kiosk takes the price off the card balance and prints a receipt. Which is the **process**?",
  ["Taking the price off the card balance", "Tapping the student card", "Printing the receipt", "Choosing the meal from the menu shown on the touchscreen"],
  "Tapping the card and choosing the meal are inputs, deducting the balance is the process, and printing the receipt is the output.", 0)
YN("x-di-pattern-kiosk", 'D', 2, ['計算思維', '模式識別'],
  "團隊發現點餐機「拍卡 → 檢查餘額 → 扣款」的步驟與學校的拍卡影印機相同，於是改編影印機現有的設計。這是**抽象化**嗎？",
  "不是。找出新問題與已解決問題的相同之處並改編現有方案，是模式識別；抽象化是略去無關細節、只保留重要資料。",
  "The team notices the kiosk's 'tap card → check balance → deduct' steps are the same as the school's card-operated photocopiers, so they adapt the photocopier's existing design. Is this **abstraction**?",
  "No. Spotting what a new problem shares with a solved one and adapting the existing solution is pattern recognition; abstraction means dropping irrelevant details and keeping only what matters.", False)
TRACE_S = ("n ← 3\nk ← 0\ns ← 3\n當 k < n 執行\n    s ← s * 2 + k\n    k ← k + 1\n輸出 s",
           "n ← 3\nk ← 0\ns ← 3\nwhile k < n do\n    s ← s * 2 + k\n    k ← k + 1\noutput s")
F("x-di-trace-s2", 'D', 2, ['追蹤', '迴圈'],
  "下圖是以下偽代碼的追蹤表，列出每次迴圈完結時 k 和 s 的值。第 2 次迴圈完結時，s 的值是多少？" + code(TRACE_S[0]),
  "第 1 次：s = 3 × 2 + 0 = 6，k = 1；第 2 次：s = 6 × 2 + 1 = 13，k = 2。注意要用該次開始時的 k。",
  "The figure is a trace table for the pseudocode below, giving k and s at the end of each pass. What is s at the end of pass 2?" + code(TRACE_S[1]),
  "Pass 1: s = 3 × 2 + 0 = 6, k = 1; pass 2: s = 6 × 2 + 1 = 13, k = 2. Use the value of k at the start of the pass.", ['13'],
  fig=SVG(300, 145, TABLE(30, 8, [70, 90, 90], 32, [['#', 'k', 's'], ['1', '1', '6'], ['2', '2', '?'], ['3', '3', '?']], hi={(2, 2): GOLD})))
F("x-di-trace-s-out", 'D', 2, ['追蹤', '迴圈'],
  "以下偽代碼的輸出是甚麼？" + code(TRACE_S[0]),
  "s 依次是 6、13、28（6 × 2 + 0 之後是 13 × 2 + 2 = 28）；k 變成 3 時 k < n 不成立，輸出 28。",
  "What does the pseudocode below output?" + code(TRACE_S[1]),
  "s goes 6, 13, 28 (the last pass is 13 × 2 + 2 = 28); when k becomes 3, k < n fails and 28 is output.", ['28'])
M("x-di-trace-s-type", 'D', 1, ['數據類型'],
  "在以下偽代碼中，變數 s 最合適的數據類型是：" + code(TRACE_S[0]),
  ["整數", "實數", "布林值", "字串"],
  "s 由整數開始，只做整數的乘法和加法，結果永遠是整數，所以用整數類型。",
  "In the pseudocode below, the most suitable data type for s is:" + code(TRACE_S[1]),
  ["integer", "real", "Boolean", "string"],
  "s starts as a whole number and only has whole numbers multiplied and added to it, so it is always an integer.", 0)
M("x-di-type-serial", 'D', 1, ['數據類型'],
  "共享單車程式要儲存單車的編號，例如 `B07A`。最合適的數據類型是：",
  ["字串", "整數", "實數", "字元"],
  "編號由字母和數字組成，而且不用作計算，所以用字串；字元只能儲存單一個字元。",
  "A bike-sharing app stores each bike's serial code, such as `B07A`. The most suitable data type is:",
  ["string", "integer", "real", "character"],
  "The code mixes letters and digits and is never used in calculations, so it is a string; a character holds just one symbol.", 0)
M("x-di-type-docked", 'D', 1, ['數據類型'],
  "共享單車程式要儲存一個站內停泊了多少輛單車，例如 14。最合適的數據類型是：",
  ["整數", "實數", "字串", "布林值"],
  "單車的數量是完整的數目，不會有小數，而且要用作計算，所以用整數。",
  "A bike-sharing app stores how many bikes are docked at a station, such as 14. The most suitable data type is:",
  ["integer", "real", "string", "Boolean"],
  "A number of bikes is a whole count with no fractions, used in calculations, so it is an integer.", 0)
M("x-di-type-voltage", 'D', 1, ['數據類型'],
  "共享單車程式要儲存電池電壓，例如 3.7。最合適的數據類型是：",
  ["實數", "整數", "字串", "布林值"],
  "電壓有小數部分，存成整數會失去 .7，所以用實數（浮點數）。",
  "A bike-sharing app stores the battery voltage, such as 3.7. The most suitable data type is:",
  ["real", "integer", "string", "Boolean"],
  "A voltage has a fractional part that an integer would lose, so it is a real (float).", 0)
M("x-di-type-locked", 'D', 1, ['數據類型'],
  "共享單車程式要記錄單車是否已上鎖。最合適的數據類型是：",
  ["布林值", "字串（\"Yes\" 或 \"No\"）", "整數", "字元"],
  "只有「是 / 否」兩種狀態，最合適用布林值（TRUE / FALSE）；用字串既佔空間又容易出現 \"yes\"、\"Y\" 等不一致的寫法。",
  "A bike-sharing app records whether a bike is locked. The most suitable data type is:",
  ["Boolean", "string (\"Yes\" or \"No\")", "integer", "character"],
  "There are only two states, so a Boolean (TRUE / FALSE) fits best; a string takes more space and invites inconsistent values like \"yes\" or \"Y\".", 0)
M("x-di-gui-fridge", 'D', 1, ['用戶介面'],
  "智能雪櫃有一個細小的觸控螢幕。與命令行介面相比，圖形用戶介面（GUI）的主要優點是用戶：",
  ["只需輕觸圖示，不用記住要輸入的指令", "可以同時執行更多程式", "令裝置所需的記憶體較少", "令數據處理得較快，因為不用解讀指令"],
  "GUI 以圖示和觸控操作，容易上手，不用學習指令；但它一般比命令行介面用更多記憶體，也不會令處理變快。",
  "A smart fridge has a small touchscreen. Compared with a command-line interface, the main advantage of a graphical user interface (GUI) is that users:",
  ["tap icons instead of remembering commands to type", "can run more programs at the same time", "make the device need less memory", "get their data processed faster, as no commands need parsing"],
  "A GUI works through icons and touch, so it is easy to pick up without learning commands; it usually needs more memory than a command line, not less, and does not speed up processing.", 0)
M("x-di-goal-pseudo", 'D', 1, ['選擇', '算法'],
  "以下哪一段偽代碼只在飲水量 W 最少達 2000 毫升時輸出 \"Well done\"？",
  ["如果 W >= 2000 則 輸出 \"Well done\"", "如果 W > 2000 則 輸出 \"Well done\"", "當 W >= 2000 執行 輸出 \"Well done\"", "如果 W <= 2000 則 輸出 \"Well done\""],
  "「最少達 2000」包括 2000，所以用 >=；用 > 會漏掉剛好 2000 的情況；while 會在條件成立時不斷輸出，成為無限迴圈。",
  "Which pseudocode outputs \"Well done\" only when the water drunk, W, is at least 2000 mL?",
  ["if W >= 2000 then output \"Well done\"", "if W > 2000 then output \"Well done\"", "while W >= 2000 do output \"Well done\"", "if W <= 2000 then output \"Well done\""],
  "'At least 2000' includes 2000, so use >=; > misses exactly 2000, and while would keep outputting forever once the condition is true.", 0)
STEP2 = ("i ← 1\nSum ← 0\n當 i < 6 執行\n    Sum ← Sum + Num[i]\n    i ← i + 2\n輸出 Sum",
         "i ← 1\nSum ← 0\nwhile i < 6 do\n    Sum ← Sum + Num[i]\n    i ← i + 2\noutput Sum")
STEP2_FIG = SVG(420, 250, ARRAY([3, 1, 4, 1, 5, 9], 92, 28, 44, 34, idx_label='i') + TX(66, 51, 'Num', 14, 'middle', GOLD, True, True) +
                TABLE(110, 90, [100, 100], 30, [['i', 'Sum'], ['1', '0'], ['3', '1'], ['5', '?'], ['?', '?']], hi={(4, 0): GOLD}))
F("x-di-step2-i", 'D', 2, ['追蹤', '陣列', '迴圈'],
  "陣列 Num 和以下偽代碼的追蹤表如下圖所示（Num[0] = 3）。迴圈結束時 i 的值是多少？" + code(STEP2[0]),
  "i 依次是 1、3、5；i = 5 時 5 < 6 成立，再執行一次後 i 變成 7；7 < 6 不成立，迴圈結束，所以 i = 7。",
  "Array Num and a trace table for the pseudocode below are shown (Num[0] = 3). What is i when the loop ends?" + code(STEP2[1]),
  "i takes 1, 3, 5; at i = 5, 5 < 6 holds, so one more pass makes i = 7; 7 < 6 fails and the loop ends, so i = 7.", ['7'],
  fig=STEP2_FIG)
F("x-di-step2-sum", 'D', 2, ['追蹤', '陣列', '迴圈'],
  "`Num = [3, 1, 4, 1, 5, 9]`（Num[0] = 3）。以下偽代碼的輸出是甚麼？" + code(STEP2[0]),
  "只加 Num[1]、Num[3]、Num[5]：1 + 1 + 9 = 11。",
  "`Num = [3, 1, 4, 1, 5, 9]` (Num[0] = 3). What does the pseudocode below output?" + code(STEP2[1]),
  "Only Num[1], Num[3] and Num[5] are added: 1 + 1 + 9 = 11.", ['11'])
M("x-di-step2-which", 'D', 2, ['追蹤', '陣列'],
  "Num 有 6 個元素（索引 0 至 5）。以下偽代碼把哪些元素加起來？" + code(STEP2[0]),
  ["只有 Num[1]、Num[3]、Num[5]", "Num[0] 至 Num[5] 全部", "只有 Num[0]、Num[2]、Num[4]", "Num[1] 至 Num[5]"],
  "i 由 1 開始，每次加 2：1、3、5，所以只加單數索引的元素；要加全部元素，應由 0 開始，每次加 1。",
  "Num has 6 elements (indexes 0 to 5). Which elements does the pseudocode below add up?" + code(STEP2[1]),
  ["Only Num[1], Num[3] and Num[5]", "All of Num[0] to Num[5]", "Only Num[0], Num[2] and Num[4]", "Num[1] to Num[5]"],
  "i starts at 1 and goes up by 2: 1, 3, 5, so only odd indexes are added; to add every element, start at 0 and step by 1.", 0)
FLAG = ("fail ← FALSE\n設 i 由 0 至 N - 1 執行\n    如果 M[i] < 50 則\n        fail ← TRUE\n    否則\n        fail ← FALSE\n輸出 fail",
        "fail ← FALSE\nfor i from 0 to N - 1 do\n    if M[i] < 50 then\n        fail ← TRUE\n    else\n        fail ← FALSE\noutput fail")
M("x-di-flag-bug", 'D', 2, ['除錯', '邏輯錯誤'],
  "以下偽代碼應在**任何一個**分數低於 50 時輸出 TRUE。它錯在哪裏？" + code(FLAG[0]),
  ["否則部分會覆寫 fail，結果只由最後一個分數決定", "迴圈多執行了一次", "條件應改為 M[i] <= 50，令剛好 50 分的分數也算不及格", "fail 的初始值應是 TRUE"],
  "找到低於 50 的分數後，下一個及格分數會把 fail 改回 FALSE；所以 fail 只反映最後一個分數。迴圈次數和初始值都沒有問題；「低於 50」本來就不包括 50。",
  "The pseudocode below should output TRUE if **any** mark is below 50. What is wrong?" + code(FLAG[1]),
  ["The else part overwrites fail, so only the last mark decides", "The loop runs one time too many", "The condition should be M[i] <= 50 so that a mark of exactly 50 also fails", "fail should start as TRUE"],
  "After a mark below 50 is found, the next pass mark sets fail back to FALSE, so fail only reflects the last mark. The loop count and the starting value are fine, and 'below 50' rightly excludes 50.", 0)
YN("x-di-flag-bug-out", 'D', 2, ['追蹤', '邏輯錯誤'],
  "M = [62, 45, 70]，N = 3。以下偽代碼輸出 TRUE 還是 FALSE？" + code(FLAG[0]),
  "62：FALSE；45：TRUE；70：又變回 FALSE。所以輸出 FALSE，雖然 45 不及格，這正是邏輯錯誤的後果。",
  "M = [62, 45, 70] and N = 3. Does the pseudocode below output TRUE or FALSE?" + code(FLAG[1]),
  "62: FALSE; 45: TRUE; 70: back to FALSE. So it outputs FALSE even though 45 is below 50, which is exactly the effect of the logic error.", False, tf=True)
M("x-di-flag-fix", 'D', 2, ['除錯'],
  "以下哪一項修改能令上述偽代碼正確（任何分數低於 50 便輸出 TRUE）？" + code(FLAG[0]),
  ["刪去否則部分", "把 < 改為 <=", "把 fail 的初始值改為 TRUE", "把兩個分支的 TRUE 和 FALSE 對調"],
  "刪去否則部分後，fail 一旦變成 TRUE 便不會再被改回；fail 仍由 FALSE 開始，表示「暫時未找到」。",
  "Which change makes the pseudocode below correct (output TRUE if any mark is below 50)?" + code(FLAG[1]),
  ["Delete the else part", "Change < to <=", "Make fail start as TRUE", "Swap TRUE and FALSE in both branches"],
  "Without the else part, once fail becomes TRUE it is never set back; fail still starts as FALSE, meaning 'not found yet'.", 0)
M("x-di-func-benefit", 'D', 1, ['模組化', '子程式'],
  "把搜尋寫成函數 `contains(A, x)`，傳回 TRUE 或 FALSE。以下哪一項是這樣做的好處？",
  ["不用重寫迴圈，便可用於不同的陣列", "函數不再需要迴圈逐項檢查", "搜尋所需的步驟比以前少", "函數內不可能再有邏輯錯誤"],
  "函數可以用不同的引數重複呼叫，也方便獨立測試；但搜尋仍要逐項檢查，步驟不會減少，函數內也仍可能有錯。",
  "The search is rewritten as a function `contains(A, x)` that returns TRUE or FALSE. Which is a benefit of this?",
  ["It works on other arrays without rewriting the loop", "It no longer needs a loop to check the items", "The search now takes fewer steps than before", "It can no longer contain any logic errors"],
  "A function can be called again with different arguments and tested on its own; the search still checks item by item, so it takes no fewer steps, and the function can still have bugs.", 0)
M("x-di-float-input", 'D', 1, ['Python', '輸入'],
  "以下哪一句能把用戶輸入的半徑（例如 `2.5`）讀取為數值？",
  ["r = float(input('Radius: '))", "r = int(input('Radius: '))", "r = input('Radius: ')", "r = input(float('Radius: '))"],
  "input() 傳回字串，要用 float() 轉為實數。int('2.5') 會出現 ValueError；只用 input() 得到的是字串；float('Radius: ') 次序錯了，會出錯。",
  "Which statement reads a radius typed by the user, such as `2.5`, as a number?",
  ["r = float(input('Radius: '))", "r = int(input('Radius: '))", "r = input('Radius: ')", "r = input(float('Radius: '))"],
  "input() returns a string, so float() is needed to make it a real number. int('2.5') raises ValueError; plain input() leaves a string; float('Radius: ') has the order wrong and fails.", 0)
M("x-di-mean-expr", 'D', 1, ['Python', '運算子'],
  "以下哪一句能正確計算 a、b、c 三個數的平均值？",
  ["m = (a + b + c) / 3", "m = a + b + c / 3", "m = (a + b + c) // 3", "m = (a + b + c) % 3"],
  "必須先用括號把三個數加起來再除以 3。沒有括號時只有 c 被除；`//` 會捨去小數；`%` 求的是餘數。",
  "Which statement correctly works out the mean of the three numbers a, b and c?",
  ["m = (a + b + c) / 3", "m = a + b + c / 3", "m = (a + b + c) // 3", "m = (a + b + c) % 3"],
  "The brackets make the three numbers add up before dividing by 3. Without them only c is divided; `//` throws away the fraction; `%` gives the remainder.", 0)
M("x-di-print-sep", 'D', 1, ['Python', '輸出'],
  "`v = 12.5`。`print('Volume is', v, 'cm3')` 的輸出是甚麼？",
  ["Volume is 12.5 cm3", "Volume is12.5cm3", "'Volume is', 12.5, 'cm3'", "Volume is v cm3"],
  "print() 用逗號分隔多個項目時，會在項目之間自動加一個空格，並顯示變數的值，不會顯示引號。",
  "`v = 12.5`. What does `print('Volume is', v, 'cm3')` output?",
  ["Volume is 12.5 cm3", "Volume is12.5cm3", "'Volume is', 12.5, 'cm3'", "Volume is v cm3"],
  "When print() is given several items separated by commas, it puts one space between them, shows the variable's value and prints no quotes.", 0)
F("x-di-list-index", 'D', 1, ['Python', '陣列'],
  "`T = [31, 29, 33, 30, 28]`。`T[3]` 的值是多少？",
  "索引由 0 開始：T[0] = 31、T[1] = 29、T[2] = 33、T[3] = 30。",
  "`T = [31, 29, 33, 30, 28]`. What is `T[3]`?",
  "Indexes start at 0: T[0] = 31, T[1] = 29, T[2] = 33, T[3] = 30.", ['30'])
M("x-di-list-update", 'D', 1, ['Python', '陣列'],
  "`T = [31, 29, 33, 30, 28]`。以下哪一句把 29 改為 27？",
  ["T[1] = 27", "T[2] = 27", "T(1) = 27", "T[29] = 27"],
  "29 是第二項，索引是 1；列表用方括號取項目。T[29] 是以數值當作索引，會出現 IndexError。",
  "`T = [31, 29, 33, 30, 28]`. Which statement changes the 29 to 27?",
  ["T[1] = 27", "T[2] = 27", "T(1) = 27", "T[29] = 27"],
  "29 is the second item, at index 1, and list items are reached with square brackets. T[29] uses the value as an index and gives an IndexError.", 0)
F("x-di-list-slice", 'D', 2, ['Python', '陣列'],
  "`T = [31, 29, 33, 30, 28]`。`T[2:5]` 的結果是甚麼？（以 `[a, b, c]` 的格式作答）",
  "取索引 2、3、4（5 不包括在內）：[33, 30, 28]。",
  "`T = [31, 29, 33, 30, 28]`. What is `T[2:5]`? (Answer in the form `[a, b, c]`.)",
  "Take indexes 2, 3 and 4 (5 is excluded): [33, 30, 28].", ['[33, 30, 28]', '33, 30, 28'])
F("x-di-ride-fee", 'D', 1, ['Python', '選擇', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("h = 150\nif h < 120:\n    fee = 0\nelif h < 150:\n    fee = 15\nelse:\n    fee = 30\nprint(fee)"),
  "150 < 120 不成立；150 < 150 也不成立（不包括等於），所以執行 else，fee = 30。這是測試邊界值的典型例子。",
  "What does the Python code below output?" + code("h = 150\nif h < 120:\n    fee = 0\nelif h < 150:\n    fee = 15\nelse:\n    fee = 30\nprint(fee)"),
  "150 < 120 is false, and 150 < 150 is false too (equal is not less), so else runs and fee = 30: a typical boundary test.", ['30'])
F("x-di-separate-if", 'D', 2, ['Python', '選擇', '除錯'],
  "以下程式把 elif 錯寫成兩個獨立的 if。輸出是甚麼？" + code("h = 100\nfee = 30\nif h < 120:\n    fee = 0\nif h < 150:\n    fee = 15\nprint(fee)"),
  "100 < 120 成立，fee = 0；但第二個 if 仍會檢查，100 < 150 也成立，fee 被改為 15。用 elif 的話，第一個條件成立後便不會再檢查其餘條件。",
  "The code below wrongly uses two separate ifs instead of elif. What does it output?" + code("h = 100\nfee = 30\nif h < 120:\n    fee = 0\nif h < 150:\n    fee = 15\nprint(fee)"),
  "100 < 120 holds, so fee = 0; but the second if is still checked, 100 < 150 holds too, and fee becomes 15. With elif, nothing else is checked once one condition is true.", ['15'])
F("x-di-sum-mult3", 'D', 2, ['Python', '迴圈', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code("nums = [7, 9, 12, 14, 21, 5]\ntotal = 0\nfor i in range(len(nums)):\n    if nums[i] % 3 == 0:\n        total = total + nums[i]\nprint(total)"),
  "`% 3 == 0` 選出 3 的倍數：9、12、21，總和 42。",
  "What does the Python code below output?" + code("nums = [7, 9, 12, 14, 21, 5]\ntotal = 0\nfor i in range(len(nums)):\n    if nums[i] % 3 == 0:\n        total = total + nums[i]\nprint(total)"),
  "`% 3 == 0` picks the multiples of 3: 9, 12 and 21, which add up to 42.", ['42'])
M("x-di-missing-return", 'D', 2, ['Python', '子程式'],
  "以下程式印出 `None`。原因是：" + code("def area(w, h):\n    a = w * h\n\nprint(area(3, 4))"),
  ["函數沒有 return 語句", "引數 3 和 4 應加上引號", "函數必須在呼叫之後才定義", "print() 不能顯示函數的結果"],
  "沒有 return 的函數會傳回 None；應加上 `return a` 或 `return w * h`。函數必須在呼叫之前定義，這裏的次序是正確的。",
  "The code below prints `None`. Why?" + code("def area(w, h):\n    a = w * h\n\nprint(area(3, 4))"),
  ["The function has no return statement", "The arguments 3 and 4 need quotes", "A function must be defined after it is called", "print() cannot show a function's result"],
  "A function with no return gives back None; add `return a` or `return w * h`. A function must be defined before it is called, and here the order is right.", 0)
M("x-di-fix-once", 'D', 1, ['模組化', '子程式'],
  "程式在五個地方呼叫函數 `perimeter()`，而不是把公式複製五次。如果公式有錯，需要在多少處修正？",
  ["1 處", "5 處", "6 處"],
  "公式只寫在函數內一次，修正函數後五個呼叫自動使用新公式。這是使用函數的主要好處之一：易於維護。",
  "A program calls the function `perimeter()` in five places instead of copying the formula five times. If the formula has a mistake, in how many places must it be fixed?",
  ["1", "5", "6"],
  "The formula lives once inside the function, so fixing it there fixes all five calls. That ease of maintenance is a main reason for using functions.", 0)
F("x-di-find-first", 'D', 3, ['Python', '搜尋', '子程式'],
  "以下 Python 程式的輸出是甚麼？" + code("def find(nums, target):\n    for i in range(len(nums)):\n        if nums[i] == target:\n            return i\n    return -1\n\nprint(find([4, 7, 4, 7], 7) + find([4, 7], 5))"),
  "return 一執行便離開函數，所以第一次呼叫傳回第一個 7 的索引 1；第二次找不到 5，迴圈完結後傳回 -1。1 + (−1) = 0。",
  "What does the Python code below output?" + code("def find(nums, target):\n    for i in range(len(nums)):\n        if nums[i] == target:\n            return i\n    return -1\n\nprint(find([4, 7, 4, 7], 7) + find([4, 7], 5))"),
  "return leaves the function at once, so the first call gives the index of the first 7, which is 1; the second call never finds 5 and returns -1 after the loop. 1 + (−1) = 0.", ['0'])
ALLEQ = "def all_equal(a):\n    for i in range(len(a)):\n        if a[i] != a[i + 1]:\n            return False\n    return True"
M("x-di-all-equal-error", 'D', 3, ['錯誤類型', 'Python'],
  "呼叫 `all_equal([4, 4, 4])` 時會發生甚麼事？" + code(ALLEQ),
  ["出現 IndexError 而停止", "傳回 True", "傳回 False", "出現 SyntaxError 而停止"],
  "i = 0、1 時都相等；i = 2 時要讀取 a[3]，但列表只有索引 0 至 2，出現 IndexError（執行時錯誤）。若列表中有不相等的項目，函數可能在出錯前已傳回 False，所以這個錯誤不一定每次出現。",
  "What happens when `all_equal([4, 4, 4])` is called?" + code(ALLEQ),
  ["It stops with an IndexError", "It returns True", "It returns False", "It stops with a SyntaxError"],
  "At i = 0 and 1 the items match; at i = 2 it reads a[3], but the list only has indexes 0 to 2: an IndexError (run-time error). With unequal items it may return False before reaching the end, so the bug does not show every time.", 0)
M("x-di-all-equal-fix", 'D', 3, ['除錯', 'Python'],
  "以下函數的第 2 行應改為哪一句，才能修正錯誤並正確檢查所有相鄰的項目？" + code(ALLEQ),
  ["for i in range(len(a) - 1):", "for i in range(len(a) + 1):", "for i in range(1, len(a)):", "for i in range(len(a) - 2):"],
  "n 個項目只有 n − 1 對相鄰項目，所以 i 只能到 len(a) − 2。range(1, len(a)) 仍會讀取 a[len(a)]；len(a) − 2 會漏掉最後一對，例如 [4, 4, 5] 會錯誤地傳回 True。",
  "Which replacement for line 2 of the function below fixes the error and still checks every adjacent pair?" + code(ALLEQ),
  ["for i in range(len(a) - 1):", "for i in range(len(a) + 1):", "for i in range(1, len(a)):", "for i in range(len(a) - 2):"],
  "n items have n − 1 adjacent pairs, so i must stop at len(a) − 2. range(1, len(a)) still reads a[len(a)]; len(a) − 2 skips the last pair, so [4, 4, 5] would wrongly return True.", 0)
M("x-di-ticket-year", 'D', 1, ['Python', '字串'],
  "`ticket = 'BUS7-2026-OCT'`。以下哪一個切片得出 `'2026'`？",
  ["ticket[5:9]", "ticket[4:8]", "ticket[5:8]", "ticket[6:10]"],
  "B、U、S、7 在索引 0 至 3，'-' 在 4，2026 在索引 5 至 8；切片的結束索引要多 1，所以是 [5:9]。",
  "`ticket = 'BUS7-2026-OCT'`. Which slice gives `'2026'`?",
  ["ticket[5:9]", "ticket[4:8]", "ticket[5:8]", "ticket[6:10]"],
  "B, U, S, 7 are at indexes 0 to 3 and '-' at 4, so 2026 sits at indexes 5 to 8; the end index is one past the last, giving [5:9].", 0)
F("x-di-ticket-neg", 'D', 2, ['Python', '字串'],
  "`ticket = 'BUS7-2026-OCT'`。`ticket[-3:]` 的值是甚麼？",
  "負索引由尾數起：-3 是倒數第 3 個字元 O，省略結束索引便一直取到字串末端，所以是 'OCT'。",
  "`ticket = 'BUS7-2026-OCT'`. What is `ticket[-3:]`?",
  "Negative indexes count from the end: -3 is the third character from the end, O, and leaving out the end index runs to the end of the string, giving 'OCT'.", ['OCT'])
YN("x-di-palindrome", 'D', 1, ['Python', '字串'],
  "以下 Python 程式會印出 True 還是 False？" + code("w = 'level'\nprint(w == w[::-1])"),
  "`w[::-1]` 把字串反轉，'level' 反轉後仍是 'level'，所以是 True。這是檢查回文的常用寫法。",
  "Does the Python code below print True or False?" + code("w = 'level'\nprint(w == w[::-1])"),
  "`w[::-1]` reverses the string, and 'level' reversed is still 'level', so True. This is a common palindrome check.", True, tf=True)
F("x-di-bits-bytes", 'D', 2, ['數據表示', '資源使用'],
  "10 000 個「是 / 否」旗標，每個以 1 個位元儲存。共需要多少個位元組（byte）？",
  "10 000 個位元 ÷ 每位元組 8 位元 = 1250 位元組。",
  "10 000 yes/no flags are stored as 1 bit each. How many bytes are needed in total?",
  "10 000 bits ÷ 8 bits per byte = 1250 bytes.", ['1250'])
M("x-di-text-flags", 'D', 2, ['資源使用'],
  "方法 P 把每個旗標存成文字 \"True\" 或 \"False\"（每個字元 1 位元組）；方法 Q 每個旗標只用 1 個位元。為甚麼 P 需要多得多的空間？",
  ["每個旗標要 4 至 5 位元組，而不是 1 位元", "P 把每個旗標以文字和位元各存一次", "Q 會壓縮數據，P 則不能", "每個字元在記憶體中要佔 8 位元組"],
  "\"True\" 有 4 個字元、\"False\" 有 5 個，即每個旗標 32 至 40 位元，而 Q 只用 1 位元，相差三十多倍。Q 並沒有壓縮，只是用了更合適的表示方法；每個字元是 1 位元組，不是 8 位元組。",
  "Method P stores each flag as the text \"True\" or \"False\" (1 byte per character); method Q uses 1 bit per flag. Why does P need so much more space?",
  ["Each flag takes 4 to 5 bytes rather than 1 bit", "P stores each flag twice, as text and as a bit", "Q compresses its data and P cannot", "Each character takes 8 bytes in memory"],
  "\"True\" has 4 characters and \"False\" 5, so 32 to 40 bits per flag against Q's 1 bit, over thirty times more. Q does not compress anything, it just uses a better representation; a character is 1 byte, not 8.", 0)

# ---------------------------------------------------------------- integrated long questions
BIKE_RULE = ("單車租用收費：首 30 分鐘 $5；之後每 15 分鐘（不足 15 分鐘亦作 15 分鐘計）$3；每日收費上限 $40；會員只付八折。",
             "Bike hire fees: first 30 minutes $5; then $3 for each further 15 minutes or part of 15 minutes; daily cap $40; members pay 80%.")
BIKE_CODE = ("輸入 m, member\n如果 m <= 30 則\n    fee ← 5\n否則\n    blocks ← ceiling((m - 30) / 15)\n    fee ← 5 + blocks * 3\n如果 fee > 40 則\n    fee ← 40\n如果 member = TRUE 則\n    fee ← fee * 0.8\n輸出 fee",
             "input m, member\nif m <= 30 then\n    fee ← 5\nelse\n    blocks ← ceiling((m - 30) / 15)\n    fee ← 5 + blocks * 3\nif fee > 40 then\n    fee ← 40\nif member = TRUE then\n    fee ← fee * 0.8\noutput fee")
M("x-di-bike-input", 'D', 1, ['輸入處理輸出'],
  BIKE_RULE[0] + "計算收費的程式中，以下哪一項是**輸入**？",
  ["租用的分鐘數和是否會員", "螢幕上顯示的最終收費", "套用 $40 的每日上限", "每 15 分鐘 $3 的收費"],
  "每次租用都不同、要由用戶或系統提供的數據才是輸入；最終收費是輸出，套用上限是處理，$3 是程式內固定的常數。",
  BIKE_RULE[1] + " In a program that works out the fee, which of these is an **input**?",
  ["The minutes rented and member status", "The final fee shown on screen", "Applying the $40 daily cap", "The $3 charge per 15 minutes"],
  "Inputs are the data that change with each hire and must be supplied; the final fee is output, applying the cap is processing, and $3 is a fixed constant in the program.", 0)
M("x-di-bike-blocks", 'D', 3, ['算法', '運算子'],
  BIKE_RULE[0] + "租用 m 分鐘（m > 30）時，以下哪一個運算式能計算額外的 15 分鐘時段數目（不足一段亦作一段計）？",
  ["math.ceil((m - 30) / 15)", "(m - 30) // 15", "(m - 30) % 15", "math.ceil(m / 15)"],
  "要先減去首 30 分鐘，再除以 15 並向上取整。`//` 向下取整，會漏收不足一段的時間；`%` 是餘數；`m / 15` 沒有減去首 30 分鐘。",
  BIKE_RULE[1] + " For m minutes (m > 30), which expression gives the number of extra 15-minute blocks, counting any part block as a whole one?",
  ["math.ceil((m - 30) / 15)", "(m - 30) // 15", "(m - 30) % 15", "math.ceil(m / 15)"],
  "Take off the first 30 minutes, divide by 15 and round up. `//` rounds down, missing a part block; `%` is the remainder; `m / 15` forgets to remove the first 30 minutes.", 0)
M("x-di-bike-cap", 'D', 2, ['算法', '選擇'],
  BIKE_RULE[0] + "以下哪一句正確套用 $40 的每日上限？",
  ["如果 fee > 40 則 fee ← 40", "如果 fee < 40 則 fee ← 40", "如果 fee > 40 則 fee ← fee - 40", "當 fee > 40 執行 fee ← fee - 40"],
  "收費超過 40 便定為 40。第二項會把便宜的收費提高到 40；第三、四項是減去 40，例如 $44 會變成 $4。",
  BIKE_RULE[1] + " Which line applies the $40 daily cap correctly?",
  ["if fee > 40 then fee ← 40", "if fee < 40 then fee ← 40", "if fee > 40 then fee ← fee - 40", "while fee > 40 do fee ← fee - 40"],
  "A fee above 40 is set to 40. The second raises cheap fees up to 40; the third and fourth subtract 40, so $44 would become $4.", 0)
F("x-di-bike-dry", 'D', 3, ['追蹤', '算法'],
  "以下偽代碼計算單車租用收費。輸入 m = 80、member = TRUE 時，輸出是甚麼？" + code(BIKE_CODE[0]),
  "80 > 30：blocks = ceiling(50 / 15) = ceiling(3.33…) = 4；fee = 5 + 4 × 3 = 17；17 不超過 40；會員 17 × 0.8 = 13.6。",
  "The pseudocode below works out a bike hire fee. With inputs m = 80 and member = TRUE, what is the output?" + code(BIKE_CODE[1]),
  "80 > 30: blocks = ceiling(50 / 15) = ceiling(3.33…) = 4; fee = 5 + 4 × 3 = 17; 17 is not over 40; member: 17 × 0.8 = 13.6.", ['13.6'])
M("x-di-bike-free", 'D', 2, ['算法', '選擇'],
  "單車店決定租用 10 分鐘或以下免費。以下偽代碼應如何修改？" + code(BIKE_CODE[0]),
  ["最先檢查 m <= 10，是則 fee ← 0，否則才執行原有步驟", "在會員折扣之後加上 fee ← 0", "把上限檢查中的 40 改為 0", "把第一條規則的 fee ← 5 改為 fee ← 0，令短時間租用免費"],
  "新規則只適用於 m ≤ 10，要最先檢查並跳過其餘計算。最後才設 fee ← 0 或把上限改為 0，會令所有租用都免費；改第一條規則則會令 30 分鐘內全部免費。",
  "The shop decides that hires of 10 minutes or less are free. How should the pseudocode below change?" + code(BIKE_CODE[1]),
  ["First test m <= 10: if so fee ← 0, else run the old steps", "Add fee ← 0 after the member discount", "Change the 40 in the cap check to 0", "Change fee ← 5 in the first rule to fee ← 0, so short hires cost nothing"],
  "The new rule applies only when m ≤ 10, so check it first and skip the rest. Setting fee ← 0 at the end or capping at 0 makes every hire free; changing the first rule makes all hires up to 30 minutes free.", 0)
RAIN = "rain = [12.5, 0.0, 10.0, 33.0, 8.5, 26.0]\n"
F("x-di-rain-avg", 'D', 1, ['Python', '迴圈', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code(RAIN + "total = 0\nfor r in rain:\n    total = total + r\nprint(total / len(rain))"),
  "總和 12.5 + 0.0 + 10.0 + 33.0 + 8.5 + 26.0 = 90.0，共 6 日，90.0 ÷ 6 = 15.0。",
  "What does the Python code below output?" + code(RAIN + "total = 0\nfor r in rain:\n    total = total + r\nprint(total / len(rain))"),
  "The total is 12.5 + 0.0 + 10.0 + 33.0 + 8.5 + 26.0 = 90.0 over 6 days: 90.0 ÷ 6 = 15.0.", ['15.0', '15'])
M("x-di-rain-max-blank", 'D', 2, ['Python', '算法'],
  "以下程式要找出最高的雨量。空格應填甚麼？" + code(RAIN + "max_r = rain[0]\nfor i in range(len(rain)):\n    if rain[i] > ____:\n        max_r = rain[i]"),
  ["max_r", "rain[0]", "rain[i - 1]", "i"],
  "要與「目前為止的最大值」比較。與 rain[0] 比較只會找到最後一個比第一日多的數；與 rain[i - 1] 比較只看前一日；i 是索引，不是雨量。",
  "The code below should find the highest rainfall. What fills the blank?" + code(RAIN + "max_r = rain[0]\nfor i in range(len(rain)):\n    if rain[i] > ____:\n        max_r = rain[i]"),
  ["max_r", "rain[0]", "rain[i - 1]", "i"],
  "Compare with the largest value so far. Comparing with rain[0] just finds the last value above day 1; rain[i - 1] only looks at the day before; i is an index, not a rainfall.", 0)
F("x-di-rain-count", 'D', 2, ['Python', '迴圈', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code(RAIN + "count = 0\nfor i in range(len(rain)):\n    if rain[i] > 10.0:\n        count += 1\nprint(count)"),
  "大於 10.0 的有 12.5、33.0、26.0，共 3 個；10.0 本身不大於 10.0，不計算在內。",
  "What does the Python code below output?" + code(RAIN + "count = 0\nfor i in range(len(rain)):\n    if rain[i] > 10.0:\n        count += 1\nprint(count)"),
  "12.5, 33.0 and 26.0 are above 10.0, which makes 3; 10.0 itself is not greater than 10.0, so it does not count.", ['3'])
YN("x-di-max-negative", 'D', 2, ['算法', '除錯'],
  "山頂在冬天三日的最低氣溫是 [-3.5, -1.0, -6.2]。程式以 `top = 0` 開始，遇到較大的數便更新 top。它會印出 -1.0 作為最高值嗎？",
  "不會。所有數都小於 0，沒有一個能令 top 更新，程式印出 0，而 0 並不在數據中。應以列表的第一項作初始值。",
  "Winter minimum temperatures on a mountain on three days were [-3.5, -1.0, -6.2]. A program starts with `top = 0` and updates top whenever it meets a larger value. Will it print -1.0 as the highest?",
  "No. Every value is below 0, so none ever updates top, and the program prints 0, which is not even in the data. Start with the first item of the list instead.", False)
M("x-di-count-type", 'D', 1, ['數據類型'],
  "在雨量程式中，以下哪一個變數最適合用**整數**而不是實數？",
  ["雨量超過 10 毫米的日數", "平均雨量", "每日的雨量讀數", "最高的雨量讀數"],
  "日數是點算出來的完整數目，用整數；雨量讀數、最高值和平均值都可能有小數，要用實數。",
  "In the rainfall program, which variable is best stored as an **integer** rather than a real?",
  ["The number of days above 10 mm", "The average rainfall", "Each day's rainfall reading", "The highest rainfall reading"],
  "A number of days is a whole count, so an integer; the readings, the highest and the average can all have decimals, so they are reals.", 0)
REG = "def check(uid, age_text):\n    try:\n        age = int(age_text)\n    except ValueError:\n        return 'E1'\n    if not 13 <= age <= 99:\n        return 'E2'\n    if not 4 <= len(uid) <= 10:\n        return 'E3'\n    return 'OK'\n\n"
F("x-di-reg-e3", 'D', 3, ['Python', '數據驗證', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code(REG + "print(check('kit', '15'))"),
  "'15' 可轉為整數 15，在 13 至 99 之內；但 'kit' 只有 3 個字元，少於 4，所以傳回 E3。",
  "What does the Python code below output?" + code(REG + "print(check('kit', '15'))"),
  "'15' converts to 15, which is within 13 to 99; but 'kit' has only 3 characters, fewer than 4, so it returns E3.", ['E3'])
F("x-di-reg-e1", 'D', 3, ['Python', '錯誤處理', '追蹤'],
  "以下 Python 程式的輸出是甚麼？" + code(REG + "print(check('lee88', '9.5'))"),
  "int('9.5') 引發 ValueError，except 立即傳回 E1，其後的範圍和長度檢查都不會執行。",
  "What does the Python code below output?" + code(REG + "print(check('lee88', '9.5'))"),
  "int('9.5') raises ValueError, so except returns E1 at once and the range and length checks never run.", ['E1'])
M("x-di-reg-boundary", 'D', 1, ['測試', '邊界值'],
  "年齡必須是 13 至 99。測試值 99 屬於哪一類？",
  ["邊界數據", "正常數據", "超出範圍的無效數據", "錯誤類型的數據"],
  "99 是有效範圍的上限，屬邊界數據；100 才是超出範圍的無效數據，'thirteen' 是錯誤類型的數據。",
  "Age must be 13 to 99. Which category does the test value 99 belong to?",
  ["Boundary data", "Normal data", "Invalid (out-of-range) data", "Wrong-type data"],
  "99 is the top of the valid range, so it is boundary data; 100 would be out-of-range invalid data, and 'thirteen' wrong-type data.", 0)
M("x-di-reg-type", 'D', 1, ['測試'],
  "年齡必須是 13 至 99 的整數。以下哪一個測試值用來測試「錯誤類型」？",
  ["thirteen", "100", "12", "-5"],
  "'thirteen' 不是數字，int() 會失敗，測試程式能否處理錯誤類型；100、12、-5 雖然無效，但都是整數，屬超出範圍。",
  "Age must be a whole number from 13 to 99. Which test value checks the 'wrong type' category?",
  ["thirteen", "100", "12", "-5"],
  "'thirteen' is not a number, so int() fails, testing how the program copes with the wrong type; 100, 12 and -5 are invalid but still whole numbers, so they are out-of-range tests.", 0)
F("x-di-or-accepts", 'D', 2, ['布林邏輯', '數據驗證'],
  "`if len(p) > 8 or len(p) < 16:` 本來只想接受 9 至 15 個字元的密碼。長度為 5、11、25 的密碼中，有多少個會被接受？",
  "5 < 16 成立；11 兩邊都成立；25 > 8 成立。用 or 時任何長度都至少符合一邊，三個都被接受。應改用 and。",
  "`if len(p) > 8 or len(p) < 16:` was meant to accept only passwords of 9 to 15 characters. Of passwords with lengths 5, 11 and 25, how many are accepted?",
  "5 < 16 holds; 11 satisfies both; 25 > 8 holds. With or, every length satisfies at least one side, so all three are accepted. It should use and.", ['3'])
M("x-di-or-error-type", 'D', 1, ['錯誤類型'],
  "`if len(p) > 8 or len(p) < 16:` 本應只接受 9 至 15 個字元。程式能執行，但幾乎接受任何密碼。這屬於：",
  ["邏輯錯誤", "語法錯誤", "執行時錯誤"],
  "語法正確，執行時也沒有停止，只是條件的邏輯（or 應為 and）令結果錯誤，所以是邏輯錯誤。",
  "`if len(p) > 8 or len(p) < 16:` should accept only 9 to 15 characters. The program runs, but accepts almost any password. This is a:",
  ["logic error", "syntax error", "run-time error"],
  "The syntax is fine and nothing crashes; only the logic of the condition (or instead of and) is wrong, so it is a logic error.", 0)


if __name__ == '__main__':
    ids = [q['id'] for q in Q]
    assert len(ids) == len(set(ids)), 'duplicate ids'
    for q in Q:
        assert q['id'][:5] in ('x-d5-', 'x-d6-', 'x-d7-', 'x-d8-', 'x-di-'), q['id']
        if q['k'] == 'm':
            assert len(q['zh']['o']) == len(q['en']['o']) and 0 <= q['a'] < len(q['zh']['o']), q['id']
        else:
            assert q['a'] and all(isinstance(a, str) for a in q['a']), q['id']
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'questions-extra3-d2.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump({'source': 'Cinderwatch workbook-aligned questions (original HKDSE ICT-style practice, written for this game)', 'count': len(Q), 'questions': Q}, f, ensure_ascii=False, indent=1)
    print('wrote', len(Q), 'questions to', out)
