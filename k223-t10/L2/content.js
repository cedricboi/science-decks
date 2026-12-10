/* ================= K223 Topic 10 Lesson 2: E.m.f., p.d. and resistance (runs after livekit.js) ================= */

/* ---------- a cell, a lamp and a voltmeter across the lamp, drawn simply. No values are drawn. ---------- */
function vmFig(){var b='<rect x="0" y="0" width="760" height="330" rx="22" fill="'+LIGHT+'"/>';
 b+='<path d="M150 70H352M408 70H610V250H430M330 250H150V70" fill="none" stroke="'+INK+'" stroke-width="4"/>';
 b+='<path d="M366 40V100" stroke="'+INK+'" stroke-width="4"/><path d="M394 22V118" stroke="'+INK+'" stroke-width="4"/>';
 b+='<circle cx="380" cy="250" r="46" fill="#fff" stroke="'+INK+'" stroke-width="4"/><path d="M348 218L412 282M412 218L348 282" stroke="'+INK+'" stroke-width="4"/>';
 b+='<path d="M280 250V305H330M430 305H480V250" fill="none" stroke="'+INK+'" stroke-width="3"/>';
 b+='<circle cx="380" cy="305" r="0"/><rect x="330" y="285" width="100" height="40" rx="20" fill="#fff" stroke="'+INK+'" stroke-width="3"/><text x="380" y="314" text-anchor="middle" class="t10-sv-t">V</text>';
 b+='<text x="380" y="150" text-anchor="middle" class="t10-sv-h">Cell</text><text x="520" y="232" text-anchor="middle" class="t10-sv-h">Lamp</text>';
 return svg(330,'A circuit with a cell and a lamp. A voltmeter is connected across the lamp, in parallel with it.',b)}

/* ---------- starter, each question with its photo ---------- */
Staged({id:'st-start2',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From Lesson 1',cue:'A torch.',fig:function(){return ph('torch',{alt:'A metal torch'})},
  intro:'<p class="stg-p">You learnt this in Lesson 1.</p>',
  type:'num',task:'c2-st1',unit:'C',q:'A current of 0.50 A flows through a torch lamp for 20 s. Calculate the charge that flows through the lamp, in coulombs (C). [1]',correct:10,
  good:'Yes. Q = It = 0.50 × 20 = 10 C.',
  wrong:function(x){return Math.abs(x-40)<1e-6?'You divided the time by the current. Q = It, so multiply the current by the time.':Math.abs(x-0.025)<1e-6?'You divided. Q = It, so multiply the current by the time.':'Hint: In Lesson 1, what is the relationship between charge, current and time?'}},
 {stage:0,kick:'Your view',cue:'Used cells.',fig:function(){return ph('batteries',{alt:'A row of AA cells'})},
  type:'text',task:'c2-st2',q:'A torch is left on until its cell goes flat. Suggest what the cell has run out of. Explain your answer. [2]',placeholder:'I think the cell has run out of … because …',minWords:8,
  model:'The cell has run out of the energy it uses to do work on the charges. The cell does not store charge, because the charges are already in the wires and the lamp.'}
]});

