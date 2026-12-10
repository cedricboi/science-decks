/* ---------- circuit diagrams for Chapter 2 (drawn here: symbols as in the K123 textbook table, pages 31 and 32) ----------
   Each symbol is 60 px long along its wire, centred on (x, y). dir 'h' runs left to right, 'v' top to bottom.
   CK.sym(type,x,y,dir,o) returns SVG. Types: cell, battery, switch (o.closed), lamp (o.lit), res, vres, A, V, fuse, bell, M (multimeter, o.l letter).
   CK.w(points) draws a wire. CK.dot(x,y) a joint. CK.lab(x,y,text,o) a label. CK.arrow(x,y,dir) a current arrow ('r','l','u','d').
   CK.svg(h,alt,body) wraps a figure, 760 wide, in the engine's svg(). */
var CK=(function(){
 var S='#15151B',SW=3;
 function L(a,b,c,d,w){return '<path d="M'+a+' '+b+'L'+c+' '+d+'" stroke="'+S+'" stroke-width="'+(w||SW)+'" stroke-linecap="round" fill="none"/>'}
 function body(t,o){o=o||{};var g='';
  switch(t){
   case 'wire':g=L(-30,0,30,0);break;
   case 'cell':g=L(-30,0,-5,0)+L(5,0,30,0)+L(-5,-18,-5,18)+L(5,-9,5,9,6);break;
   case 'battery':g=L(-30,0,-14,0)+L(14,0,30,0)+L(-14,-18,-14,18)+L(-6,-9,-6,9,6)+L(6,-18,6,18)+L(14,-9,14,9,6)+L(-6,0,6,0,2);
    g=L(-30,0,-15,0)+L(15,0,30,0)+L(-15,-18,-15,18)+L(-8,-9,-8,9,5)+L(8,-18,8,18)+L(15,-9,15,9,5)+'<path d="M-8 0H8" stroke="'+S+'" stroke-width="2" stroke-dasharray="3 3"/>';break;
   case 'switch':g=L(-30,0,-17,0)+L(17,0,30,0)+'<circle cx="-14" cy="0" r="3.4" fill="#fff" stroke="'+S+'" stroke-width="2.4"/><circle cx="14" cy="0" r="3.4" fill="#fff" stroke="'+S+'" stroke-width="2.4"/>'+(o.closed?L(-11,0,11,0):L(-11,-1,12,-16));break;
   case 'lamp':g=L(-30,0,-14,0)+L(14,0,30,0)+'<circle cx="0" cy="0" r="14" fill="'+(o.lit?'#FFE27A':'#fff')+'" stroke="'+S+'" stroke-width="'+SW+'"/>'+L(-9.9,-9.9,9.9,9.9,2.6)+L(-9.9,9.9,9.9,-9.9,2.6);
    if(o.lit)g='<circle cx="0" cy="0" r="24" fill="#FFD84A" opacity=".35"/>'+g;break;
   case 'res':g=L(-30,0,-16,0)+L(16,0,30,0)+'<rect x="-16" y="-8" width="32" height="16" fill="#fff" stroke="'+S+'" stroke-width="'+SW+'"/>';break;
   case 'vres':g=L(-30,0,-16,0)+L(16,0,30,0)+'<rect x="-16" y="-8" width="32" height="16" fill="#fff" stroke="'+S+'" stroke-width="'+SW+'"/>'+L(-14,14,13,-13,2.4)+'<path d="M16 -16 L5 -13 L13 -5Z" fill="'+S+'"/>';break;
   case 'A':case 'V':case 'M':g=L(-30,0,-15,0)+L(15,0,30,0)+'<circle cx="0" cy="0" r="15" fill="#fff" stroke="'+S+'" stroke-width="'+SW+'"/><text x="0" y="7.5" text-anchor="middle" font-family="Nunito Sans,Segoe UI,sans-serif" font-weight="800" font-size="20" fill="'+S+'">'+(t==='M'?(o.l||'A'):t)+'</text>';break;
   case 'fuse':g=L(-30,0,-16,0)+L(16,0,30,0)+'<rect x="-16" y="-7" width="32" height="14" fill="#fff" stroke="'+S+'" stroke-width="'+SW+'"/>'+L(-16,0,16,0,2.2);break;
   case 'bell':g=L(-30,0,-9,0)+L(9,0,30,0)+L(-9,0,-9,-10)+L(9,0,9,-10)+L(-17,-10,17,-10)+'<path d="M-15 -10 A15 15 0 0 1 15 -10" fill="'+(o.ring?'#FFE27A':'#fff')+'" stroke="'+S+'" stroke-width="'+SW+'"/>';break;
  }
  return g}
 function sym(t,x,y,dir,o){return '<g transform="translate('+x+' '+y+')'+(dir==='v'?' rotate(90)':'')+'">'+body(t,o)+'</g>'}
 function w(p){return '<path d="M'+p.map(function(q){return q[0]+' '+q[1]}).join('L')+'" stroke="'+S+'" stroke-width="'+SW+'" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'}
 function dot(x,y){return '<circle cx="'+x+'" cy="'+y+'" r="5" fill="'+S+'"/>'}
 function lab(x,y,t,o){o=o||{};return '<text x="'+x+'" y="'+y+'" text-anchor="'+(o.a||'middle')+'" font-family="Nunito Sans,Segoe UI,sans-serif" font-weight="'+(o.b||700)+'" font-size="'+(o.s||20)+'" fill="'+(o.c||'#3E4675')+'">'+t+'</text>'}
 function arrow(x,y,d,c){c=c||'#D9482B';var r={r:0,d:90,l:180,u:270}[d]||0;return '<g transform="translate('+x+' '+y+') rotate('+r+')"><path d="M-9 -8L5 0L-9 8Z" fill="'+c+'"/></g>'}
 function plus(x,y){return lab(x,y,'+',{s:22,b:800,c:'#15151B'})}
 function minus(x,y){return lab(x,y,'−',{s:22,b:800,c:'#15151B'})}
 function wrap(H,alt,b){return svg(H,alt,'<rect x="0" y="0" width="760" height="'+H+'" rx="22" fill="'+LIGHT+'"/>'+b)}
 return {sym:sym,w:w,dot:dot,lab:lab,arrow:arrow,plus:plus,minus:minus,svg:wrap}})();
