

/* ================= G1 Chapter 2 Lesson 5: What does the label on an appliance tell us? ================= */

/* ---------- the textbook's example information label (p. 43), redrawn with no brand. hi: 'v' or 'p' rings that rating ---------- */
function labelFig(hi){var b='<rect x="0" y="0" width="760" height="300" rx="22" fill="'+LIGHT+'"/><rect x="110" y="40" width="540" height="200" rx="10" fill="#fff" stroke="#15151B" stroke-width="3"/>';
 var R=[['MODEL','XXXX',''],['SERIAL NO.','170800296',''],['','230 – 240 V','~ 50 Hz'],['','5.2 A',''],['OUTPUT','1200 W',''],['FREQUENCY','2450 MHz','']];
 R.forEach(function(r,i){var y=72+i*30;b+=CK.lab(140,y,r[0],{a:'start',s:18,b:700,c:'#15151B'})+CK.lab(290,y,r[1],{a:'start',s:20,b:800,c:'#15151B'})+(r[2]?CK.lab(420,y,r[2],{a:'start',s:18,b:700,c:'#15151B'}):'')});
 if(hi==='v')b+='<rect x="282" y="111" width="124" height="30" rx="6" fill="none" stroke="#D9482B" stroke-width="3"/>';
 if(hi==='p')b+='<rect x="282" y="171" width="84" height="30" rx="6" fill="none" stroke="#D9482B" stroke-width="3"/>';
 return svg(300,'An information label from an electrical appliance: model, serial number, 230 to 240 V, 50 Hz, 5.2 A, output 1200 W and frequency 2450 MHz',b)}
function ratingTable(){var b='<rect x="0" y="0" width="760" height="300" rx="22" fill="'+LIGHT+'"/>';
 b+=CK.lab(240,48,'Electrical appliance',{s:20,b:800,c:'#15151B'})+CK.lab(540,48,'Power rating / W',{s:20,b:800,c:'#15151B'})+'<path d="M110 62H650" stroke="#15151B" stroke-width="2.5"/>';
 [['Electric kettle','1800'],['Rice cooker','500'],['Refrigerator','200'],['Microwave oven','800']].forEach(function(r,i){var y=100+i*50;b+=CK.lab(240,y,r[0],{s:21,c:'#15151B'})+CK.lab(540,y,r[1],{s:21,b:800,c:'#15151B'})+'<path d="M110 '+(y+16)+'H650" stroke="#C9CCDA" stroke-width="1.5"/>'});
 return svg(300,'A table of power ratings: electric kettle 1800 W, rice cooker 500 W, refrigerator 200 W, microwave oven 800 W',b)}
function pivFig(){var b=CK.w([[160,60],[350,60]])+CK.w([[410,60],[600,60],[600,220],[410,220]])+CK.w([[350,220],[220,220]])+CK.w([[160,220],[160,180]])+CK.w([[160,120],[160,60]]);
 b+=CK.sym('battery',380,60,'h')+CK.sym('A',160,150,'v')+CK.sym('lamp',380,220,'h',{lit:true})+'<rect x="215" y="214" width="12" height="12" fill="'+LIGHT+'"/>'+CK.w([[220,220],[160,220]]);
 b+=CK.dot(340,220)+CK.dot(420,220)+CK.w([[340,220],[340,280],[350,280]])+CK.w([[410,280],[420,280],[420,220]])+CK.sym('V',380,280,'h');
 b+=CK.lab(120,157,'2 A',{s:20,b:800,c:'#D9482B',a:'end'})+CK.lab(450,287,'12 V',{s:20,b:800,c:'#D9482B',a:'start'});
 return CK.svg(320,'A lamp in a circuit. The ammeter reads 2 A and the voltmeter across the lamp reads 12 V.',b)}

/* ---------- starter ---------- */
Staged({id:'st-start',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From Chapter 1',cue:'An electric kettle.',fig:function(){return ph('kettle',{alt:'An electric kettle'})},
  intro:'<p class="stg-p">You learnt this in Chapter 1.</p>',
  type:'choice',task:'c5-st1',q:'Which is the unit of power?',
  opts:['Joule (J)','Volt (V)','Watt (W)','Ampere (A)'],correct:'Watt (W)',
  good:'Yes. Power is the amount of energy converted in one second, in watts (W).',
  why:{'Joule (J)':'The joule is the unit of energy.','Volt (V)':'The volt is the unit of voltage.','Ampere (A)':'The ampere is the unit of current.'}},
 {stage:0,kick:'Your view',cue:'A rice cooker.',fig:function(){return ph('ricecooker',{alt:'An electric rice cooker'})},
  type:'text',task:'c5-st2',q:'A kettle has a power rating of 1800 W and a rice cooker has a power rating of 500 W. A student says the kettle always uses more electrical energy. Explain whether you agree. [2]',placeholder:'I agree / I do not agree, because …',minWords:10,
  model:'I do not agree. The energy converted also depends on the time used. A rice cooker used for a long time can convert more energy than a kettle used for a short time.'}
]});

