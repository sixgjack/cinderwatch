#!/usr/bin/env python3
"""Workbook-aligned questions for Cinderwatch, batch 3, Compulsory Part E (Social Implications).

Every question here is ORIGINAL: written for this game in our own words, with our own numbers,
scenarios, options and diagrams. The exercise chapters of a set of HKDSE ICT workbooks (Part E,
chapters 1-3 and the integrated exercise) were used only as a checklist of which concepts and
skills to cover and at what level; no question, passage, table, figure or wording was copied.

Writes data/questions-extra3-e.json.
Ids: x-e1-... = Part E chapter 1, x-e2-... chapter 2, x-e3-... chapter 3, x-ei-... integrated exercise.
Kinds: 'm' multiple choice (a = index), 'f' fill in (a = accepted answers), yn=True two-button question.
"""
import hashlib, json, os

Q = []


def M(id, t, d, tags, zs, zo, zx, es, eo, ex, a, fig=None):
    # The game shows options in the order given, so spread the right answer over A-D with a fixed,
    # id-based rotation (stable across runs). None of these options depend on their position.
    if id in OV:
        assert a == 0, id
        zo, eo, zxa, exa = OV[id]
        zx, ex = zx + zxa, (ex + ' ' + exa) if exa else ex
    n = len(zo)
    r = int(hashlib.md5(id.encode('utf-8')).hexdigest(), 16) % n
    zo, eo, a = zo[r:] + zo[:r], eo[r:] + eo[:r], (a - r) % n
    q = {'id': id, 't': t, 'd': d, 'k': 'm', 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': a}
    _fig(q, fig); Q.append(q)


def F(id, t, d, tags, zs, zx, es, ex, a, fig=None):
    q = {'id': id, 't': t, 'd': d, 'k': 'f', 'tags': tags, 'zh': {'s': zs, 'x': zx}, 'en': {'s': es, 'x': ex}, 'a': a}
    _fig(q, fig); Q.append(q)


def YN(id, t, d, tags, zs, zx, es, ex, yes, tf=False, fig=None):
    if id in YO: zs, zx, es, ex, yes = YO[id]
    zo, eo = (['TRUE', 'FALSE'], ['TRUE', 'FALSE']) if tf else (['是', '否'], ['Yes', 'No'])
    q = {'id': id, 't': t, 'd': d, 'k': 'm', 'yn': True, 'tags': tags, 'zh': {'s': zs, 'x': zx, 'o': zo}, 'en': {'s': es, 'x': ex, 'o': eo}, 'a': 0 if yes else 1}
    _fig(q, fig); Q.append(q)


def _fig(q, fig):
    if not fig: return
    if isinstance(fig, dict): q['zh']['fig'], q['en']['fig'] = fig['zh'], fig['en']
    else: q['fig'] = fig


def code(s):
    return '\n\n```text\n' + s.strip('\n') + '\n```'


# ---- tiny SVG helpers (own diagrams only) ----
GOLD, BLUE, GREEN, RED, BG1, BG2 = '#e8b04a', '#6fb3ff', '#8fd46a', '#ff7a5a', '#1d2130', '#151925'


def svg(w, h, body):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif" font-size="14">%s</svg>' % (w, h, body)


def box(x, y, w, h, label='', stroke='currentColor', fill=BG1, size=14, sw=1.5, rx=8):
    s = '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (x, y, w, h, rx, fill, stroke, sw)
    if label: s += text(x + w / 2, y + h / 2 + size * 0.35, label, size)
    return s


def text(x, y, s, size=14, anchor='middle', fill='currentColor', weight=''):
    return '<text x="%s" y="%s" font-size="%s" text-anchor="%s" fill="%s"%s>%s</text>' % (x, y, size, anchor, fill, (' font-weight="%s"' % weight) if weight else '', s)


def arrow(x1, y1, x2, y2, stroke='currentColor'):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 8
    p1 = (x2 - L * math.cos(a - 0.45), y2 - L * math.sin(a - 0.45)); p2 = (x2 - L * math.cos(a + 0.45), y2 - L * math.sin(a + 0.45))
    return ('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="2"/><path d="M%s %s L%.1f %.1f L%.1f %.1f Z" fill="%s"/>'
            % (x1, y1, x2, y2, stroke, x2, y2, p1[0], p1[1], p2[0], p2[1], stroke))


def line(x1, y1, x2, y2, stroke='currentColor', sw=2, dash=''):
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, stroke, sw, (' stroke-dasharray="%s"' % dash) if dash else '')


def circ(x, y, r, fill=BG1, stroke='currentColor', sw=1.5):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (x, y, r, fill, stroke, sw)

YO = {
 "x-e1-fridge-iot": ("一部雪櫃的溫度只能在你站在它旁邊、按下按鈕時顯示在機身屏幕上，完全沒有連上網絡。這是物聯網的應用嗎？",
   "物聯網要求裝置連接網絡，並能傳送或接收數據；只在機身顯示的溫度不涉及網絡。",
   "A fridge shows its temperature only on its own panel when you stand beside it and press a button; it is not connected to any network. Is this an IoT application?",
   "IoT needs devices connected to a network that send or receive data; a reading shown only on the unit involves no network.", False),
 "x-e1-fridge-iot2": ("雪櫃的門沒關好時會在廚房內發出長鳴聲，但不會向廚房以外傳送任何訊息。這是否體現物聯網的「遠端即時狀態回報」？",
   "警示聲只在本地發出，沒有經網絡把狀態傳給遠方的用戶，所以不是物聯網的遠端回報。",
   "A fridge beeps in the kitchen when its door is left open but sends no message beyond the kitchen. Does this show IoT-style remote, real-time status reporting?",
   "The alarm is purely local; nothing travels over a network to a remote user, so it is not IoT reporting.", False),
 "x-e2-feet-flat": ("阿慧的座椅太高，雙腳懸空，坐久了大腿和背都很痛。把座椅調低，或加一個腳踏讓雙腳平放，是否針對問題的成因？",
   "雙腳懸空令大腿受壓、骨盆不穩；讓雙腳平放有承托，才能減輕背部負擔。",
   "Hui's chair is too high so her feet dangle, and her thighs and back ache after long sitting. Would lowering the chair or adding a footrest so her feet rest flat address the cause?",
   "Dangling feet press on the thighs and leave the pelvis unstable; flat, supported feet take the strain off the back.", True),
 "x-e2-isolation": ("小欣每個星期日用視像通話和外地的祖父母聊三十分鐘，其餘時間照常上學和參加活動。這是否屬於上網成癮？",
   "上網成癮的特徵是失去自控並影響生活；定時與親人通話、生活如常，不屬成癮。",
   "Every Sunday Mei video-calls her grandparents abroad for thirty minutes and otherwise goes to school and activities as usual. Is this Internet addiction?",
   "Addiction means loss of control that harms daily life; a regular call with family while life goes on normally is not addiction.", False),
 "x-e2-guide-health2": ("指引寫明「每 20 分鐘望向遠處約 20 秒」。這項措施主要是預防重複性勞損（RSI）嗎？",
   "這是 20-20-20 規則，用來放鬆眼肌、預防電腦視覺綜合症（CVS）；RSI 要靠休息手腕和人體工學裝置。",
   "A guideline says 'every 20 minutes look at something far away for about 20 seconds'. Is this measure mainly meant to prevent repetitive strain injury (RSI)?",
   "This is the 20-20-20 rule, which relaxes the eye muscles and prevents CVS; RSI needs wrist rest and ergonomic equipment.", False),
 "x-e2-limit-balance": ("學校設定平板每晚六時後自動鎖機。這個做法本身能解決學生長時間打字引致的手腕勞損嗎？",
   "限時減少總使用量，但手腕勞損取決於姿勢和器材，仍需人體工學裝置和適時休息。",
   "A school locks tablets automatically after 6 p.m. Does this alone solve the wrist strain students get from long typing?",
   "A time limit cuts total use, but wrist strain depends on posture and equipment, so ergonomic gear and breaks are still needed.", False),
 "x-e3-upgrade-ads": ("小傑付費升級了一款共享軟件，並因此成為該軟件的版權擁有人。這個說法正確嗎？",
   "付費只換來使用權（例如解鎖功能），版權仍屬開發者。",
   "Kit pays to upgrade a shareware program and therefore becomes the program's copyright owner. Is this correct?",
   "Payment buys the right to use (for example, unlocked features); the developer keeps the copyright.", False),
 "x-e1-bigdata-types": ("一份試算表載有 2 000 名學生的分數，格式固定，一個學期更新一次。這是否稱得上大數據？",
   "大數據在數量、速度、多樣性等方面都遠超傳統數據；2 000 筆固定格式的記錄太少。",
   "A spreadsheet holds 2 000 students' marks in a fixed format and is updated once a term. Does it count as big data?",
   "Big data far exceeds traditional data in volume, velocity and variety; 2 000 fixed-format records are far too few.", False),
 "x-e1-nlp-sentiment": ("某模型把商品相片自動分成「完好」和「損壞」兩類。這是自然語言處理的應用嗎？",
   "分析的是圖像而非人類語言，屬圖像辨識，不是 NLP。",
   "A model sorts product photos into 'intact' and 'damaged'. Is this an NLP application?",
   "It analyses images, not human language, so it is image recognition rather than NLP.", False),
}
# (id, zh options right-first, en options right-first, zh extra sentence for x, en extra sentence)
OV = {}
def O(id, zo, eo, zx='', ex=''):
    assert len(zo) == len(eo), id
    OV[id] = (zo, eo, zx, ex)

O("x-e1-pattern-spam", ["模式識別", "數據挖掘", "自然語言生成", "圖像壓縮"], ["Pattern recognition", "Data mining", "Text generation", "Image compression"],
  "數據挖掘是在大量數據中找資料，並非這題的分類能力。", "Data mining searches large data sets for information; it is not the classifying ability described here.")
O("x-e1-ai-branch", ["桌面排版軟件", "專家系統", "電腦視覺", "機械人學"], ["Desktop-publishing software", "Expert systems", "Computer vision", "Robotics"])
O("x-e1-nlp-app", ["判斷評論是讚賞還是投訴", "用相機認出路牌上的圖案", "按步數預測用戶的運動量", "把掃描文件壓縮成較細的檔案"],
  ["Judging whether a review is praise or complaint", "Recognising a sign's shape with a camera", "Predicting activity from step counts", "Compressing a scanned file to a smaller size"])
O("x-e1-rl-chess", ["強化學習", "半監督式學習", "監督式學習", "非監督式學習"], ["Reinforcement learning", "Semi-supervised learning", "Supervised learning", "Unsupervised learning"],
  "半監督式學習需要部分標籤資料；這裏的程式靠勝負回饋學習。", "Semi-supervised learning needs some labelled data; this program learns from win/loss feedback.")
O("x-e1-chatbot-tech", ["自然語言處理和機器學習", "電腦視覺和機器學習", "自然語言處理和三維打印", "物聯網和電腦視覺"],
  ["Natural language processing and machine learning", "Computer vision and machine learning", "Natural language processing and 3D printing", "IoT and computer vision"])
O("x-e1-five-v", ["可見度（Visibility）", "速度（Velocity）", "真實性（Veracity）", "多樣性（Variety）"], ["Visibility", "Velocity", "Veracity", "Variety"])
O("x-e1-datasci-aim", ["分析大量數據以取得見解", "以資料庫系統管理數據表", "以 SQL 查詢指定記錄", "把數據整理成易讀的報表"],
  ["Analysing large data sets for insight", "Managing data tables in a DBMS", "Querying chosen records with SQL", "Formatting data as readable reports"])
O("x-e1-sup-unsup-same", ["兩者都用訓練資料找出規律", "兩者都需要標籤資料", "兩者都靠獎勵和懲罰學習", "兩者都由人工逐步指導"],
  ["Both use training data to find patterns", "Both need labelled data", "Both learn from rewards and penalties", "Both are guided step by step by a human"])
O("x-e1-nlp-chatbot", ["令機械人理解語句並恰當回應", "令機械人辨認用家的樣貌", "令機械人預測用家的位置", "令機械人加快處理速度"],
  ["It lets the bot grasp sentences and reply fittingly", "It lets the bot recognise the user's face", "It lets the bot predict the user's location", "It makes the bot process data faster"])
O("x-e1-nlp-translate", ["把中文網頁自動譯成英文", "在 X 光片找出骨折位置", "計劃貨車的最短路線", "用感應器監察室溫"],
  ["Translating a Chinese page into English", "Finding a fracture on an X-ray", "Planning a truck's shortest route", "Monitoring room temperature with a sensor"])
O("x-e1-structured", ["成績資料庫的分數欄", "社交媒體的自由帖文", "家長會的錄音", "學生拍攝的短片"], ["The marks column of a results database", "Free-form social-media posts", "A recording of a parents' meeting", "A short video shot by a student"])
O("x-e1-unstructured", ["客戶服務電話的錄音", "貨品編號與價錢的價目表", "航班時間表", "銀行交易紀錄表"], ["Recordings of customer-service calls", "A price list of codes and prices", "A flight timetable", "A table of bank transactions"])
O("x-e1-veracity", ["真實性（Veracity）", "多樣性（Variety）", "速度（Velocity）", "價值（Value）"], ["Veracity", "Variety", "Velocity", "Value"],
  "Value 是數據能否帶來見解，Veracity 才是數據是否可信。", "Value is whether data gives insight; Veracity is whether the data can be trusted.")
O("x-e1-ar-edu", ["對準展品，在實物上疊出歷史說明", "戴頭盔進入完全虛擬的太空站", "用雲端軟件記錄學生的出席", "用電子書閱讀器閱讀課文"],
  ["Pointing at an exhibit to overlay notes on it", "Entering a fully virtual space station in a headset", "Logging attendance with cloud software", "Reading a text on an e-book reader"])
O("x-e1-fdm", ["熔融沉積成型（FDM）", "立體光刻（SLA）", "選擇性激光燒結（SLS）", "數碼光處理噴墨"], ["Fused deposition modelling (FDM)", "Stereolithography (SLA)", "Selective laser sintering (SLS)", "Inkjet powder binding"],
  "SLA 用光固化液態樹脂，SLS 用激光燒結粉末，物料與方式都不同。", "SLA cures liquid resin with light and SLS sinters powder with a laser; both use different materials.")
O("x-e1-3d-adv", ["能較快、較便宜地製作複雜設計", "打印出的物件比模具成品更堅固", "適合大量生產一模一樣的產品", "不需要任何數碼設計檔"],
  ["Complex designs made quicker and cheaper", "Printed objects are stronger than moulded ones", "It suits mass-producing identical items", "No digital design file is needed"])
O("x-e1-clean", ["在原圖集外加入大量虛構圖片", "移除損壞無法開啟的檔案", "刪除重複的圖片", "修正標錯的標籤"], ["Adding many invented pictures to the set", "Removing damaged unreadable files", "Deleting duplicate pictures", "Correcting wrongly tagged labels"])
O("x-e1-label-fig", ["監督式學習，因為每個圖像都有標籤", "非監督式學習，因為模型自行分辨顏色", "強化學習，因為模型會得到回饋", "半監督式學習，因為只有部分有標籤"],
  ["Supervised: every picture has a tag", "Unsupervised: the model sorts colours itself", "Reinforcement: the model gets feedback", "Semi-supervised: only some pictures are tagged"],
  "圖中每張圖都有標籤，所以不是半監督式。", "Every picture in the diagram is tagged, so it is not semi-supervised.")
O("x-e1-fridge-ai", ["用鏡頭認出食物並提示快過期", "用手機程式遙控雪櫃溫度", "分析全年用電數據作報告", "用 3D 打印製作雪櫃抽屜"],
  ["Recognising food by camera and warning of expiry", "Setting the fridge temperature from a phone app", "Reporting on a year of electricity data", "3D-printing the fridge drawers"],
  "手機遙控屬物聯網，用電報告屬數據科學。", "Phone control is IoT and the electricity report is data science.")
O("x-e1-fridge-ds", ["數據科學：分析習慣以作預測", "人工智能：認出牛奶盒上的字", "物聯網：把雪櫃連上手機", "擴增實境：在雪櫃上顯示食譜"],
  ["Data science: analysing habits to predict", "AI: reading the text on the milk carton", "IoT: connecting the fridge to a phone", "AR: showing a recipe over the fridge"])
O("x-e1-proto-adv", ["能快速製成，方便測試修改", "成本一定低過量產", "成品可直接大量出售", "可以免去所有測試"],
  ["Made fast, so it can be tested and revised", "Always costs less than mass production", "The result can be sold in bulk directly", "All testing can be skipped"])
O("x-e1-fdm-cheaper", ["機器和物料一般較便宜", "能打印更細緻的部件", "表面較光滑細膩", "不用任何支撐結構"], ["Machines and materials usually cost less", "It prints finer parts", "The surface finish is smoother", "It never needs support structures"],
  "細緻和光滑是 SLA 的優點。", "Fine detail and smooth surfaces are SLA strengths.")
O("x-e1-sla-safety", ["涉及紫外光和液態樹脂", "噴嘴溫度高達數千度", "要把粉末吸入機內", "打印時會產生大量噪音"],
  ["It involves UV light and liquid resin", "The nozzle reaches thousands of degrees", "Powder has to be drawn into the machine", "It makes a great deal of noise when printing"])
O("x-e1-qc-ai", ["以圖像辨識找出產品缺陷", "分析歷史數據預測故障", "用感應器遙距監察溫度", "按銷量預測下季需求"],
  ["Image recognition finds product defects", "Analysing past data to predict failures", "Sensors monitor temperature remotely", "Forecasting next quarter's demand from sales"],
  "預測故障屬數據科學，遙距感應屬物聯網。", "Predicting failures is data science and remote sensing is IoT.")
O("x-e1-qc-ds", ["分析生產數據預測問題或故障", "用鏡頭檢查每件成品", "令機械臂按語音指令行動", "用 AI 把缺陷圖片分類"],
  ["Analysing production data to predict faults", "Checking every item with a camera", "Moving robot arms by voice commands", "Sorting defect pictures with AI"],
  "鏡頭檢查和圖片分類屬 AI 圖像辨識。", "Camera checks and picture sorting are AI image recognition.")
O("x-e2-cvs-cause", ["連續數小時盯着屏幕，很少眨眼", "長時間坐在沒有靠背的椅上", "每天長時間打字而不休息手腕", "整天戴耳機而不調低音量"],
  ["Staring at a screen for hours, rarely blinking", "Sitting for hours on a chair with no backrest", "Typing all day without resting the wrists", "Wearing headphones all day at high volume"],
  "後三項分別引致背痛、RSI 和聽力受損。", "The other three cause back pain, RSI and hearing damage.")
O("x-e2-rsi-device", ["分體式人體工學鍵盤", "防藍光濾鏡", "可調校高度的座椅", "放大的屏幕字體"], ["A split ergonomic keyboard", "A blue-light filter", "A height-adjustable chair", "Enlarged on-screen text"],
  "濾鏡和字體針對眼睛，座椅針對背部。", "The filter and text size target the eyes and the chair targets the back.")
O("x-e2-posture-fig", ["顯示器太高，要抬頭看", "座椅太矮，雙腳懸空", "鍵盤放得太遠，手要伸直", "顯示器太近，字體太大"], ["The screen is too high, so the head tilts up", "The chair is too low, feet dangling", "The keyboard is too far, arms outstretched", "The screen is too near, text too big"])
O("x-e2-no-ergo", ["機箱內的硬碟", "辦公椅", "長期佩戴的耳機麥克風", "滑鼠"], ["A hard disk inside the case", "An office chair", "A headset worn for long periods", "A mouse"])
O("x-e2-20-20-20", ["望向約 20 呎外 20 秒", "閉眼休息 20 分鐘", "把屏幕調暗 20%", "站起來走動 20 分鐘"], ["Look about 20 feet away for 20 seconds", "Close the eyes for 20 minutes", "Dim the screen by 20 percent", "Stand and walk for 20 minutes"],
  "規則的休息只需 20 秒，目的是令眼肌放鬆。", "The break is only 20 seconds, just enough to relax the eye muscles.")
O("x-e2-back-chair", ["可調校並承托下背的座椅", "放大的屏幕字體", "加厚的護腕墊", "分體式鍵盤"], ["A chair that adjusts and supports the lower back", "Enlarged on-screen text", "A thicker wrist rest", "A split keyboard"],
  "字體針對眼睛，護腕墊和分體鍵盤針對手腕。", "Text size helps the eyes; the wrist rest and split keyboard help the wrists.")
O("x-e2-addiction-behav", ["明知影響睡眠和學業仍停不了上網", "為做功課而上網搜尋資料", "每晚用視像通話探望外地親友", "週末與朋友一起打網上遊戲兩小時"],
  ["Cannot stop going online despite lost sleep and study", "Going online to search for homework information", "Video-calling relatives abroad each evening", "Playing online games with friends for two hours on weekends"])
O("x-e2-addiction-result", ["焦慮和社交孤立", "手腕腫痛和手指麻痹", "近視度數趨向穩定", "學習時更能集中"], ["Anxiety and social isolation", "Swollen wrists and numb fingers", "Short-sight getting steadier", "Better concentration while studying"],
  "手腕腫痛屬 RSI，不是上網成癮的後果。", "Swollen wrists are RSI, not a result of addiction.")
O("x-e2-divide-factor", ["家庭收入和居住地區", "電腦的品牌和型號", "網站的顏色和字體", "使用者的星座和血型"], ["Household income and where people live", "Computer brand and model", "A site's colours and fonts", "Users' star sign and blood type"])
O("x-e2-inclusion", ["令殘疾人士也能取得資訊和參與社會", "令所有人使用同一款裝置", "令網絡速度提升一倍", "令人們毋須再學習使用科技"],
  ["People with disabilities can get information and take part", "Everyone uses the same kind of device", "Network speed is doubled", "People no longer need to learn technology"])
O("x-e2-foi-adv", ["可取得來自多方的大量最新資訊", "所有資訊都經過核實，必然正確", "人人上網時間都會減少", "資訊的版權限制全部消失"],
  ["Plenty of up-to-date information from many sources", "All information is verified and so always correct", "Everyone spends less time online", "All copyright limits disappear"])
O("x-e2-foi-dis", ["不可靠或誤導的資訊易於散播", "網絡速度會大幅下降", "資訊只有少數人能取得", "所有網站都需要付費"], ["Unreliable or misleading material spreads easily", "Network speed drops sharply", "Information reaches only a few people", "Every site demands payment"])
O("x-e2-aid-tech", ["給殘疾人士取得數碼資源所需的工具", "令所有網站只用語音操作", "令用戶人數減少", "令所有人換用新款手機"], ["It gives disabled people the tools to reach digital resources", "It makes every site voice-only", "It reduces the number of users", "It makes everyone change to a new phone"])
O("x-e2-free-wifi", ["負擔不起家居上網費的低收入人士", "已有高速寬頻的住戶", "需要超高速網絡的遊戲玩家", "專門維修網絡的技術員"], ["Low-income people who cannot afford home Internet", "Households that already have fast broadband", "Gamers who need very fast networks", "Technicians who repair networks"])
O("x-e2-more-training", ["提供培訓，提升使用科技的技能", "資助長者購買手機", "擴大寬頻網絡覆蓋", "提供免費公共 Wi-Fi"], ["Training to build technology skills", "Subsidising seniors' phones", "Extending broadband coverage", "Providing free public Wi-Fi"],
  "題中措施針對「不懂用」，而非設備、覆蓋或費用。", "The measure tackles 'not knowing how', not equipment, coverage or cost.")
O("x-e2-more-subsidy", ["家庭負擔不起設備或上網費", "家中沒有電力供應", "學生不懂使用電腦", "網站沒有中文版本"], ["Families cannot afford devices or fees", "Homes have no electricity supply", "Students do not know how to use computers", "Websites lack a Chinese version"],
  "津貼針對費用，不能解決技能問題。", "A subsidy tackles cost, not skills.")
O("x-e2-foi-uncensored", ["難以分辨可靠與不可靠的來源", "網站的內容只剩一個版本", "用戶不能自由發表意見", "所有內容都需要付費"], ["Hard to tell reliable from unreliable sources", "Sites carry only one version of content", "Users cannot express opinions freely", "All content must be paid for"])
O("x-e2-gov-promote1", ["教育市民適時休息，慎用裝置", "規定市民每天最少上網三小時", "限制所有學校使用電腦", "取消公共 Wi-Fi 服務"], ["Educate the public to rest and use devices wisely", "Require at least three hours online a day", "Restrict computer use in all schools", "Cancel public Wi-Fi services"])
O("x-e2-gov-promote2", ["鼓勵用人體工學裝置並設使用時限", "要求屏幕亮度一律調高", "鼓勵市民多看短片提神", "推廣更大尺寸的手機"], ["Encourage ergonomic devices and time limits", "Require screens to be set brighter", "Encourage watching short videos to stay alert", "Promote larger phones"])
O("x-e2-byod-tablet", ["屏幕較大，減輕眼睛疲勞、姿勢較佳", "平板電腦完全沒有輻射", "平板電池可用整個星期", "平板電腦價錢一定較低"], ["A bigger screen means less eye strain and better posture", "Tablets emit no radiation at all", "Tablet batteries last a whole week", "Tablets always cost less"])
O("x-e2-byod-mixed", ["作業系統和程式不兼容，影響教學", "所有平板同時需要充電", "學生的視力會下降", "家長要多付一筆網絡費"], ["Incompatible systems and apps hurt teaching", "All tablets need charging at once", "Students' eyesight will worsen", "Parents pay an extra network fee"])
O("x-e2-guide-health1", ["坐直，平板與視線相近", "躺在牀上用平板", "邊走路邊用平板", "把平板放在膝上低頭看"], ["Sit upright with the tablet near eye level", "Use the tablet lying in bed", "Use the tablet while walking", "Rest it on the lap and look down"])
O("x-e2-guide-ethic1", ["不得發布冒犯或有害他人的內容", "鼓勵公開同學的相片以示友好", "容許用假名評論同學", "要求學生公開自己的聯絡方法"], ["Do not post offensive or harmful content", "Encourage posting classmates' photos to be friendly", "Allow commenting on classmates under fake names", "Require students to make contact details public"])
O("x-e2-guide-ethic2", ["尊重私隱，不隨意公開他人資料", "轉發好友分享的未經核實消息", "容許匿名帳戶發表意見", "鼓勵公開位置分享"], ["Respect privacy; do not expose others' data", "Forward friends' unchecked messages", "Allow anonymous accounts to comment", "Encourage sharing locations publicly"])
O("x-e2-guide-other", ["校內何時何地可使用平板的規定", "校舍的平面圖", "學生的家庭收入", "各班的考試時間表"], ["Rules on when and where tablets may be used in school", "The school's floor plan", "Students' family incomes", "Each class's exam timetable"])
O("x-e2-limit-time", ["減輕眼睛疲勞，使學生更專注、有時間運動", "令平板電池壽命延長", "令網絡速度更快", "令學生毋須做功課"], ["Less eye strain, better focus and time for exercise", "A longer battery life for the tablets", "A faster network", "Students need not do homework"])
O("x-e2-mdm-other", ["在課堂封鎖與學習無關的應用和網站", "自動升級平板的硬件", "替學生備份所有功課", "令平板電池更耐用"], ["Block apps and sites unrelated to learning in lessons", "Upgrade the tablets' hardware automatically", "Back up all students' homework", "Make tablet batteries last longer"])
O("x-e3-ip-def", ["創作人對創作和發明所享的權利", "公司擁有的實體資產", "政府對土地的管理權", "網絡公司的收費條款"], ["Creators' rights over their creations and inventions", "A company's physical assets", "A government's control of land", "An Internet company's fee terms"])
O("x-e3-share-vs-comm", ["共享軟件先試後付費；商業軟件通常先購買", "共享軟件的原始碼全部公開", "商業軟件可無限次複製給他人", "兩者在試用期後都永遠免費"], ["Shareware: try then pay; commercial: usually buy first", "Shareware always publishes its source", "Commercial software may be copied without limit", "Both stay free after the trial"])
O("x-e3-public-domain-not", ["每位用戶須向原作者付授權費", "沒有版權限制", "可以自由修改", "可以免費取得"], ["Each user pays the author a licence fee", "No copyright restrictions", "May be modified freely", "Available at no cost"])
O("x-e3-digsig", ["核實發送者身分並確認內容未被更改", "把檔案內容加密以防被讀取", "在作品上嵌入擁有人標記", "限制誰可以打開檔案"], ["Verify the sender and that content is unaltered", "Encrypt the file so it cannot be read", "Embed an owner mark in the work", "Limit who can open the file"],
  "加密針對保密，水印針對識別擁有人，簽署針對身分和完整性。", "Encryption is for secrecy and watermarks identify owners; signatures prove identity and integrity.")
