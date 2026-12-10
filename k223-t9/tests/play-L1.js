// K223 Topic 9 Lesson 1 play-through (10 Dec 2026), made from the K326 Lesson 1 play-through: answers every staged step, guided calculation, sorter,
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
await p.goto('file://'+require('path').resolve(process.argv[2]||'K223-T9-L1.html')+'?present=0');await p.waitForTimeout(4000);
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
// a lab slide: open the simulation, check its part and no script errors, send one answer from inside it, check the deck records it, close
async function simTest(s,k,sent,part,kept,title){await show(s);await bar.check(p,s+' lab slide');
 await tap(p.locator('#'+s+' .h10-simgo'));await p.waitForTimeout(4500);const f=p.frames().find(x=>x.name()==='sim-'+k);
 if(!f){fails++;console.log('FAIL '+s+' | the simulation did not open');return}
 const t=await f.title(),q=await f.evaluate(()=>window.__SIMQ||''),start=await f.evaluate(()=>{const e=document.getElementById('start');return !!(e&&(e.classList.contains('show')||e.classList.contains('on')))}),vis=await p.isVisible('.h10-simov');
 await f.evaluate(([id,pt])=>parent.postMessage({type:'lss-sim-answer',taskId:id,answer:'B. Test answer',correct:true,part:pt||undefined},'*'),[sent,part]);await p.waitForTimeout(400);
 const got=await p.evaluate(id=>{const l=window.StudentRecords&&StudentRecords.latest(id);return l?l.answer:null},kept);
 await tap(p.locator('.h10-simback'));await p.waitForTimeout(500);const n=await p.textContent('#'+s+' [data-sim-count]'),gone=!(await p.isVisible('.h10-simov'));
 const ok=vis&&title.test(t)&&q===(part?'?part='+part:'')&&!start&&got==='Test answer'&&n==='1'&&gone;if(!ok)fails++;
 console.log((ok?'ok  ':'FAIL')+' '+s+' | opened "'+t+'" with "'+q+'", start screen '+start+', '+sent+' recorded as '+kept+': '+got+', count '+n+', closed '+gone)}
async function staged(s,list){await show(s);await bar.check(p,s+' first step');for(let i=0;i<list.length;i++){const r=await answer(s,list[i]);log(s+' '+(i+1),r);if(i<list.length-1)await nextStep(s)}}
async function sorter(s,app,bins){await show(s);await bar.check(p,s);for(const f of bins){await tap(p.locator('#'+app+' [data-bin="'+f+'"]'));await p.waitForTimeout(150);await bar.check(p,s+' after a card')}
 const t=(await p.textContent('#'+app+' .en-sort-card')).trim();const ok=/All eight cards sorted/.test(t);if(!ok)fails++;console.log((ok?'ok  ':'FAIL')+' '+s+' | '+t.slice(0,80))}
async function notesTest(id,picks){await show(id);await bar.check(p,id);
 for(let i=0;i<picks.length;i++)for(const t of picks[i]){await tap(p.locator('#'+id+' .nc-card[data-n="'+(i+1)+'"] .nc-chips button:text-is("'+t+'")'));await p.mouse.move(2,2)}
 await tap(p.locator('#'+id+' .nc-check'));await p.waitForTimeout(500);await p.mouse.move(2,2);await bar.check(p,id+' checked');
 const got=await p.evaluate(id=>[].map.call(document.querySelectorAll('#'+id+' .nc-card'),c=>{const l=window.StudentRecords&&StudentRecords.latest(c.dataset.nc);return l?l.correct:null}),id);
 const sum=await p.textContent('#'+id+' .nc-sum');const ok=got.every(x=>x===true)&&/^All /.test(sum);if(!ok)fails++;console.log((ok?'ok  ':'FAIL')+' '+id+' | '+sum+' | '+got.join(','))}
