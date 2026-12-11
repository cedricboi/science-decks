/* ================= K326 Chapter 2 Lesson 2: How do we measure how quickly velocity changes? (runs after livekit.js, common.js and graphs.js) ================= */

function ladder(){return GR.table('A car starting from rest, acceleration 5 m/s²',['Time / s','Velocity / (m/s)'],[['0','0'],['1','5'],['2','10'],['3','?']])}
function carsPQ(){return GR.table('Velocities of cars P and Q, every second',['Time / s','Car P / (m/s)','Car Q / (m/s)'],[['0','0','0'],['1','4','6'],['2','8','10'],['3','12','12'],['4','16','13']])}
function sprinter(){return GR.table('A sprinter after the starting gun',['Time / s','Velocity / (m/s)'],[['0','0'],['1','6'],['2','9'],['3','10']])}
function dirs(){return GR.track({min:0,max:10,h:330,places:[],
 legs:[{from:1,to:5,t:'velocity',row:3},{from:6,to:9,t:'acceleration',row:3,c:'#2E8B57'},{from:1,to:5,t:'velocity',row:1},{from:9,to:6,t:'acceleration',row:1,c:'#C2410C'}],
 arrows:[{x:5,y:28,t:'Speeding up: same direction',s:22},{x:5,y:144,t:'Slowing down: opposite directions',s:22},{x:9.4,y:290,t:'right (+)',s:20}],
 alt:'Right is positive. Speeding up: the velocity and the acceleration both point right. Slowing down: the velocity points right and the acceleration points left'})}

/* ---------- starter ---------- */
Staged({id:'st-start',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From Lesson 1',cue:'A public bus.',fig:function(){return ph('sbsbus',{alt:'A public bus at a bus stop'})},
  intro:'<p class="stg-p">You learnt this in Lesson 1.</p>',
  type:'choice',task:'m2-st1',obj:'LOa',q:'A bus moves due north at 15 m/s. It then turns and moves due east at 15 m/s. Which statement is correct?',
  opts:['Its speed and its velocity both change.','Its speed changes but its velocity stays the same.','Its velocity changes but its speed stays the same.','Neither its speed nor its velocity changes.'],correct:'Its velocity changes but its speed stays the same.',
  good:'Yes. The speed stays at 15 m/s, but the direction changes, so the velocity changes.',
  why:{'Its speed and its velocity both change.':'The bus moves at 15 m/s before and after the turn. Does its speed change?','Its speed changes but its velocity stays the same.':'The speed stays at 15 m/s. Which quantity has a direction?','Neither its speed nor its velocity changes.':'The bus changes direction. Which quantity has a direction?'}},
 {stage:0,kick:'Your view',cue:'A drag racing car.',fig:function(){return ph('dragster',{alt:'A drag racing car at the start line'})},
  type:'text',task:'m2-st2',obj:'LOc',q:'Suggest what is meant when we say that a car "accelerates". [1]',placeholder:'When a car accelerates, …',minWords:5,
  model:'The velocity of the car changes, for example the car speeds up.'}
]});

