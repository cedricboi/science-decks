/* ================= K326 Chapter 2 Lesson 1: What is the difference between speed and velocity? (runs after livekit.js, common.js and graphs.js) ================= */

/* ---------- figures, every position placed from its value ---------- */
function carEW(){return GR.track({min:0,max:10,unit:'km',h:300,places:[{x:0,t:'Start'}],ticks:[3,7,10],
 legs:[{from:0,to:10,t:'10 km due east',row:1},{from:10,to:3,t:'7 km due west',row:0,c:'#C2410C'}],arrows:[{x:0.4,y:40,t:'W',s:24},{x:9.6,y:40,t:'E',s:24}],
 alt:'A straight road. A car starts at 0 km, travels 10 km due east, then turns round and travels 7 km due west, ending 3 km east of the start'})}
function james(){return GR.track({min:0,max:8,unit:'km',h:330,places:[{x:0,t:'Home'},{x:5,t:'School'},{x:8,t:'Library'}],
 legs:[{from:0,to:5,t:'5 km',row:2},{from:5,to:8,t:'3 km',row:1},{from:8,to:5,t:'3 km',row:0,c:'#C2410C'}],
 alt:'Home, school and the library on a straight road. Home to school is 5 km and school to the library is 3 km. James walks home to school, school to the library, then back to school'})}
function car59(){return GR.track({min:-400,max:500,unit:'m',h:300,places:[{x:0,t:'Start'}],ticks:[-400,500],
 legs:[{from:0,to:500,t:'500 m due east',row:1},{from:500,to:-400,t:'900 m due west',row:0,c:'#C2410C'}],arrows:[{x:-340,y:40,t:'W',s:24},{x:440,y:40,t:'E (+)',s:24}],
 alt:'A straight road. A car starts at 0 m, travels 500 m due east, then 900 m due west, ending 400 m west of the start'})}
function toyCar(){return GR.track({min:-6,max:6,unit:'m',h:280,places:[{x:0,t:'0'}],ticks:[-6,6],
 legs:[{from:0,to:-3,t:'3 m/s',row:0,c:'#C2410C'}],arrows:[{x:-5,y:50,t:'left (−)',s:22},{x:5,y:50,t:'right (+)',s:22}],
 alt:'A number line. Right is positive. A toy car moves to the left at 3 m/s'})}
function rectWalk(){var b='<rect x="0" y="0" width="760" height="330" rx="22" fill="'+LIGHT+'"/>',L=190,T=80,W=380,H=190;
 b+='<rect x="'+L+'" y="'+T+'" width="'+W+'" height="'+H+'" fill="none" stroke="#3A44C8" stroke-width="6" stroke-linejoin="round"/>';
 b+='<circle cx="'+L+'" cy="'+(T+H)+'" r="12" fill="#12163A"/>'+GR.text(L-26,T+H+10,'A',{b:800,s:26});
 b+=GR.text(L+W/2,T-16,'8 m',{b:800})+GR.text(L+W/2,T+H+40,'8 m',{b:800})+GR.text(L-34,T+H/2+8,'4 m',{b:800})+GR.text(L+W+38,T+H/2+8,'4 m',{b:800});
 b+='<path d="M'+(L+W/2-14)+' '+(T-2)+'L'+(L+W/2+6)+' '+T+'L'+(L+W/2-14)+' '+(T+12)+'" fill="none" stroke="#3A44C8" stroke-width="4"/>';
 return svg(330,'Mr Ace walks round a rectangle 8 m long and 4 m wide, starting and stopping at corner A',b)}

/* ---------- starter ---------- */
Staged({id:'st-start',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From Chapter 1',cue:'A compass in a small plane.',fig:function(){return ph('compass',{alt:'A magnetic compass in the cockpit of a small plane'})},
  intro:'<p class="stg-p">You learnt this in Chapter 1.</p>',
  type:'choice',task:'m1-st1',q:'Which of these quantities is a vector quantity?',
  opts:['5 m','2 m/s due east','50 °C','4000 J'],correct:'2 m/s due east',
  good:'Yes. 2 m/s due east has a magnitude and a direction, so it is a vector quantity.',
  why:{'5 m':'5 m has a magnitude only. Does it say which way?','50 °C':'A temperature has a magnitude only. Does it have a direction?','4000 J':'Energy has a magnitude only. Which option gives a direction?'}},
 {stage:0,kick:'Your view',cue:'A running track.',fig:function(){return ph('track400',{alt:'A running track with its lanes'})},
  type:'text',task:'m1-st2',q:'A runner runs one full lap of a 400 m running track and stops at the starting line. Suggest how far the runner is from the starting line at the end. Explain your answer. [2]',placeholder:'I think the runner is … from the starting line because …',minWords:8,
  model:'The runner is 0 m from the starting line, because the runner ends at the same point where the runner started, even though the runner travelled 400 m.'}
]});

