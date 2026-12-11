/* ================= K326 Chapter 2 Lesson 3: What can motion graphs tell us? (runs after livekit.js, common.js and graphs.js) ================= */

/* ---------- graphs, every point from its value ---------- */
var DT={title:'time / s'},DY={title:'distance / m'},VY={title:'speed / (m/s)'};
function gBolt(){return GR.graph({h:420,x:{max:10,step:2,title:'time / s'},y:{max:100,step:20,title:'distance / m'},
 lines:[{pts:[[0,0],[2.89,20],[4.64,40],[6.31,60],[7.92,80],[9.58,100]],curve:true}],dots:[[2.89,20],[4.64,40],[6.31,60],[7.92,80],[9.58,100]],
 alt:'Distance-time graph of Usain Bolt in Berlin, 2009: 20 m at 2.89 s, 40 m at 4.64 s, 60 m at 6.31 s, 80 m at 7.92 s and 100 m at 9.58 s. The line gets steeper, then nearly straight'})}
function gRest(){return GR.graph({h:400,x:{max:10,step:2,title:'time / s'},y:{max:50,step:10,title:'distance / m'},lines:[{pts:[[0,40],[10,40]]}],
 alt:'Distance-time graph: a horizontal line at 40 m from 0 s to 10 s'})}
function gAB(){return GR.graph({h:420,x:{max:10,step:2,title:'time / s'},y:{max:80,step:20,title:'distance / m'},
 lines:[{pts:[[0,0],[10,80]]},{pts:[[0,0],[10,30]],c:'#C2410C'}],marks:[{x:9.2,y:80,t:'A',dx:-6,dy:-14},{x:10,y:30,t:'B',dx:-14,dy:-16,c:'#C2410C'}],
 alt:'Distance-time graph: line A from 0 m to 80 m in 10 s, and line B from 0 m to 30 m in 10 s'})}
function gGrad(){return GR.graph({h:420,x:{max:20,step:4,title:'time / s'},y:{max:100,step:20,title:'distance / m'},lines:[{pts:[[0,0],[20,100]]}],vlines:[20],
 alt:'Distance-time graph: a straight line from 0 m at 0 s to 100 m at 20 s'})}
function gBack(){return GR.graph({h:400,x:{max:10,step:2,title:'time / s'},y:{max:60,step:20,title:'distance / m'},lines:[{pts:[[0,60],[10,0]]}],
 alt:'Distance-time graph: a straight line sloping down from 60 m at 0 s to 0 m at 10 s'})}
function gSlow(){return GR.graph({h:400,x:{max:10,step:2,title:'time / s'},y:{max:80,step:20,title:'distance / m'},lines:[{pts:[[0,0],[2,30],[4,50],[6,62],[8,68],[10,70]],curve:true}],
 alt:'Distance-time graph: a curve rising from 0 m, getting less and less steep, reaching 70 m at 10 s'})}
function gUp(){return GR.graph({h:400,x:{max:10,step:2,title:'time / s'},y:{max:80,step:20,title:'distance / m'},lines:[{pts:[[0,0],[5,60],[10,60]]}],
 alt:'Distance-time graph: a straight line from 0 m to 60 m in 5 s, then a horizontal line at 60 m until 10 s'})}
function vFlat(){return GR.graph({h:400,x:{max:10,step:2,title:'time / s'},y:{max:15,step:5,title:'speed / (m/s)'},lines:[{pts:[[0,10],[10,10]]}],
 alt:'Speed-time graph: a horizontal line at 10 m/s from 0 s to 10 s'})}
function vZero(){return GR.graph({h:400,x:{max:10,step:2,title:'time / s'},y:{max:15,step:5,title:'speed / (m/s)'},lines:[{pts:[[0,0],[10,0]],c:'#C2410C',w:7}],
 alt:'Speed-time graph: a line along the time axis, at 0 m/s, from 0 s to 10 s'})}
function vAcc(){return GR.graph({h:400,x:{max:6,step:1,title:'time / s'},y:{max:15,step:3,title:'speed / (m/s)'},lines:[{pts:[[0,0],[4,12]]}],vlines:[4],
 alt:'Speed-time graph: a straight line from 0 m/s at 0 s to 12 m/s at 4.0 s'})}
function vCurve(){return GR.graph({h:400,x:{max:8,step:2,title:'time / s'},y:{max:15,step:3,title:'speed / (m/s)'},lines:[{pts:[[0,0],[1,6],[2,9],[3,10.6],[4,11.4],[5,11.8],[6,12],[8,12]],curve:true}],
 alt:'Speed-time graph of a sprinter: a curve rising from 0 m/s that gets less and less steep, then a horizontal line at 12 m/s'})}
