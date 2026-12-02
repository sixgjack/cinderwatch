
// Every land has its own weather cycle and its own hazard.
// Weather changes what towers are good at: rain makes shock towers stronger and fire towers weaker,
// snow helps ice, heat helps fire, fog and sand shorten everyone's range. Hazards strike a tower now and
// then after a warning; towers of level 4 or more are reinforced and are only knocked out.
const ELEM = { spire: 'shock', bell: 'shock', prism: 'light', glaive: 'light', altar: 'fire', archer: 'fire', meteor: 'fire', bombard: 'fire', sapper: 'fire', frost: 'ice', gale: 'wind', cauldron: 'poison', repeater: 'steel', ballista: 'steel', marksman: 'steel' };
const ELEM_NAME = { shock: ['電系', 'shock'], fire: ['火系', 'fire'], ice: ['冰系', 'ice'], light: ['光系', 'light'], wind: ['風系', 'wind'], poison: ['毒系', 'poison'], steel: ['鋼系', 'steel'] };
const WEATHER = {
  clear: { zh: '晴朗', en: 'Clear', mul: {}, range: 1, rate: 1, preset: null },
  rain: { zh: '下雨', en: 'Rain', mul: { shock: 1.5, fire: .65 }, range: 1, rate: 1, preset: 'storm' },
  storm: { zh: '雷雨', en: 'Thunderstorm', mul: { shock: 1.7, fire: .55 }, range: .95, rate: 1, preset: 'storm', bolts: true },
  snow: { zh: '下雪', en: 'Snow', mul: { ice: 1.4, fire: .8 }, range: 1, rate: 1.06, preset: 'frost' },
  blizzard: { zh: '暴風雪', en: 'Blizzard', mul: { ice: 1.6, fire: .7, wind: 1.3 }, range: .85, rate: 1.12, preset: 'blizzard' },
  heat: { zh: '熱浪', en: 'Heat wave', mul: { fire: 1.35, ice: .7 }, range: 1, rate: 1, preset: 'ember' },
  ash: { zh: '火山灰', en: 'Ash fall', mul: { fire: 1.2, light: .8 }, range: .9, rate: 1, preset: 'ember' },
  sand: { zh: '沙暴', en: 'Sandstorm', mul: { wind: 1.4, light: .75 }, range: .8, rate: 1, preset: 'sand' },
  fog: { zh: '濃霧', en: 'Fog', mul: { poison: 1.3, light: .8 }, range: .82, rate: 1, preset: 'fen' },
  glow: { zh: '晶光', en: 'Crystal glow', mul: { light: 1.5, shock: 1.25 }, range: 1, rate: 1, preset: null },
};
const LAND_WX = { ashen: ['clear', 'ash', 'rain'], frost: ['snow', 'blizzard', 'clear'], fen: ['fog', 'rain', 'clear'], ember: ['heat', 'ash'], dunes: ['heat', 'sand', 'clear'], crystal: ['glow', 'clear'], storm: ['rain', 'storm'], verdant: ['clear', 'rain', 'fog'] };
const HAZARD = {
  ashen: { zh: '山泥傾瀉', en: 'Rockslide', dz: '巨石不時從山上滾下，壓毀一座塔。', de: 'Now and then a boulder rolls off the cliff and crushes a tower.', warn: 2.6 },
  frost: { zh: '雪崩', en: 'Avalanche', dz: '積雪崩落，把一座塔埋住 14 秒，附近怪物也會減速。', de: 'Snow buries a tower for 14 seconds and slows monsters nearby.', warn: 2.4 },
  fen: { zh: '沼澤吞噬', en: 'Sinkhole', dz: '沼澤不時吞沒一座塔。', de: 'Now and then the bog swallows a tower.', warn: 3 },
  ember: { zh: '熔岩噴發', en: 'Lava eruption', dz: '熔岩從地底噴出，傷害附近的怪物和塔，並留下燃燒的地面。', de: 'Lava bursts up, hurting monsters and towers nearby and leaving the ground on fire.', warn: 2.2 },
  dunes: { zh: '流沙', en: 'Shifting sands', dz: '流沙把一座塔埋住 12 秒。', de: 'Shifting sand buries a tower for 12 seconds.', warn: 2.2 },
  crystal: { zh: '晶能湧動', en: 'Crystal surge', dz: '水晶不時為兩座塔充能，10 秒內攻速加倍。', de: 'Now and then the crystals charge two towers: double attack speed for 10 seconds.', warn: 1.2, good: true },
  storm: { zh: '落雷', en: 'Thunderstrike', dz: '雷電擊中最高的塔：第 1、2 級的塔會被摧毀，其他的失效 10 秒。', de: 'Lightning strikes the tallest tower: level 1–2 towers are destroyed, others are knocked out for 10 seconds.', warn: 2 },
  verdant: { zh: '古樹倒塌', en: 'Falling tree', dz: '古樹倒下，壓毀一座塔。', de: 'An ancient tree falls on a tower and crushes it.', warn: 3 },
};
const WX_STATE = { kind: 'clear', t: 30, hz: 40, warn: null, live: [], pools: [] };
const wxNow = () => WEATHER[WX_STATE.kind] || WEATHER.clear;
const wxMul = kind => wxNow().mul[ELEM[kind]] || 1;
const wxRange = () => wxNow().range || 1;
const wxRate = () => wxNow().rate || 1;
function wxDesc(w, lang) {
  const parts = [];
  for (const e in w.mul) { const p = Math.round((w.mul[e] - 1) * 100); parts.push((lang === 'en' ? ELEM_NAME[e][1] + ' ' : ELEM_NAME[e][0] + ' ') + (p > 0 ? '+' : '-') + Math.abs(p) + '%'); }
  if (w.range < 1) parts.push((lang === 'en' ? 'range -' : '射程 -') + Math.round((1 - w.range) * 100) + '%');
  if (w.rate > 1) parts.push((lang === 'en' ? 'reload +' : '裝填 +') + Math.round((w.rate - 1) * 100) + '%');
  return parts.join(lang === 'en' ? ', ' : '、');
}
function wxLabel() { const w = wxNow(), d = wxDesc(w, QZ.lang); if (!d) return ''; return QZ.L(w.zh + (d ? '：' + d : ''), w.en + (d ? ': ' + d : '')); }
function wxPreset(p) {
  const bio = k => (BIOMES.find(b => b.key === k) || G.B.bio).wx;
  if (!p) return G.B.bio.wx;
  if (p === 'blizzard') { const w = bio('frost'); return Object.assign({}, w, { n: [Math.min(1, w.n[0] * 1.6), Math.min(1, (w.n[1] || .2) * 2)], velB: [5, -1.4, 2.4] }); }
  if (p === 'sand') { const w = bio('dunes'); return Object.assign({}, w, { n: [Math.min(1, w.n[0] * 2), Math.min(1, (w.n[1] || .2) * 3)], velB: [6.5, -.2, 3] }); }
  return bio(p);
}
function setLandWeather(kind, quiet) {
  WX_STATE.kind = kind; WX_STATE.t = rr(90, 150);
  try { setWeather(wxPreset(WEATHER[kind].preset), false); } catch (e) {}
  weatherLook(); weatherSign(kind);
  if (!quiet) { const w = WEATHER[kind], d = wxDesc(w, QZ.lang); UI.banner(QZ.L('天氣轉為' + w.zh + (d ? '：' + d : ''), 'Weather: ' + w.en + (d ? ' (' + d + ')' : '')), 3.2, false); }
}
// A new battlefield: its first weather, and the first hazard a while later.
function landsNewBoard() {
  for (const h of WX_STATE.live) if (h.mesh) R.scene.remove(h.mesh);
  WX_STATE.live.length = 0; WX_STATE.pools.length = 0; WX_STATE.warn = null;
  const list = LAND_WX[G.B.bio.key] || ['clear'];
  WX_STATE.kind = list[0]; WX_STATE.t = rr(80, 120); WX_STATE.hz = rr(35, 55); WX_STATE.need = true;
}

