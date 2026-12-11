/* ================= K326 Chapter 2 Lesson 4: How far does it travel, and how do things fall? (runs after livekit.js, common.js and graphs.js) ================= */

var SHADE='rgba(124,134,255,.30)',SHADE2='rgba(46,139,87,.28)';
function aRect(){return GR.graph({h:400,x:{max:10,step:2,title:'time / s'},y:{max:25,step:5,title:'speed / (m/s)'},shade:[{pts:[[0,0],[0,20],[10,20],[10,0]],c:SHADE}],lines:[{pts:[[0,20],[10,20]]}],
 alt:'Speed-time graph: a horizontal line at 20 m/s from 0 s to 10 s, with the rectangle under it shaded'})}
function aTri(){return GR.graph({h:400,x:{max:6,step:1,title:'time / s'},y:{max:15,step:3,title:'speed / (m/s)'},shade:[{pts:[[0,0],[4,12],[4,0]],c:SHADE}],lines:[{pts:[[0,0],[4,12]]}],vlines:[4],
 alt:'Speed-time graph: a straight line from 0 m/s at 0 s to 12 m/s at 4.0 s, with the triangle under it shaded'})}
function aBoth(){return GR.graph({h:420,x:{max:10,step:2,title:'time / s'},y:{max:15,step:3,title:'speed / (m/s)'},shade:[{pts:[[0,0],[4,12],[4,0]],c:SHADE},{pts:[[4,0],[4,12],[10,12],[10,0]],c:SHADE2}],
 lines:[{pts:[[0,0],[4,12],[10,12]]}],vlines:[4],marks:[{x:2.8,y:3,t:'triangle'},{x:7,y:6,t:'rectangle'}],
 alt:'Speed-time graph: from 0 m/s to 12 m/s in 4.0 s, then 12 m/s until 10 s. The triangle under the first part and the rectangle under the second part are shaded'})}
function vFall(){return GR.graph({h:400,x:{max:3,step:1,title:'time / s'},y:{max:30,step:10,title:'speed / (m/s)'},lines:[{pts:[[0,0],[3,30]]}],dots:[[1,10],[2,20],[3,30]],
 alt:'Speed-time graph of a freely falling stone: a straight line from 0 m/s at 0 s to 30 m/s at 3 s, gaining 10 m/s every second'})}
function vUp(){return GR.graph({h:400,x:{max:3,step:1,title:'time / s'},y:{max:30,step:10,title:'speed / (m/s)'},lines:[{pts:[[0,30],[3,0]],c:'#C2410C'}],
 alt:'Speed-time graph of a ball thrown upwards at 30 m/s: a straight line falling to 0 m/s at 3 s, the highest point'})}

/* ---------- starter ---------- */
Staged({id:'st-start',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From Lesson 3',cue:'Cars on an expressway.',fig:function(){return ph('expressway',{alt:'Cars moving on a straight expressway'})},
  intro:'<p class="stg-p">You learnt this in Lesson 3.</p>',
  type:'choice',task:'m4-st1',obj:'LOg',q:'The speed-time graph of a car is a straight line sloping upwards from 0 m/s. Which statement describes the motion of the car?',
  opts:['It is at rest.','It moves at a uniform speed.','It has a uniform acceleration.','It has a non-uniform acceleration.'],correct:'It has a uniform acceleration.',
  good:'Yes. A straight line sloping upwards on a speed-time graph means a uniform acceleration.',
  why:{'It is at rest.':'At rest is a line along the time axis.','It moves at a uniform speed.':'A uniform speed is a horizontal line.','It has a non-uniform acceleration.':'A non-uniform acceleration gives a curve. Is this line straight?'}},
 {stage:0,kick:'Your view',cue:'A car on a straight road.',fig:function(){return ph('expressway',{alt:'Cars moving on a straight expressway'})},
  type:'text',task:'m4-st2',obj:'LOh',q:'A car moves at a steady 20 m/s for 10 s. Suggest how far the car travels. Explain how you worked it out. [2]',placeholder:'The car travels … because …',minWords:8,
  model:'The car travels 200 m, because distance = speed × time = 20 m/s × 10 s.'}
]});

