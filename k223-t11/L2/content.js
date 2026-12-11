/* ================= K223 Topic 11 Lesson 2: Parallel circuits, and effective resistance (runs after livekit.js and common.js) ================= */

/* ---------- lamps X and Y in series with a cell (the starter) ---------- */
function seriesXYfig(){var b=card11(460,330),L=60,R=400,T=90,B=230;b+=wp('M'+L+' '+T+'H'+R+'V'+B+'H'+L+'Z')+sym('cell',230,T);
 b+=sym('lamp',210,B)+sym('lamp',330,B)+lbl('Lamp X',210,B+64)+lbl('Lamp Y',330,B+64)+sym('amm',120,B)+lbl('0.40 A',120,B-38);
 return svgN(460,330,'Lamp X and lamp Y joined one after another in a single loop with a cell. An ammeter next to lamp X reads 0.40 A.',b)}

/* ---------- which circuit is in parallel: four circuits ---------- */
function whichParFig(){return fourFig('Four circuits. P: two lamps one after another in a single loop. Q: one lamp and one resistor one after another. R: one lamp. S: two lamps in separate branches.',[
 function(x,y){return miniLoop(x,y,['lamp','lamp'])},
 function(x,y){return miniLoop(x,y,['lamp','res'])},
 function(x,y){return miniLoop(x,y,['lamp'])},
 function(x,y){return miniPar(x,y,null,'lamp','lamp')}])}

/* ---------- lamps in parallel with a cell. mode 'out': lamp Y unscrewed. mode 'i': the currents. mode 'v': the p.d. mode 3: three branches ---------- */
function parXY(mode){var n=mode===3?3:2,L=70,R=390,T=70,ys=n===3?[150,225,300]:[170,290],H=ys[n-1]+40,b=card11(460,H);
 b+=wp('M'+L+' '+T+'H'+R+'V'+ys[n-1]+'H'+L+'Z');ys.slice(0,-1).forEach(function(y){b+=wp('M'+L+' '+y+'H'+R)});
 b+=sym('cell',230,T);
 ys.forEach(function(y,i){var nm='Lamp '+'XYZ'[i];
  if(mode==='out'&&i===1){b+='<rect x="186" y="'+(y-6)+'" width="48" height="12" fill="'+LIGHT+'"/><circle cx="210" cy="'+y+'" r="24" fill="none" stroke="'+INK+'" stroke-width="3" stroke-dasharray="6 6"/>'+lbl('Unscrewed',246,y-14,'start')}
  else b+=sym('lamp',210,y)+lbl(nm,246,y-14,'start')});
 if(mode==='i'){b+=sym('amm',L,120,1)+lbl('0.90 A',L+34,128,'start')+sym('amm',125,ys[0])+lbl('0.60 A',125,ys[0]+58)}
 if(mode==='v')b+=lbl('3.0 V',230,T-42);
 return svgN(460,H,'Lamps joined in separate branches, each branch across the cell.'+(mode==='out'?' Lamp Y has been unscrewed from its holder.':'')+(mode==='i'?' An ammeter next to the cell reads 0.90 A, and an ammeter in the branch of lamp X reads 0.60 A.':'')+(mode==='v'?' The cell has a p.d. of 3.0 V.':''),b)}

/* ---------- the whole circuit of guided calculation 2: P in series with Q and R in parallel ---------- */
function wholeFig(){var b='',L=40,R=360,T=50,M1=115,B=175;
 b+='<rect x="0" y="0" width="400" height="220" rx="16" fill="'+LIGHT+'"/>';
 b+=wp('M'+L+' '+T+'H'+R+'V'+M1+'M'+R+' '+M1+'V'+B+'H'+L+'V'+T)+wp('M180 '+M1+'H'+R)+wp('M180 '+M1+'V'+B);
 b+=sym('battery',200,T)+sym('res',110,B)+sym('res',270,M1)+sym('res',270,B);
 b+=lbl('12 V',238,T-12,'start','t11-sv-s')+lbl('P',110,B+40,'middle','t11-sv-s')+lbl('Q',270,M1-22,'middle','t11-sv-s')+lbl('R',270,B+40,'middle','t11-sv-s');
 return '<svg class="t11-whole" viewBox="0 0 400 220" role="img" aria-label="A 12 V battery connected to resistor P in series with resistors Q and R, which are in parallel with each other.">'+b+'</svg>'}