function landsTick(dt) {
  if (!G.B) return;
  if (WX_STATE.need && G.phase === 'play') { WX_STATE.need = false; try { setWeather(wxPreset(wxNow().preset), false); } catch (e) {} weatherLook(); }
  for (let i = WX_STATE.live.length - 1; i >= 0; i--) { const h = WX_STATE.live[i]; h.t += dt; if (h.up(h, dt)) { if (h.mesh) R.scene.remove(h.mesh); WX_STATE.live.splice(i, 1); } }
  for (let i = WX_STATE.pools.length - 1; i >= 0; i--) {
    const p = WX_STATE.pools[i]; p.t -= dt; if (p.t <= 0) { WX_STATE.pools.splice(i, 1); continue; }
    if (rnd() < dt * 10) fxPart(p.x + rr(-p.r, p.r) * .8, p.y + .1, p.z + rr(-p.r, p.r) * .8, 0, rr(.5, 1.4), 0, rr(.3, .7), rr(.05, .1), 2.6, 1, .2, { drag: .5 });
    FX.add.push(p.x, p.y + .06, p.z, p.r * 2.2, p.r * 2.2, 0, 0, 2.2, .6, .15, .25 + .1 * Math.sin(G.t * 6), 4, 0, .52, 1);
    p.tick -= dt; if (p.tick <= 0) { p.tick = .5; for (const m of G.mons) if (!m.dead && m.hp > 0 && !m.fly && !m.under && dist2(m.x, m.z, p.x, p.z) < p.r * p.r) hitMonster(m, p.dmg * .5, 'burn', 0, 0, null); }
  }
  if (G.phase !== 'play') return;
  // Weather cycle.
  WX_STATE.t -= dt;
  if (WX_STATE.t <= 0) { const list = LAND_WX[G.B.bio.key] || ['clear'], next = list.filter(k => k !== WX_STATE.kind && (k !== 'night' || featOn('night'))); setLandWeather(next.length ? next[Math.floor(rnd() * next.length)] : list[0]); }
  if (wxNow().bolts && rnd() < dt / 5) { const live = G.mons.filter(m => !m.dead && m.hp > 0 && m.vis && !m.under); if (live.length) { const m = live[Math.floor(rnd() * live.length)]; skyBolt(m.x, m.y + m.hitH, m.z, () => hitMonster(m, 40 * (1 + .27 * G.level), 'bolt', 0, 0, null)); } }
  // Hazards.
  const H = HAZARD[G.B.bio.key]; if (!H) return;
  const w = WX_STATE.warn;
  if (w) {
    w.t -= dt;
    if (w.tower && (!w.tower.alive || w.tower.state !== 'active')) { WX_STATE.warn = null; return; }
    const pulse = .5 + .5 * Math.sin(G.t * 14), col = H.good ? [.5, 1.6, 2.4] : [2.6, .5, .25];
    FX.add.push(w.x, w.y + .08, w.z, w.r * 2.2, w.r * 2.2, 0, 0, col[0], col[1], col[2], .25 + .4 * pulse, 4, 0, .52, 1);
    if (!H.good && rnd() < dt * 6) fxDust(w.x + rr(-1, 1), w.y + .1, w.z + rr(-1, 1), 1, .5, { speed: 1, a: .35 });
    if (w.t <= 0) { WX_STATE.warn = null; HZ_FN[G.B.bio.key](w); }
    return;
  }
  if (G.towers.length < 2 || !G.mons.length) return;
  WX_STATE.hz -= dt; if (WX_STATE.hz > 0) return;
  WX_STATE.hz = rr(55, 85);
  const live = G.towers.filter(t => t.alive && t.state === 'active');
  if (!live.length) return;
  let t = live[Math.floor(rnd() * live.length)];
  if (G.B.bio.key === 'storm') t = live.reduce((a, b) => towerTop(b) > towerTop(a) ? b : a);
  const ww = { x: t.x, y: t.y, z: t.z, r: 1.6, t: H.warn, tower: t };
  if (G.B.bio.key === 'ember') { const m = G.mons.filter(q => !q.dead && !q.fly && q.vis); const c = m.length ? m[Math.floor(rnd() * m.length)] : t; ww.x = (c.x + t.x) / 2; ww.z = (c.z + t.z) / 2; ww.y = G.B.heightAt(ww.x, ww.z); ww.r = 2.6; ww.tower = null; }
  if (G.B.bio.key === 'crystal') { ww.tower = null; ww.towers = live.sort(() => rnd() - .5).slice(0, 2); }
  WX_STATE.warn = ww;
  UI.banner(QZ.L(H.zh + '！', H.en + '!'), 2.4, !H.good);
  sfx(H.good ? 'charge' : 'crumble', ww.x, ww.z, H.good ? .9 : .6, .1); if (!H.good) FX.shake = Math.min(1, FX.shake + .2);
}
// Reinforced towers (level 4+) survive a hazard but are knocked out.
function hazardHit(t, time, label) {
  if (!t || !t.alive) return;
  if (t.lvl >= 3) { knockOut(t, time || 12); UI.floatText(t.x, t.y + towerTop(t) + 1.3, t.z, QZ.L('加固塔抵住了！', 'Reinforced, it holds!'), '#9fd0ff', .3, 0); }
  else destroyTower(t, label);
}
const _hzG = {};
function hzMesh(kind) {
  if (_hzG[kind]) return _hzG[kind];
  const S = new Soup();
  if (kind === 'boulder') S.rock(.9, 0, 0, 0, COL.stoneD || [.35, .32, .3], { d: 1 });
  else if (kind === 'tree') { S.cyl(.32, 5.2, 0, 2.6, 0, COL.woodD, { n: 7, l: L_WOOD, rt: .7 }); for (let k = 0; k < 4; k++) S.ico(1.3 - k * .2, rr(-.4, .4), 4.8 + k * .7, rr(-.4, .4), [.22 + k * .03, .38 + k * .04, .16], { d: 1, l: L_PLAIN }); }
  return (_hzG[kind] = S.build());
}
const HZ_FN = {
  ashen(w) {
    const t = w.tower, m = new THREE.Mesh(hzMesh('boulder'), MAT.world); m.castShadow = true; R.scene.add(m);
    const a = rnd() * TAU, x0 = t.x + Math.cos(a) * 7, z0 = t.z + Math.sin(a) * 7;
    WX_STATE.live.push({ mesh: m, t: 0, up(h, dt) {
      const u = Math.min(1, h.t / .8), x = lerp(x0, t.x, u), z = lerp(z0, t.z, u), y = lerp(t.y + 9, t.y + .8, u * u);
      m.position.set(x, y, z); m.rotation.x += dt * 9; m.rotation.z += dt * 6; fxDust(x, y, z, 1, .6, { speed: .8, a: .4 });
      if (u < 1) return false;
      fxDust(t.x, t.y + .3, t.z, 30, 2.4, { speed: 4.5 }); for (let i = 0; i < 10; i++) { _tm.compose(_tv.set(t.x + rr(-.6, .6), t.y + rr(.3, 1.2), t.z + rr(-.6, .6)), _tq.set(rr(-1, 1), rr(-1, 1), rr(-1, 1), 1).normalize(), _ts.setScalar(rr(.8, 1.6))); addDebris(KIT.rubble, _tm, [.45, .4, .36], rr(-4, 4), rr(3, 7), rr(-4, 4), rr(3, 9), rr(1.5, 2.6)); }
      for (const q of G.mons) if (!q.dead && q.hp > 0 && !q.fly && dist2(q.x, q.z, t.x, t.z) < 4) hitMonster(q, 140 * (1 + .27 * G.level), 'blast', 0, 0, null);
      FX.shake = Math.min(1.4, FX.shake + .8); sfx('explode', t.x, t.z, 1.1, .2); sfx('crumble', t.x, t.z, 1, .4);
      hazardHit(t, 12, QZ.L('山泥傾瀉壓毀了一座塔！', 'A rockslide crushed a tower!')); return true;
    } });
  },
  frost(w) {
    const t = w.tower; for (let i = 0; i < 18; i++) fxSmoke(t.x + rr(-1.4, 1.4), t.y + rr(.5, 3), t.z + rr(-1.4, 1.4), rr(-1, 1), rr(-.5, .5), rr(-1, 1), rr(1.4, 2.4), rr(.5, .9), .8, 1.6, 1.7, 1.9, .55, { drag: 1.5 });
    fxRing(t.x, t.y + .05, t.z, 3, [1.4, 1.7, 2.2], .8, .9); fxSparks(t.x, t.y + 2, t.z, 20, 4, 1.6, 1.9, 2.4, { grav: 6, size: .06 }); sfx('crumble', t.x, t.z, .9, .9); FX.shake = Math.min(1, FX.shake + .5);
    knockOut(t, 14); t.frozenT = 14; for (const m of G.mons) if (!m.dead && !m.fly && dist2(m.x, m.z, t.x, t.z) < 9) slowMonster(m, .5, 4);
    UI.banner(QZ.L('雪崩埋住了一座塔！', 'An avalanche buried a tower!'), 2.4, true);
  },
  fen(w) {
    const t = w.tower; fxTimed(4, t.x, t.y + .06, t.z, 4, 4, .25, .35, .15, .9, 1.2, { ground: true });
    for (let i = 0; i < 24; i++) fxPart(t.x + rr(-1.2, 1.2), t.y + .2, t.z + rr(-1.2, 1.2), rr(-2, 2), rr(2, 5), rr(-2, 2), rr(.5, 1), rr(.08, .14), .35, .45, .2, { grav: 8 });
    FX.decals.add(G.B.heightAt, t.x, t.z, 2, .02, .03, .012, .9, 60); sfx('squelch', t.x, t.z, 1.2, .1);
    hazardHit(t, 12, QZ.L('沼澤吞沒了一座塔！', 'The bog swallowed a tower!'));
  },
  ember(w) {
    const { x, y, z, r } = w, dmg = 160 * (1 + .27 * G.level);
    fxPillar(x, y, z, [2.6, 1, .25], 10, .9, 1.6); fxExplosion(x, y + .4, z, 1.1); fxEmbers(x, y + 1, z, 50, 1.4); fxRing(x, y + .05, z, r * 1.4, [2.6, .9, .2], .8, .9);
    lightFlash(x, y + 2, z, 0xff7a30, 1600, .6, 26); FX.shake = Math.min(1.3, FX.shake + .7); sfx('explode', x, z, 1.3, .8);
    for (const m of G.mons) if (!m.dead && m.hp > 0 && !m.fly && dist2(m.x, m.z, x, z) < r * r) hitMonster(m, dmg, 'blast', m.x - x, m.z - z, null);
    for (const t of G.towers) if (t.alive && t.state === 'active' && dist2(t.x, t.z, x, z) < (r + 1) ** 2) hitTower(t, towerMaxHp(t) * .45);
    FX.decals.add(G.B.heightAt, x, z, r * 1.2, .03, .012, .006, .9, 60); WX_STATE.pools.push({ x, y, z, r: r * .8, t: 5, tick: 0, dmg: 30 * (1 + .27 * G.level) });
  },
  dunes(w) {
    const t = w.tower; for (let i = 0; i < 16; i++) fxSmoke(t.x + rr(-1.4, 1.4), t.y + rr(.2, 2.4), t.z + rr(-1.4, 1.4), rr(-1.5, 1.5), rr(0, .8), rr(-1.5, 1.5), rr(1.2, 2.2), rr(.5, .9), .8, .85, .7, .45, .6, { drag: 1.5 });
    sfx('crumble', t.x, t.z, .8, .7); knockOut(t, 12); UI.banner(QZ.L('流沙埋住了一座塔！', 'Shifting sand buried a tower!'), 2.4, true);
  },
  crystal(w) {
    for (const t of w.towers || []) { if (!t.alive) continue; t.surgeT = 10; fxPillar(t.x, t.y, t.z, [.6, 1.8, 2.6], towerTop(t) + 4, .8, 1); fxSpiral(t.x, t.y, t.z, 18, 1.2, [.6, 1.8, 2.6], towerTop(t) + 1); UI.floatText(t.x, t.y + towerTop(t) + 1, t.z, QZ.L('晶能充能！', 'Charged!'), '#9fe6ff', 0, 1); }
    sfx('charge', CAM.x, CAM.z, 1, .8);
  },
  storm(w) {
    const t = w.tower; skyBolt(t.x, t.y + towerTop(t), t.z);
    if (t.lvl <= 1) destroyTower(t, QZ.L('雷電擊毀了一座塔！', 'Lightning destroyed a tower!')); else knockOut(t, 10);
  },
  verdant(w) {
    const t = w.tower, a = rnd() * TAU, bx = t.x + Math.cos(a) * 3.2, bz = t.z + Math.sin(a) * 3.2, by = G.B.heightAt(bx, bz);
    const g = new THREE.Group(), m = new THREE.Mesh(hzMesh('tree'), MAT.world); m.castShadow = true; g.add(m); g.position.set(bx, by, bz); g.rotation.y = Math.atan2(t.x - bx, t.z - bz); R.scene.add(g);
    sfx('crumble', bx, bz, .9, .2);
    WX_STATE.live.push({ mesh: g, t: 0, hit: false, up(h) {
      const u = Math.min(1, h.t / 1.1); g.rotation.x = u * u * 1.45;
      if (u >= 1 && !h.hit) { h.hit = true; fxDust(t.x, t.y + .4, t.z, 30, 2.6, { speed: 4 }); FX.shake = Math.min(1.4, FX.shake + .8); sfx('explode', t.x, t.z, 1, .1);
        for (let i = 0; i < 8; i++) { _tm.compose(_tv.set(t.x + rr(-1, 1), t.y + rr(.4, 1.4), t.z + rr(-1, 1)), _tq.set(rr(-1, 1), rr(-1, 1), rr(-1, 1), 1).normalize(), _ts.setScalar(1)); addDebris(KIT.plank, _tm, null, rr(-3, 3), rr(2, 5), rr(-3, 3), rr(3, 8), rr(1.5, 2.5)); }
        for (const q of G.mons) if (!q.dead && q.hp > 0 && !q.fly && dist2(q.x, q.z, t.x, t.z) < 4) hitMonster(q, 120 * (1 + .27 * G.level), 'blast', 0, 0, null);
        hazardHit(t, 12, QZ.L('古樹倒下，壓毀了一座塔！', 'A falling tree crushed a tower!')); }
      return h.t > 3.2;
    } });
  },
};
