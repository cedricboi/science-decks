const pw=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await pw.chromium.launch({args:['--no-sandbox'],executablePath:'/usr/bin/google-chrome'});
for(const [w,h] of [[1024,768],[820,1180],[1280,720]]){const p=await b.newPage({viewport:{width:w,height:h}});const errs=[];p.on('pageerror',e=>errs.push(String(e)));
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(1500);
let fb=0,n=0;for(const q of await p.$$('.q.mcq')){const ops=await q.$$('.op');for(const o of ops){await o.click();n++;const t=await q.$eval('.fb',e=>e.textContent.trim());if(t.length>3)fb++}}
const wq=await p.$$('.q.wq');for(const q of wq){await (await q.$('.show')).click()}const models=await p.$$eval('.q.wq .model',m=>m.filter(x=>!x.hidden).length);
const steps=await p.$$('.gc-step');let ok=0;for(const s of steps){const op=await s.$('.op[data-ok="1"]');if(op){await op.click();ok++;continue}const i=await s.$('input');if(i){const a=await i.getAttribute('data-ans');await i.fill(a);await (await s.$('.chk')).click();await p.waitForTimeout(100);const t=await s.$eval('.fb',e=>e.textContent);if(/orrect|Yes/i.test(t))ok++}}
const small=await p.evaluate(()=>{let m=99;document.querySelectorAll('body *').forEach(e=>{if(e.children.length===0&&e.textContent.trim()&&e.offsetParent){const f=parseFloat(getComputedStyle(e).fontSize);if(f<m)m=f}});return m});
console.log(w+'x'+h,'options',n,'with feedback',fb,'| model answers shown',models,'of',wq.length,'| calc steps ok',ok,'of',steps.length,'| smallest text',small,'px | errors',errs.length?errs:'none');await p.close()}
await b.close()})();
