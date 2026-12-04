
// Elemental reactions, level-6 ultimates and the boss weak point.
//
// Reactions: every direct hit from an elemental tower marks the monster with that element for a few
// seconds. A hit of a second element on a marked (or burning, frozen, poisoned, rain-soaked) monster sets
// off a reaction: shock on wet = conduct, fire on frozen = melt, ice on burning = steam burst, steel on
// frozen = shatter, wind on burning = firestorm, fire on poisoned = toxic blast, light on charged =
// overload, shock on frozen = superconduct.
const REACT = {
  conduct: { zh: '導電', en: 'Conduct', col: '#8fd0ff', rgb: [.6, 1.2, 2.6] },
  melt: { zh: '融化', en: 'Melt', col: '#ffb070', rgb: [2.6, 1.2, .4] },
  steam: { zh: '蒸氣爆', en: 'Steam burst', col: '#e6f2ff', rgb: [1.6, 1.8, 2] },
  shatter: { zh: '碎冰', en: 'Shatter', col: '#bfe8ff', rgb: [1, 1.8, 2.6] },
  firestorm: { zh: '火旋風', en: 'Firestorm', col: '#ff9040', rgb: [2.8, 1, .3] },
  toxic: { zh: '毒爆', en: 'Toxic blast', col: '#b0ff60', rgb: [1, 2.4, .4] },
  overload: { zh: '過載', en: 'Overload', col: '#fff080', rgb: [2.6, 2.4, .8] },
  superc: { zh: '超導', en: 'Superconduct', col: '#c0a8ff', rgb: [1.4, 1, 2.6] },
};
// [first element, second element, reaction] as shown in the how-to and the codex.
const REACT_PAIRS = [['wet', 'shock', 'conduct'], ['ice', 'fire', 'melt'], ['fire', 'ice', 'steam'], ['ice', 'steel', 'shatter'], ['fire', 'wind', 'firestorm'], ['poison', 'fire', 'toxic'], ['shock', 'light', 'overload'], ['ice', 'shock', 'superc']];
const RX = { busy: false, textT: 0, n: 0 };
const mkOn = (m, e) => m.mk === e && G.t - m.mkAt < 3.2;
const isWet = m => (m.wetU > G.t) || (!m.fly && (WX_STATE.kind === 'rain' || WX_STATE.kind === 'storm'));
const isCold = m => m.frostT > 0 || mkOn(m, 'ice');
const isHot = m => m.burnT > 0 || mkOn(m, 'fire');
const near = (m, r, n) => { const out = []; for (const o of G.mons) { if (o === m || o.dead || o.hp <= 0 || o.under || !o.vis) continue; const d = dist2(o.x, o.z, m.x, m.z); if (d < r * r) out.push([d, o]); } out.sort((a, b) => a[0] - b[0]); return out.slice(0, n).map(a => a[1]); };
function rxShow(m, k) {
  QUEST.add('react');
  const R = REACT[k]; RX.n++; ACH.add('react');
  if (G.t - RX.textT > .3) { RX.textT = G.t; UI.floatText(m.x, m.y + m.hitH + .9, m.z, QZ.L(R.zh, R.en) + '!', R.col, 0, 0); }
  fxSparks(m.x, m.y + m.hitH, m.z, 10, 4.5, R.rgb[0], R.rgb[1], R.rgb[2], { size: .07, grav: 4 });
  fxRing(m.x, m.y, m.z, 1.4, R.rgb, .45, .7);
}
// Called from modHit for direct tower hits. Returns the damage multiplier.
function react(m, dmg, kind, tower) {
  if (RX.busy || !tower || kind === 'burn' || kind === 'poison') return soakMul(m, tower);
  const e = ELEM[tower.kind]; if (!e) return 1;
  let mul = 1, k = null;
  if (!(m.rxAt > G.t - .7)) {
    if (e === 'shock' && isWet(m)) k = 'conduct';
    else if (e === 'shock' && isCold(m)) k = 'superc';
    else if (e === 'fire' && isCold(m)) k = 'melt';
    else if (e === 'fire' && m.poisonT > 0) k = 'toxic';
    else if (e === 'ice' && isHot(m)) k = 'steam';
    else if (e === 'steel' && isCold(m)) k = 'shatter';
    else if (e === 'wind' && isHot(m)) k = 'firestorm';
    else if (e === 'light' && mkOn(m, 'shock')) k = 'overload';
  }
  if (k) {
    m.rxAt = G.t; RX.busy = true; rxShow(m, k);
    const by = tower.alive ? tower : null, top = [m.x, m.y + m.hitH, m.z];
    try {
      if (k === 'conduct') { mul = 1.5; for (const o of isSoaked(m) ? near(m, SOAK.chainR, SOAK.chainN) : near(m, 3.2, 3)) { fxBolt(top, [o.x, o.y + o.hitH, o.z], .22, [.6, 1.1, 2.6], .07); hitMonster(o, dmg * .6, 'bolt', 0, 0, by); } sfx('zap', m.x, m.z, .5, rnd()); }
      else if (k === 'superc') { mul = 1.3; m.sunT = 4; m.sunF = Math.max(m.sunF || 0, .25); }
      else if (k === 'melt') { mul = 2; m.frostT = 0; m.slowT = Math.min(m.slowT, .2); m.wetU = G.t + 4; fxSmoke(m.x, m.y + m.hitH, m.z, 0, 1.4, 0, 1.2, .5, 1.6, 1, 1, 1, .35, { drag: .6, rise: .3 }); sfx('ignite', m.x, m.z, .5, .3); }
      else if (k === 'toxic') { const p = Math.max(dmg, (m.poisonD || 0) * (m.poisonN || 1) * 4); m.poisonT = 0; m.poisonN = 0; fxTimed(4, m.x, m.y + .08, m.z, 4.4, 4.4, 1, 2.4, .4, .7, .5, { ground: true }); for (const o of near(m, 2.3, 8).concat([m])) hitMonster(o, p, 'blast', o.x - m.x, o.z - m.z, by); sfx('squelch', m.x, m.z, .7, .4); }
      else if (k === 'steam') { const p = dmg * 2 + (m.burnD || 0) * 3; m.burnT = 0; m.burnD = 0; for (let i = 0; i < 6; i++) fxSmoke(m.x + rr(-.5, .5), m.y + m.hitH, m.z + rr(-.5, .5), rr(-.6, .6), rr(.8, 1.8), rr(-.6, .6), rr(1, 1.6), .5, 2, 1, 1, 1, .4, { drag: .6, rise: .3 }); for (const o of near(m, 2.4, 8).concat([m])) { slowMonster(o, .4, 2); o.wetU = G.t + 4; hitMonster(o, p, 'blast', 0, 0, by); } sfx('splash', m.x, m.z, .6, .5); }
      else if (k === 'shatter') { mul = 1.8; m.frostT = 0; for (const o of near(m, 2.6, 3)) { fxBolt(top, [o.x, o.y + o.hitH, o.z], .16, [1, 1.8, 2.6], .05); hitMonster(o, dmg * .5, 'pierce', 0, 0, by); } fxSparks(m.x, m.y + m.hitH, m.z, 16, 6, 1.2, 1.8, 2.6, { size: .08, grav: 8 }); sfx('crumble', m.x, m.z, .5, .7); }
      else if (k === 'firestorm') { const bd = Math.max(m.burnD || 0, dmg * .5); fxSpiral(m.x, m.y, m.z, 20, 1.2, [2.8, 1, .3], 2.5); for (const o of near(m, 2.8, 6)) if (o.elite !== 'warded') { o.burnT = 3.5; o.burnD = Math.max(o.burnD || 0, bd); o.burnBy = by; fxBolt(top, [o.x, o.y + o.hitH, o.z], .2, [2.8, 1, .3], .06); } sfx('whoomp', m.x, m.z, .6, .5); }
      else if (k === 'overload') { mul = 1.4; stunMonster(m, .8); lightFlash(m.x, m.y + m.hitH, m.z, 0xfff0a0, 300, .2, 10); sfx('zap', m.x, m.z, .6, .9); }
    } finally { RX.busy = false; }
  }
  if (e === 'shock' || e === 'fire' || e === 'ice' || e === 'light') { m.mk = e; m.mkAt = G.t; }
  return mul * soakMul(m, tower);
}
// Soaked monsters (Environs, 89n-environs.js: flood water or slush sets m.soakU). Shock does x1.6 and its
// conduct chain reaches 5 monsters within 5; fire (burning too) does half; ice towers' slows and freezes
// last twice as long. Weather rain only makes a monster wet (conduct), not soaked.
const SOAK = { shock: 1.6, fire: .5, ice: 2, chainR: 5, chainN: 5 };
const isSoaked = m => m.soakU > G.t && !m.fly;
function soakMul(m, tower) {
  if (!tower || !isSoaked(m)) return 1;
  const e = ELEM[tower.kind];
  if (e === 'ice' && m.slowT > 0 && m.elite !== 'warded') m.frostT = Math.max(m.frostT || 0, m.slowT);
  return e === 'shock' ? SOAK.shock : e === 'fire' ? SOAK.fire : 1;
}
{ const slow0 = slowMonster; slowMonster = function (m, f, t) { return slow0(m, f, isSoaked(m) ? t * SOAK.ice : t); }; }

