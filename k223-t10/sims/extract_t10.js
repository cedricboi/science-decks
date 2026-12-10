// Reads each T10 simulation's own question list into the deck's Hub tasks (sims/tasks.json). 11 Dec 2026.
const fs=require('fs');const D=__dirname;
function grabQ(file){const s=fs.readFileSync(D+'/'+file,'utf8');const i=s.search(/const Q\s*=\s*\[/);if(i<0)throw file;const a=s.indexOf('[',i);const r=s.slice(a).search(/\n\s*\];/);
 return Function('"use strict";return ('+s.slice(a,a+r).trim()+'\n])')()}
const LABS=JSON.parse(fs.readFileSync(D+'/labs.json','utf8'));const SLIDE={};for(const [sl,L] of Object.entries(LABS))SLIDE[L.sim+':'+L.key]=sl;
const SUP={'0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹','-':'⁻','−':'⁻'};
const plain=s=>String(s==null?'':s).replace(/<sup>(.*?)<\/sup>/g,(m,x)=>x.split('').map(c=>SUP[c]||c).join('')).replace(/<[^>]+>/g,'').replace(/&nbsp;|&#160;/g,' ').replace(/&amp;/g,'&');
const out=[];
for(const [sim,file] of [['cl','cl.html'],['cb','cb.html']]){
 for(const q of grabQ(file)){const sl=SLIDE[sim+':'+q.part];if(!sl)throw 'no slide for '+sim+' '+q.part;
  const want=LABS[sl].tasks;if(!want.includes(q.id))throw 'task id '+q.id+' not in labs.json for '+sl;
  let kind,options=[],correct='',model=plain(q.model||'');
  if(q.type==='mc'){kind='choice';const keys=Array.isArray(q.opts)?q.opts.map((_,i)=>'ABCD'[i]):Object.keys(q.opts);const get=k=>Array.isArray(q.opts)?q.opts['ABCD'.indexOf(k)]:q.opts[k];
   options=keys.map(k=>plain(get(k)));const a=typeof q.ans==='number'?'ABCD'[q.ans]:q.ans;correct=plain(get(a));if(!model)model=correct}
  else if(q.type==='num'){kind='number';correct=q.ans;if(!model)model=String(q.ans)+(q.unit?' '+q.unit:'')}
  else{kind='written';if(!model)model=plain(Array.isArray(q.ans)?q.ans.join(', '):(q.ans||''))}
  out.push({id:q.id,slide:sl,kind,question:plain(q.stem),options,correct,model,unit:q.unit||''})}}
for(const [sl,L] of Object.entries(LABS)){if(L.sim==='ww')continue;const got=out.filter(t=>t.slide===sl).map(t=>t.id);if(got.join()!==L.tasks.join())throw sl+' ids '+got+' vs '+L.tasks}
fs.writeFileSync(D+'/tasks.json',JSON.stringify(out,null,1));console.log(out.length,'tasks:',out.map(t=>t.id+'('+t.kind+')').join(' '));
const nomodel=out.filter(t=>!t.model);if(nomodel.length)console.log('no model answer:',nomodel.map(t=>t.id).join(' '));
