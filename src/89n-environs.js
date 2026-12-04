// Round 20: environs (環境機制). The land itself takes sides, and a thoughtful player can use it.
//  1. Fair hazards. The land's hazard (HAZARD / HZ_FN in 68-lands.js) still comes on its own timer, but
//     this file decides where it lands. Floors 1-2: always on the ROAD, never on a tower (a rockfall or a
//     bolt that hurts monsters). From floor 3: each time it picks a side, balanced over the floor so the
//     player gains about as often as they lose. A GREEN ring means monsters are in danger, a RED ring a
//     tower; a red warning puts a "Brace" button (a map machine, so it asks one question) over the tower.
//     A braced tower shrugs the hazard off. Floors 3-6 never destroy: a hit tower is buried for 5 s.
//  2. Flood (pump lands): the flood also covers a stretch of road. Monsters wading in it are soaked:
//     the current carries them 30% faster and fire does half damage, but shock does x1.6 and its conduct
//     chain reaches 5 monsters within 5, and slows / freezes last twice as long (rules in 77-combo.js).
//     Run the pump (one question) to end it, or leave it and lean on shock and ice.
//  3. Three map events, one per land, each its own feature (LAND_FEAT) with a first-encounter card:
//     - Frozen stream (冰河, Winter's Edge): a frozen stretch of road, monsters slide 30% faster. A fire
//       hit on a monster there melts it into slush for 30 s: monsters 45% slower and soaked.
//     - Dust bank (沙塵, Oasis Verge): a cloud over the road. Monsters inside are hidden from towers
//       (only burning and poison still work) but choke and walk 35% slower. A gale tower in range blows
//       it away.
//     - Oil slick (油漬, Emberscar): monsters slip 20% faster on it. A fire hit ignites it for 12 s and
//       every monster crossing burns, but after 4 s the flames scorch the nearest tower (40% slower
//       reload for 12 s). Then it seeps back in 25 s.
const ENV = { warn: null, zones: [], floods: [], meshes: [], aiT: 0, tally: null, cardQ: [], cardEl: null };
const ENV_LANDS = { stream: { thaw: 1 }, dust: { oasis: 1 }, oil: { ember: 1 } };
Object.assign(LAND_FEAT, { thaw: 'stream', oasis: 'dust', ember: 'oil', storm: 'pump' });
Object.assign(FEAT_INFO, {
  pump: ['洪水', 'Flood', '低地和一段路不時水浸：泡水的怪物更快、怕電怕冰、不怕火。開動抽水機排水。', 'Low ground and a stretch of road flood: soaked monsters move faster, take more shock and ice, less fire. Run the pump to drain it.'],
  stream: ['冰河', 'Frozen stream', '結冰的路段令怪物滑得更快；火系一打就融成泥水，怪物變慢。', 'A frozen stretch speeds monsters up; one fire hit melts it to slush that slows them.'],
  dust: ['沙塵', 'Dust bank', '沙塵裏的怪物看不見，但走得慢；風塔能吹散沙塵。', 'Monsters in the dust are hidden but slowed; a gale tower blows it away.'],
  oil: ['油漬', 'Oil slick', '怪物在油上滑得快；火系點燃後路過的怪物會燒起來，但火會燒到附近的塔。', 'Monsters slip faster on oil; fire ignites it to burn them, but the flames scorch a nearby tower.'],
});
const envFloor = () => (G.level | 0) + 1;
const envTally = () => ENV.tally || (ENV.tally = { mons: 0, tower: 0, good: 0, monHit: 0, monDmg: 0, towerDmg: 0, ko: 0, lost: 0, braced: 0 });

// ---- Text shown on the HUD plate under the weather (72-ui.js) ----
const ENV_TXT = {
  flood: ['洪水：電+60% 冰凍×2 火-50% 怪物+30%速', 'Flood: shock +60%, ice x2, fire -50%, monsters +30% speed', '#5a9ad8'],
  ice: ['冰河：怪物 +30% 速 → 用火融化', 'Frozen stream: monsters +30% speed → melt with fire', '#9fd8ff'],
  slush: ['泥水：怪物 -45% 速、泡水', 'Slush: monsters -45% speed and soaked', '#7ab0c8'],
  dust: ['沙塵：怪物隱形、-35% 速 → 風塔吹散', 'Dust: monsters hidden, -35% speed → gale clears it', '#d8b070'],
  slick: ['油漬：怪物 +20% 速 → 用火點燃', 'Oil: monsters +20% speed → ignite with fire', '#8a7a6a'],
  fire: ['油火：怪物燃燒；4 秒後燒到附近的塔', 'Oil fire: monsters burn; a nearby tower scorches in 4 s', '#ff8a40'],
};
function envLabels() {
  if (!G.B || G.phase !== 'play') return [];
  const out = [], add = k => { const t = ENV_TXT[k]; if (!out.some(o => o[2] === t[2])) out.push([QZ.L(t[0], t[1]), t[2], k]); };
  for (const f of ENV.floods) if (f.q.flood > 0 && f.q.level > .3) add('flood');
  for (const z of ENV.zones) { if (z.kind === 'stream') add(z.state === 'slush' ? 'slush' : 'ice'); else if (z.kind === 'dust' && !(z.clear > 0)) add('dust'); else if (z.kind === 'oil' && z.state !== 'spent') add(z.state === 'fire' ? 'fire' : 'slick'); }
  return out.slice(0, 2);
}

