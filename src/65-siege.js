
// Monsters that fight towers. Heavy monsters and every boss swing at towers beside the road; sappers'
// kegs and boss powers (stomp, lightning, curses) hurt them too. A tower at zero health is knocked out:
// it smokes and stays silent until it mends itself, or until someone repairs it (a question in learning mode).
const SIEGE = { ram: 1.8, brute: 1, golem: 1.1, knight: .6, mummy: .6, drummer: .5, brood: .8, toad: .5, wolf: .35 };
const DOWN_TIME = 9;
const siegeMul = m => m.def.boss ? 1 : (SIEGE[m.type] || 0);
function siegeReach(m) { return m.def.boss || m.def.ram ? 4.4 : 3.0 + m.rad; }
function siegeTarget(m) {
  const r = siegeReach(m), crush = m.def.boss || m.def.ram; let best = null, bd = r * r;
  for (const t of G.towers) { if (!t.alive || t.state !== 'active' || (t.down > 0 && !crush)) continue; const d = dist2(t.x, t.z, m.x, m.z); if (d < bd) { bd = d; best = t; } }
  return best;
}
const towerTop = t => ((t.mounts && t.mounts.top) || 3) * (t.sc || 1);
// A knocked-out tower that keeps taking damage collapses: past 60% of its health in extra damage,
// or at once when a boss or wallbreaker hits it (crush).
function hitTower(t, dmg, quiet, crush) {
  if (!t || !t.alive || t.state !== 'active' || !(dmg > 0)) return;
  if (t.down > 0) {
    t.wreck = (t.wreck || 0) + dmg * (MOD.towerDmg || 1); t.flashT = 1;
    fxDust(t.x + rr(-.4, .4), t.y + rr(.3, 1.2), t.z + rr(-.4, .4), 3, .8, { speed: 1.5, a: .5 });
    if (crush || t.wreck >= towerMaxHp(t) * .6) destroyTower(t);
    return;
  }
  t.hp -= dmg * (MOD.towerDmg || 1); t.hurtT = 0; t.flashT = 1;
  const top = towerTop(t);
  fxSparks(t.x + rr(-.5, .5), t.y + rr(.5, top * .7), t.z + rr(-.5, .5), 7, 3.2, 2.4, 1.5, .7, { grav: 7, size: .05 });
  fxDust(t.x + rr(-.4, .4), t.y + rr(.3, 1.2), t.z + rr(-.4, .4), 3, .8, { speed: 1.5, a: .5 });
  if (!quiet) sfx('hammer', t.x, t.z, .75, rnd());
  if (t.hp <= 0) knockOut(t);
}
function knockOut(t, time) {
  const top = towerTop(t); t.hp = 0; t.down = time || DOWN_TIME; t.wreck = 0; t.downN = (t.downN || 0) + 1;
  fxExplosion(t.x, t.y + top * .45, t.z, .55); lightFlash(t.x, t.y + top * .5, t.z, 0xff7a40, 700, .4, 18);
  for (let i = 0; i < 8; i++) { _tm.compose(_tv.set(t.x + rr(-.6, .6), t.y + rr(.6, top), t.z + rr(-.6, .6)), _tq.set(rr(-1, 1), rr(-1, 1), rr(-1, 1), 1).normalize(), _ts.set(.7, .7, .7)); addDebris(KIT.rubble, _tm, [.5, .45, .4], rr(-2.5, 2.5), rr(2, 5), rr(-2.5, 2.5), rr(2, 8), rr(1.4, 2.4)); }
  FX.shake = Math.min(1.2, FX.shake + .3); sfx('explode', t.x, t.z, .9, .3);
  UI.floatText(t.x, t.y + top + .7, t.z, QZ.L('失效！', 'Knocked out!'), '#ff8a6a', 0, 1);
}
// Every frame, for each active tower: knocked-out countdown, slow self-repair, smoke when badly hurt.
function towerHealthTick(t, dt) {
  const mx = towerMaxHp(t), top = towerTop(t);
  t.hurtT = (t.hurtT || 0) + dt; t.flashT = Math.max(0, (t.flashT || 0) - dt * 4);
  if (t.surgeT > 0) { t.surgeT -= dt; if (rnd() < dt * 12) fxPart(t.x + rr(-.7, .7), t.y + rr(.3, top), t.z + rr(-.7, .7), 0, rr(.4, 1), 0, rr(.4, .8), rr(.04, .07), .7, 1.9, 2.6, { drag: .5 }); }
  if (t.frozenT > 0) { t.frozenT -= dt; if (t.down <= 0) t.frozenT = 0; else if (rnd() < dt * 10) fxPart(t.x + rr(-.9, .9), t.y + rr(.2, top), t.z + rr(-.9, .9), 0, rr(-.2, .3), 0, rr(.5, 1), rr(.05, .09), 1.6, 1.9, 2.4, { drag: .8 }); }
  if (t.down > 0) {
    t.down -= dt;
    if (rnd() < dt * 4) fxSmoke(t.x + rr(-.4, .4), t.y + top * rr(.5, .9), t.z + rr(-.4, .4), rr(-.15, .15), rr(.8, 1.4), rr(-.15, .15), rr(1.2, 2), rr(.25, .4), .45, .3, .29, .28, .35, { drag: .6, rise: .4 });
    if (rnd() < dt * 2.5) fxEmbers(t.x + rr(-.5, .5), t.y + rr(.4, top * .6), t.z + rr(-.5, .5), 4, .4);
    if (t.down <= 0) {
      t.down = 0; t.hp = mx * .4; t.hurtT = 0;
      fxRing(t.x, t.y + .05, t.z, 1.6, [.6, 1.6, 2.2], .6, .8); sfx('buildDone', t.x, t.z, .7);
      UI.floatText(t.x, t.y + top + .7, t.z, QZ.L('恢復運作', 'Back online'), '#9fd0ff', 0, 0);
    }
  } else {
    if (t.hp < mx && t.hurtT > 4) t.hp = Math.min(mx, t.hp + mx * .025 * dt);
    if (t.hp < mx * .35 && rnd() < dt * 2) fxSmoke(t.x + rr(-.3, .3), t.y + top * rr(.6, .9), t.z + rr(-.3, .3), 0, rr(.6, 1), 0, rr(1, 1.6), rr(.2, .3), .4, .32, .31, .3, .28, { drag: .6, rise: .4 });
  }
  if (t.hp < mx || t.down > 0) G.hbars.push({ x: t.x, y: t.y + top + .35, z: t.z, f: t.down > 0 ? 1 - t.down / DOWN_TIME : sat(t.hp / mx), tw: true, down: t.down > 0, boss: false, man: false, sh: 0 });
}
const repairCost = t => { const mx = towerMaxHp(t), miss = t.down > 0 ? 1 : 1 - t.hp / mx; return Math.max(10, Math.round(t.spent * .3 * miss / 5) * 5); };
const needsRepair = t => t && t.alive && t.state === 'active' && (t.down > 0 || t.hp < towerMaxHp(t) - .5);
function repairTower(t) {
  if (!needsRepair(t)) return false;
  const c = repairCost(t); if (G.gold < c) return false; G.gold -= c; UI.goldShown = Math.min(UI.goldShown, G.gold);
  t.hp = towerMaxHp(t); t.down = 0; t.hurtT = 0; ACH.add('repair');
  const top = towerTop(t);
  fxRing(t.x, t.y + .05, t.z, 1.8, [.6, 2, 1.1], .6, .9); fxSpiral(t.x, t.y, t.z, 16, 1.25, [.6, 2, 1.1], top + .5);
  fxSparks(t.x, t.y + top * .6, t.z, 12, 3, .8, 2.4, 1.2, { grav: 4, size: .05 }); sfx('buildDone', t.x, t.z, 1);
  UI.floatText(t.x, t.y + top + .7, t.z, QZ.L('修理完成', 'Repaired'), '#9fe8b0', 0, 1);
  return true;
}
// Called from the monster loop: should this monster start a swing at a tower?
function siegeStart(m) {
  if (m.foe || m.atk >= 0 || m.cd > 0 || !m.vis || G.phase !== 'play' || !siegeMul(m)) return false;
  const t = siegeTarget(m); if (!t) return false;
  m.sieg = t; m.atk = 0; m.struck = false; if (m.def.boss) sfx('roar', m.x, m.z, .45, .6);
  return true;
}
// The swing lands (from the monster loop, at the same moment a swing at a footman would).
function siegeStrike(m) {
  const t = m.sieg; m.sieg = null; if (!t || !t.alive || t.down > 0 || dist2(t.x, t.z, m.x, m.z) > (siegeReach(m) + .6) ** 2) return;
  const dx = t.x - m.x, dz = t.z - m.z, l = Math.hypot(dx, dz) || 1, gx = m.x + dx / l * (m.rad + .6), gz = m.z + dz / l * (m.rad + .6);
  if (m.def.boss) { fxTimed(4, t.x, t.y + .06, t.z, 2.6, 2.6, 1.4, .7, .3, .6, .4, { ground: true }); FX.shake = Math.min(1.2, FX.shake + .25); for (let i = 0; i < 5; i++) fxDust(lerp(gx, t.x, i / 4), G.B.heightAt(lerp(gx, t.x, i / 4), lerp(gz, t.z, i / 4)) + .1, lerp(gz, t.z, i / 4), 2, .8, { speed: 1.6 }); }
  else fxDust(gx, m.y + .1, gz, 3, .6, { speed: 1.4 });
  hitTower(t, m.def.dmg * G.dmgMul * siegeMul(m), false, m.def.boss || m.def.ram);
}
// The tower collapses: rubble, dust, a quarter of what it cost back as salvage, and an empty pad.
function destroyTower(t, why) {
  if (!t || !t.alive) return;
  const top = towerTop(t), salvage = Math.round(t.spent * .25);
  fxExplosion(t.x, t.y + top * .4, t.z, .8); fxDust(t.x, t.y + .3, t.z, 26, 2.2, { speed: 3.6, life: 1.6 });
  for (let i = 0; i < 6; i++) fxSmoke(t.x + rr(-.8, .8), t.y + rr(.2, 1.5), t.z + rr(-.8, .8), rr(-.6, .6), rr(.4, 1.2), rr(-.6, .6), rr(1.6, 2.6), rr(.5, .8), .8, .32, .3, .28, .5, { drag: 1.2, rise: .2 });
  FX.decals.add(G.B.heightAt, t.x, t.z, 1.6, .016, .014, .012, .8, 50); FX.shake = Math.min(1.3, FX.shake + .6); sfx('crumble', t.x, t.z, 1.1, .5);
  if (UI.menu && UI.menu.tower === t) UI.closeMenu();
  t.sell(); const i = G.towers.indexOf(t); if (i >= 0) G.towers.splice(i, 1);
  G.gold += salvage; UI.floatText(t.x, t.y + top * .6, t.z, QZ.L('被摧毀！+' + salvage, 'Destroyed! +' + salvage), '#ff7a5a', 0, 1);
  if (why) UI.banner(why, 2.6, true);
}
// Saboteur imps: dive onto the nearest tower, perch on its top and jam it until shot down or bored.
function impJam(m, dt) {
  const t = m.latch;
  if (t) {
    if (!t.alive || t.state !== 'active' || m.hp <= 0 || G.phase !== 'play') { m.latch = null; return false; }
    m.latchT -= dt; if (m.latchT <= 0) { m.latch = null; m.jammed = true; return false; }
    const top = t.y + towerTop(t) + .25, a = G.t * 3 + m.lseed;
    m.x = damp(m.x, t.x + Math.cos(a) * .35, 6, dt); m.z = damp(m.z, t.z + Math.sin(a) * .35, 6, dt); m.y = damp(m.y, top, 6, dt); m.yaw += dt * 3; m.ph += dt * m.def.flap;
    t.stun = Math.max(t.stun || 0, .3);
    if (rnd() < dt * 6) fxPart(t.x + rr(-.5, .5), top - rr(0, 1.5), t.z + rr(-.5, .5), rr(-.4, .4), rr(.2, .8), rr(-.4, .4), .5, .05, 1.6, .6, 2.2, { drag: .8 });
    return true;
  }
  if (m.jammed || G.phase !== 'play' || !m.vis) return false;
  for (const q of G.towers) if (q.alive && q.state === 'active' && !(q.down > 0) && !G.mons.some(o => o !== m && o.latch === q) && dist2(q.x, q.z, m.x, m.z) < 9) {
    m.latch = q; m.latchT = m.def.jam; sfx('batScreech', m.x, m.z, .8, rnd());
    UI.floatText(q.x, q.y + towerTop(q) + 1, q.z, QZ.L('被干擾！', 'Jammed!'), '#d8a0ff', 0, 0); return true;
  }
  return false;
}
// Boss powers and sapper kegs also land on towers.
function siegeSplash(x, z, r, dmg) { for (const t of G.towers) if (t.alive && t.state === 'active' && dist2(t.x, t.z, x, z) < r * r) hitTower(t, dmg, true); }
