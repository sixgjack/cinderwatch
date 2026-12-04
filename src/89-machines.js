// Round 16: machines on the map (機關). Students switch them on by answering a question; nothing is built.
//  - Lamp posts (烽燈): light a wide circle for 90 s. In the dark, towers can only hit monsters that some
//    light reaches. Lit monsters take +12% damage and wraiths lose their ghost form; towers near a lit lamp
//    attack 10% faster. They replace the lantern tower.
//  - Pump (抽水機): now and then the low ground floods. Towers standing in water attack 30% slower and fire
//    towers do half damage (shock towers do 25% more). Run the pump to drain it and keep it dry for a minute.
//    Environs (89n-environs.js): the flood also covers a stretch of road; monsters wading in it are soaked
//    (faster, fire x0.5, shock x1.6, ice x2), so the player may keep it and lean on shock and ice instead.
//  - Bridge gate (閘門): on two-land maps, drop the gate on the bridge to hold monsters back for 8 s.
// Round 19: buff stations (增益站). The lamp post and the war standard are one family: they stand on the
// map, a right answer switches them on for a while, and the towers inside their ring get stronger.
//  - War standard (戰旗台) replaces the war banner tower. Raise it: towers within 7 get +20% damage and
//    attack speed for 40 s (between the old banner's level 1 and 2 aura), then the flag furls and rests 20 s.
//    It uses the banner's aura slot, so two standards (or a standard and an old banner) never add up on one
//    tower: the strongest counts. A lamp's +10% speed is a separate, small bonus and does stack.
//  - Lamp posts now also stand on some lit lands as a buff (MACH_LANDS.glow), not only in the dark.
//  Stations appear from floor 3 of the dungeon at the earliest (MACH_LANDS tables + stationsOK), and each is
//  placed where its ring covers at least two tower pads.
const MACH = {
  lamp: { zh: '烽燈', en: 'Lamp post', act: ['點燈', 'Light'], ask: ['點亮烽燈 90 秒：光圈內的塔攻速 +10%，被照到的怪物受傷 +12%', 'Light the lamp for 90 s: towers in the light +10% attack speed, lit monsters take +12% damage'] },
  pump: { zh: '抽水機', en: 'Pump', act: ['抽水', 'Pump'], ask: ['開動抽水機，排走洪水', 'Run the pump to drain the flood'] },
  gate: { zh: '閘門', en: 'Bridge gate', act: ['關閘', 'Drop gate'], ask: ['放下橋上的閘門（擋住怪物 8 秒）', 'Drop the bridge gate (holds monsters 8 s)'] },
  standard: { zh: '戰旗台', en: 'War standard', act: ['升旗', 'Raise'], ask: ['升起戰旗 40 秒：紅圈內的塔傷害及攻速 +20%', 'Raise the standard for 40 s: towers in the red ring +20% damage and attack speed'] },
};
const LAMP_T = 90, LAMP_R = 10, GATE_T = 8, GATE_CD = 45;
const STD_R = 7, STD_A = .2, STD_T = 40, STD_REST = 20;
// lamps: dark lands (all) and night lands; glow: lamps as a buff on lit lands; standard: war standards.
const MACH_LANDS = {
  lamps: { gloom: 4, deep: 4, fen: 2, verdant: 2, storm: 2, ashen: 2, dunes: 2, oasis: 2, thaw: 2, crystal: 2 }, pump: { fen: 1, oasis: 1, storm: 1, thaw: 1, verdant: 1 },
  glow: { frost: 1, storm: 1, crystal: 2, ember: 1, rift: 1 },
  standard: { dunes: 1, frost: 1, storm: 1, crystal: 1, ember: 2, rift: 2, oasis: 1, thaw: 1, gloom: 1, deep: 1 },
};
ALL_KINDS.splice(ALL_KINDS.indexOf('lantern'), 1);
// Banner → standard: the war banner is no longer a tower you build (save migration in 89p-meta.js / 74-quiz.js).
if (ALL_KINDS.includes('banner')) ALL_KINDS.splice(ALL_KINDS.indexOf('banner'), 1);
// No new stations on the first two floors of a learning run.
const stationsOK = () => DEV.on || !(typeof QZ !== 'undefined' && QZ.on && G.level < 2);
const padsIn = (B, x, z, r) => { let n = 0; for (const p of B.pads) if (dist2(p.x, p.z, x, z) < r * r) n++; return n; };
// A free spot whose ring (radius r) covers 2-4 tower pads, off the road, pads, water and the gap.
function stationSpot(X, rng, r, sep) {
  const { B, free } = X; if (!B.pads.length) return null;
  let best = null, bs = -1;
  for (let k = 0; k < 900 && !(k >= 600 && best); k++) {
    const loose = k >= 600; // a second, looser pass (closer to props and slopes) when the first found nothing
    const pd = B.pads[Math.floor(rng() * B.pads.length)], a = rng() * TAU, d = rng.range(2.7, r * .8), x = pd.x + Math.cos(a) * d, z = pd.z + Math.sin(a) * d;
    if (Math.abs(x) > BH - 1.6 || Math.abs(z) > BH - 1.6 || !free(x, z, loose ? .45 : .7, loose ? .3 : .5) || X.slope(x, z) > (loose ? .85 : .6) || B.inGorge(x, z, 1)) continue;
    if (B.machines.some(o => dist2(o.x, o.z, x, z) < (o.kind === 'standard' && sep > 4 ? sep : 3.2) ** 2)) continue;
    const n = padsIn(B, x, z, r - .3); if (n < 2) continue;
    const sc = Math.min(n, 4) + rng() * .7 - (n > 6 ? .6 : 0);
    if (sc > bs) { bs = sc; best = { x, z, n }; }
  }
  return best;
}
function lampModel() {
  const T = new Soup(), st = COL.stoneD, ir = COL.iron;
  T.cyl(.42, .3, 0, .15, 0, st, { n: 6, l: L_MASON }); T.cyl(.12, 2.2, 0, 1.4, 0, ir, { n: 6, l: L_METAL });
  T.box(.5, .08, .5, 0, 2.5, 0, ir, { l: L_METAL }); T.box(.5, .08, .5, 0, 3.05, 0, ir, { l: L_METAL });
  for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) T.box(.05, .55, .05, a * .22, 2.78, b * .22, ir, { l: L_METAL });
  T.cone(.36, .3, 0, 3.25, 0, ir, { n: 4, l: L_METAL });
  return T;
}

