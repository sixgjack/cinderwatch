
// Showcase stages behind the lobby pages, in the game's own 3D:
//  - 'shrine': the mountain god's island (lucky draw) and the draw ceremony;
//  - 'forge':  a forge island where the real tower model stands and is rebuilt, piece by piece, as its
//              workshop upgrades add up (the look evolves every 3 upgrade levels);
//  - 'keep':   the camera turns to the castle on the live battlefield (beacon page).
const STAGE = { mode: null, keep: null, t: 0, cer: null, disp: null, dispKey: '', flames: [], push: 0 };
const FORGE = { g: null, X: -150, Z: 150 };
const DISP_IDX = 40, UNSAFE_UPD = new Set(['guard', 'alchemy', 'sapper']);
const stageW = (g, x, y, z) => g.localToWorld(new THREE.Vector3(x, y, z));

function buildForge() {
  if (FORGE.g) return FORGE.g;
  const S = new Soup(), rng = makeRng(4049);
  const cob = C(0x6e665c), cobD = C(0x4e4842), earth = C(0x4a3a2a), rockD = C(0x3e3846), rock = C(0x5c5464), brick = C(0x8a4a34), brickD = C(0x5e3022);
  const iron = C(0x3a3c44), ironL = C(0x7a7e8a), gold = C(0xd8a840), wood = C(0x5a3a22), woodD = C(0x3a2616), red = C(0xb02a20), slate = C(0x3a3a46);
  S.cyl(9, .5, 0, -.25, 0, cob, { n: 16, l: L_COBBLE }); S.cyl(9.3, 1.6, 0, -1.25, 0, earth, { n: 16, l: L_DIRT });
  for (let k = 0; k < 18; k++) { const a = k / 18 * TAU + rng() * .2, r = rng.range(2, 8), h = rng.range(2.5, 6.5); S.cone(rng.range(1.1, 2.2), h, Math.cos(a) * r, -2 - h / 2, Math.sin(a) * r, k % 3 ? rockD : rock, { n: 5, l: L_ROCK, r: [PI, rng() * 3, 0] }); }
  for (let k = 0; k < 3; k++) S.cyl(3 + k * 2, .03, 0, .02, 0, cobD, { n: 24, l: L_COBBLE, jit: 0 });
  // The plinth the tower stands on.
  S.cyl(2.1, .5, 0, .25, 0, C(0x5e5850), { n: 12, l: L_MASON }); S.cyl(2.18, .05, 0, .51, 0, C(0x3a383e), { n: 12, l: L_METAL, emis: .04 }); for (let k = 0; k < 6; k++) { const a = k / 6 * TAU; S.box(.14, .1, .14, Math.cos(a) * 2.02, .56, Math.sin(a) * 2.02, gold, { l: L_METAL, emis: .12 }); }
  for (let k = 0; k < 4; k++) S.box(.5, .22, .7, Math.cos(k * HPI) * 2.25, .11, Math.sin(k * HPI) * 2.25, C(0x7a746a), { l: L_MASON, r: [0, -k * HPI, 0] });
  // The forge behind: brick hearth, hood and chimney, with a glowing mouth.
  S.box(4.2, 2.4, 2.2, 0, 1.2, -5, brick, { l: L_MASON }); S.box(4.6, .3, 2.6, 0, 2.55, -5, slate, { l: L_SLATE });
  S.box(.9, 3.6, .9, 1.3, 4.2, -5.4, brickD, { l: L_MASON }); S.box(1.1, .2, 1.1, 1.3, 6.05, -5.4, slate, { l: L_SLATE });
  S.box(1.3, .7, .08, 0, .9, -3.87, [1.5, .55, .16], { l: L_PLAIN, emis: .7, jit: 0 });
  // Anvil, weapon rack, barrels and crates.
  S.box(.5, .55, .4, -3, .28, -1.8, iron, { l: L_METAL }); S.box(1.1, .3, .48, -3, .7, -1.8, ironL, { l: L_METAL }); S.cone(.22, .5, -2.3, .7, -1.8, ironL, { n: 6, l: L_METAL, r: [0, 0, HPI] });
  S.box(.15, 1.6, .15, 3.2, .8, -2.6, wood, { l: L_WOOD }); S.box(.15, 1.6, .15, 4.6, .8, -1.6, wood, { l: L_WOOD }); S.seg([3.2, 1.45, -2.6], [4.6, 1.45, -1.6], .06, .06, woodD, { l: L_WOOD, n: 4 });
  for (let k = 0; k < 4; k++) { const u = .2 + k * .2, x = 3.2 + 1.4 * u, z = -2.6 + u; S.box(.07, 1.1, .03, x, .9, z, ironL, { l: L_METAL, r: [0, .62, 0] }); }
  for (const [x, z] of [[-4.6, 2.5], [-5.2, 1.3], [4.8, 2.8]]) { const T = new Soup(); PROP.barrel(T, 0, 0, 0, 1, rng); S.merge(T, { p: [x, 0, z] }); }
  { const T = new Soup(); PROP.crate(T, 0, 0, 0, .7, rng, 0); PROP.crate(T, .1, .7, .05, .5, rng, 1); S.merge(T, { p: [-4.2, 0, -3.6] }); }
  for (const sx of [-1, 1]) { const x = sx * 5.6, z = 1.2; S.seg([x, 0, z], [x, 3.6, z], .07, .06, woodD, { l: L_WOOD, n: 5 }); S.box(.05, 1.3, .9, x, 2.9, z + .47, sx < 0 ? red : C(0x2a4a8a), { l: L_CLOTH }); S.box(.06, .14, .9, x, 3.5, z + .47, gold, { l: L_METAL, emis: .2 }); }
  // Four braziers round the plinth (their fires are real flames, lit while the forge is shown).
  FORGE.fires = [];
  for (let k = 0; k < 4; k++) { const a = (k + .5) / 4 * TAU, x = Math.cos(a) * 3.4, z = Math.sin(a) * 3.4; S.cyl(.22, 1.2, x, .6, z, C(0x7a746a), { n: 6, l: L_MASON }); S.cyl(.42, .22, x, 1.3, z, iron, { n: 8, l: L_METAL }); FORGE.fires.push([x, 1.45, z]); }
  const g = new THREE.Group(), m = new THREE.Mesh(S.build(), MAT.world); m.castShadow = m.receiveShadow = true; g.add(m);
  g.position.set(FORGE.X, -.6, FORGE.Z); g.rotation.y = CAM.yaw; g.visible = false; R.scene.add(g); FORGE.g = g; return g;
}