/* ---------- 2.1 distance and displacement ---------- */
Staged({id:'st-dist',next:'m1-lab-walk',stages:['NAME IT','USE IT'],steps:[
 {stage:0,kick:'Name it',cue:'A route on a street map.',fig:function(){return ph('map',{alt:'A street map with roads and junctions'})},
  name:'<b>Kinematics</b> is the science of describing the motion of objects using words, diagrams, numbers, graphs and equations.',
  intro:'<p class="stg-p">You learnt this in Chapter 1. A scalar quantity has magnitude only. A vector quantity has both magnitude and direction.</p>',
  type:'choice',task:'m1-d1',q:'Which of these quantities is a scalar quantity?',opts:['Displacement','Velocity','Distance','Acceleration'],correct:'Distance',
  good:'Yes. Distance has magnitude only, so it is a scalar quantity.',
  why:{'Displacement':'Displacement has a direction. Is it a scalar or a vector?','Velocity':'Velocity has a direction. Which quantity has magnitude only?','Acceleration':'Acceleration has a direction. Which quantity has magnitude only?'}},
 {stage:0,kick:'Name it',cue:'The path of the car, east and then west.',fig:carEW,
  name:'<b>Distance</b> is the total length travelled by an object on the path it takes.',
  type:'num',task:'m1-d2',unit:'km',q:'A car travels 10 km due east, makes a U-turn and travels 7 km due west. Calculate the total distance travelled by the car, in kilometres (km). [1]',correct:17,
  good:'Yes. Distance adds up the whole path. 10 km + 7 km = 17 km.',
  wrong:function(x){return Math.abs(x-3)<1e-6?'3 km is how far the car ends from the start. Distance adds up the whole path.':'Add up both parts of the path the car took.'}},
 {stage:0,kick:'Name it',cue:'Where does the car end up?',fig:carEW,
  name:'<b>Displacement</b> is the length between the initial and final positions of an object, in a specified direction.',
  type:'choice',task:'m1-d3',q:'The car travels 10 km due east and then 7 km due west. What is the total displacement of the car?',opts:['17 km due east','3 km due west','3 km due east','17 km due west'],correct:'3 km due east',
  good:'Yes. The car ends 3 km east of where it started, so its displacement is 3 km due east.',
  why:{'17 km due east':'17 km is the distance. Displacement joins the start to the end in a straight line.','3 km due west':'Look at where the car ends. Is it east or west of the start?','17 km due west':'17 km is the distance. Where does the car end, compared with the start?'}},
 {stage:1,kick:'Use it',cue:'Home, school and the library on one road.',fig:james,
  type:'num',task:'m1-d4',unit:'km',q:'James walks from his home to school, then to the library, then back to school. His home, the school and the library lie on a straight road. Calculate the total distance James walks, in kilometres (km). [1]',correct:11,
  good:'Yes. 5 km + 3 km + 3 km = 11 km.',
  wrong:function(x){return Math.abs(x-8)<1e-6?'You stopped at the library. James walks back to school too.':Math.abs(x-5)<1e-6?'5 km is how far James ends from home. Distance adds up every part of the walk.':'Add up the three parts of the walk.'}},
 {stage:1,kick:'Use it',cue:'Where does James end up?',fig:james,
  type:'choice',task:'m1-d5',q:'What is the total displacement of James for the whole journey?',opts:['11 km from home, towards the library','5 km from home, towards the school','3 km from the library, towards home','0 km'],correct:'5 km from home, towards the school',
  good:'Yes. James starts at home and ends at school, so his displacement is 5 km from home, towards the school.',
  why:{'11 km from home, towards the library':'11 km is the distance. Join the start and the end in a straight line.','3 km from the library, towards home':'Displacement is measured from where James started. Where did he start?','0 km':'James does not end at home. Where does he end?'}},
 {stage:1,kick:'Use it',cue:'A walk round a rectangle.',fig:rectWalk,
  type:'choice',task:'m1-d6',q:'Mr Ace starts at corner A, walks once round a rectangle that is 8 m long and 4 m wide, and stops at corner A. Which statement gives his total distance and his total displacement?',
  opts:['Distance 24 m, displacement 24 m','Distance 24 m, displacement 0 m','Distance 12 m, displacement 0 m','Distance 0 m, displacement 24 m'],correct:'Distance 24 m, displacement 0 m',
  good:'Yes. The path is 8 + 4 + 8 + 4 = 24 m, and he ends where he started, so his displacement is 0 m.',
  why:{'Distance 24 m, displacement 24 m':'Where does Mr Ace end, compared with where he started?','Distance 12 m, displacement 0 m':'Add up all four sides of the rectangle.','Distance 0 m, displacement 24 m':'These are the wrong way round. Which quantity adds up the whole path?'}},
 {stage:1,kick:'Use it',cue:'East is positive.',fig:car59,
  name:'Choose one direction as positive. A displacement in the opposite direction is negative.',
  type:'num',task:'m1-d7',unit:'m',q:'Taking east as positive, a car travels 500 m due east and then 900 m due west. State the total displacement of the car, in metres (m). [1]',correct:-400,
  good:'Yes. 500 m − 900 m = −400 m. The car ends 400 m west of where it started.',
  wrong:function(x){return Math.abs(x-400)<1e-6?'The car ends behind its starting point, west of it. Which sign does a displacement to the west have?':Math.abs(x-1400)<1e-6?'1400 m is the distance. Displacement joins the start to the end.':'Take east as + and west as −. Then 500 + (−900) = ?'}},
 {stage:1,kick:'Use it',cue:'The car ends west of the start.',fig:car59,
  type:'text',task:'m1-d8',q:'Explain why the displacement of the car is negative. [1]',placeholder:'The displacement is negative because …',minWords:6,
  model:'The displacement is negative because the car ends west of its starting point, in the opposite direction to the positive direction (east).'}
]});