function vTrip(){return GR.graph({h:420,x:{max:45,step:5,title:'time / s'},y:{max:25,step:5,title:'speed / (m/s)'},lines:[{pts:[[0,0],[5,10],[15,10],[20,20],[30,20],[40,0],[45,0]]}],
 marks:[{x:0,y:0,t:'O',dx:16,dy:-10},{x:5,y:10,t:'A',dy:-14},{x:15,y:10,t:'B',dy:-14},{x:20,y:20,t:'C',dy:-14},{x:30,y:20,t:'D',dy:-14},{x:40,y:0,t:'E',dy:-14},{x:45,y:0,t:'F',dx:-14,dy:-14}],
 alt:'Speed-time graph of a drive to work: O to A rises from 0 to 10 m/s in 5 s, A to B is flat at 10 m/s, B to C rises to 20 m/s, C to D is flat at 20 m/s, D to E falls to 0 m/s at 40 s, E to F is flat at 0 m/s'})}

/* ---------- starter ---------- */
Staged({id:'st-start',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From Lesson 1',cue:'A cyclist on a road.',fig:function(){return ph('cyclist',{alt:'A cyclist riding on a road'})},
  intro:'<p class="stg-p">You learnt this in Lesson 1.</p>',
  type:'choice',task:'m3-st1',obj:'LOb',q:'A cyclist travels 600 m in 120 s. What is her average speed?',opts:['0.2 m/s','5.0 m/s','72 000 m/s','720 m/s'],correct:'5.0 m/s',
  good:'Yes. Average speed = 600 m ÷ 120 s = 5.0 m/s.',
  why:{'0.2 m/s':'You divided the time by the distance. Divide the distance by the time.','72 000 m/s':'You multiplied. Divide the distance by the time.','720 m/s':'You added. Divide the distance by the time.'}},
 {stage:0,kick:'Your view',cue:'A stopwatch.',fig:function(){return ph('stopwatch',{alt:'A digital stopwatch'})},
  type:'text',task:'m3-st2',obj:'LOe',q:'A distance-time graph for a car slopes upwards. Suggest whether this means that the car is driving up a hill. Explain your answer. [1]',placeholder:'I think … because …',minWords:8,
  model:'No. A distance-time graph shows how the distance from the starting point changes with time, not the shape of the road.'}
]});

