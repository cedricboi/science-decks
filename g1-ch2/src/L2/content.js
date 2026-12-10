

/* ================= G1 Chapter 2 Lesson 2: How do we draw and read circuit diagrams? (runs after livekit.js and circ.js) ================= */

/* ---------- a real component photo on the left and four symbols A to D on the right ---------- */
function symFig(photo,syms,alt){var r=EPH[photo]||{},b='';
 b+='<rect x="0" y="0" width="760" height="330" rx="22" fill="'+LIGHT+'"/>';
 if(r.src)b+='<image href="'+r.src+'" x="16" y="16" width="330" height="298" preserveAspectRatio="xMidYMid meet"/>';
 [[380,16],[570,16],[380,170],[570,170]].forEach(function(q,i){var x=q[0],y=q[1];
  b+='<rect x="'+x+'" y="'+y+'" width="176" height="144" rx="14" fill="#fff" stroke="#C9CCDA" stroke-width="2"/>'+CK.lab(x+18,y+30,'ABCD'.charAt(i),{a:'start',b:800,s:24,c:'#15151B'});
  b+='<g transform="translate('+(x+88)+' '+(y+86)+') scale(1.75)">'+CK.sym(syms[i][0],0,0,'h',syms[i][1]||{})+'</g>'});
 return svg(330,alt,b)}

/* ---------- circuit diagrams for the series and parallel steps (textbook pp. 35 and 36) ---------- */
function seriesRL(o){o=o||{};var b='',T=70,B=230;
 b+=CK.w([[160,T],[350,T]])+CK.w([[410,T],[600,T],[600,B],[470,B]])+CK.w([[410,B],[350,B]])+CK.w([[290,B],[160,B],[160,T]]);
 b+=CK.sym('battery',380,T,'h')+CK.sym('lamp',440,B,'h',{lit:!o.gap});
 if(!o.gap)b+=CK.sym('res',320,B,'h');else b+=CK.lab(320,B+8,'resistor removed',{s:16,c:'#D9482B'});
 if(o.arrows&&!o.gap)b+=CK.arrow(160,150,'d')+CK.arrow(380,B,'r')+CK.arrow(600,150,'u')+CK.arrow(500,T,'l');
 return CK.svg(290,o.alt||'A fixed resistor and a lamp connected in series to two cells',b)}
function parallelRL(o){o=o||{};var b='',T=60,M=150,B=240;
 b+=CK.w([[160,T],[350,T]])+CK.w([[410,T],[600,T],[600,M]])+CK.w([[160,T],[160,M]]);
 b+=CK.w([[160,M],[160,B],[350,B]])+CK.w([[410,B],[600,B],[600,M]]);
 b+=CK.dot(160,M)+CK.dot(600,M)+CK.w([[160,M],[350,M]])+CK.w([[410,M],[600,M]]);
 b+=CK.sym('battery',380,T,'h')+CK.sym('lamp',380,B,'h',{lit:true});
 if(!o.gap)b+=CK.sym('res',380,M,'h');else b+='<rect x="345" y="'+(M-6)+'" width="70" height="12" fill="'+LIGHT+'"/>'+CK.lab(380,M-14,'resistor removed',{s:16,c:'#D9482B'});
 return CK.svg(290,o.alt||'A fixed resistor and a lamp connected in parallel to two cells',b)}

/* ---------- four candidate diagrams for "which diagram matches?" ---------- */
function box4(alt,draw){var b='';[[20,10,'A'],[390,10,'B'],[20,206,'C'],[390,206,'D']].forEach(function(q,i){
  b+='<rect x="'+q[0]+'" y="'+q[1]+'" width="350" height="186" rx="14" fill="#fff" stroke="#C9CCDA" stroke-width="2"/>'+CK.lab(q[0]+18,q[1]+30,q[2],{a:'start',b:800,s:24,c:'#15151B'})+draw[i](q[0],q[1])});
 return CK.svg(400,alt,b)}
function loopOf(x,y,top,bot){/* one loop: top symbols, bottom symbols, each a list of types, spread evenly */
 var l=x+50,r=x+320,t=y+52,bt=y+150,b=CK.w([[l,t],[r,t],[r,bt],[l,bt],[l,t]]);
 function row(list,yy){list.forEach(function(k,i){var cx=l+(r-l)*(i+1)/(list.length+1);b+='<rect x="'+(cx-31)+'" y="'+(yy-4)+'" width="62" height="8" fill="#fff"/>'+CK.sym(k,cx,yy,'h')})}
 row(top,t);row(bot,bt);return b}
