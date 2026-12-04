
// Round 11: more varied monsters and bosses.
//  - Blight bloater: bursts in a toxic blast when it dies, hurting towers and footmen.
//  - Bone shaman: pulses to heal and shield the monsters around it.
//  - Shieldbearer: monsters close to it take a third less damage.
//  - Burrower: dives underground for a few seconds at a time, where nothing can hit it.
//  - Lich (boss): raises skeletons and drains a tower, knocking it out.
// Every boss also dies its own way (BOSS_DEATH).
Object.assign(MON, {
  bloater: { name: 'Blight bloater', tip: 'Bursts when it dies, hurting towers nearby.', hp: 190, spd: .72, rad: .45, mass: 5, bounty: 18, lives: 2, hitH: .9, top: 1.8, dmg: 10, atkT: 1.3, eye: [1.6, 3, .4], scale: 1.25, death: 'flesh', cat: 'armor', tint: [.72, 1.45, .5], burst: { r: 3.0, tdmg: 60, men: 35 } },
  shaman: { name: 'Bone shaman', tip: 'Heals and shields the monsters around it.', hp: 110, spd: .9, rad: .3, mass: 1.6, bounty: 16, lives: 1, hitH: .8, top: 1.8, dmg: 5, atkT: 1.2, eye: [.4, 3.2, 2.6], scale: 1.05, death: 'bones', tint: [.55, 1.5, 1.4], pulse: { every: 5, r: 3.4, heal: .15, sh: .18 } },
  bearer: { name: 'Shieldbearer', tip: 'Monsters close to it take a third less damage.', hp: 210, spd: .85, rad: .34, mass: 3, bounty: 17, lives: 1, hitH: .85, top: 1.7, dmg: 12, atkT: 1.2, eye: [.6, 1.6, 3.4], scale: 1.12, death: 'bones', tint: [.95, 1.1, 1.5], guard: { r: 2.4, red: .35 } },
  burrower: { name: 'Burrower', tip: 'Dives underground, where nothing can hit it.', hp: 95, spd: 1.55, rad: .3, mass: 1.4, bounty: 12, lives: 1, hitH: .3, top: .6, dmg: 8, atkT: .8, eye: [3.2, 2, .4], scale: 1.15, death: 'bug', tint: [1.25, .9, .6], burrow: [3.2, 2.2] },
  lich: { name: 'Bone Lich', tip: 'Raises skeletons and drains a tower to knock it out.', hp: 1150, spd: .78, rad: .9, mass: 40, bounty: 200, lives: 5, hitH: 2.0, top: 4.0, dmg: 44, atkT: 1.7, eye: [2.2, .6, 3.4], scale: 2.4, boss: true, death: 'bones', cat: 'armor', tint: [1.15, .85, 1.7], summon: { type: 'skel', n: 3, every: 9, max: 5, hp: .6 }, drain: { every: 10, r: 7 } },
});
Object.assign(RIGS, {
  bloater(m) { m.claw = true; m.heavy = true; m.wraps = true; return rigHuman(KIT.ogre, SPEC.ogre, m); },
  shaman(m) { m.weapon = KIT.item.staff; m.staff = true; m.hood = true; m.robe = true; return rigHuman(KIT.skel, SPEC.skel, m); },
  bearer(m) { m.weapon = KIT.item.sword; m.shield = KIT.item.shieldH; m.helm = true; m.plate = true; return rigHuman(KIT.skel, SPEC.skel, m); },
  burrower: rigSpider,
  lich(m) { m.weapon = KIT.item.staff; m.wScale = 1.6; m.staff = true; m.hood = true; m.robe = true; m.crown = true; m.heavy = true; return rigHuman(KIT.giant, SPEC.skel, m); },
});
Object.assign(EYES, { bloater: OGRE_EYE, shaman: SKEL_EYE, bearer: SKEL_EYE, burrower: BUG_EYE, lich: [.058, .185, .152, .075] });
Object.assign(ROSTER, { burrower: [11, 1, 2, .8, 5, .8], shaman: [16, 1, 1, 1.2, 6, .8], bearer: [17, 1, 1, 1.2, 6, .8], bloater: [18, 1, 1, 1.4, 7, .8] });

// Shieldbearers in play this frame (modHit checks them for every hit).
let GUARDS = [];
function bestiaryFrame() { GUARDS = G.mons.filter(m => m.def.guard && !m.dead && m.hp > 0 && m.vis); }
function guardMul(m) { for (const g of GUARDS) if (g !== m && dist2(g.x, g.z, m.x, m.z) < g.def.guard.r * g.def.guard.r) return 1 - g.def.guard.red; return 1; }