/* ---------- 2.4a ratings ---------- */
Staged({id:'st-label',next:'c5-volt',stages:['NAME IT'],steps:[
 {stage:0,kick:'Name it',cue:'An information label on an appliance.',fig:function(){return labelFig()},
  name:'The <b>voltage rating</b> and the <b>power rating</b> of an appliance are found on its information label.',
  type:'choice',task:'c5-la1',q:'Which value on this label is the voltage rating?',
  opts:['5.2 A','230 – 240 V','1200 W','2450 MHz'],correct:'230 – 240 V',
  good:'Yes. The voltage rating is given in volts (V): 230 – 240 V.',
  why:{'5.2 A':'A is the symbol for the ampere, the unit of current.','1200 W':'W is the symbol for the watt. That is the power rating.','2450 MHz':'MHz is a unit of frequency.'}},
 {stage:0,kick:'Name it',cue:'The same label.',fig:function(){return labelFig('v')},
  type:'choice',task:'c5-la2',q:'Which value on this label is the power rating?',
  opts:['230 – 240 V','50 Hz','1200 W','5.2 A'],correct:'1200 W',
  good:'Yes. The power rating is 1200 W, which is 1.2 kW.',
  why:{'230 – 240 V':'That is the voltage rating.','50 Hz':'Hz is a unit of frequency.','5.2 A':'That is a current.'}}
]});

Staged({id:'st-volt',next:'c5-rate',stages:['NAME IT','USE IT'],steps:[
 {stage:0,kick:'Name it',cue:'A hair dryer.',fig:function(){return ph('hairdryer',{alt:'A hair dryer'})},
  name:'The <b>voltage rating</b> tells us the voltage the appliance is designed to be used with.',
  type:'choice',task:'c5-vo1',q:'A hair dryer rated 110 V is plugged into the 230 V mains in Singapore. What happens?',
  opts:['It dries hair twice as fast, safely.','The current through it is too large and may damage it.','The current through it becomes smaller.','Nothing changes, because the plug fits.'],correct:'The current through it is too large and may damage it.',
  good:'Yes. If an appliance is used with a higher voltage, the current passing through it would be too large and may damage it.',
  why:{'It dries hair twice as fast, safely.':'A higher voltage gives a current that is too large. It is not safe.','The current through it becomes smaller.':'A higher voltage gives a larger current, not a smaller one.','Nothing changes, because the plug fits.':'The plug fitting does not change the voltage of the mains supply.'}},
 {stage:1,kick:'Use it',cue:'A travel voltage converter.',fig:function(){return ph('converter',{alt:'A travel voltage converter'})},
  type:'choice',task:'c5-vo2',q:'A traveller brings a rice cooker rated 110 V to Singapore, where the mains supply is 230 V. What must he use?',
  opts:['A transformer that decreases the voltage','A transformer that increases the voltage','A fuse with a higher rating','A variable resistor in parallel'],correct:'A transformer that decreases the voltage',
  good:'Yes. A transformer decreases the voltage from the mains supply so the appliance can be used safely.',
  why:{'A transformer that increases the voltage':'The mains supply is already higher than 110 V.','A fuse with a higher rating':'A fuse does not change the voltage.','A variable resistor in parallel':'A transformer is used to increase or decrease the voltage.'}}
]});

Staged({id:'st-rate',next:'c5-lab-ratings',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'An electric kettle.',fig:function(){return ph('kettle',{alt:'An electric kettle'})},
  name:'A power rating of 1200 W means the appliance converts 1200 J of electrical energy to other forms of energy in one second.',
  type:'num',task:'c5-ra1',unit:'J',q:'An electric kettle has a power rating of 1800 W. State the electrical energy it converts in one second, in joules (J). [1]',correct:1800,
  good:'Yes. 1800 W means 1800 J of electrical energy is converted in one second.',
  wrong:function(x){return Math.abs(x-1.8)<1e-6?'1.8 is the power in kilowatts. In one second the kettle converts 1800 J.':'Hint: A power rating of 1200 W means 1200 J in one second.'}},
 {stage:1,kick:'Use it',cue:'Power ratings of four appliances.',fig:function(){return ratingTable()},
  type:'choice',task:'c5-ra2',q:'Which appliance converts the least electrical energy in one second?',
  opts:['Electric kettle','Rice cooker','Microwave oven','Refrigerator'],correct:'Refrigerator',
  good:'Yes. The refrigerator has the lowest power rating, 200 W, so it converts 200 J in one second.',
  why:{'Electric kettle':'The kettle has the highest power rating, 1800 W.','Rice cooker':'500 W is more than the refrigerator’s power rating.','Microwave oven':'800 W is more than the refrigerator’s power rating.'}},
 {stage:2,kick:'Explain it',cue:'A microwave oven.',fig:function(){return ph('microwave',{alt:'A microwave oven'})},
  type:'text',task:'c5-ra3',q:'A microwave oven has a power rating of 800 W. Explain what this means. [1]',placeholder:'The microwave oven converts …',minWords:8,
  model:'The microwave oven converts 800 J of electrical energy to other forms of energy in one second.'}
]});

