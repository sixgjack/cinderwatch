
// Lobby pages, drawn in the game's own style: pixel plates and buttons (the lobby's 9-slice frames),
// pixel-font headings, and a real 3D scene on the left:
//  - 目標 Goals: warden level and its reward track, daily quests, login streak;
//  - 山神祈願 Lucky draw: the mountain god's shrine and the draw ceremony, cards turned one by one;
//  - 工坊 Workshop: the forge, with the real tower model rebuilt as its upgrades add up;
//  - 烽火育成 Beacon: the castle on the battlefield, its element, artifacts and skills;
//  - 地圖一覽 All maps (dev).
const PAGES = (() => {
  let el = null, cur = null;
  const L = (a, b) => QZ.L(a, b), esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const STAGE_OF = { draw: 'shrine', workshop: 'forge', beacon: 'keep' };
  const TITLE = { goals: ['目標', 'Goals'], draw: ['山神祈願', "Mountain God's Blessing"], workshop: ['工坊', 'Workshop'], beacon: ['烽火育成', 'Grow the beacon'], maps: ['地圖一覽', 'All maps'] };
  // The lobby's pixel frames, shared with every overlay.
  function shareFrames() { const lob = document.getElementById('lobby'); if (!lob) return; const cs = getComputedStyle(lob); for (const v of ['--plate', '--plateHi', '--prim', '--primHi', '--btn', '--btnOn']) { const x = cs.getPropertyValue(v); if (x) document.documentElement.style.setProperty(v, x); } }
  // Pixel text and icons are canvases, painted after each render.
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
  }
  const chip = (ic, n, cls = '') => '<span class="gp-chip' + cls + '">' + icon(ic, 2) + '<b>' + n + '</b></span>';
  const chips = () => '<div class="gp-chips">' + '<span class="gp-chip gp-lv">' + px('LV ' + META.D.wlv, 2, '#ffe68a') + '</span>' + chip('star', META.D.charms) + chip('flame', BEACON.ember()) + MAT_KEYS.map(k => chip(MATS[k].icon, G.mats[k] || 0)).join('') + '</div>';
  const costChips = n => Object.keys(n).map(k => chip(k === 'embers' ? 'flame' : k === 'charms' ? 'star' : MATS[k].icon, '×' + n[k], k === 'embers' || k === 'charms' ? '' : (G.mats[k] || 0) >= n[k] ? '' : ' no')).join('');
  const pips = (n, max) => '<span class="gp-pips">' + '<i class="on"></i>'.repeat(n) + '<i></i>'.repeat(Math.max(0, max - n)) + '</span>';
  const bar = (f, cls = '') => '<span class="gp-bar' + cls + '"><i style="width:' + Math.round(sat(f) * 100) + '%"></i></span>';

  function open(name) {
    shareFrames();
    if (!el) {
      el = document.createElement('div'); el.id = 'cw-page'; document.body.appendChild(el);
      for (const ev of ['pointerdown', 'pointermove', 'pointerup', 'touchstart', 'touchmove', 'touchend', 'wheel', 'dblclick', 'contextmenu']) el.addEventListener(ev, e => e.stopPropagation(), { passive: true });
      el.addEventListener('click', onClick); el.addEventListener('keydown', e => { if (e.key === 'Escape') { e.preventDefault(); close(); } e.stopPropagation(); });
    }
    cur = name; el.hidden = false; el.className = 'gp gp-' + name + (STAGE_OF[name] ? ' gp-stage' : '');
    if (STAGE_OF[name]) stageOpen(STAGE_OF[name]); else stageClose();
    const lob = document.getElementById('lobby'); if (lob) lob.style.visibility = 'hidden';
    if (name === 'workshop') { shop.sel = shop.sel && wkKinds().includes(shop.sel) ? shop.sel : META.D.owned[0]; stageShowTower(shop.sel); }
    render(); sfx('uiClick', CAM.x, CAM.z, .8);
  }
  function close() { if (!el) return; el.hidden = true; cur = null; draw.results = null; stageClose(); const lob = document.getElementById('lobby'); if (lob) lob.style.visibility = ''; QZ.refreshLobby(); }
  function render() {
    if (cur === 'workshop') return shopRender();
    let h = '<div class="gp-shade"></div>';
    if (cur === 'draw') h += '<div class="gp-tap" data-a="tap"></div>';
    h += '<header class="gp-top"><button type="button" class="gp-btn gp-back" data-a="close">◀ ' + esc(L('返回', 'Back')) + '</button>' + px(L(TITLE[cur][0], TITLE[cur][1]), 3) + chips() + '</header>';
    h += cur === 'draw' ? drawHTML() : '<section class="gp-panel">' + (cur === 'goals' ? goalsHTML() : cur === 'workshop' ? shopHTML() : cur === 'beacon' ? beaconHTML2() : mapsHTML()) + '</section>';
    el.innerHTML = h; paint(el);
    if (cur === 'draw' && draw.results) paintCards();
    if (cur === 'maps') for (const cv of el.querySelectorAll('canvas[data-land]')) QZ.landScene(cv, cv.dataset.land);
    const b = el.querySelector('.gp-back'); if (b) b.focus({ preventScroll: true });
  }

  // ---- 目標 ----
  function rewardChips(r) { const out = []; if (r.charms) out.push(chip('star', '×' + r.charms)); if (r.embers) out.push(chip('flame', '×' + r.embers)); for (const k of MAT_KEYS) if (r[k]) out.push(chip(MATS[k].icon, '×' + r[k])); return out.join(''); }
  function goalsHTML() {
    const D = META.D, lv = D.wlv, need = WARDEN.need(lv);
    let h = '<div class="gp-sec">' + px(L('守城者等級', 'Warden level'), 2) + '<div class="gp-lvl">' + px('LV ' + lv, 5, '#ffe68a') + '<div class="gp-lvx">' + bar(D.wxp / need, ' big') + '<small>' + D.wxp + ' / ' + need + ' XP</small></div></div>';
    h += '<p class="gp-note">' + esc(L('答對、過波、打首領、過層、完成任務、強化和成就都會加經驗。每升一級都有獎勵。', 'Right answers, waves, bosses, floors, quests, upgrades and achievements all give XP. Every level pays out.')) + '</p><div class="gp-track">';
    for (let l = lv + 1; l <= lv + 5; l++) h += '<div class="gp-tk' + (l === lv + 1 ? ' next' : '') + (l % 5 === 0 ? ' big' : '') + '">' + px('LV' + l, 2, l % 5 === 0 ? '#ffe68a' : '#d8cdb6') + '<div>' + rewardChips(WARDEN.reward(l)) + '</div></div>';
    h += '</div></div><div class="gp-sec">' + px(L('每日任務', 'Daily quests'), 2);
    const Q = QUEST.roll(), done = Q.list.filter(q => q.claimed).length;
    Q.list.forEach((q, i) => { const can = !q.claimed && q.n >= q.goal; h += '<div class="gp-row' + (can ? ' hot' : q.claimed ? ' done' : '') + '"><div class="gp-grow"><b>' + esc(QUEST.text(q)) + '</b>' + bar(q.n / q.goal, can || q.claimed ? ' ok' : '') + '<small>' + q.n + ' / ' + q.goal + ' · +' + XP.quest + ' XP</small></div><div class="gp-rw">' + rewardChips(QUEST.reward(q)) + '</div><button type="button" class="' + (can ? 'gp-prim' : 'gp-btn') + '" data-a="claim" data-i="' + i + '"' + (can ? '' : ' disabled') + '>' + esc(q.claimed ? L('已領', 'Done') : L('領取', 'Claim')) + '</button></div>'; });
    h += '<div class="gp-row' + (Q.bonus ? ' done' : '') + '"><div class="gp-grow"><b>' + esc(L('完成全部 3 個任務', 'Finish all 3')) + '</b>' + bar(done / 3, Q.bonus ? ' ok' : '') + '<small>' + done + ' / 3</small></div><div class="gp-rw">' + rewardChips({ charms: 2 }) + '</div></div></div>';
    h += '<div class="gp-sec">' + px(L('連續登入', 'Login streak'), 2) + '<div class="gp-streak">' + [1, 2, 3, 4, 5, 6, 7].map(d => '<span class="' + (d <= (D.streak || 1) ? 'on' : '') + '">' + px('' + d, 2, d <= (D.streak || 1) ? '#2a1408' : '#a79e8a') + '<small>' + (d === 3 || d === 7 ? '+' + (d === 7 ? 3 : 2) : '+1') + '</small></span>').join('') + '</div></div>';
    return h;
  }

  // ---- 山神祈願 (lucky draw) ----
  const draw = { results: null, flipped: [], busy: false };
  function drawHTML() {
    const D = META.D, n = D.charms;
    let h = '<div class="gp-draw">';
    if (draw.results) {
      h += '<div class="gp-cards">' + draw.results.map((r, i) => '<button type="button" class="gp-card r-' + r.rar + (draw.flipped[i] ? ' flip' : '') + '" data-a="flip" data-i="' + i + '" style="--d:' + (i * .12) + 's;--c:' + RAR_COL[r.rar] + '"><canvas class="back" width="84" height="108"></canvas><canvas class="front" width="84" height="108"></canvas></button>').join('') + '</div>';
      const all = draw.flipped.every(Boolean), newT = draw.results.find(r => r.type === 'tower' && r.isNew && draw.flipped[draw.results.indexOf(r)]);
      h += '<div class="gp-bottom">' + (all ? (newT ? '<button type="button" class="gp-prim" data-a="goshop" data-k="' + newT.kind + '">' + esc(L('到工坊看新塔', 'See the new tower')) + '</button>' : '') + '<button type="button" class="gp-btn" data-a="done">' + esc(L('完成', 'Done')) + '</button>' : '<button type="button" class="gp-prim" data-a="flipall">' + esc(L('全部翻開', 'Turn them all')) + '</button>') + '</div>';
    } else if (!draw.busy) {
      h += '<div class="gp-tip">' + px(n ? L('點擊山神', 'TAP THE MOUNTAIN GOD') : L('祈願符不足', 'NO CHARMS LEFT'), 3, n ? '#ffe2c0' : '#a79e8a') + '</div>';
      h += '<div class="gp-pity"><span>' + esc(L('保底', 'Pity')) + '</span><i><b style="width:' + Math.round(sat(D.pity / 10) * 100) + '%"></b></i><small>' + esc(L('再 ' + (10 - D.pity) + ' 次必出 SR', 'SR within ' + (10 - D.pity))) + '</small></div>';
      h += '<div class="gp-bottom"><span class="gp-charms">' + icon('star', 2) + '<b>' + n + '</b></span><button type="button" class="gp-prim" data-a="draw1"' + (n >= 1 ? '' : ' disabled') + '>' + esc(L('祈願 ×1', 'Draw ×1')) + '</button><button type="button" class="gp-prim gp-prim5" data-a="draw5"' + (n >= 5 ? '' : ' disabled') + '>' + esc(L('祈願 ×5', 'Draw ×5')) + '</button>';
      h += '<p class="gp-note">' + esc(L('祈願符：首領、每 20 題、成就、任務、升級、每日登入', 'Charms: bosses, every 20 answers, achievements, quests, level-ups, daily login')) + '</p></div>';
    }
    return h + '</div>';
  }
  function cardFace(r) {
    if (r.type === 'tower') return [TOWER[r.kind].icon, QZ.tname(r.kind), r.isNew ? L('新塔！', 'NEW TOWER') : r.star ? L('星級 +1', 'STAR +1') : L('+1 魔晶', '+1 CRYSTAL')];
    if (r.type === 'art') { const A = ARTS[r.art]; return [A[1], L(A[2], A[3]), r.isNew ? L('新神器！', 'NEW ARTIFACT') : L('+2 精鐵', '+2 ORE')]; }
    if (r.type === 'mat') return [MATS[r.mat].icon, L(MATS[r.mat].zh, MATS[r.mat].en), 'x' + r.n];
    return ['flame', L('烽火精華', 'Embers'), 'x30'];
  }
  function paintCards() {
    el.querySelectorAll('.gp-card').forEach(b => {
      const r = draw.results[+b.dataset.i], col = RAR_COL[r.rar];
      const frame = c => { const W = 84, H = 108; c.imageSmoothingEnabled = false; c.fillStyle = '#05060a'; c.fillRect(0, 0, W, H); c.fillStyle = col; c.fillRect(1, 1, W - 2, H - 2); c.fillStyle = '#0e1018'; c.fillRect(3, 3, W - 6, H - 6); c.fillStyle = col; for (const [x, y] of [[3, 3], [W - 5, 3], [3, H - 5], [W - 5, H - 5]]) c.fillRect(x, y, 2, 2); };
      { const c = b.querySelector('.back').getContext('2d'); frame(c); c.fillStyle = '#1a1424'; c.fillRect(6, 6, 72, 96); for (let y = 8; y < 100; y += 6) for (let x = 8 + (y % 12 ? 3 : 0); x < 76; x += 6) { c.fillStyle = col + '33'; c.fillRect(x, y, 2, 2); } const g = c.createRadialGradient(42, 52, 2, 42, 52, 30); g.addColorStop(0, col + 'aa'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(6, 6, 72, 96); const [iw, ih] = PX.iconSize('star'); PX.icon(c, 'star', 42 - iw, 52 - ih, 2); }
      { const c = b.querySelector('.front').getContext('2d'), [ic, name, tag] = cardFace(r); frame(c); c.fillStyle = '#1a1c28'; c.fillRect(3, 3, 78, 12); PX.text(c, r.rar, 6, 5, 1, col); const g = c.createRadialGradient(42, 44, 2, 42, 44, 32); g.addColorStop(0, col + '66'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(6, 16, 72, 60); const [iw, ih] = PX.iconSize(ic); PX.icon(c, ic, Math.round(42 - iw * 1.5), Math.round(44 - ih * 1.5), 3); PX.text(c, name, 42, 78, 1, '#ffffff', { align: 'c', outline: '#05060a' }); PX.text(c, tag, 42, 92, 1, col, { align: 'c', outline: '#05060a' }); }
    });
  }
  function doDraw(n) {
    if (draw.busy || META.D.charms < n) { sfx('uiDeny', CAM.x, CAM.z, .6); return; }
    draw.busy = true; draw.results = null; render();
    const out = []; for (let i = 0; i < n; i++) { const r = drawOnce(); if (r) out.push(r); }
    const best = out.some(r => r.rar === 'SSR') ? 'SSR' : out.some(r => r.rar === 'SR') ? 'SR' : 'R', hx = RAR_COL[best], col = [1, 3, 5].map(i => parseInt(hx.slice(i, i + 2), 16) / 255 * 2.6);
    buzzPage([80, 40, 140]);
    shrineCeremony(best, col, () => {
      const f = document.createElement('div'); f.className = 'gp-flash' + (best === 'SSR' ? ' ssr' : ''); f.style.setProperty('--c', hx); el.appendChild(f); setTimeout(() => f.remove(), 1400);
      setTimeout(() => { draw.busy = false; draw.results = out; draw.flipped = out.map(() => false); render(); }, 450);
    });
  }
  function flip(i) {
    if (!draw.results || draw.flipped[i]) return; draw.flipped[i] = true;
    const r = draw.results[i], b = el.querySelector('.gp-card[data-i="' + i + '"]'); if (b) b.classList.add('flip');
    sfx(r.rar === 'SSR' ? 'horn' : r.rar === 'SR' ? 'charge' : 'coin', CAM.x, CAM.z, 1, r.rar === 'SSR' ? 1 : .8);
    if (r.rar === 'SSR' || r.rar === 'SR') { const hx = RAR_COL[r.rar], col = [1, 3, 5].map(j => parseInt(hx.slice(j, j + 2), 16) / 255 * 2.6); shrineCelebrate(col, r.rar === 'SSR'); buzzPage(r.rar === 'SSR' ? [60, 30, 60, 30, 120] : [40]); }
    if (draw.flipped.every(Boolean)) setTimeout(() => { if (cur === 'draw') { render(); el.querySelectorAll('.gp-card').forEach(c => c.classList.add('flip', 'still')); } }, 650);
  }
  const buzzPage = p => { try { navigator.vibrate && navigator.vibrate(p); } catch (e) {} };

  // ---- 工坊 ----
  // "Forge bench with work orders": a stone top bar, a wooden weapon rack of every tower, the real 3D tower
  // in the open window (.wk-hole: the forge camera frames the tower inside it, 89t-stage.js), a hanging
  // name plaque, the six-look ladder, and one parchment work order per upgrade. Every word is pixel text.
  const shop = { sel: null, nar: false };
  const drawRar = k => Object.keys(DRAW_T).find(r => DRAW_T[r].includes(k));
  // The rack: towers that can be owned (the ones a save has, plus the ones the draw can give).
  const wkKinds = () => ALL_KINDS.filter(k => TOWER[k] && PERK_OWN[k] && (META.D.owned.includes(k) || drawRar(k)));
  const SEG = /[⺀-￿][、，：；。）」！？]*\s*|[^\s⺀-￿]+\s*/g;
  const wt = (str, s = 2, col = '#efe4cd', sh = '#05060a', hide, cls = '', css = '') => '<canvas class="wk-t' + cls + '"' + css + ' data-px="' + esc(str) + '" data-s="' + s + '" data-c="' + col + '" data-h="' + sh + '"' + (hide ? ' aria-hidden="true"' : ' role="img" aria-label="' + esc(String(str).trim()) + '"') + '></canvas>';
  // Pixel text that wraps: one canvas per word (or per Chinese character, punctuation kept with it).
  const ww = (str, s = 2, col = '#efe4cd', sh = '#05060a', cls = '') => '<span class="wk-w' + cls + '" role="img" aria-label="' + esc(str) + '">' + (String(str).match(SEG) || []).map(t => wt(t, s, col, sh, true, '', ' style="margin-right:-' + s + 'px"')).join('') + '</span>';
  const wi = (name, n = 2, sil = '', cls = '') => '<canvas class="wk-i' + cls + '" data-icon="' + name + '" data-s="' + n + '"' + (sil ? ' data-sil="' + sil + '"' : '') + ' aria-hidden="true"></canvas>';
  const wf = (k, f, st) => '<canvas class="wk-f" data-icon="' + TOWER[k].icon + '" data-f="' + f + '" data-st="' + st + '" aria-hidden="true"></canvas>';
  function wkPaint(root) {
    const dpr = Math.max(1, Math.round(devicePixelRatio || 1));
    for (const cv of root.querySelectorAll('canvas.wk-t')) {
      const s = +cv.dataset.s, k = s * dpr, str = cv.dataset.px, w = PX.measure(str) + 2, h = PX.LINE + 2;
      cv.width = w * k; cv.height = h * k; cv.style.width = w * s + 'px'; cv.style.height = h * s + 'px';
      const c = cv.getContext('2d'); c.imageSmoothingEnabled = false; PX.text(c, str, 0, 0, k, cv.dataset.c, cv.dataset.h ? { shadow: cv.dataset.h } : undefined);
    }
    for (const cv of root.querySelectorAll('canvas.wk-i')) {
      const n = +cv.dataset.s, [iw, ih] = PX.iconSize(cv.dataset.icon), k = n * dpr;
      cv.width = iw * k; cv.height = ih * k; cv.style.width = iw * n + 'px'; cv.style.height = ih * n + 'px';
      const c = cv.getContext('2d'); c.imageSmoothingEnabled = false; PX.icon(c, cv.dataset.icon, 0, 0, k);
      if (cv.dataset.sil) { c.globalCompositeOperation = 'source-in'; c.fillStyle = cv.dataset.sil; c.fillRect(0, 0, cv.width, cv.height); }
    }
    // One of the six looks: the tower's icon on a plinth that grows, with more trim at each look.
    for (const cv of root.querySelectorAll('canvas.wk-f')) {
      const f = +cv.dataset.f, st = cv.dataset.st, [iw, ih] = PX.iconSize(cv.dataset.icon), W = Math.max(17, iw + 4), H = Math.max(20, ih + 7), n = 2, k = n * dpr;
      cv.width = W * k; cv.height = H * k; cv.style.width = W * n + 'px'; cv.style.height = H * n + 'px';
      const c = cv.getContext('2d'), r = (x, y, w, h, col) => { c.fillStyle = col; c.fillRect(x * k, y * k, w * k, h * k); }; c.imageSmoothingEnabled = false;
      const ph = 1 + ((f + 1) >> 1), x0 = Math.round((W - iw) / 2), y0 = H - ph - ih, cx = Math.floor(W / 2);
      r(1, H - ph, W - 2, ph, '#5b6472'); r(1, H - ph, W - 2, 1, '#9aa3b0'); r(W - 4, H - ph, 3, ph, '#353b49');
      PX.icon(c, cv.dataset.icon, x0 * k, y0 * k, k);
      if (f >= 2) r(cx, y0 - 1, 1, 1, '#ffe2a0');
      if (f >= 3) { r(x0 + 1, H - ph - 2, 1, 2, '#e8b04a'); r(x0 + iw - 2, H - ph - 2, 1, 2, '#e8b04a'); }
      if (f >= 4) { r(cx - 1, y0 - 3, 3, 1, '#ff8a3c'); r(cx, y0 - 4, 1, 1, '#ffe2a0'); }
      if (f >= 5) { r(0, y0 + 4, 1, 3, '#ff8a3c'); r(W - 1, y0 + 4, 1, 3, '#ff8a3c'); }
      if (st === 'fut') { c.globalCompositeOperation = 'source-in'; c.fillStyle = '#262230'; c.fillRect(0, 0, cv.width, cv.height); }
    }
  }
  // What an upgrade gives at level l, from the numbers the battle uses: power and reach are metaMods'
  // +5% damage and +3% range a level (89p-meta.js); the tower's own perk is PERK_OWN's apply function.
  function perkFx(k, i, l) {
    if (i === 0) return [L('傷害', 'Damage'), '+' + 5 * l + '%'];
    if (i === 1) return [L('射程', 'Range'), '+' + 3 * l + '%'];
    const o = PERK_OWN[k], en = o[3].replace(/\+[\d.]+(%| s)?\s*/, '').replace(/\s*(a level|at levels.*)$/, '').trim(), lab = L(o[2].split(' +')[0], en[0].toUpperCase() + en.slice(1)), pc = o[2].match(/\+([\d.]+)%/);
    if (pc) return [lab, '+' + Math.round(+pc[1] * l) + '%'];
    const b = BASE_T[k], at = n => { const d = {}; for (const s in b) d[s] = b[s].slice(); o[4](d, n); return d; }, top = at(PERK_MAX), s = Object.keys(b).find(s => top[s][0] !== b[s][0]) || Object.keys(b)[0];
    const v = +(at(l)[s][0] - b[s][0]).toFixed(2);
    return [lab, '+' + v + (o[2].includes('秒') ? L(' 秒', ' s') : '')];
  }
  // Where each material drops (matDrops in 89m-materials.js): heavy monsters 10% ore; elites 8% crystal,
  // 7% ore; every boss a core and a crystal, and ore half the time; the endless trial doubles non-boss drops.
  const FARM = {
    ore: [['重型怪、精英會掉，首領一半機會', 'heavy monsters, elites; bosses half the time'], ['重型怪／精英／首領', 'heavy, elite, boss']],
    crystal: [['精英會掉，每個首領必掉', 'elites; every boss drops one'], ['精英／首領', 'elite, boss']],
    core: [['只有首領掉，每層首領必掉', 'bosses only, one from every boss'], ['任何樓層首領', 'any floor boss']],
  };
  function farmText(c, short) {
    const miss = Object.keys(c).filter(m => (G.mats[m] || 0) < c[m]); if (!miss.length) return '';
    const t = miss.map(m => { const nm = L(MATS[m].zh, MATS[m].en), n = c[m] - (G.mats[m] || 0), f = FARM[m][short ? 1 : 0]; return L('缺' + nm + ' ×' + n + (short ? ' → ' : '：') + f[0], 'Need ' + n + ' ' + nm + (short ? ' → ' : ': ') + f[1]); });
    return t.join(L('；', '; '));
  }
  function shopTop() {
    const D = META.D, cs = [['star', D.charms, '祈願符', 'Charms', 'x'], ['flame', BEACON.ember(), '烽火精華', 'Embers', 'x']].concat(MAT_KEYS.map(m => [MATS[m].icon, G.mats[m] || 0, MATS[m].zh, MATS[m].en, '']));
    let h = '<header class="wk-top"><button type="button" class="gp-btn wk-back" data-a="close" aria-label="' + esc(L('返回', 'Back')) + '">' + wi('arrowR', 2, '', ' wk-flip') + (shop.nar ? '' : wt(L('返回', 'Back'), 2, '#ffe2a0', '#05060a', true)) + '</button>';
    h += wi('hammer', 3) + '<h1 class="wk-h1">' + wt(L('工坊', 'Workshop'), shop.nar ? L(3, 2) : 4, '#ffe2a0') + '</h1><div class="wk-cur">';
    for (const [ic, n, zh, en, x] of cs) h += '<span class="wk-chip' + (x ? ' wk-cx' : '') + '">' + wi(ic, 2) + '<span>' + wt('' + n, 2, n ? '#ffe2a0' : '#ff8a70') + (shop.nar ? '' : wt(L(zh, en), 2, '#a79e8a', '#05060a', false, ' wk-cn')) + '</span></span>';
    return h + '</div></header>';
  }
  function shopHTML() {
    const D = META.D, sel = shop.sel, nar = shop.nar, has = D.owned.includes(sel), kinds = wkKinds(), st = D.stars[sel] || 0, tot = towerPerks(sel), dl = dispLevel(sel), toNext = dl >= TOWER_MAX ? 0 : (dl + 1) * 3 - tot;
    let h = '<div class="wk">' + shopTop();
    // 兵器架: every tower; the chosen one raised and lit, the ones not owned dark with a lock.
    h += '<section class="wk-rack" aria-label="' + esc(L('兵器架', 'Weapon rack')) + '"><div class="wk-rack-h">' + wt(L('兵器架', 'Rack'), 2, '#ffe2a0', '#1c0f06') + wt(kinds.filter(k => D.owned.includes(k)).length + '/' + kinds.length, 2, '#e9dfc8', '#1c0f06') + '</div><div class="wk-rack-l" role="listbox" aria-label="' + esc(L('選擇塔', 'Choose a tower')) + '">';
    for (const k of kinds) {
      const own = D.owned.includes(k), lv = dispLevel(k);
      h += '<button type="button" role="option" aria-selected="' + (k === sel) + '" class="wk-slot' + (k === sel ? ' on' : '') + (own ? '' : ' lock') + '" data-a="sel" data-k="' + k + '" title="' + esc(QZ.tname(k) + (own ? '' : L('（未擁有）', ' (not owned)'))) + '" aria-label="' + esc(QZ.tname(k) + (own ? '' : L('，未擁有', ', not owned'))) + '">' + (own ? wi(TOWER[k].icon, 2) : wi(TOWER[k].icon, 2, '#262230') + wi('lock', 1, '', ' wk-lk')) + '<span class="wk-pp">' + (own ? [0, 1, 2, 3, 4].map(i => '<i' + (i < lv ? ' class="on"' : '') + '></i>').join('') : '') + '</span></button>';
    }
    h += '</div></section>';
    // The name plaque, hanging from two chains.
    h += '<div class="wk-plaque"><span class="wk-chains" aria-hidden="true"><i></i><i></i></span><div class="wk-pl">' + wt(QZ.tname(sel), nar ? 2 : 3, '#ffe2a0', '#1c0f06');
    h += has ? '<span class="wk-stars" role="img" aria-label="' + esc(L(st + ' / 5 星', st + ' of 5 stars')) + '">' + [0, 1, 2, 3, 4].map(i => wi(i < st ? 'star' : 'starEmpty', nar ? 2 : 3)).join('') + '</span>' + (nar ? '' : wt(L('每顆星傷害 +3%', '+3% damage a star'), 2, '#e9dfc8', '#1c0f06'))
      : '<span class="wk-stars">' + wi('lock', 2) + wt(L('未擁有', 'Not owned'), 2, '#e9dfc8', '#1c0f06') + '</span>';
    h += '</div></div><div class="wk-hole" aria-hidden="true"></div>';
    // 造型之路: the six looks; the model evolves every 3 upgrade levels.
    const RN = ['I', 'II', 'III', 'IV', 'V', 'VI'], prog = dl >= TOWER_MAX ? 1 : (tot - dl * 3) / 3;
    h += '<section class="wk-evo" aria-label="' + esc(L('造型之路 ' + (dl + 1) + ' / 6', 'Looks ' + (dl + 1) + ' / 6')) + '"><div class="wk-evo-h">' + wt(L((nar ? '造型 ' : '造型之路 ') + (dl + 1) + ' / ' + (TOWER_MAX + 1), 'Looks ' + (dl + 1) + ' / ' + (TOWER_MAX + 1)), 2, '#ffe2a0', '#1c0f06');
    h += ww(dl >= TOWER_MAX ? L('最終造型', 'Final look') : nar ? L('再 ' + toNext + ' 級進化', toNext + ' to evolve') : L('每 3 級進化 · 再 ' + toNext + ' 級', 'Evolves every 3 levels · ' + toNext + ' to go'), 2, '#e9dfc8', '#1c0f06') + '</div>';
    h += '<span class="wk-bar"><i style="width:' + Math.round(sat(prog) * 100) + '%"></i></span><div class="wk-evo-g">';
    for (let f = 0; f <= TOWER_MAX; f++) { const s = f < dl ? 'past' : f === dl ? 'cur' : 'fut'; h += '<div class="wk-look ' + s + '"><b>' + wf(sel, f, s) + '</b>' + wt(RN[f] || '' + (f + 1), 2, s === 'cur' ? '#ffe2a0' : s === 'past' ? '#e9dfc8' : '#8f8676', '#1c0f06') + '</div>'; }
    h += '</div></section>';
    // 工單: one parchment order per upgrade.
    h += '<section class="wk-orders" aria-label="' + esc(L('工單', 'Work orders')) + '"><div class="wk-oh">' + wt(L('工單', 'Work orders'), 2, '#ffd27a') + ww(L('三項強化各 5 級 · 合計每 3 級進化造型一次 · 素材在任何樓層都刷得到，無盡試煉掉落加倍', '5 levels each · every 3 levels evolve the look · endless trial: double drops'), 2, '#c9bfa8') + '</div><div class="wk-ol">';
    if (!has) {
      const r = drawRar(sel);
      h += '<div class="wk-ord wk-get"><div class="wk-o1">' + wi('lock', 3) + wt(L('尚未擁有', 'Not owned yet'), nar ? 2 : 3, '#2a1408', '') + '</div><div class="wk-ov">' + ww(L('在「山神祈願」用祈願符抽到這座塔（' + r + ' 稀有度）。抽到已擁有的塔會加一顆星，每顆星傷害 +3%。', 'Draw it at the Mountain God\'s Blessing with charms (' + r + ' rarity). Drawing a tower you own adds a star: +3% damage each.'), 2, '#5a4330', '') + '</div>';
      h += '<div class="wk-oc"><span class="wk-mat">' + wi('star', 2) + wt(L('祈願符 ' + D.charms, 'Charms ' + D.charms), 2, D.charms ? '#2a1408' : '#c9481e', '') + '</span></div><div class="wk-ob"><button type="button" class="wk-forge" data-a="godraw">' + wi('star', 3) + wt(L('去祈願', 'Draw'), 3, '#2a1408', '#ffe2a0', true) + '</button></div></div>';
    } else {
      const own = PERK_OWN[sel], rows = [['upgrade', L('強化', 'Power'), L('傷害 +5%／級', '+5% damage a level')], ['marksman', L('精準', 'Reach'), L('射程 +3%／級', '+3% range a level')], [TOWER[sel].icon, L(own[0], own[1]), L(own[2], own[3])]];
      rows.forEach(([ic, nm, fx], i) => {
        const lv = perkLv(sel, i), max = lv >= PERK_MAX, c = max ? {} : PERK_COST[lv], can = !max && matOK(c), [lab, now] = perkFx(sel, i, lv), next = max ? '' : perkFx(sel, i, lv + 1)[1];
        h += '<div class="wk-ord' + (can ? ' ready' : '') + (max ? ' max' : '') + '">' + (can ? '<span class="wk-ready">' + wt('READY', 2, '#12300c', '', true) + '</span>' : '');
        h += '<div class="wk-o1">' + wi(ic, 2) + wt(nm, nar ? 2 : 3, '#2a1408', '') + (nar || L(0, 1) ? '' : wt(fx, 2, '#5a4330', '')) + '<span class="wk-pipz" role="img" aria-label="Lv ' + lv + ' / ' + PERK_MAX + '">' + [0, 1, 2, 3, 4].map(j => '<i' + (j < lv ? ' class="on"' : '') + '></i>').join('') + '</span></div>';
        h += '<div class="wk-ov">' + wt(nar ? lab : lab + ' Lv ' + lv, 2, '#5a4330', '') + wt(now, nar ? 2 : 3, '#2a1408', '') + (max ? wt('MAX', 2, '#a85e1c', '') : wi('arrowR', nar ? 2 : 3) + wt(next, nar ? 2 : 3, '#2f6a1e', '')) + '</div>';
        h += '<div class="wk-oc">' + (max ? ww(L('這項已練到滿級', 'This one is maxed'), 2, '#5a4330', '') : (nar && !L(0, 1) ? wt('需要', 2, '#5a4330', '') : '') + Object.keys(c).map(m => { const hv = G.mats[m] || 0, ok = hv >= c[m]; return '<span class="wk-mat" role="img" aria-label="' + esc(L(MATS[m].zh + ' 需要 ' + c[m] + '，擁有 ' + hv, MATS[m].en + ': need ' + c[m] + ', have ' + hv)) + '">' + wi(MATS[m].icon, 2) + (nar ? wt(hv + '/' + c[m], 2, ok ? '#2a1408' : '#c9481e', '', true) : '<span>' + wt('×' + c[m], 2, ok ? '#2a1408' : '#c9481e', '', true) + wt(L(MATS[m].zh + ' ' + hv, 'have ' + hv), 2, '#5a4330', '', true) + '</span>') + '</span>'; }).join('')) + '</div>';
        h += '<div class="wk-ob">' + (can ? '<button type="button" class="wk-forge" data-a="perk" data-k="' + sel + '" data-i="' + i + '" aria-label="' + esc(L('鍛造 ' + nm, 'Forge ' + nm)) + '">' + wi('hammer', nar ? 2 : 3) + wt(L('鍛造', 'Forge'), nar ? L(3, 2) : 3, '#2a1408', '#ffe2a0', true) + '</button>' : '<span class="wk-need">' + wt(max ? L('滿級', 'Max') : nar ? L('不足', 'Not yet') : L('素材不足', 'Missing'), 2, max ? '#ffd27a' : '#a79e8a') + '</span>') + '</div>';
        const far = max ? '' : farmText(c, nar);
        if (far) h += '<div class="wk-of">' + (nar ? '' : wt(L('去刷', 'Farm'), 2, '#7a2a14', '') + wi('arrowR', 2)) + ww(far, 2, '#1f4a7a', '') + '</div>';
        else if (can && !nar) { const nt = tot + 1, ev = dl < TOWER_MAX && Math.floor(nt / 3) > dl; h += '<div class="wk-of">' + ww(ev ? L('素材足夠 · 這次鍛造會進化造型！', 'Materials ready · this one evolves the look!') : L('素材足夠 · 強化後總等級 ' + nt + (dl < TOWER_MAX ? '，再 ' + ((dl + 1) * 3 - nt) + ' 級進化' : ''), 'Materials ready · total level ' + nt + (dl < TOWER_MAX ? ', ' + ((dl + 1) * 3 - nt) + ' more to evolve' : '')), 2, '#3d6a1e', '') + '</div>'; }
        h += '</div>';
      });
    }
    return h + '</div></section></div>';
  }
  function shopRender(focus) {
    const sc = el.querySelector('.wk'), y = sc ? sc.scrollTop : 0, rl = el.querySelector('.wk-rack-l'), x = rl ? rl.scrollLeft : 0;
    shop.nar = innerWidth <= 760;
    el.innerHTML = shopHTML(); wkPaint(el);
    const sc2 = el.querySelector('.wk'), rl2 = el.querySelector('.wk-rack-l'), on = el.querySelector('.wk-slot.on');
    sc2.scrollTop = y; rl2.scrollLeft = x;
    if (on && (on.offsetLeft < rl2.scrollLeft || on.offsetLeft + on.offsetWidth > rl2.scrollLeft + rl2.clientWidth)) rl2.scrollLeft = on.offsetLeft - (rl2.clientWidth - on.offsetWidth) / 2;
    STAGE.hole = el.querySelector('.wk-hole');
    const f = focus && el.querySelector(focus); (f || el.querySelector('.wk-back')).focus({ preventScroll: true });
  }
  addEventListener('resize', () => { if (cur === 'workshop' && el && !el.hidden && (innerWidth <= 760) !== shop.nar) shopRender(); });

  // ---- 烽火育成 ----
  const ELEM_ICON = { fire: 'flame', ice: 'frost', thunder: 'spire', light: 'prism' };
  const ELEM_HEX = { fire: '#ff8a50', ice: '#7fd0ff', thunder: '#b08cff', light: '#ffe68a' };
  function beaconHTML2() {
    const D = META.D, em = BEACON.ember(), cur = BELEM[D.elem] || BELEM.fire;
    let h = '<div class="bc"><div class="bc-hero" style="--c:' + (ELEM_HEX[D.elem] || '#ff8a50') + '"><span class="bc-hero-ic">' + icon(ELEM_ICON[D.elem] || 'flame', 3) + '</span><div class="bc-hero-t"><h2>' + esc(L(cur[0], cur[1])) + '</h2><small>' + esc(L(cur[2], cur[3])) + '</small></div><span class="bc-ember">' + icon('flame', 2) + '<b>' + em + '</b></span></div>';
    h += '<div class="bc-h">' + esc(L('屬性', 'Element')) + '<small>' + esc(L('用精華解鎖，隨時切換', 'Unlock with embers, switch any time')) + '</small></div><div class="bc-elems">';
    for (const e in BELEM) { const E = BELEM[e], has = D.elems.includes(e), on = D.elem === e, can = !has && em >= E[4]; h += '<button type="button" class="bc-el' + (on ? ' on' : can ? ' hot' : '') + (has ? '' : ' lock') + '" data-a="' + (has ? 'elem' : 'unelem') + '" data-k="' + e + '"' + (has || can ? '' : ' disabled') + ' style="--c:' + (ELEM_HEX[e] || '#888') + '"><span class="bc-el-ic">' + icon(ELEM_ICON[e], 2) + '</span><span class="bc-el-t"><b>' + esc(L(E[0], E[1])) + '</b><small>' + esc(has ? L(E[2], E[3]) : L('解鎖：' + E[4] + ' 精華', 'Unlock: ' + E[4] + ' embers')) + '</small></span>' + (on ? '<i>' + esc(L('使用中', 'in use')) + '</i>' : '') + '</button>'; }
    h += '</div><div class="bc-h">' + esc(L('神器', 'Artifacts')) + '<small>' + esc(L('最多 3 件', 'up to 3')) + '</small></div><div class="bc-slots">';
    for (let i = 0; i < 3; i++) { const a = D.equip[i]; h += '<div class="bc-slot' + (a ? ' on' : '') + '"' + (a ? ' style="--c:' + RAR_COL[ARTS[a][0]] + '"' : '') + '>' + (a ? icon(ARTS[a][1], 2) + '<small>' + esc(L(ARTS[a][2], ARTS[a][3])) + '</small>' : '<small>' + esc(L('空位', 'Empty')) + '</small>') + '</div>'; }
    h += '</div><div class="bc-arts">';
    for (const a in ARTS) { const A = ARTS[a], has = D.arts.includes(a), on = D.equip.includes(a); h += '<button type="button" class="bc-art' + (on ? ' on' : '') + (has ? '' : ' lock') + '" style="--c:' + RAR_COL[A[0]] + '" data-a="art" data-k="' + a + '"' + (has ? '' : ' disabled') + '>' + icon(A[1], 2) + '<span><b>' + esc(L(A[2], A[3])) + '</b><small>' + esc(has ? L(A[4], A[5]) : L('寶藏洞窟可得', 'Found in the cave')) + '</small></span>' + (on ? '<i>' + esc(L('已裝備', 'on')) + '</i>' : '') + '</button>'; }
    h += '</div><div class="bc-h">' + esc(L('技能', 'Skills')) + '<small>' + esc(L('精華 ' + em, em + ' embers')) + '</small></div><div class="bc-skills">';
    for (const [id, ic, zh, en, dz, de] of BEACON.SK) { const n = BEACON.lv(id), c = BEACON.cost(id), max = n >= BEACON.MAX, can = !max && em >= c; h += '<div class="bc-sk' + (can ? ' can' : '') + '"><span class="bc-sk-ic">' + icon(ic, 2) + '</span><div class="bc-sk-m"><div class="ws-up-h"><b>' + esc(L(zh, en)) + '</b><em>' + n + ' / ' + BEACON.MAX + '</em></div><small>' + esc(L(dz, de)) + '</small>' + (castInfo(id) ? '<small class="bc-num" style="color:#d9b070">' + esc(L(castInfo(id)[0], castInfo(id)[1])) + '</small>' : '') + '<div class="ws-pips">' + '<i class="on"></i>'.repeat(n) + '<i></i>'.repeat(BEACON.MAX - n) + '</div></div><button type="button" class="ws-buy" data-a="bup" data-k="' + id + '"' + (can ? '' : ' disabled') + '>' + (max ? esc(L('滿級', 'Max')) : icon('flame', 1) + c) + '</button></div>'; }
    return h + '</div></div>';
  }

  // ---- 地圖一覽 (dev) ----
  function mapsHTML() {
    const fe = i => { const f = LAND_FEAT[DUNGEON[i]]; return f ? L(FEAT_INFO[f][0], FEAT_INFO[f][1]) : ''; };
    let h = '<div class="gp-maps">';
    DUNGEON.forEach((k, i) => { const b = BIOMES.find(x => x.key === k); h += '<div class="gp-map"><canvas data-land="' + k + '" aria-hidden="true"></canvas><b>' + esc(L('第 ' + (i + 1) + ' 層 · ', 'F' + (i + 1) + ' · ') + QZ.land(b)) + '</b><small>' + esc((b.split ? L('兩塊大陸 · ', 'two lands · ') : '') + (b.dark ? L('黑暗 · ', 'dark · ') : '') + (fe(i) ? L('機關：', 'feature: ') + fe(i) : '')) + '</small><div><button type="button" class="gp-prim" data-a="play" data-i="' + i + '">' + esc(L('試玩', 'Play')) + '</button><button type="button" class="gp-btn" data-a="ai" data-k="' + k + '">AI</button></div></div>'; });
    return h + '</div>';
  }

  function onClick(e) {
    const b = e.target.closest('[data-a]'); if (!b || b.disabled) return; const a = b.dataset.a, k = b.dataset.k;
    if (a === 'close') return close();
    if (a === 'tap') { if (draw.busy) return shrineSkip(); if (draw.results) { const i = draw.flipped.indexOf(false); if (i >= 0) return flip(i); draw.results = null; shrineRest(); return render(); } return doDraw(1); }
    if (a === 'draw1') return doDraw(1);
    if (a === 'draw5') return doDraw(5);
    if (a === 'flip') return flip(+b.dataset.i);
    if (a === 'flipall') { draw.results.forEach((_, i) => setTimeout(() => flip(i), i * 220)); return; }
    if (a === 'done') { draw.results = null; shrineRest(); return render(); }
    if (a === 'goshop') { shop.sel = k; return open('workshop'); }
    if (a === 'claim') { if (QUEST.claim(+b.dataset.i)) { sfx('coin', CAM.x, CAM.z, 1, 1.2); buzzPage(30); } else sfx('uiDeny', CAM.x, CAM.z, .6); return render(); }
    if (a === 'sel') { shop.sel = k; stageShowTower(k); sfx('uiHover', CAM.x, CAM.z, .7); return shopRender('.wk-slot[data-k="' + k + '"]'); }
    if (a === 'godraw') return open('draw');
    if (a === 'perk') {
      const before = dispLevel(k);
      if (buyPerk(k, +b.dataset.i)) { if (dispLevel(k) > before) { stageShowTower(k, true); sfx('horn', CAM.x, CAM.z, 1, .8); } else { stageSpark([2.8, 2.2, .7]); sfx('buildDone', CAM.x, CAM.z, .9, .8); } buzzPage(40); } else sfx('uiDeny', CAM.x, CAM.z, .6);
      return shopRender('.wk-forge[data-i="' + b.dataset.i + '"]');
    }
    if (a === 'elem' || a === 'unelem') { if (a === 'elem' ? setElem(k) : unlockElem(k)) { const bc = G.B && G.B.beacon, c = BELEM[k][5]; if (bc) { fxPillar(bc.x, bc.y - 1, bc.z, c, 12, .9, 1.4); fxRing(bc.x, bc.y - 1.3, bc.z, 4, c, .8, .9); } sfx(a === 'elem' ? 'ignite' : 'charge', CAM.x, CAM.z, 1, .8); } else sfx('uiDeny', CAM.x, CAM.z, .6); return render(); }
    if (a === 'art') { if (equipArt(k)) { const g = G.B && G.B.beacon; if (g) fxSpiral(g.x, g.y - 1, g.z, 20, 2.4, RAR_RGB[ARTS[k][0]], 5); sfx('clash', CAM.x, CAM.z, .7, .8); } else sfx('uiDeny', CAM.x, CAM.z, .6); recalcMods(); return render(); }
    if (a === 'bup') { if (BEACON.buy(k)) { const g = G.B && G.B.beacon; if (g) fxPillar(g.x, g.y - 1, g.z, [2.8, 1.4, .4], 10, .7, 1); sfx('coin', CAM.x, CAM.z, .9, 1); } else sfx('uiDeny', CAM.x, CAM.z, .5); return render(); }
    if (a === 'play') { close(); QZ.startAt(+b.dataset.i); return; }
    if (a === 'ai') { close(); QZ.demoAt(k); return; }
  }

  // ---- Lobby moments: the daily gift and warden level-ups ----
  function popup(head, sub, rw) {
    shareFrames(); const g = document.createElement('div'); g.className = 'gp-pop'; g.innerHTML = '<div class="gp-popin">' + px(head, 4, '#ffe68a') + '<p>' + esc(sub) + '</p>' + (rw ? '<div class="gp-rw">' + rewardChips(rw) + '</div>' : '') + '<button type="button" class="gp-prim">' + esc(L('太好了！', 'Great!')) + '</button></div>';
    for (const ev of ['pointerdown', 'pointerup', 'touchstart', 'touchend', 'wheel']) g.addEventListener(ev, e => e.stopPropagation(), { passive: true });
    document.body.appendChild(g); paint(g); sfx('horn', CAM.x, CAM.z, 1, 1); const btn = g.querySelector('button'); btn.addEventListener('click', () => g.remove()); btn.focus({ preventScroll: true });
  }
  // A game-style yes/no card (used by the battle's home button). The game pauses while it is open.
  function confirm(head, sub, okL, noL, onOk) {
    if (document.querySelector('.gp-pop')) return; shareFrames(); const was = G.paused; G.paused = true;
    const g = document.createElement('div'); g.className = 'gp-pop'; g.innerHTML = '<div class="gp-popin">' + px(head, 4, '#ffe68a') + '<p>' + esc(sub) + '</p><div class="gp-yn"><button type="button" class="gp-btn" data-k="no">' + esc(noL) + '</button><button type="button" class="gp-prim" data-k="ok">' + esc(okL) + '</button></div></div>';
    for (const ev of ['pointerdown', 'pointerup', 'touchstart', 'touchend', 'wheel']) g.addEventListener(ev, e => e.stopPropagation(), { passive: true });
    const done = ok => { g.remove(); document.removeEventListener('keydown', key, true); if (ok) { G.paused = was; onOk(); } else G.paused = was; };
    const key = e => { if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); done(false); } };
    document.addEventListener('keydown', key, true);
    g.querySelector('[data-k="no"]').addEventListener('click', () => done(false)); g.querySelector('[data-k="ok"]').addEventListener('click', () => done(true));
    document.body.appendChild(g); paint(g); sfx('uiClick', CAM.x, CAM.z, 1, .8); g.querySelector('[data-k="no"]').focus({ preventScroll: true });
  }
  function gift() { const n = dailyGift(); if (n) popup(L('每日禮物', 'DAILY GIFT'), L('連續登入第 ' + META.D.streak + ' 天', 'Day ' + META.D.streak + ' in a row'), { charms: n }); }
  setInterval(() => { if (!(QZ.inLobby() || (el && !el.hidden)) || document.querySelector('.gp-pop')) return; const u = WARDEN.take(); if (u) popup('LEVEL UP', L('守城者等級 ' + u[0] + '！', 'Warden level ' + u[0] + '!'), u[1]); }, 700);
  return { open, close, isOpen: () => !!el && !el.hidden, gift, confirm };
})();
window.addEventListener('load', () => setTimeout(() => { if (QZ.inLobby()) PAGES.gift(); }, 2500));
