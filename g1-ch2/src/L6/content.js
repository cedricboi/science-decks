

/* ================= G1 Chapter 2 Lesson 6: How can we reduce our electricity usage? ================= */
/* Tariff used: 28.59 cents per kW h before GST (SP Group household tariff, fourth quarter of 2026). Update RATE when the 2027 tariff is out. */
var RATE='0.2859';

/* ---------- a sample electricity bill drawn for this lesson, in the layout of the textbook's utility bill (p. 48) ---------- */
function billFig(use,rate,amt,hide){var b='<rect x="0" y="0" width="760" height="420" rx="22" fill="'+LIGHT+'"/><rect x="80" y="24" width="600" height="372" rx="12" fill="#fff" stroke="#15151B" stroke-width="3"/>';
 b+=CK.lab(110,74,'ELECTRICITY BILL: THIS MONTH',{s:26,b:800,a:'start',c:'#15151B'})+'<path d="M110 92H650" stroke="#15151B" stroke-width="2.5"/>';
 [['Usage',use+' kW h'],['Rate','$'+rate+' per kW h'],['Amount',hide?'?':'$'+amt]].forEach(function(r,i){var y=150+i*72;
  b+=CK.lab(110,y,r[0],{s:30,b:700,a:'start',c:'#3E4675'})+CK.lab(650,y,r[1],{s:34,b:800,a:'end',c:(hide&&i===2)?'#D9482B':'#15151B'})+'<path d="M110 '+(y+24)+'H650" stroke="#C9CCDA" stroke-width="1.5"/>'});
 b+=CK.lab(110,372,'Sample bill drawn for this lesson. Gas, water and GST are left out.',{s:18,a:'start',c:'#5B5F73'});
 return svg(420,'A sample electricity bill: usage '+use+' kW h, rate $'+rate+' per kW h, amount '+(hide?'not shown':'$'+amt),b)}

/* ---------- starter ---------- */
Staged({id:'st-start',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From Lesson 5',cue:'A rice cooker.',fig:function(){return ph('ricecooker',{alt:'An electric rice cooker'})},
  intro:'<p class="stg-p">You learnt this in Lesson 5. 1 kW = 1000 W.</p>',
  type:'num',task:'c6-st1',unit:'kW',q:'State the power of a 500 W rice cooker in kilowatts (kW). [1]',correct:0.5,
  good:'Yes. 500 ÷ 1000 = 0.5 kW.',wrong:function(x){return Math.abs(x-500000)<1e-6?'You multiplied. A kilowatt is larger than a watt, so divide by 1000.':Math.abs(x-5)<1e-6?'Check the zeros. 500 ÷ 1000 = 0.5.':'Hint: 1 kW = 1000 W. Divide by 1000.'}},
 {stage:0,kick:'Your view',cue:'A household electricity meter.',fig:function(){return ph('meter',{alt:'A household electricity meter'})},
  type:'text',task:'c6-st2',q:'An electricity bill shows a usage of 411 kW h for the month. A student says the kW h measures how fast the family uses electricity. Explain whether you agree. [2]',placeholder:'I agree / I do not agree, because the kW h …',minWords:10,
  model:'I do not agree. The kilowatt-hour is a unit of electrical energy. It measures how much electrical energy was used, not how fast it was used.'}
]});

