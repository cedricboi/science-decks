

/* ================= G1 Chapter 2 Lesson 3: How do current and voltage differ in series and parallel circuits? ================= */

/* ---------- the textbook's figures (pp. 37 to 40), redrawn. r = readings to show: {A1:'0.10 A', ...}; a value left out shows nothing ---------- */
function rd(x,y,t,a){return t?CK.lab(x,y,t,{s:19,b:800,c:'#D9482B',a:a||'middle'}):''}
function series3A(r){var b='',T=60,B=240,L=150,R=610;
 b+=CK.w([[L,T],[350,T]])+CK.w([[410,T],[R,T],[R,120]])+CK.w([[R,180],[R,B],[540,B]])+CK.w([[480,B],[410,B]])+CK.w([[350,B],[280,B]])+CK.w([[220,B],[L,B],[L,180]])+CK.w([[L,120],[L,T]]);
 b+=CK.sym('battery',380,T,'h')+CK.sym('A',L,150,'v')+CK.sym('lamp',250,B,'h',{lit:true})+CK.sym('A',380,B,'h')+CK.sym('lamp',510,B,'h',{lit:true})+CK.sym('A',R,150,'v');
 b+=CK.lab(L+30,135,'A₁',{a:'start',s:18})+CK.lab(380,B+40,'A₂',{s:18})+CK.lab(R-30,135,'A₃',{a:'end',s:18});
 b+=rd(L+30,165,r.A1,'start')+rd(380,B+62,r.A2)+rd(R-30,165,r.A3,'end');
 return CK.svg(320,'Two lamps in series with a battery and three ammeters A1, A2 and A3',b)}
function parallel3A(r){var b='',T=50,M=170,B=270,L=150,J=240,R=610;
 b+=CK.w([[L,T],[350,T]])+CK.w([[410,T],[R,T],[R,M],[R,B]])+CK.w([[L,T],[L,80]])+CK.w([[L,140],[L,M],[J,M]])+CK.w([[J,M],[J,B]]);
 b+=CK.dot(J,M)+CK.dot(R,M)+CK.dot(J,B)+CK.dot(R,B);
 b+=CK.w([[J,M],[310,M]])+CK.w([[370,M],[420,M]])+CK.w([[480,M],[R,M]])+CK.w([[J,B],[310,B]])+CK.w([[370,B],[420,B]])+CK.w([[480,B],[R,B]]);
 b+=CK.sym('battery',380,T,'h')+CK.sym('A',L,110,'v')+CK.sym('A',340,M,'h')+CK.sym('lamp',450,M,'h',{lit:true})+CK.sym('A',340,B,'h')+CK.sym('lamp',450,B,'h',{lit:true});
 b+=CK.lab(L-26,118,'A₁',{a:'end',s:18})+CK.lab(340,M-26,'A₂',{s:18})+CK.lab(340,B+40,'A₃',{s:18});
 b+=rd(L-26,142,r.A1,'end')+rd(410,M-26,r.A2,'start')+rd(410,B+40,r.A3,'start');
 return CK.svg(320,'Two lamps in parallel with a battery. Ammeter A1 is next to the battery, and ammeters A2 and A3 are in the two branches.',b)}
function seriesV(r){var b='',T=50,B=230,L=150,R=610;
 b+=CK.w([[L,T],[350,T]])+CK.w([[410,T],[R,T],[R,B],[480,B]])+CK.w([[420,B],[340,B]])+CK.w([[280,B],[L,B],[L,T]]);
 b+=CK.sym('battery',380,T,'h')+CK.sym('lamp',310,B,'h',{lit:true})+CK.sym('lamp',450,B,'h',{lit:true});
 b+=CK.dot(250,B)+CK.dot(510,B)+CK.w([[250,B],[250,140],[350,140]])+CK.w([[410,140],[510,140],[510,B]])+CK.sym('V',380,140,'h');
 b+=CK.dot(270,B)+CK.dot(350,B)+CK.dot(410,B)+CK.dot(490,B);
 b+=CK.w([[270,B],[270,290],[280,290]])+CK.w([[340,290],[350,290],[350,B]])+CK.sym('V',310,290,'h');
 b+=CK.w([[410,B],[410,290],[420,290]])+CK.w([[480,290],[490,290],[490,B]])+CK.sym('V',450,290,'h');
 b+=CK.lab(380,118,'V₁',{s:18})+CK.lab(230,296,'V₂',{s:18})+CK.lab(530,296,'V₃',{s:18});
 b+=rd(440,120,r.V1,'start')+rd(310,334,r.V2)+rd(450,334,r.V3);
 return CK.svg(350,'Two lamps in series with a battery. Voltmeter V1 is across both lamps, V2 across the first lamp and V3 across the second lamp.',b)}