/* ---------- 10.3 naming e.m.f. and p.d. ---------- */
Staged({id:'st-emf',next:'c2-emf-lab',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'A 9 V battery.',fig:function(){return ph('ninev',{alt:'A rectangular 9 V battery with its two terminals on top'})},
  name:'The <b>electromotive force (e.m.f.)</b> of a source of electrical energy is measured in volts (V).',
  type:'choice',task:'c2-e1',q:'The label on a battery reads 9 V. What does the 9 V tell us about the battery?',
  opts:['The current that the battery supplies','The e.m.f. of the battery','The charge stored in the battery','The resistance of the battery'],correct:'The e.m.f. of the battery',
  good:'Yes. The e.m.f. of a battery is measured in volts, so 9 V is the e.m.f. of the battery.',
  why:{'The current that the battery supplies':'Current is measured in amperes (A), not volts. The current also depends on the circuit the battery is in.','The charge stored in the battery':'Charge is measured in coulombs (C). A battery does not store charge.','The resistance of the battery':'Resistance is measured in ohms (Ω), not volts.'}},
 {stage:0,kick:'Name it',cue:'A cell drives charge round a circuit.',fig:vmFig,
  name:'The e.m.f. of a source is the <b>work done</b> by the source in driving a unit charge around a complete circuit.',
  type:'choice',task:'c2-e2',q:'A cell has an e.m.f. of 1.5 V. Which statement about the cell is correct?',
  opts:['The cell stores 1.5 C of charge.','The cell drives 1.5 A in every circuit.','The cell does 1.5 J of work on each coulomb.','The cell does 1.5 J of work in total before it goes flat.'],correct:'The cell does 1.5 J of work on each coulomb.',
  good:'Yes. 1.5 V means 1.5 J of work is done on each coulomb driven around the complete circuit.',
  why:{'The cell stores 1.5 C of charge.':'A cell does not store charge, and charge is measured in coulombs, not volts.','The cell drives 1.5 A in every circuit.':'Current is measured in amperes, and the current depends on the circuit the cell is in.','The cell does 1.5 J of work in total before it goes flat.':'The e.m.f. is the work done on each coulomb of charge, not the work done in total.'}},
 {stage:1,kick:'Use it',cue:'A voltmeter across the lamp.',fig:vmFig,
  name:'The <b>potential difference (p.d.)</b> across a component is the work done per unit charge in driving charge through the component.',
  type:'choice',task:'c2-e3',q:'The voltmeter shows that the p.d. across the lamp is 3.0 V. Which statement is correct?',
  opts:['3.0 C flows through the lamp each second.','3.0 J of work drives each coulomb through the lamp.','3.0 A flows through the lamp.','3.0 J of work drives each coulomb back into the cell.'],correct:'3.0 J of work drives each coulomb through the lamp.',
  good:'Yes. The p.d. is the work done per unit charge through the lamp. Tell your partner how you knew.',
  why:{'3.0 C flows through the lamp each second.':'Charge flowing each second is the current, in amperes. The p.d. is the work done per unit charge.','3.0 A flows through the lamp.':'Current is measured in amperes by an ammeter. The voltmeter measures the p.d. in volts.','3.0 J of work drives each coulomb back into the cell.':'The work is done to drive each coulomb through the lamp.'}},
 {stage:2,kick:'Explain it',cue:'A flat cell.',fig:function(){return ph('batteries',{alt:'A row of AA cells'})},
  type:'text',task:'c2-e4',q:'A student says, “A cell stores charge, and the charge is used up when the cell goes flat.” Explain why the student is wrong. [2]',placeholder:'The cell does not … because …',minWords:12,
  model:'A cell does not store charge, because the charges are already in the wires and the components. The cell does work to drive the charges around the circuit, and the cell goes flat when it can no longer do this work.'}
]});

