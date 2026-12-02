
// Round 19: daily quests (每日任務) and the endless trial (無盡試煉).
//  - Every day three quests are picked from the pool (the same three for everyone on that date). Progress
//    counts in learning runs; finishing all three gives a bonus charm.
//  - Endless trial: start on any floor you have reached; after each boss the board stays and the
//    difficulty goes up, so the waves never end. Elites and heavy monsters drop materials twice as often.
const QUEST_POOL = [
  ['right', [15, 25, 40], '答對 {n} 題', 'Get {n} questions right', { charms: 2 }],
  ['boss', [1, 2], '打倒 {n} 個首領', 'Defeat {n} bosses', { charms: 2, ore: 1 }],
  ['kill', [120, 250], '打倒 {n} 隻怪物', 'Defeat {n} monsters', { ore: 3 }],
  ['build', [8, 12], '建造 {n} 座塔', 'Build {n} towers', { embers: 30, ore: 1 }],
  ['upg', [5, 10], '升級塔 {n} 次', 'Upgrade towers {n} times', { ore: 2, crystal: 1 }],
  ['mach', [3, 5], '開動地圖機關 {n} 次', 'Work map machines {n} times', { crystal: 1, embers: 20 }],
  ['mats', [3, 6], '拾取 {n} 份素材', 'Pick up {n} materials', { charms: 1, ore: 2 }],
  ['react', [15, 30], '觸發 {n} 次元素反應', 'Set off {n} elemental reactions', { crystal: 1, ore: 1 }],
  ['streak', [6, 10], '連續答對 {n} 題', 'Get {n} right in a row', { charms: 2 }],
  ['wave', [10, 20], '一局之內守到第 {n} 波', 'Reach wave {n} in one run', { embers: 40, crystal: 1 }],
];
const QUEST = (() => {
  const D = META.D;
  const today = () => new Date().toISOString().slice(0, 10);
  function roll() {
    const day = today(); if (D.quests && D.quests.day === day) return D.quests;
    let h = 0; for (const ch of day) h = (h * 31 + ch.charCodeAt(0)) >>> 0;
    const ids = QUEST_POOL.map((_, i) => i), pick = [];
    while (pick.length < 3) { h = (h * 1103515245 + 12345) >>> 0; const i = ids.splice(h % ids.length, 1)[0]; pick.push(i); }
    D.quests = { day, list: pick.map(i => { const P = QUEST_POOL[i]; h = (h * 1103515245 + 12345) >>> 0; return { k: P[0], goal: P[1][h % P[1].length], n: 0, claimed: false }; }), bonus: false };
    metaSave(); return D.quests;
  }
  const def = q => QUEST_POOL.find(p => p[0] === q.k);
  const text = q => { const P = def(q); return QZ.L(P[2], P[3]).replace('{n}', q.goal); };
  function add(k, n = 1, max) {
    if (!QZ.on) return; const Q = roll(); let changed = false;
    for (const q of Q.list) { if (q.k !== k || q.n >= q.goal) continue; const was = q.n; q.n = Math.min(q.goal, max ? Math.max(q.n, n) : q.n + n); if (q.n !== was) changed = true; if (q.n >= q.goal && was < q.goal) { UI.banner(QZ.L('任務完成：', 'Quest done: ') + text(q), 2.6, false); sfx('coin', CAM.x, CAM.z, 1, 1.2); } }
    if (changed) metaSave();
  }
  function claim(i) {
    const Q = roll(), q = Q.list[i]; if (!q || q.claimed || q.n < q.goal) return false;
    q.claimed = true; giveReward(def(q)[4]); WARDEN.add(XP.quest);
    if (!Q.bonus && Q.list.every(x => x.claimed)) { Q.bonus = true; META.D.charms += 2; }
    metaSave(); return true;
  }
  return { roll, add, claim, text, reward: q => def(q)[4], ready: () => roll().list.filter(q => !q.claimed && q.n >= q.goal).length };
})();
function giveReward(r) { if (r.charms) META.D.charms += r.charms; if (r.embers) BEACON.give(r.embers); for (const k of MAT_KEYS) if (r[k]) META.D.mats[k] += r[k]; metaSave(); }

// ---- Endless trial ----
function endlessNext() {
  // Called when a boss falls in the endless trial: the board stays, the difficulty rises.
  G.level++; G.advance = false; G.k = 0; G.spawning = false; G.bossWave = false; G.nextIn = 8; G.queue = [];
  G.bountyMul = 1 + .18 * G.level; G.dmgMul = 1.55 + .2 * G.level;
  const w = waveNumber(); if (w > (META.D.bestEndless || 0)) { META.D.bestEndless = w; metaSave(); }
  G.phase = 'play'; G.phaseT = 0;
  UI.banner(QZ.L('無盡試煉 · 第 ' + (G.level - RUN.endlessFrom + 1) + ' 輪', 'Endless trial · round ' + (G.level - RUN.endlessFrom + 1)), 3, false);
  fxRing(G.B.beacon.x, G.B.beacon.y + .1, G.B.beacon.z, 6, [2.8, 1.4, .5], 1, .8); sfx('horn', CAM.x, CAM.z, .9, .7);
}
