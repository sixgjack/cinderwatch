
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
  else if (kind === 'archer') {
    const bH = [.25, 1.0, 1.9][lvl], H = [2.0, 2.7, 3.35][lvl], W = [.75, .85, .93][lvl], bs = [.5, .62, .8][lvl];
    piece('base', 0, S => {
      if (lvl === 0) { S.box(1.6, .25, 1.6, 0, .125, 0, sdk, { l: L_MASON }); for (const [a, b] of corners) S.box(.3, .32, .3, a * .66, .16, b * .66, sl, { l: L_MASON }); }
      else {
        S.box(1.8, .3, 1.8, 0, .15, 0, sdk, { l: L_MASON });
        S.cyl(1.02, bH - .3, 0, .3 + (bH - .3) / 2, 0, st, { n: 4, l: L_MASON, rt: .9, r: [0, PI / 4, 0] });
        S.box(1.42, .14, 1.42, 0, bH - .04, 0, sl, { l: L_MASON });
        S.box(.3, .5, .06, 0, .56, .71, COL.black, { jit: 0 });
        if (lvl === 2) { for (const [a, b] of corners) for (let q = 0; q < 3; q++) S.box(.22, .2, .22, a * (.7 - q * .025), .5 + q * .5, b * (.7 - q * .025), sl, { l: L_MASON }); for (const sg of [-1, 1]) S.box(.06, .5, .12, sg * .7, 1.1, 0, COL.black, { jit: 0 }); }
      }
    });
    piece('posts', 1, S => {
      for (const [a, b] of corners) S.seg([a * .62, bH, b * .62], [a * (W - .1), H, b * (W - .1)], .085, .075, wd, { l: L_WOOD });
      const ym = (bH + H) / 2, r = lerp(.62, W - .1, .5);
      for (let k = 0; k < 4; k++) { const [a, b] = corners[k], [c, d] = corners[(k + 1) % 4]; S.seg([a * r, ym, b * r], [c * r, ym, d * r], .05, .05, w, { l: L_WOOD, n: 4 }); }
    });
    piece('brace', 2, S => {
      for (let k = 0; k < 4; k++) { const [a, b] = corners[k], [c, d] = corners[(k + 1) % 4]; S.seg([a * .62, bH + .1, b * .62], [c * (W - .12), H - .15, d * (W - .12)], .035, .035, w, { l: L_WOOD, n: 4 }); S.seg([c * .62, bH + .1, d * .62], [a * (W - .12), H - .15, b * (W - .12)], .035, .035, wl, { l: L_WOOD, n: 4 }); }
    });
    piece('deck', 3, S => {
      S.box(W * 2 + .16, .1, W * 2 + .16, 0, H + .05, 0, w, { l: L_WOOD }); for (const sg of [-1, 1]) S.box(W * 2 + .3, .09, .1, 0, H - .04, sg * (W - .1), wd, { l: L_WOOD });
      for (const sg of [-1, 1]) S.box(.1, .09, W * 2 + .3, sg * (W - .1), H - .04, 0, wd, { l: L_WOOD });
      if (lvl >= 1) for (const [a, b] of corners) S.seg([a * (W - .1), H - .55, b * (W - .1)], [a * (W + .06), H - .02, b * (W + .06)], .04, .04, wd, { l: L_WOOD, n: 4 });
    });
    piece('rail', 4, S => {
      const y0 = H + .1;
      for (let k = 0; k < 4; k++) {
        const ang = k * HPI, cs = Math.cos(ang), sn = Math.sin(ang);
        for (let j = 0; j < 5; j++) {
          if (k === 2 && (j === 1 || j === 2)) continue;
          const u = (j - 2) * W * .42, hh = (j & 1) ? .34 : .5, x = u * cs + (W + .02) * sn, z = -u * sn + (W + .02) * cs;
          S.box(W * .4, hh, .06, x, y0 + hh / 2, z, (j & 1) ? w : wl, { l: L_WOOD, r: [0, ang, 0] });
        }
      }
      for (const [a, b] of corners) S.box(.1, .66, .1, a * (W + .02), y0 + .33, b * (W + .02), wd, { l: L_WOOD });
      if (lvl >= 1) for (const u of lvl === 2 ? [-.5, 0, .5] : [-.35, .35]) { S.cyl(.2, .04, u, y0 + .22, W + .08, lvl === 2 ? COL.ironL : COL.clothB, { n: 8, r: [HPI, 0, 0], l: lvl === 2 ? L_METAL : L_WOOD }); S.sph(.05, u, y0 + .22, W + .11, COL.ironL, { l: L_METAL, w: 5, h: 3, smooth: false }); }
      if (lvl === 2) for (const sg of [-1, 1]) S.cyl(.2, .04, sg * (W + .08), y0 + .22, .1, COL.clothR, { n: 8, r: [0, 0, HPI], l: L_WOOD });
    });
    piece('ladder', 5, S => {
      for (const sg of [-1, 1]) S.seg([sg * .17, 0, -W - .5], [sg * .17, H + .15, -W - .06], .035, .035, wd, { l: L_WOOD, n: 4 });
      for (let y = .3; y < H; y += .34) { const u = y / (H + .15); S.box(.36, .04, .05, 0, y, lerp(-W - .5, -W - .06, u), wl, { l: L_WOOD }); }
    });
    const bx = -W + .34, bz = -W + .36, by = H + .1 + (lvl === 2 ? .35 : 0);
    piece('brazier', 6, S => { if (lvl === 2) S.cyl(.2, .38, bx, H + .29, bz, sdk, { n: 6, l: L_MASON }); brazier(S, bx, by, bz, bs); });
    if (lvl >= 1) piece('flag', 7, S => { S.seg([W - .08, H + .1, -W + .08], [W - .08, H + 1.75, -W + .08], .035, .025, wd, { l: L_WOOD, n: 4 }); const T = new Soup(); clothPanel(T, { x0: 0, x1: .62, yTop: 0, len: .36, z: 0, col: COL.clothR, rng, nx: 3, ny: 2, rag: 0, sway: 1.2 }); S.merge(T, { p: [W - .06, H + 1.7, -W + .08], ao: null }); });
    mounts.flame = [bx, by + bs * .7, bz]; mounts.flameSize = bs; mounts.top = H + 1.7;
    mounts.archers = [[[.12, H + .1, .28]], [[-.3, H + .1, .42], [.42, H + .1, .1]], [[-.35, H + .1, .5], [.5, H + .1, .3], [.25, H + .1, -.4]]][lvl];
  } else if (kind === 'bombard') {
    const Rr = [1.0, 1.08, 1.15][lvl], H = [1.1, 1.5, 1.9][lvl];
    piece('plinth', 0, S => { S.cyl(Rr + .22, .26, 0, .13, 0, sdk, { n: 10, l: L_MASON }); if (lvl === 2) S.cyl(Rr + .12, .2, 0, .36, 0, st, { n: 10, l: L_MASON }); });
    piece('drum', 1, S => {
      S.cyl(Rr, H, 0, H / 2, 0, st, { n: 10, l: L_MASON, rt: .93, jit: .03 });
      for (let c = 0; c < 2 + lvl; c++) S.cyl(Rr * (1 - .05 * (.5 + c) / (2 + lvl)) + .012, .16, 0, .35 + c * (H - .5) / (1.5 + lvl), 0, mixC(sdk, sl, rng()), { n: 10, l: L_MASON });
      S.box(.34, .55, .1, 0, .3, Rr * .97, COL.black, { jit: 0 });
    });
    if (lvl >= 1) piece('butt', 2, S => { for (let k = 0; k < 4; k++) { const a = k * HPI + PI / 4; S.box(.36, H * .8, .5, Math.cos(a) * (Rr + .06), H * .36, Math.sin(a) * (Rr + .06), sdk, { l: L_MASON, r: [0, -a + HPI, 0] }); S.box(.4, .12, .56, Math.cos(a) * (Rr + .06), H * .78, Math.sin(a) * (Rr + .06), sl, { l: L_MASON, r: [0, -a + HPI, 0] }); } });
    if (lvl >= 1) piece('bands', 3, S => { for (const y of lvl === 2 ? [H * .45, H * .8] : [H * .65]) S.cyl(Rr * .965 + .02, .07, 0, y, 0, iron, { n: 10, l: L_METAL, rough: .55 }); });
    piece('deck', 4, S => { S.cyl(Rr * .93 + .14, .16, 0, H + .02, 0, sl, { n: 10, l: L_MASON }); S.cyl(Rr * .8, .06, 0, H + .12, 0, w, { n: 10, l: L_WOOD }); });
    piece('rim', 5, S => { for (let k = 0; k < 10; k++) { if (k % 5 === 0) continue; const a = (k + .5) / 10 * TAU + HPI; S.box(.46, .34, .22, Math.cos(a) * Rr * .96, H + .27, Math.sin(a) * Rr * .96, lvl === 2 && (k & 1) ? iron : mixC(sdk, sl, rng()), { l: lvl === 2 && (k & 1) ? L_METAL : L_MASON, r: [0, -a + HPI, 0] }); } });
    piece('ammo', 6, S => { for (const [x, z] of [[-.42, -.5], [-.24, -.52], [-.33, -.36]]) S.sph(.09, x, H + .22, z, mulC(iron, .8), { l: L_METAL, w: 6, h: 4, smooth: false }); S.sph(.09, -.33, H + .36, -.46, mulC(iron, .8), { l: L_METAL, w: 6, h: 4, smooth: false }); PROP.barrel(S, .45, H + .13, -.5, .75, rng); });
    const lx = -Rr * .78, lz = .2, lh = H + 1.25 + lvl * .12;
    piece('lantern', 7, S => {
      for (const sg of lvl === 2 ? [-1, 1] : [1]) {
        const x = lx * sg;
        S.seg([x, H + .1, lz], [x, lh, lz], .04, .035, iron, { l: L_METAL, n: 4 }); S.seg([x, lh, lz], [x - sg * -.0, lh, lz + .32], .03, .03, iron, { l: L_METAL, n: 4 });
        S.box(.2, .05, .2, x, lh - .08, lz + .32, iron, { l: L_METAL }); S.box(.16, .2, .16, x, lh - .22, lz + .32, COL.ember, { emis: .8, jit: 0 }); S.box(.2, .04, .2, x, lh - .34, lz + .32, iron, { l: L_METAL });
        for (const [a, b] of corners) S.box(.025, .22, .025, x + a * .09, lh - .22, lz + .32 + b * .09, iron, { l: L_METAL });
      }
    });
    mounts.flame = [lx, lh - .3, lz + .32]; mounts.flameSize = .26 + lvl * .05; mounts.flame2 = lvl === 2 ? [-lx, lh - .3, lz + .32] : null; mounts.top = H + 1.6;
    mounts.gun = [0, H + .15, .05]; mounts.gunLen = [.95, 1.12, 1.25][lvl]; mounts.gunR = [.15, .18, .215][lvl];
  } else if (kind === 'spire') {
    const H = [2.7, 3.4, 4.1][lvl], bas = COL.basalt, basL = COL.basaltL, cu = C(0x8a5a3a);
    piece('plinth', 0, S => { S.box(1.55, .22, 1.55, 0, .11, 0, basL, { l: L_ROCK }); S.box(1.18, .2, 1.18, 0, .32, 0, bas, { l: L_ROCK }); if (lvl >= 1) for (const [a, b] of corners) S.cone(.16, .5, a * .62, .5, b * .62, basL, { n: 4, l: L_ROCK }); });
    piece('shaft', 1, S => {
      S.cyl(.62, H - .42, 0, .42 + (H - .42) / 2, 0, bas, { n: 4, l: L_ROCK, rt: .52, r: [0, PI / 4, 0], jit: .03 });
      for (let k = 0; k < 4; k++) { const a = k * HPI, n = 3 + lvl; for (let j = 0; j < n; j++) { const u = (j + .7) / (n + .6), y = .42 + u * (H - .42), rr2 = lerp(.62, .32, u) * .7072 + .012; S.box(.07, .2, .02, Math.sin(a) * rr2, y, Math.cos(a) * rr2, COL.crystal, { emis: .5, jit: 0, r: [-.12, a, 0], ro: 'YXZ' }); } }
    });
    if (lvl >= 1) piece('bands', 2, S => { for (const u of lvl === 2 ? [.3, .58, .82] : [.4, .75]) S.cyl(lerp(.62, .32, u) + .03, .09, 0, .42 + u * (H - .42), 0, cu, { n: 4, l: L_METAL, r: [0, PI / 4, 0], rough: .45 }); });
    piece('claws', 3, S => { for (let k = 0; k < 4; k++) { const a = k * HPI + PI / 4, cs = Math.cos(a), sn = Math.sin(a); S.seg([cs * .22, H - .12, sn * .22], [cs * .46, H + .26, sn * .46], .06, .045, basL, { l: L_ROCK, n: 4 }); S.seg([cs * .46, H + .26, sn * .46], [cs * .26, H + .74, sn * .26], .045, .012, lvl ? cu : basL, { l: lvl ? L_METAL : L_ROCK, n: 4 }); } S.cyl(.34, .12, 0, H - .02, 0, basL, { n: 4, l: L_ROCK, r: [0, PI / 4, 0] }); });
    mounts.crystal = [0, H + .42, 0]; mounts.crystalS = [.2, .24, .29][lvl]; mounts.shards = [0, 2, 4][lvl]; mounts.rings = lvl === 2; mounts.top = H + 1.2; mounts.flame = null; mounts.lightAt = [0, H + .45, 0];
  } else if (kind === 'frost') {
    const H = [1.9, 2.5, 3.1][lvl], ice = COL.ice;
    piece('plinth', 0, S => { S.box(1.5, .22, 1.5, 0, .11, 0, sdk, { l: L_MASON }); S.box(1.15, .2, 1.15, 0, .32, 0, sl, { l: L_MASON }); if (lvl >= 1) for (const [a, b] of corners) S.cone(.14, .45 + lvl * .12, a * .6, .42, b * .6, ice, { n: 4, l: L_ROCK, emis: .1 }); });
    piece('shaft', 1, S => { S.cyl(.42, H - .42, 0, .42 + (H - .42) / 2, 0, st, { n: 4, l: L_MASON, rt: .55, r: [0, PI / 4, 0], jit: .02 }); for (let k = 0; k < 4; k++) { const a = k * HPI; S.box(.06, H * .5, .02, Math.sin(a) * .27, .55 + H * .28, Math.cos(a) * .27, ice, { emis: .45, jit: 0, r: [-.06, a, 0], ro: 'YXZ' }); } });
    if (lvl >= 1) piece('bands', 2, S => { for (const u of lvl === 2 ? [.35, .7] : [.5]) S.cyl(lerp(.42, .23, u) + .03, .08, 0, .42 + u * (H - .42), 0, COL.ironL, { n: 4, l: L_METAL, r: [0, PI / 4, 0] }); });
    piece('claws', 3, S => { S.cyl(.3, .1, 0, H, 0, sl, { n: 4, l: L_MASON, r: [0, PI / 4, 0] }); for (let k = 0; k < 4; k++) { const a = k * HPI + PI / 4, cs = Math.cos(a), sn = Math.sin(a); S.seg([cs * .2, H, sn * .2], [cs * .34, H + .4, sn * .34], .045, .02, ice, { l: L_ROCK, n: 4, emis: .2 }); } });
    mounts.crystal = [0, H + .45, 0]; mounts.crystalS = [.18, .22, .27][lvl]; mounts.shards = [2, 3, 5][lvl]; mounts.rings = false; mounts.top = H + 1.1; mounts.flame = null; mounts.lightAt = [0, H + .45, 0];
  } else if (kind === 'ballista') {
    const H = [.9, 1.35, 1.8][lvl];
    piece('base', 0, S => { S.box(1.7, .26, 1.7, 0, .13, 0, sdk, { l: L_MASON }); if (lvl) S.box(1.5, H - .26, 1.5, 0, .26 + (H - .26) / 2, 0, st, { l: L_MASON, jit: .03 }); else for (const [a, b] of corners) S.box(.24, H, .24, a * .62, H / 2, b * .62, wd, { l: L_WOOD }); });
    piece('deck', 1, S => { S.box(1.8, .12, 1.8, 0, H + .06, 0, w, { l: L_WOOD }); for (const sg of [-1, 1]) { S.box(1.9, .1, .1, 0, H + .02, sg * .85, wd, { l: L_WOOD }); S.box(.1, .1, 1.9, sg * .85, H + .02, 0, wd, { l: L_WOOD }); } });
    if (lvl >= 1) piece('merlons', 2, S => { for (let k = 0; k < 8; k++) { if (k === 2) continue; const a = (k + .5) / 8 * TAU; S.box(.34, .3, .18, Math.cos(a) * .86, H + .27, Math.sin(a) * .86, lvl === 2 ? sl : mixC(sdk, sl, rng()), { l: L_MASON, r: [0, -a + HPI, 0] }); } });
    piece('post', 3, S => { S.cyl(.34, .08, 0, H + .16, 0, wd, { n: 8, l: L_WOOD }); S.cyl(.15, .34, 0, H + .36, 0, iron, { n: 8, l: L_METAL }); });
    const bx = -.66, bz = -.66, bs = [.36, .44, .54][lvl];
    piece('brazier', 4, S => brazier(S, bx, H + .12, bz, bs));
    mounts.gun = [0, H + .56, 0]; mounts.gunLen = [1.5, 1.75, 2.0][lvl]; mounts.flame = [bx, H + .12 + bs * .7, bz]; mounts.flameSize = bs; mounts.top = H + 1.3;
  } else if (kind === 'altar') {
    const H = [.75, 1.05, 1.35][lvl];
    piece('steps', 0, S => { S.cyl(1.0, .22, 0, .11, 0, sdk, { n: 8, l: L_MASON }); S.cyl(.8, .22, 0, .33, 0, st, { n: 8, l: L_MASON }); if (lvl >= 1) S.cyl(.62, .2, 0, .53, 0, sl, { n: 8, l: L_MASON }); });
    piece('column', 1, S => { S.cyl(.32, H - .2, 0, .44 + (H - .2) / 2 - .1, 0, st, { n: 8, l: L_MASON, rt: .8 }); });
    piece('bowl', 2, S => { S.cyl(.62, .26, 0, H + .2, 0, iron, { n: 10, l: L_METAL, rt: 1.5, rough: .55 }); S.cyl(.66, .05, 0, H + .34, 0, COL.ember, { n: 10, emis: .6, jit: 0 }); });
    if (lvl >= 1) piece('pillars', 3, S => { const ph = H + .7 + lvl * .3; for (const [a, b] of corners) { S.box(.22, ph, .22, a * .85, ph / 2, b * .85, mixC(sdk, sl, rng()), { l: L_MASON }); S.box(.3, .12, .3, a * .85, ph + .06, b * .85, sl, { l: L_MASON }); } });
    if (lvl === 2) piece('chains', 4, S => { for (const [a, b] of corners) S.seg([a * .85, H + 1.2, b * .85], [a * .45, H + .38, b * .45], .025, .025, iron, { l: L_METAL, n: 4 }); });
    mounts.flame = [0, H + .44, 0]; mounts.flameSize = [.7, .82, .95][lvl]; mounts.top = H + 1.6;
  } else if (kind === 'banner') {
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
  } else if (kind === 'marksman') {
    const H = [3.0, 3.6, 4.2][lvl];
    piece('base', 0, S => { S.cyl(1.0, .3, 0, .15, 0, sdk, { n: 8, l: L_MASON }); if (lvl === 2) for (const [a, b] of corners) S.box(.3, .5, .3, a * .7, .4, b * .7, sl, { l: L_MASON }); });
    piece('shaft', 1, S => {
      S.cyl(.62, H - .3, 0, .3 + (H - .3) / 2, 0, st, { n: 8, l: L_MASON, rt: .86, jit: .03 });
      S.box(.12, .34, .06, 0, H * .55, .57, COL.black, { jit: 0 }); S.box(.06, .34, .12, .57, H * .3, 0, COL.black, { jit: 0 });
      for (const u of lvl === 2 ? [.3, .62] : lvl ? [.5] : []) S.cyl(lerp(.62, .54, u) + .03, .1, 0, .3 + u * (H - .3), 0, sl, { n: 8, l: L_MASON });
    });
    piece('deck', 2, S => { S.cyl(.84, .16, 0, H + .08, 0, sl, { n: 8, l: L_MASON }); for (let k = 0; k < 8; k++) { if (k === 5) continue; const a = (k + .5) / 8 * TAU; S.box(.3, .3, .14, Math.cos(a) * .77, H + .31, Math.sin(a) * .77, mixC(sdk, sl, rng()), { l: L_MASON, r: [0, -a + HPI, 0] }); } });
    piece('roof', 3, S => {
      for (const [a, b] of corners) S.seg([a * .5, H + .16, b * .5], [a * .5, H + 1.4, b * .5], .045, .04, wd, { l: L_WOOD, n: 4 });
      S.cone(.98, .8, 0, H + 1.4, 0, lvl ? COL.clothB : w, { n: 8, l: lvl ? L_CLOTH : L_WOOD });
      S.seg([0, H + 2.1, 0], [0, H + 2.6, 0], .025, .02, wd, { l: L_WOOD, n: 4 });
      if (lvl === 2) { const T = new Soup(); clothPanel(T, { x0: 0, x1: .4, yTop: 0, len: .24, z: 0, col: COL.clothR, rng, nx: 2, ny: 2, rag: 0, sway: 1.2 }); S.merge(T, { p: [.02, H + 2.58, 0], ao: null }); }
    });
    piece('brazier', 4, S => brazier(S, -.48, H + .16, -.42, .28));
    mounts.flame = [-.48, H + .16 + .2, -.42]; mounts.flameSize = .28; mounts.top = H + 2.3; mounts.archers = [[[.12, H + .16, .2]]];
  } else if (kind === 'bell') {
    const H = [2.3, 2.7, 3.1][lvl];
    piece('base', 0, S => { S.box(1.7, .26, 1.4, 0, .13, 0, sdk, { l: L_MASON }); if (lvl >= 1) S.box(1.5, .2, 1.2, 0, .36, 0, sl, { l: L_MASON }); });
    piece('posts', 1, S => {
      for (const sg of [-1, 1]) {
        S.box(.24, H, .24, sg * .62, H / 2 + .2, 0, lvl === 2 ? st : wd, { l: lvl === 2 ? L_MASON : L_WOOD });
        for (const z of [-.5, .5]) S.seg([sg * .62, .3, z], [sg * .62, H * .55, 0], .05, .05, wd, { l: L_WOOD, n: 4 });
      }
    });
    piece('beam', 2, S => {
      S.box(1.62, .2, .3, 0, H + .25, 0, wd, { l: L_WOOD });
      for (const sg of [-1, 1]) S.box(1.95, .08, .6, 0, H + .55, sg * .2, lvl ? COL.clothR : w, { l: lvl ? L_CLOTH : L_WOOD, r: [sg * .55, 0, 0] });
      if (lvl === 2) S.sph(.08, 0, H + .75, 0, COL.brass, { l: L_METAL, w: 6, h: 4, smooth: false });
    });
    mounts.bell = [0, H + .15, 0]; mounts.bellS = [.34, .4, .46][lvl]; mounts.top = H + .9; mounts.flame = null; mounts.lightAt = [0, H - .4, 0];
  } else if (kind === 'cauldron') {
    const R0 = [.6, .68, .76][lvl], cy = .3 + R0;
    piece('hearth', 0, S => { S.cyl(1.0, .24, 0, .12, 0, sdk, { n: 8, l: L_MASON }); for (let k = 0; k < 7; k++) { const a = k / 7 * TAU; S.rock(.2, Math.cos(a) * .8, .32, Math.sin(a) * .8, mixC(sdk, sl, rng()), {}); } if (lvl === 2) for (const a of [.4, 2.5, 4.4]) PROP.skull(S, Math.cos(a) * .86, .44, Math.sin(a) * .86, .13, a); });
    piece('pot', 1, S => {
      S.sph(R0, 0, cy, 0, iron, { l: L_METAL, w: 10, h: 6, smooth: false, rough: .6 });
      S.cyl(R0 * .86, .1, 0, cy + R0 * .72, 0, COL.ironL, { n: 10, l: L_METAL });
      S.cyl(R0 * .78, .04, 0, cy + R0 * .76, 0, C(0x5ce040), { n: 10, emis: .7, jit: 0 });
      for (const sg of [-1, 1]) S.cyl(.09, .06, sg * R0 * .95, cy + R0 * .4, 0, COL.ironL, { n: 6, l: L_METAL, r: [0, 0, HPI] });
    });
    if (lvl >= 1) piece('rack', 2, S => { for (const sg of [-1, 1]) S.seg([sg * .95, .24, 0], [sg * .9, cy + R0 + .9, 0], .05, .045, wd, { l: L_WOOD, n: 4 }); S.seg([-.95, cy + R0 + .86, 0], [.95, cy + R0 + .86, 0], .04, .04, wd, { l: L_WOOD, n: 4 }); S.seg([.2, cy + R0 + .86, 0], [.05, cy + R0 * .7, .1], .02, .02, iron, { l: L_METAL, n: 3 }); });
    mounts.flame = [0, .34, 0]; mounts.flameSize = .32 + lvl * .04; mounts.top = cy + R0 + (lvl ? 1.1 : .5); mounts.mouth = [0, cy + R0 * .8, 0];
  } else if (kind === 'prism') {
    const H = [1.5, 1.9, 2.3][lvl];
    piece('plinth', 0, S => { S.cyl(.95, .24, 0, .12, 0, sdk, { n: 6, l: L_MASON }); S.cyl(.72, .2, 0, .34, 0, sl, { n: 6, l: L_MASON }); });
    piece('column', 1, S => { S.cyl(.34, H - .44, 0, .44 + (H - .44) / 2, 0, st, { n: 6, l: L_MASON, rt: .75 }); S.cyl(.42, .14, 0, H, 0, COL.brass, { n: 6, l: L_METAL, rough: .35 }); });
    piece('mirrors', 2, S => { const n = 3 + lvl; for (let k = 0; k < n; k++) { const a = k / n * TAU; S.seg([Math.cos(a) * .7, .44, Math.sin(a) * .7], [Math.cos(a) * .62, H - .2, Math.sin(a) * .62], .035, .03, COL.brass, { l: L_METAL, n: 4 }); S.box(.34, .46, .04, Math.cos(a) * .64, H - .05, Math.sin(a) * .64, COL.steel, { l: L_METAL, rough: .2, r: [.35, -a + HPI, 0], ro: 'YXZ' }); } });
    mounts.crystal = [0, H + .5, 0]; mounts.crystalS = [.2, .24, .28][lvl]; mounts.shards = [1, 2, 3][lvl]; mounts.rings = false; mounts.top = H + 1.2; mounts.flame = null; mounts.lightAt = [0, H + .5, 0];
  } else if (kind === 'gale') {
    const H = [1.6, 1.9, 2.2][lvl];
    piece('steps', 0, S => { S.box(1.7, .22, 1.7, 0, .11, 0, sdk, { l: L_MASON }); S.box(1.35, .18, 1.35, 0, .31, 0, sl, { l: L_MASON }); });
    piece('pillars', 1, S => { for (const [a, b] of corners) S.cyl(.11, H, a * .5, .4 + H / 2, b * .5, lvl === 2 ? st : wd, { n: 6, l: lvl === 2 ? L_MASON : L_WOOD }); });
    piece('roof', 2, S => {
      S.box(1.5, .12, 1.5, 0, H + .46, 0, wd, { l: L_WOOD });
      S.cone(1.15, .55, 0, H + .52, 0, lvl ? COL.clothB : w, { n: 4, l: lvl ? L_CLOTH : L_WOOD, r: [0, PI / 4, 0] });
      S.seg([0, H + 1.05, 0], [0, H + 1.45, 0], .035, .03, iron, { l: L_METAL, n: 4 });
    });
    piece('stone', 3, S => { S.rock(.26, 0, .62, 0, COL.ice, { sq: 1.3 }); });
    mounts.rotor = [0, H + 1.45, 0]; mounts.rotorN = 3 + lvl; mounts.top = H + 1.8; mounts.flame = null; mounts.lightAt = [0, .9, 0];
  } else {
    const W = [1.5, 1.7, 1.9][lvl], D = [1.3, 1.4, 1.5][lvl], wh = [1.05, 1.25, 1.5][lvl], stoneWalls = lvl === 2;
    piece('floor', 0, S => { S.box(W + .5, .16, D + .7, 0, .08, .1, sdk, { l: L_MASON }); S.box(.7, .1, .4, 0, .05, D / 2 + .55, st, { l: L_MASON }); });
    piece('walls', 1, S => {
      const wc = stoneWalls ? st : C(0x8f8468), wlay = stoneWalls ? L_MASON : L_PLAIN;
      if (lvl === 1) S.box(W + .04, .5, D + .04, 0, .41, 0, st, { l: L_MASON });
      S.box(W, wh, D, 0, .16 + wh / 2, 0, wc, { l: wlay, jit: .03 });
      if (!stoneWalls) { for (const [a, b] of corners) S.box(.12, wh + .04, .12, a * W / 2, .16 + wh / 2, b * D / 2, wd, { l: L_WOOD }); for (const sg of [-1, 1]) { S.box(W, .1, .08, 0, .16 + wh * .55, sg * D / 2, wd, { l: L_WOOD }); S.seg([sg * W * .5, .2, D / 2 + .01], [sg * W * .22, .16 + wh, D / 2 + .01], .04, .04, wd, { l: L_WOOD, n: 4 }); } S.box(.08, .1, D, W / 2, .16 + wh * .55, 0, wd, { l: L_WOOD }); S.box(.08, .1, D, -W / 2, .16 + wh * .55, 0, wd, { l: L_WOOD }); }
      S.box(.5, .82, .12, 0, .57, D / 2, COL.black, { jit: 0 }); S.box(.66, .1, .16, 0, 1.02, D / 2 + .02, wd, { l: L_WOOD }); for (const sg of [-1, 1]) S.box(.09, .86, .16, sg * .29, .59, D / 2 + .02, wd, { l: L_WOOD });
      S.box(.24, .24, .08, W * .32, .16 + wh * .62, D / 2 + .01, COL.black, { jit: 0 }); S.box(.08, .3, .3, W / 2 + .01, .16 + wh * .6, 0, COL.black, { jit: 0 });
    });
    piece('roof', 2, S => {
      const rl = lvl === 0 ? L_THATCH : L_SLATE, rc = lvl === 0 ? COL.thatch : COL.slate, y0 = .16 + wh, rh = [.75, .85, .9][lvl], sl2 = Math.atan2(rh, D / 2 + .2), len = Math.hypot(rh, D / 2 + .2) + .12;
      for (const sg of [-1, 1]) S.box(W + .36, .09, len, 0, y0 + rh / 2 - .02, sg * (D / 4 + .1), rc, { l: rl, r: [sg * sl2, 0, 0] });
      for (const sg of [-1, 1]) { const T = [[sg * W / 2, y0, -D / 2], [sg * W / 2, y0, D / 2], [sg * W / 2, y0 + rh, 0]]; const gc = stoneWalls ? st : C(0x8f8468); if (sg > 0) S.tri(T[0], T[2], T[1], gc, stoneWalls ? L_MASON : L_PLAIN, .95); else S.tri(T[0], T[1], T[2], gc, stoneWalls ? L_MASON : L_PLAIN, .95); }
      S.box(W + .44, .1, .14, 0, y0 + rh + .02, 0, wd, { l: L_WOOD });
      S.box(.26, .5, .26, -W * .3, y0 + rh * .7 + .1, -D * .2, sdk, { l: L_MASON });
    });
    piece('rack', 3, S => { const x = -W / 2 - .28; S.box(.06, .7, .06, x, .5, -.3, wd, { l: L_WOOD }); S.box(.06, .7, .06, x, .5, .3, wd, { l: L_WOOD }); S.box(.05, .05, .7, x, .78, 0, w, { l: L_WOOD }); for (const z of [-.2, 0, .2]) { S.seg([x + .06, .12, z], [x - .04, 1.5, z], .018, .018, wl, { l: L_WOOD, n: 4 }); S.cone(.035, .14, x - .045, 1.56, z, COL.steel, { n: 4, l: L_METAL }); } if (lvl >= 1) { S.cyl(.2, .04, W / 2 + .03, .75, -.25, COL.clothB, { n: 8, r: [0, 0, HPI], l: L_WOOD }); } });
    if (lvl === 2) piece('turret', 4, S => { const x = W / 2 - .2, z = -D / 2 + .2, th = 2.7; S.box(.8, th, .8, x, th / 2 + .16, z, st, { l: L_MASON }); S.box(.94, .16, .94, x, th + .2, z, sl, { l: L_MASON }); for (const [a, b] of corners) S.box(.24, .26, .24, x + a * .35, th + .4, z + b * .35, mixC(sdk, sl, rng()), { l: L_MASON }); S.box(.1, .4, .06, x, th * .7, z + .41, COL.black, { jit: 0 }); });
    const fx = W / 2 + .12, fz = D / 2 + .5, bs = [.34, .46, .6][lvl];
    piece('fire', 5, S => { if (lvl === 0) { S.seg([fx, 0, fz], [fx, 1.05, fz], .04, .035, wd, { l: L_WOOD, n: 4 }); S.cyl(.07, .12, fx, 1.1, fz, iron, { n: 6, l: L_METAL, rt: 1.4 }); } else brazier(S, fx, .08, fz, bs + .1); });
    piece('flag', 6, S => { const x = lvl === 2 ? W / 2 - .2 : -W / 2 + .1, z = lvl === 2 ? -D / 2 + .2 : -D / 2 + .1, y0 = lvl === 2 ? 3.1 : .2, y1 = lvl === 2 ? 4.5 : 2.9; S.seg([x, y0, z], [x, y1, z], .04, .028, wd, { l: L_WOOD, n: 4 }); const T = new Soup(); clothPanel(T, { x0: 0, x1: .7, yTop: 0, len: .46, z: 0, col: COL.clothB, col2: mulC(COL.gold, .6), rng, nx: 4, ny: 3, rag: .2, sway: 1.1 }); S.merge(T, { p: [x + .03, y1 - .06, z], ao: null }); });
    mounts.flame = lvl === 0 ? [fx, 1.2, fz] : [fx, .08 + (bs + .1) * .72, fz]; mounts.flameSize = bs; mounts.door = [0, 0, D / 2 + .45]; mounts.top = lvl === 2 ? 3.4 : 2.2;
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
    const mt = this.mounts, L = mt.gunLen, r = mt.gunR, S = new Soup(), br = this.form === 2 ? COL.iron : COL.bronze;
    S.cyl(.42, .12, 0, .06, 0, COL.woodD, { n: 8, l: L_WOOD }); for (const sg of [-1, 1]) { S.box(.09, .34, .62, sg * (r + .07), .26, 0, COL.wood, { l: L_WOOD }); S.cyl(.17, .07, sg * (r + .16), .17, -.12, COL.woodD, { n: 8, r: [0, 0, HPI], l: L_WOOD }); }
    this.carriage = new THREE.Mesh(S.build(), MAT.world); this.carriage.castShadow = this.carriage.receiveShadow = true; this.carriage.position.set(mt.gun[0], mt.gun[1], mt.gun[2]); this.group.add(this.carriage);
    const Bq = new Soup(), o = () => ({ n: 8, l: L_METAL, r: [HPI, 0, 0], rough: .42 });
    Bq.cyl(r, L, 0, 0, L / 2 - .28, br, Object.assign(o(), { rt: .8 })); Bq.cyl(r * 1.16, .12, 0, 0, L - .3, br, o()); Bq.cyl(r * .62, .03, 0, 0, L - .235, COL.black, Object.assign(o(), { jit: 0 }));
    for (const z of [-.2, L * .25, L * .55]) Bq.cyl(r * 1.1 - z * .03, .07, 0, 0, z, mulC(br, .8), o());
    Bq.sph(r * .9, 0, 0, -.3, br, { l: L_METAL, w: 6, h: 4, smooth: false, rough: .42 }); Bq.sph(r * .32, 0, 0, -.3 - r * .9, mulC(br, .8), { l: L_METAL, w: 5, h: 3, smooth: false });
    this.barrel = new THREE.Mesh(Bq.build(), MAT.world); this.barrel.castShadow = this.barrel.receiveShadow = true; this.barrel.position.set(0, .4, 0); this.barrel.rotation.x = -.42; this.carriage.add(this.barrel);
    this.gunYaw = this.yaw;
  }
  makeBallista() {
    const mt = this.mounts, L = mt.gunLen, S = new Soup(), arm = this.form === 2 ? COL.iron : COL.woodD;
    S.box(.24, .16, L, 0, 0, L * .2, COL.wood, { l: L_WOOD }); S.box(.08, .05, L * .9, 0, .1, L * .22, COL.woodL, { l: L_WOOD });
    for (const sg of [-1, 1]) {
      S.seg([0, .02, L * .55], [sg * .55, .02, L * .42], .05, .04, arm, { l: L_WOOD, n: 4 }); S.seg([sg * .55, .02, L * .42], [sg * .82, .02, L * .18], .04, .03, arm, { l: L_WOOD, n: 4 });
      S.seg([sg * .82, .04, L * .18], [0, .12, -L * .12], .01, .01, COL.black, { n: 3 });
    }
    S.box(.05, .05, L * .85, 0, .16, L * .25, COL.ironL, { l: L_METAL }); S.cone(.06, .2, 0, .16, L * .7, COL.steel, { n: 4, l: L_METAL, r: [HPI, 0, 0] });
    S.cyl(.12, .2, 0, -.1, -L * .1, COL.woodD, { n: 8, l: L_WOOD, r: [0, 0, HPI] });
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
    const mt = this.mounts, s = mt.bellS, S = new Soup(), br = this.form === 2 ? COL.gold : COL.bronze;
    S.cyl(s, s * 1.25, 0, -s * .72, 0, br, { n: 10, l: L_METAL, rt: .55, rough: .32 }); S.cyl(s * 1.1, s * .14, 0, -s * 1.3, 0, mulC(br, .85), { n: 10, l: L_METAL, rough: .32 });
    S.sph(s * .26, 0, -.05, 0, mulC(br, .8), { l: L_METAL, w: 6, h: 4, smooth: false }); S.sph(s * .2, 0, -s * 1.32, 0, COL.iron, { l: L_METAL, w: 5, h: 3, smooth: false });
    this.bellMesh = new THREE.Mesh(S.build(), MAT.world); this.bellMesh.castShadow = true; this.bellMesh.position.set(mt.bell[0], mt.bell[1], mt.bell[2]); this.group.add(this.bellMesh); this.swing = 0;
  }
  makeRotor() {
    const mt = this.mounts, S = new Soup(), n = mt.rotorN;
    S.sph(.1, 0, 0, 0, COL.brass, { l: L_METAL, w: 6, h: 4, smooth: false });
    for (let k = 0; k < n; k++) { const a = k / n * TAU, cs = Math.cos(a), sn = Math.sin(a); S.seg([0, 0, 0], [cs * .75, 0, sn * .75], .025, .02, COL.woodD, { l: L_WOOD, n: 3 }); S.box(.42, .02, .2, cs * .55, 0, sn * .55, k & 1 ? COL.clothB : COL.snow, { l: L_CLOTH, r: [.5, -a, 0], ro: 'YXZ' }); }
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
