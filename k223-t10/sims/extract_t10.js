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
// Wire Workshop (game): one Hub task per level, sent when the level is passed, then the game's own two questions (11 Dec 2026)
if(fs.existsSync(D+'/ww.html')){const sl='c2-workshop';
 const LV=[['ww-l1','Level 1 (sent when level 1 is passed)','Three orders from a 12 V supply with 4.0 Ω per metre wire: heated gloves 2.0 A, hotplate 3.0 A, toaster element 1.5 A. Up to 300 points an order.'],
  ['ww-l2','Level 2 (sent when level 2 is passed)','Three orders with 1.0 m of wire from a 12 V supply, choosing the thickness: kettle element 3.0 A, grill element 6.0 A, hand warmer 1.5 A. Up to 300 points an order.'],
  ['ww-l3','Level 3 (sent when level 3 is passed)','Three charging orders from a 6.0 V supply with 2.0 Ω per metre wire, using Q = It: battery pack 600 C in 5.0 minutes, torch 90 C in 30 s, radio 240 C in 4.0 minutes. Up to 300 points an order.']];
 for(const [id,q,m] of LV)out.push({id,slide:sl,kind:'written',question:q,options:[],correct:'',model:m,unit:''});
 for(const q of grabQ('ww.html')){if(!LABS[sl].tasks.includes(q.id))throw 'ww task '+q.id;
  if(q.type==='mc'){const options=q.opts.map(plain),a=typeof q.ans==='number'?q.ans:'ABCD'.indexOf(q.ans);out.push({id:q.id,slide:sl,kind:'choice',question:plain(q.stem),options,correct:options[a],model:plain(q.model||options[a]).replace(/^[A-D]\.\s+/,''),unit:''})}
  else out.push({id:q.id,slide:sl,kind:q.type==='num'?'number':'written',question:plain(q.stem),options:[],correct:q.type==='num'?q.ans:'',model:plain(q.model||''),unit:q.unit||'m'})}}
for(const [sl,L] of Object.entries(LABS)){if(L.sim==='ww'&&!fs.existsSync(D+'/ww.html'))continue;const got=out.filter(t=>t.slide===sl).map(t=>t.id);if(got.join()!==L.tasks.join())throw sl+' ids '+got+' vs '+L.tasks}
fs.writeFileSync(D+'/tasks.json',JSON.stringify(out,null,1));console.log(out.length,'tasks:',out.map(t=>t.id+'('+t.kind+')').join(' '));
const nomodel=out.filter(t=>!t.model);if(nomodel.length)console.log('no model answer:',nomodel.map(t=>t.id).join(' '));
