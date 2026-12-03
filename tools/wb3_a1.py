#!/usr/bin/env python3
"""Workbook-aligned questions for Cinderwatch, slice a1 (Compulsory Part A, chapters 1-3).

Every question here is ORIGINAL: written for this game in our own words, with our own scenarios,
numbers, data, tables, code and option sets, and every figure is our own SVG drawing. The exercise
lists of a set of HKDSE ICT workbook chapters (Compulsory A, chapters 1-3) were used only as a
coverage checklist: for each exercise item we wrote a new question that tests the same concept or
skill at a similar level. No question, passage, scenario, table, figure or wording was copied or
translated from them.

Writes data/questions-extra3-a1.json in the same shape as data/questions-extra2.json.
Ids use the prefix `x-` plus the part and chapter, e.g. `x-a2-...` = Compulsory A, chapter 2.

Kinds: 'm' multiple choice (a = index), 'f' fill in (a = accepted answers),
'm' with yn: True = yes/no or TRUE/FALSE question shown as two big buttons.
fig: optional inline SVG; top level when the labels are language-neutral, else zh.fig / en.fig.
"""
import hashlib, json, math, os
from xml.sax.saxutils import escape as _esc

Q = []


def _fig(q, fig, zfig, efig):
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
    Q.append(_fig({'id': id, 't': t, 'd': d, 'k': 'm', 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': a}, fig, zfig, efig))


def F(id, t, d, tags, zs, zx, es, ex, a, fig=None, zfig=None, efig=None):
    Q.append(_fig({'id': id, 't': t, 'd': d, 'k': 'f', 'tags': tags, 'zh': {'s': zs, 'x': zx}, 'en': {'s': es, 'x': ex}, 'a': a}, fig, zfig, efig))


def YN(id, t, d, tags, zs, zx, es, ex, yes, tf=False, fig=None, zfig=None, efig=None):
    zo, eo = (['TRUE', 'FALSE'], ['TRUE', 'FALSE']) if tf else (['是', '否'], ['Yes', 'No'])
    Q.append(_fig({'id': id, 't': t, 'd': d, 'k': 'm', 'yn': True, 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': 0 if yes else 1}, fig, zfig, efig))


def code(s):
    return '\n\n```text\n' + s.strip('\n') + '\n```'


# ---------------------------------------------------------------- small SVG kit (own drawings only)
GOLD, BLUE, GREEN, RED, BOX, BOX2 = '#e8b04a', '#6fb3ff', '#8fd46a', '#ff7a5a', '#1d2130', '#151925'


def svg(w, h, body):
    s = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d">%s</svg>' % (w, h, body)
    assert len(s) <= 9000, len(s)
    return s


def R(x, y, w, h, fill=BOX, stroke='currentColor', sw=1.5, rx=4):
    return '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" stroke="%s" stroke-width="%g"/>' % (x, y, w, h, rx, fill, stroke, sw)


def T(x, y, s, size=14, anchor='middle', fill='currentColor', bold=False):
    return '<text x="%g" y="%g" font-size="%d" text-anchor="%s" fill="%s"%s>%s</text>' % (
        round(x, 1), round(y, 1), size, anchor, fill, ' font-weight="bold"' if bold else '', _esc(str(s)))


def Ln(x1, y1, x2, y2, stroke='currentColor', sw=1.5):
    return '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="%g"/>' % (round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), stroke, sw)


def Arrow(x1, y1, x2, y2, stroke='currentColor', sw=1.5, head=9):
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4)), (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))]
    pts = ' '.join('%g,%g' % (round(px, 1), round(py, 1)) for px, py in p)
    return Ln(x1, y1, x2 - (head - 2) * math.cos(a), y2 - (head - 2) * math.sin(a), stroke, sw) + '<polygon points="%s" fill="%s"/>' % (pts, stroke)


def grid_table(x, y, widths, rh, rows, gold=(), size=14, align=None):
    """A table drawn with lines. rows[0] is the header. gold = set of (r, c) cells drawn in gold bold."""
    W, H = sum(widths), rh * len(rows)
    b = R(x, y, W, H, rx=0) + R(x, y, W, rh, fill=BOX2, rx=0)
    for r in range(1, len(rows)): b += Ln(x, y + r * rh, x + W, y + r * rh, sw=1)
    cx = x
    for w in widths[:-1]:
        cx += w; b += Ln(cx, y, cx, y + H, sw=1)
    for r, row in enumerate(rows):
        cx = x
        for c, cell in enumerate(row):
            al = (align or ['middle'] * len(widths))[c]
            tx = cx + widths[c] / 2 if al == 'middle' else cx + 8
            g = (r, c) in gold
            b += T(tx, y + r * rh + rh / 2 + size * 0.36, cell, size, al, GOLD if g else 'currentColor', bold=(r == 0 or g))
            cx += widths[c]
    return b


# ---------------------------------------------------------------- figures for chapter 1
def fig_cycle(lang):
    """The information life cycle drawn as a ring of seven boxes, with X and Y to fill in."""
    names = {'zh': ['數據收集', 'X', '數據儲存', '數據處理', '數據分析', 'Y', '數據演示'],
             'en': ['Data collection', 'X', 'Storage', 'Processing', 'Analysis', 'Y', 'Presentation']}[lang]
    cx, cy, rx, ry, bw, bh = 270, 152, 195, 112, 124, 32
    pos = []
    for i in range(7):
        a = math.radians(-90 + i * 360 / 7)
        pos.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))

    def edge(p, q):  # point where the ray p->q leaves the box around p
        dx, dy = q[0] - p[0], q[1] - p[1]
        s = min((bw / 2 + 5) / abs(dx) if dx else 1e9, (bh / 2 + 5) / abs(dy) if dy else 1e9)
        return p[0] + dx * s, p[1] + dy * s
    b = ''
    for i in range(7):
        p, q = pos[i], pos[(i + 1) % 7]
        (x1, y1), (x2, y2) = edge(p, q), edge(q, p)
        b += Arrow(x1, y1, x2, y2)
    for i, (x, y) in enumerate(pos):
        g = names[i] in ('X', 'Y')
        b += R(x - bw / 2, y - bh / 2, bw, bh, fill=BOX2 if g else BOX, stroke=GOLD if g else 'currentColor')
        b += T(x, y + 5.5, names[i], 18 if g else 15, fill=GOLD if g else 'currentColor', bold=g)
    return svg(540, 304, b)


def fig_survey_table(lang):
    if lang == 'zh':
        rows = [['流程', '主要工作'], ['數據收集', '會員用手機填寫網上表格'], ['P', '按年齡組別把回應分組排列'],
                ['數據儲存', '存入中心伺服器的數據庫'], ['Q', '把摘要檔案經電郵送到總部'], ['數據演示', '在委員會會議上展示圖表']]
    else:
        rows = [['Process', 'Main action'], ['Data collection', 'Members fill in an online form on their phones'], ['P', 'Responses sorted into age groups'],
                ['Storage', "Saved in a database on the centre's server"], ['Q', 'Summary file emailed to head office'], ['Presentation', 'Charts shown at the committee meeting']]
    return svg(540, 230, grid_table(10, 8, [140, 380], 35, rows, gold={(2, 0), (4, 0)}, align=['middle', 'start']))


# ================================================================ A  Information processing
# ---------------------------------------------------------------- Chapter 1 (Compulsory A)
M("x-a1-objective-forecast", 'A', 1, ['資訊系統'],
  "一家連鎖餅店的資訊系統根據過去三年的銷售紀錄，估算今年中秋節應預備多少個月餅。這主要達成資訊系統的哪個目標？",
  ["預測", "協調", "日常營運活動", "數據分析"],
  "利用過往數據估計將來的需求屬於「預測」。系統的確會分析數據，但數據分析是資訊處理流程中的一步，並不是資訊系統的目標。",
  "A bakery chain's information system uses the last three years of sales to estimate how many mooncakes to bake for this Mid-Autumn Festival. Which objective of an information system does this mainly serve?",
  ["Forecasting", "Coordination", "Daily operations", "Data analysis"],
  "Using past data to estimate future demand is forecasting. The system does analyse data, but data analysis is a step in information processing, not an objective of an information system.", 0)
YN("x-a1-component-vs-objective", 'A', 1, ['資訊系統'],
   "「預測」是資訊系統的**組成部分**之一嗎？",
   "資訊系統的組成部分是數據、流程（處理程序）、資訊科技（硬件和軟件）及使用者；「預測」是資訊系統要達成的目標，不是組成部分。",
   "Is 'forecasting' one of the **components** of an information system?",
   "The components are data, processes, information technology (hardware and software) and people; forecasting is an objective the system serves, not a component.", False)
YN("x-a1-clerk-not-specialist", 'A', 1, ['資訊科技專業人員'],
   "學校的會計文員每天把收費紀錄輸入會計系統。她屬於**資訊系統專業人員**嗎？",
   "她是使用系統的用戶。資訊系統專業人員負責設計、建立和維護系統，例如系統分析員、程式員、數據庫管理員和網絡管理員。",
   "A school's accounts clerk types fee records into the accounting system every day. Is she an **information system specialist**?",
   "She is a user of the system. IS specialists design, build and look after the system: systems analysts, programmers, database administrators, network managers and so on.", False)
M("x-a1-dba-daily", 'A', 1, ['資訊科技專業人員'],
  "學校伺服器上的學生數據庫需要有人每晚檢查備份是否成功，並為運行緩慢的查詢加上索引。這屬於哪位專業人員的日常工作？",
  ["數據庫管理員", "系統分析員", "網絡管理員", "程式員"],
  "數據庫管理員負責數據庫的日常運作和維護，例如備份、存取權限和效能調整；網絡管理員管理的是網絡，系統分析員和程式員主要參與開發新系統。",
  "Someone must check each night that the backup of the student database on the school server succeeded, and add indexes to speed up slow queries. Whose daily work is this?",
  ["Database administrator", "Systems analyst", "Network manager", "Programmer"],
  "A database administrator runs and maintains the database day to day: backups, access rights and performance tuning. A network manager looks after the network, while systems analysts and programmers mainly build new systems.", 0)
M("x-a1-epay-advantage", 'A', 1, ['資訊年代', '電子支付'],
  "以下哪一項**不是**用手機電子錢包付款的優點？",
  ["付款完全匿名，不會留下任何紀錄", "付款過程比找贖現金快", "每筆交易都有紀錄，日後可以查閱", "可以在網上商店直接付款"],
  "電子付款會留下交易紀錄，這正是它的優點之一（方便追蹤開支）；說它「完全匿名、沒有紀錄」並不正確。",
  "Which of these is **not** an advantage of paying with a mobile e-wallet?",
  ["Payments are fully anonymous and leave no record", "Paying is quicker than handing over cash and getting change", "Every transaction is recorded and can be looked up later", "You can pay online shops directly"],
  "Electronic payments leave a transaction record, which is one of their advantages (spending can be tracked); saying they leave no record is wrong.", 0)
M("x-a1-cycle-order", 'A', 1, ['資訊處理'],
  "以下哪一項按資訊生命周期的正確次序排列？",
  ["數據收集 → 數據整理 → 數據處理 → 數據演示", "數據整理 → 數據收集 → 數據演示 → 數據處理", "數據收集 → 數據演示 → 數據整理 → 數據處理", "數據處理 → 數據收集 → 數據整理 → 數據演示"],
  "先收集數據，再整理（分類、製表）和儲存，然後處理和分析，最後把結果傳送並演示給使用者。",
  "Which list is in the correct order of the information life cycle?",
  ["Data collection → organization → processing → presentation", "Organization → data collection → presentation → processing", "Data collection → presentation → organization → processing", "Processing → data collection → organization → presentation"],
  "Data is first collected, then organized (sorted into categories and tables) and stored, then processed and analysed, and finally transmitted and presented to users.", 0)
M("x-a1-cycle-fig", 'A', 2, ['資訊處理'],
  "下圖是資訊生命周期。X 和 Y 分別是哪兩個流程？",
  ["X：數據整理　Y：數據傳送", "X：數據傳送　Y：數據整理", "X：數據分析　Y：數據整理", "X：數據整理　Y：數據收集"],
  "收集回來的數據要先整理（X）才儲存；分析得出的結果要先傳送（Y）給使用者，才可以演示。",
  "The diagram shows the information life cycle. Which processes are X and Y?",
  ["X: organization, Y: transmission", "X: transmission, Y: organization", "X: analysis, Y: organization", "X: organization, Y: data collection"],
  "Collected data is organized (X) before it is stored; the results of analysis are transmitted (Y) to the users before they are presented.", 0,
  zfig=fig_cycle('zh'), efig=fig_cycle('en'))
M("x-a1-collect-method", 'A', 2, ['數據收集'],
  "為以下兩項工作選擇最合適的數據收集方法：\nX：比較三個牌子的 AA 電池可令同一部玩具車行駛多久\nY：找出香港各區在上次人口普查的人口數字",
  ["X：實驗　Y：在網上搜尋數據", "X：觀察　Y：在網上搜尋數據", "X：實驗　Y：向居民進行網上問卷調查", "X：網上問卷調查　Y：訪問政府官員"],
  "要在受控條件下測量結果，應做實驗（單靠觀察無法控制條件）；人口普查數字已由政府公開發布，在網上搜尋即可取得，自己做問卷既慢又不準確。",
  "Choose the most suitable data collection method for each job:\nX: comparing how long three brands of AA battery keep the same toy car running\nY: finding the population of each Hong Kong district in the last census",
  ["X: experiment, Y: searching data on the web", "X: observation, Y: searching data on the web", "X: experiment, Y: online survey of residents", "X: online survey, Y: interviewing officials"],
  "Measuring results under controlled conditions calls for an experiment (watching alone cannot control the conditions); census figures are already published by the government, so searching online gets them, while running your own survey would be slow and inaccurate.", 0)
M("x-a1-scanner-image", 'A', 1, ['數據與資訊', '輸入設備'],
  "要把一張紙本通告變成數碼**圖像**，最合適的輸入設備是：",
  ["掃描器", "繪圖板", "條碼閱讀器", "鍵盤"],
  "掃描器把整張紙本內容轉成數碼圖像；繪圖板用來親手繪畫，條碼閱讀器只讀取條碼中的編號，鍵盤則用來輸入文本。",
  "To turn a printed paper notice into a digital **image**, the most suitable input device is:",
  ["Scanner", "Graphics tablet", "Barcode reader", "Keyboard"],
  "A scanner turns a whole paper page into a digital image; a graphics tablet is for drawing by hand, a barcode reader only reads the number in a barcode, and a keyboard enters text.", 0)
M("x-a1-format-mismatch", 'A', 1, ['檔案格式'],
  "以下哪一組檔案格式與數碼數據類型的配對是**錯誤**的？",
  ["WAV — 視像", "PNG — 圖像", "MP3 — 音效", "CSV — 數字（表格數據）"],
  "WAV 是音效檔案格式；常見的視像格式是 MP4、AVI 和 MOV。",
  "Which pairing of file format and digital data type is **wrong**?",
  ["WAV — video", "PNG — image", "MP3 — audio", "CSV — numbers (table data)"],
  "WAV is an audio format; common video formats are MP4, AVI and MOV.", 0)
YN("x-a1-ocr-chinese", 'A', 1, ['中文輸入'],
   "可以用光學字符識別（OCR）軟件，把印刷書頁上的中文字輸入電腦嗎？",
   "OCR 能辨認掃描圖像中的文字並轉成可編輯的文本，中文也可以。其他中文輸入方法還有手寫輸入、語音識別，以及倉頡、速成等鍵盤輸入法。",
   "Can optical character recognition (OCR) software be used to enter the Chinese characters on a printed page into a computer?",
   "OCR recognises the text in a scanned image and turns it into editable text, Chinese included. Other ways to enter Chinese are handwriting, speech recognition and keyboard input methods such as Cangjie or Quick.", True)