// Built with the board (pre-mirror coordinates; see mPos).
function machinesDress(X) {
  const { B, rng, free } = X, H = X.H, key = B.bio.key; B.machines = [];
  const ptAt = s => { const i = clamp(Math.round(s / PATH_STEP), 1, B.n - 2); return { x: B.px[i], z: B.pz[i], tx: B.tx[i], tz: B.tz[i] }; };
  const spot = (s0, s1, d0, d1, R = rng) => { for (let k = 0; k < 120; k++) { const s = R.range(s0, s1), p = ptAt(s), sd = R.sign(), d = ROAD_HALF + R.range(d0, d1 + k * .02), x = p.x - p.tz * sd * d, z = p.z + p.tx * sd * d; if (Math.abs(x) > BH - 1.2 || Math.abs(z) > BH - 1.2 || !free(x, z, k < 60 ? .5 : .3, .1) || X.slope(x, z) > (k < 60 ? .5 : .8)) continue; if (B.inGorge(x, z, .5)) continue; return { x, z, s }; } return null; };
  const lrng = makeRng((B.seed || 1) * 4271 + 5);
  const nL = B.bio.dark ? 6 : (featOn('night', B) && (LAND_WX[key] || []).includes('night') ? 3 : 0);
  for (let k = 0; k < nL; k++) {
    const s0 = B.L * (.06 + .88 * k / Math.max(1, nL)), s1 = B.L * (.06 + .88 * (k + 1) / Math.max(1, nL));
    let p = spot(s0, s1, 1.2, 2); if (!p) continue;
    // Round 19: a lamp is also a buff station, so its light should reach at least two tower pads.
    if (padsIn(B, p.x, p.z, LAMP_R - .3) < 2) for (let j = 0; j < 12; j++) { const o = spot(s0, s1, 1.2, 3.5, lrng); if (o && padsIn(B, o.x, o.z, LAMP_R - .3) > padsIn(B, p.x, p.z, LAMP_R - .3)) p = o; }
    const T = lampModel();
    B.put(T, p.x, p.z, { ao: null }); X.placed.push([p.x, p.z, .6]);
    B.machines.push({ kind: 'lamp', x: p.x, z: p.z, y: H(p.x, p.z), top: 2.78, lit: 0 });
  }
  if (MACH_LANDS.pump[key] && featOn('pump', B) && B.pads.length > 4) {
    const low = B.pads.slice().sort((a, b) => a.y0 - b.y0).slice(0, 3), cx = low.reduce((a, p) => a + p.x, 0) / 3, cz = low.reduce((a, p) => a + p.z, 0) / 3;
    let best = null; for (let k = 0; k < 160 && !best; k++) { const a = rng() * TAU, d = rng.range(2.5, 4 + k * .05), x = cx + Math.cos(a) * d, z = cz + Math.sin(a) * d; if (Math.abs(x) > BH - 1.5 || Math.abs(z) > BH - 1.5 || !free(x, z, .7, .1) || X.slope(x, z) > .6) continue; if (B.inGorge(x, z, .8)) continue; best = { x, z }; }
    if (!best) { const p = spot(low[0].s - 4, low[0].s + 4, 1.5, 3); if (p) best = p; }
    if (best) {
      const T = new Soup(), br = C(0x8a5a40), wd = COL.woodD, ir = COL.iron;
      T.box(1.3, .9, 1.0, 0, .45, 0, br, { l: L_MASON }); T.box(1.45, .12, 1.15, 0, .95, 0, COL.slate || COL.stoneD, { l: L_SLATE || L_MASON });
      T.cyl(.16, 1.2, .45, 1.5, -.3, ir, { n: 8, l: L_METAL }); T.seg([-.65, .5, .3], [-1.3, .1, .9], .1, .1, ir, { l: L_METAL, n: 6 });
      T.box(.1, .7, .1, .75, 1.2, .35, wd, { l: L_WOOD });
      B.put(T, best.x, best.z, { ao: null }); X.placed.push([best.x, best.z, 1]);
      B.machines.push({ kind: 'pump', x: best.x, z: best.z, y: H(best.x, best.z), top: 1.6, pads: low, flood: 0, level: 0, dry: 0, next: rng.range(55, 80) });
    }
  }
  if (B.chasm && featOn('gate', B)) {
    const i = clamp(B.chasm.i - Math.round((CHW + 2.6) / PATH_STEP), 2, B.n - 3), x = B.px[i], z = B.pz[i];
    B.machines.push({ kind: 'gate', x, z, y: B.py[i], top: 2.2, i, closed: 0, cd: 0, ang: Math.atan2(B.tz[i], B.tx[i]) });
  }
  // Buff stations, with their own random stream so the rest of the board (runes etc.) stays the same.
  if (stationsOK()) {
    const srng = makeRng((B.seed || 1) * 7919 + 37);
    const nG = B.bio.dark ? 0 : DEV.on ? Math.max(1, MACH_LANDS.glow[key] || 0) : MACH_LANDS.glow[key] || 0;
    for (let k = 0; k < nG; k++) {
      const p = stationSpot(X, srng, LAMP_R * .8, 0); if (!p) break;
      B.put(lampModel(), p.x, p.z, { ao: null }); X.placed.push([p.x, p.z, .8]);
      B.machines.push({ kind: 'lamp', x: p.x, z: p.z, y: H(p.x, p.z), top: 2.78, lit: 0, glow: 1 });
    }
    const nS = DEV.on ? Math.max(1, MACH_LANDS.standard[key] || 0) : MACH_LANDS.standard[key] || 0;
    for (let k = 0; k < nS; k++) {
      const p = stationSpot(X, srng, STD_R, STD_R * 1.5); if (!p) break;
      const T = new Soup(), st = COL.stoneD;
      T.cyl(.66, .26, 0, .13, 0, st, { n: 8, l: L_MASON }); T.cyl(.46, .22, 0, .37, 0, COL.stoneL || st, { n: 8, l: L_MASON });
      for (let i = 0; i < 5; i++) { const a = i / 5 * TAU + srng() * .5; T.rock(.16 + srng() * .08, Math.cos(a) * .62, .2, Math.sin(a) * .62, mixC(st, COL.stone || st, srng()), {}); }
      B.put(T, p.x, p.z, { ao: null }); X.placed.push([p.x, p.z, 1]);
      B.machines.push({ kind: 'standard', x: p.x, z: p.z, y: H(p.x, p.z), top: 3.4, up: 0, cd: 0, unf: 0, pads: p.n });
    }
  }
}
const mPos = q => (G.B.mirrored ? { x: q.z, z: q.x } : { x: q.x, z: q.z });

