
// Round 15: the beacon grows (育成). The beacon fires at monsters near it, and between runs students
// spend embers (烽火精華, earned for right answers, cleared waves and floors) on eight beacon skills.
const BEACON = (() => {
  const KEY = 'cinderwatch.beacon.v1';
  const D = { ember: 0, lv: {}, total: 0 };
  try { const j = JSON.parse(localStorage.getItem(KEY) || 'null'); if (j) { D.ember = j.ember || 0; D.lv = j.lv || {}; D.total = j.total || 0; } } catch (e) {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(D)); } catch (e) {} };
  // [id, icon, zh, en, zh effect per level, en effect per level]
  const SK = [
    ['bolt', 'flame', '烽火箭', 'Beacon bolt', '烽火向附近怪物射出火箭，傷害 +60%／級', 'The beacon shoots fire at monsters near it: +60% damage a level'],
    ['nova', 'castStrike', '天火隕擊', 'Skyfire strike', '施法（Z）：拖到戰場，圓圈內全部受傷並被擊退', 'Cast (Z): drag onto the field; everything in the circle is hit and thrown back'],
    ['smog', 'castSmog', '烽煙毒霧', 'Toxic smoke', '施法（X）：放下毒霧，穿過的怪物中毒及減速', 'Cast (X): drop a cloud that poisons and slows monsters walking through'],
    ['lance', 'castLance', '烽火光矛', 'Beacon lance', '施法（C）：由烽火向拖動方向射出貫穿光束', 'Cast (C): the beacon fires a beam that pierces a whole line'],
    ['ward', 'helm', '守護之火', 'Guardian flame', '烽火生命 +2／級', '+2 beacon lives a level'],
    ['aura', 'banner', '烽火光環', 'Beacon aura', '所有塔傷害 +4%／級', '+4% damage for every tower a level'],
    ['gold', 'coin', '烽火庫房', 'Beacon vault', '每層開局金幣 +25／級', '+25 starting gold on every floor a level'],
    ['light', 'lantern', '烽火照明', 'Beacon light', '黑暗中烽火照亮範圍 +2／級', 'In the dark the beacon lights 2 more a level'],
  ];
  const MAX = 5, COST = [10, 25, 45, 70, 100];
  const lv = id => D.lv[id] || 0;
  return {
    SK, MAX, lv, cost: id => COST[lv(id)] || 0, ember: () => D.ember, total: () => D.total,
    earn(n, at) { if (!QZ.on) return; D.ember += n; D.total += n; save(); if (G.gain) G.gain.embers += n; if (at) UI.floatText(at.x, at.y + 3.2, at.z, '+' + n + QZ.L(' 精華', ' ember'), '#ffb070', 0, 0); },
    buy(id) { const c = COST[lv(id)]; if (lv(id) >= MAX || D.ember < c) return false; D.ember -= c; D.lv[id] = lv(id) + 1; save(); return true; },
    give(n) { D.ember += n; save(); },
    reset() { D.ember = 0; D.lv = {}; D.total = 0; save(); },
    lives: () => 2 * lv('ward'), gold: () => 25 * lv('gold'), aura: () => 1 + .04 * lv('aura'), sight: () => 8 + 2 * lv('light'),
  };
})();
// The old beacon nova is folded into the Skyfire strike (same SK id 'nova', so bought levels carry over).
const NOVA = { get cd() { return CAST.cd.nova; }, set cd(v) { CAST.cd.nova = v; } };
const novaCD = () => castStat('nova').cd;
let _bcT = 0;
function beaconTick(dt) {
  const B = G.B; if (!B || G.phase !== 'play') return;
  if (LT.beacon && LT.beaconHex !== META.D.elem) { LT.beaconHex = META.D.elem; LT.beacon.color.setHex(BELEM[META.D.elem][6]); }
  castTick(dt);
  _bcT -= dt; if (_bcT > 0) return;
  const b = B.beacon, r = 9, lvl = BEACON.lv('bolt');
  let best = null, bd = r * r; for (const m of G.mons) { if (m.dead || m.hp <= 0 || !m.vis || m.under || m.tun || m.dark) continue; const d = dist2(m.x, m.z, b.x, b.z); if (d < bd) { bd = d; best = m; } }
  if (!best) { _bcT = .3; return; }
  _bcT = Math.max(1.2, 3 - .3 * lvl);
  const top = [b.x, b.y + 4.2, b.z], to = [best.x, best.y + best.hitH, best.z], dmg = 22 * (1 + .6 * lvl) * (1 + .27 * G.level);
  // The beacon's element (烽火育成 page): fire burns, ice slows, thunder chains, light pierces a line.
  const e = META.D.elem, E = BELEM[e] || BELEM.fire, col = E[5];
  fxBolt(top, to, .3, col, e === 'light' ? .2 : .12); fxSparks(to[0], to[1], to[2], 10, 3, col[0], col[1], col[2], { size: .06, grav: 5 }); lightFlash(top[0], top[1], top[2], E[6], 600, .15, 14);
  if (e === 'fire') { hitMonster(best, dmg, 'fire', 0, 0, null); if (!best.dead && best.elite !== 'warded') { best.burnT = 3; best.burnD = Math.max(best.burnD || 0, dmg * .25); } sfx('ignite', b.x, b.z, .35, .8); }
  else if (e === 'ice') { hitMonster(best, dmg * .85, 'cold', 0, 0, null); if (!best.dead) { slowMonster(best, .5, 2.5); best.frostT = Math.max(best.frostT || 0, 2.5); } sfx('crumble', b.x, b.z, .3, .9); }
  else if (e === 'thunder') { let cur = best, hit = [best]; hitMonster(best, dmg * .9, 'bolt', 0, 0, null); for (let j = 0; j < 2; j++) { let nb = null, nd = 16; for (const m of G.mons) { if (m.dead || hit.includes(m) || m.dark || m.tun || m.under) continue; const d2 = dist2(m.x, m.z, cur.x, cur.z); if (d2 < nd) { nd = d2; nb = m; } } if (!nb) break; fxBolt([cur.x, cur.y + cur.hitH, cur.z], [nb.x, nb.y + nb.hitH, nb.z], .25, col, .08); hitMonster(nb, dmg * .6, 'bolt', 0, 0, null); hit.push(nb); cur = nb; } sfx('zap', b.x, b.z, .5, .7); }
  else { const dx = best.x - b.x, dz = best.z - b.z, l = Math.hypot(dx, dz) || 1, ux = dx / l, uz = dz / l; for (const m of G.mons) { if (m.dead || m.dark || m.tun || m.under) continue; const ax = m.x - b.x, az = m.z - b.z, along = ax * ux + az * uz, off = Math.abs(ax * uz - az * ux); if (along > 0 && along < r + 3 && off < .9) hitMonster(m, dmg * (m.def.boss ? 1.5 : 1), 'bolt', 0, 0, null); } fxBolt(top, [b.x + ux * (r + 3), best.y + best.hitH, b.z + uz * (r + 3)], .35, col, .22); sfx('charge', b.x, b.z, .4, 1); }
}
// Aimed castle abilities (烽火施法): the player drags a skill button onto the battlefield and the beacon
// casts there. Three of them, each with its own cooldown, bought and raised on the 烽火育成 page:
//   nova  天火隕擊 a strike that hits everything in a circle (ground and air) and throws it back;
//   smog  烽煙毒霧 a cloud that stays a few seconds, poisoning and slowing what walks through;
//   lance 烽火光矛 a beam from the beacon along the dragged direction, piercing the whole line.
// The beacon's element colours the effects and adds a small twist (fire burns, ice slows, thunder
// stuns, light reveals). The strike is free from the start of a learning run (level 0); the other two
// need a level. Outside learning mode (the lobby's AI battle, free play) all three work at level 1+.
const CAST = {
  ids: ['nova', 'smog', 'lance'], key: { nova: 'Z', smog: 'X', lance: 'C' },
  icon: { nova: 'castStrike', smog: 'castSmog', lance: 'castLance' },
  name: { nova: ['天火隕擊', 'Skyfire strike'], smog: ['烽煙毒霧', 'Toxic smoke'], lance: ['烽火光矛', 'Beacon lance'] },
  cd: { nova: 0, smog: 0, lance: 0 }, clouds: [], falls: [], dealt: 0, used: 0, aiT: 4, glowT: 0, src: { alive: false, cast: true },
};
const castOK = id => id === 'nova' || !QZ.on || BEACON.lv(id) >= 1;
const castL = id => QZ.on ? BEACON.lv(id) : Math.max(1, BEACON.lv(id));
// The numbers per level L (0-5); damage grows with the floor like the beacon's bolt.
function castStat(id, L = castL(id), floor = G.level || 0) {
  const sc = 1 + .27 * floor, up = 1 + .35 * L;
  if (id === 'nova') return { r: 2.6 + .25 * L, dmg: Math.round(90 * up * sc), cd: 30 - 2 * L, reach: 20 + 2 * L };
  if (id === 'smog') return { r: 2.6 + .2 * L, dps: Math.round(5 * up * sc * 3), dose: 5 * up * sc, dur: 4.5 + .7 * L, slow: .3 + .04 * L, cd: 36 - 2.5 * L, reach: 20 + 2 * L };
  return { len: 18 + 2 * L, w: .75 + .08 * L, dmg: Math.round(100 * up * sc), cd: 42 - 3 * L };
}
// One line of numbers for the beacon page: this level, and the next one.
function castInfo(id) {
  if (!CAST.ids.includes(id)) return null;
  const n = BEACON.lv(id), f = (L, en) => { const st = castStat(id, L, 0); return id === 'smog' ? (en ? Math.round(st.dps * st.dur) + ' poison · ' + st.dur.toFixed(1) + 's · ' + st.cd + 's cooldown' : '中毒 ' + Math.round(st.dps * st.dur) + ' · ' + st.dur.toFixed(1) + ' 秒 · 冷卻 ' + st.cd + ' 秒') : (en ? 'Damage ' + st.dmg + ' · ' + st.cd + 's cooldown' : '傷害 ' + st.dmg + ' · 冷卻 ' + st.cd + ' 秒'); };
  const cur = id === 'nova' || n > 0, nx = n < BEACON.MAX;
  return [(cur ? 'Lv ' + n + '：' + f(n, 0) : '未解鎖') + (nx ? ' → ' + f(n + 1, 0) : ''), (cur ? 'Lv ' + n + ': ' + f(n, 1) : 'Locked') + (nx ? ' → ' + f(n + 1, 1) : '')];
}
const castReady = id => castOK(id) && CAST.cd[id] <= 0 && G.phase === 'play' && !!G.B;
// Is (x, z) a place this ability can be aimed at? The strike and the smoke reach a set distance from the beacon.
function castValid(id, x, z) {
  const B = G.B; if (!B || !isFinite(x) || !isFinite(z)) return false;
  const b = B.beacon, d = Math.hypot(x - b.x, z - b.z);
  if (id === 'lance') return d > 1.2;
  return d <= castStat(id).reach;
}
const castCol = () => (BELEM[META.D.elem] || BELEM.fire)[5];
function castHit(m, dmg, kind, dx, dz) { const h = Math.max(0, m.hp); hitMonster(m, dmg, kind, dx, dz, null); CAST.dealt += Math.max(0, h - Math.max(0, m.hp)); }
function castTwist(m, dmg) {
  if (m.dead || m.hp <= 0) return;
  const e = META.D.elem;
  if (e === 'fire') { if (m.elite !== 'warded') { m.burnT = Math.max(m.burnT || 0, 2.5); m.burnD = Math.max(m.burnD || 0, dmg * .08); } }
  else if (e === 'ice') { slowMonster(m, .45, 1.8); m.frostT = Math.max(m.frostT || 0, 1.8); }
  else if (e === 'thunder') stunMonster(m, .6);
  else m.litU = Math.max(m.litU || 0, G.t + 4);
}
const castable = m => !m.dead && m.hp > 0 && !m.under && !m.tun;
function castFlare(col, big) {
  const b = G.B.beacon;
  fxPillar(b.x, b.y - .6, b.z, col, big ? 11 : 8, .6, 1.1); fxRing(b.x, b.y - 1.2, b.z, 3.2, col, .5, .8);
  fxSparks(b.x, b.y + 4.2, b.z, 18, 5, col[0], col[1], col[2], { size: .08, grav: 3 });
  lightFlash(b.x, b.y + 4, b.z, (BELEM[META.D.elem] || BELEM.fire)[6], 1600, .35, 26);
}
function castFire(id, x, z) {
  if (!castReady(id) || !castValid(id, x, z)) return false;
  const B = G.B, b = B.beacon, st = castStat(id), col = castCol(), y = B.heightAt(x, z), top = [b.x, b.y + 4.2, b.z];
  CAST.cd[id] = st.cd; CAST.used++; if (UI.playerActive()) ACH.add('nova'); castFlare(col, id !== 'smog');
  if (id === 'nova') {
    // A fireball leaves the beacon, arcs up and lands 0.4 s later.
    CAST.falls.push({ x, z, y, t: .4, T: .4, r: st.r, dmg: st.dmg, col });
    fxBolt(top, [b.x + (x - b.x) * .35, b.y + 11, b.z + (z - b.z) * .35], .35, col, .16); sfx('charge', b.x, b.z, .8, .5);
  } else if (id === 'smog') {
    CAST.clouds.push({ x, z, y, r: st.r, t: st.dur, T: st.dur, tick: 0, dose: st.dose, slow: st.slow, seen: new Set(), col });
    fxRing(x, y, z, st.r, [.5, 2.2, .4], .7, .9); fxDust(x, y + .1, z, 16, 1.4, { c: [.35, .6, .2], speed: 2.2, life: 1.4 }); fxBolt(top, [x, y + 1, z], .25, [.6, 2.4, .5], .1);
    sfx('squelch', x, z, 1, .4); sfx('splash', x, z, .6, .2);
  } else {
    // The lance: a straight beam from the beacon along the dragged direction.
    const dx = x - b.x, dz = z - b.z, l = Math.hypot(dx, dz) || 1, ux = dx / l, uz = dz / l, ex = b.x + ux * st.len, ez = b.z + uz * st.len, ey = B.heightAt(ex, ez) + 1;
    fxBeam(top, [ex, ey, ez], .55, col, .5 + .05 * castL(id)); fxBeam(top, [ex, ey, ez], .35, [3, 3, 3], .16); fxBolt(top, [ex, ey, ez], .4, col, .25);
    for (let k = 1; k <= 8; k++) { const px = b.x + ux * st.len * k / 8, pz = b.z + uz * st.len * k / 8, py = B.heightAt(px, pz); fxSparks(px, py + .8, pz, 6, 4, col[0], col[1], col[2], { size: .07, grav: 4 }); fxTimed(4, px, py + .1, pz, 2.2, 2.2, col[0], col[1], col[2], .6, .5, { ground: true }); }
    lightFlash((b.x + ex) / 2, b.y + 2, (b.z + ez) / 2, (BELEM[META.D.elem] || BELEM.fire)[6], 2400, .4, 34); FX.shake = Math.min(1.3, FX.shake + .45);
    sfx('zap', b.x, b.z, 1.1, .3); sfx('charge', (b.x + ex) / 2, (b.z + ez) / 2, .7, 1.2);
    for (const m of G.mons) {
      if (!castable(m)) continue;
      const ax = m.x - b.x, az = m.z - b.z, along = ax * ux + az * uz, off = Math.abs(ax * uz - az * ux);
      if (along < 0 || along > st.len || off > st.w + m.rad * .5) continue;
      castHit(m, st.dmg, 'bolt', 0, 0); castTwist(m, st.dmg);
      fxSparks(m.x, m.y + m.hitH, m.z, 8, 4, col[0], col[1], col[2], { size: .07 });
    }
  }
  return true;
}
function castLand(f) {
  const col = f.col;
  fxExplosion(f.x, f.y, f.z, 1.1 + f.r * .12); fxRing(f.x, f.y, f.z, f.r, col, .8, .95); fxPillar(f.x, f.y, f.z, col, 10, .7, 1.4);
  fxSparks(f.x, f.y + .4, f.z, 30, 8, col[0], col[1], col[2], { size: .09 }); fxDust(f.x, f.y + .1, f.z, 12, 1.6, { speed: 2.6 });
  lightFlash(f.x, f.y + 2, f.z, (BELEM[META.D.elem] || BELEM.fire)[6], 2800, .5, 30); FX.shake = Math.min(1.4, FX.shake + .65);
  sfx('explode', f.x, f.z, 1.2, .25); sfx('cannon', f.x, f.z, .7, .6);
  for (const m of G.mons) {
    if (!castable(m)) continue;
    const d = Math.hypot(m.x - f.x, m.z - f.z); if (d > f.r + m.rad * .5) continue;
    if (!m.def.boss && !m.fly) m.ks = Math.min(m.ks || 0, -3);
    castHit(m, f.dmg, 'blast', 0, 0); castTwist(m, f.dmg);
  }
}
function castTick(dt) {
  const C = CAST, B = G.B;
  for (const id of C.ids) if (C.cd[id] > 0) C.cd[id] = Math.max(0, C.cd[id] - dt);
  for (let i = C.falls.length - 1; i >= 0; i--) {
    const f = C.falls[i]; f.t -= dt; const u = 1 - Math.max(0, f.t) / f.T, h = 12 * (1 - u);
    fxPart(f.x + rr(-.15, .15), f.y + h, f.z + rr(-.15, .15), 0, -20, 0, .14, .5, f.col[0], f.col[1], f.col[2], { streak: 1 });
    if (f.t <= 0) { C.falls.splice(i, 1); castLand(f); }
  }
  for (let i = C.clouds.length - 1; i >= 0; i--) {
    const q = C.clouds[i]; q.t -= dt; q.tick -= dt;
    const a = Math.min(1, q.t / .8, (q.T - q.t) / .3 + .3);
    // A green glow on the ground, rolling smoke inside, motes rising and a bright edge so the area reads.
    q.glow = (q.glow || 0) - dt; if (q.glow <= 0) { q.glow = .2; fxTimed(0, q.x, q.y + .12, q.z, q.r * 2.3, q.r * 2.3, .35, 1.5, .25, .5 * a, .45, { ground: true }); }
    if (rnd() < dt * 26) { const r = q.r * Math.sqrt(rnd()), an = rnd() * TAU, x = q.x + Math.cos(an) * r, z = q.z + Math.sin(an) * r; fxSmoke(x, B.heightAt(x, z) + .3, z, rr(-.25, .25), rr(.25, .7), rr(-.25, .25), rr(1.3, 2.2), rr(.8, 1.3), 1.8, .5, .9, .32, .85 * a, { drag: 1 }); }
    if (rnd() < dt * 30) { const r = q.r * Math.sqrt(rnd()), an = rnd() * TAU, x = q.x + Math.cos(an) * r, z = q.z + Math.sin(an) * r; fxPart(x, B.heightAt(x, z) + .2, z, 0, rr(.6, 1.4), 0, rr(.8, 1.4), rr(.09, .15), 1.1 * a, 3.6 * a, .7 * a, { drag: .5, wob: 1, rise: .3 }); }
    if (rnd() < dt * 40) { const an = rnd() * TAU, x = q.x + Math.cos(an) * q.r, z = q.z + Math.sin(an) * q.r; fxPart(x, B.heightAt(x, z) + .15, z, 0, rr(.3, .8), 0, rr(.4, .7), .08, .8 * a, 2.8 * a, .4 * a, { drag: 1, rise: .2 }); }
    if (q.tick <= 0) {
      q.tick = .5;
      for (const m of G.mons) {
        if (!castable(m)) continue;
        if (Math.hypot(m.x - q.x, m.z - q.z) > q.r + m.rad * .5) continue;
        poisonMonster(m, q.dose, C.src); slowMonster(m, q.slow, .8);
        if (!q.seen.has(m)) { q.seen.add(m); castTwist(m, q.dose * 3); fxSparks(m.x, m.y + m.hitH, m.z, 5, 2, .5, 2, .4, { size: .06, grav: 2 }); }
      }
    }
    if (q.t <= 0) C.clouds.splice(i, 1);
  }
  // Poison the smoke laid on: counted (roughly) as ability damage for the balance numbers.
  for (const m of G.mons) if (m.poisonBy === C.src && m.poisonT > 0 && m.hp > 0) C.dealt += Math.min(m.hp, m.poisonD * m.poisonN * dt);
  // While the player aims, the beacon gathers fire.
  if (UI.aim && B) { C.glowT -= dt; if (C.glowT <= 0) { C.glowT = .08; const b = B.beacon, c = castCol(); fxSparks(b.x, b.y + 4.2, b.z, 3, 2.5, c[0], c[1], c[2], { size: .07, grav: -1 }); } }
  castAI(dt);
}
// Best place for an ability right now (the AI uses this; so does fireNova).
function castPick(id) {
  const B = G.B; if (!B) return null; const b = B.beacon, st = castStat(id), list = G.mons.filter(m => castable(m) && m.vis && !m.dark);
  if (!list.length) return null;
  if (id === 'lance') {
    let best = null, bs = 0;
    for (const t of list) {
      const dx = t.x - b.x, dz = t.z - b.z, l = Math.hypot(dx, dz); if (l < 1.5 || l > st.len) continue; const ux = dx / l, uz = dz / l; let sc = 0, n = 0, boss = false;
      for (const m of list) { const ax = m.x - b.x, az = m.z - b.z, al = ax * ux + az * uz; if (al >= 0 && al <= st.len && Math.abs(ax * uz - az * ux) <= st.w + m.rad * .5) { sc += Math.min(m.hp, st.dmg) * (m.def.boss ? 2 : 1); n++; boss = boss || !!m.def.boss; } }
      if (sc > bs) { bs = sc; best = { x: t.x, z: t.z, sc, n, boss }; }
    }
    return best;
  }
  const r = st.r, val = id === 'nova' ? st.dmg : st.dps * 2;
  let best = null, bs = 0;
  for (const t of list) {
    if (!castValid(id, t.x, t.z) || (id === 'smog' && t.fly)) continue;
    let sx = 0, sz = 0, n = 0, sc = 0, boss = false;
    for (const m of list) if (Math.hypot(m.x - t.x, m.z - t.z) <= r * .8) { sx += m.x; sz += m.z; n++; sc += Math.min(m.hp, val) * (m.def.boss ? 2 : 1); boss = boss || !!m.def.boss; }
    if (sc > bs) { bs = sc; best = { x: sx / n, z: sz / n, sc, n, boss }; }
  }
  return best;
}
function castAI(dt) {
  const C = CAST; if (UI.playerActive() || G.phase !== 'play') return;
  C.aiT -= dt; if (C.aiT > 0) return; C.aiT = rr(1.2, 2.2);
  for (const id of C.ids) {
    if (!castReady(id)) continue;
    const p = castPick(id), st = castStat(id), val = id === 'smog' ? st.dps * 2 : st.dmg;
    // A cluster of three or more (or a boss) worth most of one hit.
    if (p && (p.n >= 3 || p.boss) && p.sc >= val * .8 && castFire(id, p.x, p.z)) { C.aiT = rr(3, 5); return; }
  }
}
function fireNova() { const p = castPick('nova'); return p ? castFire('nova', p.x, p.z) : false; }
BEACON.cast = { CAST, castFire, castStat, castValid, castPick, castReady, castOK, castInfo }; // for tests (window.__cw.BEACON.cast)
// The lobby's beacon drawer.
function beaconHTML(L, esc) {
  let h = '<p class="lb-note">' + esc(L('答對 +1 精華 · 每波 +3 · 每層 +10', 'Right answer +1 ember · wave +3 · floor +10')) + '</p><p class="bc-have"><b>' + BEACON.ember() + '</b> ' + esc(L('烽火精華', 'embers')) + '</p><div class="bc-grid">';
  for (const [id, icon, zh, en, dz, de] of BEACON.SK) {
    const n = BEACON.lv(id), c = BEACON.cost(id), max = n >= BEACON.MAX, can = !max && BEACON.ember() >= c;
    h += '<div class="bc-sk"><canvas data-icon="' + icon + '" width="26" height="26" aria-hidden="true"></canvas><div class="bc-tx"><b>' + esc(L(zh, en)) + '</b><small>' + esc(L(dz, de)) + '</small>' + (castInfo(id) ? '<small class="bc-num" style="color:#d9b070">' + esc(L(castInfo(id)[0], castInfo(id)[1])) + '</small>' : '') + '<span class="bc-pips" aria-label="' + n + '/' + BEACON.MAX + '">' + '<i class="on"></i>'.repeat(n) + '<i></i>'.repeat(BEACON.MAX - n) + '</span></div>' +
      '<button type="button" class="lb-btn sm bc-buy" data-act="bup" data-k="' + id + '"' + (can ? '' : ' disabled') + '>' + (max ? esc(L('滿級', 'Max')) : '+ ' + c) + '</button></div>';
  }
  return h + '</div>';
}
