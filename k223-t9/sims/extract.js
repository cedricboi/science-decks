// Reads each simulation's own question list into the deck's Hub tasks (sims/tasks.json).
const fs=require('fs');
function grabQ(file){const s=fs.readFileSync(file,'utf8');const i=s.indexOf('const Q=[');if(i<0)throw file;const r=s.slice(i).search(/\n\s*\];/);
 const body=s.slice(i+8,i+r).trim()+']';return Function('"use strict";return ('+body+')')()}
const SLIDE={race:'e1-race-lab',order:'e1-order-lab',see:'e2-see-lab',cells:'e2-cells-lab'};
const out=[];const add=(id,slide,kind,question,options,correct,model)=>out.push({id,slide,kind,question,options:options||[],correct:correct??'',model:model||''});
const rid=(q)=>/-own$/.test(q.id)?q.id+'-'+q.part:q.id;
const SUP={'0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹','-':'⁻','−':'⁻'};
const plain=s=>String(s==null?'':s).replace(/<sup>(.*?)<\/sup>/g,(m,x)=>x.split('').map(c=>SUP[c]||c).join('')).replace(/<[^>]+>/g,'').replace(/&nbsp;/g,' ').replace(/&amp;/g,'&');
grabQ('explorer.html').forEach(q=>{const sl=SLIDE[q.part];
 if(q.type==='mc')add(rid(q),sl,'choice',plain(q.stem),q.opts.map(plain),plain(q.opts[q.ans]),plain(q.model||''));
 else if(q.type==='num')add(rid(q),sl,'number',plain(q.stem),[],q.ans,plain(q.model||''));
 else add(rid(q),sl,'written',plain(q.stem),[],'',plain(q.model||(Array.isArray(q.ans)?q.ans.join(', '):q.ans)||''))});
grabQ('raybench.html').forEach(q=>{const sl=SLIDE[q.part];
 if(q.type==='mc'){const L=Object.keys(q.opts);add(rid(q),sl,'choice',plain(q.stem),L.map(k=>plain(q.opts[k])),plain(q.opts[q.ans]),plain(q.model||''))}
 else if(q.type==='num')add(rid(q),sl,'number',plain(q.stem),[],q.ans,plain(q.model||''));
 else add(rid(q),sl,'written',plain(q.stem),[],'',plain(q.model||''))});
grabQ('dispatch.html').forEach(q=>add(q.id,'e2-dispatch',q.type==='num'?'number':'written',plain(q.stem),[],q.type==='num'?q.ans:'',plain(q.model||'')));
fs.writeFileSync('tasks.json',JSON.stringify(out,null,1));
out.forEach(t=>console.log(t.id,t.slide,t.kind,'|',t.question.slice(0,70),'|',String(t.correct).slice(0,40)));
