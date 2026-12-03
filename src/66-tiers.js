
// Each level changes the tower's whole silhouette: it grows (TIER_SCALE), and gains a ring wall (3), four
// corner turrets (4), flying buttresses with banners (5), then a golden dais, crown and beam (6).
// Six upgrade levels. Each tower's own stats cover levels 1-3; levels 4-6 carry on along its curve
// (extendLevels). The three hand-built model forms map to levels 1 / 2-3 / 4-6 (FORM), and every level
// adds its own dressing on top (tierPieces, makeTierFX), so each upgrade is easy to spot.
const TOWER_MAX = 5;
// Every level is also bigger than the last: the whole tower grows, up to 28% bigger at the top level.
const TIER_SCALE = [1, 1.04, 1.09, 1.15, 1.21, 1.28];
const FORM = [0, 1, 1, 2, 2, 2];
const LVL_MUL = { cost: 1.32, dmg: 1.33, hp: 1.33, light: 1.08, gold: 1.28 };
const LVL_STEP = { slow: [.035, .7], slowT: [.12, 3], stun: [.12, 2], push: [.3, 4.5], ramp: [.35, 6], aura: [.05, .5], pierce: [2, 20], jumps: [1, 10],
  splash: [.12, 3], pool: [.15, 3], n: [0, 3], mines: [1, 7], blades: [0, 2], radius: [.25, 4.5] };
function extendLevels(d) {
  for (const k in d) {
    const a = d[k]; if (!Array.isArray(a) || a.length !== 3 || typeof a[0] !== 'number') continue;
    const ints = a.every(Number.isInteger) && k !== 'rate';
    for (let i = 3; i < 6; i++) {
      const p = a[i - 1], q = a[i - 2]; let v;
      if (LVL_MUL[k]) v = p * LVL_MUL[k];
      else if (k === 'range') v = p + Math.max(.2, (a[2] - a[0]) / 4);
      else if (k === 'rate') v = p * .92;
      else if (LVL_STEP[k]) v = Math.min(LVL_STEP[k][1], p + LVL_STEP[k][0]);
      else v = p + (p - q) * .8;
      a.push(ints ? Math.round(v) : +v.toFixed(2));
    }
    if (k === 'cost') for (let i = 3; i < 6; i++) a[i] = Math.round(a[i] / 5) * 5;
  }
}
// Tower health: knocked out at zero (see 65-siege.js). Sturdier kinds have more.
const TOWER_HP = { guard: 260, bell: 230, bombard: 210, ballista: 190, sapper: 200, alchemy: 170 };
const TIER_HP = [1, 1.3, 1.65, 2.05, 2.5, 3.0];
function towerMaxHp(t) { return Math.round((TOWER_HP[t.kind] || 180) * TIER_HP[t.lvl] * (MOD.towerHp || 1)); }

