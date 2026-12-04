#!/usr/bin/env python3
"""Turn a spreadsheet of questions (CSV or TSV, e.g. from Excel or Google Sheets) into a question pack.

  python3 tools/pack_from_csv.py QUESTIONS.csv --id s2-maths --name "中二數學|S2 Maths" \\
      --subject "數學|Maths" --level S2 [--icon star] [--colour "#7fc8ff"] [--sample] [--out data/packs/s2-maths.json]

Then check it and build:
  python3 tools/check_questions.py data/packs/s2-maths.json
  python3 tools/build.py

Columns (first row = headings, any order, English or Chinese headings, case does not matter):
  topic          課題        the topic name, e.g. 代數 (rows with the same name share a topic)
  topic_en       課題英文    optional English topic name
  difficulty     難度        1/2/3, or 易/中/難, or easy/medium/hard (empty = 1)
  question_zh    題目        the question in Chinese
  question_en    題目英文    optional; Chinese is used when empty
  a_zh .. d_zh   A .. D      options (2 to 4; leave C/D empty for 2-3 options)
  a_en .. d_en   A英文 ..    optional English options
  answer         答案        A/B/C/D for multiple choice. With no options it is a short-answer
                             question: write every accepted answer separated by |  e.g.  42|forty-two
  explanation_zh 解說        why the answer is right (shown after every answer)
  explanation_en 解說英文    optional
  id             編號        optional fixed id; otherwise one is made from the pack id and the question text
  tags           標籤        optional keywords separated by , or 、

When the output file already exists, its name, description, icon, colour and level are kept unless
you pass new ones on the command line; topics and questions are replaced from the spreadsheet.
Save Excel files as "CSV UTF-8 (Comma delimited)". Google Sheets: File > Download > CSV.
"""
import argparse, csv, hashlib, io, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ALIASES = {
    'topic': ['topic', '課題', '主題', '單元'], 'topic_en': ['topic_en', 'topic en', '課題英文', '課題(英文)', 'topic (english)'],
    'difficulty': ['difficulty', 'diff', '難度', '程度'], 'id': ['id', '編號'], 'tags': ['tags', 'tag', '標籤', '關鍵字'],
    'question_zh': ['question_zh', 'question zh', 'question', 'q', '題目', '題目中文', '問題'],
    'question_en': ['question_en', 'question en', '題目英文', '題目(英文)', 'question (english)'],
    'answer': ['answer', 'ans', '答案'],
    'explanation_zh': ['explanation_zh', 'explanation zh', 'explanation', '解說', '解釋', '解說中文'],
    'explanation_en': ['explanation_en', 'explanation en', '解說英文', '解釋英文', '解說(英文)', 'explanation (english)'],
}
for L in 'abcd':
    U = L.upper()
    ALIASES['%s_zh' % L] = ['%s_zh' % L, '%s zh' % L, L, 'option %s' % L, '選項%s' % U, '選項 %s' % U, U]
    ALIASES['%s_en' % L] = ['%s_en' % L, '%s en' % L, 'option %s en' % L, '選項%s英文' % U, '%s英文' % U]
DIFF = {'1': 1, '2': 2, '3': 3, '易': 1, '中': 2, '難': 3, 'easy': 1, 'medium': 2, 'hard': 3, '': 1}


def two(arg):
    if not arg: return None
    zh, _, en = arg.partition('|')
    return {'zh': zh.strip(), 'en': (en or zh).strip()}


def read_rows(path):
    raw = open(path, 'rb').read()
    for enc in ('utf-8-sig', 'utf-16', 'big5'):
        try: text = raw.decode(enc); break
        except UnicodeDecodeError: continue
    else: sys.exit('%s: could not read the file. Save it as "CSV UTF-8".' % path)
    first = text.split('\n', 1)[0]
    delim = '\t' if path.lower().endswith('.tsv') or first.count('\t') > first.count(',') else ','
    rows = list(csv.reader(io.StringIO(text), delimiter=delim))
    if not rows: sys.exit(path + ': the file is empty')
    head = [h.strip().lower() for h in rows[0]]
    col = {}
    for key, names in ALIASES.items():
        for n in names:
            if n.lower() in head: col[key] = head.index(n.lower()); break
    missing = [k for k in ('topic', 'question_zh', 'answer') if k not in col]
    if missing: sys.exit('%s: the first row must have the headings %s (found: %s)' % (path, ', '.join(missing), ', '.join(rows[0])))
    out = []
    for n, r in enumerate(rows[1:], start=2):
        if not any(c.strip() for c in r): continue
        out.append((n, {k: (r[i].strip() if i < len(r) else '') for k, i in col.items()}))
    return out