function parallelV(r){var b='',T=50,M=170,B=270,L=180,R=580;
 b+=CK.w([[L,T],[350,T]])+CK.w([[410,T],[R,T],[R,B]])+CK.w([[L,T],[L,B]])+CK.dot(L,M)+CK.dot(R,M)+CK.dot(L,B)+CK.dot(R,B);
 b+=CK.w([[L,M],[350,M]])+CK.w([[410,M],[R,M]])+CK.w([[L,B],[350,B]])+CK.w([[410,B],[R,B]]);
 b+=CK.sym('battery',380,T,'h')+CK.sym('lamp',380,M,'h',{lit:true})+CK.sym('lamp',380,B,'h',{lit:true});
 [M,B].forEach(function(y,i){b+=CK.dot(320,y)+CK.dot(440,y)+CK.w([[320,y],[320,y+40],[350,y+40]])+CK.w([[410,y+40],[440,y+40],[440,y]])+CK.sym('V',380,y+40,'h')+CK.lab(470,y+46,i?'V₃':'V₂',{a:'start',s:18})+rd(510,y+46,r[i?'V3':'V2'],'start')});
 b+=CK.lab(470,T+6,'',{});
 return CK.svg(340,'Two lamps in parallel with a battery. Voltmeter V2 is across the first lamp and V3 across the second lamp.',b)}

/* ---------- starter ---------- */
Staged({id:'st-start',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From Lesson 1',cue:'An ammeter.',fig:function(){return ph('ammeter',{alt:'An ammeter with a dial marked in amperes'})},
  intro:'<p class="stg-p">You learnt this in Lesson 1.</p>',
  type:'choice',task:'c3-st1',q:'Which statement describes how an ammeter is connected to measure the current passing through a lamp?',
  opts:['In parallel to the lamp','In series to the lamp','Across the cells','Across the switch'],correct:'In series to the lamp',
  good:'Yes. The ammeter must be connected in series to the lamp.',
  why:{'In parallel to the lamp':'A voltmeter is connected in parallel. An ammeter is connected in series.','Across the cells':'An ammeter across the cells does not measure the current through the lamp.','Across the switch':'An ammeter across the switch does not measure the current through the lamp.'}},
 {stage:0,kick:'Your view',cue:'Two lamps lit in one circuit.',fig:function(){return ph('twolamps',{alt:'Two small lamps lit in a simple circuit'})},
  type:'text',task:'c3-st2',q:'Two identical lamps are connected in series to a battery. A student says the lamp nearer the positive terminal is brighter, because it gets the current first. Explain whether you agree. [2]',placeholder:'I agree / I do not agree, because …',minWords:10,
  model:'I do not agree. There is only one path, so the current is the same at every point of a series circuit and both lamps are equally bright.'}
]});

/* ---------- 2.3a current ---------- */
Staged({id:'st-cur',next:'c3-lab-cur',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'Three ammeters in a series circuit.',fig:function(){return series3A({A1:'0.10 A',A2:'0.10 A'})},
  name:'There is only one path for current to pass through in a <b>series circuit</b>.',
  type:'num',task:'c3-cu1',unit:'A',q:'Ammeters A₁ and A₂ both read 0.10 A. State the reading on ammeter A₃, in amperes (A). [1]',correct:0.1,
  good:'Yes. There is only one path, so the current is the same at every point of a series circuit. A₁ = A₂ = A₃.',
  wrong:function(x){return x<0.1?'The lamps do not use up current. Is current used up along the single path?':x>0.1?'The current does not build up along the path. There is only one path.':'Hint: Is the current the same at every point of a series circuit?'}},
 {stage:0,kick:'Name it',cue:'Three ammeters in a parallel circuit.',fig:function(){return parallel3A({})},
  name:'There is more than one path for current to pass through in a <b>parallel circuit</b>.',
  type:'choice',task:'c3-cu2',q:'Which statement about the readings on ammeters A₁, A₂ and A₃ is correct?',
  opts:['A₁ = A₂ = A₃','A₁ = A₂ − A₃','A₁ = A₂ + A₃','A₂ = A₁ + A₃'],correct:'A₁ = A₂ + A₃',
  good:'Yes. The current through the power source is the sum of the currents in the separate branches of a parallel circuit.',
  why:{'A₁ = A₂ = A₃':'This is true for a series circuit. Here the current splits into two branches.','A₁ = A₂ − A₃':'The branch currents are added, not subtracted.','A₂ = A₁ + A₃':'A₁ measures the current through the power source. It carries the current of both branches.'}},
 {stage:2,kick:'Explain it',cue:'The series circuit again.',fig:function(){return series3A({A1:'0.10 A',A2:'0.10 A',A3:'0.10 A'})},
  type:'text',task:'c3-cu3',q:'Explain why the three ammeters in a series circuit show the same reading. [1]',placeholder:'There is only one path …',minWords:8,
  model:'There is only one path for current to pass through in a series circuit. Hence, current is the same at every point of a series circuit.'}
]});

