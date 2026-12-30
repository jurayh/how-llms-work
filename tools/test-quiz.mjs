// Validates the quiz question bank in quiz/index.html: structure, coverage,
// answer-position balance, no em dashes, and that every guide pointer anchor
// exists in the target chapter HTML. Run: node tools/test-quiz.mjs
import { readFileSync, existsSync } from 'node:fs';
import assert from 'node:assert';

const root = new URL('../', import.meta.url);
const html = readFileSync(new URL('quiz/index.html', root), 'utf8');
const start = html.indexOf('/* QUIZ-BANK */');
const end = html.indexOf('/* /QUIZ-BANK */');
assert(start >= 0 && end > start, 'quiz bank markers missing');
const code = html.slice(start, end);
const QUESTIONS = new Function(code + '; return QUESTIONS;')();
assert(Array.isArray(QUESTIONS) && QUESTIONS.length === 95, 'bank must contain 95 questions: ' + QUESTIONS.length);
assert(!html.includes('—'), 'em dash found in quiz page');

const chapters = ['0','1','core','2','3','4','data','pretraining','5','6','7','8','9','10','11','12','13','14','15','16','interpretability','principles'];
const counts = {};
const ids = new Set();
const prompts = new Set();
const positions = [0, 0, 0, 0];
const idCache = {};

function idsIn(file) {
  if (!idCache[file]) {
    const text = readFileSync(new URL(file, root), 'utf8');
    idCache[file] = new Set([...text.matchAll(/id="([^"]+)"/g)].map(m => m[1]));
  }
  return idCache[file];
}

for (const q of QUESTIONS) {
  assert(q.id && !ids.has(q.id), 'duplicate or missing id: ' + q.id);
  ids.add(q.id);
  assert(chapters.includes(q.ch), q.id + ' unknown chapter ' + q.ch);
  counts[q.ch] = (counts[q.ch] || 0) + 1;
  assert(q.concept && q.concept.length > 2, q.id + ' missing concept');
  assert(q.d === 'core' || q.d === 'deep', q.id + ' bad difficulty');
  assert(q.q && q.q.length > 30, q.id + ' prompt too short');
  assert(!prompts.has(q.q), q.id + ' duplicate prompt');
  prompts.add(q.q);
  assert(Array.isArray(q.o) && q.o.length === 4, q.id + ' needs exactly 4 options');
  assert(new Set(q.o).size === 4, q.id + ' duplicate options');
  q.o.forEach(o => assert(o && o.length > 2, q.id + ' empty option'));
  assert(Number.isInteger(q.a) && q.a >= 0 && q.a < 4, q.id + ' bad correct index');
  positions[q.a] += 1;
  assert(q.h && q.h.length > 20, q.id + ' hint too short');
  assert(q.e && q.e.length > 80, q.id + ' explanation too short');
  assert(Array.isArray(q.w) && q.w.length === 4, q.id + ' why-wrong must align with options');
  q.w.forEach((w, i) => {
    if (i === q.a) assert(w === '', q.id + ' correct option should have empty why-wrong');
    else assert(w && w.length > 10, q.id + ' missing why-wrong for option ' + i);
  });
  assert(q.link && q.link.startsWith('../'), q.id + ' link must be relative');
  assert(q.label && q.label.length > 8, q.id + ' missing link label');
  const m = q.link.match(/^\.\.\/([^/]+)\/#(.+)$/);
  assert(m, q.id + ' link must be ../chapter/#anchor, got ' + q.link);
  const file = m[1] + '/index.html';
  assert(existsSync(new URL(file, root)), q.id + ' target file missing: ' + file);
  assert(idsIn(file).has(m[2]), q.id + ' anchor #' + m[2] + ' not found in ' + file);
  const broadAnchors = new Set(['tour','deep','lab','options','canonical','appendix','methods','numbers','where','eli5','recap']);
  assert(!broadAnchors.has(m[2]), q.id + ' pointer anchor #' + m[2] + ' is too broad; link the concrete section');
  const blob = JSON.stringify(q);
  assert(!blob.includes('—'), q.id + ' contains em dash');
}

for (const ch of chapters) {
  const want = ch === '0' ? 6 : ch === '3' ? 8 : ch === 'core' ? 4 : ch === 'principles' ? 3 : ch === 'interpretability' ? 4 : ch === '10' ? 5 : ch === '9' ? 5 : 4;
  assert((counts[ch] || 0) === want, 'chapter ' + ch + ' has ' + (counts[ch] || 0) + ' questions, want ' + want);
}
const total = QUESTIONS.length;
positions.forEach((n, i) => {
  assert(n >= total * 0.12 && n <= total * 0.42,
    'answer position ' + i + ' skewed: ' + n + ' of ' + total);
});
const deep = QUESTIONS.filter(q => q.d === 'deep').length;
assert(deep >= total * 0.3 && deep <= total * 0.7, 'difficulty mix skewed: ' + deep + ' deep of ' + total);

console.log('quiz tests pass: ' + total + ' questions, coverage ' +
  chapters.map(c => c + ':' + counts[c]).join(' ') +
  ', answer positions ' + positions.join('/') + ', deep ' + deep);
