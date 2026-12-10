/* ===== Studio runtime (18 Nov 2026). In every copy of a deck, the student copy too.
   It replays the teacher's Studio changes, stored in <script id="studio-edits">, on top of the untouched deck:
   early() runs before the deck's engine (new slides, slide order, hidden slides), late() runs after the new look
   (words, styles, added items, backgrounds, transitions). The engine and the Hub never see a changed file. ===== */
(function(){
var W=window,D=document,E={},stage=null,LESSON='',orig=new WeakMap(),obs={},armed={};
function $$(s,r){return [].slice.call((r||D).querySelectorAll(s));}
function norm(t){return String(t||'').replace(/\s+/g,' ').trim();}
function txt(h){var d=D.createElement('div');d.innerHTML=h||'';return norm(d.textContent);}
function readE(){var e={};try{var s=D.getElementById('studio-edits');if(s)e=JSON.parse(s.textContent||'{}')||{};}catch(x){e={};}
  /* the editable copy keeps unsaved work in this browser; a newer working copy wins */
  try{var se=D.getElementById('studio-edits');if(se&&se.getAttribute('data-twin')==='1'&&e.k){var w=localStorage.getItem('sx-work:'+e.k);if(w){var o=JSON.parse(w);if(o&&(o.t||0)>(e.t||0)){o.__restored=1;e=o;}}}}catch(x){}
  return e;}
function lessonSlides(){return $$('section.slide',stage).filter(function(s){return s.dataset.module===LESSON;});}
function mkSlide(id,m){var s=D.createElement('section');s.className='slide sx-made';s.id=id;s.dataset.kind=m.kind||'concept';s.dataset.module=m.module||LESSON;
  s.dataset.personaMode=m.mode||'learn';s.dataset.sxf=m.frame||'stage';s.hidden=true;s.innerHTML=m.html||'';
  if(!s.querySelector('.slide-meta'))s.insertAdjacentHTML('afterbegin','<div class="slide-meta"><span class="kind-pill">LEARN</span><span class="source-ref"></span></div>');
  if(!s.querySelector('h1'))s.insertAdjacentHTML('beforeend','<h1 class="sx-hidden">Slide</h1>');
  return s;}
function early(){
  E=readE();/* contents page (3 Dec 2026, cinematic look 5 Dec 2026): a Contents slide right before the first sub-topic Part slide (x.1). It is rebuilt from the deck's own Part slides at every load, so a renamed part always shows its new title, also in a file saved from the Studio. A row opens its part when it is tapped. */try{if(!D.getElementById('sx-toc-css'))(D.head||D.documentElement).insertAdjacentHTML('beforeend','<style id="sx-toc-css">'+'@keyframes sxtoc-in{from{opacity:0;transform:translateX(5cqw)}}@keyframes sxtoc-line{from{transform:scaleX(0)}}@keyframes sxtoc-head{from{opacity:0;transform:translateY(3cqh)}}@keyframes sxtoc-sweep{from{transform:translateX(-120%)}}@keyframes sxtoc-drift{from{transform:translate(-5cqw,4cqh) scale(.9)}}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc{display:grid;grid-template-columns:minmax(0,.6fr) minmax(0,1.5fr);align-items:center;align-content:center;gap:0 4.5cqw;padding:8cqh 5cqw 8cqh;overflow:hidden}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc::before{content:\'\';position:absolute;right:-8cqw;top:-22cqh;width:62cqw;height:62cqw;border-radius:50%;background:radial-gradient(circle,rgba(124,134,255,.28),rgba(124,134,255,0) 62%);pointer-events:none;animation:sxtoc-drift 9s ease-in-out 0s 3 alternate backwards}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-toc-head{position:relative;display:flex;flex-direction:column;gap:2.6cqh;min-width:0}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc h1{margin:0;max-width:none;font-size:clamp(40px,min(6.4cqw,13cqh),108px) !important;line-height:.95 !important;letter-spacing:-.04em;animation:sxtoc-head .9s cubic-bezier(.16,.84,.24,1) .15s backwards}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-toc-rule{display:block;width:9cqw;height:max(3px,.5cqh);border-radius:99px;background:linear-gradient(90deg,#AEB6FF,rgba(174,182,255,0));transform-origin:left;animation:sxtoc-line 1s cubic-bezier(.16,.84,.24,1) .5s backwards}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points{position:relative;list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:0;width:100%;max-width:none;animation:none}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li{position:relative;overflow:hidden;display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:0 2.6cqw;padding:.5em 1.6cqw;border:0;border-radius:18px;background:none;cursor:pointer;font:800 clamp(20px,min(2.9cqw,calc(24cqh / var(--n,4))),46px)/1.14 var(--nl-display);letter-spacing:-.015em;color:#fff;text-wrap:balance;transition:background .3s ease,padding-left .3s cubic-bezier(.16,.84,.24,1);animation:sxtoc-in .8s cubic-bezier(.16,.84,.24,1) backwards}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li::before{content:\'\';counter-increment:none;position:absolute;left:0;right:0;top:0;width:auto;height:1px;margin:0;border:0;border-radius:0;display:block;background:linear-gradient(90deg,rgba(174,182,255,.75),rgba(238,241,248,.12));transform-origin:left;animation:sxtoc-line .9s cubic-bezier(.16,.84,.24,1) backwards}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li::after{content:\'\';position:absolute;top:0;bottom:0;left:0;width:45%;background:linear-gradient(100deg,rgba(255,255,255,0),rgba(255,255,255,.1),rgba(255,255,255,0));transform:translateX(260%);pointer-events:none;animation:sxtoc-sweep 1.1s ease-out backwards}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(1),body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(1)::before{animation-delay:0.43s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(1)::after{animation-delay:0.88s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(2),body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(2)::before{animation-delay:0.56s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(2)::after{animation-delay:1.01s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(3),body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(3)::before{animation-delay:0.69s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(3)::after{animation-delay:1.14s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(4),body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(4)::before{animation-delay:0.82s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(4)::after{animation-delay:1.27s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(5),body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(5)::before{animation-delay:0.95s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(5)::after{animation-delay:1.40s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(6),body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(6)::before{animation-delay:1.08s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(6)::after{animation-delay:1.53s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(7),body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(7)::before{animation-delay:1.21s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(7)::after{animation-delay:1.66s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(8),body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(8)::before{animation-delay:1.34s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(8)::after{animation-delay:1.79s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(9),body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(9)::before{animation-delay:1.47s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(9)::after{animation-delay:1.92s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(10),body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(10)::before{animation-delay:1.60s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(10)::after{animation-delay:2.05s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(11),body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(11)::before{animation-delay:1.73s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(11)::after{animation-delay:2.18s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(12),body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(12)::before{animation-delay:1.86s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:nth-child(12)::after{animation-delay:2.31s}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-toc-n{flex:none;min-width:2.5em;font:800 1.55em/1 var(--nl-display);letter-spacing:-.04em;color:#AEB6FF !important;-webkit-text-fill-color:#AEB6FF !important;transition:all .3s ease}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-toc-t{min-width:0}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-toc-a{font:800 .8em/1 var(--nl-display);color:#AEB6FF;opacity:0;transform:translateX(-1cqw);transition:all .3s cubic-bezier(.16,.84,.24,1)}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:hover,body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:focus-visible{background:linear-gradient(90deg,rgba(174,182,255,.17),rgba(174,182,255,0));padding-left:2.6cqw;outline:0}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:hover .sx-toc-n,body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:focus-visible .sx-toc-n{color:#fff !important;-webkit-text-fill-color:#fff !important}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:hover .sx-toc-a,body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc .sx-points li:focus-visible .sx-toc-a{opacity:1;transform:none}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc.sx-toc-two{grid-template-columns:minmax(0,1fr);grid-template-rows:auto auto;align-content:center;gap:4cqh 0}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc.sx-toc-two .sx-toc-head{flex-direction:row;align-items:baseline;gap:2.4cqw}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc.sx-toc-two .sx-toc-rule{display:none}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc.sx-toc-two h1{font-size:clamp(32px,min(4.4cqw,9cqh),76px) !important}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc.sx-toc-two .sx-points{display:grid;grid-auto-flow:column;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 4cqw}body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc.sx-toc-two .sx-points li{font-size:clamp(17px,min(2cqw,calc(27cqh / var(--n,6))),31px);padding:.5em 1.2cqw}@media (prefers-reduced-motion:reduce){body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc::before,body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc *,body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc *::before,body.newlook .slide.sx-made:not(#sx0) .sx-f-key.sx-toc *::after{animation:none !important}}html body .slide:not(#sx0):not(#sx1) [style*="-webkit-text-fill-color"] *:not(.sx-ink):not(.sx-new){color:inherit !important;-webkit-text-fill-color:inherit !important}'+'<\/style>');}catch(x){}try{E=(function(E){var m=E&&E.made;if(!m)return E;var P=[],seen={};Object.keys(m).forEach(function(k){var x=m[k];if(!x||x.frame!=='part'||!x.html)return;var d=D.createElement('div');d.innerHTML=x.html;var n=d.querySelector('.sx-num'),h=d.querySelector('h1');var nt=n?n.textContent.replace(/\s+/g,'').trim():'';if(!h||!/^\d+\.\d+$/.test(nt)||seen[nt])return;seen[nt]=1;P.push({k:k,n:nt,t:h.textContent.replace(/\s+/g,' ').trim()});});if(!P.length)return E;P.sort(function(a,b){var x=a.n.split('.'),y=b.n.split('.');return (x[0]-y[0])||(x[1]-y[1]);});var f=P[0].k,es=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});},fs=D.querySelector('section.slide[data-module]'),mod=fs?fs.dataset.module:'',two=P.length>5;var html='<div class="slide-meta"><span class="kind-pill">CONTENTS<\/span><span class="source-ref"><\/span><\/div>'+'<div class="sx-frame sx-f-key sx-toc'+(two?' sx-toc-two':'')+'"><div class="sx-toc-head"><p class="sx-kick">'+es(mod||'Contents')+'<\/p><h1>Contents<\/h1><span class="sx-toc-rule" aria-hidden="true"><\/span><\/div>'+'<ol class="sx-points" style="--n:'+(two?Math.ceil(P.length/2):P.length)+(two?';grid-template-rows:repeat('+Math.ceil(P.length/2)+',auto)':'')+'">'+P.map(function(p){return '<li data-toc-go="'+es(p.k)+'" tabindex="0" role="link"><span class="sx-toc-n">'+es(p.n)+'<\/span><span class="sx-toc-t">'+es(p.t)+'<\/span><span class="sx-toc-a" aria-hidden="true">\u2192<\/span><\/li>';}).join('')+'<\/ol><\/div>';if(m['sx-contents']){m['sx-contents'].html=html;return E;}var o={};Object.keys(m).forEach(function(k){if(k===f){o['sx-contents']={after:m[f].after,frame:'key',kind:'section',mode:'learn',html:html};m[f].after='sx-contents';}o[k]=m[k];});E.made=o;if(E.order&&E.order.length&&E.order.indexOf('sx-contents')<0){var i=E.order.indexOf(f);if(i>=0)E.order.splice(i,0,'sx-contents');}return E;})(E);}catch(x){}W.__sxE=E;stage=D.querySelector('main.stage')||D.querySelector('main')||D.body;
  var first=stage.querySelector('section.slide');if(!first)return;LESSON=first.dataset.module||'';
  try{
    var made=E.made||{};Object.keys(made).forEach(function(id){if(D.getElementById(id))return;var m=made[id],s=mkSlide(id,m);
      var after=m.after&&D.getElementById(m.after);if(after)after.after(s);else{var ls=lessonSlides();(ls[ls.length-1]||first).after(s);}});
    try{liveRegister();}catch(x){}
    if(E.order&&E.order.length){var nodes=E.order.map(function(id){return D.getElementById(id);}).filter(function(n){return n&&n.dataset.module===LESSON;});
      var rest=lessonSlides().filter(function(n){return nodes.indexOf(n)<0;});
      var anchor=lessonSlides()[0];var marker=D.createComment('sx');anchor.before(marker);
      nodes.concat(rest).forEach(function(n){marker.before(n);});marker.remove();}
    (E.hide||[]).forEach(function(id){var s=D.getElementById(id);if(!s||s.id===first.id)return;s.dataset.sxOldModule=s.dataset.module;s.dataset.module='Hidden in the Studio';s.dataset.sxHide='1';stage.appendChild(s);});
    var S=E.slides||{};Object.keys(S).forEach(function(id){var s=D.getElementById(id);if(!s)return;var o=S[id];if(o.tr)s.dataset.sxtr=o.tr;if(o.bg)s.dataset.sxbg=o.bg;});
  }catch(x){if(W.console)console.warn('Studio early',x);}
}
/* the contents page: a row opens its part */
function tocGo(e){if(W.__sxOn||W.__sxSelecting||!e.target||!e.target.closest)return;if(e.type==='keydown'&&e.key!=='Enter')return;var li=e.target.closest('.sx-toc [data-toc-go]');if(!li||li.classList.contains('nl-wait'))return;var id=li.getAttribute('data-toc-go');if(id&&W.deckGo&&D.getElementById(id)){e.preventDefault();W.deckGo(id);}}
D.addEventListener('click',tocGo);D.addEventListener('keydown',tocGo);
/* ---------- finding the element an edit belongs to ---------- */
function kids(e){return [].filter.call(e.children,function(c){return !(c.classList&&(c.classList.contains('sx-layer')||c.classList.contains('sx-slidebg')));});}
function pathOf(el){var a=el,p=[];while(a&&a.parentElement){if(a.id&&a!==el&&(a.matches('section.slide')||!/^(nl-|sx-)/.test(a.id)))break;var par=a.parentElement;p.unshift(kids(par).indexOf(a));a=par;}
  return {a:a&&a.id||'',p:p,t:el.tagName.toLowerCase(),c:(typeof el.className==='string'?el.className.split(/\s+/).filter(function(c){return c&&!/^(sel|sx-|nl-w)/.test(c);})[0]:'')||''};}
