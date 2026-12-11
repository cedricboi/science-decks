// Render every figure of a lesson's content.js into one HTML page for checking. Usage: node figs.js L2 > /tmp/figs-L2.html
const fs=require('fs'),vm=require('vm');const L=process.argv[2];
const figs=[];const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const ctx={console,Math,JSON,LIGHT:'#FBF6EA',EPH:{},document:{querySelectorAll:()=>[],addEventListener(){},getElementById:()=>null},
 svg:(h,label,body)=>'<svg class="rl-svg" viewBox="0 0 760 '+h+'" role="img" aria-label="'+esc(label)+'">'+body+'</svg>',
 ph:(k)=>'<div style="background:#ccd;padding:30px">photo: '+k+'</div>',CalcFig:o=>()=>'<pre>'+esc(JSON.stringify(o.rows))+'</pre>',
 QuizPhotos(){},Sorter(){},Staged(c){c.steps.forEach(s=>{if(s.fig)figs.push([c.id+' '+(s.task||''),s.fig])})}};
ctx.window=ctx;vm.createContext(ctx);vm.runInContext(fs.readFileSync('graphs.js','utf8'),ctx);vm.runInContext(fs.readFileSync(L+'/content.js','utf8'),ctx);
let seen=new Set(),out='<html><body style="background:#222;color:#fff;font:14px sans-serif;margin:0">';
for(const [n,f] of figs){const h=f({},false);if(seen.has(h))continue;seen.add(h);if(h.startsWith('<div style')||h.startsWith('<pre'))continue;out+='<div style="display:inline-block;width:480px;margin:4px;vertical-align:top"><div>'+n+'</div>'+h.replace('class="rl-svg"','style="width:480px"')+'</div>'}
console.log(out+'</body></html>');