/* ---------- 2.5a the kilowatt-hour ---------- */
Staged({id:'st-kwh',next:'c6-calc1',stages:['NAME IT','USE IT'],steps:[
 {stage:0,kick:'Name it',cue:'A water heater, 2 kW, switched on for 5 hours.',fig:function(){return CalcFig({caption:'A water heater',head:['Quantity','Value'],rows:[['Power','2 kW'],['Time used','5 h']]})()},
  name:'Electrical energy can be represented in <b>kilowatt-hours</b> (kW h). Energy (kW h) = power (kW) × time (h).',
  type:'num',task:'c6-kw1',unit:'kW h',q:'A 2 kW water heater is switched on for 5 hours. Calculate the electrical energy it uses, in kilowatt-hours (kW h). [1]',correct:10,
  good:'Yes. 2 kW × 5 h = 10 kW h.',wrong:function(x){return Math.abs(x-0.4)<1e-6||Math.abs(x-2.5)<1e-6?'You divided. Multiply the power in kW by the time in hours.':Math.abs(x-7)<1e-6?'You added. Multiply.':'Multiply 2 by 5.'}},
 {stage:0,kick:'Name it',cue:'The same water heater.',fig:function(){return CalcFig({caption:'A water heater',head:['Quantity','Value'],rows:[['Energy used','10 kW h'],['Cost of 1 kW h','$0.20']]})()},
  name:'Cost = cost of 1 kW h of electrical energy × electrical energy used in kW h.',
  type:'num',task:'c6-kw2',unit:'$',q:'The cost of 1 kW h is $0.20. Calculate the cost of using the water heater for 5 hours, in dollars ($). [1]',correct:2,
  good:'Yes. $0.20 × 10 = $2.00.',wrong:function(x){return Math.abs(x-50)<1e-6?'You divided. Multiply the cost of 1 kW h by the energy used.':'Multiply 0.20 by 10.'}},
 {stage:1,kick:'Use it',cue:'An electricity meter.',fig:function(){return ph('meter',{alt:'A household electricity meter'})},
  type:'choice',task:'c6-kw3',q:'Which quantity is measured in kilowatt-hours (kW h)?',
  opts:['Power','Electrical energy','Current','Voltage'],correct:'Electrical energy',
  good:'Yes. The kilowatt-hour is a unit for larger values of energy, used for households.',
  why:{'Power':'Power is measured in watts or kilowatts. The hour makes it a unit of energy.','Current':'Current is measured in amperes.','Voltage':'Voltage is measured in volts.'}}
]});

/* ---------- guided calculation 1, fully guided: a night of air-conditioning ---------- */
var figC1=CalcFig({caption:'An air-conditioner at night',head:['Quantity','Value'],rows:[['Power','1.2 kW'],['Time used','8 h']]});
Staged({id:'st-calc1',next:'c6-calc2',stages:['ENERGY','COST','YOUR TURN'],steps:[
 {stage:0,kick:'Energy',cue:'The readings, and a calculator.',fig:figC1,intro:'<p class="stg-p">Energy (kW h) = power (kW) × time (h)</p>',
  type:'num',task:'c6-c1a',unit:'kW h',q:'Calculate the electrical energy used by the air-conditioner, in kilowatt-hours (kW h).',correct:9.6,
  good:'Yes. 1.2 × 8 = 9.6 kW h.',wrong:function(x){return Math.abs(x-0.15)<1e-6||Math.abs(x-6.666667)<0.01?'You divided. Multiply the power by the time.':'Key in 1.2, then ×, then 8, then =.'}},
 {stage:1,kick:'Cost',cue:'Key in the numbers on the calculator.',fig:figC1,intro:'<p class="stg-p">Cost = cost of 1 kW h × energy used = '+RATE+' × 9.6</p>',
  type:'num',task:'c6-c1b',unit:'$',q:'1 kW h costs $'+RATE+'. Calculate the cost of the electricity used for one night, to the nearest cent, in dollars ($). [1]',correct:2.74,
  good:'Yes. 0.2859 × 9.6 = 2.74464, so the cost is $2.74.',wrong:function(x){return Math.abs(x-2.74464)<0.001||Math.abs(x-2.745)<0.001?'Round to the nearest cent, two decimal places.':Math.abs(x-2.75)<1e-6?'2.74464 rounds down to 2.74.':x>10?'Multiply the cost of 1 kW h, 0.2859, by the energy, 9.6.':'Key in 0.2859, then ×, then 9.6, then =.'}},
 {stage:2,kick:'Your turn',cue:'A standing fan.',fig:CalcFig({caption:'A standing fan',head:['Quantity','Value'],rows:[['Power','0.05 kW'],['Time used','10 h']]}),
  type:'num',task:'c6-c1c',unit:'kW h',q:'A 0.05 kW fan is switched on for 10 hours. Calculate the electrical energy it uses, in kilowatt-hours (kW h). [1]',correct:0.5,
  good:'Yes. 0.05 × 10 = 0.5 kW h. The fan uses far less energy than the air-conditioner.',wrong:function(x){return Math.abs(x-0.005)<1e-6?'You divided. Multiply.':'Multiply 0.05 by 10.'}}
]});

