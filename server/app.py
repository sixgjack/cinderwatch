#!/usr/bin/env python3
"""Cinderwatch server: serves index.html and a small leaderboard API. Python standard library only.

    python3 server/app.py                      # serve on 0.0.0.0:8080 (CW_HOST, CW_PORT, CW_DB, CW_ROOT)
    python3 server/app.py --list               # moderation, run on the machine that holds the database
    python3 server/app.py --hide NAME | --unhide NAME | --rename OLD NEW | --delete NAME | --reset-pin NAME

API (JSON, same origin):
    GET  /api/health
    GET  /packs/<id>.json            question packs written by tools/build.py (fetched by the game on demand)
    POST /api/register {name, pin}   -> {name, token}
    POST /api/login    {name, pin}   -> {name, token}
    GET  /api/me                     (Authorization: Bearer <token>) -> {name}
    POST /api/score    {run, floor, wave, right, asked, streak}  (Bearer) -> {ok}
    GET  /api/board?by=floor|right|streak&limit=50  (Bearer optional) -> {rows, me, players}

Names are public nicknames. Only a PBKDF2 hash of the PIN and a SHA-256 hash of each token are stored.
"""
import argparse, hashlib, hmac, http.server, json, os, re, secrets, sqlite3, sys, threading, time, unicodedata
from urllib.parse import urlparse, parse_qs

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get('CW_ROOT') or os.path.dirname(HERE)
DB_PATH = os.environ.get('CW_DB') or os.path.join(ROOT, 'var', 'leaderboard.sqlite')
HOST = os.environ.get('CW_HOST', '0.0.0.0')
PORT = int(os.environ.get('CW_PORT', '8080'))
ITER = 120_000
MAX_BODY = 2048

# Rude or misleading names. Checked as substrings of the folded name (lower case, no spaces, - or _).
BLOCK = [
    'fuck', 'fuk', 'shit', 'bitch', 'cunt', 'pussy', 'nigg', 'fag', 'rape', 'porn', 'sex', 'slut', 'whore',
    'asshole', 'bastard', 'retard', 'hitler', 'nazi', 'kys', 'diu', 'on9', 'chi9', 'hai9', 'lun9', 'kan9',
    '屌', '撚', '閪', '柒', '鳩', '𨳒', '𨶙', '仆街', '冚家', '戇', '頂你', '去死', '白痴', '智障', '廢柴', '妓', '強姦', '色情', '性交',
    'admin', 'teacher', 'moderator', 'system', '老師', '管理', '校長', '系統',
]
NAME_RE = re.compile(r'^[\w㐀-鿿豈-﫿 \-]+$')

lock = threading.Lock()
db = None


def open_db():
    global db
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    db = sqlite3.connect(DB_PATH, check_same_thread=False, isolation_level=None)
    db.execute('PRAGMA journal_mode=WAL')
    db.executescript('''
      CREATE TABLE IF NOT EXISTS players (id INTEGER PRIMARY KEY, name TEXT NOT NULL, nkey TEXT NOT NULL UNIQUE,
        salt BLOB NOT NULL, pin BLOB NOT NULL, token TEXT UNIQUE, created INTEGER NOT NULL, hidden INTEGER NOT NULL DEFAULT 0);
      CREATE TABLE IF NOT EXISTS runs (pid INTEGER NOT NULL REFERENCES players(id) ON DELETE CASCADE, run TEXT NOT NULL,
        floor INTEGER NOT NULL, wave INTEGER NOT NULL, right INTEGER NOT NULL, asked INTEGER NOT NULL, streak INTEGER NOT NULL,
        at INTEGER NOT NULL, PRIMARY KEY (pid, run));
    ''')
    return db


def clean_name(raw):
    s = re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', str(raw or ''))).strip()
    return s


def name_key(s):
    return re.sub(r'[\s_\-]+', '', s.casefold())


def check_name(s):
    if not (2 <= len(s) <= 12) or not NAME_RE.match(s) or not name_key(s):
        return 'name_bad'
    k = name_key(s)
    if any(b in k for b in BLOCK):
        return 'name_rude'
    return None


def hash_pin(pin, salt):
    return hashlib.pbkdf2_hmac('sha256', pin.encode(), salt, ITER)


def tok_hash(t):
    return hashlib.sha256(t.encode()).hexdigest()


# In-memory rate limits. A whole school can share one public IP, so per-IP limits are generous and
# wrong PINs are counted per name instead.
hits = {}


