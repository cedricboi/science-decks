
(function(){var INST={"race": ["ex", "?part=race", "Spectrum Explorer"], "order": ["ex", "?part=order", "Spectrum Explorer"], "see": ["rb", "?part=see", "Ray Bench"], "cells": ["rb", "?part=cells", "Ray Bench"], "dispatch": ["sd", "", "Spectrum Dispatch"]};
var frames={},ov=null,cur=null;
function teacher(){var b=document.body,d=document.documentElement;return b.classList.contains('lb-presenter')||d.classList.contains('lb-presenter')}
function src(k){var it=INST[k],el=document.getElementById('t9-sim-'+it[0]);if(!el)return '<p>This lab is missing from the file.</p>';var b=atob(el.textContent.trim()),u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);
 var h=new TextDecoder('utf-8').decode(u),q=it[1];if(teacher())q+=(q?'&':'?')+'teacher=1';
 h=h.replace(/new URLSearchParams\(location\.search\)/g,'new URLSearchParams(window.__SIMQ||location.search)');h=h.replace('/[?&]teacher=1\\b/.test(location.search)','/[?&]teacher=1\\b/.test(window.__SIMQ||location.search)');
 var shim='<script>window.__SIMQ='+JSON.stringify(q)+';<\/script>';var m=h.match(/<head[^>]*>/i);return m?h.replace(m[0],m[0]+shim):shim+h}
function build(){ov=document.createElement('div');ov.className='h10-simov';ov.hidden=true;ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');
 ov.innerHTML='<div class="h10-simbar"><button type="button" class="h10-simback">← Back to the slides</button><b></b></div><div class="h10-simstage"></div>';
 document.body.appendChild(ov);ov.querySelector('.h10-simback').addEventListener('click',close)}
function unzoom(){if(!ov)return;var z=parseFloat(getComputedStyle(document.documentElement).zoom)||1;ov.style.zoom=z&&Math.abs(z-1)>.001?String(1/z):''}
addEventListener('resize',function(){if(cur)unzoom()});
function editing(){var d=document.documentElement,b=document.body;return d.classList.contains('sx-on')||b.classList.contains('sx-on')}
function open(k){if(!INST[k])return;if(!ov)build();cur=k;ov.querySelector('b').textContent=INST[k][2];var st=ov.querySelector('.h10-simstage');
 for(var x in frames)frames[x].hidden=x!==k;
 if(!frames[k]){var keys=Object.keys(frames);while(keys.length>=2){var old=keys.shift();try{frames[old].src='about:blank';frames[old].remove()}catch(e){}delete frames[old]}var f=document.createElement('iframe');f.name='sim-'+k;f.title=INST[k][2];f.setAttribute('allow','fullscreen; autoplay');f.setAttribute('allowfullscreen','');f.srcdoc=src(k);st.appendChild(f);frames[k]=f}
 unzoom();ov.hidden=false;document.body.classList.add('h10-simopen');setTimeout(function(){try{frames[k].focus()}catch(e){}},60)}
function close(){if(ov)ov.hidden=true;document.body.classList.remove('h10-simopen');cur=null;refresh();try{document.activeElement.blur()}catch(e){}}
function refresh(){var R=window.StudentRecords;[].forEach.call(document.querySelectorAll('.h10-simhost'),function(h){var n=0;
 [].forEach.call(h.querySelectorAll('[data-q]'),function(li){var d=false;try{d=!!(R&&R.latest(li.getAttribute('data-q')))}catch(e){}li.classList.toggle('done',d);if(d)n++});
 var c=h.querySelector('[data-sim-count]');if(c)c.textContent=String(n)})}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-sim-open]');if(!b||editing())return;e.preventDefault();e.stopPropagation();open(b.getAttribute('data-sim-open'))},true);
window.addEventListener('keydown',function(e){if(!cur)return;if(e.key==='Escape')close();e.stopImmediatePropagation()},true);
window.addEventListener('message',function(e){var k=null;for(var x in frames)if(frames[x].contentWindow===e.source)k=x;if(!k)return;
 var d=e.data;if(!d||typeof d!=='object')return;var ty=d.type||'';if(ty!=='answer'&&ty!=='lss-sim-answer'&&ty!=='lss-sim-predict')return;
 var id=d.taskId||d.task;if(!id)return;if(/-own$/.test(id)&&(d.part==='race'||d.part==='order'||d.part==='see'||d.part==='cells'))id=id+'-'+d.part;var a=d.answer!=null?d.answer:d.response;if(a==null||String(a).trim()==='')return;
 a=String(a).replace(/^[A-D]\.\s+/,'');var c=typeof d.correct==='boolean'?d.correct:null;
 try{if(window.StudentRecords)StudentRecords.answer(id,a,c,d.feedback||'')}catch(err){}refresh()});
document.addEventListener('wave-record-change',refresh);
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',refresh);else setTimeout(refresh,0);
window.t9Sim={open:open,close:close}})();
