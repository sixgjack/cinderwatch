#!/usr/bin/env python3
"""Primary-level questions for Cinderwatch's Open Day mode (src/89w-openday.js, #openday=1).

Every question here is ORIGINAL: written for this game, for visitors in about Primary 3 to Primary 6,
in our own words and with our own pixel-style diagrams (no Scratch cat or any other trademarked artwork).
Each one is answerable in under 15 seconds: three options or yes/no, no exam jargon, one friendly
sentence of explanation.

Writes data/openday-questions.json. This file is NOT part of the HKDSE bank: tools/build.py embeds it
separately as QBANK_OPEN, and only the Open Day mode asks these questions.
  python3 tools/openday_questions.py
  python3 tools/check_questions.py data/openday-questions.json
  python3 tools/check_questions.py --preview data/openday-questions.json OUTDIR

Topic code: 'P' (primary). Tags group the questions: 思維 thinking, 二進制 binary, 裝置 devices,
網上安全 online safety, 科技 everyday tech and AI, 數學 logic and maths, 積木 block programs.
Ids: od-<group>-<name>.
"""
import hashlib, json, math, os

Q = []


# Options rewritten so the right answer is not always the longest (right answer first, as in M()).
OV = {
    'od-safe-stranger-address': (['不回答，並告訴大人', '只告訴他住在哪一區', '只告訴他學校的名字'], ['Do not answer, and tell an adult', 'Just tell them which district', "Tell them your school's name only"]),
    'od-safe-bully': (['告訴老師或家人', '在網上罵回他', '自己忍着，不告訴任何人'], ['Tell a teacher or your family', 'Post mean things back at them', 'Keep quiet and tell nobody about it']),
    'od-safe-screen-time': (['休息一下，望望遠處', '把螢幕調得更亮一點', '揉揉眼睛，再玩一小時'], ['Take a break and look far away', 'Turn the screen brightness up', 'Rub your eyes and play another hour']),
    'od-safe-pop-up': (['不要按，叫大人來看', '按下去看看是什麼', '輸入密碼來清除病毒'], ['Do not click; call an adult', 'Click it to see what happens', 'Type your password to remove the virus']),
    'od-safe-buy-game': (['先問爸爸，不要自己按', '價錢便宜就自己按購買', '把信用卡號碼告訴朋友'], ['Ask Dad first; do not tap it yourself', 'Tap "Buy" yourself if it is cheap', 'Tell a friend the card number to help']),
    'od-safe-bedtime': (['放下手機，看圖書', '在床上玩手機遊戲', '看很刺激的恐怖片'], ['Put the phone down and read', 'Play phone games in bed', 'Watch an exciting scary film']),
    'od-safe-real-news': (['看學校或政府的正式通告', '看看有多少人轉發了它', '相信第一個收到的訊息'], ["Check the school's or government's notice", 'See how many people have shared it', 'Believe the first message you got']),
    'od-safe-lock-screen': (['手機不見了，別人也打不開', '令手機電池可以用得更久', '令手機上網的速度更快'], ['If it is lost, others cannot open it', 'It makes the battery last longer', 'It makes the internet faster']),
    'od-tech-gps': (['衛星定位（GPS）', '手機背面的指南針貼紙', '問附近的路人'], ['Satellite positioning (GPS)', 'A compass sticker on the back', 'Asking people nearby']),
    'od-tech-octopus': (['無線電波', '卡內藏着的電線', '卡背面的磁帶'], ['Wireless radio waves', 'A hidden wire inside the card', 'A magnetic strip on the back']),
    'od-tech-ai-learn': (['機器學習', '影印相片', '下載遊戲'], ['Machine learning', 'Photocopying', 'Downloading a game']),
    'od-tech-ai-voice': (['語音辨識', '觸控螢幕', '藍牙耳機'], ['Speech recognition', 'The touch screen', 'Bluetooth headphones']),
    'od-tech-search': (['大熊貓 食物', '你好，請問一下', '海洋公園地址'], ['giant panda food', 'hello, can you help me', 'Ocean Park address']),
    'od-tech-cloud': (['網上公司的伺服器', '天上真正的雲裏面', '電腦的螢幕裏面'], ["On companies' servers online", 'Up in the real clouds', 'Inside the computer screen']),
    'od-tech-battery': (['電量快用完，要充電', '手機壞了，要送去修理', '沒有 Wi-Fi 訊號'], ['The battery is nearly empty', 'The phone is broken and needs repair', 'There is no Wi-Fi signal']),
    'od-dev-input': (['鍵盤', '喇叭', '顯示器'], ['Keyboard', 'Speakers', 'Monitor']),
    'od-dev-touch': (['觸控螢幕', '投影螢幕', '電子白板'], ['A touch screen', 'A projector screen', 'A whiteboard']),
    'od-ct-algorithm': (['演算法', '密碼', '程式語言'], ['An algorithm', 'A password', 'A programming language']),
    'od-ct-decompose': (['分解問題', '重複步驟', '同時做所有工作'], ['Breaking the problem down', 'Repeating the steps', 'Doing every job at the same time']),
    'od-blk-lamp': (['不會開', '會開', '一閃一閃'], ['Stays off', 'Turns on', 'Flashes on and off']),
    'od-dev-brain': (['CPU（中央處理器）', '顯示器（螢幕）', '硬碟（儲存資料）'], ['The CPU (processor)', 'The monitor (screen)', 'The keyboard and mouse']),
}


