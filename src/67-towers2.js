
// Round 9: five more towers, built on mechanics from the old tower-defense plans (rapid fire, a
// boomerang, a mine layer, an orbital strike, a money farm) with their own names, models and effects.
Object.assign(TOWER, {
  repeater: { name: 'Repeater', short: 'Repeater', icon: 'repeater', cost: [130, 140, 200], range: [6.4, 6.9, 7.4], dmg: [5, 7, 9], rate: [.34, .3, .26], air: true, ground: true, light: [40, 50, 60], desc: ['Rapid crossbow bolts.', 'Can hit flyers.'] },
  glaive: { name: 'Moon glaive', short: 'Glaive', icon: 'glaive', cost: [140, 150, 220], range: [5.6, 6.1, 6.6], dmg: [16, 25, 38], rate: [2.4, 2.2, 2.0], blades: [1, 1, 2], air: true, ground: true, light: [40, 50, 62], desc: ['A spinning blade cuts', 'out and back again.'] },
  sapper: { name: "Sapper's den", short: 'Sapper', icon: 'sapper', cost: [120, 130, 190], range: [4.6, 5.1, 5.6], dmg: [45, 70, 105], rate: [3.2, 3.0, 2.8], mines: [2, 3, 4], splash: [1.4, 1.6, 1.8], air: false, ground: true, light: [40, 50, 60], desc: ['Plants rune mines', 'on the road nearby.'] },
  meteor: { name: 'Star observatory', short: 'Observatory', icon: 'meteor', cost: [180, 190, 270], range: [13, 14, 15], dmg: [120, 190, 300], rate: [11, 10, 9], radius: [2.0, 2.3, 2.6], air: false, ground: true, light: [50, 60, 75], desc: ['Calls down a meteor on', 'the thickest crowd.'] },
  alchemy: { name: 'Alchemy works', short: 'Alchemy', icon: 'alchemy', cost: [150, 160, 230], range: [2.5, 2.5, 2.5], gold: [10, 15, 22], rate: [9, 8.5, 8], air: false, ground: false, light: [50, 60, 75], desc: ['Brews gold while', 'monsters are on the road.'] },
});
ALL_KINDS.push('repeater', 'glaive', 'sapper', 'meteor', 'alchemy');
for (const k in TOWER) extendLevels(TOWER[k]);
G.glaives = []; G.mines = []; G.meteors = [];