def limited(key, n, window):
    now = time.time()
    q = [t for t in hits.get(key, []) if now - t < window]
    if len(q) >= n:
        hits[key] = q
        return True
    q.append(now)
    hits[key] = q
    if len(hits) > 20000:
        for k in list(hits)[:5000]:
            hits.pop(k, None)
    return False


def player_by_token(h):
    a = h.headers.get('Authorization', '')
    if not a.startswith('Bearer '):
        return None
    return db.execute('SELECT id, name, hidden FROM players WHERE token = ?', (tok_hash(a[7:].strip()),)).fetchone()


def issue_token(pid):
    t = secrets.token_urlsafe(24)
    db.execute('UPDATE players SET token = ? WHERE id = ?', (tok_hash(t), pid))
    return t


def board(by, limit, me_id):
    if by == 'right':
        q = '''SELECT p.id, p.name, SUM(r.right) v, SUM(r.asked) a, MIN(r.at) t FROM runs r JOIN players p ON p.id = r.pid
               WHERE p.hidden = 0 GROUP BY p.id HAVING v > 0 ORDER BY v DESC, t ASC'''
        rows = [{'id': i, 'name': n, 'value': v, 'acc': round(v * 100 / a) if a else 0} for i, n, v, a, t in db.execute(q)]
    elif by == 'streak':
        q = '''SELECT p.id, p.name, MAX(r.streak) v, MIN(r.at) t FROM runs r JOIN players p ON p.id = r.pid
               WHERE p.hidden = 0 GROUP BY p.id HAVING v > 0 ORDER BY v DESC, t ASC'''
        rows = [{'id': i, 'name': n, 'value': v} for i, n, v, t in db.execute(q)]
    else:
        q = '''SELECT id, name, floor, wave FROM (SELECT p.id, p.name, r.floor, r.wave, r.at,
                 ROW_NUMBER() OVER (PARTITION BY r.pid ORDER BY r.floor DESC, r.wave DESC, r.at ASC) n
               FROM runs r JOIN players p ON p.id = r.pid WHERE p.hidden = 0) WHERE n = 1 ORDER BY floor DESC, wave DESC, at ASC'''
        rows = [{'id': i, 'name': n, 'value': f, 'wave': w} for i, n, f, w in db.execute(q)]
    rank, prev = 0, None
    for i, r in enumerate(rows):
        key = (r['value'], r.get('wave'))
        if key != prev:
            rank, prev = i + 1, key
        r['rank'] = rank
    me = next((dict(r) for r in rows if r['id'] == me_id), None)
    out = []
    for r in rows[:limit]:
        r = dict(r)
        r['me'] = r.pop('id') == me_id
        out.append(r)
    if me:
        me.pop('id')
    return {'by': by, 'rows': out, 'me': me, 'players': len(rows)}


def as_int(v, lo, hi):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise ValueError
    v = int(v)
    if v < lo or v > hi:
        raise ValueError
    return v


