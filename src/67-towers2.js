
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

// ---- Models: every one of the six levels has its own build (`level` 0..5; `lvl` is the 3-step FORM) ----
const SILV = C(0xc4ccdc), MOONC = [.85, .9, 1.45], CU2 = C(0xb87333), HAZY = C(0xd8a428), REDL = [2.6, .55, .25];
// Small shape helpers for the models below. Option objects are always fresh, since Soup writes into them.
function gear2(S, x, y, z, R, th, teeth, col, ax) {
  const rot = ax === 'x' ? [0, 0, HPI] : [HPI, 0, 0];
  S.cyl(R * .84, th, x, y, z, col, { n: 10, l: L_METAL, rough: .35, r: rot }); S.cyl(R * .28, th * 1.7, x, y, z, mulC(col, .6), { n: 6, l: L_METAL, r: rot });
  for (let i = 0; i < teeth; i++) {
    const a = i / teeth * TAU, ca = Math.cos(a), sa = Math.sin(a);
    if (ax === 'x') S.box(th, R * .3, R * .24, x, y + ca * R * .88, z + sa * R * .88, col, { l: L_METAL, rough: .35, r: [a, 0, 0] });
    else S.box(R * .24, R * .3, th, x + sa * R * .88, y + ca * R * .88, z, col, { l: L_METAL, rough: .35, r: [0, 0, -a] });
  }
}
function ring2(S, R, t, x, y, z, col, o) { o.s = [R, R, R]; o.p = [x, y, z]; o.c = col; if (o.l === undefined) o.l = L_METAL; return S.add(gTorus(o.seg || 18, t, o.m || 4), o); }
// Tapered segments along an elliptical arc in the plane of unit vectors u and v.
function arc2(S, c, u, v, Ru, Rv, a0, a1, n, th, col, o) {
  let prev = null, rp = 0;
  for (let i = 0; i <= n; i++) {
    const t = i / n, a = lerp(a0, a1, t), ca = Math.cos(a) * Ru, sa = Math.sin(a) * Rv, r = Math.max(.014, th(t));
    const p = [c[0] + u[0] * ca + v[0] * sa, c[1] + u[1] * ca + v[1] * sa, c[2] + u[2] * ca + v[2] * sa];
    if (prev) S.seg(prev, p, rp, r, col, Object.assign({ n: 4 }, o)); prev = p; rp = r;
  }
}
const taper = (m, e = .014) => t => e + m * Math.sin(PI * t);
function mineDisc(S, x, y, z, s, glow) { S.cyl(.13 * s, .06 * s, x, y, z, COL.iron, { n: 8, l: L_METAL }); S.cyl(.07 * s, .03 * s, x, y + .04 * s, z, glow ? REDL : COL.ironL, { n: 6, l: glow ? L_PLAIN : L_METAL, emis: glow ? .8 : 0, jit: 0 }); }
const BP2 = {
  // 連弩塔: a hand-cranked crossbow on a tripod grows into a brass clockwork gun on a geared tower.
  repeater({ piece, level: L, mounts, w, wd, wl, st, sdk, sl, iron }) {
    const H = [.55, .78, 1.0, 1.1, 1.55, 1.6][L]; let T = H + .08;
    if (L === 0) {
      piece('floor', 0, S => { S.box(1.3, .1, 1.2, 0, .05, 0, wd, { l: L_WOOD }); for (const z of [-.42, 0, .42]) S.box(1.32, .03, .07, 0, .11, z, w, { l: L_WOOD }); });
      piece('tripod', 1, S => { for (let k = 0; k < 3; k++) { const a = k / 3 * TAU + .5; S.seg([Math.cos(a) * .58, .1, Math.sin(a) * .58], [Math.cos(a) * .1, H - .04, Math.sin(a) * .1], .055, .04, w, { l: L_WOOD, n: 5 }); } S.cyl(.3, .08, 0, H, 0, wd, { n: 8, l: L_WOOD }); });
      T = H + .04;
    } else if (L === 1) {
      piece('drum', 0, S => { S.cyl(.92, .14, 0, .07, 0, wd, { n: 10, l: L_WOOD }); S.cyl(.78, H - .14, 0, .14 + (H - .14) / 2, 0, w, { n: 10, l: L_WOOD }); for (const y of [.32, H - .1]) S.cyl(.8, .05, 0, y, 0, COL.rope, { n: 10, l: L_CLOTH }); S.cyl(.84, .08, 0, H + .04, 0, wd, { n: 10, l: L_WOOD }); });
      piece('stakes', 1, S => { for (let k = 0; k < 12; k++) { const a = k / 12 * TAU; S.cone(.06, .26, Math.cos(a) * .84, H + .2, Math.sin(a) * .84, wl, { n: 4, l: L_WOOD }); } });
    } else if (L === 2) {
      // An open timber trestle with a big winch wheel that winds the twin bows.
      piece('slab', 0, S => { S.box(1.6, .16, 1.6, 0, .08, 0, sdk, { l: L_MASON }); });
      piece('trestle', 1, S => { for (const a of [-1, 1]) for (const b of [-1, 1]) S.box(.16, H - .1, .16, a * .55, .16 + (H - .16) / 2, b * .55, wd, { l: L_WOOD }); for (const sg of [-1, 1]) { S.seg([-.55, .2, sg * .55], [.55, H - .1, sg * .55], .04, .04, w, { l: L_WOOD, n: 4 }); S.seg([sg * .55, .2, -.55], [sg * .55, H - .1, .55], .04, .04, w, { l: L_WOOD, n: 4 }); } S.box(1.4, .12, 1.4, 0, H, 0, w, { l: L_WOOD }); });
      piece('winch', 2, S => { const x = .9, y = .62; S.cyl(.5, .1, x, y, 0, wd, { n: 12, l: L_WOOD, r: [0, 0, HPI] }); for (let k = 0; k < 4; k++) S.box(.1, .96, .06, x, y, 0, w, { l: L_WOOD, r: [k * PI / 4, 0, 0] }); S.cyl(.07, .36, x - .14, y, 0, iron, { n: 6, l: L_METAL, r: [0, 0, HPI] }); S.seg([x + .06, y + .45, 0], [.2, H + .15, 0], .012, .012, COL.rope, { n: 3 }); });
    } else if (L === 3) {
      // A square iron-plated blockhouse with an ammunition hopper and a belt feed.
      piece('block', 0, S => { S.box(1.7, .2, 1.7, 0, .1, 0, sdk, { l: L_MASON }); S.box(1.4, H - .2, 1.4, 0, .2 + (H - .2) / 2, 0, st, { l: L_MASON, jit: .04 }); S.box(1.5, .12, 1.5, 0, H + .02, 0, iron, { l: L_METAL, rough: .5 }); });
      piece('plates', 1, S => { for (let k = 0; k < 4; k++) { const a = k * HPI, cx = Math.sin(a), cz = Math.cos(a); S.box(1.2, H * .55, .07, cx * .72, H * .5, cz * .72, COL.ironL, { l: L_METAL, rough: .45, r: [0, a, 0] }); for (const t of [-.45, 0, .45]) S.sph(.04, cx * .76 + cz * t, H * .5, cz * .76 - cx * t, COL.steel, { l: L_METAL, w: 4, h: 3, smooth: false }); } });
      piece('hopper', 2, S => { S.box(.56, 1.25, .36, -.45, .62, -.95, iron, { l: L_METAL, rough: .5 }); S.box(.6, .1, .4, -.45, 1.27, -.95, COL.steel, { l: L_METAL }); for (let i = 0; i < 5; i++) { const t = i / 4; S.box(.12, .06, .1, lerp(-.45, -.25, t), lerp(1.33, H + .25, t) + Math.sin(PI * t) * .12, lerp(-.95, -.4, t), COL.brass, { l: L_METAL }); } });
    } else if (L === 4) {
      piece('tower', 0, S => { S.cyl(1.04, .24, 0, .12, 0, sdk, { n: 10, l: L_MASON }); S.cyl(.9, .45, 0, .465, 0, st, { n: 10, l: L_MASON }); S.cyl(.78, H - .69, 0, .69 + (H - .69) / 2, 0, iron, { n: 10, l: L_METAL, rough: .5, rt: .9 }); for (const y of [.75, (H + .72) / 2]) S.cyl(.8, .07, 0, y, 0, COL.steel, { n: 10, l: L_METAL, rough: .4 }); S.cyl(.86, .14, 0, H + .01, 0, COL.ironL, { n: 10, l: L_METAL }); });
      piece('drums', 1, S => { for (const sg of [-1, 1]) { const x = sg * .92, z = .32; S.cyl(.28, 1.3, x, .82, z, iron, { n: 10, l: L_METAL, rough: .45 }); for (const y of [.3, .82, 1.34]) S.cyl(.295, .06, x, y, z, COL.brass, { n: 10, l: L_METAL }); S.cone(.28, .2, x, 1.57, z, COL.steel, { n: 10, l: L_METAL }); S.seg([x, 1.5, z], [sg * .6, H + .06, z - .1], .05, .05, COL.steel, { l: L_METAL, n: 5 }); } });
      piece('cog', 2, S => gear2(S, 0, H * .55, -.86, .36, .08, 8, COL.brass, 'z'));
    } else {
      piece('base', 0, S => { S.cyl(1.08, .26, 0, .13, 0, sdk, { n: 8, l: L_MASON }); S.cyl(.96, .3, 0, .41, 0, st, { n: 8, l: L_MASON }); });
      piece('drum', 1, S => { S.cyl(.84, H - .56, 0, .56 + (H - .56) / 2, 0, COL.brass, { n: 10, l: L_METAL, rough: .35 }); for (const y of [.62, H - .06]) S.cyl(.87, .07, 0, y, 0, COL.gold, { n: 10, l: L_METAL, rough: .3 }); });
      piece('gears', 2, S => { for (const sg of [-1, 1]) { gear2(S, sg * .9, H * .5, .08, .6, .09, 8, COL.gold, 'x'); } });
      piece('crown', 3, S => { S.cyl(.95, .12, 0, H + .02, 0, COL.gold, { n: 12, l: L_METAL, rough: .3 }); for (let k = 0; k < 8; k++) { const a = k / 8 * TAU; S.box(.2, .1, .18, Math.cos(a) * 1.0, H + .02, Math.sin(a) * 1.0, COL.gold, { l: L_METAL, rough: .3, r: [0, -a, 0] }); } });
      piece('steam', 4, S => { for (const sg of [-1, 1]) { S.cyl(.08, H + 1.0, sg * .32, (H + 1.0) / 2, -.9, CU2, { n: 6, l: L_METAL }); S.cone(.15, .22, sg * .32, H + 1.1, -.9, COL.gold, { n: 6, l: L_METAL }); } S.sph(.09, 0, .95, .86, [.6, 1.4, 2.4], { l: L_PLAIN, emis: 1, jit: 0, w: 6, h: 4 }); });
    }
    if (L === 0) piece('crates', 3, S => { S.box(.34, .3, .34, -.72, .25, .55, wd, { l: L_WOOD }); S.box(.36, .04, .36, -.72, .4, .55, iron, { l: L_METAL }); S.box(.28, .22, .28, -.7, .52, .55, w, { l: L_WOOD }); for (let i = 0; i < 5; i++) S.seg([.62 + i * .05, .1, -.62], [.5 + i * .05, .75, -.5], .015, .015, wl, { l: L_WOOD, n: 3 }); });
    mounts.gun = [0, T, 0]; mounts.top = T + [.75, .85, 1.05, 1.1, 1.15, 1.3][L]; mounts.lightAt = [0, T + .5, 0]; mounts.flame = null;
  },
  // 月刃祭壇: one crescent on a plain altar rises into a moon gate ringed by orbiting blades.
  glaive({ piece, level: L, mounts, st, sdk, sl }) {
    const glyph = (S, n, r, y, h) => { for (let k = 0; k < n; k++) { const a = (k + .5) / n * TAU; S.box(.12, h, .03, Math.cos(a) * r, y, Math.sin(a) * r, MOONC, { l: L_PLAIN, emis: .7, jit: 0, r: [0, -a + HPI, 0] }); } };
    let H, by, top;
    if (L === 0) {
      H = .68; by = H + .62; top = H + 1.15;
      piece('altar', 0, S => { S.box(1.2, .18, 1.05, 0, .09, 0, sdk, { l: L_MASON }); S.box(.8, .44, .68, 0, .4, 0, st, { l: L_MASON, jit: .05 }); S.box(.9, .06, .76, 0, .65, 0, sl, { l: L_MASON }); });
      piece('candles', 1, S => { for (const sg of [-1, 1]) { S.cyl(.05, .16, sg * .32, H + .08, .22, COL.bone, { n: 6, l: L_PLAIN }); S.sph(.04, sg * .32, H + .2, .22, [2.4, 1.6, .7], { l: L_PLAIN, emis: 1, jit: 0, w: 4, h: 3 }); } });
    } else if (L === 1) {
      H = .86; by = H + .75; top = H + 1.7;
      piece('plinth', 0, S => { S.cyl(1.05, .2, 0, .1, 0, sdk, { n: 8, l: L_MASON }); S.cyl(.86, .3, 0, .35, 0, st, { n: 8, l: L_MASON }); S.cyl(.76, .28, 0, .64, 0, sl, { n: 8, l: L_MASON }); S.cyl(.7, .08, 0, .82, 0, st, { n: 8, l: L_MASON }); });
      piece('glyphs', 1, S => glyph(S, 8, .77, .64, .18));
      piece('stele', 2, S => { S.box(.62, 1.35, .16, 0, H + .67, -.5, st, { l: L_MASON }); S.box(.7, .1, .22, 0, H + 1.38, -.5, sl, { l: L_MASON }); S.cyl(.2, .05, 0, H + 1.0, -.41, MOONC, { n: 10, l: L_PLAIN, emis: .8, jit: 0, r: [HPI, 0, 0] }); arc2(S, [0, H + 1.43, -.5], [1, 0, 0], [0, 1, 0], .3, .3, .15 * PI, .85 * PI, 6, taper(.045), SILV, { l: L_METAL }); });
    } else if (L === 2) {
      H = .8; by = H + 1.3; top = H + 2.2;
      piece('dais', 0, S => { S.cyl(1.08, .24, 0, .12, 0, sdk, { n: 10, l: L_MASON }); S.cyl(.96, H - .24, 0, .24 + (H - .24) / 2, 0, st, { n: 10, l: L_MASON }); S.cyl(.66, .06, 0, H + .03, 0, [.35, .38, .6], { n: 10, l: L_PLAIN, emis: .15, jit: 0 }); });
      piece('horns', 1, S => { for (const sg of [-1, 1]) { let prev = null; for (let i = 0; i <= 7; i++) { const t = i / 7, p = [sg * (.72 - .58 * t * t + .22 * Math.sin(PI * t)), H + 2.05 * t, 0]; if (prev) S.seg(prev, p, .14 - .11 * (t - 1 / 7), .14 - .11 * t, sl, { l: L_MASON, n: 5 }); prev = p; } } });
      piece('lamps', 2, S => { for (const sg of [-1, 1]) S.sph(.1, sg * .8, H + .42, 0, MOONC, { l: L_PLAIN, emis: .8, jit: 0, w: 6, h: 4 }); });
    } else if (L === 3) {
      H = .76; by = H + 1.25; top = H + 1.85;
      piece('dais', 0, S => { S.cyl(1.1, .24, 0, .12, 0, sdk, { n: 12, l: L_MASON }); S.cyl(1.0, H - .24, 0, .24 + (H - .24) / 2, 0, st, { n: 12, l: L_MASON }); ring2(S, .97, .05, 0, H, 0, SILV, { r: [HPI, 0, 0], seg: 20 }); });
      piece('stone', 1, S => { S.cyl(.26, .4, 0, H + .2, 0, sl, { n: 8, l: L_MASON, rt: .7 }); S.ico(.27, 0, H + .62, 0, MOONC, { l: L_PLAIN, emis: .9, jit: 0, d: 0 }); });
      piece('blades', 2, S => { for (let k = 0; k < 8; k++) { const a = (k + .5) / 8 * TAU, u = [Math.cos(a), 0, Math.sin(a)]; arc2(S, [u[0] * .5, H, u[2] * .5], u, [0, 1, 0], .45, .62, .05 * PI, .78 * PI, 6, taper(.06), SILV, { l: L_METAL, rough: .3 }); } });
    } else if (L === 4) {
      H = .86; by = H + 1.05; top = H + 2.45;
      piece('dais', 0, S => { S.cyl(1.12, .24, 0, .12, 0, sdk, { n: 12, l: L_MASON }); S.cyl(1.0, .52, 0, .5, 0, st, { n: 12, l: L_MASON }); S.cyl(1.04, .1, 0, H - .05, 0, [.2, .22, .34], { n: 12, l: L_METAL, rough: .3 }); });
      piece('glyphs', 1, S => glyph(S, 12, 1.01, .5, .26));
      piece('stone', 2, S => { S.cyl(.22, .3, 0, H + .15, 0, SILV, { n: 8, l: L_METAL, rt: .7 }); S.ico(.22, 0, H + .45, 0, MOONC, { l: L_PLAIN, emis: .9, jit: 0, d: 0 }); });
      piece('arch', 3, S => { arc2(S, [0, H, 0], [1, 0, 0], [0, 1, 0], .95, 1.65, 0, PI, 14, () => .075, SILV, { l: L_METAL, rough: .3, n: 6 }); for (const sg of [-1, 1]) { S.box(.3, .22, .3, sg * .95, H + .1, 0, sl, { l: L_MASON }); S.sph(.08, sg * .7, H + 1.2, 0, MOONC, { l: L_PLAIN, emis: .9, jit: 0, w: 6, h: 4 }); } });
      piece('crown', 4, S => { const y = H + 2.05; ring2(S, .36, .12, 0, y, 0, SILV, { r: [HPI, 0, 0], seg: 16 }); for (let k = 0; k < 6; k++) { const a = k / 6 * TAU, u = [Math.cos(a), 0, Math.sin(a)]; arc2(S, [u[0] * .2, y, u[2] * .2], u, [0, 1, 0], .16, .38, .1 * PI, .85 * PI, 4, taper(.035), SILV, { l: L_METAL }); } S.ico(.12, 0, y + .1, 0, MOONC, { l: L_PLAIN, emis: 1, jit: 0, d: 0 }); });
    } else {
      H = .9; by = H + 1.25; top = H + 3.05;
      piece('dais', 0, S => { S.cyl(1.14, .24, 0, .12, 0, sdk, { n: 12, l: L_MASON }); S.cyl(1.02, .3, 0, .39, 0, st, { n: 12, l: L_MASON }); S.cyl(.94, .3, 0, .69, 0, st, { n: 12, l: L_MASON }); S.cyl(.98, .06, 0, H - .03, 0, [.2, .22, .34], { n: 12, l: L_METAL, rough: .3 }); });
      piece('glyphs', 1, S => glyph(S, 10, .95, .69, .2));
      piece('gate', 2, S => {
        const c = [0, H + 1.25, 0];
        for (const u of [[1, 0, 0], [0, 0, 1]]) arc2(S, c, u, [0, 1, 0], .98, 1.25, -HPI, 1.5 * PI, 16, () => .085, mixC(SILV, MOONC, .35), { l: L_METAL, rough: .25, emis: .3, n: 4 });
        for (let k = 0; k < 6; k++) { const a = -HPI + (k + .5) / 6 * TAU; S.ico(.09, Math.cos(a) * .98, c[1] + Math.sin(a) * 1.25, .06, MOONC, { l: L_PLAIN, emis: 1, jit: 0, d: 0 }); }
        for (const sg of [-1, 1]) arc2(S, [sg * .2, H, 0], [sg, 0, 0], [0, 1, 0], .62, .75, 0, .55 * PI, 6, () => .06, SILV, { l: L_METAL });
        arc2(S, [0, H + 2.62, 0], [1, 0, 0], [0, 1, 0], .4, .32, .05 * PI, .95 * PI, 8, taper(.07), MOONC, { l: L_PLAIN, emis: .8, jit: 0 });
      });
      piece('stone', 3, S => { S.cyl(.18, .22, 0, H + .11, 0, SILV, { n: 8, l: L_METAL }); S.ico(.17, 0, H + .36, 0, MOONC, { l: L_PLAIN, emis: 1, jit: 0, d: 0 }); });
    }
    mounts.blade = [0, by, 0]; mounts.orbit = [0, 0, 0, 4, 6, 8][L]; mounts.top = top; mounts.lightAt = [0, by, 0]; mounts.flame = null;
  },
  // 地雷工兵營: a dug-out with crates becomes a fortified arsenal with warning lamps.
  sapper({ piece, level: L, mounts, w, wd, wl, st, sdk, sl, iron, rng }) {
    const tube = (S, x, y, z, r, len) => { S.cyl(r, len, x, y, z, iron, { n: 8, l: L_METAL, r: [.5, 0, 0], rough: .45 }); S.cyl(r * 1.25, .08, x, y + Math.cos(.5) * len * .45, z + Math.sin(.5) * len * .45, COL.ironL, { n: 8, l: L_METAL, r: [.5, 0, 0] }); return [x, y + Math.cos(.5) * len / 2, z + Math.sin(.5) * len / 2]; };
    const bags = (S, n, R, y) => { for (let i = 0; i < n; i++) { const a = PI * .12 + i / (n - 1) * PI * .76; S.sph(.17, Math.cos(a) * R, y, Math.sin(a) * R * .85 - .02, [.62, .55, .42], { sc: [1.3, .6, .9], l: L_CLOTH, w: 6, h: 4, r: [0, -a, 0] }); } };
    let mouth, top, lamps = null;
    if (L === 0) {
      piece('pit', 0, S => { S.cyl(1.0, .1, 0, .05, 0, COL.earthD, { n: 10, l: L_DIRT }); S.cyl(.5, .03, 0, .11, .05, COL.black, { n: 10, l: L_PLAIN, jit: 0 }); for (let k = 0; k < 9; k++) { const a = k / 9 * TAU; S.rock(.26, Math.cos(a) * .82, .14, Math.sin(a) * .78, mixC(COL.earth, COL.earthD, rng()), { l: L_DIRT, d: 0 }); } });
      piece('leanto', 1, S => { for (const sg of [-1, 1]) S.seg([sg * .62, .1, -.05], [sg * .62, .8, -.05], .045, .04, wd, { l: L_WOOD, n: 5 }); S.box(1.45, .06, .95, 0, .6, -.42, w, { l: L_WOOD, r: [.45, 0, 0] }); });
      piece('crates', 2, S => { S.box(.34, .32, .34, -.75, .26, .5, wd, { l: L_WOOD }); S.box(.26, .22, .26, -.58, .21, .78, w, { l: L_WOOD }); S.seg([.82, .1, -.25], [.95, .95, -.5], .025, .025, wd, { l: L_WOOD, n: 3 }); S.box(.16, .22, .03, .8, .18, -.22, iron, { l: L_METAL }); });
      piece('tube', 3, S => { S.box(.36, .2, .36, .3, .2, .25, wd, { l: L_WOOD }); mouth = tube(S, .3, .5, .3, .11, .45); });
      top = 1.1;
    } else if (L === 1) {
      const H = .8, y0 = .18;
      piece('bunker', 0, S => {
        S.box(1.8, y0, 1.5, 0, y0 / 2, 0, sdk, { l: L_MASON }); S.box(1.3, H, 1.0, 0, y0 + H / 2, -.2, w, { l: L_WOOD });
        for (const sg of [-1, 1]) for (const y of [.3, .55, .8]) S.cyl(.07, 1.04, sg * .67, y, -.2, wd, { n: 6, l: L_WOOD, r: [HPI, 0, 0] });
        S.box(.44, .6, .05, 0, y0 + .3, .31, COL.black, { l: L_PLAIN }); S.box(1.5, .1, 1.2, 0, y0 + H + .05, -.2, wd, { l: L_WOOD }); S.box(1.38, .08, 1.08, 0, y0 + H + .14, -.2, COL.moss, { l: L_DIRT });
      });
      piece('racks', 1, S => { for (const z of [-.5, .3]) S.box(.06, .95, .06, .98, .62, z, wd, { l: L_WOOD }); for (const y of [.35, .62, .89]) { S.box(.14, .03, .86, .98, y, -.1, w, { l: L_WOOD }); for (const z of [-.32, .1]) mineDisc(S, .98, y + .05, z, .8, y > .8); } });
      piece('tube', 2, S => { mouth = tube(S, .3, y0 + H + .4, -.3, .12, .55); });
      top = y0 + H + .9;
    } else if (L === 2) {
      const H = .95, y0 = .2;
      piece('shop', 0, S => {
        S.box(1.85, y0, 1.6, 0, y0 / 2, 0, sdk, { l: L_MASON }); S.box(1.4, .45, 1.0, .1, y0 + .225, -.3, st, { l: L_MASON }); S.box(1.36, H - .45, .96, .1, y0 + .45 + (H - .45) / 2, -.3, w, { l: L_WOOD });
        for (const sg of [-1, 1]) S.box(1.56, .08, .66, .1, y0 + H + .26, -.3 + sg * .25, COL.slate, { l: L_SLATE, r: [sg * .66, 0, 0] });
        S.box(.4, .5, .05, .1, y0 + .25, .21, COL.black, { l: L_PLAIN });
      });
      piece('bags', 1, S => bags(S, 9, 1.12, .3));
      piece('hoist', 2, S => { const x = -.88, z = .42; S.seg([x, .2, z], [x, 2.0, z], .06, .05, wd, { l: L_WOOD, n: 5 }); S.seg([x, 1.95, z], [-.28, 1.78, .78], .045, .04, wd, { l: L_WOOD, n: 4 }); S.seg([x, 1.2, z], [-.55, 1.8, .6], .03, .03, wd, { l: L_WOOD, n: 4 }); S.seg([-.28, 1.78, .78], [-.28, 1.05, .78], .012, .012, COL.rope, { n: 3 }); mineDisc(S, -.28, .98, .78, 1.1, true); S.box(.3, .28, .3, x, .34, z - .3, sdk, { l: L_MASON }); });
      piece('tubes', 3, S => { S.box(.62, .2, .4, .45, .3, .5, wd, { l: L_WOOD }); tube(S, .3, .6, .48, .11, .5); mouth = tube(S, .6, .6, .48, .11, .5); });
      top = 2.1;
    } else if (L === 3) {
      const H = 1.0, y0 = .2, ry = y0 + H + .1;
      piece('depot', 0, S => {
        S.box(1.9, y0, 1.7, 0, y0 / 2, 0, sdk, { l: L_MASON }); S.box(1.5, H, 1.0, 0, y0 + H / 2, -.3, st, { l: L_MASON, jit: .04 });
        S.box(.66, .74, .07, 0, y0 + .37, .22, iron, { l: L_METAL, rough: .5 }); for (const y of [.2, .5, .8]) S.box(.7, .05, .09, 0, y0 + y * .74, .23, COL.ironL, { l: L_METAL });
        S.box(1.62, .1, 1.12, 0, ry - .05, -.3, iron, { l: L_METAL, rough: .5 }); S.box(1.66, .08, .08, 0, ry, .25, COL.ironL, { l: L_METAL });
      });
      piece('rails', 1, S => { for (let i = 0; i < 7; i++) S.box(.09, .04, .5, -1.0 + i * .33, y0 + .02, .62, wd, { l: L_WOOD }); for (const z of [.48, .76]) S.box(2.15, .05, .05, 0, y0 + .065, z, COL.steel, { l: L_METAL, rough: .35 }); });
      piece('cart', 2, S => { const x = .5, z = .62, y = y0 + .1; for (const a of [-1, 1]) for (const b of [-1, 1]) S.cyl(.075, .04, x + a * .17, y + .02, z + b * .14, iron, { n: 8, l: L_METAL, r: [HPI, 0, 0] }); S.box(.5, .26, .36, x, y + .2, z, COL.ironL, { l: L_METAL, rough: .45 }); for (const dx of [-.12, .12]) mineDisc(S, x + dx, y + .34, z, .9, false); });
      piece('tubes', 3, S => { tube(S, -.35, ry + .26, -.42, .13, .55); mouth = tube(S, .35, ry + .26, -.42, .13, .55); });
      top = ry + .8;
    } else if (L === 4) {
      const H = .9, y0 = .2, ry = y0 + H + .1, dx = .48, dz = -.12;
      piece('depot', 0, S => {
        S.box(1.9, y0, 1.7, 0, y0 / 2, 0, sdk, { l: L_MASON }); S.box(1.0, H, 1.0, -.42, y0 + H / 2, -.25, st, { l: L_MASON, jit: .04 }); S.box(.5, .6, .06, -.42, y0 + .3, .27, iron, { l: L_METAL });
        S.box(1.1, .1, 1.1, -.42, ry - .05, -.25, iron, { l: L_METAL, rough: .5 });
      });
      piece('derrick', 1, S => {
        for (const a of [-1, 1]) for (const b of [-1, 1]) S.seg([dx + a * .4, y0, dz + b * .4], [dx + a * .12, 2.75, dz + b * .12], .045, .035, COL.ironL, { l: L_METAL, n: 4 });
        for (const y of [.95, 1.75]) { const h = lerp(.4, .12, (y - y0) / (2.75 - y0)); for (const sg of [-1, 1]) { S.box(h * 2, .05, .05, dx, y, dz + sg * h, iron, { l: L_METAL }); S.box(.05, .05, h * 2, dx + sg * h, y, dz, iron, { l: L_METAL }); } }
        gear2(S, dx, 2.78, dz, .22, .07, 8, COL.brass, 'x');
      });
      piece('drill', 2, S => { S.cyl(.06, 1.3, dx, 1.85, dz, COL.steel, { n: 6, l: L_METAL }); S.cyl(.3, .65, dx, .98, dz, COL.steel, { n: 10, l: L_METAL, rt: 0, r: [PI, 0, 0], rough: .3 }); for (let i = 0; i < 7; i++) { const t = i / 7, a = t * TAU * 1.6, rr0 = .3 * (1 - t * .85); S.box(.07, .05, .14, dx + Math.cos(a) * rr0, 1.26 - t * .6, dz + Math.sin(a) * rr0, COL.brass, { l: L_METAL, r: [0, -a, .4] }); } S.cyl(.34, .12, dx, 1.36, dz, iron, { n: 10, l: L_METAL }); });
      piece('spoil', 3, S => { for (let k = 0; k < 5; k++) S.rock(.2, .95 + (k % 2) * .12 - .2, .22, .5 + (k % 3) * .14, mixC(COL.earth, COL.earthD, rng()), { l: L_DIRT, d: 0 }); });
      piece('tube', 4, S => { mouth = tube(S, -.42, ry + .26, -.35, .13, .55); });
      top = 3.0;
    } else {
      const y0 = .22, ry = y0 + 1.15;
      piece('base', 0, S => { S.box(1.95, y0, 1.75, 0, y0 / 2, 0, sdk, { l: L_MASON }); S.box(1.65, .55, 1.25, 0, y0 + .275, -.18, st, { l: L_MASON, jit: .04 }); });
      piece('armour', 1, S => { S.box(1.38, .6, 1.0, 0, y0 + .85, -.18, iron, { l: L_METAL, rough: .5 }); for (const sg of [-1, 1]) { S.box(1.45, .65, .1, 0, y0 + .82, -.18 + sg * .55, iron, { l: L_METAL, rough: .45, r: [sg * -.35, 0, 0] }); S.box(.1, .65, 1.05, sg * .74, y0 + .82, -.18, COL.ironL, { l: L_METAL, rough: .45, r: [0, 0, sg * .35] }); } S.box(1.2, .14, .85, 0, ry, -.18, iron, { l: L_METAL }); });
      piece('stripes', 2, S => { for (let i = 0; i < 8; i++) S.box(.2, .16, .04, -.7 + i * .2, y0 + .4, .48, i & 1 ? COL.black : HAZY, { l: L_PLAIN }); S.box(.46, .3, .05, 0, y0 + .2, .48, COL.black, { l: L_PLAIN }); });
      lamps = [[-.86, 1.45, .62], [.86, 1.45, .62], [-.86, 1.45, -.78], [.86, 1.45, -.78]];
      piece('lamps', 3, S => { for (const [x, y, z] of lamps) { S.seg([x, .1, z], [x, y - .1, z], .045, .04, iron, { l: L_METAL, n: 5 }); S.sph(.11, x, y, z, REDL, { l: L_PLAIN, emis: 1, jit: 0, w: 6, h: 4 }); for (let k = 0; k < 3; k++) { const a = k / 3 * TAU; S.box(.02, .26, .02, x + Math.cos(a) * .12, y, z + Math.sin(a) * .12, iron, { l: L_METAL }); } S.cone(.14, .1, x, y + .16, z, iron, { n: 6, l: L_METAL }); } });
      piece('stack', 4, S => { let i = 0; for (const [n, y] of [[3, .3], [2, .38], [1, .46]]) for (let j = 0; j < n; j++) mineDisc(S, (j - (n - 1) / 2) * .26, y, .78, 1, i++ === 5); });
      piece('tubes', 5, S => { tube(S, -.34, ry + .32, -.3, .17, .66); mouth = tube(S, .34, ry + .32, -.3, .17, .66); });
      top = ry + 1.0;
    }
    mounts.tube = mouth; mounts.lamps = lamps; mounts.top = top; mounts.lightAt = [0, top * .5, .6]; mounts.flame = null;
  },
  // 隕星觀星台: a small telescope on a stand grows into a grand observatory around a glowing meteor core.
  meteor({ piece, level: L, mounts, w, wd, wl, st, sdk, sl, iron }) {
    const win = (S, n, r, y, col) => { for (let k = 0; k < n; k++) { const a = k / n * TAU + .4; S.box(.16, .3, .06, Math.cos(a) * r, y, Math.sin(a) * r, col, { l: L_PLAIN, emis: .5, r: [0, -a + HPI, 0] }); } };
    let sy, sL, top, rings = null, H;
    if (L === 0) {
      sy = 1.08; sL = .8; top = 2.0;
      piece('slab', 0, S => { S.cyl(.95, .2, 0, .1, 0, sdk, { n: 8, l: L_MASON }); S.box(.42, .3, .3, .55, .35, -.5, wd, { l: L_WOOD }); S.box(.46, .05, .34, .55, .52, -.5, iron, { l: L_METAL }); });
      piece('stand', 1, S => { for (let k = 0; k < 3; k++) { const a = k / 3 * TAU + .3; S.seg([Math.cos(a) * .5, .2, Math.sin(a) * .5], [Math.cos(a) * .08, .92, Math.sin(a) * .08], .04, .03, w, { l: L_WOOD, n: 4 }); } S.cyl(.12, .1, 0, .93, 0, COL.brass, { n: 8, l: L_METAL }); });
      piece('desk', 2, S => { S.box(.5, .05, .36, -.58, .62, .38, w, { l: L_WOOD }); for (const a of [-1, 1]) S.box(.05, .42, .05, -.58 + a * .2, .41, .38, wd, { l: L_WOOD }); S.box(.4, .01, .28, -.58, .655, .38, [.85, .8, .62], { l: L_CLOTH }); });
    } else if (L === 1) {
      H = 1.0; sy = H + .45; sL = .95; top = H + 1.45;
      piece('hut', 0, S => { S.cyl(1.0, .2, 0, .1, 0, sdk, { n: 10, l: L_MASON }); S.cyl(.8, H - .2, 0, .2 + (H - .2) / 2, 0, st, { n: 10, l: L_MASON }); S.box(.34, .55, .06, 0, .48, .79, COL.black, { l: L_PLAIN }); win(S, 2, .8, .65, [.9, .7, .35]); });
      piece('dome', 1, S => { S.sph(.82, 0, H, 0, COL.slate, { sc: [1, .72, 1], w: 10, h: 6, l: L_SLATE, rough: .9 }); S.box(.18, .08, 1.2, 0, H + .5, .1, COL.black, { l: L_PLAIN, r: [-.3, 0, 0] }); });
    } else if (L === 2) {
      H = 1.6; sy = H + .48; sL = 1.1; top = H + 1.5;
      piece('tower', 0, S => { S.cyl(1.02, .24, 0, .12, 0, sdk, { n: 10, l: L_MASON }); S.cyl(.8, H - .24, 0, .24 + (H - .24) / 2, 0, st, { n: 10, l: L_MASON }); S.cyl(.84, .08, 0, H - .04, 0, COL.brass, { n: 10, l: L_METAL }); win(S, 3, .8, H * .6, [.9, .7, .35]); });
      piece('dome', 1, S => { S.sph(.8, 0, H, 0, CU2, { sc: [1, .8, 1], w: 10, h: 6, l: L_METAL, rough: .45 }); S.box(.2, .1, 1.3, 0, H + .55, .1, COL.black, { l: L_PLAIN, r: [-.3, 0, 0] }); });
      piece('orrery', 2, S => { const x = -.88, z = .62, y = 1.35; S.cyl(.18, .2, x, .1, z, sdk, { n: 8, l: L_MASON }); S.cyl(.05, y - .2, x, .2 + (y - .2) / 2, z, COL.brass, { n: 6, l: L_METAL }); S.sph(.11, x, y, z, [2.4, 1.6, .6], { l: L_PLAIN, emis: 1, jit: 0, w: 6, h: 4 }); ring2(S, .26, .05, x, y, z, COL.brass, { r: [HPI + .3, 0, 0], seg: 14 }); ring2(S, .36, .04, x, y, z, COL.brass, { r: [HPI - .25, .4, 0], seg: 16 }); S.sph(.05, x + .26, y + .08, z, [.6, 1, 2], { l: L_PLAIN, emis: .6, jit: 0, w: 5, h: 3 }); S.sph(.06, x - .2, y - .1, z + .28, [1.6, .7, .4], { l: L_PLAIN, emis: .6, jit: 0, w: 5, h: 3 }); });
    } else if (L === 3) {
      H = 2.0; sy = H + .45; sL = 1.3; top = H + 1.6;
      piece('tower', 0, S => { S.cyl(1.06, .26, 0, .13, 0, sdk, { n: 10, l: L_MASON }); S.cyl(.82, H - .26, 0, .26 + (H - .26) / 2, 0, st, { n: 10, l: L_MASON }); win(S, 3, .82, H * .55, [.9, .7, .35]); for (let k = 0; k < 3; k++) { const a = k / 3 * TAU + 1.45; S.box(.24, H * .75, .42, Math.cos(a) * .9, H * .375, Math.sin(a) * .9, sl, { l: L_MASON, r: [0, -a, 0] }); } });
      piece('deck', 1, S => { S.cyl(.98, .14, 0, H + .07, 0, sl, { n: 12, l: L_MASON }); ring2(S, .9, .035, 0, H + .36, 0, COL.brass, { r: [HPI, 0, 0], seg: 20 }); for (let k = 0; k < 8; k++) { const a = k / 8 * TAU; S.box(.04, .26, .04, Math.cos(a) * .9, H + .25, Math.sin(a) * .9, COL.brass, { l: L_METAL }); } S.cyl(.22, .3, 0, H + .29, 0, iron, { n: 8, l: L_METAL }); });
    } else if (L === 4) {
      H = 2.3; sy = H + .45; sL = 1.35; top = H + 1.65; rings = { at: [0, H + .45, 0], r: [1.05, 1.22], tilt: [.45, -.55], col: [.7, 1.1, 2.2] };
      piece('tower', 0, S => { S.cyl(1.06, .26, 0, .13, 0, sdk, { n: 10, l: L_MASON }); S.cyl(.8, H - .26, 0, .26 + (H - .26) / 2, 0, st, { n: 10, l: L_MASON, rt: .88 }); win(S, 4, .76, H * .62, [.6, .9, 2.0]); win(S, 4, .8, H * .3, [.6, .9, 2.0]); for (let k = 0; k < 4; k++) { const a = k * HPI + PI / 4; S.box(.16, H * .9, .3, Math.cos(a) * .82, H * .45, Math.sin(a) * .82, sl, { l: L_MASON, r: [0, -a, 0] }); } });
      piece('deck', 1, S => { S.cyl(.92, .14, 0, H + .07, 0, sl, { n: 12, l: L_MASON }); S.cyl(.94, .05, 0, H + .16, 0, COL.gold, { n: 12, l: L_METAL, rough: .3 }); S.cyl(.22, .3, 0, H + .29, 0, COL.brass, { n: 8, l: L_METAL }); });
    } else {
      H = 2.2; sy = H + 1.32; sL = 1.55; top = H + 2.55; rings = { at: [0, H + .55, 0], r: [1.0, 1.16], tilt: [.5, -.4], col: [2.2, 1.6, .7] };
      piece('base', 0, S => { S.cyl(1.15, .28, 0, .14, 0, sdk, { n: 12, l: L_MASON }); S.cyl(.98, .3, 0, .43, 0, st, { n: 12, l: L_MASON }); });
      piece('tower', 1, S => { S.cyl(.78, H - .58, 0, .58 + (H - .58) / 2, 0, st, { n: 12, l: L_MASON, rt: .9 }); win(S, 4, .74, H * .6, [2.2, 1.3, .5]); for (let k = 0; k < 3; k++) { const a = k / 3 * TAU + .5; S.box(.14, H - .4, .22, Math.cos(a) * .8, .4 + (H - .4) / 2, Math.sin(a) * .8, COL.brass, { l: L_METAL, r: [0, -a, 0] }); } });
      piece('core', 2, S => {
        S.cyl(.92, .14, 0, H + .07, 0, sl, { n: 12, l: L_MASON }); S.cyl(.95, .05, 0, H + .16, 0, COL.gold, { n: 12, l: L_METAL, rough: .3 });
        for (let k = 0; k < 4; k++) { const a = k * HPI + PI / 4, u = [Math.cos(a), 0, Math.sin(a)]; arc2(S, [u[0] * .32, H + .14, u[2] * .32], u, [0, 1, 0], .42, 1.0, 0, HPI, 7, () => .05, COL.brass, { l: L_METAL, rough: .35 }); }
        S.ico(.34, 0, H + .58, 0, [2.6, 1.15, .35], { l: L_PLAIN, emis: 1, jit: .06, d: 1 }); ring2(S, .38, .14, 0, H + 1.16, 0, COL.gold, { r: [HPI, 0, 0], seg: 16 }); S.cyl(.24, .12, 0, H + 1.2, 0, COL.brass, { n: 8, l: L_METAL });
      });
    }
    mounts.scope = [0, sy, 0]; mounts.scopeL = sL; mounts.rings = rings; mounts.top = top; mounts.lightAt = [0, L === 5 ? H + .58 : sy, 0]; mounts.flame = null;
  },
  // 煉金工坊: one flask over a burner becomes a brass-and-glass refinery venting coloured vapours.
  alchemy({ piece, level: L, mounts, w, wd, wl, st, sdk, sl, iron }) {
    const tripod = (S, x, z) => { for (let k = 0; k < 3; k++) { const a = k / 3 * TAU; S.seg([x + Math.cos(a) * .32, .16, z + Math.sin(a) * .32], [x + Math.cos(a) * .14, .62, z + Math.sin(a) * .14], .03, .03, iron, { l: L_METAL, n: 4 }); } S.cyl(.2, .05, x, .63, z, iron, { n: 8, l: L_METAL }); S.cyl(.12, .1, x, .22, z, iron, { n: 8, l: L_METAL, rt: 1.4 }); };
    const house = (S, x, z, W, D, H, wall, roof) => {
      S.box(W, H, D, x, .16 + H / 2, z, wall, { l: wall === w ? L_WOOD : L_MASON }); S.box(.24, .24, .04, x + W * .2, .16 + H * .6, z + D / 2 + .01, [.5, 1.2, .4], { l: L_PLAIN, emis: .6 });
      if (roof) for (const sg of [-1, 1]) S.box(W + .2, .08, D * .68, x, .16 + H + D * .26, z + sg * D * .26, roof, { l: roof === COL.slate ? L_SLATE : L_METAL, r: [sg * .62, 0, 0] });
    };
    const column = (S, x, z, h, liq, r = .22) => {
      S.cyl(r + .12, .22, x, .27, z, COL.brass, { n: 8, l: L_METAL }); S.cyl(r, h, x, .38 + h / 2, z, liq, { n: 8, l: L_PLAIN, emis: .9, jit: 0 });
      for (let k = 0; k < 4; k++) { const a = k * HPI + PI / 4; S.box(.04, h, .04, x + Math.cos(a) * (r + .05), .38 + h / 2, z + Math.sin(a) * (r + .05), COL.brass, { l: L_METAL }); }
      for (const t of [.33, .67]) S.cyl(r + .04, .05, x, .38 + h * t, z, COL.brass, { n: 8, l: L_METAL });
      S.cyl(r + .08, .12, x, .44 + h, z, COL.brass, { n: 8, l: L_METAL }); S.cone(r * .7, .3, x, .65 + h, z, COL.brass, { n: 8, l: L_METAL });
      return [x, .82 + h, z];
    };
    let fl, chim, top, vap = null;
    if (L === 0) {
      fl = [0, .66, .15];
      piece('slab', 0, S => { S.box(1.5, .16, 1.3, 0, .08, 0, sdk, { l: L_MASON }); });
      piece('awning', 1, S => { for (const sg of [-1, 1]) S.seg([sg * .6, .16, -.55], [sg * .6, 1.35, -.55], .04, .035, wd, { l: L_WOOD, n: 4 }); S.box(1.35, .04, .75, 0, 1.22, -.28, COL.clothR, { l: L_CLOTH, r: [-.32, 0, 0] }); });
      piece('jars', 2, S => { S.box(.4, .28, .3, -.55, .3, -.3, wd, { l: L_WOOD }); for (const [x, c] of [[-.66, [.4, 1.2, .5]], [-.54, [1.2, .5, 1.4]], [-.43, [1.5, 1.1, .3]]]) S.cyl(.05, .14, x, .51, -.3, c, { n: 6, l: L_PLAIN, emis: .5, jit: 0 }); S.sph(.16, .55, .3, -.35, [.62, .55, .42], { sc: [1, 1.3, 1], l: L_CLOTH, w: 6, h: 4 }); });
      piece('burner', 3, S => tripod(S, fl[0], fl[2]));
      chim = [fl[0], 1.4, fl[2]]; top = 1.5;
    } else if (L === 1) {
      fl = [.55, .66, .45];
      piece('slab', 0, S => { S.box(1.7, .16, 1.5, 0, .08, 0, sdk, { l: L_MASON }); });
      piece('bench', 1, S => { S.box(1.5, .08, .5, -.05, .72, -.42, w, { l: L_WOOD }); for (const a of [-1, 1]) for (const b of [-1, 1]) S.box(.06, .56, .06, -.05 + a * .68, .44, -.42 + b * .2, wd, { l: L_WOOD }); for (const a of [-1, 1]) S.box(.07, 1.5, .07, -.05 + a * .7, .9, -.66, wd, { l: L_WOOD }); S.box(1.5, .05, .22, -.05, 1.28, -.6, w, { l: L_WOOD }); S.box(1.6, .05, .5, -.05, 1.66, -.5, wd, { l: L_WOOD, r: [-.25, 0, 0] }); });
      piece('retorts', 2, S => { for (const [x, c] of [[-.5, [.5, 1.3, .5]], [-.05, [1.3, .5, 1.2]]]) { S.sph(.14, x, .9, -.42, c, { l: L_PLAIN, emis: .5, jit: 0, w: 8, h: 6 }); S.seg([x + .08, .98, -.42], [x + .36, 1.02, -.3], .035, .02, c, { emis: .4, jit: 0, n: 4 }); } for (const [x, c] of [[-.6, [1.5, 1.1, .3]], [-.35, [.5, .9, 1.6]], [-.1, [.4, 1.2, .5]], [.2, [1.2, .4, .4]]]) S.cyl(.05, .16, x, 1.39, -.6, c, { n: 6, l: L_PLAIN, emis: .5, jit: 0 }); });
      piece('pipe', 3, S => { S.cyl(.08, 1.3, -.72, 1.1, -.78, iron, { n: 6, l: L_METAL }); S.cyl(.12, .1, -.72, 1.78, -.78, iron, { n: 6, l: L_METAL }); });
      piece('burner', 4, S => tripod(S, fl[0], fl[2]));
      chim = [-.72, 1.85, -.78]; top = 2.0;
    } else {
      fl = [-.42, .66, .58];
      const W = [1.15, 1.2, 1.2, 1.0][L - 2], HH = [.95, 1.05, 1.1, 1.2][L - 2], hx = [-.3, -.3, -.32, -.42][L - 2], D = .9, hz = -.35;
      piece('slab', 0, S => { S.box(1.9, .16, 1.75, 0, .08, 0, sdk, { l: L_MASON }); });
      piece('house', 1, S => { house(S, hx, hz, W, D, HH, st, L === 5 ? null : COL.slate); if (L === 5) { S.sph(.62, hx, .16 + HH, hz, COL.brass, { sc: [1, .7, 1], w: 10, h: 6, l: L_METAL, rough: .35 }); for (const y of [.18, .16 + HH]) S.box(W + .06, .07, D + .06, hx, y, hz, COL.brass, { l: L_METAL }); } });
      piece('burner', 2, S => tripod(S, fl[0], fl[2]));
      const cx = hx - W / 2 + .2, cz = hz - .25;
      if (L === 2) {
        piece('chimney', 3, S => { S.box(.3, .9, .3, cx, .16 + HH + .45, cz, st, { l: L_MASON }); S.box(.34, .08, .34, cx, .16 + HH + .92, cz, sdk, { l: L_MASON }); }); chim = [cx, .16 + HH + 1.0, cz];
        piece('still', 4, S => { const x = .72, z = -.42; S.cyl(.3, .2, x, .26, z, sdk, { n: 8, l: L_MASON }); S.sph(.36, x, .66, z, CU2, { sc: [1, .85, 1], w: 10, h: 6, l: L_METAL, rough: .4 }); S.cyl(.12, .22, x, 1.02, z, CU2, { n: 8, l: L_METAL }); S.sph(.16, x, 1.18, z, CU2, { w: 8, h: 5, l: L_METAL, rough: .4 }); S.seg([x, 1.3, z], [.85, 1.3, .2], .045, .035, CU2, { l: L_METAL, n: 5 }); S.seg([.85, 1.3, .2], [.85, .95, .38], .035, .035, CU2, { l: L_METAL, n: 5 }); });
        piece('coil', 5, S => { const x = .85, z = .45; S.cyl(.24, .5, x, .41, z, wd, { n: 10, l: L_WOOD }); for (const y of [.3, .55]) S.cyl(.25, .04, x, y, z, iron, { n: 10, l: L_METAL }); for (let i = 0; i < 3; i++) ring2(S, .16, .18, x, .74 + i * .09, z, CU2, { r: [HPI, 0, 0], seg: 12 }); });
        top = 2.3;
      } else if (L === 3) {
        piece('chimney', 3, S => { S.box(.36, 2.2, .36, cx, 1.26, cz, mixC(st, COL.clothR, .35), { l: L_MASON }); S.box(.42, .1, .42, cx, 2.38, cz, sdk, { l: L_MASON }); for (const y of [.9, 1.6]) S.box(.4, .06, .4, cx, y, cz, sdk, { l: L_MASON }); }); chim = [cx, 2.48, cz];
        piece('tanks', 4, S => { for (const z of [-.58, .08]) { const x = .78; S.cyl(.28, 1.3, x, .81, z, CU2, { n: 10, l: L_METAL, rough: .4 }); S.sph(.28, x, 1.46, z, CU2, { sc: [1, .55, 1], w: 10, h: 5, l: L_METAL, rough: .4 }); for (const y of [.35, .8, 1.25]) S.cyl(.29, .05, x, y, z, iron, { n: 10, l: L_METAL }); } S.seg([.78, 1.58, -.58], [.78, 1.58, .08], .045, .045, CU2, { l: L_METAL, n: 5 }); S.seg([.78, 1.58, -.25], [.2, 1.3, -.25], .045, .045, CU2, { l: L_METAL, n: 5 }); S.seg([.78, .5, .08], [.1, .5, .45], .04, .04, CU2, { l: L_METAL, n: 5 }); });
        top = 2.6;
      } else if (L === 4) {
        piece('chimney', 3, S => { S.box(.36, 2.2, .36, cx, 1.26, cz, mixC(st, COL.clothR, .35), { l: L_MASON }); S.box(.42, .1, .42, cx, 2.38, cz, sdk, { l: L_MASON }); }); chim = [cx, 2.48, cz];
        piece('column', 4, S => { const t = column(S, .72, -.3, 1.75, [.45, 2.1, .5], .26); vap = [[...t, .5, 2.2, .5]]; S.seg([.45, 1.6, -.3], [hx + W / 2, 1.0, -.3], .05, .05, COL.brass, { l: L_METAL, n: 5 }); S.cyl(.2, .5, .9, .41, .45, CU2, { n: 10, l: L_METAL }); S.seg([.9, .66, .45], [.8, .5, -.05], .04, .04, CU2, { l: L_METAL, n: 4 }); });
        top = 2.9;
      } else {
        piece('chimney', 3, S => { S.cyl(.14, 2.6, cx, 1.46, cz, COL.brass, { n: 8, l: L_METAL, rough: .35 }); for (const y of [1.0, 1.8]) S.cyl(.17, .06, cx, y, cz, COL.gold, { n: 8, l: L_METAL }); S.cone(.26, .3, cx, 2.9, cz, COL.gold, { n: 8, l: L_METAL }); }); chim = [cx, 2.95, cz];
        piece('columns', 4, S => {
          vap = [];
          for (const [x, z, h, c] of [[.8, -.52, 1.95, [.45, 2.1, .5]], [.98, .28, 1.4, [1.5, .5, 2.2]], [.22, -.98, 1.6, [2.3, 1.5, .35]]]) { const t = column(S, x, z, h, c, .2); vap.push([...t, ...c]); }
          S.seg([.8, 2.25, -.52], [.98, 1.7, .28], .04, .04, COL.brass, { l: L_METAL, n: 4 }); S.seg([.8, 2.0, -.52], [.22, 2.0, -.98], .04, .04, COL.brass, { l: L_METAL, n: 4 }); S.seg([.98, .9, .28], [fl[0] + .2, .66, fl[2]], .04, .04, COL.brass, { l: L_METAL, n: 4 });
        });
        top = 3.1;
      }
    }
    mounts.flask = fl; mounts.flaskS = [.26, .3, .32, .34, .36, .4][L]; mounts.chimney = chim; mounts.vapours = vap; mounts.top = top; mounts.flame = [fl[0], .32, fl[2]]; mounts.flameSize = .2;
  },
};

