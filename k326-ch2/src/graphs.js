/* ---------- K326 Chapter 2 figures, drawn from real values (figure-accuracy skill, 11 Dec 2026).
   GR.graph(o) draws a distance-time or speed-time graph on a light card, 760 wide, one scale per axis.
     o.h height; o.x / o.y: {max, step, title}; o.lines: [{pts:[[x,y],...], c, dash, w}]; o.shade: [{pts:[[x,y],...], c}]
     o.marks: [{x, y, t, dx, dy, a}] text placed at data coordinates; o.dots: [[x,y],...]; o.vlines: [x,...] dashed guides.
   GR.track(o) draws a straight road with positions and arrows for journeys: o.min, o.max (km or m), o.unit,
     o.places: [{x, t}], o.legs: [{from, to, t, row}], o.h. Every position is placed from its value.
   Words inside the drawings are 22 px or larger in the 760-wide box, so they stay at least 14 px on a 1024 x 768 screen. ---------- */
var GR=(function(){
 var S='#15151B',G='#8A90A8',FONT='Nunito Sans, Segoe UI, sans-serif';
 function t(x,y,s,o){o=o||{};return '<text x="'+x+'" y="'+y+'" text-anchor="'+(o.a||'middle')+'" font-family="'+FONT+'" font-weight="'+(o.b||700)+'" font-size="'+(o.s||22)+'" fill="'+(o.c||S)+'">'+s+'</text>'}
 function graph(o){
  var H=o.h||420,L=104,R=730,T=34,B=H-78,xs=(R-L)/o.x.max,ys=(B-T)/o.y.max,b='';
  function X(v){return L+v*xs}function Y(v){return B-v*ys}
  b+='<rect x="0" y="0" width="760" height="'+H+'" rx="22" fill="'+LIGHT+'"/>';
  for(var v=0;v<=o.x.max+1e-9;v+=o.x.step){b+='<line x1="'+X(v)+'" y1="'+T+'" x2="'+X(v)+'" y2="'+B+'" stroke="#E2DDCF" stroke-width="1.5"/>'+t(X(v),B+30,fmtn(v))}
  for(var w=0;w<=o.y.max+1e-9;w+=o.y.step){b+='<line x1="'+L+'" y1="'+Y(w)+'" x2="'+R+'" y2="'+Y(w)+'" stroke="#E2DDCF" stroke-width="1.5"/>'+t(L-12,Y(w)+8,fmtn(w),{a:'end'})}
  (o.shade||[]).forEach(function(s){b+='<path d="M'+s.pts.map(function(p){return X(p[0])+' '+Y(p[1])}).join('L')+'Z" fill="'+(s.c||'rgba(124,134,255,.28)')+'"/>'});
  (o.vlines||[]).forEach(function(v){b+='<line x1="'+X(v)+'" y1="'+T+'" x2="'+X(v)+'" y2="'+B+'" stroke="'+G+'" stroke-width="2" stroke-dasharray="7 6"/>'});
  b+='<path d="M'+L+' '+(T-14)+'L'+L+' '+B+'L'+(R+14)+' '+B+'" stroke="'+S+'" stroke-width="3" fill="none"/>';
  (o.lines||[]).forEach(function(l){var d=l.curve?curve(l.pts.map(function(p){return [X(p[0]),Y(p[1])]})):'M'+l.pts.map(function(p){return X(p[0])+' '+Y(p[1])}).join('L');
   b+='<path d="'+d+'" stroke="'+(l.c||'#3A44C8')+'" stroke-width="'+(l.w||5)+'" fill="none" stroke-linejoin="round" stroke-linecap="round"'+(l.dash?' stroke-dasharray="12 9"':'')+'/>'});
  (o.dots||[]).forEach(function(p){b+='<circle cx="'+X(p[0])+'" cy="'+Y(p[1])+'" r="7" fill="#3A44C8" stroke="#fff" stroke-width="2"/>'});
  (o.marks||[]).forEach(function(m){b+=t(X(m.x)+(m.dx||0),Y(m.y)+(m.dy||0),m.t,{a:m.a||'middle',b:800,s:m.s||22,c:m.c||S})});
  b+=t((L+R)/2,H-14,o.x.title,{b:800,s:23});
  b+='<g transform="translate(30 '+((T+B)/2)+') rotate(-90)">'+t(0,0,o.y.title,{b:800,s:23})+'</g>';
  return svg(H,o.alt||'A graph',b)}
 function curve(P){var d='M'+P[0][0]+' '+P[0][1];for(var i=1;i<P.length;i++){var p0=P[i-2]||P[i-1],p1=P[i-1],p2=P[i],p3=P[i+1]||p2;
   d+='C'+(p1[0]+(p2[0]-p0[0])/6)+' '+(p1[1]+(p2[1]-p0[1])/6)+','+(p2[0]-(p3[0]-p1[0])/6)+' '+(p2[1]-(p3[1]-p1[1])/6)+','+p2[0]+' '+p2[1]}return d}
 function fmtn(v){var r=Math.round(v*1000)/1000;return String(r)}
 function track(o){
  var H=o.h||300,L=70,R=690,sc=(R-L)/(o.max-o.min),Y0=H-90,b='';
  function X(v){return L+(v-o.min)*sc}
  b+='<rect x="0" y="0" width="760" height="'+H+'" rx="22" fill="'+LIGHT+'"/>';
  b+='<rect x="'+(L-20)+'" y="'+(Y0-16)+'" width="'+(R-L+40)+'" height="32" rx="16" fill="#D9D4C6"/>';
  (o.places||[]).forEach(function(p){b+='<circle cx="'+X(p.x)+'" cy="'+Y0+'" r="11" fill="#12163A"/>'+t(X(p.x),Y0+52,p.t,{b:800})});
  (o.ticks||[]).forEach(function(v){b+=t(X(v),Y0+52,String(v).replace('-','−')+(o.unit?' '+o.unit:''),{s:20,c:'#4A4F66'})});
  (o.legs||[]).forEach(function(g){var y=Y0-46-(g.row||0)*58,x1=X(g.from),x2=X(g.to),dir=x2>x1?1:-1;
   b+='<path d="M'+x1+' '+y+'L'+(x2-dir*16)+' '+y+'" stroke="'+(g.c||'#3A44C8')+'" stroke-width="6" stroke-linecap="round"/>';
   b+='<path d="M'+x2+' '+y+'L'+(x2-dir*22)+' '+(y-13)+'L'+(x2-dir*22)+' '+(y+13)+'Z" fill="'+(g.c||'#3A44C8')+'"/>';
   if(g.t)b+=t((x1+x2)/2,y-16,g.t,{b:800})});
  (o.arrows||[]).forEach(function(g){b+=t(g.x?X(g.x):380,g.y,g.t,{b:800,c:g.c||S,s:g.s||22})});
  return svg(H,o.alt||'A straight road with places marked on it',b)}
 function table(cap,head,rows){return '<div class="gc-calcfig gr-tab"><table class="gc-read"><caption>'+cap+'</caption><thead><tr>'+head.map(function(h){return '<th>'+h+'</th>'}).join('')+'</tr></thead><tbody>'+rows.map(function(r){return '<tr>'+r.map(function(c){return '<td>'+c+'</td>'}).join('')+'</tr>'}).join('')+'</tbody></table></div>'}
 return {graph:graph,track:track,text:t,table:table}})();