class H(http.server.BaseHTTPRequestHandler):
    server_version = 'Cinderwatch'
    sys_version = ''

    def log_message(self, fmt, *args):
        if os.environ.get('CW_LOG'):
            super().log_message(fmt, *args)

    def ip(self):
        return (self.headers.get('CF-Connecting-IP') or (self.headers.get('X-Forwarded-For') or '').split(',')[0].strip()
                or self.client_address[0])

    def send(self, code, body, ctype='application/json; charset=utf-8', extra=None):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store' if ctype.startswith('application/json') else 'no-cache')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'same-origin')
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(data)

    def err(self, code, what):
        self.send(code, {'error': what})

    def do_HEAD(self):
        self.do_GET()

    # Lobby media (the gameplay montage): plain files from <root>/media, with byte ranges for <video>.
    MEDIA = {'.webm': 'video/webm', '.mp4': 'video/mp4', '.jpg': 'image/jpeg', '.png': 'image/png'}

    def media(self, name):
        ext = os.path.splitext(name)[1].lower()
        if not re.fullmatch(r'[A-Za-z0-9_-]{1,40}\.[a-z0-9]{2,4}', name) or ext not in self.MEDIA:
            return self.err(404, 'not_found')
        path = os.path.join(ROOT, 'media', name)
        try:
            size = os.path.getsize(path)
            f = open(path, 'rb')
        except OSError:
            return self.err(404, 'not_found')
        with f:
            start, end, code = 0, size - 1, 200
            m = re.fullmatch(r'bytes=(\d*)-(\d*)', self.headers.get('Range') or '')
            if m and (m.group(1) or m.group(2)):
                if m.group(1):
                    start = int(m.group(1)); end = min(size - 1, int(m.group(2))) if m.group(2) else size - 1
                else:
                    start = max(0, size - int(m.group(2)))
                if start > end or start >= size:
                    self.send_response(416); self.send_header('Content-Range', 'bytes */%d' % size); self.end_headers(); return
                code = 206
            f.seek(start); body = f.read(end - start + 1)
        self.send_response(code)
        self.send_header('Content-Type', self.MEDIA[ext]); self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Content-Length', str(len(body))); self.send_header('Cache-Control', 'public, max-age=3600')
        if code == 206:
            self.send_header('Content-Range', 'bytes %d-%d/%d' % (start, end, size))
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(body)

    # Question packs (tools/build.py writes <root>/packs/<id>.json). The game asks for packs/<id>.json?v=<hash>,
    # so a new build gets a new URL and the browser may keep each version for a day; ETag answers re-checks.
    pack_cache = {}

    def pack(self, name):
        if not re.fullmatch(r'[a-z0-9][a-z0-9-]{1,39}\.json', name):
            return self.err(404, 'not_found')
        path = os.path.join(ROOT, 'packs', name)
        try:
            st = os.stat(path)
            hit = self.pack_cache.get(name)
            if not hit or hit[0] != (st.st_mtime_ns, st.st_size):
                with open(path, 'rb') as f:
                    body = f.read()
                hit = ((st.st_mtime_ns, st.st_size), body, '"%s"' % hashlib.sha1(body).hexdigest()[:16])
                self.pack_cache[name] = hit
        except OSError:
            return self.err(404, 'not_found')
        _, body, etag = hit
        fresh = etag in [t.strip() for t in (self.headers.get('If-None-Match') or '').split(',')]
        self.send_response(304 if fresh else 200)
        self.send_header('ETag', etag)
        self.send_header('Cache-Control', 'public, max-age=86400')
        self.send_header('X-Content-Type-Options', 'nosniff')
        if not fresh:
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        if not fresh and self.command != 'HEAD':
            self.wfile.write(body)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path.startswith('/packs/'):
            return self.pack(u.path[7:])
        if u.path in ('/', '/index.html'):
            try:
                with open(os.path.join(ROOT, 'index.html'), 'rb') as f:
                    return self.send(200, f.read(), 'text/html; charset=utf-8')
            except OSError:
                return self.err(500, 'no_build')
        if u.path.startswith('/media/'):
            return self.media(u.path[7:])
        if not u.path.startswith('/api/'):
            return self.err(404, 'not_found')
        ep = u.path[5:]
        if ep == 'health':
            return self.send(200, {'ok': True})
        with lock:
            me = player_by_token(self)
            if ep == 'me':
                return self.send(200, {'name': me[1]}) if me else self.err(401, 'auth')
            if ep == 'board':
                qs = parse_qs(u.query)
                by = (qs.get('by') or ['floor'])[0]
                if by not in ('floor', 'right', 'streak'):
                    by = 'floor'
                try:
                    limit = max(1, min(100, int((qs.get('limit') or ['50'])[0])))
                except ValueError:
                    limit = 50
                return self.send(200, board(by, limit, me[0] if me else None))
        return self.err(404, 'not_found')

    def do_POST(self):
        u = urlparse(self.path)
        if not u.path.startswith('/api/'):
            return self.err(404, 'not_found')
        ep = u.path[5:]
        try:
            n = int(self.headers.get('Content-Length') or 0)
            if n > MAX_BODY:
                return self.err(413, 'too_big')
            body = json.loads(self.rfile.read(n) or b'{}')
            if not isinstance(body, dict):
                raise ValueError
        except (ValueError, json.JSONDecodeError):
            return self.err(400, 'bad_json')
        ip = self.ip()
        if ep in ('register', 'login'):
            name, pin = clean_name(body.get('name')), str(body.get('pin') or '')
            if not re.fullmatch(r'\d{4,6}', pin):
                return self.err(400, 'pin_bad')
            if ep == 'register':
                bad = check_name(name)
                if bad:
                    return self.err(400, bad)
                if limited('reg:' + ip, 120, 600):
                    return self.err(429, 'slow')
                salt = secrets.token_bytes(16)
                ph = hash_pin(pin, salt)
                with lock:
                    try:
                        cur = db.execute('INSERT INTO players (name, nkey, salt, pin, created) VALUES (?, ?, ?, ?, ?)',
                                         (name, name_key(name), salt, ph, int(time.time())))
                    except sqlite3.IntegrityError:
                        return self.err(409, 'name_taken')
                    t = issue_token(cur.lastrowid)
                return self.send(200, {'name': name, 'token': t})
            k = name_key(name)
            if limited('pin:' + k, 8, 900):
                return self.err(429, 'locked')
            with lock:
                row = db.execute('SELECT id, name, salt, pin FROM players WHERE nkey = ?', (k,)).fetchone()
            if not row or not hmac.compare_digest(hash_pin(pin, row[2]), row[3]):
                return self.err(401, 'login_bad')
            hits.pop('pin:' + k, None)
            with lock:
                t = issue_token(row[0])
            return self.send(200, {'name': row[1], 'token': t})
        if ep == 'score':
            with lock:
                me = player_by_token(self)
            if not me:
                return self.err(401, 'auth')
            if limited('score:%d' % me[0], 30, 60):
                return self.err(429, 'slow')
            try:
                run = str(body.get('run') or '')
                if not re.fullmatch(r'[A-Za-z0-9]{6,24}', run):
                    raise ValueError
                floor = as_int(body.get('floor'), 1, 999)
                wave = as_int(body.get('wave'), 1, 99999)
                asked = as_int(body.get('asked'), 0, 9999)
                right = as_int(body.get('right'), 0, asked)
                streak = as_int(body.get('streak'), 0, right)
            except ValueError:
                return self.err(400, 'bad_score')
            with lock:
                db.execute('''INSERT INTO runs (pid, run, floor, wave, right, asked, streak, at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                              ON CONFLICT(pid, run) DO UPDATE SET floor = MAX(floor, excluded.floor), wave = MAX(wave, excluded.wave),
                              right = MAX(right, excluded.right), asked = MAX(asked, excluded.asked), streak = MAX(streak, excluded.streak),
                              at = excluded.at''', (me[0], run, floor, wave, right, asked, streak, int(time.time())))
            return self.send(200, {'ok': True})
        return self.err(404, 'not_found')


