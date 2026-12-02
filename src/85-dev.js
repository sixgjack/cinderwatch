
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
    '<h4>Boss / misc</h4>' + b('expose', 'Expose boss') + b('react', 'Reaction test') + b('tut', 'Replay tutorial') + b('lobby', 'Lobby') + b('ember', '+100 ember') + b('mats', '+3 materials, +10 charms') + b('intro', 'Replay intro cards') + b('nova', 'Nova ready') +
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
  else if (d === 'ember') BEACON.give(100);
  else if (d === 'mats') { for (const k of MAT_KEYS) G.mats[k] += 3; META.D.charms += 10; metaSave(); }
  else if (d === 'intro') INTRO.reset();
  else if (d === 'nova') NOVA.cd = 0;
}
window.addEventListener('load', () => setTimeout(devInit, 300));

// Dev-only clip recorder (used to make the lobby montage, media/montage.webm). Renders frame by frame
// at 30 fps, draws a caption, and encodes VP8 with WebCodecs; returns the chunks as base64 records
// [u32 ms][u8 key][u32 len][data] for tools/mux_montage.py to pack into a WebM.
if (DEV.on) window.__rec = async (o) => {
  const c = window.__cw, w = ms => new Promise(r => setTimeout(r, ms)), dp = document.getElementById('devp'); if (dp) dp.style.display = 'none';
  for (let i = 0; i < (o.pre || 0); i++) c.tick(1 / 20, false);
  if (o.setup) o.setup(c);
  G.paused = true; CAM.man = true; CAM.mzoom = o.zoom || 1.6;
  const focus = () => { if (o.focus === 'beacon') return [G.B.beacon.x, G.B.beacon.z]; const ms = G.mons.filter(m => !m.dead && m.vis && !m.tun); if (o.focus === 'boss') { const b = ms.find(m => m.def.boss); if (b) return [b.x, b.z]; } if (!ms.length) return [G.B.beacon.x * .5, G.B.beacon.z * .5]; let x = 0, z = 0; for (const m of ms) { x += m.x; z += m.z; } return [x / ms.length, z / ms.length]; };
  { const f = focus(); CAM.mx = f[0]; CAM.mz = f[1]; }
  const W = 960, H = 540, cv = new OffscreenCanvas(W, H), x = cv.getContext('2d'), chunks = [], N = o.frames || 120;
  const enc = new VideoEncoder({ output: ch => { const b = new Uint8Array(ch.byteLength); ch.copyTo(b); chunks.push([Math.round(ch.timestamp / 1000), ch.type === 'key' ? 1 : 0, b]); }, error: e => console.error(e) });
  enc.configure({ codec: 'vp8', width: W, height: H, bitrate: o.bitrate || 1400000, framerate: 30 });
  for (let i = 0; i < N; i++) {
    if (o.at && o.at[i]) o.at[i](c);
    const f = focus(); CAM.mx = clamp(lerp(CAM.mx, f[0], .04), -17, 17); CAM.mz = clamp(lerp(CAM.mz, f[1], .04), -17, 17);
    c.tick(1 / 30, true); x.drawImage(R.canvas, 0, 0, W, H);
    const g = x.createLinearGradient(0, H - 110, 0, H); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.75)'); x.fillStyle = g; x.fillRect(0, H - 110, W, 110);
    x.globalAlpha = Math.max(0, Math.min(1, (i - 6) / 10, (N - 4 - i) / 8)); x.fillStyle = '#ffd27a'; x.font = '700 30px "Noto Sans CJK TC","Noto Sans TC",sans-serif'; x.fillText(o.cap[0], 36, H - 52); x.fillStyle = '#e8dcc0'; x.font = '500 18px sans-serif'; x.fillText(o.cap[1], 38, H - 24); x.globalAlpha = 1;
    const a = Math.min(1, i / 8, (N - 1 - i) / 8); if (a < 1) { x.fillStyle = 'rgba(0,0,0,' + (1 - Math.max(0, a)) + ')'; x.fillRect(0, 0, W, H); }
    const vf = new VideoFrame(cv, { timestamp: i * 33333 }); enc.encode(vf, { keyFrame: i % 60 === 0 }); vf.close();
    while (enc.encodeQueueSize > 6) await w(4);
  }
  await enc.flush(); G.paused = false; CAM.man = false;
  let total = 0; for (const ch of chunks) total += 9 + ch[2].length;
  const out = new Uint8Array(total), dv = new DataView(out.buffer); let p = 0;
  for (const [ts, k, b] of chunks) { dv.setUint32(p, ts); dv.setUint8(p + 4, k); dv.setUint32(p + 5, b.length); out.set(b, p + 9); p += 9 + b.length; }
  let s = ''; for (let i = 0; i < out.length; i += 0x8000) s += String.fromCharCode.apply(null, out.subarray(i, i + 0x8000));
  return btoa(s);
};