// The tower on the plinth. Its look follows the workshop: every 3 upgrade levels it evolves one level.
const dispLevel = k => Math.min(TOWER_MAX, Math.floor([0, 1, 2].reduce((a, i) => a + perkLv(k, i), 0) / 3));
function stageShowTower(kind, evolve) {
  const lvl = dispLevel(kind), key = kind + ':' + lvl;
  if (STAGE.dispKey === key && STAGE.disp) return;
  const prev = STAGE.disp;
  if (prev && prev.kind === kind && evolve) { prev.lvl = lvl; prev.state = 'active'; prev.begin(); STAGE.dispKey = key; return; }
  if (prev) prev.dispose();
  const p = stageW(FORGE.g, 0, .52, 0), pad = { x: p.x, y: p.y, z: p.z, face: CAM.yaw + PI, s: 0, tower: null };
  const t = new Tower(pad, kind, DISP_IDX); if (lvl) { t.lvl = lvl; t.begin(); }
  STAGE.disp = t; STAGE.dispKey = key;
}
function stageDropTower() { if (STAGE.disp) { STAGE.disp.dispose(); STAGE.disp = null; STAGE.dispKey = ''; } }
// A small burst on the tower when an upgrade lands without changing its look.
function stageSpark(col) {
  const t = STAGE.disp; if (!t) return; const top = towerTop(t);
  fxSpiral(t.x, t.y, t.z, 24, 1.4, col, top + 1.2); fxSparks(t.x, t.y + top * .6, t.z, 18, 4, col[0], col[1], col[2], { grav: 5, size: .06 }); fxRing(t.x, t.y + .05, t.z, 2.4, col, .6, .9);
}

