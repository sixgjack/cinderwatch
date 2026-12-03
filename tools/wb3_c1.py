#!/usr/bin/env python3
"""Workbook-aligned questions for Cinderwatch, set 3, slice c1 (Compulsory Part C, chapters 1-4).

Every question here is ORIGINAL: written for this game in our own words, with our own scenarios,
names, numbers, data, options and diagrams. The exercise items of a set of HKDSE ICT workbook
chapters were used only as a coverage checklist (which concept or skill each item tests, and at
what level); no question, passage, scenario, table, dataset, code or figure was copied, translated
or traced from them. Every diagram is our own inline SVG.

Writes data/questions-extra3-c1.json in the same shape as data/questions-extra2.json.
Ids: x-c1-... (chapter 1), x-c2-..., x-c3-..., x-c4-... (topic C, chapters 1-4).

Kinds: 'm' multiple choice (a = index), 'f' fill in (a = accepted answers),
'm' with yn: True = yes/no or TRUE/FALSE question shown as two big buttons.
Optional figures: fig= (language-neutral, top level) or zfig=/efig= (per language).
"""
import hashlib, json, math, os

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


# ---------------------------------------------------------------- small SVG kit (our own diagrams)
GOLD, BLUE, GREEN, RED, BOX, BOX2 = '#e8b04a', '#6fb3ff', '#8fd46a', '#ff7a5a', '#1d2130', '#151925'


def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def svg(w, h, *parts):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif">' % (w, h) + ''.join(parts) + '</svg>'


def rect(x, y, w, h, fill=BOX, stroke='currentColor', dash=False, rx=6, sw=1.5):
    return '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" stroke="%s" stroke-width="%g"%s/>' % (
        x, y, w, h, rx, fill, stroke, sw, ' stroke-dasharray="6 4"' if dash else '')


def text(x, y, s, size=14, anchor='middle', fill='currentColor', bold=False, mono=False):
    return '<text x="%g" y="%g" font-size="%g" text-anchor="%s" fill="%s"%s%s>%s</text>' % (
        x, y, size, anchor, fill, ' font-weight="bold"' if bold else '', ' font-family="monospace"' if mono else '', esc(s))


def line(x1, y1, x2, y2, stroke='currentColor', sw=2, dash=False):
    return '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="%g"%s/>' % (
        x1, y1, x2, y2, stroke, sw, ' stroke-dasharray="7 5"' if dash else '')


def box(x, y, w, h, label, size=14, fill=BOX, stroke='currentColor', tfill='currentColor', dash=False, bold=False, mono=False):
    return rect(x, y, w, h, fill, stroke, dash) + text(x + w / 2, y + h / 2 + size * 0.36, label, size, 'middle', tfill, bold, mono)


def waves(x, y, stroke=BLUE):
    # three small radio arcs opening to the right of (x, y)
    return ''.join('<path d="M %g %g A %g %g 0 0 1 %g %g" fill="none" stroke="%s" stroke-width="2"/>' % (
        x + r * 0.5, y - r * 0.87, r, r, x + r * 0.5, y + r * 0.87, stroke) for r in (8, 15, 22))


def table(x, y, colw, rowh, rows, head_fill=BOX, size=14, mono_cols=()):
    out, cy = [], y
    for i, row in enumerate(rows):
        cx = x
        for j, cell in enumerate(row):
            out.append(rect(cx, cy, colw[j], rowh, head_fill if i == 0 else BOX2, 'currentColor', rx=0, sw=1))
            out.append(text(cx + colw[j] / 2, cy + rowh / 2 + size * 0.36, cell, size, 'middle',
                            GOLD if i == 0 else 'currentColor', i == 0, (j in mono_cols) and i > 0))
            cx += colw[j]
        cy += rowh
    return ''.join(out)


# ================================================================ Chapter 1: networking and internet basics (I)
# ---- figures for chapter 1
def fig_office(lang, with_r=False):
    zh = lang == 'zh'
    ps, pr, lap = ('打印伺服器', '打印機', '手提電腦') if zh else ('Print server', 'Printer', 'Laptop')
    p = []
    for i, y in enumerate((20, 105, 190)):
        p.append(line(110, y + 20, 210, 125))
        p.append(box(20, y, 90, 40, 'PC%d' % (i + 1)))
    p.append(text(158, 116, 'P', 16, fill=GOLD, bold=True))
    p.append(line(290, 125, 360, 125))
    p.append(box(210, 105, 80, 40, 'X', 18, stroke=GOLD, tfill=GOLD, bold=True))
    p.append(box(360, 105, 140, 40, ps))
    p.append(line(430, 145, 430, 195))
    p.append(text(446, 176, 'Q', 16, fill=GOLD, bold=True))
    p.append(box(385, 195, 90, 36, pr))
    if with_r:
        p.append(box(210, 18, 80, 40, 'R', 18, stroke=BLUE, tfill=BLUE, dash=True, bold=True))
        p.append(waves(296, 38))
        p.append(box(345, 22, 70, 32, lap, 13))
        p.append(box(428, 22, 76, 32, lap, 13))
    return svg(520, 250, *p)


def fig_mac_table(lang):
    hd = ['埠', 'MAC 地址'] if lang == 'zh' else ['Port', 'MAC address']
    rows = [hd, ['1', '4C-21-9A-07-B3-10'], ['2', '4C-21-9A-07-B3-2E'], ['3', 'D8-5F-01-6C-44-A2'], ['4', '00-1B-63-F0-8D-05']]
    title = '交換器 MAC 地址表' if lang == 'zh' else "Switch's MAC address table"
    return svg(420, 220, text(210, 22, title, 15, bold=True), table(50, 36, [90, 230], 34, rows, mono_cols=(1,)))


OFFICE = {l: fig_office(l) for l in ('zh', 'en')}
OFFICE_R = {l: fig_office(l, True) for l in ('zh', 'en')}
MACTAB = {l: fig_mac_table(l) for l in ('zh', 'en')}

