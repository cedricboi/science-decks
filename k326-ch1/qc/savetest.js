// node savetest.js TWIN.html OUTDIR : opens the twin, Studio on (E), Save editable and Save student, writes both
const pw=require('playwright'),path=require('path'),fs=require('fs');
(async()=>{const [tw,out]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const b=await pw.chromium.launch();const c=await b.newContext({viewport:{width:1280,height:720},acceptDownloads:true});await c.route(/^https?:/,r=>r.abort());
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,200)));
await p.addInitScript(()=>{try{delete window.showSaveFilePicker;window.showSaveFilePicker=undefined}catch(e){}});
await p.goto('file://'+path.resolve(tw));await p.waitForTimeout(4000);
await p.keyboard.press('e');await p.waitForTimeout(1500);
const res={};
for(const [lab,kind] of [['Save editable copy','twin'],['Save student copy','student']]){
 const dl=p.waitForEvent('download',{timeout:30000});await p.getByRole('button',{name:lab}).first().click();const d=await dl;
 const f=path.join(out,kind+'.html');await d.saveAs(f);res[kind]=fs.statSync(f).size}
console.log(JSON.stringify({res,errs}));await b.close()})().catch(e=>{console.log('ERR',String(e).slice(0,300));process.exit(2)});
