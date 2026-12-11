# K326 Chapter 2 Kinematics revision sheet: fill in the blanks. [[answer|other accepted answer]] makes a blank.
# Teacher's voice: textbook voice for notes, exam voice for questions, plain full sentences. Follows the four lesson decks.

PAGES = [
 [
  ("part", "2.1", "Distance and displacement"),
  ("photo", "track400", "Fig. 1.1 One lap of a running track.", "right"),
  ("cloze", [
   "A [[scalar]] quantity has magnitude only. A [[vector]] quantity has both magnitude and direction.",
   "[[Distance]] is the total length travelled by an object on the path it takes.",
   "[[Displacement]] is the length between the initial and final positions of an object, in a specified direction.",
   "Distance is a [[scalar]] quantity. Displacement is a [[vector]] quantity.",
   "After one lap of the track in Fig. 1.1, the distance is 400 m and the displacement is [[0|0 m]] m.",
   "Choose one direction as positive. A displacement in the opposite direction is [[negative]].",
  ]),
  ("key", "(Displacement) is the length between the (initial) and (final) positions of an object, in a specified direction."),
  ("ticket", "2.1", [
   ("mc", "A car travels 10 km due east and then 7 km due west. What is its total displacement?", [
     ("A", "17 km due east", False), ("B", "3 km due west", False), ("C", "3 km due east", True), ("D", "17 km due west", False)]),
  ]),
 ],
 [
  ("part", "2.2", "Speed and velocity"),
  ("photo", "speedometer", "Fig. 2.1 A speedometer shows a speed.", "right"),
  ("cloze", [
   "[[Speed]] is the distance travelled per unit time. Its SI unit is the metre per second ([[m/s]]).",
   "Average speed = total [[distance]] travelled ÷ total [[time]] taken.",
   "[[Velocity]] is the rate of change of displacement.",
   "Average velocity = total [[displacement]] ÷ total time taken.",
   "A change in velocity can be due to a change in speed, a change in [[direction]], or both.",
  ]),
  ("table", ["Quantity", "Scalar or vector", "SI unit"], [
   ["Distance", "[[scalar]]", "m"],
   ["Displacement", "[[vector]]", "m"],
   ["Speed", "scalar", "[[m/s]]"],
   ["Velocity", "[[vector]]", "m/s"],
  ]),
  ("ticket", "2.2", [
   ("mc", "A swimmer swims 50 m in 40 s and then another 50 m in 60 s. What is her average speed?", [
     ("A", "1.04 m/s", False), ("B", "1.25 m/s", False), ("C", "1.0 m/s", True), ("D", "0.83 m/s", False)]),
  ]),
 ],
 [
  ("part", "2.3", "Acceleration"),
  ("photo", "dragster", "Fig. 3.1 A drag racing car at the start line.", "right"),
  ("cloze", [
   "[[Acceleration]] is the rate of change of velocity. It is a [[vector]] quantity.",
   "a = (v − u) ÷ t, where v is the [[final]] velocity and u is the [[initial]] velocity.",
   "The SI unit of acceleration is the metre per second squared ([[m/s²|m/s2]]).",
   "An acceleration of 5 m/s² means that the velocity increases by [[5|5 m/s]] m/s every second.",
   "When the velocity changes by the same amount every second, the acceleration is [[uniform]].",
   "When the velocity changes by different amounts every second, the acceleration is [[non-uniform|nonuniform]].",
  ]),
  ("calc", "An MRT train starts from rest and reaches 20 m/s in 25 s. Calculate its acceleration.", ["a = (v − u) ÷ t = ([[20]] − 0) ÷ [[25]]", "a = [[0.8|0.80]] m/s²"]),
  ("ticket", "2.3", [
   ("mc", "A car moves along a straight road at a constant velocity of 30 m/s. What is its acceleration?", [
     ("A", "30 m/s²", False), ("B", "0 m/s²", True), ("C", "10 m/s²", False), ("D", "300 m/s²", False)]),
  ]),
 ],
 [
  ("part", "2.4", "Negative acceleration"),
  ("photo", "trafficlight", "Fig. 4.1 A car slows down at a red light.", "right"),
  ("cloze", [
   "When an object slows down, its acceleration is [[negative]]. We say the object is [[decelerating]].",
   "When an object speeds up, its velocity and its acceleration are in the [[same]] direction.",
   "When an object slows down, its velocity and its acceleration are in [[opposite]] directions.",
  ]),
  ("calc", "A bus travelling at 15 m/s stops in 5.0 s. Calculate its acceleration.", ["a = (v − u) ÷ t = (0 − [[15]]) ÷ 5.0", "a = [[−3|-3|−3.0|-3.0]] m/s²"]),
  ("ticket", "2.4", [
   ("mc", "The acceleration of a bus is −3.0 m/s². Which statement describes its motion?", [
     ("A", "It moves backwards at 3.0 m/s.", False), ("B", "It slows down by 3.0 m/s every second.", True), ("C", "It speeds up by 3.0 m/s every second.", False), ("D", "It is at rest.", False)]),
  ]),
 ],
 [
  ("part", "2.5", "Distance-time graphs"),
  ("photo", "olympia", "Fig. 5.1 The Olympiastadion, Berlin.", "right"),
  ("cloze", [
   "A distance-time graph shows how far an object is from its [[starting]] point at each time.",
   "The [[gradient]] of a distance-time graph gives the [[speed]] of the object.",
   "A horizontal line means the object is at [[rest]].",
   "A straight line sloping upwards means the object moves at a [[uniform]] speed.",
   "A straight line sloping downwards means the object moves [[back]] towards the starting point at a uniform speed.",
   "A curve that gets steeper means the object [[speeds up|is speeding up]].",
  ]),
  ("ticket", "2.5", [
   ("mc", "A distance-time graph is a straight line from 0 m at 0 s to 300 m at 100 s. What is the speed?", [
     ("A", "0.33 m/s", False), ("B", "3.0 m/s", True), ("C", "300 m/s", False), ("D", "30 000 m/s", False)]),
  ]),
 ],
 [
  ("part", "2.6", "Speed-time graphs"),
  ("photo", "lift", "Fig. 6.1 A lift moving between floors.", "right"),
  ("table", ["Shape of the speed-time graph", "Motion"], [
   ["A line along the time axis", "at [[rest]]"],
   ["A horizontal line", "[[uniform]] speed"],
   ["A straight line sloping upwards", "uniform [[acceleration]]"],
   ["A straight line sloping downwards", "uniform [[deceleration]]"],
   ["A curve", "[[non-uniform|nonuniform]] acceleration"],
  ]),
  ("cloze", [
   "The [[gradient]] of a speed-time graph gives the acceleration of the object.",
  ]),
  ("ticket", "2.6", [
   ("mc", "The speed-time graph of a lift is a horizontal line at 2 m/s. What is the lift doing?", [
     ("A", "It is at rest.", False), ("B", "It accelerates at 2 m/s².", False), ("C", "It moves at a uniform speed of 2 m/s.", True), ("D", "It moves 2 m and stops.", False)]),
  ]),
 ],
 [
  ("part", "2.7", "Area under a speed-time graph"),
  ("photo", "prater", "Fig. 7.1 The Hauptallee, Prater park, Vienna.", "right"),
  ("cloze", [
   "The [[area]] under a speed-time graph gives the [[distance]] travelled.",
   "For a uniform speed, the area is a [[rectangle]]. For a uniform acceleration from rest, the area is a [[triangle]].",
   "For a graph with different motions, split the area into rectangles and triangles, then [[add]] the areas.",
  ]),
  ("calc", "A car speeds up uniformly from rest to 12 m/s in 4.0 s, then moves at 12 m/s until 10 s. Calculate the total distance travelled.", ["Area of the triangle = ½ × 4.0 × 12 = [[24]] m", "Area of the rectangle = 6.0 × 12 = [[72]] m", "Total distance = [[96]] m"]),
  ("ticket", "2.7", [
   ("mc", "A cyclist speeds up uniformly from rest to 6.0 m/s in 10 s. How far does she travel?", [
     ("A", "60 m", False), ("B", "0.6 m", False), ("C", "16 m", False), ("D", "30 m", True)]),
  ]),
 ],
 [
  ("part", "2.8", "Free fall"),
  ("photo", "vacuum", "Fig. 8.1 NASA's Space Power Facility.", "right"),
  ("cloze", [
   "In a vacuum there is no air [[resistance]], so all objects fall with the same [[acceleration]], whatever their mass.",
   "The acceleration of free fall for a body near to the Earth is constant and is approximately [[10|10 m/s²]] m/s².",
   "An object thrown upwards slows down at 10 m/s². Its acceleration is [[downwards]] all the time, even at its highest point.",
  ]),
  ("key", "The acceleration of free fall for a body near to the Earth is constant and is approximately (10 m/s²)."),
  ("ticket", "2.8", [
   ("mc", "A hammer and a feather are dropped together on the Moon, where there is no air. Which statement is correct?", [
     ("A", "The hammer lands first.", False), ("B", "The feather floats.", False), ("C", "The feather lands first.", False), ("D", "They land together.", True)]),
  ]),
 ],
]