// ---- Models (three forms each; FORM maps the six levels onto them) ----
const BP2 = {
  repeater({ piece, lvl, mounts, w, wd, st, sdk, sl, iron, corners }) {
    const H = [.8, 1.15, 1.5][lvl];
    piece('base', 0, S => { S.cyl(1.05, .26, 0, .13, 0, sdk, { n: 8, l: L_MASON }); S.cyl(.9, H - .26, 0, .26 + (H - .26) / 2, 0, lvl ? st : wd, { n: 8, l: lvl ? L_MASON : L_WOOD }); S.cyl(.98, .14, 0, H + .07, 0, sl, { n: 8, l: L_MASON }); });
    if (lvl >= 1) piece('bands', 1, S => { for (const y of lvl === 2 ? [H * .35, H * .7] : [H * .55]) S.cyl(.93, .08, 0, y, 0, iron, { n: 8, l: L_METAL }); });
    piece('crates', 2, S => { S.box(.34, .3, .34, -.62, H + .29, -.55, wd, { l: L_WOOD }); S.box(.3, .22, .3, -.6, H + .55, -.5, w, { l: L_WOOD }); if (lvl === 2) for (const [a, b] of corners) S.box(.2, .26, .2, a * .72, H + .27, b * .72, st, { l: L_MASON }); });
    mounts.gun = [0, H + .14, 0]; mounts.top = H + 1.0; mounts.lightAt = [0, H + .6, 0]; mounts.flame = null;
  },
  glaive({ piece, lvl, mounts, st, sdk, sl }) {
    const H = [.6, .8, 1.0][lvl], R0 = [.9, 1.0, 1.08][lvl], horn = lvl === 2 ? COL.ironL : sl;
    piece('dais', 0, S => { S.cyl(R0 + .1, .24, 0, .12, 0, sdk, { n: 10, l: L_MASON }); S.cyl(R0, H - .24, 0, .24 + (H - .24) / 2, 0, st, { n: 10, l: L_MASON }); S.cyl(R0 * .7, .06, 0, H + .03, 0, [.35, .38, .6], { n: 10, l: L_PLAIN, emis: .12, jit: 0 }); });
    piece('horns', 1, S => {
      for (const sg of [-1, 1]) { let prev = null; for (let i = 0; i <= 7; i++) { const t = i / 7, p = [sg * (.72 - .58 * t * t + .22 * Math.sin(PI * t)), H + (1.9 + lvl * .2) * t, 0]; if (prev) S.seg(prev, p, .13 - .1 * (t - 1 / 7), .13 - .1 * t, horn, { l: lvl === 2 ? L_METAL : L_MASON, n: 5 }); prev = p; } }
    });
    if (lvl >= 1) piece('posts', 2, S => { for (let k = 0; k < 4; k++) { const a = (k + .5) / 4 * TAU, x = Math.cos(a) * (R0 - .1), z = Math.sin(a) * (R0 - .1); S.cyl(.07, .55, x, H + .27, z, sl, { n: 6, l: L_MASON }); S.sph(.09, x, H + .6, z, [.8, .6, 1.4], { l: L_PLAIN, w: 6, h: 4, smooth: false, emis: .6 }); } });
    mounts.blade = [0, H + 1.25 + lvl * .1, 0]; mounts.top = H + 2.2 + lvl * .2; mounts.lightAt = [0, H + 1.2, 0]; mounts.flame = null;
  },
  sapper({ piece, lvl, mounts, w, wd, st, sdk, iron }) {
    const H = [.7, .9, 1.1][lvl];
    piece('bunker', 0, S => { S.box(1.8, .22, 1.6, 0, .11, 0, sdk, { l: L_MASON }); S.box(1.4, H, 1.15, 0, .22 + H / 2, -.15, lvl === 2 ? st : w, { l: lvl === 2 ? L_MASON : L_WOOD }); S.box(1.55, .12, 1.3, 0, .28 + H, -.15, wd, { l: L_WOOD }); S.box(.46, H * .72, .05, 0, .22 + H * .36, .44, COL.black, { l: L_PLAIN }); });
    piece('barrels', 1, S => { for (const [x, z] of [[-.62, .5], [.62, .5], [.7, .05]]) { S.cyl(.17, .38, x, .41, z, wd, { n: 8, l: L_WOOD }); for (const y of [.3, .52]) S.cyl(.18, .03, x, y, z, iron, { n: 8, l: L_METAL }); S.box(.12, .1, .02, x, .45, z + .17, COL.clothR, { l: L_CLOTH }); } });
    piece('tubes', 2, S => { for (const sg of lvl ? [-1, 1] : [1]) S.cyl(.13, .55, sg * .32, .5 + H, -.1, iron, { n: 8, l: L_METAL, r: [.55, 0, 0], rough: .45 }); });
    if (lvl >= 1) piece('sandbags', 3, S => { for (let i = 0; i < 5 + lvl * 2; i++) { const a = PI * .15 + i / (4 + lvl * 2) * PI * .7; S.sph(.17, Math.cos(a) * 1.15, .3, Math.sin(a) * .95 - .05, [.62, .55, .42], { sc: [1.3, .6, .9], l: L_CLOTH, w: 6, h: 4 }); } });
    mounts.tube = [.32, .72 + H, .1]; mounts.top = H + 1.0; mounts.lightAt = [0, H + .4, .6]; mounts.flame = null;
  },
  meteor({ piece, lvl, mounts, st, sdk, sl }) {
    const H = [1.6, 2.1, 2.6][lvl], R0 = [.8, .88, .95][lvl];
    piece('base', 0, S => {
      S.cyl(R0 + .25, .26, 0, .13, 0, sdk, { n: 10, l: L_MASON }); S.cyl(R0, H - .26, 0, .26 + (H - .26) / 2, 0, st, { n: 10, l: L_MASON }); S.cyl(R0 + .08, .12, 0, H + .06, 0, sl, { n: 10, l: L_MASON });
      for (let k = 0; k < 3; k++) { const a = k / 3 * TAU + .4; S.box(.16, .3, .06, Math.cos(a) * R0, H * .6, Math.sin(a) * R0, [.9, .7, .35], { l: L_PLAIN, emis: .5, r: [0, -a + HPI, 0] }); }
    });
    if (lvl >= 1) piece('buttress', 1, S => { for (let k = 0; k < 4; k++) { const a = k * HPI + PI / 4; S.box(.26, H * .7, .4, Math.cos(a) * (R0 + .08), H * .35, Math.sin(a) * (R0 + .08), sl, { l: L_MASON, r: [0, -a, 0] }); } });
    piece('dome', 2, S => { S.sph(R0 * .9, 0, H + .1, 0, lvl === 2 ? COL.brass : COL.slate, { sc: [1, .7, 1], w: 10, h: 6, l: lvl === 2 ? L_METAL : L_SLATE, rough: lvl === 2 ? .4 : .9 }); S.box(.2, .1, R0 * 1.5, 0, H + .55, 0, COL.black, { l: L_PLAIN }); });
    if (lvl === 2) piece('orbits', 3, S => { for (let k = 0; k < 16; k++) { const a = k / 16 * TAU; S.box(.18, .04, .05, Math.cos(a) * (R0 + .35), H + .3 + Math.sin(a) * .12, Math.sin(a) * (R0 + .35), COL.brass, { l: L_METAL, r: [0, -a + HPI, 0] }); } });
    mounts.scope = [0, H + .5, 0]; mounts.scopeL = [1.0, 1.15, 1.3][lvl]; mounts.top = H + 1.6; mounts.lightAt = [0, H + .5, 0]; mounts.flame = null;
  },
  alchemy({ piece, lvl, mounts, w, wd, st, sdk, iron }) {
    const W = [1.3, 1.45, 1.6][lvl], H = [.9, 1.1, 1.3][lvl], cu = C(0xb87333);
    piece('house', 0, S => {
      S.box(W + .5, .2, 1.7, 0, .1, 0, sdk, { l: L_MASON }); S.box(W, H, 1.0, -.15, .2 + H / 2, -.3, lvl ? st : w, { l: lvl ? L_MASON : L_WOOD });
      for (const sg of [-1, 1]) S.box(W + .2, .08, .68, -.15, .2 + H + .26, -.3 + sg * .26, COL.slate, { l: L_SLATE, r: [sg * .62, 0, 0] });
      S.box(.3, .9, .3, -W / 2 + .1, .2 + H + .45, -.55, st, { l: L_MASON }); S.box(.34, .08, .34, -W / 2 + .1, .2 + H + .92, -.55, sdk, { l: L_MASON });
      S.box(.22, .22, .04, .1, .2 + H * .6, .21, [.5, 1.2, .4], { l: L_PLAIN, emis: .6 });
    });
    piece('stand', 1, S => { const [fx, , fz] = [.62, 0, .45]; for (let k = 0; k < 3; k++) { const a = k / 3 * TAU; S.seg([fx + Math.cos(a) * .32, .2, fz + Math.sin(a) * .32], [fx + Math.cos(a) * .14, .62, fz + Math.sin(a) * .14], .03, .03, iron, { l: L_METAL, n: 4 }); } S.cyl(.2, .05, fx, .63, fz, iron, { n: 8, l: L_METAL }); });
    if (lvl >= 1) piece('pipes', 2, S => { S.seg([.3, .2 + H * .8, -.05], [.55, .2 + H * .8 + .25, .25], .045, .045, cu, { l: L_METAL, n: 6 }); S.seg([.55, .2 + H * .8 + .25, .25], [.62, 1.25 + lvl * .05, .45], .045, .045, cu, { l: L_METAL, n: 6 }); });
    if (lvl === 2) piece('tanks', 3, S => { for (const z of [-.75, -.2]) { S.cyl(.22, .7, W / 2 + .2, .55, z, cu, { n: 10, l: L_METAL, rough: .4 }); for (const y of [.35, .75]) S.cyl(.23, .04, W / 2 + .2, y, z, iron, { n: 10, l: L_METAL }); } });
    mounts.flask = [.62, .66, .45]; mounts.flaskS = [.3, .34, .4][lvl]; mounts.chimney = [-W / 2 + .1, .2 + H + 1.0, -.55]; mounts.top = H + 1.4; mounts.flame = [.62, .32, .45]; mounts.flameSize = .2;
  },
};