// Runtime meshes (flood water, the gate's portcullis), dropped with the board.
const MRT = { meshes: [] };
function machinesNewBoard() {
  for (const m of MRT.meshes) R.scene.remove(m); MRT.meshes.length = 0;
  stationHook(); _askQ = null;
  const B = G.B; if (!B || !B.machines) return;
  for (const q of B.machines) {
    const p = mPos(q); q.wx = p.x; q.wz = p.z; q.lx = p.x; q.lz = p.z; q.ly = q.y + q.top; q.lI = 0; q.lCol = 0xffc070; q.alive = true; q.lseed = rnd() * 9;
    if (q.kind === 'pump') { q.water = q.pads.map(pd => { const m = new THREE.Mesh(new THREE.CylinderGeometry(2.3, 2.3, 1, 24), new THREE.MeshBasicMaterial({ color: new THREE.Color(.12, .32, .5), transparent: true, opacity: .55, depthWrite: false })); m.visible = false; m.position.set(pd.x, pd.y0, pd.z); R.scene.add(m); MRT.meshes.push(m); return m; }); }
    if (q.kind === 'gate') {
      const S = new Soup(), w = ROAD_HALF + .35; for (let k = -3; k <= 3; k++) S.box(.08, 1.9, .08, 0, .95, k * w / 3.2, COL.iron, { l: L_METAL }); for (const y of [.35, 1.0, 1.65]) S.box(.1, .08, w * 2, 0, y, 0, COL.iron, { l: L_METAL });
      const g = new THREE.Group(), m = new THREE.Mesh(S.build(), MAT.world); g.add(m); g.position.set(q.wx, q.y + 2.4, q.wz); g.rotation.y = -Math.atan2(B.tz[q.i], B.tx[q.i]); R.scene.add(g); MRT.meshes.push(g); q.mesh = g;
      const P = new Soup(); for (const sd of [-1, 1]) { P.box(.4, 3, .4, 0, 1.5, sd * (w + .2), COL.stoneL, { l: L_MASON }); P.box(.55, .2, .55, 0, 3.05, sd * (w + .2), COL.stoneD, { l: L_MASON }); } P.box(.4, .3, w * 2 + .8, 0, 3.0, 0, COL.stoneD, { l: L_MASON });
      const pm = new THREE.Mesh(P.build(), MAT.world); pm.position.set(q.wx, q.y, q.wz); pm.rotation.y = g.rotation.y; pm.castShadow = true; R.scene.add(pm); MRT.meshes.push(pm);
    }
    if (q.kind === 'standard') standardMesh(q);
  }
}