/* ---------- guided calculation 2, step names only: watts and minutes first ---------- */
var figC2=CalcFig({caption:'A hair dryer',head:['Quantity','Value'],rows:[['Power rating','2000 W'],['Time used','15 minutes']]});
Staged({id:'st-calc2',next:'c6-bill',stages:['UNITS','ENERGY'],steps:[
 {stage:0,kick:'Units',cue:'The readings, and a calculator.',fig:figC2,
  type:'num',task:'c6-c2a',unit:'kW',q:'State the power of the hair dryer in kilowatts (kW).',correct:2,
  good:'Yes. 2000 ÷ 1000 = 2 kW.',wrong:function(x){return Math.abs(x-2000000)<1e-6?'Divide by 1000.':'1 kW = 1000 W.'}},
 {stage:0,kick:'Units',cue:'The readings, and a calculator.',fig:figC2,
  type:'num',task:'c6-c2b',unit:'h',q:'State 15 minutes in hours (h).',correct:0.25,
  good:'Yes. 15 ÷ 60 = 0.25 h.',wrong:function(x){return Math.abs(x-900)<1e-6?'That is seconds. Divide 15 by 60.':Math.abs(x-0.15)<1e-6?'15 minutes is a quarter of an hour. Divide 15 by 60.':'1 h = 60 minutes. Divide 15 by 60.'}},
 {stage:1,kick:'Energy',cue:'Key in the numbers on the calculator.',fig:figC2,
  type:'num',task:'c6-c2c',unit:'kW h',q:'Calculate the electrical energy used by the hair dryer, in kilowatt-hours (kW h). [2]',correct:0.5,
  good:'Yes. 2 kW × 0.25 h = 0.5 kW h.',wrong:function(x){return Math.abs(x-30000)<1e-6?'Use the power in kW and the time in hours.':Math.abs(x-30)<1e-6?'Use the time in hours, 0.25 h.':'Multiply 2 kW by 0.25 h.'}}
]});

/* ---------- reading an electricity bill ---------- */
Staged({id:'st-bill',next:'c6-calc3',stages:['USE IT'],steps:[
 {stage:0,kick:'Use it',cue:'A sample electricity bill.',fig:function(){return billFig('411','0.1922','79.00')},
  name:'An electricity bill shows the <b>electricity usage</b> for the month, in kW h.',
  type:'choice',task:'c6-bi1',q:'What is the electricity usage on this bill?',
  opts:['$79.00','411 kW h','0.1922','411 kW'],correct:'411 kW h',
  good:'Yes. The household used 411 kW h of electrical energy in the month.',
  why:{'$79.00':'That is the amount to pay.','0.1922':'That is the rate, the cost of 1 kW h in dollars.','411 kW':'The usage is energy, so its unit is kW h.'}},
 {stage:0,kick:'Use it',cue:'The same bill.',fig:function(){return billFig('411','0.1922','79.00')},
  type:'choice',task:'c6-bi2',q:'Which calculation gives the amount on this bill?',
  opts:['411 ÷ 0.1922','411 × 0.1922','411 + 0.1922','0.1922 ÷ 411'],correct:'411 × 0.1922',
  good:'Yes. Cost = cost of 1 kW h × energy used = 0.1922 × 411 = $79.00.',
  why:{'411 ÷ 0.1922':'Dividing gives about $2138. Multiply.','411 + 0.1922':'The usage and the rate are multiplied.','0.1922 ÷ 411':'Multiply the rate by the usage.'}}
]});

/* ---------- guided calculation 3: the month's cost from a bill ---------- */
Staged({id:'st-calc3',next:'c6-lab-bill',stages:['CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Calculate',cue:'A bill with the amount covered.',fig:function(){return billFig('300',RATE,'',true)},
  type:'num',task:'c6-c3a',unit:'$',q:'Calculate the amount on this bill, in dollars ($). [1]',correct:85.77,
  good:'Yes. 0.2859 × 300 = $85.77.',wrong:function(x){return x>1000?'You divided. Multiply the rate by the usage.':'Key in 0.2859, then ×, then 300, then =.'}},
 {stage:1,kick:'Your turn',cue:'Another month.',fig:function(){return billFig('400',RATE,'',true)},
  type:'num',task:'c6-c3b',unit:'$',q:'Another month, the usage is 400 kW h at the same rate. Calculate the amount, in dollars ($). [1]',correct:114.36,
  good:'Yes. 0.2859 × 400 = $114.36.',wrong:function(x){return x>1000?'You divided. Multiply the rate by the usage.':'Multiply 0.2859 by 400.'}}
]});