// ---- Open / close ----
function stageOpen(mode) {
  if (STAGE.mode === mode) return;
  if (STAGE.mode) stageClose(true);
  STAGE.mode = mode; STAGE.t = 0; STAGE.cer = null; STAGE.push = 0;
  if (!STAGE.keep) STAGE.keep = { man: CAM.man, mx: CAM.mx, mz: CAM.mz, mzoom: CAM.mzoom, elev: CAM.elev };
  // The cave reads best from lower down; the forge from a little higher.
  CAM.elev = (mode === 'shrine' ? 24 : 30) * PI / 180;
  const lob = document.getElementById('lobby'); if (lob) lob.style.visibility = 'hidden';
  if (mode === 'shrine') { buildShrine().visible = true; const L = lookOf(BIOMES.find(b => b.key === 'dunes')); L.grade[1] *= 1.3; L.mi[0] *= 1.25; L.hi[0] *= 1.35; L.mist[3] *= .5; LOOK.to = L; }
  if (mode === 'forge') { buildForge().visible = true; const L = lookOf(BIOMES.find(b => b.key === 'ashen')); L.grade[1] *= 1.1; L.hi[0] *= 1.25; L.mist[3] *= .5; LOOK.to = L; for (const [x, y, z] of FORGE.fires) { const p = stageW(FORGE.g, x, y, z); STAGE.flames.push(addFlame({ x: p.x, y: p.y, z: p.z, size: .42, layers: 2, glow: .55, embers: .6, r: 1, g: .5, b: .16 })); } const hp = stageW(FORGE.g, 0, .95, -3.8); STAGE.flames.push(addFlame({ x: hp.x, y: hp.y, z: hp.z, size: .5, layers: 2, glow: .6, embers: .8, r: 1, g: .46, b: .14 })); }
}
function stageClose(swap) {
  if (!STAGE.mode) return;
  if (SHRINE.g) SHRINE.g.visible = false; if (FORGE.g) FORGE.g.visible = false;
  for (const f of STAGE.flames) removeFlame(f); STAGE.flames.length = 0; stageDropTower();
  if (STAGE.cer && STAGE.cer.orb) R.scene.remove(STAGE.cer.orb); STAGE.cer = null;
  STAGE.mode = null; if (swap) return;
  const k = STAGE.keep; STAGE.keep = null;
  if (k) { CAM.man = k.man; CAM.mx = k.mx; CAM.mz = k.mz; CAM.mzoom = k.mzoom; if (k.elev !== undefined) CAM.elev = k.elev; }
  CAM.x = CAM.sx = k && k.man ? k.mx : 0; CAM.z = CAM.sz = k && k.man ? k.mz : 0;
  const lob = document.getElementById('lobby'); if (lob) lob.style.visibility = '';
  weatherLook();
}
// The camera looks at a point, nudged so it sits left of the page panel when there is one.
function stageAim(x, y, z, zoom, side) {
  CAM.man = true; CAM.za = null; CAM.mzoom = zoom; CAM.y = y;
  const off = side ? (R.viewW || 30) * .19 : 0, cr = [Math.cos(CAM.yaw), -Math.sin(CAM.yaw)];
  CAM.mx = x + cr[0] * off; CAM.mz = z + cr[1] * off;
}

// ---- Every frame (from step in 90-main.js) ----
function stageTick(dt) {
  const m = STAGE.mode; if (!m) return; STAGE.t += dt;
  const side = innerWidth > 760;
  if (m === 'keep' && G.B) { const b = G.B.beacon; stageAim(b.x, b.y + .6, b.z, 1.55, side); return; }
  if (m === 'forge') {
    const t0 = STAGE.disp, top = t0 ? Math.min(4.5, towerTop(t0)) : 2.5, p = stageW(FORGE.g, 0, .5 + top * .45, 0); stageAim(p.x, p.y, p.z, 2.5, side);
    const t = STAGE.disp; if (t) { LT.emitters[DISP_IDX] = t.em; if (t.state !== 'active' || !UNSAFE_UPD.has(t.kind)) t.update(dt); else { t.appear = 1; updateTierFX(t, dt); t.em.on = 1; } t.group.rotation.y = t.yaw + Math.sin(STAGE.t * .4) * .35; t.em.I = Math.min(t.em.I, 3.2); t.em.range = 9; const stars = META.D.stars[t.kind] || 0; for (let i = 0; i < stars; i++) { const a = STAGE.t * 1.2 + i / stars * TAU, top = towerTop(t); FX.add.push(t.x + Math.cos(a) * 1.7, t.y + top * .55 + Math.sin(STAGE.t * 2 + i) * .2, t.z + Math.sin(a) * 1.7, .3, .3, 0, 0, 2.8, 2.3, .6, 1, 0, 0, 0, 0); } }
    return;
  }
  shrineTick(dt);
}