# ---- multiple-choice items
M("x-c1-lan-features", 'C', 2, ['網絡', '局部區域網絡'],
  "以下哪些是局部區域網絡（LAN）的典型特徵？\n(1) 覆蓋範圍通常只是一幢建築物或一個校園\n(2) 線路通常要向電訊公司租用，以連接不同城市\n(3) 常用 Wi-Fi 讓裝置以無線方式接入",
  ["只有 (1) 和 (3)", "只有 (1)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "LAN 覆蓋範圍小，通常由一個機構自行擁有及管理，並常以 Wi-Fi 提供無線接入；向電訊公司租用線路連接不同城市是 WAN 的特徵。",
  "Which of these are typical features of a local area network (LAN)?\n(1) It usually covers one building or one campus\n(2) Its links are usually rented from a telecom company to join different cities\n(3) Wi-Fi is commonly used to let devices join it without cables",
  ["(1) and (3) only", "(1) only", "(2) and (3) only", "(1), (2) and (3)"],
  "A LAN covers a small area, is usually owned and run by one organisation and often offers Wi-Fi access; renting carrier links between cities is a WAN feature.", 0)
M("x-c1-wlan-tech", 'C', 1, ['無線網絡', '局部區域網絡'],
  "學校想讓課室內的平板電腦以無線方式接入校內 LAN，距離約 20 米。最常用的技術是：",
  ["Wi-Fi", "近場通訊（NFC）", "紅外線", "RFID 標籤"],
  "Wi-Fi（IEEE 802.11）是無線 LAN 的標準技術，可覆蓋數十米；NFC 和 RFID 只用於很短距離，紅外線需要直線視野。",
  "A school wants classroom tablets to join the school LAN without cables, about 20 m from the nearest network point. The usual technology is:",
  ["Wi-Fi", "near-field communication (NFC)", "infrared", "RFID tags"],
  "Wi-Fi (IEEE 802.11) is the standard wireless LAN technology and reaches tens of metres; NFC and RFID work only at very short range, and infrared needs line of sight.", 0)
M("x-c1-wan-example", 'C', 1, ["網絡", "廣域網絡"],
  "以下哪一個網絡最適合稱為廣域網絡（WAN）？",
  ["連接一家銀行香港及深圳各分行的網絡", "以藍牙連接智能手錶與主人口袋中手機的網絡", "連接圖書館、禮堂和 30 個課室的校園網絡", "一家人的手機、電視和手提電腦共用的家居 Wi-Fi"],
  "WAN 覆蓋廣闊地理範圍，例如跨城市連接多個分行。校園網絡雖然較大，但仍在同一校園內，屬 LAN；手錶與手機屬個人區域網絡，家居 Wi-Fi 屬 LAN。",
  "Which of these networks is best described as a wide area network (WAN)?",
  ["A bank's network linking its branches in Hong Kong and Shenzhen", "A smartwatch linked by Bluetooth to the phone in its owner's pocket", "A campus network joining the library, the hall and 30 classrooms", "A home Wi-Fi network shared by a family's phones, TV and laptops"],
  "A WAN covers a wide geographical area, such as branches in different cities. A campus network may be large but stays on one site, so it is a LAN; watch-to-phone is a personal area network and home Wi-Fi is a LAN.", 0)
YN("x-c1-5g-wan", 'C', 2, ['廣域網絡', '流動網絡'],
   "兩位同學並排而坐，用手機的 5G 流動數據互傳相片。這些數據仍然是經廣域網絡（WAN）傳送的嗎？",
   "是。5G 數據不會在兩部手機之間直接傳送，而是經流動網絡營辦商的基站和核心網絡轉送；流動網絡覆蓋廣闊範圍，屬 WAN 技術。",
   "Two classmates sitting side by side send photos to each other using their phones' 5G mobile data. Does the data still travel over a wide area network (WAN)?",
   "Yes. 5G data does not go straight from phone to phone; it passes through the mobile operator's base stations and core network, which cover a wide area, so 5G is a WAN technology.", True)
M("x-c1-p2p-not", 'C', 2, ['網絡', '點對點'],
  "一間只有 4 部電腦的設計工作室使用點對點（P2P）網絡。以下哪一項**不**符合這個網絡？",
  ["由一部專用伺服器統一管理所有用戶帳戶", "每部電腦可以分享自己的資料夾", "設置簡單，成本低", "每位用戶自行管理自己電腦上的資源"],
  "P2P 網絡沒有專用伺服器，各電腦地位相同、自行管理資源；集中管理帳戶是客戶機／伺服器網絡的特徵。",
  "A design studio with only 4 computers uses a peer-to-peer (P2P) network. Which of these does **not** fit this network?",
  ["One dedicated server manages every user account", "Each computer can share its own folders", "It is simple and cheap to set up", "Each user manages the resources on their own computer"],
  "A P2P network has no dedicated server; computers are equal and manage their own resources. Central account management belongs to a client-server network.", 0)
M("x-c1-lan-share", 'C', 1, ['網絡服務', '資源共享'],
  "以下哪些可以透過 LAN 共享？\n(1) 一部文件掃描器\n(2) 一條寬頻互聯網連線\n(3) 以網絡授權安裝的應用軟件",
  ["(1)、(2) 和 (3)", "只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)"],
  "LAN 可共享硬件（掃描器、打印機）、互聯網接達，以及軟件和數據。",
  "Which of these can be shared through a LAN?\n(1) A document scanner\n(2) One broadband Internet connection\n(3) Application software installed under a network licence",
  ["(1), (2) and (3)", "(1) and (2) only", "(1) and (3) only", "(2) and (3) only"],
  "A LAN can share hardware (scanners, printers), Internet access, and software and data.", 0)
M("x-c1-nic-needed", 'C', 1, ["網絡裝置"],
  "一部桌面電腦既沒有以太網埠，也沒有 Wi-Fi。要讓它接入 LAN，電腦本身最需要加裝哪一個部件？",
  ["網絡介面卡（NIC）", "替它選擇路徑的路由器卡", "調制 LAN 訊號的數據機卡", "決定輸出埠的交換器卡"],
  "NIC 是電腦本身接入網絡的硬件，負責經網線或無線電波收發數據；路由器、數據機和交換器是網絡上的獨立裝置，各有其他工作。",
  "A desktop computer has no Ethernet port and no Wi-Fi. Which component must be added to the computer itself so it can join the LAN?",
  ["A network interface card (NIC)", "A router card to route its packets", "A modem card to modulate LAN signals", "A switch card to choose the output port"],
  "A NIC is the part of the computer itself that connects it to a network, sending and receiving data by cable or radio; routers, modems and switches are separate network devices with other jobs.", 0)
F("x-c1-fibre-light", 'C', 1, ['傳輸媒介', '光纖'],
  "光纖電纜以 ___ 的脈衝傳送數據。（填一個中文字或一個英文詞）",
  "光纖以光脈衝（通常是激光或 LED 光）在玻璃纖維內傳送數據，而雙扭線則傳送電訊號。",
  "Optical fibre carries data as pulses of ___. (one word)",
  "Optical fibre sends data as pulses of light (laser or LED) along glass strands; twisted pair carries electrical signals instead.",
  ['光', 'light', '光線', '光脈衝', '光訊號', '光信號', 'light pulses'])
M("x-c1-utp-common", 'C', 1, ["傳輸媒介"],
  "由課室電腦的以太網埠連接到牆上網絡插座，最常用的是哪一種電纜？",
  ["UTP 雙扭線（例如 Cat 6）", "單模光纖", "同軸電纜（有線電視用的那種）", "USB-C 電纜加網絡轉接器"],
  "有線 LAN 最常用 UTP（Cat 5e／Cat 6）配 RJ45 接頭；光纖多用於大廈之間或主幹線路，同軸電纜現已很少用於 LAN。",
  "Which cable is most commonly used from a classroom computer's Ethernet port to the network socket on the wall?",
  ["UTP twisted pair (e.g. Cat 6)", "Single-mode optical fibre", "Coaxial cable (as for cable TV)", "USB-C cable with a network adapter"],
  "Wired LANs mostly use UTP (Cat 5e / Cat 6) with RJ45 plugs; fibre is mostly for backbones and links between buildings, and coaxial cable is now rarely used for LANs.", 0)
M("x-c1-fibre-distance", 'C', 1, ["傳輸媒介", "光纖"],
  "以下哪一項是光纖相對於雙扭線的優點？",
  ["訊號可傳送更遠而無須中途增強", "每米的購買及安裝成本較低", "比銅線更容易屈曲穿過急彎位置", "可像以太網供電（PoE）般為裝置供電"],
  "光纖訊號衰減很少，可傳送數公里；但光纖及安裝較貴，不宜急彎，亦不能像 PoE 般為裝置供電。",
  "Which of these is an advantage of optical fibre over twisted pair cable?",
  ["Signals travel much further without boosting", "It is cheaper per metre to buy and install", "It bends round tight corners more easily than copper", "It can carry power to devices, like Power over Ethernet"],
  "Fibre loses very little signal and can run for kilometres; but it costs more to buy and install, must not be bent sharply, and cannot power devices the way PoE does.", 0)
F("x-c1-switch-port", 'C', 2, ['網絡裝置', 'MAC 地址'],
  "下圖是一部交換器已學習的 MAC 地址表。一個訊框由埠 1 進入，來源 MAC 地址是 `4C-21-9A-07-B3-10`，目的地 MAC 地址是 `D8-5F-01-6C-44-A2`。交換器會把它從哪一個埠送出？（填數字）",
  "交換器查看**目的地** MAC 地址，在表中找到 `D8-5F-01-6C-44-A2` 在埠 3，便只從埠 3 送出；來源地址只用來學習。",
  "The figure shows the MAC address table a switch has learned. A frame comes in on port 1 with source MAC `4C-21-9A-07-B3-10` and destination MAC `D8-5F-01-6C-44-A2`. Out of which port does the switch send it? (number)",
  "A switch looks up the **destination** MAC address: `D8-5F-01-6C-44-A2` is on port 3, so the frame goes out of port 3 only; the source address is just used for learning.",
  ['3', 'port3', '埠3', '端口3'], zfig=MACTAB['zh'], efig=MACTAB['en'])
M("x-c1-router-nets", 'C', 1, ['網絡裝置'],
  "學校的教職員網絡是 `10.1.0.0`，學生網絡是 `10.2.0.0`（兩者是不同的網絡）。讓數據包在這兩個網絡之間傳送的裝置是：",
  ["路由器", "交換器", "集線器", "無線接入點"],
  "路由器連接不同的網絡，按 IP 地址在網絡之間轉發數據包；交換器和集線器只在同一個網絡內轉發。",
  "A school's staff network is `10.1.0.0` and its student network is `10.2.0.0` (two different networks). Which device lets packets travel between them?",
  ["Router", "Switch", "Hub", "Wireless access point"],
  "A router joins different networks and forwards packets between them by IP address; switches and hubs forward only within one network.", 0)
M("x-c1-modem-not", 'C', 2, ['網絡裝置'],
  "以下哪一項**不是**數據機（modem）的工作？",
  ["按 MAC 地址在辦公室內的電腦之間轉發訊框", "把電腦的數碼數據轉換成可在 ISP 線路上傳送的訊號", "把線路傳來的訊號轉換回數碼數據"],
  "數據機負責調制及解調，令數據可經 ISP 線路傳送；按 MAC 地址在本地電腦之間轉發是交換器的工作。",
  "Which of these is **not** a job of a modem?",
  ["Forwarding frames between the office computers by MAC address", "Turning the computer's digital data into signals for the ISP's line", "Turning signals from the line back into digital data"],
  "A modem modulates and demodulates so data can travel over the ISP's line; forwarding frames between local computers by MAC address is a switch's job.", 0)
M("x-c1-need-router", 'C', 2, ['網絡裝置', '互聯網連線'],
  "一間辦公室有 6 部電腦連接到一部交換器。要讓它們全部經 ISP 的線路上網，應在交換器與數據機之間加上：",
  ["路由器", "另一部交換器", "中繼器", "網絡介面卡"],
  "路由器把辦公室 LAN 連接到 ISP 的網絡（另一個網絡），並為所有電腦轉發往互聯網的數據包。",
  "An office has 6 computers connected to a switch. To give them all Internet access over the ISP's line, which device should be added between the switch and the modem?",
  ["Router", "Another switch", "Repeater", "Network interface card"],
  "A router connects the office LAN to the ISP's network (a different network) and forwards Internet-bound packets for every computer.", 0)
F("x-c1-ap-name", 'C', 1, ['網絡裝置', '無線網絡'],
  "禮堂天花板上有一部裝置，以網線接到交換器，並發出 Wi-Fi 讓手機和手提電腦以無線方式接入。這部裝置叫甚麼？（可寫英文縮寫）",
  "這是無線接入點（AP）：它把無線裝置連接起來，並把它們接到有線 LAN。",
  "A device on the hall ceiling is cabled to the switch and sends out Wi-Fi so phones and laptops can join without cables. What is this device called? (abbreviation accepted)",
  "It is a wireless access point (AP): it links wireless devices together and joins them to the wired LAN.",
  ['AP', 'access point', 'wireless access point', 'WAP', '無線接入點', '接入點', '無線接達點', '網絡接達點', '接達點'])

# ---- short questions
M("x-c1-protocol-def", 'C', 1, ["通訊協定"],
  "網絡中的「通訊協定」（protocol）是指：",
  ["通訊雙方共同遵守的一套規則", "承載數據的實體電纜或無線電連結", "在網絡上識別每部裝置的獨特地址", "把數據由一個網絡轉送到另一個網絡的裝置"],
  "協定規定數據的格式、次序和錯誤處理等；電纜或無線電是傳輸媒介，識別裝置的是 IP／MAC 地址，在網絡之間轉送數據的是路由器。",
  "In a network, a protocol is:",
  ["A set of agreed rules for formatting and exchanging data", "The physical cable or radio link that carries the data", "The unique address that identifies each device on a network", "The device that forwards data from one network to another"],
  "A protocol fixes data format, order and error handling; the cable or radio link is the medium, devices are identified by IP/MAC addresses, and the device forwarding between networks is a router.", 0)
M("x-c1-components", 'C', 2, ["網絡", "通訊元素"],
  "子朗經 Wi-Fi 把一段語音訊息傳給朋友。在這次通訊中，Wi-Fi 的無線電波屬於哪一個基本元素？",
  ["通訊連結（傳輸媒介）", "被傳送的訊息本身", "兩部手機共同使用的協定", "發出語音訊息的傳送方"],
  "數據通訊的基本元素包括傳送方、接收方、訊息、傳輸媒介（通訊連結）和協定；無線電波是承載訊息的媒介，語音訊息本身才是「訊息」。",
  "Tsz-long sends a voice message to a friend over Wi-Fi. In this communication, which basic component are the Wi-Fi radio waves?",
  ["The communication link (medium)", "The message being transmitted", "The protocol used by both phones", "The sender of the voice message"],
  "Data communication needs a sender, a receiver, a message, a transmission medium (communication link) and a protocol; the radio waves carry the message, while the voice recording itself is the message.", 0)
YN("x-c1-lan-wan-owner", 'C', 1, ['局部區域網絡', '廣域網絡'],
   "判斷：WAN 通常只由一個機構擁有及管理，而 LAN 則由多個機構共同管理。",
   "錯。剛好相反：LAN 覆蓋範圍小，通常由單一機構管理；WAN 覆蓋廣闊範圍，通常涉及多個機構（例如電訊公司）。",
   "TRUE or FALSE: a WAN is usually owned and managed by a single organisation, while a LAN is managed jointly by several organisations.",
   "FALSE. It is the other way round: a LAN covers a small area and is usually run by one organisation; a WAN covers a wide area and usually involves several parties, such as telecom carriers.", False, tf=True)
M("x-c1-wan-cost", 'C', 2, ["廣域網絡"],
  "為甚麼建立和維護 WAN 的成本通常比 LAN 高？",
  ["需要長途線路和較複雜的設備，很多時要租用", "WAN 的每一條連結都必須使用光纖", "WAN 上每部電腦都要自行購買公共 IP 地址", "WAN 連接的每個 LAN 都需要一部專用伺服器"],
  "WAN 跨越很大範圍，涉及長途線路、路由設備和電訊商服務，設置及維護都需要更多資源；WAN 可用多種媒介，電腦亦不用各自購買公共 IP 地址。",
  "Why does a WAN usually cost more to set up and maintain than a LAN?",
  ["Long-distance links and complex equipment, often leased", "Every link in a WAN must be made of optical fibre", "Each computer on a WAN must buy its own public IP address", "A WAN needs a separate dedicated server for each LAN it joins"],
  "A WAN spans a large area with long-haul links, routing equipment and carrier services, so it takes more resources to set up and maintain; it can use many media, and computers do not each buy a public IP address.", 0)
M("x-c1-p2p-manage", 'C', 1, ["點對點", "客戶端伺服器"],
  "在點對點（P2P）網絡中，共享資源（例如資料夾和打印機）由誰管理？",
  ["每部電腦的使用者", "一部專用的中央伺服器", "連接 LAN 的路由器", "電腦所連接的交換器"],
  "P2P 網絡沒有中央伺服器，資源分散在各工作站，由各自的使用者設定分享；路由器和交換器只負責轉發數據。",
  "In a peer-to-peer (P2P) network, who manages shared resources such as folders and printers?",
  ["Each computer's own user", "A dedicated central server", "The router that links the LAN", "The switch the PCs plug into"],
  "A P2P network has no central server; resources sit on each workstation and each user sets up sharing. Routers and switches only forward data.", 0)
M("x-c1-cs-org", 'C', 2, ["客戶端伺服器"],
  "以下哪一個機構最可能選用客戶機／伺服器網絡？",
  ["一間有 800 名員工、共用病人紀錄的醫院", "一間 5 人設計工作室，共用專案資料夾", "一個家庭在家中共用一部打印機和相片資料夾", "兩位同學把手提電腦連起來一起玩遊戲"],
  "大型機構需要集中管理帳戶、權限、數據保安和備份，客戶機／伺服器網絡最適合；小型、臨時的情況用 P2P 已足夠。",
  "Which organisation is most likely to choose a client-server network?",
  ["A hospital with 800 staff sharing patient records", "A 5-person design studio sharing project folders", "A family sharing one printer and a photo folder at home", "Two classmates linking laptops to play a game together"],
  "Large organisations need central control of accounts, permissions, data security and backups, which suits client-server; small or temporary setups manage fine with P2P.", 0)
M("x-c1-twist-emi", 'C', 1, ["傳輸媒介"],
  "UTP 電纜內的每對導線為甚麼要互相扭在一起？",
  ["抵銷電磁干擾和線對之間的串擾", "令電纜更堅固，被拉扯時不易折斷", "令銅線傳送數據的距離比光纖更遠", "令導線保持柔軟，方便電纜轉彎"],
  "兩條導線扭在一起，外來干擾對兩條線的影響大致相同而互相抵銷，亦減少相鄰線對之間的串擾；雙扭線的傳送距離仍遠比光纖短。",
  "Why are the two wires of each pair in a UTP cable twisted around each other?",
  ["To cancel out electromagnetic interference and crosstalk", "To make the cable stronger and harder to snap when pulled", "To let the copper carry data further than optical fibre can", "To keep the wires flexible so the cable bends round corners"],
  "With the wires twisted, outside interference affects both wires about equally and cancels out, and crosstalk between neighbouring pairs drops; twisted pair still reaches far less distance than fibre.", 0)
M("x-c1-wired-link", 'C', 1, ["傳輸媒介"],
  "以下哪一項是**有線**通訊連結？",
  ["光纖", "藍牙", "微波連結", "紅外線（IrDA）"],
  "光纖和雙扭線、同軸電纜都是有線媒介；藍牙、微波和紅外線都是無線傳輸。",
  "Which of these is a **wired** communication link?",
  ["Optical fibre", "Bluetooth", "Microwave link", "Infrared (IrDA)"],
  "Optical fibre, twisted pair and coaxial cable are wired media; Bluetooth, microwave and infrared are wireless.", 0)
M("x-c1-soho-wireless", 'C', 1, ['無線通訊'],
  "在一個小型家居辦公室（SOHO）中，以下哪一組都是常用的**無線**通訊技術？",
  ["Wi-Fi 和藍牙", "以太網和 USB", "光纖和 DSL", "HDMI 和 Wi-Fi"],
  "Wi-Fi 用於無線 LAN，藍牙用於無線鍵盤、耳機等短距離連接；以太網、USB、光纖、DSL 和 HDMI 都是有線。",
  "In a small office / home office (SOHO), which pair are both commonly used **wireless** technologies?",
  ["Wi-Fi and Bluetooth", "Ethernet and USB", "Optical fibre and DSL", "HDMI and Wi-Fi"],
  "Wi-Fi gives a wireless LAN and Bluetooth links short-range devices such as keyboards and headsets; Ethernet, USB, fibre, DSL and HDMI are wired.", 0)
M("x-c1-ap-role", 'C', 1, ["網絡裝置", "無線網絡"],
  "無線接入點（AP）在無線 LAN 中的主要作用是甚麼？",
  ["把無線裝置接入有線 LAN", "在 LAN 與互聯網之間轉發數據包", "把數碼數據轉換成 ISP 線路上的訊號", "把用戶輸入的網域名稱轉換成 IP 地址"],
  "AP 發出 Wi-Fi，讓無線裝置組成無線網絡並接入有線 LAN；轉發往互聯網的是路由器，轉換線路訊號的是數據機，翻譯網域名稱的是 DNS。",
  "What is the main role of a wireless access point (AP) in a wireless LAN?",
  ["To join wireless devices to the wired LAN", "To forward packets between the LAN and the Internet", "To convert digital data into signals for the ISP's line", "To turn the domain names users type into IP addresses"],
  "An AP sends out Wi-Fi so wireless devices form a wireless network and join the wired LAN; forwarding to the Internet is the router's job, converting line signals is the modem's, and translating names is DNS.", 0)
M("x-c1-soho-internet", 'C', 2, ['網絡裝置', '互聯網連線'],
  "一個 SOHO 網絡已有一部交換器和一部無線接入點。要經寬頻上網，通常還需要加上哪兩部裝置？",
  ["路由器和數據機", "集線器和中繼器", "第二部交換器和無線接入點", "網絡介面卡和打印伺服器"],
  "數據機負責與 ISP 線路之間的訊號轉換，路由器把 LAN 連接到 ISP 的網絡（互聯網）；家用寬頻路由器常把兩者合成一部。",
  "A SOHO network already has a switch and a wireless access point. Which two devices are usually added to get online through broadband?",
  ["A router and a modem", "A hub and a repeater", "A second switch and access point", "A network interface card and a print server"],
  "The modem converts signals for the ISP's line and the router joins the LAN to the ISP's network (the Internet); home broadband routers often combine both.", 0)

# ---- structured question: the library office network in the figure
M("x-c1-fig-x", 'C', 1, ['網絡裝置'],
  "下圖是圖書館辦公室的網絡。裝置 X 把三部電腦和打印伺服器連接成一個 LAN。X 最可能是：",
  ["交換器", "數據機", "無線接入點", "網絡介面卡"],
  "在 LAN 中用網線連接多部電腦的中央裝置是交換器，它按 MAC 地址把數據送到目標裝置。",
  "The figure shows a library office network. Device X joins the three PCs and the print server into one LAN. X is most likely a:",
  ["switch", "modem", "wireless access point", "network interface card"],
  "The central device that cables several computers into a LAN is a switch, which forwards data to the target device by MAC address.", 0,
  zfig=OFFICE['zh'], efig=OFFICE['en'])
M("x-c1-fig-cables", 'C', 2, ['傳輸媒介'],
  "參看下圖。電纜 P 連接 PC2 和 X，電纜 Q 連接打印伺服器和打印機（打印機只有 USB 埠）。P 和 Q 最可能是：",
  ["P：UTP 雙扭線；Q：USB 電纜", "P：USB 電纜；Q：UTP 雙扭線", "P：HDMI 電纜；Q：光纖", "P：同軸電纜；Q：HDMI 電纜"],
  "電腦連接交換器一般用 UTP（亦可用光纖）；打印機只有 USB 埠，所以打印伺服器以 USB 電纜連接它。",
  "Look at the figure. Cable P joins PC2 to X, and cable Q joins the print server to the printer (the printer has only a USB port). P and Q are most likely:",
  ["P: UTP twisted pair; Q: USB cable", "P: USB cable; Q: UTP twisted pair", "P: HDMI cable; Q: optical fibre", "P: coaxial cable; Q: HDMI cable"],
  "Computers usually connect to a switch with UTP (fibre is also possible); the printer only has a USB port, so the print server uses a USB cable.", 0,
  zfig=OFFICE['zh'], efig=OFFICE['en'])
M("x-c1-share-not-adv", 'C', 2, ['資源共享'],
  "圖中三部電腦經網絡共用一部打印機。以下哪一項**不是**在網絡中共享硬件的好處？",
  ["共享的打印機一旦故障，所有人都不能打印", "不用為每部電腦各買一部打印機，節省成本", "集中一部設備，方便管理和維修", "較少設備，佔用較少空間"],
  "共享硬件可減低成本、集中管理和提升效率；「一壞全部受影響」是共享的缺點，不是好處。",
  "The three PCs in the figure share one printer over the network. Which of these is **not** an advantage of sharing hardware on a network?",
  ["If the shared printer breaks, nobody can print", "There is no need to buy a printer for every PC, saving cost", "One central device is easier to manage and maintain", "Fewer devices take up less space"],
  "Sharing hardware cuts cost, centralises management and improves efficiency; 'one failure affects everyone' is a drawback, not an advantage.", 0,
  zfig=OFFICE['zh'], efig=OFFICE['en'])
M("x-c1-print-server", 'C', 1, ["網絡服務", "伺服器"],
  "圖中打印伺服器的作用是：",
  ["把各電腦的打印工作排隊，再逐一送到打印機", "永久保存使用者打印過的每一份文件", "為每部電腦分配 IP 地址，讓它找到打印機", "為打印機把辦公室 LAN 連接到互聯網"],
  "打印伺服器管理打印工作（打印佇列），讓多部工作站共用同一部打印機；分配 IP 地址是 DHCP 伺服器的工作，連接互聯網是路由器的工作。",
  "What does the print server in the figure do?",
  ["Queues the PCs' print jobs and feeds them to the printer", "Stores a permanent copy of every document users have printed", "Gives each PC an IP address so it can find the printer", "Connects the office LAN to the Internet for printing"],
  "A print server manages print jobs (the print queue) so many workstations can share one printer; handing out IP addresses is a DHCP server's job and connecting to the Internet is a router's.", 0, zfig=OFFICE['zh'], efig=OFFICE['en'])
M("x-c1-share-other", 'C', 1, ["資源共享"],
  "除了打印機等硬件外，以下哪一組也可以在圖中的網絡內共享？",
  ["數據檔案和軟件", "每部電腦的處理器時間和記憶體", "每部電腦本身的 IP 及 MAC 地址"],
  "網絡可共享硬件、軟件和數據；每部電腦的處理器、記憶體及地址屬於該電腦本身，一般不能共享。",
  "Besides hardware such as the printer, which pair can also be shared on the network in the figure?",
  ["Data files and software", "Each PC's processor time and RAM", "Each PC's own IP and MAC addresses"],
  "A network can share hardware, software and data; each PC's processor, memory and addresses belong to that PC and are not normally shared.", 0, zfig=OFFICE['zh'], efig=OFFICE['en'])
YN("x-c1-not-p2p", 'C', 2, ['點對點', '客戶端伺服器'],
   "有同事說圖中的網絡是點對點（P2P）網絡。這個說法正確嗎？",
   "不正確。網絡中有一部專門提供打印服務的伺服器，其他電腦是客戶機，所以是客戶機／伺服器網絡。",
   "A colleague says the network in the figure is a peer-to-peer (P2P) network. Is the colleague right?",
   "No. The network has a server dedicated to providing a print service and the other computers are its clients, so it is a client-server network.", False,
   zfig=OFFICE['zh'], efig=OFFICE['en'])
M("x-c1-fig-r", 'C', 1, ["網絡裝置", "無線網絡"],
  "辦公室想讓手提電腦以無線方式使用打印伺服器，於是在圖中加入裝置 R。R 是甚麼？",
  ["無線接入點", "無線網絡介面卡", "數據機", "集線器"],
  "要讓無線裝置接入有線 LAN，需要無線接入點（AP）；無線網絡介面卡是裝在手提電腦內的部件，不能讓其他裝置接入。",
  "The office wants laptops to use the print server wirelessly, so device R is added in the figure. What is R?",
  ["access point (AP)", "wireless network card", "modem", "network hub"],
  "To let wireless devices join a wired LAN you need a wireless access point (AP); a wireless network card sits inside each laptop and cannot let other devices join.", 0, zfig=OFFICE_R['zh'], efig=OFFICE_R['en'])
M("x-c1-fig-r-link", 'C', 2, ['網絡裝置', '無線網絡'],
  "參看下圖。要讓手提電腦經 R 使用打印機，R 應以網線連接到哪一部裝置？",
  ["X", "打印機", "PC2", "打印伺服器的 USB 埠"],
  "R 要接到 LAN 的中央裝置 X（交換器），手提電腦才能經 X 到達打印伺服器；打印機只由打印伺服器以 USB 控制。",
  "Look at the figure. For laptops to reach the printer through R, which device should R be cabled to?",
  ["X", "The printer", "PC2", "The print server's USB port"],
  "R must plug into the LAN's central device X (the switch) so laptops can reach the print server through X; the printer is driven only by the print server over USB.", 0,
  zfig=OFFICE_R['zh'], efig=OFFICE_R['en'])

# ---- structured question: MAC addresses, cables and devices
F("x-c1-mac-bits", 'C', 1, ['MAC 地址'],
  "一個 MAC 地址寫成 `3A:07:C1:9B:E4:52`（12 個十六進制數位）。它共有多少位元？",
  "每個十六進制數位代表 4 位元：12 × 4 = 48 位元（即 6 字節）。",
  "A MAC address is written as `3A:07:C1:9B:E4:52` (12 hexadecimal digits). How many bits long is it?",
  "Each hex digit stands for 4 bits: 12 × 4 = 48 bits (6 bytes).", ['48', '48bits', '48位元', '48位'])
M("x-c1-nic-job", 'C', 1, ["網絡裝置"],
  "以下哪一項工作是由電腦的網絡介面卡（NIC）負責，而不是由路由器或 DNS 伺服器負責？",
  ["經網絡媒介傳送和接收數據", "為數據包選擇通往另一網絡的最佳路徑", "把網域名稱轉換成伺服器的 IP 地址", "為加入 LAN 的裝置分配 IP 地址"],
  "NIC 負責電腦與網絡媒介之間的數據收發；選路徑是路由器、翻譯網域名稱是 DNS 伺服器、分配 IP 地址是 DHCP 伺服器的工作。",
  "Which job is done by a computer's network interface card (NIC), rather than by a router or a DNS server?",
  ["Putting data onto the network medium and taking it off", "Choosing the best route for packets to another network", "Turning a domain name into the server's IP address", "Handing out IP addresses to devices that join the LAN"],
  "A NIC moves data between the computer and the network medium; choosing routes is a router's job, translating names is a DNS server's, and handing out IP addresses is a DHCP server's.", 0)
YN("x-c1-mac-unique", 'C', 2, ['MAC 地址'],
   "如果同一個 LAN 內有兩張 NIC 的 MAC 地址相同，交換器仍然一定能把訊框送到正確的裝置嗎？",
   "不能。交換器按目的地 MAC 地址決定送往哪一個埠；地址重複便無法分辨，數據可能送錯裝置，所以每張 NIC 的 MAC 地址必須獨一無二。",
   "If two NICs on the same LAN had the same MAC address, could the switch still always deliver frames to the right device?",
   "No. A switch chooses the port by destination MAC address; with a duplicate it cannot tell the two apart and frames may reach the wrong device, so every NIC's MAC address must be unique.", False)
M("x-c1-fibre-secure", 'C', 2, ["光纖", "網絡保安"],
  "為甚麼光纖比銅質雙扭線較難被人偷聽？",
  ["光訊號不會向外洩出可被探測的電磁訊號", "光纖會自動把傳送的數據加密", "光纖上的數據包會隱藏收發雙方的 IP 地址", "光纖外層包有金屬箔屏蔽，像 STP 一樣"],
  "銅線上的電訊號會產生可被探測的電磁場；光纖傳送光，難以在不被發現的情況下截取。光纖本身不會加密數據，亦不會隱藏 IP 地址。",
  "Why is optical fibre harder to eavesdrop on than copper twisted pair?",
  ["Its light gives off no signal that can be picked up", "It automatically encrypts all the data it carries", "Its packets hide the sender's and receiver's IP addresses", "It is wrapped in metal foil shielding, like STP cable"],
  "Electrical signals in copper create fields that can be picked up; fibre carries light, which is hard to tap without being noticed. Fibre does not encrypt data or hide IP addresses by itself.", 0)
M("x-c1-fibre-not-adv", 'C', 2, ['光纖', '傳輸媒介'],
  "以下哪一項**不是**光纖相對於雙扭線的優點？",
  ["電纜和安裝成本較低", "不受電磁干擾影響", "頻寬較高", "重量較輕"],
  "光纖頻寬高、不受電磁干擾、較輕、傳送距離遠、亦沒有電火花風險；但光纖和安裝工程一般比雙扭線貴。",
  "Which of these is **not** an advantage of optical fibre over twisted pair?",
  ["Lower cable and installation cost", "Not affected by electromagnetic interference", "Higher bandwidth", "Lighter weight"],
  "Fibre has higher bandwidth, ignores electromagnetic interference, is lighter, reaches further and carries no sparks; but fibre and its installation usually cost more than twisted pair.", 0)
YN("x-c1-switch-role", 'C', 1, ['網絡裝置'],
   "判斷：交換器學習了各裝置的 MAC 地址後，仍會把每個訊框送往所有埠，就像集線器一樣。",
   "錯。交換器連接 LAN 內的多部裝置，並按目的地 MAC 地址只把訊框送往目標裝置所在的埠。",
   "TRUE or FALSE: once a switch has learned the devices' MAC addresses, it still sends every frame out of all its ports, just like a hub.",
   "FALSE. A switch connects devices within a LAN and sends each frame only to the port of the target device, using the destination MAC address.", False, tf=True)
M("x-c1-switch-vs-router", 'C', 2, ["網絡裝置"],
  "以下哪一項正確比較交換器與路由器？",
  ["交換器：在 LAN 內按 MAC 地址；路由器：在網絡之間按 IP 地址", "交換器：在網絡之間按 IP 地址；路由器：在 LAN 內按 MAC 地址", "兩者都按 IP 地址轉發，只是交換器的埠較多", "兩者都按 MAC 地址轉發，只是路由器較快"],
  "交換器在 LAN 內運作；路由器連接不同網絡（例如 LAN 與互聯網）。",
  "Which statement correctly compares a switch and a router?",
  ["Switch: within one LAN, by MAC; router: between networks, by IP", "Switch: between networks, by IP; router: within one LAN, by MAC", "Both forward by IP address, but a switch has more ports", "Both forward by MAC address, but a router is faster"],
  "A switch works inside a LAN; a router connects different networks, such as a LAN and the Internet.", 0)
M("x-c1-router-modem-same", 'C', 2, ["網絡裝置", "互聯網連線"],
  "就功能而言，家用寬頻中的路由器和數據機有甚麼共通點？",
  ["兩者都有助家中網絡接達互聯網", "兩者都把數碼數據轉換成線路上的訊號", "兩者都為每個數據包選擇最佳路徑", "兩者都為家中裝置分配 IP 地址"],
  "只有數據機負責線路訊號的轉換；選擇路徑和分配 IP 地址（DHCP）是路由器的工作。兩者的共通點是都協助家中網絡上網。",
  "In terms of function, what do the router and the modem in a home broadband setup have in common?",
  ["Both help the home network reach the Internet", "Both convert digital data into signals for the line", "Both choose the best route for each packet", "Both hand out IP addresses to the home's devices"],
  "Only the modem converts signals for the line; choosing routes and handing out IP addresses (DHCP) are the router's jobs. What they share is that both help the home network get online.", 0)

# ================================================================ Chapter 2: networking and internet basics (II)
# ---- figures for chapter 2
def fig_wave():
    x0, x1, yc, amp, ms = 50, 490, 105, 60, 8
    px = (x1 - x0) / ms
    pts = ' '.join('%.1f,%.1f' % (x0 + i * (x1 - x0) / 160, yc - amp * math.sin(2 * math.pi * (i / 160 * ms) / 4)) for i in range(161))
    p = [line(x0, yc, x1 + 10, yc, sw=1.5), line(x0, yc - amp - 15, x0, yc + amp + 15, sw=1.5),
         '<polyline points="%s" fill="none" stroke="%s" stroke-width="3"/>' % (pts, BLUE)]
    for t in range(ms + 1):
        x = x0 + t * px
        p.append(line(x, yc + amp + 15, x, yc + amp + 22, sw=1.5))
        p.append(text(x, yc + amp + 40, str(t), 14))
        if t:
            p.append(line(x, yc - amp - 10, x, yc + amp + 15, 'currentColor', 0.5, True))
    p.append(text(x1 + 4, yc + amp + 62, 't (ms)', 14, 'end', GOLD, True))
    return svg(540, 235, *p)


def fig_fibre(lang):
    zh = lang == 'zh'
    ex, cab, home, fib, cu = ('電訊機樓', '街道機櫃', '住戶', '光纖', '銅線') if zh else ('Exchange', 'Street cabinet', 'Home', 'Fibre', 'Copper')
    p = []
    for letter, y, kind in (('A', 40, 'fibre'), ('B', 105, 'copper'), ('C', 170, 'mixed')):
        p.append(text(22, y + 5, letter, 18, fill=GOLD, bold=True))
        p.append(box(40, y - 18, 110, 36, ex, 14))
        p.append(box(430, y - 18, 90, 36, home, 14))
        if kind == 'fibre':
            p.append(line(150, y, 430, y, BLUE, 5))
        elif kind == 'copper':
            p.append(line(150, y, 430, y, GOLD, 3, True))
        else:
            p.append(line(150, y, 250, y, BLUE, 5))
            p.append(box(250, y - 18, 120, 36, cab, 13))
            p.append(line(370, y, 430, y, GOLD, 3, True))
    p.append(line(60, 228, 110, 228, BLUE, 5))
    p.append(text(120, 233, fib, 14, 'start'))
    p.append(line(230, 228, 280, 228, GOLD, 3, True))
    p.append(text(290, 233, cu, 14, 'start'))
    return svg(540, 250, *p)


WAVE = fig_wave()
FIBRE = {l: fig_fibre(l) for l in ('zh', 'en')}

# ---- multiple-choice items
F("x-c2-wave-freq", 'C', 2, ['無線通訊', '頻率'],
  "下圖顯示一個訊號的波形，橫軸是時間（毫秒，ms）。這個訊號的頻率是多少赫茲（Hz）？",
  "由圖可見一個完整週期需時 4 ms = 0.004 秒。頻率 = 1 ÷ 週期 = 1 ÷ 0.004 = 250 Hz。",
  "The figure shows a signal's waveform; the horizontal axis is time in milliseconds (ms). What is the signal's frequency in hertz (Hz)?",
  "One complete cycle takes 4 ms = 0.004 s. Frequency = 1 ÷ period = 1 ÷ 0.004 = 250 Hz.",
  ['250', '250Hz', '250赫茲'], fig=WAVE)
YN("x-c2-bandwidth-max", 'C', 1, ['頻寬'],
   "判斷：寬頻公司宣傳「1000 Mbps」，表示用戶任何時候都一定能以最少 1000 Mbps 的速度傳輸數據。",
   "錯。宣傳的頻寬是線路可達到的**最高**數據傳輸率；實際速度會因網絡擠塞、干擾和伺服器等因素而較低。",
   "TRUE or FALSE: a broadband company advertising '1000 Mbps' means users will always get at least 1000 Mbps at any time.",
   "FALSE. The advertised bandwidth is the **maximum** data rate the line can carry; actual speed is lower because of congestion, interference, servers and so on.", False, tf=True)
M("x-c2-roaming-name", 'C', 1, ['無線網絡', '漫遊'],
  "老師一邊進行視像通話，一邊由教員室走到禮堂；手提電腦由一個無線接入點自動轉到另一個，通話沒有中斷。這稱為：",
  ["漫遊", "網絡共享（tethering）", "配對", "緩衝"],
  "漫遊讓流動裝置在不同覆蓋範圍之間移動時保持網絡連線。",
  "A teacher walks from the staff room to the hall during a video call; the laptop switches from one access point to another without dropping the call. This is called:",
  ["roaming", "tethering", "pairing", "buffering"],
  "Roaming lets a mobile device keep its network connection while it moves between coverage areas.", 0)
YN("x-c2-adhoc", 'C', 2, ['無線網絡', 'Wi-Fi'],
   "兩部只裝有無線網絡介面卡的手提電腦，可以在沒有無線接入點的情況下，以 Wi-Fi 直接互傳檔案嗎？",
   "可以。Wi-Fi 的 ad hoc（點對點）模式讓裝置直接連接，只需要無線 NIC；接入點和路由器並非必要。",
   "Can two laptops that only have wireless network interface cards send files to each other over Wi-Fi directly, without any access point?",
   "Yes. Wi-Fi's ad hoc (peer-to-peer) mode lets devices connect directly with just their wireless NICs; an access point or router is not essential.", True)
M("x-c2-24-congested", 'C', 2, ["無線通訊", "Wi-Fi"],
  "住宅大廈晚上 2.4 GHz Wi-Fi 很慢，但 5 GHz Wi-Fi 卻很暢順。最可能的原因是：",
  ["附近大量裝置擠用 2.4 GHz 頻段", "2.4 GHz 覆蓋範圍比 5 GHz 短，所以經常斷線", "2.4 GHz 需要直線視野，被牆壁阻擋", "2.4 GHz 完全不能穿過單位之間的牆壁"],
  "2.4 GHz 頻段頻道少，又被鄰居的 Wi-Fi、藍牙和微波爐等大量裝置共用，容易擠塞；它的覆蓋範圍和穿透力其實比 5 GHz 好。",
  "In a block of flats, 2.4 GHz Wi-Fi is slow at night but 5 GHz Wi-Fi works smoothly. The most likely reason is:",
  ["Many nearby devices crowd the 2.4 GHz band", "2.4 GHz has a shorter range than 5 GHz, so it drops out", "2.4 GHz needs a clear line of sight, which walls block", "2.4 GHz cannot pass through any walls between flats"],
  "The 2.4 GHz band has few channels and is shared by neighbours' Wi-Fi, Bluetooth, microwave ovens and more, so it gets congested; its range and wall penetration are actually better than 5 GHz.", 0)
M("x-c2-rfid-card", 'C', 1, ["無線通訊", "RFID"],
  "乘客把沒有電池的儲值交通卡輕觸閘機，閘機便讀取卡內資料並扣款。卡內使用的技術是：",
  ["RFID", "低功耗藍牙", "紫蜂（Zigbee）", "紅外線（IrDA）"],
  "非接觸式智能卡內有 RFID（無線射頻識別）晶片和天線，由讀卡器發出的電磁場供電，無需電池；藍牙和 Zigbee 裝置都需要自己的電源。",
  "A passenger taps a battery-free stored-value transport card on a gate, which reads the card and deducts the fare. The card uses:",
  ["RFID", "Bluetooth Low Energy", "Zigbee", "Infrared (IrDA)"],
  "A contactless smart card holds an RFID (radio-frequency identification) chip and antenna powered by the reader's field, so it needs no battery; Bluetooth and Zigbee devices need their own power.", 0)
YN("x-c2-bt-los", 'C', 1, ['無線通訊', '藍牙'],
   "判斷：藍牙和紅外線一樣，兩部裝置之間必須有直線視野才能連接。",
   "錯。藍牙用無線電波，可穿過衣物和薄牆，但有效距離一般約 10 米；需要直線視野的是紅外線。",
   "TRUE or FALSE: like infrared, Bluetooth needs a clear line of sight between the two devices.",
   "FALSE. Bluetooth uses radio waves, which pass through clothing and thin walls, though its usual range is about 10 m; infrared is the one that needs line of sight.", False, tf=True)
M("x-c2-gps-track", 'C', 1, ["無線通訊"],
  "行山會想在地圖上即時看到每位會員在數公里外山徑上的位置。每人帶著一個追蹤器。用來找出追蹤器位置的技術是：",
  ["GPS", "NFC", "藍牙", "Wi-Fi"],
  "全球定位系統（GPS）接收衞星訊號計算位置，適合在廣闊戶外地區追蹤；NFC、藍牙和 Wi-Fi 的覆蓋範圍太小，山上亦未必有 Wi-Fi。",
  "A hiking club wants to see, live on a map, where each member is on a mountain trail kilometres away. Everyone carries a tracker. Which technology works out each tracker's position?",
  ["GPS", "NFC", "Bluetooth", "Wi-Fi"],
  "The Global Positioning System (GPS) works out position from satellite signals, so it suits wide outdoor areas; NFC, Bluetooth and Wi-Fi cover far too small an area, and mountains rarely have Wi-Fi.", 0)
M("x-c2-pan", 'C', 1, ['無線通訊', '網絡類型'],
  "智能手錶與口袋裏的手機以藍牙連接，組成的網絡屬於：",
  ["個人區域網絡（PAN）", "局部區域網絡（LAN）", "都會區域網絡（MAN）", "廣域網絡（WAN）"],
  "PAN 連接一個人身邊數米內的裝置，例如手錶、耳機和手機，常用藍牙。",
  "A smartwatch linked by Bluetooth to the phone in your pocket forms a:",
  ["personal area network (PAN)", "local area network (LAN)", "metropolitan area network (MAN)", "wide area network (WAN)"],
  "A PAN links devices within a few metres of one person, such as a watch, earbuds and a phone, often by Bluetooth.", 0)
M("x-c2-mobility", 'C', 1, ["無線網絡", "有線與無線"],
  "學生要拿著平板電腦在學校的生態園四處走動並上網。這主要用到無線網絡的哪一項優點？",
  ["移動時仍保持連線的流動性", "延遲比有線網絡更低、更穩定", "比有線網絡更難被人偷聽", "頻寬比有線網絡的光纖更高"],
  "無線網絡最大的優點是流動性；一般而言，有線網絡的延遲較低、較安全、頻寬亦較高。",
  "Students carry tablets around the school's eco-garden and stay online. Which advantage of wireless networks matters most here?",
  ["Mobility while moving around", "Lower latency than a wired network", "Better security than a wired network", "Higher bandwidth than a wired network"],
  "The key advantage of wireless is mobility; in general a wired network has lower latency, better security and more bandwidth.", 0)
F("x-c2-dsl-line", 'C', 1, ['互聯網連線', 'DSL'],
  "DSL 寬頻利用現有的銅質 ___ 線提供上網服務。（填兩個字）",
  "DSL（數碼用戶線路）在原有的電話線上以較高頻率傳送數據，所以可同時通電話和上網。",
  "DSL broadband provides Internet access over the existing copper ___ line. (one word)",
  "DSL (digital subscriber line) sends data at higher frequencies over the existing telephone line, so calls and Internet can share it.",
  ['電話', 'telephone', 'phone', '電話線', 'telephone line', 'phone line'])
M("x-c2-speed-order", 'C', 2, ['互聯網連線'],
  "把以下寬頻連線方式由**最快至最慢**排列（一般情況下）：",
  ["FTTH > FTTC > DSL", "FTTC > FTTH > DSL", "DSL > FTTC > FTTH", "FTTH > DSL > FTTC"],
  "光纖到戶（FTTH）全程光纖最快；FTTC 最後一段用銅線，較慢；DSL 全程銅質電話線最慢。",
  "Arrange these broadband types from **fastest to slowest** (in general):",
  ["FTTH > FTTC > DSL", "FTTC > FTTH > DSL", "DSL > FTTC > FTTH", "FTTH > DSL > FTTC"],
  "Fibre to the home (FTTH) is fibre all the way and fastest; FTTC uses copper for the last part so it is slower; DSL is copper telephone line all the way and slowest.", 0)
YN("x-c2-5g-meaning", 'C', 1, ['流動網絡'],
   "判斷：「5G 網絡」中的「5G」是指網絡速度為每秒 5 Gb（5 Gbps）。",
   "錯。5G 是指第五代（5th Generation）流動（蜂窩）網絡技術，不是速度，也不是 Wi-Fi 的 5 GHz 頻段。",
   "TRUE or FALSE: the '5G' in '5G network' means the network runs at 5 gigabits per second (5 Gbps).",
   "FALSE. 5G means the fifth generation of mobile (cellular) network technology; it is not a speed, nor Wi-Fi's 5 GHz band.", False, tf=True)
M("x-c2-hotspot-public", 'C', 1, ["互聯網連線", "Wi-Fi"],
  "關於商場內的公共 Wi-Fi 熱點，以下哪一項通常是正確的？",
  ["很多人可同時連接，而且多數免費", "使用前必須自行與 ISP 簽訂合約", "只有裝有 SIM 卡的手機才可連接", "每位用戶都獲分配一條不與人共用的專線"],
  "公共熱點讓多名用戶同時上網，很多時免費或只需簡單登記；Wi-Fi 不需要 SIM 卡，用戶亦是共用同一條線路的頻寬。",
  "Which is usually true of a public Wi-Fi hotspot in a shopping mall?",
  ["Many people can connect at once, and it is often free", "You need your own contract with an ISP before using it", "Only phones with a SIM card can connect to it", "Each user gets a dedicated line not shared with others"],
  "A public hotspot lets many users get online at once, often free or with a simple sign-in; Wi-Fi needs no SIM card, and users share the bandwidth of one connection.", 0)
M("x-c2-same-ssid", 'C', 2, ['無線網絡', '漫遊'],
  "學校把全部 30 部無線接入點設定為同一個 SSID 和密碼，主要目的是：",
  ["讓裝置在不同接入點之間漫遊而無須重新連接", "把所有接入點的頻寬加起來，給一部裝置使用", "隱藏用戶的身分，保障私隱", "完全消除無線干擾"],
  "相同 SSID 和保安設定令裝置把它們視為同一個網絡，可無縫漫遊；一部裝置一次只連接一個接入點，頻寬不會相加。",
  "A school gives all 30 of its wireless access points the same SSID and password. The main purpose is:",
  ["to let devices roam between access points without reconnecting", "to add the bandwidth of all the access points together for one device", "to hide users' identities for privacy", "to remove wireless interference completely"],
  "The same SSID and security settings make devices treat them as one network, so they can roam seamlessly; a device joins one AP at a time, so bandwidth does not add up.", 0)

# ---- short questions
M("x-c2-em-waves", 'C', 1, ["無線通訊"],
  "Wi-Fi、流動網絡和藍牙主要使用哪一類電磁波傳送數據？",
  ["無線電波和微波", "紅外線和可見光", "紫外線和 X 射線", "聲波和超聲波"],
  "Wi-Fi、流動網絡和藍牙主要使用無線電波和微波；紅外線只用於短距離遙控，紫外線和 X 射線不用於通訊網絡，聲波更不是電磁波。",
  "Which kinds of electromagnetic waves do Wi-Fi, mobile networks and Bluetooth mainly use to carry data?",
  ["Radio waves and microwaves", "Infrared and visible light", "Ultraviolet and X-rays", "Sound waves and ultrasound"],
  "Wi-Fi, mobile networks and Bluetooth mainly use radio waves and microwaves; infrared is only for short-range remotes, UV and X-rays are not used for these networks, and sound is not an electromagnetic wave.", 0)
M("x-c2-freq-penetrate", 'C', 2, ["無線通訊", "頻率"],
  "三個無線系統分別使用 700 MHz、2.4 GHz 和 6 GHz。在一幢有厚混凝土牆的建築物內，哪一個訊號通常能穿透得最遠？",
  ["700 MHz", "2.4 GHz", "6 GHz"],
  "一般來說，頻率越低，電磁波穿透障礙物的能力越強；頻率越高，越容易被牆壁吸收或阻擋。",
  "Three wireless systems use 700 MHz, 2.4 GHz and 6 GHz. In a building with thick concrete walls, which signal usually gets through furthest?",
  ["700 MHz", "2.4 GHz", "6 GHz"],
  "In general, the lower the frequency, the better the wave gets through obstacles; higher frequencies are absorbed or blocked by walls more easily.", 0)
M("x-c2-roaming-use", 'C', 1, ["漫遊"],
  "Wi-Fi 漫遊對以下哪一部裝置最有用？",
  ["在校園內邊走邊通話的手機", "固定在書桌上、用網線連接的桌面電腦", "以 USB 電纜連接電腦的打印機", "安裝在伺服器室機櫃內的伺服器"],
  "漫遊讓流動裝置移動到另一接入點的覆蓋範圍時仍保持連線；固定不動的裝置不需要漫遊。",
  "Wi-Fi roaming is most useful for which device?",
  ["A phone on a call while walking round the campus", "A desktop PC fixed to a desk with a network cable", "A printer connected to a PC by a USB cable", "A server mounted in a rack in the server room"],
  "Roaming keeps a mobile device connected as it moves into another access point's area; devices that never move do not need it.", 0)
M("x-c2-roam-key", 'C', 2, ["漫遊", "無線網絡"],
  "兩部接入點都廣播 SSID「Lab-Net」，但設定了**不同**的密碼。一部手提電腦由第一部接入點的範圍走到第二部的範圍，會怎樣？",
  ["第二部 AP 不接受已存密碼，連線中斷", "可以順利漫遊，因為只需 SSID 相同", "無論訊號多弱，都會一直留在第一部 AP", "會連上第二部 AP，但會關閉加密"],
  "要順利漫遊，所有接入點除了用相同 SSID，還必須使用相同的保安設定和密鑰。",
  "Two access points both broadcast the SSID 'Lab-Net' but are set with **different** passwords. A laptop walks from the first AP's area into the second's. What happens?",
  ["Its saved password fails on the second AP, so it drops", "It roams smoothly, because only the SSID has to match", "It stays on the first AP however weak the signal gets", "It joins the second AP but with encryption switched off"],
  "For smooth roaming, every access point needs the same SSID and also the same security settings and key.", 0)
YN("x-c2-wired-no-roam", 'C', 1, ["漫遊", "有線與無線"],
  "學校課室有以網線連接的固定電腦，也有使用 Wi-Fi 的平板電腦。為漫遊作設定（所有接入點用相同 SSID 和密鑰）時，以網線連接的電腦也需要納入設定嗎？",
  "不需要。漫遊是無線裝置在不同接入點的覆蓋範圍之間切換；有線電腦經電纜實體連接，不會連接接入點，也不會在覆蓋範圍之間移動。",
  "A school has fixed PCs connected by cable and tablets on Wi-Fi. When setting up roaming (the same SSID and key on every access point), do the cabled PCs need to be included?",
  "No. Roaming is a wireless device switching between access points' coverage areas; cabled PCs are physically connected, never join an access point and never move between coverage areas.", False)
M("x-c2-nfc-use", 'C', 1, ["NFC"],
  "以下哪一項是近場通訊（NFC）的典型應用？",
  ["把手機輕觸讀卡器開門", "跑步時保持無線耳機連接", "把電影串流到客廳另一邊的電視", "在全市範圍追蹤送貨車的位置"],
  "NFC 只在約 4 厘米內運作，適合拍卡、付款和門禁；耳機用藍牙，串流到電視用 Wi-Fi，全市追蹤要用 GPS 和流動網絡。",
  "Which of these is a typical use of near-field communication (NFC)?",
  ["Tapping a phone on a reader to unlock a door", "Keeping wireless earbuds linked while jogging", "Streaming a film to a TV across the living room", "Tracking a delivery van across the whole city"],
  "NFC works only within about 4 cm, so it suits card tapping, payment and door access; earbuds use Bluetooth, streaming to a TV uses Wi-Fi, and city-wide tracking needs GPS plus a mobile network.", 0)
M("x-c2-nfc-vs-bt", 'C', 2, ["NFC", "藍牙"],
  "與藍牙相比，NFC 在技術上的一項優點是：",
  ["輕觸即可幾乎即時建立連接，無須配對", "傳送距離長得多，裝置可以相隔幾個房間", "傳送大型檔案比藍牙快得多", "可以穿過建築物的牆壁和樓層運作"],
  "NFC 輕觸便能建立連接，建立時間比藍牙配對短；但它的距離和速度都比藍牙低。",
  "Compared with Bluetooth, a technical advantage of NFC is that:",
  ["A link is made almost instantly by a tap, with no pairing", "Its range is much longer, so devices can be rooms apart", "It sends large files much faster than Bluetooth can", "It keeps working through walls and floors of a building"],
  "An NFC link is set up by a simple tap, faster than Bluetooth pairing; but its range and speed are both lower than Bluetooth's.", 0)
YN("x-c2-nfc-drone", 'C', 1, ['NFC'],
   "NFC 適合用來遙控一部在 50 米外飛行的無人機嗎？",
   "不適合。NFC 只能在數厘米內運作，遙控無人機需要較長距離的無線技術（例如 2.4 GHz 無線電）。",
   "Is NFC suitable for controlling a drone flying 50 m away?",
   "No. NFC only works over a few centimetres; flying a drone needs a longer-range radio link such as a 2.4 GHz controller.", False)
M("x-c2-cat-wired", 'C', 1, ["通訊技術", "有線與無線"],
  "以下哪一項是**有線**通訊技術？",
  ["FTTH", "LTE（4G）", "紫蜂（Zigbee）", "NFC 標籤"],
  "FTTH（光纖到戶）以光纖電纜連接住戶，是有線技術；LTE、Zigbee 和 NFC 都是無線技術。",
  "Which of these is a **wired** communication technology?",
  ["FTTH", "LTE (4G)", "Zigbee mesh", "NFC tags"],
  "FTTH (fibre to the home) connects homes with fibre-optic cable, so it is wired; LTE, Zigbee and NFC are all wireless.", 0)
M("x-c2-cat-80211", 'C', 1, ["通訊技術", "Wi-Fi"],
  "IEEE 802.11ax（Wi-Fi 6）主要用於：",
  ["手機和手提電腦連接到無線接入點", "以光纖把住戶連接到電訊機樓", "在閘機讀取非接觸式智能卡", "在手機與基站之間傳送 4G 通話"],
  "802.11 系列就是 Wi-Fi 標準，用於無線 LAN，讓流動裝置連接到接入點。",
  "IEEE 802.11ax (Wi-Fi 6) is mainly used for:",
  ["phones and laptops joining an access point", "linking homes to the telephone exchange by fibre", "reading contactless cards at a ticket gate", "carrying 4G calls between phones and base stations"],
  "The 802.11 family is the Wi-Fi standard for wireless LANs, letting mobile devices connect to access points.", 0)
M("x-c2-cat-wwan", 'C', 1, ['通訊技術', '流動網絡'],
  "以下哪一項是**無線廣域網絡**（無線 WAN）技術？",
  ["4G LTE", "藍牙", "Zigbee", "NFC"],
  "LTE 等流動網絡由營辦商的基站覆蓋整個城市甚至國家，屬無線 WAN；藍牙、Zigbee 和 NFC 只覆蓋短距離。",
  "Which of these is a **wireless WAN** technology?",
  ["4G LTE", "Bluetooth", "Zigbee", "NFC"],
  "Mobile networks such as LTE use operators' base stations to cover whole cities or countries, making them wireless WANs; Bluetooth, Zigbee and NFC are short-range.", 0)
M("x-c2-cat-rfid", 'C', 2, ['通訊技術', 'RFID'],
  "貨倉的卡板貼上標籤，卡板經過裝卸區閘口時，數米外的讀取器便會自動記錄它們，無須逐一掃描。這使用了：",
  ["RFID", "NFC", "藍牙", "LTE"],
  "RFID 讀取器可在數米外同時讀取多個標籤，無須直線視野或人手掃描；NFC 只在數厘米內運作。",
  "Pallets in a warehouse carry tags; as they pass through the loading-dock gate, a reader several metres away logs them automatically, with no scanning by hand. This uses:",
  ["RFID", "NFC", "Bluetooth", "LTE"],
  "RFID readers can read many tags several metres away at once, without line of sight or manual scanning; NFC only works within a few centimetres.", 0)
M("x-c2-wireless-adv", 'C', 1, ["有線與無線"],
  "某課室要增加 40 部平板電腦上網。為甚麼用無線網絡比有線網絡容易？",
  ["增加裝置時不用另外鋪設網線", "無線網絡一定比有線網絡安全", "無線網絡的頻寬一定比網線高", "無線訊號完全不受牆壁影響"],
  "無線網絡容易擴展、安裝簡單、省去佈線成本，並提供流動性；但它不一定比有線更安全、更快或更穩定。",
  "A classroom is adding 40 tablets to the network. Why is wireless easier than wired here?",
  ["No new cable is needed for each extra device", "Wireless is always more secure than wired", "Wireless always has more bandwidth than cable", "Wireless signals are never affected by walls"],
  "Wireless scales easily, installs simply, saves cabling cost and gives mobility; it is not necessarily more secure, faster or more stable than wired.", 0)
M("x-c2-wireless-disadv", 'C', 1, ["有線與無線"],
  "以下哪一項是無線網絡相對於有線網絡的缺點？",
  ["速度受牆壁和干擾影響", "增加裝置時要鋪設更多新網線", "裝置一移動就會失去連線", "不能使用加密來保護數據"],
  "無線網絡較易受干擾、速度會波動，人多時頻寬亦被瓜分；但它可用 WPA2／WPA3 加密，也支援漫遊，增加裝置亦不用佈線。",
  "Which of these is a disadvantage of a wireless network compared with a wired one?",
  ["Its speed varies with walls and interference", "Adding new devices means laying more new cables", "Devices lose the connection whenever they move", "It cannot use encryption to protect its data"],
  "Wireless is prone to interference, its speed fluctuates and bandwidth is shared out when crowded; but it can use WPA2/WPA3 encryption, supports roaming and needs no new cabling for new devices.", 0)

# ---- structured question: Wi-Fi at a community book fair (SSIDs HallNet-2.4 and HallNet-5)
M("x-c2-join-prompt", 'C', 2, ["無線網絡", "Wi-Fi"],
  "社區會堂書展提供兩個 Wi-Fi：「HallNet-2.4」（2.4 GHz）和「HallNet-5」（5 GHz）。參觀者在手機上點選「HallNet-2.4」後，最可能看到甚麼？",
  ["輸入 Wi-Fi 密碼的方格，或使用條款頁", "彈出方格要求輸入會堂路由器的 IP 地址", "彈出方格要求輸入接入點的 MAC 地址", "要求先以藍牙與接入點配對才可上網"],
  "受保護的 Wi-Fi 會要求保安密鑰（密碼），公共 Wi-Fi 亦常彈出要接受使用條款的登入頁；路由器 IP 和 MAC 地址由系統自動處理，不用用戶輸入。",
  "A community-hall book fair offers two Wi-Fi networks: 'HallNet-2.4' (2.4 GHz) and 'HallNet-5' (5 GHz). After a visitor taps 'HallNet-2.4' on their phone, what are they most likely to see?",
  ["A box for the Wi-Fi password, or a terms-of-use page", "A box asking for the IP address of the hall's router", "A box asking for the access point's MAC address", "A request to pair with the access point by Bluetooth"],
  "A protected Wi-Fi asks for the security key (password), and public Wi-Fi often pops up a sign-in page to accept the terms of use; the router's IP and MAC addresses are handled automatically.", 0)
M("x-c2-24-adv", 'C', 2, ['Wi-Fi', '頻率'],
  "一位參觀者在會堂最遠的角落，與接入點之間隔著一條混凝土柱。哪一個網絡較可能提供可用的訊號？",
  ["HallNet-2.4（2.4 GHz）", "HallNet-5（5 GHz）"],
  "2.4 GHz 頻率較低，覆蓋範圍較遠，穿透牆壁和障礙物的能力較強。",
  "A visitor is in the far corner of the hall with a concrete pillar between them and the access point. Which network is more likely to give a usable signal?",
  ["HallNet-2.4 (2.4 GHz)", "HallNet-5 (5 GHz)"],
  "2.4 GHz has a lower frequency, so it reaches further and gets through walls and obstacles better.", 0)
M("x-c2-5-adv", 'C', 2, ["Wi-Fi", "頻率"],
  "以下哪一項是 HallNet-5（5 GHz）網絡的優點？",
  ["干擾較少、可用頻道較多", "覆蓋範圍較遠，一部 AP 可覆蓋整個會堂", "較容易穿過混凝土牆和柱", "新舊手機和手提電腦都一定支援"],
  "5 GHz 頻段較少裝置使用、頻道多，干擾較少、速度較高；代價是覆蓋範圍較短、穿透力較弱。",
  "Which of these is an advantage of the HallNet-5 (5 GHz) network?",
  ["Less interference and more channels", "Longer range, so one AP can cover the whole hall", "Gets through concrete walls and pillars more easily", "Supported by every phone and laptop, old or new"],
  "The 5 GHz band is less crowded with more channels, so there is less interference and higher speed; the cost is shorter range and weaker penetration.", 0)
M("x-c2-connect-ap", 'C', 1, ["無線網絡", "網絡裝置"],
  "參觀者的手機成功連上 HallNet 後，手機的無線連接是直接連到哪一部網絡裝置？",
  ["無線接入點", "ISP 的數據機", "ISP 的路由器", "DNS 伺服器"],
  "Wi-Fi 裝置以無線方式連接到接入點（AP），再由 AP 經有線網絡把數據傳到路由器和互聯網。",
  "Once a visitor's phone has joined HallNet, which network device does the phone's wireless link go to directly?",
  ["The wireless access point", "The ISP's modem", "The router at the ISP", "The DNS server"],
  "Wi-Fi devices connect wirelessly to an access point (AP), and the AP passes their data over the wired network to the router and the Internet.", 0)
M("x-c2-time-limit", 'C', 2, ["頻寬", "Wi-Fi"],
  "會堂的 Wi-Fi 每次連線 30 分鐘後便會自動中斷。最可能的原因是：",
  ["讓眾多參觀者公平分享有限頻寬", "定時為每部手機更換 IP 地址以保障私隱", "防止手機長時間使用 Wi-Fi 而過熱", "定時清除接入點的 MAC 地址表"],
  "公共 Wi-Fi 頻寬有限，限制連線時間可管理頻寬，讓更多人公平使用。",
  "The hall Wi-Fi disconnects each user automatically after 30 minutes. The most likely reason is:",
  ["To share the limited bandwidth fairly", "To give each phone a new IP address for privacy", "To stop phones overheating from long Wi-Fi use", "To clear the access point's MAC address table"],
  "Public Wi-Fi has limited bandwidth; time limits help manage it so more people get a fair share.", 0)
M("x-c2-mobile-data", 'C', 1, ["互聯網連線", "流動網絡"],
  "一位參觀者不想用會堂的 Wi-Fi。他還可以怎樣讓手機上網？",
  ["使用流動數據（4G／5G）", "用 GPS 經衞星連接到互聯網", "用藍牙連接會堂的無線接入點", "用 NFC 輕觸接入點便可上網"],
  "手機可經 SIM 卡使用營辦商的 4G／5G 流動數據上網；GPS 只接收定位訊號，不能上網；藍牙和 NFC 都不能連接 Wi-Fi 接入點。",
  "A visitor does not want to use the hall Wi-Fi. How else can the phone get online?",
  ["Use mobile data (4G/5G) through its SIM card", "Use GPS to connect to the Internet via satellites", "Use Bluetooth to join the hall's access point", "Tap the access point with NFC to get online"],
  "The phone can get online with the operator's 4G/5G mobile data through its SIM card; GPS only receives positioning signals and gives no Internet; Bluetooth and NFC cannot join a Wi-Fi access point.", 0)
M("x-c2-qr-url", 'C', 1, ["互聯網應用"],
  "主辦單位想參觀者打開一條很長的意見表網址，但不用逐個字輸入。最好的方法是：",
  ["展示網址的 QR 碼供掃描", "改為公布伺服器的 IP 地址讓人輸入", "以藍牙配對把網址傳到每部手機", "把整條網址放進 Wi-Fi 網絡名稱"],
  "QR 碼把網址編碼成圖案，手機一掃便打開，不用輸入；IP 地址仍要連同路徑逐字輸入，SSID 有長度限制且不能直接開啟網頁。",
  "The organisers want visitors to open a very long feedback-form URL without typing it. The best way is to:",
  ["Show a QR code of the URL for visitors to scan", "Give the server's IP address instead of the URL", "Send the URL to phones over Bluetooth pairing", "Put the whole URL in the Wi-Fi network's name"],
  "A QR code stores the URL as a pattern that opens with one scan and no typing; an IP address still has to be typed with the path, and an SSID is length-limited and cannot open a page.", 0)
F("x-c2-upload-time", 'C', 3, ['頻寬', '數據傳輸'],
  "書展上 240 位參觀者同時經 HallNet 上載一張 2.5 MB 的相片，該網絡頻寬為 300 Mbps。設 1 MB = 8 Mb，不計其他開銷，理論上上載全部相片最少需要多少秒？",
  "總數據量 = 240 × 2.5 MB = 600 MB = 600 × 8 = 4800 Mb。時間 = 4800 ÷ 300 = 16 秒。",
  "At the book fair, 240 visitors each upload one 2.5 MB photo over HallNet at the same time; the network's bandwidth is 300 Mbps. Taking 1 MB = 8 Mb and ignoring overheads, what is the minimum time in seconds to upload all the photos?",
  "Total data = 240 × 2.5 MB = 600 MB = 600 × 8 = 4800 Mb. Time = 4800 ÷ 300 = 16 s.",
  ['16', '16s', '16秒'])
M("x-c2-actual-slower", 'C', 2, ["頻寬"],
  "實際上，上載相片所需的時間比上一題計算的長得多。最合理的解釋是：",
  ["300 Mbps 只是最高傳輸率", "2.4 GHz 總是只以標示速度的一半運作", "每個上載都要等上一個完成才可開始", "Mbps 是指百萬字節，所以要多花 8 倍時間"],
  "頻寬是最高傳輸率；無線干擾、數據包標頭等開銷和多人同時使用，都會令實際吞吐量低於這個數字。Mbps 是百萬位元（不是字節）每秒，上一題已按此換算。",
  "In reality the uploads took much longer than the time just calculated. Which is the best explanation?",
  ["300 Mbps is only the maximum rate", "2.4 GHz always runs at half its stated speed", "Each upload must wait until the previous one ends", "Mbps means megabytes, so it takes 8 times longer"],
  "Bandwidth is the maximum rate; wireless interference, overheads such as packet headers and many users at once all push real throughput below it. Mbps means megabits (not bytes) per second, which the calculation already used.", 0)

# ---- structured question: broadband for a small tutoring centre
M("x-c2-dsl-modem", 'C', 1, ["互聯網連線", "DSL"],
  "一間小型補習社打算用 DSL 上網。補習社內需要哪一部裝置？",
  ["DSL 數據機", "光纖網絡終端機（ONT）", "無線接入點", "插 SIM 卡的 5G 路由器"],
  "DSL 需要 DSL 數據機在電話線訊號與數碼數據之間轉換；ONT 用於光纖到戶，5G 路由器用流動網絡，接入點不是上網的必需品。",
  "A small tutoring centre plans to get online with DSL. Which device does the centre need?",
  ["A DSL modem", "An optical network terminal (ONT)", "A wireless access point", "A 5G router with a SIM card"],
  "DSL needs a DSL modem to convert between phone-line signals and digital data; an ONT is for fibre to the home, a 5G router uses the mobile network, and an access point is not needed to get online.", 0)
M("x-c2-isp-role", 'C', 1, ["互聯網連線"],
  "在 DSL 寬頻服務中，互聯網服務供應商（ISP）的角色是：",
  ["把用戶的線路連接到互聯網", "為 DSL 數據機編配獨特的 MAC 地址", "決定用戶可以瀏覽哪些網站", "為用戶的電話線供應電力"],
  "ISP 把用戶的線路接到自己的網絡，再連接互聯網，並提供 IP 地址等服務；MAC 地址由網卡製造商燒錄在硬件中。",
  "In a DSL broadband service, the role of the Internet service provider (ISP) is to:",
  ["Connect the customer's line to the Internet", "Give the DSL modem its unique MAC address", "Decide which websites the customer may visit", "Supply electrical power to the customer's line"],
  "The ISP connects the customer's line to its own network and on to the Internet, and provides services such as an IP address; MAC addresses are burned into hardware by the maker.", 0)
YN("x-c2-ftth-copper", 'C', 1, ['互聯網連線', '光纖'],
   "判斷：FTTH（光纖到戶）沿用住戶原有的銅質電話線入屋。",
   "錯。沿用銅質電話線的是 DSL；FTTH 把光纖一直鋪設到住戶單位。",
   "TRUE or FALSE: FTTH (fibre to the home) reuses the existing copper telephone line into the home.",
   "FALSE. DSL is the one that reuses copper telephone lines; FTTH runs optical fibre all the way into the home.", False, tf=True)
M("x-c2-fttc-ftth-same", 'C', 1, ["互聯網連線", "光纖"],
  "FTTC 和 FTTH 有甚麼共通點？",
  ["兩者都有一段使用光纖", "兩者都把光纖一直鋪到住戶家中", "兩者全程都沿用銅質電話線", "兩者都經街道機櫃入屋"],
  "FTTC（光纖到街道機櫃）和 FTTH（光纖到戶）都以光纖作為連接的一部分，分別只在於光纖鋪到哪裏。",
  "What do FTTC and FTTH have in common?",
  ["Both use fibre for part of the path", "Both run fibre right into the customer's home", "Both reuse the copper phone line all the way", "Both reach the home through a street cabinet"],
  "FTTC (fibre to the cabinet) and FTTH (fibre to the home) both use fibre for part of the link; they differ only in where the fibre ends.", 0)
F("x-c2-fttc-line", 'C', 2, ['互聯網連線', '光纖'],
  "下圖顯示三種連接電訊機樓和住戶的方式。哪一條線路代表 FTTC？（填字母）",
  "FTTC 以光纖連接到街道機櫃，最後一段由機櫃以銅線入屋，即線路 C；A 全程光纖是 FTTH，B 全程銅線是 DSL。",
  "The figure shows three ways of linking the exchange to a home. Which line shows FTTC? (letter)",
  "FTTC runs fibre to a street cabinet and copper from the cabinet into the home, which is line C; A (fibre all the way) is FTTH and B (copper all the way) is DSL.",
  ['C', 'line C', '線路C'], zfig=FIBRE['zh'], efig=FIBRE['en'])
F("x-c2-leased-name", 'C', 1, ['互聯網連線', '專線'],
  "一間銀行分行需要一條不與其他客戶共用、非常可靠的有線上網連接，即使費用較高也願意。這種連接稱為甚麼？",
  "專線（leased line）是電訊商為單一客戶專用的線路，速度穩定可靠，但費用高。",
  "A bank branch needs a very reliable wired Internet connection that is not shared with other customers, even if it costs more. What is this kind of connection called?",
  "A leased line is a carrier line dedicated to one customer: steady and reliable, but expensive.",
  ['leased line', 'leasedline', '專線', '租用專線', '租用線路'])
M("x-c2-leased-router", 'C', 1, ["專線", "網絡裝置"],
  "分行應使用哪一部裝置把它的 LAN 連接到專線？",
  ["路由器", "交換器", "無線接入點", "集線器"],
  "專線連接的是另一個網絡（ISP 或總行），需要路由器在分行 LAN 與專線之間轉發數據包；交換器和集線器只在 LAN 內轉發。",
  "Which device should the branch use to connect its LAN to the leased line?",
  ["A router", "A switch", "A wireless access point", "A hub"],
  "The leased line leads to another network (the ISP or head office), so a router must forward packets between the branch LAN and the line; switches and hubs only forward within a LAN.", 0)
YN("x-c2-leased-peak", 'C', 2, ['專線'],
   "判斷：晚上繁忙時段，專線的速度會因鄰近用戶共用頻寬而下降。",
   "錯。專線只供一個客戶專用，頻寬不與他人共用，所以速度穩定；會因共用而在繁忙時段變慢的是一般寬頻。",
   "TRUE or FALSE: at busy evening hours, a leased line slows down because neighbouring users share its bandwidth.",
   "FALSE. A leased line is dedicated to one customer and its bandwidth is not shared, so its speed stays steady; ordinary shared broadband is what slows at peak times.", False, tf=True)
M("x-c2-leased-adv", 'C', 1, ["專線"],
  "除了可靠，專線還有哪一項優點？",
  ["不與其他用戶共用，保安較高", "通常是最便宜的有線上網方式", "安裝最快，多數即日可用", "分行不需要路由器或防火牆"],
  "專線是專用的點對點連接，外人較難接觸到數據，所以較安全；但費用高、安裝時間長。",
  "Besides reliability, which is another advantage of a leased line?",
  ["More secure, as no other users share it", "Usually the cheapest wired way to get online", "Quickest to install, often working the same day", "No router or firewall is needed at the branch"],
  "A leased line is a dedicated connection that outsiders find hard to reach, so it is more secure; but it is expensive and slow to install.", 0)
M("x-c2-leased-disadv", 'C', 1, ["專線"],
  "除了費用高，專線還有哪一項缺點？",
  ["安裝及開通需時較長", "速度通常比 DSL 慢", "必須與附近其他公司共用", "繁忙時段速度大幅波動"],
  "專線要由電訊商專門鋪設和設定，安裝期通常比一般寬頻長。",
  "Besides the high cost, which is another disadvantage of a leased line?",
  ["It takes longer to install and set up", "It is usually slower than a DSL line", "It must be shared with other firms nearby", "Its speed swings a lot at busy times"],
  "A leased line has to be specially laid and configured by the carrier, so it usually takes longer to install than ordinary broadband.", 0)

# ================================================================ Chapter 3: communication software and protocols
# ---- figures for chapter 3
def fig_routes():
    pos = {'R1': (120, 130), 'R2': (240, 50), 'R3': (240, 210), 'R4': (380, 50), 'R5': (400, 200)}
    links = [('R1', 'R2', 2), ('R1', 'R3', 6), ('R2', 'R3', 2), ('R2', 'R4', 5), ('R3', 'R4', 1), ('R3', 'R5', 7), ('R4', 'R5', 2)]
    p = [line(76, 130, 98, 130), line(422, 200, 470, 200),
         box(20, 112, 56, 36, 'A', 16, stroke=GOLD, tfill=GOLD, bold=True), box(470, 182, 56, 36, 'B', 16, stroke=GOLD, tfill=GOLD, bold=True)]
    for a, b, c in links:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        p.append(line(x1, y1, x2, y2))
    for a, b, c in links:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        p.append(rect(mx - 13, my - 12, 26, 24, BOX2, GOLD, rx=4, sw=1))
        p.append(text(mx, my + 5, str(c), 15, fill=GOLD, bold=True))
    for n, (x, y) in pos.items():
        p.append('<circle cx="%g" cy="%g" r="22" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, BOX, BLUE))
        p.append(text(x, y + 5, n, 14, bold=True))
    return svg(540, 250, *p)


def fig_packets(lang):
    zh = lang == 'zh'
    title, lab = ('到達電腦 B 的次序 →', '序號 %d') if zh else ('Order of arrival at computer B →', 'Seq %d')
    data = {1: '47', 2: '09', 3: '15', 4: '82'}
    p = [text(20, 24, title, 15, 'start', bold=True)]
    for i, seq in enumerate((3, 1, 4, 2)):
        x = 20 + i * 128
        p.append(rect(x, 40, 112, 84, BOX2))
        p.append(rect(x, 40, 112, 32, BOX))
        p.append(text(x + 56, 62, lab % seq, 15, fill=GOLD, bold=True))
        p.append(text(x + 56, 108, data[seq], 20, mono=True, bold=True))
    return svg(540, 140, *p)


def fig_rtable(lang):
    zh = lang == 'zh'
    hd = ['目的地網絡', '介面'] if zh else ['Destination network', 'Interface']
    rows = [hd, ['172.16.0.0/16', 'eth0'], ['172.18.0.0/16', 'eth1'], ['10.0.0.0/8', 'eth2'],
            ['0.0.0.0/0（預設）' if zh else '0.0.0.0/0 (default)', 'eth3']]
    title = '路由器 R 的路由表' if zh else "Router R's routing table"
    return svg(460, 230, text(230, 22, title, 15, bold=True), table(45, 36, [240, 130], 36, rows, mono_cols=(0, 1)))


ROUTES = fig_routes()
PACKETS = {l: fig_packets(l) for l in ('zh', 'en')}
RTABLE = {l: fig_rtable(l) for l in ('zh', 'en')}

# ---- multiple-choice items
F("x-c3-packet-unit", 'C', 1, ['TCP/IP', '數據包'],
  "檔案經互聯網傳送時，會被分拆成很多小單位，每個單位都附有載有地址等資料的標頭。這些單位稱為甚麼？",
  "數據包（packet）是在網絡上傳送的數據單位，由標頭（地址、序號等）和數據組成。",
  "When a file is sent over the Internet, it is split into many small units, each with a header holding addresses and other details. What are these units called?",
  "A packet is a unit of data sent over a network, made of a header (addresses, sequence number and so on) and the data itself.",
  ['packet', 'packets', 'data packet', 'data packets', '數據包', '封包', '數據封包', '分組'])
M("x-c3-reliable", 'C', 1, ['TCP/IP', '通訊協定'],
  "同學下載一個 2 GB 的遊戲更新，每一個字節都必須完整並按次序到達。負責這件事的傳輸層協定是：",
  ["TCP", "UDP", "IP", "HTTP"],
  "TCP 以序號、確認和重傳確保數據可靠、按次序到達；UDP 不保證送達，IP 只負責尋址和路由，HTTP 是應用層協定。",
  "A student downloads a 2 GB game update; every byte must arrive complete and in order. Which transport-layer protocol takes care of this?",
  ["TCP", "UDP", "IP", "HTTP"],
  "TCP uses sequence numbers, acknowledgements and resending to deliver data reliably and in order; UDP gives no guarantee, IP only addresses and routes, and HTTP is an application-layer protocol.", 0)
M("x-c3-app-layer", 'C', 1, ['TCP/IP'],
  "在 TCP/IP 模型中，HTTP、SMTP 和 DNS 都屬於哪一層（即直接為用戶程式服務的一層）？",
  ["應用層", "傳輸層", "互聯網層", "網絡接取層"],
  "應用層直接與用戶的程式（瀏覽器、電郵程式等）互動；TCP／UDP 在傳輸層，IP 在互聯網層。",
  "In the TCP/IP model, HTTP, SMTP and DNS all belong to which layer, the one that serves user programs directly?",
  ["Application layer", "Transport layer", "Internet layer", "Network access layer"],
  "The application layer works directly with user programs such as browsers and email clients; TCP/UDP are in the transport layer and IP is in the internet layer.", 0)
YN("x-c3-ip-besteffort", 'C', 2, ['TCP/IP', '通訊協定'],
   "判斷：IP 協定會檢查每個數據包是否送達，並重新傳送遺失的數據包。",
   "錯。IP 只為數據包加上來源及目的地 IP 地址，並按地址路由，屬「盡力而為」，不保證送達；確認和重傳是 TCP 的工作。",
   "TRUE or FALSE: the IP protocol checks that every packet arrives and resends any packet that is lost.",
   "FALSE. IP only adds source and destination IP addresses and routes packets by them, on a best-effort basis with no delivery guarantee; acknowledging and resending are TCP's jobs.", False, tf=True)
M("x-c3-tcp-not-ip", 'C', 2, ['TCP/IP', '通訊協定'],
  "以下哪一項是 TCP 而不是 IP 的工作？",
  ["在接收端把分段重新排好次序", "選擇經過哪些路由器的路徑", "在數據包加上目的地 IP 地址", "把數據包送到正確的目的地網絡"],
  "TCP 負責可靠傳送：分段、編序號、確認、重傳及在接收端重組；尋址和路由屬 IP（及路由器）的工作。",
  "Which of these is a job of TCP rather than IP?",
  ["Putting received segments back in order", "Choosing the route through the routers", "Adding the destination IP address to packets", "Delivering each packet to the right network"],
  "TCP handles reliable delivery: segmenting, numbering, acknowledging, resending and reassembling at the receiver; addressing and routing belong to IP (and routers).", 0)
M("x-c3-icann", 'C', 1, ['IP 地址', '互聯網'],
  "哪一個組織統籌全球 IP 地址的分配和網域名稱系統？",
  ["ICANN", "IEEE", "W3C", "IETF"],
  "ICANN 統籌 IP 地址分配和網域名稱系統；IEEE 制定 Wi-Fi 和以太網等標準，W3C 制定網頁標準，IETF 制定 TCP/IP 等協定標準。",
  "Which organisation coordinates the allocation of IP addresses worldwide and the domain name system?",
  ["ICANN", "IEEE", "W3C", "IETF"],
  "ICANN coordinates IP address allocation and the domain name system; IEEE sets standards such as Wi-Fi and Ethernet, W3C sets web standards, and IETF writes protocol standards such as TCP/IP.", 0)
M("x-c3-ipv6-fact", 'C', 2, ['IP 地址', 'IPv6'],
  "以下哪一項關於 IPv6 的描述是正確的？",
  ["標頭可標示流量類別（優先次序）", "地址以點分十進制書寫，例如 10.0.0.1", "地址長 64 位元，是 IPv4 的兩倍", "以 MAC 地址代替 IP 地址"],
  "IPv6 標頭設有流量類別欄位，可為視像通話等流量設定優先次序；IPv6 地址長 128 位元，以十六進制和冒號書寫，仍然使用 IP 地址。",
  "Which statement about IPv6 is correct?",
  ["Its header can mark traffic class (priority)", "Its addresses are written in dotted denary, like 10.0.0.1", "Its addresses are 64 bits long, twice IPv4's length", "It uses MAC addresses instead of IP addresses"],
  "The IPv6 header has a traffic class field so traffic such as video calls can be prioritised; IPv6 addresses are 128 bits, written in hexadecimal with colons, and are still IP addresses.", 0)
F("x-c3-ipv6-group", 'C', 2, ['IP 地址', 'IPv6'],
  "IPv6 地址寫成 8 組以冒號分隔的十六進制數，例如 `2001:0db8:0000:0042:0000:8a2e:0370:7334`。每一組代表多少位元？",
  "每組有 4 個十六進制數位，每個數位 4 位元：4 × 4 = 16 位元；8 組共 128 位元。",
  "An IPv6 address is written as 8 groups of hexadecimal digits separated by colons, for example `2001:0db8:0000:0042:0000:8a2e:0370:7334`. How many bits does each group hold?",
  "Each group has 4 hex digits of 4 bits each: 4 × 4 = 16 bits; 8 groups make 128 bits.", ['16', '16bits', '16位元', '16位'])
M("x-c3-valid-ip", 'C', 2, ['IP 地址'],
  "以下哪一個是有效的 IP 地址？",
  ["2001:db8:7::1a", "172.16.300.4", "9C-4E-21-0B-77-D3", "10.1.2"],
  "`2001:db8:7::1a` 是有效的 IPv6 地址（`::` 代表一連串的 0）；IPv4 必須有 4 段，每段 0–255，所以 300 和只有 3 段的都無效；`9C-4E-…` 是 MAC 地址。",
  "Which of these is a valid IP address?",
  ["2001:db8:7::1a", "172.16.300.4", "9C-4E-21-0B-77-D3", "10.1.2"],
  "`2001:db8:7::1a` is a valid IPv6 address (`::` stands for a run of zeros); IPv4 needs 4 parts of 0-255, so 300 and a 3-part address are invalid; `9C-4E-...` is a MAC address.", 0)
F("x-c3-lowest-cost", 'C', 3, ['路徑選擇', '路由器'],
  "下圖中，每條路由器之間的連結都標示了成本（A–R1 和 R5–B 不計成本）。路由器會選擇總成本最低的路徑。由網絡 A 傳送到網絡 B 的數據包，所走路徑的總成本是多少？",
  "R1→R2→R3→R4→R5 = 2 + 2 + 1 + 2 = 7，是最低的。最少跳數的 R1→R3→R5 成本是 6 + 7 = 13；R1→R2→R4→R5 和 R1→R3→R4→R5 都是 9。",
  "In the figure, each link between routers shows its cost (A–R1 and R5–B cost nothing). Routers choose the route with the lowest total cost. What is the total cost of the route a packet takes from network A to network B?",
  "R1→R2→R3→R4→R5 = 2 + 2 + 1 + 2 = 7, the lowest. The fewest-hop route R1→R3→R5 costs 6 + 7 = 13; R1→R2→R4→R5 and R1→R3→R4→R5 both cost 9.",
  ['7'], fig=ROUTES)
M("x-c3-https-sniff", 'C', 2, ['HTTPS', '網絡保安'],
  "在咖啡店的 Wi-Fi 上，攻擊者截取了一位同學登入一個 HTTPS 網站時的數據包。攻擊者能看到甚麼？",
  ["只看到加密後的數據，看不到密碼", "看到密碼，因為 Wi-Fi 不會為它加密", "看到密碼，因為 HTTPS 只會隱藏網址", "完全看不到，因為 HTTPS 數據包無法被截取"],
  "HTTPS 以 TLS 加密瀏覽器與伺服器之間的內容。數據包仍可被截取，但內容（包括密碼）無法解讀；攻擊者最多知道連往哪部伺服器。",
  "On café Wi-Fi, an attacker captures the packets of a student logging in to an HTTPS website. What can the attacker read?",
  ["Only encrypted data, not the password", "The password, since Wi-Fi leaves it unencrypted", "The password, since HTTPS only hides the URL", "Nothing, because HTTPS packets cannot be captured"],
  "HTTPS uses TLS to encrypt everything between browser and server. The packets can still be captured, but their contents, password included, cannot be read; at most the attacker learns which server was contacted.", 0)
M("x-c3-url-not", 'C', 1, ['URL'],
  "以下哪一項通常**不是** URL 的組成部分？",
  ["用戶的登入密碼", "協定，例如 https", "伺服器的網域名稱", "檔案的路徑"],
  "URL 的格式是 協定://網域名稱（:埠號）/路徑；登入密碼絕不應放在 URL 內。",
  "Which of these is **not** normally part of a URL?",
  ["The user's login password", "The protocol, such as https", "The server's domain name", "The path to the file"],
  "A URL has the form protocol://domain name(:port)/path; a login password should never be part of a URL.", 0)
M("x-c3-valid-url", 'C', 2, ['URL'],
  "以下哪些是有效的 URL？" + code("(1) https://lib.example.edu.hk:8443/books/list.php\n(2) ftp://198.51.100.20/pub/notes.pdf\n(3) 443://lib.example.edu.hk/books/"),
  ["只有 (1) 和 (2)", "只有 (1)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "(1) 可在網域名稱後加埠號；(2) 可用 IP 地址代替網域名稱，協定也可以是 ftp；(3) 開頭必須是協定名稱，不能是埠號。",
  "Which of these are valid URLs?" + code("(1) https://lib.example.edu.hk:8443/books/list.php\n(2) ftp://198.51.100.20/pub/notes.pdf\n(3) 443://lib.example.edu.hk/books/"),
  ["(1) and (2) only", "(1) only", "(2) and (3) only", "(1), (2) and (3)"],
  "(1) may add a port number after the domain; (2) may use an IP address instead of a domain name, and ftp is a valid protocol; (3) must start with a protocol name, not a port number.", 0)
M("x-c3-dns-part", 'C', 2, ['DNS', 'URL'],
  "在 URL `https://shop.example.net/cart/view.php?id=7` 中，DNS 會把哪一部分轉換成 IP 地址？",
  ["shop.example.net", "example.net", "https://shop.example.net", "shop.example.net/cart"],
  "DNS 只翻譯完整的主機名稱（FQDN）`shop.example.net`；協定 `https://` 和路徑 `/cart/...` 由瀏覽器和伺服器處理。",
  "In the URL `https://shop.example.net/cart/view.php?id=7`, which part does DNS translate into an IP address?",
  ["shop.example.net", "example.net", "https://shop.example.net", "shop.example.net/cart"],
  "DNS translates only the full host name (FQDN) `shop.example.net`; the protocol `https://` and the path `/cart/...` are handled by the browser and server.", 0)
F("x-c3-count-domains", 'C', 3, ['網域名稱'],
  "一間單車公司使用以下主機名稱：" + code("www.lumobike.com\nshop.lumobike.com\nlumobike.com.hk\napi.dev.lumobike.com.hk\nwww.lumobike.net\nblog.lumobike.org") + "\n它共註冊了多少個網域名稱？",
  "註冊的是 lumobike.com、lumobike.com.hk、lumobike.net 和 lumobike.org，共 4 個；www、shop、api.dev、blog 都是公司自行設定的子網域，不用另外註冊。",
  "A bike company uses these host names:" + code("www.lumobike.com\nshop.lumobike.com\nlumobike.com.hk\napi.dev.lumobike.com.hk\nwww.lumobike.net\nblog.lumobike.org") + "\nHow many domain names has it registered?",
  "The registered names are lumobike.com, lumobike.com.hk, lumobike.net and lumobike.org, 4 in all; www, shop, api.dev and blog are subdomains the company sets up itself without registering.",
  ['4'])

# ---- short questions
M("x-c3-conn-oriented", 'C', 2, ['TCP/IP'],
  "TCP 是「連接導向」（connection-oriented）的協定。這是指：",
  ["雙方在傳送數據前先建立邏輯連接", "兩部電腦之間必須有實體電纜直接連接", "所有數據包都必須經同一條固定路徑", "先傳送數據，事後才檢查連接"],
  "TCP 在傳送數據前先以三向交握建立端對端的邏輯（虛擬）連接；它不需要實體直連，數據包亦可經不同路徑傳送。",
  "TCP is a 'connection-oriented' protocol. This means:",
  ["Both ends set up a logical connection before sending", "A physical cable must join the two computers directly", "All packets must travel along one fixed route", "Data is sent first and the link is checked afterwards"],
  "Before sending data, TCP sets up a logical (virtual) end-to-end connection with a three-way handshake; no direct cable is needed and packets may still take different routes.", 0)
M("x-c3-tcp-steps", 'C', 1, ['TCP/IP'],
  "以下哪一項按正確次序列出 TCP 連接的三個階段？",
  ["建立連接 → 傳送數據 → 終止連接", "傳送數據 → 建立連接 → 終止連接", "建立連接 → 終止連接 → 傳送數據", "傳送數據 → 終止連接 → 建立連接"],
  "TCP 先以三向交握建立連接，再傳送數據，最後終止（釋放）連接。",
  "Which shows the three phases of a TCP connection in the correct order?",
  ["Establish connection → transfer data → terminate connection", "Transfer data → establish connection → terminate connection", "Establish connection → terminate connection → transfer data", "Transfer data → terminate connection → establish connection"],
  "TCP first establishes the connection with a three-way handshake, then transfers data, and finally terminates (releases) the connection.", 0)
M("x-c3-ipv6-why", 'C', 1, ['IP 地址', 'IPv6'],
  "互聯網由 IPv4 轉用 IPv6 的最主要原因是：",
  ["IPv4 地址快將用盡", "IPv6 地址較容易記憶", "IPv6 不再需要路由器", "IPv6 不再需要 DNS 伺服器"],
  "IPv4 只有 32 位元（約 43 億個地址），已不敷應用；IPv6 有 128 位元，地址空間極大。IPv6 地址更難記，仍需要路由器和 DNS。",
  "The main reason the Internet is moving from IPv4 to IPv6 is that:",
  ["IPv4 addresses are running out", "IPv6 addresses are easier to remember", "IPv6 removes the need for routers", "IPv6 makes DNS servers unnecessary"],
  "IPv4 has only 32 bits (about 4.3 billion addresses), which is not enough; IPv6 has 128 bits and a vast address space. IPv6 addresses are harder to remember and still need routers and DNS.", 0)
M("x-c3-ipsec", 'C', 2, ['IPv6', '網絡保安'],
  "IPv6 在設計時已內置哪一套用來保護（加密及認證）IP 數據包的保安協定？",
  ["IPsec", "HTTPS", "WPA3", "SSH"],
  "IPsec 在網絡層為 IP 數據包加密和認證，是 IPv6 設計的一部分；HTTPS 和 SSH 在應用層，WPA3 只保護 Wi-Fi 無線連結。",
  "Which security protocol suite, for encrypting and authenticating IP packets, was built into the design of IPv6?",
  ["IPsec", "HTTPS", "WPA3", "SSH"],
  "IPsec encrypts and authenticates IP packets at the network layer and is part of IPv6's design; HTTPS and SSH work at the application layer, and WPA3 only protects the Wi-Fi radio link.", 0)
M("x-c3-ipv6-hard", 'C', 2, ['IPv6'],
  "以下哪一項是 IPv6 相對於 IPv4 的缺點？",
  ["地址很長，人手設定和排除故障較難", "可提供的地址數目比 IPv4 少", "數據包不能承載加密的 HTTPS 流量", "只能用於有線網絡，不能經 Wi-Fi 使用"],
  "IPv6 地址長 128 位元，設定和管理比 IPv4 複雜；但它的地址遠多於 IPv4，亦可經 Wi-Fi 傳送 HTTPS 等任何流量。",
  "Which of these is a disadvantage of IPv6 compared with IPv4?",
  ["Long addresses are harder to set up by hand", "It has fewer possible addresses than IPv4 does", "Its packets cannot carry encrypted HTTPS traffic", "It only works on wired networks, not over Wi-Fi"],
  "IPv6 addresses are 128 bits long, so configuring and managing them is more complex than IPv4; but there are far more addresses, and IPv6 carries any traffic, HTTPS included, over Wi-Fi.", 0)
URL3 = "`https://library.riverside.gov.au/opening-hours`"
M("x-c3-tld", 'C', 1, ['網域名稱', 'URL'],
  "考慮 URL " + URL3 + "。它的頂級網域告訴你甚麼？",
  ["網站與澳洲有關", "網站屬於政府機構", "網站的伺服器是一間圖書館", "網站使用加密連接"],
  "頂級網域是最右邊的 `.au`（澳洲的國家代碼）；`gov` 是次級網域，表示政府機構；加密連接由 `https` 顯示。",
  "Consider the URL " + URL3 + ". What does its top-level domain tell you?",
  ["The site is linked to Australia", "The site belongs to a government body", "The site's server is in a library", "The site uses an encrypted connection"],
  "The top-level domain is the rightmost `.au` (Australia's country code); `gov` is the second-level domain showing a government body; encryption is shown by `https`.", 0)
M("x-c3-sld", 'C', 1, ['網域名稱', 'URL'],
  "在同一個 URL " + URL3 + " 中，次級網域 `gov` 表示該網站：",
  ["屬於政府機構", "位於澳洲", "屬於教育機構", "屬於商業公司"],
  "`gov` 表示政府；教育機構用 `edu`，商業機構用 `com`，`.au` 才表示澳洲。",
  "In the same URL " + URL3 + ", the second-level domain `gov` shows that the site:",
  ["is run by a government body", "is located in Australia", "is an educational institution", "is a commercial company"],
  "`gov` means government; education uses `edu`, companies use `com`, and it is `.au` that shows Australia.", 0)
F("x-c3-fqdn", 'C', 2, ['網域名稱', 'URL'],
  "寫出 URL " + URL3 + " 中的完全合格網域名稱（FQDN）。",
  "FQDN 是主機名稱連同所有網域層級：`library.riverside.gov.au`，不包括協定 `https://` 和路徑 `/opening-hours`。",
  "Write down the fully qualified domain name (FQDN) in the URL " + URL3 + ".",
  "The FQDN is the host name with every domain level: `library.riverside.gov.au`, without the protocol `https://` or the path `/opening-hours`.",
  ['library.riverside.gov.au', 'library.riverside.gov.au.'])
M("x-c3-not-involved", 'C', 2, ['通訊協定', '網頁瀏覽'],
  "用戶在瀏覽器輸入 " + URL3 + " 並按 Enter。載入這個網頁時，通常**不會**用到以下哪一個協定？",
  ["SMTP", "DNS", "TCP", "HTTPS"],
  "DNS 找出伺服器的 IP 地址，TCP 建立連接，HTTPS 傳送網頁請求和回應，IP 傳送數據包；SMTP 是傳送電郵的協定。",
  "A user types " + URL3 + " into the browser and presses Enter. Which protocol is normally **not** used to load this page?",
  ["SMTP", "DNS", "TCP", "HTTPS"],
  "DNS finds the server's IP address, TCP sets up the connection, HTTPS carries the request and response, and IP carries the packets; SMTP is for sending email.", 0)
M("x-c3-routing-def", 'C', 1, ['路徑選擇'],
  "在網絡中，「路徑選擇」（routing）是指：",
  ["為數據包選擇在網絡之間傳送的路徑", "為數據包把網域名稱轉換成 IP 地址", "傳送前把數據分拆成編號的數據包", "按 MAC 地址把訊框送到正確的埠"],
  "路徑選擇是由路由器決定數據包由來源網絡到目的地網絡的最佳路徑；翻譯名稱是 DNS，分拆編號是 TCP，按 MAC 地址轉發是交換器。",
  "In networking, routing means:",
  ["Choosing the path packets take between networks", "Turning domain names into IP addresses for packets", "Splitting data into numbered packets before sending", "Sending frames to the right port by MAC address"],
  "Routing is routers deciding the best path for packets from the source network to the destination network; translating names is DNS, numbering is TCP, and forwarding by MAC address is a switch.", 0)
M("x-c3-default-route", 'C', 2, ['路徑選擇', '路由器'],
  "根據下圖路由器 R 的路由表，目的地 IP 地址是 `203.0.113.7` 的數據包會從哪一個介面送出？",
  ["eth3", "eth0", "eth1", "eth2"],
  "路由器按數據包的**目的地 IP 地址**查路由表。`203.0.113.7` 不屬於表中任何指定網絡，所以使用預設路由 `0.0.0.0/0`，經 eth3 送出。",
  "Using router R's routing table in the figure, out of which interface does a packet addressed to `203.0.113.7` leave?",
  ["eth3", "eth0", "eth1", "eth2"],
  "A router looks up the packet's **destination IP address** in its routing table. `203.0.113.7` matches none of the listed networks, so the default route `0.0.0.0/0` is used and it leaves by eth3.", 0,
  zfig=RTABLE['zh'], efig=RTABLE['en'])
YN("x-c3-same-lan", 'C', 2, ['路徑選擇', '子網'],
   "PC-A（`192.168.5.10`）把檔案傳給 PC-B（`192.168.5.40`），兩者的子網掩碼都是 `255.255.255.0`，並接在同一部交換器上。數據包必須經過路由器嗎？",
   "不需要。兩者同屬網絡 `192.168.5.0`，交換器按 MAC 地址直接轉發；只有在不同網絡之間傳送時才需要路由器作路徑選擇。",
   "PC-A (`192.168.5.10`) sends a file to PC-B (`192.168.5.40`); both use subnet mask `255.255.255.0` and plug into the same switch. Must the packets pass through a router?",
   "No. Both are on network `192.168.5.0`, so the switch delivers the frames directly by MAC address; routing is needed only between different networks.", False)
M("x-c3-protocol-why", 'C', 1, ['通訊協定'],
  "一部使用某作業系統的手機，可以開啟由另一種作業系統的伺服器提供的網頁。這主要是因為：",
  ["雙方都遵守相同的標準協定", "雙方由同一家廠商製造", "雙方獲分配相同的 IP 地址", "路由器負責在兩個作業系統之間翻譯"],
  "標準協定（例如 TCP/IP、HTTP）統一了通訊規則，令不同系統和平台都能可靠地交換數據。",
  "A phone running one operating system can open a web page served by a server running a different one. This works mainly because:",
  ["Both follow the same standard protocols", "Both were made by the same manufacturer", "Both have been given the same IP address", "The router translates between the two OSes"],
  "Standard protocols such as TCP/IP and HTTP fix common rules, so different systems and platforms can exchange data reliably.", 0)
M("x-c3-mac-vs-ip", 'C', 2, ['MAC 地址', 'IP 地址'],
  "以下哪一項正確比較 MAC 地址和 IP 地址？",
  ["MAC 地址在本地網絡識別網卡；IP 地址在不同網絡之間定位裝置", "IP 地址在本地網絡識別網卡；MAC 地址在不同網絡之間定位裝置", "兩者都由 ISP 在每次連線時分配", "MAC 地址每加入一個網絡便改變；IP 地址燒錄在網卡內"],
  "MAC 地址由製造商燒錄在網卡，用於本地網絡內的傳送；IP 地址按所在網絡分配，用於在互聯網上識別和路由。",
  "Which statement correctly compares MAC and IP addresses?",
  ["MAC identifies a NIC on the local network; IP locates a device across networks", "IP identifies a NIC on the local network; MAC locates a device across networks", "Both are given out by the ISP each time a device connects", "MAC changes in every network joined; IP is burned into the NIC"],
  "A MAC address is burned into the NIC by its maker and used for delivery within the local network; an IP address depends on the network joined and is used to identify and route across the Internet.", 0)
YN("x-c3-multi-mac", 'C', 2, ['MAC 地址'],
   "一部手提電腦同時有以太網埠和 Wi-Fi。它擁有多於一個 MAC 地址嗎？",
   "是。每張網絡介面卡都有自己的 MAC 地址；有線和無線網卡是兩張不同的 NIC。",
   "A laptop has both an Ethernet port and Wi-Fi. Does it have more than one MAC address?",
   "Yes. Every network interface card has its own MAC address, and the wired and wireless adapters are two separate NICs.", True)

# ---- structured question: computer A sends data to computer B over the Internet
M("x-c3-packet-error", 'C', 2, ['數據包', '數據傳輸'],
  "一個 40 MB 的檔案以數據包傳送，途中有一個數據包損壞了。採用分組交換時，需要重新傳送甚麼？",
  ["只有損壞的那個數據包", "整個 40 MB 檔案", "每個數據包的標頭", "載有檔案名稱的第一個數據包"],
  "數據分拆成數據包後，可逐個偵測錯誤，只需重傳出錯的數據包，不用重傳整個數據流。",
  "A 40 MB file is sent as packets, and one packet is damaged on the way. With packet switching, what has to be sent again?",
  ["Only the damaged packet", "The whole 40 MB file", "The header of every packet", "The first packet, which holds the file name"],
  "Once data is split into packets, errors are detected packet by packet, so only the faulty packet is resent, not the whole data stream.", 0)
F("x-c3-overhead", 'C', 3, ['數據包', '數據傳輸'],
  "一則 6 000 字節的訊息被分拆成數據包，每個數據包最多載 1 000 字節數據，並另加 50 字節的標頭。總共要傳送多少字節？",
  "需要 6 000 ÷ 1 000 = 6 個數據包，每個 1 000 + 50 = 1 050 字節：6 × 1 050 = 6 300 字節。多出的 300 字節標頭就是分拆成數據包的額外開銷。",
  "A 6 000-byte message is split into packets that each carry at most 1 000 bytes of data, and every packet adds a 50-byte header. How many bytes are sent in total?",
  "It needs 6 000 ÷ 1 000 = 6 packets of 1 000 + 50 = 1 050 bytes each: 6 × 1 050 = 6 300 bytes. The extra 300 bytes of headers are the overhead of using packets.",
  ['6300', '6 300', '6,300', '6300bytes', '6300字節'])
YN("x-c3-nic-tx", 'C', 1, ['網絡裝置'],
   "判斷：在電腦內，負責把位元放到網線或無線電波上傳送和接收的，是中央處理器（CPU），而不是網絡介面卡。",
   "錯。網絡介面卡（NIC）負責經網絡媒介傳送和接收數據；CPU 只是處理數據。",
   "TRUE or FALSE: inside a computer, it is the CPU, not the network interface card, that puts bits onto the cable or radio and receives them.",
   "FALSE. The network interface card (NIC) sends and receives data over the network medium; the CPU only processes the data.", False, tf=True)
YN("x-c3-wan-trait", 'C', 1, ['廣域網絡'],
   "判斷：互聯網這類 WAN 把分佈於廣闊地理範圍的網絡連接起來，並常使用電訊商的線路。",
   "對。WAN 跨越城市、國家甚至全球，連接很多 LAN，常用電訊商提供的線路。",
   "TRUE or FALSE: a WAN such as the Internet links networks spread over a wide geographical area, often using carriers' links.",
   "TRUE. A WAN spans cities, countries or the whole world, linking many LANs, often over lines provided by telecom carriers.", True, tf=True)
M("x-c3-seq-why", 'C', 1, ['TCP/IP'],
  "電腦 A 的 TCP 為每個分段加上序號，原因是：",
  ["讓接收方排好次序並發現缺漏", "讓路由器為每個分段選擇最佳路徑", "令分段在傳送前被加密", "讓接收方知道要交給哪個應用程式"],
  "序號表示分段的次序，接收方據此重組數據，並找出遺失或重複的分段；交給哪個程式由埠號決定。",
  "TCP on computer A gives each segment a sequence number. Why?",
  ["So the receiver can order segments and spot gaps", "So routers can choose the best route for each one", "So each segment is encrypted before it is sent", "So the receiver knows which application gets it"],
  "Sequence numbers give the order of the segments, so the receiver can reassemble the data and find missing or duplicate ones; the port number decides which program gets the data.", 0)
M("x-c3-dup-seq", 'C', 2, ['TCP/IP'],
  "電腦 B 收到兩個序號相同的分段。B 的 TCP 會：",
  ["保留一個，丟棄重複的分段", "兩個都保留，令數據出現兩次", "要求 A 重新傳送整個檔案", "立即終止這個連接"],
  "序號相同表示是重複的分段（例如重傳後原本的也到達了），TCP 只保留一個。",
  "Computer B receives two segments with the same sequence number. TCP on B will:",
  ["Keep one and discard the duplicate", "Keep both, so the data appears twice", "Ask A to resend the whole file", "Close the connection at once"],
  "A repeated sequence number means a duplicate segment (for example, the original arrived after a resend), so TCP keeps only one.", 0)
F("x-c3-checksum", 'C', 2, ['TCP/IP', '錯誤檢查'],
  "電腦 B 的 TCP 重新計算分段標頭內的一個數值，以偵測途中損壞的數據。這個數值稱為甚麼？",
  "發送方按數據計算檢查和（checksum）並放入標頭；接收方重新計算，結果不同便知道數據已損壞。",
  "TCP on computer B recalculates a value carried in each segment's header to detect data damaged on the way. What is this value called?",
  "The sender calculates a checksum from the data and puts it in the header; the receiver recalculates it, and a mismatch shows the data was damaged.",
  ['checksum', 'check sum', '檢查和', '校驗和', '核對和'])
M("x-c3-lost-seg", 'C', 2, ['TCP/IP'],
  "電腦 A 的 TCP 傳送了一個分段，但計時器到期前一直沒有收到確認（ACK）。TCP 會怎樣做？",
  ["重新傳送該分段", "略過它，繼續傳送下一個分段", "由頭重新傳送整個檔案", "要求路由器找回該分段"],
  "沒有確認表示分段可能遺失，TCP 會重傳該分段；這是偵測及處理遺失數據包的錯誤控制機制。",
  "TCP on computer A sends a segment but gets no acknowledgement (ACK) before its timer runs out. What does TCP do?",
  ["Resend that segment", "Skip it and send the next segment", "Resend the whole file from the start", "Ask the router to find the segment"],
  "No acknowledgement means the segment was probably lost, so TCP resends it; this is the error-control mechanism for lost packets.", 0)
F("x-c3-reassemble", 'C', 2, ['TCP/IP', '數據包'],
  "下圖的分段按圖中次序（由左至右）到達電腦 B。B 的 TCP 重組後交給應用程式的數據是甚麼？（只寫數字）",
  "TCP 按序號 1、2、3、4 重組：47、09、15、82，即 47091582。",
  "The segments in the figure arrive at computer B in the order shown (left first). After reassembly, what data does TCP on B pass to the application? (digits only)",
  "TCP reassembles them by sequence number 1, 2, 3, 4: 47, 09, 15, 82, giving 47091582.",
  ['47091582'], zfig=PACKETS['zh'], efig=PACKETS['en'])
M("x-c3-ip-header", 'C', 1, ['TCP/IP', 'IP 地址'],
  "電腦 A 的 IP 會在每個數據包的標頭加入哪兩項資料？",
  ["來源及目的地 IP 地址", "來源及目的地 MAC 地址", "用戶的名稱和密碼", "網域名稱和檔案路徑"],
  "IP 標頭載有來源和目的地 IP 地址，供路由器轉發；MAC 地址屬於數據鏈結層的訊框標頭，每經一個路由器便會更換。",
  "Which two items does IP on computer A put in the header of each packet?",
  ["Source and destination IP addresses", "Source and destination MAC addresses", "The user's name and password", "The domain name and the file path"],
  "The IP header carries the source and destination IP addresses for routers to use; MAC addresses belong to the link-layer frame header and change at every router.", 0)

# ---- structured question: an online ticketing site at https://tickets.example.com/
M("x-c3-tcp-reliable", 'C', 2, ['TCP/IP'],
  "售票網站 `https://tickets.example.com/` 依靠 TCP 可靠地傳送數據。以下哪一組 TCP 功能令傳送變得可靠？",
  ["序號和確認（ACK）機制", "網域名稱查詢和快取結果", "為分段加密和壓縮", "MAC 地址和交換器的地址表"],
  "TCP 把數據分段並加上序號，接收方回覆確認；遺失的分段會重傳，次序錯亂的會重新排列。",
  "A ticketing site at `https://tickets.example.com/` relies on TCP to deliver data reliably. Which pair of TCP features makes delivery reliable?",
  ["Sequence numbers and acknowledgements", "Domain-name lookups and cached results", "Encryption and compression of segments", "MAC addresses and a switch's address table"],
  "TCP splits data into numbered segments and the receiver acknowledges them; lost segments are resent and out-of-order ones are put back in order.", 0)
M("x-c3-ip-delivery", 'C', 2, ['IP 地址', 'TCP/IP'],
  "IP 怎樣幫助每個數據包到達售票網站的伺服器？",
  ["數據包載有獨特的目的地 IP 地址，供路由器轉發", "每個數據包都送到所有電腦，只有該伺服器會保留", "每個數據包載有網域名稱，由路由器查找", "每個數據包都沿一條鋪到伺服器的固定電纜傳送"],
  "每部裝置都有獨特的 IP 地址；數據包的標頭載有目的地 IP 地址，路由器據此逐站轉發，直到到達伺服器。",
  "How does IP help each packet reach the ticketing site's server?",
  ["Each packet carries a unique destination IP address used by routers", "Each packet is sent to every computer, and only the server keeps it", "Each packet carries the domain name, which routers look up", "Each packet follows a fixed cable laid all the way to the server"],
  "Every device has a unique IP address; each packet's header holds the destination IP address, and routers forward it hop by hop until it reaches the server.", 0)
M("x-c3-rtable", 'C', 2, ['路徑選擇', '路由器'],
  "下圖是路由器 R 的路由表。一個目的地為 `172.18.4.25` 的數據包到達 R，R 會從哪一個介面把它送出？",
  ["eth1", "eth0", "eth2", "eth3"],
  "`172.18.4.25` 屬於網絡 `172.18.0.0/16`，所以經 eth1 送出。路由表記錄各目的地網絡應經哪條路徑轉發；只有沒有其他項目符合時才用預設路由。",
  "The figure shows router R's routing table. A packet for `172.18.4.25` arrives at R. Out of which interface does R send it?",
  ["eth1", "eth0", "eth2", "eth3"],
  "`172.18.4.25` is in network `172.18.0.0/16`, so it leaves by eth1. A routing table records which path to use for each destination network; the default route is used only when nothing else matches.", 0,
  zfig=RTABLE['zh'], efig=RTABLE['en'])
M("x-c3-https-card", 'C', 1, ['HTTPS', '網絡保安'],
  "顧客要在售票網站輸入信用卡號碼。為甚麼網站必須使用 HTTPS 而不是 HTTP？",
  ["加密瀏覽器與伺服器之間的數據", "它令網頁載入速度比 HTTP 快得多", "它讓瀏覽器可以略過 DNS 查詢", "它會檢查信用卡是否有足夠信用額"],
  "HTTPS 以 TLS 加密瀏覽器與伺服器之間傳送的數據，防止信用卡號碼在途中被竊取或篡改；它不會令網頁更快，也不會略過 DNS。",
  "Customers type credit card numbers into the ticketing site. Why must it use HTTPS rather than HTTP?",
  ["It encrypts data between browser and server", "It makes pages load much faster than HTTP", "It lets the browser skip the DNS lookup step", "It checks that the card has enough credit"],
  "HTTPS uses TLS to encrypt data between browser and server, so card numbers cannot be stolen or altered on the way; it does not speed pages up or skip DNS.", 0)
M("x-c3-dns-lookup", 'C', 1, ['DNS'],
  "顧客打開售票網站時，DNS 會被查詢以下哪一項？",
  ["tickets.example.com 的 IP 地址", "顧客自己網卡的 MAC 地址", "路由器之間的最佳路徑", "顧客已儲存的登入密碼"],
  "DNS 把人類易記的網域名稱轉換成電腦使用的 IP 地址；MAC 地址、路由和密碼都與 DNS 無關。",
  "When a customer opens the ticketing site, what is DNS asked to look up?",
  ["The IP address of tickets.example.com", "The MAC address of the customer's own NIC", "The best route between the routers", "The customer's saved login password"],
  "DNS turns easy-to-remember domain names into the IP addresses computers use; MAC addresses, routes and passwords have nothing to do with DNS.", 0)
M("x-c3-v6-legacy", 'C', 2, ['IPv6'],
  "公司把網絡轉為只用 IPv6 後，一部舊網絡打印機便無法連接。最可能的原因是：",
  ["它的韌體只支援 IPv4", "它的 MAC 地址太短，不適用於 IPv6", "IPv6 不能傳送打印工作", "它的網線必須換成光纖"],
  "由 IPv4 過渡到 IPv6 的主要挑戰是相容性：部分舊設備和軟件不支援 IPv6，需要更新韌體、更換設備或同時運行兩種協定（雙堆疊）。",
  "After the company moves to an IPv6-only network, an old network printer can no longer be reached. The most likely reason is:",
  ["Its firmware supports IPv4 only", "Its MAC address is too short for IPv6", "IPv6 cannot carry print jobs", "Its cable must be replaced with fibre"],
  "The main challenge in moving from IPv4 to IPv6 is compatibility: some older devices and software do not support IPv6, so they need new firmware, replacement, or running both protocols (dual stack).", 0)
M("x-c3-gateway-first", 'C', 3, ['網絡設定', '路由器'],
  "一部電腦的設定是 IP 地址 `192.168.20.15`、子網掩碼 `255.255.255.0`、預設閘道 `192.168.20.1`。它要傳送數據包到 `8.8.4.4`，首先會把訊框送到哪裏？",
  ["經交換器送到預設閘道 192.168.20.1", "只經交換器直接送到 8.8.4.4", "以廣播送到 LAN 內所有裝置", "送到交換器本身的 IP 地址作路由"],
  "`8.8.4.4` 不在 `192.168.20.0` 網絡內，所以要交給預設閘道（路由器）轉發到其他網絡；交換器只按 MAC 地址在 LAN 內轉送訊框。",
  "A computer is set with IP address `192.168.20.15`, subnet mask `255.255.255.0` and default gateway `192.168.20.1`. To send a packet to `8.8.4.4`, where does it send the frame first?",
  ["To the gateway 192.168.20.1, via the switch", "Straight to 8.8.4.4 through the switch alone", "To every device on the LAN as a broadcast", "To the switch's own IP address for routing"],
  "`8.8.4.4` is not on network `192.168.20.0`, so the packet goes to the default gateway (router) to be forwarded to other networks; the switch only moves frames within the LAN by MAC address.", 0)

# ================================================================ Chapter 4: Internet services and applications
# ---- figure for chapter 4
def fig_email(lang):
    zh = lang == 'zh'
    labs = ['寄件人', '收件人', '副本', '密件副本', '主旨'] if zh else ['From', 'To', 'Cc', 'Bcc', 'Subject']
    vals = ['文迪', '家健', '莉莉、安瑪', '碧雅', '機械人學會參觀'] if zh else ['Mandy', 'Kin', 'Lily, Omar', 'Priya', 'Robotics club visit']
    p = [rect(20, 10, 420, 214, BOX2), rect(20, 10, 420, 36, BOX), text(36, 34, '新郵件' if zh else 'New message', 15, 'start', bold=True)]
    for i, (l, v) in enumerate(zip(labs, vals)):
        y = 46 + i * 35
        if i: p.append(line(20, y, 440, y, 'currentColor', 0.6))
        p.append(text(36, y + 23, l, 15, 'start', GOLD, True))
        p.append(text(150, y + 23, v, 15, 'start'))
    return svg(460, 234, *p)


EMAIL = {l: fig_email(l) for l in ('zh', 'en')}

# ---- multiple-choice items
M("x-c4-search-engine", 'C', 1, ['互聯網服務', '搜尋器'],
  "哪一種工具專門用來在互聯網上找出含有指定關鍵字的網頁？",
  ["搜尋器", "瀏覽器", "網頁伺服器", "域名伺服器"],
  "搜尋器按關鍵字在其索引中找出相關網頁；瀏覽器負責顯示網頁，網頁伺服器提供網頁，域名伺服器把網域名稱轉換成 IP 地址。",
  "Which tool is designed to find web pages on the Internet that contain given keywords?",
  ["Search engine", "Web browser", "Web server", "Domain name server"],
  "A search engine looks up keywords in its index to find relevant pages; a browser displays pages, a web server serves them, and a domain name server turns names into IP addresses.", 0)
M("x-c4-rank-factor", 'C', 2, ['搜尋器'],
  "以下哪一項因素**最不可能**令網頁在搜尋結果中的排名上升？",
  ["網頁的背景顏色", "與搜尋相符的關鍵字", "網頁最近更新的時間", "網頁在手機上的載入速度"],
  "搜尋器排名會考慮關鍵字相關性、內容是否新近、載入速度和用戶體驗等；背景顏色與內容相關性無關。",
  "Which factor is **least** likely to raise a page's position in search results?",
  ["The page's background colour", "Keywords that match the search", "How recently the page was updated", "How fast the page loads on phones"],
  "Search ranking weighs keyword relevance, freshness, loading speed and user experience; the background colour says nothing about relevance.", 0)
M("x-c4-adv-search", 'C', 1, ['搜尋器'],
  "搜尋器的進階搜尋通常**不能**設定以下哪一項？",
  ["網頁作者的年齡", "檔案類型，例如 PDF", "網頁的語言", "網頁的更新日期"],
  "進階搜尋可限定語言、地區、檔案類型、日期和網站等；搜尋器並不知道作者的年齡。",
  "Which of these can **not** usually be set in a search engine's advanced search?",
  ["The age of the page's author", "The file type, e.g. PDF", "The language of the page", "The date the page was updated"],
  "Advanced search can limit language, region, file type, date and site; the search engine does not know an author's age.", 0)
M("x-c4-flac", 'C', 2, ['多媒體', '檔案格式'],
  "一位音樂人想在網上分享整張專輯，檔案要比 WAV 小，但音質完全不能有損失。應選用哪一種格式？",
  ["FLAC", "MP3", "WAV", "OGG Vorbis"],
  "FLAC 是無損壓縮，檔案比未壓縮的 WAV 小而音質不變；MP3 和 OGG Vorbis 都是有損壓縮。",
  "A musician wants to share an album online in files smaller than WAV but with no loss of sound quality at all. Which format should be used?",
  ["FLAC", "MP3", "WAV", "OGG Vorbis"],
  "FLAC uses lossless compression, so files are smaller than uncompressed WAV with identical sound; MP3 and OGG Vorbis are lossy.", 0)
M("x-c4-png-alpha", 'C', 1, ['多媒體', '圖像'],
  "學校標誌要放在不同顏色的網頁背景上，邊緣要有平滑的半透明效果。應選用哪一種格式？",
  ["PNG", "JPEG", "BMP", "GIF"],
  "PNG 支援 alpha 通道，可做出不同程度的半透明；GIF 只有「全透明或不透明」，邊緣會有鋸齒；JPEG 和一般 BMP 不支援透明。",
  "A school logo must sit on page backgrounds of different colours with smooth, semi-transparent edges. Which format should be used?",
  ["PNG", "JPEG", "BMP", "GIF"],
  "PNG supports an alpha channel for any level of transparency; GIF only has on/off transparency, giving jagged edges; JPEG and ordinary BMP have no transparency.", 0)
M("x-c4-plugin", 'C', 1, ['瀏覽器', '插件'],
  "安裝在瀏覽器中、為它增加額外功能（例如 PDF 檢視器）的小程式稱為：",
  ["插件", "裝置驅動程式", "曲奇", "編解碼器"],
  "插件（plug-in）為瀏覽器增加功能；驅動程式控制硬件，曲奇是網站存放在瀏覽器的小量數據，編解碼器負責壓縮和解壓縮媒體。",
  "A small add-on installed in a browser to give it extra functions, such as a PDF viewer, is called a:",
  ["plug-in", "device driver", "cookie", "codec"],
  "A plug-in adds functions to a browser; a driver controls hardware, a cookie is a small piece of data a site stores in the browser, and a codec compresses and decompresses media.", 0)
M("x-c4-not-comm", 'C', 1, ['互聯網服務'],
  "以下哪一項**不是**通訊軟件？",
  ["磁碟重組工具", "VoIP 網絡電話應用程式", "電郵程式", "討論區應用程式"],
  "電郵、網絡電話和討論區都用來與他人溝通；磁碟重組工具是整理硬碟的公用程式。",
  "Which of these is **not** communication software?",
  ["A disk defragmenter", "A VoIP calling app", "An email client", "A discussion forum app"],
  "Email, VoIP calls and forums are all for communicating with people; a disk defragmenter is a utility that tidies a hard disk.", 0)
M("x-c4-attach-limit", 'C', 1, ['電郵'],
  "老師嘗試以電郵附件傳送一段 300 MB 的影片，但被拒絕。最可能的原因是：",
  ["郵件伺服器限制附件大小", "電郵不能附加影片檔案", "電郵附件必須經 FTP 傳送", "電郵沒有以 HTTPS 加密"],
  "大部分郵件伺服器都限制附件大小（常見為數十 MB）；大型檔案應改用雲端儲存分享連結。",
  "A teacher tries to send a 300 MB video as an email attachment, and it is rejected. The most likely reason is:",
  ["Mail servers limit attachment size", "Video files cannot be attached to email", "Email must use FTP for any attachment", "The email was not encrypted with HTTPS"],
  "Most mail servers limit attachment size (often a few tens of MB); large files are better shared as a cloud storage link.", 0)
M("x-c4-email-valid", 'C', 1, ['電郵'],
  "以下哪一個是有效的電郵地址？",
  ["chess-club@example.org", "chess-club.example.org", "www.chess-club.example.org", "@chess-club.example.org"],
  "電郵地址的格式是 用戶名稱@網域名稱，兩部分都不可缺少；以 www 開頭的是網站主機名稱。",
  "Which of these is a valid email address?",
  ["chess-club@example.org", "chess-club.example.org", "www.chess-club.example.org", "@chess-club.example.org"],
  "An email address has the form username@domain, and neither part may be missing; a name starting with www is a web host name.", 0)
M("x-c4-forward", 'C', 2, ['電郵'],
  "文迪寄出下圖的電郵。密件副本收件人碧雅收到後，把它轉寄給心怡。除了碧雅和心怡，還有誰會知道碧雅轉寄了這封電郵？",
  ["沒有其他人", "只有文迪", "文迪和家健", "原電郵的所有人"],
  "轉寄會產生一封新電郵，只寄給新的收件人（心怡）；原寄件人和其他收件人都不會收到通知。",
  "Mandy sends the email shown. Priya, the Bcc recipient, forwards it to Sam. Besides Priya and Sam, who will know that Priya forwarded the email?",
  ["Nobody else", "Mandy only", "Mandy and Kin", "Everyone on the original email"],
  "Forwarding creates a new email sent only to the new recipient (Sam); the original sender and the other recipients are not told.", 0,
  zfig=EMAIL['zh'], efig=EMAIL['en'])
M("x-c4-bcc", 'C', 2, ['電郵'],
  "參看下圖的電郵。收件人家健、莉莉和安瑪之中，誰能看到碧雅也收到了這封電郵？",
  ["沒有人，只有寄件人文迪知道", "只有收件人家健", "副本收件人莉莉和安瑪", "家健、莉莉和安瑪全部都可以"],
  "密件副本（Bcc）的地址不會顯示給其他收件人；收件人和副本（Cc）的地址則所有人都看得到。",
  "Look at the email shown. Of the recipients Kin, Lily and Omar, who can see that Priya also received it?",
  ["None of them; only Mandy knows", "Kin only, as the main recipient", "Lily and Omar, as Cc recipients", "All of them: Kin, Lily and Omar"],
  "Bcc addresses are hidden from all other recipients; To and Cc addresses are visible to everyone.", 0,
  zfig=EMAIL['zh'], efig=EMAIL['en'])
M("x-c4-moderator", 'C', 1, ['互聯網服務', '討論區'],
  "在討論區中，以下哪一項操作通常只有版主才可以做，一般會員不可以？",
  ["刪除其他會員的帖子", "回覆主題內的帖子", "開設新的討論主題", "為有用的帖子投票"],
  "一般會員可開新主題、回覆和投票；刪除他人帖子或鎖定主題屬版主的管理權限。",
  "Which action in a discussion forum is usually reserved for moderators rather than ordinary members?",
  ["Deleting other members' posts", "Replying to a post in a thread", "Starting a new discussion thread", "Voting a helpful post up"],
  "Ordinary members can start threads, reply and vote; deleting others' posts or locking threads are moderator powers.", 0)
M("x-c4-stream-http", 'C', 2, ['串流', '通訊協定'],
  "現今大部分影片點播網站，把影片分成很多小段，經哪一個協定傳送給觀眾？",
  ["HTTP", "FTP", "SMTP", "NFC"],
  "主流的串流技術（例如 HLS、DASH）把影片切成小段，經 HTTP／HTTPS 傳送，可配合網頁伺服器和內容傳遞網絡；FTP 用於檔案傳輸，SMTP 用於電郵。",
  "Most video-on-demand sites today deliver video to viewers in many small chunks over which protocol?",
  ["HTTP", "FTP", "SMTP", "NFC"],
  "Mainstream streaming (such as HLS and DASH) cuts video into small chunks sent over HTTP/HTTPS, working with ordinary web servers and content delivery networks; FTP is for file transfer and SMTP for email.", 0)
M("x-c4-web3", 'C', 2, ['互聯網發展'],
  "以下哪一項特點屬於 Web 3.0，而不是 Web 2.0？",
  ["機器能理解數據含義的語意網", "用戶自行發布留言、相片和影片", "用戶在社交網絡上分享內容", "只由網站擁有人撰寫的唯讀網頁"],
  "Web 3.0 的重點包括語意網（機器理解數據含義）、人工智能和去中心化；用戶產生內容和社交網絡是 Web 2.0，唯讀網頁是 Web 1.0。",
  "Which feature belongs to Web 3.0 rather than Web 2.0?",
  ["A semantic web that machines can understand", "Users posting their own comments, photos and videos", "Social networks where users share content", "Read-only pages written by a site's owner"],
  "Web 3.0 centres on the semantic web (machines understanding what data means), AI and decentralisation; user-generated content and social networks are Web 2.0, and read-only pages are Web 1.0.", 0)
M("x-c4-ai-context", 'C', 2, ['互聯網發展', '搜尋器'],
  "晚上 9 時，用戶在手機搜尋「藥房」，搜尋器隨即列出附近而且仍在營業的藥房。這是哪一種情況的例子？",
  ["人工智能提供具情境感知的搜尋結果", "藥房在網頁塞滿關鍵字", "瀏覽器插件讀取 GPS 位置", "純粹按網頁受歡迎程度排列結果"],
  "搜尋器的人工智能結合位置、時間等情境，理解用戶的真正需要，給出具情境感知的結果；單靠關鍵字或受歡迎程度做不到。",
  "At 9 pm a user searches 'pharmacy' on a phone, and the engine lists nearby pharmacies that are still open. This is an example of:",
  ["Context-aware search results using AI", "Keyword stuffing by the pharmacies", "A browser plug-in reading the GPS", "Results ranked only by page popularity"],
  "The engine's AI combines context such as location and time to understand what the user really needs; keywords or popularity alone could not do this.", 0)
M("x-c4-smart-city", 'C', 1, ['互聯網發展', '智慧城市'],
  "以下哪一項**不是**智慧城市計劃的主要目的？",
  ["增加私家車的數量", "利用數據令公共服務更有效率", "減少能源消耗和污染", "支持創新和經濟增長"],
  "智慧城市利用數據和科技提升生活質素、可持續性和經濟發展；增加私家車數量與這些目的相反。",
  "Which of these is **not** a main aim of a smart city plan?",
  ["Raising the number of private cars", "Using data to run services efficiently", "Cutting energy use and pollution", "Supporting innovation and economic growth"],
  "A smart city uses data and technology to improve quality of life, sustainability and the economy; more private cars works against these aims.", 0)

# ---- short questions
M("x-c4-alpha", 'C', 1, ['多媒體', '圖像'],
  "支援 alpha 通道（透明通道）的圖像格式可以：",
  ["記錄每個像素的透明程度", "連同圖像儲存一段聲音", "儲存比 24 位元 RGB 更多的顏色", "儲存多個畫格成為動畫"],
  "alpha 通道為每個像素記錄透明度，可做出半透明效果（例如陰影和柔和邊緣）。",
  "An image format that supports an alpha channel can:",
  ["store how transparent each pixel is", "store a sound track with the image", "store more colours than 24-bit RGB", "store several frames as an animation"],
  "An alpha channel records a transparency level for each pixel, allowing semi-transparent effects such as shadows and soft edges.", 0)
M("x-c4-alpha-formats", 'C', 2, ['多媒體', '檔案格式'],
  "除 PNG 外，以下哪些圖像格式也可以儲存透明度（alpha 通道）？\n(1) SVG\n(2) WebP\n(3) JPEG",
  ["只有 (1) 和 (2)", "只有 (2)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "SVG 可為圖形設定透明度，WebP 支援 alpha 通道；JPEG 不支援透明。",
  "Besides PNG, which of these image formats can also store transparency (an alpha channel)?\n(1) SVG\n(2) WebP\n(3) JPEG",
  ["(1) and (2) only", "(2) only", "(2) and (3) only", "(1), (2) and (3)"],
  "SVG can set transparency on shapes and WebP supports an alpha channel; JPEG has no transparency.", 0)
YN("x-c4-png-lossless", 'C', 2, ['多媒體', '壓縮'],
   "判斷：把滿是細小文字的螢幕截圖存成 PNG，每個像素都會被準確保留；存成 JPEG 則可能令字母邊緣變得模糊。",
   "對。PNG 是無損壓縮，解壓後與原圖完全相同；JPEG 是有損壓縮，會在銳利邊緣附近產生模糊和雜點。",
   "TRUE or FALSE: saving a screenshot full of small text as PNG keeps every pixel exactly, while saving it as JPEG may blur the edges of the letters.",
   "TRUE. PNG is lossless, so it decompresses to exactly the original; JPEG is lossy and adds blur and noise around sharp edges.", True, tf=True)
M("x-c4-plugin-role", 'C', 1, ['瀏覽器', '插件'],
  "瀏覽器插件的功能是：",
  ["為瀏覽器加入本身沒有的功能", "提升用戶互聯網線路的速度", "儲存瀏覽器的歷史紀錄和曲奇", "把瀏覽器更新至較新版本"],
  "插件為瀏覽器提供額外功能，例如播放某類媒體或開啟特別檔案；它不會加快線路，也不是瀏覽器更新。",
  "The function of a browser plug-in is to:",
  ["add a function the browser lacks", "speed up the user's Internet line", "store the browser's history and cookies", "update the browser to a newer version"],
  "A plug-in gives the browser extra abilities, such as playing a certain media type or opening special files; it does not speed up the line and is not a browser update.", 0)
M("x-c4-codec", 'C', 1, ['多媒體', '編解碼器'],
  "一段影片因為缺少合適的編解碼器（codec）而無法播放。編解碼器是負責甚麼的軟件？",
  ["壓縮及解壓縮媒體數據", "把影片檔案轉換成網頁", "由伺服器更快地下載影片", "為影片加入字幕和選單"],
  "Codec = coder–decoder：把影音數據編碼（壓縮）以便儲存和傳送，播放時再解碼（解壓縮）。",
  "A video will not play because the right codec is missing. A codec is software that:",
  ["compresses and decompresses the media", "converts the video file into a web page", "downloads the video faster from the server", "adds subtitles and menus to the video"],
  "Codec = coder-decoder: it encodes (compresses) audio and video for storage and sending, and decodes (decompresses) them for playback.", 0)
M("x-c4-html5", 'C', 1, ['瀏覽器', 'HTML'],
  "為甚麼現今的瀏覽器播放影片和聲音時，已很少需要插件？",
  ["HTML5 可直接播放媒體", "影片現在都以 GIF 儲存", "ISP 會先轉換影片才傳送", "CSS 現在可解碼所有影片格式"],
  "HTML5 的 `<video>` 和 `<audio>` 標籤讓瀏覽器原生播放多媒體，配合瀏覽器內置的編解碼器，減少了對插件的需要。",
  "Why do modern browsers rarely need a plug-in to play video and audio?",
  ["HTML5 can play media natively", "Videos are now saved as GIF files", "ISPs convert videos before sending", "CSS now decodes all video formats"],
  "HTML5's `<video>` and `<audio>` tags let the browser play media natively with its built-in codecs, so plug-ins are rarely needed.", 0)
YN("x-c4-plugin-risk", 'C', 2, ['瀏覽器', '網絡保安'],
   "判斷：瀏覽器插件經常出現保安漏洞，這是很多瀏覽器停止支援插件的原因之一。",
   "對。插件可直接存取系統資源，常被攻擊者利用；加上 HTML5 已原生支援多媒體，瀏覽器便逐步停止支援插件。",
   "TRUE or FALSE: browser plug-ins have often had security holes, which is one reason many browsers stopped supporting them.",
   "TRUE. Plug-ins could reach system resources and were often exploited; with HTML5 handling media natively, browsers phased them out.", True, tf=True)
M("x-c4-thread", 'C', 1, ['互聯網服務', '討論區'],
  "討論區通常把對話組織成：",
  ["主題：一個帖子加上其他人的回覆", "每位會員各自的即時語音頻道", "一對一的私人電郵", "按時間排列的單一聊天訊息流"],
  "討論區以主題（thread）組織：有人開帖，其他人隨時回覆，內容會長期保存。",
  "A discussion forum usually organises conversations into:",
  ["threads: a topic post plus replies", "live voice channels for each member", "private one-to-one emails", "a single chat stream in time order"],
  "A forum is organised into threads: someone starts a topic and others reply whenever they like, and the posts stay available.", 0)
M("x-c4-chat-adv", 'C', 1, ['互聯網服務'],
  "與討論區相比，網上聊天的主要優點是：",
  ["回覆幾乎即時，可實時交談", "帖子按主題整齊保存多年", "會員可在幾天後才隨時回覆", "每則訊息都先由版主審查"],
  "網上聊天是即時通訊，雙方可以快速來回交談；按主題保存和隨時回覆是討論區的特點。",
  "Compared with a discussion forum, the main advantage of online chat is that:",
  ["replies come almost instantly, in real time", "posts stay neatly sorted by topic for years", "members can reply whenever they like, days later", "every message is checked by a moderator first"],
  "Online chat is instant, so people can go back and forth quickly; keeping posts by topic and replying days later are features of forums.", 0)
M("x-c4-comm-choice", 'C', 1, ['互聯網服務'],
  "一班同學想與日本的姊妹學校實時面對面交談。最適合的方式是：",
  ["視像會議", "附有附件的電郵", "討論區", "共享網誌"],
  "視像會議提供實時的影像和聲音；電郵、討論區和網誌都不是實時面對面的溝通。",
  "A class wants to talk face to face, in real time, with a partner school in Japan. Which is most suitable?",
  ["Video conferencing", "Email with attachments", "A discussion forum", "A shared blog"],
  "Video conferencing gives live video and sound; email, forums and blogs are not real-time face-to-face communication.", 0)
M("x-c4-webcast", 'C', 1, ['串流'],
  "以下哪一項使用了**即時**影像串流？",
  ["在網上直播畢業典禮", "把錄好的演講影片以電郵傳送", "把演講影片上載到雲端儲存", "下載演講影片稍後觀看"],
  "網上直播（webcasting）和視像會議都把影像邊拍邊傳送給觀眾；電郵、上載和下載都要先傳送整個檔案。",
  "Which of these uses **live** video streaming?",
  ["Webcasting a speech day live online", "Emailing a recorded speech as a file", "Uploading a speech video to cloud storage", "Downloading a speech video to watch later"],
  "Webcasting and video conferencing send video to viewers as it is captured; emailing, uploading and downloading all move the whole file first.", 0)
M("x-c4-stream-storage", 'C', 2, ['串流'],
  "一部手機只剩 1 GB 儲存空間，為甚麼仍可以串流觀看一套 3 GB 的電影？",
  ["數據邊收邊播，不會儲存整個檔案", "電影傳送前會先壓縮至少於 1 GB", "電影會改為儲存在 SIM 卡內", "系統會刪除其他應用程式騰出空間"],
  "串流把數據邊接收邊播放，只暫存（緩衝）一小段，不用等整個檔案下載完，也不用儲存整個檔案。",
  "A phone has only 1 GB of free storage. Why can its user still watch a 3 GB film by streaming?",
  ["Data is played as it arrives, not stored whole", "The film is squeezed to under 1 GB before it is sent", "The film is stored on the SIM card instead of the phone", "Other apps are deleted to make room for it"],
  "Streaming plays data as it arrives and buffers only a short part, so there is no wait for the whole file and no need to store it all.", 0)
F("x-c4-streams", 'C', 2, ['串流', '頻寬'],
  "一條 4K 影片串流約需 15 Mbps。某家庭的可用頻寬是 50 Mbps。最多可同時流暢播放多少條這樣的串流？",
  "50 ÷ 15 ≈ 3.33，只能取整數部分：3 條（3 × 15 = 45 Mbps；第 4 條需 60 Mbps，超出頻寬）。串流需要穩定而足夠的頻寬。",
  "A 4K video stream needs about 15 Mbps. A home has 50 Mbps of usable bandwidth. At most how many such streams can play smoothly at the same time?",
  "50 ÷ 15 ≈ 3.33, so only whole streams count: 3 (3 × 15 = 45 Mbps; a fourth would need 60 Mbps). Streaming needs steady, sufficient bandwidth.",
  ['3'])
M("x-c4-smart-contract", 'C', 1, ['互聯網發展', '區塊鏈'],
  "智能合約（smart contract）是：",
  ["存於區塊鏈、會自動執行協議的程式", "以觸控筆在平板簽署並存成 PDF 的合約", "由人工智能聊天機械人替律師起草的協議", "需要銀行批核才生效的網上合約"],
  "智能合約是把協議條款寫成程式碼並存放在區塊鏈上，條件達成時便自動執行。",
  "A smart contract is:",
  ["code on a blockchain that runs an agreement itself", "a contract signed with a stylus on a tablet, saved as PDF", "an agreement drafted by an AI chatbot for a lawyer", "an online contract that needs a bank to approve it"],
  "A smart contract is an agreement written as code and stored on a blockchain; it carries itself out automatically when its conditions are met.", 0)
YN("x-c4-sc-auto", 'C', 2, ['區塊鏈'],
   "判斷：智能合約在執行每項付款前，仍需要銀行或律師批准。",
   "錯。智能合約在預設條件達成時自動執行條款，不需要中介人（例如銀行或律師）介入。",
   "TRUE or FALSE: a smart contract still needs a bank or a lawyer to approve each payment before its terms are carried out.",
   "FALSE. A smart contract carries out its terms automatically once the preset conditions are met, with no middleman such as a bank or lawyer.", False, tf=True)
M("x-c4-sc-example", 'C', 2, ['區塊鏈'],
  "以下哪一個情況最適合使用智能合約？",
  ["航班數據顯示嚴重延誤時自動退款", "截止前請朋友校對文章", "與新僱主面對面商討薪酬", "決定今晚到戲院看哪部電影"],
  "智能合約適合「條件可由數據核實、結果可自動執行」的情況，例如航班延誤保險自動賠償；需要人判斷或商討的事情不適合。",
  "Which situation suits a smart contract best?",
  ["Auto-refunding when flight data shows a long delay", "Asking a friend to proofread an essay before a deadline", "Negotiating a salary face to face with a new employer", "Choosing which film to watch at the cinema tonight"],
  "Smart contracts suit cases where a condition can be checked from data and the result carried out automatically, such as flight-delay insurance payouts; matters needing human judgement or negotiation do not fit.", 0)

# ---- structured question: a class interviews a robotics engineer by video conference
M("x-c4-vc-vs-email", 'C', 1, ['互聯網服務', '視像會議'],
  "一班同學要在網上訪問一位機械人工程師。為甚麼視像會議比電郵更適合？",
  ["問答可實時進行，即時追問", "比電郵使用更少頻寬", "會自動保存整齊的文字紀錄", "不需要任何互聯網連接也可運作"],
  "視像會議提供實時互動和即時回饋，可以即場追問；它比電郵用更多頻寬，也需要互聯網連接。",
  "A class will interview a robotics engineer online. Why does a video conference suit this better than email?",
  ["Questions and answers happen in real time", "It uses less bandwidth than an email", "It keeps a neat written record automatically", "It works without any Internet connection"],
  "A video conference gives real-time interaction and instant feedback, so follow-up questions are easy; it uses more bandwidth than email and still needs the Internet.", 0)
M("x-c4-webcam", 'C', 1, ['視像會議', '硬件'],
  "除了網絡介面卡外，桌面電腦還必須有哪一件裝置，工程師才能看到同學？",
  ["網絡攝影機", "掃描器", "繪圖板", "投影機"],
  "網絡攝影機拍攝即時影像傳送給對方（另需咪高峰傳送聲音）；掃描器只掃描文件，投影機只輸出影像。",
  "Besides a network interface card, which device must a desktop PC have so the engineer can see the student?",
  ["A webcam", "A scanner", "A graphics tablet", "A projector"],
  "A webcam captures live video to send (a microphone is needed for sound); a scanner only scans documents and a projector only displays images.", 0)
M("x-c4-screen-share", 'C', 1, ['視像會議'],
  "通話期間，工程師想讓同學看到她電腦上的一幅設計圖。她應使用哪一項功能？",
  ["屏幕分享", "全部靜音", "虛擬背景", "等候室"],
  "屏幕分享讓其他參與者看到講者的螢幕，配合檔案分享和文字聊天，有助有效溝通。",
  "During the call, the engineer wants the class to see a design drawing open on her computer. Which feature should she use?",
  ["Screen sharing", "Mute all", "Virtual background", "Waiting room"],
  "Screen sharing lets the other participants see the presenter's screen; together with file sharing and text chat, it helps communication.", 0)
M("x-c4-virtual-bg", 'C', 1, ['視像會議', '私隱'],
  "一位同學不想其他人在通話中看到他身後的房間。哪一項功能可保護他的私隱？",
  ["虛擬背景", "連同聲音分享屏幕", "即時字幕", "雲端錄影"],
  "虛擬或模糊背景可遮蓋身後環境；需要時亦可關閉鏡頭或靜音，避免洩露私人資料。",
  "A student does not want others to see the room behind him during the call. Which feature protects his privacy?",
  ["Virtual background", "Share screen with audio", "Live captions", "Cloud recording"],
  "A virtual or blurred background hides the surroundings; turning off the camera or muting also helps avoid revealing private details.", 0)
M("x-c4-meeting-pw", 'C', 1, ['視像會議', '網絡保安'],
  "哪一項功能最能阻止未獲邀請的人加入視像會議？",
  ["會議密碼", "虛擬背景", "進入時自動靜音", "即時字幕"],
  "會議密碼（配合等候室由主持人批准）只讓獲授權的人加入；端對端加密則保護通話內容不被截取。",
  "Which feature best stops uninvited people from joining the video conference?",
  ["A meeting passcode", "Virtual backgrounds", "Mute on entry", "Live captions"],
  "A meeting passcode (with a waiting room where the host admits people) lets only authorised people in; end-to-end encryption protects the call's content from interception.", 0)
M("x-c4-bitrate-factor", 'C', 2, ['串流', '視像會議'],
  "以下哪一項改變可以**減少**視像通話所需的頻寬？",
  ["把解像度降至 720p", "把幀率由 30 fps 提高至 60 fps", "完全關閉影像壓縮", "用較大的顯示器觀看"],
  "除頻寬外，串流還要考慮媒體格式、壓縮比率、解像度（幀大小）和幀率；降低解像度可減少每秒的數據量。提高幀率或關閉壓縮會增加數據量，顯示器大小則無關。",
  "Which change **reduces** the bandwidth a video call needs?",
  ["Reducing the resolution to 720p", "Raising the frame rate from 30 fps to 60 fps", "Turning off video compression completely", "Viewing the call on a larger monitor"],
  "Besides bandwidth, streaming depends on media format, compression ratio, resolution (frame size) and frame rate; lower resolution means less data per second. A higher frame rate or no compression adds data, and monitor size makes no difference.", 0)
F("x-c4-raw-video", 'C', 3, ['串流', '數據傳輸'],
  "一段**未經壓縮**的影片：640 × 360 像素、24 位元色彩、每秒 25 幀。它需要多少 Mbps 的傳輸率？（1 Mbps = 1 000 000 bps，答案取兩位小數）",
  "每幀 640 × 360 × 24 = 5 529 600 位元；每秒 × 25 = 138 240 000 位元 = 138.24 Mbps。這說明串流必須壓縮影片。",
  "An **uncompressed** video is 640 × 360 pixels, 24-bit colour, 25 frames per second. What data rate does it need in Mbps? (1 Mbps = 1 000 000 bps; give 2 decimal places)",
  "Each frame is 640 × 360 × 24 = 5 529 600 bits; × 25 per second = 138 240 000 bits = 138.24 Mbps. This is why streamed video must be compressed.",
  ['138.24', '138.24Mbps'])
M("x-c4-crypto-feature", 'C', 1, ['區塊鏈', '電子交易'],
  "與傳統貨幣相比，以下哪一項是加密貨幣的特點？",
  ["付款點對點進行，無須銀行作中介", "價值由中央銀行固定", "每枚貨幣由政府印製及追蹤", "只可在一個國家內使用"],
  "加密貨幣以區塊鏈記錄交易，去中心化、無須銀行等中介，跨境轉帳手續費通常亦較低；它不由政府或中央銀行發行或定價。",
  "Which of these is a feature of cryptocurrencies compared with traditional currency?",
  ["Payments go peer to peer with no bank needed", "Its value is fixed by the central bank", "Each coin is printed and tracked by the government", "It can only be spent inside one country"],
  "Cryptocurrencies record transactions on a blockchain: decentralised, with no intermediary such as a bank, and often lower cross-border fees; no government or central bank issues or prices them.", 0)
M("x-c4-crypto-risk", 'C', 1, ['區塊鏈', '電子交易'],
  "以下哪一項是使用加密貨幣的風險？",
  ["價值可在短時間內大幅波動", "不能匯款給海外的人", "每次付款都要經銀行批核", "交易紀錄以紙本帳簿保存"],
  "加密貨幣價格波動極大，亦可能因遺失私鑰或交易平台倒閉而損失；它可跨境轉帳，無須銀行批核，交易記錄在區塊鏈上。",
  "Which of these is a risk of using cryptocurrency?",
  ["Its value can swing sharply", "It cannot be sent to people overseas", "Every payment needs a bank's approval", "Its transactions are kept on paper ledgers"],
  "Cryptocurrency prices can be extremely volatile, and money can be lost with a lost private key or a failed exchange; it can be sent abroad without bank approval, and transactions sit on a blockchain.", 0)

# ---- structured question: researching electric buses in Seoul since 2021
M("x-c4-exact-phrase", 'C', 2, ['搜尋器'],
  "你正研究首爾自 2021 年起的電動巴士發展。哪一個搜尋只會找出包含完整詞組 electric bus charging 的網頁？",
  ["`\"electric bus charging\"`", "`electric OR bus OR charging`", "`electric -bus charging`", "`electric+bus+charging`"],
  "把詞組放在引號內，搜尋器便只找出包含整個詞組（字詞相連、次序相同）的網頁；OR 會找出含任何一個字的網頁，減號會排除 bus。",
  "You are researching electric buses in Seoul since 2021. Which search finds only pages containing the exact phrase electric bus charging?",
  ["`\"electric bus charging\"`", "`electric OR bus OR charging`", "`electric -bus charging`", "`electric+bus+charging`"],
  "Putting the phrase in quotation marks finds only pages with the whole phrase, words together and in order; OR matches any one word, and the minus sign excludes bus.", 0)
M("x-c4-date-filter", 'C', 1, ['搜尋器'],
  "你只想要 2021 年之後發布的網頁。應使用哪一項進階搜尋設定？",
  ["日期範圍", "檔案類型", "安全搜尋", "網站或網域"],
  "日期範圍可限定發布或更新時間；要只看某地區（例如韓國）的資料，則可設定地區或網站網域。",
  "You only want pages published after 2021. Which advanced search setting should you use?",
  ["Date range", "File type", "SafeSearch", "Site or domain"],
  "A date range limits when pages were published or updated; to keep only sources from one region (such as Korea), set the region or site domain.", 0)
M("x-c4-credible", 'C', 2, ['搜尋器', '資訊素養'],
  "以下哪一個來源對這個專題研習最可信？",
  ["一份 2025 年、列明出處的大學研究報告", "一則 2012 年、沒有出處的匿名討論區帖子", "一位巴士迷拍攝、有百萬點擊的影片", "電動巴士製造商網站上的廣告"],
  "評估可信度要看作者的資歷和專業、發布日期是否新近、有否列明出處，以及有否商業目的；點擊率高不代表可靠。",
  "Which source is the most credible for this project?",
  ["A 2025 university report citing its sources", "An anonymous forum post from 2012 with no sources", "A popular video by a bus fan with a million views", "An advert on the website of an electric-bus maker"],
  "Judge credibility by the author's qualifications and expertise, how recent it is, whether sources are cited, and any commercial motive; lots of views does not mean reliable.", 0)
YN("x-c4-top-result", 'C', 1, ['搜尋器', '資訊素養'],
   "判斷：在搜尋結果中排第一的網頁，一定是最可靠的資料來源。",
   "錯。排名反映相關性、受歡迎程度等，亦可能是廣告或經搜尋引擎優化（SEO）推高；仍要檢查作者、日期和出處。",
   "TRUE or FALSE: the page that appears first in the search results is always the most reliable source.",
   "FALSE. Ranking reflects relevance, popularity and more, and the top result may be an advert or pushed up by search engine optimisation (SEO); you still need to check the author, date and sources.", False, tf=True)
M("x-c4-ai-summary", 'C', 1, ['搜尋器', '人工智能'],
  "搜尋器內置的人工智能功能，主要怎樣幫助研究者？",
  ["把多個網頁的重點歸納成摘要", "保證每個答案都完全正確", "顯示更多與題目有關的廣告", "把舊網頁從互聯網上刪除"],
  "嵌入式人工智能可從多個網站收集資料並提供摘要，節省時間；但摘要可能有錯，仍要回到原始來源核實。",
  "How does an AI feature built into a search engine mainly help a researcher?",
  ["It summarises key points from several pages", "It guarantees every answer is factually correct", "It shows more adverts related to the topic", "It removes old pages from the Internet"],
  "Built-in AI gathers information from several sites and summarises it, saving time; but summaries can be wrong, so check the original sources.", 0)
F("x-c4-kb-gb", 'C', 2, ['數據單位'],
  "研習用的檔案共 8 650 000 KB。以 GB 表示是多少？（1 GB = 1024 MB，1 MB = 1024 KB，答案取兩位小數）",
  "8 650 000 ÷ (1024 × 1024) = 8 650 000 ÷ 1 048 576 ≈ 8.249… ≈ 8.25 GB。",
  "The research files total 8 650 000 KB. What is this in GB? (1 GB = 1024 MB, 1 MB = 1024 KB; give 2 decimal places)",
  "8 650 000 ÷ (1024 × 1024) = 8 650 000 ÷ 1 048 576 ≈ 8.249... ≈ 8.25 GB.",
  ['8.25', '8.25GB'])
M("x-c4-cloud-share", 'C', 1, ['雲端服務', '檔案分享'],
  "組員希望在任何裝置上都能編輯同一批檔案，並總是看到最新版本。最適合的分享方法是：",
  ["共享資料夾的雲端儲存", "互相以電郵傳送附件", "以點對點方式互傳副本", "輪流傳遞 USB 手指"],
  "雲端儲存讓組員在任何連接互聯網的裝置存取同一份檔案並實時協作；電郵附件和互傳副本會產生多個版本。",
  "The team wants everyone to edit the same files from any device and always see the latest version. Which method suits best?",
  ["Cloud storage with shared folders", "Emailing attachments to each other", "Peer-to-peer transfer of copies", "Passing a USB flash drive around"],
  "Cloud storage lets members reach the same files from any Internet-connected device and collaborate in real time; attachments and copied files create several versions.", 0)
M("x-c4-p2p-share", 'C', 2, ['點對點', '檔案分享'],
  "組員之間以點對點（P2P）方式分享檔案，優點是：",
  ["大型檔案直接在組員電腦之間傳送", "每個檔案都備份在中央伺服器", "組員的電腦都不用保持開機", "ISP 一定會為檔案掃描病毒"],
  "P2P 讓大型檔案直接在用戶之間傳送，不依賴中央伺服器，速度往往較快；但傳送時雙方電腦都要在線，也沒有中央備份。",
  "An advantage of peer-to-peer (P2P) file sharing between team members is that:",
  ["large files go straight between members' PCs", "every file is backed up on a central server", "no member's computer needs to stay switched on", "files are always checked for viruses by the ISP"],
  "P2P sends large files directly between users without relying on a central server, often faster; but both computers must be online, and there is no central backup.", 0)
M("x-c4-iot-rail", 'C', 2, ['物聯網', '智慧城市'],
  "以下哪一項是物聯網（IoT）在城市鐵路系統的應用？",
  ["列車感應器在故障前回報車輪磨損", "每個車站月台張貼的印刷時間表", "只接受硬幣的售票機", "要人手校準的車站時鐘"],
  "物聯網是指裝有感應器、經網絡傳送數據的裝置；列車感應器即時回報狀況，可預先安排維修。其餘選項都沒有連接網絡。",
  "Which of these is an Internet of Things (IoT) application in a city's railway system?",
  ["Train sensors report wheel wear before it fails", "A printed timetable on every station platform", "A ticket machine that only accepts coins", "A station clock that must be set by hand"],
  "IoT means devices with sensors that send data over a network; train sensors reporting their condition let repairs be planned early. None of the other options is networked.", 0)
M("x-c4-iot-traffic", 'C', 2, ['物聯網', '智慧城市'],
  "以下哪一項是物聯網在智慧城市道路交通的應用？",
  ["按感應器即時數據調節燈號的交通燈", "只顯示固定訊息的電子路牌", "以菲林儲存相片的測速攝影機", "沒有數據連接的離線地圖應用程式"],
  "智能交通燈經網絡接收路面感應器的即時車流數據，動態調整燈號時間；其他選項的裝置都沒有經網絡交換數據。",
  "Which of these is an IoT application in a smart city's road transport?",
  ["Traffic lights timed by live sensor data", "A road sign showing a fixed electronic message", "A speed camera that stores photos on film", "An offline map app with no data connection"],
  "Smart traffic lights receive live traffic-flow data from roadside sensors over a network and adjust their timing; none of the other devices exchanges data over a network.", 0)


if __name__ == '__main__':
    ids = [q['id'] for q in Q]
    assert len(ids) == len(set(ids)), 'duplicate ids'
    for q in Q:
        assert q['id'][:5] in ('x-c1-', 'x-c2-', 'x-c3-', 'x-c4-'), q['id']
        if q['k'] == 'm':
            assert len(q['zh']['o']) == len(q['en']['o']) and 0 <= q['a'] < len(q['zh']['o']), q['id']
        else:
            assert q['a'] and all(isinstance(a, str) for a in q['a']), q['id']
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'questions-extra3-c1.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump({'source': 'Cinderwatch workbook-aligned questions (original HKDSE ICT-style practice, written for this game)', 'count': len(Q), 'questions': Q}, f, ensure_ascii=False, indent=1)
    print('wrote', len(Q), 'questions to', out)
