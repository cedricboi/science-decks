// Studio test (K223 Topic 10, 11 Dec 2026): open the Studio twin, open the Studio, build both saved copies (Save editable copy and Save student copy),
// check each still holds the lab blocks (the bridge, its style and the Coming soon lab cards), then open each saved copy and check the lab slides.
// Usage: node studio-t10.js TWIN.html lab-slide-id [lab-slide-id ...]
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
const [file,...labs]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});let fails=0;
const c=await b.newContext({viewport:{width:1366,height:768}});await c.route(/script\.google\.com|googleusercontent|youtube/,r=>r.fulfill({status:200,body:'{"ok":true}'}));
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,160)));
await p.goto('file://'+require('path').resolve(file));await p.waitForTimeout(4000);
let has=await p.evaluate(()=>typeof window.__sxBuild);
if(has!=='function'){await p.keyboard.press('e');await p.waitForTimeout(2500);has=await p.evaluate(()=>typeof window.__sxBuild)}
console.log('studio build function:',has);if(has!=='function'){console.log('STUDIO TEST FAILED');await b.close();process.exit(1)}
const src=await p.evaluate(()=>{const s=document.getElementById('studio-src');return s?s.textContent.length:0});console.log('studio-src stored:',src,'characters');
for(const kind of ['twin','student']){const h=await p.evaluate(k=>window.__sxBuild(k).html,kind);const out='/tmp/studio-'+kind+'-t10.html';fs.writeFileSync(out,h);
 const bridge=h.includes('id="t10-sim-run"'),style=h.includes('id="t10-sim-style"'),hosts=labs.every(s=>new RegExp('id="'+s+'"[\\s\\S]{0,2000}?h10-soon').test(h));
 const ok=bridge&&style&&hosts;if(!ok)fails++;console.log((ok?'ok  ':'FAIL')+' '+kind+' copy | '+Math.round(h.length/1024)+' KB, bridge '+bridge+', style '+style+', lab cards '+hosts);
 const q=await c.newPage();const e2=[];q.on('pageerror',e=>e2.push(String(e).slice(0,160)));await q.goto('file://'+out);await q.waitForTimeout(4000);
 let all=true;for(const s of labs){await q.evaluate(id=>document.querySelectorAll('section.slide').forEach(x=>x.hidden=x.id!==id),s);await q.waitForTimeout(900);
  const r=await q.evaluate(s=>({card:!!document.querySelector('#'+s+' .h10-simcard'),pill:!!document.querySelector('#'+s+' .h10-soonpill'),bridge:!!window.t10Sim,vis:(()=>{const e=document.querySelector('#'+s+' .h10-simcard');return !!(e&&e.getBoundingClientRect().height>50)})()}),s);
  if(!(r.card&&r.pill&&r.bridge&&r.vis))all=false}
 const ok2=all&&!e2.length;if(!ok2)fails++;console.log((ok2?'ok  ':'FAIL')+' '+kind+' copy reopened | lab cards and bridge '+all+', script errors '+(e2.join(' ')||'none'));await q.close()}
console.log('script errors:',errs.length?errs:'none');console.log(fails||errs.length?'STUDIO TEST FAILED':'STUDIO TEST OK');await b.close()})();
