
// Run modifiers: land effects, omens, boons, elite monsters and status effects.
// Everything multiplies into MOD, which towers, monsters and the economy read.
const MOD = {};
function modBase() { return { krange: {}, dmg: 1, rate: 1, range: 1, gold: 1, mSpd: 1, mHp: 1, cost: 1, crit: 0, burn: 0, frost: 0, sunder: 0, jumps: 0, manHp: 1, elite: 1, twin: 0, pierce: 0, zap: 0, skin: 0, kdmg: { archer: 1, bombard: 1, spire: 1, guard: 1 } }; }
Object.assign(MOD, modBase());

const pc = v => Math.round(v) + '%';
const RARITY = [
  { key: 'c', zh: '普通', en: 'Common', col: '#c9c2b0' },
  { key: 'r', zh: '稀有', en: 'Rare', col: '#6fb0ff' },
  { key: 'e', zh: '史詩', en: 'Epic', col: '#c58cff' },
  { key: 'l', zh: '傳說', en: 'Legendary', col: '#ffb347' },
];
// v: value per rarity. `once` boons act when taken; the rest last until the beacon goes out.
const BOONS = [
  { id: 'steel', zh: '精鋼箭鏃', en: 'Keen Steel', v: [8, 15, 25, 40], dz: v => '所有塔傷害 +' + pc(v), de: v => 'All towers deal +' + pc(v) + ' damage', ap: (M, v) => { M.dmg *= 1 + v / 100; } },
  { id: 'haste', zh: '疾風令', en: 'Quick Hands', v: [8, 14, 22, 35], dz: v => '所有塔攻擊速度 +' + pc(v), de: v => 'All towers attack ' + pc(v) + ' faster', ap: (M, v) => { M.rate /= 1 + v / 100; } },
  { id: 'eye', zh: '鷹眼', en: 'Eagle Eye', v: [6, 10, 15, 22], dz: v => '所有塔射程 +' + pc(v), de: v => 'All towers reach +' + pc(v) + ' further', ap: (M, v) => { M.range *= 1 + v / 100; } },
  { id: 'crit', zh: '致命一擊', en: 'Lucky Strike', v: [6, 10, 15, 22], dz: v => pc(v) + ' 機會造成雙倍傷害', de: v => pc(v) + ' chance to deal double damage', ap: (M, v) => { M.crit = 1 - (1 - M.crit) * (1 - v / 100); } },
  { id: 'pitch', zh: '火油箭', en: 'Pitch Arrows', v: [3, 5, 8, 12], dz: v => '中箭的怪物燃燒 3 秒，每秒 ' + v + ' 傷害', de: v => 'Arrows set monsters burning: ' + v + ' damage a second for 3 s', ap: (M, v) => { M.burn += v; } },
  { id: 'frost', zh: '寒霜彈', en: 'Frost Shells', v: [25, 32, 40, 50], dz: v => '臼炮爆炸令怪物減速 ' + pc(v) + '（2 秒）', de: v => 'Bombard blasts slow monsters by ' + pc(v) + ' for 2 s', ap: (M, v) => { M.frost = Math.max(M.frost, v / 100); } },
  { id: 'sunder', zh: '破甲', en: 'Sunder', v: [10, 15, 22, 30], dz: v => '被擊中的怪物 3 秒內多受 ' + pc(v) + ' 傷害', de: v => 'Monsters you hit take +' + pc(v) + ' damage for 3 s', ap: (M, v) => { M.sunder = Math.min(.6, M.sunder + v / 100); } },
  { id: 'spoils', zh: '戰利品', en: 'Spoils', v: [10, 20, 30, 45], dz: v => '擊殺金幣 +' + pc(v), de: v => '+' + pc(v) + ' gold from kills', ap: (M, v) => { M.gold *= 1 + v / 100; } },
  { id: 'mason', zh: '工匠折扣', en: "Mason's Discount", v: [8, 12, 18, 25], dz: v => '建造及升級便宜 ' + pc(v), de: v => 'Building and upgrading cost ' + pc(v) + ' less', ap: (M, v) => { M.cost = Math.max(.5, M.cost * (1 - v / 100)); } },
  { id: 'mire', zh: '泥濘之路', en: 'Mired Road', v: [5, 8, 12, 16], dz: v => '怪物移動慢 ' + pc(v), de: v => 'Monsters move ' + pc(v) + ' slower', ap: (M, v) => { M.mSpd *= 1 - v / 100; } },
  { id: 'vets', zh: '精兵', en: 'Veteran Guards', v: [20, 35, 50, 75], dz: v => '守衛生命及傷害 +' + pc(v), de: v => 'Footmen get +' + pc(v) + ' health and damage', ap: (M, v) => { M.manHp *= 1 + v / 100; M.kdmg.guard *= 1 + v / 100; } },
  { id: 'arc', zh: '連鎖雷', en: 'Arc Mastery', v: [1, 1, 2, 3], dz: v => '風暴尖塔多跳 ' + v + ' 個目標，傷害 +10%', de: v => 'Storm spires chain to ' + v + ' more target' + (v > 1 ? 's' : '') + ', +10% damage', ap: (M, v) => { M.jumps += v; M.kdmg.spire *= 1.1; } },
  { id: 'beacon', zh: '烽火加固', en: 'Stout Beacon', v: [2, 3, 5, 8], once: true, dz: v => '烽火生命及上限 +' + v + '（直至今局結束）', de: v => 'The beacon gains ' + v + ' lives and max lives for this run', take: v => { G.lives += v; G.maxLives = Math.max(G.maxLives, G.lives); } },
  // Four boons that show on the battlefield: a second arrow, arrows that fly on, lightning arcs and stone shields.
  { id: 'twin', zh: '分矢', en: 'Twin Fletch', v: [15, 25, 35, 50], dz: v => '弓箭塔及連弩每射一箭，有 ' + pc(v) + ' 機會多射一箭（60% 傷害）', de: v => 'Archers and repeaters have a ' + pc(v) + ' chance to loose a second arrow (60% damage)', ap: (M, v) => { M.twin = 1 - (1 - M.twin) * (1 - v / 100); } },
  { id: 'pierce', zh: '透甲矢', en: 'Through-Shot', v: [1, 1, 2, 3], dz: v => '箭矢射穿目標，再飛向後面 ' + v + ' 隻怪物（70% 傷害）', de: v => 'Arrows and bolts fly on through ' + v + ' more monster' + (v > 1 ? 's' : '') + ' (70% damage)', ap: (M, v) => { M.pierce += v; } },
  { id: 'zap', zh: '引雷', en: 'Static Charge', v: [10, 15, 20, 25], dz: v => '塔每次命中有 ' + pc(v) + ' 機會引出閃電，跳到附近一隻怪物（50% 傷害）', de: v => 'Tower hits have a ' + pc(v) + ' chance to arc lightning to a nearby monster (50% damage)', ap: (M, v) => { M.zap = 1 - (1 - M.zap) * (1 - v / 100); } },
  { id: 'skin', zh: '石膚', en: 'Stoneskin', v: [10, 18, 28, 40], dz: v => '每波開始，每座塔披上石盾，吸收相當於 ' + pc(v) + ' 生命的傷害', de: v => 'Every wave each tower gets a stone shield that soaks ' + pc(v) + ' of its health in damage', ap: (M, v) => { M.skin += v / 100; } },
  { id: 'chest', zh: '軍餉', en: 'War Chest', v: [60, 110, 180, 280], once: true, dz: v => '即時獲得 ' + v + ' 金幣', de: v => 'Gain ' + v + ' gold now', take: v => { G.gold += v; } },
];
const BOON_BY = Object.fromEntries(BOONS.map(b => [b.id, b]));

