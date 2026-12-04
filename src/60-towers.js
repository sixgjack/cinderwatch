
const G = {
  B: null, t: 0, gold: 0, lives: 20, maxLives: 20, wave: 0, slain: 0, level: 0, run: 1,
  towers: [], mons: [], men: [], arrows: [], shells: [], stuck: [], hbars: [], phase: 'play',
};
const TOWER = {
  archer: { name: 'Archer tower', short: 'Archers', icon: 'archer', cost: [70, 90, 140], range: [6.2, 6.8, 7.4], dmg: [9, 11, 14], rate: [.85, .78, .7], n: [1, 2, 3], air: true, ground: true, light: [80, 105, 140], desc: ['Fast flaming arrows.', 'Can hit flyers.'] },
  bombard: { name: 'Bombard', short: 'Bombard', icon: 'bombard', cost: [120, 130, 190], range: [7.4, 8.0, 8.6], minRange: 2.3, dmg: [36, 60, 98], splash: [1.55, 1.8, 2.1], rate: [2.9, 2.7, 2.5], air: false, ground: true, light: [50, 62, 80], desc: ['Slow shells that burst.', 'Ground targets only.'] },
  spire: { name: 'Storm spire', short: 'Spire', icon: 'spire', cost: [110, 120, 180], range: [5.5, 6.0, 6.5], dmg: [17, 25, 35], jumps: [3, 4, 6], rate: [2.3, 2.1, 1.9], slow: [.36, .42, .48], slowT: [1.3, 1.5, 1.7], air: true, ground: true, light: [16, 20, 26], desc: ['Chain lightning that slows.', 'Can hit flyers.'] },
  guard: { name: 'Guard post', short: 'Guards', icon: 'guard', cost: [80, 90, 150], range: [3.4, 3.7, 4.0], n: [2, 3, 3], hp: [62, 90, 135], dmg: [7, 10, 15], rate: [7, 6, 5], air: false, ground: true, light: [55, 70, 90], desc: ['Footmen who block', 'and duel on the road.'] },
  frost: { name: 'Frost obelisk', short: 'Frost', icon: 'frost', cost: [100, 110, 170], range: [4.6, 5.0, 5.5], dmg: [3, 5, 8], rate: [1.6, 1.45, 1.3], slow: [.3, .38, .46], slowT: [1.6, 1.8, 2.0], air: true, ground: true, light: [30, 38, 48], desc: ['Cold pulses slow', 'everything in range.'] },
  ballista: { name: 'Ballista', short: 'Ballista', icon: 'ballista', cost: [130, 140, 200], range: [9.0, 9.8, 10.6], dmg: [44, 70, 110], rate: [3.2, 3.0, 2.7], pierce: [3, 5, 8], air: false, ground: true, light: [45, 55, 70], desc: ['Long bolts pierce a line', 'and ignore armour.'] },
  altar: { name: 'Fire altar', short: 'Altar', icon: 'altar', cost: [110, 120, 180], range: [3.6, 3.9, 4.2], dmg: [6, 9, 14], rate: [1.1, 1.0, .9], air: false, ground: true, light: [90, 120, 150], desc: ['Sprays fire that keeps', 'monsters burning.'] },
  banner: { name: 'War banner', short: 'Banner', icon: 'banner', cost: [120, 130, 190], range: [6.4, 7.3, 8.2], aura: [.15, .22, .3], air: false, ground: false, light: [50, 60, 75], desc: ['Towers nearby hit', 'harder and faster.'] },
  // Round 6: mechanics from the old tower-defense plans (sniper, stun, stacking poison, ramping beam,
  // push-back), rebuilt with their own names and models.
  marksman: { name: "Hawk's nest", short: 'Hawk', icon: 'marksman', cost: [150, 160, 230], range: [10, 11, 12], dmg: [55, 90, 145], rate: [3.4, 3.1, 2.8], air: true, ground: true, light: [40, 50, 60], desc: ['Snipes the toughest monster', 'in range; double vs the weak.'] },
  bell: { name: 'Thunder bell', short: 'Bell', icon: 'bell', cost: [120, 130, 190], range: [3.8, 4.2, 4.6], dmg: [10, 16, 24], rate: [4.2, 3.8, 3.4], stun: [.7, .9, 1.2], air: false, ground: true, light: [40, 48, 58], desc: ['Its toll stuns monsters', 'on the road nearby.'] },
  cauldron: { name: 'Plague cauldron', short: 'Cauldron', icon: 'cauldron', cost: [110, 120, 180], range: [6.0, 6.5, 7.0], minRange: 1.5, dmg: [5, 8, 12], rate: [2.6, 2.4, 2.2], pool: [1.4, 1.6, 1.9], air: false, ground: true, light: [40, 50, 60], desc: ['Lobs poison that stacks', 'up to three times.'] },
  prism: { name: 'Sun prism', short: 'Prism', icon: 'prism', cost: [140, 150, 220], range: [5.5, 6.0, 6.5], dmg: [10, 16, 24], ramp: [3, 3.5, 4], air: true, ground: true, light: [50, 65, 80], desc: ['A beam that burns hotter', 'the longer it holds on.'] },
  gale: { name: 'Gale shrine', short: 'Gale', icon: 'gale', cost: [110, 120, 180], range: [4.4, 4.8, 5.2], dmg: [6, 10, 15], rate: [5, 4.5, 4], push: [1.6, 2.1, 2.6], air: false, ground: true, light: [30, 38, 48], desc: ['Gusts blow monsters', 'back along the road.'] },
};
const TOWER_KINDS = ['archer', 'bombard', 'spire', 'guard'];
const ALL_KINDS = ['archer', 'bombard', 'spire', 'guard', 'frost', 'ballista', 'altar', 'banner', 'marksman', 'bell', 'cauldron', 'prism', 'gale'];

