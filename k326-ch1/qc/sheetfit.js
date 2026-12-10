// node sheetfit.js SHEET.html : in print media, every .page must be one A4 high and its content must stop above the footer; also the PDF page count
const pw=require('playwright'),path=require('path');
(async()=>{const f=process.argv[2];const b=await pw.chromium.launch();const p=await b.newPage({viewport:{width:900,height:1200}});
await p.route(/^https?:/,r=>r.abort());await p.goto('file://'+path.resolve(f));await p.waitForTimeout(2500);await p.evaluate(()=>window.dispatchEvent(new Event('beforeprint')));await p.emulateMedia({media:'print'});await p.waitForTimeout(800);
const r=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((pg,i)=>{const R=pg.getBoundingClientRect();const ft=pg.querySelector('footer');const fy=ft?ft.getBoundingClientRect().top:R.bottom;
 let low=0;[...pg.querySelectorAll('*')].forEach(e=>{if(e.closest('footer')||e.classList.contains('ink')||e.tagName==='CANVAS')return;const r=e.getBoundingClientRect();if(r.height&&getComputedStyle(e).display!=='none')low=Math.max(low,r.bottom)});
 return {i,h:Math.round(R.height),gapToFooter:Math.round(fy-low),footerSize:ft?getComputedStyle(ft).fontSize:''}}));
const pdf=await p.pdf({format:'A4',printBackground:true,preferCSSPageSize:true});const pages=(pdf.toString('latin1').match(/\/Type\s*\/Page[^s]/g)||[]).length;
console.log(JSON.stringify({pages:r.length,pdfPages:pages,A4px:1123,detail:r}));await b.close()})();