/* ---------- sorter: distance or displacement ---------- */
Sorter({id:'m1-sort-app',task:'m1-sort',ask:'Is this a distance or a displacement?',groupLabel:'Distance or displacement',next:'sx-m1-hw1',countWord:'six',obj:'LOa',
 bins:[['Distance','Distance','the total length of the path'],['Displacement','Displacement','a straight line, with a direction']],
 cards:[['The odometer of a car reads 12 345 km.','Distance','An odometer adds up every kilometre the car has travelled, in any direction.','odometer'],
  ['The airport is 15 km north-east of the school, in a straight line.','Displacement','It is a straight-line length from one place to another, with a direction.','map'],
  ['A taxi meter shows that the trip was 8.4 km long.','Distance','The meter adds up the length of the path the taxi took.','taxi'],
  ['A ship is 30 km due west of the port it left.','Displacement','It is a straight-line length from the port, with a direction.','ship'],
  ['A running watch shows 6.2 km for a morning jog round the park.','Distance','The watch adds up the length of the path the jogger ran.','smartwatch'],
  ['After one lap of the track, the runner is 0 m from the starting line.','Displacement','It is the straight-line length from the start to the end.','track400']],
 hint:function(c,f){return 'Not yet. Does the number add up the whole path, or join the start to the end in a straight line?'}});

