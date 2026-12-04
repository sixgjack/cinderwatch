
// Round 18: progress that lasts between runs (META, saved on this device).
//  - Materials are kept between runs, so players farm them (刷素材) on any floor.
//  - 工坊 Workshop: three small upgrades per tower kind (power, reach and one of its own, e.g. the
//    guard post's footmen get forged blades), paid with materials.
//  - 山神祈願 Lucky draw: 祈願符 (charms) draw new towers, stars for towers already owned, artifacts,
//    materials or embers. Charms come from bosses, every 20 right answers, achievements and a daily gift.
//  - Artifacts: the castle equips up to three, and their buffs last the whole battle.
//  - The beacon's attack element: fire (burns), ice (slows), thunder (chains) or light (pierces).
const META = (() => {
  const KEY = 'cinderwatch.meta.v1';
  const D = { mats: { ore: 0, crystal: 0, core: 0 }, charms: 3, owned: ['archer', 'bombard', 'spire', 'guard', 'frost', 'ballista'], stars: {}, perks: {}, arts: [], equip: [], elem: 'fire', elems: ['fire'], day: '', streak: 0, draws: 0, pity: 0 };
  try { const j = JSON.parse(localStorage.getItem(KEY) || 'null'); if (j) for (const k in D) if (j[k] !== undefined) D[k] = j[k]; } catch (e) {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(D)); } catch (e) {} };
  return { D, save };
})();
const metaSave = () => META.save();
G.mats = META.D.mats;

// ---- Daily gift ----
function dailyGift() {
  const D = META.D, today = new Date().toISOString().slice(0, 10); if (D.day === today) return 0;
  const y = new Date(Date.now() - 864e5).toISOString().slice(0, 10); D.streak = D.day === y ? Math.min(7, D.streak + 1) : 1; D.day = today;
  const n = 1 + (D.streak >= 3 ? 1 : 0) + (D.streak >= 7 ? 1 : 0); D.charms += n; metaSave(); return n;
}
const giveCharm = (n, why) => { META.D.charms += n; metaSave(); if (G.gain && QZ.on) G.gain.charms += n; if (why && G.B) UI.floatText(G.B.beacon.x, G.B.beacon.y + 4, G.B.beacon.z, '+' + n + QZ.L(' 祈願符', ' charm'), '#ffb8e0', 0, 1); };

// ---- Workshop perks ----
// Each tower kind: [power, reach, own]. own = [zh, en, apply(def, lv)] edits a copy of the base stats.
const PERK_MAX = 5, PERK_COST = [{ ore: 1 }, { ore: 2 }, { ore: 2, crystal: 1 }, { ore: 3, crystal: 2 }, { crystal: 3, core: 1 }];
const BASE_T = {};
const mulA = (a, f) => a.map(v => v * f), addA = (a, d, int) => a.map(v => (int ? Math.round(v + d) : +(v + d).toFixed(3)));
const PERK_OWN = {
  archer: ['連珠箭', 'Quick nock', '攻速 +4%／級', '+4% attack speed a level', (d, l) => { d.rate = mulA(d.rate, 1 - .04 * l); }],
  guard: ['鍛劍', 'Forged blades', '步兵生命及傷害 +8%／級', 'Footmen +8% health and damage a level', (d, l) => { d.hp = mulA(d.hp, 1 + .08 * l).map(Math.round); d.dmg = mulA(d.dmg, 1 + .08 * l); }],
  bombard: ['火藥', 'Black powder', '爆炸範圍 +0.12／級', '+0.12 blast radius a level', (d, l) => { d.splash = addA(d.splash, .12 * l); }],
  spire: ['導雷', 'Conductor', '連鎖 +1（第 2、4 級）', '+1 chain at levels 2 and 4', (d, l) => { d.jumps = addA(d.jumps, Math.floor(l / 2), true); }],
  frost: ['玄冰', 'Deep ice', '減速 +3%／級', '+3% slow a level', (d, l) => { d.slow = addA(d.slow, .03 * l); }],
  ballista: ['破甲', 'Piercer', '貫穿 +1／級', '+1 pierce a level', (d, l) => { d.pierce = addA(d.pierce, l, true); }],
  altar: ['烈焰', 'Wildfire', '攻速 +5%／級', '+5% attack speed a level', (d, l) => { d.rate = mulA(d.rate, 1 - .05 * l); }],
  banner: ['軍威', 'Rally', '光環 +2%／級', '+2% aura a level', (d, l) => { d.aura = addA(d.aura, .02 * l); }],
  marksman: ['鷹眼', 'Hawkeye', '攻速 +4%／級', '+4% attack speed a level', (d, l) => { d.rate = mulA(d.rate, 1 - .04 * l); }],
  bell: ['洪鐘', 'Great bell', '暈眩 +0.08 秒／級', '+0.08 s stun a level', (d, l) => { d.stun = addA(d.stun, .08 * l); }],
  cauldron: ['劇毒', 'Venom', '毒池 +0.1／級', '+0.1 pool size a level', (d, l) => { d.pool = addA(d.pool, .1 * l); }],
  prism: ['聚光', 'Focus', '升溫 +0.3／級', '+0.3 ramp a level', (d, l) => { d.ramp = addA(d.ramp, .3 * l); }],
  gale: ['颶風', 'Hurricane', '吹退 +0.25／級', '+0.25 push a level', (d, l) => { d.push = addA(d.push, .25 * l); }],
  repeater: ['連弩', 'Rapid fire', '攻速 +3%／級', '+3% attack speed a level', (d, l) => { d.rate = mulA(d.rate, 1 - .03 * l); }],
  glaive: ['迴旋', 'Spin', '攻速 +4%／級', '+4% attack speed a level', (d, l) => { d.rate = mulA(d.rate, 1 - .04 * l); }],
  sapper: ['雷管', 'Detonator', '地雷 +1（第 3、5 級）', '+1 mine at levels 3 and 5', (d, l) => { d.mines = addA(d.mines, l >= 5 ? 2 : l >= 3 ? 1 : 0, true); }],
  meteor: ['星落', 'Starfall', '隕石範圍 +0.15／級', '+0.15 meteor radius a level', (d, l) => { d.radius = addA(d.radius, .15 * l); }],
  alchemy: ['點金', 'Gilding', '金幣 +8%／級', '+8% gold a level', (d, l) => { d.gold = mulA(d.gold, 1 + .08 * l).map(Math.round); }],
};
const perkLv = (k, i) => ((META.D.perks[k] || [])[i] || 0);
function perkSnapshot() { for (const k of ALL_KINDS) { const d = TOWER[k], b = BASE_T[k] = {}; for (const s in d) if (Array.isArray(d[s]) && typeof d[s][0] === 'number') b[s] = d[s].slice(); } }
function applyPerks() {
  for (const k of ALL_KINDS) {
    const d = TOWER[k], b = BASE_T[k]; if (!b) continue;
    for (const s in b) d[s] = b[s].slice();
    const own = PERK_OWN[k], l = perkLv(k, 2); if (own && l) own[4](d, l);
  }
}
function buyPerk(k, i) {
  const l = perkLv(k, i); if (l >= PERK_MAX || !META.D.owned.includes(k)) return false;
  const c = PERK_COST[l]; if (!matOK(c)) return false;
  matPay(c); (META.D.perks[k] = META.D.perks[k] || [0, 0, 0])[i] = l + 1; metaSave(); applyPerks(); recalcMods(); ACH.add('perk'); WARDEN.add(XP.perk); return true;
}

