// node shotstep.js DECK cfg.json slideId rootId step(1-based) [wrongOpt|right] out.png [WxH]
const pw=require('playwright'),path=require('path'),fs=require('fs');
(async()=>{const [deck,cf,sid,root,stepS,mode,out,sz]=process.argv.slice(2);const [W,H]=(sz||'1024x768').split('x').map(Number);
const cfg=JSON.parse(fs.readFileSync(cf));const S=cfg.Staged.find(s=>s.id===root);
const b=await pw.chromium.launch();const c=await b.newContext({viewport:{width:W,height:H}});await c.route(/^https?:/,r=>r.abort());const p=await c.newPage();
await p.goto('file://'+path.resolve(deck));await p.waitForTimeout(3500);
await p.evaluate(id=>{document.querySelectorAll('section.slide').forEach(x=>x.hidden=x.id!==id)},sid);await p.waitForTimeout(900);
const card=p.locator('#'+root+' .rl-card');const step=+stepS;
async function ans(st,val){const nt=st.need&&/ui\.tab===?'(\w+)'/.exec(String(st.need.test||''));if(nt)await p.click('#'+root+' [data-stg-tab="'+nt[1]+'"]');
 if(st.type==='choice')await card.locator('[data-rl-opt="'+val+'"]').click();else if(st.type==='num')await card.locator('input[data-stg="n"]').fill(String(val));
 else if(st.type==='text')await card.locator('textarea').fill(String(st.model||'A sentence long enough for the check to accept it here.').replace(/<[^>]+>/g,''));
 else if(st.type==='order'){for(const it of (val===st.correct?st.correct:[...st.correct].reverse()))await card.locator('[data-stg-item="'+it+'"]').first().click()}
 await card.locator('[data-rl-check]').click();await p.waitForTimeout(400)}
for(let i=0;i<step-1;i++){await ans(S.steps[i],S.steps[i].correct);await card.locator('.rl-nav .primary').click();await p.waitForTimeout(500)}
const st=S.steps[step-1];if(mode==='right')await ans(st,st.correct);else if(mode!=='none')await ans(st,st.type==='num'?st.correct*10+7:(st.type==='order'?null:mode));
await p.waitForTimeout(600);await p.screenshot({path:out});
const m=await p.evaluate(()=>{const fy=document.querySelector('footer.footer').getBoundingClientRect().top;const s=[...document.querySelectorAll('section.slide')].find(x=>!x.hidden);const r=[...s.querySelectorAll('.rl-card,.rl-fig')].map(e=>[e.className.slice(0,20),Math.round(e.getBoundingClientRect().top),Math.round(e.getBoundingClientRect().bottom)]);return {fy,r}});
console.log(JSON.stringify(m));await b.close()})();