// The war standard: pole, crossbar, a furled red roll and a horn; the flag unrolls down from the crossbar.
function standardMesh(q) {
  const P = new Soup(), wd = COL.woodD, H = 3.2, rng = makeRng(Math.round(q.lseed * 1e4) + 3);
  P.seg([0, .4, 0], [0, H, 0], .085, .065, wd, { l: L_WOOD, n: 6 }); P.sph(.13, 0, H + .1, 0, COL.brass, { l: L_METAL, w: 6, h: 4, smooth: false });
  P.cone(.09, .3, 0, H + .32, 0, COL.brass, { n: 4, l: L_METAL });
  P.seg([-.66, H - .22, 0], [.66, H - .22, 0], .045, .045, wd, { l: L_WOOD, n: 4 });
  for (const sx of [-1, 1]) P.sph(.07, sx * .68, H - .22, 0, COL.brass, { l: L_METAL, w: 5, h: 4, smooth: false });
  P.seg([-.52, H - .36, .02], [.52, H - .36, .02], .12, .12, COL.clothR, { l: L_CLOTH, n: 6 });
  for (const sx of [-.3, .3]) P.seg([sx, H - .22, .1], [sx, H - .5, .1], .02, .02, COL.gold || COL.brass, { l: L_CLOTH, n: 3 });
  P.seg([.08, 1.35, .12], [.42, 1.62, .26], .035, .1, COL.boneD || COL.stoneL, { l: L_BONE || L_PLAIN, n: 6 });
  const g = new THREE.Group(), pm = new THREE.Mesh(P.build(), MAT.world); pm.castShadow = true; g.add(pm);
  const F = new Soup(); clothPanel(F, { x0: -.5, x1: .5, yTop: 0, len: 1.75, z: 0, col: COL.clothR, col2: mulC(COL.gold || COL.brass, .75), rng, nx: 4, ny: 5, rag: 0, sway: 1.1 });
  const fm = new THREE.Mesh(F.build(), MAT.world); fm.position.y = H - .3; fm.scale.y = .02; fm.visible = false; fm.castShadow = true; g.add(fm);
  g.position.set(q.wx, q.y + .45, q.wz); g.rotation.y = (typeof CAM !== 'undefined' && CAM.yaw) || 0;
  R.scene.add(g); MRT.meshes.push(g); q.mesh = g; q.flag = fm; q.top = H + .9; q.ly = q.y + .45 + H; q.lCol = 0xff7a40;
}

