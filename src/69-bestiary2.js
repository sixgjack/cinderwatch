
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