/* ---------- 2.5 distance-time graphs ---------- */
Staged({id:'st-dt',next:'m3-lab-dt',stages:['NAME IT','USE IT'],steps:[
 {stage:0,kick:'Name it',cue:'Bolt’s distance against time.',fig:gBolt,
  name:'A <b>distance-time graph</b> shows how far an object is from its starting point at each time. The gradient (slope) of the graph gives the speed of the object.',
  type:'choice',task:'m3-t1',obj:'LOf',q:'From 0 m to 60 m, the graph of Bolt’s run gets steeper. What does this tell you about Bolt?',opts:['He slows down.','He speeds up.','He runs at a uniform speed.','He is at rest.'],correct:'He speeds up.',
  good:'Yes. A steeper line means a greater speed, so Bolt speeds up.',
  why:{'He slows down.':'A line that gets steeper shows a speed that is getting larger.','He runs at a uniform speed.':'A uniform speed gives a straight line. Is this part straight?','He is at rest.':'At rest gives a horizontal line. Is this part horizontal?'}},
 {stage:0,kick:'Name it',cue:'A horizontal line.',fig:gRest,
  name:'A horizontal line means the object is at rest.',
  type:'choice',task:'m3-t2',obj:'LOf',q:'The distance-time graph of a bus is a horizontal line at 40 m. What is the bus doing?',
  opts:['Moving at a uniform speed of 40 m/s','At rest, 40 m from the starting point','Speeding up','Moving back towards the starting point'],correct:'At rest, 40 m from the starting point',
  good:'Yes. The distance stays at 40 m, so the bus is at rest, 40 m from the starting point.',
  why:{'Moving at a uniform speed of 40 m/s':'40 m is a distance, not a speed. Is the distance changing?','Speeding up':'Speeding up gives a line that gets steeper. Is this line sloping?','Moving back towards the starting point':'Moving back gives a line that slopes downwards.'}},
 {stage:0,kick:'Name it',cue:'Lines A and B.',fig:gAB,
  name:'A straight line sloping upwards means the object moves at a uniform speed. The steeper the line, the greater the speed.',
  type:'choice',task:'m3-t3',obj:'LOf',q:'Lines A and B show the motion of two runners. Which statement is correct?',
  opts:['Runner A is faster, because line A is steeper.','Runner B is faster, because line B is lower.','Both runners have the same speed, because both lines are straight.','Runner A is speeding up, because line A goes higher.'],correct:'Runner A is faster, because line A is steeper.',
  good:'Yes. Line A is steeper, so runner A covers more distance every second.',
  why:{'Runner B is faster, because line B is lower.':'Look at the gradient. Which line covers more distance in 10 s?','Both runners have the same speed, because both lines are straight.':'Straight lines mean uniform speeds, but are the gradients the same?','Runner A is speeding up, because line A goes higher.':'Line A is straight, so its gradient does not change.'}},
 {stage:1,kick:'Use it',cue:'A cyclist at a uniform speed.',fig:gGrad,
  name:'gradient = change in distance ÷ change in time = speed',
  type:'num',task:'m3-t4',unit:'m/s',obj:'LOf',q:'The graph shows a cyclist moving at a uniform speed. Calculate the gradient of the graph to find the speed of the cyclist, in metres per second (m/s). [2]',correct:5,
  good:'Yes. gradient = 100 m ÷ 20 s = 5.0 m/s.',
  wrong:function(x){return Math.abs(x-0.2)<1e-6?'You divided the time by the distance. Divide the change in distance by the change in time.':Math.abs(x-2000)<1e-6?'You multiplied. Divide.':'Read the distance and the time at the end of the line, then divide.'}},
 {stage:1,kick:'Use it',cue:'A line sloping downwards.',fig:gBack,
  name:'A straight line sloping downwards means the object moves back towards the starting point at a uniform speed.',
  type:'choice',task:'m3-t5',obj:'LOf',q:'The distance-time graph is a straight line sloping downwards. Which statement describes the motion of the object?',
  opts:['The object slows down.','The object moves back towards the starting point at a uniform speed.','The object is at rest.','The object speeds up.'],correct:'The object moves back towards the starting point at a uniform speed.',
  good:'Yes. The distance from the start decreases by the same amount every second, so the object moves back at a uniform speed.',
  why:{'The object slows down.':'The line is straight, so the gradient does not change. What does a constant gradient mean?','The object is at rest.':'At rest gives a horizontal line. Is this line horizontal?','The object speeds up.':'Speeding up gives a line that gets steeper.'}},
 {stage:1,kick:'Use it',cue:'A curve that gets less steep.',fig:gSlow,
  name:'A curve that gets steeper means the object speeds up. A curve that gets less steep means the object slows down. Both show a non-uniform speed.',
  type:'choice',task:'m3-t6',obj:'LOf',q:'The distance-time graph of an object is a curve that gets less steep. Which statement describes the motion of the object?',
  opts:['It speeds up.','It slows down.','It moves at a uniform speed.','It moves back towards the starting point.'],correct:'It slows down.',
  good:'Yes. The gradient decreases, so the speed decreases. The object slows down.',
  why:{'It speeds up.':'A curve that gets steeper shows speeding up. Is this curve getting steeper?','It moves at a uniform speed.':'A uniform speed gives a straight line.','It moves back towards the starting point.':'The distance from the start still increases.'}},
 {stage:1,kick:'Use it',cue:'A sloping line, then a flat line.',fig:gUp,
  type:'text',task:'m3-t7',obj:'LOe',q:'Describe the motion of the object shown by the distance-time graph. [2]',placeholder:'From 0 s to 5 s, the object … From 5 s to 10 s, the object …',minWords:10,
  model:'From 0 s to 5 s, the object moves away from the starting point at a uniform speed. From 5 s to 10 s, the object is at rest, 60 m from the starting point.'}
]});

