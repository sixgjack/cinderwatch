// Gardens: two bright daylight lands in a storybook-garden style (flat, saturated colours, puffy round
// trees, ball bushes, pale paths with cream edging), a break from the night, embers and fog elsewhere.
//  - Maple Court (maple, 楓林庭園): an autumn garden in reds, oranges and yellows around a green-roofed
//    pavilion and a little gazebo. Floor 2 of the dungeon: the first land after the tutorial is friendly.
//  - Blossom Vale (blossom, 櫻花茶庭): a spring garden in pinks and whites with a tea house, stone lanterns
//    and an arched stone bridge over the pond. Floor 9: a bright breather just before the dark lands.
// Everything lives in this file. The board's generic props (ruins, graves, bones, gibbets…) are swapped for
// garden pieces while a garden board is dressed; other lands are untouched.
const GARDEN = { on: false, pal: null, scene: {} };
{
  const base = k => BIOMES.find(b => b.key === k);
  // Shared daylight look: the "moon" light is a warm sun, a light sky, soft shade and almost no mist.
  const day = {
    hemi: [0xcfe4ff, 0x5a7a3a, .85], moon: [0xfff0d6, 1.6], fill: [0xffd8b0, .24], moonPos: [24, 40, -16],
    clear: [.36, .52, .68], mistAmb: [.55, .64, .74], mist: [-.3, .4, .05, .8], sky: [.1, .18, .28], lift: [.004, .004, .002], sat: 1.04, expo: 1.22, sprAmb: [.62, .6, .56],
    cover: [0, .55, .3, .5], coverCol: [1, 1, 1], coverP: [.7, .6, 0, 0],
    wat: [0, 1, 1, 0], watA: [.02, .12, .17], watB: [.2, .38, .44], fall: [0, 1, 1, 0], fallA: [.1, .3, .34], fallB: [.5, .7, .74], spray: 'water',
    relief: [.9, .3, .6, 0], puddles: 0, sway: 1.1, wind: 1, bankGlow: 0, vein: 0, dark: 0, under: 0, split: null,
  };
  const leaves = (col, o) => Object.assign({ n: [.16, .05], velA: [.45, -.85, .25], swayA: [.55, 1.3], sizeA: [.05, .085], colA: col.concat(1), alA: [.95, 0, 0], yA: [-1, 9], velB: [.25, .15, .12], swayB: [.4, .9], sizeB: [.025, .04], colB: [1.6, 1.5, 1.1, 0], alB: [.5, 1.2, 0], yB: [0, 4], amb: [.95, .9, .82] }, o || {});
  BIOMES.push(Object.assign({}, base('verdant'), day, {
    key: 'maple', name: 'Maple Court',
    col: { stone: 0xa8ac96, stoneD: 0x7c806c, stoneL: 0xd2d4c0, earth: 0x64a03c, earthD: 0x3e7028, grass: 0x4e9032, grassD: 0x3c7026, moss: 0x5c9a38, road: 0xa8dcc6, roadD: 0x90ccb6, mud: 0x9cd4be, bark: 0x6a4428, tuftA: 0x5ea034, tuftB: 0xa2cc4c, leaf: 0x5e9a3a, leafL: 0x8cc050 },
    strata: [0x3f6a26, 0x4a7a2c, 0x365e22, 0x5a4a32, 0x44722a, 0x3a6424, 0x4e7e2e, 0x52402e],
    wx: leaves([1.0, .42, .12]),
    mobs: { slime: 1.6, rat: 1.5, toad: 1.2, thief: 1.2, spider: .8, wolf: .7, wisp: .8, ghoul: .5, mummy: 0, bomber: 0, brood: 0 }, early: { slime: 2, toad: 3 }, boss: ['ogre', 'giant'],
    tints: { slime: [1.3, .9, .4], toad: [1.1, 1.0, .5], wisp: [1.6, .9, .3] }, wispHex: 0xffb050,
    trees: [['gtree', 18, 3.0, 4.8], ['gtall', 7, 3.8, 5.4], ['gsmall', 5, 2.4, 3.2]], stumps: 0, rocks: 10, tufts: 240, webs: 0, ponds: 1,
    garden: {
      leaves: [[0xe8502e, 3], [0xf07a28, 3], [0xf2c43c, 2.4], [0x7cae4a, 2], [0xa8c84a, 1], [0xc0402a, 1]],
      small: [0x9a6cc4, 0xb47cd0, 0xe06a3a], bush: [0xe04a32, 0xf08a30, 0xeccc46, 0x3c7c78, 0xa66ac8, 0x6aa040], flowers: [0xf04a3a, 0xf8b030, 0xfff0a0, 0xb070d8, 0xffffff],
      wood: 0xc8642a, woodD: 0x8a4020, roof: 0x6aaa80, roofD: 0x4c8a64, finial: 0xf08a2c, kerb: 0xf2e4be, stripe: 0xf6ecd0, stone: 0xddd2bc, lantern: 0xe8482c, landmark: 'pavilion', kiosk: 'gazebo',
    },
  }));
  BIOMES.push(Object.assign({}, base('verdant'), day, {
    key: 'blossom', name: 'Blossom Vale',
    hemi: [0xdce6ff, 0x5e8040, .87], moon: [0xfff4e8, 1.56], fill: [0xffd8e8, .24], moonPos: [-20, 42, -20],
    col: { stone: 0xb4b6b0, stoneD: 0x86887e, stoneL: 0xdedcd6, earth: 0x7cb04a, earthD: 0x4a8030, grass: 0x60a03a, grassD: 0x467e2c, moss: 0x64a440, road: 0xeadcc6, roadD: 0xd8c8b0, mud: 0xe0d2bc, bark: 0x5a3a30, tuftA: 0x68ae40, tuftB: 0xb2da62, leaf: 0x6aa848, leafL: 0x9ccc5c },
    strata: [0x46802c, 0x528c34, 0x3e7428, 0x6a5040, 0x4c862e, 0x427a2a, 0x58923a, 0x5e463a],
    wx: leaves([1.0, .62, .74], { n: [.2, .04], velA: [.5, -.6, .3], sizeA: [.04, .07], colB: [1.6, 1.3, 1.5, 0] }),
    mobs: { slime: 1.2, spider: 1.4, toad: 1.2, wolf: 1.2, bat: 1.2, wisp: 1.4, ghoul: .8, knight: .8, gargoyle: .8, mummy: 0, bomber: .4 }, early: { wolf: 2, spider: 3, gargoyle: 5 }, boss: ['thorn', 'queen'],
    tints: { slime: [1.4, .8, 1.2], wisp: [1.6, .9, 1.4], toad: [1.0, .9, 1.1] }, wispHex: 0xffa0d0,
    trees: [['gtree', 16, 3.0, 4.6], ['gsmall', 9, 2.6, 3.4], ['gtall', 3, 3.8, 5.0]], stumps: 0, rocks: 12, tufts: 240, webs: 0, ponds: 2,
    garden: {
      leaves: [[0xf6a8c4, 3.2], [0xfbd0de, 2.6], [0xfff2f4, 1.4], [0xe47aa4, 1.4], [0x8cc65a, 2], [0xc8a4e6, .8]],
      small: [0xf6a8c4, 0xfbd0de, 0xd89ae0], bush: [0xf2a0bc, 0xfff0f2, 0x7cbc52, 0xc89ade, 0x5aa060, 0xe9809e], flowers: [0xffffff, 0xf890b4, 0xfff08a, 0xb48ae8, 0xff7090],
      wood: 0x7a4a34, woodD: 0x4a2c22, roof: 0x5c6878, roofD: 0x444e5c, finial: 0xd04a3a, kerb: 0xa8a2a0, stripe: 0xf8f2ea, stone: 0xd4d0cc, lantern: 0xf8f0e0, landmark: 'teahouse', kiosk: 'fountain',
    },
  }));
}