// Turning a machine on.
function machineReady(q) {
  if (q.kind === 'lamp') return !(q.lit > LAMP_T - 20);
  if (q.kind === 'pump') return q.flood > 0 || q.warn > 0 || q.dry <= 0;
  if (q.kind === 'gate') return q.cd <= 0;
  if (q.kind === 'standard') return !(q.up > 0) && !(q.cd > 0);
  return false;
}
function runMachine(q) {
  QUEST.add('mach');
  const top = q.y + q.top;
  if (q.kind === 'lamp') { q.lit = LAMP_T; fxPillar(q.wx, q.y, q.wz, [2.6, 2, .8], 6, .7, .8); fxRing(q.wx, q.y + .05, q.wz, LAMP_R, [2.6, 2, .8], .8, .5); sfx('ignite', q.wx, q.wz, .8, .7); ACH.add('lamp'); }
  else if (q.kind === 'pump') { const was = q.flood > 0 || q.warn > 0; q.flood = 0; q.warn = 0; q.dry = 60; q.spin = 3; sfx('splash', q.wx, q.wz, 1, .3); if (was) UI.banner(QZ.L('洪水排走了', 'The flood drains away'), 2, false); ACH.add('pump'); }
  else if (q.kind === 'standard') {
    q.up = STD_T; q.cd = 0; sfx('horn', q.wx, q.wz, .8, .3); fxPillar(q.wx, q.y, q.wz, [2.8, 1.1, .45], 6, .7, .8); fxRing(q.wx, q.y + .05, q.wz, STD_R, [2.8, 1.2, .5], .9, .7);
    for (const t of G.towers) if (t.alive && dist2(t.x, t.z, q.wx, q.wz) < STD_R * STD_R) { fxBeam([q.wx, q.y + 3.4, q.wz], [t.x, t.y + 1.6, t.z], .5, [2, .9, .35], .04); UI.floatText(t.x, t.y + towerTop(t) + .9, t.z, '+20%', '#ff9a6a', .25, 0); }
    ACH.add('standard');
  }
  else if (q.kind === 'gate') { q.closed = GATE_T; q.cd = GATE_CD; sfx('clash', q.wx, q.wz, 1, .2); FX.shake = Math.min(1, FX.shake + .3); ACH.add('gate'); }
  UI.floatText(q.wx, top + .8, q.wz, QZ.L(MACH[q.kind].act[0] + '！', MACH[q.kind].act[1] + '!'), '#ffe68a', 0, 1);
  return true;
}
function useMachine(q) {
  if (G.phase !== 'play' || !machineReady(q)) return false;
  const go = () => runMachine(q);
  if (!QZ.on) return go();
  _askQ = q; // shows the station's ring while its question is open
  const a = MACH[q.kind].ask; return QZ.ask({ zh: a[0], en: a[1], pref: 1, at: { x: q.wx, y: q.y + q.top, z: q.wz } }, go);
}
let _askQ = null;
const lampLit = (x, z) => ((G.B && G.B.machines) || []).some(q => q.kind === 'lamp' && q.lit > 0 && dist2(q.wx, q.wz, x, z) < LAMP_R * LAMP_R);