// Each land always has its own effect.
const LAND = {
  ashen: { zh: '順風', en: 'Tailwind', dz: '所有塔射程 +5%', de: 'Tower range +5%', ap: M => { M.range *= 1.05; } },
  frost: { zh: '嚴寒', en: 'Deep Cold', dz: '塔裝填慢 12%，怪物移動慢 10%', de: 'Towers reload 12% slower; monsters move 10% slower', ap: M => { M.rate *= 1.12; M.mSpd *= .9; } },
  fen: { zh: '沼氣', en: 'Bog Gas', dz: '怪物移動慢 8%，擊殺金幣 +10%', de: 'Monsters move 8% slower; +10% gold from kills', ap: M => { M.mSpd *= .92; M.gold *= 1.1; } },
  ember: { zh: '熱浪', en: 'Heat Haze', dz: '所有塔傷害 +15%，但裝填慢 10%', de: 'Towers deal 15% more damage but reload 10% slower', ap: M => { M.dmg *= 1.15; M.rate *= 1.1; } },
  dunes: { zh: '沙塵', en: 'Blowing Sand', dz: '所有塔射程 -8%，擊殺金幣 +15%', de: 'Tower range -8%; +15% gold from kills', ap: M => { M.range *= .92; M.gold *= 1.15; } },
  crystal: { zh: '共鳴', en: 'Resonance', dz: '風暴尖塔傷害 +30%，射程 +5%', de: 'Storm spires deal 30% more damage; range +5%', ap: M => { M.kdmg.spire *= 1.3; M.range *= 1.05; } },
  storm: { zh: '雷暴', en: 'Thunderstorm', dz: '閃電不時劈中路上的怪物；弓箭塔射程 -6%', de: 'Lightning now and then strikes monsters on the road; archer range -6%', ap: M => { M.archerRange = .94; } },
  verdant: { zh: '繁茂', en: 'Overgrowth', dz: '守衛生命 +25%，怪物生命 +8%', de: 'Footmen +25% health; monsters +8% health', ap: M => { M.manHp *= 1.25; M.mHp *= 1.08; } },
};
// Two omens are drawn for every battlefield. Omens in the same group never come together.
const OMENS = [
  { id: 'bloodmoon', g: 'hp', zh: '血月', en: 'Blood Moon', dz: '怪物生命 +15%，擊殺金幣 +20%', de: 'Monsters +15% health; +20% gold from kills', ap: M => { M.mHp *= 1.15; M.gold *= 1.2; } },
  { id: 'tailwind', g: 'range', zh: '強風', en: 'Strong Wind', dz: '所有塔射程 +8%', de: 'Tower range +8%', ap: M => { M.range *= 1.08; } },
  { id: 'fog', g: 'range', zh: '濃霧', en: 'Thick Fog', dz: '所有塔射程 -8%', de: 'Tower range -8%', ap: M => { M.range *= .92; } },
  { id: 'harvest', g: 'gold', zh: '豐收', en: 'Good Harvest', dz: '擊殺金幣 +15%', de: '+15% gold from kills', ap: M => { M.gold *= 1.15; } },
  { id: 'swift', g: 'spd', zh: '疾行之夜', en: 'Swift Night', dz: '怪物移動快 10%', de: 'Monsters move 10% faster', ap: M => { M.mSpd *= 1.1; } },
  { id: 'smiths', g: 'cost', zh: '鐵匠集市', en: "Smiths' Fair", dz: '建造及升級便宜 10%', de: 'Building and upgrading cost 10% less', ap: M => { M.cost *= .9; } },
  { id: 'elites', g: 'elite', zh: '精英潮', en: 'Elite Tide', dz: '精英怪物多一倍，擊殺金幣 +10%', de: 'Twice as many elite monsters; +10% gold from kills', ap: M => { M.elite *= 2; M.gold *= 1.1; } },
  { id: 'weary', g: 'rate', zh: '疲憊', en: 'Weary Crews', dz: '塔裝填慢 10%', de: 'Towers reload 10% slower', ap: M => { M.rate *= 1.1; } },
  { id: 'whet', g: 'dmg', zh: '磨刀石', en: 'Whetstones', dz: '所有塔傷害 +10%', de: 'Towers deal 10% more damage', ap: M => { M.dmg *= 1.1; } },
  { id: 'cinders', g: 'burn', zh: '餘燼', en: 'Live Cinders', dz: '箭矢點燃怪物：每秒 3 傷害（3 秒）', de: 'Arrows set monsters burning: 3 damage a second for 3 s', ap: M => { M.burn += 3; } },
];
const OMEN_BY = Object.fromEntries(OMENS.map(o => [o.id, o]));

