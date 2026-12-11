const fs=require('fs'),vm=require('vm');
function grab(s,start){const i=s.indexOf(start);if(i<0)throw start;let d=0,j=i+start.length-1;for(;j<s.length;j++){const c=s[j];if(c==='[')d++;else if(c===']'){d--;if(d===0)break}}return s.slice(i+start.length-1,j+1)}
function consts(s){const ctx={fr:x=>String(x)};for(const m of s.matchAll(/const (F\w*)=('(?:[^'\\]|\\.)*'|"(?:[^"\\]|\\.)*"|`[^`]*`);/g)){try{ctx[m[1]]=vm.runInNewContext(m[2],ctx)}catch(e){}}return ctx}
const out={};
for(const [k,start] of [['aa','const QS=['],['mb','const QS=['],['rr','const QUESTIONS=['],['cd','const QS=['],['il','const QS=['],['gr','const QUESTIONS=['],['pr','const QUESTIONS=['],['rl','var QS = ['],['ep','var QS=['],['ch','const QS = ['],['ru','var QS = [']]){
 const s=fs.readFileSync(k+'.html','utf8');const ctx=consts(s);
 const arr=vm.runInNewContext(grab(s,start),ctx);
 out[k]=arr.map(q=>({id:q.id,type:q.type||q.kind,q:q.q||q.text||q.stem,opts:q.opts,ans:q.ans??q.answer,model:q.model||q.ms||(typeof q.answer==='string'?q.answer:''),marks:q.marks,mk:q.mk}));
}
console.log(JSON.stringify(out,null,1));
