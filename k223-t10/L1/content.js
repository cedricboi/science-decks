/* ================= K223 Topic 10 Lesson 1: Electric charge, and current (runs after livekit.js) ================= */

/* ---------- an atom drawn simply: a nucleus of protons and neutrons, and electrons around it. No charge signs are drawn. ---------- */
function atomFig(){var b='<rect x="0" y="0" width="760" height="320" rx="22" fill="'+LIGHT+'"/>';
 b+='<ellipse cx="380" cy="160" rx="250" ry="110" fill="none" stroke="'+INK+'" stroke-width="2.5" stroke-dasharray="8 7"/>';
 b+='<ellipse cx="380" cy="160" rx="120" ry="200" fill="none" stroke="'+INK+'" stroke-width="2.5" stroke-dasharray="8 7" transform="rotate(60 380 160)"/>';
 [[364,148,1],[396,148,0],[364,174,0],[396,174,1]].forEach(function(p){b+='<circle cx="'+p[0]+'" cy="'+p[1]+'" r="17" fill="'+(p[2]?'#F2B84B':'#C9D0E6')+'" stroke="'+INK+'" stroke-width="2"/>'});
 b+='<circle cx="130" cy="160" r="13" fill="#7FB3FF" stroke="'+INK+'" stroke-width="2"/><circle cx="560" cy="58" r="13" fill="#7FB3FF" stroke="'+INK+'" stroke-width="2"/>';
 b+='<path d="M412 120L520 70" stroke="'+INK+'" stroke-width="2"/><text x="528" y="40" class="t10-sv-t">Nucleus</text>';
 b+='<path d="M140 176L190 250" stroke="'+INK+'" stroke-width="2"/><text x="150" y="282" class="t10-sv-t">Electron</text>';
 return svg(320,'A simple drawing of an atom: a nucleus of four particles in the centre, and two electrons moving around it.',b)}

/* ---------- a cell and a lamp in a loop. The long line of the cell is its positive terminal, on the right.
   arrows: 'conv' draws the conventional current (from + round the circuit to −), 'elec' draws the electron flow the other way. ---------- */
function loopFig(arrows){var b='<rect x="0" y="0" width="760" height="330" rx="22" fill="'+LIGHT+'"/>';
 b+='<path d="M140 70H352M408 70H620V260H430M330 260H140V70" fill="none" stroke="'+INK+'" stroke-width="4"/>';
 b+='<path d="M366 40V100" stroke="'+INK+'" stroke-width="4"/><path d="M394 22V118" stroke="'+INK+'" stroke-width="4"/>';
 b+='<text x="340" y="36" text-anchor="middle" class="t10-sv-big">−</text><text x="422" y="36" text-anchor="middle" class="t10-sv-big">+</text>';
 b+='<circle cx="380" cy="260" r="50" fill="#fff" stroke="'+INK+'" stroke-width="4"/><path d="M345 225L415 295M415 225L345 295" stroke="'+INK+'" stroke-width="4"/>';
 b+='<text x="380" y="140" text-anchor="middle" class="t10-sv-h">Cell</text><text x="380" y="210" text-anchor="middle" class="t10-sv-h">Lamp</text>';
 function arr(x,y,dir,col){var d={r:'M-18 -11L4 0L-18 11',l:'M18 -11L-4 0L18 11',u:'M-11 18L0 -4L11 18',d:'M-11 -18L0 4L11 -18'}[dir];return '<path d="'+d+'" transform="translate('+x+' '+y+')" fill="none" stroke="'+col+'" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'}
 if(arrows==='conv'||arrows==='both'){b+=arr(520,70,'r','#D9482B')+arr(620,170,'d','#D9482B')+arr(520,260,'l','#D9482B')+arr(140,170,'u','#D9482B');b+='<text x="682" y="176" text-anchor="middle" class="t10-sv-t" fill="#D9482B">I</text>'}
 if(arrows==='elec'||arrows==='both'){b+=arr(240,70,'l','#2F6FD6')+arr(140,200,'d','#2F6FD6')+arr(240,260,'r','#2F6FD6')+arr(620,130,'u','#2F6FD6')}
 var nm='A circuit with one cell and one lamp. The long line of the cell, its positive terminal, is on the right.'+(arrows==='conv'?' Red arrows show the conventional current, from the positive terminal round the circuit to the negative terminal.':'');
 return svg(330,nm,b)}

