// Read a lesson's content.js and slides.html and print every Hub task the slides ask, as JSON (K326 Ch2, 11 Dec 2026).
// Usage: node xtasks.js L1/content.js L1/slides.html  -> [{id, slide, kind, question, options, correct, model, unit, why, objective}]
const fs = require('fs'), vm = require('vm');
const [, , cjs, shtml] = process.argv;
const html = fs.readFileSync(shtml, 'utf8');
const owner = {};   // container id -> slide id
for (const m of html.matchAll(/<section[^>]*\bid="([^"]+)"[\s\S]*?<\/section>/g)) for (const c of m[0].matchAll(/\bid="([^"]+)"/g)) if (c[1] !== m[1]) owner[c[1]] = m[1];
const out = [], strip = s => String(s == null ? '' : s).replace(/<[^>]+>/g, '').replace(/&#160;|&nbsp;/g, ' ').replace(/\s+/g, ' ').trim();
const fn = () => () => '';
const ctx = {
  console, Math, JSON, EPH: {}, LIGHT: '#FBF6EA', document: { querySelectorAll: () => [], addEventListener() {}, getElementById: () => null },
  window: {}, CalcFig: fn, ph: fn, put: fn, swapFig: fn, svg: fn, GR: { graph: fn, track: fn, text: fn, table: fn }, fmt: x => String(x), esc: x => x,
  QuizPhotos() {}, Sorter(cfg) {
    const slide = owner[cfg.id] || cfg.id;
    cfg.cards.forEach((c, i) => out.push({ id: (cfg.task || 'sort') + '-' + (i + 1), slide, kind: 'choice', question: strip(cfg.ask + ' (' + c[0] + ')'),
      options: cfg.bins.map(b => b[0]), correct: c[1], model: strip(c[2]), unit: '', why: {}, objective: cfg.obj || 'LOa' }));
  },
  Staged(cfg) {
    const slide = owner[cfg.id] || cfg.id;
    cfg.steps.forEach(s => {
      if (!s.task) return;
      const t = { id: s.task, slide, question: strip(s.q), options: [], correct: '', model: '', unit: s.unit || '', why: {}, objective: s.obj || cfg.obj || 'LOa' };
      if (s.type === 'choice') Object.assign(t, { kind: 'choice', options: s.opts.map(strip), correct: strip(s.correct), model: strip(s.good).replace(/^(Yes|Correct)\.\s*/, ''), why: s.why || {} });
      else if (s.type === 'num') Object.assign(t, { kind: 'number', correct: s.correct, model: strip(s.good).replace(/^(Yes|Correct)\.\s*/, '') });
      else Object.assign(t, { kind: 'written', model: strip(s.model) });
      out.push(t);
    });
  },
};
ctx.window = ctx; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(cjs, 'utf8'), ctx);
(ctx.EXIT_ITEMS || []).forEach(e => out.push({ id: e.id, slide: e.slide, kind: 'choice', question: e.q, options: e.opts, correct: e.correct, model: e.model, unit: '', why: e.why || {}, objective: e.obj || 'LOa' }));
const ids = out.map(t => t.id), dup = ids.filter((x, i) => ids.indexOf(x) !== i);
if (dup.length) { console.error('DUPLICATE TASK IDS', dup); process.exit(1); }
process.stdout.write(JSON.stringify(out));