function CalcFigW(o){var f=CalcFig(o);return function(){return '<div class="t11-wholewrap">'+wholeFig()+f()+'</div>'}}

/* ---------- starter, each question with its picture ---------- */
Staged({id:'st-start2',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From Lesson 1',cue:'Lamps X and Y in series.',fig:seriesXYfig,
  intro:'<p class="stg-p">You learnt this in Lesson 1.</p>',
  type:'choice',task:'c2-st1',q:'Lamps X and Y are connected in series with a cell. The current in lamp X is 0.40 A. What is the current in lamp Y?',
  opts:['0.20 A','0.80 A','0.40 A','0 A'],correct:'0.40 A',
  good:'Yes. In a series circuit, the current at every point is the same.',
  why:{'0.20 A':'The current is not shared between the lamps. In a series circuit, the current at every point is the same.','0.80 A':'The current does not add up along the circuit. In a series circuit, the current at every point is the same.','0 A':'Charge flows all the way round the complete circuit, so the current in lamp Y is not zero.'}},
 {stage:0,kick:'From Lesson 1',cue:'A lamp, lit.',fig:function(){return ph('bulb',{alt:'A lamp with a glowing filament'})},
  type:'text',task:'c2-st2',q:'A second lamp is connected in series with a lamp that is lit by a cell. Explain why the first lamp becomes dimmer. [2]',placeholder:'Adding a lamp in series …, so …',minWords:10,
  model:'Adding a lamp in series increases the effective resistance, so the current decreases. A smaller current flows through the first lamp, so the first lamp becomes dimmer.'}
]});

/* ---------- 11.3 naming a parallel circuit: separate branches. The current and p.d. rules are left for the lab. ---------- */
Staged({id:'st-par',next:'c2-par-lab',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'Four circuits, P, Q, R and S.',fig:whichParFig,
  name:'In a <b>parallel circuit</b>, the components are connected in separate branches, so there is more than one path for the current.',
  type:'choice',task:'c2-p1',q:'Which circuit, P, Q, R or S, shows two lamps connected in parallel with the cell?',
  opts:['P','Q','R','S'],correct:'S',
  good:'Yes. In circuit S the two lamps are in separate branches, so there is more than one path for the current.',
  why:{'P':'In circuit P the two lamps are connected one after another, so there is only one path. That is a series circuit.','Q':'Circuit Q has one lamp and one resistor, connected one after another.','R':'Circuit R has only one lamp. Look for two lamps in separate branches.'}},
 {stage:1,kick:'Use it',cue:'Lamp Y has been unscrewed.',fig:function(){return parXY('out')},
  type:'choice',task:'c2-p2',q:'Lamps X and Y are connected in parallel with a cell. Lamp Y is unscrewed from its holder. Which statement about lamp X is correct?',
  opts:['Lamp X goes off, because the circuit is broken.','Lamp X goes off, because lamp Y is nearer the cell.','Lamp X stays lit, because it has its own path for the current.','Lamp X stays lit, because it now stores the charge.'],correct:'Lamp X stays lit, because it has its own path for the current.',
  good:'Yes. In a parallel circuit, each branch is a separate path for the current. Tell your partner how you knew.',
  why:{'Lamp X goes off, because the circuit is broken.':'Only the branch with lamp Y is broken. Lamp X is in a separate branch, so its branch is still a complete circuit.','Lamp X goes off, because lamp Y is nearer the cell.':'The position of the lamps does not decide this. Each lamp has its own branch across the cell.','Lamp X stays lit, because it now stores the charge.':'A lamp does not store charge. Lamp X stays lit because its branch is still a complete circuit.'}},
 {stage:2,kick:'Explain it',cue:'A wall socket.',fig:function(){return ph('socket',{alt:'A wall socket with three rectangular holes'})},
  type:'text',task:'c2-p3',q:'The sockets in a home are connected in parallel. Suggest one advantage of connecting the sockets in parallel instead of in series. [1]',placeholder:'Each socket …',minWords:8,
  model:'Each socket has its own path for the current, so each appliance can be switched on and off without switching off the others.'}
]});