function twoBranch(x,y,top,b1,b2){/* cells on top, two branches below */
 var l=x+60,r=x+310,t=y+46,m=y+106,bt=y+160,b=CK.w([[l,t],[r,t],[r,bt],[l,bt],[l,t]])+CK.w([[l,m],[r,m]])+CK.dot(l,m)+CK.dot(r,m);
 function at(k,yy){var cx=(l+r)/2;return '<rect x="'+(cx-31)+'" y="'+(yy-4)+'" width="62" height="8" fill="#fff"/>'+CK.sym(k,cx,yy,'h')}
 b+=at(top,t)+at(b1,m)+at(b2,bt);return b}

/* ---------- starter ---------- */
Staged({id:'st-start',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From Lesson 1',cue:'A voltmeter.',fig:function(){return ph('voltmeter',{alt:'A voltmeter with a dial marked in volts'})},
  intro:'<p class="stg-p">You learnt this in Lesson 1.</p>',
  type:'choice',task:'c2-st1',q:'Which instrument measures the voltage across a lamp?',
  opts:['Ammeter','Multimeter set to Ω','Voltmeter','Thermometer'],correct:'Voltmeter',
  good:'Yes. A voltmeter measures the voltage across a component, connected in parallel to it.',
  why:{'Ammeter':'An ammeter measures the current passing through the lamp, not the voltage across it.','Multimeter set to Ω':'The Ω setting measures resistance, with no power source connected.','Thermometer':'A thermometer measures temperature.'}},
 {stage:0,kick:'Your view',cue:'A real circuit board with many components.',fig:function(){return ph('lampbell',{alt:'A real circuit with electric cells, a lamp and meters connected by wires'})},
  type:'text',task:'c2-st2',q:'Suggest why engineers draw circuit diagrams instead of drawing pictures of the real components. [1]',placeholder:'Circuit diagrams …',minWords:6,
  model:'Circuit diagrams use circuit symbols to show how the components are connected in a simplified manner.'}
]});

/* ---------- 2.2a symbols: a real photo and four symbols each time ---------- */
var PAIRS=[
 ['cell','An electric cell.','An AA electric cell',[['lamp'],['battery'],['cell'],['res']],'Symbol C','The long line is the positive (+) terminal and the short line is the negative (−) terminal.',
  {'Symbol A':'Symbol A is a lamp.','Symbol B':'Symbol B is a battery, made from more than one electric cell. This photo shows one cell.','Symbol D':'Symbol D is a fixed resistor.'},'c2-sy1','Which symbol represents one electric cell?'],
 ['battery','A battery holder with two cells.','A battery holder with two cells in it',[['cell'],['battery'],['fuse'],['switch']],'Symbol B','A battery is made from more than one electric cell.',
  {'Symbol A':'Symbol A is one electric cell. A battery has more than one.','Symbol C':'Symbol C is a fuse.','Symbol D':'Symbol D is a switch.'},'c2-sy2','Which symbol represents a battery?'],
 ['knifeswitch','A switch.','A school switch on a wooden base',[['switch'],['lamp'],['vres'],['bell']],'Symbol A','A switch closes and opens the circuit it is connected to.',
  {'Symbol B':'Symbol B is a lamp.','Symbol C':'Symbol C is a variable resistor.','Symbol D':'Symbol D is a bell.'},'c2-sy3','Which symbol represents a switch?'],
 ['bell','An electric bell.','An electric bell with a gong and a hammer',[['lamp'],['A'],['fuse'],['bell']],'Symbol D','A bell produces sound when a current passes through it.',
  {'Symbol A':'Symbol A is a lamp, which produces light. The bell symbol looks like a dome.','Symbol B':'Symbol B is an ammeter.','Symbol C':'Symbol C is a fuse.'},'c2-sy4','Which symbol represents a bell?'],
 ['rheostat','A variable resistor.','A sliding variable resistor',[['res'],['fuse'],['vres'],['V']],'Symbol C','The arrow through the box shows that the resistance can be adjusted.',
  {'Symbol A':'Symbol A is a fixed resistor. Its resistance cannot be changed. Look for the arrow.','Symbol B':'Symbol B is a fuse. It has a line through the middle of the box.','Symbol D':'Symbol D is a voltmeter.'},'c2-sy5','Which symbol represents a variable resistor?'],
 ['fuse','A glass cartridge fuse.','A glass cartridge fuse',[['res'],['fuse'],['cell'],['switch']],'Symbol B','A fuse breaks the circuit when the current becomes too large.',
  {'Symbol A':'Symbol A is a fixed resistor. The fuse symbol has a line through the middle of the box.','Symbol C':'Symbol C is an electric cell.','Symbol D':'Symbol D is a switch.'},'c2-sy6','Which symbol represents a fuse?']];