// ---- Road geometry ----
const envIdx = s => clamp(Math.round(s / PATH_STEP), 1, G.B.n - 2);
const envPt = s => { const B = G.B, i = envIdx(s); return { x: B.px[i], z: B.pz[i], y: B.py[i], i }; };
const envOn = (m, z) => !m.dead && m.s > z.s0 && m.s < z.s1;
// A flat strip along the road from s0 to s1 (world coordinates; follows bridges via B.py).
function envRibbon(s0, s1, half, col, op, lift) {
  const B = G.B, i0 = envIdx(s0), i1 = Math.max(i0 + 1, envIdx(s1)), pos = [], idx = [];
  for (let i = i0; i <= i1; i++) {
    const nx = -B.tz[i], nz = B.tx[i], k = i - i0, edge = Math.min(1, Math.min(k, i1 - i) / 2 + .35);
    for (const sg of [-1, 1]) pos.push(B.px[i] + nx * half * edge * sg, B.py[i] + lift, B.pz[i] + nz * half * edge * sg);
    if (i > i0) { const a = (k - 1) * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx);
  const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: new THREE.Color(col[0], col[1], col[2]), transparent: true, opacity: op, depthWrite: false, side: THREE.DoubleSide }));
  m.renderOrder = 2; R.scene.add(m); ENV.meshes.push(m); return m;
}
// A free stretch of road of length `len`, clear of tunnels, mud/ice, other zones, bridges and the ends.
function envStretch(rng, len, want) {
  const B = G.B, used = (B.tunnels || []).concat(B.roadZ || [], ENV.zones, ENV.floods);
  for (let k = 0; k < 60; k++) {
    const s0 = rng.range(B.L * .2, B.L * .75 - len), s1 = s0 + len;
    if (used.some(z => s0 < z.s1 + 2 && s1 > z.s0 - 2)) continue;
    let ok = true; for (let s = s0; s <= s1 && ok; s += 1) { const p = envPt(s); if (B.inGorge(p.x, p.z, 1.2) || (want && k < 40 && !want(p))) ok = false; }
    if (ok) return [s0, s1];
  }
  return null;
}

// ---- New board ----
function envNewBoard() {
  for (const m of ENV.meshes) { R.scene.remove(m); m.geometry.dispose(); m.material.dispose(); }
  ENV.meshes.length = 0; ENV.zones.length = 0; ENV.floods.length = 0; ENV.warn = null; ENV.tally = null;
  const B = G.B; if (!B || !B.px) return;
  for (const t of G.towers) { t.hzU = 0; t.braceU = 0; }
  const key = B.bio.key, rng = makeRng((B.seed || 1) * 3301 + 17);
  // The flood reaches the road nearest the pump's low ground.
  for (const q of B.machines || []) {
    if (q.kind !== 'pump' || !q.pads || !q.pads.length) continue;
    const cx = q.pads.reduce((a, p) => a + p.x, 0) / q.pads.length, cz = q.pads.reduce((a, p) => a + p.z, 0) / q.pads.length;
    let bi = 1, bd = 1e9; for (let i = 1; i < B.n - 1; i++) { const d = dist2(B.px[i], B.pz[i], cx, cz); if (d < bd) { bd = d; bi = i; } }
    // Centred on the road nearest the low ground, slid along so it stays off a bridge.
    const c0 = clamp(bi * PATH_STEP, B.L * .12 + 4, B.L * .9 - 4), dry = sc => { for (let s = sc - 4; s <= sc + 4; s += .5) { const p = envPt(s); if (B.inGorge(p.x, p.z, 1.2)) return false; } return true; };
    let sc = c0; for (let d = 0; d <= 14; d += .5) { if (dry(c0 + d) && c0 + d < B.L * .9 - 4) { sc = c0 + d; break; } if (dry(c0 - d) && c0 - d > B.L * .12 + 4) { sc = c0 - d; break; } }
    const f = { q, s0: sc - 4, s1: sc + 4 };
    f.mesh = envRibbon(f.s0, f.s1, ROAD_HALF + .45, [.14, .42, .72], .62, .02); f.mesh.visible = false;
    ENV.floods.push(f);
  }
  const on = k => ENV_LANDS[k][key] && featOn(k, B);
  if (on('stream')) { const r = envStretch(rng, 6, p => !B.bio.split || zoneAt(p.x, p.z) === 'winter'); if (r) { const z = { kind: 'stream', s0: r[0], s1: r[1], state: 'ice', t: 0 }; z.mesh = envRibbon(z.s0, z.s1, ROAD_HALF + .3, [.55, .78, 1.05], .78, .045); ENV.zones.push(z); } }
  if (on('dust')) { const r = envStretch(rng, 6.5, p => !B.bio.split || zoneAt(p.x, p.z) === 'sand'); if (r) { const z = { kind: 'dust', s0: r[0], s1: r[1], clear: 0, chk: 0, puffs: [] }; for (let k = 0; k < 26; k++) { const s = rr(z.s0, z.s1), p = envPt(s), a = rnd() * TAU, d = rr(0, ROAD_HALF + .8); z.puffs.push([p.x + Math.cos(a) * d, p.y + rr(.4, 1.6), p.z + Math.sin(a) * d, rr(1.6, 2.6), rnd() * 9]); } z.mesh = envRibbon(z.s0, z.s1, ROAD_HALF + .9, [.42, .32, .2], .35, .03); ENV.zones.push(z); } }
  if (on('oil')) { const r = envStretch(rng, 5.5); if (r) { const z = { kind: 'oil', s0: r[0], s1: r[1], state: 'slick', t: 0 }; z.mesh = envRibbon(z.s0, z.s1, ROAD_HALF + .2, [.03, .025, .03], .85, .04); ENV.zones.push(z); } }
  setTimeout(() => { if (G.B !== B) return; for (const z of ENV.zones) INTRO.want('env_' + z.kind); }, 5600);
}