/* ---------- starter, each question with its photo ---------- */
Staged({id:'st-start1',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From Lower Secondary Science',cue:'A coil of copper wire.',fig:function(){return ph('copperwire',{alt:'Copper wires inside an electrical cable'})},
  intro:'<p class="stg-p">You learnt this in Lower Secondary Science.</p>',
  type:'choice',task:'c1-st1',q:'Which material is a good electrical conductor?',
  opts:['Plastic','Rubber','Copper','Glass'],correct:'Copper',
  good:'Yes. Copper is a metal, so copper is a good electrical conductor.',
  why:{'Plastic':'Plastic is an electrical insulator. Plastic is used to cover wires because charge cannot flow through plastic easily.','Rubber':'Rubber is an electrical insulator. Electricians wear rubber gloves for this reason.','Glass':'Glass is an electrical insulator. Charge cannot flow through glass easily.'}},
 {stage:0,kick:'Your view',cue:'A balloon rubbed on hair.',fig:function(){return ph('balloonhair',{alt:'A child with hair standing up towards a balloon that has been rubbed on the hair'})},
  type:'text',task:'c1-st2',q:'A balloon is rubbed on dry hair. The balloon becomes negatively charged. Suggest where the negative charge on the balloon came from. [2]',placeholder:'I think the charge came from … because …',minWords:8,
  model:'The negative charge came from the hair. Rubbing transfers electrons from the hair to the balloon, so the balloon gains electrons and becomes negatively charged.'}
]});

/* ---------- 10.1 naming the charges: positive and negative, coulombs, rubbing transfers electrons ---------- */
Staged({id:'st-charge',next:'c1-charge-lab',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'An atom, drawn simply.',fig:atomFig,
  name:'There are two types of charge: <b>positive</b> and <b>negative</b>.',
  type:'choice',task:'c1-q1',q:'An atom contains protons, neutrons and electrons. Which particle has a negative charge?',
  opts:['The electron','The proton','The neutron','The nucleus'],correct:'The electron',
  good:'Yes. Electrons are negative, protons are positive and neutrons have no charge.',
  why:{'The proton':'Protons are positive. Look for the particle around the nucleus.','The neutron':'Neutrons have no charge. Look for the particle around the nucleus.','The nucleus':'The nucleus holds the protons and neutrons, so it is positive.'}},
 {stage:0,kick:'Name it',cue:'Lightning over a city.',fig:function(){return ph('lightning',{alt:'A bolt of lightning striking down from the clouds at night'})},
  name:'Electric charge is measured in <b>coulombs (C)</b>.',
  type:'choice',task:'c1-q2',q:'A lightning stroke carries electric charge from a cloud to the ground. In which unit is the charge measured?',
  opts:['ampere (A)','volt (V)','coulomb (C)','ohm (Ω)'],correct:'coulomb (C)',
  good:'Yes. Charge is measured in coulombs (C).',
  why:{'ampere (A)':'The ampere is the unit of current, the rate of flow of charge.','volt (V)':'The volt is the unit of e.m.f. and p.d.','ohm (Ω)':'The ohm is the unit of resistance.'}},
 {stage:1,kick:'Use it',cue:'A plastic comb.',fig:function(){return ph('comb',{alt:'A plastic comb'})},
  name:'Rubbing transfers <b>electrons</b> from one object to the other.',
  type:'choice',task:'c1-q3',q:'A plastic comb is pulled through dry hair and becomes negatively charged. Which statement explains this?',
  opts:['The comb loses electrons.','The comb gains protons.','The comb gains electrons.','The rubbing makes new electrons.'],correct:'The comb gains electrons.',
  good:'Yes. Electrons are transferred from the hair to the comb.',
  why:{'The comb loses electrons.':'An object that loses electrons becomes positively charged. The comb is negatively charged.','The comb gains protons.':'Protons stay in the nucleus. Only electrons are transferred.','The rubbing makes new electrons.':'Rubbing does not make charge. It transfers electrons from the hair.'}},
 {stage:2,kick:'Explain it',cue:'A plastic comb.',fig:function(){return ph('comb',{alt:'A plastic comb'})},
  type:'text',task:'c1-q4',q:'After the comb is pulled through the hair, the hair becomes positively charged. Explain why the hair becomes positively charged. [2]',placeholder:'The hair … so …',minWords:10,
  model:'Electrons are transferred from the hair to the comb. The hair loses electrons, so the hair becomes positively charged.'}
]});

