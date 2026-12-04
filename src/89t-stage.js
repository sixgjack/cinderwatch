
// Showcase stages behind the lobby pages, in the game's own 3D:
//  - 'shrine': the mountain god's island (lucky draw) and the draw ceremony;
//  - 'forge':  a forge island where the real tower model stands and is rebuilt, piece by piece, as its
//              workshop upgrades add up (the look evolves every 3 upgrade levels);
//  - 'keep':   the camera turns to the castle on the live battlefield (beacon page).
const STAGE = { mode: null, keep: null, t: 0, cer: null, disp: null, dispKey: '', flames: [], push: 0, look: null, sun: null, ems: [], wake: 0, jaw: 0 };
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
// The stages stand far from the battlefield, so each brings its own sun (with shadows) and bare ground
// (no snow, sand or moss cover from whichever land the battle is on), and gives the board's back on close.
const STAGE_BARE = { cover: [0, .55, .3, .5], coverCol: [1, 1, 1], coverP: [.7, .6, 0, 0] };
const STAGE_EM = 41;
function stageSun() {
  const g = STAGE.mode === 'shrine' ? SHRINE.g : STAGE.mode === 'forge' ? FORGE.g : null; if (!g || !STAGE.look) return;
  if (LOOK.to !== STAGE.look) LOOK.to = STAGE.look;
  SH.uCover.value.fromArray(STAGE_BARE.cover); SH.uCoverCol.value.fromArray(STAGE_BARE.coverCol); SH.uCoverP.value.fromArray(STAGE_BARE.coverP);
  LT.moon.target.position.copy(stageW(g, 0, 3, 0)); LT.moon.position.copy(stageW(g, STAGE.sun[0], STAGE.sun[1], STAGE.sun[2]));
  STAGE.ems.forEach((e, i) => { LT.emitters[STAGE_EM + i] = e; });
}
function stageWorldBack() {
  STAGE.look = null; STAGE.ems.forEach((e, i) => { e.alive = false; LT.emitters[STAGE_EM + i] = null; }); STAGE.ems.length = 0;
  const b = LOOK.bio; if (!b) return;
  SH.uCover.value.fromArray(b.cover); SH.uCoverCol.value.fromArray(b.coverCol); SH.uCoverP.value.fromArray(b.coverP);
  const m = G.B && G.B.mirrored, p = b.moonPos; LT.moon.position.set(m ? p[2] : p[0], p[1], m ? p[0] : p[2]); LT.moon.target.position.set(0, 0, 0);
}
// A lantern: a real flame, plus a warm light the spotlights can pick up.
function stageLamp(g, x, y, z, size, I) {
  const p = stageW(g, x, y, z);
  STAGE.flames.push(addFlame({ x: p.x, y: p.y, z: p.z, size, layers: 2, glow: .55, embers: .6, r: 1, g: .52, b: .18 }));
  STAGE.ems.push({ x: p.x, y: p.y + .3, z: p.z, r: 1, g: .58, b: .26, I, range: 13, on: 1, alive: true, seed: rnd() * 50, spot: true, dx: 0, dz: 0, fl: 1, _spot: 0 });
}
function stageOpen(mode) {
  if (STAGE.mode === mode) return;
  if (STAGE.mode) stageClose(true);
  STAGE.mode = mode; STAGE.t = 0; STAGE.cer = null; STAGE.push = 0; STAGE.wake = 0; STAGE.jaw = 0;
  if (!STAGE.keep) STAGE.keep = { man: CAM.man, mx: CAM.mx, mz: CAM.mz, mzoom: CAM.mzoom, elev: CAM.elev };
  // The god reads best from lower down; the forge from a little higher.
  CAM.elev = (mode === 'shrine' ? 24 : 30) * PI / 180;
  const lob = document.getElementById('lobby'); if (lob) lob.style.visibility = 'hidden';
  if (mode === 'shrine') {
    const g = buildShrine(); g.visible = true;
    // Late-afternoon mountain light: a warm sun from the front left, cool sky, little mist.
    const L = lookOf(BIOMES.find(b => b.key === 'verdant')); L.mc = [1.0, .9, .72]; L.mi[0] = 2.1; L.hs = [.5, .62, .85]; L.hg = [.16, .17, .14]; L.hi[0] = 1.25; L.fc = [.4, .5, .8]; L.fi[0] = .45; L.mist[3] *= .35; L.grade[1] *= 1.12;
    STAGE.look = L; STAGE.sun = [-24, 40, 38];
    for (const [x, y, z] of SHRINE.lamps) stageLamp(g, x, y, z, .34, 26);
  }
  if (mode === 'forge') {
    const g = buildForge(); g.visible = true;
    // Forge light: a warm lamp-like key from the front left over a blue dusk, almost no mist, so the tower
    // on the plinth reads clearly through the workshop page's open window.
    const L = lookOf(BIOMES.find(b => b.key === 'ashen')); L.mc = [1.0, .84, .62]; L.mi[0] = 2.7; L.hs = [.5, .58, .8]; L.hg = [.22, .18, .14]; L.hi[0] *= 2.4; L.fc = [.55, .62, .9]; L.fi[0] = .8; L.grade[1] *= 1.16; L.mist[3] *= .1;
    STAGE.look = L; STAGE.sun = [-26, 38, 40];
    for (const [x, y, z] of FORGE.fires) { const p = stageW(g, x, y, z); STAGE.flames.push(addFlame({ x: p.x, y: p.y, z: p.z, size: .42, layers: 2, glow: .55, embers: .6, r: 1, g: .5, b: .16 })); }
    const hp = stageW(g, 0, .95, -3.8); STAGE.flames.push(addFlame({ x: hp.x, y: hp.y, z: hp.z, size: .5, layers: 2, glow: .6, embers: .8, r: 1, g: .46, b: .14 }));
  }
  stageSun();
}
function stageClose(swap) {
  if (!STAGE.mode) return;
  if (SHRINE.g) SHRINE.g.visible = false; if (FORGE.g) FORGE.g.visible = false;
  for (const f of STAGE.flames) removeFlame(f); STAGE.flames.length = 0; stageDropTower();
  if (STAGE.cer && STAGE.cer.orb) R.scene.remove(STAGE.cer.orb); STAGE.cer = null;
  stageWorldBack();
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

// The forge camera frames the tower and its plinth inside the workshop page's open window (STAGE.hole,
// the .wk-hole element), so the rack, the plaque and the work orders never cover it.
function forgeAim(top) {
  const W = innerWidth, H = innerHeight, h = STAGE.hole; let r = h && h.isConnected ? h.getBoundingClientRect() : null;
  if (!r || r.width < 60 || r.height < 60) r = { left: W * .25, top: H * .2, width: W * .5, height: H * .6 };
  const e = CAM.elev, sy = Math.sin(CAM.yaw), cy = Math.cos(CAM.yaw), cr = [cy, 0, -sy], cu = [-Math.sin(e) * sy, Math.cos(e), -Math.sin(e) * cy];
  // On screen the tower (plinth included) is about this tall and wide, in world units.
  const tall = (top * 1.25 + .7) * Math.cos(e) + 2.2 * Math.sin(e), wide = 4.4;
  const vh = Math.max(tall * H / r.height, wide * H / r.width) * 1.04, zoom = (CAM.base || 30) / vh, vw = vh * W / H;
  const ox = (r.left + r.width / 2) / W - .5, oy = (r.top + r.height / 2) / H - .5;
  const p = stageW(FORGE.g, 0, (.52 + top) / 2 - .15, 0), lift = oy * vh - (-R.shiftY + (R.hudTop || 0) / R.dh * vh * .5);
  CAM.man = true; CAM.za = null; CAM.mzoom = zoom;
  CAM.mx = p.x - cr[0] * ox * vw + cu[0] * lift; CAM.y = p.y + cu[1] * lift; CAM.mz = p.z - cr[2] * ox * vw + cu[2] * lift;
}

// ---- Every frame (from step in 90-main.js) ----
function stageTick(dt) {
  const m = STAGE.mode; if (!m) return; STAGE.t += dt;
  const side = innerWidth > 760;
  if (m === 'keep' && G.B) { const b = G.B.beacon; stageAim(b.x, b.y + .6, b.z, 1.55, side); return; }
  stageSun();
  if (m === 'forge') {
    const t0 = STAGE.disp; forgeAim(t0 ? Math.min(9, towerTop(t0)) : 2.5);
    const t = STAGE.disp; if (t) { LT.emitters[DISP_IDX] = t.em; if (t.state !== 'active' || !UNSAFE_UPD.has(t.kind)) t.update(dt); else { t.appear = 1; updateTierFX(t, dt); t.em.on = 1; } t.group.rotation.y = t.yaw + Math.sin(STAGE.t * .4) * .35; t.em.I = Math.min(t.em.I, 3.2); t.em.range = 9; const stars = META.D.stars[t.kind] || 0; for (let i = 0; i < stars; i++) { const a = STAGE.t * 1.2 + i / stars * TAU, top = towerTop(t); FX.add.push(t.x + Math.cos(a) * 1.7, t.y + top * .55 + Math.sin(STAGE.t * 2 + i) * .2, t.z + Math.sin(a) * 1.7, .3, .3, 0, 0, 2.8, 2.3, .6, 1, 0, 0, 0, 0); } }
    return;
  }
  shrineTick(dt);
}

// ---- The mountain god and the draw ceremony ----
// 0 .. roar: the god wakes, lifts its head and roars (jaw wide, shockwaves, falling rock, shaking).
// roar .. burst: it breathes light into its cupped hands, where an orb in the prize's colour grows.
// burst: the orb bursts into a pillar of light and the cards come out.
const CER_T = { roar: 1.35, burst: 3.0 };
const GOD_GOLD = [2.4, 1.4, .4], FALL_BLUE = [.55, .8, 1.25];
function shrineTick(dt) {
  const t = STAGE.t, c = STAGE.cer, g = SHRINE.g, HD = SHRINE.HEAD, HA = SHRINE.HAND;
  const ct = c ? c.t += dt : 0, live = c && !c.burst;
  // How awake the god is (eyes), how far the jaw is open, and how much of the prize colour shows.
  const roar = live ? smooth(.1, .3, ct) * (1 - smooth(CER_T.roar - .15, CER_T.roar + .25, ct) * .55) * (1 - smooth(CER_T.burst - .7, CER_T.burst - .1, ct)) : 0;
  STAGE.wake = damp(STAGE.wake, c ? (c.burst ? .5 : 1) : 0, live ? 14 : 2.5, dt); STAGE.jaw = damp(STAGE.jaw, roar, 16, dt);
  const wake = STAGE.wake, hint = c ? smooth(CER_T.roar - .2, CER_T.roar + .9, ct) : 0, col = c ? c.col : GOD_GOLD;
  const mix = (a, b, i) => lerp(a[i], b[i], hint);
  // The head: slow breathing while it sleeps; lifted, thrown back and shaking while it roars.
  const sh = live && ct < CER_T.roar ? STAGE.jaw : 0, hd = SHRINE.head;
  hd.position.set(HD[0] + rr(-1, 1) * .07 * sh, HD[1] + Math.sin(t * 1.1) * .05 + wake * .28 + rr(-1, 1) * .05 * sh, HD[2] + wake * .12);
  hd.rotation.set(-.16 * wake * (.4 + .6 * STAGE.jaw) + Math.sin(t * 1.1) * .012, Math.sin(t * .37) * .03 * (1 - wake), rr(-1, 1) * .035 * sh);
  SHRINE.jaw.rotation.x = .02 + Math.max(0, Math.sin(t * 1.1 - .5)) * .02 + STAGE.jaw * .62 + (sh ? Math.sin(t * 46) * .03 : 0);
  // Eyes: sleepy slits that snap wide open; they, the mouth and the waterfalls take the prize's colour.
  const pulse = .82 + .18 * Math.sin(t * 2.1), eg = lerp(.55 * pulse, 2.6 + .5 * Math.sin(t * 30), wake) * (1 + hint * .5);
  for (const e of SHRINE.eyes) e.scale.set(1 + wake * .08, lerp(.3, 1.25, wake), 1);
  SHRINE.eyeMat.color.setRGB(mix(GOD_GOLD, col, 0) * eg, mix(GOD_GOLD, col, 1) * eg, mix(GOD_GOLD, col, 2) * eg);
  SHRINE.mouthMat.color.setRGB(mix(GOD_GOLD, col, 0), mix(GOD_GOLD, col, 1), mix(GOD_GOLD, col, 2)); SHRINE.mouthMat.opacity = sat(STAGE.jaw * 1.6) * (.75 + .25 * Math.sin(t * 38));
  SHRINE.fallU.uCol.value.set(lerp(FALL_BLUE[0], col[0] * .7, hint), lerp(FALL_BLUE[1], col[1] * .7, hint), lerp(FALL_BLUE[2], col[2] * .7, hint));
  // Camera: the whole god; in on the face for the roar; then down to the hands; back out at the burst.
  const k1 = live ? smooth(0, .5, ct) * (1 - smooth(CER_T.roar, CER_T.roar + .7, ct)) : 0, k2 = live ? smooth(CER_T.roar, CER_T.roar + .7, ct) : 0;
  const A = [0, 4.5, 1.5], F = SHRINE.FACE, Hn = [0, 2.7, 3.9], lp = [0, 1, 2].map(i => A[i] + (F[i] - A[i]) * k1 + (Hn[i] - A[i]) * k2), p = stageW(g, lp[0], lp[1], lp[2]);
  const fit = CAM.base / Math.max(19.5, 11.5 / Math.max(.4, CAM.aspect));
  stageAim(p.x, p.y, p.z, fit * (1 + k1 * .55 + k2 * .45), false);
  // Always there: eye glow, bowl glow, mist off the waterfalls, fireflies, a drifting cloud now and then.
  for (const sx of [-1, 1]) { const q = SHRINE.head.localToWorld(new THREE.Vector3(sx * 1.15, 3.36, 2.8)), a = .22 + wake * .5; FX.add.push(q.x, q.y, q.z, 1.5 + wake * 2.2, .9 + wake * 1.3, 0, 0, mix(GOD_GOLD, col, 0), mix(GOD_GOLD, col, 1), mix(GOD_GOLD, col, 2), a, 2, 0, 0, 0); }
  { const q = stageW(g, HA[0], HA[1] + .1, HA[2]); FX.add.push(q.x, q.y, q.z, 1.7, 1.0, 0, 0, 2.2, 1.5, .5, .16 + .05 * Math.sin(t * 3), 2, 0, 0, 0); if (rnd() < dt * 5) fxPart(q.x + rr(-.5, .5), q.y, q.z + rr(-.5, .5), 0, rr(.5, 1.1), 0, rr(.7, 1.3), rr(.04, .07), 2.8, 1.7, .5, { drag: .6, rise: .3 }); }
  for (const [x, y, z] of SHRINE.falls) { if (rnd() < dt * 22) { const q = stageW(g, x + rr(-.6, .6), y, z + rr(-.2, .3)); fxPart(q.x, q.y, q.z, rr(-.9, .9), rr(1, 2.4), rr(-.4, .9), rr(.4, .8), rr(.05, .09), 1.1, 1.4, 1.8, { grav: 6 }); } if (rnd() < dt * 2.5) { const q = stageW(g, x + rr(-.5, .5), y + .3, z + .3); fxSmoke(q.x, q.y, q.z, rr(-.2, .2), rr(.3, .7), rr(-.1, .3), rr(1.6, 2.6), rr(.7, 1.1), 1.2, .8, .9, 1.05, .16, { drag: .5 }); } }
  if (rnd() < dt * 3) { const q = stageW(g, rr(-8, 8), rr(.5, 3.5), rr(1, 9)); fxPart(q.x, q.y, q.z, rr(-.3, .3), rr(-.05, .25), rr(-.3, .3), rr(1.6, 2.8), rr(.04, .06), 1.9, 2.4, .7, { drag: .3, wob: 1 }); }
  if (rnd() < dt * .7) { const q = stageW(g, rr(-9, 9), rr(8, 12.5), rr(-7, -3)); fxSmoke(q.x, q.y, q.z, rr(-.5, .5), 0, 0, rr(6, 9), rr(2, 3.2), 1.3, .95, .96, 1.02, .1, { drag: .1 }); }
  if (!c) return;
  const mouth = SHRINE.head.localToWorld(new THREE.Vector3(0, .8, 3.0)), hand = stageW(g, HA[0], HA[1], HA[2]);
  // 1. The roar: the island shakes, shockwaves leave the mouth, rock breaks off the peak, dust rises.
  if (live && ct < CER_T.roar) {
    FX.shake = Math.max(FX.shake, .3 + STAGE.jaw * .75);
    if (ct > .18 && (c.wave = (c.wave || 0) - dt) <= 0) { c.wave = .17; fxTimed(4, mouth.x, mouth.y, mouth.z, 5.5, 5.5, 2.6, 2.0, 1.2, .75, .55); fxTimed(4, mouth.x, mouth.y, mouth.z, 3, 3, 2.8, 2.4, 1.8, .6, .35); }
    if (rnd() < dt * 60 * STAGE.jaw) { const a = rnd() * TAU, s = rr(5, 10), fw = stageW(g, 0, 0, 1).sub(stageW(g, 0, 0, 0)); fxPart(mouth.x, mouth.y, mouth.z, fw.x * s + Math.cos(a) * 2.2, Math.sin(a) * 2.2 - 1, fw.z * s + Math.sin(a) * 2.2, rr(.3, .6), rr(.05, .1), 2.8, 2.1, 1.1, { drag: 1.4, streak: 1 }); }
    if (rnd() < dt * 26) { const q = stageW(g, rr(-6, 6), rr(5, 12), -4.8 + rr(-1, 3)); fxPart(q.x, q.y, q.z, rr(-1.2, 1.2), rr(0, 1.5), rr(0, 2), 1.5, rr(.1, .24), .42, .4, .5, { grav: 10 }); }
    if (rnd() < dt * 12) { const q = stageW(g, rr(-8, 8), .2, rr(-2, 9)); fxDust(q.x, q.y, q.z, 2, 1.1, { speed: 2.2, a: .35 }); }
    if (rnd() < dt * 9) { const q = stageW(g, rr(-6, 6), rr(5, 9), rr(-3, 0)); fxPart(q.x, q.y, q.z, rr(-2, 2), rr(1, 3), rr(1, 4), rr(1, 1.8), .07, .3, .5, .22, { grav: 2.5, drag: .8, wob: 2 }); }
  }
  // 2. The breath: light streams from the mouth down into the hands, where the orb grows.
  if (live && ct >= CER_T.roar) {
    if (!c.orb) {
      const o = c.orb = new THREE.Group(); o.add(new THREE.Mesh(new THREE.SphereGeometry(.34, 14, 10), new THREE.MeshBasicMaterial({ color: new THREE.Color(3, 3, 3) })));
      o.add(new THREE.Mesh(new THREE.SphereGeometry(.66, 14, 10), new THREE.MeshBasicMaterial({ color: new THREE.Color(col[0] * .5, col[1] * .5, col[2] * .5), transparent: true, opacity: .45, blending: THREE.AdditiveBlending, depthWrite: false })));
      R.scene.add(o); sfx('charge', CAM.x, CAM.z, 1, c.best === 'SSR' ? 1 : .5);
    }
    const u = sat((ct - CER_T.roar) / (CER_T.burst - CER_T.roar)), rise = smooth(.4, 1, u) * .55, oy = hand.y + .5 + rise + Math.sin(ct * 7) * .06, size = .25 + u * 1.05 + Math.sin(ct * 22) * .05;
    c.orb.position.set(hand.x, oy, hand.z); c.orb.scale.setScalar(size); c.orb.children[1].material.color.setRGB(lerp(1.2, col[0] * .6, hint), lerp(.8, col[1] * .6, hint), lerp(.3, col[2] * .6, hint));
    FX.add.push(hand.x, oy, hand.z, 3 + u * 5, 3 + u * 5, 0, 0, mix(GOD_GOLD, col, 0), mix(GOD_GOLD, col, 1), mix(GOD_GOLD, col, 2), .75, 2, 0, 0, 0);
    const pour = 1 - smooth(.6, .8, u), path = v => { const e = v * v; return [lerp(mouth.x, hand.x, e), lerp(mouth.y, oy, e) + Math.sin(v * PI) * .9, lerp(mouth.z, hand.z, e)]; };
    if (pour > 0) for (let k = 0; k < 7; k++) { const v = (ct * 1.7 + k / 7) % 1, q = path(v), s = (1.5 - v * .5) * pour; FX.add.push(q[0], q[1], q[2], s, s, 0, 0, mix(GOD_GOLD, col, 0), mix(GOD_GOLD, col, 1), mix(GOD_GOLD, col, 2), .55 * pour, 2, 0, 0, 0); FX.add.push(q[0], q[1], q[2], .34, .34, 0, 0, 3, 3, 3, pour, 0, 0, 0, 0); }
    if (pour > 0) for (let i = 0, n = Math.ceil(dt * 150); i < n; i++) { const v = rnd(), q = path(v), x = q[0] + rr(-.3, .3), y = q[1] + rr(-.25, .25), z = q[2] + rr(-.3, .3); fxPart(x, y, z, (hand.x - mouth.x) * .8, (oy - mouth.y) * .8, (hand.z - mouth.z) * .8, rr(.25, .5), rr(.07, .14), mix(GOD_GOLD, col, 0), mix(GOD_GOLD, col, 1), mix(GOD_GOLD, col, 2), { drag: .6, streak: 1 }); }
    if (rnd() < dt * 50) { const a = rnd() * TAU, r = rr(1.2, 2.6); fxPart(hand.x + Math.cos(a) * r, oy + rr(-.8, .8), hand.z + Math.sin(a) * r, -Math.cos(a) * r * 2.2, 0, -Math.sin(a) * r * 2.2, .45, rr(.04, .08), col[0], col[1], col[2], { drag: .2 }); }
    if ((c.ring = (c.ring || 0) - dt) <= 0) { c.ring = .32 - u * .16; fxRing(hand.x, hand.y - 1.3, hand.z, 2 + u * 3.5, [mix(GOD_GOLD, col, 0), mix(GOD_GOLD, col, 1), mix(GOD_GOLD, col, 2)], .5, .7); }
    FX.shake = Math.max(FX.shake, u * u * .5);
  }
  // 3. The burst: a pillar of light from the hands, fireworks for the rare ones, and the cards come out.
  if (ct >= CER_T.burst && !c.burst) {
    c.burst = true; if (c.orb) { R.scene.remove(c.orb); c.orb = null; }
    const rare = c.best === 'SSR' ? 3 : c.best === 'SR' ? 2 : 1;
    fxPillar(hand.x, hand.y - 1, hand.z, col, 26, 1.3, 1.6 + rare * .5); fxRing(hand.x, hand.y - 1.2, hand.z, 6 + rare * 2, col, 1.1, .9); fxSparks(hand.x, hand.y + 1.6, hand.z, 40 * rare, 7, col[0], col[1], col[2], { grav: 4, size: .08 });
    fxTimed(4, hand.x, hand.y + 1.5, hand.z, 14, 14, col[0], col[1], col[2], .9, .6);
    lightFlash(hand.x, hand.y + 4, hand.z, 0xffffff, 3000 + rare * 1500, .6, 60); FX.shake = 1.2; sfx('explode', CAM.x, CAM.z, 1, .2);
    for (let i = 0; i < [0, 2, 5, 10][rare]; i++) fxFirework(hand.x + rr(-6, 6), hand.y + 1, hand.z + rr(-6, 6), col, .1 + i * .18);
    if (c.onBurst) c.onBurst();
  }
}
// Start a ceremony. `best` is the best rarity drawn; onBurst shows the cards.
function shrineCeremony(best, col, onBurst) {
  if (STAGE.cer && STAGE.cer.orb) R.scene.remove(STAGE.cer.orb);
  STAGE.cer = { t: 0, best, col, onBurst, orb: null, burst: false };
  sfx('bossStep', CAM.x, CAM.z, 1.2, .1); setTimeout(() => sfx('roar', CAM.x, CAM.z, 1.4, .05), 160); setTimeout(() => sfx('roar', CAM.x, CAM.z, 1.1, .3), 620); setTimeout(() => sfx('bossStep', CAM.x, CAM.z, 1, .3), 900);
}
// Tapping during the ceremony jumps to the burst.
function shrineSkip() { const c = STAGE.cer; if (c && !c.burst) c.t = Math.max(c.t, CER_T.burst - .05); }
// The god goes back to sleep (when the cards are put away).
function shrineRest() { if (STAGE.cer && STAGE.cer.burst) STAGE.cer = null; }
// Fireworks over the shrine when a rare card is turned.
function shrineCelebrate(col, big) {
  if (!SHRINE.g || STAGE.mode !== 'shrine') return; const p = stageW(SHRINE.g, 0, 4, 4);
  for (let i = 0; i < (big ? 7 : 3); i++) fxFirework(p.x + rr(-6, 6), p.y, p.z + rr(-6, 6), col, i * .18);
  if (big) { fxPillar(p.x, p.y - 4, p.z, col, 22, 1, 2.2); lightFlash(p.x, p.y + 4, p.z, 0xfff0c0, 3500, .5, 50); FX.shake = Math.max(FX.shake, .7); }
}
