// node labcheck.js DECK.html : every lab slide shows a live card, and every lab opens in its iframe and loads without errors
const pw=require('playwright'),path=require('path');
(async()=>{const deck=process.argv[2];const b=await pw.chromium.launch();const c=await b.newContext({viewport:{width:1024,height:768}});await c.route(/^https?:/,r=>r.abort());
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,200)));
await p.goto('file://'+path.resolve(deck));await p.waitForTimeout(4000);
const hosts=await p.evaluate(()=>[...document.querySelectorAll('.h10-simhost')].map(h=>({slide:(h.closest('section.slide')||{}).id,live:!!h.querySelector('.h10-simgo'),soon:h.classList.contains('k1-soon'),key:h.getAttribute('data-k1-sim')||h.getAttribute('data-sim'),lesson:!!h.closest('section.slide')&&!h.closest('section.slide').matches('[data-parked], .parked')})));
const res=[];
for(const h of hosts){if(!h.live)continue;
 await p.evaluate(id=>{document.querySelectorAll('section.slide').forEach(x=>x.hidden=x.id!==id)},h.slide);await p.waitForTimeout(500);
 await p.locator('#'+h.slide+' .h10-simgo').first().click();await p.waitForTimeout(3000);
 const st=await p.evaluate(()=>{const o=document.querySelector('.k1-simov');const f=o&&o.querySelector('iframe:not([hidden])');let body=0;try{body=f.contentDocument.body.innerText.length}catch(e){body=-1}return {open:!!o&&!o.hidden,src:f?f.getAttribute('src'):null,body}});
 res.push(Object.assign({slide:h.slide},st));await p.locator('.k1-simback').click().catch(()=>{});await p.waitForTimeout(300)}
console.log(JSON.stringify({deck:path.basename(deck),hosts,opened:res,errs},null,0));await b.close()})();