M("x-a1-info-age-factor", 'A', 1, ['資訊年代'],
  "以下哪一項與資訊時代的急速發展**最無關**？",
  ["辦公室廣泛使用電動打字機", "智能電話和電腦變得更強大", "流動數據網絡廣泛覆蓋", "人工智能的出現"],
  "推動資訊時代的是數碼和網絡科技：更強大的智能電話和電腦、無處不在的數據網絡和人工智能。電動打字機雖然用於文書工作，卻不能儲存、處理或傳送數碼資訊。",
  "Which of these is **least** related to the rapid development of the Information Age?",
  ["Wider use of electric typewriters in offices", "Smartphones and computers becoming more powerful", "Wide coverage of mobile data networks", "The emergence of artificial intelligence"],
  "The Information Age is driven by digital and network technology: more powerful phones and computers, data networks everywhere, and AI. Electric typewriters help with paperwork but cannot store, process or send digital information.", 0)
M("x-a1-knowledge-steps", 'A', 1, ['知識型社會'],
  "把資訊轉化為知識時，緊接「數據分析」之後的步驟是：",
  ["綜合", "反思", "數據整理", "數據收集"],
  "次序是：數據收集 → 數據整理 → 數據分析 → 綜合 → 反思。分析後要把結果綜合起來，最後才反思。",
  "When turning information into knowledge, which step comes straight after data analysis?",
  ["Synthesis", "Reflection", "Data organization", "Data collection"],
  "The order is data collection → data organization → data analysis → synthesis → reflection. After analysis the findings are synthesised; reflection comes last.", 0)
M("x-a1-literacy-good", 'A', 1, ['資訊素養'],
  "以下哪一項最能表現良好的**資訊素養**？",
  ["引用健康文章前，先查看作者、日期和證據", "新聞截圖一收到便轉發，讓朋友盡快知道", "把網上百科的整段文字貼進功課，不註明出處", "只信第一個搜尋結果，因為排名代表準確"],
  "具資訊素養的人會審查資訊來源是否可靠，並以合乎道德的方式使用資訊；未經查證便轉發、抄襲，以及以為搜尋排名等於準確，都不是。",
  "Which of these best shows good **information literacy**?",
  ["Checking a health article's author, date and evidence before quoting it", "Forwarding a news screenshot at once so friends hear it first", "Pasting a whole online encyclopedia paragraph into homework without citing it", "Trusting the first search result because ranking means accuracy"],
  "An information-literate person questions whether a source is reliable and uses information ethically; forwarding without checking, copying without credit and assuming search ranking equals accuracy are not.", 0)
M("x-a1-smart-fridge", 'A', 2, ['物聯網', '人工智能'],
  "智能雪櫃內的鏡頭認出牛奶快喝完，便自動傳送提示到主人的手機。這主要運用了哪兩項技術？",
  ["物聯網和人工智能影像識別", "物聯網和話音識別", "容貌識別和話音識別", "虛擬實境和人工智能影像識別"],
  "雪櫃經網絡傳送訊息是物聯網；從影像認出「牛奶快沒有了」是人工智能的影像識別。容貌識別是認出人臉，話音識別是認出說話的人，這裏都用不上。",
  "A camera inside a smart fridge recognises that the milk is nearly finished and sends a reminder to the owner's phone. Which two technologies are mainly used?",
  ["Internet of Things and AI image recognition", "Internet of Things and voice recognition", "Facial recognition and voice recognition", "Virtual reality and AI image recognition"],
  "The fridge sending a message over the network is IoT; recognising 'milk nearly gone' from a picture is AI image recognition. Facial recognition identifies faces and voice recognition identifies speakers, so neither is needed here.", 0)
M("x-a1-wrong-report", 'A', 2, ['資訊處理'],
  "學校的考勤系統每天自動把缺席名單電郵給班主任。今天的名單上卻有幾位其實有上學的同學。已知所有硬件和軟件都運作正常。資訊生命周期中最可能出錯的是哪個流程？",
  ["數據收集", "數據傳送", "數據儲存", "數據演示"],
  "硬件和軟件都正常，自動進行的儲存和傳送不會改變內容，演示也只是展示結果；最可能是收集（或整理）數據時出錯，例如同學沒有拍卡或職員點名時記錯——錯誤的數據輸入，就得出錯誤的結果。",
  "A school's attendance system automatically emails a daily absentee list to class teachers. Today's list includes some students who were actually at school. All hardware and software are working properly. Which process of the information life cycle most likely went wrong?",
  ["Data collection", "Data transmission", "Data storage", "Presentation"],
  "With hardware and software working, automatic storage and transmission do not change the content, and presentation only shows the results; most likely the data went wrong when it was collected (or organized), e.g. students forgot to tap their cards or a roll call was marked wrongly: wrong data in, wrong results out.", 0)

OBJ_Z = ["決策", "協調", "日常營運活動", "規劃"]
OBJ_E = ["Decision-making", "Coordination", "Daily operations", "Planning"]
M("x-a1-obj-decision", 'A', 1, ['資訊系統'],
  "採購經理在系統中比較兩家供應商過去一年的價格和送貨紀錄，以決定把合約批給哪一家。這主要是資訊系統的哪個目標？",
  OBJ_Z, "根據系統提供的資訊，在幾個選擇之中作出決定，屬於「決策」。",
  "A purchasing manager compares two suppliers' prices and delivery records for the past year in the system to decide which one gets the contract. Which objective of the information system is this mainly?",
  OBJ_E, "Using information from the system to choose between options is decision-making.", 0)
M("x-a1-obj-coordination", 'A', 1, ['資訊系統'],
  "屋苑的管理系統為 12 名保安員編排下兩星期的更表，確保每個閘口每一更都有人當值，而且沒有人同時被派到兩處。這主要是資訊系統的哪個目標？",
  OBJ_Z, "安排不同人員和資源，令各人的工作互相配合、不會撞期，屬於「協調」。",
  "An estate's management system draws up the next two weeks' shifts for 12 security guards so that every gate is staffed on every shift and nobody is sent to two places at once. Which objective of the information system is this mainly?",
  OBJ_E, "Arranging people and resources so that their work fits together without clashes is coordination.", 1)
M("x-a1-obj-operational", 'A', 1, ['資訊系統'],
  "超級市場收銀處每掃描一件貨品，系統便記錄這宗銷售並即時更新存貨量。這主要是資訊系統的哪個目標？",
  OBJ_Z, "支援機構每天的日常工作（例如記錄銷售、更新存貨），屬於機構內的「日常營運活動」。",
  "Each time a supermarket checkout scans an item, the system records the sale and updates the stock level at once. Which objective of the information system is this mainly?",
  OBJ_E, "Supporting the organization's day-to-day work, such as recording sales and updating stock, is daily operations (operational activities).", 2)
M("x-a1-obj-planning", 'A', 1, ['資訊系統'],
  "體育中心訂出來年的目標（會員人數增加一成），並據此定下全年的開放時間和訓練班時間表。這主要是資訊系統的哪個目標？",
  OBJ_Z, "為將來一段時間訂立目標並作出安排（例如全年的時間表），屬於「規劃」。",
  "A sports centre sets next year's target (10% more members) and draws up the whole year's opening hours and course timetable to meet it. Which objective of the information system is this mainly?",
  OBJ_E, "Setting goals and arrangements for a future period, such as a full-year timetable, is planning.", 3)
YN("x-a1-analyst-not-network", 'A', 1, ['資訊科技專業人員'],
   "每天監察伺服器室的網絡流量和防火牆紀錄，是**系統分析員**的主要職責嗎？",
   "這是網絡管理員的工作。系統分析員主要研究系統的目標、需求和限制，然後設計和實施資訊系統。",
   "Is watching the server room's network traffic and firewall logs every day the main duty of a **systems analyst**?",
   "That is the network manager's job. A systems analyst studies a system's objectives, requirements and constraints, then designs and implements the information system.", False)
M("x-a1-network-manager", 'A', 1, ['資訊科技專業人員'],
  "禮堂的 Wi-Fi 經常斷線，防火牆亦記錄到有人嘗試入侵。應由哪位專業人員負責處理？",
  ["網絡管理員", "系統分析員", "程式員", "數據庫管理員"],
  "網絡管理員負責監督和維護網絡，確保它運作有效、安全和有良好效能。",
  "The Wi-Fi in the school hall keeps dropping and the firewall has logged attempted break-ins. Which specialist should deal with this?",
  ["Network manager", "Systems analyst", "Programmer", "Database administrator"],
  "A network manager oversees and maintains the network so that it runs efficiently, securely and with good performance.", 0)
M("x-a1-programmer", 'A', 1, ['資訊科技專業人員'],
  "哪位資訊系統專業人員根據系統設計編寫程式碼，並測試和修正程式錯誤？",
  ["程式員", "網絡管理員", "技術員", "數據庫管理員"],
  "程式員按照系統分析員的設計編寫程式，並進行測試和除錯。",
  "Which IS specialist writes the program code from the system design, then tests it and fixes the bugs?",
  ["Programmer", "Network manager", "Technician", "Database administrator"],
  "A programmer writes, tests and debugs the code according to the systems analyst's design.", 0)
M("x-a1-technician", 'A', 1, ['資訊科技專業人員'],
  "一部教師電腦的記憶體損壞，需要更換並重新安裝作業系統。這通常由哪位專業人員負責？",
  ["技術員", "系統分析員", "程式員", "數據庫管理員"],
  "技術員負責安裝、維修和保養硬件及軟件，例如更換零件和安裝作業系統。",
  "A teacher's computer has a faulty memory module that must be replaced, and the operating system reinstalled. Which specialist usually does this?",
  ["Technician", "Systems analyst", "Programmer", "Database administrator"],
  "A technician installs, repairs and maintains hardware and software, such as replacing parts and setting up the operating system.", 0)
M("x-a1-collect-web", 'A', 1, ['數據收集'],
  "同學做專題研習，需要香港過去十年每日的雨量紀錄。最快捷的電腦數據收集方法是：",
  ["在網上下載天文台公布的每日雨量數據", "在學校天台裝雨量計，每天記錄讀數", "向同學發出網上問卷，詢問下雨的日子", "訪問天氣節目主持人，了解過往雨量"],
  "這些數據已經公開發布，用電腦在互聯網搜尋和下載最快捷；自己裝雨量計只能得到將來的數據，問卷和訪問則不能提供十年準確的每日數字。",
  "For a project, a student needs Hong Kong's daily rainfall for the past ten years. The quickest computer-based way to collect the data is:",
  ["Download the Observatory's published daily rainfall data", "Set up a rain gauge on the school roof and record it daily", "Send students an online questionnaire about rainy days", "Interview a weather presenter about past rainfall"],
  "The data is already published, so searching for it and downloading it is quickest; your own rain gauge only gives future readings, and questionnaires or interviews cannot give ten years of accurate daily figures.", 0)
M("x-a1-interview-when", 'A', 1, ['數據收集'],
  "在以下哪一種情況下，訪談比網上問卷更合適？",
  ["深入了解部分學生感到壓力的原因，並即時追問", "收集全校 900 名學生的校服尺碼和數量", "統計各班同學對三款午餐的投票結果", "收集 600 位家長選擇的家長日時段"],
  "涉及個人經歷、敏感議題或需要追問澄清的情況，較適合訪談；大量簡單、答案固定的數據則用網上問卷較快。",
  "In which case is an interview more suitable than an online questionnaire?",
  ["Exploring why some students feel stressed, with follow-up questions", "Collecting the uniform sizes of all 900 students", "Counting each class's votes for three lunch choices", "Collecting 600 parents' choices of parents' day time slots"],
  "Personal experiences, sensitive topics and answers that need follow-up questions suit interviews; lots of simple, fixed answers are faster with an online questionnaire.", 0)
M("x-a1-scores-to-info", 'A', 2, ['數據與資訊'],
  "健身室的手機程式記錄了會員兩個月來為課堂給的 1 至 10 分評分。這些原始分數在甚麼時候才成為**資訊**？",
  ["經處理和分析，變得有意義時", "輸入試算表後", "存進雲端數據庫後", "收集到足夠多評分、可以填滿整個表格時"],
  "原始評分只是數據；要經過處理和分析，有了上下文和意義（例如「星期日課堂的平均分由 8.1 跌至 6.4」），才成為可協助作決定的資訊。輸入、儲存或增加數量都不會令數據變成資訊。",
  "A gym's app has recorded members' 1–10 ratings of its classes for two months. When do these raw scores become **information**?",
  ["When they are analysed into something meaningful", "When they are typed into a spreadsheet", "When they are stored in a cloud database", "When enough ratings are collected to fill a whole table"],
  "Raw ratings are data; they become information only after processing and analysis give them context and meaning (e.g. 'the Sunday class average fell from 8.1 to 6.4') that help decisions. Typing, storing or collecting more does not.", 0)
M("x-a1-mic-record", 'A', 1, ['輸入設備'],
  "記者用智能電話錄下一段訪問。電話內負責收錄說話聲音的輸入設備是：",
  ["麥克風", "喇叭", "觸控屏幕", "鏡頭"],
  "麥克風把聲音轉成數碼音效數據；喇叭是輸出設備。",
  "A reporter records an interview on a smartphone. Which built-in input device captures the voices?",
  ["Microphone", "Speaker", "Touchscreen", "Camera"],
  "The microphone turns sound into digital audio data; the speaker is an output device.", 0)
M("x-a1-audio-format", 'A', 1, ['檔案格式'],
  "一段訪問錄音最適合儲存為以下哪種檔案格式？",
  ["AAC", "GIF", "DOCX", "SVG"],
  "AAC 是常見的音效格式（手機錄音常用）；GIF 和 SVG 是圖像格式，DOCX 是文書處理文件。",
  "Which file format is most suitable for saving a recorded interview?",
  ["AAC", "GIF", "DOCX", "SVG"],
  "AAC is a common audio format (often used by phone recorders); GIF and SVG are image formats and DOCX is a word-processing document.", 0)
M("x-a1-speech-to-text", 'A', 1, ['數據與資訊'],
  "要把錄音中的說話自動轉成文字稿，應使用：",
  ["語音識別", "光學字符識別（OCR）", "容貌識別", "音效壓縮（例如轉成 MP3）"],
  "語音識別（常以人工智能輔助）把說話轉成文本；OCR 是把圖像中的文字轉成文本，容貌識別是認出人臉，壓縮只會縮小音效檔案。",
  "To turn the speech in a recording into a written transcript automatically, you should use:",
  ["Speech recognition", "Optical character recognition (OCR)", "Facial recognition", "Audio compression (e.g. to MP3)"],
  "Speech recognition (often AI-powered) turns spoken words into text; OCR turns the text in an image into text, facial recognition identifies faces, and compression only makes the audio file smaller.", 0)
M("x-a1-literacy-not", 'A', 1, ['資訊素養'],
  "以下哪一項**不是**具資訊素養的人應具備的能力？",
  ["盡量收集最多資訊，不論是否與題目有關", "判斷所需資訊的性質和範圍", "審查資訊來源是否可靠", "以符合道德和法例的方式使用資訊"],
  "資訊素養包括：判斷所需資訊、有效地獲取資訊、審查來源、有效運用資訊完成任務，以及合乎道德和法例地使用資訊。資訊越多不一定越好——不相關的資訊只會浪費時間。",
  "Which of these is **not** an ability an information-literate person should have?",
  ["Collecting as much information as possible, relevant or not", "Deciding the nature and extent of the information needed", "Questioning whether an information source is reliable", "Using information ethically and legally"],
  "Information literacy covers deciding what information is needed, accessing it efficiently, questioning sources, using it to complete a task, and using it ethically and legally. More is not always better: irrelevant information only wastes time.", 0)