// ---- Models (Soup builder; flat shaded, a little wind sway) ----
// A puffy ball: an icosphere whose vertices are pushed in and out by noise, lighter on top.
function gPuff(S, r, x, y, z, col, o = {}) {
  const sd = soupRng() * 100, f = 2.1 / r, sw = o.sway === undefined ? .22 : o.sway, sq = o.sq || 1;
  S.ico(r, x, y, z, col, {
    d: o.d === undefined ? 1 : o.d, l: L_PLAIN, rough: .95, jit: .04, sc: [1, sq, 1], r: [0, soupRng() * TAU, 0],
    deform: v => { const k = .84 + .3 * vnoise(v.x * f + sd, v.z * f - v.y * f * .8 + sd, 3); v.multiplyScalar(k); },
    cf: v => .7 + .42 * sat(v.y / (r * sq) * .55 + .5), swayf: v => sw * (.45 + .55 * sat(v.y / r + .5)),
  });
}
const gCol = (hex, rng, v = .1) => mulC(C(hex), 1 - v + 2 * v * rng());
function gPickLeaf(rng) { const L = GARDEN.pal.leaves; let t = 0; for (const e of L) t += e[1]; let u = rng() * t; for (const e of L) { u -= e[1]; if (u <= 0) return e[0]; } return L[0][0]; }
Object.assign(PROP, {
  // Round storybook tree: a short trunk, a big centre puff and a ring of smaller ones.
  gtree(S, rng, h) {
    const bark = mulC(COL.bark, .85 + .3 * rng()), hex = gPickLeaf(rng), lx = rng.range(-.08, .08), lz = rng.range(-.08, .08), cy = h * .64, R = h * .26;
    S.seg([0, -.1, 0], [lx * h, h * .5, lz * h], h * .055, h * .035, bark, { l: L_WOOD, n: 5 });
    for (let k = 0; k < 2; k++) { const a = rng() * TAU; S.seg([lx * h * .6, h * .34, lz * h * .6], [Math.cos(a) * R * .7, cy - R * .2, Math.sin(a) * R * .7], h * .025, h * .015, bark, { l: L_WOOD, n: 4 }); }
    const cx = lx * h, cz = lz * h;
    gPuff(S, R, cx, cy, cz, gCol(hex, rng, .06), { sway: .12 });
    const n = rng.int(4, 6), a0 = rng() * TAU;
    for (let k = 0; k < n; k++) {
      const a = a0 + k / n * TAU + rng.range(-.3, .3), d = R * rng.range(.62, .82), r = R * rng.range(.55, .74);
      gPuff(S, r, cx + Math.cos(a) * d, cy + R * rng.range(-.35, .2), cz + Math.sin(a) * d, gCol(hex, rng, .1), { sway: .2 });
    }
    gPuff(S, R * rng.range(.6, .72), cx + rng.range(-.1, .1), cy + R * .72, cz + rng.range(-.1, .1), mulC(gCol(hex, rng, .06), 1.08), { sway: .26 });
  },
  // Tall oval tree: puffs stacked up a longer trunk.
  gtall(S, rng, h) {
    const bark = mulC(COL.bark, .85 + .3 * rng()), hex = gPickLeaf(rng), R = h * .19;
    S.seg([0, -.1, 0], [0, h * .62, 0], h * .045, h * .028, bark, { l: L_WOOD, n: 5 });
    const lv = 4;
    for (let k = 0; k < lv; k++) {
      const u = k / (lv - 1), y = h * (.42 + .44 * u), r = R * (1.15 - .45 * u), m = k < lv - 1 ? 2 : 1, a0 = rng() * TAU;
      for (let j = 0; j < m; j++) { const a = a0 + j * PI, d = m > 1 ? r * .45 : 0; gPuff(S, r * rng.range(.85, 1), Math.cos(a) * d, y, Math.sin(a) * d, gCol(hex, rng, .09), { sway: .12 + .14 * u, sq: 1.08 }); }
    }
  },
  // Small spreading tree (purple / pink): a forked trunk with a puff on each branch.
  gsmall(S, rng, h) {
    const bark = mulC(COL.bark, .8 + .3 * rng()), pal = GARDEN.pal.small, hex = pal[Math.floor(rng() * pal.length)], top = [0, h * .38, 0];
    S.seg([0, -.1, 0], top, h * .05, h * .036, bark, { l: L_WOOD, n: 5 });
    const n = rng.int(3, 4), a0 = rng() * TAU;
    for (let k = 0; k < n; k++) {
      const a = a0 + k / n * TAU + rng.range(-.3, .3), d = h * rng.range(.22, .3), q = [Math.cos(a) * d, h * rng.range(.62, .8), Math.sin(a) * d];
      S.seg(top, q, h * .028, h * .016, bark, { l: L_WOOD, n: 4, sway: .1 });
      gPuff(S, h * rng.range(.15, .2), q[0], q[1] + h * .04, q[2], gCol(hex, rng, .1), { sway: .24 });
      if (rng() < .5) gPuff(S, h * .11, q[0] * .6, q[1] + h * .16, q[2] * .6, gCol(hex, rng, .1), { sway: .28, d: 0 });
    }
    gPuff(S, h * .17, 0, h * .86, 0, gCol(hex, rng, .08), { sway: .26 });
  },
  // Ball bush: one to three squashed puffs.
  gbush(S, rng, s = 1, hex) {
    const pal = GARDEN.pal.bush, c = hex || pal[Math.floor(rng() * pal.length)], n = rng() < .45 ? 1 : rng.int(2, 3);
    for (let k = 0; k < n; k++) { const r = s * rng.range(.34, .52) * (k ? .78 : 1), a = rng() * TAU, d = k ? s * .4 : 0; gPuff(S, r, Math.cos(a) * d, r * .7, Math.sin(a) * d, gCol(c, rng, .08), { sway: .06, sq: .86, d: r < .3 ? 0 : 1 }); }
  },
  // Flower clump: a low leafy mound dotted with small blossoms.
  gflowers(S, rng, s = 1) {
    const pal = GARDEN.pal.flowers, c1 = pal[Math.floor(rng() * pal.length)], c2 = pal[Math.floor(rng() * pal.length)];
    S.ico(.36 * s, 0, .04, 0, gCol(0x4e8e30, rng, .1), { d: 0, sc: [1.15, .42, 1.15], l: L_PLAIN, rough: .95, sway: .05 });
    for (let k = 0, n = rng.int(7, 11); k < n; k++) { const a = rng() * TAU, d = rng() * .34 * s; S.ico(rng.range(.06, .09) * s, Math.cos(a) * d, .14 * s + rng() * .07, Math.sin(a) * d, gCol(k & 1 ? c1 : c2, rng, .06), { d: 0, l: L_PLAIN, sway: .25, emis: .006 }); }
  },
  // Low garden fence along local x: posts with round caps and two rails.
  gfence(S, rng, len) {
    const P = GARDEN.pal, w = C(P.wood), wd = C(P.woodD), nP = Math.max(2, Math.round(len / .9) + 1);
    for (let k = 0; k < nP; k++) { const x = -len / 2 + k * len / (nP - 1); S.box(.11, .72, .11, x, .32, 0, mulC(w, .9 + .15 * rng()), { l: L_WOOD }); S.ico(.075, x, .72, 0, mulC(w, 1.1), { d: 0, l: L_WOOD }); }
    for (const y of [.3, .56]) S.box(len, .07, .06, 0, y, .02, mulC(wd, 1.35), { l: L_WOOD });
  },
  // A clipped hedge along local x, with round topiaries at both ends.
  ghedge(S, rng, len) {
    const g = C(0x3f7e2e);
    for (let x = -len / 2 + .5; x < len / 2 - .2; x += .9) gPuff(S, .5, x, .46, 0, gCol(0x3f7e2e, rng, .08), { sq: 1, sway: .04 });
    S.box(len - .6, .62, .7, 0, .31, 0, mulC(g, .9), { l: L_PLAIN, rough: .95 });
    for (const s of [-1, 1]) { gPuff(S, .4, s * len / 2, .45, 0, gCol(0x4c8e34, rng, .05), { sway: .05 }); gPuff(S, .3, s * len / 2, 1.0, 0, gCol(0x4c8e34, rng, .05), { sway: .1 }); }
  },
  gbench(S, rng) {
    const P = GARDEN.pal, w = C(P.wood), wd = C(P.woodD);
    for (let k = 0; k < 3; k++) S.box(1.4, .05, .13, 0, .46, -.16 + k * .15, mulC(w, .95 + .1 * rng()), { l: L_WOOD });
    for (let k = 0; k < 2; k++) S.box(1.4, .12, .05, 0, .7 + k * .18, -.27, w, { l: L_WOOD, r: [-.15, 0, 0] });
    for (const x of [-.6, .6]) { S.box(.08, .46, .4, x, .23, -.05, wd, { l: L_WOOD }); S.box(.07, .5, .07, x, .7, -.3, wd, { l: L_WOOD }); }
  },
  // Lantern post: a dark post with a hanging paper lantern.
  glantern(S, rng, h = 1.9) {
    const P = GARDEN.pal, wd = C(P.woodD), lc = C(P.lantern);
    S.box(.09, h, .09, 0, h / 2, 0, wd, { l: L_WOOD }); S.box(.6, .06, .07, .25, h - .06, 0, wd, { l: L_WOOD });
    S.seg([.48, h - .06, 0], [.48, h - .3, 0], .01, .01, wd, { n: 3, sway: .2 });
    S.cyl(.15, .3, .48, h - .45, 0, lc, { n: 8, l: L_CLOTH, emis: .03, sway: .2 }); for (const dy of [-.16, .16]) S.cyl(.1, .03, .48, h - .45 + dy, 0, wd, { n: 8, sway: .2 });
  },
  // Stone lantern (tōrō).
  gtoro(S, rng) {
    const c = C(GARDEN.pal.stone), d = mulC(c, .78);
    S.cyl(.34, .14, 0, .07, 0, d, { n: 6, l: L_MASON }); S.cyl(.1, .6, 0, .44, 0, c, { n: 6, l: L_MASON }); S.cyl(.3, .1, 0, .78, 0, d, { n: 6, l: L_MASON });
    S.box(.36, .32, .36, 0, .99, 0, c, { l: L_MASON }); S.box(.2, .18, .38, 0, 1.0, 0, [1.9, 1.5, .8], { l: L_PLAIN, emis: .05, jit: 0 }); S.box(.38, .18, .2, 0, 1.0, 0, [1.9, 1.5, .8], { l: L_PLAIN, emis: .05, jit: 0 });
    S.cone(.46, .28, 0, 1.29, 0, d, { n: 6, l: L_MASON }); S.ico(.07, 0, 1.47, 0, c, { d: 0 });
  },
  // Flower bed: a round cream kerb filled with rings of blossoms around a ball topiary.
  gbed(S, rng) {
    const P = GARDEN.pal, k = C(P.kerb), R = 1.55;
    for (let i = 0; i < 14; i++) { const a = i / 14 * TAU; S.box(.72, .2, .22, Math.cos(a) * R, .1, Math.sin(a) * R, mulC(k, .92 + .1 * rng()), { l: L_MASON, r: [0, -a + HPI, 0] }); }
    S.cyl(R - .05, .12, 0, .06, 0, C(0x5a3a26), { n: 14, l: L_DIRT });
    const cols = P.flowers;
    for (let ring = 0; ring < 2; ring++) { const rr2 = R * (.78 - ring * .3), n = 11 - ring * 4, col = cols[Math.floor(rng() * cols.length)]; for (let i = 0; i < n; i++) { const a = i / n * TAU + ring * .3; gPuff(S, .2, Math.cos(a) * rr2, .2, Math.sin(a) * rr2, gCol(col, rng, .08), { d: 0, sway: .1 }); } }
    gPuff(S, .42, 0, .5, 0, gCol(0x4c8e34, rng, .05), { sway: .06 }); gPuff(S, .28, 0, 1.0, 0, gCol(0x4c8e34, rng, .05), { sway: .1 });
  },
  // Flower arch over a garden path.
  garch(S, rng) {
    const P = GARDEN.pal, w = C(P.wood), W = .8;
    for (const s of [-1, 1]) S.box(.09, 1.9, .09, s * W, .95, 0, w, { l: L_WOOD });
    for (let k = 0; k < 8; k++) { const a0 = k / 8 * PI, a1 = (k + 1) / 8 * PI; S.seg([Math.cos(a0) * W, 1.9 + Math.sin(a0) * .55, 0], [Math.cos(a1) * W, 1.9 + Math.sin(a1) * .55, 0], .04, .04, w, { l: L_WOOD, n: 4 }); }
    const cols = P.flowers;
    for (let k = 0; k < 12; k++) { const u = k / 11, a = u * PI, x = Math.cos(a) * W, y = 1.9 + Math.sin(a) * .55; gPuff(S, rng.range(.13, .2), x, y - (u < .1 || u > .9 ? rng() * .8 : 0), rng.range(-.08, .08), gCol(k % 3 ? 0x4c8e34 : cols[k % cols.length], rng, .1), { d: 0, sway: .2 }); }
  },
  gpot(S, x, y, z, s = 1, rng) {
    const pal = GARDEN.pal, t = C(0xc8663a);
    S.cyl(.2 * s, .32 * s, x, y + .16 * s, z, t, { n: 8, l: L_MASON, rt: 1.3 }); S.cyl(.27 * s, .06 * s, x, y + .33 * s, z, mulC(t, 1.1), { n: 8, l: L_MASON });
    gPuff(S, .26 * s, x, y + .5 * s, z, gCol(rng() < .5 ? 0x4c8e34 : pal.flowers[Math.floor(rng() * pal.flowers.length)], rng, .1), { d: 0, sway: .1 });
  },
  gplanter(S, x, y, z, s, rng, ry = 0) {
    const pal = GARDEN.pal, o = () => ({ l: L_WOOD, r: [0, ry, 0] });
    S.box(s * 1.2, s * .5, s * .6, x, y + s * .25, z, C(pal.wood), o());
    for (let k = -1; k <= 1; k++) gPuff(S, s * .26, x + Math.cos(ry) * k * s * .38, y + s * .62, z - Math.sin(ry) * k * s * .38, gCol(pal.flowers[Math.floor(rng() * pal.flowers.length)], rng, .08), { d: 0, sway: .12 });
  },
  // Maple Court landmark: an open pavilion on a stone plinth, red-orange posts, a two-tier green pagoda roof.
  gpavilion(S, rng) {
    const P = GARDEN.pal, w = C(P.wood), wd = C(P.woodD), st = C(P.stone), rf = C(P.roof), rd = C(P.roofD), fi = C(P.finial), H = 2.5, W = 1.55;
    S.box(3.7, .4, 3.7, 0, .2, 0, mulC(st, .9), { l: L_MASON }); S.box(3.4, .12, 3.4, 0, .46, 0, mulC(wd, 1.2), { l: L_WOOD });
    for (let k = 0; k < 3; k++) S.box(1.3, .14, .4, 0, .07 + k * .0, 2.05 + k * .0 - .0, st, { l: L_MASON });
    for (const sx of [-1, 0, 1]) for (const sz of [-1, 0, 1]) { if (!sx && !sz) continue; if (sx === 0 && sz === 1) continue; S.box(.2, H, .2, sx * W, .5 + H / 2, sz * W, w, { l: L_WOOD }); }
    for (const [ax, az, len, rot] of [[0, -W, 2 * W, 0], [-W, 0, 2 * W, HPI], [W, 0, 2 * W, HPI]]) { S.box(len, .1, .08, ax, 1.1, az, w, { l: L_WOOD, r: [0, rot, 0] }); S.box(len, .07, .06, ax, .78, az, w, { l: L_WOOD, r: [0, rot, 0] }); }
    for (const s of [-1, 1]) S.box(.55, .1, .08, s * (W - .3), 1.1, W, w, { l: L_WOOD });
    S.box(2 * W + .35, .22, 2 * W + .35, 0, .5 + H, 0, wd, { l: L_WOOD });
    S.add(gCyl(4, 0), { s: [3.05, 1.05, 3.05], p: [0, .62 + H + .5, 0], r: [0, PI / 4, 0], c: rf, l: L_SLATE, rough: .8 });
    S.add(gCyl(4, 1, true), { s: [3.1, .12, 3.1], p: [0, .62 + H - .02, 0], r: [0, PI / 4, 0], c: rd, l: L_SLATE });
    S.box(1.3, .5, 1.3, 0, H + 1.35, 0, wd, { l: L_WOOD });
    S.add(gCyl(4, 0), { s: [1.45, .85, 1.45], p: [0, H + 1.98, 0], r: [0, PI / 4, 0], c: mulC(rf, 1.06), l: L_SLATE, rough: .8 });
    S.cyl(.12, .3, 0, H + 2.5, 0, fi, { n: 6 }); S.cone(.16, .55, 0, H + 2.88, 0, fi, { n: 6 }); S.ico(.09, 0, H + 3.2, 0, mulC(fi, 1.2), { d: 0 });
    for (const [x, z] of [[-1.2, -2.5], [1.3, -2.4]]) { const T = new Soup(); PROP.gbush(T, rng, 1.1); S.merge(T, { p: [x, 0, z] }); }
  },
  // Blossom Vale landmark: a tea house on a raised floor, paper walls, a dark hip roof and a red finial.
  gteahouse(S, rng) {
    const P = GARDEN.pal, w = C(P.wood), wd = C(P.woodD), st = C(P.stone), rf = C(P.roof), rd = C(P.roofD), paper = C(0xf4ecda), W = 1.7, D = 1.3, H = 2.0;
    S.box(2 * W + .6, .35, 2 * D + .6, 0, .17, 0, st, { l: L_MASON }); S.box(2 * W + .2, .12, 2 * D + .2, 0, .41, 0, mulC(w, 1.1), { l: L_WOOD });
    S.box(1.1, .18, .5, 0, .09, D + .55, mulC(st, .9), { l: L_MASON });
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) S.box(.16, H, .16, sx * W, .47 + H / 2, sz * D, wd, { l: L_WOOD });
    // Paper walls on three sides (the front stands open), with dark lattice.
    for (const [x, z, len, rot] of [[0, -D, 2 * W, 0], [-W, 0, 2 * D, HPI], [W, 0, 2 * D, HPI]]) {
      S.box(len - .1, H - .3, .06, x, .47 + (H - .3) / 2 + .05, z, paper, { l: L_PLAIN, r: [0, rot, 0], emis: .01 });
      const nx = rot ? 0 : 1, nz = rot ? 1 : 0;
      for (let k = 1; k < 4; k++) { const u = -len / 2 + k * len / 4; S.box(.05, H - .3, .08, x + nx * u, .47 + (H - .3) / 2 + .05, z + nz * u, wd, { l: L_WOOD, r: [0, rot, 0] }); }
      for (const y of [.9, 1.45]) S.box(len - .1, .04, .08, x, y + .05, z, wd, { l: L_WOOD, r: [0, rot, 0] });
    }
    S.box(2 * W + .3, .16, 2 * D + .3, 0, .47 + H + .05, 0, wd, { l: L_WOOD });
    // Hip roof: two sloped trapezoids and two triangles, eaves overhanging.
    const ew = W + .75, ed = D + .75, y0 = .55 + H, y1 = y0 + 1.15, rx = W * .55, ov = [[-ew, y0, -ed], [ew, y0, -ed], [ew, y0, ed], [-ew, y0, ed]], ra = [-rx, y1, 0], rb = [rx, y1, 0];
    S.quad(ov[3], ov[2], rb, ra, rf, L_SLATE, .8); S.quad(ov[1], ov[0], ra, rb, mulC(rf, .9), L_SLATE, .8);
    S.tri(ov[0], ov[3], ra, mulC(rf, .95), L_SLATE, .8); S.tri(ov[2], ov[1], rb, mulC(rf, .95), L_SLATE, .8);
    S.quad(ov[0], ov[1], ov[2], ov[3], rd, L_WOOD, .9);
    S.seg(ra, rb, .07, .07, rd, { l: L_SLATE, n: 5 });
    for (const p of ov) S.seg([p[0] * .92, p[1] + .05, p[2] * .92], [p[0] * 1.04, p[1] + .22, p[2] * 1.04], .05, .03, rd, { l: L_SLATE, n: 4 });
    for (const p of [ra, rb]) S.ico(.12, p[0], p[1] + .08, p[2], C(P.finial), { d: 0 });
    for (const s of [-1, 1]) { const T = new Soup(); PROP.gtoro(T, rng); S.merge(T, { p: [s * 1.25, 0, D + 1.2] }); }
  },
  // Maple Court gazebo: a round plinth, six posts and a small green roof with an orange finial.
  ggazebo(S, rng) {
    const P = GARDEN.pal, w = C(P.wood), st = C(P.stone), rf = C(P.roof), fi = C(P.finial);
    S.cyl(1.15, .3, 0, .15, 0, st, { n: 8, l: L_MASON }); S.cyl(1.2, .08, 0, .32, 0, w, { n: 8, l: L_WOOD });
    for (let k = 0; k < 6; k++) { const a = k / 6 * TAU; S.box(.12, 1.7, .12, Math.cos(a) * .95, 1.15, Math.sin(a) * .95, w, { l: L_WOOD }); if (k) S.box(.95, .08, .06, Math.cos(a + PI / 6) * .82, .72, Math.sin(a + PI / 6) * .82, w, { l: L_WOOD, r: [0, -a - PI / 6 + HPI, 0] }); }
    S.cone(1.5, .9, 0, 2.42, 0, rf, { n: 8, l: L_SLATE }); S.cyl(1.5, .08, 0, 2.0, 0, C(P.roofD), { n: 8, l: L_SLATE });
    S.cone(.14, .45, 0, 3.05, 0, fi, { n: 6 }); S.ico(.08, 0, 3.3, 0, fi, { d: 0 });
    S.cyl(.38, .4, 0, .52, 0, mulC(st, .9), { n: 8, l: L_MASON });
  },
  // Blossom Vale fountain: a two-tier stone basin.
  gfountain(S, rng) {
    const st = C(GARDEN.pal.stone), wa = C(0x8ad4e8);
    S.cyl(1.05, .45, 0, .22, 0, st, { n: 10, l: L_MASON }); S.cyl(.92, .05, 0, .44, 0, wa, { n: 10, emis: .02, rough: .2 });
    S.cyl(.14, .8, 0, .7, 0, st, { n: 6, l: L_MASON }); S.cyl(.5, .16, 0, 1.12, 0, st, { n: 10, l: L_MASON, rt: 1.3 }); S.cyl(.42, .04, 0, 1.2, 0, wa, { n: 10, emis: .02, rough: .2 });
    S.cyl(.07, .35, 0, 1.35, 0, st, { n: 5 }); S.ico(.1, 0, 1.56, 0, wa, { d: 0, emis: .03 });
  },
  // Arched stone bridge along local x.
  gbridge(S, rng, len) {
    const st = C(GARDEN.pal.stone), N = Math.max(8, Math.round(len * 2.4)), arc = u => .75 * Math.sin(u * PI);
    for (let k = 0; k < N; k++) {
      const u0 = k / N, u1 = (k + 1) / N, x0 = -len / 2 + u0 * len, x1 = -len / 2 + u1 * len, y0 = arc(u0), y1 = arc(u1), a = Math.atan2(y1 - y0, x1 - x0);
      S.box(Math.hypot(x1 - x0, y1 - y0) + .04, .2, 1.3, (x0 + x1) / 2, (y0 + y1) / 2 + .1, 0, mulC(st, .92 + .12 * rng()), { l: L_MASON, r: [0, 0, a] });
      for (const s of [-1, 1]) S.box(Math.hypot(x1 - x0, y1 - y0) + .04, .2, .14, (x0 + x1) / 2, (y0 + y1) / 2 + .48, s * .6, mulC(st, .85), { l: L_MASON, r: [0, 0, a] });
      if (k % 3 === 0) for (const s of [-1, 1]) S.box(.16, .42, .16, x0, y0 + .32, s * .6, mulC(st, .8), { l: L_MASON });
    }
    for (const s of [-1, 1]) for (const e of [-1, 1]) S.box(.24, .6, .24, e * len / 2, .3, s * .6, mulC(st, .8), { l: L_MASON });
  },
});