FINAL = [
 ("mc", "Which of these is a vector quantity?", [
   ("A", "Distance", False), ("B", "Speed", False), ("C", "Displacement", True), ("D", "Time", False)]),
 ("mc", "Taking east as positive, a train has a velocity of −20 m/s. Which statement is correct?", [
   ("A", "It moves due west at 20 m/s.", True), ("B", "It moves due east at 20 m/s.", False), ("C", "It is slowing down.", False), ("D", "It is at rest.", False)]),
 ("mc", "A cyclist speeds up from 5.0 m/s to 12 m/s in 6.0 s. What is her acceleration?", [
   ("A", "2.0 m/s²", False), ("B", "1.2 m/s²", True), ("C", "2.8 m/s²", False), ("D", "42 m/s²", False)]),
 ("mc", "A student walks towards a motion sensor at a steady speed. Which describes her distance-time graph?", [
   ("A", "A horizontal line", False), ("B", "A straight line sloping upwards", False), ("C", "A curve that gets steeper", False), ("D", "A straight line sloping downwards", True)]),
 ("mc", "Which quantity is given by the area under a speed-time graph?", [
   ("A", "Acceleration", False), ("B", "Distance travelled", True), ("C", "Speed", False), ("D", "Time taken", False)]),
 ("mc", "A ball is thrown straight up. What is its acceleration at its highest point?", [
   ("A", "0 m/s²", False), ("B", "10 m/s² upwards", False), ("C", "10 m/s² downwards", True), ("D", "It changes direction.", False)]),
]

BANNERS = {
 "2.1": ("big_robin", "How did a pilot end up in the wrong country?"),
 "2.2": ("big_robin", "What did his flight plan need besides a speed?"),
 "2.3": ("big_sonicwind", "How fast can a person stop and survive?"),
 "2.4": ("big_sonicwind", "What does a negative acceleration mean?"),
 "2.5": ("big_olympia", "Where was the fastest man on Earth fastest?"),
 "2.6": ("big_olympia", "What does a flat line on a speed-time graph mean?"),
 "2.7": ("big_prater", "Can a person run 42 km at one steady speed?"),
 "2.8": ("big_vacuum", "Do heavier objects fall faster?"),
}
COVER = ("big_robin", "Chapter 2", "Kinematics", "Revision sheet")