function machinesTick(dt) {
  const B = G.B; if (!B || !B.machines || q0Missing(B)) return;
  for (const q of B.machines) {
    if (q.kind === 'lamp') {
      if (q.lit > 0) { for (const t of G.towers) if (t.alive && dist2(t.x, t.z, q.wx, q.wz) < LAMP_R * LAMP_R) { t.lampU = G.t + .3; if (rnd() < dt * .8) fxPart(t.x + rr(-.5, .5), t.y + towerTop(t) * .8, t.z + rr(-.5, .5), 0, rr(.3, .6), 0, .8, .045, 2.6, 2.1, .9, { drag: .6 }); }
        if (q.lit <= dt && q.glow) UI.floatText(q.wx, q.y + q.top + .8, q.wz, QZ.L('燈熄了', 'Lamp out'), '#c8c0b0', 0, 0);
        q.lit -= dt; const f = .85 + .15 * Math.sin(G.t * 9 + q.lseed); q.lI = 34 * f * Math.min(1, q.lit / 5); FX.add.push(q.wx, q.y + q.top, q.wz, .9, .9, 0, 0, 2.8, 2.1, .9, .9 * f, 0, 0, 0, 0); FX.add.push(q.wx, q.y + .07, q.wz, LAMP_R * 2, LAMP_R * 2, 0, 0, 1.3, 1, .45, .12, 4, 0, .52, 1); if (rnd() < dt * 3) fxPart(q.wx + rr(-.15, .15), q.y + q.top + .2, q.wz + rr(-.15, .15), 0, rr(.3, .7), 0, rr(.6, 1), .04, 2.6, 1.8, .7, { drag: .5 }); }
      else { q.lI = 0; FX.add.push(q.wx, q.y + q.top, q.wz, .35, .35, 0, 0, .5, .35, .2, .5, 0, 0, 0, 0); }
      if (q.lit > 0 || stationShown(q)) stationRing(q, LAMP_R, [2.6, 2.1, .9], q.lit > 0 ? .55 : .9);
    } else if (q.kind === 'pump') pumpTick(q, dt);
    else if (q.kind === 'gate') gateTick(q, dt);
    else if (q.kind === 'standard') standardTick(q, dt);
  }
  // Towers a station is buffing: a gold spark over towers in lamp light, a red pennant glow and ring for the standard.
  for (const t of G.towers) {
    if (!t.alive) continue; const top = t.y + towerTop(t) + .55, lamp = t.lampU > G.t, std = t.stdU > G.t; if (!lamp && !std) continue;
    const ox = lamp && std ? .32 : 0;
    if (lamp) FX.add.push(t.x - ox, top + .12 * Math.sin(G.t * 3 + t.x), t.z + ox, .42, .42, 0, 0, 2.8, 2.3, .9, .85, 0, 0, 0, 0);
    if (std) { const b = .1 * Math.sin(G.t * 4 + t.z); FX.add.push(t.x + ox, top + b, t.z - ox, .45, .7, 0, 0, 3, .9, .35, 1, 0, 0, 0, 0); FX.alpha.push(t.x, t.y + .07, t.z, 3.6, 3.6, 0, 0, .45, .05, .03, .6, 4, 0, .52, 1); FX.add.push(t.x, t.y + .09, t.z, 3.4, 3.4, 0, 0, 1.5, .5, .22, .22, 4, 0, .52, 1); }
  }
  stationIntroTick();
}
// Hovered (72-ui.js sets q.hotU) or asked about: show the ring even when the station is idle.
const stationShown = q => q.hotU > G.t || (_askQ === q && QZ.blocking());
function stationRing(q, r, c, a) {
  FX.add.push(q.wx, q.y + .07, q.wz, r * 2, r * 2, 0, 0, c[0] * .5, c[1] * .5, c[2] * .5, .12 * a, 4, 0, .52, 1);
  const n = Math.round(r * 4.2), H = G.B.heightAt;
  // Each dot of the ring sits on a dark, solid backing so it reads on bright ground (lava, sand) too.
  for (let i = 0; i < n; i++) { const an = i / n * TAU + G.t * .12, x = q.wx + Math.cos(an) * r, z = q.wz + Math.sin(an) * r, y = H(x, z);
    FX.alpha.push(x, y + .06, z, .62, .62, 0, 0, c[0] * .12, c[1] * .08, c[2] * .08, .8 * a, 4, 0, .52, 1); FX.add.push(x, y + .2, z, .3, .3, 0, 0, c[0], c[1], c[2], .9 * a, 0, 0, 0, 0); }
}
function standardTick(q, dt) {
  if (q.up > 0) { q.up -= dt; if (q.up <= 0) { q.up = 0; q.cd = STD_REST; UI.floatText(q.wx, q.y + q.top + .6, q.wz, QZ.L('收旗', 'Furled'), '#c8c0b0', 0, 0); } }
  else if (q.cd > 0) q.cd = Math.max(0, q.cd - dt);
  q.unf = damp(q.unf || 0, q.up > 0 ? 1 : 0, q.up > 0 ? 2.6 : 1.8, dt);
  if (q.flag) { q.flag.visible = q.unf > .03; q.flag.scale.y = Math.max(.03, q.unf); q.flag.rotation.y = Math.sin(G.t * 1.6 + q.lseed) * .14 * q.unf; }
  if (q.up > 0) {
    stationRing(q, STD_R, [2.8, 1.05, .42], .8);
    q.lI = 12 * Math.min(1, q.up / 3) * (.9 + .1 * Math.sin(G.t * 8 + q.lseed));
    FX.add.push(q.wx, q.y + q.top - .4, q.wz, 1.1, 1.1, 0, 0, 1.4, .5, .2, .35, 0, 0, 0, 0);
    if (rnd() < dt * 2) fxPart(q.wx + rr(-.5, .5), q.y + 3.2, q.wz + rr(-.5, .5), 0, rr(.3, .6), 0, rr(.7, 1.1), .05, 2.8, 1.2, .5, { drag: .6 });
  } else { q.lI = 0; if (stationShown(q)) stationRing(q, STD_R, [2.2, 1.1, .6], .9); }
}
// The standard's buff rides on the banner aura (63-mods.js updateAuras): the strongest aura counts, so stations never stack.
function stationAuras() {
  const B = G.B; if (!B || !B.machines) return;
  for (const q of B.machines) if (q.kind === 'standard' && q.up > 0 && q.wx !== undefined) for (const t of G.towers) if (t.alive && dist2(t.x, t.z, q.wx, q.wz) < STD_R * STD_R) { t.aura = Math.max(t.aura || 0, STD_A); t.stdU = G.t + .25; }
}
{ const bannerAuras = updateAuras; updateAuras = function () { bannerAuras(); stationAuras(); }; }