// ---- Fair hazards ----
const HZ_STYLE = { ashen: 'rock', deep: 'rock', verdant: 'tree', storm: 'bolt', frost: 'snow', winter: 'snow', dunes: 'sand', sand: 'sand', fen: 'bog', marsh: 'bog', gloom: 'shade', ember: 'lava', crystal: 'shard', spring: 'tree' };
const HZ_NAME = { rock: ['落石', 'Falling rock'], tree: ['倒下的古樹', 'The falling tree'], bolt: ['落雷', 'Lightning'], snow: ['雪崩', 'The avalanche'], sand: ['流沙', 'Quicksand'], bog: ['沼澤', 'The bog'], shade: ['暗影', 'The dark'], lava: ['熔岩', 'Lava'], shard: ['晶刺', 'Crystal spikes'] };
function hzStyleAt(x, z) { const B = G.B, zk = B.bio.split ? zoneAt(x, z) : null; return HZ_STYLE[zk ? ZONE[zk].hz : B.bio.key] || HZ_STYLE[zk] || 'rock'; }
// Where a bunch of ground monsters will be when the warning runs out.
function hzRoadTarget(lead) {
  const B = G.B, live = G.mons.filter(m => !m.dead && m.hp > 0 && !m.fly && m.vis && !m.under && !m.tun && !m.dying);
  let best = null, bn = 0;
  for (const m of live) {
    const s = m.s + (m.spdNow || 1) * lead; let n = 0;
    for (const o of live) if (Math.abs(o.s + (o.spdNow || 1) * lead - s) < 2.4) n++;
    if (n > bn || (n === bn && best !== null && s > best)) { bn = n; best = s; }
  }
  if (best === null) return null;
  return envPt(clamp(best, 2, B.L - 2));
}
// 68-lands.js has just put up a warning: take it over and decide the side.
function envWarn(W0) {
  const B = G.B, key = B.bio.key, H = HAZARD[key]; if (!H) return;
  const T = envTally(), fl = envFloor();
  let side;
  if (H.good) side = rnd() < .5 ? 'good' : 'mons';
  else if (fl <= 2) side = 'mons';
  else side = rnd() < clamp(.5 + .3 * (T.tower - T.mons), .1, .9) ? 'mons' : 'tower';
  let w = null;
  if (side !== 'tower' && side !== 'good') { const p = hzRoadTarget(H.warn); if (p) w = { x: p.x, y: p.y, z: p.z, r: 2.6, side: 'mons', style: hzStyleAt(p.x, p.z) }; else if (fl <= 2) return; else side = 'tower'; }
  if (side === 'good') w = Object.assign({}, W0, { side: 'good' });
  if (side === 'tower') {
    let t = W0.tower; const live = G.towers.filter(o => o.alive && o.state === 'active');
    if (!t || !t.alive) t = live[Math.floor(rnd() * live.length)]; if (!t) return;
    w = { x: t.x, y: t.y, z: t.z, r: key === 'ember' ? 2.2 : 1.9, side: 'tower', tower: t };
  }
  // A threatened tower gets extra time, so the player can brace it.
  w.T = w.t = H.warn + (side === 'tower' ? 2.5 : 0); w.env = 1; w.key = key; ENV.warn = w;
  const nm = QZ.L(H.zh, H.en);
  if (side === 'mons') { UI.banner(QZ.L(nm + '！落在路上', nm + '! It will hit the road'), 2.2, false); UI.floatText(w.x, w.y + 2.2, w.z, QZ.L('怪物遭殃', 'Monsters beware'), '#9ff0a0', 0, 0); sfx('crumble', w.x, w.z, .5, .3); }
  else if (side === 'tower') {
    const t = w.tower, q = { kind: 'brace', env: 1, tower: t, x: t.x, z: t.z, wx: t.x, wz: t.z, y: t.y, top: towerTop(t) + .3, alive: true, lI: 0 };
    (B.machines || (B.machines = [])).push(q); w.brace = q;
    UI.banner(QZ.L(nm + '！塔有危險 → 加固', nm + '! A tower is in danger → Brace'), 2.6, true);
    UI.floatText(t.x, t.y + towerTop(t) + 1.6, t.z, QZ.L('危險！', 'Danger!'), '#ff7a5a', 0, 1); sfx('crumble', w.x, w.z, .6, .1); FX.shake = Math.min(1, FX.shake + .2);
  } else { UI.banner(QZ.L(nm + '！', nm + '!'), 2, false); sfx('charge', w.x, w.z, .9, .1); }
  INTRO.want('env_hazard');
}
function envDropBrace(w) { const B = G.B; if (!w || !w.brace || !B || !B.machines) return; const i = B.machines.indexOf(w.brace); if (i >= 0) B.machines.splice(i, 1); w.brace = null; }
function envHazardTick(dt) {
  const W = WX_STATE.warn;
  if (W && !W.env) { WX_STATE.warn = null; envWarn(W); }
  const w = ENV.warn; if (!w || !G.B) return;
  if (w.side === 'tower' && (!w.tower.alive || w.tower.state !== 'active')) { envDropBrace(w); ENV.warn = null; return; }
  if (G.phase !== 'play') return;
  w.t -= dt;
  const pulse = .5 + .5 * Math.sin(G.t * 14), col = w.side === 'tower' ? (w.tower.braceU > G.t ? [.6, 1.4, 2.6] : [2.8, .45, .25]) : w.side === 'mons' ? [.5, 2.6, .7] : [.5, 1.6, 2.4];
  FX.add.push(w.x, w.y + .08, w.z, w.r * 2.2, w.r * 2.2, 0, 0, col[0], col[1], col[2], .3 + .45 * pulse, 4, 0, .52, 1);
  const k = sat(1 - w.t / w.T); FX.add.push(w.x, w.y + .1, w.z, w.r * 2.2 * k, w.r * 2.2 * k, 0, 0, col[0], col[1], col[2], .35, 4, 0, .52, 1);
  // Arrows over the target, pointing down: who is in danger.
  const ay = w.y + (w.side === 'tower' ? towerTop(w.tower) + .9 : 2.2) + .25 * Math.sin(G.t * 6);
  for (let i = 0; i < 3; i++) FX.add.push(w.x, ay + i * .5, w.z, .62 - i * .16, .62 - i * .16, 0, 0, col[0], col[1], col[2], 1 - i * .2, 0, 0, 0, 0);
  // A ring of beads around the spot, turning, so the colour reads even under monsters or a tower.
  const n = 18, rr0 = w.r * 1.15, H = G.B.heightAt;
  for (let i = 0; i < n; i++) { const a = i / n * TAU + G.t * 1.2, x = w.x + Math.cos(a) * rr0, z = w.z + Math.sin(a) * rr0; FX.add.push(x, Math.max(H(x, z), w.y) + .25, z, .42, .42, 0, 0, col[0], col[1], col[2], .7 + .3 * pulse, 0, 0, 0, 0); }
  if (w.t <= 0) { ENV.warn = null; envDropBrace(w); envStrike(w); }
}
function envStrike(w) {
  const T = envTally(), B = G.B;
  if (w.side === 'good') { T.good++; HZ_FN[w.key](w); return; }
  if (w.side === 'tower') {
    const t = w.tower; T.tower++;
    if (t.braceU > G.t) T.braced++;
    t.hzU = G.t + 3; t.hzMode = envFloor() <= 6 ? 'soft' : 'hard';
    HZ_FN[w.key](w);
    return;
  }
  // The road: hurt the monsters there.
  T.mons++;
  const st = w.style, D = 150 * (1 + .27 * G.level), r = w.r, hit = [];
  const inR = () => G.mons.filter(m => !m.dead && m.hp > 0 && m.vis && !m.under && (st === 'bolt' || !m.fly) && dist2(m.x, m.z, w.x, w.z) < r * r);
  const apply = (mul, fx) => {
    let n = 0, dmg = 0;
    for (const m of inR()) { const h0 = m.hp + (m.sh || 0); hitMonster(m, D * mul, st === 'bolt' ? 'bolt' : 'blast', m.x - w.x, m.z - w.z, null); const d = Math.max(0, h0 - Math.max(0, m.hp) - Math.max(0, m.sh || 0)); if (d > 0) { n++; dmg += d; } if (fx && !m.dead && m.hp > 0) fx(m); }
    T.monHit += n; T.monDmg += dmg;
    const nm = HZ_NAME[st] || HZ_NAME.rock;
    UI.banner(n ? QZ.L(nm[0] + '砸中 ' + n + ' 隻怪物！', nm[1] + ' hit ' + n + ' monster' + (n > 1 ? 's' : '') + '!') : QZ.L(nm[0] + '落空了', nm[1] + ' missed'), 2.2, false);
    return n;
  };
  const ground = (c, n = 30) => { fxDust(w.x, w.y + .3, w.z, n, 2.4, { speed: 4.5, c }); fxRing(w.x, w.y + .05, w.z, r * 1.3, [.6, 2.4, .7], .7, .8); };
  if (st === 'rock' || st === 'tree') {
    if (st === 'tree') {
      const a = rnd() * TAU, bx = w.x + Math.cos(a) * 3.4, bz = w.z + Math.sin(a) * 3.4, by = Math.max(B.heightAt(bx, bz), w.y - 1);
      const g = new THREE.Group(), m = new THREE.Mesh(hzMesh('tree'), MAT.world); m.castShadow = true; g.add(m); g.position.set(bx, by, bz); g.rotation.y = Math.atan2(w.x - bx, w.z - bz); R.scene.add(g); sfx('crumble', bx, bz, .9, .2);
      WX_STATE.live.push({ mesh: g, t: 0, hit: false, up(h) { const u = Math.min(1, h.t / 1.1); g.rotation.x = u * u * 1.45; if (u >= 1 && !h.hit) { h.hit = true; ground(null); FX.shake = Math.min(1.2, FX.shake + .6); sfx('explode', w.x, w.z, 1, .1); apply(.85, m => slowMonster(m, .5, 3)); } return h.t > 3.2; } });
    } else {
      const m = new THREE.Mesh(hzMesh('boulder'), MAT.world); m.castShadow = true; m.scale.setScalar(1.15); R.scene.add(m);
      WX_STATE.live.push({ mesh: m, t: 0, up(h, dt) {
        const u = Math.min(1, h.t / .6), y = lerp(w.y + 13, w.y + .8, u * u); m.position.set(w.x, y, w.z); m.rotation.x += dt * 5; if (rnd() < .6) fxDust(w.x + rr(-.5, .5), y + 1, w.z + rr(-.5, .5), 1, .5, { speed: .5, a: .35 });
        if (u < 1) return false;
        ground(null, 34); FX.shake = Math.min(1.3, FX.shake + .7); sfx('explode', w.x, w.z, 1.1, .1); sfx('crumble', w.x, w.z, 1, .3);
        apply(1, m => stunMonster(m, .8)); return true;
      } });
    }
  } else if (st === 'bolt') {
    const tg = inR().slice(0, 3); if (!tg.length) skyBolt(w.x, w.y, w.z);
    for (const m of tg) skyBolt(m.x, m.y + m.hitH, m.z);
    apply(.9, m => stunMonster(m, 1));
  } else if (st === 'snow') {
    for (let i = 0; i < 20; i++) fxSmoke(w.x + rr(-1.6, 1.6), w.y + rr(.4, 2.6), w.z + rr(-1.6, 1.6), rr(-1, 1), rr(-.5, .5), rr(-1, 1), rr(1.4, 2.4), rr(.5, .9), .8, 1.6, 1.7, 1.9, .55, { drag: 1.5 });
    fxRing(w.x, w.y + .05, w.z, r * 1.3, [1.4, 1.7, 2.2], .8, .9); sfx('crumble', w.x, w.z, .9, .9); FX.shake = Math.min(1, FX.shake + .4);
    apply(.6, m => { slowMonster(m, .6, 5); if (m.elite !== 'warded') m.frostT = Math.max(m.frostT || 0, 3); });
  } else if (st === 'sand' || st === 'bog' || st === 'shade') {
    const c = st === 'sand' ? [.85, .7, .45] : st === 'bog' ? [.25, .35, .15] : [.3, .15, .5];
    for (let i = 0; i < 18; i++) fxSmoke(w.x + rr(-1.5, 1.5), w.y + rr(.1, 1.8), w.z + rr(-1.5, 1.5), rr(-1.2, 1.2), rr(0, .8), rr(-1.2, 1.2), rr(1.2, 2.2), rr(.5, .9), .8, c[0], c[1], c[2], .6, { drag: 1.5 });
    if (st === 'bog') { FX.decals.add(B.heightAt, w.x, w.z, 2.4, .02, .03, .012, .9, 30); sfx('squelch', w.x, w.z, 1.2, .1); } else sfx(st === 'shade' ? 'roar' : 'crumble', w.x, w.z, .7, .6);
    fxRing(w.x, w.y + .05, w.z, r * 1.3, [.6, 2.4, .7], .7, .8);
    if (st === 'sand') apply(.5, m => stunMonster(m, 2.2)); else if (st === 'bog') apply(.8, m => { stunMonster(m, 1.6); m.soakU = Math.max(m.soakU || 0, G.t + 4); m.wetU = Math.max(m.wetU || 0, G.t + 4); }); else apply(.9, m => slowMonster(m, .4, 3));
  } else if (st === 'lava') {
    fxPillar(w.x, w.y, w.z, [2.6, 1, .25], 10, .9, 1.6); fxExplosion(w.x, w.y + .4, w.z, 1.1); fxEmbers(w.x, w.y + 1, w.z, 50, 1.4);
    lightFlash(w.x, w.y + 2, w.z, 0xff7a30, 1600, .6, 26); FX.shake = Math.min(1.3, FX.shake + .7); sfx('explode', w.x, w.z, 1.3, .8);
    apply(1.05); WX_STATE.pools.push({ x: w.x, y: w.y, z: w.z, r: r * .8, t: 5, tick: 0, dmg: 30 * (1 + .27 * G.level) });
    envMeltAt(w.x, w.z, 4);
  } else {
    fxSparks(w.x, w.y + .4, w.z, 30, 6, .8, 1.8, 2.8, { size: .08, grav: 6 }); fxPillar(w.x, w.y, w.z, [.6, 1.8, 2.6], 5, .6, 1); sfx('charge', w.x, w.z, 1, .6);
    apply(.9);
  }
}
// Hazard effects on a tower pass through these while it is being struck (t.hzU): a braced tower shrugs them
// off; on floors 3-6 (t.hzMode 'soft') nothing is destroyed and a knock-out lasts at most 5 s.
const envBraced = t => t && t.hzU > G.t && t.braceU > G.t;
function envHold(t) { if (G.t - (t.holdAt || -9) < 1) return; t.holdAt = G.t; fxRing(t.x, t.y + .05, t.z, 2.2, [.6, 1.4, 2.6], .7, .9); UI.floatText(t.x, t.y + towerTop(t) + 1.3, t.z, QZ.L('加固抵住了！', 'Braced, it holds!'), '#9fd0ff', 0, 1); }
{
  const ko0 = knockOut, dt0 = destroyTower, hh0 = hazardHit, ht0 = hitTower;
  knockOut = function (t, time) {
    if (t && t.hzU > G.t) { if (envBraced(t)) return envHold(t); if (t.hzMode === 'soft') time = Math.min(time || DOWN_TIME, 5); envTally().ko += time || DOWN_TIME; }
    return ko0(t, time);
  };
  destroyTower = function (t, why) {
    if (t && t.hzU > G.t) { if (envBraced(t)) return envHold(t); if (t.hzMode === 'soft') return knockOut(t, 5); envTally().lost++; }
    return dt0(t, why);
  };
  hazardHit = function (t, time, label) {
    if (t && t.hzU > G.t) { if (envBraced(t)) return envHold(t); if (t.hzMode === 'soft') { if (t.alive) { knockOut(t, 5); UI.banner(QZ.L('塔被壓住 5 秒，之後會自己修好', 'A tower is pinned for 5 s, then repairs itself'), 2.4, true); } return; } }
    return hh0(t, time, label);
  };
  hitTower = function (t, dmg, quiet, crush) {
    if (t && t.hzU > G.t) { if (envBraced(t)) return envHold(t); if (t.hzMode === 'soft') crush = false; envTally().towerDmg += dmg; }
    return ht0(t, dmg, quiet, crush);
  };
}
// Brace: a one-question map button over a threatened tower (it rides on the machine buttons in 72-ui.js).
MACH.brace = { zh: '加固', en: 'Brace', act: ['加固', 'Brace'], ask: ['加固這座塔，抵住災害', 'Brace this tower against the hazard'] };
{
  const ready0 = machineReady, run0 = runMachine;
  machineReady = q => (q.kind === 'brace' ? !!(q.tower && q.tower.alive && !(q.tower.braceU > G.t)) : ready0(q));
  runMachine = function (q) {
    if (q.kind !== 'brace') return run0(q);
    const t = q.tower; if (!t || !t.alive) return false;
    t.braceU = G.t + 12; fxPillar(t.x, t.y, t.z, [.6, 1.4, 2.6], towerTop(t) + 2, .6, .8); fxRing(t.x, t.y + .05, t.z, 2, [.6, 1.4, 2.6], .6, .9); sfx('clash', t.x, t.z, .8, .4);
    UI.floatText(t.x, t.y + towerTop(t) + 1, t.z, QZ.L('加固！', 'Braced!'), '#9fd0ff', 0, 1); QUEST.add('mach');
    if (ENV.warn && ENV.warn.brace === q) envDropBrace(ENV.warn);
    return true;
  };
}