// Per-monster upkeep for the new abilities (called from the monster loop).
function monTick2(m, dt) {
  const def = m.def; if (!m.vis || m.dying > 0) return;
  monTick3(m, dt);
  if (def.pulse) {
    m.puT = (m.puT === undefined ? def.pulse.every * .5 : m.puT) - dt;
    if (m.puT <= 0) {
      const p = def.pulse; m.puT = p.every; m.cast = 1; sfx('ignite', m.x, m.z, .6, .6);
      fxTimed(4, m.x, m.y + .08, m.z, p.r * 2, p.r * 2, .4, 1.6, 1.3, .7, .7, { ground: true });
      for (const o of G.mons) { if (o.dead || o.hp <= 0 || o.fly || dist2(o.x, o.z, m.x, m.z) > p.r * p.r) continue; const k = o.def.boss ? .4 : 1; o.hp = Math.min(o.maxHp, o.hp + o.maxHp * p.heal * k); const add = o.maxHp * p.sh * k; o.maxSh = Math.max(o.maxSh || 0, (o.sh || 0) + add); o.sh = Math.min(o.maxSh, (o.sh || 0) + add); fxPart(o.x, o.y + o.hitH + .4, o.z, 0, 1, 0, .7, .08, .5, 2, 1.5, { drag: .5 }); }
    }
  }
  if (def.guard) { const r = def.guard.r; FX.add.push(m.x, m.y + .06, m.z, r * 2, r * 2, 0, 0, .5, .8, 1.6, .18 + .06 * Math.sin(G.t * 4 + m.lseed), 4, 0, .52, 1); }
  if (def.burrow) {
    m.buT = (m.buT === undefined ? def.burrow[0] * rr(.5, 1) : m.buT) - dt;
    if (m.buT <= 0) { m.under = !m.under; m.buT = m.under ? def.burrow[1] : def.burrow[0]; m.foe = null; fxDust(m.x, m.y + .1, m.z, 8, .8, { speed: 2.2 }); sfx('crumble', m.x, m.z, .35, .9); }
    if (m.under) { m.foe = null; if (rnd() < dt * 14) fxDust(m.x + rr(-.2, .2), m.y + .05, m.z + rr(-.2, .2), 1, .45, { speed: .6, a: .5 }); }
  }
  if (def.drain) {
    m.drT = (m.drT === undefined ? def.drain.every * .6 : m.drT) - dt;
    if (m.drT <= 0) {
      m.drT = def.drain.every; const r2 = def.drain.r * def.drain.r;
      const near = G.towers.filter(t => t.alive && t.state === 'active' && !(t.down > 0) && dist2(t.x, t.z, m.x, m.z) < r2).sort((a, b) => b.lvl - a.lvl || b.dealt - a.dealt);
      const t = near[0];
      if (t) {
        m.cast = 1; sfx('charge', m.x, m.z, 1, .2);
        const top = towerTop(t); for (let i = 0; i < 3; i++) fxBeam([m.x, m.y + m.def.top * .8, m.z], [t.x + rr(-.3, .3), t.y + top * .7, t.z + rr(-.3, .3)], .6, [1.6, .6, 2.4], .12);
        fxSpiral(t.x, t.y, t.z, 16, 1.2, [1.4, .5, 2.2], top + .5); knockOut(t, 8); m.hp = Math.min(m.maxHp, m.hp + m.maxHp * .05);
        UI.floatText(t.x, t.y + top + 1, t.z, QZ.L('靈魂被吸走！', 'Drained!'), '#d8a0ff', 0, 1);
      }
    }
  }
}
// Blight bloater's death burst.
function burstAt(m, b) {
  const { x, y, z } = m, r = b.r;
  fxTimed(5, x, y + 1, z, 3.2, 3.2, .6, 2.2, .4, .9, .25); fxRing(x, y + .05, z, r * 1.2, [.5, 2, .4], .6, .9); fxRing(x, y + .05, z, r * .6, [.8, 2.4, .5], .4, .9);
  for (let i = 0, n = fxN(16); i < n; i++) fxSmoke(x + rr(-.6, .6), y + rr(.3, 1.4), z + rr(-.6, .6), rr(-2, 2), rr(.3, 1.6), rr(-2, 2), rr(1.4, 2.4), rr(.4, .8), 1.1, .25, .55, .15, .55, { drag: 1.6, rise: .2 });
  for (let i = 0, n = fxN(20); i < n; i++) fxPart(x, y + 1, z, rr(-4, 4), rr(2, 6), rr(-4, 4), rr(.5, 1), rr(.07, .13), .5, 2, .4, { grav: 9 });
  FX.decals.add(G.B.heightAt, x, z, r * .9, .02, .04, .01, .8, 30); sfx('squelch', x, z, 1.2, .1); sfx('explode', x, z, .7, .2); FX.shake = Math.min(1, FX.shake + .3);
  siegeSplash(x, z, r + 1, b.tdmg * G.dmgMul);
  for (const f of G.men) { if (f.dead) continue; const d = Math.hypot(f.x - x, f.z - z); if (d < r) { f.hp -= b.men * G.dmgMul * .6; f.flash = 1; if (f.hp <= 0) killFootman(f, (f.x - x) / (d || 1), (f.z - z) / (d || 1)); } }
}

