# K223 Topic 11 revision sheet: fill in the blanks. [[answer|other accepted answer]] makes a blank.
# Teacher's voice: textbook voice for notes, exam voice for questions, plain full sentences. Bulleted notes, no word bank.

PAGES = [
 # ---------- page 1: 11.1 ----------
 [
  ("part", "11.1", "Circuit diagrams"),
  ("photo", "multimeter", "Fig. 1.1 A digital multimeter connected to a cell.", "right"),
  ("cloze", [
   "A circuit diagram uses [[symbols|symbol]] to show how the components in a circuit are connected.",
   "A cell is drawn as a long line and a short line. The [[long]] line is the positive terminal.",
   "A [[battery]] is two or more cells joined together.",
   "Charge flows only when there is a [[complete]] circuit. When the switch is open, the circuit is [[broken]] and no current flows.",
   "An ammeter is connected in [[series]] with the lamp to measure the current in the lamp.",
   "A voltmeter is connected in [[parallel]] with the lamp to measure the [[p.d.|pd|potential difference]] across the lamp.",
  ]),
  ("table", ["What the symbol looks like", "Component"], [
   ["A circle with a cross", "[[lamp]]"],
   ["A rectangle with an arrow through it", "[[variable resistor]]"],
   ["A rectangle with a wire running through it", "[[fuse]]"],
   ["A triangle and a bar with two arrows pointing away", "[[light-emitting diode|LED|light emitting diode]]"],
  ]),
  ("draw", "Draw a circuit diagram of a battery of two cells, a switch, a lamp and an ammeter that measures the current in the lamp. Tap Write to draw with your finger or pencil.", 150),
  ("ticket", "11.1", [
   ("mc", "A student wants to measure the current in a motor and the p.d. across the motor. Which statement is correct?", [
     ("A", "The ammeter is in parallel with the motor, and the voltmeter is in series with the motor.", False),
     ("B", "The ammeter is in series with the motor, and the voltmeter is in parallel with the motor.", True),
     ("C", "Both meters are in series with the motor.", False),
     ("D", "Both meters are in parallel with the motor.", False)]),
  ]),
 ],
 # ---------- page 2: 11.2 ----------
 [
  ("part", "11.2", "Series circuits"),
  ("photo", "fairylights", "Fig. 2.1 Many strings of fairy lights have their lamps joined in series.", "right"),
  ("cloze", [
   "In a series circuit, the components are connected one after another, so there is only [[one]] path for the current.",
   "In a series circuit, the current at every point is the [[same]].",
   "In a series circuit, the [[sum]] of the p.d.s across the components is equal to the p.d. across the whole circuit.",
   "The effective resistance of resistors in series is the [[sum]] of their resistances. R = R₁ [[+]] R₂.",
   "Adding a lamp in series [[increases]] the effective resistance, so the current [[decreases]].",
   "When one lamp in a series string burns out, the circuit is [[broken]], so [[every|all|every lamp]] lamp on the string goes out.",
  ]),
  ("calc", "A 6.0 V battery is connected in series with a 4.0 Ω resistor and an 8.0 Ω resistor.", [
   "R = R₁ + R₂ = 4.0 + 8.0 = [[12]] Ω",
   "I = V ÷ R = 6.0 ÷ 12 = [[0.50|0.5]] A",
   "The p.d. across the 4.0 Ω resistor: V = IR = 0.50 × 4.0 = [[2.0|2]] V",
  ]),
  ("key", "In a series circuit, the current at every point is the same. The sum of the p.d.s across the components is equal to the p.d. across the whole circuit."),
  ("ticket", "11.2", [
   ("mc", "Lamps X and Y are in series with a 6.0 V battery. The p.d. across lamp X is 2.5 V. What is the p.d. across lamp Y?", [
     ("A", "2.5 V", False),
     ("B", "6.0 V", False),
     ("C", "3.5 V", True),
     ("D", "8.5 V", False)]),
  ]),
 ],
 # ---------- page 3: 11.3 ----------
 [
  ("part", "11.3", "Parallel circuits"),
  ("photo", "socket", "Fig. 3.1 The sockets in a home are connected in parallel.", "right"),
  ("cloze", [
   "In a parallel circuit, the components are connected in separate [[branches|branch]], so there is more than one path for the current.",
   "In a parallel circuit, the sum of the currents in the separate branches is [[equal]] to the current from the source.",
   "The p.d. across the separate branches of a parallel circuit is the [[same]].",
   "Each lamp in parallel has the same p.d. as the cell, so adding a lamp in parallel does not make the first lamp [[dimmer]].",
   "When another lamp is added in parallel, the current from the cell [[increases]].",
   "If one lamp in a parallel circuit breaks, the lamps in the other branches stay [[lit|on]].",
  ]),
  ("table", ["Lamps X and Y in parallel with a 3.0 V cell", "Value"], [
   ["Current from the cell 0.90 A, current in lamp X 0.60 A. Current in lamp Y", "[[0.30|0.3]] A"],
   ["P.d. across lamp X", "[[3.0|3]] V"],
   ["P.d. across lamp Y", "[[3.0|3]] V"],
  ]),
  ("key", "In a parallel circuit, the sum of the currents in the separate branches is equal to the current from the source. The p.d. across the separate branches of a parallel circuit is the same."),
  ("ticket", "11.3", [
   ("mc", "The two headlamps of a car are connected in parallel with the car battery. The current in each headlamp is 4.5 A. What is the current from the battery?", [
     ("A", "9.0 A", True),
     ("B", "4.5 A", False),
     ("C", "2.25 A", False),
     ("D", "0 A", False)]),
  ]),
 ],
 # ---------- page 4: 11.4 ----------
 [
  ("part", "11.4", "Effective resistance"),
  ("photo", "resistors", "Fig. 4.1 Resistors. Their coloured bands show their resistance.", "right"),
  ("cloze", [
   "For two resistors in parallel, 1/R = 1/R₁ [[+]] 1/R₂.",
   "The effective resistance of resistors in parallel is [[smaller|less]] than the smallest resistance.",
   "Two identical resistors in parallel have [[half]] the resistance of one of them.",
   "Adding a resistor in parallel [[decreases]] the effective resistance, so the current from the source [[increases]].",
  ]),
  ("calc", "A 6.0 V battery is connected to a 6.0 Ω resistor and a 3.0 Ω resistor in parallel.", [
   "1/R = 1/6.0 + 1/3.0 = [[0.50|0.5]]",
   "R = 1 ÷ 0.50 = [[2.0|2]] Ω",
   "I = V ÷ R = 6.0 ÷ 2.0 = [[3.0|3]] A",
  ]),
  ("table", ["Resistors", "Effective resistance"], [
   ["6.0 Ω and 6.0 Ω in parallel", "[[3.0|3]] Ω"],
   ["12 Ω and 12 Ω in parallel", "[[6.0|6]] Ω"],
   ["4.0 Ω in series with two 8.0 Ω in parallel", "[[8.0|8]] Ω"],
  ]),
  ("ticket", "11.4", [
   ("mc", "A 6.0 V battery is connected to two 4.0 Ω resistors in parallel. What is the current from the battery?", [
     ("A", "0.75 A", False),
     ("B", "1.5 A", False),
     ("C", "12 A", False),
     ("D", "3.0 A", True)]),
  ]),
 ],
]

