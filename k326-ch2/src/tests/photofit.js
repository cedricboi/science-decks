// photofit.js: clicks through every step of the lab and photo slides at seven screen sizes, from an iPad to a very large screen, and
// checks that the picture never covers the question card and nothing leaves the screen or goes under the bottom strip.
// Usage: node photofit.js DECK.html <slide id> [more ids]   Prints PICTURES FIT (all sizes) when nothing is wrong.
// The checks before this one stopped at 1440 px wide. A picture sized from the screen width covered the card on a
// 1707 px laptop screen (22 Nov 2026), because the slide stops growing at 1360 px.
const {chromium}=require('playwright');const path=require('path');
const SIZES=process.env.FIT_SIZES?process.env.FIT_SIZES.split(",").map(s=>s.split("x").map(Number)):[[1024,768],[1280,720],[1366,768],[1440,900],[1707,960],[1920,1080],[2560,1440]];
(async()=>{const F=path.resolve(process.argv[2]),ids=process.argv.slice(3);const b=await chromium.launch({args:['--no-sandbox'],executablePath:'/usr/bin/google-chrome'});let bad=0,views=0;
for(const [w,h] of SIZES){const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+F);await p.waitForTimeout(1600);await p.evaluate(()=>document.body.classList.add('lb-presenter'));
 for(const id of ids){await p.evaluate(id=>deckGo(id),id);await p.waitForTimeout(800);let last='';
  for(let k=0;k<16;k++){const r=await p.evaluate(id=>{const s=document.getElementById(id);const R=e=>e.getBoundingClientRect();
    const pic=[...s.querySelectorAll('svg.rl-svg, .rl-fig img')].filter(e=>R(e).width>60)[0],card=s.querySelector('.rl-card'),foot=R(document.querySelector('footer.footer')).top,out=[];
    const a=pic&&R(pic),c=card&&card.offsetWidth?R(card):null;
    if(a&&c&&Math.min(a.right,c.right)-Math.max(a.left,c.left)>4&&Math.min(a.bottom,c.bottom)-Math.max(a.top,c.top)>4)out.push('the picture covers the card by '+Math.round(Math.min(a.right,c.right)-Math.max(a.left,c.left))+' px');
    if(a&&(a.left<-1||a.right>innerWidth+1))out.push('the picture leaves the screen');if(c&&c.right>innerWidth+1)out.push('the card leaves the screen');
    if(a&&a.bottom>foot+1)out.push('the picture goes under the bottom strip');
    return {key:(s.querySelector('.rl-stages')||{}).innerText+'|'+((s.querySelector('.rl-card')||{}).innerText||'').slice(0,60)+'|'+(a?Math.round(a.width):0),out:out}},id);
   if(r.key===last)break;last=r.key;views++;if(r.out.length){bad++;console.log('FIX ',w+'x'+h,id,'step',k+1+':',r.out.join('; '));}
   const opts=await p.$$(`#${id} .rl-opts button`);let ok=false;for(const o of opts){if(ok)break;try{await o.click({timeout:300});}catch(e){}const chk=await p.$(`#${id} [data-rl-check]`);if(chk){try{await chk.click({timeout:300})}catch(e){}}await p.waitForTimeout(200);ok=!!(await p.$(`#${id} .rl-fb.good`));}
   const nx=await p.$(`#${id} .rl-card button:has-text("Next")`);if(!nx)break;await nx.click({timeout:800}).catch(()=>{});await p.waitForTimeout(600);}}
 console.log('   '+w+'x'+h+' done');
 await p.close();}
console.log('checked '+views+' views');console.log(bad?'PICTURES DO NOT FIT':'PICTURES FIT (all sizes)');await b.close();})();
