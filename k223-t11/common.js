/* Guided calculation (kit, 6 Dec 2026). The readings table and the calculator the student keys every number into.
   Taken from the LSS Chapter 10 Heat deck (figCalc), made reusable. Classes renamed h10- to gc-.
   Use:  var figDens = CalcFig({caption:'Coloured water in the Rise and Fall Lab',
                                head:['Temperature','Mass / g','Volume / cm³'],
                                rows:[['30 °C','99.6','100.0'],['80 °C','99.6','102.5']]});
         then fig:figDens on every step of the Staged() guided calculation (see example-density.js). */
function CalcFig(o){return function(){
 var t='<table class="gc-read"><caption>'+o.caption+'</caption><thead><tr>'+o.head.map(function(h){return '<th>'+h+'</th>'}).join('')+'</tr></thead><tbody>'+o.rows.map(function(r){return '<tr>'+r.map(function(c){return '<td>'+c+'</td>'}).join('')+'</tr>'}).join('')+'</tbody></table>';
 var keys=['7','8','9','÷','4','5','6','×','1','2','3','−','0','.','C','+'];
 var c='<div class="gc-calc" role="group" aria-label="Calculator" data-pick-cue="Tap the keys"><output class="gc-calc-out" aria-live="polite">0</output><div class="gc-calc-keys">'+keys.map(function(k){return '<button type="button" data-ck="'+k+'">'+k+'</button>'}).join('')+'<button type="button" data-ck="=" class="eq">=</button></div></div>';
 return '<div class="gc-calcfig">'+t+c+'</div>'}}
document.addEventListener('click',function(e){var b=e.target&&e.target.closest&&e.target.closest('.gc-calc [data-ck]');if(!b)return;var box=b.closest('.gc-calc'),out=box.querySelector('output'),k=b.dataset.ck,S=box.__s||(box.__s={a:null,op:null,cur:'',fresh:false});
 function show(v){out.textContent=v===''?'0':v}
 function calc(){var x=parseFloat(S.a),y=parseFloat(S.cur);if(isNaN(x)||isNaN(y))return null;var r=S.op==='÷'?(y===0?NaN:x/y):S.op==='×'?x*y:S.op==='−'?x-y:x+y;if(isNaN(r))return 'Error';return String(Math.round(r*1e6)/1e6)}
 if(k==='C'){S.a=null;S.op=null;S.cur='';S.fresh=false;show('');return}
 if(/[0-9.]/.test(k)){if(S.fresh){S.cur='';S.fresh=false}if(k==='.'&&S.cur.indexOf('.')>=0)return;if(S.cur.length>=10)return;S.cur+=k;show(S.cur);return}
 if(k==='='){if(S.op&&S.cur!==''){var r=calc();if(r!==null){show(r);S.cur=r==='Error'?'':r;S.a=null;S.op=null;S.fresh=true}}return}
 if(S.cur===''&&S.a===null)return;if(S.op&&S.cur!==''&&!S.fresh&&S.a!==null){var r2=calc();if(r2!==null&&r2!=='Error'){S.a=r2;show(r2)}}else if(S.cur!=='')S.a=S.cur;S.op=k;S.cur='';S.fresh=false});




/* ---------- lab slides: the photo and credit of each simulation the teacher is building ---------- */
var LAB_PHOTOS=__LABPH__;
[].forEach.call(document.querySelectorAll('[data-labph]'),function(img){var r=EPH[img.getAttribute('data-labph')];if(r)img.src=r.src});
[].forEach.call(document.querySelectorAll('[data-labcr]'),function(p){var r=EPH[p.getAttribute('data-labcr')];if(r)p.textContent=r.credit||''});

/* ---------- comic breaks: "The science behind the joke" opens the caption under the strip.
   The panels shrink by the caption's extra height (--cap), so nothing goes under the bottom strip. ---------- */
(function(){function fitCap(box){var t=box.querySelector('.en-csci-t');if(!t||t.hidden)return;
  box.style.setProperty('--cap',Math.max(0,t.offsetHeight-44+4)+'px');}
 document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.en-csci-btn');if(!b)return;var box=b.closest('.en-comic'),t=box&&box.querySelector('.en-csci-t');if(!t)return;
  t.hidden=false;b.setAttribute('aria-expanded','true');fitCap(box);
  try{t.animate([{opacity:0,transform:'translateY(8px)'},{opacity:1,transform:'none'}],{duration:320,easing:'cubic-bezier(.16,.84,.24,1)',fill:'backwards'})}catch(err){}});
 window.addEventListener('resize',function(){[].forEach.call(document.querySelectorAll('.en-comic'),fitCap)});})();


/* Notes cards (6 December 2026): the code for every notes page. Paste at the end of the deck's content.js.
   Each section.nc-notes carries <script type="application/json" class="nc-data"> with, for every card id:
   {"ans": ["Conduction","Convection"], "model": "full model answer for the Hub", "fb": ["Correct. ...", "Not yet. <hint question>"]}.
   The photo comes from the deck's photo list: <img data-ncph="photoKey">. Mention the key in content.js
   (the build keeps only photos that content.js names), for example in NC_PHOTOS below.
   Each card is one Hub question: its task id is the card's data-nc, recorded with StudentRecords.answer on the first Check,
   the same way the lab-slide bridge records a simulation's answers. The tasks themselves are added in the build script (make_notes.py prints them). */