/* ---------- 2.3 acceleration ---------- */
Staged({id:'st-acc',next:'m2-lab-accel',stages:['NAME IT','USE IT'],steps:[
 {stage:0,kick:'Name it',cue:'A drag racing car at the start.',fig:function(){return ph('dragster',{alt:'A drag racing car at the start line'})},
  name:'<b>Acceleration</b> is the rate of change of velocity. Acceleration is a vector quantity.',
  type:'choice',task:'m2-a1',obj:'LOc',q:'Which of these cars has an acceleration?',
  opts:['A car parked by the road','A car moving at a constant 100 km/h on a straight road','A car speeding up from 0 km/h to 60 km/h','A car moving at a constant 30 km/h on a straight road'],correct:'A car speeding up from 0 km/h to 60 km/h',
  good:'Yes. The velocity of this car changes, so it has an acceleration.',
  why:{'A car parked by the road':'The parked car has a velocity of 0 that does not change. Does it accelerate?','A car moving at a constant 100 km/h on a straight road':'This car is fast, but does its velocity change?','A car moving at a constant 30 km/h on a straight road':'Does the velocity of this car change?'}},
 {stage:0,kick:'Name it',cue:'The speedometer shows the velocity.',fig:function(){return ph('speedometer',{alt:'The speedometer of a car'})},
  name:'a = (v − u) ÷ t, where a is the acceleration, v is the final velocity, u is the initial velocity and t is the time taken.',
  type:'choice',task:'m2-a2',obj:'LOc',q:'What is the SI unit of acceleration?',opts:['m/s','m/s²','m','s/m²'],correct:'m/s²',
  good:'Yes. A change in velocity in m/s divided by a time in s gives m/s², the metre per second squared.',
  why:{'m/s':'m/s is the unit of velocity. Divide it by a time in seconds.','m':'m is the unit of length.','s/m²':'Divide the unit of velocity, m/s, by the unit of time, s.'}},
 {stage:0,kick:'Name it',cue:'The velocity every second.',fig:ladder,
  name:'An acceleration of 5 m/s² means that the velocity increases by 5 m/s every second.',
  type:'num',task:'m2-a3',unit:'m/s',obj:'LOc',q:'A car starts from rest and has an acceleration of 5 m/s². State the velocity of the car after 3 s, in metres per second (m/s).',correct:15,
  good:'Yes. The velocity increases by 5 m/s every second: 0, 5, 10, 15 m/s.',
  wrong:function(x){return Math.abs(x-5)<1e-6?'5 m/s is the increase in one second. How much after 3 s?':Math.abs(x-3)<1e-6?'3 is the time. The velocity goes up by 5 m/s every second.':'Add 5 m/s for every second: 0, 5, 10, …'}},
 {stage:1,kick:'Use it',cue:'A straight expressway.',fig:function(){return ph('expressway',{alt:'Cars moving on a straight expressway'})},
  type:'choice',task:'m2-a4',obj:'LOc',q:'A car moves along a straight expressway at a constant velocity of 30 m/s. What is the acceleration of the car?',opts:['30 m/s²','0 m/s²','10 m/s²','300 m/s²'],correct:'0 m/s²',
  good:'Yes. The velocity does not change, so the acceleration is 0 m/s². A fast car is not always accelerating. Tell your partner how you knew.',
  why:{'30 m/s²':'30 m/s is the velocity. Is the velocity changing?','10 m/s²':'Acceleration is the rate of change of velocity. How much does the velocity change each second?','300 m/s²':'Is the velocity changing at all?'}},
 {stage:1,kick:'Use it',cue:'Cars P and Q, every second.',fig:carsPQ,
  name:'When the velocity changes by the same amount every second, the acceleration is <b>uniform</b>. When it changes by different amounts every second, the acceleration is <b>non-uniform</b>.',
  type:'choice',task:'m2-a5',obj:'LOd',q:'The table shows the velocities of cars P and Q every second. Which statement is correct?',
  opts:['Both cars have a uniform acceleration.','Car P has a uniform acceleration and car Q has a non-uniform acceleration.','Car P has a non-uniform acceleration and car Q has a uniform acceleration.','Neither car is accelerating.'],correct:'Car P has a uniform acceleration and car Q has a non-uniform acceleration.',
  good:'Yes. The velocity of car P increases by 4 m/s every second. The velocity of car Q increases by different amounts every second.',
  why:{'Both cars have a uniform acceleration.':'Look at how much the velocity of car Q increases each second. Is it the same every second?','Car P has a non-uniform acceleration and car Q has a uniform acceleration.':'Car P gains 4 m/s every second. Is that the same amount each second?','Neither car is accelerating.':'Both velocities change. What does a changing velocity mean?'}},
 {stage:1,kick:'Use it',cue:'Car Q, every second.',fig:carsPQ,
  type:'text',task:'m2-a6',obj:'LOd',q:'Using the table, explain how you can tell that car Q has a non-uniform acceleration. [1]',placeholder:'The velocity of car Q …',minWords:8,
  model:'The velocity of car Q increases by different amounts every second (6, 4, 2 and 1 m/s), so its acceleration is non-uniform.'}
]});

