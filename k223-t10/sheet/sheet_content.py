# K223 Topic 10 revision sheet: fill in the blanks. [[answer|other accepted answer]] makes a blank.
# Teacher's voice: textbook voice for notes, exam voice for questions, plain full sentences. Bulleted notes, no word bank.

PAGES = [
 # ---------- page 1: 10.1 ----------
 [
  ("part", "10.1", "Electric charge"),
  ("photo", "balloonhair", "Fig. 1.1 A balloon rubbed on hair. The hair is attracted to the balloon.", "right"),
  ("cloze", [
   "There are two types of electric charge: [[positive]] charge and [[negative]] charge.",
   "Charge is measured in [[coulombs|coulomb|C]] (C).",
   "In an atom, the protons have a positive charge and the [[electrons|electron]] have a negative charge.",
   "Rubbing two objects together transfers [[electrons]] from one object to the other. [[Protons|protons]] do not move.",
   "When a balloon is rubbed with hair (Fig. 1.1), the balloon [[gains]] electrons, so the balloon becomes [[negatively]] charged. The hair [[loses]] electrons, so the hair becomes [[positively]] charged.",
   "Like charges [[repel]]. Unlike charges [[attract]].",
  ]),
  ("key", "When (a balloon) is rubbed with (hair), electrons are transferred from (the hair) to (the balloon)."),
  ("ticket", "10.1", [
   ("mc", "Two polythene strips are each rubbed with the same cloth and become negatively charged. They are hung side by side. What happens?", [
     ("A", "The strips move together, because like charges attract.", False),
     ("B", "The strips move apart, because like charges repel.", True),
     ("C", "The strips move together, because unlike charges attract.", False),
     ("D", "The strips do not move, because the charge stays on the cloth.", False)]),
  ]),
 ],
 # ---------- page 2: 10.2 ----------
 [
  ("part", "10.2", "Conventional current and electron flow"),
  ("photo", "copperwire", "Fig. 2.1 The copper wires inside an electrical cable.", "right"),
  ("cloze", [
   "Electric current is the rate of flow of [[charge]]. Current is measured in [[amperes|ampere|amps|A]] (A).",
   "In metals, such as the copper wires in Fig. 2.1, charge is carried by [[electrons]]. In electrolytes, charge is carried by [[ions]].",
   "In an ionised gas, charge is carried by both [[electrons]] and [[ions]].",
   "Conventional current flows from the [[positive]] terminal, round the circuit, to the [[negative]] terminal.",
   "Electrons flow from the [[negative]] terminal to the [[positive]] terminal, in the [[opposite]] direction to the conventional current.",
   "The current is not [[used up]] by a lamp. The current flowing into the lamp is [[equal]] to the current flowing out of the lamp.",
  ]),
  ("calc", "A phone charger gives a current of 2.0 A for 30 minutes.", [
   "charge = current × [[time]], or Q = [[It|I × t|I x t]]",
   "t = 30 × 60 = [[1800]] s",
   "Q = 2.0 A × 1800 s = [[3600]] C",
  ]),
  ("ticket", "10.2", [
   ("mc", "Ammeter P reads 0.30 A in the wire before a motor. What does ammeter Q read in the wire after the motor?", [
     ("A", "0.15 A", False),
     ("B", "0 A", False),
     ("C", "0.30 A", True),
     ("D", "0.60 A", False)]),
  ]),
 ],
 # ---------- page 3: 10.3 ----------
 [
  ("part", "10.3", "Electromotive force and potential difference"),
  ("photo", "cellsizes", "Fig. 3.1 A D cell, a C cell, an AA cell and an AAA cell.", "right"),
  ("cloze", [
   "The electromotive force (e.m.f.) of a source of electrical energy is measured in [[volts|volt|V]] (V).",
   "The e.m.f. of a source is the [[work done]] by the source in driving a unit [[charge]] around a complete circuit.",
   "The potential difference (p.d.) across a component is the work done per unit charge in driving charge [[through]] the component. P.d. is also measured in [[volts|volt|V]].",
   "All the cells in Fig. 3.1 have the [[same]] e.m.f. of 1.5 V. A bigger cell can keep doing work for longer.",
   "A cell does not store [[charge]]. The charges are already in the wires. The cell does [[work]] to drive the charges around the circuit.",
  ]),
  ("key", "The p.d. across (the lamp) is (3.0 V), so (3.0 J) of work is done to drive each coulomb of charge through (the lamp)."),
  ("ticket", "10.3", [
   ("mc", "A cell has an e.m.f. of 1.5 V. Which statement about the cell is correct?", [
     ("A", "The cell stores 1.5 C of charge.", False),
     ("B", "The cell gives a current of 1.5 A to every circuit.", False),
     ("C", "A larger cell of the same type has a larger e.m.f.", False),
     ("D", "The cell does 1.5 J of work to drive each coulomb of charge around a complete circuit.", True)]),
  ]),
 ],
 # ---------- page 4: 10.4 ----------
 [
  ("part", "10.4", "Resistance"),
  ("photo", "nichrome", "Fig. 4.1 Nichrome resistance wire.", "right"),
  ("cloze", [
   "Resistance = [[p.d.|pd|potential difference]] ÷ current, or R = V ÷ I. Resistance is measured in [[ohms|ohm|Ω]] (Ω).",
   "For the same p.d., a larger resistance gives a [[smaller]] current.",
   "The resistance of a wire is directly proportional to its [[length]]. Doubling the length [[doubles]] the resistance.",
   "The resistance of a wire is inversely proportional to its [[cross-sectional area|cross sectional area|area]]. Doubling the area [[halves]] the resistance.",
  ]),
  ("calc", "The p.d. across a lamp is 6.0 V and the current in it is 0.50 A.", [
   "R = [[V]] ÷ [[I]]",
   "R = 6.0 V ÷ 0.50 A = [[12]] Ω",
  ]),
  ("table", ["Change to a nichrome wire of 4.0 Ω", "New resistance"], [
   ["The length is doubled.", "[[8.0|8]] Ω"],
   ["The length is halved.", "[[2.0|2]] Ω"],
   ["The cross-sectional area is doubled.", "[[2.0|2]] Ω"],
  ]),
  ("ticket", "10.4", [
   ("mc", "The p.d. across a heater is 12 V and the current in it is 4.0 A. What is the resistance of the heater?", [
     ("A", "3.0 Ω", True),
     ("B", "48 Ω", False),
     ("C", "0.33 Ω", False),
     ("D", "16 Ω", False)]),
  ]),
 ],
]

