// Studio test for the G1 Chapter 2 twins (11 Dec 2026): open the twin, open the Studio (E), change a key idea heading and hide one slide,
// build both saved copies, then reopen each copy and check the heading, the hidden slide, the Contents slide, the lab cards and script errors.
// Usage: node studio.js TWIN.html KEYIDEA_ID HIDE_ID
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs'),path=require('path');
const [file,keyId,hideId]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});let fails=0;
const c=await b.newContext({viewport:{width:1366,height:768}});await c.route(/script\.google\.com|googleusercontent|youtube|ytimg/,r=>r.fulfill({status:200,body:'{"ok":true}'}));
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,160)));
await p.goto('file://'+path.resolve(file));await p.waitForTimeout(4000);
await p.keyboard.press('e');await p.waitForTimeout(2500);const has=await p.evaluate(()=>typeof window.__sxBuild);
console.log((has==='function'?'ok  ':'FAIL')+' E opens the Studio: '+has);if(has!=='function'){fails++}
const mark='Studio test heading '+Date.now()%10000;
const r=await p.evaluate(([k,h,mark])=>{const E=window.__sxE;if(!E||!E.made||!E.made[k])return 'no made slide '+k;E.made[k].html=E.made[k].html.replace(/(<h1[^>]*>)[\s\S]*?(<\/h1>)/,'$1'+mark+'$2');if(E.hide.indexOf(h)<0)E.hide.push(h);if(E.order&&E.order.length)E.order=E.order.filter(x=>x!==h);return 'ok'},[keyId,hideId,mark]);
console.log((r==='ok'?'ok  ':'FAIL')+' heading changed and slide hidden: '+r);if(r!=='ok')fails++;
for(const kind of ['twin','student']){let h='';try{h=await p.evaluate(k=>window.__sxBuild(k).html,kind)}catch(e){console.log('FAIL build '+kind+': '+e);fails++;continue}
 const out='/tmp/studio-'+kind+'-'+path.basename(file);fs.writeFileSync(out,h);
 const q=await c.newPage();const e2=[];q.on('pageerror',e=>e2.push(String(e).slice(0,160)));await q.goto('file://'+out);await q.waitForTimeout(4500);
 const s=await q.evaluate(([k,h,mark])=>{const S=[...document.querySelectorAll('main section.slide')];const kk=document.getElementById(k);
   const order=(window.__sxE&&window.__sxE.order)||[];
   return {n:S.length,head:kk?kk.textContent.includes(mark):false,hidden:(window.__sxE&&window.__sxE.hide||[]).includes(h),contents:!!document.getElementById('sx-contents'),labs:document.querySelectorAll('.h10-simhost').length}},[keyId,hideId,mark]);
 const blobs=t=>[...t.matchAll(/<script type="text\/plain" id="(g1c2-sim-[a-z]+)"[^>]*>([^<]*)<\/script>/g)].map(m=>m[1]+':'+require('crypto').createHash('sha256').update(m[2].trim()).digest('hex').slice(0,12)).join(' ');
 const b0=blobs(fs.readFileSync(file,'utf8')),b1=blobs(h);const same=b0===b1;if(!same)fails++;console.log((same?'ok  ':'FAIL')+' '+kind+' copy keeps the simulations byte for byte: '+(b1||'none'));
 const lab=await q.evaluate(()=>{const g=document.querySelector('.h10-simgo');return g?g.closest('section').id:''});
 if(lab){await q.evaluate(id=>document.querySelectorAll('section.slide').forEach(x=>x.hidden=x.id!==id),lab);await q.waitForTimeout(1500);
  await require('./labflow.js')(q,lab,async l=>l.click(),(ok,m)=>{if(!ok)fails++;console.log((ok?'ok  ':'FAIL')+' '+kind+' copy: '+m)})}
 await q.keyboard.press('e');await q.waitForTimeout(2000);const st=await q.evaluate(()=>typeof window.__sxBuild==='function');
 const ok=s.head&&s.hidden&&s.contents&&s.labs>0&&!e2.length&&(kind==='twin'?st:!st);if(!ok)fails++;
 console.log((ok?'ok  ':'FAIL')+' '+kind+' copy '+Math.round(h.length/1024)+' KB reopened | slides '+s.n+', new heading '+s.head+', slide hidden '+s.hidden+', Contents '+s.contents+', lab cards '+s.labs+', Studio '+(st?'present':'absent')+', script errors '+(e2.join(' ')||'none'));await q.close()}
console.log('script errors:',errs.length?errs:'none');console.log(fails||errs.length?'STUDIO TEST FAILED':'STUDIO TEST OK');await b.close()})();
