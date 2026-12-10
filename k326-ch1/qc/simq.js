const fs=require('fs');
function grab(file){const s=fs.readFileSync(file,'utf8');const i=s.indexOf('const Q=[');if(i<0)throw file;const rest=s.slice(i+8);const m=rest.search(/\n\];?\s*\n/);return rest.slice(0,m+2).replace(/;\s*$/,'');}
const ev=t=>Function('"use strict";return ('+t+')')();
for(const f of process.argv.slice(2)){const Q=ev(grab(f));console.log(JSON.stringify(Q.map(q=>({id:q.id,type:q.type,stem:q.stem,opts:q.opts,ans:q.ans,model:q.model,ok:q.ok,why:q.why})),null,1));}