def admin(a):
    open_db()
    def find(name):
        row = db.execute('SELECT id, name FROM players WHERE nkey = ?', (name_key(clean_name(name)),)).fetchone()
        if not row:
            sys.exit('No player called %r' % name)
        return row
    if a.list:
        for i, n, h, c, runs, deep in db.execute('''SELECT p.id, p.name, p.hidden, p.created, COUNT(r.run), MAX(r.floor)
                                                     FROM players p LEFT JOIN runs r ON r.pid = p.id GROUP BY p.id ORDER BY p.created'''):
            print('%5d  %-14s %s runs=%d deepest=%s  %s' % (i, n, 'HIDDEN' if h else '      ', runs, deep or '-',
                                                              time.strftime('%Y-%m-%d %H:%M', time.localtime(c))))
    elif a.hide or a.unhide:
        i, n = find(a.hide or a.unhide)
        db.execute('UPDATE players SET hidden = ? WHERE id = ?', (1 if a.hide else 0, i))
        print(('Hid ' if a.hide else 'Unhid ') + n)
    elif a.rename:
        i, n = find(a.rename[0])
        new = clean_name(a.rename[1])
        bad = check_name(new)
        if bad:
            sys.exit('Cannot use that name: ' + bad)
        try:
            db.execute('UPDATE players SET name = ?, nkey = ? WHERE id = ?', (new, name_key(new), i))
        except sqlite3.IntegrityError:
            sys.exit('That name is taken')
        print('Renamed %s to %s' % (n, new))
    elif a.delete:
        i, n = find(a.delete)
        db.execute('DELETE FROM runs WHERE pid = ?', (i,))
        db.execute('DELETE FROM players WHERE id = ?', (i,))
        print('Deleted ' + n)
    elif a.reset_pin:
        i, n = find(a.reset_pin)
        pin = '%04d' % secrets.randbelow(10000)
        salt = secrets.token_bytes(16)
        db.execute('UPDATE players SET salt = ?, pin = ?, token = NULL WHERE id = ?', (salt, hash_pin(pin, salt), i))
        print('New PIN for %s: %s (their devices are signed out)' % (n, pin))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--list', action='store_true')
    p.add_argument('--hide')
    p.add_argument('--unhide')
    p.add_argument('--rename', nargs=2, metavar=('OLD', 'NEW'))
    p.add_argument('--delete')
    p.add_argument('--reset-pin')
    a = p.parse_args()
    if a.list or a.hide or a.unhide or a.rename or a.delete or a.reset_pin:
        return admin(a)
    open_db()
    srv = http.server.ThreadingHTTPServer((HOST, PORT), H)
    print('Cinderwatch on http://%s:%d  (db %s)' % (HOST, PORT, DB_PATH), flush=True)
    srv.serve_forever()


if __name__ == '__main__':
    main()