/* ---------- 2.7 area under a speed-time graph ---------- */
Staged({id:'st-area',next:'m4-calc1',stages:['NAME IT','USE IT'],steps:[
 {stage:0,kick:'Name it',cue:'The rectangle under the line.',fig:aRect,
  name:'The <b>area under a speed-time graph</b> gives the distance travelled.',
  type:'num',task:'m4-r1',unit:'m',obj:'LOh',q:'The graph shows a car moving at a uniform speed of 20 m/s for 10 s. Calculate the area under the graph to find the distance travelled, in metres (m). [1]',correct:200,
  good:'Yes. Area of the rectangle = 10 s × 20 m/s = 200 m.',
  wrong:function(x){return Math.abs(x-2)<1e-6||Math.abs(x-0.5)<1e-6?'You divided. The area of a rectangle is its base × its height.':Math.abs(x-30)<1e-6?'You added. Multiply the base by the height.':Math.abs(x-100)<1e-6?'This area is a rectangle, not a triangle, so do not halve it.':'Area = base × height = 10 × 20'}},
 {stage:0,kick:'Name it',cue:'The triangle under the line.',fig:aTri,
  name:'For a uniform acceleration from rest, the area under the graph is a triangle. Area of a triangle = ½ × base × height.',
  type:'num',task:'m4-r2',unit:'m',obj:'LOh',q:'The graph shows a car speeding up uniformly from rest to 12 m/s in 4.0 s. Calculate the distance travelled by the car, in metres (m). [2]',correct:24,
  good:'Yes. Area of the triangle = ½ × 4.0 × 12 = 24 m.',
  wrong:function(x){return Math.abs(x-48)<1e-6?'4.0 × 12 is the rectangle round the triangle. The triangle is half of it.':Math.abs(x-3)<1e-6?'You found the gradient, which is the acceleration. Find the area.':'Area = ½ × base × height = ½ × 4.0 × 12'}},
 {stage:0,kick:'Name it',cue:'A triangle and a rectangle.',fig:aBoth,
  name:'For a graph with different motions, split the area into triangles and rectangles, then add the areas.',
  type:'num',task:'m4-r3',unit:'m',obj:'LOh',q:'The car speeds up uniformly from rest to 12 m/s in 4.0 s, then moves at 12 m/s until 10 s. Calculate the total distance travelled, in metres (m). [2]',correct:96,
  good:'Yes. Triangle ½ × 4.0 × 12 = 24 m. Rectangle 6.0 × 12 = 72 m. Total = 96 m.',
  wrong:function(x){return Math.abs(x-24)<1e-6?'That is the triangle only. Add the rectangle from 4.0 s to 10 s.':Math.abs(x-72)<1e-6?'That is the rectangle only. Add the triangle from 0 s to 4.0 s.':Math.abs(x-120)<1e-6?'The first 4.0 s is a triangle, not a rectangle.':'Add the triangle (½ × 4.0 × 12) and the rectangle (6.0 × 12).'}},
 {stage:1,kick:'Use it',cue:'The whole journey.',fig:aBoth,
  name:'Average speed = total distance travelled ÷ total time taken',
  type:'num',task:'m4-r4',unit:'m/s',obj:'LOh',q:'Calculate the average speed of the car over the 10 s, in metres per second (m/s). [1]',correct:9.6,
  good:'Yes. 96 m ÷ 10 s = 9.6 m/s.',
  wrong:function(x){return Math.abs(x-12)<1e-6?'12 m/s is the top speed. Average speed = total distance ÷ total time.':Math.abs(x-6)<1e-6?'Do not average the two speeds. Divide the total distance by the total time.':'96 m ÷ 10 s'}},
 {stage:1,kick:'Use it',cue:'The area, not the gradient.',fig:aBoth,
  type:'choice',task:'m4-r5',obj:'LOh',q:'Which quantity is found from the area under a speed-time graph?',opts:['The acceleration','The speed','The distance travelled','The time taken'],correct:'The distance travelled',
  good:'Yes. The area is a speed × a time, so it gives the distance travelled. Tell your partner what the gradient gives.',
  why:{'The acceleration':'The acceleration is the gradient of a speed-time graph, not the area.','The speed':'The speed is read from the vertical axis.','The time taken':'The time is read from the horizontal axis.'}}
]});

