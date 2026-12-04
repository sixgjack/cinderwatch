
// Round 12 lands:
//  - Gloomwood (gloom): a dark forest. Monsters are only seen inside light; build lantern towers.
//  - Hollow Deep (deep): an underground mine with timber frames, mine lamps and cave-ins.
//  - Frostfire Rift (rift): two lands in one map. The cave half is scorched rock, the beacon half is
//    frozen; ice towers are stronger on the frozen half and fire towers on the scorched half.
{
  const base = k => BIOMES.find(b => b.key === k), wx = (k, o) => Object.assign({}, base(k).wx, o);
  BIOMES.push(Object.assign({}, base('verdant'), {
    key: 'gloom', name: 'Gloomwood', dark: 1,
    col: { stone: 0x444a52, stoneD: 0x262a30, stoneL: 0x646a74, earth: 0x2a2620, earthD: 0x181612, grass: 0x24302a, grassD: 0x18201c, moss: 0x2a3a30, road: 0x4a4640, roadD: 0x302e2a, mud: 0x1a1814, bark: 0x1c1814, tuftA: 0x2a3a30, tuftB: 0x4a5a48, leaf: 0x142018, leafL: 0x223428 },
    strata: [0x3a3e46, 0x22252c, 0x4a4650, 0x2c3038, 0x545a64, 0x30343c, 0x5c606a, 0x262a32],
    hemi: [0x34405a, 0x08090c, .42], moon: [0x7080b0, .34], fill: [0x203050, .12], moonPos: [14, 44, -32],
    clear: [.001, .0015, .003], mistAmb: [.012, .018, .03], mist: [-.1, .7, 1.2, .14], sky: [.004, .006, .012], lift: [.003, .004, .008], sat: .8, expo: .78, sprAmb: [.02, .025, .04],
    coverCol: [.04, .06, .05], watA: [.004, .01, .012], watB: [.06, .1, .12],
    wx: wx('fen', { colA: [.5, .9, 1.4, 0], colB: [.3, .35, .4, 1], amb: [.04, .05, .08] }),
    mobs: { wraith: 1.4, spider: 1.8, wolf: 1.6, ghoul: 1.6, bat: 1.4, wisp: 1.2, toad: 0, slime: .6, mummy: 0 }, early: { wolf: 2, wraith: 3, spider: 4 }, boss: ['queen'],
    tints: { wolf: [.5, .55, .7], spider: [.5, .5, .7], wisp: [.6, .9, 1.6], ghoul: [.7, .75, .9] }, wispHex: 0x80b0ff,
    trees: [['tree', 18, 3.0, 5.4], ['willow', 5, 3.0, 4.6], ['charred', 6, 2.6, 4.2]], stumps: 9, rocks: 40, tufts: 260, webs: 6,
  }));
  BIOMES.push(Object.assign({}, base('crystal'), {
    key: 'deep', name: 'Hollow Deep', dark: .75, under: 1,
    col: { stone: 0x5a5048, stoneD: 0x302a26, stoneL: 0x7e7268, earth: 0x3a302a, earthD: 0x221c18, grass: 0x40362e, grassD: 0x2c2620, moss: 0x4a4034, road: 0x6a5e52, roadD: 0x463e36, mud: 0x241e1a, bark: 0x3a2a1c, tuftA: 0x4a4034, tuftB: 0x6a5a48, leaf: 0x2a2420, leafL: 0x3a3028 },
    strata: [0x4a4038, 0x241e1a, 0x5e5044, 0x302824, 0x6a5a4c, 0x3a3029, 0x7a6a5a, 0x2a2420],
    hemi: [0x5a4a40, 0x0a0806, .5], moon: [0x806a58, .3], fill: [0x60401c, .18], moonPos: [8, 46, -20],
    clear: [0, 0, 0], mistAmb: [.02, .015, .01], mist: [-.1, .75, 1.3, .16], sky: [.001, .001, .001], lift: [.004, .003, .002], sat: .85, expo: .86, sprAmb: [.03, .025, .02],
    cover: [.5, .5, .3, .6], coverCol: [.12, .1, .08], watA: [.01, .02, .03], watB: [.1, .18, .22],
    wx: wx('fen', { n: [.05, .08], colA: [.8, .7, .5, 1], colB: [.5, .45, .4, 1], alA: [.4, 0, 0], amb: [.06, .05, .04] }),
    mobs: { golem: 2.2, rat: 2, bat: 2, gargoyle: 1.4, burrower: 2, scarab: 1.2, spider: 1, wisp: .6, toad: 0, wolf: 0 }, early: { burrower: 2, golem: 4, gargoyle: 5 }, boss: ['ogre', 'warden'],
    tints: { golem: [1.2, .95, .7], gargoyle: [1, .85, .7], wisp: [1.6, 1.2, .5] }, wispHex: 0xffb050,
    trees: [], stumps: 0, rocks: 110, tufts: 20, webs: 0,
  }));
  BIOMES.push(Object.assign({}, base('ember'), {
    key: 'rift', name: 'Frostfire Rift', split: { a: 'ember', b: 'frost' },
    col2: Object.assign({}, base('frost').col, { grass: 0x9aa8b8, grassD: 0x7a8696, earth: 0x6a7280, earthD: 0x4a525e }),
    hemi: [0x6a6a98, 0x241a1c, 1.12], moon: [0xc8c8ff, 1.3], fill: [0xa05a40, .22],
    clear: [.006, .005, .01], mistAmb: [.07, .06, .09], sky: [.016, .014, .03],
    cover: [.6, .6, .5, .6], coverCol: [.14, .14, .16],
    mobs: { wolf: 1.8, golem: 1.6, bomber: 1.6, gargoyle: 1.6, wisp: 1.2, toad: 0, slime: .6 }, early: { wolf: 2, bomber: 3, golem: 5 }, boss: ['jotun', 'colossus'],
    tints: { golem: [1.2, .8, 1.1], wolf: [1.3, 1.2, 1.4], wisp: [1.2, 1, 1.6] }, wispHex: 0xd0a0ff,
    trees: [], stumps: 2, rocks: 70, tufts: 60, webs: 0,
  }));
  DUNGEON.splice(0, DUNGEON.length, 'ashen', 'verdant', 'gloom', 'fen', 'dunes', 'deep', 'frost', 'storm', 'rift', 'crystal', 'ember');
}
// The rift's two halves. `splitK` is used while the board is built (before any mirroring); `zoneAt`
// works on world positions during play.
function splitK(x) { return smooth(-2.5, 2.5, x); }
function zoneAt(x, z) { const B = G.B; if (!B || !B.bio.split || B.bio.split.zones === false) return null; const gx = B.mirrored ? z : x, gz = B.mirrored ? x : z; return (B.chD ? B.chD(gx, gz) > 0 : splitK(gx) > .5) ? B.bio.split.b : B.bio.split.a; }
const ZONE = {
  frost: { zh: '冰原', en: 'Frozen half', mul: { ice: 1.3, fire: .8 }, col: '#bfe4ff', hz: 'frost' }, ember: { zh: '熔岩', en: 'Scorched half', mul: { fire: 1.3, ice: .8 }, col: '#ffa070', hz: 'ember' },
  sand: { zh: '沙海', en: 'Sand half', mul: { wind: 1.3, poison: .8 }, col: '#ffd890', hz: 'dunes' }, marsh: { zh: '綠洲', en: 'Oasis half', mul: { poison: 1.3, wind: .8 }, col: '#9fe0a0', hz: 'fen' },
  spring: { zh: '春林', en: 'Spring half', mul: { light: 1.3, ice: .8 }, col: '#c8f08a', hz: 'verdant' }, winter: { zh: '冬雪', en: 'Winter half', mul: { ice: 1.3, light: .8 }, col: '#d8ecff', hz: 'frost' },
};
const zoneMul = t => { const z = zoneAt(t.x, t.z); return z ? ZONE[z].mul[ELEM[t.kind]] || 1 : 1; };
function zoneLabel(x, z) { const k = zoneAt(x, z); if (!k) return null; const Z = ZONE[k], e = Object.keys(Z.mul)[0]; return [QZ.L(Z.zh + ' ' + ELEM_NAME[e][0] + '+30%', Z.en + ': ' + ELEM_NAME[e][1] + ' +30%'), Z.col]; }
function splitPal(P1, P2, k) { if (k <= 0) return P1; const o = {}; for (const key of ['stone', 'stoneD', 'grass', 'grassD', 'earth', 'earthD', 'mud']) o[key] = k >= 1 ? P2[key] : mixC(P1[key], P2[key], k); return o; }