/* ---------- guided calculation 1, fully guided: current through the power source ---------- */
var figC1=CalcFig({caption:'Two lamps in parallel',head:['Ammeter','Reading'],rows:[['A₂ (lamp 1)','0.35 A'],['A₃ (lamp 2)','0.15 A']]});
Staged({id:'st-calc1',next:'c3-comic-eat',stages:['RULE','VALUES','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Rule',cue:'The readings, and a calculator.',fig:figC1,intro:'<p class="stg-p">Hint: The current through the power source is the sum of the currents in the separate branches.</p>',
  type:'choice',task:'c3-c1a',q:'Which rule gives the current through the power source, A₁?',opts:['A₁ = A₂ − A₃','A₁ = A₂ × A₃','A₁ = A₂ + A₃','A₁ = A₂ = A₃'],correct:'A₁ = A₂ + A₃',
  good:'Yes. A₁ = A₂ + A₃.',why:{'A₁ = A₂ − A₃':'The branch currents are added.','A₁ = A₂ × A₃':'The branch currents are added, not multiplied.','A₁ = A₂ = A₃':'That is a series circuit.'}},
 {stage:1,kick:'Values',cue:'Branch 1 is in the table.',fig:figC1,
  type:'num',task:'c3-c1b',unit:'A',q:'State the current in the branch with lamp 1, in amperes (A).',correct:0.35,
  good:'Yes. A₂ reads 0.35 A.',wrong:function(x){return Math.abs(x-0.15)<1e-6?'That is the branch with lamp 2. Read the first row.':'Read the first row of the table.'}},
 {stage:1,kick:'Values',cue:'Branch 2 is in the table.',fig:figC1,
  type:'num',task:'c3-c1c',unit:'A',q:'State the current in the branch with lamp 2, in amperes (A).',correct:0.15,
  good:'Yes. A₃ reads 0.15 A.',wrong:function(x){return Math.abs(x-0.35)<1e-6?'That is the branch with lamp 1. Read the second row.':'Read the second row of the table.'}},
 {stage:2,kick:'Calculate',cue:'Key in the numbers on the calculator.',fig:figC1,intro:'<p class="stg-p">A₁ = A₂ + A₃ = 0.35 + 0.15</p>',
  type:'num',task:'c3-c1d',unit:'A',q:'Calculate the current through the power source, in amperes (A). [1]',correct:0.5,
  good:'Yes. 0.35 + 0.15 = 0.50 A.',wrong:function(x){return Math.abs(x-0.2)<1e-6?'You subtracted. Add the two branch currents.':Math.abs(x-0.35)<1e-6||Math.abs(x-0.15)<1e-6?'That is one branch only. Add both branches.':'Key in 0.35, then +, then 0.15, then =.'}},
 {stage:3,kick:'Your turn',cue:'New branch currents.',fig:CalcFig({caption:'Two lamps in parallel',head:['Ammeter','Reading'],rows:[['A₂ (lamp 1)','0.30 A'],['A₃ (lamp 2)','0.18 A']]}),
  type:'num',task:'c3-c1e',unit:'A',q:'The branch currents are 0.30 A and 0.18 A. Calculate the current through the power source, in amperes (A). [1]',correct:0.48,
  good:'Yes. 0.30 + 0.18 = 0.48 A.',wrong:function(x){return Math.abs(x-0.12)<1e-6?'You subtracted. Add the two branch currents.':'Add the two branch currents.'}}
]});