/* ---------- guided calculation 1: a two-part journey and a stop (notes Examples 17 and 18) ---------- */
var figJ=CalcFig({caption:'A car on a straight road',head:['Time','Speed'],rows:[['0 s to 8.0 s','0 to 20 m/s, uniformly'],['8.0 s to 20 s','steady at 20 m/s']]});
Staged({id:'st-calc1',next:'m4-comic-area',stages:['ACCELERATION','AREAS','TOTAL','YOUR TURN'],steps:[
 {stage:0,kick:'Acceleration',cue:'The gradient of the first part.',fig:figJ,intro:'<p class="stg-p">a = (v − u) ÷ t</p>',
  type:'num',task:'m4-c1',unit:'m/s²',obj:'LOc',q:'Calculate the acceleration of the car in the first 8.0 s, in metres per second squared (m/s²). [2]',correct:2.5,
  good:'Yes. a = (20 − 0) ÷ 8.0 = 2.5 m/s².',wrong:function(x){return Math.abs(x-0.4)<1e-6?'You divided the time by the speed. Divide 20 by 8.0.':Math.abs(x-160)<1e-6?'You multiplied. Divide.':'a = (20 − 0) ÷ 8.0'}},
 {stage:1,kick:'Areas',cue:'The triangle from 0 s to 8.0 s.',fig:figJ,intro:'<p class="stg-p">area of the triangle = ½ × 8.0 × 20</p>',
  type:'num',task:'m4-c2',unit:'m',obj:'LOh',q:'Calculate the distance travelled in the first 8.0 s, in metres (m).',correct:80,
  good:'Yes. ½ × 8.0 × 20 = 80 m.',wrong:function(x){return Math.abs(x-160)<1e-6?'Remember the ½ for a triangle.':'½ × 8.0 × 20'}},
 {stage:1,kick:'Areas',cue:'The rectangle from 8.0 s to 20 s.',fig:figJ,intro:'<p class="stg-p">area of the rectangle = (20 − 8.0) × 20</p>',
  type:'num',task:'m4-c3',unit:'m',obj:'LOh',q:'Calculate the distance travelled from 8.0 s to 20 s, in metres (m).',correct:240,
  good:'Yes. 12 s × 20 m/s = 240 m.',wrong:function(x){return Math.abs(x-400)<1e-6?'The rectangle starts at 8.0 s, so its base is 20 − 8.0 = 12 s.':'(20 − 8.0) × 20'}},
 {stage:2,kick:'Total',cue:'Add the two areas.',fig:figJ,
  type:'num',task:'m4-c4',unit:'m',obj:'LOh',q:'Calculate the total distance travelled by the car in 20 s, in metres (m). [2]',correct:320,
  good:'Yes. 80 m + 240 m = 320 m.',wrong:function(x){return 'Add the triangle (80 m) and the rectangle (240 m).'}},
 {stage:2,kick:'Total',cue:'Total distance ÷ total time.',fig:figJ,
  type:'num',task:'m4-c5',unit:'m/s',obj:'LOh',q:'Calculate the average speed of the car for the 20 s, in metres per second (m/s). [1]',correct:16,
  good:'Yes. 320 m ÷ 20 s = 16 m/s.',wrong:function(x){return Math.abs(x-10)<1e-6||Math.abs(x-20)<1e-6?'Average speed = total distance ÷ total time = 320 ÷ 20.':'320 ÷ 20'}},
 {stage:3,kick:'Your turn',cue:'A car brakes to a stop.',fig:CalcFig({caption:'A car brakes to a stop',head:['Quantity','Value'],rows:[['Initial speed','20 m/s'],['Deceleration','5.0 m/s²']]}),
  type:'num',task:'m4-c6',unit:'s',obj:'LOc',q:'A car travelling at 20 m/s decelerates uniformly at 5.0 m/s² and comes to a stop. Calculate the time taken for the car to stop, in seconds (s). [1]',correct:4,
  good:'Yes. t = (20 − 0) ÷ 5.0 = 4.0 s.',wrong:function(x){return Math.abs(x-100)<1e-6?'You multiplied. The speed drops by 5.0 m/s every second, so divide 20 by 5.0.':'The speed drops by 5.0 m/s every second. How many seconds to drop by 20 m/s?'}},
 {stage:3,kick:'Your turn',cue:'The area under the braking line.',fig:CalcFig({caption:'A car brakes to a stop',head:['Quantity','Value'],rows:[['Initial speed','20 m/s'],['Time to stop','4.0 s']]}),
  type:'num',task:'m4-c7',unit:'m',obj:'LOh',q:'Calculate the distance travelled by the car while it stops, in metres (m). [2]',correct:40,
  good:'Yes. The area is a triangle: ½ × 4.0 × 20 = 40 m.',wrong:function(x){return Math.abs(x-80)<1e-6?'The area under the braking line is a triangle, so halve it.':'½ × 4.0 × 20'}}
]});