function fits(e,op){if(!e||e.tagName.toLowerCase()!==op.t)return false;if(op.c&&!e.classList.contains(op.c))return false;
  if(op.o==null)return true;var t=norm(e.getAttribute('aria-label')||e.textContent);return t.indexOf(op.o)===0||(op.html!=null&&t===txt(op.html));}
function resolve(op){var root=op.a?D.getElementById(op.a):null;if(!root)return null;var e=root;
  for(var i=0;i<op.p.length&&e;i++)e=kids(e)[op.p[i]];
  if(fits(e,op))return e;
  if(!op.o)return null;var c=$$(op.t,root).filter(function(x){return fits(x,op);});return c.length===1?c[0]:(c.length&&op.o.length>=12?c[0]:null);}
function keep(e){if(!orig.has(e))orig.set(e,{h:e.innerHTML,s:e.getAttribute('style'),src:e.getAttribute&&e.getAttribute('src'),alt:e.getAttribute&&e.getAttribute('alt'),cls:e.className,al:e.getAttribute('aria-label')});}
function restoreEl(e){var o=orig.get(e);if(!o)return;if(e.innerHTML!==o.h)e.innerHTML=o.h;if(o.s==null)e.removeAttribute('style');else e.setAttribute('style',o.s);
  if(o.src!=null&&e.getAttribute('src')!==o.src)e.setAttribute('src',o.src);if(o.alt!=null)e.setAttribute('alt',o.alt);if(typeof o.cls==='string')e.className=o.cls;if(o.al==null)e.removeAttribute('aria-label');else e.setAttribute('aria-label',o.al);orig.delete(e);e.__sxApplied=e.__sxResult=null;}