/* ---------- 11.3 using the parallel rules, after the lab and the key idea ---------- */
Staged({id:'st-paruse',next:'c2-comic-phone',stages:['USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Use it',cue:'The current from the cell, and in lamp X.',fig:function(){return parXY('i')},
  type:'choice',task:'c2-u1',q:'Lamps X and Y are connected in parallel with a cell. The current from the cell is 0.90 A. The current in lamp X is 0.60 A. What is the current in lamp Y?',
  opts:['0.30 A','0.90 A','1.5 A','0.45 A'],correct:'0.30 A',
  good:'Yes. 0.90 − 0.60 = 0.30 A. The sum of the currents in the separate branches is equal to the current from the source.',
  why:{'0.90 A':'0.90 A is the current from the cell. The currents in the two branches add up to 0.90 A.','1.5 A':'You added. The branch currents add up to the current from the cell, so subtract.','0.45 A':'The current divides equally only when the two branches are identical. Subtract: 0.90 − 0.60.'}},
 {stage:0,kick:'Use it',cue:'Two lamps in parallel with a 3.0 V cell.',fig:function(){return parXY('v')},
  type:'choice',task:'c2-u2',q:'Lamps X and Y are connected in parallel with a 3.0 V cell. What is the p.d. across lamp Y?',
  opts:['1.5 V','6.0 V','0 V','3.0 V'],correct:'3.0 V',
  good:'Yes. The p.d. across the separate branches of a parallel circuit is the same, so lamp Y has 3.0 V across it.',
  why:{'1.5 V':'The p.d. is not shared between the branches. The p.d. across the separate branches of a parallel circuit is the same.','6.0 V':'The p.d.s across the branches do not add up. Each branch has the same p.d. as the cell.','0 V':'Lamp Y is in a complete branch across the cell, so there is a p.d. across it.'}},
 {stage:1,kick:'Explain it',cue:'Three lamps in parallel.',fig:function(){return parXY(3)},
  type:'text',task:'c2-u3',q:'A third lamp is connected in parallel with lamps X and Y. Explain what happens to the current from the cell. [2]',placeholder:'The p.d. across each branch … so the current from the cell …',minWords:12,
  model:'The p.d. across each branch stays the same, so the current in lamps X and Y does not change. The current from the cell is the sum of the branch currents, so the current from the cell increases.'}
]});

