# K223 Topic 11 revision guide: the content. Wording follows the teacher's voice (VOICE.md):
# teacher voice for headings and instructions, exam voice for questions, textbook voice for points and answers.
# Follows the two lesson decks (K223-T11-L1 and K223-T11-L2) and the N(A) Science (Physics) syllabus, Topic 11 D.C. Circuits.
NB = ' '
TITLE = "Topic 11: D.C. Circuits"

COMMAND = [
 ("State", "Give one fact, one name or one value. No reason is needed.", "State how a voltmeter is connected to measure the p.d. across a lamp. [1]", "In parallel with the lamp."),
 ("Draw", "Use the textbook symbols, straight wires and square corners. Join every part so that the circuit is complete.", "Draw a circuit diagram of a cell, a switch and a lamp in series. [2]", "A loop with the cell symbol, the switch symbol and the lamp symbol one after another, joined by straight wires."),
 ("Explain", "Give the reason. Join the science to what happens with because, so or therefore.", "Explain why every lamp on a series string goes out when one lamp burns out. [2]", "The lamps are in series, so there is only one path for the current. When one lamp burns out, the circuit is broken, so no current flows through any of the lamps."),
 ("Calculate", "Write the formula, put in the numbers, then give the answer with its unit.", "Calculate the effective resistance of a 4.0 Ω resistor and an 8.0 Ω resistor in series. [1]", "R = R₁ + R₂ = 4.0 + 8.0 = 12 Ω."),
 ("Suggest", "Use what you know in a new situation. More than one answer may be accepted.", "Suggest one advantage of connecting the lamps in a house in parallel. [1]", "Each lamp can be switched on and off on its own, because each lamp has its own path for the current."),
]

CHAINS = [
 ("Why the lamps go out in series", "[2]", [
   ("Say how the lamps are connected: \"The lamps are in series, so there is only one path for the current\".", 1),
   ("Say what the break does: \"When one lamp burns out, the circuit is broken, so no current flows through any of the lamps\".", 1)],
  "In a parallel circuit, each branch has its own path, so the other lamps stay lit."),
 ("Adding a lamp in series", "[2]", [
   ("\"Adding a lamp in series increases the effective resistance\".", 1),
   ("\"The p.d. of the cell stays the same, so the current decreases, and each lamp becomes dimmer\".", 1)],
  "The cell does not supply the same current to every circuit."),
 ("Adding a lamp in parallel", "[2]", [
   ("\"The p.d. across each branch is the same as the p.d. of the cell, so each lamp stays as bright\".", 1),
   ("\"The current from the cell is the sum of the branch currents, so the current from the cell increases\".", 1)],
  "Lamps in parallel do not share the p.d. of the cell."),
 ("Adding a resistor in parallel", "[2]", [
   ("\"Adding a resistor in parallel gives the current another path\".", 1),
   ("\"So the effective resistance decreases and the current from the source increases\".", 1)],
  "The effective resistance of resistors in parallel is smaller than the smallest resistance."),
]

WORKED = [
 ("The torch",
  "A 4.5 V battery is connected in series with a lamp and a resistor. The p.d. across the lamp is 3.0 V. Calculate the p.d. across the resistor. [1]",
  ["In series, the p.d.s add up to the p.d. across the whole circuit, so V = 4.5 V − 3.0 V = 1.5 V [1]"],
  "Say which rule you are using. The p.d.s add up in series. They are the same across branches in parallel."),
 ("The headlamps",
  "A 12 V car battery is connected to two headlamps in parallel. Each headlamp has a resistance of 2.4 Ω. Calculate the current from the battery. [3]",
  ["The p.d. across each headlamp is 12 V, so the current in each headlamp is I = V ÷ R = 12 V ÷ 2.4 Ω = 5.0 A [1]",
   "The branch currents add up: 5.0 A + 5.0 A [1]",
   "Current from the battery = 10 A [1]"],
  "You can also work out the effective resistance first: 1/R = 1/2.4 + 1/2.4, so R = 1.2 Ω and I = 12 ÷ 1.2 = 10 A. Both ways get the marks."),
]

