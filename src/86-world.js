
// Round 15: a world that changes under you.
//  - Weather you can see: each kind shifts the light, colour and haze, and lasts 1.5-2.5 minutes.
//  - Night (a weather) and a boss's eclipse make any land dark, so lanterns matter everywhere.
//  - Tunnels: stretches of road under rock where monsters cannot be seen or hit.
//  - Mud slows monsters; ice speeds them up.
//  - Nests beside the road release monsters partway along during a wave.
//  - Rune pads: some pads empower the tower built on them (damage, range or speed).

// ---- Weather look ----
const WX_LOOK = {
  rain: { mi: .65, hi: .85, expo: .84, sat: .85, mist: .05, lift: [0, .002, .006] },
  storm: { mi: .5, hi: .72, expo: .74, sat: .78, mist: .08, lift: [0, .002, .008] },
  snow: { expo: 1.04, sat: .8, mist: .06, lift: [.008, .01, .014] },
  blizzard: { expo: .95, sat: .65, mist: .16, lift: [.014, .016, .022] },
  heat: { sat: 1.12, expo: 1.06, lift: [.014, .006, 0] },
  ash: { sat: .72, expo: .84, mist: .08, lift: [.008, .005, .004] },
  sand: { sat: .85, mist: .14, lift: [.018, .011, .004] },
  fog: { sat: .8, mist: .2, lift: [.006, .008, .008] },
  glow: { sat: 1.12, lift: [.01, .003, .018] },
  night: { mi: .22, hi: .32, expo: .52, sat: .8 },
  gas: { sat: .85, mist: .1, lift: [.004, .011, .002] },
};
const ECLIPSE = { t: 0 };
function isDarkNow() { return !!(G.B && (G.B.bio.dark || WX_STATE.kind === 'night' || ECLIPSE.t > 0)); }
function weatherLook() {
  if (!G.B || !LOOK.bio) return;
  const L = lookOf(G.B.bio), w = WX_LOOK[WX_STATE.kind], e = ECLIPSE.t > 0;
  if (w) {
    if (w.mi) L.mi[0] *= w.mi; if (w.hi) L.hi[0] *= w.hi; if (w.expo) L.grade[1] *= w.expo; if (w.sat) L.grade[0] *= w.sat;
    if (w.mist) L.mist[3] += w.mist; if (w.lift) for (let i = 0; i < 3; i++) L.lift[i] += w.lift[i];
  }
  if (e) { L.mi[0] *= .2; L.hi[0] *= .3; L.grade[1] *= .5; L.lift[0] += .006; L.lift[2] += .012; }
  LOOK.to = L;
}
function weatherSign(kind) {
  if (kind === 'storm' || kind === 'rain') lightFlash(CAM.x, 30, CAM.z, 0xcfe0ff, 2600, .25, 90);
  if (kind === 'night') sfx('roar', CAM.x, CAM.z, .25, .1);
}
Object.assign(LAND_WX, { ashen: ['clear', 'ash', 'rain', 'night'], fen: ['fog', 'rain', 'night', 'clear'], verdant: ['clear', 'rain', 'night', 'fog'], storm: ['rain', 'storm', 'night'], dunes: ['heat', 'sand', 'night', 'clear'] });

