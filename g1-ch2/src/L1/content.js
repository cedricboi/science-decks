

/* ================= G1 Chapter 2 Lesson 1: How are current, voltage and resistance measured? (runs after livekit.js and circ.js) ================= */

/* ---------- the textbook's lamp and bell circuit (p. 24): battery and switch on top, lamp and bell below.
   o.cells false: a wire in place of the battery. o.open: the switch is open. o.lit: the lamp lights and the bell rings.
   o.A 'series': an ammeter in the left wire. o.V 'bell': a voltmeter across the bell. o.arrows: the direction of the current. o.pm: + and − marked. ---------- */
function lampBell(o){o=o||{};var b='',T=80,B=230,X0=150,X1=610,H=o.V?350:300;
 b+=CK.w([[X0,T],[270,T]])+CK.w([[330,T],[450,T]])+CK.w([[510,T],[X1,T],[X1,B],[510,B]])+CK.w([[450,B],[330,B]])+CK.w([[270,B],[X0,B],[X0,T]]);
 b+=o.cells===false?CK.sym('wire',300,T,'h'):CK.sym('battery',300,T,'h');
 b+=CK.sym('switch',480,T,'h',{closed:!o.open});
 b+=CK.sym('lamp',300,B,'h',{lit:o.lit})+CK.sym('bell',480,B,'h',{ring:o.lit});
 if(o.A==='series')b+='<rect x="'+(X0-6)+'" y="'+(155-34)+'" width="12" height="68" fill="'+LIGHT+'"/>'+CK.sym('A',X0,155,'v');
 if(o.V==='bell')b+=CK.dot(430,B)+CK.dot(530,B)+CK.w([[430,B],[430,305],[450,305]])+CK.w([[510,305],[530,305],[530,B]])+CK.sym('V',480,305,'h');
 if(o.pm&&o.cells!==false)b+=CK.plus(276,T-28)+CK.minus(324,T-28);
 if(o.arrows&&o.cells!==false&&!o.open)b+=CK.arrow(X0,190,'d')+CK.arrow(390,B,'r')+CK.arrow(X1,155,'u')+CK.arrow(390,T,'l');
 b+=CK.lab(300,B+56,'lamp')+CK.lab(480,o.V?B-42:B+56,'bell')+CK.lab(300,T-30,o.cells===false?'no cells':'cells',{s:18})+CK.lab(480,T-30,'switch',{s:18});
 return CK.svg(H,o.alt||'A circuit with cells, a switch, a lamp and a bell',b)}

/* ---------- four small circuits A to D for "which one is connected correctly?": cell on the left, switch on top, lamp below.
   kind: 'series' (meter in the right-hand wire), 'lamp' (across the lamp), 'cell' (across the cell), 'switch' (across the switch). ---------- */
function mini(x,y,kind,m,L){var b='',l=x+40,r=x+320,t=y+48,bt=y+138;
 b+='<rect x="'+x+'" y="'+y+'" width="350" height="186" rx="14" fill="#fff" stroke="#C9CCDA" stroke-width="2"/>'+CK.lab(x+18,y+30,L,{a:'start',b:800,s:24,c:'#15151B'});
 b+=CK.w([[l,t],[140+x,t]])+CK.w([[200+x,t],[r,t],[r,kind==='series'?(t+15):bt]])+(kind==='series'?CK.w([[r,t+75],[r,bt]]):'')+CK.w([[r,bt],[200+x,bt]])+CK.w([[140+x,bt],[l,bt],[l,123+y]])+CK.w([[l,63+y],[l,t]]);
 b+=CK.sym('cell',l,93+y,'v')+CK.sym('switch',170+x,t,'h',{closed:true})+CK.sym('lamp',170+x,bt,'h');
 if(kind==='series')b+=CK.sym(m,r,t+45,'v');
 if(kind==='lamp')b+=CK.dot(120+x,bt)+CK.dot(220+x,bt)+CK.w([[120+x,bt],[120+x,174+y],[140+x,174+y]])+CK.w([[200+x,174+y],[220+x,174+y],[220+x,bt]])+CK.sym(m,170+x,174+y,'h');
 if(kind==='switch')b+=CK.dot(120+x,t)+CK.dot(220+x,t)+CK.w([[120+x,t],[120+x,y+14],[140+x,y+14]])+CK.w([[200+x,y+14],[220+x,y+14],[220+x,t]])+CK.sym(m,170+x,y+14,'h');
 if(kind==='cell')b+=CK.dot(l,68+y)+CK.dot(l,118+y)+CK.w([[l,68+y],[x+16,68+y],[x+16,78+y]])+CK.w([[x+16,108+y],[x+16,118+y],[l,118+y]])+CK.sym(m,x+16,93+y,'v');
 return b}