M("x-a1-kbs-define", 'A', 1, ['知識型社會'],
  "以下哪一項最能描述「知識型社會」？",
  ["各類工作和生活都依靠知識與資訊科技的社會", "大部分人在使用機器的工廠工作的社會", "電腦和機械人已取代大部分工人的社會", "每個人都要有大學學位才找到工作的社會"],
  "在知識型社會中，全體市民在各類活動的生產過程裏，都運用知識、資訊科技和通訊系統。以工廠機器生產為主的是工業社會；知識型社會並不表示電腦取代了人或人人要有學位。",
  "Which best describes a 'knowledge-based society'?",
  ["A society where knowledge and IT drive people's work and daily life", "A society where most people work in factories that use machines", "A society where computers and robots have replaced most human workers", "A society where everyone needs a university degree to find a job"],
  "In a knowledge-based society, people in all kinds of activities use knowledge, information technology and communication systems in their production processes. Factory machine production describes an industrial society; it does not mean computers replace people or that everyone needs a degree.", 0)
M("x-a1-sw-file-manager", 'A', 1, ['應用軟件'],
  "要在桌面電腦上搜尋、移動、重新命名和整理資料夾內的檔案，應使用哪類軟件？",
  ["檔案管理軟件", "數據庫管理系統", "網頁瀏覽器", "文書處理軟件"],
  "檔案管理軟件（例如 Windows 的檔案總管）用來整理和搜尋電腦中的檔案；數據庫管理系統整理的是數據表中的記錄，網頁瀏覽器搜尋的是網上資訊。",
  "To search for, move, rename and organise the files in folders on a desktop computer, which type of software should you use?",
  ["File manager", "Database management system", "Web browser", "Word processor"],
  "A file manager (such as File Explorer on Windows) organises and searches the files on a computer; a DBMS organises records in tables, and a web browser searches online information.", 0)
M("x-a1-sw-spreadsheet", 'A', 1, ['應用軟件'],
  "學會司庫有全年的原始開支紀錄，想計算每月總額並繪製棒形圖。最合適的軟件類型是：",
  ["試算表", "文書處理軟件", "簡報軟件", "桌面排版軟件"],
  "試算表可用公式處理原始數據、計算總和，並直接繪製圖表。文書處理、簡報和桌面排版軟件雖可放入表格和圖表，但不適合計算大量原始數據。",
  "A club treasurer has a year of raw expense records and wants monthly totals and a bar chart. The most suitable type of software is:",
  ["Spreadsheet", "Word processor", "Presentation software", "Desktop publishing software"],
  "A spreadsheet processes raw data with formulas, works out totals and draws charts directly. Word processors, presentation and DTP software can hold tables and charts but are not built to calculate on lots of raw data.", 0)
M("x-a1-sw-presentation", 'A', 1, ['應用軟件'],
  "老師想在課堂上逐頁向全班展示一輯結合文字、相片、短片和聲效的內容，並按講解進度切換。最合適的軟件類型是：",
  ["簡報軟件", "桌面排版軟件", "文書處理軟件", "試算表"],
  "簡報軟件能把文字、圖像、影片和聲音等多媒體組合成投影片，逐頁向一群人展示。桌面排版軟件主要用來設計印刷品，例如海報和單張。",
  "A teacher wants to show the class, page by page as she talks, a sequence combining text, photos, short videos and sound effects. The most suitable type of software is:",
  ["Presentation software", "Desktop publishing software", "Word processor", "Spreadsheet"],
  "Presentation software combines text, images, video and sound into slides shown to a group one at a time. Desktop publishing software is mainly for designing printed items such as posters and leaflets.", 0)
M("x-a1-literacy-extent", 'A', 2, ['資訊素養'],
  "美琪在搜尋前先寫下：「只要香港的數字、只要最近五年、要官方來源」。她正在表現哪一項資訊素養能力？",
  ["判斷所需資訊的性質和範圍", "以符合道德和法例的方式使用資訊", "把資訊轉換成另一種形式", "有效地運用資訊完成特定任務"],
  "在搜尋之前界定需要甚麼資訊、要多詳細、涵蓋多大範圍，就是判斷所需資訊的性質和範圍。",
  "Before searching, Mabel writes down: 'Hong Kong figures only, last five years only, official sources.' Which information-literacy ability is she showing?",
  ["Deciding the nature and extent of the information needed", "Using information ethically and legally", "Converting information into another form", "Using information effectively to complete a task"],
  "Defining what information is needed, how detailed it must be and how wide it should go, before searching, is deciding the nature and extent of the information needed.", 0)
M("x-a1-literacy-ethical", 'A', 1, ['資訊素養'],
  "家明在簡報中使用一張網上相片前，先確認它的使用授權，並在相片下註明攝影師的名字。他表現了哪一項資訊素養能力？",
  ["以符合道德和法例的方式使用資訊", "判斷所需資訊的性質和範圍", "有效和高效地獲取資訊", "把資訊轉換成另一種形式"],
  "尊重版權、檢查授權條款並註明出處，屬於以符合道德和法例的方式使用資訊。",
  "Before using an online photo in his slides, Ka Ming checks its licence and credits the photographer under the photo. Which information-literacy ability is he showing?",
  ["Using information ethically and legally", "Deciding the nature and extent of the information needed", "Accessing information effectively and efficiently", "Converting information into another form"],
  "Respecting copyright, checking the licence terms and giving credit is using information ethically and legally.", 0)
M("x-a1-data-types-survey", 'A', 1, ['數據與資訊'],
  "青年中心用三種方法收集會員意見：書面意見卡、電話留言錄音和短片訪問。收集到的數碼數據類型是：",
  ["文本、音效和視像", "文本、圖像和音效", "只有音效和視像", "只有文本和視像"],
  "意見卡的內容是文本，留言錄音是音效，短片訪問是視像（通常亦包含音效）。",
  "A youth centre collects members' views in three ways: written comment cards, recorded phone messages and short video interviews. Which types of digital data are collected?",
  ["Text, audio and video", "Text, images and audio", "Audio and video only", "Text and video only"],
  "Comment cards give text, phone messages give audio, and video interviews give video (usually with audio too).", 0)
M("x-a1-survey-tool", 'A', 1, ['數據收集'],
  "以下哪一項是網上問卷調查工具？",
  ["Microsoft Forms", "Google Sheets", "Google Drive", "Microsoft Teams"],
  "Microsoft Forms（以及 Google 表單等）可建立網上問卷並自動收集回應。Google Sheets 是試算表（常用來存放回應），Google Drive 是雲端儲存，Microsoft Teams 是通訊協作平台。",
  "Which of these is an online survey tool?",
  ["Microsoft Forms", "Google Sheets", "Google Drive", "Microsoft Teams"],
  "Microsoft Forms (like Google Forms) builds online questionnaires and collects the responses automatically. Google Sheets is a spreadsheet (often where responses end up), Google Drive is cloud storage and Microsoft Teams is a chat and meeting platform.", 0)
M("x-a1-online-organize", 'A', 2, ['資訊處理'],
  "在資訊生命周期的「數據整理」步驟中，網上問卷比紙本問卷最大的好處是：",
  ["回應已是電子格式，可即時排序和分組", "回覆的人通常較多，樣本因而較大", "每份回應都會自動備份到雲端", "結果圖表會自動出現在會議簡報中"],
  "紙本問卷要先由人手輸入電腦才可整理；網上問卷的數據一開始已是電子格式，軟件可立即排序、分組和檢驗。其他選項分別屬於收集、儲存和演示，不是整理。",
  "In the **organization** step of the information life cycle, the biggest benefit of an online survey over a paper one is that:",
  ["Responses arrive in electronic form, ready to sort and group", "More people tend to reply, so the sample becomes larger", "Every response is backed up to the cloud automatically", "Charts of the results appear in the meeting slides by themselves"],
  "Paper forms must be typed into a computer before they can be organized; online responses are electronic from the start, so software can sort, group and check them at once. The other options belong to collection, storage and presentation, not organization.", 0)
M("x-a1-audio-group", 'A', 1, ['檔案格式'],
  "以下哪一組**全部**都是音效檔案格式？",
  ["MP3、WAV、AAC", "MP3、MP4、AVI", "TXT、WAV、PNG", "AAC、DOCX、GIF"],
  "MP3、WAV 和 AAC 都是音效格式；MP4 和 AVI 是視像格式，TXT 和 DOCX 是文本，PNG 和 GIF 是圖像。",
  "Which group contains **only** audio file formats?",
  ["MP3, WAV, AAC", "MP3, MP4, AVI", "TXT, WAV, PNG", "AAC, DOCX, GIF"],
  "MP3, WAV and AAC are audio formats; MP4 and AVI are video, TXT and DOCX are text, and PNG and GIF are images.", 0)
M("x-a1-literacy-convert", 'A', 1, ['資訊素養'],
  "李老師把問卷調查的試算表數據製成圖表，再剪輯成短片放進簡報。這最直接表現了哪一項資訊素養能力？",
  ["運用資訊科技把資訊轉換成另一種形式", "審查資訊來源是否可靠", "判斷所需資訊的性質和範圍", "以符合道德和法例的方式使用資訊"],
  "把表格數據變成圖表和短片，就是運用資訊科技把資訊由一種形式轉換成另一種更合適的形式。",
  "Mr Lee turns the survey's spreadsheet data into charts, then into a short video for his slides. Which information-literacy ability does this show most directly?",
  ["Using IT to convert information into another form", "Questioning whether the source is reliable", "Deciding the nature and extent of information needed", "Using information ethically and legally"],
  "Turning table data into charts and video is using IT to convert information from one form into another, more suitable one.", 0)
M("x-a1-cycle-table", 'A', 2, ['資訊處理'],
  "下表顯示青年中心處理一項會員調查的步驟。P 和 Q 分別是哪兩個資訊處理流程？",
  ["P：數據整理　Q：數據傳送", "P：數據分析　Q：數據演示", "P：數據收集　Q：數據傳送", "P：數據整理　Q：數據處理"],
  "按年齡組別把回應分組排列是數據整理（P）；把檔案經電郵送到總部是數據傳送（Q）。",
  "The table shows how a youth centre handles a member survey. Which processes are P and Q?",
  ["P: organization, Q: transmission", "P: analysis, Q: presentation", "P: data collection, Q: transmission", "P: organization, Q: processing"],
  "Sorting the responses into age groups is organization (P); emailing the file to head office is transmission (Q).", 0,
  zfig=fig_survey_table('zh'), efig=fig_survey_table('en'))
M("x-a1-cycle-processing", 'A', 1, ['資訊處理'],
  "調查結束後，職員把每個答案轉成數值（例如「非常同意」記作 5），令數據可以進行統計分析。這屬於資訊生命周期的哪個流程？",
  ["數據處理", "數據演示", "數據傳送", "數據收集"],
  "把數據轉換成適合分析的格式屬於數據處理；處理之後才進行分析，最後演示結果。",
  "After a survey, staff convert every answer into a number (e.g. 'Strongly agree' = 5) so that the data can be analysed statistically. Which process of the information life cycle is this?",
  ["Processing", "Presentation", "Transmission", "Data collection"],
  "Converting data into a form suitable for analysis is processing; analysis comes next, and the results are presented last.", 0)

# ---------------------------------------------------------------- figures for chapter 2
def fig_members(lang):
    if lang == 'zh':
        rows = [['行', '姓名', '級別', '電話', '年齡'], ['1', '林詠詩', 'B', '61830274', '15'], ['2', '張志輝', 'P', '90471365', '16'],
                ['3', '葉凱盈', 'A', '935128406', '14'], ['4', '', 'C', '51247738', '17'], ['5', '謝文傑', 'B', '68350912', '230']]
    else:
        rows = [['Row', 'Name', 'Level', 'Phone', 'Age'], ['1', 'Lam Wing Sze', 'B', '61830274', '15'], ['2', 'Cheung Chi Fai', 'P', '90471365', '16'],
                ['3', 'Yip Hoi Ying', 'A', '935128406', '14'], ['4', '', 'C', '51247738', '17'], ['5', 'Tse Man Kit', 'B', '68350912', '230']]
    return svg(540, 222, grid_table(10, 8, [60, 190, 80, 130, 60], 34, rows, size=15))


def fig_signup(lang):
    L = (['建立帳戶', '用戶名稱', '電郵', '再次輸入電郵', '! 用戶名稱須有 5 至 15 個字元', '! 兩個電郵地址不相同', '提交'] if lang == 'zh' else
         ['Create account', 'Username', 'Email', 'Re-enter email', '! Username must be 5–15 characters', '! The two email addresses do not match', 'Submit'])
    b = R(10, 6, 520, 290, fill=BOX2) + T(270, 34, L[0], 17, bold=True) + Ln(10, 46, 530, 46, sw=1)
    for lab, val, warn, y in ((L[1], 'ab3', L[4], 62), (L[2], 'kelly.ng@mail.hk', None, 128), (L[3], 'kelly.ng@mial.hk', L[5], 178)):
        b += T(152, y + 21, lab, 15, 'end') + R(165, y, 330, 32, fill=BOX) + T(177, y + 21, val, 15, 'start')
        if warn: b += T(165, y + 52, warn, 14, 'start', RED)
    b += R(215, 248, 110, 34, fill=BOX, stroke=GOLD) + T(270, 270, L[6], 15, fill=GOLD, bold=True)
    return svg(540, 302, b)


def fig_menu(lang):
    z = lang == 'zh'
    tx = '文字' if z else 'Text'
    rows = [['欄位名稱', '例子', '欄位類型', '欄位長度'] if z else ['Field name', 'Example', 'Field type', 'Field length'],
            ['DISH_CODE', 'N012', tx, '4'], ['DISH_NAME', 'Baked pork chop rice', tx, '30'], ['PRICE', '38.5', 'X', '5'],
            ['SOLD_TODAY', '126', 'Y', 'Q'], ['COUNTER', 'C2', 'Z', '2']]
    b = T(15, 24, ('數據表：' if z else 'Table: ') + 'MENU', 15, 'start', bold=True)
    b += grid_table(10, 36, [140, 190, 100, 100], 34, rows, gold={(3, 2), (4, 2), (5, 2), (4, 3)})
    return svg(550, 250, b)


def fig_players():
    rows = [['PLAYER_ID', 'NAME', 'POSITION', 'GOALS', 'BIRTH_YEAR'], ['30418', 'Ivan Ng', 'FW', '7', '2010'], ['30422', 'Chloe Lau', 'MF', '4', '2011'],
            ['30455', 'Ben Sit', 'FW', '7', '2010'], ['30461', 'Dora Kwok', 'DF', '1', '2011'], ['30479', 'Alan Yau', 'MF', '4', '2009'],
            ['30480', 'Eric Poon', 'GK', '0', '2010']]
    return svg(560, 266, T(15, 22, 'PLAYERS', 15, 'start', bold=True) + grid_table(10, 34, [110, 130, 100, 80, 120], 32, rows))


# ---------------------------------------------------------------- Chapter 2 (Compulsory A)
M("x-a2-truncation-not-manual", 'A', 1, ['數據控制', '錯誤類型'],
  "以下哪一種錯誤是由電腦儲存或計算數值的方式造成，而**不是**由人手輸入數據造成？",
  ["截尾錯誤（truncation error）", "位置調換錯誤（transposition error）", "轉錄錯誤（transcription error）", "數據源錯誤（data source error）"],
  "截尾錯誤是數值超出可儲存的位數或精確度、多出的部分被截去而產生；其餘三種都是人手輸入數據時的錯誤來源。",
  "Which error is caused by the way a computer stores or calculates numbers, **not** by people entering data?",
  ["Truncation error", "Transposition error", "Transcription error", "Data source error"],
  "A truncation error happens when digits beyond the space or precision available are cut off; the other three are sources of error when people enter data.", 0)
