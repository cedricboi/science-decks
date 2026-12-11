// Reads a lesson's content.js with stub helpers and prints every staged and sorter question as Hub tasks (JSON).
// Usage: node extract_tasks.js L1/content.js > L1/tasks_staged.json
// Each task: {root, id, kind, question, options, correct, model, unit, why}. The lesson file maps root ids to slide ids.
const fs = require('fs');
const src = fs.readFileSync(process.argv[2], 'utf8');
const out = [];
const strip = s => String(s == null ? '' : s).replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
global.Staged = cfg => {
  (cfg.steps || []).forEach(st => {
    if (!st.task) return;
    const kind = st.type === 'choice' ? 'choice' : st.type === 'num' ? 'number' : 'written';
    out.push({ root: cfg.id, id: st.task, kind, question: strip(st.q), options: st.opts || [], correct: st.correct == null ? '' : st.correct,
      model: strip(st.model || (st.good || '').replace(/^Yes\.\s*/, '')), unit: st.unit || '', why: st.why || {} });
  });
};
global.Sorter = cfg => {
  (cfg.cards || []).forEach((c, i) => {
    const bin = (cfg.bins.find(b => b[0] === c[1]) || [])[1];
    out.push({ root: cfg.id, id: (cfg.task || 'sort') + '-' + (i + 1), kind: 'choice', question: strip(cfg.ask + ' ' + c[0]), options: cfg.bins.map(b => b[1]),
      correct: bin, model: strip(c[2]), unit: '', why: {} });
  });
};
global.QuizPhotos = () => {};
global.CalcFig = () => () => '';
global.ph = () => ''; global.svg = () => ''; global.LIGHT = ''; global.INK = '';
global.document = { getElementById: () => null, querySelectorAll: () => [], addEventListener: () => {} };
eval(src);
console.log(JSON.stringify(out, null, 1));
