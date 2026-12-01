
// Developer mode: a panel for checking every land, monster, weather, hazard and tower by hand.
// Turn it on with #dev=1 in the address (remembered on this device; #dev=0 turns it off), then press
// ` (backtick) or the DEV button. Runs played in dev mode never reach the leaderboard.
const DEV = (() => {
  let on = false;
  try { if (HASH.dev === '1') localStorage.setItem('cinderwatch.dev', '1'); if (HASH.dev === '0') localStorage.removeItem('cinderwatch.dev'); on = localStorage.getItem('cinderwatch.dev') === '1'; } catch (e) { on = HASH.dev === '1'; }
  return { on, skipQ: false, god: false, el: null };
})();
function devInit() {
  if (!DEV.on || DEV.el) return;
  const st = document.createElement('style');
  st.textContent = '#devp{position:fixed;right:8px;top:64px;z-index:60;font:12px/1.35 system-ui,sans-serif;color:#eadfc8}' +
    '#devp .dv-t{background:#7a2a14;color:#fff;border:1px solid #ff8a3c;border-radius:4px;padding:3px 8px;font-weight:700;cursor:pointer;float:right}' +
    '#devp .dv-b{clear:both;margin-top:4px;width:250px;max-height:calc(100vh - 160px);overflow:auto;background:rgba(14,14,22,.94);border:1px solid #8a6a3a;border-radius:6px;padding:6px 8px}' +
    '#devp h4{margin:8px 0 3px;font-size:11px;color:#e8b04a;text-transform:uppercase;letter-spacing:.06em}#devp h4:first-child{margin-top:0}' +
    '#devp button.d{background:#262230;color:#eadfc8;border:1px solid #4a4236;border-radius:3px;padding:2px 6px;margin:0 3px 3px 0;cursor:pointer;font:inherit}#devp button.d:hover{border-color:#e8b04a}#devp button.d.on{background:#5a3a14;border-color:#e8b04a}' +
    '#devp select,#devp input{background:#1a1822;color:#eadfc8;border:1px solid #4a4236;border-radius:3px;font:inherit;padding:1px 3px;margin:0 3px 3px 0;max-width:150px}#devp .dv-s{font:11px/1.4 ui-monospace,monospace;color:#9fd0ff;white-space:pre-wrap;margin:0}';
  document.head.appendChild(st);
  const opt = (arr) => arr.map(([v, l]) => '<option value="' + v + '">' + l + '</option>').join('');
  const lands = BIOMES.map(b => [b.key, (DUNGEON.indexOf(b.key) + 1 || '-') + '. ' + QZ.land(b)]);
  const mons = Object.keys(MON).filter(k => !MON[k].boss).sort().map(k => [k, QZ.mname(k) + ' (' + k + ')']);
  const bosses = Object.keys(MON).filter(k => MON[k].boss).map(k => [k, '★ ' + QZ.mname(k)]);
  const wx = Object.keys(WEATHER).map(k => [k, WEATHER[k].zh + ' ' + WEATHER[k].en]);
  const b = (id, l) => '<button class="d" data-d="' + id + '">' + l + '</button>';
  const el = DEV.el = document.createElement('div'); el.id = 'devp';
  el.innerHTML = '<button class="dv-t" title="` key">DEV</button><div class="dv-b" hidden>' +
    '<pre class="dv-s"></pre>' +
    '<h4>Land</h4><select id="dv-land">' + opt(lands) + '</select>' + b('land', 'Go') +
    '<h4>Run</h4>' + b('gold', '+1000 gold') + b('lives', 'Full lives') + b('god', 'God mode') + b('skipq', 'No questions') + '<br>' + b('sp1', '1x') + b('sp2', '2x') + b('sp4', '4x') + b('sp8', '8x') + b('pause', 'Pause') +
    '<h4>Waves</h4>' + b('next', 'Next wave') + b('bosswave', 'Boss wave') + b('kill', 'Kill all') + b('clear', 'Win floor') +
    '<h4>Spawn</h4><select id="dv-mon">' + opt(bosses.concat(mons)) + '</select><input id="dv-n" type="number" min="1" max="40" value="3" style="width:42px">' + b('spawn', 'Spawn') + '<br>' + b('thief', 'Gold thief') + b('elite', 'Elite') +
    '<h4>Weather / hazard</h4><select id="dv-wx">' + opt(wx) + '</select>' + b('wx', 'Set') + b('hazard', 'Hazard now') +
    '<h4>Towers</h4>' + b('buildall', 'Build every kind') + b('max', 'Max all') + b('ult', 'Ultimates ready') + b('repair', 'Repair all') + b('sellall', 'Sell all') +
    '<h4>Boss / misc</h4>' + b('expose', 'Expose boss') + b('react', 'Reaction test') + b('tut', 'Replay tutorial') + b('lobby', 'Lobby') +
    '</div>';
  document.body.appendChild(el);
  for (const ev of ['pointerdown', 'pointermove', 'pointerup', 'touchstart', 'touchmove', 'touchend', 'wheel', 'dblclick', 'contextmenu', 'keydown']) el.addEventListener(ev, e => e.stopPropagation(), { passive: true });
  const body = el.querySelector('.dv-b'), stat = el.querySelector('.dv-s');
  const toggle = () => { body.hidden = !body.hidden; };
  el.querySelector('.dv-t').addEventListener('click', toggle);
  window.addEventListener('keydown', e => { if (e.key === '`') { toggle(); e.preventDefault(); } });
  el.addEventListener('click', e => { const t = e.target.closest('button.d'); if (t) { devAct(t.dataset.d, t); } });
  setInterval(() => {
    if (DEV.god && G.lives < G.maxLives) G.lives = G.maxLives;
    if (body.hidden || !G.B) return;
    const boss = G.mons.find(m => m.def.boss && !m.dead);
    stat.textContent = G.B.bio.key + ' · floor ' + (G.level + 1) + ' · wave ' + waveNumber() + ' (' + G.k + '/5)\n' + G.phase + (G.spawning ? ' spawning' : ' next ' + Math.max(0, G.nextIn).toFixed(1)) + ' · ' + G.speed + 'x\n' +
      'gold ' + Math.floor(G.gold) + ' · lives ' + G.lives + ' · mons ' + G.mons.filter(m => !m.dead).length + (boss ? ' · boss ' + Math.round(boss.hp) : '') + '\n' +
      'weather ' + WX_STATE.kind + ' · hazard in ' + Math.max(0, WX_STATE.hz).toFixed(0) + 's · reactions ' + RX.n;
    for (const [id, v] of [['god', DEV.god], ['skipq', DEV.skipQ], ['pause', G.paused], ['sp1', G.speed === 1], ['sp2', G.speed === 2], ['sp4', G.speed === 4], ['sp8', G.speed === 8]]) { const x = el.querySelector('[data-d=' + id + ']'); if (x) x.classList.toggle('on', !!v); }
  }, 250);
}
function devAct(d) {
  const play = G.phase === 'play', lv = 1 + .27 * G.level, el = DEV.el, val = id => el.querySelector('#' + id).value;
  const alive = () => G.towers.filter(t => t.alive);
  if (d === 'land') { const key = val('dv-land'), i = BIOMES.findIndex(b => b.key === key); if (newCampaign(i) && QZ.on) G.level = Math.max(0, DUNGEON.indexOf(key)); }
  else if (d === 'gold') { G.gold += 1000; UI.goldShown = G.gold; }
  else if (d === 'lives') G.lives = G.maxLives;
  else if (d === 'god') DEV.god = !DEV.god;
  else if (d === 'skipq') DEV.skipQ = !DEV.skipQ;
  else if (/^sp\d$/.test(d)) { G.speed = +d.slice(2); G.paused = false; }
  else if (d === 'pause') G.paused = !G.paused;
  else if (d === 'next') { if (play && !G.spawning) G.nextIn = .01; }
  else if (d === 'bosswave') { if (play && !G.spawning) { G.k = 4; G.nextIn = .01; } }
  else if (d === 'kill') { for (const m of G.mons) if (!m.dead && m.hp > 0) { m.under = false; m.eth = false; hitMonster(m, 1e9, 'blast', 0, 0, null); } }
  else if (d === 'clear') { if (play) { for (const m of G.mons) if (!m.dead) removeMonster(m); G.queue = []; G.spawning = false; setPhase('clear'); } }
  else if (d === 'spawn') { if (!play) return; const ty = val('dv-mon'), n = clamp(+val('dv-n') || 1, 1, 40); for (let i = 0; i < n; i++) spawnMonster(ty, { hpMul: lv * (MON[ty].boss ? 1 + .4 * G.level : 1), s: .7 + i * .35 }); }
  else if (d === 'thief') { if (play) spawnMonster('thief', { hpMul: 1 + .3 * G.level }); }
  else if (d === 'elite') { if (play) { const m = spawnMonster('skel', { hpMul: lv }); const ks = Object.keys(ELITE); makeElite(m, ks[Math.floor(rnd() * ks.length)]); } }
  else if (d === 'wx') setLandWeather(val('dv-wx'));
  else if (d === 'hazard') { if (!HAZARD[G.B.bio.key]) return; if (alive().length < 2) { devAct('buildall'); } if (!G.mons.length) devAct('next'); WX_STATE.warn = null; WX_STATE.hz = 0; }
  else if (d === 'buildall') { if (!play) return; const pads = G.B.pads.filter(p => !p.tower), have = new Set(alive().map(t => t.kind)); let i = 0; for (const k of ALL_KINDS) { if (have.has(k)) continue; const p = pads[i++]; if (!p) break; G.gold += tcost(k, 0); buildTower(p, k, false); } UI.goldShown = G.gold; }
  else if (d === 'max') { for (const t of alive()) if (t.state === 'active' && t.lvl < TOWER_MAX) { t.lvl = TOWER_MAX - 1; t.upgrade(); } }
  else if (d === 'ult') { for (const t of alive()) t.ultT = 0; }
  else if (d === 'repair') { for (const t of alive()) { t.hp = towerMaxHp(t); t.down = 0; t.wreck = 0; } }
  else if (d === 'sellall') { for (const t of alive()) sellTower(t); }
  else if (d === 'expose') { WEAK.cd = 0; const bs = G.mons.find(m => m.def.boss && !m.dead && !m.dying); if (bs && !exposeBoss()) bs.weakT = WEAK.T; }
  else if (d === 'react') { if (play) { setLandWeather('rain', true); for (let i = 0; i < 6; i++) spawnMonster('skel', { hpMul: lv * 3, s: .7 + i * .3 }); } }
  else if (d === 'tut') TUT.reset();
  else if (d === 'lobby') QZ.openLobby();
}
window.addEventListener('load', () => setTimeout(devInit, 300));
