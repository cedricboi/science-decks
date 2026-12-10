# G1 Science Chapter 2 Electricity revision guide: the content. Wording follows the teacher's voice (VOICE.md):
# teacher voice for headings and instructions, exam voice for questions, textbook voice for points and answers.
# Follows the six lesson decks (G1-Ch2-L1 to L6), the K123 textbook pp. 23 to 51 and the K123 syllabus, 1.2 Electricity.

TITLE = "Chapter 2: Electricity"
CALC_IN = "s5"

COMMAND = [
 ("State", "Give one fact, one value or one name. No reason is needed.", "State the unit of resistance. [1]", "The ohm (Ω)."),
 ("Describe", "Say what happens, or how something is done, in the right order.", "Describe how a voltmeter is connected to measure the voltage across a lamp. [1]", "The voltmeter is connected in parallel to the lamp."),
 ("Explain", "Give the reason. Join the science to what happens with because, so or therefore.", "Explain why household appliances are connected in parallel. [2]", "Each appliance can be switched on and off individually. When one appliance is faulty, the other appliances are not affected."),
 ("Suggest", "Use what you know in a new situation. There can be more than one right answer.", "Suggest why a 110 V hair dryer should not be used in Singapore. [1]", "The mains voltage is 230 V, so the current through the hair dryer would be too large and may damage it."),
 ("Calculate", "Write the formula, put in the numbers, then give the answer with its unit.", "Calculate the power of a lamp with a current of 2 A and a voltage of 12 V. [2]", "P = IV = 2 A × 12 V = 24 W."),
]

CHAINS = [
 ("Connecting a meter", "[1]", [
   ("Name the meter and say how it is connected, such as \"The ammeter is connected in series to the lamp\" or \"The voltmeter is connected in parallel to the lamp\".", 1)],
  "Ammeter in series, voltmeter in parallel. A multimeter measures resistance only when no power source is connected."),
 ("Resistance and current", "[2]", [
   ("Say what happens to the resistance, such as \"The resistance in the circuit increases\".", 1),
   ("Link it to the current, such as \"so the current passing through the lamp decreases and the lamp is dimmer\".", 1)],
  "The higher the resistance in a circuit, the lower the current passing through it."),
 ("Series or parallel", "[2]", [
   ("Count the paths, such as \"There is only one path for current\".", 1),
   ("Give the rule, such as \"so the current is the same at every point of a series circuit\".", 1)],
  "Decide by the number of paths, never by how the components are drawn on the page."),
 ("Homes in parallel", "[2]", [
   ("Each appliance can be switched on and off individually.", 1),
   ("When one appliance is faulty, the other appliances are not affected.", 1)],
  "Give both advantages. Do not write that parallel circuits use less electricity."),
]

WORKED = [
 ("A missing voltage",
  "A 4.5 V battery is connected to two different lamps in series. The voltage across lamp 1 is 2.0 V. Calculate the voltage across lamp 2. [1]",
  ["In a series circuit, the voltage across the power source is equal to the sum of the voltages across the other components, so V₂ = 4.5 V − 2.0 V = 2.5 V [1]"],
  "In parallel, every branch would have the full 4.5 V."),
 ("The cost of a hair dryer",
  "A 2000 W hair dryer is used for 15 minutes. 1 kW h costs $0.2859. Calculate the cost, to the nearest cent. [2]",
  ["Energy = 2 kW × 0.25 h = 0.5 kW h [1]",
   "Cost = 0.2859 × 0.5 = $0.14 [1]"],
  "Change watts to kilowatts and minutes to hours before you multiply."),
]