/* ---------- guided calculation 1: acceleration (notes Examples 8 and 9) ---------- */
var figTrain=CalcFig({caption:'An MRT train leaves a station',head:['Quantity','Value'],rows:[['Final velocity','20 m/s'],['Time taken','25 s']]});
Staged({id:'st-calc1',next:'m2-comic-rev',stages:['FORMULA','VALUES','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The readings, and a calculator.',fig:figTrain,
  type:'choice',task:'m2-c1',obj:'LOc',q:'Which formula is used to calculate the acceleration of the train?',opts:['a = (v − u) ÷ t','a = (u − v) ÷ t','a = (v − u) × t','a = t ÷ (v − u)'],correct:'a = (v − u) ÷ t',
  good:'Yes. a = (v − u) ÷ t.',why:{'a = (u − v) ÷ t':'The change in velocity is the final velocity minus the initial velocity.','a = (v − u) × t':'Acceleration is the change in velocity per unit time, so divide by the time.','a = t ÷ (v − u)':'This is upside down. Divide the change in velocity by the time.'}},
 {stage:1,kick:'Values',cue:'The train starts from rest.',fig:figTrain,
  type:'num',task:'m2-c2',unit:'m/s',obj:'LOc',q:'State the initial velocity u of the train, in metres per second (m/s).',correct:0,
  good:'Yes. "From rest" means u = 0 m/s.',wrong:function(x){return Math.abs(x-20)<1e-6?'That is the final velocity. What does "from rest" tell you about the start?':'"From rest" means the train is not moving at the start.'}},
 {stage:1,kick:'Values',cue:'The final velocity is in the table.',fig:figTrain,
  type:'num',task:'m2-c3',unit:'m/s',obj:'LOc',q:'State the final velocity v of the train, in metres per second (m/s).',correct:20,
  good:'Yes. v = 20 m/s.',wrong:function(x){return Math.abs(x-25)<1e-6?'25 is the time in seconds. Read the second row.':'Read the second row of the table.'}},
 {stage:2,kick:'Calculate',cue:'Key in the numbers on the calculator.',fig:figTrain,intro:'<p class="stg-p">a = (20 − 0) ÷ 25</p>',
  type:'num',task:'m2-c4',unit:'m/s²',obj:'LOc',q:'Calculate the acceleration of the train, in metres per second squared (m/s²). [2]',correct:0.8,
  good:'Yes. a = (20 − 0) ÷ 25 = 0.80 m/s².',wrong:function(x){return Math.abs(x-1.25)<0.01?'You divided the time by the velocity. Divide 20 by 25.':Math.abs(x-500)<1e-6?'You multiplied. Divide the change in velocity by the time.':'Key in 20, then ÷, then 25, then =.'}},
 {stage:3,kick:'Your turn',cue:'A cyclist speeds up.',fig:CalcFig({caption:'A cyclist speeds up',head:['Quantity','Value'],rows:[['Velocity','5.0 m/s, then 12 m/s'],['Time taken','6.0 s']]}),
  type:'num',task:'m2-c5',unit:'m/s²',obj:'LOc',q:'A cyclist speeds up from 5.0 m/s to 12 m/s in 6.0 s. Calculate her acceleration, in metres per second squared (m/s²). Give your answer to 2 significant figures. [2]',correct:1.2,
  good:'Yes. a = (12 − 5.0) ÷ 6.0 = 1.2 m/s².',wrong:function(x){return Math.abs(x-1.1667)<0.01?'Give your answer to 2 significant figures.':Math.abs(x-2)<1e-6?'Subtract the initial velocity first: 12 − 5.0 = 7.0 m/s.':Math.abs(x-2.83)<0.01?'Subtract the velocities, do not add them.':'a = (12 − 5.0) ÷ 6.0'}}
]});