/* ---------- guided calculation 3, fully guided: two resistors in parallel, then the current ---------- */
var figC3=CalcFig({caption:'Two resistors in parallel with a battery',head:['Quantity','Value'],rows:[['P.d. of the battery','6.0 V'],['Resistor 1','6.0 Ω'],['Resistor 2','3.0 Ω']]});
Staged({id:'st-calc3',next:'c2-calc2',stages:['EFFECTIVE R','CHECK','CURRENT','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The readings, and a calculator.',fig:figC3,
  type:'choice',task:'c2-k1a',q:'Which formula gives the effective resistance R of two resistors in parallel?',opts:['R = R₁ + R₂','1/R = 1/R₁ + 1/R₂','R = R₁ × R₂','1/R = R₁ + R₂'],correct:'1/R = 1/R₁ + 1/R₂',
  good:'Yes. For two resistors in parallel, 1/R = 1/R₁ + 1/R₂.',
  why:{'R = R₁ + R₂':'This formula is for resistors in series. For resistors in parallel, 1/R = 1/R₁ + 1/R₂.','R = R₁ × R₂':'Resistances in parallel are not multiplied. Use 1/R = 1/R₁ + 1/R₂.','1/R = R₁ + R₂':'Each resistance must be turned upside down first. 1/R = 1/R₁ + 1/R₂.'}},
 {stage:0,kick:'Calculate',cue:'Work out 1/R first, then R.',fig:figC3,intro:'<p class="stg-p">1/R = 1/6.0 + 1/3.0</p><p class="stg-p">Hint: After you add the two fractions, what must you do to get R?</p>',
  type:'num',task:'c2-k1b',unit:'Ω',q:'Calculate the effective resistance of the two resistors, in ohms (Ω). [2]',correct:2,
  good:'Yes. 1/R = 1/6.0 + 1/3.0 = 0.50, so R = 1 ÷ 0.50 = 2.0 Ω.',
  wrong:function(x){return Math.abs(x-9)<1e-6?'You added the resistances. That is the formula for series. Use 1/R = 1/6.0 + 1/3.0.':Math.abs(x-0.5)<1e-6?'That is 1/R. Now work out R = 1 ÷ 0.50.':Math.abs(x-18)<1e-6?'You multiplied the resistances. Use 1/R = 1/6.0 + 1/3.0.':'Work out 1/6.0 + 1/3.0, then take 1 ÷ your answer.'}},
 {stage:1,kick:'Check',cue:'Compare R with each resistor.',fig:figC3,
  type:'choice',task:'c2-k1c',q:'The effective resistance of the two resistors is 2.0 Ω. Which statement is correct?',opts:['It is larger than both resistances.','It is between 3.0 Ω and 6.0 Ω.','It is smaller than the smallest resistance, 3.0 Ω.','It is equal to the larger resistance, 6.0 Ω.'],correct:'It is smaller than the smallest resistance, 3.0 Ω.',
  good:'Yes. The effective resistance of resistors in parallel is smaller than the smallest resistance.',
  why:{'It is larger than both resistances.':'2.0 Ω is smaller than 3.0 Ω and 6.0 Ω. Resistors in parallel give a smaller effective resistance.','It is between 3.0 Ω and 6.0 Ω.':'2.0 Ω is smaller than 3.0 Ω. The effective resistance of resistors in parallel is smaller than the smallest resistance.','It is equal to the larger resistance, 6.0 Ω.':'2.0 Ω is not 6.0 Ω. The effective resistance of resistors in parallel is smaller than the smallest resistance.'}},
 {stage:2,kick:'Calculate',cue:'Use the effective resistance.',fig:figC3,intro:'<p class="stg-p">I = V ÷ R = 6.0 ÷ 2.0</p>',
  type:'num',task:'c2-k1d',unit:'A',q:'Calculate the current from the battery, in amperes (A). [2]',correct:3,
  good:'Yes. I = 6.0 ÷ 2.0 = 3.0 A.',
  wrong:function(x){return Math.abs(x-12)<1e-6?'You multiplied. Divide the p.d. by the effective resistance.':Math.abs(x-0.3333)<0.001?'You divided the resistance by the p.d. Divide 6.0 by 2.0.':Math.abs(x-0.6667)<0.001?'You used the effective resistance for series, 9.0 Ω. Use 2.0 Ω.':Math.abs(x-1)<1e-6?'That is the current in the 6.0 Ω resistor only. Use the effective resistance, 2.0 Ω.':Math.abs(x-2)<1e-6?'That is the current in the 3.0 Ω resistor only. Use the effective resistance, 2.0 Ω.':'Divide 6.0 by 2.0.'}},
 {stage:3,kick:'Your turn',cue:'Two 12 Ω resistors in parallel.',fig:CalcFig({caption:'Two identical resistors in parallel',head:['Quantity','Value'],rows:[['Resistor 1','12 Ω'],['Resistor 2','12 Ω']]}),
  type:'num',task:'c2-k1e',unit:'Ω',q:'Two 12 Ω resistors are connected in parallel. Calculate their effective resistance, in ohms (Ω). [2]',correct:6,
  good:'Yes. 1/R = 1/12 + 1/12 = 2/12, so R = 6.0 Ω. Two identical resistors in parallel have half the resistance of one.',
  wrong:function(x){return Math.abs(x-24)<1e-6?'You added the resistances. That is the formula for series.':Math.abs(x-0.16667)<0.001?'That is 1/R. Now work out R = 1 ÷ your answer.':Math.abs(x-144)<1e-6?'You multiplied. Use 1/R = 1/12 + 1/12.':'Work out 1/12 + 1/12, then take 1 ÷ your answer.'}}
]});

