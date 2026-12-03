#!/usr/bin/env python3
"""Workbook-aligned questions for Cinderwatch, slice a2 (Compulsory Part A, chapters 4-6 + integrated).

Every question here is ORIGINAL: written for this game in our own words, with our own scenarios,
numbers, data tables, code and options. The exercise lists of a set of HKDSE ICT workbooks were used
only as a coverage checklist (which concept or skill each item tests, and at what level); no stem,
option, passage, table, dataset, code or figure was copied, translated or traced from them.
Every diagram is our own inline SVG drawn below.

Writes data/questions-extra3-a2.json in the same shape as data/questions-extra2.json.
Ids: x-a4-..., x-a5-..., x-a6-... (Compulsory A chapter 4, 5, 6) and x-ai-... (Part A integrated).

Kinds: 'm' multiple choice (a = index), 'f' fill in (a = accepted answers),
'm' with yn: True = yes/no or TRUE/FALSE question shown as two big buttons.
"""
import hashlib, json, os, re
from html import escape

Q = []


def M(id, t, d, tags, zs, zo, zx, es, eo, ex, a, fig=None):
    # The game shows options in the order given, so spread the right answer over A-D with a fixed,
    # id-based rotation (stable across runs). None of these options depend on their position.
    n = len(zo)
    r = int(hashlib.md5(id.encode('utf-8')).hexdigest(), 16) % n
    zo, eo, a = zo[r:] + zo[:r], eo[r:] + eo[:r], (a - r) % n
    q = {'id': id, 't': t, 'd': d, 'k': 'm', 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': a}
    Q.append(q); setfig(q, fig); return q


def F(id, t, d, tags, zs, zx, es, ex, a, fig=None):
    q = {'id': id, 't': t, 'd': d, 'k': 'f', 'tags': tags, 'zh': {'s': zs, 'x': zx}, 'en': {'s': es, 'x': ex}, 'a': a}
    Q.append(q); setfig(q, fig); return q


def YN(id, t, d, tags, zs, zx, es, ex, yes, tf=False, fig=None):
    zo, eo = (['TRUE', 'FALSE'], ['TRUE', 'FALSE']) if tf else (['是', '否'], ['Yes', 'No'])
    q = {'id': id, 't': t, 'd': d, 'k': 'm', 'yn': True, 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': 0 if yes else 1}
    Q.append(q); setfig(q, fig); return q


def code(s):
    return '\n\n```text\n' + s.strip('\n') + '\n```'


def setfig(q, fig):
    """fig is one SVG string (language-neutral) or a (zh_svg, en_svg) pair."""
    if not fig: return
    if isinstance(fig, tuple): q['zh']['fig'], q['en']['fig'] = fig
    else: q['fig'] = fig


# ---------------------------------------------------------------- figure helpers (our own drawings)
GOLD, BLUE, GREEN, RED, BOX, BOX2 = '#e8b04a', '#6fb3ff', '#8fd46a', '#ff7a5a', '#1d2130', '#151925'
NUMLIKE = re.compile(r'^[-+−]?\$?[\d,]*\.?\d+%?$|^\d{1,2}/\d{1,2}/\d{4}$|^[-−]?\d[\d.]*E[+-]\d+$')


def svg(w, h, body):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif" font-size="14">%s</svg>' % (w, h, body)


def txt(x, y, s, anchor=None, fill='currentColor', extra=''):
    a = ' text-anchor="%s"' % anchor if anchor else ''
    return '<text x="%g" y="%g" fill="%s"%s%s>%s</text>' % (x, y, fill, a, extra, escape(str(s), quote=False))


def grid(widths, rows, letters=None, row0=None, head=False, hl=(), align=None):
    """A spreadsheet (letters + row numbers) or a database table (head=True, no letters/numbers).
    rows: list of row lists; '' = empty cell. hl: (row_index, col_index) cells to outline in gold.
    align: optional per-column 'l'/'r'/'c'; otherwise numbers/dates go right and text left."""
    RH, LH = 24, 22
    x0 = 1 + (30 if row0 is not None else 0)
    y0 = 1 + (LH if letters else 0)
    W = x0 + sum(widths) + 1
    H = y0 + RH * len(rows) + 1
    b = ['<rect x="1" y="1" width="%d" height="%d" fill="%s"/>' % (W - 2, H - 2, BOX)]
    if letters:
        b.append('<rect x="1" y="1" width="%d" height="%d" fill="%s"/>' % (W - 2, LH, BOX2))
    if row0 is not None:
        b.append('<rect x="1" y="1" width="30" height="%d" fill="%s"/>' % (H - 2, BOX2))
    if head:
        b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (x0, y0, W - 1 - x0, RH, BOX2))
    d = []
    for i in range(len(rows) + (1 if letters else 0)):
        yy = y0 + RH * i if letters or i else None
        if yy is not None and yy > 1: d.append('M1 %dH%d' % (yy, W - 1))
    xs, xx = [], x0
    for w in widths:
        xs.append(xx); xx += w
    for xv in xs:
        if xv > 1: d.append('M%d 1V%d' % (xv, H - 1))
    b.append('<path d="%s" stroke="currentColor" stroke-opacity=".35" fill="none"/>' % ''.join(d))
    b.append('<rect x="1" y="1" width="%d" height="%d" fill="none" stroke="currentColor" stroke-opacity=".6"/>' % (W - 2, H - 2))
    if letters:
        for c, L in enumerate(letters):
            b.append(txt(xs[c] + widths[c] / 2, 1 + 16, L, 'middle', extra=' fill-opacity=".75"'))
    if row0 is not None:
        for r in range(len(rows)):
            b.append(txt(16, y0 + RH * r + 17, row0 + r, 'middle', extra=' fill-opacity=".75"'))
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            if v is None or v == '': continue
            v = str(v)
            how = (align[c] if align else None) or ('r' if NUMLIKE.match(v) else 'l')
            if head and r == 0: how = 'l' if not align else how
            y = y0 + RH * r + 17
            fill = GOLD if head and r == 0 else 'currentColor'
            if how == 'r': b.append(txt(xs[c] + widths[c] - 6, y, v, 'end', fill))
            elif how == 'c': b.append(txt(xs[c] + widths[c] / 2, y, v, 'middle', fill))
            else: b.append(txt(xs[c] + 6, y, v, None, fill))
    for (r, c) in hl:
        b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="2.5"/>' % (xs[c], y0 + RH * r, widths[c], RH, GOLD))
    if W < 420:  # keep narrow grids from being blown up: centre them on a 420-wide canvas
        return svg(420, H, '<g transform="translate(%d 0)">%s</g>' % ((420 - W) // 2, ''.join(b)))
    return svg(W, H, ''.join(b))


def sheet(widths, rows, row0=1, hl=(), align=None):
    return grid(widths, rows, letters='ABCDEFGHIJ'[:len(widths)], row0=row0, hl=hl, align=align)


def table(widths, rows, hl=(), align=None):
    return grid(widths, rows, head=True, hl=hl, align=align)


def wave_fig(lang):
    """An analogue wave sampled at regular times and rounded to 8 numbered levels (0-7)."""
    import math
    X0, Y0, DX, DY = 60, 226, 40, 26
    f = lambda t: 3.6 + 2.9 * math.sin(t * 0.62 + 0.4) + 0.5 * math.sin(t * 1.7)
    b = []
    for lv in range(8):
        y = Y0 - DY * lv
        b.append('<path d="M%d %dH%d" stroke="currentColor" stroke-opacity=".2"/>' % (X0, y, X0 + DX * 10))
        b.append(txt(X0 - 10, y + 5, lv, 'end', extra=' fill-opacity=".75"'))
    b.append('<path d="M%d %dH%d M%d %dV%d" stroke="currentColor" stroke-opacity=".7"/>' % (X0, Y0, X0 + DX * 10 + 6, X0, Y0, Y0 - DY * 7 - 8))
    pts = ['%.1f %.1f' % (X0 + DX * t / 10.0, Y0 - DY * f(t / 10.0)) for t in range(0, 101)]
    b.append('<path d="M%s" stroke="%s" stroke-width="2" fill="none"/>' % (' L'.join(pts), BLUE))
    for i in range(1, 10):
        v = f(i); q = int(round(v)); x = X0 + DX * i
        b.append('<path d="M%d %dV%d" stroke="currentColor" stroke-dasharray="3 3" stroke-opacity=".55"/>' % (x, Y0, Y0 - DY * 7))
        b.append('<circle cx="%d" cy="%.1f" r="5" fill="%s"/>' % (x, Y0 - DY * q, GOLD))
    lab = {'zh': ('時間', '級別'), 'en': ('time', 'level')}[lang]
    b.append(txt(X0 + DX * 10 + 6, Y0 + 20, lab[0] + ' →', 'end', extra=' fill-opacity=".75"'))
    b.append(txt(X0 - 10, 16, lab[1], 'middle', extra=' fill-opacity=".75"'))
    return svg(480, 252, ''.join(b))


def dialog_fig(lang, title, rows, buttons):
    """A simple settings dialog: title bar, label/value rows, two buttons."""
    W, H = 420, 64 + 36 * len(rows) + 46
    b = ['<rect x="1" y="1" width="%d" height="%d" rx="6" fill="%s" stroke="currentColor" stroke-opacity=".6"/>' % (W - 2, H - 2, BOX),
         '<rect x="1" y="1" width="%d" height="34" rx="6" fill="%s"/>' % (W - 2, BOX2),
         txt(16, 23, title, fill=GOLD)]
    for i, (k, v) in enumerate(rows):
        y = 52 + 36 * i
        b.append(txt(24, y + 19, k))
        b.append('<rect x="200" y="%d" width="190" height="28" rx="3" fill="%s" stroke="currentColor" stroke-opacity=".5"/>' % (y, BOX2))
        b.append(txt(212, y + 19, v))
        b.append('<path d="M370 %dl6 7l6-7" stroke="currentColor" fill="none"/>' % (y + 11))
    by = H - 44
    for j, lb in enumerate(buttons):
        x = W - 200 + 96 * j
        b.append('<rect x="%d" y="%d" width="84" height="30" rx="4" fill="%s" stroke="%s"/>' % (x, by, BOX2, GOLD if j == 0 else 'currentColor'))
        b.append(txt(x + 42, by + 20, lb, 'middle'))
    return svg(W, H, ''.join(b))


def pivot_fig(names, rows_item, values_item):
    """Pivot-table field areas (Filters / Columns / Rows / Values) with the chosen fields as chips."""
    content = {2: rows_item, 3: values_item}
    b = []
    for i, nm in enumerate(names):
        x, y = 10 + 215 * (i % 2), 10 + 95 * (i // 2)
        b.append('<rect x="%d" y="%d" width="205" height="85" rx="5" fill="%s" stroke="currentColor" stroke-opacity=".5"/>' % (x, y, BOX))
        b.append(txt(x + 10, y + 22, nm, fill=GOLD))
        if i in content:
            b.append('<rect x="%d" y="%d" width="185" height="30" rx="4" fill="%s" stroke="%s"/>' % (x + 10, y + 40, BOX2, BLUE))
            b.append(txt(x + 20, y + 60, content[i]))
    return svg(440, 200, ''.join(b))


# ================================================================ A  Information processing
# ---------------------------------------------------------------- Chapter 4: multimedia elements and digitalization
M("x-a4-mm-elements", 'A', 1, ['多媒體元素'], "以下哪一組**全部**都是多媒體元素？",
  ["文字、音訊和動畫", "文字、音訊和電腦程式", "圖像、視訊和檔案夾", "音訊、視訊和網頁瀏覽器"],
  "多媒體元素包括文字、圖像、音訊、視訊和動畫；電腦程式、檔案夾和瀏覽器是用來處理或播放內容的軟件／結構，本身不是多媒體元素。",
  "Which list contains **only** multimedia elements?",
  ["Text, audio and animation", "Text, audio and a software program", "Image, video and a file folder", "Audio, video and a web browser"],
  "Multimedia elements are text, image, audio, video and animation; a program, a folder and a browser are software or storage structures that handle content, not multimedia elements themselves.", 0)
M("x-a4-mm-drawback", 'A', 1, ['多媒體元素'], "老師把只有文字的筆記改成附有動畫和旁白的簡報。以下哪一項是這個改動的**缺點**？",
  ["檔案需要多得多的儲存空間", "學生較易理解複雜的過程", "更能吸引學生的注意", "動畫有助學生記住內容"],
  "加入動畫和聲音能吸引注意、幫助理解和記憶，但檔案會大得多；「佔用較少儲存空間」並不是多媒體的優點。",
  "A teacher turns text-only notes into slides with animations and narration. Which is a **drawback** of this change?",
  ["The file needs much more storage", "Students understand complex processes more easily", "It catches students' attention better", "The animations help students remember the content"],
  "Animation and sound attract attention and help understanding and memory, but the file becomes much bigger; saving storage is not an advantage of multimedia.", 0)
YN("x-a4-txt-image", 'A', 1, ['文件格式'], "純文字（TXT）檔案可以內嵌一張相片嗎？",
   "不可以。TXT 只儲存純文字字元，不能包含圖像或格式；RTF、DOCX 和 PDF 則可以內嵌圖像。",
   "Can a plain-text (TXT) file contain an embedded photo?",
   "No. TXT stores plain characters only, with no images or formatting; RTF, DOCX and PDF can hold embedded images.", False)
M("x-a4-pdf-not-adv", 'A', 2, ['文件格式'], "以下哪一項**不是** PDF 相對於 DOCX 的優點？",
  ["收件人可以隨意修改文件內的文字", "字型嵌入檔案內，版面在不同電腦上看起來一樣", "可設定開啟密碼或禁止列印", "可加入讓讀者填寫的表格欄位"],
  "PDF 能嵌入字型保留版面、提供密碼及列印限制等保安設定，亦支援可填寫的表格；但 PDF 不方便編輯，容易修改反而是 DOCX 的特點。",
  "Which is **not** an advantage of PDF over DOCX?",
  ["Receivers can freely edit the text in the document", "Fonts are embedded, so the layout looks the same on any computer", "It can require a password to open or block printing", "It can include form fields for readers to fill in"],
  "PDF embeds fonts to keep the layout, supports passwords and print restrictions, and can hold fillable forms; but it is hard to edit — easy editing is a strength of DOCX.", 0)
M("x-a4-rtf", 'A', 2, ['文件格式'], "老師要發出一份含**粗體字**和不同字型大小的文件，並希望任何平台上的各種文書處理軟件都能開啟。最合適的格式是：",
  ["RTF", "TXT", "DOCX"],
  "RTF 能保留基本格式，而且幾乎所有平台的文書處理軟件都能開啟；TXT 不能保留粗體等格式，DOCX 則未必每個軟件都支援。",
  "A teacher sends a document with **bold** text and different font sizes, and wants every word processor on every platform to open it. The most suitable format is:",
  ["RTF", "TXT", "DOCX"],
  "RTF keeps basic formatting and almost every word processor on any platform can open it; TXT loses formatting such as bold, and not every program supports DOCX.", 0)
M("x-a4-vector-true", 'A', 1, ['點陣圖', '向量圖形'], "以下哪一項關於圖像的描述是正確的？",
  ["向量圖形放大後仍然清晰", "向量圖形的解像度以像素量度", "色彩深度是點陣圖的像素總數", "點陣圖放大多少倍都不會失真"],
  "向量圖形記錄點、線和曲線的數學描述，可任意縮放；色彩深度是每個像素所用的位元數，不是像素總數；點陣圖放大後會出現鋸齒。",
  "Which statement about images is correct?",
  ["A vector graphic stays sharp when enlarged", "A vector graphic's resolution is measured in pixels", "Colour depth is the total number of pixels in a bitmap", "A bitmap stays sharp however much it is enlarged"],
  "Vector graphics store points, lines and curves as maths, so they scale freely; colour depth is the number of bits per pixel, not the pixel count; enlarged bitmaps become blocky.", 0)
YN("x-a4-same-ppi-size", 'A', 2, ['解像度'], "兩張掃描圖像都是 300 ppi，像素尺寸也相同。它們的檔案大小必定相同嗎？",
   "不一定。即使解像度和尺寸相同，色彩深度或壓縮方式不同，檔案大小也會不同。",
   "Two scanned images are both 300 ppi and have the same pixel dimensions. Must their files be the same size?",
   "No. Even with the same resolution and dimensions, a different colour depth or compression gives a different file size.", False)
M("x-a4-webp-transparent", 'A', 2, ['圖像格式'], "以下哪一種圖像格式**同時**支援有損壓縮和透明背景？",
  ["WebP", "JPG", "BMP", "PNG"],
  "WebP 可用有損或無損壓縮，亦支援透明背景；JPG 有損但不支援透明，PNG 支援透明但只用無損壓縮，BMP 通常不壓縮。",
  "Which image format supports **both** lossy compression and a transparent background?",
  ["WebP", "JPG", "BMP", "PNG"],
  "WebP can be lossy or lossless and supports transparency; JPG is lossy but has no transparency, PNG has transparency but is lossless only, and BMP is usually uncompressed.", 0)
M("x-a4-lossless-audio", 'A', 1, ['音訊格式', '壓縮'], "以下哪一對音訊格式**都**使用無損壓縮？",
  ["FLAC 和 ALAC", "MP3 和 AAC", "MP3 和 FLAC", "AAC 和 OGG"],
  "FLAC 和 ALAC 是無損壓縮，解壓後與原聲完全相同；MP3、AAC 和 OGG 都是有損壓縮。WAV 通常完全不壓縮。",
  "Which pair of audio formats **both** use lossless compression?",
  ["FLAC and ALAC", "MP3 and AAC", "MP3 and FLAC", "AAC and OGG"],
  "FLAC and ALAC are lossless, giving back exactly the original sound; MP3, AAC and OGG are lossy. WAV is normally not compressed at all.", 0)
M("x-a4-stream-ogg", 'A', 2, ['音訊格式', '串流'], "學會要把每週的網上電台節目放上網站，讓聽眾串流收聽。最合適的音訊格式是：",
  ["OGG", "WAV", "FLAC", "AIFF"],
  "串流需要細小的檔案，OGG（與 MP3、AAC 一樣）以有損壓縮大幅減少檔案大小；WAV 和 AIFF 不壓縮，FLAC 雖然無損但仍然很大。",
  "A club puts its weekly online radio show on its website for listeners to stream. The most suitable audio format is:",
  ["OGG", "WAV", "FLAC", "AIFF"],
  "Streaming needs small files; OGG (like MP3 and AAC) uses lossy compression to cut the size a lot. WAV and AIFF are uncompressed, and FLAC is lossless but still large.", 0)
F("x-a4-mp4-size", 'A', 2, ['視訊', '檔案大小'], "一段 MP4 視訊的位元率是 3 Mbps，片長 5 分鐘。檔案大小約是多少 **MB**？（1 MB = 8 Mb）",
  "3 Mbps × 300 s = 900 Mb；900 ÷ 8 = 112.5 MB。",
  "An MP4 video has a bitrate of 3 Mbps and lasts 5 minutes. About how many **MB** is the file? (1 MB = 8 Mb)",
  "3 Mbps × 300 s = 900 Mb; 900 ÷ 8 = 112.5 MB.", ['112.5'])
M("x-a4-avi-quality", 'A', 1, ['視訊格式'], "把一段片段保存為未經壓縮的 AVI，而不是 MPG，主要好處是：",
  ["沒有壓縮損失，畫質最好", "檔案較小，方便上載和傳送", "幀率自動提高，動作更流暢", "每幀的像素會自動增加"],
  "未經壓縮的 AVI 保留最佳畫質；幀率和每幀的解像度由拍攝設定決定，不會因為換成 AVI 而提高，而且 AVI 檔案大得多。",
  "The main benefit of keeping a clip as uncompressed AVI rather than MPG is:",
  ["no picture quality is lost to compression", "a smaller file that is easier to upload", "a higher frame rate, so motion is smoother", "more pixels in every frame automatically"],
  "Uncompressed AVI keeps the best quality; the frame rate and frame resolution are set when recording and do not rise just by using AVI — and the AVI file is much bigger.", 0)
M("x-a4-sample-quantize", 'A', 1, ['數碼化', '取樣', '量化'],
  "下圖顯示一段聲波正被數碼化：在固定的時間間隔（虛線）量度聲波的值，再把每個量度值調整為最接近的一個編號級別（金色圓點）。這兩個步驟依次稱為：",
  ["取樣，然後量化", "量化，然後取樣", "取樣，然後壓縮"],
  "在固定時間點量度數值是取樣；把每個樣本的值轉為有限個級別之一（以二進制碼表示）是量化。",
  "The diagram shows a sound wave being digitized: its value is measured at regular time intervals (dashed lines), then each measurement is rounded to the nearest numbered level (gold dots). These two steps are, in order:",
  ["sampling, then quantization", "quantization, then sampling", "sampling, then compression"],
  "Measuring the value at regular moments is sampling; turning each sample into one of a fixed set of levels (stored as a binary code) is quantization.", 0,
  fig=(wave_fig('zh'), wave_fig('en')))
M("x-a4-ocr-setting", 'A', 2, ['掃描', 'OCR'], "職員用光學字元識別（OCR）軟件把掃描的打印信件轉成可編輯文字，但辨認錯誤很多。以下哪一項改動最能提高準確度？",
  ["改以 300 ppi 而不是 100 ppi 掃描", "改以 24 位元彩色而不是 8 位元灰階掃描", "改用 JPG 而不是 PNG 儲存掃描檔"],
  "OCR 需要清晰的字形，提高解像度最有幫助；文字通常是白底黑字，提高色彩深度作用不大，JPG 的有損壓縮反而會令字的邊緣模糊。",
  "A clerk uses OCR software to turn scanned printed letters into editable text, but it makes many mistakes. Which change helps accuracy most?",
  ["Scan at 300 ppi instead of 100 ppi", "Scan in 24-bit colour instead of 8-bit grey", "Save the scans as JPG instead of PNG"],
  "OCR needs sharp letter shapes, so higher resolution helps most; text is usually black on white, so more colour depth adds little, and JPG's lossy compression blurs the edges of letters.", 0)
M("x-a4-half-mono", 'A', 2, ['音訊', '檔案大小'], "一段未經壓縮的錄音是立體聲、16 位元、44.1 kHz，長 2 分鐘。以下哪一項改動會令檔案大小約**減半**？",
  ["改為單聲道", "改為 32 位元樣本", "把取樣頻率提高至 88.2 kHz", "把長度增至 4 分鐘"],
  "檔案大小 = 取樣頻率 × 樣本大小 × 聲道數目 × 時間。聲道由 2 變 1，大小減半；其餘三項都會令檔案加倍。",
  "An uncompressed recording is stereo, 16-bit, 44.1 kHz and 2 minutes long. Which change makes the file about **half** the size?",
  ["Change it to mono", "Use 32-bit samples", "Raise the sampling rate to 88.2 kHz", "Make it 4 minutes long"],
  "File size = sampling rate × sample size × channels × time. Going from 2 channels to 1 halves it; the other three changes all double it.", 0)
M("x-a4-png-archive", 'A', 2, ['圖像格式', '壓縮'], "圖書館要把一批手繪地圖掃描存檔，可選 BMP、JPG 或 PNG。選擇 PNG 的最好理由是：",
  ["無損壓縮：比 BMP 小而畫質不變", "檔案一定是三者中最小的", "會自動提高圖像的解像度", "能比 24 位元 BMP 儲存更多顏色"],
  "PNG 以無損壓縮減少檔案大小而不影響畫質；JPG 通常更小但有損畫質，解像度則由掃描設定決定，與格式無關。",
  "A library is scanning hand-drawn maps for its archive and can save them as BMP, JPG or PNG. The best reason to choose PNG is:",
  ["Lossless compression: smaller than BMP, same quality", "Its files are always the smallest of the three", "It raises the image resolution automatically", "It stores more colours than a 24-bit BMP"],
  "PNG shrinks the file with lossless compression, keeping full quality; JPG is usually smaller but loses quality, and resolution is set by the scan, not the format.", 0)
M("x-a4-adc-which", 'A', 1, ['模擬數據', '數碼化'], "以下哪一項涉及**模擬至數碼**轉換？",
  ["用數碼錄音機錄下雀鳥的叫聲", "把 MP3 檔案由手機複製到電腦", "把 WAV 檔案轉換為 MP3", "用電郵傳送一張數碼相片"],
  "雀鳥叫聲是模擬的聲波，錄音時經咪高峰和模數轉換器變成數碼數據；其餘三項處理的都已經是數碼數據。",
  "Which of these involves **analogue-to-digital** conversion?",
  ["Recording a bird's song with a digital recorder", "Copying an MP3 file from a phone to a computer", "Converting a WAV file to MP3", "Emailing a digital photo"],
  "Birdsong is an analogue sound wave; recording turns it into digital data through a microphone and an ADC. The other three only handle data that is already digital.", 0)
M("x-a4-app-elements", 'A', 1, ['多媒體元素'], "一個語言學習應用程式會顯示一個生字、讀出它的發音，並播放一段短卡通。它用了哪些多媒體元素？",
  ["文字、音訊和動畫", "只有文字和音訊", "只有音訊和動畫", "只有文字和動畫"],
  "生字是文字，發音是音訊，卡通是動畫（視訊），三種元素都有用到。",
  "A language-learning app shows a new word, plays its pronunciation and plays a short cartoon. Which multimedia elements does it use?",
  ["Text, audio and animation", "Text and audio only", "Audio and animation only", "Text and animation only"],
  "The word is text, the pronunciation is audio and the cartoon is animation (video), so all three are used.", 0)
YN("x-a4-pdf-security", 'A', 1, ['文件格式'], "PDF 檔案可以設定為需要密碼才能開啟，或不准列印嗎？",
   "可以。PDF 支援開啟密碼、禁止列印及禁止複製等保安設定，這是用 PDF 而不是 DOCX 發送文件的常見原因之一。",
   "Can a PDF file be set to need a password to open, or to block printing?",
   "Yes. PDF supports passwords and restrictions on printing and copying — one common reason to send a PDF instead of a DOCX file.", True)
F("x-a4-aspect", 'A', 1, ['圖像', '長寬比'], "一張圖像的尺寸是 1440 × 1080 像素。它的長寬比是多少？（以「寬:高」的最簡整數比表示，例如 3:2）",
  "1440 : 1080，兩者同除以 360，得 4 : 3。",
  "An image is 1440 × 1080 pixels. What is its aspect ratio? (Give width:height in lowest terms, e.g. 3:2)",
  "1440 : 1080; divide both by 360 to get 4 : 3.", ['4:3'])
F("x-a4-bmp-mb", 'A', 2, ['圖像', '檔案大小'], "一張未經壓縮的點陣圖有 1600 × 900 像素，色彩深度 24 位元。檔案大小約是多少 MB？（1 MB = 1024 × 1024 字節，答案取一位小數）",
  "1600 × 900 × 24 ÷ 8 = 4 320 000 字節；÷ 1 048 576 ≈ 4.1 MB。",
  "An uncompressed bitmap is 1600 × 900 pixels with 24-bit colour depth. About how many MB is it? (1 MB = 1024 × 1024 bytes; give 1 decimal place)",
  "1600 × 900 × 24 ÷ 8 = 4 320 000 bytes; ÷ 1 048 576 ≈ 4.1 MB.", ['4.1', '4.12'])
M("x-a4-lossless-convert", 'A', 2, ['圖像格式', '壓縮'], "要把一張掃描得到的 BMP 相片縮小，但**完全不損失**畫質，應轉換為：",
  ["PNG", "質素 80% 的 JPG", "只有 256 色的 GIF"],
  "PNG 使用無損壓縮，畫質與原圖相同；JPG 是有損壓縮，GIF 最多只有 256 色，會令全彩相片失色。",
  "To make a scanned BMP photo smaller **without any** loss of quality, convert it to:",
  ["PNG", "JPG at 80% quality", "GIF with only 256 colours"],
  "PNG uses lossless compression, so the picture is identical; JPG is lossy, and GIF allows only 256 colours, which spoils a full-colour photo.", 0)
M("x-a4-grey-depth", 'A', 2, ['色彩深度'], "一張黑白（灰階）舊相片以 24 位元色彩掃描成 BMP。以下哪一項改動可大幅縮小檔案，而相片看起來幾乎不變？",
  ["改為 8 位元灰階（256 種灰色）", "改為 1 位元（只有黑和白）", "改為 4 位元灰階（16 種灰色）", "把解像度減至四分之一"],
  "灰階相片不需要彩色，8 位元已有 256 種灰色，足以表現細緻的明暗變化，檔案只有原來的三分之一；4 位元只有 16 種灰色，會出現明顯的色階，1 位元更失去所有灰色層次，降低解像度則會失去細節。",
  "An old black-and-white (greyscale) photo was scanned to BMP with 24-bit colour. Which change shrinks the file a lot while the photo looks almost the same?",
  ["Change to 8-bit greyscale (256 shades)", "Change to 1-bit (black and white only)", "Change to 4-bit greyscale (16 shades)", "Cut the resolution to a quarter"],
  "A greyscale photo needs no colour: 8 bits give 256 shades of grey, enough for smooth gradients, at one third of the size. 4 bits give only 16 shades and show visible banding, 1-bit loses all the grey tones, and lower resolution loses detail.", 0)
M("x-a4-raw-drawback", 'A', 2, ['圖像格式', 'RAW'], "專業相機可把相片存成 JPEG 或 RAW。以下哪一項是使用 RAW 的**缺點**？",
  ["檔案很大，儲存和傳送較慢", "每次壓縮都會失去部分細節", "色彩深度比 JPEG 低", "編輯軟件無法調整它的曝光"],
  "RAW 保存感應器拍到的原始數據，不作有損壓縮，畫質和後期編輯空間最好；代價是檔案很大。",
  "A professional camera can save photos as JPEG or RAW. Which is a **disadvantage** of RAW?",
  ["Much larger files, slower to store and transfer", "Some detail is lost each time it is compressed", "Its colour depth is lower than JPEG's", "Editing software cannot adjust its exposure"],
  "RAW keeps the sensor's original data with no lossy compression, giving the best quality and editing room; the price is very large files.", 0)
YN("x-a4-raw-advantage", 'A', 1, ['圖像格式', 'RAW'], "相機以 RAW 格式儲存相片時，會像 JPEG 一樣先作有損壓縮嗎？",
   "不會。RAW 保存感應器記錄的原始數據，沒有有損壓縮，保留最多細節，方便日後調整曝光和色彩；這正是選用 RAW 的好處。",
   "When a camera saves a photo as RAW, does it apply lossy compression first, as it does for JPEG?",
   "No. RAW keeps the sensor's original data with no lossy compression, so the most detail is kept for adjusting exposure and colour later — that is why photographers choose it.", False)
YN("x-a4-resave-jpeg", 'A', 2, ['壓縮', '圖像格式'], "設計師把同一張 JPEG 圖像反覆開啟、修改再儲存很多次。圖像質素會每次儲存都下降一點嗎？",
   "會。JPEG 每次儲存都會重新進行有損壓縮，損失會累積；經常修改的圖像應以未經壓縮或無損格式保存。",
   "A designer opens, edits and re-saves the same JPEG image many times. Does the quality drop a little with each save?",
   "Yes. Each save repeats the lossy compression, so the losses build up; images that are edited often should be kept uncompressed or lossless.", True)
F("x-a4-levels-12bit", 'A', 1, ['音訊', '量化'], "一段錄音的樣本大小（位元解像度）是 12 位元。每個樣本可以記錄多少個不同的振幅級別？",
  "n 位元可表示 2ⁿ 個級別：2¹² = 4096。",
  "A recording uses a sample size (bit resolution) of 12 bits. How many different amplitude levels can each sample record?",
  "n bits give 2ⁿ levels: 2¹² = 4096.", ['4096'])
F("x-a4-wav-kb", 'A', 2, ['音訊', '檔案大小'], "錄音軟件的設定如下圖。錄音長 30 秒，以未經壓縮的格式儲存。檔案大小是多少 KB？（1 KB = 1024 字節，答案取最接近的整數）",
  "22 050 × 8 位元 × 2 聲道 × 30 s ÷ 8 = 1 323 000 字節；÷ 1024 ≈ 1292 KB。",
  "The recording software is set as shown. The recording is 30 seconds long and saved uncompressed. How many KB is the file? (1 KB = 1024 bytes; give the nearest whole number)",
  "22 050 × 8 bits × 2 channels × 30 s ÷ 8 = 1 323 000 bytes; ÷ 1024 ≈ 1292 KB.", ['1292'],
  fig=(dialog_fig('zh', '錄音設定', [('取樣頻率', '22050 Hz'), ('聲道', '立體聲'), ('樣本大小', '8 位元')], ['確定', '取消']),
       dialog_fig('en', 'Recording settings', [('Sample rate', '22050 Hz'), ('Channels', 'Stereo'), ('Sample size', '8-bit')], ['OK', 'Cancel'])))
M("x-a4-voice-mono", 'A', 2, ['音訊'], "一段只有一位講者的講座錄音是立體聲、16 位元。要把檔案縮小一半而聽起來分別最少，較好的做法是：",
  ["改為單聲道", "把樣本大小降至 8 位元"],
  "只有一人說話時，左右聲道幾乎一樣，改為單聲道音質分別很小；8 位元只有 256 個級別，會產生明顯雜音。",
  "A lecture recording with a single speaker is stereo and 16-bit. To halve the file with the least noticeable change in sound, it is better to:",
  ["switch to mono", "cut the sample size to 8 bits"],
  "With one speaker the left and right channels are almost the same, so mono sounds nearly identical; 8 bits give only 256 levels and add clear noise.", 0)
YN("x-a4-mp4-smaller", 'A', 1, ['視訊格式'], "同一段影片，MP4 檔案通常比未經壓縮的 AVI 檔案小得多嗎？",
   "是。MP4 使用有損壓縮，大幅減少檔案大小，方便上載和分享；未經壓縮的 AVI 畫質最好但檔案很大。",
   "For the same clip, is an MP4 file usually much smaller than an uncompressed AVI file?",
   "Yes. MP4 uses lossy compression, which cuts the size a lot for easy uploading and sharing; uncompressed AVI keeps the best quality but is huge.", True)
M("x-a4-video-quality-options", 'A', 1, ['視訊', '串流'], "影片分享網站讓觀眾自選 360p、720p 或 1080p 播放。這對觀眾的主要好處是：",
  ["可按網速和螢幕大小選擇合適的畫質", "伺服器每段影片只需儲存一個版本", "選較高畫質反而用較少流動數據", "較低畫質能以較少數據保留相同細節"],
  "較低解像度的版本位元率較低，用較少數據，在慢速網絡或流動數據下也能流暢播放；但細節會減少。網站要為每段影片儲存多個版本，高畫質則用更多數據。",
  "A video-sharing site lets viewers choose 360p, 720p or 1080p. The main benefit for viewers is:",
  ["viewers can pick a quality that suits their connection", "the server needs to store only one copy of each video", "choosing a higher quality uses less mobile data", "a lower quality keeps the same detail with less data"],
  "Lower resolutions use a lower bitrate and less data, so they play smoothly on slow networks or mobile data, but with less detail. The site must store several versions of each video, and higher quality uses more data.", 0)
F("x-a4-mobile-data", 'A', 3, ['視訊', '檔案大小'], "以 1.5 Mbps 串流觀看一段 5 分鐘的影片，約用多少 MB 流動數據？（1 Mbps = 1 000 000 位元/秒，1 MB = 1024 × 1024 字節，答案取一位小數）",
  "1 500 000 × 300 = 450 000 000 位元 = 56 250 000 字節；÷ 1 048 576 ≈ 53.6 MB。",
  "Streaming a 5-minute video at 1.5 Mbps uses about how many MB of mobile data? (1 Mbps = 1 000 000 bits per second, 1 MB = 1024 × 1024 bytes; give 1 decimal place)",
  "1 500 000 × 300 = 450 000 000 bits = 56 250 000 bytes; ÷ 1 048 576 ≈ 53.6 MB.", ['53.6'])
M("x-a4-scan-sampling", 'A', 2, ['數碼化', '取樣', '掃描'], "掃描器設定為 600 ppi。在數碼化的**取樣**步驟中，掃描器：",
  ["在每英寸內量度 600 個點的顏色", "把每點的顏色轉換為 24 位元碼", "為每個像素記錄 600 種顏色", "把整頁分成合共 600 個像素"],
  "取樣是在固定的間隔量度原稿，600 ppi 即每英寸取 600 個樣本點；把每點的顏色轉為二進制碼是量化。",
  "A scanner is set to 600 ppi. In the **sampling** step of digitization, the scanner:",
  ["measures the colour at 600 points per inch", "turns each point's colour into a 24-bit code", "records 600 colours for every pixel", "splits the whole page into 600 pixels"],
  "Sampling measures the original at regular intervals — 600 ppi means 600 sample points per inch; converting each point's colour into binary is quantization.", 0)
YN("x-a4-scan-quantize", 'A', 2, ['數碼化', '量化'], "掃描器把每個取樣點的顏色轉換為一個 24 位元的數值。這個步驟稱為**取樣**嗎？",
   "不是，這是量化：把每個樣本的屬性（顏色）轉換為固定位數的數碼編碼。取樣是決定在哪些點量度。",
   "A scanner turns the colour of each sampled point into a 24-bit number. Is this step called **sampling**?",
   "No, it is quantization: turning the attribute (colour) of each sample into a digital code with a fixed number of bits. Sampling decides where the measurements are taken.", False)
M("x-a4-scan-detail", 'A', 1, ['掃描', '解像度'], "掃描一張地圖後，發現圖上的幼線和細字都不見了。重新掃描時應提高哪一項設定？",
  ["掃描解像度（ppi）", "色彩深度（每像素位元）", "壓縮比率（JPG 質素）", "亮度和對比度"],
  "細節消失是因為取樣點太疏，提高解像度可在每英寸取更多樣本。",
  "After scanning a map, the thin lines and small print are missing. Which setting should be raised for the rescan?",
  ["Scanning resolution (ppi)", "Colour depth (bits per pixel)", "Compression ratio (JPG quality)", "Brightness and contrast"],
  "Detail is lost because the samples are too far apart; a higher resolution takes more samples per inch.", 0)
YN("x-a4-emoji-code", 'A', 2, ['字符編碼', '多媒體元素'], "通訊應用程式傳送一個表情符號（emoji）時，通常會傳送該符號的圖像檔案嗎？",
   "不會。每個表情符號都有一個編碼（Unicode），只需傳送編碼，接收裝置再按編碼顯示符號，數據量小得多。",
   "When a messaging app sends an emoji, does it normally send an image file of the emoji?",
   "No. Each emoji has a code (in Unicode); only the code is sent, and the receiving device draws the symbol for that code, which uses far less data.", False)
M("x-a4-chat-compress", 'A', 1, ['壓縮'], "通訊應用程式傳送相片前通常會先把相片壓縮。以下哪一項**不是**這樣做的原因？",
  ["提高相片的畫質", "縮短傳送時間", "減少使用流動數據", "節省接收者手機的儲存空間"],
  "壓縮令檔案變小，傳送更快，亦用較少數據和儲存空間；但有損壓縮只會降低畫質，不會提高。",
  "Messaging apps usually compress photos before sending them. Which is **not** a reason for this?",
  ["To improve the photo's quality", "To shorten the sending time", "To use less mobile data", "To save storage on the receiver's phone"],
  "Compression makes the file smaller, so it sends faster and uses less data and storage; lossy compression can only lower quality, never raise it.", 0)
F("x-a4-raw-video-mb", 'A', 3, ['視訊', '檔案大小'], "一段未經壓縮的視訊：每幀 1280 × 720 像素，色彩深度 24 位元，每秒 25 幀，長 10 秒。檔案大小約是多少 MB？（1 MB = 1024 × 1024 字節，答案取一位小數）",
  "每幀 1280 × 720 × 3 字節 = 2 764 800 字節；× 25 × 10 = 691 200 000 字節；÷ 1 048 576 ≈ 659.2 MB。",
  "An uncompressed video has 1280 × 720-pixel frames, 24-bit colour depth and 25 frames per second, and lasts 10 seconds. About how many MB is it? (1 MB = 1024 × 1024 bytes; give 1 decimal place)",
  "Each frame is 1280 × 720 × 3 bytes = 2 764 800 bytes; × 25 × 10 = 691 200 000 bytes; ÷ 1 048 576 ≈ 659.2 MB.", ['659.2'])
F("x-a4-max-bitrate", 'A', 2, ['視訊', '位元率'], "一段 4 分鐘的片段轉為 MP4 後不可大於 150 MB。最高可用的位元率是多少 Mbps？（1 MB = 8 Mb）",
  "150 MB × 8 = 1200 Mb；1200 Mb ÷ 240 s = 5 Mbps。",
  "A 4-minute clip, converted to MP4, must be no larger than 150 MB. What is the highest bitrate it can use, in Mbps? (1 MB = 8 Mb)",
  "150 MB × 8 = 1200 Mb; 1200 Mb ÷ 240 s = 5 Mbps.", ['5'])
M("x-a4-no-ad-step", 'A', 3, ['模擬數據', '數碼化'], "學生對手機說話錄下語音訊息，應用程式把語音轉成文字，朋友再在手機螢幕上閱讀。以下哪一步**不涉及**模擬與數碼之間的轉換？",
  ["應用程式把語音轉成文字", "咪高峰收錄學生的聲音", "螢幕把文字顯示給朋友看"],
  "語音轉文字是把數碼聲音數據轉成數碼文字，全程都是數碼；收音是模擬 → 數碼，螢幕顯示則是數碼 → 模擬（變成眼睛看到的光）。",
  "A student speaks a voice message into a phone, the app turns the speech into text, and a friend reads the text on a phone screen. Which step involves **no** analogue–digital conversion?",
  ["The app turning the recorded speech into text", "The microphone picking up the student's voice", "The screen showing the text to the friend"],
  "Speech-to-text changes digital sound data into digital text, all digital; picking up the voice is analogue → digital, and the screen showing text is digital → analogue (light the eye can see).", 0)
M("x-a4-da-device", 'A', 2, ['模擬數據', '數碼化'], "在「錄音 → 語音轉文字 → 在螢幕上閱讀」的過程中，哪一個裝置負責**數碼至模擬**轉換？",
  ["朋友手機的螢幕（及顯示晶片）", "學生手機的咪高峰（及聲效晶片）", "執行語音轉文字的處理器"],
  "螢幕把數碼數據轉為眼睛看到的光，是數碼 → 模擬；咪高峰（連同聲效晶片）則負責模擬 → 數碼。",
  "In the process 'record voice → speech-to-text → read on a screen', which device carries out **digital-to-analogue** conversion?",
  ["The friend's phone screen (and display chip)", "The student's phone microphone (and sound chip)", "The processor running speech-to-text"],
  "The screen turns digital data into light the eye can see: digital → analogue. The microphone (with the sound chip) does analogue → digital.", 0)

# ---------------------------------------------------------------- Chapter 5: spreadsheet
# Our own small sheets, reused by several questions.
LAPS = (sheet([150, 90], [['姓名', '圈數'], ['何晴', '12'], ['葉朗', '15'], ['郭穎', '病假'], ['劉峰', '9'], ['麥欣', '18']]),
        sheet([150, 90], [['Name', 'Laps'], ['Ho Ching', '12'], ['Ip Long', '15'], ['Kwok Wing', 'MC'], ['Lau Fung', '9'], ['Mak Yan', '18']]))
KIT = (sheet([70, 120, 60, 90, 60], [['編號', '物品', '學會', '成本 ($)', '數量'], ['E101', '畫架', 'ART', '450', '6'], ['E104', '顯微鏡', 'SCI', '2800', '12'],
                                    ['E107', '機械人套件', 'SCI', '1200', '8'], ['E110', '陶藝窯', 'ART', '9500', '1'], ['E113', '望遠鏡', 'SCI', '3600', '15']]),
       sheet([70, 120, 60, 90, 60], [['Code', 'Item', 'Club', 'Cost ($)', 'Qty'], ['E101', 'Easel', 'ART', '450', '6'], ['E104', 'Microscope', 'SCI', '2800', '12'],
                                    ['E107', 'Robot kit', 'SCI', '1200', '8'], ['E110', 'Kiln', 'ART', '9500', '1'], ['E113', 'Telescope', 'SCI', '3600', '15']]))
GRADES = (sheet([50, 60, 60, 30, 60, 90], [['學號', '分數', '等級', '', '等級', '最低分'], ['1', '72', '', '', 'A', '85'], ['2', '91', '', '', 'B', '70'],
                                          ['3', '48', '', '', 'C', '55'], ['4', '55', '', '', 'D', '0']], hl=[(1, 2)]),
          sheet([50, 60, 60, 30, 60, 90], [['No.', 'Mark', 'Grade', '', 'Grade', 'Min mark'], ['1', '72', '', '', 'A', '85'], ['2', '91', '', '', 'B', '70'],
                                          ['3', '48', '', '', 'C', '55'], ['4', '55', '', '', 'D', '0']], hl=[(1, 2)]))
DINNER = (sheet([190, 110], [['預算 ($)', '30000'], ['每位價錢 ($)', '450'], ['賓客人數', '60'], ['服務費', '10%'], ['總費用 ($)', '29700']], hl=[(4, 1)]),
          sheet([190, 110], [['Budget ($)', '30000'], ['Price per head ($)', '450'], ['No. of guests', '60'], ['Service charge', '10%'], ['Total cost ($)', '29700']], hl=[(4, 1)]))

F("x-a5-autofill-text", 'A', 1, ['試算表', '自動填滿'], "儲存格 A1 的內容是 `Group 1`。用自動填滿把 A1 向下拖至 A4，A4 會顯示甚麼？",
  "文字後面帶數字時，自動填滿會把數字逐格加 1：Group 2、Group 3、Group 4。",
  "Cell A1 holds `Group 1`. Using AutoFill, A1 is dragged down to A4. What does A4 show?",
  "When text ends in a number, AutoFill adds 1 to the number in each cell: Group 2, Group 3, Group 4.", ['Group 4'])
M("x-a5-cell-format", 'A', 1, ['試算表', '儲存格格式'], "參看下面的工作表。儲存格 B2 和 C2 分別使用甚麼格式？",
  ["日期、百分比", "文字、分數", "日期、數值", "文字、百分比"],
  "B2 是可以計算的日期（靠右對齊），C2 顯示 % 符號，是百分比格式（儲存的值是 0.25）。",
  "Look at the worksheet below. Which formats do cells B2 and C2 use?",
  ["Date, Percentage", "Text, Fraction", "Date, Number", "Text, Percentage"],
  "B2 is a date that can be calculated with (right-aligned), and C2 shows a % sign, so it uses Percentage format (the stored value is 0.25).", 0,
  fig=(sheet([100, 110, 80, 90], [['物品', '到期日', '折扣', '價錢'], ['筆記簿', '15/9/2026', '25%', '$12.50'], ['文件夾', '3/10/2026', '10%', '$8.00']]),
       sheet([100, 110, 80, 90], [['Item', 'Due date', 'Discount', 'Price'], ['Notebook', '15/9/2026', '25%', '$12.50'], ['Folder', '3/10/2026', '10%', '$8.00']])))
F("x-a5-copy-relative", 'A', 2, ['試算表', '相對參照'], "儲存格 B2 的公式是 `=C5-A3`。把它**複製**到 D4 後，D4 的公式是甚麼？",
  "由 B2 到 D4 是向右 2 欄、向下 2 列，相對參照一同移動：C5 → E7，A3 → C5。",
  "Cell B2 holds `=C5-A3`. It is **copied** to D4. What is the formula in D4?",
  "From B2 to D4 is 2 columns right and 2 rows down, and relative references move with it: C5 → E7 and A3 → C5.", ['=E7-C5', 'E7-C5'])
YN("x-a5-move-formula", 'A', 2, ['試算表', '相對參照'], "儲存格 B3 的公式是 `=A1*C2`。用「剪下」和「貼上」把它**移動**到 E7。E7 的公式會變成 `=D5*F6` 嗎？",
   "不會。移動（剪下並貼上）公式時，參照保持不變，E7 仍是 `=A1*C2`；只有「複製」才會調整相對參照。",
   "Cell B3 holds `=A1*C2`. It is **moved** to E7 with Cut and Paste. Does the formula in E7 become `=D5*F6`?",
   "No. Moving (cut and paste) a formula keeps its references, so E7 still holds `=A1*C2`; only copying adjusts relative references.", False)
F("x-a5-precedence2", 'A', 2, ['試算表', '運算次序'], "A1 = 6，A2 = 2。`=(A1-A2)^2-A1/A2*2` 的結果是多少？",
  "先算括號：4；再算乘冪：16；然後由左至右算除和乘：6 ÷ 2 × 2 = 6；最後 16 − 6 = 10。",
  "A1 = 6 and A2 = 2. What is the result of `=(A1-A2)^2-A1/A2*2`?",
  "Brackets first: 4; then the power: 16; then ÷ and × from left to right: 6 ÷ 2 × 2 = 6; finally 16 − 6 = 10.", ['10'])
M("x-a5-sum-comma", 'A', 1, ['試算表', 'SUM'], "以下哪一條公式**不能**把 C2 至 C5 的所有數值加起來？",
  ["=SUM(C2,C5)", "=SUM(C2:C5)", "=C2+C3+C4+C5", "=SUM(C2:C3,C4:C5)"],
  "逗號分隔的是個別參數，`SUM(C2,C5)` 只加 C2 和 C5 兩格；冒號才表示由 C2 至 C5 的範圍。",
  "Which formula does **not** add up all the values in C2 to C5?",
  ["=SUM(C2,C5)", "=SUM(C2:C5)", "=C2+C3+C4+C5", "=SUM(C2:C3,C4:C5)"],
  "A comma separates single arguments, so `SUM(C2,C5)` adds only C2 and C5; a colon means the range from C2 to C5.", 0)
F("x-a5-mid", 'A', 1, ['試算表', '文字函數'], '`=MID("FIREWALL",5,3)` 的結果是甚麼？',
  "MID 由第 5 個字元開始取 3 個字元：F-I-R-E-**W-A-L**-L，得 WAL。",
  'What is the result of `=MID("FIREWALL",5,3)`?',
  "MID takes 3 characters starting from the 5th: F-I-R-E-**W-A-L**-L, giving WAL.", ['WAL'])
M("x-a5-count-numbers", 'A', 2, ['試算表', 'COUNT'], "參看下面的游泳測試紀錄。哪一條公式可算出**有圈數紀錄**的學生人數？",
  ["=COUNT(B2:B6)", "=COUNTA(B2:B6)", '=COUNTIF(B2:B6,"病假")', "=COUNT(A2:A6)"],
  "COUNT 只數包含數值的儲存格，得 4；COUNTA 連文字「病假」也數在內，得 5；A 欄是姓名（文字），COUNT(A2:A6) 得 0。",
  "Look at the swimming test record below. Which formula counts the students who **have a number of laps** recorded?",
  ["=COUNT(B2:B6)", "=COUNTA(B2:B6)", '=COUNTIF(B2:B6,"MC")', "=COUNT(A2:A6)"],
  "COUNT counts only cells holding numbers, giving 4; COUNTA also counts the text MC, giving 5; column A holds names (text), so COUNT(A2:A6) gives 0.", 0, fig=LAPS)
M("x-a5-min-func", 'A', 1, ['試算表', 'MIN'], "參看下面的游泳測試紀錄。哪一條公式可求出**最少**的圈數？",
  ["=MIN(B2:B6)", "=LOWEST(B2:B6)", "=SMALL(B2:B6)", '=COUNTIF(B2:B6,"<10")'],
  "MIN 傳回範圍內最小的數值（9），並略過文字。試算表沒有 LOWEST 函數；SMALL 需要第二個參數；COUNTIF 只會數有多少格符合條件。",
  "Look at the swimming test record below. Which formula gives the **lowest** number of laps?",
  ["=MIN(B2:B6)", "=LOWEST(B2:B6)", "=SMALL(B2:B6)", '=COUNTIF(B2:B6,"<10")'],
  "MIN returns the smallest number in the range (9) and skips text. There is no LOWEST function, SMALL needs a second argument, and COUNTIF only counts how many cells match.", 0, fig=LAPS)
F("x-a5-sumif-countif", 'A', 2, ['試算表', 'SUMIF', 'COUNTIF'], '參看下面的游泳測試紀錄。`=SUMIF(B2:B6,">=12")/COUNTIF(B2:B6,">=12")` 的結果是多少？',
  "12 或以上的有 12、15、18：總和 45，共 3 個，45 ÷ 3 = 15（即這些學生的平均圈數）。",
  'Look at the swimming test record below. What is the result of `=SUMIF(B2:B6,">=12")/COUNTIF(B2:B6,">=12")`?',
  "The values of 12 or more are 12, 15 and 18: they add up to 45 and there are 3 of them, so 45 ÷ 3 = 15 (their mean).", ['15'], fig=LAPS)
M("x-a5-sumif-syntax", 'A', 2, ['試算表', 'SUMIF'], "參看下面的工作表。哪一條公式可求出 ART 學會所有物品的**成本**總和？",
  ['=SUMIF(C2:C6,"ART",D2:D6)', '=SUMIF(D2:D6,"ART",C2:C6)', '=SUMIF(C2:C6,ART,D2:D6)', '=SUM(C2:C6,"ART",D2:D6)'],
  "SUMIF(要檢查的範圍, 條件, 要加總的範圍)：在 C 欄找 \"ART\"，加總 D 欄，得 9950。文字條件要加引號；SUM 不能設條件。",
  "Look at the worksheet below. Which formula gives the total **Cost** of the ART club's items?",
  ['=SUMIF(C2:C6,"ART",D2:D6)', '=SUMIF(D2:D6,"ART",C2:C6)', '=SUMIF(C2:C6,ART,D2:D6)', '=SUM(C2:C6,"ART",D2:D6)'],
  "SUMIF(range to test, criteria, range to add): look for \"ART\" in column C and add column D, giving 9950. Text criteria need quotes, and SUM cannot take a condition.", 0, fig=KIT)
M("x-a5-xlookup-syntax", 'A', 2, ['試算表', 'XLOOKUP'], "參看下面的工作表。哪一條公式會傳回編號 E104 的**數量**？",
  ['=XLOOKUP("E104",A2:A6,E2:E6)', '=XLOOKUP("E104",E2:E6,A2:A6)', '=XLOOKUP(A2:A6,"E104",E2:E6)', '=XLOOKUP("E104",A2:A6,D2:D6)'],
  "XLOOKUP(要找的值, 搜尋範圍, 傳回範圍)：在 A 欄找 E104，傳回 E 欄同一列的 12。D 欄是成本，不是數量。",
  "Look at the worksheet below. Which formula returns the **Qty** of code E104?",
  ['=XLOOKUP("E104",A2:A6,E2:E6)', '=XLOOKUP("E104",E2:E6,A2:A6)', '=XLOOKUP(A2:A6,"E104",E2:E6)', '=XLOOKUP("E104",A2:A6,D2:D6)'],
  "XLOOKUP(value to find, range to search, range to return): find E104 in column A and return 12 from the same row of column E. Column D is the cost, not the quantity.", 0, fig=KIT)
M("x-a5-if-and", 'A', 3, ['試算表', 'IF', 'AND'], "參看下面的工作表。F 欄顯示預算：SCI 學會而數量**多於 10** 的物品，預算 = 成本 × 0.8；其他物品的預算 = 成本。應在 F2 輸入哪一條公式，再複製至 F6？",
  ['=IF(AND(C2="SCI",E2>10),D2*0.8,D2)', '=IF(C2="SCI" AND E2>10,D2*0.8,D2)', '=IF(AND(C$2="SCI",E$2>10),D$2*0.8,D$2)', '=IF(OR(C2="SCI",E2>10),D2*0.8,D2)'],
  "兩個條件都要成立，須用 AND(…)，而試算表不接受把 AND 寫在兩個條件中間；加上 $2 的話，複製後每列仍只看第 2 列；OR 只要一個條件成立便打折。",
  "Look at the worksheet below. Column F shows the budget: for SCI items with Qty **more than 10**, budget = Cost × 0.8; for all other items, budget = Cost. Which formula should go in F2 and be copied down to F6?",
  ['=IF(AND(C2="SCI",E2>10),D2*0.8,D2)', '=IF(C2="SCI" AND E2>10,D2*0.8,D2)', '=IF(AND(C$2="SCI",E$2>10),D$2*0.8,D$2)', '=IF(OR(C2="SCI",E2>10),D2*0.8,D2)'],
  "Both conditions must hold, so use AND(…) — a spreadsheet does not accept AND written between two conditions; with $2 every copied row would still look at row 2; OR would give the discount when only one condition holds.", 0, fig=KIT)
YN("x-a5-pie-compare", 'A', 2, ['試算表', '圖表'], "要比較 8 種不同貨品現時的存貨數量，圓形圖是最合適的圖表嗎？",
   "不是。比較不同類別的數量應用棒形圖（或直條圖）；圓形圖用來顯示各部分佔整體的比例。",
   "To compare the current stock of 8 different products, is a pie chart the most suitable chart?",
   "No. To compare amounts across categories, use a bar (or column) chart; a pie chart shows each part's share of a whole.", False)
M("x-a5-scenario-task", 'A', 2, ['試算表', '分析藍本管理員'], "以下哪一項工作最適合使用試算表的「**分析藍本管理員**」？",
  ["比較幾組不同車費和人數下的旅行總費用", "找出數學分數高於英文分數的學生", "繪畫每月平均氣溫的折線圖", "找出令利潤剛好是 $5000 的一個票價"],
  "分析藍本管理員為同一組變數儲存多組數值，方便比較不同情況的結果；求某結果所需的單一輸入值是「目標搜尋」。",
  "Which task suits a spreadsheet's **Scenario Manager** best?",
  ["Comparing trip costs for several sets of fares and numbers", "Listing students whose Maths mark beats their English mark", "Drawing a line chart of average monthly temperature", "Finding the one ticket price that gives exactly $5000 profit"],
  "Scenario Manager stores several sets of values for the same input cells so their results can be compared; finding the single input that gives a target result is Goal Seek.", 0)
F("x-a5-pivot-count", 'A', 2, ['試算表', '樞紐分析表'], "樞紐分析表要顯示**每個等級各有多少名學生**，現時的設定如下圖。「值」欄位應由「加總」改為甚麼摘要方式？",
  "等級是文字，不能加總；要數每個等級出現多少次，應用「計數」。",
  "A pivot table should show **how many students got each grade**. Its set-up is shown below. What should the Values summary be changed to, instead of Sum?",
  "Grades are text and cannot be summed; to count how many times each grade appears, use Count.", ['計數', 'Count', '個數'],
  fig=(pivot_fig(['篩選', '欄', '列', '值'], '等級', '加總 - 等級'), pivot_fig(['Filters', 'Columns', 'Rows', 'Values'], 'Grade', 'Sum of Grade')))
F("x-a5-concat", 'A', 2, ['試算表', '文字串連'], 'A2 = 9，B2 = 4。`=MAX(A2,B2)&">"&MIN(A2,B2)` 會顯示甚麼？',
  "& 把各部分串連成文字：較大值 9、符號 >、較小值 4，得 9>4。",
  'A2 = 9 and B2 = 4. What does `=MAX(A2,B2)&">"&MIN(A2,B2)` show?',
  "& joins the parts into text: the larger value 9, the symbol >, then the smaller value 4, giving 9>4.", ['9>4'])
M("x-a5-two-sorts", 'A', 3, ['試算表', '排序'], "要把記錄按社名（A → Z）排列，同一社內再按分數由高至低排列。如果只能**一次按一個欄位**排序、共排兩次，應該：",
  ["先按分數遞減，再按社名遞增", "先按社名遞增，再按分數遞減", "先按分數遞增，再按社名遞增", "先按社名遞減，再按分數遞減"],
  "最後一次排序決定主要次序；穩定排序會保留同一社內上一次排好的分數次序。所以先排次要欄位（分數，遞減），再排主要欄位（社名，遞增）。",
  "Records must be listed by House (A → Z) and, within each house, by Score from highest to lowest. If you can sort by **only one field at a time** and sort twice, you should:",
  ["Sort by Score (descending), then by House (ascending)", "Sort by House (ascending), then by Score (descending)", "Sort by Score (ascending), then by House (ascending)", "Sort by House (descending), then by Score (descending)"],
  "The last sort sets the main order, and a stable sort keeps the earlier order within each house. So sort the minor field first (Score, descending), then the major field (House, ascending).", 0)
M("x-a5-currency", 'A', 1, ['試算表', '儲存格格式'], "一個儲存格顯示 `$1,250.00`，而且可以被 SUM 加進總數。它最可能使用甚麼格式？",
  ["貨幣", "文字", "百分比", "科學記號"],
  "貨幣格式會加上 $ 符號、千位分隔號和兩位小數，但儲存的仍是數值 1250，所以可以計算；文字不會被 SUM 計算。",
  "A cell shows `$1,250.00` and SUM can add it to a total. Which format does it most likely use?",
  ["Currency", "Text", "Percentage", "Scientific"],
  "Currency format adds the $ sign, thousands separators and two decimals, but the stored value is still the number 1250, so it can be calculated; SUM ignores text.", 0)
F("x-a5-scientific", 'A', 2, ['試算表', '儲存格格式'], "儲存格的值是 45600，格式設為**科學記號**並顯示 2 位小數。它會顯示甚麼？",
  "45600 = 4.56 × 10⁴，試算表顯示為 4.56E+04。",
  "A cell holds 45600 and is formatted as **Scientific** with 2 decimal places. What does it show?",
  "45600 = 4.56 × 10⁴, which a spreadsheet shows as 4.56E+04.", ['4.56E+04', '4.56E+4', '4.56E04'])
F("x-a5-autofill-date", 'A', 2, ['試算表', '自動填滿'], "A2 = `15/1/2027`，A3 = `22/1/2027`（日/月/年）。選取兩格後用自動填滿拖至 A5，A5 會顯示哪一天？（以 日/月/年 作答）",
  "兩格相差 7 天，自動填滿會延續這個間隔：29/1/2027、5/2/2027。",
  "A2 = `15/1/2027` and A3 = `22/1/2027` (day/month/year). Both are selected and AutoFilled down to A5. What date is in A5? (Answer as day/month/year)",
  "The two cells are 7 days apart, so AutoFill continues the step: 29/1/2027, then 5/2/2027.", ['5/2/2027', '05/02/2027', '5/02/2027', '05/2/2027'])
M("x-a5-autofill-modes", 'A', 1, ['試算表', '自動填滿'], "C2 的內容是 `=A2*B2`。用自動填滿把 C2 向下拖至 C6，C3 至 C6 會得到甚麼？",
  ["公式會複製下去，並自動調整為 =A3*B3、=A4*B4 …", "C3 至 C6 全部顯示與 C2 相同的數值", "C3 至 C6 全部保持 =A2*B2 不變", "只會複製 C2 的格式，不會複製公式"],
  "自動填滿可以複製儲存格、填入數列，也可以複製公式；複製公式時相對參照會逐行調整，所以 C3 是 =A3*B3。",
  "C2 holds `=A2*B2`. Using AutoFill, C2 is dragged down to C6. What do C3 to C6 get?",
  ["The formula is copied, adjusted to =A3*B3, =A4*B4 …", "They all show the same value as C2", "They all keep =A2*B2 exactly", "Only C2's formatting is copied, not the formula"],
  "AutoFill can copy cells, fill a series, or copy formulas; when it copies a formula, relative references move row by row, so C3 gets =A3*B3.", 0)
F("x-a5-autofill-code", 'A', 1, ['試算表', '自動填滿'], "B2 = `R08`，B3 = `R09`。選取兩格後用自動填滿拖至 B6，B6 會顯示甚麼？",
  "文字後的數字會逐格加 1，並保留位數：R10、R11、R12。",
  "B2 = `R08` and B3 = `R09`. Both are selected and AutoFilled down to B6. What does B6 show?",
  "The number after the text goes up by 1 in each cell, keeping its width: R10, R11, R12.", ['R12'])
YN("x-a5-leading-zero", 'A', 1, ['試算表', '儲存格格式'], "把 `00731` 這類學生編號輸入格式為**數值**的儲存格，儲存格會保留前面的 0 嗎？",
   "不會。數值格式會把它當作數字 731，前面的 0 會消失；編號應使用文字格式（而且編號也不用計算）。",
   "Student IDs such as `00731` are typed into cells formatted as **Number**. Will the cells keep the leading zeros?",
   "No. Number format treats it as the number 731 and drops the zeros; IDs should use Text format (they are never calculated anyway).", False)
M("x-a5-mean-no-func", 'A', 1, ['試算表', '運算次序'], "不使用任何函數，哪一條公式可求出 C2、C3 和 C4 的平均值？",
  ["=(C2+C3+C4)/3", "=C2+C3+C4/3", "=(C2:C4)/3", "=(C2+C3+C4)/4"],
  "要先把三個數加起來再除以 3，所以加法要放在括號內；沒有括號時只有 C4 被除。冒號範圍只能在函數內使用。",
  "Without using any function, which formula gives the mean of C2, C3 and C4?",
  ["=(C2+C3+C4)/3", "=C2+C3+C4/3", "=(C2:C4)/3", "=(C2+C3+C4)/4"],
  "The three values must be added before dividing by 3, so the addition goes in brackets; without them only C4 is divided. A colon range only works inside a function.", 0)
F("x-a5-average-fill", 'A', 1, ['試算表', 'AVERAGE'], "寫出一條使用 AVERAGE 函數的公式，求 C2 至 C9 的平均值。",
  "`=AVERAGE(C2:C9)`：AVERAGE 把範圍內的數值加起來，再除以數值的個數。",
  "Write a formula using the AVERAGE function to find the mean of C2 to C9.",
  "`=AVERAGE(C2:C9)`: AVERAGE adds the numbers in the range and divides by how many numbers there are.", ['=AVERAGE(C2:C9)', 'AVERAGE(C2:C9)'])
F("x-a5-sum-count", 'A', 2, ['試算表', 'COUNT'], "完成公式，使它求出 C2:C9 中各數值的平均值：`=SUM(C2:C9)/____(C2:C9)`",
  "平均值 = 總和 ÷ 數值的個數，所以用 COUNT；COUNTA 會把文字儲存格也數在內。",
  "Complete the formula so that it gives the mean of the numbers in C2:C9: `=SUM(C2:C9)/____(C2:C9)`",
  "Mean = total ÷ how many numbers, so use COUNT; COUNTA would also count cells holding text.", ['COUNT'])
M("x-a5-average-text", 'A', 2, ['試算表', 'AVERAGE'], "C2:C5 依次是 40、55、`請假`、61（C4 是文字）。哪一條公式可得出分數的正確平均值？",
  ["=AVERAGE(C2:C5)", "=(C2+C3+C4+C5)/4", "=SUM(C2:C5)/4", "=SUM(C2:C5)/COUNTA(C2:C5)"],
  "AVERAGE 會略過文字，(40 + 55 + 61) ÷ 3 = 52；用 + 把文字相加會出現 #VALUE!；除以 4 或 COUNTA 會把請假也當作一個分數，得 39。",
  "C2:C5 hold 40, 55, `excused`, 61 (C4 is text). Which formula gives the correct mean of the marks?",
  ["=AVERAGE(C2:C5)", "=(C2+C3+C4+C5)/4", "=SUM(C2:C5)/4", "=SUM(C2:C5)/COUNTA(C2:C5)"],
  "AVERAGE skips text: (40 + 55 + 61) ÷ 3 = 52. Adding text with + gives #VALUE!, and dividing by 4 or by COUNTA counts the excused entry as a mark, giving 39.", 0)
M("x-a5-function-adv", 'A', 2, ['試算表', '函數'], "為甚麼 `=AVERAGE(B2:B201)` 比 `=(B2+B3+…+B201)/200` 好？",
  ["公式簡短，加入新列時也容易擴展", "計算結果比逐格相加更準確", "分數改變時它會更新，長公式不會", "它可以被複製，長公式則不可以"],
  "函數令公式保持簡短、易檢查，範圍也容易擴大；兩條公式的結果同樣準確、同樣會自動更新，也都可以複製。",
  "Why is `=AVERAGE(B2:B201)` better than `=(B2+B3+…+B201)/200`?",
  ["It stays short and is easy to extend to new rows", "It gives a more precise result than adding cells", "It updates when a mark changes; the long one does not", "It can be copied, but the long formula cannot"],
  "A function keeps the formula short and easy to check, and the range is easy to enlarge; both formulas are equally precise, both update automatically and both can be copied.", 0)
F("x-a5-countif-wild", 'A', 2, ['試算表', 'COUNTIF'], "C2:C121 記錄了班別，例如 1A、3C、5D。完成公式以計算中五學生的人數：`=COUNTIF(C2:C121,\"____\")`",
  "萬用字元 * 代表任何字元（? 代表一個字元），\"5*\" 會配對所有以 5 開頭的班別。",
  "C2:C121 hold classes such as 1A, 3C and 5D. Complete the formula to count the Form 5 students: `=COUNTIF(C2:C121,\"____\")`",
  "The wildcard * matches any characters (? matches one character), so \"5*\" matches every class starting with 5.", ['5*', '5?', '=5*', '=5?'])
M("x-a5-rank", 'A', 2, ['試算表', 'RANK', '絕對參照'], "E2 的公式要顯示 D2 在 D2:D81 所有分數中的排名，並會複製至 E81。哪一條公式正確？",
  ["=RANK(D2,D$2:D$81)", "=RANK(D2,D2:D81)", "=RANK(D$2,D2:D81)", "=RANK(D2:D81,D2)"],
  "要排名的分數 D2 須隨列改變，比較的範圍則要固定，所以範圍加 $；沒有 $ 時範圍會向下移，漏掉上面的分數。",
  "E2 must show the rank of D2 among all the scores in D2:D81, and the formula will be copied down to E81. Which formula is correct?",
  ["=RANK(D2,D$2:D$81)", "=RANK(D2,D2:D81)", "=RANK(D$2,D2:D81)", "=RANK(D2:D81,D2)"],
  "The score being ranked (D2) must change row by row, while the range must stay fixed, so the range gets $; without $ the range slides down and misses the scores above.", 0)
M("x-a5-sumif-abs", 'A', 3, ['試算表', 'SUMIF', '絕對參照'], "C3:C62 是社名，E3:E62 是分數，H3:H6 列出四個社名。I3 要顯示 H3 那一社的總分，並會複製至 I6。哪一條公式正確？",
  ["=SUMIF($C$3:$C$62,H3,$E$3:$E$62)", "=SUMIF(C3:C62,H3,E3:E62)", "=SUMIF($C$3:$C$62,$H$3,$E$3:$E$62)", "=SUMIF($E$3:$E$62,H3,$C$3:$C$62)"],
  "兩個數據範圍要固定（加 $），條件 H3 則要隨列改為 H4、H5、H6；若 H3 也加 $，每格都只會計算第一個社。",
  "C3:C62 hold house names, E3:E62 hold points, and H3:H6 list the four houses. I3 must show the total points of the house in H3 and be copied down to I6. Which formula is correct?",
  ["=SUMIF($C$3:$C$62,H3,$E$3:$E$62)", "=SUMIF(C3:C62,H3,E3:E62)", "=SUMIF($C$3:$C$62,$H$3,$E$3:$E$62)", "=SUMIF($E$3:$E$62,H3,$C$3:$C$62)"],
  "Both data ranges must stay fixed ($), while the criteria H3 must change to H4, H5 and H6; with $ on H3 too, every cell would total the first house only.", 0)
F("x-a5-nested-if", 'A', 1, ['試算表', 'IF'], "結果：75 分或以上為 M（優異），50 至 74 分為 P（及格），50 分以下為 F。完成公式：`=IF(B2>=75,\"M\",IF(B2>=____,\"P\",\"F\"))`",
  "第一個 IF 已處理 75 分或以上，第二個 IF 只需判斷是否達 50 分：是則 P，否則 F。",
  "Results: M (merit) for 75 or above, P (pass) for 50 to 74, F below 50. Complete the formula: `=IF(B2>=75,\"M\",IF(B2>=____,\"P\",\"F\"))`",
  "The first IF already handles 75 and above, so the second IF only checks whether the mark reaches 50: P if so, otherwise F.", ['50'])
F("x-a5-if-count", 'A', 2, ['試算表', 'IF'], "一條巢狀 IF 公式要把分數分成 **6** 個等級。最少需要多少個 IF 函數？",
  "每個 IF 分出一個等級，最後一個 IF 的「否則」部分剩下最後一個等級，所以 6 個等級需要 6 − 1 = 5 個 IF。",
  "A nested IF formula must sort marks into **6** grade bands. What is the smallest number of IF functions needed?",
  "Each IF splits off one band, and the 'else' part of the last IF leaves the final band, so 6 bands need 6 − 1 = 5 IFs.", ['5'])
M("x-a5-lookup-bounds", 'A', 2, ['試算表', 'XLOOKUP'], "等級：A 85–100、B 70–84、C 55–69、D 0–54。要用 XLOOKUP 找「下一個較小值」的方式定等級，等級表中 A、B、C、D 旁的「最低分」應分別填上：",
  ["85、70、55、0", "100、84、69、54", "84、69、54、0", "86、71、56、1"],
  "近似查找會找不大於分數的那個界線，所以每個等級要填它的**最低**分數，D 由 0 開始，否則 0 至 54 分會找不到等級。",
  "Grades: A 85–100, B 70–84, C 55–69, D 0–54. For an XLOOKUP that finds the 'next smaller' value, what goes in the 'Min mark' cells beside A, B, C and D?",
  ["85, 70, 55, 0", "100, 84, 69, 54", "84, 69, 54, 0", "86, 71, 56, 1"],
  "An approximate lookup finds the bound not greater than the mark, so each grade needs its **lowest** mark, with D starting at 0; otherwise marks from 0 to 54 find no grade.", 0)
F("x-a5-xlookup-mode", 'A', 3, ['試算表', 'XLOOKUP'], "參看下面的工作表。C2 的公式是 `=XLOOKUP(B2,$F$2:$F$5,$E$2:$E$5,,____)`。match_mode 應填甚麼數值，才能在找不到相同分數時傳回**下一個較小**最低分的等級？",
  "match_mode −1 表示「完全符合，否則下一個較小的項目」：72 分找不到 72，便取 70，傳回 B。",
  "Look at the worksheet below. C2 holds `=XLOOKUP(B2,$F$2:$F$5,$E$2:$E$5,,____)`. Which match_mode value returns the grade of the **next smaller** Min mark when there is no exact match?",
  "match_mode −1 means 'exact match, or else the next smaller item': 72 is not in the list, so it takes 70 and returns B.", ['-1', '−1'], fig=GRADES)
F("x-a5-countif-grade", 'A', 1, ['試算表', 'COUNTIF'], 'C2:C9 依次是 A、B、B、C、A、B、D、B。`=COUNTIF(C2:C9,"B")` 的結果是多少？',
  "數一數等於 B 的儲存格：C3、C4、C7、C9，共 4 個。",
  'C2:C9 hold A, B, B, C, A, B, D, B in order. What is the result of `=COUNTIF(C2:C9,"B")`?',
  "Count the cells equal to B: C3, C4, C7 and C9 — 4 of them.", ['4'])
YN("x-a5-filter-hidden", 'A', 1, ['試算表', '篩選'], "用篩選只顯示等級 A 的列之後，其他列已經從工作表中**刪除**了嗎？",
   "沒有。篩選只是暫時隱藏不符合條件的列，清除篩選後它們會再出現。",
   "After a filter shows only the rows with grade A, have the other rows been **deleted** from the worksheet?",
   "No. A filter only hides the rows that do not match for now; they come back when the filter is cleared.", False)
M("x-a5-whatif", 'A', 1, ['試算表', '假設分析'], "試算表中「假設分析」的主要目的是：",
  ["看看輸入數值改變時結果如何變化", "檢查每個輸入值是否在有效範圍內", "把記錄排列成有用的次序", "找出符合某個條件的記錄"],
  "假設分析改變輸入值（假設），預測和比較不同情況下的結果；檢查範圍是數據驗證，後兩項是排序和篩選。",
  "The main purpose of what-if analysis in a spreadsheet is to:",
  ["see how results change when input values change", "check that each input is within a valid range", "sort the records into a useful order", "pick out the records that meet a condition"],
  "What-if analysis changes the inputs (assumptions) to predict and compare results; checking ranges is data validation, and the last two are sorting and filtering.", 0)
F("x-a5-scenario-count", 'A', 2, ['試算表', '分析藍本管理員'], "班會比較謝師宴方案：酒店 H 可選套餐 1 或套餐 2；餐廳 R 只有一款套餐；會所 C 可選自助餐、套餐或燒烤。每個可行方案是一個分析藍本。共要建立多少個分析藍本？",
  "2 + 1 + 3 = 6 個方案，每個方案一個分析藍本。",
  "A class compares graduation dinner plans: Hotel H with menu 1 or menu 2; Restaurant R with one set menu; Clubhouse C with buffet, set dinner or BBQ. Each possible plan is one scenario. How many scenarios are needed?",
  "2 + 1 + 3 = 6 plans, one scenario each.", ['6'])
M("x-a5-not-changing", 'A', 2, ['試算表', '分析藍本管理員'], "在謝師宴方案的分析藍本中，哪一項在每個方案都相同，所以**不應**設為變數儲存格？",
  ["總預算", "每位價錢", "賓客人數", "服務費"],
  "變數儲存格是每個方案會改變的輸入值；總預算是用來比較的固定限制，不隨方案改變。",
  "In the scenarios for the dinner plans, which value is the same in every plan, so it should **not** be a changing cell?",
  ["The total budget", "The price per head", "The number of guests", "The service charge"],
  "Changing cells are the inputs that differ between plans; the total budget is a fixed limit used for comparison and does not change.", 0)
F("x-a5-changing-cells", 'A', 2, ['試算表', '分析藍本管理員'], "參看下面的工作表，B5 的公式是 `=B2*B3*(1+B4)`。每個方案有自己的每位價錢、賓客人數和服務費。「變數儲存格」應填上哪個範圍？",
  "會隨方案改變的是 B2（每位價錢）、B3（人數）和 B4（服務費），即 B2:B4；B1 預算固定，B5 是公式結果。",
  "Look at the worksheet below; B5 holds `=B2*B3*(1+B4)`. Each plan has its own price per head, number of guests and service charge. Which range goes in the **Changing cells** box?",
  "The values that change between plans are B2 (price), B3 (guests) and B4 (service charge): B2:B4. B1, the budget, is fixed, and B5 is the formula result.", ['B2:B4', '$B$2:$B$4'], fig=DINNER)
YN("x-a5-scenario-budget", 'A', 2, ['試算表', '分析藍本管理員'], "參看下面的工作表。分析藍本「會所燒烤」把 B2 改為 380、B3 改為 75、B4 保持 10%。這個方案在 $30 000 預算之內嗎？",
   "380 × 75 × 1.1 = 31 350，超出 30 000 的預算。",
   "Look at the worksheet below. The scenario 'Clubhouse BBQ' sets B2 to 380 and B3 to 75, with B4 still 10%. Is this plan within the $30 000 budget?",
   "380 × 75 × 1.1 = 31 350, which is over the 30 000 budget.", False, fig=DINNER)
F("x-a5-best-two", 'A', 1, ['試算表'], "一名參賽者三次嘗試的分數是 8、14 和 11。最終分數是最好兩次的平均值。最終分數是多少？",
  "最好的兩次是 14 和 11：(14 + 11) ÷ 2 = 12.5。",
  "A player's three tries score 8, 14 and 11. The final score is the mean of the best **two**. What is the final score?",
  "The best two are 14 and 11: (14 + 11) ÷ 2 = 12.5.", ['12.5'])
M("x-a5-best-two-formula", 'A', 3, ['試算表', '函數'], "哪一條公式可求出 C2:E2 三個分數中最好**兩個**的平均值？",
  ["=(LARGE(C2:E2,1)+LARGE(C2:E2,2))/2", "=(LARGE(C2:E2,1)+LARGE(C2:E2,3))/2", "=SUM(C2:E2)-MIN(C2:E2)/2", "=(SUM(C2:E2)-MAX(C2:E2))/2"],
  "LARGE(範圍,k) 取第 k 大的值，第 1 和第 2 大相加再除以 2 即可；第三個選項只把 MIN 除以 2（先除後減），第四個選項刪去了最高分。",
  "Which formula gives the mean of the best **two** of the three scores in C2:E2?",
  ["=(LARGE(C2:E2,1)+LARGE(C2:E2,2))/2", "=(LARGE(C2:E2,1)+LARGE(C2:E2,3))/2", "=SUM(C2:E2)-MIN(C2:E2)/2", "=(SUM(C2:E2)-MAX(C2:E2))/2"],
  "LARGE(range,k) gives the k-th largest value, so add the 1st and 2nd largest and divide by 2; the third option divides only MIN by 2 (division before subtraction), and the fourth removes the top score.", 0)
F("x-a5-left-code", 'A', 2, ['試算表', '文字函數'], "B2 的編號如 `J07` 或 `S12`，第一個字母 J 代表初中、S 代表高中。完成公式，使 C2 顯示組別：`=IF(____(B2,1)=\"J\",\"初中\",\"高中\")`",
  "代表組別的字母在最左邊，用 LEFT(B2,1) 取出第一個字元。",
  "Codes in B2 look like `J07` or `S12`: the first letter J means junior and S means senior. Complete the formula so that C2 shows the section: `=IF(____(B2,1)=\"J\",\"Junior\",\"Senior\")`",
  "The letter is the leftmost character, so LEFT(B2,1) takes the first character.", ['LEFT'])
M("x-a5-xlookup-sheet", 'A', 3, ['試算表', 'XLOOKUP', '絕對參照'], "工作表 `Houses` 的 A2:A5 是社的代號，B2:B5 是社名。在工作表 `Members` 中，D2 要按 C2 的代號顯示社名，並會複製至 D301。哪一條公式正確？",
  ["=XLOOKUP(C2,Houses!$A$2:$A$5,Houses!$B$2:$B$5)", "=XLOOKUP(C2,Houses!A2:A5,Houses!B2:B5)", "=XLOOKUP(C2,Houses!$B$2:$B$5,Houses!$A$2:$A$5)", "=XLOOKUP($C$2,Houses!$A$2:$A$5,Houses!$B$2:$B$5)"],
  "搜尋範圍（代號）和傳回範圍（社名）要固定，C2 則要隨列改變；沒有 $ 的話範圍會下移，$C$2 則令每列都查第一位成員。",
  "Worksheet `Houses` has house codes in A2:A5 and house names in B2:B5. In worksheet `Members`, D2 must show the house name for the code in C2, and is copied down to D301. Which formula is correct?",
  ["=XLOOKUP(C2,Houses!$A$2:$A$5,Houses!$B$2:$B$5)", "=XLOOKUP(C2,Houses!A2:A5,Houses!B2:B5)", "=XLOOKUP(C2,Houses!$B$2:$B$5,Houses!$A$2:$A$5)", "=XLOOKUP($C$2,Houses!$A$2:$A$5,Houses!$B$2:$B$5)"],
  "The search range (codes) and return range (names) must stay fixed while C2 changes row by row; without $ the ranges slide down, and $C$2 makes every row look up the first member.", 0)
M("x-a5-pivot-sum", 'A', 2, ['試算表', '樞紐分析表'], "樞紐分析表要顯示每個組別的最終分數**總和**。哪一個設定正確？",
  ["列：組別；值：最終分數（加總）", "列：最終分數；值：組別（計數）", "列：組別；值：最終分數（計數）", "列：組別；值：最終分數（最大值）"],
  "每個組別一列，所以組別放在「列」；要求分數總和，最終分數放在「值」並用加總。計數只會數有多少人。",
  "A pivot table must show the **total** Final Score of each group. Which set-up is correct?",
  ["Rows: Group; Values: Final Score (Sum)", "Rows: Final Score; Values: Group (Count)", "Rows: Group; Values: Final Score (Count)", "Rows: Group; Values: Final Score (Max)"],
  "One row per group, so Group goes in Rows; for the total score, Final Score goes in Values summarised by Sum. Count would only count the players.", 0)
M("x-a5-line-chart-use", 'A', 2, ['試算表', '圖表'], "以下哪一組數據最適合用**折線圖**表示？",
  ["一間店兩年內每月的營業額", "六個社各自的總分", "水果攤各種水果佔總銷量的比例", "40 名學生的身高與臂展"],
  "折線圖顯示數值隨時間的變化趨勢；比較類別用棒形圖，佔整體比例用圓形圖，兩個變量的關係用散佈圖。",
  "Which data suits a **line chart** best?",
  ["A shop's monthly sales over two years", "The total points of each of six houses", "Each fruit's share of a fruit stall's sales", "Height against arm span for 40 students"],
  "A line chart shows a trend over time; compare categories with a bar chart, show shares of a whole with a pie chart, and show the relation of two variables with a scatter chart.", 0)

# ---------------------------------------------------------------- Chapter 6: database management system
PARCEL = (table([160, 140, 130], [['欄位名稱', '數據類型', '欄位長度'], ['PARCEL_ID', '文字', '10'], ['RECEIVER', 'X', '40'], ['SEND_DATE', 'Y', '–'], ['PAID', 'Z', '–']], align='llc'),
          table([160, 140, 130], [['Field name', 'Data type', 'Field length'], ['PARCEL_ID', 'Text', '10'], ['RECEIVER', 'X', '40'], ['SEND_DATE', 'Y', '–'], ['PAID', 'Z', '–']], align='llc'))
PLANT = table([80, 100, 80, 140], [['PID', 'HEIGHT', 'BED', 'TYPE'], ['P1', '42', 'N1', 'herb'], ['P2', '15', 'S2', 'flower'], ['P3', '60', 'N1', 'vegetable'],
                                  ['P4', '33', 'S1', 'herb'], ['P5', '51', 'S2', 'herb'], ['P6', '27', 'N2', 'flower']])
HOUSE = table([110, 110, 100], [['HOUSE', 'NAME', 'SCORE'], ['Blue', 'Kit', '88'], ['Blue', 'Ada', '75'], ['Blue', 'Zoe', '61'], ['Green', 'Bob', '90'],
                                ['Green', 'Max', '70'], ['Red', 'Ann', '95'], ['Red', 'Lin', '52']])
APP = table([60, 100, 90, 95, 80, 70], [['APPID', 'NAME', 'DEV', 'TYPE', 'SIZE_MB', 'RATING'], ['A11', 'StarMath', 'Kiwi Lab', 'education', '85', '4.5'],
                                       ['A12', 'BeatBox', 'Moon Soft', 'music', '120', '3.9'], ['A13', 'WordQuest', 'Kiwi Lab', 'education', '40', '4.8'],
                                       ['A14', 'PixelRun', 'Nova', 'game', '300', '4.1'], ['A15', 'TuneUp', 'Kiwi Lab', 'music', '65', '4.6'],
                                       ['A16', 'SkyDash', 'Nova', 'game', '450', '3.7']])
HIKER = table([70, 130, 80, 110], [['HID', 'NAME', 'CLASS', 'JOIN_YEAR'], ['H07', 'Ng Ka Ho', '4C', '2024'], ['H12', 'Lam Wing', '5A', '2023'],
                                  ['H15', 'Ngai Tsz', '4A', '2025'], ['H21', 'Yip Ming', '6B', '2021'], ['H26', 'Ng Wai', '5A', '2022'], ['H30', 'Chan Lok', '4C', '2025']])

M("x-a6-not-dbms", 'A', 1, ['數據庫管理系統'], "以下哪一個**不是**數據庫管理系統（DBMS）軟件？",
  ["Microsoft Excel", "Microsoft Access", "MySQL", "PostgreSQL"],
  "Excel 是試算表軟件，雖然也能存放表格數據，但不是數據庫管理系統；Access、MySQL 和 PostgreSQL 都是 DBMS。",
  "Which of these is **not** database management system (DBMS) software?",
  ["Microsoft Excel", "Microsoft Access", "MySQL", "PostgreSQL"],
  "Excel is spreadsheet software — it can hold tables of data, but it is not a DBMS; Access, MySQL and PostgreSQL are all DBMSs.", 0)
YN("x-a6-alter-structure", 'A', 1, ['數據庫管理系統'], "數據庫管理系統可以更改一個現有數據表的結構嗎？例如為它加入一個新欄位。",
   "可以。DBMS 除了新增、搜尋和刪除記錄外，也可以修改數據表結構，例如加入或刪除欄位、改變欄位長度。",
   "Can a DBMS change the structure of an existing table, for example by adding a new field to it?",
   "Yes. Besides adding, searching and deleting records, a DBMS can change a table's structure, such as adding or removing fields or changing a field's length.", True)
M("x-a6-record-field", 'A', 1, ['數據庫', '記錄', '欄位'], "在圖書館的借書數據庫中，以下哪一項描述正確？",
  ["一位借書人的資料是一個記錄，由多個欄位組成", "一位借書人的所有資料都存放在一個欄位內", "一個數據庫只可以有一個數據表", "數據表的每一直欄存放一個記錄"],
  "每個記錄（一列）描述一位借書人，由姓名、電話等欄位組成；一個數據庫可以有多個數據表；欄位才是直欄。",
  "In a library loans database, which statement is correct?",
  ["One borrower's details form one record made of several fields", "All of one borrower's details are stored in a single field", "A database can contain only one table", "A table stores one record in each column"],
  "Each record (row) describes one borrower and is made of fields such as name and phone; a database can hold many tables; the columns are the fields.", 0)
M("x-a6-query-object", 'A', 1, ['數據庫管理系統', '查詢'], "哪一種 DBMS 物件主要用來抽取符合條件的記錄，例如所有 2010 年後出生的會員？",
  ["查詢", "表單", "報告", "數據表"],
  "查詢按條件從一個或多個數據表抽取記錄；表單用於輸入，報告用於整齊地輸出，數據表則用來儲存數據。",
  "Which DBMS object is mainly used to pull out the records that meet conditions, such as all members born after 2010?",
  ["Query", "Form", "Report", "Table"],
  "A query extracts records that meet conditions from one or more tables; forms are for input, reports for neat output, and tables for storing the data.", 0)
M("x-a6-object-flow", 'A', 1, ['數據庫管理系統', '表單', '報告'], "在 DBMS 中，「輸入數據 → 取出合乎條件的數據 → 整齊地輸出」三個步驟，通常分別使用哪些物件？",
  ["表單 → 查詢 → 報告", "數據表 → 表單 → 報告", "表單 → 報告 → 查詢", "報告 → 查詢 → 表單"],
  "表單提供方便的介面輸入數據，查詢按條件取出數據，報告則把結果以設計好的版面輸出；數據表只負責儲存。",
  "In a DBMS, which objects are usually used, in order, to 'enter data → pull out the data that meets conditions → output it neatly'?",
  ["Form → Query → Report", "Table → Form → Report", "Form → Report → Query", "Report → Query → Form"],
  "A form gives a friendly screen for entering data, a query extracts data by conditions, and a report prints the result in a designed layout; tables only store the data.", 0)
YN("x-a6-query-multi", 'A', 2, ['查詢'], "一個查詢可以同時從多於一個數據表中取得數據嗎？",
   "可以。查詢可以經共同欄位（例如會員編號）連接多個數據表，一次取出相關的數據。",
   "Can one query take data from more than one table?",
   "Yes. A query can join several tables through a shared field (such as a member ID) and pull out related data in one go.", True)
M("x-a6-form-not-adv", 'A', 2, ['表單'], "以下哪一項**不是**以表單輸入數據的好處？",
  ["表單本身儲存數據，因此不需要數據表", "下拉式選單令輸入更容易和快捷", "可以用驗證規則檢查輸入", "可以把相關數據表的欄位一併顯示"],
  "表單只是輸入和顯示數據的介面，數據仍然儲存在數據表中。",
  "Which is **not** an advantage of using a form for data entry?",
  ["The form stores the data, so no table is needed", "Drop-down lists make entry easier and faster", "Input can be checked by validation rules", "Fields from related tables can be shown together"],
  "A form is only an interface for entering and showing data; the data is still stored in tables.", 0)
M("x-a6-data-types", 'A', 2, ['數據類型'], "下圖是速遞公司數據表 PARCEL 的結構，PAID 記錄運費是否已付。X、Y、Z 最合適的數據類型是：",
  ["文字、日期、布林", "數字、日期、文字", "文字、文字、整數", "文字、日期、浮點"],
  "收件人姓名是文字；寄件日期用日期類型才可正確排序和計算；是否已付只有兩個可能值，用布林（是／否）最合適。",
  "The diagram shows the structure of a courier's table PARCEL; PAID records whether the fee has been paid. The most suitable data types for X, Y and Z are:",
  ["Text, Date, Boolean", "Number, Date, Text", "Text, Text, Integer", "Text, Date, Float"],
  "A receiver's name is text; the sending date should use the Date type so it sorts and calculates correctly; paid-or-not has only two values, so Boolean (Yes/No) fits best.", 0, fig=PARCEL)
M("x-a6-pk-choice", 'A', 1, ['主鍵'], "參看下圖的數據表結構。哪一個欄位最適合作為主鍵？",
  ["PARCEL_ID", "RECEIVER", "SEND_DATE", "PAID"],
  "每件包裹的編號都不同，可唯一識別一個記錄；收件人和寄件日期都可能重複，PAID 只有兩個值。",
  "Look at the table structure below. Which field is most suitable as the primary key?",
  ["PARCEL_ID", "RECEIVER", "SEND_DATE", "PAID"],
  "Every parcel has a different ID, so it identifies one record uniquely; receivers and dates can repeat, and PAID has only two values.", 0, fig=PARCEL)
M("x-a6-pieces-field", 'A', 2, ['數據類型', '欄位長度'], "數據表 PARCEL 加入新欄位 PIECES，記錄每件包裹內有多少件物品（不會多於 50 件）。最合適的欄位結構是：",
  ["整數，長度 2", "浮點，長度 6（2 位小數）", "整數，長度 50", "文字，長度 2"],
  "件數是整數，最多 50，兩位數字已足夠；欄位長度是位數，不是最大值；文字類型則不能直接計算總數。",
  "A new field PIECES is added to PARCEL to store how many items are in each parcel (never more than 50). The most suitable field structure is:",
  ["Integer, length 2", "Float, length 6 (2 decimal places)", "Integer, length 50", "Text, length 2"],
  "A count is a whole number of at most 50, so two digits are enough; the field length is the number of digits, not the largest value; Text could not be totalled directly.", 0)
M("x-a6-height-rule", 'A', 2, ['數據驗證'], "欄位 HEIGHT_CM 記錄學生的身高（厘米）。最好的驗證規則是：",
  [">= 100 And <= 220", ">= 100 Or <= 220", ">= 0 And <= 999", "Length = 3"],
  "身高應在合理範圍內，上下限都要用 And 同時成立；用 Or 的話任何數值都會通過，0 至 999 的範圍太寬，長度 = 3 也會接受 999。",
  "Field HEIGHT_CM stores students' heights in cm. The best validation rule is:",
  [">= 100 And <= 220", ">= 100 Or <= 220", ">= 0 And <= 999", "Length = 3"],
  "A height should be within a sensible range, so both limits must hold together (And); with Or every value passes, 0 to 999 is far too wide, and Length = 3 accepts 999.", 0)
YN("x-a6-max-records", 'A', 2, ['數據表設計'], "建立數據表時，必須先設定它最多可以儲存多少個記錄嗎？",
   "不用。數據表可以儲存大量記錄，建立時要決定的是欄位、數據類型、長度和主鍵；記錄的次序也可隨時用排序改變。",
   "When creating a table, must you set the maximum number of records it can hold?",
   "No. A table can store a large number of records; what you decide when creating it is the fields, data types, lengths and the primary key, and record order can be changed by sorting at any time.", False)
M("x-a6-same-output", 'A', 3, ['SQL'], "`SELECT * FROM CLUB` 和 `SELECT * FROM CLUB WHERE FORM = 5` 的輸出完全相同。以下哪一項**必定**正確？",
  ["CLUB 每個記錄（如有）的 FORM 都是 5", "CLUB 總共剛好有 5 個記錄", "CLUB 是沒有任何記錄的空表", "CLUB 只有一個欄位，就是 FORM"],
  "WHERE 沒有篩走任何記錄，表示所有記錄都符合 FORM = 5；空表也符合這個情況，但不是必然；記錄數目和欄位數目則與此無關。",
  "`SELECT * FROM CLUB` and `SELECT * FROM CLUB WHERE FORM = 5` give exactly the same output. Which **must** be true?",
  ["Every record in CLUB (if any) has FORM = 5", "CLUB contains exactly 5 records in total", "CLUB is an empty table with no records", "CLUB has only one field, which is FORM"],
  "The WHERE clause removed nothing, so every record satisfies FORM = 5; an empty table also fits, but it is not a must; the number of records or fields does not matter.", 0)
F("x-a6-min-in", 'A', 2, ['SQL', '聚合函數'], "數據表 PLANT 如下。`SELECT MIN(HEIGHT) FROM PLANT WHERE BED IN ('N1','S2')` 的結果是多少？",
  "BED 是 N1 或 S2 的記錄：P1 42、P2 15、P3 60、P5 51，最小值是 15。",
  "The table PLANT is shown below. What is the result of `SELECT MIN(HEIGHT) FROM PLANT WHERE BED IN ('N1','S2')`?",
  "Records with BED N1 or S2: P1 42, P2 15, P3 60, P5 51; the smallest is 15.", ['15'], fig=PLANT)
M("x-a6-between-order", 'A', 2, ['SQL', '排序'], "數據表 PLANT 如下。`SELECT PID, HEIGHT FROM PLANT WHERE HEIGHT BETWEEN 33 AND 51 ORDER BY HEIGHT DESC` 的輸出次序是：",
  ["P5 (51)、P1 (42)、P4 (33)", "P4 (33)、P1 (42)、P5 (51)", "P1 (42)"],
  "BETWEEN 包括兩端的 33 和 51，所以 P4、P1、P5 都入選；DESC 由大至小排列。",
  "The table PLANT is shown below. In what order does `SELECT PID, HEIGHT FROM PLANT WHERE HEIGHT BETWEEN 33 AND 51 ORDER BY HEIGHT DESC` output its rows?",
  ["P5 (51), P1 (42), P4 (33)", "P4 (33), P1 (42), P5 (51)", "P1 (42)"],
  "BETWEEN includes both ends, 33 and 51, so P4, P1 and P5 are all chosen; DESC sorts from largest to smallest.", 0, fig=PLANT)
F("x-a6-having-rows", 'A', 3, ['SQL', 'GROUP BY'], "數據表 PLANT 如下。`SELECT TYPE, COUNT(*) FROM PLANT GROUP BY TYPE HAVING COUNT(*) > 1` 會輸出多少列？",
  "分組後：herb 3、flower 2、vegetable 1。HAVING 只保留數目大於 1 的組，即 herb 和 flower 兩列。",
  "The table PLANT is shown below. How many rows does `SELECT TYPE, COUNT(*) FROM PLANT GROUP BY TYPE HAVING COUNT(*) > 1` output?",
  "The groups are herb 3, flower 2 and vegetable 1. HAVING keeps only groups with a count above 1: herb and flower, 2 rows.", ['2'], fig=PLANT)
M("x-a6-like-suffix", 'A', 2, ['SQL', 'LIKE'], "`SELECT NAME FROM STUDENT WHERE CLASS LIKE '%C' ORDER BY NAME DESC` 會列出：",
  ["班別以 C 結尾（1C、2C…）的學生姓名，由 Z 至 A", "班別以 C 結尾（1C、2C…）的學生姓名，由 A 至 Z", "班別名稱就是「%C」的學生姓名，由 Z 至 A", "班別以 C 開頭的學生姓名，由 Z 至 A"],
  "% 代表任意數目的字元，'%C' 配對以 C 結尾的班別；DESC 表示由 Z 至 A 排列。",
  "What does `SELECT NAME FROM STUDENT WHERE CLASS LIKE '%C' ORDER BY NAME DESC` list?",
  ["Names of students in classes ending in C (1C, 2C…), Z to A", "Names of students in classes ending in C (1C, 2C…), A to Z", "Names of students in a class literally named '%C', Z to A", "Names of students in classes starting with C, Z to A"],
  "% stands for any number of characters, so '%C' matches classes ending in C; DESC sorts from Z to A.", 0)
YN("x-a6-contradiction", 'A', 2, ['SQL'], "`SELECT NAME FROM MEMBER WHERE AGE > 30 AND AGE < 20` 有語法錯誤嗎？",
   "沒有。語句的寫法正確，可以執行；只是沒有年齡能同時大於 30 又小於 20，所以永遠沒有輸出。",
   "Does `SELECT NAME FROM MEMBER WHERE AGE > 30 AND AGE < 20` contain a syntax error?",
   "No. The statement is written correctly and runs; it just never returns anything, because no age can be over 30 and under 20 at the same time.", False)
M("x-a6-dbms-function", 'A', 1, ['數據庫管理系統'], "以下哪一項是數據庫管理系統的主要功能？",
  ["定義數據表及儲存、檢索數據", "在格子中計算公式並繪畫圖表", "排版文字和圖像以便列印成頁"],
  "DBMS 管理數據庫的結構，並負責儲存、組織和檢索數據；第二項是試算表的功能，第三項是桌面排版軟件的功能。",
  "Which is a main function of a database management system?",
  ["Defining tables and storing, organising and retrieving data", "Calculating formulas in a grid of cells and drawing charts", "Laying out text and images into pages for printing"],
  "A DBMS manages the database structure and stores, organises and retrieves data; the second is what a spreadsheet does, and the third is desktop publishing.", 0)
M("x-a6-dbms-vs-sheet", 'A', 2, ['數據庫管理系統', '試算表'], "與試算表比較，以下哪一項是數據庫管理系統的優點？",
  ["可處理大量記錄，供多人同時使用", "用少量數字繪畫圖表時較快捷", "使用前不需要規劃任何欄位", "數值改變時會自動重新計算公式"],
  "DBMS 適合大量數據、多個相關數據表和多用戶同時存取；繪圖和自動重算是試算表的強項，而 DBMS 需要先設計數據表結構。",
  "Compared with a spreadsheet, which is an advantage of a DBMS?",
  ["It handles far more records and many users at once", "It is quicker for charting a few numbers", "It needs no planning of fields before use", "It recalculates formulas when a value changes"],
  "A DBMS suits large amounts of data, related tables and many users at the same time; charting and automatic recalculation are spreadsheet strengths, and a DBMS needs its table structure designed first.", 0)
M("x-a6-split-tables", 'A', 2, ['數據表設計'], "游泳教練把泳員編號、姓名、電話和每場比賽的時間都記在同一張試算表中，現在要改為兩個數據表。哪一個設計最好？",
  ["SWIMMER(SID, NAME, PHONE) 和 RESULT(SID, RACE, TIME)", "SWIMMER(NAME, PHONE) 和 RESULT(RACE, TIME)", "SWIMMER(SID, NAME, TIME) 和 RESULT(SID, PHONE, RACE)", "SWIMMER(SID, NAME, PHONE, TIME) 和 RESULT(RACE, TIME)"],
  "個人資料放在 SWIMMER，每場成績放在 RESULT，兩表都有 SID 以連接；沒有共同欄位便不知道成績屬於誰。",
  "A swimming coach keeps swimmer ID, name, phone and every race time in one spreadsheet, and now wants two database tables. Which design is best?",
  ["SWIMMER(SID, NAME, PHONE) and RESULT(SID, RACE, TIME)", "SWIMMER(NAME, PHONE) and RESULT(RACE, TIME)", "SWIMMER(SID, NAME, TIME) and RESULT(SID, PHONE, RACE)", "SWIMMER(SID, NAME, PHONE, TIME) and RESULT(RACE, TIME)"],
  "Personal details go in SWIMMER and each race result in RESULT, with SID in both to link them; with no shared field you could not tell whose result is whose.", 0)
M("x-a6-split-reason", 'A', 2, ['數據表設計', '數據冗餘'], "為甚麼把泳員資料和比賽成績分成兩個數據表，比一個大數據表好？",
  ["泳員資料只儲存一次，不會每場比賽重複", "每場成績只儲存一次，不會每位泳員重複", "成績數據表不再需要欄位連接泳員數據表"],
  "分表後，姓名和電話只記一次，減少重複（數據冗餘），修改時也不會出現前後不一；成績表仍要用 SID 連接泳員表。",
  "Why is it better to keep swimmers' details and race results in two tables instead of one big table?",
  ["Swimmer details are stored once, not repeated for every race", "Each race time is stored once, not repeated for every swimmer", "The results table no longer needs a field linking to swimmers"],
  "After the split, names and phones are stored once, cutting duplication (redundancy) and avoiding mismatched copies when updating; the results table still needs SID to link to the swimmers.", 0)
YN("x-a6-filter-vs-sort", 'A', 1, ['篩選', '排序'], "對數據表進行**篩選**，會改變記錄的排列次序嗎？",
   "不會。篩選只按條件顯示部分記錄；改變記錄次序的是排序。",
   "Does **filtering** a table change the order of its records?",
   "No. Filtering only shows the records that meet a condition; changing the order of records is sorting.", False)
M("x-a6-sorted-fields", 'A', 2, ['排序'], "下圖的記錄已按兩個欄位排序。排序方式是：",
  ["先按 HOUSE 遞增，再按 SCORE 遞減", "只按 SCORE 遞減", "先按 HOUSE 遞增，再按 NAME 遞增", "先按 HOUSE 遞減，再按 SCORE 遞增"],
  "HOUSE 依 Blue、Green、Red 遞增；同一社內 SCORE 由高至低（88、75、61）。NAME 在同一社內並非按字母次序。",
  "The records below have been sorted on two fields. How were they sorted?",
  ["HOUSE ascending, then SCORE descending", "SCORE descending only", "HOUSE ascending, then NAME ascending", "HOUSE descending, then SCORE ascending"],
  "HOUSE goes Blue, Green, Red (ascending); within a house SCORE goes from high to low (88, 75, 61). NAME is not in alphabetical order within a house.", 0, fig=HOUSE)
F("x-a6-criteria-form4", 'A', 2, ['查詢', '條件'], "班別名稱由 1A 至 6E。完成條件，選出中四或以上的男生：`(CLASS >= '____') AND (SEX = 'M')`",
  "文字按字元比較，'4A' 是中四最小的班名，中四、中五、中六的班名都 >= '4A'。",
  "Classes are named 1A to 6E. Complete the criteria to select boys in Form 4 or above: `(CLASS >= '____') AND (SEX = 'M')`",
  "Text is compared character by character; '4A' is the smallest Form 4 class name, and every Form 4, 5 and 6 class is >= '4A'.", ['4A', "'4A'", '4', "'4'"])
YN("x-a6-number-for-flag", 'A', 2, ['數據類型'], "一個欄位記錄會員是否已繳費。這個欄位可以使用**數字**類型，以 1 代表已繳、0 代表未繳嗎？",
   "可以。只要約定好編碼，數字 0 和 1 就能表示兩種狀態（布林類型也同樣合適）。",
   "A field records whether a member has paid. Could it use the **Number** type, storing 1 for paid and 0 for not paid?",
   "Yes. With an agreed code, the numbers 0 and 1 can stand for the two states (a Boolean type works just as well).", True)
M("x-a6-id-rule", 'A', 2, ['數據驗證'], "會員編號是字母 M 加上 4 位數字，例如 M0372。哪一條驗證規則最能描述這個要求？",
  ["第一個字元是 M，其後是 4 位數字", "數值是 1 至 9999 之間的數字", "儲存時編號欄不可以留空", "編號剛好有 4 個字元，種類不限"],
  "這是格式檢查：規定每個位置的字元類型。範圍檢查不適用於含字母的編號；不留空和長度都不足以保證格式；而且編號共有 5 個字元。",
  "Member IDs are the letter M followed by 4 digits, e.g. M0372. Which validation rule describes this best?",
  ["First character is M, then exactly 4 digits", "The value is a number between 1 and 9999", "The ID must not be left empty when saved", "The ID holds exactly 4 characters, any kind"],
  "This is a format check on what kind of character goes in each position. A range check does not fit an ID with a letter, presence or length alone cannot ensure the pattern, and the ID has 5 characters anyway.", 0)
YN("x-a6-length-not-range", 'A', 2, ['數據驗證'], "CLASS_NO 必須是 1 至 40。只用「長度 <= 2」這條規則，足以阻止所有錯誤的數值嗎？",
   "不足以。0、45、99 等都只有一或兩位，仍會通過；應使用範圍檢查（1 至 40）。",
   "CLASS_NO must be from 1 to 40. Is the rule 'length <= 2' on its own enough to stop every wrong value?",
   "No. Values such as 0, 45 and 99 have one or two digits and still pass; a range check (1 to 40) is needed.", False)
M("x-a6-dropdown", 'A', 1, ['表單'], "數據輸入表單以下拉式選單代替文字方塊輸入 HOUSE。主要好處是：",
  ["只可選擇有效的社名，減少輸入錯誤", "儲存時 HOUSE 的值會被加密", "數據表不再需要 HOUSE 欄位", "記錄會自動按 HOUSE 排序"],
  "下拉式選單只提供有效的選項，避免打錯字或輸入不存在的社名；它不會加密或排序數據，數據表仍需要該欄位。",
  "A data-entry form uses a drop-down list for HOUSE instead of a text box. The main benefit is:",
  ["Only valid houses can be chosen, so fewer errors", "The HOUSE values are encrypted when they are saved", "The table then no longer needs a HOUSE field", "The records are sorted by HOUSE automatically"],
  "A drop-down list offers only valid choices, so nobody mistypes or enters a house that does not exist; it does not encrypt or sort data, and the table still needs the field.", 0)
F("x-a6-id-count", 'A', 1, ['欄位長度'], "MEMBER_ID 是 4 位的欄位，只可存放數字，由 0000 開始。最多可以有多少個不同的編號？",
  "每一位有 10 個可能（0–9），4 位共有 10⁴ = 10 000 個編號（0000 至 9999）。",
  "MEMBER_ID is a 4-character field holding digits only, starting from 0000. At most how many different IDs can there be?",
  "Each position has 10 choices (0–9), so 4 positions give 10⁴ = 10 000 IDs (0000 to 9999).", ['10000', '10 000', '10,000'])
M("x-a6-address-key", 'A', 2, ['主鍵'], "為甚麼 HOME_ADDRESS 不適合作為會員數據表的主鍵？",
  ["地址長、會改變，家人亦可能共用", "文字欄位永遠不可以作為主鍵", "地址無法作任何形式的數據驗證", "主鍵一定要是 5 位數字的欄位"],
  "主鍵要短、唯一而且不會改變；地址又長又會因搬遷而改變，同住的家人也會重複。文字欄位（例如編號）其實可以作主鍵。",
  "Why is HOME_ADDRESS unsuitable as the primary key of a members table?",
  ["It is long, can change, and family members may share it", "Text fields can never be used as primary keys", "Addresses cannot be validated in any way", "A primary key must be a 5-digit number"],
  "A primary key should be short, unique and unchanging; an address is long, changes when people move, and is shared by family members. Text fields (such as codes) can be keys.", 0)
M("x-a6-candidate-key", 'A', 1, ['主鍵'], "除了 MEMBER_ID，以下哪一個欄位也可以唯一識別每位會員？",
  ["EMAIL", "DATE_OF_BIRTH", "NAME", "DISTRICT"],
  "每個電郵地址只屬於一人，可作候選鍵；出生日期、姓名和地區都可能有多人相同。",
  "Apart from MEMBER_ID, which field could also identify each member uniquely?",
  ["EMAIL", "DATE_OF_BIRTH", "NAME", "DISTRICT"],
  "Each email address belongs to one person, so it can be a candidate key; birthdays, names and districts can all be shared.", 0)
M("x-a6-select-fields", 'A', 1, ['SQL'], "數據表 APP 如下。哪一句 SQL 可列出每個應用程式的名稱和開發者？",
  ["SELECT NAME, DEV FROM APP", "SELECT NAME AND DEV FROM APP", "SELECT APP FROM NAME, DEV", "SELECT * FROM APP WHERE NAME, DEV"],
  "SELECT 後列出欄位（以逗號分隔），FROM 後寫數據表名稱；AND 用於連接條件，不是列出欄位。",
  "The table APP is shown below. Which SQL statement lists the name and developer of every app?",
  ["SELECT NAME, DEV FROM APP", "SELECT NAME AND DEV FROM APP", "SELECT APP FROM NAME, DEV", "SELECT * FROM APP WHERE NAME, DEV"],
  "List the fields after SELECT (separated by commas) and the table after FROM; AND joins conditions, it does not list fields.", 0, fig=APP)
F("x-a6-where-type", 'A', 1, ['SQL'], "數據表 APP 如下。完成 SQL，列出所有教育類應用程式的全部資料：`SELECT * FROM APP WHERE ____ = 'education'`",
  "類別記錄在 TYPE 欄位，條件寫成 TYPE = 'education'。",
  "The table APP is shown below. Complete the SQL to list all details of the education apps: `SELECT * FROM APP WHERE ____ = 'education'`",
  "The category is stored in the TYPE field, so the condition is TYPE = 'education'.", ['TYPE'], fig=APP)
F("x-a6-count-size", 'A', 1, ['SQL', '聚合函數'], "數據表 APP 如下。`SELECT COUNT(*) FROM APP WHERE SIZE_MB > 100` 的結果是多少？",
  "大於 100 的有 120、300、450，共 3 個。",
  "The table APP is shown below. What is the result of `SELECT COUNT(*) FROM APP WHERE SIZE_MB > 100`?",
  "The sizes above 100 are 120, 300 and 450 — 3 of them.", ['3'], fig=APP)
F("x-a6-sum-in", 'A', 2, ['SQL', '聚合函數'], "數據表 APP 如下。`SELECT SUM(SIZE_MB) FROM APP WHERE DEV IN ('Kiwi Lab','Nova')` 的結果是多少？",
  "Kiwi Lab：85 + 40 + 65 = 190；Nova：300 + 450 = 750；合共 940。",
  "The table APP is shown below. What is the result of `SELECT SUM(SIZE_MB) FROM APP WHERE DEV IN ('Kiwi Lab','Nova')`?",
  "Kiwi Lab: 85 + 40 + 65 = 190; Nova: 300 + 450 = 750; total 940.", ['940'], fig=APP)
M("x-a6-and-query", 'A', 2, ['SQL', '條件'], "數據表 APP 如下。哪一個 WHERE 子句可完成 `SELECT NAME, RATING FROM APP ____`，列出評分高於 4 的音樂應用程式？",
  ["WHERE TYPE = 'music' AND RATING > 4", "WHERE TYPE = 'music' OR RATING > 4", "WHERE TYPE = music AND RATING > 4", "WHERE TYPE = 'music', RATING > 4"],
  "兩個條件都要成立，用 AND；文字值要加單引號；條件之間不能用逗號。結果只有 TuneUp（4.6）。",
  "The table APP is shown below. Which WHERE clause completes `SELECT NAME, RATING FROM APP ____` to list the music apps rated above 4?",
  ["WHERE TYPE = 'music' AND RATING > 4", "WHERE TYPE = 'music' OR RATING > 4", "WHERE TYPE = music AND RATING > 4", "WHERE TYPE = 'music', RATING > 4"],
  "Both conditions must hold, so use AND; a text value needs single quotes; conditions cannot be joined with a comma. The result is just TuneUp (4.6).", 0, fig=APP)
F("x-a6-max-music", 'A', 1, ['SQL', '聚合函數'], "數據表 APP 如下。`SELECT MAX(SIZE_MB) FROM APP WHERE TYPE = 'music'` 的結果是多少？",
  "音樂類有 BeatBox 120 和 TuneUp 65，最大值是 120。",
  "The table APP is shown below. What is the result of `SELECT MAX(SIZE_MB) FROM APP WHERE TYPE = 'music'`?",
  "The music apps are BeatBox 120 and TuneUp 65; the largest is 120.", ['120'], fig=APP)
M("x-a6-group-order", 'A', 2, ['SQL', 'GROUP BY'], "哪一句 SQL 可顯示每個類別的平均評分，並按類別名稱由 Z 至 A 排列？",
  ["SELECT TYPE, AVG(RATING) FROM APP GROUP BY TYPE ORDER BY TYPE DESC", "SELECT TYPE, AVG(RATING) FROM APP GROUP BY TYPE ORDER BY TYPE", "SELECT TYPE, AVG(RATING) FROM APP ORDER BY TYPE DESC", "SELECT TYPE, SUM(RATING) FROM APP GROUP BY TYPE ORDER BY TYPE DESC"],
  "GROUP BY TYPE 令每個類別一列，AVG 求平均；ORDER BY 預設是遞增（A 至 Z），由 Z 至 A 要加 DESC。",
  "Which SQL statement shows the average rating of each type, with the types in Z-to-A order?",
  ["SELECT TYPE, AVG(RATING) FROM APP GROUP BY TYPE ORDER BY TYPE DESC", "SELECT TYPE, AVG(RATING) FROM APP GROUP BY TYPE ORDER BY TYPE", "SELECT TYPE, AVG(RATING) FROM APP ORDER BY TYPE DESC", "SELECT TYPE, SUM(RATING) FROM APP GROUP BY TYPE ORDER BY TYPE DESC"],
  "GROUP BY TYPE gives one row per type and AVG gives the mean; ORDER BY is ascending (A to Z) by default, so Z to A needs DESC.", 0)
F("x-a6-group-two", 'A', 3, ['SQL', 'GROUP BY'], "數據表 APP 如下。`SELECT TYPE, DEV, COUNT(*) FROM APP GROUP BY TYPE, DEV` 會輸出多少列？",
  "按類別和開發者的組合分組：education/Kiwi Lab、music/Moon Soft、music/Kiwi Lab、game/Nova，共 4 列（不是只按類別的 3 列）。",
  "The table APP is shown below. How many rows does `SELECT TYPE, DEV, COUNT(*) FROM APP GROUP BY TYPE, DEV` output?",
  "It groups by each type-and-developer pair: education/Kiwi Lab, music/Moon Soft, music/Kiwi Lab and game/Nova — 4 rows (not 3, as grouping by type alone would give).", ['4'], fig=APP)
M("x-a6-hkid-key", 'A', 2, ['主鍵', '私隱'], "為甚麼學校應避免把學生的香港身份證號碼用作主鍵，並複製到多個數據表中？",
  ["它是敏感個人資料，複製多處增加私隱風險", "兩名學生有可能持有相同的身份證號碼", "身份證號碼含有括號，因此無法在數據庫儲存", "每次換領身份證時，號碼都會隨之改變"],
  "身份證號碼是唯一而且不變的，技術上可作主鍵；但它是敏感的個人資料，主鍵會被複製到其他相關數據表，增加外洩風險。",
  "Why should a school avoid using students' HKID numbers as a primary key that gets copied into many tables?",
  ["HKID numbers are sensitive data, so copies add privacy risk", "Two students may have the same HKID number", "An HKID number has brackets, so it cannot be stored", "HKID numbers change every time a card is renewed"],
  "HKID numbers are unique and do not change, so technically they could be a key; but they are sensitive personal data, and a key gets copied into related tables, raising the risk of leaks.", 0)
M("x-a6-composite-key", 'A', 2, ['主鍵', '複合鍵'], "在校友數據表中，哪一組欄位**合起來**可以唯一識別一位畢業生？",
  ["畢業年份 + 班別 + 學號", "畢業年份 + 班別 + 姓名", "班別 + 學號 + 社別", "畢業年份 + 班別"],
  "每年都有 6A 班 12 號，所以要加上畢業年份；同一年同一班有很多人，同班同名也有可能，社別則不能分辨不同年份的學生。",
  "In an alumni table, which **combination** of fields can identify one graduate uniquely?",
  ["Graduation year + class + class number", "Graduation year + class + name", "Class + class number + house", "Graduation year + class"],
  "Every year has a 6A number 12, so the graduation year is needed; one class in one year has many students, two classmates can share a name, and the house does not tell different years apart.", 0)
M("x-a6-worst-key", 'A', 2, ['主鍵'], "以下哪一個作為校友數據表的主鍵**最不**合適？",
  ["電話號碼", "學生編號", "畢業年份 + 班別 + 學號"],
  "電話號碼可能更改或由家人共用；學生編號短而且不變，最好；年份 + 班別 + 學號不變但較長。",
  "Which is the **least** suitable primary key for an alumni table?",
  ["Telephone number", "Student number", "Graduation year + class + class number"],
  "A phone number can change or be shared by family; the student number is short and fixed, so it is best; year + class + class number is fixed but longer.", 0)
M("x-a6-hkid-check", 'A', 2, ['數據驗證'], "對香港身份證號碼欄位，以下哪一種驗證檢查**沒有**幫助？",
  ["範圍檢查", "格式檢查", "長度檢查", "檢查數位"],
  "身份證號碼不是可比較大小的數值，範圍檢查沒有意義；格式（字母加數字）、長度和括號內的檢查數位都可以檢查。",
  "For a Hong Kong ID number field, which validation check would **not** help?",
  ["Range check", "Format check", "Length check", "Check digit"],
  "An HKID number is not a quantity to compare, so a range check is meaningless; its format (letters then digits), its length and the check digit in brackets can all be checked.", 0)
M("x-a6-name-check", 'A', 1, ['數據驗證'], "以下哪一種驗證檢查最適合 NAME（姓名）欄位？",
  ["存在檢查", "範圍檢查", "檢查數位", "同位檢查"],
  "每個記錄都必須有姓名，所以用存在檢查（不可留空）；姓名沒有數值範圍，檢查數位和同位檢查則用於編號和傳送數據。",
  "Which validation check suits a NAME field best?",
  ["Presence check", "Range check", "Check digit", "Parity check"],
  "Every record must have a name, so use a presence check (cannot be empty); names have no numeric range, and check digits and parity checks are for codes and transmitted data.", 0)
M("x-a6-year-range", 'A', 2, ['數據驗證'], "JOIN_YEAR 記錄會員加入的年份，而會所於 1998 年成立。最合適的驗證是：",
  ["範圍檢查：1998 ≤ JOIN_YEAR ≤ 今年", "範圍檢查：JOIN_YEAR ≥ 今年", "長度檢查：剛好 4 位數字", "範圍檢查：1998 ≤ JOIN_YEAR ≤ 2098"],
  "會員不可能在會所成立前或在將來加入，所以下限是 1998、上限是今年；只查 4 位數字仍會接受 0000，上限 2098 則接受未來的年份。",
  "JOIN_YEAR stores the year a member joined, and the club was founded in 1998. The most suitable validation is:",
  ["Range check: 1998 ≤ JOIN_YEAR ≤ this year", "Range check: JOIN_YEAR ≥ this year", "Length check: exactly 4 digits", "Range check: 1998 ≤ JOIN_YEAR ≤ 2098"],
  "Nobody can join before the club existed or in the future, so the limits are 1998 and this year; checking for 4 digits still accepts 0000, and an upper limit of 2098 accepts future years.", 0)
M("x-a6-where-order", 'A', 2, ['SQL', '排序'], "數據表 HIKER 如下。`SELECT HID FROM HIKER WHERE JOIN_YEAR < 2024 ORDER BY JOIN_YEAR` 的輸出依次是：",
  ["H21、H26、H12", "H12、H26、H21", "H21、H26、H12、H07", "H12、H21、H26"],
  "2024 年之前加入的有 H21（2021）、H26（2022）、H12（2023），按年份遞增排列；< 2024 不包括 2024 年的 H07。",
  "The table HIKER is shown below. What does `SELECT HID FROM HIKER WHERE JOIN_YEAR < 2024 ORDER BY JOIN_YEAR` output, in order?",
  ["H21, H26, H12", "H12, H26, H21", "H21, H26, H12, H07", "H12, H21, H26"],
  "Those who joined before 2024 are H21 (2021), H26 (2022) and H12 (2023), sorted by year ascending; < 2024 leaves out H07, who joined in 2024.", 0, fig=HIKER)
M("x-a6-group-class", 'A', 2, ['SQL', 'GROUP BY'], "數據表 HIKER 如下。`SELECT CLASS, COUNT(*) FROM HIKER GROUP BY CLASS` 的輸出中包括以下哪一列？",
  ["5A | 2", "5A | 1", "4C | 1", "6B | 2"],
  "分組結果：4C 2、5A 2、4A 1、6B 1。",
  "The table HIKER is shown below. Which row appears in the output of `SELECT CLASS, COUNT(*) FROM HIKER GROUP BY CLASS`?",
  ["5A | 2", "5A | 1", "4C | 1", "6B | 2"],
  "The groups are 4C 2, 5A 2, 4A 1 and 6B 1.", 0, fig=HIKER)
M("x-a6-like-surname", 'A', 3, ['SQL', 'LIKE'], "數據表 HIKER 如下，姓名以姓氏先寫。哪一個條件可列出所有**姓 Ng** 的會員？",
  ["NAME LIKE 'Ng %'", "NAME LIKE 'Ng%'", "NAME = 'Ng'", "NAME LIKE '%Ng'"],
  "'Ng %' 要求 Ng 後面是空格，才是姓 Ng；'Ng%' 也會選中 Ngai Tsz；= 'Ng' 要求整個姓名就是 Ng。",
  "The table HIKER is shown below; names are written surname first. Which condition lists every hiker whose **surname** is Ng?",
  ["NAME LIKE 'Ng %'", "NAME LIKE 'Ng%'", "NAME = 'Ng'", "NAME LIKE '%Ng'"],
  "'Ng %' needs a space after Ng, so it matches the surname Ng; 'Ng%' would also pick Ngai Tsz; = 'Ng' needs the whole name to be just Ng.", 0, fig=HIKER)

# ---------------------------------------------------------------- Part A integrated exercise (chapters 1-6 mixed)
STALL = (sheet([100, 80, 80, 75, 75, 85], [['食物', '製作數量', '售出數量', '成本 ($)', '售價 ($)', '利潤 ($)'], ['曲奇', '200', '180', '3', '8', '840'],
                                          ['檸檬水', '150', '90', '4', '10', '300'], ['爆谷', '120', '40', '6', '12', '-240'], ['麻糬', '80', '75', '5', '9', '275'],
                                          ['熱狗', '100', '30', '9', '15', '-450'], ['水果杯', '60', '58', '7', '14', '392']]),
         sheet([100, 80, 80, 75, 75, 85], [['Item', 'Made', 'Sold', 'Cost ($)', 'Price ($)', 'Profit ($)'], ['Cookies', '200', '180', '3', '8', '840'],
                                          ['Lemonade', '150', '90', '4', '10', '300'], ['Popcorn', '120', '40', '6', '12', '-240'], ['Mochi', '80', '75', '5', '9', '275'],
                                          ['Hot dogs', '100', '30', '9', '15', '-450'], ['Fruit cups', '60', '58', '7', '14', '392']]))
EQUIP = table([80, 140, 90, 80, 70], [['EID', 'ITEM', 'BRAND', 'ROOM', 'YEAR'], ['C0417', 'Laptop', 'Pomelo', 'R201', '2023'], ['D1150', 'Projector', 'Vista', 'R105', '2019'],
                                     ['C0533', 'Laptop', 'Pomelo', 'R201', '2025'], ['E2001', 'Microscope', 'Optix', 'LAB2', '2008'],
                                     ['B0090', 'Badminton set', 'Swift', 'GYM', '2016'], ['D1302', 'Visualiser', 'Vista', 'R105', '2024']], align='lllll')

M("x-ai-dba-role", 'A', 1, ['資訊科技專業人員'], "以下哪一項主要是**數據庫管理員**的工作？",
  ["設定數據庫的用戶存取權限和備份", "編寫和測試系統的程式碼", "訪問用戶以訂出系統需求", "安裝和設定學校的網絡交換器"],
  "數據庫管理員負責數據庫的保安、存取權限、備份和效能；寫程式是程序編寫員，訂需求是系統分析員，網絡設備由網絡管理員負責。",
  "Which job is mainly done by a **database administrator**?",
  ["Setting user access rights and backups for the database", "Writing and testing the program code of the system", "Interviewing users to work out the requirements", "Installing and configuring the network switches"],
  "A database administrator looks after database security, access rights, backups and performance; coding is the programmer's job, requirements are the systems analyst's, and network devices belong to the network administrator.", 0)
M("x-ai-life-cycle", 'A', 2, ['資訊處理'], "班會調查同學最喜歡的小食，步驟包括：(P) 繪畫棒形圖貼在壁報板；(Q) 派發問卷；(R) 把答案輸入試算表並整理；(S) 找出最受歡迎的小食。正確次序是：",
  ["Q → R → S → P", "Q → S → R → P", "R → Q → S → P", "Q → R → P → S"],
  "先收集（Q），再處理數據（R），然後分析（S），最後呈現結果（P）。",
  "A class surveys favourite snacks. The steps are: (P) draw a bar chart for the notice board; (Q) hand out questionnaires; (R) type the answers into a spreadsheet and tidy them; (S) work out which snack is most popular. The correct order is:",
  ["Q → R → S → P", "Q → S → R → P", "R → Q → S → P", "Q → R → P → S"],
  "First collect (Q), then process the data (R), then analyse it (S), and finally present the result (P).", 0)
M("x-ai-is-components", 'A', 1, ['資訊系統'], "收銀員按商店的結帳步驟，用條碼閱讀器掃描顧客的貨品。「條碼閱讀器／收銀員／結帳步驟」分別屬於資訊系統的哪個組成部分？",
  ["資訊科技／人員／程序", "程序／人員／資訊科技", "資訊科技／程序／人員", "人員／資訊科技／程序"],
  "條碼閱讀器是硬件（資訊科技），收銀員是使用系統的人員，結帳步驟是程序。",
  "A cashier follows the shop's checkout steps and scans the goods with a barcode scanner. Which information system components are 'barcode scanner / cashier / checkout steps'?",
  ["Technology / People / Procedure", "Procedure / People / Technology", "Technology / Procedure / People", "People / Technology / Procedure"],
  "The scanner is hardware (technology), the cashier is a person using the system, and the checkout steps are the procedure.", 0)
M("x-ai-info-literacy", 'A', 2, ['資訊素養'], "以下哪一項行為最能顯示**資訊素養**？",
  ["分享帖文前查看作者，並核對可靠來源是否一致", "盡快把有用的新聞轉發到所有群組", "因為內容正確，便把網上一段文字抄進功課", "相信排在第一位的搜尋結果最可靠"],
  "具資訊素養的人會評估資訊的來源和可靠性，並合乎道德地使用資訊；轉發得快、照抄或盲目相信排名都不是。",
  "Which behaviour best shows **information literacy**?",
  ["Checking the author and other reliable sources before sharing", "Forwarding useful news to every group as quickly as possible", "Copying an accurate paragraph from a website into homework", "Trusting the top search result because it is ranked first"],
  "An information-literate person judges the source and reliability of information and uses it ethically; fast forwarding, copying or trusting the ranking are not signs of it.", 0)
M("x-ai-odd-parity", 'A', 2, ['同位檢查'], "以下每個字節都使用**奇**同位（已包括同位位元）。哪一個字節必定有錯？",
  ["10110100", "11100000", "00000001", "01111111"],
  "數一數 1 的數目：10110100 有 4 個（偶數），不符合奇同位；其餘分別有 3、1、7 個，都是奇數。",
  "Each byte below uses **odd** parity (parity bit included). Which byte must contain an error?",
  ["10110100", "11100000", "00000001", "01111111"],
  "Count the 1s: 10110100 has 4 (even), which breaks odd parity; the others have 3, 1 and 7, all odd.", 0)
M("x-ai-sequential-media", 'A', 1, ['檔案存取'], "以下哪一種儲存媒體只支援**順序存取**？",
  ["磁帶", "固態硬碟", "USB 快閃記憶體", "硬磁碟"],
  "磁帶要由頭捲到所需位置才能讀取，只能順序存取；固態硬碟、快閃記憶體和硬磁碟都可直接存取。",
  "Which storage medium allows only **sequential** access?",
  ["Magnetic tape", "Solid-state drive", "USB flash drive", "Hard disk"],
  "A tape must wind through from the start to reach the data, so it is sequential only; SSDs, flash drives and hard disks all allow direct access.", 0)
YN("x-ai-range-swap", 'A', 2, ['數據驗證', '檢查數位'], "會員編號介乎 1000 至 9999。職員把 4719 誤打成 4791。**範圍檢查**能發現這個錯誤嗎？",
   "不能。4791 仍在範圍之內；要發現兩個數字對調，需要用檢查數位。",
   "Member numbers range from 1000 to 9999. A clerk types 4791 instead of 4719. Can a **range check** detect this mistake?",
   "No. 4791 is still within the range; catching two swapped digits needs a check digit.", False)
M("x-ai-twos-order", 'A', 2, ['二補碼'], "以下是 8 位二補碼數值：(P) `11111110`、(Q) `01000000`、(R) `10000001`。由小至大的次序是：",
  ["R < P < Q", "P < R < Q", "Q < R < P", "R < Q < P"],
  "P = −2，Q = 64，R = −127，所以 R < P < Q。若當作無號數（254、64、129）便會誤選 Q < R < P。",
  "These are 8-bit two's complement values: (P) `11111110`, (Q) `01000000`, (R) `10000001`. In ascending order they are:",
  ["R < P < Q", "P < R < Q", "Q < R < P", "R < Q < P"],
  "P = −2, Q = 64 and R = −127, so R < P < Q. Reading them as unsigned (254, 64, 129) would wrongly give Q < R < P.", 0)
F("x-ai-bin-add", 'A', 2, ['二進制'], "計算無號二進制加法 `01101001` + `00110111`，以 8 位二進制表示答案。",
  "105 + 55 = 160 = 128 + 32，即 `10100000`。",
  "Work out the unsigned binary sum `01101001` + `00110111`. Give the answer as 8 bits.",
  "105 + 55 = 160 = 128 + 32, which is `10100000`.", ['10100000'])
F("x-ai-big5-utf8", 'A', 2, ['字符編碼'], "一篇文章只有 500 個中文字。以 Big5（每個中文字 2 字節）儲存後，再改以 UTF-8（每個常用中文字 3 字節）儲存。檔案會增加多少字節？",
  "Big5：500 × 2 = 1000 字節；UTF-8：500 × 3 = 1500 字節；增加 500 字節。",
  "An article has 500 Chinese characters and nothing else. It is saved in Big5 (2 bytes per Chinese character), then re-saved in UTF-8 (3 bytes per common Chinese character). By how many bytes does the file grow?",
  "Big5: 500 × 2 = 1000 bytes; UTF-8: 500 × 3 = 1500 bytes; the file grows by 500 bytes.", ['500'])
M("x-ai-gif-256", 'A', 1, ['圖像格式'], "以下哪一種圖像格式支援透明背景，但**最多只能顯示 256 種顏色**？",
  ["GIF", "PNG", "JPG", "WebP"],
  "GIF 使用最多 256 色的調色板，並支援透明；PNG 和 WebP 支援全彩及透明，JPG 支援全彩但不支援透明。",
  "Which image format supports a transparent background but can show **at most 256 colours**?",
  ["GIF", "PNG", "JPG", "WebP"],
  "GIF uses a palette of up to 256 colours and supports transparency; PNG and WebP support true colour and transparency, and JPG supports true colour but not transparency.", 0)
M("x-ai-shrink-most", 'A', 2, ['視訊', '檔案大小'], "一段 10 分鐘的影片以 6 Mbps（已包括 128 kbps 的聲軌）編碼。以下哪一項改動令檔案**最小**？",
  ["把位元率降至 3 Mbps", "把片長剪短至 7 分鐘", "由 1080p 改為 720p，但位元率保持 6 Mbps", "刪去聲軌"],
  "檔案大小 ≈ 位元率 × 時間：位元率減半 → 50%；7 分鐘 → 70%；位元率不變時改畫面大小，檔案大小不變；刪去聲軌只省約 2%。",
  "A 10-minute video is encoded at 6 Mbps (including a 128 kbps soundtrack). Which change gives the **smallest** file?",
  ["Lower the bitrate to 3 Mbps", "Cut the length to 7 minutes", "Change 1080p to 720p, keeping 6 Mbps", "Remove the soundtrack"],
  "File size ≈ bitrate × time: halving the bitrate gives 50%; 7 minutes gives 70%; changing the frame size at the same bitrate leaves the size unchanged; dropping the soundtrack saves only about 2%.", 0)
F("x-ai-files-fit", 'A', 2, ['儲存單位'], "50 MB 的空間最多可以儲存多少個 250 KB 的圖像檔案？（1 MB = 1024 KB）",
  "50 × 1024 = 51 200 KB；51 200 ÷ 250 = 204.8，只能存放完整的檔案，所以是 204 個。",
  "At most how many 250 KB image files fit in 50 MB of space? (1 MB = 1024 KB)",
  "50 × 1024 = 51 200 KB; 51 200 ÷ 250 = 204.8, and only whole files fit, so 204.", ['204'])
M("x-ai-better-quality", 'A', 2, ['音訊'], "以下哪一項改動可以**提高**演講錄音的音質？",
  ["把樣本大小由 8 位元提高至 16 位元", "由立體聲錄音改為單聲道錄音", "把 MP3 的壓縮比率再提高一倍", "把取樣頻率由 44.1 kHz 減至 22.05 kHz"],
  "樣本大小越大，每個樣本可表示的級別越多，聲音越準確；改為單聲道、加大壓縮或減低取樣頻率只會令音質相同或變差。",
  "Which change **improves** the sound quality of a speech recording?",
  ["Raise the sample size from 8 to 16 bits", "Record in mono instead of stereo", "Double the MP3 compression ratio", "Cut the sampling rate from 44.1 to 22.05 kHz"],
  "A larger sample size gives each sample more levels, so the sound is more accurate; going mono, compressing harder or halving the sampling rate keep quality the same or make it worse.", 0)
M("x-ai-html5-video", 'A', 2, ['視訊格式', '網頁'], "網頁用 HTML5 的 `<video>` 標籤播放影片。以下哪一種視訊格式**不適合**，因為一般瀏覽器不能直接播放？",
  ["AVI", "MP4", "WebM"],
  "瀏覽器普遍支援 MP4（H.264）和 WebM；AVI 是舊式的容器格式，瀏覽器通常不能直接播放，而且檔案較大。",
  "A web page plays a video with the HTML5 `<video>` tag. Which video format is **not** suitable, because browsers generally cannot play it directly?",
  ["AVI", "MP4", "WebM"],
  "Browsers widely support MP4 (H.264) and WebM; AVI is an old container format that browsers usually cannot play directly, and its files are larger.", 0)
F("x-ai-mixed-copy", 'A', 3, ['試算表', '混合參照'], "儲存格 F5 的公式是 `=D$2-$C5`。把它複製到 E3 後，E3 的公式是甚麼？",
  "由 F5 到 E3 是向左 1 欄、向上 2 列。D$2：欄 D → C，列 2 固定，得 C$2；$C5：欄 C 固定，列 5 → 3，得 $C3。",
  "Cell F5 holds `=D$2-$C5`. It is copied to E3. What is the formula in E3?",
  "From F5 to E3 is 1 column left and 2 rows up. D$2: column D → C with row 2 fixed, giving C$2; $C5: column C fixed, row 5 → 3, giving $C3.", ['=C$2-$C3', 'C$2-$C3'])
M("x-ai-counta-count", 'A', 2, ['試算表', 'COUNT'], "`=COUNTA(B1:B20)-COUNT(B1:B20)` 的結果代表：",
  ["有多少格存有文字或其他非數值", "B1:B20 中有多少格是空白的", "有多少格存有小於零的數值", "有多少格存有數值而不是文字"],
  "COUNTA 數所有非空白儲存格，COUNT 只數數值；兩者相減，剩下非空白但不是數值的儲存格（例如文字）。",
  "What does `=COUNTA(B1:B20)-COUNT(B1:B20)` give?",
  ["How many cells hold non-numeric data", "How many cells in B1:B20 are empty", "How many cells hold numbers below zero", "How many cells hold numbers, not text"],
  "COUNTA counts every non-empty cell and COUNT counts only numbers; the difference is the non-empty cells that are not numbers (such as text).", 0)
M("x-ai-if-equiv", 'A', 3, ['試算表', 'IF', '邏輯'], '哪一條公式的結果**永遠**與 `=IF(C1<5,"N",IF(C2<5,"N","Y"))` 相同？',
  ['=IF(AND(C1>=5,C2>=5),"Y","N")', '=IF(OR(C1>=5,C2>=5),"Y","N")', '=IF(AND(C1<5,C2<5),"N","Y")', '=IF(C1>=5,"Y",IF(C2>=5,"Y","N"))'],
  "原公式只在 C1 和 C2 都不小於 5 時才顯示 Y，即 AND(C1>=5,C2>=5)。其餘三條在 C1 < 5 而 C2 >= 5 時都會顯示 Y。",
  'Which formula **always** gives the same result as `=IF(C1<5,"N",IF(C2<5,"N","Y"))`?',
  ['=IF(AND(C1>=5,C2>=5),"Y","N")', '=IF(OR(C1>=5,C2>=5),"Y","N")', '=IF(AND(C1<5,C2<5),"N","Y")', '=IF(C1>=5,"Y",IF(C2>=5,"Y","N"))'],
  "The original shows Y only when neither C1 nor C2 is below 5, i.e. AND(C1>=5,C2>=5). The other three all show Y when C1 < 5 but C2 >= 5.", 0)
M("x-ai-group-single", 'A', 3, ['SQL', 'GROUP BY'], "`SELECT COUNT(*) FROM MEMBER WHERE AGE > 15 GROUP BY HOUSE` 只輸出一列，顯示 3。以下哪一項**必定**正確？",
  ["剛好有 3 名會員大於 15 歲，而且同屬一社", "MEMBER 剛好有 3 個記錄", "大於 15 歲的會員來自 3 個不同的社", "MEMBER 中所有會員都屬於同一社"],
  "只有一組，表示符合條件的會員都在同一社，該組有 3 人；15 歲或以下的會員可以屬於其他社，記錄總數也可能多於 3。",
  "`SELECT COUNT(*) FROM MEMBER WHERE AGE > 15 GROUP BY HOUSE` outputs a single row showing 3. Which **must** be true?",
  ["Exactly 3 members are over 15, all in the same house", "MEMBER contains exactly 3 records", "The members over 15 come from 3 different houses", "Every member in MEMBER belongs to one house"],
  "One group means all matching members share a house, and that group has 3 people; members aged 15 or under may be in other houses, so the table can hold more than 3 records.", 0)
M("x-ai-key-length", 'A', 2, ['主鍵', '欄位長度'], "某數據表的主鍵 CODE 是長度 3 的文字欄位，只存放數字（'000' 至 '999'）。以下哪一項正確？",
  ["數據表最多只能有 1000 個記錄", "部分記錄的 CODE 可以留空", "只要姓名不同，兩個記錄可共用同一個 CODE", "每個 CODE 只佔 3 個位元"],
  "主鍵必須唯一且不可留空，3 位數字只有 1000 個組合，所以最多 1000 個記錄；長度 3 的文字欄位每個字元佔 1 字節，即 3 字節而不是 3 位元。",
  "A table's primary key CODE is a text field of length 3 holding digits only ('000' to '999'). Which statement is correct?",
  ["The table can hold at most 1000 records", "CODE can be left empty in some records", "Two records may share a CODE if their names differ", "Each CODE value takes only 3 bits"],
  "A primary key must be unique and never empty, and 3 digits give only 1000 combinations, so at most 1000 records. A 3-character text field takes 1 byte per character, i.e. 3 bytes, not 3 bits.", 0)
M("x-ai-processing-task", 'A', 1, ['資訊處理'], "小食部使用電腦系統。以下哪一項是資訊處理中的「**處理**」？",
  ["計算每款食品一星期的總銷量", "把銷售紀錄儲存在伺服器上", "把每週報告電郵給校長", "在收銀處掃描貨品條碼"],
  "計算總銷量是處理；儲存紀錄是儲存，電郵報告是傳送，掃描條碼是收集。",
  "A tuck shop uses a computer system. Which task is an example of **processing**?",
  ["Working out each item's total sales for the week", "Saving the sales records on the server", "Emailing the weekly report to the principal", "Scanning barcodes at the till"],
  "Working out total sales is processing; saving the records is storage, emailing the report is transmission, and scanning barcodes is collection.", 0)
M("x-ai-transmission-task", 'A', 1, ['資訊處理'], "在圖書館系統中，以下哪一項是資訊處理中的「**傳送**」？",
  ["以電郵向學生發出逾期還書通知", "把借書紀錄保存在圖書館伺服器", "統計每位學生借了多少本書", "在借書處掃描圖書的條碼"],
  "把資訊由一處送到另一處是傳送；保存是儲存，統計是處理，掃描是收集。",
  "In a library system, which task is an example of **transmission**?",
  ["Emailing overdue reminders to students", "Keeping loan records on the library server", "Counting how many books each student borrowed", "Scanning a book's barcode at the counter"],
  "Sending information from one place to another is transmission; keeping records is storage, counting is processing, and scanning is collection.", 0)
M("x-ai-verify-entry", 'A', 2, ['數據核實'], "義工以鍵盤把 300 份紙本問卷輸入試算表。哪一個方法最能確保輸入的數據與問卷**相符**？",
  ["輸入兩次，讓電腦比較是否相同", "為每個數字欄位加上範圍檢查", "只在班別欄使用下拉式選單", "把試算表分別儲存在兩個地方"],
  "雙重輸入是核實（verification），能發現與原始文件不符的抄寫錯誤；範圍檢查屬驗證，只能拒絕不合理的值，抄錯但合理的值仍會通過。",
  "A volunteer types 300 paper questionnaires into a spreadsheet. Which method best makes sure the typed data **matches** the forms?",
  ["Type each form twice and let the computer compare", "Add a range check to every number field", "Use a drop-down list for the class field only", "Save the spreadsheet in two different places"],
  "Double entry is verification and finds typing that differs from the source; a range check is validation and only rejects unreasonable values — a wrong but reasonable value still passes.", 0)
YN("x-ai-form-hide", 'A', 2, ['表單'], "數據輸入表單可以設計成不顯示數據表的部分欄位（例如只供主管查看的備註欄）嗎？",
   "可以。表單可以只放入需要的欄位，隱藏敏感或無關的資料，這也是使用表單的好處之一。",
   "Can a data-entry form be designed to leave out some fields of a table (for example a manager-only remarks field)?",
   "Yes. A form can include only the fields needed and hide sensitive or irrelevant data — one of the benefits of using forms.", True)
M("x-ai-fixed-value", 'A', 1, ['數據驗證'], "T 恤尺碼欄只接受 S、M、L 或 XL。這是哪一種驗證檢查？",
  ["固定值檢查", "範圍檢查", "長度檢查", "格式檢查"],
  "輸入必須是一組指定值的其中一個，屬固定值（查表）檢查；尺碼不是數值範圍。",
  "A T-shirt size field accepts only S, M, L or XL. Which validation check is this?",
  ["Fixed-value check", "Range check", "Length check", "Format check"],
  "The input must be one of a set list of values, which is a fixed value (lookup) check; sizes are not a numeric range.", 0)
M("x-ai-format-password", 'A', 2, ['數據驗證'], "密碼必須包含最少一個字母、一個數字和一個符號。這是哪一種驗證檢查？",
  ["格式檢查", "長度檢查", "存在檢查", "範圍檢查"],
  "檢查輸入由哪些類型的字元組成，屬格式檢查；長度檢查只數字元的數目。",
  "A password must contain at least one letter, one digit and one symbol. Which validation check is this?",
  ["Format check", "Length check", "Presence check", "Range check"],
  "Checking which kinds of characters the input contains is a format check; a length check only counts the characters.", 0)
YN("x-ai-length-not-format", 'A', 1, ['數據驗證'], "用戶名稱必須有**最少 6 個字元**。檢查這一點屬於**格式檢查**嗎？",
   "不是，這是長度檢查：只檢查字元的數目，不理會是哪些字元。",
   "A user name must have **at least 6 characters**. Is checking this a **format check**?",
   "No, it is a length check: it counts the characters without caring which characters they are.", False)
F("x-ai-den2hex", 'A', 1, ['數制', '十六進制'], "把十進制數 222 轉換為十六進制數。",
  "222 ÷ 16 = 13 餘 14，13 = D，14 = E，所以是 DE。",
  "Convert the denary number 222 to hexadecimal.",
  "222 ÷ 16 = 13 remainder 14; 13 = D and 14 = E, giving DE.", ['DE'])
F("x-ai-hex2bin16", 'A', 1, ['數制', '十六進制'], "把十六進制數 `7C2E` 轉換為 16 位二進制數。",
  "每個十六進制數位換成 4 位：7 = 0111，C = 1100，2 = 0010，E = 1110。",
  "Convert the hexadecimal number `7C2E` to a 16-bit binary number.",
  "Replace each hex digit with 4 bits: 7 = 0111, C = 1100, 2 = 0010, E = 1110.", ['0111110000101110'])
YN("x-ai-ppi-sharper", 'A', 2, ['解像度'], "一張以 72 ppi 圖像印出的海報看起來模糊。以 300 ppi 重新匯出圖像（列印尺寸不變），印出來會更清晰嗎？",
   "會。解像度越高，同一尺寸內的像素越多，可表現更細緻的細節。",
   "A poster printed from a 72 ppi image looks blurry. If the image is exported again at 300 ppi (same print size), will the print be sharper?",
   "Yes. A higher resolution puts more pixels into the same size, so finer detail can be shown.", True)
YN("x-ai-depth-sharper", 'A', 2, ['色彩深度'], "把海報圖像的色彩深度由 16 位元提高至 24 位元，印出來會更**清晰**嗎？",
   "不會。色彩深度影響可表示的顏色數目和準確度，與清晰度（像素多少）無關。",
   "If the poster image's colour depth is raised from 16-bit to 24-bit, will the print be **sharper**?",
   "No. Colour depth affects how many colours can be shown and how accurately, not sharpness (the number of pixels).", False)
M("x-ai-vector-poster", 'A', 2, ['向量圖形'], "一張海報只有文字、標誌和簡單圖形。要在任何尺寸列印都保持清晰，最好的做法是：",
  ["以 SVG 等向量格式儲存", "以最高質素的 JPG 儲存", "以 150 ppi 的 24 位元 BMP 儲存", "以 256 色的 GIF 儲存"],
  "向量圖形以數學描述形狀和文字，放大到任何尺寸都清晰；JPG、BMP 和 GIF 都是點陣圖，放大後會模糊或出現鋸齒。",
  "A poster contains only text, logos and simple shapes. The best way to keep it sharp at any print size is to:",
  ["save it in a vector format such as SVG", "save it as a JPG at the highest quality", "save it as a 24-bit BMP at 150 ppi", "save it as a GIF with 256 colours"],
  "Vector graphics describe shapes and text mathematically, so they stay sharp at any size; JPG, BMP and GIF are bitmaps that blur or turn blocky when enlarged.", 0)
F("x-ai-stereo-wav", 'A', 2, ['音訊', '檔案大小'], "一段 2 分鐘的立體聲錄音，取樣頻率 32 000 Hz，樣本大小 16 位元，以 WAV（未經壓縮）儲存。檔案大小是多少 MB？（1 MB = 1024 × 1024 字節，答案取一位小數）",
  "120 × 32 000 × 2 字節 × 2 聲道 = 15 360 000 字節；÷ 1 048 576 ≈ 14.6 MB。",
  "A 2-minute stereo recording uses a sampling rate of 32 000 Hz and 16-bit samples and is saved as WAV (uncompressed). How many MB is it? (1 MB = 1024 × 1024 bytes; give 1 decimal place)",
  "120 × 32 000 × 2 bytes × 2 channels = 15 360 000 bytes; ÷ 1 048 576 ≈ 14.6 MB.", ['14.6'])
M("x-ai-stream-pair", 'A', 1, ['音訊格式', '串流'], "以下哪一對**都**是適合在網上串流音樂的壓縮格式？",
  ["MP3 和 AAC", "WAV 和 AIFF", "FLAC 和 WAV", "MIDI 和 WAV"],
  "MP3 和 AAC 以有損壓縮大幅縮小檔案，適合串流；WAV 和 AIFF 不壓縮，MIDI 只記錄音符指令而不是錄音。",
  "Which pair are **both** compressed formats suitable for streaming music online?",
  ["MP3 and AAC", "WAV and AIFF", "FLAC and WAV", "MIDI and WAV"],
  "MP3 and AAC use lossy compression to shrink files a lot, which suits streaming; WAV and AIFF are uncompressed, and MIDI stores note instructions, not a recording.", 0)
M("x-ai-profit-formula", 'A', 2, ['試算表', '公式'], "參看下面學校攤位的工作表。利潤 = 售出所得 − 所有製作數量的成本。F2 的公式是甚麼（會複製至 F7）？",
  ["=C2*E2-B2*D2", "=B2*E2-C2*D2", "=(C2-B2)*(E2-D2)", "=C2*(E2-D2)"],
  "售出所得 = 售出數量 × 售價 = C2*E2；成本按製作數量計 = B2*D2。曲奇：180 × 8 − 200 × 3 = 840。最後一項漏計了賣不出的成本。",
  "Look at the school stall's worksheet below. Profit = money from items sold − cost of all items made. What is the formula in F2 (copied down to F7)?",
  ["=C2*E2-B2*D2", "=B2*E2-C2*D2", "=(C2-B2)*(E2-D2)", "=C2*(E2-D2)"],
  "Money from sales = sold × price = C2*E2; cost is for every item made = B2*D2. Cookies: 180 × 8 − 200 × 3 = 840. The last option forgets the cost of unsold items.", 0, fig=STALL)
F("x-ai-countif-loss", 'A', 1, ['試算表', 'COUNTIF'], "參看下面學校攤位的工作表。完成公式，計算有多少款食品**蝕本**：`=COUNTIF(F2:F7,\"____\")`",
  "蝕本即利潤小於 0，條件寫成 \"<0\"；這裏有爆谷和熱狗兩款。",
  "Look at the school stall's worksheet below. Complete the formula to count how many items **lost money**: `=COUNTIF(F2:F7,\"____\")`",
  "Losing money means a profit below 0, so the criteria is \"<0\"; here that is Popcorn and Hot dogs.", ['<0'], fig=STALL)
F("x-ai-sumif-loss", 'A', 2, ['試算表', 'SUMIF'], "參看下面學校攤位的工作表。`=SUMIF(F2:F7,\"<0\")` 的結果是多少？",
  "只加總小於 0 的利潤：−240 + (−450) = −690。",
  "Look at the school stall's worksheet below. What is the result of `=SUMIF(F2:F7,\"<0\")`?",
  "Only the profits below 0 are added: −240 + (−450) = −690.", ['-690', '−690'], fig=STALL)
F("x-ai-xlookup-min", 'A', 2, ['試算表', 'XLOOKUP'], "參看下面學校攤位的工作表。完成公式，顯示**利潤最低**的食品名稱：`=XLOOKUP(____(F2:F7),F2:F7,A2:A7)`",
  "MIN(F2:F7) 得 −450，XLOOKUP 在 F 欄找到它，再傳回 A 欄同一列的名稱（熱狗）。",
  "Look at the school stall's worksheet below. Complete the formula to show the name of the item with the **lowest** profit: `=XLOOKUP(____(F2:F7),F2:F7,A2:A7)`",
  "MIN(F2:F7) gives −450; XLOOKUP finds it in column F and returns the name in the same row of column A (Hot dogs).", ['MIN'], fig=STALL)
M("x-ai-column-chart", 'A', 1, ['試算表', '圖表'], "要比較攤位六款食品各自的售出數量，最合適的圖表是：",
  ["直條圖", "折線圖", "散佈圖"],
  "比較不同類別的數量用直條圖（或棒形圖）；折線圖顯示隨時間的趨勢，散佈圖顯示兩個變量的關係。",
  "To compare the number sold of each of the stall's six items, the most suitable chart is a:",
  ["column chart", "line chart", "scatter chart"],
  "Compare amounts across categories with a column (or bar) chart; a line chart shows a trend over time, and a scatter chart shows the relation of two variables.", 0)
M("x-ai-chart-ranges", 'A', 2, ['試算表', '圖表'], "參看下面學校攤位的工作表。要繪畫各款食品售出數量的圖表，應選取哪些範圍？",
  ["數值 C2:C7；座標軸標籤 A2:A7", "數值 A2:A7；座標軸標籤 C2:C7", "數值 B2:B7；座標軸標籤 A2:A7", "數值 C2:C7；座標軸標籤 B2:B7"],
  "售出數量在 C 欄，是圖表的數值；食品名稱在 A 欄，作為橫軸標籤。B 欄是製作數量。",
  "Look at the school stall's worksheet below. To chart the number sold of each item, which ranges should be used?",
  ["Values C2:C7; axis labels A2:A7", "Values A2:A7; axis labels C2:C7", "Values B2:B7; axis labels A2:A7", "Values C2:C7; axis labels B2:B7"],
  "The numbers sold are in column C, so they are the chart values; the item names in column A are the axis labels. Column B is the number made.", 0, fig=STALL)
YN("x-ai-chart-update", 'A', 1, ['試算表', '圖表'], "下個月工作表中的數字更新了。需要重新製作一個新圖表才能顯示新數據嗎？",
   "不需要。圖表與儲存格的數據連結，數值改變時圖表會自動更新。",
   "Next month the numbers in the worksheet are updated. Must a new chart be made to show the new data?",
   "No. The chart is linked to the cells, so it updates automatically when the values change.", False)
M("x-ai-insert-rows", 'A', 2, ['試算表'], "攤位要多加兩款食品。工作表下方的摘要公式（例如 `=SUM(C2:C7)`）須在不修改的情況下繼續計算所有食品。最好的做法是：",
  ["在第 7 列之上插入兩列，再輸入新食品", "把新食品輸入第 7 列下面的空白列", "把新食品放在另一張新工作表"],
  "在範圍之內插入列，試算表會自動把公式範圍擴大為 C2:C9；在範圍外的空白列輸入，公式不會包括新數據。",
  "The stall adds two more items. Summary formulas further down the sheet (such as `=SUM(C2:C7)`) must keep covering every item without being edited. The best way is to:",
  ["insert two rows above row 7 and enter the new items", "type the new items into the empty rows below row 7", "put the new items on a new worksheet"],
  "Inserting rows inside the range makes the spreadsheet stretch the formula range to C2:C9 automatically; typing into empty rows outside the range leaves the new data out.", 0)
YN("x-ai-raw-bits", 'A', 2, ['圖像格式', 'RAW'], "RAW 相片的每個顏色通道通常儲存比 JPG（8 位元）更多的位元（例如 12 或 14 位元）嗎？",
   "是。RAW 保留感應器較高的色彩深度，而 JPG 每個通道只有 8 位元，所以 RAW 可記錄更細緻的明暗層次。",
   "Does a RAW photo usually store more bits per colour channel (for example 12 or 14 bits) than a JPG (8 bits)?",
   "Yes. RAW keeps the sensor's higher colour depth, while JPG has only 8 bits per channel, so RAW records finer steps of light and colour.", True)
F("x-ai-photos-card", 'A', 2, ['儲存單位'], "記憶卡容量是 64 GB，每張相片約 6 MB。最多可以儲存多少張相片？（1 GB = 1024 MB）",
  "64 × 1024 = 65 536 MB；65 536 ÷ 6 ≈ 10 922.7，只能存完整的相片，所以是 10 922 張。",
  "A memory card holds 64 GB and each photo takes about 6 MB. At most how many photos fit? (1 GB = 1024 MB)",
  "64 × 1024 = 65 536 MB; 65 536 ÷ 6 ≈ 10 922.7, and only whole photos fit, so 10 922.", ['10922', '10 922', '10,922'])
F("x-ai-dashcam-min", 'A', 3, ['視訊', '儲存單位'], "行車記錄儀以 8 Mbps 錄影。32 GB 的記憶卡最多可錄多少分鐘？（1 GB = 1024 × 1024 × 1024 字節，1 Mbps = 1 000 000 位元/秒；答案取整數分鐘，捨去小數）",
  "32 × 1024³ × 8 = 274 877 906 944 位元；÷ 8 000 000 ≈ 34 359.7 秒；÷ 60 ≈ 572.7，即 572 分鐘。",
  "A dashcam records at 8 Mbps. How many whole minutes fit on a 32 GB card? (1 GB = 1024 × 1024 × 1024 bytes, 1 Mbps = 1 000 000 bits per second; round down)",
  "32 × 1024³ × 8 = 274 877 906 944 bits; ÷ 8 000 000 ≈ 34 359.7 seconds; ÷ 60 ≈ 572.7, so 572 minutes.", ['572'])
M("x-ai-heic", 'A', 2, ['圖像格式'], "以下哪一項是 HEIC 格式具備而 JPG 沒有的特點？",
  ["一個檔案可存多張圖像（如連拍）", "所有舊軟件和瀏覽器都能開啟", "完全不壓縮地儲存相片", "以向量而不是像素描述圖像"],
  "HEIC 可在一個檔案內存放多張圖像（如連拍或動態相片），壓縮效率亦較高；但不少舊軟件不支援，它仍是點陣圖並使用壓縮。",
  "Which is a feature of the HEIC format that JPG does not have?",
  ["One file can hold several images, such as a burst", "Every older program and browser can open it", "It stores photos with no compression at all", "It describes images with vectors, not pixels"],
  "HEIC can hold several images (such as a burst or live photo) in one file and compresses more efficiently; but many older programs cannot open it, and it is still a compressed bitmap.", 0)
YN("x-ai-webp-web", 'A', 1, ['圖像格式', '網頁'], "放在學校網站上的相片，在畫質相近的情況下，WebP 通常比 JPG 檔案更小嗎？",
   "是。WebP 的壓縮效率較高，畫質相近時檔案較小，網頁載入更快；它還支援透明背景。",
   "For photos on a school website, is a WebP file usually smaller than a JPG at similar visual quality?",
   "Yes. WebP compresses more efficiently, so at similar quality the file is smaller and pages load faster; it also supports transparency.", True)
M("x-ai-permission", 'A', 1, ['版權'], "學生想把同學拍攝的相片放上學校網站。她應先：",
  ["取得拍攝的同學的同意", "在相片加上自己名字的水印", "上載後才註明拍攝者", "把相片縮小，令它不算是複製品"],
  "拍攝者擁有相片的版權，公開發布前必須取得他的同意；事後註明出處或改變大小都不能代替許可。",
  "A student wants to put photos taken by a classmate on the school website. She should first:",
  ["ask the classmate for permission", "add a watermark with her own name", "credit the photographer after uploading", "shrink the photos so they are not copies"],
  "The photographer owns the copyright, so permission is needed before publishing; crediting afterwards or resizing does not replace permission.", 0)
F("x-ai-id-capacity", 'A', 2, ['欄位長度'], "器材編號由一個字母（B、C、D 或 E）加上 4 位數字組成。最多可以有多少個不同的編號？",
  "4 個字母 × 10⁴ 個數字組合 = 4 × 10 000 = 40 000。",
  "Each equipment ID is one letter (B, C, D or E) followed by 4 digits. How many different IDs are possible?",
  "4 letters × 10⁴ digit patterns = 4 × 10 000 = 40 000.", ['40000', '40 000', '40,000'])
M("x-ai-id-format", 'A', 1, ['數據驗證'], "要確保器材編號是 B、C、D 或 E 加上 4 位數字，應使用哪一種驗證檢查？",
  ["格式檢查", "範圍檢查", "檢查數位", "存在檢查"],
  "規定每個位置的字元類型（第一位是指定字母，其後是數字）屬格式檢查。",
  "To make sure an equipment ID is B, C, D or E followed by 4 digits, which validation check should be used?",
  ["Format check", "Range check", "Check digit", "Presence check"],
  "Setting what kind of character goes in each position (a set letter, then digits) is a format check.", 0)
F("x-ai-id-bytes", 'A', 2, ['字符編碼'], "以 UTF-8 儲存器材編號 `C0417`，需要多少字節？",
  "編號有 5 個英文字母或數字，在 UTF-8 中每個佔 1 字節，共 5 字節。",
  "How many bytes does the equipment ID `C0417` take when stored in UTF-8?",
  "The ID has 5 English letters or digits, and each takes 1 byte in UTF-8: 5 bytes.", ['5'])
M("x-ai-letter-confuse", 'A', 2, ['數據控制'], "學校要為新一類器材選一個開頭字母，編號格式是一個字母加 4 位數字（例如 K0365）。以下哪一個字母**最**可能引致輸入錯誤？",
  ["O", "K", "H", "W"],
  "O 與數字 0 外形幾乎一樣，輸入「O0365」時很易打成「00365」；K、H、W 不像任何數字。設計編號時應避免 O、I 這類字母。",
  "A school must choose the first letter for a new equipment category; IDs are one letter plus 4 digits (e.g. K0365). Which letter is **most** likely to cause input errors?",
  ["O", "K", "H", "W"],
  "O looks almost the same as the digit 0, so 'O0365' is easily typed as '00365'; K, H and W look like no digit. Codes should avoid letters such as O and I.", 0)
M("x-ai-isbn-key", 'A', 2, ['主鍵'], "圖書館的 COPY 數據表為每一本實體書記錄一個記錄。為甚麼 ISBN 不能作為它的主鍵？",
  ["同一本書的多個副本有相同的 ISBN", "ISBN 太短，不能作為主鍵", "ISBN 含有連字號，所以無法儲存", "每次重印時書的 ISBN 都會改變"],
  "同一書目的每個副本 ISBN 相同，所以 ISBN 不能唯一識別每一本實體書；需要另設編號。",
  "A library's COPY table has one record for each physical book. Why can't the ISBN be its primary key?",
  ["Several copies of one book share the same ISBN", "An ISBN is too short to be a primary key", "An ISBN contains hyphens, so it cannot be stored", "A book's ISBN changes every time it is reprinted"],
  "Every copy of the same title has the same ISBN, so the ISBN cannot identify each physical book uniquely; a separate ID is needed.", 0)
F("x-ai-in-rows", 'A', 1, ['SQL'], "數據表 EQUIP 如下。`SELECT EID FROM EQUIP WHERE BRAND IN ('Pomelo','Swift')` 會輸出多少列？",
  "BRAND 是 Pomelo 或 Swift 的有 C0417、C0533 和 B0090，共 3 列。",
  "The table EQUIP is shown below. How many rows does `SELECT EID FROM EQUIP WHERE BRAND IN ('Pomelo','Swift')` output?",
  "The records with BRAND Pomelo or Swift are C0417, C0533 and B0090: 3 rows.", ['3'], fig=EQUIP)
M("x-ai-group-first", 'A', 2, ['SQL', 'GROUP BY'], "數據表 EQUIP 如下。`SELECT ROOM, COUNT(*) FROM EQUIP GROUP BY ROOM ORDER BY ROOM` 輸出的**第一列**是：",
  ["GYM | 1", "R201 | 2", "LAB2 | 1", "R105 | 2"],
  "分組後是 GYM 1、LAB2 1、R105 2、R201 2；ORDER BY ROOM 按字母遞增，G 排在 L 和 R 之前。",
  "The table EQUIP is shown below. What is the **first** row output by `SELECT ROOM, COUNT(*) FROM EQUIP GROUP BY ROOM ORDER BY ROOM`?",
  ["GYM | 1", "R201 | 2", "LAB2 | 1", "R105 | 2"],
  "The groups are GYM 1, LAB2 1, R105 2 and R201 2; ORDER BY ROOM sorts alphabetically ascending, and G comes before L and R.", 0, fig=EQUIP)
M("x-ai-between-years", 'A', 2, ['SQL', '條件'], "數據表 EQUIP 如下。哪一個 WHERE 子句可完成 `SELECT ITEM, YEAR FROM EQUIP ____`，列出 2016 至 2023 年（包括兩端）購買的器材？",
  ["WHERE YEAR BETWEEN 2016 AND 2023", "WHERE YEAR > 2016 AND YEAR < 2023", "WHERE YEAR >= 2016 OR YEAR <= 2023", "WHERE YEAR BETWEEN 2016 OR 2023"],
  "BETWEEN … AND … 包括兩端；用 > 和 < 會漏掉 2016 和 2023；OR 會選中所有記錄；BETWEEN 必須配 AND。",
  "The table EQUIP is shown below. Which WHERE clause completes `SELECT ITEM, YEAR FROM EQUIP ____` to list equipment bought from 2016 to 2023, both years included?",
  ["WHERE YEAR BETWEEN 2016 AND 2023", "WHERE YEAR > 2016 AND YEAR < 2023", "WHERE YEAR >= 2016 OR YEAR <= 2023", "WHERE YEAR BETWEEN 2016 OR 2023"],
  "BETWEEN … AND … includes both ends; > and < miss 2016 and 2023; OR selects every record; BETWEEN must go with AND.", 0, fig=EQUIP)
F("x-ai-having", 'A', 2, ['SQL', 'GROUP BY'], "數據表 EQUIP 如下。完成 SQL，列出擁有多於一件器材的品牌：`SELECT BRAND, COUNT(*) FROM EQUIP GROUP BY BRAND ____ COUNT(*) > 1`",
  "對分組結果設條件要用 HAVING（WHERE 只能篩選個別記錄）；結果是 Pomelo 2 和 Vista 2。",
  "The table EQUIP is shown below. Complete the SQL to list the brands with more than one item: `SELECT BRAND, COUNT(*) FROM EQUIP GROUP BY BRAND ____ COUNT(*) > 1`",
  "A condition on groups needs HAVING (WHERE only filters single records); the result is Pomelo 2 and Vista 2.", ['HAVING'], fig=EQUIP)

# ==== END OF QUESTIONS (chapters are inserted above this line)


if __name__ == '__main__':
    ids = [q['id'] for q in Q]
    assert len(ids) == len(set(ids)), 'duplicate ids'
    for q in Q:
        assert re.match(r'x-a[456i]-', q['id']), q['id']
        if q['k'] == 'm':
            assert len(q['zh']['o']) == len(q['en']['o']) and 0 <= q['a'] < len(q['zh']['o']), q['id']
        else:
            assert q['a'] and all(isinstance(a, str) for a in q['a']), q['id']
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'questions-extra3-a2.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump({'source': 'Cinderwatch workbook-aligned questions (original HKDSE ICT-style practice, written for this game)', 'count': len(Q), 'questions': Q}, f, ensure_ascii=False, indent=1)
    print('wrote', len(Q), 'questions to', out)
