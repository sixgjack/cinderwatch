
// Round 17.
//  1. Each land teaches one map mechanic (LAND_FEAT), in dungeon order: the first floor is plain, then
//     every floor adds exactly one idea (runes, floods, quagmires, nests, ice, tunnels). Nothing stacks,
//     so a floor stays readable instead of throwing every hazard at the student at once. Dev mode shows
//     everything everywhere.
//  2. A card explains each feature the first time a student meets it (INTRO).
//  3. Materials (素材): bosses, elites and heavy monsters drop pick-ups; click them to collect. Upgrades to
//     the top levels, and upgrades of the strongest towers, need them.

// ---- 1. Feature reveal: the floor (0-based G.level) from which each feature can appear ----
// Floors 1-2 plain; 3 two lands, bridge gate and runes; 4 floods and mud; 5 nests; 6 tunnels; 7 ice;
// 8 darkness and lamp posts (Gloomwood); 9+ night can fall on other lands too.
// One mechanic per land, in dungeon order, so a floor teaches one idea instead of stacking hazards.
// The quiet first floor is the tutorial; every later floor adds exactly one thing to manage.
const LAND_FEAT = { ashen: null, verdant: 'rune', gloom: 'nest', fen: 'pump', dunes: 'mud', deep: 'tunnel', frost: 'ice', storm: 'nest', rift: 'ice', crystal: 'rune', ember: 'nest' };
const FEAT_INFO = {
  rune: ['符文', 'Rune pads', '塔位上的符文：傷害 +20%、射程 +15% 或攻速 +15%。', 'Runes on tower pads: +20% damage, +15% range or +15% speed.'],
  pump: ['洪水', 'Flood', '低地不時水浸；開動抽水機排水。', 'The low ground floods; run the pump to drain it.'],
  mud: ['泥沼', 'Quagmire', '路上的泥沼會拖慢怪物。', 'Quagmires on the road slow monsters.'],
  nest: ['巢穴', 'Nest', '路旁的巢穴會不斷孵出怪物。', 'A nest beside the road keeps hatching monsters.'],
  ice: ['冰面', 'Ice', '路面的冰會令怪物滑行。', 'Ice on the road makes monsters slide.'],
  tunnel: ['地道', 'Tunnel', '隧道內的怪物不受塔的攻擊。', 'Monsters inside the tunnel cannot be hit by towers.'],
  gate: ['閘門', 'Gate', '放下橋上的閘門，擋住怪物 8 秒。', 'Drop the bridge gate to hold monsters for 8 seconds.'],
  night: ['夜晚', 'Night', '入夜後視野收窄，烽燈能照亮道路。', 'Night closes in; lamp posts light the road.'],
  lamp: ['烽燈', 'Lamp post', '烽燈照亮道路，黑暗中的怪物才打得到。', 'Lamp posts light the road so towers can hit monsters in the dark.'],
};
const featOn = (k, B = G.B) => {
  if (DEV.on) return true;
  if (k === 'lamp') return !!(B && B.bio.dark);
  if (k === 'night') return !!(B && B.bio.dark);
  if (k === 'gate') return !!(B && B.chasm);
  return !!B && LAND_FEAT[B.bio.key] === k;
};

