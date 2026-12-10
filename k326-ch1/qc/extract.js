// node extract.js DECK.html > cfg.json : every Staged(), Sorter() and QuizPhotos() config in the deck, evaluated with stubs
const fs=require('fs');const s=fs.readFileSync(process.argv[2],'utf8');
function grab(name){const out=[];const re=new RegExp('\\b'+name+'\\(\\{','g');let m;
 while((m=re.exec(s))){let i=m.index+name.length+1,d=0,q=null,j=i;
  for(;j<s.length;j++){const c=s[j];if(q){if(c==='\\'){j++;continue}if(c===q)q=null;continue}
   if(c==="'"||c==='"'||c==='`'){q=c;continue}if(c==='/'&&s[j+1]==='/'){j=s.indexOf('\n',j);continue}
   if(c==='{'||c==='['||c==='(')d++;else if(c==='}'||c===']'||c===')'){d--;if(d===0){j++;break}}}
  out.push(s.slice(i,j))}return out}
const stub=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>'':stub,apply:()=>stub});
const P=new Proxy({},{has:(t,k)=>!['Math','Number','String','JSON','Array','Object','undefined','NaN','Infinity','isNaN','parseFloat'].includes(k),get:(t,k)=>k===Symbol.unscopables?undefined:stub});
function ev(txt){try{return Function('P','with(P){return ('+txt+')}')(P)}catch(e){return {err:String(e).slice(0,100)}}}
const ser=o=>JSON.parse(JSON.stringify(o,(k,v)=>typeof v==='function'?(v===stub?undefined:'fn:'+String(v).slice(0,300)):v));
const res={Staged:grab('Staged').map(ev).map(ser),Sorter:grab('Sorter').map(ev).map(ser),QuizPhotos:grab('QuizPhotos').map(ev).map(ser)};
console.log(JSON.stringify(res,null,1));