/* ---------- 10.1 using the rule: like charges repel, unlike charges attract ---------- */
Staged({id:'st-force',next:'c1-comic-phone',stages:['USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Use it',cue:'A plastic comb.',fig:function(){return ph('comb',{alt:'A plastic comb'})},
  type:'choice',task:'c1-f1',q:'Rod P is positively charged. Rod Q is brought near and pushes rod P away. Which statement about rod Q is correct?',
  opts:['Rod Q is negatively charged.','Rod Q has no charge.','Rod Q is positively charged.','Rod Q is made of metal.'],correct:'Rod Q is positively charged.',
  good:'Yes. Like charges repel, so rod Q is positively charged too. Tell your partner how you knew.',
  why:{'Rod Q is negatively charged.':'Unlike charges attract. The rods repel, so the charges are alike.','Rod Q has no charge.':'An uncharged rod does not push a charged rod away.','Rod Q is made of metal.':'The material does not decide this. The rods repel because their charges are alike.'}},
 {stage:0,kick:'Use it',cue:'A balloon rubbed on hair.',fig:function(){return ph('balloonhair',{alt:'A balloon held next to a person\'s hair, with the hair rising towards the balloon'})},
  type:'choice',task:'c1-f2',q:'A balloon rubbed on hair is negatively charged. The hair is positively charged. Why does the hair rise towards the balloon?',
  opts:['Like charges attract.','Unlike charges attract.','Like charges repel.','The hair is lighter than the balloon.'],correct:'Unlike charges attract.',
  good:'Yes. The positively charged hair is attracted to the negatively charged balloon.',
  why:{'Like charges attract.':'Like charges repel. The hair and the balloon have unlike charges.','Like charges repel.':'True, but the hair and the balloon have unlike charges.','The hair is lighter than the balloon.':'Light hair does not rise by itself. The hair rises because unlike charges attract.'}},
 {stage:1,kick:'Explain it',cue:'A plastic comb.',fig:function(){return ph('comb',{alt:'A plastic comb'})},
  type:'text',task:'c1-f3',q:'Two plastic combs are each pulled through the same dry hair and hung side by side. Explain why the two combs move apart. [2]',placeholder:'Both combs … so …',minWords:10,
  model:'Both combs gain electrons from the hair, so both combs are negatively charged. Like charges repel, so the two combs move apart.'}
]});

