
// Round 16: machines on the map (機關). Students switch them on by answering a question; nothing is built.
//  - Lamp posts (烽燈): light a wide circle for 90 s. In the dark, towers can only hit monsters that some
//    light reaches. Lit monsters take +12% damage and wraiths lose their ghost form; towers near a lit lamp
//    attack 10% faster. They replace the lantern tower.
//  - Pump (抽水機): now and then the low ground floods. Towers standing in water attack 30% slower and fire
//    towers do half damage (shock towers do 25% more). Run the pump to drain it and keep it dry for a minute.
//  - Bridge gate (閘門): on two-land maps, drop the gate on the bridge to hold monsters back for 8 s.
const MACH = {
  lamp: { zh: '烽燈', en: 'Lamp post', act: ['點燈', 'Light'], ask: ['點亮烽燈（照明 90 秒）', 'Light the lamp post (90 s)'] },
  pump: { zh: '抽水機', en: 'Pump', act: ['抽水', 'Pump'], ask: ['開動抽水機，排走洪水', 'Run the pump to drain the flood'] },
  gate: { zh: '閘門', en: 'Bridge gate', act: ['關閘', 'Drop gate'], ask: ['放下橋上的閘門（擋住怪物 8 秒）', 'Drop the bridge gate (holds monsters 8 s)'] },
};
const LAMP_T = 90, LAMP_R = 10, GATE_T = 8, GATE_CD = 45;
const MACH_LANDS = { lamps: { gloom: 4, deep: 4, fen: 2, verdant: 2, storm: 2, ashen: 2, dunes: 2, oasis: 2, thaw: 2, crystal: 2 }, pump: { fen: 1, oasis: 1, storm: 1, thaw: 1, verdant: 1 } };
ALL_KINDS.splice(ALL_KINDS.indexOf('lantern'), 1);

// Built with the board (pre-mirror coordinates; see mPos).
function machinesDress(X) {
  const { B, rng, free } = X, H = X.H, key = B.bio.key; B.machines = [];
  const ptAt = s => { const i = clamp(Math.round(s / PATH_STEP), 1, B.n - 2); return { x: B.px[i], z: B.pz[i], tx: B.tx[i], tz: B.tz[i] }; };
  const spot = (s0, s1, d0, d1) => { for (let k = 0; k < 120; k++) { const s = rng.range(s0, s1), p = ptAt(s), sd = rng.sign(), d = ROAD_HALF + rng.range(d0, d1 + k * .02), x = p.x - p.tz * sd * d, z = p.z + p.tx * sd * d; if (Math.abs(x) > BH - 1.2 || Math.abs(z) > BH - 1.2 || !free(x, z, k < 60 ? .5 : .3, .1) || X.slope(x, z) > (k < 60 ? .5 : .8)) continue; if (B.inGorge(x, z, .5)) continue; return { x, z, s }; } return null; };
  const nL = B.bio.dark ? 6 : (featOn('night', B) && (LAND_WX[key] || []).includes('night') ? 3 : 0);
  for (let k = 0; k < nL; k++) {
    const p = spot(B.L * (.06 + .88 * k / Math.max(1, nL)), B.L * (.06 + .88 * (k + 1) / Math.max(1, nL)), 1.2, 2); if (!p) continue;
    const T = new Soup(), st = COL.stoneD, ir = COL.iron;
    T.cyl(.42, .3, 0, .15, 0, st, { n: 6, l: L_MASON }); T.cyl(.12, 2.2, 0, 1.4, 0, ir, { n: 6, l: L_METAL });
    T.box(.5, .08, .5, 0, 2.5, 0, ir, { l: L_METAL }); T.box(.5, .08, .5, 0, 3.05, 0, ir, { l: L_METAL });
    for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) T.box(.05, .55, .05, a * .22, 2.78, b * .22, ir, { l: L_METAL });
    T.cone(.36, .3, 0, 3.25, 0, ir, { n: 4, l: L_METAL });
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
}
const mPos = q => (G.B.mirrored ? { x: q.z, z: q.x } : { x: q.x, z: q.z });

// Runtime meshes (flood water, the gate's portcullis), dropped with the board.
const MRT = { meshes: [] };
function machinesNewBoard() {
  for (const m of MRT.meshes) R.scene.remove(m); MRT.meshes.length = 0;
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
  }
}

