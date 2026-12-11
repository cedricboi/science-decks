# K326 Chapter 2 Kinematics revision guide: the content. Wording follows the teacher's voice (VOICE.md):
# teacher voice for headings and instructions, exam voice for questions, textbook voice for points and answers.
# Follows the four lesson decks (K326-Ch2-L1 to L4), the department's Sec 3 notes (Chapter 2, paragraphs 1 to 44) and the 5086 syllabus, Topic 2.

TITLE = "Chapter 2: Kinematics"
CALC_IN = "s7"

COMMAND = [
 ("State", "Give one fact, one value or one name. No reason is needed.", "State the SI unit of acceleration. [1]", "The metre per second squared (m/s²)."),
 ("Describe", "Say what happens, in the right order.", "Describe the motion shown by a horizontal line on a speed-time graph. [1]", "The object moves at a uniform speed."),
 ("Explain", "Give the reason. Join the science to what happens with because, so or therefore.", "Explain why a car going round a roundabout at a constant speed is accelerating. [2]", "The direction of the car changes, so its velocity changes. Acceleration is the rate of change of velocity, so the car accelerates."),
 ("Calculate", "Write the formula, put in the numbers, then give the answer with its unit.", "Calculate the acceleration of a train that speeds up from rest to 20 m/s in 25 s. [2]", "a = (v − u) ÷ t = (20 − 0) ÷ 25 = 0.80 m/s²."),
 ("Deduce", "Use the shape of a graph to reach a conclusion, and say which feature you used.", "Deduce the motion shown by a straight line sloping downwards on a distance-time graph. [1]", "The object moves back towards the starting point at a uniform speed, because the gradient is constant."),
]

CHAINS = [
 ("Distance or displacement", "[2]", [
   ("Give the distance as the total length of the path, such as \"The distance is 10 km + 7 km = 17 km\".", 1),
   ("Give the displacement from the start to the end with a direction, such as \"The displacement is 3 km due east\".", 1)],
  "Distance adds up the whole path. Displacement joins the start to the end in a straight line and has a direction."),
 ("Is it accelerating?", "[2]", [
   ("Say what happens to the velocity, such as \"The direction changes, so the velocity changes\".", 1),
   ("Link it to acceleration, such as \"Acceleration is the rate of change of velocity, so the car accelerates\".", 1)],
  "A fast object is not always accelerating. A constant velocity means zero acceleration."),
 ("Reading a graph", "[1]", [
   ("Name the feature and what it gives, such as \"The gradient of the distance-time graph is constant, so the speed is uniform\".", 1)],
  "Distance-time: the gradient gives the speed. Speed-time: the gradient gives the acceleration and the area gives the distance."),
 ("Free fall", "[2]", [
   ("Say that there is no air resistance, such as \"In a vacuum there is no air resistance\".", 1),
   ("Give the rule, such as \"so all objects fall with the same acceleration, whatever their mass\".", 1)],
  "Near the Earth, the acceleration of free fall is about 10 m/s²."),
]

WORKED = [
 ("A deceleration",
  "A bus travelling at 15 m/s stops at a traffic light in 5.0 s. Calculate its acceleration. [2]",
  ["a = (v − u) ÷ t [1]",
   "a = (0 − 15) ÷ 5.0 = −3.0 m/s² [1]"],
  "The minus sign shows the bus is slowing down. Its deceleration is 3.0 m/s²."),
 ("Distance from a speed-time graph",
  "A car speeds up uniformly from rest to 12 m/s in 4.0 s, then moves at 12 m/s until 10 s. Calculate the total distance travelled. [2]",
  ["Area of the triangle = ½ × 4.0 × 12 = 24 m, area of the rectangle = 6.0 × 12 = 72 m [1]",
   "Total distance = 24 m + 72 m = 96 m [1]"],
  "Split the area into triangles and rectangles. The area under a speed-time graph gives the distance."),
]