def convert(rows, pid):
    errs, topics, qs, ids = [], [], [], set()
    for n, r in rows:
        where = 'row %d' % n
        tname = r.get('topic', '')
        if not tname: errs.append(where + ': the topic is empty'); continue
        t = next((t for t in topics if t['zh'] == tname), None)
        if not t:
            t = {'code': 'T%d' % (len(topics) + 1), 'zh': tname, 'en': r.get('topic_en') or tname}; topics.append(t)
        elif r.get('topic_en') and t['en'] == t['zh']: t['en'] = r['topic_en']
        d = DIFF.get(r.get('difficulty', '').strip().lower())
        if d is None: errs.append(where + ': difficulty must be 1, 2 or 3 (or 易/中/難)'); continue
        szh = r.get('question_zh', '')
        if not szh: errs.append(where + ': the question is empty'); continue
        xzh = r.get('explanation_zh', '') or ''
        if not xzh: errs.append(where + ': the explanation is empty (students see it after answering)'); continue
        ozh = [r.get('%s_zh' % L, '') for L in 'abcd']
        while ozh and not ozh[-1]: ozh.pop()
        q = {'id': '', 't': t['code'], 'd': d, 'k': 'm' if ozh else 'f',
             'tags': [x.strip() for x in re.split(r'[,，、]', r.get('tags', '')) if x.strip()] or [tname],
             'zh': {'s': szh, 'x': xzh}, 'en': {'s': r.get('question_en') or szh, 'x': r.get('explanation_en') or xzh}}
        ans = r.get('answer', '')
        if ozh:
            if '' in ozh: errs.append(where + ': an option in the middle is empty (fill A, B, C, D in order)'); continue
            if len(ozh) < 2: errs.append(where + ': a multiple-choice question needs at least options A and B'); continue
            oen = [r.get('%s_en' % L, '') or ozh[i] for i, L in enumerate('abcd'[:len(ozh)])]
            a = ans.strip().upper()[:1]
            if a not in 'ABCD'[:len(ozh)] or not a: errs.append('%s: answer must be one of %s, got %r' % (where, '/'.join('ABCD'[:len(ozh)]), ans)); continue
            q['zh']['o'], q['en']['o'], q['a'] = ozh, oen, 'ABCD'.index(a)
        else:
            acc = [x.strip() for x in ans.split('|') if x.strip()]
            if not acc: errs.append(where + ': no options, so this is a short-answer question; put the accepted answer(s) in "answer"'); continue
            q['a'] = acc
        qid = (r.get('id') or '').strip().lower()
        if not qid: qid = pid + '-' + hashlib.sha1(szh.encode('utf-8')).hexdigest()[:8]
        if qid in ids: errs.append('%s: id %s is used twice (two rows with the same question?)' % (where, qid)); continue
        ids.add(qid); q['id'] = qid
        qs.append(q)
    return topics, qs, errs


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('csv'); ap.add_argument('--id', required=True)
    ap.add_argument('--name', help='"中文名|English name"'); ap.add_argument('--subject', help='"中文|English"')
    ap.add_argument('--level', help='e.g. S1-S3'); ap.add_argument('--description', help='"中文|English"')
    ap.add_argument('--icon'); ap.add_argument('--colour'); ap.add_argument('--sample', action='store_true')
    ap.add_argument('--out', help='default data/packs/<id>.json')
    a = ap.parse_args(argv)
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{1,39}', a.id): sys.exit('--id must be 2-40 lowercase letters, digits or -, e.g. s2-maths')
    out = a.out or os.path.join(ROOT, 'data', 'packs', a.id + '.json')
    pack = json.load(open(out, encoding='utf-8')) if os.path.exists(out) else {}
    topics, qs, errs = convert(read_rows(a.csv), a.id)
    for e in errs: print(e)
    if errs: print('%d problem(s); nothing written. Fix the rows above and run again.' % len(errs)); return 1
    if not qs: print('no questions found'); return 1
    pack['id'] = a.id
    for k, v in (('name', two(a.name)), ('subject', two(a.subject)), ('description', two(a.description))):
        if v: pack[k] = v
    if a.level: pack['level'] = a.level
    if a.icon: pack['icon'] = a.icon
    if a.colour: pack['colour'] = a.colour
    if a.sample: pack['sample'] = True
    pack.setdefault('name', {'zh': a.id, 'en': a.id})
    pack['source'] = os.path.basename(a.csv)
    pack['topics'], pack['count'], pack['questions'] = topics, len(qs), qs
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1); f.write('\n')
    print('wrote %s: %d questions in %d topics (%s)' % (os.path.relpath(out), len(qs), len(topics), ', '.join(t['code'] + ' ' + t['zh'] for t in topics)))
    print('next: python3 tools/check_questions.py %s && python3 tools/build.py' % os.path.relpath(out))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
