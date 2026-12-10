// Screenshot a staged slide after answering some steps. Usage: node state.js DECK.html WxH slideId OUT.png ans1 ans2 ... (prefix n: for a number)
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const [file,size,id,out,...ans]=process.argv.slice(2);const [W,H]=size.split('x').map(Number);
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const c=await b.newContext({viewport:{width:W,height:H}});
await c.route(/script\.google\.com|googleusercontent|youtube/,r=>r.fulfill({status:200,body:'{"ok":true}'}));const p=await c.newPage();
await p.goto('file://'+require('path').resolve(file)+'?present=0');await p.waitForTimeout(3500);
await p.evaluate(id=>document.querySelectorAll('section.slide').forEach(x=>x.hidden=x.id!==id),id);await p.waitForTimeout(1500);const cd=p.locator('#'+id+' .rl-card');
for(let i=0;i<ans.length;i++){const a=ans[i];if(a.startsWith('n:'))await cd.locator('input[data-stg="n"]').fill(a.slice(2));else await cd.locator('[data-rl-opt="'+a+'"]').click();
 await cd.locator('[data-rl-check]').click();await p.waitForTimeout(600);if(i<ans.length-1){await cd.locator('.rl-nav .primary').click();await p.waitForTimeout(1000)}}
await p.screenshot({path:out});await b.close()})()