SECTIONS = [
{
 "id":"s1","num":"2.1","title":"What is the difference between distance and displacement?",
 "cando":["I can state what is meant by distance and displacement.","I can find the distance and the displacement for a journey along a straight line.","I can use + and − to show a direction."],
 "points":[
  "<b>Kinematics</b> is the science of describing the motion of objects using words, diagrams, numbers, graphs and equations.",
  "A <b>scalar</b> quantity has magnitude only. A <b>vector</b> quantity has both magnitude and direction.",
  "<b>Distance</b> is the total length travelled by an object on the path it takes. Distance is a scalar.",
  "<b>Displacement</b> is the length between the initial and final positions of an object, in a specified direction. Displacement is a vector.",
  "Choose one direction as positive. A displacement in the opposite direction is negative.",
 ],
 "frame":"(Displacement) is the length between the (initial) and (final) positions of an object, in a specified direction.",
 "photos":[("track400","One lap of a track: the distance is 400 m and the displacement is 0 m."),("map","A straight line on a map, with a direction, is a displacement."),("roundabout","A roundabout seen from above.")],
 "mistakes":[
  ("Displacement is the total length of the path.","Displacement joins the start to the end in a straight line, with a direction."),
  ("A negative displacement means a smaller distance.","A negative displacement means the object ended up on the other side of the start."),
 ],
 "practice":[
  {"t":"mc","stem":"A car travels 6 km due north and then 2 km due south. What are its total distance and its total displacement?","opts":[
    ("8 km and 8 km due north",False,"The car came back 2 km. Join the start to the end for the displacement."),
    ("8 km and 4 km due north",True,"Correct. The path is 8 km long, and the car ends 4 km north of the start."),
    ("4 km and 8 km due north",False,"These are the wrong way round."),
    ("4 km and 4 km due south",False,"Add both parts of the path for the distance.")]},
  {"t":"w","stem":"A runner runs one full lap of a 400 m track and stops at the starting line. Explain why her displacement is 0 m. [1]","pts":[
    "She ends at the same point where she started, so the length between her initial and final positions is 0 m."]},
 ]},
{
 "id":"s2","num":"2.2","title":"What is the difference between speed and velocity?",
 "cando":["I can state what is meant by speed and velocity.","I can calculate average speed and average velocity.","I can explain why a change in direction is a change in velocity."],
 "points":[
  "<b>Speed</b> is the distance travelled per unit time. Average speed = total distance travelled ÷ total time taken. The SI unit is the metre per second (m/s).",
  "<b>Velocity</b> is the rate of change of displacement. Average velocity = total displacement ÷ total time taken.",
  "A negative velocity means the object is moving in the opposite direction to the positive direction.",
  "A change in velocity can be due to a change in speed, a change in direction, or both.",
 ],
 "frame":"(Velocity) is the rate of change of (displacement).",
 "photos":[("speedometer","A speedometer shows a speed, with no direction."),("compass","A direction turns a speed into a velocity."),("cyclist","A cyclist.")],
 "mistakes":[
  ("Average speed is the mean of the two speeds.","Average speed = total distance ÷ total time."),
  ("A constant speed means a constant velocity.","If the direction changes, the velocity changes, even at a constant speed."),
 ],
 "practice":[
  {"t":"mc","stem":"A swimmer swims 50 m in 40 s and then another 50 m in 60 s. What is her average speed?","opts":[
    ("1.04 m/s",False,"That is the mean of the two speeds."),("1.0 m/s",True,"Correct. 100 m ÷ 100 s = 1.0 m/s."),
    ("1.25 m/s",False,"That is the first 50 m only."),("0.83 m/s",False,"That is the second 50 m only.")]},
  {"t":"w","stem":"A ball on a string moves in a circle at a constant speed. Explain why its velocity is not constant. [2]","pts":[
    "The direction of the ball is always changing.","Velocity has a direction, so the velocity changes."]},
 ]},
{
 "id":"s3","num":"2.3","title":"What does an acceleration of 5 m/s² actually mean?",
 "cando":["I can state what is meant by acceleration.","I can calculate a uniform acceleration with a = (v − u) ÷ t.","I can explain what a value of acceleration means."],
 "points":[
  "<b>Acceleration</b> is the rate of change of velocity. Acceleration is a vector.",
  "a = (v − u) ÷ t, where a is the acceleration, v is the final velocity, u is the initial velocity and t is the time taken. The SI unit is m/s².",
  "An acceleration of 5 m/s² means that the velocity increases by 5 m/s every second.",
  "When the velocity changes by the same amount every second, the acceleration is <b>uniform</b>. When it changes by different amounts every second, it is <b>non-uniform</b>.",
 ],
 "frame":"An acceleration of (5 m/s²) means that the velocity increases by (5 m/s) every (second).",
 "photos":[("dragster","A drag racing car at the start."),("mrt","A train leaving a station speeds up."),("expressway","A car at a constant velocity has zero acceleration.")],
 "mistakes":[
  ("A fast car has a large acceleration.","Acceleration is the rate of change of velocity. A constant velocity means zero acceleration."),
  ("An acceleration of 5 m/s² means the object moves 5 m every second.","It means the velocity increases by 5 m/s every second."),
 ],
 "practice":[
  {"t":"mc","stem":"A lorry speeds up from 10 m/s to 22 m/s in 6.0 s. What is its acceleration?","opts":[
    ("3.7 m/s²",False,"Find the change in velocity first."),("2.0 m/s²",True,"Correct. (22 − 10) ÷ 6.0 = 2.0 m/s²."),
    ("72 m/s²",False,"Divide by the time."),("1.7 m/s²",False,"Find the change in velocity first.")]},
  {"t":"w","stem":"The velocity of a sprinter is 0, 6, 9 and 10 m/s at 0, 1, 2 and 3 s. Explain how you can tell that her acceleration is non-uniform. [1]","pts":[
    "Her velocity increases by different amounts every second (6, 3 and 1 m/s)."]},
 ]},
{
 "id":"s4","num":"2.4","title":"What does a negative acceleration mean?",
 "cando":["I can calculate a negative acceleration.","I can explain what a deceleration is.","I can state the directions of velocity and acceleration when an object slows down."],
 "points":[
  "When an object slows down, its acceleration is negative. We say the object is <b>decelerating</b>.",
  "When an object speeds up, its velocity and its acceleration are in the same direction. When it slows down, they are in opposite directions.",
  "A decelerating object still moves forwards. Its velocity decreases.",
 ],
 "frame":"When an object slows down, its (velocity) and its (acceleration) are in (opposite) directions.",
 "photos":[("trafficlight","A car slowing down at a red light decelerates."),("sonicwind","Sonic Wind No. 1 stopped from 1017 km/h in 1.4 s."),("landing","An aeroplane slows down after it touches down.")],
 "mistakes":[
  ("A deceleration means moving backwards.","A deceleration means slowing down. The object still moves forwards."),
  ("At rest, the acceleration must be zero.","An object can be at rest for an instant while its velocity is still changing."),
 ],
 "practice":[
  {"t":"mc","stem":"A car moving to the right slows down. Taking right as positive, which statement is correct?","opts":[
    ("Its velocity is positive and its acceleration is negative.",True,"Correct. The acceleration is opposite to the velocity."),
    ("Both are positive.",False,"A positive acceleration would make it speed up."),
    ("Both are negative.",False,"The car moves to the right, so its velocity is positive."),
    ("Its velocity is negative and its acceleration is positive.",False,"The car moves to the right.")]},
  {"t":"w","stem":"An object has an acceleration of −5.0 m/s² and stops in 2.4 s. Calculate its initial velocity. [2]","pts":[
    "0 − u = −5.0 × 2.4","u = 12 m/s"]},
 ]},
{
 "id":"s5","num":"2.5","title":"What does the gradient of a distance-time graph tell us?",
 "cando":["I can plot a distance-time graph from a table.","I can deduce the motion from the shape of a distance-time graph.","I can find a speed from the gradient."],
 "points":[
  "A <b>distance-time graph</b> shows how far an object is from its starting point at each time. It is not a picture of the route.",
  "The gradient (slope) of a distance-time graph gives the speed of the object.",
  "A horizontal line means the object is at rest. A straight sloping line means a uniform speed. The steeper the line, the greater the speed.",
  "A straight line sloping downwards means the object moves back towards the starting point at a uniform speed.",
  "A curve that gets steeper means the object speeds up. A curve that gets less steep means it slows down.",
 ],
 "frame":"The (gradient) of a distance-time graph gives the (speed) of the object.",
 "photos":[("motionsensor","A motion sensor draws a distance-time graph as you walk."),("olympia","The Olympiastadion, Berlin, where Bolt ran 9.58 s."),("stopwatch","A stopwatch.")],
 "mistakes":[
  ("A line sloping downwards means slowing down.","A straight line sloping downwards means moving back at a uniform speed."),
  ("A distance-time graph that goes up shows a hill.","It shows the distance from the start increasing with time."),
 ],
 "practice":[
  {"t":"mc","stem":"A distance-time graph is a straight line from 0 m at 0 s to 300 m at 100 s. What is the speed?","opts":[
    ("3.0 m/s",True,"Correct. 300 ÷ 100 = 3.0 m/s."),("0.33 m/s",False,"You divided the time by the distance."),
    ("300 m/s",False,"Divide by the time."),("30 000 m/s",False,"You multiplied.")]},
  {"t":"w","stem":"A distance-time graph is a straight line sloping upwards, then a horizontal line. Describe the motion. [2]","pts":[
    "First, the object moves away from the start at a uniform speed.","Then the object is at rest."]},
 ]},
{
 "id":"s6","num":"2.6","title":"What does the shape of a speed-time graph tell us?",
 "cando":["I can deduce the motion from the shape of a speed-time graph.","I can find an acceleration from the gradient of a speed-time graph."],
 "points":[
  "A <b>speed-time graph</b> shows the speed of an object at each time. The gradient gives the acceleration.",
  "A line along the time axis means the object is at rest. A horizontal line means a uniform speed.",
  "A straight line sloping upwards means a uniform acceleration. A straight line sloping downwards means a uniform deceleration.",
  "A curve means a non-uniform acceleration. A curve that gets less steep shows a decreasing acceleration.",
 ],
 "frame":"The (gradient) of a speed-time graph gives the (acceleration) of the object.",
 "photos":[("lift","A lift between floors moves at a uniform speed."),("sprintstart","A sprinter's acceleration is non-uniform."),("parkedcar","A parked car: a line along the time axis.")],
 "mistakes":[
  ("A horizontal line on a speed-time graph means at rest.","It means a uniform speed. At rest is a line along the time axis."),
  ("A steeper speed-time graph means a greater speed.","A steeper speed-time graph means a greater acceleration."),
 ],
 "practice":[
  {"t":"mc","stem":"The speed-time graph of a lift is a horizontal line at 2 m/s. What is the lift doing?","opts":[
    ("At rest",False,"At rest is a line at 0 m/s."),("Moving at a uniform speed of 2 m/s",True,"Correct."),
    ("Accelerating at 2 m/s²",False,"The gradient is zero."),("Moving 2 m and stopping",False,"The axis shows speed.")]},
  {"t":"w","stem":"A car speeds up uniformly from rest to 12 m/s in 4.0 s. Calculate its acceleration from the speed-time graph. [2]","pts":[
    "gradient = (12 − 0) ÷ 4.0","a = 3.0 m/s²"]},
 ]},
{
 "id":"s7","num":"2.7","title":"How do we find the distance travelled from a speed-time graph?",
 "cando":["I can find the distance from the area under a speed-time graph.","I can split an area into triangles and rectangles.","I can find an average speed from a speed-time graph."],
 "points":[
  "The <b>area under a speed-time graph</b> gives the distance travelled.",
  "For a uniform speed, the area is a rectangle: base × height. For a uniform acceleration from rest, the area is a triangle: ½ × base × height.",
  "For a graph with different motions, split the area into rectangles and triangles, then add the areas.",
  "Average speed = total distance travelled ÷ total time taken.",
 ],
 "frame":"The (area) under a speed-time graph gives the (distance travelled).",
 "photos":[("prater","Kipchoge ran 42.195 km at an almost constant speed here."),("trafficlight","A car braking to a stop: the area is a triangle."),("expressway","A car at a uniform speed: the area is a rectangle.")],
 "mistakes":[
  ("The area under a speed-time graph gives the acceleration.","The area gives the distance. The gradient gives the acceleration."),
  ("The area under a sloping line is base × height.","Under a straight line from 0, the area is a triangle, so it is ½ × base × height."),
 ],
 "practice":[
  {"t":"mc","stem":"A cyclist speeds up uniformly from rest to 6.0 m/s in 10 s. How far does she travel?","opts":[
    ("60 m",False,"That is the rectangle. Use the triangle."),("30 m",True,"Correct. ½ × 10 × 6.0 = 30 m."),
    ("0.6 m",False,"That is the acceleration."),("16 m",False,"Find the area.")]},
  {"t":"w","stem":"A car travelling at 20 m/s decelerates uniformly to rest in 4.0 s. Calculate the distance it travels while stopping. [2]","pts":[
    "Distance = area of the triangle = ½ × 4.0 × 20","= 40 m"]},
 ]},
{
 "id":"s8","num":"2.8","title":"Do heavier objects fall faster?",
 "cando":["I can state that the acceleration of free fall near the Earth is about 10 m/s².","I can explain why objects of different mass fall together in a vacuum.","I can describe the motion of an object thrown upwards."],
 "points":[
  "In a vacuum, where there is no air resistance, all objects fall with the same constant acceleration, whatever their mass.",
  "The <b>acceleration of free fall</b> for a body near to the Earth is constant and is approximately 10 m/s².",
  "An object thrown upwards slows down at 10 m/s². Its acceleration is 10 m/s² downwards all the time, even at its highest point.",
  "On Earth, air resistance slows a feather much more than a hammer.",
 ],
 "frame":"The acceleration of free fall for a body near to the Earth is constant and is approximately (10 m/s²).",
 "photos":[("vacuum","NASA's Space Power Facility holds the largest vacuum chamber."),("moon","On the Moon, a hammer and a feather fell together."),("feather","A feather.")],
 "mistakes":[
  ("Heavier objects fall with a greater acceleration.","Without air resistance, all objects fall with the same acceleration."),
  ("At the top of a throw, the acceleration is zero.","The acceleration is still 10 m/s² downwards."),
 ],
 "practice":[
  {"t":"mc","stem":"A hammer and a feather are dropped together on the Moon. Which statement is correct?","opts":[
    ("The hammer lands first.",False,"Without air, mass does not change the acceleration."),("They land together.",True,"Correct."),
    ("The feather floats.",False,"The Moon has gravity."),("The feather lands first.",False,"Without air, mass does not change the acceleration.")]},
  {"t":"w","stem":"A stone is dropped from rest and falls freely for 4.0 s. Calculate its speed just before it hits the ground. [2]","pts":[
    "v = u + at = 0 + 10 × 4.0","v = 40 m/s"]},
 ]},
]

