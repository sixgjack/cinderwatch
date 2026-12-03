
// Round 21: progression you can feel.
//  - 守城者等級 (warden level): XP from everything — right answers, waves, bosses, floors, quests, workshop
//    upgrades and achievements. Every level pays out (charms, materials, embers; big ones every 5) with a
//    celebration, in battle and in the lobby.
//  - Run gains: what this run earned, shown on the run summary.
//  - Next goal: the lobby always points at the most useful next step.
if (META.D.wlv === undefined) { META.D.wlv = 1; META.D.wxp = 0; }
G.gain = { xp: 0, embers: 0, charms: 0, ore: 0, crystal: 0, core: 0 };
const gainReset = () => { G.gain = { xp: 0, embers: 0, charms: 0, ore: 0, crystal: 0, core: 0 }; };
const addGain = r => { for (const k in r) if (G.gain[k] !== undefined) G.gain[k] += r[k]; };
const XP = { right: 10, wave: 15, boss: 60, floor: 80, quest: 50, perk: 20, ach: 40 };
const WARDEN = (() => {
  const D = META.D;
  const need = l => 100 + 50 * l;
  const reward = l => l % 10 === 0 ? { charms: 5, crystal: 2, core: 1 } : l % 5 === 0 ? { charms: 3, crystal: 1, embers: 40 } : l % 2 ? { charms: 1, embers: 20 } : { ore: 2, embers: 20 };
  const queue = [];
  function add(n) {
    if (!n) return; D.wxp += n; if (G.gain) G.gain.xp += n;
    while (D.wxp >= need(D.wlv)) { D.wxp -= need(D.wlv); D.wlv++; const r = reward(D.wlv); giveReward(r); addGain(r); celebrate(D.wlv, r); }
    metaSave();
  }
  function celebrate(l, r) {
    queue.push([l, r]); sfx('horn', CAM.x, CAM.z, 1, .9);
    if (G.B && G.phase === 'play' && !QZ.inLobby()) {
      const b = G.B.beacon; UI.banner(QZ.L('守城者等級 ' + l + '！', 'Warden level ' + l + '!'), 3, false);
      for (let i = 0; i < 4; i++) fxFirework(b.x + rr(-3, 3), b.y + 2, b.z + rr(-3, 3), [2.8, 2.2, .7], i * .2);
      fxPillar(b.x, b.y, b.z, [2.8, 2.2, .7], 14, 1, 1.4); UI.floatText(b.x, b.y + 5, b.z, rewardText(r), '#ffe68a', .4, 1);
    }
  }
  return { add, need, reward, lv: () => D.wlv, xp: () => D.wxp, frac: () => D.wxp / need(D.wlv), take: () => queue.shift() };
})();
const rewardText = r => [r.charms ? '+' + r.charms + QZ.L(' 祈願符', ' charms') : '', r.embers ? '+' + r.embers + QZ.L(' 精華', ' embers') : '', ...MAT_KEYS.map(k => r[k] ? '+' + r[k] + ' ' + QZ.L(MATS[k].zh, MATS[k].en) : '')].filter(Boolean).join(QZ.L('、', ', '));

// The rewards earned this run, for the run summary (74-quiz.js).
function gainHTML(L, esc) {
  const g = G.gain || {}, it = [['star', g.xp, L('經驗', 'XP')], ['flame', g.embers, L('精華', 'embers')], ['star', g.charms, L('祈願符', 'charms')], ...MAT_KEYS.map(k => [MATS[k].icon, g[k], L(MATS[k].zh, MATS[k].en)])].filter(x => x[1] > 0);
  if (!it.length) return '';
  return '<div class="qz-gain"><b>' + esc(L('今局收穫', 'This run earned')) + '</b><div>' + it.map(([ic, n, nm]) => '<span><canvas data-icon="' + ic + '" width="26" height="26" aria-hidden="true"></canvas>+' + n + ' <small>' + esc(nm) + '</small></span>').join('') + '</div><p>' + esc(L('守城者 Lv ' + META.D.wlv + ' · 距離下一級 ' + (WARDEN.need(META.D.wlv) - META.D.wxp) + ' 經驗', 'Warden Lv ' + META.D.wlv + ' · ' + (WARDEN.need(META.D.wlv) - META.D.wxp) + ' XP to the next level')) + '</p></div>';
}

// The most useful next step, for the lobby: [text zh, text en, page or null].
function nextGoal() {
  const D = META.D, qr = QUEST.ready();
  if (qr) return ['每日任務有 ' + qr + ' 個獎勵可以領取', qr + ' daily quest reward' + (qr > 1 ? 's' : '') + ' to claim', 'goals'];
  if (D.charms >= 1) return ['你有 ' + D.charms + ' 個祈願符：去山神祈願抽塔', 'You have ' + D.charms + ' charm' + (D.charms > 1 ? 's' : '') + ': draw at the mountain shrine', 'draw'];
  for (const k of D.owned) for (let i = 0; i < 3; i++) { const l = perkLv(k, i); if (l < PERK_MAX && matOK(PERK_COST[l])) return ['工坊：素材足夠強化' + QZ.tname(k), 'Workshop: you can upgrade the ' + QZ.tname(k), 'workshop']; }
  const q = QUEST.roll().list.find(x => x.n < x.goal); if (q) return ['今日任務：' + QUEST.text(q) + '（' + q.n + '/' + q.goal + '）', 'Today: ' + QUEST.text(q) + ' (' + q.n + '/' + q.goal + ')', 'goals'];
  return ['再 ' + (WARDEN.need(D.wlv) - D.wxp) + ' 經驗升到守城者 Lv ' + (D.wlv + 1), (WARDEN.need(D.wlv) - D.wxp) + ' XP to warden level ' + (D.wlv + 1), 'goals'];
}
