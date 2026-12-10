// K223 Topic 10 Lesson 1 play-through (10 Dec 2026), made from the K326 Lesson 1 play-through: answers every staged step, guided calculation, sorter,
// notes page, live frame and the exit ticket as a student would, with the bar check after every answer.
// Usage: node play-k1.js DECK.html [WxH]   (run at 1024x768 and 1277x633). PLAYWRIGHT_BROWSER=webkit for Safari.
const pw=require(process.env.PLAYWRIGHT||'/opt/npm-tools/node_modules/playwright');
const bar=require(process.env.BARCHECK||'/home/claude/kit/template/tests/barcheck.js');
const [VW,VH]=(process.argv[3]||'1024x768').split('x').map(Number);
(async()=>{const webkit=process.env.PLAYWRIGHT_BROWSER==='webkit';
const b=webkit?await pw.webkit.launch():await pw.chromium.launch({args:['--no-sandbox'],executablePath:process.env.CHROME||'/usr/bin/google-chrome'});
const c=await b.newContext({viewport:{width:VW,height:VH},hasTouch:webkit});
await c.route(/script\.google\.com|googleusercontent|youtube/,r=>r.fulfill({status:200,body:'{"ok":true}'}));
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,200)));
await p.goto('file://'+require('path').resolve(process.argv[2]||'K223-T10-L1.html')+'?present=0');await p.waitForTimeout(4000);
const show=async id=>{await p.evaluate(id=>document.querySelectorAll('section.slide').forEach(x=>x.hidden=x.id!==id),id);await p.waitForTimeout(1900)};
const tap=async loc=>{if(webkit)await loc.tap();else await loc.click()};
const card=sid=>p.locator('#'+sid+' .rl-card');let fails=0;
async function answer(sid,ans){const cd=card(sid);if(typeof ans==='number'){await cd.locator('input[data-stg="n"]').fill(String(ans))}else if(ans.startsWith('T:')){await cd.locator('textarea').fill(ans.slice(2))}else{await tap(cd.locator('[data-rl-opt="'+ans+'"]'))}
 await tap(cd.locator('[data-rl-check]'));await p.waitForTimeout(700);await bar.check(p,sid+' after '+String(ans).slice(0,30));
 const fb=await cd.locator('.rl-fb').textContent();const nxt=await cd.locator('.rl-nav .primary').count();return {fb:fb.trim().slice(0,100),next:nxt>0}}
async function wrong(sid,ans){const cd=card(sid);if(typeof ans==='number')await cd.locator('input[data-stg="n"]').fill(String(ans));else await tap(cd.locator('[data-rl-opt="'+ans+'"]'));
 await tap(cd.locator('[data-rl-check]'));await p.waitForTimeout(300);await bar.check(p,sid+' after the wrong answer '+String(ans).slice(0,30));
 const fb=(await cd.locator('.rl-fb').textContent()).trim();const ok=fb.length>10&&!/^Yes/.test(fb);if(!ok)fails++;console.log((ok?'ok  ':'FAIL')+' '+sid+' wrong '+ans+' | '+fb.slice(0,100))}
async function nextStep(sid){await tap(card(sid).locator('.rl-nav .primary'));await p.waitForTimeout(1200)}
const log=(k,r)=>{if(!r.next)fails++;console.log((r.next?'ok  ':'FAIL')+' '+k+' | '+r.fb)};
// a lab slide with no simulation yet: the Coming soon card shows, no Open button, the bridge is in the file
async function soonTest(s,n){await show(s);await bar.check(p,s+' lab slide');
 const r=await p.evaluate(s=>{const h=document.querySelector('#'+s+' .h10-simhost');return {soon:!!(h&&h.classList.contains('h10-soon')),pill:!!document.querySelector('#'+s+' .h10-soonpill'),open:!!document.querySelector('#'+s+' [data-sim-open]'),dots:document.querySelectorAll('#'+s+' .h10-simq li').length,img:(()=>{const i=document.querySelector('#'+s+' .h10-simpic img');return !!(i&&i.naturalWidth>0)})(),cr:((document.querySelector('#'+s+' [data-labcr]')||{}).textContent||'').length,bridge:!!window.t10Sim}},s);
 const ok=r.soon&&r.pill&&!r.open&&r.dots===n&&r.img&&r.cr>10&&r.bridge;if(!ok)fails++;console.log((ok?'ok  ':'FAIL')+' '+s+' | '+JSON.stringify(r))}