// ---- Meshes made when a build finishes ----
let _glaiveGeo = null, _mineGeo = null, _meteorGeo = null;
function glaiveGeo() {
  if (_glaiveGeo) return _glaiveGeo; const S = new Soup();
  for (let k = 0; k < 4; k++) { const a = k * HPI; for (let j = 0; j < 4; j++) { const t = j / 4, r = .12 + t * .38, b = a + t * .9; S.box(.16 - t * .1, .03, .1, Math.cos(b) * r, 0, Math.sin(b) * r, [1, 1, 1], { l: L_PLAIN, r: [0, -b, 0], jit: 0 }); } }
  S.cyl(.1, .06, 0, 0, 0, [1, 1, 1], { n: 8, l: L_PLAIN, jit: 0 }); return (_glaiveGeo = S.build());
}
function mineGeo() {
  if (_mineGeo) return _mineGeo; const S = new Soup();
  S.cyl(.26, .08, 0, .04, 0, COL.stoneD, { n: 8, l: L_MASON }); S.cyl(.18, .05, 0, .1, 0, COL.iron, { n: 8, l: L_METAL });
  for (let k = 0; k < 6; k++) { const a = k / 6 * TAU; S.cone(.04, .12, Math.cos(a) * .2, .14, Math.sin(a) * .2, COL.ironL, { n: 4, l: L_METAL }); }
  S.box(.14, .02, .04, 0, .13, 0, [1.6, .4, .2], { l: L_PLAIN, emis: 1, jit: 0 }); S.box(.04, .02, .14, 0, .13, 0, [1.6, .4, .2], { l: L_PLAIN, emis: 1, jit: 0 });
  return (_mineGeo = S.build());
}
function meteorGeo() { if (_meteorGeo) return _meteorGeo; const S = new Soup(); S.ico(.5, 0, 0, 0, [1, 1, 1], { d: 1, jit: .08 }); return (_meteorGeo = S.build()); }
const MAKE2 = {
  repeater() {
    const k = [1, 1.12, 1.25][this.form], S = new Soup(), metal = this.form === 2 ? COL.ironL : COL.bronze;
    S.cyl(.42, .12, 0, .06, 0, COL.woodD, { n: 8, l: L_WOOD });
    S.box(.18 * k, .14, .9 * k, 0, .3, .1, COL.wood, { l: L_WOOD }); S.box(.26 * k, .26, .3, 0, .48, -.05, metal, { l: L_METAL, rough: .4 });
    for (const sg of [-1, 1]) { S.seg([0, .32, .5 * k], [sg * .5 * k, .32, .38 * k], .045, .035, COL.woodD, { l: L_WOOD, n: 4 }); S.seg([sg * .5 * k, .32, .38 * k], [sg * .66 * k, .32, .12 * k], .035, .025, COL.woodD, { l: L_WOOD, n: 4 }); S.seg([sg * .66 * k, .33, .12 * k], [0, .36, -.15], .01, .01, COL.black, { n: 3 }); }
    S.box(.08, .06, .5 * k, 0, .38, .45 * k, COL.steel, { l: L_METAL });
    this.carriage = new THREE.Mesh(S.build(), MAT.world); this.carriage.castShadow = true; this.carriage.position.set(...this.mounts.gun); this.group.add(this.carriage); this.gunYaw = this.yaw; this.muzzle = .9 * k;
  },
  glaive() { this.bladeMat = this.bladeMat || new THREE.MeshBasicMaterial({ color: new THREE.Color(.85, .75, 1.3) }); const m = new THREE.Mesh(glaiveGeo(), this.bladeMat); m.position.set(...this.mounts.blade); m.scale.setScalar(1 + this.form * .12); this.group.add(m); this.extra.push(m); this.blade = m; this.out = 0; },
  sapper() { this.roadS = null; },
  meteor() {
    const mt = this.mounts, L = mt.scopeL, S = new Soup(), br = this.form === 2 ? COL.gold : COL.brass;
    S.cyl(.12, L, 0, 0, L / 2 - .2, br, { n: 8, l: L_METAL, r: [HPI, 0, 0], rough: .35 }); S.cyl(.16, .14, 0, 0, L - .2, br, { n: 8, l: L_METAL, r: [HPI, 0, 0] });
    S.cyl(.11, .02, 0, 0, L - .12, [1.4, 1.6, 2.4], { n: 8, l: L_PLAIN, r: [HPI, 0, 0], emis: 1, jit: 0 }); S.box(.1, .3, .1, 0, -.15, 0, COL.iron, { l: L_METAL });
    const g = new THREE.Group(), m = new THREE.Mesh(S.build(), MAT.world); m.castShadow = true; m.rotation.x = -.9; g.add(m); g.position.set(...mt.scope); this.group.add(g); this.extra.push(g); this.scope = g; this.scopeYaw = 0; this.aim = null;
  },
  alchemy() {
    const mt = this.mounts, s = mt.flaskS, g = new THREE.Group();
    const liquid = new THREE.Mesh(new THREE.SphereGeometry(s * .88, 12, 8), new THREE.MeshBasicMaterial({ color: new THREE.Color(.4, 1.5, .35) }));
    const glass = new THREE.Mesh(new THREE.SphereGeometry(s, 14, 10), new THREE.MeshBasicMaterial({ color: new THREE.Color(.8, 1, .9), transparent: true, opacity: .22, blending: THREE.AdditiveBlending, depthWrite: false }));
    const neck = new THREE.Mesh(new THREE.CylinderGeometry(s * .25, s * .3, s * .9, 8), glass.material); neck.position.y = s * 1.2;
    g.add(liquid, glass, neck); g.position.set(mt.flask[0], mt.flask[1] + s, mt.flask[2]); this.group.add(g); this.extra.push(g); this.flask = g; this.liquid = liquid; this.brewT = 0;
  },
};
Tower.prototype.make2 = function () { const f = MAKE2[this.kind]; if (f) f.call(this); };