// First-encounter cards for the stations, in the same style as INTRO (89m-materials.js), which is hooked so a
// standard, or a lamp on a lit land, shows its own card.
const STCARD = {
  standard: ['banner', '戰旗台', 'War standard', '點擊「升旗」並答題：戰旗展開 40 秒，紅圈內的塔傷害及攻速 +20%；收旗後休息 20 秒。兩支戰旗不會疊加。', 'Click "Raise" and answer: the flag flies for 40 s and towers in the red ring get +20% damage and attack speed; then it rests 20 s. Two standards do not stack.'],
  lampbuff: ['lantern', '烽燈', 'Lamp post', '點擊「點燈」並答題：燈亮 90 秒，光圈內的塔攻速 +10%，被照到的怪物受傷 +12%。', 'Click "Light" and answer: for 90 s towers in the light attack 10% faster and lit monsters take 12% more damage.'],
};
const STI = { q: [], el: null, hooked: false, key: 'cinderwatch.intro.stations.v1', seen: null };
function stationSeen() { if (!STI.seen) { try { STI.seen = JSON.parse(localStorage.getItem(STI.key) || '{}') || {}; } catch (e) { STI.seen = {}; } } return STI.seen; }
function stationWant(k) { if (!stationSeen()[k] && !STI.q.includes(k)) STI.q.push(k); }
function stationHook() {
  if (STI.hooked) return; STI.hooked = true; const w = INTRO.want;
  INTRO.want = k => (k === 'standard' ? stationWant('standard') : k === 'lamp' && G.B && !G.B.bio.dark ? stationWant('lampbuff') : w(k));
}
function stationCard(icon, title, text, onClose) {
  const el = document.createElement('div'); el.className = 'cw-intro'; el.setAttribute('role', 'dialog'); el.style.zIndex = 60;
  el.innerHTML = '<canvas width="26" height="26" aria-hidden="true"></canvas><div><b></b><p></p><button type="button">' + QZ.L('明白', 'Got it') + '</button></div>';
  el.querySelector('b').textContent = title; el.querySelector('p').textContent = text;
  for (const ev of ['pointerdown', 'pointerup', 'touchstart', 'touchend', 'wheel']) el.addEventListener(ev, e => e.stopPropagation(), { passive: true });
  const cv = el.querySelector('canvas'), cx = cv.getContext('2d'), ic = PX.icons.includes(icon) ? icon : 'star', [iw, ih] = PX.iconSize(ic); cx.imageSmoothingEnabled = false; PX.icon(cx, ic, Math.round((26 - iw * 2) / 2), Math.round((26 - ih * 2) / 2), 2);
  document.body.appendChild(el); sfx('uiHover', CAM.x, CAM.z, .9);
  const close = () => { if (!el.parentNode) return; el.remove(); onClose && onClose(); };
  el.querySelector('button').addEventListener('click', close); el.querySelector('button').focus({ preventScroll: true });
  el.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === 'Escape' || e.key === ' ') { e.preventDefault(); close(); } });
  return el;
}
function stationIntroTick() {
  if (STI.el || !STI.q.length || INTRO.open() || QZ.blocking() || QZ.inLobby() || G.phase !== 'play') return;
  const k = STI.q.shift(), c = STCARD[k], seen = stationSeen(); if (seen[k]) return;
  seen[k] = Date.now(); try { localStorage.setItem(STI.key, JSON.stringify(seen)); } catch (e) {}
  const was = G.paused; G.paused = true;
  STI.el = stationCard(c[0], QZ.L(c[1], c[2]), QZ.L(c[3], c[4]), () => { STI.el = null; G.paused = was; });
}
// Banner → standard: shown once after 89p-meta.js took the banner tower out of an old save and refunded it.
function stationNotice(ch, back) {
  const m = Object.keys(back).filter(k => back[k] > 0).map(k => QZ.L(MATS[k].zh, MATS[k].en) + ' ×' + back[k]).join(QZ.L('、', ', '));
  const go = () => { if (!document.body) return setTimeout(go, 500); stationCard('banner', QZ.L('戰旗變成了戰旗台', 'The war banner is now a map standard'),
    QZ.L('戰旗不再是可建造的塔，而是插在地圖上的戰旗台：答題升旗，紅圈內的塔變強。已退還 祈願符 ×' + ch + (m ? '、' + m : '') + '。', 'You no longer build the banner: standards stand on the map and a right answer raises them to buff the towers in their ring. Refunded: ' + ch + ' charms' + (m ? ', ' + m : '') + '.')); };
  go();
}
function q0Missing(B) { if (B.machines.length && B.machines[0].wx === undefined) { machinesNewBoard(); } return false; }
function pumpTick(q, dt) {
  if (q.spin > 0) { q.spin -= dt; if (rnd() < dt * 20) fxPart(q.wx + .45, q.y + 2.1, q.wz - .3, rr(-.6, .6), rr(1.5, 3), rr(-.6, .6), .8, .07, .5, 1.1, 1.8, { grav: 8 }); }
  if (q.dry > 0) q.dry -= dt;
  if (G.phase !== 'play') return;
  if (q.flood > 0) {
    q.flood -= dt; q.level = Math.min(1, q.level + dt * .5);
    for (const pd of q.pads) { const t = pd.tower; if (t && t.alive) { t.wetU = G.t + .3; if (rnd() < dt * 2) fxPart(pd.x + rr(-1, 1), pd.y0 + q.level * .9, pd.z + rr(-1, 1), 0, rr(.2, .5), 0, .5, .06, .6, 1.2, 1.8, { drag: 1 }); } }
    if (q.flood <= 0) UI.banner(QZ.L('洪水退了', 'The flood recedes'), 2, false);
  } else if (q.warn > 0) {
    q.warn -= dt; for (const pd of q.pads) FX.add.push(pd.x, pd.y0 + .1, pd.z, 4.6, 4.6, 0, 0, .5, 1.2, 2.4, .2 + .3 * (.5 + .5 * Math.sin(G.t * 12)), 4, 0, .52, 1);
    if (q.warn <= 0) { q.flood = 35; sfx('splash', q.wx, q.wz, 1.2, .1); UI.banner(QZ.L('洪水淹到路上：怪物更快、怕電怕冰 → 抽水機或電塔', 'Flood on the road: monsters faster, weak to shock and ice → pump or shock'), 3, true); INTRO.want('pump'); }
  } else { q.level = Math.max(0, q.level - dt * .4); if (q.dry <= 0 && G.mons.length) { q.next -= dt; if (q.next <= 0) { q.next = rr(70, 110); q.warn = 4; UI.banner(QZ.L('河水上漲！', 'The water is rising!'), 2.4, true); } } }
  q.water.forEach((m, k) => { const pd = q.pads[k]; m.visible = q.level > .02; m.scale.y = .02 + q.level * 1.1; m.position.y = pd.y0 - .3 + m.scale.y * .5; m.material.opacity = .45 + .1 * Math.sin(G.t * 2 + k); });
}
function gateTick(q, dt) {
  if (q.cd > 0) q.cd -= dt;
  const want = q.closed > 0 ? 0 : 2.4; if (q.mesh) q.mesh.position.y = damp(q.mesh.position.y, q.y + want, q.closed > 0 ? 14 : 3, dt);
  if (q.closed > 0) {
    q.closed -= dt; const s1 = q.i * PATH_STEP;
    for (const m of G.mons) if (!m.dead && !m.fly && m.s > s1 - 2.2 && m.s < s1 + .2) { m.roadMul = 0; if (m.s > s1 - .1) m.s = s1 - .1; if (rnd() < dt * 2) fxSparks(m.x, m.y + m.hitH, m.z, 2, 2, 2.4, 2, 1.4, { size: .05 }); }
  }
}
// The AI commander uses machines too.
let _mAI = 0;
function machinesAI(dt) {
  _mAI -= dt; if (_mAI > 0 || QZ.on || UI.playerActive() || G.phase !== 'play' || !G.B.machines) return; _mAI = 1;
  for (const q of G.B.machines) {
    if (!machineReady(q)) continue;
    if (q.kind === 'lamp' && (isDarkNow() || G.mons.some(m => !m.dead && dist2(m.x, m.z, q.wx, q.wz) < 49)) && G.mons.length) { runMachine(q); break; }
    if (q.kind === 'pump' && (q.flood > 0 || q.warn > 0) && !envKeepFlood(q)) { runMachine(q); break; } // Environs: keep it when shock/ice cover the road
    if (q.kind === 'standard' && G.mons.some(m => !m.dead && m.vis) && G.towers.filter(t => t.alive && dist2(t.x, t.z, q.wx, q.wz) < STD_R * STD_R).length >= 2) { runMachine(q); break; }
    if (q.kind === 'gate' && G.mons.filter(m => !m.dead && Math.abs(m.s - q.i * PATH_STEP) < 4).length >= 5) { runMachine(q); break; }
  }
}
