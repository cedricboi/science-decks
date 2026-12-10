

/* ================= G1 Chapter 2 Lesson 4: Why are our homes wired in parallel? ================= */

/* ---------- the textbook's figure (p. 41): identical resistors added in series and in parallel. Only the resistors, no values. ---------- */
function resRow(x,y,k){var b=CK.w([[x,y],[x+20,y]])+CK.w([[x+20+k*60,y],[x+40+k*60,y]]);for(var i=0;i<k;i++)b+=CK.sym('res',x+50+i*60,y,'h');return b}
function resPar(x,y,k){var b='',h=50,top=y-(k-1)*h/2;b+=CK.w([[x,y],[x+20,y]])+CK.w([[x+100,y],[x+120,y]])+CK.w([[x+20,top],[x+20,top+(k-1)*h]])+CK.w([[x+100,top],[x+100,top+(k-1)*h]]);
 for(var i=0;i<k;i++){var yy=top+i*h;b+=CK.w([[x+20,yy],[x+30,yy]])+CK.w([[x+90,yy],[x+100,yy]])+CK.sym('res',x+60,yy,'h');if(k>1){b+=CK.dot(x+20,top+i*h)+CK.dot(x+100,top+i*h)}}return b}
function effFig(side){var b='';
 if(side==='both'){b+=CK.lab(190,40,'Series',{s:22,b:800,c:'#15151B'})+CK.lab(570,40,'Parallel',{s:22,b:800,c:'#15151B'});
  [1,2,3].forEach(function(k,i){var y=100+i*110;b+=CK.lab(30,y+7,k+'',{s:20,b:800,a:'start',c:'#3E4675'})+resRow(70,y,k)+resPar(510,y,k)});
  return CK.svg(420,'Identical resistors added one at a time: one, two and three in series on the left, and one, two and three in parallel on the right',b)}
 var g='';[1,2,3].forEach(function(k,i){var y=side==='ser'?40+i*70:40+i*85;g+=CK.lab(0,y+7,k+'',{s:18,b:800,a:'start',c:'#3E4675'})+(side==='ser'?resRow(30,y,k):resPar(60,y,k))});
 b+=CK.lab(380,40,side==='ser'?'One more resistor in series each time':'One more resistor in parallel each time',{s:22,b:800,c:'#15151B'});
 b+='<g transform="translate('+(side==='ser'?130:240)+' 60) scale(1.6)">'+g+'</g>';
 return CK.svg(470,side==='ser'?'One, two and three identical resistors connected in series':'One, two and three identical resistors connected in parallel',b)}

/* ---------- starter ---------- */
Staged({id:'st-start',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From Lesson 3',cue:'Two lamps lit in parallel.',fig:function(){return ph('twolamps',{alt:'Two small lamps lit in a circuit'})},
  intro:'<p class="stg-p">You learnt this in Lesson 3.</p>',
  type:'choice',task:'c4-st1',q:'Two lamps are connected in parallel to a 3.0 V battery. Which statement about the voltage across the lamps is correct?',
  opts:['Each lamp has 1.5 V across it.','Each lamp has 3.0 V across it.','The first lamp has 3.0 V and the second has 0 V.','Each lamp has 6.0 V across it.'],correct:'Each lamp has 3.0 V across it.',
  good:'Yes. The voltage is the same across the separate branches of a parallel circuit.',
  why:{'Each lamp has 1.5 V across it.':'The voltage is shared between lamps in series, not in parallel.','The first lamp has 3.0 V and the second has 0 V.':'Both branches are connected across the battery.','Each lamp has 6.0 V across it.':'The branch voltages are not added up.'}},
 {stage:0,kick:'Your view',cue:'Ceiling lights in a classroom.',fig:function(){return ph('ceilinglights',{alt:'Rows of ceiling lights in a classroom'})},
  type:'text',task:'c4-st2',q:'Suggest one problem if all the lamps in your classroom were connected in series. [1]',placeholder:'If one lamp …',minWords:6,
  model:'If one lamp breaks or is switched off, the circuit is opened and every other lamp goes out.'}
]});

