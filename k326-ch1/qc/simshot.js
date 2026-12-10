const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [f,o] of [['newsims/pend.html','newsims/pend.png'],['newsims/thermo.html','newsims/thermo.png']]){
 const p=await b.newPage({viewport:{width:1280,height:800}});const er=[];p.on('pageerror',e=>er.push(String(e)));
 await p.goto('file://'+require('path').resolve(f));await p.waitForTimeout(2500);await p.screenshot({path:o});console.log(f,'errors',er.length,er.slice(0,2));await p.close()}
await b.close()})();