function wrapBig(e){if(W.nlWrapBig&&e.classList&&e.classList.contains('l-big'))W.nlWrapBig(e);}
function applyOp(op){var e=resolve(op);if(!e)return false;
  if(op.html!=null){if(e.__sxApplied!==op.html||e.__sxResult!==e.innerHTML){keep(e);if(e.classList.contains('l-big')){e.textContent=txt(op.html);e.removeAttribute('aria-label');wrapBig(e);}else e.innerHTML=op.html;e.__sxApplied=op.html;e.__sxResult=e.innerHTML;}}
  if(op.css){keep(e);for(var p in op.css){if(e.style.getPropertyValue(p)!==op.css[p]||e.style.getPropertyPriority(p)!=='important')e.style.setProperty(p,op.css[p],'important');}}
  if(op.src&&e.getAttribute('src')!==op.src){keep(e);e.setAttribute('src',op.src);}
  if(op.alt!=null&&e.getAttribute('alt')!==op.alt){keep(e);e.setAttribute('alt',op.alt);}
  if(op.hide){keep(e);e.classList.add('sx-hidden');}
  return true;}
function layer(s,html){var l=s.querySelector(':scope>.sx-layer');if(!html){if(l)l.remove();return;}
  if(!l){l=D.createElement('div');l.className='sx-layer';s.appendChild(l);}if(l.__sxH!==html){l.innerHTML=html;l.__sxH=html;}fitLayer(l);}