SECTIONS = [
{
 "id":"s1","num":"2.1","title":"How are current, voltage and resistance measured?",
 "cando":["I can state the units of current, voltage and resistance.",
          "I can connect an ammeter in series and a voltmeter in parallel.",
          "I can use a multimeter to measure current, voltage and resistance."],
 "points":[
  "<b>Current</b> is the rate of flow of electrical charges in a closed circuit. In a closed circuit, the current passes from the positive (+) terminal to the negative (−) terminal. The unit of current is the <b>ampere</b> (A). 1 A = 1000 mA.",
  "An <b>ammeter</b> measures the current passing through a component. The ammeter must be connected in series to the component.",
  "<b>Voltage</b> provides the energy needed for current to pass through a closed circuit. Electric cells can provide the voltage. The unit of voltage is the <b>volt</b> (V).",
  "A <b>voltmeter</b> measures the voltage across a component. The voltmeter must be connected in parallel to the component.",
  "<b>Resistance</b> opposes current in a circuit. The higher the resistance in a circuit, the lower the current passing through it. The unit of resistance is the <b>ohm</b> (Ω). 1 kΩ = 1000 Ω.",
  "A fixed resistor has a fixed resistance. A variable resistor has a resistance that can be adjusted by turning a knob or moving a slider.",
  "A multimeter can measure current, voltage and resistance. It measures resistance only when no electric cell or other power source is connected to the component.",
 ],
 "frame":"An (ammeter) measures the (current passing through) a component. It must be connected in (series) to the component.",
 "photos":[("multimeter","A digital multimeter."),("ammeter","An ammeter, connected in series."),("voltmeter","A voltmeter, connected in parallel.")],
 "mistakes":[
  ("A lamp uses up current, so the current after it is smaller.","The current is the same before and after the lamp. The lamp converts electrical energy, but the current is not used up."),
  ("A voltmeter is connected in series.","A voltmeter is connected in parallel to the component."),
  ("A multimeter can measure resistance with the cells still connected.","Disconnect the power source first."),
 ],
 "practice":[
  {"t":"mc","stem":"Which instrument measures the current passing through a lamp, and how is it connected?","opts":[
    ("A voltmeter, in parallel to the lamp",False,"A voltmeter measures voltage."),
    ("An ammeter, in parallel to the lamp",False,"An ammeter must be connected in series."),
    ("An ammeter, in series to the lamp",True,"Correct. An ammeter is connected in series to the component."),
    ("A voltmeter, in series to the lamp",False,"A voltmeter measures voltage and is connected in parallel.")]},
  {"t":"mc","stem":"A multimeter reads 0.47 kΩ for resistor X and 300 Ω for resistor Y. Which resistor has the higher resistance?","opts":[
    ("Resistor Y, because 300 is larger than 0.47.",False,"Compare in the same unit. 0.47 kΩ = 470 Ω."),
    ("Resistor X, because 0.47 kΩ is 470 Ω.",True,"Correct. 470 Ω is more than 300 Ω."),
    ("Both are the same.",False,"0.47 kΩ = 470 Ω, which is more than 300 Ω."),
    ("Resistor Y, because Ω is larger than kΩ.",False,"1 kΩ is 1000 Ω, so the kiloohm is the larger unit.")]},
  {"t":"w","stem":"Explain why a lamp becomes dimmer when the resistance of a variable resistor in series with it is increased. [2]","pts":[
    "The resistance in the circuit increases.",
    "The higher the resistance, the lower the current passing through the lamp, so the lamp becomes dimmer."]},
 ]},
{
 "id":"s2","num":"2.2","title":"How do we draw and read circuit diagrams?",
 "cando":["I can draw the circuit symbols for the components in this chapter.","I can state the function of each component.","I can tell a series circuit from a parallel circuit by counting the paths."],
 "points":[
  "<b>Circuit symbols</b> are used to represent different electrical components in circuit diagrams. Circuit diagrams present electrical circuits in a simplified manner.",
  "A cell is a power source. A battery is made from more than one electric cell. A switch closes and opens the circuit it is connected to.",
  "A lamp produces light and a bell produces sound when a current passes through them. A fuse breaks the circuit when the current becomes too large.",
  "A multimeter is drawn as a circle with A when it measures current, and as a circle with V when it measures voltage.",
  "In a <b>series circuit</b>, the components are connected in a single path. If one component is removed, the circuit is opened.",
  "In a <b>parallel circuit</b>, the components are connected to form two or more paths. If one component is removed, the other paths still form closed loops.",
 ],
 "frame":"In a (series) circuit, the components are connected in (a single path).",
 "photos":[("fuse","A fuse breaks the circuit when the current is too large."),("rheostat","A variable resistor."),("knifeswitch","A switch closes and opens the circuit.")],
 "mistakes":[
  ("Two lamps drawn side by side are in parallel.","Count the paths. Two lamps on one single loop are in series, however they are drawn."),
  ("A fuse and a fixed resistor have the same symbol.","The fuse symbol has a line through the middle of the box."),
 ],
 "practice":[
  {"t":"mc","stem":"Which component breaks the circuit when the current becomes too large?","opts":[
    ("Switch",False,"A switch is moved by hand."),("Fuse",True,"Correct. A fuse breaks the circuit when the current becomes too large."),
    ("Variable resistor",False,"A variable resistor provides a resistance that can be adjusted."),("Bell",False,"A bell produces sound.")]},
  {"t":"mc","stem":"One lamp in a string of lights is removed and every other lamp goes out. How are the lamps connected?","opts":[
    ("In parallel, because each lamp is on its own path",False,"In parallel, the other lamps would stay lit."),
    ("In series, because there is a single path",True,"Correct. Removing a lamp opens the single path."),
    ("In parallel, because there is a single path",False,"A single path is a series circuit."),
    ("In series, because there are many lamps",False,"It is series because of the single path, not the number of lamps.")]},
  {"t":"w","stem":"A fixed resistor and a lamp are connected in parallel to a battery. The resistor is removed. Explain why the lamp stays lit. [2]","pts":[
    "The lamp is on a separate path.",
    "The circuit still forms a closed loop with the lamp, so current can pass through the lamp."]},
 ]},
{
 "id":"s3","num":"2.3","title":"How do current and voltage differ in series and parallel circuits?",
 "cando":["I can state that the current is the same at every point of a series circuit.","I can add branch currents in a parallel circuit.","I can add or share voltages in series and parallel circuits."],
 "points":[
  "There is only one path for current in a series circuit. Hence, current is the same at every point of a series circuit.",
  "The current through the power source is the sum of the currents in the separate branches of a parallel circuit.",
  "The voltage across the power source is equal to the sum of the voltages across all the other components in a series circuit.",
  "The voltage is the same across the separate branches of a parallel circuit. This is why two identical lamps in parallel are each as bright as one lamp alone.",
 ],
 "frame":"The (current through the power source) is the (sum) of the currents in the separate branches of a parallel circuit.",
 "photos":[("twolamps","Lamps in a circuit."),("fairylights","A string of small lights."),("battery","A battery of two cells.")],
 "mistakes":[
  ("The lamp nearer the positive terminal gets the current first, so it is brighter.","The current is the same at every point of a series circuit."),
  ("The voltage is shared between the branches of a parallel circuit.","The voltage is the same across the separate branches of a parallel circuit."),
 ],
 "practice":[
  {"t":"mc","stem":"The currents in the two branches of a parallel circuit are 0.40 A and 0.25 A. What is the current through the power source?","opts":[
    ("0.15 A",False,"You subtracted. Add the branch currents."),("0.40 A",False,"That is one branch only."),
    ("0.65 A",True,"Correct. 0.40 A + 0.25 A = 0.65 A."),("0.25 A",False,"That is one branch only.")]},
  {"t":"mc","stem":"Two lamps are in parallel with a 6.0 V battery. What is the voltage across each lamp?","opts":[
    ("3.0 V",False,"That would be two identical lamps in series."),("6.0 V",True,"Correct. The voltage is the same across the separate branches."),
    ("12 V",False,"The branch voltages are not added."),("0 V",False,"Each branch is connected across the battery.")]},
  {"t":"w","stem":"A 6.0 V battery is connected to two lamps in series. The voltage across lamp 1 is 2.4 V. Calculate the voltage across lamp 2. [1]","pts":[
    "6.0 V − 2.4 V = 3.6 V"]},
 ]},
{
 "id":"s4","num":"2.3","title":"What happens to the effective resistance, and why are homes wired in parallel?",
 "cando":["I can state what happens to the effective resistance in series and in parallel.","I can explain the advantages of connecting household appliances in parallel."],
 "points":[
  "<b>Effective resistance</b> is the resistance across all the electrical components in a circuit.",
  "When the number of resistors connected in series increases, the effective resistance increases.",
  "When the number of resistors connected in parallel increases, the effective resistance decreases.",
  "Some devices are connected in series, such as the cells, switch and lamp of a torch.",
  "Household appliances are connected in parallel. This allows each appliance to be switched on and off individually. When one appliance is faulty, the other appliances are not affected.",
 ],
 "frame":"When the number of resistors connected in (parallel) increases, the effective resistance (decreases).",
 "photos":[("resistor","A fixed resistor."),("kitchen","A kitchen: each appliance on its own branch."),("torch","A torch: its cells, switch and lamp in series.")],
 "mistakes":[
  ("Adding resistors in parallel increases the effective resistance.","Adding resistors in parallel decreases the effective resistance."),
  ("Household appliances are connected in series.","Household appliances are connected in parallel."),
 ],
 "practice":[
  {"t":"mc","stem":"Two identical 100 Ω resistors are connected in parallel. What can you say about their effective resistance?","opts":[
    ("It is 200 Ω.",False,"That is two resistors in series."),("It is less than 100 Ω.",True,"Correct. Adding resistors in parallel decreases the effective resistance."),
    ("It is 100 Ω.",False,"The second resistor gives the current another path."),("It is more than 100 Ω.",False,"That happens in series.")]},
  {"t":"w","stem":"Explain two advantages of connecting household appliances in parallel. [2]","pts":[
    "Each appliance can be switched on and off individually.",
    "When one appliance is faulty, the other appliances are not affected."]},
 ]},
{
 "id":"s5","num":"2.4","title":"What does the label on an appliance tell us?",
 "cando":["I can find the voltage rating and the power rating on a label.","I can use P = IV to calculate power, current or voltage."],
 "points":[
  "The <b>voltage rating</b> tells us the voltage the appliance is designed to be used with. If the appliance is used with a higher voltage, the current passing through it would be too large and may damage it.",
  "Appliances with a higher or lower voltage rating than the mains supply need a transformer to increase or decrease the voltage.",
  "With a <b>power rating</b> of 1200 W, the appliance converts 1200 J of electrical energy to other forms of energy in one second. 1 kW = 1000 W.",
  "Power = current × voltage, <b>P = IV</b>, with power in watts (W), current in amperes (A) and voltage in volts (V).",
  "Energy converted = power × time taken, with the time in seconds.",
 ],
 "frame":"With a power rating of (1200 W), the appliance converts (1200 J) of electrical energy to other forms of energy in one second.",
 "photos":[("ratingplate","The information label on an appliance."),("hairdryer","Check the voltage rating before you plug in."),("kettle","An electric kettle, 1800 W.")],
 "mistakes":[
  ("A higher voltage makes an appliance work better.","A higher voltage than its rating makes the current too large and may damage it."),
  ("An appliance with a higher power rating always uses more energy.","The energy used also depends on the time."),
 ],
 "practice":[
  {"t":"mc","stem":"The current through an LED bulb is 0.05 A and the voltage across it is 230 V. What is its power?","opts":[
    ("4600 W",False,"You divided. P = IV."),("11.5 W",True,"Correct. 0.05 × 230 = 11.5 W."),("230 W",False,"That is the voltage."),("0.0002 W",False,"You divided. P = IV.")]},
  {"t":"w","stem":"A kettle has a power rating of 2300 W and is used with the 230 V mains. Calculate the current passing through it. [2]","pts":[
    "I = P ÷ V",
    "I = 2300 W ÷ 230 V = 10 A"]},
 ]},
{
 "id":"s6","num":"2.5","title":"How can we reduce our electricity usage?",
 "cando":["I can calculate electrical energy in kW h and its cost.","I can read the usage on an electricity bill.","I can state ways to reduce electrical energy wastage."],
 "points":[
  "Electrical energy can be represented in <b>kilowatt-hours</b> (kW h), a unit for larger values of energy used in households.",
  "Electrical energy used (kW h) = power of the appliance (kW) × time it was used (h).",
  "Cost = cost of 1 kW h of electrical energy × electrical energy used in kW h. The tariff used in these decks is $0.2859 per kW h before GST.",
  "An electricity bill shows the usage in kW h, the rate and the amount.",
  "A large proportion of electricity is generated by burning fossil fuels. Reducing electrical energy wastage reduces the cost of electricity and conserves fossil fuels.",
  "An appliance with more ticks on its <b>energy label</b> has higher energy efficiency. We can reduce the use of appliances and use appliances that use less electrical energy.",
 ],
 "frame":"Electrical energy used (kW h) = power of the appliance (kW) × time it was used (h).",
 "photos":[("meter","An electricity meter records the kW h used."),("energylabel","More ticks, higher energy efficiency."),("ledbulb","LED bulbs use less electrical energy.")],
 "mistakes":[
  ("The kW h is a unit of power.","The kW h is a unit of energy."),
  ("A 5-tick air-conditioner can be left on with the windows open.","It still converts electrical energy. Reduce its use too."),
 ],
 "practice":[
  {"t":"mc","stem":"A 0.5 kW rice cooker is used for 2 hours. 1 kW h costs $0.2859. What is the cost, to the nearest cent?","opts":[
    ("$0.57",False,"0.5 kW × 2 h = 1 kW h, not 2 kW h."),("$0.29",True,"Correct. 1 kW h × $0.2859 = $0.29."),("$0.14",False,"Multiply the power by the time first."),("$2.86",False,"Check the decimal point.")]},
  {"t":"w","stem":"State two ways a family can reduce electrical energy wastage at home. [2]","pts":[
    "Reduce the use of electrical appliances, such as switching off fans and lights when leaving a room.",
    "Use appliances that use less electrical energy, such as those with more ticks on their energy labels."]},
 ]},
]