// Six hand-built looks per tower kind (level 0..5 = LV1..LV6). Each kind grows along its own story:
// its weapon gets bigger or doubles, its housing changes material (wood, stone, iron, brass, gold).
const BP1 = {};
const bpArc = (S, x, z, y0, y1, bow, out, r, c, l, n = 6) => { let p = [x, y0, z]; for (let i = 1; i <= n; i++) { const t = i / n, q = [x + out * Math.sin(t * PI) * bow, lerp(y0, y1, t), z]; S.seg(p, q, r, r, c, { l, n: 4 }); p = q; } };
const bpRoofSq = (S, hw, h, y, c, l) => S.cone(hw * 1.42, h, 0, y + h / 2, 0, c, { n: 4, l, r: [0, PI / 4, 0] });
// Archer tower: a lone platform grows into a two-deck greatbow tower.
BP1.archer = X => {
  const { piece, L, lvl, mounts, w, wd, wl, st, sdk, sl, iron, rng, corners, brazier } = X;
  const H = [1.6, 2.0, 2.3, 2.55, 2.65, 2.7][L], bH = [.16, .3, 1.0, 1.7, 1.9, 2.05][L], W = [.64, .74, .8, .84, .88, .92][L], bs = [.44, .52, .58, .64, .7, .78][L];
  const trim = [wd, wd, iron, COL.ironL, COL.brass, COL.gold][L], hoard = L >= 4;
  piece('base', 0, S => {
    if (L === 0) { S.box(1.25, .16, 1.25, 0, .08, 0, sdk, { l: L_MASON }); for (const [a, b] of corners) S.rock(.2, a * .56, .14, b * .56, mixC(sdk, sl, rng()), { d: 0 }); return; }
    S.box(1.7, .3, 1.7, 0, .15, 0, sdk, { l: L_MASON });
    if (L === 1) { for (const [a, b] of corners) S.box(.3, .3, .3, a * .58, .42, b * .58, sl, { l: L_MASON }); return; }
    const tw = L >= 3 ? .86 : .92;
    S.cyl(1.0, bH - .3, 0, .3 + (bH - .3) / 2, 0, L >= 5 ? sl : st, { n: 4, l: L_MASON, rt: tw, r: [0, PI / 4, 0] });
    S.box(.3, .55, .06, 0, .58, .69, COL.black, { jit: 0 });
    for (let y = 1.0; y < bH - .2; y += .6) for (const sg of [-1, 1]) S.box(.06, .3, .1, sg * .66, y, 0, COL.black, { jit: 0 });
    if (L >= 3) for (const u of L >= 4 ? [.4, .98] : [.98]) { const y = .3 + u * (bH - .3), h2 = lerp(1, tw, u) * .7072; S.box(h2 * 2 + .08, .1, h2 * 2 + .08, 0, y, 0, trim, { l: L >= 4 ? L_METAL : L_MASON, rough: .4 }); }
  });
  if (L >= 3) piece('gallery', 1, S => {
    // Lower firing ledge on the stone body: a second deck with its own rail.
    const y = bH + .04, g = .95;
    S.box(g * 2, .1, g * 2, 0, y, 0, w, { l: L_WOOD });
    for (const [a, b] of corners) S.seg([a * .66, y - .5, b * .66], [a * g, y - .04, b * g], .04, .04, wd, { l: L_WOOD, n: 4 });
    for (let k = 0; k < 4; k++) { const ang = k * HPI, cs = Math.cos(ang), sn = Math.sin(ang); for (let j = 0; j < 4; j++) { const u = (j - 1.5) * .46; S.box(.36, .3, .05, u * cs + g * sn, y + .2, -u * sn + g * cs, (j & 1) ? w : wl, { l: L_WOOD, r: [0, ang, 0] }); } }
    for (const sg of [-1, 1]) for (let q = 0; q < 5; q++) S.seg([sg * .9 + (q - 2) * .025, y + .05, -.5 + q * .05], [sg * .92 + (q - 2) * .03, y + .62, -.52 + q * .06], .012, .012, wl, { n: 3, l: L_WOOD });
  });
  piece('posts', 2, S => {
    const y0 = L >= 3 ? bH + .1 : bH, r0 = L >= 3 ? W - .1 : L >= 2 ? .62 : .55;
    for (const [a, b] of corners) S.seg([a * r0, y0, b * r0], [a * (W - .1), H, b * (W - .1)], L >= 4 ? .1 : .085, .075, L >= 5 ? sdk : wd, { l: L >= 5 ? L_MASON : L_WOOD });
    if (!hoard) for (let k = 0; k < 4; k++) { const [a, b] = corners[k], [c, d] = corners[(k + 1) % 4]; S.seg([a * r0, y0 + .1, b * r0], [c * (W - .12), H - .15, d * (W - .12)], .035, .035, w, { l: L_WOOD, n: 4 }); S.seg([c * r0, y0 + .1, d * r0], [a * (W - .12), H - .15, b * (W - .12)], .035, .035, wl, { l: L_WOOD, n: 4 }); }
    else {
      // Enclosed upper storey: plank hoarding (LV5) or dressed stone with brass bands (LV6).
      const hh = H - y0, hw = W - .1;
      S.box(hw * 2, hh, hw * 2, 0, y0 + hh / 2, 0, L >= 5 ? st : wl, { l: L >= 5 ? L_MASON : L_WOOD, jit: .03 });
      for (const sg of [-1, 1]) { S.box(.08, .36, .12, sg * (hw + .01), y0 + hh * .55, 0, COL.black, { jit: 0 }); S.box(.1, .36, .08, .2 * sg, y0 + hh * .55, hw + .01, COL.black, { jit: 0 }); }
      S.box(hw * 2 + .1, .08, hw * 2 + .1, 0, y0 + .04, 0, trim, { l: L_METAL, rough: .4 });
    }
  });
  piece('deck', 3, S => {
    S.box(W * 2 + .16, .1, W * 2 + .16, 0, H + .05, 0, w, { l: L_WOOD });
    for (const sg of [-1, 1]) { S.box(W * 2 + .3, .09, .1, 0, H - .04, sg * (W - .1), wd, { l: L_WOOD }); S.box(.1, .09, W * 2 + .3, sg * (W - .1), H - .04, 0, wd, { l: L_WOOD }); }
    if (L >= 1) for (const [a, b] of corners) S.seg([a * (W - .1), H - .55, b * (W - .1)], [a * (W + .06), H - .02, b * (W + .06)], .04, .04, wd, { l: L_WOOD, n: 4 });
  });
  piece('rail', 4, S => {
    const y0 = H + .1, rc = L >= 5 ? sl : w, rc2 = L >= 5 ? st : wl, ly = L >= 5 ? L_MASON : L_WOOD;
    for (let k = 0; k < 4; k++) {
      const ang = k * HPI, cs = Math.cos(ang), sn = Math.sin(ang);
      for (let j = 0; j < 5; j++) {
        if (k === 2 && (j === 1 || j === 2)) continue;
        const u = (j - 2) * W * .42, hh = L === 0 ? .3 : (j & 1) ? .34 : .5, x = u * cs + (W + .02) * sn, z = -u * sn + (W + .02) * cs;
        S.box(W * .4, hh, .06, x, y0 + hh / 2, z, (j & 1) ? rc : rc2, { l: ly, r: [0, ang, 0] });
      }
    }
    for (const [a, b] of corners) S.box(.1, L === 0 ? .4 : .66, .1, a * (W + .02), y0 + (L === 0 ? .2 : .33), b * (W + .02), wd, { l: L_WOOD });
    // Shields hung on the rail: wicker, iron, red, blue, brass, gold.
    if (L >= 1) { const sc = [null, COL.thatch, COL.ironL, COL.clothR, COL.clothB, COL.gold][L], us = L >= 3 ? [-.5, 0, .5] : [-.35, .35]; for (const u of us) { S.cyl(.2, .04, u, y0 + .22, W + .08, sc, { n: 8, r: [HPI, 0, 0], l: L >= 2 ? L_METAL : L_WOOD }); S.sph(.05, u, y0 + .22, W + .11, trim, { l: L_METAL, w: 5, h: 3, smooth: false }); } }
  });
  if (L <= 3) piece('ladder', 5, S => {
    const y0 = L >= 3 ? bH + .1 : 0, zb = L >= 3 ? -.95 : -W - .5;
    for (const sg of [-1, 1]) S.seg([sg * .17, y0, zb], [sg * .17, H + .15, -W - .06], .035, .035, wd, { l: L_WOOD, n: 4 });
    for (let y = y0 + .3; y < H; y += .34) { const u = (y - y0) / (H + .15 - y0); S.box(.36, .04, .05, 0, y, lerp(zb, -W - .06, u), wl, { l: L_WOOD }); }
  });
  const bx = -W + .34, bz = -W + .36, by = H + .1;
  piece('brazier', 6, S => brazier(S, bx, by, bz, bs));
  // The crown of the tower: nothing, a pennant, a shingled roof, a war-mast, a conical roof, a gilded spire with greatbows.
  let top = H + 1.0;
  if (L === 1 || L === 3) piece('flag', 7, S => { const fx = W - .08, fz = -W + .08, fh = L === 3 ? 1.95 : 1.7; S.seg([fx, H + .1, fz], [fx, H + fh, fz], .04, .028, wd, { l: L_WOOD, n: 4 }); const T = new Soup(); clothPanel(T, { x0: 0, x1: L === 3 ? .8 : .6, yTop: 0, len: L === 3 ? .55 : .36, z: 0, col: COL.clothR, col2: L === 3 ? mulC(COL.gold, .7) : null, rng, nx: 3, ny: 2, rag: 0, sway: 1.2 }); S.merge(T, { p: [fx + .02, H + fh - .05, fz], ao: null }); top = H + fh; });
  if (L === 2 || L >= 4) piece('roof', 7, S => {
    // A small cap on a central mast, so the archers stay in view: thatch, slate with brass, a red-and-gold spire.
    const ry = H + 1.25, cr = [0, 0, .55, 0, .6, .5][L];
    S.seg([0, H + .1, 0], [0, ry + .05, 0], .05, .045, L >= 5 ? COL.gold : wd, { l: L >= 5 ? L_METAL : L_WOOD, n: 5 });
    for (let k = 0; k < 4; k++) { const a = k * HPI + PI / 4; S.seg([0, ry - .35, 0], [Math.cos(a) * cr * .8, ry + .02, Math.sin(a) * cr * .8], .025, .02, L >= 5 ? COL.gold : wd, { l: L_WOOD, n: 3 }); }
    if (L === 2) { S.cone(cr, .5, 0, ry + .25, 0, COL.thatch, { n: 6, l: L_THATCH }); top = ry + .5; }
    else if (L === 4) { S.cone(cr, .55, 0, ry + .27, 0, COL.slate, { n: 8, l: L_SLATE }); S.cyl(cr + .03, .06, 0, ry + .02, 0, COL.brass, { n: 8, l: L_METAL }); S.sph(.06, 0, ry + .6, 0, COL.brass, { l: L_METAL, w: 6, h: 4, smooth: false }); top = ry + .65; }
    else { S.cyl(cr + .05, .1, 0, ry + .05, 0, COL.gold, { n: 8, l: L_METAL, rough: .35 }); S.cone(cr, .55, 0, ry + .37, 0, COL.clothR, { n: 8, l: L_CLOTH }); S.seg([0, ry + .62, 0], [0, ry + .72, 0], .025, .02, COL.gold, { l: L_METAL, n: 4 }); S.cone(.06, .14, 0, ry + .78, 0, COL.gold, { n: 4, l: L_METAL }); top = ry + .85; }
  });
  if (L >= 5) piece('greatbows', 8, S => {
    // Two gilded greatbows stand on the deck rail, taller than the archers.
    for (const sg of [-1, 1]) { const x = sg * (W + .1); bpArc(S, x, 0, H - .65, H + 1.25, .36, sg, .08, COL.gold, L_METAL, 8); S.seg([x, H - .65, 0], [x, H + 1.25, 0], .012, .012, COL.bone, { n: 3 }); S.seg([x + sg * .2, H + .3, -.35], [x + sg * .2, H + .3, .45], .02, .02, COL.woodL, { n: 3 }); S.cone(.05, .14, x + sg * .2, H + .3, .5, COL.gold, { n: 4, l: L_METAL, r: [HPI, 0, 0] }); }
  });
  mounts.flame = [bx, by + bs * .7, bz]; mounts.flameSize = bs; mounts.top = Math.max(top, H + 1.2);
  mounts.archers = [[[.12, H + .1, .28]], [[-.3, H + .1, .42], [.42, H + .1, .1]], [[-.35, H + .1, .5], [.5, H + .1, .3], [.25, H + .1, -.4]]][lvl];
};
// Bombard: a mortar on a cart becomes a siege cannon on a turntable. The gun itself is built in makeGun.
BP1.bombard = X => {
  const { piece, L, mounts, w, wd, wl, st, sdk, sl, iron, rng, corners } = X;
  const H = [.62, .85, 1.05, 1.15, 1.25, 1.35][L], Rr = [.85, .98, 1.04, 1.08, 1.1, 1.12][L];
  piece('bed', 0, S => {
    if (L === 0) {
      S.box(1.45, .14, 1.25, 0, H - .07, 0, w, { l: L_WOOD }); for (const sg of [-1, 1]) S.box(.12, .14, 1.35, sg * .55, H - .2, 0, wd, { l: L_WOOD });
      for (const [a, b] of corners) { S.cyl(.3, .1, a * .78, .3, b * .42, wd, { n: 10, r: [0, 0, HPI], l: L_WOOD }); S.cyl(.08, .14, a * .78, .3, b * .42, iron, { n: 6, r: [0, 0, HPI], l: L_METAL }); }
      for (const sg of [-1, 1]) S.seg([-.8, .3, sg * .42], [.8, .3, sg * .42], .04, .04, iron, { l: L_METAL, n: 4 });
      S.seg([0, H - .1, -.6], [0, .2, -1.3], .05, .04, wd, { l: L_WOOD, n: 4 }); return;
    }
    S.cyl(Rr + .2, .24, 0, .12, 0, sdk, { n: L >= 3 ? 8 : 10, l: L_MASON });
    S.cyl(Rr, H - .24, 0, .24 + (H - .24) / 2, 0, L >= 3 ? sdk : st, { n: L >= 3 ? 8 : 10, l: L_MASON, rt: .95, jit: .03 });
    if (L >= 3) for (let k = 0; k < 8; k++) { const a = (k + .5) / 8 * TAU; S.box(.5, H * .5, .05, Math.cos(a) * Rr * .94, .24 + H * .35, Math.sin(a) * Rr * .94, iron, { l: L_METAL, rough: .5, r: [0, -a + HPI, 0] }); }
    for (const y of L >= 3 ? [.3, H - .08] : L === 2 ? [H * .6] : []) S.cyl(Rr * .97 + .03, .07, 0, y, 0, L >= 4 ? COL.brass : iron, { n: L >= 3 ? 8 : 10, l: L_METAL, rough: .5 });
    S.cyl(Rr * .9, .08, 0, H + .02, 0, L >= 4 ? sl : w, { n: L >= 3 ? 8 : 10, l: L >= 4 ? L_MASON : L_WOOD });
  });
  if (L === 2 || L === 3) piece('gabions', 1, S => {
    // Wicker gabions (LV3) and iron mantlets (LV4) round the gun.
    for (let k = 0; k < 7; k++) { const a = (k + .5) / 8 * TAU + HPI + .4; if (L === 2) { S.cyl(.17, .36, Math.cos(a) * Rr * .9, H + .2, Math.sin(a) * Rr * .9, COL.thatch, { n: 7, l: L_THATCH }); S.cyl(.18, .04, Math.cos(a) * Rr * .9, H + .36, Math.sin(a) * Rr * .9, wd, { n: 7, l: L_WOOD }); } else S.box(.42, .4, .07, Math.cos(a) * Rr * .92, H + .2, Math.sin(a) * Rr * .92, iron, { l: L_METAL, rough: .5, r: [0, -a + HPI, -.12] }); }
  });
  piece('ammo', 2, S => {
    const pile = (x, z, n) => { const c = mulC(iron, .8); for (let i = 0; i < n; i++) for (let j = 0; j < n - i; j++) S.sph(.085, x + (j - (n - i - 1) / 2) * .17, H + .1 + i * .14, z + i * .05, c, { l: L_METAL, w: 5, h: 3, smooth: false }); };
    if (L === 0) { pile(.35, -.35, 2); return; }
    pile(-.45, -.55, L >= 2 ? 3 : 2); if (L >= 2) pile(.5, -.5, 2);
    if (L >= 1) PROP.barrel(S, .62, H, .3, .7, rng); if (L >= 3) PROP.barrel(S, -.66, H, .3, .7, rng);
  });
  if (L >= 5) piece('turntable', 3, S => {
    S.cyl(.66, .1, 0, H + .07, 0, iron, { n: 12, l: L_METAL, rough: .4 }); S.cyl(.7, .05, 0, H + .1, 0, COL.brass, { n: 12, l: L_METAL, rough: .35 });
    for (let k = 0; k < 12; k++) { const a = k / 12 * TAU; S.box(.08, .08, .1, Math.cos(a) * .73, H + .06, Math.sin(a) * .73, COL.ironL, { l: L_METAL, r: [0, -a, 0] }); }
  });
  if (L >= 5) piece('stacks', 4, S => {
    for (const sg of [-1, 1]) { const x = sg * .62, z = -.62; S.cyl(.13, 1.7, x, H + .85, z, iron, { n: 8, l: L_METAL, rt: .85, rough: .5 }); S.cyl(.17, .12, x, H + 1.7, z, COL.brass, { n: 8, l: L_METAL }); S.cyl(.1, .04, x, H + 1.77, z, COL.ember, { n: 8, emis: .9, jit: 0 }); for (const y of [.5, 1.1]) S.cyl(.145, .06, x, H + y, z, COL.brass, { n: 8, l: L_METAL }); }
  });
  const lx = L === 0 ? .62 : -Rr * .78, lz = L === 0 ? .5 : .2, lh = H + [.9, 1.1, 1.2, 1.25, 1.3, 1.35][L], two = L >= 4;
  piece('lantern', 6, S => {
    for (const sg of two ? [-1, 1] : [1]) {
      const x = lx * sg;
      S.seg([x, H + .05, lz], [x, lh, lz], .04, .035, L >= 4 ? COL.brass : iron, { l: L_METAL, n: 4 }); S.seg([x, lh, lz], [x, lh, lz + .32], .03, .03, iron, { l: L_METAL, n: 4 });
      S.box(.2, .05, .2, x, lh - .08, lz + .32, iron, { l: L_METAL }); S.box(.16, .2, .16, x, lh - .22, lz + .32, COL.ember, { emis: .8, jit: 0 }); S.box(.2, .04, .2, x, lh - .34, lz + .32, iron, { l: L_METAL });
    }
  });
  mounts.flame = [lx, lh - .3, lz + .32]; mounts.flameSize = .24 + L * .025; mounts.flame2 = two ? [-lx, lh - .3, lz + .32] : null;
  mounts.gun = [0, H + (L >= 5 ? .12 : .02), .05]; mounts.gunLen = [.8, .95, 1.1, 1.22, 1.32, 1.42][L]; mounts.gunR = [.15, .16, .18, .2, .22, .235][L]; mounts.gunStyle = L;
  mounts.top = L >= 5 ? H + 1.8 : lh + .08;
};
// Storm spire: a rough standing stone becomes a brass tesla crown.
BP1.spire = X => {
  const { piece, L, mounts, sdk, sl, iron, rng, corners } = X;
  const H = [2.1, 2.5, 2.8, 3.0, 3.15, 3.3][L], bas = COL.basalt, basL = COL.basaltL, cu = C(0x8a5a3a), met = [cu, cu, cu, iron, COL.brass, COL.gold][L];
  piece('plinth', 0, S => {
    if (L === 0) { S.cyl(.9, .18, 0, .09, 0, basL, { n: 7, l: L_ROCK }); for (let k = 0; k < 5; k++) { const a = k / 5 * TAU + .3; S.rock(.2, Math.cos(a) * .72, .2, Math.sin(a) * .72, mixC(bas, basL, rng()), { d: 0 }); } return; }
    S.box(1.55, .22, 1.55, 0, .11, 0, basL, { l: L_ROCK }); S.box(1.18, .2, 1.18, 0, .32, 0, bas, { l: L_ROCK });
    if (L >= 2) for (const [a, b] of corners) {
      // Conductor rods round the base, taller and brighter each level.
      const x = a * .66, z = b * .66, rh = .7 + L * .14; S.seg([x, .4, z], [x, .4 + rh, z], .035, .03, met, { l: L_METAL, n: 4 });
      S.sph(.07 + L * .01, x, .44 + rh, z, L >= 4 ? COL.crystal : met, { l: L >= 4 ? L_PLAIN : L_METAL, w: 6, h: 4, smooth: false, emis: L >= 4 ? .7 : 0 });
    }
  });
  piece('shaft', 1, S => {
    if (L === 0) { S.cyl(.5, H - .2, 0, .2 + (H - .2) / 2, 0, bas, { n: 5, l: L_ROCK, rt: .45, jit: .05 }); for (let k = 0; k < 3; k++) S.box(.06, .24, .02, Math.sin(k * 2.1) * .34, .8 + k * .38, Math.cos(k * 2.1) * .34, COL.crystal, { emis: .5, jit: 0, r: [0, k * 2.1, .2] }); S.seg([.2, .4, .3], [.08, H + .1, .12], .02, .015, cu, { l: L_METAL, n: 3 }); return; }
    const fork = L >= 3, sh = fork ? H * .62 : H;
    S.cyl(.62, sh - .42, 0, .42 + (sh - .42) / 2, 0, bas, { n: 4, l: L_ROCK, rt: fork ? .7 : .52, r: [0, PI / 4, 0], jit: .03 });
    for (let k = 0; k < 4; k++) { const a = k * HPI, n = 2 + L; for (let j = 0; j < n; j++) { const u = (j + .7) / (n + .6), y = .42 + u * (sh - .42), rr2 = lerp(.62, fork ? .43 : .32, u) * .7072 + .012; S.box(.07, .2, .02, Math.sin(a) * rr2, y, Math.cos(a) * rr2, COL.crystal, { emis: .5, jit: 0, r: [-.12, a, 0], ro: 'YXZ' }); } }
    if (fork) {
      // The shaft splits into prongs: two (LV4), then three metal-clad prongs (LV5, LV6).
      const n = L >= 4 ? 3 : 2, sp = L >= 4 ? .42 : .4;
      for (let k = 0; k < n; k++) { const a = k / n * TAU + (n === 2 ? 0 : HPI), cs = Math.cos(a), sn = Math.sin(a); S.seg([cs * .12, sh - .05, sn * .12], [cs * sp, H - .25, sn * sp], .13, .1, bas, { l: L_ROCK, n: 4 }); S.seg([cs * sp, H - .25, sn * sp], [cs * sp * .75, H + .55, sn * sp * .75], .1, .02, L >= 4 ? met : basL, { l: L >= 4 ? L_METAL : L_ROCK, n: 4 }); S.sph(.06, cs * sp * .75, H + .56, sn * sp * .75, COL.crystal, { emis: .8, jit: 0, w: 5, h: 3, smooth: false }); }
    }
  });
  if (L >= 1 && L <= 2) piece('bands', 2, S => { for (const u of L === 2 ? [.3, .58, .82] : [.45, .78]) S.cyl(lerp(.62, .32, u) + .03, .09, 0, .42 + u * (H - .42), 0, cu, { n: 4, l: L_METAL, r: [0, PI / 4, 0], rough: .45 }); });
  if (L >= 4) piece('coils', 2, S => {
    // Tesla coil discs stacked up the shaft.
    const sh = H * .62, n = L >= 5 ? 4 : 3; for (let j = 0; j < n; j++) { const y = .75 + j * (sh - .9) / (n - 1); S.cyl(.66 - j * .06, .07, 0, y, 0, met, { n: 12, l: L_METAL, rough: .35 }); S.cyl(.6 - j * .06, .03, 0, y + .05, 0, COL.crystal, { n: 12, emis: .35, jit: 0 }); }
  });
  if (L <= 2) piece('claws', 3, S => { const n = L === 0 ? 3 : 4; for (let k = 0; k < n; k++) { const a = k / n * TAU + PI / 4, cs = Math.cos(a), sn = Math.sin(a); S.seg([cs * .2, H - .12, sn * .2], [cs * .44, H + .26, sn * .44], .06, .045, basL, { l: L_ROCK, n: 4 }); S.seg([cs * .44, H + .26, sn * .44], [cs * .26, H + .7, sn * .26], .045, .012, L ? cu : basL, { l: L ? L_METAL : L_ROCK, n: 4 }); } S.cyl(.32, .12, 0, H - .02, 0, basL, { n: 4, l: L_ROCK, r: [0, PI / 4, 0] }); });
  const cs = [.17, .2, .23, .25, .28, .32][L];
  mounts.crystal = [0, H + .42, 0]; mounts.crystalS = cs; mounts.shards = [0, 1, 2, 3, 4, 6][L]; mounts.rings = L >= 5; mounts.top = H + .45 + cs * 1.9; mounts.flame = null; mounts.lightAt = [0, H + .45, 0];
};
// Frost obelisk: a rimed stone becomes a throne of ice spires.
BP1.frost = X => {
  const { piece, L, mounts, st, sdk, sl, rng, corners } = X;
  const H = [1.6, 2.0, 2.3, 2.5, 2.65, 2.8][L], ice = COL.ice, iceL = mixC(COL.ice, COL.snow, .5), silver = mulC(COL.steel, 1.2);
  piece('plinth', 0, S => {
    if (L === 0) { S.cyl(.85, .16, 0, .08, 0, sdk, { n: 7, l: L_MASON }); for (let k = 0; k < 4; k++) { const a = k * 1.7; S.cyl(.22, .03, Math.cos(a) * .55, .17, Math.sin(a) * .55, COL.snow, { n: 6, jit: 0 }); } return; }
    S.box(1.5, .22, 1.5, 0, .11, 0, sdk, { l: L_MASON }); S.box(1.15, .2, 1.15, 0, .32, 0, L >= 4 ? iceL : sl, { l: L >= 4 ? L_ROCK : L_MASON, emis: L >= 4 ? .08 : 0 });
    if (L >= 2) for (const [a, b] of corners) S.cone(.14 + L * .02, .4 + L * .14, a * .6, .42 + (.4 + L * .14) / 2, b * .6, ice, { n: 4, l: L_ROCK, emis: .12 });
    if (L >= 5) S.cyl(1.22, .03, 0, .02, 0, COL.snow, { n: 16, emis: .2, jit: 0 });
  });
  piece('shaft', 1, S => {
    if (L === 0) { S.cyl(.4, H - .16, 0, .16 + (H - .16) / 2, 0, st, { n: 5, l: L_ROCK, rt: .6, jit: .05 }); S.cyl(.27, .12, 0, H, 0, COL.snow, { n: 5, jit: 0 }); return; }
    if (L >= 4) {
      // The stone gives way to a column of solid ice in silver bands.
      S.cyl(.4, H - .42, 0, .42 + (H - .42) / 2, 0, iceL, { n: 6, l: L_ROCK, rt: .62, emis: .2, jit: 0 });
      for (const u of [.25, .6, .92]) S.cyl(lerp(.4, .25, u) + .03, .07, 0, .42 + u * (H - .42), 0, silver, { n: 6, l: L_METAL, rough: .3 });
    } else {
      S.cyl(.42, H - .42, 0, .42 + (H - .42) / 2, 0, st, { n: 4, l: L_MASON, rt: .55, r: [0, PI / 4, 0], jit: .02 });
      for (let k = 0; k < 4; k++) { const a = k * HPI; S.box(.06, H * .5, .02, Math.sin(a) * .27, .55 + H * .28, Math.cos(a) * .27, ice, { emis: .45, jit: 0, r: [-.06, a, 0], ro: 'YXZ' }); }
      if (L >= 2) S.cyl(.33, .08, 0, .42 + .55 * (H - .42), 0, silver, { n: 4, l: L_METAL, r: [0, PI / 4, 0] });
    }
  });
  if (L >= 3) piece('cluster', 2, S => {
    // Big ice crystals burst out of the shaft (LV4+); at LV6 three tall spires lean out around it.
    const n = L >= 4 ? 7 : 5;
    for (let k = 0; k < n; k++) { const a = k / n * TAU + .3, len = .7 + (k % 3) * .22 + (L >= 4 ? .2 : 0), y = .5 + (k % 2) * .25; S.add(gOct(), { s: [.11, len / 2, .11], p: [Math.cos(a) * .42, y + .2, Math.sin(a) * .42], r: [Math.sin(a) * .7, 0, -Math.cos(a) * .7], c: k & 1 ? ice : iceL, l: L_ROCK, emis: .25, jit: 0 }); }
    if (L >= 5) for (let k = 0; k < 3; k++) { const a = k / 3 * TAU + PI / 6, cs = Math.cos(a), sn = Math.sin(a); S.add(gOct(), { s: [.2, 1.45, .2], p: [cs * .78, 1.65, sn * .78], r: [sn * .22, 0, -cs * .22], c: iceL, l: L_ROCK, emis: .3, jit: 0 }); }
  });
  piece('claws', 3, S => {
    S.cyl(.3, .1, 0, H, 0, L >= 4 ? silver : sl, { n: L >= 4 ? 6 : 4, l: L >= 4 ? L_METAL : L_MASON, r: [0, PI / 4, 0] });
    const n = L >= 5 ? 6 : 4, ln = L >= 4 ? .55 : .4;
    for (let k = 0; k < n; k++) { const a = k / n * TAU + PI / 4, cs = Math.cos(a), sn = Math.sin(a); S.seg([cs * .2, H, sn * .2], [cs * (.34 + ln * .3), H + ln, sn * (.34 + ln * .3)], .045, .015, L >= 4 ? silver : ice, { l: L >= 4 ? L_METAL : L_ROCK, n: 4, emis: L >= 4 ? 0 : .2 }); if (L >= 5) S.sph(.05, cs * .5, H + ln + .02, sn * .5, COL.crystal, { emis: .8, jit: 0, w: 5, h: 3, smooth: false }); }
  });
  const cs = [.16, .19, .22, .24, .27, .3][L];
  mounts.crystal = [0, H + .45, 0]; mounts.crystalS = cs; mounts.shards = [1, 2, 3, 4, 5, 6][L]; mounts.rings = false; mounts.top = Math.max(H + .45 + cs * 1.9, L >= 5 ? 3.1 : 0); mounts.flame = null; mounts.lightAt = [0, H + .45, 0];
};
// Ballista: a trestle crossbow becomes a gilded double-bowed scorpion. The weapon is built in makeBallista.
BP1.ballista = X => {
  const { piece, L, mounts, w, wd, wl, st, sdk, sl, iron, rng, corners, brazier } = X;
  const H = [.75, 1.0, 1.2, 1.3, 1.4, 1.5][L], trim = [wd, wd, iron, iron, COL.brass, COL.gold][L];
  piece('base', 0, S => {
    if (L === 0) { for (const [a, b] of corners) S.seg([a * .62, 0, b * .62], [a * .45, H, b * .45], .07, .06, wd, { l: L_WOOD, n: 4 }); for (const sg of [-1, 1]) { S.seg([-.55, .35, sg * .55], [.55, .35, sg * .55], .04, .04, w, { l: L_WOOD, n: 4 }); S.seg([sg * .55, .35, -.55], [sg * .55, .35, .55], .04, .04, w, { l: L_WOOD, n: 4 }); } return; }
    if (L === 1) { for (let i = 0; i < 4; i++) { const y = .12 + i * .23, sg = i & 1; for (const s2 of [-1, 1]) { if (sg) S.box(1.5, .2, .2, 0, y, s2 * .62, mixC(wd, w, rng()), { l: L_WOOD }); else S.box(.2, .2, 1.5, s2 * .62, y, 0, mixC(wd, w, rng()), { l: L_WOOD }); } } S.box(1.2, .9, 1.2, 0, .45, 0, mulC(wd, .7), { l: L_WOOD }); return; }
    S.box(1.7, .26, 1.7, 0, .13, 0, sdk, { l: L_MASON }); S.box(1.45, H - .26, 1.45, 0, .26 + (H - .26) / 2, 0, L >= 5 ? sl : st, { l: L_MASON, jit: .03 });
    S.box(.3, .5, .06, 0, .5, .73, COL.black, { jit: 0 });
    if (L >= 3) for (const [a, b] of corners) S.box(.3, H - .26, .3, a * .72, .26 + (H - .26) / 2, b * .72, iron, { l: L_METAL, rough: .5 });
    if (L >= 4) for (const y of [.5, H - .1]) S.box(1.5, .08, 1.5, 0, y, 0, trim, { l: L_METAL, rough: .35 });
  });
  piece('deck', 1, S => { const c = L >= 5 ? sl : w; S.box(1.8, .12, 1.8, 0, H + .06, 0, c, { l: L >= 5 ? L_MASON : L_WOOD }); for (const sg of [-1, 1]) { S.box(1.9, .1, .1, 0, H + .02, sg * .85, L >= 4 ? trim : wd, { l: L >= 4 ? L_METAL : L_WOOD }); S.box(.1, .1, 1.9, sg * .85, H + .02, 0, L >= 4 ? trim : wd, { l: L >= 4 ? L_METAL : L_WOOD }); } });
  if (L >= 2) piece('bolts', 2, S => {
    // Bolt racks: one, then two, then iron-tipped bundles.
    for (const sg of L >= 4 ? [-1, 1] : [1]) { const x = sg * .66, z = .5; S.box(.08, .5, .5, x, H + .3, z, wd, { l: L_WOOD }); for (let q = 0, nq = L >= 4 ? 4 : 3 + (L >> 1); q < nq; q++) { const zz = z - .2 + q * .4 / (nq - 1); S.seg([x + sg * .05, H + .12, zz], [x + sg * .05, H + 1.05, zz], .018, .018, wl, { n: 3, l: L_WOOD }); S.cone(.03, .12, x + sg * .05, H + 1.1, zz, L >= 4 ? trim : COL.steel, { n: 4, l: L_METAL }); } }
  });
  if (L >= 5) piece('ring', 3, S => { S.cyl(.6, .08, 0, H + .16, 0, COL.gold, { n: 12, l: L_METAL, rough: .35 }); for (let k = 0; k < 4; k++) { const a = k * HPI + PI / 4; S.box(.1, .3, .1, Math.cos(a) * .82, H + .27, Math.sin(a) * .82, COL.gold, { l: L_METAL }); S.cone(.08, .18, Math.cos(a) * .82, H + .51, Math.sin(a) * .82, COL.gold, { n: 4, l: L_METAL }); } });
  piece('post', 4, S => { S.cyl(.34, .08, 0, H + .16, 0, wd, { n: 8, l: L_WOOD }); S.cyl(.15, .34, 0, H + .36, 0, L >= 4 ? trim : iron, { n: 8, l: L_METAL }); });
  const bx = -.66, bz = -.66, bs = [.34, .4, .46, .5, .54, .6][L];
  piece('brazier', 5, S => brazier(S, bx, H + .12, bz, bs));
  mounts.gun = [0, H + .56, 0]; mounts.gunLen = [1.3, 1.45, 1.6, 1.75, 1.85, 1.95][L]; mounts.gunStyle = L; mounts.flame = [bx, H + .12 + bs * .7, bz]; mounts.flameSize = bs; mounts.top = H + (L >= 4 ? 1.35 : 1.15);
};
// Fire altar: a camp pit becomes a golden fire temple ringed with braziers.
BP1.altar = X => {
  const { piece, L, mounts, st, sdk, sl, iron, rng, corners, brazier } = X;
  const H = [.32, .7, .92, 1.05, 1.15, 1.25][L], bR = [.5, .5, .62, .66, .72, .8][L], bc = [iron, iron, iron, mulC(iron, 1.2), COL.bronze, COL.gold][L];
  piece('steps', 0, S => {
    if (L === 0) { S.cyl(.9, .1, 0, .05, 0, mulC(COL.earth, .8), { n: 9, l: L_ROCK }); for (let k = 0; k < 8; k++) { const a = k / 8 * TAU; S.rock(.17, Math.cos(a) * .5, .15, Math.sin(a) * .5, mixC(sdk, sl, rng()), { d: 0 }); } return; }
    const n = L >= 3 ? 8 : 6; S.cyl(1.05, .22, 0, .11, 0, sdk, { n, l: L_MASON }); S.cyl(.82, .22, 0, .33, 0, st, { n, l: L_MASON }); if (L >= 2) S.cyl(.62, .2, 0, .53, 0, sl, { n, l: L_MASON });
    if (L === 4) for (let k = 0; k < 8; k++) { const a = k / 8 * TAU; S.box(.16, .06, .16, Math.cos(a) * .95, .25, Math.sin(a) * .95, COL.ember, { emis: .8, jit: 0, r: [0, -a, 0] }); }
  });
  piece('column', 1, S => {
    if (L === 0) { for (let k = 0; k < 3; k++) { const a = k / 3 * TAU; S.seg([Math.cos(a) * .4, .1, Math.sin(a) * .4], [Math.cos(a) * .2, H + .05, Math.sin(a) * .2], .03, .03, iron, { l: L_METAL, n: 4 }); } return; }
    S.cyl(.3 + L * .02, H - .2, 0, .44 + (H - .2) / 2 - .1, 0, L >= 5 ? sl : st, { n: 8, l: L_MASON, rt: .8 });
    if (L === 4) for (const sg of [-1, 1]) bpArc(S, sg * .35, 0, .5, H + .1, .35, sg, .05, bc, L_METAL, 4);
  });
  piece('bowl', 2, S => {
    S.cyl(bR, .26, 0, H + .2, 0, bc, { n: 10, l: L_METAL, rt: 1.5, rough: .5 }); S.cyl(bR * 1.06, .05, 0, H + .34, 0, COL.ember, { n: 10, emis: .6, jit: 0 });
    if (L >= 3) for (const sg of [-1, 1]) { const x = sg * bR * 1.4; bpArc(S, x, 0, H + .3, H + .9, .18, sg, .045, bc, L_METAL, 4); S.cone(.05, .14, x, H + .97, 0, bc, { n: 4, l: L_METAL }); }
    if (L >= 4) for (let k = 0; k < 7; k++) { const a = k / 7 * TAU, cs = Math.cos(a), sn = Math.sin(a), ln = k & 1 ? .32 : .5; S.cone(.07, ln, cs * bR * 1.05, H + .33 + ln / 2, sn * bR * 1.05, bc, { n: 4, l: L_METAL, r: [sn * .35, 0, -cs * .35] }); }
  });
  // Pillar braziers: two (LV3), four obelisks (LV4/LV5), six golden ones in a ring (LV6).
  if (L >= 2) piece('pillars', 3, S => {
    const n = L >= 5 ? 6 : L >= 3 ? 4 : 2, R = L >= 5 ? 1.12 : .88, ph = [0, 0, .9, 1.35, 1.5, 1.35][L];
    for (let k = 0; k < n; k++) {
      const a = n === 2 ? (k ? 0 : PI) : k / n * TAU + (n === 4 ? PI / 4 : PI / 6), x = Math.cos(a) * R, z = Math.sin(a) * R;
      if (L >= 3 && L < 5) S.cyl(.14, ph, x, ph / 2, z, mixC(sdk, sl, rng()), { n: 4, rt: .65, l: L_MASON, r: [0, PI / 4, 0] }); else S.seg([x, 0, z], [x, ph, z], .07, .05, L >= 5 ? COL.gold : iron, { l: L_METAL, n: 4 });
      S.cyl(.15, .1, x, ph + .05, z, L >= 5 ? COL.gold : bc, { n: 6, l: L_METAL, rt: 1.4 }); S.cyl(.12, .06, x, ph + .12, z, COL.ember, { n: 6, emis: 1, jit: 0 });
    }
  });
  if (L >= 5) piece('sun', 4, S => {
    // A gilded sun disc behind the bowl.
    const y = H + 1.45, z = -.78; S.add(gTorus(12, .1, 3), { s: .66, p: [0, y, z], c: COL.gold, l: L_METAL, rough: .3 }); S.cyl(.5, .05, 0, y, z - .03, mulC(COL.ember, .9), { n: 8, r: [HPI, 0, 0], emis: .5, jit: 0 });
    for (let k = 0; k < 10; k++) { const a = k / 10 * TAU + HPI, ln = k & 1 ? .26 : .42; S.cone(.08, ln, Math.cos(a) * (.78 + ln / 2), y + Math.sin(a) * (.78 + ln / 2), z, COL.gold, { n: 4, l: L_METAL, r: [0, 0, a - HPI] }); }
    S.seg([0, .44, z + .05], [0, y - .5, z], .06, .05, COL.gold, { l: L_METAL, n: 4 });
  });
  mounts.flame = [0, H + .44, 0]; mounts.flameSize = [.55, .7, .8, .86, .92, 1.0][L]; mounts.top = L >= 5 ? H + 2.65 : L >= 2 ? H + 1.3 : H + 1.0;
};
// Hawk's nest: a lashed pole lookout becomes a slender eagle-winged spire with a brass scope.
BP1.marksman = X => {
  const { piece, L, mounts, w, wd, wl, st, sdk, sl, iron, rng, corners, brazier } = X;
  const H = [2.2, 2.45, 2.6, 2.7, 2.75, 2.72][L], R = [.62, .58, .6, .58, .56, .52][L], trim = [wd, wd, sl, iron, COL.brass, COL.gold][L];
  piece('base', 0, S => {
    S.cyl(L ? 1.0 : .8, .26, 0, .13, 0, sdk, { n: 8, l: L_MASON });
    if (L === 0) for (let k = 0; k < 6; k++) { const a = k / 6 * TAU; S.rock(.17, Math.cos(a) * .6, .26, Math.sin(a) * .6, mixC(sdk, sl, rng()), { d: 0 }); }
    if (L >= 3) for (let k = 0; k < 4; k++) { const a = k * HPI + PI / 4; S.box(.24, .9, .5, Math.cos(a) * .66, .55, Math.sin(a) * .66, sl, { l: L_MASON, r: [0, -a + HPI, 0] }); }
  });
  piece('shaft', 1, S => {
    if (L === 0) {
      // Three lashed poles and a wicker basket.
      for (let k = 0; k < 3; k++) { const a = k / 3 * TAU + .5; S.seg([Math.cos(a) * .62, .2, Math.sin(a) * .62], [Math.cos(a) * .3, H + .05, Math.sin(a) * .3], .06, .05, wd, { l: L_WOOD, n: 5 }); }
      for (const y of [.9, 1.6]) for (let k = 0; k < 3; k++) { const a = k / 3 * TAU + .5, b = a + TAU / 3, f = lerp(.62, .3, (y - .2) / H); S.seg([Math.cos(a) * f, y, Math.sin(a) * f], [Math.cos(b) * f, y, Math.sin(b) * f], .03, .03, w, { l: L_WOOD, n: 4 }); }
      for (let y = .4; y < H; y += .35) S.box(.3, .04, .05, 0, y, -lerp(.6, .3, y / H) - .05, wl, { l: L_WOOD });
      return;
    }
    if (L === 1) { S.box(R * 1.6, H - .26, R * 1.6, 0, .26 + (H - .26) / 2, 0, wl, { l: L_WOOD, jit: .04 }); for (const [a, b] of corners) S.box(.12, H - .26, .12, a * R * .8, .26 + (H - .26) / 2, b * R * .8, wd, { l: L_WOOD }); for (const y of [.9, 1.7]) S.box(R * 1.65, .08, R * 1.65, 0, y, 0, wd, { l: L_WOOD }); return; }
    S.cyl(R + .04, H - .26, 0, .26 + (H - .26) / 2, 0, L >= 5 ? sl : st, { n: 8, l: L_MASON, rt: L >= 4 ? .78 : .88, jit: .03 });
    S.box(.12, .34, .06, 0, H * .55, R - .02, COL.black, { jit: 0 }); S.box(.06, .34, .12, R - .04, H * .32, 0, COL.black, { jit: 0 });
    if (L >= 3) for (const u of [.3, .62, .9]) S.cyl(lerp(R + .04, (R + .04) * (L >= 4 ? .78 : .88), u) + .025, .08, 0, .26 + u * (H - .26), 0, trim, { n: 8, l: L_METAL, rough: .4 });
  });
  piece('deck', 2, S => {
    if (L === 0) { S.cyl(.62, .5, 0, H + .25, 0, COL.thatch, { n: 8, l: L_THATCH, rt: 1.1, open: true }); S.cyl(.6, .08, 0, H + .02, 0, w, { n: 8, l: L_WOOD }); return; }
    S.cyl(.84, .16, 0, H + .08, 0, L >= 2 ? sl : w, { n: 8, l: L >= 2 ? L_MASON : L_WOOD });
    for (let k = 0; k < 8; k++) { if (k === 5) continue; const a = (k + .5) / 8 * TAU; S.box(.3, L >= 2 ? .3 : .36, .1, Math.cos(a) * .77, H + .3, Math.sin(a) * .77, L >= 2 ? mixC(sdk, sl, rng()) : wl, { l: L >= 2 ? L_MASON : L_WOOD, r: [0, -a + HPI, 0] }); }
  });
  const ry = H + 1.25;
  piece('roof', 3, S => {
    if (L === 0) { S.seg([.35, H + .1, -.35], [.35, H + 1.4, -.35], .03, .025, wd, { l: L_WOOD, n: 4 }); const T = new Soup(); clothPanel(T, { x0: 0, x1: .4, yTop: 0, len: .26, z: 0, col: COL.clothR, rng, nx: 2, ny: 2, rag: 0, sway: 1.2 }); S.merge(T, { p: [.37, H + 1.37, -.35], ao: null }); return; }
    for (const [a, b] of corners) S.seg([a * .5, H + .16, b * .5], [a * .5, ry, b * .5], .045, .04, L >= 4 ? trim : wd, { l: L >= 4 ? L_METAL : L_WOOD, n: 4 });
    if (L <= 2) S.cone(.98, .6, 0, ry + .3, 0, L === 1 ? COL.thatch : COL.clothB, { n: 8, l: L === 1 ? L_THATCH : L_CLOTH });
    else if (L <= 4) { S.cone(.95, .6, 0, ry + .3, 0, L >= 4 ? COL.slate : COL.clothB, { n: 8, l: L >= 4 ? L_SLATE : L_CLOTH }); S.cyl(.98, .06, 0, ry + .02, 0, trim, { n: 8, l: L_METAL }); }
    else {
      // Eagle wings swept back from a gilded crest.
      S.cone(.7, .55, 0, ry + .27, 0, COL.clothR, { n: 8, l: L_CLOTH }); S.cyl(.74, .06, 0, ry + .02, 0, COL.gold, { n: 8, l: L_METAL });
      for (const sg of [-1, 1]) for (let f = 0; f < 4; f++) S.box(.75 - f * .1, .04, .16, sg * (.55 + f * .02), ry + .2 + f * .1, -.1 - f * .1, f & 1 ? COL.gold : mulC(COL.gold, .8), { l: L_METAL, rough: .35, r: [0, sg * (.35 + f * .12), sg * (.35 + f * .08)] });
      S.sph(.12, 0, ry + .6, .12, COL.gold, { l: L_METAL, w: 6, h: 4, smooth: false }); S.cone(.05, .14, 0, ry + .58, .26, COL.ember, { n: 4, r: [HPI, 0, 0], l: L_METAL });
    }
    if (L >= 1 && L <= 4) { S.seg([0, ry + .55, 0], [0, ry + .85, 0], .025, .02, wd, { l: L_WOOD, n: 4 }); }
  });
  if (L >= 2) piece('scope', 4, S => {
    // A spyglass on a tripod (LV3), then a long brass scope on a swivel (LV5, LV6).
    const x = .42, z = .32, y = H + .16, big = L >= 4, c = big ? trim : COL.brass, len = big ? .95 : .5, r = big ? .07 : .045;
    for (let k = 0; k < 3; k++) { const a = k / 3 * TAU; S.seg([x + Math.cos(a) * .16, y, z + Math.sin(a) * .16], [x, y + .55, z], .02, .02, wd, { l: L_WOOD, n: 3 }); }
    S.cyl(r, len, x, y + .62, z + .1, c, { n: 8, l: L_METAL, rt: big ? .7 : .8, r: [HPI - .2, 0, 0], rough: .35 }); S.cyl(r * 1.3, .1, x, y + .62 - Math.sin(.2) * len * .45, z + .1 + len * .45, c, { n: 8, l: L_METAL, r: [HPI - .2, 0, 0] });
  });
  if (L >= 3) piece('crane', 5, S => {
    // A hoist boom with a hanging counterweight.
    const bx = -.62, by = H + .2, tip = [-1.35, H + .95, .15];
    S.seg([bx, by, .15], tip, .05, .04, L >= 5 ? COL.gold : wd, { l: L >= 5 ? L_METAL : L_WOOD, n: 4 }); S.seg([bx, by + .55, .15], tip, .02, .02, COL.rope, { n: 3 });
    S.seg(tip, [tip[0], H - .25, tip[2]], .012, .012, COL.rope, { n: 3 }); S.box(.3, .3, .3, tip[0], H - .4, tip[2], L >= 4 ? iron : sl, { l: L >= 4 ? L_METAL : L_MASON });
    S.cyl(.12, .06, bx - .05, by + .1, .15, iron, { n: 8, l: L_METAL, r: [0, 0, HPI] });
  });
  piece('brazier', 6, S => brazier(S, -.48, H + .16, -.42, .28));
  mounts.flame = [-.48, H + .16 + .2, -.42]; mounts.flameSize = .28; mounts.archers = [[.05, H + .16, .05]];
  mounts.top = L === 0 ? H + 1.4 : L >= 5 ? ry + .72 : ry + .85;
};
// Thunder bell: a bell on two leaning posts becomes a golden domed carillon.
BP1.bell = X => {
  const { piece, L, mounts, w, wd, wl, st, sdk, sl, iron, rng, corners } = X;
  const H = [1.7, 2.0, 2.25, 2.45, 2.6, 2.75][L], px = [.6, .62, .66, .7, .72, .76][L], stone = L >= 2, br = [COL.bronze, COL.bronze, COL.bronze, COL.brass, COL.brass, COL.gold][L];
  const smallBell = (S, x, y, z, s, c) => { S.seg([x, y, z], [x, y - .08, z], .012, .012, iron, { n: 3 }); S.cyl(s, s * 1.2, x, y - .08 - s * .6, z, c, { n: 6, l: L_METAL, rt: .55, rough: .32 }); S.cyl(s * 1.1, s * .14, x, y - .08 - s * 1.2, z, mulC(c, .85), { n: 6, l: L_METAL }); };
  piece('base', 0, S => {
    if (L === 0) { S.box(1.5, .16, 1.0, 0, .08, 0, sdk, { l: L_MASON }); return; }
    S.box(1.75, .26, 1.45, 0, .13, 0, sdk, { l: L_MASON }); if (L >= 2) S.box(1.55, .2, 1.25, 0, .36, 0, sl, { l: L_MASON });
    if (L === 4) for (let k = 0; k < 5; k++) S.box(.14, .05, .14, -.6 + k * .3, .49, .64, br, { l: L_METAL });
  });
  piece('posts', 1, S => {
    if (L === 0) { for (const sg of [-1, 1]) for (const z of [-.35, .35]) S.seg([sg * .7, .16, z], [sg * .5, H + .3, 0], .07, .06, wd, { l: L_WOOD, n: 5 }); return; }
    const zs = L >= 3 ? [-.5, .5] : [0];
    for (const sg of [-1, 1]) for (const z of zs) {
      S.box(.24, H, .24, sg * px, H / 2 + .26, z, stone ? (L >= 5 ? sl : st) : wd, { l: stone ? L_MASON : L_WOOD });
      if (L >= 3) S.box(.32, .14, .32, sg * px, H + .2, z, L >= 4 ? br : sl, { l: L >= 4 ? L_METAL : L_MASON });
    }
    if (L <= 2) for (const sg of [-1, 1]) for (const z of [-.5, .5]) S.seg([sg * px, .3, z], [sg * px, H * .55, 0], .05, .05, wd, { l: L_WOOD, n: 4 });
  });
  piece('beam', 2, S => {
    S.box(px * 2 + .4, .2, .3, 0, H + .3, 0, wd, { l: L_WOOD });
    if (L === 1) for (const sg of [-1, 1]) S.box(1.7, .07, .55, 0, H + .58, sg * .2, w, { l: L_WOOD, r: [sg * .6, 0, 0] });
    if (L === 2) for (const sg of [-1, 1]) S.box(1.95, .08, .6, 0, H + .6, sg * .2, COL.slate, { l: L_SLATE, r: [sg * .55, 0, 0] });
    if (L >= 3) for (const sg of [-1, 1]) S.box(px * 2 + .4, .2, .3, 0, H + .3, sg * .5, wd, { l: L_WOOD });
    if (L === 3 || L === 4) { bpRoofSq(S, px + .3, .8, H + .4, L >= 4 ? COL.clothR : COL.slate, L >= 4 ? L_CLOTH : L_SLATE); S.sph(.08, 0, H + 1.22, 0, br, { l: L_METAL, w: 6, h: 4, smooth: false }); }
    if (L >= 5) {
      // Golden onion dome with a spire and lightning rods.
      S.box(px * 2 + .5, .14, 1.5, 0, H + .46, 0, COL.gold, { l: L_METAL, rough: .35 });
      S.sph(.62, 0, H + .9, 0, COL.gold, { l: L_METAL, w: 8, h: 5, smooth: true, sc: [1, .9, 1], rough: .3 }); S.cone(.22, .55, 0, H + 1.55, 0, COL.gold, { n: 8, l: L_METAL });
      for (const sg of [-1, 1]) { S.seg([sg * (px + .2), H + .5, .6], [sg * (px + .2), H + 1.3, .6], .02, .015, COL.ironL, { l: L_METAL, n: 3 }); S.sph(.06, sg * (px + .2), H + 1.32, .6, COL.crystal, { emis: .9, jit: 0, w: 5, h: 3, smooth: false }); }
    }
  });
  if (L >= 3) piece('chimes', 3, S => {
    // Twin side bells (LV4), then a carillon row on front and back beams (LV5, LV6).
    if (L === 3) for (const sg of [-1, 1]) { S.seg([sg * px, H + .3, 0], [sg * (px + .4), H + .3, 0], .04, .04, wd, { l: L_WOOD, n: 4 }); smallBell(S, sg * (px + .32), H + .26, 0, .17, br); }
    else for (const z of [-.5, .5]) for (let k = 0; k < 3; k++) { const x = -.36 + k * .36; smallBell(S, x, H + .2, z, .1 + (k % 2) * .02, br); }
  });
  const bs = [.28, .33, .37, .41, .45, .5][L];
  mounts.bell = [0, H + .2, 0]; mounts.bellS = bs; mounts.bellC = br; mounts.top = L >= 5 ? H + 1.82 : L >= 3 ? H + 1.3 : L >= 1 ? H + .85 : H + .45; mounts.flame = null; mounts.lightAt = [0, H - .4, 0];
};
// Plague cauldron: a pot on a tripod becomes a brass plague engine with bubbling tanks.
BP1.cauldron = X => {
  const { piece, L, mounts, w, wd, wl, st, sdk, sl, iron, rng, corners } = X;
  const R0 = [.42, .55, .62, .64, .68, .72][L], furnace = L >= 3, fh = furnace ? .55 : 0, cy = (L === 0 ? .6 : .3) + fh + R0, pot = [iron, iron, iron, iron, mulC(iron, 1.15), COL.brass][L], goo = C(0x5ce040);
  piece('hearth', 0, S => {
    S.cyl(1.0, .22, 0, .11, 0, sdk, { n: 8, l: L_MASON });
    if (!furnace) { for (let k = 0; k < 7; k++) { const a = k / 7 * TAU; S.rock(.18, Math.cos(a) * (L ? .8 : .55), .3, Math.sin(a) * (L ? .8 : .55), mixC(sdk, sl, rng()), { d: 0 }); } }
    else { S.cyl(.78, fh, 0, .22 + fh / 2, 0, mulC(C(0x8a4a3a), .9), { n: 8, l: L_MASON, rt: .92 }); S.box(.36, .3, .1, 0, .38, .72, COL.ember, { emis: .9, jit: 0 }); S.box(.5, .08, .14, 0, .56, .72, iron, { l: L_METAL }); }
    if (L >= 4) for (const a of [.4, 2.5, 4.4]) PROP.skull(S, Math.cos(a) * .92, .3, Math.sin(a) * .92, .12, a);
  });
  piece('pot', 1, S => {
    if (L === 0) for (let k = 0; k < 3; k++) { const a = k / 3 * TAU; S.seg([Math.cos(a) * .62, .2, Math.sin(a) * .62], [0, cy + R0 + .45, 0], .035, .03, wd, { l: L_WOOD, n: 4 }); }
    S.sph(R0, 0, cy, 0, pot, { l: L_METAL, w: 10, h: 6, smooth: false, rough: .55 });
    S.cyl(R0 * .86, .1, 0, cy + R0 * .72, 0, L >= 5 ? COL.gold : COL.ironL, { n: 10, l: L_METAL });
    S.cyl(R0 * .78, .04, 0, cy + R0 * .76, 0, goo, { n: 10, emis: .7, jit: 0 });
    if (L >= 2) for (const u of [-.25, .2]) S.cyl(R0 * Math.sqrt(1 - u * u) + .02, .06, 0, cy + u * R0, 0, L >= 5 ? COL.gold : COL.ironL, { n: 8, l: L_METAL });
    for (const sg of [-1, 1]) S.cyl(.09, .06, sg * R0 * .95, cy + R0 * .4, 0, COL.ironL, { n: 6, l: L_METAL, r: [0, 0, HPI] });
  });
  if (L === 1 || L === 2) piece('rack', 2, S => { for (const sg of [-1, 1]) S.seg([sg * .95, .24, 0], [sg * .9, cy + R0 + .8, 0], .05, .045, wd, { l: L_WOOD, n: 4 }); S.seg([-.95, cy + R0 + .76, 0], [.95, cy + R0 + .76, 0], .04, .04, wd, { l: L_WOOD, n: 4 }); S.seg([.2, cy + R0 + .76, 0], [.05, cy + R0 * .7, .1], .02, .02, iron, { l: L_METAL, n: 3 }); });
  // Glass tanks of bubbling poison: one barrel-tank (LV3), one glass tank (LV4), two (LV5), three (LV6).
  const nt = [0, 0, 1, 1, 2, 3][L], tanks = [[.98, 0], [-.98, 0], [0, -1.0]].slice(0, nt);
  if (nt) piece('tanks', 3, S => {
    for (const [x, z] of tanks) {
      if (L === 2) { PROP.barrel(S, x - Math.sign(x) * .05, .22, z, 1.0, rng); S.seg([x * .8, .7, z], [x * .45, cy, z], .04, .04, COL.ironL, { l: L_METAL, n: 4 }); continue; }
      const th = L >= 5 ? 1.3 : 1.05;
      S.cyl(.26, .12, x, .28, z, pot, { n: 8, l: L_METAL }); S.cyl(.22, th, x, .34 + th / 2, z, mixC(goo, COL.slimeD, .3), { n: 8, emis: .45, jit: 0, rough: .2 });
      S.cyl(.26, .12, x, .4 + th, z, pot, { n: 8, l: L_METAL }); for (const [a, b] of corners) S.seg([x + a * .19, .3, z + b * .19], [x + a * .19, .4 + th, z + b * .19], .02, .02, L >= 5 ? COL.gold : iron, { l: L_METAL, n: 3 });
      const top = [x, .46 + th, z]; S.seg(top, [x * .55, .5 + th, z * .55], .045, .045, pot, { l: L_METAL, n: 4 }); S.seg([x * .55, .5 + th, z * .55], [x * .32, cy + R0 * .5, z * .32], .045, .045, pot, { l: L_METAL, n: 4 });
    }
  });
  if (furnace) piece('chimney', 4, S => {
    const x = L >= 5 ? .62 : -.6, z = L >= 5 ? -.62 : -.55, ch = L >= 5 ? 2.6 : 2.0;
    S.cyl(.15, ch, x, .22 + ch / 2, z, L >= 5 ? COL.brass : mulC(C(0x8a4a3a), .8), { n: 8, l: L >= 5 ? L_METAL : L_MASON, rt: .85 }); S.cyl(.17, .1, x, .22 + ch, z, L >= 5 ? COL.gold : iron, { n: 8, l: L_METAL }); S.cyl(.11, .04, x, .28 + ch, z, goo, { n: 8, emis: .9, jit: 0 });
  });
  if (L >= 4) piece('catwalk', 5, S => { S.box(.4, .06, 1.2, .0, cy - .1, .82, w, { l: L_WOOD }); for (const sg of [-1, 1]) S.seg([sg * .18, .2, 1.25], [sg * .18, cy - .1, 1.25], .03, .03, wd, { l: L_WOOD, n: 3 }); });
  mounts.flame = furnace ? [0, .5, .75] : [0, L ? .34 : .4, 0]; mounts.flameSize = .3 + L * .03; mounts.mouth = [0, cy + R0 * .8, 0];
  mounts.top = furnace ? (L >= 5 ? 2.9 : 2.25) : L ? cy + R0 + .85 : cy + R0 + .5;
};
// Sun prism: a few bronze mirrors become a golden sun temple with armillary rings.
BP1.prism = X => {
  const { piece, L, mounts, st, sdk, sl, iron, rng } = X;
  const H = [1.2, 1.5, 1.75, 1.9, 2.05, 2.2][L], met = [COL.bronze, COL.brass, COL.brass, COL.brass, mulC(COL.gold, .85), COL.gold][L];
  piece('plinth', 0, S => { S.cyl(.95, .24, 0, .12, 0, sdk, { n: 6, l: L_MASON }); if (L >= 1) S.cyl(.72, .2, 0, .34, 0, L >= 5 ? COL.sand : sl, { n: 6, l: L_MASON }); });
  piece('column', 1, S => {
    const y0 = L ? .44 : .24; S.cyl(.3, H - y0, 0, y0 + (H - y0) / 2, 0, L >= 5 ? COL.sand : st, { n: 6, l: L_MASON, rt: .75 }); S.cyl(.4, .14, 0, H, 0, met, { n: 6, l: L_METAL, rough: .35 });
    if (L >= 4) for (let k = 0; k < 3; k++) { const a = k / 3 * TAU; S.box(.05, H - y0 - .1, .05, Math.cos(a) * .26, y0 + (H - y0) / 2, Math.sin(a) * .26, met, { l: L_METAL }); }
  });
  piece('mirrors', 2, S => {
    const tiers = L >= 3 ? [[.95, .66, 4, .38, .5], [H - .05, .6, 4, .28, .34]] : [[H - .05, .64, [3, 4, 5][L], .34, .46]];
    tiers.forEach(([y, R, n, mw, mh], ti) => { for (let k = 0; k < n; k++) { const a = k / n * TAU + ti * PI / 4; S.seg([Math.cos(a) * .2, y - .35, Math.sin(a) * .2], [Math.cos(a) * R, y - .1, Math.sin(a) * R], .03, .025, met, { l: L_METAL, n: 4 }); S.box(mw, mh, .04, Math.cos(a) * R, y, Math.sin(a) * R, L >= 5 ? mulC(COL.gold, 1.2) : COL.steel, { l: L_METAL, rough: .18, r: [.35, -a + HPI, 0], ro: 'YXZ' }); if (!ti) S.box(mw + .06, .04, .05, Math.cos(a) * R, y - mh / 2, Math.sin(a) * R, met, { l: L_METAL, r: [.35, -a + HPI, 0], ro: 'YXZ' }); } });
  });
  const cy = H + .5;
  if (L === 2 || L === 3) piece('halo', 3, S => { S.add(gTorus(12, .07, 3), { s: .72, p: [0, cy - .05, 0], r: [HPI, 0, 0], c: met, l: L_METAL, rough: .3 }); for (let k = 0; k < 3; k++) { const a = k / 3 * TAU; S.seg([Math.cos(a) * .3, H + .05, Math.sin(a) * .3], [Math.cos(a) * .72, cy - .05, Math.sin(a) * .72], .025, .02, met, { l: L_METAL, n: 3 }); } });
  if (L >= 4) piece('armillary', 3, S => {
    // Crossed armillary rings round the crystal; at LV6 a sun disc of rays behind it.
    for (const ry of L >= 5 ? [PI / 4, -PI / 4] : [0, HPI]) S.add(gTorus(12, .06, 3), { s: .78, p: [0, cy, 0], r: [0, ry, 0], c: met, l: L_METAL, rough: .3 });
    S.add(gTorus(12, .06, 3), { s: .78, p: [0, cy, 0], r: [HPI, 0, 0], c: met, l: L_METAL, rough: .3 });
    for (const sg of [-1, 1]) S.seg([sg * .3, H + .05, 0], [sg * .76, cy - .2, 0], .035, .03, met, { l: L_METAL, n: 4 });
    if (L >= 5) { const z = -.35; for (let k = 0; k < 12; k++) { const a = k / 12 * TAU, r0 = 1.0, ln = k & 1 ? .3 : .55; S.cone(.07, ln, Math.cos(a) * (r0 + ln / 2), cy + Math.sin(a) * (r0 + ln / 2), z, k & 1 ? COL.ember : COL.gold, { n: 4, l: L_METAL, r: [0, 0, a - HPI], emis: k & 1 ? .6 : .15 }); } }
  });
  const cs = [.18, .2, .23, .25, .27, .3][L];
  mounts.crystal = [0, cy, 0]; mounts.crystalS = cs; mounts.shards = [1, 1, 2, 3, 4, 5][L]; mounts.rings = false; mounts.top = L >= 5 ? cy + 1.55 : L >= 4 ? cy + .85 : cy + cs * 1.9 + .05; mounts.flame = null; mounts.lightAt = [0, cy, 0];
};
// Gale shrine: a prayer pole becomes a three-tier wind temple with a great rotor.
BP1.gale = X => {
  const { piece, L, mounts, w, wd, wl, st, sdk, sl, iron, rng, corners } = X;
  const H = [1.3, 1.5, 1.7, 1.8, 1.9, 1.95][L], pc = L >= 2 ? (L >= 5 ? sl : st) : wd, jade = C(0x3f8a7a), rc = [w, COL.clothB, COL.clothB, COL.clothB, jade, jade][L];
  piece('steps', 0, S => {
    if (L === 0) { S.cyl(.7, .16, 0, .08, 0, sdk, { n: 7, l: L_MASON }); for (let k = 0; k < 5; k++) { const a = k / 5 * TAU; S.rock(.16, Math.cos(a) * .5, .2, Math.sin(a) * .5, mixC(sdk, sl, rng()), { d: 0 }); } return; }
    S.box(1.7, .22, 1.7, 0, .11, 0, sdk, { l: L_MASON }); S.box(1.35, .18, 1.35, 0, .31, 0, sl, { l: L_MASON });
  });
  let ry = H + .4;
  piece('frame', 1, S => {
    if (L === 0) {
      S.seg([0, .1, 0], [0, H + .9, 0], .07, .05, wd, { l: L_WOOD, n: 6 });
      for (let k = 0; k < 4; k++) { const a = k * HPI + .4; S.seg([0, H + .6, 0], [Math.cos(a) * .7, .25, Math.sin(a) * .7], .008, .008, COL.rope, { n: 3 }); for (let j = 1; j < 4; j++) { const u = j / 4; S.box(.1, .14, .01, Math.cos(a) * .7 * u, lerp(H + .6, .25, u) - .07, Math.sin(a) * .7 * u, j & 1 ? COL.clothR : COL.snow, { l: L_CLOTH, r: [0, -a, 0] }); } }
      return;
    }
    for (const [a, b] of corners) S.cyl(.11, H, a * .5, .4 + H / 2, b * .5, pc, { n: 6, l: L >= 2 ? L_MASON : L_WOOD });
    S.rock(.24 + L * .02, 0, .6, 0, COL.ice, { sq: 1.3, emis: L >= 3 ? .25 : 0 });
    if (L >= 3) for (let k = 0; k < 4; k++) {
      // Taut sails between the pillars.
      const [a, b] = corners[k], [c, d] = corners[(k + 1) % 4]; if (k === 1) continue;
      S.tri([a * .5, .55, b * .5], [c * .5, .55, d * .5], [(a + c) * .25, H + .25, (b + d) * .25], k & 1 ? COL.snow : rc, L_CLOTH, .95, { sway: .3 }); S.tri([a * .5, .55, b * .5], [(a + c) * .25, H + .25, (b + d) * .25], [c * .5, .55, d * .5], k & 1 ? COL.snow : rc, L_CLOTH, .95, { sway: .3 });
    }
  });
  piece('roof', 2, S => {
    if (L === 0) { ry = H + .9; return; }
    // One roof (LV2-4), two tiers (LV5), three tiers (LV6).
    const tiers = L >= 5 ? 3 : L >= 4 ? 2 : 1; let y = H + .4;
    for (let t = 0; t < tiers; t++) {
      const hw = 1.15 - t * .28, h = t ? .4 : .5;
      if (t) { S.cyl(.28 - t * .04, .35, 0, y + .17, 0, pc, { n: 6, l: L_MASON }); y += .35; }
      S.box(hw * 1.3, .1, hw * 1.3, 0, y + .05, 0, wd, { l: L_WOOD });
      S.cone(hw, h, 0, y + .1 + h / 2, 0, L === 1 ? w : rc, { n: 4, l: L === 1 ? L_WOOD : L_CLOTH, r: [0, PI / 4, 0] });
      if (L >= 4) for (const [a, b] of corners) { S.cone(.05, .22, a * hw * .66, y + .15, b * hw * .66, COL.gold, { n: 4, l: L_METAL, r: [-b * .9, 0, a * .9] }); if (t === 0) S.seg([a * hw * .62, y + .05, b * hw * .62], [a * hw * .62, y - .3, b * hw * .62], .02, .02, COL.brass, { l: L_METAL, n: 3 }); }
      y += .1 + h * .8;
    }
    S.seg([0, y - .1, 0], [0, y + .35, 0], .035, .03, L >= 4 ? COL.gold : iron, { l: L_METAL, n: 4 }); ry = y + .35;
  });
  if (L >= 2) piece('vanes', 3, S => {
    // Wind vanes on the corners.
    for (const [a, b] of corners) { const x = a * .72, z = b * .72, h = .8 + L * .1; S.seg([x, .4, z], [x, .4 + h, z], .025, .02, L >= 4 ? COL.brass : iron, { l: L_METAL, n: 3 }); S.box(.34, .02, .02, x, .45 + h, z, L >= 4 ? COL.gold : iron, { l: L_METAL, r: [0, a * b * .8, 0] }); S.box(.02, .14, .12, x - .14, .45 + h, z, L >= 4 ? COL.gold : iron, { l: L_METAL, r: [0, a * b * .8, 0] }); }
  });
  mounts.rotor = [0, ry, 0]; mounts.top = ry + .3; mounts.rotorN = [3, 4, 5, 5, 6, 8][L]; mounts.rotorR = [.55, .65, .75, .8, .9, 1.0][L]; mounts.rotorC = rc; mounts.rotorGold = L >= 4;
  mounts.flame = null; mounts.lightAt = [0, .9, 0];
};
// Guard post: a canvas tent becomes a knightly chapter house. The soldiers' gear steps up too (applyManKit).
BP1.guard = X => {
  const { piece, L, mounts, w, wd, wl, st, sdk, sl, iron, rng, corners, brazier } = X;
  const W = [1.3, 1.45, 1.55, 1.6, 1.75, 1.8][L], D = [1.2, 1.25, 1.3, 1.3, 1.4, 1.45][L], wh = [0, 1.0, 1.15, 1.25, 1.35, 1.6][L], rh = [0, .75, .8, .85, .9, 1.15][L];
  const stoneW = L >= 2, wc = stoneW ? (L >= 5 ? sl : st) : C(0x8f8468), wlay = stoneW ? L_MASON : L_PLAIN, rc = L === 1 ? COL.thatch : COL.slate, rl = L === 1 ? L_THATCH : L_SLATE;
  const trim = [wd, wd, iron, iron, COL.brass, COL.gold][L];
  piece('floor', 0, S => { S.box(W + .5, .16, D + .7, 0, .08, .1, L ? sdk : mulC(COL.earth, .85), { l: L ? L_MASON : L_ROCK }); if (L) S.box(.7, .1, .4, 0, .05, D / 2 + .55, st, { l: L_MASON }); });
  if (L === 0) {
    piece('tent', 1, S => {
      const rp = 1.3, hw = W / 2, sl2 = Math.atan2(rp, hw), len = Math.hypot(rp, hw) + .06;
      for (const z of [-D / 2, D / 2]) S.seg([0, .1, z], [0, rp + .05, z], .04, .035, wd, { l: L_WOOD, n: 4 });
      S.seg([0, rp, -D / 2 - .1], [0, rp, D / 2 + .1], .035, .035, wd, { l: L_WOOD, n: 4 });
      for (const sg of [-1, 1]) S.box(len, .04, D + .1, sg * hw / 2, rp / 2 + .08, 0, COL.clothT, { l: L_CLOTH, r: [0, 0, -sg * sl2] });
      S.tri([-hw * .55, .16, -D / 2], [0, rp * .9, -D / 2], [hw * .55, .16, -D / 2], COL.clothT, L_CLOTH, .95);
      S.tri([-hw * .4, .16, D / 2 + .01], [hw * .4, .16, D / 2 + .01], [0, rp * .75, D / 2 + .01], COL.black, L_PLAIN, .95);
      for (const sg of [-1, 1]) S.seg([sg * hw * 1.1, .12, D / 2 + .2], [sg * hw * .5, rp * .6, D / 2 + .05], .008, .008, COL.rope, { n: 3 });
    });
  } else {
    piece('walls', 1, S => {
      S.box(W, wh, D, 0, .16 + wh / 2, 0, wc, { l: wlay, jit: .03 });
      if (!stoneW) { for (const [a, b] of corners) S.box(.12, wh + .04, .12, a * W / 2, .16 + wh / 2, b * D / 2, wd, { l: L_WOOD }); for (const sg of [-1, 1]) { S.box(W, .1, .08, 0, .16 + wh * .55, sg * D / 2, wd, { l: L_WOOD }); S.seg([sg * W * .5, .2, D / 2 + .01], [sg * W * .22, .16 + wh, D / 2 + .01], .04, .04, wd, { l: L_WOOD, n: 4 }); } }
      else { S.box(W + .06, .3, D + .06, 0, .3, 0, sdk, { l: L_MASON }); if (L >= 4) for (const [a, b] of corners) S.box(.2, wh, .2, a * (W / 2 + .02), .16 + wh / 2, b * (D / 2 + .02), sl, { l: L_MASON }); }
      const dh = L >= 5 ? 1.0 : .82; S.box(.5, dh, .12, 0, .16 + dh / 2, D / 2, COL.black, { jit: 0 }); S.box(.66, .1, .16, 0, .2 + dh, D / 2 + .02, L >= 4 ? trim : wd, { l: L >= 4 ? L_METAL : L_WOOD }); for (const sg of [-1, 1]) S.box(.09, dh + .04, .16, sg * .29, .18 + dh / 2, D / 2 + .02, wd, { l: L_WOOD });
      for (const sg of [-1, 1]) S.box(.08, .3, .3, sg * (W / 2 + .01), .16 + wh * .6, 0, COL.black, { jit: 0 });
      if (L >= 5) for (const sg of [-1, 1]) { S.box(.18, .5, .06, sg * W * .32, .16 + wh * .55, D / 2 + .01, mulC(COL.gold, 1.1), { emis: .45, jit: 0 }); S.cone(.09, .1, sg * W * .32, .16 + wh * .55 + .3, D / 2 + .01, mulC(COL.gold, 1.1), { n: 4, emis: .45, jit: 0, r: [HPI, 0, 0] }); }
    });
    piece('roof', 2, S => {
      const y0 = .16 + wh, s2 = Math.atan2(rh, D / 2 + .2), len = Math.hypot(rh, D / 2 + .2) + .12;
      for (const sg of [-1, 1]) S.box(W + .36, .09, len, 0, y0 + rh / 2 - .02, sg * (D / 4 + .1), rc, { l: rl, r: [sg * s2, 0, 0] });
      for (const sg of [-1, 1]) { const T = [[sg * W / 2, y0, -D / 2], [sg * W / 2, y0, D / 2], [sg * W / 2, y0 + rh, 0]]; if (sg > 0) S.tri(T[0], T[2], T[1], wc, wlay, .95); else S.tri(T[0], T[1], T[2], wc, wlay, .95); }
      S.box(W + .44, .1, .14, 0, y0 + rh + .02, 0, L >= 4 ? trim : wd, { l: L >= 4 ? L_METAL : L_WOOD });
      if (L <= 3) S.box(.26, .5, .26, -W * .3, y0 + rh * .7 + .1, -D * .2, sdk, { l: L_MASON });
      if (L >= 5) {
        // Rose window over the door and a gilded bell gable on the ridge.
        S.cyl(.2, .05, 0, y0 + .3, D / 2 + .02, mulC(COL.gold, 1.2), { n: 10, r: [HPI, 0, 0], emis: .55, jit: 0 }); S.add(gTorus(10, .2, 3), { s: .22, p: [0, y0 + .3, D / 2 + .03], c: COL.gold, l: L_METAL });
        const gx = 0, gy = y0 + rh; for (const sg of [-1, 1]) S.box(.1, .55, .14, gx + sg * .2, gy + .27, 0, sl, { l: L_MASON }); S.box(.55, .1, .18, gx, gy + .58, 0, COL.gold, { l: L_METAL }); S.cone(.16, .3, gx, gy + .78, 0, COL.gold, { n: 4, l: L_METAL, r: [0, PI / 4, 0] });
        S.cyl(.1, .14, gx, gy + .38, 0, COL.gold, { n: 8, l: L_METAL, rt: .6 });
        for (const sg of [-1, 1]) { S.seg([sg * (W / 2 + .1), y0 + rh, 0], [sg * (W / 2 + .1), y0 + rh + .35, 0], .03, .02, COL.gold, { l: L_METAL, n: 3 }); S.sph(.06, sg * (W / 2 + .1), y0 + rh + .37, 0, COL.gold, { l: L_METAL, w: 5, h: 3, smooth: false }); }
      }
    });
  }
  piece('rack', 3, S => {
    // Weapon rack (all), an armoury lean-to (LV3+), a training dummy (LV3, LV4).
    const x = -W / 2 - .28;
    if (L >= 2 && L <= 4) { S.box(.5, .08, D * .9, x + .05, .16 + (L >= 3 ? 1.05 : .95), 0, COL.slate, { l: L_SLATE, r: [0, 0, .35] }); for (const z of [-D * .4, D * .4]) S.seg([x - .15, 0, z], [x - .15, L >= 3 ? 1.1 : 1.0, z], .035, .035, wd, { l: L_WOOD, n: 4 }); }
    S.box(.06, .7, .06, x, .5, -.3, wd, { l: L_WOOD }); S.box(.06, .7, .06, x, .5, .3, wd, { l: L_WOOD }); S.box(.05, .05, .7, x, .78, 0, w, { l: L_WOOD });
    for (const z of [-.2, 0, .2]) { S.seg([x + .06, .12, z], [x - .04, 1.4, z], .018, .018, wl, { l: L_WOOD, n: 4 }); S.cone(.035, .14, x - .045, 1.46, z, L >= 4 ? trim : COL.steel, { n: 4, l: L_METAL }); }
    if (L >= 3) for (const z of [-.42, .42]) S.cyl(.17, .04, x - .02, .6, z, z < 0 ? COL.clothB : COL.clothR, { n: 8, r: [0, 0, HPI], l: L_WOOD });
    if (L === 2 || L === 3) { const dx = W / 2 + .35, dz = D / 2 + .2; S.seg([dx, 0, dz], [dx, 1.05, dz], .035, .035, wd, { l: L_WOOD, n: 4 }); S.cyl(.13, .42, dx, .78, dz, COL.thatch, { n: 6, l: L_THATCH }); S.sph(.1, dx, 1.1, dz, COL.thatch, { l: L_THATCH, w: 5, h: 4, smooth: false }); S.seg([dx - .25, .85, dz], [dx + .25, .85, dz], .03, .03, wd, { l: L_WOOD, n: 3 }); }
  });
  if (L === 3) piece('watch', 4, S => {
    // A timber watch platform over the back corner.
    const x = W / 2 - .15, z = -D / 2 + .05, ph = 2.2;
    for (const [a, b] of corners) S.seg([x + a * .32, 0, z + b * .32], [x + a * .3, ph, z + b * .3], .05, .045, wd, { l: L_WOOD, n: 4 });
    S.box(.86, .1, .86, x, ph + .05, z, w, { l: L_WOOD }); for (let k = 0; k < 4; k++) { const a = k * HPI; S.box(.8, .3, .05, x + Math.sin(a) * .41, ph + .25, z + Math.cos(a) * .41, wl, { l: L_WOOD, r: [0, a, 0] }); }
    S.cone(.62, .4, x, ph + 1.0, z, COL.thatch, { n: 4, l: L_THATCH, r: [0, PI / 4, 0] }); for (const [a, b] of corners) S.seg([x + a * .38, ph + .1, z + b * .38], [x + a * .38, ph + .8, z + b * .38], .025, .025, wd, { l: L_WOOD, n: 3 });
  });
  if (L >= 4) piece('forge', 4, S => {
    // An open forge on the right: hearth, chimney, anvil.
    const x = W / 2 + .3, z = -.15;
    S.box(.5, .45, .6, x, .38, z, sdk, { l: L_MASON }); S.box(.34, .1, .4, x, .62, z, COL.ember, { emis: .9, jit: 0 }); S.cyl(.12, 1.9, x + .08, 1.1, z - .2, sdk, { n: 6, l: L_MASON, rt: .8 });
    S.box(.3, .12, .14, x, .58, z + .55, iron, { l: L_METAL }); S.box(.12, .3, .1, x, .38, z + .55, iron, { l: L_METAL });
  });
  if (L >= 4) piece('banners', 5, S => {
    // Hanging banners on the facade (LV5); tall heraldic standards flank the door (LV6).
    const pc = L >= 5 ? COL.gold : COL.brass, h = L >= 5 ? 2.6 : 2.0, bc = L >= 5 ? COL.clothR : COL.clothB;
    for (const sg of [-1, 1]) {
      const x = sg * (L >= 5 ? .62 : W / 2 - .05), z = D / 2 + .25;
      S.seg([x, .1, z], [x, h, z], .035, .03, pc, { l: L_METAL, n: 4 }); S.sph(.06, x, h + .03, z, pc, { l: L_METAL, w: 5, h: 3, smooth: false }); S.box(.4, .04, .04, x, h - .1, z, pc, { l: L_METAL });
      S.box(.36, .7, .03, x, h - .48, z + .02, bc, { l: L_CLOTH }); S.box(.14, .14, .035, x, h - .45, z + .03, COL.gold, { l: L_METAL, emis: .2 }); S.box(.36, .1, .03, x, h - .86, z + .02, mulC(bc, .8), { l: L_CLOTH, r: [.3, 0, 0] });
    }
  });
  const fx = W / 2 + .12, fz = D / 2 + .5, bs = [.32, .4, .46, .5, .54, .6][L];
  piece('fire', 6, S => { if (L <= 1) { S.seg([fx, 0, fz], [fx, 1.05, fz], .04, .035, wd, { l: L_WOOD, n: 4 }); S.cyl(.07, .12, fx, 1.1, fz, iron, { n: 6, l: L_METAL, rt: 1.4 }); } else brazier(S, fx, .08, fz, bs + .1); });
  if (L >= 1 && L <= 3) piece('flag', 7, S => { const x = -W / 2 + .1, z = -D / 2 + .1, y1 = .16 + wh + rh + .9; S.seg([x, .2, z], [x, y1, z], .04, .028, wd, { l: L_WOOD, n: 4 }); const T = new Soup(); clothPanel(T, { x0: 0, x1: .7, yTop: 0, len: .46, z: 0, col: COL.clothB, col2: mulC(COL.gold, .6), rng, nx: 4, ny: 3, rag: .2, sway: 1.1 }); S.merge(T, { p: [x + .03, y1 - .06, z], ao: null }); });
  mounts.flame = L <= 1 ? [fx, 1.2, fz] : [fx, .08 + (bs + .1) * .72, fz]; mounts.flameSize = bs; mounts.door = [0, 0, D / 2 + .45];
  mounts.top = L === 0 ? 1.4 : L === 3 ? 3.45 : L >= 5 ? .16 + wh + rh + .95 : L >= 4 ? 2.65 : .16 + wh + rh + .9;
};