/* ---------- 2.4 negative acceleration ---------- */
Staged({id:'st-neg',next:'m2-calc2',stages:['NAME IT','USE IT'],steps:[
 {stage:0,kick:'Name it',cue:'A red traffic light.',fig:function(){return ph('trafficlight',{alt:'A red traffic light at a road junction'})},
  name:'When an object slows down, its acceleration is negative. We say that the object is <b>decelerating</b>.',
  type:'num',task:'m2-n1',unit:'m/s²',obj:'LOc',q:'A bus travelling at 15 m/s stops at a traffic light in 5.0 s. Calculate the acceleration of the bus, in metres per second squared (m/s²). [2]',correct:-3,
  good:'Yes. a = (0 − 15) ÷ 5.0 = −3.0 m/s². The bus decelerates at 3.0 m/s².',
  wrong:function(x){return Math.abs(x-3)<1e-6?'The bus slows down, so v − u is negative: 0 − 15 = −15. What sign does the acceleration have?':Math.abs(x+0.333)<0.01?'You divided the time by the velocity. Divide −15 by 5.0.':'a = (0 − 15) ÷ 5.0'}},
 {stage:0,kick:'Name it',cue:'The bus slows down.',fig:function(){return ph('sbsbus',{alt:'A public bus at a bus stop'})},
  type:'choice',task:'m2-n2',obj:'LOc',q:'The acceleration of the bus is −3.0 m/s². Which statement describes the motion of the bus?',
  opts:['It moves backwards at 3.0 m/s.','It slows down by 3.0 m/s every second.','It speeds up by 3.0 m/s every second.','It is at rest.'],correct:'It slows down by 3.0 m/s every second.',
  good:'Yes. The velocity of the bus decreases by 3.0 m/s every second until the bus stops.',
  why:{'It moves backwards at 3.0 m/s.':'−3.0 m/s² is an acceleration, not a velocity. The bus still moves forwards.','It speeds up by 3.0 m/s every second.':'What does the minus sign tell you about the change in velocity?','It is at rest.':'The bus is moving while it slows down. What happens to its velocity every second?'}},
 {stage:0,kick:'Name it',cue:'Right is positive.',fig:dirs,
  name:'When an object speeds up, its velocity and its acceleration are in the same direction. When it slows down, they are in opposite directions.',
  type:'choice',task:'m2-n3',obj:'LOc',q:'A car moves to the right and slows down. Taking right as positive, in which direction is the acceleration of the car?',
  opts:['To the right, the same direction as its velocity','To the left, the opposite direction to its velocity','Upwards, away from the road','It has no direction, because the car is slowing down'],correct:'To the left, the opposite direction to its velocity',
  good:'Yes. The car slows down, so its acceleration is in the opposite direction to its velocity. Its acceleration is negative.',
  why:{'To the right, the same direction as its velocity':'An acceleration in the same direction as the velocity makes the car speed up. Is the car speeding up?','Upwards, away from the road':'The velocity changes along the road. Which way along the road?','It has no direction, because the car is slowing down':'Acceleration is a vector, so it always has a direction.'}},
 {stage:1,kick:'Use it',cue:'A sprinter after the gun.',fig:sprinter,
  name:'In real life, acceleration is often non-uniform. A sprinter speeds up quickly just after the start, then more slowly.',
  type:'choice',task:'m2-n4',obj:'LOd',q:'The table shows the velocity of a sprinter every second after the start. Which statement describes the acceleration of the sprinter?',
  opts:['It is uniform, because the velocity increases every second.','It is non-uniform, and it decreases, because the velocity increases by less every second.','It is non-uniform, and it increases, because the velocity increases by more every second.','It is zero, because the sprinter reaches a top speed.'],correct:'It is non-uniform, and it decreases, because the velocity increases by less every second.',
  good:'Yes. The velocity increases by 6, then 3, then 1 m/s, so the acceleration is non-uniform and it decreases.',
  why:{'It is uniform, because the velocity increases every second.':'Uniform means the same increase every second. Is the increase the same?','It is non-uniform, and it increases, because the velocity increases by more every second.':'Work out the increase each second: 6, then 3, then 1. Is it getting larger?','It is zero, because the sprinter reaches a top speed.':'The velocity is still changing in these three seconds.'}},
 {stage:1,kick:'Use it',cue:'A car slowing down.',fig:function(){return ph('trafficlight',{alt:'A red traffic light at a road junction'})},
  type:'text',task:'m2-n5',obj:'LOc',q:'A car slows down from 20 m/s to 10 m/s. Explain why the car is still said to accelerate. [1]',placeholder:'The car accelerates because …',minWords:8,
  model:'Acceleration is the rate of change of velocity. The velocity of the car changes, so the car accelerates, with a negative acceleration.'}
]});

