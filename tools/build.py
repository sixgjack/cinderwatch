#!/usr/bin/env python3
import glob
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def three_classic():
    src = open(os.path.join(ROOT, 'vendor', 'three.module.min.js'), encoding='utf-8').read()
    i = src.rfind('export{')
    j = src.rfind('}')
    body, names = src[:i], src[i + 7:j]
    pairs = []
    for item in names.split(','):
        item = item.strip()
        if not item:
            continue
        if ' as ' in item:
            local, public = item.split(' as ')
            pairs.append('%s:%s' % (public.strip(), local.strip()))
        else:
            pairs.append('%s:%s' % (item, item))
    out = 'var THREE=(function(){' + body + '\nreturn {' + ','.join(pairs) + '};})();'
    assert '</script' not in out
    return out


# ---- Question packs (docs/QUESTION-PACKS.md) ----------------------------------------------------------
# One JSON file per pack in data/packs/<id>.json: metadata, its own topic list, and `questions` (or
# `include`: question files relative to the pack file, merged in order, a later file replacing the same id).
# The pack marked "embed": true (HKDSE ICT) goes into index.html as QBANK, so the page still works as a single
# file. Every other pack is written to packs/<id>.json next to each built index.html and fetched on demand.
# index.html only carries QPACKS, a small manifest: names, counts and topics.
PACK_DIR = os.path.join(ROOT, 'data', 'packs')
PACK_ID = re.compile(r'[a-z0-9][a-z0-9-]{1,39}')
TOPIC_CODE = re.compile(r'[A-Za-z0-9]{1,6}')


def legacy_questions():
    """The HKDSE ICT bank as it has always been built: data/questions.json, then data/questions-extra*.json."""
    files = [os.path.join(ROOT, 'data', 'questions.json')] + sorted(glob.glob(os.path.join(ROOT, 'data', 'questions-extra*.json')))
    return merge_files([f for f in files if os.path.exists(f)])


def merge_files(files):
    qs, by = [], {}
    for path in files:
        for q in json.load(open(path, encoding='utf-8'))['questions']:
            if q.get('id') in by: qs[by[q['id']]] = q
            else: by[q.get('id')] = len(qs); qs.append(q)
    return qs


def two(v, fallback=''):
    """{"zh", "en"} from a dict or a plain string (English falls back to Chinese)."""
    if isinstance(v, dict):
        zh = str(v.get('zh') or v.get('en') or fallback).strip(); en = str(v.get('en') or zh).strip()
        return {'zh': zh, 'en': en}
    v = str(v or fallback).strip()
    return {'zh': v, 'en': v}


def load_packs(errs=None):
    """Every pack in data/packs, embedded pack first. Problems go to `errs` (a list) as teacher-readable lines;
    a pack with problems is left out. Without data/packs the legacy ICT bank is the only pack."""
    errs = [] if errs is None else errs
    paths = sorted(glob.glob(os.path.join(PACK_DIR, '*.json')))
    if not paths:
        return [{'id': 'hkdse-ict', 'name': two({'zh': 'HKDSE ICT', 'en': 'HKDSE ICT'}), 'embed': True, 'topics': [], 'questions': legacy_questions(), 'path': ''}]
    packs = []
    for path in paths:
        f = os.path.relpath(path, ROOT); bad = len(errs)
        try: p = json.load(open(path, encoding='utf-8'))
        except Exception as e: errs.append('%s: not valid JSON (%s). Check for a missing comma or quote near that line.' % (f, e)); continue
        if not isinstance(p, dict): errs.append(f + ': the file must be one JSON object { ... }'); continue
        pid = p.get('id')
        if not isinstance(pid, str) or not PACK_ID.fullmatch(pid): errs.append(f + ': "id" must be 2-40 lowercase letters, digits or -, e.g. "s2-maths"'); continue
        if os.path.basename(path) != pid + '.json': errs.append('%s: the file name must be the pack id: %s.json' % (f, pid))
        if not isinstance(p.get('name'), (dict, str)) or not two(p.get('name'))['zh']: errs.append(f + ': "name" is missing, e.g. {"zh": "中一數學", "en": "S1 Maths"}')
        if 'include' in p:
            if not isinstance(p['include'], list): errs.append(f + ': "include" must be a list of file names'); continue
            files = []
            for pat in p['include']:
                got = sorted(glob.glob(os.path.join(os.path.dirname(path), pat)))
                if not got: errs.append('%s: "include" %r matches no file' % (f, pat))
                files += [g for g in got if g not in files]
            try: qs = merge_files(files)
            except Exception as e: errs.append('%s: an included file could not be read (%s)' % (f, e)); continue
        else:
            qs = p.get('questions')
            if not isinstance(qs, list) or not qs: errs.append(f + ': "questions" must be a non-empty list [ {...}, {...} ]'); continue
        topics, codes = [], set()
        for i, t in enumerate(p.get('topics') or []):
            code = t.get('code') if isinstance(t, dict) else None
            if not isinstance(code, str) or not TOPIC_CODE.fullmatch(code): errs.append('%s: topic %d needs a "code" of 1-6 letters or digits, e.g. "A" or "T1"' % (f, i + 1)); continue
            if code in codes: errs.append('%s: topic code %r is listed twice' % (f, code)); continue
            codes.add(code)
            nm = two({'zh': t.get('zh'), 'en': t.get('en')}, code)
            topics.append({'code': code, 'short': two(t.get('short')) if t.get('short') else nm, 'zh': nm['zh'], 'en': nm['en']})
        if not topics: errs.append(f + ': "topics" must list at least one topic, e.g. [{"code": "A", "zh": "代數", "en": "Algebra"}]')
        for q in qs:
            if isinstance(q, dict) and q.get('t') not in codes and topics:
                errs.append('%s %s: topic "t" is %r but this pack only has topics %s' % (f, q.get('id'), q.get('t'), ', '.join(sorted(codes))))
        for t in topics:
            t['n'] = sum(1 for q in qs if isinstance(q, dict) and q.get('t') == t['code'])
        topics = [t for t in topics if t['n']]
        col = p.get('colour') or p.get('color') or ''
        meta = {'id': pid, 'name': two(p.get('name')), 'short': two(p.get('short') or p.get('name')), 'subject': two(p.get('subject')),
                'level': str(p.get('level') or ''), 'desc': two(p.get('description')), 'icon': str(p.get('icon') or 'star'),
                'colour': col if re.fullmatch(r'#[0-9a-fA-F]{3,6}', col) else '', 'sample': bool(p.get('sample')),
                'embed': bool(p.get('embed')), 'order': p.get('order') if isinstance(p.get('order'), (int, float)) else 50,
                'topics': topics, 'questions': qs, 'path': path}
        if len(errs) > bad: continue
        packs.append(meta)
    packs.sort(key=lambda p: (not p['embed'], p['order'], p['id']))
    emb = [p for p in packs if p['embed']]
    for p in emb[1:]: p['embed'] = False  # only one pack is embedded
    return packs


