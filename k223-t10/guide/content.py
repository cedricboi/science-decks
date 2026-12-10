# K223 Topic 10 revision guide: the content. Wording follows the teacher's voice (VOICE.md):
# teacher voice for headings and instructions, exam voice for questions, textbook voice for points and answers.
# Follows the two lesson decks (K223-T10-L1 and K223-T10-L2) and the N(A) Science (Physics) syllabus, Topic 10.

TITLE = "Topic 10: Electric Charge and Current of Electricity"

COMMAND = [
 ("State", "Give one fact, one name or one value. No reason is needed.", "State the unit of electric charge. [1]", "The coulomb (C)."),
 ("Describe", "Say what happens, step by step, in the right order.", "Describe what happens when two negatively charged balloons hang side by side. [1]", "The two balloons repel each other and move apart."),
 ("Explain", "Give the reason. Join the science to what happens with because, so or therefore.", "Explain why a polythene rod rubbed with a woollen cloth becomes negatively charged. [2]", "Electrons are transferred from the cloth to the rod. The rod gains electrons, so the rod becomes negatively charged."),
 ("Distinguish", "Give the difference between the two things, and say something about each one.", "Distinguish between conventional current and electron flow. [2]", "Conventional current flows from the positive terminal to the negative terminal. Electrons flow from the negative terminal to the positive terminal."),
 ("Calculate", "Write the formula, put in the numbers, then give the answer with its unit.", "Calculate the resistance of a lamp when the p.d. across it is 6.0 V and the current is 0.50 A. [2]", "R = V ÷ I = 6.0 V ÷ 0.50 A = 12 Ω."),
]

CHAINS = [
 ("Charging by rubbing", "[2]", [
   ("Say which way the electrons move, such as \"Electrons are transferred from the hair to the balloon\".", 1),
   ("Say what this does to each object, such as \"so the balloon becomes negatively charged and the hair becomes positively charged\".", 1)],
  "Only electrons move when objects are rubbed. Never write that protons or positive charges move."),
 ("Attract or repel", "[2]", [
   ("Name the charges, such as \"Both strips are negatively charged\".", 1),
   ("Use the rule, such as \"Like charges repel, so the strips move apart\".", 1)],
  "Like charges repel. Unlike charges attract."),
 ("E.m.f. or p.d.", "[1]", [
   ("Give the full definition: \"the work done per unit charge\", then say where: \"around a complete circuit\" for e.m.f., \"through the component\" for p.d.", 1)],
  "Both are measured in volts (V). A battery does not store charge. It does work to drive the charges round the circuit."),
 ("Resistance of a wire", "[2]", [
   ("Length: \"The longer the wire, the larger its resistance\".", 1),
   ("Area: \"The thicker the wire, the smaller its resistance\".", 1)],
  "Resistance is directly proportional to length and inversely proportional to cross-sectional area."),
]

WORKED = [
 ("The phone charger",
  "A phone charger gives a current of 2.0 A for 30 minutes. Calculate the charge that flows into the phone. [2]",
  ["Q = It, and 30 minutes = 30 × 60 = 1800 s [1]",
   "Q = 2.0 A × 1800 s = 3600 C [1]"],
  "Change the time to seconds before you multiply. Using 30 instead of 1800 loses the mark."),
 ("The kettle",
  "The heating element of a kettle has a resistance of 46 Ω. The p.d. across it is 230 V. Calculate the current in the element. [2]",
  ["R = V ÷ I, so I = V ÷ R [1]",
   "I = 230 V ÷ 46 Ω = 5.0 A [1]"],
  "Write the formula first, then the numbers with their units, then the answer with its unit."),
]