// Per-level colours: trim on the pad ring, pennants, gems.
const TIER = [
  null,
  { trim: C(0x9a6a3a), cloth: null, gem: null },
  { trim: C(0xb8bcc8), cloth: COL.clothR, gem: null },
  { trim: C(0xd8a840), cloth: COL.clothR, gem: [2.2, 1.6, .5] },
  { trim: C(0x5a8ae8), cloth: COL.clothB, gem: [.7, 1.4, 2.6] },
  { trim: C(0xf0c850), cloth: C(0xf0c850), gem: [2.6, 2.3, 1.6] },
];
// Static dressing, added to the tower's blueprint so it drops in with the build animation.
function tierPieces(piece, level, mounts) {
  const T = TIER[level] || TIER[1], R = 1.18;
  // Level pips: one glowing stud per level along the front of the pad, readable at a glance.
  piece('tier-pips', 7, S => {
    const n = level + 1, col = level >= 5 ? [2.6, 2.2, 1.2] : level >= 3 ? [1.8, 1.5, .5] : [1.6, 1.1, .45];
    for (let i = 0; i < n; i++) { const a = (i - (n - 1) / 2) * .2, x = Math.sin(a) * (R + .02), z = Math.cos(a) * (R + .02); S.box(.13, .1, .13, x, .07, z, COL.stoneD, { l: L_MASON, r: [0, a, 0] }); S.box(.08, .05, .08, x, .14, z, col, { l: L_PLAIN, emis: 1, jit: 0, r: [0, a, 0] }); }
  });
  if (level < 1) return;
  piece('tier-ring', 8, S => {
    for (let k = 0; k < 16; k++) { const a = (k + .5) / 16 * TAU; if (Math.abs(angDiff(a, HPI)) < .55) continue; S.box(.44, .12, .2, Math.cos(a) * R, .06, Math.sin(a) * R, T.trim, { l: L_METAL, rough: .35, emis: .1 + level * .05, r: [0, -a + HPI, 0] }); }
    for (let k = 0; k < 4; k++) { const a = (k + .5) / 4 * TAU; S.sph(.11 + level * .015, Math.cos(a) * R, .16, Math.sin(a) * R, T.trim, { l: L_METAL, w: 6, h: 4, smooth: false, emis: .15 + level * .06 }); }
  });
  if (level >= 2) piece('tier-flags', 9, S => {
    const h = 1.5 + level * .22;
    for (const sg of [-1, 1]) {
      const a = sg * HPI * 1.1, x = Math.sin(a) * R, z = Math.cos(a) * R;
      S.seg([x, 0, z], [x, h, z], .04, .03, level >= 4 ? COL.ironL : COL.woodD, { l: level >= 4 ? L_METAL : L_WOOD, n: 4 });
      S.sph(.07, x, h + .04, z, T.trim, { l: L_METAL, w: 5, h: 3, smooth: false, emis: .35 });
      S.box(.04, .5, .62, x, h - .3, z + .32, T.cloth, { l: L_CLOTH }); S.box(.045, .1, .62, x, h - .3, z + .32, T.trim, { l: L_METAL, emis: .2 });
      S.box(.04, .24, .22, x, h - .67, z + .52, T.cloth, { l: L_CLOTH, r: [.5, 0, 0] });
    }
  });
  // Level 3: a crenellated ring wall goes up round the pad.
  if (level >= 2) piece('tier-wall', 9, S => {
    const Rw = 1.5, n = 20, wc = level >= 5 ? mixC(COL.stoneL, [1, .86, .5], .3) : COL.stone;
    for (let k = 0; k < n; k++) {
      const a = (k + .5) / n * TAU, x = Math.cos(a) * Rw, z = Math.sin(a) * Rw; if (Math.abs(angDiff(a, HPI)) < .48) continue;
      S.box(.48, .34, .17, x, .17, z, wc, { l: L_MASON, r: [0, -a + HPI, 0] }); if (k % 2) S.box(.3, .2, .17, x, .44, z, COL.stoneL, { l: L_MASON, r: [0, -a + HPI, 0] });
    }
  });
  // Level 4: four corner turrets with pointed roofs and a gem on each. They grow taller at levels 5 and 6.
  const TH = [0, 0, 0, 1.5, 2.1, 2.7][level], Rt = 1.52, tst = level >= 5 ? mixC(COL.stoneL, [1, .9, .6], .25) : COL.stoneL;
  if (level >= 3) piece('tier-turrets', 10, S => {
    const rh = .62 + level * .08, roof = level >= 5 ? T.trim : (T.cloth || COL.slate);
    for (let k = 0; k < 4; k++) {
      const a = k * HPI + PI / 4, cx = Math.cos(a), cz = Math.sin(a), x = cx * Rt, z = cz * Rt;
      S.cyl(.32, .22, x, .11, z, COL.stoneD, { n: 8, l: L_MASON }); S.cyl(.22, TH, x, TH / 2 + .2, z, tst, { n: 8, l: L_MASON }); S.cyl(.31, .16, x, TH + .24, z, COL.stoneD, { n: 8, l: L_MASON });
      for (let q = 0; q < 4; q++) S.box(.1, .14, .1, x + Math.cos(q * HPI) * .24, TH + .39, z + Math.sin(q * HPI) * .24, COL.stoneL, { l: L_MASON });
      S.cone(.34, rh, x, TH + .32 + rh / 2, z, roof, { n: 8, l: level >= 5 ? L_METAL : L_SLATE, emis: level >= 5 ? .16 : 0 });
      S.add(gOct(), { s: [.12, .22, .12], p: [x, TH + .55 + rh, z], c: [T.gem[0] * .5, T.gem[1] * .5, T.gem[2] * .5], emis: 1, jit: 0 });
      S.box(.09, .28, .04, x + cx * .21, TH * .62, z + cz * .21, [2.2, 1.5, .5], { l: L_PLAIN, emis: .8, jit: 0, r: [0, -a + HPI, 0] });
      for (const y of level >= 4 ? [TH * .35, TH * .8] : [TH * .5]) S.cyl(.235, .06, x, y + .2, z, T.trim, { n: 8, l: L_METAL, emis: .18 });
    }
  });
  // Level 5: flying buttresses arch from the turrets to the tower, with long banners under them.
  if (level >= 4) piece('tier-arches', 11, S => {
    const hy = Math.min((mounts.top || 3) * .78, TH + 1.0);
    for (let k = 0; k < 4; k++) {
      const a = k * HPI + PI / 4, cx = Math.cos(a), cz = Math.sin(a);
      const P0 = [cx * Rt * .9, TH * .85, cz * Rt * .9], P1 = [cx * Rt * .62, TH + .45, cz * Rt * .62], P2 = [cx * .42, hy, cz * .42];
      S.seg(P0, P1, .1, .085, tst, { l: L_MASON, n: 5 }); S.seg(P1, P2, .085, .06, tst, { l: L_MASON, n: 5 });
      S.sph(.11, P1[0], P1[1] + .05, P1[2], T.trim, { l: L_METAL, w: 6, h: 4, smooth: false, emis: .3 });
      S.box(.04, .85, .36, cx * Rt * .74, TH * .52, cz * Rt * .74, T.cloth, { l: L_CLOTH, sway: .4, r: [0, -a, 0] }); S.box(.045, .09, .36, cx * Rt * .74, TH * .52 + .4, cz * Rt * .74, T.trim, { l: L_METAL, emis: .2, r: [0, -a, 0] });
    }
  });
  // Level 6: a wide golden dais under everything, with glowing studs round its edge.
  if (level >= 5) piece('tier-dais', 0, S => {
    S.cyl(2.0, .09, 0, .045, 0, mixC(COL.stoneL, [1, .86, .5], .35), { n: 16, l: L_MASON }); S.cyl(2.03, .04, 0, .1, 0, T.trim, { n: 16, l: L_METAL, emis: .25, open: true });
    for (let k = 0; k < 12; k++) { const a = k / 12 * TAU; S.box(.14, .1, .14, Math.cos(a) * 1.86, .14, Math.sin(a) * 1.86, [2.4, 1.9, .7], { l: L_PLAIN, emis: .9, jit: 0, r: [0, -a, 0] }); }
  });
  mounts.tier = level;
}
// Moving dressing: orbiting rune stones from level 4, a halo and a glowing ring at level 6.
function makeTierFX(t) {
  const lv = t.lvl; if (lv < 3) return;
  const T = TIER[lv], g = new THREE.Group(), col = new THREE.Color(T.gem[0] * .55, T.gem[1] * .55, T.gem[2] * .55);
  const mat = new THREE.MeshBasicMaterial({ color: col });
  const n = lv - 1; g.userData.runes = [];
  for (let i = 0; i < n; i++) { const S = new Soup(); S.add(gOct(), { s: [.09, .16, .09], c: [1, 1, 1], jit: 0 }); const m = new THREE.Mesh(S.build(), mat); g.add(m); g.userData.runes.push(m); }
  if (lv >= 5) {
    const top = (t.mounts.top || 3) + .55;
    const halo = new THREE.Mesh(new THREE.TorusGeometry(.95, .06, 6, 32), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 1.9, .8), transparent: true, opacity: .9, blending: THREE.AdditiveBlending, depthWrite: false }));
    halo.rotation.x = HPI; halo.position.y = top; g.add(halo); g.userData.halo = halo;
    const ring = new THREE.Mesh(new THREE.RingGeometry(1.75, 2.0, 48), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.6, 1.2, .4), transparent: true, opacity: .35, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide }));
    ring.rotation.x = -HPI; ring.position.y = .06; g.add(ring); g.userData.ring = ring;
    const beam = new THREE.Mesh(new THREE.CylinderGeometry(.06, .34, 5.5, 10, 1, true), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.2, 1.7, .6), transparent: true, opacity: .22, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide }));
    beam.position.y = top + 2.6; g.add(beam); g.userData.beam = beam;
  }
  t.tierFx = g; t.group.add(g);
}
function updateTierFX(t, dt) {
  const g = t.tierFx; if (!g) return;
  const u = g.userData, n = u.runes.length, sp = G.t * (.6 + .08 * t.lvl), on = t.down > 0 ? .25 : 1;
  u.runes.forEach((m, i) => { const a = sp + i / n * TAU; m.position.set(Math.cos(a) * 1.45, 1.1 + Math.sin(G.t * 2 + i) * .18, Math.sin(a) * 1.45); m.rotation.y = G.t * 2 + i; m.visible = on > .5; });
  if (u.halo) { u.halo.rotation.z = G.t * .8; u.halo.position.y = (t.mounts.top || 3) + .55 + Math.sin(G.t * 1.7) * .08; u.halo.material.opacity = .9 * on; }
  if (u.ring) u.ring.material.opacity = (.22 + .14 * Math.sin(G.t * 3)) * on;
  if (u.beam) u.beam.material.opacity = (.16 + .08 * Math.sin(G.t * 2.3)) * on;
  if (t.lvl >= 5 && on === 1 && rnd() < dt * 6) { const a = rnd() * TAU; fxPart(t.x + Math.cos(a) * 1.3, t.y + .2, t.z + Math.sin(a) * 1.3, 0, rr(.8, 1.6), 0, rr(.7, 1.2), rr(.04, .07), 2.6, 2, .7, { drag: .4 }); }
}
// The moment a level lands: a column of light, a ring on the pad, sparks, and the new level number.
function fxLevelUp(t) {
  const lv = t.lvl, T = TIER[lv] || TIER[1], top = (t.mounts && t.mounts.top) || 3, gem = T.gem || [2.2, 1.6, .6];
  fxPillar(t.x, t.y, t.z, gem, top + 3 + lv, .9, .8 + lv * .1);
  fxRing(t.x, t.y + .05, t.z, 1.6 + lv * .25, gem, .7, .9);
  fxSpiral(t.x, t.y, t.z, 10 + lv * 4, 1.3, gem, top + 1);
  fxSparks(t.x, t.y + top * .6, t.z, 14 + lv * 4, 5, gem[0], gem[1], gem[2], { grav: 5, size: .06 });
  lightFlash(t.x, t.y + top, t.z, 0xffe0a0, 600 + lv * 200, .45, 18);
  UI.floatText(t.x, t.y + top + .8, t.z, (QZ.lang === 'en' ? 'LV ' : '等級 ') + (lv + 1), lv >= 5 ? '#ffe68a' : lv >= 3 ? '#9fd0ff' : '#ffd9a8', 0, 1);
  if (lv >= TOWER_MAX) { for (let i = 0; i < 3; i++) fxFirework(t.x + rr(-1, 1), t.y + top, t.z + rr(-1, 1), [2.6, 2.1, .9], i * .25); FX.shake = Math.min(1, FX.shake + .25); }
}
