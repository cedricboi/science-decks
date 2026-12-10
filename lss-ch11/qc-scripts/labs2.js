// node labs2.js FILE BROWSER WxH : open each lab, play an answer through the bridge, close (pause), reopen (resume), leave the slide (pause + unload)
const pw=require('playwright');const path=require('path');
(async()=>{const [f,br,sz]=process.argv.slice(2);const [W,H]=(sz||'1024x768').split('x').map(Number);const b=await pw[br||'chromium'].launch();
const c=await b.newContext({viewport:{width:W,height:H},hasTouch:br==='webkit'});await c.route(/script\.google\.com|googleusercontent|youtube|ytimg/,r=>r.fulfill({status:200,body:'{"ok":true}'}));
const p=await c.newPage();const errs=[];let crashed=false;p.on('pageerror',e=>errs.push(String(e).slice(0,120)));p.on('crash',()=>crashed=true);
await p.goto('file://'+path.resolve(f)+'?present=0');await p.waitForTimeout(4000);
const labs=await p.evaluate(()=>[...document.querySelectorAll('.stage>.slide .h10-simhost:not(.c11-soon)')].map(h=>({sid:h.closest('.slide').id,k:h.dataset.sim,qs:[...h.querySelectorAll('[data-q]')].map(l=>l.dataset.q)})));
const T=await p.evaluate(()=>JSON.parse(document.getElementById('lesson-tasks').textContent));
const ids=await p.evaluate(()=>[...document.querySelectorAll('.stage>.slide')].map(s=>s.id));
let fail=0;
for(const L of labs){const t=T.find(x=>x.id===L.qs[0]);const ans=t.kind==='choice'?'A':'Test answer for '+t.id;const want=t.kind==='choice'?t.options[0]:ans;
 await p.evaluate(id=>deckGo(id),L.sid);await p.waitForTimeout(1500);
 const btn=p.locator(`#${L.sid} .h10-simgo`);const vis=await btn.isVisible();
 if(br==='webkit')await btn.tap();else await btn.click();await p.waitForTimeout(3500);
 const fr=p.frames().find(x=>x.name()==='sim-'+L.k);const ov=await p.evaluate(()=>{const o=document.querySelector('.h10-simov');return !!(o&&!o.hidden)});
 if(!fr||!ov){console.log('FAIL',L.sid,'frame',!!fr,'overlay',ov);fail++;continue}
 const inside=await fr.evaluate(()=>({txt:document.body.innerText.length,over:document.documentElement.scrollWidth>innerWidth+1}));
 await fr.evaluate(()=>{parent.__seen=[];addEventListener('message',e=>{if(e.data&&e.data.type&&e.data.type!=='answer')parent.__seen.push(e.data.type)})});
 await fr.evaluate(([t,a])=>parent.postMessage({source:'lss-sim',type:'answer',taskId:t,answer:a,correct:true},'*'),[t.id,ans]);await p.waitForTimeout(600);
 await p.locator('.h10-simback').click();await p.waitForTimeout(700);
 const r=await p.evaluate(([sid,tid])=>{let rec=null;try{rec=StudentRecords.latest(tid)}catch(e){};const h=document.querySelector('#'+sid+' .h10-simhost');return {rec:rec?JSON.stringify(rec):'',done:!!h.querySelector('[data-q="'+tid+'"].done'),count:h.querySelector('[data-sim-count]').textContent,closed:document.querySelector('.h10-simov').hidden}},[L.sid,t.id]);
 await btn.click();await p.waitForTimeout(1200);
 const nxt=ids[ids.indexOf(L.sid)+1];await p.evaluate(id=>deckGo(id),nxt);await p.waitForTimeout(1200);
 const after=await p.evaluate(k=>({seen:(window.__seen||[]).join(','),frame:!!document.querySelector('.h10-simstage iframe[name="sim-'+k+'"]'),ovOpen:!document.querySelector('.h10-simov').hidden}),L.k);
 const exp=L.k==='cd'?['hidden','visible','hidden']:['pause','resume','pause'];
 const ok=vis&&r.rec.includes(want)&&r.done&&r.count==='1'&&r.closed&&inside.txt>200&&!inside.over&&after.seen===exp.join(',')&&!after.frame&&!after.ovOpen;
 console.log(ok?'ok  ':'FAIL',L.sid,L.k,'| text',inside.txt,'overflow',inside.over,'| hub',r.rec.includes(want),'dot',r.done,'count',r.count,'| msgs',after.seen,'| unloaded',!after.frame);if(!ok)fail++}
console.log(path.basename(f),br,sz,'labs',labs.length,'crashed',crashed,'errors',errs.length?JSON.stringify(errs.slice(0,3)):'none',fail||errs.length||crashed?'LABS FAIL':'LABS OK');await b.close()})();
