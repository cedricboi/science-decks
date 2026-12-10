// node run.js DECK.html cfg.json [--webkit] [--size 1024x768] [--labs] [--quick]
// Walks the whole lesson as a student with taps (touch) or clicks. Every staged step: every wrong option, then the right one,
// with a bar check after every Check. Every sorter card: a wrong bin, then the right one. Exit ticket: every question.
const pw=require('playwright'),path=require('path'),fs=require('fs');
const A=process.argv.slice(2),deck=A[0],cfg=JSON.parse(fs.readFileSync(A[1],'utf8'));
const wk=A.includes('--webkit'),labs=A.includes('--labs'),quick=A.includes('--quick');
const sz=(A[A.indexOf('--size')+1]||'1024x768');const [W,H]=(A.includes('--size')?sz:'1024x768').split('x').map(Number);
const ST={};cfg.Staged.forEach(s=>{if(s.id)ST[s.id]=s});const SO={};cfg.Sorter.forEach(s=>{if(s.id)SO[s.id]=s});
const strip=t=>String(t||'').replace(/<[^>]+>/g,'').replace(/\s+/g,' ').trim();
(async()=>{const b=await pw[wk?'webkit':'chromium'].launch();const c=await b.newContext({viewport:{width:W,height:H},hasTouch:true,isMobile:false});
await c.route(/^https?:/,r=>r.abort());
const p=await c.newPage();const errs=[];let crashed=false;p.on('pageerror',e=>errs.push(String(e).slice(0,200)));p.on('crash',()=>{crashed=true});
const tap=async loc=>{if(wk)await loc.tap({timeout:4000});else await loc.click({timeout:4000})};
const flags=[];let states=0,tasks=0,wrongs=0;const fails=[];
async function bar(label){states++;const m=await p.evaluate(()=>{const mb=document.getElementById('morebelow');const ft=document.querySelector('footer.footer');const fy=ft?ft.getBoundingClientRect().top:innerHeight;
 const s=[...document.querySelectorAll('section.slide')].find(x=>!x.hidden&&x.offsetParent!==null);let worst=-999,who='';
 if(s)s.querySelectorAll('.rl-card, .rl-fig, .po, .en-sort, .quiz, .quiz-item, .sx-frame, .rl-card button, .rl-card [data-rl-opt], .rl-fb, .quiz-submit').forEach(e=>{const r=e.getBoundingClientRect();const cs=getComputedStyle(e);if(!r.height||cs.visibility==='hidden'||cs.display==='none')return;if(r.bottom-fy>worst){worst=r.bottom-fy;who=(e.className||e.tagName).toString().slice(0,40)}});
 return {more:!!(mb&&!mb.hidden&&mb.offsetParent!==null),over:Math.round(worst),who,slide:s?s.id:''}});
 if(m.more||m.over>-2)flags.push(label+' | '+(m.more?'More below, ':'')+m.over+' px past the bar ('+m.who+')')}
const cur=()=>p.evaluate(()=>{const s=[...document.querySelectorAll('section.slide')].find(x=>!x.hidden);return s?s.id:''});
async function staged(root){const S=ST[root];if(!S)return;const card=p.locator('#'+root+' .rl-card');
 for(let i=0;i<S.steps.length;i++){const q=strip(await card.locator('.rl-q, .l-q, h3, .stg-q').first().textContent().catch(()=>''))||strip(await card.textContent());
  let st=(S.steps[i].q&&q.includes(strip(S.steps[i].q).slice(0,60)))?S.steps[i]:(S.steps.slice(i).find(x=>x.q&&q.includes(strip(x.q).slice(0,60)))||S.steps[i]);
  const lab=root+' step '+(i+1)+' '+(st.task||'');
  try{
  const needTab=st.need&&/ui\.tab===?'(\w+)'/.exec(String(st.need.test||''));
  if(needTab&&!quick&&st.type==='choice'){await tap(card.locator('[data-rl-opt]').first());await tap(card.locator('[data-rl-check]'));await p.waitForTimeout(250);wrongs++;await bar(lab+' before the tab')}
  if(needTab){await tap(p.locator('#'+root+' [data-stg-tab="'+needTab[1]+'"]'));await p.waitForTimeout(300)}
  if(st.type==='order'){if(!quick){for(const it of [...st.correct].reverse())await tap(card.locator('[data-stg-item="'+it+'"]')).catch(()=>{});await tap(card.locator('[data-rl-check]'));await p.waitForTimeout(250);wrongs++;await bar(lab+' wrong order');
    const fbw=strip(await card.locator('.rl-fb').textContent().catch(()=>''));console.error('order wrong fb: '+fbw.slice(0,120));
    const left=await card.locator('.stg-pool [data-stg-item]').count();if(left<st.correct.length){const filled=card.locator('.stg-order li');for(let z=(await filled.count())-1;z>=0;z--)await tap(filled.nth(z)).catch(()=>{});}}
   for(const it of st.correct)await tap(card.locator('.stg-pool [data-stg-item="'+it+'"], [data-stg-item="'+it+'"]').first())}
  else if(st.type==='choice'){const opts=await card.locator('[data-rl-opt]').evaluateAll(es=>es.map(e=>e.getAttribute('data-rl-opt')));
   if(!quick)for(const o of opts){if(o===st.correct)continue;await tap(card.locator('[data-rl-opt="'+o.replace(/"/g,'\\"')+'"]'));await tap(card.locator('[data-rl-check]'));await p.waitForTimeout(250);wrongs++;await bar(lab+' wrong "'+o.slice(0,30)+'"')}
   await tap(card.locator('[data-rl-opt="'+String(st.correct).replace(/"/g,'\\"')+'"]'))}
  else if(st.type==='num'){const inp=card.locator('input[data-stg="n"]');
   if(!quick){await inp.fill(String(st.correct*10+7));await tap(card.locator('[data-rl-check]'));await p.waitForTimeout(250);wrongs++;await bar(lab+' wrong number')}
   await inp.fill(String(st.correct))}
  else if(st.type==='text'){const t=strip(st.model)||'This answer has enough words to be checked by the deck today.';await card.locator('textarea').fill(t)}
  else {fails.push(lab+' unknown type '+st.type);continue}
  await tap(card.locator('[data-rl-check]'));await p.waitForTimeout(300);tasks++;await bar(lab+' right');
  const nx=card.locator('.rl-nav .primary');if(!(await nx.count())){fails.push(lab+' no Next after the right answer: '+strip(await card.locator('.rl-fb').textContent().catch(()=>'')).slice(0,90));break}
  if(i<S.steps.length-1){await tap(nx);await p.waitForTimeout(350)}
  }catch(e){fails.push(lab+' '+String(e).split('\n')[0].slice(0,140));break}}}
async function sorter(id){const S=SO[id];if(!S)return;const app='#'+id;
 for(let k=0;k<S.cards.length;k++){const t=strip(await p.locator(app+' .en-sort-card').textContent().catch(()=>''));const cd=S.cards.find(x=>t.includes(strip(x[0])))||S.cards[k];
  const wrong=S.bins.map(x=>x[0]).find(x=>x!==cd[1]);
  try{if(!quick&&wrong){await tap(p.locator(app+' [data-bin="'+wrong+'"]'));await p.waitForTimeout(200);wrongs++;await bar(id+' card "'+cd[0]+'" wrong bin')}
  await tap(p.locator(app+' [data-bin="'+cd[1]+'"]'));await p.waitForTimeout(250);tasks++;await bar(id+' card "'+cd[0]+'" right bin')}catch(e){fails.push(id+' '+String(e).split('\n')[0].slice(0,140));break}}}
async function quiz(sid){// exit ticket: engine quiz, marked after the last question. Wrong answers first, then the right ones.
 const T=await p.evaluate(s=>{try{return JSON.parse(document.getElementById('lesson-tasks').textContent).filter(t=>t.slide===s)}catch(e){return []}},sid);
 const q=p.locator('#'+sid+' .quiz');console.error('quiz',sid,T.length,await q.count());if(!(await q.count())||!T.length)return;
 async function pass(right){for(let i=0;i<T.length;i++){const t=T[i];await tap(q.locator('[data-quiz-page="'+i+'"]')).catch(()=>{});await p.waitForTimeout(200);
   const val=right?t.correct:(t.options||[]).find(o=>o!==t.correct);
   if(t.kind==='choice'&&val!=null){await tap(q.locator('.quiz-item:not([hidden]) label').filter({has:p.locator('input[value="'+String(val).replace(/"/g,'\\"')+'"]')}).first()).catch(e=>fails.push(sid+' quiz '+t.id+' '+String(e).split('\n')[0].slice(0,90)))}
   else{const ta=q.locator('.quiz-item:not([hidden]) textarea, .quiz-item:not([hidden]) input[type=text], .quiz-item:not([hidden]) input[inputmode]');if(await ta.count())await ta.first().fill(right?String(t.model||t.correct||'An answer written in full.'):'wrong')}
   await p.waitForTimeout(150);await bar(sid+' quiz '+t.id+(right?' right':' wrong')+' chosen')}
  await tap(q.locator('.quiz-submit')).catch(e=>fails.push(sid+' submit '+String(e).split('\n')[0].slice(0,90)));await p.waitForTimeout(500);
  for(let i=0;i<T.length;i++){await tap(q.locator('[data-quiz-page="'+i+'"]')).catch(()=>{});await p.waitForTimeout(250);await bar(sid+' quiz '+T[i].id+(right?' right':' wrong')+' marked');tasks++}}
 await pass(false);console.error('after wrong pass tasks',tasks,'states',states);
 if(!quick){await tap(q.locator('.quiz-retry')).catch(e=>fails.push(sid+' retry '+String(e).split('\n')[0].slice(0,90)));await p.waitForTimeout(400);await pass(true)}}
async function openLabs(sid){const bs=p.locator('#'+sid+' button.h10-simgo[data-sim-open]');const n=await bs.count();
 for(let k=0;k<n;k++){await tap(bs.nth(k));await p.waitForTimeout(2500);const ok=await p.evaluate(()=>{const o=document.querySelector('.k1-simov');return !!o&&!o.hidden&&!!o.querySelector('iframe:not([hidden])')});
  if(!ok)fails.push(sid+' lab did not open');await tap(p.locator('.k1-simback'));await p.waitForTimeout(500);tasks++}}
await p.goto('file://'+path.resolve(deck));await p.waitForTimeout(3500);
const total=await p.evaluate(()=>+((document.getElementById('counter')||{}).textContent||'0/0').split('/')[1]);
await tap(p.locator('#welcome [data-go]').first());await p.waitForTimeout(1500);
const seen=['welcome'];let guard=0;
while(guard++<400&&!crashed){const sid=await cur();if(!seen.includes(sid))seen.push(sid);
 await p.waitForTimeout(600);
 const roots=await p.evaluate(s=>[...document.querySelectorAll('#'+s+' [id^="st-"]')].map(e=>e.id),sid);for(const r of roots)await staged(r);
 const sos=await p.evaluate(s=>[...document.querySelectorAll('#'+s+' .en-sort[id]')].map(e=>e.id),sid);for(const r of sos)await sorter(r);
 {const qc=await p.locator('#'+sid+' .quiz').count();if(/exit/.test(sid))console.error('exit slide',sid,qc);if(qc)await quiz(sid);}
 if(labs)await openLabs(sid);
 await bar(sid+' after');
 if(seen.length>=total)break;
 let moved=false;for(let t=0;t<25&&!crashed;t++){await tap(p.locator('footer.footer button.next')).catch(()=>{});await p.waitForTimeout(450);
  const w=p.locator('#nl-warp:visible, .nl-warp:visible');if(await w.count())await p.waitForTimeout(3300);
  if((await cur())!==sid){moved=true;break}}
 if(!moved){fails.push('could not leave '+sid);break}}
console.log(JSON.stringify({deck:path.basename(deck),browser:wk?'webkit':'chromium',size:W+'x'+H,crashed,slidesSeen:seen.length,total,tasks,wrongs,states,
 errors:errs,fails,bar:flags.length?flags:'BAR OK'},null,1));
await b.close()})().catch(e=>{console.log('RUNNER ERROR',String(e).slice(0,300));process.exit(2)});