const ELITE = {
  shield: { name: 'Shielded', tip: 'A ward soaks up the first hits.', col: [.45, .8, 1.7], hex: '#7fc4ff' },
  swift: { name: 'Swift', tip: 'Moves much faster than its kind.', col: [1.7, 1.4, .35], hex: '#ffd34a' },
  regen: { name: 'Regenerating', tip: 'Heals fast when nothing hits it.', col: [.45, 1.7, .55], hex: '#7fe08a' },
  warded: { name: 'Warded', tip: 'Cannot be slowed or set alight.', col: [1.3, .55, 1.7], hex: '#d08cff' },
  vengeful: { name: 'Vengeful', tip: 'Stuns nearby towers as it dies.', col: [1.8, .45, .35], hex: '#ff6a50' },
  // From floor 4 (G.level >= 3) only; ground monsters only (see eliteOk).
  blink: { name: 'Blinking', tip: 'A rune lights the road ahead, then it jumps there.', col: [.75, .5, 2.3], hex: '#9a7cff', deep: true },
  split: { name: 'Splitting', tip: 'Splits into two smaller copies when it dies.', col: [1.9, .75, 1.1], hex: '#ff8fb0', deep: true },
};
// Chinese names and tips for the two newer traits (merged into the quiz's name table in 74-quiz.js).
const EZH3 = { blink: ['閃現', '路上先亮起符文，一秒後牠就跳到那裡。'], split: ['分裂', '死後分裂成兩隻較小的分身。'] };
const ELITE_KEYS = Object.keys(ELITE);

const RUN = { boons: [], omens: [], land: null, draftDue: null, drafts: 0, stormT: 6, bst: null };
// Boon tallies for this run (read by tests and by nobody else): shots, hits and damage per boon.
const boonStatsReset = () => { RUN.bst = { twin: 0, twinDmg: 0, pierce: 0, pierceDmg: 0, zap: 0, zapDmg: 0, skin: 0, husk: 0 }; };
boonStatsReset();
function recalcMods() {
  Object.assign(MOD, modBase()); MOD.archerRange = 1;
  const land = G.B && LAND[G.B.bio.key]; if (land) land.ap(MOD);
  for (const id of RUN.omens) OMEN_BY[id].ap(MOD);
  for (const b of RUN.boons) { const d = BOON_BY[b.id]; if (d && !d.once) d.ap(MOD, d.v[b.r]); }
  metaMods(MOD);
}
function runNewBoard() {
  RUN.land = G.B.bio.key; RUN.draftDue = null; RUN.stormT = rr(6, 10);
  landsNewBoard(); realmsNewBoard();
  const pool = OMENS.slice(), out = [], omenN = OPENDAY.on ? 0 : G.level < 2 ? 1 : 2; // Open Day: no omens
  while (out.length < omenN && pool.length) { const i = Math.floor(Math.random() * pool.length), o = pool.splice(i, 1)[0]; if (out.some(x => OMEN_BY[x].g === o.g)) continue; out.push(o.id); }
  RUN.omens = out; recalcMods();
  if (typeof QZ !== 'undefined') QZ.landToast();
}
function runReset() { boonStatsReset(); RUN.endless = false; gainReset(); RUN.boons.length = 0; RUN.drafts = 0; G.maxLives = 20 + BEACON.lives() + (artOn('heart') ? 3 : 0); matsReset(); applyPerks(); recalcMods(); }
function takeBoon(id, r) {
  const d = BOON_BY[id]; if (!d) return;
  if (d.once) d.take(d.v[r]);
  RUN.boons.push({ id, r }); RUN.drafts++; recalcMods(); fxBoon(r);
  sfx('buildDone', CAM.x, CAM.z, .9); UI.goldShown = Math.min(UI.goldShown, G.gold);
}
// Three distinct boons, each with its own rarity roll. `w` = rarity weights.
function rollBoons(n, w) {
  const ids = BOONS.map(b => b.id), out = [];
  while (out.length < n && ids.length) {
    const id = ids.splice(Math.floor(Math.random() * ids.length), 1)[0];
    let x = Math.random() * w.reduce((a, b) => a + b, 0), r = 0; while (r < 3 && x >= w[r]) { x -= w[r]; r++; }
    out.push({ id, r });
  }
  return out;
}
function draftWeights(ok, d, boss) {
  if (!ok) return [85, 15, 0, 0];
  const w = d >= 3 ? [25, 35, 28, 12] : d === 2 ? [40, 34, 20, 6] : [55, 30, 12, 3];
  if (boss) { w[2] *= 1.5; w[3] *= 1.6; }
  return w;
}
function tcost(kind, lvl) { return Math.round(TOWER[kind].cost[lvl] * MOD.cost); }
function cdMul(t) { return MOD.rate * wxRate() * (t && t.wetU > G.t ? 1.3 : 1) * (t && t.lampU > G.t ? .9 : 1) * (t && runeOf(t) === 'haste' ? .87 : 1) * (t && t.surgeT > 0 ? .5 : 1) * (t && t.hexT > 0 ? 1 + t.hexF : 1) / (1 + (t && t.aura || 0)); }
// War banners: every other tower within a banner's range gets its aura (strongest one counts).
function updateAuras() {
  for (const t of G.towers) t.aura = 0;
  for (const b of G.towers) { if (b.kind !== 'banner' || !b.alive || b.state !== 'active' || b.down > 0) continue; const r = b.range, a = b.def.aura[b.lvl]; for (const t of G.towers) if (t !== b && t.kind !== 'banner' && t.alive && dist2(t.x, t.z, b.x, b.z) < r * r) t.aura = Math.max(t.aura, a); }
}
function towerRange(kind, lvl) { return TOWER[kind].range[lvl] * (MOD.krange[kind] || 1) * MOD.range * wxRange() * (kind === 'archer' ? MOD.archerRange || 1 : 1); }