/* the layer stops at the bottom strip, so nothing added can sit under it */
function fitLayer(l){if(!l||!l.parentElement||l.parentElement.hidden)return;var s=l.parentElement,r=s.getBoundingClientRect(),f=D.querySelector('footer.footer');if(!r.height||!s.offsetHeight)return;
  var k=r.height/s.offsetHeight,ft=f?f.getBoundingClientRect().top:innerHeight,b=Math.max(0,(r.bottom-ft)/k);l.style.bottom=Math.round(b)+'px';}
W.addEventListener('resize',function(){$$('.slide:not([hidden])>.sx-layer').forEach(fitLayer);});
function slideBg(s,o){var b=s.querySelector(':scope>.sx-slidebg');
  if(o&&o.bg==='photo'&&o.img){if(!b){b=D.createElement('div');b.className='sx-slidebg';s.insertBefore(b,s.firstChild);}
    var v='linear-gradient(180deg,rgba(4,5,14,.55),rgba(4,5,14,.78)),url("'+o.img+'") center/cover no-repeat';if(b.__v!==v){b.style.background=v;b.__v=v;}}
  else if(b)b.remove();}
function applySlide(s){if(!s)return;var id=s.id,ops=(E.items||[]).filter(function(o){return o.s===id;});
  ops.forEach(function(o){try{applyOp(o);}catch(x){}});
  layer(s,(E.add||{})[id]||'');slideBg(s,(E.slides||{})[id]);
  if(!obs[id]&&(ops.length||(E.add||{})[id])){var t=null;obs[id]=new MutationObserver(function(){clearTimeout(t);t=setTimeout(function(){(E.items||[]).filter(function(o){return o.s===id;}).forEach(function(o){try{applyOp(o);}catch(x){}});layer(s,(E.add||{})[id]||'');},60);});
    obs[id].observe(s,{childList:true,subtree:true,characterData:true});}}
function deck(){var d=E.deck||{},b=D.body;
  if(d.hfont){b.style.setProperty('--nl-display','"'+d.hfont+'","Segoe UI",system-ui,sans-serif');font(d.hfont);}else b.style.removeProperty('--nl-display');
  if(d.bfont){b.style.setProperty('--nl-body','"'+d.bfont+'","Segoe UI",system-ui,sans-serif');font(d.bfont);}else b.style.removeProperty('--nl-body');
  if(d.accent){b.style.setProperty('--nl-amber',d.accent);b.style.setProperty('--coral',d.accent);b.style.setProperty('--coral-btn',d.accent);}else{['--nl-amber','--coral','--coral-btn'].forEach(function(p){b.style.removeProperty(p);});}
  b.classList.toggle('sx-plainsky',d.sky==='plain');}