SYMBOLS = [
 ("cell", "Cell", "batteries", "A long line and a short line. The long line is the positive terminal."),
 ("battery", "Battery", "batteries", "Two or more cells joined together."),
 ("swo", "Switch (open)", "switch", "The lever does not touch the second contact, so the circuit is broken."),
 ("lamp", "Lamp", "bulb", "A circle with a cross."),
 ("led", "Light-emitting diode (LED)", "led", "Two arrows pointing away show the light it gives out."),
 ("res", "Fixed resistor", "resistors", "A rectangle."),
 ("vres", "Variable resistor", "rheostat", "A rectangle with an arrow through it. Its resistance can be changed."),
 ("fuse", "Fuse", "fuse", "A rectangle with a wire running through it."),
 ("amm", "Ammeter", "ammeter", "A circle with the letter A. Connected in series."),
 ("vol", "Voltmeter", "multimeter", "A circle with the letter V. Connected in parallel."),
]

SECTIONS = [
{
 "id":"s1","num":"11.1","title":"How do we draw a circuit so that anyone can build it?",
 "cando":["I can draw circuit diagrams with cells, batteries, switches, lamps, LEDs, resistors, variable resistors, fuses, ammeters and voltmeters.",
          "I can state that charge flows only when there is a complete circuit.",
          "I can state that an ammeter is connected in series and a voltmeter is connected in parallel."],
 "points":[
  "A <b>circuit diagram</b> uses symbols to show how the components in a circuit are connected. Draw it with straight wires and square corners.",
  "A <b>cell</b> is drawn as a long line and a short line. The long line is the positive terminal. A <b>battery</b> is two or more cells joined together.",
  "Charge flows only when there is a <b>complete circuit</b>. When the switch is open, the circuit is broken and no current flows.",
  "An <b>ammeter</b> is connected in series with the lamp to measure the current in the lamp. A <b>voltmeter</b> is connected in parallel with the lamp to measure the p.d. across the lamp.",
 ],
 "frame":"An ammeter is connected in series with (the lamp) to measure the current in (the lamp). A voltmeter is connected in parallel with (the lamp) to measure the p.d. across (the lamp).",
 "symbols": SYMBOLS,
 "mistakes":[
  ("One wire from the cell to the lamp is enough to light the lamp.","Charge flows only when there is a complete circuit, from the cell, through the lamp and back to the cell."),
  ("The ammeter is connected across the lamp.","The ammeter is connected in series with the lamp, so the current in the lamp flows through it."),
  ("The voltmeter is connected in series with the lamp.","The voltmeter is connected in parallel with the lamp, across its two ends."),
 ],
 "practice":[
  {"t":"mc","stem":"Which symbol represents a variable resistor?","opts":[
    ("A rectangle.",False,"That is a fixed resistor."),
    ("A rectangle with a wire running through it.",False,"That is a fuse."),
    ("A rectangle with an arrow through it.",True,"Correct. The arrow shows that the resistance can be changed."),
    ("A circle with a cross.",False,"That is a lamp.")]},
  {"t":"mc","stem":"A student wants to measure the current in a motor and the p.d. across the motor. Which statement is correct?","opts":[
    ("The ammeter is in series with the motor, and the voltmeter is in parallel with the motor.",True,"Correct. The current in the motor flows through the ammeter, and the voltmeter is across the motor."),
    ("The ammeter is in parallel with the motor, and the voltmeter is in series with the motor.",False,"This is the wrong way round."),
    ("Both meters are in series with the motor.",False,"The voltmeter is connected across the motor, in parallel."),
    ("Both meters are in parallel with the motor.",False,"The current must flow through the ammeter, so it is in series.")]},
  {"t":"w","stem":"A cell, an open switch and a lamp are connected in one loop. Explain why the lamp does not light. [2]","pts":[
    "The switch is open, so the circuit is broken.",
    "Charge flows only when there is a complete circuit, so no current flows in the lamp."]},
 ]},
{
 "id":"s2","num":"11.2","title":"What happens to the current and the p.d. in a series circuit?",
 "cando":["I can state that the current at every point in a series circuit is the same.",
          "I can state that the sum of the p.d.s in a series circuit is equal to the p.d. across the whole circuit.",
          "I can calculate the effective resistance of resistors in series, and the current in a series circuit."],
 "points":[
  "In a <b>series circuit</b>, the components are connected one after another, so there is only one path for the current. If one lamp breaks, every lamp goes out.",
  "In a series circuit, the <b>current at every point is the same</b>. The current is not used up by the lamps.",
  "In a series circuit, the <b>sum of the p.d.s</b> across the components is equal to the p.d. across the whole circuit. V = V₁ + V₂.",
  "The effective resistance of resistors in series is the sum of their resistances. <b>R = R₁ + R₂</b>.",
  "Adding a lamp in series increases the effective resistance, so the current decreases and every lamp becomes dimmer.",
 ],
 "frame":"In a series circuit, the current at every point is the same. The sum of the p.d.s across the components is equal to the p.d. across the whole circuit.",
 "photos":[("fairylights","Many strings of fairy lights have their lamps joined in series."),("torch","The cells, the switch and the lamp of a torch are joined in series."),("ammeter","An ammeter in series reads the same current at every point of a series circuit.")],
 "calc":"calc_series.html",
 "mistakes":[
  ("The lamp nearer the positive terminal gets more current.","In a series circuit, the current at every point is the same."),
  ("Adding a lamp in series does not change the current.","Adding a lamp in series increases the effective resistance, so the current decreases."),
  ("In a series circuit, each lamp has the full p.d. of the cell.","In a series circuit, the p.d.s across the lamps add up to the p.d. across the whole circuit."),
 ],
 "practice":[
  {"t":"mc","stem":"Three identical lamps are connected in series with a battery. The current in the first lamp is 0.25 A. What is the current in the third lamp?","opts":[
    ("0.083 A",False,"The current is not shared between the lamps."),
    ("0.75 A",False,"The current does not add up along the circuit."),
    ("0.25 A",True,"Correct. In a series circuit, the current at every point is the same."),
    ("0 A",False,"Charge flows all the way round the complete circuit.")]},
  {"t":"mc","stem":"A 3.0 V cell is connected in series with a 2.0 Ω resistor and a 4.0 Ω resistor. What is the current in the circuit?","opts":[
    ("1.5 A",False,"You used only the 2.0 Ω resistor. The effective resistance is 6.0 Ω."),
    ("0.50 A",True,"Correct. R = 2.0 + 4.0 = 6.0 Ω, so I = 3.0 ÷ 6.0 = 0.50 A."),
    ("2.25 A",False,"You used the formula for resistors in parallel."),
    ("18 A",False,"You multiplied. I = V ÷ R.")]},
  {"t":"w","stem":"A third lamp is connected in series with two lamps that are lit by a cell. Explain why the lamps become dimmer. [2]","pts":[
    "Adding a lamp in series increases the effective resistance of the circuit.",
    "The p.d. of the cell stays the same, so the current decreases and each lamp becomes dimmer."]},
 ]},
{
 "id":"s3","num":"11.3","title":"What happens to the current and the p.d. in a parallel circuit?",
 "cando":["I can state that the sum of the currents in the separate branches of a parallel circuit is equal to the current from the source.",
          "I can state that the p.d. across the separate branches of a parallel circuit is the same.",
          "I can explain why lamps and sockets in a home are connected in parallel."],
 "points":[
  "In a <b>parallel circuit</b>, the components are connected in separate branches, so there is more than one path for the current. If one lamp breaks, the lamps in the other branches stay lit.",
  "In a parallel circuit, the <b>sum of the currents</b> in the separate branches is equal to the current from the source. I = I₁ + I₂.",
  "The <b>p.d. across the separate branches</b> of a parallel circuit is the same.",
  "Each lamp in parallel has the same p.d. as the cell, so adding a lamp in parallel does not make the first lamp dimmer. The current from the cell increases.",
  "The lamps and sockets in a home are connected in parallel, so each one can be switched on and off on its own, and each one gets the full p.d. of the supply.",
 ],
 "frame":"In a parallel circuit, the sum of the currents in the separate branches is equal to the current from the source. The p.d. across the separate branches of a parallel circuit is the same.",
 "photos":[("socket","The sockets in a home are connected in parallel."),("toaster","A toaster and a kettle plugged into the same supply are in parallel."),("bulb","A lamp in parallel stays as bright when another lamp is added.")],
 "mistakes":[
  ("Lamps in parallel share the p.d. of the cell.","Each lamp in parallel has the same p.d. as the cell."),
  ("The current from the cell is the same as the current in each branch.","The current from the cell is the sum of the currents in the branches."),
  ("Adding a lamp in parallel makes every lamp dimmer.","Adding a lamp in parallel leaves each lamp as bright, and the current from the cell increases."),
 ],
 "practice":[
  {"t":"mc","stem":"The two headlamps of a car are connected in parallel with the car battery. The current in each headlamp is 4.5 A. What is the current from the battery?","opts":[
    ("4.5 A",False,"That is the current in one headlamp."),
    ("2.25 A",False,"The branch currents add up."),
    ("9.0 A",True,"Correct. 4.5 + 4.5 = 9.0 A."),
    ("0 A",False,"Both headlamps are lit, so there is a current from the battery.")]},
  {"t":"mc","stem":"A heater and a lamp are connected in parallel with a 12 V supply. What is the p.d. across the lamp?","opts":[
    ("6.0 V",False,"The p.d. is not shared between the branches."),
    ("12 V",True,"Correct. The p.d. across the separate branches of a parallel circuit is the same."),
    ("24 V",False,"The p.d.s across the branches do not add up."),
    ("0 V",False,"The lamp is in a complete branch across the supply.")]},
  {"t":"w","stem":"A third lamp is connected in parallel with two lamps that are lit by a cell. Explain what happens to the current from the cell. [2]","pts":[
    "The p.d. across each branch stays the same, so the current in each of the first two lamps does not change.",
    "The current from the cell is the sum of the branch currents, so the current from the cell increases."]},
 ]},
{
 "id":"s4","num":"11.4","title":"How do we find the effective resistance and the current in a whole circuit?",
 "cando":["I can calculate the effective resistance of resistors in parallel using 1/R = 1/R₁ + 1/R₂.",
          "I can state that the effective resistance of resistors in parallel is smaller than the smallest resistance.",
          "I can calculate the current and the p.d. anywhere in a circuit with resistors in series and in parallel."],
 "points":[
  "For two resistors in parallel, <b>1/R = 1/R₁ + 1/R₂</b>. Work out 1/R first, then turn it upside down to get R.",
  "The effective resistance of resistors in parallel is <b>smaller than the smallest resistance</b>. Two identical resistors in parallel have half the resistance of one.",
  "Adding a resistor in parallel decreases the effective resistance, so the current from the source increases.",
  "For a whole circuit: find the effective resistance of each parallel part, add the parts in series, then use I = V ÷ R for the current from the source. Then use V = IR for each part.",
 ],
 "frame":"For two resistors in parallel, 1/R = 1/R₁ + 1/R₂. The effective resistance of resistors in parallel is smaller than the smallest resistance.",
 "photos":[("resistors","Resistors. Their coloured bands show their resistance."),("multimeter","A multimeter on its resistance setting measures the effective resistance.")],
 "calc":"calc_par.html",
 "mistakes":[
  ("Adding a resistor in parallel increases the resistance.","Adding a resistor in parallel decreases the effective resistance."),
  ("Two 6.0 Ω resistors in parallel have a resistance of 12 Ω.","Two 6.0 Ω resistors in parallel have an effective resistance of 3.0 Ω."),
  ("1/R = 1/6.0 + 1/3.0 = 0.50, so R = 0.50 Ω.","0.50 is 1/R. R = 1 ÷ 0.50 = 2.0 Ω."),
 ],
 "practice":[
  {"t":"mc","stem":"Two 6.0 Ω resistors are connected in parallel. What is their effective resistance?","opts":[
    ("12 Ω",False,"You added the resistances. That is the formula for series."),
    ("3.0 Ω",True,"Correct. 1/R = 1/6.0 + 1/6.0, so R = 3.0 Ω."),
    ("6.0 Ω",False,"The effective resistance is smaller than the smallest resistance."),
    ("36 Ω",False,"You multiplied the resistances.")]},
  {"t":"mc","stem":"A 12 V battery is connected to a 4.0 Ω resistor in series with two 8.0 Ω resistors in parallel. What is the current from the battery?","opts":[
    ("0.60 A",False,"You added all three resistances. The two 8.0 Ω resistors are in parallel."),
    ("3.0 A",False,"You left out the 4.0 Ω resistor in series."),
    ("1.5 A",True,"Correct. R = 4.0 + 4.0 = 8.0 Ω, so I = 12 ÷ 8.0 = 1.5 A."),
    ("96 A",False,"You multiplied. I = V ÷ R.")]},
  {"t":"w","stem":"A student needs an effective resistance of 3.0 Ω but has only 6.0 Ω resistors. Describe how the student can connect the resistors. [2]","pts":[
    "Connect two 6.0 Ω resistors in parallel.",
    "1/R = 1/6.0 + 1/6.0, so R = 3.0 Ω."]},
 ]},
]