/* ---------- 10.2 naming the current: rate of flow of charge, amperes, what carries the charge ---------- */
Staged({id:'st-current',next:'c1-flow-lab',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'An ammeter, which measures current.',fig:function(){return ph('ammeter',{alt:'A school laboratory ammeter with a scale in amperes'})},
  name:'<b>Electric current</b> is the rate of flow of charge, measured in amperes (A).',
  type:'choice',task:'c1-c1',q:'The current in a wire is 2 A. Which statement is correct?',
  opts:['2 C of charge passes a point in total.','2 C of charge passes a point every second.','2 electrons pass a point every second.','2 J of energy passes a point every second.'],correct:'2 C of charge passes a point every second.',
  good:'Yes. Current is the rate of flow of charge, so 2 A means 2 coulombs of charge every second.',
  why:{'2 C of charge passes a point in total.':'Current is a rate. It is the charge that passes a point every second.','2 electrons pass a point every second.':'One electron carries a tiny charge. 2 A is 2 coulombs every second.','2 J of energy passes a point every second.':'Current is the rate of flow of charge, not energy.'}},
 {stage:0,kick:'Name it',cue:'Cells, which contain an electrolyte.',fig:function(){return ph('batteries',{alt:'Four AA cells lying side by side'})},
  name:'In metals, charge is carried by electrons. In <b>electrolytes</b>, such as salt solution, charge is carried by ions.',
  type:'choice',task:'c1-c2',q:'Inside a cell, charge flows through a paste called an electrolyte. Which particles carry the charge in the electrolyte?',
  opts:['Electrons only','Protons','Ions','No particles'],correct:'Ions',
  good:'Yes. In an electrolyte, the charge is carried by ions.',
  why:{'Electrons only':'Electrons carry the charge in metals. The paste is an electrolyte.','Protons':'Protons stay in the nucleus.','No particles':'Charge flows through the paste, so particles must carry it.'}},
 {stage:1,kick:'Use it',cue:'A neon lamp.',fig:function(){return ph('neon',{alt:'A glass tube of glowing neon gas'})},
  name:'In an <b>ionised gas</b>, some atoms of the gas have lost electrons and become ions.',
  type:'choice',task:'c1-c3',q:'A neon lamp glows when charge flows through the ionised gas in its tube. Which particles carry the charge?',
  opts:['Electrons only','Both electrons and ions','Ions only','Protons only'],correct:'Both electrons and ions',
  good:'Yes. In an ionised gas, charge is carried by both electrons and ions.',
  why:{'Electrons only':'The ions can move too.','Ions only':'The electrons that left the atoms can move too.','Protons only':'Protons stay in the nucleus.'}},
 {stage:2,kick:'Explain it',cue:'Copper wires inside a cable.',fig:function(){return ph('copperwire',{alt:'Copper wires inside an electrical cable'})},
  type:'text',task:'c1-c4',q:'Explain why charge can flow through copper but not through plastic. [2]',placeholder:'Copper has … but plastic …',minWords:10,
  model:'Copper has electrons that are free to move and carry charge. Plastic has no charges that are free to move.'}
]});

/* ---------- 10.2 conventional current and electron flow ---------- */
Staged({id:'st-dir',next:'c1-calc1',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'A cell and a lamp. The long line is the positive terminal.',fig:function(){return loopFig('conv')},
  name:'<b>Conventional current</b> flows from the positive terminal, round the circuit, to the negative terminal.',
  type:'choice',task:'c1-d1',q:'Which statement describes the conventional current in this circuit?',
  opts:['It flows from the − terminal round to the + terminal.','It flows from both terminals towards the lamp.','It flows from the + terminal round to the − terminal.','It flows from the lamp towards both terminals.'],correct:'It flows from the + terminal round to the − terminal.',
  good:'Yes. Conventional current flows from higher to lower electric potential, from + round to −.',
  why:{'It flows from the − terminal round to the + terminal.':'This is the direction of the electrons. Conventional current flows the other way, from the positive terminal.','It flows from both terminals towards the lamp.':'Charge does not flow from both ends at once. The current flows one way round the complete circuit.','It flows from the lamp towards both terminals.':'The lamp does not give out current. The current flows one way round the complete circuit, from the positive terminal.'}},
 {stage:1,kick:'Use it',cue:'Electrons are negatively charged.',fig:function(){return loopFig('conv')},
  name:'<b>Electron flow</b> is the movement of the electrons in the wire. Electrons are negatively charged.',
  type:'choice',task:'c1-d2',q:'In which direction do the electrons in the wires flow?',
  opts:['In the same direction as the current','They do not move.','From both terminals to the lamp','In the opposite direction to the current'],correct:'In the opposite direction to the current',
  good:'Yes. The positive terminal attracts the electrons, so electrons flow from − to +. Tell your partner how you knew.',
  why:{'In the same direction as the current':'Hint: Unlike charges attract. Which terminal attracts the electrons?','They do not move.':'In a metal wire, the electrons are the charges that move.','From both terminals to the lamp':'The electrons flow one way round the circuit, towards the + terminal.'}},
 {stage:2,kick:'Explain it',cue:'Red arrows: conventional current. Blue arrows: electron flow.',fig:function(){return loopFig('both')},
  type:'text',task:'c1-d3',q:'State one difference between conventional current and electron flow. [1]',placeholder:'Conventional current flows … but electrons …',minWords:10,
  model:'Conventional current flows from the positive to the negative terminal, but electrons flow from the negative to the positive terminal.'}
]});