// ---- Boss deaths: every boss goes out its own way ----
function bossDying(m, dt) {
  const c = BOSS_COL[m.type] || [2, 1.4, .6];
  if (rnd() < dt * 10) fxSparks(m.x + rr(-.8, .8), m.y + rr(.5, m.def.top), m.z + rr(-.8, .8), 2, 2.5, c[0], c[1], c[2], { size: .06, grav: 3 });
  if (m.type === 'herald' && rnd() < dt * 4) { const a = rnd() * TAU; fxBolt([m.x, m.y + 3, m.z], [m.x + Math.cos(a) * 3, m.y + .2, m.z + Math.sin(a) * 3], .2, [.7, .85, 2], .08); }
  if (m.type === 'colossus' && rnd() < dt * 8) fxPart(m.x + rr(-.6, .6), m.y + rr(1, 3), m.z + rr(-.6, .6), rr(-1, 1), rr(1, 3), rr(-1, 1), rr(.6, 1), rr(.08, .14), 2.6, 1.1, .2, { grav: 7 });
  if (m.type === 'lich' && rnd() < dt * 8) fxPart(m.x + rr(-.8, .8), m.y + rr(.5, 3), m.z + rr(-.8, .8), 0, rr(1, 2.5), 0, rr(.6, 1.2), rr(.06, .1), 1.4, .6, 2.4, { drag: .3 });
}
const BOSS_COL = { giant: [2, 1.9, 1.6], ogre: [1.8, 1.3, .7], jotun: [1.2, 1.8, 2.6], queen: [.9, 2, .5], colossus: [2.6, 1.1, .2], king: [2.6, 2, .7], warden: [1, 1.8, 2.6], herald: [1, 1.4, 2.6], thorn: [.8, 2.2, .7], lich: [1.6, .6, 2.6] };
// Per-boss death dressing (read by finishBoss): debris and ring colour, blast size, shake and how
// high the pieces fly, so the eleven bosses do not all fall the same way.
const BOSS_FX = {
  giant: { col: [.92, .88, .78], boom: .9, ring: [1.8, 1.5, 1.1], shake: 1.2, up: 1.8 },
  ogre: { col: [.82, .62, .46], boom: 1.1, ring: [1.8, 1.3, .7], shake: 1.4, up: 1.4 },
  jotun: { col: [.7, .85, 1.1], boom: 1.0, ring: [1.2, 1.8, 2.6], shake: 1.2, up: 1.3 },
  queen: { col: [.5, 1.2, .4], boom: 1.0, ring: [1.4, 1.4, 1.5], shake: 1.1, up: 1.2 },
  colossus: { col: [2.6, 1, .25], boom: 1.4, ring: [2.6, 1, .25], shake: 1.5, up: 2.0 },
  king: { col: [2.4, 1.9, .9], boom: 1.1, ring: [2.6, 2, .7], shake: 1.3, up: 1.6 },
  warden: { col: [1, 1.8, 2.6], boom: 1.2, ring: [1, 1.8, 2.6], shake: 1.3, up: 1.5 },
  herald: { col: [.8, 1.2, 2.6], boom: 1.2, ring: [.8, 1.2, 2.6], shake: 1.4, up: 1.7 },
  thorn: { col: [.7, 2.2, .7], boom: 1.0, ring: [.7, 2.2, .7], shake: 1.1, up: 1.2 },
  lich: { col: [1.6, .6, 2.6], boom: 1.1, ring: [1.6, .6, 2.6], shake: 1.2, up: 1.6 },
};
const BOSS_DEATH = {
  giant(m) { const { x, y, z } = m; for (let i = 0; i < 16; i++) { _tm.compose(_tv.set(x + rr(-1, 1), y + rr(1, 3.5), z + rr(-1, 1)), _tq.set(rr(-1, 1), rr(-1, 1), rr(-1, 1), 1).normalize(), _ts.setScalar(rr(.8, 1.6))); addDebris(KIT.rubble, _tm, [.92, .88, .78], rr(-5, 5), rr(3, 8), rr(-5, 5), rr(4, 10), rr(2, 3.2)); } sfx('boneRattle', x, z, 1.2, .2); },
  ogre(m) { const { x, y, z } = m; for (let i = 0; i < 3; i++) fxRing(x, y + .05, z, 2.5 + i * 2, [1.8, 1.3, .7], .5 + i * .25, .8 - i * .2); fxDust(x, y + .2, z, 40, 3.2, { speed: 6 }); FX.shake = 1.4; },
  jotun(m) { const { x, y, z } = m; fxSparks(x, y + 2, z, 60, 7, 1.2, 1.8, 2.6, { grav: 8, size: .09 }); fxRing(x, y + .05, z, 6, [1.2, 1.8, 2.6], 1, .9); for (let i = 0; i < 12; i++) { _tm.compose(_tv.set(x + rr(-1, 1), y + rr(1, 3), z + rr(-1, 1)), _tq.set(rr(-1, 1), rr(-1, 1), rr(-1, 1), 1).normalize(), _ts.setScalar(rr(.6, 1.3))); addDebris(KIT.rubble, _tm, [.7, .85, 1.1], rr(-5, 5), rr(3, 8), rr(-5, 5), rr(4, 10), rr(2, 3)); } for (const o of G.mons) if (!o.dead && !o.fly && dist2(o.x, o.z, x, z) < 49) slowMonster(o, .7, 4); },
  queen(m) { const { x, y, z } = m; for (let i = 0; i < 30; i++) fxPart(x, y + 1, z, rr(-5, 5), rr(2, 7), rr(-5, 5), rr(.6, 1.2), rr(.08, .16), .5, 2, .4, { grav: 9 }); FX.decals.add(G.B.heightAt, x, z, 3.2, .02, .04, .01, .85, 60); fxRing(x, y + .05, z, 5, [1.4, 1.4, 1.5], 1, .6); },
  colossus(m) { const { x, y, z } = m; fxPillar(x, y, z, [2.6, 1, .25], 12, 1, 2); fxEmbers(x, y + 1, z, 80, 2); WX_STATE.pools.push({ x, y, z, r: 2.4, t: 6, tick: 0, dmg: 30 * (1 + .27 * G.level) }); lightFlash(x, y + 3, z, 0xff7a30, 2400, .9, 34); },
  king(m) { const { x, y, z } = m; fxPillar(x, y, z, [2.6, 2, .7], 16, 1.4, 1.6); fxSpiral(x, y, z, 40, 2.4, [2.4, 1.9, .9], 6); for (let i = 0; i < 20; i++) fxSmoke(x + rr(-1.5, 1.5), y + rr(.2, 2), z + rr(-1.5, 1.5), rr(-1, 1), rr(.4, 1.4), rr(-1, 1), rr(1.6, 2.6), rr(.5, .9), 1, .85, .7, .45, .55, { drag: 1 }); },
  warden(m) { const { x, y, z } = m; for (let k = 0; k < 10; k++) { const a = k / 10 * TAU; fxBeam([x, y + 2.5, z], [x + Math.cos(a) * 7, y + .5, z + Math.sin(a) * 7], .7, [1, 1.8, 2.6], .1); } fxSparks(x, y + 2.5, z, 50, 6, 1, 1.8, 2.6, { grav: 6, size: .08 }); },
  herald(m) { const { x, y, z } = m; for (let k = 0; k < 8; k++) { const a = k / 8 * TAU; skyBolt(x + Math.cos(a) * rr(2, 5), y, z + Math.sin(a) * rr(2, 5)); } for (const o of G.mons) if (!o.dead && o.hp > 0 && dist2(o.x, o.z, x, z) < 36) hitMonster(o, 80 * (1 + .27 * G.level), 'bolt', 0, 0, null); },
  thorn(m) { const { x, y, z } = m; for (let i = 0; i < 50; i++) fxPart(x + rr(-1, 1), y + rr(1, 3), z + rr(-1, 1), rr(-3, 3), rr(1, 4), rr(-3, 3), rr(1, 2), rr(.06, .1), i & 1 ? 2.4 : .7, i & 1 ? 1.2 : 2, i & 1 ? 1.6 : .5, { grav: 2, drag: .6 }); for (const t of G.towers) if (t.alive && t.state === 'active' && dist2(t.x, t.z, x, z) < 64) { t.hp = Math.min(towerMaxHp(t), t.hp + towerMaxHp(t) * .3); fxSpiral(t.x, t.y, t.z, 8, .8, [.7, 2.2, .7], 2); } },
  lich(m) { const { x, y, z } = m; fxSpiral(x, y, z, 50, 2.2, [1.6, .6, 2.6], 7); for (let i = 0; i < 30; i++) fxPart(x + rr(-1.5, 1.5), y + rr(.5, 2), z + rr(-1.5, 1.5), 0, rr(2, 5), 0, rr(1, 2), rr(.08, .14), 1.4, .6, 2.4, { drag: .2 }); for (const o of G.mons) if (!o.dead && o.hp > 0 && o.type === 'skel' && dist2(o.x, o.z, x, z) < 100) hitMonster(o, 9999, 'blast', 0, 0, null); },
};

