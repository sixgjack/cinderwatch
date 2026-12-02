
// Round 15: the beacon grows (育成). The beacon fires at monsters near it, and between runs students
// spend embers (烽火精華, earned for right answers, cleared waves and floors) on six beacon skills.
const BEACON = (() => {
  const KEY = 'cinderwatch.beacon.v1';
  const D = { ember: 0, lv: {}, total: 0 };
  try { const j = JSON.parse(localStorage.getItem(KEY) || 'null'); if (j) { D.ember = j.ember || 0; D.lv = j.lv || {}; D.total = j.total || 0; } } catch (e) {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(D)); } catch (e) {} };
  // [id, icon, zh, en, zh effect per level, en effect per level]
  const SK = [
    ['bolt', 'flame', '烽火箭', 'Beacon bolt', '烽火向附近怪物射出火箭，傷害 +60%／級', 'The beacon shoots fire at monsters near it: +60% damage a level'],
    ['nova', 'meteor', '烽火新星', 'Beacon nova', '主動技（N）：烽火四周爆炸，擊退怪物', 'Active (N): a blast around the beacon that throws monsters back'],
    ['ward', 'helm', '守護之火', 'Guardian flame', '烽火生命 +2／級', '+2 beacon lives a level'],
    ['aura', 'banner', '烽火光環', 'Beacon aura', '所有塔傷害 +4%／級', '+4% damage for every tower a level'],
    ['gold', 'coin', '烽火庫房', 'Beacon vault', '每層開局金幣 +25／級', '+25 starting gold on every floor a level'],
    ['light', 'lantern', '烽火照明', 'Beacon light', '黑暗中烽火照亮範圍 +2／級', 'In the dark the beacon lights 2 more a level'],
  ];
  const MAX = 5, COST = [10, 25, 45, 70, 100];
  const lv = id => D.lv[id] || 0;
  return {
    SK, MAX, lv, cost: id => COST[lv(id)] || 0, ember: () => D.ember, total: () => D.total,
    earn(n, at) { if (!QZ.on) return; D.ember += n; D.total += n; save(); if (at) UI.floatText(at.x, at.y + 3.2, at.z, '+' + n + QZ.L(' 精華', ' ember'), '#ffb070', 0, 0); },
    buy(id) { const c = COST[lv(id)]; if (lv(id) >= MAX || D.ember < c) return false; D.ember -= c; D.lv[id] = lv(id) + 1; save(); return true; },
    give(n) { D.ember += n; save(); },
    reset() { D.ember = 0; D.lv = {}; D.total = 0; save(); },
    lives: () => 2 * lv('ward'), gold: () => 25 * lv('gold'), aura: () => 1 + .04 * lv('aura'), sight: () => 8 + 2 * lv('light'),
  };
})();
const NOVA = { cd: 0 };
const novaCD = () => 60 - 6 * BEACON.lv('nova');
let _bcT = 0;
function beaconTick(dt) {
  const B = G.B; if (!B || G.phase !== 'play') return;
  if (NOVA.cd > 0) NOVA.cd -= dt;
  _bcT -= dt; if (_bcT > 0) return;
  const b = B.beacon, r = 9, lvl = BEACON.lv('bolt');
  let best = null, bd = r * r; for (const m of G.mons) { if (m.dead || m.hp <= 0 || !m.vis || m.under || m.tun || m.dark) continue; const d = dist2(m.x, m.z, b.x, b.z); if (d < bd) { bd = d; best = m; } }
  if (!best) { _bcT = .3; return; }
  _bcT = Math.max(1.2, 3 - .3 * lvl);
  const top = [b.x, b.y + 4.2, b.z], to = [best.x, best.y + best.hitH, best.z], dmg = 22 * (1 + .6 * lvl) * (1 + .27 * G.level);
  fxBolt(top, to, .3, [2.8, 1.2, .3], .12); fxSparks(to[0], to[1], to[2], 8, 3, 2.8, 1.4, .4, { size: .06, grav: 5 }); lightFlash(top[0], top[1], top[2], 0xffa040, 500, .15, 14);
  hitMonster(best, dmg, 'fire', 0, 0, null); sfx('ignite', b.x, b.z, .35, .8);
}
function fireNova() {
  if (BEACON.lv('nova') < 1 || NOVA.cd > 0 || G.phase !== 'play') return false;
  const b = G.B.beacon, r = 6 + .5 * BEACON.lv('nova'), dmg = 120 * (1 + .5 * BEACON.lv('nova')) * (1 + .27 * G.level);
  NOVA.cd = novaCD(); ACH.add('nova');
  fxExplosion(b.x, b.y + 1, b.z, 1.4); fxRing(b.x, b.y + .05, b.z, r, [2.8, 1.2, .3], .9, .9); fxPillar(b.x, b.y, b.z, [2.8, 1.4, .4], 12, .9, 1.6);
  lightFlash(b.x, b.y + 2, b.z, 0xffa040, 2600, .6, 40); FX.shake = Math.min(1.3, FX.shake + .6); sfx('explode', b.x, b.z, 1.2, .3);
  for (const m of G.mons) { if (m.dead || m.hp <= 0 || m.under || m.tun) continue; const d = Math.hypot(m.x - b.x, m.z - b.z); if (d > r) continue; if (!m.def.boss) m.ks = Math.min(m.ks || 0, -6); hitMonster(m, dmg * (1 - .4 * d / r), 'blast', 0, 0, null); }
  return true;
}
// The lobby's beacon drawer.
function beaconHTML(L, esc) {
  let h = '<p class="lb-note">' + esc(L('答對 +1 精華 · 每波 +3 · 每層 +10', 'Right answer +1 ember · wave +3 · floor +10')) + '</p><p class="bc-have"><b>' + BEACON.ember() + '</b> ' + esc(L('烽火精華', 'embers')) + '</p><div class="bc-grid">';
  for (const [id, icon, zh, en, dz, de] of BEACON.SK) {
    const n = BEACON.lv(id), c = BEACON.cost(id), max = n >= BEACON.MAX, can = !max && BEACON.ember() >= c;
    h += '<div class="bc-sk"><canvas data-icon="' + icon + '" width="26" height="26" aria-hidden="true"></canvas><div class="bc-tx"><b>' + esc(L(zh, en)) + '</b><small>' + esc(L(dz, de)) + '</small><span class="bc-pips" aria-label="' + n + '/' + BEACON.MAX + '">' + '<i class="on"></i>'.repeat(n) + '<i></i>'.repeat(BEACON.MAX - n) + '</span></div>' +
      '<button type="button" class="lb-btn sm bc-buy" data-act="bup" data-k="' + id + '"' + (can ? '' : ' disabled') + '>' + (max ? esc(L('滿級', 'Max')) : '+ ' + c) + '</button></div>';
  }
  return h + '</div>';
}