O("x-e3-watermark-invis", ["日後能證明相片的擁有者", "令相片檔案被自動加密", "令相片的下載速度更快", "令相片不能被複製"], ["To prove ownership of the photo later", "To encrypt the photo automatically", "To make the photo download faster", "To make the photo impossible to copy"])
O("x-e3-customs", ["香港海關", "知識產權署", "警務處", "律政司"], ["Customs and Excise Department", "Intellectual Property Department", "Hong Kong Police Force", "Department of Justice"],
  "知識產權署負責註冊和政策，刑事調查盜版是海關的職責。", "The IP Department handles registration and policy; Customs investigates piracy.")
O("x-e3-not-copyright", ["科學事實本身", "一段電腦程式碼", "一張原創繪畫", "一首原創歌詞"], ["A scientific fact itself", "A piece of program code", "An original drawing", "Original song lyrics"])
O("x-e3-ask-owner", ["先取得該同學許可", "寫上自己的名字作作者", "加上 © 符號", "向知識產權署申請批准"], ["Get the classmate's permission first", "Put his own name as author", "Add a © symbol", "Apply to the IP Department for approval"],
  "知識產權署不批准個別作品的使用，要取得的是擁有人許可。", "The IP Department does not approve uses of individual works; the owner's permission is needed.")
O("x-e3-design-right", ["註冊外觀設計", "專利", "商標", "版權註冊"], ["A registered design", "A patent", "A trade mark", "Copyright registration"],
  "專利保護功能或技術，商標保護品牌標識，版權不設註冊。", "A patent protects function or technology, a trade mark protects brand identity, and copyright has no register.")
O("x-e3-ipr-benefit", ["鼓勵創作和創新，回報創作人", "令所有創作都免費使用", "令產品價格全部下降", "令政府收入減少"], ["Encourages creativity and rewards creators", "Makes every creation free to use", "Lowers all product prices", "Reduces government revenue"])
O("x-e3-oss-free-same", ["兩者通常都可免費取得使用", "兩者都必須公開原始碼", "兩者都已過了版權期", "兩者都附專業技術支援"], ["Both can usually be used at no cost", "Both must publish their source code", "Both are out of copyright", "Both come with professional support"])
O("x-e3-oss-free-diff", ["開放源碼軟件公開原始碼並容許修改再發布", "免費軟件需要每月付費", "開放源碼軟件只能用於教育", "免費軟件只能在一部電腦使用"], ["Open-source publishes code and allows changes and redistribution", "Freeware needs a monthly fee", "Open-source can be used only in education", "Freeware runs on only one computer"])
O("x-e3-oss-adv", ["用戶可按需要修改並分享", "必定有專業客戶熱線", "必定比商業軟件穩定", "毋須遵守任何授權條款"], ["Users can adapt and share it as needed", "It always has a professional help line", "It is always more stable than commercial software", "No licence terms apply"])
O("x-e3-oss-dis", ["未必有保證的專業技術支援", "必須為每位用戶購買授權", "用戶無法查看原始碼", "不能用於商業用途"], ["No guaranteed professional support", "A licence must be bought for every user", "Users cannot see the source code", "It cannot be used commercially"])
O("x-e3-artist-technical", ["在圖像加入數碼水印", "在網頁加上 © 符號", "向版權註冊處登記", "把圖像檔案縮小"], ["Embed a digital watermark in the image", "Put a © symbol on the page", "Register at a copyright registry", "Shrink the image file"],
  "© 只是聲明，香港亦沒有版權註冊處。", "© is only a notice and Hong Kong has no copyright registry.")
O("x-e3-copy-symbol", ["網頁內容受版權保護", "該詞語是註冊商標", "網站已通過安全認證", "內容已進入公有領域"], ["The page content is protected by copyright", "The word is a registered trade mark", "The site is security-certified", "The content is in the public domain"])
O("x-e3-tm-symbol", ["LanternArt 是用作商標的品牌名稱", "LanternArt 已獲專利保護", "LanternArt 擁有版權登記", "LanternArt 是網站域名"], ["LanternArt is a brand name used as a trade mark", "LanternArt is protected by a patent", "LanternArt has a copyright registration", "LanternArt is the website's domain name"])
O("x-e3-other-rights", ["複製作品和發行複製本", "修訂版權法例", "決定作品的售價上限", "限制他人上網"], ["Reproducing the work and issuing copies", "Amending copyright law", "Setting a cap on the work's price", "Restricting others' Internet use"])
O("x-e3-watermark-def", ["嵌入作品內、識別擁有人的資訊", "鎖住檔案的密碼", "證明發送者身分的電子證書", "網站的瀏覽次數"], ["Information embedded in a work identifying its owner", "A password that locks the file", "An e-certificate proving the sender", "A website's visit count"])
O("x-e3-site-licence", ["場地（多用戶）授權", "單一用戶授權", "個人試用授權", "公有領域授權"], ["A site (multi-user) licence", "A single-user licence", "A personal trial licence", "A public-domain licence"])
O("x-e3-linux-compat", ["現有軟件和硬件能否在 Linux 運作", "Linux 的下載檔案有多大", "Linux 的桌面主題是否好看", "Linux 的版本號碼是多少"], ["Whether existing software and hardware work on Linux", "How big the Linux download is", "Whether the Linux desktop theme looks good", "What the Linux version number is"])
O("x-e3-linux-train", ["員工培訓和技術支援安排", "是否更換所有顯示器", "是否改用更大的辦公室", "是否增加員工的電腦數目"], ["Staff training and technical-support arrangements", "Whether to replace all monitors", "Whether to move to a bigger office", "Whether to give each staff member more computers"])
O("x-e3-upgrade-benefit", ["解鎖更多功能，可繼續使用", "取得原始碼並可轉售", "軟件變成公有領域", "可免費用於所有同廠軟件"], ["Extra features unlocked and continued use", "The source code and the right to resell", "The software enters the public domain", "Free use of all the same company's software"])
O("x-ei-expert", ["專家系統，主要功能是決策", "神經網絡，主要功能是圖像分類", "聊天機械人，主要功能是翻譯", "搜尋引擎，主要功能是索引網頁"], ["An expert system, mainly for decision-making", "A neural network, mainly for image classification", "A chatbot, mainly for translation", "A search engine, mainly for indexing pages"])
O("x-ei-wifihk", ["讓更多人上網，縮窄數碼鴻溝", "增加流動數據計劃的銷量", "取代住宅寬頻服務", "監察市民的上網活動"], ["Give more people access and narrow the digital divide", "Increase sales of mobile data plans", "Replace home broadband services", "Monitor citizens' online activity"])
O("x-ei-not-ethical", ["網絡擠塞令數據包丟失", "未經同意公開他人相片", "在網上發表假消息", "對同學作網絡欺凌"], ["Packet loss from a congested network", "Posting someone's photo without consent", "Posting fake news online", "Cyberbullying a classmate"])
O("x-ei-patent-right", ["阻止他人未經許可製造使用發明", "阻止他人使用相近的品牌名稱", "阻止他人複製發明的說明書文字", "令發明永遠受保護"], ["Stop others making or using the invention without permission", "Stop others using a similar brand name", "Stop others copying the invention's manual text", "Make the invention protected for ever"],
  "品牌名稱屬商標，說明書文字屬版權；專利亦有年期。", "Brand names fall under trade marks, manual text under copyright; patents also expire.")
O("x-ei-bd-collect1", ["記錄網站訪客的點擊行為", "替每位學生做一次紙筆問卷", "訪問班內十位同學", "手抄一份成績表"], ["Logging website visitors' clicks", "A paper questionnaire for each student", "Interviewing ten classmates", "Copying out a results table by hand"])
O("x-ei-search-engine", ["數據科學處理網上數據，AI 據此理解意圖", "AI 收集網頁，數據科學負責排版", "數據科學決定廣告價錢，AI 維修伺服器", "兩者只用於加密搜尋紀錄"],
  ["Data science handles web data; AI uses it to grasp intent", "AI gathers pages; data science lays them out", "Data science sets ad prices; AI repairs servers", "Both are only used to encrypt search logs"])
O("x-ei-iot-fish", ["監測環境並自動調節", "預測魚類的市場價格", "識別魚的種類", "翻譯魚的名稱"], ["Monitoring the environment and adjusting it automatically", "Predicting fish market prices", "Identifying fish species", "Translating fish names"])
O("x-ei-iot-elderly", ["長者照顧：遙距監察住客安全", "機場：追蹤行李位置", "溫室：調節灌溉", "廚房：監察食物溫度"], ["Elderly care: remotely monitoring residents' safety", "Airport: tracking baggage", "Greenhouse: adjusting irrigation", "Kitchen: monitoring food temperature"])
O("x-ei-iot-shelf", ["物聯網：即時監察存貨", "人工智能：預測顧客情緒", "虛擬實境：模擬店舖", "數據科學：分析全年銷量"], ["IoT: monitoring stock in real time", "AI: predicting shoppers' moods", "VR: simulating the store", "Data science: analysing a year of sales"])
O("x-ei-iot-station", ["監測人流，優化管理", "加密乘客的車票資料", "預測下年度的客量", "用 AR 顯示列車位置"], ["Monitoring crowd flow to manage it", "Encrypting passengers' ticket data", "Forecasting next year's ridership", "Showing train positions with AR"])
O("x-ei-ergo-cvs", ["防眩光屏幕或防藍光眼鏡", "護腕墊", "人體工學椅", "人體工學滑鼠"], ["An anti-glare screen or blue-light glasses", "A wrist rest", "An ergonomic chair", "An ergonomic mouse"])
O("x-ei-3d-ergo", ["可按用戶身體尺寸度身製作", "令所有產品大小統一", "令產品完全不需測試", "令產品只能用一種物料"], ["Items fit an individual user's measurements", "All products come out one size", "Products need no testing at all", "Products can use only one material"])
O("x-ei-divide-geo", ["離島居民因沒有網絡覆蓋而不能上網", "長者因不懂操作而不用手機", "家庭因收入低而買不起電腦", "殘疾人士因缺輔助設備而難以用電腦"], ["Island residents cannot go online without network coverage", "Seniors avoid phones because they cannot operate them", "A low-income family cannot afford a computer", "Disabled people struggle without assistive equipment"],
  "其餘三項分別是技能、收入和殘疾造成的鴻溝。", "The other three are divides caused by skill, income and disability.")
O("x-ei-divide-causes", ["個人喜愛的顏色", "年齡", "教育程度", "殘疾"], ["A person's favourite colour", "Age", "Level of education", "Disability"])
O("x-ei-inclusion-not", ["取消長者的技術支援", "提供優質的技術支援", "舉辦智能裝置培訓班", "提供可負擔的上網服務"], ["Cutting seniors' technical support", "Providing good technical support", "Running smart-device training classes", "Offering affordable Internet service"])
O("x-ei-ipd-role1", ["註冊商標、專利和外觀設計", "拘捕涉嫌盜版的人", "檢控侵犯版權的案件", "沒收仿冒貨品"], ["Registering trade marks, patents and designs", "Arresting suspected pirates", "Prosecuting copyright cases", "Seizing counterfeit goods"],
  "拘捕和檢控屬執法部門（海關、律政司）。", "Arrests and prosecutions belong to enforcement bodies such as Customs and the Department of Justice.")
O("x-ei-ipd-role2", ["向公眾宣傳保護知識產權", "調查盜版光碟的來源", "為商戶製作商標圖案", "裁決版權糾紛"], ["Educating the public on protecting IP", "Investigating the source of pirated discs", "Designing logos for businesses", "Ruling on copyright disputes"])
O("x-ei-customs-role", ["執法，打擊盜版和仿冒", "註冊專利", "提供版權政策意見", "向公眾宣傳知識產權"], ["Enforcing the law against piracy and counterfeits", "Registering patents", "Advising on copyright policy", "Educating the public on IP"])
O("x-ei-arvr-fig", ["A：真實房間仍可見，並疊有虛擬圖像", "B：畫面中有最多的數碼物件", "A：因為不需要任何裝置", "B：因為虛擬物件出現在畫面內"],
  ["A: the real room shows with a virtual image on it", "B: its view has the most digital objects", "A: because it needs no device at all", "B: because virtual objects appear inside it"],
  "AR 的關鍵是保留真實環境；B 有虛擬物件，但沒有真實世界。", "The key to AR is keeping the real environment; B has virtual objects but no real world.")
O("x-ei-vr-display", ["畫面細緻清晰，增強沉浸感", "令裝置待機時間更長", "令追蹤動作更準確", "令聲音立體感更強"], ["Clear, detailed images that deepen immersion", "A longer standby time", "More accurate motion tracking", "A stronger stereo sound effect"])
O("x-ei-vr-sensor", ["追蹤頭身動作，令畫面即時對應", "把畫面渲染成立體圖像", "放大遊戲的音量", "連接無線網絡"], ["Track head and body so the view responds at once", "Render the picture as 3D images", "Make the game's sound louder", "Connect to the wireless network"],
  "渲染是 GPU 的工作。", "Rendering is the GPU's job.")
O("x-ei-vr-gpu", ["快速渲染立體畫面，保持流暢", "追蹤頭部轉動的角度", "儲存遊戲的所有檔案", "負責播放立體聲音"], ["Rapidly render 3D images and keep them smooth", "Track the angle of head turns", "Store all the game's files", "Play the stereo sound"],
  "追蹤頭部轉動是動作感應器的工作。", "Tracking head turns is the motion sensors' job.")
O("x-ei-vr-ergo-why", ["長時間佩戴仍舒適，減輕頭頸負擔", "令畫面解像度提高", "令遊戲反應更快", "令裝置電池更耐用"], ["Comfortable long wear with less head and neck strain", "Higher picture resolution", "Faster game response", "Longer battery life"])
O("x-ei-vr-ergo-feat", ["可調頭帶和輕巧物料", "更高的畫面更新率", "更多的動作感應器", "更大的儲存容量"], ["Adjustable straps and light materials", "A higher refresh rate", "More motion sensors", "Larger storage capacity"],
  "更新率、感應器和容量影響表現，不屬人體工學。", "Refresh rate, sensors and capacity affect performance, not ergonomics.")
O("x-ei-vr-apps", ["訓練模擬和虛擬導賞", "數據備份和加密", "網站設計和託管", "會計和報稅"], ["Training simulations and virtual tours", "Data backup and encryption", "Website design and hosting", "Accounting and tax filing"])
O("x-ei-info-adv", ["資訊新而且種類多", "所有資訊都經過核實", "所有資訊都免費提供", "不會令人沉迷"], ["It is current and varied", "All of it is verified", "All of it is free", "It cannot become addictive"])
O("x-ei-info-dis", ["來源可能不可靠，亦容易沉迷", "資訊更新很慢，種類又少", "所有資訊都要付費", "內容都經過審查而偏頗"], ["Sources may be unreliable and it can be addictive", "Slow updates and little variety", "All content must be paid for", "All content is censored and biased"])
O("x-ei-phone-cvs", ["藍光濾鏡、可調亮度、放大字體", "更高的亮度、更小的字體", "更快的處理器、更大的儲存", "更多彈出通知、更少休息提示"], ["Blue-light filter, adjustable brightness, larger text", "Higher brightness and smaller text", "A faster processor and larger storage", "More pop-up alerts and fewer rest reminders"])
O("x-ei-phone-neck", ["頸痛和背痛", "手腕腫痛", "聽力受損", "手指麻痹"], ["Neck and back pain", "Swollen wrists", "Hearing damage", "Numb fingers"],
  "手腕腫痛和手指麻痹屬 RSI，與長時間低頭看屏幕引致的頸背問題不同。", "Swollen wrists and numb fingers are RSI, different from the neck and back strain of looking down.")
O("x-ei-phone-prevent", ["每小時休息，常伸展肌肉", "只調低屏幕亮度", "改用較小的字體", "把手機貼近眼睛"], ["Rest hourly and stretch the muscles often", "Only dim the screen", "Switch to a smaller font", "Hold the phone close to the eyes"])
O("x-ei-os-func", ["管理硬件資源和提供用戶介面", "編寫應用程式和網頁", "加密檔案和壓縮檔案", "設計文件和製作簡報"], ["Managing hardware resources and giving a user interface", "Writing apps and web pages", "Encrypting and compressing files", "Designing documents and making slides"])
O("x-ei-driver", ["設備驅動程式", "防毒軟件", "備份軟件", "磁碟清理工具"], ["A device driver", "Antivirus software", "Backup software", "A disk-cleanup tool"],
  "其餘三項雖然也是系統軟件，但不負責與硬件溝通。", "The other three are also system software but do not let the computer communicate with hardware.")
O("x-ei-utility", ["防毒軟件和備份軟件", "設備驅動程式和作業系統", "文書處理軟件和試算表", "網頁瀏覽器和電郵程式"], ["Antivirus and backup software", "Device drivers and the OS", "Word processors and spreadsheets", "Web browsers and email programs"])
O("x-ei-share-vs-free", ["共享軟件常有試用期或功能限制；免費軟件沒有", "共享軟件永久免費；免費軟件需要付費", "共享軟件公開原始碼；免費軟件不公開", "兩者的分別只在軟件大小"], ["Shareware often has a trial or limits; freeware has none", "Shareware is free for ever; freeware must be paid for", "Shareware shows source code; freeware does not", "They differ only in file size"])
def O2(id, zo, eo):
    z, e, zx, ex = OV[id]
    assert len(zo) == len(eo) == len(z), id
    OV[id] = (zo, eo, zx, ex)