MIXED = [
 {"t":"mc","stem":"Ammeters are placed before and after a lamp in a series circuit. The one before reads 0.25 A. What does the one after read?","opts":[
   ("0 A",False,"The lamp is lit, so current passes."),("Less than 0.25 A",False,"Current is not used up."),("0.25 A",True,"Correct. The current is the same at every point of a series circuit."),("0.50 A",False,"The lamp does not add current.")]},
 {"t":"mc","stem":"A traveller brings a 110 V rice cooker to Singapore. What should he use?","opts":[
   ("A transformer that decreases the voltage",True,"Correct. It lowers 230 V to the 110 V the rice cooker is designed for."),
   ("A transformer that increases the voltage",False,"230 V is already higher than 110 V."),("A fuse with a higher rating",False,"A fuse does not change the voltage."),("Nothing, because the plug fits",False,"The current would be too large.")]},
 {"t":"mc","stem":"More identical lamps are added in parallel to a battery. What happens to the current through the battery?","opts":[
   ("It decreases.",False,"The effective resistance decreases, so the current increases."),("It stays the same.",False,"Each new branch adds its own current."),
   ("It increases.",True,"Correct. The current through the power source is the sum of the branch currents."),("It becomes zero.",False,"Every branch is a closed loop.")]},
 {"t":"w","stem":"A 1.2 kW air-conditioner is used for 8 hours a night for 30 nights. 1 kW h costs $0.2859. Calculate the cost, to the nearest cent. [2]","pts":[
   "Energy = 1.2 kW × 8 h × 30 = 288 kW h",
   "Cost = 0.2859 × 288 = $82.34"]},
 {"t":"w","stem":"Explain why a lamp in a parallel circuit is as bright as one lamp alone. [2]","pts":[
   "The voltage is the same across the separate branches of a parallel circuit.",
   "Each lamp has the full voltage of the battery across it."]},
]
