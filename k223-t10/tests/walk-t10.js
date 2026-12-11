// WebKit walk (K223 T10, 11 Dec 2026): step through every slide in order with the arrow key, as the iPad engine would, open each built lab
// with a tap, stay a few seconds, leave it (Back on the first visit, a jump to the next slide on the second), and check that the page never
// crashes, no script errors appear, no lab frame is left behind and the deck still answers at the end.
// Usage: node walk-t10.js DECK.html [WxH]   (WebKit with touch)
const pw = require('/opt/npm-tools/node_modules/playwright');
const [VW, VH] = (process.argv[3] || '1024x768').split('x').map(Number);
(async () => {
  const b = await pw.webkit.launch(); const c = await b.newContext({viewport: {width: VW, height: VH}, hasTouch: true});
  await c.route(/script\.google\.com|googleusercontent|youtube|ytimg/, r => r.fulfill({status: 200, body: '{"ok":true}'}));
  const p = await c.newPage(); const errs = []; let crashed = false; let fails = 0;
  p.on('pageerror', e => errs.push(String(e).slice(0, 160))); p.on('crash', () => { crashed = true });
  await p.goto('file://' + require('path').resolve(process.argv[2]) + '?present=0'); await p.waitForTimeout(4500);
  const ids = await p.evaluate(() => [...document.querySelectorAll('section.slide')].filter(x => !x.closest('#l-held')).map(x => x.id));
  const cur = () => p.evaluate(() => { const s = document.querySelector('section.slide:not([hidden])'); return s && s.id });
  const left = k => p.evaluate(k => !document.querySelector('iframe[name="sim-' + k + '"]') && !(document.querySelector('.h10-simov') && !document.querySelector('.h10-simov').hidden), k);
  let seen = 0, labs = 0; const visited = [];
  const done = new Set();
  for (let i = 0; i < 250 && !crashed; i++) {
    const id = await cur(); if (id && !visited.includes(id)) { seen++; visited.push(id); }
    if (id === ids[ids.length - 1]) break;
    if (done.has(id)) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(900); continue; } done.add(id);
    const key = await p.evaluate(id => { const bt = document.querySelector('#' + id + ' .h10-simgo[data-sim-open]'); return bt && bt.getAttribute('data-sim-open') }, id);
    if (key) {
      labs++;
      await p.locator('#' + id + ' .h10-simgo').tap(); await p.waitForTimeout(3500);
      const open1 = p.frames().some(f => f.name() === 'sim-' + key);
      await p.locator('.h10-simback').tap(); await p.waitForTimeout(800); const back = await left(key);
      await p.locator('#' + id + ' button.h10-simshot').tap(); await p.waitForTimeout(3500);
      const open2 = p.frames().some(f => f.name() === 'sim-' + key);
      const nxt = ids[ids.indexOf(id) + 1];
      await p.evaluate(n => document.querySelectorAll('section.slide').forEach(x => x.hidden = x.id !== n), nxt); await p.waitForTimeout(1500);
      await p.evaluate(id => document.querySelectorAll('section.slide').forEach(x => x.hidden = x.id !== id), id); await p.waitForTimeout(800);
      const gone = await left(key);
      const ok = open1 && back && open2 && gone && !crashed; if (!ok) fails++;
      console.log((ok ? 'ok  ' : 'FAIL') + ' ' + id + ' | opened ' + open1 + ', left by Back ' + back + ', opened again ' + open2 + ', left by moving on ' + gone);
    }
    await p.keyboard.press('ArrowRight'); await p.waitForTimeout(1100);
  }
  const alive = crashed ? false : await p.evaluate(() => document.readyState === 'complete' && !!document.querySelector('section.slide:not([hidden])')).catch(() => false);
  const frames = crashed ? -1 : await p.evaluate(() => document.querySelectorAll('iframe[name^="sim-"]').length);
  console.log('order: ' + visited.join(' '));
  if (seen < ids.length) { fails++; console.log('FAIL reached ' + seen + ' of ' + ids.length + ' slides'); }
  const allLabs = await p.evaluate(() => [...document.querySelectorAll('.h10-simgo[data-sim-open]')].length);
  if (labs < allLabs) { fails++; console.log('FAIL only ' + labs + ' of ' + allLabs + ' labs reached'); }
  console.log('slides walked ' + seen + ' of ' + ids.length + ', labs opened and left ' + labs + ', lab frames left ' + frames + ', crashed ' + crashed + ', deck answers ' + alive);
  console.log('script errors:', errs.length ? errs : 'none');
  console.log(fails || crashed || errs.length || !alive || frames !== 0 ? 'WALK FAILED' : 'WALK CLEAN'); await b.close();
})();
