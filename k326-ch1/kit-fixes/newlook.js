(function(){
document.documentElement.classList.add('nl-ready');   /* the new look has arrived: lift the veil put up by the first lines of the file (early_head.py) */
try{if(location.protocol==='file:')document.documentElement.classList.add('nl-local');}catch(e){}   /* opened from a folder: the teacher presenting */
function $$(s,r){return [].slice.call((r||document).querySelectorAll(s));}
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
try{var im=document.querySelector('#mode-investigate .l-pic[data-pic="hst"] img');
  if(im){im.src="__MIRROR__";im.alt="Two engineers inspect the main mirror of the Hubble Space Telescope, which is 2.4 m across";}}catch(e){}
/* talk: timer plus boxes */
function talk(el,k){
  if(el.dataset.nl)return;el.dataset.nl='1';
  var txt=el.textContent.replace(/^\s*TALK\s*/i,'').trim(),rest=txt.replace(/^Talk to your partner\.\s*/i,''),n=/\btwo\b/i.test(txt)?2:1,key='nl-talk-'+k,saved=[];
  try{saved=JSON.parse(localStorage.getItem(key)||'[]');}catch(e){}
  var C=2*Math.PI*52,slots='';
  for(var i=0;i<n;i++)slots+='<label><span>'+(i+1)+'</span><input type="text" autocomplete="off" aria-label="'+(n>1?'Idea '+(i+1):'Your guess')+'" placeholder="Type it here" value="'+esc(saved[i]||'')+'"></label>';
  el.classList.add('nl-talk');
  el.innerHTML='<button type="button" class="nl-ring" aria-label="Start a one minute timer"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="52"></circle><circle cx="60" cy="60" r="52" stroke-dasharray="'+C.toFixed(1)+'" stroke-dashoffset="0"></circle></svg><b>1:00</b><i>Start</i></button><div><p class="nl-th">Talk to your partner</p><p class="nl-ts">'+esc(rest)+'</p><div class="nl-slots">'+slots+'</div></div>';
  var ring=el.querySelector('.nl-ring'),arc=ring.querySelectorAll('circle')[1],b=ring.querySelector('b'),lab=ring.querySelector('i'),left=60,t=null;
  function paint(){b.textContent=Math.floor(left/60)+':'+('0'+(left%60)).slice(-2);arc.setAttribute('stroke-dashoffset',(C*(1-left/60)).toFixed(1));}
  ring.addEventListener('click',function(e){e.stopPropagation();
    if(t){clearInterval(t);t=null;ring.classList.remove('run');lab.textContent='Paused';return;}
    if(left<=0){left=60;ring.classList.remove('done');paint();}
    ring.classList.add('run');lab.textContent='Talk';
    t=setInterval(function(){left--;paint();if(left<=0){clearInterval(t);t=null;ring.classList.remove('run');ring.classList.add('done');lab.textContent='Time';}},1000);});
  $$('input',el).forEach(function(inp){
    ['keydown','keyup','keypress','click','pointerdown','touchstart'].forEach(function(ev){inp.addEventListener(ev,function(e){e.stopPropagation();});});
    inp.addEventListener('input',function(){try{localStorage.setItem(key,JSON.stringify($$('input',el).map(function(x){return x.value;})));}catch(e){}});});
  el.addEventListener('click',function(e){e.stopPropagation();});
}
try{$$('.l-talk').forEach(function(el,i){talk(el,i);});}catch(e){}
/* steps: a count for the header, photos that fill their space, and every step on one page at the end */
function fitPhoto(labEl){
  /* QC 11 Dec 2026: a figure with no photo credit (a table or a drawing) clears the credit the last photo left */
  $$('.rl-svgwrap',labEl).forEach(function(w){var sv=w.querySelector('svg.rl-svg'),nc=w.parentNode&&w.parentNode.querySelector('.nl-credit');if(nc&&!(sv&&sv.querySelector('image')&&sv.querySelector('.stg-credit')))nc.remove();});
  $$('.rl-svgwrap svg.rl-svg',labEl).forEach(function(sv){
    if(!sv.querySelector('image'))return;
    if(!sv.getAttribute('data-nlfit')){
      try{var bb=null;[].forEach.call(sv.children,function(el){if(el.matches('.stg-credit,title,desc,defs,style'))return;try{var b=el.tagName.toLowerCase()==='svg'?{x:el.x.baseVal.value,y:el.y.baseVal.value,width:el.width.baseVal.value,height:el.height.baseVal.value}:el.getBBox();if(b.width<1||b.height<1)return;if(!bb)bb={x:b.x,y:b.y,r:b.x+b.width,b:b.y+b.height};else{bb.x=Math.min(bb.x,b.x);bb.y=Math.min(bb.y,b.y);bb.r=Math.max(bb.r,b.x+b.width);bb.b=Math.max(bb.b,b.y+b.height);}}catch(e){}});
        if(bb){bb={x:bb.x,y:bb.y,width:bb.r-bb.x,height:bb.b-bb.y};var cr=sv.querySelector('.stg-credit'),wrap=sv.parentNode;if(cr){cr.style.display='none';var nc=wrap.parentNode.querySelector('.nl-credit');if(!nc){nc=document.createElement('div');nc.className='nl-credit';wrap.parentNode.insertBefore(nc,wrap);}nc.textContent=cr.textContent;}}
        if(bb&&bb.width>10&&bb.height>10){var pad=6;sv.setAttribute('viewBox',(bb.x-pad)+' '+(bb.y-pad)+' '+(bb.width+2*pad)+' '+(bb.height+2*pad));sv.setAttribute('preserveAspectRatio','xMidYMid meet');sv.setAttribute('data-nlfit','1');}}catch(e){}
    }
    callout(labEl,sv);
  });
}
/* the caption points at the part of the photo it is about */
function callout(labEl,sv){
  var fig=labEl.querySelector('.rl-fig'),cue=labEl.querySelector('.rl-cue');if(!fig||!cue)return;
  var hl=null;$$('rect,path,circle,ellipse',sv).forEach(function(el){if(hl)return;try{var cs=getComputedStyle(el);if(cs.strokeDasharray&&cs.strokeDasharray!=='none'&&el.getBBox().width>12&&el.getBBox().height>12)hl=el;}catch(e){}});
  function place(){
    if(!hl||!document.body.contains(hl)){if(cue.classList.contains('nl-callout'))cue.classList.remove('nl-callout');cue.style.left='';cue.style.top='';return;}
    hl.style.stroke='#F2B84B';hl.style.strokeWidth='4';hl.style.filter='drop-shadow(0 0 8px rgba(242,184,75,.9))';
    if(!cue.classList.contains('nl-callout'))cue.classList.add('nl-callout');
    var fr=fig.getBoundingClientRect(),hr=hl.getBoundingClientRect();if(!fr.width||!hr.width)return;
    var w=cue.offsetWidth,x=hr.left+hr.width/2-fr.left,minX=w/2+4,maxX=fr.width-w/2-4;
    cue.style.setProperty('--nl-stem',(x-Math.max(minX,Math.min(maxX,x)))+'px');
    cue.style.left=Math.max(minX,Math.min(maxX,x))+'px';cue.style.top=(hr.bottom-fr.top+18)+'px';
  }
  place();requestAnimationFrame(place);setTimeout(place,400);setTimeout(place,1300);
  if(!fig.__nlResize){fig.__nlResize=true;window.addEventListener('resize',function(){fitPhoto(labEl);});}
}
/* the spotlight layout depends on the model's shape: wide models stack, tall ones sit beside the question, photos keep their own layout */
function shape(labEl){var sv=labEl.querySelector('.rl-svgwrap svg.rl-svg');if(!sv)return;var img=!!sv.querySelector('image'),vb=(sv.getAttribute('viewBox')||'').split(/[ ,]+/).map(Number),ar=vb.length===4&&vb[3]>0?vb[2]/vb[3]:1,w=!img&&ar>=3,t=!img&&ar<3;
  if(labEl.classList.contains('nl-wide')!==w)labEl.classList.toggle('nl-wide',w);if(labEl.classList.contains('nl-tall')!==t)labEl.classList.toggle('nl-tall',t);if(labEl.classList.contains('nl-photo')!==img)labEl.classList.toggle('nl-photo',img);
  if(img&&sv.getAttribute('data-nlfit')){var a=(ar||1).toFixed(3);if(sv.style.getPropertyValue('--nlar')!==a)sv.style.setProperty('--nlar',a);}}
/* a photo can only be cropped once its slide is on screen: check again whenever a slide is shown */
setInterval(function(){$$('.slide:not([hidden]) .rl-lab').forEach(function(l){var sv=l.querySelector('.rl-svgwrap svg.rl-svg');if(sv&&sv.querySelector('image')&&!sv.getAttribute('data-nlfit')){try{fitPhoto(l);shape(l);}catch(e){}}});},500);
$$('.rl-lab').forEach(function(labEl){
  var slide=labEl.closest('.slide'),log=[],busy=false;if(!slide)return;
  function figNow(){var w=labEl.querySelector('.rl-svgwrap');return w?w.innerHTML:'';}
  function add(kind,text,html){text=text.replace(/\s+/g,' ').trim();if(!text||log.some(function(x){return x.t===text;}))return;if(log.length<8)log.push({k:kind,t:text,h:html||esc(text),f:figNow()});}
  function open(){
    var old=slide.querySelector('.nl-sum');if(old)old.remove();
    var h=slide.querySelector('h1'),d=document.createElement('div'),ideas=log.filter(function(x){return x.k==='idea';}),facts=log.filter(function(x){return x.k!=='idea';});
    var same=log.every(function(x){return x.f.length===log[0].f.length;}),photo=function(f){return /<image/.test(f)?' photo':'';};
    var hero=ideas.map(function(x){return '<p class="nl-hero">'+x.h+'</p>';}).join('');
    var body=same
      ?'<div class="nl-split"><div class="nl-vis'+photo(log[0].f)+'">'+log[0].f+'</div><ol class="nl-facts">'+facts.map(function(x,i){return '<li style="--i:'+(i+1)+'">'+x.h+'</li>';}).join('')+'</ol></div>'
      :'<ol class="nl-gal">'+facts.map(function(x,i){return '<li style="--i:'+(i+1)+'"><div class="nl-vis'+photo(x.f)+'">'+x.f+'</div><p>'+x.h+'</p></li>';}).join('')+'</ol>';
    d.className='nl-sum';d.setAttribute('role','dialog');d.setAttribute('aria-label','All together');
    d.innerHTML='<div class="nl-sumhead"><div><p class="nl-eye">All together</p><h2>'+esc(h?h.textContent:'')+'</h2></div><button type="button" class="primary nl-close">Back to the slide</button></div>'+hero+body;
    slide.appendChild(d);d.querySelector('.nl-close').addEventListener('click',function(){d.remove();});
  }
  function scan(){
    if(busy)return;busy=true;
    try{fitPhoto(labEl);shape(labEl);var card=labEl.querySelector('.rl-card');if(card){
      var st=$$('.rl-stages span',card),idx=-1;st.forEach(function(s,i){if(s.classList.contains('on'))idx=i;});
      var bar=card.querySelector('.rl-stages');if(bar&&st.length)bar.setAttribute('data-nl',(idx+1)+' of '+st.length);
      if(slide.id==='meet-instruments'&&idx>=0){var bb=st[idx].querySelector('b');if(bb&&/^\d+\s+/.test(bb.textContent))bb.textContent=bb.textContent.replace(/^\d+\s+/,'');}
      var nm=card.querySelector('.stg-name');if(nm)add('idea',nm.textContent,esc(nm.textContent).replace(new RegExp('('+$$('b',nm).map(function(x){return x.textContent.trim().replace(/[.*+?^${}()|[\]\\]/g,'\\$&');}).filter(Boolean).join('|')+')','g'),$$('b',nm).length?'<b>$1</b>':'$1'));
      var fb=card.querySelector('.rl-fb.good');if(fb)add('fb',fb.textContent.replace(/^\s*(Yes|Correct|Right|That is right)[.!,]?\s*/i,'').replace(/\s*(Tell|Ask|Show) your partner[^.?!]*[.?!]/gi,''));   /* All together carries the science statement only, never the partner prompt (5 Dec 2026) */
      if(log.length>=2&&!card.querySelector('.nl-all')){var bt=document.createElement('button');bt.type='button';bt.className='nl-all';bt.textContent='See it all together';bt.addEventListener('click',open);var nv=card.querySelector('.rl-nav');if(nv){var pr=nv.querySelector('.primary');nv.insertBefore(bt,pr||null);}else card.appendChild(bt);}   /* in the nav row, not a row of its own, so the card fits after an answer (26 Nov 2026) */
    }}catch(e){}
    busy=false;
  }
  try{new MutationObserver(scan).observe(labEl,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:['class']});}catch(e){}
  scan();
});
/* no "Who are you?" box: a lesson opened from the hub is already signed in, and any other way opens as a guest */
(function(){var tries=0,done=false;
  function vis(e){return !!(e&&e.offsetParent!==null);}
  var t=setInterval(function(){tries++;
    try{var box=$$('.lbx').filter(vis)[0]||$$('.lbx')[0];
      if(box&&!done){var a=$$('a,button',box).filter(function(x){return /Look at the lesson now/i.test(x.textContent);})[0];
        if(a){done=true;a.click();clearInterval(t);
          document.documentElement.classList.add('nl-guest-on');   /* 23 Nov: no guest notice on screen */
          return;}
        if(tries>8){document.body.classList.add('nl-showbox');clearInterval(t);}   /* sign-in is required here, for example during a live lesson */
      }
    }catch(e){}
    if(tries>40)clearInterval(t);
  },200);
})();
})();

