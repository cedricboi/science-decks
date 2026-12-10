# G1 Chapter 2 Electricity revision sheet: fill in the blanks. [[answer|other accepted answer]] makes a blank.
# Teacher's voice: textbook voice for notes, exam voice for questions, plain full sentences. Follows the six lesson decks.

PAGES = [
 [
  ("part", "2.1", "Measuring current, voltage and resistance"),
  ("photo", "multimeter", "Fig. 1.1 A digital multimeter.", "right"),
  ("cloze", [
   "[[Current]] is the rate of flow of electrical charges in a [[closed]] circuit.",
   "In a closed circuit, the current passes from the [[positive|+]] terminal to the [[negative|−|-]] terminal.",
   "The unit of current is the [[ampere|amperes]] (A). 1 A = [[1000|1 000]] mA.",
   "An ammeter measures the current passing through a component. It must be connected in [[series]] to the component.",
   "[[Voltage]] provides the energy needed for current to pass through a closed circuit. Its unit is the [[volt|volts]] (V).",
   "A voltmeter measures the voltage across a component. It must be connected in [[parallel]] to the component.",
  ]),
  ("key", "An (ammeter) measures the (current passing through) a component. It must be connected in (series) to the component."),
 ],
 [
  ("part", "2.1", "Resistance"),
  ("cloze", [
   "[[Resistance]] opposes current in a circuit. Its unit is the [[ohm|ohms]] (Ω). 1 kΩ = [[1000|1 000]] Ω.",
   "The higher the resistance in a circuit, the [[lower]] the current passing through it.",
   "A [[fixed]] resistor has a resistance that cannot be changed. A [[variable]] resistor has a resistance that can be adjusted.",
   "A multimeter measures the resistance of a component only when no electric [[cell|cells]] or other power source is connected to it.",
  ]),
  ("table", ["Quantity", "Unit and symbol", "Instrument", "How it is connected"], [
   ["Current", "ampere ([[A]])", "[[ammeter|Ammeter]]", "in series"],
   ["Voltage", "[[volt|volts]] (V)", "voltmeter", "in [[parallel]]"],
   ["Resistance", "[[ohm|ohms]] (Ω)", "multimeter", "with no power source connected"],
  ]),
  ("ticket", "2.1", [
   ("mc", "Two ammeters are in series with a lamp, one before it and one after it. The one before reads 0.25 A. What does the one after read?", [
     ("A", "0 A", False), ("B", "Less than 0.25 A", False), ("C", "0.25 A", True), ("D", "0.50 A", False)]),
  ]),
 ],
 [
  ("part", "2.2", "Circuit diagrams, series and parallel"),
  ("table", ["Component", "Function"], [
   ["Battery", "Made from more than one electric [[cell]]."],
   ["Switch", "[[Closes]] and opens the circuit it is connected to."],
   ["Lamp", "Produces [[light]] when a current passes through it."],
   ["Bell", "Produces [[sound]] when a current passes through it."],
   ["Variable resistor", "Provides a resistance that can be [[adjusted]]."],
   ["Fuse", "Breaks the circuit when the current becomes too [[large|high|big]]."],
  ]),
  ("cloze", [
   "In a [[series]] circuit, the components are connected in a single path.",
   "In a [[parallel]] circuit, the components are connected to form two or more paths.",
   "Circuits are classified by the number of [[paths]] for current, not by how they are drawn.",
  ]),
  ("ticket", "2.2", [
   ("mc", "One lamp in a string of lights is removed and every other lamp goes out. How are the lamps connected?", [
     ("A", "In parallel, because each lamp is on its own path", False), ("B", "In series, because there is a single path", True),
     ("C", "In parallel, because there is a single path", False), ("D", "In series, because there are many lamps", False)]),
  ]),
 ],
 [
  ("part", "2.3", "Current and voltage in series and parallel"),
  ("photo", "twolamps", "Fig. 3.1 Lamps in a circuit.", "right"),
  ("cloze", [
   "There is only one path in a series circuit, so the current is the [[same]] at every point of a series circuit.",
   "The current through the power source is the [[sum]] of the currents in the separate branches of a parallel circuit.",
   "In a series circuit, the voltage across the power source is equal to the [[sum]] of the voltages across all the other components.",
   "The voltage is the [[same]] across the separate branches of a parallel circuit.",
  ]),
  ("calc", "The currents in the two branches of a parallel circuit are 0.35 A and 0.15 A.", [
   "Current through the power source = 0.35 A + 0.15 A = [[0.50|0.5]] A",
  ]),
  ("calc", "A 4.5 V battery is connected to two lamps in series. The voltage across lamp 1 is 2.0 V.", [
   "Voltage across lamp 2 = 4.5 V − 2.0 V = [[2.5]] V",
  ]),
 ],
 [
  ("part", "2.3", "Effective resistance and homes"),
  ("cloze", [
   "Effective resistance is the resistance across all the electrical [[components]] in a circuit.",
   "When the number of resistors connected in series increases, the effective resistance [[increases]].",
   "When the number of resistors connected in parallel increases, the effective resistance [[decreases]].",
   "The cells, switch and lamp of a torch are connected in [[series]].",
   "Household appliances are connected in [[parallel]]. Each appliance can be switched on and off [[individually]].",
   "When one household appliance is [[faulty]], the other household appliances are not affected.",
  ]),
  ("key", "Household appliances are connected in parallel, so each appliance can be switched on and off individually."),
  ("ticket", "2.3", [
   ("mc", "Two identical 100 Ω resistors are connected in parallel. What is their effective resistance?", [
     ("A", "200 Ω", False), ("B", "100 Ω", False), ("C", "More than 100 Ω", False), ("D", "Less than 100 Ω", True)]),
  ]),
 ],
 [
  ("part", "2.4", "Voltage rating, power rating and P = IV"),
  ("photo", "ratingplate", "Fig. 4.1 The information label on an appliance.", "right"),
  ("cloze", [
   "The [[voltage]] rating tells us the voltage the appliance is designed to be used with.",
   "If the appliance is used with a higher voltage, the current passing through it would be too [[large|high|big]] and may damage it.",
   "With a power rating of 1200 W, the appliance converts [[1200|1 200]] J of electrical energy to other forms of energy in one [[second]].",
   "Power = current × [[voltage]], P = IV.",
  ]),
  ("calc", "The current through a lamp is 0.50 A and the voltage across it is 6.0 V.", [
   "P = I × V = 0.50 A × 6.0 V = [[3.0|3]] W",
  ]),
  ("calc", "A 920 W toaster is used with the 230 V mains.", [
   "I = [[P]] ÷ V = 920 W ÷ 230 V = [[4.0|4]] A",
  ]),
 ],
 [
  ("part", "2.5", "Cost of electricity and saving energy"),
  ("cloze", [
   "Electrical energy in households is measured in [[kilowatt-hours|kilowatt-hour|kW h|kWh]] (kW h).",
   "Electrical energy used (kW h) = power (kW) × [[time]] (h).",
   "Cost = cost of 1 kW h × electrical [[energy]] used in kW h.",
   "An appliance with more [[ticks|tick]] on its energy label has higher energy efficiency.",
   "Reducing electrical energy wastage reduces the cost of electricity and conserves [[fossil]] fuels.",
  ]),
  ("calc", "A 1.2 kW air-conditioner is used for 8 hours. 1 kW h costs $0.2859.", [
   "Energy = 1.2 kW × 8 h = [[9.6]] kW h",
   "Cost = 0.2859 × 9.6 = $[[2.74]] (to the nearest cent)",
  ]),
  ("ticket", "2.5", [
   ("mc", "Which quantity is measured in kilowatt-hours (kW h)?", [
     ("A", "Power", False), ("B", "Current", False), ("C", "Electrical energy", True), ("D", "Voltage", False)]),
  ]),
 ],
]