function blueprint(kind, level) {
  const pieces = [], mounts = {}, lvl = FORM[level];
  const piece = (id, order, fn) => {
    const S = new Soup(); fn(S); if (!S.verts) return; let minY = 1e9; for (let i = 1; i < S.P.length; i += 3) minY = Math.min(minY, S.P[i]);
    for (let i = 1; i < S.P.length; i += 3) S.P[i] -= minY; pieces.push({ id, order, y: minY, soup: S });
  };
  const w = COL.wood, wd = COL.woodD, wl = COL.woodL, st = COL.stone, sdk = COL.stoneD, sl = COL.stoneL, iron = COL.iron, rng = soupRng;
  const corners = [[-1, -1], [1, -1], [1, 1], [-1, 1]];
  const brazier = (S, x, y, z, bs) => {
    for (let k = 0; k < 3; k++) { const a = k * TAU / 3 + .5; S.seg([x + Math.cos(a) * bs * .42, y, z + Math.sin(a) * bs * .42], [x + Math.cos(a) * bs * .2, y + bs * .5, z + Math.sin(a) * bs * .2], .028, .028, iron, { l: L_METAL, n: 4 }); }
    S.cyl(bs * .3, bs * .22, x, y + bs * .56, z, iron, { n: 8, l: L_METAL, rt: 1.5, rough: .6 });
    S.cyl(bs * .4, .04, x, y + bs * .68, z, COL.ember, { n: 8, emis: .55, jit: 0 });
  };
  if (BP2[kind]) BP2[kind]({ piece, lvl, level, mounts, w, wd, wl, st, sdk, sl, iron, rng, corners, brazier });
  else if (BP1[kind]) BP1[kind]({ piece, L: level, lvl, level, mounts, w, wd, wl, st, sdk, sl, iron, rng, corners, brazier });
  else if (kind === 'banner') {
    const H = [3.0, 3.6, 4.2][lvl];
    piece('cairn', 0, S => { S.cyl(.75, .3, 0, .15, 0, sdk, { n: 8, l: L_MASON }); for (let k = 0; k < 6; k++) { const a = k / 6 * TAU; S.rock(.22, Math.cos(a) * .55, .35, Math.sin(a) * .55, mixC(sdk, sl, rng()), {}); } });
    piece('pole', 1, S => { S.seg([0, .2, 0], [0, H, 0], .07, .055, wd, { l: L_WOOD, n: 6 }); S.sph(.1, 0, H + .05, 0, COL.brass, { l: L_METAL, w: 6, h: 4, smooth: false }); if (lvl >= 1) S.seg([-.55, H - .3, 0], [.55, H - .3, 0], .035, .035, wd, { l: L_WOOD, n: 4 }); });
    piece('flag', 2, S => {
      const T = new Soup(); clothPanel(T, { x0: 0, x1: .95 + lvl * .15, yTop: 0, len: 1.2 + lvl * .25, z: 0, col: COL.clothR, col2: mulC(COL.gold, .7), rng, nx: 4, ny: 4, rag: lvl ? 0 : .2, sway: 1.3 }); S.merge(T, { p: [.06, H - .12, 0], ao: null });
      if (lvl >= 1) for (const sg of [-1, 1]) { const T2 = new Soup(); clothPanel(T2, { x0: -.15, x1: .15, yTop: 0, len: .9, z: 0, col: COL.clothB, rng, nx: 2, ny: 3, rag: .1, sway: 1.1 }); S.merge(T2, { p: [sg * .5, H - .34, .03], ao: null }); }
    });
    const bs = [.34, .42, .5][lvl], fx = .6, fz = .5;
    piece('brazier', 3, S => brazier(S, fx, .3, fz, bs));
    mounts.flame = [fx, .3 + bs * .7, fz]; mounts.flameSize = bs; mounts.top = H + .3;
  }
  tierPieces(piece, level, mounts);
  pieces.sort((a, b) => a.order - b.order);
  return { pieces, mounts };
}