Object.assign(LAND, {
  gloom: { zh: '夜幕', en: 'Nightfall', dz: '黑暗：塔只打得到燈光下的怪物；地圖上有 6 盞烽燈', de: 'Dark: towers can only hit lit monsters; 6 lamp posts on the map', ap: () => {} },
  deep: { zh: '礦脈', en: 'Ore veins', dz: '擊殺金幣 +20%；射程 -5%', de: '+20% gold from kills; range -5%', ap: M => { M.gold *= 1.2; M.range *= .95; } },
  rift: { zh: '冰火兩極', en: 'Two poles', dz: '冰原一側冰系 +30%，熔岩一側火系 +30%', de: 'Ice +30% on the frozen half, fire +30% on the scorched half', ap: () => {} },
});
WEATHER.gas = { zh: '瘴氣', en: 'Mine gas', mul: { fire: 1.4, poison: 1.3, light: .8 }, range: .9, rate: 1, preset: 'fen' };
WEATHER.night = { zh: '無月之夜', en: 'Moonless night', mul: { light: 1.3, fire: 1.1 }, range: .9, rate: 1, preset: 'fen' };
Object.assign(LAND_WX, { gloom: ['night', 'fog', 'rain'], deep: ['clear', 'gas'], rift: ['snow', 'heat'] });
Object.assign(HAZARD, {
  gloom: { zh: '暗影侵蝕', en: 'Creeping dark', dz: '黑暗吞噬一座沒有燈光照著的塔，令它失效 10 秒。', de: 'The dark swallows a tower that no lantern lights: knocked out for 10 seconds.', warn: 2.6 },
  deep: { zh: '礦坑塌方', en: 'Cave-in', dz: '洞頂塌下，壓毀一座塔。', de: 'The roof caves in on a tower.', warn: 2.4 },
  rift: { zh: '冰火交替', en: 'Frost and fire', dz: '冰原一側雪崩，熔岩一側噴發。', de: 'Avalanches on the frozen half, eruptions on the scorched half.', warn: 2.4 },
});
const lanternLit = t => G.towers.some(o => o.alive && o.kind === 'lantern' && o.state === 'active' && !(o.down > 0) && dist2(o.x, o.z, t.x, t.z) < litRadius(o) ** 2);
Object.assign(HZ_FN, {
  gloom(w) {
    const t = w.tower;
    if (lampLit(t.x, t.z)) { fxRing(t.x, t.y + .05, t.z, 2.4, [2.6, 2.2, 1], .7, .9); UI.floatText(t.x, t.y + towerTop(t) + 1.2, t.z, QZ.L('燈光驅散了黑暗', 'The light holds'), '#ffe68a', 0, 1); sfx('charge', t.x, t.z, .7, .6); return; }
    for (let i = 0; i < 26; i++) { const a = rnd() * TAU, d = rr(1.5, 3); fxSmoke(t.x + Math.cos(a) * d, t.y + rr(.2, 2.5), t.z + Math.sin(a) * d, -Math.cos(a) * 1.5, rr(0, .6), -Math.sin(a) * 1.5, rr(1.2, 2), rr(.6, 1), .8, .05, .04, .08, .8, { drag: 1 }); }
    fxRing(t.x, t.y + .05, t.z, 2.2, [.4, .2, .8], .9, .9); sfx('roar', t.x, t.z, .5, .1); knockOut(t, 10);
    UI.banner(QZ.L('黑暗吞噬了一座塔！', 'The dark swallowed a tower!'), 2.4, true);
  },
  deep(w) {
    const t = w.tower, m = new THREE.Mesh(hzMesh('boulder'), MAT.world); m.castShadow = true; m.scale.setScalar(1.2); R.scene.add(m);
    WX_STATE.live.push({ mesh: m, t: 0, up(h, dt) {
      const u = Math.min(1, h.t / .6), y = lerp(t.y + 14, t.y + .9, u * u);
      m.position.set(t.x, y, t.z); m.rotation.x += dt * 4; if (rnd() < .6) fxDust(t.x + rr(-.5, .5), y + 1, t.z + rr(-.5, .5), 1, .5, { speed: .5, a: .35 });
      if (u < 1) return false;
      fxDust(t.x, t.y + .3, t.z, 36, 2.6, { speed: 5 }); for (let i = 0; i < 12; i++) fxPart(t.x + rr(-1, 1), t.y + 8 + rr(0, 4), t.z + rr(-1, 1), 0, -rr(4, 8), 0, 1, rr(.08, .16), .35, .3, .26, { grav: 9 });
      for (const q of G.mons) if (!q.dead && q.hp > 0 && !q.fly && dist2(q.x, q.z, t.x, t.z) < 5) hitMonster(q, 150 * (1 + .27 * G.level), 'blast', 0, 0, null);
      FX.shake = Math.min(1.5, FX.shake + .9); sfx('explode', t.x, t.z, 1.1, .1); sfx('crumble', t.x, t.z, 1, .3);
      hazardHit(t, 12, QZ.L('礦坑塌方，壓毀了一座塔！', 'A cave-in crushed a tower!')); return true;
    } });
  },
  rift(w) {
    const t = w.tower;
    const zk = ZONE[zoneAt(t.x, t.z)].hz; if (zk === 'ember') w.r = 2.6; HZ_FN[zk](w);
  },
});