/* ---------- guided calculation 1, fully guided: the charge from a phone charger (Q = It) ---------- */
var figC1=CalcFig({caption:'A phone charger',head:['Quantity','Value'],rows:[['Current','2.0 A'],['Time','30 minutes']]});
Staged({id:'st-calc1',next:'c1-calc2',stages:['FORMULA','VALUES','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The readings, and a calculator.',fig:figC1,intro:'<p class="stg-p">Hint: Current is the rate of flow of charge.</p>',
  type:'choice',task:'c1-k1a',q:'Which formula is used to calculate the charge that flows into the phone?',opts:['Q = I ÷ t','Q = I × t','Q = t ÷ I','Q = I + t'],correct:'Q = I × t',
  good:'Yes. charge = current × time, so Q = It.',
  why:{'Q = I ÷ t':'Current is charge ÷ time. So charge = current × time.','Q = t ÷ I':'This is the formula turned upside down. charge = current × time.','Q = I + t':'A current and a time cannot be added. charge = current × time.'}},
 {stage:1,kick:'Values',cue:'The current is in the table.',fig:figC1,
  type:'num',task:'c1-k1b',unit:'A',q:'State the current, in amperes (A).',correct:2,
  good:'Yes. The current is 2.0 A.',wrong:function(x){return Math.abs(x-30)<1e-6?'That is the time. Read the current from the first row of the table.':'Read the first row of the table.'}},
 {stage:1,kick:'Values',cue:'The time is in minutes. Change it to seconds.',fig:figC1,intro:'<p class="stg-p">Hint: How many seconds are there in one minute?</p>',
  type:'num',task:'c1-k1c',unit:'s',q:'State the time, in seconds (s). Type the number without spaces.',correct:1800,
  good:'Yes. 30 × 60 = 1800 s.',wrong:function(x){return Math.abs(x-30)<1e-6?'That is the time in minutes. Multiply by 60 to change it to seconds.':Math.abs(x-0.5)<1e-6?'That is the time in hours. Change 30 minutes to seconds.':'30 minutes × 60 seconds in each minute.'}},
 {stage:2,kick:'Calculate',cue:'Key in the numbers on the calculator.',fig:figC1,intro:'<p class="stg-p">Q = It = 2.0 × 1800</p>',
  type:'num',task:'c1-k1d',unit:'C',q:'Calculate the charge that flows into the phone, in coulombs (C). [2]',correct:3600,
  good:'Yes. 2.0 × 1800 = 3600 C.',
  wrong:function(x){return Math.abs(x-60)<1e-6?'You used the time in minutes. Use 1800 s.':Math.abs(x-0.0011111)<0.0001||Math.abs(x-900)<1e-6?'You divided. Multiply the current by the time.':'Key in 2, then ×, then 1800, then =.'}},
 {stage:3,kick:'Your turn',cue:'A torch.',fig:CalcFig({caption:'A torch lamp',head:['Quantity','Value'],rows:[['Current','0.25 A'],['Time','2.0 minutes']]}),
  type:'num',task:'c1-k1e',unit:'C',q:'A current of 0.25 A flows through a torch lamp for 2.0 minutes. Calculate the charge that flows through the lamp, in coulombs (C). [2]',correct:30,
  good:'Yes. 2.0 minutes is 120 s, and 0.25 × 120 = 30 C.',
  wrong:function(x){return Math.abs(x-0.5)<1e-6?'You used the time in minutes. 2.0 minutes is 120 s.':Math.abs(x-480)<1e-6?'You divided the time by the current. Multiply the current by the time.':'Change 2.0 minutes to seconds first, then multiply by 0.25.'}}
]});