// ---- 2. First-encounter cards ----
const INTRO = (() => {
  const KEY = 'cinderwatch.intro.v1'; let seen = {};
  try { seen = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(seen)); } catch (e) {} };
  const Q = [];
  let el = null, wasPaused = false;
  const CARD = {
    split: ['map', '兩塊大陸', 'Two lands', '這一層是兩塊大陸，中間只有一條長橋相連，怪物走完第一塊大陸便過橋到第二塊。兩邊的地形令不同元素的塔更強。', 'This floor is two lands joined by one long bridge: monsters walk across the first land, cross the bridge, then walk the second. Each land favours a different tower element.'],
    gate: ['guard', '閘門', 'Bridge gate', '點擊橋頭的「關閘」並答題：閘門落下，擋住怪物 8 秒。', 'Click "Drop gate" at the bridge and answer: the gate holds monsters for 8 seconds.'],
    rune: ['star', '符文塔位', 'Rune pads', '有顏色的塔位帶符文，塔位前方的寶石標示顏色：<span style="color:#ff5a44;font-weight:700">紅色</span>傷害 +20%、<span style="color:#4aa8ff;font-weight:700">藍色</span>射程 +15%、<span style="color:#f2ec3a;font-weight:700">黃色</span>攻速 +15%。灰色是普通塔位。', 'Coloured pads carry a rune, shown by the gem at the pad’s front: <span style="color:#ff5a44;font-weight:700">red</span> +20% damage, <span style="color:#4aa8ff;font-weight:700">blue</span> +15% range, <span style="color:#f2ec3a;font-weight:700">yellow</span> +15% attack speed. Grey pads are plain.'],
    venom: ['star', '綠色符文', 'Green rune', '<span style="color:#5ee05a;font-weight:700">綠色</span>塔位：放在上面的塔令毒和減速多維持 40%。', 'A <span style="color:#5ee05a;font-weight:700">green</span> pad: poison and slows from the tower on it last 40% longer.'],
    sight: ['star', '白色符文', 'White rune', '<span style="color:#f4f0ff;font-weight:700">白色</span>塔位：放在上面的塔照亮射程內的怪物——在黑暗中也看得見，幽靈不再減傷。', 'A <span style="color:#f4f0ff;font-weight:700">white</span> pad: the tower on it lights every monster in its range — seen in the dark, and ghosts lose their shield.'],
    lamp: ['lantern', '烽燈', 'Lamp posts', '黑暗中，塔打不到沒有燈光照著的怪物。點擊烽燈並答題，點亮 90 秒；附近的塔攻速 +10%。', 'In the dark, towers cannot hit monsters that no light reaches. Click a lamp post and answer to light it for 90 s; towers near it attack 10% faster.'],
    pump: ['hourglass', '洪水與抽水機', 'Floods and the pump', '低地會被水淹：淹水的塔攻速變慢、火系傷害減半（電系反而更強）。點擊抽水機並答題就能排水。', 'Low ground floods: towers in water attack slower and fire towers do half damage (shock does more). Click the pump and answer to drain it.'],
    mud: ['banner', '泥沼', 'Mud', '深色的泥沼路段令怪物減速。', 'Dark mud on the road slows monsters down.'],
    ice: ['frost', '冰面', 'Ice', '淺藍色的冰面路段令怪物加速，要小心！', 'Pale blue ice on the road speeds monsters up. Watch out!'],
    nest: ['skull', '巢穴', 'Nests', '路邊的巢穴會在波次中途放出怪物，牠們從路中間出發。', 'A nest beside the road releases monsters partway along, during waves.'],
    tunnel: ['helm', '地道', 'Tunnels', '怪物走進石頂地道時看不見也打不中，在出口準備好火力。', 'Monsters inside a tunnel cannot be seen or hit. Cover the exit.'],
    mats: ['core', '素材', 'Materials', '首領、精英和重型怪物會掉下素材。點擊拾取！升到第 5、6 級，或升級強力的塔，都要用素材。', 'Bosses, elites and heavy monsters drop materials. Click to pick them up! Levels 5 and 6, and upgrades of strong towers, need them.'],
  };
  function show() {
    if (el || !Q.length || QZ.blocking() || QZ.inLobby() || G.phase !== 'play') return;
    const k = Q.shift(); if (seen[k]) return show();
    const c = CARD[k]; seen[k] = Date.now(); save();
    el = document.createElement('div'); el.className = 'cw-intro'; el.setAttribute('role', 'dialog');
    el.innerHTML = '<canvas width="26" height="26" aria-hidden="true"></canvas><div><b>' + QZ.L(c[1], c[2]) + '</b><p>' + QZ.L(c[3], c[4]) + '</p><button type="button">' + QZ.L('明白', 'Got it') + '</button></div>';
    for (const ev of ['pointerdown', 'pointerup', 'touchstart', 'touchend', 'wheel']) el.addEventListener(ev, e => e.stopPropagation(), { passive: true });
    const cv = el.querySelector('canvas'), cx = cv.getContext('2d'), ic = PX.icons.includes(c[0]) ? c[0] : 'star', [iw, ih] = PX.iconSize(ic); cx.imageSmoothingEnabled = false; PX.icon(cx, ic, Math.round((26 - iw * 2) / 2), Math.round((26 - ih * 2) / 2), 2);
    wasPaused = G.paused; G.paused = true; document.body.appendChild(el); sfx('uiHover', CAM.x, CAM.z, .9);
    const close = () => { if (!el) return; el.remove(); el = null; G.paused = wasPaused; };
    el.querySelector('button').addEventListener('click', close); el.querySelector('button').focus({ preventScroll: true });
    el.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === 'Escape' || e.key === ' ') { e.preventDefault(); close(); } });
  }
  return { want(k) { if (!seen[k] && !Q.includes(k) && CARD[k]) Q.push(k); }, tick() { show(); }, reset() { seen = {}; save(); }, open: () => !!el };
})();
// What this board has, queued a few seconds into the battle.
function introBoard() {
  const B = G.B; if (!B) return;
  setTimeout(() => {
    if (G.B !== B) return;
    if (B.chasm) INTRO.want('split');
    for (const q of B.machines || []) INTRO.want(q.kind === 'gate' ? 'gate' : q.kind);
    if (B.pads.some(p => p.rune)) INTRO.want('rune');
    if (B.pads.some(p => p.rune === 'venom')) INTRO.want('venom');
    if (B.pads.some(p => p.rune === 'sight')) INTRO.want('sight');
    for (const z of B.roadZ || []) INTRO.want(z.kind);
    if ((B.tunnels || []).length) INTRO.want('tunnel');
    if ((B.nests || []).length) INTRO.want('nest');
  }, 5200);
}