// ---- Round 14: three monsters with one clear trick each, from floor 4 on ----
//  - Riftfox (floors 6+): now and then a shimmer opens a few steps ahead and it blinks there.
//  - Skulker (floors 4+): badly hurt, it turns and runs back up the road to heal. Catch it while it
//    flees (gold ring under it) for a bag of bonus gold.
//  - Tuskcharger (floors 5+): the first time a tower has it in range it charges at speed, then tires.
Object.assign(MON, {
  riftfox: { name: 'Riftfox', tip: 'Blinks a few steps ahead when a shimmer opens.', hp: 62, spd: 1.85, rad: .25, mass: .7, bounty: 9, lives: 1, hitH: .4, top: .82, dmg: 7, atkT: .7, eye: [2.4, .9, 3.6], scale: 1, death: 'fur', cat: 'swarm', rift: { every: [3.8, 5.6], d: [2.6, 3.6] } },
  skulker: { name: 'Skulker', tip: 'Hurt, it runs back to heal. Catch it fleeing for bonus gold.', hp: 88, spd: 1.45, rad: .26, mass: 1, bounty: 10, lives: 1, hitH: .5, top: 1.02, dmg: 6, atkT: .8, eye: [3.4, 2.6, .3], scale: .82, death: 'flesh', flee: { at: .35, heal: .1, until: .8, spd: 1.35, back: 9 } },
  tusk: { name: 'Tuskcharger', tip: 'Charges the first time a tower can reach it, then tires.', hp: 150, spd: 1.0, rad: .4, mass: 3.5, bounty: 14, lives: 1, hitH: .5, top: 1.0, dmg: 12, atkT: 1.1, eye: [3.6, 1.2, .2], scale: 1.08, death: 'fur', cat: 'armor', charge: { mul: 2.7, t: 2.2, tired: .55, tiredT: 3 } },
});
// Chinese names, tips and English tips (merged into the quiz's name table in 74-quiz.js).
const MZH3 = {
  riftfox: ['裂隙狐', '前方路上閃起微光，牠就會瞬間跳過去。', 'Blinks a few steps ahead when a shimmer opens on the road.'],
  skulker: ['逃竄地精', '受了重傷就掉頭跑回去回血；在牠逃跑時打倒，可得額外金幣。', 'Badly hurt, it runs back up the road to heal. Catch it while it flees for bonus gold.'],
  tusk: ['衝角野豬', '第一次進入塔的射程時會全速衝鋒，之後就累得走不快。', 'Charges at speed the first time a tower can reach it, then tires.'],
};
// ROSTER: [cost, min, max, gap, first wave, base weight]. Weight 0 = only lands that list it in
// `mobs` (29-biome.js). First waves are 17, 21 and 26, so floors 1-3 (waves 1-15) never send them.
Object.assign(ROSTER, { skulker: [7, 1, 3, .6, 17, 0], tusk: [12, 1, 2, 1.0, 21, 0], riftfox: [8, 2, 3, .5, 26, 0] });
const SPEC_GOB = { hip: .4, pelvisH: .08, torsoH: .33, shX: .15, shY: .3, uArm: .19, lArm: .21, hipX: .075, uLeg: .2, lLeg: .2, stride: .78, lean: .24, stoop: .14, eyeX: 0, eyeY: 0, eyeZ: 0, top: 1.0 };
Object.assign(RIGS, {
  riftfox: rigFox,
  tusk: rigBoar,
  skulker(m) { m.weapon = KIT.item.sword; m.wScale = .55; const M3 = rigHuman(KIT.gob, SPEC_GOB, m); KIT.sack.put(_M[2], m.flash || 0, null); return M3; },
});
Object.assign(EYES, { riftfox: [.038, .2, .45, .032], tusk: [.085, .08, .55, .04], skulker: [.05, .145, .125, .032] });