// ---- Meshes made when a build finishes ----
let _glaiveGeo = null, _mineGeo = null, _meteorGeo = null, _orbGeo = null; const _glvGeo = [];
function glaiveGeo() {
  if (_glaiveGeo) return _glaiveGeo; const S = new Soup();
  for (let k = 0; k < 4; k++) { const a = k * HPI; for (let j = 0; j < 4; j++) { const t = j / 4, r = .12 + t * .38, b = a + t * .9; S.box(.16 - t * .1, .03, .1, Math.cos(b) * r, 0, Math.sin(b) * r, [1, 1, 1], { l: L_PLAIN, r: [0, -b, 0], jit: 0 }); } }
  S.cyl(.1, .06, 0, 0, 0, [1, 1, 1], { n: 8, l: L_PLAIN, jit: 0 }); return (_glaiveGeo = S.build());
}
// The spinning blade for each level: one crescent, a bigger one, a pair, three, four in a ring, six in a ring.
function glaiveGeoL(L) {
  if (_glvGeo[L]) return _glvGeo[L]; const S = new Soup(), n = [1, 1, 2, 3, 4, 6][L], R = [.4, .5, .46, .46, .48, .52][L];
  for (let j = 0; j < n; j++) {
    const a0 = j / n * TAU, sweep = n === 1 ? 1.45 * PI : Math.min(1.5, TAU / n * .9), m = n === 1 ? 12 : 7;
    for (let i = 0; i < m; i++) {
      const t = (i + .5) / m, b = a0 + t * sweep, r = n === 1 ? R : lerp(.12, R, t), wd = n === 1 ? .03 + .14 * Math.sin(PI * t) * R / .4 : (.17 - t * .12) * R / .4;
      S.box(wd, .03, R * sweep / m * 1.15, Math.cos(b) * r, 0, Math.sin(b) * r, [1, 1, 1], { l: L_PLAIN, r: [0, -b, 0], jit: 0 });
    }
  }
  S.cyl(.1, .06, 0, 0, 0, [1, 1, 1], { n: 8, l: L_PLAIN, jit: 0 });
  if (L >= 4) { const o = { s: [R * .62, R * .62, R * .62], p: [0, 0, 0], c: [1, 1, 1], l: L_PLAIN, jit: 0, r: [HPI, 0, 0] }; S.add(gTorus(16, .07, 3), o); }
  return (_glvGeo[L] = S.build());
}
function orbGeo() { if (_orbGeo) return _orbGeo; const S = new Soup(); for (let i = 0; i < 6; i++) { const t = (i + .5) / 6, b = t * 1.4 * PI; S.box(.02 + .06 * Math.sin(PI * t), .025, .07, Math.cos(b) * .16, 0, Math.sin(b) * .16, [1, 1, 1], { l: L_PLAIN, r: [0, -b, 0], jit: 0 }); } return (_orbGeo = S.build()); }
function mineGeo() {
  if (_mineGeo) return _mineGeo; const S = new Soup();
  S.cyl(.26, .08, 0, .04, 0, COL.stoneD, { n: 8, l: L_MASON }); S.cyl(.18, .05, 0, .1, 0, COL.iron, { n: 8, l: L_METAL });
  for (let k = 0; k < 6; k++) { const a = k / 6 * TAU; S.cone(.04, .12, Math.cos(a) * .2, .14, Math.sin(a) * .2, COL.ironL, { n: 4, l: L_METAL }); }
  S.box(.14, .02, .04, 0, .13, 0, [1.6, .4, .2], { l: L_PLAIN, emis: 1, jit: 0 }); S.box(.04, .02, .14, 0, .13, 0, [1.6, .4, .2], { l: L_PLAIN, emis: 1, jit: 0 });
  return (_mineGeo = S.build());
}
function meteorGeo() { if (_meteorGeo) return _meteorGeo; const S = new Soup(); S.ico(.5, 0, 0, 0, [1, 1, 1], { d: 1, jit: .08 }); return (_meteorGeo = S.build()); }
const MAKE2 = {
  // The crossbow itself changes every level: crank, magazine, twin bows and gear, armoured belt feed, rotary barrels, brass clockwork.
  repeater() {
    const L = this.lvl, k = [1, 1.1, 1.2, 1.32, 1.45, 1.6][L], S = new Soup();
    const armC = L >= 5 ? COL.gold : L >= 3 ? COL.ironL : COL.woodD, armL = L >= 3 ? L_METAL : L_WOOD, brassy = L >= 5;
    const bow = (y, s) => { for (const sg of [-1, 1]) { S.seg([0, y, .5 * k], [sg * .5 * k * s, y, .38 * k], .045, .035, armC, { l: armL, n: 4 }); S.seg([sg * .5 * k * s, y, .38 * k], [sg * .66 * k * s, y, .12 * k], .035, .025, armC, { l: armL, n: 4 }); S.seg([sg * .66 * k * s, y + .01, .12 * k], [0, y + .04, -.15], .01, .01, COL.black, { n: 3 }); } };
    const crank = () => { S.seg([.09 * k, .3, -.28 * k], [.26, .3, -.28 * k], .025, .025, COL.iron, { l: L_METAL, n: 4 }); S.seg([.26, .3, -.28 * k], [.26, .14, -.22 * k], .022, .022, COL.iron, { l: L_METAL, n: 4 }); S.sph(.045, .26, .13, -.22 * k, COL.woodL, { l: L_WOOD, w: 5, h: 3 }); };
    S.cyl(.42, .12, 0, .06, 0, L >= 3 ? COL.iron : COL.woodD, { n: 8, l: L >= 3 ? L_METAL : L_WOOD });
    S.box(.18 * k, .14, .9 * k, 0, .3, .1, brassy ? COL.brass : COL.wood, { l: brassy ? L_METAL : L_WOOD });
    if (L <= 2) S.box(.08, .06, .5 * k, 0, .38, .45 * k, COL.steel, { l: L_METAL });
    if (L === 0) { bow(.32, 1); crank(); }
    else if (L === 1) { bow(.32, 1.05); crank(); S.box(.15 * k, .3, .34 * k, 0, .55, .12, COL.woodL, { l: L_WOOD }); S.box(.17 * k, .05, .36 * k, 0, .5, .12, COL.iron, { l: L_METAL }); }
    else if (L === 2) { bow(.32, 1.05); bow(.6, .95); S.box(.06, .32, .06, 0, .46, .5 * k, COL.woodD, { l: L_WOOD }); S.box(.15 * k, .22, .3 * k, 0, .76, .08, COL.woodL, { l: L_WOOD }); gear2(S, .14 * k, .4, -.22, .2, .05, 8, COL.brass, 'x'); }
    else if (L === 3) {
      S.box(.46 * k, .34, .68 * k, 0, .5, .02, COL.iron, { l: L_METAL, rough: .45 }); S.box(.2, .05, .04, 0, .56, .36 * k, COL.black, { l: L_PLAIN }); S.box(.1, .08, .3 * k, 0, .4, .55 * k, COL.steel, { l: L_METAL });
      bow(.3, 1.1); bow(.72, 1.0); S.box(.07, .44, .07, 0, .51, .5 * k, COL.iron, { l: L_METAL });
      S.cyl(.15, .26, -.36 * k, .2, -.12, COL.ironL, { n: 8, l: L_METAL }); for (let i = 0; i < 6; i++) { const t = i / 5; S.box(.08, .05, .1, lerp(-.36 * k, -.22 * k, t), lerp(.36, .58, t) + Math.sin(PI * t) * .1, lerp(-.12, .02, t), COL.brass, { l: L_METAL }); }
    } else {
      const bc = brassy ? COL.brass : COL.steel, z0 = .32 * k, len = .8 * k;
      for (let i = 0; i < 3; i++) { const a = i / 3 * TAU; S.cyl(.055, len, Math.sin(a) * .11, .45 + Math.cos(a) * .11, z0, bc, { n: 6, l: L_METAL, rough: .3, r: [HPI, 0, 0] }); }
      for (const z of [.0, z0 + len / 2 - .04]) S.cyl(.2, .06, 0, .45, z, brassy ? COL.gold : COL.iron, { n: 8, l: L_METAL, r: [HPI, 0, 0] });
      S.box(.42 * k, .34, .4 * k, 0, .45, -.24 * k, brassy ? COL.brass : COL.iron, { l: L_METAL, rough: .4 });
      bow(.28, 1.25); if (brassy) bow(.68, 1.1);
      if (brassy) { for (const sg of [-1, 1]) gear2(S, sg * .25 * k, .45, -.24 * k, .2, .05, 8, COL.gold, 'x'); S.sph(.09, 0, .48, -.46 * k, [.6, 1.4, 2.4], { l: L_PLAIN, emis: 1, jit: 0, w: 6, h: 4 }); S.cone(.08, .2, 0, .72, -.24 * k, COL.gold, { n: 6, l: L_METAL }); }
      else S.cyl(.18, .2, -.3 * k, .45, -.18 * k, COL.iron, { n: 10, l: L_METAL, r: [0, 0, HPI] });
    }
    this.carriage = new THREE.Mesh(S.build(), MAT.world); this.carriage.castShadow = true; this.carriage.position.set(...this.mounts.gun); this.group.add(this.carriage); this.gunYaw = this.yaw; this.muzzle = .9 * k;
  },
  glaive() {
    const L = this.lvl;
    this.bladeMat = this.bladeMat || new THREE.MeshBasicMaterial({ color: new THREE.Color(.85, .75, 1.3) });
    const m = new THREE.Mesh(glaiveGeoL(L), this.bladeMat); m.position.set(...this.mounts.blade); m.scale.setScalar(1 + this.form * .12); this.group.add(m); this.extra.push(m); this.blade = m; this.out = 0;
    this.orbG = null; const n = this.mounts.orbit;
    if (n) { const g = new THREE.Group(), r = L >= 4 ? .72 : .58; for (let i = 0; i < n; i++) { const o = new THREE.Mesh(orbGeo(), this.bladeMat), a = i / n * TAU; o.position.set(Math.cos(a) * r, Math.sin(a * 2) * .08, Math.sin(a) * r); o.rotation.y = -a; g.add(o); } g.position.set(...this.mounts.blade); this.group.add(g); this.extra.push(g); this.orbG = g; }
  },
  sapper() { this.roadS = null; },
  // The telescope grows too: a short wooden one, brass, longer brass, twin lenses, gilded twins, a great gold scope with fins.
  meteor() {
    const mt = this.mounts, Ls = mt.scopeL, L = this.lvl, S = new Soup(), br = L >= 4 ? COL.gold : COL.brass, r0 = [.08, .1, .12, .1, .11, .15][L], lens = L >= 5 ? [2.4, 1.7, .8] : [1.4, 1.6, 2.4];
    const tube = (x, r) => { S.cyl(r, Ls, x, 0, Ls / 2 - .2, L === 0 ? COL.wood : br, { n: 8, l: L === 0 ? L_WOOD : L_METAL, r: [HPI, 0, 0], rough: .35 }); S.cyl(r * 1.35, .14, x, 0, Ls - .2, br, { n: 8, l: L_METAL, r: [HPI, 0, 0] }); S.cyl(r * .92, .02, x, 0, Ls - .12, lens, { n: 8, l: L_PLAIN, r: [HPI, 0, 0], emis: 1, jit: 0 }); };
    if (L >= 3) { tube(-.12, r0); tube(.12, r0); for (const z of [.0, Ls * .55]) S.box(.4, .06, .08, 0, 0, z, br, { l: L_METAL }); } else tube(0, r0);
    if (L >= 2) S.cyl(r0 * 1.2, .1, 0, 0, -.16, br, { n: 8, l: L_METAL, r: [HPI, 0, 0] });
    if (L >= 5) for (let k = 0; k < 4; k++) { const a = k * HPI + PI / 4; S.box(.03, .22, .3, Math.cos(a) * .2, Math.sin(a) * .2, .1, COL.brass, { l: L_METAL, r: [0, 0, a - HPI] }); }
    S.box(.1, .3, .1, 0, -.15, 0, COL.iron, { l: L_METAL });
    const g = new THREE.Group(), m = new THREE.Mesh(S.build(), MAT.world); m.castShadow = true; m.rotation.x = -.9; g.add(m); g.position.set(...mt.scope); this.group.add(g); this.extra.push(g); this.scope = g; this.scopeYaw = 0; this.aim = null;
    this.starRings = null; const R = mt.rings;
    if (R) {
      const T = new Soup();
      R.r.forEach((rr, i) => { const o = { s: [rr, rr, rr], p: [0, 0, 0], c: R.col, l: L_PLAIN, emis: .9, jit: 0, r: [HPI + R.tilt[i], i * .9, 0] }; T.add(gTorus(32, .025, 3), o); for (let j = 0; j < 5; j++) { const a = (j + i * .5) / 5 * TAU, v = new THREE.Vector3(Math.cos(a) * rr, Math.sin(a) * rr, 0).applyEuler(new THREE.Euler(HPI + R.tilt[i], i * .9, 0)); T.add(gOct(), { s: [.07, .1, .07], p: [v.x, v.y, v.z], c: R.col, l: L_PLAIN, emis: 1, jit: 0 }); } });
      const rg = new THREE.Mesh(T.build(), MAT.world); rg.position.set(...R.at); this.group.add(rg); this.extra.push(rg); this.starRings = rg;
    }
  },
  alchemy() {
    const mt = this.mounts, s = mt.flaskS, g = new THREE.Group(), gold = this.lvl >= 5;
    const liquid = new THREE.Mesh(new THREE.SphereGeometry(s * .88, 12, 8), new THREE.MeshBasicMaterial({ color: gold ? new THREE.Color(1.6, 1.25, .3) : new THREE.Color(.4, 1.5, .35) }));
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
    const bl = this.blade; bl.visible = this.out === 0; if (this.orbG) { this.orbG.rotation.y -= dt * (this.cool < .6 ? 4 : 1.4); this.orbG.position.y = this.mounts.blade[1] + Math.sin(G.t * 1.3 + this.idx) * .06; } bl.rotation.y += dt * (this.cool < .6 ? 14 : 3); bl.position.y = this.mounts.blade[1] + Math.sin(G.t * 2 + this.idx) * .08;
    if (bl.visible && rnd() < dt * 10) { this.w(this.mounts.blade, _w2); fxPart(_w2.x + rr(-.3, .3), _w2.y, _w2.z + rr(-.3, .3), 0, rr(.2, .6), 0, .6, .04, 1.4, 1.1, 2.4, { drag: .5 }); }
    if (this.out > 0 || this.cool > 0) return;
    const tgt = findTarget(this.x, this.z, this.range, true, true); if (!tgt) return;
    this.cool = d.rate[lvl] * cdMul(this); this.w(this.mounts.blade, _w2);
    const q = aimPoint(tgt, .35, _ap2), base = Math.atan2(q.x - _w2.x, q.z - _w2.z), n = d.blades[lvl];
    for (let i = 0; i < n; i++) {
      const a = base + (n > 1 ? (i - (n - 1) / 2) * .32 : 0), m = new THREE.Mesh(glaiveGeoL(this.lvl), this.bladeMat); m.scale.setScalar(1.1 + this.form * .12); R.scene.add(m);
      G.glaives.push({ x: _w2.x, y: _w2.y, z: _w2.z, y0: _w2.y, dx: Math.sin(a), dz: Math.cos(a), go: this.range + .6, went: 0, back: false, hit: new Set(), tower: this, dmg: d.dmg[lvl], mesh: m, spin: 0, lx: _w2.x, ly: _w2.y, lz: _w2.z, t: 0 });
      this.out++;
    }
    sfx('slash', this.x, this.z, .7, rnd());
  },
  sapper(dt, d, lvl) {
    const lp = this.mounts.lamps; if (lp) { const b = .35 + .65 * Math.max(0, Math.sin(G.t * 4 + this.idx)); for (let i = 0; i < lp.length; i++) { this.w(lp[i], _w2); FX.add.push(_w2.x, _w2.y, _w2.z, .9, .9, 0, 0, 2.6, .5, .25, (i & 1 ? 1 - b + .35 : b) * .8, 0, 0, 0, 0); } }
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
    sc.rotation.y = this.scopeYaw; if (this.starRings) this.starRings.rotation.y += dt * (this.aim ? 1.6 : .3);
    if (this.cool < 1.5 || this.aim) { this.w([this.mounts.scope[0], this.mounts.scope[1] + .6, this.mounts.scope[2]], _w2); FX.add.push(_w2.x, _w2.y, _w2.z, 1.2, 1.2, 0, 0, 1.4, 1.6, 2.6, .5 + .4 * Math.sin(G.t * 10), 0, 0, 0, 0); }
  },
  alchemy(dt, d, lvl) {
    const brewing = G.phase === 'play' && !TOWER_STUN && (G.mons.length > 0 || G.spawning), f = this.flask, s = this.mounts.flaskS;
    this.brewT = damp(this.brewT, brewing ? 1 : .25, 2, dt);
    this.liquid.scale.setScalar(.9 + .06 * Math.sin(G.t * 6 + this.idx) * this.brewT); f.position.y = this.mounts.flask[1] + s + Math.sin(G.t * 9) * .01 * this.brewT;
    if (rnd() < dt * 12 * this.brewT) { this.w([this.mounts.flask[0] + rr(-.08, .08), this.mounts.flask[1] + s * 2.4, this.mounts.flask[2] + rr(-.08, .08)], _w2); fxPart(_w2.x, _w2.y, _w2.z, rr(-.1, .1), rr(.4, .9), rr(-.1, .1), rr(.5, 1), rr(.04, .07), .6, 2.2, .5, { drag: .5, rise: .4 }); }
    const vp = this.mounts.vapours; if (vp && rnd() < dt * 5 * vp.length * this.brewT) { const v = vp[Math.floor(rnd() * vp.length)]; this.w(v, _w2); fxPart(_w2.x + rr(-.06, .06), _w2.y, _w2.z + rr(-.06, .06), rr(-.12, .12), rr(.5, 1), rr(-.12, .12), rr(.7, 1.2), rr(.05, .09), v[3], v[4], v[5], { drag: .5, rise: .5 }); }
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
