// Lab slide test for the K223 T10 play-throughs (11 Dec 2026). A lab slide with its simulation in the file:
// the card has the simulation's real opening screen and the Open button, the simulation opens over the deck on the right part with
// no script errors, an answer it sends is recorded under its task id and counted on the slide, and when the student leaves
// (Back, or a slide change) the deck posts {type:'pause'} to it and the iframe is unloaded and removed.
// Usage inside a play-through: const sim=require('./simtest.js'); await sim.test(ctx, 'c1-charge-lab', 'charge', 'cl-c1', 'Charge Lab', 'Charge bench', 5)
module.exports.test = async function (ctx, s, key, sent, name, marker, n) {
  const {p, show, tap, bar, webkit} = ctx; let fails = 0;
  const say = (ok, msg) => { if (!ok) fails++; console.log((ok ? 'ok  ' : 'FAIL') + ' ' + s + ' | ' + msg) };
  await p.evaluate(() => { if (window.__t10paused) return; window.__t10paused = {};
    addEventListener('message', e => { const d = e.data; if (d && d.type === 't10-test-paused') window.__t10paused[d.k] = (window.__t10paused[d.k] || 0) + 1 }) });
  await show(s); await bar.check(p, s + ' lab slide');
  const card = await p.evaluate(s => { const h = document.querySelector('#' + s + ' .h10-simhost'), i = document.querySelector('#' + s + ' .h10-simshot img');
    return {soon: !!(h && h.classList.contains('h10-soon')), shot: !!(i && i.naturalWidth > 0), go: !!document.querySelector('#' + s + ' .h10-simgo[data-sim-open]'),
      dots: document.querySelectorAll('#' + s + ' .h10-simq li').length, blob: !!document.querySelector('script[id^="t10-sim-"]') } }, s);
  say(!card.soon && card.shot && card.go && card.dots === n && card.blob, 'card: ' + JSON.stringify(card));
  const frameErrs = []; const onc = m => { if (m.type() === 'error' && m.location() && /srcdoc|about:/.test(m.location().url || '')) frameErrs.push(m.text().slice(0, 120)) };
  p.on('console', onc);
  const hook = async () => { const f = p.frames().find(x => x.name() === 'sim-' + key); if (!f) return null;
    await f.evaluate(k => addEventListener('message', e => { if (e.data && e.data.type === 'pause') parent.postMessage({type: 't10-test-paused', k}, '*') }), key); return f };
  // open from the button, check the part, send an answer, go Back
  await tap(p.locator('#' + s + ' .h10-simgo')); await p.waitForTimeout(4500);
  let f = await hook();
  if (!f) { say(false, 'the simulation did not open'); p.off('console', onc); return fails }
  const info = await f.evaluate(m => ({title: document.title, q: window.__SIMQ || '', part: (document.body.innerText || '').includes(m)}), marker);
  const vis = await p.isVisible('.h10-simov');
  say(new RegExp(name).test(info.title) && (info.q.includes('part=' + key) || (ctx.noPart || []).includes(key)) && info.part && vis, 'opened: ' + JSON.stringify(info) + ', overlay ' + vis);
  await f.evaluate(id => parent.postMessage({type: 'lss-sim-answer', taskId: id, answer: 'A. Test answer', correct: true}, '*'), sent); await p.waitForTimeout(500);
  const rec = await p.evaluate(id => { try { return !!window.StudentRecords.latest(id) } catch (e) { return false } }, sent);
  await bar.check(p, s + ' lab open');
  await tap(p.locator('.h10-simback')); await p.waitForTimeout(700);
  const cnt = (await p.textContent('#' + s + ' [data-sim-count]') || '').trim();
  const gone1 = !(await p.evaluate(k => !!document.querySelector('iframe[name="sim-' + k + '"]'), key)) && !(await p.isVisible('.h10-simov'));
  const pz1 = await p.evaluate(k => window.__t10paused[k] || 0, key);
  say(rec && cnt === '1' && gone1 && pz1 >= 1, 'answer recorded ' + rec + ', count ' + cnt + ', Back: paused ' + pz1 + ', unloaded ' + gone1);
  // open again from the picture, then leave the slide without pressing Back
  await tap(p.locator('#' + s + ' button.h10-simshot')); await p.waitForTimeout(3500);
  f = await hook(); const opened2 = !!f && await p.isVisible('.h10-simov');
  const ids = await p.evaluate(() => [...document.querySelectorAll('section.slide')].filter(x => !x.closest('#l-held')).map(x => x.id));
  const nxt = ids[ids.indexOf(s) + 1];
  await p.evaluate(id => { document.querySelectorAll('section.slide').forEach(x => x.hidden = x.id !== id) }, nxt);
  await p.waitForTimeout(1500);
  const gone2 = !(await p.evaluate(k => !!document.querySelector('iframe[name="sim-' + k + '"]'), key)) && !(await p.isVisible('.h10-simov'));
  const pz2 = await p.evaluate(k => window.__t10paused[k] || 0, key);
  say(opened2 && gone2 && pz2 >= 2, 'reopened from the picture ' + opened2 + ', left for ' + nxt + ': paused ' + pz2 + ', unloaded ' + gone2);
  p.off('console', onc);
  say(!frameErrs.length, 'simulation console errors: ' + (frameErrs.join(' | ') || 'none'));
  return fails;
};