function font(f){if(!f||/^(Bricolage Grotesque|Nunito Sans|Georgia|Arial)$/.test(f))return;var id='sxf-'+f.replace(/\W/g,'');if(D.getElementById(id))return;
  var l=D.createElement('link');l.id=id;l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family='+f.replace(/ /g,'+')+':wght@400;600;700;800&display=swap';D.head.appendChild(l);}
/* the part openings for the warp: the Studio can start a part on any slide, rename it, or turn a warp off */
function segs(segOf,slides){var S=E.slides||{};
  Object.keys(S).forEach(function(id){var o=S[id];if(o.tr==='warp')segOf[id]={name:o.name||((D.getElementById(id)||{}).querySelector&&norm((D.getElementById(id).querySelector('h1')||{}).textContent))||'Next part',kind:o.galaxy||'spiral'};
    else if(o.tr&&segOf[id])delete segOf[id];});
  $$('section.sx-made[data-sxf="part"]').forEach(function(s){var o=S[s.id]||{};if(o.tr&&o.tr!=='warp')return;if(!segOf[s.id])segOf[s.id]={name:norm((s.querySelector('h1')||{}).textContent)||'Next part',kind:o.galaxy||'nebula'};});
  var ids=slides.filter(function(s){return segOf[s.id]&&s.dataset.module===LESSON;}).map(function(s){return s.id;});
  ids.forEach(function(id,k){segOf[id].n=k+1;segOf[id].total=ids.length;});
  return segOf;}
/* a frame never spills: the talk words shrink to stay inside the ring, the title words shrink to stay under the top edge */
function fitFrame(s){if(!s||!s.classList.contains('sx-made')||s.hidden)return;
  /* measured from layout (offsets), so the entrance motion does not fool it */
  var ring=s.querySelector('.sx-ring'),mid=s.querySelector('.sx-mid'),tm=ring&&ring.querySelector('.tm');
  if(ring&&mid){$$('h1,.sx-body',mid).forEach(function(e){e.style.removeProperty('font-size');});
    for(var k=0;k<16;k++){var rh=ring.offsetHeight,rt=ring.offsetTop-rh/2,tb=tm?rt+tm.offsetTop+tm.offsetHeight:rt,mt=mid.offsetTop,mb=mt+mid.offsetHeight;
      if(mt>=tb+14&&mb<=rt+rh*.9)break;
      $$('h1,.sx-body',mid).forEach(function(e){var f=parseFloat(getComputedStyle(e).fontSize);e.style.setProperty('font-size',Math.max(13,f*.9)+'px','important');});}}
  /* the two Compare pictures share one height: the largest that fits both under the heading, with the captions and the closing line */
  var cmp=s.querySelector('.sx-f-compare'),pair=cmp&&cmp.querySelector('.sx-pair');
  if(pair){var sides=$$('.sx-side',pair),head=cmp.querySelector('.sx-head'),aft=cmp.querySelector('.sx-after'),arw=pair.querySelector('.sx-arrow');
    var ars=sides.map(function(d){var im=d.querySelector('.sx-pic img');if(im&&!(im.complete&&im.naturalWidth)&&!im.__sxL){im.__sxL=1;im.addEventListener('load',function(){fitFrame(s);});}
      return im&&im.naturalWidth?im.naturalWidth/im.naturalHeight:1;});
    for(var q=0;q<2;q++){var cs=getComputedStyle(cmp),gap=parseFloat(cs.rowGap)||20,ih=cmp.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom),iw=cmp.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);
      var cg=parseFloat(getComputedStyle(pair).columnGap)||18,capH=0,sg=10;
      sides.forEach(function(d){var c=d.querySelector('.sx-cap');sg=parseFloat(getComputedStyle(d).rowGap)||10;if(c&&!c.classList.contains('sx-hidden'))capH=Math.max(capH,c.offsetHeight);});
      var ah=ih-(head?head.offsetHeight+gap:0)-(aft&&!aft.classList.contains('sx-hidden')?aft.offsetHeight+gap:0)-(capH?capH+sg:0),aw=(iw-(arw?arw.offsetWidth:0)-2*cg)/2;
      var H=Math.max(60,Math.floor(Math.min.apply(null,[ah].concat(ars.map(function(a){return aw/a;})))));
      pair.style.setProperty('--ph',H+'px');sides.forEach(function(d,k){d.style.setProperty('--pw',Math.floor(H*ars[k])+'px');});}}
  /* a live frame is a 1280 x 664 stage scaled to the slide */
  var lv=s.querySelector('.sx-f-live');if(lv&&lv.clientWidth){lv.style.setProperty('--k',Math.min(lv.clientWidth/1280,lv.clientHeight/664).toFixed(4));livePaint(s);}
  var fr=s.querySelector('.sx-frame'),col=s.querySelector('.sx-f-title .sx-col'),h=col&&col.querySelector('h1');
  if(col&&h){h.style.removeProperty('font-size');for(var j=0;j<16;j++){if(col.offsetTop>=fr.offsetHeight*.11)break;var fz=parseFloat(getComputedStyle(h).fontSize);h.style.setProperty('font-size',Math.max(28,fz*.92)+'px','important');}}}
W.addEventListener('resize',function(){var c=$$('section.sx-made').filter(function(x){return !x.hidden;})[0];if(c)fitFrame(c);});
function late(){
  try{deck();lessonSlides().concat($$('section.slide[data-sx-hide]')).forEach(applySlide);
    /* a slide whose words were changed is checked again whenever it is shown, because the engine can redraw it */
    new MutationObserver(function(m){m.forEach(function(r){var s=r.target;if(s.matches&&s.matches('section.slide')&&!s.hidden){applySlide(s);fitFrame(s);fitLayer(s.querySelector(':scope>.sx-layer'));setTimeout(function(){fitFrame(s);},60);var tr=(s.dataset.sxtr||'');
      if(/^(fade|rise|zoom|slide)$/.test(tr)&&!W.__sxOn){s.classList.remove('sx-in-'+tr);void s.offsetWidth;s.classList.add('sx-in-'+tr);setTimeout(function(){s.classList.remove('sx-in-'+tr);},900);}}});})
      .observe(stage,{attributes:true,attributeFilter:['hidden'],subtree:true});
  }catch(x){if(W.console)console.warn('Studio late',x);}
}
/* the talk timer in the Talk frame, and the small timer the Studio can add */
D.addEventListener('click',function(e){var r=e.target.closest&&e.target.closest('.sx-ring,.sx-it-timer');if(!r||W.__sxSelecting)return;e.stopPropagation();
  var total=Math.round((parseFloat(r.dataset.min)||1)*60),C=r.__C||0,arc=r.querySelector('.ar'),tm=r.querySelector('.tm,b'),tl=r.querySelector('.tl');
  if(!C&&arc){C=2*Math.PI*parseFloat(arc.getAttribute('r'));r.__C=C;arc.setAttribute('stroke-dasharray',C.toFixed(1));}
  function paint(){if(tm)tm.textContent=Math.floor(r.__left/60)+':'+('0'+(r.__left%60)).slice(-2);if(arc)arc.setAttribute('stroke-dashoffset',(C*(1-r.__left/total)).toFixed(1));}
  if(r.__t){clearInterval(r.__t);r.__t=null;r.classList.remove('run');if(tl)tl.textContent='PAUSED';return;}
  if(r.__left==null||r.__left<=0){r.__left=total;r.classList.remove('done');}
  r.classList.add('run');if(tl)tl.textContent='LEFT';paint();
  r.__t=setInterval(function(){r.__left--;paint();if(r.__left<=0){clearInterval(r.__t);r.__t=null;r.classList.remove('run');r.classList.add('done');if(tl)tl.textContent='TIME';}},1000);},true);