M("x-a2-rfid-checkin", 'A', 1, ['數據控制'],
  "長跑活動要為 2 000 名跑手登記報到。以下哪種輸入方法最可靠、最少出錯？",
  ["在讀取器上拍一下號碼布內的 RFID 晶片", "用鍵盤輸入號碼布上的號碼", "在平板電腦上手寫號碼", "讀出號碼，讓語音識別軟件輸入"],
  "RFID 讀取器直接從晶片讀出編號，不經人手抄寫，最少出錯；鍵盤、手寫和語音輸入都可能出現轉錄錯誤。",
  "A marathon must check in 2 000 runners. Which input method is the most reliable, with the fewest errors?",
  ["Tapping the RFID chip in the runner's bib on a reader", "Typing the bib number on a keyboard", "Handwriting the number on a tablet", "Reading the number aloud to speech recognition software"],
  "An RFID reader reads the number straight from the chip with no human copying, so it makes the fewest errors; keyboard, handwriting and speech input can all cause transcription errors.", 0)
M("x-a2-check-digit-ean", 'A', 1, ['數據驗證', '校驗位'],
  "以下哪一個號碼的最後一位是**檢查數位**（check digit）？",
  ["零食包裝上 13 位數字的條碼號碼", "8 位數字的香港手提電話號碼", "以短訊收到的 6 位數字一次性密碼", "提款卡在櫃員機使用的 4 位數字密碼"],
  "商品條碼（EAN-13）的最後一位是由前 12 位計算出來的檢查數位，用來發現讀取或輸入錯誤。電話號碼和密碼雖然也是一串數字，但沒有由其他位計算出來的檢查數位。",
  "Which of these numbers ends with a **check digit**?",
  ["The 13-digit barcode number on a snack pack", "An 8-digit Hong Kong mobile phone number", "A 6-digit one-time password sent by SMS", "The 4-digit PIN used with a bank's ATM card"],
  "The last digit of an EAN-13 product barcode is a check digit calculated from the first 12, so reading or typing errors can be spotted. Phone numbers and passwords are also strings of digits, but none of their digits is calculated from the others.", 0)
M("x-a2-odd-even-same", 'A', 2, ['同位檢查'],
  "一條數據線路原本使用奇檢測（odd parity），現改為偶檢測（even parity）。以下哪一項正確？",
  ["能偵測的錯誤與改動前完全一樣", "改動後能偵測兩個位元同時出錯", "改動後能自動更正單一位元錯誤", "改動後會漏掉單一位元錯誤"],
  "奇檢測和偶檢測原理相同，只是約定 1 的總數是奇數還是偶數；兩者都能偵測一個（或奇數個）位元出錯，都偵測不到偶數個位元出錯，也都不能更正錯誤。",
  "A data link that used odd parity is switched to even parity. Which statement is correct?",
  ["It detects exactly the same errors as before", "It can now detect two bits flipped together", "It can now correct a single-bit error", "It will now miss single-bit errors"],
  "Odd and even parity work the same way and only differ in whether the total number of 1s should be odd or even; both catch one (or any odd number of) flipped bits, both miss an even number of flipped bits, and neither can correct errors.", 0)
M("x-a2-not-reduce-errors", 'A', 1, ['數據控制'],
  "以下哪一種做法**不能**減少輸入數據時出錯？",
  ["每天為數據檔案製作備份", "雙重數據輸入", "數據有效性檢驗", "要求用戶把數據輸入兩次"],
  "備份能在檔案損毀或遺失時還原數據，但輸入時打錯的數據也會照樣被備份，所以不能減少輸入錯誤；其餘三種都能減少或發現輸入錯誤。",
  "Which practice does **not** reduce data entry errors?",
  ["Making a backup of the data file every day", "Double data entry", "Data validation", "Asking the user to enter the data twice"],
  "A backup lets you restore data that is lost or damaged, but data typed wrongly is backed up just the same, so it does not reduce entry errors; the other three reduce or catch input errors.", 0)
YN("x-a2-validation-not-correct", 'A', 2, ['數據驗證', '數據核實'],
   "商店的存貨系統會拒絕大於 999 的數量。這可以保證輸入的每個數量都和送貨單上的數量**相同**嗎？",
   "數據有效性檢驗只檢查數據是否合理；把 240 誤打成 420 仍在 999 以內，不會被拒絕。要確保與原始文件相同，須用數據核實（verification），例如輸入兩次或雙重數據輸入。",
   "A shop's stock system rejects any quantity above 999. Does this guarantee that every quantity entered is the **same** as on the delivery note?",
   "Validation only checks that data is reasonable; typing 240 as 420 is still below 999 and is accepted. Making sure data matches the source needs verification, such as entering it twice or double data entry.", False)
M("x-a2-parity-which", 'A', 3, ['同位檢查'],
  "一部電腦收到以下四組 8 位元數據，每組最後一位是奇偶檢驗位。已知其中**剛好三組**傳送正確。系統使用的是哪一種奇偶檢測？" + code("10110100\n01110011\n11100000\n00010101"),
  ["奇檢測", "偶檢測", "無法判斷"],
  "數一數每組 1 的數目：4、5、3、3。有三組是奇數，只有一組是偶數；既然有三組正確，系統必定使用奇檢測，而第一組出錯。",
  "A computer receives the four 8-bit groups below; the last bit of each is the parity bit. Exactly **three** groups arrived correctly. Which parity is the system using?" + code("10110100\n01110011\n11100000\n00010101"),
  ["Odd parity", "Even parity", "Cannot be decided"],
  "Count the 1s in each group: 4, 5, 3, 3. Three groups have an odd count and only one is even; since three are correct, the system must use odd parity and the first group is the faulty one.", 0)
F("x-a2-hierarchy-record", 'A', 1, ['數據組織'],
  "在數據組織的層級中，介乎「數據表」與「欄」之間的是哪一層？",
  "由大至小：數據庫 → 數據表 → 記錄 → 欄。一個數據表由多個記錄組成，每個記錄由多個欄組成。",
  "In the hierarchy of data organization, which level lies between a table and a field?",
  "From largest to smallest: database → table → record → field. A table holds many records, and each record is made of fields.",
  ['記錄', '紀錄', 'record', 'records', 'row'])
M("x-a2-key-vehicle", 'A', 1, ['數據組織', '主鍵'],
  "停車場系統有一個「車輛」數據表。以下哪一個欄位最適合作為主關鍵碼？",
  ["車牌號碼", "車主的身份證號碼", "車主姓名", "車款及顏色"],
  "每部車的車牌號碼都是獨一無二的。車主身份證號碼雖然獨一無二，但同一位車主可以擁有多部車，在「車輛」表中便會重複；姓名、車款和顏色更會大量重複。",
  "A car park system has a Vehicles table. Which of these fields is best as the primary key?",
  ["Registration mark", "Owner's HKID number", "Owner's name", "Model and colour"],
  "Every vehicle's registration mark is unique. An owner's HKID number is unique to the person, but one owner can have several cars, so it would repeat in a Vehicles table; names, models and colours repeat even more.", 0)
M("x-a2-speed-order", 'A', 1, ['儲存媒介', '檔案存取'],
  "以下哪一項按**讀取某個隨機位置的記錄**的速度由快至慢排列？",
  ["固態硬碟 > 硬碟 > 磁帶", "硬碟 > 固態硬碟 > 磁帶", "磁帶 > 固態硬碟 > 硬碟", "固態硬碟 > 磁帶 > 硬碟"],
  "固態硬碟沒有活動部件，存取最快；硬碟要移動讀寫頭並等待碟片轉到位置；磁帶只能順序存取，要捲到該位置，最慢。",
  "Which list is in order from fastest to slowest for reading **one record at a random position**?",
  ["SSD > hard disk > magnetic tape", "Hard disk > SSD > magnetic tape", "Magnetic tape > SSD > hard disk", "SSD > magnetic tape > hard disk"],
  "An SSD has no moving parts, so it is fastest; a hard disk must move its head and wait for the platter to spin round; tape can only be read sequentially and must wind to the spot, so it is slowest.", 0)
M("x-a2-tape-advantage", 'A', 1, ['儲存媒介'],
  "用作每月備份時，磁帶比硬碟優勝的地方是：",
  ["每 GB 的儲存成本較低", "可以更快直接讀取任何一個記錄", "尋找時間較短", "可以即時在原位更新個別記錄"],
  "磁帶每單位容量的成本低，亦較耐震，適合大量備份；但它只能順序存取，直接讀取或更新記錄都比硬碟慢。",
  "For monthly backups, an advantage of magnetic tape over a hard disk is:",
  ["Lower storage cost per GB", "Faster direct access to any record", "Shorter seek time", "Records can be updated in place instantly"],
  "Tape costs little per unit of capacity and is shock-resistant, which suits large backups; but it is sequential-access only, so reading or updating one record is slower than on a hard disk.", 0)
M("x-a2-form-query-report", 'A', 1, ['數據庫', 'DBMS'],
  "學校圖書館的數據庫管理系統中：X 讓職員在畫面上逐本輸入新書資料；Y 找出兩年內從未借出的書；Z 把結果加上標題和總數，整齊地列印給校長。X、Y、Z 分別是：",
  ["表單、查詢、報表", "查詢、表單、報表", "報表、查詢、表單", "表單、報表、查詢"],
  "表單（form）用來輸入和修改記錄；查詢（query）按條件抽取數據；報表（report）把結果整理成適合列印的格式。",
  "In a school library's DBMS: X lets staff key in new books one at a time on screen; Y finds the books not borrowed for two years; Z prints the result neatly for the principal with headings and totals. What are X, Y and Z?",
  ["Form, query, report", "Query, form, report", "Report, query, form", "Form, report, query"],
  "A form is for entering and editing records; a query extracts the data that meets some conditions; a report lays out results in a format ready for printing.", 0)
YN("x-a2-name-not-range", 'A', 1, ['數據驗證'],
   "網上報名表要求填寫「姓名」。**範圍檢查**適合用來檢驗姓名嗎？",
   "範圍檢查用於有上下限的數值或日期，例如年齡或分數；姓名沒有數值範圍，最適合用完整性檢查（presence check）確保不留空。",
   "An online entry form asks for the applicant's name. Is a **range check** suitable for validating the name?",
   "A range check suits numbers or dates with upper and lower limits, such as ages or marks; a name has no numeric range, so a presence check that it is not left blank suits best.", False)
M("x-a2-fixed-value-form", 'A', 1, ['數據驗證'],
  "學校數據庫的「級別」欄只可以是 S1、S2、S3、S4、S5 或 S6。最適合的數據有效性檢驗是：",
  ["固定值檢查（fixed value check）", "範圍檢查", "檢查數位", "欄位長度檢查"],
  "數據只可以是幾個指定值之一，應用固定值檢查；S1 至 S6 是文字代碼，不是數值範圍。長度檢查會讓「S9」或「X1」通過。",
  "In a school database, the 'Form' field can only be S1, S2, S3, S4, S5 or S6. The most suitable validation check is:",
  ["Fixed value check", "Range check", "Check digit", "Field length check"],
  "When the data must be one of a few allowed values, use a fixed value check; S1–S6 are text codes, not a numeric range. A length check would let 'S9' or 'X1' through.", 0)
M("x-a2-email-field", 'A', 1, ['數據組織', '數據類型'],
  "數據表中有一個欄位儲存會員的**電郵地址**。最合適的欄位類型和欄位長度是：",
  ["文字，60", "文字，20", "數字，60", "數字，20"],
  "電郵地址包含字母和符號，須用文字類型；長度要足以容納較長的地址，例如 chantaiman2009@student.school.edu.hk 已有 36 個字元，20 並不足夠。",
  "A field stores members' **email addresses**. The most suitable field type and field length are:",
  ["Text, 60", "Text, 20", "Numeric, 60", "Numeric, 20"],
  "Email addresses contain letters and symbols, so the field must be text; it also needs room for long addresses: chantaiman2009@student.school.edu.hk already has 36 characters, so 20 is not enough.", 0)
YN("x-a2-filter-not-delete", 'A', 1, ['數據庫', '篩選'],
   "在數據表上套用**篩選**，只顯示中五學生的記錄。其他學生的記錄會因此被永久刪除嗎？",
   "篩選只是暫時隱藏不符合條件的記錄，取消篩選後便會再顯示；只有刪除或更新記錄才會永久改變數據表的內容。",
   "A **filter** is applied to a table so that only Form 5 students' records are shown. Are the other students' records permanently removed?",
   "A filter only hides the records that do not match for now; they reappear when the filter is cleared. Only deleting or updating records changes the table permanently.", False)
M("x-a2-qr-errors", 'A', 1, ['數據控制', '錯誤類型'],
  "網店不再由職員用鍵盤輸入包裹的追蹤編號，改為用掃描器讀取包裹上的 QR 碼。以下哪一組錯誤會因此大大減少？",
  ["轉錄錯誤和位置調換錯誤", "數據源錯誤和位置調換錯誤", "轉錄錯誤和截尾錯誤", "數據源錯誤和截尾錯誤"],
  "機器直接讀碼，職員不會看錯打錯（轉錄錯誤），也不會把字元次序調亂（位置調換錯誤）；但如果包裹上的編號本身已錯（數據源錯誤），掃描也無法改正。",
  "An online shop stops having staff type parcel tracking numbers on a keyboard and scans the QR code on each parcel instead. Which pair of errors is greatly reduced?",
  ["Transcription and transposition errors", "Data source and transposition errors", "Transcription and truncation errors", "Data source and truncation errors"],
  "The machine reads the code directly, so staff cannot misread or mistype characters (transcription) or swap their order (transposition); if the number on the parcel is already wrong (a data source error), scanning cannot fix it.", 0)
M("x-a2-data-source-error", 'A', 2, ['數據控制', '錯誤類型'],
  "以下哪一項屬於**數據源錯誤**？",
  ["教練遲了按停錶，成績表上寫的時間已經錯了", "職員把成績表上的 58.3 輸入成 53.8", "職員把成績表上手寫的 7 看成 1 並輸入", "系統為配合欄位，把 58.36 存成 58.3"],
  "數據源錯誤指原始文件或來源本身已經錯誤，即使輸入完全正確，數據仍然是錯的。第二項是位置調換錯誤，第三項是轉錄錯誤，第四項是截尾錯誤。",
  "Which of these is a **data source error**?",
  ["The coach stopped the stopwatch late, so the time on the sheet is wrong", "A clerk types the time 58.3 from the sheet into the system as 53.8", "A clerk misreads a handwritten 7 on the result sheet as a 1", "The system stores 58.36 as 58.3 to fit the field"],
  "A data source error means the source itself is wrong, so the data is wrong even if it is typed in perfectly. The second option is a transposition error, the third a transcription error and the fourth a truncation error.", 0)
YN("x-a2-survey-source-error", 'A', 1, ['數據控制', '錯誤類型'],
   "一項電話調查詢問受訪者每星期使用電子屏幕的時間。一位受訪者其實用了 25 小時，卻隨口答「10 小時」，訪問員正確地輸入了「10」。這屬於數據源錯誤嗎？",
   "錯誤來自受訪者提供的資料本身，訪問員輸入時並沒有出錯，所以是數據源錯誤。數據核實也發現不到這種錯誤。",
   "A phone survey asks people how many hours a week they spend on screens. One person actually spent 25 hours but casually answers '10 hours', and the interviewer correctly types in '10'. Is this a data source error?",
   "The error comes from the information the respondent gave, not from the typing, so it is a data source error. Verification cannot catch it either.", True)

SHEET_Z = ["第 2 行：級別是 P", "第 3 行：電話有 9 位", "第 4 行：姓名留空", "第 5 行：年齡是 230"]
SHEET_E = ["Row 2: level is P", "Row 3: 9-digit phone", "Row 4: name is blank", "Row 5: age is 230"]
M("x-a2-sheet-fixed", 'A', 2, ['數據驗證'],
  "下表是羽毛球會的新會員資料（級別只分 A、B、C 三級）。以下哪一項錯誤可以用**固定值檢查**發現？", SHEET_Z,
  "級別只可以是 A、B 或 C 其中之一，「P」不在指定值之內，固定值檢查會拒絕它。年齡 230 則要靠範圍檢查發現。",
  "The table shows new members of a badminton club (the only levels are A, B and C). Which error can a **fixed value check** find?", SHEET_E,
  "The level must be one of A, B or C, and 'P' is not one of them, so a fixed value check rejects it. The age of 230 needs a range check.", 0,
  zfig=fig_members('zh'), efig=fig_members('en'))
