// node shootall.js DECK OUTDIR [WxH] : one screenshot of every lesson slide, walking with the footer Next
const pw=require('playwright'),path=require('path'),fs=require('fs');
(async()=>{const [deck,out,sz]=process.argv.slice(2);const [W,H]=(sz||'1024x768').split('x').map(Number);fs.mkdirSync(out,{recursive:true});
const b=await pw.chromium.launch();const c=await b.newContext({viewport:{width:W,height:H}});await c.route(/^https?:/,r=>r.abort());const p=await c.newPage();
await p.goto('file://'+path.resolve(deck)+'?present=0');await p.waitForTimeout(3800);
const cur=()=>p.evaluate(()=>{const s=[...document.querySelectorAll('section.slide')].find(x=>!x.hidden);return s?s.id:''});
const total=await p.evaluate(()=>+((document.getElementById('counter')||{}).textContent||'0/0').split('/')[1]);
await p.screenshot({path:out+'/00-welcome.png'});
await p.locator('#welcome [data-go]').first().click();await p.waitForTimeout(1500);
const seen=['welcome'];let i=1;
while(seen.length<total){const sid=await cur();if(!seen.includes(sid)){seen.push(sid);await p.waitForTimeout(1900);await p.screenshot({path:out+'/'+String(i).padStart(2,'0')+'-'+sid+'.png'});i++}
 if(seen.length>=total)break;
 let moved=false;for(let t=0;t<25;t++){await p.locator('footer.footer button.next').click().catch(()=>{});await p.waitForTimeout(400);if(await p.locator('#nl-warp:visible,.nl-warp:visible').count())await p.waitForTimeout(3300);if((await cur())!==sid){moved=true;break}}
 if(!moved)break}
console.log(out,seen.length,total);await b.close()})();