// ---- Per frame (63-mods.js landTick, after worldTick has set m.roadMul) ----
function envTick(dt) {
  const B = G.B; if (!B) return;
  envHazardTick(dt); envAI(dt);
  const live = G.phase === 'play';
  // Flood on the road.
  for (const f of ENV.floods) {
    const q = f.q, lv = q.level || 0, wet = q.flood > 0 && lv > .3;
    f.mesh.visible = lv > .02; f.mesh.position.y = -.1 + lv * .22; f.mesh.material.opacity = .5 + .08 * Math.sin(G.t * 2);
    if (q.warn > 0) for (let s = f.s0; s <= f.s1; s += 2) { const p = envPt(s); FX.add.push(p.x, p.y + .1, p.z, 2.6, 2.6, 0, 0, .5, 1.2, 2.4, .2 + .3 * (.5 + .5 * Math.sin(G.t * 12)), 4, 0, .52, 1); }
    // Ripples on the flooded road so it reads as water.
    if (lv > .3) for (let s = f.s0 + .5, k = 0; s < f.s1; s += 1.2, k++) { const p = envPt(s), ph = (G.t * .6 + k * .37) % 1, o = ((k * 7) % 5 - 2) * .45; FX.add.push(p.x - G.B.tz[p.i] * o, p.y + .14 + lv * .1, p.z + G.B.tx[p.i] * o, .4 + ph * 1.4, .4 + ph * 1.4, 0, 0, .7, 1.3, 2.2, .5 * (1 - ph), 4, 0, .52, 1); }
    if (!wet || !live) continue;
    if (rnd() < dt * 3) { const p = envPt(rr(f.s0, f.s1)); fxPart(p.x + rr(-1, 1), p.y + .15, p.z + rr(-1, 1), 0, rr(.2, .5), 0, .5, .06, .6, 1.2, 1.8, { drag: 1 }); }
    for (const m of G.mons) if (!m.fly && !m.under && envOn(m, f)) { m.soakU = G.t + 3; m.wetU = Math.max(m.wetU || 0, m.soakU); m.roadMul = (m.roadMul || 1) * 1.3; if (rnd() < dt * 4) fxPart(m.x + rr(-.3, .3), m.y + .1, m.z + rr(-.3, .3), rr(-.6, .6), rr(.8, 1.6), rr(-.6, .6), .4, .05, .6, 1.2, 1.8, { grav: 8 }); }
  }
  for (const z of ENV.zones) envZoneTick(z, dt, live);
  // Soaked monsters: a blue droplet over the head.
  if (live) for (const m of G.mons) if (m.soakU > G.t && !m.dead && !m.dark) { const y = m.y + m.hitH * 1.6 + .35 + .06 * Math.sin(G.t * 5 + m.x); FX.add.push(m.x, y, m.z, .34, .44, 0, 0, .5, 1.4, 3, 1, 0, 0, 0, 0); FX.add.push(m.x, y + .26, m.z, .16, .2, 0, 0, .5, 1.4, 3, .9, 0, 0, 0, 0); FX.add.push(m.x, m.y + .06, m.z, 1.1 * m.scale, 1.1 * m.scale, 0, 0, .3, .8, 1.8, .35, 4, 0, .52, 1); }
  envCardTick();
}
function envZoneTick(z, dt, live) {
  if (z.kind === 'stream') {
    const ice = z.state === 'ice';
    z.mesh.material.color.setRGB(ice ? .55 : .2, ice ? .78 : .3, ice ? 1.05 : .38); z.mesh.material.opacity = ice ? .78 : .7;
    if (!live) return;
    if (!ice) { z.t -= dt; if (rnd() < dt * 4) { const p = envPt(rr(z.s0, z.s1)); fxPart(p.x + rr(-1, 1), p.y + .1, p.z + rr(-1, 1), 0, rr(.3, .6), 0, .5, .05, 1, 1.2, 1.4, { drag: 1 }); } if (z.t <= 0) { z.state = 'ice'; const p = envPt((z.s0 + z.s1) / 2); UI.floatText(p.x, p.y + 1.5, p.z, QZ.L('河面再次結冰', 'The stream freezes again'), '#bfe4ff', 0, 0); } }
    else if (rnd() < dt * 2) { const p = envPt(rr(z.s0, z.s1)); FX.add.push(p.x + rr(-1, 1), p.y + .15, p.z + rr(-1, 1), .3, .3, 0, 0, 1.6, 2, 2.6, .8, 0, 0, 0, 0); }
    for (const m of G.mons) if (!m.fly && !m.under && envOn(m, z)) { if (ice) m.roadMul = (m.roadMul || 1) * 1.3; else { m.roadMul = (m.roadMul || 1) * .55; m.soakU = G.t + 2; m.wetU = Math.max(m.wetU || 0, m.soakU); } }
  } else if (z.kind === 'dust') {
    const on = !(z.clear > 0);
    for (const p of z.puffs) { const a = on ? .55 + .12 * Math.sin(G.t * .8 + p[4]) : .06; FX.alpha.push(p[0] + Math.sin(G.t * .4 + p[4]) * .5, p[1], p[2] + Math.cos(G.t * .3 + p[4]) * .5, p[3] * 2.3, p[3] * 1.6, 0, 0, .95, .76, .5, a, 0, 0, 0, 0); }
    z.mesh.material.opacity = on ? .35 : .08;
    if (on && rnd() < dt * 12) { const p = z.puffs[Math.floor(rnd() * z.puffs.length)]; fxSmoke(p[0], p[1] - .3, p[2], rr(.6, 1.4), rr(-.1, .2), rr(-.3, .3), rr(1.5, 2.5), rr(.8, 1.3), 1, .9, .72, .48, .45, { drag: .3 }); }
    if (!live) return;
    if (z.clear > 0) z.clear -= dt;
    z.chk -= dt; if (z.chk <= 0) { z.chk = .5; const c = envPt((z.s0 + z.s1) / 2), gale = G.towers.find(t => t.alive && t.state === 'active' && !(t.down > 0) && ELEM[t.kind] === 'wind' && dist2(t.x, t.z, c.x, c.z) < (towerRange(t.kind, t.lvl) + 2.5) ** 2);
      if (gale) { if (!(z.clear > 0)) { UI.floatText(c.x, c.y + 2, c.z, QZ.L('風吹散了沙塵！', 'The gale clears the dust!'), '#c8f0d0', 0, 1); for (const p of z.puffs) fxSmoke(p[0], p[1], p[2], (c.x - gale.x) * .4, .4, (c.z - gale.z) * .4, 1.4, 1.2, 1.2, .78, .62, .4, .5, { drag: .6 }); } z.clear = 15; } }
    for (const m of G.mons) {
      const inside = on && !m.dead && !m.dying && !m.def.boss && envOn(m, z);
      if (inside) { m.dark = true; m.dustIn = 1; if (!m.fly) m.roadMul = (m.roadMul || 1) * .65; if (rnd() < dt * 2) fxPart(m.x, m.y + .3, m.z, rr(-.4, .4), .4, rr(-.4, .4), .6, .08, .7, .55, .35, { drag: 1 }); }
      else if (m.dustIn) { m.dustIn = 0; if (!isDarkNow()) m.dark = false; }
    }
  } else if (z.kind === 'oil') {
    const c = z.state === 'fire' ? [.12, .04, .02] : z.state === 'spent' ? [.12, .1, .09] : [.03, .025, .03]; z.mesh.material.color.setRGB(c[0], c[1], c[2]); z.mesh.material.opacity = z.state === 'spent' ? .4 : .85;
    if (!live) return;
    if (z.state === 'slick') { for (let s = z.s0 + .4, k = 0; s < z.s1; s += .9, k++) { const p = envPt(s), o = ((k * 5) % 3 - 1) * .5, f = .5 + .5 * Math.sin(G.t * 1.7 + k * 2.1); FX.add.push(p.x - G.B.tz[p.i] * o, p.y + .07, p.z + G.B.tx[p.i] * o, .9, .9, 0, 0, .5 + .6 * f, .3, 1.1 - .5 * f, .22, 4, 0, .52, 1); } for (const m of G.mons) if (!m.fly && !m.under && envOn(m, z)) m.roadMul = (m.roadMul || 1) * 1.2; }
    else if (z.state === 'fire') {
      z.t -= dt; z.burnT = (z.burnT || 0) + dt;
      for (let k = 0; k < 3; k++) if (rnd() < dt * 20) { const p = envPt(rr(z.s0, z.s1)), a = rr(-ROAD_HALF, ROAD_HALF); fxPart(p.x + a * -G.B.tz[p.i], p.y + .1, p.z + a * G.B.tx[p.i], rr(-.2, .2), rr(1, 2.4), rr(-.2, .2), rr(.4, .8), rr(.08, .16), 2.8, 1.1, .25, { drag: 1, rise: .5 }); }
      if (rnd() < dt * 3) { const p = envPt(rr(z.s0, z.s1)); fxSmoke(p.x, p.y + 1, p.z, 0, rr(.8, 1.4), 0, rr(1.5, 2.5), .6, 1.2, .2, .18, .17, .4, { rise: .3 }); }
      for (let s = z.s0 + .3, k = 0; s < z.s1; s += .8, k++) { const p = envPt(s), f = .6 + .4 * Math.sin(G.t * 9 + k * 1.3); FX.add.push(p.x, p.y + .08, p.z, 2.6, 2.6, 0, 0, 2.8, 1, .25, .65 * f * Math.min(1, z.t / 2), 4, 0, .52, 1); if (rnd() < dt * 9) addFlameBurst(p); }
      const bd = 22 * (1 + .27 * G.level);
      for (const m of G.mons) if (!m.fly && !m.under && envOn(m, z) && m.elite !== 'warded') { m.burnT = Math.max(m.burnT || 0, 2.5); m.burnD = Math.max(m.burnD || 0, bd); }
      if (z.burnT > 4 && !z.scorched) { z.scorched = true; envScorch(z); }
      if (z.t <= 0) { z.state = 'spent'; z.t = 25; }
    } else { z.t -= dt; if (z.t <= 0) { z.state = 'slick'; const p = envPt((z.s0 + z.s1) / 2); UI.floatText(p.x, p.y + 1.5, p.z, QZ.L('油又滲出來了', 'The oil seeps back'), '#c8b8a0', 0, 0); } }
  }
}
// The burning oil reaches the nearest tower within 5.5 of the stretch: 40% slower reload for 12 s.
const addFlameBurst = p => { for (let i = 0; i < 3; i++) fxPart(p.x + rr(-.9, .9), p.y + .15, p.z + rr(-.9, .9), rr(-.2, .2), rr(1.4, 3), rr(-.2, .2), rr(.3, .6), rr(.14, .26), 2.8, rr(.8, 1.4), .2, { drag: 1, rise: .6 }); };
function envScorch(z) {
  let best = null, bd = 5.5 * 5.5;
  for (const t of G.towers) { if (!t.alive || t.state !== 'active') continue; for (let s = z.s0; s <= z.s1; s += 1) { const p = envPt(s), d = dist2(p.x, p.z, t.x, t.z); if (d < bd) { bd = d; best = t; } } }
  if (!best) return;
  best.hexT = Math.max(best.hexT || 0, 12); best.hexF = Math.max(best.hexT > 12 ? best.hexF || 0 : 0, .4); best.hexC = [2.6, 1, .3]; z.scorchN = (z.scorchN || 0) + 1;
  fxEmbers(best.x, best.y + 1, best.z, 30, 1); UI.floatText(best.x, best.y + towerTop(best) + 1.2, best.z, QZ.L('烤焦了！攻速 -40%', 'Scorched! -40% speed'), '#ff9a50', 0, 1);
  UI.banner(QZ.L('油火燒到一座塔！', 'The oil fire scorched a tower!'), 2.2, true);
}
function envMeltAt(x, z, r) {
  for (const q of ENV.zones) if (q.kind === 'stream' && q.state === 'ice') for (let s = q.s0; s <= q.s1; s += 1) { const p = envPt(s); if (dist2(p.x, p.z, x, z) < r * r) { envMelt(q); break; } }
}
function envMelt(z) {
  z.state = 'slush'; z.t = 30; const p = envPt((z.s0 + z.s1) / 2);
  for (let s = z.s0; s <= z.s1; s += 1) { const q = envPt(s); fxSmoke(q.x, q.y + .4, q.z, 0, rr(.6, 1.2), 0, rr(1, 1.8), .6, 1.2, 1.6, 1.7, 1.8, .35, { drag: .6, rise: .3 }); }
  sfx('ignite', p.x, p.z, .7, .3); UI.banner(QZ.L('冰河融化：怪物減速、泡水！', 'The stream melts: monsters slowed and soaked!'), 2.4, false);
}
function envIgnite(z) {
  z.state = 'fire'; z.t = 12; z.burnT = 0; z.scorched = false; const p = envPt((z.s0 + z.s1) / 2);
  fxPillar(p.x, p.y, p.z, [2.8, 1, .3], 4, .7, 1.2); lightFlash(p.x, p.y + 1.5, p.z, 0xff8030, 1200, .5, 20); sfx('whoomp', p.x, p.z, 1, .4);
  UI.banner(QZ.L('油漬著火了：路過的怪物燃燒！', 'The oil ignites: monsters crossing it burn!'), 2.4, false);
}
// Tower hits that change the map: fire melts the stream and lights the oil (77-combo.js react, wrapped).
{
  const r0 = react;
  react = function (m, dmg, kind, tower) {
    const mul = r0(m, dmg, kind, tower);
    if (tower && ENV.zones.length && !m.fly && ELEM[tower.kind] === 'fire') for (const z of ENV.zones) if (envOn(m, z)) { if (z.kind === 'stream' && z.state === 'ice') envMelt(z); else if (z.kind === 'oil' && z.state === 'slick') envIgnite(z); }
    return mul;
  };
}