/* ---------- 2.2 speed and velocity ---------- */
Staged({id:'st-speed',next:'m1-calc',stages:['NAME IT','USE IT'],steps:[
 {stage:0,kick:'Name it',cue:'The speedometer of a car.',fig:function(){return ph('speedometer',{alt:'The speedometer of a car'})},
  name:'<b>Speed</b> is the distance travelled per unit time. The SI unit of speed is the metre per second (m/s).',obj:'LOa',
  type:'choice',task:'m1-s1',q:'A car travels 900 m in 60 s. What is the average speed of the car?',opts:['15 m/s','54 000 m/s','0.067 m/s','960 m/s'],correct:'15 m/s',obj:'LOb',
  good:'Yes. Average speed = 900 m ÷ 60 s = 15 m/s.',
  why:{'54 000 m/s':'You multiplied. Divide the distance by the time.','0.067 m/s':'You divided the time by the distance. Divide the distance by the time.','960 m/s':'You added. Divide the distance by the time.'}},
 {stage:0,kick:'Name it',cue:'A cyclist on a road.',fig:function(){return ph('cyclist',{alt:'A cyclist riding on a road'})},
  name:'Average speed = total distance travelled ÷ total time taken',
  type:'choice',task:'m1-s2',obj:'LOb',q:'A cyclist rides 6 km at 30 km/h, which takes 0.2 h. She then rides another 6 km at 10 km/h, which takes 0.6 h. What is her average speed for the whole ride?',
  opts:['20 km/h','15 km/h','40 km/h','12 km/h'],correct:'15 km/h',
  good:'Yes. Total distance 12 km ÷ total time 0.8 h = 15 km/h.',
  why:{'20 km/h':'20 km/h is the mean of the two speeds. Average speed is the total distance ÷ the total time.','40 km/h':'You added the two speeds. Divide the total distance by the total time.','12 km/h':'12 km is the total distance. Divide it by the total time, 0.8 h.'}},
 {stage:0,kick:'Name it',cue:'A compass shows the direction.',fig:function(){return ph('compass',{alt:'A magnetic compass in the cockpit of a small plane'})},
  name:'<b>Velocity</b> is the rate of change of displacement. Average velocity = total displacement ÷ total time taken.',
  type:'choice',task:'m1-s3',obj:'LOa',q:'Which of these is a velocity?',opts:['20 m/s','20 m/s due north','20 m','20 m due north'],correct:'20 m/s due north',
  good:'Yes. A velocity has a speed and a direction, so 20 m/s due north is a velocity.',
  why:{'20 m/s':'20 m/s is a speed. What does a velocity also need?','20 m':'20 m is a length, not a speed. Velocity is measured in m/s.','20 m due north':'20 m due north is a displacement. Velocity is measured in m/s.'}},
 {stage:1,kick:'Use it',cue:'Right is positive.',fig:toyCar,
  name:'Choose one direction as positive. A negative velocity means that the object is moving in the opposite direction.',
  type:'choice',task:'m1-s4',obj:'LOa',q:'Taking right as positive, a toy car has a velocity of −3 m/s. Which statement describes the motion of the toy car?',
  opts:['It moves to the right at 3 m/s.','It moves to the left at 3 m/s.','It is slowing down at 3 m/s.','It is moving slower than 0 m/s.'],correct:'It moves to the left at 3 m/s.',
  good:'Yes. The minus sign gives the direction. The toy car moves to the left at a speed of 3 m/s.',
  why:{'It moves to the right at 3 m/s.':'Right is positive. What does the minus sign tell you about the direction?','It is slowing down at 3 m/s.':'A negative velocity is about direction, not slowing down. Which way does the toy car move?','It is moving slower than 0 m/s.':'No speed is slower than 0 m/s. The minus sign gives the direction.'}},
 {stage:1,kick:'Use it',cue:'A roundabout.',fig:function(){return ph('roundabout',{alt:'A roundabout seen from above'})},
  name:'A change in velocity can be due to a change in speed, a change in direction, or both.',
  type:'choice',task:'m1-s5',obj:'LOa',q:'A car goes round a roundabout at a constant speed of 30 km/h. Which statement about the velocity of the car is correct?',
  opts:['Its velocity is constant because its speed is constant.','Its velocity changes because its direction changes.','Its velocity is zero because it goes round in a circle.','Its velocity changes because its speed changes.'],correct:'Its velocity changes because its direction changes.',
  good:'Yes. The speed stays at 30 km/h, but the direction keeps changing, so the velocity changes. Tell your partner how you knew.',
  why:{'Its velocity is constant because its speed is constant.':'Velocity has a direction. Does the direction of the car stay the same?','Its velocity is zero because it goes round in a circle.':'The car is moving at 30 km/h. Can its velocity be zero?','Its velocity changes because its speed changes.':'The speed stays at 30 km/h. What does change?'}},
 {stage:1,kick:'Use it',cue:'A ball swung on a string.',fig:function(){return ph('ballstring',{alt:'A ball on a string swung round in a circle'})},
  type:'text',task:'m1-s6',obj:'LOa',q:'A ball on a string moves in a circle at a constant speed of 1 m/s. At the top of the circle, the ball moves to the right at 1 m/s. Describe what happens to the velocity of the ball during one complete circle. [2]',placeholder:'The velocity of the ball …',minWords:10,
  model:'The velocity changes all the time, because the direction of the ball is always changing. At the bottom of the circle the velocity is −1 m/s, because the ball moves to the left at the same speed.'}
]});