/* ---------- 10.4 naming resistance ---------- */
Staged({id:'st-res',next:'c2-calc1',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'Resistors.',fig:function(){return ph('resistors',{alt:'Rows of small electronic resistors with coloured bands'})},
  name:'<b>Resistance</b> = p.d. ÷ current, or R = V ÷ I. Resistance is measured in ohms (Ω).',
  type:'choice',task:'c2-r1',q:'The p.d. across a resistor stays the same. The resistor is replaced by one with a larger resistance. What happens to the current?',
  opts:['The current increases.','The current stays the same.','The current flows the other way.','The current decreases.'],correct:'The current decreases.',
  good:'Yes. R = V ÷ I, so for the same p.d., a larger resistance gives a smaller current.',
  why:{'The current increases.':'A larger resistance makes it harder for charge to flow. For the same p.d., the current is smaller.','The current stays the same.':'R = V ÷ I. If V stays the same and R increases, I must decrease.','The current flows the other way.':'The direction of the current depends on the terminals of the cell, not on the resistance.'}},
 {stage:1,kick:'Use it',cue:'Two lamps.',fig:function(){return ph('bulb',{alt:'A lit filament lamp'})},
  type:'choice',task:'c2-r2',q:'The same battery is connected first to lamp P and then to lamp Q. The current in lamp Q is smaller than the current in lamp P. Which statement explains this?',
  opts:['Lamp Q has a larger resistance than lamp P.','The battery runs out of charge when it is connected to lamp Q.','Lamp Q uses up more of the current than lamp P.','The battery supplies the same current to both lamps.'],correct:'Lamp Q has a larger resistance than lamp P.',
  good:'Yes. The p.d. is the same, so the lamp with the larger resistance has the smaller current.',
  why:{'The battery runs out of charge when it is connected to lamp Q.':'A battery does not store charge. The current depends on the resistance of the circuit.','Lamp Q uses up more of the current than lamp P.':'A lamp does not use up current. The current flowing into a lamp is equal to the current flowing out.','The battery supplies the same current to both lamps.':'The currents are different, so the battery does not supply the same current. The current depends on the resistance of the circuit.'}},
 {stage:2,kick:'Explain it',cue:'A lit filament lamp.',fig:function(){return ph('bulb',{alt:'A lit filament lamp'})},
  type:'text',task:'c2-r3',q:'Explain why a battery does not supply the same current to every circuit. [2]',placeholder:'The current depends on …',minWords:12,
  model:'The current depends on the resistance of the circuit. Resistance = p.d. ÷ current, so for the same p.d., a circuit with a larger resistance has a smaller current.'}
]});

/* ---------- guided calculation 3, fully guided: the resistance of a lamp (R = V ÷ I) ---------- */
var figC3=CalcFig({caption:'A lamp in a circuit',head:['Quantity','Value'],rows:[['P.d. across the lamp','6.0 V'],['Current in the lamp','0.50 A']]});
Staged({id:'st-calc3',next:'c2-calc2',stages:['FORMULA','VALUES','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The readings, and a calculator.',fig:figC3,
  type:'choice',task:'c2-k1a',q:'Which formula is used to calculate the resistance of the lamp?',opts:['R = I ÷ V','R = V × I','R = V − I','R = V ÷ I'],correct:'R = V ÷ I',
  good:'Yes. Resistance = p.d. ÷ current, so R = V ÷ I.',
  why:{'R = I ÷ V':'This is the formula turned upside down. Resistance = p.d. ÷ current.','R = V × I':'Multiplying the p.d. by the current does not give the resistance. R = V ÷ I.','R = V − I':'A p.d. and a current cannot be subtracted. R = V ÷ I.'}},
 {stage:1,kick:'Values',cue:'The p.d. is in the table.',fig:figC3,
  type:'num',task:'c2-k1b',unit:'V',q:'State the p.d. across the lamp, in volts (V).',correct:6,
  good:'Yes. V = 6.0 V.',wrong:function(x){return Math.abs(x-0.5)<1e-6?'That is the current. Read the p.d. from the first row of the table.':'Read the first row of the table.'}},
 {stage:1,kick:'Values',cue:'The current is in the table.',fig:figC3,
  type:'num',task:'c2-k1c',unit:'A',q:'State the current in the lamp, in amperes (A).',correct:0.5,
  good:'Yes. I = 0.50 A.',wrong:function(x){return Math.abs(x-6)<1e-6?'That is the p.d. Read the current from the second row of the table.':'Read the second row of the table.'}},
 {stage:2,kick:'Calculate',cue:'Key in the numbers on the calculator.',fig:figC3,intro:'<p class="stg-p">R = V ÷ I = 6.0 ÷ 0.50</p>',
  type:'num',task:'c2-k1d',unit:'Ω',q:'Calculate the resistance of the lamp, in ohms (Ω). [2]',correct:12,
  good:'Yes. 6.0 ÷ 0.50 = 12 Ω.',
  wrong:function(x){return Math.abs(x-3)<1e-6?'You multiplied. Divide the p.d. by the current.':Math.abs(x-0.0833333)<0.001?'You divided the current by the p.d. Divide the p.d. by the current.':'Key in 6, then ÷, then 0.5, then =.'}},
 {stage:3,kick:'Your turn',cue:'A car headlamp.',fig:CalcFig({caption:'A car headlamp',head:['Quantity','Value'],rows:[['P.d. across the headlamp','12 V'],['Current in the headlamp','4.0 A']]}),
  type:'num',task:'c2-k1e',unit:'Ω',q:'The p.d. across a car headlamp is 12 V and the current in it is 4.0 A. Calculate the resistance of the headlamp, in ohms (Ω). [2]',correct:3,
  good:'Yes. 12 ÷ 4.0 = 3.0 Ω.',
  wrong:function(x){return Math.abs(x-48)<1e-6?'You multiplied. Divide the p.d. by the current.':Math.abs(x-0.333333)<0.001?'You divided the current by the p.d. Divide the p.d. by the current.':'Divide 12 by 4.0.'}}
]});