/* ---------- 2.3b voltage ---------- */
Staged({id:'st-volt',next:'c3-lab-volt',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'Three voltmeters in a series circuit.',fig:function(){return seriesV({V1:'3.0 V',V2:'1.5 V'})},
  name:'In a series circuit, the voltage across the power source is equal to the sum of the voltages across all the other components.',
  type:'num',task:'c3-vo1',unit:'V',q:'V₁ reads 3.0 V and V₂ reads 1.5 V. State the reading on V₃, in volts (V). [1]',correct:1.5,
  good:'Yes. V₁ = V₂ + V₃, so V₃ = 3.0 − 1.5 = 1.5 V.',
  wrong:function(x){return Math.abs(x-3)<1e-6?'Each lamp does not get the full 3.0 V in a series circuit. The voltages add up to 3.0 V.':Math.abs(x-4.5)<1e-6?'You added. V₂ and V₃ together make V₁.':'Hint: V₁ = V₂ + V₃.'}},
 {stage:1,kick:'Use it',cue:'Two voltmeters in a parallel circuit.',fig:function(){return parallelV({})},
  name:'Each branch of a <b>parallel circuit</b> is connected across the battery.',
  type:'choice',task:'c3-vo2',q:'The battery voltage is 3.0 V. Which statement about the voltage across each branch is correct?',
  opts:['Each branch has 1.5 V.','The first branch has 3.0 V and the second has 0 V.','Each branch has 6.0 V.','Each branch has 3.0 V.'],correct:'Each branch has 3.0 V.',
  good:'Yes. The voltage is the same across the separate branches of a parallel circuit. V₂ = V₃ = 3.0 V.',
  why:{'Each branch has 1.5 V.':'Voltage is shared in series. Each branch here is across the battery.','The first branch has 3.0 V and the second has 0 V.':'Both branches are across the battery.','Each branch has 6.0 V.':'Branch voltages are not added up.'}},
 {stage:2,kick:'Explain it',cue:'The parallel circuit again.',fig:function(){return parallelV({V2:'3.0 V',V3:'3.0 V'})},
  type:'text',task:'c3-vo3',q:'Two identical lamps are connected in parallel to a battery. Explain why each lamp is as bright as one lamp alone. [2]',placeholder:'The voltage across each branch …',minWords:10,
  model:'The voltage is the same across the separate branches of a parallel circuit. Each lamp has the full battery voltage across it, so each lamp is as bright as one lamp alone.'}
]});

/* ---------- guided calculation 2, step names only: a missing voltage in a series circuit ---------- */
var figC2=CalcFig({caption:'Two different lamps in series',head:['Voltmeter','Reading'],rows:[['Across the battery','4.5 V'],['Across lamp 1','2.0 V']]});
Staged({id:'st-calc2',next:'c3-comic-ten',stages:['RULE','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Rule',cue:'The readings, and a calculator.',fig:figC2,
  type:'choice',task:'c3-c2a',q:'Which rule gives the voltage across lamp 2?',opts:['V₂ = V₁ + V(battery)','V₂ = V(battery) − V₁','V₂ = V(battery)','V₂ = V₁'],correct:'V₂ = V(battery) − V₁',
  good:'Yes. V(battery) = V₁ + V₂, so V₂ = V(battery) − V₁.',why:{'V₂ = V₁ + V(battery)':'The lamp voltages add up to the battery voltage. Take V₁ away from the battery voltage.','V₂ = V(battery)':'That is true for a parallel circuit. Here the lamps are in series.','V₂ = V₁':'The lamps are different, so their voltages can be different.'}},
 {stage:1,kick:'Calculate',cue:'Key in the numbers on the calculator.',fig:figC2,
  type:'num',task:'c3-c2b',unit:'V',q:'Calculate the voltage across lamp 2, in volts (V). [1]',correct:2.5,
  good:'Yes. 4.5 − 2.0 = 2.5 V.',wrong:function(x){return Math.abs(x-4.5)<1e-6?'Each lamp in series does not get the full battery voltage.':Math.abs(x-6.5)<1e-6?'You added. Subtract V₁ from the battery voltage.':'Key in 4.5, then −, then 2.0, then =.'}},
 {stage:2,kick:'Your turn',cue:'A new circuit.',fig:CalcFig({caption:'Two different lamps in series',head:['Voltmeter','Reading'],rows:[['Across the battery','6.0 V'],['Across lamp 1','2.4 V']]}),
  type:'num',task:'c3-c2c',unit:'V',q:'A 6.0 V battery is connected to two lamps in series. The voltage across lamp 1 is 2.4 V. Calculate the voltage across lamp 2, in volts (V). [1]',correct:3.6,
  good:'Yes. 6.0 − 2.4 = 3.6 V.',wrong:function(x){return Math.abs(x-8.4)<1e-6?'You added. Subtract.':'Subtract the voltage across lamp 1 from the battery voltage.'}}
]});

/* ---------- exit ticket ---------- */
QuizPhotos({id:'c3-exit',photos:{
 'c3-x1':['fairylights','A string of small lights.','A string of small lights, lit up'],
 'c3-x2':['twolamps','Two lamps in a circuit.','Two small lamps lit in a circuit'],
 'c3-x3':['ammeter','An ammeter.','An ammeter with a dial marked in amperes'],
 'c3-x4':['nollet','Nollet’s experiment.','An old engraving of an early electrical experiment']}});
