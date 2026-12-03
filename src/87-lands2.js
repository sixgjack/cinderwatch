
// Round 15: two more two-land maps, and a seam you can see where the halves meet.
//  - Oasis Verge (oasis): desert dunes on the cave half, a green marsh oasis on the beacon half.
//  - Winter's Edge (thaw): spring forest on the cave half, deep snow on the beacon half.
{
  const base = k => BIOMES.find(b => b.key === k), wx = (k, o) => Object.assign({}, base(k).wx, o);
  BIOMES.push(Object.assign({}, base('dunes'), {
    key: 'oasis', name: 'Oasis Verge', split: { a: 'sand', b: 'marsh' },
    col2: Object.assign({}, base('fen').col, { grass: 0x4f7a34, grassD: 0x37572a, earth: 0x4a4430, earthD: 0x2e2a1c }),
    mobs: { mummy: 2, scarab: 2, toad: 1.8, spider: 1.4, slime: 1, bomber: 1, wisp: 1 }, early: { mummy: 4, scarab: 2, toad: 2 }, boss: ['king', 'queen'],
    trees: [], stumps: 3, rocks: 40, tufts: 220, webs: 0, ponds: 3,
  }));
  BIOMES.push(Object.assign({}, base('verdant'), {
    key: 'thaw', name: "Winter's Edge", split: { a: 'spring', b: 'winter' },
    col2: Object.assign({}, base('frost').col, { grass: 0xa4b0bf, grassD: 0x808c9c, earth: 0x6a7280, earthD: 0x4a525e }),
    hemi: [0x7a9ab8, 0x1c2420, 1.12], moon: [0xd8e8ff, 1.4],
    mobs: { wolf: 2.2, spider: 1.4, slime: 1.4, golem: 1, toad: 1, brood: 1, wisp: 1 }, early: { wolf: 2, golem: 5 }, boss: ['thorn', 'jotun'],
    trees: [], stumps: 5, rocks: 50, tufts: 260, webs: 2,
  }));
  // Darkness only comes late: Gloomwood is floor 8 and Hollow Deep floor 10.
  DUNGEON.splice(0, DUNGEON.length, 'ashen', 'verdant', 'thaw', 'fen', 'oasis', 'dunes', 'frost', 'gloom', 'storm', 'deep', 'rift', 'crystal', 'ember');
}
Object.assign(LAND, {
  oasis: { zh: '綠洲', en: 'Oasis', dz: '沙海一側風系 +30%，綠洲一側毒系 +30%', de: 'Wind +30% on the sand half, poison +30% on the oasis half', ap: () => {} },
  thaw: { zh: '冬春交界', en: 'Thaw line', dz: '春林一側光系 +30%，冬雪一側冰系 +30%', de: 'Light +30% on the spring half, ice +30% on the winter half', ap: () => {} },
});
Object.assign(LAND_WX, { oasis: ['heat', 'fog', 'rain', 'night'], thaw: ['snow', 'clear', 'rain', 'night'] });
Object.assign(HAZARD, {
  oasis: { zh: '沙暴與泥沼', en: 'Sand and bog', dz: '沙海一側流沙，綠洲一側沼澤吞噬。', de: 'Shifting sand on the sand half, sinkholes on the oasis half.', warn: 2.4 },
  thaw: { zh: '雪崩與倒樹', en: 'Snow and timber', dz: '冬雪一側雪崩，春林一側古樹倒塌。', de: 'Avalanches on the winter half, falling trees on the spring half.', warn: 2.4 },
});
HZ_FN.oasis = HZ_FN.rift; HZ_FN.thaw = HZ_FN.rift;

