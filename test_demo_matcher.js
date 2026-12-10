
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const DEMO = path.join(__dirname, '..', 'demo.html');
const html = fs.readFileSync(DEMO, 'utf8');
const m = html.match(/<script>([\s\S]*?)<\/script>/);
if (!m) { console.error('No <script> found'); process.exit(2); }
let code = m[1];
const uiIdx = code.indexOf('// ===== UI =====');
if (uiIdx > -1) code = code.slice(0, uiIdx);
// expose matcher functions on the sandbox global via var
code += '\nvar __match = match; var __faq = FAQS;';

const ctx = { console, Math, Object, Array, Set, JSON };
vm.createContext(ctx);
vm.runInContext(code, ctx);

const match = ctx.__match;
const tests = [
  ['how do I apply for admission', 1],
  ['what is the tuition fee for btech', 11],
  ['when are the semester exams', 15],
  ['can I borrow books from library', 23],
  ['which companies come for placement', 28],
  ['hostel timing rules visitors', 21],
  ['how to pay fees online', 12],
  ['revaluation of exam paper', 18],
  ['xyzqwerty random gibberish', null],
  ['weather forecast today', null],
];
let ok = true;
for (const [q, expId] of tests) {
  const r = match(q);
  const top = r.top && r.top[0];
  const topId = top ? top.id : null;
  const pass = (expId === null) ? !r.matched : (r.matched && topId === expId);
  if (!pass) ok = false;
  console.log(`[${pass ? 'OK' : 'FAIL'}] matched=${r.matched} conf=${r.confidence.toFixed(3)} top=${topId} exp=${expId} | ${q}`);
}
console.log(ok ? '\nALL DEMO MATCHER TESTS PASSED' : '\nSOME DEMO MATCHER TESTS FAILED');
process.exit(ok ? 0 : 1);