function four(m,kinds,alt){return CK.svg(400,alt,mini(20,10,kinds[0],m,'A')+mini(390,10,kinds[1],m,'B')+mini(20,206,kinds[2],m,'C')+mini(390,206,kinds[3],m,'D'))}

/* ---------- starter ---------- */
Staged({id:'st-start',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From primary school',cue:'A torch, switched on.',fig:function(){return ph('torch',{alt:'A torch switched on, with its beam of light'})},
  intro:'<p class="stg-p">You learnt about circuits in primary school.</p>',
  type:'choice',task:'c1-st1',q:'A torch is switched on and its lamp lights up. Which statement explains why the lamp lights up?',
  opts:['Current passes through the lamp in a closed circuit.','The lamp stores the current from the cells.','Current passes through the lamp in an open circuit.','The lamp makes its own current when it is switched on.'],correct:'Current passes through the lamp in a closed circuit.',
  good:'Yes. Current passes only in a closed circuit, so the lamp lights up when the circuit is closed.',
  why:{'The lamp stores the current from the cells.':'A lamp does not store current. Current passes through the lamp.','Current passes through the lamp in an open circuit.':'There is no current in an open circuit. Switching on the torch closes the circuit.','The lamp makes its own current when it is switched on.':'The lamp does not make current. The cells in the torch provide the energy for the current.'}},
 {stage:0,kick:'Your view',cue:'A lamp lit by a battery.',fig:function(){return ph('lampholder',{alt:'A small lamp in a lamp holder, lit by a battery'})},
  type:'text',task:'c1-st2',q:'A lamp is connected to a battery. Suggest whether the current after the lamp is smaller than, larger than or the same as the current before the lamp. Explain your answer. [2]',placeholder:'I think the current after the lamp is … because …',minWords:8,
  model:'The current is the same. The lamp converts electrical energy to light energy and thermal energy, but the current is not used up.'}
]});

/* ---------- 2.1a current ---------- */
Staged({id:'st-current',next:'c1-ammeter',stages:['NAME IT','USE IT'],steps:[
 {stage:0,kick:'Name it',cue:'A closed circuit with a lamp and a bell.',fig:function(){return lampBell({lit:true,alt:'A closed circuit with two cells, a closed switch, a lit lamp and a ringing bell'})},
  name:'<b>Current</b> is the rate of flow of electrical charges in a closed circuit.',
  type:'choice',task:'c1-cu1',q:'The switch in this circuit is opened. Which statement describes the circuit?',
  opts:['The circuit is closed and the bell rings.','The circuit is closed and no current passes.','The circuit is open and the lamp lights up.','The circuit is open and no current passes.'],correct:'The circuit is open and no current passes.',
  good:'Yes. Opening the switch opens the circuit. Current passes only in a closed circuit, so the lamp goes out and the bell stops.',
  why:{'The circuit is closed and the bell rings.':'Opening the switch breaks the circuit. Is the circuit still closed?','The circuit is closed and no current passes.':'An opened switch makes an open circuit, not a closed one.','The circuit is open and the lamp lights up.':'The circuit is open, but current passes only in a closed circuit. Can the lamp light up?'}},
 {stage:0,kick:'Name it',cue:'An ammeter dial in amperes.',fig:function(){return ph('ammeter',{alt:'An ammeter with a dial marked in amperes'})},
  name:'The unit of current is the <b>ampere</b> (A). Smaller currents are measured in <b>milliamperes</b> (mA). 1 A = 1000 mA.',
  type:'num',task:'c1-cu2',unit:'mA',q:'The current passing through a small lamp is 0.25 A. State this current in milliamperes (mA). [1]',correct:250,
  good:'Yes. 0.25 A × 1000 = 250 mA.',
  wrong:function(x){return Math.abs(x-0.00025)<1e-9?'You divided by 1000. A milliampere is smaller than an ampere, so there are more of them. Multiply by 1000.':Math.abs(x-25)<1e-6?'Check the zeros. 0.25 × 1000 = 250.':'Hint: 1 A = 1000 mA. How many milliamperes are there in 0.25 A?'}},
 {stage:1,kick:'Use it',cue:'The same circuit, with the + and − terminals of the cells marked.',fig:function(){return lampBell({lit:true,pm:true,alt:'The closed circuit with the positive and negative terminals of the cells marked'})},
  type:'choice',task:'c1-cu3',q:'Which statement describes the direction of the current in the wires of this closed circuit?',
  opts:['It passes from the negative (−) terminal to the positive (+) terminal.','It passes from the positive (+) terminal to the negative (−) terminal.','It passes from both terminals towards the lamp.','It passes from the lamp towards both terminals.'],correct:'It passes from the positive (+) terminal to the negative (−) terminal.',
  good:'Yes. In a closed circuit, the current passes from the positive (+) terminal to the negative (−) terminal.',
  why:{'It passes from the negative (−) terminal to the positive (+) terminal.':'This is the other way round. Which terminal does the current leave from?','It passes from both terminals towards the lamp.':'The current goes round the circuit in one direction only. Where does it start?','It passes from the lamp towards both terminals.':'The lamp does not make current. The current goes round the circuit in one direction only.'}}
]});

