#!/usr/bin/env python3
"""Check question files before they go into the build.

  python3 tools/check_questions.py                    check every data/questions*.json
  python3 tools/check_questions.py data/x.json        check one file (ids are still checked against all files)
  python3 tools/check_questions.py data/packs/p.json  check one question pack (docs/QUESTION-PACKS.md); with no file
                                                      named, every pack in data/packs is checked too
  python3 tools/check_questions.py --list C           print the English stems already in the bank for topic C
  python3 tools/check_questions.py --stats            count questions per topic and per file
  python3 tools/check_questions.py --preview data/x.json OUTDIR
                                                      render every fig to OUTDIR/<id>[-lang].png as the game shows it

Exit code 1 and one line per problem when anything is wrong.

Question shape (see tools/workbook_questions.py):
  {id, t, d, k, tags, zh: {s, x, o?, fig?}, en: {s, x, o?, fig?}, a, yn?, fig?}
  k 'm': o = 2-5 options in both languages, a = index of the right one.
  k 'f': a = list of accepted answers (compared case-insensitively, spaces ignored).
  fig (optional): an inline SVG diagram shown under the stem. Put it at the top level when the labels
  are language-neutral, or in zh/en when the labels differ.
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOPICS = {'A', 'B', 'C', 'D', 'E', 'EA', 'EB', 'EC'}
# 'P' = the primary-level Open Day bank (data/openday-questions.json, tools/openday_questions.py). It is checked
# only when named on the command line and is never part of the HKDSE bank.
TOPICS_OPEN = {'P'}
SVG_BAD = re.compile(r'<script|<foreignObject|<iframe|<image|<use\b|\bon[a-z]+\s*=|href\s*=|javascript:|url\s*\(|@import|<style', re.I)


def files():
    return sorted(glob.glob(os.path.join(ROOT, 'data', 'questions*.json')))


def load(path):
    return json.load(open(path, encoding='utf-8'))


def check_svg(where, svg, errs):
    if not isinstance(svg, str) or not svg.lstrip().startswith('<svg') or not svg.rstrip().endswith('</svg>'):
        errs.append(where + ': fig must be one <svg ...>...</svg> string'); return
    if 'viewBox' not in svg: errs.append(where + ': fig needs a viewBox')
    if re.search(r'<svg[^>]*\s(width|height)\s*=', svg): errs.append(where + ': fig must not set width/height on <svg> (CSS sizes it)')
    if SVG_BAD.search(svg): errs.append(where + ': fig uses a forbidden element or attribute (' + SVG_BAD.search(svg).group(0) + ')')
    if len(svg) > 9000: errs.append(where + ': fig is %d bytes, keep it under 9000' % len(svg))
    if svg.count('<') != svg.count('>'): errs.append(where + ': fig has unbalanced < >')


def check_q(q, where, errs, topics=None, need_en=True):
    w = where + ' ' + str(q.get('id'))
    if not isinstance(q.get('id'), str) or not re.fullmatch(r'[a-z0-9][a-z0-9-]*', q['id'] or ''): errs.append(w + ': id must be lowercase letters, digits and -')
    topics = topics or (TOPICS_OPEN if 'openday' in where else TOPICS)
    if q.get('t') not in topics: errs.append(w + ': t (the topic code) must be one of ' + ','.join(sorted(topics)))
    if q.get('d') not in (1, 2, 3): errs.append(w + ': d must be 1, 2 or 3')
    if q.get('k') not in ('m', 'f'): errs.append(w + ': k must be m or f')
    if not isinstance(q.get('tags'), list) or not q['tags']: errs.append(w + ': tags must be a non-empty list')
    for lang in ('zh', 'en'):
        L = q.get(lang)
        if lang == 'en' and L is None and not need_en: continue  # packs: Chinese only is fine, the game falls back to it
        if not isinstance(L, dict): errs.append(w + ': missing ' + lang); continue
        for f in ('s', 'x'):
            if not isinstance(L.get(f), str) or not L[f].strip(): errs.append(w + ': ' + lang + '.' + f + ' is empty')
            elif L[f].count('```') % 2: errs.append(w + ': ' + lang + '.' + f + ' has an unclosed ``` block')
        if 'fig' in L: check_svg(w + ' ' + lang, L['fig'], errs)
    if 'fig' in q: check_svg(w, q['fig'], errs)
    if q.get('k') == 'm':
        zo, eo = (q.get('zh') or {}).get('o'), (q.get('en') or {}).get('o')
        if eo is None and not need_en and q.get('en') is None: eo = zo
        if not isinstance(zo, list) or not isinstance(eo, list) or len(zo) != len(eo) or not 2 <= len(zo) <= 5:
            errs.append(w + ': zh.o and en.o must be lists of 2-5 options of the same length')
        elif not isinstance(q.get('a'), int) or not 0 <= q['a'] < len(zo):
            errs.append(w + ': a must be the index of the right option (0 = the first option, 1 = the second, ...)')
        else:
            for lang, o in (('zh', zo), ('en', eo)):
                if any(not isinstance(x, str) or not x.strip() for x in o): errs.append(w + ': empty option in ' + lang)
                if len(set(o)) != len(o): errs.append(w + ': duplicate options in ' + lang)
    elif q.get('k') == 'f':
        a = q.get('a')
        if not isinstance(a, list) or not a or any(not isinstance(x, str) or not x.strip() for x in a): errs.append(w + ': a must be a non-empty list of accepted answers')


def build_module():
    # tools/build.py owns the pack loader; load it by path (python3 -I does not put tools/ on sys.path).
    import importlib.util
    spec = importlib.util.spec_from_file_location('cw_build', os.path.join(ROOT, 'tools', 'build.py'))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


def check_packs(want, errs):
    """Question packs in data/packs: the pack fields (via build.load_packs), every question against the pack's
    own topic codes, and question ids unique across all packs. `want`: pack files to report on (None = all)."""
    b = build_module()
    perrs = []
    packs = b.load_packs(perrs)
    bad_files = set()
    for e in perrs:
        f = e.split(':', 1)[0].split(' ', 1)[0]
        bad_files.add(os.path.abspath(os.path.join(ROOT, f)))
        if ': topic "t" is' in e: continue  # check_q below reports the same question with the allowed codes
        if want is None or os.path.abspath(os.path.join(ROOT, f)) in want: errs.append(e)
    # Packs that failed to load are still read raw so their questions are checked and their ids reserved.
    raw = []
    for path in sorted(glob.glob(os.path.join(b.PACK_DIR, '*.json'))):
        ok = next((p for p in packs if p['path'] == path), None)
        if ok: raw.append((path, ok['questions'], {t['code'] for t in ok['topics']} or None, ok['embed'])); continue
        try: d = load(path)
        except Exception: continue
        if isinstance(d, dict) and isinstance(d.get('questions'), list):
            raw.append((path, d['questions'], {t.get('code') for t in d.get('topics') or [] if isinstance(t, dict)} or None, False))
    owner = {}
    for path, qs, codes, emb in raw:
        for q in qs:
            if isinstance(q, dict): owner.setdefault(q.get('id'), []).append(path)
    for path, qs, codes, emb in raw:
        name = os.path.relpath(path, ROOT); mine = want is None or path in want
        if not emb and mine:
            ids = set()
            for i, q in enumerate(qs):
                if not isinstance(q, dict): errs.append('%s question %d: each question must be an object { ... }' % (name, i + 1)); continue
                if q.get('id') in ids: errs.append('%s %s: this id is used twice in the pack; give each question its own id' % (name, q.get('id')))
                ids.add(q.get('id'))
                check_q(q, name, errs, topics=codes or {'(none listed)'}, need_en=False)
        if not mine: continue
        for q in qs:
            qid = q.get('id') if isinstance(q, dict) else None
            other = [o for o in owner.get(qid, []) if o != path]
            if other and (want is not None or other[0] < path):
                errs.append('%s %s: this id is already used in %s; ids must be unique across all packs (player progress is kept by id)' % (name, qid, os.path.relpath(other[0], ROOT)))
    return packs


def main(argv):
    if '--list' in argv:
        t = argv[argv.index('--list') + 1].upper()
        for p in files():
            for q in load(p)['questions']:
                if q['t'] == t: print(q['id'], '|', ' '.join(q['en']['s'].split())[:140])
        return 0
    if '--preview' in argv:
        import subprocess
        i = argv.index('--preview'); src, out = argv[i + 1], argv[i + 2]; os.makedirs(out, exist_ok=True); n = 0
        for q in load(src)['questions']:
            for suf, svg in (('', q.get('fig')), ('-zh', q['zh'].get('fig')), ('-en', q['en'].get('fig'))):
                if not svg: continue
                svg = svg.replace('currentColor', '#e8dcc4').replace('<svg', '<svg width="560"', 1)
                png = os.path.join(out, q['id'] + suf + '.png')
                subprocess.run(['rsvg-convert', '-b', '#0a0c12', '-o', png], input=svg.encode('utf-8'), check=True); n += 1
        print('%d figure(s) written to %s' % (n, out)); return 0
    if '--stats' in argv:
        for p in files():
            qs = load(p)['questions']; by = {}
            for q in qs: by[q['t']] = by.get(q['t'], 0) + 1
            print(os.path.basename(p), len(qs), dict(sorted(by.items())), 'figs:', sum(1 for q in qs if 'fig' in q or 'fig' in q['zh'] or 'fig' in q['en']))
        return 0
    named = [os.path.abspath(a) for a in argv if not a.startswith('-')]
    pack_dir = os.path.join(ROOT, 'data', 'packs') + os.sep
    want_packs = [p for p in named if p.startswith(pack_dir)]
    want = [p for p in named if not p.startswith(pack_dir)] or ([] if want_packs else files())
    errs, seen = [], {}
    packs = None
    if want_packs or not named:
        for p in want_packs:
            if not os.path.exists(p): errs.append(os.path.relpath(p, ROOT) + ': no such file')
        packs = check_packs(set(want_packs) if want_packs else None, errs)
    # The original bank (questions.json) may be overridden by id from an extra file; extra files must not clash with each other.
    for p in files():
        try: d = load(p)
        except Exception as e: errs.append(os.path.basename(p) + ': not valid JSON: ' + str(e)); continue
        for q in d.get('questions', []):
            if p.endswith('questions.json'): continue
            if q.get('id') in seen and seen[q['id']] != p: errs.append(os.path.basename(p) + ' ' + str(q.get('id')) + ': id also used in ' + os.path.basename(seen[q['id']]))
            seen.setdefault(q.get('id'), p)
    for p in want:
        if not os.path.exists(p): errs.append(p + ': no such file'); continue
        try: d = load(p)
        except Exception as e: errs.append(os.path.basename(p) + ': not valid JSON: ' + str(e)); continue
        if not isinstance(d, dict) or not isinstance(d.get('questions'), list): errs.append(os.path.basename(p) + ': top level must be {"source", "count", "questions": [...]}'); continue
        if d.get('count') != len(d['questions']): errs.append(os.path.basename(p) + ': count is %s but there are %d questions' % (d.get('count'), len(d['questions'])))
        ids = set()
        for q in d['questions']:
            if q.get('id') in ids: errs.append(os.path.basename(p) + ' ' + str(q.get('id')) + ': duplicate id in this file')
            ids.add(q.get('id'))
            check_q(q, os.path.basename(p), errs)
    errs = list(dict.fromkeys(errs))
    for e in errs: print(e)
    done = [os.path.basename(p) for p in want] + [os.path.relpath(p, ROOT) for p in want_packs]
    if packs is not None and not want_packs: done.append('%d pack(s) in data/packs: %s' % (len(packs), ', '.join('%s (%d)' % (p['id'], len(p['questions'])) for p in packs)))
    print(('%d problem(s)' % len(errs)) if errs else 'ok: ' + ', '.join(done))
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
