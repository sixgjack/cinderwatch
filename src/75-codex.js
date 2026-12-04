
// The codex: every monster, boss, tower and elite trait. An entry stays hidden until the student
// meets it in a learning run (monsters, elites) or builds it (towers). Its portrait is a crop of the
// real battlefield, taken the first time that monster or tower stands in clear view.
const CODEX = (() => {
  const KEY = 'cinderwatch.codex.v1', IKEY = 'cinderwatch.codex.img.v1';
  const D = { seen: {}, first: {}, kills: {}, built: {} };
  let IMG = {};
  const want = [], tries = {}, fresh = [];
  let cool = 0;
  try { const j = JSON.parse(localStorage.getItem(KEY) || 'null'); if (j) for (const k in D) if (j[k] && typeof j[k] === 'object') D[k] = j[k]; } catch (e) {}
  try { IMG = JSON.parse(localStorage.getItem(IKEY) || '{}') || {}; } catch (e) { IMG = {}; }
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(D)); } catch (e) {} };
  const saveImg = () => { try { localStorage.setItem(IKEY, JSON.stringify(IMG)); } catch (e) {} };
  for (const k in D.seen) if (!IMG[k] && !k.startsWith('e:')) want.push(k);

  const on = () => typeof QZ !== 'undefined' && QZ.on;
  function saw(key) {
    if (!on() || D.seen[key]) return;
    D.seen[key] = Date.now(); D.first[key] = G.level + 1; save();
    if (!IMG[key] && !key.startsWith('e:')) want.push(key);
    fresh.push(key);
  }
  function slew(type) { if (!on()) return; D.kills[type] = (D.kills[type] || 0) + 1; if (!(G.slain % 10)) save(); }
  function built(kind) { if (!on()) return; D.built[kind] = (D.built[kind] || 0) + 1; saw('t:' + kind); save(); }
  function reset() { for (const k in D) D[k] = {}; IMG = {}; want.length = 0; fresh.length = 0; save(); saveImg(); }

  // Portrait capture. Runs right after the frame is drawn, while the WebGL buffer still holds it.
  const pc = document.createElement('canvas'); pc.width = pc.height = 72;
  const px = pc.getContext('2d', { willReadFrequently: true });
  function boxFor(x, y0, y1, z, k) {
    const cv = R.canvas, s = cv.width / (R.dw || cv.width), a = UI.proj(x, y0, z), b = UI.proj(x, y1, z);
    const h = Math.abs(a.y - b.y) * s, size = clamp(h * k, cv.height * .045, cv.height * .34), cx = (a.x + b.x) / 2 * s, cy = (a.y + b.y) / 2 * s;
    const sx = cx - size / 2, sy = cy - size / 2, top = (R.hudTop || 0) * s + 4;
    if (sx < 2 || sy < top || sx + size > cv.width - 2 || sy + size > cv.height - 2) return null;
    return [sx, sy, size];
  }
  function snap(key, box) {
    px.save(); px.fillStyle = '#05060a'; px.fillRect(0, 0, 72, 72); px.imageSmoothingEnabled = true; px.imageSmoothingQuality = 'high';
    try { px.filter = 'brightness(1.18) saturate(1.08)'; } catch (e) {}
    try { px.drawImage(R.canvas, box[0], box[1], box[2], box[2], 0, 0, 72, 72); } catch (e) { px.restore(); return false; }
    px.restore();
    const d = px.getImageData(0, 0, 72, 72).data; let sum = 0; for (let i = 0; i < d.length; i += 16) sum += d[i] + d[i + 1] + d[i + 2];
    if (sum / (d.length / 16) < 30) return false;
    IMG[key] = pc.toDataURL('image/jpeg', .88); saveImg(); return true;
  }
  // A close-up: for one hidden frame the camera zooms in on the subject so the portrait has real
  // detail, then the normal view is drawn again before the browser shows anything.
  function closeUp(key, x, y0, y1, z, k) {
    const cv = R.canvas, s = cv.width / (R.dw || cv.width), a = UI.proj(x, y0, z), b = UI.proj(x, y1, z), h = Math.abs(a.y - b.y) * s;
    if (h < 1) return false;
    const keep = { x: CAM.x, y: CAM.y, z: CAM.z, zoom: CAM.zoom, man: CAM.man, mx: CAM.mx, mz: CAM.mz, mzoom: CAM.mzoom };
    CAM.man = false; CAM.x = x; CAM.z = z; CAM.y = (y0 + y1) / 2; CAM.zoom = clamp(CAM.zoom * cv.height * .3 / (h * k / 1.6), CAM.zoom, 7);
    let ok = false;
    try { applyCamera(); renderFrame(); const box = boxFor(x, y0, y1, z, k); ok = !!box && snap(key, box); }
    finally { Object.assign(CAM, keep); applyCamera(); renderFrame(); }
    return ok;
  }
  function capture() {
    if (!want.length || !G.B || G.phase !== 'play' || !R.canvas) return;
    cool -= R.frameDt || .016; if (cool > 0) return; cool = .25;
    const key = want[0], kind = key.slice(0, 1), id = key.slice(2), n = tries[key] = (tries[key] || 0) + 1, strict = n < 40;
    let shot = null;
    if (kind === 'm') {
      for (const m of G.mons) {
        if (m.type !== id || m.dead || !m.vis || m.dying || m.flash > .05 || (m.def.ghost && m.eth)) continue;
        if (strict && !m.def.boss && G.mons.some(o => o !== m && !o.dead && Math.abs(o.x - m.x) + Math.abs(o.z - m.z) < 1.1)) continue;
        const y0 = m.y - (m.fly ? .35 : .05), y1 = m.y + m.def.top * m.scale / m.def.scale;
        if (boxFor(m.x, y0, y1, m.z, 1)) { shot = [m.x, y0, y1, m.z, m.def.boss ? 1.3 : 1.8]; break; }
      }
    } else if (kind === 't') {
      for (const t of G.towers) {
        if (t.kind !== id || !t.alive || t.state !== 'active') continue;
        const y0 = t.y - .3, y1 = t.y + towerTop(t) + .6;
        if (boxFor(t.x, y0, y1, t.z, 1)) { shot = [t.x, y0, y1, t.z, 1.7]; break; }
      }
    }
    if (shot && closeUp(key, ...shot)) { want.shift(); return; }
    want.push(want.shift());
  }
  // Lists in codex order. Bosses are ordered by the dungeon floor that first sends them.
  const MONS = ['skel', 'rat', 'thief', 'bat', 'ghoul', 'slime', 'slimelet', 'spider', 'scarab', 'knight', 'wolf', 'bomber', 'wraith', 'toad', 'wisp', 'drummer', 'burrower', 'skulker', 'gargoyle', 'imp', 'tusk', 'riftfox', 'necro', 'shaman', 'bearer', 'mummy', 'bloater', 'ram', 'brute', 'golem', 'brood'].filter(k => MON[k]);
  const bossFloor = {};
  for (let f = 0; f < DUNGEON.length * 2; f++) { const b = BIOMES.find(x => x.key === DUNGEON[f % DUNGEON.length]); if (!b) continue; const t = b.boss[Math.floor(f / DUNGEON.length) % b.boss.length]; if (bossFloor[t] === undefined) bossFloor[t] = f + 1; }
  const BOSSES = Object.keys(MON).filter(k => MON[k].boss).sort((a, b) => (bossFloor[a] || 99) - (bossFloor[b] || 99));
  // The first floor where a monster can turn up (the same rule as waveMenu).
  const SPLIT_FROM = { slimelet: 'slime', scarab: 'mummy' };
  function firstFloor(ty) {
    for (let f = 0; f < DUNGEON.length; f++) {
      const bio = BIOMES.find(x => x.key === DUNGEON[f]), r = ROSTER[ty];
      if (!bio || !r) continue;
      const mul = bio.mobs[ty] === undefined ? 1 : bio.mobs[ty], un = Math.min(r[4], bio.early[ty] || 99), wt = r[5] ? r[5] * mul : (bio.mobs[ty] || 0);
      if (wt > 0 && f * 5 + 5 >= un) return f + 1;
    }
    return SPLIT_FROM[ty] ? firstFloor(SPLIT_FROM[ty]) : 0;
  }

  return {
    saw, slew, built, reset, capture, firstFloor, bossFloor, MONS, BOSSES,
    has: k => !!D.seen[k], img: k => IMG[k] || null, kills: t => D.kills[t] || 0, builds: k => D.built[k] || 0, firstSeen: k => D.first[k] || 0,
    count() { const all = MONS.map(k => 'm:' + k).concat(BOSSES.map(k => 'm:' + k), ALL_KINDS.map(k => 't:' + k), ELITE_KEYS.map(k => 'e:' + k)); return [all.filter(k => D.seen[k]).length, all.length]; },
    takeFresh() { return fresh.splice(0); },
    _D: D, _want: want,
  };
})();
