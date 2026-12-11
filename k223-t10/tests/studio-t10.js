// Studio test (K223 Topic 10, 11 Dec 2026): open the Studio twin, open the Studio, build both saved copies (Save editable copy and Save student copy),
// check each still holds the lab blocks (the bridge, its style, each simulation byte for byte, the Open cards and any Coming soon card),
// then open each saved copy, open every built lab and check it loads on its part. Updated 11 Dec 2026 when Charge Lab and Circuit Bench went in.
// Usage: node studio-t10.js TWIN.html lab-slide-id[:soon] ...   (":soon" = the card should still say Coming soon)
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
const [file,...args]=process.argv.slice(2);const labs=args.map(a=>a.split(':')[0]),SOON=new Set(args.filter(a=>/:soon$/.test(a)).map(a=>a.split(':')[0]));
const crypto=require('crypto');const SHA={};for(const m of fs.readFileSync(__dirname+'/../sims/embed_t10.py','utf8').matchAll(/'(\w\w)': '([0-9a-f]{64})'/g))SHA[m[1]]=m[2];
const blobs=h=>{const o={};for(const m of h.matchAll(/<script type="text\/plain" id="t10-sim-(\w\w)"[^>]*>([^<]*)<\/script>/g))o[m[1]]=crypto.createHash('sha256').update(Buffer.from(m[2].trim(),'base64')).digest('hex');return o};
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});let fails=0;
const c=await b.newContext({viewport:{width:1366,height:768}});await c.route(/script\.google\.com|googleusercontent|youtube/,r=>r.fulfill({status:200,body:'{"ok":true}'}));
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,160)));
await p.goto('file://'+require('path').resolve(file));await p.waitForTimeout(4000);
let has=await p.evaluate(()=>typeof window.__sxBuild);
if(has!=='function'){await p.keyboard.press('e');await p.waitForTimeout(2500);has=await p.evaluate(()=>typeof window.__sxBuild)}
console.log('studio build function:',has);if(has!=='function'){console.log('STUDIO TEST FAILED');await b.close();process.exit(1)}
const src=await p.evaluate(()=>{const s=document.getElementById('studio-src');return s?s.textContent.length:0});console.log('studio-src stored:',src,'characters');
for(const kind of ['twin','student']){const h=await p.evaluate(k=>window.__sxBuild(k).html,kind);const out='/tmp/studio-'+kind+'-t10.html';fs.writeFileSync(out,h);
 const bridge=h.includes('id="t10-sim-run"'),style=h.includes('id="t10-sim-style"'),hosts=labs.every(s=>{const m=h.match(new RegExp('id="'+s+'"[\\s\\S]*?</section>'));if(!m)return false;return SOON.has(s)?/h10-soon/.test(m[0]):/data-sim-open=/.test(m[0])&&!/h10-soon/.test(m[0])}),bl=blobs(h),okb=Object.keys(bl).length>0&&Object.entries(bl).every(([k,v])=>v===SHA[k]);
 const ok=bridge&&style&&hosts&&okb;if(!ok)fails++;console.log((ok?'ok  ':'FAIL')+' '+kind+' copy | '+Math.round(h.length/1024)+' KB, bridge '+bridge+', style '+style+', lab cards '+hosts+', simulations byte for byte '+okb+' '+JSON.stringify(Object.keys(bl)));
 const q=await c.newPage();const e2=[];q.on('pageerror',e=>e2.push(String(e).slice(0,160)));await q.goto('file://'+out);await q.waitForTimeout(4000);
 let all=true;for(const s of labs){await q.evaluate(id=>document.querySelectorAll('section.slide').forEach(x=>x.hidden=x.id!==id),s);await q.waitForTimeout(900);
  const r=await q.evaluate(s=>({card:!!document.querySelector('#'+s+' .h10-simcard'),pill:!!document.querySelector('#'+s+' .h10-soonpill'),bridge:!!window.t10Sim,vis:(()=>{const e=document.querySelector('#'+s+' .h10-simcard');return !!(e&&e.getBoundingClientRect().height>50)})()}),s);
  let opened=true;if(!SOON.has(s)){const key=await q.getAttribute('#'+s+' .h10-simgo','data-sim-open');await q.click('#'+s+' .h10-simgo');await q.waitForTimeout(4000);const f=q.frames().find(x=>x.name()==='sim-'+key);
   opened=!!f&&(await f.evaluate(k=>((window.__SIMQ||'').includes('part='+k)||k==='workshop')&&document.title.length>0&&document.body.innerText.length>200,key));await q.click('.h10-simback');await q.waitForTimeout(500);opened=opened&&!(await q.evaluate(k=>!!document.querySelector('iframe[name="sim-'+k+'"]'),key));console.log('     '+s+' opened on its part and closed in the '+kind+' copy: '+opened)}
  if(!(r.card&&r.bridge&&r.vis&&opened&&(SOON.has(s)?r.pill:!r.pill)))all=false}
 const ok2=all&&!e2.length;if(!ok2)fails++;console.log((ok2?'ok  ':'FAIL')+' '+kind+' copy reopened | lab cards and bridge '+all+', script errors '+(e2.join(' ')||'none'));await q.close()}
console.log('script errors:',errs.length?errs:'none');console.log(fails||errs.length?'STUDIO TEST FAILED':'STUDIO TEST OK');await b.close()})();
