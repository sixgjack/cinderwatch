// Open Day mode (開放日模式): a five-minute, primary-level version of the game for a school open day
// booth (booth PCs, tablets and visitors' phones). Open it with #openday=1 in the URL.
//
//  - Start screen, question card and result card are this file's own DOM (#od) in the lobby's pixel frames.
//  - Questions come only from QBANK_OPEN (data/openday-questions.json, written by tools/openday_questions.py);
//    the HKDSE bank (QBANK) is never asked here, and QBANK_OPEN is never asked in a normal run.
//  - One fixed map, five short waves ending with a small boss, four simple towers, generous gold.
//  - Kiosk: nothing is read from or written to the normal saves. Progress that normally lasts between runs
//    (META, BEACON) is reset to defaults in memory, and while the mode is on every localStorage write except
//    this mode's own key ('cinderwatch.openday.v1', today's best score) is dropped. The mode is fixed for the
//    page's lifetime: changing the URL hash to or from #openday=1 reloads the page.
//  - Hooks in other files are marked "Open Day:" (62-game, 63-mods, 72-ui, 74-quiz, 90-main). When the mode
//    is off, OPENDAY.on is false and none of this runs.

// ---- Things the school may want to change -------------------------------------------------------------
// The line under the game title on the start screen and the result card, e.g. { zh: 'XX中學開放日', en: 'XX College Open Day' }.
const OPENDAY_TITLE = { zh: '開放日', en: 'Open Day' };
// The one fixed map: a land (biome key) and a board seed. If the biome key does not exist in this build,
// the fallback below is used instead.
const OPENDAY_MAP = { biome: 'ashen', seed: 37 };
const OPENDAY_MAP_FALLBACK = { biome: 'ashen', seed: 37 };