O2("x-e1-ai-branch", ["桌面排版軟件", "專家系統：按規則推理作決策", "電腦視覺：分析圖像和影片", "機械人學：設計能行動的機器"], ["Desktop-publishing software", "Expert systems that reason from rules", "Computer vision that analyses images", "Robotics that builds machines that act"])
O2("x-e1-nlp-chatbot", ["令機械人理解語句並回應", "令機械人以鏡頭認出用家的樣貌", "令機械人預測用家下一步會到哪裏", "令機械人把數據處理得更快更省電"], ["It helps the bot grasp and answer sentences", "It lets the bot recognise users' faces by camera", "It lets the bot predict where the user goes next", "It makes the bot process data faster and cheaper"])
O2("x-e1-structured", ["成績資料庫的分數欄", "社交媒體上自由撰寫的帖文和留言", "家長會的錄音檔案", "學生拍攝的短片和相片"], ["A results database's marks column", "Free-written posts and comments on social media", "The recording of a parents' meeting", "Short videos and photos taken by students"])
O2("x-e1-clean", ["在原圖集外加入虛構圖片", "移除損壞而無法開啟的檔案", "刪除內容重複的圖片", "修正被標錯的標籤"], ["Adding invented pictures to the set", "Removing damaged files that will not open", "Deleting pictures that are duplicates", "Correcting labels that were typed wrongly"])
O2("x-e1-fdm-cheaper", ["機器和物料一般較便宜", "能打印更細緻複雜的部件", "成品表面較光滑，毋須再打磨", "打印時完全不需要支撐結構"], ["Machines and materials usually cost less", "It can print finer, more complex parts", "The surface is smoother, so no sanding is needed", "It never needs any support structure when printing"])
O2("x-e1-qc-ds", ["分析生產數據以預測故障", "用鏡頭逐件檢查成品的外觀", "令機械臂聽從工人的語音指令", "用 AI 把缺陷的圖片自動分類"], ["Analysing production data to predict faults", "Checking each finished item's look by camera", "Making robot arms obey workers' voice commands", "Sorting defect pictures automatically with AI"])
O2("x-e2-20-20-20", ["望向約 20 呎外 20 秒", "閉上眼睛休息整整 20 分鐘", "把屏幕亮度降低 20%並繼續看", "站起來走動 20 分鐘才再用電腦"], ["Look about 20 feet away for 20 seconds", "Close the eyes and rest for a full 20 minutes", "Cut the screen brightness by 20% and carry on", "Stand and walk for 20 minutes before resuming"])
O2("x-e2-back-chair", ["可調校並承托下背的座椅", "把屏幕字體放大，減少瞇眼", "加厚護腕墊，令手腕更舒適", "改用分體式鍵盤，令雙手放鬆"], ["An adjustable chair with lower-back support", "Enlarging the on-screen text to avoid squinting", "A thicker wrist rest to keep the wrists comfortable", "A split keyboard to relax both hands"])
O2("x-e2-divide-factor", ["家庭收入和居住地區", "電腦的品牌和使用年期", "網站的主題顏色和字體", "使用者的星座和血型"], ["Household income and where people live", "A computer's brand and how old it is", "A website's colour theme and typeface", "The users' star signs and blood types"])
O2("x-e2-inclusion", ["令殘疾人士也能取得資訊", "令所有人都改用同一款裝置", "令全港網絡速度提升一倍以上", "令人們不必再學習使用科技"], ["It lets disabled people get information too", "It makes everybody switch to one type of device", "It more than doubles the network speed citywide", "It means people no longer need to learn technology"])
O2("x-e2-gov-promote1", ["教育市民適時休息，慎用裝置", "規定市民每天最少上網三小時", "限制所有學校的課堂使用電腦", "取消各區的免費公共 Wi-Fi"], ["Educate the public to rest and use devices wisely", "Require citizens to spend three hours a day online", "Restrict computer use in lessons at every school", "Cancel free public Wi-Fi in every district"])
O2("x-e2-byod-tablet", ["屏幕較大，眼睛較不易疲勞", "平板電腦完全不會發出輻射", "平板電池可以連續使用整個星期", "平板電腦的價錢一定比手機低"], ["A bigger screen tires the eyes less", "Tablets give out no radiation whatsoever", "A tablet battery lasts a whole week of use", "A tablet always costs less than a phone"])
O2("x-e2-byod-mixed", ["系統和程式不兼容，影響教學", "平板電腦會在同一時間需要充電", "學生的視力會比用手機時更差", "家長要多繳一筆學校網絡費用"], ["Incompatible systems and apps hurt lessons", "Tablets will all need charging at the same time", "Students' eyesight will be worse than with phones", "Parents will pay an extra school network fee"])
O2("x-e2-guide-health1", ["坐直，平板與視線相近", "躺在牀上看平板以放鬆身體", "邊走路邊用平板以節省時間", "把平板放膝上，低頭閱讀"], ["Sit upright, tablet near eye level", "Lie in bed with the tablet to relax the body", "Use the tablet while walking to save time", "Rest the tablet on the lap and read looking down"])
O2("x-e2-guide-other", ["校內何時何地可以使用平板", "校舍各層的平面圖和出口位置", "每位學生的家庭收入資料", "各班在學期末的考試時間表"], ["When and where tablets may be used in school", "The floor plans and exits of each school level", "The family income data of each student", "Each class's exam timetable at the end of term"])
O2("x-e2-limit-time", ["減輕眼睛疲勞，有時間運動", "令平板電池壽命更長", "令校內網絡速度更快", "令學生不再需要完成功課"], ["Less eye strain and time for exercise", "A longer tablet battery life", "A faster network around the school", "Students no longer have to finish homework"])
O2("x-e2-mdm-other", ["封鎖與學習無關的應用和網站", "自動為平板升級處理器和記憶體", "替學生自動備份所有的功課檔案", "令平板電池的壽命延長一倍"], ["Block apps and sites unrelated to learning", "Automatically upgrade tablets' processor and memory", "Back up all students' homework files for them", "Double the tablets' battery lifespan"])
O2("x-e3-ip-def", ["創作人對創作和發明所享的權利", "公司擁有的伺服器等實體資產", "政府對土地和樓宇的管理權", "網絡公司向用戶收費的條款"], ["Creators' rights over what they create and invent", "A company's physical assets such as its servers", "A government's control over land and buildings", "An Internet company's terms for charging users"])
O2("x-e3-public-domain-not", ["每位用戶向作者繳付授權費", "沒有版權限制，任何人可用", "任何人都可以自由修改", "可以免費取得和使用"], ["Each user pays the author a licence fee", "There are no copyright limits on its use", "Anyone is free to modify it", "It can be obtained and used free of charge"])
O2("x-e3-digsig", ["核實發送者身分和內容未被更改", "把檔案加密，令別人無法讀取", "在作品內嵌入擁有人的識別標記", "限制只有指定的人才可打開檔案"], ["Verify the sender and that nothing was altered", "Encrypt the file so others cannot read it", "Embed an owner's identifying mark in the work", "Allow only chosen people to open the file"])
O2("x-e3-ipr-benefit", ["鼓勵創作和創新", "令所有創作都可免費使用", "令各類產品的價格全面下降", "令政府的稅收大幅減少"], ["It encourages creativity and innovation", "It makes every creation free to use", "It lowers prices of every kind of product", "It sharply reduces government tax revenue"])
O2("x-e3-artist-technical", ["在圖像內嵌入數碼水印", "在網頁底部加上 © 符號聲明", "向版權註冊處登記作品", "把圖像檔案的大小縮減一半"], ["Embed a digital watermark in the image", "Add a © notice at the foot of the page", "Register the work at a copyright registry", "Cut the image's file size in half"])
O2("x-e3-copy-symbol", ["網頁內容受版權保護", "該詞語已註冊為商標", "網站已通過了安全認證", "內容已進入公有領域，可任意使用"], ["The page content is under copyright", "The word has been registered as a trade mark", "The site has passed a security certification", "The content is in the public domain for anyone to use"])
O2("x-e3-tm-symbol", ["LanternArt 是用作商標的品牌名稱", "LanternArt 是已獲批的專利名稱", "LanternArt 是已登記版權的作品名", "LanternArt 是網站的域名註冊"], ["LanternArt is a brand name used as a trade mark", "LanternArt is the name of a granted patent", "LanternArt is a work with registered copyright", "LanternArt is the site's domain registration"])
O2("x-e3-other-rights", ["複製作品和發行複製本", "決定法院如何審理侵權個案", "為作品訂立全港統一的售價", "禁止他人使用任何同類軟件"], ["Reproducing the work and issuing copies", "Deciding how courts hear infringement cases", "Setting one citywide price for the work", "Banning others from using any similar software"])
O2("x-e3-watermark-def", ["嵌入作品內、用以識別擁有人的資訊", "用來鎖住檔案、防止被打開的密碼", "證明發送者身分的電子證書", "記錄網站被瀏覽次數的計數器"], ["Information embedded in a work to identify its owner", "A password used to lock a file against opening", "An electronic certificate proving a sender's identity", "A counter recording how often a site is visited"])
O2("x-e3-linux-compat", ["現有軟件和硬件能否在 Linux 運作", "Linux 安裝檔案的下載容量大小", "Linux 預設桌面主題是否好看", "Linux 版本號碼是否較新"], ["Whether current software and hardware run on Linux", "How large the Linux installer download is", "Whether the default Linux desktop theme looks nice", "Whether the Linux version number is recent"])
O2("x-ei-wifihk", ["讓更多人上網，縮窄數碼鴻溝", "增加流動數據計劃的銷量和收入", "取代住宅寬頻，令家庭不再需要訂購", "監察市民在公共場所的上網活動"], ["Let more people get online and narrow the divide", "Raise sales and revenue of mobile data plans", "Replace home broadband so households need not subscribe", "Monitor citizens' online activity in public places"])
O2("x-ei-patent-right", ["阻止他人未經許可使用發明", "阻止他人使用相近的品牌名稱", "阻止他人複製發明說明書的文字", "令發明永遠受到專利保護"], ["Stop others using the invention without permission", "Stop others using a similar brand name", "Stop others copying the text of the invention's manual", "Keep the invention under patent for ever"])
O2("x-ei-iot-fish", ["監測環境並自動調節", "預測魚類在市場上的價格走勢", "以鏡頭識別魚塘內的魚種類", "把魚類的名稱翻譯成多種語言"], ["Sensing conditions and adjusting them automatically", "Predicting price trends of fish in the market", "Identifying the species of fish with a camera", "Translating fish names into several languages"])
O2("x-ei-iot-elderly", ["長者照顧：遙距監察住客安全", "機場：追蹤乘客托運的行李位置", "溫室：按土壤濕度調節灌溉", "廚房：監察冷藏食物的溫度"], ["Elderly care: remote monitoring of residents' safety", "Airport: tracking the position of checked baggage", "Greenhouse: adjusting irrigation by soil moisture", "Kitchen: monitoring the temperature of chilled food"])
O2("x-ei-ergo-cvs", ["防眩光屏幕或防藍光眼鏡", "加厚的護腕墊，托住手腕", "可調校高度的人體工學椅", "符合手形的人體工學滑鼠"], ["An anti-glare screen or blue-light glasses", "A thick wrist rest to support the wrists", "An ergonomic chair with adjustable height", "An ergonomic mouse that fits the hand"])
O2("x-ei-divide-causes", ["個人喜愛的顏色", "年齡的差異", "教育程度的高低", "有否殘疾"], ["A person's favourite colour", "Differences in age", "A higher or lower level of education", "Whether the person has a disability"])
O2("x-ei-ipd-role1", ["註冊商標、專利和外觀設計", "拘捕涉嫌售賣盜版光碟的人", "在法庭上檢控侵犯版權的案件", "沒收街頭出售的仿冒貨品"], ["Registering trade marks, patents and designs", "Arresting people suspected of selling pirated discs", "Prosecuting copyright cases in court", "Seizing counterfeit goods sold on the street"])
O2("x-ei-customs-role", ["執法，打擊盜版和仿冒", "為發明辦理專利註冊", "就版權政策向政府提供意見", "向市民宣傳知識產權的重要"], ["Enforcing the law against piracy and fakes", "Handling patent registration for inventions", "Advising the government on copyright policy", "Teaching citizens why IP matters"])
O2("x-ei-vr-display", ["畫面細緻清晰，增強沉浸感", "令頭戴裝置的待機時間更長", "令動作追蹤的反應更為準確", "令遊戲的立體聲音效更逼真"], ["Sharp, detailed images for immersion", "A longer standby time for the headset", "More accurate response in motion tracking", "More realistic stereo sound effects in games"])
O2("x-ei-vr-sensor", ["追蹤頭身動作，令畫面即時對應", "把三維場景渲染成立體圖像", "把遊戲的聲音放大至足夠音量", "令頭戴裝置連上無線網絡"], ["Track head and body so the view follows", "Render the 3D scene into stereoscopic images", "Amplify the game's sound to a loud enough level", "Connect the headset to a wireless network"])
O2("x-ei-vr-gpu", ["快速渲染立體畫面，保持流暢", "追蹤頭部轉動的方向和角度", "儲存遊戲所需的全部檔案", "把立體聲音傳送到耳機"], ["Render 3D images quickly and keep them smooth", "Track the direction and angle of head turns", "Store all the files the game needs", "Send the stereo sound to the earphones"])
O2("x-ei-vr-ergo-why", ["長時間佩戴仍然舒適", "令畫面的解像度明顯提高", "令遊戲對操作的反應更快", "令頭戴裝置的電池更耐用"], ["It stays comfortable over long wear", "It noticeably raises the picture resolution", "It makes the game respond faster to input", "It makes the headset battery last longer"])
O2("x-ei-vr-ergo-feat", ["可調頭帶和輕巧物料", "更高的畫面更新率和解像度", "更多的動作感應器和鏡頭", "更大的內置儲存容量和電池"], ["Adjustable straps and light materials", "A higher refresh rate and resolution", "More motion sensors and cameras", "Larger built-in storage and battery"])
O2("x-ei-vr-apps", ["訓練模擬和虛擬導賞", "數據備份和檔案加密", "網站設計和網頁託管", "會計記賬和報稅申報"], ["Training simulations and virtual tours", "Data backup and file encryption", "Website design and web hosting", "Accounting and tax returns"])
O2("x-ei-info-dis", ["來源可能不可靠，也易使人沉迷", "資訊更新很慢，種類十分有限", "所有網上內容都必須付費才能看", "內容全經審查，因此觀點偏頗"], ["Sources may be unreliable and it can hook people", "Updates are slow and the variety is very limited", "All online content must be paid for to be read", "All content is censored, so views are one-sided"])
O2("x-ei-phone-cvs", ["藍光濾鏡、可調亮度、大字體", "加高亮度、縮小字體、減少休息", "更快處理器、更大儲存、更多相機", "更多彈出通知和提示聲響"], ["Blue-light filter, adjustable brightness, larger text", "Higher brightness, smaller text, fewer breaks", "A faster processor, more storage, more cameras", "More pop-up alerts and notification sounds"])
O2("x-ei-phone-prevent", ["每小時休息，常伸展肌肉", "只把屏幕亮度調低便足夠", "改用較小的字體以節省空間", "把手機移近眼睛以看得更清楚"], ["Rest hourly and stretch the muscles often", "Simply turning the screen brightness down", "Switching to a smaller font to save space", "Moving the phone closer to the eyes to see clearly"])
O2("x-ei-os-func", ["管理硬件資源，提供用戶介面", "編寫應用程式和設計網頁", "加密檔案和壓縮檔案以節省空間", "設計文件版面和製作簡報"], ["Managing hardware and giving a user interface", "Writing applications and designing web pages", "Encrypting and compressing files to save space", "Laying out documents and making presentations"])
O2("x-e1-pattern-spam", ["模式識別", "數據挖掘", "自然語言生成", "圖像壓縮"], ["Pattern recognition", "Data mining", "Text generation", "Image compression"])
O("x-e1-pipe-x", ["清理和整理數據", "挑選評估指標", "調校模型的參數", "把模型發布給用家"], ["Clean and tidy the data", "Choose evaluation metrics", "Tune the model's parameters", "Release the model to users"],
  "調校參數和發布都發生在訓練之後。", "Tuning parameters and releasing both come after training.")
O("x-e1-pipe-y", ["以整理好的數據訓練模型", "再次向用家收集同一批數據", "把模型的結果直接公開發布", "用測試數據評估模型"], ["Train the model on the tidied data", "Collect the same data from users again", "Publish the model's results straight away", "Evaluate the model on test data"],
  "評估使用測試數據，是之後的「測試模型」步驟。", "Evaluation with test data is the later 'Test model' step.")
O("x-e1-img-social", ["圖像辨識", "自然語言處理", "數碼簽署", "數據加密"], ["Image recognition", "Natural language processing", "Digital signatures", "Data encryption"],
  "NLP 處理文字，但這題要分析的是圖片內容。", "NLP handles text, but this task analyses picture content.")
O("x-e1-img-checkout", ["圖像辨識", "語音辨識", "自然語言處理", "擴增實境"], ["Image recognition", "Speech recognition", "Natural language processing", "Augmented reality"])
O("x-e1-img-health", ["協助醫療診斷", "管理社交媒體內容", "加快零售收銀", "保護軟件版權"], ["Assisting medical diagnosis", "Moderating social-media content", "Speeding up retail checkout", "Protecting software copyright"])
O("x-e2-divide-scenario", ["數碼鴻溝", "網絡欺凌", "資訊過載", "數碼足跡"], ["the digital divide", "cyberbullying", "information overload", "a digital footprint"])
O("x-e2-dna", ["侵犯私隱", "侵犯版權", "網絡欺凌", "資訊過載"], ["Invasion of privacy", "Copyright infringement", "Cyberbullying", "Information overload"])
O("x-e2-doxing", ["起底", "網絡釣魚", "網絡欺凌", "電郵騷擾"], ["doxing", "phishing", "cyberbullying", "email spamming"],
  "起底特指公開他人個人資料；網絡欺凌範圍較廣，網絡釣魚則是騙取資料。", "Doxing specifically means publishing someone's personal data; cyberbullying is broader and phishing tricks people into giving data.")
O("x-e2-cvs-pair", ["視力模糊和眼睛乾澀", "手腕腫痛和手指麻痹", "頸痛和背痛", "失眠和焦慮"], ["Blurred vision and dry eyes", "Swollen wrists and numb fingers", "Neck pain and back pain", "Insomnia and anxiety"])
O("x-e2-screenreader", ["屏幕閱讀器", "語音輸入軟件", "字幕產生器", "螢幕放大鏡"], ["A screen reader", "Speech-input software", "A caption generator", "A screen magnifier"],
  "語音輸入是把說話變文字，與屏幕閱讀器方向相反；放大鏡只放大畫面。", "Speech input turns speech into text, the opposite direction; a magnifier only enlarges the display.")
O("x-e2-health-other", ["電腦視覺綜合症和睡眠失調", "聽力受損和皮膚敏感", "肺病和心臟病", "近視消失和視力增強"], ["CVS and sleep disorders", "Hearing damage and skin allergy", "Lung disease and heart disease", "Disappearing short-sight and sharper eyesight"])
O("x-e2-foi-viewpoints", ["優點：容易接觸多元觀點", "優點：保證報道全部真確", "缺點：令政府資料無法公開", "缺點：令報道的來源更少"], ["Advantage: easy access to varied views", "Advantage: reports are all guaranteed accurate", "Disadvantage: government data cannot be published", "Disadvantage: fewer sources of reports"])
O("x-e3-term", ["50 年", "20 年", "70 年", "100 年"], ["50 years", "20 years", "70 years", "100 years"],
  "70 年是不少地區的期限，但香港一般作品是作者去世後 50 年。", "70 years is the term in many places, but Hong Kong's usual term is 50 years after the author's death.")
O("x-e3-owner-rights", ["複製作品和向公眾發行複製本", "決定作品的法定售價", "要求政府註冊作品才能受保護", "令作品永久免費供公眾使用"], ["Copying the work and issuing copies to the public", "Setting the work's statutory price", "Requiring the government to register the work for protection", "Making the work free for public use for ever"])
O("x-e3-owner-actions", ["要求移除侵權內容並索償", "要求對方把作品註冊在自己名下", "要求網絡供應商終止對方的帳戶合約", "要求警方沒收對方的全部電腦"], ["Request removal of the infringing item and claim damages", "Require the infringer to register it in the infringer's name", "Require the ISP to end the infringer's account contract", "Ask the police to seize all the infringer's computers"])
O("x-e3-upgrade-support", ["更好的技術支援", "取得軟件的原始碼", "可以把軟件轉售給他人", "可以免除全部授權條款"], ["Better technical support", "Receiving the software's source code", "Being able to resell the software", "Being exempt from all licence terms"])
O("x-ei-ergo-rsi", ["人體工學滑鼠和護腕墊", "防眩光濾片和防藍光眼鏡", "可調高度的座椅和腳踏", "較大的屏幕和較高的解像度"], ["An ergonomic mouse and a wrist rest", "An anti-glare filter and blue-light glasses", "An adjustable chair and a footrest", "A bigger screen and higher resolution"])
O("x-ei-divide-causes2", ["年齡、性別、經濟狀況", "髮型、身高、口味", "星座、血型、生肖", "寵物數目、衣着品牌、居所顏色"], ["Age, gender, economic status", "Hairstyle, height, taste", "Star sign, blood type, zodiac", "Pets owned, clothing brand, home colour"])
O("x-ei-vr-health", ["眼睛疲勞和頭暈", "手腕腫痛和手指麻痹", "聽力增強和視力提升", "皮膚過敏和脫髮"], ["Eye strain and dizziness", "Swollen wrists and numb fingers", "Sharper hearing and better sight", "Skin allergy and hair loss"])

# ================================================================ Chapter 1: technological innovations
def _pipe(l):
    z = l == 'zh'
    names = ['收集數據', '步驟 X', '步驟 Y', '測試模型'] if z else ['Collect data', 'Step X', 'Step Y', 'Test model']
    b = ''
    for i, n in enumerate(names):
        x = 10 + i * 135
        b += box(x, 50, 115, 54, n, stroke=GOLD if i in (1, 2) else 'currentColor', size=14)
        if i < 3: b += arrow(x + 117, 77, x + 133, 77)
    return svg(560, 150, b)


PIPE = {'zh': _pipe('zh'), 'en': _pipe('en')}


def _label_fig(l):
    z = l == 'zh'
    ripe, unripe = ('熟', '生') if z else ('ripe', 'unripe')
    b = ''
    items = [(GREEN, ripe), (RED, unripe), (GREEN, ripe), (RED, unripe), (GREEN, ripe), (RED, unripe)]
    for i, (c, n) in enumerate(items):
        x = 50 + i * 85
        b += circ(x, 60, 24, fill=c, stroke='currentColor') + text(x, 112, n, 14)
    b += text(250, 150, '訓練資料：每個圖像都附有標籤' if z else 'Training set: every picture comes with a tag', 13)
    return svg(520, 170, b)


LAB = {'zh': _label_fig('zh'), 'en': _label_fig('en')}

M("x-e1-pattern-spam", 'E', 1, ['人工智能', '模式識別'], "某電郵系統學會：含大量連結和「立即領獎」字眼的郵件多數是垃圾郵件，並據此自動分類。這主要運用 AI 的哪項能力？",
  ["模式識別", "數據加密", "三維建模", "自動備份"],
  "模式識別是在數據中找出規律並加以分析、分類；垃圾郵件過濾就是典型例子。",
  "An email system learns that messages with many links and 'claim your prize now' wording are usually junk, and sorts mail accordingly. Which AI capability is this?",
  ["Pattern recognition", "Data encryption", "3D modelling", "Automatic backup"],
  "Pattern recognition finds regularities in data in order to analyse and classify it; spam filtering is a classic example.", 0)
M("x-e1-ai-branch", 'E', 1, ['人工智能'], "以下哪一項**不是**人工智能的分支？",
  ["桌面排版軟件", "電腦視覺", "機械人學", "自然語言處理"],
  "電腦視覺、機械人學和自然語言處理都是 AI 分支；排版軟件只是一般應用程式。",
  "Which of these is **not** a branch of artificial intelligence?",
  ["Desktop-publishing software", "Computer vision", "Robotics", "Natural language processing"],
  "Computer vision, robotics and NLP are branches of AI; page-layout software is an ordinary application.", 0)