// ---- Darkness and light ----
// In a dark land a monster can be targeted only while it is inside light: a lantern tower's glow,
// a small circle around every other tower, the beacon, the land's own lamps, or its own fire.
// Bosses glow and are always seen. Hidden monsters show only their eyes.
const VIS = { t: 0 };
const litRadius = t => towerRange('lantern', t.lvl) * (MOD.litR || 1);
function visionTick(dt) {
  VIS.t -= dt; if (VIS.t > 0) return; VIS.t = .12;
  const B = G.B; if (!B) return;
  const lamps = (B.machines || []).filter(q => q.kind === 'lamp' && q.lit > 0), dark = isDarkNow();
  const seers = G.towers.filter(t => t.alive && runeOf(t) === 'sight');
  for (const m of G.mons) {
    if (m.dead) continue;
    let lit = false, seer = false;
    for (const q of lamps) if (dist2(q.wx, q.wz, m.x, m.z) < LAMP_R * LAMP_R) { lit = true; break; }
    // White rune: a tower on it lights every monster in its range (seen in the dark, ghosts lose their shield).
    for (const t of seers) if (dist2(t.x, t.z, m.x, m.z) < t.range * t.range) { m.litU = Math.max(m.litU || 0, G.t + .3); seer = true; break; }
    if (lit) { m.litU = G.t + .25; m.litF = .12; } else m.litF = 0;
    if (!dark) { m.dark = false; continue; }
    let seen = lit || seer || m.def.boss || m.burnT > 0 || m.weakT > 0 || m.dying > 0 || dist2(B.beacon.x, B.beacon.z, m.x, m.z) < BEACON.sight() ** 2;
    if (!seen) for (const e of B.env) if (dist2(e.x, e.z, m.x, m.z) < 12) { seen = true; break; }
    m.dark = !seen;
  }
}
// Drawn instead of the monster while it is hidden: two eyes in the dark.
function drawDarkEyes(m) {
  const sc = m.scale, y = m.y + m.hitH * 1.15, c = m.def.eye || [2, .4, .2], tw = .55 + .35 * Math.sin(G.t * 5 + m.lseed * 9);
  const a = Math.atan2(m.vx || 0, m.vz || 1), px = Math.cos(a) * .09 * sc, pz = -Math.sin(a) * .09 * sc;
  for (const sg of [-1, 1]) FX.add.push(m.x + px * sg, y, m.z + pz * sg, .09 * sc, .09 * sc, 0, 0, c[0], c[1], c[2], tw, 0, 0, 0, 0);
}
// A lantern's lit circle is shown on the ground in dark lands, so students can see what is covered.
function lanternRings() {
  if (!G.B || !isDarkNow()) return;
  for (const t of G.towers) if (t.alive && t.kind === 'lantern' && t.state === 'active' && !(t.down > 0)) { const r = litRadius(t); FX.add.push(t.x, t.y + .07, t.z, r * 2, r * 2, 0, 0, 1.4, 1.1, .5, .16 + .04 * Math.sin(G.t * 2 + t.idx), 4, 0, .52, 1); }
}
function realmsTick(dt) { visionTick(dt); }
// On a dark land, make sure the lantern is on the quick bar, and say why.
function realmsNewBoard() {
  const B = G.B; if (!B) return;
  for (const m of G.mons) m.dark = false;
  ECLIPSE.t = 0;
  machinesNewBoard(); introBoard(); for (const p of G.pickups) R.scene.remove(p.mesh); G.pickups.length = 0;
  envNewBoard(); // Environs: flood on the road, frozen stream, dust bank, oil slick (89n-environs.js)
  if (B.bio.dark) setTimeout(() => G.B === B && UI.banner(QZ.L('黑暗：塔只打得到燈光下的怪物 → 點亮烽燈', 'Dark: towers can only hit lit monsters → light the lamps'), 3.6, false), 4200);
  if (B.bio.split) { const za = ZONE[B.bio.split.a], zb = ZONE[B.bio.split.b], ea = Object.keys(za.mul)[0], eb = Object.keys(zb.mul)[0]; setTimeout(() => G.B === B && UI.banner(QZ.L(za.zh + '：' + ELEM_NAME[ea][0] + ' +30% · ' + zb.zh + '：' + ELEM_NAME[eb][0] + ' +30%', za.en + ': ' + ELEM_NAME[ea][1] + ' +30% · ' + zb.en + ': ' + ELEM_NAME[eb][1] + ' +30%'), 3.6, false), 4200); }
}
// The AI commander builds lanterns in the dark.
function aiExtraOpts(opts, towers, empty, N) {
  envAIOpts(opts, towers, empty); // Environs: a gale tower for a dust bank (89n-environs.js)
  return; // lanterns were replaced by lamp posts on the map (89-machines.js)
  if (!isDarkNow()) return;
  const nl = towers.filter(t => t.kind === 'lantern').length; if (nl >= 1 + Math.floor(N / 5)) return;
  for (const pad of empty) { let cover = 0, near = 0; for (const t of towers) { const d2 = dist2(t.x, t.z, pad.x, pad.z); if (t.kind === 'lantern' && d2 < 64) cover++; else if (d2 < 49) near++; } opts.push({ sc: (nl === 0 && N >= 1 ? 3 : 1.4) * (.4 + padCoverage(pad, 7.5) / 15) * (1 + .3 * near) / (1 + cover), cost: tcost('lantern', 0), act: 'build', kind: 'lantern', pad }); }
}