var NC_PHOTOS=__NCPH__;
(function(){[].forEach.call(document.querySelectorAll('section.nc-notes'),function(S){var A={};try{A=JSON.parse(S.querySelector('script.nc-data').textContent)}catch(e){return}
 [].forEach.call(S.querySelectorAll('[data-ncph]'),function(img){try{var r=EPH[img.getAttribute('data-ncph')];if(r)img.src=r.src}catch(e){}});
 var cards=[].slice.call(S.querySelectorAll('.nc-card')),chk=S.querySelector('.nc-check'),sum=S.querySelector('.nc-sum'),sent={};
 function picks(c){return [].slice.call(c.querySelectorAll('.nc-chips button[aria-pressed="true"]')).map(function(b){return b.textContent})}
 function ready(){chk.disabled=!cards.every(function(c){return picks(c).length})}
 S.addEventListener('click',function(e){var b=e.target.closest('.nc-chips button');
  if(b){var on=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',on);var c=b.closest('.nc-card');c.classList.remove('ok','no');c.querySelector('.nc-mark').textContent='';c.querySelector('.nc-fb').hidden=true;c.querySelector('.nc-what').hidden=false;sum.hidden=true;ready();return}
  if(e.target.closest('.nc-check')&&!chk.disabled){var n=0;cards.forEach(function(c){var id=c.dataset.nc,p=picks(c),want=A[id].ans,ok=p.length===want.length&&want.every(function(w){return p.indexOf(w)>=0});if(ok)n++;
    c.classList.toggle('ok',ok);c.classList.toggle('no',!ok);c.querySelector('.nc-mark').textContent=ok?'✓':'✗';var fb=c.querySelector('.nc-fb');fb.textContent=A[id].fb[ok?0:1];fb.hidden=false;c.querySelector('.nc-what').hidden=true;
    if(!sent[id]){sent[id]=1;try{if(window.StudentRecords)StudentRecords.answer(id,p.join(' and '),ok,A[id].model)}catch(x){}}});
   sum.textContent=n===cards.length?'All '+['','','two','three','four'][cards.length]+' parts are correct :D':n+' of '+cards.length+' parts are correct. Read the feedback, change your taps, then check again.';sum.hidden=false}});});
})();

/* ---------- K223 Topic 11: circuit symbols and circuit diagrams, drawn from coordinates (no values are scaled, so no scale applies).
   sym(kind,x,y,vert) draws one symbol centred at (x,y) on a wire that runs left to right (vert: up and down). It first covers
   the wire under the symbol, so draw the wires first. Kinds: cell, battery, lamp, res, vres, fuse, swo (open switch),
   swc (closed switch), amm, vol, led. The long line of a cell is its positive terminal, drawn on the left (top when vert). ---------- */
var CW=4;
function wl(a,b,c,d,w,col){return '<path d="M'+a+' '+b+'L'+c+' '+d+'" stroke="'+(col||INK)+'" stroke-width="'+(w||CW)+'" fill="none" stroke-linecap="round"/>'}
function wp(d){return '<path d="'+d+'" stroke="'+INK+'" stroke-width="'+CW+'" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'}
function arrowHead(x,y,ang){var a=ang*Math.PI/180,p=function(r,t){return (x+r*Math.cos(a+t)).toFixed(1)+' '+(y+r*Math.sin(a+t)).toFixed(1)};return '<path d="M'+p(11,Math.PI-0.5)+'L'+x+' '+y+'L'+p(11,Math.PI+0.5)+'" stroke="'+INK+'" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'}
var SYMHALF={cell:10,battery:28,lamp:24,res:34,vres:34,fuse:34,swo:28,swc:28,amm:24,vol:24,led:22};
function sym(k,x,y,vert){var h=SYMHALF[k],s='<rect x="'+(x-h+1)+'" y="'+(y-5)+'" width="'+(2*h-2)+'" height="10" fill="'+LIGHT+'"/>',t='';
 if(k==='cell')s+=wl(x-9,y-28,x-9,y+28)+wl(x+9,y-14,x+9,y+14,7);
 if(k==='battery')s+=wl(x-27,y-28,x-27,y+28)+wl(x-11,y-14,x-11,y+14,7)+wl(x-11,y,x+11,y)+wl(x+11,y-28,x+11,y+28)+wl(x+27,y-14,x+27,y+14,7);
 if(k==='res'||k==='vres')s+='<rect x="'+(x-34)+'" y="'+(y-13)+'" width="68" height="26" fill="#fff" stroke="'+INK+'" stroke-width="'+CW+'"/>';
 if(k==='vres')s+=wl(x-28,y+28,x+26,y-26,3)+arrowHead(x+28,y-28,-45);
 if(k==='fuse')s+='<rect x="'+(x-34)+'" y="'+(y-12)+'" width="68" height="24" fill="#fff" stroke="'+INK+'" stroke-width="'+CW+'"/>'+wl(x-34,y,x+34,y,3);
 if(k==='swo'||k==='swc')s+='<circle cx="'+(x-26)+'" cy="'+y+'" r="5" fill="'+INK+'"/><circle cx="'+(x+26)+'" cy="'+y+'" r="5" fill="'+INK+'"/>'+(k==='swo'?wl(x-26,y,x+20,y-28):wl(x-26,y,x+26,y-3));
 if(k==='led')s+='<path d="M'+(x-15)+' '+(y-17)+'L'+(x-15)+' '+(y+17)+'L'+(x+14)+' '+y+'Z" fill="#fff" stroke="'+INK+'" stroke-width="3.5" stroke-linejoin="round"/>'+wl(x+15,y-17,x+15,y+17)+wl(x-2,y-22,x+12,y-38,3)+arrowHead(x+14,y-40,-45)+wl(x+11,y-17,x+25,y-33,3)+arrowHead(x+27,y-35,-45);
 if(k==='lamp'||k==='amm'||k==='vol'){s+='<circle cx="'+x+'" cy="'+y+'" r="24" fill="#fff" stroke="'+INK+'" stroke-width="'+CW+'"/>';
  if(k==='lamp')s+=wl(x-17,y-17,x+17,y+17,3.5)+wl(x+17,y-17,x-17,y+17,3.5);
  else t='<text x="'+x+'" y="'+(y+10)+'" text-anchor="middle" class="t11-sv-m">'+(k==='amm'?'A':'V')+'</text>'}
 return '<g'+(vert?' transform="rotate(90 '+x+' '+y+')"':'')+'>'+s+'</g>'+t}
function lbl(t,x,y,a,cls){return '<text x="'+x+'" y="'+y+'" text-anchor="'+(a||'middle')+'" class="'+(cls||'t11-sv-t')+'">'+t+'</text>'}
function card11(w,h){return '<rect x="0" y="0" width="'+w+'" height="'+h+'" rx="22" fill="'+LIGHT+'"/>'}

function svgN(w,h,label,body){return '<svg class="rl-svg" viewBox="0 0 '+w+' '+h+'" role="img" aria-label="'+esc(label)+'">'+body+'</svg>'}
/* a real photo above four symbols labelled A to D (the symbols question of 11.1). The photo fits a 420 x 220 box. */
function symFig(photo,alt,kinds){var r=EPH[photo]||{},s=Math.min(420/(r.w||420),220/(r.h||220)),w=(r.w||420)*s,h=(r.h||220)*s,b=card11(460,560);
 if(r.src)b+='<image href="'+r.src+'" x="'+(20+(420-w)/2).toFixed(1)+'" y="'+(16+(220-h)/2).toFixed(1)+'" width="'+w.toFixed(1)+'" height="'+h.toFixed(1)+'" preserveAspectRatio="xMidYMid meet"/>';
 b+='<path d="M24 250H436M230 262V548" stroke="#C9CCD8" stroke-width="2"/>';
 var P=[[122,330],[342,330],[122,480],[342,480]];
 kinds.forEach(function(k,i){var x=P[i][0],y=P[i][1];b+=wl(x-80,y,x+80,y)+sym(k,x,y)+lbl('ABCD'[i],x-80,y-42,'start','t11-sv-big')});
 if(r.credit)b+='<text class="stg-credit" x="230" y="0" text-anchor="middle" visibility="hidden">'+r.credit+'</text>';
 return svgN(460,560,alt+(r.credit?' '+r.credit+'.':''),b)}

/* four small circuits labelled P, Q, R and S, two by two. Each is a function f(x0,y0) drawing inside a 230 x 260 box. */
function fourFig(alt,fs){var b=card11(460,540),O=[[0,10],[230,10],[0,280],[230,280]];
 fs.forEach(function(f,i){b+=lbl('PQRS'[i],O[i][0]+20,O[i][1]+40,'start','t11-sv-big')+f(O[i][0],O[i][1])});
 b+='<path d="M230 20V530M20 272H440" stroke="#C9CCD8" stroke-width="2"/>';
 return svgN(460,540,alt,b)}
/* the building blocks of the small circuits: a loop with the cell at the top, and the parts along the bottom */
function miniLoop(x,y,bottom,extra){var L=x+30,R=x+210,T=y+80,B=y+215,b=wp('M'+L+' '+T+'H'+R+'V'+B+'H'+L+'Z')+sym('cell',x+130,T);
 var n=bottom.length;bottom.forEach(function(k,i){b+=sym(k,L+(R-L)*(i+1)/(n+1),B)});return b+(extra?extra(L,R,T,B):'')}
function miniPar(x,y,top,b1,b2){var L=x+30,R=x+210,T=y+70,M=y+150,B=y+225,b=wp('M'+L+' '+T+'H'+R+'V'+B+'H'+L+'Z')+wp('M'+L+' '+M+'H'+R)+sym('cell',x+140,T);
 b+=sym(b1,x+120,M)+sym(b2,x+120,B);if(top)b+=sym(top,x+75,T);return b}