M("x-e1-dl-tasks", 'E', 2, ['深度學習'], "以下哪些工作適合由深度學習提升表現？\n(1) 以人臉解鎖手機　(2) 把會議錄音轉成文字　(3) 把試算表按字母順序排列",
  ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "人臉辨識和語音轉文字都是深度學習擅長的感知任務；按字母排序只是固定的排序程序，不需要學習。",
  "Which of these tasks can be improved by deep learning?\n(1) Unlocking a phone with a face  (2) Turning a meeting recording into text  (3) Sorting a spreadsheet alphabetically",
  ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Face recognition and speech-to-text are perception tasks that deep learning handles well; alphabetical sorting is a fixed algorithm with nothing to learn.", 0)
M("x-e1-sup-def", 'E', 1, ['機器學習', '監督式學習'], "在哪一種機器學習中，訓練資料的每個例子都附有「正確答案」？",
  ["監督式學習", "非監督式學習", "分群（無標籤）", "隨機搜尋"],
  "監督式學習用已標籤的資料訓練；非監督式學習則沒有正確答案，只讓模型自己找結構。",
  "In which kind of machine learning does every training example come with its 'correct answer'?",
  ["Supervised learning", "Unsupervised learning", "Clustering without tags", "Random search"],
  "Supervised learning trains on labelled data; unsupervised learning has no answers and lets the model find structure itself.", 0)
M("x-e1-nlp-app", 'E', 1, ['自然語言處理'], "以下哪一項是自然語言處理（NLP）的應用？",
  ["判斷商品評論是讚賞還是投訴", "用加速計計算步數", "把三維場景畫成圖像", "壓縮相片檔案"],
  "NLP 處理人類的文字和語言，例如分析評論的情感。其餘選項處理的是感應器數據、圖像或檔案。",
  "Which of these is an application of natural language processing (NLP)?",
  ["Deciding whether a product review is praise or a complaint", "Counting steps with an accelerometer", "Rendering a 3D scene as an image", "Compressing a photo file"],
  "NLP deals with human text and speech, such as judging the sentiment of a review. The others handle sensor data, images or files.", 0)
F("x-e1-neural", 'E', 1, ['深度學習'], "深度學習利用多層人工＿＿＿＿網絡來模擬大腦的運作。（填一個英文詞）",
  "深度學習以多層人工神經網絡（neural network）處理複雜數據。",
  "Deep learning simulates the brain with many layers of artificial ____ networks. (one word)",
  "Deep learning uses multi-layer artificial neural networks to handle complex data.", ["neural", "neuron", "neurons"])
M("x-e1-rl-chess", 'E', 2, ['機器學習', '強化學習'], "一個棋藝程式不斷與自己對弈，贏棋得 +1 分、輸棋得 −1 分，逐步找出更好的下法。這屬於：",
  ["強化學習", "監督式學習", "非監督式學習", "資料清理"],
  "靠環境（對局結果）的獎懲回饋來改進行動，就是強化學習；沒有預先標好的「正確下法」。",
  "A chess program keeps playing itself, earning +1 for a win and −1 for a loss, and gradually finds better moves. This is:",
  ["Reinforcement learning", "Supervised learning", "Unsupervised learning", "Data cleaning"],
  "Improving actions from reward or penalty feedback from the environment is reinforcement learning; there are no pre-labelled 'correct moves'.", 0)
M("x-e1-chatbot-tech", 'E', 2, ['自然語言處理', '機器學習'], "某客戶服務聊天機械人要看懂顧客的句子，並從過往對話中越答越準。最需要結合哪兩項技術？",
  ["自然語言處理和機器學習", "三維打印和擴增實境", "區塊鏈和物聯網", "虛擬實境和大數據儲存"],
  "NLP 令機械人理解人類語言，機器學習令它由過往對話中改進。",
  "A customer-service chatbot must understand customers' sentences and get more accurate from past chats. Which two technologies does it chiefly combine?",
  ["Natural language processing and machine learning", "3D printing and augmented reality", "Blockchain and the Internet of Things", "Virtual reality and big-data storage"],
  "NLP lets the bot understand human language and machine learning lets it improve from earlier conversations.", 0)
M("x-e1-five-v", 'E', 1, ['大數據'], "以下哪一項**不是**大數據「五個 V」特徵之一？",
  ["生動性（Vividness）", "數量（Volume）", "真實性（Veracity）", "價值（Value）"],
  "五個 V 是 Volume、Variety、Velocity、Veracity、Value；沒有 Vividness。",
  "Which of these is **not** one of the 'five Vs' of big data?",
  ["Vividness", "Volume", "Veracity", "Value"],
  "The five Vs are Volume, Variety, Velocity, Veracity and Value; there is no 'Vividness'.", 0)
YN("x-e1-bigdata-types", 'E', 1, ['大數據'], "大數據是否可以同時包括表格式的結構化數據，以及相片、影片和帖文等非結構化數據？",
   "大數據的「多樣性」正是指它包含結構化、半結構化和非結構化數據。",
   "Can big data include both structured table data and unstructured data such as photos, videos and posts?",
   "'Variety' means big data covers structured, semi-structured and unstructured data.", True)
M("x-e1-datasci-aim", 'E', 2, ['數據科學'], "數據分析員研究三年的飯堂銷售紀錄，想找出哪些食物在下雨天特別暢銷。這反映數據科學的主要用途是：",
  ["從大量數據中分析並找出有用的見解", "以資料庫系統有系統地儲存紀錄", "用 SQL 語句取出資料", "把數據畫成頁面讓人閱讀"],
  "數據科學的核心是分析大型數據集以取得見解；儲存、查詢和展示只是輔助工作。",
  "An analyst studies three years of canteen sales to find which foods sell best on rainy days. This shows the main purpose of data science is:",
  ["to analyse large data sets for useful insight", "to store records systematically in a DBMS", "to retrieve data with SQL statements", "to lay data out as a readable page"],
  "Data science is chiefly about analysing large data sets to gain insight; storing, querying and presenting are supporting tasks.", 0)
M("x-e1-iot-not", 'E', 1, ['物聯網'], "以下哪一項**不是**物聯網的例子？",
  ["普通的口袋計數機", "雪櫃門開得太久時會向手機發出通知", "透過手機遙控的智能冷氣機", "回報水位的智能水錶"],
  "物聯網的裝置要有感應或控制功能並連上網絡；普通計數機沒有連線。",
  "Which of these is **not** an example of the Internet of Things?",
  ["An ordinary pocket calculator", "A fridge that notifies your phone when the door stays open", "An air-conditioner controlled from a phone app", "A water meter that reports the water level"],
  "IoT devices sense or act and are connected to a network; an ordinary calculator is not connected.", 0)
M("x-e1-vr-id", 'E', 1, ['虛擬實境'], "戴上頭戴式裝置後，使用者完全看不到真實房間，只見電腦生成的海底世界。這是：",
  ["虛擬實境（VR）", "擴增實境（AR）", "三維打印", "物聯網"],
  "VR 提供完全數碼化的環境；AR 則把數碼資訊疊加在真實世界之上。",
  "After putting on a headset the user cannot see the real room at all, only a computer-made undersea world. This is:",
  ["Virtual reality (VR)", "Augmented reality (AR)", "3D printing", "The Internet of Things"],
  "VR gives a fully digital environment; AR overlays digital information on the real world.", 0)
M("x-e1-ai-medical", 'E', 2, ['人工智能', '醫療'], "以下哪些屬於 AI 在醫療方面的應用？\n(1) 在掃描影像中標示可疑腫瘤　(2) 預測病人是否可能再度入院　(3) 把病人名單按姓氏順序排列",
  ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "影像判讀和以歷史數據預測結果都是 AI 的應用；按姓氏排序只是普通的排序功能。",
  "Which of these are medical applications of AI?\n(1) Marking suspicious tumours on scan images  (2) Predicting whether a patient is likely to be readmitted  (3) Listing patients in surname order",
  ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Reading images and predicting outcomes from historical data are AI applications; listing names in order is an ordinary sort.", 0)
M("x-e1-iot-coldstore", 'E', 2, ['物聯網', '倉庫'], "一間冷藏倉庫在每個貨架裝上溫度感應器，讀數經網絡傳到管理員手機，超出範圍時自動警報。這是物聯網在倉庫的哪種應用？",
  ["實時監察貨物存放環境", "用程式碼自動編寫庫存系統", "用圖像辨識認出貨物種類", "預測下季的銷售量"],
  "感應器加網絡連線，即時回報環境狀況，是物聯網；其餘選項分別是編程、圖像辨識和數據預測。",
  "A cold-storage warehouse fits a temperature sensor on every shelf; readings travel over the network to the manager's phone and alarm when out of range. Which IoT use is this?",
  ["Monitoring storage conditions in real time", "Writing the inventory software automatically", "Using image recognition to tell goods apart", "Forecasting next quarter's sales"],
  "Sensors plus a network connection reporting conditions live is IoT; the others are programming, image recognition and prediction.", 0)

# short questions 1.1
M("x-e1-sup-unsup-same", 'E', 1, ['機器學習'], "監督式學習和非監督式學習在訓練方法上有什麼共通點？",
  ["兩者都用訓練資料集去找出數據中的規律", "兩者的訓練資料都必須附有標籤", "兩者都靠環境的獎懲來學習", "兩者都不需要任何訓練資料"],
  "兩種方法都要用訓練資料來找規律；分別在於有沒有標籤。靠獎懲回饋的是強化學習。",
  "What do supervised and unsupervised learning have in common in how they are trained?",
  ["Both use a training data set to find patterns in the data", "Both need every training example to be labelled", "Both learn from rewards and penalties", "Neither needs any training data"],
  "Both use training data to find patterns; they differ in whether labels exist. Reward/penalty feedback belongs to reinforcement learning.", 0)
M("x-e1-sup-unsup-diff", 'E', 2, ['機器學習'], "以下哪項最能說明監督式與非監督式學習的主要分別？",
  ["監督式需要標籤資料，非監督式不需要", "監督式只能處理文字，非監督式只能處理圖像", "監督式不用電腦，非監督式要用電腦", "監督式一定比非監督式準確"],
  "分別在於訓練資料有沒有標籤；兩者都可處理各類數據，準確程度視乎問題與資料。",
  "Which statement best captures the main difference between supervised and unsupervised learning?",
  ["Supervised needs labelled data; unsupervised does not", "Supervised handles only text; unsupervised handles only images", "Supervised needs no computer; unsupervised does", "Supervised is always more accurate than unsupervised"],
  "The difference is whether the training data carries labels; both can handle many data types and accuracy depends on the problem and data.", 0)
F("x-e1-rl-name", 'E', 1, ['機器學習', '強化學習'], "除了監督式、非監督式和半監督式，另一種靠「行動後取得獎勵或懲罰回饋」來學習的模式叫＿＿＿＿學習。（填中文或英文名稱）",
  "這種模式叫強化學習（reinforcement learning），模型由行動所得的回饋改進決策。",
  "Besides supervised, unsupervised and semi-supervised, the mode that learns from rewards or penalties after each action is called ____ learning. (one word)",
  "It is reinforcement learning: the model improves its decisions from feedback on its actions.", ["reinforcement", "強化", "強化學習"])
F("x-e1-nlp-abbr", 'E', 1, ['自然語言處理'], "讓電腦理解和處理人類語言（如中文、英文）的 AI 領域，英文縮寫是什麼？",
  "自然語言處理的英文是 Natural Language Processing，縮寫為 NLP。",
  "The AI field that lets computers understand and process human languages such as Chinese or English has which abbreviation?",
  "Natural Language Processing, abbreviated NLP.", ["NLP"])
M("x-e1-nlp-chatbot", 'E', 2, ['自然語言處理', '聊天機械人'], "NLP 對聊天機械人有什麼重要作用？",
  ["使機械人能理解用家的語句並作出恰當回應", "令機械人的外殼更耐用", "令機械人不再需要電源", "令機械人自動升級硬件"],
  "NLP 令機械人明白人類語言，回應更準確，從而改善使用體驗。",
  "What is the significance of NLP to a chatbot?",
  ["It lets the bot understand users' sentences and reply appropriately", "It makes the bot's casing more durable", "It removes the need for a power supply", "It upgrades the hardware automatically"],
  "NLP lets the bot grasp human language and reply accurately, improving the user experience.", 0)
M("x-e1-nlp-translate", 'E', 1, ['自然語言處理'], "除聊天機械人外，以下哪項也是 NLP 的應用？",
  ["把中文網頁自動翻譯成英文", "辨認掃描片中的骨折位置", "規劃送貨車的最短路線", "以感應器偵測溫度"],
  "機器翻譯處理的是人類語言，屬 NLP；其餘分別屬圖像辨識、路線運算和感應。",
  "Besides chatbots, which of these is also an NLP application?",
  ["Automatically translating a Chinese web page into English", "Locating a fracture on a scanned image", "Planning the shortest delivery route", "Detecting temperature with a sensor"],
  "Machine translation processes human language, so it is NLP; the others are image recognition, route computation and sensing.", 0)
YN("x-e1-nlp-sentiment", 'E', 2, ['自然語言處理'], "分析大量網上帖文，判斷網民對新產品是正面還是負面，是否屬於 NLP 的應用？",
   "這叫情感分析（sentiment analysis），要理解文字的語氣和意思，屬 NLP。",
   "Analysing many online posts to tell whether netizens feel positively or negatively about a new product: is this an NLP application?",
   "This is sentiment analysis, which needs the meaning and tone of text, so it is NLP.", True)
M("x-e1-structured", 'E', 1, ['大數據', '結構化數據'], "以下哪一項是**結構化數據**？",
  ["學生成績資料庫中的分數欄", "一段家長會的錄音", "學生拍攝的短片", "社交媒體上的自由發表帖文"],
  "結構化數據有固定格式（例如表格的行和列），容易查詢和排序；錄音、影片和自由文字屬非結構化。",
  "Which of these is **structured data**?",
  ["The marks column in a student-results database", "A recording of a parents' meeting", "A short video shot by a student", "A free-form post on social media"],
  "Structured data has a fixed format such as table rows and columns; recordings, videos and free text are unstructured.", 0)
M("x-e1-unstructured", 'E', 1, ['大數據', '非結構化數據'], "以下哪一項是**非結構化數據**？",
  ["客戶服務電話的錄音", "商品價目表（貨號與價錢）", "航班時間表", "銀行戶口的交易紀錄表"],
  "錄音沒有固定的欄位格式，屬非結構化；價目表、時間表和交易紀錄都是整齊的表格數據。",
  "Which of these is **unstructured data**?",
  ["Recordings of customer-service phone calls", "A price list of product codes and prices", "A flight timetable", "A table of bank-account transactions"],
  "A recording has no fixed fields, so it is unstructured; price lists, timetables and transaction tables are orderly tabular data.", 0)
M("x-e1-veracity", 'E', 2, ['大數據', '五個V'], "分析員發現某些網上評論是商戶雇人撰寫的假好評，令數據不可靠。這問題與大數據哪個 V 有關？",
  ["真實性（Veracity）", "速度（Velocity）", "數量（Volume）", "多樣性（Variety）"],
  "Veracity 指數據的準確與可信程度；假評論令數據失真。",
  "An analyst finds that some online reviews are fake praise written by hired people, making the data unreliable. Which V of big data does this concern?",
  ["Veracity", "Velocity", "Volume", "Variety"],
  "Veracity is how accurate and trustworthy the data is; fake reviews distort it.", 0)
M("x-e1-value", 'E', 2, ['大數據', '五個V'], "公司收集了龐大的數據，但分析後得不到任何可用來決策的結論。這說明問題出在大數據的哪個 V？",
  ["價值（Value）", "速度（Velocity）", "多樣性（Variety）", "數量（Volume）"],
  "Value 指數據能否轉化為有用的見解；數據多不等於有價值。",
  "A company has gathered huge amounts of data, yet analysis gives no conclusion it can use for decisions. Which V is lacking?",
  ["Value", "Velocity", "Variety", "Volume"],
  "Value is whether data can be turned into useful insight; having a lot of data does not mean it is valuable.", 0)
F("x-e1-velocity-fill", 'E', 2, ['大數據', '五個V'], "每秒有數千宗信用卡交易湧入系統，必須即時處理以偵測詐騙。這描述的是大數據哪個 V？（填英文）",
  "數據產生和傳入的速度極快，需要即時處理，這是 Velocity（速度）。",
  "Thousands of card payments arrive every second and must be checked at once to catch fraud. Which V of big data is this? (English word)",
  "The data arrives extremely fast and needs real-time handling: Velocity.", ["velocity"])
M("x-e1-ar-vr-diff", 'E', 1, ['擴增實境', '虛擬實境'], "擴增實境（AR）與虛擬實境（VR）的主要分別是：",
  ["AR 把數碼資訊疊加在真實世界上，VR 令使用者置身完全數碼的環境", "AR 只能用於遊戲，VR 只能用於教學", "AR 需要頭戴式裝置，VR 完全不需要", "AR 是三維打印，VR 是二維打印"],
  "AR 保留真實環境並加上虛擬內容；VR 以虛擬環境取代真實環境。",
  "What is the main difference between augmented reality (AR) and virtual reality (VR)?",
  ["AR overlays digital information on the real world; VR immerses the user in a fully digital environment", "AR is only for games and VR only for teaching", "AR needs a headset and VR needs none", "AR is 3D printing and VR is 2D printing"],
  "AR keeps the real surroundings and adds virtual content; VR replaces them with a virtual environment.", 0)
M("x-e1-vr-edu", 'E', 1, ['虛擬實境', '教育'], "以下哪項是 VR 在教育上的合適應用？",
  ["讓學生置身虛擬化學實驗室，安全地練習實驗步驟", "用手機相機對準星圖，在真實夜空上顯示星座名稱", "把課本掃描成 PDF", "用 3D 打印機打印教具"],
  "VR 令學生沉浸在完全虛擬的環境；對準真實夜空顯示標籤的是 AR。",
  "Which is a suitable use of VR in education?",
  ["Students practise experiment steps safely in a virtual chemistry lab", "Pointing a phone camera at the real night sky to see constellation names", "Scanning a textbook into a PDF", "Printing teaching models on a 3D printer"],
  "VR immerses students in a fully virtual setting; showing labels over the real sky is AR.", 0)
M("x-e1-ar-edu", 'E', 1, ['擴增實境', '教育'], "以下哪項是 AR 在教育上的合適應用？",
  ["用平板電腦對準展品，畫面在實物上疊出歷史說明", "戴上頭盔進入完全虛擬的太空站", "把試卷用密碼加密", "用網絡計劃表安排上課日程"],
  "AR 在真實物件上疊加數碼資訊；完全虛擬的太空站屬 VR。",
  "Which is a suitable use of AR in education?",
  ["Aiming a tablet at an exhibit so historical notes appear over the real object", "Wearing a headset to enter a completely virtual space station", "Encrypting an exam paper with a password", "Planning lesson dates with a network chart"],
  "AR overlays digital information on real objects; a fully virtual space station is VR.", 0)
M("x-e1-fdm", 'E', 1, ['三維打印', 'FDM'], "某種 3D 打印機把塑膠線材加熱至熔化，經噴嘴逐層擠出成型。這是哪種技術？",
  ["熔融沉積成型（FDM）", "立體光刻（SLA）", "選擇性激光燒結（SLS）", "激光雕刻"],
  "FDM 使用熱塑性線材，熔化後逐層擠出。",
  "A 3D printer heats plastic filament until it melts and squeezes it out of a nozzle layer by layer. Which technology is this?",
  ["Fused deposition modelling (FDM)", "Stereolithography (SLA)", "Selective laser sintering (SLS)", "Laser engraving"],
  "FDM melts thermoplastic filament and extrudes it layer by layer.", 0)
M("x-e1-sla", 'E', 1, ['三維打印', 'SLA'], "某種 3D 打印機用紫外光照射液態樹脂，使它逐層固化。這是哪種技術？",
  ["立體光刻（SLA）", "熔融沉積成型（FDM）", "選擇性激光燒結（SLS）", "噴墨打印"],
  "SLA 以紫外光令液態樹脂硬化，適合細緻的物件。",
  "A 3D printer shines ultraviolet light on liquid resin so that it hardens layer by layer. Which technology is this?",
  ["Stereolithography (SLA)", "Fused deposition modelling (FDM)", "Selective laser sintering (SLS)", "Inkjet printing"],
  "SLA hardens liquid resin with UV light and suits fine detail.", 0)
M("x-e1-sls", 'E', 1, ['三維打印', 'SLS'], "某種 3D 打印機用激光把鋪在平台上的粉末融合成固體，逐層堆疊。這是哪種技術？",
  ["選擇性激光燒結（SLS）", "熔融沉積成型（FDM）", "立體光刻（SLA）", "雷射打印"],
  "SLS 用激光燒結粉末物料。",
  "A 3D printer uses a laser to fuse powder spread on a platform into a solid, one layer at a time. Which technology is this?",
  ["Selective laser sintering (SLS)", "Fused deposition modelling (FDM)", "Stereolithography (SLA)", "Laser (page) printing"],
  "SLS sinters powdered material with a laser.", 0)
M("x-e1-3d-adv", 'E', 1, ['三維打印'], "工廠採用 3D 打印生產，主要優點是：",
  ["能較快、較低成本地製作複雜設計", "打印出來的物件永不損壞", "不需要任何設計檔案", "完全不用電力"],
  "3D 打印按數碼模型逐層成型，複雜形狀也較易製作，並可降低模具成本。",
  "A factory adopts 3D printing. What is the main advantage?",
  ["Complex designs can be made quickly and at lower cost", "Printed objects can never break", "No design file is needed", "It uses no electricity"],
  "A 3D printer builds from a digital model layer by layer, so complex shapes are easier and tooling cost drops.", 0)

# long questions 1
M("x-e1-pipe-x", 'E', 2, ['機器學習', '訓練流程'], "小明想訓練模型辨認校園內的植物葉片，流程如下圖。步驟 X 應該是什麼？",
  ["清理和整理數據", "訓練模型", "把模型發布到網上", "購買更多伺服器"],
  "收集數據後，先清理（刪去重複、修正不一致或錯誤的資料），再用整理好的數據訓練模型，最後測試。",
  "Ben wants to train a model to recognise plant leaves on campus; the procedure is in the diagram. What is Step X?",
  ["Clean and tidy the data", "Train the model", "Publish the model online", "Buy more servers"],
  "After collecting data you first clean it (remove duplicates, fix inconsistent or wrong entries), then train on the tidy data, then test.", 0, fig=PIPE)
M("x-e1-pipe-y", 'E', 2, ['機器學習', '訓練流程'], "承上圖，小明已完成步驟 X。步驟 Y 要做的是：",
  ["用整理好的數據訓練模型", "再次收集同一批數據", "刪除所有訓練數據", "直接把模型交給用家而不測試"],
  "步驟 Y 是訓練模型：讓演算法從整理好的數據學習，之後才用新數據測試。",
  "In the same diagram Ben has finished Step X. What does Step Y do?",
  ["Trains the model on the tidied data", "Collects the same data again", "Deletes all the training data", "Hands the model to users without testing"],
  "Step Y is training: the algorithm learns from the tidied data, and only then is it tested on new data.", 0, fig=PIPE)
M("x-e1-clean", 'E', 2, ['機器學習', '數據清理'], "整理訓練數據時，下列哪項**不屬於**數據清理的工作？",
  ["在原有圖片上加入數千張自己想像的假圖", "刪除重複的圖片", "修正標錯的標籤", "移除損壞無法開啟的檔案"],
  "清理是去除重複、修正錯誤和不一致；憑空捏造圖片會令數據失真。",
  "While preparing training data, which of these is **not** part of data cleaning?",
  ["Adding thousands of invented pictures to the original set", "Deleting duplicate pictures", "Correcting wrongly tagged labels", "Removing damaged files that cannot be opened"],
  "Cleaning removes duplicates and fixes errors and inconsistencies; inventing pictures distorts the data.", 0)
M("x-e1-label-fig", 'E', 2, ['機器學習', '監督式學習'], "果農用下圖的訓練集教電腦分辨水果的熟與生。這是哪種訓練方法？",
  ["監督式學習，因為每個圖像都有標籤", "非監督式學習，因為沒有人參與", "強化學習，因為有顏色", "非監督式學習，因為用了圖像"],
  "每張圖像都附有「熟／生」標籤，所以是監督式學習；用圖像並不代表沒有標籤。",
  "A fruit farmer teaches a computer to tell ripe from unripe fruit using the training set in the diagram. Which training method is this?",
  ["Supervised learning, because every picture has a tag", "Unsupervised learning, because no human is involved", "Reinforcement learning, because there are colours", "Unsupervised learning, because pictures are used"],
  "Every picture carries a ripe/unripe tag, so it is supervised learning; using images does not mean there are no labels.", 0, fig=LAB)
M("x-e1-more-data", 'E', 2, ['機器學習', '準確度'], "果農的辨認模型不夠準確。在不改變訓練方法的前提下，下列哪項最可能提升準確度？",
  ["加入更多、更多樣的已標籤圖片", "把所有標籤刪除", "只留下三張圖片", "改用較小的螢幕顯示結果"],
  "訓練例子越多、越多樣，模型越能掌握規律；刪去標籤會變成另一種訓練方式。",
  "The farmer's model is not accurate enough. Keeping the same training method, which change is most likely to raise accuracy?",
  ["Add more and more varied labelled pictures", "Delete all the labels", "Keep only three pictures", "Show results on a smaller screen"],
  "More and more varied examples help the model capture the pattern; deleting labels would change the training method.", 0)
M("x-e1-img-social", 'E', 2, ['圖像辨識', '社交媒體'], "某相片分享平台希望在用戶上載時，自動偵測並隱藏不當圖片。最適合使用哪項技術？",
  ["圖像辨識", "區塊鏈", "三維打印", "數碼簽署"],
  "圖像辨識能分析上載的圖像內容並分類，適合自動篩查不當圖片。",
  "A photo-sharing platform wants to detect and hide inappropriate pictures automatically when users upload them. Which technology suits best?",
  ["Image recognition", "Blockchain", "3D printing", "Digital signatures"],
  "Image recognition analyses the content of uploaded pictures and classifies them, so it suits automatic screening.", 0)
M("x-e1-img-checkout", 'E', 2, ['圖像辨識', '零售'], "學校食堂的收銀機以鏡頭看一眼餐盤，就自動認出盤上的食物並計算價錢，免去逐項輸入。這是哪項技術的應用？",
  ["圖像辨識", "自然語言處理", "擴增實境", "物聯網感應器的溫度偵測"],
  "鏡頭辨認食物種類，屬電腦視覺中的圖像辨識。",
  "A canteen till glances at the tray through a camera, recognises each food item and totals the price without manual entry. Which technology is this?",
  ["Image recognition", "Natural language processing", "Augmented reality", "Temperature sensing by IoT"],
  "A camera identifying the kinds of food is image recognition, part of computer vision.", 0)
M("x-e1-img-health", 'E', 2, ['圖像辨識', '醫療'], "醫院使用 AI 檢視胸部 X 光片，為醫生標示疑似病變的位置。這屬於圖像辨識在哪方面的應用？",
  ["醫療診斷輔助", "社交媒體內容管理", "零售收銀", "軟件版權保護"],
  "分析醫學影像協助診斷，是圖像辨識在醫療的應用。",
  "A hospital uses AI to look at chest X-rays and mark suspected abnormal areas for the doctor. Which field is this image-recognition use?",
  ["Assisting medical diagnosis", "Social-media content control", "Retail checkout", "Software copyright protection"],
  "Analysing medical images to help diagnosis is image recognition applied to healthcare.", 0)
F("x-e1-speech-rec", 'E', 2, ['模式識別', '語音辨識'], "圖像辨識是模式識別的一種。另一種例子是智能喇叭聽懂你說的指令，這叫＿＿＿＿辨識。（填中文或英文）",
  "智能喇叭把聲音轉成指令，用的是語音辨識（speech recognition），同屬模式識別。",
  "Image recognition is a kind of pattern recognition. Another is a smart speaker understanding your spoken commands, called ____ recognition. (one word)",
  "A smart speaker turns sound into commands using speech recognition, also a pattern-recognition task.", ["speech", "voice", "語音", "聲音"])
M("x-e1-fridge-ai", 'E', 2, ['人工智能', '智能家居'], "某公司研發智能雪櫃，以下哪項是 AI 的應用？",
  ["用鏡頭認出雪櫃內的食物並提示快將過期", "把雪櫃外殼印上商標", "用較厚的隔熱物料保溫", "把電源線加長"],
  "用鏡頭辨認食物種類屬圖像辨識，是 AI 的應用；其餘是外觀、物料或配件，與 AI 無關。",
  "A company develops a smart fridge. Which feature is an AI application?",
  ["Using a camera to recognise food inside and warn when it is near expiry", "Printing a logo on the casing", "Using thicker insulation to keep cold", "Making the power cable longer"],
  "Identifying food with a camera is image recognition, an AI application; the others are appearance, materials or accessories.", 0)
M("x-e1-fridge-ds", 'E', 3, ['數據科學', '智能家居'], "智能雪櫃的使用紀錄顯示某家庭每逢星期五晚牛奶消耗最快。系統據此建議在星期四補貨。這是以下哪項技術的應用？",
  ["數據科學：分析用戶習慣以作預測", "三維打印：製作牛奶盒", "擴增實境：顯示虛擬雪櫃", "區塊鏈：保護食物版權"],
  "分析大量使用紀錄、找出規律並預測需要，屬數據科學。",
  "A smart fridge's usage log shows that a household uses milk fastest on Friday evenings, so it suggests restocking on Thursday. Which technology is applied?",
  ["Data science: analysing user habits to predict", "3D printing: making the milk carton", "Augmented reality: showing a virtual fridge", "Blockchain: protecting food copyright"],
  "Analysing a lot of usage records, finding the pattern and predicting the need is data science.", 0)
YN("x-e1-fridge-iot", 'E', 2, ['物聯網', '智能家居'], "智能雪櫃讓用戶在外出時用手機查看雪櫃內的溫度和門是否關妥，這是否物聯網的應用？",
   "雪櫃的感應器經網絡把狀態傳到手機，用戶亦可遙控，正是物聯網。",
   "A smart fridge lets the owner check its temperature and whether the door is closed from a phone while away. Is this an IoT application?",
   "The fridge's sensors send status over the network to the phone, and it can be controlled remotely: that is IoT.", True)
M("x-e1-proto-adv", 'E', 2, ['三維打印', '原型'], "設計師用 3D 打印製作新產品的原型，主要好處是：",
  ["可以快速製成，方便測試和修改設計", "原型打印出來就等於可直接大量出售", "不再需要任何設計圖", "原型永不需要修改"],
  "3D 打印令原型快速成形，設計師可及早測試和改進，然後才投入大量生產。",
  "A designer 3D-prints a prototype of a new product. What is the main benefit?",
  ["It can be made quickly, so the design can be tested and refined", "The prototype can be sold in bulk immediately", "No design drawing is needed any more", "The prototype never needs revising"],
  "3D printing makes prototypes fast, so designers can test and improve before mass production.", 0)
M("x-e1-fdm-cheaper", 'E', 2, ['三維打印', 'FDM', 'SLA'], "與 SLA 比較，使用 FDM 打印原型的優點是：",
  ["機器和物料成本一般較低", "能做出最幼細複雜的零件", "使用紫外光，所以更安全", "不需要打印任何物料"],
  "FDM 打印機和線材較便宜；SLA 的優勢在於細緻度。",
  "Compared with SLA, what is an advantage of using FDM for a prototype?",
  ["Machines and materials are generally cheaper", "It makes the finest and most intricate parts", "It uses UV light, so it is safer", "It needs no printing material"],
  "FDM printers and filament cost less; SLA's strength is fine detail.", 0)
M("x-e1-sla-detail", 'E', 2, ['三維打印', 'FDM', 'SLA'], "與 FDM 比較，使用 SLA 的優點是：",
  ["可打印較精細、複雜的部件", "成本一定較低", "只用塑膠線材", "不會產生任何化學物料"],
  "SLA 用光固化樹脂，表面細緻，適合精細複雜的零件。",
  "Compared with FDM, what is an advantage of SLA?",
  ["It can print finer, more intricate parts", "It is always cheaper", "It uses plastic filament only", "It involves no chemicals at all"],
  "SLA cures resin with light, giving smooth, detailed surfaces that suit intricate parts.", 0)
M("x-e1-sla-safety", 'E', 2, ['三維打印', 'SLA', '安全'], "為什麼有人認為 SLA 打印機比 FDM 較需注意安全？",
  ["因為涉及紫外光源和液態樹脂", "因為它會產生高電壓雷擊", "因為它需要放射性物料", "因為它的打印速度太慢"],
  "SLA 使用紫外光及液態樹脂，操作時要避免眼睛、皮膚接觸。",
  "Why do some people say an SLA printer needs more safety care than an FDM printer?",
  ["It involves a UV light source and liquid resin", "It produces high-voltage electric shocks", "It needs radioactive material", "Its printing speed is too slow"],
  "SLA uses UV light and liquid resin, so eyes and skin must be protected.", 0)
M("x-e1-qc-ai", 'E', 3, ['人工智能', '質量控制'], "電子產品工廠在生產線上用鏡頭加 AI 檢查每塊電路板有沒有焊接缺陷。這運用 AI 作質量控制的方式是：",
  ["以圖像辨識偵測產品缺陷", "預測下年度的生產成本", "替員工計算薪金", "備份生產數據"],
  "AI 圖像辨識能即時發現生產中的缺陷或異常。",
  "An electronics factory uses cameras with AI to check every circuit board for soldering faults. How does this use AI for quality control?",
  ["Image recognition detects defects in the product", "It predicts next year's production cost", "It calculates staff salaries", "It backs up production data"],
  "AI image recognition can spot defects or abnormalities on the production line as they happen.", 0)
M("x-e1-qc-ds", 'E', 3, ['數據科學', '質量控制'], "工廠分析多個月的機器震動和溫度紀錄，預測哪部機器快要出故障。這是數據科學在質量控制上的哪種作用？",
  ["分析生產數據以預測問題或故障", "用鏡頭逐件檢查成品", "令機器人自行行走", "把產品圖樣打印出來"],
  "數據科學分析歷史生產數據、找出規律，以預測潛在問題；用鏡頭檢查成品屬 AI 圖像辨識。",
  "A factory analyses months of machine vibration and temperature records to predict which machine is about to fail. What does data science contribute to quality control here?",
  ["Analysing production data to predict problems or failures", "Inspecting each finished item with a camera", "Making robots walk by themselves", "Printing out product drawings"],
  "Data science analyses historical production data for patterns and predicts issues; camera inspection of items is AI image recognition.", 0)
YN("x-e1-fridge-iot2", 'E', 2, ['物聯網', '智能家居'], "智能雪櫃的門一直沒關好時，會經網絡向手機發出即時提示。這是否體現物聯網的「即時狀態回報」功能？",
   "裝置把狀態即時經網絡傳給用戶，是物聯網的典型功能。",
   "When the smart fridge door is left open it sends a real-time alert to the owner's phone over the network. Does this show the IoT feature of real-time status reporting?",
   "A device reporting its status to the user over the network in real time is a typical IoT function.", True)

# ================================================================ Chapter 2: health and ethical issues
def _posture(l):
    z = l == 'zh'
    b = ''
    b += line(40, 250, 300, 250, sw=3)                      # floor
    b += line(80, 160, 190, 160, GOLD, 5)                   # desk
    b += line(100, 160, 100, 250, GOLD, 4)
    b += line(180, 160, 180, 250, GOLD, 4)
    b += box(60, 40, 90, 60, '', stroke=BLUE, fill=BG2)     # monitor, top far above eye
    b += line(105, 100, 105, 160, BLUE, 4)
    b += circ(260, 100, 20, fill=BG1)                       # head
    b += line(255, 120, 245, 190, sw=5)                     # back leaning
    b += line(245, 190, 215, 195, sw=5)                     # thigh
    b += line(215, 195, 215, 250, sw=5)                     # shin
    b += line(250, 135, 195, 150, sw=4)                     # arm to desk
    b += text(105, 125, '顯示器' if z else 'screen', 13)
    return svg(340, 275, b)


POSTURE = {'zh': _posture('zh'), 'en': _posture('en')}

M("x-e2-cvs-cause", 'E', 1, ['健康', '電腦視覺綜合症'], "以下哪種做法最容易引致電腦視覺綜合症（CVS）？",
  ["連續幾小時盯着屏幕而很少眨眼和休息", "長時間坐在沒有靠背的椅子上", "每天用手寫筆記", "整天戴着耳機聽音樂"],
  "CVS 來自長時間注視屏幕、眨眼減少所造成的眼睛疲勞；坐姿不良會引致背痛，耳機則關乎聽力。",
  "Which habit is most likely to cause Computer Vision Syndrome (CVS)?",
  ["Staring at a screen for hours with little blinking or rest", "Sitting on a chair with no back support for a long time", "Writing notes by hand every day", "Wearing headphones all day to listen to music"],
  "CVS is eye fatigue from long screen use and reduced blinking; poor seating causes back pain and headphones relate to hearing.", 0)
M("x-e2-cvs-symptom", 'E', 2, ['健康', '電腦視覺綜合症'], "以下哪些是 CVS 的常見徵狀？\n(1) 頭痛和視力模糊　(2) 手腕腫脹和刺痛　(3) 下背疼痛",
  ["只有 (1)", "只有 (2)", "只有 (3)", "(1)、(2) 和 (3)"],
  "CVS 是眼睛的問題：頭痛、視力模糊、眼乾。手腕腫痛屬 RSI，下背痛與坐姿有關。",
  "Which of these are common symptoms of CVS?\n(1) Headache and blurred vision  (2) Swollen, tingling wrists  (3) Lower-back pain",
  ["(1) only", "(2) only", "(3) only", "(1), (2) and (3)"],
  "CVS is an eye problem: headaches, blurred vision, dry eyes. Wrist pain is RSI and back pain comes from posture.", 0)
M("x-e2-sitting-long", 'E', 2, ['健康', '坐姿'], "連續坐在電腦前數小時而不起身，可能引致：\n(1) 下背僵硬　(2) 腿部血液循環不良　(3) 聽力下降",
  ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "久坐會令背部僵硬和腿部循環變差；聽力下降與音量有關，與久坐無關。",
  "Sitting at a computer for hours without getting up may cause:\n(1) A stiff lower back  (2) Poor blood circulation in the legs  (3) Hearing loss",
  ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Long sitting stiffens the back and slows leg circulation; hearing loss relates to volume, not sitting.", 0)
M("x-e2-rsi-device", 'E', 1, ['健康', '重複性勞損'], "哪種裝置有助減低重複性勞損（RSI）的機會？",
  ["分體式人體工學鍵盤", "更小的觸控屏幕", "更亮的屏幕背光", "加大鍵盤的按鍵數目"],
  "人體工學鍵盤令手腕保持自然角度，減少勞損；屏幕大小和亮度與 RSI 無關。",
  "Which device can help reduce the chance of repetitive strain injury (RSI)?",
  ["A split ergonomic keyboard", "A smaller touch screen", "A brighter backlight", "A keyboard with more keys"],
  "An ergonomic keyboard keeps the wrists at a natural angle; screen size and brightness are unrelated to RSI.", 0)
M("x-e2-good-practice", 'E', 2, ['健康', '人體工學'], "以下哪些是使用電腦的良好做法？\n(1) 雙腳平放在地上　(2) 屏幕頂部與眼睛同高或略低　(3) 手腕向上屈起並壓在桌邊",
  ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "雙腳平放和屏幕不高於視線是好習慣；手腕屈起壓桌邊會壓迫神經，應保持與前臂成一直線。",
  "Which of these are good practice when using a computer?\n(1) Feet flat on the floor  (2) Top of the screen level with or slightly below the eyes  (3) Wrists bent upward and pressed on the desk edge",
  ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Feet flat and a screen no higher than eye level are good; bending the wrists against the edge squeezes the nerves, keep them in line with the forearms.", 0)
M("x-e2-posture-fig", 'E', 2, ['健康', '人體工學'], "從圖中的坐姿看，最明顯的問題是什麼？",
  ["顯示器太高，使用者要抬頭看", "地板太平滑", "桌子太矮", "顯示器沒有接電源"],
  "屏幕頂部應與眼睛同高或略低；太高會令頸部後仰，引致頸痛。",
  "Looking at the sitting position in the diagram, what is the most obvious problem?",
  ["The screen is too high, so the user must look up", "The floor is too smooth", "The desk is too low", "The screen is not plugged in"],
  "The top of the screen should be level with or slightly below the eyes; a high screen bends the neck back and causes neck pain.", 0, fig=POSTURE)
M("x-e2-no-ergo", 'E', 1, ['健康', '人體工學'], "以下哪項通常**不需要**講究人體工學設計？",
  ["安裝在電腦主機箱內的硬碟", "辦公椅", "長時間使用的耳機麥克風", "滑鼠"],
  "人體工學針對人與裝置接觸的部分；機箱內的硬碟不會被人手長時間接觸。",
  "Which of these usually does **not** need an ergonomic design?",
  ["A hard disk inside a computer case", "An office chair", "A headset used for long periods", "A mouse"],
  "Ergonomics concerns the parts people touch or use for long periods; a hard disk inside the case is never handled.", 0)
M("x-e2-not-rsi", 'E', 1, ['健康', '重複性勞損'], "以下哪項**不是** RSI 可能引致的後果？",
  ["視力模糊", "肌肉疼痛", "關節或肌腱腫脹", "活動幅度減少"],
  "RSI 影響肌肉、肌腱和關節；視力模糊是 CVS 的徵狀。",
  "Which of these is **not** a possible result of RSI?",
  ["Blurred vision", "Muscle pain", "Swollen joints or tendons", "Reduced range of movement"],
  "RSI affects muscles, tendons and joints; blurred vision is a CVS symptom.", 0)
M("x-e2-phone-night", 'E', 2, ['健康', '智能手機'], "學生每晚躺在牀上用手機看短片至深夜。以下哪些是可能後果？\n(1) 睡眠不足　(2) 眼睛疲勞　(3) 聽力變得更好",
  ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "熬夜看屏幕會損害睡眠和眼睛；用手機看短片不會改善聽力。",
  "A student watches phone videos in bed late every night. Which of these may result?\n(1) Not enough sleep  (2) Tired eyes  (3) Better hearing",
  ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Late-night screen use harms sleep and eyes; it does not improve hearing.", 0)
M("x-e2-userfriendly", 'E', 1, ['平等使用', '用戶友善'], "以下哪項有助建立用戶友善的軟件？",
  ["不同平台上的介面和操作保持一致", "把常用功能隱藏在多層選單內", "使用只有專業人士明白的術語", "加入大量用不着的功能"],
  "介面一致讓用戶容易學習和上手；複雜、隱藏或艱深的設計都會增加使用難度。",
  "Which of these helps make software user-friendly?",
  ["Keeping layout and operation consistent across platforms", "Hiding common functions deep inside menus", "Using jargon only experts understand", "Adding lots of features nobody needs"],
  "Consistency makes the software easy to learn and use; complexity, hidden functions and jargon make it harder.", 0)
M("x-e2-assist-deaf", 'E', 1, ['平等使用', '輔助科技'], "以下哪項是幫助聽障人士的輔助科技？",
  ["影片的即時字幕", "只靠語音的電話選單", "點字顯示器", "把音量調大的喇叭"],
  "字幕把聲音轉成文字，方便聽障人士；點字顯示器是為視障人士而設。",
  "Which of these is an assistive technology for people with hearing impairment?",
  ["Live captions on a video", "A phone menu that works by voice only", "A braille display", "Louder speakers"],
  "Captions turn sound into text; braille displays are for visually impaired users.", 0)
M("x-e2-divide-scenario", 'E', 2, ['平等使用', '數碼鴻溝'], "某偏遠村落沒有寬頻網絡，學生無法參加網上課堂。這個情況反映：",
  ["數碼鴻溝", "網絡欺凌", "版權侵犯", "電腦病毒"],
  "因地理位置而無法使用資訊科技，是數碼鴻溝的成因之一。",
  "A remote village has no broadband, so its students cannot join online lessons. This situation shows:",
  ["the digital divide", "cyberbullying", "copyright infringement", "a computer virus"],
  "Being unable to use IT because of location is one cause of the digital divide.", 0)
M("x-e2-divide-not", 'E', 1, ['平等使用', '數碼鴻溝'], "以下哪項**不是**縮窄數碼鴻溝的策略？",
  ["提高流動數據計劃的收費", "舉辦免費的資訊科技工作坊", "向低收入家庭提供資助", "在社區中心提供免費上網"],
  "提高收費只會令更多人負擔不起；其他做法都能增加人們使用資訊科技的機會。",
  "Which of these is **not** a strategy to narrow the digital divide?",
  ["Raising the price of mobile data plans", "Running free IT workshops", "Giving subsidies to low-income families", "Offering free Internet access in community centres"],
  "Higher prices put access out of more people's reach; the others widen access.", 0)
M("x-e2-hk-divide", 'E', 2, ['平等使用', '數碼鴻溝'], "以下哪些措施有助縮窄香港的數碼鴻溝？\n(1) 在社區會堂提供免費 Wi-Fi　(2) 借出平板電腦給低收入學生　(3) 把所有政府表格改為只限手機程式遞交",
  ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "免費上網和借用設備增加使用機會；只限手機程式會把沒有手機或不懂用的人拒諸門外。",
  "Which measures help narrow the digital divide in Hong Kong?\n(1) Free Wi-Fi in community halls  (2) Lending tablets to low-income students  (3) Making every government form app-only",
  ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Free access and loaned devices widen access; app-only forms shut out people without a smartphone or the skill.", 0)
M("x-e2-dna", 'E', 2, ['道德', '私隱'], "一間公司儲存了客戶的基因檢測結果。這最主要涉及哪類道德問題？",
  ["侵犯私隱", "散播電腦病毒", "侵犯版權", "網絡欺凌"],
  "基因資料極為敏感，若被濫用或洩露，會嚴重侵犯私隱，例如影響保險或就業。",
  "A company stores customers' genetic test results. What is the main ethical concern?",
  ["Invasion of privacy", "Spreading computer viruses", "Copyright infringement", "Cyberbullying"],
  "Genetic data is highly sensitive; misuse or leaks seriously invade privacy, for example affecting insurance or jobs.", 0)
M("x-e2-doxing", 'E', 1, ['道德', '起底'], "未經當事人同意，把陌生人的住址和工作地點發佈到網上以作羞辱，這種行為叫：",
  ["起底（人肉搜索）", "加密", "備份", "防火牆過濾"],
  "起底是未經同意公開他人的個人資料，可能違反《個人資料（私隱）條例》。",
  "Posting a stranger's home address and workplace online to shame them, without their consent, is called:",
  ["doxing", "encryption", "backup", "firewall filtering"],
  "Doxing is publishing someone's personal information without consent and may breach the Personal Data (Privacy) Ordinance.", 0)

# short questions
M("x-e2-cvs-pair", 'E', 1, ['健康', '電腦視覺綜合症'], "以下哪一對是 CVS 的常見徵狀？",
  ["視力模糊和眼睛乾澀", "手指麻痹和手腕腫脹", "背痛和腿部抽筋", "耳鳴和聽力下降"],
  "CVS 的徵狀集中在眼睛：模糊、乾澀、疲勞和頭痛。",
  "Which pair are common symptoms of CVS?",
  ["Blurred vision and dry eyes", "Numb fingers and swollen wrists", "Back pain and leg cramps", "Ringing ears and hearing loss"],
  "CVS symptoms centre on the eyes: blur, dryness, tiredness and headaches.", 0)
M("x-e2-20-20-20", 'E', 1, ['健康', '20-20-20'], "小欣已經連續看屏幕 20 分鐘。按「20-20-20 規則」，她接着應該：",
  ["望向約 20 呎（約 6 米）外的物件 20 秒", "把屏幕亮度調至最高", "再看 20 分鐘才休息", "閉眼 20 分鐘"],
  "每 20 分鐘，望向 20 呎外的東西 20 秒，讓眼肌放鬆，預防 CVS。",
  "Mei has stared at her screen for 20 minutes. Following the '20-20-20 rule', she should next:",
  ["look at something about 20 feet (6 m) away for 20 seconds", "turn the brightness to maximum", "keep looking for another 20 minutes before resting", "close her eyes for 20 minutes"],
  "Every 20 minutes, look at something 20 feet away for 20 seconds to relax the eye muscles and prevent CVS.", 0)
M("x-e2-back-chair", 'E', 1, ['健康', '背痛'], "以下哪項措施最有助預防使用電腦時的背痛？",
  ["使用可調校並有腰部承托的座椅", "把屏幕調得更暗", "使用更大的滑鼠墊", "把鍵盤放在膝上"],
  "有腰部承托的人體工學座椅令脊椎保持自然曲線。",
  "Which measure best helps prevent back pain while using a computer?",
  ["A chair that adjusts and supports the lower back", "Turning the screen darker", "A larger mouse pad", "Putting the keyboard on your lap"],
  "An ergonomic chair with lumbar support keeps the spine in its natural curve.", 0)
YN("x-e2-feet-flat", 'E', 1, ['健康', '背痛'], "坐着使用電腦時，雙腳平放在地上（或腳踏上）是否有助減輕背部負擔？",
   "雙腳有承托，骨盆和脊椎較易保持穩定，減少背痛風險。",
   "When using a computer seated, does keeping both feet flat on the floor (or a footrest) help reduce strain on the back?",
   "With the feet supported the pelvis and spine stay steadier, lowering the risk of back pain.", True)
M("x-e2-addiction-behav", 'E', 2, ['健康', '上網成癮'], "以下哪項最能描述上網成癮的行為？",
  ["無法控制地長時間上網，即使影響學業或睡眠仍不停止", "每天上網十分鐘查看天氣", "為完成功課而上網搜尋資料", "用視像通話與外地親友聊天"],
  "上網成癮的特點是失去自控、過度使用並帶來負面影響。",
  "Which best describes Internet-addicted behaviour?",
  ["Being unable to stop going online for long hours even though studies or sleep suffer", "Spending ten minutes a day checking the weather", "Searching for information to finish homework", "Video-calling relatives abroad"],
  "Internet addiction means loss of self-control and excessive use with harmful effects.", 0)
M("x-e2-addiction-result", 'E', 2, ['健康', '上網成癮'], "過度上網的後果可能包括：",
  ["焦慮和社交孤立", "視力永遠變得更好", "體能大幅提升", "睡眠質素必然改善"],
  "過度上網可能引致焦慮、情緒低落、與人疏離以及睡眠問題。",
  "Possible consequences of excessive Internet use include:",
  ["anxiety and social isolation", "permanently better eyesight", "greatly improved fitness", "guaranteed better sleep"],
  "Too much online time may bring anxiety, low mood, withdrawal from others and sleep problems.", 0)
YN("x-e2-isolation", 'E', 1, ['健康', '上網成癮'], "只顧上網而減少與家人朋友面對面相處，是否可能令人感到孤立？",
   "過度上網會減少真實的社交接觸，可能導致社交孤立。",
   "If someone spends all their time online and sees family and friends less often, may they feel socially isolated?",
   "Excess online time reduces real-life contact and may lead to social isolation.", True)
F("x-e2-divide-fill", 'E', 1, ['平等使用', '數碼鴻溝'], "有機會使用數碼科技的人與沒有機會的人之間的差距，稱為數碼＿＿。（填一字或英文 divide）",
  "這個差距稱為數碼鴻溝（digital divide）。",
  "The gap between people who can use digital technology and those who cannot is called the digital ____. (one word)",
  "It is called the digital divide.", ["鴻溝", "divide", "溝"])
M("x-e2-divide-factor", 'E', 2, ['平等使用', '數碼鴻溝'], "以下哪兩項是造成數碼鴻溝的因素？",
  ["家庭收入和居住地區", "手機的顏色和品牌", "屏幕的尺寸和形狀", "鍵盤的按鍵數目"],
  "收入影響能否負擔設備和上網費，地區影響網絡覆蓋；這是常見的成因。",
  "Which two are factors that contribute to the digital divide?",
  ["Household income and where people live", "Phone colour and brand", "Screen size and shape", "Number of keys on the keyboard"],
  "Income decides whether devices and data can be afforded, and location decides network coverage.", 0)
M("x-e2-screenreader", 'E', 1, ['平等使用', '輔助科技'], "視障用戶使用哪類軟件，能把屏幕上的文字轉為語音讀出來？",
  ["屏幕閱讀器", "試算表", "防毒軟件", "壓縮工具"],
  "屏幕閱讀器把文字轉成語音，是視障人士使用電腦的主要工具。",
  "Which software lets a visually impaired user hear the on-screen text read aloud?",
  ["A screen reader", "A spreadsheet", "Antivirus software", "A file compressor"],
  "A screen reader converts text to speech and is a main tool for blind users.", 0)
M("x-e2-ai-describe", 'E', 2, ['平等使用', '輔助科技', '人工智能'], "一款手機應用程式用 AI 看相機畫面，並用語音說出「前面有一張椅子」。它主要幫助哪類用戶？",
  ["視障人士", "聽障人士", "行動不便但視力正常的人", "只懂外語的人"],
  "AI 把影像描述成語音，為視障人士提供資訊。",
  "A phone app uses AI to look at the camera view and says aloud 'there is a chair ahead'. Which users does it mainly help?",
  ["People with visual impairment", "People with hearing impairment", "People with limited mobility but normal sight", "People who only speak a foreign language"],
  "AI describes images in speech, giving information to blind users.", 0)
M("x-e2-inclusion", 'E', 2, ['平等使用', '輔助科技'], "輔助科技如何促進數碼共融？",
  ["讓殘疾人士也能取得資訊並參與社會活動", "令所有人都必須購買新手機", "令網絡速度更快", "取代所有教師"],
  "輔助科技消除使用障礙，讓不同能力的人都能使用資訊科技。",
  "How does assistive technology promote digital inclusion?",
  ["It lets people with disabilities get information and take part in society", "It forces everyone to buy a new phone", "It makes the network faster", "It replaces all teachers"],
  "Assistive technology removes barriers so people of different abilities can use IT.", 0)
M("x-e2-foi-adv", 'E', 2, ['道德', '資訊自由'], "網上資訊自由的好處是：",
  ["人們可以取得大量不同來源的最新資訊", "所有網上資訊都必然正確", "不需要核實任何消息", "不會有人沉迷上網"],
  "資訊自由令知識和不同觀點容易取得；但不等於資訊都可靠。",
  "A benefit of freedom of information on the Internet is that:",
  ["people can access a wide range of up-to-date information from many sources", "all online information is automatically correct", "no news needs to be checked", "nobody becomes addicted"],
  "Freedom of information makes knowledge and different views easy to reach, but it does not make everything reliable.", 0)
M("x-e2-foi-dis", 'E', 2, ['道德', '資訊自由'], "不受限制的網上資訊自由，其中一個缺點是：",
  ["容易出現不可靠或誤導的資訊，造成假消息", "令電腦運行得更慢", "令所有人失去資訊", "令版權自動失效"],
  "缺乏把關令假消息和誤導資訊容易散播，甚至影響社會穩定。",
  "One disadvantage of unrestricted information on the Internet is:",
  ["unreliable or misleading material can spread as misinformation", "it makes computers run slower", "everyone loses access to information", "copyright automatically expires"],
  "Without gatekeeping, false or misleading information spreads easily and can even upset society.", 0)

# long questions 1
M("x-e2-aid-tech", 'E', 2, ['平等使用', '輔助科技'], "政府推行計劃縮窄數碼鴻溝。為視障人士提供語音輸出的輔助科技，這項措施如何縮窄鴻溝？",
  ["給殘疾人士取得數碼資源所需的工具", "令所有人都有同款手機", "減少網絡用戶人數", "把網站關閉"],
  "輔助科技令身體條件受限的人也能使用數碼服務。",
  "A government scheme aims to narrow the digital divide. How does providing speech-output assistive technology for blind users help?",
  ["It gives disabled people the tools to reach digital resources", "It gives everyone the same phone", "It reduces the number of Internet users", "It closes websites"],
  "Assistive technology lets people with physical limits use digital services.", 0)
M("x-e2-free-wifi", 'E', 2, ['平等使用', '數碼鴻溝'], "在公園和圖書館提供免費 Wi-Fi，主要幫助哪些人？",
  ["家中負擔不起上網費的低收入人士", "已有高速寬頻的人", "不使用任何電子裝置的人", "電腦技術員"],
  "免費 Wi-Fi 令低收入人士也能上網，縮窄經濟因素造成的鴻溝。",
  "Free Wi-Fi in parks and libraries mainly helps:",
  ["low-income people who cannot afford home Internet fees", "people who already have fast broadband", "people who use no electronic devices", "computer technicians"],
  "Free Wi-Fi lets low-income people go online, narrowing the gap caused by money.", 0)
M("x-e2-girls-ict", 'E', 2, ['平等使用', '數碼鴻溝'], "某計劃鼓勵女孩學習編程並投身資訊科技行業。這主要針對哪種造成數碼鴻溝的因素？",
  ["性別", "地理位置", "收入", "年齡"],
  "計劃提高女性在科技界的參與，縮窄性別差距。",
  "A programme encourages girls to learn coding and enter the IT industry. Which cause of the digital divide does it mainly address?",
  ["Gender", "Geographical location", "Income", "Age"],
  "It raises women's participation in technology, narrowing the gender gap.", 0)
M("x-e2-more-training", 'E', 2, ['平等使用', '數碼鴻溝'], "社區為長者開辦班組，教他們使用智能手機和網上服務。這項措施主要屬於：",
  ["提供培訓以提升使用科技的技能", "增加網絡的覆蓋範圍", "資助購買設備", "限制長者上網"],
  "培訓針對「不懂用」的問題，補足技能上的差距。",
  "A community runs classes teaching older people to use smartphones and online services. This measure is mainly:",
  ["training to build skills in using technology", "extending network coverage", "subsidising device purchases", "restricting older people's access"],
  "Training tackles the 'don't know how' problem and closes the skills gap.", 0)
M("x-e2-more-subsidy", 'E', 2, ['平等使用', '數碼鴻溝'], "政府向綜援家庭的學童發放上網費津貼，主要是為了解決哪方面的問題？",
  ["家庭負擔不起設備或上網費", "學生不想上課", "網站語言太多", "電腦太大"],
  "津貼直接減輕經濟負擔，令貧困家庭也能上網。",
  "The government pays an Internet-fee allowance to school children in welfare families. Which problem does this mainly tackle?",
  ["Families cannot afford devices or connection fees", "Students do not want to attend class", "Websites use too many languages", "Computers are too big"],
  "Subsidies ease the cost directly so poorer families can go online.", 0)
M("x-e2-foi-viewpoints", 'E', 2, ['道德', '資訊自由'], "在資訊自由的環境下，市民可以在網上讀到不同立場的報道。這是它的：",
  ["優點：容易接觸多元觀點", "缺點：令人沉迷遊戲", "缺點：令電腦中毒", "優點：保證所有報道都真確"],
  "多元觀點是資訊自由的好處；它不保證內容真確。",
  "Where information is free, citizens can read reports from different viewpoints online. This is its:",
  ["advantage: easy access to varied views", "disadvantage: it makes people addicted to games", "disadvantage: it gives computers viruses", "advantage: it guarantees every report is accurate"],
  "Varied views are a benefit of free information; it does not guarantee accuracy.", 0)
M("x-e2-foi-uncensored", 'E', 2, ['道德', '資訊自由'], "資訊自由的缺點是未經篩選的資訊太多。以下哪項最能說明這個缺點？",
  ["使用者難以分辨可靠與不可靠的來源", "網頁載入得太快", "圖片全部變成黑白", "鍵盤失靈"],
  "資訊氾濫而缺乏把關，令人難以判斷真偽，也可能花太多時間瀏覽。",
  "A drawback of free information is that there is too much unfiltered content. Which best illustrates this?",
  ["Users find it hard to tell reliable sources from unreliable ones", "Web pages load too quickly", "All images turn black and white", "The keyboard stops working"],
  "With a flood of ungated information it is hard to judge what is true, and people may spend too long browsing.", 0)
M("x-e2-health-other", 'E', 2, ['健康'], "除 RSI 外，長期使用電子裝置還可能引致哪些健康問題？",
  ["電腦視覺綜合症和睡眠失調", "骨折和燙傷", "聽力變敏銳和視力增強", "牙齒痛和胃痛"],
  "長時間看屏幕會造成眼睛疲勞（CVS），夜間使用亦影響睡眠。",
  "Besides RSI, which health problems can prolonged use of digital devices cause?",
  ["CVS and sleep disorders", "Fractures and burns", "Sharper hearing and better sight", "Toothache and stomach-ache"],
  "Long screen time tires the eyes (CVS), and night use disturbs sleep.", 0)
M("x-e2-gov-promote1", 'E', 2, ['健康', '政策'], "政府可以怎樣推廣健康使用電子裝置？",
  ["教育市民要適時休息、有意識地使用裝置", "取消所有電子裝置", "要求市民每天上網十小時", "禁止市民使用電腦"],
  "宣傳教育是最合理有效的方法；全面禁止或鼓勵過度使用都不合理。",
  "How can the government promote healthy use of digital devices?",
  ["Educate the public to take breaks and use devices mindfully", "Abolish all electronic devices", "Require ten hours of Internet use a day", "Ban people from using computers"],
  "Public education is the sensible approach; banning everything or encouraging overuse is unreasonable.", 0)
M("x-e2-gov-promote2", 'E', 2, ['健康', '政策'], "以下哪項措施最有助市民養成健康使用電子裝置的習慣？",
  ["鼓勵使用人體工學裝置並設定使用時間上限", "提供更大聲的喇叭", "增加屏幕亮度", "鼓勵通宵上網"],
  "人體工學裝置減少勞損，限時減少過度使用。",
  "Which measure best builds healthy device habits among the public?",
  ["Encouraging ergonomic devices and screen-time limits", "Providing louder speakers", "Raising screen brightness", "Encouraging all-night browsing"],
  "Ergonomic devices reduce strain and time limits cut overuse.", 0)

# long questions 2 (school BYOD)
M("x-e2-byod-tablet", 'E', 2, ['健康', 'BYOD'], "學校推行 BYOD，要求學生自備平板電腦而非智能手機作學習用途。從健康角度，主要原因是：",
  ["平板電腦屏幕較大，可減輕眼睛疲勞並有助保持較佳姿勢", "平板電腦完全不會產生輻射", "平板電腦的電池永遠用不完", "平板電腦不能上網"],
  "屏幕較大，文字較易閱讀，也不用過分低頭。",
  "A school's BYOD scheme asks students to bring tablets rather than smartphones for learning. What is the main health reason?",
  ["A larger screen reduces eye strain and encourages better posture", "Tablets give out no radiation at all", "A tablet battery never runs out", "Tablets cannot go online"],
  "A larger screen is easier to read and needs less head-down bending.", 0)
M("x-e2-byod-mixed", 'E', 2, ['BYOD', '兼容性'], "學校容許學生自帶不同型號的平板電腦。這個安排最可能帶來的問題是：",
  ["作業系統和應用程式不兼容，影響教與學", "所有平板電腦同時沒電", "學生學不到任何東西", "平板電腦會自動變成同一款"],
  "型號、系統不統一，教師很難確保每人都能運行同一教學軟件。",
  "The school lets students bring tablets of any model. What problem is this most likely to cause?",
  ["Incompatible operating systems and apps that disrupt teaching and learning", "All the tablets run out of battery together", "Students can learn nothing", "The tablets automatically become one model"],
  "With mixed models and systems it is hard to be sure everyone can run the same teaching software.", 0)
M("x-e2-guide-health1", 'E', 2, ['健康', 'BYOD'], "學校擬訂平板電腦使用指引。以下哪一條屬於合適的**健康**指引？",
  ["要求學生坐直，並把平板放在與視線相近的高度", "要求學生一邊走路一邊使用", "鼓勵學生把平板放在膝蓋上低頭使用", "要求學生在黑暗中使用以保護眼睛"],
  "姿勢正確可避免頸和背的勞損；低頭、走路或黑暗中使用都有害。",
  "The school drafts guidelines for tablet use. Which is a suitable **health** guideline?",
  ["Sit upright and hold the tablet at about eye level", "Use it while walking", "Use it on the lap with the head bowed", "Use it in the dark to protect the eyes"],
  "Good posture avoids neck and back strain; bowing the head, walking or using it in the dark are harmful.", 0)
YN("x-e2-guide-health2", 'E', 1, ['健康', 'BYOD'], "在指引中加入「按 20-20-20 規則定時休息眼睛」，是否合適的健康措施？",
   "定時望遠處可減輕眼睛疲勞，預防 CVS。",
   "Is adding 'rest your eyes regularly using the 20-20-20 rule' to the guidelines a suitable health measure?",
   "Looking far away at intervals relieves eye fatigue and helps prevent CVS.", True)
M("x-e2-guide-ethic1", 'E', 2, ['道德', 'BYOD', '社交媒體'], "在社交媒體使用的**道德**指引中，以下哪一條最合適？",
  ["不得發布冒犯、侮辱或有害他人的內容", "鼓勵公開同學的電話號碼", "容許匿名嘲笑其他同學", "要求學生與陌生人分享個人資料"],
  "尊重他人、不發布有害內容是基本網絡道德。",
  "Which is the most suitable **ethical** guideline for using social media?",
  ["Do not post offensive, insulting or harmful content", "Encourage posting classmates' phone numbers", "Allow anonymous mocking of other students", "Ask students to share personal data with strangers"],
  "Respecting others and not posting harmful content is basic online ethics.", 0)
M("x-e2-guide-ethic2", 'E', 2, ['道德', 'BYOD', '社交媒體'], "另一條社交媒體道德指引應強調：",
  ["尊重他人私隱，不隨意公開別人的個人資料或相片", "越多人看見自己的住址越好", "轉發未經查證的消息", "用假身分接觸同學"],
  "尊重私隱是核心的網絡道德。",
  "Another ethical social-media guideline should stress:",
  ["respecting others' privacy and not sharing their personal data or photos at will", "the more people see your home address the better", "forwarding unverified messages", "contacting classmates through fake identities"],
  "Respect for privacy is a core principle of online ethics.", 0)
M("x-e2-guide-other", 'E', 2, ['BYOD', '指引'], "除了道德和健康的指引，BYOD 文件還應包括什麼？",
  ["學生在校內何時何地可以使用平板電腦的規定", "學生的家庭住址", "教師的薪酬表", "校舍的建築圖則"],
  "使用的時間和地點是指引必須講清楚的管理規定。",
  "Besides ethics and health, what else should a BYOD guideline document contain?",
  ["Rules on when and where tablets may be used during school hours", "Students' home addresses", "Teachers' salary table", "The school's building plans"],
  "When and where devices may be used is a basic rule the guideline must spell out.", 0)
M("x-e2-limit-time", 'E', 2, ['健康', 'BYOD'], "學校用裝置管理系統限制平板的使用時間。為什麼限制屏幕時間重要？",
  ["減少眼睛疲勞，並讓學生專注及兼顧運動等其他活動", "令平板電腦更貴", "令學生不用上課", "令網絡變慢"],
  "適度使用可保護眼睛，也讓學生有時間運動和休息。",
  "The school limits tablet time with a device-management system. Why is limiting screen time important?",
  ["It reduces eye strain and helps students stay focused and make time for exercise", "It makes tablets more expensive", "It means students need not attend lessons", "It slows down the network"],
  "Moderate use protects eyes and leaves time for exercise and rest.", 0)
YN("x-e2-limit-balance", 'E', 1, ['健康', 'BYOD'], "限制屏幕時間可否幫助學生在數碼學習與其他活動之間取得平衡？",
   "限時令學生不致長期面對屏幕，有時間作運動和社交。",
   "Can limiting screen time help students balance digital learning with other activities?",
   "A limit stops very long unbroken screen time and leaves room for exercise and socialising.", True)
M("x-e2-mdm-other", 'E', 2, ['BYOD', '裝置管理'], "除限制使用時間外，裝置管理系統（MDM）還可以做什麼？",
  ["阻止學生在課堂打開與學習無關的應用程式和網站", "令平板電腦自動升級硬件", "替學生完成功課", "增加電池容量"],
  "MDM 可以集中管理裝置，限制非教育應用，並推送所需軟件。",
  "Besides limiting screen time, what else can a Mobile Device Management (MDM) system do?",
  ["Block apps and websites unrelated to learning during lessons", "Upgrade the tablets' hardware automatically", "Do students' homework", "Increase battery capacity"],
  "MDM manages devices centrally: it can block non-educational apps and push the software needed.", 0)
M("x-e2-cyberbully-anon", 'E', 2, ['道德', '網絡欺凌'], "為什麼社交平台容易引發網絡欺凌？",
  ["匿名或假帳戶令人可以騷擾他人而不受即時後果", "平台的字體太小", "平台只准留言一次", "平台沒有網絡連線"],
  "匿名令人減少顧忌，欺凌者以為不會被追究。",
  "Why can social media platforms easily lead to cyberbullying?",
  ["Anonymous or fake accounts let people harass others without immediate consequences", "The platform's font is too small", "The platform allows only one comment", "The platform has no network connection"],
  "Anonymity lowers inhibitions; bullies think they will not be traced.", 0)

# ================================================================ Chapter 3: intellectual property
def _footer(l):
    z = l == 'zh'
    b = box(10, 15, 440, 80, '', fill=BG2, stroke='currentColor')
    b += text(230, 45, '© 2026 LanternArt' + ('　版權所有' if z else '. All rights reserved'), 17)
    b += text(230, 75, 'LanternArt™ ' + ('網上藝術社群' if z else 'online art club'), 15, fill=GOLD)
    return svg(460, 110, b)


FOOTER = {'zh': _footer('zh'), 'en': _footer('en')}


def _sig(l):
    z = l == 'zh'
    T = {'msg': '作品' if z else 'Artwork', 'sign': '簽署' if z else 'Sign', 'chk': '驗證' if z else 'Verify',
         'who': '作者' if z else 'Owner', 'you': '瀏覽者' if z else 'Viewer', 'k1': '密鑰 ①' if z else 'Key ①', 'k2': '密鑰 ②' if z else 'Key ②',
         'ok': '真確' if z else 'Genuine'}
    b = text(100, 22, T['who'], 14, fill=GOLD) + text(380, 22, T['you'], 14, fill=BLUE)
    b += box(20, 40, 90, 44, T['msg'])
    b += arrow(112, 62, 148, 62)
    b += box(150, 40, 90, 44, T['sign'], stroke=GOLD)
    b += line(195, 130, 195, 88, GOLD, 2, '4 3') + box(150, 130, 90, 34, T['k1'], stroke=GOLD, fill=BG2)
    b += arrow(242, 62, 288, 62)
    b += box(290, 40, 90, 44, T['chk'], stroke=BLUE)
    b += line(335, 130, 335, 88, BLUE, 2, '4 3') + box(290, 130, 90, 34, T['k2'], stroke=BLUE, fill=BG2)
    b += arrow(382, 62, 418, 62) + text(445, 67, T['ok'], 14, fill=GREEN)
    return svg(500, 180, b)


SIG = {'zh': _sig('zh'), 'en': _sig('en')}

M("x-e3-ip-def", 'E', 1, ['知識產權'], "「知識產權」是指：",
  ["賦予創作人對其創作和發明的權利", "電腦伺服器等實物資產", "公司的現金和存款", "土地的擁有權文件"],
  "知識產權保護思想和創作成果，如作品、發明和品牌，而非實物或財產。",
  "'Intellectual property' refers to:",
  ["rights given to creators over their creations and inventions", "physical assets such as computer servers", "a company's cash and savings", "land ownership papers"],
  "IP protects products of the mind such as works, inventions and brands, not physical or financial property.", 0)
M("x-e3-copyright-what", 'E', 2, ['知識產權', '版權'], "以下哪些受版權保護？\n(1) 只在腦中、未寫出來的故事構思　(2) 一場歷史戰役的日期　(3) 一首原創歌曲的錄音",
  ["只有 (3)", "只有 (1)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "版權保護的是創作的具體表達，不保護意念或事實。",
  "Which of these are protected by copyright?\n(1) A story idea that exists only in someone's head  (2) The date of a historical battle  (3) The recording of an original song",
  ["(3) only", "(1) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Copyright protects the concrete expression of a work, not ideas or facts.", 0)
M("x-e3-iprs", 'E', 2, ['知識產權'], "以下哪些屬於知識產權？\n(1) 版權　(2) 註冊外觀設計　(3) 電腦登入密碼",
  ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "版權和註冊外觀設計都是知識產權；密碼是保安工具，不是知識產權。",
  "Which of these are intellectual property rights?\n(1) Copyright  (2) A registered design  (3) A computer login password",
  ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Copyright and a registered design are IP rights; a password is a security tool, not an IP right.", 0)
M("x-e3-trial-expiry", 'E', 2, ['軟件', '共享軟件'], "某修圖軟件免費試用 14 日，期後要輸入啟動碼。想繼續合法使用，應該：",
  ["購買授權並取得啟動碼", "把電腦日期調回試用期內", "向朋友借用他的啟動碼", "下載破解版"],
  "試用期後繼續使用須付費取得授權；改日期、借碼或用破解版都屬侵權。",
  "A photo editor is free for 14 days, then asks for an activation code. To keep using it legally you should:",
  ["buy a licence and get an activation code", "set the computer's date back into the trial period", "borrow a friend's activation code", "download a cracked copy"],
  "After a trial you must pay for a licence; changing the date, borrowing a code or using a crack all infringe copyright.", 0)
M("x-e3-source-modify", 'E', 2, ['軟件', '開放源碼'], "哪一類軟件允許使用者查看、修改並再發布其原始碼？",
  ["只有開放源碼軟件", "只有免費軟件", "只有共享軟件", "免費軟件和共享軟件"],
  "開放源碼軟件公開原始碼並容許修改和再發布；免費軟件和共享軟件通常不公開。",
  "Which type of software lets users view, modify and redistribute its source code?",
  ["Open-source software only", "Freeware only", "Shareware only", "Freeware and shareware"],
  "Open-source software publishes its code and allows changes and redistribution; freeware and shareware normally do not.", 0)
M("x-e3-share-vs-comm", 'E', 2, ['軟件', '共享軟件'], "共享軟件與商業軟件的關係，下列哪項正確？",
  ["共享軟件先讓人試用，之後須付費；商業軟件一般要先購買", "兩者都永遠免費", "共享軟件一定公開原始碼", "商業軟件可以任意複製給他人"],
  "共享軟件是「先試後買」；商業軟件通常先付費才可使用。",
  "Which statement about shareware and commercial software is correct?",
  ["Shareware lets you try first and pay later, while commercial software generally requires payment first", "Both are free forever", "Shareware always publishes its source code", "Commercial software may be copied freely to others"],
  "Shareware is 'try before you buy'; commercial software usually needs payment before use.", 0)
M("x-e3-public-domain-not", 'E', 2, ['軟件', '公有領域'], "以下哪項**不是**公有領域軟件的特點？",
  ["每位用戶都要向原作者繳付授權費", "沒有版權限制", "可以自由修改", "可以免費取得"],
  "公有領域的作品沒有版權限制，任何人都可免費使用和修改，毋須繳費。",
  "Which of these is **not** a feature of public-domain software?",
  ["Every user must pay a licence fee to the original author", "No copyright restrictions", "It can be modified freely", "It is available free of charge"],
  "Public-domain works carry no copyright restrictions, so anyone may use and modify them without paying.", 0)
M("x-e3-digsig", 'E', 2, ['數碼簽署'], "數碼簽署的作用是：",
  ["核實發送者的身分，並確認內容沒有被更改", "把檔案內容隱藏在水印內", "限制誰可以打開檔案", "壓縮檔案以減少體積"],
  "數碼簽署用私人密鑰簽署、公開密鑰驗證，證明來源並確保內容完整。",
  "What is a digital signature for?",
  ["Verifying the sender's identity and that the content was not altered", "Hiding the content inside a watermark", "Limiting who can open the file", "Compressing the file to save space"],
  "A digital signature is made with a private key and checked with a public key, proving origin and integrity.", 0)
M("x-e3-watermark-invis", 'E', 2, ['數碼水印', '版權'], "攝影師在每張網上相片內嵌入肉眼看不到的標記，記錄自己的名字。這樣做最主要是為了：",
  ["日後能證明相片的擁有者", "令相片檔案變小", "令相片自動加密", "令瀏覽者必須付費"],
  "數碼水印嵌入作品內以識別版權擁有人，被盜用時可作證明。",
  "A photographer embeds an invisible mark with her name in every online photo. The main purpose is to:",
  ["be able to prove who owns the photo later", "make the photo file smaller", "encrypt the photo automatically", "make viewers pay"],
  "A digital watermark is embedded to identify the copyright owner, which helps prove ownership if the work is misused.", 0)
M("x-e3-customs", 'E', 1, ['知識產權', '香港執法'], "在香港，哪個部門負責調查及打擊盜版光碟、侵犯版權的刑事罪行？",
  ["香港海關", "立法會", "教育局", "消防處"],
  "香港海關負責執行版權和商標方面的刑事條文；知識產權署負責政策和註冊。",
  "In Hong Kong, which department investigates and fights criminal copyright piracy?",
  ["The Customs and Excise Department", "The Legislative Council", "The Education Bureau", "The Fire Services Department"],
  "Customs enforces the criminal provisions on copyright and trade marks; the Intellectual Property Department handles policy and registration.", 0)
M("x-e3-not-copyright", 'E', 2, ['版權'], "以下哪一項**不受**版權保護？",
  ["「水的沸點是攝氏 100 度」這個科學事實", "一段電腦程式碼", "一張原創繪畫", "一首原創歌詞"],
  "版權保護創作的表達方式，事實本身不受保護；程式碼、繪畫和歌詞都是受保護的作品。",
  "Which of these is **not** protected by copyright?",
  ["The scientific fact that water boils at 100 °C", "A piece of program code", "An original drawing", "Original song lyrics"],
  "Copyright protects how a work is expressed, not facts themselves; code, drawings and lyrics are protected works.", 0)
M("x-e3-term", 'E', 2, ['版權'], "在香港，一般文學作品的版權通常維持至作者去世後多少年？",
  ["50 年", "5 年", "永遠", "作品出版後 1 年"],
  "香港一般作品的版權期是作者去世後 50 年；期滿後作品進入公有領域。",
  "In Hong Kong, copyright in an ordinary literary work generally lasts until how long after the author's death?",
  ["50 years", "5 years", "Forever", "1 year after publication"],
  "The usual term in Hong Kong is the author's life plus 50 years; afterwards the work enters the public domain.", 0)
M("x-e3-clock-trick", 'E', 2, ['軟件', '共享軟件', '版權'], "Leo 把電腦日期調回去，令一款 30 日試用的音樂編輯軟件過期後仍能繼續使用。這最可能構成：",
  ["侵犯版權", "合理使用", "軟件的免費升級", "公有領域的使用"],
  "試用期後未經授權繼續使用，違反授權條款，屬侵犯版權。",
  "Leo sets his computer clock back so a 30-day music-editing trial never expires. This most likely amounts to:",
  ["copyright infringement", "fair dealing", "a free upgrade of the software", "use of a public-domain work"],
  "Continuing use after the trial without permission breaches the licence terms and infringes copyright.", 0)
M("x-e3-protect-photo", 'E', 2, ['數碼水印', '版權'], "攝影師把作品集放上網，想用技術方法標明作品來源及阻嚇盜用。下列哪項最合適？",
  ["在相片加入數碼水印", "在香港辦理版權註冊", "把相片發布到社交媒體並設為公開", "把檔案名稱改短"],
  "版權自動產生，香港沒有版權註冊制度；數碼水印才是實際的技術保護措施。",
  "A photographer puts a portfolio online and wants a technical way to show the source and deter misuse. Which is most suitable?",
  ["Add a digital watermark to the photos", "Register the copyright in Hong Kong", "Post the photos publicly on social media", "Shorten the file names"],
  "Copyright arises automatically and Hong Kong has no copyright register; a digital watermark is a practical technical measure.", 0)
M("x-e3-ask-owner", 'E', 1, ['版權'], "阿德想把同學畫的一幅插圖放到自己的網頁上。為避免侵權，他應先：",
  ["取得該同學（版權擁有人）的許可", "在圖下寫上自己的名字", "在圖下加上 © 符號", "向海關申請批准"],
  "使用他人受版權保護的作品，須先得到擁有人同意；加符號或署名都不能代替許可。",
  "Dan wants to put an illustration drawn by a classmate on his web page. To avoid infringement he should first:",
  ["get permission from the classmate, the copyright owner", "write his own name under the picture", "add a © symbol under it", "apply for approval from Customs"],
  "Using someone's protected work needs the owner's consent; a symbol or a different byline is no substitute.", 0)

# short questions 3.1
M("x-e3-which-copyright", 'E', 1, ['知識產權', '版權'], "一首歌的歌詞和曲譜，主要受哪種知識產權保護？",
  ["版權", "專利", "商標", "註冊外觀設計"],
  "文學、音樂和藝術等原創作品受版權保護。",
  "The lyrics and score of a song are mainly protected by which IP right?",
  ["Copyright", "Patent", "Trade mark", "Registered design"],
  "Original literary, musical and artistic works are protected by copyright.", 0)
M("x-e3-which-tm", 'E', 1, ['知識產權', '商標'], "一間茶飲店為自己的品牌名稱和標誌註冊保護，以免別人冒用。這是哪種知識產權？",
  ["商標", "版權", "專利", "公有領域"],
  "商標保護品牌名稱、標誌和標語，用以區別不同商戶的商品或服務。",
  "A tea shop registers its brand name and logo so that nobody else can pass themselves off as it. Which IP right is this?",
  ["Trade mark", "Copyright", "Patent", "Public domain"],
  "A trade mark protects brand names, logos and slogans that tell one trader's goods or services from another's.", 0)
M("x-e3-which-patent", 'E', 1, ['知識產權', '專利'], "一位工程師發明了一種新型的省力門鎖機械結構，想阻止他人未經許可生產。他應該申請：",
  ["專利", "版權註冊", "商標", "數碼簽署"],
  "專利保護新的發明和技術方案，需向主管機構申請註冊。",
  "An engineer invents a new effort-saving door-lock mechanism and wants to stop others from making it without permission. She should apply for a:",
  ["patent", "copyright registration", "trade mark", "digital signature"],
  "A patent protects a new invention or technical solution and must be applied for.", 0)
M("x-e3-need-register", 'E', 2, ['知識產權'], "以下哪兩種知識產權需要註冊才能獲得保護？",
  ["商標和專利", "版權和商標", "版權和專利", "版權和公有領域"],
  "版權自動產生，無需註冊；商標和專利須向知識產權署申請註冊。",
  "Which two IP rights must be registered to be protected?",
  ["Trade marks and patents", "Copyright and trade marks", "Copyright and patents", "Copyright and the public domain"],
  "Copyright arises automatically; trade marks and patents must be registered with the Intellectual Property Department.", 0)
M("x-e3-design-right", 'E', 1, ['知識產權', '外觀設計'], "一間公司想保護新款水樽獨特的外形和圖案（而不是它的功能），應使用：",
  ["註冊外觀設計", "專利", "數碼簽署", "公有領域"],
  "註冊外觀設計保護產品的外觀（形狀、圖案、線條等）。",
  "A firm wants to protect the distinctive shape and pattern (not the function) of a new water bottle. It should use:",
  ["a registered design", "a patent", "a digital signature", "the public domain"],
  "A registered design protects a product's appearance such as shape, pattern and lines.", 0)
M("x-e3-ipr-benefit", 'E', 2, ['知識產權'], "嚴格保護知識產權，對社會有什麼好處？",
  ["鼓勵創作和創新，並回報創作人的努力", "令所有發明都免費使用", "令新作品更少", "令抄襲更容易"],
  "創作人的成果受保障，便更願意投入創作和研發。",
  "What is a benefit to society of strong intellectual property protection?",
  ["It encourages creativity and innovation and rewards creators' effort", "It makes every invention free to use", "It means fewer new works", "It makes copying easier"],
  "When creators' work is protected they are more willing to invest in creating and researching.", 0)
M("x-e3-oss-free-same", 'E', 2, ['軟件', '開放源碼', '免費軟件'], "開放源碼軟件與免費軟件有什麼相似之處？",
  ["兩者通常都可以免費取得和使用", "兩者都必須公開原始碼", "兩者都附有付費技術支援", "兩者都已進入公有領域"],
  "兩者一般都不用付費；但免費軟件不一定公開原始碼。",
  "What do open-source software and freeware have in common?",
  ["Both can usually be obtained and used at no cost", "Both must publish their source code", "Both come with paid technical support", "Both are in the public domain"],
  "Neither normally costs money, but freeware need not publish its source code.", 0)
M("x-e3-oss-free-diff", 'E', 2, ['軟件', '開放源碼', '免費軟件'], "開放源碼軟件與免費軟件的主要分別是：",
  ["開放源碼軟件公開原始碼，並容許用戶修改和再發布", "免費軟件一定比較好用", "開放源碼軟件一定要付費", "免費軟件一定公開原始碼"],
  "關鍵在原始碼：開放源碼軟件讓用戶修改和分享，免費軟件通常不提供。",
  "What is the main difference between open-source software and freeware?",
  ["Open-source software publishes its code and lets users modify and redistribute it", "Freeware is always easier to use", "Open-source software always costs money", "Freeware always publishes its code"],
  "The key is the source code: open-source lets users change and share it, freeware usually does not.", 0)
M("x-e3-oss-adv", 'E', 2, ['軟件', '開放源碼'], "開放源碼軟件的一個重要優點是：",
  ["用戶可按需要自行修改並分享軟件", "必有專業客戶服務熱線", "不會有任何程式錯誤", "不用遵守任何授權條款"],
  "能自由修改和再發布，令軟件可以度身訂造。",
  "An important advantage of open-source software is that:",
  ["users can adapt and share it to suit their own needs", "it always has a professional help line", "it never has bugs", "it has no licence terms to follow"],
  "Being free to modify and redistribute means the software can be tailored.", 0)
M("x-e3-oss-dis", 'E', 2, ['軟件', '開放源碼'], "機構考慮採用開放源碼軟件時，一個常見的缺點是：",
  ["未必有保證的專業技術支援", "要為每位用戶購買授權", "無法查看原始碼", "一定不能免費取得"],
  "開放源碼軟件多靠社群支援，不一定有正式的服務保證。",
  "When an organisation considers open-source software, a common disadvantage is:",
  ["there may be no guaranteed professional technical support", "a licence must be bought for every user", "the source code cannot be viewed", "it can never be obtained free"],
  "Open-source software often relies on community help, with no formal service guarantee.", 0)
M("x-e3-owner-rights", 'E', 2, ['版權'], "以下哪兩項是版權擁有人對其作品擁有的專有權利？",
  ["複製作品和向公眾發布作品", "規定別人每天必須閱讀", "改變別人的作品版權", "禁止別人創作任何作品"],
  "專有權利包括複製、發行、公開展示、改編和向公眾傳達等。",
  "Which two are exclusive rights a copyright owner holds over a work?",
  ["Copying the work and issuing it to the public", "Forcing people to read it daily", "Changing the copyright in other people's works", "Banning others from creating any work"],
  "Exclusive rights include copying, issuing copies, public display, adapting and communicating to the public.", 0)
M("x-e3-owner-actions", 'E', 2, ['版權'], "發現有人未經許可使用自己的畫作，版權擁有人可以採取什麼行動？",
  ["要求移除侵權內容並索償損失", "要求侵權者改用自己的名字註冊", "自行刪除對方的電腦", "要求政府取消侵權者的互聯網"],
  "擁有人可要求停止侵權、移除內容，並循民事途徑索償。",
  "Someone uses an artist's painting without permission. What can the copyright owner do?",
  ["Ask for the infringing item to be removed and claim damages", "Demand that the infringer register it in the infringer's own name", "Wipe the infringer's computer", "Ask the government to cut the infringer's Internet"],
  "The owner can demand that the infringement stop and the item come down, and sue for damages.", 0)
M("x-e3-fair-conditions", 'E', 2, ['版權', '合理使用'], "學生在報告中引用一本書的一小段文字，以下哪個做法較符合「公平處理（合理使用）」？",
  ["只引用小部分並註明出處", "整章照抄不註明", "整本書掃描後放上網", "把原文改幾個字當自己的"],
  "引用少量內容並註明出處，且用於學習或評論，較能符合公平處理。",
  "A student quotes a short passage from a book in a report. Which is closest to 'fair dealing'?",
  ["Quoting only a small part and naming the source", "Copying a whole chapter without saying where it is from", "Scanning the whole book onto the web", "Changing a few words and calling it your own"],
  "A small quotation with a named source, for study or criticism, is closest to fair dealing.", 0)
M("x-e3-artist-technical", 'E', 2, ['數碼水印', '版權'], "畫師想在網上展示作品時保護它，下列哪項屬技術方法？",
  ["在圖像內加入數碼水印", "向朋友解釋自己是作者", "把作品印在紙上", "只在晚上發布"],
  "數碼水印可識別作者，並阻嚇盜用；其餘做法不屬技術保護。",
  "An artist shows work online and wants to protect it. Which is a technical method?",
  ["Embedding a digital watermark in the image", "Telling friends she is the author", "Printing the work on paper", "Only posting at night"],
  "A digital watermark identifies the author and deters misuse; the others are not technical protection.", 0)

# long questions 1
M("x-e3-copy-symbol", 'E', 1, ['版權', '符號'], "網頁底部顯示圖中的文字。「©」符號表示什麼？",
  ["網頁內容受版權保護", "該詞語是註冊商標", "網站已通過保安檢查", "網頁內容可免費複製"],
  "© 是版權標示，說明作品由擁有人保留版權。",
  "A page footer shows the text in the diagram. What does the '©' symbol mean?",
  ["The page content is protected by copyright", "The word is a registered trade mark", "The site has passed a security check", "The content may be copied freely"],
  "© is a copyright notice saying the owner keeps the rights in the work.", 0, fig=FOOTER)
M("x-e3-tm-symbol", 'E', 1, ['商標', '符號'], "承上圖，「LanternArt™」中的「™」表示：",
  ["LanternArt 是用作品牌的商標", "LanternArt 是專利編號", "LanternArt 是數碼簽署", "LanternArt 是密碼"],
  "™ 表示該名稱被用作商標（品牌識別）。",
  "In the same footer, what does the '™' in 'LanternArt™' show?",
  ["LanternArt is claimed as a trade mark (brand name)", "LanternArt is a patent number", "LanternArt is a digital signature", "LanternArt is a password"],
  "™ shows the name is used as a trade mark, a brand identifier.", 0, fig=FOOTER)
YN("x-e3-yn-code", 'E', 1, ['版權', '軟件'], "該網站的 JavaScript 程式碼是否受版權保護？",
   "電腦程式屬文學作品，受版權保護。",
   "Is the website's JavaScript code protected by copyright?",
   "Computer programs are literary works and are protected by copyright.", True)
YN("x-e3-yn-opensource-made", 'E', 2, ['版權', '開放源碼'], "小詩用一款開放源碼繪圖軟件畫了一幅原創插圖。這幅插圖本身是否受版權保護，擁有人是小詩？",
   "使用什麼軟件並不影響版權：原創作品的創作人自動擁有版權。",
   "Sze draws an original illustration with an open-source drawing program. Is the illustration itself protected, with Sze as the owner?",
   "The tool used does not matter: the creator of an original work automatically owns the copyright.", True)
YN("x-e3-yn-menu-word", 'E', 2, ['版權'], "網頁菜單上單獨一個常用詞「Home」，是否受版權保護？",
   "極短的單詞或常用詞缺乏原創性，一般不受版權保護。",
   "Is the single common word 'Home' on a web menu protected by copyright?",
   "A very short, ordinary word lacks originality and is normally not protected.", False)
YN("x-e3-yn-remove-notice", 'E', 2, ['版權'], "如果網站把「© 2026 LanternArt」那行字刪去，作品的版權是否就此消失？",
   "版權在作品創作時自動產生，標示只是提示，刪去並不令版權消失。",
   "If the site deletes the line '© 2026 LanternArt', does the copyright in its content disappear?",
   "Copyright arises automatically when the work is created; the notice is only a reminder.", False)
M("x-e3-other-rights", 'E', 2, ['版權'], "除了展示作品的權利外，版權擁有人還有哪兩項權利？",
  ["複製作品和發行複製本", "更改法例", "規定他人的畢業成績", "限制別人上網"],
  "複製和發行（以及改編、向公眾傳達）均屬版權擁有人的權利。",
  "Besides the right to display the work, which two rights does a copyright owner have?",
  ["Reproducing the work and issuing copies", "Amending the law", "Deciding other people's exam grades", "Restricting others' Internet use"],
  "Reproducing and issuing copies (as well as adapting and communicating to the public) are owner's rights.", 0)
M("x-e3-watermark-def", 'E', 2, ['數碼水印'], "什麼是數碼水印？",
  ["嵌入數碼作品內、用來識別擁有人或核實內容的資訊", "用來鎖住檔案的密碼", "網站的瀏覽次數", "網絡的傳輸速度"],
  "數碼水印是隱藏或可見地嵌入作品內的標記，用於識別版權擁有人。",
  "What is a digital watermark?",
  ["Information embedded in a digital work to identify the owner or authenticate the content", "A password that locks the file", "A website's visit count", "The speed of a network"],
  "A digital watermark is a mark embedded, visibly or invisibly, in a work to identify its copyright owner.", 0)
M("x-e3-sign-key", 'E', 2, ['數碼簽署', '公開密碼匙'], "按圖所示，作者為作品作數碼簽署。密鑰 ① 應該是：",
  ["作者的私人密鑰", "瀏覽者的私人密鑰", "作者的公開密鑰", "任何人的密碼"],
  "數碼簽署用簽署人自己的私人密鑰製作，只有本人才做得到。",
  "In the diagram the owner digitally signs the artwork. Key ① should be:",
  ["the owner's private key", "the viewer's private key", "the owner's public key", "anyone's password"],
  "A digital signature is made with the signer's own private key, which only that person holds.", 0, fig=SIG)
M("x-e3-verify-key", 'E', 2, ['數碼簽署', '公開密碼匙'], "承上圖，瀏覽者驗證簽署時，密鑰 ② 應該是：",
  ["作者的公開密鑰", "作者的私人密鑰", "瀏覽者的私人密鑰", "瀏覽者的密碼"],
  "任何人都可用簽署人公開的密鑰來驗證；私人密鑰是不能外洩的。",
  "In the same diagram the viewer verifies the signature. Key ② should be:",
  ["the owner's public key", "the owner's private key", "the viewer's private key", "the viewer's password"],
  "Anyone can verify with the signer's published key; the private key must never be revealed.", 0, fig=SIG)
M("x-e3-sig-unsuitable", 'E', 3, ['數碼簽署', '數碼水印'], "網站想保護展示的畫作，有人建議替每幅畫加數碼簽署，另有人建議加數碼水印。為何數碼簽署較不適合這個情景？",
  ["簽署要靠密鑰系統並由瀏覽者另行驗證；水印則直接嵌在圖像內，隨圖傳播", "數碼簽署會令畫作變得難看", "數碼簽署只能用於文字", "數碼簽署不能證明身分"],
  "簽署能證明身分和完整性，但驗證步驟繁複，而且複製出來的圖未必帶着簽署；水印嵌在圖內，較貼合展示畫作的需要。",
  "A site wants to protect the artworks it displays. One person suggests a digital signature on every picture, another a digital watermark. Why is the signature less suitable here?",
  ["It needs a key system and a separate check by each viewer, while a watermark sits inside the image and travels with it", "A signature makes pictures ugly", "A signature works only on text", "A signature cannot prove identity"],
  "A signature proves identity and integrity, but checking it is cumbersome and a copied image may not carry it; a watermark embedded in the picture suits displayed artwork better.", 0)

# long questions 2
M("x-e3-site-licence", 'E', 1, ['軟件', '授權'], "一間公司要在辦公室 30 部電腦安裝同一套收費軟件，最適合購買哪種授權？",
  ["場地（多用戶）授權", "單一用戶授權", "公有領域授權", "個人試用授權"],
  "場地授權讓機構在指定數量的電腦上合法使用同一軟件，比逐部購買便宜。",
  "A company needs the same paid software on 30 office computers. Which licence is most suitable?",
  ["A site (multi-user) licence", "A single-user licence", "A public-domain licence", "A personal trial licence"],
  "A site licence lets an organisation use the software legally on a set number of computers, cheaper than buying one by one.", 0)
YN("x-e3-yn-home-install", 'E', 2, ['軟件', '授權'], "辦公室購買的是 30 部電腦的場地授權。職員可否未經許可，把同一套軟件裝到自己家中的私人電腦？",
   "授權通常只涵蓋合約指明的電腦，家中私人電腦需另購授權。",
   "The office bought a licence covering 30 computers. May a staff member install the same software on a personal computer at home without further permission?",
   "A licence normally covers only the machines named in the agreement; a home computer needs a separate licence.", False)
M("x-e3-linux-compat", 'E', 2, ['軟件', '操作系統'], "公司打算由 Windows 轉用免費的 Linux 作業系統。轉換前其中一項技術考慮是：",
  ["現有的軟件和硬件能否在 Linux 上運作", "Linux 的標誌顏色", "員工的髮型", "辦公室牆壁的顏色"],
  "要先確認現有軟硬件兼容，否則轉換後可能無法工作。",
  "A company plans to move from Windows to the free Linux operating system. One technical consideration before switching is:",
  ["whether existing software and hardware will work on Linux", "the colour of the Linux logo", "staff hairstyles", "the colour of the office walls"],
  "Existing software and hardware must be compatible or they may stop working after the switch.", 0)
M("x-e3-linux-train", 'E', 2, ['軟件', '操作系統'], "公司轉用 Linux 時，除兼容性外，還應考慮：",
  ["員工的培訓和技術支援安排", "是否把所有電腦丟棄", "是否停止使用互聯網", "是否取消所有備份"],
  "操作方式不同，員工需要培訓，同時要有人提供支援。",
  "Besides compatibility, what else should the company consider when moving to Linux?",
  ["Staff training and the technical support arrangements", "Throwing away all the computers", "Stopping use of the Internet", "Cancelling all backups"],
  "Operation differs, so staff need training and someone must provide support.", 0)
YN("x-e3-yn-os-send", 'E', 2, ['開放源碼', '版權'], "小豪下載了一款開放源碼的繪圖程式。在遵守其授權條款的前提下，他可否把這個程式的執行檔送給朋友？",
   "開放源碼授權通常容許自由散播。",
   "Hao downloads an open-source drawing program. Provided he follows its licence terms, may he give the program file to a friend?",
   "Open-source licences normally allow free distribution.", True)
YN("x-e3-yn-os-modify", 'E', 2, ['開放源碼', '版權'], "小豪修改該程式的原始碼，只供自己使用。這樣做是否合法？",
   "開放源碼授權容許用戶修改原始碼供個人使用。",
   "Hao changes the program's source code for his own use only. Is this legal?",
   "Open-source licences allow users to modify the code for personal use.", True)
YN("x-e3-yn-os-publish", 'E', 3, ['開放源碼', '版權'], "小豪修正了該程式的一個錯誤，並依其授權條款公開發布修正版。這樣做是否合法？",
   "開放源碼授權容許再發布修改版，只要遵守授權條件（例如保留原作者聲明）。",
   "Hao fixes a bug in the program and publishes the fixed version in line with its licence terms. Is this legal?",
   "Open-source licences allow modified versions to be redistributed as long as the licence conditions, such as keeping the author notice, are met.", True)
M("x-e3-upgrade-benefit", 'E', 2, ['軟件', '共享軟件'], "付費升級共享軟件後，用戶通常可以得到什麼好處？",
  ["解鎖更多功能並可繼續使用", "可以把軟件轉售並聲稱是自己創作", "取得軟件公司的股份", "令電腦永不需要維修"],
  "付費升級一般解除功能限制或試用期限制。",
  "After paying to upgrade a shareware program, what does the user usually get?",
  ["Extra features unlocked and the right to keep using it", "The right to resell it as his own creation", "Shares in the software company", "A computer that never needs repairs"],
  "A paid upgrade normally removes the limits on features or on the trial period.", 0)
YN("x-e3-upgrade-ads", 'E', 1, ['軟件', '共享軟件'], "許多共享軟件在付費升級後會停止顯示廣告。這個說法是否合理？",
   "移除廣告是常見的付費升級好處。",
   "Many shareware programs stop showing adverts after a paid upgrade. Is this statement reasonable?",
   "Removing adverts is a common benefit of paying to upgrade.", True)
M("x-e3-upgrade-support", 'E', 2, ['軟件', '共享軟件'], "以下哪項通常也是付費購買軟件後可得的好處？",
  ["更好的技術支援", "可以免費取得所有其他公司的軟件", "不需要再遵守授權", "令別人不能使用同類軟件"],
  "付費用戶通常可得到官方技術支援。",
  "Which of these is also usually a benefit of paying for software?",
  ["Better technical support", "Free copies of every other company's software", "Freedom from the licence terms", "Stopping others from using similar software"],
  "Paying customers normally receive official technical support.", 0)
YN("x-e3-yn-redistribute", 'E', 2, ['軟件', '版權'], "Mary 付費升級了一款共享軟件，然後聲稱自己有權把軟件放到自己網頁讓人下載。這個說法正確嗎？",
   "購買只換來「使用」的權利，不包括再發布；再發布是侵犯版權。",
   "Mary pays to upgrade a shareware program and claims she may now put it on her web page for others to download. Is she right?",
   "Buying gives the right to use the software, not to redistribute it; redistributing is infringement.", False)

# ================================================================ Integrated exercise (Part E)
def _cluster(l):
    z = l == 'zh'
    b = box(10, 10, 360, 190, '', fill=BG2, stroke='currentColor', sw=1)
    pts1 = [(60, 60), (85, 90), (50, 110), (95, 55), (75, 130)]
    pts2 = [(250, 80), (290, 120), (320, 70), (270, 150), (330, 140)]
    for x, y in pts1 + pts2: b += circ(x, y, 7, fill='currentColor', stroke='currentColor')
    b += text(190, 225, '圖：沒有任何標籤的數據點' if z else 'Data points with no tags at all', 13)
    return svg(380, 240, b)


CLUSTER = {'zh': _cluster('zh'), 'en': _cluster('en')}


def _arvr(l):
    z = l == 'zh'
    b = ''
    # panel A: real room + virtual overlay
    b += box(15, 30, 220, 150, '', fill=BG2, stroke='currentColor')
    b += box(40, 50, 60, 50, '', fill=BG2, stroke=BLUE, sw=1.5)           # window
    b += line(30, 150, 220, 150, 'currentColor', 2)                         # floor line
    b += box(140, 100, 60, 50, '', fill=BG2, stroke='currentColor', sw=1.5) # real table
    b += '<rect x="60" y="112" width="55" height="38" rx="6" fill="none" stroke="%s" stroke-width="2.5" stroke-dasharray="5 4"/>' % GOLD
    b += text(125, 20, 'A', 15, weight='bold')
    # panel B: all virtual
    b += box(265, 30, 220, 150, '', fill=BG2, stroke='currentColor')
    b += '<rect x="280" y="45" width="190" height="120" rx="6" fill="#1d2130" stroke="%s" stroke-width="1.5"/>' % GOLD
    b += circ(330, 100, 22, fill=GOLD, stroke=GOLD) + '<path d="M360 150 L400 80 L440 150 Z" fill="%s"/>' % BLUE
    b += text(375, 20, 'B', 15, weight='bold')
    return svg(500, 195, b)


ARVR = {'zh': _arvr('zh'), 'en': _arvr('en')}

# MCQ 1-20
M("x-ei-cluster", 'E', 2, ['機器學習', '非監督式學習'], "電腦收到圖中的數據點，沒有任何標籤，它自行把點分成兩組。這採用的是：",
  ["非監督式學習", "監督式學習", "強化學習", "擴增實境"],
  "沒有標籤、由模型自行找出分組結構，是非監督式學習（分群）。",
  "A computer receives the points in the diagram with no tags and splits them into two groups by itself. Which method is used?",
  ["Unsupervised learning", "Supervised learning", "Reinforcement learning", "Augmented reality"],
  "Finding group structure without tags is unsupervised learning (clustering).", 0, fig=CLUSTER)
M("x-ei-semi", 'E', 2, ['機器學習', '半監督式學習'], "團隊只替 100 張相片加了標籤，另有 9 900 張沒有標籤，然後一併用來訓練模型。這種方式叫：",
  ["半監督式學習", "強化學習", "純粹監督式學習", "資料清理"],
  "同時使用少量有標籤和大量無標籤的數據，稱為半監督式學習。",
  "A team labels only 100 photos, leaves another 9 900 untagged, and trains a model with all of them. This approach is called:",
  ["semi-supervised learning", "reinforcement learning", "purely supervised learning", "data cleaning"],
  "Using a few labelled and many unlabelled examples together is semi-supervised learning.", 0)
M("x-ei-nlp-tasks", 'E', 2, ['自然語言處理'], "以下哪些工作可由自然語言處理完成？\n(1) 為影片自動加上字幕　(2) 把新聞撮寫成短篇　(3) 在相片中偵測人臉",
  ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "字幕（語音轉文字）和撮寫文章都處理語言；偵測人臉屬電腦視覺。",
  "Which of these tasks can natural language processing perform?\n(1) Automatic subtitles for a video  (2) Summarising a news story  (3) Detecting faces in photos",
  ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Subtitling (speech-to-text) and summarising handle language; face detection is computer vision.", 0)
M("x-ei-expert", 'E', 2, ['人工智能', '專家系統'], "某系統儲存了醫生提供的診斷規則，向病人逐步發問後建議可能的病症。這屬於：",
  ["專家系統，主要功能是作出決策", "數據庫備份系統", "三維打印機", "網絡防火牆"],
  "專家系統把專家知識化為規則，進行推理以協助決策。",
  "A system stores diagnostic rules supplied by doctors and, after asking a patient step-by-step questions, suggests possible conditions. This is:",
  ["an expert system, whose main function is decision-making", "a database backup system", "a 3D printer", "a network firewall"],
  "An expert system turns experts' knowledge into rules and reasons with them to support decisions.", 0)
M("x-ei-3d-tech", 'E', 2, ['三維打印'], "以下哪些屬於三維打印技術？\n(1) 熔融沉積成型（FDM）　(2) 立體光刻（SLA）　(3) 噴墨平面打印",
  ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "FDM 和 SLA 都逐層堆疊成立體物件；噴墨打印只是在紙上打印平面圖像。",
  "Which of these are 3D-printing technologies?\n(1) Fused deposition modelling (FDM)  (2) Stereolithography (SLA)  (3) Flat inkjet printing",
  ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
  "FDM and SLA build solid objects layer by layer; inkjet printing only puts a flat image on paper.", 0)
M("x-ei-vr-facts", 'E', 3, ['虛擬實境'], "以下哪些關於 VR 技術的說法正確？\n(1) 陀螺儀可追蹤使用者頭部的轉動　(2) 延遲愈低，愈能減少暈眩感　(3) 頭戴裝置的透明鏡片把虛擬物件疊在真實環境上",
  ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "(3) 描述的是 AR 眼鏡；VR 頭戴裝置是不透明的，完全以虛擬畫面取代真實環境。",
  "Which statements about VR are correct?\n(1) A gyroscope tracks the user's head turns  (2) Lower latency reduces dizziness  (3) See-through lenses overlay virtual objects on the real environment",
  ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
  "(3) describes AR glasses; a VR headset is opaque and replaces the real surroundings with a virtual view.", 0)
M("x-ei-ai-apps", 'E', 2, ['人工智能'], "以下哪些是 AI 的應用？\n(1) 語音助理聽懂口語指令　(2) 影片平台按觀看紀錄推薦節目　(3) 打印機把文件打印出來",
  ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "語音理解和個人化推薦都靠 AI 學習；打印機只是依指令輸出。",
  "Which of these are AI applications?\n(1) A voice assistant understanding spoken commands  (2) A video platform recommending shows from viewing history  (3) A printer printing out a document",
  ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Understanding speech and personalised recommendations rely on AI learning; a printer simply outputs on command.", 0)
M("x-ei-cvs-reduce", 'E', 2, ['健康', '電腦視覺綜合症'], "以下哪些做法有助減輕或避免 CVS？\n(1) 在屏幕上使用防眩光濾片　(2) 把字體調大　(3) 使用帶護腕墊的鍵盤",
  ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "防眩光和較大字體都減輕眼睛負擔；護腕墊保護手腕，與 CVS 無關。",
  "Which actions help reduce or avoid CVS?\n(1) An anti-glare filter on the screen  (2) Enlarging the text  (3) A keyboard with a wrist rest",
  ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Anti-glare and larger text ease the eyes; a wrist rest protects the wrists and has nothing to do with CVS.", 0)
M("x-ei-addiction-prob", 'E', 2, ['健康', '上網成癮'], "以下哪些可能是上網成癮引起的問題？\n(1) 睡眠不足　(2) 成績下降　(3) 視力得到改善",
  ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "沉迷上網會影響睡眠和學習，不會改善視力。",
  "Which of these may be caused by Internet addiction?\n(1) Not enough sleep  (2) Falling grades  (3) Improved eyesight",
  ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Addiction harms sleep and study, and does not improve eyesight.", 0)
M("x-ei-wifihk", 'E', 1, ['平等使用', '香港'], "香港在公共場所（如圖書館、公園、交通設施）提供免費公共 Wi-Fi，主要目的是：",
  ["讓更多市民有機會上網，減少數碼鴻溝", "令所有人購買同一個品牌的手機", "禁止市民使用流動數據", "取代所有學校網絡"],
  "免費公共 Wi-Fi 令負擔不起上網費的人也有機會使用網絡。",
  "Hong Kong provides free public Wi-Fi at libraries, parks and transport hubs. The main aim is to:",
  ["give more people access to the Internet and reduce the digital divide", "make everyone buy the same phone brand", "ban the use of mobile data", "replace all school networks"],
  "Free public Wi-Fi gives people who cannot afford connection fees a chance to get online.", 0)
M("x-ei-assist-blind", 'E', 2, ['平等使用', '輔助科技'], "以下哪些是幫助視障人士的輔助科技？\n(1) 屏幕閱讀器　(2) 點字顯示器　(3) 影片字幕",
  ["只有 (1) 和 (2)", "只有 (3)", "只有 (1) 和 (3)", "只有 (2) 和 (3)"],
  "屏幕閱讀器和點字顯示器為視障人士提供資訊；字幕主要幫助聽障人士。",
  "Which of these are assistive technologies for blind users?\n(1) A screen reader  (2) A braille display  (3) Video captions",
  ["(1) and (2) only", "(3) only", "(1) and (3) only", "(2) and (3) only"],
  "Screen readers and braille displays give information to blind users; captions mainly help people with hearing impairment.", 0)
M("x-ei-assist-who", 'E', 1, ['平等使用', '輔助科技'], "輔助科技主要促進哪一類人士的數碼共融？",
  ["有視障、聽障或肢體障礙的人", "已擁有最新手機的人", "只使用紙張工作的人", "完全不想使用科技的人"],
  "輔助科技針對不同殘障人士的使用障礙，令他們也能使用資訊科技。",
  "Assistive technology mainly promotes digital inclusion for:",
  ["people with visual, hearing or physical impairments", "people who already own the latest phone", "people who work only on paper", "people who refuse to use technology"],
  "Assistive technology addresses the barriers faced by people with disabilities so they can use IT.", 0)
M("x-ei-env", 'E', 2, ['環保', '資訊科技'], "以下哪些是使用資訊科技引起的環境問題？\n(1) 廢棄裝置含有毒物質　(2) 數據中心消耗大量電力　(3) 雲端儲存令紙張變貴",
  ["只有 (1) 和 (2)", "只有 (1) 和 (3)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "電子廢物的有害物質和數據中心的耗電都是環境問題；雲端儲存與紙價沒有直接關係。",
  "Which of these are environmental problems caused by using IT?\n(1) Discarded devices containing toxic substances  (2) Data centres consuming a lot of electricity  (3) Cloud storage making paper more expensive",
  ["(1) and (2) only", "(1) and (3) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Toxic e-waste and data-centre power use are environmental issues; cloud storage has no direct link with paper prices.", 0)
M("x-ei-not-ethical", 'E', 2, ['道德', '社交媒體'], "以下哪一項屬於技術問題而**不是**社交媒體的道德問題？",
  ["網絡擠塞令數據包丟失", "網絡欺凌", "起底", "散播假消息"],
  "欺凌、起底和假消息涉及對人的傷害，是道德問題；數據包丟失是網絡性能的技術問題。",
  "Which of these is a technical problem rather than an ethical issue of social media?",
  ["Packet loss caused by a congested network", "Cyberbullying", "Doxing", "Spreading fake news"],
  "Bullying, doxing and fake news harm people and are ethical issues; packet loss is a network-performance matter.", 0)
M("x-ei-patent-right", 'E', 2, ['知識產權', '專利'], "專利持有人擁有以下哪項權利？",
  ["阻止他人未經許可製造或使用該項發明", "令所有人免費使用他的發明", "把別人的版權據為己有", "豁免繳稅"],
  "專利給予發明人在一段時間內的專有權，可阻止別人未經許可使用發明。",
  "Which right does the holder of a patent have?",
  ["To stop others making or using the invention without permission", "To let everyone use the invention free of charge", "To take over other people's copyrights", "Exemption from tax"],
  "A patent gives the inventor exclusive rights for a period, including stopping unauthorised use of the invention.", 0)
M("x-ei-licence", 'E', 1, ['軟件', '授權'], "訂明用戶可在多少部裝置、為了什麼目的使用某電腦程式的法律文件，稱為：",
  ["軟件授權（使用許可）", "數碼證書", "智能合約", "數碼水印"],
  "軟件授權說明使用條件、裝置數目和限制。",
  "The legal document stating on how many devices and for what purpose a user may use a program is called:",
  ["a software licence", "a digital certificate", "a smart contract", "a digital watermark"],
  "A software licence sets out the conditions, number of devices and limits of use.", 0)
M("x-ei-freeware", 'E', 1, ['軟件', '免費軟件'], "某程式永久免費、功能齊全，但不公開原始碼，也不容許用戶修改。這最可能是：",
  ["免費軟件", "開放源碼軟件", "共享軟件", "商業軟件"],
  "免費軟件可免費使用但不一定公開原始碼；開放源碼軟件才公開。",
  "A program is free for ever, fully featured, but does not publish its source code or allow modification. This is most likely:",
  ["freeware", "open-source software", "shareware", "commercial software"],
  "Freeware is free to use but need not release its source; open-source software does.", 0)
M("x-ei-shareware-char", 'E', 2, ['軟件', '共享軟件'], "以下哪些是共享軟件的特點？\n(1) 試用期後可能要付費　(2) 提供完整原始碼　(3) 開發者保留版權",
  ["只有 (1) 和 (3)", "只有 (1) 和 (2)", "只有 (2) 和 (3)", "(1)、(2) 和 (3)"],
  "共享軟件先試用後付費，版權仍屬開發者；通常不提供原始碼。",
  "Which of these are features of shareware?\n(1) May require payment after a trial  (2) Full source code provided  (3) The developer keeps the copyright",
  ["(1) and (3) only", "(1) and (2) only", "(2) and (3) only", "(1), (2) and (3)"],
  "Shareware is try-then-pay and the developer keeps the copyright; the source is normally not supplied.", 0)
M("x-ei-literary", 'E', 2, ['版權', '香港法例'], "根據香港《版權條例》，電腦程式被視為：",
  ["文學作品，受版權保護", "必須登記後才有版權的商標", "沒有版權的公共資訊", "只有出版後才受保護的圖像"],
  "電腦程式在版權法下被視作文學作品，創作時自動受保護。",
  "Under Hong Kong's Copyright Ordinance, a computer program is treated as:",
  ["a literary work protected by copyright", "a trade mark that must be registered to have copyright", "public information with no copyright", "an image protected only once published"],
  "Programs are treated as literary works under copyright law and are protected from creation.", 0)
M("x-ei-infringe", 'E', 2, ['版權'], "以下哪些屬侵犯版權的例子？\n(1) 把付費程式複製 20 份送給同學　(2) 在報告中引用一小段文字並註明出處　(3) 在電影公司官方頻道串流觀看影片",
  ["只有 (1)", "只有 (2)", "只有 (3)", "只有 (1) 和 (2)"],
  "複製付費程式送人是侵權；適度引用並註明出處屬公平處理；觀看官方串流是合法使用。",
  "Which of these are examples of copyright infringement?\n(1) Making 20 copies of a paid program for classmates  (2) Quoting a short passage in a report with the source named  (3) Streaming a film from the studio's official channel",
  ["(1) only", "(2) only", "(3) only", "(1) and (2) only"],
  "Copying a paid program for others infringes; a short quotation with a source is fair dealing; streaming from the official channel is lawful.", 0)

# short questions
M("x-ei-bd-collect1", 'E', 2, ['大數據'], "以下哪項是收集大數據的方法？",
  ["記錄網站訪客的點擊和瀏覽行為", "把一張紙抄寫三遍", "只訪問一位朋友", "用計算機計算一道算式"],
  "網站分析可自動記錄龐大的使用者行為數據。",
  "Which is a way of collecting big data?",
  ["Recording visitors' clicks and browsing behaviour on a website", "Copying a sheet of paper three times", "Interviewing just one friend", "Working out one sum on a calculator"],
  "Web analytics automatically records vast amounts of user-behaviour data.", 0)
M("x-ei-bd-collect2", 'E', 2, ['大數據'], "市政府想掌握全市交通狀況，可以用什麼方法收集大數據？",
  ["在道路上安裝大量感應器和攝錄機持續記錄", "每月問十位司機", "只看一天的新聞", "請一個人數車"],
  "大量感應器持續產生數據，符合大數據的數量和速度特徵。",
  "A city wants to know its traffic conditions. How could it collect big data?",
  ["Install many sensors and cameras on roads that record continuously", "Ask ten drivers once a month", "Read one day's news only", "Ask one person to count cars"],
  "Many sensors producing data continuously give the volume and velocity typical of big data.", 0)
M("x-ei-search-engine", 'E', 3, ['大數據', '人工智能', '數據科學'], "數據科學與 AI 如何配合，令搜尋引擎給出更好的結果？",
  ["數據科學收集和統計網上大數據，AI 再利用這些數據理解搜尋意圖並改善結果", "AI 把搜尋結果印成紙張，數據科學負責裝訂", "數據科學負責替搜尋引擎製造硬件，AI 負責供電", "兩者互不相干"],
  "先由數據科學處理和分析大量網上數據，再由 AI 作推理和理解，提升搜尋質素。",
  "How do data science and AI work together to improve a search engine's results?",
  ["Data science gathers and analyses web-scale data, then AI uses it to understand what the user means and improve the results", "AI prints the results on paper and data science binds them", "Data science makes the engine's hardware and AI supplies power", "They are unrelated"],
  "Data science processes and analyses the large web data first; AI then reasons over it to understand queries and improve results.", 0)
M("x-ei-iot-fish", 'E', 2, ['物聯網', '應用'], "一個魚塘養殖場在池中裝上溶氧量感應器，數值過低時自動啟動增氧機並通知養殖戶。這是物聯網在哪方面的應用？",
  ["監測環境並自動調節", "製作魚塘的 3D 模型", "預測股票價格", "翻譯魚類名稱"],
  "感應器偵測環境，經網絡傳送並自動控制設備，是物聯網的典型用法。",
  "A fish farm fits dissolved-oxygen sensors in its ponds; when the reading is too low an aerator starts automatically and the farmer is notified. Which IoT use is this?",
  ["Monitoring the environment and adjusting it automatically", "Making a 3D model of the pond", "Predicting share prices", "Translating fish names"],
  "Sensors detect conditions and the system controls equipment through the network, a typical IoT use.", 0)
M("x-ei-iot-elderly", 'E', 2, ['物聯網', '應用'], "護老院為長者配戴可偵測跌倒的手環，一旦跌倒即向職員手機發出警報。這是物聯網在哪個場所的合適應用？",
  ["醫護和長者照顧：遙距監察住客安全", "餐廳廚房的菜單翻譯", "機場的行李托運計費", "溫室的灌溉安排"],
  "穿戴式感應器把長者的狀況即時傳給照顧人員，是遙距監察。",
  "A care home gives residents wristbands that detect falls and alert staff phones at once. Which suitable IoT use is this?",
  ["Care of the elderly: remotely monitoring residents' safety", "Menu translation in a restaurant kitchen", "Baggage fees at an airport", "Irrigation planning in a greenhouse"],
  "Wearable sensors send a resident's condition to carers in real time, which is remote monitoring.", 0)
M("x-ei-iot-shelf", 'E', 2, ['物聯網', '應用'], "超級市場在貨架上裝上重量感應器，當貨品所剩無幾時自動通知補貨。這屬於：",
  ["物聯網：即時監察存貨", "虛擬實境遊戲", "數碼簽署", "三維打印"],
  "感應器經網絡回報貨量，是物聯網的庫存管理應用。",
  "A supermarket fits weight sensors to its shelves and automatically alerts staff to restock when goods run low. This is:",
  ["IoT: monitoring stock in real time", "A virtual-reality game", "A digital signature", "3D printing"],
  "Sensors report stock levels over the network, an IoT inventory-management use.", 0)
M("x-ei-iot-station", 'E', 2, ['物聯網', '應用'], "鐵路車站在月台安裝感應器，統計即時人流，繁忙時增派職員疏導乘客。這是物聯網的哪種用法？",
  ["監測人流以優化管理", "替乘客加密車票", "預訂酒店", "生成虛擬車站"],
  "感應器收集人流數據並用作管理決策，是物聯網。",
  "A railway station fits sensors on its platforms to count passenger flow live and sends extra staff to guide crowds when busy. Which IoT use is this?",
  ["Monitoring crowd flow to manage it better", "Encrypting tickets for passengers", "Booking hotels", "Generating a virtual station"],
  "Sensors collecting crowd data to inform management decisions is IoT.", 0)
M("x-ei-ergo-rsi", 'E', 1, ['健康', '人體工學'], "以下哪兩項人體工學裝置有助減低 RSI？",
  ["人體工學滑鼠和護腕墊", "更亮的屏幕和防眩光濾片", "更大的硬碟和更快的處理器", "更多的喇叭和麥克風"],
  "滑鼠和護腕墊保持手腕自然姿勢；防眩光濾片針對的是眼睛（CVS）。",
  "Which two ergonomic devices help reduce RSI?",
  ["An ergonomic mouse and a wrist rest", "A brighter screen and an anti-glare filter", "A bigger hard disk and a faster processor", "More speakers and microphones"],
  "A mouse and a wrist rest keep the wrists natural; an anti-glare filter targets the eyes (CVS).", 0)
M("x-ei-ergo-cvs", 'E', 1, ['健康', '人體工學'], "以下哪項裝置有助減少 CVS？",
  ["防眩光屏幕或防藍光眼鏡", "護腕墊", "人體工學椅", "分體式鍵盤"],
  "CVS 與眼睛有關，防眩光和防藍光可減少眼睛負擔；其他三項保護手腕或背部。",
  "Which device helps reduce CVS?",
  ["An anti-glare screen or blue-light-blocking glasses", "A wrist rest", "An ergonomic chair", "A split keyboard"],
  "CVS concerns the eyes, so anti-glare and blue-light blocking reduce the load; the others protect wrists or back.", 0)
M("x-ei-3d-ergo", 'E', 2, ['三維打印', '人體工學'], "3D 打印如何幫助研發人體工學產品？",
  ["可按個別用戶的身體尺寸度身製作", "令所有產品尺寸一樣", "令產品不能修改", "令產品必須用紙造"],
  "3D 打印可按個人量度快速製作合身的物品，如度身訂造的手托或把手。",
  "How can 3D printing help develop ergonomic products?",
  ["Items can be made to fit an individual user's body measurements", "It makes every product the same size", "It makes products impossible to modify", "It forces products to be made of paper"],
  "3D printing can quickly make items to personal measurements, such as a custom hand rest or grip.", 0)
M("x-ei-divide-geo", 'E', 2, ['平等使用', '數碼鴻溝'], "以下哪個例子顯示數碼鴻溝因地理位置而出現？",
  ["離島的居民因沒有網絡覆蓋而無法使用網上服務", "兩個人使用的手機顏色不同", "學生喜歡不同的遊戲", "有人鍵盤打字較快"],
  "地理位置決定網絡覆蓋，偏遠地區居民較難上網。",
  "Which example shows the digital divide caused by geographical location?",
  ["Residents of a remote island cannot use online services because there is no network coverage", "Two people have phones of different colours", "Students like different games", "Someone types faster on a keyboard"],
  "Location decides network coverage, so people in remote areas find it harder to get online.", 0)
M("x-ei-divide-causes", 'E', 2, ['平等使用', '數碼鴻溝'], "以下哪項**不是**造成數碼鴻溝的原因？",
  ["個人喜歡的顏色", "年齡", "教育程度", "殘疾"],
  "年齡、教育程度和殘疾都會影響使用科技的機會；喜歡的顏色則無關。",
  "Which of these is **not** a cause of the digital divide?",
  ["A person's favourite colour", "Age", "Level of education", "Disability"],
  "Age, education and disability all affect access to technology; favourite colour does not.", 0)
M("x-ei-divide-causes2", 'E', 2, ['平等使用', '數碼鴻溝'], "以下哪一組全部都是數碼鴻溝的成因？",
  ["年齡、性別、經濟狀況", "髮型、身高、口味", "星座、血型、生肖", "家中寵物數目、衣服牌子、住所顏色"],
  "年齡、性別和經濟狀況都影響人們取得和使用科技的能力。",
  "Which group lists only causes of the digital divide?",
  ["Age, gender, economic status", "Hairstyle, height, taste", "Star sign, blood type, zodiac animal", "Number of pets, clothing brand, home colour"],
  "Age, gender and economic status all affect people's ability to get and use technology.", 0)
M("x-ei-inclusion-def", 'E', 1, ['平等使用', '數碼共融'], "「數碼共融」是指：",
  ["確保所有人都有機會使用和善用資訊科技的各項活動", "只讓專業人士使用資訊科技", "限制長者使用智能手機", "令所有人使用同一款電腦"],
  "數碼共融讓不同背景和能力的人都能參與數碼社會。",
  "'Digital inclusion' means:",
  ["activities that ensure everyone can access and use ICT", "letting only professionals use ICT", "restricting older people's smartphone use", "making everyone use the same computer"],
  "Digital inclusion lets people of every background and ability take part in the digital society.", 0)
M("x-ei-inclusion-acts", 'E', 2, ['平等使用', '數碼共融'], "以下哪三項是促進數碼共融的必要活動？",
  ["可負擔的上網服務、合用的連網裝置、使用培訓", "更貴的收費、更舊的裝置、取消培訓", "只供應高端手機", "減少技術支援"],
  "有網絡、有裝置、懂得用，並有支援，才能真正共融。",
  "Which three are essential activities for digital inclusion?",
  ["Affordable Internet service, suitable connected devices, and training in using them", "Higher fees, older devices, and no training", "Supplying top-end phones only", "Less technical support"],
  "People need a connection, a device, the skill to use them and support to be truly included.", 0)
M("x-ei-inclusion-not", 'E', 2, ['平等使用', '數碼共融'], "以下哪項**對促進**數碼共融沒有幫助？",
  ["取消長者的技術支援服務", "提供優質的技術支援", "舉辦使用智能裝置的培訓", "提供可負擔的上網服務"],
  "取消支援會令不熟悉科技的人更難跟上。",
  "Which of these does **not** help digital inclusion?",
  ["Cutting technical-support services for older people", "Providing good technical support", "Running training in using smart devices", "Offering affordable Internet service"],
  "Removing support makes it harder for people unfamiliar with technology to keep up.", 0)
M("x-ei-ipd-role1", 'E', 2, ['知識產權', '香港法例'], "以下哪一項是知識產權署的職責？",
  ["註冊商標、專利和外觀設計", "拘捕盜版者", "替學校設計課程", "檢查互聯網速度"],
  "知識產權署負責註冊和提供政策意見；拘捕和起訴是海關的工作。",
  "Which of these is a role of the Intellectual Property Department?",
  ["Registering trade marks, patents and designs", "Arresting pirates", "Designing school curricula", "Checking Internet speeds"],
  "The IP Department handles registration and policy advice; arrests and prosecutions are Customs' work.", 0)
M("x-ei-ipd-role2", 'E', 2, ['知識產權', '香港法例'], "知識產權署的另一項職責是：",
  ["向公眾宣傳保護知識產權的重要性", "管理醫院病床", "維修街燈", "發出駕駛執照"],
  "署方亦負責公眾教育和就保護知識產權的法例和政策提供意見。",
  "Another role of the Intellectual Property Department is to:",
  ["educate the public on the importance of protecting IP", "manage hospital beds", "repair street lamps", "issue driving licences"],
  "It also educates the public and advises on the laws and policies protecting IP.", 0)
M("x-ei-customs-role", 'E', 1, ['知識產權', '香港法例'], "香港海關在保護知識產權方面的職責是：",
  ["執法，對盜版和仿冒採取法律行動", "替公司設計商標", "替程式編寫原始碼", "替用戶製造水印"],
  "海關負責執行知識產權法例，打擊盜版和假冒商品。",
  "In protecting intellectual property, the role of Hong Kong Customs is to:",
  ["enforce the law and take action against piracy and counterfeiting", "design trade marks for companies", "write source code for programs", "make watermarks for users"],
  "Customs enforces IP laws and acts against piracy and counterfeit goods.", 0)
F("x-ei-ordinance", 'E', 1, ['知識產權', '香港法例'], "香港哪一條條例禁止未經授權複製及使用電腦程式？（填條例名稱，如《＿＿＿＿條例》）",
  "《版權條例》保護電腦程式等作品，禁止未經授權複製。",
  "Which Hong Kong ordinance prohibits unauthorised copying and use of computer programs? (name it, e.g. the ____ Ordinance)",
  "The Copyright Ordinance protects works such as computer programs against unauthorised copying.", ["版權", "版權條例", "copyright", "copyrightordinance"])

# long 1: VR goggles
M("x-ei-arvr-fig", 'E', 1, ['擴增實境', '虛擬實境'], "下圖 A、B 兩個畫面，哪一個是 AR 的畫面？為什麼？",
  ["A：因為真實房間仍然可見，並疊加了虛擬圖像", "B：因為全部畫面都由電腦生成", "A：因為畫面全部由電腦生成", "B：因為保留了真實房間"],
  "AR 在真實環境上疊加數碼內容；全部由電腦生成的畫面屬 VR。",
  "In the two views A and B below, which one is AR, and why?",
  ["A: the real room is still visible with a virtual image overlaid", "B: the whole view is computer-made", "A: because the whole view is computer-made", "B: because it keeps the real room"],
  "AR overlays digital content on the real environment; a fully computer-made view is VR.", 0, fig=ARVR)
M("x-ei-vr-display", 'E', 2, ['虛擬實境', '硬件'], "VR 頭戴裝置為什麼需要高解像度的顯示屏？",
  ["提供清晰細緻的畫面，令沉浸感更強", "令裝置可以充電", "令裝置更輕", "令聲音更大"],
  "畫面離眼睛很近，解像度不足會看到粗糙的像素，破壞沉浸感。",
  "Why does a VR headset need a high-resolution display?",
  ["To give clear, detailed pictures that deepen immersion", "So the headset can be recharged", "To make it lighter", "To make the sound louder"],
  "The screen sits right in front of the eyes; low resolution shows coarse pixels and breaks immersion.", 0)
M("x-ei-vr-sensor", 'E', 2, ['虛擬實境', '硬件'], "VR 頭戴裝置中的動作感應器有什麼作用？",
  ["追蹤頭部和身體的動作，令虛擬畫面即時作出對應", "把畫面轉成文字", "加密玩家的名字", "計算網絡費用"],
  "感應器偵測動作，讓視角隨使用者轉動，增強互動。",
  "What is the role of the motion sensors in a VR headset?",
  ["Tracking head and body movement so the virtual view responds at once", "Turning the picture into text", "Encrypting the player's name", "Calculating network fees"],
  "Sensors detect movement so the view turns with the user, improving interactivity.", 0)
M("x-ei-vr-gpu", 'E', 2, ['虛擬實境', '硬件'], "VR 系統中的圖形處理器（GPU）主要負責：",
  ["快速生成高質素的立體畫面，確保畫面流暢不卡頓", "儲存玩家的密碼", "把電源轉成電波", "替用戶登入社交網站"],
  "VR 要即時繪製兩隻眼睛的畫面，GPU 提供所需的運算能力。",
  "In a VR system, what does the graphics processing unit (GPU) mainly do?",
  ["Quickly renders high-quality 3D images so the view stays smooth without lag", "Stores the player's passwords", "Converts power into radio waves", "Logs the user in to social sites"],
  "VR must draw a view for each eye in real time, and the GPU supplies the processing power.", 0)
M("x-ei-vr-health", 'E', 2, ['虛擬實境', '健康'], "長時間使用 VR 頭戴裝置，可能引致哪兩項健康問題？",
  ["眼睛疲勞和頭暈", "聽力增強和視力提升", "牙齒蛀蝕和脫髮", "骨質增加和身高增加"],
  "近距離盯着屏幕令眼睛疲勞，畫面與身體感覺不一致易令人暈眩；裝置也可能造成頸痛。",
  "Which two health problems can prolonged use of a VR headset cause?",
  ["Eye strain and dizziness", "Stronger hearing and better sight", "Tooth decay and hair loss", "Denser bones and greater height"],
  "Close-up screens tire the eyes, and a mismatch between the view and body sense causes dizziness; the weight may also strain the neck.", 0)
M("x-ei-vr-ergo-why", 'E', 2, ['虛擬實境', '人體工學'], "VR 頭戴裝置為什麼要採用人體工學設計？",
  ["確保長時間佩戴也舒適，減少頭、頸和面部的負擔", "令裝置的價錢更貴", "令裝置更重", "令佩戴者不能轉頭"],
  "人體工學設計減少壓力和疲勞，使用者才能舒適地使用較長時間。",
  "Why should a VR headset use an ergonomic design?",
  ["So it stays comfortable over long use and strains the head, neck and face less", "To make it cost more", "To make it heavier", "To stop the wearer turning the head"],
  "Ergonomic design reduces pressure and fatigue, so users can wear it comfortably for longer.", 0)
M("x-ei-vr-ergo-feat", 'E', 2, ['虛擬實境', '人體工學'], "以下哪兩項是 VR 頭戴裝置的人體工學設計特點？",
  ["可調校的頭帶和輕巧的物料", "更窄的視野和更重的機身", "固定尺寸而不可調校的頭帶", "堅硬而不透氣的面墊"],
  "可調頭帶適合不同頭型，輕物料減少壓力，柔軟透氣的面墊更舒適。",
  "Which two are ergonomic design features of a VR headset?",
  ["Adjustable straps and lightweight materials", "A narrower view and a heavier body", "A fixed-size strap that cannot be adjusted", "Hard, non-breathable face padding"],
  "Adjustable straps fit different heads, light materials cut pressure and soft breathable padding is comfier.", 0)
M("x-ei-vr-apps", 'E', 1, ['虛擬實境', '應用'], "除遊戲外，VR 還有哪兩項合適的應用？",
  ["訓練模擬和虛擬導賞", "打印紙張和裝訂", "備份檔案和壓縮檔案", "計算薪金和報稅"],
  "VR 可用於模擬訓練（如消防演習）和虛擬旅遊／導賞。",
  "Besides games, which two applications suit VR?",
  ["Training simulations and virtual tours", "Printing paper and binding", "Backing up and compressing files", "Calculating salary and tax"],
  "VR is used for training simulations such as fire drills and for virtual tours.", 0)

# long 2: smartphones
M("x-ei-info-adv", 'E', 1, ['資訊年代', '資訊自由'], "在資訊年代，從互聯網獲取資訊有哪兩個優點？",
  ["資訊最新，而且種類繁多", "所有資訊都經過專家核實", "不需要任何設備", "資訊永遠不會過時失效"],
  "互聯網提供大量最新和多元的資訊，不少更是免費；但並非每項都經核實。",
  "In the Information Age, which two are advantages of getting information from the Internet?",
  ["It is up to date and comes in many kinds", "All of it is checked by experts", "No device is needed", "Information never goes out of date"],
  "The Internet offers plenty of up-to-date, varied information, much of it free; but not all of it is verified.", 0)
M("x-ei-info-dis", 'E', 1, ['資訊年代', '資訊自由'], "從互聯網獲取資訊有哪兩個缺點？",
  ["資訊來源可能不可靠，而且容易令人上癮", "資訊總是過時", "資訊必須付費購買", "只有一種語言可用"],
  "未經篩選的資訊質素參差，加上容易沉迷，是主要缺點。",
  "Which two are disadvantages of getting information from the Internet?",
  ["Sources may be unreliable, and it can be addictive", "The information is always out of date", "Information must always be bought", "Only one language is available"],
  "Unfiltered information varies in quality and browsing can be addictive.", 0)
M("x-ei-phone-cvs", 'E', 2, ['健康', '電腦視覺綜合症', '智能手機'], "以下哪三項手機設計特點有助緩解 CVS？",
  ["藍光濾鏡、可調屏幕亮度、放大字體選項", "更小的字體、固定最高亮度、閃爍的通知", "更重的機身、更小的屏幕、更亮的背光", "更多廣告彈出視窗"],
  "藍光濾鏡減少刺激，可調亮度配合環境，大字體減少瞇眼；其餘做法會加重眼睛負擔。",
  "Which three phone design features help ease CVS?",
  ["A blue-light filter, adjustable brightness and a larger-text option", "Smaller fonts, fixed maximum brightness and flashing alerts", "A heavier body, a smaller screen and a brighter backlight", "More pop-up adverts"],
  "A blue-light filter lessens glare, adjustable brightness suits the surroundings and large text avoids squinting; the others strain the eyes more.", 0)
M("x-ei-phone-neck", 'E', 2, ['健康', '智能手機'], "除 CVS 外，長時間低頭使用手機最容易引致：",
  ["頸痛和背痛", "聽力下降", "皮膚過敏", "肺部感染"],
  "低頭的姿勢令頸椎承受較大壓力，造成頸和背的勞損。",
  "Besides CVS, using a phone for long periods with the head bowed most easily causes:",
  ["neck and back pain", "hearing loss", "skin allergy", "lung infection"],
  "A bowed head puts extra load on the neck vertebrae and strains the neck and back.", 0)
M("x-ei-phone-prevent", 'E', 2, ['健康', '智能手機'], "為預防因長時間使用手機而引致的頸痛和背痛，以下哪兩項措施最恰當？",
  ["每小時休息一會，並常伸展放鬆肌肉", "把手機放得更低，繼續低頭", "整晚連續使用，不休息", "把屏幕亮度調至最暗並繼續使用"],
  "定時休息和伸展令肌肉得到放鬆，減少勞損。",
  "To prevent the neck and back pain caused by long phone use, which two measures are most suitable?",
  ["Take a short break every hour and stretch to relax the muscles often", "Hold the phone lower and keep the head bowed", "Use it all night without rest", "Set the screen to the dimmest level and carry on"],
  "Regular breaks and stretching let the muscles relax and reduce strain.", 0)
M("x-ei-responsive", 'E', 2, ['網頁設計', '響應式'], "為什麼響應式網頁設計對手機用戶很重要？",
  ["網頁會按屏幕大小自動調整，令瀏覽和閱讀更方便", "網頁會自動加密所有用戶", "網頁會令手機更快充電", "網頁只能在電腦上顯示"],
  "響應式設計令版面適應不同屏幕尺寸，減少放大縮小和橫向捲動的麻煩。",
  "Why is responsive web design important for mobile users?",
  ["Pages adjust to the screen size, making navigation and reading easier", "Pages automatically encrypt every user", "Pages make the phone charge faster", "Pages can only be shown on computers"],
  "Responsive layouts adapt to screen size, avoiding constant zooming and sideways scrolling.", 0)

# long 3: operating systems
M("x-ei-os-func", 'E', 1, ['操作系統', '系統軟件'], "以下哪兩項是作業系統的功能？",
  ["管理硬件資源和提供用戶介面", "編寫網頁內容和設計商標", "替用戶製作簡報和撰寫報告", "設計網絡電纜"],
  "作業系統管理 CPU、記憶體、儲存裝置及檔案，並提供介面讓用戶操作。",
  "Which two are functions of an operating system?",
  ["Managing hardware resources and providing a user interface", "Writing web content and designing logos", "Making slides and writing reports for the user", "Designing network cables"],
  "An OS manages the CPU, memory, storage and files and provides an interface for the user.", 0)
M("x-ei-driver", 'E', 2, ['操作系統', '系統軟件'], "新買的打印機接駁電腦後，要安裝哪種系統軟件，電腦才能與它溝通？",
  ["設備驅動程式", "電子試算表", "圖像編輯軟件", "網頁瀏覽器"],
  "設備驅動程式是讓作業系統與硬件溝通的系統軟件。",
  "After connecting a new printer, which system software must be installed so the computer can communicate with it?",
  ["A device driver", "A spreadsheet", "An image editor", "A web browser"],
  "A device driver is system software that lets the operating system talk to hardware.", 0)
M("x-ei-utility", 'E', 2, ['系統軟件', '工具程式'], "以下哪項屬於系統軟件中的工具程式？",
  ["防毒軟件和備份軟件", "文書處理軟件", "電子遊戲", "試算表"],
  "工具程式負責維護電腦系統，如偵測移除惡意軟件、備份和復原；文書處理、遊戲和試算表是應用軟件。",
  "Which of these are utility programs, a kind of system software?",
  ["Antivirus and backup software", "Word-processing software", "Video games", "Spreadsheets"],
  "Utility programs maintain the computer system, such as removing malware and backing up; word processors, games and spreadsheets are application software.", 0)
M("x-ei-os-adv", 'E', 2, ['操作系統', '開放源碼'], "與有版權的作業系統比較，開放源碼作業系統有哪兩個優點？",
  ["通常免費，並可按需要修改和度身訂造", "必然有專人上門維修", "不可修改但價錢更貴", "只能在一部電腦上使用"],
  "開放源碼系統一般免費，原始碼公開，用戶可修改配合需要。",
  "Compared with a copyrighted operating system, which two advantages does an open-source OS have?",
  ["It is usually free and can be modified and customised as needed", "It always comes with someone to repair it on site", "It cannot be modified and costs more", "It can run on only one computer"],
  "Open-source systems are generally free and publish their source, so users can modify them to suit.", 0)
M("x-ei-os-dis", 'E', 2, ['操作系統', '開放源碼'], "與有版權的作業系統比較，開放源碼作業系統的一個缺點是：",
  ["官方支援可能有限", "必須每年付授權費", "原始碼不公開", "不能由用戶修改"],
  "開放源碼系統多靠社群支援，不一定有官方的服務保證。",
  "Compared with a copyrighted operating system, a disadvantage of an open-source OS is that:",
  ["official support may be limited", "an annual licence fee must be paid", "its source code is secret", "users cannot modify it"],
  "Open-source systems often rely on community help rather than guaranteed official service.", 0)
YN("x-ei-yn-song", 'E', 2, ['版權', '共享軟件'], "Kim 用一款共享軟件編寫了自己的原創歌曲，然後發布這首歌。她作為創作人，這樣做是否合法？",
   "歌曲的版權屬創作人；使用什麼軟件創作並不影響這點（但仍須合法使用該軟件）。",
   "Kim writes her own original song with a shareware music editor and then releases it. As the creator, is this legal?",
   "The copyright in the song belongs to its creator; the software used does not change that (provided she uses the software lawfully).", True)
M("x-ei-share-vs-free", 'E', 2, ['軟件', '共享軟件', '免費軟件'], "共享軟件與免費軟件有什麼不同？",
  ["共享軟件通常有試用期或功能限制，免費軟件則無須付費也沒有試用期", "共享軟件永遠免費，免費軟件要先付費", "共享軟件一定公開原始碼，免費軟件不會", "兩者完全相同"],
  "共享軟件是先試後買，常限制時間或功能；免費軟件則是免費使用。",
  "How does shareware differ from freeware?",
  ["Shareware usually has a trial period or limited features, whereas freeware needs no payment and has no trial period", "Shareware is free for ever and freeware must be paid for first", "Shareware always publishes its source code and freeware never does", "They are exactly the same"],
  "Shareware is try-then-buy, often limited in time or features; freeware is simply free to use.", 0)


out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'questions-extra3-e.json')
with open(out, 'w', encoding='utf-8') as f:
    json.dump({'source': 'Cinderwatch workbook-aligned questions (original HKDSE ICT-style practice, written for this game)', 'count': len(Q), 'questions': Q}, f, ensure_ascii=False, indent=1)
print('wrote', len(Q), 'questions to', out)