// ---- Swapping the generic props while a garden board is dressed ----
// Ruins, graves, bones and gibbets do not belong in a garden. While scatterProps (32-props.js) and buildCave
// run for a garden land, those props draw garden pieces instead; at any other time they are unchanged.
{
  const swap = {
    towerRuin: (S, rng) => { PROP[GARDEN.pal.landmark === 'teahouse' ? 'gteahouse' : 'gpavilion'](S, rng); GARDEN.landmark = true; },
    well: (S, rng) => PROP[GARDEN.pal.kiosk === 'fountain' ? 'gfountain' : 'ggazebo'](S, rng),
    statue: (S, rng) => PROP.gtoro(S, rng),
    ribcage: (S, rng) => PROP.gbed(S, rng),
    wallRun: (S, rng, len) => PROP.ghedge(S, rng, len),
    grave: (S, rng) => (rng() < .55 ? PROP.gflowers(S, rng, 1.2) : PROP.gbush(S, rng, .9)),
    fence: (S, rng, len) => PROP.gfence(S, rng, len),
    palisade: (S, rng, len) => PROP.gfence(S, rng, len),
    tree: (S, rng, h) => PROP.gtree(S, rng, h),
    cart: (S, rng) => PROP.gbench(S, rng),
    banner: (S, rng) => PROP.glantern(S, rng),
    gibbet: (S, rng) => PROP.garch(S, rng),
    barrel: (S, x, y, z, s, rng) => PROP.gpot(S, x, y, z, s, rng || soupRng),
    crate: (S, x, y, z, s, rng, ry) => PROP.gplanter(S, x, y, z, s, rng || soupRng, ry || 0),
    bones: (S, rng) => PROP.gflowers(S, rng, .8),
    skull: (S, x, y, z, r) => gPuff(S, r * 1.3, x, y, z, C(GARDEN.pal.flowers[0]), { d: 0, sway: 0 }),
    cairn: (S, rng) => PROP.gbush(S, rng, 1),
    stump: (S, rng) => PROP.gbush(S, rng, .8),
    web: () => {},
    log: (S, rng) => PROP.gbush(S, rng, 1),
  };
  for (const k in swap) { const orig = PROP[k]; if (!orig) continue; PROP[k] = function (...a) { return GARDEN.on ? swap[k](...a) : orig.apply(this, a); }; }
  const during = fn => function (B, ...a) { const was = GARDEN.on; GARDEN.on = !!B.bio.garden; GARDEN.pal = B.bio.garden || GARDEN.pal; try { return fn.call(this, B, ...a); } finally { GARDEN.on = was; } };
  scatterProps = during(scatterProps); buildCave = during(buildCave);
}

