// Extra effects: feedback in the world when a question is answered, celebrations for boons and
// unlocks, and flourishes for the newer towers and statuses. `FX2.lite` thins the particle counts
// for slower school computers (set from the lobby's settings).
const FX2 = { lite: false, shake: 1 };
const fxN = n => FX2.lite ? Math.max(1, Math.round(n * .4)) : n;
// A straight beam drawn through the lightning-bolt batch (no jitter, no fork).
function fxBeam(a, b, life, col, width) { FX.bolts.push({ a: a.slice(), b: b.slice(), life, max: life, col, width, seed: 0, re: 1e9, pts: [a.slice(), b.slice()], fork: -1 }); }
function fxPillar(x, y, z, col, h = 7, life = .8, w = 1) {
  fxTimed(6, x, y + h * .5, z, w, h, col[0], col[1], col[2], .85, life);
  fxTimed(6, x, y + h * .5, z, w * .35, h * 1.1, col[0] * 1.6, col[1] * 1.6, col[2] * 1.6, 1, life * .8);
}
function fxRing(x, y, z, r, col, life = .6, a = .8) { fxTimed(4, x, y + .1, z, r * 2, r * 2, col[0], col[1], col[2], a, life, { ground: true }); }
// Motes that spiral up around a point.
function fxSpiral(x, y, z, n, rad, col, h = 3) {
  n = fxN(n);
  for (let i = 0; i < n; i++) { const a = i / n * TAU + rnd() * .4, r = rad * rr(.6, 1.1); fxPart(x + Math.cos(a) * r, y + rr(0, .6), z + Math.sin(a) * r, -Math.sin(a) * 1.4, rr(1.6, 2.8) * h / 3, Math.cos(a) * 1.4, rr(.7, 1.2), rr(.05, .09), col[0] * rr(1, 1.6), col[1] * rr(1, 1.6), col[2], { drag: .9, rise: .2 }); }
}
// A small firework shell: rises, then bursts.
const FX2Q = [];
function fxFirework(x, y, z, col, delay = 0) { FX2Q.push({ x, y, z, col, t: -delay, vy: rr(9, 11), h: 0, done: false }); }
function updateFX2(dt) {
  for (let i = FX2Q.length - 1; i >= 0; i--) {
    const f = FX2Q[i]; f.t += dt; if (f.t < 0) continue;
    if (!f.boom) {
      f.h += f.vy * dt; f.vy -= 9 * dt;
      fxPart(f.x + rr(-.05, .05), f.y + f.h, f.z + rr(-.05, .05), 0, -.5, 0, .35, .07, 2.6, 1.8, .8, { drag: 2 });
      if (f.vy < 1.5) {
        f.boom = true; const c = f.col, cy = f.y + f.h, n = fxN(46);
        for (let k = 0; k < n; k++) { const a = rnd() * TAU, e = Math.acos(rr(-1, 1)) - PI / 2, s = rr(3.5, 5.5); fxPart(f.x, cy, f.z, Math.cos(a) * Math.cos(e) * s, Math.sin(e) * s, Math.sin(a) * Math.cos(e) * s, rr(.9, 1.5), rr(.06, .1), c[0] * 2.2, c[1] * 2.2, c[2] * 2.2, { grav: 2.2, drag: 1.4, streak: 1 }); }
        fxTimed(2, f.x, cy, f.z, 6, 6, c[0], c[1], c[2], .5, .35); lightFlash(f.x, cy, f.z, 0xffe0a0, 700, .45, 26); sfx('coin', f.x, f.z, .5, 1);
        swapRemove(FX2Q, i);
      }
    }
  }
}