function initBestiary3() {
  const N = { rad: .2, shadow: false };
  // Riftfox: a slim fox with violet rift marks and a glowing tail tip.
  const fx = [.62, .3, .12], fxd = [.34, .15, .07], crm = [.82, .72, .56], rift = [.75, .45, 1.7];
  KIT.fox = {
    body: new PartBatch(S => {
      S.ico(.15, 0, 0, .08, fx, { sc: [.75, .85, 1.3], d: 1 }); S.ico(.13, 0, 0, -.14, fx, { sc: [.8, .85, 1.2], d: 1 }); S.ico(.09, 0, -.04, .2, crm, { sc: [.8, .9, .8], d: 1 });
      S.seg([0, .05, .2], [0, .16, .32], .08, .06, fx, { n: 6 });
      S.ico(.09, 0, .19, .38, fx, { sc: [1, .85, 1.05], d: 1 }); S.ico(.06, 0, .15, .41, crm, { sc: [1.1, .7, 1], d: 1 });
      S.cone(.045, .15, 0, .165, .49, fx, { n: 5, r: [HPI, 0, 0] }); S.box(.03, .025, .03, 0, .168, .565, COL.black, { jit: 0 });
      for (const sd of [-1, 1]) { S.cone(.045, .15, sd * .055, .31, .36, fx, { n: 4, r: [-.15, 0, sd * -.25] }); S.cone(.025, .09, sd * .055, .3, .375, fxd, { n: 4, r: [-.15, 0, sd * -.25] }); S.box(.024, .02, .02, sd * .038, .205, .452, COL.black, { jit: 0 }); }
      for (const z of [.12, -.02, -.16]) S.box(.035, .02, .09, 0, .135, z, rift, { emis: .7, jit: 0 });
      for (const sd of [-1, 1]) S.box(.02, .07, .02, sd * .11, .05, .02, rift, { emis: .6, jit: 0, r: [0, 0, sd * .4] });
    }, 30, { rad: .2 }),
    leg: new PartBatch(S => { S.seg([0, 0, 0], [0, -.14, -.02], .038, .028, fx, { n: 5 }); S.seg([0, -.14, -.02], [0, -.28, .01], .026, .018, fxd, { n: 5 }); S.box(.045, .025, .07, 0, -.29, .02, [.12, .08, .06], {}); }, 120, { rad: .05, shadow: false }),
    tail: new PartBatch(S => { S.seg([0, 0, 0], [0, .02, -.2], .045, .075, fx, { n: 6 }); S.ico(.08, 0, .035, -.3, fx, { sc: [.85, .85, 1.4], d: 1 }); S.ico(.055, 0, .045, -.42, rift, { sc: [.9, .9, 1.2], d: 1, emis: .55, jit: 0 }); }, 30, { rad: .08, shadow: false }),
  };
  // Tuskcharger: a heavy boar with a bristle crest, a studded harness and long tusks.
  const hide = [.5, .3, .17], hd = [.32, .19, .11], bri = [.1, .07, .05], snout = [.78, .5, .42], bone = mulC(COL.bone, 1.15);
  KIT.boar = {
    body: new PartBatch(S => {
      S.ico(.3, 0, .02, -.02, hide, { sc: [.85, .8, 1.3], d: 1 }); S.ico(.23, 0, .12, .16, hide, { sc: [.95, .92, 1], d: 1 }); S.ico(.2, 0, 0, -.27, hd, { sc: [.9, .85, .9], d: 1 });
      for (let k = 0; k < 7; k++) S.cone(.06, .24, 0, .33 - k * .03, .3 - k * .1, bri, { n: 4, r: [-.5, 0, 0] });
      S.box(.52, .06, .13, 0, .14, .12, COL.leather, { r: [.15, 0, 0] }); for (const sd of [-1, 1]) for (const y of [.02, .12]) S.cone(.025, .06, sd * .26, y + .05, .13, COL.ironL, { n: 4, l: L_METAL, r: [0, 0, sd * -HPI] });
      S.ico(.17, 0, -.01, .42, hide, { sc: [.9, .85, 1.1], d: 1 }); S.cyl(.085, .1, 0, -.05, .6, snout, { n: 8, r: [HPI, 0, 0] });
      for (const sd of [-1, 1]) {
        S.box(.025, .03, .02, sd * .03, -.04, .652, COL.black, { jit: 0 }); S.box(.035, .03, .02, sd * .085, .075, .545, COL.black, { jit: 0 });
        S.seg([sd * .07, -.09, .56], [sd * .15, -.05, .66], .035, .025, bone, { n: 5, l: L_BONE }); S.seg([sd * .15, -.05, .66], [sd * .17, .1, .7], .025, .006, bone, { n: 5, l: L_BONE });
        S.cone(.05, .11, sd * .12, .14, .38, hd, { n: 4, r: [-.4, 0, sd * -.7] });
      }
    }, 20, { rad: .3 }),
    leg: new PartBatch(S => { S.seg([0, 0, 0], [0, -.18, 0], .07, .055, hd, { n: 5 }); S.seg([0, -.18, 0], [0, -.32, .02], .05, .04, hd, { n: 5 }); S.box(.075, .045, .085, 0, -.34, .03, [.08, .06, .05], {}); }, 80, { rad: .07, shadow: false }),
    tail: new PartBatch(S => { S.seg([0, 0, 0], [0, -.06, -.1], .025, .015, hd, { n: 4 }); S.seg([0, -.06, -.1], [.03, -.12, -.08], .015, .01, bri, { n: 4 }); }, 20, { rad: .04, shadow: false }),
  };
  // Skulker: a goblin in rags with a stolen sack of gold on its back.
  const sk = [.36, .48, .2], skd = [.24, .32, .13], rag = [.36, .25, .15], ragD = [.24, .16, .1], lea = COL.leather;
  KIT.gob = {
    pelvis: new PartBatch(S => { S.box(.22, .1, .14, 0, 0, 0, ragD, { l: L_CLOTH }); S.box(.24, .04, .15, 0, .05, 0, lea, {}); clothPanel(S, { x0: -.09, x1: .09, yTop: 0, len: .16, z: .08, col: rag, rng: makeRng(31), sway: 0, nx: 2, ny: 3 }); }, 30, { rad: .1 }),
    torso: new PartBatch(S => { S.box(.24, .28, .16, 0, .14, 0, sk, { jit: .05 }); S.box(.26, .24, .17, 0, .15, -.005, rag, { l: L_CLOTH }); S.box(.1, .2, .175, 0, .16, 0, mulC(rag, .7), { l: L_CLOTH }); S.box(.05, .4, .02, .02, .16, .095, lea, { r: [0, 0, .55] }); }, 30, { rad: .14 }),
    head: new PartBatch(S => {
      S.ico(.13, 0, .12, .02, sk, { sc: [1.1, .95, 1.0], d: 1 }); S.box(.16, .05, .1, 0, .06, .08, skd, { jit: 0 });
      S.cone(.032, .11, 0, .1, .15, skd, { n: 4, r: [HPI, 0, 0] });
      for (const sd of [-1, 1]) { S.cone(.045, .22, sd * .17, .15, -.01, sk, { n: 4, r: [0, 0, sd * -1.25] }); S.box(.04, .035, .02, sd * .05, .145, .118, COL.black, { jit: 0 }); }
      S.cone(.11, .16, 0, .27, -.01, [.45, .16, .12], { n: 6, r: [-.3, 0, 0], l: L_CLOTH });
    }, 30, { rad: .13 }),
    uArm: new PartBatch(S => { S.box(.06, .19, .06, 0, -.095, 0, sk, {}); }, 60, { rad: .05, shadow: false }),
    lArm: new PartBatch(S => { S.box(.05, .2, .05, 0, -.1, 0, sk, {}); S.box(.07, .06, .07, 0, -.21, 0, skd, {}); S.box(.075, .05, .075, 0, -.06, 0, lea, {}); }, 60, { rad: .05, shadow: false }),
    uLeg: new PartBatch(S => { S.box(.075, .2, .075, 0, -.1, 0, ragD, { l: L_CLOTH }); }, 60, { rad: .05, shadow: false }),
    lLeg: new PartBatch(S => { S.box(.06, .2, .06, 0, -.1, 0, sk, {}); S.box(.08, .05, .15, 0, -.2, .04, lea, {}); }, 60, { rad: .05, shadow: false }),
  };
  KIT.sack = new PartBatch(S => {
    const bur = [.58, .47, .3];
    S.ico(.15, 0, .2, -.19, bur, { sc: [1, 1.15, .85], d: 1, l: L_CLOTH }); S.cyl(.05, .07, 0, .37, -.19, mulC(bur, .8), { n: 6, l: L_CLOTH }); S.cyl(.055, .02, 0, .35, -.19, COL.rope, { n: 6 });
    for (const [x, z] of [[-.03, -.17], [.035, -.2], [0, -.23]]) S.cyl(.03, .012, x, .42, z, COL.gold, { n: 8, l: L_METAL, rough: .35, emis: .2, jit: 0, r: [.5, 0, x * 8] });
  }, 30, N);
  // Crystal Husk: one shard, placed in a ring around a boss (drawHusk) and thrown as debris.
  KIT.husk = new PartBatch(S => { S.add(gOct(), { s: [.32, 1, .32], p: [0, 0, 0], c: [.42, .9, 1.15], rough: .12, emis: .08, jit: 0 }); S.add(gOct(), { s: [.18, .55, .18], p: [.16, -.25, .05], r: [0, 0, -.5], c: [.55, 1.05, 1.3], rough: .12, emis: .12, jit: 0 }); }, 160, { rad: .25, shadow: false });
}
{ const kits0 = initKits; initKits = function () { kits0(); initBestiary3(); }; }