// Elite monsters: from wave 4, a growing share of ordinary monsters carry one affix.
function rollElite(m, o) {
  if (m.def.boss || m.type === 'slimelet' || m.type === 'scarab' || o.noElite) return;
  const w = waveNumber(); if (w < 4) return;
  const p = Math.min(.3, .04 + .02 * (w - 4)) * MOD.elite; if (rnd() >= p) return;
  const pool = ELITE_KEYS.filter(k => eliteOk(m, k)); makeElite(m, pool[Math.floor(rnd() * pool.length)]);
}
// Blinking and Splitting wait for floor 4, and only walk the road (a flyer cannot blink along it, and
// split copies of a flyer would appear back at the cave). Splitters that already split are left out.
function eliteOk(m, k) {
  if (!ELITE[k].deep) return true;
  if (G.level < 3 || m.fly || m.def.ghost || m.def.burrow) return false;
  return k !== 'split' || !(m.def.split || m.def.summon || m.def.thief || m.def.flee);
}
function makeElite(m, k) {
  m.elite = k; m.hp *= 1.6; m.maxHp *= 1.6; m.scale *= 1.12;
  if (k === 'shield') m.sh = m.maxSh = m.maxHp * .45;
  if (k === 'swift') m.spdMul *= 1.45;
  if (k === 'blink') { m.bkN = 0; m.bkT = rr(2.5, 4); }
  if (m.vis) UI.sawElite(k);
}
// Damage modifiers on a hit, before armour. Returns the new damage.
function modHit(m, dmg, kind, tower) {
  if (tower) {
    dmg *= MOD.dmg * (MOD.kdmg[tower.kind] || 1) * (1 + (tower.aura || 0)) * wxMul(tower.kind);
    if (MOD.crit && kind !== 'burn' && rnd() < MOD.crit) { dmg *= 2; fxSparks(m.x, m.y + m.hitH + .2, m.z, 8, 4, 3.2, 2.4, .6, { size: .07, grav: 5 }); fxTimed(2, m.x, m.y + m.hitH + .2, m.z, 1.6, 1.6, 3, 2, .6, .9, .14); }
  }
  if (m.sunT > 0) dmg *= 1 + m.sunF;
  if (GUARDS.length) dmg *= guardMul(m);
  if (m.weakT > 0) dmg *= weakMul(m);
  if (m.litU > G.t) dmg *= 1 + (m.litF || 0);
  if (tower && G.B.bio.split) dmg *= zoneMul(tower);
  if (tower && runeOf(tower) === 'power') dmg *= 1.2;
  if (tower) dmg *= BEACON.aura();
  if (tower && tower.wetU > G.t) { const e = ELEM[tower.kind]; dmg *= e === 'fire' ? .5 : e === 'shock' ? 1.25 : 1; }
  if (tower) dmg *= react(m, dmg, kind, tower);
  return dmg;
}
function afterHit(m, kind, tower) {
  if (!tower || m.dead || m.hp <= 0) return;
  // Green rune: a slow this tower has just put on lasts 40% longer (once per slow).
  if (runeOf(tower) === 'venom' && m.slowT > 0 && !(m.venomU > G.t)) { m.slowT *= 1.4; m.venomU = G.t + m.slowT; }
  if (MOD.sunder && kind !== 'burn') { m.sunT = 3; m.sunF = MOD.sunder; }
  if (MOD.burn && kind === 'arrow' && m.elite !== 'warded') { m.burnT = 3; m.burnD = Math.max(m.burnD || 0, MOD.burn * (1 + .22 * G.level)); m.burnBy = tower; }
}
function absorbShield(m, dmg) {
  if (!(m.sh > 0)) return dmg;
  const a = Math.min(m.sh, dmg); m.sh -= a;
  if (rnd() < .5) fxTimed(2, m.x, m.y + m.hitH + .1, m.z, 1.3 * m.scale, 1.3 * m.scale, .5, .9, 1.8, .7, .12);
  if (m.sh <= 0) { fxSparks(m.x, m.y + m.hitH, m.z, 12, 4, .6, 1.2, 2.4, { size: .06, grav: 4 }); sfx('clash', m.x, m.z, .6, 1); }
  return dmg - a;
}
// Per-frame status upkeep for one monster (burning, sunder, elite regeneration).
// Thunder bell stun (ground only; bosses shrug most of it off) and plague-cauldron poison, which
// stacks up to three times and refreshes on every new dose.
function stunMonster(m, t) { if (m.elite === 'warded' || m.fly) return; if (m.def.boss) t *= .3; m.stunT = Math.max(m.stunT || 0, t); }
function poisonMonster(m, dps, by) { m.poisonN = Math.min(3, (m.poisonN || 0) + 1); m.poisonD = Math.max(m.poisonD || 0, dps); m.poisonT = runeOf(by) === 'venom' ? 5.6 : 4; m.poisonBy = by; }
function tickStatus(m, dt) {
  if (m.poisonT > 0) { m.poisonT -= dt; hitMonster(m, m.poisonD * m.poisonN * dt, 'poison', 0, 0, m.poisonBy && m.poisonBy.alive ? m.poisonBy : null); if (m.poisonT <= 0) { m.poisonN = 0; m.poisonD = 0; } }
  if (m.sunT > 0) m.sunT -= dt;
  if (m.frostT > 0) m.frostT -= dt;
  if (m.burnT > 0) {
    m.burnT -= dt;
    if (rnd() < dt * 16) fxPart(m.x + rr(-.2, .2) * m.scale, m.y + m.hitH + rr(-.1, .4), m.z + rr(-.2, .2) * m.scale, rr(-.2, .2), rr(.6, 1.4), rr(-.2, .2), rr(.3, .6), rr(.05, .08), 2.8, 1.1, .25, { drag: 1, rise: .5 });
    hitMonster(m, m.burnD * dt, 'burn', 0, 0, m.burnBy && m.burnBy.alive ? m.burnBy : null);
    if (m.burnT <= 0) m.burnD = 0;
  }
  if (m.elite === 'regen' && m.hp > 0 && m.hp < m.maxHp && G.t - m.hitAt > 1.5) m.hp = Math.min(m.maxHp, m.hp + m.maxHp * .04 * dt);
}
function eliteDeath(m) {
  if (m.elite) fxEliteDeath(m);
  if (m.elite === 'split') splitElite(m);
  if (m.elite !== 'vengeful') return;
  fxTimed(4, m.x, m.y + .08, m.z, 7, 7, 1.8, .5, .3, .8, .5, { ground: true }); sfx('roar', m.x, m.z, .6, .2);
  for (const t of G.towers) if (t.alive && t.state === 'active' && dist2(t.x, t.z, m.x, m.z) < 3.5 * 3.5) t.stun = Math.max(t.stun || 0, 1.6);
}
function drawElite(m) {
  if (!m.elite || m.dead) return;
  const c = ELITE[m.elite].col, sc = m.scale, a = .26 + .1 * Math.sin(G.t * 5 + m.lseed * 7);
  FX.add.push(m.x, m.y + m.hitH * .9, m.z, 1.9 * sc, 2.2 * sc, 0, 0, c[0], c[1], c[2], a, 2, 0, 0, 0);
  if (m.sh > 0) FX.add.push(m.x, m.y + m.hitH, m.z, 2.2 * sc, 2.2 * sc, 0, 0, .3, .55, 1.3, .14 + .1 * (m.sh / m.maxSh), 2, 0, 0, 0);
}

