/* ================= K223 Topic 11 Lesson 1: Circuit diagrams, and series circuits (runs after livekit.js and common.js) ================= */

/* ---------- one complete loop: a cell at the top, the parts along the bottom. Used for the open-switch question. ---------- */
function loopFig(parts,alt,labels){var b=card11(460,300),L=70,R=390,T=70,B=215;b+=wp('M'+L+' '+T+'H'+R+'V'+B+'H'+L+'Z')+sym('cell',230,T);
 parts.forEach(function(k,i){b+=sym(k,L+(R-L)*(i+1)/(parts.length+1),B)});(labels||[]).forEach(function(l){b+=lbl(l[0],l[1],l[2])});return svgN(460,300,alt,b)}

/* ---------- the meters question: four circuits, each with a cell and a lamp and one meter ---------- */
function bracket(m,B,k){return wp('M'+(m-50)+' '+B+'V'+(B-66)+'H'+(m+50)+'V'+B)+sym(k,m,B-66)}
function metersFig(){return fourFig('Four circuits. P: an ammeter in series with the lamp. Q: an ammeter connected across the lamp. R: a voltmeter connected across the lamp. S: a voltmeter in series with the lamp.',[
 function(x,y){return miniLoop(x,y,['amm','lamp'])},
 function(x,y){return miniLoop(x,y,['lamp'],function(L,R,T,B){return bracket((L+R)/2,B,'amm')})},
 function(x,y){return miniLoop(x,y,['lamp'],function(L,R,T,B){return bracket((L+R)/2,B,'vol')})},
 function(x,y){return miniLoop(x,y,['vol','lamp'])}])}

/* ---------- which circuit is in series: four circuits with two parts ---------- */
function whichSeriesFig(){return fourFig('Four circuits. P: two lamps in separate branches. Q: two lamps one after another in a single loop. R: one lamp and one resistor one after another. S: two lamps in separate branches, with a switch beside the cell.',[
 function(x,y){return miniPar(x,y,null,'lamp','lamp')},
 function(x,y){return miniLoop(x,y,['lamp','lamp'])},
 function(x,y){return miniLoop(x,y,['lamp','res'])},
 function(x,y){return miniPar(x,y,'swc','lamp','lamp')}])}

/* ---------- a series circuit of a cell, a switch and three lamps (the switch open or closed) ---------- */
function threeLampFig(open){var b=card11(460,320),L=40,R=420,T=90,B=230;b+=wp('M'+L+' '+T+'H'+R+'V'+B+'H'+L+'Z')+sym('cell',150,T)+sym(open?'swo':'swc',300,T);
 [110,230,350].forEach(function(x,i){b+=sym('lamp',x,B)+lbl('Lamp '+(i+1),x,B+62)});b+=lbl(open?'Switch open':'Switch closed',300,T-46);
 return svgN(460,320,'A cell, a switch and three lamps joined one after another in a single loop. The switch is '+(open?'open':'closed')+'.',b)}

/* ---------- lamps X and Y in series with a cell, with the readings for each step ---------- */
function seriesXY(step,amps){var b=card11(460,330),L=60,R=400,T=90,B=230;b+=wp('M'+L+' '+T+'H'+R+'V'+B+'H'+L+'Z')+sym('cell',230,T);
 b+=sym('lamp',210,B)+sym('lamp',330,B)+lbl('Lamp X',210,B+64)+lbl('Lamp Y',330,B+64);
 if(step===0){b+=sym('amm',120,B)+lbl(amps||'0.20 A',120,B-38)}
 if(step>=1){b+=lbl('6.0 V',230,T-42)+wp('M160 '+B+'V'+(B-70)+'H260V'+B)+sym('vol',210,B-70)+lbl('2.5 V',210,B-104)}
 return svgN(460,330,'Lamp X and lamp Y joined one after another in a single loop with a cell.'+(step===0?' An ammeter next to lamp X reads '+(amps||'0.20 A')+'.':' The p.d. across the cell is 6.0 V and a voltmeter across lamp X reads 2.5 V.'),b)}