/* ---------- 2.8 free fall ---------- */
Staged({id:'st-ff',next:'m4-lab-drop',stages:['NAME IT','USE IT'],steps:[
 {stage:0,kick:'Name it',cue:'A falling stone, every second.',fig:vFall,
  name:'Without air resistance, all objects fall with the same constant acceleration, whatever their mass. This is the <b>acceleration of free fall</b>, about 10 m/s².',
  type:'num',task:'m4-f1',unit:'m/s',obj:'LOi',q:'A stone is dropped from rest and falls freely with an acceleration of 10 m/s². State the speed of the stone after 2.0 s, in metres per second (m/s).',correct:20,
  good:'Yes. The speed increases by 10 m/s every second: 0, 10, 20 m/s.',
  wrong:function(x){return Math.abs(x-10)<1e-6?'10 m/s is the speed after 1 s. What about after 2.0 s?':Math.abs(x-5)<1e-6?'Multiply the acceleration by the time.':'The speed goes up by 10 m/s every second.'}},
 {stage:0,kick:'Name it',cue:'A feather and a bowling ball.',fig:function(){return ph('bowling',{alt:'A bowling ball'})},
  type:'choice',task:'m4-f2',obj:'LOi',q:'A heavy stone and a light stone are dropped together from the same height, with no air resistance. Which statement is correct?',
  opts:['The heavy stone has a greater acceleration.','Both stones have the same acceleration and land together.','The light stone has a greater acceleration.','Both stones fall at a constant speed.'],correct:'Both stones have the same acceleration and land together.',
  good:'Yes. Without air resistance, all objects fall with the same acceleration, whatever their mass.',
  why:{'The heavy stone has a greater acceleration.':'Think about the feathers and the bowling ball in the vacuum chamber. Did the heavier ball land first?','The light stone has a greater acceleration.':'Without air resistance, does the mass change the acceleration?','Both stones fall at a constant speed.':'A falling stone speeds up by 10 m/s every second.'}},
 {stage:0,kick:'Name it',cue:'A ball thrown upwards at 30 m/s.',fig:vUp,
  name:'An object thrown upwards slows down at 10 m/s². Its acceleration is 10 m/s² downwards all the time, even at its highest point.',
  type:'choice',task:'m4-f3',obj:'LOi',q:'A ball is thrown straight up. At its highest point, its velocity is 0 m/s. What is its acceleration at that point?',
  opts:['0 m/s²','10 m/s² downwards','10 m/s² upwards','It changes from upwards to downwards.'],correct:'10 m/s² downwards',
  good:'Yes. The velocity is 0 m/s for an instant, but it is still changing, so the acceleration is still 10 m/s² downwards.',
  why:{'0 m/s²':'A velocity of 0 m/s does not mean an acceleration of 0. Is the velocity still changing?','10 m/s² upwards':'Gravity pulls the ball downwards all the time.','It changes from upwards to downwards.':'The acceleration of free fall is downwards all the time, on the way up and on the way down.'}},
 {stage:1,kick:'Use it',cue:'Up at 30 m/s.',fig:vUp,
  type:'num',task:'m4-f4',unit:'s',obj:'LOi',q:'A ball is thrown straight up at 30 m/s. Its speed decreases by 10 m/s every second. Calculate the time it takes to reach its highest point, in seconds (s). [2]',correct:3,
  good:'Yes. t = (30 − 0) ÷ 10 = 3.0 s.',
  wrong:function(x){return Math.abs(x-300)<1e-6?'You multiplied. Divide the speed by 10 m/s².':Math.abs(x-6)<1e-6?'6 s is the time to go up and come back down. How long to reach the top?':'The speed drops by 10 m/s every second. How many seconds to drop from 30 to 0?'}},
 {stage:1,kick:'Use it',cue:'A single feather.',fig:function(){return ph('feather',{alt:'A single feather'})},
  name:'On Earth, air resistance slows a feather much more than a hammer. On the Moon there is no air.',
  type:'choice',task:'m4-f5',obj:'LOi',q:'On Earth, a feather falls more slowly than a hammer dropped at the same time. Which statement explains this?',
  opts:['The feather has a smaller mass, so gravity gives it a smaller acceleration.','The feather has no weight.','Air resistance has a much greater effect on the feather.','The hammer is pulled by gravity and the feather is not.'],correct:'Air resistance has a much greater effect on the feather.',
  good:'Yes. Without air, they would fall together, as they did on the Moon.',
  why:{'The feather has a smaller mass, so gravity gives it a smaller acceleration.':'Without air, all objects fall with the same acceleration. What is different on Earth?','The feather has no weight.':'Everything with mass has weight on Earth.','The hammer is pulled by gravity and the feather is not.':'Gravity pulls on both. What else acts on a falling feather?'}}
]});

