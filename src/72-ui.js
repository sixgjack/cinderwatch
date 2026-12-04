
const UI = (() => {
  const U = {
    ctx: null, s: 3, insetTop: 0, goldShown: 0, hurt: 0, coins: [], msg: null, hover: null, menu: null, armed: null, idle: 99, mx: -1, my: -1, inside: false,
    btns: [], hotBtn: null, press: null, gp: { sel: -1, t: 0, prev: [] , active: false }, goldBump: 0, deny: 0, hintT: 0, titleT: 0, rangeMesh: null, padMesh: null, soundRect: null, cmdRect: null, manual: false, moved: 99, focus: 0, slainBump: 0, lastSlain: 0,
    touch: false, ptrs: new Map(), gest: null, lastTap: { t: -9, x: 0, y: 0 }, waveRect: null, followRect: null, menuRect: null, wake: null, panning: false,
    hud: [], tips: [], tip: null, keys: new Set(), sndArmed: false, vvT: 0, vvN: 0,
  };
  const COLR = { bg: 'rgba(9,11,17,0.86)', bg2: 'rgba(24,27,38,0.94)', bd: '#5d4c35', bdHi: '#e8b04a', tx: '#efe4cd', dim: '#a79e8a', amber: '#e8b04a', ember: '#ff8a3c', cold: '#8fc7ff', red: '#e5553c', dark: '#0b0d14', ok: '#9fd08a' };
  // Open Day (89w-openday.js): when the mode is on, the HUD drops the advanced parts and every control is touch-sized.
  const OD = () => OPENDAY.on;
  const _pv = new THREE.Vector3(), _o = new THREE.Vector3(), _d = new THREE.Vector3();
  function proj(x, y, z) { _pv.set(x, y, z).project(R.cam); return { x: (_pv.x * .5 + .5) * R.dw, y: (1 - (_pv.y * .5 + .5)) * R.dh }; }
  U.proj = proj;
  U.playerActive = () => U.manual;
  U.setManual = on => { U.manual = !!on; if (!on) { U.menu = null; U.armed = null; } };
  U.banner = (text, dur, big) => { U.msg = { text, t: 0, dur, big }; };
  U.ping = (x, y, z, byPlayer) => { fxTimed(4, x, y + .12, z, 5, 5, byPlayer ? 1.0 : 1.5, byPlayer ? 1.4 : 1.1, byPlayer ? 1.8 : .5, .7, .55, { ground: true }); };
  U.closeMenu = () => { U.menu = null; U.armed = null; };
  U.floats = [];
  U.imgs = {};
  U.floatText = (x, y, z, str, col, delay = 0, big = 0) => { if (U.floats.length < 24) U.floats.push({ x, y, z, str, col, t: -delay, big }); };
  U.coinFrom = (x, y, z, value) => {
    if (U.coins.length > 70) { U.goldShown += value; return; }
    const p = proj(x, y, z); U.coins.push({ sx: p.x, sy: p.y, t: 0, T: rr(.55, .8), value, cx: p.x + rr(-60, 60) * U.s, cy: p.y - rr(30, 70) * U.s });
  };

  function plate(x, y, w, h, o = {}) {
    const c = U.ctx, s = U.s; x = Math.round(x); y = Math.round(y); w = Math.round(w); h = Math.round(h);
    c.fillStyle = o.bd || COLR.bd; c.fillRect(x + s, y, w - 2 * s, h); c.fillRect(x, y + s, w, h - 2 * s);
    c.fillStyle = o.bg || COLR.bg; c.fillRect(x + 2 * s, y + s, w - 4 * s, h - 2 * s); c.fillRect(x + s, y + 2 * s, w - 2 * s, h - 4 * s);
    if (o.hi) { c.fillStyle = o.hi; c.fillRect(x + 2 * s, y + s, w - 4 * s, s); }
  }
  const tr = (zh, en) => QZ.lang === 'en' ? en : zh;
  function text(str, x, y, col, o) { return PX.text(U.ctx, str, x, y, U.s, col || COLR.tx, o); }
  const tw = str => PX.measure(str) * U.s;

  function initUI() {
    const cv = document.getElementById('hud'); U.ctx = cv.getContext('2d'); U.ctx.imageSmoothingEnabled = false;
    const mk = (seg, col) => {
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array((seg + 1) * 6), 3)); const idx = [];
      for (let i = 0; i < seg; i++) { const a = i * 2; idx.push(a, a + 1, a + 3, a, a + 3, a + 2); } g.setIndex(idx);
      const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: .5, blending: THREE.AdditiveBlending, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -6, side: THREE.DoubleSide }));
      m.frustumCulled = false; m.visible = false; m.renderOrder = 6; m.seg = seg; R.scene.add(m); return m;
    };
    U.rangeMesh = mk(96, new THREE.Color(1.5, 1.15, .6)); U.padMesh = mk(40, new THREE.Color(2.2, 1.7, .9));
    U.aimDisc = mk(64, new THREE.Color(1, 1, 1)); U.aimRing = mk(96, new THREE.Color(1, 1, 1)); U.aimReach = mk(96, new THREE.Color(1, 1, 1)); U.aimLine = mk(48, new THREE.Color(1, 1, 1)); U.zone = [0, 1, 2].map(() => [mk(64, new THREE.Color(.35, 1.5, .28)), mk(96, new THREE.Color(.5, 2.2, .4))]);
    U.touch = !!(window.matchMedia && matchMedia('(pointer: coarse)').matches);
    const D = () => R.dpr || 1, pos = e => [e.clientX * D(), e.clientY * D()];
    window.addEventListener('pointerdown', e => {
      const [x, y] = pos(e); U.touch = e.pointerType !== 'mouse'; U.mx = x; U.my = y; U.inside = true; U.gp.active = false; U.moved = 0;
      U.ptrs.set(e.pointerId, { x, y, x0: x, y0: y });
      audioGesture();
      CAM.za = null;
      if (U.ptrs.size === 1) { const b = btnAt(x, y); if (!b && U.aim && !hudAt(x, y) && G.phase === 'play') { U.gest = { mode: 'aim' }; U.press = null; } else { U.gest = { mode: 'tap', hud: !!b || hudAt(x, y), btn: b }; U.press = b ? b.id : null; } }
      else if (U.ptrs.size === 2) { if (U.gest && U.gest.mode === 'aim') U.aim = null; const [a, b] = [...U.ptrs.values()]; U.gest = { mode: 'pinch', d: Math.hypot(a.x - b.x, a.y - b.y) || 1, cx: (a.x + b.x) / 2, cy: (a.y + b.y) / 2 }; U.press = null; }
      e.preventDefault();
    }, { passive: false });
    window.addEventListener('pointermove', e => {
      const [x, y] = pos(e), p = U.ptrs.get(e.pointerId);
      if (e.pointerType === 'mouse' || p) { U.mx = x; U.my = y; U.inside = true; U.moved = 0; U.gp.active = false; }
      if (!p) return;
      const g = U.gest;
      if (g && g.mode === 'pinch' && U.ptrs.size >= 2) {
        p.x = x; p.y = y; const [a, b] = [...U.ptrs.values()], d = Math.hypot(a.x - b.x, a.y - b.y) || 1, cx = (a.x + b.x) / 2, cy = (a.y + b.y) / 2;
        camPan(cx - g.cx, cy - g.cy); camZoomAt(d / g.d, cx, cy); g.d = d; g.cx = cx; g.cy = cy; return;
      }
      if (g && g.mode === 'tap' && g.btn && g.btn.cast && Math.hypot(x - p.x0, y - p.y0) > (U.touch ? 10 : 6) * D()) { U.press = null; if (castReady(g.btn.cast)) { g.mode = 'aim'; U.aim = { id: g.btn.cast, drag: true }; U.menu = null; U.armed = null; sfx('uiHover', CAM.x, CAM.z, .8); } else { g.mode = 'dead'; deny(); } }
      if (g && (g.mode === 'aim' || g.mode === 'dead')) { p.x = x; p.y = y; return; }
      if (g && g.mode === 'tap' && !g.hud && Math.hypot(x - p.x0, y - p.y0) > (U.touch ? 10 : 6) * D()) { g.mode = 'pan'; U.press = null; }
      if (g && g.mode === 'pan') camPan(x - p.x, y - p.y);
      p.x = x; p.y = y;
    });
    const up = e => {
      const p = U.ptrs.get(e.pointerId); if (!p) return; U.ptrs.delete(e.pointerId); audioGesture(); U.keepAwake();
      const g = U.gest;
      if (U.ptrs.size === 0) { if (g && g.mode === 'aim') { if (e.type === 'pointerup') { const [ux, uy] = pos(e); aimRelease(ux, uy); } else U.aim = null; } if (g && g.mode === 'tap' && e.type === 'pointerup') onTap(p.x, p.y, g.btn); U.gest = null; U.press = null; if (U.touch) U.inside = false; }
      else if (g && g.mode === 'pinch') U.gest = { mode: 'pan' };
    };
    window.addEventListener('pointerup', up); window.addEventListener('pointercancel', up);
    window.addEventListener('pointerleave', () => { if (!U.ptrs.size) U.inside = false; });
    document.addEventListener('mouseleave', () => { if (!U.ptrs.size) U.inside = false; });
    window.addEventListener('wheel', e => { const [x, y] = pos(e), d = e.deltaMode === 1 ? e.deltaY * 33 : e.deltaY; camZoomTo(camZoomNow() * Math.exp(-clamp(d, -160, 160) * (e.ctrlKey ? .012 : .0024)), x, y, 16); e.preventDefault(); }, { passive: false });
    const stop = e => { if (e.cancelable) e.preventDefault(); };
    for (const ev of ['touchmove', 'touchcancel', 'dblclick', 'gesturestart', 'gesturechange', 'gestureend']) document.addEventListener(ev, stop, { passive: false });
    document.addEventListener('touchstart', e => {
      stop(e); const n = e.touches.length;
      if (n < U.ptrs.size) { const keys = [...U.ptrs.keys()]; for (let i = 0; i < keys.length - n; i++) U.ptrs.delete(keys[i]); if (U.ptrs.size <= 1) { const p = [...U.ptrs.values()][0]; U.gest = p ? { mode: 'tap', hud: !!btnAt(p.x, p.y) || hudAt(p.x, p.y) } : null; } }
    }, { passive: false });
    document.addEventListener('touchend', e => { audioGesture(); stop(e); if (!e.touches.length && U.ptrs.size) setTimeout(() => { if (U.ptrs.size) U.dropTouches(); }, 80); }, { passive: false });
    if (window.visualViewport) for (const ev of ['resize', 'scroll']) window.visualViewport.addEventListener(ev, fixPageZoom);
    try { if (localStorage.getItem('cinderwatch.muted') === '1') AU.muted = true; G.best = +localStorage.getItem('cinderwatch.best') || 0; } catch (e) {}
    window.addEventListener('keyup', e => { U.keys.delete(e.code); });
    window.addEventListener('blur', () => U.keys.clear());
    window.addEventListener('contextmenu', e => e.preventDefault());
    window.addEventListener('keydown', e => {
      if (PAN[e.code] && !e.ctrlKey && !e.metaKey && !e.altKey) { U.keys.add(e.code); e.preventDefault(); }
      if (e.repeat) return; audioGesture(); U.keepAwake(); U.touch = false;
      const k = e.key;
      if (k >= '1' && k <= '6') { const kd = QZ.loadout()[+k - 1]; if (kd) { if (U.swap) swapSlot(+k - 1); else pickKind(kd); } e.preventDefault(); }
      else if (k === ' ' || k === 'Enter') { callWave(); e.preventDefault(); }
      else if (k === 'Escape') { if (U.aim) { U.aim = null; sfx('uiClick', CAM.x, CAM.z, .5); } else if (U.swap) closeSwap(); else U.closeMenu(); }
      else if (k === 'u' || k === 'U') { const t = (U.menu && U.menu.tower) || (U.hover && U.hover.tower); if (t) { touchInput(); if (t.lvl >= TOWER_MAX) doUlt(t); else doUpgrade(t); } }
      else if (k === 'b' || k === 'B') { touchInput(); doWeak(); }
      else if (k === 'z' || k === 'Z' || k === 'n' || k === 'N') { touchInput(); castBtn('nova'); }
      else if ((k === 'x' || k === 'X') && !(U.menu && U.menu.tower) && G.phase === 'play') { touchInput(); castBtn('smog'); }
      else if (k === 't' || k === 'T') { const t = (U.menu && U.menu.tower) || (U.hover && U.hover.tower); if (t) { touchInput(); cycleTarget(t); } }
      else if (k === 'r' || k === 'R') { const t = (U.menu && U.menu.tower) || (U.hover && U.hover.tower); if (t) { touchInput(); doRepair(t); } }
      else if (k === 'x' || k === 'X' || k === 'Delete' || k === 'Backspace') { const t = U.menu && U.menu.tower; if (t) { touchInput(); if (U.menu.sellArm) doSell(t); else { U.menu.sellArm = true; sfx('uiHover', t.x, t.z, .8); } } }
      else if (k === 'p' || k === 'P') { togglePause(); }
      else if (k === 'Tab') { cycleSpeed(); e.preventDefault(); }
      else if (k === '0') { camReset(); }
      else if (k === 'm' || k === 'M') { setMute(!AU.muted); }
      else if (k === '+' || k === '=') { camZoomBy(1.4); }
      else if (k === '-' || k === '_') { camZoomBy(1 / 1.4); }
      else if (k === 'c' || k === 'C') { if (G.phase === 'play' && castOK('lance')) { touchInput(); castBtn('lance'); } else toggleCommand(); }
      else if (k === 'f' || k === 'F' || k === 'Home') { camReset(); }
    });
  }
  const PAN = { ArrowLeft: [1, 0], ArrowRight: [-1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1], KeyA: [1, 0], KeyD: [-1, 0], KeyW: [0, 1], KeyS: [0, -1] };
  function towerStat(kind, l, low) {
    if (QZ.lang !== 'en') return towerStatZh(kind, l);
    const d = TOWER[kind], R = (low ? 'range ' : 'Range ') + d.range[l].toFixed(1), D = (low ? 'damage ' : 'Damage ');
    if (kind === 'guard') return d.n[l] + ' footmen · ' + d.hp[l] + ' health';
    if (kind === 'frost') return (low ? 'slow ' : 'Slow ') + Math.round(d.slow[l] * 100) + '% · ' + D + d.dmg[l];
    if (kind === 'ballista') return R + ' · ' + D + d.dmg[l] + ' · pierce ' + d.pierce[l];
    if (kind === 'altar') return R + ' · burn ' + d.dmg[l] + '/s';
    if (kind === 'banner') return (low ? 'aura ' : 'Aura ') + '+' + Math.round(d.aura[l] * 100) + '% damage and speed';
    if (kind === 'marksman') return R + ' · ' + D + d.dmg[l] + ' · x2 weak';
    if (kind === 'bell') return (low ? 'stun ' : 'Stun ') + d.stun[l] + 's · ' + D + d.dmg[l];
    if (kind === 'cauldron') return R + ' · poison ' + d.dmg[l] + '/s x3';
    if (kind === 'prism') return R + ' · beam ' + d.dmg[l] + '/s up to x' + d.ramp[l];
    if (kind === 'gale') return (low ? 'push ' : 'Push ') + d.push[l] + ' · ' + D + d.dmg[l];
    if (kind === 'repeater') return R + ' · ' + D + d.dmg[l] + ' · ' + (1 / d.rate[l]).toFixed(1) + '/s';
    if (kind === 'glaive') return R + ' · ' + D + d.dmg[l] + ' · ' + d.blades[l] + (d.blades[l] > 1 ? ' blades' : ' blade');
    if (kind === 'sapper') return d.mines[l] + ' mines · ' + D + d.dmg[l];
    if (kind === 'meteor') return R + ' · ' + D + d.dmg[l] + ' · blast ' + d.radius[l];
    if (kind === 'alchemy') return '+' + d.gold[l] + ' gold every ' + d.rate[l].toFixed(1) + 's';
    if (kind === 'lantern') return (low ? 'light ' : 'Light ') + d.range[l].toFixed(1) + ' · lit +' + Math.round(d.lit[l] * 100) + '% damage';
    return R + ' · ' + D + d.dmg[l];
  }
  function towerStatZh(kind, l) {
    const d = TOWER[kind], R = '射程 ' + d.range[l].toFixed(1), D = '傷害 ' + d.dmg[l];
    if (kind === 'guard') return d.n[l] + ' 名步兵 · 生命 ' + d.hp[l];
    if (kind === 'frost') return '減速 ' + Math.round(d.slow[l] * 100) + '% · ' + D;
    if (kind === 'ballista') return R + ' · ' + D + ' · 貫穿 ' + d.pierce[l];
    if (kind === 'altar') return R + ' · 燃燒 ' + d.dmg[l] + '/秒';
    if (kind === 'banner') return '光環：傷害及攻速 +' + Math.round(d.aura[l] * 100) + '%';
    if (kind === 'marksman') return R + ' · ' + D + ' · 殘血 x2';
    if (kind === 'bell') return '暈眩 ' + d.stun[l] + ' 秒 · ' + D;
    if (kind === 'cauldron') return R + ' · 中毒 ' + d.dmg[l] + '/秒 x3';
    if (kind === 'prism') return R + ' · 光束 ' + d.dmg[l] + '/秒 最高 x' + d.ramp[l];
    if (kind === 'gale') return '擊退 ' + d.push[l] + ' · ' + D;
    if (kind === 'repeater') return R + ' · ' + D + ' · 每秒 ' + (1 / d.rate[l]).toFixed(1) + ' 發';
    if (kind === 'glaive') return R + ' · ' + D + ' · ' + d.blades[l] + ' 把月刃';
    if (kind === 'sapper') return '地雷 ' + d.mines[l] + ' 顆 · ' + D;
    if (kind === 'meteor') return R + ' · ' + D + ' · 爆炸範圍 ' + d.radius[l];
    if (kind === 'alchemy') return '每 ' + d.rate[l].toFixed(1) + ' 秒 +' + d.gold[l] + ' 金幣';
    if (kind === 'lantern') return '照明 ' + d.range[l].toFixed(1) + ' · 照到傷害 +' + Math.round(d.lit[l] * 100) + '%';
    return R + ' · ' + D;
  }
  function togglePause() { G.paused = !G.paused; sfx('uiClick', CAM.x, CAM.z, .6); }
  // Swapping towers in the quick bar (換塔). The battle pauses while the panel is open. Pick a tower card,
  // then the slot it goes into, or a slot first and then a card; a tower already in the bar swaps places.
  function openSwap() { U.swap = { held: null, slot: null, was: G.paused, flash: -1, ft: 0 }; U.armed = null; G.paused = true; sfx('uiClick', CAM.x, CAM.z, .7); }
  function closeSwap() { if (!U.swap) return; G.paused = U.swap.was; U.swap = null; sfx('uiClick', CAM.x, CAM.z, .6); }
  function swapPut(i, k) { const sw = U.swap; QZ.setSlot(i, k); sw.held = null; sw.slot = null; sw.flash = i; sw.ft = performance.now(); sfx('coin', CAM.x, CAM.z, .8, 1.3); }
  function swapSlot(i) { const sw = U.swap; if (!sw) return; if (sw.held) return swapPut(i, sw.held); sw.slot = sw.slot === i ? null : i; sfx('uiHover', CAM.x, CAM.z, .7); }
  function swapCard(k) { const sw = U.swap; if (!sw) return; if (sw.slot !== null) return swapPut(sw.slot, k); sw.held = sw.held === k ? null : k; sfx('uiHover', CAM.x, CAM.z, .7); }
  function goHome() { if (OD()) return OPENDAY.home(); if (!QZ.on) return; PAGES.confirm(tr('返回大廳？', 'BACK TO THE LOBBY?'), tr('今局會結束。答題紀錄、素材和等級都會保留。', 'This run ends. Your answers, materials and level are kept.'), tr('返回大廳', 'Leave'), tr('繼續戰鬥', 'Keep playing'), () => { closeSwap(); U.closeMenu(); QZ.leaveRun(); }); }
  function cycleSpeed() { G.speed = G.speed % 3 + 1; if (G.paused) G.paused = false; sfx('uiClick', CAM.x, CAM.z, .6); }
  function soundTap() { if (AU.ready && U.sndArmed) setMute(!AU.muted); }
  U.sawMonster = type => { CODEX.saw('m:' + type); if (G.seen[type]) return; G.seen[type] = 1; if (MON[type].tip && U.tips.length < 4) U.tips.push(type); };
  U.sawElite = k => { CODEX.saw('e:' + k); const key = 'elite:' + k; if (G.seen[key]) return; G.seen[key] = 1; if (U.tips.length < 5) U.tips.push(key); };
  U.keepAwake = () => { try { if (navigator.wakeLock && !document.hidden && (!U.wake || U.wake.released)) navigator.wakeLock.request('screen').then(w => { U.wake = w; }, () => {}); } catch (e) {} };
  U.dropTouches = () => { U.ptrs.clear(); U.gest = null; U.press = null; if (U.touch) U.inside = false; };
  function fixPageZoom() {
    const vv = window.visualViewport, m = document.getElementById('vp'); if (!vv || !m || Math.abs(vv.scale - 1) < .02) { U.vvN = 0; return; }
    const now = performance.now(); if (now - U.vvT < 250 || U.vvN > 12) return; U.vvT = now; U.vvN++;
    const c = 'width=device-width,initial-scale=1,minimum-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover';
    m.setAttribute('content', c + ',shrink-to-fit=no'); setTimeout(() => { m.setAttribute('content', c); try { window.scrollTo(0, 0); } catch (e) {} resizeRenderer(); }, 40);
  }
  function setMute(b) { AU.setMuted(b); try { localStorage.setItem('cinderwatch.muted', b ? '1' : '0'); } catch (e) {} }
  function fullscreenOK() { const d = document; return !!(d.fullscreenEnabled || d.webkitFullscreenEnabled) && !(window.navigator.standalone); }
  function isFull() { const d = document; return !!(d.fullscreenElement || d.webkitFullscreenElement); }
  function toggleFull() {
    const d = document, el = d.documentElement;
    try { if (isFull()) (d.exitFullscreen || d.webkitExitFullscreen).call(d); else { const r = (el.requestFullscreen || el.webkitRequestFullscreen).call(el, { navigationUI: 'hide' }); if (r && r.catch) r.catch(() => {}); } } catch (e) {}
  }
  function buzz(p) { if (U.touch && navigator.vibrate) { try { navigator.vibrate(p); } catch (e) {} } }
  function inRect(r, x, y, min = 0) {
    if (!r) return false; const m = min * (R.dpr || 1), mw = Math.max(0, m - r.w) / 2, mh = Math.max(0, m - r.h) / 2;
    return x >= r.x - mw && x <= r.x + r.w + mw && y >= r.y - mh && y <= r.y + r.h + mh;
  }
  function btnAt(x, y) { const m = U.touch ? 44 : 0; for (const b of U.btns) if (inRect(b, x, y, m)) return b; for (const b of U.hud) if (inRect(b, x, y, m)) return b; return null; }
  function hudAt(x, y) { return inRect(U.menuRect, x, y, 0); }
  function callWave() {
    touchInput(); const go = () => { if (callWaveEarly()) { sfx('uiClick', CAM.x, CAM.z, .8); buzz(10); return true; } sfx('uiDeny', CAM.x, CAM.z, .5); return false; };
    if (!QZ.on) return go();
    if (!(G.phase === 'play' && !G.spawning && !G.bossWave && G.nextIn > .4)) { sfx('uiDeny', CAM.x, CAM.z, .5); return false; }
    return QZ.ask({ zh: '提早召喚下一波（+' + Math.round(G.nextIn * 3) + ' 金幣）', en: 'Call the next wave early (+' + Math.round(G.nextIn * 3) + ' gold)', pref: 1, at: G.B.cave }, go);
  }
  function audioGesture() { if (!AU.ready) AU.unlock(); }
  function touchInput() { U.idle = 0; U.manual = true; }
  function toggleCommand() { if (QZ.on) { QZ.openPanel(); return; } U.setManual(!U.manual); U.idle = 0; sfx('uiClick', CAM.x, CAM.z, .8); }
  function deny() { U.deny = 1; sfx('uiDeny', CAM.x, CAM.z, .6); buzz([18, 40, 18]); }
  // Castle abilities (src/88-beacon.js CAST): tap a button to arm it (then tap the map), or drag from the
  // button onto the battlefield and let go. Dragging back onto the button or Esc cancels.
  function castBtn(id) {
    if (U.aim && U.aim.id === id) { U.aim = null; sfx('uiClick', CAM.x, CAM.z, .5); return; }
    if (!castReady(id)) { deny(); return; }
    U.aim = { id, drag: false }; U.menu = null; U.armed = null; sfx('uiHover', CAM.x, CAM.z, .8); buzz(8);
  }
  function aimPoint(sx, sy) {
    const B = G.B; if (!B) return null; const cam = R.cam; _o.set(sx / R.dw * 2 - 1, 1 - sy / R.dh * 2, -1).unproject(cam); cam.getWorldDirection(_d);
    if (_d.y > -.05) return null;
    let h = B.beacon.y - 1, x = 0, z = 0; for (let i = 0; i < 7; i++) { const t = (h - _o.y) / _d.y; x = _o.x + _d.x * t; z = _o.z + _d.z * t; h = B.heightAt(x, z); }
    return isFinite(x) && isFinite(z) ? { x, z } : null;
  }
  function aimRelease(x, y) {
    const a = U.aim; if (!a) return;
    if (U.hud.some(b => b.cast === a.id && inRect(b, x, y, U.touch ? 44 : 0))) { U.aim = null; sfx('uiClick', CAM.x, CAM.z, .5); return; }
    const pt = aimPoint(x, y);
    if (pt && castValid(a.id, pt.x, pt.z) && castFire(a.id, pt.x, pt.z)) { touchInput(); U.aim = null; buzz([20, 30, 40]); return; }
    deny(); if (a.drag) U.aim = null;
  }
  function setStrip(mesh, x0, z0, ux, uz, len, hw) {
    const P = mesh.geometry.attributes.position, a = P.array, H = G.B.heightAt, n = mesh.seg;
    for (let i = 0; i <= n; i++) { const d = len * i / n; for (let k = 0; k < 2; k++) { const o2 = k ? hw : -hw, x = x0 + ux * d - uz * o2, z = z0 + uz * d + ux * o2, o = (i * 2 + k) * 3; a[o] = x; a[o + 1] = H(x, z) + .12; a[o + 2] = z; } }
    P.needsUpdate = true; mesh.visible = true;
  }
  function aimPreview() {
    const M = [U.aimDisc, U.aimRing, U.aimReach, U.aimLine];
    if (U.aim && (G.phase !== 'play' || !G.B || !castOK(U.aim.id) || QZ.blocking())) U.aim = null;
    const a = U.aim; if (!a) { for (const m of M) m.visible = false; return; }
    const live = (U.gest && U.gest.mode === 'aim') || (!U.touch && U.inside), onBtn = U.hud.some(b => b.cast === a.id && inRect(b, U.mx, U.my, 0));
    const pt = live && !onBtn ? aimPoint(U.mx, U.my) : null, st = castStat(a.id), b = G.B.beacon;
    a.pt = pt; a.ok = !!pt && castValid(a.id, pt.x, pt.z); a.onBtn = onBtn;
    const c = castCol(), pulse = .5 + .5 * Math.sin(G.t * 7), col = a.ok ? (a.id === 'smog' ? [.5, 2.2, .45] : c) : [2.6, .3, .2];
    for (const m of M) { m.material.color.setRGB(col[0] * .7, col[1] * .7, col[2] * .7); m.visible = false; }
    if (a.id === 'lance') {
      if (pt) { const dx = pt.x - b.x, dz = pt.z - b.z, l = Math.hypot(dx, dz) || 1; setStrip(U.aimLine, b.x, b.z, dx / l, dz / l, st.len, st.w); U.aimLine.material.opacity = .32 + .18 * pulse; }
      return;
    }
    setRing(U.aimReach, b.x, b.z, st.reach, .08); U.aimReach.material.opacity = .2; U.aimReach.material.color.setRGB(c[0] * .5, c[1] * .5, c[2] * .5);
    if (!pt) return;
    setRing(U.aimRing, pt.x, pt.z, st.r - .14, .14); U.aimRing.material.opacity = .55 + .3 * pulse;
    setRing(U.aimDisc, pt.x, pt.z, 0, st.r); U.aimDisc.material.opacity = .16 + .06 * pulse;
  }
  // Toxic smoke on the ground: a green disc and edge for each cloud while it lasts.
  function zonePreview() {
    const Q = G.phase === 'play' && G.B ? CAST.clouds : [];
    U.zone.forEach(([d, r], i) => {
      const q = Q[i]; if (!q) { d.visible = false; r.visible = false; return; }
      const a = sat(Math.min((q.T - q.t) / .25, q.t / .6)), pulse = .5 + .5 * Math.sin(G.t * 4 + i);
      setRing(d, q.x, q.z, 0, q.r); d.material.opacity = (.2 + .07 * pulse) * a;
      setRing(r, q.x, q.z, q.r - .13, .13); r.material.opacity = (.5 + .2 * pulse) * a;
    });
  }
  U.castBtn = castBtn; U.aimPoint = aimPoint;
  // In learning mode each command first waits on a question (QZ.ask); the checks up front keep
  // students from answering for a command that could not happen anyway.
  function doBuild(pad, kind) {
    touchInput(); const go = () => { if (buildTower(pad, kind, true)) { sfx('uiClick', pad.x, pad.z, .8); buzz(12); U.menu = null; U.armed = null; return true; } deny(); return false; };
    if (!QZ.on && !OD()) return go();
    if (pad.tower || G.gold < tcost(kind, 0) || G.phase !== 'play') { deny(); return false; }
    U.menu = null; U.armed = null;
    return QZ.ask({ zh: '建造' + QZ.tower(kind, 0) + '（' + tcost(kind, 0) + ' 金幣）', en: 'Build a ' + QZ.tower(kind, 1) + ' (' + tcost(kind, 0) + ' gold)', pref: 1, at: pad }, go);
  }
  function doUpgrade(t) {
    const go = () => { if (upgradeTower(t, true)) { sfx('uiClick', t.x, t.z, .8); buzz(12); U.menu = null; return true; } deny(); return false; };
    if (!QZ.on && !OD()) return go();
    if (!t || t.lvl >= (OD() ? OPENDAY.MAXLV : TOWER_MAX) || t.state !== 'active' || G.phase !== 'play' || G.gold < tcost(t.kind, t.lvl + 1) || !matOK(matNeed(t.kind, t.lvl + 1))) { deny(); if (t && t.lvl < TOWER_MAX && !matOK(matNeed(t.kind, t.lvl + 1))) UI.floatText(t.x, t.y + towerTop(t) + .8, t.z, tr('需要', 'Needs ') + matText(matNeed(t.kind, t.lvl + 1)), '#ff9a7a', 0, 0); return false; }
    U.menu = null;
    return QZ.ask({ zh: '升級' + QZ.tower(t.kind, 0) + '至第 ' + (t.lvl + 2) + ' 級（' + tcost(t.kind, t.lvl + 1) + ' 金幣）', en: 'Upgrade the ' + QZ.tower(t.kind, 1) + ' to level ' + (t.lvl + 2) + ' (' + tcost(t.kind, t.lvl + 1) + ' gold)', pref: t.lvl >= 2 ? 3 : 2, at: t }, go);
  }
  function doSell(t) {
    const go = () => { if (sellTower(t)) { U.menu = null; return true; } return false; };
    if (!QZ.on) return go();
    if (!t || !t.alive || G.phase !== 'play') return false;
    U.menu = null; const refund = Math.round(t.spent * .6);
    return QZ.ask({ zh: '出售' + QZ.tower(t.kind, 0) + '（退回 ' + refund + ' 金幣）', en: 'Sell the ' + QZ.tower(t.kind, 1) + ' (+' + refund + ' gold)', pref: 1, at: { x: t.x, y: t.y, z: t.z } }, go);
  }
  const TM_NAME = { first: ['最前面', 'First'], strong: ['最強', 'Strongest'], weak: ['最弱', 'Weakest'], near: ['最近', 'Nearest'] };
  function tmodeName(m) { const n = TM_NAME[m || 'first']; return tr(n[0], n[1]); }
  function cycleTarget(t) { if (!t || !TARGETABLE.has(t.kind)) return; t.tmode = TARGET_MODES[(TARGET_MODES.indexOf(t.tmode || 'first') + 1) % TARGET_MODES.length]; sfx('uiClick', t.x, t.z, .7); UI.floatText(t.x, t.y + towerTop(t) + .6, t.z, tmodeName(t.tmode), '#ffd9a8', 0, 0); }
  function doUlt(t) {
    touchInput(); const go = () => { if (fireUlt(t)) { buzz([20, 30, 40]); U.menu = null; return true; } deny(); return false; };
    if (!QZ.on) return go();
    const k = ultKey(t); if (!ultReady(t) || G.phase !== 'play' || (ULT_NEEDS_FOES[k] && !ultTargets(t, 1.3).length)) { deny(); return false; }
    U.menu = null;
    return QZ.ask({ zh: '發動絕技：' + ULT[k].zh, en: 'Ultimate: ' + ULT[k].en, pref: 2, at: t }, go);
  }
  function doWeak() { if (!weakAvailable()) { deny(); return false; } sfx('uiClick', CAM.x, CAM.z, .8); return tryWeak(); }
  U.doWeak = doWeak;
  function doRepair(t) {
    const go = () => { if (repairTower(t)) { U.goldShown = Math.min(U.goldShown, G.gold); buzz(12); U.menu = null; return true; } deny(); return false; };
    if (!QZ.on) return go();
    if (!needsRepair(t) || G.phase !== 'play' || G.gold < repairCost(t)) { deny(); return false; }
    U.menu = null; const c = repairCost(t);
    return QZ.ask({ zh: '修理' + QZ.tower(t.kind, 0) + '（' + c + ' 金幣）', en: 'Repair the ' + QZ.tower(t.kind, 1) + ' (' + c + ' gold)', pref: 1, at: t }, go);
  }
  function pickKind(kind) {
    touchInput();
    if (U.menu && U.menu.pad && !U.menu.pad.tower) { doBuild(U.menu.pad, kind); return; }
    if (U.hover && !U.hover.tower) { doBuild(U.hover.pad, kind); return; }
    if (U.gp.active && U.gp.sel >= 0 && !G.B.pads[U.gp.sel].tower) { doBuild(G.B.pads[U.gp.sel], kind); return; }
    U.armed = U.armed === kind ? null : kind; U.menu = null; sfx('uiHover', CAM.x, CAM.z, .7);
  }
  function pickPad(mx, my) {
    if (!G.B || G.phase !== 'play') return null;
    const cam = R.cam; _o.set(mx / R.dw * 2 - 1, 1 - my / R.dh * 2, -1).unproject(cam); cam.getWorldDirection(_d);
    let best = null, bd = 1e9; const slop = U.touch ? clamp(24 * (R.viewW || 40) / (R.cssW || 800), 1.55, 2.3) : 1.55;
    for (const pad of G.B.pads) {
      const top = pad.tower ? Math.min(4.2, towerTop(pad.tower)) : .1;
      for (let h = 0; h <= top; h += .6) {
        const t = (pad.y + h - _o.y) / _d.y, x = _o.x + _d.x * t, z = _o.z + _d.z * t, d = Math.hypot(x - pad.x, z - pad.z), r = h === 0 ? slop : slop - .55;
        if (d < r && d + h * .01 < bd) { bd = d; best = pad; }
      }
    }
    return best ? { pad: best, tower: best.tower } : null;
  }
  function onTap(x, y, held) {
    const now = performance.now();
    const b = held && inRect(held, x, y, U.touch ? 44 : 8) ? held : btnAt(x, y); if (b) { if (!b.hud) touchInput(); b.fn(); return; }
    if (inRect(U.menuRect, x, y, 0)) return;
    const h = pickPad(x, y);
    if (h) {
      touchInput(); U.lastTap.t = -9;
      if (!h.tower && U.armed) { doBuild(h.pad, U.armed); return; }
      if (U.menu && U.menu.pad === h.pad) { U.menu = null; return; }
      U.menu = { pad: h.pad, tower: h.tower, t: 0, focus: 0, sel: null, sellArm: false }; U.armed = null; sfx('uiHover', h.pad.x, h.pad.z, .9); buzz(6); return;
    }
    if (U.menu || U.armed) { U.menu = null; U.armed = null; U.lastTap.t = -9; return; }
    if (now - U.lastTap.t < 330 && Math.hypot(x - U.lastTap.x, y - U.lastTap.y) < 40 * (R.dpr || 1)) { U.lastTap.t = -9; if (CAM.man && CAM.mzoom > 1.3) camReset(); else camZoomTo(Math.max(1.9, (CAM.man ? CAM.mzoom : CAM.zoom) * 1.6), x, y); }
    else { U.lastTap.t = now; U.lastTap.x = x; U.lastTap.y = y; }
  }
  function setRing(mesh, cx, cz, radius, width) {
    const P = mesh.geometry.attributes.position, a = P.array, H = G.B.heightAt, n = mesh.seg;
    for (let i = 0; i <= n; i++) { const t = i / n * TAU, c = Math.cos(t), s = Math.sin(t); for (let k = 0; k < 2; k++) { const r = radius + (k ? width : 0), x = cx + c * r, z = cz + s * r, o = (i * 2 + k) * 3; a[o] = x; a[o + 1] = H(x, z) + .1; a[o + 2] = z; } }
    P.needsUpdate = true; mesh.visible = true;
  }
  function pollGamepad(dt) {
    const pads = navigator.getGamepads ? navigator.getGamepads() : []; let gp = null; for (const p of pads) if (p && p.connected) { gp = p; break; }
    if (!gp || !G.B || G.phase !== 'play' || QZ.blocking()) return;
    const st = U.gp, b = i => !!(gp.buttons[i] && gp.buttons[i].pressed), was = i => !!st.prev[i], hit = i => b(i) && !was(i);
    let ax = (Math.abs(gp.axes[0]) > .5 ? Math.sign(gp.axes[0]) : 0) + (b(15) ? 1 : 0) - (b(14) ? 1 : 0), ay = (Math.abs(gp.axes[1]) > .5 ? Math.sign(gp.axes[1]) : 0) + (b(13) ? 1 : 0) - (b(12) ? 1 : 0);
    st.t -= dt;
    if ((ax || ay) && st.t <= 0) {
      st.t = .22; st.active = true; touchInput(); audioGesture();
      if (U.menu) { const n = U.btns.length || 1; U.menu.focus = ((U.menu.focus + (ax || ay)) % n + n) % n; sfx('uiHover', CAM.x, CAM.z, .6); }
      else {
        const P = G.B.pads; if (st.sel < 0) st.sel = 0; const cur = proj(P[st.sel].x, P[st.sel].y, P[st.sel].z); let best = -1, bs = 1e9;
        P.forEach((p, i) => { if (i === st.sel) return; const q = proj(p.x, p.y, p.z), dx = q.x - cur.x, dy = q.y - cur.y, along = dx * ax + dy * ay; if (along <= 4) return; const off = Math.abs(-dx * ay + dy * ax), sc = along + off * 2.2; if (sc < bs) { bs = sc; best = i; } });
        if (best >= 0) { st.sel = best; sfx('uiHover', CAM.x, CAM.z, .6); }
      }
    }
    if (!ax && !ay) st.t = 0;
    if (hit(0)) { touchInput(); audioGesture(); st.active = true; if (st.sel < 0) st.sel = 0; if (U.menu) { const bt = U.btns[U.menu.focus]; if (bt) bt.fn(); } else { const pad = G.B.pads[st.sel]; U.menu = { pad, tower: pad.tower, t: 0, focus: 0, sel: null, sellArm: false }; sfx('uiHover', pad.x, pad.z, .9); } }
    if (hit(1)) { U.closeMenu(); touchInput(); }
    if (hit(2)) { const pad = st.sel >= 0 ? G.B.pads[st.sel] : null; if (pad && pad.tower) { touchInput(); doUpgrade(pad.tower); } }
    if (hit(3) || hit(9)) callWave();
    for (let i = 0; i < 16; i++) st.prev[i] = b(i);
  }

  function update(dt) {
    U.idle += dt; U.moved += dt; U.hurt = Math.max(0, U.hurt - dt * 1.6); U.goldBump = Math.max(0, U.goldBump - dt * 5); U.deny = Math.max(0, U.deny - dt * 3); U.titleT += dt; U.slainBump = Math.max(0, U.slainBump - dt * 4);
    if (G.slain !== U.lastSlain) { U.lastSlain = G.slain; U.slainBump = 1; }
    { const dpr = R.dpr || 1, iw = n => PX.iconSize(n)[0], m3 = PX.measure('000'); let sc = Math.max(2, Math.round(clamp(Math.min(R.cssH / 430, R.cssW / 225), 1.6, 4) * dpr));
      let st = 4; for (const [ic, v] of [['flame', G.lives], ['coin', Math.floor(U.goldShown)], ['skull', G.slain]].concat(QZ.on ? [['star', QZ.run.right + '/' + QZ.run.asked]] : [])) st += iw(ic) + 8 + Math.max(PX.measure('' + v), m3);
      const cm = Math.max(iw('helm') + 3 + PX.measure('AI commander'), PX.measure(U.touch ? 'Tap a pad to play' : 'Click a pad to take over')) + 12, minS = Math.max(2, Math.ceil(1.3 * dpr));
      while (sc > minS && (st + cm + 13) * sc + R.safe[0] + R.safe[2] > R.dw) sc--;
      U.s = sc; }
    U.panning = !!(U.gest && U.gest.mode === 'pan');
    if (AU.ready && !U.ptrs.size) U.sndArmed = true;
    if (U.keys.size) { let kx = 0, ky = 0; for (const k of U.keys) { kx += PAN[k][0]; ky += PAN[k][1]; } if (kx || ky) { CAM.za = null; camPan(kx * R.dh * .9 * dt, ky * R.dh * .9 * dt); } }
    if (U.tip) { U.tip.t += dt; if (U.tip.t > 5.2) U.tip = null; } else if (U.tips.length && U.titleT > 7.5) U.tip = { type: U.tips.shift(), t: 0 };
    if (window.visualViewport && Math.abs(window.visualViewport.scale - 1) > .02) fixPageZoom();
    pollGamepad(dt);
    if (U.menu) { U.menu.t += dt; if ((U.menu.tower && !U.menu.tower.alive) || G.phase !== 'play') U.menu = null; else if (U.menu.pad.tower !== U.menu.tower) U.menu.tower = U.menu.pad.tower; }
    if (G.phase !== 'play') { U.armed = null; U.hover = null; }
    else U.hover = (U.inside && !U.touch && !U.hotBtn && !U.panning && !U.aim) ? pickPad(U.mx, U.my) : null;
    aimPreview(); zonePreview();
    if (U.goldShown > G.gold) U.goldShown = G.gold;
    if (!U.coins.length && U.goldShown < G.gold) U.goldShown = Math.min(G.gold, U.goldShown + Math.max(1, (G.gold - U.goldShown) * 6 * dt));
    const tgt = U.menu ? U.menu : (U.gp.active && U.gp.sel >= 0 && G.phase === 'play' ? { pad: G.B.pads[U.gp.sel], tower: G.B.pads[U.gp.sel].tower } : U.hover);
    if (tgt && G.B && G.phase === 'play') {
      const pad = tgt.pad, pulse = .5 + .5 * Math.sin(G.t * 5);
      setRing(U.padMesh, pad.x, pad.z, 1.5, .1); U.padMesh.material.opacity = .45 + .25 * pulse;
      let range = 0; if (tgt.tower) range = tgt.tower.range; else { const kind = (U.menu && (U.menu.sel || (U.hotBtn && U.hotBtn.kind))) || U.armed || (U.menu && U.btns[U.menu.focus] && U.gp.active && U.btns[U.menu.focus].kind) || 'archer'; range = towerRange(kind, 0); }
      setRing(U.rangeMesh, pad.x, pad.z, range, .07); U.rangeMesh.material.opacity = .34;
    } else { U.padMesh.visible = false; U.rangeMesh.visible = false; }
    R.canvas.style.cursor = U.aim && !U.hudHot ? 'crosshair' : U.panning ? 'grabbing' : (U.hotBtn || U.hover || U.hudHot) ? 'pointer' : 'default';
  }

  function draw() {
    const c = U.ctx, s = U.s, W = R.dw, H = R.dh, pad = 5 * s, LH = PX.LINE * s;
    c.clearRect(0, 0, W, H); U.btns.length = 0; let hot = null;
    if (QZ.inLobby() || OPENDAY.cover()) { U.hud.length = 0; return; }
    const pix = Math.max(1, Math.round(R.dh / R.ih));
    for (const b of G.hbars) {
      const p = proj(b.x, b.y, b.z), w = (b.boss ? 34 : b.tw ? 16 : b.man ? 8 : 9) * pix, h = (b.boss ? 2 : 1) * pix, x = Math.round(p.x - w / 2), y = Math.round(p.y);
      if (x < -w || x > W || y < 0 || y > H) continue;
      c.globalAlpha = b.f >= .999 ? .4 : .95;
      c.fillStyle = b.el || COLR.dark; c.fillRect(x - pix, y - pix, w + 2 * pix, h + 2 * pix); if (b.el) { c.fillStyle = COLR.dark; c.fillRect(x, y, w, h); }
      c.fillStyle = b.tw ? (b.down ? '#8a96b0' : b.f > .5 ? '#5fd38a' : b.f > .25 ? '#e0c040' : '#e04a32') : b.man ? '#7fb6ea' : b.burn ? '#ff9a3c' : (b.f > .5 ? '#d9a13c' : b.f > .25 ? '#e0762c' : '#e04a32'); c.fillRect(x, y, Math.max(pix, Math.round(w * b.f)), h);
      if (b.sh > 0) { c.fillStyle = '#9fd4ff'; c.fillRect(x, y - 2 * pix, Math.max(pix, Math.round(w * Math.min(1, b.sh))), pix); }
      if (b.hk > 0) { c.fillStyle = COLR.dark; c.fillRect(x - pix, y - 6 * pix, w + 2 * pix, 4 * pix); c.fillStyle = '#8ff4ff'; c.fillRect(x, y - 5 * pix, Math.max(pix, Math.round(w * b.hk)), 2 * pix); } // Crystal Husk bar (63-mods.js)
      c.globalAlpha = 1;
      if (b.boss) text(b.type ? QZ.mname(b.type) : b.name, p.x, y - LH - (b.hk > 0 ? 7 : 2) * pix, COLR.tx, { align: 'c', outline: COLR.dark });
    }
    const [iL, iT, iR, iB] = R.safe, Wr = W - iR, Hb = H - iB, tch = U.touch, mouse = U.inside && !tch && !U.panning;
    const over = (x, y, w, h) => mouse && U.mx >= x && U.mx <= x + w && U.my >= y && U.my <= y + h;
    const stats = [['flame', '' + G.lives, U.hurt > 0 ? COLR.red : COLR.tx], ['coin', '' + Math.floor(U.goldShown), U.deny > 0 ? COLR.red : (U.goldBump > 0 ? '#ffe2a0' : COLR.tx)], ['skull', '' + G.slain, U.slainBump > .5 ? '#ffffff' : COLR.tx]];
    if (QZ.on) stats.push(['star', QZ.run.right + '/' + QZ.run.asked, QZ.run.streak > 1 ? COLR.amber : COLR.tx]);
    let wS = pad; for (const st of stats) wS += PX.iconSize(st[0])[0] * s + 2 * s + Math.max(tw(st[1]), tw('000')) + 6 * s; wS += pad - 6 * s;
    const hS = 10 * s + pad * 2 - 2 * s, x0 = 5 * s + iL, y0 = 5 * s + iT + U.insetTop;
    plate(x0, y0, wS, hS, U.hurt > 0 ? { bd: COLR.red } : {});
    let x = x0 + pad; const goldPos = { x: 0, y: 0 };
    U.hud.length = 0; U.hudHot = false;
    for (const st of stats) {
      const [iw, ih] = PX.iconSize(st[0]); const iy = y0 + Math.round((hS - ih * s) / 2);
      if (st[0] === 'star') { const r = { id: 'quiz', x: x - 3 * s, y: y0, w: x0 + wS - x + 3 * s, h: hS, fn: QZ.openPanel, hud: true }; U.hud.push(r); if (over(r.x, r.y, r.w, r.h)) U.hudHot = true; }
      PX.icon(c, st[0], x, iy, s, st[0] === 'flame' ? .55 + .45 * (G.lives / G.maxLives) : 1); if (st[0] === 'coin') { goldPos.x = x + iw * s / 2; goldPos.y = iy + ih * s / 2; }
      x += iw * s + 2 * s; text(st[1], x, y0 + Math.round((hS - LH) / 2) + s, st[2]); x += Math.max(tw(st[1]), tw('000')) + 6 * s;
    }
    const wn = (QZ.on ? tr('第 ' + (G.level + 1) + ' 層 · ', 'Floor ' + (G.level + 1) + ' · ') : '') + tr('第 ' + Math.max(1, waveNumber()) + ' 波', 'Wave ' + Math.max(1, waveNumber())), callable = G.phase === 'play' && !G.spawning && !G.bossWave && G.nextIn > .4 && !OD();
    let sub, frac = -1;
    if (G.phase === 'play') { if (!G.spawning && !G.bossWave && G.nextIn > 0) { sub = callable && (tch || over(U.waveRect ? U.waveRect.x : -1, U.waveRect ? U.waveRect.y : -1, U.waveRect ? U.waveRect.w : 0, U.waveRect ? U.waveRect.h : 0)) ? (tch ? tr('點擊召喚 · +', 'Tap to call · +') : tr('立即召喚 · +', 'Call now · +')) + Math.round(G.nextIn * 3) : tr('下一波：' + Math.ceil(G.nextIn) + ' 秒', 'Next wave in ' + Math.ceil(G.nextIn)); frac = 1 - G.nextIn / 6.5; } else { const n = G.mons.length + G.queue.length; sub = tr('路上 ' + n + ' 隻', n + ' on the road'); } }
    else sub = G.phase === 'defeat' ? tr('烽火熄滅了', 'The fire has died') : G.phase === 'clear' ? tr('首領已被擊倒', 'Boss defeated') : tr('新戰場即將出現', 'A new pass awaits');
    const bw = PX.iconSize('banner')[0] * s, wW = Math.max(bw + 3 * s + tw(wn), tw(sub), tw(tr('下一波：0 秒', 'Next wave in 0')), tw(tr('點擊召喚 · +00', 'Tap to call · +00'))) + pad * 2 + 4 * s, hW = LH * 2 + pad * 2 + s;
    const you = U.playerActive(), ct = QZ.on ? tr('學習模式', 'Learning mode') : you ? tr('由你指揮', 'You command') : tr('AI 指揮官', 'AI commander'), cs = QZ.on ? (tch ? tr('點擊選課題', 'Tap for topics') : tr('Q：課題及進度', 'Q: topics, progress')) : tch ? (you ? tr('點擊交給 AI', 'Tap for the AI') : tr('點擊塔位開始', 'Tap a pad to play')) : (you ? tr('點擊交給 AI', 'Click here for the AI') : tr('點擊塔位接手', 'Click a pad to take over'));
    const ic = you ? 'hand' : 'helm', icw = PX.iconSize(ic)[0] * s, cW = Math.max(icw + 3 * s + tw(ct), tw(cs)) + pad * 2 + 2 * s, xc = Wr - cW - 5 * s, g3 = 3 * s;
    const xw = Math.round(W / 2 - wW / 2);
    let yc = y0, yw = y0;
    if (xc < x0 + wS + g3) yc = y0 + hS + g3;
    if (xw < x0 + wS + g3 || (yc === y0 && xw + wW > xc - g3) || yc !== y0) yw = Math.max(y0 + hS, yc + (yc === y0 || xw + wW > xc - g3 ? hW : 0)) + g3;
    const topH = Math.max(y0 + hS, yc + hW, yw + hW) - y0; R.hudTop = y0 + topH;
    const hotW = callable && over(xw, yw, wW, hW); U.waveRect = callable ? { id: 'wave', x: xw, y: yw, w: wW, h: hW, hot: hotW, fn: callWave, hud: true } : null; if (callable) U.hud.push(U.waveRect); if (hotW) U.hudHot = true;
    plate(xw, yw, wW, hW, hotW ? { bd: COLR.bdHi, bg: COLR.bg2 } : callable && tch ? { bd: '#8a6a3a' } : {});
    const tx0 = Math.round(W / 2 - (bw + 3 * s + tw(wn)) / 2);
    PX.icon(c, 'banner', tx0, yw + pad - s, s); text(wn, tx0 + bw + 3 * s, yw + pad, COLR.amber);
    text(sub, W / 2, yw + pad + LH + s, callable && (tch || hotW) ? COLR.tx : COLR.dim, { align: 'c' });
    if (frac >= 0) { c.fillStyle = '#2a2620'; c.fillRect(xw + 3 * s, yw + hW - 3 * s, wW - 6 * s, s); c.fillStyle = COLR.amber; c.fillRect(xw + 3 * s, yw + hW - 3 * s, Math.round((wW - 6 * s) * sat(frac)), s); }
    // Next-wave preview: a chip per monster kind (codex portrait once seen, else its name) and a count.
    U.peekRect = null;
    if (G.phase === 'play' && !G.spawning && G.nextIn > 0 && (!U.menu || tch === false)) {
      const grp = peekWave();
      if (grp && grp.length) {
        const ch = 15 * s, gap = 2 * s, items = grp.slice(0, 7).map(g => { const im = CODEX.img('m:' + g.type), nm = QZ.mname(g.type), lab = '×' + g.n; return { g, im, nm, lab, w: (im ? ch : tw(nm) + 4 * s) + tw(lab) + 5 * s }; });
        const maxW = Wr - iL - 8 * s, more = { g: { type: null }, w: tw('+00') + 4 * s, lab: '' }; let W2 = items.reduce((a, b) => a + b.w, 0) + gap * (items.length - 1), cut = 0;
        while (W2 > maxW && items.length > 1) { const it = items.pop(); cut += it.g.n; W2 -= it.w + gap; if (!more.on) { more.on = true; W2 += more.w + gap; } }
        if (cut) { more.lab = '+' + cut; items.push(more); }
        const yp = yw + hW + 2 * s, xp = Math.round(W / 2 - W2 / 2); let x = xp, hotIt = null;
        U.peekRect = { x: xp, y: yp, w: W2, h: ch };
        for (const it of items) {
          if (!it.g.type) { plate(x, yp, it.w, ch, { bd: '#4a4236', bg: 'rgba(12,13,20,0.88)' }); text(it.lab, x + 2 * s, yp + Math.round((ch - LH) / 2) + s, COLR.dim); x += it.w + gap; continue; }
          const d = MON[it.g.type], bd = d.boss ? COLR.ember : d.fly ? '#6aa6e8' : d.armor || d.cat === 'armor' ? '#9aa3b0' : '#4a4236', hot = over(x, yp, it.w, ch);
          plate(x, yp, it.w, ch, { bd: hot ? COLR.bdHi : bd, bg: 'rgba(12,13,20,0.88)' });
          let tx = x + 2 * s;
          if (it.im) { let img = U.imgs[it.g.type]; if (!img) { img = U.imgs[it.g.type] = new Image(); img.src = it.im; } if (img.complete) c.drawImage(img, x + s, yp + s, ch - 2 * s, ch - 2 * s); tx = x + ch + s; }
          else { text(it.nm, tx, yp + Math.round((ch - LH) / 2) + s, d.boss ? '#ffb08a' : COLR.tx); tx += tw(it.nm) + 2 * s; }
          text(it.lab, tx, yp + Math.round((ch - LH) / 2) + s, COLR.amber);
          if (hot) hotIt = { it, x };
          x += it.w + gap;
        }
        if (hotIt && !tch) { const l = QZ.mname(hotIt.it.g.type) + ' · ' + QZ.mtip(hotIt.it.g.type), w = tw(l) + pad * 2, xx = clamp(Math.round(hotIt.x), 4 * s + iL, Wr - w - 4 * s); plate(xx, yp + ch + 2 * s, w, LH + pad, { bd: COLR.bdHi }); text(l, xx + pad, yp + ch + 2 * s + Math.round(pad / 2), COLR.tx); }
      }
    }
    if (!OD()) { const hotC = over(xc, yc, cW, hW); U.cmdRect = { id: 'cmd', x: xc, y: yc, w: cW, h: hW, hot: hotC, fn: toggleCommand, hud: true }; U.hud.push(U.cmdRect); if (hotC) U.hudHot = true;
    plate(xc, yc, cW, hW, hotC ? { bd: COLR.bdHi, bg: COLR.bg2 } : you ? { bd: COLR.bdHi } : {});
    PX.icon(c, ic, xc + pad, yc + pad - s, s); text(ct, xc + pad + icw + 3 * s, yc + pad, you ? COLR.amber : COLR.tx); text(cs, xc + pad, yc + pad + LH + s, COLR.dim); } else U.cmdRect = null;
    // Today's quests, tracked during a learning run.
    if (QZ.on && (G.phase === 'play' || G.phase === 'clear') && Wr - iL > 150 * s) {
      const ql = QUEST.roll().list.filter(q => !q.claimed), hd = tr('今日任務', "Today's quests");
      if (ql.length) {
        const rows = ql.map(q => [QUEST.text(q) + ' ' + q.n + '/' + q.goal, q.n >= q.goal, q.n / q.goal]); let qw = tw(hd); for (const r of rows) qw = Math.max(qw, tw(r[0]) + (r[1] ? 9 * s : 0)); qw += pad * 2;
        const qh = pad * 2 + LH + rows.length * (LH + 4 * s), qx = Wr - qw - 5 * s, qy = yc + hW + g3;
        if (qy + qh < Hb * .6) {
          plate(qx, qy, qw, qh, { bd: rows.some(r => r[1]) ? '#e8b04a' : '#5a4a6a' }); text(hd, qx + pad, qy + pad - s, COLR.amber);
          rows.forEach((r, i) => { const ry = qy + pad + LH + i * (LH + 4 * s); text(r[0], qx + pad, ry, r[1] ? '#9fe8b0' : COLR.tx); if (r[1]) PX.icon(c, 'star', qx + qw - pad - 8 * s, ry, s); c.fillStyle = '#2a2620'; c.fillRect(qx + pad, ry + LH, qw - pad * 2, s); c.fillStyle = r[1] ? '#9fe8b0' : COLR.amber; c.fillRect(qx + pad, ry + LH, Math.round((qw - pad * 2) * sat(r[2])), s); });
        }
      }
    }
    { const wl = wxLabel(), ww = tw(wl) + pad * 2, hh = LH + pad * 2 - s; let wy = y0 + hS + g3; if (wl && x0 + ww < W - 10 * s && (yw >= wy + hh + g3 || xw >= x0 + ww + g3) && (yc >= wy + hh + g3 || xc >= x0 + ww + g3)) { plate(x0, wy, ww, hh, { bd: '#3a4a66' }); text(wl, x0 + pad, wy + pad - s, '#b8d4ff'); wy += hh + g3; }
      // Environs: the rule of an active map event (flood, frozen stream, dust, oil) under the weather (89n-environs.js).
      for (const [el, ec] of envLabels()) { const ew = tw(el) + pad * 2; if (x0 + ew < W - 10 * s && (yw >= wy + hh + g3 || xw >= x0 + ew + g3) && (yc >= wy + hh + g3 || xc >= x0 + ew + g3)) { plate(x0, wy, ew, hh, { bd: ec }); text(el, x0 + pad, wy + pad - s, '#d8ecff'); wy += hh + g3; } }
      // Materials carried this run.
      U.matPos = U.matPos || {}; U.matBump = Math.max(0, (U.matBump || 0) - R.frameDt * 4);
      if (MAT_KEYS.some(k => G.mats[k] > 0) || SHOW.fly.length) { let mw = pad; for (const k of MAT_KEYS) mw += PX.iconSize(MATS[k].icon)[0] * s + 2 * s + tw('' + G.mats[k]) + 5 * s; mw += pad - 5 * s; if (x0 + mw < xw - g3 || wy >= yw + hW) { const bump = Math.round(U.matBump * 2 * s); plate(x0, wy - bump, mw, hh + bump, { bd: U.matBump > .1 ? '#9fd0ff' : '#4a5a7a' }); let mx = x0 + pad; for (const k of MAT_KEYS) { const [iw, ih] = PX.iconSize(MATS[k].icon); PX.icon(c, MATS[k].icon, mx, wy + Math.round((hh - ih * s) / 2), s, G.mats[k] ? 1 : .35); U.matPos[k] = [mx + iw * s / 2, wy + hh / 2]; mx += iw * s + 2 * s; text('' + G.mats[k], mx, wy + pad - s, G.mats[k] ? COLR.tx : COLR.dim); mx += tw('' + G.mats[k]) + 5 * s; } wy += hh + g3; } }
      // Equipped artifacts (hover for what they do).
      if (META.D.equip.length && G.phase !== 'rise') { const n = META.D.equip.length, cell = 13 * s, aw = pad * 2 + n * cell + (n - 1) * 2 * s; if (x0 + aw < xw - g3 || wy >= yw + hW) { plate(x0, wy, aw, hh, { bd: '#6a5a8a' }); META.D.equip.forEach((id, i) => { const A = ARTS[id], [iw, ih] = PX.iconSize(A[1]), ax = x0 + pad + i * (cell + 2 * s); c.fillStyle = RAR_COL[A[0]]; c.fillRect(ax, wy + hh - pad + s, cell, s); PX.icon(c, A[1], ax + Math.round((cell - iw * s) / 2), wy + Math.round((hh - ih * s) / 2) - s, s); if (over(ax, wy, cell, hh) && !tch) { const l = tr(A[2] + '：' + A[4], A[3] + ': ' + A[5]), lw = tw(l) + pad * 2; plate(x0, wy + hh + g3, lw, hB, { bd: RAR_COL[A[0]] }); text(l, x0 + pad, wy + hh + g3 + pad - s, COLR.tx); } }); } }
    }
    // Picked-up materials fly to their counter.
    for (let i = SHOW.fly.length - 1; i >= 0; i--) { const f = SHOW.fly[i]; f.t += R.frameDt; const to = U.matPos && U.matPos[f.k]; if (!to) { if (f.t > 1) SHOW.fly.splice(i, 1); continue; } if (!f.sx) { const p = proj(f.x, f.y, f.z); f.sx = p.x; f.sy = p.y; } const u = sat(f.t / .75), e = u * u * (3 - 2 * u), cx = (f.sx + to[0]) / 2, cy = Math.min(f.sy, to[1]) - 60 * s, a = 1 - e; const px = a * a * f.sx + 2 * a * e * cx + e * e * to[0], py = a * a * f.sy + 2 * a * e * cy + e * e * to[1], ic = MATS[f.k].icon, [iw, ih] = PX.iconSize(ic); PX.icon(c, ic, Math.round(px - iw * s), Math.round(py - ih * s), s * 2); if (u >= 1) { SHOW.fly.splice(i, 1); U.matBump = 1; sfx('coin', CAM.x, CAM.z, .5, 1.4); } }
    const dpr = R.dpr || 1, hB = LH + pad * 2 - s, zb = tch || OD() ? Math.max(22 * s, Math.round((OD() ? 48 : 40) * dpr)) : hB, yB = Hb - zb - 5 * s; let tipB = null;
    const sq = (id, x, w, fn, tip, icon, on) => {
      const r = { id, x, y: yB, w, h: zb, fn, hud: true }, hot = over(x, yB, w, zb), down = U.press === id, dy = down ? s : 0; U.hud.push(r); if (hot) { U.hudHot = true; tipB = { x: x + w / 2, tip }; }
      plate(x, yB + dy, w, zb, hot || down ? { bd: COLR.bdHi, bg: COLR.bg2 } : on ? { bd: '#8a6a3a' } : {}); icon(x, yB + dy, hot || down); return r;
    };
    const glyph = (g, col) => (x, y) => { const k = Math.max(s, Math.floor(zb / 10)); PX.text(c, g, x + zb / 2, y + Math.round(zb / 2 - 3.5 * k), k, col, { align: 'c' }); };
    const label = (t, col) => (x, y) => { const k = Math.max(s, Math.floor(zb / 15)); PX.text(c, t, x + zb / 2, y + Math.round((zb - PX.LINE * k) / 2) + k, k, col, { align: 'c' }); };
    const bars = (x, y) => { const u = zb / 18; c.fillStyle = COLR.tx; if (G.paused) { for (let i = 0; i < 4; i++) c.fillRect(Math.round(x + (6.5 + i * 1.5) * u), Math.round(y + (5 + i) * u), Math.ceil(1.5 * u), Math.round((8 - 2 * i) * u)); } else { c.fillRect(Math.round(x + 6 * u), Math.round(y + 5 * u), Math.round(2.2 * u), Math.round(8 * u)); c.fillRect(Math.round(x + 9.8 * u), Math.round(y + 5 * u), Math.round(2.2 * u), Math.round(8 * u)); } };
    const corners = (x, y) => { const u = Math.round(zb / 9), q = Math.round(zb / 5), f = isFull(); c.fillStyle = COLR.tx; for (const [ax, ay] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { const cx = x + (ax ? zb - q - u : q), cy = y + (ay ? zb - q - u : q), ix = f ? (ax ? -1 : 1) : (ax ? 1 : -1), iy = f ? (ay ? -1 : 1) : (ay ? 1 : -1); c.fillRect(cx, cy, u, u); c.fillRect(cx - ix * u, cy, u, u); c.fillRect(cx, cy - iy * u, u, u); } };
    const play = G.phase === 'play' || G.phase === 'defeat', nR = (fullscreenOK() && tch ? 3 : 2), rightW = nR * zb + (nR - 1) * g3;
    let xl = 5 * s + iL;
    if (QZ.on || OD()) { const house = (x, y, hot) => { const u = Math.max(1, Math.round(zb / 16)), cx = x + Math.round(zb / 2), b = y + Math.round(zb * .74); c.fillStyle = hot ? COLR.amber : COLR.tx; for (let i = 0; i < 5; i++) c.fillRect(cx - (i + 1) * u, b - 7 * u + i * u, (i + 1) * 2 * u, u); c.fillRect(cx - 4 * u, b - 2 * u, 8 * u, 2 * u); c.fillRect(cx - 4 * u, b - 3 * u, u, u); c.fillRect(cx + 3 * u, b - 3 * u, u, u); c.fillStyle = COLR.dark; c.fillRect(cx - u, b - 3 * u, 2 * u, 3 * u); }; sq('home', xl, zb, goHome, OD() ? tr('回到開始畫面', 'Back to the start') : tr('返回大廳', 'Back to the lobby'), house, false); xl += zb + g3; }
    sq('pause', xl, zb, togglePause, G.paused ? tr('繼續 (P)', 'Resume (P)') : tr('暫停 (P)', 'Pause (P)'), bars, G.paused); xl += zb + g3;
    if (!OD()) { sq('speed', xl, zb, cycleSpeed, tr('速度 (Tab)', 'Speed (Tab)'), label(G.speed + 'x', G.speed > 1 ? COLR.amber : COLR.tx), G.speed > 1); xl += zb + g3; }
    { const on = AU.ready && !AU.muted, icn = on ? 'sound' : 'mute', k = Math.max(s, Math.floor(zb / 14)), [iw2, ih2] = PX.iconSize(icn), lbl = tch ? tr('點擊開聲', 'Tap for sound') : tr('點擊開聲', 'Click for sound'), wl = iw2 * s + 3 * s + tw(lbl) + pad * 2;
      const wide = !AU.ready && xl + wl + g3 + rightW + 5 * s + iR <= W;
      U.soundRect = sq('sound', xl, wide ? wl : zb, soundTap, AU.ready ? (AU.muted ? tr('聲音已關 (M)', 'Sound is off (M)') : tr('聲音已開 (M)', 'Sound is on (M)')) : tr('聲音', 'Sound'), (x, y) => { if (wide) { PX.icon(c, icn, x + pad, y + Math.round((zb - ih2 * s) / 2), s, .85); text(lbl, x + pad + iw2 * s + 3 * s, y + Math.round((zb - LH) / 2) + s, COLR.tx); } else PX.icon(c, icn, x + Math.round((zb - iw2 * k) / 2), y + Math.round((zb - ih2 * k) / 2), k, AU.ready ? 1 : .8); }, !AU.ready);
      xl += (wide ? wl : zb) + g3; }
    let xr = Wr - 5 * s - zb; const cur = camZoomNow();
    if (nR === 3) { sq('full', xr, zb, toggleFull, tr('全螢幕', 'Full screen'), corners, false); xr -= zb + g3; }
    sq('zin', xr, zb, () => camZoomBy(1.5), tr('放大 (+)', 'Zoom in (+)'), glyph('+', cur < 2.99 ? COLR.tx : '#5a5448'), false); xr -= zb + g3;
    sq('zout', xr, zb, () => camZoomBy(1 / 1.5), tr('縮小 (-)', 'Zoom out (-)'), glyph('-', cur > camZoomMin() + .01 ? COLR.tx : '#5a5448'), false);
    let yUp = yB - g3, tipQ = null;
    // Quick bar: the six loadout towers (click to arm or build, keys 1-6), a swap button, and the boss
    // weak-point button while a boss is on the road. On narrow screens it sits one row up.
    U.qbarRect = null; U.weakRect = null;
    const qNarrow = (() => { const nq = QZ.loadout().length + 2, qw = Math.max(zb, 22 * s); return xr - xl - 2 * g3 < nq * qw + (nq + 1) * g3; })();
    if (G.phase === 'play' && G.B && !(qNarrow && U.menu)) {
      const ld = QZ.loadout(), nq = ld.length, qw = Math.max(zb, 22 * s), qh = Math.max(zb, 26 * s), wk = !OD() && weakAvailable(), nb = nq + (OD() ? 0 : 1) + (wk ? 1 : 0), swLbl = U.swap ? tr('完成', 'Done') : tr('換塔', 'Swap'), swW = OD() ? qw : Math.max(qw, tw(swLbl) + 2 * pad + Math.round(qw * .5)), wq = (nb - 1) * qw + swW + (nb - 1) * g3 + (wk ? 2 * g3 : 0);
      const fit = xr - g3 - xl - g3 >= wq, xq0 = fit ? Math.round(clamp((W - wq) / 2, xl + g3, xr - g3 - wq)) : Math.round(clamp((W - wq) / 2, 4 * s + iL, Wr - wq - 4 * s)), yq = fit ? yB + zb - qh : yB - g3 - qh;
      U.qbarRect = { x: xq0, y: yq, w: wq, h: qh };
      const qb = (id, x, w, fn, tip, on, draw, bd) => { const r = { id, x, y: yq, w, h: qh, fn, hud: true }, hot = over(x, yq, w, qh), dn = U.press === id, dy = dn ? s : 0; U.hud.push(r); if (hot) { U.hudHot = true; tipQ = { x: x + w / 2, tip }; } plate(x, yq + dy, w, qh, hot || dn ? { bd: COLR.bdHi, bg: COLR.bg2 } : on ? { bd: '#e8b04a', bg: '#2a2418' } : bd ? { bd } : {}); draw(x, yq + dy, hot); };
      const sw = U.swap, now = performance.now(), blink = .5 + .5 * Math.sin(now / 160);
      ld.forEach((k, i) => {
        const x = xq0 + i * (qw + g3), cost = tcost(k, 0), can = G.gold >= cost, d = TOWER[k], target = sw && (sw.held || sw.slot === i), fl = sw && sw.flash === i && now - sw.ft < 600;
        qb('q' + i, x, qw, () => { if (U.swap) swapSlot(i); else pickKind(k); }, QZ.tname(k) + ' · ' + cost + (tch ? '' : ' [' + (i + 1) + ']'), U.armed === k || (sw && sw.slot === i), (x2, y2) => {
          const [iw, ih] = PX.iconSize(d.icon); PX.icon(c, d.icon, x2 + Math.round((qw - iw * s) / 2), y2 + 2 * s, s, can || sw ? 1 : .4);
          text('' + cost, x2 + qw / 2, y2 + qh - LH - s, can ? COLR.amber : COLR.red, { align: 'c' });
          if (!tch || sw) text('' + (i + 1), x2 + 2 * s, y2 + s, sw ? COLR.amber : COLR.dim);
          if (fl) { c.globalAlpha = 1 - (now - sw.ft) / 600; c.fillStyle = '#ffe68a'; c.fillRect(x2, y2, qw, qh); c.globalAlpha = 1; }
          if (target) { c.globalAlpha = .45 + .55 * blink; c.fillStyle = '#e8b04a'; const u = s; c.fillRect(x2, y2, qw, 2 * u); c.fillRect(x2, y2 + qh - 2 * u, qw, 2 * u); c.fillRect(x2, y2, 2 * u, qh); c.fillRect(x2 + qw - 2 * u, y2, 2 * u, qh); c.globalAlpha = 1; }
          if (sw && sw.held) { const ax = x2 + Math.round(qw / 2), ay = y2 - 3 * s - Math.round(blink * 2 * s); c.fillStyle = '#ffd27a'; for (let r = 0; r < 4; r++) c.fillRect(ax - (4 - r) * s, ay - (4 - r) * s, (4 - r) * 2 * s, s); }
        }, target ? '#e8b04a' : null);
      });
      const xs = xq0 + nq * (qw + g3);
      if (!OD()) qb('qswap', xs, swW, () => { if (U.swap) closeSwap(); else openSwap(); }, sw ? tr('完成換塔 (Esc)', 'Done (Esc)') : tr('換塔：選擇出戰的 6 座塔', 'Swap: choose your 6 towers'), !!sw, (x2, y2) => {
        const u = Math.max(1, Math.round(qh / 18)), cx = x2 + pad + 4 * u, cy = y2 + Math.round(qh / 2); c.fillStyle = sw ? COLR.amber : COLR.tx;
        c.fillRect(cx - 4 * u, cy - 3 * u, 8 * u, u); c.fillRect(cx + 2 * u, cy - 5 * u, u, 5 * u); c.fillRect(cx + 3 * u, cy - 4 * u, u, 3 * u);
        c.fillRect(cx - 4 * u, cy + 2 * u, 8 * u, u); c.fillRect(cx - 3 * u, cy, u, 5 * u); c.fillRect(cx - 4 * u, cy + u, u, 3 * u);
        text(swLbl, cx + 6 * u, cy - Math.round(LH / 2) + s, sw ? COLR.amber : COLR.tx);
      }, sw ? '#e8b04a' : null);
      if (wk) {
        const xw2 = xs + swW + 3 * g3, pulse = .5 + .5 * Math.sin(G.t * 6); U.weakRect = { x: xw2, y: yq, w: qw, h: qh };
        qb('weak', xw2, qw, () => U.doWeak(), tr('弱點 [B]', 'Weak point [B]'), false, (x2, y2) => { c.globalAlpha = .25 + .35 * pulse; c.fillStyle = '#ff5040'; c.fillRect(x2 + s, y2 + s, qw - 2 * s, qh - 2 * s); c.globalAlpha = 1; const [iw, ih] = PX.iconSize('skull'), k2 = Math.max(s, Math.floor(qw / (iw + 4))); PX.icon(c, 'skull', x2 + Math.round((qw - iw * k2) / 2), y2 + Math.round((qh - ih * k2) / 2), k2, 1); }, '#ff6050');
      }
      yUp = Math.min(yUp, yq - g3);
      if (sw) {
        // The swap panel: every tower you own as a card (icon + name); the ones in the bar carry their slot number.
        const all = ALL_KINDS.filter(k => QZ.unlocked(k)), nameW = Math.max(...all.map(k => tw(QZ.tname(k)))), cw = Math.max(Math.round(qw * 1.3), nameW + 4 * s), ch = qh + LH + s;
        const cols = Math.max(1, Math.min(all.length, Math.floor((Wr - iL - 2 * pad - 8 * s + g3) / (cw + g3)))), rows = Math.ceil(all.length / cols);
        const focus = sw.held || (sw.slot !== null ? ld[sw.slot] : null) || (U.swapHover && all.includes(U.swapHover) ? U.swapHover : null);
        const head = sw.held ? tr('放到哪一格？點下面的格', 'Put it where? Tap a slot below') : sw.slot !== null ? tr('第 ' + (sw.slot + 1) + ' 格換成哪座塔？', 'Which tower for slot ' + (sw.slot + 1) + '?') : tr('換塔：先點一座塔', 'Swap: pick a tower');
        let info = focus ? QZ.tname(focus) + ' ' + tcost(focus, 0) + '：' + QZ.tdesc(focus).join(' ') : tr('下面的 6 格就是建塔時可選的塔', 'The 6 slots below are what you can build');
        const doneL = tr('完成', 'Done'), doneW = tw(doneL) + 4 * pad, hdrH = LH * 2 + 8 * s, maxW = Wr - iL - 8 * s;
        const pw = Math.min(maxW, Math.max(cols * (cw + g3) - g3, tw(head) + doneW + 2 * pad, tw(info)) + 2 * pad), ph = hdrH + rows * (ch + g3) - g3 + 3 * pad;
        if (tw(info) > pw - 2 * pad) { while (info.length > 4 && tw(info + '..') > pw - 2 * pad) info = info.slice(0, -1); info += '..'; }
        const px2 = Math.round(clamp((W - pw) / 2, 4 * s + iL, Wr - pw - 4 * s)), py2 = yUp - ph - 6 * s; plate(px2, py2, pw, ph, { bd: '#e8b04a' });
        text(head, px2 + pad, py2 + pad, COLR.amber); text(info, px2 + pad, py2 + pad + LH + 5 * s, focus ? COLR.tx : COLR.dim);
        { const bx = px2 + pw - pad - doneW, by = py2 + pad - s, bh = LH + 4 * s, hotD = over(bx, by, doneW, bh); U.hud.push({ id: 'swdone', x: bx, y: by, w: doneW, h: bh, hud: true, fn: closeSwap }); if (hotD) U.hudHot = true; plate(bx, by, doneW, bh, hotD ? { bd: COLR.bdHi, bg: COLR.bg2 } : { bd: '#e8b04a', bg: '#2a2418' }); text(doneL, bx + doneW / 2, by + 2 * s, COLR.amber, { align: 'c' }); }
        U.swapHover = null;
        all.forEach((k, j) => {
          const held = sw.held === k, x = px2 + pad + (j % cols) * (cw + g3), y = py2 + pad + hdrH + Math.floor(j / cols) * (ch + g3) - (held ? 2 * s : 0), d = TOWER[k], inL = ld.indexOf(k), hot = over(x, y, cw, ch);
          U.hud.push({ id: 'pk' + k, x, y, w: cw, h: ch, hud: true, fn: () => swapCard(k) }); if (hot) { U.hudHot = true; U.swapHover = k; }
          plate(x, y, cw, ch, held ? { bd: '#ffe68a', bg: '#3a2c14' } : hot ? { bd: COLR.bdHi, bg: COLR.bg2 } : sw.slot !== null && inL === sw.slot ? { bd: '#e8b04a' } : {});
          const [iw] = PX.iconSize(d.icon); PX.icon(c, d.icon, x + Math.round((cw - iw * s) / 2), y + 3 * s, s, 1);
          text(QZ.tname(k), x + cw / 2, y + ch - LH - 2 * s, held ? '#ffe68a' : COLR.tx, { align: 'c' });
          if (inL >= 0) { const bw = LH + 2 * s; c.fillStyle = '#e8b04a'; c.fillRect(x + cw - bw - s, y + s, bw, bw); text('' + (inL + 1), x + cw - s - bw / 2, y + 2 * s, '#1a1208', { align: 'c' }); }
        });
        U.hud.push({ id: 'swpanel', x: px2, y: py2, w: pw, h: ph, hud: true, fn: () => {} });
        yUp = py2 - g3;
      }
    } else if (!(qNarrow && U.menu) && U.swap) closeSwap();
    if (tipQ && !tch) { const w = tw(tipQ.tip) + pad * 2, x = clamp(Math.round(tipQ.x - w / 2), 4 * s + iL, Wr - w - 4 * s), y = (tipQ.y || yUp + g3) - g3 - hB; plate(x, y, w, hB, { bd: COLR.bdHi }); text(tipQ.tip, x + pad, y + pad - s, COLR.tx); }
    if (CAM.man && play) {
      const lbl = tr('跟隨戰況', 'Follow the fight'), w = tw(lbl) + pad * 2, fits = xr - g3 - w >= xl, xf2 = fits ? xr - g3 - w : Wr - w - 5 * s, yf = fits ? yB + Math.round((zb - hB) / 2) : yB - g3 - hB, hotF = over(xf2, yf, w, hB);
      plate(xf2, yf, w, hB, hotF ? { bd: COLR.bdHi, bg: COLR.bg2 } : { bd: '#8a6a3a' }); text(lbl, xf2 + pad, yf + pad - s, COLR.tx);
      U.followRect = { id: 'follow', x: xf2, y: yf, w, h: hB, hot: hotF, fn: () => { camReset(); sfx('uiClick', CAM.x, CAM.z, .6); }, hud: true }; U.hud.push(U.followRect); if (hotF) U.hudHot = true; if (!fits) yUp = yf - g3;
    } else U.followRect = null;
    // Castle abilities: a column at the right edge above the zoom buttons (and above the quick bar or the
    // follow button when they reach that far). Ready buttons glow; on cooldown a dark wipe drains with the seconds left.
    U.castRect = null;
    if (G.phase === 'play' && G.B && !U.swap && !OD()) {
      const ids = CAST.ids.filter(castOK);
      if (ids.length) {
        const cb = Math.max(tch ? Math.round(44 * dpr) : 0, zb, 26 * s), xcb = Wr - 5 * s - cb, qr = U.qbarRect, fr = U.followRect; let yb = yB - g3;
        if (qr && qr.x + qr.w > xcb - g3) yb = Math.min(yb, qr.y - g3);
        if (fr && fr.x + fr.w > xcb - g3 && fr.y < yB) yb = Math.min(yb, fr.y - g3);
        const top = yb - ids.length * cb - (ids.length - 1) * g3, now = performance.now(); U.castRect = { x: xcb, y: top, w: cb, h: yb - top }; U.castFl = U.castFl || {};
        let ctip = null;
        ids.forEach((id, i) => {
          const y = top + i * (cb + g3), st = castStat(id), cd = CAST.cd[id], rdy = cd <= 0, aim = !!U.aim && U.aim.id === id, hot = over(xcb, y, cb, cb), dn = U.press === 'cast' + id, dy = dn ? s : 0, nm = CAST.name[id], hex = id === 'smog' ? '#8fe06a' : '#ff9040';
          U.hud.push({ id: 'cast' + id, cast: id, x: xcb, y, w: cb, h: cb, hud: true, fn: () => castBtn(id) }); if (hot) { U.hudHot = true; ctip = { y: y + cb / 2, tip: tr(nm[0], nm[1]) + ' [' + CAST.key[id] + '] · ' + tr('拖到戰場上施放', 'drag onto the field') }; }
          if (rdy && U.castFl[id] === false) U.castFl[id] = now; else if (!rdy) U.castFl[id] = false;
          plate(xcb, y + dy, cb, cb, aim ? { bd: '#ffe68a', bg: '#3a2c14' } : hot || dn ? { bd: COLR.bdHi, bg: COLR.bg2 } : rdy ? { bd: hex } : {});
          if (rdy) { c.globalAlpha = aim ? .3 + .25 * Math.sin(G.t * 9) : .12 + .1 * Math.sin(G.t * 4 + i); c.fillStyle = aim ? '#ffd75a' : hex; c.fillRect(xcb + s, y + dy + s, cb - 2 * s, cb - 2 * s); c.globalAlpha = 1; }
          const [iw, ih] = PX.iconSize(CAST.icon[id]), k = Math.max(s, Math.floor((cb - 8 * s) / iw)); PX.icon(c, CAST.icon[id], xcb + Math.round((cb - iw * k) / 2), y + dy + Math.round((cb - ih * k) / 2), k, rdy ? 1 : .4);
          if (!rdy) {
            const f = sat(cd / st.cd), hh = Math.round((cb - 2 * s) * f); c.fillStyle = 'rgba(0,0,0,.6)'; c.fillRect(xcb + s, y + dy + s, cb - 2 * s, hh); c.fillStyle = hex; c.fillRect(xcb + s, y + dy + s + hh, cb - 2 * s, s);
            text('' + Math.ceil(cd), xcb + cb / 2, y + dy + Math.round((cb - LH) / 2) + s, COLR.tx, { align: 'c', outline: COLR.dark });
          }
          if (typeof U.castFl[id] === 'number' && now - U.castFl[id] < 500) { c.globalAlpha = 1 - (now - U.castFl[id]) / 500; c.fillStyle = '#ffe68a'; c.fillRect(xcb, y, cb, cb); c.globalAlpha = 1; }
          if (!tch) text(CAST.key[id], xcb + 2 * s, y + dy + s, rdy ? COLR.amber : COLR.dim);
        });
        if (ctip && !tch && !U.aim) { const w = tw(ctip.tip) + pad * 2; plate(xcb - g3 - w, Math.round(ctip.y - hB / 2), w, hB, { bd: COLR.bdHi }); text(ctip.tip, xcb - g3 - w + pad, Math.round(ctip.y - hB / 2) + pad - s, COLR.tx); }
        // While aiming: what to do next, next to the pointer (above the finger on touch).
        if (U.aim) {
          const a = U.aim, l = a.onBtn ? tr('放開即取消', 'Let go to cancel') : a.pt && !a.ok ? tr('太遠了', 'Too far') : a.drag || (U.gest && U.gest.mode === 'aim') ? tr('放開施放 · 拖回按鈕取消', 'Release to cast · back to cancel') : tch ? tr('點擊戰場施放', 'Tap the field to cast') : tr('點擊戰場施放 · Esc 取消', 'Click the field · Esc cancels'), w = tw(l) + pad * 2;
          const live = (U.gest && U.gest.mode === 'aim') || (!tch && U.inside), ax = live ? U.mx : xcb - g3 - w / 2, ay = live ? U.my - (tch ? 70 * dpr : 0) : top + cb / 2;
          const xx = clamp(Math.round(ax + (live && !tch ? 14 * s : -w / 2)), 2 * s + iL, Wr - w - 2 * s), yy = clamp(Math.round(ay + (live && !tch ? 12 * s : -hB / 2)), R.hudTop || 0, Hb - hB - 2 * s);
          plate(xx, yy, w, hB, { bd: a.pt && !a.ok ? COLR.red : '#ffe68a' }); text(l, xx + pad, yy + pad - s, a.pt && !a.ok ? '#ff9a7a' : '#ffe68a');
        }
      }
    }
    if (tipB && !tch) { const w = tw(tipB.tip) + pad * 2, x = clamp(Math.round(tipB.x - w / 2), 4 * s + iL, Wr - w - 4 * s); plate(x, yB - g3 - hB, w, hB, { bd: COLR.bdHi }); text(tipB.tip, x + pad, yB - g3 - hB + pad - s, COLR.tx); yUp = Math.min(yUp, yB - g3 - hB - g3); }
    const wrap = (str, maxW) => { const out = []; let cur2 = ''; const cjk = /[\u2e80-\uffff]/.test(str), sp = cjk ? '' : ' '; for (const wd of cjk ? [...str] : str.split(' ')) { const t = cur2 ? cur2 + sp + wd : wd; if (cur2 && tw(t) > maxW) { out.push(cur2); cur2 = wd; } else cur2 = t; } if (cur2) out.push(cur2); return out; };
    const boxW = Wr - iL - 10 * s;
    if (G.paused && !U.swap && !document.querySelector('.gp-pop')) { const k = s + 1, t1 = tr('暫停中', 'Paused'), w = PX.measure(t1) * k + pad * 4, h = PX.LINE * k + pad * 2; plate(Math.round(W / 2 - w / 2), yUp - h, w, h, { bd: COLR.bdHi }); PX.text(c, t1, W / 2, yUp - h + pad, k, COLR.amber, { align: 'c' }); yUp -= h + g3; }
    if (U.tip && !U.menu) {
      const ek = U.tip.type.startsWith('elite:') ? U.tip.type.slice(6) : null, d = ek ? { name: QZ.ename(ek), tip: QZ.etip(ek), boss: false } : { name: QZ.mname(U.tip.type), tip: QZ.mtip(U.tip.type), boss: MON[U.tip.type].boss }, a = sat(Math.min(U.tip.t * 4, (5.2 - U.tip.t) * 2)), head = (d.boss ? tr('首領：', 'Boss: ') : ek ? tr('精英：', 'Elite: ') : tr('新怪物：', 'New: ')) + d.name, lines = wrap(d.tip, Math.min(boxW - pad * 2, 46 * 6 * s));
      let w = tw(head); for (const l of lines) w = Math.max(w, tw(l)); w += pad * 2; const h = LH * (lines.length + 1) + pad * 2 - s, x = Math.round((iL + Wr - w) / 2), y = yUp - h;
      c.globalAlpha = a; plate(x, y, w, h, { bd: d.boss ? COLR.ember : '#8a6a3a' }); text(head, x + w / 2, y + pad - s, COLR.amber, { align: 'c' }); lines.forEach((l, k) => text(l, x + w / 2, y + pad - s + (k + 1) * LH, COLR.tx, { align: 'c' })); c.globalAlpha = 1; yUp = y - g3;
    } else {
      const first = U.titleT < 16, a = tch ? sat(Math.min(U.titleT - 7.2, first ? 1 : 3 - U.moved, U.manual && !first ? 0 : 1, 62 - U.titleT)) : sat(Math.min(U.titleT - 7.2, 3 - Math.min(U.moved, U.idle > 20 ? U.moved : 0) + (U.titleT < 18 ? 8 : 0)));
      if (a > .02 && !U.menu && !G.paused && !QZ.blocking() && !OD()) {
        const parts = QZ.lang !== 'en' ? (tch ? ['點擊塔位建塔', '拖曳移動視角', '雙指或雙擊縮放'] : ['點擊塔位建塔', '1-6 選塔', '空白鍵召喚下一波', '滾輪縮放，拖曳移動視角']) : tch ? ['Tap a pad to build', 'Drag to look around', 'Pinch or double-tap to zoom'] : ['Click a pad to build', '1-6 pick a tower', 'Space calls the next wave', 'Wheel zooms, drag moves the view'];
        let lines = [parts.join(' · ')]; if (tw(lines[0]) + pad * 2 > boxW) { lines = parts.length > 3 ? [parts.slice(0, 2).join(' · '), parts.slice(2).join(' · ')] : parts; if (lines.some(l => tw(l) + pad * 2 > boxW)) lines = parts; }
        let w = 0; for (const l of lines) w = Math.max(w, tw(l)); w += pad * 2; const h = LH * lines.length + pad * 2 - s, hx = Math.round((iL + Wr - w) / 2), hy = yUp - h;
        if (w <= boxW) { c.globalAlpha = a; plate(hx, hy, w, h); lines.forEach((l, k) => text(l, hx + w / 2, hy + pad - s + k * LH, COLR.dim, { align: 'c' })); c.globalAlpha = 1; }
      }
    }
    for (let i = U.floats.length - 1; i >= 0; i--) {
      const f = U.floats[i]; f.t += R.frameDt; if (f.t < 0) continue; if (f.t > 1.6) { U.floats.splice(i, 1); continue; }
      const p = proj(f.x, f.y, f.z), u = f.t / 1.6, sc = s + f.big + (f.t < .12 ? 1 : 0); c.globalAlpha = sat(Math.min(f.t * 8, (1 - u) * 3));
      PX.text(c, f.str, Math.round(p.x), Math.round(p.y - u * 26 * s), sc, f.col, { align: 'c', outline: COLR.dark }); c.globalAlpha = 1;
    }
    for (let i = U.coins.length - 1; i >= 0; i--) {
      const q = U.coins[i]; q.t += R.frameDt; const u = sat(q.t / q.T), e = u * u * (3 - 2 * u), a = 1 - e;
      const px = a * a * q.sx + 2 * a * e * q.cx + e * e * goldPos.x, py = a * a * q.sy + 2 * a * e * q.cy + e * e * goldPos.y;
      PX.icon(c, 'coin', Math.round(px - 4 * s * .75), Math.round(py - 4 * s * .75), Math.max(2, s - 1), 1);
      if (u >= 1) { U.goldShown = Math.min(G.gold, U.goldShown + q.value); U.goldBump = 1; sfx('coin', CAM.x, CAM.z, .35, rnd()); U.coins.splice(i, 1); }
    }
    if (U.msg) {
      const m = U.msg; m.t += R.frameDt; const a = sat(Math.min(m.t * 3, (m.dur - m.t) * 2));
      if (m.t >= m.dur) U.msg = null; else { let sc = s + (m.big ? 2 : 1); while (sc > 2 && PX.measure(m.text) * sc + pad * 4 > Wr - iL - 6 * s) sc--; const w = PX.measure(m.text) * sc + pad * 4, h = PX.LINE * sc + pad * 2; c.globalAlpha = a; const yb = Math.max(Math.round(H * .2), y0 + topH + 4 * s); plate(Math.round(W / 2 - w / 2), yb, w, h, { bd: m.big ? COLR.ember : COLR.bdHi }); PX.text(c, m.text, W / 2, yb + pad, sc, m.big ? '#ffd9a8' : COLR.tx, { align: 'c' }); c.globalAlpha = 1; }
    }
    U.menuRect = null;
    if (U.menu && G.phase === 'play') {
      const m = U.menu, p = proj(m.pad.x, m.pad.y + (m.tower ? Math.min(4.4, towerTop(m.tower)) : 1.2), m.pad.z), a = sat(m.t * 8), mp = 6 * s;
      const button = (bx, by, bw2, bh2, id, enabled, fn, kind, on) => {
        const ov = over(bx, by, bw2, bh2) && !U.gp.active, focused = U.gp.active && U.btns.length === m.focus;
        const b = { id, fn, kind, x: bx, y: by, w: bw2, h: bh2 }; U.btns.push(b); if (ov) hot = b; const down = U.press === id, lit = ov || focused || on || down;
        plate(bx, by + (down ? s : 0), bw2, bh2, { bg: lit ? COLR.bg2 : 'rgba(16,18,27,0.96)', bd: lit ? COLR.bdHi : (enabled ? COLR.bd : '#3a342c'), hi: lit ? 'rgba(232,176,74,0.18)' : null });
        return { lit, dy: down ? s : 0 };
      };
      const place = (wP, hP) => { const below = p.y - hP - 7 * s < y0 + topH + 2 * s && p.y + 26 * s + hP < Hb - 4 * s; return [clamp(Math.round(p.x - wP / 2), 4 * s + iL, Wr - wP - 4 * s), below ? Math.round(p.y + 26 * s) : clamp(Math.round(p.y - hP - 7 * s), Math.min(y0 + topH + 4 * s, Hb - hP - 4 * s), Hb - hP - 4 * s)]; };
      c.globalAlpha = a;
      if (!m.tower) {
        const LD = QZ.loadout(), nL = LD.length, bwid = 31 * s, bh0 = 35 * s, gapb = 3 * s, perRow = nL * bwid + (nL - 1) * gapb + 12 * s <= Wr - iL - 8 * s ? nL : Math.ceil(nL / 2), nRow = Math.ceil(nL / perRow), rowW = perRow * bwid + (perRow - 1) * gapb, bh = nRow * bh0 + (nRow - 1) * gapb;
        let lit = null; const fk = U.gp.active ? LD[m.focus % nL] : null;
        const lines = k => k ? [QZ.tname(k)].concat(QZ.tdesc(k)) : QZ.lang !== 'en' ? (tch && !OD() ? ['選擇一座塔', '點一下看介紹，', '再點一下就建造。'] : ['選擇一座塔', '移到塔上或按 1-6', '查看介紹。']) : tch && !OD() ? ['Choose a tower', 'Tap one to see what it does,', 'then tap it again to build.'] : ['Choose a tower', 'Hover or press 1 to 6', 'to see what each does.'];
        let textW = tw(tr('再點一下建造', 'Tap again to build')); { const zl = padLabel(m.pad); if (zl) textW = Math.max(textW, tw(tr('在此建塔', 'Build here')) + tw(zl[0]) + 8 * s); } for (const k of [null].concat(QZ.loadout())) for (const l of lines(k)) textW = Math.max(textW, tw(l));
        const wP = Math.max(rowW, textW) + mp * 2, hP = mp * 2 + LH + 3 * s + bh + 4 * s + LH * 3 + 2 * s + (tch ? LH + s : 0), [px, py] = place(wP, hP);
        U.menuRect = { x: px, y: py, w: wP, h: hP };
        plate(px, py, wP, hP); text(tr('在此建塔', 'Build here'), px + mp, py + mp - s, COLR.amber); { const zl = padLabel(m.pad); if (zl) text(zl[0], px + wP - mp, py + mp - s, zl[1], { align: 'r' }); }
        const bx0 = px + Math.round((wP - rowW) / 2), by1 = py + mp + LH + 3 * s, by = by1;
        LD.forEach((kind, i) => {
          const d = TOWER[kind], cost = tcost(kind, 0), can = G.gold >= cost, bx = bx0 + (i % perRow) * (bwid + gapb), by = by1 + Math.floor(i / perRow) * (bh0 + gapb), bh = bh0;
          const r = button(bx, by, bwid, bh, 'b' + kind, can, () => { if (U.touch && !OD() && m.sel !== kind) { m.sel = kind; sfx('uiHover', m.pad.x, m.pad.z, .8); } else doBuild(m.pad, kind); }, kind, m.sel === kind);
          const [iw, ih] = PX.iconSize(d.icon); PX.icon(c, d.icon, bx + Math.round((bwid - iw * s) / 2), by + 6 * s + r.dy, s, can ? 1 : .45);
          if (!tch) text('' + (i + 1), bx + 3 * s, by + 2 * s + r.dy, COLR.dim);
          const cw2 = 8 * s + 2 * s + tw('' + cost), cx0 = bx + Math.round((bwid - cw2) / 2);
          PX.icon(c, 'coin', cx0, by + bh - LH - 3 * s + r.dy, s, can ? 1 : .5); text('' + cost, cx0 + 10 * s, by + bh - LH - 3 * s + r.dy, can ? COLR.amber : COLR.red);
          if (r.lit) lit = kind;
        });
        const ls = lines(lit || fk), ty = by + bh + 4 * s;
        text(ls[0], px + mp, ty, lit || fk ? COLR.tx : COLR.dim); text(ls[1], px + mp, ty + LH + s, COLR.dim); if (ls[2]) text(ls[2], px + mp, ty + LH * 2 + s, COLR.dim);
        if (tch && m.sel) { const can = G.gold >= tcost(m.sel, 0); text(can ? tr('再點一下建造', 'Tap again to build') : tr('金幣不足', 'Not enough gold yet'), px + mp, ty + LH * 3 + 2 * s, can ? COLR.amber : COLR.red); }
      } else {
        const t = m.tower, d = t.def, maxed = t.lvl >= (OD() ? OPENDAY.MAXLV : TOWER_MAX), upc = maxed ? 0 : tcost(t.kind, t.lvl + 1), hasU = maxed && !OD() && !!ULT[ultKey(t)], uRdy = hasU && ultReady(t), mn = maxed ? {} : matNeed(t.kind, t.lvl + 1), mOK = matOK(mn), mNeed = Object.keys(mn).length > 0, can = maxed ? uRdy : G.gold >= upc && mOK && t.state === 'active', refund = Math.round(t.spent * .6), L1 = t.lvl + 1;
        const ul = maxed ? (hasU ? (t.ultT > 0 ? ultName(t) + ' ' + Math.ceil(t.ultT) + tr('秒', 's') : ultName(t) + ' (U)') : tr('已達最高級', 'Max level')) : tr('升級 ', 'Upgrade ') + upc, sl = m.sellArm ? tr('確定 +', 'Confirm +') + refund : tr('出售 +', 'Sell +') + refund, iw9 = 9 * s, bw3 = Math.max(tw(ul), tw(sl), tw(tr('確定 +', 'Confirm +') + refund)) + iw9 + 11 * s, bh = (tch || OD() ? 24 : 15) * s, by0 = Math.round((bh - LH) / 2);
        const st = towerStat(t.kind, t.lvl, false);
        const nx = maxed ? (t.kind === 'banner' || t.kind === 'alchemy' || t.kind === 'lantern' ? tr('已達最高級', 'Fully upgraded') : tr('擊殺 ' + t.kills, t.kills + ' kills')) : mNeed ? tr('升級需要：', 'Upgrade needs: ') + matText(mn) : tr('下一級：', 'Next: ') + towerStat(t.kind, L1, true);
        const mxh = towerMaxHp(t), hl = t.down > 0 ? tr('失效中 · ' + Math.ceil(t.down) + ' 秒後恢復', 'Knocked out · back in ' + Math.ceil(t.down) + 's') : tr('生命 ', 'Health ') + Math.ceil(t.hp) + '/' + mxh;
        const rep = !OD() && needsRepair(t), rc = rep ? repairCost(t) : 0, canR = rep && G.gold >= rc, rl = tr('修理 ', 'Repair ') + rc, tg = !OD() && TARGETABLE.has(t.kind), tgl = tr('目標：', 'Target: ') + tmodeName(t.tmode);
        const wP = Math.max(bw3 * 2 + 3 * s, tw(QZ.tname(t.kind)) + 40 * s, tw(st), tw(nx), tw(hl), tg ? tw(tgl) + 20 * s : 0) + mp * 2, hP = mp * 2 + LH * 4 + 8 * s + bh + (rep ? bh + 3 * s : 0) + (tg ? bh + 3 * s : 0), [px, py] = place(wP, hP);
        U.menuRect = { x: px, y: py, w: wP, h: hP };
        plate(px, py, wP, hP); text(QZ.tname(t.kind), px + mp, py + mp - s, COLR.amber);
        { const tmx = OD() ? OPENDAY.MAXLV : TOWER_MAX; for (let i = 0; i <= tmx; i++) PX.icon(c, i <= t.lvl ? 'star' : 'starEmpty', px + wP - mp - (tmx + 1 - i) * 6 * s, py + mp, s); }
        text(st, px + mp, py + mp + LH + s, COLR.tx); text(nx, px + mp, py + mp + LH * 2 + 2 * s, maxed ? COLR.dim : mNeed ? (mOK ? COLR.amber : COLR.red) : COLR.ok);
        text(hl, px + mp, py + mp + LH * 3 + 3 * s, t.down > 0 ? COLR.red : t.hp < mxh * .5 ? COLR.amber : COLR.dim);
        const by = py + mp + LH * 4 + 8 * s, bwf = OD() ? wP - mp * 2 : Math.floor((wP - mp * 2 - 3 * s) / 2);
        let r = button(px + mp, by, bwf, bh, 'up', can, () => (maxed ? doUlt(t) : doUpgrade(t)), null, uRdy);
        if (uRdy) { c.globalAlpha = .25 + .2 * Math.sin(G.t * 6); c.fillStyle = '#ffd75a'; c.fillRect(px + mp, by + r.dy, bwf, bh); c.globalAlpha = 1; }
        if (hasU && t.ultT > 0) { c.fillStyle = 'rgba(255,215,90,.35)'; c.fillRect(px + mp, by + bh - 2 * s, Math.round(bwf * (1 - t.ultT / ULT_CD)), 2 * s); }
        PX.icon(c, hasU ? 'star' : 'upgrade', px + mp + 4 * s, by + by0 + r.dy, s, can ? 1 : .4); text(ul, px + mp + 4 * s + iw9 + 3 * s, by + by0 + r.dy, uRdy ? '#ffe68a' : can ? COLR.tx : (maxed ? COLR.dim : COLR.red));
        if (hasU && (over(px + mp, by, bwf, bh) || tch)) { const u = ULT[ultKey(t)], dl = tr(u.dz, u.de), dw = tw(dl) + mp * 2, dx = clamp(px + Math.round((wP - dw) / 2), 4 * s + iL, Wr - dw - 4 * s), dyy = py + hP + 2 * s; plate(dx, dyy, dw, LH + mp, { bd: '#8a6a3a' }); text(dl, dx + mp, dyy + Math.round(mp / 2), '#ffe68a'); }
        if (!OD()) { r = button(px + mp + bwf + 3 * s, by, bwf, bh, 'sell', true, () => { if (!m.sellArm) { m.sellArm = true; sfx('uiHover', t.x, t.z, .8); } else { buzz(16); doSell(t); } }, null, m.sellArm);
        PX.icon(c, 'sell', px + mp + bwf + 7 * s, by + by0 + r.dy, s); text(sl, px + mp + bwf + 7 * s + iw9 + 3 * s, by + by0 + r.dy, m.sellArm ? COLR.ember : COLR.tx); }
        if (tg) { const ty2 = by + bh + 3 * s; r = button(px + mp, ty2, wP - mp * 2, bh, 'target', true, () => cycleTarget(t), null, false); PX.icon(c, 'skull', px + mp + 4 * s, ty2 + by0 + r.dy, s, .8); text(tgl, px + mp + 4 * s + iw9 + 3 * s, ty2 + by0 + r.dy, COLR.tx); }
        if (rep) { const ry = by + bh + 3 * s + (tg ? bh + 3 * s : 0); r = button(px + mp, ry, wP - mp * 2, bh, 'repair', canR, () => doRepair(t), null, false); PX.icon(c, 'upgrade', px + mp + 4 * s, ry + by0 + r.dy, s, canR ? 1 : .4); text(rl, px + mp + 4 * s + iw9 + 3 * s, ry + by0 + r.dy, canR ? '#9fe8b0' : COLR.red); }
      }
      c.globalAlpha = 1;
    }
    if (hot !== U.hotBtn && hot) sfx('uiHover', CAM.x, CAM.z, .5);
    U.hotBtn = hot;
    if (U.armed && mouse && G.phase === 'play') { const l = tr(QZ.tname(U.armed) + '：點擊塔位', QZ.tname(U.armed) + ': click a pad'), w = tw(l) + pad * 2; const xx = clamp(U.mx + 10 * s, 2 * s, W - w - 2 * s), yy = clamp(U.my + 10 * s, 2 * s, H - LH - pad * 2); plate(xx, yy, w, LH + pad * 2 - s, { bd: COLR.bdHi }); text(l, xx + pad, yy + pad - s, COLR.tx); }
    if (U.titleT < 7 && !U.menu && !U.swap && !QZ.blocking() && !OD()) {
      const a = sat(Math.min((U.titleT - .4) * 1.5, (6.6 - U.titleT) * 1.2));
      if (a > 0) {
        const sc = s * 2, t1 = 'Cinderwatch', ln = QZ.land(G.B.bio), zh = QZ.lang !== 'en', full = ln + (QZ.on ? tr(' · 每個指令都要先答一題。', ' · Answer a question for every command.') : tr(' · 你接手之前由指揮官代打。', ' · The commander plays until you take over.')), t2 = tw(full) + pad * 4 > Wr - iL - 6 * s ? (QZ.on ? (zh ? [ln, '每個指令', '都要先答一題。'] : [ln, 'Answer a question', 'for every command.']) : (zh ? [ln, '你接手之前', '由指揮官代打。'] : [ln, 'The commander plays', 'until you take over.'])) : [full]; if (G.best > 5 && !QZ.on) t2.push(tr('最佳紀錄：第 ' + G.best + ' 波', 'Best run: wave ' + G.best));
        let w = PX.measure(t1) * sc; for (const l of t2) w = Math.max(w, tw(l)); w += pad * 4; const h = PX.LINE * sc + LH * t2.length + pad * 2 + 2 * s, yy = Hb - h - 12 * s - zb;
        c.globalAlpha = a; plate(Math.round(W / 2 - w / 2), yy, w, h); PX.text(c, t1, W / 2, yy + pad, sc, '#ffd9a8', { align: 'c' }); t2.forEach((l, k) => text(l, W / 2, yy + pad + PX.LINE * sc + s + k * LH, k === 0 && t2.length > 1 ? COLR.tx : COLR.dim, { align: 'c' })); c.globalAlpha = 1;
      }
    }
    // Map machines: a small button over each lamp post, pump and bridge gate.
    U.machRect = null; let mtip = null;
    if (G.phase === 'play' && G.B && G.B.machines && !QZ.blocking()) G.B.machines.forEach((q, k) => {
      if (q.wx === undefined) return;
      const p = proj(q.wx, q.y + q.top + 1.1, q.wz); if (p.x < 0 || p.x > W || p.y < R.hudTop + 4 * s || p.y > Hb - 40 * s) return;
      const M = MACH[q.kind], rdy = machineReady(q), urgent = (q.kind === 'pump' && (q.flood > 0 || q.warn > 0)) || (q.kind === 'lamp' && !q.lit && isDarkNow());
      let lab, col;
      if (q.kind === 'lamp' && q.lit > 0) { lab = Math.ceil(q.lit) + tr('秒', 's'); col = '#ffe68a'; }
      else if (q.kind === 'gate' && q.closed > 0) { lab = tr('閘門關上', 'Gate down'); col = '#ffe68a'; }
      else if (q.kind === 'standard' && q.up > 0) { lab = tr('戰旗 ', 'Flag ') + Math.ceil(q.up) + tr('秒', 's'); col = '#ff9a6a'; } // Banner → standard: countdown while raised
      else if (!rdy) { lab = Math.ceil(q.kind === 'gate' || q.kind === 'standard' ? q.cd : q.dry) + tr('秒', 's'); col = COLR.dim; }
      else { lab = tr(M.act[0], M.act[1]); col = urgent ? '#ffe68a' : COLR.tx; }
      const w = tw(lab) + pad * 2, h = LH + pad - s, x = Math.round(p.x - w / 2), y = Math.round(p.y - h), hot = over(x, y, w, h), mr = U.menuRect;
      if (mr && x < mr.x + mr.w && x + w > mr.x && y < mr.y + mr.h && y + h > mr.y) return;
      if (hot) q.hotU = G.t + .15; // Banner → standard: hovering a station's label shows its ring (89-machines.js)
      if (rdy) { const r = { id: 'mach' + k, x, y, w, h, hud: true, fn: () => { touchInput(); if (!useMachine(q)) deny(); } }; U.hud.push(r); if (hot) { U.hudHot = true; mtip = { x: x + w / 2, y, tip: tr(M.zh + '：' + M.ask[0], M.en + ': ' + M.ask[1]) }; } if (!U.machRect) U.machRect = r; }
      const pulse = urgent ? .5 + .5 * Math.sin(G.t * 8) : 0;
      plate(x, y, w, h, hot ? { bd: COLR.bdHi, bg: COLR.bg2 } : rdy ? { bd: urgent ? 'rgba(255,215,90,' + (.5 + .5 * pulse) + ')' : '#8a6a3a' } : {});
      text(lab, x + pad, y + Math.round((h - LH) / 2) + s, col);
    });
    // Dropped materials: a bubble over each one; click to pick it up.
    if (G.phase === 'play' && G.pickups.length && !QZ.blocking()) G.pickups.forEach((pk, k) => {
      const p = proj(pk.x, pk.mesh.position.y + .55, pk.z); if (p.x < 0 || p.x > W || p.y < R.hudTop + 4 * s || p.y > Hb - 40 * s) return;
      const ic = MATS[pk.kind].icon, [iw, ih] = PX.iconSize(ic), w = iw * s + pad * 2, h = ih * s + pad, x = Math.round(p.x - w / 2), y = Math.round(p.y - h), hot = over(x, y, w, h);
      { const mr = U.menuRect; if (mr && x < mr.x + mr.w && x + w > mr.x && y < mr.y + mr.h && y + h > mr.y) return; }
      U.hud.push({ id: 'pick' + k, x: x - 4 * s, y: y - 4 * s, w: w + 8 * s, h: h + 8 * s, hud: true, fn: () => { touchInput(); pickUp(pk); } }); if (hot) { U.hudHot = true; mtip = { x: x + w / 2, y, tip: tr('拾取 ' + MATS[pk.kind].zh, 'Pick up ' + MATS[pk.kind].en) }; }
      const pulse = .5 + .5 * Math.sin(G.t * 6 + k); plate(x, y, w, h, { bd: hot ? COLR.bdHi : 'rgba(160,210,255,' + (.5 + .5 * pulse) + ')', bg: hot ? COLR.bg2 : 'rgba(10,14,24,.85)' });
      PX.icon(c, ic, x + pad, y + Math.round(pad / 2), s, pk.t > 5 || Math.sin(G.t * 18) > 0 ? 1 : .3);
    });
    if (mtip && !tch) { const w2 = tw(mtip.tip) + pad * 2, x2 = clamp(Math.round(mtip.x - w2 / 2), 4 * s + iL, Wr - w2 - 4 * s), y2 = mtip.y - hB - g3; plate(x2, y2, w2, hB, { bd: COLR.bdHi }); text(mtip.tip, x2 + pad, y2 + pad - s, COLR.tx); }
    // First-run tutorial: an arrow at the real control, a few words, shown once per device.
    if (QZ.on && G.phase === 'play' && !QZ.blocking() && !U.swap) {
      const B = G.B, act = G.towers.filter(t => t.alive && t.state === 'active');
      if (!U.tutPad || U.tutPad.tower) { const vis = B.pads.filter(p => { if (p.tower) return false; const q = proj(p.x, p.y, p.z); return q.x > W * .15 && q.x < W * .85 && q.y > H * .25 && q.y < H * .75; }); U.tutPad = vis[0] || B.pads.find(p => !p.tower) || null; }
      const upT = act.find(t => t.lvl < TOWER_MAX && G.gold >= tcost(t.kind, t.lvl + 1)), ultT = act.find(t => ultReady(t));
      const tp = (o, dy) => { const q = proj(o.x, o.y + dy, o.z); return [q.x, q.y, 'down']; };
      const steps = [
        ['pad', () => !G.towers.length && !U.menu && U.tutPad, () => tp(U.tutPad, .6), '點這裡建塔', 'Tap here to build', () => G.towers.length > 0, 99],
        ['bar', () => U.qbarRect && !U.menu, () => [U.qbarRect.x + U.qbarRect.w / 2, U.qbarRect.y, 'down'], '快捷列：選塔、換塔', 'Quick bar: pick or swap towers', () => false, 6],
        ['wave', () => U.waveRect && !U.menu, () => [U.waveRect.x + U.waveRect.w / 2, U.waveRect.y + U.waveRect.h, 'up'], '提早召喚，多賺金幣', 'Call early for bonus gold', () => waveNumber() >= 2, 7],
        ['cast', () => U.castRect && !U.menu && !U.aim && G.mons.length > 0 && CAST.ids.some(castReady), () => [U.castRect.x + U.castRect.w / 2, U.castRect.y, 'down'], '拖到戰場上施放', 'Drag onto the field to cast', () => CAST.used > 0, 12],
        ['up', () => upT && !U.menu, () => tp(upT, Math.min(3.6, towerTop(upT)) + .3), '點塔升級', 'Tap a tower to upgrade', () => G.towers.some(t => t.lvl > 0), 9],
        ['mach', () => U.machRect && !U.menu && (isDarkNow() || G.B.machines.some(q => q.kind === 'pump' && (q.flood > 0 || q.warn > 0))), () => [U.machRect.x + U.machRect.w / 2, U.machRect.y, 'down'], '點擊機關並答題', 'Click the machine and answer', () => false, 10],
        ['weak', () => U.weakRect, () => [U.weakRect.x + U.weakRect.w / 2, U.weakRect.y, 'down'], '答題暴露首領弱點', 'Answer to expose the boss', () => !weakAvailable(), 10],
        ['ult', () => ultT && !U.menu, () => tp(ultT, Math.min(3.6, towerTop(ultT)) + .3), '第 6 級：絕技 (U)', 'Level 6: ultimate (U)', () => !ultT || ultT.ultT > 0, 10],
      ];
      for (const st of steps) {
        if (TUT.done(st[0])) continue;
        if (!st[1]()) { if (st[0] === 'pad' && st[5]()) { TUT.finish('pad'); continue; } if (st[0] === 'pad' || st[0] === 'bar' || st[0] === 'wave') break; continue; }
        if (st[5]()) { TUT.finish(st[0]); continue; }
        U.tutT = U.tutId === st[0] ? U.tutT + R.frameDt : 0; U.tutId = st[0];
        if (U.tutT > st[6]) { TUT.finish(st[0]); continue; }
        const [x, y, dir] = st[2](), u = 2 * s, bob = Math.round(Math.sin(G.t * 6) * 3 * s), l = tr(st[3], st[4]), lw = tw(l) + pad * 2, lh = LH + pad;
        const tip = dir === 'down' ? y - 3 * s + bob : y + 3 * s - bob, sg = dir === 'down' ? -1 : 1;
        for (const [col, o] of [[COLR.dark, s], ['#ffd75a', 0]]) { c.fillStyle = col; for (let r = 0; r < 5; r++) c.fillRect(Math.round(x - r * u - u / 2 - o), Math.round(dir === 'down' ? tip - (r + 1) * u - o : tip + r * u - o), (2 * r + 1) * u + 2 * o, u + 2 * o); c.fillRect(Math.round(x - u - o), Math.round(dir === 'down' ? tip - 9 * u - o : tip + 5 * u - o), 2 * u + 2 * o, 4 * u + 2 * o); }
        const ly = dir === 'down' ? tip - 9 * u - lh - 2 * s : tip + 9 * u + 2 * s, lx = clamp(Math.round(x - lw / 2), 4 * s + iL, Wr - lw - 4 * s);
        plate(lx, ly, lw, lh, { bd: '#ffd75a' }); text(l, lx + pad, ly + Math.round(pad / 2), '#ffe68a');
        break;
      }
    }
    if (HASH.fps) { text(R.fpsText || '', 6 * s + iL, Hb - 30 * s, COLR.ok, { outline: COLR.dark }); }
  }
  U.init = initUI; U.update = update; U.draw = draw;
  return U;
})();