/* ---------- starter, each question with its photo ---------- */
Staged({id:'st-start1',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From Topic 10',cue:'A lamp, lit.',fig:function(){return ph('bulb',{alt:'A lamp with a glowing filament'})},
  intro:'<p class="stg-p">You learnt this in Topic 10.</p>',
  type:'choice',task:'c1-st1',q:'The p.d. across a lamp is 6.0 V and the current in the lamp is 0.50 A. What is the resistance of the lamp?',
  opts:['3.0 Ω','12 Ω','0.083 Ω','6.5 Ω'],correct:'12 Ω',
  good:'Yes. R = V ÷ I = 6.0 ÷ 0.50 = 12 Ω.',
  why:{'3.0 Ω':'You multiplied. R = V ÷ I, so divide 6.0 by 0.50.','0.083 Ω':'You divided the current by the p.d. R = V ÷ I, so divide 6.0 by 0.50.','6.5 Ω':'You added. R = V ÷ I, so divide 6.0 by 0.50.'}},
 {stage:0,kick:'Your view',cue:'Cells, and a lamp to light.',fig:function(){return ph('batteries',{alt:'Four AA cells lying side by side'})},
  type:'text',task:'c1-st2',q:'A cell is joined to a lamp by one copper wire, from the positive terminal of the cell to the lamp. Suggest why the lamp does not light. [2]',placeholder:'The lamp does not light because …',minWords:8,
  model:'There is no complete circuit. Charge needs a path from the cell, through the lamp and back to the other terminal of the cell, so no current flows.'}
]});