/* ---------- 2.6 speed-time graphs ---------- */
Staged({id:'st-st',next:'m3-lab-st',stages:['NAME IT','USE IT'],steps:[
 {stage:0,kick:'Name it',cue:'A horizontal line at 10 m/s.',fig:vFlat,
  name:'A <b>speed-time graph</b> shows the speed of an object at each time. The gradient of a speed-time graph gives the acceleration of the object.',
  type:'choice',task:'m3-v1',obj:'LOg',q:'The speed-time graph of a car is a horizontal line at 10 m/s. What is the car doing?',
  opts:['It is at rest.','It moves at a uniform speed of 10 m/s.','It speeds up uniformly.','It moves 10 m and then stops.'],correct:'It moves at a uniform speed of 10 m/s.',
  good:'Yes. The speed stays at 10 m/s, so the car moves at a uniform speed. Tell your partner how this graph differs from a distance-time graph.',
  why:{'It is at rest.':'On a speed-time graph, at rest means a speed of 0 m/s. What speed does this line show?','It speeds up uniformly.':'Speeding up gives a line that slopes upwards. Is this line sloping?','It moves 10 m and then stops.':'The axis shows speed, not distance.'}},
 {stage:0,kick:'Name it',cue:'A line along the time axis.',fig:vZero,
  name:'A line along the time axis means the speed is 0 m/s, so the object is at rest.',
  type:'choice',task:'m3-v2',obj:'LOg',q:'Which speed-time graph shows an object at rest?',
  opts:['A horizontal line at 5 m/s','A horizontal line along the time axis, at 0 m/s','A straight line sloping upwards from 0 m/s','A curve that gets steeper'],correct:'A horizontal line along the time axis, at 0 m/s',
  good:'Yes. An object at rest has a speed of 0 m/s all the time.',
  why:{'A horizontal line at 5 m/s':'This object moves at 5 m/s all the time.','A straight line sloping upwards from 0 m/s':'This object speeds up uniformly.','A curve that gets steeper':'This object speeds up with an increasing acceleration.'}},
 {stage:0,kick:'Name it',cue:'From rest to 12 m/s in 4.0 s.',fig:vAcc,
  name:'A straight line sloping upwards means a uniform acceleration. A straight line sloping downwards means a uniform deceleration.',
  type:'num',task:'m3-v3',unit:'m/s²',obj:'LOg',q:'The graph shows a car speeding up from rest to 12 m/s in 4.0 s. Calculate the gradient of the graph to find the acceleration of the car, in metres per second squared (m/s²). [2]',correct:3,
  good:'Yes. gradient = (12 − 0) ÷ 4.0 = 3.0 m/s².',
  wrong:function(x){return Math.abs(x-0.333)<0.01?'You divided the time by the speed. Divide the change in speed by the change in time.':Math.abs(x-48)<1e-6?'You multiplied. Divide.':'gradient = change in speed ÷ change in time'}},
 {stage:1,kick:'Use it',cue:'A sprinter’s speed.',fig:vCurve,
  name:'A curve means a non-uniform acceleration. A curve that gets less steep shows a decreasing acceleration.',
  type:'choice',task:'m3-v4',obj:'LOg',q:'The speed-time graph of a sprinter is a curve that gets less steep and then becomes a horizontal line. Which statement describes the motion of the sprinter?',
  opts:['A uniform acceleration, then at rest','A decreasing acceleration, then a uniform speed','An increasing acceleration, then at rest','A uniform speed, then a uniform deceleration'],correct:'A decreasing acceleration, then a uniform speed',
  good:'Yes. The gradient gets smaller, so the acceleration decreases. The horizontal line shows a uniform speed of 12 m/s.',
  why:{'A uniform acceleration, then at rest':'A uniform acceleration gives a straight line. The horizontal line is at 12 m/s, not 0 m/s.','An increasing acceleration, then at rest':'Is the curve getting steeper or less steep?','A uniform speed, then a uniform deceleration':'The first part is a curve that rises from 0 m/s.'}},
 {stage:1,kick:'Use it',cue:'A drive to work.',fig:vTrip,
  type:'choice',task:'m3-v5',obj:'LOg',q:'The graph shows a man driving from home to work. Which statement describes his motion in stage DE?',
  opts:['A uniform acceleration','A uniform speed','A uniform deceleration','At rest'],correct:'A uniform deceleration',
  good:'Yes. DE is a straight line sloping downwards, so the car slows down uniformly to rest.',
  why:{'A uniform acceleration':'A uniform acceleration slopes upwards. Which way does DE slope?','A uniform speed':'A uniform speed is a horizontal line.','At rest':'At rest is a line along the time axis. That is stage EF.'}},
 {stage:1,kick:'Use it',cue:'Stages AB and EF.',fig:vTrip,
  type:'text',task:'m3-v6',obj:'LOg',q:'Describe the motion of the car in stage AB and in stage EF. [2]',placeholder:'In stage AB, the car … In stage EF, the car …',minWords:10,
  model:'In stage AB, the car moves at a uniform speed of 10 m/s. In stage EF, the car is at rest.'}
]});