M("x-a2-sheet-length", 'A', 2, ['數據驗證'],
  "下表是羽毛球會的新會員資料。以下哪一項錯誤可以用**欄位長度檢查**發現？", SHEET_Z,
  "香港電話號碼固定是 8 位數字，第 3 行有 9 位，欄位長度檢查會拒絕它。",
  "The table shows new members of a badminton club. Which error can a **field length check** find?", SHEET_E,
  "Hong Kong phone numbers are always 8 digits; row 3 has 9, so a field length check rejects it.", 1,
  zfig=fig_members('zh'), efig=fig_members('en'))
M("x-a2-sheet-presence", 'A', 2, ['數據驗證'],
  "下表是羽毛球會的新會員資料。以下哪一項錯誤可以用**完整性檢查**（presence check）發現？", SHEET_Z,
  "姓名是必須填寫的欄位，完整性檢查會發現第 4 行的姓名留空。",
  "The table shows new members of a badminton club. Which error can a **presence check** find?", SHEET_E,
  "The name must be filled in, so a presence check finds that row 4 has no name.", 2,
  zfig=fig_members('zh'), efig=fig_members('en'))
F("x-a2-even-parity-12bit", 'A', 2, ['同位檢查'],
  "使用**偶**檢測（even parity）。以下三組 12 位元數據各要加上一個奇偶檢驗位。依次寫出 A、B、C 的三個檢驗位（例如 `011`）。" + code("A: 1100 0101 1110\nB: 0011 1100 0110\nC: 1000 0000 0001"),
  "數 1 的數目：A 有 7 個（奇數），檢驗位要是 1；B 有 6 個，檢驗位是 0；C 有 2 個，檢驗位是 0。答案是 100。",
  "Using **even** parity, each 12-bit group below needs one parity bit. Write the three parity bits for A, B and C in order (e.g. `011`)." + code("A: 1100 0101 1110\nB: 0011 1100 0110\nC: 1000 0000 0001"),
  "Count the 1s: A has 7 (odd), so its parity bit is 1; B has 6, so 0; C has 2, so 0. The answer is 100.",
  ['100', '1,0,0'])
M("x-a2-parity-swap", 'A', 2, ['同位檢查'],
  "以下哪一種傳送錯誤是奇偶檢測**偵測不到**的？",
  ["相鄰的一個 0 和一個 1 互換了位置", "奇偶檢驗位本身在傳送時反轉了", "三個數據位元同時由 1 變成 0", "一個數據位元由 0 變成 1"],
  "0 和 1 互換位置後，1 的總數不變，奇偶性也不變，所以偵測不到。檢驗位本身反轉、或一個或三個（奇數個）位元改變，都會令 1 的數目的奇偶性改變，因而被發現。",
  "Which transmission error can a parity check **not** detect?",
  ["Two neighbouring bits 0 and 1 swap places", "The parity bit itself flips during transfer", "Three data bits flip from 1 to 0 together", "A single data bit flips from 0 to 1"],
  "Swapping a 0 and a 1 leaves the number of 1s unchanged, so the parity still looks right. A flipped parity bit, or one or three (an odd number of) flipped bits, changes whether the count is odd or even, so it is caught.", 0)
M("x-a2-verification-purpose", 'A', 1, ['數據核實'],
  "數據核實（verification）的主要目的是：",
  ["檢查輸入的數據與原始文件是否相同", "檢查數據是否符合預設規則、是否合理", "檢查數據在傳送途中有沒有被改變", "檢查所有必須填寫的欄位都沒有留空"],
  "數據核實比較輸入的數據與來源文件，找出抄錯或打錯。檢查數據是否合理、欄位是否留空，屬於數據有效性檢驗；檢查傳送途中的改變則用奇偶檢測等方法。",
  "The main purpose of data **verification** is to:",
  ["Check the input matches the source document", "Check the data obeys preset rules and is reasonable", "Check the data was not changed during transmission", "Check that no required field is left blank"],
  "Verification compares the entered data with the source document to catch copying or typing mistakes. Checking that data is reasonable or not blank is validation; checking for changes in transmission uses methods such as parity.", 0)
M("x-a2-validation-statement", 'A', 1, ['數據驗證'],
  "以下哪一項有關數據有效性檢驗（validation）的描述是正確的？",
  ["它仍可能接受一個合理但錯誤的數值", "它能保證每個被接受的數值都正確", "它把每項輸入與原始紙本文件逐一比較", "它需要第二位職員再輸入一次數據"],
  "數據有效性檢驗按規則確保數據合理和有效（例如在範圍內、格式正確），所以合理但錯誤的數值仍會通過；與原始文件比較或重新輸入屬於數據核實。",
  "Which statement about data **validation** is correct?",
  ["It can still accept a value that is reasonable but wrong", "It guarantees that every accepted value is correct", "It compares every entry with the original paper document", "It needs a second clerk to key in the data again"],
  "Validation only makes sure data is reasonable and valid (in range, in the right format and so on); comparing with the source or re-typing is verification.", 0)
M("x-a2-form-length", 'A', 1, ['數據驗證'],
  "下圖是一個網站的註冊表格。「用戶名稱」下的警告訊息來自哪一種數據有效性檢驗？",
  ["欄位長度檢查", "範圍檢查", "固定值檢查", "檢查數位"],
  "警告要求用戶名稱有 5 至 15 個字元，檢查的是字元數目，所以是欄位長度檢查。規則：用戶名稱的長度必須在 5 至 15 個字元之間。",
  "The picture shows a website's sign-up form. Which validation check produces the warning under 'Username'?",
  ["Field length check", "Range check", "Fixed value check", "Check digit"],
  "The warning requires 5 to 15 characters, so it checks how many characters were entered: a field length check. Rule: the username must be 5–15 characters long.", 0,
  zfig=fig_signup('zh'), efig=fig_signup('en'))
M("x-a2-form-reenter", 'A', 2, ['數據核實'],
  "下圖的註冊表格要求用戶「再次輸入電郵」。這是哪一種數據核實方法？為甚麼需要它？",
  ["輸入數據兩次；找出電郵中的打字錯誤", "雙重數據輸入；由兩位職員各自輸入電郵", "完整性檢查；確保電郵欄不是空白", "格式檢查；確保電郵包含 @ 符號"],
  "由同一用戶再輸入一次並比較兩者，是「輸入數據兩次」的核實方法。電郵一旦打錯，格式看來仍然合理，確認郵件卻無法送到用戶。雙重數據輸入要由兩個人輸入；完整性和格式檢查屬於有效性檢驗，不是核實。",
  "The sign-up form in the picture makes users 're-enter email'. Which verification method is this, and why is it needed?",
  ["Entering data twice; to catch typos in the email", "Double data entry; two clerks each key in the email", "Presence check; the email box must not be blank", "Format check; the email must contain an @ sign"],
  "The same user typing it again and comparing the two is the 'enter data twice' verification method. A mistyped email still looks valid, but the confirmation email would never reach the user. Double data entry needs two people; presence and format checks are validation, not verification.", 0,
  zfig=fig_signup('zh'), efig=fig_signup('en'))
M("x-a2-menu-types", 'A', 1, ['數據組織', '數據類型'],
  "下圖是學校飯堂 MENU 數據表的結構。X、Y、Z 最合適的欄位類型分別是：",
  ["數字、數字（整數）、文字", "文字、數字（整數）、文字", "數字、數字（整數）、數字", "數字、文字、文字"],
  "PRICE 有小數並會用來計算，應用數字；SOLD_TODAY 是要加減的整數數量；COUNTER 的值（如 C2）包含字母，必須用文字。",
  "The picture shows the structure of a school canteen's MENU table. The most suitable field types for X, Y and Z are:",
  ["Numeric, numeric (integer), text", "Text, numeric (integer), text", "Numeric, numeric (integer), numeric", "Numeric, text, text"],
  "PRICE has decimals and is used in calculations, so it is numeric; SOLD_TODAY is a whole-number count; COUNTER values such as C2 contain a letter, so it must be text.", 0,
  zfig=fig_menu('zh'), efig=fig_menu('en'))
F("x-a2-menu-length", 'A', 1, ['數據組織'],
  "參考下圖的 MENU 數據表。SOLD_TODAY 的數值由 0 至 1500。如果欄位長度以位數計算，Q 最少應是多少？",
  "最大值 1500 有 4 位數字，所以欄位長度最少是 4。",
  "Refer to the MENU table below. SOLD_TODAY ranges from 0 to 1500. If the field length counts digits, what is the smallest possible value of Q?",
  "The largest value, 1500, has 4 digits, so the field length must be at least 4.", ['4'],
  zfig=fig_menu('zh'), efig=fig_menu('en'))
M("x-a2-menu-name-short", 'A', 2, ['數據組織'],
  "參考下圖的 MENU 數據表（DISH_NAME 儲存菜式的英文名稱）。如果為節省空間，把 DISH_NAME 的欄位長度由 30 減至 12，主要問題是：",
  ["較長的菜式名稱會被截短或拒絕", "DISH_NAME 須改為數字類型", "按菜式名稱搜尋會變慢", "DISH_NAME 不能再用來排序"],
  "例子「Baked pork chop rice」已有 20 個字元，長度 12 會令很多菜式名稱被截短或無法輸入。欄位變短不會令搜尋變慢，也不影響類型或排序。",
  "Refer to the MENU table below (DISH_NAME stores a dish's English name). If DISH_NAME's field length is cut from 30 to 12 to save space, the main problem is that:",
  ["Longer dish names would be cut short or rejected", "DISH_NAME would have to become numeric", "Searching by dish name would become slower", "DISH_NAME could no longer be sorted"],
  "The example 'Baked pork chop rice' already has 20 characters, so a length of 12 would cut many names short or refuse them. A shorter field does not slow searching or change the type or sorting.", 0,
  zfig=fig_menu('zh'), efig=fig_menu('en'))
M("x-a2-menu-key", 'A', 1, ['數據組織', '主鍵'],
  "參考下圖的 MENU 數據表。哪一個欄位最適合作為主關鍵碼？",
  ["DISH_CODE", "DISH_NAME", "PRICE", "COUNTER"],
  "每款菜式的 DISH_CODE 都是獨一無二的短代碼；價錢和櫃位會重複，菜式名稱也可能重複。",
  "Refer to the MENU table below. Which field is best as the primary key?",
  ["DISH_CODE", "DISH_NAME", "PRICE", "COUNTER"],
  "Each dish's DISH_CODE is a unique short code; prices and counters repeat, and dish names may repeat too.", 0,
  zfig=fig_menu('zh'), efig=fig_menu('en'))
M("x-a2-menu-name-key", 'A', 2, ['數據組織', '主鍵'],
  "參考下圖的 MENU 數據表。為甚麼 DISH_NAME **不適合**作為主關鍵碼？",
  ["名稱可能重複，而且太長、易打錯", "文字欄位不能作為主關鍵碼", "主關鍵碼必須是第一個欄位", "名稱含有空格，關鍵碼不可有空格"],
  "主關鍵碼必須獨一無二，最好短而固定。菜式名稱可能重複，又長又易打錯。文字類型本身沒有問題——DISH_CODE 也是文字；主關鍵碼也不一定是第一個欄位。",
  "Refer to the MENU table below. Why is DISH_NAME **not** suitable as the primary key?",
  ["Names may repeat, and they are long and easy to mistype", "A text field cannot be a primary key", "A primary key must be the first field", "Names contain spaces, which keys cannot have"],
  "A primary key must be unique and is best short and fixed. Dish names can repeat and are long and easy to mistype. Being text is not the problem: DISH_CODE is text too.", 0,
  zfig=fig_menu('zh'), efig=fig_menu('en'))
M("x-a2-tape-offsite", 'A', 2, ['儲存媒介', '備份'],
  "一間物流公司每星期備份 40 TB 的紀錄一次，每份備份要送往另一地點的保險庫保存七年。最合適的儲存媒介是：",
  ["磁帶", "固態硬碟", "DVD-R", "USB 閃存記憶裝置"],
  "磁帶每單位儲存成本低、容量大、耐震，適合大量、長期、要運送的備份；備份本來就是順序讀寫，磁帶存取慢的缺點影響不大。",
  "A logistics company backs up 40 TB of records every week, and each backup is sent to a vault at another site and kept for seven years. The most suitable storage medium is:",
  ["Magnetic tape", "Solid-state drive", "DVD-R", "USB flash drive"],
  "Tape has a low cost per unit of storage, large capacity and good shock resistance, which suits large, long-term backups that are shipped; backups are written and read sequentially anyway, so tape's slow access matters little.", 0)
M("x-a2-hdd-archive", 'A', 2, ['儲存媒介'],
  "學校的影片資料庫伺服器需要約 60 TB 空間，成本要低，而且每天要多次直接開啟不同的影片。最合適的儲存媒介是：",
  ["硬碟", "磁帶", "藍光光碟", "固態硬碟"],
  "硬碟容量大、每 GB 成本低，並支援直接存取，尋找時間短；磁帶只能順序存取，光碟容量小又慢，固態硬碟則每 GB 成本較高。",
  "A school's video library server needs about 60 TB at low cost, and different videos are opened directly many times a day. The most suitable storage medium is:",
  ["Hard disks", "Magnetic tape", "Blu-ray discs", "Solid-state drives"],
  "Hard disks give large capacity at a low cost per GB, with direct access and short seek times; tape is sequential only, discs are small and slow, and SSDs cost more per GB.", 0)
M("x-a2-laptop-ssd", 'A', 1, ['儲存媒介'],
  "為甚麼大部分輕薄筆記簿電腦都使用固態硬碟而不是硬碟？",
  ["沒有活動部件：較輕、較快、較省電", "每 GB 的價錢比硬碟便宜", "同樣價錢下容量比硬碟大", "無論寫入多少次都不會損耗"],
  "固態硬碟使用閃存，沒有馬達和讀寫頭，重量輕、耗電少、耐震又快；但每 GB 的價錢通常比硬碟高，閃存經大量寫入後亦會損耗。",
  "Why do most thin notebook computers use an SSD rather than a hard disk?",
  ["No moving parts: lighter, faster, lower power", "It costs less per GB than a hard disk", "It holds more data for the same price", "It never wears out, however often written"],
  "An SSD uses flash memory with no motor or read/write head, so it is light, power-saving, shock-resistant and fast; but it usually costs more per GB than a hard disk, and flash cells do wear out after very many writes.", 0)
M("x-a2-not-direct-access", 'A', 1, ['檔案存取', '儲存媒介'],
  "以下哪一種儲存媒介**不支援**直接存取？",
  ["磁帶", "硬碟", "藍光光碟", "固態硬碟"],
  "磁帶必須捲到所需位置，只能順序存取；硬碟、光碟和固態硬碟都可以直接跳到任何位置讀取。",
  "Which storage medium does **not** support direct access?",
  ["Magnetic tape", "Hard disk", "Blu-ray disc", "Solid-state drive"],
  "Tape must be wound to the right position, so it is sequential access only; hard disks, optical discs and SSDs can jump straight to any location.", 0)
