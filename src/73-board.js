
// Leaderboard and player names, talking to server/app.py on the same origin (api/...). The game works
// the same without it: on a plain static host every call fails, LB.online turns false and the lobby says so.
// Scores go up as one snapshot per run; the server keeps the highest value of each field for that run.
const LB = (() => {
  const KEY = 'cinderwatch.player.v1', QKEY = 'cinderwatch.scoreq.v1', GAP_MS = 15000;
  let P = null, online = null, runId = null, last = '', lastT = -1e9, pend = null, queue = [];
  try { const j = JSON.parse(localStorage.getItem(KEY) || 'null'); if (j && typeof j.name === 'string' && typeof j.token === 'string') P = j; } catch (e) {}
  try { const q = JSON.parse(localStorage.getItem(QKEY) || '[]'); if (Array.isArray(q)) queue = q.slice(-20); } catch (e) {}
  const persist = () => { try { if (P) localStorage.setItem(KEY, JSON.stringify(P)); else localStorage.removeItem(KEY); } catch (e) {} };
  const persistQ = () => { try { localStorage.setItem(QKEY, JSON.stringify(queue)); } catch (e) {} };

  async function call(path, body, auth) {
    const o = { method: body ? 'POST' : 'GET', headers: {} };
    if (body) { o.headers['Content-Type'] = 'application/json'; o.body = JSON.stringify(body); }
    if (auth && P) o.headers.Authorization = 'Bearer ' + P.token;
    const ctl = typeof AbortController !== 'undefined' ? new AbortController() : null, t = ctl && setTimeout(() => ctl.abort(), 8000);
    if (ctl) o.signal = ctl.signal;
    let r, j;
    try { r = await fetch('api/' + path, o); j = await r.json().catch(() => null); }
    catch (e) { online = false; const x = new Error('offline'); x.code = 'offline'; throw x; }
    finally { if (t) clearTimeout(t); }
    if (!j) { online = false; const x = new Error('offline'); x.code = 'offline'; throw x; }
    online = true;
    if (!r.ok) { const x = new Error(j.error || 'http'); x.code = j.error || 'http'; x.status = r.status; if (r.status === 401 && auth && path !== 'login') signOut(); throw x; }
    return j;
  }
  function signedIn(j) { P = { name: j.name, token: j.token }; persist(); flush(); return P; }
  function signOut() { P = null; persist(); }

  async function ping() { try { await call('health'); } catch (e) {} if (online && P) { try { const j = await call('me', null, true); if (P) { P.name = j.name; persist(); } } catch (e) {} } if (online) flush(); return online; }
  const register = async (name, pin) => signedIn(await call('register', { name, pin }));
  const login = async (name, pin) => signedIn(await call('login', { name, pin }));

  async function send(s) {
    try { await call('score', s, true); }
    catch (e) { if (e.code === 'offline' || e.code === 'slow') { queue = queue.filter(q => q.run !== s.run).concat([s]).slice(-20); persistQ(); } }
  }
  let flushing = false;
  async function flush() {
    if (flushing || !P || !queue.length) return; flushing = true;
    try { while (queue.length && P) { const s = queue[0]; await call('score', s, true); queue.shift(); persistQ(); } } catch (e) {} finally { flushing = false; }
  }
  function newRun() { runId = Date.now().toString(36) + Math.random().toString(36).slice(2, 8); last = ''; pend = null; lastT = -1e9; }
  // Called every frame with the run so far. Sends when something changed, at most every GAP_MS,
  // and at once when `now` is set (end of a run, leaving for the lobby).
  function report(snap, now) {
    if (!P || !runId) return;
    const k = JSON.stringify(snap); if (k === last) return;
    const t = performance.now();
    if (!now && t - lastT < GAP_MS) { pend = snap; return; }
    last = k; lastT = t; pend = null; send(Object.assign({ run: runId }, snap));
  }
  const board = by => call('board?by=' + by + '&limit=50', null, !!P);

  return { get player() { return P; }, get online() { return online; }, ping, register, login, signOut, newRun, report, board, flush };
})();