// ---- Board dressing ----
// The path: a cream kerb on both edges and striped steps across it now and then (the terrain draws the
// road itself from the `col` table).
function gardenPath(X) {
  const { B, rng } = X, P = GARDEN.pal, kc = C(P.kerb), sc = C(P.stripe), off = ROAD_HALF + .22, st = 2;
  const ok = i => { const x = B.px[i], z = B.pz[i]; return !(B.dStrAt && B.dStrAt(x, z) < 2.6) && !(B.inGorge && B.inGorge(x, z, .5)); };
  for (const sg of [-1, 1]) for (let i = 4; i < B.n - 6; i += st) {
    const j = i + st; if (!ok(i) || !ok(j)) continue;
    const ax = B.px[i] - B.tz[i] * sg * off, az = B.pz[i] + B.tx[i] * sg * off, bx = B.px[j] - B.tz[j] * sg * off, bz = B.pz[j] + B.tx[j] * sg * off;
    if (B.dRoadAt(ax, az) < off - .12 || B.dRoadAt(bx, bz) < off - .12) continue;
    const mx = (ax + bx) / 2, mz = (az + bz) / 2, len = Math.hypot(bx - ax, bz - az); if (len < .05 || len > 1.4) continue;
    const T = new Soup(); T.box(len + .08, .12, .26, 0, .02, 0, mulC(kc, .94 + .1 * rng()), { l: L_MASON, jit: .02 });
    B.put(T, mx, mz, { y: B.heightAt(mx, mz) + .02, ry: -Math.atan2(bz - az, bx - ax), ao: null });
  }
  for (let s = 9; s < B.L - 9; s += rng.range(8, 12)) {
    const i0 = Math.round(s / PATH_STEP); let good = true;
    for (let k = -4; k <= 8; k++) if (!ok(clamp(i0 + k, 0, B.n - 1))) good = false;
    if (!good) continue;
    for (let k = 0; k < 4; k++) {
      const i = clamp(i0 + k * 2, 0, B.n - 1), T = new Soup();
      T.box(.22, .04, ROAD_HALF * 2 - .1, 0, 0, 0, mulC(sc, .96 + .06 * rng()), { l: L_PLAIN, jit: 0, rough: .8 });
      B.put(T, B.px[i], B.pz[i], { y: B.py[i] + .03, ry: -Math.atan2(B.tz[i], B.tx[i]), ao: null });
    }
  }
}
function gardenDress(X) {
  const { B, rng, drop, beside } = X, P = GARDEN.pal;
  gardenPath(X);
  if (!GARDEN.landmark) drop(T => PROP[P.landmark === 'teahouse' ? 'gteahouse' : 'gpavilion'](T, rng), 2.6, { far: 3.0 });
  GARDEN.landmark = false;
  // Ball bushes and flowers hug the path and the pads; more stand in loose clumps on the lawn.
  for (let k = 0; k < 26; k++) { const p = beside(6, B.L - 5, rng.range(1.0, 1.9), .5); if (p) drop(T => (rng() < .6 ? PROP.gbush(T, rng, rng.range(.8, 1.15)) : PROP.gflowers(T, rng, rng.range(1, 1.3))), .5, { at: p }); }
  for (let k = 0; k < 24; k++) drop(T => PROP.gbush(T, rng, rng.range(.8, 1.3)), .55, { far: 1.0 });
  for (let k = 0; k < 18; k++) drop(T => PROP.gflowers(T, rng, rng.range(.9, 1.4)), .4, { far: .9, ao: null });
  for (const pad of B.pads) for (let k = 0; k < 2; k++) {
    if (rng() < .4) continue;
    const a = rng() * TAU, x = pad.x + Math.cos(a) * 2.0, z = pad.z + Math.sin(a) * 2.0;
    if (X.free(x, z, .4, .5)) drop(T => (rng() < .5 ? PROP.gflowers(T, rng, 1) : PROP.gbush(T, rng, .8)), .4, { at: [x, z], ao: null });
  }
  // Orange fences and lantern posts along stretches of the path; benches facing it.
  for (let k = 0; k < 5; k++) { const p = beside(8, B.L - 6, 1.0, .4); if (p) { const len = rng.range(2.4, 4.2); drop(T => PROP.gfence(T, rng, len), 1.1, { at: p, ry: -p[2] + rng.range(-.08, .08) }); } }
  for (let k = 0; k < 5; k++) { const p = beside(8, B.L - 5, .85, .3); if (p) drop(T => PROP.glantern(T, rng), .35, { at: p, ry: -p[2] + HPI * p[3] }); }
  for (let k = 0; k < 2; k++) { const p = beside(10, B.L - 8, 1.3, .8); if (p) drop(T => PROP.gbench(T, rng), .85, { at: p, ry: -p[2] + (p[3] > 0 ? PI : 0) }); }
  for (let k = 0; k < 2; k++) drop(T => PROP.gbed(T, rng), 1.8, { far: 2.2 });
  // Clusters of round trees, like a planted grove.
  for (let k = 0; k < 3; k++) { const c = X.find(2.2, { far: 2.6 }); if (!c) continue; for (let j = 0; j < 4; j++) { const a = rng() * TAU, d = rng.range(.8, 2.2), h = rng.range(2.6, 4.2); if (X.free(c[0] + Math.cos(a) * d, c[1] + Math.sin(a) * d, .55, 1)) drop(T => PROP[rng() < .7 ? 'gtree' : 'gtall'](T, rng, h), .55, { at: [c[0] + Math.cos(a) * d, c[1] + Math.sin(a) * d] }); } }
  // The pond: bushes and flowers around it.
  for (const q of B.ponds) for (let k = 0; k < 7; k++) { const a = rng() * TAU, d = q.r * 1.25 + rng.range(.6, 1.2); X.at(q.x + Math.cos(a) * d, q.z + Math.sin(a) * d, T => (k & 1 ? PROP.gflowers(T, rng, 1) : PROP.gbush(T, rng, .8)), .4); }
}
BIOME_DRESS.maple = function (X) {
  gardenDress(X);
  for (let k = 0; k < 2; k++) X.drop(T => PROP.garch(T, X.rng), .9, { far: 1.6 });
};
BIOME_DRESS.blossom = function (X) {
  const { B, rng, drop } = X;
  gardenDress(X);
  for (let k = 0; k < 5; k++) drop(T => PROP.gtoro(T, rng), .45, { far: 1.4 });
  // An arched stone bridge over each pond.
  for (const q of B.ponds) { const len = q.r * 2 + 1.6, T = new Soup(); PROP.gbridge(T, rng, len); B.put(T, q.x, q.z, { y: q.y - .05, ry: rng() * TAU, ao: null }); }
};

