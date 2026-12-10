// WebKit full walk: mode=go uses the deck's goSlide on every slide, mode=key presses ArrowRight; taps first visible button on each slide; opens sims only if SIMS=1
const {webkit}=require('playwright');const path=require('path');
(async()=>{const f=path.resolve(process.argv[2]);const mode=process.argv[3]||'go';const b=await webkit.launch();const c=await b.newContext({viewport:{width:1024,height:768},hasTouch:true});
await c.route(/script\.google\.com|googleusercontent|youtube|ytimg/,r=>r.fulfill({status:200,body:''}));
const p=await c.newPage();let crashed=false;const errs=[];p.on('crash',()=>crashed=true);p.on('pageerror',e=>errs.push(String(e).slice(0,120)));
const W=ms=>p.waitForTimeout(ms).catch(()=>{});
await p.goto('file://'+f+'?present=0').catch(()=>crashed=true);await W(4000);
const ids=crashed?[]:await p.evaluate(()=>{const S=[...document.querySelectorAll('.stage>.slide')];const m=S[1]?S[1].dataset.module:'';return S.filter(s=>s.dataset.module===m||!m).map(s=>s.id)}).catch(()=>[]);
let n=0,last='';for(const id of ids){if(crashed)break;last=id;
 if(mode==='go')await p.evaluate(id=>deckGo(id),id).catch(e=>errs.push('nav:'+String(e).slice(0,80)));else await p.keyboard.press('ArrowRight').catch(()=>{crashed=true});
 await W(1300);if(crashed)break;
 const cur=await p.evaluate(()=>{const s=[...document.querySelectorAll('.stage>.slide')].find(x=>!x.hidden);return s?s.id:''}).catch(()=>'');
 const t=p.locator(`#${cur} button:visible`).first();
 if(cur&&await t.count().catch(()=>0)){const tx=await t.innerText().catch(()=>'');if(process.env.SIMS==='1'||!/Tap to open/.test(tx)){await t.tap({timeout:2000}).catch(()=>{});await W(1500)}}
 n++}
console.log(path.basename(f),mode,'slides',n,'of',ids.length,'crashed',crashed,crashed?'at '+last:'','errors',errs.length,JSON.stringify(errs.slice(0,2)));await b.close().catch(()=>{})})();