/* ---------- 2.3c effective resistance ---------- */
Staged({id:'st-eff',next:'c4-lab-eff',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'Identical resistors added in series.',fig:function(){return effFig('ser')},
  name:'<b>Effective resistance</b> is the resistance across all the electrical components in a circuit.',
  type:'choice',task:'c4-ef1',q:'One more identical resistor is connected in series. What happens to the effective resistance?',
  opts:['It decreases.','It stays the same.','It increases.','It becomes zero.'],correct:'It increases.',
  good:'Yes. When the number of resistors connected in series increases, the effective resistance increases.',
  why:{'It decreases.':'That happens in parallel. In series, the current must pass through every resistor.','It stays the same.':'The current must now pass through one more resistor.','It becomes zero.':'Adding a resistor cannot remove all the resistance.'}},
 {stage:0,kick:'Name it',cue:'Identical resistors added in parallel.',fig:function(){return effFig('par')},
  type:'choice',task:'c4-ef2',q:'One more identical resistor is connected in parallel. What happens to the effective resistance?',
  opts:['It increases.','It decreases.','It stays the same.','It doubles.'],correct:'It decreases.',
  good:'Yes. When the number of resistors connected in parallel increases, the effective resistance decreases.',
  why:{'It increases.':'That happens in series. Each new branch gives the current another path.','It stays the same.':'Each new branch gives the current another path.','It doubles.':'Doubling happens when a second identical resistor is added in series.'}},
 {stage:1,kick:'Use it',cue:'All six arrangements.',fig:function(){return effFig('both')},
  type:'choice',task:'c4-ef3',q:'Which arrangement of identical resistors has the lowest effective resistance?',
  opts:['Three resistors in series','One resistor alone','Two resistors in series','Three resistors in parallel'],correct:'Three resistors in parallel',
  good:'Yes. The more resistors connected in parallel, the lower the effective resistance.',
  why:{'Three resistors in series':'This has the highest effective resistance.','One resistor alone':'Adding resistors in parallel lowers the effective resistance below that of one resistor.','Two resistors in series':'Resistors in series increase the effective resistance.'}},
 {stage:2,kick:'Explain it',cue:'A multimeter.',fig:function(){return ph('multimeter',{alt:'A digital multimeter with its knob, display and ports'})},
  type:'text',task:'c4-ef4',q:'More identical resistors are connected in parallel to a battery. Explain why the current through the battery increases. [2]',placeholder:'When more resistors are connected in parallel …',minWords:10,
  model:'When the number of resistors connected in parallel increases, the effective resistance decreases. The lower the resistance in a circuit, the higher the current, so the current through the battery increases.'}
]});

/* ---------- 2.3d circuits at home ---------- */
Staged({id:'st-home',next:'c4-lab-flat',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'Inside a torch.',fig:function(){return ph('torchcut',{alt:'A torch taken apart, showing its cells, switch and lamp'})},
  name:'Some electrical devices are connected in series, such as the cells, switch and lamp in a torch.',
  type:'choice',task:'c4-ho1',q:'The cells, switch and lamp of a torch are connected in a single path. One cell is taken out. What happens to the lamp?',
  opts:['It stays lit, because the other cell still works.','It goes out, because the circuit is opened.','It becomes brighter, because there is less resistance.','It stays lit, because the switch is closed.'],correct:'It goes out, because the circuit is opened.',
  good:'Yes. There is only one path in a series circuit. Taking out a cell opens the circuit.',
  why:{'It stays lit, because the other cell still works.':'The cells are in the same single path. A gap opens the whole circuit.','It becomes brighter, because there is less resistance.':'No current passes in an open circuit.','It stays lit, because the switch is closed.':'The gap left by the cell opens the circuit.'}},
 {stage:1,kick:'Use it',cue:'A kitchen with a kettle and a rice cooker.',fig:function(){return ph('kitchen',{alt:'A home kitchen with a kettle and a rice cooker on the counter'})},
  name:'Household appliances are usually connected in <b>parallel</b>.',
  type:'choice',task:'c4-ho2',q:'In a kitchen, the kettle is switched off. What happens to the rice cooker and the refrigerator?',
  opts:['They switch off too, because the circuit is opened.','They keep working, because each is on its own path.','They work harder, because more current is left for them.','They keep working, because the kettle was in series with them.'],correct:'They keep working, because each is on its own path.',
  good:'Yes. Each appliance is on its own branch, so it can be switched on and off individually.',
  why:{'They switch off too, because the circuit is opened.':'That would happen in a series circuit. Homes are wired in parallel.','They work harder, because more current is left for them.':'Each branch has the full mains voltage whatever the others do.','They keep working, because the kettle was in series with them.':'In series, switching off the kettle would open the circuit.'}},
 {stage:1,kick:'Use it',cue:'A refrigerator.',fig:function(){return ph('fridge',{alt:'A household refrigerator'})},
  type:'choice',task:'c4-ho3',q:'The refrigerator in a flat becomes faulty and stops working. Why do the other appliances keep working?',
  opts:['The refrigerator is in series with them.','The other appliances have their own cells.','Each appliance is on a separate branch.','The fuse makes the other appliances work.'],correct:'Each appliance is on a separate branch.',
  good:'Yes. When one household appliance is faulty, the other household appliances are not affected.',
  why:{'The refrigerator is in series with them.':'In series, a faulty refrigerator would open the circuit for every appliance.','The other appliances have their own cells.':'Household appliances use the mains supply, not cells.','The fuse makes the other appliances work.':'A fuse breaks a circuit when the current is too large. It does not keep appliances working.'}},
 {stage:2,kick:'Explain it',cue:'Light switches on a wall.',fig:function(){return ph('switches',{alt:'Light switches on a wall'})},
  type:'text',task:'c4-ho4',q:'Explain two advantages of connecting household appliances in parallel. [2]',placeholder:'Each appliance can … When one appliance …',minWords:12,
  model:'Each appliance can be switched on and off individually. When one appliance is faulty, the other appliances are not affected.'}
]});

/* ---------- exit ticket ---------- */
QuizPhotos({id:'c4-exit',photos:{
 'c4-x1':['resistor','Identical resistors.','A fixed resistor with coloured bands'],
 'c4-x2':['ricecooker','A rice cooker.','An electric rice cooker'],
 'c4-x3':['torch','A torch.','A torch switched on'],
 'c4-x4':['pearlstreet','Pearl Street, 1882.','An old illustration of the Pearl Street power station']}});