// ---- Lantern tower ----
TOWER.lantern = { name: 'Lantern tower', short: 'Lantern', icon: 'lantern', cost: [60, 80, 120], range: [7.5, 8.3, 9.1], lit: [.1, .14, .18], air: false, ground: false, light: [170, 210, 250], desc: ['Lights up the dark.', 'Lit monsters take more damage.'] };
extendLevels(TOWER.lantern); ALL_KINDS.push('lantern'); ELEM.lantern = 'light';
BP2.lantern = function ({ piece, lvl, mounts, w, wd, st, sdk, sl, iron }) {
  const H = [2.4, 2.9, 3.4][lvl];
  piece('base', 0, S => { S.cyl(.8, .24, 0, .12, 0, sdk, { n: 8, l: L_MASON }); S.cyl(.55, .4, 0, .44, 0, lvl ? st : sdk, { n: 8, l: L_MASON }); });
  piece('post', 1, S => { S.cyl(.12, H, 0, .6 + H / 2, 0, lvl === 2 ? COL.ironL : wd, { n: 6, l: lvl === 2 ? L_METAL : L_WOOD }); S.box(.9, .1, .1, .3, .6 + H - .1, 0, lvl === 2 ? COL.ironL : wd, { l: L_WOOD }); if (lvl >= 1) for (const sg of [-1, 1]) S.seg([0, .7, 0], [sg * .45, .25, sg * .2], .05, .05, iron, { l: L_METAL, n: 4 }); });
  piece('cage', 2, S => {
    const y = .6 + H - .6, x = .7;
    S.seg([x, .6 + H - .1, 0], [x, y + .4, 0], .02, .02, iron, { l: L_METAL, n: 3 });
    S.box(.42, .06, .42, x, y + .36, 0, iron, { l: L_METAL }); S.box(.42, .06, .42, x, y - .26, 0, iron, { l: L_METAL });
    for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) S.box(.04, .62, .04, x + a * .19, y + .05, b * .19, iron, { l: L_METAL });
    S.cone(.3, .26, x, y + .52, 0, lvl === 2 ? COL.gold || COL.brass : COL.iron, { n: 4, l: L_METAL });
  });
  if (lvl >= 1) piece('lamps', 3, S => { for (const sg of [-1, 1]) { S.box(.14, .18, .14, sg * .45, .95, sg * .3, iron, { l: L_METAL }); S.box(.08, .1, .08, sg * .45, .95, sg * .3, [2.4, 1.8, .7], { l: L_PLAIN, emis: 1, jit: 0 }); } });
  mounts.lamp = [.7, .6 + H - .55, 0]; mounts.top = H + 1.1; mounts.lightAt = [.7, .6 + H - .55, 0]; mounts.flame = null;
};
MAKE2.lantern = function () {
  const m = new THREE.Mesh(new THREE.SphereGeometry(.17 + this.form * .02, 10, 8), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.6, 2.0, .9) }));
  m.position.set(...this.mounts.lamp); this.group.add(m); this.extra.push(m); this.lamp = m;
  const h = new THREE.Mesh(new THREE.SphereGeometry(.5, 10, 8), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.4, 1, .4), transparent: true, opacity: .25, blending: THREE.AdditiveBlending, depthWrite: false }));
  h.position.copy(m.position); this.group.add(h); this.extra.push(h); this.lampHalo = h;
};
UPD2.lantern = function (dt, d, lvl) {
  const on = this.down > 0 ? .15 : 1, f = (.9 + .1 * Math.sin(G.t * 11 + this.idx) * Math.sin(G.t * 4.3)) * on;
  this.em.I = d.light[lvl] * f * (isDarkNow() ? 1.25 : 1); this.em.range = 15 + lvl * 1.2; this.em.r = 1; this.em.g = .82; this.em.b = .5;
  if (this.lamp) { this.lamp.scale.setScalar(f); this.lampHalo.scale.setScalar(1 + .15 * Math.sin(G.t * 3)); this.lampHalo.material.opacity = .25 * on; }
  if (on === 1 && rnd() < dt * 3) { this.w(this.mounts.lamp, _w2); fxPart(_w2.x + rr(-.2, .2), _w2.y, _w2.z + rr(-.2, .2), rr(-.2, .2), rr(.3, .7), rr(-.2, .2), rr(.6, 1), rr(.03, .05), 2.6, 2, .8, { drag: .5 }); }
};