// ---- 3. Materials ----
const MATS = {
  ore: { zh: '精鐵', en: 'Iron ore', icon: 'ore', col: [1.6, 1.5, 1.3] },
  crystal: { zh: '魔晶', en: 'Arcane crystal', icon: 'crystal', col: [.8, 1.6, 2.8] },
  core: { zh: '首領之核', en: 'Boss core', icon: 'core', col: [2.8, 1.5, .4] },
};
const MAT_KEYS = ['ore', 'crystal', 'core'];
G.mats = { ore: 0, crystal: 0, core: 0 }; G.pickups = [];
const STRONG = new Set(['meteor', 'marksman', 'prism', 'glaive', 'ballista', 'sapper', 'alchemy']);
// Materials needed to reach level index `lvl` (0-5).
function matNeed(kind, lvl) {
  const n = {};
  if (lvl === 3 && STRONG.has(kind)) n.ore = 1;
  if (lvl === 4) { n.ore = 1; if (STRONG.has(kind)) n.crystal = 1; }
  if (lvl === 5) { n.crystal = 1; n.core = 1; }
  return n;
}
const matOK = n => Object.keys(n).every(k => (G.mats[k] || 0) >= n[k]);
const matPay = n => { for (const k in n) G.mats[k] -= n[k]; metaSave(); };
const matText = n => Object.keys(n).map(k => QZ.L(MATS[k].zh, MATS[k].en) + ' ×' + n[k]).join(QZ.L('、', ', '));
// Materials are kept between runs (META in 89p-meta.js); a new run only clears the pick-ups on the ground.
function matsReset() { for (const p of G.pickups) R.scene.remove(p.mesh); G.pickups.length = 0; }
let _gemGeo = null;
function dropMat(kind, x, y, z) {
  if (!_gemGeo) { const S = new Soup(); S.add(gOct(), { s: [.22, .34, .22], c: [1, 1, 1], jit: 0 }); _gemGeo = S.build(); }
  const c = MATS[kind].col, mesh = new THREE.Mesh(_gemGeo, new THREE.MeshBasicMaterial({ color: new THREE.Color(c[0], c[1], c[2]) }));
  // On a bridge the ground below is the gap, so use the monster's own height when that is higher.
  const gy = Math.max(G.B.heightAt(x, z), typeof y === 'number' ? y : -99); mesh.position.set(x, gy + .6, z); R.scene.add(mesh);
  G.pickups.push({ kind, x, z, y: gy, t: 30, mesh, ph: rnd() * 6, auto: 1.5 });
  fxSparks(x, gy + .8, z, 14, 4, c[0], c[1], c[2], { size: .07, grav: 4 }); INTRO.want('mats');
}
// Called when a monster dies (bosses from finishBoss).
function matDrops(m) {
  if (!G.B || G.phase === 'defeat') return;
  const d = m.def, at = (k, i) => dropMat(k, m.x + rr(-.6, .6) * (i ? 1 : .3), m.y, m.z + rr(-.6, .6) * (i ? 1 : .3));
  if (d.boss) { at('core', 0); at('crystal', 1); if (rnd() < .5) at('ore', 2); return; }
  const x2 = RUN.endless ? 2 : 1;
  if (m.elite) { if (rnd() < .08 * x2) at('crystal', 0); if (rnd() < .07 * x2) at('ore', 1); return; }
  if ((d.cat === 'armor' || d.hp >= 150) && rnd() < .1 * x2) at('ore', 0);
}
function pickUp(p) {
  QUEST.add('mats');
  const i = G.pickups.indexOf(p); if (i < 0) return; G.pickups.splice(i, 1); R.scene.remove(p.mesh);
  G.mats[p.kind] = (G.mats[p.kind] || 0) + 1; metaSave(); ACH.add('mats'); if (G.gain) G.gain[p.kind]++; SHOW.fly.push({ k: p.kind, x: p.x, y: p.mesh.position.y, z: p.z, t: 0 });
  const c = MATS[p.kind].col; fxSpiral(p.x, p.y, p.z, 14, .5, c, 2); sfx('coin', p.x, p.z, .9, 1.2);
  UI.floatText(p.x, p.y + 1.6, p.z, '+1 ' + QZ.L(MATS[p.kind].zh, MATS[p.kind].en), '#d8f0ff', 0, 0);
}
function matsTick(dt) {
  INTRO.tick();
  for (let i = G.pickups.length - 1; i >= 0; i--) {
    const p = G.pickups[i]; p.t -= dt;
    if (p.t <= 0) { R.scene.remove(p.mesh); G.pickups.splice(i, 1); continue; }
    p.mesh.rotation.y += dt * 2.4; p.mesh.position.y = p.y + .6 + Math.sin(G.t * 3 + p.ph) * .12; p.mesh.visible = p.t > 5 || Math.sin(G.t * 18) > 0;
    const c = MATS[p.kind].col; FX.add.push(p.x, p.mesh.position.y, p.z, 1.1, 1.1, 0, 0, c[0] * .6, c[1] * .6, c[2] * .6, .6, 2, 0, 0, 0);
    if (!QZ.on && !UI.playerActive()) { p.auto -= dt; if (p.auto <= 0) pickUp(p); }
  }
}