// Eclipse: some bosses smother the light for 12 seconds every so often.
Object.assign(MON.lich, { eclipse: 22 }); Object.assign(MON.queen, { eclipse: 26 }); Object.assign(MON.warden, { eclipse: 24 }); Object.assign(MON.king, { eclipse: 28 });
function eclipseTick(dt) {
  if (ECLIPSE.t > 0) { ECLIPSE.t -= dt; if (ECLIPSE.t <= 0) { weatherLook(); UI.banner(QZ.L('光明回來了', 'The light returns'), 2, false); } }
  for (const m of G.mons) {
    if (!m.def.eclipse || m.dead || m.dying || !m.vis || !(G.B.machines || []).some(q => q.kind === 'lamp')) continue;
    m.eclT = (m.eclT === undefined ? m.def.eclipse * .5 : m.eclT) - dt;
    if (m.eclT > 0) continue;
    m.eclT = m.def.eclipse; ECLIPSE.t = 12; weatherLook();
    fxSpiral(m.x, m.y, m.z, 40, 2.4, [.4, .2, .9], 8); fxRing(m.x, m.y + .05, m.z, 8, [.35, .15, .8], 1.2, .9); sfx('roar', m.x, m.z, 1, .05);
    UI.banner(QZ.L(QZ.mname(m.type) + '召喚黑暗！→ 點亮烽燈', QZ.mname(m.type) + ' calls the dark! → light the lamps'), 3, true);
  }
}
let _boltT = 0;
function stormSky(dt) {
  if (WX_STATE.kind !== 'storm' || G.phase !== 'play') return;
  _boltT -= dt; if (_boltT > 0) return; _boltT = rr(4, 9);
  lightFlash(CAM.x + rr(-20, 20), 34, CAM.z + rr(-20, 20), 0xd8e8ff, 3200, .18, 100); setTimeout(() => sfx('explode', CAM.x, CAM.z, .25, .05), 400);
}

