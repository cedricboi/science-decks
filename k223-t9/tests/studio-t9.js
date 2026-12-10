// Studio test (11 Dec 2026): open the Studio twin, open the Studio, build both saved copies (Save editable copy and Save student copy),
// check each still holds the simulations byte for byte and the bridge, then open each saved copy and open one lab in it.
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs'),crypto=require('crypto');
const [file,slide,key,title]=process.argv.slice(2);
const SHA={ex:'bdb65859a3313431658c4a150f7546bd1c3f37084def9f371a2c5fbc0c96872f',rb:'44c61378100da3118d0eeffe4c5ad0373494f1a6f787854a60978c6e8e18a086',sd:'bab17c2918f6665dff2f9fed1e36c9b040238348155f107d2a02c4fa0c14b41a'};
function blobs(h){const out={};const re=/<script type="text\/plain" id="t9-sim-(\w+)"[^>]*>([^<]*)<\/script>/g;let m;while(m=re.exec(h))out[m[1]]=crypto.createHash('sha256').update(Buffer.from(m[2],'base64')).digest('hex');return out}
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});let fails=0;
const c=await b.newContext({viewport:{width:1366,height:768}});await c.route(/script\.google\.com|googleusercontent|youtube/,r=>r.fulfill({status:200,body:'{"ok":true}'}));
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,160)));
await p.goto('file://'+require('path').resolve(file));await p.waitForTimeout(4000);
let has=await p.evaluate(()=>typeof window.__sxBuild);
if(has!=='function'){await p.keyboard.press('e');await p.waitForTimeout(2500);has=await p.evaluate(()=>typeof window.__sxBuild)}
if(has!=='function'){for(const t of [/Studio/i,/Edit/i]){const bt=p.getByRole('button',{name:t}).first();if(await bt.count()){await bt.click().catch(()=>{});await p.waitForTimeout(2500);has=await p.evaluate(()=>typeof window.__sxBuild);if(has==='function')break}}}
console.log('studio build function:',has);if(has!=='function'){console.log('STUDIO TEST FAILED');await b.close();process.exit(1)}
for(const kind of ['twin','student']){const h=await p.evaluate(k=>window.__sxBuild(k).html,kind);const out='/tmp/studio-'+kind+'-'+key+'.html';fs.writeFileSync(out,h);
 const bl=blobs(h),bridge=h.includes('id="t9-sim-run"'),host=h.includes('data-sim-open="'+key+'"');const okb=Object.keys(bl).length&&Object.entries(bl).every(([k,v])=>v===SHA[k]);
 const ok=okb&&bridge&&host;if(!ok)fails++;console.log((ok?'ok  ':'FAIL')+' '+kind+' copy | '+Math.round(h.length/1024)+' KB, sims '+JSON.stringify(Object.fromEntries(Object.entries(bl).map(([k,v])=>[k,v===SHA[k]?'byte for byte':'CHANGED'])))+', bridge '+bridge+', lab slide '+host);
 const q=await c.newPage();const e2=[];q.on('pageerror',e=>e2.push(String(e).slice(0,160)));await q.goto('file://'+out);await q.waitForTimeout(4000);
 await q.evaluate(id=>document.querySelectorAll('section.slide').forEach(x=>x.hidden=x.id!==id),slide);await q.waitForTimeout(1200);
 await q.click('#'+slide+' .h10-simgo');await q.waitForTimeout(4500);const f=q.frames().find(x=>x.name()==='sim-'+key);const t=f?await f.title():'none';
 const ok2=!!f&&title.length&&t.includes(title)&&!e2.length;if(!ok2)fails++;console.log((ok2?'ok  ':'FAIL')+' '+kind+' copy reopened | lab '+slide+' opens "'+t+'", script errors '+(e2.join(' ')||'none'));await q.close()}
console.log('script errors:',errs.length?errs:'none');console.log(fails||errs.length?'STUDIO TEST FAILED':'STUDIO TEST OK');await b.close()})();