/* ---------- guided calculation 2: a falling stone (notes Example 20) ---------- */
var figStone=CalcFig({caption:'A stone dropped from a cliff',head:['Quantity','Value'],rows:[['Acceleration','10 m/s²'],['Time to reach the ground','4.0 s']]});
Staged({id:'st-calc2',next:'m4-comic-drop',stages:['FORMULA','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The readings, and a calculator.',fig:figStone,intro:'<p class="stg-p">a = (v − u) ÷ t</p>',
  type:'choice',task:'m4-g1',obj:'LOi',q:'Which formula gives the speed v of the stone just before it hits the ground?',opts:['v = u + at','v = u − at','v = a ÷ t','v = t ÷ a'],correct:'v = u + at',
  good:'Yes. v = u + at.',why:{'v = u − at':'The stone speeds up, so add at to u.','v = a ÷ t':'Multiply the acceleration by the time.','v = t ÷ a':'Multiply the acceleration by the time.'}},
 {stage:1,kick:'Calculate',cue:'Key in the numbers on the calculator.',fig:figStone,
  type:'num',task:'m4-g2',unit:'m/s',obj:'LOi',q:'Calculate the speed of the stone just before it hits the ground, in metres per second (m/s). [2]',correct:40,
  good:'Yes. v = 0 + 10 × 4.0 = 40 m/s.',wrong:function(x){return Math.abs(x-2.5)<1e-6?'You divided. Multiply the acceleration by the time.':'v = 0 + 10 × 4.0'}},
 {stage:1,kick:'Calculate',cue:'The area under the speed-time graph.',fig:figStone,intro:'<p class="stg-p">height = area under the speed-time graph = ½ × 4.0 × 40</p>',
  type:'num',task:'m4-g3',unit:'m',obj:'LOh',q:'Calculate the height of the cliff, in metres (m). [2]',correct:80,
  good:'Yes. The area is a triangle: ½ × 4.0 × 40 = 80 m.',wrong:function(x){return Math.abs(x-160)<1e-6?'The area under the line is a triangle, so halve it.':'½ × 4.0 × 40'}},
 {stage:2,kick:'Your turn',cue:'A stone speeding up.',fig:CalcFig({caption:'A stone dropped from rest',head:['Quantity','Value'],rows:[['Acceleration','10 m/s²'],['Speed reached','25 m/s']]}),
  type:'num',task:'m4-g4',unit:'s',obj:'LOi',q:'A stone is dropped from rest and falls freely. Calculate the time it takes to reach a speed of 25 m/s, in seconds (s). [1]',correct:2.5,
  good:'Yes. t = 25 ÷ 10 = 2.5 s.',wrong:function(x){return Math.abs(x-250)<1e-6?'You multiplied. Divide the speed by the acceleration.':'The speed goes up by 10 m/s every second. How long to reach 25 m/s?'}}
]});

