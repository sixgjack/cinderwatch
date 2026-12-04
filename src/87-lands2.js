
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
// The open air between the two lands: one long bridge where the road crosses — deck planks under the
// road, parapets or rails on posts, a hanging chain (rope for timber), tall piers going down into the air with
// arches between them, abutments against both cliffs and gate posts at both ends. Stone for most lands,
// timber for the oasis.
function splitSeam(X) {
  const { B, rng } = X, k = B.bio.key, CH = B.chasm; if (!CH || !B.duo) return;
  const i = CH.i, x = B.px[i], z = B.pz[i], ang = Math.atan2(B.tz[i], B.tx[i]), y0 = B.py[i], T = new Soup(), wH = ROAD_HALF + .3;
  const air = (CH.i1 - CH.i0) / 2 * PATH_STEP + .3, span = air + 1.6;
  const wood = k === 'oasis', mat = wood ? { l: L_WOOD } : { l: L_MASON }, c1 = wood ? COL.wood : COL.stoneL, c2 = wood ? COL.woodD : COL.stoneD;
  const mc = () => wood ? (rng() < .5 ? COL.wood : COL.woodD) : mixC(COL.stoneD, COL.stoneL, rng() * .8);
  const yd = u => B.py[clamp(Math.round(i + u / PATH_STEP), 0, B.n - 1)] - y0;
  // Deck and parapet / rails.
  for (let u = -span; u <= span + .01; u += .5) {
    const top = yd(u);
    T.box(.52, .26, wH * 2, u, top - .17, 0, wood ? (Math.round(u * 2) % 2 ? COL.wood : COL.woodD) : c2, mat);
    T.box(.52, .5, wH * 2 + .3, u, top - .55, 0, mulC(c2, .85), mat);
    for (const sd of [-1, 1]) {
      if (wood) { T.box(.52, .1, .12, u, top + .62, sd * wH, c1, mat); T.box(.52, .08, .1, u, top + .3, sd * wH, c2, mat); if (Math.round(u * 2) % 2 === 0) T.box(.13, .72, .13, u, top + .3, sd * wH, c2, mat); }
      else { T.box(.52, .5, .3, u, top + .2, sd * (wH + .05), mc(), mat); if (Math.round(u * 2) % 2 === 0) T.box(.3, .14, .36, u, top + .52, sd * (wH + .05), mc(), mat); }
    }
  }
  // Piers: tall columns from under the deck down into the air, ending in broken rock; arches between them.
  const np = Math.max(2, Math.round(air / 4.2)), piers = [];
  for (let q = 0; q < np; q++) piers.push(-air + (q + 1) * 2 * air / (np + 1));
  const pierH = 15, pw = wood ? .5 : 1.2;
  for (const u of piers) {
    const top = yd(u) - .8, bot = top - pierH;
    if (wood) {
      for (const sd of [-1, 1]) for (const du of [-.45, .45]) T.box(.36, pierH, .36, u + du, top - pierH / 2, sd * (wH - .3), mc(), mat);
      for (let y = top - 1.2; y > bot + 1; y -= 2.6) for (const sd of [-1, 1]) { T.seg([u - .45, y, sd * (wH - .3)], [u + .45, y - 2.4, sd * (wH - .3)], .09, .09, COL.woodD, { l: L_WOOD, n: 4 }); T.seg([u + .45, y, sd * (wH - .3)], [u - .45, y - 2.4, sd * (wH - .3)], .09, .09, COL.woodD, { l: L_WOOD, n: 4 }); }
      for (let y = top - .2; y > bot; y -= 2.6) T.box(1.3, .22, wH * 2, u, y, 0, COL.woodD, mat);
    } else {
      for (let y = top, kk = 0; y > bot; y -= 1.0, kk++) { const t = (top - y) / pierH, wv = pw * (1 + .5 * t); T.box(wv, 1.02, wH * 2 + .1 + .5 * t, u, y - .5, 0, kk % 3 ? c2 : mulC(c1, .85), mat); }
      T.box(pw + .5, .3, wH * 2 + .6, u, top - .1, 0, c1, mat);
    }
    T.cone(wood ? 1.0 : 1.5, 3.2, u, bot - 1.4, 0, mulC(COL.stoneD, .7), { n: 6, l: L_ROCK, r: [PI, rng() * 3, 0] });
    T.rock(wood ? .9 : 1.3, u, bot, 0, mixC(COL.stoneD, COL.stone, .4), { sq: .7 });
  }
  if (!wood) {
    const ends = [-air - .2].concat(piers, [air + .2]);
    for (let q = 0; q < ends.length - 1; q++) {
      const a0 = ends[q] + (q ? pw / 2 : 0), a1 = ends[q + 1] - (q < ends.length - 2 ? pw / 2 : 0), mid = (a0 + a1) / 2, hw = (a1 - a0) / 2, top = yd(mid) - .8;
      for (let kk = 0; kk <= 8; kk++) { const th = PI * kk / 8, u = mid + Math.cos(th) * hw, y = top - hw * .9 + Math.sin(th) * hw * .9; for (const sd of [-1, 1]) T.box(.5, .3, .4, u, y, sd * (wH - .1), COL.stoneL, { l: L_MASON, r: [0, 0, th - HPI] }); }
    }
  } else for (const e of [-1, 1]) for (const sd of [-1, 1]) T.seg([e * (air + .1), yd(e * air) - 3.4, sd * (wH - .3)], [e * (air - 2.2), yd(e * (air - 2.2)) - .8, sd * (wH - .3)], .15, .12, COL.woodD, { l: L_WOOD, n: 5 });
  // Abutments against both cliffs, gate posts at both ends, and a hanging chain or rope along each side.
  for (const e of [-1, 1]) { const u = e * (air + .2), t = yd(u); T.box(1.0, 3.2, wH * 2 + .8, u + e * .1, t - 2.0, 0, c2, mat); }
  for (const u of [-span - .2, span + .2]) for (const sd of [-1, 1]) { const t = yd(u); T.box(.6, 2.0, .6, u, t + .8, sd * (wH + .15), c1, mat); T.box(.76, .16, .76, u, t + 1.86, sd * (wH + .15), c2, mat); if (!wood) T.cone(.22, .3, u, t + 2.08, sd * (wH + .15), c2, { n: 4, l: L_ROCK }); }
  const nk = Math.max(10, Math.round(span * 2.4));
  for (const sd of [-1, 1]) for (let k2 = 0; k2 < nk; k2++) { const u = -span + (k2 + .5) * span * 2 / nk, sag = .75 * (1 - (u / span) ** 2); T.box(span * 2 / nk + .03, .05, .05, u, yd(u) + 1.7 - sag, sd * (wH + .15), wood ? COL.woodL || COL.wood : COL.iron, { l: wood ? L_WOOD : L_METAL }); }
  B.put(T, x, z, { y: y0, ry: -ang, ao: null });
  B.bridge2 = { x, z, y: y0 };
}