FINAL = [
 ("mc", "Which symbol represents a fuse?", [
   ("A", "A rectangle.", False),
   ("B", "A rectangle with a wire running through it.", True),
   ("C", "A rectangle with an arrow through it.", False),
   ("D", "A circle with a cross.", False)]),
 ("mc", "Three identical lamps are in series with a battery. The current in the first lamp is 0.25 A. What is the current in the third lamp?", [
   ("A", "0.083 A", False),
   ("B", "0.75 A", False),
   ("C", "0 A", False),
   ("D", "0.25 A", True)]),
 ("mc", "A 3.0 V cell is connected in series with a 2.0 Ω resistor and a 4.0 Ω resistor. What is the current in the circuit?", [
   ("A", "0.50 A", True),
   ("B", "1.5 A", False),
   ("C", "2.25 A", False),
   ("D", "18 A", False)]),
 ("mc", "A heater and a lamp are connected in parallel with a 12 V supply. What is the p.d. across the lamp?", [
   ("A", "6.0 V", False),
   ("B", "12 V", True),
   ("C", "24 V", False),
   ("D", "0 V", False)]),
 ("mc", "Two 6.0 Ω resistors are connected in parallel. What is their effective resistance?", [
   ("A", "12 Ω", False),
   ("B", "6.0 Ω", False),
   ("C", "3.0 Ω", True),
   ("D", "36 Ω", False)]),
 ("mc", "A 12 V battery is connected to a 4.0 Ω resistor in series with two 8.0 Ω resistors in parallel. What is the current from the battery?", [
   ("A", "0.60 A", False),
   ("B", "1.5 A", True),
   ("C", "3.0 A", False),
   ("D", "96 A", False)]),
]

BANNERS = {
 "11.1": ("big_multimeter", "What does a lamp need before charge can flow through it?"),
 "11.2": ("big_fairylights", "Why did the whole string of lamps go dark?"),
 "11.3": ("big_socket", "Why do the other lamps stay lit when one is switched off?"),
 "11.4": ("big_resistors", "Why does adding a resistor in parallel lower the resistance?"),
}
COVER = ("big_xmastree", "Topic 11", "D.C. Circuits", "Revision sheet")