M("x-a2-usb-vs-dvd", 'A', 1, ['儲存媒介', '備份'],
  "以下哪一項是 USB 閃存記憶裝置在個人電腦備份上取代 CD-R 和 DVD-R 的原因？",
  ["很多新款筆記簿電腦已沒有光碟機", "DVD-R 的容量比大部分 USB 閃存記憶裝置大", "USB 閃存記憶裝置的數據可保存得更久", "DVD-R 可以重複寫入很多次"],
  "USB 閃存記憶裝置不用光碟機、存取較快、較耐震、容量也較大；DVD-R 只能寫入一次，容量只有 4.7 GB 左右。閃存並不比光碟保存得更久。",
  "Which is a reason USB flash drives have replaced CD-Rs and DVD-Rs for personal computer backups?",
  ["Many new laptops have no optical drive", "A DVD-R holds more than most USB flash drives", "USB flash drives keep data safe for longer", "A DVD-R can be rewritten many times"],
  "USB flash drives need no optical drive and are faster, more shock-resistant and larger; a DVD-R can be written only once and holds only about 4.7 GB. Flash memory does not keep data longer than discs.", 0)
M("x-a2-sort-steps", 'A', 3, ['數據庫', '排序'],
  "足球隊的 PLAYERS 數據表如下。教練想把記錄排序：入球（GOALS）最多的排最前；入球相同的，按姓名（NAME）由 A 至 Z 排列。如果每次只可按一個欄排序（排序時相同值會保持原本的次序），正確的步驟是：",
  ["先按 NAME 遞增排序，再按 GOALS 遞減排序", "先按 GOALS 遞減排序，再按 NAME 遞增排序", "先按 NAME 遞減排序，再按 GOALS 遞增排序", "先按 GOALS 遞增排序，再按 NAME 遞增排序"],
  "最後一次排序決定主要次序，所以要先按次要鍵（NAME 由 A 至 Z）排序，再按主要鍵（GOALS 由高至低）排序；入球相同的記錄會保留上一步的姓名次序。",
  "The PLAYERS table of a football team is shown. The coach wants the most GOALS first; players with the same goals should be in NAME order from A to Z. If you can sort by only one field at a time (equal values keep their previous order), the correct steps are:",
  ["Sort by NAME ascending, then by GOALS descending", "Sort by GOALS descending, then by NAME ascending", "Sort by NAME descending, then by GOALS ascending", "Sort by GOALS ascending, then by NAME ascending"],
  "The last sort sets the main order, so sort by the secondary key (NAME, A to Z) first and then by the main key (GOALS, high to low); players with equal goals keep the name order from the first step.", 0,
  fig=fig_players())
M("x-a2-sort-third", 'A', 2, ['數據庫', '排序'],
  "把下表按入球（GOALS）由多至少排序，入球相同的按姓名（NAME）由 A 至 Z 排列。排在**第 3 行**的是哪位球員？",
  ["Alan Yau", "Chloe Lau", "Ben Sit", "Ivan Ng"],
  "入球 7 的有 Ben Sit 和 Ivan Ng（B 在 I 前），入球 4 的有 Alan Yau 和 Chloe Lau（A 在 C 前），所以次序是 Ben Sit、Ivan Ng、Alan Yau……第 3 行是 Alan Yau。",
  "The table is sorted by GOALS from most to fewest, with ties in NAME order from A to Z. Which player is in **row 3**?",
  ["Alan Yau", "Chloe Lau", "Ben Sit", "Ivan Ng"],
  "Ben Sit and Ivan Ng have 7 goals (B before I), then Alan Yau and Chloe Lau have 4 (A before C), so the order is Ben Sit, Ivan Ng, Alan Yau and so on: row 3 is Alan Yau.", 0,
  fig=fig_players())
YN("x-a2-id-type-check", 'A', 2, ['數據驗證'],
   "PLAYERS 數據表的 PLAYER_ID 一定是 5 位數字（例如 30418）。職員把 30418 誤打成 `3O418`（數字 0 打成英文字母 O）。**類型檢查**能發現這個錯誤嗎？",
   "類型檢查只接受數字，字母 O 不是數字，所以會被拒絕。欄位長度檢查就發現不到，因為長度仍然是 5。",
   "In the PLAYERS table, PLAYER_ID is always 5 digits (e.g. 30418). A clerk types 30418 as `3O418` (the letter O instead of the digit 0). Can a **type check** catch this?",
   "A type check accepts only digits, and the letter O is not a digit, so it is rejected. A field length check would miss it because the length is still 5.", True,
   fig=fig_players())
M("x-a2-position-fixed", 'A', 1, ['數據驗證'],
  "PLAYERS 數據表的 POSITION 只可以是 GK、DF、MF 或 FW。使用固定值檢查時，以下哪一個輸入會被**拒絕**？",
  ["CF", "GK", "MF", "FW"],
  "固定值檢查只接受指定的幾個值；CF 不是 GK、DF、MF 或 FW，所以會被拒絕。",
  "POSITION in the PLAYERS table can only be GK, DF, MF or FW. With a fixed value check, which entry is **rejected**?",
  ["CF", "GK", "MF", "FW"],
  "A fixed value check accepts only the listed values; CF is not GK, DF, MF or FW, so it is rejected.", 0,
  fig=fig_players())
M("x-a2-name-type-check", 'A', 2, ['數據驗證'],
  "PLAYERS 數據表的 NAME 欄收到輸入「12345」。以下哪一種檢查最能拒絕這類輸入？",
  ["類型檢查", "完整性檢查（presence check）", "欄位長度檢查", "範圍檢查"],
  "「12345」不是空白，完整性檢查會接受它；長度 5 也合理，長度檢查亦會接受。類型檢查規定姓名只可包含字母和空格，便能拒絕全是數字的輸入。",
  "The NAME field of the PLAYERS table receives the entry '12345'. Which check best rejects this kind of entry?",
  ["Type check", "Presence check", "Field length check", "Range check"],
  "'12345' is not blank, so a presence check accepts it; a type check that allows only letters and spaces rejects an entry made of digits.", 0)
M("x-a2-backup-small", 'A', 2, ['儲存媒介', '備份'],
  "小店的數據庫約 3 GB。每月的備份必須存放在**獨立**的媒介上，並保存五年。以每份備份計，以下哪一項最便宜？",
  ["一張單層 DVD-R（4.7 GB）", "一個新的 64 GB USB 閃存記憶裝置", "一盒新的磁帶，另加一部磁帶機", "一個新的 1 TB 固態硬碟"],
  "3 GB 放得進一張 DVD-R，而一張 DVD-R 只需幾元；磁帶雖然每 GB 成本最低，但一盒磁帶加一部磁帶機，對每月只有 3 GB 的小店並不划算。",
  "A small shop's database is about 3 GB. Each month's backup must be kept on its **own** medium for five years. Which of these is cheapest per backup?",
  ["One single-layer DVD-R (4.7 GB)", "A new 64 GB USB flash drive", "A new tape cartridge plus a tape drive", "A new 1 TB SSD"],
  "3 GB fits on one DVD-R, which costs only a few dollars; tape has the lowest cost per GB, but a cartridge plus a tape drive is poor value for just 3 GB a month.", 0)
M("x-a2-cloud-advantage", 'A', 1, ['雲端儲存', '備份'],
  "與把備份燒錄在光碟上相比，把備份存放在雲端儲存服務的**優點**是：",
  ["有互聯網便可隨時隨地取得備份", "沒有互聯網連線時也能取得備份", "五年的總成本一定比光碟低", "數據不會離開店舖範圍"],
  "雲端備份可透過互聯網隨時隨地存取，亦方便多人共用；但它依賴網絡，數據存放在服務供應商的伺服器上，長期租用大量空間也未必比光碟便宜。",
  "Compared with burning backups onto discs, an **advantage** of keeping backups on a cloud storage service is:",
  ["Backups can be reached anywhere with Internet", "Backups can be reached with no Internet access", "The 5-year cost is always lower than discs", "The data never leaves the shop's premises"],
  "Cloud backups can be reached anytime, anywhere over the Internet and shared by several people; but they depend on the network and the data sits on the provider's servers.", 0)
YN("x-a2-cloud-risk", 'A', 1, ['雲端儲存', '數據保安'],
   "店主把載有顧客個人資料的備份放到雲端儲存服務。比起鎖在店內保險箱的光碟，這樣做會增加數據保安方面的風險嗎？",
   "數據存放在第三方的伺服器上並經互聯網存取，可能因帳戶被盜或服務供應商出事而外洩；長期租用大量雲端空間的費用亦可能較高。",
   "The shopkeeper puts backups containing customers' personal data on a cloud storage service. Compared with discs locked in the shop's safe, does this raise the data security risk?",
   "The data sits on a third party's servers reached over the Internet, so a stolen account or a breach at the provider could leak it; renting lots of cloud space for years can also cost more.", True)

# ---------------------------------------------------------------- figures for chapter 3
CODES = ['000', '001', '010', '011', '100', '101', '110', '111']
COLOURS = {'zh': ['黑', '紅', '綠', '藍', '黃', '白', '橙', '紫'], 'en': ['Black', 'Red', 'Green', 'Blue', 'Yellow', 'White', 'Orange', 'Purple']}


def fig_board(lang):
    """A 32 x 20 pixel scoreboard (drawn at 8 units per pixel) beside its 3-bit colour code table."""
    z = lang == 'zh'
    x0, y0, s = 34, 52, 8
    d = ''.join('M%d %dv160' % (x0 + i * s, y0) for i in range(1, 32)) + ''.join('M%d %dh256' % (x0, y0 + j * s) for j in range(1, 20))
    b = R(x0, y0, 256, 160, rx=0) + '<path d="%s" stroke="currentColor" stroke-width="0.5" stroke-opacity="0.35" fill="none"/>' % d
    b += Arrow(x0 + 120, 34, x0, 34, head=7) + Arrow(x0 + 136, 34, x0 + 256, 34, head=7) + T(x0 + 128, 39, '32', 14, bold=True)
    b += Arrow(18, y0 + 72, 18, y0, head=7) + Arrow(18, y0 + 88, 18, y0 + 160, head=7) + T(18, y0 + 85, '20', 14, bold=True)
    b += T(x0 + 128, 240, '記分板：32 × 20 像素' if z else 'Scoreboard: 32 × 20 pixels', 15)
    rows = [['代碼', '顏色'] if z else ['Code', 'Colour']] + [[c, n] for c, n in zip(CODES, COLOURS[lang])]
    b += grid_table(340, 14, [90, 110], 28, rows)
    return svg(560, 282, b)


def fig_strip(lang):
    z = lang == 'zh'
    seq = ['藍'] * 3 + ['紅'] + ['黃'] * 6 if z else ['Blue'] * 3 + ['Red'] + ['Yellow'] * 6
    fill = {'藍': BLUE, 'Blue': BLUE, '紅': RED, 'Red': RED, '黃': GOLD, 'Yellow': GOLD}
    b, w = '', 52
    for i, c in enumerate(seq):
        x = 20 + i * w
        b += T(x + w / 2, 30, i + 1, 13) + R(x, 40, w, 52, fill=fill[c], stroke=BOX2, sw=2, rx=0) + T(x + w / 2, 71, c, 12 if not z else 16, fill=BOX2, bold=True)
    for k, (name, cd) in enumerate(zip(seq[0:1] + seq[3:5], ['011', '001', '100'])):
        b += T(140 + k * 140, 130, '%s = %s' % (name, cd), 15)
    return svg(560, 150, b)


# ---------------------------------------------------------------- Chapter 3 (Compulsory A)
M("x-a3-den90-bin-hex", 'A', 2, ['數制', '十六進制'],
  "十進制數 90 的二進制和十六進制表示分別是：",
  ["1011010₂ 和 5A₁₆", "1011010₂ 和 5C₁₆", "1101010₂ 和 6A₁₆", "1011100₂ 和 5C₁₆"],
  "90 = 64 + 16 + 8 + 2，所以二進制是 1011010；由右至左每 4 位一組：101 | 1010 → 5 | A，即 5A。",
  "The binary and hexadecimal forms of the denary number 90 are:",
  ["1011010₂ and 5A₁₆", "1011010₂ and 5C₁₆", "1101010₂ and 6A₁₆", "1011100₂ and 5C₁₆"],
  "90 = 64 + 16 + 8 + 2, so binary is 1011010; grouping in fours from the right gives 101 | 1010 → 5 | A, i.e. 5A.", 0)
M("x-a3-hexb6", 'A', 2, ['數制', '十六進制'],
  "十六進制數 B6₁₆ 的二進制和十進制表示分別是：",
  ["1011 0110₂ 和 182", "1011 0110₂ 和 176", "1100 0110₂ 和 198", "0110 1011₂ 和 107"],
  "B = 1011，6 = 0110，所以是 1011 0110；十進制 = 11 × 16 + 6 = 182。176 是漏加了 6，198 是把 B 當成 12，107 是把兩組位元的次序倒轉了。",
  "The binary and denary forms of the hexadecimal number B6₁₆ are:",
  ["1011 0110₂ and 182", "1011 0110₂ and 176", "1100 0110₂ and 198", "0110 1011₂ and 107"],
  "B = 1011 and 6 = 0110, giving 1011 0110; denary = 11 × 16 + 6 = 182. 176 forgets the 6, 198 treats B as 12, and 107 swaps the two groups of bits.", 0)
M("x-a3-order-bases", 'A', 2, ['數制'],
  "把 75₁₀、1001010₂ 和 4C₁₆ 由小至大排列：",
  ["1001010₂ < 75₁₀ < 4C₁₆", "75₁₀ < 1001010₂ < 4C₁₆", "4C₁₆ < 75₁₀ < 1001010₂", "75₁₀ < 4C₁₆ < 1001010₂"],
  "1001010₂ = 64 + 8 + 2 = 74，4C₁₆ = 4 × 16 + 12 = 76，所以 74 < 75 < 76。數字的位數多，不代表數值大。",
  "Arrange 75₁₀, 1001010₂ and 4C₁₆ from smallest to largest:",
  ["1001010₂ < 75₁₀ < 4C₁₆", "75₁₀ < 1001010₂ < 4C₁₆", "4C₁₆ < 75₁₀ < 1001010₂", "75₁₀ < 4C₁₆ < 1001010₂"],
  "1001010₂ = 64 + 8 + 2 = 74 and 4C₁₆ = 4 × 16 + 12 = 76, so 74 < 75 < 76. Having more digits does not mean a bigger value.", 0)
M("x-a3-word-size", 'A', 1, ['儲存單位'],
  "以下哪一項有關數據單位的描述是正確的？",
  ["一個字（word）的長度視乎處理器而定", "一個字在所有電腦上都是 32 位元", "一個字節可表示 255 個不同的值", "4 個位元可表示 15 個不同的值"],
  "字的長度取決於處理器：16 位元處理器是 2 個字節，64 位元是 8 個字節。一個字節（8 位元）可表示 2⁸ = 256 個值，4 位元可表示 2⁴ = 16 個值——255 和 15 只是最大值。",
  "Which statement about units of data is correct?",
  ["The size of a word depends on the processor", "A word is 32 bits on every computer", "A byte can represent 255 different values", "4 bits can represent 15 different values"],
  "Word size depends on the processor: 2 bytes on a 16-bit CPU, 8 bytes on a 64-bit CPU. A byte (8 bits) represents 2⁸ = 256 values and 4 bits represent 2⁴ = 16; 255 and 15 are only the largest values.", 0)
F("x-a3-bytes-hex10000", 'A', 2, ['十六進制', '儲存單位'],
  "要儲存無號數值 10000₁₆，最少需要多少個完整的字節？",
  "每個十六進制數字對應 4 位元。10000₁₆ 是 1 後面加四個 0，即 1 位元加 16 位元 = 17 位元；2 個字節（16 位元）最多只到 FFFF₁₆，所以需要 3 個字節。",
  "What is the smallest whole number of bytes needed to store the unsigned value 10000₁₆?",
  "Each hex digit is 4 bits. 10000₁₆ is a 1 followed by four 0s: 1 bit plus 16 bits = 17 bits; 2 bytes (16 bits) only reach FFFF₁₆, so 3 bytes are needed.", ['3'])