// ---- The AI commander ----
// It braces a threatened tower most of the time, keeps a flood when two shock or ice towers cover it
// (machinesAI in 89-machines.js asks envKeepFlood), and builds a gale tower to clear a dust bank.
function envKeepFlood(q) {
  const f = ENV.floods.find(o => o.q === q); if (!f) return false;
  const c = envPt((f.s0 + f.s1) / 2);
  return G.towers.filter(t => t.alive && t.state === 'active' && (ELEM[t.kind] === 'shock' || ELEM[t.kind] === 'ice') && dist2(t.x, t.z, c.x, c.z) < (towerRange(t.kind, t.lvl) + 2) ** 2).length >= 2;
}
function envAI(dt) {
  ENV.aiT -= dt; if (ENV.aiT > 0 || QZ.on || UI.playerActive() || G.phase !== 'play') return; ENV.aiT = .5;
  const w = ENV.warn; if (w && w.brace && w.T - w.t > .8) { if (w.aiNo === undefined) w.aiNo = rnd() < .25; if (!w.aiNo) runMachine(w.brace); }
}
function envAIOpts(opts, towers, empty) {
  for (const z of ENV.zones) {
    // A fire tower (the archer) covering a frozen stream or an oil slick, so it gets melted or lit.
    if ((z.kind === 'stream' || z.kind === 'oil') && towers.length >= 1) {
      const c = envPt((z.s0 + z.s1) / 2), r = TOWER.archer.range[0];
      if (!towers.some(t => ELEM[t.kind] === 'fire' && dist2(t.x, t.z, c.x, c.z) < (towerRange(t.kind, t.lvl) + 1) ** 2))
        for (const pad of empty) { const d = Math.sqrt(dist2(pad.x, pad.z, c.x, c.z)); if (d < r) opts.push({ sc: 2 - d * .08, cost: tcost('archer', 0), act: 'build', kind: 'archer', pad }); }
    }
    if (z.kind !== 'dust' || towers.length < 3 || towers.some(t => ELEM[t.kind] === 'wind')) continue;
    const c = envPt((z.s0 + z.s1) / 2);
    for (const pad of empty) { const d = Math.sqrt(dist2(pad.x, pad.z, c.x, c.z)); if (d < TOWER.gale.range[0] + 2) opts.push({ sc: 2.2 - d * .1, cost: tcost('gale', 0), act: 'build', kind: 'gale', pad }); }
  }
}