// ---- Artifacts ----
const ARTS = {
  heart: ['R', 'flame', '烽火之心', 'Beacon heart', '烽火生命 +3', '+3 beacon lives'],
  drum: ['R', 'banner', '戰鼓', 'War drum', '所有塔攻速 +6%', 'All towers +6% attack speed'],
  toad: ['R', 'coin', '金蟾', 'Golden toad', '擊殺金幣 +12%', '+12% gold from kills'],
  jade: ['R', 'frost', '寒玉', 'Cold jade', '減速效果 +15%', 'Slows are 15% stronger'],
  feather: ['SR', 'altar', '火羽', 'Fire feather', '火系塔傷害 +12%', 'Fire towers +12% damage'],
  thunder: ['SR', 'spire', '雷符', 'Thunder seal', '電系塔傷害 +12%', 'Shock towers +12% damage'],
  eye: ['SR', 'marksman', '鷹眼石', 'Hawk stone', '所有塔射程 +6%', 'All towers +6% range'],
  book: ['SR', 'star', '智慧之書', 'Book of wisdom', '答對的金幣獎勵 +30%', '+30% gold for right answers'],
  shield: ['SSR', 'helm', '護城盾', 'Wall shield', '每波擋下第一隻衝到烽火的怪物', 'Blocks the first monster to reach the beacon each wave'],
  astro: ['SSR', 'meteor', '星盤', 'Star dial', '絕技冷卻 -20%', 'Ultimates recharge 20% faster'],
};
const artOn = id => META.D.equip.includes(id);
function equipArt(id) {
  const E = META.D.equip, i = E.indexOf(id);
  if (i >= 0) E.splice(i, 1); else if (META.D.arts.includes(id) && E.length < 3) E.push(id); else return false;
  metaSave(); return true;
}
// Folded into MOD by recalcMods (63-mods.js), together with workshop power/reach and tower stars.
function metaMods(M) {
  for (const k of ALL_KINDS) { M.kdmg[k] = (M.kdmg[k] || 1) * (1 + .05 * perkLv(k, 0)) * (1 + .03 * (META.D.stars[k] || 0)); M.krange[k] = (M.krange[k] || 1) * (1 + .03 * perkLv(k, 1)); }
  if (artOn('drum')) M.rate /= 1.06; if (artOn('toad')) M.gold *= 1.12; if (artOn('eye')) M.range *= 1.06;
  for (const k of ALL_KINDS) { if (artOn('feather') && ELEM[k] === 'fire') M.kdmg[k] *= 1.12; if (artOn('thunder') && ELEM[k] === 'shock') M.kdmg[k] *= 1.12; }
}