Staged({id:'st-ammeter',next:'c1-lab-current',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'Four ways to connect the ammeter.',fig:function(){return four('A',['lamp','cell','series','switch'],'Four circuits A to D, each with a cell, a switch, a lamp and an ammeter. In A the ammeter is across the lamp. In B it is across the cell. In C it is in the loop with the lamp. In D it is across the switch.')},
  name:'An <b>ammeter</b> measures the current passing through an electrical component.',
  type:'choice',task:'c1-am1',q:'Which circuit shows the ammeter connected correctly to measure the current passing through the lamp?',
  opts:['Circuit A','Circuit B','Circuit C','Circuit D'],correct:'Circuit C',
  good:'Yes. In circuit C the ammeter is connected in series to the lamp, so the current passing through the lamp also passes through the ammeter.',
  why:{'Circuit A':'In circuit A the ammeter is connected across the lamp, in parallel. An ammeter must be connected in series to the lamp.','Circuit B':'In circuit B the ammeter is connected across the cell. An ammeter must be connected in series to the lamp.','Circuit D':'In circuit D the ammeter is connected across the switch. An ammeter must be connected in series to the lamp.'}},
 {stage:1,kick:'Use it',cue:'A digital multimeter, which can also measure current.',fig:function(){return ph('multimeter',{alt:'A digital multimeter with its knob, display and ports'})},
  name:'A <b>multimeter</b> can also measure current. It is connected in series, like an ammeter.',
  type:'choice',task:'c1-am2',q:'A multimeter in series to a lamp reads −0.30 A. Which change gives a positive reading?',
  opts:['Turn the knob to the voltage setting.','Connect the multimeter across the lamp.','Add another cell to the circuit.','Swap the connections of the two probes.'],correct:'Swap the connections of the two probes.',
  good:'Yes. A negative reading means the probes are the wrong way round. Connect the positive (+) terminal of the multimeter to the positive terminal of the cells.',
  why:{'Turn the knob to the voltage setting.':'The voltage setting measures voltage, not current. The minus sign tells you about the probes.','Connect the multimeter across the lamp.':'To measure current, the multimeter must stay in series to the lamp. The minus sign tells you about the probes.','Add another cell to the circuit.':'More cells change the size of the current, not its sign. The minus sign tells you about the probes.'}},
 {stage:2,kick:'Explain it',cue:'Circuit C again.',fig:function(){return four('A',['lamp','cell','series','switch'],'The same four circuits A to D')},
  type:'text',task:'c1-am3',q:'Explain why an ammeter must be connected in series to a lamp to measure the current passing through the lamp. [1]',placeholder:'In series, the current that passes through the lamp …',minWords:8,
  model:'In series, the current passing through the lamp also passes through the ammeter, so the ammeter measures the current passing through the lamp.'}
]});