/* ---------- guided calculation 4, step names only: a whole circuit ---------- */
var figC4=CalcFigW({caption:'The circuit',head:['Quantity','Value'],rows:[['Battery','12 V'],['P','4.0 Ω'],['Q and R','8.0 Ω each']]});
Staged({id:'st-calc4',next:'c2-vault',stages:['EFFECTIVE R','CURRENT AND P.D.','YOUR TURN'],steps:[
 {stage:0,kick:'Effective resistance',cue:'Q and R are in parallel.',fig:figC4,
  type:'num',task:'c2-k2a',unit:'Ω',q:'Calculate the effective resistance of resistors Q and R, in ohms (Ω). [2]',correct:4,
  good:'Yes. 1/R = 1/8.0 + 1/8.0 = 0.25, so R = 4.0 Ω.',
  wrong:function(x){return Math.abs(x-16)<1e-6?'You added. Q and R are in parallel, so use 1/R = 1/8.0 + 1/8.0.':Math.abs(x-0.25)<1e-6?'That is 1/R. Now work out R = 1 ÷ 0.25.':Math.abs(x-64)<1e-6?'You multiplied. Use 1/R = 1/8.0 + 1/8.0.':'Use 1/R = 1/8.0 + 1/8.0.'}},
 {stage:0,kick:'Effective resistance',cue:'P is in series with Q and R.',fig:figC4,
  type:'num',task:'c2-k2b',unit:'Ω',q:'Calculate the effective resistance of the whole circuit, in ohms (Ω). [1]',correct:8,
  good:'Yes. 4.0 + 4.0 = 8.0 Ω.',
  wrong:function(x){return Math.abs(x-20)<1e-6?'You added 4.0 + 8.0 + 8.0. Q and R are in parallel, so use their effective resistance, 4.0 Ω.':Math.abs(x-4)<1e-6?'Add the 4.0 Ω of resistor P, which is in series with Q and R.':Math.abs(x-2)<1e-6?'Resistor P is in series with Q and R, so add the resistances.':'Add the resistance of P to the effective resistance of Q and R.'}},
 {stage:1,kick:'Current',cue:'Use the effective resistance of the whole circuit.',fig:figC4,
  type:'num',task:'c2-k2c',unit:'A',q:'Calculate the current from the battery, in amperes (A). [2]',correct:1.5,
  good:'Yes. I = V ÷ R = 12 ÷ 8.0 = 1.5 A.',
  wrong:function(x){return Math.abs(x-3)<1e-6?'You used only 4.0 Ω. Use the effective resistance of the whole circuit, 8.0 Ω.':Math.abs(x-0.6)<1e-6?'You used 20 Ω. Use the effective resistance of the whole circuit, 8.0 Ω.':Math.abs(x-96)<1e-6?'You multiplied. Divide the p.d. by the resistance.':Math.abs(x-0.6667)<0.001?'You divided the resistance by the p.d. I = V ÷ R.':'Divide 12 by 8.0.'}},
 {stage:1,kick:'P.d.',cue:'The current in P is 1.5 A.',fig:figC4,
  type:'num',task:'c2-k2d',unit:'V',q:'Calculate the p.d. across resistor P, in volts (V). [2]',correct:6,
  good:'Yes. V = IR = 1.5 × 4.0 = 6.0 V. So the p.d. across Q and R is 12 − 6.0 = 6.0 V.',
  wrong:function(x){return Math.abs(x-12)<1e-6?'12 V is the p.d. across the whole circuit. Use V = IR for resistor P.':Math.abs(x-0.375)<1e-6?'You divided. V = IR = 1.5 × 4.0.':'Use V = IR = 1.5 × 4.0.'}},
 {stage:2,kick:'Your turn',cue:'The p.d. across Q is 6.0 V.',fig:figC4,
  type:'num',task:'c2-k2e',unit:'A',q:'Calculate the current in resistor Q, in amperes (A). [2]',correct:0.75,
  good:'Yes. I = V ÷ R = 6.0 ÷ 8.0 = 0.75 A. The currents in Q and R add up to 1.5 A, the current from the battery.',
  wrong:function(x){return Math.abs(x-1.5)<1e-6?'That is the current from the battery. It divides between Q and R.':Math.abs(x-3)<1e-6?'You used 12 V. The p.d. across P is 6.0 V, so the p.d. across Q is 12 − 6.0 = 6.0 V.':Math.abs(x-1.3333)<0.001?'You divided the resistance by the p.d. I = V ÷ R = 6.0 ÷ 8.0.':'Divide the p.d. across Q, 6.0 V, by 8.0 Ω.'}}
]});

/* ---------- exit ticket: a photo beside each question ---------- */
QuizPhotos({id:'c2-exit',photos:{
 'c2-x1':["toaster", "A toaster.", "A toaster with its heating wires glowing"],
 'c2-x2':["socket", "A wall socket.", "A wall socket with three rectangular holes"],
 'c2-x3':["resistors", "Resistors.", "A row of small resistors with coloured bands"],
 'c2-x4':["batteries", "Cells for a battery.", "Four AA cells lying side by side"],
 'c2-x5':["pearlstreet", "Edison’s workers in 1882.", "An 1882 engraving of workers laying Edison’s electric lines under a New York street"]}});