// ---- Daylight: a softer vignette and less bloom haze on the garden lands (the night lands keep theirs) ----
{ const al = applyLook; applyLook = function (L) { al(L); const g = !!(LOOK.bio && LOOK.bio.garden), u = R.mats.comp.uniforms; u.uGrade.value.z = g ? .22 : .55; u.uBloom.value.x = g ? .22 : .35; u.uBloom.value.y = g ? .3 : .5; }; }

// ---- Land effects, weather and a friendly hazard ----
Object.assign(LAND, {
  maple: { zh: '秋收', en: 'Autumn harvest', dz: '擊殺金幣 +12%', de: '+12% gold from kills', ap: M => { M.gold *= 1.12; } },
  blossom: { zh: '春風', en: 'Spring breeze', dz: '塔裝填快 6%，怪物移動快 5%', de: 'Towers reload 6% faster; monsters move 5% faster', ap: M => { M.rate *= .94; M.mSpd *= 1.05; } },
});
WEATHER.breeze = { zh: '秋風', en: 'Autumn wind', mul: { wind: 1.3, fire: 1.1 }, range: 1, rate: 1, preset: null };
WEATHER.petals = { zh: '花吹雪', en: 'Petal shower', mul: { wind: 1.2, light: 1.2 }, range: 1, rate: 1, preset: null };
Object.assign(LAND_WX, { maple: ['clear', 'breeze', 'rain'], blossom: ['clear', 'petals', 'fog'] });
Object.assign(HAZARD, {
  maple: { zh: '秋日豐收', en: 'Autumn bounty', dz: '不時有一座塔得到秋風助陣，10 秒內攻速加倍。', de: 'Now and then the autumn wind lifts a tower: double attack speed for 10 seconds.', warn: 1.2, good: true },
  blossom: { zh: '花雨', en: 'Petal rain', dz: '不時有花雨落在一座塔上，10 秒內攻速加倍。', de: 'Now and then petals fall on a tower: double attack speed for 10 seconds.', warn: 1.2, good: true },
});
function gardenBoost(w, col, zh, en, hex) {
  const t = w.tower; if (!t || !t.alive) return;
  t.surgeT = 10; fxPillar(t.x, t.y, t.z, col, towerTop(t) + 4, .8, 1); fxSpiral(t.x, t.y, t.z, 18, 1.2, col, towerTop(t) + 1);
  UI.floatText(t.x, t.y + towerTop(t) + 1, t.z, QZ.L(zh, en), hex, 0, 1); sfx('charge', t.x, t.z, 1, .8);
}
Object.assign(HZ_FN, {
  maple: w => gardenBoost(w, [2.6, 1.2, .3], '秋風助陣！', 'Autumn wind!', '#ffb050'),
  blossom: w => gardenBoost(w, [2.6, 1.2, 1.8], '花雨助陣！', 'Petal rain!', '#ffa8d0'),
});