def manifest_entry(p, blob):
    e = {k: p[k] for k in ('id', 'name', 'short', 'subject', 'level', 'desc', 'icon', 'colour', 'sample', 'embed')}
    e['count'] = len(p['questions'])
    e['topics'] = [[t['code'], t['short']['zh'], t['zh'], t['short']['en'], t['en'], t['n']] for t in p['topics']]
    if blob is not None:
        e['file'] = 'packs/%s.json' % p['id']; e['v'] = hashlib.sha1(blob).hexdigest()[:10]; e['bytes'] = len(blob)
    return e


def pack_blob(p):
    data = {'id': p['id'], 'count': len(p['questions']), 'questions': p['questions']}
    return json.dumps(data, ensure_ascii=False, separators=(',', ':')).encode('utf-8')


def js_const(name, data):
    return 'const %s = %s;\n' % (name, json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))


def qbank(packs, blobs):
    emb = next((p for p in packs if p['embed']), None)
    data = {'pack': emb['id'] if emb else '', 'count': len(emb['questions']) if emb else 0, 'questions': emb['questions'] if emb else []}
    man = {'default': emb['id'] if emb else '', 'packs': [manifest_entry(p, blobs.get(p['id'])) for p in packs]}
    return js_const('QBANK', data) + js_const('QPACKS', man)


def qbank_open():
    # Open Day mode (src/89w-openday.js): the primary-level bank from tools/openday_questions.py. It is
    # embedded on its own as QBANK_OPEN and never merged into QBANK, so normal runs never ask these.
    path = os.path.join(ROOT, 'data', 'openday-questions.json')
    data = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {'questions': []}
    js = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return 'const QBANK_OPEN = ' + js + ';\n'


def game(packs, blobs):
    parts = [qbank(packs, blobs), qbank_open()]
    for path in sorted(glob.glob(os.path.join(ROOT, 'src', '*.js'))):
        parts.append(open(path, encoding='utf-8').read())
    code = "(function(){\n'use strict';\n" + '\n'.join(parts) + '\n})();'
    assert '</script' not in code
    return code


def write_packs(folder, blobs):
    """packs/<id>.json next to a built index.html; stale pack files there are removed."""
    d = os.path.join(folder, 'packs'); os.makedirs(d, exist_ok=True)
    for old in glob.glob(os.path.join(d, '*.json')):
        if os.path.basename(old)[:-5] not in blobs: os.remove(old)
    for pid, blob in blobs.items():
        path = os.path.join(d, pid + '.json')
        if not os.path.exists(path) or open(path, 'rb').read() != blob:
            with open(path, 'wb') as f: f.write(blob)


def main():
    errs = []
    packs = load_packs(errs)
    for e in errs: print('WARNING: ' + e)
    if errs: print('WARNING: the pack(s) above were left out of the build. Run python3 tools/check_questions.py for details.')
    blobs = {p['id']: pack_blob(p) for p in packs if not p['embed']}
    shell = open(os.path.join(ROOT, 'src', 'shell.html'), encoding='utf-8').read()
    html = shell.replace('/*__THREE__*/', three_classic()).replace('/*__GAME__*/', game(packs, blobs))
    outs = [os.path.join(ROOT, 'index.html')] + sys.argv[1:]
    for out in outs:
        with open(out, 'w', encoding='utf-8') as f:
            f.write(html)
        if blobs: write_packs(os.path.dirname(os.path.abspath(out)), blobs)
    print('built %d bytes -> %s' % (len(html), ', '.join(outs)))
    for p in packs:
        print('  pack %-24s %5d questions  %s' % (p['id'], len(p['questions']), 'embedded in index.html' if p['embed'] else 'packs/%s.json (%d bytes)' % (p['id'], len(blobs[p['id']]))))


if __name__ == '__main__':
    main()