F("x-a3-32bit-bytes", 'A', 1, ['儲存單位'],
  "一部 32 位元電腦的處理器每次可處理多少個字節的數據？",
  "32 位元 ÷ 8 = 4 個字節。（64 位元電腦則是 8 個字節。）",
  "A 32-bit computer's processor handles how many bytes of data at a time?",
  "32 bits ÷ 8 = 4 bytes. (A 64-bit computer handles 8 bytes.)", ['4'])
M("x-a3-14bit-max", 'A', 1, ['數制', '無號整數'],
  "14 位元無號二進制整數的最大值是：",
  ["16383", "16384", "8191", "32767"],
  "n 位元無號整數的最大值是 2ⁿ − 1 = 2¹⁴ − 1 = 16383。16384 是可表示數值的個數（包括 0）；8191 和 32767 分別是 13 位元和 15 位元的最大值。",
  "The largest value of a 14-bit unsigned binary integer is:",
  ["16383", "16384", "8191", "32767"],
  "The largest n-bit unsigned value is 2ⁿ − 1 = 2¹⁴ − 1 = 16383. 16384 is how many values there are (counting 0); 8191 and 32767 are the 13-bit and 15-bit maximums.", 0)
M("x-a3-sm-7bit-min", 'A', 2, ['符號數值'],
  "7 位元**符號數值**（sign-and-magnitude）整數可表示的最小值是：",
  ["−63", "−64", "−127", "−31"],
  "1 位元作符號，餘下 6 位元表示大小，最大為 2⁶ − 1 = 63，所以最小值是 −63。−64 是 7 位元二補碼的最小值。",
  "The smallest value of a 7-bit **sign-and-magnitude** integer is:",
  ["−63", "−64", "−127", "−31"],
  "One bit is the sign and the other 6 bits hold the size, at most 2⁶ − 1 = 63, so the smallest value is −63. −64 is the smallest 7-bit two's complement value.", 0)
M("x-a3-hex-add-7d5b", 'A', 2, ['十六進制'],
  "計算 7D₁₆ + 5B₁₆。",
  ["D8₁₆", "C8₁₆", "1D8₁₆", "D6₁₆"],
  "D + B = 13 + 11 = 24 = 16 + 8，寫 8 進 1；7 + 5 + 1 = 13 = D，答案是 D8₁₆（125 + 91 = 216）。C8 是漏了進位。",
  "Work out 7D₁₆ + 5B₁₆.",
  ["D8₁₆", "C8₁₆", "1D8₁₆", "D6₁₆"],
  "D + B = 13 + 11 = 24 = 16 + 8: write 8, carry 1; 7 + 5 + 1 = 13 = D, so the answer is D8₁₆ (125 + 91 = 216). C8 forgets the carry.", 0)
M("x-a3-twos-neg45", 'A', 2, ['二補碼'],
  "用 8 位元二補碼表示 −45：",
  ["11010011", "10101101", "11010010", "11010001"],
  "45 = 00101101；把各位元反轉得 11010010，再加 1 得 11010011。10101101 是符號數值，11010010 是一補碼（未加 1），11010001 是先加 1 再反轉的錯誤次序。",
  "Write −45 in 8-bit two's complement:",
  ["11010011", "10101101", "11010010", "11010001"],
  "45 = 00101101; invert every bit to get 11010010, then add 1 to get 11010011. 10101101 is sign-and-magnitude, 11010010 is one's complement (no +1), and 11010001 adds 1 before inverting.", 0)
YN("x-a3-unicode-ascii-same", 'A', 1, ['字符編碼', 'Unicode'],
   "在 Unicode 中，大楷字母 K 的編碼數值與 ASCII 相同（都是 75）嗎？",
   "Unicode 首 128 個編碼就是 ASCII，所以英文字母、數字和常用符號在兩者中的編碼數值相同。",
   "In Unicode, does the capital letter K have the same code number as in ASCII (75)?",
   "The first 128 Unicode code points are exactly ASCII, so English letters, digits and common symbols have the same code numbers in both.", True)
M("x-a3-thai-menu", 'A', 1, ['字符編碼', 'Unicode'],
  "一間泰國餐廳的電子餐牌在同一個檔案內有英文、繁體中文和泰文。應使用哪一種字符編碼？",
  ["Unicode（例如 UTF-8）", "Big5", "GB 2312", "ASCII"],
  "Big5 只包含繁體中文，GB 2312 主要是簡體中文，ASCII 只有英文字母和符號；只有 Unicode 能在同一檔案內同時表示多種文字。",
  "A Thai restaurant's digital menu has English, Traditional Chinese and Thai in one file. Which character encoding should it use?",
  ["Unicode (e.g. UTF-8)", "Big5", "GB 2312", "ASCII"],
  "Big5 covers Traditional Chinese, GB 2312 mainly Simplified Chinese, and ASCII only English letters and symbols; only Unicode can represent many scripts in one file.", 0)
M("x-a3-simp-trad", 'A', 2, ['字符編碼'],
  "一份文件同時有簡體字「学习」和繁體字「學習」。哪一種編碼能表示文件中的所有字？",
  ["Unicode", "Big5", "GB 2312", "前半用 Big5、後半用 GB 2312"],
  "Big5 沒有「学」「习」等簡體字，GB 2312 沒有「學」「習」等繁體字；一個純文字檔只能用一種編碼讀取，混用兩種會變成亂碼。Unicode 則同時包含簡繁字。",
  "A document contains both the simplified characters 「学习」 and the traditional characters 「學習」. Which encoding can represent every character in it?",
  ["Unicode", "Big5", "GB 2312", "Big5 for one half, GB 2312 for the other"],
  "Big5 has no simplified characters such as 学 and 习, and GB 2312 has no traditional ones such as 學 and 習; a plain text file is read with one encoding, so mixing two gives garbled text. Unicode includes both.", 0)
YN("x-a3-overflow-opposite", 'A', 2, ['溢出', '二補碼'],
   "在二補碼中，把一個正數和一個負數相加，有可能發生溢出嗎？",
   "正數加負數的結果一定介乎兩數之間，所以必定能以相同位數表示，不會溢出。只有兩個正數或兩個負數相加才可能溢出。",
   "In two's complement, can adding a positive number and a negative number ever cause overflow?",
   "The sum of a positive and a negative number always lies between the two, so it always fits in the same number of bits. Only two positives or two negatives can overflow.", False)
M("x-a3-overflow-three-reps", 'A', 3, ['溢出'],
  "計算 8 位元加法 `01100101` + `00111000`。如果兩個數都以同一種表示法理解，在哪些表示法下會發生**溢出**？",
  ["符號數值和二補碼", "只有無號整數", "三種表示法都會", "無號整數和二補碼"],
  "101 + 56 = 157，結果是 10011101。無號整數最大 255，157 放得下；符號數值和二補碼的 8 位元最大正數都是 127，兩個正數相加後最高位變成 1，看似負數，所以溢出。",
  "Work out the 8-bit addition `01100101` + `00111000`. If both numbers are read in the same representation, in which representations does **overflow** occur?",
  ["Sign-and-magnitude and two's complement", "Unsigned integers only", "All three representations", "Unsigned and two's complement"],
  "101 + 56 = 157, giving 10011101. Unsigned 8-bit goes up to 255, so 157 fits; sign-and-magnitude and two's complement only reach +127, and adding two positives has set the leftmost bit, so the result looks negative: overflow.", 0)
F("x-a3-ascii-to-big5", 'A', 2, ['字符編碼'],
  "一個 UTF-8 純文字檔只有 `Good luck, 5D!` 這 14 個字符。把它轉成 Big5 編碼後，檔案有多少個字節？",
  "Big5 與 UTF-8 一樣，以 1 個字節儲存英文字母、數字、空格和符號，只有中文字才用 2 個字節，所以檔案仍是 14 個字節，不會變成兩倍。",
  "A UTF-8 plain text file holds only the 14 characters `Good luck, 5D!`. After it is converted to Big5, how many bytes is the file?",
  "Like UTF-8, Big5 stores English letters, digits, spaces and symbols in 1 byte each and uses 2 bytes only for Chinese characters, so the file is still 14 bytes, not double.", ['14'])
F("x-a3-bin2den-179", 'A', 1, ['數制', '二進制'],
  "把二進制數 `10110011`₂ 轉換為十進制。",
  "128 + 32 + 16 + 2 + 1 = 179。",
  "Convert the binary number `10110011`₂ to denary.",
  "128 + 32 + 16 + 2 + 1 = 179.", ['179'])
F("x-a3-den2bin-43", 'A', 1, ['數制', '二進制'],
  "把十進制數 43 轉換為二進制。",
  "43 = 32 + 8 + 2 + 1，所以是 101011（或連續除以 2，由下而上讀餘數）。",
  "Convert the denary number 43 to binary.",
  "43 = 32 + 8 + 2 + 1, so it is 101011 (or divide by 2 repeatedly and read the remainders from the bottom up).", ['101011', '00101011'])
F("x-a3-hex2den-3b7", 'A', 2, ['十六進制'],
  "把十六進制數 `3B7`₁₆ 轉換為十進制。",
  "3 × 256 + 11 × 16 + 7 = 768 + 176 + 7 = 951。",
  "Convert the hexadecimal number `3B7`₁₆ to denary.",
  "3 × 256 + 11 × 16 + 7 = 768 + 176 + 7 = 951.", ['951'])
F("x-a3-den2hex-2765", 'A', 2, ['十六進制'],
  "把十進制數 2765 轉換為十六進制。",
  "2765 ÷ 16 = 172 餘 13（D）；172 ÷ 16 = 10 餘 12（C）；10 = A。由下而上讀出 ACD。驗算：10 × 256 + 12 × 16 + 13 = 2765。",
  "Convert the denary number 2765 to hexadecimal.",
  "2765 ÷ 16 = 172 r 13 (D); 172 ÷ 16 = 10 r 12 (C); 10 = A. Reading upwards gives ACD. Check: 10 × 256 + 12 × 16 + 13 = 2765.", ['ACD'])
F("x-a3-hex2bin-5e9", 'A', 1, ['十六進制', '二進制'],
  "把十六進制數 `5E9`₁₆ 轉換為二進制。",
  "逐位轉成 4 位元：5 = 0101，E = 1110，9 = 1001，所以是 0101 1110 1001。",
  "Convert the hexadecimal number `5E9`₁₆ to binary.",
  "Turn each digit into 4 bits: 5 = 0101, E = 1110, 9 = 1001, giving 0101 1110 1001.", ['010111101001', '10111101001'])
F("x-a3-bin2hex-c0b7", 'A', 1, ['十六進制', '二進制'],
  "把二進制數 `1100 0000 1011 0111`₂ 轉換為十六進制。",
  "每 4 位元一組：1100 = C，0000 = 0，1011 = B，0111 = 7，所以是 C0B7。中間的 0000 也要寫成 0，不可略去。",
  "Convert the binary number `1100 0000 1011 0111`₂ to hexadecimal.",
  "Take 4 bits at a time: 1100 = C, 0000 = 0, 1011 = B, 0111 = 7, giving C0B7. The 0000 group must still be written as 0.", ['C0B7'])
F("x-a3-hex-add-5c7", 'A', 2, ['十六進制'],
  "計算 `5C7`₁₆ + `2A9`₁₆，以十六進制作答。" + code("  5 C 7\n+ 2 A 9\n-------"),
  "7 + 9 = 16，寫 0 進 1；C + A + 1 = 23 = 16 + 7，寫 7 進 1；5 + 2 + 1 = 8。答案是 870₁₆（1479 + 681 = 2160）。",
  "Work out `5C7`₁₆ + `2A9`₁₆. Give the answer in hexadecimal." + code("  5 C 7\n+ 2 A 9\n-------"),
  "7 + 9 = 16: write 0, carry 1; C + A + 1 = 23 = 16 + 7: write 7, carry 1; 5 + 2 + 1 = 8. The answer is 870₁₆ (1479 + 681 = 2160).", ['870'])
F("x-a3-hex-sub-d12", 'A', 3, ['十六進制'],
  "計算 `D12`₁₆ − `6E7`₁₆，以十六進制作答。" + code("  D 1 2\n- 6 E 7\n-------"),
  "2 − 7 不夠減，借 1 得 18 − 7 = 11 = B；1 被借後變 0，0 − E 不夠減，再借 1 得 16 − 14 = 2；D 被借後變 C，C − 6 = 6。答案是 62B₁₆（3346 − 1767 = 1579）。",
  "Work out `D12`₁₆ − `6E7`₁₆. Give the answer in hexadecimal." + code("  D 1 2\n- 6 E 7\n-------"),
  "2 − 7 needs a borrow: 18 − 7 = 11 = B; the 1 becomes 0, and 0 − E borrows again: 16 − 14 = 2; D becomes C, and C − 6 = 6. The answer is 62B₁₆ (3346 − 1767 = 1579).", ['62B'])
F("x-a3-bin-add", 'A', 2, ['二進制加法'],
  "計算 8 位元二進制加法 `01011101` + `00100111`，以 8 位元作答。",
  "93 + 39 = 132 = 128 + 4，即 10000100。逐位相加時，連續的進位會一直推到最左邊。",
  "Work out the 8-bit binary sum `01011101` + `00100111`. Give the answer as 8 bits.",
  "93 + 39 = 132 = 128 + 4, which is 10000100. Adding bit by bit, the chain of carries runs all the way to the leftmost bit.", ['10000100'])
F("x-a3-bin-sub", 'A', 2, ['二進制'],
  "計算二進制減法 `10110010` − `00011011`，以 8 位元作答。",
  "178 − 27 = 151 = 128 + 16 + 4 + 2 + 1，即 10010111。",
  "Work out the binary subtraction `10110010` − `00011011`. Give the answer as 8 bits.",
  "178 − 27 = 151 = 128 + 16 + 4 + 2 + 1, which is 10010111.", ['10010111'])
F("x-a3-clips-64gb", 'A', 2, ['儲存單位', '檔案大小'],
  "每段影片 300 MB。一張 64 GB 的記憶卡最多可儲存多少段**完整**的影片？（1 GB = 1024 MB）",
  "64 × 1024 = 65536 MB；65536 ÷ 300 = 218.45…，只計完整的影片，所以是 218 段。",
  "Each video clip is 300 MB. At most how many **complete** clips fit on a 64 GB memory card? (1 GB = 1024 MB)",
  "64 × 1024 = 65536 MB; 65536 ÷ 300 = 218.45…, and only whole clips count, so 218.", ['218'])
F("x-a3-ebooks-1tb", 'A', 2, ['儲存單位', '檔案大小'],
  "每本電子書 3 MB。一個 1 TB 的硬碟最多可儲存多少本完整的電子書？（1 TB = 1024 GB，1 GB = 1024 MB）",
  "1 TB = 1024 × 1024 = 1048576 MB；1048576 ÷ 3 = 349525.33…，所以是 349525 本。",
  "Each e-book is 3 MB. At most how many complete e-books fit on a 1 TB drive? (1 TB = 1024 GB, 1 GB = 1024 MB)",
  "1 TB = 1024 × 1024 = 1048576 MB; 1048576 ÷ 3 = 349525.33…, so 349525 books.", ['349525', '349,525'])
F("x-a3-sm-neg75", 'A', 2, ['符號數值'],
  "用 8 位元**符號數值**（sign-and-magnitude）表示 −75。",
  "75 = 64 + 8 + 2 + 1 = 1001011（7 位元）；最左的符號位元是 1 代表負數，所以是 11001011。",
  "Write −75 as an 8-bit **sign-and-magnitude** number.",
  "75 = 64 + 8 + 2 + 1 = 1001011 (7 bits); the leftmost sign bit is 1 for negative, giving 11001011.", ['11001011'])