// ---- The dungeon order and the per-floor tables ----
// 87-lands2.js replaces DUNGEON wholesale when it loads, and LAND_FEAT / MACH_LANDS are defined in later
// files, so the gardens join them at boot (just before QZ.init, the first reader).
//  - Maple Court goes in as floor 2, right after the tutorial floor: a friendly, plain floor (no map
//    mechanic) before runes arrive on floor 3.
//  - Blossom Vale goes in just before Gloomwood (floor 9): one more bright floor, with rune pads, before
//    darkness begins.
function gardenLate() {
  if (!DUNGEON.includes('maple')) DUNGEON.splice(Math.max(0, DUNGEON.indexOf('ashen')) + 1, 0, 'maple');
  if (!DUNGEON.includes('blossom')) { const g = DUNGEON.indexOf('gloom'); DUNGEON.splice(g >= 0 ? g : Math.round(DUNGEON.length * .6), 0, 'blossom'); }
  Object.assign(LAND_FEAT, { maple: null, blossom: 'rune' });
  if (typeof MACH_LANDS !== 'undefined' && MACH_LANDS.standard) MACH_LANDS.standard.blossom = 1;
  // The codex orders bosses by the floor that first sends them; it was worked out before the order changed.
  if (typeof CODEX !== 'undefined' && CODEX.bossFloor) {
    const bf = CODEX.bossFloor; for (const k in bf) delete bf[k];
    for (let f = 0; f < DUNGEON.length * 2; f++) { const b = BIOMES.find(x => x.key === DUNGEON[f % DUNGEON.length]); if (!b) continue; const t = b.boss[Math.floor(f / DUNGEON.length) % b.boss.length]; if (bf[t] === undefined) bf[t] = f + 1; }
    CODEX.BOSSES.sort((a, b) => (bf[a] || 99) - (bf[b] || 99));
  }
}
{ const qi = QZ.init; QZ.init = function () { gardenLate(); return qi.apply(this, arguments); }; }

