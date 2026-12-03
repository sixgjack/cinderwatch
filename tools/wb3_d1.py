#!/usr/bin/env python3
"""Workbook-aligned questions for Cinderwatch, Compulsory Part D, chapters 1-4 (slice d1).

Every question here is ORIGINAL: written for this game in our own words, with our own scenarios,
numbers, data, algorithms, option sets and diagrams. A set of HKDSE ICT workbook chapters was used
only as a coverage checklist (one game question per exercise item, testing the same concept or skill
at a similar level); no stem, option, passage, scenario, table, code or figure was copied, translated
or traced from it. Every figure is our own inline SVG drawn for this game.

Writes data/questions-extra3-d1.json in the same shape as data/questions-extra2.json.
Ids: x-d1-... (chapter 1) to x-d4-... (chapter 4), topic t = 'D'.

Kinds: 'm' multiple choice (a = index), 'f' fill in (a = accepted answers),
'm' with yn: True = yes/no or TRUE/FALSE question shown as two big buttons.
Optional figures: fig= (language-neutral labels) or zfig=/efig= (translated labels).
"""
import hashlib, json, os

Q = []
T = 'D'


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


def MF(id, t, d, tags, zs, zo, zx, es, eo, ex, a, fig=None, zfig=None, efig=None):
    # Multiple choice whose options must stay in the order given (e.g. "(1) only", "(1) and (2) only" ...).
    Q.append(_figs({'id': id, 't': t, 'd': d, 'k': 'm', 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': a}, fig, zfig, efig))


def F(id, t, d, tags, zs, zx, es, ex, a, fig=None, zfig=None, efig=None):
    Q.append(_figs({'id': id, 't': t, 'd': d, 'k': 'f', 'tags': tags, 'zh': {'s': zs, 'x': zx}, 'en': {'s': es, 'x': ex}, 'a': a}, fig, zfig, efig))


def YN(id, t, d, tags, zs, zx, es, ex, yes, tf=False, fig=None, zfig=None, efig=None):
    zo, eo = (['TRUE', 'FALSE'], ['TRUE', 'FALSE']) if tf else (['是', '否'], ['Yes', 'No'])
    Q.append(_figs({'id': id, 't': t, 'd': d, 'k': 'm', 'yn': True, 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': 0 if yes else 1}, fig, zfig, efig))


def code(s):
    return '\n\n```text\n' + s.strip('\n') + '\n```'


# ---------------------------------------------------------------- SVG helpers (our own drawings)
FILL = '#1d2130'
SVG0 = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif" font-size="14">'


def svg(w, h, body):
    return (SVG0 % (w, h)) + ''.join(body) + '</svg>'


def txt(x, y, s, anchor='middle', size=14, fill='currentColor', bold=False):
    s = s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    b = ' font-weight="bold"' if bold else ''
    return '<text x="%g" y="%g" text-anchor="%s" font-size="%d" fill="%s"%s>%s</text>' % (x, y, anchor, size, fill, b, s)


def term(cx, cy, w, h, label, color='#8fd46a'):
    return ('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" stroke="%s" stroke-width="2"/>' % (cx - w / 2, cy - h / 2, w, h, h / 2, FILL, color)
            + txt(cx, cy + 5, label))


def proc(cx, cy, w, h, label, color='currentColor'):
    return ('<rect x="%g" y="%g" width="%g" height="%g" fill="%s" stroke="%s" stroke-width="2"/>' % (cx - w / 2, cy - h / 2, w, h, FILL, color)
            + txt(cx, cy + 5, label))


def io(cx, cy, w, h, label, color='#6fb3ff'):
    k = 12
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    return ('<polygon points="%g,%g %g,%g %g,%g %g,%g" fill="%s" stroke="%s" stroke-width="2"/>' % (x0 + k, y0, x1 + k, y0, x1 - k, y1, x0 - k, y1, FILL, color)
            + txt(cx, cy + 5, label))


def dec(cx, cy, w, h, label, color='#e8b04a'):
    return ('<polygon points="%g,%g %g,%g %g,%g %g,%g" fill="%s" stroke="%s" stroke-width="2"/>' % (cx, cy - h / 2, cx + w / 2, cy, cx, cy + h / 2, cx - w / 2, cy, FILL, color)
            + txt(cx, cy + 5, label))


def head(x, y, d):
    # small filled triangle with its tip at (x, y) pointing in direction d (down/up/left/right)
    s = 6
    pts = {'down': (x - s, y - 2 * s, x + s, y - 2 * s), 'up': (x - s, y + 2 * s, x + s, y + 2 * s),
           'right': (x - 2 * s, y - s, x - 2 * s, y + s), 'left': (x + 2 * s, y - s, x + 2 * s, y + s)}[d]
    return '<polygon points="%g,%g %g,%g %g,%g" fill="currentColor"/>' % (x, y, pts[0], pts[1], pts[2], pts[3])


def arrow(pts, label=None, lx=None, ly=None, anchor='start'):
    # polyline through pts with an arrow head at the last point
    p = ' '.join('%g,%g' % xy for xy in pts)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    d = 'down' if y2 > y1 else 'up' if y2 < y1 else 'right' if x2 > x1 else 'left'
    out = '<polyline points="%s" fill="none" stroke="currentColor" stroke-width="2"/>' % p + head(x2, y2, d)
    if label: out += txt(lx, ly, label, anchor=anchor, size=13)
    return out


def line(pts):
    return '<polyline points="%s" fill="none" stroke="currentColor" stroke-width="2"/>' % ' '.join('%g,%g' % xy for xy in pts)


# ================================================================ D  Computational thinking and programming
# ---------------------------------------------------------------- Chapter 1: problem formulation and analysis
# MCQ 1: problem scope with People / Location / Time
M("x-d1-scope-plt", T, 2, ['問題範圍'], "某商場的停車場付款機經常出問題。以人物、地點和時間三個要素衡量，以下哪一句對問題範圍的描述最清楚？",
  ["週末晚上 7 時至 10 時，B2 停車場的訪客無法用八達通付款", "訪客無法用八達通付款，因為 B2 付款機的網絡卡壞了", "B2 停車場的付款機在週末晚上 7 時至 10 時經常失靈", "今年有很多訪客向商場投訴停車場的付款問題"],
  "好的範圍要說明誰（訪客）、在哪裏（B2 停車場）和何時（週末晚上）出問題。第二項只是猜測原因，第三項沒有說受影響的是誰，第四項太含糊。",
  "A shopping mall's car-park pay stations keep failing. Judged by the three elements People, Location and Time, which description of the problem scope is clearest?",
  ["Visitors at the B2 car park cannot pay by Octopus from 7 to 10 pm at weekends", "Visitors cannot pay by Octopus because a B2 pay station's network card is faulty", "The pay stations at the B2 car park keep failing from 7 to 10 pm at weekends", "Many visitors have complained to the mall about car-park payments this year"],
  "A good scope says who (visitors), where (B2 car park) and when (weekend evenings). The second option only guesses a cause, the third does not say who is affected, and the fourth is vague.", 0)
# MCQ 2: identifying the inputs a user must give
MF("x-d1-inputs-cinema", T, 2, ['問題分析', '輸入'], "一個戲院應用程式按用戶的位置，列出附近戲院某套電影的場次。用戶主要須輸入以下哪些資料？\n\n(1) 想看的電影名稱\n(2) 用戶現在的位置\n(3) 該電影的片長\n(4) 各影院的座位數目",
   ["只有 (1)", "只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (1)、(2) 和 (4)"],
   "找附近場次只需知道看哪套電影和用戶在哪裏；片長和座位數目是系統本身已有的數據，不用用戶輸入。",
   "A cinema app lists the showtimes of a film at cinemas near the user. Which data must the user mainly enter?\n\n(1) The title of the film they want to see\n(2) Their current location\n(3) The film's running time\n(4) The number of seats in each cinema",
   ["(1) only", "(1) and (2) only", "(1) and (3) only", "(1), (2) and (4) only"],
   "Nearby showtimes need only which film and where the user is; the running time and seat numbers are data the system already holds, not user input.", 1)
# MCQ 3: which step is data analysis
M("x-d1-data-analysis", T, 1, ['問題分析', '數據分析'], "一位學生做「校園用水量」專題研習。以下哪一個步驟屬於**數據分析**？",
  ["用試算表計算每日平均用水量，並找出用水最多的一週", "一個月內每個上課日早上 8 時讀取學校水錶的讀數", "設計問卷，調查同學每天添水的次數", "把水錶讀數輸入試算表，並檢查有沒有打錯"],
  "數據分析是處理已收集的數據以找出結果（平均值、最高的一週）。讀水錶和設計問卷屬數據收集，輸入並檢查讀數屬數據輸入和核實。",
  "A student does a project on water use at school. Which step is **data analysis**?",
  ["Using a spreadsheet to find the average daily use and the peak week", "Reading the school's water meter at 8 am every school day for a month", "Designing a questionnaire on how often classmates refill bottles", "Typing the meter readings into a spreadsheet and checking for typos"],
  "Analysis processes data already collected to find results (an average, the peak week). Reading the meter and designing a questionnaire are data collection; typing and checking readings are data entry and verification.", 0)
# MCQ 4: IPO - the process of a simple converter needs no decision
YN("x-d1-ipo-no-decision", T, 2, ['輸入處理輸出'], "一個程式把攝氏溫度轉換為華氏溫度：輸入 C；處理：F ← C × 9 ÷ 5 + 32；輸出 F。這個程式的**處理**部分必須用到選擇（如果…則）結構才能運作嗎？",
   "處理只是一條公式，按次序執行便可，屬順序結構，不需要判斷。輸入是用戶提供的數據，輸出是想得到的結果。",
   "A program converts Celsius to Fahrenheit: input C; process: F ← C × 9 ÷ 5 + 32; output F. Does the **process** need a selection (if…then) structure to work?",
   "The process is a single formula carried out in order, a sequence structure, so no decision is needed. The input is the data the user gives and the output is the result wanted.", False)
# MCQ 5: boundary test data for a one-sided condition
M("x-d1-test-bonus", T, 2, ['測試數據', '邊界'], "一個遊戲的規則是：如果（分數 ≥ 500）則開啟獎勵關卡。要測試這條規則，以下哪一組分數作測試數據最好？",
  ["499、500、501", "500、501、502", "300、400、600", "450、550、650"],
  "邊界值 500 及其兩旁的 499 和 501 最能檢查 ≥ 有沒有誤寫成 >。500、501、502 沒有測試不應開啟的一方；其餘兩組沒有測試 500 本身。",
  "A game's rule is: if (score ≥ 500) then unlock the bonus level. Which scores would make the best test data for this rule?",
  ["499, 500, 501", "500, 501, 502", "300, 400, 600", "450, 550, 650"],
  "The boundary 500 and its neighbours 499 and 501 best show whether ≥ was mistyped as >. 500, 501, 502 never tests the side that should stay locked; the other two sets never test 500 itself.", 0)
# MCQ 6: purpose of a linear search
M("x-d1-purpose-search", T, 1, ['算法', '線性搜尋'], "一個算法把用戶輸入的電話號碼，由第一個開始與通訊錄陣列中的號碼逐一比較，直至找到相同的號碼為止。這個算法的主要目的是：",
  ["找出該號碼在陣列中的位置", "把號碼由小至大排列", "數算陣列中共有多少個號碼", "找出陣列中最大的號碼"],
  "逐一比較直至找到目標，就是線性搜尋，目的是找出目標的位置；它不會排序，也不是在數數或找最大值。",
  "An algorithm compares a phone number the user enters with each number in a contacts array, starting from the first, until it finds the same number. Its main purpose is to:",
  ["find where that number is in the array", "sort the numbers into ascending order", "count how many numbers the array holds", "pick out the highest number in the array"],
  "Comparing item by item until the target is found is a linear search, which finds the target's position; it does not sort, count or look for a maximum.", 0)
# MCQ 7: first step = define the problem
M("x-d1-first-step", T, 1, ['問題範圍', '解決問題'], "學校的網上功課平台經常把學生登出。資訊科技組獲邀處理，他們應**首先**做甚麼？",
  ["界定問題：哪些用戶、在哪裏、在甚麼時候被登出", "更換伺服器，因為登出問題通常是硬件老化", "重寫登入模組，並用邊界數據測試", "先為新的登入流程繪畫流程圖"],
  "動手之前，應先弄清楚出了甚麼問題、影響誰、在哪裏和何時發生；未弄清楚便換硬件、重寫或設計，可能白費工夫。",
  "A school's online homework platform keeps logging students out. The IT team is asked to fix it. What should they do **first**?",
  ["Define the problem: who is logged out, where and when", "Replace the server, as log-outs usually mean old hardware", "Rewrite the login module and test it with boundary data", "Draw a flowchart of the new login process"],
  "Problem solving starts by pinning down what is wrong, who it affects, where and when; replacing hardware, rewriting or designing before that may be wasted effort.", 0)
# MCQ 8: systematic testing - after valid data, test invalid data
M("x-d1-test-next", T, 1, ['測試數據'], "程式員用一些正常、有效的數值測試了一個「公里轉英里」程式，結果正確。有系統的測試下一步應是：",
  ["用無效的數據測試，例如字母或負數", "撰寫用戶手冊，因為有效數據的結果正確", "繪畫最終流程圖，記錄已測試的程式", "再次輸入同一組有效數值，確保仍然正確"],
  "完整的測試除了有效數據，還要包括無效（異常）數據，確保程式能偵測並拒絕不合理的輸入；只測有效數據並不足夠。",
  "A programmer tested a 'km to miles' program with some normal, valid values and the results were correct. The next step in systematic testing is to:",
  ["test it with invalid data, such as letters or negative numbers", "write the user guide, since the valid results were correct", "draw the final flowchart to record the tested program", "re-enter the same valid values to check they still pass"],
  "Thorough testing covers invalid (abnormal) data as well as valid data, to make sure the program detects and rejects unreasonable input; valid data alone is not enough.", 0)
# MCQ 9: behaviour exactly at a boundary
M("x-d1-boundary-exact", T, 1, ['選擇', '邊界'], "一個存貨系統的規則是：如果 存貨 < 10 則輸出「補貨」，否則輸出「足夠」。當存貨**剛好是 10** 時，輸出是甚麼？",
  ["足夠", "補貨", "沒有輸出", "「補貨」和「足夠」"],
  "10 < 10 不成立，所以執行「否則」部分，輸出「足夠」。「如果…否則」每次只會執行其中一邊。",
  "A stock system's rule is: if stock < 10 then output 'Reorder', otherwise output 'Enough'. What is output when the stock is **exactly 10**?",
  ["Enough", "Reorder", "Nothing", "Both 'Reorder' and 'Enough'"],
  "10 < 10 is false, so the 'otherwise' branch runs and outputs 'Enough'. An if…otherwise runs exactly one of its two branches.", 0)
# MCQ 10: boundary test data for a range
M("x-d1-test-length", T, 2, ['測試數據', '邊界'], "學校攝影比賽的標籤（hashtag）必須有 4 至 12 個字元（包括 4 和 12）。以下哪一組標籤**長度**最適合測試這個規則的邊界？",
  ["3、4、12、13", "4、5、11、12", "3、8、13", "1、8、16"],
  "邊界測試要包括兩端剛好有效的值（4、12）和剛好無效的值（3、13）。4、5、11、12 欠缺無效的一方；3、8、13 沒有測試 4 和 12 本身。",
  "A hashtag for the school photo contest must be 4 to 12 characters long (4 and 12 included). Which set of hashtag **lengths** best tests the boundaries of this rule?",
  ["3, 4, 12, 13", "4, 5, 11, 12", "3, 8, 13", "1, 8, 16"],
  "Boundary testing needs the values just valid at each end (4, 12) and just invalid (3, 13). 4, 5, 11, 12 has no invalid values; 3, 8, 13 never tests 4 and 12 themselves.", 0)
# MCQ 11: modular approach lets team members work independently
M("x-d1-module-team", T, 1, ['模組化'], "四位同學合作製作學校開放日網站，分為「門票」、「地圖」、「攤位遊戲」和「意見調查」四個模組。採用模組化的主要好處是：",
  ["每人可以獨立開發和測試自己的模組", "保證最後組合的網站沒有邏輯錯誤", "每個模組較小，所以網站載入較快", "組員毋須再商討模組之間怎樣連接"],
  "模組化令各部分可分工、獨立開發和測試；但它不保證沒有錯誤或較快，組員仍要協定模組之間傳遞的數據。",
  "Four students build a school open-day website split into four modules: 'Tickets', 'Map', 'Booth games' and 'Feedback'. The main benefit of this modular approach is that:",
  ["each student can build and test their own module independently", "the combined website is guaranteed to have no logic errors", "each module is small, so the website will load faster", "the students no longer need to agree how modules connect"],
  "Modules let the work be shared out, built and tested separately; but modularity does not guarantee no errors or more speed, and the team must still agree what data passes between modules.", 0)
# MCQ 12: characteristic of modular design - reuse
M("x-d1-module-reuse", T, 1, ['模組化'], "以下哪一項有關模組化設計的描述是正確的？",
  ["同一個模組可以被其他程式再次使用", "同一程式的所有模組必須由同一位程式員編寫", "模組化只值得用於細小而簡單的程式", "分拆成模組後，程式一定佔用較少記憶體"],
  "可重用是模組化的重要特點；模組可由不同人編寫，尤其適合大型問題，與記憶體用量沒有必然關係。",
  "Which statement about modular design is true?",
  ["One module can be called again by other programs", "All modules of a program must be written by the same programmer", "Modular design is only worth using for small, simple programs", "Splitting into modules always makes a program use less memory"],
  "Reuse is a key feature of modules; modules can be written by different people, suit large problems best, and have no fixed effect on memory use.", 0)
# MCQ 13: decomposition into sub-systems = modularisation
M("x-d1-modularisation", T, 1, ['分解', '模組化'], "把一個「智能課室」專案分拆為「燈光控制」、「投影機控制」和「點名」等子系統，這是哪一種拆解問題的方式？",
  ["模組化", "模式識別", "抽象化", "空運行"],
  "把大系統拆成各自負責一項功能的子系統（模組），就是模組化。模式識別是找相似之處，抽象化是略去細節，空運行是人手追蹤算法。",
  "Splitting a 'smart classroom' project into sub-systems such as 'lighting control', 'projector control' and 'attendance' shows which way of breaking down a problem?",
  ["Modularisation", "Pattern recognition", "Abstraction", "Dry running"],
  "Breaking a large system into sub-systems (modules) that each do one job is modularisation. Pattern recognition finds similarities, abstraction drops details, and a dry run traces an algorithm by hand.", 0)
# MCQ 14: NOT a benefit of modularity
M("x-d1-module-not-benefit", T, 2, ['模組化'], "以下哪一項**不是**模組化程式設計的好處？",
  ["保證程式執行得更快", "較易找出錯誤在哪一個模組", "組員可以同時編寫不同模組", "每個模組可以獨立測試"],
  "模組化有助除錯、分工和測試，但不保證程式較快；呼叫模組甚至可能稍為慢一點。",
  "Which of these is **not** a benefit of modular programming?",
  ["It guarantees the program runs faster", "It is easier to find which module has an error", "Team members can write different modules at once", "Each module can be tested on its own"],
  "Modularity helps debugging, teamwork and testing, but it does not guarantee more speed; calling modules can even be slightly slower.", 0)
# MCQ 15: purpose of pattern recognition
M("x-d1-pattern-purpose", T, 1, ['計算思維', '模式識別'], "在計算思維中，**模式識別**的主要目的是：",
  ["找出相似之處，以便修改現有方法解決新問題", "略去與問題無關的細節", "把大問題拆成較小、易處理的部分", "把解決方法寫成清晰的逐步指令"],
  "模式識別是找相似之處並重用方法；略去細節是抽象化，拆細問題是分解，寫出步驟是算法設計。",
  "In computational thinking, the main purpose of **pattern recognition** is to:",
  ["spot similarities so an existing method can be adapted", "leave out details that do not matter to the problem", "break a big problem into smaller, manageable parts", "write the solution as clear step-by-step instructions"],
  "Pattern recognition finds similarities and reuses methods; leaving out details is abstraction, splitting a problem is decomposition, and writing steps is algorithm design.", 0)
# Short Q1(a): the three elements of a problem scope
F("x-d1-scope-elements", T, 1, ['問題範圍'], "界定問題範圍時，常考慮三個要素：人物（誰）、________（在哪裏）和時間（何時）。請填寫空格。",
  "三個要素是人物、地點和時間。",
  "When defining a problem scope, three elements are often considered: People (who), ________ (where) and Time (when). Fill in the blank.",
  "The three elements are People, Location and Time.", ['地點', 'Location', 'place', '地方', '位置'])
# Short Q1(b): spotting the missing element in a scope statement
M("x-d1-scope-missing", T, 2, ['問題範圍'], "範圍描述：「中四學生在電腦室無法列印功課。」以人物、地點、時間三個要素檢查，這句描述欠缺了哪一個？",
  ["時間", "人物", "地點", "沒有欠缺"],
  "「中四學生」是人物，「電腦室」是地點，但沒有說明問題在何時出現（例如午膳時段）。",
  "Scope statement: 'Secondary 4 students in the computer room cannot print their homework.' Checked against the three elements People, Location and Time, which one is missing?",
  ["Time", "People", "Location", "Nothing is missing"],
  "'Secondary 4 students' is People and 'the computer room' is Location, but it never says when the problem happens (for example, at lunchtime).", 0)
# Short Q2(a): identify inputs and output
M("x-d1-io-taxi", T, 2, ['問題分析', '輸入處理輸出'], "一個的士車費估算程式：用戶輸入上車地點和落車地點，程式在地圖數據中查出路程，再顯示估計車費。以下哪一項正確列出輸入和輸出？",
  ["輸入：上落車地點；輸出：估計車費", "輸入：地圖數據中的路程；輸出：估計車費", "輸入：上落車地點；輸出：路程", "輸入：估計車費；輸出：上落車地點"],
  "用戶提供的是上落車地點（輸入）；查路程和計算屬處理，路程是中間結果而非用戶輸入；最後顯示給用戶的估計車費是輸出。",
  "A taxi-fare estimator: the user enters the pick-up and drop-off places, the program looks up the distance in its map data, then shows the estimated fare. Which option lists the input and output correctly?",
  ["Input: pick-up and drop-off places; output: estimated fare", "Input: distance from the map data; output: estimated fare", "Input: pick-up and drop-off places; output: distance", "Input: estimated fare; output: pick-up and drop-off places"],
  "The user supplies the places (input); looking up the distance and calculating are processing, so the distance is an in-between result, not user input; the estimated fare shown to the user is the output.", 0)
# Short Q2(b): the processing steps that turn inputs into the output
M("x-d1-process-order", T, 2, ['問題分析', '輸入處理輸出'], "一個小食部點餐程式：用戶選擇食物和每款的數量，程式在餐單數據庫查找每款食物的單價，最後顯示總金額。以下哪一項正確描述**處理**步驟？",
  ["每款食物以單價 × 數量得出小計，再把小計相加", "把所有數量相加，再乘以第一款食物的單價", "把所有單價相加，再乘以食物的款數", "把所有單價相加，再加上數量的總和"],
  "要逐項以單價乘數量，再把各項小計加起來，才得出正確總額；其他方法只在特殊情況下碰巧正確。",
  "A tuck-shop ordering program: the user picks food items and a quantity for each, the program looks up each item's unit price in its menu database, and finally shows the total. Which option describes the **process** correctly?",
  ["For each item, unit price × quantity, then add up the subtotals", "Add up all the quantities, then multiply by the first item's price", "Add up all the unit prices, then multiply by the number of items", "Add up all the unit prices, then add the total quantity"],
  "Each item's price must be multiplied by its quantity and the subtotals added to get the right total; the other methods are only right by luck in special cases.", 0)
# Short Q3(a): meaning of stepwise refinement
M("x-d1-stepwise-def", T, 1, ['分解', '逐步求精'], "在分解問題時，「逐步求精法」是指：",
  ["先寫出主要步驟，再逐層把每一步細分", "先完成細小部分，最後才組合成整個系統", "沿用已解決的相似問題的步驟處理新問題", "刪去不重要的細節，只保留關鍵步驟"],
  "逐步求精由上而下：由整體概述開始，逐層把每部分展開得更清楚。先做細部再組合是由下而上；沿用相似問題的步驟是模式識別；刪去細節是抽象化。",
  "In problem decomposition, 'stepwise refinement' means:",
  ["outlining the main steps, then refining each one level by level", "building the small parts first, then combining them into a system", "reusing the steps of a similar solved problem for the new one", "removing unimportant details to keep only the key steps"],
  "Stepwise refinement works top-down, from a broad outline to more detail level by level. Building small parts first is bottom-up; reusing a similar problem's steps is pattern recognition; removing details is abstraction.", 0)
# Short Q3(b): a sensible first refinement (major steps in a logical order)
M("x-d1-first-refinement", T, 2, ['分解', '逐步求精'], "任務：「寄出一張電子生日卡」。以下哪一項是最合適的**第一層**細分（主要步驟，次序合理）？",
  ["1. 選款式 → 2. 寫祝福字句 → 3. 發送", "1. 發送 → 2. 寫祝福字句 → 3. 選款式", "1. 按「賀卡」→ 2. 按「生日」→ 3. 按第 3 款", "1. 寫祝福字句 → 2. 發送"],
  "第一層細分應列出幾個合理的主要步驟，並按邏輯次序排列。先發送後寫字次序錯誤；逐個按鍵太細，屬較後的細分；只有兩步則漏了選款式。",
  "Task: 'Send an e-birthday card'. Which option is the most suitable **first-level** refinement (main steps in a sensible order)?",
  ["1. Choose a design → 2. Write the greeting → 3. Send it", "1. Send it → 2. Write the greeting → 3. Choose a design", "1. Tap 'Cards' → 2. Tap 'Birthday' → 3. Tap design 3", "1. Write the greeting → 2. Send it"],
  "A first refinement lists a few sensible main steps in a logical order. Sending before writing is the wrong order; individual taps are too detailed for the first level; two steps leave out choosing a design.", 0)
# Short Q4(a): parallel development shortens the schedule
F("x-d1-parallel-weeks", T, 2, ['分解', '並行開發'], "一個應用程式分為 3 個模組，每個模組由一人獨力完成需時 4 週。如果 3 位組員**同時**各自負責一個模組（不計最後組合的時間），大約需要多少週完成？",
  "三個模組並行開發，所需時間約等於一個模組的時間，即 4 週；若由一人順序完成則要 12 週。",
  "An app is split into 3 modules, and each module takes one person 4 weeks. If 3 team members each work on one module **at the same time** (ignoring the time to combine them), about how many weeks does it take?",
  "With the three modules built in parallel, the time is about that of one module, 4 weeks; one person doing them one after another would need 12.", ['4', '4週', '4 weeks', 'four'])
# Short Q4(b): other benefits of decomposition
MF("x-d1-decompose-benefits", T, 2, ['分解'], "把一個大型專案拆成多個較小的子問題，以下哪些是這樣做的好處？\n\n(1) 每個部分較簡單，容易理解\n(2) 錯誤較易局限在某一部分內找出\n(3) 各部分分別測試後，組合起來的程式一定沒有錯誤\n(4) 程式必定執行得更快",
   ["只有 (1)", "只有 (1) 和 (2)", "只有 (2) 和 (3)", "只有 (1)、(2) 和 (4)"],
   "分解令問題簡化、方便除錯，也有利重用和擴展；但組合後仍可能出錯，仍要整體測試，亦不保證較快。",
   "A big project is split into several smaller sub-problems. Which of these are advantages of doing so?\n\n(1) Each part is simpler and easier to understand\n(2) Errors are easier to isolate within one part\n(3) Once each part is tested, the combined program is certain to have no errors\n(4) The program is certain to run faster",
   ["(1) only", "(1) and (2) only", "(2) and (3) only", "(1), (2) and (4) only"],
   "Decomposition simplifies the problem, eases debugging and helps reuse and scaling; but the combined program can still go wrong and must be tested as a whole, and it is not guaranteed to be faster.", 1)
# Short Q5(a): pattern recognition reuses an existing plan
M("x-d1-pattern-reuse", T, 1, ['計算思維', '模式識別'], "去年學生會為聖誕聯歡會制定了一份籌備清單，效果很好。今年籌辦農曆新年市集時，他們沿用這份清單的框架，只更換活動內容。這主要運用了計算思維中的：",
  ["模式識別", "抽象化", "分解", "算法設計"],
  "看出兩項活動籌備步驟相似，並修改現有方案應用於新問題，就是模式識別。",
  "Last year the student union made a planning checklist for a Christmas party, and it worked well. This year, to organise a Lunar New Year fair, they reuse the checklist's framework and only change the activities. This mainly uses which part of computational thinking?",
  ["Pattern recognition", "Abstraction", "Decomposition", "Algorithm design"],
  "Seeing that the two events need similar planning steps and adapting an existing plan for the new problem is pattern recognition.", 0)
# Short Q5(b): elements common to both plans
M("x-d1-pattern-common", T, 2, ['模式識別'], "承上題，以下哪一個步驟最可能**同時**出現在聖誕聯歡會和農曆新年市集的籌備清單中？",
  ["訂定日期和財政預算", "購買和佈置聖誕樹", "預約舞獅隊表演", "準備揮春和利是"],
  "兩項活動都要定日期和預算，這是可重用的共同模式；其餘步驟只屬其中一項活動。",
  "Following on: which step is most likely to appear in **both** the Christmas-party and the Lunar-New-Year-fair checklists?",
  ["Setting the date and the budget", "Buying and decorating a tree", "Booking a lion-dance show", "Preparing couplets and red packets"],
  "Both events need a date and a budget, a shared pattern that can be reused; the other steps belong to only one of the events.", 0)
# Long Q (a)(i): reading the Time element in a scope statement
M("x-d1-scope-time", T, 1, ['問題範圍'], "某體育中心計劃推出網上羽毛球場預約系統。範圍描述：「西貢區 65 歲以上的居民難以用電話預約場地，新系統須於明年四月前投入服務。」以下哪部分屬於「時間」要素？",
  ["明年四月前", "65 歲以上的居民", "西貢區", "用電話預約場地"],
  "「明年四月前」說明何時；長者是人物，西貢區是地點，用電話預約是現時的問題。",
  "A sports centre plans an online badminton-court booking system. Scope statement: 'Residents over 65 in Sai Kung find it hard to book courts by phone; the new system must be running before next April.' Which part is the 'Time' element?",
  ["Before next April", "Residents over 65", "Sai Kung", "Booking courts by phone"],
  "'Before next April' says when; the older residents are People, Sai Kung is Location, and phone booking is the current problem.", 0)
# Long Q (a)(ii): interface design concerns for elderly users
M("x-d1-ui-elderly", T, 1, ['用戶界面'], "承上題，主要用戶是長者。預約網頁的設計，以下哪一項最適合他們？",
  ["大字體、高對比顏色和簡單一致的選單", "同一頁放滿小圖示，令每個功能一按即達", "用動畫橫幅和閃動文字，免得錯過消息", "每頁設時限，避免連線長時間保持開啟"],
  "長者需要易讀（大字、高對比）和易用（簡單一致）的界面；細小圖示難以看清和點選，閃動文字和限時會增加困難。",
  "Following on: the main users are older people. Which design choice for the booking pages suits them best?",
  ["Large text, strong contrast and simple, consistent menus", "Many small icons on one page so every function is one tap away", "Animated banners and flashing text so no news is missed", "A time limit on each page so sessions do not stay open"],
  "Older users need an interface that is easy to read (large text, high contrast) and easy to use (simple, consistent); small icons are hard to see and tap, and flashing text and time limits make it harder.", 0)
# Long Q (b)(i): which field is numerical data
M("x-d1-numeric-field", T, 1, ['數據類型', '輸入'], "學生在學校圖書館當值後，要在網上登記當值紀錄。以下哪一個欄位輸入的是可用作計算的**數值數據**？",
  ["上架的書本數量", "學生編號，例如 S1234", "班別，例如 4C", "當值日期，例如 3 月 5 日"],
  "書本數量是可以加減計算的數值；學生編號和班別雖含數字，但只用作識別，屬文字；日期也不是一般的數值數據。",
  "After a duty shift at the school library, a student helper logs the shift online. Which field takes **numerical data** that can be calculated with?",
  ["Number of books shelved", "Student ID, e.g. S1234", "Class, e.g. 4C", "Date of the shift, e.g. 5 March"],
  "The number of books is a value you can add up; the student ID and class contain digits but only identify someone, so they are text; a date is not ordinary numerical data either.", 0)
# Long Q (b)(ii): a validation check for a numeric field
M("x-d1-validate-tickets", T, 1, ['有效性檢驗'], "網上購票表格的「門票數量」欄只容許 1 至 6 張。最合適的有效性檢驗是：",
  ["範圍檢查", "長度檢查", "存在檢查", "格式檢查"],
  "檢查數值是否在指定的上下限之內（1 至 6），就是範圍檢查；長度檢查只數字元數目，存在檢查只看有沒有輸入。",
  "On an online ticket form, the 'Number of tickets' field allows only 1 to 6. The most suitable validation check is a:",
  ["range check", "length check", "presence check", "format check"],
  "Checking that a value lies between set limits (1 to 6) is a range check; a length check only counts characters and a presence check only sees whether something was entered.", 0)
# Long Q (c)(i): fields that become redundant when logging several records
M("x-d1-redundant-field", T, 2, ['表單設計', '輸入'], "學生在同一次登入中，要一次過預約 4 節實驗室時段。如果每一節都要重新填寫所有欄位，以下哪一個欄位是**多餘重複**的？",
  ["學生編號", "日期", "實驗室名稱", "時段"],
  "同一位學生的編號在 4 節中都一樣，只需輸入一次；日期、實驗室和時段每節可能不同。",
  "In one login session, a student books 4 lab sessions at once. If every booking makes them fill in all the fields again, which field is **redundant**?",
  ["Student ID", "Date", "Lab name", "Time slot"],
  "The same student's ID is identical for all 4 bookings, so it should be entered once; date, lab and time slot may differ each time.", 0)
# Long Q (c)(ii): improving the form
M("x-d1-form-improve", T, 2, ['表單設計', '用戶界面'], "承上題，以下哪一項最能改善這份表格？",
  ["學生編號只輸入一次，再在其下動態加入多行預約", "把每一行預約的所有欄位都設為必填", "每一行都要求輸入學生編號兩次以作核對", "每節預約分開用一份表格各自提交"],
  "身分資料輸入一次、可動態新增多項紀錄，可減少重複輸入和出錯；必填和輸入兩次雖可減少錯漏，卻令重複輸入更多。",
  "Following on: which change improves the form most?",
  ["Enter the student ID once, then add booking rows under it", "Make every field compulsory on every booking row", "Ask for the student ID twice on each row to double-check it", "Submit a separate form for each booking"],
  "Entering the identity once and adding rows dynamically cuts repeated typing and mistakes; compulsory fields and double entry catch some errors but make the repetition worse.", 0)
# Long Q (d)(i): benefit of a variable N instead of a fixed number in a loop
M("x-d1-loop-n", T, 2, ['算法', '變數'], "兩個算法都把全班的分數加起來：算法 P 用 `設 i 由 1 至 30 執行`，算法 Q 用 `設 i 由 1 至 N 執行`（N 是該班的學生人數）。算法 Q 的主要好處是：",
  ["班中人數改變時，毋須修改程式也能處理", "N 是變數，所以迴圈比算法 P 執行得快", "迴圈最多只會執行 30 次，避免無限迴圈", "毋須把總分的初始值設為 0"],
  "迴圈的終點用變數 N 而不寫死數字，令算法有彈性，任何人數的班別都能處理而毋須改寫程式碼；它不會更快，也仍要初始化總分。",
  "Two algorithms both add up a class's marks: algorithm P uses `for i from 1 to 30`, while algorithm Q uses `for i from 1 to N` (N is the number of students in the class). The main benefit of algorithm Q is that:",
  ["it handles a different class size with no code change", "N is a variable, so the loop runs faster than in P", "the loop can never run more than 30 times", "the total no longer needs to start at 0"],
  "Letting the loop's end value be the variable N, not a fixed number, makes the algorithm flexible: any class size works without rewriting the code; it is not faster, and the total still needs initialising.", 0)
# Long Q (d)(ii): purpose of invalid test data
M("x-d1-invalid-purpose", T, 1, ['測試數據'], "測試「每日練習分鐘數」欄時，測試員故意輸入 `-3` 和 `1500`（一天只有 1440 分鐘）。這樣做的主要目的是：",
  ["檢查程式能否偵測並拒絕不合理的數值", "檢查程式在大量數據下能否快速運作", "找出有效和無效數值之間的確實邊界", "檢查程式處理日常正常數值是否正確"],
  "無效數據用來測試錯誤處理：程式應拒絕不合理的輸入，避免之後得出錯誤結果。測邊界要用剛在界線兩旁的值；測正常情況則用一般有效數據。",
  "While testing a 'minutes of practice per day' field, the tester deliberately enters `-3` and `1500` (a day has only 1440 minutes). The main purpose is to:",
  ["check that the program detects and rejects unreasonable values", "check that the program stays fast with very large workloads", "find the exact boundary between valid and invalid values", "check that results are right for normal everyday values"],
  "Invalid data tests error handling: the program should reject unreasonable input so it does not produce wrong results later. Boundary tests use values just either side of a limit; normal tests use ordinary valid data.", 0)

# ---------------------------------------------------------------- Chapter 2: algorithm design (I)
def fc_countdown(L):
    # our own loop flowchart: P <- 20; while P > 3: output "@"; P <- P - 5
    b = [term(150, 24, 110, 32, L['start']),
         arrow([(150, 40), (150, 58)]),
         proc(150, 75, 120, 34, 'P ← 20'),
         arrow([(150, 92), (150, 120)]),
         dec(150, 152, 140, 64, 'P > 3 ?'),
         arrow([(150, 184), (150, 210)], L['yes'], 160, 202),
         io(150, 227, 150, 34, L['out'] + ' "@"'),
         arrow([(150, 244), (150, 266)]),
         proc(150, 283, 130, 34, 'P ← P − 5'),
         arrow([(85, 283), (40, 283), (40, 106), (147, 106)]),
         arrow([(220, 152), (318, 152)], L['no'], 236, 144),
         term(370, 152, 100, 32, L['end'])]
    return svg(460, 310, b)


M("x-d2-decision-shape", T, 1, ['流程圖'], "繪畫流程圖時，步驟「水缸的水位是否高於 80%？」應使用哪一個符號？",
  ["菱形", "長方形", "平行四邊形", "圓角長方形（橢圓形）"],
  "這是一個是／否的判斷，所以用菱形，並由它引出兩條出口路線。",
  "When drawing a flowchart, which symbol should be used for the step 'Is the water tank more than 80% full?'",
  ["Diamond", "Rectangle", "Parallelogram", "Rounded rectangle (oval)"],
  "It is a yes/no decision, so it goes in a diamond with two exit paths.", 0)
YN("x-d2-pseudo-not-run", T, 1, ['偽代碼'], "電腦可以直接執行偽代碼，毋須先把它轉換成程式語言嗎？",
   "偽代碼是給人閱讀、用來表達算法的文字，沒有固定語法，必須先寫成真正的程式語言才可執行。",
   "Can a computer run pseudocode directly, without first turning it into a programming language?",
   "Pseudocode is text for people to read when planning an algorithm; it has no fixed syntax and must be written as a real programming language before it can run.", False)
M("x-d2-until-to-while", T, 2, ['迴圈', '條件'], "一個迴圈原本寫成「重複 … 直至 T ≥ 30」。改寫成「當 ____ 執行 …」的 while 迴圈（迴圈內容相同，並假設最少執行一次），空格應填：",
  ["T < 30", "T > 30", "T ≤ 30", "T ≥ 30"],
  "repeat-until 在條件成立時停止；while 在條件成立時繼續，所以要用相反條件。T ≥ 30 的相反是 T < 30。",
  "A loop is written as 'repeat … until T ≥ 30'. To rewrite it as a while loop 'while ____ do …' (same loop body, assuming it runs at least once), the blank should be:",
  ["T < 30", "T > 30", "T ≤ 30", "T ≥ 30"],
  "repeat-until stops when its condition is true; a while loop keeps going while its condition is true, so the condition must be negated. The opposite of T ≥ 30 is T < 30.", 0)
M("x-d2-ipo-parking", T, 1, ['輸入處理輸出'], "在一個停車場收費程式中，步驟 `收費 ← 時數 × 18` 屬於「輸入－處理－輸出」中的哪一部分？",
  ["處理", "輸入", "輸出", "儲存"],
  "用公式把輸入（時數）變成結果（收費）是處理；讀入時數是輸入，顯示收費是輸出。",
  "In a car-park charging program, the step `fee ← hours × 18` belongs to which part of input–process–output?",
  ["Process", "Input", "Output", "Storage"],
  "Turning the input (hours) into a result (fee) with a formula is processing; reading the hours is input and showing the fee is output.", 0)
M("x-d2-failed-swap", T, 2, ['空運行', '變數'], "空運行以下偽代碼（原意是交換 A 和 B 的值）。執行後 A 和 B 各是多少？" + code("A ← 6\nB ← 9\nA ← B\nB ← A"),
  ["A = 9，B = 9", "A = 9，B = 6", "A = 6，B = 9", "A = 6，B = 6"],
  "A ← B 後 A = 9，原本的 6 已被覆蓋；B ← A 再把 9 放入 B。要交換須先用暫存變數保存 A。",
  "Dry run the pseudocode below (meant to swap A and B). After it runs, what do A and B each hold?" + code("A ← 6\nB ← 9\nA ← B\nB ← A"),
  ["A = 9, B = 9", "A = 9, B = 6", "A = 6, B = 9", "A = 6, B = 6"],
  "After A ← B, A = 9 and the old 6 is lost; B ← A then copies 9 into B. A real swap needs a temporary variable to keep A first.", 0)
F("x-d2-flow-countdown", T, 2, ['流程圖', '空運行', '迴圈'], "空運行下面的流程圖。「@」一共會輸出多少次？",
  "P 依次是 20、15、10、5，每次都大於 3，輸出 4 次；P 變成 0 時條件不成立，流程結束。",
  "Dry run the flowchart below. How many times is '@' output?",
  "P takes 20, 15, 10, 5, each greater than 3, so '@' is output 4 times; when P becomes 0 the condition fails and the flowchart ends.", ['4'],
  zfig=fc_countdown({'start': '開始', 'end': '結束', 'yes': '是', 'no': '否', 'out': '輸出'}),
  efig=fc_countdown({'start': 'Start', 'end': 'End', 'yes': 'Yes', 'no': 'No', 'out': 'Output'}))
F("x-d2-zero-index-sum", T, 2, ['空運行', '陣列'], "陣列 K 的內容是 `[3, 8, 2, 6, 1]`，索引由 0 開始（K[0] = 3）。執行以下偽代碼後，輸出是甚麼？" + code("T ← 0\n設 j 由 1 至 3 執行\n    T ← T + K[j]\n輸出 T"),
  "索引由 0 開始，所以 K[1] = 8、K[2] = 2、K[3] = 6，總和 16；不要誤把 K[1] 當成第一項 3。",
  "Array K holds `[3, 8, 2, 6, 1]` with indexes starting at 0 (K[0] = 3). What is the output of the pseudocode below?" + code("T ← 0\nfor j from 1 to 3 do\n    T ← T + K[j]\noutput T"),
  "Indexes start at 0, so K[1] = 8, K[2] = 2 and K[3] = 6, giving 16; do not treat K[1] as the first item, 3.", ['16'])
M("x-d2-remainder-branch", T, 1, ['選擇', '空運行'], "N = 22 時，以下偽代碼的輸出是甚麼？" + code("如果 (N 除以 5 的餘數) = 2 則\n    輸出 \"A\"\n否則\n    輸出 \"B\""),
  ["A", "B", "2", "4"],
  "22 ÷ 5 = 4 餘 2，條件成立，輸出 A。",
  "When N = 22, what does the pseudocode below output?" + code("if (remainder of N / 5) = 2 then\n    output \"A\"\nelse\n    output \"B\""),
  ["A", "B", "2", "4"],
  "22 ÷ 5 = 4 remainder 2, so the condition is true and it outputs A.", 0)
M("x-d2-bool-which-true", T, 2, ['布爾運算', '邏輯'], "設 M = 12、N = 4。以下哪一個布爾算式的結果是 TRUE？",
  ["`(M / N = 3) AND NOT (N > 6)`", "`NOT (M > N) OR (N = 5)`", "`(M < 10) OR (N > 4)`", "`NOT ((M > 5) AND (N > 2))`"],
  "12 / 4 = 3 為真，N > 6 為假，NOT 假 = 真，真 AND 真 = TRUE。其餘：假 OR 假、假 OR 假、NOT 真，都是 FALSE。",
  "Let M = 12 and N = 4. Which Boolean expression is TRUE?",
  ["`(M / N = 3) AND NOT (N > 6)`", "`NOT (M > N) OR (N = 5)`", "`(M < 10) OR (N > 4)`", "`NOT ((M > 5) AND (N > 2))`"],
  "12 / 4 = 3 is true and N > 6 is false, so NOT false = true and true AND true = TRUE. The others are false OR false, false OR false, and NOT true: all FALSE.", 0)
M("x-d2-demorgan-range", T, 3, ['布爾運算', '德摩根定律'], "以下哪一個算式與 `NOT ((age < 12) OR (age > 65))` 相等？",
  ["`(age >= 12) AND (age <= 65)`", "`(age >= 12) OR (age <= 65)`", "`(age > 12) AND (age < 65)`", "`(age < 12) AND (age > 65)`"],
  "德摩根定律：NOT (A OR B) = NOT A AND NOT B。NOT (age < 12) 是 age >= 12，NOT (age > 65) 是 age <= 65，並以 AND 連接。",
  "Which expression is equivalent to `NOT ((age < 12) OR (age > 65))`?",
  ["`(age >= 12) AND (age <= 65)`", "`(age >= 12) OR (age <= 65)`", "`(age > 12) AND (age < 65)`", "`(age < 12) AND (age > 65)`"],
  "De Morgan's law: NOT (A OR B) = NOT A AND NOT B. NOT (age < 12) is age >= 12 and NOT (age > 65) is age <= 65, joined with AND.", 0)
M("x-d2-which-string", T, 1, ['數據類型', '字串'], "以下哪一個值是**字串**（一串字符）？",
  ["`\"42\"`", "`42`", "`4.2`", "`TRUE`"],
  "有引號的 `\"42\"` 是由字符 4 和 2 組成的字串，不能直接作算術；42 是整數，4.2 是實數，TRUE 是布爾值。",
  "Which of these values is a **string** (a sequence of characters)?",
  ["`\"42\"`", "`42`", "`4.2`", "`TRUE`"],
  "`\"42\"` in quotes is a string made of the characters 4 and 2 and cannot be used directly in arithmetic; 42 is an integer, 4.2 a real and TRUE a Boolean.", 0)
YN("x-d2-bool-eval", T, 2, ['布爾運算'], "設 A = 4、B = 6、C = 10。算式 `(C - B = A) AND NOT (A * 2 > C)` 的結果是 TRUE 嗎？",
   "C − B = 4 = A，為真；A × 2 = 8，8 > 10 為假，NOT 假 = 真；真 AND 真 = TRUE。",
   "Let A = 4, B = 6 and C = 10. Is `(C - B = A) AND NOT (A * 2 > C)` TRUE?",
   "C − B = 4 = A is true; A × 2 = 8 and 8 > 10 is false, so NOT false is true; true AND true = TRUE.", True, tf=True)
M("x-d2-types-weather", T, 1, ['數據類型'], "天文台程式要儲存某日的雨量（例如 12.7 毫米）和當時是否正懸掛暴雨警告（是／否）。最合適的數據類型依次是：",
  ["實數、布爾", "整數、布爾", "字串、實數", "實數、整數"],
  "雨量有小數，用實數；是否懸掛警告只有兩個可能，用布爾。",
  "A weather program stores a day's rainfall (e.g. 12.7 mm) and whether a rainstorm warning is in force (yes/no). The most suitable data types are, in order:",
  ["Real, Boolean", "Integer, Boolean", "String, Real", "Real, Integer"],
  "Rainfall has decimals, so it is real; the warning has only two possible values, so it is Boolean.", 0)
M("x-d2-type-criteria", T, 2, ['數據類型'], "天文台程式儲存雨量時選用實數而不是整數，例如記錄 12.7 毫米而不是 13 毫米。這主要是基於選擇數據類型的哪一項準則？",
  ["精確度要求", "記憶體需求", "數據的性質", "數值的範圍"],
  "要保留小數、令數值更準確，是精確度的考慮。數據性質只決定它是數值而非文字；記憶體和範圍與保留小數無直接關係。",
  "A weather program stores rainfall as a real number instead of an integer, e.g. 12.7 mm instead of 13 mm. Which criterion for choosing a data type is this mainly based on?",
  ["Precision needed", "Memory needed", "Nature of the data", "Range of values"],
  "Keeping the decimal part to make the value more accurate is about precision. The nature of the data only says it is a number rather than text; memory and range have no direct link to keeping decimals.", 0)
M("x-d2-cli-advantage", T, 2, ['用戶界面'], "與圖形用戶界面（GUI）相比，命令行界面（CLI）的優點是：",
  ["佔用較少系統資源，例如記憶體", "用戶毋須記住任何指令", "初學者較容易學會使用", "用戶以點選代替打字，減少輸入錯誤"],
  "CLI 不用繪畫圖形，較省資源，熟手亦可快速輸入或批次執行指令；其餘三項都是 GUI 的優點。",
  "Compared with a graphical user interface (GUI), an advantage of a command-line interface (CLI) is that:",
  ["it uses fewer system resources such as memory", "users do not need to remember any commands", "beginners find it easier to learn", "users click instead of type, so there are fewer input errors"],
  "A CLI draws no graphics, so it uses fewer resources, and experts can type or batch commands quickly; the other three are GUI advantages.", 0)
# Short Q1(a): flowchart shapes for an input line and a decision line
M("x-d2-shapes-for-lines", T, 1, ['流程圖'], "把以下偽代碼畫成流程圖。第 1 行和第 2 行應分別用哪兩個符號？" + code("1  輸入 體溫\n2  如果 體溫 > 37.5 則\n3      輸出 \"發燒\"\n4  否則\n5      輸出 \"正常\""),
  ["平行四邊形、菱形", "長方形、菱形", "菱形、平行四邊形", "圓角長方形、長方形"],
  "輸入用平行四邊形；「如果」是判斷，用菱形，按條件真假選擇不同路線。",
  "The pseudocode below is drawn as a flowchart. Which symbols should lines 1 and 2 use?" + code("1  input temp\n2  if temp > 37.5 then\n3      output \"Fever\"\n4  else\n5      output \"Normal\""),
  ["Parallelogram, diamond", "Rectangle, diamond", "Diamond, parallelogram", "Rounded rectangle, rectangle"],
  "Input uses a parallelogram; 'if' is a decision, so it uses a diamond that chooses a path depending on whether the condition is true.", 0)
# Short Q1(b): why money needs a real data type
M("x-d2-integer-money", T, 2, ['數據類型', '精確度'], "商店程式要儲存貨品價錢，例如 $12.80。如果程式員把價錢定為**整數**類型，最可能出現甚麼問題？",
  ["角和仙會遺失，令總額計算錯誤", "整數不能儲存大於 255 的價錢", "價錢會變成文字，不能相加", "整數比實數佔用多得多的記憶體"],
  "整數不能存放小數；12.80 會變成 12 或 13，累積下來總額便會出錯，所以金額應用實數。整數的範圍遠大於 255，而且是數值，可以相加。",
  "A shop program stores prices such as $12.80. If the programmer makes the price an **integer**, what problem is most likely?",
  ["The cents are lost, so totals come out wrong", "Integers cannot store prices above 255", "Prices become text and cannot be added", "Integers use far more memory than reals"],
  "An integer cannot hold decimals; 12.80 becomes 12 or 13, and the errors add up in totals, so money should be stored as a real. Integers go far beyond 255, and they are numbers that can be added.", 0)
# Short Q2(a): dry run with a trace table
F("x-d2-trace-table", T, 2, ['空運行', '追蹤表'], "以下算法依次讀入 `3`、`1`、`4`。追蹤表已填了第一次迭代。最後輸出的 S 是多少？" + code("S ← 0\n設 k 由 1 至 3 執行\n    輸入 n\n    S ← S * 2 + n\n輸出 S"),
  "k = 1：S = 0 × 2 + 3 = 3；k = 2：S = 3 × 2 + 1 = 7；k = 3：S = 7 × 2 + 4 = 18。",
  "The algorithm below reads `3`, `1` and `4` in that order. The trace table shows the first iteration. What value of S is finally output?" + code("S ← 0\nfor k from 1 to 3 do\n    input n\n    S ← S * 2 + n\noutput S"),
  "k = 1: S = 0 × 2 + 3 = 3; k = 2: S = 3 × 2 + 1 = 7; k = 3: S = 7 × 2 + 4 = 18.", ['18'],
  fig=svg(420, 190, [
      '<rect x="60" y="10" width="300" height="168" fill="#151925" stroke="currentColor" stroke-width="1.5"/>',
      '<rect x="60" y="10" width="300" height="42" fill="#1d2130" stroke="currentColor" stroke-width="1.5"/>',
      line([(160, 10), (160, 178)]), line([(260, 10), (260, 178)]),
      line([(60, 94), (360, 94)]), line([(60, 136), (360, 136)]),
      txt(110, 37, 'k', bold=True, fill='#e8b04a'), txt(210, 37, 'n', bold=True, fill='#e8b04a'), txt(310, 37, 'S', bold=True, fill='#e8b04a'),
      txt(110, 78, '1'), txt(210, 78, '3'), txt(310, 78, '3'),
      txt(110, 120, '2'), txt(210, 120, '1'), txt(310, 120, '?', fill='#ff7a5a', bold=True),
      txt(110, 162, '3'), txt(210, 162, '4'), txt(310, 162, '?', fill='#ff7a5a', bold=True)]))
# Short Q2(b): what a dry run is and how it is done
M("x-d2-dry-run-what", T, 1, ['空運行'], "以下哪一項對「空運行」的描述是正確的？",
  ["由人逐步追蹤算法，記下變數的值", "在電腦上用測試數據執行程式並核對輸出", "由編譯器在執行前檢查程式的語法錯誤", "在除錯器中設中斷點，逐行執行程式"],
  "空運行是人手模擬電腦逐步執行算法，及早發現邏輯問題，不需要用電腦執行。用電腦執行測試數據是測試；用除錯器逐行執行是除錯工具。",
  "Which statement about a 'dry run' is correct?",
  ["A person traces the algorithm by hand, noting variable values", "The program is run on a computer with test data to check output", "The compiler checks the code for syntax errors before it runs", "The program is run line by line in a debugger with breakpoints"],
  "A dry run is a person acting as the computer, stepping through the algorithm by hand to catch logic problems early, with no computer. Running test data on a computer is testing; stepping in a debugger uses a debugging tool.", 0)
# Short Q3(a): choosing basic data types for three items
M("x-d2-types-ticket", T, 1, ['數據類型'], "音樂會售票系統要儲存：座位編號（例如 `K12`）、購買的門票數目（例如 3）、買家是否學生（是／否）。最合適的數據類型依次是：",
  ["字串、整數、布爾", "整數、整數、字串", "字串、實數、字符", "實數、整數、布爾"],
  "`K12` 含字母，用字串；門票數目是整數；是否學生只有真／假兩個值，用布爾。",
  "A concert ticket system stores: the seat label (e.g. `K12`), the number of tickets bought (e.g. 3) and whether the buyer is a student (yes/no). The most suitable data types are, in order:",
  ["String, integer, Boolean", "Integer, integer, string", "String, real, character", "Real, integer, Boolean"],
  "`K12` contains a letter, so it is a string; the ticket count is a whole number, an integer; student or not has only two values, so Boolean.", 0)
# Short Q3(b): merit of an array - direct access by index
M("x-d2-array-index", T, 1, ['陣列', '數據結構'], "一個月 30 天的氣溫存放在陣列 T 中（T[1] 是第 1 天）。要取得第 15 天的氣溫，可以直接寫 `T[15]`。這體現了陣列的哪一個優點？",
  ["可以用索引直接存取任何一個元素", "陣列會自動把數值由小至大排列", "陣列可以無限增大以容納更多數值", "每個元素可以存放不同類型的數據"],
  "陣列用同一個名稱加索引存放相關數據，可直接按索引存取，也方便用迴圈處理。陣列不會自動排序，大小一般固定，元素通常屬同一類型。",
  "A month's 30 daily temperatures are stored in array T (T[1] is day 1). To get day 15's temperature you can write `T[15]` directly. Which merit of arrays does this show?",
  ["Any element can be reached directly by its index", "The values are kept in ascending order automatically", "The array can grow without limit to hold more values", "Each element can hold a different type of data"],
  "An array keeps related data under one name with an index, so any element can be reached directly and loops can process them easily. Arrays do not sort themselves, usually have a fixed size, and normally hold one data type.", 0)
# Short Q4(a): AND truth table
F("x-d2-and-table", T, 1, ['布爾運算', '真值表'], "遊戲角色只有在「站在地上」(G) **AND**「按下跳躍鍵」(K) 時才會跳 (J = G AND K)。按下表由上至下的次序，寫出 J 欄四個值（用 T／F，例如 `TFTF`）。",
  "AND 只有兩邊都是 TRUE 才得 TRUE：第一行 T、其餘三行都是 F，即 TFFF。",
  "A game character jumps only when it is 'on the ground' (G) **AND** 'the jump key is pressed' (K), so J = G AND K. Write the four values of column J from top to bottom (use T/F, e.g. `TFTF`).",
  "AND is TRUE only when both sides are TRUE: the first row is T and the other three are F, giving TFFF.", ['TFFF', '1000', 'T,F,F,F', 'TRUE,FALSE,FALSE,FALSE'],
  fig=svg(420, 220, [
      '<rect x="60" y="10" width="300" height="200" fill="#151925" stroke="currentColor" stroke-width="1.5"/>',
      '<rect x="60" y="10" width="300" height="40" fill="#1d2130" stroke="currentColor" stroke-width="1.5"/>',
      line([(160, 10), (160, 210)]), line([(260, 10), (260, 210)]),
      line([(60, 90), (360, 90)]), line([(60, 130), (360, 130)]), line([(60, 170), (360, 170)]),
      txt(110, 36, 'G', bold=True, fill='#e8b04a'), txt(210, 36, 'K', bold=True, fill='#e8b04a'), txt(310, 36, 'J', bold=True, fill='#e8b04a'),
      txt(110, 76, 'TRUE'), txt(210, 76, 'TRUE'), txt(310, 76, '?', fill='#ff7a5a', bold=True),
      txt(110, 116, 'TRUE'), txt(210, 116, 'FALSE'), txt(310, 116, '?', fill='#ff7a5a', bold=True),
      txt(110, 156, 'FALSE'), txt(210, 156, 'TRUE'), txt(310, 156, '?', fill='#ff7a5a', bold=True),
      txt(110, 196, 'FALSE'), txt(210, 196, 'FALSE'), txt(310, 196, '?', fill='#ff7a5a', bold=True)]))
# Short Q4(b): De Morgan's first law, and checking equivalence case by case
M("x-d2-demorgan-first", T, 2, ['布爾運算', '德摩根定律'], "防火系統的條件是 `NOT (Smoke OR Heat)`。按德摩根第一定律改寫，可得：",
  ["`NOT Smoke AND NOT Heat`", "`NOT Smoke OR NOT Heat`", "`Smoke AND Heat`", "`NOT Smoke OR Heat`"],
  "NOT (A OR B) = NOT A AND NOT B：括號外的 NOT 分配到每一項，OR 要變成 AND。",
  "A fire system uses the condition `NOT (Smoke OR Heat)`. By De Morgan's first law it equals:",
  ["`NOT Smoke AND NOT Heat`", "`NOT Smoke OR NOT Heat`", "`Smoke AND Heat`", "`NOT Smoke OR Heat`"],
  "NOT (A OR B) = NOT A AND NOT B: the NOT goes onto each term and OR becomes AND.", 0)
YN("x-d2-verify-equivalent", T, 2, ['布爾運算', '空運行'], "要驗證兩個有兩個變數的布爾算式是否相等，可以用空運行把四種真／假組合逐一代入兩個算式，確認每一種組合的結果都相同。這個方法正確嗎？",
   "兩個變數只有 4 種組合；如果每種組合下兩個算式的結果都一樣，便證明它們相等，只要有一種不同就不相等。",
   "To check whether two Boolean expressions in two variables are equivalent, you can dry run all four true/false combinations through both and confirm they give the same result every time. Is this method correct?",
   "Two variables give only 4 combinations; if both expressions agree on every one, they are equivalent, and a single difference shows they are not.", True)
# Short Q5(a): recognising CLI and GUI from pictures (our own drawings)
M("x-d2-ui-identify", T, 1, ['用戶界面'], "下圖是兩個用戶界面 P 和 Q。它們分別屬於哪一類？",
  ["P：命令行界面；Q：圖形用戶界面", "P：圖形用戶界面；Q：命令行界面", "兩個都是命令行界面", "兩個都是圖形用戶界面"],
  "P 只有提示符號和輸入的文字指令，是命令行界面；Q 有視窗、圖示和按鈕，可用滑鼠點選，是圖形用戶界面。",
  "The picture shows two user interfaces, P and Q. Which types are they?",
  ["P: command-line interface; Q: graphical user interface", "P: graphical user interface; Q: command-line interface", "Both are command-line interfaces", "Both are graphical user interfaces"],
  "P shows only a prompt and typed text commands, so it is a CLI; Q has a window, icons and buttons to click, so it is a GUI.", 0,
  fig=svg(520, 230, [
      txt(130, 22, 'P', bold=True, fill='#e8b04a', size=16), txt(390, 22, 'Q', bold=True, fill='#e8b04a', size=16),
      '<rect x="20" y="34" width="220" height="180" rx="6" fill="#151925" stroke="currentColor" stroke-width="2"/>',
      txt(34, 64, '> cd reports', 'start', 13, '#8fd46a'), txt(34, 88, '> copy term1.csv usb:', 'start', 13, '#8fd46a'),
      txt(34, 112, '  1 file copied', 'start', 13), txt(34, 136, '> run marks.exe', 'start', 13, '#8fd46a'),
      txt(34, 160, '> _', 'start', 13, '#8fd46a'),
      '<rect x="280" y="34" width="220" height="180" rx="6" fill="#1d2130" stroke="currentColor" stroke-width="2"/>',
      '<rect x="280" y="34" width="220" height="26" rx="6" fill="#6fb3ff"/>',
      '<circle cx="480" cy="47" r="6" fill="#ff7a5a"/><circle cx="462" cy="47" r="6" fill="#e8b04a"/>',
      '<rect x="300" y="76" width="44" height="36" rx="3" fill="#e8b04a"/><rect x="300" y="72" width="20" height="8" rx="2" fill="#e8b04a"/>',
      '<rect x="368" y="72" width="34" height="42" fill="#151925" stroke="currentColor" stroke-width="2"/>',
      line([(374, 84), (396, 84)]), line([(374, 94), (396, 94)]), line([(374, 104), (390, 104)]),
      '<circle cx="446" cy="94" r="20" fill="#8fd46a"/><polygon points="440,84 440,104 456,94" fill="#151925"/>',
      '<path d="M 414 140 L 414 162 L 420 156 L 426 168 L 430 166 L 424 154 L 432 154 Z" fill="currentColor"/>',
      '<rect x="304" y="174" width="80" height="28" rx="5" fill="#8fd46a"/>', txt(344, 193, 'OK', fill='#151925', bold=True),
      '<rect x="398" y="174" width="80" height="28" rx="5" fill="#151925" stroke="currentColor" stroke-width="1.5"/>', txt(438, 193, '✕', size=15)]))
# Short Q5(b): advantages of a GUI over a CLI
MF("x-d2-gui-advantages", T, 2, ['用戶界面'], "與命令行界面相比，以下哪些是圖形用戶界面的優點？\n\n(1) 用戶毋須記住指令的寫法\n(2) 以點選代替輸入指令，減少打錯字\n(3) 佔用的記憶體和處理器資源較少\n(4) 一定可以在沒有螢幕的伺服器上使用",
   ["只有 (1)", "只有 (1) 和 (2)", "只有 (2) 和 (3)", "只有 (1)、(3) 和 (4)"],
   "GUI 直觀易用、減少輸入錯誤；但它要繪畫圖形，佔用較多資源，也需要顯示器。",
   "Compared with a command-line interface, which of these are advantages of a graphical user interface?\n\n(1) Users do not need to remember how to write commands\n(2) Clicking instead of typing commands means fewer typing errors\n(3) It uses less memory and processor power\n(4) It can always be used on a server with no screen",
   ["(1) only", "(1) and (2) only", "(2) and (3) only", "(1), (3) and (4) only"],
   "A GUI is intuitive and cuts typing errors; but drawing graphics uses more resources, and it needs a display.", 1)


def fc_fine(L):
    # our own flowchart: input days; decision X (hidden); yes: fine <- days x 2, output fine; no: output "no fine"
    b = [term(140, 22, 110, 30, L['start']),
         arrow([(140, 37), (140, 55)]),
         io(140, 72, 150, 32, L['in']),
         arrow([(140, 88), (140, 110)]),
         dec(140, 142, 120, 64, 'X', '#ff7a5a'),
         arrow([(140, 174), (140, 198)], L['yes'], 150, 191),
         proc(140, 215, 190, 34, L['sub']),
         arrow([(140, 232), (140, 252)]),
         io(140, 268, 160, 32, L['outc']),
         arrow([(220, 268), (303, 268)]),
         arrow([(200, 142), (350, 142), (350, 196)], L['no'], 214, 134),
         io(350, 213, 170, 32, L['outt']),
         arrow([(350, 229), (350, 252)]),
         term(350, 268, 90, 30, L['end'])]
    return svg(480, 292, b)


# Long Q1 (a): why a code with letters must be a string
M("x-d2-why-string-code", T, 2, ['數據類型', '字串'], "單車租賃站要儲存單車編號，例如 `B-0417`。為甚麼應使用字串而不是整數？",
  ["編號有字母和符號，開頭的 0 也要保留", "字串一定比整數佔用較少記憶體", "整數不能用來比較兩個編號是否相同", "字串令編號的加減運算更快"],
  "含字母、符號或需要保留前置 0 的代碼應存為字串；這類代碼只作識別，不會拿來計算。整數可以比較是否相等，字串也不一定較省記憶體。",
  "A bike-rental kiosk stores bike codes such as `B-0417`. Why should a string be used rather than an integer?",
  ["It has a letter and a dash, and its leading 0 must be kept", "A string always takes less memory than an integer", "Integers cannot be compared to see if two codes match", "Strings make adding and subtracting codes faster"],
  "Codes with letters, symbols or leading zeros to keep belong in a string; they only identify things and are never calculated with. Integers can be compared for equality, and strings do not always use less memory.", 0)
# Long Q1 (b)(i): De Morgan's second law
M("x-d2-demorgan-second", T, 2, ['布爾運算', '德摩根定律'], "`NOT (Locked AND AlarmOn)` 按德摩根第二定律改寫，可得：",
  ["`NOT Locked OR NOT AlarmOn`", "`NOT Locked AND NOT AlarmOn`", "`Locked OR AlarmOn`", "`NOT Locked AND AlarmOn`"],
  "NOT (A AND B) = NOT A OR NOT B：NOT 分配到每一項，AND 要變成 OR。",
  "By De Morgan's second law, `NOT (Locked AND AlarmOn)` equals:",
  ["`NOT Locked OR NOT AlarmOn`", "`NOT Locked AND NOT AlarmOn`", "`Locked OR AlarmOn`", "`NOT Locked AND AlarmOn`"],
  "NOT (A AND B) = NOT A OR NOT B: the NOT goes onto each term and AND becomes OR.", 0)
# Long Q1 (b)(ii): evaluating the condition for given values
YN("x-d2-alert-eval", T, 2, ['布爾運算'], "警報條件是 `NOT (Locked AND AlarmOn)`，結果為 TRUE 時警報便會響起。如果 Locked = TRUE 而 AlarmOn = TRUE，警報會響起嗎？",
   "Locked AND AlarmOn = TRUE AND TRUE = TRUE，NOT TRUE = FALSE，所以警報不會響。也可用 NOT Locked OR NOT AlarmOn = FALSE OR FALSE = FALSE 驗證。",
   "An alert sounds when `NOT (Locked AND AlarmOn)` is TRUE. If Locked = TRUE and AlarmOn = TRUE, does the alert sound?",
   "Locked AND AlarmOn = TRUE AND TRUE = TRUE, and NOT TRUE = FALSE, so no alert. Check with NOT Locked OR NOT AlarmOn = FALSE OR FALSE = FALSE.", False)
# Long Q1 (c)(i): the decision symbol in a flowchart (our own flowchart with a blank diamond)
M("x-d2-flow-fill-x", T, 2, ['流程圖'], "下面的流程圖計算圖書逾期罰款，但符號 X 的內容被遮去了。X 應寫上甚麼？",
  ["日數 > 0？", "輸入 日數", "罰款 ← 日數 × 2", "輸出 \"沒有罰款\""],
  "X 是菱形，有「是／否」兩個出口，所以必定是一個條件：有逾期便計算罰款，否則輸出沒有罰款。輸入、計算和輸出分別用平行四邊形和長方形。",
  "The flowchart below works out a library overdue fine, but the contents of symbol X are hidden. What should X say?",
  ["Days > 0?", "Input Days", "Fine ← Days × 2", "Output \"No fine\""],
  "X is a diamond with Yes/No exits, so it must hold a condition: if the book is overdue, work out the fine; otherwise output that there is no fine. Input, calculation and output use parallelograms and rectangles.", 0,
  zfig=fc_fine({'start': '開始', 'end': '結束', 'yes': '是', 'no': '否', 'in': '輸入 日數', 'sub': '罰款 ← 日數 × 2', 'outc': '輸出 罰款', 'outt': '輸出 "沒有罰款"'}),
  efig=fc_fine({'start': 'Start', 'end': 'End', 'yes': 'Yes', 'no': 'No', 'in': 'Input Days', 'sub': 'Fine ← Days × 2', 'outc': 'Output Fine', 'outt': 'Output "No fine"'}))
# Long Q1 (c)(ii): why draft with pseudocode
M("x-d2-pseudo-draft", T, 1, ['偽代碼', '流程圖'], "開發者要趕緊為一個新功能**起草**邏輯，而且估計會多次改動。選用偽代碼而不用流程圖，主要原因是：",
  ["偽代碼是純文字，寫和改都較快", "偽代碼能以圖像清楚顯示控制流程", "電腦可以直接執行偽代碼測試邏輯", "偽代碼有統一語法，所以不會出錯"],
  "偽代碼用簡單文字表達，省時又容易修改；以圖像顯示流程是流程圖的優點。偽代碼不能直接執行，也沒有統一語法。",
  "A developer is **sketching** the logic of a new feature in a hurry and expects to change it many times. The main reason to use pseudocode rather than a flowchart is that:",
  ["it is plain text, so it is quicker to write and change", "it shows the flow of control as a clear picture", "a computer can run it directly to test the logic", "it has one standard syntax, so it has no errors"],
  "Pseudocode uses simple text, so it saves time and is easy to change; showing the flow as a picture is a flowchart's strength. Pseudocode cannot be run directly and has no single standard syntax.", 0)
# Long Q1 (d): dry run that updates an array and counts
F("x-d2-array-double", T, 2, ['空運行', '陣列'], "陣列 W 如下圖（索引由 0 開始）。執行以下算法後，輸出是甚麼？" + code("T ← 0\n設 i 由 0 至 2 執行\n    W[i] ← W[i] * 2\n    如果 W[i] > 10 則\n        T ← T + 1\n輸出 T"),
  "W 變成 [12, 6, 18]；12 和 18 大於 10，所以 T = 2。",
  "Array W is shown below (indexes start at 0). What does the algorithm below output?" + code("T ← 0\nfor i from 0 to 2 do\n    W[i] ← W[i] * 2\n    if W[i] > 10 then\n        T ← T + 1\noutput T"),
  "W becomes [12, 6, 18]; 12 and 18 are greater than 10, so T = 2.", ['2'],
  fig=svg(400, 110, [
      txt(60, 64, 'W', bold=True, fill='#e8b04a', size=16),
      '<rect x="90" y="34" width="80" height="48" fill="#1d2130" stroke="currentColor" stroke-width="2"/>',
      '<rect x="170" y="34" width="80" height="48" fill="#1d2130" stroke="currentColor" stroke-width="2"/>',
      '<rect x="250" y="34" width="80" height="48" fill="#1d2130" stroke="currentColor" stroke-width="2"/>',
      txt(130, 64, '6', size=16), txt(210, 64, '3', size=16), txt(290, 64, '9', size=16),
      txt(130, 102, '[0]', size=13, fill='#6fb3ff'), txt(210, 102, '[1]', size=13, fill='#6fb3ff'), txt(290, 102, '[2]', size=13, fill='#6fb3ff')]))
# Long Q2 (a): which value suits the integer type
M("x-d2-which-integer", T, 1, ['數據類型'], "校巴系統記錄每一程車的資料。以下哪一個值最適合用**整數**類型儲存？",
  ["車上學生人數，例如 38", "路線編號，例如 `R-12`", "行車距離，例如 14.6 公里", "是否有冷氣，例如 TRUE"],
  "人數是沒有小數的整數；路線編號含字母和符號，用字串；14.6 有小數，用實數；TRUE 是布爾值。",
  "A school-bus system records each trip. Which value is best stored as an **integer**?",
  ["Students on board, e.g. 38", "Route code, e.g. `R-12`", "Distance driven, e.g. 14.6 km", "Air-conditioned or not, e.g. TRUE"],
  "A head count is a whole number; the route code has a letter and a dash (string); 14.6 has decimals (real); TRUE is a Boolean.", 0)
# Long Q2 (b)(i): fill in the connective from De Morgan's first law
F("x-d2-demorgan-fill", T, 1, ['布爾運算', '德摩根定律'], "按德摩根第一定律完成算式：`NOT (Motion OR Presenting)` = `NOT Motion ____ NOT Presenting`。空格應填哪一個邏輯運算子？",
  "NOT (A OR B) = NOT A AND NOT B，所以填 AND。",
  "Complete the expression using De Morgan's first law: `NOT (Motion OR Presenting)` = `NOT Motion ____ NOT Presenting`. Which logical operator goes in the blank?",
  "NOT (A OR B) = NOT A AND NOT B, so the answer is AND.", ['AND', '與'])
# Long Q2 (b)(ii): evaluating the gate condition
YN("x-d2-gate-eval", T, 2, ['布爾運算'], "課室投影機在 `NOT (Motion OR Presenting)` 為 TRUE 時進入待機。現在沒有人走動（Motion = FALSE），但老師正在播放簡報（Presenting = TRUE）。投影機會進入待機嗎？",
   "Motion OR Presenting = FALSE OR TRUE = TRUE，NOT TRUE = FALSE，所以不會待機。只要其中一個是 TRUE，NOT (… OR …) 便是 FALSE。",
   "A classroom projector goes to standby when `NOT (Motion OR Presenting)` is TRUE. Nobody is moving (Motion = FALSE), but the teacher is showing slides (Presenting = TRUE). Does the projector go to standby?",
   "Motion OR Presenting = FALSE OR TRUE = TRUE, and NOT TRUE = FALSE, so no standby. If either one is TRUE, NOT (… OR …) is FALSE.", False)
# Long Q2 (c)(i): exits of a decision symbol
F("x-d2-diamond-exits", T, 1, ['流程圖'], "流程圖中表示「收費是否超過 $100？」的判斷符號（菱形），通常有多少條離開它的路線（出口）？",
  "判斷符號有一個入口和兩個出口，分別標示「是」和「否」。",
  "In a flowchart, the decision symbol (diamond) for 'Is the fee more than $100?' normally has how many paths leaving it (exits)?",
  "A decision symbol has one way in and two ways out, labelled Yes and No.", ['2', '兩', '二', 'two'])
# Long Q2 (c)(ii): pseudocode is quicker to draft
M("x-d2-pseudo-quicker", T, 2, ['流程圖', '偽代碼'], "付款邏輯仍在草擬階段，預計會經常修改。用流程圖而不用偽代碼來草擬，主要的缺點是：",
  ["每次修改都要重新繪畫符號和箭咀", "流程圖不能表示判斷", "流程圖不能表示重複（迴圈）", "流程圖只有程式員才看得明白"],
  "流程圖可以表示判斷和迴圈，而且圖像化，非程式員也較易看懂；它的缺點是繪畫和修改費時，所以草擬時多用偽代碼。",
  "The payment logic is still being drafted and is expected to change often. The main drawback of drafting it as a flowchart rather than in pseudocode is that:",
  ["every change means redrawing symbols and arrows", "a flowchart cannot show decisions", "a flowchart cannot show repetition (loops)", "only programmers can understand a flowchart"],
  "A flowchart can show decisions and loops, and being visual it is often easier for non-programmers; its drawback is that drawing and editing take time, which is why drafts are often in pseudocode.", 0)
# Long Q2 (d): dry run with a condition inside a loop over an array
F("x-d2-sum-if", T, 2, ['空運行', '陣列', '選擇'], "陣列 G 的內容是 `[15, 32, 8, 50, 30]`，索引由 0 開始。執行以下算法後，輸出是甚麼？" + code("R ← 0\n設 i 由 0 至 4 執行\n    如果 G[i] >= 30 則\n        R ← R + G[i]\n輸出 R"),
  "只加上不少於 30 的值：32 + 50 + 30 = 112。注意 30 >= 30 成立，要計算在內。",
  "Array G holds `[15, 32, 8, 50, 30]` with indexes starting at 0. What does the algorithm below output?" + code("R ← 0\nfor i from 0 to 4 do\n    if G[i] >= 30 then\n        R ← R + G[i]\noutput R"),
  "Only values of at least 30 are added: 32 + 50 + 30 = 112. Note that 30 >= 30 is true, so 30 counts.", ['112'])


# ---------------------------------------------------------------- Chapter 3: algorithm design (II)
def fc_nested(L):
    # our own nested-decision flowchart: N MOD 3 = 0 ? -> X ; else N < 20 ? -> Y ; else Z
    b = [term(90, 22, 100, 30, L['start']),
         arrow([(90, 37), (90, 56)]),
         io(90, 72, 110, 32, L['in']),
         arrow([(90, 88), (90, 113)]),
         dec(90, 145, 160, 64, 'N MOD 3 = 0 ?'),
         arrow([(90, 177), (90, 214)], L['yes'], 100, 200),
         io(90, 230, 104, 32, L['out'] + ' "X"'),
         arrow([(170, 145), (235, 145)], L['no'], 180, 137),
         dec(300, 145, 130, 64, 'N < 20 ?'),
         arrow([(300, 177), (300, 214)], L['yes'], 310, 200),
         io(300, 230, 104, 32, L['out'] + ' "Y"'),
         arrow([(365, 145), (450, 145), (450, 214)], L['no'], 375, 137),
         io(450, 230, 104, 32, L['out'] + ' "Z"'),
         arrow([(90, 246), (90, 292), (248, 292)]),
         arrow([(300, 246), (300, 277)]),
         arrow([(450, 246), (450, 292), (352, 292)]),
         term(300, 292, 100, 28, L['end'])]
    return svg(530, 312, b)


def arr_fig(name, vals, hi=None, w=520, start=0):
    # our own array diagram: one row of boxes with zero-based (or given) indexes underneath
    n = len(vals); bw = min(64, (w - 110) // n); x0 = 80
    b = [txt(40, 58, name, bold=True, fill='#e8b04a', size=16)]
    hi = hi or set()
    for i, v in sorted(enumerate(vals), key=lambda iv: iv[0] in hi):  # highlighted boxes last, so their border is on top
        col = '#ff7a5a' if i in hi else 'currentColor'
        b.append('<rect x="%d" y="30" width="%d" height="44" fill="#1d2130" stroke="%s" stroke-width="%d"/>' % (x0 + i * bw, bw, col, 3 if i in hi else 2))
        b.append(txt(x0 + i * bw + bw / 2, 58, str(v), size=15))
        b.append(txt(x0 + i * bw + bw / 2, 94, '[%d]' % (i + start), size=13, fill='#6fb3ff'))
    return svg(w, 108, b)


M("x-d3-rotate-three", T, 2, ['空運行', '變數'], "執行以下偽代碼後，A、B、C 的值分別是甚麼？" + code("A ← 1\nB ← 2\nC ← 3\nT ← A\nA ← B\nB ← C\nC ← T"),
  ["A = 2，B = 3，C = 1", "A = 3，B = 1，C = 2", "A = 2，B = 3，C = 3", "A = 1，B = 2，C = 3"],
  "T 先保存 A 的 1；A 取 B 的 2，B 取 C 的 3，最後 C 取回 T 的 1。三個值向左輪轉了一位。",
  "After the pseudocode below runs, what are A, B and C?" + code("A ← 1\nB ← 2\nC ← 3\nT ← A\nA ← B\nB ← C\nC ← T"),
  ["A = 2, B = 3, C = 1", "A = 3, B = 1, C = 2", "A = 2, B = 3, C = 3", "A = 1, B = 2, C = 3"],
  "T first keeps A's 1; A takes B's 2, B takes C's 3, and C gets the 1 back from T. The three values rotate one place to the left.", 0)
M("x-d3-flow-nested", T, 2, ['流程圖', '選擇'], "按下面的流程圖，輸入 N = 25 時，輸出是甚麼？",
  ["Z", "X", "Y", "Y 和 Z"],
  "25 ÷ 3 餘 1，第一個判斷為否；25 < 20 也為否，所以只輸出 Z。每次只會走其中一條路線。",
  "Following the flowchart below, what is output when N = 25 is input?",
  ["Z", "X", "Y", "Y and Z"],
  "25 ÷ 3 leaves remainder 1, so the first decision is No; 25 < 20 is also No, so only Z is output. Only one path is ever taken.", 0,
  zfig=fc_nested({'start': '開始', 'end': '結束', 'yes': '是', 'no': '否', 'in': '輸入 N', 'out': '輸出'}),
  efig=fc_nested({'start': 'Start', 'end': 'End', 'yes': 'Yes', 'no': 'No', 'in': 'Input N', 'out': 'Output'}))
F("x-d3-while-double", T, 2, ['迴圈', '空運行'], "以下偽代碼會輸出多少個「@」？" + code("C ← 3\n當 C < 50 執行\n    輸出 \"@\"\n    C ← C * 2"),
  "C 依次是 3、6、12、24、48，都小於 50，共輸出 5 個；C 變成 96 時停止。",
  "How many '@' does the pseudocode below output?" + code("C ← 3\nwhile C < 50 do\n    output \"@\"\n    C ← C * 2"),
  "C takes 3, 6, 12, 24, 48, all below 50, so 5 are output; it stops when C becomes 96.", ['5'])
M("x-d3-repeat-once", T, 2, ['迴圈', '後測試'], "執行以下偽代碼後，輸出是甚麼？" + code("K ← 50\n重複\n    K ← K - 8\n直至 K < 60\n輸出 K"),
  ["42", "50", "34", "沒有輸出"],
  "repeat…until 是後測試迴圈，最少執行一次：K = 42，然後才檢查 42 < 60 成立而停止。以為條件一開始已成立便不執行，會誤選 50。",
  "What is the output of the pseudocode below?" + code("K ← 50\nrepeat\n    K ← K - 8\nuntil K < 60\noutput K"),
  ["42", "50", "34", "Nothing"],
  "repeat…until is a post-test loop, so the body runs at least once: K = 42, and only then is 42 < 60 checked and the loop stops. Thinking the loop is skipped because the condition already holds gives 50.", 0)
F("x-d3-odd-sum", T, 1, ['迴圈', '空運行'], "執行以下偽代碼後，輸出是甚麼？" + code("T ← 0\n設 i 由 0 至 4 執行\n    T ← T + (2 * i + 1)\n輸出 T"),
  "加入的數依次是 1、3、5、7、9，總和 25。",
  "What is the output of the pseudocode below?" + code("T ← 0\nfor i from 0 to 4 do\n    T ← T + (2 * i + 1)\noutput T"),
  "The values added are 1, 3, 5, 7, 9, which sum to 25.", ['25'])
M("x-d3-until-and", T, 3, ['迴圈', '德摩根定律'], "迴圈「重複 … 直至 (A = 0) AND (B > 9)」要改寫成「當 ____ 執行 …」，並保持相同邏輯（假設最少執行一次）。空格應填：",
  ["`(A <> 0) OR (B <= 9)`", "`(A <> 0) AND (B <= 9)`", "`(A = 0) OR (B > 9)`", "`(A <> 0) OR (B < 9)`"],
  "while 的條件是停止條件的相反：NOT ((A = 0) AND (B > 9)) = (A <> 0) OR (B <= 9)（德摩根定律，AND 變 OR）。B > 9 的相反是 B <= 9，不是 B < 9。",
  "The loop 'repeat … until (A = 0) AND (B > 9)' is rewritten as 'while ____ do …' with the same logic (assume it runs at least once). The blank should be:",
  ["`(A <> 0) OR (B <= 9)`", "`(A <> 0) AND (B <= 9)`", "`(A = 0) OR (B > 9)`", "`(A <> 0) OR (B < 9)`"],
  "The while condition is the opposite of the stop condition: NOT ((A = 0) AND (B > 9)) = (A <> 0) OR (B <= 9) by De Morgan's law (AND becomes OR). The opposite of B > 9 is B <= 9, not B < 9.", 0)
F("x-d3-fill-array-last", T, 2, ['陣列', '空運行'], "陣列 V 有 6 個元素，索引由 0 開始。執行以下偽代碼後，V 的**最後一個**元素是多少？" + code("設 i 由 0 至 5 執行\n    V[i] ← 10 - 2 * i"),
  "6 個元素的最後一個索引是 5，V[5] = 10 − 2 × 5 = 0。",
  "Array V has 6 elements with indexes starting at 0. After the pseudocode below runs, what is the **last** element of V?" + code("for i from 0 to 5 do\n    V[i] ← 10 - 2 * i"),
  "With 6 elements the last index is 5, so V[5] = 10 − 2 × 5 = 0.", ['0'])
M("x-d3-min-condition", T, 1, ['陣列', '最小值'], "以下算法要找出陣列 A（N 個元素，索引由 0 開始）中的**最小值**。〈缺失部分〉應填：" + code("Min ← A[0]\n設 i 由 1 至 N - 1 執行\n    如果 〈缺失部分〉 則\n        Min ← A[i]\n輸出 Min"),
  ["`A[i] < Min`", "`A[i] > Min`", "`A[i] = Min`", "`Min < A[i]`"],
  "遇到比現時最小值更小的元素才更新 Min；`A[i] > Min` 和 `Min < A[i]` 其實相同，都會找出最大值。",
  "The algorithm below should find the **smallest** value in array A (N elements, indexes from 0). The <missing part> should be:" + code("Min ← A[0]\nfor i from 1 to N - 1 do\n    if <missing part> then\n        Min ← A[i]\noutput Min"),
  ["`A[i] < Min`", "`A[i] > Min`", "`A[i] = Min`", "`Min < A[i]`"],
  "Min is updated only when an element is smaller than the current minimum; `A[i] > Min` and `Min < A[i]` mean the same thing and would find the largest.", 0)
M("x-d3-insert-loop", T, 3, ['陣列', '插入'], "陣列 A 現有 N 個數據（索引 0 至 N − 1），A[N] 是空位。要在位置 P 插入新數據，須先把 A[P] 至 A[N − 1] 向右移一格。以下哪一個迴圈正確？",
  ["設 i 由 N 下至 P + 1 執行：A[i] ← A[i - 1]", "設 i 由 P + 1 至 N 執行：A[i] ← A[i - 1]", "設 i 由 N 下至 P + 1 執行：A[i - 1] ← A[i]", "設 i 由 N - 1 下至 P 執行：A[i] ← A[i - 1]"],
  "向右移要由最後一個開始，逐個向後搬，才不會覆蓋未搬的數據；由前面開始會把 A[P] 一直複製到尾。範圍差一格則會把 A[P − 1] 抄進 A[P]，並遺失最後一項。",
  "Array A holds N items (indexes 0 to N − 1) and A[N] is free. To insert a new item at position P, A[P] to A[N − 1] must first move one place right. Which loop is correct?",
  ["for i from N down to P + 1: A[i] ← A[i - 1]", "for i from P + 1 to N: A[i] ← A[i - 1]", "for i from N down to P + 1: A[i - 1] ← A[i]", "for i from N - 1 down to P: A[i] ← A[i - 1]"],
  "Shifting right must start from the last item and move each one back, so nothing is overwritten before it moves; starting from the front copies A[P] all the way to the end. A range one place off copies A[P − 1] into A[P] and loses the last item.", 0)
M("x-d3-delete-loop", T, 3, ['陣列', '刪除'], "陣列 B 如下圖，有 6 個元素（索引 0 至 5）。要刪除 B[1]（紅框）並把後面的元素向左移以填補空位，以下哪一個迴圈正確？",
  ["設 i 由 1 至 4 執行：B[i] ← B[i + 1]", "設 i 由 1 至 5 執行：B[i] ← B[i + 1]", "設 i 由 4 下至 1 執行：B[i] ← B[i + 1]", "設 i 由 1 至 4 執行：B[i + 1] ← B[i]"],
  "向左移要由被刪除的位置開始向後做：B[1] ← B[2] … B[4] ← B[5]。i 到 5 會讀取不存在的 B[6]；由後向前做會把同一個值複製多次。",
  "Array B below has 6 elements (indexes 0 to 5). To delete B[1] (red box) and move the later elements left to close the gap, which loop is correct?",
  ["for i from 1 to 4: B[i] ← B[i + 1]", "for i from 1 to 5: B[i] ← B[i + 1]", "for i from 4 down to 1: B[i] ← B[i + 1]", "for i from 1 to 4: B[i + 1] ← B[i]"],
  "Shifting left must start at the deleted position and work forwards: B[1] ← B[2] … B[4] ← B[5]. Going to i = 5 reads B[6], which does not exist; working backwards copies one value several times.", 0,
  fig=arr_fig('B', [4, 9, 1, 7, 3, 8], hi={1}))
M("x-d3-purpose-maxpos", T, 2, ['陣列', '算法'], "陣列 D 有 K 個元素（索引由 0 開始）。以下算法用來：" + code("p ← 0\n設 i 由 1 至 K - 1 執行\n    如果 D[i] > D[p] 則\n        p ← i\n輸出 p"),
  ["找出最大值所在的索引", "找出最大值本身", "找出最小值所在的索引", "找出最後一個元素的索引"],
  "p 記錄的是索引而不是數值；每遇到更大的 D[i] 便更新 p，所以輸出最大值的位置。",
  "Array D has K elements (indexes from 0). The algorithm below is used to:" + code("p ← 0\nfor i from 1 to K - 1 do\n    if D[i] > D[p] then\n        p ← i\noutput p"),
  ["find the index of the largest value", "find the largest value itself", "find the index of the smallest value", "find the index of the last element"],
  "p stores an index, not a value; it is updated whenever a larger D[i] appears, so it outputs where the largest value is.", 0)
M("x-d3-prefix-sum", T, 2, ['陣列', '空運行'], "以下偽代碼執行完畢後，A 存有甚麼？" + code("A ← [5, 2, 8, 1]\n設 i 由 1 至 3 執行\n    A[i] ← A[i] + A[i - 1]"),
  ["[5, 7, 15, 16]", "[5, 7, 10, 9]", "[7, 10, 9, 1]", "[5, 7, 15, 1]"],
  "A[i − 1] 已在上一輪更新：A[1] = 2 + 5 = 7，A[2] = 8 + 7 = 15，A[3] = 1 + 15 = 16（累計和）。[5, 7, 10, 9] 錯用了原本的值。",
  "After the pseudocode below runs, what does array A hold?" + code("A ← [5, 2, 8, 1]\nfor i from 1 to 3 do\n    A[i] ← A[i] + A[i - 1]"),
  ["[5, 7, 15, 16]", "[5, 7, 10, 9]", "[7, 10, 9, 1]", "[5, 7, 15, 1]"],
  "A[i − 1] was already updated in the previous round: A[1] = 2 + 5 = 7, A[2] = 8 + 7 = 15, A[3] = 1 + 15 = 16 (running totals). [5, 7, 10, 9] wrongly uses the original values.", 0)
F("x-d3-trace-start-third", T, 2, ['追蹤表', '空運行'], "以下偽代碼中，當 i 剛變成 3、**迴圈內的語句還未執行**時，T 的值是多少？" + code("T ← 0\n設 i 由 1 至 4 執行\n    T ← T * 2 + i"),
  "i = 1 後 T = 0 × 2 + 1 = 1；i = 2 後 T = 1 × 2 + 2 = 4。i = 3 的語句執行前，T 仍是 4。",
  "In the pseudocode below, what is T when i has just become 3 but **the loop body has not yet run** for it?" + code("T ← 0\nfor i from 1 to 4 do\n    T ← T * 2 + i"),
  "After i = 1, T = 0 × 2 + 1 = 1; after i = 2, T = 1 × 2 + 2 = 4. Before the body runs for i = 3, T is still 4.", ['4'])
M("x-d3-bug-increment", T, 3, ['除錯', '迴圈'], "以下偽代碼原意是計算 1 × 2 × 3 × 4 × 5 × 6 = 720，但輸出了 5040。原因是：" + code("P ← 1\ni ← 1\n當 i <= 6 執行\n    i ← i + 1\n    P ← P * i\n輸出 P"),
  ["i 先加 1 才相乘，乘了 2 至 7", "P 的初始值應為 0 而不是 1", "條件應為 i < 6 而不是 i <= 6", "i 的初始值應為 0 而不是 1"],
  "i 先加 1 才相乘，所以乘的是 2、3、…、7 = 5040，應把兩行對調。P 由 0 開始結果永遠是 0；i < 6 只會乘 2 至 6；i 由 0 開始仍會乘到 7。",
  "The pseudocode below should work out 1 × 2 × 3 × 4 × 5 × 6 = 720, but it outputs 5040. Why?" + code("P ← 1\ni ← 1\nwhile i <= 6 do\n    i ← i + 1\n    P ← P * i\noutput P"),
  ["i goes up before multiplying, so 2 to 7 are used", "P should start at 0, not 1", "The condition should be i < 6, not i <= 6", "i should start at 0, not 1"],
  "i goes up before the multiplication, so it multiplies 2, 3, …, 7 = 5040; swap the two lines. P starting at 0 always gives 0; i < 6 multiplies only 2 to 6; i starting at 0 still reaches 7.", 0)
F("x-d3-function-chain", T, 2, ['模組化', '函數'], "函數 `F(x, y)` 傳回 `x - 2 * y`。執行以下主程式後，輸出是甚麼？" + code("R ← F(20, 3)\nR ← F(R, R - 10)\n輸出 R"),
  "F(20, 3) = 20 − 6 = 14；R − 10 = 4，F(14, 4) = 14 − 8 = 6。",
  "The function `F(x, y)` returns `x - 2 * y`. What does the main program below output?" + code("R ← F(20, 3)\nR ← F(R, R - 10)\noutput R"),
  "F(20, 3) = 20 − 6 = 14; R − 10 = 4, and F(14, 4) = 14 − 8 = 6.", ['6'])
# Short Q1(a): completing a selection condition
M("x-d3-cond-height", T, 1, ['選擇', '條件'], "博物館門票是 $60，身高**低於** 1.2 米的小童免費。以下偽代碼的空格應填：" + code("price ← 60\n輸入 height\n如果 ____ 則\n    price ← 0\n輸出 price"),
  ["`height < 1.2`", "`height > 1.2`", "`height >= 1.2`", "`height <= 1.2`"],
  "「低於 1.2 米」即 height < 1.2；剛好 1.2 米不算低於，所以不用 <=。",
  "A museum ticket is $60, and children **shorter than** 1.2 m go free. The blank in the pseudocode below should be:" + code("price ← 60\ninput height\nif ____ then\n    price ← 0\noutput price"),
  ["`height < 1.2`", "`height > 1.2`", "`height >= 1.2`", "`height <= 1.2`"],
  "'Shorter than 1.2 m' is height < 1.2; exactly 1.2 m is not shorter, so <= is not used.", 0)
# Short Q1(b): adding an else-if branch with a range
M("x-d3-elseif-range", T, 2, ['選擇', '條件'], "承上題，博物館再加一項：60 至 64 歲（包括 60 和 64）的參觀者付七折。應加入哪一句「否則如果」？",
  ["`否則如果 (age >= 60) AND (age <= 64) 則 price ← price * 0.7`", "`否則如果 (age >= 60) OR (age <= 64) 則 price ← price * 0.7`", "`否則如果 (age > 60) AND (age < 64) 則 price ← price * 0.7`", "`否則如果 (age >= 60) AND (age <= 64) 則 price ← price - 0.7`"],
  "兩個條件要同時成立用 AND，包括兩端用 >= 和 <=；七折是原價乘 0.7，不是減 0.7。用 OR 會令所有年齡都成立。",
  "Following on, the museum adds: visitors aged 60 to 64 (60 and 64 included) pay 70%. Which 'else if' line should be added?",
  ["`else if (age >= 60) AND (age <= 64) then price ← price * 0.7`", "`else if (age >= 60) OR (age <= 64) then price ← price * 0.7`", "`else if (age > 60) AND (age < 64) then price ← price * 0.7`", "`else if (age >= 60) AND (age <= 64) then price ← price - 0.7`"],
  "Both conditions must hold, so use AND, with >= and <= to include the ends; 70% means the price times 0.7, not minus 0.7. With OR every age would match.", 0)
# Short Q2(a): while condition to keep going until a goal is reached
M("x-d3-while-goal", T, 1, ['迴圈', '條件'], "小明儲錢，目標是 $1000。程式要一直讀入每次存款，直至達到目標。空格應填：" + code("saved ← 0\ntarget ← 1000\n當 ____ 執行\n    輸入 deposit\n    saved ← saved + deposit"),
  ["`saved < target`", "`saved >= target`", "`saved = target`", "`saved <> target`"],
  "未達目標（saved < target）時繼續。`saved >= target` 是停止條件，一開始便不成立；`saved <> target` 在總額跳過剛好 1000 時永不停止。",
  "Ming is saving towards a $1000 target. The program keeps reading each deposit until the target is reached. The blank should be:" + code("saved ← 0\ntarget ← 1000\nwhile ____ do\n    input deposit\n    saved ← saved + deposit"),
  ["`saved < target`", "`saved >= target`", "`saved = target`", "`saved <> target`"],
  "Keep going while the target is not reached (saved < target). `saved >= target` is the stop condition and is false at the start; `saved <> target` never stops if the total jumps past exactly 1000.", 0)
# Short Q2(b): where the final output goes
M("x-d3-output-after-loop", T, 1, ['迴圈'], "承上題，要在達到目標後**只顯示一次**最終儲蓄額，`輸出 saved` 應放在哪裏？",
  ["迴圈結束之後", "迴圈內、輸入存款之前", "迴圈內、加上存款之後", "迴圈開始之前"],
  "放在迴圈內會每次存款都輸出；放在迴圈前則只會輸出 0。放在迴圈後才會在達標後輸出一次。",
  "Following on: to show the final savings **only once**, after the target is reached, where should `output saved` go?",
  ["After the loop ends", "In the loop, before the input", "In the loop, after the adding", "Before the loop starts"],
  "Inside the loop it would print after every deposit; before the loop it would just print 0. After the loop it prints once, when the target is met.", 0)
# Short Q3(a): looping over an array and outputting matching items
F("x-d3-output-indexes", T, 2, ['陣列', '迴圈'], "陣列 S 如下圖。執行以下偽代碼後，依次寫出所有輸出（不用空格，例如 `135`）。" + code("設 i 由 0 至 5 執行\n    如果 S[i] >= 30 則\n        輸出 i"),
  "S[0] = 31、S[2] = 30、S[3] = 35、S[5] = 30 都不少於 30，輸出的是索引 0、2、3、5。",
  "Array S is shown below. After the pseudocode below runs, write all the outputs in order with no spaces (e.g. `135`)." + code("for i from 0 to 5 do\n    if S[i] >= 30 then\n        output i"),
  "S[0] = 31, S[2] = 30, S[3] = 35 and S[5] = 30 are at least 30, so the indexes 0, 2, 3, 5 are output.", ['0235', '0,2,3,5'],
  fig=arr_fig('S', [31, 28, 30, 35, 27, 30]))
# Short Q3(b): updating one array element
M("x-d3-update-element", T, 1, ['陣列'], "陣列 S 的索引由 0 開始。以下哪一句把 S 的**第四個**元素改為 33？",
  ["`S[3] ← 33`", "`S[4] ← 33`", "`33 ← S[3]`", "`S[3] ← S[4]`"],
  "索引由 0 開始，第四個元素是 S[3]；賦值時要被改的元素寫在箭咀左邊，新值寫在右邊。",
  "Array S has indexes starting at 0. Which statement changes the **fourth** element of S to 33?",
  ["`S[3] ← 33`", "`S[4] ← 33`", "`33 ← S[3]`", "`S[3] ← S[4]`"],
  "With indexes from 0 the fourth element is S[3]; in an assignment the element being changed goes on the left of the arrow and the new value on the right.", 0)
# Short Q4(a): effect of a logic error (OR instead of AND)
M("x-d3-or-bug-effect", T, 2, ['除錯', '邏輯錯誤'], "程式應在分數介乎 0 至 100（包括兩端）時輸出「有效」，但寫成：" + code("如果 score >= 0 OR score <= 100 則\n    輸出 \"有效\"") + "\n\n以下哪一個輸入會被這段程式**錯誤地**當作有效？",
  ["150", "50", "0", "100"],
  "用了 OR，只要其中一個條件成立便算有效；150 >= 0 成立，所以被錯誤接受。0、50、100 本來就有效。應改用 AND。",
  "A program should output 'Valid' when a score is from 0 to 100 (both included), but it was written as:" + code("if score >= 0 OR score <= 100 then\n    output \"Valid\"") + "\n\nWhich input is **wrongly** treated as valid by this code?",
  ["150", "50", "0", "100"],
  "With OR, either condition being true is enough; 150 >= 0 is true, so it is wrongly accepted. 0, 50 and 100 really are valid. AND should be used.", 0)
# Short Q4(b): the corrected range condition
M("x-d3-correct-range", T, 1, ['選擇', '條件'], "兒童票適用於 3 至 11 歲（包括 3 和 11）。以下哪一個條件正確？",
  ["`(age >= 3) AND (age <= 11)`", "`(age > 3) AND (age < 11)`", "`(age >= 3) OR (age <= 11)`", "`(age > 3) OR (age < 11)`"],
  "範圍兩端都包括，用 >= 和 <=；兩個條件要同時成立，用 AND。",
  "A child ticket is for ages 3 to 11 (3 and 11 included). Which condition is correct?",
  ["`(age >= 3) AND (age <= 11)`", "`(age > 3) AND (age < 11)`", "`(age >= 3) OR (age <= 11)`", "`(age > 3) OR (age < 11)`"],
  "Both ends are included, so use >= and <=; both conditions must hold, so use AND.", 0)
# Short Q5(a): the return statement of a function
F("x-d3-return-stmt", T, 1, ['函數', '模組化'], "完成以下函數，使它把計算結果交回呼叫它的程式。空格應填甚麼語句？" + code("函數 area(r)\n    a ← 3.14 * r * r\n    ____"),
  "函數要用「傳回」把結果交回呼叫者，即 `傳回 a`（return a）。",
  "Complete the function below so it hands its result back to the program that called it. What statement goes in the blank?" + code("function area(r)\n    a ← 3.14 * r * r\n    ____"),
  "A function uses return to hand its result back to the caller: `return a`.", ['return a', '傳回 a', '返回 a', 'return(a)'])
# Short Q5(b): calling a function and storing the result
M("x-d3-call-function", T, 1, ['函數', '模組化'], "函數 `km_to_m(km)` 傳回公里數換算成的米數。以下哪一句正確地以 3.5 呼叫這個函數，並把結果存入變數 `dist`？",
  ["`dist ← km_to_m(3.5)`", "`km_to_m(dist) ← 3.5`", "`dist ← km_to_m(km)`", "`km_to_m(3.5) ← dist`"],
  "呼叫時把 3.5 放入括號作為參數，傳回值放在箭咀右邊，再賦值給左邊的 dist；`km_to_m(km)` 沒有傳入 3.5。",
  "The function `km_to_m(km)` returns a distance in km converted to metres. Which line correctly calls it with 3.5 and stores the result in the variable `dist`?",
  ["`dist ← km_to_m(3.5)`", "`km_to_m(dist) ← 3.5`", "`dist ← km_to_m(km)`", "`km_to_m(3.5) ← dist`"],
  "The call passes 3.5 in brackets as the argument; the returned value is on the right of the arrow and is assigned to dist on the left; `km_to_m(km)` never passes 3.5.", 0)
# Long Q1: inserting into a sorted array (our own data)
M("x-d3-insert-first-move", T, 2, ['陣列', '插入'], "陣列 R（下圖，索引由 0 開始）有 5 個由小至大排列的數，R[5] 是空位。要把 40 插入 R[3]（紅框），須先把部分數據向右移。**第一個**要移動的是哪一個？",
  ["58：由 R[4] 移到 R[5]", "47：由 R[3] 移到 R[4]", "31：由 R[2] 移到 R[3]", "12：由 R[0] 移到 R[1]"],
  "要由最後一個開始移，58 先移到空位 R[5]；若先把 47 移到 R[4]，58 便會被覆蓋而遺失。31 和 12 在插入位置之前，根本不用移。",
  "Array R (below, indexes from 0) holds 5 numbers in ascending order, and R[5] is free. To insert 40 at R[3] (red box), some data must first move right. Which item moves **first**?",
  ["58: from R[4] to R[5]", "47: from R[3] to R[4]", "31: from R[2] to R[3]", "12: from R[0] to R[1]"],
  "Moving must start from the last item, so 58 goes to the free R[5] first; moving 47 into R[4] first would overwrite and lose 58. 31 and 12 are before the insert position and do not move at all.", 0,
  fig=arr_fig('R', [12, 25, 31, 47, 58, '—'], hi={3}))
F("x-d3-insert-bound", T, 2, ['陣列', '插入'], "承上題，移位和插入的偽代碼如下。空格應填哪一個數字？" + code("P ← 3\n設 i 由 5 下至 ____ 執行\n    R[i] ← R[i - 1]\nR[P] ← 40\nN ← N + 1"),
  "要移動的是 R[3] 和 R[4]，即 R[5] ← R[4]、R[4] ← R[3]，所以 i 由 5 下至 4（P + 1）。",
  "Following on, the shift-and-insert pseudocode is below. What number goes in the blank?" + code("P ← 3\nfor i from 5 down to ____ do\n    R[i] ← R[i - 1]\nR[P] ← 40\nN ← N + 1"),
  "R[3] and R[4] must move, i.e. R[5] ← R[4] and R[4] ← R[3], so i goes from 5 down to 4 (P + 1).", ['4', 'P+1'])
M("x-d3-insert-count", T, 1, ['陣列', '插入'], "承上題，插入後執行 `N ← N + 1`。這句的作用是：",
  ["把數據數目由 5 更新為 6", "記錄 40 被放在哪一個索引", "把插入位置 P 向右移一格", "令移位迴圈多執行一次"],
  "N 記錄陣列中有多少個數據；插入一個新數據後，數目要加 1。插入位置記在 P，與 N 無關。",
  "Following on, after inserting, `N ← N + 1` runs. What does it do?",
  ["Updates the item count from 5 to 6", "Records the index where 40 was put", "Moves the insert position P right", "Makes the shift loop run once more"],
  "N keeps count of the items in the array; after inserting one more item the count goes up by 1. The insert position is kept in P, not N.", 0)
F("x-d3-insert-trace", T, 3, ['陣列', '追蹤表'], "承上題，移位迴圈完成後、**寫入 40 之前**，R[3]、R[4]、R[5] 依次是甚麼？（以逗號分隔，例如 `1,2,3`）",
  "i = 5：R[5] ← R[4] = 58；i = 4：R[4] ← R[3] = 47。R[3] 仍是 47（還未寫入 40），所以是 47, 47, 58。",
  "Following on: after the shift loop has finished but **before 40 is written**, what are R[3], R[4] and R[5]? (Separate with commas, e.g. `1,2,3`)",
  "i = 5: R[5] ← R[4] = 58; i = 4: R[4] ← R[3] = 47. R[3] is still 47 (40 is not written yet), so 47, 47, 58.", ['47,47,58', '47 47 58', '[47,47,58]'])
# Long Q2: a counting loop with a capacity limit (our own scenario)
STUDY = ("free ← 3\n輸入 id\n當 ____ AND id <> 0 執行\n    輸出 id & \" 已安排座位\"\n    free ← free - 1\n    輸入 id",
         "free ← 3\ninput id\nwhile ____ AND id <> 0 do\n    output id & \" seated\"\n    free ← free - 1\n    input id")
M("x-d3-capacity-cond", T, 1, ['迴圈', '條件'], "自修室尚餘 3 個空位。程式逐一讀入排隊同學的學生編號，輸入 0 代表沒有人排隊。空格應填：" + code(STUDY[0]),
  ["`free > 0`", "`free >= 0`", "`free < 3`", "`free = 0`"],
  "仍有空位即 free > 0；用 free >= 0 會在空位已是 0 時仍多安排一人，令 free 變成 −1。",
  "A study room has 3 free seats left. The program reads the student numbers of the students queueing, one by one; 0 means nobody is waiting. The blank should be:" + code(STUDY[1]),
  ["`free > 0`", "`free >= 0`", "`free < 3`", "`free = 0`"],
  "Seats remain while free > 0; with free >= 0 it would seat one more student when free is already 0, making free −1.", 0)
F("x-d3-capacity-count", T, 2, ['迴圈', '空運行'], "承上題（空格已填 `free > 0`）。依次輸入 `15`、`8`、`23`、`4`、`0`，「已安排座位」一共輸出多少次？",
  "15、8、23 各得一個座位，free 由 3 變成 0；之後 free > 0 不成立，迴圈結束，4 和 0 都不會被處理。",
  "Following on (the blank is `free > 0`). The inputs are `15`, `8`, `23`, `4`, `0` in that order. How many times is 'seated' output?",
  "15, 8 and 23 each get a seat and free goes from 3 to 0; then free > 0 is false and the loop ends, so 4 and 0 are never handled.", ['3'])
M("x-d3-capacity-tests", T, 2, ['測試數據'], "承上題，要測試「已滿」的判斷，以下哪一組 `free` 的值依次是正常、邊界和無效的測試數據？",
  ["1、0、−1", "3、2、1", "0、−1、−2", "0、3、6"],
  "free = 1 是仍有空位的正常情況；0 是剛好坐滿的邊界；−1 不可能出現，是無效數據。3、2、1 欠缺邊界和無效數據；0、−1、−2 欠缺正常數據。",
  "Following on, to test the 'full' check, which set of values for `free` gives normal, boundary and invalid test data, in that order?",
  ["1, 0, −1", "3, 2, 1", "0, −1, −2", "0, 3, 6"],
  "free = 1 is a normal case with a seat left; 0 is the boundary where the room is just full; −1 can never happen, so it is invalid. 3, 2, 1 has no boundary or invalid value; 0, −1, −2 has no normal value.", 0)
YN("x-d3-posttest-full", T, 3, ['迴圈', '後測試'], "承上題，如果把 while（前測試）迴圈改為「重複 … 直至 (free = 0) OR (id = 0)」（後測試）迴圈，而自修室早已坐滿（free = 0），有同學輸入學生編號時，程式會在檢查前多安排一個座位嗎？",
   "會。後測試迴圈最少執行一次，會先輸出「已安排座位」並執行 free ← free − 1，才檢查條件，於是 free 變成 −1。",
   "Following on, if the while (pre-test) loop becomes a 'repeat … until (free = 0) OR (id = 0)' (post-test) loop and the room is already full (free = 0), will the program give out one extra seat before checking when a student enters a number?",
   "Yes. A post-test loop always runs at least once, so it outputs 'seated' and runs free ← free − 1 before any check, making free −1.", True)
# Long Q3: functions over an array of marks (our own data)
M("x-d3-findmin-assign", T, 1, ['函數', '陣列'], "以下函數找出陣列 T（N 個元素，索引由 0 開始）中的最低溫度。空格應填：" + code("函數 find_min(T, N)\n    low ← T[0]\n    設 i 由 1 至 N - 1 執行\n        如果 T[i] < low 則\n            ____\n    傳回 low"),
  ["`low ← T[i]`", "`T[i] ← low`", "`low ← i`", "`low ← low + T[i]`"],
  "找到更低的溫度便把該值存入 low；`low ← i` 存的是索引而不是溫度，`T[i] ← low` 則會改動陣列。",
  "The function below finds the lowest temperature in array T (N elements, indexes from 0). The blank should be:" + code("function find_min(T, N)\n    low ← T[0]\n    for i from 1 to N - 1 do\n        if T[i] < low then\n            ____\n    return low"),
  ["`low ← T[i]`", "`T[i] ← low`", "`low ← i`", "`low ← low + T[i]`"],
  "When a lower temperature is found, store that value in low; `low ← i` stores an index, not a temperature, and `T[i] ← low` would change the array.", 0)
F("x-d3-count-pass", T, 2, ['陣列', '計數器'], "陣列 H 記錄了 6 天的日照時數：`[6.5, 8, 9.2, 7.9, 10, 8]`。執行以下偽代碼後，輸出是甚麼？" + code("days ← 0\n設 i 由 0 至 5 執行\n    如果 H[i] >= 8 則\n        days ← days + 1\n輸出 days"),
  "不少於 8 的有 8、9.2、10、8，共 4 天；7.9 只差一點，仍不計算在內。",
  "Array H holds 6 days of sunshine hours: `[6.5, 8, 9.2, 7.9, 10, 8]`. What does the pseudocode below output?" + code("days ← 0\nfor i from 0 to 5 do\n    if H[i] >= 8 then\n        days ← days + 1\noutput days"),
  "The values of at least 8 are 8, 9.2, 10 and 8: four days; 7.9 is close but does not count.", ['4'])
M("x-d3-module-reuse-func", T, 1, ['模組化', '函數'], "find_min 寫成獨立函數後，另一個處理濕度數據的程式也需要找最低值，便直接呼叫 find_min，毋須重寫。這主要體現了模組化的哪一個優點？",
  ["可重用性", "容易隔離錯誤", "方便團隊分工", "隱藏細節"],
  "同一個函數在另一個程式中再次使用，就是可重用性；隔離錯誤和分工也是模組化的好處，但不是這個情境所顯示的。",
  "After find_min is written as a separate function, another program that handles humidity data also needs the lowest value and simply calls find_min instead of rewriting it. Which advantage of modularity does this mainly show?",
  ["Reusability", "Easier error isolation", "Easier teamwork", "Hiding details"],
  "Using the same function again in another program is reusability; isolating errors and sharing work are also benefits of modularity, but not what this situation shows.", 0)

# ---------------------------------------------------------------- Chapter 4: program development (I), Python basics
M("x-d4-keyword-name", T, 1, ['Python', '變數命名'], "在 Python 中，以下哪一個變數名稱會引致語法錯誤（SyntaxError）？",
  ["`import`", "`import_list`", "`Import`", "`_import`"],
  "`import` 是保留字，不能作變數名稱。Python 區分大小寫，`Import` 不是保留字；含保留字的較長名稱如 `import_list` 也合法。",
  "In Python, which of these variable names causes a SyntaxError?",
  ["`import`", "`import_list`", "`Import`", "`_import`"],
  "`import` is a reserved keyword and cannot be a variable name. Python is case-sensitive, so `Import` is not a keyword; a longer name containing a keyword, like `import_list`, is also fine.", 0)
M("x-d4-index-len", T, 2, ['Python', '列表'], "`days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']`。`days[len(days) - 2]` 的值是：",
  ["`'Thu'`", "`'Wed'`", "`'Fri'`", "`IndexError`"],
  "len(days) = 5，5 − 2 = 3；索引由 0 開始，days[3] 是 'Thu'。",
  "`days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']`. What is `days[len(days) - 2]`?",
  ["`'Thu'`", "`'Wed'`", "`'Fri'`", "`IndexError`"],
  "len(days) = 5 and 5 − 2 = 3; indexes start at 0, so days[3] is 'Thu'.", 0)
YN("x-d4-constant-convention", T, 2, ['Python', '常數'], "程式寫了 `MAX_SPEED = 120`。之後如果有一行 `MAX_SPEED = 150`，Python 會阻止這個改動並報錯嗎？",
   "不會。Python 沒有真正的常數；全大寫名稱只是慣例，提醒程式員不要改動它，但改動仍然可以執行。",
   "A program has `MAX_SPEED = 120`. If a later line says `MAX_SPEED = 150`, will Python stop the change and raise an error?",
   "No. Python has no true constants; an all-capitals name is only a convention telling programmers not to change it, but the change still runs.", False)
F("x-d4-neg-index-3", T, 1, ['Python', '列表'], "`scores = [7, 3, 9, 4, 6]`。`scores[-3]` 的值是多少？",
  "負索引由尾數起：−1 是 6，−2 是 4，−3 是 9。",
  "`scores = [7, 3, 9, 4, 6]`. What is `scores[-3]`?",
  "Negative indexes count from the end: −1 is 6, −2 is 4 and −3 is 9.", ['9'])
M("x-d4-floordiv", T, 1, ['Python', '運算子'], "Python 中 `45 // 7` 的結果是：",
  ["6", "6.0", "3", "6.43"],
  "`//` 是整數除法（向下取整），兩個整數相除得整數 6；3 是餘數（`45 % 7`），6.43 是 `/` 的結果。",
  "In Python, what is `45 // 7`?",
  ["6", "6.0", "3", "6.43"],
  "`//` is floor division, and two integers give the integer 6; 3 is the remainder (`45 % 7`) and 6.43 is what `/` gives.", 0)
M("x-d4-precedence", T, 2, ['Python', '運算子'], "執行 `r = 20 - 6 / 3 * 2` 後，r 的值是：",
  ["16.0", "16", "19.0", "9.333…"],
  "先做 / 和 *（由左至右）：6 / 3 = 2.0，2.0 × 2 = 4.0，再 20 − 4.0 = 16.0。用了 / 結果必定是浮點數。",
  "After `r = 20 - 6 / 3 * 2` runs, what is r?",
  ["16.0", "16", "19.0", "9.333…"],
  "/ and * come first, left to right: 6 / 3 = 2.0, 2.0 × 2 = 4.0, then 20 − 4.0 = 16.0. Using / always gives a float.", 0)
M("x-d4-input-plus", T, 2, ['Python', '輸入', '數據類型'], "執行以下程式時，用戶輸入 `15`。結果是：" + code("age = input()\nprint(age + 1)"),
  ["出現 TypeError 錯誤", "輸出 16", "輸出 151", "輸出 15"],
  "`input()` 傳回字串 '15'，字串不能直接與整數相加，所以出現 TypeError；要先用 int(age)。若是 '15' + '1' 才會得 151。",
  "When the program below runs, the user types `15`. What happens?" + code("age = input()\nprint(age + 1)"),
  ["A TypeError occurs", "It outputs 16", "It outputs 151", "It outputs 15"],
  "`input()` returns the string '15', and a string cannot be added to an integer, so a TypeError occurs; use int(age) first. Only '15' + '1' would give 151.", 0)
YN("x-d4-bool-python", T, 2, ['Python', '布爾運算'], "設 `p = 7`、`q = 3`。`not (p % q == 1) or q != 3` 的值是 True 嗎？",
   "p % q = 1，所以 p % q == 1 是 True，not True = False；q != 3 也是 False。False or False = False。",
   "Let `p = 7` and `q = 3`. Is `not (p % q == 1) or q != 3` True?",
   "p % q = 1, so p % q == 1 is True and not True = False; q != 3 is also False. False or False = False.", False, tf=True)
F("x-d4-compound-assign", T, 2, ['Python', '賦值'], "執行以下程式後，n 的值是多少？" + code("n = 4\nn -= 3 - 1"),
  "複合賦值先計算右邊：3 − 1 = 2，再 n = 4 − 2 = 2；不是 4 − 3 − 1 = 0。",
  "After the code below runs, what is n?" + code("n = 4\nn -= 3 - 1"),
  "Compound assignment works out the right side first: 3 − 1 = 2, then n = 4 − 2 = 2, not 4 − 3 − 1 = 0.", ['2'])
M("x-d4-fstring", T, 1, ['Python', '輸出'], "`total = 45`。以下哪一句會輸出 `Total: 45`？",
  ["`print(f\"Total: {total}\")`", "`print(\"Total: {total}\")`", "`print(f\"Total: total\")`", "`print(f\"Total: (total)\")`"],
  "f-string 要有 f 前綴，變數放在 { } 內才會代入數值；沒有 f 會照印出 {total}，沒有大括號則印出文字 total。",
  "`total = 45`. Which statement outputs `Total: 45`?",
  ["`print(f\"Total: {total}\")`", "`print(\"Total: {total}\")`", "`print(f\"Total: total\")`", "`print(f\"Total: (total)\")`"],
  "An f-string needs the f prefix and the variable inside { } to insert its value; without f it prints {total} literally, and without braces it prints the word total.", 0)
F("x-d4-wrap-mod", T, 2, ['Python', '運算子'], "一星期的課程表以索引 0 至 6 表示。`d = 5`，執行 `d = (d + 3) % 7` 後，d 是多少？",
  "5 + 3 = 8，8 % 7 = 1。% 令索引超出 6 後由 0 再開始，不會越界。",
  "A weekly timetable uses indexes 0 to 6. With `d = 5`, what is d after `d = (d + 3) % 7`?",
  "5 + 3 = 8 and 8 % 7 = 1. The % makes the index wrap round to 0 after 6, so it never goes out of range.", ['1'])
YN("x-d4-and-before-or", T, 3, ['Python', '布爾運算'], "Python 中 `True or True and False` 的值是 True 嗎？",
   "邏輯運算的優先次序是 not → and → or：先算 True and False = False，再 True or False = True。若由左至右計算，會誤得 False。",
   "In Python, is `True or True and False` True?",
   "Logical operators go not → and → or: True and False = False first, then True or False = True. Working left to right would wrongly give False.", True, tf=True)
M("x-d4-string-repeat", T, 1, ['Python', '字串'], "Python 中 `'ab' + 'c' * 2` 的結果是：",
  ["`'abcc'`", "`'abcabc'`", "`'ababcc'`", "`'abc2'`"],
  "`*` 比 `+` 先做：'c' * 2 = 'cc'，再與 'ab' 連接得 'abcc'。",
  "In Python, what is `'ab' + 'c' * 2`?",
  ["`'abcc'`", "`'abcabc'`", "`'ababcc'`", "`'abc2'`"],
  "`*` comes before `+`: 'c' * 2 = 'cc', then joined to 'ab' gives 'abcc'.", 0)
M("x-d4-convert-float", T, 1, ['Python', '數據類型'], "程式以 `w = input('Weight (kg): ')` 讀入包裹重量，例如 `2.75`，之後要計算 `w * 18`。應先怎樣轉換 w？",
  ["`float(w)`", "`int(w)`", "`str(w)`", "`bool(w)`"],
  "重量可能有小數，要用 float()；int('2.75') 會出現 ValueError；str() 仍是字串，`'2.75' * 18` 只會把字串重複。",
  "A program reads a parcel's weight with `w = input('Weight (kg): ')`, e.g. `2.75`, and then works out `w * 18`. How should w be converted first?",
  ["`float(w)`", "`int(w)`", "`str(w)`", "`bool(w)`"],
  "A weight may have decimals, so use float(); int('2.75') raises a ValueError; str() leaves a string, and `'2.75' * 18` just repeats the text.", 0)
M("x-d4-mul-swap", T, 2, ['Python', '追蹤'], "執行以下程式後，a 和 b 的值是：" + code("a = 3\nb = 8\na = a * b\nb = a // b\na = a // b"),
  ["a = 8，b = 3", "a = 3，b = 8", "a = 24，b = 3", "a = 8，b = 24"],
  "a = 24；b = 24 // 8 = 3；a = 24 // 3 = 8。兩個值被交換了。",
  "After the code below runs, what are a and b?" + code("a = 3\nb = 8\na = a * b\nb = a // b\na = a // b"),
  ["a = 8, b = 3", "a = 3, b = 8", "a = 24, b = 3", "a = 8, b = 24"],
  "a = 24; b = 24 // 8 = 3; a = 24 // 3 = 8. The two values have been swapped.", 0)
# Short Q1(a): printing one list item
M("x-d4-print-fifth", T, 1, ['Python', '列表'], "`rain = [12, 0, 35, 8, 21, 4]`。以下哪一句輸出**第五個**雨量讀數？",
  ["`print(rain[4])`", "`print(rain[5])`", "`print(rain(4))`", "`print(rain[-1])`"],
  "索引由 0 開始，第五個是 rain[4] = 21；rain[5] 和 rain[-1] 都是最後一個（4）；列表要用方括號。",
  "`rain = [12, 0, 35, 8, 21, 4]`. Which statement outputs the **fifth** rainfall reading?",
  ["`print(rain[4])`", "`print(rain[5])`", "`print(rain(4))`", "`print(rain[-1])`"],
  "Indexes start at 0, so the fifth is rain[4] = 21; rain[5] and rain[-1] are both the last item (4); a list needs square brackets.", 0)
# Short Q1(b): updating with a negative index
F("x-d4-update-neg", T, 1, ['Python', '列表'], "要用**負索引**把 rain 的**倒數第二個**讀數改為 6，空格應填甚麼？\n\n`rain[____] = 6`",
  "倒數第一個是 −1，倒數第二個是 −2。",
  "To change the **second-last** reading in rain to 6 using a **negative index**, what goes in the blank?\n\n`rain[____] = 6`",
  "The last item is −1, so the second-last is −2.", ['-2', '−2'])
# Short Q2(a): constant naming and converting the input
M("x-d4-const-and-input", T, 2, ['Python', '常數', '輸入'], "餐廳收 10% 服務費。以下哪一組程式碼既符合 Python 常數的命名慣例，又能讀入可能有小數的帳單金額？",
  ["`SERVICE_RATE = 0.1`；`bill = float(input())`", "`service_rate = 0.1`；`bill = float(input())`", "`SERVICE_RATE = 0.1`；`bill = input()`", "`SERVICE_RATE = 0.1`；`bill = int(input())`"],
  "常數慣例用全大寫；金額可能有小數，要用 float()。只用 input() 得到字串，int() 遇到 '86.5' 會出錯。",
  "A restaurant adds a 10% service charge. Which pair of lines follows Python's naming convention for a constant and also reads a bill amount that may have decimals?",
  ["`SERVICE_RATE = 0.1`; `bill = float(input())`", "`service_rate = 0.1`; `bill = float(input())`", "`SERVICE_RATE = 0.1`; `bill = input()`", "`SERVICE_RATE = 0.1`; `bill = int(input())`"],
  "Constants are written in capitals by convention; an amount may have decimals, so use float(). input() alone gives a string, and int() fails on '86.5'.", 0)
# Short Q2(b): computing and displaying with an f-string
F("x-d4-fstring-output", T, 2, ['Python', '輸出', '運算子'], "以下程式的輸出是甚麼？" + code("price = 45\nRATE = 0.2\nfinal = price * (1 - RATE)\nprint(f'Pay ${final}')"),
  "1 − 0.2 = 0.8，45 × 0.8 = 36.0（有浮點數參與運算，結果是浮點數），所以輸出 Pay $36.0。",
  "What does the program below output?" + code("price = 45\nRATE = 0.2\nfinal = price * (1 - RATE)\nprint(f'Pay ${final}')"),
  "1 − 0.2 = 0.8 and 45 × 0.8 = 36.0 (a float takes part, so the result is a float), so it prints Pay $36.0.", ['Pay $36.0', 'Pay$36.0'])
# Short Q3(a): choosing a comparison operator
F("x-d4-operator-at-most", T, 1, ['Python', '運算子'], "要檢查變數 `age` 是否「12 歲或以下」，`age ____ 12` 的空格應填哪一個比較運算子？",
  "「或以下」包括 12 本身，所以用 <=。",
  "To check whether `age` is '12 or under', which comparison operator goes in `age ____ 12`?",
  "'Or under' includes 12 itself, so use <=.", ['<='])
# Short Q3(b): a compound condition with and / or
M("x-d4-compound-cond", T, 3, ['Python', '布爾運算', '選擇'], "主題公園給 12 歲以下或 65 歲或以上的遊客半價，但公眾假期（`holiday` 為 True）不設優惠。以下哪一個條件正確？",
  ["`(age < 12 or age >= 65) and not holiday`", "`age < 12 or age >= 65 and not holiday`", "`(age < 12 and age >= 65) and not holiday`", "`(age <= 12 or age > 65) and not holiday`"],
  "年齡兩個條件之一成立即可，用 or 並加括號；再以 and 加上「不是假期」。沒有括號時 and 先計算，12 歲以下的小童在假期也會得到優惠。",
  "A theme park gives half price to visitors under 12 or aged 65 or over, but not on public holidays (`holiday` is True). Which condition is correct?",
  ["`(age < 12 or age >= 65) and not holiday`", "`age < 12 or age >= 65 and not holiday`", "`(age < 12 and age >= 65) and not holiday`", "`(age <= 12 or age > 65) and not holiday`"],
  "Either age condition is enough, so join them with or inside brackets, then add 'not a holiday' with and. Without the brackets, and is done first, so children under 12 would get the offer on holidays too.", 0)
# Short Q4(a): writing an assignment expression
M("x-d4-assign-syntax", T, 1, ['Python', '賦值'], "水費按用水量 `usage` 乘以每立方米收費 `rate` 計算。以下哪一句正確地把結果存入變數 `charge`？",
  ["`charge = usage * rate`", "`usage * rate = charge`", "`charge == usage * rate`", "`charge = usage + rate`"],
  "賦值時變數在 = 左邊，運算式在右邊；`==` 是比較，不會賦值；收費應是相乘。",
  "A water bill is the usage `usage` times the charge per cubic metre `rate`. Which statement correctly stores the result in the variable `charge`?",
  ["`charge = usage * rate`", "`usage * rate = charge`", "`charge == usage * rate`", "`charge = usage + rate`"],
  "In an assignment the variable is on the left of = and the expression on the right; `==` compares and assigns nothing; the bill should be a product.", 0)
# Short Q4(b): floor division by 1 keeps a float
F("x-d4-floor-one", T, 2, ['Python', '運算子'], "Python 中 `print(57.8 // 1)` 的輸出是甚麼？",
  "`//` 會向下取整，但有浮點數參與，結果仍是浮點數 57.0；要得到整數 57，須再用 int()。",
  "In Python, what does `print(57.8 // 1)` output?",
  "`//` rounds down, but with a float involved the result is still a float, 57.0; use int() as well to get the integer 57.", ['57.0'])
# Short Q5(a): the end value of range()
F("x-d4-range-end", T, 1, ['Python', '迴圈'], "要令 `w` 依次取 1 至 8（包括 8），`for w in range(1, ____):` 的空格應填多少？",
  "range 的終點不包括在內，要到 8 就要寫 9。",
  "To make `w` take the values 1 to 8 (8 included), what goes in `for w in range(1, ____):`?",
  "range stops before its end value, so to reach 8 you write 9.", ['9'])
# Short Q5(b): output of an accumulating loop with an f-string
F("x-d4-loop-fstring", T, 2, ['Python', '迴圈', '輸出'], "以下程式的輸出是甚麼？" + code("total = 0\nfor k in range(1, 5):\n    total += k * k\nprint(f'Sum {total}')"),
  "k 取 1、2、3、4（不包括 5）：1 + 4 + 9 + 16 = 30，輸出 Sum 30。",
  "What does the program below output?" + code("total = 0\nfor k in range(1, 5):\n    total += k * k\nprint(f'Sum {total}')"),
  "k takes 1, 2, 3, 4 (not 5): 1 + 4 + 9 + 16 = 30, so it prints Sum 30.", ['Sum 30'])
# Long Q1(a): an input-validation while loop (our own scenario)
NAMEL = "name = input('User name: ')\nwhile ____:\n    print('Too short')\n    name = input('User name: ')"
M("x-d4-validate-cond", T, 2, ['Python', '迴圈', '有效性檢驗'], "用戶名稱最少要有 5 個字元。以下程式會一直要求重新輸入，直至名稱夠長。空格應填：" + code(NAMEL),
  ["`len(name) < 5`", "`len(name) >= 5`", "`len(name) != 5`", "`name < 5`"],
  "只要名稱太短便繼續要求輸入，所以條件是 len(name) < 5。`!= 5` 會拒絕 6 個字元以上的合法名稱；`name < 5` 把字串和數字比較。",
  "A user name needs at least 5 characters. The program below keeps asking until the name is long enough. The blank should be:" + code(NAMEL),
  ["`len(name) < 5`", "`len(name) >= 5`", "`len(name) != 5`", "`name < 5`"],
  "Keep asking while the name is too short, so the condition is len(name) < 5. `!= 5` would reject valid names of 6 or more characters; `name < 5` compares a string with a number.", 0)
M("x-d4-validate-init", T, 2, ['Python', '迴圈'], "承上題，為甚麼 `input()` 要在迴圈前寫一次，在迴圈內最後再寫一次？",
  ["前者令第一次檢查有值可用，後者取得新名稱令迴圈可以結束", "迴圈前讀入的名稱只作測試用途，之後會被丟棄", "迴圈內的 input() 只在名稱剛好有 5 個字元時才需要", "若刪去迴圈內的 input()，迴圈只會執行一次"],
  "while 要先檢查條件，所以迴圈前要先讀入；迴圈內再讀入新值，條件才有機會變成 False。刪去迴圈內的 input()，名稱太短時會變成無限迴圈。",
  "Following on, why is `input()` called once before the loop and again at the end of the loop body?",
  ["The first gives a value to test; the second gets a new one so the loop can end", "The name read before the loop is only for testing and is then thrown away", "The input() inside the loop is needed only for names of exactly 5 characters", "Without the input() inside the loop, the loop would run only once"],
  "A while loop checks its condition first, so a value must be read before it; reading a new value inside the loop lets the condition become False. Remove the inner input() and a short name causes an infinite loop.", 0)
# Long Q1(b): selection with a limit and an f-string
F("x-d4-limit-output", T, 2, ['Python', '選擇', '輸出'], "圖書館每次最多可借 8 本書。用戶輸入 `8`，以下程式的輸出是甚麼？" + code("LIMIT = 8\nn = int(input('Books: '))\nif n <= LIMIT:\n    print(f'Borrowing {n} books')\nelse:\n    print(f'Max {LIMIT}')"),
  "8 <= 8 成立，執行第一個分支，輸出 Borrowing 8 books。",
  "A library lends at most 8 books at a time. The user enters `8`. What does the program below output?" + code("LIMIT = 8\nn = int(input('Books: '))\nif n <= LIMIT:\n    print(f'Borrowing {n} books')\nelse:\n    print(f'Max {LIMIT}')"),
  "8 <= 8 is true, so the first branch runs and prints Borrowing 8 books.", ['Borrowing 8 books'])
# Long Q1(c): boundary test data for the limit
M("x-d4-limit-boundary", T, 2, ['測試數據', '邊界'], "承上題，以下哪一組測試數據最能測試 `n <= LIMIT` 的邊界？",
  ["8 和 9", "1 和 20", "7 和 8", "0 和 100"],
  "邊界在 8：8 應被接受，9 應被拒絕，一對數據便能驗證 <= 有沒有寫錯成 <。7 和 8 都應被接受，測不到拒絕的一方。",
  "Following on, which pair of test data best tests the boundary of `n <= LIMIT`?",
  ["8 and 9", "1 and 20", "7 and 8", "0 and 100"],
  "The boundary is at 8: 8 should be accepted and 9 rejected, so this pair shows whether <= was mistyped as <. 7 and 8 are both accepted, so the rejecting side is never tested.", 0)
# Long Q2(a): how often the running maximum changes
F("x-d4-max-updates", T, 2, ['Python', '列表', '追蹤'], "執行以下程式時，`max_val = L[i]` 一共執行了多少次？" + code("L = [56, 81, 47, 81, 90, 33]\nmax_val = L[0]\nfor i in range(1, len(L)):\n    if L[i] > max_val:\n        max_val = L[i]"),
  "81 > 56 更新一次；第二個 81 不大於 81，不更新；90 > 81 再更新一次；共 2 次。",
  "When the program below runs, how many times does `max_val = L[i]` execute?" + code("L = [56, 81, 47, 81, 90, 33]\nmax_val = L[0]\nfor i in range(1, len(L)):\n    if L[i] > max_val:\n        max_val = L[i]"),
  "81 > 56 updates once; the second 81 is not greater than 81, so no update; 90 > 81 updates again: 2 times.", ['2'])
# Long Q2(b): the logical operator in a search loop
SRCH = "i = len(L) - 1\npos = -1\nwhile i >= 0 ____ pos == -1:\n    if L[i] % 2 == 0:\n        pos = i\n    i -= 1"
M("x-d4-search-and", T, 2, ['Python', '布爾運算', '搜尋'], "以下程式由列表 L 的**尾部向前**搜尋，找出最後一個雙數的索引。空格應填哪一個邏輯運算子？" + code(SRCH),
  ["`and`", "`or`", "`not`", "`in`"],
  "要「仍未越過列表頭」**而且**「仍未找到」才繼續。若用 or，沒有雙數時 i 會變成負數繼續讀取；找到後也不會停止，結果會被前面的雙數覆蓋。",
  "The program below searches list L **from the end backwards** to find the index of the last even number. Which logical operator goes in the blank?" + code(SRCH),
  ["`and`", "`or`", "`not`", "`in`"],
  "Continue only while the start of the list has not been passed **and** nothing has been found. With or, a list with no even number keeps going with negative i, and the search would not stop after a match, so an earlier even number would overwrite it.", 0)
# Long Q2(c): the result of the search
F("x-d4-search-result", T, 2, ['Python', '搜尋', '追蹤'], "承上題（空格已填 `and`），若 `L = [7, 12, 5, 20, 9]`，程式結束後 pos 的值是多少？",
  "由尾部開始：L[4] = 9 是單數，L[3] = 20 是雙數，pos = 3；找到後迴圈停止，所以 12 不會覆蓋它。",
  "Following on (the blank is `and`), if `L = [7, 12, 5, 20, 9]`, what is pos when the program finishes?",
  "Starting from the end: L[4] = 9 is odd and L[3] = 20 is even, so pos = 3; the loop then stops, so 12 never overwrites it.", ['3'])

def main():
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'questions-extra3-d1.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump({'source': 'Cinderwatch workbook-aligned questions (original HKDSE ICT-style practice, written for this game)', 'count': len(Q), 'questions': Q}, f, ensure_ascii=False, indent=1)
    by = {}
    for q in Q: by[q['id'][:4]] = by.get(q['id'][:4], 0) + 1
    print('wrote %d questions to %s %s' % (len(Q), out, by))


if __name__ == '__main__':
    main()