/* ---------- exit ticket ---------- */
var EXIT_ITEMS=[
 {id:'m4-x1',slide:'m4-exit',obj:'LOh',q:'A car moves at a uniform speed of 15 m/s for 8.0 s. How far does the car travel?',
  opts:['1.9 m','120 m','23 m','60 m'],correct:'120 m',model:'distance = area of the rectangle = 8.0 s × 15 m/s = 120 m.',
  why:{'1.9 m':'You divided. Multiply the speed by the time.','23 m':'You added. Multiply the speed by the time.','60 m':'The area under a horizontal line is a rectangle, so do not halve it.'}},
 {id:'m4-x2',slide:'m4-exit',obj:'LOh',q:'A cyclist speeds up uniformly from rest to 6.0 m/s in 10 s. How far does she travel in the 10 s?',
  opts:['60 m','0.6 m','30 m','16 m'],correct:'30 m',model:'distance = area of the triangle = ½ × 10 × 6.0 = 30 m.',
  why:{'60 m':'60 m is the rectangle. The area under a uniform acceleration from rest is a triangle.','0.6 m':'That is the acceleration in m/s². Find the area.','16 m':'You added. Find the area of the triangle.'}},
 {id:'m4-x3',slide:'m4-exit',obj:'LOi',q:'A hammer and a feather are dropped together from the same height on the Moon, where there is no air. Which statement is correct?',
  opts:['The hammer lands first, because it is heavier.','The feather floats, because the Moon has no gravity.','The feather lands first, because it is lighter.','They land together, because they have the same acceleration.'],correct:'They land together, because they have the same acceleration.',
  model:'Without air resistance, all objects fall with the same acceleration, so the hammer and the feather land together.',
  why:{'The hammer lands first, because it is heavier.':'Without air resistance, does mass change the acceleration?','The feather floats, because the Moon has no gravity.':'The Moon does have gravity. Things fall there, more slowly than on Earth.','The feather lands first, because it is lighter.':'Without air resistance, does mass change the acceleration?'}},
 {id:'m4-x4',slide:'m4-exit',obj:'LOh',q:'Eliud Kipchoge ran at an almost constant speed of 5.88 m/s for 7180 s. Use the area under his speed-time graph to estimate the distance he ran.',
  opts:['About 1220 m','About 21 100 m','About 42 200 m','About 0.0008 m'],correct:'About 42 200 m',model:'distance = area of the rectangle = 5.88 m/s × 7180 s ≈ 42 200 m.',
  why:{'About 1220 m':'You divided. Multiply the speed by the time.','About 21 100 m':'His speed was constant, so the area is a rectangle. Do not halve it.','About 0.0008 m':'You divided the speed by the time. Multiply them.'}}];
QuizPhotos({id:'m4-exit',photos:{
 'm4-x1':['expressway','A car on an expressway.','Cars moving on a straight expressway'],
 'm4-x2':['cyclist','A cyclist.','A cyclist riding on a road'],
 'm4-x3':['moon','The surface of the Moon.','The surface of the Moon at Hadley Rille, Apollo 15'],
 'm4-x4':['prater','The Prater park, Vienna.','The Hauptallee in the Prater park, Vienna']}});