/* ---------- 11.1 naming the symbols, each beside a photo of the real component ---------- */
Staged({id:'st-symbols',next:'c1-draw-lab',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'Cells, and four symbols.',fig:function(){return symFig('batteries','Four AA cells beside four circuit symbols. A: one long line and one short line. B: two pairs of long and short lines joined. C: a rectangle. D: a circle with a cross.',['cell','battery','res','lamp'])},
  name:'A <b>cell</b> is drawn as a long line and a short line. The long line is the positive terminal. A <b>battery</b> is two or more cells joined together.',
  type:'choice',task:'c1-y1',q:'Which symbol, A, B, C or D, represents a battery of two cells?',
  opts:['A','B','C','D'],correct:'B',
  good:'Yes. Symbol B has two cells joined together, so symbol B is a battery.',
  why:{'A':'Symbol A is one cell, with one long line and one short line. A battery has two or more cells.','C':'Symbol C is a resistor, drawn as a rectangle.','D':'Symbol D is a lamp, drawn as a circle with a cross.'}},
 {stage:0,kick:'Name it',cue:'An open switch, and four symbols.',fig:function(){return symFig('switch','An open knife switch beside four circuit symbols. A: a lever touching both contacts. B: a rectangle with a line through it. C: a lever lifted away from the second contact. D: a circle with the letter A.',['swc','fuse','swo','amm'])},
  name:'A <b>switch</b> opens and closes a circuit. When the switch is open, the circuit is broken.',
  type:'choice',task:'c1-y2',q:'Which symbol, A, B, C or D, represents an open switch?',
  opts:['A','B','C','D'],correct:'C',
  good:'Yes. In symbol C the lever does not touch the second contact, so the circuit is broken.',
  why:{'A':'Symbol A is a closed switch. The lever touches both contacts, so charge can flow.','B':'Symbol B is a fuse, a rectangle with a wire running through it.','D':'Symbol D is an ammeter, a circle with the letter A.'}},
 {stage:0,kick:'Name it',cue:'A variable resistor, and four symbols.',fig:function(){return symFig('rheostat','A sliding variable resistor beside four circuit symbols. A: a rectangle. B: a rectangle with a line through it. C: a circle with a cross. D: a rectangle with an arrow through it.',['res','fuse','lamp','vres'])},
  name:'A <b>variable resistor</b> is a resistor whose resistance can be changed.',
  type:'choice',task:'c1-y6',q:'Which symbol, A, B, C or D, represents a variable resistor?',
  opts:['A','B','C','D'],correct:'D',
  good:'Yes. The arrow through the rectangle shows that the resistance of the resistor can be changed.',
  why:{'A':'Symbol A is a fixed resistor. It has no arrow, so its resistance cannot be changed.','B':'Symbol B is a fuse. The wire runs through the rectangle.','C':'Symbol C is a lamp, a circle with a cross.'}},
 {stage:0,kick:'Name it',cue:'Fuses, and four symbols.',fig:function(){return symFig('fuse','Several glass and plastic fuses beside four circuit symbols. A: a rectangle with an arrow through it. B: a rectangle with a line through it. C: a rectangle. D: a triangle and a bar with two arrows pointing away.',['vres','fuse','res','led'])},
  name:'A <b>fuse</b> is drawn as a rectangle with a wire running through it.',
  type:'choice',task:'c1-y3',q:'Which symbol, A, B, C or D, represents a fuse?',
  opts:['A','B','C','D'],correct:'B',
  good:'Yes. Symbol B is a rectangle with a wire running through it, so symbol B is a fuse.',
  why:{'A':'Symbol A is a variable resistor. The arrow shows that its resistance can be changed.','C':'Symbol C is a fixed resistor, a rectangle with nothing through it.','D':'Symbol D is a light-emitting diode (LED).'}},
 {stage:1,kick:'Use it',cue:'Light-emitting diodes, and four symbols.',fig:function(){return symFig('led','A light-emitting diode beside four circuit symbols. A: a triangle and a bar with two arrows pointing away. B: a circle with the letter V. C: a rectangle with a line through it. D: a circle with a cross.',['led','vol','fuse','lamp'])},
  name:'A <b>light-emitting diode (LED)</b> gives out light when there is a current in it.',
  type:'choice',task:'c1-y4',q:'Which symbol, A, B, C or D, represents a light-emitting diode (LED)?',
  opts:['A','B','C','D'],correct:'A',
  good:'Yes. The two arrows pointing away from symbol A show the light that the LED gives out.',
  why:{'B':'Symbol B is a voltmeter, a circle with the letter V.','C':'Symbol C is a fuse, a rectangle with a wire running through it.','D':'Symbol D is a lamp, a circle with a cross.'}},
 {stage:2,kick:'Explain it',cue:'A circuit with an open switch.',fig:function(){return loopFig(['swo','lamp'],'A circuit diagram: a cell at the top, and an open switch and a lamp along the bottom, in one loop.',[['Switch',177,282],['Lamp',283,282]])},
  type:'text',task:'c1-y5',q:'A cell, an open switch and a lamp are connected in one loop. Explain why the lamp does not light. [2]',placeholder:'The switch is open, so …',minWords:10,
  model:'The switch is open, so the circuit is broken. Charge flows only when there is a complete circuit, so no current flows in the lamp.'}
]});