// the bridge unloads a lab's frame when the student leaves the lab slide (tested with a stand-in lab, as no simulation is in the file yet)
async function unloadTest(s,key,sim){await show(s);
 await p.evaluate(([s,key,sim])=>{const t=document.createElement('script');t.type='text/plain';t.id='t10-sim-'+sim;t.textContent=btoa('<!doctype html><title>Stand-in lab</title><p>lab</p><script>setInterval(function(){},100)<\/script>');document.body.appendChild(t);
  const b=document.createElement('button');b.setAttribute('data-sim-open',key);b.id='fake-open';b.textContent='Open';document.querySelector('#'+s+' .h10-simcard').appendChild(b)},[s,key,sim]);
 await tap(p.locator('#fake-open'));await p.waitForTimeout(1200);const opened=p.frames().some(f=>f.name()==='sim-'+key)&&await p.isVisible('.h10-simov');
 await tap(p.locator('.h10-simback'));await p.waitForTimeout(600);const gone1=!p.frames().some(f=>f.name()==='sim-'+key)&&!(await p.evaluate(k=>!!document.querySelector('iframe[name="sim-'+k+'"]'),key));
 await tap(p.locator('#fake-open'));await p.waitForTimeout(1200);await p.evaluate(()=>{const ids=[...document.querySelectorAll('section.slide')].map(x=>x.id);document.querySelectorAll('section.slide').forEach(x=>x.hidden=x.id!==ids[0])});await p.waitForTimeout(1500);
 const gone2=!(await p.evaluate(k=>!!document.querySelector('iframe[name="sim-'+k+'"]'),key))&&!(await p.isVisible('.h10-simov'));
 await p.evaluate(([s,sim])=>{document.getElementById('fake-open').remove();document.getElementById('t10-sim-'+sim).remove()},[s,sim]);
 const ok=opened&&gone1&&gone2;if(!ok)fails++;console.log((ok?'ok  ':'FAIL')+' lab frame unload | opened '+opened+', unloaded on Back '+gone1+', unloaded on leaving the slide '+gone2)}
async function staged(s,list){await show(s);await bar.check(p,s+' first step');for(let i=0;i<list.length;i++){const r=await answer(s,list[i]);log(s+' '+(i+1),r);if(i<list.length-1)await nextStep(s)}}
async function sorter(s,app,bins){await show(s);await bar.check(p,s);for(const f of bins){await tap(p.locator('#'+app+' [data-bin="'+f+'"]'));await p.waitForTimeout(150);await bar.check(p,s+' after a card')}
 const t=(await p.textContent('#'+app+' .en-sort-card')).trim();const ok=/All eight cards sorted/.test(t);if(!ok)fails++;console.log((ok?'ok  ':'FAIL')+' '+s+' | '+t.slice(0,80))}
async function notesTest(id,picks){await show(id);await bar.check(p,id);
 for(let i=0;i<picks.length;i++)for(const t of picks[i]){await tap(p.locator('#'+id+' .nc-card[data-n="'+(i+1)+'"] .nc-chips button:text-is("'+t+'")'));await p.mouse.move(2,2)}
 await tap(p.locator('#'+id+' .nc-check'));await p.waitForTimeout(500);await p.mouse.move(2,2);await bar.check(p,id+' checked');
 const got=await p.evaluate(id=>[].map.call(document.querySelectorAll('#'+id+' .nc-card'),c=>{const l=window.StudentRecords&&StudentRecords.latest(c.dataset.nc);return l?l.correct:null}),id);
 const sum=await p.textContent('#'+id+' .nc-sum');const ok=got.every(x=>x===true)&&/^All /.test(sum);if(!ok)fails++;console.log((ok?'ok  ':'FAIL')+' '+id+' | '+sum+' | '+got.join(','))}