/* ---------- 2.1b voltage ---------- */
Staged({id:'st-voltage',next:'c1-voltmeter',stages:['NAME IT','USE IT'],steps:[
 {stage:0,kick:'Name it',cue:'The same circuit without cells.',fig:function(){return lampBell({cells:false,alt:'The lamp and bell circuit with a wire in place of the cells. The lamp is not lit.'})},
  name:'<b>Voltage</b> provides the energy needed for current to pass through a closed circuit.',
  type:'choice',task:'c1-vo1',q:'This closed circuit has a lamp and a bell but no electric cells. Why does the lamp not light up?',
  opts:['The lamp and the bell have too much resistance.','No voltage provides the energy for current to pass.','The circuit is open, so no current passes.','The bell uses up all the current.'],correct:'No voltage provides the energy for current to pass.',
  good:'Yes. Electric cells provide the voltage. Without a voltage, no current passes through the closed circuit.',
  why:{'The lamp and the bell have too much resistance.':'The same lamp and bell work when cells are added. What do the cells provide?','The circuit is open, so no current passes.':'The switch is closed, so the circuit is closed. What is missing?','The bell uses up all the current.':'No current passes at all, and current is not used up. What do the cells provide?'}},
 {stage:1,kick:'Use it',cue:'An AA cell labelled 1.5 V.',fig:function(){return ph('cell',{alt:'AA electric cells labelled 1.5 V'})},
  name:'The unit of voltage is the <b>volt</b> (V). Smaller voltages are measured in <b>millivolts</b> (mV).',
  type:'choice',task:'c1-vo2',q:'Which of these readings is a voltage?',
  opts:['0.8 A','200 Ω','0.8 V','0.2 mA'],correct:'0.8 V',
  good:'Yes. The volt (V) is the unit of voltage. 0.8 volt is written as 0.8 V.',
  why:{'0.8 A':'A is the symbol for the ampere, the unit of current.','200 Ω':'Ω is the symbol for the ohm, the unit of resistance.','0.2 mA':'mA is the symbol for the milliampere, a unit of current.'}}
]});

Staged({id:'st-voltmeter',next:'c1-lab-voltage',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'A voltmeter connected across the bell.',fig:function(){return lampBell({lit:true,V:'bell',alt:'The lamp and bell circuit with a voltmeter connected across the bell'})},
  name:'A <b>voltmeter</b> measures the voltage across an electrical component.',
  type:'choice',task:'c1-vm1',q:'Which statement describes how a voltmeter is connected to measure the voltage across a bell?',
  opts:['In series to the bell','In parallel to the bell','In series to the switch','In parallel to the switch'],correct:'In parallel to the bell',
  good:'Yes. The voltmeter must be connected in parallel to the bell, across its two ends.',
  why:{'In series to the bell':'A voltmeter measures the voltage across a component. It is connected across the bell, not in the loop.','In series to the switch':'The voltmeter is connected across the component it measures, the bell.','In parallel to the switch':'A voltmeter across the switch measures the voltage across the switch, not the bell.'}},
 {stage:1,kick:'Use it',cue:'Meter X and meter Y in a lamp circuit.',fig:function(){var b='',T=80,B=220;
   b+=CK.w([[150,T],[270,T]])+CK.w([[330,T],[610,T],[610,120]])+CK.w([[610,180],[610,B],[410,B]])+CK.w([[350,B],[150,B],[150,T]]);
   b+=CK.sym('battery',300,T,'h')+CK.sym('M',610,150,'v',{l:'X'})+CK.sym('lamp',380,B,'h',{lit:true});
   b+=CK.dot(320,B)+CK.dot(440,B)+CK.w([[320,B],[320,290],[350,290]])+CK.w([[410,290],[440,290],[440,B]])+CK.sym('M',380,290,'h',{l:'Y'});
   b+=CK.lab(660,156,'X',{s:22,b:800,c:'#15151B'})+CK.lab(380,B-34,'lamp');
   return CK.svg(330,'A circuit with cells and a lamp. Meter X is in the loop with the lamp. Meter Y is connected across the lamp.',b)},
  type:'choice',task:'c1-vm2',q:'Meter X is in series to the lamp. Meter Y is in parallel to the lamp. Which statement names the two meters?',
  opts:['X is a voltmeter and Y is an ammeter.','X and Y are both ammeters.','X is an ammeter and Y is a voltmeter.','X and Y are both voltmeters.'],correct:'X is an ammeter and Y is a voltmeter.',
  good:'Yes. An ammeter is connected in series to the lamp. A voltmeter is connected in parallel to the lamp.',
  why:{'X is a voltmeter and Y is an ammeter.':'This is the other way round. Which meter is connected in series?','X and Y are both ammeters.':'Meter Y is across the lamp. Which meter is connected in parallel?','X and Y are both voltmeters.':'Meter X is in the loop with the lamp. Which meter is connected in series?'}},
 {stage:2,kick:'Explain it',cue:'A voltmeter.',fig:function(){return ph('voltmeter',{alt:'A voltmeter with a dial marked in volts'})},
  type:'text',task:'c1-vm3',q:'A student connects a voltmeter in series to a lamp to measure the voltage across the lamp. Explain whether the student is correct. [2]',placeholder:'The student is … because a voltmeter …',minWords:10,
  model:'The student is not correct. A voltmeter measures the voltage across a component, so the voltmeter must be connected in parallel to the lamp.'}
]});