Staged({id:'st-symbols',next:'c2-func',stages:['NAME IT','USE IT'],steps:PAIRS.map(function(q,i){return {stage:i<1?0:1,kick:i<1?'Name it':'Use it',cue:q[1],
  fig:function(){return symFig(q[0],q[3],q[2]+', and four circuit symbols A to D')},
  name:i===0?'<b>Circuit symbols</b> are used to represent different electrical components in circuit diagrams.':undefined,
  type:'choice',task:q[7],q:q[8],opts:['Symbol A','Symbol B','Symbol C','Symbol D'],correct:q[4],good:'Yes. '+q[5],why:q[6]}})});

/* ---------- 2.2a functions ---------- */
Staged({id:'st-func',next:'c2-draw',stages:['USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Use it',cue:'A multimeter drawn in a circuit diagram.',fig:function(){var b=CK.w([[160,70],[350,70]])+CK.w([[410,70],[600,70],[600,230],[470,230]])+CK.w([[410,230],[160,230],[160,70]]);
   b+=CK.sym('battery',380,70,'h')+CK.sym('lamp',440,230,'h',{lit:true})+CK.dot(400,230)+CK.dot(480,230)+CK.w([[400,230],[400,290],[410,290]])+CK.w([[470,290],[480,290],[480,230]])+CK.sym('V',440,290,'h');
   return CK.svg(330,'A circuit diagram with two cells and a lamp. A meter drawn as a circle with the letter V is connected across the lamp.',b)},
  name:'The circuit symbol for a <b>multimeter</b> depends on what it is measuring: A for current, V for voltage.',
  type:'choice',task:'c2-fu1',q:'In this circuit diagram, the multimeter is drawn as a circle with the letter V. What is the multimeter measuring?',
  opts:['The current passing through the lamp','The resistance of the lamp','The voltage across the lamp','The power of the lamp'],correct:'The voltage across the lamp',
  good:'Yes. A multimeter measuring voltage is drawn as a circle with V. It is connected in parallel to the lamp.',
  why:{'The current passing through the lamp':'A multimeter measuring current is drawn as a circle with A.','The resistance of the lamp':'Resistance is measured with no power source connected. This circuit has cells.','The power of the lamp':'A multimeter in this lesson measures current, voltage or resistance. What does V stand for?'}},
 {stage:0,kick:'Use it',cue:'A glass cartridge fuse.',fig:function(){return ph('fuse',{alt:'A glass cartridge fuse'})},
  type:'choice',task:'c2-fu2',q:'Which component breaks the circuit when the current becomes too large?',
  opts:['Switch','Fuse','Variable resistor','Bell'],correct:'Fuse',
  good:'Yes. A fuse breaks the circuit when the current becomes too large.',
  why:{'Switch':'A switch closes and opens the circuit when you move it. It does not react to the current.','Variable resistor':'A variable resistor provides a resistance that can be adjusted.','Bell':'A bell produces sound when a current passes through it.'}},
 {stage:0,kick:'Use it',cue:'A sliding variable resistor.',fig:function(){return ph('rheostat',{alt:'A sliding variable resistor'})},
  type:'choice',task:'c2-fu3',q:'Which component provides a resistance that can be adjusted?',
  opts:['Fixed resistor','Lamp','Ammeter','Variable resistor'],correct:'Variable resistor',
  good:'Yes. A variable resistor provides a resistance that can be adjusted.',
  why:{'Fixed resistor':'A fixed resistor provides a specific fixed resistance that cannot be changed.','Lamp':'A lamp produces light when a current passes through it.','Ammeter':'An ammeter measures electric current.'}},
 {stage:1,kick:'Explain it',cue:'The Apollo 12 crew.',fig:function(){return ph('apollo12crew',{alt:'The Apollo 12 crew'})},
  type:'text',task:'c2-fu4',q:'Alan Bean flipped one switch to bring back the readings on Apollo 12. State the function of a switch in a circuit. [1]',placeholder:'A switch …',minWords:5,
  model:'A switch closes and opens the circuit it is connected to.'}
]});

