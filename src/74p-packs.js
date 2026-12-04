// Question packs: students pick which pack to practise before every run (normal, review, endless).
//  - tools/build.py embeds one pack (HKDSE ICT) as QBANK and a small manifest of every pack as QPACKS;
//    other packs are fetched from packs/<id>.json?v=<hash> on demand and kept in memory (and in the
//    browser's HTTP cache). docs/QUESTION-PACKS.md explains the pack format.
//  - QZ (74-quiz.js) asks from one bank at a time; QZ.packs.setBank() swaps it. Per-question stats are
//    keyed by id (unique across packs), so progress, missed questions and the review run are per pack;
//    the all-time right/answered counters, tower unlocks, warden, beacon and leaderboard stay shared.
//  - #pack=<id>&topics=T1,T2 preselects a pack (and its topics) for a teacher's lesson link.
//  - Open Day (#openday=1) never shows the picker.
// API for the lobby: PACKS.list(), PACKS.current(), PACKS.choose(id) -> Promise, PACKS.pickThen(fn, mode),
// PACKS.progress(id), PACKS.isOpen().
const PACKS = (() => {
  const MAN = (typeof QPACKS !== 'undefined' && Array.isArray(QPACKS.packs)) ? QPACKS.packs : [];
  const DEF = (typeof QPACKS !== 'undefined' && QPACKS.default) || (MAN[0] && MAN[0].id) || 'hkdse-ict';
  const OD = !!HASH.openday && HASH.openday !== '0';
  const byId = id => MAN.find(p => p.id === id);
  const cache = new Map(), inflight = new Map();
  if (typeof QBANK !== 'undefined' && QBANK.questions) cache.set(QBANK.pack || DEF, QBANK.questions);
  const st = { open: false, mode: 'normal', go: null, loading: null, err: null, tsel: null, note: null, last: null };
  let el = null;
  const P = () => QZ.packs, L = (a, b) => P().L(a, b), esc = s => P().esc(s);
  const nm = (m, k = 'name') => m ? L(m[k].zh, m[k].en) : '';
  const topicRows = m => (m.topics || []).map(t => t.slice(0, 5));

  // ---- Loading -----------------------------------------------------------------------------------
  const BAD_SVG = /<script|<foreignObject|<iframe|<image|<use\b|\bon[a-z]+\s*=|href\s*=|javascript:|url\s*\(|@import|<style/i;
  function clean(qs, m) {
    const codes = new Set((m.topics || []).map(t => t[0]));
    return (Array.isArray(qs) ? qs : []).filter(q => {
      if (!q || typeof q.id !== 'string' || !codes.has(q.t) || !q.zh || typeof q.zh.s !== 'string') return false;
      if (![1, 2, 3].includes(q.d)) q.d = 1;
      for (const o of [q, q.zh, q.en]) if (o && o.fig && (typeof o.fig !== 'string' || BAD_SVG.test(o.fig))) delete o.fig;
      if (q.k === 'm') return Array.isArray(q.zh.o) && q.zh.o.length >= 2 && Number.isInteger(q.a) && q.a >= 0 && q.a < q.zh.o.length;
      return q.k === 'f' && Array.isArray(q.a) && q.a.length > 0;
    });
  }
  function load(id) {
    const m = byId(id);
    if (!m) return Promise.reject(new Error('unknown pack'));
    if (cache.has(id)) return Promise.resolve(cache.get(id));
    if (inflight.has(id)) return inflight.get(id);
    const url = (m.file || 'packs/' + id + '.json') + (m.v ? '?v=' + m.v : '');
    const pr = fetch(url).then(r => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); }).then(j => {
      const qs = clean(j && j.questions, m); if (!qs.length) throw new Error('empty pack');
      cache.set(id, qs); return qs;
    }).finally(() => inflight.delete(id));
    inflight.set(id, pr); return pr;
  }

  // ---- Progress ----------------------------------------------------------------------------------
  // Live for packs in memory (written to S.psum), the saved summary for packs not loaded this session.
  function progress(id) {
    const m = byId(id), S = P().S, qs = id === P().id ? P().bank : cache.get(id);
    if (qs) {
      let right = 0, seen = 0, due = 0;
      for (const q of qs) { const s = S.stats[q.id]; if (!s) continue; seen++; if (s.c) right++; if (s.w) due++; }
      S.psum[id] = { right, seen, due };
      return { n: qs.length, right, seen, due };
    }
    const s = S.psum[id] || {};
    return { n: m ? m.count : 0, right: +s.right || 0, seen: +s.seen || 0, due: +s.due || 0 };
  }
  const dueElsewhere = () => MAN.reduce((a, m) => a + (m.id === P().id ? 0 : progress(m.id).due), 0);

  // ---- Choosing ----------------------------------------------------------------------------------
  function choose(id) {
    const m = byId(id); if (!m) return Promise.reject(new Error('unknown pack'));
    return load(id).then(qs => {
      if (P().id !== id) { progress(P().id); P().setBank(id, qs, topicRows(m)); }
      P().S.pack = id; P().save(); return m;
    });
  }
  function gate(mode, go) {
    if (OD || MAN.length < 2) return false;
    open(mode, go); return true;
  }
  const pickThen = (fn, mode = 'normal') => { if (!gate(mode, fn)) fn(); };
  const lastId = () => byId(P().S.pack) ? P().S.pack : P().id;

  // ---- The picker (game style: the lobby's pixel frames and pixel text) ---------------------------
  const px = (str, s = 2, col = '#ffd27a') => '<canvas class="gp-px" data-px="' + esc(str) + '" data-s="' + s + '" data-c="' + col + '" aria-label="' + esc(str) + '"></canvas>';
  const icon = (name, n = 2) => '<canvas class="gp-ic" data-icon="' + (PX.iconSize(name)[0] ? name : 'star') + '" data-s="' + n + '" aria-hidden="true"></canvas>';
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
  }
  function shareFrames() { const lob = document.getElementById('lobby'); if (!lob) return; const cs = getComputedStyle(lob); for (const v of ['--plate', '--plateHi', '--prim', '--primHi', '--btn', '--btnOn']) { const x = cs.getPropertyValue(v); if (x) document.documentElement.style.setProperty(v, x); } }
  const MODE = { normal: ['開始守城', 'Start defending'], review: ['錯題特訓', 'Review run'], endless: ['無盡試煉', 'Endless trial'] };

  function open(mode, go) {
    shareFrames();
    if (!el) {
      el = document.createElement('div'); el.id = 'cw-packs'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-modal', 'true'); document.body.appendChild(el);
      for (const ev of ['pointerdown', 'pointermove', 'pointerup', 'pointercancel', 'touchstart', 'touchmove', 'touchend', 'touchcancel', 'wheel', 'dblclick', 'contextmenu']) el.addEventListener(ev, e => e.stopPropagation(), { passive: true });
      el.addEventListener('click', onClick);
    }
    Object.assign(st, { open: true, mode, go, loading: null, err: null, tsel: null, last: lastId() });
    el.hidden = false; el.className = 'gp pk';
    const lob = document.getElementById('lobby'); if (lob) lob.style.visibility = 'hidden';
    render(true); sfx('uiClick', CAM.x, CAM.z, .8);
  }
  function close() {
    st.open = false; st.go = null; st.loading = null; st.err = null;
    if (el) { el.hidden = true; el.innerHTML = ''; }
    const lob = document.getElementById('lobby'); if (lob) lob.style.visibility = '';
  }
  function back() { close(); QZ.refreshLobby(); const b = document.querySelector('#lobby [data-act=play]'); if (b) try { b.focus({ preventScroll: true }); } catch (e) {} }

  function card(m) {
    const pr = progress(m.id), last = m.id === st.last, rev = st.mode === 'review', dis = rev && !pr.due, busy = st.loading === m.id;
    const S = P().S, codes = m.topics.map(t => t[0]), cur = m.id === P().id ? S.topics : (S.ptopics[m.id] || codes).filter(t => codes.includes(t));
    const nT = cur.length || codes.length, col = /^#[0-9a-f]{3,6}$/i.test(m.colour || '') ? m.colour : '#ffb04a';
    let h = '<div class="pk-card' + (last ? ' last' : '') + (dis ? ' dis' : '') + (busy ? ' busy' : '') + '" style="--pc:' + col + '">';
    h += '<button type="button" class="pk-go" data-a="go" data-id="' + esc(m.id) + '"' + (dis || st.loading ? ' disabled' : '') + (last && !dis ? ' autofocus' : '') + '>';
    h += '<span class="pk-ic">' + icon(m.icon, 3) + '</span><span class="pk-main">' + px(nm(m), 2, last ? '#ffe2a0' : '#e8dcc4');
    h += '<small>' + esc([nm(m, 'subject'), m.level, L(m.count + ' 題', m.count + ' questions')].filter(Boolean).join(' · ')) + '</small>';
    if (nm(m, 'desc')) h += '<em>' + esc(nm(m, 'desc')) + '</em>';
    h += '<span class="gp-bar' + (pr.right && pr.right >= pr.n ? ' ok' : '') + '"><i style="width:' + Math.round(Math.min(1, pr.right / Math.max(1, pr.n)) * 100) + '%"></i></span>';
    h += '<small>' + esc(L('已答對 ' + pr.right + ' / ' + pr.n + ' 題', pr.right + ' of ' + pr.n + ' answered right')) + (pr.due ? ' · <b class="pk-due">' + esc(L('錯題 ' + pr.due, pr.due + ' to review')) + '</b>' : '') + '</small></span>';
    h += '<span class="pk-tags">' + (last ? '<i class="pk-last">' + esc(L('上次', 'Last used')) + '</i>' : '') + (m.sample ? '<i>' + esc(L('示範', 'Sample')) + '</i>' : '') + (busy ? '<i class="pk-load">' + esc(L('載入中…', 'Loading…')) + '</i>' : '') + '</span>';
    if (!dis) h += '<span class="pk-play" aria-hidden="true">▶ ' + esc(L('出發', 'Go')) + '</span>';
    h += '</button>';
    if (codes.length > 1) {
      const openT = st.tsel === m.id;
      h += '<button type="button" class="gp-btn pk-tbtn' + (openT ? ' on' : '') + '" data-a="topics" data-id="' + esc(m.id) + '" aria-expanded="' + openT + '">' + esc(L('課題 ' + nT + '/' + codes.length, 'Topics ' + nT + '/' + codes.length)) + '</button>';
      if (openT) h += '<div class="pk-topics">' + m.topics.map(t => '<button type="button" class="gp-btn' + (cur.includes(t[0]) ? ' on' : '') + '" data-a="tt" data-id="' + esc(m.id) + '" data-t="' + esc(t[0]) + '" aria-pressed="' + cur.includes(t[0]) + '">' + (L(t[1], t[3]) !== L(t[2], t[4]) ? '<b>' + esc(L(t[1], t[3])) + '</b> ' : '') + esc(L(t[2], t[4])) + ' <small>' + t[5] + '</small></button>').join('') + '</div>';
    }
    return h + '</div>';
  }
  function render(first) {
    if (!el || !st.open) return;
    const focusSel = !first && document.activeElement && el.contains(document.activeElement) ? focusKey(document.activeElement) : null;
    let h = '<div class="gp-shade"></div><header class="gp-top"><button type="button" class="gp-btn gp-back" data-a="back">◀ ' + esc(L('返回', 'Back')) + '</button>' + px(L('選擇題包', 'Choose a question pack'), 3) + '<span class="pk-mode">' + px(L(MODE[st.mode][0], MODE[st.mode][1]), 2, '#ffe68a') + '</span></header>';
    h += '<section class="pk-panel">';
    if (st.note) h += '<p class="pk-note" role="status">' + esc(st.note) + '</p>';
    if (st.err) {
      const m = byId(st.err);
      h += '<div class="pk-err" role="alert">' + icon('skull', 3) + '<div><b>' + esc(L('未能載入題包「' + nm(m) + '」', 'Could not load "' + nm(m) + '"')) + '</b><small>' + esc(L('可能是網絡中斷，或者遊戲是直接由檔案開啟的。可以再試一次，或者先玩內置的 ' + nm(byId(DEF)) + '。', 'The network may be down, or the game was opened straight from a file. Try again, or play the built-in ' + nm(byId(DEF)) + ' pack.')) + '</small>';
      h += '<span class="pk-row"><button type="button" class="gp-btn" data-a="go" data-id="' + esc(st.err) + '">' + esc(L('再試一次', 'Try again')) + '</button><button type="button" class="gp-prim" data-a="go" data-id="' + esc(DEF) + '" autofocus>' + esc(L('改玩 ' + nm(byId(DEF)), 'Play ' + nm(byId(DEF)))) + '</button></span></div></div>';
    }
    h += '<p class="gp-note pk-hint">' + esc(st.mode === 'review' ? L('錯題特訓只出所選題包中答錯過的題目。', 'A review run asks the missed questions of the pack you choose.') : L('點選題包即可出發。題包進度分開記錄；守城者等級、塔和排行榜各題包共用。', 'Tap a pack to set off. Each pack keeps its own progress; your warden level, towers and leaderboard are shared.')) + '</p>';
    h += '<div class="pk-list">' + MAN.map(card).join('') + '</div></section>';
    el.innerHTML = h; paint(el); place();
    const f = (focusSel && el.querySelector(focusSel)) || el.querySelector('[autofocus]:not([disabled])') || el.querySelector('.pk-go:not([disabled])') || el.querySelector('.gp-back');
    if (f) try { f.focus({ preventScroll: true }); } catch (e) {}
  }
  // The panel starts under the header, whose height depends on how the title wraps.
  function place() { const hd = el && el.querySelector('.gp-top'), pn = el && el.querySelector('.pk-panel'); if (hd && pn) pn.style.setProperty('--top', Math.round(hd.getBoundingClientRect().bottom + 8) + 'px'); }
  window.addEventListener('resize', () => { if (st.open) place(); });
  const focusKey = b => b.dataset.a ? '[data-a="' + b.dataset.a + '"]' + (b.dataset.id ? '[data-id="' + b.dataset.id + '"]' : '') + (b.dataset.t ? '[data-t="' + b.dataset.t + '"]' : '') : null;

  function go(id) {
    if (st.loading) return;
    const cont = st.go;
    if (!cache.has(id)) { st.loading = id; st.err = null; render(); }
    choose(id).then(() => {
      if (!st.open || st.go !== cont) return;
      st.note = null; close(); sfx('uiClick', CAM.x, CAM.z, .6); if (cont) cont();
    }, () => {
      if (!st.open) return;
      st.loading = null; st.err = id; render(); sfx('uiDeny', CAM.x, CAM.z, .6);
    });
  }
  function toggleTopic(id, t) {
    const m = byId(id), S = P().S, codes = m.topics.map(x => x[0]), isCur = id === P().id;
    const set = new Set(isCur ? S.topics : (S.ptopics[id] || codes).filter(x => codes.includes(x)));
    if (set.has(t)) { if (set.size === 1) { sfx('uiDeny', CAM.x, CAM.z, .5); return; } set.delete(t); } else set.add(t);
    const list = codes.filter(x => set.has(x));
    if (isCur) S.topics = list; else S.ptopics[id] = list;
    P().save(); sfx('uiClick', CAM.x, CAM.z, .5); render();
  }
  function onClick(e) {
    const b = e.target.closest('[data-a]'); if (!b || b.disabled) return;
    const a = b.dataset.a;
    if (a === 'back') back();
    else if (a === 'go') go(b.dataset.id);
    else if (a === 'topics') { st.tsel = st.tsel === b.dataset.id ? null : b.dataset.id; sfx('uiClick', CAM.x, CAM.z, .5); render(); }
    else if (a === 'tt') toggleTopic(b.dataset.id, b.dataset.t);
  }
  // Registered before QZ.init's key handler, so the lobby's keys stay off while the picker is open.
  window.addEventListener('keydown', e => {
    if (!st.open) return;
    e.stopImmediatePropagation();
    if (e.key === 'Escape') { e.preventDefault(); back(); }
    else if (e.key === 'ArrowDown' || e.key === 'ArrowUp' || e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
      const list = [...el.querySelectorAll('.pk-go:not([disabled]),.pk-err button')], i = list.indexOf(document.activeElement);
      const n = list[(i + (e.key === 'ArrowDown' || e.key === 'ArrowRight' ? 1 : -1) + list.length) % list.length] || list[0];
      if (n) { e.preventDefault(); n.focus(); }
    }
  }, true);

  // ---- Start-up: last-used pack and teacher links ------------------------------------------------
  function toast(msg) {
    const t = document.createElement('div'); t.className = 'pk-toast'; t.setAttribute('role', 'status'); t.textContent = msg; document.body.appendChild(t);
    setTimeout(() => t.classList.add('out'), 6500); setTimeout(() => t.remove(), 7200);
  }
  function setup() {
    if (OD || !MAN.length) return;
    const S = P().S;
    let want = byId(S.pack) ? S.pack : P().id;
    if (HASH.pack) {
      const m = byId(String(HASH.pack).toLowerCase());
      if (m) {
        want = m.id; S.pack = m.id;
        if (HASH.topics) {
          const codes = m.topics.map(t => t[0]), ask = String(HASH.topics).split(/[,+ ]/).map(x => x.trim().toUpperCase()).filter(Boolean);
          const ok = codes.filter(c => ask.includes(c.toUpperCase()));
          if (ok.length) { if (m.id === P().id) S.topics = ok; else S.ptopics[m.id] = ok; }
        }
        P().save();
      } else {
        st.note = L('連結中的題包「' + HASH.pack + '」不存在，已改用 ' + nm(byId(DEF)) + '。', 'The link asks for a question pack "' + HASH.pack + '" that does not exist, so ' + nm(byId(DEF)) + ' is used instead.');
        want = DEF; S.pack = DEF; toast(st.note);
      }
    }
    // Load the last-used (or linked) pack in the background, so the lobby's topics and counts show it.
    if (want !== P().id) load(want).then(qs => { if (!QZ.on && !st.open && P().id !== want) { progress(P().id); P().setBank(want, qs, topicRows(byId(want))); QZ.refreshLobby(); } }, () => {});
  }
  const qi = QZ.init; QZ.init = function () { qi.apply(this, arguments); setup(); };

  // ---- Shown on the question card and the run summary --------------------------------------------
  function chip() {
    if (MAN.length < 2) return '';
    const m = byId(P().id); if (!m) return '';
    return '<span class="qz-chip pk-chip" style="--pc:' + (/^#[0-9a-f]{3,6}$/i.test(m.colour || '') ? m.colour : '#ffb04a') + '">' + esc(nm(m, 'short') || nm(m)) + '</span>';
  }
  function summaryLine() {
    if (MAN.length < 2) return '';
    const m = byId(P().id); if (!m) return '';
    const pr = progress(m.id);
    return '<p class="qz-stat pk-sum">' + esc(L('題包：' + nm(m) + ' · 這個題包已答對 ' + pr.right + ' / ' + pr.n + ' 題', 'Pack: ' + nm(m) + ' · ' + pr.right + ' of ' + pr.n + ' answered right in this pack')) + '</p>';
  }

  return {
    list: () => MAN.map(m => Object.assign({}, m, { loaded: cache.has(m.id), progress: progress(m.id) })),
    current: () => byId(P().id) || null, get default() { return DEF; },
    choose, pickThen, gate, progress, dueElsewhere, chip, summaryLine, load,
    isOpen: () => st.open, close: back,
  };
})();
// Tests reach the picker through window.__cwPacks (like window.__cw in 90-main.js).
if (typeof window !== 'undefined') window.__cwPacks = PACKS;