def M(id, d, tags, zs, zo, zx, es, eo, ex, a=0, fig=None):
    # Options are written right answer first (a=0) and then rotated by a fixed, id-based amount so the
    # right answer lands on A, B or C evenly. None of the options depend on their position.
    if id in OV: zo, eo = OV[id]
    n = len(zo)
    assert n == len(eo) == 3, id
    r = int(hashlib.md5(id.encode('utf-8')).hexdigest(), 16) % n
    zo, eo, a = zo[r:] + zo[:r], eo[r:] + eo[:r], (a - r) % n
    q = {'id': id, 't': 'P', 'd': d, 'k': 'm', 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': a}
    _fig(q, fig); Q.append(q)


def YN(id, d, tags, zs, zx, es, ex, yes, fig=None):
    q = {'id': id, 't': 'P', 'd': d, 'k': 'm', 'yn': True, 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': ['是', '否']}, 'en': {'s': es, 'x': ex, 'o': ['Yes', 'No']}, 'a': 0 if yes else 1}
    _fig(q, fig); Q.append(q)


def _fig(q, fig):
    if not fig: return
    if isinstance(fig, dict): q['zh']['fig'], q['en']['fig'] = fig['zh'], fig['en']
    else: q['fig'] = fig


# ---- tiny SVG helpers (our own drawings only) ----
GOLD, BLUE, GREEN, RED, PURPLE, ORANGE, GREY, BG1, BG2 = '#e8b04a', '#6fb3ff', '#8fd46a', '#ff7a5a', '#c58cff', '#ff9a3c', '#5a5e6e', '#1d2130', '#151925'


def svg(w, h, body):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif" font-size="16">%s</svg>' % (w, h, body)


def rect(x, y, w, h, fill=BG1, stroke='currentColor', sw=2, rx=6):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (x, y, w, h, rx, fill, stroke, sw)


def text(x, y, s, size=16, anchor='middle', fill='currentColor', weight='bold'):
    return '<text x="%s" y="%s" font-size="%s" text-anchor="%s" fill="%s" font-weight="%s">%s</text>' % (x, y, size, anchor, fill, weight, s)


def circ(x, y, r, fill=BG1, stroke='currentColor', sw=2):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (x, y, r, fill, stroke, sw)


def line(x1, y1, x2, y2, stroke='currentColor', sw=3):
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (x1, y1, x2, y2, stroke, sw)


def path(d, fill='none', stroke='currentColor', sw=2):
    return '<path d="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"/>' % (d, fill, stroke, sw)


def arrow(x1, y1, x2, y2, stroke='currentColor', sw=3):
    a = math.atan2(y2 - y1, x2 - x1); L = 10
    p1 = (x2 - L * math.cos(a - 0.5), y2 - L * math.sin(a - 0.5)); p2 = (x2 - L * math.cos(a + 0.5), y2 - L * math.sin(a + 0.5))
    return line(x1, y1, x2, y2, stroke, sw) + '<path d="M%s %s L%.1f %.1f L%.1f %.1f Z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], stroke)


def both(fn):
    """A figure with words in it: one drawing per language."""
    return {'zh': fn('zh'), 'en': fn('en')}


# Light bulbs worth 8, 4, 2 and 1 (binary), 1 = on.
def bulbs(bits, labels=True, show_val=True):
    n = len(bits); W = 70 * n + 20; vals = [2 ** (n - 1 - i) for i in range(n)]; b = ''
    for i, on in enumerate(bits):
        x = 45 + i * 70
        if on: b += circ(x, 42, 28, fill='#ffd75a', stroke='none', sw=0).replace('/>', ' opacity="0.25"/>')
        b += circ(x, 42, 20, fill='#ffd75a' if on else '#2a2e3a', stroke='currentColor')
        b += rect(x - 9, 62, 18, 14, fill=GREY, stroke='currentColor', rx=2)
        if show_val: b += text(x, 102, str(vals[i]), 20, fill=GOLD if on else 'currentColor')
    return svg(W, 112 if show_val else 84, b)


def dots(n, cols=5):
    b = ''; rows = (n + cols - 1) // cols
    for i in range(n): b += circ(30 + (i % cols) * 36, 26 + (i // cols) * 36, 12, fill=GOLD, stroke='none', sw=0)
    return svg(30 + cols * 36, 16 + rows * 36, b)


def dotcards():
    # Cards with 1, 2, 4 and 8 dots, then a card with a question mark.
    pos = {1: [(28, 40)], 2: [(18, 40), (38, 40)], 4: [(18, 28), (38, 28), (18, 52), (38, 52)], 8: [(14 + c * 14, 28 + r * 24) for r in range(2) for c in range(4)]}
    b = ''
    for i, n in enumerate((1, 2, 4, 8)):
        b += rect(10 + i * 66, 10, 58, 62, fill=BG2, rx=6) + ''.join(circ(10 + i * 66 + x + 1, 10 + y - 8, 5 if n == 8 else 7, fill=GOLD, stroke='none', sw=0) for x, y in pos[n])
    return svg(340, 82, b + rect(274, 10, 58, 62, fill=BG2, stroke=GOLD, rx=6) + text(303, 50, '?', 26, fill=GOLD))


# ---- device pictures ----
def dev_keyboard():
    b = rect(20, 30, 260, 90, fill=BG2, rx=10)
    for r in range(3):
        for c in range(10): b += rect(32 + c * 24 + r * 6, 42 + r * 22, 18, 16, fill=BG1, rx=3, sw=1.5)
    b += rect(80, 104, 140, 12, fill=BG1, rx=3, sw=1.5)
    return svg(300, 140, b)


def dev_mouse():
    b = path('M100 30 C60 30 50 70 50 100 C50 140 70 160 100 160 C130 160 150 140 150 100 C150 70 140 30 100 30 Z', fill=BG2)
    b += line(100, 30, 100, 80, sw=2) + rect(94, 48, 12, 22, fill=GOLD, stroke='none', rx=5) + path('M100 30 C100 15 120 8 135 12', sw=2)
    return svg(200, 175, b)


def dev_monitor():
    b = rect(20, 15, 240, 140, fill=BG2, rx=8) + rect(32, 27, 216, 116, fill='#2a4a7a', stroke='none', rx=3)
    b += path('M50 120 L100 75 L135 105 L165 80 L230 130 Z', fill='#4a7a4a', stroke='none', sw=0) + circ(205, 55, 12, fill=GOLD, stroke='none', sw=0)
    b += rect(125, 155, 30, 22, fill=GREY, rx=2) + rect(90, 175, 100, 10, fill=GREY, rx=4)
    return svg(280, 195, b)


def dev_chip():
    b = ''
    for i in range(6):
        p = 50 + i * 20
        b += line(p, 15, p, 35, sw=4) + line(p, 165, p, 185, sw=4) + line(15, p, 35, p, sw=4) + line(165, p, 185, p, sw=4)
    b += rect(35, 35, 130, 130, fill=GREY, rx=8) + rect(65, 65, 70, 70, fill='#3a3e4e', rx=4) + circ(50, 50, 5, fill='currentColor', stroke='none', sw=0)
    return svg(200, 200, b)


def dev_usb():
    b = rect(40, 50, 120, 60, fill=GREY, rx=8) + rect(160, 58, 70, 44, fill='#c8ccd6', stroke='currentColor', rx=2)
    b += rect(185, 68, 12, 8, fill=BG2, stroke='none', rx=1) + rect(185, 84, 12, 8, fill=BG2, stroke='none', rx=1) + line(10, 80, 40, 80, sw=8)
    return svg(250, 160, b)


def dev_router():
    b = rect(30, 90, 220, 55, fill=BG2, rx=10) + line(70, 90, 55, 20, sw=5) + line(210, 90, 225, 20, sw=5)
    for i in range(4): b += circ(70 + i * 22, 118, 5, fill=GREEN if i < 3 else GOLD, stroke='none', sw=0)
    for r in (18, 32, 46): b += path('M%s %s A%s %s 0 0 1 %s %s' % (140 - r, 60, r, r, 140 + r, 60), stroke=BLUE, sw=4)
    return svg(280, 160, b)


def dev_printer():
    b = rect(70, 15, 140, 50, fill='#f0ece0', stroke='currentColor', rx=2) + rect(30, 60, 220, 80, fill=BG2, rx=10)
    b += rect(70, 120, 140, 55, fill='#f0ece0', stroke='currentColor', rx=2) + line(90, 140, 190, 140, stroke=GREY, sw=3) + line(90, 155, 170, 155, stroke=GREY, sw=3)
    b += circ(220, 85, 6, fill=GREEN, stroke='none', sw=0)
    return svg(280, 190, b)


def dev_headphones():
    b = path('M50 120 C50 40 210 40 210 120', sw=10) + rect(30, 110, 40, 60, fill=BG2, rx=14) + rect(190, 110, 40, 60, fill=BG2, rx=14)
    return svg(260, 185, b)


def dev_webcam():
    b = circ(120, 70, 50, fill=BG2) + circ(120, 70, 26, fill='#2a4a7a') + circ(112, 62, 7, fill='#cfe6ff', stroke='none', sw=0)
    b += circ(160, 32, 5, fill=RED, stroke='none', sw=0) + rect(105, 118, 30, 25, fill=GREY, rx=2) + rect(70, 140, 100, 12, fill=GREY, rx=5)
    return svg(240, 165, b)


def dev_mic():
    b = rect(95, 20, 50, 85, fill=GREY, rx=25) + path('M75 80 C75 130 165 130 165 80', sw=5) + line(120, 125, 120, 155, sw=5) + line(90, 158, 150, 158, sw=6)
    for y in (40, 55, 70): b += line(105, y, 135, y, stroke=BG2, sw=3)
    return svg(240, 175, b)


def dev_speaker():
    b = rect(70, 15, 100, 160, fill=BG2, rx=10) + circ(120, 55, 22, fill=GREY) + circ(120, 120, 36, fill=GREY) + circ(120, 120, 12, fill='#3a3e4e')
    for r in (20, 32): b += path('M%s %s A%s %s 0 0 1 %s %s' % (185, 120 - r, r, r, 185, 120 + r), stroke=GOLD, sw=4)
    return svg(240, 190, b)


def dev_tablet():
    b = rect(50, 10, 140, 190, fill=BG2, rx=14) + rect(62, 24, 116, 158, fill='#2a4a7a', stroke='none', rx=3) + circ(120, 192, 4, fill='currentColor', stroke='none', sw=0)
    for i in range(3):
        for j in range(3): b += rect(74 + j * 36, 40 + i * 40, 24, 24, fill=[GOLD, GREEN, RED][(i + j) % 3], stroke='none', rx=5)
    return svg(240, 210, b)


# ---- block programs (our own simple blocks: a start block, action blocks, a C-shaped repeat) ----
def blocks(lang, prog):
    """prog: list of ('start', text) / ('do', text) / ('loop', text, [inner...]) / ('if', text, [inner...])."""
    y = [12]; out = []
    COL = {'start': '#e8a030', 'do': '#4a8ad8', 'loop': '#d8a020', 'if': '#c86ad8', 'say': '#8a5ad8'}

    def put(items, x):
        for it in items:
            kind = it[0]
            if kind in ('loop', 'if'):
                y0 = y[0]; out.append(('head', x, y0, kind, it[1])); y[0] += 40
                put(it[2], x + 24); out.append(('foot', x, y0, kind, y[0])); y[0] += 18
            else:
                out.append(('blk', x, y[0], kind, it[1])); y[0] += 40
    put(prog, 14)
    b = ''
    for o in out:
        if o[0] == 'blk':
            _, x, yy, kind, t = o; r = 18 if kind == 'start' else 5
            b += rect(x, yy, 250, 36, fill=COL[kind], stroke='#05060a', rx=r) + text(x + 14, yy + 24, t, 17, 'start', '#ffffff')
        elif o[0] == 'head':
            _, x, yy, kind, t = o; b += rect(x, yy, 260, 36, fill=COL[kind], stroke='#05060a', rx=5) + text(x + 14, yy + 24, t, 17, 'start', '#1a1408' if kind == 'loop' else '#ffffff')
        else:
            _, x, y0, kind, y1 = o; b += rect(x, y0 + 34, 20, y1 - y0 - 32, fill=COL[kind], stroke='none', rx=0) + rect(x, y1, 200, 16, fill=COL[kind], stroke='#05060a', rx=5)
    return svg(300, y[0] + 10, b)


def bfig(prog):
    return both(lambda l: blocks(l, prog(l)))


def T(l, zh, en):
    return zh if l == 'zh' else en


# ---- a small grid with a robot and a star ----
def grid(cols, rows, robot, star, path_cells=(), walls=(), face='r'):
    S = 46; W, H = cols * S + 20, rows * S + 20; b = ''
    for r in range(rows):
        for c in range(cols):
            b += rect(10 + c * S, 10 + r * S, S, S, fill='#8a6234' if (c, r) in walls else BG2, stroke=GREY, sw=1.5, rx=0)
    for (c, r) in path_cells: b += rect(14 + c * S, 14 + r * S, S - 8, S - 8, fill='#2a3a2a', stroke='none', rx=4)
    sx, sy = 10 + star[0] * S + S / 2, 10 + star[1] * S + S / 2
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = 16 if i % 2 == 0 else 7
        pts.append('%.1f %.1f' % (sx + rr * math.cos(a), sy + rr * math.sin(a)))
    b += '<path d="M%s Z" fill="%s"/>' % (' L'.join(pts), GOLD)
    rx, ry = 10 + robot[0] * S + S / 2, 10 + robot[1] * S + S / 2
    b += rect(rx - 15, ry - 13, 30, 26, fill=BLUE, stroke='#05060a', rx=6) + circ(rx - 6, ry - 2, 4, fill='#ffffff', stroke='none', sw=0) + circ(rx + 6, ry - 2, 4, fill='#ffffff', stroke='none', sw=0)
    b += line(rx, ry - 13, rx, ry - 20, stroke=BLUE, sw=3)
    dx = {'r': (1, 0), 'l': (-1, 0), 'u': (0, -1), 'd': (0, 1)}[face]
    b += arrow(rx + dx[0] * 16, ry + dx[1] * 16, rx + dx[0] * 22 + 0.01, ry + dx[1] * 22 + 0.01, stroke=GOLD, sw=2)
    return svg(W, H, b)


def qr():
    # A made-up QR-style pattern (three corner squares and a fixed scatter); it encodes nothing.
    b = rect(5, 5, 152, 152, fill='#f0ece0', stroke='none', rx=4); C = 12
    for (fx, fy) in ((0, 0), (8, 0), (0, 8)):
        b += rect(15 + fx * C, 15 + fy * C, 3 * C, 3 * C, fill='#05060a', stroke='none', rx=0) + rect(15 + fx * C + 4, 15 + fy * C + 4, 3 * C - 8, 3 * C - 8, fill='#f0ece0', stroke='none', rx=0) + rect(15 + fx * C + 9, 15 + fy * C + 9, 3 * C - 18, 3 * C - 18, fill='#05060a', stroke='none', rx=0)
    for y in range(11):
        for x in range(11):
            if (x < 4 and y < 4) or (x > 6 and y < 4) or (x < 4 and y > 6): continue
            if (x * 7 + y * 11 + x * y) % 3 == 0: b += rect(15 + x * C, 15 + y * C, C, C, fill='#05060a', stroke='none', rx=0)
    return svg(160, 160, b)


# ---- shapes for pattern questions ----
def shape(kind, x, y, col):
    if kind == 'c': return circ(x, y, 18, fill=col, stroke='#05060a')
    if kind == 's': return rect(x - 17, y - 17, 34, 34, fill=col, stroke='#05060a', rx=2)
    if kind == 't': return path('M%s %s L%s %s L%s %s Z' % (x, y - 20, x + 20, y + 16, x - 20, y + 16), fill=col, stroke='#05060a')
    if kind == 'h': return path('M%s %s C%s %s %s %s %s %s C%s %s %s %s %s %s Z' % (x, y + 16, x - 26, y - 2, x - 10, y - 24, x, y - 8, x + 10, y - 24, x + 26, y - 2, x, y + 16), fill=col, stroke='#05060a')


def seq(items):
    n = len(items) + 1; b = ''
    for i, (k, col) in enumerate(items): b += shape(k, 34 + i * 56, 34, col)
    b += rect(34 + (n - 1) * 56 - 20, 14, 40, 40, fill=BG2, stroke=GOLD, rx=4) + text(34 + (n - 1) * 56, 42, '?', 24, fill=GOLD)
    return svg(n * 56 + 12, 68, b)


# ======================================================================================== 思維 thinking
M('od-ct-pattern-shapes', 1, ['思維', '規律'], '圖中的圖形按規律排列。問號應該是哪一個？',
  ['圓形', '正方形', '三角形'], '規律是「圓、正方、圓、正方……」，所以下一個是圓形。',
  'The shapes follow a pattern. What goes in the question mark?', ['Circle', 'Square', 'Triangle'],
  'The pattern is circle, square, circle, square, so a circle comes next.',
  fig=seq([('c', RED), ('s', BLUE), ('c', RED), ('s', BLUE)]))
M('od-ct-pattern-abb', 1, ['思維', '規律'], '紅、藍、藍，紅、藍、藍……問號應該是什麼顏色？',
  ['紅色', '藍色', '綠色'], '每組是「紅、藍、藍」，第二組剛完成，所以新一組由紅色開始。',
  'Red, blue, blue, red, blue, blue... What colour goes in the question mark?', ['Red', 'Blue', 'Green'],
  'Each group is red, blue, blue; the second group has just ended, so a new one starts with red.',
  fig=seq([('c', RED), ('c', BLUE), ('c', BLUE), ('c', RED), ('c', BLUE), ('c', BLUE)]))
M('od-ct-pattern-grow', 2, ['思維', '規律'], '看清楚圖形的規律。問號應該是哪一個？',
  ['三角形', '正方形', '圓形'], '規律是「三角、正方、三角」重複，所以下一個是三角形。',
  'Look carefully at the pattern. What goes in the question mark?', ['Triangle', 'Square', 'Circle'],
  'The group triangle, square, triangle repeats, so a triangle comes next.',
  fig=seq([('t', GREEN), ('s', GOLD), ('t', GREEN), ('t', GREEN), ('s', GOLD)]))
M('od-ct-pattern-heart', 1, ['思維', '規律'], '這些心形的顏色有規律。問號應該是哪一個？',
  ['綠色心形', '紫色心形', '綠色圓形'], '顏色是「紫、綠」輪流，形狀全是心形，所以下一個是綠色心形。',
  'What goes in the question mark?', ['A green heart', 'A purple heart', 'A green circle'],
  'The shapes are all hearts and the colours go purple, green, so a green heart comes next.',
  fig=seq([('h', PURPLE), ('h', GREEN), ('h', PURPLE), ('h', GREEN), ('h', PURPLE)]))
M('od-ct-num-pattern', 1, ['思維', '規律'], '2、4、6、8、？ 下一個數字是什麼？',
  ['10', '9', '12'], '每次加 2，所以 8 之後是 10。',
  '2, 4, 6, 8, ? What number comes next?', ['10', '9', '12'], 'It goes up by 2 each time, so 10 comes after 8.')
M('od-ct-num-pattern2', 2, ['思維', '規律'], '1、2、4、8、？ 下一個數字是什麼？',
  ['16', '10', '12'], '每次都乘 2，所以 8 之後是 16。',
  '1, 2, 4, 8, ? What number comes next?', ['16', '10', '12'], 'Each number is double the one before, so 16 comes next.')
M('od-ct-num-pattern3', 2, ['思維', '規律'], '20、17、14、11、？ 下一個數字是什麼？',
  ['8', '9', '7'], '每次減 3，所以 11 之後是 8。',
  '20, 17, 14, 11, ? What number comes next?', ['8', '9', '7'], 'It goes down by 3 each time, so 8 comes after 11.')
M('od-ct-order-teeth', 1, ['思維', '步驟'], '刷牙的第一步應該是什麼？',
  ['把牙膏擠在牙刷上', '用水漱口', '把牙刷放回杯裏'], '先擠牙膏才可以刷牙；漱口和放好牙刷都在後面。',
  'What is the first step when you brush your teeth?', ['Put toothpaste on the brush', 'Rinse your mouth', 'Put the brush back in the cup'],
  'You need toothpaste on the brush before you can start; rinsing and tidying come later.')
M('od-ct-order-sandwich', 1, ['思維', '步驟'], '做火腿三文治：①放上火腿 ②拿兩片麵包 ③蓋上另一片麵包。正確次序是？',
  ['② → ① → ③', '① → ② → ③', '② → ③ → ①'], '先拿麵包，再放火腿，最後蓋上麵包。',
  'Making a ham sandwich: (1) add the ham, (2) take two slices of bread, (3) put the top slice on. The right order is:',
  ['2 → 1 → 3', '1 → 2 → 3', '2 → 3 → 1'], 'Bread first, then ham, then the top slice.')
M('od-ct-order-plant', 1, ['思維', '步驟'], '種一棵小豆苗，哪一步應該最後做？',
  ['每天澆水，看它長大', '在花盆裏放泥土', '把豆子放進泥土'], '要先有泥土和豆子，最後才每天澆水照顧它。',
  'Growing a bean plant: which step comes last?', ['Water it every day and watch it grow', 'Put soil in the pot', 'Push the bean into the soil'],
  'The soil and the bean go in first; daily watering comes after.')
M('od-ct-order-computer', 1, ['思維', '步驟'], '用電腦寫完功課後，正確的做法次序是？',
  ['儲存檔案，再關機', '關機，再儲存檔案', '直接拔掉電源'], '要先儲存，關機後功課才不會不見。',
  'You have finished your homework on the computer. What is the right order?', ['Save the file, then shut down', 'Shut down, then save the file', 'Just pull out the plug'],
  'Save first, so your work is still there after the computer is off.')
M('od-ct-loop-clap', 1, ['思維', '重複'], '「重複 3 次：拍手 2 下」。一共拍手多少下？',
  ['6 下', '5 下', '3 下'], '每次拍 2 下，做 3 次，2 × 3 = 6。',
  '"Repeat 3 times: clap twice." How many claps altogether?', ['6', '5', '3'], 'Two claps, three times: 2 × 3 = 6.')
M('od-ct-loop-jump', 1, ['思維', '重複'], '「重複 4 次：跳一下，拍手一下」。一共跳了多少下？',
  ['4 下', '8 下', '2 下'], '每次重複只跳一下，重複 4 次就是 4 下。',
  '"Repeat 4 times: jump once, clap once." How many jumps altogether?', ['4', '8', '2'], 'One jump each time round, four times round: 4 jumps.')
M('od-ct-loop-why', 1, ['思維', '重複'], '機械人要向前走 10 步。用「重複」積木有什麼好處？',
  ['程式更短，不用寫 10 次', '機械人會走得更快', '機械人會自動轉彎'], '「重複 10 次：走一步」比寫 10 個一樣的指令短得多，也不易出錯。',
  'A robot must walk 10 steps. Why use a "repeat" block?', ['The program is shorter: no need to write it 10 times', 'The robot walks faster', 'The robot turns by itself'],
  '"Repeat 10 times: step" is much shorter than ten identical commands, and easier to get right.')
M('od-ct-if-rain', 1, ['思維', '如果'], '「如果下雨，就帶雨傘。」今天天晴，你應該怎樣做？',
  ['不用帶雨傘', '一定要帶雨傘', '帶兩把雨傘'], '條件是「下雨」；天晴時條件不成立，所以不用帶。',
  '"If it rains, take an umbrella." Today it is sunny. What do you do?', ['No umbrella needed', 'You must take an umbrella', 'Take two umbrellas'],
  'The rule only applies when it rains; it is sunny, so no umbrella.')
M('od-ct-if-traffic', 1, ['思維', '如果'], '「如果紅燈，就停下；否則，就過馬路。」現在是綠燈，應該怎樣？',
  ['過馬路', '停下', '轉身回家'], '不是紅燈，就做「否則」的部分：過馬路（當然仍要小心看路）。',
  '"If the light is red, stop; otherwise, cross." The light is green. What do you do?', ['Cross the road', 'Stop', 'Turn round and go home'],
  'It is not red, so you do the "otherwise" part: cross (and still look carefully).',
  fig=svg(220, 120, rect(80, 6, 60, 108, fill=BG2, rx=10) + circ(110, 30, 14, fill='#3a2020') + circ(110, 60, 14, fill='#3a3420') + circ(110, 90, 14, fill=GREEN)))
M('od-ct-if-temp', 2, ['思維', '如果'], '冷氣機的規則：「如果室溫高於 26°C，就開冷氣。」現在室溫 24°C，冷氣機會怎樣？',
  ['不開冷氣', '開冷氣', '開暖氣'], '24°C 不高於 26°C，條件不成立，所以不開。',
  'An air conditioner\'s rule: "If the room is above 26°C, cool it." The room is 24°C. What does it do?', ['Stays off', 'Starts cooling', 'Starts heating'],
  '24°C is not above 26°C, so the rule does not switch it on.')
M('od-ct-debug-steps', 2, ['思維', '除錯'], '小明的指令是「起床 → 上學 → 穿校服」。哪裏出錯了？',
  ['穿校服應該在上學之前', '起床應該在最後', '沒有錯'], '次序錯了就叫「臭蟲」（bug）；要先穿校服才上學。',
  'Ming\'s steps are "get up → go to school → put on uniform". What is wrong?', ['The uniform should go on before school', 'Getting up should be last', 'Nothing is wrong'],
  'A step in the wrong order is a bug: the uniform goes on before school.')
M('od-ct-bug-word', 1, ['思維', '除錯'], '程式出錯，我們常常叫它做什麼？',
  ['臭蟲（bug）', '病毒', '雲'], '程式裏的錯誤叫「bug」，找出並改正它就叫「除錯」。',
  'What do we often call a mistake in a program?', ['A bug', 'A virus', 'A cloud'], 'A mistake in a program is a bug, and fixing it is called debugging.')
M('od-ct-sort-height', 1, ['思維', '排序'], '把小朋友由矮到高排隊：小明 130 cm、小美 120 cm、小強 140 cm。誰排第一？',
  ['小美', '小明', '小強'], '由矮到高，最矮的小美（120 cm）排第一。',
  'Line up from shortest to tallest: Ming 130 cm, Mei 120 cm, Keung 140 cm. Who is first?', ['Mei', 'Ming', 'Keung'],
  'Shortest first, so Mei at 120 cm leads.')
M('od-ct-decompose', 2, ['思維', '分解'], '要辦一個生日會，把大工作分成小工作來做，這叫什麼？',
  ['分解問題', '重複', '猜測'], '把大問題拆成小步驟，例如買蛋糕、寫邀請卡、佈置，就是分解。',
  'Planning a birthday party by splitting the big job into small jobs is called:', ['Breaking the problem down', 'Repeating', 'Guessing'],
  'Splitting it into cake, invitations and decorations is breaking the problem down.')
M('od-ct-algorithm', 1, ['思維', '演算法'], '一份清楚、一步一步的做法（例如食譜），在電腦世界叫什麼？',
  ['演算法', '密碼', '螢幕'], '一步一步解決問題的方法叫演算法，電腦就是按演算法工作。',
  'A clear step-by-step method, like a recipe, is called in computing:', ['An algorithm', 'A password', 'A screen'],
  'A step-by-step method for solving a problem is an algorithm, and computers follow them.')

# ======================================================================================== 二進制 binary
for bits, n, w1, w2 in [((0, 1, 0, 1), 5, 4, 6), ((1, 0, 0, 1), 9, 2, 10), ((0, 1, 1, 1), 7, 3, 6), ((1, 1, 0, 0), 12, 2, 11),
                        ((1, 0, 1, 1), 11, 3, 10), ((1, 1, 1, 1), 15, 4, 14), ((0, 0, 1, 1), 3, 2, 4), ((1, 1, 1, 0), 14, 3, 7)]:
    M('od-bin-lights-%d' % n, 1 if n < 8 else 2, ['二進制', '燈'], '每盞燈有自己的數字。把**亮著**的燈的數字加起來，是多少？',
      [str(n), str(w1), str(w2)], '亮著的燈是 ' + ' + '.join(str(2 ** (3 - i)) for i, b in enumerate(bits) if b) + '，加起來是 %d。' % n,
      'Each bulb has its own number. Add up the numbers of the bulbs that are **on**. What do you get?',
      [str(n), str(w1), str(w2)], 'The bulbs that are on are ' + ' + '.join(str(2 ** (3 - i)) for i, b in enumerate(bits) if b) + ', which makes %d.' % n,
      fig=bulbs(bits))
M('od-bin-make6', 2, ['二進制', '燈'], '想用燈（8、4、2、1）顯示 6，應該亮哪兩盞？',
  ['4 和 2', '4 和 1', '8 和 2'], '4 + 2 = 6，所以亮 4 和 2。',
  'To show 6 with the bulbs (8, 4, 2, 1), which two should be on?', ['4 and 2', '4 and 1', '8 and 2'], '4 + 2 = 6, so bulbs 4 and 2.',
  fig=bulbs((0, 0, 0, 0)))
M('od-bin-make10', 2, ['二進制', '燈'], '想用燈（8、4、2、1）顯示 10，應該亮哪兩盞？',
  ['8 和 2', '8 和 1', '4 和 2'], '8 + 2 = 10。',
  'To show 10 with the bulbs (8, 4, 2, 1), which two should be on?', ['8 and 2', '8 and 1', '4 and 2'], '8 + 2 = 10.',
  fig=bulbs((0, 0, 0, 0)))
M('od-bin-max', 2, ['二進制', '燈'], '四盞燈（8、4、2、1）全部亮起，最大可以顯示多少？',
  ['15', '16', '4'], '8 + 4 + 2 + 1 = 15。',
  'With all four bulbs (8, 4, 2, 1) on, what is the biggest number they can show?', ['15', '16', '4'], '8 + 4 + 2 + 1 = 15.',
  fig=bulbs((1, 1, 1, 1)))
M('od-bin-two-digits', 1, ['二進制'], '電腦裏面的數字只用哪兩個數字來表示？',
  ['0 和 1', '1 和 2', '0 和 9'], '電腦用「開」和「關」，寫成 1 和 0，這叫二進制。',
  'Inside a computer, numbers are made of only which two digits?', ['0 and 1', '1 and 2', '0 and 9'], 'Computers use on and off, written 1 and 0: this is binary.')
M('od-bin-onoff', 1, ['二進制'], '在二進制裏，「1」好像一盞燈怎樣？',
  ['亮著（開）', '熄了（關）', '壞了'], '1 代表開，0 代表關。',
  'In binary, a "1" is like a bulb that is:', ['On', 'Off', 'Broken'], '1 means on and 0 means off.')
M('od-bin-dots', 1, ['二進制', '點'], '圖中有多少點？',
  ['8', '9', '7'], '數一數：一排 5 點，第二排 3 點，共 8 點。',
  'How many dots are there?', ['8', '9', '7'], 'Five in the first row and three in the second make 8.', fig=dots(8))
M('od-bin-dots-double', 2, ['二進制', '點'], '每張卡的點數是前一張的兩倍：1、2、4、8……下一張卡有多少點？',
  ['16', '10', '12'], '8 的兩倍是 16。',
  'Each card has twice the dots of the one before: 1, 2, 4, 8... How many dots on the next card?', ['16', '10', '12'], 'Double 8 is 16.',
  fig=dotcards())

# ======================================================================================== 裝置 devices
DEV = [
    ('keyboard', dev_keyboard, ['鍵盤', '滑鼠', '喇叭'], ['Keyboard', 'Mouse', 'Speaker'], '鍵盤用來打字，把文字輸入電腦。', 'A keyboard is for typing words into the computer.'),
    ('mouse', dev_mouse, ['滑鼠', '鍵盤', '咪高峰'], ['Mouse', 'Keyboard', 'Microphone'], '滑鼠用來移動游標和點擊。', 'A mouse moves the pointer and clicks.'),
    ('monitor', dev_monitor, ['顯示器（螢幕）', '打印機', '路由器'], ['Monitor (screen)', 'Printer', 'Router'], '顯示器把電腦的畫面顯示出來。', 'A monitor shows the computer\'s pictures and words.'),
    ('chip', dev_chip, ['中央處理器（CPU）', 'USB 手指', '喇叭'], ['CPU (processor chip)', 'USB stick', 'Speaker'], 'CPU 是電腦的「大腦」，負責計算和處理指令。', 'The CPU is the computer\'s "brain": it works out every instruction.'),
    ('usb', dev_usb, ['USB 插頭', '耳機', 'Wi-Fi 路由器'], ['USB plug', 'Headphones', 'Wi-Fi router'], 'USB 插頭可以連接手指、滑鼠等很多裝置。', 'A USB plug connects sticks, mice and many other devices.'),
    ('router', dev_router, ['Wi-Fi 路由器', '打印機', '網絡攝影機'], ['Wi-Fi router', 'Printer', 'Webcam'], '路由器發出 Wi-Fi，讓裝置連上互聯網。', 'A router sends out Wi-Fi so devices can reach the internet.'),
    ('printer', dev_printer, ['打印機', '顯示器', '鍵盤'], ['Printer', 'Monitor', 'Keyboard'], '打印機把電腦裏的文件印在紙上。', 'A printer puts a document from the computer onto paper.'),
    ('headphones', dev_headphones, ['耳機', '咪高峰', '網絡攝影機'], ['Headphones', 'Microphone', 'Webcam'], '耳機讓你聽到電腦的聲音而不影響別人。', 'Headphones let you hear the computer without disturbing others.'),
    ('webcam', dev_webcam, ['網絡攝影機', '喇叭', '路由器'], ['Webcam', 'Speaker', 'Router'], '網絡攝影機拍下影像，用來視像通話。', 'A webcam films you for video calls.'),
    ('mic', dev_mic, ['咪高峰（麥克風）', '耳機', '滑鼠'], ['Microphone', 'Headphones', 'Mouse'], '咪高峰把你的聲音輸入電腦。', 'A microphone takes your voice into the computer.'),
    ('speaker', dev_speaker, ['喇叭', '打印機', '咪高峰'], ['Speaker', 'Printer', 'Microphone'], '喇叭把電腦的聲音播出來。', 'A speaker plays the computer\'s sounds out loud.'),
    ('tablet', dev_tablet, ['平板電腦', '顯示器', '鍵盤'], ['Tablet', 'Monitor', 'Keyboard'], '平板電腦用手指觸控，不用滑鼠和鍵盤。', 'A tablet is used with your fingers, no mouse or keyboard needed.'),
]
for key, fn, zo, eo, zx, ex in DEV:
    M('od-dev-name-' + key, 1, ['裝置', '認識'], '圖中是什麼？', zo, zx, 'What is this?', eo, ex, fig=fn())
M('od-dev-input-voice', 1, ['裝置', '輸入'], '在網上課堂想讓老師聽到你說話，要用圖中哪一種裝置？',
  ['咪高峰', '喇叭', '打印機'], '咪高峰把聲音「輸入」電腦；喇叭是把聲音「輸出」。',
  'In an online lesson you want the teacher to hear you. Which device do you need?', ['Microphone', 'Speaker', 'Printer'],
  'A microphone puts your voice into the computer; a speaker sends sound out.', fig=dev_mic())
M('od-dev-output', 2, ['裝置', '輸出'], '以下哪一樣是「輸出」裝置，把電腦的東西送出來給我們？',
  ['打印機', '鍵盤', '滑鼠'], '打印機把文件印出來給我們看，是輸出；鍵盤和滑鼠是輸入。',
  'Which one is an output device that sends things out of the computer to us?', ['Printer', 'Keyboard', 'Mouse'],
  'A printer gives us a printed page, so it is output; a keyboard and a mouse are input.')
M('od-dev-input', 2, ['裝置', '輸入'], '以下哪一樣是「輸入」裝置，把資料送進電腦？',
  ['鍵盤', '喇叭', '顯示器'], '鍵盤把我們打的字送進電腦，是輸入。',
  'Which one is an input device that puts information into the computer?', ['Keyboard', 'Speaker', 'Monitor'],
  'A keyboard sends the letters we type into the computer, so it is input.')
M('od-dev-brain', 1, ['裝置', 'CPU'], '電腦的哪一部分常被叫做電腦的「大腦」？',
  ['CPU（中央處理器）', '滑鼠', '電源線'], 'CPU 負責計算和執行所有指令。',
  'Which part is often called the computer\'s "brain"?', ['The CPU (processor)', 'The mouse', 'The power cable'], 'The CPU does the working out for every instruction.')
M('od-dev-storage', 2, ['裝置', '儲存'], '想把相片帶到另一部電腦，最方便用哪一樣？',
  ['USB 手指', '耳機', '滑鼠墊'], 'USB 手指可以儲存檔案，插到另一部電腦就能打開。',
  'You want to carry your photos to another computer. Which is handiest?', ['A USB stick', 'Headphones', 'A mouse mat'], 'A USB stick stores files and plugs into the other computer.')
M('od-dev-wifi', 1, ['裝置', '網絡'], '家中的平板電腦靠什麼「無線」連上互聯網？',
  ['Wi-Fi', '電源線', '耳機線'], 'Wi-Fi 是無線網絡，由路由器發出。',
  'At home, how does a tablet connect to the internet without a cable?', ['Wi-Fi', 'The power cable', 'The headphone cable'], 'Wi-Fi is a wireless network sent out by the router.')
M('od-dev-touch', 1, ['裝置', '觸控'], '用手指在手機螢幕上點選，這種螢幕叫什麼？',
  ['觸控螢幕', '投影機', '鍵盤'], '觸控螢幕會感應手指的觸碰。',
  'A phone screen you tap with your finger is called:', ['A touch screen', 'A projector', 'A keyboard'], 'A touch screen senses where your finger touches it.')
M('od-dev-shortcut-undo', 2, ['裝置', '鍵盤'], '打錯字了，在很多程式按哪組鍵可以「復原」上一步？',
  ['Ctrl + Z', 'Ctrl + P', 'Ctrl + S'], 'Ctrl + Z 是復原；Ctrl + P 是打印，Ctrl + S 是儲存。',
  'You typed something wrong. In many programs, which keys undo the last step?', ['Ctrl + Z', 'Ctrl + P', 'Ctrl + S'], 'Ctrl + Z undoes; Ctrl + P prints and Ctrl + S saves.')
M('od-dev-space', 1, ['裝置', '鍵盤'], '打字時要在兩個英文字中間留空位，要按哪一個鍵？',
  ['空白鍵', 'Enter 鍵', 'Shift 鍵'], '鍵盤最長的那個鍵是空白鍵。',
  'Which key puts a space between two words?', ['The space bar', 'Enter', 'Shift'], 'The space bar is the longest key on the keyboard.', fig=dev_keyboard())

# ======================================================================================== 網上安全 online safety
YN('od-safe-share-password', 1, ['網上安全', '密碼'], '好朋友問你遊戲帳戶的密碼，你應該告訴他嗎？',
   '密碼只可以給爸爸媽媽知道，連好朋友也不要說。', 'Your best friend asks for your game password. Should you tell them?',
   'Keep passwords to yourself and your parents, even from best friends.', False)
M('od-safe-strong-password', 1, ['網上安全', '密碼'], '哪一個密碼最難被人猜中？',
  ['Tiger!Sun7Kite', '123456', 'password'], '又長、又混合大小寫、數字和符號的密碼最難猜。',
  'Which password is the hardest to guess?', ['Tiger!Sun7Kite', '123456', 'password'], 'Long passwords that mix letters, numbers and symbols are hardest to guess.')
M('od-safe-password-birthday', 2, ['網上安全', '密碼'], '小美用自己的生日（例如 20150312）做密碼。為什麼不好？',
  ['別人很容易猜到', '密碼太長了', '電腦不接受數字'], '生日很多人都知道，壞人很容易猜中。',
  'Mei uses her birthday (like 20150312) as her password. Why is that a bad idea?', ['Other people can guess it easily', 'It is too long', 'Computers do not accept numbers'],
  'Lots of people know your birthday, so it is easy to guess.')
YN('od-safe-stranger-meet', 1, ['網上安全', '陌生人'], '一個只在網上認識的「朋友」約你單獨出來見面，你應該自己去嗎？',
   '網上的人未必是他說的那個人；要先告訴爸爸媽媽，不要自己去。', 'Someone you only know online asks to meet you alone. Should you go by yourself?',
   'People online may not be who they say they are: tell a parent and never go alone.', False)
M('od-safe-stranger-address', 1, ['網上安全', '個人資料'], '遊戲裏一個陌生人問你住在哪裏。最好的做法是？',
  ['不回答，並告訴大人', '把地址告訴他', '告訴他學校的名字'], '住址和學校都是個人資料，不要告訴陌生人。',
  'A stranger in a game asks where you live. What is the best thing to do?', ['Do not answer, and tell an adult', 'Tell them your address', 'Tell them your school\'s name'],
  'Your address and school are personal information: keep them from strangers.')
M('od-safe-link-prize', 1, ['網上安全', '可疑連結'], '你收到訊息：「恭喜你中了新手機！立即點擊連結領獎！」你應該怎樣做？',
  ['不要點擊，告訴大人', '立即點擊領獎', '轉發給所有同學'], '突然說你中獎的連結多數是騙局。',
  'A message says: "You won a new phone! Click this link now to claim it!" What should you do?', ['Do not click; tell an adult', 'Click it at once', 'Forward it to the whole class'],
  'Surprise prize links are usually tricks.')
M('od-safe-photo-post', 2, ['網上安全', '個人資料'], '想把一張穿着校服、看到學校名字的相片放上網，最好先怎樣做？',
  ['先問爸爸媽媽，並遮住學校名字', '立即公開給所有人看', '加上自己的電話號碼'], '校服和校名會透露你在哪裏上學，放上網前要先問大人。',
  'You want to post a photo in your uniform with the school name showing. What should you do first?', ['Ask a parent, and hide the school name', 'Post it publicly straight away', 'Add your phone number'],
  'A uniform and school name show where you study, so check with an adult first.')
M('od-safe-bully', 1, ['網上安全', '網絡欺凌'], '有人在網上不停說你壞話，令你很不開心。你應該怎樣做？',
  ['告訴老師或家人', '罵回他', '自己忍着不說'], '把事情告訴信任的大人，他們會幫你；不要罵回去。',
  'Someone keeps posting mean things about you online and you feel upset. What should you do?', ['Tell a teacher or your family', 'Post mean things back', 'Keep it to yourself'],
  'Tell an adult you trust and they will help; do not fight back.')
M('od-safe-kind-comment', 1, ['網上安全', '禮貌'], '同學把他的畫作放上網。以下哪一句留言最有禮貌？',
  ['「顏色很漂亮！」', '「好難看！」', '「我畫得比你好。」'], '網上留言也要友善，像面對面說話一樣。',
  'A classmate posts their drawing online. Which comment is the kindest?', ['"Lovely colours!"', '"That looks awful!"', '"Mine is better than yours."'],
  'Be as kind online as you are face to face.')
M('od-safe-screen-time', 1, ['網上安全', '屏幕時間'], '用平板電腦玩了很久，眼睛很累。最好怎樣做？',
  ['休息一下，望望遠處', '把螢幕調得更亮', '再玩一個小時'], '用眼一段時間後要休息，望遠處讓眼睛放鬆。',
  'You have played on a tablet for a long time and your eyes feel tired. What is best?', ['Take a break and look far away', 'Make the screen brighter', 'Play for another hour'],
  'Rest your eyes now and then by looking at something far away.')
YN('od-safe-ask-download', 1, ['網上安全', '下載'], '在網上看到一個免費遊戲，下載前應該先問爸爸媽媽嗎？',
   '有些下載會帶有病毒或收費，先問大人最安全。', 'You find a free game online. Should you ask a parent before downloading it?',
   'Some downloads carry viruses or hidden costs, so asking first is safest.', True)
M('od-safe-logout', 2, ['網上安全', '帳戶'], '在學校電腦用完自己的帳戶，離開前應該做什麼？',
  ['登出帳戶', '把密碼寫在螢幕旁', '讓下一位同學繼續用'], '登出後，下一位用電腦的人就不能用你的帳戶。',
  'You have finished using your account on a school computer. What should you do before you leave?', ['Log out', 'Write your password next to the screen', 'Let the next pupil carry on using it'],
  'Logging out stops the next person from using your account.')
M('od-safe-real-news', 2, ['網上安全', '真假資訊'], '網上一段訊息說「明天全港放假！」怎樣知道是不是真的？',
  ['看學校或政府的正式通告', '看有多少人轉發', '相信第一個看到的訊息'], '要查看可信的來源；很多人轉發不等於是真的。',
  'An online message says "No school tomorrow for all of Hong Kong!" How can you check if it is true?', ['Look for the school\'s or government\'s official notice', 'See how many people shared it', 'Believe the first message you saw'],
  'Check a trusted source: lots of shares does not make it true.')
M('od-safe-webcam', 2, ['網上安全', '鏡頭'], '陌生人在網上要求你開鏡頭給他看。你應該怎樣做？',
  ['拒絕，並告訴大人', '立即開鏡頭', '開鏡頭但不說話'], '不要對陌生人開鏡頭，要告訴信任的大人。',
  'A stranger online asks you to switch on your camera. What do you do?', ['Say no and tell an adult', 'Switch it on', 'Switch it on but stay quiet'],
  'Never turn your camera on for strangers; tell an adult you trust.', fig=dev_webcam())
M('od-safe-personal-info', 1, ['網上安全', '個人資料'], '以下哪一樣是**不應該**在網上告訴陌生人的個人資料？',
  ['家裏的電話號碼', '最喜歡的顏色', '喜歡的卡通'], '電話號碼可以讓陌生人找到你，要保密。',
  'Which of these should you **not** tell a stranger online?', ['Your home phone number', 'Your favourite colour', 'Your favourite cartoon'],
  'A phone number lets a stranger reach you, so keep it private.')
M('od-safe-pop-up', 1, ['網上安全', '彈出視窗'], '螢幕突然彈出「你的電腦有病毒！立即按這裏！」最好怎樣做？',
  ['不要按，叫大人來看', '立即按下去', '輸入密碼'], '這類嚇人的彈出視窗多數是騙人點擊的陷阱。',
  'A pop-up suddenly says "Your computer has a virus! Click here now!" What is best?', ['Do not click; call an adult', 'Click it at once', 'Type in your password'],
  'Scary pop-ups like this are usually tricks to make you click.')
YN('od-safe-same-password', 2, ['網上安全', '密碼'], '所有帳戶都用同一個密碼，是安全的做法嗎？',
   '如果一個密碼被人知道，所有帳戶都會有危險，所以最好用不同的密碼。', 'Is it safe to use the same password for every account?',
   'If one password leaks, every account is in danger, so use different ones.', False)
M('od-safe-buy-game', 2, ['網上安全', '網上購物'], '遊戲問你要不要用爸爸的信用卡買寶物。你應該怎樣做？',
  ['先問爸爸，不要自己按', '立即按「購買」', '把信用卡號碼告訴朋友'], '網上買東西會用真錢，一定要先問家長。',
  'A game asks if you want to buy treasure with Dad\'s credit card. What do you do?', ['Ask Dad first; do not tap it yourself', 'Tap "Buy" at once', 'Tell a friend the card number'],
  'Online buying uses real money, so always ask a parent.')
M('od-safe-bedtime', 1, ['網上安全', '屏幕時間'], '睡覺前一小時，最好做什麼？',
  ['放下手機，看圖書', '玩手機遊戲', '看很刺激的影片'], '睡前少看螢幕，比較容易入睡。',
  'In the hour before bed, what is best?', ['Put the phone down and read a book', 'Play phone games', 'Watch exciting videos'], 'Less screen time before bed helps you fall asleep.')
M('od-safe-tell-who', 1, ['網上安全', '求助'], '在網上看到令你害怕的東西，應該告訴誰？',
  ['爸爸媽媽或老師', '網上不認識的人', '誰也不說'], '信任的大人可以幫你處理。',
  'You see something scary online. Who should you tell?', ['A parent or a teacher', 'Someone you do not know online', 'Nobody'], 'A trusted adult can help you deal with it.')
M('od-safe-capitals', 2, ['網上安全', '禮貌'], '在網上留言時全部用大楷字母，例如「HELLO!!!」，別人通常會覺得你在做什麼？',
  ['大聲呼喝', '小聲說話', '唱歌'], '網上全用大楷字母，好像在大叫，不太禮貌。',
  'Typing a message all in capitals, like "HELLO!!!", usually makes people feel you are:', ['Shouting', 'Whispering', 'Singing'],
  'All capitals reads like shouting, which is not polite.')
M('od-safe-copy-homework', 2, ['網上安全', '誠信'], '在網上找到一篇文章，直接當作自己的功課交出，這樣做對嗎？',
  ['不對，要用自己的話寫，並說明出處', '對，網上的東西可以隨便用', '對，只要改個題目'], '別人的作品要尊重，抄襲是不誠實的。',
  'You find an article online and hand it in as your own homework. Is that right?', ['No: write it in your own words and say where you found it', 'Yes: anything online is free to use', 'Yes, as long as you change the title'],
  'Respect other people\'s work; copying it as your own is not honest.')
M('od-safe-lock-screen', 2, ['網上安全', '裝置'], '為什麼手機要設定螢幕鎖（密碼或指紋）？',
  ['手機不見了，別人也打不開', '令手機充電更快', '令遊戲更好玩'], '螢幕鎖保護你的相片和訊息。',
  'Why set a screen lock (a code or fingerprint) on a phone?', ['If it is lost, others cannot open it', 'It charges faster', 'Games become more fun'], 'A screen lock protects your photos and messages.')
YN('od-safe-virus-email', 2, ['網上安全', '電郵'], '不認識的人寄來電郵，附件叫「好玩遊戲.exe」，你應該打開嗎？',
   '陌生人寄來的程式附件可能有病毒，不要打開。', 'An email from someone you do not know has an attachment called "fun-game.exe". Should you open it?',
   'Program attachments from strangers may carry viruses: do not open them.', False)

# ======================================================================================== 科技 everyday tech and AI
M('od-tech-qr', 1, ['科技', 'QR 碼'], '用手機鏡頭掃描圖中這種方格圖案，就可以打開網頁。它叫什麼？',
  ['QR 碼', '條碼尺', '指紋'], 'QR 碼把網址等資料變成黑白方格，手機一掃就讀到。',
  'You scan this square pattern with a phone camera to open a web page. What is it called?', ['A QR code', 'A ruler', 'A fingerprint'],
  'A QR code turns a web address into black and white squares that a phone can read.',
  fig=qr())
M('od-tech-octopus', 1, ['科技', '感應'], '拍八達通卡乘車時，卡和閘機之間用什麼交換資料？',
  ['無線感應', '電線', '紙條'], '卡和閘機靠近時用無線電波交換資料，不用插卡。',
  'When you tap an Octopus card at a gate, how do the card and gate swap information?', ['A wireless signal', 'A cable', 'A paper slip'], 'Held close, they exchange data by radio waves, with no plug needed.')
M('od-tech-gps', 1, ['科技', '定位'], '手機地圖知道你在哪裏，主要靠什麼？',
  ['衛星定位（GPS）', '指南針貼紙', '問路人'], '手機接收衛星訊號，計算出自己的位置。',
  'How does a phone\'s map mainly know where you are?', ['Satellite positioning (GPS)', 'A compass sticker', 'Asking people'], 'The phone picks up satellite signals to work out its position.')
M('od-tech-robot-vacuum', 2, ['科技', '感應器'], '吸塵機械人撞到牆會轉彎，它靠什麼知道撞到東西？',
  ['感應器', '喇叭', '遙控器上的燈'], '感應器偵測到碰撞，程式就叫它轉彎。',
  'A robot vacuum turns when it bumps a wall. How does it know it hit something?', ['A sensor', 'A speaker', 'A light on the remote'], 'A sensor feels the bump and the program tells it to turn.')
M('od-tech-auto-door', 1, ['科技', '感應器'], '商場的自動門看到有人走近就會打開。門上的是什麼？',
  ['感應器', '打印機', '耳機'], '感應器偵測到有人靠近，就叫門打開。',
  'A shopping-centre door opens when someone walks up. What does the door have?', ['A sensor', 'A printer', 'Headphones'], 'A sensor notices someone close by and the door opens.')
M('od-tech-ai-mistake', 1, ['科技', '人工智能'], '人工智能（AI）回答問題時，一定不會錯嗎？',
  ['不一定，有時也會錯，要自己查證', '一定不會錯', '只會在晚上出錯'], 'AI 也會出錯，重要的事要再查證。',
  'When an AI answers a question, is it always right?', ['No: it can be wrong, so check for yourself', 'Yes, always', 'It is only wrong at night'], 'AI can make mistakes, so check important things.')
M('od-tech-ai-learn', 2, ['科技', '人工智能'], '電腦看了很多貓和狗的相片後，學會分辨貓和狗。這叫什麼？',
  ['機器學習', '打印', '充電'], 'AI 從大量例子中學習，這叫機器學習。',
  'After seeing many photos of cats and dogs, a computer learns to tell them apart. This is called:', ['Machine learning', 'Printing', 'Charging'],
  'An AI learning from lots of examples is machine learning.')
M('od-tech-ai-voice', 1, ['科技', '人工智能'], '你對手機說「明天天氣怎樣？」，手機會回答你。這用到了什麼？',
  ['語音辨識', '打印機', '滑鼠'], '手機聽懂你說的話，這是語音辨識。',
  'You ask your phone "What is the weather tomorrow?" and it answers. What is it using?', ['Speech recognition', 'A printer', 'A mouse'], 'The phone understands your speech: that is speech recognition.')
M('od-tech-ai-art', 2, ['科技', '人工智能'], '用 AI 畫了一幅畫交美術功課，最好怎樣做？',
  ['先問老師可不可以，並說明用了 AI', '說是自己親手畫的', '偷偷交，不告訴任何人'], '用 AI 要誠實說明，並跟從老師的要求。',
  'You made a picture with AI for art homework. What is best?', ['Ask the teacher if it is allowed and say you used AI', 'Say you drew it by hand', 'Hand it in secretly'],
  'Be honest when you use AI and follow your teacher\'s rules.')
M('od-tech-ebin', 2, ['科技', '環保'], '舊手機壞了，最環保的處理方法是？',
  ['送到電子廢物回收點', '丟進普通垃圾桶', '丟進海裏'], '電子廢物有可回收的金屬，也有有害物質，要交到回收點。',
  'An old phone is broken. What is the greenest way to get rid of it?', ['Take it to an e-waste collection point', 'Put it in the normal bin', 'Throw it in the sea'],
  'E-waste has metals to recycle and harmful parts, so it goes to a collection point.')
M('od-tech-cloud', 2, ['科技', '雲端'], '把相片存到「雲端」，相片其實放在哪裏？',
  ['網上的伺服器電腦', '天上的雲', '滑鼠裏面'], '「雲端」是指網上公司的伺服器，不是真的雲。',
  'If you save photos "in the cloud", where are they really?', ['On server computers on the internet', 'In the clouds in the sky', 'Inside the mouse'],
  '"The cloud" means companies\' servers on the internet, not real clouds.')
M('od-tech-email-at', 1, ['科技', '電郵'], '電郵地址中間一定有哪一個符號？',
  ['@', '#', '%'], '電郵地址好像 name@school.edu.hk，中間有 @。',
  'Which symbol is always in the middle of an email address?', ['@', '#', '%'], 'An email address looks like name@school.edu.hk, with @ in the middle.')
M('od-tech-search', 1, ['科技', '搜尋'], '想在網上找「大熊貓吃什麼」的資料，最好在搜尋器輸入什麼？',
  ['大熊貓 食物', '你好', '動物園地址'], '用簡短的關鍵字搜尋，最快找到答案。',
  'You want to find out what giant pandas eat. What is best to type into a search engine?', ['giant panda food', 'hello', 'zoo address'], 'Short key words find the answer fastest.')
M('od-tech-battery', 1, ['科技', '電池'], '手機螢幕右上角的電池圖示只剩一格，代表什麼？',
  ['電量快用完，要充電', '手機壞了', '沒有 Wi-Fi'], '電池圖示顯示剩下多少電。',
  'The battery icon at the top of a phone shows only one bar. What does it mean?', ['The battery is nearly empty: charge it', 'The phone is broken', 'There is no Wi-Fi'], 'The battery icon shows how much charge is left.',
  fig=svg(200, 90, rect(30, 20, 130, 50, fill=BG2, rx=8) + rect(160, 35, 12, 20, fill='currentColor', stroke='none', rx=2) + rect(40, 30, 24, 30, fill=RED, stroke='none', rx=3)))
M('od-tech-wifi-bars', 1, ['科技', '網絡'], '圖中 Wi-Fi 圖示只有一格亮，代表什麼？',
  ['訊號很弱', '訊號很強', '電池滿了'], '亮的格數越多，訊號越強；只有一格就是很弱。',
  'Only one bar of the Wi-Fi icon is lit. What does it mean?', ['The signal is weak', 'The signal is strong', 'The battery is full'], 'More lit bars mean a stronger signal; one bar is weak.',
  fig=svg(160, 120, circ(80, 100, 8, fill=GOLD, stroke='none', sw=0) + ''.join(path('M%s %s A%s %s 0 0 1 %s %s' % (80 - r, 100 - r * .2, r, r, 80 + r, 100 - r * .2), stroke=GOLD if r == 30 else GREY, sw=8) for r in (30, 52, 74))))

# ======================================================================================== 數學 logic and maths
M('od-math-gold', 1, ['數學', '加減'], '你有 300 金幣，建一座 120 金幣的塔，還剩多少金幣？',
  ['180', '200', '420'], '300 − 120 = 180。', 'You have 300 gold and build a tower for 120. How much gold is left?', ['180', '200', '420'], '300 − 120 = 180.')
M('od-math-towers', 1, ['數學', '乘除'], '每座塔要 80 金幣。用 240 金幣最多可以建多少座？',
  ['3 座', '2 座', '4 座'], '240 ÷ 80 = 3。', 'Each tower costs 80 gold. How many can you build with 240 gold?', ['3', '2', '4'], '240 ÷ 80 = 3.')
M('od-math-time', 2, ['數學', '時間'], '下載一個遊戲要 15 分鐘。3:50 開始下載，幾點完成？',
  ['4:05', '4:15', '3:65'], '3:50 加 10 分鐘是 4:00，再加 5 分鐘是 4:05。',
  'A game takes 15 minutes to download. It starts at 3:50. When does it finish?', ['4:05', '4:15', '3:65'], '3:50 plus 10 minutes is 4:00, plus 5 more is 4:05.')
M('od-math-photos', 2, ['數學', '乘除'], '每頁可以放 6 張相片，一共有 30 張相片，要多少頁？',
  ['5 頁', '6 頁', '24 頁'], '30 ÷ 6 = 5。', 'Each page holds 6 photos. You have 30 photos. How many pages?', ['5', '6', '24'], '30 ÷ 6 = 5.')
M('od-math-battery', 2, ['數學', '百分比'], '平板電腦電量是 100%，每玩 1 小時用去 25%。玩了 2 小時後，還剩多少電？',
  ['50%', '75%', '25%'], '2 小時用去 50%，100% − 50% = 50%。',
  'A tablet starts at 100% and uses 25% each hour of play. How much is left after 2 hours?', ['50%', '75%', '25%'], 'Two hours use 50%, and 100% − 50% = 50%.')
M('od-math-logic-tallest', 2, ['數學', '邏輯'], '小明比小強高，小強比小美高。誰最高？',
  ['小明', '小強', '小美'], '小明 > 小強 > 小美，所以小明最高。',
  'Ming is taller than Keung, and Keung is taller than Mei. Who is tallest?', ['Ming', 'Keung', 'Mei'], 'Ming > Keung > Mei, so Ming is tallest.')
M('od-math-logic-odd', 1, ['數學', '邏輯'], '哪一樣與其他兩樣不同類？',
  ['香蕉', '鍵盤', '滑鼠'], '鍵盤和滑鼠都是電腦裝置，香蕉是水果。',
  'Which one does not belong with the others?', ['Banana', 'Keyboard', 'Mouse'], 'A keyboard and a mouse are computer devices; a banana is fruit.')
M('od-math-logic-odd2', 1, ['數學', '邏輯'], '哪一個數字與其他兩個不同類？',
  ['7', '4', '10'], '4 和 10 是雙數，7 是單數。', 'Which number does not belong with the others?', ['7', '4', '10'], '4 and 10 are even; 7 is odd.')
M('od-math-half', 1, ['數學', '分數'], '一個 64 GB 的 USB 手指用了一半，用了多少 GB？',
  ['32 GB', '16 GB', '60 GB'], '64 的一半是 32。', 'A 64 GB USB stick is half full. How many GB are used?', ['32 GB', '16 GB', '60 GB'], 'Half of 64 is 32.')
M('od-math-score', 1, ['數學', '加減'], '答對一題得 10 分。答對了 7 題，得多少分？',
  ['70', '17', '700'], '7 × 10 = 70。', 'Each right answer scores 10. You got 7 right. What is your score?', ['70', '17', '700'], '7 × 10 = 70.')
M('od-math-logic-boxes', 2, ['數學', '邏輯'], '紅盒比藍盒重，藍盒比綠盒重。哪一個盒最輕？',
  ['綠盒', '藍盒', '紅盒'], '紅 > 藍 > 綠，所以綠盒最輕。',
  'The red box is heavier than the blue box, and the blue box is heavier than the green box. Which is lightest?', ['Green', 'Blue', 'Red'], 'Red > blue > green, so green is lightest.')
M('od-math-pixels', 2, ['數學', '乘除'], '一幅像素畫闊 8 格、高 8 格，一共有多少格？',
  ['64', '16', '88'], '8 × 8 = 64。', 'A pixel picture is 8 squares wide and 8 high. How many squares altogether?', ['64', '16', '88'], '8 × 8 = 64.',
  fig=svg(180, 180, ''.join(rect(10 + x * 20, 10 + y * 20, 20, 20, fill=[BG2, GOLD, RED][((x - 3.5) ** 2 + (y - 3.5) ** 2 < 6) + ((x - 3.5) ** 2 + (y - 3.5) ** 2 < 2)], stroke=GREY, sw=1, rx=0) for y in range(8) for x in range(8))))
M('od-math-logic-true', 2, ['數學', '邏輯'], '「所有貓都有尾巴。咪咪是一隻貓。」那麼……',
  ['咪咪有尾巴', '咪咪沒有尾巴', '咪咪是一隻狗'], '所有貓都有尾巴，咪咪是貓，所以咪咪有尾巴。',
  '"All cats have tails. Mimi is a cat." So...', ['Mimi has a tail', 'Mimi has no tail', 'Mimi is a dog'], 'Every cat has a tail and Mimi is a cat, so Mimi has a tail.')
M('od-math-coins', 1, ['數學', '加減'], '打倒一隻怪物得 6 金幣。打倒 5 隻，得多少金幣？',
  ['30', '11', '25'], '6 × 5 = 30。', 'Each monster defeated gives 6 gold. You defeat 5. How much gold?', ['30', '11', '25'], '6 × 5 = 30.')

# ======================================================================================== 積木 block programs and the robot grid
def p_walk3(l): return [('start', T(l, '當按下開始', 'When start is pressed')), ('loop', T(l, '重複 3 次', 'Repeat 3 times'), [('do', T(l, '向前走 2 格', 'Move forward 2'))])]
M('od-blk-walk-6', 1, ['積木', '重複'], '這個程式完成後，機械人一共向前走了多少格？',
  ['6 格', '5 格', '3 格'], '每次走 2 格，重複 3 次，2 × 3 = 6。',
  'After this program runs, how many squares has the robot moved forward?', ['6', '5', '3'], 'Two squares each time, three times: 2 × 3 = 6.', fig=bfig(p_walk3))

def p_say(l): return [('start', T(l, '當按下開始', 'When start is pressed')), ('say', T(l, '說「你好」', 'Say "Hello"')), ('say', T(l, '說「再見」', 'Say "Bye"'))]
M('od-blk-say-order', 1, ['積木', '次序'], '這個程式會先說什麼？',
  ['你好', '再見', '兩句一起說'], '程式由上而下逐塊執行，所以先說「你好」。',
  'What does this program say first?', ['Hello', 'Bye', 'Both at once'], 'Blocks run from top to bottom, so "Hello" comes first.', fig=bfig(p_say))

def p_star(l): return [('start', T(l, '當按下開始', 'When start is pressed')), ('loop', T(l, '重複 4 次', 'Repeat 4 times'), [('do', T(l, '畫一粒星', 'Draw a star')), ('do', T(l, '向右走 1 格', 'Move right 1'))])]
M('od-blk-stars', 1, ['積木', '重複'], '這個程式會畫出多少粒星？',
  ['4 粒', '1 粒', '8 粒'], '「畫一粒星」在重複 4 次裏面，所以畫 4 粒。',
  'How many stars does this program draw?', ['4', '1', '8'], '"Draw a star" is inside "repeat 4 times", so 4 stars.', fig=bfig(p_star))

def p_steps(l): return [('start', T(l, '當按下開始', 'When start is pressed')), ('loop', T(l, '重複 2 次', 'Repeat 2 times'), [('do', T(l, '跳一下', 'Jump')), ('do', T(l, '拍手一下', 'Clap'))]), ('do', T(l, '揮手一下', 'Wave'))]
M('od-blk-claps', 2, ['積木', '重複'], '這個程式中，拍手一共做了多少次？',
  ['2 次', '3 次', '1 次'], '拍手在重複 2 次裏面；揮手在外面，只做一次。',
  'How many times does this program clap?', ['2', '3', '1'], 'Clap is inside "repeat 2 times"; wave is outside and runs once.', fig=bfig(p_steps))
M('od-blk-wave', 2, ['積木', '重複'], '這個程式中，「揮手」做了多少次？',
  ['1 次', '2 次', '3 次'], '揮手不在重複積木裏面，所以只做一次。',
  'How many times does this program wave?', ['1', '2', '3'], 'Wave is not inside the repeat block, so it runs once.', fig=bfig(p_steps))

def p_if(l): return [('start', T(l, '當按下開始', 'When start is pressed')), ('if', T(l, '如果 下雨', 'If it is raining'), [('do', T(l, '打開雨傘', 'Open the umbrella'))]), ('do', T(l, '去學校', 'Go to school'))]
M('od-blk-if-sunny', 2, ['積木', '如果'], '今天天晴。這個程式會做什麼？',
  ['只去學校', '打開雨傘，再去學校', '什麼都不做'], '「如果下雨」不成立，所以跳過打開雨傘，直接去學校。',
  'Today is sunny. What does this program do?', ['Just goes to school', 'Opens the umbrella, then goes to school', 'Nothing at all'],
  '"If it is raining" is not true, so it skips the umbrella and goes to school.', fig=bfig(p_if))
YN('od-blk-if-rain', 1, ['積木', '如果'], '今天下雨。這個程式會打開雨傘嗎？', '下雨時「如果」的條件成立，所以會打開雨傘。',
   'Today it is raining. Will this program open the umbrella?', 'When it rains the "if" is true, so the umbrella opens.', True, fig=bfig(p_if))

def p_turn(l): return [('start', T(l, '當按下開始', 'When start is pressed')), ('loop', T(l, '重複 4 次', 'Repeat 4 times'), [('do', T(l, '向前走 3 格', 'Move forward 3')), ('do', T(l, '向右轉 90°', 'Turn right 90°'))])]
M('od-blk-square', 2, ['積木', '重複'], '機械人一邊走一邊畫線。這個程式會畫出什麼形狀？',
  ['正方形', '三角形', '一條直線'], '走 3 格再轉 90°，做 4 次，四條邊一樣長，就是正方形。',
  'The robot draws a line as it moves. What shape does this program draw?', ['A square', 'A triangle', 'A straight line'],
  'Move 3 then turn 90°, four times: four equal sides make a square.', fig=bfig(p_turn))

def p_count(l): return [('start', T(l, '當按下開始', 'When start is pressed')), ('do', T(l, '分數 = 0', 'score = 0')), ('loop', T(l, '重複 5 次', 'Repeat 5 times'), [('do', T(l, '分數 加 2', 'add 2 to score'))])]
M('od-blk-score', 2, ['積木', '變數'], '程式完成後，分數是多少？',
  ['10', '7', '2'], '由 0 開始，每次加 2，加 5 次：0 + 2 × 5 = 10。',
  'When the program ends, what is the score?', ['10', '7', '2'], 'Starting at 0 and adding 2 five times: 0 + 2 × 5 = 10.', fig=bfig(p_count))

def p_bug(l): return [('start', T(l, '當按下開始', 'When start is pressed')), ('do', T(l, '把雪糕放進碗', 'Put ice cream in the bowl')), ('do', T(l, '拿一隻碗', 'Get a bowl'))]
M('od-blk-bug', 2, ['積木', '除錯'], '這個程式有一個「臭蟲」（bug）。怎樣改正？',
  ['把「拿一隻碗」移到最前', '刪除「當按下開始」', '加多一隻碗'], '要先拿碗，才可以把雪糕放進去，交換兩塊積木就對了。',
  'This program has a bug. How do you fix it?', ['Move "Get a bowl" to the top', 'Delete "When start is pressed"', 'Add another bowl'],
  'You need the bowl before the ice cream goes in, so swap those two blocks.', fig=bfig(p_bug))

def p_lamp(l): return [('start', T(l, '當按下開始', 'When start is pressed')), ('if', T(l, '如果 天黑了', 'If it is dark'), [('do', T(l, '開燈', 'Turn the light on'))])]
M('od-blk-lamp', 1, ['積木', '如果'], '這是智能燈的程式。中午太陽很猛時，燈會怎樣？',
  ['不會開', '會開', '一閃一閃'], '中午不是天黑，條件不成立，所以不開燈。',
  'This is a smart lamp\'s program. At noon, when the sun is bright, what does the lamp do?', ['Stays off', 'Turns on', 'Flashes'],
  'At noon it is not dark, so the "if" is not true and the light stays off.', fig=bfig(p_lamp))

M('od-grid-path', 1, ['積木', '方向'], '機械人（藍色）要走到星星。哪一組指令正確？',
  ['→ → →', '↑ → →', '→ → ↓'], '星星在同一行的右邊 3 格，向右走 3 次就到。',
  'The blue robot must reach the star. Which commands are right?', ['→ → →', '↑ → →', '→ → ↓'], 'The star is 3 squares to the right on the same row.',
  fig=grid(4, 2, (0, 1), (3, 1)))
M('od-grid-path2', 2, ['積木', '方向'], '機械人要走到星星。哪一組指令正確？',
  ['→ → ↑ ↑', '↑ ↑ ↑ →', '→ ↑ ↑ ↑'], '星星在右邊 2 格、上面 2 格。',
  'The robot must reach the star. Which commands are right?', ['→ → ↑ ↑', '↑ ↑ ↑ →', '→ ↑ ↑ ↑'], 'The star is 2 squares right and 2 squares up.',
  fig=grid(4, 3, (0, 2), (2, 0)))
M('od-grid-wall', 2, ['積木', '方向'], '棕色格是牆，不能走。機械人要怎樣走到星星？',
  ['↑ → → → ↓', '→ → →', '↑ → → ↓'], '牆擋住下面一行，要先向上，向右走 3 格繞過去，再向下。',
  'Brown squares are walls. How does the robot reach the star?', ['↑ → → → ↓', '→ → →', '↑ → → ↓'], 'The walls block the bottom row, so go up, right 3 squares past them, then down.',
  fig=grid(4, 3, (0, 2), (3, 2), walls=((1, 2), (2, 2))))
M('od-grid-count', 1, ['積木', '方向'], '機械人最少要走多少步才到星星？（每步一格，不可斜行）',
  ['4 步', '3 步', '5 步'], '向右 3 格，再向下 1 格，共 4 步。',
  'What is the fewest steps the robot needs to reach the star? (One square a step, no diagonals.)', ['4', '3', '5'], '3 squares right and 1 down make 4 steps.',
  fig=grid(4, 2, (0, 0), (3, 1)))
M('od-grid-where', 2, ['積木', '方向'], '機械人由圖中位置走「→ → ↓」。它最後到了哪裏？',
  ['星星', '起點', '牆上'], '向右 2 格到達星星上面，再向下 1 格就是星星。',
  'From where it stands, the robot moves "→ → ↓". Where does it end up?', ['On the star', 'Back at the start', 'In a wall'], 'Two right puts it above the star, and one down lands on it.',
  fig=grid(3, 2, (0, 0), (2, 1)))


out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'openday-questions.json')
ids = [q['id'] for q in Q]
assert len(ids) == len(set(ids)), 'duplicate ids'
with open(out, 'w', encoding='utf-8') as f:
    json.dump({'source': 'Cinderwatch Open Day questions (original primary-level ICT questions, written for this game)', 'count': len(Q), 'questions': Q}, f, ensure_ascii=False, indent=1)
print('wrote', len(Q), 'questions (%d with figures) to %s' % (sum(1 for q in Q if 'fig' in q or 'fig' in q['zh']), out))