SECTIONS = [
{
 "id":"s1","num":"10.1","title":"What are electric charges, and how do they act on each other?",
 "cando":["I can state that there are positive and negative charges, measured in coulombs (C).",
          "I can state that like charges repel and unlike charges attract.",
          "I can explain how rubbing charges an object, by the transfer of electrons."],
 "points":[
  "There are two types of electric charge: <b>positive charge</b> and <b>negative charge</b>. Charge is measured in <b>coulombs (C)</b>.",
  "In an atom, the protons in the nucleus have a positive charge and the electrons have a negative charge. Neutrons have no charge.",
  "Rubbing two objects together transfers <b>electrons</b> from one object to the other. The object that gains electrons becomes negatively charged. The object that loses electrons becomes positively charged. Protons do not move.",
  "<b>Like charges repel. Unlike charges attract.</b> Two negatively charged balloons repel each other. A negatively charged balloon and positively charged hair attract each other.",
  "In a car factory, negatively charged paint droplets are attracted to the positively charged car body, so very little paint is wasted.",
 ],
 "frame":"When (a balloon) is rubbed with (hair), electrons are transferred from (the hair) to (the balloon). (The balloon) gains electrons, so (the balloon) becomes negatively charged. (The hair) loses electrons, so (the hair) becomes positively charged.",
 "photos":[("balloonhair","A balloon rubbed on hair. The hair is attracted to the balloon."),("comb","A plastic comb pulled through dry hair gains electrons."),("lightning","A lightning stroke carries charge from a cloud to the ground.")],
 "mistakes":[
  ("Rubbing makes new charge on the balloon.","Rubbing transfers electrons that were already in the hair to the balloon."),
  ("The hair becomes positive because it gains protons.","The hair becomes positively charged because it loses electrons. Protons do not move."),
  ("Two balloons with like charges attract each other.","Two balloons with like charges repel each other."),
 ],
 "practice":[
  {"t":"mc","stem":"A polythene rod is rubbed with a woollen cloth and becomes negatively charged. Which statement about the cloth is correct?","opts":[
    ("The cloth becomes negatively charged, because the cloth gains electrons.",False,"The electrons moved onto the rod, so the cloth lost electrons."),
    ("The cloth becomes positively charged, because the cloth loses electrons.",True,"Correct. Electrons are transferred from the cloth to the rod, so the cloth becomes positively charged."),
    ("The cloth has no charge, because only the rod is charged.",False,"The electrons that the rod gained came from the cloth, so the cloth is charged too."),
    ("The cloth becomes positively charged, because the cloth gains protons.",False,"Protons do not move when objects are rubbed.")]},
  {"t":"mc","stem":"Rod X repels rod Y. Rod Y attracts rod Z. Rod Z is negatively charged. What are the charges on rod X and rod Y?","opts":[
    ("X is negative and Y is negative.",False,"Y attracts the negative rod Z, so Y has an unlike charge."),
    ("X is positive and Y is negative.",False,"X repels Y, so X and Y have like charges."),
    ("X is negative and Y is positive.",False,"X repels Y, so X and Y have like charges."),
    ("X is positive and Y is positive.",True,"Correct. Y attracts the negative rod Z, so Y is positive. X repels Y, so X is positive too.")]},
  {"t":"w","stem":"Two strips of polythene are each rubbed with the same cloth and hung side by side. Explain why the strips move apart. [2]","pts":[
    "Both polythene strips gain electrons from the cloth, so both strips are negatively charged.",
    "Like charges repel, so the two strips move apart."]},
 ]},
{
 "id":"s2","num":"10.2","title":"What is an electric current, and which way does it flow?",
 "cando":["I can state that current is the rate of flow of charge, measured in amperes (A).",
          "I can distinguish between conventional current and electron flow.",
          "I can use Q = It."],
 "points":[
  "<b>Electric current</b> is the rate of flow of charge. Current is measured in <b>amperes (A)</b>. A current of 2 A means 2 coulombs of charge flow past a point every second.",
  "charge = current × time, or <b>Q = It</b>. The time must be in seconds.",
  "In metals, charge is carried by <b>electrons</b>. In electrolytes, such as salt solution, charge is carried by <b>ions</b>. In an ionised gas, charge is carried by both electrons and ions.",
  "<b>Conventional current</b> flows from the positive terminal of the cell, round the circuit, to the negative terminal, from higher to lower electric potential.",
  "<b>Electrons</b> flow from the negative terminal to the positive terminal, in the opposite direction to the conventional current.",
  "The current is not used up by a lamp. The current flowing into the lamp is equal to the current flowing out of the lamp.",
 ],
 "frame":"Conventional current flows from the positive terminal, round the circuit, to the negative terminal. Electrons flow from the negative terminal to the positive terminal, in the opposite direction to the conventional current.",
 "photos":[("copperwire","In copper wires, the charge is carried by electrons."),("batteries","Inside a cell, the electrolyte carries the charge by ions."),("neon","In the ionised gas of a neon lamp, both electrons and ions carry the charge.")],
 "calc":"calc_q.html",
 "mistakes":[
  ("The lamp uses up some of the current.","The current is not used up by the lamp. The current flowing into the lamp is equal to the current flowing out."),
  ("Electrons flow from the positive terminal to the negative terminal.","Electrons flow from the negative terminal to the positive terminal. Conventional current flows the other way."),
  ("Q = It = 0.50 A × 2 minutes = 1 C.","Change the time to seconds first: Q = 0.50 A × 120 s = 60 C."),
 ],
 "practice":[
  {"t":"mc","stem":"A current of 0.20 A flows through a lamp for 2.0 minutes. What is the charge that flows through the lamp?","opts":[
    ("0.40 C",False,"You used the time in minutes. 2.0 minutes is 120 s."),
    ("600 C",False,"You divided the time by the current. Q = It."),
    ("24 C",True,"Correct. Q = It = 0.20 × 120 = 24 C."),
    ("0.10 C",False,"You divided. Q = It, so multiply.")]},
  {"t":"mc","stem":"Ammeter P reads 0.30 A in the wire before a motor. What does ammeter Q read in the wire after the motor?","opts":[
    ("0.30 A",True,"Correct. The current is not used up by the motor."),
    ("0.15 A",False,"The motor does not use up any of the current."),
    ("0 A",False,"Charge flows all the way round the circuit, so the current after the motor is not zero."),
    ("0.60 A",False,"The motor does not add to the current.")]},
  {"t":"w","stem":"State one difference between conventional current and electron flow. [1]","pts":[
    "Conventional current flows from the positive terminal to the negative terminal, but electrons flow from the negative terminal to the positive terminal."]},
 ]},
{
 "id":"s3","num":"10.3","title":"What do the e.m.f. of a cell and the p.d. across a lamp tell us?",
 "cando":["I can state that e.m.f. is measured in volts (V).",
          "I can state that the p.d. across a component is the work done per unit charge in driving charge through it, measured in volts.",
          "I can explain why a cell does not store charge."],
 "points":[
  "The <b>electromotive force (e.m.f.)</b> of a source of electrical energy is measured in <b>volts (V)</b>.",
  "The e.m.f. of a source is the work done by the source in driving a unit charge around a complete circuit. A 1.5 V cell does 1.5 J of work on each coulomb of charge.",
  "The <b>potential difference (p.d.)</b> across a component is the work done per unit charge in driving charge through the component. P.d. is also measured in volts. A voltmeter is connected across the component.",
  "A small AA cell and a large D cell of the same type have the same e.m.f. of 1.5 V. The large cell can keep doing work for longer.",
  "A cell does not store charge. The charges are already in the wires and the components. The cell does work to drive the charges around the circuit.",
 ],
 "frame":"The p.d. across (the lamp) is (3.0 V), so (3.0 J) of work is done to drive each coulomb of charge through (the lamp).",
 "photos":[("cellsizes","A D cell, a C cell, an AA cell and an AAA cell all have an e.m.f. of 1.5 V."),("multimeter","A digital meter measures p.d. in volts."),("voltapile","Volta’s pile, the first battery.")],
 "mistakes":[
  ("A bigger cell has a bigger e.m.f.","A bigger cell of the same type has the same e.m.f. It can do work for longer."),
  ("A cell stores charge, and the charge is used up.","A cell does not store charge. The cell does work to drive the charges that are already in the circuit."),
  ("The p.d. flows through the lamp.","The current flows through the lamp. The p.d. is across the lamp."),
 ],
 "practice":[
  {"t":"mc","stem":"A cell has an e.m.f. of 1.5 V. Which statement about the cell is correct?","opts":[
    ("The cell stores 1.5 C of charge.",False,"A cell does not store charge."),
    ("The cell gives a current of 1.5 A to every circuit.",False,"The current depends on the resistance of the circuit."),
    ("The cell does 1.5 J of work to drive each coulomb of charge around a complete circuit.",True,"Correct. This is what an e.m.f. of 1.5 V means."),
    ("A bigger cell of the same type has an e.m.f. of 3.0 V.",False,"A bigger cell of the same type has the same e.m.f.")]},
  {"t":"mc","stem":"The p.d. across a motor is 6.0 V. What does this tell us?","opts":[
    ("6.0 J of work is done to drive each coulomb of charge through the motor.",True,"Correct. The p.d. is the work done per unit charge."),
    ("6.0 C of charge flows through the motor every second.",False,"That would be a current of 6.0 A."),
    ("The resistance of the motor is 6.0 Ω.",False,"Resistance is measured in ohms."),
    ("The motor stores 6.0 J of energy.",False,"The p.d. is the work done on each coulomb of charge.")]},
  {"t":"w","stem":"A torch is left on until its cell goes flat. A student says the cell has run out of charge. Explain why the student is wrong. [2]","pts":[
    "A cell does not store charge, because the charges are already in the wires and the lamp.",
    "The cell does work to drive the charges around the circuit, and it goes flat when it can no longer do this work."]},
 ]},
{
 "id":"s4","num":"10.4","title":"What is resistance, and what changes the resistance of a wire?",
 "cando":["I can state that resistance = p.d. ÷ current, measured in ohms (Ω).",
          "I can use R = V ÷ I.",
          "I can use the proportionality of resistance to length and cross-sectional area."],
 "points":[
  "<b>Resistance</b> = p.d. ÷ current, or <b>R = V ÷ I</b>. Resistance is measured in <b>ohms (Ω)</b>.",
  "For the same p.d., a larger resistance gives a smaller current. A battery does not supply the same current to every circuit.",
  "The resistance of a wire is directly <b>proportional</b> to its length. Doubling the length doubles the resistance.",
  "The resistance of a wire is inversely proportional to its <b>cross-sectional area</b>. Doubling the area halves the resistance.",
  "The resistance also depends on the material of the wire. Copper has a much smaller resistance than nichrome of the same size.",
 ],
 "frame":"The resistance of a wire is directly proportional to its length and inversely proportional to its cross-sectional area.",
 "photos":[("nichrome","Nichrome resistance wire in a heater frame."),("copperwire","A thick cable has a small resistance."),("toaster","The thin nichrome element of a toaster.")],
 "calc":"calc_r.html",
 "mistakes":[
  ("A thinner wire lets the current through more easily.","A thinner wire has a larger resistance, so the current is smaller."),
  ("The length of a wire does not change its resistance.","The longer the wire, the larger its resistance."),
  ("R = V × I","R = V ÷ I. Divide the p.d. by the current."),
 ],
 "practice":[
  {"t":"mc","stem":"The p.d. across a heater is 12 V and the current in it is 4.0 A. What is the resistance of the heater?","opts":[
    ("48 Ω",False,"You multiplied. R = V ÷ I."),
    ("3.0 Ω",True,"Correct. R = 12 ÷ 4.0 = 3.0 Ω."),
    ("0.33 Ω",False,"You divided the current by the p.d."),
    ("16 Ω",False,"You added. R = V ÷ I.")]},
  {"t":"mc","stem":"Wire P and wire Q are made of the same metal and have the same length. Wire Q has twice the cross-sectional area of wire P. The resistance of wire P is 6.0 Ω. What is the resistance of wire Q?","opts":[
    ("12 Ω",False,"A thicker wire has a smaller resistance."),
    ("6.0 Ω",False,"The area has changed, so the resistance changes."),
    ("1.5 Ω",False,"Twice the area halves the resistance once."),
    ("3.0 Ω",True,"Correct. Twice the area gives half the resistance.")]},
  {"t":"w","stem":"Suggest why the cables that carry large currents into a building are thick. [2]","pts":[
    "A thicker cable has a larger cross-sectional area, so the cable has a smaller resistance.",
    "With a smaller resistance, a large current can flow through the cable."]},
 ]},
]

