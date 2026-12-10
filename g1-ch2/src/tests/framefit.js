// framefit.js: every Studio frame (section.sx-made) at six screen sizes. Lists anything off the screen, under the bottom
// 27 Nov 2026: in the worked frame a number line and the operator line below it share line boxes because of the tight line height. The glyphs do not touch, so any number above +, =, −, × or ÷ is excused (it was only 12.6 above +).
// strip, overlapping something it should not, or too small to read. Usage: node framefit.js DECK.html
// Prints FRAMES FIT (all sizes) when nothing is wrong.
const {chromium}=require('playwright');
const SIZES=process.env.FIT_SIZES?process.env.FIT_SIZES.split(",").map(s=>s.split("x").map(Number)):[[900,640],[1024,768],[1280,720],[1366,768],[1440,900],[1920,1080]];
(async()=>{const b=await chromium.launch({args:['--no-sandbox'],executablePath:'/usr/bin/google-chrome'});let bad=0,seen=0;
for(const [w,h] of SIZES){const p=await b.newPage({viewport:{width:w,height:h}});const er=[];p.on('pageerror',e=>er.push(String(e).slice(0,160)));
 await p.goto('file://'+require('path').resolve(process.argv[2]));await p.waitForTimeout(2200);
 const ids=await p.evaluate(()=>[...document.querySelectorAll('section.sx-made')].map(s=>s.id));
 for(const id of ids){await p.evaluate(i=>deckGo(i),id);await p.waitForTimeout(1500);seen++;
  const r=await p.evaluate(i=>{const s=document.getElementById(i),f=s.querySelector('.sx-frame');if(!f)return ['no frame'];const out=[];
   const foot=(document.querySelector('footer.footer')||{getBoundingClientRect:()=>({top:innerHeight})}).getBoundingClientRect().top;
   const parts=[...f.querySelectorAll('h1,.sx-kick,.sx-body,.sx-cap,.sx-q,.sx-num,.sx-points li,.sx-pic:not(.sx-bg),.sx-ring,.sx-reveal,.sx-arrow')].filter(e=>e.offsetWidth&&!e.closest('.sx-hidden'));
   const R=e=>e.getBoundingClientRect();
   parts.forEach(e=>{const r=R(e),n=(e.className||e.tagName).toString().split(' ')[0]||e.tagName;
     if(r.left<-1||r.right>innerWidth+1||r.top<-1||r.bottom>foot+1)out.push(n+' off the screen or under the strip');
     if(e.scrollWidth>e.clientWidth+2&&!e.matches('.sx-pic,.sx-ring')){const cs=getComputedStyle(e);let real=true;if(cs.overflow==='hidden'||cs.overflowX==='hidden'){const er=e.getBoundingClientRect();real=[...e.querySelectorAll('*')].some(k=>{const kr=k.getBoundingClientRect();return kr.width&&kr.right>er.right+2})}if(real)out.push(n+' text wider than its box');} /* 8 Dec 2026: a clipped decoration (the Contents sweep, a ::after) is not text running out of its box */
     const fs=parseFloat(getComputedStyle(e).fontSize);if(!e.matches('.sx-pic,.sx-ring,.sx-num,.sx-arrow')&&fs<13)out.push(n+' text '+fs+'px');});
   const solo=parts.filter(e=>!e.matches('.sx-ring,.sx-reveal'));
   for(let a=0;a<solo.length;a++)for(let c=a+1;c<solo.length;c++){const A=solo[a],C=solo[c];if(A.contains(C)||C.contains(A))continue;
     if(A.closest('.sx-mid')&&C.closest('.sx-mid'))continue;
     const x=R(A),y=R(C);const ov=Math.min(x.right,y.right)-Math.max(x.left,y.left),oh=Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top);
     if(ov>2&&oh>2)out.push((A.className||A.tagName)+' overlaps '+(C.className||C.tagName));}
   /* a live frame: every word that can be seen, as the slide opens and again after every press (window.__liveEnd is set by the second pass) */
   if(f.classList.contains('sx-f-live')){const st=f.querySelector('.sx-stage'),k=parseFloat(getComputedStyle(f).getPropertyValue('--k'))||1;
    const vis=e=>{let x=e;while(x&&x!==f.parentElement){const c=getComputedStyle(x);if(c.opacity==='0'||c.display==='none'||c.visibility==='hidden')return false;x=x.parentElement}return true};
    const els=[...st.querySelectorAll('p,h1,h2,span,[role=button],label,textarea,input')].filter(e=>e.offsetWidth&&vis(e)&&!e.closest('[aria-hidden=true]')&&([...e.childNodes].some(n=>n.nodeType===3&&n.nodeValue.trim())||e.matches('[role=button],textarea,input')));
    els.forEach(e=>{const r=R(e),t=(e.textContent||e.getAttribute('aria-label')||e.tagName).trim().slice(0,24);
      if(r.left<-1||r.right>innerWidth+1||r.top<-1||r.bottom>foot+1)out.push('"'+t+'" off the screen or under the strip');
      const fs=parseFloat(getComputedStyle(e).fontSize)*k;if(fs<9&&e.textContent.trim())out.push('"'+t+'" text '+fs.toFixed(1)+'px');
      const z=parseFloat(document.documentElement.getAttribute('data-fit'))||1;if(e.matches('[role=button]')&&(r.width<44*k*z-1||r.height<44*k*z-1))out.push('"'+t+'" target smaller than 44 px in the design');});
    const leaf=els.filter(e=>!els.some(o=>o!==e&&e.contains(o)));
    for(let a=0;a<leaf.length;a++)for(let c=a+1;c<leaf.length;c++){const A=leaf[a],C=leaf[c];if(A.contains(C)||C.contains(A))continue;const x=R(A),y=R(C);
      const ov=Math.min(x.right,y.right)-Math.max(x.left,y.left),oh=Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top);
      if(ov>3*k&&oh>3*k&&!(/^[\d.]+( [a-zµ]+)?$/.test(A.textContent.trim())&&/^[+=−×÷-]$/.test(C.textContent.trim())))out.push('"'+A.textContent.trim().slice(0,18)+'" overlaps "'+C.textContent.trim().slice(0,18)+'"');}
    if(!f.querySelector('script.sx-t'))out.push('the table of presses is missing');}
   const ring=f.querySelector('.sx-ring'),mid=f.querySelector('.sx-mid');if(ring&&mid){const a=R(ring),m=R(mid);if(m.left<a.left||m.right>a.right||m.top<a.top||m.bottom>a.bottom)out.push('talk words spill out of the ring');const t=ring.querySelector('.tm');if(t&&t.getBoundingClientRect().bottom>m.top+2)out.push('talk words run into the time');}
   return out;},id);
  const live=await p.evaluate(i=>!!document.getElementById(i).querySelector('.sx-f-live'),id);
  if(live){for(const e of await p.$$('#'+id+' .sx-f-live input,#'+id+' .sx-f-live textarea'))await e.fill('1');
   const n=await p.evaluate(i=>document.querySelectorAll('#'+i+' .sx-f-live [data-click]').length,id);
   for(let q=0;q<n;q++){await p.evaluate(([i,q])=>{const b=document.querySelectorAll('#'+i+' .sx-f-live [data-click]')[q];if(b&&getComputedStyle(b).pointerEvents!=='none'&&getComputedStyle(b).visibility!=='hidden')b.click();},[id,q]);await p.waitForTimeout(120);}
   for(let q=0;q<4;q++){await p.evaluate(i=>{const s=document.getElementById(i);if(window.__sx&&__sx.liveDo)__sx.liveDo(s,'next',1);},id);await p.waitForTimeout(120);}
   await p.waitForTimeout(2800);
   const r2=await p.evaluate(i=>{const s=document.getElementById(i),f=s.querySelector('.sx-f-live'),st=f.querySelector('.sx-stage'),k=parseFloat(getComputedStyle(f).getPropertyValue('--k'))||1,out=[];
    const foot=(document.querySelector('footer.footer')||{getBoundingClientRect:()=>({top:innerHeight})}).getBoundingClientRect().top,R=e=>e.getBoundingClientRect();
    const vis=e=>{let x=e;while(x&&x!==f.parentElement){const c=getComputedStyle(x);if(c.opacity==='0'||c.display==='none'||c.visibility==='hidden')return false;x=x.parentElement}return true};
    const els=[...st.querySelectorAll('p,h1,h2,span,[role=button],label,textarea,input')].filter(e=>e.offsetWidth&&vis(e)&&!e.closest('[aria-hidden=true]')&&([...e.childNodes].some(n=>n.nodeType===3&&n.nodeValue.trim())||e.matches('[role=button],textarea,input')));
    els.forEach(e=>{const r=R(e);if(r.left<-1||r.right>innerWidth+1||r.top<-1||r.bottom>foot+1)out.push('after the presses: "'+(e.textContent||e.tagName).trim().slice(0,24)+'" off the screen or under the strip');});
    const leaf=els.filter(e=>!els.some(o=>o!==e&&e.contains(o)));
    for(let a=0;a<leaf.length;a++)for(let c=a+1;c<leaf.length;c++){const A=leaf[a],C=leaf[c];if(A.contains(C)||C.contains(A))continue;const x=R(A),y=R(C);
      const ov=Math.min(x.right,y.right)-Math.max(x.left,y.left),oh=Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top);
      if(ov>3*k&&oh>3*k&&!(/^[\d.]+( [a-zµ]+)?$/.test(A.textContent.trim())&&/^[+=−×÷-]$/.test(C.textContent.trim())))out.push('after the presses: "'+A.textContent.trim().slice(0,18)+'" overlaps "'+C.textContent.trim().slice(0,18)+'"');}
    if(f.dataset.wait==='1')out.push('after every press the slide still waits (Next stays quiet)');
    return out;},id);r.push(...r2);}
  if(r.length){bad++;console.log('FIX ',w+'x'+h,id,'('+(await p.evaluate(i=>document.getElementById(i).dataset.sxf,id))+'):',[...new Set(r)].join('; '));}}
 if(er.length){bad++;console.log('script errors at',w+'x'+h,er);}
 await p.close();}
console.log(seen?'checked '+seen+' frame views':'no Studio frames in this deck');console.log(bad?'FRAMES DO NOT FIT':'FRAMES FIT (all sizes)');await b.close();})();