MIXED = [
 {"t":"mc","stem":"Taking east as positive, a train has a velocity of −20 m/s. Which statement is correct?","opts":[
   ("It moves due west at 20 m/s.",True,"Correct. The minus sign gives the direction."),("It moves due east at 20 m/s.",False,"East is positive."),
   ("It is slowing down.",False,"A negative velocity gives a direction."),("It is at rest.",False,"At rest is 0 m/s.")]},
 {"t":"mc","stem":"A student walks towards a motion sensor at a steady speed. Which describes her distance-time graph?","opts":[
   ("A horizontal line",False,"That means at rest."),("A straight line sloping downwards",True,"Correct."),
   ("A straight line sloping upwards",False,"Her distance from the sensor decreases."),("A curve getting steeper",False,"Her speed is steady.")]},
 {"t":"mc","stem":"Which quantity is found from the gradient of a speed-time graph?","opts":[
   ("Distance",False,"The area gives the distance."),("Acceleration",True,"Correct."),("Speed",False,"Speed is read from the axis."),("Time",False,"Time is read from the axis.")]},
 {"t":"w","stem":"A car accelerates uniformly from rest to 20 m/s in 8.0 s, then moves at 20 m/s for 12 s. Calculate the total distance travelled. [2]","pts":[
   "Triangle ½ × 8.0 × 20 = 80 m and rectangle 12 × 20 = 240 m","Total = 320 m"]},
 {"t":"w","stem":"Challenge (notes Example 19). An object moves forwards for 30 s and then backwards. Explain why its velocity is negative while it moves backwards. [1]","pts":[
   "It moves in the opposite direction to the positive direction, so its velocity is negative."]},
]