/* ---------- guided calculation 2, step names only: final and initial velocity (notes Examples 10 and 12) ---------- */
var figCar=CalcFig({caption:'A car starts from rest',head:['Quantity','Value'],rows:[['Acceleration','2.0 m/s²'],['Time taken','12 s']]});
Staged({id:'st-calc2',next:'m2-lab-brake',stages:['FORMULA','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The readings, and a calculator.',fig:figCar,intro:'<p class="stg-p">a = (v − u) ÷ t</p>',
  type:'choice',task:'m2-d1',obj:'LOc',q:'Which formula gives the final velocity v?',opts:['v = u + at','v = u − at','v = (u + a) × t','v = at − u'],correct:'v = u + at',
  good:'Yes. a = (v − u) ÷ t, so v − u = at, and v = u + at.',why:{'v = u − at':'Multiply both sides by t, then add u to both sides.','v = (u + a) × t':'Only the acceleration is multiplied by the time.','v = at − u':'Multiply both sides by t, then add u, do not subtract it.'}},
 {stage:1,kick:'Calculate',cue:'Key in the numbers on the calculator.',fig:figCar,
  type:'num',task:'m2-d2',unit:'m/s',obj:'LOc',q:'A car starts from rest and accelerates uniformly at 2.0 m/s² for 12 s. Calculate its final velocity, in metres per second (m/s). [2]',correct:24,
  good:'Yes. v = 0 + 2.0 × 12 = 24 m/s.',wrong:function(x){return Math.abs(x-6)<1e-6?'You divided. Multiply the acceleration by the time.':Math.abs(x-14)<1e-6?'You added. Multiply the acceleration by the time.':'v = 0 + 2.0 × 12'}},
 {stage:2,kick:'Your turn',cue:'An object comes to a stop.',fig:CalcFig({caption:'An object comes to a complete stop',head:['Quantity','Value'],rows:[['Acceleration','−5.0 m/s²'],['Time to stop','2.4 s']]}),
  type:'num',task:'m2-d3',unit:'m/s',obj:'LOc',q:'An object has an acceleration of −5.0 m/s² and comes to a complete stop in 2.4 s. Calculate its initial velocity, in metres per second (m/s). [2]',correct:12,
  good:'Yes. 0 − u = −5.0 × 2.4 = −12, so u = 12 m/s.',wrong:function(x){return Math.abs(x+12)<1e-6?'The object was moving forwards before it stopped. 0 − u = −12, so u = +12 m/s.':Math.abs(x-2.08)<0.01?'Multiply the acceleration by the time.':'0 − u = −5.0 × 2.4'}}
]});

/* ---------- sorter ---------- */
Sorter({id:'m2-sort-app',task:'m2-sort',ask:'Is this speeding up, slowing down or moving at a constant velocity?',groupLabel:'Kinds of motion',next:'m2-comic-brake',countWord:'six',obj:'LOd',
 bins:[['Speeding up','Speeding up','acceleration and velocity in the same direction'],['Slowing down','Slowing down','acceleration opposite to velocity'],['Constant velocity','Constant velocity','zero acceleration']],
 cards:[['An MRT train pulls out of a station.','Speeding up','The velocity of the train increases, so its acceleration is in the same direction as its velocity.','mrt'],
  ['A cyclist brakes as she comes to a red light.','Slowing down','The velocity of the cyclist decreases, so her acceleration is opposite to her velocity.','cyclist'],
  ['A car on a straight expressway with its cruise control set at 90 km/h.','Constant velocity','The speed and the direction do not change, so the acceleration is zero.','expressway'],
  ['A sprinter in the first second after the starting gun.','Speeding up','The velocity of the sprinter increases quickly after the start.','sprintstart'],
  ['An aeroplane rolling along the runway just after it touches down.','Slowing down','The aeroplane brakes, so its velocity decreases.','landing'],
  ['People standing on an escalator that moves at a steady speed in a straight line.','Constant velocity','The speed and the direction do not change, so the acceleration is zero.','escalator']],
 hint:function(c,f){return 'Not yet. Is the velocity increasing, decreasing or not changing at all?'}});

