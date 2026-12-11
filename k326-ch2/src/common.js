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
 function picks(c){return [].slice.call(c.querySelectorAll('.nc-chips button[aria-pressed="true"]')).map(function(b){return b.textContent.replace(/\u00a0/g,' ')})}
 function ready(){chk.disabled=!cards.every(function(c){return picks(c).length})}
 S.addEventListener('click',function(e){var b=e.target.closest('.nc-chips button');
  if(b){var on=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',on);var c=b.closest('.nc-card');c.classList.remove('ok','no');c.querySelector('.nc-mark').textContent='';c.querySelector('.nc-fb').hidden=true;c.querySelector('.nc-what').hidden=false;sum.hidden=true;ready();return}
  if(e.target.closest('.nc-check')&&!chk.disabled){var n=0;cards.forEach(function(c){var id=c.dataset.nc,p=picks(c),want=A[id].ans,ok=p.length===want.length&&want.every(function(w){return p.indexOf(w)>=0});if(ok)n++;
    c.classList.toggle('ok',ok);c.classList.toggle('no',!ok);c.querySelector('.nc-mark').textContent=ok?'✓':'✗';var fb=c.querySelector('.nc-fb');fb.textContent=A[id].fb[ok?0:1];fb.hidden=false;c.querySelector('.nc-what').hidden=true;
    if(!sent[id]){sent[id]=1;try{if(window.StudentRecords)StudentRecords.answer(id,p.join(' and '),ok,A[id].model)}catch(x){}}});
   sum.textContent=n===cards.length?'All '+['','','two','three','four'][cards.length]+' parts are correct :D':n+' of '+cards.length+' parts are correct. Read the feedback, change your taps, then check again.';sum.hidden=false}});});
})();

/* ---------- a value never splits from its unit (K326 Ch1 QC, 11 Dec 2026): a non-breaking space between a number and its unit in every text node ---------- */
(function(){var U=/(\d)\s(m\/s²|m\/s|km\/h|km|cm|mm|m|s|h|minutes|kg|g|N|K|°C|J|W)(?=[\s.,;:)!?]|$)/g;
 var HY=/(distance|speed|velocity|displacement)-(?!\u2060)time/g;
 function glue(root){var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(t){var e=t.parentNode;return e&&/^(SCRIPT|STYLE|TEXTAREA|NOSCRIPT)$/.test(e.nodeName)?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT}}),n;while((n=w.nextNode())){if(/-time/.test(n.nodeValue)){var h=n.nodeValue.replace(HY,'$1-\u2060time');if(h!==n.nodeValue)n.nodeValue=h}if(/\d\s/.test(n.nodeValue)){var v=n.nodeValue.replace(U,'$1 $2');if(v!==n.nodeValue)n.nodeValue=v}}}
 function run(){try{glue(document.body)}catch(e){}}
 if(document.readyState!=='loading')run();else document.addEventListener('DOMContentLoaded',run);
 try{new MutationObserver(function(ms){ms.forEach(function(m){m.addedNodes&&[].forEach.call(m.addedNodes,function(x){if(x.nodeType===1&&!/^(SCRIPT|STYLE|TEXTAREA)$/.test(x.nodeName))glue(x)})})}).observe(document.documentElement,{childList:true,subtree:true})}catch(e){}})();