function scaffoldGeo(w, h) {
  const S = new Soup(), c = mulC(COL.woodL, .9), c2 = COL.wood;
  for (const [a, b] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) S.seg([a * w, 0, b * w], [a * w, h, b * w], .04, .035, c, { l: L_WOOD, n: 4 });
  for (let y = .9; y < h; y += 1.05) for (let k = 0; k < 4; k++) { const q = [[-1, -1], [1, -1], [1, 1], [-1, 1]], [a, b] = q[k], [cc, d] = q[(k + 1) % 4]; S.seg([a * w, y, b * w], [cc * w, y, d * w], .03, .03, c2, { l: L_WOOD, n: 4 }); if (k & 1) S.seg([a * w, y - .9, b * w], [cc * w, y, d * w], .022, .022, c, { l: L_WOOD, n: 3 }); }
  S.box(w * 1.2, .05, .34, 0, Math.min(h - .2, 1.95), w + .12, c2, { l: L_WOOD }); S.box(.34, .05, w * 1.2, -w - .12, Math.min(h - .25, .95), 0, c, { l: L_WOOD });
  return S.build();
}

let TOWER_STUN = false, TGT_MODE = 'first';
// Towers that pick a single target can be told which one: the furthest along, the toughest, the weakest or the nearest.
const TARGET_MODES = ['first', 'strong', 'weak', 'near'], TARGETABLE = new Set(['archer', 'bombard', 'spire', 'ballista', 'altar', 'cauldron', 'prism', 'repeater', 'glaive']);
function findTarget(x, z, range, air, ground, minRange = 0) {
  if (G.phase !== 'play' || TOWER_STUN) return null;
  let best = null, bp = -Infinity, blind = null, bb = -Infinity; const r2 = range * range, m2 = minRange * minRange;
  for (const m of G.mons) {
    if (m.dead || m.hp <= 0 || !m.vis || m.under || m.tun) continue; if (m.fly ? !air : !ground) continue;
    const d = dist2(x, z, m.x, m.z); if (d > r2 || d < m2) continue;
    if (m.dark) continue;
    const sc = TGT_MODE === 'strong' ? m.hp + (m.def.boss ? 1e5 : 0) : TGT_MODE === 'weak' ? -m.hp : TGT_MODE === 'near' ? -d : m.prog + (m.fly ? 2 : 0); if (sc > bp) { bp = sc; best = m; }
  }
  return best;
}
function aimPoint(m, dt, out) {
  if (m.fly) { out.x = m.x + m.vx * dt; out.y = m.y; out.z = m.z + m.vz * dt; return out; }
  const B = G.B, adv = m.blocked ? 0 : m.spdNow * dt, s2 = Math.min(B.L - .1, m.s + adv);
  pathAt(B, s2, out); out.x += -out.tz * m.lat; out.z += out.tx * m.lat; out.y += m.hitH; return out;
}