// ---- Board features (built with the board) ----
// Tunnels only where they belong (the mine and the crystal caverns), never on floors 1-3, at most one.
const TUNNEL_LANDS = { deep: 1, crystal: 1 };
const tunnelCount = B => TUNNEL_LANDS[B.bio.key] && (B.floor || 0) >= 3 ? 1 : 0;
// The tunnel's stretch is chosen before the pads are built: a dry stretch away from the cave, the castle and
// the gap, and any pad beside it (where a tower could only watch the tunnel roof) is taken out.
function planTunnel(B) {
  if (!tunnelCount(B)) return null;
  const rng = makeRng((B.seed || 1) * 2711 + 3), ptAt = s => { const i = clamp(Math.round(s / PATH_STEP), 1, B.n - 2); return [B.px[i], B.pz[i]]; };
  for (let k = 0; k < 40; k++) {
    const len = rng.range(5, 7.5), s0 = rng.range(B.L * .22, B.L * .78 - len), s1 = s0 + len;
    let ok = true; for (let s = s0 - 1; s <= s1 + 1 && ok; s += .8) { const p = ptAt(s); if (B.inGorge(p[0], p[1], 1.5) || (B.dStrAt && B.dStrAt(p[0], p[1]) < 3)) ok = false; }
    if (!ok) continue;
    const near = q => { for (let s = s0; s <= s1; s += .5) { const p = ptAt(s); if (dist2(p[0], p[1], q.x, q.z) < 4.6 * 4.6) return true; } return false; };
    const drop = B.pads.filter(near); if (B.pads.length - drop.length < 8) continue;
    for (const q of drop) B.pads.splice(B.pads.indexOf(q), 1);
    return { s0, s1 };
  }
  return null;
}
const WORLD = { tunnels: { deep: 2, ashen: 1, storm: 1, gloom: 1, crystal: 1, dunes: 1, ember: 1, rift: 1, oasis: 1, thaw: 1 }, ice: { frost: 2, crystal: 1, rift: 1, thaw: 1 }, mud: { fen: 2, verdant: 1, gloom: 1, ashen: 1, storm: 1, dunes: 1, deep: 1, oasis: 1, thaw: 1 }, nests: { oasis: 'scarab', thaw: 'wolf', ashen: 'skel', verdant: 'spider', fen: 'toad', gloom: 'wolf', dunes: 'scarab', deep: 'rat', frost: 'wolf', storm: 'bat', crystal: 'wisp', ember: 'bomber', rift: 'wolf' } };
function worldDress(X) {
  const { B, rng, free } = X, H = X.H;
  B.tunnels = []; B.roadZ = []; B.nests = [];
  if (B.bio.split) splitSeam(X);
  const key = B.bio.key, step = .55;
  const ptAt = s => { const i = clamp(Math.round(s / PATH_STEP), 1, B.n - 2); return { x: B.px[i], z: B.pz[i], tx: B.tx[i], tz: B.tz[i] }; };
  const clearOf = (s0, s1, pad) => { for (let s = s0; s <= s1; s += .8) { const p = ptAt(s); if (B.inGorge(p.x, p.z, 1.5)) return false; for (const q of B.pads) if (dist2(q.x, q.z, p.x, p.z) < pad * pad) return false; if (B.dStrAt && B.dStrAt(p.x, p.z) < 3) return false; } return true; };
  const used = (s0, s1) => B.tunnels.concat(B.roadZ).some(z => s0 < z.s1 + 2 && s1 > z.s0 - 2);
  const pick = (len, pad) => { for (let k = 0; k < 30; k++) { const s0 = rng.range(B.L * .22, B.L * .78 - len), s1 = s0 + len; if (!used(s0, s1) && clearOf(s0, s1, pad)) return [s0, s1]; } return null; };
  // Tunnels: rock walls and a roof over the road, with stone portals at both ends.
  for (const T0 of B.tunPlan ? [B.tunPlan] : []) {
    const r = [T0.s0, T0.s1]; B.tunnels.push({ s0: r[0], s1: r[1] });
    const w = ROAD_HALF + .5, cols = [COL.stoneD, COL.stone, COL.stoneL];
    for (let s = r[0]; s <= r[1] + .01; s += step) {
      const p = ptAt(s), a = Math.atan2(-p.tz, p.tx), nx = -p.tz, nz = p.tx, y = H(p.x, p.z), T = new Soup(), c = cols[Math.floor(rng() * 2)];
      for (const sg of [-1, 1]) T.box(step + .1, 2.5, .6, nx * w * sg, 1.1, nz * w * sg, c, { l: L_MASON, r: [0, a, 0] });
      T.box(step + .1, .45, w * 2 + .8, 0, 2.45, 0, mixC(COL.stoneD, COL.stone, rng()), { l: L_ROCK, r: [0, a, 0] });
      if (rng() < .7) T.rock(rng.range(.35, .7), rng.range(-.4, .4) * nx * w, 2.75, rng.range(-.4, .4) * nz * w, mixC(COL.stoneD, COL.stone, rng()));
      if (B.bio.cover && B.bio.cover[0] > .7 && rng() < .6) T.box(step + .1, .1, w * 2 + .6, 0, 2.72, 0, B.bio.coverCol, { l: L_PLAIN, r: [0, a, 0] });
      B.put(T, p.x, p.z, { y, ry: 0, ao: null });
    }
    for (const s of [r[0], r[1]]) {
      const p = ptAt(s), a = Math.atan2(-p.tz, p.tx), nx = -p.tz, nz = p.tx, y = H(p.x, p.z), T = new Soup();
      for (const sg of [-1, 1]) T.box(.7, 3.1, .8, nx * (w + .15) * sg, 1.45, nz * (w + .15) * sg, COL.stoneL, { l: L_MASON, r: [0, a, 0] });
      T.box(.8, .55, w * 2 + 1.6, 0, 3.05, 0, COL.stoneL, { l: L_MASON, r: [0, a, 0] });
      T.box(.5, .3, .5, 0, 3.45, 0, COL.stoneD, { l: L_MASON, r: [0, a, 0] });
      B.put(T, p.x, p.z, { y, ry: 0, ao: null });
    }
  }
  // Mud and ice on the road.
  const zone = (kind, n) => { for (let k = 0; k < n; k++) {
    const r = pick(rng.range(4, 6.5), 0); if (!r) continue; B.roadZ.push({ s0: r[0], s1: r[1], kind });
    for (let s = r[0]; s <= r[1]; s += .5) {
      const p = ptAt(s), a = Math.atan2(-p.tz, p.tx), T = new Soup(), y = H(p.x, p.z) + .03;
      if (kind === 'mud') { T.box(.6, .04, ROAD_HALF * 2 - .1, 0, 0, 0, [.07, .05, .035], { l: L_PLAIN, r: [0, a + rr(-.08, .08), 0], jit: 0 }); if (rng() < .5) T.box(.3, .05, .35, rr(-.3, .3), .02, rr(-.6, .6), [.16, .2, .24], { l: L_PLAIN, emis: .08, jit: 0, r: [0, rr(0, 3), 0] }); }
      else { T.box(.6, .04, ROAD_HALF * 2 - .1, 0, 0, 0, [.55, .72, .9], { l: L_PLAIN, r: [0, a + rr(-.05, .05), 0], emis: .12, jit: 0 }); if (rng() < .3) T.box(.18, .05, .5, rr(-.2, .2), .02, rr(-.6, .6), [.85, .95, 1.1], { l: L_PLAIN, emis: .3, jit: 0, r: [0, rr(0, 3), 0] }); }
      B.put(T, p.x, p.z, { y, ry: 0, ao: null });
    }
  } };
  zone('ice', featOn('ice', B) ? WORLD.ice[key] || 0 : 0); zone('mud', featOn('mud', B) ? WORLD.mud[key] || 0 : 0);
  // A nest beside the road, partway along.
  if (WORLD.nests[key] && featOn('nest', B)) for (let k = 0; k < 40; k++) {
    const s = rng.range(B.L * .25, B.L * .7), p = ptAt(s), side = rng.sign(), d = ROAD_HALF + rng.range(1.5, 2.6), x = p.x - p.tz * side * d, z = p.z + p.tx * side * d;
    if (B.inGorge(x, z, .8) || Math.abs(x) > BH - 2 || Math.abs(z) > BH - 2 || B.dRoadAt(x, z) < ROAD_HALF + .8 || X.slope(x, z) > .45 || B.pads.some(q => dist2(q.x, q.z, x, z) < 7.6) || (B.dStrAt && B.dStrAt(x, z) < 2)) continue;
    const T = new Soup(), y = H(x, z);
    for (let i = 0; i < 9; i++) { const a = i / 9 * TAU, r = rng.range(.22, .4); T.rock(r, Math.cos(a) * .85, r * .4, Math.sin(a) * .85, mixC(COL.stoneD, COL.stone, rng() * .6)); }
    T.cyl(.62, .08, 0, .04, 0, [.03, .02, .03], { n: 10, l: L_PLAIN, jit: 0 }); T.cyl(.35, .03, 0, .1, 0, [.9, .2, 1.2], { n: 8, l: L_PLAIN, emis: .8, jit: 0 });
    for (let i = 0; i < 4; i++) { const a = i / 4 * TAU + .4; T.seg([Math.cos(a) * .9, .2, Math.sin(a) * .9], [Math.cos(a) * .4, .9, Math.sin(a) * .4], .06, .03, COL.bark || COL.woodD, { l: L_WOOD, n: 4 }); }
    B.put(T, x, z, { y, ry: 0, ao: null }); B.nests.push({ s, x, z, type: WORLD.nests[key], t: rng.range(10, 18), warn: 0 });
    X.placed.push([x, z, 1.1]); break;
  }
  machinesDress(X);
}
// ---- Pad attributes (屬性) ----
// A pad can carry a rune: red +20% damage, blue +15% range, yellow +15% attack speed, and on later floors
// green (poison and slows from its tower last 40% longer) and white (its tower lights every monster in its
// range: seen in the dark, and ghosts lose their shield, for every tower). Each colour has its own gem shape.
// Rune lands (LAND_FEAT 'rune') carry every rune the floor allows; other lands get one or two from floor 4;
// floors 1-3 elsewhere are plain. On two-land maps with zones every pad also takes its land's element bonus.
const RUNE = {
  power: { zh: '符文：傷害 +20%', en: 'Rune: +20% damage', name: ['紅色符文', 'Red rune'], c: [5.5, .3, .32], hex: '#ff5a44', gem: 'oct' },
  range: { zh: '符文：射程 +15%', en: 'Rune: +15% range', name: ['藍色符文', 'Blue rune'], c: [.45, 1.1, 2.8], hex: '#4aa8ff', gem: 'spike' },
  haste: { zh: '符文：攻速 +15%', en: 'Rune: +15% speed', name: ['黃色符文', 'Yellow rune'], c: [2.3, 2.2, .3], hex: '#f2ec3a', gem: 'bolt' },
  venom: { zh: '符文：毒及減速時間 +40%', en: 'Rune: poison and slows last 40% longer', name: ['綠色符文', 'Green rune'], c: [.45, 2.4, .45], hex: '#5ee05a', gem: 'drop', from: 5 },
  sight: { zh: '符文：照亮射程內的怪物', en: 'Rune: lights monsters in its range', name: ['白色符文', 'White rune'], c: [2.3, 2.3, 2.6], hex: '#f4f0ff', gem: 'star', from: 8 },
};
const PAD_PLAIN = { key: 'plain', zh: '普通塔位', en: 'Plain pad', colour: '#9aa0ac', bonusZh: '', bonusEn: '' };
function assignPadAttrs(B, floor) {
  const rng = makeRng((B.seed || 1) * 4111 + 7), avail = Object.keys(RUNE).filter(k => floor >= (RUNE[k].from || 0));
  for (const p of B.pads) p.rune = null;
  let kinds;
  if (featOn('rune', B)) kinds = avail.slice();
  else if (floor >= 3) { const sh = avail.slice().sort(() => rng() - .5); kinds = sh.slice(0, floor >= 7 ? 2 : 1); }
  else return;
  if (B.duo) kinds = kinds.concat(kinds.length < 3 ? [avail[Math.floor(rng() * avail.length)]] : []);
  const pool = B.pads.slice().sort(() => rng() - .5), used = [];
  for (const k of kinds) {
    const p = pool.find(q => !q.rune && used.every(u => dist2(u.x, u.z, q.x, q.z) > 64)) || pool.find(q => !q.rune);
    if (!p) break; p.rune = k; used.push(p);
  }
}
const runeOf = t => (t && t.pad && t.pad.rune) || null;
// Everything the UI needs to show a pad's attribute in its own colour. zone: the land's element bonus on
// two-land maps (it applies to every pad on that land, rune or not).
function padAttr(pad) {
  const zk = pad ? zoneAt(pad.x, pad.z) : null, Z = zk ? ZONE[zk] : null, e = Z ? Object.keys(Z.mul)[0] : null;
  const zone = Z ? { key: 'zone:' + zk, zh: Z.zh, en: Z.en, colour: Z.col, bonusZh: ELEM_NAME[e][0] + ' +30%', bonusEn: ELEM_NAME[e][1] + ' +30%' } : null;
  if (pad && pad.rune) { const r = RUNE[pad.rune]; return { key: pad.rune, zh: r.name[0], en: r.name[1], colour: r.hex, bonusZh: r.zh.replace('符文：', ''), bonusEn: r.en.replace('Rune: ', ''), zone }; }
  if (zone) return Object.assign({}, zone, { zone });
  return Object.assign({}, PAD_PLAIN, { zone: null });
}
function padLabel(pad) { if (pad.rune) { const r = RUNE[pad.rune]; return [QZ.L(r.zh, r.en), r.hex]; } return zoneLabel(pad.x, pad.z); }
const nestPos = n => (G.B.mirrored ? { x: n.z, z: n.x } : { x: n.x, z: n.z });