// ---- Lobby route scene (74-quiz.js landScene calls this after the sky, ridges and ground) ----
GARDEN.scene.maple = (c, W) => {
  const tree = (x, y, col, dk) => { c.fillStyle = '#6a4428'; c.fillRect(x, y + 3, 1, 3); c.fillStyle = dk; c.fillRect(x - 2, y, 5, 4); c.fillStyle = col; c.fillRect(x - 2, y, 4, 3); c.fillRect(x - 1, y - 1, 3, 1); };
  for (const [x, col, dk] of [[4, '#e8502e', '#a83420'], [10, '#f2c43c', '#c0962a'], [15, '#f07a28', '#b85418'], [33, '#7cae4a', '#5a8a34'], [38, '#e8502e', '#a83420'], [44, '#f07a28', '#b85418']]) tree(x, 13 + (x % 3), col, dk);
  c.fillStyle = '#a8dcc6'; for (let x = 0; x < W; x++) c.fillRect(x, 22 + Math.round(Math.sin(x * .18) * .7), 1, 1);
  c.fillStyle = '#6aaa80'; c.fillRect(36, 15, 7, 1); c.fillRect(37, 14, 5, 1); c.fillRect(38, 13, 3, 1); c.fillStyle = '#c8642a'; c.fillRect(37, 16, 1, 4); c.fillRect(41, 16, 1, 4); c.fillStyle = '#f08a2c'; c.fillRect(39, 12, 1, 1);
};
GARDEN.scene.blossom = (c, W) => {
  const tree = (x, y, col, dk) => { c.fillStyle = '#5a3a30'; c.fillRect(x, y + 3, 1, 3); c.fillStyle = dk; c.fillRect(x - 2, y, 5, 4); c.fillStyle = col; c.fillRect(x - 2, y, 4, 3); c.fillRect(x - 1, y - 1, 3, 1); };
  for (const [x, col, dk] of [[4, '#f6a8c4', '#d07894'], [10, '#fbd0de', '#e0a0b8'], [34, '#f6a8c4', '#d07894'], [44, '#fff2f4', '#e8c0cc']]) tree(x, 13 + (x % 3), col, dk);
  c.fillStyle = '#5c6878'; c.fillRect(12, 15, 8, 1); c.fillRect(13, 14, 6, 1); c.fillStyle = '#f4ecda'; c.fillRect(13, 16, 6, 3); c.fillStyle = '#4a2c22'; c.fillRect(13, 16, 1, 3); c.fillRect(18, 16, 1, 3);
  c.fillStyle = '#8ad4e8'; c.fillRect(30, 21, 12, 2); c.fillStyle = '#d4d0cc'; c.fillRect(31, 20, 1, 1); c.fillRect(32, 19, 8, 1); c.fillRect(40, 20, 1, 1);
  c.fillStyle = '#ffd0e0'; for (const [x, y] of [[8, 4], [20, 7], [27, 3], [41, 6], [46, 9]]) c.fillRect(x, y, 1, 1);
};
