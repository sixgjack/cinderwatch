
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
    earn(n, at) { if (!QZ.on) return; D.ember += n; D.total += n; save(); if (G.gain) G.gain.embers += n; if (at) UI.floatText(at.x, at.y + 3.2, at.z, '+' + n + QZ.L(' 精華', ' ember'), '#ffb070', 0, 0); },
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
  if (LT.beacon && LT.beaconHex !== META.D.elem) { LT.beaconHex = META.D.elem; LT.beacon.color.setHex(BELEM[META.D.elem][6]); }
  if (NOVA.cd > 0) NOVA.cd -= dt;
  _bcT -= dt; if (_bcT > 0) return;
  const b = B.beacon, r = 9, lvl = BEACON.lv('bolt');
  let best = null, bd = r * r; for (const m of G.mons) { if (m.dead || m.hp <= 0 || !m.vis || m.under || m.tun || m.dark) continue; const d = dist2(m.x, m.z, b.x, b.z); if (d < bd) { bd = d; best = m; } }
  if (!best) { _bcT = .3; return; }
  _bcT = Math.max(1.2, 3 - .3 * lvl);
  const top = [b.x, b.y + 4.2, b.z], to = [best.x, best.y + best.hitH, best.z], dmg = 22 * (1 + .6 * lvl) * (1 + .27 * G.level);
  // The beacon's element (烽火育成 page): fire burns, ice slows, thunder chains, light pierces a line.
  const e = META.D.elem, E = BELEM[e] || BELEM.fire, col = E[5];
  fxBolt(top, to, .3, col, e === 'light' ? .2 : .12); fxSparks(to[0], to[1], to[2], 10, 3, col[0], col[1], col[2], { size: .06, grav: 5 }); lightFlash(top[0], top[1], top[2], E[6], 600, .15, 14);
  if (e === 'fire') { hitMonster(best, dmg, 'fire', 0, 0, null); if (!best.dead && best.elite !== 'warded') { best.burnT = 3; best.burnD = Math.max(best.burnD || 0, dmg * .25); } sfx('ignite', b.x, b.z, .35, .8); }
  else if (e === 'ice') { hitMonster(best, dmg * .85, 'cold', 0, 0, null); if (!best.dead) { slowMonster(best, .5, 2.5); best.frostT = Math.max(best.frostT || 0, 2.5); } sfx('crumble', b.x, b.z, .3, .9); }
  else if (e === 'thunder') { let cur = best, hit = [best]; hitMonster(best, dmg * .9, 'bolt', 0, 0, null); for (let j = 0; j < 2; j++) { let nb = null, nd = 16; for (const m of G.mons) { if (m.dead || hit.includes(m) || m.dark || m.tun || m.under) continue; const d2 = dist2(m.x, m.z, cur.x, cur.z); if (d2 < nd) { nd = d2; nb = m; } } if (!nb) break; fxBolt([cur.x, cur.y + cur.hitH, cur.z], [nb.x, nb.y + nb.hitH, nb.z], .25, col, .08); hitMonster(nb, dmg * .6, 'bolt', 0, 0, null); hit.push(nb); cur = nb; } sfx('zap', b.x, b.z, .5, .7); }
  else { const dx = best.x - b.x, dz = best.z - b.z, l = Math.hypot(dx, dz) || 1, ux = dx / l, uz = dz / l; for (const m of G.mons) { if (m.dead || m.dark || m.tun || m.under) continue; const ax = m.x - b.x, az = m.z - b.z, along = ax * ux + az * uz, off = Math.abs(ax * uz - az * ux); if (along > 0 && along < r + 3 && off < .9) hitMonster(m, dmg * (m.def.boss ? 1.5 : 1), 'bolt', 0, 0, null); } fxBolt(top, [b.x + ux * (r + 3), best.y + best.hitH, b.z + uz * (r + 3)], .35, col, .22); sfx('charge', b.x, b.z, .4, 1); }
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
