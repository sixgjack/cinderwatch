#!/usr/bin/env python3
"""Workbook-aligned questions for Cinderwatch, Compulsory Part C (Internet and its applications),
chapters 5-8 and the integrated exercise.

Every question here is ORIGINAL: written for this game in our own words, with our own scenarios,
numbers, data, options, code and diagrams. The exercise lists of a set of HKDSE ICT workbooks
(Compulsory Part C, chapters 5-8 and the integrated exercise) were used only as a coverage
checklist: for each exercise item we wrote a new question that tests the same concept or skill at a
similar level. No stem, option, passage, scenario, table, figure or code was copied or translated
from them, and every diagram is our own SVG drawing.

Writes data/questions-extra3-c2.json in the same shape as data/questions-extra2.json.
Ids: x-c5-..., x-c6-..., x-c7-..., x-c8-... (chapters 5-8) and x-ci-... (Part C integrated exercise).

Kinds: 'm' multiple choice (a = index), 'f' fill in (a = accepted answers),
'm' with yn: True = yes/no or TRUE/FALSE question shown as two big buttons.
"""
import hashlib, json, os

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


def MF(id, t, d, tags, zs, zo, zx, es, eo, ex, a, fig=None, zf=None, ef=None):
    # Like M but keeps the given option order (for ordered lists such as "(1) only / (1) and (2) only ...").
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


def T(x, y, s, anchor='middle', size=14, fill='currentColor', bold=False, mono=False):
    return '<text x="%g" y="%g" text-anchor="%s" font-size="%d" fill="%s"%s%s>%s</text>' % (
        x, y, anchor, size, fill, ' font-weight="bold"' if bold else '', ' font-family="monospace"' if mono else '', _esc(s))


def R(x, y, w, h, fill=BOX, stroke='currentColor', rx=6, sw=1.5, dash=False):
    return '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" stroke="%s" stroke-width="%g"%s/>' % (
        x, y, w, h, rx, fill, stroke, sw, ' stroke-dasharray="6 4"' if dash else '')


def L(x1, y1, x2, y2, color='currentColor', sw=1.5, dash=False):
    return '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="%g"%s/>' % (
        x1, y1, x2, y2, color, sw, ' stroke-dasharray="5 4"' if dash else '')


def C(cx, cy, r, fill=BOX, stroke='currentColor', sw=1.5):
    return '<circle cx="%g" cy="%g" r="%g" fill="%s" stroke="%s" stroke-width="%g"/>' % (cx, cy, r, fill, stroke, sw)


def ARROW(x1, y1, x2, y2, color='currentColor', sw=1.8):
    # A straight arrow drawn with a line and a small triangle (no markers, no url()).
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 10 * math.cos(a) + 5 * math.sin(a), y2 - 10 * math.sin(a) - 5 * math.cos(a))
    p2 = (x2 - 10 * math.cos(a) - 5 * math.sin(a), y2 - 10 * math.sin(a) + 5 * math.cos(a))
    return L(x1, y1, x2 - 8 * math.cos(a), y2 - 8 * math.sin(a), color, sw) + '<polygon points="%g,%g %g,%g %g,%g" fill="%s"/>' % (
        x2, y2, p1[0], p1[1], p2[0], p2[1], color)


def browser(w, h, title=''):
    # A plain browser window frame with three dots and an address bar.
    b = R(8, 8, w - 16, h - 16, fill=BOX2, rx=8)
    b += L(8, 34, w - 8, 34)
    b += ''.join(C(x, 21, 5, fill=c, stroke='none') for x, c in ((24, RED), (40, GOLD), (56, GREEN)))
    b += R(74, 13, w - 96, 16, fill=BOX, rx=8, sw=1)
    if title: b += T(84, 26, title, anchor='start', size=13, mono=True)
    return b


# ================================================================ Chapter 5: Elementary web authoring

# ---- figure: page layout with four areas P, Q, R, S (letters only, language-neutral)
def fig_layout():
    b = browser(480, 266)
    b += R(22, 46, 436, 42) + T(240, 73, 'P', size=16, bold=True, fill=GOLD)
    b += R(22, 96, 318, 112) + T(181, 158, 'Q', size=16, bold=True, fill=GOLD)
    b += R(348, 96, 110, 112) + T(403, 158, 'R', size=16, bold=True, fill=GOLD)
    b += R(22, 216, 436, 32) + T(240, 237, 'S', size=16, bold=True, fill=GOLD)
    return svg(480, 266, b)


FIG_LAYOUT = fig_layout()


# ---- figure: a page with a breadcrumb trail inside a dashed box
def fig_crumbs(zh):
    items = ['主頁', '學會', '機械人學會', '2026 比賽'] if zh else ['Home', 'Clubs', 'Robotics Club', '2026 Contest']
    site = '晨曦中學' if zh else 'Sunrise Secondary School'
    b = browser(520, 200)
    b += R(22, 44, 476, 32, fill=BOX) + T(36, 65, site, anchor='start', size=15, bold=True)
    sp = ''
    for i, s in enumerate(items):
        if i: sp += '<tspan dx="7" fill="currentColor">›</tspan>'
        sp += '<tspan%s fill="%s"%s>%s</tspan>' % (' dx="7"' if i else '', BLUE if i < len(items) - 1 else 'currentColor',
                                                 ' text-decoration="underline"' if i < len(items) - 1 else '', _esc(s))
    b += R(18, 84, 484, 28, fill='none', stroke=GOLD, rx=4, dash=True)
    b += '<text x="30" y="103" font-size="14">%s</text>' % sp
    b += T(30, 138, items[-1], anchor='start', size=16, bold=True)
    for i, y in enumerate((154, 167, 180)):
        b += L(30, y, 470 - i * 70, y, color='#5a5f70', sw=4)
    return svg(520, 200, b)


# ---------------------------------------------------------------- 5 MCQ items
M("x-c5-html-job", 'C', 1, ['HTML', '網頁創作'], "在一個網頁中，哪一項工作主要由 HTML 負責？",
  ["定義結構，例如標題、段落和清單", "設定網頁各元素的顏色、字型和間距", "令按鈕在用戶點擊時作出即時反應", "把用戶在表格提交的資料存入數據庫"],
  "HTML 用標籤說明每部分內容是甚麼，即網頁的結構；顏色字型屬 CSS，點擊反應屬 JavaScript，存入數據庫要靠伺服器端程式。",
  "In a web page, which job belongs mainly to HTML?",
  ["Defining structure: headings, paragraphs, lists", "Setting the colours, fonts and spacing of each element", "Making buttons respond at once when the user clicks", "Saving data that users submit in forms into a database"],
  "HTML tags say what each piece of content is, giving the page its structure; colours and fonts are CSS, click responses are JavaScript, and saving to a database needs a server-side program.", 0)
M("x-c5-markup-why", 'C', 2, ['HTML'], "以下哪一項說明了 HTML 為甚麼是「標示語言」，而不是編程語言？",
  ["以標籤標記內容，沒有迴圈或判斷", "它必須先編譯，瀏覽器才能顯示", "它區分大小寫，`<P>` 和 `<p>` 是不同標籤", "它只能描述文字，不能加入圖像或影片"],
  "標示語言只用標籤（例如 `<h2>…</h2>`）標記內容的角色，沒有運算邏輯。HTML 不用編譯、標籤不分大小寫，也可嵌入多媒體。",
  "Which statement explains why HTML is a **markup** language rather than a programming language?",
  ["Tags label the content; there are no loops or decisions", "It must be compiled before a browser can display it", "It is case-sensitive, so `<P>` and `<p>` are different tags", "It can only describe text, not images or video"],
  "A markup language only labels the role of content with tags such as `<h2>…</h2>`; it has no processing logic. HTML is not compiled, its tags are not case-sensitive, and it can embed multimedia.", 0)
M("x-c5-html-false", 'C', 2, ['HTML'], "以下有關 HTML 的陳述，哪一項是**錯誤**的？",
  ["HTML 可以在網頁伺服器上執行程式，查詢數據庫", "標籤名稱不分大小寫，`<P>` 和 `<p>` 效果一樣", "HTML 網頁可以嵌入聲音和影片", "同一個 HTML 檔案可以在不同操作系統的瀏覽器中開啟"],
  "HTML 只描述網頁內容，由瀏覽器顯示；在伺服器上執行程式、查詢數據庫要靠伺服器端腳本（例如 PHP）。",
  "Which statement about HTML is **false**?",
  ["HTML can run programs on the web server to query a database", "Tag names are not case-sensitive: `<P>` and `<p>` work the same", "HTML pages can embed sound and video", "The same HTML file can be opened in browsers on different operating systems"],
  "HTML only describes content for the browser to display; running programs and database queries on the server needs a server-side script (e.g. PHP).", 0)
M("x-c5-hyperlink-what", 'C', 1, ['超連結'], "以下哪一項最能描述「超連結」？",
  ["點擊後會開啟另一網頁或檔案的元素", "網頁上任何以藍色加底線顯示的文字", "用來把 CSS 檔案載入網頁的 `<link>` 標籤", "在瀏覽器網址列輸入的 URL"],
  "超連結（`<a href>`）把網頁連接到其他資源；藍色底線只是常見樣式，`<link>` 是載入樣式表用的，網址列的 URL 也不是超連結。",
  "Which best describes a hyperlink?",
  ["An element that opens another page or file when clicked", "Any text on a page that is shown blue and underlined", "The `<link>` tag that loads an external CSS file into the page", "The URL typed into the browser's address bar"],
  "A hyperlink (`<a href>`) connects the page to another resource; blue underlining is only a common style, `<link>` loads style sheets, and the URL in the address bar is not a link.", 0)
M("x-c5-meta", 'C', 1, ['HTML', '元標記'], "`<head>` 內有一行 `<meta charset=\"UTF-8\">`。`<meta>` 標籤提供的是哪一類資料？",
  ["網頁的元數據，例如字元集", "顯示在瀏覽器分頁上的網頁標題", "每一頁都出現的導航連結", "只有網頁作者才看到的註解"],
  "`<meta>` 提供元數據（關於數據的數據），例如字元編碼、網頁描述；分頁標題由 `<title>` 設定，註解用 `<!-- -->`。",
  "Inside `<head>` there is the line `<meta charset=\"UTF-8\">`. What kind of information does a `<meta>` tag give?",
  ["Metadata about the page, e.g. its character set", "The page title shown on the browser tab", "Navigation links that appear on every page", "Comments that only the author of the page can read"],
  "`<meta>` gives metadata (data about the data) such as the character encoding or a description; the tab title comes from `<title>`, and comments use `<!-- -->`.", 0)
F("x-c5-href-fill", 'C', 1, ['HTML', '超連結'], "填寫空格，令按下「時間表」會開啟 `timetable.html`。只寫屬性名稱。" + code('<a ____="timetable.html">時間表</a>'),
  "`<a>` 標籤以 `href` 屬性指定連結的目的地。",
  "Fill in the blank so that clicking 'Timetable' opens `timetable.html`. Give only the attribute name." + code('<a ____="timetable.html">Timetable</a>'),
  "The `<a>` tag uses the `href` attribute to give the link's destination.", ['href'])
F("x-c5-sub-tag", 'C', 1, ['HTML', '文字格式'], "要正確顯示化學式 CO₂，數字 2 要放在哪一個標籤內（下標）？只寫標籤名稱，例如 `b`。",
  "`<sub>` 把文字顯示為下標，例如 `CO<sub>2</sub>`；`<sup>` 則是上標，例如 x²。",
  "To show the formula CO₂ correctly, the 2 must go inside which tag (subscript)? Give only the tag name, for example `b`.",
  "`<sub>` shows text as subscript, as in `CO<sub>2</sub>`; `<sup>` is superscript, as in x².", ['sub', '<sub>'])
F("x-c5-a-tag", 'C', 1, ['HTML', '超連結'], "填寫空格（只寫標籤名稱），令文字「圖書館」成為連往 `library.html` 的超連結。" + code('<____ href="library.html">圖書館</____>'),
  "超連結用 `<a>`（anchor）標籤建立，`href` 屬性指定目的地。`<link>` 只用於在 `<head>` 載入 CSS 等外部資源。",
  "Fill in the blank (tag name only) so that the text 'Library' becomes a hyperlink to `library.html`." + code('<____ href="library.html">Library</____>'),
  "A hyperlink is made with the `<a>` (anchor) tag, and its `href` attribute gives the destination. `<link>` only loads outside resources such as CSS in `<head>`.", ['a', '<a>'])
M("x-c5-not-format", 'C', 1, ['HTML', '文字格式'], "以下哪一個標籤**不是**用來格式化文字的？",
  ["`<ol>`", "`<i>`", "`<u>`", "`<strong>`"],
  "`<i>`、`<u>`、`<strong>` 改變文字的外觀（斜體、底線、粗體）；`<ol>` 建立編號清單，屬於結構而不是文字格式。",
  "Which of these tags is **not** used to format text?",
  ["`<ol>`", "`<i>`", "`<u>`", "`<strong>`"],
  "`<i>`, `<u>` and `<strong>` change how text looks (italic, underline, bold); `<ol>` builds a numbered list, which is structure, not text formatting.", 0)
M("x-c5-div", 'C', 1, ['HTML', '版面'], "設計師想把一個標題、一張圖片和兩段文字組合成一個方塊，再用一條 CSS 規則為整個方塊加上邊框。應使用哪個標籤把它們包起來？",
  ["`<div>`", "`<span>`", "`<p>`", "`<td>`"],
  "`<div>` 定義一個區塊（block），可包住多個元素。`<span>` 是行內（inline）元素，只宜包住一小段文字；`<p>` 內不可放標題；`<td>` 是表格儲存格。",
  "A designer wants to group a heading, a picture and two paragraphs into one box, then give the whole box a border with one CSS rule. Which tag should wrap them?",
  ["`<div>`", "`<span>`", "`<p>`", "`<td>`"],
  "`<div>` defines a block that can wrap several elements. `<span>` is inline and suits a few words; a `<p>` cannot contain headings; `<td>` is a table cell.", 0)