const _tv = new THREE.Vector3(), _tq = new THREE.Quaternion(), _tm = new THREE.Matrix4(), _tz = new THREE.Vector3(0, 0, 1), _ts = new THREE.Vector3(1, 1, 1), _ap = { x: 0, y: 0, z: 0, tx: 0, tz: 0 };

class Tower {
  constructor(pad, kind, idx) {
    this.pad = pad; this.kind = kind; this.idx = idx; this.lvl = 0; this.def = TOWER[kind];
    this.x = pad.x; this.y = pad.y; this.z = pad.z; this.yaw = pad.face; this.cs = Math.cos(this.yaw); this.sn = Math.sin(this.yaw);
    this.spent = tcost(kind, 0); this.state = 'build'; this.bt = 0; this.cool = rr(.2, .8); this.kills = 0; this.dealt = 0; this.alive = true; this.recent = 0;
    this.group = new THREE.Group(); this.group.position.set(this.x, this.y, this.z); this.group.rotation.y = this.yaw; R.scene.add(this.group);
    this.pieces = []; this.staticMesh = null; this.scaf = null; this.flame = null; this.flame2 = null; this.archers = []; this.men = []; this.respawn = 0;
    this.em = { x: this.x, y: this.y + 3, z: this.z, r: 1, g: .56, b: .26, I: 0, range: 13, on: 0, alive: true, seed: rnd() * 50, spot: kind !== 'spire', dx: this.sn, dz: this.cs, fl: 1, _spot: 0 };
    LT.emitters[idx] = this.em; pad.tower = this;
    this.gunYaw = 0; this.recoil = 0; this.charge = 0; this.spin = rnd() * 6; this.hover = 0; this.appear = 0; this.pools = []; this.lock = 0; this.beamOn = null; this.extra = [];
    this.hp = towerMaxHp(this); this.down = 0; this.hurtT = 9; this.flashT = 0;
    this.begin();
  }
  get range() { return towerRange(this.kind, this.lvl) * (this.pad && this.pad.rune === 'range' ? 1.15 : 1); }
  get form() { return FORM[this.lvl]; }
  w(l, out) { const s = this.sc || 1; out.x = this.x + (l[0] * this.cs + l[2] * this.sn) * s; out.y = this.y + l[1] * s; out.z = this.z + (-l[0] * this.sn + l[2] * this.cs) * s; return out; }
  begin() {
    const bp = blueprint(this.kind, this.lvl); this.bp = bp; this.mounts = bp.mounts; this.bt = 0; this.sc = TIER_SCALE[this.lvl] || 1; this.group.scale.setScalar(this.sc); this.state = this.lvl ? 'upgrade' : 'build';
    this.clearModel(true);
    const n = bp.pieces.length, gap = Math.min(.2, 1.45 / n);
    bp.pieces.forEach((p, i) => {
      const mesh = new THREE.Mesh(p.soup.build(), MAT.world); mesh.castShadow = mesh.receiveShadow = true; mesh.visible = false; mesh.position.y = p.y + 2.4;
      this.group.add(mesh); this.pieces.push({ mesh, y: p.y, t0: .32 + i * gap, landed: false, soup: p.soup });
    });
    this.tEnd = .32 + n * gap + .3;
    this.scaf = new THREE.Mesh(scaffoldGeo(1.25, Math.min(4.4, bp.mounts.top + .3)), MAT.world); this.scaf.castShadow = true; this.scaf.scale.set(1, .01, 1); this.group.add(this.scaf);
    fxDust(this.x, this.y + .1, this.z, 7, 1.0, { speed: 1.6 });
    sfx('hammer', this.x, this.z, .8, .3);
  }
  clearModel(keepLights) {
    for (const p of this.pieces) { this.group.remove(p.mesh); p.mesh.geometry.dispose(); } this.pieces.length = 0;
    for (const o of this.extra) { if (o.parent) o.parent.remove(o); o.traverse(q => { if (q.geometry) q.geometry.dispose(); }); } this.extra.length = 0;
    for (const k of ['staticMesh', 'scaf', 'carriage', 'crystal', 'bellMesh', 'rotor', 'tierFx']) if (this[k]) { this.group.remove(this[k]); this[k].traverse(o => { if (o.geometry) o.geometry.dispose(); }); this[k] = null; }
    this.barrel = null; this.shards = null; this.ringG = null;
    removeFlame(this.flame); removeFlame(this.flame2); this.flame = this.flame2 = null; this.em.on = keepLights ? this.em.on * .4 : 0;
    this.archers.length = 0;
  }
  finish() {
    const M = new Soup(); for (const p of this.pieces) M.merge(p.soup, { p: [0, p.y, 0], ao: [0, 1.0, .72] });
    for (const p of this.pieces) { this.group.remove(p.mesh); p.mesh.geometry.dispose(); } this.pieces.length = 0;
    this.staticMesh = new THREE.Mesh(M.build(), MAT.world); this.staticMesh.castShadow = this.staticMesh.receiveShadow = true; this.group.add(this.staticMesh);
    if (this.scaf) { this.group.remove(this.scaf); this.scaf.geometry.dispose(); this.scaf = null; }
    const mt = this.mounts, lvl = this.lvl, d = this.def;
    if (mt.flame) { const p = this.w(mt.flame, {}); this.flame = addFlame({ x: p.x, y: p.y, z: p.z, size: mt.flameSize, on: 0, layers: mt.flameSize > .7 ? 2 : 1, glow: 1 }); this.em.x = p.x; this.em.y = p.y + .25; this.em.z = p.z; this.em.r = 1; this.em.g = .56; this.em.b = .26; }
    if (mt.flame2) { const p = this.w(mt.flame2, {}); this.flame2 = addFlame({ x: p.x, y: p.y, z: p.z, size: mt.flameSize, on: 0 }); }
    if (mt.lightAt) { const p = this.w(mt.lightAt, {}); this.em.x = p.x; this.em.y = p.y; this.em.z = p.z; this.em.r = .45; this.em.g = .72; this.em.b = 1; }
    this.em.I = d.light[lvl]; this.em.range = this.kind === 'archer' ? 12 : 10.5;
    if (this.kind === 'archer' || this.kind === 'marksman') mt.archers.forEach((a, i) => this.archers.push({ l: a, yaw: this.yaw, draw: 0, cool: .4 + i * .3, e: { scale: .82, ph: 0, mv: 0, atk: -1, bow: true, draw: 0, pitch: 0, tint: [1, .9, .7], x: 0, y: 0, z: 0, yaw: 0, flash: 0 } }));
    if (this.kind === 'bombard') this.makeGun();
    if (this.kind === 'spire' || this.kind === 'frost' || this.kind === 'prism') this.makeCrystal();
    if (this.kind === 'bell') this.makeBell();
    if (this.kind === 'gale') this.makeRotor();
    if (this.kind === 'marksman') this.archers.forEach(a => { a.e.scale = .9; a.e.tint = [.75, .85, 1]; });
    if (this.kind === 'ballista') this.makeBallista();
    if (this.kind === 'guard') { this.respawn = .2; }
    if (this.make2) this.make2();
    makeTierFX(this);
    this.state = 'active'; this.appear = 0;
    if (this.lvl > 0) fxLevelUp(this);
    fxDust(this.x, this.y + .2, this.z, 10, 1.3, { speed: 2.2 });
    sfx('buildDone', this.x, this.z, 1);
    if (this.flame) fxEmbers(this.flame.x, this.flame.y, this.flame.z, 10, .2);
  }
  makeGun() {
    // The gun changes with the level: timber mortar, iron barrel, banded long gun, shielded twin-trunnion cannon,
    // brass dragon-mouthed great bombard, siege cannon with a glowing breech.
    const mt = this.mounts, L = mt.gunLen, r = mt.gunR, sty = mt.gunStyle === undefined ? this.form * 2 : mt.gunStyle, S = new Soup();
    const br = [COL.woodD, COL.iron, COL.iron, mulC(COL.iron, .8), COL.bronze, mulC(COL.iron, .85)][sty], band = [COL.iron, mulC(COL.iron, .8), COL.ironL, COL.ironL, COL.gold, COL.brass][sty];
    const ch = sty >= 3 ? COL.iron : COL.wood, chL = sty >= 3 ? L_METAL : L_WOOD;
    S.cyl(.42, .12, 0, .06, 0, sty >= 5 ? COL.brass : COL.woodD, { n: 8, l: sty >= 5 ? L_METAL : L_WOOD });
    for (const sg of [-1, 1]) {
      S.box(.09, .34, .62, sg * (r + .07), .26, 0, ch, { l: chL });
      if (sty <= 2) S.cyl(.17 + sty * .02, .07, sg * (r + .16), .17, -.12, COL.woodD, { n: 8, r: [0, 0, HPI], l: L_WOOD });
      else { S.cyl(.11, .12, sg * (r + .14), .4, 0, band, { n: 8, r: [0, 0, HPI], l: L_METAL }); S.box(.1, .12, .5, sg * (r + .07), .08, 0, COL.ironL, { l: L_METAL }); }
      if (sty >= 3) { S.box(.34, .62, .06, sg * (r + .3), .5, .42, sty >= 4 ? COL.bronze : COL.iron, { l: L_METAL, rough: .45, r: [-.15, sg * .25, 0] }); for (const y of [.28, .72]) S.box(.36, .05, .07, sg * (r + .3), y, .43, band, { l: L_METAL, r: [-.15, sg * .25, 0] }); }
    }
    this.carriage = new THREE.Mesh(S.build(), MAT.world); this.carriage.castShadow = this.carriage.receiveShadow = true; this.carriage.position.set(mt.gun[0], mt.gun[1], mt.gun[2]); this.group.add(this.carriage);
    const Bq = new Soup(), o = () => ({ n: 8, l: L_METAL, r: [HPI, 0, 0], rough: .42 });
    Bq.cyl(r, L, 0, 0, L / 2 - .28, br, Object.assign(o(), { rt: sty === 0 ? .95 : .8, l: sty === 0 ? L_WOOD : L_METAL }));
    if (sty !== 4) { Bq.cyl(r * 1.16, .12, 0, 0, L - .3, sty >= 5 ? COL.brass : br, o()); Bq.cyl(r * .62, .03, 0, 0, L - .235, COL.black, Object.assign(o(), { jit: 0 })); }
    const nb = [3, 3, 4, 5, 3, 5][sty]; for (let i = 0; i < nb; i++) { const z = lerp(-.2, L * .7, i / (nb - 1)); Bq.cyl(r * 1.12 - z * .03, .07, 0, 0, z, band, o()); }
    Bq.sph(r * .9, 0, 0, -.3, sty >= 5 ? COL.ember : br, { l: L_METAL, w: 6, h: 4, smooth: false, rough: .42, emis: sty >= 5 ? .55 : 0 }); Bq.sph(r * .32, 0, 0, -.3 - r * .9, mulC(br, .8), { l: L_METAL, w: 5, h: 3, smooth: false });
    if (sty >= 5) for (const sg of [-1, 1]) Bq.box(.03, r * .6, .3, sg * r * .75, 0, -.12, COL.ember, { emis: .8, jit: 0 });
    if (sty === 4) {
      // Dragon head muzzle: flared snout, open jaws, ember eyes, swept horns.
      const z = L - .34, c = COL.brass; Bq.cyl(r * 1.35, .34, 0, 0, z, c, Object.assign(o(), { rt: .8 })); Bq.cyl(r * .7, .04, 0, 0, z + .18, COL.black, Object.assign(o(), { jit: 0 }));
      for (const sg of [-1, 1]) { Bq.box(r * 2.2, .07, .34, 0, sg * r * 1.15, z + .25, c, { l: L_METAL, rough: .35, r: [-sg * .35, 0, 0] }); for (const x of [-.5, 0, .5]) Bq.cone(.025, .08, x * r * 1.4, sg * r * .95, z + .36, COL.bone, { n: 3, r: [sg > 0 ? PI : 0, 0, 0] }); }
      for (const sg of [-1, 1]) { Bq.sph(.04, sg * r * .9, r * 1.05, z + .02, COL.ember, { emis: 1, jit: 0, w: 4, h: 3, smooth: false }); Bq.cone(.05, .36, sg * r * .9, r * 1.35, z - .22, c, { n: 4, l: L_METAL, r: [-HPI - .4, 0, sg * .3] }); }
    }
    if (sty === 0) for (const sg of [-1, 1]) Bq.seg([sg * r * .9, 0, -.1], [sg * r * .9, 0, L * .6], .015, .015, COL.rope, { n: 3 });
    this.barrel = new THREE.Mesh(Bq.build(), MAT.world); this.barrel.castShadow = this.barrel.receiveShadow = true; this.barrel.position.set(0, .4, 0); this.barrel.rotation.x = -.42; this.carriage.add(this.barrel);
    this.gunYaw = this.yaw;
  }