// starter
await staged('e1-starter',[1,'T:They travel at the same speed because both are electromagnetic waves in a vacuum.']);
// story: every beat, then the button to the contents
await show('mode-investigate');for(let i=0;i<8;i++){const bt=p.locator('#mode-investigate button:visible',{hasText:/./}).filter({hasNotText:/Back|Next/}).last();if(!await bt.count())break;await tap(bt);await p.waitForTimeout(500);await bar.check(p,'story beat '+(i+2))}
// part 9.1
await show('e1-what');await wrong('e1-what','It is filled with air.');
await staged('e1-what',['It is a vacuum.','The foghorn','Visible light, then sound','T:Light is an electromagnetic wave so it travels through a vacuum, but sound needs a medium.']);
await show('e1-calc1');await wrong('e1-calc1','time = speed ÷ distance');
await staged('e1-calc1',['time = distance ÷ speed',205000000,300000,683,500]);
await show('e1-calc1');for(const k of ['2','0','5','0','0','0','0','0','0','÷','3','0','0','0','0','0','=']){await tap(p.locator('#e1-calc1 .gc-calc [data-ck="'+k+'"]'))}console.log('  calculator 205000000 ÷ 300000 =',await p.textContent('#e1-calc1 .gc-calc output'));
await show('e1-order');await wrong('e1-order','P: microwaves. Q: ultraviolet.');
await staged('e1-order',['P: ultraviolet. Q: microwaves.','X-rays','Microwaves','T:Infrared has a lower frequency and a longer wavelength than ultraviolet radiation.']);
await show('e1-calc2');await wrong('e1-calc2','λ = v × f');
await staged('e1-calc2',['λ = v ÷ f',92000000,300000000,3.26,3.04]);
await show('e1-calc2');for(const k of ['3','0','0','0','0','0','0','0','0','÷','9','2','0','0','0','0','0','0','=']){await tap(p.locator('#e1-calc2 .gc-calc [data-ck="'+k+'"]'))}console.log('  calculator 300000000 ÷ 92000000 =',await p.textContent('#e1-calc2 .gc-calc output'));
await show('e1-calc3');await wrong('e1-calc3','f = v × λ');
await staged('e1-calc3',['f = v ÷ λ',0.05,300000000,6000000000,2400000000]);
await notesTest('e1-notes',[['Infrared'],['Ultraviolet'],['Radio waves'],['Gamma rays']]);
// lab slides: each opens its simulation, records an answer and closes
await simTest('e1-race-lab','race','se-own','race','se-own-race',/Spectrum Explorer/);
await simTest('e1-order-lab','order','se-o3','order','se-o3',/Spectrum Explorer/);
// clash vote and payoffs (live frames)
for(const s of ['sx-e1-vote2']){await show(s);await tap(p.locator('#'+s+' [data-click="set_pick_B"]'));await p.waitForTimeout(500);await bar.check(p,s+' after the vote')}
for(const s of ['sx-e1-pay1','sx-e1-pay2']){await show(s);await p.fill('#'+s+' textarea','Electromagnetic waves travel at a finite speed of 3.0 × 10⁸ m/s.');await p.waitForTimeout(200);await tap(p.locator('#'+s+' [data-s="chk"]'));await p.waitForTimeout(700);await bar.check(p,s+' after Check')}
// exit ticket
await show('e1-exit');await bar.check(p,'e1-exit');
const X=['Both arrive together, because they travel at the same speed.','Ultraviolet radiation','It is infrared radiation.','750 s','The radio waves took 11 minutes to travel 205 million km.'];
for(let i=0;i<X.length;i++){const opt=p.locator('#e1-exit label:visible',{hasText:X[i]}).first();if(await opt.count()){await tap(opt)}else{console.log('FAIL exit option missing',X[i]);fails++}
 await p.waitForTimeout(150);await bar.check(p,'e1-exit question '+(i+1));const nx=p.locator('#e1-exit button:visible',{hasText:/Next question/}).first();if(i<X.length-1&&await nx.count())await tap(nx);await p.waitForTimeout(250)}
const sub=p.locator('#e1-exit .quiz-submit');if(await sub.count()){await tap(sub);await p.waitForTimeout(600);await bar.check(p,'e1-exit marked')}
console.log('  exit status:',((await p.textContent('#e1-exit .quiz-status'))||'').trim().slice(0,120));
// how many tasks reached the deck
const n=await p.evaluate(()=>{const R=window.StudentRecords;let a=0,ok=0;try{JSON.parse(document.getElementById('lesson-tasks').textContent).forEach(t=>{const l=R&&R.latest(t.id);if(l){a++;if(l.correct!==false)ok++}})}catch(e){return String(e)}return a+' answered, '+ok+' not marked wrong'});
console.log('  records:',n);
bar.report();
console.log('script errors:',errs.length?errs:'none');console.log(fails||errs.length?'PLAY-THROUGH FAILED ('+fails+')':'PLAY-THROUGH OK');await b.close()})();