// ---- Per frame ----
function worldTick(dt) {
  const B = G.B; if (!B) return;
  eclipseTick(dt); stormSky(dt);
  const tn = B.tunnels || [], rz = B.roadZ || [];
  for (const m of G.mons) {
    if (m.dead) continue;
    let inT = false; if (!m.fly) for (const t of tn) if (m.s > t.s0 && m.s < t.s1) { inT = true; break; }
    if (inT !== !!m.tun) { m.tun = inT; fxDust(m.x, m.y + .1, m.z, 4, .6, { speed: 1.2, a: .35 }); }
    let mul = 1; if (!m.fly) for (const z of rz) if (m.s > z.s0 && m.s < z.s1) { mul = z.kind === 'mud' ? .68 : 1.35; break; }
    m.roadMul = mul;
    if (mul > 1 && rnd() < dt * 4) fxPart(m.x, m.y + .05, m.z, 0, .3, 0, .4, .04, 1.4, 1.8, 2.4, { drag: 1 });
    else if (mul < 1 && rnd() < dt * 5) fxPart(m.x + rr(-.15, .15), m.y + .05, m.z + rr(-.15, .15), rr(-.6, .6), rr(.8, 1.6), rr(-.6, .6), .4, .05, .22, .15, .08, { grav: 8 });
  }
  for (const p of B.pads) if (p.rune) { const r = RUNE[p.rune], w = .5 + .5 * Math.sin(G.t * 2.4 + p.x); FX.add.push(p.x, p.y + .09, p.z, 3.3, 3.3, 0, 0, r.c[0], r.c[1], r.c[2], .55 + .35 * w, 4, 0, .52, 1); for (let i = 0; i < 3; i++) { const a = G.t * 1.6 + i * TAU / 3; FX.add.push(p.x + Math.cos(a) * 1.35, p.y + .35 + .1 * Math.sin(G.t * 3 + i), p.z + Math.sin(a) * 1.35, .22, .22, 0, 0, r.c[0], r.c[1], r.c[2], .9, 0, 0, 0, 0); } if (rnd() < dt * 2) fxPart(p.x + rr(-.9, .9), p.y + .2, p.z + rr(-.9, .9), 0, rr(.5, 1.1), 0, rr(.6, 1), rr(.04, .07), r.c[0], r.c[1], r.c[2], { drag: .5 }); }
  for (const n of B.nests || []) {
    const q = nestPos(n), y = B.heightAt(q.x, q.z);
    FX.add.push(q.x, y + .15, q.z, 1.4, 1.4, 0, 0, .9, .2, 1.2, .25 + (n.warn > 0 ? .5 * (.5 + .5 * Math.sin(G.t * 16)) : .1), 4, 0, .52, 1);
    if (G.phase !== 'play' || !G.spawning) continue;
    if (n.warn > 0) { n.warn -= dt; if (rnd() < dt * 20) fxPart(q.x + rr(-.4, .4), y + .2, q.z + rr(-.4, .4), 0, rr(1, 2.4), 0, .7, .08, 1.2, .3, 1.6, { drag: .5 }); if (n.warn <= 0) nestSpawn(n, q, y); continue; }
    n.t -= dt; if (n.t <= 0) { n.warn = 1.8; n.t = rr(20, 30); sfx('roar', q.x, q.z, .35, .6); }
  }
}
function nestSpawn(n, q, y) {
  const cnt = 2 + Math.min(3, G.level >> 1) + (rnd() < .5 ? 1 : 0), hp = (1 + .13 * Math.max(0, G.k - 1)) * (1 + .27 * G.level);
  for (let i = 0; i < 8; i++) fxSmoke(q.x + rr(-.5, .5), y + .3, q.z + rr(-.5, .5), rr(-.4, .4), rr(.8, 1.6), rr(-.4, .4), rr(1, 1.8), .5, 1, .25, .12, .3, .6, { drag: 1 });
  for (let i = 0; i < cnt; i++) { const m = spawnMonster(n.type, { s: Math.max(.5, n.s - .3 + i * .25), hpMul: hp, pop: 1 }); if (m) m.kl = rr(-1, 1); }
  UI.floatText(q.x, y + 1.6, q.z, QZ.L('巢穴！', 'Nest!'), '#d890ff', 0, 0);
}