// ---- Behaviour ----
const _w2 = { x: 0, y: 0, z: 0 }, _p2 = { x: 0, y: 0, z: 0, tx: 0, tz: 0 };
const UPD2 = {
  repeater(dt, d, lvl) {
    const tgt = findTarget(this.x, this.z, this.range, true, true); this.recoil = Math.max(0, this.recoil - dt * 8);
    if (tgt) {
      const q = aimPoint(tgt, .3, _ap2), want = Math.atan2(q.x - this.x, q.z - this.z); this.gunYaw = angDamp(this.gunYaw, want, 9, dt);
      if (Math.abs(angDiff(this.gunYaw, want)) < .3 && this.cool <= 0) {
        this.cool = d.rate[lvl] * cdMul(this) * rr(.9, 1.1); this.recoil = 1;
        const sx = Math.sin(this.gunYaw), cz = Math.cos(this.gunYaw), m = this.mounts.gun, k = this.sc || 1, x = this.x + sx * this.muzzle * k, y = this.y + (m[1] + .38) * k, z = this.z + cz * this.muzzle * k;
        shootArrow(x, y, z, tgt, d.dmg[lvl], this, 'bolt');
        FX.add.push(x, y, z, .7, .7, 0, 0, 1.4, 1.8, 2.6, .8, 0, 0, 0, 0); if (rnd() < .5) sfx('bow', x, z, .35, rnd());
      }
    } else this.gunYaw = angDamp(this.gunYaw, this.yaw + Math.sin(G.t * .4 + this.idx) * .6, 1.5, dt);
    this.carriage.rotation.y = this.gunYaw - this.yaw; this.carriage.position.y = this.mounts.gun[1] - this.recoil * .03;
  },
  glaive(dt, d, lvl) {
    const bl = this.blade; bl.visible = this.out === 0; bl.rotation.y += dt * (this.cool < .6 ? 14 : 3); bl.position.y = this.mounts.blade[1] + Math.sin(G.t * 2 + this.idx) * .08;
    if (bl.visible && rnd() < dt * 10) { this.w(this.mounts.blade, _w2); fxPart(_w2.x + rr(-.3, .3), _w2.y, _w2.z + rr(-.3, .3), 0, rr(.2, .6), 0, .6, .04, 1.4, 1.1, 2.4, { drag: .5 }); }
    if (this.out > 0 || this.cool > 0) return;
    const tgt = findTarget(this.x, this.z, this.range, true, true); if (!tgt) return;
    this.cool = d.rate[lvl] * cdMul(this); this.w(this.mounts.blade, _w2);
    const q = aimPoint(tgt, .35, _ap2), base = Math.atan2(q.x - _w2.x, q.z - _w2.z), n = d.blades[lvl];
    for (let i = 0; i < n; i++) {
      const a = base + (n > 1 ? (i - (n - 1) / 2) * .32 : 0), m = new THREE.Mesh(glaiveGeo(), this.bladeMat); m.scale.setScalar(1.1 + this.form * .12); R.scene.add(m);
      G.glaives.push({ x: _w2.x, y: _w2.y, z: _w2.z, y0: _w2.y, dx: Math.sin(a), dz: Math.cos(a), go: this.range + .6, went: 0, back: false, hit: new Set(), tower: this, dmg: d.dmg[lvl], mesh: m, spin: 0, lx: _w2.x, ly: _w2.y, lz: _w2.z, t: 0 });
      this.out++;
    }
    sfx('slash', this.x, this.z, .7, rnd());
  },
  sapper(dt, d, lvl) {
    if (TOWER_STUN || this.cool > 0 || G.phase !== 'play') return;
    const mine = G.mines.filter(q => q.tower === this).length; if (mine >= d.mines[lvl]) { this.cool = .5; return; }
    if (!this.roadS) { this.roadS = []; const r2 = this.range * this.range; for (let s = 1; s < G.B.L - 1; s += .4) { const p = pathAt(G.B, s, _p2); const dd = dist2(p.x, p.z, this.x, this.z); if (dd < r2 && dd > 2.4) this.roadS.push(s); } }
    if (!this.roadS.length) { this.cool = 99; return; }
    let best = null;
    for (let k = 0; k < 6 && !best; k++) { const s = this.roadS[Math.floor(rnd() * this.roadS.length)], lat = rr(-.7, .7), p = pathAt(G.B, s, _p2), x = p.x - p.tz * lat, z = p.z + p.tx * lat; if (G.mines.every(q => dist2(q.tx, q.tz, x, z) > 1.4)) best = { x, z, y: G.B.heightAt(x, z) }; }
    if (!best) { this.cool = .6; return; }
    this.cool = d.rate[lvl] * cdMul(this);
    this.w(this.mounts.tube, _w2); const m = new THREE.Mesh(mineGeo(), MAT.world); m.castShadow = true; m.position.set(_w2.x, _w2.y, _w2.z); R.scene.add(m);
    G.mines.push({ x0: _w2.x, y0: _w2.y, z0: _w2.z, tx: best.x, ty: best.y, tz: best.z, t: 0, T: .75, armed: false, arm: .5, tower: this, dmg: d.dmg[lvl], splash: d.splash[lvl], mesh: m, ph: rnd() * 6 });
    fxSmoke(_w2.x, _w2.y + .1, _w2.z, 0, rr(.4, .8), 0, 1, .3, .6, .3, .29, .28, .5, { drag: 1.5 }); sfx('cannon', this.x, this.z, .35, 0);
  },
  meteor(dt, d, lvl) {
    const sc = this.scope;
    if (this.aim) {
      const a = this.aim; a.t -= dt; this.scopeYaw = angDamp(this.scopeYaw, Math.atan2(a.x - this.x, a.z - this.z) - this.yaw, 6, dt);
      const pulse = .5 + .5 * Math.sin(G.t * 18); FX.add.push(a.x, a.y + .08, a.z, a.r * 2.2, a.r * 2.2, 0, 0, 2.6, .5, .3, .35 + .35 * pulse, 4, 0, .52, 1);
      if (a.t <= 0) { this.aim = null; dropMeteor(this, a); }
    } else {
      this.scopeYaw += dt * .15; const ready = this.cool <= 0;
      if (ready && !TOWER_STUN && G.phase === 'play') { const c = crowdPoint(this.x, this.z, this.range, d.radius[lvl]); if (c) { this.aim = { x: c.x, z: c.z, y: G.B.heightAt(c.x, c.z), r: d.radius[lvl], t: 1.1 }; this.cool = d.rate[lvl] * cdMul(this); sfx('charge', this.x, this.z, .9); } }
    }
    sc.rotation.y = this.scopeYaw;
    if (this.cool < 1.5 || this.aim) { this.w([this.mounts.scope[0], this.mounts.scope[1] + .6, this.mounts.scope[2]], _w2); FX.add.push(_w2.x, _w2.y, _w2.z, 1.2, 1.2, 0, 0, 1.4, 1.6, 2.6, .5 + .4 * Math.sin(G.t * 10), 0, 0, 0, 0); }
  },
  alchemy(dt, d, lvl) {
    const brewing = G.phase === 'play' && !TOWER_STUN && (G.mons.length > 0 || G.spawning), f = this.flask, s = this.mounts.flaskS;
    this.brewT = damp(this.brewT, brewing ? 1 : .25, 2, dt);
    this.liquid.scale.setScalar(.9 + .06 * Math.sin(G.t * 6 + this.idx) * this.brewT); f.position.y = this.mounts.flask[1] + s + Math.sin(G.t * 9) * .01 * this.brewT;
    if (rnd() < dt * 12 * this.brewT) { this.w([this.mounts.flask[0] + rr(-.08, .08), this.mounts.flask[1] + s * 2.4, this.mounts.flask[2] + rr(-.08, .08)], _w2); fxPart(_w2.x, _w2.y, _w2.z, rr(-.1, .1), rr(.4, .9), rr(-.1, .1), rr(.5, 1), rr(.04, .07), .6, 2.2, .5, { drag: .5, rise: .4 }); }
    if (rnd() < dt * 2 * this.brewT) { this.w(this.mounts.chimney, _w2); fxSmoke(_w2.x, _w2.y, _w2.z, rr(-.1, .1), rr(.6, 1), rr(-.1, .1), rr(2, 3), .3, 1, .3, .42, .3, .35, { drag: .4, rise: .4 }); }
    if (!brewing) { if (this.cool < 1) this.cool = 1; return; }
    if (this.cool > 0) return;
    this.cool = d.rate[lvl] * cdMul(this);
    const gold = Math.round(d.gold[lvl] * (MOD.gold || 1)); this.w([this.mounts.flask[0], this.mounts.flask[1] + s * 2, this.mounts.flask[2]], _w2);
    dropCoins(_w2.x, _w2.y, _w2.z, gold, Math.min(6, 2 + lvl)); this.dealt += gold; ACH.add('alchemy', gold);
    fxSpiral(this.x + this.mounts.flask[0] * this.cs, this.y, this.z, 10, .5, [2.2, 1.7, .5], 2); fxTimed(5, _w2.x, _w2.y, _w2.z, 1.6, 1.6, .8, 2.4, .6, .9, .25);
    UI.floatText(_w2.x, _w2.y + .6, _w2.z, '+' + gold, '#ffe2a0', 0, 0); sfx('coin', this.x, this.z, .8, 1);
  },
};
Tower.prototype.upd2 = function (dt, d, lvl) { const f = UPD2[this.kind]; if (!f) return false; f.call(this, dt, d, lvl); return true; };
Tower.prototype.sell2 = function () { clearTowerShots(this); };