function rigFox(e) {
  const K = KIT.fox, ph = e.ph, s = e.scale || 1, fl = e.flash || 0, mv = e.mv, g = Math.sin(ph * 2);
  const M0 = xf(_M[0], null, e.x, e.y + (.32 + Math.abs(g) * .05 * mv) * s, e.z, g * .1 * mv - (e.flinch || 0) * .4, e.yaw, 0, s, s, s);
  K.body.put(M0, fl, e.tint);
  for (let i = 0; i < 4; i++) { const fr = i < 2, sd = (i & 1) ? -1 : 1, a = Math.sin(ph * 2 + (fr ? 0 : 2.6) + (sd > 0 ? 0 : .5)) * .9 * mv; K.leg.put(xf(_M[4 + i], M0, sd * .065, -.03, fr ? .15 : -.17, a, 0, 0), fl, e.tint); }
  K.tail.put(xf(_M[8], M0, 0, .05, -.22, .15 + g * .15 * mv, Math.sin(ph + 1) * .35, 0), fl, e.tint);
  return M0;
}
function rigBoar(e) {
  const K = KIT.boar, ph = e.ph, s = e.scale || 1, fl = e.flash || 0, mv = e.mv, g = Math.sin(ph * 2), ch = e.chS === 1 ? 1 : 0;
  const M0 = xf(_M[0], null, e.x, e.y + (.42 + Math.abs(g) * (.04 + .05 * ch) * mv) * s, e.z, g * .06 * mv + ch * .16 - (e.flinch || 0) * .3, e.yaw, 0, s, s, s);
  K.body.put(M0, fl, e.tint);
  for (let i = 0; i < 4; i++) { const fr = i < 2, sd = (i & 1) ? -1 : 1, a = Math.sin(ph * 2 + (fr ? 0 : 2.6) + (sd > 0 ? 0 : .5)) * (.7 + .4 * ch) * mv; K.leg.put(xf(_M[4 + i], M0, sd * .15, -.08, fr ? .2 : -.24, a, 0, 0), fl, e.tint); }
  K.tail.put(xf(_M[8], M0, 0, .08, -.42, -.2, Math.sin(ph * 3) * .5, 0), fl, e.tint);
  return M0;
}

