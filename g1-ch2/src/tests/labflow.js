// Lab flow for the G1 Chapter 2 decks (11 Dec 2026): open a simulation from its lab slide, check that the right scene loaded,
// send every task id the way the simulation sends it, press Back, and check that the simulation got {type:'pause'},
// that its frame is gone, that every dot is green and the count is right. Then open it again (fresh frame) and leave with Escape.
// Used by play.js and studio.js.
const SCENE={mbcur:/current passing through the lamp/i,mbvolt:/voltage across the lamp/i,mbres:/resistance of X, Y and Z/i,wf:/Wire the Tan family/i,tpcur:/how the current changes from one point/i,tpvolt:/how the voltage is shared/i,tpres:/effective resistance changes/i,locircuits:/Level 1: Symbol Match/i,lopaths:/Level 4: One Path or Two/i,pmratings:/voltage rating and the power rating on each label/i,pmbench:/work out its power with P = IV/i};
module.exports=async function(p,sid,tap,log){
 const key=await p.evaluate(id=>{const b=document.querySelector('#'+id+' .h10-simgo');return b?b.getAttribute('data-sim-open'):''},sid);
 if(!key){log(false,sid+' has no Open button');return}
 const ids=await p.evaluate(id=>[...document.querySelectorAll('#'+id+' .h10-simq [data-q]')].map(x=>x.getAttribute('data-q')),sid);
 await p.evaluate(()=>{window.__gotPause=0;if(!window.__pl){window.__pl=1;addEventListener('message',e=>{if(e.data&&e.data.type==='__paused')window.__gotPause++})}});
 await tap(p.locator('#'+sid+' .h10-simgo'));await p.waitForTimeout(3500);
 const fr=p.frames().find(f=>f.name()==='sim-'+key);
 if(!fr){log(false,sid+' '+key+' frame did not open');return}
 const info=await fr.evaluate(()=>({q:window.__SIMQ,txt:document.body.innerText.slice(0,4000),w:innerWidth,h:innerHeight})).catch(e=>({err:String(e)}));
 const ov=await p.evaluate(()=>{const o=document.querySelector('.h10-simov');return o&&!o.hidden});
 log(!info.err&&ov&&SCENE[key].test(info.txt||''),sid+' '+key+' opens full screen ('+info.w+'x'+info.h+'), '+(info.q||'no query')+', scene text '+(SCENE[key].test(info.txt||'')?'right':'WRONG'));
 await fr.evaluate(()=>addEventListener('message',e=>{if(e.data&&e.data.type==='pause')parent.postMessage({type:'__paused'},'*')}));
 for(const id of ids)await fr.evaluate(id=>parent.postMessage({type:'answer',taskId:id,answer:'Test answer for '+id,correct:true,feedback:'test'},'*'),id);
 await p.waitForTimeout(400);
 await tap(p.locator('.h10-simback'));await p.waitForTimeout(800);
 const st=await p.evaluate(([id,ids])=>{const o=document.querySelector('.h10-simov');const n=document.querySelectorAll('#'+id+' .h10-simq li.done').length;
   return {hidden:!o||o.hidden,frames:document.querySelectorAll('.h10-simstage iframe').length,done:n,count:(document.querySelector('#'+id+' [data-sim-count]')||{}).textContent,
     rec:ids.filter(i=>window.StudentRecords&&StudentRecords.latest(i)).length,paused:window.__gotPause}},[sid,ids]);
 log(st.hidden&&st.frames===0&&st.paused>=1&&st.done===ids.length&&st.count===String(ids.length)&&st.rec===ids.length,
   sid+' Back: overlay closed '+st.hidden+', pause sent '+st.paused+', frames left '+st.frames+', dots '+st.done+' of '+ids.length+', count '+st.count+', Hub records '+st.rec);
 await tap(p.locator('#'+sid+' .h10-simshot'));await p.waitForTimeout(2500);
 const again=p.frames().filter(f=>f.name()==='sim-'+key).length;const t2=again?await p.frames().find(f=>f.name()==='sim-'+key).evaluate(()=>document.body.innerText.length):0;
 await p.evaluate(()=>{window.focus();document.querySelector('.h10-simback').focus()});await p.keyboard.press('Escape');await p.waitForTimeout(300);
 const esc=await p.evaluate(()=>document.querySelector('.h10-simov').hidden);if(!esc){log(false,sid+' Escape did not close the lab');await tap(p.locator('.h10-simback'))}await p.waitForTimeout(800);
 const st2=await p.evaluate(()=>({hidden:document.querySelector('.h10-simov').hidden,frames:document.querySelectorAll('.h10-simstage iframe').length}));
 log(again===1&&t2>100&&st2.hidden&&st2.frames===0,sid+' reopened fresh ('+again+' frame, '+t2+' characters), Escape closed it, frames left '+st2.frames);
 return ids.length};