// Boss abilities that reach towers: hex (slower reloads), storm (lightning stuns), ward (shields monsters).
function bossAbilities(m, dt) {
  const def = m.def; if (!m.vis || m.dying) return;
  huskCheck(m);
  if (def.hex) {
    m.hxT = (m.hxT === undefined ? def.hex.every * .5 : m.hxT) - dt;
    if (m.hxT <= 0) {
      const h = def.hex, col = h.fx === 'web' ? [1.1, 1.0, 1.2] : h.fx === 'vine' ? [.5, 1.5, .4] : [1.2, .5, 1.6]; m.hxT = h.every; m.cast = 1;
      fxTimed(4, m.x, m.y + .08, m.z, h.r * 2, h.r * 2, col[0], col[1], col[2], .7, .7, { ground: true }); sfx('ignite', m.x, m.z, .8, .1);
      for (const t of G.towers) if (t.alive && t.state === 'active' && dist2(t.x, t.z, m.x, m.z) < h.r * h.r) { t.hexT = h.t; t.hexF = h.f; t.hexC = col; hitTower(t, 18 * G.dmgMul, true); }
    }
  }
  if (def.storm) {
    m.smT = (m.smT === undefined ? def.storm.every * .6 : m.smT) - dt;
    if (m.smT <= 0) {
      const sp = def.storm; m.smT = sp.every; m.cast = 1; sfx('roar', m.x, m.z, .7, .6);
      const near = G.towers.filter(t => t.alive && t.state === 'active' && dist2(t.x, t.z, m.x, m.z) < sp.r * sp.r).sort(() => rnd() - .5).slice(0, sp.n);
      for (const t of near) skyBolt(t.x, t.y + towerTop(t) - .4, t.z, () => { t.stun = Math.max(t.stun || 0, sp.stun); hitTower(t, 45 * G.dmgMul); });
    }
  }
  if (def.ward) {
    m.wdT = (m.wdT === undefined ? def.ward.every * .4 : m.wdT) - dt;
    if (m.wdT <= 0) {
      const w = def.ward; m.wdT = w.every; m.cast = 1;
      fxTimed(4, m.x, m.y + .08, m.z, w.r * 2, w.r * 2, 1.2, .7, 1.9, .8, .7, { ground: true }); sfx('charge', m.x, m.z, .9);
      for (const o of G.mons) if (!o.dead && o.hp > 0 && !o.fly && Math.abs(o.s - m.s) < w.r) { const add = o.maxHp * w.f; o.maxSh = Math.max(o.maxSh || 0, (o.sh || 0) + add); o.sh = Math.min(o.maxSh, (o.sh || 0) + add); }
    }
  }
}
function skyBolt(x, y, z, onHit) {
  const top = [x + rr(-2, 2), y + 16, z + rr(-2, 2)], mid = [lerp(top[0], x, .55) + rr(-.8, .8), lerp(top[1], y, .55), lerp(top[2], z, .55) + rr(-.8, .8)];
  fxBolt(top, mid, .32, [.7, .85, 2], .12); fxBolt(mid, [x, y, z], .3, [.7, .85, 2], .12);
  lightFlash(x, y + 2, z, 0xb8d8ff, 1400, .35, 30); fxSparks(x, y, z, 14, 5, 1.6, 2, 3, { grav: 6, size: .07 });
  FX.shake = Math.min(1.2, FX.shake + .35); sfx('zap', x, z, 1.2, .2);
  if (onHit) onHit();
}
// Tower-side upkeep: hex timers and their glow.
function tickTowerStatus(t, dt) {
  skinTick(t, dt);
  if (t.aura > 0 && rnd() < dt * 2.5) fxPart(t.x + rr(-.6, .6), t.y + rr(1, 2.6), t.z + rr(-.6, .6), 0, rr(.3, .7), 0, rr(.6, 1), rr(.04, .06), 2.2, 1.6, .5, { drag: .6 });
  if (t.hexT > 0) {
    t.hexT -= dt; const c = t.hexC || [1, .5, 1.5];
    FX.add.push(t.x, t.y + 1.6, t.z, 3.6, 4.4, 0, 0, c[0] * .5, c[1] * .5, c[2] * .5, .22 * Math.min(1, t.hexT), 2, 0, 0, 0);
    if (rnd() < dt * 8) fxPart(t.x + rr(-.8, .8), t.y + rr(.4, 3), t.z + rr(-.8, .8), 0, rr(-.4, .3), 0, rr(.5, 1), rr(.04, .07), c[0], c[1], c[2], { drag: .5 });
  }
}
// The Stormcrag land: lightning strikes a random monster now and then.
function landTick(dt) {
  boonArrowFX();
  landsTick(dt); comboTick(dt); realmsTick(dt); extrasTick(dt); worldTick(dt); beaconTick(dt); machinesTick(dt); machinesAI(dt); matsTick(dt);
  envTick(dt); // Environs: fair hazards, road flood, stream/dust/oil (89n-environs.js); after worldTick sets m.roadMul
  if (!G.B || G.phase !== 'play' || G.B.bio.key !== 'storm') return;
  RUN.stormT -= dt; if (RUN.stormT > 0) return; RUN.stormT = rr(5, 9);
  const live = G.mons.filter(m => !m.dead && m.hp > 0 && m.vis && !m.def.boss);
  if (!live.length) { const x = rr(-12, 12), z = rr(-12, 12); skyBolt(x, G.B.heightAt(x, z), z); return; }
  const m = live[Math.floor(rnd() * live.length)];
  skyBolt(m.x, m.y + m.hitH, m.z, () => hitMonster(m, 45 * (1 + .27 * G.level), 'bolt', 0, 0, null));
}

