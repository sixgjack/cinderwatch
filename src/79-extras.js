
// Round 13: the wave preview, the gold thief and the first-run tutorial's progress.

// ---- Wave preview ----
// Between waves the next wave is rolled ahead of time, so the HUD can show what is coming; startWave
// then uses that same roll.
const PEEK = { q: null, key: '' };
function peekKey() { return G.B ? G.boardIndex + ':' + G.level + ':' + (G.k % 5 + 1) : ''; }
function peekWave() {
  if (!G.B || G.phase !== 'play' || G.spawning) return null;
  const key = peekKey();
  if (PEEK.key !== key || !PEEK.q) { PEEK.key = key; PEEK.q = buildWave(G.k % 5 + 1, G.level); }
  const groups = [], at = {};
  for (const e of PEEK.q) { if (at[e.type] === undefined) { at[e.type] = groups.length; groups.push({ type: e.type, n: 0 }); } groups[at[e.type]].n++; }
  return groups;
}
function takePeek() { const ok = PEEK.q && PEEK.key === peekKey(); const q = ok ? PEEK.q : null; PEEK.q = null; PEEK.key = ''; return q; }

// ---- Gold thief ----
// Now and then a golden rat dashes down the road with a sack of gold. Catch it for a big payout; if
// it gets away it takes some of your gold with it (it never costs a life).
Object.assign(MON, { thief: { name: 'Gold thief', tip: 'Catch it for gold; if it escapes it steals some.', hp: 70, spd: 3.05, rad: .24, mass: .6, bounty: 1, lives: 0, hitH: .25, top: .62, dmg: 0, atkT: 1, eye: [3, 2.4, .6], scale: 1.45, death: 'fur', cat: 'swarm', tint: [2.3, 1.75, .45], thief: true } });
RIGS.thief = RIGS.rat; EYES.thief = EYES.rat;
function thiefMaybe() {
  if (G.bossWave || waveNumber() < 2 || rnd() > .22) return;
  const t = rr(3, 9); G.queue.push({ t, type: 'thief', hpMul: (1 + .3 * G.level) * (1 + .1 * G.k) }); G.queue.sort((a, b) => a.t - b.t);
}
const thiefLoot = () => Math.round((70 + 35 * G.level) * (MOD.gold || 1));
function thiefCaught(m) {
  const g = thiefLoot(); dropCoins(m.x, m.y + .4, m.z, g, 12); ACH.add('thief');
  for (let i = 0; i < 2; i++) fxFirework(m.x + rr(-.6, .6), m.y + .4, m.z + rr(-.6, .6), [2.8, 2.2, .6], i * .2);
  UI.floatText(m.x, m.y + 1.4, m.z, '+' + g, '#ffd75a', 0, 1); sfx('coin', m.x, m.z, 1, 1);
}
function thiefEscape(m) {
  const g = Math.min(Math.round(G.gold * .15), 60 + 20 * G.level); G.gold = Math.max(0, G.gold - g); UI.goldShown = Math.min(UI.goldShown, G.gold);
  const b = G.B.beacon; UI.floatText(b.x, b.y + 3, b.z, '-' + g, '#ff8a6a', 0, 1); sfx('uiDeny', b.x, b.z, .8);
  UI.banner(QZ.L('金鼠偷走了 ' + g + ' 金幣！', 'The thief got away with ' + g + ' gold!'), 2.4, true);
}
function extrasTick(dt) {
  for (const m of G.mons) {
    if (!m.def.thief || m.dead) continue;
    if (!m.told && m.vis) { m.told = 1; UI.banner(QZ.L('金鼠出沒！', 'Gold thief!'), 2.2, false); sfx('coin', m.x, m.z, .8, .5); }
    if (rnd() < dt * 22) fxPart(m.x + rr(-.15, .15), m.y + .3, m.z + rr(-.15, .15), rr(-.3, .3), rr(.4, 1.1), rr(-.3, .3), rr(.4, .7), rr(.03, .055), 2.8, 2.1, .5, { drag: .8 });
    FX.add.push(m.x, m.y + .35, m.z, 1.2, 1.2, 0, 0, 1.4, 1.1, .3, .35, 2, 0, 0, 0);
  }
}

// ---- First-run tutorial ----
// A few pointers at the real controls, each shown once, on this device, in learning mode.
const TUT = (() => {
  const KEY = 'cinderwatch.tut.v1';
  let done = {}; try { done = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(done)); } catch (e) {} };
  return { done: id => !!done[id], finish(id) { if (done[id]) return; done[id] = Date.now(); save(); }, reset() { done = {}; save(); } };
})();