  makeBallista() {
    // Arms grow and change material each level; LV4 adds torsion drums, LV5 a second bow, LV6 gold with an eagle head and winches.
    const mt = this.mounts, L = mt.gunLen, sty = mt.gunStyle === undefined ? this.form * 2 : mt.gunStyle, S = new Soup();
    const arm = [COL.woodD, COL.woodD, COL.wood, COL.iron, COL.brass, COL.gold][sty], span = [.7, .8, .85, .9, .95, 1.0][sty], aL = sty >= 3 ? L_METAL : L_WOOD, stock = sty >= 5 ? mulC(COL.wood, .8) : COL.wood;
    S.box(.24, .16, L, 0, 0, L * .2, stock, { l: L_WOOD }); S.box(.08, .05, L * .9, 0, .1, L * .22, sty >= 4 ? COL.brass : COL.woodL, { l: sty >= 4 ? L_METAL : L_WOOD });
    for (const yb of sty >= 4 ? [.02, .2] : [.02]) for (const sg of [-1, 1]) {
      const sp = yb > .1 ? span * .85 : span;
      S.seg([0, yb, L * .55], [sg * sp * .66, yb, L * .42], .05 + sty * .006, .04, arm, { l: aL, n: 4 }); S.seg([sg * sp * .66, yb, L * .42], [sg * sp, yb, L * .18], .04, .03, arm, { l: aL, n: 4 });
      if (sty >= 2) S.cone(.045, .12, sg * sp, yb, L * .14, sty >= 5 ? COL.gold : COL.steel, { n: 4, l: L_METAL, r: [-HPI, 0, 0] });
      S.seg([sg * sp, yb + .02, L * .18], [0, .12, -L * .12], .01, .01, COL.black, { n: 3 });
    }
    if (sty >= 3) for (const sg of [-1, 1]) { const x = sg * .2, z = L * .5; S.cyl(.1, sty >= 4 ? .42 : .3, x, .08, z, COL.rope, { n: 6 }); for (const y of [-.08, .26]) S.cyl(.12, .05, x, y + (sty >= 4 ? .03 : -.03), z, sty >= 4 ? COL.brass : COL.iron, { n: 6, l: L_METAL }); }
    S.box(.05, .05, L * .85, 0, .16, L * .25, COL.ironL, { l: L_METAL }); S.cone(.06, .2, 0, .16, L * .7, COL.steel, { n: 4, l: L_METAL, r: [HPI, 0, 0] });
    S.cyl(.12, .2, 0, -.1, -L * .1, COL.woodD, { n: 8, l: L_WOOD, r: [0, 0, HPI] });
    if (sty >= 5) {
      S.sph(.11, 0, .05, L * .7, COL.gold, { l: L_METAL, w: 6, h: 4, smooth: false }); S.cone(.05, .14, 0, .02, L * .7 + .14, COL.gold, { n: 4, l: L_METAL, r: [HPI + .5, 0, 0] });
      for (const sg of [-1, 1]) { S.cyl(.17, .05, sg * .2, 0, -L * .14, COL.gold, { n: 8, l: L_METAL, r: [0, 0, HPI] }); for (let k = 0; k < 2; k++) S.box(.03, .3, .03, sg * .22, 0, -L * .14, COL.gold, { l: L_METAL, r: [k * HPI, 0, 0] }); }
    }
    this.carriage = new THREE.Mesh(S.build(), MAT.world); this.carriage.castShadow = this.carriage.receiveShadow = true; this.carriage.position.set(mt.gun[0], mt.gun[1], mt.gun[2]); this.group.add(this.carriage);
    this.gunYaw = this.yaw;
  }

  makeCrystal() {
    const mt = this.mounts, mk = (sx, sy) => { const S = new Soup(); S.add(gOct(), { s: [sx, sy, sx], c: [1, 1, 1], jit: 0, cf: v => .55 + .45 * smooth(-sy, sy, v.y) + (v.x > 0 ? .12 : 0) }); return S.build(); };
    this.cmat = new THREE.MeshBasicMaterial({ vertexColors: true, color: new THREE.Color(.3, .6, 1) });
    this.crystal = new THREE.Group(); this.crystal.position.set(mt.crystal[0], mt.crystal[1], mt.crystal[2]);
    const c = new THREE.Mesh(mk(mt.crystalS, mt.crystalS * 1.9), this.cmat); c.castShadow = true; this.crystal.add(c); this.core = c;
    this.shards = [];
    for (let i = 0; i < mt.shards; i++) { const s = new THREE.Mesh(mk(.07, .16), this.cmat); this.crystal.add(s); this.shards.push(s); }
    if (mt.rings) { const S = new Soup(); for (let k = 0; k < 7; k++) { if (k === 3) continue; const a = k / 7 * TAU; S.box(.5, .16, .2, Math.cos(a) * 1.0, 0, Math.sin(a) * 1.0, COL.basaltL, { l: L_ROCK, r: [0, -a + HPI, 0] }); } this.ringG = new THREE.Mesh(S.build(), MAT.world); this.ringG.castShadow = true; this.ringG.position.y = -1.25; this.crystal.add(this.ringG); }
    this.group.add(this.crystal);
  }
  makeBell() {
    const mt = this.mounts, s = mt.bellS, S = new Soup(), br = mt.bellC || (this.form === 2 ? COL.gold : COL.bronze);
    S.cyl(s, s * 1.25, 0, -s * .72, 0, br, { n: 10, l: L_METAL, rt: .55, rough: .32 }); S.cyl(s * 1.1, s * .14, 0, -s * 1.3, 0, mulC(br, .85), { n: 10, l: L_METAL, rough: .32 });
    S.sph(s * .26, 0, -.05, 0, mulC(br, .8), { l: L_METAL, w: 6, h: 4, smooth: false }); S.sph(s * .2, 0, -s * 1.32, 0, COL.iron, { l: L_METAL, w: 5, h: 3, smooth: false });
    this.bellMesh = new THREE.Mesh(S.build(), MAT.world); this.bellMesh.castShadow = true; this.bellMesh.position.set(mt.bell[0], mt.bell[1], mt.bell[2]); this.group.add(this.bellMesh); this.swing = 0;
  }
  makeRotor() {
    // More, longer blades each level; brass hub and gilded tips from LV5.
    const mt = this.mounts, S = new Soup(), n = mt.rotorN, R = mt.rotorR || .75, c = mt.rotorC || COL.clothB, gold = mt.rotorGold;
    S.sph(.1 + R * .05, 0, 0, 0, gold ? COL.gold : COL.brass, { l: L_METAL, w: 6, h: 4, smooth: false });
    for (let k = 0; k < n; k++) { const a = k / n * TAU, cs = Math.cos(a), sn = Math.sin(a); S.seg([0, 0, 0], [cs * R, 0, sn * R], .025, .02, gold ? COL.brass : COL.woodD, { l: gold ? L_METAL : L_WOOD, n: 3 }); S.box(R * .56, .02, .2 + R * .06, cs * R * .73, 0, sn * R * .73, k & 1 ? c : COL.snow, { l: L_CLOTH, r: [.5, -a, 0], ro: 'YXZ' }); if (gold) S.sph(.04, cs * R, 0, sn * R, COL.gold, { l: L_METAL, w: 4, h: 3, smooth: false }); }
    this.rotor = new THREE.Mesh(S.build(), MAT.world); this.rotor.castShadow = true; this.rotor.position.set(mt.rotor[0], mt.rotor[1], mt.rotor[2]); this.group.add(this.rotor); this.spinV = 1;
  }

