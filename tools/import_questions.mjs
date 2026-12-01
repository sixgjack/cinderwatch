#!/usr/bin/env node
// Converts the 學誌 · 編程書院 (codelab) practice quiz into data/questions.json for the game.
// The quiz is original HKDSE-ICT-style material (no past-paper text). Pseudocode fences are
// rendered here, once per language, with codelab's own DSE-style renderer.
//
//   node --experimental-strip-types tools/import_questions.mjs /opt/teacher-note/codelab
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const codelab = path.resolve(process.argv[2] || '/opt/teacher-note/codelab');
const out = path.join(path.dirname(path.dirname(new URL(import.meta.url).pathname)), 'data', 'questions.json');
const { QUIZ } = await import(pathToFileURL(path.join(codelab, 'scripts/bank/ict-quiz.mjs')).href);
const { renderPseudoFences } = await import(pathToFileURL(path.join(codelab, 'lib/pseudo.ts')).href);

const TOPIC = { '必修 A': 'A', '必修 B': 'B', '必修 C': 'C', '必修 D': 'D', '必修 E': 'E', '選修 A': 'EA', '選修 B': 'EB', '選修 C': 'EC' };
const DIFF = { easy: 1, medium: 2, hard: 3 };
const zh = s => renderPseudoFences(s || '', 'zh');
const en = s => renderPseudoFences(s || '', 'en');

const qs = QUIZ.map(q => {
  if (!TOPIC[q.topic]) throw new Error('unknown topic ' + q.topic + ' in ' + q.id);
  if (!q.stemEn) throw new Error('missing English stem in ' + q.id);
  const o = { id: q.id, t: TOPIC[q.topic], d: DIFF[q.difficulty] || 2, k: q.kind === 'mcq' ? 'm' : 'f', tags: q.tags || [],
    zh: { s: zh(q.stemMd), x: zh(q.explainMd) }, en: { s: en(q.stemEn), x: en(q.explainEn || q.explainMd) } };
  if (o.k === 'm') {
    if (!Array.isArray(q.options) || q.options.length < 2 || !(q.answer >= 0 && q.answer < q.options.length)) throw new Error('bad mcq ' + q.id);
    o.zh.o = q.options.map(zh); o.en.o = (q.optionsEn && q.optionsEn.length === q.options.length ? q.optionsEn : q.options).map(en); o.a = q.answer;
  } else {
    if (!Array.isArray(q.answer) || !q.answer.length) throw new Error('bad fill ' + q.id);
    o.a = q.answer.map(String);
  }
  return o;
});
fs.writeFileSync(out, JSON.stringify({ source: 'codelab ict-quiz (original HKDSE ICT practice)', count: qs.length, questions: qs }) + '\n');
console.log('wrote %d questions -> %s', qs.length, out);