/* the Compare frame: the second picture stays hidden until it is asked for, by its own button or by the first press of Next */
function shown(){return $$('section.sx-made').filter(function(x){return !x.hidden;})[0];}
function waiting(s){return !!(s&&!s.classList.contains('sx-seen')&&s.querySelector('.sx-f-compare .sx-reveal')&&!W.__sxOn&&!(W.nlBuildPending&&W.nlBuildPending()));}
function seen(s){s.classList.add('sx-seen');}
D.addEventListener('click',function(e){if(W.__sxSelecting||!e.target.closest)return;
  var r=e.target.closest('.sx-reveal');if(r){var s=r.closest('section.slide');if(s&&!W.__sxOn){e.preventDefault();e.stopPropagation();seen(s);}return;}
  if(e.target.closest('footer.footer .next')){var c=shown();if(waiting(c)){e.preventDefault();e.stopPropagation();seen(c);}}},true);
W.addEventListener('keydown',function(e){if(W.__sxSelecting||e.altKey||e.ctrlKey||e.metaKey)return;var t=e.target,c=shown();if(!waiting(c))return;
  if(t&&t.matches&&t.matches('input,textarea,select,[contenteditable=true]'))return;
  var onBtn=t&&t.closest&&t.closest('.sx-reveal');
  if((onBtn&&(e.key==='Enter'||e.key===' '))||e.key==='ArrowRight'||e.key==='PageDown'||(!onBtn&&e.key===' ')){e.preventDefault();e.stopPropagation();seen(c);}},true);
/* ---------- the live frames: what each press changes is in a table inside the frame ---------- */
function liveT(f){if(!f.__T){try{f.__T=JSON.parse(f.querySelector('script.sx-t').textContent);}catch(x){f.__T={n:1,S:{},V:{},A:{},G:[],W:0,final:{}};}}return f.__T;}
function liveWait(T,st,v){var w=T.W;if(!w)return 0;if(w.S)return w.S[Math.min(st,w.S.length-1)];if(w.V){var x=v[w.V.k];return (x!==undefined&&w.V.m[x]!==undefined)?w.V.m[x]:w.V.d;}
  if(w.A)return w.A.ks.every(function(k){return v[k]!==undefined;})?w.A.on:w.A.off;return 0;}
/* in the Studio's Select mode the slide is shown as it opens ('a') or after every press ('z'), so every word can be reached */
function livePaint(s){var f=s&&s.querySelector('.sx-f-live');if(!f)return;var T=liveT(f),ed=W.__sxSelecting?(s.__edit||'z'):'';
  var st=ed?(ed==='z'?T.n-1:0):(s.__st||0),v=ed?(ed==='z'?(T.final||{}):{}):(s.__v||{});
  $$('[data-s]',f).forEach(function(e){var i=e.dataset.s,x=null;if(T.S[i])x=T.S[i][Math.min(st,T.S[i].length-1)];
    else if(T.V[i]){var o=T.V[i];x=(v[o.k]!==undefined&&o.m[v[o.k]]!==undefined)?o.m[v[o.k]]:o.d;}
    else if(T.A[i]){var a=T.A[i];x=a.ks.every(function(k){return v[k]!==undefined;})?a.on:a.off;}
    if(x!=null&&e.getAttribute('style')!==x)e.setAttribute('style',x);});
  f.dataset.wait=ed?'0':String(liveWait(T,st,v));
  $$('[data-click^=set_]',f).forEach(function(b){var p=b.dataset.click.split('_');b.setAttribute('aria-pressed',v[p[1]]===p[2]?'true':'false');});
  liveFields(s);liveEmpty(f);}
/* a box that is still empty keeps its Check button asleep (data-empty on the frame; boxes in a hidden row do not count) */
function liveBoxes(f){return $$('input,textarea',f).filter(function(x){return !x.closest('.sx-hidden');});}
function liveEmpty(f){var e=liveBoxes(f).some(function(x){return !x.value.trim();});f.dataset.empty=e?'1':'0';$$('.go',f).forEach(function(b){b.setAttribute('aria-disabled',e?'true':'false');});}
D.addEventListener('input',function(e){var f=e.target.closest&&e.target.closest('.sx-f-live');if(f)liveEmpty(f);});

