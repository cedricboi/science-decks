/* 8 Dec 2026: the five Chapter 1 labs go into the deck (lesson-gold-standard section 10, "The lab slide").
   Each lab slide's "Coming soon" card (.h10-simhost.k1-soon) becomes the kit's lab card, as in the Heat deck:
   the photographed screen opens the lab ("Tap to open"), an Open button, "The questions are at the side of the lab.",
   "Answered: n of N", numbered dots that turn green, and the answers in the teacher view (lb-presenter).
   The lab opens full screen over the deck in an iframe, under a bar with "Back to the slides" and the lab's name.
   It keeps its state while students go back to the slides. Escape closes it.
   The labs are the artifact's own files in sims/. The bridge records each answer the lab sends
   ({type:'answer', taskId, answer, correct}) with StudentRecords.answer, so it reaches the Teacher Hub. */
try{(function(){var D=document;
var SIMS=[
 {key:'powers',host:'zoom',k:/powers of ten|zoom/i,name:'Powers of Ten Zoom',q:['k1-z1','k1-z2','k1-z3','k1-z4','k1-z5']},
 {key:'pilot',host:'pilot',k:/scale pilot|pilot/i,name:'Scale Pilot',q:['k1-sp-l1','k1-sp-l2','k1-sp-l3','k1-sp-own']},
 {key:'mapwalk',host:'map',k:/map walk|map-lab|map/i,name:'Map Walk',q:['k1-m1','k1-m3','k1-m4','k1-m5']},
 {key:'bench',host:'bench',k:/measuring bench|bench|ruler-lab|calipers|ruler/i,name:'Measuring Bench',q:['rl-a1','rl-b1','cal-c1','cal-c2','cal-c3','cal-c4','bench-own']},
 {key:'arcade',host:'arcade',k:/instrument arcade|arcade|instrument store/i,name:'Instrument Arcade',q:['arc-l1','arc-l2','arc-l3','inst-own']}];
var BY={},HOST={};SIMS.forEach(function(s){BY[s.key]=s;HOST[s.host]=s});
var st=D.createElement('style');st.id='k1-sim-style';
st.textContent='.k1-simov{position:fixed;inset:0;z-index:2147483000;background:#070A1C;display:flex;flex-direction:column}.k1-simov[hidden]{display:none!important}'+
'.k1-simbar{flex:none;height:48px;display:flex;align-items:center;gap:14px;padding:0 16px 0 8px;background:#0C1030;border-bottom:1px solid rgba(238,241,248,.18);color:#EEF1F8}'+
'.k1-simbar b{font:800 17px/1 "Bricolage Grotesque","Segoe UI",system-ui,sans-serif}.k1-simback{min-height:38px;padding:0 16px;border-radius:999px;border:1px solid rgba(238,241,248,.35);background:rgba(255,255,255,.08);color:#EEF1F8;font:800 15px/1 "Nunito Sans","Segoe UI",system-ui,sans-serif;cursor:pointer;box-shadow:none;transform:none}'+
'.k1-simback:hover{background:rgba(255,255,255,.16)}.k1-simstage{flex:1;position:relative;min-height:0}.k1-simstage iframe{position:absolute;inset:0;width:100%;height:100%;border:0;background:#070A1C}.k1-simstage iframe[hidden]{display:none}'+
'body.newlook button.h10-simshot{position:relative;display:block;width:100%;padding:0!important;border:0!important;border-radius:24px!important;overflow:hidden;background:#070A1C!important;box-shadow:0 24px 70px rgba(0,0,0,.55);cursor:pointer;transform:none;min-height:0}'+
'body.newlook button.h10-simshot img{display:block;width:100%;height:100%;object-fit:cover}body.newlook button.h10-simshot>span{position:absolute;left:14px;bottom:14px;background:rgba(7,10,28,.86);color:#EEF1F8;padding:8px 16px;border-radius:999px;font:800 16px/1.2 var(--nl-body,Arial,sans-serif)}'+
'body.newlook button.h10-simshot:hover img{transform:scale(1.015);transition:transform .3s}'+
'body.newlook .h10-simgo{align-self:flex-start;min-height:52px;padding:0 26px!important;border:0!important;border-radius:999px!important;background:#AEB6FF!important;color:#12163A!important;font:800 19px/1 var(--nl-body,Arial,sans-serif)!important;cursor:pointer;box-shadow:0 0 0 6px rgba(174,182,255,.2);transform:none}body.newlook .h10-simgo:hover{background:#fff!important}'+
'body.newlook .h10-simq{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0;padding:0}body.newlook .h10-simq li{width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:rgba(238,241,248,.12);color:var(--nl-soft,#C6CDE6);font:800 15px/1 var(--nl-body,Arial,sans-serif)}'+
'body.newlook .h10-simq li.done{background:#3BB273;color:#fff}body.newlook .h10-simans{font:600 15px/1.35 var(--nl-body,Arial,sans-serif);color:var(--nl-ink,#EEF1F8);max-height:160px;overflow:auto}body.newlook .h10-simans summary{cursor:pointer;font-weight:800;color:#AEB6FF}'+
'body.newlook .h10-simans ol{margin:6px 0 0;padding-left:20px}body.newlook .h10-simans li{margin:4px 0}body.newlook:not(.lb-presenter) .h10-simans{display:none}'+
'@media (max-width:1100px){body.newlook .h10-simgo{min-height:46px;font-size:17px!important}}';
(D.head||D.documentElement).appendChild(st);
function editing(){return D.documentElement.classList.contains('sx-on')||(D.body&&D.body.classList.contains('sx-on'))}
function teacher(){return !!(D.body&&D.body.classList.contains('lb-presenter'))}
function pick(t){for(var i=0;i<SIMS.length;i++)if(SIMS[i].k.test(t))return SIMS[i];return null}
function find(leaf){var p=leaf,n=0;while(p&&n<9){for(var i=0;i<SIMS.length;i++)if(new RegExp(SIMS[i].name,'i').test(p.textContent||''))return SIMS[i];
  if(p.matches&&p.matches('section.slide,[id$="-lab"]'))return pick(p.id||'')||pick(p.textContent||'');p=p.parentElement;n++}return null}
var frames={},ov=null,cur=null;
function build(){ov=D.createElement('div');ov.className='k1-simov';ov.hidden=true;ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');
 ov.innerHTML='<div class="k1-simbar"><button type="button" class="k1-simback">\u2190 Back to the slides</button><b></b></div><div class="k1-simstage"></div>';
 D.body.appendChild(ov);ov.querySelector('.k1-simback').addEventListener('click',close)}
function unzoom(){if(!ov)return;var z=parseFloat(getComputedStyle(D.documentElement).zoom)||1;ov.style.zoom=Math.abs(z-1)>.001?String(1/z):''}
addEventListener('resize',function(){if(cur)unzoom()});
function open(k){var s=BY[k];if(!s)return;if(!ov)build();cur=k;ov.querySelector('b').textContent=s.name;var stg=ov.querySelector('.k1-simstage');
 for(var x in frames)frames[x].hidden=x!==k;
 if(!frames[k]){var f=D.createElement('iframe');f.name='sim-'+k;f.title=s.name;f.setAttribute('allow','fullscreen; autoplay');f.setAttribute('allowfullscreen','');
  f.src='sims/'+k+'.html'+(teacher()?'?teacher=1':'');stg.appendChild(f);frames[k]=f}
 unzoom();ov.hidden=false;D.body.classList.add('k1-simopen');setTimeout(function(){try{frames[k].focus()}catch(e){}},60)}
function close(){if(ov)ov.hidden=true;D.body.classList.remove('k1-simopen');cur=null;refresh();try{D.activeElement.blur()}catch(e){}}
function latest(id){var R=window.StudentRecords;try{return R&&R.latest?R.latest(id):null}catch(e){return null}}
function refresh(){[].forEach.call(D.querySelectorAll('.h10-simhost[data-k1-sim]'),function(h){var s=BY[h.getAttribute('data-k1-sim')];if(!s)return;var n=0,lines=[];
 [].forEach.call(h.querySelectorAll('.h10-simq li'),function(li,i){var r=latest(s.q[i]);if(li.classList.contains('done')!==!!r)li.classList.toggle('done',!!r);
  if(r){n++;lines.push('Q'+(i+1)+': '+String(r.answer!=null?r.answer:(r.response!=null?r.response:'')))}});
 var c=h.querySelector('[data-sim-count]');if(c&&c.textContent!==String(n))c.textContent=String(n);
 var ol=h.querySelector('.h10-simans ol'),key=lines.join('\n');if(ol&&ol.getAttribute('data-k')!==key){ol.setAttribute('data-k',key);ol.innerHTML='';
  if(!lines.length){var e0=D.createElement('li');e0.textContent='No answers yet.';ol.appendChild(e0)}lines.forEach(function(t){var li=D.createElement('li');li.textContent=t;ol.appendChild(li)})}})}
function mk(tag,cls,txt){var e=D.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e}
function run(){var n=0;
 [].forEach.call(D.querySelectorAll('.h10-simhost.k1-soon'),function(h){var s=HOST[h.getAttribute('data-sim')]||pick(h.textContent||'');if(!s)return;
  var game=/game/i.test((h.querySelector('.h10-simkick')||{}).textContent||'');
  h.classList.remove('k1-soon');h.setAttribute('data-k1-sim',s.key);
  var fig=h.querySelector('.h10-simshot');if(fig&&fig.tagName!=='BUTTON'){var bt=mk('button','h10-simshot');bt.type='button';bt.setAttribute('data-sim-open',s.key);bt.setAttribute('aria-label','Open '+s.name);
   var img=fig.querySelector('img');if(img)bt.appendChild(img);bt.appendChild(mk('span',null,'Tap to open'));fig.replaceWith(bt)}
  var card=h.querySelector('.h10-simcard');if(!card)return;
  [].forEach.call(card.querySelectorAll('*'),function(el){if(!el.children.length&&/^coming soon[.!]?$/i.test((el.textContent||'').trim()))el.remove()});
  var go=mk('button','h10-simgo','Open '+s.name);go.type='button';go.setAttribute('data-sim-open',s.key);
  var old=card.querySelector('.h10-simprog');var side=mk('p',null,'The questions are at the side of the '+(game?'game':'lab')+'.');
  var prog=mk('p','h10-simprog');prog.appendChild(D.createTextNode('Answered: '));var cnt=mk('b',null,'0');cnt.setAttribute('data-sim-count','');prog.appendChild(cnt);prog.appendChild(D.createTextNode(' of '+s.q.length));
  var ol=mk('ol','h10-simq');ol.setAttribute('aria-label','Questions answered');s.q.forEach(function(id,j){var li=mk('li',null,String(j+1));li.setAttribute('data-q',id);ol.appendChild(li)});
  var det=mk('details','h10-simans');det.appendChild(mk('summary',null,'Answers'));det.appendChild(mk('ol'));
  if(old)old.replaceWith(side);else card.appendChild(side);side.parentNode.insertBefore(go,side);card.appendChild(prog);card.appendChild(ol);card.appendChild(det);n++});
 if(n)refresh()}
D.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-sim-open]');if(!b||editing()||!BY[b.getAttribute('data-sim-open')])return;e.preventDefault();e.stopPropagation();open(b.getAttribute('data-sim-open'))},true);
window.addEventListener('keydown',function(e){if(!cur)return;if(e.key==='Escape')close();e.stopImmediatePropagation()},true);
window.addEventListener('message',function(e){var k=null;for(var x in frames)if(frames[x].contentWindow===e.source)k=x;if(!k)return;
 var d=e.data;if(!d||typeof d!=='object')return;var ty=d.type||'';if(ty!=='answer'&&ty!=='lss-sim-answer'&&ty!=='lss-sim-predict')return;
 var id=d.taskId||d.task;if(!id)return;var a=d.answer!=null?d.answer:d.response;if(a==null||String(a).trim()==='')return;
 a=String(a).replace(/^[A-D]\.\s+/,'');var c=typeof d.correct==='boolean'?d.correct:null;
 try{if(window.StudentRecords)StudentRecords.answer(id,a,c,d.feedback||'')}catch(err){}refresh()});
D.addEventListener('wave-record-change',refresh);
var q=0;function soon(){if(q)return;q=requestAnimationFrame(function(){q=0;try{run()}catch(e){}})}
try{new MutationObserver(soon).observe(D.body,{subtree:true,childList:true,attributes:true,attributeFilter:['hidden','class']})}catch(x){}
if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',soon);else soon();
window.addEventListener('load',function(){setTimeout(soon,300)});window.k1Sim={open:open,close:close};})();}catch(e){}
