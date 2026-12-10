(function(){var INST=__INST__;
/* K223 Topic 10 lab bridge (11 Dec 2026), made from the T9 bridge. A lab opens full screen in an iframe (srcdoc) from the simulation
   stored in the file as base64 (<script type="text/plain" id="t10-sim-XX">). The part reaches the simulation through window.__SIMQ.
   Answers the simulation posts are recorded as Hub tasks. When the student goes back to the slides, the lab's iframe is unloaded
   (about:blank, then removed), so a closed lab never keeps running on an iPad. A lab slide with no simulation yet shows "Coming soon". */
var frames={},ov=null,cur=null;
function teacher(){var b=document.body,d=document.documentElement;return b.classList.contains('lb-presenter')||d.classList.contains('lb-presenter')}
function blob(k){return document.getElementById('t10-sim-'+INST[k][0])}
function src(k){var it=INST[k],el=blob(k);if(!el)return '<p>This lab is not in the file yet.</p>';var b=atob(el.textContent.trim()),u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);
 var h=new TextDecoder('utf-8').decode(u),q=it[1];if(teacher())q+=(q?'&':'?')+'teacher=1';
 h=h.replace(/new URLSearchParams\(location\.search\)/g,'new URLSearchParams(window.__SIMQ||location.search)');h=h.replace('/[?&]teacher=1\\b/.test(location.search)','/[?&]teacher=1\\b/.test(window.__SIMQ||location.search)');
 var shim='<script>window.__SIMQ='+JSON.stringify(q)+';<\/script>';var m=h.match(/<head[^>]*>/i);return m?h.replace(m[0],m[0]+shim):shim+h}
function build(){ov=document.createElement('div');ov.className='h10-simov';ov.hidden=true;ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');
 ov.innerHTML='<div class="h10-simbar"><button type="button" class="h10-simback">← Back to the slides</button><b></b></div><div class="h10-simstage"></div>';
 document.body.appendChild(ov);ov.querySelector('.h10-simback').addEventListener('click',close)}
function unzoom(){if(!ov)return;var z=parseFloat(getComputedStyle(document.documentElement).zoom)||1;ov.style.zoom=z&&Math.abs(z-1)>.001?String(1/z):''}
addEventListener('resize',function(){if(cur)unzoom()});
function editing(){var d=document.documentElement,b=document.body;return d.classList.contains('sx-on')||b.classList.contains('sx-on')}
/* leaving a lab: tell the simulation to pause first (it stops its clock and sound), hide its frame, then blank and remove it */
function unload(k){var f=frames[k];if(!f)return;delete frames[k];try{f.contentWindow.postMessage({type:'pause'},'*')}catch(e){}try{f.style.visibility='hidden'}catch(e){}
 setTimeout(function(){try{f.src='about:blank';f.removeAttribute('srcdoc');f.remove()}catch(e){}},150)}
function open(k){if(!INST[k]||!blob(k))return;if(!ov)build();for(var x in frames)if(x!==k)unload(x);cur=k;ov.querySelector('b').textContent=INST[k][2];var st=ov.querySelector('.h10-simstage');
 if(!frames[k]){var f=document.createElement('iframe');f.name='sim-'+k;f.title=INST[k][2];f.setAttribute('allow','fullscreen; autoplay');f.setAttribute('allowfullscreen','');f.srcdoc=src(k);st.appendChild(f);frames[k]=f}
 unzoom();ov.hidden=false;document.body.classList.add('h10-simopen');setTimeout(function(){try{frames[k].focus()}catch(e){}},60)}
function close(){if(ov)ov.hidden=true;document.body.classList.remove('h10-simopen');if(cur)unload(cur);cur=null;refresh();try{document.activeElement.blur()}catch(e){}}
function refresh(){var R=window.StudentRecords;[].forEach.call(document.querySelectorAll('.h10-simhost'),function(h){var n=0;
 [].forEach.call(h.querySelectorAll('[data-q]'),function(li){var d=false;try{d=!!(R&&R.latest(li.getAttribute('data-q')))}catch(e){}li.classList.toggle('done',d);if(d)n++});
 var c=h.querySelector('[data-sim-count]');if(c)c.textContent=String(n)})}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-sim-open]');if(!b||editing())return;e.preventDefault();e.stopPropagation();open(b.getAttribute('data-sim-open'))},true);
window.addEventListener('keydown',function(e){if(!cur)return;if(e.key==='Escape')close();e.stopImmediatePropagation()},true);
/* leaving the lab slide by any route (Back, Next, a jump, the Hub) also closes and unloads the lab */
document.addEventListener('wave-slide-change',function(){if(cur)close()});
setInterval(function(){if(!cur)return;var s=document.querySelector('section.slide:not([hidden])');if(!s||!s.querySelector('[data-sim="'+cur+'"]'))close()},800);
window.addEventListener('message',function(e){var k=null;for(var x in frames)if(frames[x].contentWindow===e.source)k=x;if(!k)return;
 var d=e.data;if(!d||typeof d!=='object')return;var ty=d.type||'';if(ty!=='answer'&&ty!=='lss-sim-answer'&&ty!=='lss-sim-predict')return;
 var id=d.taskId||d.task;if(!id)return;var a=d.answer!=null?d.answer:d.response;if(a==null||String(a).trim()==='')return;
 a=String(a).replace(/^[A-D]\.\s+/,'');var c=typeof d.correct==='boolean'?d.correct:null;
 try{if(window.StudentRecords)StudentRecords.answer(id,a,c,d.feedback||'')}catch(err){}refresh()});
document.addEventListener('wave-record-change',refresh);
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',refresh);else setTimeout(refresh,0);
window.t10Sim={open:open,close:close,unload:unload,frames:frames}})();