// Each half is dressed from its own land's props.
function splitDress(X, sideA, sideB) {
  const { find, drop } = X;
  const side = p => (X.B.chD ? X.B.chD(p[0], p[1]) > 0 : splitK(p[0]) > .5);
  const onSide = (want, r, o) => { for (let k = 0; k < 14; k++) { const p = find(r, o); if (p && side(p) === want) return p; } return null; };
  const put = (want, build, r, o = {}) => { const p = onSide(want, r, o); if (p) drop(build, r, Object.assign({}, o, { at: p })); return p; };
  sideA(put.bind(null, false)); sideB(put.bind(null, true));
}
BIOME_DRESS.oasis = function (X) {
  const { B, rng } = X, cols = B.bio.strata.map(h => C(h));
  splitDress(X, put => {
    for (let k = 0; k < 10; k++) put(T => PROP.cactus(T, rng), .4, { far: .9 });
    for (let k = 0; k < 5; k++) { const hh = rng.range(2.2, 4.4); put(T => PROP.spire(T, rng, hh, cols), hh * .28, { far: 1.6, steep: true }); }
    for (let k = 0; k < 6; k++) put(T => PROP.jar(T, rng), .4, { far: 1.2 });
  }, put => {
    for (let k = 0; k < 9; k++) { const h = rng.range(3, 4.6); put(T => PROP.palm(T, rng, h), .5, { far: 1.0 }); }
    for (let k = 0; k < 18; k++) put(T => PROP.reeds(T, rng), .3, { far: .9, ao: null });
    for (let k = 0; k < 6; k++) put(T => PROP.shroom(T, rng), .35, { ao: null });
    for (let k = 0; k < 4; k++) { const h = rng.range(2.6, 4); put(T => PROP.willow(T, rng, h), .8, { far: 1.0 }); }
  });
};
BIOME_DRESS.thaw = function (X) {
  const { B, rng } = X, snow = BIOMES.find(b => b.key === 'frost').coverCol;
  splitDress(X, put => {
    for (let k = 0; k < 12; k++) { const h = rng.range(2.8, 5); put(T => PROP.tree(T, rng, h), .55, { far: 1.0 }); }
    for (let k = 0; k < 10; k++) put(T => PROP.shroom(T, rng), .35, { ao: null });
    for (let k = 0; k < 4; k++) put(T => PROP.log(T, rng), .9, { far: 1.2 });
  }, put => {
    for (let k = 0; k < 12; k++) { const h = rng.range(2.8, 5.2); put(T => PROP.pine(T, rng, h), .8, { far: 1.0 }); }
    for (let k = 0; k < 20; k++) { const r = rng.range(.5, 1.2); put(T => PROP.drift(T, rng, r, snow), r * .35, { roadMin: .5, ao: null, steep: true }); }
    for (let k = 0; k < 5; k++) put(T => PROP.crystal(T, rng, COL.ice || C(0x9fd8ff), .03), .5, { far: 1.1 });
  });
};
// The gorge between the two lands: a long bridge where the road crosses, a river of lava, sea water or
// ice far below, and broken rock along both rims.
function splitSeam(X) {
  const { B, rng } = X, H = X.H, k = B.bio.key, CH = B.chasm; if (!CH) return;
  const river = { rift: [[2.8, .8, .15], 1], oasis: [[.12, .32, .45], .05], thaw: [[.55, .75, .95], .25] }[k] || [[.1, .2, .3], 0];
  let lights = 0;
  for (let gx = -BH + .6; gx < BH - .5; gx += .8) for (let gz = -BH + .6; gz < BH - .5; gz += .8) {
    const d = Math.abs(B.chD(gx, gz)), cut = B.chCut(gx, gz);
    if (false) {
      const T = new Soup(); T.box(.95, .06, .95, 0, 0, 0, river[0], { l: L_PLAIN, emis: river[1], jit: 0 });
      if (rng() < .25) T.rock(rng.range(.2, .45), rr(-.3, .3), .08, rr(-.3, .3), mixC(COL.stoneD, [.08, .07, .07], .5));
      B.put(T, gx, gz, { y: CHD + .25, ry: 0, ao: null });
      if (k === 'rift' && lights < 6 && rng() < .1) { B.env.push({ x: gx, y: CHD + 1, z: gz, c: 0xff5a1e, I: 22, d: 9, flick: 1 }); lights++; }
    } else if (d > CHW + 1 && d < CHW + 1.6 && cut > .7 && rng() < .35 && B.dRoadAt(gx, gz) > ROAD_HALF + .5) {
      const R = new Soup(); R.rock(rng.range(.2, .45), 0, .1, 0, mixC(COL.stoneD, COL.stone, rng())); B.put(R, gx, gz, { ao: null });
    }
  }
  // The bridge: deck beams under the road, rails, piers down into the gorge and gate posts at both ends.
  const i = CH.i, x = B.px[i], z = B.pz[i], ang = Math.atan2(B.tz[i], B.tx[i]), y0 = B.py[i], T = new Soup(), wH = ROAD_HALF + .3, span = CHW + 1.8;
  const wood = k === 'oasis', mat = wood ? { l: L_WOOD } : { l: L_MASON }, c1 = wood ? COL.wood : COL.stoneL, c2 = wood ? COL.woodD : COL.stoneD;
  const yd = u => B.py[clamp(Math.round(i + u / PATH_STEP), 0, B.n - 1)] - y0;
  for (let u = -span; u <= span; u += .5) {
    const top = yd(u);
    T.box(.48, .22, wH * 2, u, top - .16, 0, wood ? (Math.round(u * 2) % 2 ? COL.wood : COL.woodD) : c2, mat);
    for (const sd of [-1, 1]) { T.box(.5, .12, .14, u, top + .55, sd * wH, c1, mat); if (Math.round(u * 2) % 2 === 0) T.box(.12, .6, .12, u, top + .25, sd * wH, c2, mat); }
  }
  for (const u of [-CHW * .45, CHW * .45]) for (const sd of [-1, 1]) { const top = yd(u) - .25, e = Math.sign(u) * (span - .4); T.seg([e, top - 2.6, sd * (wH - .2)], [u * .3, top, sd * (wH - .2)], .2, .16, c2, { l: wood ? L_WOOD : L_MASON, n: 5 }); }
  for (const u of [-span - .2, span + .2]) for (const sd of [-1, 1]) { const t = yd(u); T.box(.55, 1.8, .55, u, t + .7, sd * (wH + .1), c1, mat); T.box(.7, .15, .7, u, t + 1.65, sd * (wH + .1), c2, mat); }
  if (!wood) for (const sd of [-1, 1]) for (let k2 = 0; k2 <= 10; k2++) { const u = -span + k2 * span * .2, sag = .45 * (1 - (u / span) ** 2); T.box(.36, .05, .05, u, yd(u) + 1.45 - sag, sd * (wH + .1), COL.iron, { l: L_METAL }); }
  B.put(T, x, z, { y: y0, ry: -ang, ao: null });
  B.bridge2 = { x, z, y: y0 };
}