/* ---------- answers from a live slide reach the Teacher Hub the same way the deck's own questions do ----------
   Each box or choice is a task in the deck's task list (#lesson-tasks), added before the engine reads it, named
   <slide id>-<key>. The question words are read from the slide, so what the teacher writes in the Studio is what the Hub shows. */
function liveTasks(s){var f=s.querySelector('.sx-f-live');if(!f)return [];var k=f.dataset.live,id=s.id,out=[];
  function tx(e){return e?(e.textContent||'').replace(/\s+/g,' ').trim():'';}
  function num(t){var m=String(t).replace(/,/g,'').match(/-?\d+(\.\d+)?/);return m?parseFloat(m[0]):null;}
  var h=tx(f.querySelector('.sx-stage h1:not(.sx-vh)'));
  function add(key,q,field,ans,choice){var n=ans==null?null:num(ans),t={id:id+'-'+key,question:q,kind:(n==null||choice)?'written':'number',options:[],correct:(n==null||choice)?'':n,model:ans||'',hint:'',unit:'',tol:(n==null||choice)?null:Math.abs(n)*0.005+1e-9,objective:null,why:{},slide:id};out.push({t:t,field:field,key:key});}
  if(k==='worked')add('answer',h,f.querySelector('.sx-stage input'),tx(f.querySelector('[data-s=row3] div span:last-child')));
  if(k==='mistake')add('why',h+' '+tx(f.querySelector('label')),f.querySelector('textarea'),null);
  if(k==='notes'){var heads=$$('.sx-stage span',f).slice(0,3).map(tx);$$('.sx-stage input',f).forEach(function(inp,i){if(inp.closest('.sx-hidden'))return;var rowEl=inp.parentElement.parentElement;
    add('row'+(i+1),tx(rowEl.firstElementChild)+' ('+(heads[2]||'').toLowerCase()+')',inp,tx(rowEl.querySelector('[data-s^=a]')));});}
  if(k==='choose')add('choice',h,null,null,1);
  if(k==='sure')$$('[role=group]',f).forEach(function(g,i){add('row'+(i+1),tx(g.previousElementSibling),null,null,1);});
  return out;}
function liveRegister(){
  /* The task list sits further down the file than this script, so it is changed the moment the browser has read it:
     a microtask checkpoint runs at the end of every script element, before the engine's own script starts. */
  function go(){var el0=D.getElementById('lesson-tasks');if(!el0||!el0.textContent)return false;var list;try{list=JSON.parse(el0.textContent)||[];}catch(x){return true;}
    var have={},n=0;W.__sxTasks=W.__sxTasks||{};list.forEach(function(t){have[t.id]=1;});
    $$('section.sx-made').forEach(function(s){liveTasks(s).forEach(function(o){if(!have[o.t.id]){list.push(o.t);have[o.t.id]=1;n++;}W.__sxTasks[o.t.id]=1;});});
    if(n)el0.textContent=JSON.stringify(list).replace(/</g,'\\u003c');return true;}
  if(go())return;
  try{var mo=new MutationObserver(function(){if(go())mo.disconnect();});mo.observe(D.documentElement,{childList:true,subtree:true});D.addEventListener('DOMContentLoaded',function(){mo.disconnect();});}catch(x){}}
/* each box names its question, so the engine keeps the draft and the Live Board can follow the typing */
function liveFields(s){if(s.__lf)return;s.__lf=1;liveTasks(s).forEach(function(o){if(o.field){o.field.setAttribute('data-input',o.t.id);o.field.setAttribute('data-task',o.t.id);}});}
/* one answer goes through the deck's own Check button on a hidden copy of the question, exactly as the Live Board's own answers do */
function hubSend(id,value){if(W.__sxOn||value==null||!String(value).trim()||!(W.__sxTasks&&W.__sxTasks[id]))return;try{var wrap=D.createElement('div');wrap.hidden=true;var q=D.createElement('div');q.setAttribute('data-question',id);
  var inp=D.createElement('input');inp.value=String(value);inp.setAttribute('data-input',id);var b=D.createElement('button');b.type='button';b.setAttribute('data-action','submit');
  q.appendChild(inp);q.appendChild(b);wrap.appendChild(q);D.body.appendChild(wrap);inp.dispatchEvent(new Event('input',{bubbles:true}));b.click();wrap.remove();(W.__sxSent=W.__sxSent||[]).push([id,String(value)]);}catch(x){}}
function liveSend(s,k,before){var f=s.querySelector('.sx-f-live');if(!f)return;var live=f.dataset.live,ts=liveTasks(s);
  function tx(e){return e?(e.textContent||'').replace(/\s+/g,' ').trim():'';}
  function val(o){var x=o.field?o.field.value:'';if(o.t.kind==='number'){var m=String(x).replace(/,/g,'').match(/-?\d+(\.\d+)?/);return m?m[0]:'';}return x;}
  if(live==='worked'&&k==='next'&&before===0)ts.forEach(function(o){hubSend(o.t.id,val(o));});
  if((live==='mistake'||live==='notes')&&k==='set_chk_1')ts.forEach(function(o){hubSend(o.t.id,val(o));});
  var b=f.querySelector('[data-click="'+k+'"]');
  if(live==='choose'&&/^set_pick_/.test(k)&&ts[0]&&b)hubSend(ts[0].t.id,$$('span span',b).map(tx).filter(Boolean).join(' ')||tx(b));
  if(live==='sure'&&/^set_r\d_/.test(k)&&b){var g=b.closest('[role=group]'),i=$$('[role=group]',f).indexOf(g);if(ts[i])hubSend(ts[i].t.id,tx(b));}}