/* ---------- guided calculation: average speed and average velocity (notes Example 6) ---------- */
var figBen=CalcFig({caption:'Ben walks from A to B',head:['Part of the walk','Value'],rows:[['North, east, south','80 m, 40 m, 80 m'],['Time taken','5.0 minutes']]});
Staged({id:'st-calc',next:'m1-lab-velo',stages:['FORMULA','VALUES','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The walk, and a calculator.',fig:figBen,intro:'<p class="stg-p">B is 40 m east of A.</p>',
  type:'choice',task:'m1-c1',obj:'LOb',q:'Which formula is used to calculate the average speed of Ben?',
  opts:['total distance travelled ÷ total time taken','total time taken ÷ total distance travelled','total displacement ÷ total time taken','total distance travelled × total time taken'],correct:'total distance travelled ÷ total time taken',
  good:'Yes. Average speed = total distance travelled ÷ total time taken.',
  why:{'total time taken ÷ total distance travelled':'This is upside down. Speed is distance per unit time.','total displacement ÷ total time taken':'That gives the average velocity. Speed uses the distance.','total distance travelled × total time taken':'Speed is distance per unit time, so divide.'}},
 {stage:1,kick:'Values',cue:'Add up every part of the walk.',fig:figBen,
  type:'num',task:'m1-c2',unit:'m',obj:'LOb',q:'Calculate the total distance Ben walks, in metres (m).',correct:200,
  good:'Yes. 80 + 40 + 80 = 200 m.',wrong:function(x){return Math.abs(x-40)<1e-6?'40 m is how far B is from A. Distance adds up every part of the walk.':'Add up the three parts: 80 m, 40 m and 80 m.'}},
 {stage:1,kick:'Values',cue:'The time is in minutes.',fig:figBen,
  type:'num',task:'m1-c3',unit:'s',obj:'LOb',q:'State 5.0 minutes in seconds (s).',correct:300,
  good:'Yes. 5.0 × 60 = 300 s.',wrong:function(x){return Math.abs(x-5)<1e-6?'Change the minutes into seconds. 1 minute = 60 s.':'1 minute = 60 s. Multiply 5.0 by 60.'}},
 {stage:2,kick:'Calculate',cue:'Key in the numbers on the calculator.',fig:figBen,intro:'<p class="stg-p">average speed = 200 ÷ 300</p>',
  type:'num',task:'m1-c4',unit:'m/s',obj:'LOb',q:'Calculate the average speed of Ben, in metres per second (m/s). Give your answer to 2 significant figures. [2]',correct:0.67,
  good:'Yes. 200 ÷ 300 = 0.67 m/s.',wrong:function(x){return Math.abs(x-0.667)<0.002?'Give your answer to 2 significant figures.':Math.abs(x-1.5)<0.01?'You divided the time by the distance. Divide 200 by 300.':Math.abs(x-40)<0.1?'You used 5.0 minutes. Use 300 s.':'Key in 200, then ÷, then 300, then =.'}},
 {stage:2,kick:'Calculate',cue:'B is 40 m east of A.',fig:figBen,intro:'<p class="stg-p">average velocity = total displacement ÷ total time taken</p>',
  type:'num',task:'m1-c5',unit:'m/s',obj:'LOb',q:'B is 40 m east of A. Calculate the average velocity of Ben, in metres per second (m/s). Its direction is due east. Give your answer to 2 significant figures. [2]',correct:0.13,
  good:'Yes. 40 ÷ 300 = 0.13 m/s due east.',wrong:function(x){return Math.abs(x-0.133)<0.002?'Give your answer to 2 significant figures.':Math.abs(x-0.67)<0.01?'That is the average speed. Use the displacement, 40 m.':'Divide the displacement, 40 m, by the time, 300 s.'}},
 {stage:3,kick:'Your turn',cue:'A jogger on a straight path.',fig:CalcFig({caption:'A jogger on a straight path',head:['Part of the run','Value'],rows:[['East, then west','300 m, then 100 m'],['Time taken','100 s']]}),
  type:'num',task:'m1-c6',unit:'m/s',obj:'LOb',q:'A jogger runs 300 m due east and then 100 m due west in 100 s. Calculate her average speed, in metres per second (m/s). [2]',correct:4,
  good:'Yes. (300 + 100) ÷ 100 = 4.0 m/s.',wrong:function(x){return Math.abs(x-2)<1e-6?'That uses the displacement. Average speed uses the total distance, 400 m.':'Add up the distance, then divide by the time.'}},
 {stage:3,kick:'Your turn',cue:'She ends 200 m east of the start.',fig:CalcFig({caption:'A jogger on a straight path',head:['Part of the run','Value'],rows:[['East, then west','300 m, then 100 m'],['Time taken','100 s']]}),
  type:'num',task:'m1-c7',unit:'m/s',obj:'LOb',q:'Calculate the average velocity of the jogger, in metres per second (m/s). Its direction is due east. [2]',correct:2,
  good:'Yes. Her displacement is 300 − 100 = 200 m due east, and 200 ÷ 100 = 2.0 m/s due east.',wrong:function(x){return Math.abs(x-4)<1e-6?'That is the average speed. Use the displacement, 200 m due east.':'Find the displacement first: 300 m − 100 m. Then divide by the time.'}}
]});