/* ---------- sorter: speed-time graph shapes ---------- */
Sorter({id:'m3-sort-app',task:'m3-sort',ask:'Which speed-time graph matches this motion?',groupLabel:'Speed-time graph shapes',next:'m3-comic-flat',countWord:'seven',obj:'LOg',
 bins:[['At rest','At rest','a line along the time axis'],['Uniform speed','Uniform speed','a horizontal line'],['Uniform acceleration','Uniform acceleration','a straight line sloping up'],['Non-uniform acceleration','Non-uniform acceleration','a curve']],
 cards:[['A car parked by the road for 10 minutes.','At rest','Its speed is 0 m/s all the time.','parkedcar'],
  ['An MRT train moving at a steady 80 km/h on a straight track.','Uniform speed','Its speed does not change.','mrt'],
  ['A car leaving a traffic light that gains 2 m/s every second.','Uniform acceleration','Its speed increases by the same amount every second.','trafficlight'],
  ['A sprinter in the first 30 m of a race.','Non-uniform acceleration','Her speed increases quickly at first, then more slowly.','sprintstart'],
  ['A lift moving up between floors at a steady speed.','Uniform speed','Its speed does not change.','lift'],
  ['A cyclist who speeds up quickly at first, and then more and more slowly.','Non-uniform acceleration','His speed increases by smaller amounts every second.','cyclist'],
  ['An escalator that has been switched off.','At rest','Its speed is 0 m/s.','escalator']],
 hint:function(c,f){return 'Not yet. Is the speed zero, steady, rising by the same amount every second, or rising by different amounts?'}});

/* ---------- exit ticket ---------- */
var EXIT_ITEMS=[
 {id:'m3-x1',slide:'m3-exit',obj:'LOf',q:'The distance-time graph of a jogger is a straight line from 0 m at 0 s to 300 m at 100 s. What is the speed of the jogger?',
  opts:['0.33 m/s','300 m/s','3.0 m/s','30 000 m/s'],correct:'3.0 m/s',model:'speed = gradient = 300 m ÷ 100 s = 3.0 m/s.',
  why:{'0.33 m/s':'You divided the time by the distance.','300 m/s':'300 m is a distance. Divide it by the time.','30 000 m/s':'You multiplied. Divide the distance by the time.'}},
 {id:'m3-x2',slide:'m3-exit',obj:'LOg',q:'The speed-time graph of a lift is a horizontal line at 2 m/s. Which statement describes the motion of the lift?',
  opts:['It moves at a uniform speed of 2 m/s.','It is at rest.','It accelerates at 2 m/s².','It moves 2 m and then stops.'],correct:'It moves at a uniform speed of 2 m/s.',model:'A horizontal line on a speed-time graph means a uniform speed.',
  why:{'It is at rest.':'At rest is a line at 0 m/s. This line is at 2 m/s.','It accelerates at 2 m/s².':'The gradient of a horizontal line is zero, so there is no acceleration.','It moves 2 m and then stops.':'The axis shows speed, not distance.'}},
 {id:'m3-x3',slide:'m3-exit',obj:'LOf',q:'A student walks towards a motion sensor at a steady speed. Which describes her distance-time graph?',
  opts:['A horizontal line','A straight line sloping upwards','A curve that gets steeper','A straight line sloping downwards'],correct:'A straight line sloping downwards',model:'Her distance from the sensor decreases by the same amount every second, so the line slopes downwards and is straight.',
  why:{'A horizontal line':'A horizontal line means she is at rest.','A straight line sloping upwards':'Her distance from the sensor decreases as she walks towards it.','A curve that gets steeper':'Her speed is steady, so the line is straight.'}},
 {id:'m3-x4',slide:'m3-exit',obj:'LOb',q:'Usain Bolt ran from 60 m to 80 m in 1.61 s. What was his average speed over these 20 m?',
  opts:['32.2 m/s','12.4 m/s','0.081 m/s','10.4 m/s'],correct:'12.4 m/s',model:'average speed = 20 m ÷ 1.61 s = 12.4 m/s.',
  why:{'32.2 m/s':'You multiplied. Divide the distance by the time.','0.081 m/s':'You divided the time by the distance.','10.4 m/s':'That is his average speed for the whole 100 m.'}}];
QuizPhotos({id:'m3-exit',photos:{
 'm3-x1':['track400','A running track.','A running track with its lanes'],
 'm3-x2':['lift','The doors of a lift.','The doors of a lift in a building'],
 'm3-x3':['motionsensor','A motion sensor.','A motion sensor used in school science'],
 'm3-x4':['olympia','The Olympiastadion, Berlin.','The Olympiastadion in Berlin at night']}});