  upgrade() { if (this.lvl >= TOWER_MAX || this.state !== 'active') return false; this.lvl++; this.hp = towerMaxHp(this); this.down = 0; if (this.lvl >= TOWER_MAX) ACH.add('max'); this.spent += tcost(this.kind, this.lvl); for (const m of this.men) m.lvlUp = true; this.begin(); return true; }
  sell() {
    if (this.sell2) this.sell2();
    this.alive = false; this.em.alive = false; this.em.on = 0; LT.emitters[this.idx] = null; this.pad.tower = null;
    for (let i = 0; i < 14; i++) { _tm.compose(_tv.set(this.x + rr(-.7, .7), this.y + rr(.3, 2.4), this.z + rr(-.7, .7)), _tq.set(rr(-1, 1), rr(-1, 1), rr(-1, 1), 1).normalize(), _ts.set(1, 1, 1)); addDebris(this.kind === 'archer' || this.kind === 'guard' ? KIT.plank : KIT.rubble, _tm, null, rr(-2, 2), rr(1, 4), rr(-2, 2), rr(3, 9), rr(2, 3.5)); }
    fxDust(this.x, this.y + .4, this.z, 16, 1.6, { speed: 2.6 }); sfx('sell', this.x, this.z, 1);
    for (const m of this.men) m.leave = true;
    this.clearModel(false); R.scene.remove(this.group);
  }
  update(dt) {
    const d = this.def, lvl = this.lvl; this.recent = Math.max(0, this.recent - dt * .25);
    if (this.state !== 'active') {
      this.bt += dt; const bt = this.bt;
      if (this.scaf) this.scaf.scale.y = bt < this.tEnd - .25 ? easeOutBack(bt / .3) : Math.max(.01, 1 - (bt - (this.tEnd - .25)) / .25);
      for (const p of this.pieces) {
        const u = (bt - p.t0) / .24;
        if (u < 0) continue; p.mesh.visible = true;
        if (u < 1) p.mesh.position.y = p.y + (1 - u * u) * 2.2;
        else { p.mesh.position.y = p.y; const sq = clamp((u - 1) / .5, 0, 1); p.mesh.scale.y = 1 - .1 * Math.sin(sq * PI) * (1 - sq);
          if (!p.landed) { p.landed = true; fxDust(this.x + rr(-.5, .5), this.y + p.y + .1, this.z + rr(-.5, .5), 3, .55, { speed: 1.2, a: .4 }); sfx('hammer', this.x, this.z, .7, rnd()); } }
      }
      this.em.on = damp(this.em.on, 0, 4, dt);
      if (bt >= this.tEnd) this.finish();
      return;
    }
    this.appear = Math.min(1, this.appear + dt * 2.2);
    tickTowerStatus(this, dt); towerHealthTick(this, dt); updateTierFX(this, dt);
    TOWER_STUN = this.stun > 0;
    if (TOWER_STUN) { this.stun -= dt; const k = Math.min(1, this.stun * 2); FX.add.push(this.x, this.y + 1.7, this.z, 4.2, 5.6, 0, 0, .2, .5, 1.2, .3 * k, 2, 0, 0, 0); if (rnd() < dt * 5) { const a = rnd() * TAU, h = rr(.6, 3); fxBolt([this.x + Math.cos(a) * .8, this.y + h, this.z + Math.sin(a) * .8], [this.x + Math.cos(a + 1.2) * .8, this.y + h + rr(-.5, .5), this.z + Math.sin(a + 1.2) * .8], .12, [.5, .85, 1.5], .03); } if (rnd() < dt * 18) fxPart(this.x + rr(-.7, .7), this.y + rr(.4, 3.2), this.z + rr(-.7, .7), 0, rr(-.5, .1), 0, rr(.4, .9), rr(.05, .08), .6, 1.1, 2.0, { drag: .5 }); }
    if (this.down > 0) TOWER_STUN = true;
    this.em.on = damp(this.em.on, TOWER_STUN ? .12 : 1, TOWER_STUN ? 8 : 3, dt);
    if (this.flame) this.flame.on = this.em.on; if (this.flame2) this.flame2.on = this.em.on;
    this.cool -= dt;
    TGT_MODE = this.tmode || 'first';
    if (this.upd2 && this.upd2(dt, d, lvl)) {}
    else if (this.kind === 'archer') this.updArcher(dt, d, lvl);
    else if (this.kind === 'bombard') this.updBombard(dt, d, lvl);
    else if (this.kind === 'spire') this.updSpire(dt, d, lvl);
    else if (this.kind === 'frost') this.updFrost(dt, d, lvl);
    else if (this.kind === 'ballista') this.updBallista(dt, d, lvl);
    else if (this.kind === 'altar') this.updAltar(dt, d, lvl);
    else if (this.kind === 'banner') this.updBanner(dt, d, lvl);
    else if (this.kind === 'marksman') this.updMarksman(dt, d, lvl);
    else if (this.kind === 'bell') this.updBell(dt, d, lvl);
    else if (this.kind === 'cauldron') this.updCauldron(dt, d, lvl);
    else if (this.kind === 'prism') this.updPrism(dt, d, lvl);
    else if (this.kind === 'gale') this.updGale(dt, d, lvl);
    else this.updGuard(dt, d, lvl);
    TOWER_STUN = false; TGT_MODE = 'first';
  }
  updArcher(dt, d, lvl) {
    const tgt = findTarget(this.x, this.z, this.range, true, true);
    for (const a of this.archers) {
      const p = this.w(a.l, _ap), e = a.e; e.x = p.x; e.y = p.y - (1 - easeOut(this.appear)) * .5; e.z = p.z; e.scale = .82 * (.3 + .7 * this.appear);
      a.cool -= dt;
      if (tgt) {
        const T = clamp(Math.hypot(tgt.x - p.x, tgt.z - p.z) / 14, .22, .62), q = aimPoint(tgt, T, _ap2);
        a.yaw = angDamp(a.yaw, Math.atan2(q.x - p.x, q.z - p.z), 12, dt);
        e.pitch = clamp(Math.atan2(q.y - (p.y + 1), Math.hypot(q.x - p.x, q.z - p.z)) * .7 + .2, -.5, .6);
        a.draw = a.cool < .34 ? Math.min(1, a.draw + dt * 3.6) : Math.max(0, a.draw - dt * 6);
        if (a.cool <= 0 && a.draw > .95) {
          a.cool = d.rate[lvl] * cdMul(this) * rr(.9, 1.12); a.draw = 0;
          shootArrow(p.x + Math.sin(a.yaw) * .3, p.y + 1.0, p.z + Math.cos(a.yaw) * .3, tgt, d.dmg[lvl], this);
          // A muzzle flash on the bow and a puff of sparks, so every shot reads.
          const fx0 = p.x + Math.sin(a.yaw) * .42, fz0 = p.z + Math.cos(a.yaw) * .42;
          fxTimed(2, fx0, p.y + 1.0, fz0, 1.15, 1.15, 2.6, 1.7, .7, .95, .1, { grow: .7 });
          fxSparks(fx0, p.y + 1.0, fz0, 3, 2.6, 2.4, 1.6, .7, { lo: 0, hi: .5, size: .04 });
          sfx('bow', p.x, p.z, .6, rnd());
        }
      } else { a.draw = Math.max(0, a.draw - dt * 3); a.yaw = angDamp(a.yaw, this.yaw + Math.sin(G.t * .5 + a.l[0] * 3) * .5, 2, dt); e.pitch = damp(e.pitch, 0, 4, dt); if (a.cool < .3) a.cool = .3; }
      e.yaw = a.yaw; e.draw = a.draw;
      rigHuman(KIT.foot, SPEC.foot, e);
    }
  }
  updBombard(dt, d, lvl) {
    const tgt = findTarget(this.x, this.z, this.range, false, true, d.minRange);
    this.recoil = Math.max(0, this.recoil - dt * 1.6);
    let aligned = false;
    if (tgt) {
      const dist = Math.hypot(tgt.x - this.x, tgt.z - this.z), T = clamp(dist / 7.2, .75, 1.45), q = aimPoint(tgt, T, _ap2);
      const want = Math.atan2(q.x - this.x, q.z - this.z); this.gunYaw = angDamp(this.gunYaw, want, 5, dt); aligned = Math.abs(angDiff(this.gunYaw, want)) < .12;
      if (aligned && this.cool <= 0) {
        this.cool = d.rate[lvl] * cdMul(this) * rr(.95, 1.08); this.recoil = 1;
        this.carriage.updateMatrixWorld(true); const mz = _tv.set(0, 0, this.mounts.gunLen - .2).applyMatrix4(this.barrel.matrixWorld);
        const gy = G.B.heightAt(q.x, q.z);
        G.shells.push({ x0: mz.x, y0: mz.y, z0: mz.z, tx: q.x, ty: Math.max(gy, q.y - tgt.hitH) + .05, tz: q.z, t: 0, T, dmg: d.dmg[lvl], splash: d.splash[lvl], tower: this, x: mz.x, y: mz.y, z: mz.z, sm: 0, arc: 1.5 + dist * .2 });
        const dx = Math.sin(this.gunYaw), dz = Math.cos(this.gunYaw);
        lightFlash(mz.x, mz.y + .2, mz.z, 0xffc880, 420, .16, 15);
        fxTimed(5, mz.x + dx * .2, mz.y + .1, mz.z + dz * .2, 1.9, 1.9, 4, 3, 1.6, 1, .1); fxTimed(3, mz.x + dx * .3, mz.y + .12, mz.z + dz * .3, .9, .9, 4, 3.2, 2.2, 1, .2, { grow: .8 });
        for (let i = 0; i < 6; i++) fxSmoke(mz.x + dx * .3, mz.y + .1, mz.z + dz * .3, dx * rr(1, 3.4) + rr(-.5, .5), rr(.3, 1.2), dz * rr(1, 3.4) + rr(-.5, .5), rr(1.2, 2.4), rr(.35, .6), .9, .3, .29, .28, .5, { drag: 2.2, rise: .2 });
        fxSparks(mz.x + dx * .2, mz.y, mz.z + dz * .2, 8, 5, 3, 1.8, .6, { lo: 0, hi: .6 });
        sfx('cannon', this.x, this.z, 1, Math.min(1, lvl / 4)); FX.shake = Math.min(1, FX.shake + .12);
      }
    } else this.gunYaw = angDamp(this.gunYaw, this.yaw + Math.sin(G.t * .3 + this.idx) * .7, 1.2, dt);
    this.carriage.rotation.y = this.gunYaw - this.yaw;
    const k = this.recoil; this.barrel.position.z = -.3 * k * k; this.barrel.rotation.x = -.42 - .1 * k * k;
    if (this.cool > 0 && this.cool < 1.2 && rnd() < dt * 5) { this.carriage.updateMatrixWorld(true); const mz = _tv.set(0, 0, this.mounts.gunLen - .2).applyMatrix4(this.barrel.matrixWorld); fxSmoke(mz.x, mz.y, mz.z, rr(-.1, .1), rr(.3, .6), rr(-.1, .1), 1.2, .18, .35, .3, .3, .3, .22, { drag: 1 }); }
  }
  updSpire(dt, d, lvl) {
    const tgt = findTarget(this.x, this.z, this.range, true, true);
    const was = this.charge;
    this.charge = tgt ? Math.min(1, this.charge + dt / (d.rate[lvl] * cdMul(this))) : Math.max(0, this.charge - dt * .25);
    if (was < .68 && this.charge >= .68 && tgt) sfx('charge', this.x, this.z, .5);
    const c = this.charge, pulse = .85 + .15 * Math.sin(G.t * (6 + c * 20));
    this.spin += dt * (.8 + c * 5); this.core.rotation.y = this.spin; this.core.position.y = Math.sin(G.t * 1.6 + this.idx) * .05;
    this.shards.forEach((s, i) => { const a = this.spin * .7 + i * TAU / this.shards.length; s.position.set(Math.cos(a) * .58, Math.sin(a * 1.3) * .14 - .05, Math.sin(a) * .58); s.rotation.y = -a * 2; });
    if (this.ringG) this.ringG.rotation.y = -this.spin * .25;
    const k = (.9 + 4.5 * c * c) * pulse * this.appear; this.cmat.color.setRGB(.28 * k, .62 * k, 1.15 * k);
    this.em.I = (d.light[lvl] + 70 * c * c) * pulse;
    const cp = this.w(this.mounts.crystal, _ap);
    FX.add.push(cp.x, cp.y, cp.z, 1.5 + c, 1.5 + c, 0, 0, .25, .55, 1.0, (.1 + .22 * c) * pulse, 2, 0, 0, 0);
    if (c > .5 && rnd() < dt * 14 * c) { const a = rnd() * TAU; fxBolt([cp.x, cp.y, cp.z], [cp.x + Math.cos(a) * .7, cp.y + rr(-.5, .5), cp.z + Math.sin(a) * .7], .1, [.45, .7, 1.4], .035); }
    if (c >= 1 && tgt) {
      this.charge = 0; let from = [cp.x, cp.y, cp.z], cur = tgt, dmg = d.dmg[lvl]; const hit = [];
      for (let j = 0; j < d.jumps[lvl] + MOD.jumps && cur; j++) {
        hit.push(cur); const to = [cur.x, cur.y + cur.hitH, cur.z];
        fxBolt(from, to, .26 - j * .015, [.5, .78, 1.6], .1 - j * .008);
        fxSparks(to[0], to[1], to[2], 5, 3.5, 1.2, 2, 4, { grav: 3, size: .06 }); fxTimed(2, to[0], to[1], to[2], 1.6, 1.6, .5, .9, 2, .7, .16);
        const cx = cur.x, cz = cur.z; slowMonster(cur, d.slow[lvl], d.slowT[lvl]); hitMonster(cur, dmg, 'bolt', 0, 0, this);
        dmg *= .86; from = to; let nb = null, nd = 3.0 * 3.0;
        for (const m of G.mons) { if (m.dead || m.hp <= 0 || !m.vis || hit.includes(m)) continue; const dd = dist2(cx, cz, m.x, m.z); if (dd < nd) { nd = dd; nb = m; } }
        cur = nb;
      }
      lightFlash(tgt.x, tgt.y + 1.2, tgt.z, 0x9fd0ff, 520, .22, 16); lightFlash(cp.x, cp.y, cp.z, 0x9fd0ff, 300, .18, 12);
      sfx('zap', this.x, this.z, 1, lvl / 2); FX.shake = Math.min(1, FX.shake + .08);
    }
  }
  updFrost(dt, d, lvl) {
    const tgt = findTarget(this.x, this.z, this.range, true, true);
    this.charge = tgt ? Math.min(1, this.charge + dt / (d.rate[lvl] * cdMul(this))) : Math.max(0, this.charge - dt * .5);
    const c = this.charge; this.spin += dt * (.7 + c * 3);
    this.core.rotation.y = this.spin; this.core.position.y = Math.sin(G.t * 1.4 + this.idx) * .05;
    this.shards.forEach((s, i) => { const a = this.spin * .8 + i * TAU / this.shards.length; s.position.set(Math.cos(a) * .5, Math.sin(a * 1.5) * .12, Math.sin(a) * .5); s.rotation.y = -a * 2; });
    const k = (.8 + 2.4 * c * c) * this.appear; this.cmat.color.setRGB(.6 * k, .85 * k, 1.15 * k); this.em.I = d.light[lvl] + 45 * c * c;
    const cp = this.w(this.mounts.crystal, _ap);
    FX.add.push(cp.x, cp.y, cp.z, 1.2 + c, 1.2 + c, 0, 0, .4, .7, 1.1, .1 + .18 * c, 2, 0, 0, 0);
    if (c >= 1 && tgt) {
      this.charge = 0; const r = this.range;
      fxTimed(4, this.x, this.y + .1, this.z, r * 2, r * 2, .6, 1.0, 1.8, .7, .6, { ground: true });
      fxTimed(4, this.x, this.y + .12, this.z, r * 1.2, r * 1.2, 1.2, 1.7, 2.4, .5, .4, { ground: true });
      fxTimed(2, cp.x, cp.y, cp.z, 3.2, 3.2, .6, .9, 1.6, .6, .3);
      for (let i = 0, n = fxN(22); i < n; i++) { const a = rnd() * TAU, q = rr(.4, r); fxPart(this.x + Math.cos(a) * q, this.y + rr(.2, 1.3), this.z + Math.sin(a) * q, 0, rr(.2, .8), 0, rr(.5, 1), rr(.04, .07), 1.4, 1.8, 2.4, { drag: 1 }); }
      for (let i = 0, n = fxN(10); i < n; i++) { const a = i / n * TAU + rnd() * .3, q = r * rr(.55, .95), x = this.x + Math.cos(a) * q, z = this.z + Math.sin(a) * q; fxPart(x, G.B.heightAt(x, z) + .05, z, 0, rr(3, 4.5), 0, rr(.25, .4), rr(.07, .1), 1.6, 2.1, 2.8, { grav: 14, streak: 1 }); }
      for (const m of G.mons) { if (m.dead || m.hp <= 0 || !m.vis) continue; if (dist2(this.x, this.z, m.x, m.z) > r * r) continue; slowMonster(m, d.slow[lvl], d.slowT[lvl]); if (m.elite !== 'warded') m.frostT = Math.max(m.frostT || 0, d.slowT[lvl]); hitMonster(m, d.dmg[lvl], 'cold', 0, 0, this); }
      // Ice shards thrown outward and a low frost mist, so the pulse reads at a glance.
      for (let i = 0, n = fxN(16); i < n; i++) { const a = i / n * TAU + rnd() * .2; fxPart(this.x + Math.cos(a) * .6, this.y + rr(.3, .9), this.z + Math.sin(a) * .6, Math.cos(a) * rr(6, 12), rr(1, 3.2), Math.sin(a) * rr(6, 12), rr(.5, .9), rr(.05, .09), .85, 1.6, 2.7, { drag: .3, grav: 6, streak: 1 }); }
      fxRing(this.x, this.y + .1, this.z, r * .7, [1.1, 1.8, 2.6], .9, .5);
      for (let i = 0; i < 6; i++) { const a = rnd() * TAU, q = rr(.3, r * .8); fxSmoke(this.x + Math.cos(a) * q, this.y + .3, this.z + Math.sin(a) * q, rr(-.5, .5), rr(.2, .5), rr(-.5, .5), rr(1.2, 2), rr(.8, 1.3), 1.4, .75, .9, 1.25, .2, { drag: .5, rise: .1 }); }
      lightFlash(cp.x, cp.y, cp.z, 0xa0d8ff, 260, .25, 12); sfx('charge', this.x, this.z, .7, .8);
    }
  }
  updBallista(dt, d, lvl) {
    const tgt = findTarget(this.x, this.z, this.range, false, true);
    this.recoil = Math.max(0, this.recoil - dt * 2);
    if (tgt) {
      const q = aimPoint(tgt, .15, _ap2), want = Math.atan2(q.x - this.x, q.z - this.z); this.gunYaw = angDamp(this.gunYaw, want, 6, dt);
      if (Math.abs(angDiff(this.gunYaw, want)) < .08 && this.cool <= 0) { this.cool = d.rate[lvl] * cdMul(this) * rr(.95, 1.05); this.recoil = 1; this.fireBolt(d, lvl); }
    } else this.gunYaw = angDamp(this.gunYaw, this.yaw + Math.sin(G.t * .3 + this.idx) * .6, 1.2, dt);
    this.carriage.rotation.y = this.gunYaw - this.yaw; this.carriage.position.y = this.mounts.gun[1] - .04 * this.recoil;
  }
  fireBolt(d, lvl) {
    const dx = Math.sin(this.gunYaw), dz = Math.cos(this.gunYaw), sc = this.sc || 1, y0 = this.y + (this.mounts.gun[1] + .16) * sc, x0 = this.x + dx * .6 * sc, z0 = this.z + dz * .6 * sc, len = this.range * 1.15, hits = [];
    for (const m of G.mons) { if (m.dead || m.hp <= 0 || m.fly || !m.vis) continue; const rx = m.x - x0, rz = m.z - z0, along = rx * dx + rz * dz; if (along < 0 || along > len) continue; if (Math.abs(rx * dz - rz * dx) < m.rad + .4) hits.push([along, m]); }
    hits.sort((a, b) => a[0] - b[0]); const n = Math.min(hits.length, d.pierce[lvl]);
    const end = n >= d.pierce[lvl] ? hits[n - 1][0] + .5 : len, x1 = x0 + dx * end, z1 = z0 + dz * end, y1 = Math.max(G.B.heightAt(x1, z1) + .6, y0 - 1.2);
    fxBeam([x0, y0, z0], [x1, y1, z1], .3, [2.4, 1.9, 1.2], .05);
    fxTimed(2, x0, y0, z0, 1.6, 1.6, 2.4, 1.8, 1, .7, .12); fxSmoke(x0, y0, z0, dx * .8, .4, dz * .8, 1, .35, .9, .3, .28, .26, .35, { drag: 2 });
    fxSparks(x0 + dx * .4, y0, z0 + dz * .4, 10, 4.5, 2.3, 1.8, .9, { lo: 0, hi: .7, size: .05 });
    fxRing(x0, Math.max(G.B.heightAt(x0, z0) + .05, y0 - 1), z0, 1.5, [2.4, 1.9, 1.2], .35, .5);
    if (n < d.pierce[lvl]) { const gy = G.B.heightAt(x1, z1); fxDust(x1, gy, z1, fxN(4), .5, { speed: 2 }); fxTimed(4, x1, gy + .08, z1, 1.6, 1.6, 1.6, 1.2, .7, .5, .3, { ground: true }); }
    let dmg = d.dmg[lvl];
    for (let i = 0; i < n; i++) { const m = hits[i][1]; fxSparks(m.x, m.y + m.hitH, m.z, 6, 4, 2.6, 1.8, 1.0, { size: .06, grav: 6 }); hitMonster(m, dmg, 'pierce', dx, dz, this); dmg *= .85; }
    sfx('bow', this.x, this.z, 1, .05); if (n) sfx('arrowHit', hits[0][1].x, hits[0][1].z, .8, .2); FX.shake = Math.min(1, FX.shake + .05);
  }
  updAltar(dt, d, lvl) {
    const tgt = findTarget(this.x, this.z, this.range, false, true);
    if (tgt && this.cool <= 0) {
      this.cool = d.rate[lvl] * cdMul(this) * rr(.95, 1.05); const yaw = Math.atan2(tgt.x - this.x, tgt.z - this.z); this.sprayYaw = yaw; this.spray = .45;
      for (const m of G.mons) {
        if (m.dead || m.hp <= 0 || m.fly || !m.vis) continue; const dx = m.x - this.x, dz = m.z - this.z, dd = Math.hypot(dx, dz);
        if (dd > this.range + m.rad || Math.abs(angDiff(yaw, Math.atan2(dx, dz))) > .55 + m.rad / Math.max(dd, .5)) continue;
        hitMonster(m, d.dmg[lvl] * .6, 'fire', dx / (dd || 1), dz / (dd || 1), this);
        if (!m.dead && m.hp > 0 && m.elite !== 'warded') { m.burnT = 3; m.burnD = Math.max(m.burnD || 0, d.dmg[lvl]); m.burnBy = this; }
      }
      sfx('ignite', this.x, this.z, .9, .6);
      const hx = this.x + Math.sin(yaw) * this.range * .6, hz = this.z + Math.cos(yaw) * this.range * .6, hy = G.B.heightAt(hx, hz);
      fxTimed(4, hx, hy + .08, hz, 3.2, 3.2, 2.2, .8, .2, .45, .5, { ground: true }); lightFlash(hx, hy + .6, hz, 0xff7a30, 360, .35, 12);
      for (let i = 0, n = fxN(4); i < n; i++) fxSmoke(hx + rr(-.6, .6), hy + .3, hz + rr(-.6, .6), rr(-.2, .2), rr(.6, 1.2), rr(-.2, .2), rr(1.2, 2), .5, 1.2, .2, .17, .15, .3, { drag: .8, rise: .2 });
    }
    const bp = this.w(this.mounts.flame, _ap);
    // The bowl always breathes fire, so the tower never looks idle.
    if (rnd() < dt * 9) fxPart(bp.x + rr(-.22, .22), bp.y + rr(0, .2), bp.z + rr(-.22, .22), rr(-.25, .25), rr(.9, 1.8), rr(-.25, .25), rr(.5, .95), rr(.05, .09), 2.6, rr(.8, 1.2), .22, { drag: .6, rise: .7 });
    if (this.spray > 0) {
      this.spray -= dt; const p = bp;
      for (let i = 0, n = fxN(9); i < n; i++) { const a = this.sprayYaw + rr(-.5, .5), sp = rr(4, 8.5); fxPart(p.x, p.y + .15, p.z, Math.sin(a) * sp, rr(.2, 1.4), Math.cos(a) * sp, rr(.35, .65), rr(.1, .22), 2.8, rr(.9, 1.4), .25, { drag: 2.2, rise: .5 }); }
      // A tongue of flame down the firing line.
      fxBeam([p.x, p.y + .2, p.z], [p.x + Math.sin(this.sprayYaw) * this.range * .62, p.y + .3, p.z + Math.cos(this.sprayYaw) * this.range * .62], .55, [2.4, .9, .25], .12);
      this.em.I = d.light[lvl] * 1.9;
    } else this.em.I = d.light[lvl] * (.92 + .08 * Math.sin(G.t * 9 + this.idx));
  }
  updBanner(dt, d, lvl) {
    this.pulse = (this.pulse || 0) + dt;
    if (this.pulse > 2.2) {
      this.pulse = 0; fxTimed(4, this.x, this.y + .1, this.z, this.range * 2, this.range * 2, 1.6, 1.1, .4, .25, .9, { ground: true });
      const top = [this.x, this.y + 2.4 + .3 * lvl, this.z];
      for (const t of G.towers) if (t !== this && t.alive && t.state === 'active' && t.kind !== 'banner' && dist2(t.x, t.z, this.x, this.z) < this.range * this.range) { fxBeam(top, [t.x, t.y + 1.6, t.z], .55, [1.6, 1.1, .35], .035); fxSpiral(t.x, t.y + .5, t.z, 5, .5, [1.6, 1.2, .4], 2); }
    }
  }
  // Hawk's nest: one marksman who waits for the toughest monster in range. Weak targets take double.
  updMarksman(dt, d, lvl) {
    let tgt = null, best = -1; const r2 = this.range * this.range;
    if (G.phase === 'play' && !TOWER_STUN) for (const m of G.mons) { if (m.dead || m.hp <= 0 || !m.vis) continue; if (dist2(this.x, this.z, m.x, m.z) > r2) continue; const sc = m.hp + (m.def.boss ? 1e5 : 0) + (m.elite ? 500 : 0); if (sc > best) { best = sc; tgt = m; } }
    const a = this.archers[0]; if (!a) return; const p = this.w(a.l, _ap), e = a.e;
    e.x = p.x; e.y = p.y - (1 - easeOut(this.appear)) * .5; e.z = p.z; a.cool -= dt;
    if (tgt) {
      a.yaw = angDamp(a.yaw, Math.atan2(tgt.x - p.x, tgt.z - p.z), 10, dt); e.pitch = clamp(Math.atan2(tgt.y + tgt.hitH - (p.y + 1), Math.hypot(tgt.x - p.x, tgt.z - p.z)) * .7 + .1, -.6, .5);
      a.draw = a.cool < .6 ? Math.min(1, a.draw + dt * 2) : Math.max(0, a.draw - dt * 6);
      if (a.cool <= 0 && a.draw > .95) {
        a.cool = d.rate[lvl] * cdMul(this) * rr(.95, 1.05); a.draw = 0;
        const weak = tgt.hp < tgt.maxHp * .3, from = [p.x + Math.sin(a.yaw) * .3, p.y + 1.05, p.z + Math.cos(a.yaw) * .3], to = [tgt.x, tgt.y + tgt.hitH, tgt.z];
        fxBeam(from, to, .22, weak ? [2.6, .9, .6] : [2.4, 2.2, 1.6], .03);
        fxSparks(to[0], to[1], to[2], 8, 4.5, 2.6, 2.2, 1.4, { size: .06, grav: 6 }); fxTimed(2, to[0], to[1], to[2], 1.4, 1.4, 2.4, 2, 1.2, .8, .14);
        if (weak) UI.floatText(to[0], to[1] + 1.2, to[2], 'x2', '#ff9a7a', 0, 0);
        hitMonster(tgt, d.dmg[lvl] * (weak ? 2 : 1), 'pierce', Math.sin(a.yaw), Math.cos(a.yaw), this);
        sfx('bow', p.x, p.z, 1, .9); sfx('arrowHit', to[0], to[2], .9, .1);
      }
    } else { a.draw = Math.max(0, a.draw - dt * 3); a.yaw = angDamp(a.yaw, this.yaw + Math.sin(G.t * .4 + this.idx) * .8, 1.5, dt); e.pitch = damp(e.pitch, 0, 4, dt); if (a.cool < .6) a.cool = .6; }
    e.yaw = a.yaw; e.draw = a.draw; e.scale = .9 * (.3 + .7 * this.appear);
    rigHuman(KIT.foot, SPEC.foot, e);
  }
  // Thunder bell: rings when monsters come near. Every ground monster in range is stunned.
  updBell(dt, d, lvl) {
    const tgt = findTarget(this.x, this.z, this.range, false, true);
    this.swing = Math.max(0, this.swing - dt * .9);
    this.bellMesh.rotation.x = Math.sin(G.t * 11) * .55 * this.swing * this.swing; this.bellMesh.rotation.z = Math.sin(G.t * 7 + 1) * .12 * this.swing;
    if (tgt && this.cool <= 0) {
      this.cool = d.rate[lvl] * cdMul(this) * rr(.95, 1.05); this.swing = 1; const r = this.range, by = this.y + this.mounts.bell[1] * (this.sc || 1);
      fxRing(this.x, this.y, this.z, r, [2.2, 1.8, .7], .55, .8); fxRing(this.x, this.y, this.z, r * .55, [2.6, 2.2, 1.2], .4, .9);
      fxTimed(2, this.x, by - .3, this.z, 3, 3, 2.2, 1.9, 1, .6, .25); lightFlash(this.x, by, this.z, 0xffe0a0, 520, .3, 16);
      for (let i = 0, n = fxN(16); i < n; i++) { const a = i / n * TAU; fxPart(this.x + Math.cos(a) * .6, this.y + .4, this.z + Math.sin(a) * .6, Math.cos(a) * 7, rr(.2, .8), Math.sin(a) * 7, rr(.35, .5), rr(.05, .08), 2.4, 2, 1, { drag: 3 }); }
      for (const m of G.mons) { if (m.dead || m.hp <= 0 || m.fly || !m.vis) continue; if (dist2(this.x, this.z, m.x, m.z) > r * r) continue; stunMonster(m, d.stun[lvl]); hitMonster(m, d.dmg[lvl], 'blast', 0, 0, this); }
      sfx('clash', this.x, this.z, 1.1, .1); sfx('zap', this.x, this.z, .5, .3); FX.shake = Math.min(1, FX.shake + .08);
    }
  }
  // Plague cauldron: lobs a glob of poison. Where it lands, a pool poisons whatever walks through.
  updCauldron(dt, d, lvl) {
    const tgt = findTarget(this.x, this.z, this.range, false, true, d.minRange), mp = this.w(this.mounts.mouth, _ap);
    if (rnd() < dt * 5) fxPart(mp.x + rr(-.25, .25), mp.y, mp.z + rr(-.25, .25), 0, rr(.3, .7), 0, rr(.5, .9), rr(.05, .09), .5, 1.8, .4, { drag: 1, rise: .3 });
    FX.add.push(mp.x, mp.y + .05, mp.z, 1.3, 1.3, 0, 0, .3, 1.1, .2, .16, 2, 0, 0, 0);
    if (tgt && this.cool <= 0) {
      this.cool = d.rate[lvl] * cdMul(this) * rr(.95, 1.05);
      const dist = Math.hypot(tgt.x - this.x, tgt.z - this.z), T = clamp(dist / 7, .7, 1.2), q = aimPoint(tgt, T, _ap2), gy = G.B.heightAt(q.x, q.z);
      G.shells.push({ x0: mp.x, y0: mp.y, z0: mp.z, tx: q.x, ty: gy + .05, tz: q.z, t: 0, T, dmg: d.dmg[lvl], splash: d.pool[lvl], tower: this, x: mp.x, y: mp.y, z: mp.z, sm: 0, arc: 1.8 + dist * .2, poison: true });
      for (let i = 0; i < 6; i++) fxPart(mp.x, mp.y + .1, mp.z, rr(-1, 1), rr(1.5, 3), rr(-1, 1), rr(.4, .7), rr(.06, .1), .5, 2, .4, { grav: 6 });
      sfx('splash', this.x, this.z, .8, .4);
    }
    for (let i = this.pools.length - 1; i >= 0; i--) {
      const pl = this.pools[i]; pl.t -= dt; if (pl.t <= 0) { this.pools.splice(i, 1); continue; }
      if (rnd() < dt * 6) { const a = rnd() * TAU, q = rnd() * pl.r; fxPart(pl.x + Math.cos(a) * q, pl.y + .1, pl.z + Math.sin(a) * q, 0, rr(.3, .8), 0, rr(.4, .8), rr(.05, .09), .4, 1.7, .35, { drag: 1, rise: .4 }); }
      pl.tick -= dt; if (pl.tick > 0) continue; pl.tick = .5;
      for (const m of G.mons) { if (m.dead || m.hp <= 0 || m.fly || !m.vis) continue; if (dist2(pl.x, pl.z, m.x, m.z) < (pl.r + m.rad) * (pl.r + m.rad)) poisonMonster(m, pl.dmg, this); }
    }
  }
  // Sun prism: a steady beam. Its damage climbs while it stays on the same monster.
  updPrism(dt, d, lvl) {
    let tgt = this.beamOn && !this.beamOn.dead && this.beamOn.hp > 0 && this.beamOn.vis && dist2(this.x, this.z, this.beamOn.x, this.beamOn.z) < this.range * this.range && !TOWER_STUN && G.phase === 'play' ? this.beamOn : null;
    if (!tgt) { tgt = findTarget(this.x, this.z, this.range, true, true); if (tgt !== this.beamOn) this.lock = 0; this.beamOn = tgt; }
    this.lock = tgt ? Math.min(3, this.lock + dt) : 0;
    const k = 1 + (d.ramp[lvl] - 1) * (this.lock / 3), heat = this.lock / 3;
    this.spin += dt * (1 + heat * 6); this.core.rotation.y = this.spin; this.core.position.y = Math.sin(G.t * 1.5 + this.idx) * .05;
    this.shards.forEach((s, i) => { const a = this.spin * .9 + i * TAU / this.shards.length; s.position.set(Math.cos(a) * .5, Math.sin(a * 1.2) * .1, Math.sin(a) * .5); s.rotation.y = -a * 2; });
    const glow = (1 + 3 * heat) * this.appear; this.cmat.color.setRGB(1.3 * glow, (1 - .5 * heat) * glow, .35 * glow); this.em.r = 1; this.em.g = .75 - .35 * heat; this.em.b = .3; this.em.I = d.light[lvl] + 80 * heat;
    const cp = this.w(this.mounts.crystal, _ap);
    FX.add.push(cp.x, cp.y, cp.z, 1.4 + heat * 1.6, 1.4 + heat * 1.6, 0, 0, 1.2, .8 - .4 * heat, .25, .14 + .2 * heat, 2, 0, 0, 0);
    if (tgt) {
      const to = [tgt.x, tgt.y + tgt.hitH, tgt.z];
      fxBeam([cp.x, cp.y, cp.z], to, dt * 1.6, [2.4, 1.7 - heat, .5], .035 + .06 * heat);
      if (rnd() < dt * (8 + heat * 20)) fxSparks(to[0], to[1], to[2], 2, 2.5, 2.6, 1.6, .5, { size: .05, grav: 4 });
      FX.add.push(to[0], to[1], to[2], .9 + heat, .9 + heat, 0, 0, 2.4, 1.4, .4, .35, 2, 0, 0, 0);
      this.tickT = (this.tickT || 0) - dt; if (this.tickT <= 0) { this.tickT = .2; hitMonster(tgt, d.dmg[lvl] * k * .2 / cdMul(this), 'fire', 0, 0, this); }
      if (heat >= 1 && !this.hot) { this.hot = true; sfx('charge', this.x, this.z, .6, .9); } if (heat < 1) this.hot = false;
    }
  }
  // Gale shrine: a gust that throws ground monsters back along the road. Bosses barely budge.
  updGale(dt, d, lvl) {
    const tgt = findTarget(this.x, this.z, this.range, false, true);
    this.spinV = damp(this.spinV, tgt ? 3 : 1, 2, dt); if (this.rotor) this.rotor.rotation.y += dt * this.spinV * 2.2;
    if (rnd() < dt * 3) { const a = rnd() * TAU; fxPart(this.x + Math.cos(a) * .9, this.y + rr(.4, 1.6), this.z + Math.sin(a) * .9, -Math.sin(a) * 1.5, .2, Math.cos(a) * 1.5, rr(.6, 1), rr(.04, .06), 1.6, 1.9, 2.2, { drag: .5 }); }
    if (tgt && this.cool <= 0) {
      this.cool = d.rate[lvl] * cdMul(this) * rr(.95, 1.05); this.spinV = 9; const r = this.range;
      fxRing(this.x, this.y, this.z, r, [1.4, 1.9, 2.4], .6, .6); fxSpiral(this.x, this.y + .2, this.z, 24, r * .55, [1.3, 1.7, 2.2], 2.4);
      for (const m of G.mons) {
        if (m.dead || m.hp <= 0 || m.fly || !m.vis) continue; if (dist2(this.x, this.z, m.x, m.z) > r * r) continue;
        const push = d.push[lvl] * (m.def.boss ? .15 : 1 / Math.sqrt(Math.max(1, m.mass)));
        m.ks = Math.min(m.ks || 0, -push * 7); hitMonster(m, d.dmg[lvl], 'blast', 0, 0, this);
        for (let i = 0; i < 3; i++) fxPart(m.x, m.y + .3, m.z, rr(-1, 1), rr(.5, 1.5), rr(-1, 1), .5, .06, 1.6, 2, 2.4, { drag: 2 });
      }
      sfx('ignite', this.x, this.z, .8, .05); fxDust(this.x, this.y + .2, this.z, fxN(8), r * .5, { speed: 4 });
    }
  }
  updGuard(dt, d, lvl) {
    for (let i = this.men.length - 1; i >= 0; i--) if (this.men[i].gone) this.men.splice(i, 1);
    if (this.men.length < d.n[lvl] && !(this.down > 0)) { this.respawn -= dt; if (this.respawn <= 0) { this.respawn = this.men.length === 0 && G.t < 4 ? .5 : d.rate[lvl] * cdMul(this); spawnFootman(this); } }
  }
  dispose() { clearTowerShots(this); this.alive = false; this.em.alive = false; LT.emitters[this.idx] = null; this.clearModel(false); R.scene.remove(this.group); this.pad.tower = null; }
}
const _ap2 = { x: 0, y: 0, z: 0, tx: 0, tz: 0 };