/* ---------- 2.5b reducing wastage ---------- */
Staged({id:'st-waste',next:'c6-lab-bill2',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'HDB flats at night.',fig:function(){return ph('hdbnight',{alt:'HDB flats at night with lit windows'})},
  name:'A large proportion of electricity is generated by burning fossil fuels.',
  type:'choice',task:'c6-wa1',q:'Which statement explains why we should reduce electrical energy wastage?',
  opts:['To make the current in our homes larger','To reduce the cost of electricity and conserve fossil fuels','To increase the voltage of the mains supply','To make appliances heat up faster'],correct:'To reduce the cost of electricity and conserve fossil fuels',
  good:'Yes. To reduce the cost of electricity and conserve fossil fuels, we should reduce electrical energy wastage.',
  why:{'To make the current in our homes larger':'Reducing wastage uses less electrical energy, not a larger current.','To increase the voltage of the mains supply':'The mains voltage stays at 230 V.','To make appliances heat up faster':'Reducing wastage does not change how fast an appliance heats up.'}},
 {stage:1,kick:'Use it',cue:'An energy label with ticks.',fig:function(){return ph('energylabel',{alt:'An energy label with ticks for energy efficiency'})},
  name:'An appliance with more ticks on its <b>energy label</b> has higher energy efficiency.',
  type:'choice',task:'c6-wa2',q:'Two air-conditioners cool a room equally well. Air-conditioner A has 2 ticks and air-conditioner B has 5 ticks. Which statement is correct?',
  opts:['A has higher energy efficiency, so it wastes less.','Both waste the same, because they cool equally well.','B has higher energy efficiency, so it wastes less.','B uses more electrical energy, because it has more ticks.'],correct:'B has higher energy efficiency, so it wastes less.',
  good:'Yes. More ticks means higher energy efficiency, which reduces electrical energy wastage.',
  why:{'A has higher energy efficiency, so it wastes less.':'More ticks means higher energy efficiency. A has fewer ticks.','Both waste the same, because they cool equally well.':'B uses less electrical energy for the same cooling.','B uses more electrical energy, because it has more ticks.':'More ticks means it uses less electrical energy for the same job.'}},
 {stage:2,kick:'Explain it',cue:'A ceiling fan.',fig:function(){return ph('ceilingfan',{alt:'A ceiling fan'})},
  type:'text',task:'c6-wa3',q:'State two ways a family can reduce electrical energy wastage at home. [2]',placeholder:'They can …',minWords:10,
  model:'Reduce the use of electrical appliances, such as switching off fans and lights when leaving a room. Use electrical appliances that use less electrical energy, such as appliances with more ticks on their energy labels.'}
]});

Sorter({id:'c6-sort-app',task:'c6-sort',ask:'Does this reduce electrical energy wastage?',groupLabel:'Reduces wastage or not',next:'sx-c6-key2',countWord:'six',
 bins:[['Reduces','Reduces wastage','uses less electrical energy'],['Does not','Does not reduce it','same or more energy']],
 cards:[['Switching off the fan when you leave the room','Reduces','The fan no longer converts energy when nobody is there.','ceilingfan'],
  ['Buying a 5-tick refrigerator in place of a 2-tick one','Reduces','More ticks means higher energy efficiency.','fridge'],
  ['Leaving the air-conditioner on with the windows open','Does not','The cool air escapes, so the air-conditioner converts more energy.','aircon'],
  ['Hanging clothes to dry in place of using a dryer','Reduces','The clothes dry without converting any electrical energy.','dryingrack'],
  ['Changing old light bulbs to LED light bulbs','Reduces','LED bulbs use less electrical energy for the same light.','ledbulb'],
  ['Leaving the lights on in an empty classroom','Does not','The lights keep converting electrical energy when nobody needs them.','ceilinglights']],
 hint:function(c,f){return 'Not yet. Does this action use less electrical energy, or the same or more?'}});

/* ---------- exit ticket ---------- */
QuizPhotos({id:'c6-exit',photos:{
 'c6-x1':['meter','An electricity meter.','A household electricity meter'],
 'c6-x2':['ricecooker','A rice cooker.','An electric rice cooker'],
 'c6-x3':['energylabel','An energy label.','An energy label with ticks'],
 'c6-x4':['hdbnight','HDB flats at night.','HDB flats at night with lit windows']}});