MIXED = [
 {"t":"mc","stem":"Two balloons are each rubbed on a woollen jumper and both become negatively charged. They are hung side by side. What happens?","opts":[
   ("The balloons move together, because unlike charges attract.",False,"Both balloons have the same type of charge."),
   ("The balloons move apart, because like charges repel.",True,"Correct. Like charges repel."),
   ("The balloons move together, because like charges attract.",False,"Like charges repel."),
   ("The balloons do not move, because the charge stays on the jumper.",False,"Electrons were transferred to the balloons.")]},
 {"t":"mc","stem":"A cell is joined to a lamp with copper wires. Which statement about the charges in the wires is correct?","opts":[
   ("Electrons flow from the positive terminal to the negative terminal.",False,"That is the direction of the conventional current."),
   ("Protons flow from the positive terminal to the negative terminal.",False,"Protons stay in the nucleus."),
   ("Electrons flow from the negative terminal to the positive terminal.",True,"Correct. Electrons flow opposite to the conventional current."),
   ("Ions flow through the copper wires.",False,"Ions carry charge in electrolytes. In metals, electrons carry the charge.")]},
 {"t":"mc","stem":"A lightning stroke carries 20 C of charge in 0.0010 s. What is the current?","opts":[
   ("0.020 A",False,"You multiplied. I = Q ÷ t."),
   ("20 000 A",True,"Correct. I = 20 ÷ 0.0010 = 20 000 A."),
   ("0.000 05 A",False,"You divided the time by the charge."),
   ("20 A",False,"Divide the charge by the time.")]},
 {"t":"mc","stem":"A 2.0 m length of resistance wire has a resistance of 8.0 Ω. What is the resistance of a 0.50 m length of the same wire?","opts":[
   ("32 Ω",False,"A shorter wire has a smaller resistance."),
   ("4.0 Ω",False,"0.50 m is a quarter of 2.0 m, not a half."),
   ("8.0 Ω",False,"The length has changed, so the resistance changes."),
   ("2.0 Ω",True,"Correct. A quarter of the length gives a quarter of the resistance.")]},
 {"t":"mc","stem":"A current of 0.20 A flows through a resistor of 15 Ω. What is the p.d. across the resistor?","opts":[
   ("3.0 V",True,"Correct. V = IR = 0.20 × 15 = 3.0 V."),
   ("75 V",False,"You divided the resistance by the current. V = I × R."),
   ("0.013 V",False,"You divided. V = I × R."),
   ("15.2 V",False,"You added. V = I × R.")]},
 {"t":"w","stem":"Describe how the resistance of a wire depends on its length and on its cross-sectional area. [2]","pts":[
   "The longer the wire, the larger its resistance. The resistance is directly proportional to the length.",
   "The thicker the wire, the smaller its resistance. The resistance is inversely proportional to the cross-sectional area."]},
]