/* ---------- 2.2b reading circuit diagrams: the textbook's three circuits ---------- */
Staged({id:'st-draw',next:'c2-lab-lights',stages:['USE IT'],steps:[
 {stage:0,kick:'Circuit 1',cue:'Four circuit diagrams.',fig:function(){return box4('Four circuit diagrams A to D',[
   function(x,y){return loopOf(x,y,['battery'],['lamp','res'])},function(x,y){return twoBranch(x,y,'battery','lamp','lamp')},
   function(x,y){return loopOf(x,y,['battery'],['lamp','lamp'])},function(x,y){return loopOf(x,y,['cell'],['lamp','A'])}])},
  type:'choice',task:'c2-dr1',q:'A battery of two cells is connected to two lamps, one after the other, in a single loop. Which circuit diagram represents this circuit?',
  opts:['Diagram A','Diagram B','Diagram C','Diagram D'],correct:'Diagram C',
  good:'Yes. Diagram C shows a battery and two lamps in a single loop.',
  why:{'Diagram A':'Diagram A has a lamp and a fixed resistor.','Diagram B':'In diagram B the two lamps are on separate paths.','Diagram D':'Diagram D has one cell, a lamp and an ammeter.'}},
 {stage:0,kick:'Circuit 2',cue:'Four circuit diagrams.',fig:function(){return box4('Four circuit diagrams A to D',[
   function(x,y){return loopOf(x,y,['battery'],['res','V'])},function(x,y){return loopOf(x,y,['battery'],['res','A'])},
   function(x,y){return loopOf(x,y,['battery'],['vres','A'])},function(x,y){return twoBranch(x,y,'battery','res','A')}])},
  type:'choice',task:'c2-dr2',q:'A battery, a fixed resistor and an ammeter are connected in a single loop. Which circuit diagram represents this circuit?',
  opts:['Diagram A','Diagram B','Diagram C','Diagram D'],correct:'Diagram B',
  good:'Yes. Diagram B shows a battery, a fixed resistor and an ammeter in a single loop.',
  why:{'Diagram A':'Diagram A has a voltmeter, not an ammeter.','Diagram C':'Diagram C has a variable resistor. Look for the arrow.','Diagram D':'In diagram D the resistor and the ammeter are on separate paths.'}},
 {stage:0,kick:'Circuit 3',cue:'Four circuit diagrams.',fig:function(){return box4('Four circuit diagrams A to D',[
   function(x,y){return twoBranch(x,y,'battery','lamp','lamp')},function(x,y){return loopOf(x,y,['battery'],['lamp','lamp'])},
   function(x,y){return twoBranch(x,y,'cell','lamp','bell')},function(x,y){return twoBranch(x,y,'battery','lamp','res')}])},
  type:'choice',task:'c2-dr3',q:'A battery is connected to two lamps. Each lamp is on its own separate path. Which circuit diagram represents this circuit?',
  opts:['Diagram A','Diagram B','Diagram C','Diagram D'],correct:'Diagram A',
  good:'Yes. In diagram A each lamp is on its own separate path.',
  why:{'Diagram B':'In diagram B the two lamps are in a single loop.','Diagram C':'Diagram C has one cell, a lamp and a bell.','Diagram D':'Diagram D has a lamp and a fixed resistor.'}}
]});

/* ---------- 2.2c series and parallel ---------- */
Staged({id:'st-series',next:'c2-lab-lights2',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'A fixed resistor and a lamp in series.',fig:function(){return seriesRL({arrows:true})},
  name:'In a <b>series circuit</b>, the components are connected in a single path.',
  type:'choice',task:'c2-se1',q:'The fixed resistor in this series circuit is removed. Which statement describes what happens?',
  opts:['The lamp stays lit, because current has another path.','The lamp goes out, because the circuit is opened.','The lamp becomes brighter, because there is less resistance.','The lamp stays lit, because the cells still provide voltage.'],correct:'The lamp goes out, because the circuit is opened.',
  good:'Yes. If the resistor is removed, the circuit is opened. Current does not pass and the lamp does not light up.',
  why:{'The lamp stays lit, because current has another path.':'A series circuit has a single path only. Is there another path?','The lamp becomes brighter, because there is less resistance.':'No current passes in an open circuit. Can the lamp light up?','The lamp stays lit, because the cells still provide voltage.':'Voltage alone does not light the lamp. The circuit must be closed.'}},
 {stage:0,kick:'Name it',cue:'A fixed resistor and a lamp in parallel.',fig:function(){return parallelRL({})},
  name:'In a <b>parallel circuit</b>, the components form two or more paths.',
  type:'choice',task:'c2-se2',q:'How many paths can current pass through in this parallel circuit?',
  opts:['One','Two','Three','Four'],correct:'Two',
  good:'Yes. Current can pass through the resistor or through the lamp.',
  why:{'One':'A single path is a series circuit. Trace each branch.','Three':'Count the branches between the two dots.','Four':'Count the branches between the two dots.'}},
 {stage:2,kick:'Explain it',cue:'The resistor is removed from the parallel circuit.',fig:function(){return parallelRL({gap:true,alt:'The parallel circuit with the resistor removed. The lamp is still lit.'})},
  type:'text',task:'c2-se3',q:'The fixed resistor is removed from the parallel circuit. Explain why the lamp stays lit. [2]',placeholder:'The lamp is on …',minWords:10,
  model:'The lamp is on a separate path. The circuit still forms a closed loop with the lamp, so current can pass through the lamp.'}
]});