function shootArrow(x, y, z, m, dmg, tower, style) {
  const dist = Math.hypot(m.x - x, m.z - z), T = clamp(dist / 14, .22, .62), q = aimPoint(m, T, _ap2);
  G.arrows.push({ x0: x, y0: y, z0: z, tx: q.x, ty: q.y, tz: q.z, t: 0, T, m, dmg, tower, x, y, z, dx: 0, dy: 0, dz: 1, arc: .25 + dist * .07, alive: true, lI: 22, lCol: 0xff9040, lx: x, ly: y, lz: z, lseed: rnd() * 9, ember: 0, bolt: style === 'bolt' });
  boonShot(G.arrows[G.arrows.length - 1]); // Boon: Twin Fletch may loose a second arrow (63-mods.js)
}
function arrowMatrix(x, y, z, dx, dy, dz) { _tq.setFromUnitVectors(_tz, _tv.set(dx, dy, dz).normalize()); return _tm.compose(_tv.set(x, y, z), _tq, _ts.set(1, 1, 1)); }
function updateProjectiles(dt) {
  const A = G.arrows, B = G.B;
  for (let i = A.length - 1; i >= 0; i--) {
    const a = A[i]; a.t += dt; const u = Math.min(1, a.t / a.T), m = a.m;
    if (m && !m.dead && m.hp > 0) { const q = aimPoint(m, Math.max(0, a.T - a.t), _ap2), k = Math.min(1, dt * 9); a.tx = lerp(a.tx, q.x, k); a.ty = lerp(a.ty, q.y, k); a.tz = lerp(a.tz, q.z, k); }
    const px = a.x, py = a.y, pz = a.z;
    a.x = lerp(a.x0, a.tx, u); a.z = lerp(a.z0, a.tz, u); a.y = lerp(a.y0, a.ty, u) + a.arc * 4 * u * (1 - u);
    const dx = a.x - px, dy = a.y - py, dz = a.z - pz, l = Math.hypot(dx, dy, dz) || 1; a.dx = dx / l; a.dy = dy / l; a.dz = dz / l;
    a.lx = a.x; a.ly = a.y; a.lz = a.z;
    KIT.arrow.put(arrowMatrix(a.x, a.y, a.z, a.dx, a.dy, a.dz), 0, null);
    const hx = a.x + a.dx * .25, hy = a.y + a.dy * .25, hz = a.z + a.dz * .25;
    if (a.bolt) { FX.segs.push(hx, hy, hz, .04, hx - a.dx * 1.3, hy - a.dy * 1.3, hz - a.dz * 1.3, .0, 1.3, 1.7, 2.6, .8); FX.add.push(hx, hy, hz, .35, .35, 0, 0, 1.6, 2, 3, .8, 0, 0, 0, 0); }
    else { FX.segs.push(hx, hy, hz, .055, hx - a.dx * .95, hy - a.dy * .95, hz - a.dz * .95, .0, 2.6, 1.05, .25, .85);
    FX.add.push(hx, hy, hz, .3, .3, 0, 0, 3.6, 1.9, .5, 1, 0, 0, 0, 0); FX.add.push(hx, hy, hz, 1.0, 1.0, 0, 0, 1, .45, .12, .22, 2, 0, 0, 0); }
    if (!a.bolt) a.ember += dt * 26; while (a.ember > 1) { a.ember -= 1; fxPart(hx, hy, hz, rr(-.4, .4), rr(-.1, .6), rr(-.4, .4), rr(.25, .6), .05, 2.6, 1.1, .2, { drag: 1.5, rise: .6 }); }
    if (u >= 1) {
      a.alive = false; swapRemove(A, i);
      if (m && !m.dead && m.hp > 0 && dist2(a.tx, a.tz, m.x, m.z) < 1.0) {
        fxSparks(a.x, a.y, a.z, 5, 3, 3, 1.5, .4, { size: .055, grav: 6 }); fxTimed(2, a.x, a.y, a.z, .9, .9, 1.6, .8, .25, .8, .12);
        sfx('arrowHit', a.x, a.z, .55, rnd()); hitMonster(m, a.dmg, 'arrow', a.dx, a.dz, a.tower);
        boonHit(a, m); // Boon: Through-Shot flies on to the next monster (63-mods.js)
      } else if (!m || !m.fly) {
        const gy = B.heightAt(a.x, a.z);
        G.stuck.push({ x: a.x, y: gy + .12, z: a.z, dx: a.dx, dy: Math.min(-.5, a.dy), dz: a.dz, life: 3.2 });
        fxSparks(a.x, gy + .1, a.z, 3, 2, 3, 1.5, .4, { size: .05 });
      }
    }
  }
  const St = G.stuck;
  for (let i = St.length - 1; i >= 0; i--) {
    const s = St[i]; s.life -= dt; if (s.life <= 0) { swapRemove(St, i); continue; }
    KIT.arrow.put(arrowMatrix(s.x, s.y - Math.max(0, .5 - s.life) * .5, s.z, s.dx, s.dy, s.dz), 0, null);
    if (s.life > 1.4) { FX.add.push(s.x - s.dx * .25, s.y - s.dy * .25 + .04, s.z - s.dz * .25, .2, .2, 0, 0, 3, 1.4, .3, Math.min(1, (s.life - 1.4)), 0, 0, 0, 0); if (rnd() < dt * 5) fxPart(s.x, s.y + .1, s.z, rr(-.1, .1), rr(.4, .9), rr(-.1, .1), .6, .045, 2.4, 1, .2, { drag: .5, wob: 1 }); }
  }
  const Sh = G.shells;
  for (let i = Sh.length - 1; i >= 0; i--) {
    const s = Sh[i]; s.t += dt; const u = Math.min(1, s.t / s.T);
    s.x = lerp(s.x0, s.tx, u); s.z = lerp(s.z0, s.tz, u); s.y = lerp(s.y0, s.ty, u) + s.arc * 4 * u * (1 - u);
    _tm.compose(_tv.set(s.x, s.y, s.z), _tq.setFromAxisAngle(_tz, s.t * 9), _ts.set(1, 1, 1)); KIT.shell.put(_tm, 0, s.poison ? POISON_TINT : null);
    if (s.poison) { FX.add.push(s.x, s.y + .05, s.z, .6, .6, 0, 0, .6, 2.6, .5, 1, 0, 0, 0, 0); if (rnd() < .5) fxPart(s.x, s.y, s.z, rr(-.2, .2), rr(-.4, .1), rr(-.2, .2), .5, .06, .5, 1.9, .4, { grav: 3 }); if (u >= 1) { swapRemove(Sh, i); poisonAt(s); } continue; }
    FX.add.push(s.x, s.y + .1, s.z, .3, .3, 0, 0, 3.2, 1.5, .3, 1, 0, 0, 0, 0);
    s.sm += dt * 30; while (s.sm > 1) { s.sm -= 1; fxSmoke(s.x, s.y, s.z, rr(-.1, .1), rr(0, .2), rr(-.1, .1), rr(.5, .9), .16, .3, .26, .25, .25, .32, { drag: 1 }); if (rnd() < .5) fxPart(s.x, s.y, s.z, rr(-.5, .5), rr(-.2, .5), rr(-.5, .5), .4, .05, 2.5, 1.1, .2, { grav: 2 }); }
    if (u >= 1) { swapRemove(Sh, i); explodeAt(s.tx, s.ty, s.tz, s.dmg, s.splash, s.tower); }
  }
}
const POISON_TINT = [.45, 1.6, .4];
function poisonAt(s) {
  const t = s.tower, x = s.tx, z = s.tz, y = G.B.heightAt(x, z), r = s.splash;
  fxTimed(4, x, y + .07, z, r * 2.2, r * 2.2, .3, 1.5, .25, .7, 3, { ground: true }); fxTimed(4, x, y + .08, z, r * 1.4, r * 1.4, .5, 2.2, .4, .5, 2.6, { ground: true });
  for (let i = 0, n = fxN(14); i < n; i++) fxPart(x, y + .2, z, rr(-2.5, 2.5), rr(1, 3.5), rr(-2.5, 2.5), rr(.4, .8), rr(.05, .1), .5, 2.1, .4, { grav: 7 });
  for (let i = 0; i < 4; i++) fxSmoke(x + rr(-.4, .4), y + .2, z + rr(-.4, .4), rr(-.3, .3), rr(.3, .8), rr(-.3, .3), rr(1.4, 2.4), .5, 1, .15, .3, .1, .3, { drag: .8, rise: .1 });
  FX.decals.add(G.B.heightAt, x, z, r * 1.1, .01, .03, .008, .7, 12); sfx('squelch', x, z, .7, .5);
  if (t && t.alive && t.pools) t.pools.push({ x, y, z, r, dmg: s.dmg, t: 3, tick: 0 });
  for (const m of G.mons) { if (m.dead || m.hp <= 0 || m.fly || !m.vis) continue; if (dist2(x, z, m.x, m.z) < (r + m.rad) * (r + m.rad)) poisonMonster(m, s.dmg, t); }
}
function explodeAt(x, y, z, dmg, splash, tower) {
  const sc = splash / 1.7;
  fxExplosion(x, y, z, sc);
  FX.decals.add(G.B.heightAt, x, z, splash * 1.2, .016, .013, .011, .85, 45);
  sfx('explode', x, z, 1, clamp(sc - .6, 0, 1));
  for (const m of G.mons) {
    if (m.dead || m.hp <= 0 || m.fly || !m.vis) continue;
    const d = Math.hypot(m.x - x, m.z - z); if (d > splash + m.rad) continue;
    const k = lerp(1, .45, sat(d / splash)), l = d || 1;
    hitMonster(m, dmg * k, 'blast', (m.x - x) / l, (m.z - z) / l, tower);
    if (MOD.frost && tower && !m.dead && m.hp > 0) slowMonster(m, MOD.frost, 2);
  }
  if (MOD.frost && tower) fxTimed(4, x, y + .08, z, splash * 2.2, splash * 2.2, .5, .9, 1.8, .55, .5, { ground: true });
  for (let i = 0; i < 5; i++) { _tm.compose(_tv.set(x + rr(-.3, .3), y + .2, z + rr(-.3, .3)), _tq.set(rr(-1, 1), rr(-1, 1), rr(-1, 1), 1).normalize(), _ts.set(.6, .6, .6)); addDebris(KIT.rubble, _tm, [.5, .45, .4], rr(-3, 3), rr(3, 6), rr(-3, 3), rr(4, 10), rr(1.6, 2.6)); }
}
