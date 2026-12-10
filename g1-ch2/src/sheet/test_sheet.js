const pw=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await pw.chromium.launch({args:['--no-sandbox'],executablePath:'/usr/bin/google-chrome'});const p=await b.newPage({viewport:{width:1024,height:768}});const errs=[];p.on('pageerror',e=>errs.push(String(e)));
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(1500);
await p.evaluate(()=>document.querySelectorAll('input.bl').forEach(i=>{i.value=JSON.parse(i.dataset.a)[0];i.dispatchEvent(new Event('input',{bubbles:true}))}));
const outs=[];for(const g of await p.$$('.pc-go')){await g.evaluate(e=>e.click());await p.waitForTimeout(200)}
const res=await p.$$eval('.pcheck output',o=>o.map(x=>x.textContent.trim()));
const over=await p.evaluate(()=>[...document.querySelectorAll('section.page')].map(s=>{const f=s.querySelector('footer');if(!f)return null;const fb=f.getBoundingClientRect().top;let m=0;[...s.children].forEach(c=>{if(c!==f&&c.tagName!=='CANVAS'){const r=c.getBoundingClientRect();if(r.height)m=Math.max(m,r.bottom)}});return Math.round(fb-m)}));
console.log('blanks',await p.$$eval('input.bl',i=>i.length),'| checks:',res.join(' / '),'| space above footer per page:',over.join(','),'| errors',errs.length?errs:'none');await b.close()})();