MF("x-c5-tag-rules", 'C', 2, ['HTML'], "以下哪些陳述正確？\n\n(1) `<br>` 沒有結束標籤。\n(2) `<img src=\"a.png\" alt=\"貓\">` 和 `<img alt=\"貓\" src=\"a.png\">` 顯示結果相同。\n(3) 每個 HTML 標籤都必須最少有一個屬性。",
   ["只有 (1)", "只有 (1) 和 (2)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
   "`<br>`、`<img>` 等空元素沒有結束標籤；屬性的先後次序不影響顯示；很多標籤（如 `<p>`、`<b>`）完全不需要屬性，所以 (3) 錯。",
   "Which statements are correct?\n\n(1) `<br>` has no end tag.\n(2) `<img src=\"a.png\" alt=\"cat\">` and `<img alt=\"cat\" src=\"a.png\">` display the same.\n(3) Every HTML tag must have at least one attribute.",
   ["(1) only", "(1) and (2) only", "(2) and (3) only", "(1), (2) and (3)"],
   "Empty elements such as `<br>` and `<img>` have no end tag; the order of attributes does not change the display; many tags (e.g. `<p>`, `<b>`) need no attributes at all, so (3) is wrong.", 1)
F("x-c5-min-files", 'C', 2, ['HTML', '網頁下載'], "瀏覽器開啟以下的 `sports.html`，並會把已下載的檔案暫存（cache）。在使用者按下任何連結**之前**，最少要下載多少個檔案才能顯示這個網頁？" + code(
    '<h1>運動會</h1>\n<img src="flag.png">\n<p>賽果如下</p>\n<img src="flag.png">\n<a href="final.mp4">觀看 100 米決賽</a>'),
  "要下載 `sports.html` 本身和 `flag.png`；兩個 `<img>` 用同一個網址，第二次直接用暫存。`final.mp4` 只是連結，按下才下載。共 2 個。",
  "A browser opens `sports.html` below and caches files it has downloaded. Before the user clicks anything, at least how many files must be downloaded to display the page?" + code(
    '<h1>Sports Day</h1>\n<img src="flag.png">\n<p>Results below</p>\n<img src="flag.png">\n<a href="final.mp4">Watch the 100 m final</a>'),
  "It needs `sports.html` itself and `flag.png`; both `<img>` tags use the same URL, so the second comes from the cache. `final.mp4` is only a link and is fetched when clicked. That makes 2.", ['2'])
MF("x-c5-same-display", 'C', 2, ['HTML', '文字格式'], "以下哪些組合的兩段 HTML 在瀏覽器中顯示結果**相同**？" + code(
    '(1) <b>出發</b> <i>現在</i>      和  <i>現在</i> <b>出發</b>\n(2) <em><u>勝利</u></em>      和  <u><em>勝利</em></u>\n(3) <img src="a.png" width="80">  和  <img width="80" src="a.png">'),
   ["只有 (1)", "只有 (2)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
   "(2) 只是兩個格式標籤的嵌套次序不同，效果一樣；(3) 只是屬性次序不同；(1) 的文字先後次序改變了，所以顯示不同。",
   "Which pairs of HTML code give the **same** display in a browser?" + code(
    '(1) <b>Go</b> <i>now</i>          and  <i>now</i> <b>Go</b>\n(2) <em><u>Win</u></em>          and  <u><em>Win</em></u>\n(3) <img src="a.png" width="80">  and  <img width="80" src="a.png">'),
   ["(1) only", "(2) only", "(2) and (3) only", "(1), (2) and (3)"],
   "In (2) only the nesting order of two formatting tags differs, so it looks the same; (3) only changes the order of attributes; in (1) the words swap places, so the display differs.", 2)
YN("x-c5-responsive-yn", 'C', 1, ['網頁設計', '響應式'], "一個網站在電腦上是三欄版面，在手機上會自動變成一欄，圖片也會縮小以配合螢幕。這是響應式網頁設計嗎？",
   "響應式網頁設計會按裝置的螢幕大小調整和重新排列網頁元素。",
   "A site shows three columns on a desktop but automatically becomes one column on a phone, with pictures shrunk to fit. Is this responsive web design?",
   "Responsive web design resizes and rearranges page elements to suit the device's screen size.", True)
M("x-c5-dropdown", 'C', 2, ['網頁設計', '表格'], "網上表格要求用戶從下拉式選單選擇居住地區，而不是自行輸入。以下哪一項**不是**這樣做的好處？",
  ["用戶可以輸入選單上沒有的地區", "減少串錯字等輸入錯誤", "所有輸入的值一致，方便統計", "用戶不用打字，選擇更快"],
  "下拉式選單限制輸入的選擇，可減少錯誤、統一數據及方便用戶；正因為選擇受限，用戶**不能**輸入選單以外的值。",
  "A web form asks users to pick their district from a drop-down list instead of typing it. Which is **not** a benefit of this?",
  ["Users can enter a district that is not on the list", "Fewer input errors such as misspellings", "Every entry uses the same spelling, so totals are easy to count", "Users choose quickly without any typing"],
  "A drop-down list limits the choices, which cuts errors, keeps data consistent and is quick to use; because choices are limited, users **cannot** enter values outside the list.", 0)
M("x-c5-colours", 'C', 1, ['網頁設計'], "網頁設計師為甚麼要小心選擇顏色組合？",
  ["顏色影響訪客情緒和文字是否易讀", "顏色組合決定網頁在搜尋器的排名高低", "用的顏色越少，網頁一定下載得越快", "瀏覽器只能顯示 16 種標準網頁顏色"],
  "例如醫療網站多用令人平靜的藍、綠色，購物網站用醒目顏色突出「購買」按鈕；對比亦影響易讀性。顏色對排名和下載速度影響甚微，瀏覽器可顯示數以百萬計的顏色。",
  "Why do web designers choose colour combinations carefully?",
  ["They affect visitors' mood and how readable the text is", "The colour scheme decides how high the page ranks in search engines", "Using fewer colours always makes the page download faster", "Browsers can only display 16 standard web colours"],
  "A clinic's site may use calm blues and greens, and a shop may make its 'Buy' button stand out; contrast also affects readability. Colour barely affects ranking or download speed, and browsers show millions of colours.", 0)
M("x-c5-mobile-design", 'C', 1, ['網頁設計', '流動裝置'], "為手機用戶設計網頁時，以下哪一項是最好的做法？",
  ["按鈕要夠大，方便用手指點按", "選單在滑鼠懸停時才打開", "固定 1000 像素闊，版面不會走樣", "用較細的字，令螢幕容納更多文字"],
  "手機螢幕小、用手指操作，所以按鈕要大、版面要按螢幕調整；手機沒有滑鼠懸停，固定闊度要左右捲動，細字難以閱讀。",
  "When designing a web page for phone users, which is the best practice?",
  ["Make buttons big enough to tap with a finger", "Open menus when the mouse hovers over them", "Fix the page at 1000 px wide so it never shifts", "Use smaller text so more fits on the screen"],
  "Phones have small screens and are used with fingers, so buttons must be large and the layout must adapt; phones have no hover, a fixed width forces sideways scrolling, and tiny text is hard to read.", 0)

# ---------------------------------------------------------------- 5 short-question items
M("x-c5-cross-platform", 'C', 1, ['HTML', '跨平台'], "網頁具備「跨平台相容性」是指：",
  ["在不同的操作系統、瀏覽器和裝置上都能一致地運作", "版面會按螢幕大小自動調整", "儲存在多部伺服器上，所以永不中斷", "可以在任何電腦上用文字編輯器修改"],
  "跨平台相容令所有用戶，不論用甚麼裝置或瀏覽器，都得到相近的體驗。按螢幕調整版面是響應式設計，多部伺服器是為了可用性。",
  "A web page being 'cross-platform compatible' means it:",
  ["works the same on different OSes, browsers and devices", "adapts its layout automatically to the screen size", "is stored on several servers so it is never offline", "can be opened and edited with a text editor on any computer"],
  "Cross-platform compatibility gives every user a similar experience whatever device or browser they use. Adapting to screen size is responsive design; several servers is about availability.", 0)
YN("x-c5-standard-tags", 'C', 1, ['HTML', '跨平台'], "HTML 網頁能在多種平台上顯示，主要是因為各平台的瀏覽器都依照同一套標準化的 HTML 標籤來解讀網頁嗎？",
   "HTML 標籤由公開標準定義，各大瀏覽器都按標準解讀，所以同一檔案可在不同平台上顯示。",
   "Can HTML pages be shown on many platforms mainly because browsers on every platform read pages using the same standardised set of HTML tags?",
   "HTML tags are defined by an open standard that all major browsers follow, so one file displays on different platforms.", True)
M("x-c5-html-vs-txt", 'C', 2, ['HTML'], "純文字（.txt）檔案在任何電腦上也能開啟。為甚麼網頁仍要用 HTML 編寫？",
  ["HTML 支援圖像、連結和格式，TXT 不行", "TXT 檔案不能用 HTTP 傳送", "同樣內容的 HTML 檔案一定比 TXT 檔案小", "只有 HTML 檔案可以在手機上開啟"],
  "HTML 支援多媒體和豐富的格式設定；TXT 只有字元，沒有格式或連結。TXT 同樣可經 HTTP 傳送和在手機開啟，而 HTML 因有標籤通常較大。",
  "A plain-text (.txt) file also opens on any computer. Why are web pages still written in HTML?",
  ["HTML supports images, links and formatting; TXT cannot", "TXT files cannot be transferred using HTTP", "An HTML file is always smaller than the same text as TXT", "Only HTML files can be opened on mobile phones"],
  "HTML supports multimedia and rich formatting; a TXT file is just characters. TXT can also travel over HTTP and open on phones, and HTML is usually larger because of its tags.", 0)
M("x-c5-relative-move", 'C', 2, ['超連結', '網站管理'], "學校把整個網站由 `oldschool.edu.hk` 搬到 `newschool.edu.hk`。網頁中寫成 `<img src=\"images/logo.png\">` 的圖像不用修改仍可正常顯示，原因是：",
  ["這是相對路徑，由網頁本身的位置找出圖像", "瀏覽器已暫存了舊網域的圖像", "DNS 伺服器把舊圖像網址轉到新網域", "這是絕對路徑，永遠指向同一個檔案"],
  "相對路徑沒有寫網域名稱，以網頁所在位置為起點，所以網域改變也不用修改。絕對路徑包含網域，搬家後反而要逐一更新。",
  "A school moves its whole site from `oldschool.edu.hk` to `newschool.edu.hk`. Images written as `<img src=\"images/logo.png\">` still work without any edits because:",
  ["the path is relative, found from the page's own location", "the browser had cached the image from the old domain", "the DNS server redirects old image URLs to the new domain", "the path is absolute, so it always points to the same file"],
  "A relative path has no domain in it and starts from the page's location, so a new domain needs no edits. An absolute path includes the domain and would need updating after the move.", 0)
YN("x-c5-absolute-external", 'C', 1, ['超連結', '網站管理'], "要在你的網頁顯示一張存放在**另一個機構伺服器**上的圖像，`src` 必須使用以 `https://` 開頭、包含對方網域的絕對網址嗎？",
   "圖像不在自己的網站內，相對路徑只會在自己的網站裏找，所以要用完整的絕對網址。",
   "To show a picture that is stored on **another organisation's server**, must `src` use an absolute URL that starts with `https://` and includes that site's domain?",
   "The image is not in your own site and a relative path only looks inside your site, so a full absolute URL is needed.", True)
F("x-c5-img-width", 'C', 1, ['HTML', '圖像'], "`<img>` 標籤中，哪一個屬性設定圖像顯示的闊度（以像素計）？只寫屬性名稱。",
  "`width` 設定闊度，`height` 設定高度，`alt` 提供替代文字。",
  "In an `<img>` tag, which attribute sets how wide the picture is shown, in pixels? Give only the attribute name.",
  "`width` sets the width, `height` the height and `alt` the alternative text.", ['width'])
M("x-c5-js-role", 'C', 1, ['HTML', 'CSS', 'JavaScript'], "一個測驗網頁有題目和按鈕，按鈕有顏色和字型，按下答案後會彈出「答對了！」。負責彈出訊息這個**互動**功能的是：",
  ["JavaScript", "HTML", "CSS"],
  "HTML 負責結構（題目、按鈕），CSS 負責樣式（顏色、字型），JavaScript 負責互動和動態效果。",
  "A quiz page has questions and buttons; the buttons have colours and fonts, and clicking an answer pops up 'Correct!'. Which handles the **interactive** pop-up?",
  ["JavaScript", "HTML", "CSS"],
  "HTML gives the structure (questions, buttons), CSS the styling (colours, fonts) and JavaScript the interactivity and dynamic effects.", 0)
M("x-c5-css-role", 'C', 2, ['CSS', '網頁設計'], "要把網站所有 `<h2>` 標題改成深綠色、字體加大，最恰當的做法是：",
  ["修改 CSS 樣式規則", "把每個 `<h2>` 改成 `<h1>`", "在 `<head>` 加入新的 `<meta>` 標籤", "為每個標題加上 JavaScript 事件"],
  "外觀樣式（顏色、字型、大小）由 CSS 控制，改一條規則便套用到所有標題。把 `<h2>` 改成 `<h1>` 會改變結構意義，也不能變色。",
  "To make every `<h2>` heading on a site dark green and larger, the most suitable way is to:",
  ["edit the CSS style rules", "change every `<h2>` into `<h1>`", "add a new `<meta>` tag in `<head>`", "attach a JavaScript event to each heading"],
  "Appearance (colour, font, size) is controlled by CSS, and one rule applies to every heading. Changing `<h2>` to `<h1>` alters the structure's meaning and still does not change the colour.", 0)
M("x-c5-responsive-why", 'C', 1, ['網頁設計', '響應式'], "為甚麼響應式網頁設計對現今的網站很重要？",
  ["用戶以螢幕大小差別很大的裝置瀏覽同一網站", "搜尋器拒絕收錄非響應式的網站", "它令伺服器傳送給每位訪客的檔案都較小", "它令讀屏軟件可以讀出網頁內容"],
  "手機、平板、電腦螢幕大小不同，響應式設計令版面、圖像和功能自動適應。讀屏軟件靠 alt 文字等無障礙設計，與響應式無直接關係。",
  "Why is responsive web design important for today's websites?",
  ["Users view the same site on screens of very different sizes", "Search engines refuse to list sites that are not responsive", "It makes the server send smaller files to every visitor", "It lets screen readers read out the page content"],
  "Phones, tablets and computers have very different screens, and responsive design lets layout, images and features adapt. Screen readers depend on accessibility features such as alt text, not on responsiveness.", 0)
M("x-c5-layout-p", 'C', 1, ['網頁設計', '版面'], "下圖是一個網頁的版面。以下哪一項最可能放在 P 區？",
  ["學校標誌和搜尋列", "版權聲明和私隱政策連結", "今天新聞的全文", "網頁的字元集設定"],
  "P 在最頂部，是頁首（header），通常放網站標誌、搜尋列或主選單。版權聲明屬頁尾；新聞全文屬主要內容；字元集寫在 `<head>`，不會顯示。",
  "The figure shows the layout of a web page. Which item would most likely go in area P?",
  ["The school logo and a search bar", "The copyright notice and privacy link", "The full text of today's news story", "The page's character-set setting"],
  "P runs across the top, so it is the header: logo, search bar or main menu. The copyright notice belongs in the footer, the news story in the main content, and the character set is set in `<head>` and not displayed.", 0, fig=FIG_LAYOUT)
M("x-c5-layout-s", 'C', 1, ['網頁設計', '版面'], "在下圖的版面中，版權聲明和聯絡資料通常放在哪一區？",
  ["S", "P", "Q", "R"],
  "S 在最底部，是頁尾（footer），通常放版權聲明、聯絡資料和私隱政策連結。",
  "In the layout below, which area usually holds the copyright notice and contact details?",
  ["S", "P", "Q", "R"],
  "S runs along the bottom, so it is the footer: copyright notice, contact details and privacy-policy links.", 0, fig=FIG_LAYOUT)
M("x-c5-layout-r", 'C', 1, ['網頁設計', '導航'], "下圖中，R 區在每一頁都出現，列出往網站各主要部分的連結。R 區是：",
  ["導航列（選單）", "頁尾", "網站地圖", "麵包屑導航"],
  "每頁都出現、列出網站各部分連結的區域是導航列 / 導航框。網站地圖是獨立一頁列出全部網頁；麵包屑是一行顯示目前位置的連結。",
  "In the figure, area R appears on every page and lists links to the site's main sections. Area R is the:",
  ["navigation bar (menu)", "footer", "site map", "breadcrumb trail"],
  "An area on every page that lists links to the site's sections is the navigation bar or frame. A site map is a separate page listing all pages; breadcrumbs are one row showing the current location.", 0, fig=FIG_LAYOUT)
M("x-c5-publish-order", 'C', 2, ['網站發佈'], "把網站發佈到萬維網，以下步驟的合理次序是：\n\n① 把檔案上載到網頁伺服器\n② 在網上測試網站\n③ 製作網頁\n④ 選擇網頁寄存服務並註冊域名",
  ["③ → ④ → ① → ②", "④ → ① → ③ → ②", "③ → ① → ② → ④", "③ → ④ → ② → ①"],
  "先做好網頁，再取得寄存空間和域名，才能上載檔案；上載後才能在網上測試。",
  "What is a sensible order for publishing a website on the World Wide Web?\n\n① Upload the files to the web server\n② Test the site online\n③ Create the web pages\n④ Choose a web hosting service and register a domain name",
  ["③ → ④ → ① → ②", "④ → ① → ③ → ②", "③ → ① → ② → ④", "③ → ④ → ② → ①"],
  "Make the pages, get hosting space and a domain name, then upload the files; only then can the site be tested online.", 0)
YN("x-c5-upload-panel", 'C', 1, ['網站發佈'], "除了用 FTP 客戶端軟件外，網站檔案通常也可以經寄存服務供應商網頁上的控制台（檔案管理員）上載嗎？",
   "常見的上載方法有兩種：FTP / SFTP 客戶端軟件，或寄存供應商在瀏覽器中提供的控制台。",
   "Besides an FTP client program, can a site's files usually also be uploaded through the hosting provider's web control panel (file manager)?",
   "Two common upload methods are an FTP/SFTP client and the control panel the host provides in the browser.", True)
M("x-c5-test-links", 'C', 1, ['網站發佈'], "網站上載到伺服器後，以下哪一項是合適的測試？",
  ["在網上逐一點擊連結和圖像，找出失效的", "在自己電腦的硬碟直接開啟 HTML 檔案檢查", "重新註冊域名，以啟動網站", "刪除電腦上的副本，確保訪客看到最新版"],
  "上載後檔案名稱或路徑可能出錯（例如大小寫不同），要在網上檢查連結和圖像；在本機開啟檢查不到伺服器上的問題。",
  "After a site has been uploaded to the server, which is a suitable test?",
  ["Click every link and image online to find broken ones", "Open the HTML files from your own hard disk to check", "Register the domain name again to activate the site", "Delete your local copy so visitors see the latest one"],
  "Names or paths can break during upload (e.g. different letter case), so check links and images online; opening files locally cannot reveal problems on the server.", 0)

# ---------------------------------------------------------------- 5 long-question items
M("x-c5-doctype", 'C', 1, ['HTML'], "放在 HTML 檔案第一行的 `<!DOCTYPE html>` 有甚麼作用？",
  ["告訴瀏覽器這是 HTML5 文件", "聲明網頁的字元集，例如 UTF-8", "標示 `<head>` 部分的開始", "記錄檔案作者的註解"],
  "文件類型聲明讓瀏覽器按 HTML5 標準正確顯示網頁。字元集由 `<meta charset>` 設定，註解用 `<!-- -->`。",
  "What does `<!DOCTYPE html>` on the first line of an HTML file do?",
  ["Tells the browser it is an HTML5 document", "Declares the page's character set, e.g. UTF-8", "Marks the start of the `<head>` section", "Is a comment recording who wrote the file"],
  "The document type declaration lets the browser render the page by the HTML5 standard. The character set comes from `<meta charset>`, and comments use `<!-- -->`.", 0)
M("x-c5-lang-attr", 'C', 2, ['HTML', '無障礙網頁'], "為甚麼要在 `<html>` 標籤加上 `lang=\"zh-HK\"`？",
  ["讓讀屏軟件和搜尋器知道網頁的語言", "令瀏覽器自動把網頁翻譯成中文", "設定字元編碼，令中文字正確顯示", "令網頁介面改用中文字型"],
  "`lang` 標明文件的語言，讀屏軟件據此選擇正確發音，搜尋器亦以此提供合適的搜尋結果。字元編碼由 `<meta charset>` 設定。",
  "Why add `lang=\"zh-HK\"` to the `<html>` tag?",
  ["So screen readers and search engines know its language", "So the browser translates the page into Chinese", "To set the character encoding so Chinese characters display", "To switch the page to Chinese fonts"],
  "`lang` states the document's language, so screen readers pick the right pronunciation and search engines serve suitable results. Character encoding is set with `<meta charset>`.", 0)
YN("x-c5-comment", 'C', 1, ['HTML'], "寫在 `<!--` 和 `-->` 之間的文字，例如 `<!-- 最後更新：三月 -->`，會在網頁上顯示出來嗎？",
   "`<!-- … -->` 是註解，只供編寫者閱讀，瀏覽器不會顯示。",
   "Is text written between `<!--` and `-->`, such as `<!-- last updated: March -->`, shown on the page?",
   "`<!-- … -->` marks a comment for whoever edits the code; the browser does not display it.", False)
F("x-c5-title-tag", 'C', 1, ['HTML'], "放在 `<head>` 內、用來設定瀏覽器分頁上顯示文字的是哪一個標籤？只寫標籤名稱。",
  "`<title>` 設定網頁標題，顯示在瀏覽器分頁和書籤上。",
  "Which tag, placed inside `<head>`, sets the text shown on the browser tab? Give only the tag name.",
  "`<title>` sets the page title shown on the browser tab and in bookmarks.", ['title', '<title>'])
M("x-c5-head-belongs", 'C', 1, ['HTML'], "以下哪一行應放在 `<head>` 和 `</head>` 之間，而不是放在 `<body>` 內？",
  ["`<meta charset=\"UTF-8\">`", "`<h1>歡迎光臨</h1>`", "`<img src=\"hall.jpg\">`", "`<table border=\"1\">`"],
  "`<head>` 放關於網頁的資料，例如 `<title>` 和 `<meta>`；要顯示的內容（標題、圖像、表格）放在 `<body>`。",
  "Which line belongs between `<head>` and `</head>` rather than inside `<body>`?",
  ["`<meta charset=\"UTF-8\">`", "`<h1>Welcome</h1>`", "`<img src=\"hall.jpg\">`", "`<table border=\"1\">`"],
  "`<head>` holds information about the page, such as `<title>` and `<meta>`; content to display (headings, images, tables) goes in `<body>`.", 0)
F("x-c5-body-after-head", 'C', 1, ['HTML'], "填寫空格（只寫標籤名稱）：" + code('<html>\n<head>\n  <title>圖書館</title>\n</head>\n<____>\n  <h1>新書推介</h1>\n</____>\n</html>'),
  "`</head>` 之後是 `<body>`，網頁要顯示的內容全部放在 `<body>` 內。",
  "Fill in the blank (tag name only):" + code('<html>\n<head>\n  <title>Library</title>\n</head>\n<____>\n  <h1>New books</h1>\n</____>\n</html>'),
  "After `</head>` comes `<body>`, which holds everything the page displays.", ['body', '<body>'])
M("x-c5-last-line", 'C', 1, ['HTML'], "一個結構完整的 HTML 檔案，最後一行通常是：",
  ["`</html>`", "`</body>`", "`</head>`", "`<!DOCTYPE html>`"],
  "`<html>` 包住整份文件（包括 head 和 body），所以 `</html>` 是最後一個結束標籤；`</body>` 在它之前。",
  "In a complete HTML file, the last line is normally:",
  ["`</html>`", "`</body>`", "`</head>`", "`<!DOCTYPE html>`"],
  "`<html>` wraps the whole document (head and body), so `</html>` is the last closing tag; `</body>` comes just before it.", 0)
YN("x-c5-distort", 'C', 2, ['HTML', '圖像'], "一張相片原本是 1200 × 900 像素。網頁把它顯示為 `width=\"300\" height=\"300\"`。顯示出來的相片會變形嗎？",
   "原圖長寬比是 4:3，顯示時變成 1:1，比例改變了，所以會被壓扁變形。",
   "A photo is 1200 × 900 pixels. A page shows it with `width=\"300\" height=\"300\"`. Will the displayed photo look distorted?",
   "The original aspect ratio is 4:3 but it is shown at 1:1; the ratio changes, so the photo is squashed.", True)
F("x-c5-keep-ratio", 'C', 2, ['HTML', '圖像'], "一張相片原本是 1200 × 900 像素。網頁以 `width=\"320\"` 顯示它。要相片不變形，`height` 應設為多少？",
  "保持 4:3 的長寬比：320 × 900 ÷ 1200 = 240。",
  "A photo is 1200 × 900 pixels. A page shows it with `width=\"320\"`. What should `height` be so the photo is not distorted?",
  "Keep the 4:3 ratio: 320 × 900 ÷ 1200 = 240.", ['240', '240px'])
YN("x-c5-resize-download", 'C', 2, ['HTML', '圖像'], "一張 3 MB 的相片在網頁中以 `width=\"100\" height=\"75\"` 縮小顯示。瀏覽器會因此下載一個較小的檔案，令下載時間減少嗎？",
   "瀏覽器仍會下載原本 3 MB 的檔案，下載後才在顯示時縮小；要減少下載時間，須先把圖像檔案本身縮小。",
   "A 3 MB photo is shown on a page with `width=\"100\" height=\"75\"`. Does the browser therefore download a smaller file, so the download time drops?",
   "The browser still downloads the full 3 MB file and only shrinks it on screen; to cut download time the image file itself must be made smaller.", False)
M("x-c5-accessibility", 'C', 1, ['無障礙網頁'], "「無障礙網頁」是指：",
  ["讓所有人（包括殘疾人士）都能使用網頁內容", "網站每日 24 小時都可以連線使用", "網頁在慢速網絡下也能很快載入", "任何國家的用戶都能連上網站"],
  "無障礙網頁讓視障、聽障、行動不便等人士都能取得和使用內容；24 小時可用是「可用性」，與無障礙不同。",
  "'Web accessibility' means:",
  ["making content usable by everyone, including the disabled", "keeping the site online and reachable 24 hours a day, 7 days a week", "making pages load quickly even on slow networks", "letting users in every country reach the site"],
  "Accessible pages let people with visual, hearing, motor or other disabilities use the content; being online 24/7 is availability, which is a different idea.", 0)
YN("x-c5-alt-reader", 'C', 1, ['無障礙網頁', '圖像'], "失明用戶的讀屏軟件讀到 `<img src=\"chart.png\">`，這張圖沒有 `alt` 屬性。讀屏軟件能告訴用戶圖表的內容嗎？",
   "讀屏軟件不能「看」圖，要靠 `alt` 替代文字描述圖像；沒有 alt，用戶便不知道圖表說甚麼。",
   "A blind user's screen reader reaches `<img src=\"chart.png\">`, which has no `alt` attribute. Can the screen reader tell the user what the chart shows?",
   "A screen reader cannot 'see' an image; it relies on the `alt` text, so without it the user cannot learn what the chart says.", False)
M("x-c5-alt-seo", 'C', 2, ['圖像', '搜尋器'], "除了幫助讀屏軟件外，`alt` 文字還有甚麼用途？",
  ["讓搜尋器了解圖像內容，有助搜尋器最佳化", "在每張圖像下方顯示為圖片說明", "令圖像檔案下載得較快", "防止其他網站複製該圖像"],
  "搜尋器以 alt 文字了解圖像內容（SEO）；圖像載入失敗時亦會顯示 alt。它不是圖片說明（要用 `<figcaption>`），也不影響檔案大小或防止複製。",
  "Besides helping screen readers, what else does `alt` text do?",
  ["Helps search engines understand the image (SEO)", "Appears as a visible caption underneath every image", "Makes the image file download faster", "Stops other sites copying the image"],
  "Search engines use alt text to understand images (SEO), and it is shown if the image fails to load. It is not a caption (that is `<figcaption>`), and it does not change file size or prevent copying.", 0)
M("x-c5-ai-alt", 'C', 1, ['無障礙網頁', '人工智能'], "人工智能（AI）可以怎樣改善無障礙網頁？",
  ["辨識圖像內容，自動產生替代文字", "把所有文字轉成圖像，令各裝置顯示一致", "封鎖網頁圖像，減少讀屏軟件要讀的內容", "偵測殘疾用戶，把他們轉到另一個網站"],
  "AI 可分析圖像並自動寫出 alt 文字，亦可為影片自動加字幕。把文字變成圖像反而令讀屏軟件無法讀出。",
  "How can artificial intelligence (AI) help make web pages more accessible?",
  ["Recognising image content and generating alt text", "Turning all text into images so it looks the same everywhere", "Blocking images so screen readers have less to read", "Detecting disabled users and sending them to another site"],
  "AI can analyse images and write alt text automatically, and can auto-caption videos. Turning text into images would stop screen readers reading it.", 0)
M("x-c5-less-accessible", 'C', 2, ['無障礙網頁'], "以下哪一項會令網頁**更難**讓殘疾人士使用？",
  ["白色背景配淺黃色文字", "提供放大字體的按鈕", "提供中文和英文版本", "為影片加上字幕"],
  "文字與背景對比不足，視力欠佳的人很難閱讀；其餘三項都是改善無障礙網頁的措施。",
  "Which of these makes a page **harder** for people with disabilities to use?",
  ["Pale yellow text on a white background", "A button that enlarges the font", "A choice of Chinese and English versions", "Captions on videos"],
  "Low contrast between text and background is hard to read for people with poor vision; the other three are ways to improve accessibility.", 0)
M("x-c5-hierarchical-nav", 'C', 2, ['導航'], "圖書館網站的選單讓用戶先選「書籍」，再選「科學」，然後選「天文」，由大類別逐層深入到較具體的頁面，結構像一棵樹。這種導航方式稱為：",
  ["階層式導航", "網站地圖", "麵包屑導航", "搜尋功能"],
  "階層式導航以樹狀結構組織內容，用戶由一般類別逐層深入。網站地圖是列出全部頁面的一頁；麵包屑只顯示目前所在位置。",
  "A library site's menu lets users pick 'Books', then 'Science', then 'Astronomy', going from broad categories down to specific pages in a tree. This kind of navigation is called:",
  ["hierarchical navigation", "a site map", "breadcrumbs", "a search function"],
  "Hierarchical navigation arranges content as a tree so users drill down from general to specific. A site map is one page listing all pages; breadcrumbs only show where you are now.", 0)
YN("x-c5-sitemap", 'C', 1, ['導航'], "網站地圖（site map）頁面會列出網站的各個網頁，並顯示它們的組織方式，幫助訪客了解整個網站的結構嗎？",
   "網站地圖概述網站的層次和結構，訪客可一眼看到所有主要頁面並直接前往。",
   "Does a site map page list a site's pages and show how they are organised, helping visitors understand the whole site's structure?",
   "A site map outlines the site's hierarchy, so visitors can see all the main pages at a glance and jump straight to one.", True)
M("x-c5-breadcrumbs", 'C', 1, ['導航'], "下圖虛線框內那一行連結稱為：",
  ["麵包屑導航", "網站地圖", "導航選單", "瀏覽紀錄"],
  "麵包屑導航顯示目前頁面在網站層次中的位置，用戶可按其中一層返回較上層的頁面。網站地圖列出全部頁面，而瀏覽紀錄是按時間記下你看過的頁面。",
  "The row of links inside the dashed box below is called:",
  ["breadcrumbs", "a site map", "a navigation menu", "the browsing history"],
  "Breadcrumbs show where the current page sits in the site's hierarchy, and users can click a level to go back up. A site map lists all pages; browsing history lists the pages you visited in time order.", 0,
  zf=fig_crumbs(True), ef=fig_crumbs(False))
M("x-c5-search-box", 'C', 2, ['導航'], "一個網站有 500 多個網頁。訪客知道一個關鍵字，想盡快找到相關頁面。以下哪一項最有幫助？",
  ["搜尋框", "列出全部 500 個連結的長選單", "每頁頂部的麵包屑導航", "更大的主頁橫額"],
  "搜尋功能讓用戶輸入關鍵字直接找到頁面；麵包屑只顯示目前位置，500 個連結的選單反而難找。行動呼籲按鈕、AI 聊天助手亦可改善導航。",
  "A website has over 500 pages. A visitor knows a keyword and wants the related page fast. Which feature helps most?",
  ["A search box", "A long menu listing all 500 links", "Breadcrumbs at the top of each page", "A bigger banner on the home page"],
  "A search function lets users type a keyword and jump to the page; breadcrumbs only show the current location, and a 500-link menu is hard to scan. Call-to-action buttons and AI chat helpers can also ease navigation.", 0)


# ================================================================ Chapter 6: Threats and security on the Internet (I)

# ---- figure: a firewall rule table (first matching rule wins)
def fig_fw(zh):
    hd = ['規則', '來源 IP', '目的地埠', '動作'] if zh else ['Rule', 'Source IP', 'Dest. port', 'Action']
    anyw, allow, deny = ('任何', '允許', '拒絕') if zh else ('any', 'Allow', 'Deny')
    rows = [('1', '203.0.113.9', anyw, deny), ('2', anyw, '443', allow), ('3', anyw, '80', allow), ('4', anyw, anyw, deny)]
    xs, ws = [20, 90, 260, 370], [70, 170, 110, 90]
    b = R(20, 14, 440, 36, fill=BOX2, rx=0)
    for x, w, h in zip(xs, ws, hd):
        b += T(x + w / 2, 37, h, bold=True, fill=GOLD)
    for i, r in enumerate(rows):
        y = 50 + i * 36
        b += R(20, y, 440, 36, fill=BOX, rx=0)
        for j, (x, w, v) in enumerate(zip(xs, ws, r)):
            col = (GREEN if v == allow else RED) if j == 3 else 'currentColor'
            b += T(x + w / 2, y + 23, v, fill=col, mono=(j in (1, 2) and v != anyw), bold=(j == 3))
    for x in xs[1:]:
        b += L(x, 14, x, 194)
    return svg(480, 206, b)


# ---------------------------------------------------------------- 6 MCQ items
M("x-c6-goal-integrity", 'C', 1, ['網絡保安'], "傳送途中，有人偷偷更改了成績表檔案內的分數，而收件人無法察覺。哪一個保安目標失效了？",
  ["數據完整性", "機密性", "可用性", "可鑑別性"],
  "完整性（integrity）確保數據未經授權不會被更改。機密性關乎有沒有人「看到」數據；可鑑別性關乎能否確認發送者身份。",
  "During transmission, someone secretly changes the marks inside a report-card file and the receiver cannot tell. Which security goal has failed?",
  ["Integrity", "Confidentiality", "Availability", "Authenticity"],
  "Integrity means data is not changed without authorisation. Confidentiality is about who can **see** the data; authenticity is about confirming who sent it.", 0)
M("x-c6-nonrepudiation", 'C', 2, ['網絡保安', '數碼簽署'], "家明在網上下單，之後聲稱自己從沒有發出訂單。商店出示有他數碼簽署的訂單，令他無法否認。這是哪一項保安特性？",
  ["不可否認性", "機密性", "完整性", "授權"],
  "不可否認性（non-repudiation）防止發送者事後否認曾發出訊息或進行交易，通常靠數碼簽署達成。",
  "Ken orders online, then claims he never sent the order. The shop shows the order carrying his digital signature, so he cannot deny it. Which security property is this?",
  ["Non-repudiation", "Confidentiality", "Integrity", "Authorisation"],
  "Non-repudiation stops a sender from later denying a message or transaction; it is usually achieved with digital signatures.", 0)
MF("x-c6-threats-which", 'C', 1, ['網絡保安'], "以下哪些是保安威脅？\n\n(1) 中間人攻擊\n(2) 雙重認證\n(3) 鍵盤記錄程式",
   ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
   "中間人攻擊和鍵盤記錄程式都會竊取資料；雙重認證是保安**措施**，不是威脅。",
   "Which of these are security threats?\n\n(1) Man-in-the-middle attack\n(2) Two-factor authentication\n(3) Keylogger",
   ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
   "A man-in-the-middle attack and a keylogger both steal data; two-factor authentication is a security **measure**, not a threat.", 1)
M("x-c6-not-malware", 'C', 1, ['惡意軟件'], "以下哪一項**不是**惡意軟件？",
  ["韌體", "間諜軟件", "廣告軟件", "蠕蟲"],
  "韌體（firmware）是儲存在硬件中、控制硬件運作的正常軟件；名稱有「ware」不代表是惡意軟件。",
  "Which of these is **not** malware?",
  ["Firmware", "Spyware", "Adware", "Worm"],
  "Firmware is normal software stored in hardware to control it; ending in '-ware' does not make something malware.", 0)
YN("x-c6-dos-single", 'C', 2, ['拒絕服務攻擊'], "只有**一部**電腦向遊戲伺服器發出大量虛假登入請求，令真正的玩家無法連線。即使只涉及一部電腦，這仍算是拒絕服務（DoS）攻擊嗎？",
   "DoS 攻擊以大量請求令服務無法使用，可以只來自一個來源；來自大量受控電腦的才稱為分散式（DDoS）。",
   "Only **one** computer floods a game server with fake login requests, so real players cannot connect. Is this still a denial-of-service (DoS) attack even though one computer is involved?",
   "A DoS attack overwhelms a service so it becomes unavailable and can come from one source; when many controlled computers take part it is called distributed (DDoS).", True)
M("x-c6-spyware", 'C', 1, ['惡意軟件'], "一個免費桌布程式在背後把用戶的通訊錄和瀏覽紀錄上傳到不明伺服器。這個程式屬於：",
  ["間諜軟件", "廣告軟件", "勒索軟件", "蠕蟲"],
  "間諜軟件在未經同意下收集用戶資料；廣告軟件主要推送廣告，勒索軟件加密檔案索取贖金。",
  "A free wallpaper app quietly uploads the user's contacts and browsing history to an unknown server. This app is:",
  ["Spyware", "Adware", "Ransomware", "A worm"],
  "Spyware collects user data without consent; adware mainly pushes adverts, and ransomware encrypts files for a ransom.", 0)
MF("x-c6-ransom-risks", 'C', 1, ['惡意軟件', '勒索軟件'], "以下哪些是勒索軟件攻擊的主要風險？\n\n(1) 檔案無法開啟使用\n(2) 金錢損失，例如付贖金或停工\n(3) 瀏覽器不斷彈出廣告",
   ["只有 (1)", "只有 (1) 和 (2)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
   "勒索軟件加密檔案令數據無法存取，並勒索金錢；不斷彈出廣告是廣告軟件的特徵。",
   "Which are the main risks of a ransomware attack?\n\n(1) Files can no longer be opened\n(2) Financial loss, e.g. paying the ransom or downtime\n(3) The browser keeps popping up adverts",
   ["(1) only", "(1) and (2) only", "(2) and (3) only", "(1), (2) and (3)"],
   "Ransomware encrypts files so data cannot be accessed and demands money; constant pop-up adverts are a sign of adware.", 1)
YN("x-c6-worm-hole", 'C', 2, ['惡意軟件'], "同一網絡上有一部沒有安裝修補程式的電腦。蠕蟲可以利用它軟件中的保安漏洞感染它，而不需要任何人開啟檔案嗎？",
   "蠕蟲會自我複製，並經常利用未修補的保安漏洞在網絡上自動傳播，不用依附檔案或等待用戶操作。",
   "A computer on the same network has not been patched. Can a worm infect it through a security hole in its software, without anyone opening a file?",
   "Worms copy themselves and often spread automatically across networks through unpatched security holes, with no host file or user action needed.", True)
M("x-c6-dos-result", 'C', 2, ['拒絕服務攻擊'], "一個演唱會門票網站受到拒絕服務（DoS）攻擊，攻擊成功。主要後果是：",
  ["真正的買家無法連上網站", "買家的信用卡號碼被盜", "網站數據庫被加密以勒索贖金", "傳送到網站的訊息被偷看"],
  "DoS 令服務無法使用；盜取資料、加密勒索、偷看訊息分別屬於其他攻擊（入侵、勒索軟件、中間人攻擊）。",
  "A DoS attack on a concert-ticket website succeeds. What is the main result?",
  ["Genuine buyers cannot reach the site", "Buyers' card numbers are stolen", "The site's database is encrypted for a ransom", "Messages sent to the site are secretly read"],
  "DoS makes the service unavailable; stealing data, encrypting for ransom and reading messages belong to other attacks (intrusion, ransomware, man-in-the-middle).", 0)
M("x-c6-mitm", 'C', 1, ['網絡保安'], "在咖啡店的 Wi-Fi 上，攻擊者暗中轉發一部手提電腦與銀行網站之間的通訊，並在途中讀取數據。這是：",
  ["中間人攻擊", "拒絕服務攻擊", "網絡釣魚", "蠕蟲"],
  "中間人攻擊是攔截攻擊：攻擊者夾在通訊雙方之間偷看或更改數據，雙方卻以為在直接通訊。",
  "On café Wi-Fi, an attacker secretly relays the traffic between a laptop and a bank's website, reading the data as it passes. This is:",
  ["A man-in-the-middle attack", "A denial-of-service attack", "Phishing", "A worm"],
  "A man-in-the-middle attack is an interception attack: the attacker sits between the two sides, reading or changing data while they think they talk directly.", 0)
M("x-c6-authentication", 'C', 1, ['身份鑑定'], "進入學校的網上學習平台前，每位學生都要以學生編號和密碼證明自己的身份，令只有已登記的用戶才能進入。這項措施是：",
  ["身份鑑定", "加密", "授權", "隔離"],
  "身份鑑定（authentication）核實「你是誰」；授權（authorisation）是在身份確認**之後**決定你可以使用哪些資源。",
  "Before entering the school's e-learning platform, each student must prove who they are with a student ID and password, so only registered users get in. This measure is:",
  ["Authentication", "Encryption", "Authorisation", "Quarantine"],
  "Authentication checks **who you are**; authorisation decides, **after** that, which resources you may use.", 0)
YN("x-c6-fw-not-scan", 'C', 1, ['防火牆'], "防火牆會掃描硬碟上的檔案，找出電腦病毒嗎？",
   "防火牆按規則檢查和阻擋進出網絡的數據包；掃描檔案找病毒是防毒軟件的工作。",
   "Does a firewall scan the files on your hard disk to find computer viruses?",
   "A firewall checks and blocks packets entering or leaving the network by its rules; scanning files for viruses is anti-virus software's job.", False)
YN("x-c6-av-backup", 'C', 1, ['防毒軟件'], "為檔案製作備份，以便感染病毒後還原，是防毒軟件的主要工作之一嗎？",
   "防毒軟件主要偵測和移除惡意軟件；備份要另外用備份軟件或雲端儲存來做。",
   "Is making backup copies of files, so they can be restored after an infection, one of anti-virus software's main jobs?",
   "Anti-virus software mainly detects and removes malware; backups need separate backup software or cloud storage.", False)
M("x-c6-fw-how", 'C', 2, ['防火牆'], "防火牆怎樣決定是否讓數據通過？",
  ["按規則檢查每個數據包的地址和埠號", "檢查每個下載檔案的數碼簽署", "把每個數據包加密，令攻擊者無法閱讀", "掃描每個檔案的內容，比對病毒特徵碼"],
  "防火牆檢查進出的數據包（例如來源 / 目的地 IP 地址、埠號），再按規則允許或拒絕。加密是 VPN / TLS 的工作，比對特徵碼是防毒軟件的工作。",
  "How does a firewall decide whether to let traffic through?",
  ["It checks packet addresses and ports against its rules", "It checks the digital signature of every downloaded file", "It encrypts every packet so attackers cannot read it", "It scans each file's contents for virus signatures"],
  "A firewall inspects incoming and outgoing packets (e.g. source/destination IP addresses and ports) and allows or denies them by its rules. Encryption is for VPN/TLS; signature matching is anti-virus work.", 0)
M("x-c6-wifi-protocol", 'C', 1, ['無線網絡保安'], "以下哪一項是**無線網絡**使用的保安協定？",
  ["WPA3", "SFTP", "HTTPS", "SSH"],
  "WEP、WPA、WPA2、WPA3 都是 Wi-Fi 保安協定。SFTP、HTTPS、SSH 雖然也有加密，但用於檔案傳送、網頁和遠端登入，不是 Wi-Fi 協定。",
  "Which of these is a security protocol used in **wireless networks**?",
  ["WPA3", "SFTP", "HTTPS", "SSH"],
  "WEP, WPA, WPA2 and WPA3 are Wi-Fi security protocols. SFTP, HTTPS and SSH also encrypt, but they are for file transfer, web pages and remote login, not Wi-Fi.", 0)

# ---------------------------------------------------------------- 6 short-question items
MF("x-c6-virus-effect", 'C', 1, ['惡意軟件', '電腦病毒'], "以下哪些是電腦病毒可能帶來的風險？\n\n(1) 檔案被修改或刪除\n(2) 病毒佔用處理器時間，令電腦變慢\n(3) 鍵盤和顯示器的硬件被物理損壞",
   ["只有 (1)", "只有 (1) 和 (2)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
   "病毒會損壞數據並拖慢系統效能；它是軟件，一般不會令鍵盤、顯示器等硬件物理損壞。",
   "Which of these are risks that a computer virus may bring?\n\n(1) Files are modified or deleted\n(2) The virus uses CPU time, so the computer slows down\n(3) The keyboard and monitor are physically damaged",
   ["(1) only", "(1) and (2) only", "(2) and (3) only", "(1), (2) and (3)"],
   "A virus corrupts data and drags down performance; it is software and does not normally damage hardware such as keyboards and monitors.", 1)
M("x-c6-system-vs-malware", 'C', 2, ['惡意軟件'], "系統軟件（例如操作系統）與惡意軟件的主要分別是：",
  ["系統軟件管理硬件和運行應用程式；惡意軟件在未經同意下造成破壞", "系統軟件在前台運行；惡意軟件只會在背景運行", "系統軟件預先安裝；惡意軟件一定是用戶自行下載的", "系統軟件不能被修改；惡意軟件可以修改自己"],
  "兩者的分別在於目的：系統軟件為管理硬件、提供平台；惡意軟件為造成破壞。很多正常系統程式也在背景運行，惡意軟件亦可經漏洞自動進入。",
  "The key difference between system software (e.g. an operating system) and malware is that:",
  ["system software runs hardware and apps; malware harms without consent", "system software runs in the foreground; malware only in the background", "system software is pre-installed; malware is always downloaded by users", "system software cannot be changed; malware can modify itself"],
  "The difference is purpose: system software manages hardware and provides a platform; malware is made to cause harm. Many normal system programs run in the background, and malware can arrive through security holes by itself.", 0)
YN("x-c6-virus-host", 'C', 2, ['惡意軟件', '電腦病毒'], "與蠕蟲不同，電腦病毒需要依附在宿主檔案上，並通常要用戶操作（例如開啟該檔案）才會傳播嗎？",
   "病毒依附宿主檔案，靠用戶執行或分享檔案傳播；蠕蟲是獨立程式，可在網絡上自動傳播。",
   "Unlike a worm, does a computer virus need to attach to a host file and usually need a user action (such as opening that file) to spread?",
   "A virus attaches to a host file and spreads when users run or share it; a worm is a standalone program that spreads across networks automatically.", True)
YN("x-c6-trojan-self", 'C', 2, ['惡意軟件', '木馬程式'], "木馬程式會像蠕蟲一樣，自動複製自己到其他電腦嗎？",
   "木馬程式不會自我複製，而是偽裝成有用的合法軟件，誘騙用戶自行安裝。",
   "Does a Trojan horse copy itself to other computers automatically, like a worm?",
   "A Trojan does not replicate; it pretends to be useful, legitimate software so that users install it themselves.", False)
M("x-c6-adware", 'C', 1, ['惡意軟件'], "安裝了一個免費 PDF 工具後，畫面不斷彈出廣告，瀏覽器首頁亦被改成購物網站。最可能的原因是：",
  ["廣告軟件", "勒索軟件", "蠕蟲", "鍵盤記錄程式"],
  "廣告軟件以侵擾性的廣告轟炸用戶，並拖慢裝置，破壞使用體驗；它常與免費軟件一同安裝。",
  "After installing a free PDF tool, pop-up adverts keep appearing and the browser's home page changes to a shopping site. The most likely cause is:",
  ["Adware", "Ransomware", "A worm", "A keylogger"],
  "Adware bombards users with intrusive adverts and slows the device, spoiling the experience; it often comes bundled with free software.", 0)
M("x-c6-fw-guards", 'C', 2, ['防火牆'], "學校在連接互聯網的出入口安裝了防火牆。它主要防範以下哪一種威脅？",
  ["外來者未經授權存取校內網絡", "學生用 USB 手指帶回學校的電腦病毒", "有人在旁偷看學生輸入密碼", "誘騙職員點擊連結的釣魚電郵"],
  "防火牆按預設規則控制進出網絡的流量，阻擋外來的未經授權存取。它看不到經 USB 帶入的檔案，也不能阻止偷看或社交工程。",
  "A school installs a firewall where its network meets the Internet. Which threat does it mainly guard against?",
  ["Unauthorised access to the school network from outside", "A virus brought into school on a student's USB flash drive", "Someone peeking as a student types a password", "Phishing emails that trick staff into clicking"],
  "A firewall controls traffic in and out of the network by preset rules, blocking unauthorised access from outside. It cannot see files carried in on USB drives, nor stop shoulder-surfing or social engineering.", 0)
M("x-c6-fw-fields", 'C', 2, ['防火牆'], "下圖是一個防火牆的規則表。這個防火牆根據數據包的哪兩項資料作出決定？",
  ["來源 IP 地址和目的地埠號", "來源 MAC 地址和檔案類型", "網址路徑和用戶的登入密碼", "郵件主旨和寄件人名稱"],
  "這類封包過濾防火牆檢查數據包標頭中的來源 / 目的地 IP 地址和埠號（例如 443 = HTTPS，80 = HTTP）。",
  "The figure shows a firewall's rule table. Which two pieces of packet information does this firewall use to decide?",
  ["Source IP address and destination port", "Source MAC address and file type", "The URL path and the user's login password", "The email subject and sender name"],
  "This kind of packet-filtering firewall checks the source/destination IP addresses and port numbers in the packet header (e.g. 443 = HTTPS, 80 = HTTP).", 0,
  zf=fig_fw(True), ef=fig_fw(False))
YN("x-c6-fw-first-match", 'C', 3, ['防火牆'], "下圖的防火牆由上至下檢查規則，採用**第一條**符合的規則。一個由 `203.0.113.9` 發出、目的地埠為 443 的數據包到達。防火牆會讓它通過嗎？",
   "第 1 條規則已符合（來源是 203.0.113.9，任何埠），動作是拒絕，所以不會再看第 2 條的「允許 443」。",
   "The firewall below checks its rules from top to bottom and applies the **first** rule that matches. A packet from `203.0.113.9` to destination port 443 arrives. Will the firewall let it through?",
   "Rule 1 already matches (source 203.0.113.9, any port) and says Deny, so rule 2's 'Allow 443' is never reached.", False,
   zf=fig_fw(True), ef=fig_fw(False))
M("x-c6-heuristic", 'C', 2, ['防毒軟件'], "一個不明程式嘗試修改系統檔案並隱藏自己。雖然它不符合任何已知的病毒特徵碼，防毒軟件仍把它標示為可疑。這種偵測方法是：",
  ["啟發式（行為）偵測", "特徵碼偵測", "隔離", "封包過濾"],
  "啟發式偵測檢查程式碼或行為有沒有可疑特徵，可找出未有特徵碼的新惡意軟件；特徵碼偵測則與數據庫中已知的特徵比對。",
  "An unknown program tries to modify system files and hide itself. It matches no known virus signature, yet the anti-virus software flags it as suspicious. This detection method is:",
  ["Heuristic (behaviour-based) detection", "Signature-based detection", "Quarantine", "Packet filtering"],
  "Heuristic detection looks for suspicious code or behaviour, so it can catch new malware with no signature yet; signature detection compares files with known signatures in a database.", 0)
M("x-c6-def-update", 'C', 1, ['防毒軟件'], "為甚麼防毒軟件的病毒特徵碼（定義）檔案要經常更新？",
  ["不斷有新惡意軟件出現，要加入它們的特徵碼", "舊的特徵碼大約一個月後便會過期失效", "更新後軟件的授權才會繼續免費", "更新可騰出舊掃描結果佔用的磁碟空間"],
  "特徵碼偵測只能找出數據庫內已有的惡意軟件，所以要經常加入新發現的威脅；舊特徵碼不會過期。",
  "Why should the virus signature (definition) file of anti-virus software be updated often?",
  ["New malware keeps appearing and its signatures must be added", "Old signatures expire after about a month and then stop working", "The licence only stays free after each update", "Updating frees disk space used by old scan results"],
  "Signature detection only finds malware already in the database, so newly found threats must be added often; old signatures do not expire.", 0)
M("x-c6-engine-update", 'C', 2, ['防毒軟件'], "除了特徵碼檔案外，防毒軟件的**掃描引擎**（程式本身）也要更新。主要原因是：",
  ["改良掃描方法，以應付新類型的威脅", "特徵碼只儲存在引擎內，要靠它更新", "引擎更新會順道更改防火牆規則", "引擎更新後會自動備份所有檔案"],
  "引擎更新改進效能和偵測能力（例如新的啟發式規則），應付不斷演變的威脅和系統漏洞；特徵碼是另外的檔案。",
  "Besides the signature file, the anti-virus **scanning engine** (the program itself) also needs updates. The main reason is to:",
  ["improve how it scans, to cope with new kinds of threats", "load new signatures, which are stored only in the engine", "change the firewall rules at the same time", "back up all files automatically after updating"],
  "Engine updates improve performance and detection (e.g. new heuristic rules) against evolving threats and system weaknesses; the signatures are a separate file.", 0)
M("x-c6-quarantine", 'C', 1, ['防毒軟件'], "防毒軟件把受感染的檔案移到一個隔離區，令它不能執行；如果是誤報，之後仍可還原。這個動作是：",
  ["隔離", "修復", "刪除", "加密"],
  "發現惡意軟件時，防毒軟件可以修復、刪除或隔離檔案；只有隔離可以在誤報時還原檔案。",
  "Anti-virus software moves an infected file to an isolated area where it cannot run, but it can be restored later if it was a false alarm. This action is:",
  ["Quarantine", "Repair", "Deletion", "Encryption"],
  "On finding malware, anti-virus software can repair, delete or quarantine the file; only quarantine lets you restore it after a false alarm.", 0)
YN("x-c6-plugin", 'C', 1, ['瀏覽器', '插件'], "瀏覽器插件（擴充功能）是為瀏覽器加入額外功能的小程式，例如把選取的生字即時翻譯嗎？",
   "插件為瀏覽器提供額外功能；但每個插件都可能帶來保安風險，應只安裝需要的。",
   "Is a browser plug-in (extension) a small add-on that gives the browser extra functions, such as translating a highlighted word?",
   "A plug-in adds functions to the browser; but each one can bring security risks, so install only those you need.", True)
M("x-c6-plugin-risk", 'C', 2, ['瀏覽器', '插件'], "為甚麼應停用或移除不再使用的瀏覽器插件？",
  ["插件可能有保安漏洞，或收集你的瀏覽資料", "未使用的插件是蠕蟲在電腦間傳播的主要途徑", "插件會令瀏覽器無法使用 HTTPS", "插件會取代瀏覽器內建的曲奇"],
  "每個插件都有存取瀏覽器的權限，若有漏洞或被惡意更新，便會成為攻擊入口；少一個插件，就少一個風險。",
  "Why should you disable or remove browser plug-ins you no longer use?",
  ["They may have security holes or collect your browsing data", "Unused plug-ins are the main way that worms spread between PCs", "They stop the browser from using HTTPS", "They replace the browser's built-in cookies"],
  "Every plug-in has access to the browser; if it has a hole or receives a malicious update it becomes a way in. Fewer plug-ins means fewer risks.", 0)
M("x-c6-browser-setting", 'C', 1, ['瀏覽器', '網絡保安'], "以下哪一項瀏覽器設定可以提升保安？",
  ["開啟安全瀏覽功能，對危險網站發出警告", "在圖書館公用電腦上讓瀏覽器記住密碼", "允許所有網站彈出視窗", "關閉瀏覽器自動更新"],
  "安全瀏覽、封鎖第三方曲奇、關閉密碼自動填寫和定期清除瀏覽紀錄都能提升保安；其餘選項只為方便，卻增加風險。",
  "Which browser setting improves security?",
  ["Turn on safe browsing to warn about dangerous sites", "Let the browser remember passwords on a shared library PC", "Allow pop-up windows from every site", "Turn off automatic browser updates"],
  "Safe browsing, blocking third-party cookies, turning off password autofill and clearing history regularly all help; the other choices add convenience but also risk.", 0)

# ---------------------------------------------------------------- 6 long-question items
M("x-c6-ransom-see", 'C', 1, ['勒索軟件'], "一間公司的檔案伺服器受到勒索軟件攻擊。職員最可能發現：",
  ["共用檔案無法開啟，並出現要求付款的訊息", "檔案可正常開啟，但不斷彈出廣告", "伺服器向網絡發出大量流量", "所有用戶的密碼都被改成隨機密碼"],
  "勒索軟件把檔案加密，令用戶在付贖金或從備份還原前無法存取數據。",
  "A company's file server is hit by ransomware. What do staff most likely find?",
  ["Shared files will not open and a note demands payment", "Files open normally but pop-up adverts appear", "The server floods the network with traffic", "Every user's password has been changed to a random one"],
  "Ransomware encrypts files, so users lose access to the data until a ransom is paid or backups are restored.", 0)
M("x-c6-ransom-not-mitigate", 'C', 2, ['勒索軟件'], "以下哪一項**不是**減少勒索軟件損害的好方法？",
  ["每次都盡快付贖金", "定期把數據備份到離線儲存", "保持防惡意軟件程式為最新版本", "教導員工不要開啟不明附件"],
  "付贖金不保證取回數據，還會鼓勵再次攻擊；離線備份、更新防護和員工培訓才可減少損害。",
  "Which is **not** a good way to reduce the damage from ransomware?",
  ["Paying the ransom quickly each time", "Keeping regular offline backups", "Keeping anti-malware software up to date", "Training staff not to open unknown attachments"],
  "Paying does not guarantee the data back and invites more attacks; offline backups, updated protection and staff training reduce the damage.", 0)
M("x-c6-file-vs-print", 'C', 2, ['勒索軟件', '伺服器'], "勒索軟件同時感染了公司的檔案伺服器和打印伺服器。為甚麼檔案伺服器受影響通常更嚴重？",
  ["它存放許多人需要的重要共用數據", "打印伺服器不會受勒索軟件感染", "檔案伺服器同一時間登入的用戶較多", "打印工作已經加密，勒索軟件碰不到"],
  "檔案伺服器存放關鍵數據，影響範圍廣；打印伺服器只管理打印工作，對業務運作較不關鍵，但它同樣可被感染。",
  "Ransomware infects both a company's file server and its print server. Why is the file-server infection usually more serious?",
  ["It stores important shared data that many people need", "Print servers cannot be infected by ransomware", "More users are logged in to a file server at once", "Print jobs are encrypted already, so ransomware cannot touch them"],
  "A file server holds critical data, so the impact is wide; a print server only manages print jobs, which matter less to the business, though it can be infected too.", 0)
MF("x-c6-av-still-infected", 'C', 2, ['防毒軟件', '勒索軟件'], "一部已安裝防毒軟件的電腦仍然被勒索軟件感染。以下哪些是可能的原因？\n\n(1) 病毒定義檔案沒有更新\n(2) 這是數據庫中還沒有的新變種\n(3) 防毒軟件完全無法偵測任何勒索軟件",
   ["只有 (1)", "只有 (1) 和 (2)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
   "過時的定義檔或全新變種都可能令防毒軟件漏網；但防毒軟件一般能偵測已知的勒索軟件，所以 (3) 錯。",
   "A computer with anti-virus software installed is still infected by ransomware. Which are possible reasons?\n\n(1) The virus definitions were not updated\n(2) It is a new variant not yet in the database\n(3) Anti-virus software cannot detect any ransomware at all",
   ["(1) only", "(1) and (2) only", "(2) and (3) only", "(1), (2) and (3)"],
   "Out-of-date definitions or a brand-new variant can both slip past; but anti-virus software normally detects known ransomware, so (3) is wrong.", 1)
YN("x-c6-dos-impact", 'C', 2, ['拒絕服務攻擊'], "學校的網頁伺服器受到 DoS 攻擊時，伺服器上儲存的檔案通常會被盜取嗎？",
   "DoS 攻擊的目的是令伺服器忙得無法回應真正用戶，令服務無法使用，而不是偷取資料。",
   "When a school's web server is under a DoS attack, are the files stored on the server usually stolen?",
   "A DoS attack aims to keep the server too busy to answer real users, making the service unavailable, not to steal data.", False)
M("x-c6-dos-firewall", 'C', 2, ['拒絕服務攻擊', '防火牆'], "一次 DoS 攻擊全部來自同一個 IP 地址。以下哪一項防火牆設定可以幫助應付？",
  ["加入規則，丟棄來自該 IP 地址的數據包", "開放更多埠，讓流量分散", "更改伺服器的域名，令攻擊者找不到它", "把所有往伺服器的流量加密"],
  "攻擊只有一個來源時，可在防火牆封鎖該 IP；但流量太大時，防火牆本身也可能不勝負荷。更改域名或加密都不能減少流量。",
  "A DoS attack all comes from a single IP address. Which firewall setting can help?",
  ["Add a rule to drop packets from that IP address", "Open more ports so the traffic is spread out", "Change the server's domain name so the attacker loses it", "Encrypt all traffic going to the server"],
  "With a single source, the firewall can block that IP; though very heavy traffic may still overload the firewall itself. Changing the domain or encrypting does not reduce the flood.", 0)
M("x-c6-ddos-harder", 'C', 2, ['拒絕服務攻擊'], "為甚麼分散式拒絕服務（DDoS）攻擊比來自一部電腦的 DoS 攻擊更難阻止？",
  ["流量來自數以千計的 IP 地址，封鎖一個來源並不足夠", "DDoS 流量經過加密，防火牆無法讀取", "DDoS 除了癱瘓伺服器，還會盜取數據", "DDoS 只用一部速度極快的電腦發動"],
  "DDoS 由大量受控電腦（殭屍網絡）同時攻擊，惡意流量與正常流量混在一起，難以辨認和逐一封鎖。",
  "Why is a distributed denial-of-service (DDoS) attack harder to stop than a DoS attack from one computer?",
  ["It comes from thousands of IPs, so blocking one won't do", "DDoS traffic is encrypted, so firewalls cannot read it", "DDoS steals data as well as flooding the server", "DDoS is launched from one extremely fast computer"],
  "A DDoS uses many controlled computers (a botnet) at once, so the malicious traffic mixes with normal traffic and is hard to identify and block source by source.", 0)
YN("x-c6-hide-ssid", 'C', 1, ['無線網絡保安'], "隱藏 Wi-Fi 的 SSID 後，附近裝置的可用網絡清單中便不會顯示這個網絡名稱嗎？",
   "隱藏 SSID 令網絡不公開廣播名稱，未經授權的用戶較難發現它；不過懂技術的人仍可偵測到，所以要配合其他措施。",
   "After a Wi-Fi network's SSID is hidden, does the network name stop appearing in nearby devices' lists of available networks?",
   "Hiding the SSID stops the name being broadcast, so unauthorised users find it harder to discover; skilled attackers can still detect it, so combine it with other measures.", True)
M("x-c6-mac-filter", 'C', 1, ['無線網絡保安'], "一部路由器只容許硬件地址列在核准清單上的裝置連接。這項設定是：",
  ["MAC 地址過濾", "DHCP", "隱藏 SSID", "IP 地址過濾"],
  "每張網絡卡有獨特的 MAC 地址；MAC 過濾只讓清單上的裝置連接。IP 地址可隨時由 DHCP 改變，不是硬件地址。",
  "A router lets a device join only if its hardware address is on an approved list. This setting is:",
  ["MAC address filtering", "DHCP", "Hiding the SSID", "IP address filtering"],
  "Every network card has a unique MAC address; MAC filtering lets only listed devices join. An IP address can change via DHCP and is not the hardware address.", 0)
M("x-c6-wpa3", 'C', 1, ['無線網絡保安'], "以下哪一種 Wi-Fi 保安設定提供最強的加密？",
  ["WPA3", "WEP", "WPA", "WPA2"],
  "WEP 最舊、最易被破解；WPA、WPA2、WPA3 依次改良，WPA3 最新、最強。",
  "Which Wi-Fi security setting gives the strongest encryption?",
  ["WPA3", "WEP", "WPA", "WPA2"],
  "WEP is the oldest and easiest to crack; WPA, WPA2 and WPA3 each improved on it, and WPA3 is the newest and strongest.", 0)
M("x-c6-router-admin", 'C', 2, ['無線網絡保安'], "職員 Wi-Fi 已使用 WPA3。以下哪一項措施可以進一步提升網絡保安？",
  ["更改路由器預設的管理員密碼", "更頻繁地廣播 SSID，讓職員更快連線", "與顧客網絡共用同一個密碼", "由 5 GHz 改用 2.4 GHz 頻段"],
  "預設管理員密碼人所共知，入侵者可藉此更改設定；改用強密碼可防止未經授權存取。廣播 SSID 和更改頻段都與保安無關。",
  "The staff Wi-Fi already uses WPA3. Which further measure improves the network's security?",
  ["Change the router's default admin password", "Broadcast the SSID more often so staff connect faster", "Share one password with the guest network", "Switch from the 5 GHz band to 2.4 GHz"],
  "Default admin passwords are widely known and let intruders change settings; a strong one prevents unauthorised access. Broadcasting the SSID or changing band does nothing for security.", 0)
MF("x-c6-guest-impractical", 'C', 2, ['無線網絡保安'], "一間書店為顧客另設免費 Wi-Fi。以下哪些措施**不適合**用於顧客網絡？\n\n(1) 隱藏 SSID\n(2) MAC 地址過濾\n(3) 使用 WPA3，並把密碼印在收據上",
   ["只有 (1)", "只有 (2)", "只有 (1) 和 (2)", "(1)、(2) 和 (3)"],
   "顧客要容易找到網絡，隱藏 SSID 不方便；顧客裝置經常不同，無法逐一登記 MAC 地址。WPA3 加上收據密碼則仍然可行。",
   "A bookshop sets up separate free Wi-Fi for customers. Which measures are **unsuitable** for the customer network?\n\n(1) Hiding the SSID\n(2) MAC address filtering\n(3) WPA3, with the password printed on receipts",
   ["(1) only", "(2) only", "(1) and (2) only", "(1), (2) and (3)"],
   "Customers need to find the network easily, so a hidden SSID gets in the way, and their devices change all the time, so MAC addresses cannot be listed in advance. WPA3 with a receipt password still works.", 2)
M("x-c6-weak-signal", 'C', 1, ['無線網絡'], "圖書館一角的 Wi-Fi 訊號很弱。以下哪一項可以改善？",
  ["在該角落附近加裝接入點或延伸器", "隱藏 SSID，令較少裝置分享訊號", "開啟 MAC 過濾，阻擋較遠的裝置", "由 WPA2 改用 WPA3，令訊號更強"],
  "增加接入點（用相同 SSID）、使用延伸器或把接入點移到中央位置都可擴大覆蓋範圍；保安設定不會改變訊號強度。",
  "One corner of a library has a weak Wi-Fi signal. Which would help?",
  ["Add an access point or extender near that corner", "Hide the SSID so that fewer devices share the signal", "Turn on MAC filtering to block distant devices", "Switch from WPA2 to WPA3 for a stronger signal"],
  "Adding an access point (same SSID), using an extender or moving the access point to a central spot extends coverage; security settings do not change signal strength.", 0)


# ================================================================ Chapter 7: Threats and security on the Internet (II)

# ---- figure: a suspicious email (fictional bank, our own wording)
def fig_mail(zh):
    if zh:
        rows = [('寄件人', 'service@1umenbank.com'), ('收件人', 'chan.siu.ming@mail.example'), ('主旨', '最後警告：信用卡將於 24 小時內凍結')]
        body = ['親愛的客戶：', '我們發現你的戶口有異常。請立即確認你的資料，', '否則信用卡將被凍結。']
        btn = '按此確認'
    else:
        rows = [('From', 'service@1umenbank.com'), ('To', 'chan.siu.ming@mail.example'), ('Subject', 'FINAL WARNING: card locked in 24 hours')]
        body = ['Dear customer,', 'We found unusual activity on your account. Confirm', 'your details now or your card will be locked.']
        btn = 'Click here'
    b = R(10, 10, 500, 236, fill=BOX2, rx=8)
    for i, (k, v) in enumerate(rows):
        y = 38 + i * 26
        b += T(24, y, k, anchor='start', fill=GOLD, bold=True) + T(104, y, v, anchor='start', mono=(i < 2))
    b += L(10, 98, 510, 98)
    for i, t in enumerate(body):
        b += T(24, 124 + i * 22, t, anchor='start')
    b += R(24, 192, 120, 30, fill=BLUE, stroke='none', rx=4) + T(84, 212, btn, fill='#0a0c12', bold=True)
    return svg(520, 256, b)


# ---------------------------------------------------------------- 7 MCQ items
M("x-c7-not-privacy-threat", 'C', 1, ['私隱'], "以下哪一項**不會**威脅你的私隱？",
  ["使用端對端加密的通訊程式", "手機上的間諜軟件", "索取身份證號碼的釣魚短訊", "有人在旁偷看你的螢幕"],
  "端對端加密是保護私隱的方法；間諜軟件、仿冒詐騙和偷看螢幕都會洩露個人資料。",
  "Which of these does **not** threaten your privacy?",
  ["End-to-end encrypted chat", "Spyware on your phone", "A phishing SMS asking for your HKID", "Someone shoulder-surfing your screen"],
  "End-to-end encryption protects privacy; spyware, phishing and shoulder-surfing all leak personal data.", 0)
YN("x-c7-phish-pretend", 'C', 1, ['仿冒詐騙'], "仿冒詐騙（phishing）訊息通常會冒充人們信任的機構，例如銀行或速遞公司嗎？",
   "仿冒詐騙利用人們對可信機構的信任，誘騙受害人點擊連結或交出個人資料。",
   "Do phishing messages usually pretend to come from organisations people trust, such as banks or courier companies?",
   "Phishing exploits people's trust in well-known organisations to trick victims into clicking links or handing over personal data.", True)
YN("x-c7-reply-spam", 'C', 2, ['仿冒詐騙', '濫發郵件'], "收到可疑電郵後，應該回覆對方，要求他不要再發送類似郵件嗎？",
   "回覆會向發送者證實你的電郵地址有效，反而可能收到更多垃圾郵件；應標記為濫發 / 仿冒郵件並刪除。",
   "After receiving a suspicious email, should you reply and ask the sender to stop sending such emails?",
   "Replying confirms to the sender that your address is active and can bring even more junk; mark it as spam/phishing and delete it.", False)
M("x-c7-leak-action", 'C', 1, ['私隱', '密碼'], "你常用的購物網站宣布用戶資料外洩。你首先應該：",
  ["更改該網站的密碼，以及其他用了同一密碼的帳戶", "只更改你在該網站的用戶名稱", "清除瀏覽器的瀏覽紀錄和曲奇", "等待網站寄給你一個新密碼"],
  "資料外洩後，密碼可能已被盜，應立即更改，包括其他重用了同一密碼的帳戶；改用戶名稱或清除本機紀錄都無補於事。",
  "A shopping site you use announces that its user data has leaked. What should you do first?",
  ["Change that password and any reused copies of it", "Change only your username on that site", "Clear your browser's history and cookies", "Wait for the site to email you a new password"],
  "After a leak the password may be stolen, so change it now, including any account that reused it; a new username or clearing local data does not help.", 0)
M("x-c7-spam", 'C', 1, ['濫發郵件'], "有人把數以萬計推銷減肥藥的電郵發送到隨機的電郵地址，收件人從未要求這些郵件。這是：",
  ["濫發郵件", "仿冒詐騙", "黑客入侵", "竊聽"],
  "濫發郵件是大量發送未經要求、推銷產品或服務的郵件；仿冒詐騙則是冒充可信機構騙取資料。",
  "Tens of thousands of emails advertising slimming pills are sent to random addresses whose owners never asked for them. This is:",
  ["Spamming", "Phishing", "Hacking", "Eavesdropping"],
  "Spamming is sending large numbers of unrequested emails promoting products or services; phishing pretends to be a trusted body to steal data.", 0)
M("x-c7-social-eng", 'C', 1, ['社交工程'], "有人致電學校文員，自稱是資訊科技組同事，語氣十分緊急，成功騙取她的密碼。這是：",
  ["社交工程", "暴力破解攻擊", "竊聽", "濫發郵件"],
  "社交工程利用人的情緒（例如緊張、信任）誘騙對方做出某些行為，以取得機密資料，而不是靠技術破解。",
  "Someone phones a school clerk, claims to be from the IT team, sounds urgent and gets her password. This is:",
  ["Social engineering", "A brute-force attack", "Eavesdropping", "Spamming"],
  "Social engineering uses human emotions (urgency, trust) to trick people into acting so as to obtain confidential data, rather than breaking in technically.", 0)
MF("x-c7-shopping", 'C', 2, ['私隱', '網上購物'], "網上購物時，以下哪些是保護私隱的恰當做法？\n\n(1) 只在連接公共 Wi-Fi 時購物\n(2) 輸入信用卡資料前，檢查網址是否使用 HTTPS（鎖頭）\n(3) 為購物帳戶設定獨特的強密碼",
   ["只有 (2)", "只有 (1) 和 (2)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
   "公共 Wi-Fi 較易被竊聽，不宜用來輸入敏感資料；HTTPS 加密傳輸，獨特強密碼可防止帳戶被盜。",
   "Which are suitable ways to protect your privacy when shopping online?\n\n(1) Shop only while connected to public Wi-Fi\n(2) Check for HTTPS (the padlock) before entering card details\n(3) Use a strong, unique password for the shop account",
   ["(2) only", "(1) and (2) only", "(2) and (3) only", "(1), (2) and (3)"],
   "Public Wi-Fi is easier to eavesdrop on, so avoid it for sensitive data; HTTPS encrypts the transfer, and a unique strong password protects the account.", 2)
YN("x-c7-private-ip", 'C', 2, ['私密瀏覽', '私隱'], "使用瀏覽器的私密瀏覽模式時，你瀏覽的網站會看不到你電腦的 IP 地址嗎？",
   "私密瀏覽只是不在本機保存瀏覽紀錄和曲奇；網站仍會看到你的 IP 地址。要隱藏 IP 地址可使用 VPN。",
   "In a browser's private browsing mode, are the websites you visit unable to see your computer's IP address?",
   "Private browsing only stops history and cookies being kept on your device; websites still see your IP address. A VPN can hide it.", False)
M("x-c7-captcha-bots", 'C', 2, ['身份鑑定', 'CAPTCHA'], "演唱會門票網站想阻止炒賣者用程式自動搶購門票。以下哪一項功能最有幫助？",
  ["CAPTCHA", "曲奇", "私密瀏覽模式", "一次性密碼"],
  "CAPTCHA 用人類容易、程式困難的挑戰確認用戶是人而不是機械人程式；一次性密碼只確認帳戶持有人，程式也可以輸入。",
  "A concert-ticket site wants to stop scalpers' scripts from buying tickets automatically. Which feature helps most?",
  ["CAPTCHA", "Cookies", "Private browsing mode", "A one-time password"],
  "A CAPTCHA uses a challenge easy for humans but hard for programs to confirm the user is human, not a bot; an OTP only confirms the account holder, and a script can type it too.", 0)
YN("x-c7-e2ee-server", 'C', 2, ['加密', '私隱'], "通訊程式使用端對端加密時，程式公司的伺服器在轉送訊息期間可以讀到訊息內容嗎？",
   "端對端加密只有發送者和接收者的裝置有解密的密鑰，伺服器只轉送密文，無法閱讀內容。",
   "When a messaging app uses end-to-end encryption, can the app company's server read your messages while passing them on?",
   "With end-to-end encryption only the sender's and recipient's devices hold the keys; the server only relays ciphertext and cannot read it.", False)
YN("x-c7-private-cookies", 'C', 1, ['私密瀏覽', '曲奇'], "關閉私密瀏覽視窗後，在該次瀏覽期間產生的曲奇（cookie）會被刪除嗎？",
   "私密瀏覽模式結束時，瀏覽器會刪除該次的曲奇和瀏覽紀錄。",
   "After you close a private browsing window, are the cookies created during that session deleted?",
   "When a private browsing session ends, the browser deletes its cookies and history.", True)
MF("x-c7-otp-traits", 'C', 1, ['一次性密碼'], "以下哪些描述符合一次性密碼（OTP）？\n\n(1) 只在短時間內有效\n(2) 每次登入都重用同一個密碼\n(3) 攻擊者無法從之前的密碼推算出下一個",
   ["只有 (1)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
   "OTP 只能用一次、短時間內有效，而且無法從之前的密碼推算；重用同一個密碼正好與「一次性」相反。",
   "Which describe a one-time password (OTP)?\n\n(1) It is valid only for a short time\n(2) The same code is reused at every login\n(3) An attacker cannot work out the next code from earlier ones",
   ["(1) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
   "An OTP works once, expires quickly and cannot be worked out from earlier codes; reusing the same code is the opposite of 'one-time'.", 1)
M("x-c7-no-encrypt", 'C', 2, ['加密'], "以下哪一項**不會**為數據加密？",
  ["FTP", "SFTP", "HTTPS", "VPN"],
  "傳統 FTP 以明文傳送檔案甚至密碼；SFTP、HTTPS 和 VPN 都會加密傳輸的數據。",
  "Which of the following does **not** encrypt data?",
  ["FTP", "SFTP", "HTTPS", "VPN"],
  "Plain FTP sends files, and even passwords, as plain text; SFTP, HTTPS and VPN all encrypt the data in transit.", 0)
M("x-c7-crimes-ord", 'C', 2, ['法律'], "「有犯罪或不誠實意圖而取用電腦」這項罪行列於香港哪一條條例？",
  ["《刑事罪行條例》", "《版權條例》", "《個人資料（私隱）條例》", "《電訊條例》"],
  "《刑事罪行條例》第 161 條訂明此罪行；《電訊條例》第 27A 條則處理以電訊方式未經授權取用電腦。",
  "Which Hong Kong ordinance contains the offence of 'access to computer with criminal or dishonest intent'?",
  ["Crimes Ordinance", "Copyright Ordinance", "Personal Data (Privacy) Ordinance", "Telecommunications Ordinance"],
  "Section 161 of the Crimes Ordinance sets out this offence; section 27A of the Telecommunications Ordinance deals with unauthorised access to a computer by telecommunications.", 0)
M("x-c7-crime", 'C', 2, ['法律'], "以下哪一項屬於電腦罪行？",
  ["用偷看得來的密碼登入老師的帳戶", "在公開討論區用自創的別名發帖", "在家中用 VPN 服務閱讀海外新聞網站", "在學校電腦上清除自己的瀏覽紀錄"],
  "未經授權使用他人的登入資料取用電腦系統屬違法；用別名、用 VPN 或清除自己的紀錄本身都不違法。",
  "Which of these is a computer crime?",
  ["Logging in to a teacher's account with a peeked password", "Posting in a public forum under a made-up nickname", "Using a VPN service to read overseas news websites at home", "Clearing your own browser history on a school computer"],
  "Using someone else's login to access a system without authorisation is illegal; nicknames, VPNs or clearing your own history are not crimes in themselves.", 0)
M("x-c7-telecom-penalty", 'C', 3, ['法律'], "根據《電訊條例》第 27A 條，以電訊方式未經授權取用電腦的罪行，罰則是：",
  ["罰款", "最高監禁 5 年", "最高監禁 10 年", "只判社會服務令"],
  "第 27A 條的罰則是第 4 級罰款；最高監禁 5 年是《刑事罪行條例》第 161 條（有犯罪或不誠實意圖而取用電腦）的罰則。",
  "Under section 27A of the Telecommunications Ordinance, the penalty for unauthorised access to a computer by telecommunications is:",
  ["a fine", "up to 5 years' imprisonment", "up to 10 years' imprisonment", "a community service order only"],
  "Section 27A carries a level-4 fine; up to 5 years' imprisonment is the penalty under section 161 of the Crimes Ordinance (access with criminal or dishonest intent).", 0)

# ---------------------------------------------------------------- 7 short-question items
M("x-c7-junk-not", 'C', 2, ['濫發郵件'], "以下哪一項**不是**收到大量垃圾郵件的常見後果？",
  ["電郵帳戶的密碼因此外洩", "重要的郵件被淹沒，難以找到", "郵箱儲存空間被佔用", "產生額外、不必要的網絡流量"],
  "大量垃圾郵件會令重要郵件難找、佔用儲存空間和網絡流量；單是收到郵件並不會令密碼外洩（除非你點擊連結並輸入密碼）。",
  "Which is **not** a usual consequence of receiving lots of junk mail?",
  ["The email account's password is exposed", "Important emails get buried and are hard to find", "Mailbox storage gets used up", "Extra, unnecessary network traffic"],
  "Lots of junk mail buries important messages and uses storage and bandwidth; merely receiving mail does not leak your password (unless you click a link and type it in).", 0)
M("x-c7-junk-vs-spam", 'C', 2, ['濫發郵件'], "一間你曾光顧的商店不斷寄宣傳電郵給你。與濫發郵件（spam）相比，這類垃圾郵件通常：",
  ["來自你曾有往來的合法寄件人", "每一封都夾帶惡意軟件", "使用偽造、不明的寄件地址", "會同時寄給數以百萬計的隨機地址"],
  "垃圾郵件（junk mail）多來自合法來源，例如你登記過的商店；濫發郵件多來自不明寄件人，大量隨機發送，並常帶有惡意內容。",
  "A shop you once bought from keeps sending you promotional emails. Compared with spam, this junk mail usually:",
  ["comes from a legitimate sender you have dealt with", "carries malware in every message", "uses a forged, unknown sender address", "goes out to millions of random addresses at once"],
  "Junk mail often comes from legitimate sources such as shops you signed up with; spam usually comes from unknown senders, goes to random addresses in bulk and is often malicious.", 0)
M("x-c7-pw-practice", 'C', 1, ['密碼'], "以下哪一項是良好的密碼管理習慣？",
  ["每個帳戶使用不同的密碼", "在所有帳戶重用同一個極強的密碼", "每月只把密碼最後一個數字加一", "只把密碼告訴最要好的朋友"],
  "每個帳戶用獨特密碼，一個網站外洩也不會牽連其他帳戶；規律地改一個數字很易被猜中，密碼亦不應與任何人分享。",
  "Which is good password-management practice?",
  ["Use a different password for every account", "Reuse one very strong password everywhere", "Add one to the last digit each month", "Tell it only to your closest friend"],
  "A unique password per account stops one leak spreading to other accounts; a predictable one-digit change is easy to guess, and passwords should never be shared.", 0)
M("x-c7-second-factor", 'C', 2, ['雙重認證'], "一個應用程式已要求輸入密碼。加入以下哪一個步驟，才算是雙重認證？",
  ["輸入傳送到用戶手機的 6 位數字驗證碼", "再輸入一次相同的密碼", "回答「你讀哪間小學？」的保安問題", "把密碼的最少長度增加至 12 個字元"],
  "雙重認證要結合兩種不同類型的因素，例如「你知道的」（密碼）加「你擁有的」（手機）或「你本身的」（人臉）；保安問題和密碼同屬「你知道的」。",
  "An app already asks for a password. Which extra step makes it two-factor authentication?",
  ["A 6-digit code sent to the user's phone", "Typing the same password a second time", "A security question about the user's primary school", "Raising the minimum password length to 12"],
  "Two-factor authentication combines two different kinds of factor, e.g. something you know (password) plus something you have (phone) or are (face); a security question is the same kind as a password.", 0)
M("x-c7-common", 'C', 2, ['加密'], "HTTPS、VPN 和端對端加密的共通點是：",
  ["都在傳送數據時把數據加密", "都會向網站隱藏你的 IP 地址", "都能阻止下載惡意軟件", "都會把數據加密存放在伺服器硬碟"],
  "三者都在傳輸途中加密數據。只有 VPN 會隱藏 IP 地址；它們都不會掃描惡意軟件，也不負責伺服器上的儲存加密。",
  "What do HTTPS, VPN and end-to-end encryption have in common?",
  ["They all encrypt data while it is being sent", "They all hide your IP address from websites", "They all block malware downloads", "They all keep data encrypted on the server's disk"],
  "All three encrypt data in transit. Only a VPN hides your IP address; none of them scans for malware or handles storage encryption on the server.", 0)
YN("x-c7-https-vs-vpn", 'C', 2, ['加密', 'VPN'], "瀏覽一個 HTTPS 網站時，你裝置的**所有其他**互聯網流量也會像使用 VPN 一樣被加密嗎？",
   "HTTPS 只加密你與該網站之間的流量；VPN 會加密裝置的全部互聯網流量，並經 VPN 伺服器轉送，隱藏你的 IP 地址。",
   "When you visit one HTTPS website, is **all the other** Internet traffic from your device also encrypted, as it would be with a VPN?",
   "HTTPS only encrypts traffic between you and that website; a VPN encrypts all your device's Internet traffic and routes it through the VPN server, hiding your IP address.", False)
M("x-c7-e2ee-app", 'C', 1, ['加密'], "以下哪一項是端對端加密的典型應用？",
  ["通訊程式中的私人對話", "新聞網站的公開網頁", "在 DNS 查詢域名", "把文件傳送到打印機"],
  "通訊程式（例如很多即時通訊應用程式）用端對端加密，令只有對話雙方能閱讀訊息。",
  "Which is a typical use of end-to-end encryption?",
  ["Private chats in a messaging app", "Public pages of a news website", "Looking up a domain name in DNS", "Sending a document to a printer"],
  "Messaging apps use end-to-end encryption so that only the people in the chat can read the messages.", 0)
M("x-c7-otp-stolen", 'C', 2, ['一次性密碼'], "攻擊者偷到用戶剛剛用來登入的一次性密碼（OTP）。為甚麼這個 OTP 對他幫助不大？",
  ["它已經用過，而且幾分鐘內便會失效", "OTP 經過加密，攻擊者看不懂", "OTP 只能在銀行自己的電腦上使用", "攻擊者還需要用戶的指紋"],
  "OTP 只能使用一次並在短時間內過期，每次登入都不同，所以被盜後也難以重用。",
  "An attacker steals a one-time password (OTP) that the user has just used to log in. Why is it of little use to him?",
  ["It has been used already and expires within minutes", "OTPs are encrypted, so the attacker cannot read it", "OTPs only work on the bank's own computers", "The attacker would also need the user's fingerprint"],
  "An OTP works only once and expires quickly, and each login gets a new one, so a stolen code is hard to reuse.", 0)
YN("x-c7-2fa-stolen-pw", 'C', 1, ['雙重認證'], "開啟了雙重認證後，只偷到你密碼的攻擊者仍然可以登入你的帳戶嗎？",
   "雙重認證多加一層保護：除密碼外還要第二種身份證明（例如手機驗證碼），只有密碼並不足夠。",
   "With two-factor authentication turned on, can an attacker who has stolen only your password still log in?",
   "2FA adds a second layer: besides the password, a second proof (such as a code on your phone) is needed, so the password alone is not enough.", False)
M("x-c7-cookie-what", 'C', 1, ['曲奇'], "曲奇（cookie）是：",
  ["網站經瀏覽器儲存的小型文字檔", "在瀏覽器內運行的小程式", "瀏覽器與伺服器之間的加密通道", "儲存起來供離線閱讀的網頁副本"],
  "曲奇是網站存放在用戶瀏覽器中的小型文字檔，可記錄偏好、登入狀態或追蹤活動。插件才是小程式；加密通道是 TLS / VPN。",
  "A cookie is:",
  ["a small text file a website stores via your browser", "a small program that runs inside the browser", "an encrypted tunnel between browser and server", "a copy of a web page saved for offline reading"],
  "A cookie is a small text file a website keeps in the user's browser to remember preferences or login state, or to track activity. A plug-in is a program; an encrypted tunnel is TLS/VPN.", 0)
YN("x-c7-cookie-pref", 'C', 1, ['曲奇'], "你第二天再瀏覽某網站時，它記得你選了「深色模式」和英文介面。這通常是靠曲奇做到的嗎？",
   "曲奇讓網站記住用戶的偏好和登入資料，令下次瀏覽更方便。",
   "When you return to a website the next day, it remembers that you chose 'dark mode' and English. Is this usually done with a cookie?",
   "Cookies let websites remember users' preferences and login details, making the next visit easier.", True)
M("x-c7-third-party", 'C', 2, ['曲奇', '私隱'], "你在一間運動用品店的網站看過跑鞋，之後在一個新聞網站看到同一款跑鞋的廣告。最可能是甚麼令這情況出現？",
  ["第三方追蹤曲奇", "新聞網站的防火牆", "瀏覽器的 DNS 快取", "運動用品店的 SSL 證書"],
  "廣告公司的第三方曲奇可在不同網站追蹤你的活動，建立興趣資料以投放廣告，引起私隱疑慮。",
  "You looked at running shoes on a sports shop's site; later a news site shows you adverts for the same shoes. What most likely made this possible?",
  ["Third-party tracking cookies", "The news site's firewall", "Your browser's DNS cache", "The sports shop's SSL certificate"],
  "An advertiser's third-party cookies can follow you across different sites and build an interest profile for adverts, which raises privacy concerns.", 0)

# ---------------------------------------------------------------- 7 long-question items
MF("x-c7-phish-signs", 'C', 2, ['仿冒詐騙'], "朗明銀行的真正域名是 `lumenbank.com.hk`。下圖的電郵有哪些仿冒詐騙的跡象？\n\n(1) 寄件人域名用數字 1 代替英文字母 l\n(2) 主旨恐嚇 24 小時內凍結信用卡\n(3) 稱呼你為「親愛的客戶」而不是你的名字",
   ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
   "三項都是典型跡象：模仿真實域名的假地址、製造緊急感的字眼，以及沒有稱呼收件人姓名的籠統問候；另一跡象是要求「按此」確認資料。",
   "Lumen Bank's real domain is `lumenbank.com.hk`. Which signs of phishing does the email below show?\n\n(1) The sender's domain uses the digit 1 in place of the letter l\n(2) The subject threatens to lock the card within 24 hours\n(3) It greets you as 'Dear customer' instead of by name",
   ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
   "All three are classic signs: a fake address imitating the real domain, urgent wording that pressures you, and a generic greeting without your name; the vague 'Click here' button is another.", 3,
   zf=fig_mail(True), ef=fig_mail(False))
M("x-c7-phish-stop", 'C', 2, ['仿冒詐騙', '濫發郵件'], "要減少同類郵件再次進入收件匣，你應該：",
  ["把它舉報為仿冒郵件，並保持垃圾郵件過濾器開啟", "回覆寄件人，要求刪除你的電郵地址", "按郵件底部的「取消訂閱」連結", "轉寄給同學，提醒他們小心"],
  "舉報能讓郵件服務的過濾器學習封鎖同類郵件。回覆或按「取消訂閱」反而會證實你的地址有效；轉寄則可能令他人誤按。",
  "To make similar emails less likely to reach your inbox again, you should:",
  ["Report it as phishing and keep the spam filter on", "Reply asking the sender to delete your address", "Click the 'unsubscribe' link at the bottom", "Forward it to classmates to warn them"],
  "Reporting teaches the mail service's filter to block similar mail. Replying or clicking 'unsubscribe' confirms your address is live, and forwarding may lead others to click.", 0)
YN("x-c7-smishing", 'C', 1, ['仿冒詐騙'], "仿冒詐騙也會以手機短訊或社交媒體私人訊息的形式出現嗎？",
   "除電郵外，仿冒詐騙常見於短訊（smishing）、社交媒體、即時通訊程式，甚至電話（vishing）。",
   "Can phishing also arrive as SMS text messages or social-media direct messages?",
   "Besides email, phishing is common in SMS ('smishing'), social media, messaging apps and even phone calls ('vishing').", True)
M("x-c7-phish-damage", 'C', 1, ['仿冒詐騙'], "如果有人在仿冒網頁輸入了網上銀行的登入資料，最可能的後果是：",
  ["罪犯用這些資料登入，盜取金錢或個人資料", "銀行伺服器被大量流量癱瘓", "他電腦內的檔案立即被加密", "沒有後果，因為那只是一個副本網頁"],
  "仿冒詐騙的目的是盜取登入資料和個人資料，再用來盜取金錢或冒認身份。癱瘓伺服器是 DoS，加密檔案是勒索軟件。",
  "If someone types their online-banking login into a phishing page, the most likely result is that:",
  ["criminals use it to take money or personal data", "the bank's server is flooded and stops working", "the files on their computer are encrypted at once", "nothing happens, because it is only a copied page"],
  "Phishing aims to steal logins and personal data, which are then used to steal money or commit identity fraud. Flooding a server is DoS; encrypting files is ransomware.", 0)
F("x-c7-sld", 'C', 2, ['域名', '電郵'], "電郵地址 `may.lee@marine.org.hk` 中，第二層域名（second-level domain）是甚麼？",
  "域名由右至左讀：`hk` 是頂級域名，`org` 是第二層域名，`marine` 是第三層。",
  "In the email address `may.lee@marine.org.hk`, what is the second-level domain?",
  "Read the domain from right to left: `hk` is the top-level domain, `org` is the second level and `marine` is the third level.", ['org', '.org'])
M("x-c7-autoforward", 'C', 1, ['電郵'], "哪一項電郵功能會把每一封收到的郵件，自動複製一份寄到另一個地址？",
  ["自動轉寄規則", "副本（CC）", "密件副本（BCC）", "自動回覆"],
  "自動轉寄（forwarding）規則會把收到的郵件轉送到指定地址；CC / BCC 是寄出郵件時加入的收件人，自動回覆則回覆寄件人。",
  "Which email feature automatically sends a copy of every incoming message to another address?",
  ["An auto-forwarding rule", "CC (carbon copy)", "BCC (blind carbon copy)", "Auto-reply"],
  "An auto-forwarding rule passes incoming mail on to a set address; CC/BCC add recipients when you send mail, and auto-reply answers the sender.", 0)
M("x-c7-forward-risk", 'C', 2, ['電郵', '私隱'], "為甚麼很多機構禁止員工把工作電郵自動轉寄到私人郵箱？",
  ["機密的工作資料會流到機構無法控制的地方", "轉寄的郵件一定會被垃圾郵件過濾器刪除", "私人郵箱無法接收任何附件", "轉寄會關閉工作郵箱的加密功能"],
  "轉寄可能把敏感的工作資料暴露給外界，私人郵箱的保安亦不受機構管理；同一郵件還會同時佔用兩個郵箱的空間。",
  "Why do many organisations forbid staff from auto-forwarding work email to personal mailboxes?",
  ["Confidential work data ends up outside the organisation's control", "Forwarded mail is always deleted by spam filters", "Personal mailboxes cannot receive any attachments", "Forwarding switches off the work mailbox's encryption"],
  "Forwarding may expose sensitive work data to outsiders, and the organisation cannot manage a personal mailbox's security; each email also takes space in both mailboxes.", 0)
M("x-c7-vpn-ip", 'C', 2, ['VPN', '私隱'], "經 VPN 瀏覽網頁時，你瀏覽的網站通常會看到哪一個 IP 地址？",
  ["VPN 伺服器的 IP 地址", "你家中路由器的 IP 地址", "你電腦的私人 IP 地址", "完全看不到任何 IP 地址"],
  "VPN 把流量加密並經 VPN 伺服器轉送，網站只看到 VPN 伺服器的地址，從而隱藏你的真實 IP 地址和位置。",
  "When you browse through a VPN, which IP address do the websites you visit normally see?",
  ["The VPN server's IP address", "Your home router's IP address", "Your computer's private IP address", "No IP address at all"],
  "A VPN encrypts your traffic and relays it through the VPN server, so websites only see the server's address, hiding your real IP and location.", 0)
MF("x-c7-private-kept", 'C', 2, ['私密瀏覽'], "在公用電腦上關閉私密瀏覽視窗後，以下哪些**不會**保留在該電腦上？\n\n(1) 瀏覽紀錄\n(2) 曲奇\n(3) 你下載了的檔案",
   ["只有 (1)", "只有 (1) 和 (2)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
   "私密瀏覽不保存瀏覽紀錄、曲奇和暫存檔；但下載了的檔案仍留在電腦的下載資料夾，要自行刪除。",
   "After a private browsing window on a shared computer is closed, which of these are **not** kept on that computer?\n\n(1) Browsing history\n(2) Cookies\n(3) Files you downloaded",
   ["(1) only", "(1) and (2) only", "(2) and (3) only", "(1), (2) and (3)"],
   "Private browsing does not keep history, cookies or temporary files; but downloaded files stay in the downloads folder until you delete them.", 1)
YN("x-c7-autofill", 'C', 1, ['瀏覽器', '私隱'], "在圖書館的公用電腦上，應該關閉瀏覽器的表格和密碼自動填寫功能嗎？",
   "自動填寫會把你輸入過的姓名、地址甚至密碼儲存在瀏覽器，下一位使用者便可能看到；封鎖第三方曲奇亦有助保護私隱。",
   "On a shared library computer, should the browser's autofill for forms and passwords be switched off?",
   "Autofill stores names, addresses and even passwords you typed in the browser, where the next user might see them; blocking third-party cookies also helps privacy.", True)
M("x-c7-msg-setting", 'C', 1, ['私隱', '通訊程式'], "以下哪一項通訊程式設定最能保護私隱？",
  ["關閉已讀回條，並限制誰可看到「最後上線時間」", "把個人頭像設定為所有人可見", "在所有群組分享即時位置", "自動把收到的相片儲存到相簿"],
  "關閉已讀回條、限制誰可看到頭像 / 狀態 / 最後上線時間、封鎖騷擾者、使用閱後即焚訊息，都可保護私隱。",
  "Which messaging-app setting best protects your privacy?",
  ["Turn off read receipts and limit who sees 'last seen'", "Show your profile photo to everyone", "Share your live location in all group chats", "Auto-save all received photos to the gallery"],
  "Turning off read receipts, limiting who sees your photo/status/last seen, blocking unwanted users and using disappearing messages all protect privacy.", 0)
M("x-c7-tag-review", 'C', 2, ['私隱', '社交媒體'], "哪一項社交媒體設定可以防止陌生人把你標註在相片中，並直接顯示在你的個人頁面？",
  ["標註要經你批准才會顯示", "把所有帖子設為公開", "容許平台上任何人向你發出交友邀請", "開啟帖子的位置標籤"],
  "開啟「標註審核」可控制誰能標註你；把個人檔案設為私人、限制誰可發交友邀請也能保護私隱。",
  "Which social-media setting stops strangers tagging you in photos that then appear straight on your profile?",
  ["Require your approval before tags appear", "Make all your posts public", "Allow friend requests from everyone on the platform", "Turn on location tags for your posts"],
  "Tag review lets you control who can tag you; a private profile and limiting friend requests also protect privacy.", 0)


# ================================================================ Chapter 8: Threats and security on the Internet (III)

# ---- figure: message -> process P (key K1) -> Q -> process R (key K2) -> message
def fig_crypto(zh):
    msg, snd, rcv = ('三點見', '明（發送者）', '莉莉（接收者）') if zh else ('Meet at 3pm', 'Ming (sender)', 'Lily (receiver)')
    b = T(70, 46, snd, fill=GOLD) + T(496, 46, rcv, fill=GOLD)
    b += R(14, 64, 112, 44) + T(70, 91, msg)
    b += ARROW(126, 86, 160, 86)
    b += C(184, 86, 22, fill=BOX2, stroke=BLUE, sw=2) + T(184, 91, 'P', bold=True, fill=BLUE)
    b += T(184, 136, 'K1', bold=True, fill=GOLD)
    b += ARROW(206, 86, 236, 86)
    b += R(238, 64, 120, 44, dash=True) + T(298, 91, 'x8#Lq!z2@', mono=True) + T(298, 54, 'Q', bold=True, fill=GOLD)
    b += ARROW(358, 86, 388, 86)
    b += C(410, 86, 22, fill=BOX2, stroke=BLUE, sw=2) + T(410, 91, 'R', bold=True, fill=BLUE)
    b += T(410, 136, 'K2', bold=True, fill=GOLD)
    b += ARROW(432, 86, 444, 86)
    b += R(446, 64, 100, 44) + T(496, 91, msg)
    return svg(560, 150, b)


# ---- figure: a file-sharing dialog with three access levels
def fig_share(zh):
    if zh:
        title, add, who, lv, opts, send = '分享「科學展覽海報」', '加入成員', 'kai@example.edu.hk', '存取權限', ['檢視者', '評論者', '編輯者'], '傳送'
    else:
        title, add, who, lv, opts, send = "Share 'Science Fair Poster'", 'Add people', 'kai@example.edu.hk', 'Access', ['Viewer', 'Commenter', 'Editor'], 'Send'
    b = R(10, 10, 460, 220, fill=BOX2, rx=8)
    b += T(28, 40, title, anchor='start', size=16, bold=True)
    b += T(28, 72, add, anchor='start', fill=GOLD) + R(28, 80, 270, 30, rx=4) + T(38, 100, who, anchor='start', mono=True, size=13)
    b += T(318, 72, lv, anchor='start', fill=GOLD)
    b += R(318, 80, 134, 30, rx=4) + T(328, 100, opts[0], anchor='start') + '<polygon points="434,92 444,92 439,99" fill="currentColor"/>'
    b += R(318, 114, 134, 92, fill=BOX, rx=4)
    for i, o in enumerate(opts):
        b += T(330, 136 + i * 28, o, anchor='start')
    b += R(28, 176, 90, 30, fill=BLUE, stroke='none', rx=4) + T(73, 196, send, fill='#0a0c12', bold=True)
    return svg(480, 240, b)


# ---- figure: a key-fob security token showing a code and a countdown bar (language-neutral)
def fig_token():
    b = '<rect x="40" y="30" width="300" height="110" rx="40" fill="%s" stroke="currentColor" stroke-width="2"/>' % BOX2
    b += C(330, 85, 12, fill='#0a0c12', stroke='currentColor', sw=2)
    b += R(80, 52, 190, 48, fill='#0e1a12', stroke=GREEN, rx=6, sw=1.5)
    b += T(175, 83, '583 017', size=16, bold=True, mono=True, fill=GREEN)
    for i in range(6):
        b += R(96 + i * 27, 110, 20, 8, fill=GREEN if i < 4 else 'none', stroke=GREEN, rx=2, sw=1)
    b += T(266, 119, '60 s', anchor='start', size=13, fill=GOLD)
    return svg(400, 170, b)


FIG_TOKEN = fig_token()

# ---------------------------------------------------------------- 8 MCQ items
MF("x-c8-decrypt-traits", 'C', 1, ['加密'], "以下哪些有關解密的描述正確？\n\n(1) 把密文還原為明文\n(2) 需要正確的密鑰\n(3) 解密後檔案會大幅縮小",
   ["只有 (1)", "只有 (1) 和 (2)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
   "解密是加密的反向過程，用正確的密鑰把密文還原為明文；它不是壓縮，檔案大小不會因此大幅縮小。",
   "Which statements about decryption are correct?\n\n(1) It turns ciphertext back into plaintext\n(2) It needs the correct key\n(3) It makes the file much smaller",
   ["(1) only", "(1) and (2) only", "(2) and (3) only", "(1), (2) and (3)"],
   "Decryption reverses encryption, using the right key to turn ciphertext back into plaintext; it is not compression, so the file does not shrink much.", 1)
F("x-c8-asym-fill", 'C', 1, ['加密'], "使用一對不同密鑰（公鑰和私鑰）的加密方式，稱為____加密。",
  "非對稱式加密（又稱公開密碼匙加密）用公鑰加密、私鑰解密；對稱式加密則雙方共用同一條密鑰。",
  "Encryption that uses a pair of different keys (a public key and a private key) is called ____ encryption.",
  "Asymmetric (public-key) encryption encrypts with a public key and decrypts with a private key; symmetric encryption shares one key.",
  ['asymmetric', 'asymmetric key', 'asymmetric-key', 'public key', 'public-key', '非對稱', '非對稱式', '非對稱式加密', '非對稱加密', '非對稱密鑰', '公鑰', '公開密碼匙'])
F("x-c8-sym-keys", 'C', 3, ['加密'], "一班 10 位同學中，每兩人之間都想要一條用**對稱式加密**的私人通訊渠道。總共需要多少條不同的密鑰？",
  "每一對同學需要一條共用密鑰：10 × 9 ÷ 2 = 45 條。若用非對稱式加密，每人一對密鑰便夠，共 10 對。這就是對稱式加密要管理大量密鑰的缺點。",
  "In a class of 10 students, every pair wants its own private channel using **symmetric** encryption. How many different keys are needed in total?",
  "Each pair needs one shared key: 10 × 9 ÷ 2 = 45. With asymmetric encryption each person needs just one key pair, 10 pairs in all. This is why symmetric encryption means managing many keys.", ['45'])
YN("x-c8-sym-exchange", 'C', 2, ['加密'], "使用對稱式加密時，雙方在傳送秘密訊息之前，必須先把共用的密鑰安全地交給對方嗎？",
   "對稱式加密用同一條密鑰加密和解密，所以要先安全地交換密鑰；這正是它的主要弱點之一。",
   "With symmetric encryption, must the shared key be delivered safely to the other side before any secret messages can be exchanged?",
   "Symmetric encryption uses one key to encrypt and decrypt, so the key must first be exchanged safely; that is one of its main weaknesses.", True)
M("x-c8-who-reads", 'C', 2, ['加密', '公鑰'], "美美公開了自己的公鑰。一則訊息用美美的**公鑰**加密後，誰可以讀到內容？",
  ["只有美美，用她的私鑰解密", "任何持有美美公鑰的人", "只有發送者，用他自己的私鑰", "任何人，因為公鑰是公開的"],
  "用某人公鑰加密的資料，只有配對的私鑰才能解密；公鑰人人可得，但不能用來解密，所以只有美美能讀。",
  "Mei has published her public key. A message is encrypted with Mei's **public** key. Who can read it?",
  ["Only Mei, using her private key", "Anyone who holds Mei's public key", "Only the sender, using his private key", "Anyone, since public keys are public"],
  "Data encrypted with someone's public key can only be decrypted with the matching private key; everyone can get the public key, but it cannot decrypt, so only Mei can read it.", 0)
M("x-c8-verify-key", 'C', 2, ['數碼簽署', '公鑰'], "阿森用自己的私鑰為合約檔案加上數碼簽署，再寄給婷婷。婷婷要用哪一條密鑰核實檔案確實來自阿森？",
  ["阿森的公鑰", "阿森的私鑰", "婷婷的私鑰", "婷婷的公鑰"],
  "簽署用發送者的私鑰，核實則用發送者的公鑰；只有阿森的公鑰能解開他私鑰製作的簽署，從而確保不可否認性。",
  "Sam signs a contract file with his private key and sends it to Tina. Which key does Tina use to check that the file really came from Sam?",
  ["Sam's public key", "Sam's private key", "Tina's private key", "Tina's public key"],
  "Signing uses the sender's private key and checking uses the sender's public key; only Sam's public key opens a signature made with his private key, which gives non-repudiation.", 0)
M("x-c8-not-feature", 'C', 1, ['加密'], "以下哪一項**不是**加密技術能幫助達到的？",
  ["加快數據傳輸速度", "機密性", "檢查數據完整性", "身份鑑定"],
  "加密技術（配合雜湊和數碼簽署）可提供機密性、完整性和身份鑑定；加密需要額外運算，不會令傳輸變快。",
  "Which of these is **not** something encryption technologies help to provide?",
  ["Faster data transfer", "Confidentiality", "Integrity checking", "Authentication"],
  "Encryption (with hashing and digital signatures) provides confidentiality, integrity and authentication; it adds computing work and does not make transfer faster.", 0)
M("x-c8-authn-authz", 'C', 2, ['身份鑑定', '授權'], "圖書館系統 (1) 先核對學生的借書證號碼和密碼，然後 (2) 容許她最多借 5 本書，但不讓她查看職員紀錄。以下哪一項正確？",
  ["(1) 是身份鑑定，(2) 是授權", "(1) 是授權，(2) 是身份鑑定", "(1) 和 (2) 都是身份鑑定", "(1) 和 (2) 都是授權"],
  "身份鑑定以憑證（證號、密碼）核實「你是誰」；授權按權限和角色決定「你可以做甚麼」，可以批准，也可以拒絕。",
  "A library system (1) checks a student's card number and password, then (2) lets her borrow up to 5 books but blocks staff records. Which is correct?",
  ["(1) is authentication; (2) is authorisation", "(1) is authorisation; (2) is authentication", "Both (1) and (2) are authentication", "Both (1) and (2) are authorisation"],
  "Authentication uses credentials (card number, password) to check **who you are**; authorisation uses permissions and roles to decide **what you may do**, granting or denying.", 0)
YN("x-c8-sig-not-secret", 'C', 2, ['數碼簽署'], "單靠數碼簽署，可以令文件內容對其他人保密嗎？",
   "數碼簽署證明發送者身份和內容未被改動，但文件本身仍可被閱讀；要保密須另外用接收者的公鑰加密。",
   "Does a digital signature on its own keep a document's contents secret from other people?",
   "A digital signature proves who sent it and that it was not changed, but the document can still be read; secrecy needs separate encryption with the receiver's public key.", False)
M("x-c8-anyone-verify", 'C', 2, ['數碼簽署'], "為甚麼任何人都可以核實阿森的數碼簽署？",
  ["用來核實的是阿森的公鑰，人人都可取得", "簽署以未加密的明文儲存", "核證機關會應要求發放阿森的私鑰", "每個檔案的雜湊值都一樣"],
  "簽署用私鑰製作，核實用配對的公鑰；公鑰公開，所以任何人都能核實，但只有持私鑰的阿森能簽署。",
  "Why can anyone verify Sam's digital signature?",
  ["The public key that checks it is open to everyone", "The signature is stored as plain, unencrypted text", "The CA hands out Sam's private key on request", "Every file has the same hash value"],
  "The signature is made with the private key and checked with the matching public key; the public key is public, so anyone can check, but only Sam, who holds the private key, can sign.", 0)
YN("x-c8-twice-not-2fa", 'C', 1, ['雙重認證'], "登入時要把同一個密碼輸入兩次，這算是雙重認證嗎？",
   "雙重認證要兩種**不同類型**的因素，例如密碼加生物特徵或手機驗證碼；同一密碼輸入兩次仍只是「你知道的」一種因素。",
   "Does typing the same password twice at login count as two-factor authentication?",
   "2FA needs two **different kinds** of factor, such as a password plus a biometric or a phone code; the same password twice is still only one factor (something you know).", False)
YN("x-c8-ca-private", 'C', 2, ['核證機關', 'PKI'], "核證機關（CA）會保存客戶私鑰的副本嗎？",
   "CA 簽發和管理包含**公鑰**的數碼證書；私鑰只由擁有者保管，若 CA 也持有，便失去不可否認性。",
   "Does a certificate authority (CA) keep copies of its customers' private keys?",
   "A CA issues and manages digital certificates that contain **public** keys; private keys stay with their owners, otherwise non-repudiation would be lost.", False)
M("x-c8-which-otp", 'C', 1, ['一次性密碼'], "以下哪一項是一次性密碼（OTP）？",
  ["驗證程式中每 30 秒更新一次的 6 位數字", "自己設定、最多每年才更改一次的 PIN 碼", "印在 Wi-Fi 路由器背面的密碼", "手機上的指紋掃描"],
  "OTP 由系統產生、只用一次、很快過期，常用於登入驗證。自設密碼和路由器密碼會重複使用；指紋屬生物認證。",
  "Which of these is a one-time password (OTP)?",
  ["A 6-digit code in an authenticator app, new every 30 s", "A PIN that you set yourself and change once a year at most", "The password printed on the back of the Wi-Fi router", "A fingerprint scan on the phone"],
  "An OTP is system-generated, used once and expires quickly, typically for login checks. Self-set and router passwords are reused; a fingerprint is biometric.", 0)
M("x-c8-hash", 'C', 2, ['雜湊', '數碼簽署'], "雜湊函數把檔案轉換成一個固定長度的短數值。以下哪一項正確？",
  ["檔案只改一個字母，雜湊值也會變得完全不同", "之後可以從雜湊值重新砌回原本的檔案", "檔案越長，雜湊值也一定越長", "雜湊值就是用來解密檔案的密鑰"],
  "雜湊值像數據的「指紋」，輕微改動會令它大變，所以可用於數碼簽署檢查完整性；雜湊是單向的，長度固定，也不是密鑰。",
  "A hash function turns a file into a short value of fixed length. Which is true?",
  ["Changing one letter of the file gives a very different hash", "The original file can be rebuilt from its hash value later", "A longer file always gives a longer hash", "The hash is the key used to decrypt the file"],
  "A hash is like a fingerprint of the data: a tiny change alters it greatly, so digital signatures use it to check integrity. Hashing is one-way, fixed-length and not a key.", 0)
MF("x-c8-tls-what", 'C', 2, ['TLS', '電子交易'], "瀏覽器以 TLS 連接網站時，通常會出現以下哪些情況？\n\n(1) 瀏覽器核實伺服器的數碼證書\n(2) 雙方之間傳送的數據被加密\n(3) 網頁檔案以加密形式存放在伺服器的硬碟",
   ["只有 (1)", "只有 (1) 和 (2)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
   "TLS 加密客戶端與伺服器之間的傳輸，並讓瀏覽器以證書核實網站身份；它只保護傳送途中的數據，不會加密伺服器上儲存的檔案。",
   "When a browser connects to a website using TLS, which of these normally happen?\n\n(1) The browser checks the server's digital certificate\n(2) Data sent between the two is encrypted\n(3) The web pages are stored encrypted on the server's disk",
   ["(1) only", "(1) and (2) only", "(2) and (3) only", "(1), (2) and (3)"],
   "TLS encrypts traffic between client and server and lets the browser verify the site with its certificate; it protects data in transit only, not files stored on the server.", 1)
YN("x-c8-tls-successor", 'C', 1, ['TLS'], "TLS 是 SSL 較新、較安全的後繼協定嗎？",
   "SSL 已被發現多個漏洞而停用；TLS 是它的後繼者，支援更強的加密演算法。",
   "Is TLS the newer, more secure successor to SSL?",
   "SSL was retired after several flaws were found; TLS replaced it and supports stronger encryption algorithms.", True)
M("x-c8-zero-trust", 'C', 2, ['零信任'], "以下哪一項描述符合零信任架構？",
  ["每次存取都要核實用戶和裝置，即使身處公司網絡內", "公司網絡內的裝置會被自動信任", "用戶登入一次後，整天都可存取所有系統", "只需網絡邊界的防火牆檢查流量"],
  "零信任假設威脅可來自網絡內外，所以持續監察，並以嚴格的存取控制逐次核實每個請求。",
  "Which statement fits a zero-trust architecture?",
  ["Every access is verified, even from inside the office", "Devices inside the office network are trusted automatically", "After one login a user can reach every system all day", "Only the firewall at the network edge needs to check traffic"],
  "Zero trust assumes threats can be inside or outside the network, so it monitors continuously and verifies every request with strict access control.", 0)

# ---------------------------------------------------------------- 8 short-question items
M("x-c8-proc-names", 'C', 1, ['加密'], "下圖中，明把訊息傳給莉莉，過程中用了兩條不同的密鑰 K1 和 K2。P 和 R 分別是甚麼程序？",
  ["P 是加密，R 是解密", "P 是解密，R 是加密", "P 是雜湊，R 是壓縮", "P 和 R 都是加密"],
  "P 把可讀的訊息變成無法閱讀的 Q（加密），R 再把 Q 還原為原本的訊息（解密）。雜湊是單向的，無法還原。",
  "In the figure, Ming sends a message to Lily using two different keys, K1 and K2. What are processes P and R?",
  ["P is encryption; R is decryption", "P is decryption; R is encryption", "P is hashing; R is compression", "P and R are both encryption"],
  "P turns the readable message into unreadable Q (encryption) and R turns Q back into the message (decryption). A hash is one-way and could not be reversed.", 0,
  zf=fig_crypto(True), ef=fig_crypto(False))
F("x-c8-cipher-fill", 'C', 1, ['加密'], "下圖中，在傳送途中、無法直接閱讀的數據 Q 稱為甚麼？",
  "加密後的數據稱為密文（ciphertext）；原本可讀的訊息是明文（plaintext）。",
  "In the figure, what is the unreadable data Q that travels between them called?",
  "Encrypted data is called ciphertext; the original readable message is plaintext.", ['ciphertext', 'cipher text', 'cipher-text', '密文'],
  zf=fig_crypto(True), ef=fig_crypto(False))
M("x-c8-two-keys-adv", 'C', 2, ['加密', '公鑰'], "下圖的 K1 和 K2 是兩條不同的密鑰（非對稱式加密）。與雙方共用一條密鑰相比，它的優點是：",
  ["不用事先把秘密密鑰交給接收者", "加密和解密的速度更快", "密文 Q 的長度更短", "訊息在傳送途中完全無法被更改"],
  "K1 是莉莉公開的公鑰，K2 是只有她持有的私鑰，所以不用安全交換秘密密鑰；與多方通訊時密鑰較少，亦可支援身份鑑定和不可否認性。非對稱式加密通常較慢。",
  "K1 and K2 in the figure are different keys (asymmetric encryption). Compared with sharing one key, an advantage is that:",
  ["no secret key has to be given to the receiver first", "encryption and decryption run faster", "the ciphertext Q is shorter", "the message can never be altered while it is in transit"],
  "K1 is Lily's published public key and K2 the private key only she holds, so no secret key has to be exchanged; with many parties fewer keys are needed, and it supports authentication and non-repudiation. Asymmetric encryption is usually slower.", 0,
  zf=fig_crypto(True), ef=fig_crypto(False))
M("x-c8-share-editor", 'C', 1, ['授權', '檔案分享'], "凱晴在下圖的視窗分享海報檔案。兩位組員要在檔案中加入自己負責的部分。她應給他們哪一種存取權限？",
  ["編輯者", "檢視者", "評論者"],
  "組員要修改檔案內容，所以要輸入他們的電郵地址並選擇「編輯者」；檢視者只能看，評論者只能留言。",
  "Kai-ching shares the poster file in the dialog below. Two teammates must add their own sections to the file. Which access level should she give them?",
  ["Editor", "Viewer", "Commenter"],
  "Teammates must change the content, so she enters their email addresses and picks 'Editor'; a viewer can only look and a commenter can only leave comments.", 0,
  zf=fig_share(True), ef=fig_share(False))
M("x-c8-share-teacher", 'C', 2, ['授權', '檔案分享'], "海報完成後交給老師評分。老師應可留下評語，但不應改動學生的作品。在下圖的視窗中，應給老師哪一種存取權限？",
  ["評論者", "檢視者", "編輯者"],
  "評論者可以留言而不能修改原檔；檢視者不能留評語，編輯者則可能改動學生的作品。",
  "The finished poster goes to the teacher for marking. The teacher should be able to leave remarks but not change the students' work. Which access level in the dialog below fits?",
  ["Commenter", "Viewer", "Editor"],
  "A commenter can leave remarks but cannot change the original; a viewer cannot comment, and an editor could alter the students' work.", 0,
  zf=fig_share(True), ef=fig_share(False))
M("x-c8-resource-share", 'C', 1, ['網絡', '資源共享'], "檔案分享是網絡資源共享的一個例子。以下哪一項也是網絡資源共享？",
  ["30 部電腦經路由器共用一條互聯網線路", "每部電腦以 USB 連接自己的打印機", "把檔案抄到 USB 手指再逐部電腦傳遞", "在每部獨立電腦上各自安裝一份程式"],
  "網絡可讓多部電腦共用硬件（打印機）、軟件和互聯網連線；其餘做法都沒有經網絡共用資源。",
  "File sharing is one example of resource sharing on a network. Which of these is also network resource sharing?",
  ["30 PCs sharing one Internet line through a router", "Each PC with its own printer plugged in by USB", "Copying files to a USB drive and passing it round", "Installing a separate copy of an app on each standalone PC"],
  "A network lets computers share hardware (printers), software and Internet access; the other options share nothing over a network.", 0)
M("x-c8-biometric-pair", 'C', 1, ['生物認證'], "以下哪一組**都是**生物認證方法？",
  ["虹膜掃描和聲音辨識", "PIN 碼和圖案解鎖", "智能卡和保安編碼器", "一次性密碼和 CAPTCHA"],
  "生物認證用人體獨有的特徵，例如指紋、人臉、虹膜和聲音；PIN、圖案屬「你知道的」，智能卡、編碼器屬「你擁有的」。",
  "Which pair are **both** biometric authentication methods?",
  ["Iris scan and voice recognition", "PIN and pattern lock", "Smart card and security token", "One-time password and CAPTCHA"],
  "Biometrics use unique body features such as fingerprint, face, iris and voice; a PIN or pattern is something you know, and a card or token is something you have.", 0)
M("x-c8-bio-benefit", 'C', 2, ['生物認證'], "與密碼相比，生物認證的好處是：",
  ["難以複製，而且用戶不用記住任何東西", "外洩後可以像密碼一樣輕易更改", "感應器損壞時仍可照常登入", "系統完全不需要儲存任何資料"],
  "生物特徵比密碼難以複製，也不用記憶；但它不能更改，需要感應器正常運作，系統亦要儲存特徵範本。",
  "Compared with passwords, a benefit of biometric authentication is that:",
  ["it is hard to copy and there is nothing to remember", "it can be changed as easily as a password if leaked", "it still works when the sensor is broken", "the system needs no stored data at all"],
  "Biometric features are harder to copy than passwords and need no memorising; but they cannot be changed, need a working sensor, and the system must store templates.", 0)
M("x-c8-bio-leak", 'C', 2, ['生物認證', '私隱'], "為甚麼指紋資料外洩比密碼外洩更嚴重？",
  ["指紋不能像密碼一樣更改", "指紋檔案較大，要較長時間刪除", "指紋可用來解密 HTTPS 流量", "指紋資料會透露你的準確位置"],
  "密碼外洩可以立即更改，但指紋終身不變，一旦被盜用便難以補救；所以生物特徵資料必須妥善保護。",
  "Why is a leak of fingerprint data more serious than a password leak?",
  ["A fingerprint cannot be changed like a password", "Fingerprint files are larger and slower to delete", "Fingerprints can decrypt HTTPS traffic", "Fingerprint data reveals your exact location"],
  "A leaked password can be changed at once, but a fingerprint lasts a lifetime, so misuse is hard to undo; biometric data must be well protected.", 0)
M("x-c8-token-use", 'C', 1, ['一次性密碼', '雙重認證'], "下圖的裝置每 60 秒顯示一個新的 6 位數字，登入系統時使用。這個數字的用途是：",
  ["與密碼一同輸入的一次性密碼", "一個永遠不變的固定 PIN 碼", "這部裝置本身的序號", "證明用戶不是機械人的驗證碼"],
  "保安編碼器產生有時限的一次性密碼，用戶要在用戶名稱和密碼以外再輸入它，作為「你擁有的」第二重認證。",
  "The device below shows a new 6-digit number every 60 seconds and is used when logging in. The number serves as:",
  ["a one-time password, typed in with the password", "a fixed PIN that never changes", "the device's own serial number", "a code that proves the user is a human, not a bot"],
  "A security token generates time-limited one-time passwords; the user enters one besides the username and password, as a second 'something you have' factor.", 0, fig=FIG_TOKEN)
YN("x-c8-token-later", 'C', 2, ['一次性密碼'], "有人拍下了下圖編碼器上的數字。他可以在一小時後用這個數字登入嗎？",
   "編碼器的數字只在短時間內有效，而且會不斷更換；就算被偷看，也很快失效，加上還需要密碼，所以大大減低風險。",
   "Someone takes a photo of the number on the token below. Can he use that number to log in an hour later?",
   "The token's number is valid only briefly and keeps changing, so a stolen one soon expires; a password is also still needed, which greatly cuts the risk.", False, fig=FIG_TOKEN)
M("x-c8-ssl-tls-do", 'C', 1, ['TLS'], "SSL / TLS 怎樣保護網頁通訊？",
  ["把瀏覽器與網頁伺服器之間的數據加密", "封鎖所有第三方曲奇", "掃描下載檔案有沒有病毒", "向網頁伺服器隱藏用戶的真實 IP 地址"],
  "SSL（安全套接層）和 TLS（傳輸層保安）是在網頁伺服器與瀏覽器之間加密數據的協定。",
  "How do SSL/TLS protect web communication?",
  ["By encrypting data between the browser and web server", "By blocking all third-party cookies", "By scanning downloaded files for viruses", "By hiding the user's real IP address from the web server"],
  "SSL (Secure Sockets Layer) and TLS (Transport Layer Security) are protocols that encrypt data between web servers and browsers.", 0)
M("x-c8-ssl-successor", 'C', 1, ['TLS'], "SSL 3.0 現已被視為不安全。哪一個協定取代了它，並提供更強的加密？",
  ["TLS", "SSH", "WPA2", "IPsec"],
  "TLS 是 SSL 的後繼者，支援更強的加密演算法。SSH 用於遠端登入，WPA2 用於 Wi-Fi，IPsec 在 IP 層加密。",
  "SSL 3.0 is now considered insecure. Which protocol replaced it, offering stronger encryption?",
  ["TLS", "SSH", "WPA2", "IPsec"],
  "TLS succeeded SSL and supports stronger encryption algorithms. SSH is for remote login, WPA2 for Wi-Fi and IPsec encrypts at the IP layer.", 0)
M("x-c8-https-risk", 'C', 1, ['TLS', 'HTTPS'], "使用 HTTPS 主要可以減低哪一種風險？",
  ["數據在傳送途中被偷看或篡改", "硬碟上已存在的惡意軟件", "用戶選用了太弱的密碼", "Wi-Fi 訊號太弱而斷線"],
  "HTTPS 以 TLS 加密傳輸，防止竊聽和篡改；它不能清除電腦內的惡意軟件，也不能改善弱密碼或訊號。",
  "Which risk does using HTTPS mainly reduce?",
  ["Data being read or altered in transit", "Malware already on your hard disk", "A user choosing a weak password", "A weak Wi-Fi signal dropping out"],
  "HTTPS encrypts the transfer with TLS, stopping eavesdropping and tampering; it cannot clean malware off your computer, fix weak passwords or boost a signal.", 0)

# ---------------------------------------------------------------- 8 long-question items
M("x-c8-pki", 'C', 2, ['PKI'], "公開密碼匙基建（PKI）最恰當的描述是：",
  ["由核證機關、數碼證書和密鑰對組成，令公鑰可信", "一條可以解開互聯網上所有加密數據的萬能密鑰", "一套用於公共網絡的防火牆標準", "列出公共 Wi-Fi 熱點及其密碼的清單"],
  "PKI 是管理數碼證書和公開密碼匙加密的框架，讓網上通訊雙方可以信任對方的公鑰，從而安全通訊。",
  "Public Key Infrastructure (PKI) is best described as:",
  ["CAs, certificates and key pairs that make public keys trustworthy", "One master key that can unlock all encrypted data on the Internet", "A firewall standard for public networks", "A list of public Wi-Fi hotspots and their passwords"],
  "PKI is a framework for managing digital certificates and public-key encryption, so parties online can trust each other's public keys and communicate securely.", 0)
M("x-c8-trust-cert", 'C', 2, ['數碼證書', 'PKI'], "為甚麼瀏覽器可以信任網站數碼證書內的公鑰？",
  ["證書有可信的核證機關的數碼簽署", "密鑰很長，所以一定是真的", "網站用的是 .com.hk 域名", "證書是從該網站經 HTTP 下載的"],
  "數碼證書由可信的 CA 簽署，把網站的身份與其公鑰綁定；瀏覽器用 CA 的公鑰核實簽署，便可信任證書內的公鑰。",
  "Why can a browser trust the public key inside a website's certificate?",
  ["The certificate is digitally signed by a trusted CA", "The key is very long, so it must be genuine", "The site uses a .com.hk domain name", "The certificate was downloaded from the site over HTTP"],
  "A digital certificate is signed by a trusted CA and binds the site's identity to its public key; the browser checks the signature with the CA's public key and can then trust the key inside.", 0)
M("x-c8-cert-not", 'C', 2, ['數碼證書'], "以下哪一項**不會**出現在數碼證書內？",
  ["擁有者的私鑰", "擁有者的公鑰", "核證機關的數碼簽署", "證書的有效期"],
  "數碼證書包含擁有者的身份資料、公鑰、有效期和 CA 的簽署；私鑰必須由擁有者保密，絕不會放進公開的證書。",
  "Which of these is **not** found in a digital certificate?",
  ["The owner's private key", "The owner's public key", "The CA's digital signature", "The validity period"],
  "A certificate holds the owner's identity, public key, validity period and the CA's signature; the private key stays secret with the owner and never goes into a public certificate.", 0)
M("x-c8-ca-before", 'C', 2, ['核證機關', 'PKI'], "核證機關（CA）為 `shop.example.hk` 簽發證書之前，必須先：",
  ["核實申請者確實擁有或控制該域名", "保存該網店私鑰的副本", "在自己的伺服器上加密網店的所有網頁", "為網店的伺服器分配 IP 地址"],
  "CA 的角色是核實證書申請者的身份，然後簽發和管理數碼證書；它不保存私鑰、不加密網頁，也不分配 IP 地址。",
  "Before issuing a certificate for `shop.example.hk`, a certificate authority (CA) must:",
  ["verify that the applicant really controls that domain", "keep a copy of the shop's private key", "encrypt all of the shop's web pages on its own servers", "assign the shop's server an IP address"],
  "A CA's role is to verify the applicant's identity, then issue and manage digital certificates; it does not hold private keys, encrypt pages or assign IP addresses.", 0)
M("x-c8-sign-steps", 'C', 3, ['數碼簽署', '雜湊'], "P 要傳送一則有數碼簽署的訊息給 Q。以下步驟的正確次序是：\n\n① Q 用 P 的公鑰解開簽署，並與自己計算的訊息雜湊值比較\n② P 計算訊息的雜湊值\n③ P 用自己的私鑰加密雜湊值，成為簽署\n④ P 把訊息連同簽署傳送給 Q",
  ["② → ③ → ④ → ①", "③ → ② → ④ → ①", "② → ④ → ③ → ①", "④ → ② → ③ → ①"],
  "先雜湊、再用私鑰加密雜湊值（簽署），附在訊息上送出；Q 用 P 的公鑰解開，若兩個雜湊值相同，便證明來自 P 且未被改動。",
  "P sends Q a digitally signed message. What is the correct order of the steps?\n\n① Q decrypts the signature with P's public key and compares it with her own hash of the message\n② P computes a hash of the message\n③ P encrypts the hash with P's private key to form the signature\n④ P sends the message with the signature attached",
  ["② → ③ → ④ → ①", "③ → ② → ④ → ①", "② → ④ → ③ → ①", "④ → ② → ③ → ①"],
  "Hash first, encrypt the hash with the private key (the signature), attach it and send; Q opens it with P's public key, and matching hashes prove it came from P unchanged.", 0)
M("x-c8-ai-detect", 'C', 2, ['人工智能', '網絡保安'], "人工智能（AI）怎樣加強偵測保安威脅的能力？",
  ["從大量數據學習正常模式，迅速標示異常活動", "取代密碼，令任何人都無法冒認登入", "把所有檔案加密，令威脅無法讀取", "封鎖所有來自海外 IP 地址的流量"],
  "AI 分析數據模式，比傳統方法更快找出潛在威脅，例如異常登入、釣魚郵件，並可自動回應。",
  "How does artificial intelligence (AI) strengthen threat detection?",
  ["It learns normal patterns and flags unusual activity fast", "It replaces passwords so that nobody can log in falsely", "It encrypts every file so that threats cannot read them", "It blocks all traffic that comes from overseas IP addresses"],
  "AI analyses data patterns to spot potential threats faster than traditional methods, e.g. unusual logins or phishing emails, and can respond automatically.", 0)
M("x-c8-anomaly", 'C', 2, ['人工智能', '網絡保安'], "一個職員帳戶平日都在早上 8 時於香港登入。某天它在凌晨 3 時從另一個國家登入，並下載了 5 GB 檔案，AI 系統立即發出警報。這種技術是：",
  ["異常偵測", "特徵碼掃描", "CAPTCHA 驗證", "封包過濾"],
  "異常偵測先學習正常行為，再找出偏離正常的活動；特徵碼掃描只能找出已知的惡意程式。其他 AI 應用包括偵測釣魚郵件和自動回應。",
  "A staff account always logs in from Hong Kong at about 8 am. One day it logs in from another country at 3 am and downloads 5 GB, and an AI system raises an alert at once. This technique is:",
  ["Anomaly detection", "Signature scanning", "A CAPTCHA check", "Packet filtering"],
  "Anomaly detection learns normal behaviour and flags activity that departs from it; signature scanning only finds known malware. Other AI uses include phishing detection and automated responses.", 0)
M("x-c8-ai-challenge", 'C', 2, ['人工智能', '網絡保安'], "以下哪一項是在保安系統中使用 AI 的真正挑戰？",
  ["需要大量數據和運算資源，並要持續重新訓練", "AI 完全無法處理網絡紀錄", "AI 只能偵測已有已知病毒特徵碼的威脅", "用戶在線時必須關閉 AI"],
  "威脅不斷演變，AI 要持續學習才能追上，需要大量資源，亦可能出現誤報；AI 的長處正是能找出沒有特徵碼的異常。",
  "Which is a real challenge of using AI in security systems?",
  ["It needs lots of data and computing power and constant retraining", "AI cannot process network logs at all", "AI can only detect threats that already have known virus signatures", "AI must be switched off whenever users are online"],
  "Threats keep changing, so AI must keep learning, which takes significant resources, and it can raise false alarms; its strength is spotting anomalies that have no signature.", 0)
YN("x-c8-zt-castle", 'C', 2, ['零信任'], "傳統「城堡與護城河」式的網絡保安會預設信任防火牆內的裝置；零信任則不論請求來自網絡內外，都要逐一核實。",
   "零信任假設威脅可在網絡內外，所以每個用戶或裝置每次存取資源都要嚴格核實，並持續監察。",
   "Traditional 'castle-and-moat' security trusts devices inside the firewall by default, whereas zero trust verifies every request, whether it comes from inside or outside the network.",
   "Zero trust assumes threats can be inside or outside the network, so every user or device is strictly verified on every access and monitored continuously.", True, tf=True)
M("x-c8-passwordless-adv", 'C', 2, ['無密碼認證'], "無密碼登入（例如通行密鑰 passkey）的優點是：",
  ["沒有可被猜中、重用或騙取的密碼", "即使遺失了手機和保安鎖匙也能登入", "完全不需要任何身份核實", "帳戶可以方便地與朋友共用"],
  "無密碼認證免去記憶和定期更改密碼的麻煩，並減少弱密碼或密碼被盜的風險；它仍要核實身份，通常要用你的裝置。",
  "An advantage of passwordless login (e.g. passkeys) is that:",
  ["there is no password to be guessed, reused or phished", "it works even if you have lost your phone and security key", "it removes the need for any identity check", "accounts can easily be shared with friends"],
  "Passwordless authentication saves remembering and changing passwords, and cuts the risk of weak or stolen passwords; it still checks identity, usually with your device.", 0)
YN("x-c8-passkey", 'C', 1, ['無密碼認證'], "用儲存在手機中的通行密鑰（passkey）登入，並以指紋解鎖確認，這是無密碼認證的例子嗎？",
   "通行密鑰、生物認證和實體保安鎖匙都可讓用戶不輸入密碼而登入，屬無密碼認證。",
   "Is logging in with a passkey stored on your phone, confirmed by unlocking with your fingerprint, an example of passwordless authentication?",
   "Passkeys, biometrics and physical security keys all let users sign in without typing a password, so they are passwordless authentication.", True)
M("x-c8-iot-sec", 'C', 1, ['物聯網', '網絡保安'], "以下哪一項最能提升家居智能攝錄機的保安？",
  ["定期更新韌體，並更改預設密碼", "保留出廠密碼，方便客服團隊登入", "停用更新，以免設定被改動", "連接到沒有密碼的訪客 Wi-Fi"],
  "物聯網裝置常因預設密碼和未修補的漏洞被入侵；定期更新韌體、安裝保安修補和改用強密碼最重要。",
  "Which best improves the security of a smart home camera?",
  ["Update its firmware and change the default password", "Keep the factory password so the support team can log in", "Disable updates so the settings never change", "Connect it to the guest Wi-Fi with no password"],
  "IoT devices are often hacked through default passwords and unpatched holes; regular firmware updates, security patches and a strong password matter most.", 0)
M("x-c8-blockchain-sec", 'C', 2, ['區塊鏈', '網絡保安'], "以下哪一項有助保持區塊鏈的安全？",
  ["使用強的加密雜湊和穩健的共識機制", "讓一位受信任的管理員修改任何舊區塊以更正錯誤", "把整條區塊鏈只存放在一部伺服器", "移除雜湊值，令區塊更細小"],
  "區塊鏈靠密碼學雜湊把區塊連接，並以共識機制決定哪些交易有效；集中存放或可隨意修改都會削弱它的安全。",
  "Which helps keep a blockchain secure?",
  ["Strong cryptographic hashing and a sound consensus mechanism", "Letting one trusted administrator edit any past block to fix errors", "Keeping the whole chain on a single server", "Removing hashes so that the blocks are smaller"],
  "A blockchain links blocks with cryptographic hashes and uses a consensus mechanism to agree on valid transactions; central storage or editable history would weaken it.", 0)


# ================================================================ Part C integrated exercise

# ---- figure: back panel of a small router (labels are standard English port names)
def fig_router():
    b = R(10, 26, 500, 116, fill=BOX2, rx=10)
    b += L(30, 46, 306, 46, color=GOLD) + L(30, 46, 30, 52, color=GOLD) + L(306, 46, 306, 52, color=GOLD)
    b += T(168, 40, 'LAN', bold=True, fill=GOLD)
    for i in range(5):
        x = 30 + i * 58
        b += R(x, 60, 44, 36, fill='#0a0c12', stroke=GOLD, rx=3) + R(x + 14, 88, 16, 8, fill=GOLD, stroke='none', rx=1)
        b += T(x + 22, 118, str(i + 1), size=13)
    b += R(330, 60, 44, 36, fill='#0a0c12', stroke=BLUE, rx=3, sw=2) + R(344, 88, 16, 8, fill=BLUE, stroke='none', rx=1)
    b += T(352, 40, 'WAN', bold=True, fill=BLUE)
    b += R(396, 71, 32, 14, fill='#0a0c12', rx=2) + T(412, 40, 'USB', size=13)
    b += C(468, 78, 13, fill='#0a0c12') + C(468, 78, 4, fill='currentColor', stroke='none') + T(468, 40, 'DC 12V', size=13)
    return svg(520, 156, b)


FIG_ROUTER = fig_router()


# ---- figure: a URL split into parts A, B and C
def fig_url():
    parts = [('http://', 'A', 80), ('www.harbourscience.org.hk', 'B', 248), ('/club/robotics.html', 'C', 196)]
    b, x = '', 10
    for s, k, w in parts:
        b += R(x, 18, w, 38, fill=BOX, rx=0) + T(x + w / 2, 43, s, size=15, mono=True)
        b += T(x + w / 2, 82, k, size=16, bold=True, fill=GOLD)
        x += w
    return svg(544, 96, b)


FIG_URL = fig_url()


# ---- figure: a page whose picture failed to load, with its alt text showing
def fig_broken(zh):
    head, alt = ('機械人學會', '2026 比賽隊伍合照') if zh else ('Robotics Club', 'Team photo, 2026 contest')
    b = browser(480, 230, 'www.harbourscience.org.hk/club/robotics.html')
    b += T(30, 64, head, anchor='start', size=16, bold=True)
    b += R(30, 80, 240, 124, fill=BOX, rx=2, dash=True)
    b += '<path d="M42 92 h16 v6 l-4 4 l4 4 v6 h-16 z" fill="none" stroke="%s" stroke-width="1.5"/>' % RED
    b += T(66, 106, alt, anchor='start', size=13)
    for i, y in enumerate((96, 112, 128, 160, 176)):
        b += L(290, y, 450 - (i % 2) * 40, y, color='#5a5f70', sw=4)
    return svg(480, 230, b)


# ---------------------------------------------------------------- integrated MCQ items
M("x-ci-nic", 'C', 1, ['網絡硬件'], "一部桌面電腦既沒有乙太網絡埠，也沒有 Wi-Fi。要先加裝甚麼，它才能加入學校的區域網絡？",
  ["網絡介面卡（NIC）", "把線路訊號轉換的數據機", "路由器", "網絡交換器"],
  "網絡介面卡（NIC）令電腦能經網絡通訊；路由器、交換器是網絡上的設備，數據機用於連接 ISP 線路，都不能代替電腦本身的網絡介面。",
  "A desktop PC has no Ethernet port and no Wi-Fi. What must be added before it can join the school LAN?",
  ["A network interface card (NIC)", "A modem to convert the line signal", "A router", "A network switch"],
  "A network interface card (NIC) lets a computer communicate over a network; routers and switches are devices on the network and a modem links to the ISP's line, so none replaces the PC's own network interface.", 0)
YN("x-ci-fibre-emi", 'C', 1, ['傳輸媒介'], "光纖會受附近電源線產生的電磁干擾影響嗎？",
   "光纖以光脈衝傳送數據，不受電磁干擾；雙絞線等銅線以電訊號傳送，較易受干擾。",
   "Is optical fibre affected by electromagnetic interference from nearby power cables?",
   "Fibre carries data as pulses of light, so electromagnetic interference does not affect it; copper cables such as twisted pair carry electrical signals and are more easily disturbed.", False)
MF("x-ci-routing", 'C', 1, ['網絡硬件'], "以下哪些裝置可以在不同網絡之間為數據包選擇路由？\n\n(1) 無線接入點\n(2) 路由器\n(3) 集線器",
   ["只有 (1)", "只有 (2)", "只有 (1) 和 (2)", "只有 (2) 和 (3)"],
   "只有路由器會按 IP 地址在不同網絡之間轉發數據包；接入點把無線裝置接入有線網絡，集線器只把數據轉發到所有埠。",
   "Which of these devices can route packets between different networks?\n\n(1) Wireless access point\n(2) Router\n(3) Hub",
   ["(1) only", "(2) only", "(1) and (2) only", "(2) and (3) only"],
   "Only a router forwards packets between networks by IP address; an access point joins wireless devices to a wired network, and a hub simply repeats data to every port.", 1)
M("x-ci-modem", 'C', 1, ['網絡硬件'], "數據機（modem）會「調變」訊號，意思是它：",
  ["把電腦的數碼數據轉成線路用的類比訊號", "為每個數據包選擇到達目的地的最佳路徑", "為每部裝置分配 IP 地址", "把無線裝置接入有線網絡"],
  "modem 是 modulator-demodulator：傳送時把數碼數據調變成類比訊號，接收時再解調還原。選路徑是路由器，分配 IP 是 DHCP，接駁無線裝置是接入點。",
  "A modem 'modulates' signals. This means it:",
  ["turns digital data into analogue signals for the line", "chooses the best route for each packet to its destination", "gives each device an IP address", "joins wireless devices to a wired network"],
  "Modem means modulator-demodulator: it turns digital data into analogue signals to send and back again to receive. Routing is a router's job, IP addresses come from DHCP, and an access point joins wireless devices.", 0)
M("x-ci-ipsec", 'C', 2, ['IPv6', '加密'], "哪一套保安協定在設計 IPv6 時已被納入，用於在 IP 層加密和核實數據？",
  ["IPsec", "TLS", "WPA3", "HTTPS"],
  "IPsec 在 IP 層提供加密和身份鑑定，IPv6 設計時已把它納入。TLS 保護應用層連線（如 HTTPS），WPA3 用於 Wi-Fi，HTTPS 是以 TLS 保護的網頁傳輸。",
  "Which security protocol suite was built into the design of IPv6 to encrypt and authenticate data at the IP layer?",
  ["IPsec", "TLS", "WPA3", "HTTPS"],
  "IPsec gives encryption and authentication at the IP layer and was designed into IPv6. TLS secures application connections (e.g. HTTPS), WPA3 is for Wi-Fi and HTTPS is web traffic protected by TLS.", 0)
YN("x-ci-resend-path", 'C', 2, ['數據包', 'TCP/IP'], "一個檔案的第 7 個數據包遺失後重新傳送。重傳的數據包必須沿原本的路徑傳送嗎？",
   "每個數據包都獨立路由，路由器按當時的網絡狀況選路，所以重傳的數據包可以走另一條路徑。",
   "Packet 7 of a file is lost and sent again. Must the resent packet follow exactly the same route as the original?",
   "Every packet is routed independently and routers choose paths by current network conditions, so a resent packet may take a different route.", False)
M("x-ci-icann", 'C', 2, ['域名'], "哪一個機構負責統籌全球互聯網的域名系統和頂級域名？",
  ["ICANN", "核證機關（CA）", "本地的 DNS 伺服器", "W3C"],
  "ICANN 統籌域名系統和頂級域名的分配。CA 簽發數碼證書；DNS 伺服器只負責把域名轉換成 IP 地址；W3C 制定網頁標準。",
  "Which organisation coordinates the Internet's domain name system and top-level domains worldwide?",
  ["ICANN", "A certificate authority (CA)", "The local DNS server", "W3C"],
  "ICANN coordinates the domain name system and top-level domains. A CA issues certificates; a DNS server only turns names into IP addresses; W3C sets web standards.", 0)
YN("x-ci-dns-path", 'C', 2, ['DNS', '路由器'], "瀏覽網站時，是由 DNS 伺服器決定你的數據包經哪條路徑穿越互聯網嗎？",
   "DNS 只把域名轉換成 IP 地址；數據包的路徑由沿途的路由器決定。",
   "When you visit a website, does the DNS server decide which path your packets take across the Internet?",
   "DNS only turns the domain name into an IP address; the routers along the way decide the packets' path.", False)
M("x-ci-crawler", 'C', 1, ['搜尋器'], "搜尋器用來自動瀏覽網頁、沿著連結前往其他網頁，以建立索引的程式稱為：",
  ["網頁爬蟲", "網頁瀏覽器", "網頁伺服器", "插件"],
  "網頁爬蟲（web crawler / spider）自動擷取互聯網上的資料，讓搜尋器建立索引。網頁瀏覽器雖然也開啟網頁，但要由用戶操作，不會自動建立索引。",
  "The program a search engine uses to visit pages automatically, following links to other pages to build its index, is a:",
  ["web crawler", "web browser", "web server", "plug-in"],
  "A web crawler (spider) automatically gathers information from the Internet so the search engine can build an index. A web browser also opens pages, but a person drives it and it builds no index.", 0)
YN("x-ci-search-diff", 'C', 1, ['搜尋器'], "兩位同學在兩個不同的搜尋器輸入相同的關鍵字，得到的搜尋結果不同，這是正常的嗎？",
   "每個搜尋器有自己的索引和排名方法，所以結果不同是正常的。",
   "Two students type the same keywords into two different search engines. Is it normal for their results to differ?",
   "Each search engine has its own index and ranking method, so different results are normal.", True)
M("x-ci-plugin-need", 'C', 1, ['瀏覽器', '插件'], "一位同學想瀏覽器在她選取任何文字時顯示字數。她應該安裝：",
  ["瀏覽器插件（擴充功能）", "編解碼器", "另一個搜尋器", "Word 之類的文書處理軟件"],
  "插件為瀏覽器加入新功能；編解碼器用於影音，搜尋器用於搜尋；文書處理軟件雖可數字，卻不能在瀏覽器內選取文字時運作。",
  "A student wants her browser to show a word count whenever she highlights text. She should install:",
  ["a browser plug-in (extension)", "a codec", "a different search engine", "a word-processing app such as Word"],
  "A plug-in adds new functions to the browser; a codec is for audio/video, a search engine finds pages, and a word processor counts words only in its own documents, not inside the browser.", 0)
M("x-ci-codec", 'C', 2, ['多媒體'], "一段影片無法播放，播放器顯示「缺少編解碼器」。編解碼器（codec）的用途是：",
  ["把影音數據編碼（壓縮）和解碼（解壓縮）", "加密影片，只讓付費訂戶觀看", "把影片分成小數據包從伺服器串流", "把影片解像度提升至配合螢幕"],
  "codec 是 coder-decoder，用來壓縮和解壓縮影音數據；沒有合適的 codec，播放器便無法解讀檔案。",
  "A video will not play and the player says a codec is missing. A codec is used to:",
  ["encode (compress) and decode (decompress) audio or video", "encrypt the video so that only paying subscribers can watch it", "stream the video from the server in small packets", "raise the video's resolution to match the screen"],
  "A codec (coder-decoder) compresses and decompresses audio and video data; without the right codec the player cannot interpret the file.", 0)
YN("x-ci-link-pdf", 'C', 1, ['超連結'], "超連結可以指向同一部網頁伺服器上的 PDF 檔案嗎？例如 `<a href=\"docs/rules.pdf\">`。",
   "超連結不只可連到網頁，也可連到同一伺服器或其他伺服器上的圖像、PDF、影片等檔案。",
   "Can a hyperlink point to a PDF file stored on the same web server, for example `<a href=\"docs/rules.pdf\">`?",
   "A hyperlink can point not only to pages but to images, PDFs, videos and other files, on the same server or another one.", True)
M("x-ci-sitemap", 'C', 1, ['導航'], "網站地圖（site map）的主要用途是：",
  ["概覽網站所有網頁及其組織方式", "顯示網頁伺服器所在的國家", "列出網站上所有圖像和影片檔案", "記錄每位訪客已開啟過哪些網頁"],
  "網站地圖列出網站的網頁和層次結構，幫助訪客和搜尋器了解整個網站。記錄訪客看過的網頁是瀏覽紀錄或曲奇的功能。",
  "The main purpose of a site map is to:",
  ["give an overview of all pages and how they are organised", "show the country where the web server is located", "list every image and video file on the site", "keep a record of which pages each visitor has already opened"],
  "A site map lists the site's pages and hierarchy so visitors and search engines can understand the whole site. Remembering visited pages is the job of history or cookies.", 0)
M("x-ci-low-vision", 'C', 1, ['無障礙網頁'], "以下哪一項最能幫助視力較弱的用戶？",
  ["文字可放大而版面不會錯亂", "影片自動開始播放，並且開啟聲音", "標題做成文字圖片", "白底配淺灰色文字，看起來更簡潔"],
  "可放大的真實文字讓視力弱的人看清楚，讀屏軟件亦能讀出；文字圖片無法放大或被讀出，淺灰字對比不足。",
  "Which feature helps a user with low vision the most?",
  ["Text that can be zoomed without breaking the layout", "Videos that start playing automatically with the sound on", "Headings saved as pictures of styled text", "Light grey text on white for a clean look"],
  "Real text that can be enlarged lets people with low vision read it, and screen readers can read it out; pictures of text cannot be zoomed or read, and light grey text lacks contrast.", 0)
YN("x-ci-cookie-encrypt", 'C', 2, ['曲奇', '加密'], "網站的曲奇本身會把瀏覽器與伺服器之間傳送的數據加密嗎？",
   "曲奇只是儲存在瀏覽器的小型文字檔；加密傳輸要靠 TLS（HTTPS）、SFTP、IPsec 等協定。",
   "Does a website's cookie by itself encrypt the data sent between the browser and the server?",
   "A cookie is just a small text file kept by the browser; encrypting traffic needs protocols such as TLS (HTTPS), SFTP or IPsec.", False)
YN("x-ci-leased-secure", 'C', 2, ['網絡連接'], "一般而言，專線（leased line）比公共 Wi-Fi 更安全，因為它是不與其他用戶共用的專用線路嗎？",
   "專線是兩點之間的專用連接，不與他人共用，較難被竊聽；公共 Wi-Fi、寬頻和流動數據都與其他用戶共用網絡。",
   "Is a leased line generally more secure than public Wi-Fi because it is a dedicated link not shared with other users?",
   "A leased line is a dedicated point-to-point link shared with no one, so it is harder to eavesdrop on; public Wi-Fi, broadband and mobile data all share the network with other users.", True)
M("x-ci-sms-link", 'C', 1, ['仿冒詐騙'], "你收到短訊：「你的包裹被扣留，請按此連結繳付 $12 手續費。」最恰當的做法是：",
  ["不要按連結，改用速遞公司官方應用程式查證", "先按一次連結，查看它是否真的", "回覆「STOP」讓對方刪除你的號碼", "重新開機，令連結失效"],
  "可疑短訊連結常帶你到仿冒網站騙取信用卡資料；應經官方渠道查證並舉報。回覆會證實號碼有效，重新開機無補於事。",
  "You get an SMS: 'Your parcel is on hold. Pay a $12 handling fee at this link.' What is the best action?",
  ["Don't click; check with the courier's official app", "Click the link once, just to check whether it is genuine", "Reply STOP so the sender removes your number", "Restart the phone so the link stops working"],
  "Links in suspicious SMS often lead to fake sites that steal card details; check through official channels and report it. Replying confirms your number is live, and restarting does nothing.", 0)
M("x-ci-nonrep-tech", 'C', 2, ['數碼簽署'], "哪一項技術提供不可否認性，令發送者不能否認曾發出某則訊息？",
  ["數碼簽署", "防火牆", "對稱式加密", "CAPTCHA"],
  "數碼簽署只有發送者的私鑰才能製作，所以能證明訊息由他發出。對稱式加密雙方共用同一條密鑰，無法證明是哪一方發出的。",
  "Which technology provides non-repudiation, so a sender cannot deny having sent a message?",
  ["Digital signature", "Firewall", "Symmetric encryption", "CAPTCHA"],
  "Only the sender's private key can create a digital signature, so it proves who sent the message. With symmetric encryption both sides share one key, so it cannot prove which side sent it.", 0)
YN("x-ci-ca-ip", 'C', 1, ['核證機關'], "核證機關（CA）負責為網絡上的裝置分配 IP 地址嗎？",
   "CA 簽發和管理數碼證書，用於安全通訊；分配 IP 地址是 DHCP 伺服器的工作。",
   "Does a certificate authority (CA) assign IP addresses to devices on a network?",
   "A CA issues and manages digital certificates for secure communication; assigning IP addresses is a DHCP server's job.", False)

# ---------------------------------------------------------------- integrated short-question items
M("x-ci-wireless-procon", 'C', 2, ['無線網絡'], "與有線網絡相比，以下哪一組正確指出無線網絡的一個優點和一個缺點？",
  ["優點：可隨意移動；缺點：較易受干擾及保安風險較高", "優點：速度更快更穩定；缺點：不能移動", "優點：外人較難竊聽；缺點：要鋪設更多電纜", "優點：完全不受干擾；缺點：覆蓋範圍較短"],
  "無線網絡讓裝置自由移動，但訊號易受牆壁和其他電器干擾，而且在空氣中傳送，較易被截取。",
  "Compared with a wired network, which pair correctly gives one advantage and one disadvantage of a wireless network?",
  ["Pro: mobility; con: more interference and security risk", "Pro: faster, steadier speed; con: no mobility", "Pro: harder for outsiders to eavesdrop; con: more cables to lay", "Pro: no interference at all; con: shorter range"],
  "Wireless lets devices move freely, but signals suffer interference from walls and appliances, and travelling through the air they are easier to intercept.", 0)
YN("x-ci-mobile-data", 'C', 1, ['流動網絡'], "附近沒有任何 Wi-Fi 時，手機仍可經流動網絡商的 4G / 5G 數據服務上網嗎？",
   "除 Wi-Fi 外，手機可用流動數據直接連接互聯網，或分享熱點給其他裝置。",
   "With no Wi-Fi nearby, can a phone still go online through a mobile operator's 4G/5G data service?",
   "Besides Wi-Fi, a phone can reach the Internet directly with mobile data, and can even share it as a hotspot.", True)
F("x-ci-sim", 'C', 1, ['流動網絡'], "要使用流動網絡商的數據服務，手機需要該網絡商提供的____卡（或 eSIM）。",
  "SIM 卡（用戶識別模組）識別用戶，讓手機登記到流動網絡；eSIM 是內置的電子版本。",
  "To use a mobile operator's data service, a phone needs a ____ card (or an eSIM) from that operator.",
  "The SIM (subscriber identity module) identifies the subscriber so the phone can register on the mobile network; an eSIM is a built-in electronic version.",
  ['sim', 'sim card', 'esim', 'sim卡', 'sim 卡'])
M("x-ci-tcp-resend", 'C', 2, ['TCP/IP'], "一個檔案傳到後缺少了一個數據包。哪一個協定會發現這個問題，並要求重傳該數據包？",
  ["TCP", "IP", "DNS", "DHCP"],
  "TCP 負責可靠傳輸：為數據包編號、檢查錯誤、要求重傳和重新排序；IP 負責定址和路由。",
  "A file arrives with one packet missing. Which protocol notices and asks for that packet to be sent again?",
  ["TCP", "IP", "DNS", "DHCP"],
  "TCP handles reliable delivery: numbering packets, checking errors, requesting resends and reordering; IP handles addressing and routing.", 0)
M("x-ci-ip-role", 'C', 2, ['TCP/IP'], "在 TCP/IP 中，以下哪一項是 IP（而不是 TCP）負責的工作？",
  ["為數據包加上地址，並在網絡之間路由", "把到達的數據包重新排回正確次序", "要求對方重傳遺失的數據包", "檢查每個數據包有沒有錯誤並確認已收到"],
  "IP 負責定址和路由，把數據包由一個網絡送到另一個網絡；排序、檢錯和重傳都是 TCP 的工作。",
  "In TCP/IP, which job belongs to IP rather than TCP?",
  ["Addressing packets and routing them between networks", "Putting arriving packets back into the right order", "Asking the sender to resend lost packets", "Checking each packet for errors and confirming it arrived"],
  "IP handles addressing and routing, moving packets from one network to the next; ordering, error checking and resending are TCP's jobs.", 0)
M("x-ci-ipv6-adv", 'C', 1, ['IPv6'], "以下哪一項是 IPv6 相對於 IPv4 的優點？",
  ["位址空間大得多", "地址較短，較易輸入", "不再需要路由器", "不再需要 DNS"],
  "IPv6 地址有 128 位元，位址空間遠大於 32 位元的 IPv4；它亦支援 IPsec 和流量優先次序。IPv6 地址反而較長，仍需路由器和 DNS。",
  "Which is an advantage of IPv6 over IPv4?",
  ["A much larger address space", "Shorter addresses that are easier to type", "Routers are no longer needed", "DNS is no longer needed"],
  "IPv6 addresses have 128 bits, giving a far larger address space than 32-bit IPv4; it also supports IPsec and traffic prioritisation. IPv6 addresses are actually longer, and routers and DNS are still needed.", 0)
M("x-ci-ipv4-still", 'C', 2, ['IPv6'], "IPv6 有明顯優點，但很多裝置仍然使用 IPv4。原因是：",
  ["舊裝置只支援 IPv4，轉換需要時間和金錢", "IPv4 其實比 IPv6 提供更多地址", "IPv6 數據包不能傳送一般網頁（HTTP 或 HTTPS）流量", "IPv4 內置的保安比 IPv6 更強"],
  "IPv4 已被廣泛使用，大量現有設備和系統只支援它，全面轉換涉及成本和技術複雜性。",
  "IPv6 has clear advantages, yet many devices still use IPv4. Why?",
  ["Old devices only support IPv4, and changing costs money", "IPv4 actually offers more addresses than IPv6 does", "IPv6 packets cannot carry ordinary web (HTTP or HTTPS) traffic", "IPv4 has stronger built-in security than IPv6"],
  "IPv4 is widely adopted and much existing equipment supports only it, so a full switch involves cost and technical complexity.", 0)
M("x-ci-plugin-example", 'C', 1, ['瀏覽器', '插件'], "以下哪一項是瀏覽器插件的例子？",
  ["自動填寫登入資料的密碼管理擴充功能", "HTTPS 協定", "瀏覽器的瀏覽紀錄清單", "購物網站留下的曲奇"],
  "插件（擴充功能）是加裝到瀏覽器、提供額外功能的小程式；HTTPS 是協定，瀏覽紀錄和曲奇是瀏覽器儲存的資料。",
  "Which is an example of a browser plug-in?",
  ["A password-manager extension that fills in logins", "The HTTPS protocol", "The browser's history list", "A cookie left by a shopping site"],
  "A plug-in (extension) is a small add-on program that gives the browser extra functions; HTTPS is a protocol, while history and cookies are data the browser stores.", 0)
M("x-ci-private-when", 'C', 1, ['私密瀏覽'], "你借用朋友的手提電腦查看自己的電郵。哪一項瀏覽器功能可避免在電腦上留下你的瀏覽紀錄和登入曲奇？",
  ["私密（無痕）瀏覽模式", "瀏覽器插件", "瀏覽器快取", "自動填寫"],
  "私密瀏覽模式結束後不保留瀏覽紀錄和曲奇；快取和自動填寫反而會把資料留在電腦上。",
  "You borrow a friend's laptop to check your email. Which browser feature avoids leaving your history and login cookies on it?",
  ["Private (incognito) browsing mode", "A browser plug-in", "The browser cache", "Autofill"],
  "Private browsing keeps no history or cookies after the session; the cache and autofill would actually leave data on the laptop.", 0)
M("x-ci-cart-cookie", 'C', 1, ['曲奇'], "你把貨品加入網上購物車，關閉分頁後再回來，貨品仍在購物車內。最可能是甚麼記住了它們？",
  ["曲奇", "編解碼器", "插件", "DNS 快取"],
  "曲奇幫助網站記住你的瀏覽資料，例如購物車、偏好和登入狀態。",
  "You add items to an online shopping cart, close the tab and come back later: the items are still there. What most likely remembered them?",
  ["A cookie", "A codec", "A plug-in", "The DNS cache"],
  "Cookies help websites remember details of your visit, such as the cart, preferences and login state.", 0)
YN("x-ci-padlock", 'C', 1, ['TLS', 'HTTPS'], "瀏覽器在 `https://` 網址旁顯示鎖頭圖示時，表示連線受 TLS 保護嗎？",
   "HTTPS 以 TLS 在瀏覽器與網頁伺服器之間建立加密通訊，鎖頭表示連線已加密，而且伺服器證書有效。",
   "When the browser shows a padlock beside an `https://` address, is the connection protected by TLS?",
   "HTTPS uses TLS to set up encrypted communication between browser and web server; the padlock shows the link is encrypted and the server's certificate is valid.", True)
MF("x-ci-ransom-spread", 'C', 1, ['勒索軟件'], "以下哪些是勒索軟件常見的傳播途徑？\n\n(1) 夾帶受感染附件的釣魚電郵\n(2) 從不明網站下載的破解軟件\n(3) 新聞網站留下的曲奇",
   ["只有 (1)", "只有 (1) 和 (2)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
   "勒索軟件多經釣魚電郵和惡意下載傳播；曲奇只是文字檔，不能執行程式。",
   "Which are common ways ransomware spreads?\n\n(1) Phishing emails with infected attachments\n(2) Cracked software downloaded from unknown sites\n(3) A cookie left by a news site",
   ["(1) only", "(1) and (2) only", "(2) and (3) only", "(1), (2) and (3)"],
   "Ransomware mostly arrives through phishing emails and malicious downloads; a cookie is just a text file and cannot run code.", 1)
YN("x-ci-downtime", 'C', 2, ['勒索軟件'], "即使公司拒絕付贖金，勒索軟件攻擊仍會令它蒙受金錢損失嗎？例如停工和復原工作的成本。",
   "系統停頓期間無法營業，還要花人力和金錢清除惡意軟件、還原備份，所以不付贖金也會有損失。",
   "Even if a company refuses to pay the ransom, can a ransomware attack still cost it money, for example through downtime and recovery work?",
   "While systems are down the business cannot operate, and removing malware and restoring backups costs staff time and money, so there is a loss even without paying.", True)
M("x-ci-not-know", 'C', 1, ['身份鑑定'], "以下哪一種身份鑑定方法**不是**基於「你知道的東西」？",
  ["顯示變動號碼的保安編碼器", "PIN 碼", "密碼", "保安問題的答案"],
  "PIN、密碼和保安問題都是「你知道的」；保安編碼器是「你擁有的」，生物認證則是「你本身的」。",
  "Which authentication method is **not** based on 'something you know'?",
  ["A token showing a changing code", "A PIN", "A password", "The answer to a security question"],
  "A PIN, password and security answer are all 'something you know'; a security token is 'something you have', and biometrics are 'something you are'.", 0)
YN("x-ci-authz-deny", 'C', 2, ['授權'], "授權可以拒絕一個已通過身份鑑定的用戶存取某些資源嗎？例如學生正確登入後，仍不能開啟教師資料夾。",
   "身份鑑定確認你是誰；授權再按角色和權限決定批准或拒絕存取，所以已登入的用戶也可能被拒。",
   "Can authorisation deny an already-authenticated user access to some resources, e.g. a student who logs in correctly but still cannot open the teachers' folder?",
   "Authentication confirms who you are; authorisation then grants or denies access by role and permission, so a logged-in user can still be refused.", True)
M("x-ci-vpn-home", 'C', 2, ['VPN'], "一位老師在家經 VPN 連接學校的內聯網系統。VPN 怎樣保護這條連線？",
  ["把她的電腦與學校網絡之間的流量加密", "每次連線前先掃描她的電腦有沒有病毒和惡意軟件", "大幅提升她家中寬頻的速度", "讓她可以略過學校系統的登入頁"],
  "VPN 在用戶與機構網絡之間建立加密通道，令途中的數據即使被截取也無法閱讀；它不防毒、不加速，也不代替登入。",
  "A teacher at home connects to the school's intranet system through a VPN. How does the VPN protect the connection?",
  ["It encrypts the traffic between her PC and the school network", "It scans her computer for viruses and malware before every connection", "It greatly speeds up her home broadband", "It lets her skip the school system's login page"],
  "A VPN builds an encrypted tunnel between the user and the organisation's network, so intercepted data cannot be read; it does not scan for viruses, speed things up or replace logging in.", 0)

# ---------------------------------------------------------------- integrated long-question items
YN("x-ci-internet-wan", 'C', 1, ['網絡類型'], "互聯網本身是廣域網絡（WAN）的一個例子嗎？",
   "LAN 連接小範圍內的裝置（例如一間學校），WAN 覆蓋廣大的地理範圍；互聯網是世界上最大的 WAN。",
   "Is the Internet itself an example of a wide area network (WAN)?",
   "A LAN links devices in a small area (such as a school) and a WAN covers a large geographic area; the Internet is the largest WAN of all.", True)
F("x-ci-router-ports", 'C', 1, ['網絡硬件'], "下圖是一部路由器的背面。若不加裝其他裝置，最多可以有多少部電腦同時用網線連接這部路由器？",
  "LAN 埠共 5 個，每個接一部電腦；WAN 埠用來連接互聯網（ISP），不是接電腦的。",
  "The figure shows the back of a router. With no other devices added, at most how many computers can be connected to it by cable at the same time?",
  "There are 5 LAN ports, one computer each; the WAN port connects to the Internet (ISP), not to a computer.", ['5'], fig=FIG_ROUTER)
M("x-ci-no-wan", 'C', 2, ['網絡硬件'], "下圖路由器的 WAN 埠沒有接上任何線路。會出現甚麼情況？",
  ["接在 LAN 埠的電腦仍可互相通訊，但不能上互聯網", "所有裝置完全無法互相通訊", "電腦會改經 LAN 埠連接互聯網", "路由器會自動改用 Wi-Fi 上網"],
  "LAN 埠之間的區域網絡仍正常運作；但 WAN 埠是通往 ISP 和互聯網的唯一出口，沒有接線便無法上網。",
  "Nothing is plugged into the WAN port of the router below. What happens?",
  ["Wired PCs can still talk to each other but cannot reach the Internet", "No device can communicate with any other", "The PCs reach the Internet through the LAN ports instead", "The router switches to Wi-Fi for Internet access"],
  "The LAN between the LAN ports still works; but the WAN port is the only way out to the ISP and the Internet, so with nothing plugged in there is no Internet access.", 0, fig=FIG_ROUTER)
M("x-ci-ap-plug", 'C', 2, ['網絡硬件', '無線網絡'], "要讓 10 部手機經 Wi-Fi 上網，加裝了一部無線接入點。接入點的網線應插在下圖路由器的哪一個埠？",
  ["其中一個 LAN 埠", "WAN 埠", "USB 埠", "DC 12V 電源插座"],
  "接入點以網線接到路由器的 LAN 埠，手機經 Wi-Fi 連接接入點；路由器的 WAN 埠則連接互聯網。",
  "To let 10 phones go online by Wi-Fi, a wireless access point is added. Into which port of the router below should the access point's network cable go?",
  ["One of the LAN ports", "The WAN port", "The USB port", "The DC 12V power socket"],
  "The access point is cabled to a LAN port of the router and the phones join the access point by Wi-Fi; the router's WAN port connects to the Internet.", 0, fig=FIG_ROUTER)
M("x-ci-ap-transit", 'C', 2, ['無線網絡保安'], "以下哪一項接入點設定可以保護在空氣中傳送的**數據內容**？",
  ["開啟 WPA3 加密", "隱藏 SSID", "MAC 地址過濾", "提高發射功率"],
  "只有加密才保護數據內容；隱藏 SSID 和 MAC 過濾只是限制誰能連接，數據本身仍未加密。",
  "Which access-point setting protects the **content** of data while it travels through the air?",
  ["Turning on WPA3 encryption", "Hiding the SSID", "MAC address filtering", "Raising the transmit power"],
  "Only encryption protects the data itself; hiding the SSID and MAC filtering just limit who can connect, while the data stays unencrypted.", 0)
F("x-ci-router-ips", 'C', 2, ['網絡硬件', 'IP 地址'], "一部路由器把學校的區域網絡連接到 ISP。路由器本身最少要設定多少個 IP 地址？",
  "路由器連接兩個網絡，每個介面需要一個 IP 地址：LAN 一個、WAN 一個，共 2 個。",
  "A router joins a school LAN to the ISP. At least how many IP addresses must be configured on the router itself?",
  "A router joins two networks and each interface needs its own IP address: one on the LAN side and one on the WAN side, so 2.", ['2'])
M("x-ci-routing-table", 'C', 2, ['路由器'], "除了 IP 地址外，路由器還需要甚麼設定，才知道把數據包轉發到哪裏？",
  ["路由表（例如指向 ISP 的預設路由）", "所有網站伺服器的 MAC 地址", "每個網站的 DNS 紀錄副本", "附近所有 Wi-Fi 網絡的 SSID"],
  "路由器按路由表決定數據包的下一站；不在表內的目的地一般經預設路由送往 ISP。",
  "Besides IP addresses, what does a router need configured so it knows where to forward packets?",
  ["A routing table (e.g. a default route to the ISP)", "The MAC address of every website's server", "A copy of every website's DNS record", "The SSIDs of all nearby Wi-Fi networks"],
  "A router uses its routing table to choose each packet's next hop; destinations not listed usually go to the ISP via the default route.", 0)
YN("x-ci-router-fw", 'C', 1, ['防火牆'], "家用路由器內置的防火牆可以阻擋從互聯網而來、不需要的連入連線嗎？",
   "防火牆監察和控制進出的網絡流量，保護網絡免受未經授權存取和網絡威脅。",
   "Can the firewall built into a home router block unwanted incoming connections from the Internet?",
   "A firewall monitors and controls incoming and outgoing traffic, protecting the network from unauthorised access and cyber threats.", True)
M("x-ci-url-a", 'C', 1, ['URL'], "下圖 URL 中，A 部分告訴瀏覽器甚麼？",
  ["使用哪一個協定：HTTP", "網頁伺服器的名稱", "網頁放在哪一個資料夾", "網頁所用的語言"],
  "A 是協定（scheme），表示用超文本傳輸協定（HTTP）傳送網頁；B 是域名，C 是伺服器上的資料夾和檔案。",
  "In the URL below, what does part A tell the browser?",
  ["Which protocol to use: HTTP", "The name of the web server", "Which folder holds the page", "The language of the page"],
  "A is the protocol (scheme): hypertext transfer protocol (HTTP) is used to fetch the page; B is the domain name and C is the folder and file on the server.", 0, fig=FIG_URL)
M("x-ci-url-c", 'C', 1, ['URL'], "下圖 URL 中，C 部分代表甚麼？",
  ["網頁伺服器上的資料夾和檔案", "傳送網頁的協定", "伺服器的域名", "伺服器的埠號"],
  "C（`/club/robotics.html`）是路徑：`club` 資料夾內的 `robotics.html` 檔案。",
  "In the URL below, what does part C represent?",
  ["The folder and file on the web server", "The protocol used to fetch the page", "The server's domain name", "The server's port number"],
  "C (`/club/robotics.html`) is the path: the file `robotics.html` inside the folder `club`.", 0, fig=FIG_URL)
F("x-ci-url-b", 'C', 1, ['URL', '域名'], "下圖 URL 中，哪一部分（A、B 或 C）是域名？只寫一個字母。",
  "B（`www.harbourscience.org.hk`）是域名；A 是協定，C 是伺服器上的資料夾和檔案。",
  "In the URL below, which part (A, B or C) is the domain name? Give one letter only.",
  "B (`www.harbourscience.org.hk`) is the domain name; A is the protocol and C is the folder and file on the server.", ['B', 'b'], fig=FIG_URL)
YN("x-ci-url-dns", 'C', 2, ['DNS', 'URL'], "瀏覽器從未瀏覽過這個網站。輸入下圖的 URL 後，會用到 DNS 伺服器嗎？",
   "瀏覽器要先經 DNS 把域名（B 部分）轉換成 IP 地址，請求才能經互聯網送到伺服器。",
   "The browser has never visited this site. When the URL below is entered, will a DNS server be used?",
   "The browser must first use DNS to turn the domain name (part B) into an IP address before the request can be routed to the server.", True, fig=FIG_URL)
YN("x-ci-url-tls", 'C', 2, ['TLS', 'URL'], "輸入下圖的 URL 時，這個請求會受 TLS 加密保護嗎？",
   "URL 以 `http` 而不是 `https` 開頭，所以連線沒有 SSL / TLS 加密。",
   "When the URL below is entered, is the request protected by TLS encryption?",
   "The URL starts with `http`, not `https`, so the connection is not encrypted with SSL/TLS.", False, fig=FIG_URL)
M("x-ci-default-page", 'C', 2, ['URL', '網頁伺服器'], "URL 只寫到資料夾，例如 `http://www.harbourscience.org.hk/club/`，伺服器通常會傳回：",
  ["該資料夾的預設網頁，例如 index.html", "伺服器上所有檔案的清單", "錯誤網頁，因為 URL 完全沒有寫檔案名稱", "網站的 DNS 紀錄"],
  "網頁伺服器可設定預設網頁（例如 index.html）；URL 沒有寫檔案名稱時，便傳回該預設網頁。",
  "When a URL ends at a folder, such as `http://www.harbourscience.org.hk/club/`, the server usually sends:",
  ["that folder's default page, e.g. index.html", "a list of every file on the server", "an error page, because the URL names no file at all", "the site's DNS record"],
  "A web server can be set up with a default page (e.g. index.html), which it returns when the URL names no file.", 0)
F("x-ci-url-ip", 'C', 2, ['URL', 'IP 地址'], "下圖網站的伺服器 IP 地址是 `203.0.113.25`。把 URL 改寫成以 IP 地址開啟同一網頁。",
  "把域名（B 部分）換成 IP 地址，其餘不變：`http://203.0.113.25/club/robotics.html`。",
  "The web server in the figure has the IP address `203.0.113.25`. Rewrite the URL so it opens the same page using the IP address.",
  "Replace the domain name (part B) with the IP address and keep the rest: `http://203.0.113.25/club/robotics.html`.",
  ['http://203.0.113.25/club/robotics.html', '203.0.113.25/club/robotics.html'], fig=FIG_URL)
M("x-ci-why-names", 'C', 1, ['域名'], "為甚麼人們通常用域名而不是 IP 地址瀏覽網站？",
  ["域名較易記憶和閱讀", "域名令數據包更快傳送到伺服器", "IP 地址必須保密", "域名會為連線加密"],
  "域名是給人看的名稱，比一串數字容易記；實際傳送時仍要經 DNS 換成 IP 地址，所以不會更快。",
  "Why do people normally use a domain name instead of the server's IP address?",
  ["Names are easier to remember and read", "Names make the packets travel to the server faster", "IP addresses must be kept secret", "Names encrypt the connection"],
  "A domain name is meant for people and is easier to remember than a string of numbers; it still has to be turned into an IP address by DNS, so it is not faster.", 0)
YN("x-ci-ip-skip-dns", 'C', 2, ['DNS', 'IP 地址'], "在瀏覽器直接輸入伺服器的 IP 地址，可以省去 DNS 查詢的步驟嗎？",
   "已有 IP 地址便不用查詢 DNS，連線可稍快一點，而且 DNS 故障時仍可連接。",
   "Does typing a server's IP address straight into the browser skip the DNS lookup step?",
   "With the IP address already known no DNS lookup is needed, so connecting can be slightly faster and still works if DNS is down.", True)
M("x-ci-broken-img", 'C', 2, ['HTML', '圖像'], "下圖網頁中的相片無法顯示。以下哪一項可能是原因？",
  ["`src` 的路徑或檔名有誤，或存放圖像的伺服器停機", "網頁是經 HTTPS 而不是 HTTP 載入", "`alt` 文字比圖像的闊度還要長", "圖像是 PNG 格式，部分瀏覽器會封鎖"],
  "圖像連結錯誤（例如大小寫不同、路徑錯）或圖像伺服器停機都會令圖像無法載入；HTTPS、alt 長度和 PNG 格式都不是原因。",
  "The photo on the page below failed to display. Which could be the cause?",
  ["The `src` path is wrong or the image server is down", "The page was loaded over HTTPS instead of HTTP", "The `alt` text is longer than the image is wide", "The file is a PNG, which some browsers block"],
  "A wrong image link (e.g. different letter case or a bad path) or a server that is down stops the image loading; HTTPS, alt length and the PNG format are not causes.", 0,
  zf=fig_broken(True), ef=fig_broken(False))
M("x-ci-alt-source", 'C', 1, ['HTML', '圖像'], "下圖相片無法載入，原位置卻顯示了一行描述文字。這行文字來自 `<img>` 標籤的哪一個屬性？",
  ["`alt`", "`src`", "`title`", "`width`"],
  "圖像載入失敗時，瀏覽器在原位置顯示 `alt` 替代文字，讓用戶知道那裏本來是甚麼。",
  "The photo below failed to load, yet a line of description appears in its place. Which attribute of the `<img>` tag did that text come from?",
  ["`alt`", "`src`", "`title`", "`width`"],
  "When an image fails to load, the browser shows its `alt` text in its place so users know what should be there.", 0,
  zf=fig_broken(True), ef=fig_broken(False))
M("x-ci-stream-why", 'C', 1, ['串流'], "一間公司推出智能澆花套裝，並以串流方式播放教學影片，而不是只提供下載。原因是：",
  ["觀眾不用等整個檔案傳完便可開始觀看", "串流比下載使用較少總數據量", "串流的影片解像度一定較高", "串流影片完全無法被觀眾錄製、儲存或複製"],
  "串流讓用戶邊下載邊播放，減少等候時間，也不用在裝置上儲存整個檔案。",
  "A company launches a smart plant-watering kit and streams its tutorial videos instead of only offering downloads. Why?",
  ["Viewers can start watching before the whole file arrives", "Streaming uses less total data than downloading", "Streaming always gives a higher picture resolution", "Streamed videos cannot be recorded, saved or copied by viewers"],
  "Streaming lets users watch while the data arrives, cutting waiting time, and the whole file need not be stored on the device.", 0)
YN("x-ci-pdf-not-stream", 'C', 2, ['串流'], "一份 2 MB 的 PDF 價目表通常會整份下載而不是串流，因為它檔案細小，而且要整份閱讀嗎？",
   "串流適合需要邊傳邊播的大型影音檔案；細小的文件很快便能整份下載，沒有串流的必要。",
   "Is a 2 MB PDF price list usually downloaded in full rather than streamed, because it is small and is read as a whole?",
   "Streaming suits large audio/video that plays while it arrives; a small document downloads in full quickly, so there is no need to stream it.", True)
F("x-ci-download-time", 'C', 2, ['數據傳輸', '計算'], "套裝的 PDF 說明書有 45 MB。家中寬頻的下載速度是 90 Mbps，上載速度是 30 Mbps。最短需要多少**秒**才能下載說明書？（取 1 MB = 8 Mb，不計其他額外負荷）",
  "下載只看下載速度：45 × 8 = 360 Mb，360 ÷ 90 = 4 秒。上載速度與下載無關。",
  "The kit's PDF manual is 45 MB. A home broadband line downloads at 90 Mbps and uploads at 30 Mbps. What is the shortest time, in **seconds**, to download the manual? (Take 1 MB = 8 Mb and ignore overheads.)",
  "Only the download speed matters: 45 × 8 = 360 Mb, and 360 ÷ 90 = 4 seconds. The upload speed plays no part.", ['4', '4s', '4秒'])
M("x-ci-actual-longer", 'C', 2, ['數據傳輸'], "實際下載時間比計算結果長得多。以下哪一項是原因？",
  ["數據包標頭等額外負荷，加上網絡可能擠塞", "檔案在傳送途中會變小", "下載其實是按上載速度計算", "寬頻實際速度總比廣告標示的快"],
  "每個數據包都要加上標頭（例如 IP 地址），網絡擠塞、伺服器繁忙也會降低速度，所以實際時間較長。",
  "In practice the download takes much longer than calculated. Which is a reason?",
  ["Packet headers add overhead and the network may be busy", "The file gets smaller while it is being sent", "The download actually runs at the upload speed", "Broadband always runs faster than advertised"],
  "Every packet carries a header (e.g. IP addresses), and network congestion or a busy server also slow things down, so real time is longer.", 0)
M("x-ci-iot-feature", 'C', 1, ['物聯網'], "以下哪一項功能令智能澆花套裝成為物聯網裝置，而不只是普通定時器？",
  ["可經互聯網用手機應用程式監察和控制", "每天在固定時間自動為植物澆水", "設有在本機螢幕顯示讀數的泥土感應器", "使用可充電的鋰電池"],
  "物聯網裝置經互聯網連接和交換數據，例如遙距查看泥土濕度、用手機遠端澆水；定時澆水或本機感應器並不需要連網。",
  "Which feature makes the smart watering kit an IoT device rather than an ordinary timer?",
  ["It can be checked and controlled via the Internet", "It waters the plants automatically at fixed times every day", "It has a soil sensor shown on its own screen", "It runs on rechargeable lithium batteries"],
  "IoT devices connect and exchange data over the Internet, e.g. checking soil moisture or watering remotely from a phone; a timer or a local sensor needs no network.", 0)
M("x-ci-ftp-vs-file", 'C', 2, ['檔案伺服器', 'FTP'], "公司把說明書放在公開的 FTP 伺服器，而不是公司內部的檔案伺服器。主要原因是：",
  ["內部檔案伺服器在區域網絡內，外來者會被防火牆阻擋", "檔案伺服器不能儲存大型 PDF 檔案", "FTP 會自動為每個檔案加密", "只有 FTP 伺服器可以用 IP 地址連接"],
  "檔案伺服器通常位於 LAN 內，外來存取會被防火牆阻擋；FTP 則讓不同平台的用戶經互聯網下載。傳統 FTP 並不加密。",
  "The company puts the manual on a public FTP server rather than its internal file server. The main reason is that:",
  ["outsiders are blocked from the file server inside the LAN", "file servers cannot store large PDF files", "FTP encrypts every file automatically", "only FTP servers can be reached by IP address"],
  "A file server usually sits inside the LAN, where a firewall blocks outside access; FTP lets users on any platform download over the Internet. Plain FTP does not encrypt.", 0)
M("x-ci-anon-perm", 'C', 1, ['FTP', '授權'], "FTP 伺服器上存放說明書的資料夾，應給匿名用戶甚麼權限？",
  ["唯讀", "讀取和寫入", "完全控制", "只可寫入"],
  "公眾只需下載，所以只給讀取權限；給寫入權限會讓任何人上載或修改檔案。",
  "What permission should anonymous users have on the FTP folder holding the manual?",
  ["Read only", "Read and write", "Full control", "Write only"],
  "The public only needs to download, so read-only is enough; write access would let anyone upload or change files.", 0)
YN("x-ci-sftp", 'C', 2, ['FTP', '加密'], "SFTP 在傳送時會把檔案和登入資料加密，而傳統 FTP 則以未加密的方式傳送。",
   "SFTP 經 SSH 加密傳輸，保安較佳；不過若檔案本身是公開資料，用 FTP 下載也可接受。",
   "SFTP encrypts files and login details during transfer, while plain FTP sends them unencrypted.",
   "SFTP encrypts the transfer through SSH, which is more secure; for a file that is public anyway, plain FTP downloads can still be acceptable.", True, tf=True)


if __name__ == '__main__':
    ids = [q['id'] for q in Q]
    assert len(ids) == len(set(ids)), 'duplicate ids'
    for q in Q:
        assert q['id'].startswith(('x-c5-', 'x-c6-', 'x-c7-', 'x-c8-', 'x-ci-')), q['id']
        if q['k'] == 'm':
            assert len(q['zh']['o']) == len(q['en']['o']) and 0 <= q['a'] < len(q['zh']['o']), q['id']
        else:
            assert q['a'] and all(isinstance(a, str) for a in q['a']), q['id']
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'questions-extra3-c2.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump({'source': 'Cinderwatch workbook-aligned questions (original HKDSE ICT-style practice, written for this game)', 'count': len(Q), 'questions': Q}, f, ensure_ascii=False, indent=1)
    by = {}
    for q in Q: by[q['id'][:5]] = by.get(q['id'][:5], 0) + 1
    print('wrote', len(Q), 'questions to', out, by)
