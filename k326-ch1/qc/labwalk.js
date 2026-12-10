// node labwalk.js DECK.html [--webkit] [--size WxH]
// For every live lab slide, as a student with touch: go to the slide with the deck's own navigation, tap Open, check the lab
// loads, post one answer from inside the lab (it must reach StudentRecords), tap Back to the slides (the lab must receive
// {type:'pause'}), open it again (it must receive {type:'resume'} and keep its state), go back, then leave the slide with Next
// (the lab's iframe must be removed), come back and open it once more (a fresh iframe loads).
const pw=require('playwright'),path=require('path');
const A=process.argv.slice(2),deck=A[0],wk=A.includes('--webkit');const [W,H]=(A.includes('--size')?A[A.indexOf('--size')+1]:'1024x768').split('x').map(Number);
(async()=>{const b=await pw[wk?'webkit':'chromium'].launch();const c=await b.newContext({viewport:{width:W,height:H},hasTouch:true});
await c.route(/^https?:/,r=>r.abort());const p=await c.newPage();const errs=[];let crashed=false;p.on('pageerror',e=>errs.push(String(e).slice(0,200)));p.on('crash',()=>{crashed=true});
const tap=async l=>{if(wk)await l.tap({timeout:5000});else await l.click({timeout:5000})};
await p.goto('file://'+path.resolve(deck));await p.waitForTimeout(4500);
const slides=await p.evaluate(()=>[...document.querySelectorAll('.h10-simhost[data-k1-sim]')].map(h=>({slide:h.closest('section.slide').id,key:h.getAttribute('data-k1-sim')})));
const out=[];
const frames=()=>p.evaluate(()=>[...document.querySelectorAll('.k1-simstage iframe')].map(f=>f.name));
for(const h of slides){const r={slide:h.slide,key:h.key};
 try{
 await p.evaluate(id=>window.deckGo?deckGo(id):null,h.slide);await p.waitForTimeout(1200);
 await tap(p.locator('#'+h.slide+' .h10-simgo').first());await p.waitForTimeout(3500);
 r.loaded=await p.evaluate(k=>{const f=document.querySelector('.k1-simstage iframe[name="sim-'+k+'"]');try{return f.contentDocument.body.innerText.length}catch(e){return -1}},h.key);
 // listen inside the lab for the deck's messages
 await p.evaluate(k=>{const f=document.querySelector('.k1-simstage iframe[name="sim-'+k+'"]');f.contentWindow.__msgs=[];f.contentWindow.addEventListener('message',e=>{if(e.data&&e.data.type)f.contentWindow.__msgs.push(e.data.type)})},h.key);
 // one answer from inside the lab, as the lab sends it
 const tid=await p.evaluate(k=>{const SIMS={powers:'k1-z1',pilot:'k1-sp-l1',mapwalk:'k1-m1',bench:'rl-a1',arcade:'arc-l1',pendulum:'k4-p2',thermo:'k5-t1'};const f=document.querySelector('.k1-simstage iframe[name="sim-'+k+'"]');
   f.contentWindow.eval("parent.postMessage({type:'answer',taskId:'"+SIMS[k]+"',answer:'qc-walk',correct:true},'*')");return SIMS[k]},h.key);
 await p.waitForTimeout(600);
 r.recorded=await p.evaluate(id=>{try{const x=StudentRecords.latest(id);return x?String(x.answer||x.response):null}catch(e){return 'err '+e}},tid);
 await tap(p.locator('.k1-simback'));await p.waitForTimeout(700);
 r.afterBack=await p.evaluate(k=>{const f=document.querySelector('.k1-simstage iframe[name="sim-'+k+'"]');return f?f.contentWindow.__msgs.slice():null},h.key);
 await tap(p.locator('#'+h.slide+' .h10-simgo').first());await p.waitForTimeout(900);
 r.afterReopen=await p.evaluate(k=>{const f=document.querySelector('.k1-simstage iframe[name="sim-'+k+'"]');return f?f.contentWindow.__msgs.slice():null},h.key);
 await tap(p.locator('.k1-simback'));await p.waitForTimeout(600);
 r.count=await p.evaluate(()=>{const c=document.querySelector('section.slide:not([hidden]) [data-sim-count]');return c?c.textContent:null});
 for(let t=0;t<25;t++){await tap(p.locator('footer.footer .next'));await p.waitForTimeout(450);if(await p.locator('#nl-warp:visible,.nl-warp:visible').count())await p.waitForTimeout(3300);const cu=await p.evaluate(()=>{const s=[...document.querySelectorAll('section.slide')].find(x=>!x.hidden);return s?s.id:''});if(cu!==h.slide){r.leftTo=cu;break}}await p.waitForTimeout(800);
 r.framesAfterLeave=await frames();
 await p.evaluate(id=>deckGo(id),h.slide);await p.waitForTimeout(1200);
 await tap(p.locator('#'+h.slide+' .h10-simgo').first());await p.waitForTimeout(3500);
 r.reloaded=await p.evaluate(k=>{const f=document.querySelector('.k1-simstage iframe[name="sim-'+k+'"]');try{return f.contentDocument.body.innerText.length}catch(e){return -1}},h.key);
 await tap(p.locator('.k1-simback'));await p.waitForTimeout(500);
 r.ok=r.loaded>50&&r.recorded==='qc-walk'&&JSON.stringify(r.afterBack).includes('pause')&&JSON.stringify(r.afterReopen).includes('resume')&&!r.framesAfterLeave.includes('sim-'+h.key)&&r.reloaded>50;
 }catch(e){r.error=String(e).slice(0,200)}
 out.push(r)}
console.log(JSON.stringify({deck:path.basename(deck),browser:wk?'webkit':'chromium',crashed,errs,labs:out},null,1));
console.log(out.every(x=>x.ok)&&!crashed&&!errs.length?'LABWALK OK':'LABWALK FAIL');await b.close()})();