// ---- Board dressing ----
BIOME_DRESS.gloom = function (X) {
  const { B, rng, drop } = X;
  for (let k = 0; k < 10; k++) drop(T => PROP.shroom(T, rng), .35, { ao: null });
  for (let k = 0; k < 6; k++) drop(T => PROP.log(T, rng), .9, { far: 1.2 });
  for (let k = 0; k < 4; k++) drop(T => PROP.grave(T, rng), .5, { far: 1.6 });
  for (let k = 0; k < 3; k++) { const p = drop(T => PROP.shroom(T, rng), .35, { ao: null, far: 2 }); if (p) B.env.push({ x: p[0], y: X.H(p[0], p[1]) + .6, z: p[1], c: 0x6aa0ff, I: 4, d: 5 }); }
};
BIOME_DRESS.deep = function (X) {
  const { B, rng, drop } = X, cols = B.bio.strata.map(h => C(h)), hues = [C(0xffb050), C(0x8fd0ff), C(0xff8040)];
  for (let k = 0; k < 14; k++) { const hh = rng.range(2.4, 5.2); drop(T => PROP.spire(T, rng, hh, cols), hh * .28, { far: 1.4, steep: true }); }
  for (let k = 0; k < 16; k++) drop(T => PROP.crystal(T, rng, hues[k % 3], .3), .5, { far: 1.1 });
  for (let k = 0; k < 3; k++) { const p = X.beside(10, B.L - 8, 1.25, 1.1); if (p) drop(T => PROP.cart(T, rng, k === 2), 1.1, { at: p, ry: -p[2] + rng.range(-.3, .3) }); }
  // Timber frames over the road, with a mine lamp on every other one.
  let lamps = 0, fi = 0;
  for (let s = 10; s < B.L - 6; s += rng.range(7, 10)) {
    const i = clamp(Math.round(s / PATH_STEP), 2, B.n - 3), px = B.px[i], pz = B.pz[i], nx = -B.tz[i], nz = B.tx[i], d = ROAD_HALF + .45;
    if (B.dStrAt && B.dStrAt(px, pz) < 2.5) continue;
    if (!B.padClear(px, pz, d + .2)) continue;
    const T = new Soup(), y0 = X.H(px, pz), top = 3.6, wd = COL.woodD, ir = COL.iron;
    for (const sg of [-1, 1]) { const ax = nx * d * sg, az = nz * d * sg, gy = X.H(px + ax, pz + az) - y0; S_post(T, ax, gy - .3, az, top - gy + .3, wd); }
    T.seg([nx * d, top, nz * d], [-nx * d, top, -nz * d], .13, .13, wd, { l: L_WOOD, n: 6 });
    for (const sg of [-1, 1]) T.seg([nx * d * sg, top - .9, nz * d * sg], [nx * (d - .7) * sg, top, nz * (d - .7) * sg], .07, .07, wd, { l: L_WOOD, n: 4 });
    if (lamps < 5 && fi++ % 2 === 0) { const lx = nx * d, lz = nz * d; T.box(.06, .3, .06, lx, top - .3, lz, ir, { l: L_METAL }); T.box(.2, .24, .2, lx, top - .6, lz, ir, { l: L_METAL }); T.box(.13, .16, .13, lx, top - .6, lz, [2.6, 1.7, .6], { l: L_PLAIN, emis: 1, jit: 0 }); B.env.push({ x: px + lx, y: y0 + top - .7, z: pz + lz, c: 0xffa040, I: 12, d: 7, flick: 1 }); lamps++; }
    B.put(T, px, pz, { y: y0, ry: 0, ao: null });
  }
};
function S_post(T, x, y, z, h, col) { T.box(.22, h, .22, x, y + h / 2, z, col, { l: L_WOOD }); }
BIOME_DRESS.rift = function (X) {
  const { B, rng, drop, find } = X, snow = BIOMES.find(b => b.key === 'frost').coverCol, cols = [COL.stoneD, COL.stone, C(0x5a2a22), COL.stoneD];
  const onSide = (want, r, o) => { for (let k = 0; k < 14; k++) { const p = find(r, o); if (p && (B.chD ? B.chD(p[0], p[1]) > 0 : splitK(p[0]) > .5) === want) return p; } return null; };
  const put = (want, build, r, o = {}) => { const p = onSide(want, r, o); if (p) drop(build, r, Object.assign({}, o, { at: p })); return p; };
  for (let k = 0; k < 10; k++) { const h = rng.range(2.8, 5); put(true, T => PROP.pine(T, rng, h), .8, { far: 1.0 }); }
  for (let k = 0; k < 18; k++) { const r = rng.range(.5, 1.2); put(true, T => PROP.drift(T, rng, r, snow), r * .35, { roadMin: .5, ao: null, steep: true }); }
  for (let k = 0; k < 6; k++) put(true, T => PROP.crystal(T, rng, COL.ice || C(0x9fd8ff), .03), .5, { far: 1.1 });
  for (let k = 0; k < 7; k++) { const h = rng.range(2.6, 4.2); put(false, T => PROP.charred(T, rng, h), .55, { far: 1.0 }); }
  for (let k = 0; k < 6; k++) put(false, T => PROP.basalt(T, rng), 1.0, { far: 1.4 });
  for (let k = 0; k < 4; k++) { const hh = rng.range(2, 4); put(false, T => PROP.spire(T, rng, hh, cols), hh * .28, { far: 1.6, steep: true }); }
  for (let k = 0; k < 3; k++) { const p = put(false, T => PROP.vent(T, rng), .8, { far: 2.2 }); if (p) B.fires.push({ x: p[0], y: X.H(p[0], p[1]) + .12, z: p[1], size: .5, fx: { layers: 0, smoke: 1.3, embers: 1.1, glow: .55 } }); }
  if (B.ponds[0]) { const q = B.ponds[0]; B.env.push({ x: q.x, y: q.y + .7, z: q.z, c: 0xff5a1e, I: 30, d: 9, flick: 1 }); }
};