/* ---------- 11.1 where the meters go ---------- */
Staged({id:'st-meters',next:'c1-comic-wire',stages:['USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Use it',cue:'Four circuits, P, Q, R and S.',fig:metersFig,
  name:'An <b>ammeter</b> measures current. A <b>voltmeter</b> measures p.d.',
  type:'choice',task:'c1-m1',q:'Which circuit, P, Q, R or S, shows an ammeter connected correctly to measure the current in the lamp?',
  opts:['P','Q','R','S'],correct:'P',
  good:'Yes. In circuit P the ammeter is in series with the lamp, so the current in the lamp also flows through the ammeter.',
  why:{'Q':'In circuit Q the ammeter is across the lamp, in parallel with it. An ammeter is connected in series with the lamp.','R':'Circuit R has a voltmeter, which measures p.d., not current.','S':'Circuit S has a voltmeter. A voltmeter measures p.d., not current.'}},
 {stage:0,kick:'Use it',cue:'Four circuits, P, Q, R and S.',fig:metersFig,
  type:'choice',task:'c1-m2',q:'Which circuit, P, Q, R or S, shows a voltmeter connected correctly to measure the p.d. across the lamp?',
  opts:['P','Q','R','S'],correct:'R',
  good:'Yes. In circuit R the voltmeter is connected in parallel with the lamp, across its two ends. Tell your partner how you knew.',
  why:{'P':'Circuit P has an ammeter, which measures current.','Q':'Circuit Q has an ammeter across the lamp. A voltmeter is needed to measure p.d.','S':'In circuit S the voltmeter is in series with the lamp. A voltmeter is connected in parallel with the lamp.'}},
 {stage:1,kick:'Explain it',cue:'A digital multimeter.',fig:function(){return ph('multimeter',{alt:'A digital multimeter measuring a cell'})},
  type:'text',task:'c1-m3',q:'State how an ammeter and a voltmeter are connected to measure the current in a lamp and the p.d. across the lamp. [2]',placeholder:'The ammeter is connected … The voltmeter is connected …',minWords:10,
  model:'The ammeter is connected in series with the lamp. The voltmeter is connected in parallel with the lamp.'}
]});

/* ---------- 11.2 naming a series circuit: one path. The current and p.d. rules are left for the lab. ---------- */
Staged({id:'st-series',next:'c1-series-lab',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'Four circuits, P, Q, R and S.',fig:whichSeriesFig,
  name:'In a <b>series circuit</b>, the components are connected one after another, so there is only one path for the current.',
  type:'choice',task:'c1-s1',q:'Which circuit, P, Q, R or S, shows two lamps connected in series with the cell?',
  opts:['P','Q','R','S'],correct:'Q',
  good:'Yes. In circuit Q the two lamps are connected one after another, so there is only one path for the current.',
  why:{'P':'In circuit P the two lamps are in separate branches, so there is more than one path for the current.','R':'Circuit R has one lamp and one resistor. Look for two lamps connected one after another.','S':'In circuit S the lamps are in separate branches. Look for one path that goes through both lamps.'}},
 {stage:1,kick:'Use it',cue:'Three lamps in series. The switch is open.',fig:function(){return threeLampFig(true)},
  type:'choice',task:'c1-s2',q:'Three lamps are connected in series with a cell and a switch. The switch is opened. Which statement is correct?',
  opts:['Only lamp 3, next to the switch, goes off.','All three lamps go off.','Only the lamps after the switch go off.','The three lamps stay lit, but become dimmer.'],correct:'All three lamps go off.',
  good:'Yes. There is only one path for the current, so opening the switch stops the current in every lamp. Tell your partner how you knew.',
  why:{'Only lamp 3, next to the switch, goes off.':'There is only one path for the current. Opening the switch breaks that path, so no charge can flow through any of the lamps.','Only the lamps after the switch go off.':'Charge does not stop partway round. Opening the switch breaks the only path, so no charge flows through any of the lamps.','The three lamps stay lit, but become dimmer.':'With the switch open, the circuit is broken, so no current flows and no lamp is lit.'}},
 {stage:2,kick:'Explain it',cue:'A string of fairy lights.',fig:function(){return ph('fairylights',{alt:'A string of small fairy lights inside a glass bottle'})},
  type:'text',task:'c1-s3',q:'The lamps on a string of Christmas lights are connected in series. One lamp burns out. Explain why every lamp on the string goes out. [2]',placeholder:'The lamps are in series, so …',minWords:10,
  model:'The lamps are connected in series, so there is only one path for the current. When one lamp burns out, the circuit is broken, so no current flows through any of the lamps.'}
]});