/* ---------- 2.4b P = IV ---------- */
Staged({id:'st-piv',next:'c5-lab-bench',stages:['NAME IT','USE IT'],steps:[
 {stage:0,kick:'Name it',cue:'The textbook’s lamp circuit.',fig:function(){return pivFig()},
  name:'Electrical power can be calculated with <b>P = IV</b>: power (W) = current (A) × voltage (V).',
  type:'choice',task:'c5-pi1',q:'Which calculation gives the power of the lamp?',
  opts:['2 A + 12 V','12 V ÷ 2 A','2 A × 12 V','2 A ÷ 12 V'],correct:'2 A × 12 V',
  good:'Yes. P = IV = 2 A × 12 V.',
  why:{'2 A + 12 V':'A current and a voltage are multiplied, not added.','12 V ÷ 2 A':'Power is current multiplied by voltage.','2 A ÷ 12 V':'Power is current multiplied by voltage.'}},
 {stage:1,kick:'Use it',cue:'The same circuit.',fig:function(){return pivFig()},
  type:'num',task:'c5-pi2',unit:'W',q:'Calculate the power of the lamp, in watts (W). [1]',correct:24,
  good:'Yes. P = IV = 2 × 12 = 24 W.',
  wrong:function(x){return Math.abs(x-14)<1e-6?'You added. Multiply the current by the voltage.':Math.abs(x-6)<1e-6?'You divided. Multiply the current by the voltage.':'Multiply 2 by 12.'}}
]});

/* ---------- guided calculation 1, fully guided: power of a lamp ---------- */
var figC1=CalcFig({caption:'A small lamp',head:['Quantity','Value'],rows:[['Current','0.50 A'],['Voltage','6.0 V']]});
Staged({id:'st-calc1',next:'c5-calc2',stages:['FORMULA','VALUES','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The readings, and a calculator.',fig:figC1,intro:'<p class="stg-p">Hint: power = current × voltage</p>',
  type:'choice',task:'c5-c1a',q:'Which formula is used to calculate the power of the lamp?',opts:['P = I + V','P = V ÷ I','P = IV','P = I ÷ V'],correct:'P = IV',
  good:'Yes. P = IV.',why:{'P = I + V':'Current and voltage are multiplied.','P = V ÷ I':'Current and voltage are multiplied.','P = I ÷ V':'Current and voltage are multiplied.'}},
 {stage:1,kick:'Values',cue:'The current is in the table.',fig:figC1,
  type:'num',task:'c5-c1b',unit:'A',q:'State the current passing through the lamp, in amperes (A).',correct:0.5,
  good:'Yes. I = 0.50 A.',wrong:function(x){return Math.abs(x-6)<1e-6?'That is the voltage. Read the first row.':'Read the first row of the table.'}},
 {stage:1,kick:'Values',cue:'The voltage is in the table.',fig:figC1,
  type:'num',task:'c5-c1c',unit:'V',q:'State the voltage across the lamp, in volts (V).',correct:6,
  good:'Yes. V = 6.0 V.',wrong:function(x){return Math.abs(x-0.5)<1e-6?'That is the current. Read the second row.':'Read the second row of the table.'}},
 {stage:2,kick:'Calculate',cue:'Key in the numbers on the calculator.',fig:figC1,intro:'<p class="stg-p">P = IV = 0.50 × 6.0</p>',
  type:'num',task:'c5-c1d',unit:'W',q:'Calculate the power of the lamp, in watts (W). [1]',correct:3,
  good:'Yes. 0.50 × 6.0 = 3.0 W.',wrong:function(x){return Math.abs(x-12)<1e-6?'You divided. Multiply the current by the voltage.':Math.abs(x-6.5)<1e-6?'You added. Multiply.':'Key in 0.5, then ×, then 6, then =.'}},
 {stage:3,kick:'Your turn',cue:'A car headlamp.',fig:CalcFig({caption:'A car headlamp',head:['Quantity','Value'],rows:[['Current','1.5 A'],['Voltage','12 V']]}),
  type:'num',task:'c5-c1e',unit:'W',q:'A car headlamp has a current of 1.5 A and a voltage of 12 V across it. Calculate its power, in watts (W). [1]',correct:18,
  good:'Yes. 1.5 × 12 = 18 W.',wrong:function(x){return Math.abs(x-8)<1e-6?'You divided. Multiply.':'Multiply the current by the voltage.'}}
]});