// Ultimates: a level-6 tower gets one strong skill on a 50-second cooldown. In learning mode it needs a
// right answer first. The upgrade button becomes the ultimate button; U fires it.
const ULT_CD = 50;
const ULT = {
  fire: { zh: '烈焰風暴', en: 'Inferno', dz: '範圍內所有怪物受重創並持續燃燒。', de: 'Blasts and burns every monster in range.' },
  shock: { zh: '雷霆萬鈞', en: 'Thunderfall', dz: '十道落雷擊中範圍內的怪物並令其暈眩。', de: 'Ten lightning bolts strike and stun monsters in range.' },
  ice: { zh: '絕對零度', en: 'Deep freeze', dz: '冰封範圍內所有怪物 3.5 秒。', de: 'Freezes every monster in range for 3.5 seconds.' },
  steel: { zh: '萬箭齊發', en: 'Barrage', dz: '二十四支箭射向範圍內的怪物。', de: 'Twenty-four bolts rain on monsters in range.' },
  light: { zh: '聖光審判', en: 'Judgement', dz: '一道天光重擊範圍內最強的怪物。', de: 'A pillar of light smites the strongest monster in range.' },
  wind: { zh: '狂風怒號', en: 'Tempest', dz: '把範圍內的怪物吹回去並減速。', de: 'Blows monsters in range back and slows them.' },
  poison: { zh: '瘟疫之雲', en: 'Plague cloud', dz: '令範圍內的怪物中三層劇毒。', de: 'Gives every monster in range three doses of strong poison.' },
  guard: { zh: '援軍', en: 'Rally', dz: '士兵回滿生命，附近的塔修復四成。', de: 'Heals the footmen fully and repairs nearby towers by 40%.' },
  banner: { zh: '戰吼', en: 'War cry', dz: '附近所有塔 10 秒內攻速加倍。', de: 'Towers nearby attack twice as fast for 10 seconds.' },
  alchemy: { zh: '點石成金', en: 'Midas touch', dz: '立即煉出一大筆金幣。', de: 'Brews a big pile of gold at once.' },
};
const ultKey = t => ULT[t.kind] ? t.kind : ELEM[t.kind];
const ultName = t => { const u = ULT[ultKey(t)]; return u ? QZ.L(u.zh, u.en) : ''; };
const ultReady = t => !!t && t.alive && t.lvl >= TOWER_MAX && t.state === 'active' && !(t.down > 0) && !(t.ultT > 0) && !!ULT[ultKey(t)];
const ultPower = () => 90 * (1 + .3 * G.level) * MOD.dmg;
function ultTargets(t, mul = 1, air = true) { const r = towerRange(t.kind, t.lvl) * mul, out = []; for (const m of G.mons) if (!m.dead && m.hp > 0 && m.vis && !m.under && (air || !m.fly) && dist2(m.x, m.z, t.x, t.z) < r * r) out.push(m); return out; }
const ULT_NEEDS_FOES = { fire: 1, shock: 1, ice: 1, steel: 1, light: 1, wind: 1, poison: 1 };
function fireUlt(t) {
  if (!ultReady(t) || G.phase !== 'play') return false;
  const k = ultKey(t), P = ultPower(), top = towerTop(t), foes = ultTargets(t, 1.3);
  if (ULT_NEEDS_FOES[k] && !foes.length) return false;
  t.ultT = ULT_CD * (artOn('astro') ? .8 : 1); ACH.add('ult');
  const col = { fire: [2.8, 1, .3], shock: [.7, 1.3, 2.8], ice: [1, 1.9, 2.8], steel: [2.2, 2, 1.6], light: [2.8, 2.5, 1.2], wind: [1.2, 2.4, 1.6], poison: [1, 2.4, .4], guard: [2.4, 2, 1], banner: [2.8, 1.2, .5], alchemy: [2.8, 2.2, .6] }[k];
  fxPillar(t.x, t.y, t.z, col, top + 6, .9, 1.2); fxRing(t.x, t.y + .05, t.z, towerRange(t.kind, t.lvl) * 1.3, col, .8, .6); lightFlash(t.x, t.y + top, t.z, 0xfff0c0, 900, .5, 24);
  UI.floatText(t.x, t.y + top + 1.2, t.z, ultName(t) + '!', '#ffe68a', 0, 1); FX.shake = Math.min(1, FX.shake + .35); sfx('horn', t.x, t.z, .7, .6);
  if (k === 'fire') { for (const m of foes) { fxExplosion(m.x, m.y + .3, m.z, .5); hitMonster(m, P * 1.6, 'blast', 0, 0, t); if (!m.dead && m.elite !== 'warded') { m.burnT = 5; m.burnD = Math.max(m.burnD || 0, P * .25); m.burnBy = t; } } }
  else if (k === 'shock') { for (let i = 0; i < 10; i++) { const m = foes[i % foes.length]; setTimeout(() => { if (m.dead || m.hp <= 0) return; skyBolt(m.x, m.y + m.hitH, m.z, () => { hitMonster(m, P * .9, 'bolt', 0, 0, t.alive ? t : null); stunMonster(m, 1); }); }, i * 90); } }
  else if (k === 'ice') { for (const m of foes) { stunMonster(m, m.def.boss ? 3.3 : 3.5); m.frostT = 3.5; slowMonster(m, .6, 5); hitMonster(m, P * .5, 'cold', 0, 0, t); fxSparks(m.x, m.y + m.hitH, m.z, 8, 3, 1, 1.9, 2.8, { size: .08, grav: 3 }); } sfx('crumble', t.x, t.z, .6, .9); }
  else if (k === 'steel') { for (let i = 0; i < 24; i++) setTimeout(() => { const live = foes.filter(m => !m.dead && m.hp > 0); if (!live.length) return; const m = live[i % live.length]; fxBolt([t.x, t.y + top, t.z], [m.x, m.y + m.hitH, m.z], .12, [2.2, 2, 1.6], .05); hitMonster(m, P * .4, 'pierce', 0, 0, t.alive ? t : null); }, i * 40); }
  else if (k === 'light') { const m = foes.reduce((a, b) => (b.hp > a.hp ? b : a)); fxPillar(m.x, m.y, m.z, [2.8, 2.5, 1.2], 14, 1.1, 1.6); fxRing(m.x, m.y + .05, m.z, 2.4, [2.8, 2.5, 1.2], .7, .9); hitMonster(m, P * 7, 'bolt', 0, 0, t); stunMonster(m, 1.2); }
  else if (k === 'wind') { for (const m of foes) { if (!m.def.boss) m.ks = Math.min(m.ks || 0, -14); slowMonster(m, .5, 4); hitMonster(m, P * .4, 'blast', 0, 0, t); } fxSpiral(t.x, t.y, t.z, 40, 3, [1.2, 2.4, 1.6], 4); sfx('whoomp', t.x, t.z, .8, .3); }
  else if (k === 'poison') { for (const m of foes) { for (let i = 0; i < 3; i++) poisonMonster(m, P * .18, t); fxTimed(4, m.x, m.y + .08, m.z, 2.2, 2.2, 1, 2.4, .4, .6, .8, { ground: true }); } sfx('squelch', t.x, t.z, .8, .2); }
  else if (k === 'guard') { for (const f of G.men) if (!f.dead && f.tower === t) { f.hp = f.maxHp; fxSparks(f.x, f.y + .6, f.z, 8, 2, 1, 2.4, 1, { size: .06 }); } for (const o of G.towers) if (o.alive && o !== t && dist2(o.x, o.z, t.x, t.z) < 64) { o.hp = Math.min(towerMaxHp(o), o.hp + towerMaxHp(o) * .4); if (o.down > 0) o.down = Math.min(o.down, .5); fxPillar(o.x, o.y, o.z, [1, 2.4, 1], towerTop(o) + 2, .6, .7); } }
  else if (k === 'banner') { for (const o of G.towers) if (o.alive && dist2(o.x, o.z, t.x, t.z) < 81) { o.surgeT = Math.max(o.surgeT || 0, 10); fxPillar(o.x, o.y, o.z, [2.8, 1.2, .5], towerTop(o) + 2, .6, .7); } }
  else if (k === 'alchemy') { const g = Math.round(120 + 40 * G.level); dropCoins(t.x, t.y + top, t.z, g, 16); ACH.add('alchemy', g); UI.floatText(t.x, t.y + top + 2, t.z, '+' + g, '#ffd75a', .2, 1); sfx('coin', t.x, t.z, 1, 1); }
  return true;
}
// Per-frame: cooldowns, a glow on towers whose ultimate is ready, the AI commander using them, and the
// boss weak point.
let _ultAI = 0;
function comboTick(dt) {
  for (const t of G.towers) {
    if (!t.alive) continue;
    if (t.ultT > 0) t.ultT = Math.max(0, t.ultT - dt);
    if (ultReady(t) && G.phase === 'play' && rnd() < dt * 3) { const top = towerTop(t), a = rnd() * TAU; fxPart(t.x + Math.cos(a) * .5, t.y + top + .4, t.z + Math.sin(a) * .5, 0, rr(1.5, 2.5), 0, rr(.5, .8), rr(.06, .1), 2.8, 2.4, 1, { drag: .5 }); }
  }
  _ultAI -= dt;
  if (_ultAI <= 0 && !QZ.on && !UI.playerActive()) { _ultAI = 1; for (const t of G.towers) if (ultReady(t)) { const n = ultTargets(t, 1.3).length, k = ultKey(t); if (n >= 4 || (k === 'guard' && t.hp < towerMaxHp(t) * .6) || k === 'alchemy' || (k === 'light' && G.bossAlive && n)) { fireUlt(t); break; } } }
  weakTick(dt);
}