/* ---------- 11.2 using the series rules, after the lab and the key idea ---------- */
Staged({id:'st-seriesuse',next:'c1-calc1',stages:['USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Use it',cue:'Lamp X and lamp Y in series.',fig:function(){return seriesXY(0)},
  type:'choice',task:'c1-u1',q:'Lamps X and Y are connected in series with a cell. The current in lamp X is 0.20 A. What is the current in lamp Y?',
  opts:['0.10 A','0.20 A','0.40 A','0 A'],correct:'0.20 A',
  good:'Yes. In a series circuit, the current at every point is the same.',
  why:{'0.10 A':'The current is not shared between the lamps. In a series circuit, the current at every point is the same.','0.40 A':'The current does not add up along the circuit. In a series circuit, the current at every point is the same.','0 A':'Charge flows all the way round the complete circuit, so the current in lamp Y is not zero.'}},
 {stage:0,kick:'Use it',cue:'The p.d. across the cell and across lamp X.',fig:function(){return seriesXY(1)},
  type:'choice',task:'c1-u2',q:'The p.d. across the cell is 6.0 V. The p.d. across lamp X is 2.5 V. What is the p.d. across lamp Y?',
  opts:['2.5 V','3.5 V','6.0 V','8.5 V'],correct:'3.5 V',
  good:'Yes. 6.0 − 2.5 = 3.5 V. The sum of the p.d.s across the lamps is equal to the p.d. across the whole circuit.',
  why:{'2.5 V':'The two lamps need not have the same p.d. The p.d.s across lamp X and lamp Y add up to 6.0 V.','6.0 V':'6.0 V is the p.d. across the whole circuit. The p.d.s across lamp X and lamp Y add up to 6.0 V.','8.5 V':'You added the p.d. across lamp X to the p.d. across the cell. The p.d.s across the lamps add up to the p.d. across the whole circuit, so subtract.'}},
 {stage:1,kick:'Explain it',cue:'Three lamps in series.',fig:function(){return threeLampFig(false)},
  type:'text',task:'c1-u3',q:'A third lamp is connected in series with lamps X and Y. Explain why the current in the circuit decreases. [2]',placeholder:'Adding a lamp in series …, so …',minWords:10,
  model:'Adding a lamp in series increases the effective resistance of the circuit. The p.d. of the cell stays the same, so the current decreases.'}
]});