/* ---------- guided calculation 2, step names only: the current from a charge and a time (I = Q ÷ t) ---------- */
var figC2=CalcFig({caption:'A lamp in a circuit',head:['Quantity','Value'],rows:[['Charge','15 C'],['Time','60 s']]});
Staged({id:'st-calc2',next:'c1-comic-arrow',stages:['FORMULA','VALUES','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The readings.',fig:figC2,
  type:'choice',task:'c1-k2a',q:'A charge of 15 C flows through a lamp in 60 s. Which formula is used to calculate the current?',opts:['I = Q × t','I = t ÷ Q','I = Q ÷ t','I = Q − t'],correct:'I = Q ÷ t',
  good:'Yes. Q = It, so I = Q ÷ t.',
  why:{'I = Q × t':'That gives a charge multiplied by a time. Q = It, so divide the charge by the time.','I = t ÷ Q':'This is upside down. Q = It, so I = Q ÷ t.','I = Q − t':'A charge and a time cannot be subtracted. I = Q ÷ t.'}},
 {stage:1,kick:'Values',cue:'The readings.',fig:figC2,
  type:'num',task:'c1-k2b',unit:'C',q:'State the charge, in coulombs (C).',correct:15,good:'Yes. Q = 15 C.',wrong:function(x){return Math.abs(x-60)<1e-6?'That is the time. Read the charge.':'Read the first row of the table.'}},
 {stage:1,kick:'Values',cue:'The readings.',fig:figC2,
  type:'num',task:'c1-k2c',unit:'s',q:'State the time, in seconds (s).',correct:60,good:'Yes. t = 60 s.',wrong:function(x){return Math.abs(x-1)<1e-6?'The time is already in seconds. Use 60 s.':'Read the second row of the table.'}},
 {stage:2,kick:'Calculate',cue:'Use the calculator.',fig:figC2,
  type:'num',task:'c1-k2d',unit:'A',q:'Calculate the current in the lamp, in amperes (A). [2]',correct:0.25,
  good:'Yes. 15 ÷ 60 = 0.25 A.',wrong:function(x){return Math.abs(x-900)<1e-6?'You multiplied. Divide the charge by the time.':Math.abs(x-4)<1e-6?'You divided the time by the charge. Divide the charge by the time.':'Divide the charge by the time.'}},
 {stage:3,kick:'Your turn',cue:'A lightning stroke.',fig:CalcFig({caption:'A lightning stroke',head:['Quantity','Value'],rows:[['Charge','20 C'],['Time','0.0010 s']]}),
  type:'num',task:'c1-k2e',unit:'A',q:'A lightning stroke carries a charge of 20 C from a cloud to the ground in 0.0010 s. Calculate the current in the lightning stroke, in amperes (A). [2]',correct:20000,
  good:'Yes. 20 ÷ 0.0010 = 20 000 A. A lamp in your home carries less than 1 A.',
  wrong:function(x){return Math.abs(x-0.02)<1e-6?'You multiplied. Divide the charge by the time.':Math.abs(x-0.00005)<1e-7?'You divided the time by the charge. Divide the charge by the time.':'Divide 20 by 0.0010.'}}
]});

/* ---------- exit ticket: a photo beside each question ---------- */
QuizPhotos({id:'c1-exit',photos:{
 'c1-x1':["balloonhair", "A balloon rubbed on hair.", "A balloon held next to a person's hair, with the hair rising towards the balloon"],
 'c1-x2':["torch", "A torch.", "A metal torch"],
 'c1-x3':["copperwire", "Copper wires.", "Copper wires inside an electrical cable"],
 'c1-x4':["ammeter", "An ammeter.", "A school laboratory ammeter with a scale in amperes"],
 'c1-x5':["apollolaunch", "Apollo 12 lifts off.", "The Apollo 12 Saturn V rocket lifting off from its launch pad"]}});