// ---- Splitting elite: two smaller, weaker copies carry on from the same spot ----
// Each copy has a third of the parent's health, is not an elite and pays a quarter of the normal
// bounty, so killing the parent (double gold) and both copies pays no more than ~2.5 normal kills.
function splitElite(m) {
  if (G.mons.length > 86) return;
  const def = m.def, each = m.maxHp / 3;
  fxTimed(5, m.x, m.y + m.hitH, m.z, 2.2, 2.2, 1.9, .75, 1.1, .9, .3); fxRing(m.x, m.y + .05, m.z, 1.4, [1.9, .75, 1.1], .5, .9); sfx('squelch', m.x, m.z, .8, .6);
  for (const sd of [-1, 1]) {
    const q = spawnMonster(m.type, { s: Math.max(.5, m.s - .05), lat: clamp(m.lat + sd * .3, -.95, .95), hpMul: each / (def.hp * MOD.mHp), noElite: true, radMul: .8, pop: 1 });
    q.scale = m.scale / 1.12 * .74; q.splitKid = true; q.bountyF = .25; q.kl = sd * 2.4; q.vis = true;
  }
}

// ---- Crystal Husk: from floor 4, a boss at half health grows a crystal shell worth 25% of its health ----
// Damage goes to the husk first. One right answer on the weak point (B) shatters it at once.
function huskCheck(m) {
  if (m.huskDone || G.level < 3 || m.dying > 0 || m.hp > m.maxHp * .5) return;
  m.huskDone = true; m.hk = m.maxHk = m.maxHp * .25;
  const top = m.def.top * m.scale / m.def.scale;
  sfx('roar', m.x, m.z, 1, .3); sfx('charge', m.x, m.z, 1, .8); FX.shake = Math.min(1.2, FX.shake + .5);
  fxRing(m.x, m.y + .05, m.z, 3.4, [.8, 2.2, 2.8], .8, .9); fxSpiral(m.x, m.y, m.z, 30, 1.6, [.8, 2.2, 2.8], top + 1);
  fxSparks(m.x, m.y + top * .5, m.z, 30, 5, .9, 2.2, 2.8, { size: .08, grav: 3 }); lightFlash(m.x, m.y + top, m.z, 0x9ff0ff, 1200, .5, 20);
  UI.floatText(m.x, m.y + top + 1.6, m.z, QZ.L('晶殼形態！', 'Crystal Husk!'), '#8ff4ff', 0, 1);
  UI.floatText(m.x, m.y + top + .9, m.z, QZ.L('按 B 答題擊碎', 'Answer on B to shatter'), '#cfe8ff', .5, 0);
  UI.banner(QZ.L(QZ.mname(m.type) + '長出晶殼：塔要先打破它，或按 B 答題一擊擊碎', QZ.mname(m.type) + ' grows a crystal husk: break it, or press B and answer to shatter it'), 3, false);
}
function absorbHusk(m, dmg) {
  const a = Math.min(m.hk, dmg); m.hk -= a; RUN.bst.husk += a;
  if (rnd() < .4) fxSparks(m.x + rr(-.5, .5), m.y + m.hitH + rr(0, 1), m.z + rr(-.5, .5), 3, 3, .9, 2.2, 2.8, { size: .05, grav: 5 });
  if (m.hk <= 0) shatterHusk(m, false);
  return dmg - a;
}
function shatterHusk(m, byAnswer) {
  if (!(m.maxHk > 0)) return;
  m.hk = 0; const top = m.def.top * m.scale / m.def.scale, k = byAnswer ? 1.6 : 1;
  for (let i = 0; i < (byAnswer ? 22 : 12); i++) { _tm.compose(_tv.set(m.x + rr(-.8, .8) * m.scale * .4, m.y + rr(.3, top * .8), m.z + rr(-.8, .8) * m.scale * .4), _tq.set(rr(-1, 1), rr(-1, 1), rr(-1, 1), 1).normalize(), _ts.setScalar(rr(.6, 1.3) * m.scale * .4)); addDebris(KIT.husk || KIT.rubble, _tm, [.7, 1.6, 2], rr(-5, 5) * k, rr(3, 7) * k, rr(-5, 5) * k, rr(6, 14), rr(1.2, 2)); }
  fxSparks(m.x, m.y + top * .55, m.z, Math.round(40 * k), 7 * k, .9, 2.2, 2.8, { size: .09, grav: 6 }); fxRing(m.x, m.y + .05, m.z, 3 * k, [.8, 2.2, 2.8], .7, .9);
  fxTimed(5, m.x, m.y + top * .55, m.z, 3.2 * k, 3.2 * k, .5, 1.3, 1.7, .8, .25); lightFlash(m.x, m.y + top * .6, m.z, 0xbff6ff, 600 * k, .35, 18);
  FX.shake = Math.min(1.4, FX.shake + .5 * k); sfx('explode', m.x, m.z, .9, .9); sfx('clash', m.x, m.z, 1.1, .1);
  if (byAnswer) { fxRing(m.x, m.y + .05, m.z, 5.5, [1.4, 2.6, 2.8], .9, .7); for (let i = 0; i < 2; i++) fxFirework(m.x + rr(-1, 1), m.y + top, m.z + rr(-1, 1), [.8, 2.2, 2.8], i * .15); G.slowmo = Math.max(G.slowmo, .8); }
  UI.floatText(m.x, m.y + top + 1.4, m.z, QZ.L('晶殼粉碎！', 'Husk shattered!'), '#bff6ff', 0, 1);
}
// The weak-point question (77-combo.js) also shatters a husk on a right answer: exposeBoss only runs
// on a right answer, so a wrong one leaves the husk. The question text says so while a husk is up.
{
  const expose0 = exposeBoss, try0 = tryWeak;
  exposeBoss = function () { const b = liveBoss(), had = !!(b && b.hk > 0), ok = expose0(); if (ok && had) shatterHusk(b, true); return ok; };
  tryWeak = function () {
    const b = liveBoss(); if (!(b && b.hk > 0) || !weakAvailable()) return try0();
    WEAK.cd = 30;
    return QZ.ask({ zh: '擊碎' + QZ.mname(b.type) + '的晶殼並暴露弱點（傷害 +50%，' + WEAK.T + ' 秒）', en: 'Shatter the ' + QZ.mname(b.type) + "'s crystal husk and expose its weak point (+50% damage for " + WEAK.T + 's)', pref: 3, at: b }, exposeBoss);
  };
}