/* ---------- exit ticket ---------- */
var EXIT_ITEMS=[
 {id:'m2-x1',slide:'m2-exit',obj:'LOc',q:'A lorry speeds up from 10 m/s to 22 m/s in 6.0 s. What is the acceleration of the lorry?',
  opts:['3.7 m/s²','2.0 m/s²','1.7 m/s²','72 m/s²'],correct:'2.0 m/s²',model:'a = (v − u) ÷ t = (22 − 10) ÷ 6.0 = 2.0 m/s².',
  why:{'3.7 m/s²':'You divided the final velocity only. Subtract the initial velocity first.','1.7 m/s²':'You divided the initial velocity only. Find the change in velocity first.','72 m/s²':'You multiplied by the time. Divide by the time.'}},
 {id:'m2-x2',slide:'m2-exit',obj:'LOc',q:'A train has a uniform acceleration of 0.5 m/s². Which statement about the train is correct?',
  opts:['The train moves 0.5 m every second.','The velocity of the train increases by 0.5 m/s every second.','The train moves at a constant 0.5 m/s.','The velocity of the train is 0.5 m/s².'],correct:'The velocity of the train increases by 0.5 m/s every second.',
  model:'An acceleration of 0.5 m/s² means that the velocity increases by 0.5 m/s every second.',
  why:{'The train moves 0.5 m every second.':'That describes a speed. Acceleration is about the change in velocity.','The train moves at a constant 0.5 m/s.':'A constant velocity means zero acceleration.','The velocity of the train is 0.5 m/s².':'m/s² is the unit of acceleration, not velocity.'}},
 {id:'m2-x3',slide:'m2-exit',obj:'LOc',q:'A car moving to the right slows down at a traffic light. Taking right as positive, which statement about the car is correct?',
  opts:['Its velocity is negative and its acceleration is positive.','Its velocity and its acceleration are both positive.','Its velocity and its acceleration are both negative.','Its velocity is positive and its acceleration is negative.'],correct:'Its velocity is positive and its acceleration is negative.',
  model:'The car moves to the right, so its velocity is positive. It slows down, so its acceleration is in the opposite direction, which is negative.',
  why:{'Its velocity is negative and its acceleration is positive.':'The car moves to the right. What sign does its velocity have?','Its velocity and its acceleration are both positive.':'A positive acceleration would make the car speed up.','Its velocity and its acceleration are both negative.':'The car moves to the right, so its velocity is positive.'}},
 {id:'m2-x4',slide:'m2-exit',obj:'LOc',q:'John Paul Stapp’s rocket sled slowed down from about 280 m/s to rest in 1.4 s. What was the average deceleration of the sled?',
  opts:['200 m/s²','390 m/s²','280 m/s²','0.005 m/s²'],correct:'200 m/s²',model:'a = (0 − 280) ÷ 1.4 = −200 m/s², so the deceleration was 200 m/s².',
  why:{'390 m/s²':'You multiplied by the time. Divide the change in velocity by the time.','280 m/s²':'280 m/s is the change in velocity. Divide it by the time, 1.4 s.','0.005 m/s²':'You divided the time by the velocity. Divide 280 by 1.4.'}}];
QuizPhotos({id:'m2-exit',photos:{
 'm2-x1':['expressway','A lorry on an expressway.','Vehicles moving on a straight expressway'],
 'm2-x2':['mrt','A train at a station.','A train at a station platform'],
 'm2-x3':['trafficlight','A red traffic light.','A red traffic light at a road junction'],
 'm2-x4':['sonicwind','The Sonic Wind No. 1 sled.','The Sonic Wind No. 1 rocket sled on display']}});