/* ---------- guided calculation 4, step names only: the current in a kettle (I = V ÷ R) ---------- */
var figC4=CalcFig({caption:'The heating element of a kettle',head:['Quantity','Value'],rows:[['P.d.','230 V'],['Resistance','46 Ω']]});
Staged({id:'st-calc4',next:'c2-wire-lab',stages:['FORMULA','VALUES','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The readings.',fig:figC4,
  type:'choice',task:'c2-k2a',q:'The heating element of a kettle has a resistance of 46 Ω. The p.d. across it is 230 V. Which formula is used to calculate the current?',opts:['I = V ÷ R','I = R ÷ V','I = V × R','I = V − R'],correct:'I = V ÷ R',
  good:'Yes. R = V ÷ I, so I = V ÷ R.',
  why:{'I = R ÷ V':'This is upside down. R = V ÷ I, so I = V ÷ R.','I = V × R':'Multiplying gives a very large number. R = V ÷ I, so I = V ÷ R.','I = V − R':'A p.d. and a resistance cannot be subtracted. I = V ÷ R.'}},
 {stage:1,kick:'Values',cue:'The readings.',fig:figC4,
  type:'num',task:'c2-k2b',unit:'V',q:'State the p.d. across the heating element, in volts (V).',correct:230,good:'Yes. V = 230 V.',wrong:function(x){return Math.abs(x-46)<1e-6?'That is the resistance. Read the p.d.':'Read the first row of the table.'}},
 {stage:1,kick:'Values',cue:'The readings.',fig:figC4,
  type:'num',task:'c2-k2c',unit:'Ω',q:'State the resistance of the heating element, in ohms (Ω).',correct:46,good:'Yes. R = 46 Ω.',wrong:function(x){return Math.abs(x-230)<1e-6?'That is the p.d. Read the resistance.':'Read the second row of the table.'}},
 {stage:2,kick:'Calculate',cue:'Use the calculator.',fig:figC4,
  type:'num',task:'c2-k2d',unit:'A',q:'Calculate the current in the heating element, in amperes (A). [2]',correct:5,
  good:'Yes. 230 ÷ 46 = 5.0 A.',wrong:function(x){return Math.abs(x-10580)<1e-6?'You multiplied. Divide the p.d. by the resistance.':Math.abs(x-0.2)<1e-6?'You divided the resistance by the p.d. Divide the p.d. by the resistance.':'Divide the p.d. by the resistance.'}},
 {stage:3,kick:'Your turn',cue:'A resistor.',fig:CalcFig({caption:'A resistor',head:['Quantity','Value'],rows:[['Current in the resistor','0.20 A'],['Resistance','15 Ω']]}),
  type:'num',task:'c2-k2e',unit:'V',q:'A current of 0.20 A flows through a resistor of resistance 15 Ω. Calculate the p.d. across the resistor, in volts (V). [2]',correct:3,
  good:'Yes. R = V ÷ I, so V = I × R = 0.20 × 15 = 3.0 V.',
  wrong:function(x){return Math.abs(x-75)<1e-6?'You divided the resistance by the current. V = I × R.':Math.abs(x-0.0133333)<0.001?'You divided. V = I × R, so multiply the current by the resistance.':'Hint: R = V ÷ I. What do you multiply to find V?'}}
]});