// ---- Boon: Static Charge. A tower hit may arc lightning to the nearest other monster ----
function staticArc(m, dmg, tower) {
  if (!(MOD.zap > 0) || !tower || (tower.zapAt || 0) > G.t || rnd() >= MOD.zap) return;
  let o = null, bd = 3.4 * 3.4;
  for (const q of G.mons) { if (q === m || q.dead || q.hp <= 0 || !q.vis || q.under || q.tun || q.dying) continue; const d = dist2(q.x, q.z, m.x, m.z); if (d < bd) { bd = d; o = q; } }
  if (!o) return;
  tower.zapAt = G.t + .3;
  const a = [m.x, m.y + m.hitH, m.z], b = [o.x, o.y + o.hitH, o.z], d = dmg * .5;
  fxBolt(a, b, .28, [1.1, 1.5, 2.8], .1); fxBolt(a, b, .18, [2, 2.2, 3], .04); fxSparks(b[0], b[1], b[2], 8, 3.5, 1.2, 1.6, 2.8, { size: .05, grav: 5 });
  fxTimed(2, b[0], b[1], b[2], 1.3, 1.3, 1.2, 1.6, 2.8, .9, .15); sfx('zap', o.x, o.z, .55, rnd());
  RUN.bst.zap++; RUN.bst.zapDmg += d; tower.dealt += d;
  hitMonster(o, d, 'zap', 0, 0, null);
}

