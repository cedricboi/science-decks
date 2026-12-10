// node smalltext.js FILE.html WxH : every visible text element whose computed font size is under 12 px (all pages shown)
const pw=require('playwright'),path=require('path');
(async()=>{const [f,sz]=process.argv.slice(2);const [W,H]=(sz||'1024x768').split('x').map(Number);const b=await pw.chromium.launch();const p=await b.newPage({viewport:{width:W,height:H}});
await p.route(/^https?:/,r=>r.abort());await p.goto('file://'+path.resolve(f));await p.waitForTimeout(2500);
const r=await p.evaluate(()=>{document.querySelectorAll('.page').forEach(x=>{x.classList.add('show');x.hidden=false;x.style.display=''});
 const out={};const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
 while((n=w.nextNode())){const t=n.textContent.trim();if(!t)continue;const e=n.parentElement;const cs=getComputedStyle(e);if(cs.display==='none'||cs.visibility==='hidden')continue;
  let fs=parseFloat(cs.fontSize);if(e.closest('svg')){const svg=e.closest('svg');const r=e.getBoundingClientRect?e.getBoundingClientRect():null;const bb=svg.getBoundingClientRect();const vb=svg.viewBox&&svg.viewBox.baseVal;if(vb&&vb.width)fs=fs*bb.width/vb.width}
  if(fs<11.95){const k=(e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className)+'|'+e.tagName+'|'+fs.toFixed(1);out[k]=out[k]||{n:0,eg:t.slice(0,50)};out[k].n++}}
 return out});
console.log(JSON.stringify(r,null,1));await b.close()})();