// starter
await staged('c1-starter',['Copper','T:The charge came from the hair because electrons moved from the hair to the balloon.']);
// story: every beat, then the button to the contents
await show('mode-investigate');for(let i=0;i<8;i++){const bt=p.locator('#mode-investigate button:visible',{hasText:/./}).filter({hasNotText:/Back|Next/}).last();if(!await bt.count())break;await tap(bt);await p.waitForTimeout(500);await bar.check(p,'story beat '+(i+2))}
const sim=require('./simtest.js');const ctx={p,show,tap,bar,webkit};
// part 10.1
await show('c1-charge');await wrong('c1-charge','The proton');
await staged('c1-charge',['The electron','coulomb (C)','The comb gains electrons.','T:Electrons moved from the hair to the comb so the hair lost electrons and became positive.']);
fails+=await sim.test(ctx,'c1-charge-lab','charge','cl-c1','Charge Lab','Charge bench',5);
await show('c1-force');await wrong('c1-force','Rod Q is negatively charged.');
await staged('c1-force',['Rod Q is positively charged.','Unlike charges attract.','T:Both combs gain electrons so both are negative, and like charges repel.']);
// part 10.2
await show('c1-current');await wrong('c1-current','2 C of charge passes a point in total.');
await staged('c1-current',['2 C of charge passes a point every second.','Ions','Both electrons and ions','T:Copper has free electrons that carry charge but plastic has no charges free to move.']);
fails+=await sim.test(ctx,'c1-flow-lab','flow','cl-f2','Charge Lab','Flow bench',5);
await show('c1-dir');await wrong('c1-dir','It flows from both terminals towards the lamp.');
await staged('c1-dir',['It flows from the + terminal round to the − terminal.','In the opposite direction to the current','T:Conventional current flows from positive to negative but electrons flow from negative to positive.']);
await show('c1-calc1');await wrong('c1-calc1','Q = I ÷ t');
await staged('c1-calc1',['Q = I × t',2,1800,3600,30]);
await show('c1-calc1');for(const k of ['2','×','1','8','0','0','=']){await tap(p.locator('#c1-calc1 .gc-calc [data-ck="'+k+'"]'))}console.log('  calculator 2 × 1800 =',await p.textContent('#c1-calc1 .gc-calc output'));
await show('c1-calc2');await wrong('c1-calc2','I = Q × t');
await staged('c1-calc2',['I = Q ÷ t',15,60,0.25,20000]);
await notesTest('c1-notes',[['Electrons'],['Ions'],['Electrons','Ions'],['Amperes']]);
// clash votes and payoffs (live frames)
for(const s of ['sx-c1-vote1','sx-c1-vote2']){await show(s);await tap(p.locator('#'+s+' [data-click="set_pick_B"]'));await p.waitForTimeout(500);await bar.check(p,s+' after the vote')}
for(const s of ['sx-c1-pay1','sx-c1-pay2']){await show(s);await p.fill('#'+s+' textarea','The rule is the other way round, so the statement is wrong.');await p.waitForTimeout(200);await tap(p.locator('#'+s+' [data-s="chk"]'));await p.waitForTimeout(700);await bar.check(p,s+' after Check')}
// exit ticket
await show('c1-exit');await bar.check(p,'c1-exit');
const X=['The balloons move apart, because like charges repel.','24 C','Electrons flow from the negative terminal to the positive terminal.','0.30 A','Charge flowed through the rocket, so there was a current in it.'];
for(let i=0;i<X.length;i++){const opt=p.locator('#c1-exit label:visible',{hasText:X[i]}).first();if(await opt.count()){await tap(opt)}else{console.log('FAIL exit option missing',X[i]);fails++}
 await p.waitForTimeout(150);await bar.check(p,'c1-exit question '+(i+1));const nx=p.locator('#c1-exit button:visible',{hasText:/Next question/}).first();if(i<X.length-1&&await nx.count())await tap(nx);await p.waitForTimeout(250)}
const sub=p.locator('#c1-exit .quiz-submit');if(await sub.count()){await tap(sub);await p.waitForTimeout(600);await bar.check(p,'c1-exit marked')}
console.log('  exit status:',((await p.textContent('#c1-exit .quiz-status'))||'').trim().slice(0,120));
// how many tasks reached the deck
const n=await p.evaluate(()=>{const R=window.StudentRecords;let a=0,ok=0;try{JSON.parse(document.getElementById('lesson-tasks').textContent).forEach(t=>{const l=R&&R.latest(t.id);if(l){a++;if(l.correct!==false)ok++}})}catch(e){return String(e)}return a+' answered, '+ok+' not marked wrong'});
console.log('  records:',n);
bar.report();
console.log('script errors:',errs.length?errs:'none');console.log(fails||errs.length?'PLAY-THROUGH FAILED ('+fails+')':'PLAY-THROUGH OK');await b.close()})();