// ---- The shrine and the draw ceremony ----
const CER_T = { orb: 1.05, burst: 2.45 };
function shrineTick(dt) {
  const t = STAGE.t, c = STAGE.cer, FZ = SHRINE.FZ, side = false;
  const ct = c ? c.t += dt : 0, push = c ? (ct < CER_T.burst ? smooth(0, 1, ct / 1.1) : Math.max(0, 1 - (ct - CER_T.burst) * 2)) : 0;
  // Camera: the whole island, pushing in on the god's face during the ceremony.
  const base = stageW(SHRINE.g, 0, 4.2, 0), face = stageW(SHRINE.g, 0, 6.2, FZ), aim = [lerp(base.x, face.x, push), lerp(base.y, face.y, push), lerp(base.z, face.z, push)];
  stageAim(aim[0], aim[1], aim[2], lerp(1.3, 1.95, push), side);
  const col = c ? c.col : [2.2, 1.1, .35], hint = c ? smooth(.2, .9, ct) : 0, glow = 1 + .25 * Math.sin(t * 2.2) + (c && ct < CER_T.burst ? 3 * hint : 0);
  SHRINE.eyeMat.color.setRGB(lerp(2.2, col[0], hint) * glow, lerp(1.1, col[1], hint) * glow, lerp(.35, col[2], hint) * glow);
  SHRINE.fallMat.color.setRGB(lerp(.7, col[0] * .8, hint), lerp(.95, col[1] * .8, hint), lerp(1.4, col[2] * .8, hint)); SHRINE.fallMat.opacity = .42 + .12 * Math.sin(t * 9) + hint * .25;
  for (const [x, y, z] of SHRINE.lamps) { const p = stageW(SHRINE.g, x, y, z), f = .8 + .2 * Math.sin(t * 13 + x); FX.add.push(p.x, p.y, p.z, 3 * f, 3 * f, 0, 0, 2.6, 1.6, .5, .9, 2, 0, 0, 0); FX.add.push(p.x, p.y, p.z, .7, .6, 0, 0, 3, 2.2, .9, 1, 0, 0, 0, 0); if (rnd() < dt * 3) fxPart(p.x, p.y + .2, p.z, 0, rr(.3, .7), 0, rr(.6, 1), .04, 2.6, 1.6, .5, { drag: .5 }); }
  { const p = stageW(SHRINE.g, 0, .7, 2.7); FX.add.push(p.x, p.y + .2, p.z, 1.4, 1.4, 0, 0, 2.6, 1.7, .5, .6, 2, 0, 0, 0); if (rnd() < dt * 6) fxPart(p.x + rr(-.1, .1), p.y + .1, p.z + rr(-.1, .1), 0, rr(.6, 1.2), 0, rr(.6, 1.1), rr(.04, .07), 2.8, 1.5, .4, { drag: .6, rise: .3 }); }
  for (const sx of [-1, 1]) { const p = stageW(SHRINE.g, sx * 1.12, 6.1, FZ + .3), e = glow - 1; FX.add.push(p.x, p.y, p.z, 1.4 + e * 1.4, .8 + e * .7, 0, 0, col[0] * .9, col[1] * .9, col[2] * .9, .35 + e * .2, 2, 0, 0, 0); }
  if (rnd() < dt * 14) { const p = stageW(SHRINE.g, rr(-.7, .7), .3, FZ + 1.2); fxPart(p.x, p.y, p.z, rr(-.5, .5), rr(.8, 1.8), rr(-.5, .5), rr(.4, .8), rr(.04, .08), .9, 1.2, 1.6, { grav: 5 }); }
  if (rnd() < dt * 1.5) { const a = rnd() * TAU, p = stageW(SHRINE.g, Math.cos(a) * 8, rr(3, 9), Math.sin(a) * 8); fxSmoke(p.x, p.y, p.z, rr(-.3, .3), rr(0, .2), rr(-.3, .3), rr(5, 8), rr(1.5, 2.5), 1.5, .9, .88, .95, .12, { drag: .2 }); }
  if (!c) return;
  // 1. The god stirs: the island shakes harder and harder, rocks break off the peak.
  if (ct < CER_T.orb) { FX.shake = Math.max(FX.shake, .25 + ct * .9); if (rnd() < dt * 18) { const p = stageW(SHRINE.g, rr(-4.5, 4.5), rr(4, 10), -3.2 + rr(-1, 3)); fxPart(p.x, p.y, p.z, rr(-1, 1), rr(0, 1.5), rr(-1, 1), 1.4, rr(.1, .22), .4, .36, .42, { grav: 9 }); } if (rnd() < dt * 8) { const p = stageW(SHRINE.g, rr(-6, 6), .2, rr(-6, 6)); fxDust(p.x, p.y, p.z, 2, 1, { speed: 2, a: .35 }); } }
  // 2. A light leaves the god's mouth and floats down to the altar.
  if (ct >= CER_T.orb && !c.orb && ct < CER_T.burst) {
    const o = c.orb = new THREE.Group(); o.add(new THREE.Mesh(new THREE.SphereGeometry(.32, 14, 10), new THREE.MeshBasicMaterial({ color: new THREE.Color(col[0], col[1], col[2]) })));
    o.add(new THREE.Mesh(new THREE.SphereGeometry(.62, 14, 10), new THREE.MeshBasicMaterial({ color: new THREE.Color(col[0] * .5, col[1] * .5, col[2] * .5), transparent: true, opacity: .45, blending: THREE.AdditiveBlending, depthWrite: false })));
    R.scene.add(o); sfx('charge', CAM.x, CAM.z, 1, c.best === 'SSR' ? 1 : .5);
  }
  if (c.orb) {
    const u = sat((ct - CER_T.orb) / .8), a = stageW(SHRINE.g, 0, 4.3, FZ + .5), b = stageW(SHRINE.g, 0, 2.6, 4.2), hov = Math.max(0, ct - CER_T.orb - .8);
    const e = u * u * (3 - 2 * u), p = [lerp(a.x, b.x, e), lerp(a.y, b.y, e) + Math.sin(e * PI) * 1.4, lerp(a.z, b.z, e)];
    c.orb.position.set(p[0], p[1] + Math.sin(hov * 6) * .08, p[2]); c.orb.scale.setScalar(1 + hov * 1.1 + Math.sin(ct * 20) * .06);
    FX.add.push(p[0], p[1], p[2], 3 + hov * 3, 3 + hov * 3, 0, 0, col[0], col[1], col[2], .7, 2, 0, 0, 0);
    if (rnd() < dt * 40) fxPart(p[0] + rr(-.2, .2), p[1] + rr(-.2, .2), p[2] + rr(-.2, .2), rr(-.4, .4), rr(-.2, .6), rr(-.4, .4), rr(.4, .8), rr(.04, .08), col[0], col[1], col[2], { drag: .8 });
    if (hov > 0 && rnd() < dt * 5) fxRing(p[0], b.y - 2.4, p[2], 1 + hov * 2, col, .5, .7);
  }
  // 3. It bursts: a pillar of light, fireworks for the rare ones, and the cards come out.
  if (ct >= CER_T.burst && !c.burst) {
    c.burst = true; if (c.orb) { R.scene.remove(c.orb); c.orb = null; }
    const p = stageW(SHRINE.g, 0, 0, 3.6), rare = c.best === 'SSR' ? 3 : c.best === 'SR' ? 2 : 1;
    fxPillar(p.x, p.y, p.z, col, 26, 1.3, 1.6 + rare * .5); fxRing(p.x, p.y + .2, p.z, 6 + rare * 2, col, 1.1, .9); fxSparks(p.x, p.y + 2.6, p.z, 40 * rare, 7, col[0], col[1], col[2], { grav: 4, size: .08 });
    lightFlash(p.x, p.y + 5, p.z, 0xffffff, 3000 + rare * 1500, .6, 60); FX.shake = 1.2; sfx('explode', CAM.x, CAM.z, 1, .2);
    for (let i = 0; i < [0, 2, 5, 10][rare]; i++) fxFirework(p.x + rr(-6, 6), p.y + 2, p.z + rr(-6, 6), col, .1 + i * .18);
    if (c.onBurst) c.onBurst();
  }
}
// Start a ceremony. `best` is the best rarity drawn; onBurst shows the cards.
function shrineCeremony(best, col, onBurst) {
  if (STAGE.cer && STAGE.cer.orb) R.scene.remove(STAGE.cer.orb);
  STAGE.cer = { t: 0, best, col, onBurst, orb: null, burst: false };
  sfx('roar', CAM.x, CAM.z, 1.3, .05); setTimeout(() => sfx('bossStep', CAM.x, CAM.z, 1.1, .2), 250); setTimeout(() => sfx('roar', CAM.x, CAM.z, 1, .2), 700);
}
// Tapping during the ceremony jumps to the burst.
function shrineSkip() { const c = STAGE.cer; if (c && !c.burst) c.t = Math.max(c.t, CER_T.burst - .05); }
// Fireworks over the shrine when a rare card is turned.
function shrineCelebrate(col, big) {
  if (!SHRINE.g || STAGE.mode !== 'shrine') return; const p = stageW(SHRINE.g, 0, 4, 3);
  for (let i = 0; i < (big ? 7 : 3); i++) fxFirework(p.x + rr(-6, 6), p.y, p.z + rr(-6, 6), col, i * .18);
  if (big) { fxPillar(p.x, p.y - 4, p.z, col, 22, 1, 2.2); lightFlash(p.x, p.y + 4, p.z, 0xfff0c0, 3500, .5, 50); FX.shake = Math.max(FX.shake, .7); }
}
