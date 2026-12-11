// Screenshot each simulation's real opening screen on its part (sims/shot-<key>.png). Usage: node shot_t10.js [key ...]
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const D=__dirname;
const ALL=[['cl.html','?part=charge','charge'],['cl.html','?part=flow','flow'],['cb.html','?part=emf','emf'],['cb.html','?part=wire','wire'],['ww.html','','workshop']];
const only=process.argv.slice(2);
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
for(const [f,q,o] of ALL){if(only.length&&!only.includes(o))continue;
 const c=await b.newContext({viewport:{width:1280,height:800}});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,120)));
 await p.goto('file://'+D+'/'+f+q);await p.waitForTimeout(3500);await p.screenshot({path:D+'/shot-'+o+'.png'});console.log(o,await p.title(),errs.length?errs:'no errors');await c.close()}
await b.close()})()