FINAL = [
 ("mc", "Which instrument measures the voltage across a lamp, and how is it connected?", [
   ("A", "An ammeter, in series", False), ("B", "A voltmeter, in series", False), ("C", "An ammeter, in parallel", False), ("D", "A voltmeter, in parallel", True)]),
 ("mc", "A variable resistor in series with a lamp is adjusted so its resistance increases. What happens?", [
   ("A", "The current decreases and the lamp is dimmer.", True), ("B", "The current increases and the lamp is brighter.", False),
   ("C", "The current stays the same and the lamp is dimmer.", False), ("D", "The current decreases and the lamp is brighter.", False)]),
 ("mc", "Two lamps are in parallel with a 6.0 V battery. What is the voltage across each lamp?", [
   ("A", "3.0 V", False), ("B", "6.0 V", True), ("C", "12 V", False), ("D", "0 V", False)]),
 ("mc", "Why are household appliances connected in parallel?", [
   ("A", "So that they share the voltage", False), ("B", "So that each can be switched on and off individually", True),
   ("C", "So that the current is the same in each", False), ("D", "So that they use less electrical energy", False)]),
 ("mc", "An appliance rated 110 V is plugged into a 230 V supply. What happens?", [
   ("A", "It works better.", False), ("B", "The current is too small.", False), ("C", "The current is too large and may damage it.", True), ("D", "Nothing changes.", False)]),
 ("mc", "A 0.5 kW rice cooker is used for 2 hours. 1 kW h costs $0.2859. What is the cost, to the nearest cent?", [
   ("A", "$0.14", False), ("B", "$0.29", True), ("C", "$0.57", False), ("D", "$2.86", False)]),
]

BANNERS = {
 "2.1": ("big_eel", "Did electric eels really attack horses?"),
 "2.2": ("big_apollo12", "How did one switch save Apollo 12?"),
 "2.3": ("big_nollet", "Did the last monk feel a smaller shock?"),
 "2.4": ("big_apollo13", "How did one switch nearly lose Apollo 13?"),
 "2.5": ("big_hdbnight", "Why did electricity bills jump in 2020?"),
}
COVER = ("big_eel", "Chapter 2", "Electricity", "Revision sheet")