F("x-a3-twos-neg127", 'A', 2, ['二補碼'],
  "用 8 位元二補碼表示 −127。",
  "127 = 01111111；反轉得 10000000，再加 1 得 10000001。（10000000 代表 −128。）",
  "Write −127 in 8-bit two's complement.",
  "127 = 01111111; inverting gives 10000000, and adding 1 gives 10000001. (10000000 stands for −128.)", ['10000001'])
M("x-a3-twos-pos90", 'A', 1, ['二補碼'],
  "用 8 位元二補碼表示 **+90**：",
  ["01011010", "10100110", "11011010", "10100101"],
  "正數的二補碼與一般二進制相同：90 = 01011010。只有負數才需要反轉再加 1（10100110 其實是 −90）。",
  "Write **+90** in 8-bit two's complement:",
  ["01011010", "10100110", "11011010", "10100101"],
  "A positive number's two's complement is just its ordinary binary: 90 = 01011010. Only negative numbers are inverted and have 1 added (10100110 is actually −90).", 0)
M("x-a3-sm-two-zeros", 'A', 1, ['符號數值'],
  "在 8 位元符號數值（sign-and-magnitude）中，哪一對位元組合**都**代表 0？",
  ["00000000 和 10000000", "00000000 和 11111111", "10000000 和 11111111", "00000000 和 01111111"],
  "大小部分全是 0 時，符號位元是 0 或 1 都代表 0（+0 和 −0）。有兩個 0 是符號數值的主要缺點：浪費一個組合，比較數值時也較麻煩。",
  "In 8-bit sign-and-magnitude, which pair of bit patterns **both** stand for 0?",
  ["00000000 and 10000000", "00000000 and 11111111", "10000000 and 11111111", "00000000 and 01111111"],
  "When the magnitude bits are all 0, the sign bit can be 0 or 1 and the value is still 0 (+0 and −0). Having two zeros is the main drawback of sign-and-magnitude: one pattern is wasted and comparisons are harder.", 0)
M("x-a3-chars-ascii", 'A', 1, ['字符編碼', '檔案大小'],
  "一個以 ASCII 編碼的純文字檔剛好是 3 KB（1 KB = 1024 字節）。檔案內有多少個字符？",
  ["3072", "3000", "1536", "24576"],
  "ASCII 每個字符佔 1 個字節，3 × 1024 = 3072 個字符。3000 是誤用 1 KB = 1000 字節，24576 是位元數目。",
  "A plain text file encoded in ASCII is exactly 3 KB (1 KB = 1024 bytes). How many characters does it hold?",
  ["3072", "3000", "1536", "24576"],
  "Each ASCII character takes 1 byte, so 3 × 1024 = 3072 characters. 3000 wrongly uses 1 KB = 1000 bytes, and 24576 is the number of bits.", 0)
F("x-a3-chars-big5", 'A', 2, ['字符編碼', '檔案大小'],
  "一個以 Big5 編碼的純文字檔剛好是 3 KB（1 KB = 1024 字節）。Big5 中每個字符佔 1 或 2 個字節。檔案內**最少**有多少個字符？",
  "字符數最少時，每個字符都佔最多的 2 個字節：3072 ÷ 2 = 1536。",
  "A plain text file encoded in Big5 is exactly 3 KB (1 KB = 1024 bytes). In Big5 each character takes 1 or 2 bytes. What is the **smallest** possible number of characters in the file?",
  "There are fewest characters when every character takes the maximum 2 bytes: 3072 ÷ 2 = 1536.", ['1536'])
F("x-a3-chars-utf8", 'A', 2, ['字符編碼', '檔案大小'],
  "一個以 UTF-8 編碼的純文字檔剛好是 3 KB（1 KB = 1024 字節）。UTF-8 中每個字符佔 1 至 4 個字節。檔案內**最少**有多少個字符？",
  "字符數最少時，每個字符都佔最多的 4 個字節：3072 ÷ 4 = 768。",
  "A plain text file encoded in UTF-8 is exactly 3 KB (1 KB = 1024 bytes). In UTF-8 each character takes 1 to 4 bytes. What is the **smallest** possible number of characters in the file?",
  "There are fewest characters when every character takes the maximum 4 bytes: 3072 ÷ 4 = 768.", ['768'])
F("x-a3-add-9bit", 'A', 2, ['二進制加法'],
  "計算 `11110000` + `10100000`，寫出包括最左進位在內的完整 9 位元結果。",
  "240 + 160 = 400 = 256 + 128 + 16，即 110010000（最左的 1 是第 9 位元的進位）。",
  "Work out `11110000` + `10100000`. Give the full 9-bit result, including the carry on the left.",
  "240 + 160 = 400 = 256 + 128 + 16, which is 110010000 (the leftmost 1 is the carry into a 9th bit).", ['110010000'])
YN("x-a3-ovf-unsigned", 'A', 2, ['溢出', '無號整數'],
   "把 `11110000` 和 `10100000` 看作 8 位元**無號整數**相加。會發生溢出嗎？",
   "240 + 160 = 400，超過 8 位元無號整數的最大值 255；結果需要第 9 位元（有進位溢出），所以會溢出。",
   "`11110000` and `10100000` are added as 8-bit **unsigned** integers. Does overflow occur?",
   "240 + 160 = 400, more than the 8-bit unsigned maximum of 255; the result needs a 9th bit (a carry out), so it overflows.", True)
YN("x-a3-ovf-sm", 'A', 3, ['溢出', '符號數值'],
   "把 `11110000` 和 `10100000` 看作 8 位元**符號數值**（sign-and-magnitude）相加。會發生溢出嗎？",
   "11110000 = −112，10100000 = −32，總和是 −144；符號數值的 8 位元只可表示 −127 至 +127，所以會溢出。",
   "`11110000` and `10100000` are added as 8-bit **sign-and-magnitude** numbers. Does overflow occur?",
   "11110000 = −112 and 10100000 = −32, so the sum is −144; 8-bit sign-and-magnitude only covers −127 to +127, so it overflows.", True)
M("x-a3-ovf-twos", 'A', 3, ['溢出', '二補碼'],
  "把 `11110000` 和 `10100000` 看作 8 位元**二補碼**相加。以下哪一項正確？",
  ["沒有溢出；忽略進位後，結果 10010000 是 −112", "會溢出，因為最左邊有進位", "會溢出，因為兩個負數相加一定溢出", "沒有溢出；8 位元結果 10010000 代表 +144"],
  "11110000 = −16，10100000 = −96，總和 −112 在 −128 至 +127 之內。二補碼的最左進位可以忽略，8 位元結果 10010000 正是 −112，所以沒有溢出。",
  "`11110000` and `10100000` are added as 8-bit **two's complement** numbers. Which statement is correct?",
  ["No overflow; ignoring the carry, 10010000 is −112", "Overflow, because a carry comes out on the left", "Overflow, because adding two negatives always overflows", "No overflow; the 8-bit result 10010000 is +144"],
  "11110000 = −16 and 10100000 = −96, so the sum −112 lies within −128 to +127. In two's complement the carry out on the left is ignored, and the 8-bit result 10010000 is exactly −112: no overflow.", 0)
M("x-a3-twos-not-advantage", 'A', 2, ['二補碼', '符號數值'],
  "以下哪一項**不是**二補碼相對於符號數值的優點？",
  ["8 位元可表示更大的正數", "0 只有一種表示方法", "8 位元也可以表示 −128", "減法可以用加法完成"],
  "兩者的 8 位元最大正數都是 +127，所以二補碼並不能表示更大的正數；它的優點是只有一個 0、多表示一個負數（−128）、減法可化為加法，令 ALU 設計和溢出判斷更簡單。",
  "Which of these is **not** an advantage of two's complement over sign-and-magnitude?",
  ["It stores larger positive numbers in 8 bits", "Zero has only one representation", "8 bits can also represent −128", "Subtraction can be done by adding"],
  "Both have +127 as their largest 8-bit value, so two's complement holds no larger positive numbers; its advantages are a single zero, one extra negative value (−128), and subtraction done by addition, which makes the ALU and overflow checks simpler.", 0)
F("x-a3-board-bytes", 'A', 2, ['數據表示'],
  "下圖記分板有 32 × 20 個像素，每個像素用 3 位元的代碼表示顏色。儲存整塊記分板的一個圖案需要多少字節？",
  "32 × 20 = 640 個像素；640 × 3 = 1920 位元；1920 ÷ 8 = 240 字節。",
  "The scoreboard below has 32 × 20 pixels, and each pixel's colour is a 3-bit code. How many bytes are needed to store one pattern for the whole board?",
  "32 × 20 = 640 pixels; 640 × 3 = 1920 bits; 1920 ÷ 8 = 240 bytes.", ['240'],
  zfig=fig_board('zh'), efig=fig_board('en'))
M("x-a3-board-kb", 'A', 2, ['數據表示', '儲存單位'],
  "下圖記分板（32 × 20 像素，每像素 3 位元）的控制器要儲存 50 個不同圖案。最少需要多少記憶體？（1 KB = 1024 字節）",
  ["約 11.7 KB", "約 12.0 KB", "約 31.3 KB", "約 93.8 KB"],
  "每個圖案 640 × 3 ÷ 8 = 240 字節；50 個 = 12000 字節；12000 ÷ 1024 ≈ 11.7 KB。12.0 是用了 1000，31.3 是誤以為每像素 1 字節，93.8 是忘了除以 8。",
  "The controller of the scoreboard below (32 × 20 pixels, 3 bits per pixel) must store 50 different patterns. What is the least memory needed? (1 KB = 1024 bytes)",
  ["About 11.7 KB", "About 12.0 KB", "About 31.3 KB", "About 93.8 KB"],
  "Each pattern is 640 × 3 ÷ 8 = 240 bytes; 50 of them = 12000 bytes; 12000 ÷ 1024 ≈ 11.7 KB. 12.0 uses 1000, 31.3 assumes 1 byte per pixel, and 93.8 forgets to divide by 8.", 0,
  zfig=fig_board('zh'), efig=fig_board('en'))
M("x-a3-rle-decode", 'A', 2, ['數據表示', '壓縮'],
  "為節省記憶體，記分板改用 8 位元一組的編碼：**前 3 位元**是顏色代碼（見下表），**後 5 位元**是同一顏色連續像素的數目（1 至 31）。`10101101` 代表甚麼？",
  ["13 個白色像素", "21 個白色像素", "5 個白色像素", "13 個黃色像素"],
  "前 3 位元 101 = 白色；後 5 位元 01101 = 8 + 4 + 1 = 13，所以是 13 個連續的白色像素。21 是把前 5 位元當作數目，5 是只讀最後 3 位元，黃色是 100 不是 101。",
  "To save memory, the scoreboard switches to 8-bit codes: the **first 3 bits** are the colour code (see the table) and the **last 5 bits** are how many pixels in a row have that colour (1 to 31). What does `10101101` stand for?",
  ["13 white pixels", "21 white pixels", "5 white pixels", "13 yellow pixels"],
  "The first 3 bits, 101, mean white; the last 5 bits, 01101 = 8 + 4 + 1 = 13, so it is 13 white pixels in a row. 21 reads the first 5 bits as the count, 5 reads only the last 3 bits, and yellow is 100, not 101.", 0,
  zfig=fig_board('zh'), efig=fig_board('en'))
M("x-a3-rle-encode", 'A', 3, ['數據表示', '壓縮'],
  "記分板用 8 位元一組的編碼：前 3 位元是顏色代碼，後 5 位元是同一顏色連續像素的數目。下圖一行 10 個像素應編碼為：",
  ["01100011 00100001 10000110", "01100011 00100001 10000101", "00011011 00001001 00110100", "01100010 00100000 10000101"],
  "3 個藍：011 + 00011；1 個紅：001 + 00001；6 個黃：100 + 00110。第二項把 6 數成 5，第三項把數目放在前面，第四項把每個數目都減了 1。",
  "The scoreboard uses 8-bit codes: the first 3 bits are the colour code and the last 5 bits are how many pixels in a row have that colour. The row of 10 pixels below is encoded as:",
  ["01100011 00100001 10000110", "01100011 00100001 10000101", "00011011 00001001 00110100", "01100010 00100000 10000101"],
  "3 blue: 011 + 00011; 1 red: 001 + 00001; 6 yellow: 100 + 00110. The second option counts 6 as 5, the third puts the count first, and the fourth stores every count minus 1.", 0,
  zfig=fig_strip('zh'), efig=fig_strip('en'))
F("x-a3-rle-all-one", 'A', 3, ['數據表示', '壓縮'],
  "用同一種 8 位元編碼（前 3 位元顏色、後 5 位元連續數目，最多 31）儲存一個**全部像素都是藍色**的 32 × 20 記分板圖案，最少需要多少字節？",
  "共 640 個像素；每個字節最多代表 31 個像素；640 ÷ 31 = 20.6…，20 個字節只有 620 個像素不夠，所以要 21 個字節（比原本的 240 字節少得多）。",
  "Using the same 8-bit code (first 3 bits colour, last 5 bits run length, at most 31), what is the least number of bytes needed for a 32 × 20 scoreboard pattern that is **all blue**?",
  "There are 640 pixels and each byte covers at most 31; 640 ÷ 31 = 20.6…, and 20 bytes only cover 620 pixels, so 21 bytes are needed (far fewer than the original 240).", ['21'],
  zfig=fig_board('zh'), efig=fig_board('en'))
M("x-a3-rle-best", 'A', 2, ['數據表示', '壓縮'],
  "與每像素固定用 3 位元相比，這種「顏色 + 連續數目」的編碼在哪一種圖案下最能節省記憶體？",
  ["大部分是同一背景色，只有幾大塊其他顏色", "每 1 像素闊的直條紋顏色交替出現", "由 1 × 1 像素小格組成的棋盤格", "滿佈隨機顏色的小點"],
  "連續同色的像素越多，一個字節便能代表越多像素，節省越多；直條紋、棋盤格和隨機小點幾乎每個像素都轉色，每個字節只代表 1 個像素。",
  "Compared with a fixed 3 bits per pixel, for which pattern does this 'colour + run length' code save the most memory?",
  ["Mostly one background colour with a few big blocks", "Vertical stripes 1 pixel wide in alternating colours", "A checkerboard of 1 × 1 pixel squares", "Random coloured dots all over the board"],
  "The longer the runs of one colour, the more pixels each byte covers and the more is saved; stripes, checkerboards and random dots change colour almost every pixel, so each byte covers only 1 pixel.", 0)
YN("x-a3-rle-worse", 'A', 2, ['數據表示', '壓縮'],
   "如果圖案中每個像素都和下一個像素顏色不同，這種 8 位元「顏色 + 連續數目」編碼會比每像素固定用 3 位元**佔用更多**記憶體嗎？",
   "每個字節只能代表 1 個像素，即每像素用 8 位元，比原本的 3 位元多；而且解碼也要多花處理時間。",
   "If every pixel in a pattern has a different colour from the next one, does the 8-bit 'colour + run length' code use **more** memory than a fixed 3 bits per pixel?",
   "Each byte then covers just 1 pixel, i.e. 8 bits per pixel instead of 3; decoding also takes extra processing time.", True)


if __name__ == '__main__':
    ids = [q['id'] for q in Q]
    assert len(ids) == len(set(ids)), 'duplicate ids'
    for q in Q:
        assert q['id'].startswith(('x-a1-', 'x-a2-', 'x-a3-')), q['id']
        if q['k'] == 'm':
            assert len(q['zh']['o']) == len(q['en']['o']) and 0 <= q['a'] < len(q['zh']['o']), q['id']
        else:
            assert q['a'] and all(isinstance(a, str) for a in q['a']), q['id']
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'questions-extra3-a1.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump({'source': 'Cinderwatch workbook-aligned questions (original HKDSE ICT-style practice, written for this game)', 'count': len(Q), 'questions': Q}, f, ensure_ascii=False, indent=1)
    print('wrote', len(Q), 'questions to', out)
