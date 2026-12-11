// Generic play-through for the G1 Chapter 2 decks (11 Dec 2026). Reads every staged step's task from the deck's own task list,
// tries every wrong option (or a wrong number) first, then the right answer, with the bar check after every Check.
// Also: story beats, sorters, notes cards, clash votes, Spot the mistake, comic captions and the exit ticket.
// Usage: node play.js DECK.html [WxH]   PLAYWRIGHT_BROWSER=webkit for Safari with touch.
const pw=require('/opt/npm-tools/node_modules/playwright');
const bar=require('/home/claude/kit/template/tests/barcheck.js');const labflow=require('./labflow.js');let labs=0;
const [VW,VH]=(process.argv[3]||'1024x768').split('x').map(Number);
(async()=>{const webkit=process.env.PLAYWRIGHT_BROWSER==='webkit';
const b=webkit?await pw.webkit.launch():await pw.chromium.launch({args:['--no-sandbox'],executablePath:'/usr/bin/google-chrome'});
const c=await b.newContext({viewport:{width:VW,height:VH},hasTouch:webkit});
await c.route(/script\.google\.com|googleusercontent|youtube|ytimg/,r=>r.fulfill({status:200,body:'{"ok":true}'}));
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,200)));
await p.goto('file://'+require('path').resolve(process.argv[2])+'?present=0');await p.waitForTimeout(4000);
const tap=async loc=>{if(webkit)await loc.tap({force:true});else await loc.click({force:true})};
const show=async id=>{await p.evaluate(id=>document.querySelectorAll('section.slide').forEach(x=>x.hidden=x.id!==id),id);await p.waitForTimeout(1700)};
const TASKS=await p.evaluate(()=>{const o={};JSON.parse(document.getElementById('lesson-tasks').textContent).forEach(t=>o[t.id]=t);return o});
let fails=0,states=0;const log=(ok,m)=>{if(!ok)fails++;console.log((ok?'ok  ':'FAIL')+' '+m)};
const slides=await p.evaluate(()=>[...document.querySelectorAll('main section.slide')].map(s=>s.id));
for(const sid of slides){
 const kind=await p.evaluate(id=>{const s=document.getElementById(id);if(!s)return '';if(s.querySelector('.h10-simgo'))return 'lab';if(s.querySelector('.rl-lab.stg:not(.qz-lab)'))return 'staged';if(s.classList.contains('l-story'))return 'story';
  if(s.querySelector('.en-sort'))return 'sorter';if(s.classList.contains('nc-notes'))return 'notes';if(s.querySelector('.quiz'))return 'quiz';if(s.querySelector('[data-live="choose"]'))return 'vote';
  if(s.querySelector('[data-live="mistake"]'))return 'mistake';if(s.querySelector('.en-csci-btn'))return 'comic';return 'other'},sid);
 if(kind==='other'){await show(sid);await bar.check(p,sid);states++;continue}
 await show(sid);await bar.check(p,sid+' first view');states++;
 if(kind==='staged'){const root=p.locator('#'+sid+' .rl-lab.stg').first();
  for(let step=0;step<12;step++){const tid=await root.getAttribute('data-cur-task');const t=TASKS[tid];if(!t){log(false,sid+' step '+(step+1)+' task '+tid+' not in the task list');break}
   const cd=root.locator('.rl-card');
   if(t.kind==='choice'){for(const o of t.options){if(o===t.correct)continue;await tap(cd.locator('[data-rl-opt="'+o.replace(/"/g,'\\"')+'"]'));await tap(cd.locator('[data-rl-check]'));await p.waitForTimeout(250);
     await bar.check(p,sid+' '+tid+' wrong: '+o.slice(0,30));states++;const fb=(await cd.locator('.rl-fb').textContent()).trim();if(!(fb.length>8&&!/^Yes/.test(fb)))log(false,sid+' '+tid+' wrong option "'+o+'" feedback "'+fb+'"')}
    await tap(cd.locator('[data-rl-opt="'+t.correct.replace(/"/g,'\\"')+'"]'))}
   else if(t.kind==='number'){await cd.locator('input[data-stg="n"]').fill(String(Number(t.correct)*10+7));await tap(cd.locator('[data-rl-check]'));await p.waitForTimeout(250);await bar.check(p,sid+' '+tid+' wrong number');states++;
    await cd.locator('input[data-stg="n"]').fill(String(t.correct))}
   else{await cd.locator('textarea').first().fill(t.model||'This is my answer to the question in a full sentence.')}
   await tap(cd.locator('[data-rl-check]'));await p.waitForTimeout(600);await bar.check(p,sid+' '+tid+' answered');states++;
   const rec=await p.evaluate(id=>{const l=window.StudentRecords&&StudentRecords.latest(id);return l?String(l.correct):'none'},tid);
   log(rec!=='none'&&rec!=='false',sid+' '+tid+' recorded '+rec);
   const nxt=cd.locator('.rl-nav .primary');if(!(await nxt.count()))break;const txt=(await nxt.textContent())||'';if(/Next slide/.test(txt))break;await tap(nxt);await p.waitForTimeout(1100);await bar.check(p,sid+' next step');states++}}
 if(kind==='lab'){const n=await labflow(p,sid,tap,log);labs++;await bar.check(p,sid+' after the lab');states++}
 if(kind==='story'){for(let i=0;i<9;i++){const bt=p.locator('#'+sid+' .l-beat:not([hidden]) button').first();if(!(await bt.count())||/contents/i.test(await bt.textContent()))break;await tap(bt);await p.waitForTimeout(500);await bar.check(p,sid+' beat '+(i+2));states++}}
 if(kind==='sorter'){for(let k=0;k<20;k++){const all=await p.evaluate(id=>document.querySelector('#'+id+' .en-sort').classList.contains('all'),sid);if(all)break;
   const tid=await p.evaluate(id=>document.querySelector('#'+id+' .en-sort').getAttribute('data-cur-task'),sid);const t=TASKS[tid];
   for(const o of t.options)if(o!==t.correct){await tap(p.locator('#'+sid+' [data-bin="'+o+'"]'));await p.waitForTimeout(150);await bar.check(p,sid+' '+tid+' wrong bin');states++;break}
   await tap(p.locator('#'+sid+' [data-bin="'+t.correct+'"]'));await p.waitForTimeout(200);await bar.check(p,sid+' '+tid);states++}
  log(await p.evaluate(id=>document.querySelector('#'+id+' .en-sort').classList.contains('all'),sid),sid+' sorted')}
 if(kind==='notes'){const ids=await p.evaluate(id=>[...document.querySelectorAll('#'+id+' .nc-card')].map(c=>c.dataset.nc),sid);
  for(const nid of ids){const t=TASKS[nid];for(const a of t.correct.split(' and '))await tap(p.locator('#'+sid+' .nc-card[data-nc="'+nid+'"] .nc-chips button:text-is("'+a+'")'))}
  await tap(p.locator('#'+sid+' .nc-check'));await p.waitForTimeout(500);await bar.check(p,sid+' checked');states++;
  const sum=await p.textContent('#'+sid+' .nc-sum');log(/^All /.test(sum),sid+' '+sum)}
 if(kind==='vote'){await tap(p.locator('#'+sid+' [data-click="set_pick_B"]'));await p.waitForTimeout(500);await bar.check(p,sid+' after the vote');states++}
 if(kind==='mistake'){await p.fill('#'+sid+' textarea','The higher the resistance, the lower the current passing through the lamp.');await tap(p.locator('#'+sid+' [data-s="chk"]'));await p.waitForTimeout(700);await bar.check(p,sid+' after Check');states++}
 if(kind==='comic'){await tap(p.locator('#'+sid+' .en-csci-btn'));await p.waitForTimeout(500);await bar.check(p,sid+' caption open');states++}
 if(kind==='quiz'){const ids=await p.evaluate(id=>document.querySelector('#'+id+' .quiz').dataset.quiz.split(','),sid);
  for(let i=0;i<ids.length;i++){const t=TASKS[ids[i]];const esc=t.correct.replace(/[.*+?^${}()|[\]\\]/g,'\\$&').replace(/ /g,'\\s');const opt=p.locator('#'+sid+' label:visible').filter({hasText:new RegExp('^\\s*'+esc+'\\s*$')}).first();if(await opt.count())await tap(opt);else log(false,sid+' option missing '+t.correct);
   await p.waitForTimeout(150);await bar.check(p,sid+' question '+(i+1));states++;const nx=p.locator('#'+sid+' button:visible',{hasText:/Next question/}).first();if(i<ids.length-1&&await nx.count())await tap(nx);await p.waitForTimeout(250)}
  await tap(p.locator('#'+sid+' .quiz-submit'));await p.waitForTimeout(700);await bar.check(p,sid+' marked');states++;
  const st=((await p.textContent('#'+sid+' .quiz-status'))||'').trim();log(/(\d+)\s*(out of|\/|of)\s*\1/.test(st)||/all/i.test(st),sid+' '+st.slice(0,100))}
}
bar.report();console.log(states+' states, '+labs+' labs opened');
console.log('script errors:',errs.length?errs:'none');console.log(fails||errs.length?'PLAY FAILED ('+fails+')':'PLAY OK');await b.close()})();