MIXED = [
 {"t":"mc","stem":"One lamp is removed from a string of lamps, and every lamp on the string goes out. Which statement explains this?","opts":[
   ("The other lamps have used up all the current.",False,"The current is not used up by the lamps."),
   ("The lamps are in parallel, so each lamp has its own path.",False,"Then the other lamps would stay lit."),
   ("The lamps are in series, so removing one lamp breaks the only path for the current.",True,"Correct. In a series circuit there is only one path."),
   ("Removing a lamp makes the p.d. of the supply zero.",False,"The supply still has its p.d. There is no complete circuit.")]},
 {"t":"mc","stem":"Lamps X and Y are in series with a 6.0 V battery. The p.d. across lamp X is 2.5 V. What is the p.d. across lamp Y?","opts":[
   ("3.5 V",True,"Correct. 6.0 − 2.5 = 3.5 V."),
   ("2.5 V",False,"The two lamps need not have the same p.d."),
   ("6.0 V",False,"6.0 V is the p.d. across the whole circuit."),
   ("8.5 V",False,"The p.d.s add up to 6.0 V, so subtract.")]},
 {"t":"mc","stem":"Lamps X and Y are in parallel with a cell. The current from the cell is 0.90 A and the current in lamp X is 0.60 A. What is the current in lamp Y?","opts":[
   ("0.90 A",False,"That is the current from the cell."),
   ("1.5 A",False,"The branch currents add up to 0.90 A, so subtract."),
   ("0.45 A",False,"The current divides equally only when the branches are identical."),
   ("0.30 A",True,"Correct. 0.90 − 0.60 = 0.30 A.")]},
 {"t":"mc","stem":"A 6.0 V battery is connected to two 4.0 Ω resistors in parallel. What is the current from the battery?","opts":[
   ("0.75 A",False,"You used 8.0 Ω, the effective resistance for series."),
   ("3.0 A",True,"Correct. R = 2.0 Ω, so I = 6.0 ÷ 2.0 = 3.0 A."),
   ("1.5 A",False,"That is the current in one resistor."),
   ("12 A",False,"You multiplied. I = V ÷ R.")]},
 {"t":"mc","stem":"A 10 Ω resistor is connected to a battery. A second 10 Ω resistor is connected in parallel with it. What happens to the current from the battery?","opts":[
   ("It halves.",False,"Adding a resistor in parallel decreases the effective resistance."),
   ("It stays the same.",False,"The new branch carries its own current."),
   ("It doubles.",True,"Correct. The effective resistance halves to 5.0 Ω, so the current doubles."),
   ("It becomes zero.",False,"Both branches are complete circuits.")]},
 {"t":"w","stem":"The lamps in a house are connected in parallel. Suggest two advantages of connecting them in parallel instead of in series. [2]","pts":[
   "Each lamp can be switched on and off on its own, because each lamp has its own path for the current.",
   "Each lamp has the full p.d. of the supply, so each lamp is as bright as it is meant to be. If one lamp breaks, the other lamps stay lit."]},
]
for _d in (COMMAND, WORKED):
    pass