// ---- Boons: Twin Fletch and Through-Shot. Hooks in shootArrow / updateProjectiles (60-towers.js) ----
let _boonArrow = false;
function boonShot(a) {
  if (_boonArrow || !(MOD.twin > 0) || !a || !a.tower || rnd() >= MOD.twin) return;
  const t = a.tower, r2 = t.range * t.range; let o = null, bd = 1e9;
  for (const q of G.mons) { if (q === a.m || q.dead || q.hp <= 0 || !q.vis || q.under || q.tun || q.dying || dist2(q.x, q.z, t.x, t.z) > r2) continue; const d = dist2(q.x, q.z, a.m.x, a.m.z); if (d < bd) { bd = d; o = q; } }
  _boonArrow = true;
  try { shootArrow(a.x0 + rr(-.25, .25), a.y0 + .18, a.z0 + rr(-.25, .25), o || a.m, a.dmg * .6, t, a.bolt ? 'bolt' : undefined); } finally { _boonArrow = false; }
  const b = G.arrows[G.arrows.length - 1]; b.twin = true; b.T *= 1.08; RUN.bst.twin++;
  fxTimed(2, a.x0, a.y0 + .18, a.z0, .9, .9, 2.4, 2.2, 1.2, .9, .12); fxSparks(a.x0, a.y0 + .18, a.z0, 3, 2, 2.6, 2.4, 1.4, { size: .04 }); sfx('bow', a.x0, a.z0, .4, .9);
}
// Twin arrows leave a pale cyan trail and through-shots a red-gold one, so both read apart from normal arrows.
function boonArrowFX() {
  for (const a of G.arrows) {
    if (!a.twin && !a.through) continue;
    const c = a.twin ? [1.3, 2.2, 2.8] : [2.8, 1.2, .5], hx = a.x + a.dx * .25, hy = a.y + a.dy * .25, hz = a.z + a.dz * .25;
    FX.segs.push(hx, hy, hz, .11, hx - a.dx * 2.2, hy - a.dy * 2.2, hz - a.dz * 2.2, 0, c[0], c[1], c[2], .95);
    FX.add.push(hx, hy, hz, .7, .7, 0, 0, c[0], c[1], c[2], .9, 0, 0, 0, 0); FX.add.push(hx, hy, hz, 1.6, 1.6, 0, 0, c[0] * .35, c[1] * .35, c[2] * .35, .5, 2, 0, 0, 0);
  }
}
function boonHit(a, m) {
  if (a.twin) RUN.bst.twinDmg += a.dmg;
  if (a.through) RUN.bst.pierceDmg += a.dmg;
  const left = a.left === undefined ? MOD.pierce : a.left; if (!(left > 0)) return;
  // The next monster within 4.5, nearest first, with those further along the arrow's line preferred.
  const skip = a.skip || [m], hl = Math.hypot(a.dx, a.dz) || 1; let o = null, bd = 1e9;
  for (const q of G.mons) { if (skip.includes(q) || q.dead || q.hp <= 0 || !q.vis || q.under || q.tun || q.dying) continue; const dx = q.x - m.x, dz = q.z - m.z, d = Math.hypot(dx, dz); if (d > 4.5) continue; const sc = d * (1.4 - .4 * (dx * a.dx + dz * a.dz) / (hl * d + 1e-6)); if (sc < bd) { bd = sc; o = q; } }
  if (!o) return;
  _boonArrow = true;
  try { shootArrow(m.x, m.y + m.hitH + .1, m.z, o, a.dmg * .7, a.tower, a.bolt ? 'bolt' : undefined); } finally { _boonArrow = false; }
  const b = G.arrows[G.arrows.length - 1]; b.through = true; b.left = left - 1; b.skip = skip.concat([o]); b.arc *= .4; RUN.bst.pierce++;
  fxSparks(m.x, m.y + m.hitH, m.z, 6, 3.5, 2.6, 1.8, .9, { size: .05, grav: 4 }); fxTimed(2, m.x, m.y + m.hitH, m.z, 1.1, 1.1, 2.6, 1.9, 1, .9, .12);
}

// ---- Boon: Stoneskin. Each wave every tower gets a stone shield that soaks damage first ----
const SKIN_TINT = [1.5, 1.35, 1.1];
function skinTick(t, dt) {
  if (!(MOD.skin > 0) || !t.alive || t.state !== 'active') { t.skin = 0; return; }
  const w = waveNumber();
  if (t.skinW !== w && G.phase === 'play') { t.skinW = w; t.skin = t.skinMax = towerMaxHp(t) * MOD.skin; fxRing(t.x, t.y + .05, t.z, 1.5, [1.5, 1.35, 1.05], .5, .7); fxDust(t.x, t.y + .2, t.z, 3, .6, { c: [.5, .46, .4] }); }
  if (!(t.skin > 0) || t.down > 0) return;
  const f = t.skin / t.skinMax, top = towerTop(t), a = G.t * 1.6 + (t.idx || 0);
  FX.add.push(t.x, t.y + .08, t.z, 4.4, 4.4, 0, 0, 1.3, 1.15, .85, .25 + .35 * f, 4, 0, .2, 1);
  for (let i = 0; i < 4; i++) { const q = a + i * TAU / 4, x = t.x + Math.cos(q) * 1.15, y = t.y + top * .45 + Math.sin(q * 2) * .15, z = t.z + Math.sin(q) * 1.15; _tm.compose(_tv.set(x, y, z), _tq.setFromAxisAngle(_tz, q * 3), _ts.setScalar(1.3 + .9 * f)); KIT.rubble.put(_tm, 0, SKIN_TINT); FX.add.push(x, y, z, .5, .5, 0, 0, .9, .8, .6, .35, 2, 0, 0, 0); }
}
{
  const hit0 = hitTower;
  hitTower = function (t, dmg, quiet, crush) {
    if (t && t.skin > 0 && dmg > 0 && t.alive && t.state === 'active' && !(t.down > 0)) {
      const a = Math.min(t.skin, dmg); t.skin -= a; dmg -= a; RUN.bst.skin += a;
      const top = towerTop(t); fxSparks(t.x + rr(-.5, .5), t.y + rr(.4, top * .6), t.z + rr(-.5, .5), 6, 3, 1.5, 1.35, 1.05, { grav: 8, size: .06 });
      if (!quiet) sfx('clash', t.x, t.z, .5, .3);
      if (t.skin <= 0) { fxDust(t.x, t.y + .3, t.z, 6, .9, { c: [.5, .46, .4] }); sfx('crumble', t.x, t.z, .6, .5); UI.floatText(t.x, t.y + top + .6, t.z, QZ.L('石盾碎了', 'Stoneskin broken'), '#d8ccb0', 0, 0); }
      if (!(dmg > 0)) return;
    }
    return hit0(t, dmg, quiet, crush);
  };
}