// Where a command happens, for answer feedback: a pad, a tower, the cave or the beacon.
function fxAnswer(at, ok, streak, gold) {
  if (!at || !G.B) return;
  const x = at.x, z = at.z, y = at.y !== undefined ? at.y : G.B.heightAt(x, z);
  if (!ok) { fxRing(x, y, z, 1.8, [1.4, .3, .25], .45, .5); fxDust(x, y, z, fxN(5), .6, { c: [.3, .16, .15], speed: 1.6 }); return; }
  const hot = streak >= 5 ? [2.2, 1.2, 2.4] : streak >= 3 ? [1.2, 2, 2.4] : [2.4, 1.8, .7];
  fxPillar(x, y, z, hot, 6 + Math.min(streak, 6) * .6, .75, 1 + Math.min(streak, 6) * .08);
  fxRing(x, y, z, 2.2 + Math.min(streak, 6) * .25, hot, .6);
  fxSpiral(x, y, z, 16 + Math.min(streak, 6) * 3, .9, [1.6, 1.3, .5]);
  lightFlash(x, y + 1.5, z, 0xffd070, 520, .4, 18);
  if (gold > 0) { const n = Math.min(6, Math.max(2, Math.round(gold / 4))); for (let i = 0; i < n; i++) UI.coinFrom(x + rr(-.4, .4), y + 1 + rr(0, .8), z + rr(-.4, .4), gold / n); UI.floatText(x, y + 2.2, z, '+' + gold, '#ffe2a0', 0, 1); }
  if (streak >= 3) UI.floatText(x, y + 4.6, z, QZ.L('連對 x' + streak, 'x' + streak + ' streak'), streak >= 5 ? '#e7b6ff' : '#9fe0ff', .2, 0);
  if (streak === 5 || streak === 10 || streak === 15) { const b = G.B.beacon; for (let i = 0; i < (streak >= 10 ? 5 : 3); i++) fxFirework(b.x + rr(-3, 3), b.y, b.z + rr(-3, 3), [rr(.6, 1.4), rr(.6, 1.2), rr(.6, 1.4)], i * .25); }
}
// A boon lands: a pillar on the beacon, a wave across the board, sparkles on every tower.
function fxBoon(r) {
  if (!G.B) return; const b = G.B.beacon, col = [[1.6, 1.5, 1.3], [.6, 1.3, 2.4], [1.7, .9, 2.4], [2.4, 1.5, .5]][r] || [2, 2, 2];
  fxPillar(b.x, b.y - .5, b.z, col, 12, 1.1, 1.6); fxRing(b.x, b.y, b.z, 9, col, 1.1, .6); fxRing(b.x, b.y, b.z, 4, col, .7, .9);
  lightFlash(b.x, b.y + 2, b.z, 0xfff0c0, 1800, .7, 40);
  for (const t of G.towers) if (t.alive && t.state === 'active') fxSpiral(t.x, t.y + .4, t.z, 8, .7, col, 2.4);
  if (r >= 2) for (let i = 0; i < r; i++) fxFirework(b.x + rr(-2.5, 2.5), b.y, b.z + rr(-2.5, 2.5), col, .2 + i * .3);
  FX.shake = Math.min(1, FX.shake + .2);
}
function fxUnlock() { if (!G.B) return; const b = G.B.beacon; for (let i = 0; i < 6; i++) fxFirework(b.x + rr(-4, 4), b.y, b.z + rr(-4, 4), [rr(.8, 1.6), rr(.6, 1.4), rr(.4, 1.2)], i * .22); }

// Status flourishes, drawn every frame for each live monster (from drawMonster).
function drawStatusFX(m) {
  const sc = m.scale, t = G.t;
  if (m.burnT > 0) {
    const k = Math.min(1, m.burnT / 1.2);
    FX.add.push(m.x + Math.sin(t * 7 + m.lseed) * .05, m.y + m.hitH * .55, m.z, .55 * sc, .75 * sc, 0, 1, 3, 2.4, 1.4, .85 * k, 1, m.lseed * 3, 0, 0);
    FX.add.push(m.x, m.y + m.hitH * .6, m.z, 1.6 * sc, 1.6 * sc, 0, 0, 1.2, .5, .12, .16 * k, 2, 0, 0, 0);
  }
  if (m.frostT > 0) {
    FX.add.push(m.x, m.y + m.hitH * .7, m.z, 1.7 * sc, 1.9 * sc, 0, 0, .35, .65, 1.2, .2 * Math.min(1, m.frostT), 2, 0, 0, 0);
    if (rnd() < (FX2.lite ? .08 : .22)) fxPart(m.x + rr(-.35, .35) * sc, m.y + m.hitH + rr(.2, .6), m.z + rr(-.35, .35) * sc, rr(-.1, .1), rr(-.5, -.2), rr(-.1, .1), rr(.5, .9), rr(.035, .055), 1.5, 1.9, 2.4, { drag: .5, wob: 1 });
  }
  if (m.stunT > 0) { const n = 3, y = m.y + m.hitH * 1.4 + .5 * sc; for (let i = 0; i < n; i++) { const a = t * 6 + i * TAU / n; FX.add.push(m.x + Math.cos(a) * .35 * sc, y, m.z + Math.sin(a) * .35 * sc, .22, .22, 0, 0, 3, 2.6, .8, .9, 0, 0, 0, 0); } }
  if (m.poisonT > 0) { FX.add.push(m.x, m.y + m.hitH * .6, m.z, 1.4 * sc, 1.4 * sc, 0, 0, .25, 1.1, .2, .1 + .05 * m.poisonN, 2, 0, 0, 0); if (rnd() < (FX2.lite ? .05 : .15) * m.poisonN) fxPart(m.x + rr(-.25, .25) * sc, m.y + m.hitH + rr(0, .3), m.z + rr(-.25, .25) * sc, 0, rr(.4, .9), 0, rr(.4, .7), rr(.04, .07), .5, 1.9, .4, { drag: 1, rise: .3 }); }
  if (m.sunT > 0 && rnd() < .06) fxSparks(m.x, m.y + m.hitH, m.z, 2, 2.2, 2.4, .7, .3, { size: .05, grav: 5 });
}
// Every elite leaves a burst in its affix colour; shield-breakers get a shatter ring.
function fxEliteDeath(m) {
  const c = ELITE[m.elite] ? ELITE[m.elite].col : [1.5, 1.2, .5];
  fxRing(m.x, m.y, m.z, 2.6 * m.scale, c, .55, .9); fxSparks(m.x, m.y + m.hitH, m.z, fxN(20), 6, c[0] * 1.6, c[1] * 1.6, c[2] * 1.6, { size: .08, grav: 5 });
  fxPillar(m.x, m.y, m.z, c, 4, .5, .8); lightFlash(m.x, m.y + 1, m.z, 0xffffff, 380, .3, 14);
}