// Boss weak point: while a boss is on the road, answer a question (B) to expose it. An exposed boss
// takes 50% more damage for 20 seconds. One try every 30 seconds.
const WEAK = { cd: 0, T: 20, MUL: 1.5 };
function liveBoss() { let b = null; for (const m of G.mons) if (m.def.boss && !m.dead && !m.dying && m.hp > 0 && m.vis) { b = m; break; } return b; }
function weakAvailable() { return G.phase === 'play' && WEAK.cd <= 0 && (() => { const b = liveBoss(); return b && !(b.weakT > 0); })(); }
function exposeBoss() {
  const b = liveBoss(); if (!b) return false;
  b.weakT = WEAK.T; ACH.add('weak');
  fxPillar(b.x, b.y, b.z, [2.8, .6, .4], b.def.top + 6, .9, 1.4); fxRing(b.x, b.y + .05, b.z, 2.6, [2.8, .6, .4], .7, .9);
  UI.floatText(b.x, b.y + b.def.top + 1.4, b.z, QZ.L('弱點暴露！', 'Weak point!'), '#ff8070', 0, 1); sfx('clash', b.x, b.z, 1, .2);
  UI.banner(QZ.L(QZ.mname(b.type) + '的弱點暴露了：傷害 +50%', QZ.mname(b.type) + ' is exposed: +50% damage'), 2.6, false);
  return true;
}
function tryWeak() {
  if (!weakAvailable()) return false;
  WEAK.cd = 30;
  const b = liveBoss();
  return QZ.ask({ zh: '找出' + QZ.mname(b.type) + '的弱點（傷害 +50%，' + WEAK.T + ' 秒）', en: 'Find the weak point of the ' + QZ.mname(b.type) + ' (+50% damage for ' + WEAK.T + 's)', pref: 3, at: b }, exposeBoss);
}
function weakTick(dt) {
  if (WEAK.cd > 0) WEAK.cd -= dt;
  for (const m of G.mons) {
    if (!(m.weakT > 0) || m.dead) continue;
    m.weakT -= dt;
    const y = m.y + m.def.top * m.scale / m.def.scale + .9, a = G.t * 3;
    for (let i = 0; i < 4; i++) { const q = a + i * HPI; FX.add.push(m.x + Math.cos(q) * .6, y, m.z + Math.sin(q) * .6, .2, .2, 0, 0, 2.8, .5, .4, .9, 0, 0, 0, 0); }
    FX.add.push(m.x, y, m.z, .5, .5, 0, 0, 2.8, .6, .4, .7, 0, 0, 0, 0);
  }
  if (!QZ.on && !UI.playerActive() && weakAvailable() && rnd() < dt / 4) { WEAK.cd = 30; exposeBoss(); }
}
const weakMul = m => (m.weakT > 0 ? WEAK.MUL : 1);
