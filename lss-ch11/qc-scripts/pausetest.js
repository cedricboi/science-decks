// node pausetest.js SIM.html : counts rAF callbacks per 800ms while running, after deck pause msg, after resume, after visibility hidden, after pagehide
const pw=require('playwright');const path=require('path');
(async()=>{const f=path.resolve(process.argv[2]);const b=await pw.chromium.launch();const p=await b.newPage({viewport:{width:1180,height:820}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{window.__n=0;const r=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=cb=>r(t=>{window.__n++;cb(t)});
 let vs='visible';Object.defineProperty(document,'visibilityState',{get:()=>vs});Object.defineProperty(document,'hidden',{get:()=>vs==='hidden'});window.__vis=v=>{vs=v;document.dispatchEvent(new Event('visibilitychange'))};});
await p.goto('file://'+f);await p.waitForTimeout(1500);
// start something: click the first enabled amber/primary button
for(const sel of (process.env.CLICKS||'').split(',').filter(Boolean).concat(['button.primary:not([disabled])'])){const h=await p.$(sel);if(h){try{await h.click({timeout:1500});await p.waitForTimeout(400)}catch(e){}}}
if(!process.env.CLICKS)for(const sel of ['button.primary:not([disabled])','.amber:not([disabled])','button:not([disabled])']){const h=await p.$(sel);if(h){try{await h.click({timeout:1500});break}catch(e){}}}
await p.waitForTimeout(600);
const win=async()=>{const a=await p.evaluate(()=>window.__n);await p.waitForTimeout(800);return (await p.evaluate(()=>window.__n))-a};
const r={};r.run=await win();
await p.evaluate(()=>window.postMessage({type:'pause'},'*'));await p.waitForTimeout(200);r.msgPause=await win();
await p.evaluate(()=>window.postMessage({type:'resume'},'*'));await p.waitForTimeout(200);r.msgResume=await win();
await p.evaluate(()=>window.__vis('hidden'));await p.waitForTimeout(200);r.hidden=await win();
await p.evaluate(()=>window.__vis('visible'));await p.waitForTimeout(200);r.visible=await win();
await p.evaluate(()=>window.dispatchEvent(new PageTransitionEvent('pagehide',{persisted:true})));await p.waitForTimeout(200);r.pagehide=await win();
await p.evaluate(()=>window.dispatchEvent(new PageTransitionEvent('pageshow',{persisted:true})));await p.waitForTimeout(200);r.pageshow=await win();
const ok=r.run>5&&r.msgPause<=1&&r.msgResume>5&&r.hidden<=1&&r.visible>5&&r.pagehide<=1&&r.pageshow>5;
console.log(path.basename(f),JSON.stringify(r),'errors',errs.length,ok?'PAUSE OK':'CHECK');await b.close();})();