// ---- First-encounter cards (same look as INTRO in 89m-materials.js) ----
const ENV_CARD = {
  env_hazard: ['skull', '災害會選邊', 'Hazards pick a side', '綠圈：災害會落在路上打怪物。紅圈：塔有危險，點「加固」並答題就能保住它。', 'Green ring: the hazard lands on the road and hits monsters. Red ring: a tower is in danger; click "Brace" and answer to save it.'],
  env_flood: ['hourglass', '洪水', 'Flood', '洪水淹到低地和路上：泡水的怪物（頭上有水滴）走得快、火系傷害減半，但電系 ×1.6 並連鎖更遠，冰凍時間加倍。可以開動抽水機排水，或者用電塔和冰塔反擊。', 'The flood covers low ground and the road. Soaked monsters (droplet over the head) move faster and take half fire damage, but shock does x1.6 and chains further, and ice holds twice as long. Run the pump, or fight back with shock and ice.'],
  env_stream: ['frost', '冰河', 'Frozen stream', '結冰的路段令怪物快 30%。用火系打中冰上的怪物，冰會融成泥水 30 秒：怪物慢 45% 而且泡水。', 'The frozen stretch makes monsters 30% faster. Hit a monster on it with fire and it melts to slush for 30 s: monsters 45% slower, and soaked.'],
  env_dust: ['gale', '沙塵', 'Dust bank', '沙塵裏的怪物看不見、塔打不到，但走慢 35%（燃燒和中毒照樣生效）。在附近建風塔就能吹散沙塵。', 'Monsters in the dust are hidden from towers but 35% slower (burning and poison still work). A gale tower nearby blows the dust away.'],
  env_oil: ['bombard', '油漬', 'Oil slick', '怪物在黑色油漬上快 20%。用火系打中油上的怪物就會點燃 12 秒，路過的怪物都會燃燒；但 4 秒後火會燒到最近的塔，令它攻速 -40%。', 'Monsters are 20% faster on the black oil. A fire hit there ignites it for 12 s and every monster crossing burns, but after 4 s the fire scorches the nearest tower (-40% speed).'],
};
{
  const want0 = INTRO.want;
  INTRO.want = k => { if (k === 'pump') k = 'env_flood'; if (ENV_CARD[k]) { envCardWant(k); return; } return want0(k); };
}
const ENV_SEEN_KEY = 'cinderwatch.intro.environs.v1';
function envSeen() { if (!ENV.seen) { try { ENV.seen = JSON.parse(localStorage.getItem(ENV_SEEN_KEY) || '{}') || {}; } catch (e) { ENV.seen = {}; } } return ENV.seen; }
function envCardWant(k) { if (!envSeen()[k] && !ENV.cardQ.includes(k)) ENV.cardQ.push(k); }
function envCardTick() {
  if (ENV.cardEl || !ENV.cardQ.length || INTRO.open() || QZ.blocking() || QZ.inLobby() || G.phase !== 'play') return;
  if (typeof STI !== 'undefined' && STI.el) return;
  const k = ENV.cardQ.shift(), c = ENV_CARD[k], seen = envSeen(); if (seen[k]) return;
  seen[k] = Date.now(); try { localStorage.setItem(ENV_SEEN_KEY, JSON.stringify(seen)); } catch (e) {}
  const el = document.createElement('div'); el.className = 'cw-intro'; el.setAttribute('role', 'dialog'); el.style.zIndex = 60;
  el.innerHTML = '<canvas width="26" height="26" aria-hidden="true"></canvas><div><b></b><p></p><button type="button">' + QZ.L('明白', 'Got it') + '</button></div>';
  el.querySelector('b').textContent = QZ.L(c[1], c[2]); el.querySelector('p').textContent = QZ.L(c[3], c[4]);
  for (const ev of ['pointerdown', 'pointerup', 'touchstart', 'touchend', 'wheel']) el.addEventListener(ev, e => e.stopPropagation(), { passive: true });
  const cv = el.querySelector('canvas'), cx = cv.getContext('2d'), ic = PX.icons.includes(c[0]) ? c[0] : 'star', [iw, ih] = PX.iconSize(ic); cx.imageSmoothingEnabled = false; PX.icon(cx, ic, Math.round((26 - iw * 2) / 2), Math.round((26 - ih * 2) / 2), 2);
  const was = G.paused; G.paused = true; document.body.appendChild(el); ENV.cardEl = el; sfx('uiHover', CAM.x, CAM.z, .9);
  const close = () => { if (!el.parentNode) return; el.remove(); ENV.cardEl = null; G.paused = was; };
  el.querySelector('button').addEventListener('click', close); el.querySelector('button').focus({ preventScroll: true });
  el.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === 'Escape' || e.key === ' ') { e.preventDefault(); close(); } });
}
// Test and dev handle (like window.__cw in 90-main.js).
if (typeof window !== 'undefined') window.__cwEnv = { ENV, envTally, envFloor, envMelt, envIgnite, envKeepFlood, envLabels, runMachine: q => runMachine(q), useMachine: q => useMachine(q), SOAK, TOWER, ELEM, LAND_FEAT, INTRO, DEV, towerRange: (k, l) => towerRange(k, l), react: (...a) => react(...a), modHit: (...a) => modHit(...a), slowMonster: (...a) => slowMonster(...a), cdMul: t => cdMul(t) };
