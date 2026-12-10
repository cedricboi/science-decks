const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
for(const [f,q,o] of [['explorer.html','?part=race','race'],['explorer.html','?part=order','order'],['raybench.html','?part=see','see'],['raybench.html','?part=cells','cells'],['dispatch.html','','dispatch']]){
 const p=await (await b.newContext({viewport:{width:1280,height:800}})).newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,120)));
 await p.goto('file:///home/claude/t9/sims/'+f+q);await p.waitForTimeout(3500);await p.screenshot({path:'/home/claude/t9/sims/shot-'+o+'.png'});console.log(o,await p.title(),errs);await p.close()}
await b.close()})()