/* ---------- 10.4 resistance, length and cross-sectional area ---------- */
Staged({id:'st-wire',next:'c2-workshop',stages:['USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Use it',cue:'Resistance wire.',fig:function(){return ph('nichrome',{alt:'Nichrome resistance wire stretched across a heater frame'})},
  type:'choice',task:'c2-w1',q:'A 1.0 m length of nichrome wire has a resistance of 4.0 Ω. What is the resistance of a 2.5 m length of the same wire?',
  opts:['1.6 Ω','10 Ω','6.5 Ω','4.0 Ω'],correct:'10 Ω',
  good:'Yes. The resistance is directly proportional to the length. The wire is 2.5 times as long, so its resistance is 2.5 × 4.0 = 10 Ω.',
  why:{'1.6 Ω':'You divided. A longer wire has a larger resistance, so multiply 4.0 Ω by 2.5.','6.5 Ω':'You added 2.5 to 4.0. The resistance is directly proportional to the length, so multiply.','4.0 Ω':'The length has changed, so the resistance changes too. The resistance is directly proportional to the length.'}},
 {stage:0,kick:'Use it',cue:'A thick power cable.',fig:function(){return ph('copperwire',{alt:'The end of a thick power cable, showing three copper cores'})},
  type:'choice',task:'c2-w2',q:'Wire P and wire Q are made of the same metal and have the same length. Wire Q has twice the cross-sectional area of wire P. The resistance of wire P is 6.0 Ω. What is the resistance of wire Q?',
  opts:['12 Ω','6.0 Ω','3.0 Ω','1.5 Ω'],correct:'3.0 Ω',
  good:'Yes. The resistance is inversely proportional to the cross-sectional area. Twice the area gives half the resistance, 3.0 Ω.',
  why:{'12 Ω':'A thicker wire has a smaller resistance, not a larger one. Twice the area gives half the resistance.','6.0 Ω':'The cross-sectional area has changed, so the resistance changes too.','1.5 Ω':'Twice the area halves the resistance once. 6.0 ÷ 2 = 3.0 Ω.'}},
 {stage:1,kick:'Explain it',cue:'A thick power cable.',fig:function(){return ph('copperwire',{alt:'The end of a thick power cable, showing three copper cores'})},
  type:'text',task:'c2-w3',q:'Suggest why the cables that carry large currents into a building are thick. [2]',placeholder:'A thicker cable has …',minWords:12,
  model:'A thicker cable has a larger cross-sectional area, so the cable has a smaller resistance. With a smaller resistance, a large current can flow through the cable.'}
]});

/* ---------- exit ticket: a photo beside each question ---------- */
QuizPhotos({id:'c2-exit',photos:{
 'c2-x1':["batteries", "Cells.", "A row of AA cells"],
 'c2-x2':["multimeter", "A meter across a component.", "A digital multimeter measuring the voltage of a cell"],
 'c2-x3':["toaster", "A heater.", "The glowing heating element of a toaster"],
 'c2-x4':["nichrome", "Resistance wire.", "Nichrome resistance wire stretched across a heater frame"],
 'c2-x5':["voltapile", "Volta's pile.", "A voltaic pile of metal discs in a museum case"]}});