// Turning a machine on.
function machineReady(q) {
  if (q.kind === 'lamp') return !(q.lit > LAMP_T - 20);
  if (q.kind === 'pump') return q.flood > 0 || q.warn > 0 || q.dry <= 0;
  if (q.kind === 'gate') return q.cd <= 0;
  return false;
}
function runMachine(q) {
  QUEST.add('mach');
  const top = q.y + q.top;
  if (q.kind === 'lamp') { q.lit = LAMP_T; fxPillar(q.wx, q.y, q.wz, [2.6, 2, .8], 6, .7, .8); fxRing(q.wx, q.y + .05, q.wz, LAMP_R, [2.6, 2, .8], .8, .5); sfx('ignite', q.wx, q.wz, .8, .7); ACH.add('lamp'); }
  else if (q.kind === 'pump') { const was = q.flood > 0 || q.warn > 0; q.flood = 0; q.warn = 0; q.dry = 60; q.spin = 3; sfx('splash', q.wx, q.wz, 1, .3); if (was) UI.banner(QZ.L('洪水排走了', 'The flood drains away'), 2, false); ACH.add('pump'); }
  else if (q.kind === 'gate') { q.closed = GATE_T; q.cd = GATE_CD; sfx('clash', q.wx, q.wz, 1, .2); FX.shake = Math.min(1, FX.shake + .3); ACH.add('gate'); }
  UI.floatText(q.wx, top + .8, q.wz, QZ.L(MACH[q.kind].act[0] + '！', MACH[q.kind].act[1] + '!'), '#ffe68a', 0, 1);
  return true;
}
function useMachine(q) {
  if (G.phase !== 'play' || !machineReady(q)) return false;
  const go = () => runMachine(q);
  if (!QZ.on) return go();
  const a = MACH[q.kind].ask; return QZ.ask({ zh: a[0], en: a[1], pref: 1, at: { x: q.wx, y: q.y + q.top, z: q.wz } }, go);
}
const lampLit = (x, z) => ((G.B && G.B.machines) || []).some(q => q.kind === 'lamp' && q.lit > 0 && dist2(q.wx, q.wz, x, z) < LAMP_R * LAMP_R);

function machinesTick(dt) {
  const B = G.B; if (!B || !B.machines || q0Missing(B)) return;
  for (const q of B.machines) {
    if (q.kind === 'lamp') {
      if (q.lit > 0) { for (const t of G.towers) if (t.alive && dist2(t.x, t.z, q.wx, q.wz) < LAMP_R * LAMP_R) { t.lampU = G.t + .3; if (rnd() < dt * .8) fxPart(t.x + rr(-.5, .5), t.y + towerTop(t) * .8, t.z + rr(-.5, .5), 0, rr(.3, .6), 0, .8, .045, 2.6, 2.1, .9, { drag: .6 }); }
        q.lit -= dt; const f = .85 + .15 * Math.sin(G.t * 9 + q.lseed); q.lI = 34 * f * Math.min(1, q.lit / 5); FX.add.push(q.wx, q.y + q.top, q.wz, .9, .9, 0, 0, 2.8, 2.1, .9, .9 * f, 0, 0, 0, 0); FX.add.push(q.wx, q.y + .07, q.wz, LAMP_R * 2, LAMP_R * 2, 0, 0, 1.3, 1, .45, .12, 4, 0, .52, 1); if (rnd() < dt * 3) fxPart(q.wx + rr(-.15, .15), q.y + q.top + .2, q.wz + rr(-.15, .15), 0, rr(.3, .7), 0, rr(.6, 1), .04, 2.6, 1.8, .7, { drag: .5 }); }
      else { q.lI = 0; FX.add.push(q.wx, q.y + q.top, q.wz, .35, .35, 0, 0, .5, .35, .2, .5, 0, 0, 0, 0); }
    } else if (q.kind === 'pump') pumpTick(q, dt);
    else if (q.kind === 'gate') gateTick(q, dt);
  }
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
    if (q.warn <= 0) { q.flood = 35; sfx('splash', q.wx, q.wz, 1.2, .1); UI.banner(QZ.L('洪水：低地的塔變弱了！→ 抽水機', 'Flood: the low towers are weakened! → pump'), 3, true); }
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
    if (q.kind === 'pump' && (q.flood > 0 || q.warn > 0)) { runMachine(q); break; }
    if (q.kind === 'gate' && G.mons.filter(m => !m.dead && Math.abs(m.s - q.i * PATH_STEP) < 4).length >= 5) { runMachine(q); break; }
  }
}