/* ---------- guided calculation 2, step names only: current from the power rating ---------- */
var figC2=CalcFig({caption:'A toaster in Singapore',head:['Quantity','Value'],rows:[['Power rating','920 W'],['Mains voltage','230 V']]});
Staged({id:'st-calc2',next:'c5-calc3',stages:['FORMULA','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The ratings, and a calculator.',fig:figC2,
  type:'choice',task:'c5-c2a',q:'P = IV. Which formula gives the current?',opts:['I = P × V','I = V ÷ P','I = P ÷ V','I = P − V'],correct:'I = P ÷ V',
  good:'Yes. P = IV, so I = P ÷ V.',why:{'I = P × V':'Multiplying gives a very large number. Divide the power by the voltage.','I = V ÷ P':'This is upside down. Divide the power by the voltage.','I = P − V':'A power and a voltage cannot be subtracted.'}},
 {stage:1,kick:'Calculate',cue:'Key in the numbers on the calculator.',fig:figC2,
  type:'num',task:'c5-c2b',unit:'A',q:'Calculate the current passing through the toaster, in amperes (A). [1]',correct:4,
  good:'Yes. 920 ÷ 230 = 4.0 A.',wrong:function(x){return x>1000?'You multiplied. Divide the power by the voltage.':x<1?'You divided the voltage by the power. Divide the power by the voltage.':'Key in 920, then ÷, then 230, then =.'}},
 {stage:2,kick:'Your turn',cue:'An electric kettle.',fig:CalcFig({caption:'An electric kettle',head:['Quantity','Value'],rows:[['Power rating','2300 W'],['Mains voltage','230 V']]}),
  type:'num',task:'c5-c2c',unit:'A',q:'An electric kettle has a power rating of 2300 W and is used with the 230 V mains. Calculate the current passing through it, in amperes (A). [1]',correct:10,
  good:'Yes. 2300 ÷ 230 = 10 A.',wrong:function(x){return x>1000?'You multiplied. Divide the power by the voltage.':'Divide the power by the voltage.'}}
]});

/* ---------- guided calculation 3: energy converted, E = P × t (from Chapter 1) ---------- */
var figC3=CalcFig({caption:'A table fan',head:['Quantity','Value'],rows:[['Power rating','75 W'],['Time switched on','4 minutes']]});
Staged({id:'st-calc3',next:'c5-comic-joule',stages:['TIME','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Time',cue:'The readings, and a calculator.',fig:figC3,intro:'<p class="stg-p">You learnt in Chapter 1 that energy = power × time, with the time in seconds.</p>',
  type:'num',task:'c5-c3a',unit:'s',q:'State 4 minutes in seconds (s).',correct:240,
  good:'Yes. 4 × 60 = 240 s.',wrong:function(x){return Math.abs(x-4)<1e-6?'Change the minutes into seconds. 1 minute = 60 s.':'1 minute = 60 s. Multiply 4 by 60.'}},
 {stage:1,kick:'Calculate',cue:'Key in the numbers on the calculator.',fig:figC3,
  type:'num',task:'c5-c3b',unit:'J',q:'Calculate the electrical energy converted by the fan in 4 minutes, in joules (J). [2]',correct:18000,
  good:'Yes. E = P × t = 75 × 240 = 18 000 J.',wrong:function(x){return Math.abs(x-300)<1e-6?'You used 4 minutes. Use 240 s.':'Multiply the power, 75 W, by the time, 240 s.'}},
 {stage:2,kick:'Your turn',cue:'A hair dryer.',fig:CalcFig({caption:'A hair dryer',head:['Quantity','Value'],rows:[['Power rating','1500 W'],['Time switched on','2 minutes']]}),
  type:'num',task:'c5-c3c',unit:'J',q:'A 1500 W hair dryer is switched on for 2 minutes. Calculate the electrical energy it converts, in joules (J). [2]',correct:180000,
  good:'Yes. 1500 × 120 = 180 000 J.',wrong:function(x){return Math.abs(x-3000)<1e-6?'Change 2 minutes into 120 s first.':'Change 2 minutes into seconds, then multiply by 1500 W.'}}
]});

/* ---------- exit ticket ---------- */
QuizPhotos({id:'c5-exit',photos:{
 'c5-x1':['ratingplate','An information label.','The information label on an electrical appliance'],
 'c5-x2':['hairdryer','A hair dryer.','A hair dryer'],
 'c5-x3':['ledbulb','An LED light bulb.','An LED light bulb'],
 'c5-x4':['apollo13','Apollo 13.','The damaged service module of Apollo 13']}});
