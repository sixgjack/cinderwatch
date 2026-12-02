
// Round 18 pages, opened from the lobby: 山神祈願 (lucky draw), 工坊 (workshop), 烽火 (beacon growth,
// element and artifacts) and, in dev mode, 地圖一覽 (every land, playable). Plain DOM over the lobby.
const PAGES = (() => {
  let el = null, cur = null, raf = 0;
  const L = (a, b) => QZ.L(a, b), esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const icon = (name, px = 26) => '<canvas class="pg-ic" data-icon="' + name + '" width="' + px + '" height="' + px + '" aria-hidden="true"></canvas>';
  function paint(root) {
    for (const cv of root.querySelectorAll('canvas[data-icon]')) {
      const c = cv.getContext('2d'), n = cv.dataset.icon, [iw, ih] = PX.iconSize(n), k = Math.max(1, Math.floor(Math.min(cv.width / iw, cv.height / ih)));
      c.imageSmoothingEnabled = false; c.clearRect(0, 0, cv.width, cv.height); PX.icon(c, n, Math.round((cv.width - iw * k) / 2), Math.round((cv.height - ih * k) / 2), k);
    }
  }
  const bar = () => '<div class="pg-bar"><span>' + icon('star', 20) + '<b>' + META.D.charms + '</b> ' + L('祈願符', 'charms') + '</span><span>' + icon('flame', 20) + '<b>' + BEACON.ember() + '</b> ' + L('精華', 'embers') + '</span>' + MAT_KEYS.map(k => '<span>' + icon(MATS[k].icon, 20) + '<b>' + (G.mats[k] || 0) + '</b></span>').join('') + '</div>';
  const costHTML = n => Object.keys(n).map(k => '<span class="pg-cost' + ((G.mats[k] || 0) >= n[k] ? '' : ' no') + '">' + icon(MATS[k].icon, 18) + '×' + n[k] + '</span>').join('');
  const TITLE = { quests: ['每日任務', 'Daily quests'], draw: ['山神祈願', 'Mountain shrine'], workshop: ['工坊', 'Workshop'], beacon: ['烽火育成', 'Grow the beacon'], maps: ['地圖一覽（開發者）', 'All maps (dev)'] };
  function open(name) {
    cur = name; if (!el) { el = document.createElement('div'); el.id = 'cw-page'; document.body.appendChild(el); for (const ev of ['pointerdown', 'pointermove', 'pointerup', 'touchstart', 'touchmove', 'touchend', 'wheel', 'dblclick', 'contextmenu']) el.addEventListener(ev, e => e.stopPropagation(), { passive: true }); el.addEventListener('click', onClick); el.addEventListener('keydown', e => { if (e.key === 'Escape') { e.preventDefault(); close(); } e.stopPropagation(); }); }
    el.hidden = false; el.className = 'pg-' + name; render(); sfx('uiClick', CAM.x, CAM.z, .8);
  }
  function close() { if (!el) return; el.hidden = true; cur = null; cancelAnimationFrame(raf); QZ.refreshLobby(); }
  function render() {
    let h = '<header class="pg-head"><button type="button" class="pg-back" data-a="close">← ' + L('返回', 'Back') + '</button><h2>' + esc(L(TITLE[cur][0], TITLE[cur][1])) + '</h2>' + bar() + '</header><div class="pg-body">';
    h += cur === 'quests' ? questsHTML() : cur === 'draw' ? drawHTML() : cur === 'workshop' ? shopHTML() : cur === 'beacon' ? beaconPageHTML() : mapsHTML();
    el.innerHTML = h + '</div>'; paint(el);
    if (cur === 'draw') startShrine(); else if (cur === 'beacon') startBeaconArt(); else if (cur === 'maps') for (const cv of el.querySelectorAll('canvas[data-land]')) QZ.landScene(cv, cv.dataset.land);
    const b = el.querySelector('.pg-back'); if (b) b.focus({ preventScroll: true });
  }

  // ---- 山神祈願 ----
  let shop = { sel: null }, drawing = false, results = null;
  function drawHTML() {
    const D = META.D, n = D.charms;
    let h = '<div class="dr-stage"><canvas class="dr-art" width="320" height="180" aria-hidden="true"></canvas><div class="dr-flash"></div>';
    h += '<p class="dr-tip">' + esc(n ? L('點擊山神祈願', 'Tap the mountain god to draw') : L('祈願符不足', 'No charms left')) + '</p>';
    if (results) h += '<div class="dr-cards">' + results.map((r, i) => cardHTML(r, i)).join('') + '</div>';
    h += '</div><div class="dr-ui"><button type="button" class="pg-btn big" data-a="draw1"' + (n >= 1 ? '' : ' disabled') + '>' + esc(L('祈願 ×1', 'Draw ×1')) + ' <small>1 ' + esc(L('符', 'charm')) + '</small></button>';
    h += '<button type="button" class="pg-btn big" data-a="draw5"' + (n >= 5 ? '' : ' disabled') + '>' + esc(L('祈願 ×5', 'Draw ×5')) + ' <small>5 ' + esc(L('符', 'charms')) + '</small></button>';
    h += '<p class="dr-note">' + esc(L('再 ' + (10 - D.pity) + ' 次必出 SR 或以上 · 祈願符：打倒首領、每答對 20 題、成就、每日登入', 'SR or better within ' + (10 - D.pity) + ' draws · Charms: bosses, every 20 right answers, achievements, daily login')) + '</p></div>';
    return h;
  }
  function cardHTML(r, i) {
    let ic = 'star', name = '', tag = '';
    if (r.type === 'tower') { ic = TOWER[r.kind].icon; name = QZ.tname(r.kind); tag = r.isNew ? L('新塔！', 'New tower!') : r.star ? '★' + r.star : L('+1 魔晶', '+1 crystal'); }
    else if (r.type === 'art') { const A = ARTS[r.art]; ic = A[1]; name = L(A[2], A[3]); tag = r.isNew ? L('新神器！', 'New artifact!') : L('+2 精鐵', '+2 ore'); }
    else if (r.type === 'mat') { ic = MATS[r.mat].icon; name = L(MATS[r.mat].zh, MATS[r.mat].en) + ' ×' + r.n; }
    else { ic = 'flame'; name = L('烽火精華 ×30', 'Embers ×30'); }
    return '<div class="dr-card r-' + r.rar + '" style="--d:' + (i * .35) + 's;--c:' + RAR_COL[r.rar] + '"><i>' + r.rar + '</i>' + icon(ic, 78) + '<b>' + esc(name) + '</b>' + (tag ? '<small>' + esc(tag) + '</small>' : '') + '</div>';
  }
  function doDraw(n) {
    if (drawing || META.D.charms < n) { sfx('uiDeny', CAM.x, CAM.z, .6); return; }
    drawing = true; results = null; const st = el.querySelector('.dr-stage'); el.querySelectorAll('.dr-cards').forEach(x => x.remove());
    st.classList.remove('roar'); void st.offsetWidth; st.classList.add('roar'); shrine.eyes = 1;
    sfx('roar', CAM.x, CAM.z, 1.2, .05); setTimeout(() => sfx('bossStep', CAM.x, CAM.z, 1, .3), 250); setTimeout(() => sfx('roar', CAM.x, CAM.z, .8, .3), 700); buzzPage([60, 40, 120]);
    const out = []; for (let i = 0; i < n; i++) { const r = drawOnce(); if (r) out.push(r); }
    const best = out.some(r => r.rar === 'SSR') ? 'SSR' : out.some(r => r.rar === 'SR') ? 'SR' : 'R';
    setTimeout(() => { st.classList.add('beam'); st.style.setProperty('--beam', RAR_COL[best]); sfx('charge', CAM.x, CAM.z, 1, best === 'SSR' ? 1 : .6); }, 1300);
    setTimeout(() => { results = out; drawing = false; render(); const s2 = el.querySelector('.dr-stage'); s2.classList.add('reveal'); sfx(best === 'SSR' ? 'horn' : 'coin', CAM.x, CAM.z, 1, 1); if (best === 'SSR') sfx('buildDone', CAM.x, CAM.z, 1, 1); }, 2200);
  }
  const buzzPage = p => { try { navigator.vibrate && navigator.vibrate(p); } catch (e) {} };
  // The shrine art: a mountain god with a carved face, painted small and scaled up (pixel look).
  const shrine = { eyes: 0, t: 0 };
  function startShrine() {
    const cv = el.querySelector('.dr-art'); if (!cv) return; const c = cv.getContext('2d'), W = 320, H = 180;
    let r = 7; const rnd2 = () => (r = (r * 16807) % 2147483647) / 2147483647, stars = Array.from({ length: 60 }, () => [rnd2() * W, rnd2() * 70, rnd2()]);
    const rocks = []; while (rocks.length < 160) { const x = 160 + (rnd2() - .5) * 220, y = 20 + rnd2() * 150, half = (y - 18) * .95; if (Math.abs(x - 160) < half) rocks.push([x | 0, y | 0, rnd2()]); }
    const pines = Array.from({ length: 34 }, (_, i) => [i * 10 + rnd2() * 6, 8 + rnd2() * 10]);
    const ridge = (y0, amp, f, col, seed) => { c.fillStyle = col; c.beginPath(); c.moveTo(0, H); for (let x = 0; x <= W; x += 4) c.lineTo(x, y0 - Math.abs(Math.sin(x * f + seed)) * amp - Math.sin(x * f * 2.3 + seed) * amp * .3); c.lineTo(W, H); c.fill(); };
    const frame = () => {
      if (cur !== 'draw' || el.hidden) return; shrine.t += 1 / 60; shrine.eyes = Math.max(0, shrine.eyes - .006); const t = shrine.t;
      const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#120a24'); g.addColorStop(.55, '#3a1a3a'); g.addColorStop(1, '#a04a2a'); c.fillStyle = g; c.fillRect(0, 0, W, H);
      for (const [x, y, k] of stars) { c.fillStyle = 'rgba(255,240,220,' + (.3 + .5 * Math.abs(Math.sin(t * 1.5 + k * 9))) + ')'; c.fillRect(x | 0, y | 0, 1, 1); }
      ridge(120, 30, .021, '#2a1630', 1); ridge(135, 22, .03, '#20122a', 4);
      // The god: a great peak with a stern face.
      const cx = 160, top = 18; c.fillStyle = '#3a2a3e'; c.beginPath(); c.moveTo(cx - 120, H); c.lineTo(cx - 40, 60); c.lineTo(cx - 12, top + 6); c.lineTo(cx, top); c.lineTo(cx + 14, top + 8); c.lineTo(cx + 44, 62); c.lineTo(cx + 125, H); c.fill();
      c.fillStyle = '#4c3850'; c.beginPath(); c.moveTo(cx, top); c.lineTo(cx + 14, top + 8); c.lineTo(cx + 44, 62); c.lineTo(cx + 125, H); c.lineTo(cx + 10, H); c.fill();
      for (const [px2, py2, k2] of rocks) { c.fillStyle = k2 > .5 ? 'rgba(20,12,26,.35)' : 'rgba(140,110,150,.18)'; c.fillRect(px2, py2, 2 + (k2 * 4 | 0), 1 + (k2 * 2 | 0)); }
      c.fillStyle = 'rgba(255,170,90,' + (.05 + .25 * shrine.eyes) + ')'; c.beginPath(); c.moveTo(cx - 120, H); c.lineTo(cx, top); c.lineTo(cx + 125, H); c.fill();
      c.fillStyle = '#e8e0f0'; c.beginPath(); c.moveTo(cx - 12, top + 6); c.lineTo(cx, top); c.lineTo(cx + 14, top + 8); c.lineTo(cx + 6, top + 14); c.lineTo(cx - 4, top + 11); c.fill();
      c.fillStyle = '#20142a'; c.beginPath(); c.moveTo(cx - 40, 72); c.lineTo(cx - 6, 80); c.lineTo(cx - 8, 84); c.lineTo(cx - 40, 77); c.fill(); c.beginPath(); c.moveTo(cx + 40, 72); c.lineTo(cx + 6, 80); c.lineTo(cx + 8, 84); c.lineTo(cx + 40, 77); c.fill();
      const eg = .55 + .45 * Math.sin(t * 2) * .3 + shrine.eyes * 1.5, ec = 'rgba(255,' + (200 - shrine.eyes * 80 | 0) + ',80,' + Math.min(1, .6 + shrine.eyes) + ')';
      for (const sx of [-1, 1]) { c.fillStyle = 'rgba(255,150,60,' + (.15 + .35 * shrine.eyes) + ')'; c.beginPath(); c.ellipse(cx + sx * 22, 88, 14 + 10 * shrine.eyes, 7 + 5 * shrine.eyes, 0, 0, 7); c.fill(); c.fillStyle = ec; c.fillRect(cx + sx * 22 - 6, 86, 12, 4 + (eg > 1 ? 1 : 0)); c.fillStyle = '#fff6d0'; c.fillRect(cx + sx * 22 - 2, 87, 4, 2); }
      c.fillStyle = '#2a1c30'; c.fillRect(cx - 3, 92, 6, 20); c.fillStyle = '#1a1020'; c.fillRect(cx - 22, 120, 44, 4); c.fillRect(cx - 18, 124, 36, 2);
      // A beard of falling water and mist.
      for (let i = 0; i < 14; i++) { const x = cx - 26 + i * 4, y = 128 + ((t * 30 + i * 13) % 30); c.fillStyle = 'rgba(200,220,255,' + (.25 + .2 * Math.sin(i + t * 4)) + ')'; c.fillRect(x, 126, 2, y - 126); }
      for (let i = 0; i < 4; i++) { c.fillStyle = 'rgba(230,220,240,.12)'; const y = 120 + i * 12, x = ((t * (8 + i * 3) + i * 80) % (W + 120)) - 120; c.fillRect(x, y, 120, 5); }
      c.fillStyle = '#f0e4c8'; c.beginPath(); c.arc(262, 34, 11, 0, 7); c.fill(); c.fillStyle = '#3a1a3a'; c.beginPath(); c.arc(266, 31, 10, 0, 7); c.fill();
      for (const [px2, ph] of pines) { c.fillStyle = '#140c18'; c.beginPath(); c.moveTo(px2 - 4, H - 8); c.lineTo(px2, H - 8 - ph * 2); c.lineTo(px2 + 4, H - 8); c.fill(); c.fillRect(px2 - 1, H - 8, 2, 8); }
      // Shrine gate and offering fires.
      c.fillStyle = '#8a1e1e'; c.fillRect(cx - 40, 140, 5, 40); c.fillRect(cx + 35, 140, 5, 40); c.fillRect(cx - 48, 136, 96, 5); c.fillRect(cx - 44, 146, 88, 3);
      for (const sx of [-1, 1]) { const fx = cx + sx * 62, fl = 4 + Math.sin(t * 12 + sx) * 1.5; c.fillStyle = '#5a4a40'; c.fillRect(fx - 3, 168, 6, 12); c.fillStyle = '#ffb040'; c.fillRect(fx - 2, 168 - fl, 4, fl); c.fillStyle = '#fff0a0'; c.fillRect(fx - 1, 168 - fl * .6, 2, fl * .6); }
      raf = requestAnimationFrame(frame);
    };
    cancelAnimationFrame(raf); raf = requestAnimationFrame(frame);
    cv.onclick = () => doDraw(1);
  }

  // ---- 每日任務 ----
  function rewardHTML(r) { const parts = []; if (r.charms) parts.push(icon('star', 20) + '×' + r.charms); if (r.embers) parts.push(icon('flame', 20) + '×' + r.embers); for (const k of MAT_KEYS) if (r[k]) parts.push(icon(MATS[k].icon, 20) + '×' + r[k]); return '<span class="qs-rw">' + parts.join(' ') + '</span>'; }
  function questsHTML() {
    const Q = QUEST.roll(), done = Q.list.filter(q => q.claimed).length;
    let h = '<div class="qs"><p class="pg-note">' + esc(L('每日 0 時換新任務 · 只計學習模式 · 連續登入第 ' + (META.D.streak || 1) + ' 天', 'New quests every day · learning runs only · day ' + (META.D.streak || 1) + ' in a row')) + '</p>';
    Q.list.forEach((q, i) => { const pc = Math.round(q.n / q.goal * 100), can = !q.claimed && q.n >= q.goal; h += '<div class="qs-q' + (q.claimed ? ' done' : can ? ' ready' : '') + '"><div class="qs-t"><b>' + esc(QUEST.text(q)) + '</b><span class="qs-bar"><i style="width:' + pc + '%"></i></span><small>' + q.n + ' / ' + q.goal + '</small></div>' + rewardHTML(QUEST.reward(q)) + '<button type="button" class="pg-btn" data-a="claim" data-i="' + i + '"' + (can ? '' : ' disabled') + '>' + esc(q.claimed ? L('已領取', 'Claimed') : L('領取', 'Claim')) + '</button></div>'; });
    h += '<div class="qs-q bonus' + (Q.bonus ? ' done' : '') + '"><div class="qs-t"><b>' + esc(L('完成全部 3 個任務', 'Finish all 3 quests')) + '</b><span class="qs-bar"><i style="width:' + Math.round(done / 3 * 100) + '%"></i></span><small>' + done + ' / 3</small></div>' + rewardHTML({ charms: 1 }) + '<span class="qs-auto">' + esc(Q.bonus ? L('已獲得', 'Received') : L('自動發放', 'Given automatically')) + '</span></div>';
    return h + '</div>';
  }

  // ---- 工坊 ----
  function shopHTML() {
    const D = META.D, sel = shop.sel && D.owned.includes(shop.sel) ? shop.sel : D.owned[0]; shop.sel = sel;
    let h = '<div class="ws"><div class="ws-list">';
    for (const k of ALL_KINDS) { const own = D.owned.includes(k), st = D.stars[k] || 0; h += '<button type="button" class="ws-t' + (k === sel ? ' on' : '') + (own ? '' : ' lock') + '" data-a="sel" data-k="' + k + '"' + (own ? '' : ' disabled') + '>' + icon(TOWER[k].icon, 39) + '<small>' + esc(QZ.tname(k)) + '</small>' + (st ? '<i>' + '★'.repeat(st) + '</i>' : '') + '</button>'; }
    h += '</div><div class="ws-detail">';
    const st = D.stars[sel] || 0, own = PERK_OWN[sel];
    h += '<div class="ws-h">' + icon(TOWER[sel].icon, 52) + '<div><b>' + esc(QZ.tname(sel)) + '</b><span>' + '★'.repeat(st) + '☆'.repeat(5 - st) + ' · ' + esc(L('每顆星傷害 +3%（祈願重複抽到）', '+3% damage per star (from duplicate draws)')) + '</span></div></div>';
    const rows = [[L('強化', 'Power'), L('傷害 +5%／級', '+5% damage a level')], [L('精準', 'Reach'), L('射程 +3%／級', '+3% range a level')], [L(own[0], own[1]), L(own[2], own[3])]];
    rows.forEach(([nm, fx], i) => {
      const lv = perkLv(sel, i), max = lv >= PERK_MAX, c = max ? null : PERK_COST[lv], can = !max && matOK(c);
      h += '<div class="ws-perk"><div><b>' + esc(nm) + '</b><small>' + esc(fx) + '</small><span class="bc-pips">' + '<i class="on"></i>'.repeat(lv) + '<i></i>'.repeat(PERK_MAX - lv) + '</span></div><div class="ws-buy">' + (max ? '' : costHTML(c)) + '<button type="button" class="pg-btn" data-a="perk" data-k="' + sel + '" data-i="' + i + '"' + (can ? '' : ' disabled') + '>' + esc(max ? L('滿級', 'Max') : L('升級', 'Upgrade')) + '</button></div></div>';
    });
    h += '<p class="pg-note">' + esc(L('素材在任何樓層都可以「刷」：打倒首領、精英和重型怪物，點擊掉下的素材。工坊的升級永久有效。', 'Farm materials on any floor: beat bosses, elites and heavy monsters and click the drops. Workshop upgrades are permanent.')) + '</p>';
    return h + '</div></div>';
  }

  // ---- 烽火育成 ----
  function beaconPageHTML() {
    const D = META.D;
    let h = '<div class="bp"><div class="bp-art"><canvas class="bp-cv" width="120" height="160" aria-hidden="true"></canvas><p>' + esc(L('烽火的屬性決定它的攻擊', 'The element sets how the beacon attacks')) + '</p></div><div class="bp-side">';
    h += '<h3>' + esc(L('屬性', 'Element')) + '</h3><div class="bp-elems">';
    for (const e in BELEM) { const E = BELEM[e], has = D.elems.includes(e), on = D.elem === e; h += '<button type="button" class="bp-el' + (on ? ' on' : '') + '" style="--c:rgb(' + E[5].map(v => Math.min(255, v * 90 | 0)).join(',') + ')" data-a="' + (has ? 'elem' : 'unelem') + '" data-k="' + e + '"' + (!has && BEACON.ember() < E[4] ? ' disabled' : '') + '><b>' + esc(L(E[0], E[1])) + '</b><small>' + esc(has ? L(E[2], E[3]) : L('解鎖：' + E[4] + ' 精華', 'Unlock: ' + E[4] + ' embers')) + '</small></button>'; }
    h += '</div><h3>' + esc(L('神器（最多裝備 3 件）', 'Artifacts (equip up to 3)')) + '</h3><div class="bp-slots">';
    for (let i = 0; i < 3; i++) { const a = D.equip[i]; h += '<div class="bp-slot' + (a ? ' on' : '') + '">' + (a ? icon(ARTS[a][1], 39) + '<b>' + esc(L(ARTS[a][2], ARTS[a][3])) + '</b>' : '<span>' + esc(L('空位', 'Empty')) + '</span>') + '</div>'; }
    h += '</div><div class="bp-arts">';
    for (const a in ARTS) { const A = ARTS[a], has = D.arts.includes(a), on = D.equip.includes(a); h += '<button type="button" class="bp-art2' + (on ? ' on' : '') + (has ? '' : ' lock') + '" style="--c:' + RAR_COL[A[0]] + '" data-a="art" data-k="' + a + '"' + (has ? '' : ' disabled') + '>' + icon(A[1], 26) + '<span><b>' + esc(L(A[2], A[3])) + ' <i>' + A[0] + '</i></b><small>' + esc(has ? L(A[4], A[5]) : L('從山神祈願獲得', 'Found at the shrine')) + '</small></span></button>'; }
    h += '</div><h3>' + esc(L('技能', 'Skills')) + '</h3>' + beaconHTML(L, esc).replace(/^<p class="lb-note">.*?<\/p><p class="bc-have">.*?<\/p>/, '').replace(/data-act="bup"/g, 'data-a="bup"');
    return h + '</div></div>';
  }
  function startBeaconArt() {
    const cv = el.querySelector('.bp-cv'); if (!cv) return; const c = cv.getContext('2d'), W = 120, H = 160; let t = 0;
    const frame = () => {
      if (cur !== 'beacon' || el.hidden) return; t += 1 / 60; const col = BELEM[META.D.elem][5], rgb = (k, a) => 'rgba(' + col.map(v => Math.min(255, v * 90 * k | 0)).join(',') + ',' + a + ')';
      c.clearRect(0, 0, W, H); const g = c.createRadialGradient(60, 40, 4, 60, 40, 70); g.addColorStop(0, rgb(1, .55)); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
      c.fillStyle = '#3a3440'; c.fillRect(34, 70, 52, 82); c.fillStyle = '#4a4450'; c.fillRect(34, 70, 26, 82); for (let y = 76; y < 150; y += 8) { c.fillStyle = '#2a2430'; c.fillRect(34, y, 52, 1); }
      c.fillStyle = '#5a5460'; c.fillRect(28, 62, 64, 10); for (let x = 28; x < 92; x += 10) c.fillRect(x, 56, 6, 6);
      c.fillStyle = '#20182a'; c.fillRect(54, 120, 12, 32); c.fillStyle = rgb(1, .9); c.fillRect(56, 98, 8, 10);
      for (let i = 0; i < 9; i++) { const fx = 46 + i * 3.5, fh = 16 + 10 * Math.abs(Math.sin(t * 7 + i * 1.7)); c.fillStyle = rgb(1, .9); c.fillRect(fx | 0, 58 - fh, 3, fh); c.fillStyle = 'rgba(255,255,230,.85)'; c.fillRect((fx + 1) | 0, 58 - fh * .5, 1, fh * .5); }
      for (let i = 0; i < 6; i++) { const y = (60 - ((t * 30 + i * 20) % 60)), x = 50 + Math.sin(t * 3 + i * 2) * 14; c.fillStyle = rgb(1.2, .7 * (y / 60)); c.fillRect(x | 0, y | 0, 2, 2); }
      raf = requestAnimationFrame(frame);
    };
    cancelAnimationFrame(raf); raf = requestAnimationFrame(frame);
  }

  // ---- 地圖一覽 (dev) ----
  function mapsHTML() {
    const fe = i => Object.keys(FEAT).filter(k => FEAT[k] === i).map(k => ({ rune: L('符文', 'runes'), gate: L('閘門', 'gate'), pump: L('洪水', 'floods'), mud: L('泥沼', 'mud'), nest: L('巢穴', 'nests'), tunnel: L('地道', 'tunnels'), ice: L('冰面', 'ice'), lamp: L('黑暗', 'darkness'), night: L('夜晚', 'night') }[k])).join(L('、', ', '));
    let h = '<div class="mp">';
    DUNGEON.forEach((k, i) => { const b = BIOMES.find(x => x.key === k); h += '<div class="mp-c"><canvas data-land="' + k + '" aria-hidden="true"></canvas><b>' + esc(L('第 ' + (i + 1) + ' 層 · ', 'F' + (i + 1) + ' · ') + QZ.land(b)) + '</b><small>' + esc((b.split ? L('兩塊大陸 · ', 'two lands · ') : '') + (b.dark ? L('黑暗 · ', 'dark · ') : '') + (fe(i) ? L('新：', 'new: ') + fe(i) : '')) + '</small><div><button type="button" class="pg-btn" data-a="play" data-i="' + i + '">' + esc(L('試玩', 'Play')) + '</button><button type="button" class="pg-btn" data-a="ai" data-k="' + k + '">AI</button></div></div>'; });
    return h + '</div>';
  }

  function onClick(e) {
    const b = e.target.closest('[data-a]'); if (!b || b.disabled) return; const a = b.dataset.a, k = b.dataset.k;
    if (a === 'close') return close();
    if (a === 'claim') { if (QUEST.claim(+b.dataset.i)) { sfx('coin', CAM.x, CAM.z, 1, 1.2); buzzPage(30); } else sfx('uiDeny', CAM.x, CAM.z, .6); return render(); }
    if (a === 'draw1') return doDraw(1);
    if (a === 'draw5') return doDraw(5);
    if (a === 'sel') { shop.sel = k; sfx('uiHover', CAM.x, CAM.z, .7); return render(); }
    if (a === 'perk') { if (buyPerk(k, +b.dataset.i)) { sfx('buildDone', CAM.x, CAM.z, .9, .8); } else sfx('uiDeny', CAM.x, CAM.z, .6); return render(); }
    if (a === 'elem') { setElem(k); sfx('ignite', CAM.x, CAM.z, .8, .8); return render(); }
    if (a === 'unelem') { if (unlockElem(k)) sfx('charge', CAM.x, CAM.z, 1, .8); else sfx('uiDeny', CAM.x, CAM.z, .6); return render(); }
    if (a === 'art') { if (equipArt(k)) sfx('clash', CAM.x, CAM.z, .7, .8); else sfx('uiDeny', CAM.x, CAM.z, .6); recalcMods(); return render(); }
    if (a === 'bup') { if (BEACON.buy(k)) sfx('coin', CAM.x, CAM.z, .9, 1); else sfx('uiDeny', CAM.x, CAM.z, .5); return render(); }
    if (a === 'play') { close(); QZ.startAt(+b.dataset.i); return; }
    if (a === 'ai') { close(); QZ.demoAt(k); return; }
  }
  // A small notice for the daily charms, shown over the lobby.
  function gift() {
    const n = dailyGift(); if (!n) return;
    const g = document.createElement('div'); g.className = 'cw-gift'; g.innerHTML = '<b>' + esc(L('每日祈願符 +' + n, 'Daily charms +' + n)) + '</b><small>' + esc(L('連續登入第 ' + META.D.streak + ' 天', 'Day ' + META.D.streak + ' in a row')) + '</small>'; document.body.appendChild(g); setTimeout(() => g.remove(), 5000);
  }
  return { open, close, isOpen: () => !!el && !el.hidden, gift };
})();
window.addEventListener('load', () => setTimeout(() => { if (QZ.inLobby()) PAGES.gift(); }, 2500));