/* ---------- guided calculation 1, fully guided: two resistors in series, then the current ---------- */
var figC1=CalcFig({caption:'Two resistors in series with a battery',head:['Quantity','Value'],rows:[['P.d. of the battery','6.0 V'],['Resistor 1','4.0 Ω'],['Resistor 2','8.0 Ω']]});
Staged({id:'st-calc1',next:'c1-calc2',stages:['EFFECTIVE R','CURRENT','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The readings, and a calculator.',fig:figC1,intro:'<p class="stg-p">Hint: Does adding a resistor in series increase or decrease the effective resistance?</p>',
  type:'choice',task:'c1-k1a',q:'Which formula gives the effective resistance R of two resistors in series?',opts:['R = R₁ × R₂','1/R = 1/R₁ + 1/R₂','R = R₁ + R₂','R = R₁ − R₂'],correct:'R = R₁ + R₂',
  good:'Yes. The effective resistance of resistors in series is the sum of their resistances.',
  why:{'R = R₁ × R₂':'Resistances in series are not multiplied. The effective resistance is the sum of the resistances.','1/R = 1/R₁ + 1/R₂':'This formula is for resistors in parallel. For resistors in series, R = R₁ + R₂.','R = R₁ − R₂':'Adding a resistor in series increases the effective resistance, so the resistances are added.'}},
 {stage:0,kick:'Calculate',cue:'Key in the numbers on the calculator.',fig:figC1,intro:'<p class="stg-p">R = R₁ + R₂ = 4.0 + 8.0</p>',
  type:'num',task:'c1-k1b',unit:'Ω',q:'Calculate the effective resistance of the two resistors, in ohms (Ω). [1]',correct:12,
  good:'Yes. R = 4.0 + 8.0 = 12 Ω.',wrong:function(x){return Math.abs(x-32)<1e-6?'You multiplied. Add the two resistances.':Math.abs(x-2.6667)<0.01?'You used the formula for resistors in parallel. In series, add the two resistances.':'Add 4.0 and 8.0.'}},
 {stage:1,kick:'Formula',cue:'The readings.',fig:figC1,
  type:'choice',task:'c1-k1c',q:'Which formula gives the current in the circuit?',opts:['I = V × R','I = R ÷ V','I = V + R','I = V ÷ R'],correct:'I = V ÷ R',
  good:'Yes. R = V ÷ I, so I = V ÷ R.',
  why:{'I = V × R':'That gives a p.d. multiplied by a resistance. R = V ÷ I, so I = V ÷ R.','I = R ÷ V':'This is upside down. R = V ÷ I, so I = V ÷ R.','I = V + R':'A p.d. and a resistance cannot be added. I = V ÷ R.'}},
 {stage:1,kick:'Calculate',cue:'Use the effective resistance.',fig:figC1,intro:'<p class="stg-p">I = V ÷ R = 6.0 ÷ 12</p>',
  type:'num',task:'c1-k1d',unit:'A',q:'Calculate the current in the circuit, in amperes (A). [2]',correct:0.5,
  good:'Yes. I = 6.0 ÷ 12 = 0.50 A. The current is the same in both resistors.',
  wrong:function(x){return Math.abs(x-72)<1e-6?'You multiplied. Divide the p.d. by the effective resistance.':Math.abs(x-2)<1e-6?'You divided the resistance by the p.d. Divide 6.0 by 12.':Math.abs(x-1.5)<1e-6?'You used only the 4.0 Ω resistor. Use the effective resistance, 12 Ω.':Math.abs(x-0.75)<1e-6?'You used only the 8.0 Ω resistor. Use the effective resistance, 12 Ω.':'Divide 6.0 by 12.'}},
 {stage:2,kick:'Your turn',cue:'The same circuit. The current is 0.50 A.',fig:figC1,
  type:'num',task:'c1-k1e',unit:'V',q:'The current in the circuit is 0.50 A. Calculate the p.d. across the 4.0 Ω resistor, in volts (V). [2]',correct:2,
  good:'Yes. V = IR = 0.50 × 4.0 = 2.0 V. The p.d. across the 8.0 Ω resistor is 4.0 V, and 2.0 + 4.0 = 6.0 V.',
  wrong:function(x){return Math.abs(x-4)<1e-6?'That is the p.d. across the 8.0 Ω resistor. Use 4.0 Ω.':Math.abs(x-3)<1e-6?'The p.d. is not shared equally between different resistors. Use V = IR with 0.50 A and 4.0 Ω.':Math.abs(x-24)<1e-6?'You multiplied the p.d. of the battery by the resistance. Use V = IR = 0.50 × 4.0.':Math.abs(x-0.125)<1e-6||Math.abs(x-8)<1e-6?'Multiply the current by the resistance. V = IR.':'Use V = IR = 0.50 × 4.0.'}}
]});