/* Story slide, Title sequence look (18 Nov 2026): wrap each word of the big line in a mask so it can rise like a film title.
   Only the presentation changes. The words and the engine's beats stay as they are. */
try{(function(){var st=document.getElementById('mode-investigate');if(!st||!st.classList.contains('l-story'))return;st.classList.add('ts');
 var esc=function(w){return w.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')};
 function wrapBig(p){if(p.querySelector('.nl-w'))return;var t=p.textContent.replace(/\s+/g,' ').trim();p.classList.toggle('nl-long',t.length>44);
  p.setAttribute('aria-label',t);var ws=t.split(' ').reduce(function(a,w){var q=a[a.length-1];if(a.length&&((/^(mm|cm|m|km|kg|g|s|ms|lb)[.,?!]?$/.test(w)&&/\d/.test(q))||(/^\d{3}([.,?!]|$)/.test(w)&&/(^|\u00a0)\d{1,3}$/.test(q)))){a[a.length-1]+='\u00a0'+w}else a.push(w);return a},[]);/* 25 Nov 2026: a number written with a space every three digits (22 300) also stays on one line */p.innerHTML=ws.map(function(w,k){return '<span class="nl-w" aria-hidden="true"><i style="--k:'+k+'">'+esc(w)+'</i></span>'}).join(' ');}
 window.nlWrapBig=wrapBig;st.querySelectorAll('.l-big').forEach(wrapBig);
})();}catch(e){}

/* Story: an amber button inside the story moves to the next beat through the engine's own Next.
   It is quiet on a talk beat, where the timer and the answer boxes come first, and gone on the last beat. */
try{(function(){var st=document.getElementById('mode-investigate');if(!st||!st.classList.contains('ts'))return;var lines=st.querySelector('.l-story-lines');if(!lines)return;
 var labels=['See what came back','What went wrong?','See the answer','How did it happen?','What happened next?','See today’s question'];
 var bn=document.createElement('button');bn.type='button';bn.className='nl-beatnext';lines.appendChild(bn);
 bn.addEventListener('click',function(e){e.preventDefault();var n=document.querySelector('footer.footer .next')||document.querySelector('.next');if(n)n.click();});
 var beats=[].slice.call(st.querySelectorAll('.l-beat'));
 function sync(){var i=beats.findIndex(function(b){return !b.hidden});if(i<0)i=0;var last=i>=beats.length-1;bn.hidden=last;if(last)return;
  var talk=!!beats[i].querySelector('.nl-talk');bn.classList.toggle('quiet',talk);bn.innerHTML=(beats[i].getAttribute('data-next')||labels[i]||'Next')+' &nbsp;›';
  bn.style.animation='none';void bn.offsetWidth;bn.style.animation='';}
 beats.forEach(function(b){new MutationObserver(sync).observe(b,{attributes:true,attributeFilter:['hidden']});});sync();
})();}catch(e){}

/* ===== Segment transition (18 Nov 2026): warp jump into a new galaxy at the start of each part of the lesson =====
   Deck-specific: SEG lists the first slide of each part, its name and the kind of galaxy. The name says what students will do or find out in that part ("Tools that measure length"), never a lesson-mode word such as Learn or Explore. Any separator slide
   (.p5-transition) in a combined deck also gets one, named by its heading. Visual only: the engine's slide change
   has already happened underneath, and the slide's own entrance motion waits until the warp ends. */
try{(function(){
 var SEG=[['mode-investigate','A blurry telescope','spiral'],['ruler-lab','How exact is a ruler?','barred'],['meet-instruments','Tools that measure length','ring'],['instrument-arcade','Match the tool to the object','nebula'],['l5-exit','Two questions before you go','elliptical']];
  /* 24 Nov 2026: a deck names its own parts in <script type="application/json" id="nl-seg">, so newlook.js is never edited per deck */
  try{var segEl=document.getElementById('nl-seg');if(segEl){var segJ=JSON.parse(segEl.textContent);if(segJ&&segJ.length)SEG=segJ;}}catch(e){}
 var stage=document.querySelector('.stage')||document.querySelector('main');if(!stage)return;
 var slides=[].slice.call(stage.querySelectorAll('section.slide'));if(!slides.length)return;
 var segOf={};SEG.forEach(function(s,k){segOf[s[0]]={n:k+1,total:SEG.length,name:s[1],kind:s[2]};});
 var kinds=['spiral','barred','ring','nebula','elliptical'],sepN=0;
 slides.forEach(function(s){if(s.classList.contains('p5-transition')&&!segOf[s.id]){var h=s.querySelector('h1');segOf[s.id]={n:++sepN,total:0,name:h?h.textContent.trim():'Next part',kind:kinds[sepN%5]};}});
 /* a part is named by what students will do or find out. A lesson-mode word (Hook, Explore, Learn, Play, Check) tells them nothing, so it is replaced by the slide's own heading */
  var GENERIC=/^(hook|explore|learn|play|check|practice|apply|notes|intro|starter|summary|next part|part \d+)$/i;
  Object.keys(segOf).forEach(function(id){var g=segOf[id];if(GENERIC.test(String(g.name).trim())){var s0=document.getElementById(id),h0=s0&&s0.querySelector('h1');if(h0&&h0.textContent.trim())g.name=h0.textContent.replace(/\s+/g,' ').trim();}});
  if(window.__sx)try{window.__sx.segs(segOf,slides);}catch(e){}
 window.nlSegs={segOf:segOf,refresh:function(){if(window.__sx){Object.keys(segOf).forEach(function(k){if(!SEG.some(function(x){return x[0]===k})&&!(document.getElementById(k)||{classList:{contains:function(){return 0}}}).classList.contains('p5-transition'))delete segOf[k];});SEG.forEach(function(x,k){if(!segOf[x[0]])segOf[x[0]]={n:k+1,total:SEG.length,name:x[1],kind:x[2]};});window.__sx.segs(segOf,slides);}}};
 var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
 function rnd(a,b){return a+Math.random()*(b-a)}function gauss(){return (Math.random()+Math.random()+Math.random()-1.5)/1.5}
 function makeGalaxy(kind){var P=[],i,arms=kind==='spiral'?2:2,N={spiral:5200,barred:4800,ring:4200,elliptical:4200,nebula:420}[kind]||4000;
  for(i=0;i<N;i++){var x,y,r,c,a,s=0;
   if(kind==='spiral'||kind==='barred'){var k=i%arms;r=Math.pow(Math.random(),.55);var th=k*Math.PI*2/arms+r*(kind==='spiral'?5.6:4.4)+gauss()*.36*(1-r*.5);
    if(kind==='barred'&&r<.3){x=gauss()*.36;y=gauss()*.07;}else{x=r*Math.cos(th);y=r*Math.sin(th);}
    if(r<.16){c=[255,232,200];a=.9}else if(Math.random()<.16){c=[255,150,200];a=.7}else{c=[160,190,255];a=.7}
    if(Math.random()<.07&&r>.18){s=1;a=.035;c=Math.random()<.3?[255,140,200]:[120,150,255];}}
   else if(kind==='ring'){if(i<1300){r=Math.abs(gauss())*.17;var t1=rnd(0,6.283);x=r*Math.cos(t1);y=r*Math.sin(t1);c=[255,226,200];a=.9}
    else{r=.72+gauss()*.08;var t2=rnd(0,6.283);x=r*Math.cos(t2);y=r*Math.sin(t2);c=Math.random()<.5?[255,140,215]:[180,160,255];a=.8;if(Math.random()<.08){s=1;a=.04}}}
   else if(kind==='elliptical'){x=gauss()*.95;y=gauss()*.6;var d0=Math.hypot(x/.95,y/.6);c=d0<.4?[255,230,200]:[255,200,150];a=Math.max(.15,.6-d0*.35);if(Math.random()<.12){s=1;a=.018}}
   else{x=gauss()*1.25;y=gauss()*.85;c=Math.random()<.5?[80,220,210]:[235,105,200];a=.022;s=1;if(i%4===0){s=0;a=.85;c=[230,235,255]}}
   P.push([x,y,c,a,s]);}
  return P;}
 var spriteCache={};function sprite(c){var k=c.join(',');if(spriteCache[k])return spriteCache[k];var o=document.createElement('canvas');o.width=o.height=64;var g=o.getContext('2d'),gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba('+k+',1)');gr.addColorStop(1,'rgba('+k+',0)');g.fillStyle=gr;g.fillRect(0,0,64,64);spriteCache[k]=o;return o;}
 function playWarp(seg,done){
  var ov=document.createElement('div');ov.id='nl-warp';ov.setAttribute('aria-hidden','true');
  var nm=seg.name.split(' ').map(function(w){return '<span><i>'+w.replace(/</g,'&lt;')+'</i></span>'}).join(' ');
  var lab=seg.total?('Part '+seg.n+' of '+seg.total):('Part '+seg.n);
  ov.innerHTML='<canvas></canvas><div class="flash"></div><div class="bar t"></div><div class="bar b"></div><div class="ttl"><div class="lab">'+lab+'</div><div class="num">'+(seg.n<10?'0':'')+seg.n+'</div><div class="nm">'+nm+'</div></div><div class="skip">Tap to skip</div>';
  document.body.appendChild(ov);document.body.classList.add('nl-warping');
  var cv=ov.querySelector('canvas'),ctx=cv.getContext('2d'),dpr=Math.min(2,window.devicePixelRatio||1),W,H,ended=false;
  function size(){W=cv.width=innerWidth*dpr;H=cv.height=innerHeight*dpr;}size();
  var stars=[];for(var i=0;i<420;i++)stars.push({x:rnd(-1,1),y:rnd(-1,1),z:rnd(.05,1)});
  var kind=seg.kind,gal=makeGalaxy(seg.kind),rot0=rnd(0,6.28),tilt=seg.kind==='ring'?.62:.5,T0=performance.now(),flashed=false,titled=false;
  function finish(){if(ended)return;ended=true;ov.classList.add('out');document.body.classList.remove('nl-warping');setTimeout(function(){if(ov.parentNode)ov.remove();},750);if(done)done();}
  ov.addEventListener('click',finish);var key=function(){finish();document.removeEventListener('keydown',key,true)};document.addEventListener('keydown',key,true);
  requestAnimationFrame(function(){ov.classList.add('on');});
  if(reduce){ov.classList.add('ttl-in');setTimeout(finish,1400);return;}
  function frame(now){if(ended)return;var t=(now-T0)/1000;ctx.setTransform(1,0,0,1,0,0);ctx.globalCompositeOperation='source-over';ctx.fillStyle='rgba(2,3,9,'+(t<1.15?.35:.6)+')';ctx.fillRect(0,0,W,H);
   var cx=W/2,cy=H/2,R=Math.min(W,H);
   // warp stars: speed ramps up, then the field calms as the galaxy arrives
   var sp=t<1.15?(.004+Math.pow(t/1.15,3)*.09):Math.max(.002,.05*Math.exp(-(t-1.15)*3));
   ctx.globalCompositeOperation='lighter';
   for(var k=0;k<stars.length;k++){var s=stars[k],z0=s.z;s.z-=sp;if(s.z<=.02){s.x=rnd(-1,1);s.y=rnd(-1,1);s.z=1;z0=1;}
    var x1=cx+s.x/z0*R*.5,y1=cy+s.y/z0*R*.5,x2=cx+s.x/s.z*R*.5,y2=cy+s.y/s.z*R*.5,al=Math.min(1,(1-s.z)*1.4);
    ctx.strokeStyle='rgba(215,222,255,'+al+')';ctx.lineWidth=Math.max(1,(1-s.z)*2.4*dpr);ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke();}
   if(t>1.15&&!flashed){flashed=true;ov.querySelector('.flash').classList.add('go');}
   // the new galaxy: the camera falls toward it from far away
   if(t>1.05){var p=Math.min(1,(t-1.05)/1.95),e=1-Math.pow(1-p,2.4),sc=.03*Math.pow(36,e)*R*.5,rot=rot0+t*.22,co=Math.cos(rot),si=Math.sin(rot),fade=t>2.65?Math.max(0,1-(t-2.65)/.5):1;
    var cr=Math.max(6,sc*.42),core=ctx.createRadialGradient(cx,cy,0,cx,cy,cr);core.addColorStop(0,'rgba(255,238,215,'+(.6*fade)+')');core.addColorStop(1,'rgba(255,238,215,0)');ctx.fillStyle=core;ctx.beginPath();ctx.arc(cx,cy,cr,0,6.283);ctx.fill();
    for(var g=0;g<gal.length;g++){var q=gal[g],gx=q[0]*co-q[1]*tilt*si,gy=q[0]*si+q[1]*tilt*co,px=cx+gx*sc,py=cy+gy*sc;if(px<-200||py<-200||px>W+200||py>H+200)continue;
     var al2=q[3]*fade;if(q[4]){var rr=Math.max(8,sc*(kind==='nebula'?.34:kind==='elliptical'?.2:.1));ctx.globalAlpha=al2;ctx.drawImage(sprite(q[2]),px-rr,py-rr,rr*2,rr*2);ctx.globalAlpha=1;}
     else{var d=Math.max(1,dpr*(.7+e*1.8));ctx.fillStyle='rgba('+q[2]+','+al2+')';ctx.fillRect(px,py,d,d);}}}
   if(t>1.3&&!titled){titled=true;ov.classList.add('ttl-in');setTimeout(function(){ov.classList.add('shake');},300);}
   if(t>3.15){finish();return;}
   requestAnimationFrame(frame);}
  requestAnimationFrame(frame);}
 var last=slides.filter(function(x){return !x.hidden})[0]||null,busy=false,gesture=0;
 /* only a person moving forward starts a warp: a change made by a script (checks, screenshots, the Hub) does not */
 ['pointerdown','keydown','touchstart'].forEach(function(ev){document.addEventListener(ev,function(){gesture=Date.now();},true);});
 new MutationObserver(function(){var cur=slides.filter(function(x){return !x.hidden})[0];if(!cur||cur===last)return;var prev=last;last=cur;
  var seg=segOf[cur.id];if(!seg||busy||!prev||window.__sxOn||Date.now()-gesture>1500)return;
  if(slides.indexOf(cur)<slides.indexOf(prev))return;
  busy=true;playWarp(seg,function(){busy=false;});}).observe(stage,{attributes:true,attributeFilter:['hidden'],subtree:true});
 window.nlPlayWarp=function(id){var s=segOf[id];if(s)playWarp(s);};
})();}catch(e){}

/* ===== Fit short screens (23 Nov 2026). The teacher's laptop shows the lesson at 1277 x 633 (1920 x 1080 at 150 %, in a
   browser window). The slides are made for 768 high or more, so below 760 the whole page is zoomed to fit. --nvh and --nvw
   tell the CSS the size the page is then laid out at (fitunits.py rewrites every vh and vw to use them). ===== */
try{(function(){var R=document.documentElement;
  function fit(){var h=window.innerHeight,w=window.innerWidth,k=h<760?Math.max(.6,h/780):1;   /* 780, not 768: a little room to spare, so nothing touches the strip */
    if(k<1){R.style.zoom=k.toFixed(4);R.style.setProperty('--nvh',(h/k/100).toFixed(3)+'px');R.style.setProperty('--nvw',(w/k/100).toFixed(3)+'px');}
    else{R.style.zoom='';R.style.removeProperty('--nvh');R.style.removeProperty('--nvw');}
    R.setAttribute('data-fit',k<1?k.toFixed(3):'1');}
  fit();window.addEventListener('resize',fit);window.nlFit=fit;})();}catch(e){}

/* ===== One thing per click, for the teacher (23 Nov 2026). "I always make it such that one element pops up at a time
   with each click." When the teacher presents (the Hub's presenter view, the Studio twin, or the file opened from a
   folder), a slide opens with its heading only. Each press of Next, the right arrow or the clicker brings in the next
   piece, and Back takes the last one away. Students opening the lesson from the site see every piece at once.
   ?present=1 or ?present=0 in the address forces it on or off. Check scripts leave it off. ===== */
try{(function(){var W=window,D=document,q=/[?&]present=([01])/.exec(location.search||'');
  function on(){if(q)return q[1]==='1';if(navigator.webdriver)return false;
    return D.body.classList.contains('lb-presenter')||!!D.querySelector('#studio-edits[data-twin]')||location.protocol==='file:';}
  function vis(e){return e.offsetWidth>0&&getComputedStyle(e).visibility!=='hidden';}
  function kids(e){return [].slice.call(e.children).filter(vis);}
  var SKIP='h1,.slide-meta,.sx-kick,.sx-credit,.sx-num,.sx-layer,.sx-bg,script,style,[aria-hidden=true],.source-ref';
  var STOP='.rl-fig,.rl-card,.paper,.wb-panel,.question-pager,.quiz,.arcade,article,li,figure,.sx-pic,.sx-ring,.sx-mid,.sx-key,.sx-video,[role=button],[role=group],button,input,textarea,svg,img,table';
  function label(e){var c=getComputedStyle(e);return c.textTransform==='uppercase'&&parseFloat(c.fontSize)<=19;}
  function box(e){var c=getComputedStyle(e);return c.backgroundColor!=='rgba(0, 0, 0, 0)'||parseFloat(c.borderTopWidth)>0||c.backgroundImage!=='none';}
  function text(e){return [].some.call(e.childNodes,function(n){return n.nodeType===3&&n.nodeValue.trim();});}
  function collect(e,out,depth){kids(e).forEach(function(c){if(c.matches(SKIP)||label(c))return;
      if(c.matches('p')&&parseFloat(getComputedStyle(c).fontSize)<=14)return;                     /* a photo credit stays */
      var k=kids(c);if(depth<5&&!c.matches(STOP)&&!text(c)&&!box(c)&&k.length>=1&&(k.length>=2||!k[0].matches(STOP)||depth<2)){collect(c,out,depth+1);return;}
      if(c.matches('.lbx-who')&&out.length){(out[out.length-1].__with=out[out.length-1].__with||[]).push(c);return;}   /* the sign-in line comes with the Start button */
      out.push(c);});return out;}
  function pieces(s){if(s.matches('.ts')||s.querySelector('.sx-f-compare'))return [];var lv=s.querySelector('.sx-f-live');
    if(lv){if(!/^(lineup|notes|sure|choose|number|video|mistake)$/.test(lv.dataset.live))return [];return collect(lv.querySelector('.sx-stage'),[],0);}
    return collect(s,[],0);}
  function shown(){return [].slice.call(D.querySelectorAll('section.slide')).filter(function(x){return !x.hidden&&x.offsetWidth;})[0];}
  function setup(s){if(!s||s.__bdone||s.__bp||!on()||W.__sxOn)return;var p=pieces(s);if(p.length<2&&!(p.length===1&&s.querySelector('h1')))return;
    p.forEach(function(e){all(e).forEach(function(x){x.classList.add('nl-wait');});});s.__bp=p;s.__bi=0;}
  function all(e){return [e].concat(e.__with||[]);}
  function pending(){var s=shown();return !!(s&&s.__bp&&s.__bi<s.__bp.length&&!W.__sxOn);}
  function step(dir){var s=shown();if(!s||!s.__bp||W.__sxOn)return false;
    if(dir>0&&s.__bi<s.__bp.length){all(s.__bp[s.__bi++]).forEach(function(e){e.classList.add('nl-in');void e.offsetWidth;e.classList.remove('nl-wait');setTimeout(function(){e.classList.remove('nl-in');},800);});
      if(s.__bi>=s.__bp.length)s.__bdone=1;return true;}
    if(dir<0&&s.__bi>0&&!s.__bdone){all(s.__bp[--s.__bi]).forEach(function(x){x.classList.add('nl-wait');});return true;}return false;}
  W.nlBuildPending=pending;W.nlBuildStep=step;
  D.addEventListener('click',function(e){if(!e.target.closest)return;var nx=e.target.closest('footer.footer .next'),pv=e.target.closest('footer.footer .prev');if(!nx&&!pv)return;
    if(step(nx?1:-1)){e.preventDefault();e.stopImmediatePropagation();}},true);
  W.addEventListener('keydown',function(e){if(e.altKey||e.ctrlKey||e.metaKey)return;var t=e.target;if(t&&t.matches&&t.matches('input,textarea,select,[contenteditable=true]'))return;
    var d=(e.key==='ArrowRight'||e.key==='PageDown'||e.key===' '||e.key==='Enter')?1:(e.key==='ArrowLeft'||e.key==='PageUp')?-1:0;if(!d)return;
    if((e.key===' '||e.key==='Enter')&&t&&t.closest&&t.closest('button,a,[role=button]'))return;
    if(step(d)){e.preventDefault();e.stopImmediatePropagation();}},true);
  var last=null;function look(){var s=shown();if(s&&s!==last){last=s;setTimeout(function(){setup(s);},30);}}
  try{new MutationObserver(look).observe(D.body,{subtree:true,attributes:true,attributeFilter:['hidden','class']});}catch(x){}
  W.addEventListener('load',function(){setTimeout(look,200);});setTimeout(look,400);})();}catch(e){}

/* ===== Choose cues (25 Nov 2026). The teacher: "does the user know that they have to select the options? ... small instructions that are
   visually very obvious ... not lengthy instructions". Every group of things a student must tap gets one short pill sitting on its top edge (it takes no space, so no slide grows), with a
   tapping hand: "Tap one answer", "Tap the box it belongs in", "Tap the best tool". The options breathe with a soft white ring three times.
   The pill fades (keeping its space, so nothing jumps) once the student has picked. Never amber: amber stays for the next press.
   A deck can ask for a cue on anything with data-pick-cue="Words". ===== */
try{(function(){var D=document,W=window;
  var HAND='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7.4 4.6a3.6 3.6 0 0 1 6.2 0" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" opacity=".75"/><path d="M9 11.5V7a1.5 1.5 0 0 1 3 0v4.5m0-1.3a1.5 1.5 0 0 1 3 0v1.3m0-.6a1.5 1.5 0 0 1 3 0V15a6 6 0 0 1-6 6h-.8a6 6 0 0 1-4.7-2.3l-2.3-2.9a1.5 1.5 0 0 1 2.3-1.9L9 15.6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var RULES=[['.rl-opts','Tap one answer',0],['.task-options','Tap one answer',0],['.en-bins','Tap the box it belongs in',1],['.arcade-tools','Tap the best tool',0],['.en-ctrl','Tap the buttons to try it',2],['.c1-seg > div','Tap each instrument',2],['[data-pick-cue]','',3]];
  var SEL=RULES.map(function(r){return r[0];}).join(',');
  function picked(g,kind){if(kind>=2)return g.__nlTouched===true;return !!g.querySelector('[aria-pressed="true"],input:checked');}
  function deco(){RULES.forEach(function(r){[].forEach.call(D.querySelectorAll('section.slide:not([hidden]) '+r[0]),function(g){
      if(g.closest('#studio-ui,.st-panel,.nl-pick'))return;var kind=r[2],txt=g.getAttribute('data-pick-cue')||r[1];if(!txt)return;
      var c=g.firstElementChild;if(!(c&&c.classList.contains('nl-pick'))){c=D.createElement('p');c.className='nl-pick'+(kind===1||g.hasAttribute('data-pick-center')?' nl-pick-c':'')+(g.closest('.rl-svgwrap,.po-file,.en-sort-card,.lab-model')||kind===2?' nl-pick-ink':'');c.setAttribute('aria-hidden','true');c.innerHTML=HAND+'<span>'+txt+'</span>';if(getComputedStyle(g).position==='static')g.style.position='relative';g.classList.add('nl-pick-host');g.insertBefore(c,g.firstChild);}
      var d=picked(g,kind);if(c.classList.contains('done')!==d)c.classList.toggle('done',d);if(g.classList.contains('nl-pick-wait')===d)g.classList.toggle('nl-pick-wait',!d);});});}
  var q=0;function soon(){if(q)return;q=requestAnimationFrame(function(){q=0;try{deco();}catch(e){}});}
  D.addEventListener('click',function(e){var g=e.target.closest&&e.target.closest(SEL);if(g){g.__nlTouched=true;soon();setTimeout(soon,60);}},true);
  D.addEventListener('change',function(){soon();},true);
  try{new MutationObserver(soon).observe(D.body,{subtree:true,childList:true,attributes:true,attributeFilter:['hidden','aria-pressed']});}catch(x){}
  W.addEventListener('load',function(){setTimeout(soon,300);});setTimeout(soon,600);})();}catch(e){}
/* Questions are called questions (26 Nov 2026, from the K326 Lesson 1 review). The engine's question pager said "Part 1 of 3" and "Next part",
   while the lesson itself is cut into Parts 1 to 4 with warps between them, so a student on the starter read "Next part" as "leave this slide".
   The engine is not touched: its words are changed where it writes them. */
try{(function(){var D=document;
  function fix(root){root.querySelectorAll('.question-pager').forEach(function(pg){
    var c=pg.querySelector('.pager-caption');if(c&&/^Part \d/.test(c.textContent))c.textContent=c.textContent.replace(/^Part (\d+) of (\d+)/,'Question $1 of $2');
    pg.querySelectorAll('.pager-nav button[aria-label^="Part "]').forEach(function(b){b.setAttribute('aria-label',b.getAttribute('aria-label').replace('Part ','Question '));});
    pg.querySelectorAll('.pager-foot button').forEach(function(b){if(/part/.test(b.textContent))b.textContent=b.textContent.replace('Previous part','Previous question').replace('Next part','Next question');});});}
  var q=0;function soon(){if(q)return;q=requestAnimationFrame(function(){q=0;try{fix(D);}catch(e){}});}
  try{new MutationObserver(soon).observe(D.body,{subtree:true,childList:true,characterData:true});}catch(x){}soon();})();}catch(e){}