/* the Video frame follows the deck's own video rule: on a web address it plays in place, from a folder it opens YouTube in a new tab */
function livePlay(f){var p=f.querySelector('.sx-video'),id=p&&p.getAttribute('data-yt');if(!id)return;
  var url='https://www.youtube.com/watch?v='+id,opened=null;
  /* always leave a way out: a visible link to the same video on YouTube (28 Nov 2026, videos sometimes did not play inside a preview) */
  if(!p.querySelector('.sx-yt-open')){var a=D.createElement('a');a.className='sx-yt-open';a.href=url;a.target='_blank';a.rel='noopener';a.textContent='Video not playing? Open it on YouTube';
    a.setAttribute('style','position:absolute;right:12px;top:12px;z-index:5;font:700 13px "Nunito Sans","Segoe UI",sans-serif;color:#12163A;background:#FFD58A;border-radius:999px;padding:8px 14px;text-decoration:none;box-shadow:0 6px 18px rgba(0,0,0,.35)');p.appendChild(a);}
  if(p.querySelector('iframe'))return;
  if(!/^https?:$/.test(location.protocol)){try{opened=W.open(url,'_blank','noopener');}catch(x){}return;}
  var i=D.createElement('iframe');i.src='https://www.youtube.com/embed/'+id+'?autoplay=1&rel=0&modestbranding=1&cc_load_policy=1&playsinline=1&origin='+encodeURIComponent(location.origin);i.title=(p.querySelector('p')||{}).textContent||'Video';
  i.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';i.allowFullscreen=true;i.referrerPolicy='strict-origin-when-cross-origin';i.className='sx-yt';p.insertBefore(i,p.querySelector('.sx-yt-open'));}
function liveDo(s,k,force){var f=s&&s.querySelector('.sx-f-live');if(!f)return;var T=liveT(f);
  if(!force&&T.G&&T.G.indexOf(k)>=0&&liveBoxes(f).some(function(x){return !x.value.trim();}))return;
  var st=s.__st||0,v=s.__v||{},st0=st;if(k==='next')st=Math.min(st+1,T.n-1);else if(k==='back')st=Math.max(st-1,0);else{var p=k.split('_'),nv={},q;for(q in v)nv[q]=v[q];nv[p[1]]=p[2];v=nv;}
  s.__st=st;s.__v=v;livePaint(s);if(!force)liveSend(s,k,st0);if(k==='set_play_1')livePlay(f);}
function liveAll(){$$('section.sx-made').forEach(function(s){if(!s.hidden)livePaint(s);});}
/* in the Steps and Timeline frames, Next and the right arrow show the next step before they move on, and Back undoes one */
function liveStep(c,dir){var f=c&&c.querySelector('.sx-f-live');if(!f||W.__sxSelecting||(W.nlBuildPending&&W.nlBuildPending()))return false;var T=liveT(f),st=c.__st||0;if(!T.steps)return false;
  if(dir>0&&st<T.n-1){liveDo(c,'next',1);return true;}if(dir<0&&st>0){liveDo(c,'back',1);return true;}return false;}
D.addEventListener('click',function(e){if(W.__sxSelecting||!e.target.closest)return;
  var b=e.target.closest('.sx-f-live [data-click]');if(b){e.preventDefault();liveDo(b.closest('section.slide'),b.dataset.click);return;}
  var nx=e.target.closest('footer.footer .next'),pv=e.target.closest('footer.footer .prev');if(!nx&&!pv)return;
  if(liveStep(shown(),nx?1:-1)){e.preventDefault();e.stopPropagation();}},true);
W.addEventListener('keydown',function(e){if(W.__sxSelecting||e.altKey||e.ctrlKey||e.metaKey)return;var t=e.target;
  if(t&&t.matches&&t.matches('input,textarea,select,[contenteditable=true]'))return;
  var b=t&&t.closest&&t.closest('.sx-f-live [data-click]');
  if(b&&(e.key==='Enter'||e.key===' ')){e.preventDefault();e.stopPropagation();liveDo(b.closest('section.slide'),b.dataset.click);return;}
  var d=(e.key==='ArrowRight'||e.key==='PageDown'||e.key===' ')?1:(e.key==='ArrowLeft'||e.key==='PageUp')?-1:0;
  if(d&&liveStep(shown(),d)){e.preventDefault();e.stopPropagation();}},true);
W.__sx={livePaint:livePaint,liveAll:liveAll,liveDo:liveDo,liveTasks:liveTasks,early:early,late:late,fitFrame:fitFrame,applySlide:applySlide,resolve:resolve,pathOf:pathOf,restoreEl:restoreEl,keep:keep,segs:segs,deck:deck,lesson:function(){return LESSON;},lessonSlides:lessonSlides,
  get E(){return E;},set E(v){E=v;W.__sxE=v;},orig:orig,norm:norm,txt:txt,mkSlide:mkSlide,layer:layer,slideBg:slideBg};
})();