/* ---------- 2.1c resistance ---------- */
Staged({id:'st-resist',next:'c1-lab-resist',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'A fixed resistor. Its resistance cannot be changed.',fig:function(){return ph('resistor',{alt:'A fixed resistor with coloured bands'})},
  name:'<b>Resistance</b> opposes current. Its unit is the <b>ohm</b> (Ω). 1 <b>kiloohm</b> (kΩ) = 1000 Ω.',
  type:'choice',task:'c1-re1',q:'A multimeter reads 47.0 Ω for resistor X and 1.000 kΩ for resistor Y. Which resistor has the higher resistance?',
  opts:['Resistor X, because 47.0 is larger than 1.000.','Resistor Y, because 1.000 kΩ is 1000 Ω.','Resistor X, because Ω is larger than kΩ.','Resistor Y, because it has fewer digits.'],correct:'Resistor Y, because 1.000 kΩ is 1000 Ω.',
  good:'Yes. 1.000 kΩ is 1000 Ω, which is more than 47.0 Ω.',
  why:{'Resistor X, because 47.0 is larger than 1.000.':'Compare the units first. 1 kΩ is 1000 Ω.','Resistor X, because Ω is larger than kΩ.':'1 kΩ is 1000 times 1 Ω, so the kiloohm is the larger unit.','Resistor Y, because it has fewer digits.':'Resistor Y has the higher resistance, but the number of digits does not decide it. Change 1.000 kΩ into ohms.'}},
 {stage:1,kick:'Use it',cue:'A sliding variable resistor.',fig:function(){return ph('rheostat',{alt:'A sliding variable resistor used in school laboratories'})},
  name:'A <b>variable resistor</b> has a resistance that can be adjusted with a knob or a slider.',
  type:'choice',task:'c1-re2',q:'A variable resistor is in series to a lamp. Its resistance is increased. What happens to the current and the lamp?',
  opts:['The current increases and the lamp is brighter.','The current stays the same and the lamp is dimmer.','The current decreases and the lamp is dimmer.','The current decreases and the lamp is brighter.'],correct:'The current decreases and the lamp is dimmer.',
  good:'Yes. The higher the resistance in a circuit, the lower the current passing through it, so the lamp becomes dimmer.',
  why:{'The current increases and the lamp is brighter.':'Resistance opposes current, so the current falls.','The current stays the same and the lamp is dimmer.':'A dimmer lamp means the current has changed. How?','The current decreases and the lamp is brighter.':'A lower current makes the lamp dimmer, not brighter.'}},
 {stage:1,kick:'Use it',cue:'A multimeter measuring a resistor.',fig:function(){return ph('multimeter',{alt:'A digital multimeter with its knob, display and ports'})},
  type:'choice',task:'c1-re3',q:'A student wants to measure the resistance of a resistor in a circuit that has electric cells. What must the student do first?',
  opts:['Close the switch.','Disconnect the electric cells from the resistor.','Turn the knob to the current setting.','Connect the multimeter in series to the resistor.'],correct:'Disconnect the electric cells from the resistor.',
  good:'Yes. A multimeter measures the resistance of a component when no electric cell or other power source is connected to it.',
  why:{'Close the switch.':'Closing the switch lets the cells drive a current. The multimeter measures resistance only when no power source is connected.','Turn the knob to the current setting.':'The current setting measures current. For resistance, the knob is turned to Ω, with no power source connected.','Connect the multimeter in series to the resistor.':'The probes touch the two ends of the resistor. What must be removed first?'}},
 {stage:2,kick:'Explain it',cue:'A lamp, a bell and some wire.',fig:function(){return ph('bell',{alt:'An electric bell with a gong and a hammer'})},
  type:'text',task:'c1-re4',q:'A student says that only resistors have resistance. Explain whether the student is correct. [2]',placeholder:'The student is … because …',minWords:10,
  model:'The student is not correct. Electrical components such as lamps, bells and wires also have resistance, and some components have a higher resistance than others.'}
]});

/* ---------- exit ticket ---------- */
QuizPhotos({id:'c1-exit',photos:{
 'c1-x1':['desklamp','A desk lamp.','A desk lamp switched on'],
 'c1-x2':['fan','A fan with a speed knob.','An electric fan with buttons to change its speed'],
 'c1-x3':['twolamps','A lamp in a circuit.','A small lamp lit in a simple circuit'],
 'c1-x4':['eel','An electric eel.','An electric eel swimming in an aquarium']}});