FINAL = [
 ("mc", "A comb is pulled through dry hair and becomes negatively charged. Which statement explains this?", [
   ("A", "The comb gains protons from the hair.", False),
   ("B", "The comb loses electrons to the hair.", False),
   ("C", "The comb gains electrons from the hair.", True),
   ("D", "The rubbing makes new electrons on the comb.", False)]),
 ("mc", "A charge of 15 C flows through a lamp in 60 s. What is the current in the lamp?", [
   ("A", "900 A", False),
   ("B", "0.25 A", True),
   ("C", "4.0 A", False),
   ("D", "75 A", False)]),
 ("mc", "Which statement about the electrons in the copper wires of a circuit is correct?", [
   ("A", "They flow from the negative terminal to the positive terminal.", True),
   ("B", "They flow from the positive terminal to the negative terminal.", False),
   ("C", "They flow from both terminals towards the lamp.", False),
   ("D", "They do not move.", False)]),
 ("mc", "The p.d. across a motor is 6.0 V. What does this tell us?", [
   ("A", "6.0 C of charge flows through the motor every second.", False),
   ("B", "The resistance of the motor is 6.0 Ω.", False),
   ("C", "6.0 J of work is done to drive each coulomb of charge through the motor.", True),
   ("D", "The motor stores 6.0 J of energy.", False)]),
 ("mc", "The heating element of a kettle has a resistance of 46 Ω and the p.d. across it is 230 V. What is the current?", [
   ("A", "0.20 A", False),
   ("B", "10 580 A", False),
   ("C", "276 A", False),
   ("D", "5.0 A", True)]),
 ("mc", "A 2.0 m length of resistance wire has a resistance of 8.0 Ω. What is the resistance of a 0.50 m length of the same wire?", [
   ("A", "2.0 Ω", True),
   ("B", "4.0 Ω", False),
   ("C", "16 Ω", False),
   ("D", "32 Ω", False)]),
]

BANNERS = {
 "10.1": ("big_lightning", "Why do two charged balloons push apart?"),
 "10.2": ("big_apollostorm", "What flowed through Apollo 12 when lightning struck?"),
 "10.3": ("big_voltapile", "What did Volta’s pile do to the charges?"),
 "10.4": ("big_nichrome", "Why does a longer wire make a lamp dimmer?"),
}
COVER = ("big_apollolaunch", "Topic 10", "Electric Charge and Current of Electricity", "Revision sheet")