// Per-monster behaviour for the round-14 monsters and the Blinking elite (from monTick2).
const _ap3 = { x: 0, y: 0, z: 0, tx: 0, tz: 0 };
function monTick3(m, dt) {
  const def = m.def;
  if (def.rift || m.elite === 'blink') blinkTick(m, dt);
  if (def.flee) fleeTick(m, dt, def.flee);
  if (def.charge) chargeTick(m, dt, def.charge);
}
// Blink: a warning shimmer (Riftfox, ~.8 s) or rune (Blinking elite, 1 s) shows where it will land,
// then it jumps. Elites jump 15-25% of the whole road, at most twice; never into the last stretch.
function blinkTick(m, dt) {
  const el = m.elite === 'blink', L = G.B.L;
  if (m.bkW > 0) { m.bkW -= dt; if (m.bkW <= 0) doBlink(m, el); return; }
  if (el && m.bkN >= 2) return;
  if (m.bkT === undefined) m.bkT = el ? rr(2.5, 4) : rr(m.def.rift.every[0], m.def.rift.every[1]) * .6;
  m.bkT -= dt; if (m.bkT > 0 || m.stunT > 0) return;
  const d = el ? L * rr(.15, .25) : rr(m.def.rift.d[0], m.def.rift.d[1]), cap = L - Math.max(6, L * .12);
  if (m.s + d > cap) { m.bkT = el ? 99 : 2; return; }
  m.bkD = d; m.bkW = el ? 1 : .8; m.bkT = el ? rr(6, 9) : rr(m.def.rift.every[0], m.def.rift.every[1]);
  sfx('charge', m.x, m.z, el ? .7 : .3, el ? .9 : 1.5);
  if (el) UI.floatText(m.x, m.y + m.def.top * m.scale / m.def.scale + .7, m.z, QZ.L('閃現！', 'Blink!'), '#b9a4ff', 0, 0);
}
function doBlink(m, el) {
  const x0 = m.x, y0 = m.y + m.hitH, z0 = m.z, s0 = m.s;
  m.s += m.bkD; m.bkN = (m.bkN || 0) + 1; m.bkD = 0; m.foe = null; m.ks = 0; m.atk = -1;
  const p = pathAt(G.B, m.s, _ap3); m.x = p.x - p.tz * m.lat; m.z = p.z + p.tx * m.lat; m.y = p.y;
  m.bkLog = [s0, m.s];
  const c = el ? [.9, .6, 2.6] : [1.1, .6, 2.2], k = el ? 1.4 : 1;
  fxTimed(5, x0, y0, z0, 1.8 * k, 1.8 * k, c[0], c[1], c[2], .9, .25); fxSparks(x0, y0, z0, 10, 3, c[0], c[1], c[2], { size: .05, grav: 2 });
  fxTimed(5, m.x, m.y + m.hitH, m.z, 2.2 * k, 2.2 * k, c[0], c[1], c[2], 1, .3); fxRing(m.x, m.y + .05, m.z, 1.2 * k, c, .5, .9); fxSparks(m.x, m.y + m.hitH, m.z, 14, 4, c[0], c[1], c[2], { size: .06, grav: 3 });
  fxBeam([x0, y0, z0], [m.x, m.y + m.hitH, m.z], .22, c, .06 * k);
  sfx('zap', m.x, m.z, el ? .8 : .45, 1.2); sfx('whoomp', m.x, m.z, el ? .7 : .4, .8);
}
function fleeTick(m, dt, f) {
  if (!m.fled && m.hp > 0 && m.hp < m.maxHp * f.at && !(m.under || m.tun)) {
    m.flee = m.fled = true; m.fleeS0 = m.s; m.foe = null; m.atk = -1;
    UI.floatText(m.x, m.y + 1.4, m.z, QZ.L('逃跑！', 'Fleeing!'), '#ffd75a', 0, 1); sfx('ratSqueal', m.x, m.z, .9, .1); fxDust(m.x, m.y + .1, m.z, 4, .5);
  }
  if (!m.flee) return;
  m.hp = Math.min(m.maxHp, m.hp + m.maxHp * f.heal * dt); m.foe = null;
  if (rnd() < dt * 5) fxPart(m.x + rr(-.2, .2), m.y + .5, m.z + rr(-.2, .2), 0, rr(.6, 1.1), 0, rr(.5, .8), .06, .5, 2, .6, { drag: .5 });
  if (m.hp >= m.maxHp * f.until || m.s <= m.fleeS0 - f.back || m.s <= G.B.cave.s + 2) { m.flee = false; UI.floatText(m.x, m.y + 1.3, m.z, QZ.L('回來了', 'Back again'), '#c8d0a0', 0, 0); }
}
// Killed while fleeing: the stolen sack bursts (on top of the usual bounty).
function skulkerCaught(m) {
  const g = Math.round((14 + 5 * G.level) * MOD.gold); dropCoins(m.x, m.y + .5, m.z, g, 8); m.loot = g;
  fxFirework(m.x, m.y + .4, m.z, [2.8, 2.2, .6], 0); UI.floatText(m.x, m.y + 1.5, m.z, '+' + g, '#ffd75a', 0, 1); sfx('coin', m.x, m.z, 1, 1.2);
}
function chargeTick(m, dt, c) {
  m.chS = m.chS || 0;
  if (m.chS === 0) {
    for (const t of G.towers) {
      if (!t.alive || t.state !== 'active' || !(t.range > 0) || dist2(t.x, t.z, m.x, m.z) > t.range * t.range) continue;
      m.chS = 1; m.chT = c.t; m.chMul = c.mul;
      UI.floatText(m.x, m.y + 1.5, m.z, QZ.L('衝鋒！', 'Charge!'), '#ff8a5a', 0, 1); sfx('roar', m.x, m.z, .55, 1.4); sfx('bossStep', m.x, m.z, .6, 1); fxDust(m.x, m.y + .1, m.z, 8, .8, { speed: 2.5 });
      break;
    }
  } else if (m.chS === 1) {
    m.chT -= dt; if (rnd() < dt * 22) fxDust(m.x + rr(-.2, .2), m.y + .08, m.z + rr(-.2, .2), 1, .5, { speed: .8, a: .45 });
    if (m.chT <= 0 || m.foe) { m.chS = 2; m.chT = c.tiredT; m.chMul = c.tired; UI.floatText(m.x, m.y + 1.3, m.z, QZ.L('累了', 'Tired'), '#c8c0b0', 0, 0); }
  } else if (m.chS === 2) {
    m.chT -= dt; if (rnd() < dt * 6) fxPart(m.x + rr(-.25, .25), m.y + .9, m.z + rr(-.25, .25), rr(-.3, .3), rr(.3, .8), rr(-.3, .3), .6, .04, 1.4, 1.7, 2.2, { grav: 3 });
    if (m.chT <= 0) { m.chS = 3; m.chMul = 1; }
  }
}
// In-world cues for the new tricks, drawn with the monster: the blink rune, the fleeing mark, the
// charge glow and the Crystal Husk (shards and glow).
function drawMon3(m) {
  if (m.bkW > 0) {
    const el = m.elite === 'blink', p = pathAt(G.B, m.s + m.bkD, _ap3), x = p.x - p.tz * m.lat, z = p.z + p.tx * m.lat, y = p.y + .07, u = 1 - m.bkW / (el ? 1 : .8), r = el ? 2.4 : 1.3, pu = .75 + .25 * Math.sin(G.t * 24);
    FX.alpha.push(x, y - .01, z, r * 1.1, r * 1.1, 0, 0, .16, .06, .3, .55 + .3 * u, 4, 0, .52, 1); FX.alpha.push(x, y - .01, z, r * .62, r * .62, 0, 0, .16, .06, .3, .45 + .3 * u, 4, 0, .52, 1);
    // Type-4 ground rings: at age .2 the ring sits at .585 of the half-size, so size = 2 * radius / .585.
    const rk = 2 / .585;
    FX.add.push(x, y, z, r * rk, r * rk, 0, 0, 1.2, .7, 3.2, (.6 + .4 * u) * pu, 4, 0, .2, 1); FX.add.push(x, y, z, r * .55 * rk, r * .55 * rk, 0, 0, 1.4, .8, 3.4, (.5 + .5 * u) * pu, 4, 0, .2, 1);
    FX.add.push(x, y, z, r * (1.7 - u * .7) * rk, r * (1.7 - u * .7) * rk, 0, 0, .7, .45, 2.2, .3 + .5 * u, 4, 0, .2, 1);
    FX.add.push(x, y + .6, z, r * .9, r * 1.6, 0, 0, .5, .3, 1.6, .25 + .35 * u, 2, 0, 0, 0);
    if (rnd() < .5) fxPart(x + rr(-.4, .4) * r * .5, y, z + rr(-.4, .4) * r * .5, 0, rr(1, 2.2), 0, rr(.4, .7), rr(.04, .07), 1, .6, 2.6, { drag: .3 });
    if (el) FX.segs.push(m.x, m.y + .1, m.z, .05, x, y + .05, z, .05, .8, .5, 2.4, .35 + .3 * u);
  }
  if (m.flee) {
    const pu = .6 + .4 * Math.sin(G.t * 10);
    FX.alpha.push(m.x, m.y + .06, m.z, 1.7, 1.7, 0, 0, .3, .2, .02, .55, 4, 0, .52, 1);
    FX.add.push(m.x, m.y + .07, m.z, 1.9, 1.9, 0, 0, 3, 2.3, .5, .8 * pu, 4, 0, .2, 1);
    if (!(m.flT > G.t)) { m.flT = G.t + 1.3; UI.floatText(m.x, m.y + m.def.top + .5, m.z, '$', '#ffd75a', 0, 0); }
    FX.add.push(m.x, m.y + m.def.top + .35 + Math.sin(G.t * 6) * .06, m.z, .32, .32, 0, 0, 2.8, 2.2, .5, .95, 0, 0, 0, 0);
    if (rnd() < .3) fxPart(m.x + rr(-.15, .15), m.y + .6, m.z + rr(-.15, .15), rr(-.3, .3), rr(.3, .8), rr(-.3, .3), rr(.3, .5), .04, 2.8, 2.1, .5, { drag: .8 });
  }
  if (m.chS === 1) FX.add.push(m.x, m.y + .5, m.z, 1.6, 1.3, 0, 0, 1.6, .5, .2, .35, 2, 0, 0, 0);
  if (m.hk > 0) drawHusk(m);
}
function drawHusk(m) {
  const f = m.hk / m.maxHk, top = m.def.top * m.scale / m.def.scale, r = m.rad * 1.15, k = m.scale / 2.7, n = 11, b = .55 + .6 * f, tint = [b, b, b];
  const P = xf(_M[20], null, m.x, m.y, m.z, 0, m.yaw, 0);
  for (let i = 0; i < n; i++) {
    const a = i / n * TAU + (i & 1) * .2, h = top * (.12 + .62 * ((i * .37) % 1)), sz = k * (.75 + .35 * ((i * .61) % 1)) * (.75 + .25 * f);
    KIT.husk.put(xf(_M[21], P, Math.cos(a) * r, h, Math.sin(a) * r, Math.sin(a) * .45, 0, -Math.cos(a) * .45, sz * .9, sz * 1.1, sz * .9), m.flash * .5, tint);
  }
  FX.add.push(m.x, m.y + top * .5, m.z, r * 3, top * 1.3, 0, 0, .3, .7, .9, .08 + .08 * f, 2, 0, 0, 0);
}
