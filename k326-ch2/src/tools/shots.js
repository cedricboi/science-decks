// Screenshot every slide of a deck in order. Usage: node shots.js DECK.html W H OUTDIR [id ...]
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
const [file,W,H,out]=process.argv.slice(2);const only=process.argv.slice(6);fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const c=await b.newContext({viewport:{width:+W,height:+H}});
await c.route(/script\.google\.com|googleusercontent|youtube|ytimg/,r=>r.fulfill({status:200,contentType:'text/plain',body:''}));
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,200)));
await p.goto('file://'+require('path').resolve(file));await p.waitForTimeout(3500);await p.getByText('Look at the lesson now').click().catch(()=>{});await p.waitForTimeout(400);
const ids=await p.evaluate(()=>[...document.querySelectorAll('main section.slide')].filter(s=>!s.closest('[hidden-parked]')).map(s=>s.id));
let n=0;for(const id of ids){if(only.length&&!only.includes(id)){n++;continue}
 await p.evaluate(id=>document.querySelectorAll('section.slide').forEach(x=>x.hidden=x.id!==id),id);await p.waitForTimeout(1700);
 await p.screenshot({path:out+'/'+String(n).padStart(2,'0')+'-'+id+'.png'});n++}
console.log(ids.length,'slides:',ids.join(' '));console.log('errors:',errs.length?errs:'none');await b.close()})()