// The point in range that the most ground monsters crowd around.
function crowdPoint(x, z, range, r) {
  let best = null, bn = 0, bp = -1; const r2 = range * range, rr2 = r * r;
  for (const m of G.mons) {
    if (m.dead || m.hp <= 0 || m.fly || !m.vis || dist2(x, z, m.x, m.z) > r2) continue;
    let n = 0; for (const o of G.mons) if (!o.dead && o.hp > 0 && !o.fly && o.vis && dist2(m.x, m.z, o.x, o.z) < rr2) n += o.def.boss ? 3 : 1;
    if (n > bn || (n === bn && m.prog > bp)) { bn = n; bp = m.prog; best = m; }
  }
  return best ? { x: best.x + (best._tx || 0) * .6, z: best.z + (best._tz || 0) * .6 } : null;
}
function dropMeteor(t, a) {
  const m = new THREE.Mesh(meteorGeo(), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.6, 1.3, .4) })); m.scale.setScalar(.7 + t.form * .15); R.scene.add(m);
  const dir = rnd() * TAU; G.meteors.push({ x0: a.x + Math.cos(dir) * 7, y0: a.y + 24, z0: a.z + Math.sin(dir) * 7, tx: a.x, ty: a.y, tz: a.z, t: 0, T: .85, r: a.r, dmg: t.def.dmg[t.lvl], tower: t, mesh: m, lt: 0 });
  sfx('whoomp', a.x, a.z, 1.2, .1);
}
function clearTowerShots(t) {
  for (const L of [G.glaives, G.mines, G.meteors]) for (let i = L.length - 1; i >= 0; i--) if (!t || L[i].tower === t) { const q = L[i]; if (q.mesh) { R.scene.remove(q.mesh); if (q.mesh.material && q.mesh.material !== MAT.world && L === G.meteors) q.mesh.material.dispose(); } swapRemove(L, i); }
  if (t) t.out = 0;
}
function updateTowers2(dt) {
  const B = G.B;
  for (let i = G.glaives.length - 1; i >= 0; i--) {
    const g = G.glaives[i], t = g.tower, sp = 11 * dt; g.t += dt;
    if (!g.back) { g.x += g.dx * sp; g.z += g.dz * sp; g.went += sp; if (g.went >= g.go) { g.back = true; g.hit.clear(); } }
    else { t.w(t.mounts.blade, _w2); const dx = _w2.x - g.x, dz = _w2.z - g.z, dy = _w2.y - g.y, l = Math.hypot(dx, dz, dy); if (l < .5 || g.t > 4 || !t.alive) { R.scene.remove(g.mesh); swapRemove(G.glaives, i); if (t.out > 0) t.out--; continue; } const k = Math.min(1, sp * 1.1 / l); g.x += dx * k; g.z += dz * k; g.y += dy * k; }
    if (!g.back) g.y = lerp(g.y0, B.heightAt(g.x, g.z) + .9, Math.min(1, g.went / 2.5));
    g.spin += dt * 22; g.mesh.position.set(g.x, g.y, g.z); g.mesh.rotation.y = g.spin;
    FX.segs.push(g.x, g.y, g.z, .14, g.lx, g.ly, g.lz, 0, 1.2, 1, 2.4, .8); FX.add.push(g.x, g.y, g.z, 1.1, 1.1, 0, 0, .9, .8, 1.8, .7, 0, 0, 0, 0); g.lx = g.x; g.ly = g.y; g.lz = g.z;
    if (G.phase !== 'play') continue;
    for (const m of G.mons) {
      if (m.dead || m.hp <= 0 || !m.vis || g.hit.has(m)) continue;
      const rr2 = (.7 + m.rad) ** 2; if (dist2(g.x, g.z, m.x, m.z) > rr2 || Math.abs((m.y + (m.hitH || .5)) - g.y) > 2.2) continue;
      g.hit.add(m); fxSparks(m.x, m.y + (m.hitH || .5), m.z, 6, 3, 1.4, 1.1, 2.4, { size: .05, grav: 5 }); sfx('arrowHit', m.x, m.z, .5, rnd());
      hitMonster(m, g.dmg, 'blade', g.back ? -g.dx : g.dx, g.back ? -g.dz : g.dz, t);
    }
  }
  for (let i = G.mines.length - 1; i >= 0; i--) {
    const q = G.mines[i];
    if (q.t < q.T) { q.t += dt; const u = Math.min(1, q.t / q.T); q.mesh.position.set(lerp(q.x0, q.tx, u), lerp(q.y0, q.ty, u) + 2.2 * 4 * u * (1 - u), lerp(q.z0, q.tz, u)); q.mesh.rotation.y += dt * 8; if (u >= 1) { fxDust(q.tx, q.ty + .05, q.tz, 4, .6, { speed: 1.4 }); sfx('hammer', q.tx, q.tz, .4, rnd()); } continue; }
    q.mesh.position.set(q.tx, q.ty, q.tz);
    if (!q.armed) { q.arm -= dt; if (q.arm <= 0) q.armed = true; continue; }
    q.ph += dt * 5; const blink = .45 + .55 * Math.max(0, Math.sin(q.ph)); FX.add.push(q.tx, q.ty + .16, q.tz, .55, .55, 0, 0, 2.6, .5, .25, blink, 0, 0, 0, 0);
    if (G.phase !== 'play') continue;
    let boom = false; for (const m of G.mons) { if (m.dead || m.hp <= 0 || m.fly || !m.vis) continue; if (dist2(q.tx, q.tz, m.x, m.z) < (.55 + m.rad) ** 2) { boom = true; break; } }
    if (boom) { R.scene.remove(q.mesh); swapRemove(G.mines, i); fxRing(q.tx, q.ty + .05, q.tz, q.splash * 1.2, [2.6, .6, .3], .4, .9); explodeAt(q.tx, q.ty + .15, q.tz, q.dmg, q.splash, q.tower && q.tower.alive ? q.tower : null); }
  }
  for (let i = G.meteors.length - 1; i >= 0; i--) {
    const q = G.meteors[i]; q.t += dt; const u = Math.min(1, q.t / q.T), e = u * u;
    const x = lerp(q.x0, q.tx, e), y = lerp(q.y0, q.ty, e), z = lerp(q.z0, q.tz, e); q.mesh.position.set(x, y, z); q.mesh.rotation.x += dt * 5; q.mesh.rotation.z += dt * 3;
    FX.add.push(x, y, z, 3.2, 3.2, 0, 0, 2.6, 1.2, .35, .9, 0, 0, 0, 0); FX.add.push(x, y, z, 1.4, 1.4, 0, 0, 3, 2.4, 1.4, 1, 0, 0, 0, 0);
    for (let k = 0; k < 3; k++) fxSmoke(x + rr(-.3, .3), y + rr(-.3, .3), z + rr(-.3, .3), rr(-.3, .3), rr(0, .6), rr(-.3, .3), rr(.8, 1.6), rr(.4, .8), 1.4, .22, .18, .16, .6, { drag: 1 });
    fxPart(x, y, z, rr(-1, 1), rr(0, 2), rr(-1, 1), rr(.3, .7), rr(.06, .12), 2.6, 1.2, .3, { grav: 2 });
    q.lt -= dt; if (q.lt <= 0) { q.lt = .12; lightFlash(x, y, z, 0xff9a50, 500, .15, 20); }
    if (u < 1) continue;
    R.scene.remove(q.mesh); q.mesh.material.dispose(); swapRemove(G.meteors, i);
    meteorImpact(q);
  }
}
function meteorImpact(q) {
  const { tx: x, ty: y, tz: z, r } = q;
  fxExplosion(x, y + .3, z, r / 1.3); fxRing(x, y + .05, z, r * 1.6, [2.6, 1.3, .4], .7, .9); fxRing(x, y + .05, z, r * 2.6, [2, .8, .3], 1.1, .5);
  fxPillar(x, y, z, [2.6, 1.4, .5], 9, .6, 1.4); fxEmbers(x, y + .5, z, 40, r * .6);
  for (let i = 0; i < 10; i++) { _tm.compose(_tv.set(x + rr(-.5, .5), y + .3, z + rr(-.5, .5)), _tq.set(rr(-1, 1), rr(-1, 1), rr(-1, 1), 1).normalize(), _ts.set(.8, .8, .8)); addDebris(KIT.rubble, _tm, [.35, .28, .24], rr(-5, 5), rr(5, 10), rr(-5, 5), rr(4, 10), rr(1.6, 2.8)); }
  FX.decals.add(G.B.heightAt, x, z, r * 1.5, .02, .012, .008, .9, 60);
  lightFlash(x, y + 2, z, 0xffb070, 1800, .55, 30); FX.shake = Math.min(1.4, FX.shake + .9);
  sfx('explode', x, z, 1.4, 1); sfx('bossStep', x, z, 1, 1); const s0 = G.slain;
  for (const m of G.mons) {
    if (m.dead || m.hp <= 0 || m.fly || !m.vis) continue; const dd = Math.hypot(m.x - x, m.z - z); if (dd > r + m.rad) continue;
    const l = dd || 1; hitMonster(m, q.dmg * lerp(1, .5, sat(dd / r)), 'blast', (m.x - x) / l, (m.z - z) / l, q.tower && q.tower.alive ? q.tower : null);
    if (!m.dead && m.hp > 0 && !m.def.boss) m.ks = -1.5;
  }
  if (G.slain > s0) ACH.add('meteor', G.slain - s0, true);
}