/* ---------- exit ticket: one item per part, then the story ---------- */
var EXIT_ITEMS=[
 {id:'m1-x1',slide:'m1-exit',obj:'LOa',q:'A bus travels 2 km due north and then 2 km due south, back to the bus stop where it started. Which statement about the bus is correct?',
  opts:['Its distance is 4 km and its displacement is 4 km.','Its distance is 4 km and its displacement is 0 km.','Its distance is 0 km and its displacement is 4 km.','Its distance is 2 km and its displacement is 2 km.'],correct:'Its distance is 4 km and its displacement is 0 km.',
  model:'The bus travels 4 km along its path, but it ends where it started, so its displacement is 0 km.',
  why:{'Its distance is 4 km and its displacement is 4 km.':'The bus ends at the stop where it started. What is its displacement?','Its distance is 0 km and its displacement is 4 km.':'These are the wrong way round. Which quantity adds up the whole path?','Its distance is 2 km and its displacement is 2 km.':'Add up both parts of the path for the distance.'}},
 {id:'m1-x2',slide:'m1-exit',obj:'LOb',q:'A swimmer swims 50 m in 40 s and then another 50 m in 60 s. What is the average speed of the swimmer?',
  opts:['1.04 m/s','1.25 m/s','1.0 m/s','0.83 m/s'],correct:'1.0 m/s',model:'Average speed = total distance ÷ total time = 100 m ÷ 100 s = 1.0 m/s.',
  why:{'1.04 m/s':'That is the mean of the two speeds. Divide the total distance by the total time.','1.25 m/s':'That is the speed for the first 50 m only.','0.83 m/s':'That is the speed for the second 50 m only.'}},
 {id:'m1-x3',slide:'m1-exit',obj:'LOa',q:'Taking east as positive, a train has a velocity of −20 m/s. Which statement describes the motion of the train?',
  opts:['It moves due east at 20 m/s.','It is slowing down by 20 m/s.','It moves due west at 20 m/s.','It is at rest.'],correct:'It moves due west at 20 m/s.',model:'The minus sign means the train moves in the opposite direction to east, so it moves due west at 20 m/s.',
  why:{'It moves due east at 20 m/s.':'East is positive. What does the minus sign tell you?','It is slowing down by 20 m/s.':'A negative velocity gives the direction, not slowing down.','It is at rest.':'A train at rest has a velocity of 0 m/s.'}},
 {id:'m1-x4',slide:'m1-exit',obj:'LOa',q:'Douglas Corrigan’s flight plan said he would fly west from New York. He landed in Ireland, more than 5000 km east of New York. Which part of his flight was different from the plan?',
  opts:['His speed, because speed has a direction.','His distance, because distance has a direction.','The direction of his velocity, because velocity has a direction.','His time, because time has a direction.'],correct:'The direction of his velocity, because velocity has a direction.',
  model:'Velocity has a speed and a direction. Corrigan flew east instead of west, so the direction of his velocity was different from the plan.',
  why:{'His speed, because speed has a direction.':'Speed has magnitude only. Which quantity has a direction?','His distance, because distance has a direction.':'Distance is a scalar. Which quantity has a direction?','His time, because time has a direction.':'Time is a scalar. Which quantity has a direction?'}}];
QuizPhotos({id:'m1-exit',photos:{
 'm1-x1':['sbsbus','A public bus.','A public bus at a bus stop'],
 'm1-x2':['stopwatch','A stopwatch.','A digital stopwatch'],
 'm1-x3':['mrt','A train at a station.','A train at a station platform'],
 'm1-x4':['robin','A Curtiss Robin plane.','A Curtiss Robin, a small plane from 1929']}});