// ---- Lucky draw ----
// Banner → standard: the war banner left the draw (it stands on the map as a 戰旗台 now, 89-machines.js).
const DRAW_T = { R: ['altar', 'cauldron', 'gale', 'bell', 'sapper', 'repeater'], SR: ['marksman', 'prism', 'glaive'], SSR: ['meteor', 'alchemy'] };
const RAR_COL = { N: '#c8c0b0', R: '#7fc8ff', SR: '#d890ff', SSR: '#ffd75a' };
function drawOnce() {
  const D = META.D; if (D.charms < 1) return null;
  D.charms--; D.draws++; D.pity++;
  let r = Math.random(), out;
  const pickT = tier => { const list = DRAW_T[tier]; return list[Math.floor(Math.random() * list.length)]; };
  const pity = D.pity >= 10;
  if (pity || r < .04) out = { type: 'tower', rar: r < .015 && !pity ? 'SSR' : (pity && Math.random() < .25 ? 'SSR' : 'SR') };
  else if (r < .08) out = { type: 'art', rar: 'SR' };
  else if (r < .1) out = { type: 'art', rar: 'SSR' };
  else if (r < .32) out = { type: 'tower', rar: 'R' };
  else if (r < .45) out = { type: 'art', rar: 'R' };
  else if (r < .82) out = { type: 'mat', rar: 'N' };
  else out = { type: 'ember', rar: 'N' };
  if (out.rar === 'SR' || out.rar === 'SSR') D.pity = 0;
  if (out.type === 'tower') {
    if (out.rar === 'SR' && out.type === 'tower' && Math.random() < .3) out.rar = 'SR';
    const k = pickT(out.rar); out.kind = k;
    if (!D.owned.includes(k)) { D.owned.push(k); out.isNew = true; }
    else if ((D.stars[k] || 0) < 5) { D.stars[k] = (D.stars[k] || 0) + 1; out.star = D.stars[k]; }
    else { D.mats.crystal++; out.extra = 'crystal'; }
  } else if (out.type === 'art') {
    const ids = Object.keys(ARTS).filter(a => ARTS[a][0] === out.rar), a = ids[Math.floor(Math.random() * ids.length)]; out.art = a;
    if (!D.arts.includes(a)) { D.arts.push(a); out.isNew = true; } else { D.mats.ore += 2; out.extra = 'ore'; }
  } else if (out.type === 'mat') {
    const x = Math.random(); out.mat = x < .6 ? 'ore' : x < .9 ? 'crystal' : 'core'; out.n = out.mat === 'ore' ? 2 : 1; D.mats[out.mat] += out.n;
  } else { out.n = 30; BEACON.give(30); }
  metaSave(); ACH.add('draw'); return out;
}

// ---- Beacon element ----
const BELEM = {
  fire: ['烈焰', 'Fire', '火箭令怪物燃燒', 'Bolts set monsters on fire', 0, [2.8, 1.2, .3], 0xff8a3a],
  ice: ['寒冰', 'Ice', '冰矢令怪物大幅減速', 'Shards slow monsters hard', 30, [1, 1.9, 2.8], 0x8fd0ff],
  thunder: ['雷霆', 'Thunder', '雷擊連鎖三隻怪物', 'Lightning chains to three monsters', 40, [1.2, 1.4, 2.8], 0xa0a8ff],
  light: ['聖光', 'Light', '光束貫穿一列，對首領傷害 +50%', 'A beam pierces a line; +50% against bosses', 60, [2.8, 2.5, 1.2], 0xfff0c0],
};
function unlockElem(e) { const D = META.D, c = BELEM[e][4]; if (D.elems.includes(e) || BEACON.ember() < c) return false; BEACON.give(-c); D.elems.push(e); D.elem = e; metaSave(); return true; }
function setElem(e) { if (!META.D.elems.includes(e)) return false; META.D.elem = e; metaSave(); return true; }

// Banner → standard: a save that owned the banner tower loses it and gets a one-time refund: 5 charms, 1 more per
// star, and the materials spent on its workshop perks. The quick bar is fixed in 74-quiz.js; the notice is in 89-machines.js.
(() => {
  const D = META.D, i = D.owned.indexOf('banner'); if (i < 0) return;
  const ch = 5 + (D.stars.banner || 0), back = { ore: 0, crystal: 0, core: 0 };
  for (const l of D.perks.banner || []) for (let k = 0; k < l; k++) for (const m in PERK_COST[k]) back[m] += PERK_COST[k][m];
  D.owned.splice(i, 1); delete D.stars.banner; delete D.perks.banner; D.charms += ch; for (const m in back) D.mats[m] += back[m]; metaSave();
  setTimeout(() => stationNotice(ch, back), 2500);
})();
perkSnapshot(); applyPerks();