const OPENDAY = (() => {
  const on = !!HASH.openday && HASH.openday !== '0';
  // Changing the hash to or from #openday=1 on an open page reloads it, so the mode always starts clean.
  window.addEventListener('hashchange', () => { const want = /(^|[#&])openday=(?!0)/.test(location.hash) || /(^|[#&])openday(&|$)/.test(location.hash); if (want !== on) location.reload(); });
  const KEY = 'cinderwatch.openday.v1';
  const BANK = (typeof QBANK_OPEN !== 'undefined' && QBANK_OPEN.questions) || [];
  const TOWERS = ['archer', 'bombard', 'frost', 'guard'];
  const MAXLV = 3;                       // highest tower level index here (4 stars); no materials are ever needed
  const START_GOLD = 260, RIGHT_GOLD = 15, FIRST_WAVE = 12, GAP = 9;
  const IDLE = 60, IDLE_WARN = 45, RESULT_T = 30;
  // Five short waves: [monster, how many, seconds between them]. The fifth ends with a small boss.
  const WAVES = [
    [['skel', 8, 1.5], ['rat', 3, .5]],
    [['skel', 6, 1.2], ['bat', 4, .9], ['rat', 5, .45]],
    [['skel', 6, 1.0], ['spider', 6, .45], ['slime', 3, 1.6], ['wolf', 3, .8]],
    [['knight', 3, 2.0], ['skel', 8, .9], ['bat', 5, .8], ['ghoul', 4, .9]],
    [['skel', 6, 1.0], ['rat', 4, .45]],
  ];
  const WAVE_HP = [1, 1.1, 1.2, 1.35, 1.45], BOSS = 'giant', BOSS_HP = .4;
  const RANKS = [[0, '小小探險家', 'Little explorer'], [3, 'ICT 小學徒', 'ICT apprentice'], [6, 'ICT 小達人', 'ICT star'], [10, 'ICT 小博士', 'ICT whizz']];

  const O = { on, MAXLV, view: null, cur: null, run: null, lang: HASH.lang === 'en' ? 'en' : 'zh', recent: [], lastIn: performance.now(), resultAt: 0, el: null, idleEl: null, prevSpawn: false, pad: null, upT: 0 };
  const L = (zh, en) => O.lang === 'en' ? en : zh;
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const newRun = () => ({ asked: 0, right: 0, wrong: 0, built: 0, won: false });

  // ---- Keep the normal saves untouched ----
  if (on) {
    try {
      const st = Storage.prototype, set0 = st.setItem, rm0 = st.removeItem, clr0 = st.clear, ls = window.localStorage;
      st.setItem = function (k, v) { if (this === ls && !String(k).startsWith(KEY)) return; return set0.call(this, k, v); };
      st.removeItem = function (k) { if (this === ls && !String(k).startsWith(KEY)) return; return rm0.call(this, k); };
      st.clear = function () { if (this === ls) return; return clr0.call(this); };
    } catch (e) {}
    // Defaults in memory only: no workshop perks, stars, artifacts, beacon skills or materials from this device.
    const D = META.D;
    Object.assign(D, { charms: 0, owned: ['archer', 'bombard', 'spire', 'guard', 'frost', 'ballista'], stars: {}, perks: {}, arts: [], equip: [], elem: 'fire', elems: ['fire'], day: '', streak: 0, draws: 0, pity: 0 });
    for (const k in D.mats) D.mats[k] = 0; G.mats = D.mats;
    BEACON.reset(); applyPerks(); recalcMods();
    // The fixed map, and no lobby at start (HASH.demo skips it in QZ.init).
    const map = BIOMES.some(b => b.key === OPENDAY_MAP.biome) ? OPENDAY_MAP : OPENDAY_MAP_FALLBACK;
    HASH.biome = map.biome; HASH.seed = String(map.seed); HASH.demo = '1'; delete HASH.ff; delete HASH.level; delete HASH.board;
    // QZ.init runs in boot(); set up right after it.
    // Registered before QZ.init's own key handler so the Q panel and the advanced keys never open here.
    window.addEventListener('keydown', onKey, true);
    const qi = QZ.init; QZ.init = function () { qi.apply(this, arguments); setup(); };
  }

  // ---- Pixel text (same helpers as PAGES in 89q-pages.js) ----
  const px = (str, s = 2, col = '#ffd27a') => '<canvas class="gp-px" data-px="' + esc(str) + '" data-s="' + s + '" data-c="' + col + '" aria-label="' + esc(str) + '"></canvas>';
  const icon = (name, n = 2) => '<canvas class="gp-ic" data-icon="' + name + '" data-s="' + n + '" aria-hidden="true"></canvas>';
  function paint(root) {
    const dpr = Math.max(1, Math.round(devicePixelRatio || 1));
    for (const cv of root.querySelectorAll('canvas.gp-px')) {
      const s = +cv.dataset.s, k = s * dpr, str = cv.dataset.px, w = PX.measure(str) + 2, h = PX.LINE + 2;
      cv.width = w * k; cv.height = h * k; cv.style.width = w * s + 'px'; cv.style.height = h * s + 'px';
      const c = cv.getContext('2d'); c.imageSmoothingEnabled = false; PX.text(c, str, 0, 0, k, cv.dataset.c, { shadow: '#05060a' });
    }
    for (const cv of root.querySelectorAll('canvas.gp-ic')) {
      const n = +cv.dataset.s, [iw, ih] = PX.iconSize(cv.dataset.icon), k = n * dpr;
      cv.width = iw * k; cv.height = ih * k; cv.style.width = iw * n + 'px'; cv.style.height = ih * n + 'px';
      const c = cv.getContext('2d'); c.imageSmoothingEnabled = false; PX.icon(c, cv.dataset.icon, 0, 0, k);
    }
    for (const cv of root.querySelectorAll('canvas.od-pic')) pic(cv, cv.dataset.pic);
  }
  function shareFrames() { const lob = document.getElementById('lobby'); if (!lob) return; const cs = getComputedStyle(lob); for (const v of ['--plate', '--plateHi', '--prim', '--primHi', '--btn', '--btnOn']) { const x = cs.getPropertyValue(v); if (x) document.documentElement.style.setProperty(v, x); } }

  // The three picture steps on the start screen, drawn as pixel art (no outside artwork).
  function pic(cv, kind) {
    const W = 60, H = 40, k = 3; cv.width = W * k; cv.height = H * k; const c = cv.getContext('2d'); c.imageSmoothingEnabled = false;
    const P = (x, y, w, h, col) => { c.fillStyle = col; c.fillRect(x * k, y * k, w * k, h * k); };
    P(0, 0, W, H, '#0e1018');
    const ell = (cx, cy, rx, ry, col) => { for (let y = -ry; y <= ry; y++) for (let x = -rx; x <= rx; x++) if ((x * x) / (rx * rx) + (y * y) / (ry * ry) <= 1) P(cx + x, cy + y, 1, 1, col); };
    if (kind === 'pad') {
      ell(30, 30, 19, 7, '#5a4a20'); ell(30, 30, 16, 6, '#e8b04a'); ell(30, 30, 13, 5, '#8a7a62'); ell(30, 30, 10, 4, '#a8987a');
      for (let r = 0; r < 4; r++) P(30 - r - 1, 18 - r, 2 * r + 2, 1, '#ffd75a'); P(29, 6, 2, 9, '#ffd75a');
      P(8, 12, 2, 2, '#ffe68a'); P(50, 10, 2, 2, '#ffe68a'); P(46, 20, 1, 1, '#ffe68a'); P(13, 22, 1, 1, '#ffe68a');
    } else if (kind === 'tower') {
      TOWERS.forEach((t, i) => { const x = 2 + i * 14 + (i > 1 ? 1 : 0), on = i === 0; P(x, 8, 13, 24, on ? '#ffd75a' : '#5d4c35'); P(x + 1, 9, 11, 22, on ? '#3a2c14' : '#151925'); const [iw, ih] = PX.iconSize(TOWER[t].icon); PX.icon(c, TOWER[t].icon, Math.round((x + 6.5) * k - iw), Math.round(20 * k - ih), 2, on ? 1 : .55); });
      for (let r = 0; r < 4; r++) P(8 - r, 36 - r, 2 * r + 2, 1, '#ffd75a'); P(7, 37, 4, 3, '#ffd75a');
    } else {
      P(4, 3, 52, 34, '#5d4c35'); P(5, 4, 50, 32, '#151925'); P(26, 6, 8, 2, '#e8dcc4'); P(32, 8, 2, 3, '#e8dcc4'); P(29, 11, 3, 2, '#e8dcc4'); P(29, 14, 3, 2, '#e8dcc4');
      const row = (y, col, w) => { P(9, y, 42, 5, col); P(10, y + 1, 40, 3, '#0e1018'); P(12, y + 2, w, 1, '#a79e8a'); };
      row(18, '#5d4c35', 20); row(24, '#8fd46a', 26); row(30, '#5d4c35', 16);
      P(44, 25, 1, 2, '#8fd46a'); P(45, 27, 1, 1, '#8fd46a'); P(46, 24, 1, 3, '#8fd46a'); P(47, 22, 1, 2, '#8fd46a');
    }
  }

  // ---- Setup (after QZ.init, before the first board is built) ----
  function setup() {
    O.lang = HASH.lang === 'en' ? 'en' : 'zh'; QZ.setLang(O.lang);
    // Replace the learning-mode entry points with this mode's own.
    QZ.ask = ask; QZ.update = () => {}; QZ.loadout = () => TOWERS.slice(); QZ.blocking = () => !!O.view && O.view !== 'play';
    QZ.landToast = () => {}; QZ.openPanel = () => {};
    INTRO.want = () => {};   // no first-encounter cards (materials, map features) in this mode
    const d0 = UI.draw; UI.draw = function () { d0(); if (O.view === 'play') prompts(); };
    UI.setManual(true);
    const el = O.el = document.createElement('div'); el.id = 'od'; el.hidden = true; document.body.appendChild(el);
    for (const ev of ['pointerdown', 'pointermove', 'pointerup', 'pointercancel', 'touchstart', 'touchmove', 'touchend', 'touchcancel', 'wheel', 'dblclick', 'contextmenu', 'gesturestart', 'gesturechange', 'gestureend']) el.addEventListener(ev, e => e.stopPropagation(), { passive: true });
    el.addEventListener('click', onClick);
    const ie = O.idleEl = document.createElement('div'); ie.className = 'od-idle'; ie.hidden = true; ie.setAttribute('role', 'status'); document.body.appendChild(ie);
    const mark = () => { O.lastIn = performance.now(); };
    for (const ev of ['pointerdown', 'keydown', 'wheel', 'touchstart']) window.addEventListener(ev, mark, { capture: true, passive: true });
    setInterval(timers, 250);
    shareFrames(); show('start');
  }

  function show(v) { O.view = v; UI.dropTouches(); UI.keys.clear(); if (v === 'play') { O.el.hidden = true; O.el.innerHTML = ''; try { R.canvas.focus(); } catch (e) {} return; } O.el.hidden = false; render(); }

  // ---- Rendering the three screens ----
  function langBtns() { return '<div class="od-lang" role="group" aria-label="語言 Language">' + [['zh', '中文'], ['en', 'English']].map(([k, n]) => '<button type="button" class="gp-btn' + (O.lang === k ? ' on' : '') + '" data-a="lang" data-l="' + k + '" aria-pressed="' + (O.lang === k) + '">' + n + '</button>').join('') + '</div>'; }
  function render() {
    const v = O.view, big = innerWidth >= 700 && innerHeight >= 560; let h = '';
    // Pixel text never wider than the card (phones are 390px wide).
    const fit = (str, max) => Math.max(2, Math.min(max, Math.floor((Math.min(innerWidth, 760) - 76) / (PX.measure(str) + 2))));
    if (v === 'start') {
      h += langBtns() + '<div class="od-box od-start">';
      h += '<h1 class="od-title"><span class="sr">燼守 Cinderwatch</span>' + px(L('燼守', 'CINDERWATCH'), fit(L('燼守', 'CINDERWATCH'), big ? 8 : 6), '#ffd9a8') + '<br>' + px(L(OPENDAY_TITLE.zh, OPENDAY_TITLE.en), fit(L(OPENDAY_TITLE.zh, OPENDAY_TITLE.en), big ? 3 : 2), '#e8b04a') + '</h1>';
      const steps = [['pad', L('點發光的圓台', 'Tap a glowing pad')], ['tower', L('選一座塔', 'Pick a tower')], ['quiz', L('答對問題，塔就建好', 'Answer right: it is built!')]];
      h += '<ol class="od-steps">' + steps.map((s, i) => '<li class="od-step"><canvas class="od-pic" data-pic="' + s[0] + '" aria-hidden="true"></canvas><span><b>' + (i + 1) + '</b>' + esc(s[1]) + '</span></li>').join('') + '</ol>';
      h += '<button type="button" class="gp-prim od-go" data-a="go" autofocus>' + px(L('開始', 'START'), big ? 5 : 4, '#2a1408') + '</button>';
      h += '<p class="od-best">' + icon('star', 2) + esc(L('今日最高分：', "Today's best: ")) + '<b>' + best() + '</b></p></div>';
    } else if (v === 'ask') {
      const c = O.cur, q = c.q, opts = txt(q, 'o'), fig = (q[O.lang] && q[O.lang].fig) || q.fig || (q.zh && q.zh.fig);
      h += '<div class="od-box od-card' + (c.done ? (c.ok ? ' ok' : ' no') : '') + '" role="dialog" aria-modal="true" aria-labelledby="od-q">';
      h += '<div class="od-head"><span>' + esc(L(c.spec.zh, c.spec.en)) + '</span><button type="button" class="gp-btn od-x" data-a="cancel" aria-label="' + esc(L('取消', 'Cancel')) + '">✕</button></div>';
      h += '<div class="od-stem" id="od-q">' + inline(txt(q, 's')) + '</div>';
      if (fig) h += '<div class="qz-fig od-fig" aria-hidden="true">' + fig + '</div>';
      h += '<div class="od-opts' + (q.yn ? ' yn' : '') + '">' + opts.map((o, i) => {
        const cls = c.done ? (i === q.a ? ' right' : i === c.resp ? ' wrong' : ' dim') : '';
        return '<button type="button" class="gp-btn od-opt' + cls + '" data-a="opt" data-i="' + i + '"' + (c.done ? ' disabled' : '') + (i === 0 && !c.done ? ' autofocus' : '') + '><b>' + (q.yn ? (i ? '✗' : '✓') : 'ABC'[i]) + '</b><span>' + inline(o) + '</span></button>';
      }).join('') + '</div>';
      if (c.done) {
        h += '<div class="od-verdict" role="status">' + (c.ok ? px(L('答對了！', 'RIGHT!'), 3, '#9fe8b0') + '<em>+' + RIGHT_GOLD + ' ' + icon('coin', 2) + '</em>' : px(L('差一點！', 'NEARLY!'), 3, '#ffb08a') + '<em>' + esc(L('正確答案：', 'The answer: ')) + inline(opts[q.a]) + '</em>') + '</div>';
        h += '<p class="od-x2">' + inline(txt(q, 'x')) + '</p>';
        h += '<div class="od-row"><button type="button" class="gp-prim od-next" data-a="' + (c.ok ? 'done' : 'retry') + '" autofocus>' + esc(c.ok ? L('好！', 'OK!') : L('再試一題', 'Try another')) + '</button></div>';
      }
      h += '</div>';
    } else if (v === 'result') {
      const r = O.run, st = r.stars;
      h += '<div class="od-box od-card od-result" role="dialog" aria-modal="true" aria-labelledby="od-r">';
      h += '<h2 id="od-r" class="od-rt">' + px(L('小小守城者', 'YOUNG DEFENDER'), fit(L('小小守城者', 'YOUNG DEFENDER'), big ? 5 : 4), '#ffe68a') + '</h2>';
      h += '<div class="od-stars" aria-label="' + st + ' / 3">' + [0, 1, 2].map(i => icon(i < st ? 'star' : 'starEmpty', big ? 7 : 6)).join('') + '</div>';
      h += '<div class="od-facts">';
      h += '<p>' + icon('star', 2) + esc(L('答對 ', 'Questions right: ')) + '<b>' + r.right + '</b>' + esc(L(' 題', '')) + '</p>';
      h += '<p>' + icon('skull', 2) + esc(L('打倒怪物 ', 'Monsters defeated: ')) + '<b>' + r.kills + '</b>' + esc(L(' 隻', '')) + '</p>';
      h += '<p>' + icon('flame', 2) + (r.won ? '<b>' + esc(L('城堡守住了！', 'The castle is safe!')) + '</b>' : esc(L('城堡被攻破了，下次一定得！', 'The castle fell. You will get it next time!'))) + '</p>';
      h += '</div><div class="od-rank">' + px(rank(r.right), fit(rank(r.right), 3), '#ffd27a') + '</div>';
      h += '<p class="od-score">' + esc(L('分數 ', 'Score ')) + '<b>' + r.score + '</b>' + (r.newBest ? ' <i>' + esc(L('今日最高分！', "Today's best!")) + '</i>' : ' · ' + esc(L('今日最高分 ', "Today's best ")) + best()) + '</p>';
      h += '<div class="od-row"><button type="button" class="gp-prim od-go" data-a="again" autofocus>' + px(L('再玩一次', 'PLAY AGAIN'), fit(L('再玩一次', 'PLAY AGAIN'), big ? 4 : 3), '#2a1408') + '</button></div>';
      h += '<p class="od-count"><span data-count>' + RESULT_T + '</span>' + esc(L(' 秒後回到開始畫面', ' s until the start screen')) + ' · <button type="button" class="od-link" data-a="start">' + esc(L('回到開始', 'Back to start')) + '</button></p>';
      h += '<p class="od-foot">' + esc(L('燼守 · ' + OPENDAY_TITLE.zh, 'Cinderwatch · ' + OPENDAY_TITLE.en)) + '</p></div>';
    }
    O.el.className = 'od-v-' + v; O.el.innerHTML = h; paint(O.el);
    document.documentElement.lang = O.lang === 'en' ? 'en' : 'zh-Hant-HK';
    const f = O.el.querySelector('[autofocus]:not([disabled])'); if (f) try { f.focus({ preventScroll: true }); if (v === 'ask' && O.cur && O.cur.done) f.scrollIntoView({ block: 'nearest' }); } catch (e) {}
  }
  const txt = (q, f) => (q[O.lang] && q[O.lang][f]) || q.zh[f];
  const inline = t => esc(t).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>').replace(/\n/g, '<br>');
  const rank = n => { let i = 0; while (i + 1 < RANKS.length && n >= RANKS[i + 1][0]) i++; return L(RANKS[i][1], RANKS[i][2]); };
  const today = () => { const d = new Date(); return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); };
  function best() { try { const j = JSON.parse(localStorage.getItem(KEY) || 'null'); return j && j.day === today() ? +j.best || 0 : 0; } catch (e) { return 0; } }
  function saveBest(n) { try { localStorage.setItem(KEY, JSON.stringify({ day: today(), best: n })); } catch (e) {} }

  function onClick(e) {
    const b = e.target.closest('[data-a]'); if (!b || b.disabled) return; const a = b.dataset.a;
    if (!AU.ready) AU.unlock();
    if (a === 'lang') { O.lang = b.dataset.l; QZ.setLang(O.lang); render(); sfx('uiClick', CAM.x, CAM.z, .6); }
    else if (a === 'go' || a === 'again') begin();
    else if (a === 'start') goStart();
    else if (a === 'opt') answer(+b.dataset.i);
    else if (a === 'cancel') { O.cur = null; show('play'); sfx('uiHover', CAM.x, CAM.z, .6); }
    else if (a === 'retry') { O.cur.q = pick(); O.cur.done = false; O.cur.resp = null; render(); sfx('uiHover', CAM.x, CAM.z, .8); }
    else if (a === 'done') finish();
  }
  // Keys: on a card, 1-3 / A-C / Y-N answer and Esc cancels; in battle only building, upgrading, pause,
  // sound, zoom and camera keys get through (no speed, early waves, selling or other advanced commands).
  const PLAY_KEYS = new Set(['1', '2', '3', '4', 'u', 'U', 'p', 'P', 'Escape', 'm', 'M', '+', '=', '-', '_', '0', 'f', 'F', 'Home', 'ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'a', 'A', 'd', 'D', 'w', 'W', 's', 'S', 'Shift', 'Control', 'Alt', 'Meta']);
  function onKey(e) {
    if (document.querySelector('.gp-pop')) return;
    if (O.view === 'play') { if (!PLAY_KEYS.has(e.key)) { e.stopImmediatePropagation(); if (e.key === ' ' || e.key === 'Tab') e.preventDefault(); } return; }
    e.stopImmediatePropagation();
    const k = e.key, lk = k.toLowerCase();
    if (O.view === 'ask' && O.cur && !O.cur.done) {
      const q = O.cur.q, n = txt(q, 'o').length, i = k >= '1' && k <= '9' ? +k - 1 : q.yn ? ('y'.includes(lk) ? 0 : 'n'.includes(lk) ? 1 : -1) : 'abc'.indexOf(lk);
      if (k.length === 1 && i >= 0 && i < n) { e.preventDefault(); answer(i); return; }
      if (k === 'Escape') { e.preventDefault(); O.cur = null; show('play'); }
      return;
    }
    if (k === 'Escape' && O.view === 'ask') { e.preventDefault(); O.cur = null; show('play'); }
  }

  // ---- Questions ----
  function pick() {
    const hold = new Set(O.recent); let c = BANK.filter(q => !hold.has(q.id));
    if (!c.length) { O.recent.length = 0; c = BANK; }
    const q = c[Math.floor(Math.random() * c.length)]; O.recent.push(q.id); if (O.recent.length > Math.floor(BANK.length * .75)) O.recent.shift();
    return q;
  }
  function ask(spec, run) {
    if (!BANK.length) return run();
    O.cur = { spec, run, q: pick(), done: false, ok: false, resp: null };
    sfx('uiHover', CAM.x, CAM.z, .9); show('ask'); return true;
  }
  function answer(i) {
    const c = O.cur; if (!c || c.done) return;
    c.done = true; c.resp = i; c.ok = i === c.q.a; O.run.asked++;
    if (c.ok) { O.run.right++; sfx('coin', CAM.x, CAM.z, .9, 1); } else { O.run.wrong++; sfx('uiDeny', CAM.x, CAM.z, .8); }
    render();
  }
  function finish() {
    const c = O.cur; O.cur = null; show('play'); if (!c || !c.ok) return;
    c.run();
    if (G.phase === 'play') { G.gold += RIGHT_GOLD; const at = c.spec.at || G.B.beacon; UI.floatText(at.x, (at.y || 0) + 2.4, at.z, '+' + RIGHT_GOLD, '#ffd75a', 0, 1); }
  }

  // ---- Runs ----
  function resetBoard() {
    const pop = document.querySelector('.gp-pop'); if (pop) pop.remove();
    freshBattle();
    for (const m of G.mons) if (!m.dead) removeMonster(m); G.mons.length = 0;
    G.gold = START_GOLD; UI.goldShown = G.gold; G.nextIn = FIRST_WAVE; G.speed = 1; G.paused = false;
    UI.closeMenu(); UI.setManual(true); camReset(); UI.titleT = 99; UI.tips.length = 0; UI.tip = null; UI.msg = null;
    WX_STATE.t = 999; WX_STATE.hz = 999; O.prevSpawn = false; O.pad = null; O.upT = 0;
  }
  function begin() { O.run = newRun(); O.cur = null; resetBoard(); show('play'); sfx('horn', CAM.x, CAM.z, .8); }
  function goStart() { O.cur = null; O.run = null; O.lang = HASH.lang === 'en' ? 'en' : 'zh'; QZ.setLang(O.lang); resetBoard(); show('start'); }
  function home() { PAGES.confirm(L('回到開始？', 'BACK TO START?'), L('這一局會結束。', 'This game will end.'), L('回到開始', 'Back to start'), L('繼續玩', 'Keep playing'), goStart); }
  function showResult(won) {
    const r = O.run; r.won = won && G.lives > 0; r.kills = G.slain; r.lives = Math.max(0, G.lives);
    r.stars = r.won ? (r.lives >= 15 ? 3 : 2) : 1;
    r.score = r.right * 100 + r.kills * 10 + (r.won ? 500 + r.lives * 20 : 0);
    r.newBest = r.score > best(); if (r.newBest) saveBest(r.score);
    UI.closeMenu(); O.resultAt = performance.now(); show('result'); sfx(r.won ? 'horn' : 'uiDeny', CAM.x, CAM.z, .9, 1);
  }

  // Real-time timers: the idle return and the result countdown (they run even when the battle is frozen).
  function timers() {
    if (!O.el || !O.view || O.view === 'start') { if (O.idleEl) O.idleEl.hidden = true; return; }
    const now = performance.now();
    if (O.view === 'result') {
      const left = Math.max(0, Math.ceil(RESULT_T - (now - O.resultAt) / 1000)), sp = O.el.querySelector('[data-count]'); if (sp) sp.textContent = left;
      O.idleEl.hidden = true; if (left <= 0) goStart(); return;
    }
    const idle = (now - O.lastIn) / 1000;
    if (idle >= IDLE) { O.idleEl.hidden = true; goStart(); return; }
    if (idle >= IDLE_WARN) { O.idleEl.hidden = false; O.idleEl.textContent = L('還在玩嗎？點一下繼續 · ', 'Still playing? Tap to carry on · ') + Math.ceil(IDLE - idle); }
    else O.idleEl.hidden = true;
  }

  // Called from step() (90-main.js) every game tick while the mode is on.
  function tick(dt) {
    if (!G.B) return;
    WX_STATE.t = 999; WX_STATE.hz = 999; RUN.draftDue = null; G.speed = 1;   // no weather changes, hazards or boons
    if (G.queue.length && G.queue.some(e => e.type === 'thief')) G.queue = G.queue.filter(e => e.type !== 'thief');
    if (G.bossWave) G.trickleN = 9;                                       // the boss comes without reinforcements
    if (G.pickups.length) matsReset();                                     // no material drops
    if (UI.tips.length) UI.tips.length = 0; UI.tip = null;
    if (O.prevSpawn && !G.spawning && !G.bossWave && G.phase === 'play') G.nextIn = GAP;
    O.prevSpawn = G.spawning;
    if (O.view === 'play' && O.run) {
      if (G.towers.length && !O.run.built) O.run.built = G.t;
      if (G.phase === 'clear' && G.phaseT > 1.8) showResult(true);
      else if (G.phase === 'defeat' && G.phaseT > 2.6) showResult(false);
    }
  }
  function wave(k) {
    const q = [], hp = WAVE_HP[k - 1] || 1; let t = 1;
    for (const [type, n, gap] of WAVES[k - 1] || WAVES[0]) { for (let i = 0; i < n; i++) { q.push({ t, type, hpMul: hp }); t += gap * rr(.85, 1.15); } t += 2.5; }
    if (k === 5) q.push({ t: 2.2, type: BOSS, hpMul: BOSS_HP });
    return q.sort((a, b) => a.t - b.t);
  }

  // ---- First-build prompts, drawn over the battle on the HUD canvas ----
  function prompts() {
    if (G.phase !== 'play' || G.paused || document.querySelector('.gp-pop')) return;
    const c = UI.ctx, s = UI.s, k = s + 1, pad = 5 * s, W = R.dw, top = Math.max((R.hudTop || 40) + 6 * s, UI.peekRect ? UI.peekRect.y + UI.peekRect.h + 6 * s : 0);
    const plate = (x, y, w, h, bd) => { c.fillStyle = bd; c.fillRect(x + s, y, w - 2 * s, h); c.fillRect(x, y + s, w, h - 2 * s); c.fillStyle = 'rgba(9,11,17,0.92)'; c.fillRect(x + 2 * s, y + s, w - 4 * s, h - 2 * s); c.fillRect(x + s, y + 2 * s, w - 2 * s, h - 4 * s); };
    const say = (str, x, y) => { let k = s + 1; while (k > 2 && PX.measure(str) * k + pad * 2 > W - 8 * s) k--; const w = PX.measure(str) * k + pad * 2, h = PX.LINE * k + pad * 2 - s, xx = clamp(Math.round(x - w / 2), 4 * s, W - w - 4 * s); plate(xx, Math.round(y), w, h, '#ffd75a'); PX.text(c, str, xx + w / 2, Math.round(y) + pad - s, k, '#ffe68a', { align: 'c' }); return h; };
    const arrow = (x, y) => { const u = 2 * s, bob = Math.round(Math.sin(G.t * 6) * 3 * s), tip = y - 3 * s + bob; for (const [col, o] of [['#0b0d14', s], ['#ffd75a', 0]]) { c.fillStyle = col; for (let r = 0; r < 5; r++) c.fillRect(Math.round(x - r * u - u / 2 - o), Math.round(tip - (r + 1) * u - o), (2 * r + 1) * u + 2 * o, u + 2 * o); c.fillRect(Math.round(x - u - o), Math.round(tip - 9 * u - o), 2 * u + 2 * o, 4 * u + 2 * o); } return tip - 9 * u; };
    const r = O.run; if (!r) return;
    if (!G.towers.length) {
      if (UI.menu && !UI.menu.tower) { say(L('選一座塔', 'Pick a tower'), W / 2, top); return; }
      if (QZ.blocking()) return;
      if (!O.pad || O.pad.tower) { const vis = G.B.pads.filter(p => { if (p.tower) return false; const q = UI.proj(p.x, p.y, p.z); return q.x > W * .2 && q.x < W * .8 && q.y > R.dh * .3 && q.y < R.dh * .75; }); O.pad = vis.sort((a, b) => a.s - b.s)[Math.floor(vis.length / 3)] || G.B.pads.find(p => !p.tower) || null; }
      if (!O.pad) return; const q = UI.proj(O.pad.x, O.pad.y + .6, O.pad.z), yTop = arrow(q.x, q.y);
      say(L('點發光的圓台', 'Tap a glowing pad'), q.x, yTop - PX.LINE * k - pad * 2 - 2 * s);
      return;
    }
    if (r.built && G.t - r.built < 4) { say(L('做得好！守住城堡！', 'Well done! Guard the castle!'), W / 2, top); return; }
    if (UI.menu) return;
    const up = !G.towers.some(t => t.lvl > 0) && G.k >= 2 && G.towers.find(t => t.alive && t.state === 'active' && t.lvl < MAXLV && G.gold >= tcost(t.kind, t.lvl + 1));
    if (up && O.upT < 12) { O.upT += R.frameDt || .016; const q = UI.proj(up.x, up.y + Math.min(3.6, towerTop(up)) + .3, up.z), yTop = arrow(q.x, q.y); say(L('點塔可以升級', 'Tap a tower to upgrade'), q.x, yTop - PX.LINE * k - pad * 2 - 2 * s); }
  }

  return {
    on, MAXLV, TOWERS, wave, tick, home,
    cover: () => on && (O.view === 'start' || O.view === 'result'),
    // For tests and the coordinator.
    _debug: O, start: () => begin(), toStart: () => goStart(), bank: () => BANK.length, cost: (k, l) => tcost(k, l), cover2: (p, r) => padCoverage(p, r),
  };
})();

// Open Day: tests reach the mode through window.__cwOpenDay (only when the mode is on).
if (OPENDAY.on) window.__cwOpenDay = OPENDAY;