/* ---------- guided calculation 2, step names only: the p.d.s in a series circuit add up ---------- */
var figC2=CalcFig({caption:'A lamp and a resistor in series with a battery',head:['Quantity','Value'],rows:[['P.d. of the battery','9.0 V'],['Current in the circuit','0.30 A'],['Resistance of the resistor','20 Ω']]});
Staged({id:'st-calc2',next:'c1-comic-lights',stages:['FORMULA','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The readings.',fig:figC2,
  type:'choice',task:'c1-k2a',q:'Which formula gives the p.d. across the resistor?',opts:['V = I ÷ R','V = R ÷ I','V = IR','V = I + R'],correct:'V = IR',
  good:'Yes. R = V ÷ I, so V = IR.',
  why:{'V = I ÷ R':'R = V ÷ I, so multiply the current by the resistance. V = IR.','V = R ÷ I':'That is a resistance divided by a current. V = IR.','V = I + R':'A current and a resistance cannot be added. V = IR.'}},
 {stage:1,kick:'Calculate',cue:'Use the calculator.',fig:figC2,
  type:'num',task:'c1-k2b',unit:'V',q:'Calculate the p.d. across the resistor, in volts (V). [2]',correct:6,
  good:'Yes. V = IR = 0.30 × 20 = 6.0 V.',wrong:function(x){return Math.abs(x-0.015)<1e-4?'You divided the current by the resistance. V = IR, so multiply.':Math.abs(x-66.667)<0.01?'You divided the resistance by the current. V = IR, so multiply.':Math.abs(x-9)<1e-6?'9.0 V is the p.d. across the whole circuit. Work out the p.d. across the resistor.':'Multiply 0.30 by 20.'}},
 {stage:1,kick:'Calculate',cue:'The p.d.s add up to 9.0 V.',fig:figC2,
  type:'num',task:'c1-k2c',unit:'V',q:'Calculate the p.d. across the lamp, in volts (V). [1]',correct:3,
  good:'Yes. 9.0 − 6.0 = 3.0 V. The sum of the p.d.s across the lamp and the resistor is equal to 9.0 V.',wrong:function(x){return Math.abs(x-15)<1e-6?'You added. The p.d.s across the lamp and the resistor add up to 9.0 V, so subtract.':Math.abs(x-9)<1e-6?'9.0 V is the p.d. across the whole circuit.':Math.abs(x-6)<1e-6?'That is the p.d. across the resistor.':'Subtract the p.d. across the resistor from 9.0 V.'}},
 {stage:1,kick:'Values',cue:'The lamp and the resistor are in series.',fig:figC2,
  type:'num',task:'c1-k2d',unit:'A',q:'State the current in the lamp, in amperes (A). [1]',correct:0.3,
  good:'Yes. The current at every point in a series circuit is the same, 0.30 A.',wrong:function(x){return Math.abs(x-0.15)<1e-6?'The current is not shared between the lamp and the resistor. The current at every point in a series circuit is the same.':'Read the current in the circuit from the table.'}},
 {stage:2,kick:'Your turn',cue:'The lamp has 3.0 V across it and 0.30 A in it.',fig:figC2,
  type:'num',task:'c1-k2e',unit:'Ω',q:'Calculate the resistance of the lamp, in ohms (Ω). [2]',correct:10,
  good:'Yes. R = V ÷ I = 3.0 ÷ 0.30 = 10 Ω.',
  wrong:function(x){return Math.abs(x-0.9)<1e-6?'You multiplied. R = V ÷ I = 3.0 ÷ 0.30.':Math.abs(x-30)<1e-6?'You used the p.d. of the battery. Use the p.d. across the lamp, 3.0 V.':Math.abs(x-20)<1e-6?'That is the resistance of the resistor. Use the p.d. across the lamp, 3.0 V.':Math.abs(x-0.1)<1e-6?'You divided the current by the p.d. R = V ÷ I.':'Divide 3.0 by 0.30.'}}
]});

/* ---------- exit ticket: a photo beside each question ---------- */
QuizPhotos({id:'c1-exit',photos:{
 'c1-x1':["multimeter", "A meter measuring a circuit.", "A digital multimeter measuring a cell"],
 'c1-x2':["bulb", "A lamp, lit.", "A lamp with a glowing filament"],
 'c1-x3':["torch", "A torch.", "A metal torch"],
 'c1-x4':["resistors", "Resistors.", "A row of small resistors with coloured bands"],
 'c1-x5':["fairylights", "A string of lamps.", "A string of small fairy lights inside a glass bottle"]}});