/* ---------- sorter: six circuit diagrams, two drawn to trick the eye ---------- */
function diagURL(body,h){return 'data:image/svg+xml;charset=utf-8,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 '+h+'"><rect width="370" height="'+h+'" rx="16" fill="#FBF6EA"/>'+body+'</svg>')}
(function(){var D={
  sd1:loopOf(0,0,['battery'],['lamp','lamp']),
  sd2:twoBranch(0,0,'battery','lamp','lamp'),
  sd3:(function(){/* two lamps on the left and right sides, facing each other, but on one single loop */var b=CK.w([[60,40],[310,40],[310,175],[60,175],[60,40]]);
    return b+'<rect x="150" y="36" width="70" height="8" fill="#FBF6EA"/>'+CK.sym('battery',185,40,'h')+'<rect x="56" y="77" width="8" height="62" fill="#FBF6EA"/>'+CK.sym('lamp',60,108,'v')+'<rect x="306" y="77" width="8" height="62" fill="#FBF6EA"/>'+CK.sym('lamp',310,108,'v')})(),
  sd4:(function(){/* two lamps one above the other, but each on its own path */var b=CK.w([[60,30],[310,30],[310,170],[60,170],[60,30]])+CK.w([[120,30],[120,170]])+CK.dot(120,30)+CK.dot(120,170);
    return b+'<rect x="56" y="70" width="8" height="62" fill="#FBF6EA"/>'+CK.sym('battery',60,100,'v')+'<rect x="116" y="70" width="8" height="62" fill="#FBF6EA"/>'+CK.sym('lamp',120,100,'v')+'<rect x="306" y="70" width="8" height="62" fill="#FBF6EA"/>'+CK.sym('lamp',310,100,'v')})(),
  sd5:loopOf(0,0,['battery'],['res','A']),
  sd6:twoBranch(0,0,'cell','res','bell')};
 Object.keys(D).forEach(function(k){EPH[k]={src:diagURL(D[k],200),w:370,h:200,credit:''}})})();
Sorter({id:'c2-sort-app',task:'c2-sort',ask:'Is this a series circuit or a parallel circuit?',groupLabel:'Kinds of circuit',next:'sx-c2-key3',countWord:'six',
 bins:[['Series','Series circuit','single path'],['Parallel','Parallel circuit','two or more paths']],
 cards:[['Circuit 1: a battery and two lamps','Series','There is a single path through both lamps.','sd1'],
  ['Circuit 2: a battery and two lamps','Parallel','Each lamp is on its own path, so there are two paths.','sd2'],
  ['Circuit 3: a battery and two lamps facing each other','Series','The lamps face each other, but they are on one single loop of wire.','sd3'],
  ['Circuit 4: a battery and two lamps one above the other','Parallel','The lamps look stacked, but each one is on its own path.','sd4'],
  ['Circuit 5: a battery, a resistor and an ammeter','Series','There is a single path through the resistor and the ammeter.','sd5'],
  ['Circuit 6: a cell, a resistor and a bell','Parallel','The resistor and the bell are on two separate paths.','sd6']],
 hint:function(c,f){return 'Not yet. Do not judge by how the lamps are drawn. Put your finger on the cells. How many paths can current take?'}});

/* ---------- exit ticket ---------- */
var EXSYM={};(function(){EXSYM.syms=diagURL('<g transform="translate(-10 0)">'+['cell','battery','res','fuse'].map(function(k,i){var x=60+i*90;return CK.lab(x,40,'ABCD'.charAt(i),{s:22,b:800,c:'#15151B'})+CK.sym(k,x,110,'h')}).join('')+'</g>',200);EPH.exsyms={src:EXSYM.syms,w:370,h:200,credit:'Symbols drawn for this lesson.'}})();
QuizPhotos({id:'c2-exit',photos:{
 'c2-x1':['exsyms','Four circuit symbols A to D.','Four circuit symbols labelled A to D'],
 'c2-x2':['torch','A torch.','A torch switched on'],
 'c2-x3':['fairylights','A string of small lights.','A string of small lights, lit up'],
 'c2-x4':['apollo12','Apollo 12 lifting off.','The Apollo 12 rocket lifting off']}});
