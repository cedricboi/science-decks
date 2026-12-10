# K223 Topic 9 revision guide: the content. Wording follows the teacher's voice (VOICE.md):
# teacher voice for headings and instructions, exam voice for questions, textbook voice for points and answers.
# Follows the two lesson decks (K223-T9-L1 and K223-T9-L2) and the N(A) Science (Physics) syllabus, Topic 9.

TITLE = "Topic 9: Electromagnetic Spectrum"

COMMAND = [
 ("State", "Give one fact or one name. No reason is needed.", "State the speed of electromagnetic waves in a vacuum. [1]", "3.0 × 10⁸ m/s."),
 ("Describe", "Say what happens, step by step, in the right order.", "Describe how the wavelength changes from radio waves to gamma rays. [1]", "The wavelength decreases from radio waves to gamma rays."),
 ("Explain", "Give the reason. Join the science to what happens with because, so or therefore.", "Explain why we can see a solar flare but cannot hear it. [2]", "Light is an electromagnetic wave, so it can travel through the vacuum of space. Sound needs a medium, so it cannot travel through a vacuum."),
 ("Suggest", "Use what you know in a new situation. There can be more than one right answer.", "Suggest why a dentist leaves the room when an X-ray image is taken. [1]", "X-rays can ionise and damage the dentist's cells, and the dentist takes many X-ray images every day."),
 ("Calculate", "Write the formula, put in the numbers, then give the answer with its unit.", "Calculate the wavelength of radio waves of frequency 1.0 × 10⁸ Hz. [2]", "λ = v ÷ f = 3.0 × 10⁸ m/s ÷ 1.0 × 10⁸ Hz = 3.0 m."),
]

CHAINS = [
 ("Properties of electromagnetic waves", "[2]", [
   ("All electromagnetic waves are transverse waves.", 1),
   ("They all travel at the same speed of 3.0 × 10⁸ m/s in a vacuum.", 1)],
  "Do not write that one region is faster than another. In a vacuum they all travel at the same speed."),
 ("Ordering regions", "[2]", [
   ("Name the region with the higher frequency, such as \"X-rays have a higher frequency than microwaves\".", 1),
   ("Link it to the wavelength or energy, such as \"so X-rays have a shorter wavelength and carry more energy\".", 1)],
  "Higher frequency goes with shorter wavelength and more energy. Give both parts of the comparison."),
 ("A use of a region", "[2]", [
   ("Name the region and the use, such as \"Gamma rays are used to sterilise medical equipment\".", 1),
   ("Link it to the property, such as \"because gamma rays pass through the sealed pack and kill bacteria\".", 1)],
  "Always name the property that makes the region useful for the job."),
 ("Harm from over-exposure", "[2]", [
   ("Name the effect, such as \"X-rays have an ionising effect\".", 1),
   ("Say what it does to cells, such as \"so they can damage or kill cells and may cause cancer\".", 1)],
  "Microwaves and infrared radiation heat cells. Ultraviolet radiation, X-rays and gamma rays can damage or kill cells."),
]

WORKED = [
 ("The message from Mars",
  "Mars is 205 000 000 km from the Earth. Radio waves travel at 300 000 km/s. Calculate the time taken by a radio message from Mars to reach the Earth. [2]",
  ["time = distance ÷ speed [1]",
   "time = 205 000 000 km ÷ 300 000 km/s = 683 s [1]"],
  "Check that the distance and the speed use the same unit of length, here kilometres."),
 ("Microwaves and food",
  "A student says that food heated in a microwave oven becomes radioactive. Explain why the student is wrong. [2]",
  ["The water in the food absorbs the microwaves and heats up, so the food is heated. [1]",
   "Electromagnetic radiation transfers energy only, so the food does not become radioactive. [1]"],
  "Say what the microwaves do to the food, then say why it does not become radioactive."),
]

SECTIONS = [
{
 "id":"s1","num":"9.1","title":"What are electromagnetic waves, and how are they arranged?",
 "cando":["I can state that all electromagnetic waves are transverse and travel at 3.0 × 10⁸ m/s in a vacuum.",
          "I can list the regions of the spectrum in order of frequency and of wavelength.",
          "I can use v = fλ for electromagnetic waves."],
 "points":[
  "Light, radio waves and X-rays are <b>electromagnetic waves</b>. They transfer energy and do not need a medium, so they can travel through a <b>vacuum</b>.",
  "All electromagnetic waves are <b>transverse waves</b>.",
  "All electromagnetic waves travel at the same speed of <b>3.0 × 10⁸ m/s</b> in a vacuum. This is why the radio messages from Perseverance on Mars took about 11 minutes to reach the Earth.",
  "Sound waves are not electromagnetic waves. Sound needs a medium, so it cannot travel through a vacuum.",
  "The <b>electromagnetic spectrum</b> is the family of electromagnetic waves arranged in order of frequency. In order of increasing frequency: radio waves, microwaves, infrared, visible light, ultraviolet, X-rays and gamma rays.",
  "As the frequency increases, the wavelength decreases. The higher the frequency, the more energy the wave carries.",
  "The wave equation v = fλ works for every electromagnetic wave, with v = 3.0 × 10⁸ m/s in a vacuum.",
 ],
 "frame":"(X-rays) have a higher frequency than (microwaves), so (X-rays) have a shorter wavelength and carry more energy.",
 "photos":[("dsn","Dish antennas on Earth receive radio waves from spacecraft."),("prism","A prism splits white light into the colours of visible light."),("remote","A TV remote control gives out infrared radiation.")],
 "mistakes":[
  ("Gamma rays travel faster than radio waves because they carry more energy.","All electromagnetic waves travel at the same speed in a vacuum."),
  ("Radio waves cross space in no time.","Radio waves travel at 3.0 × 10⁸ m/s, so they take time to cross large distances."),
  ("The remote control gives out visible light.","The remote control gives out infrared radiation, which our eyes cannot detect."),
 ],
 "practice":[
  {"t":"mc","stem":"Which list is in order of increasing frequency?","opts":[
    ("Gamma rays, X-rays, ultraviolet, visible light",False,"This list is in order of decreasing frequency."),
    ("Microwaves, infrared, visible light, ultraviolet",True,"Correct. Each region has a higher frequency than the one before it."),
    ("Infrared, microwaves, visible light, X-rays",False,"Microwaves have a lower frequency than infrared."),
    ("Radio waves, visible light, infrared, X-rays",False,"Infrared has a lower frequency than visible light.")]},
  {"t":"mc","stem":"Which statement about all electromagnetic waves is correct?","opts":[
    ("They are longitudinal waves.",False,"Electromagnetic waves are transverse waves."),
    ("They need a medium to travel.",False,"Electromagnetic waves can travel through a vacuum."),
    ("They travel at the same speed in a vacuum.",True,"Correct. All electromagnetic waves travel at 3.0 × 10⁸ m/s in a vacuum."),
    ("They have the same frequency.",False,"Each region has its own range of frequencies.")]},
  {"t":"mc","stem":"A Wi-Fi router gives out microwaves of wavelength 0.125 m. What is the frequency of the microwaves?","opts":[
    ("3.75 × 10⁷ Hz",False,"You multiplied. f = v ÷ λ."),
    ("4.2 × 10⁻¹⁰ Hz",False,"You divided the wavelength by the speed. f = v ÷ λ."),
    ("2.4 × 10⁹ Hz",True,"Correct. f = v ÷ λ = 3.0 × 10⁸ m/s ÷ 0.125 m = 2.4 × 10⁹ Hz."),
    ("2.4 × 10⁶ Hz",False,"Check the power of ten. 3.0 × 10⁸ ÷ 0.125 = 2.4 × 10⁹.")]},
  {"t":"w","stem":"State two ways in which infrared radiation differs from ultraviolet radiation. [2]","pts":[
    "Infrared radiation has a lower frequency than ultraviolet radiation.",
    "Infrared radiation has a longer wavelength than ultraviolet radiation."]},
 ]},
{
 "id":"s2","num":"9.2","title":"How do we use each region of the electromagnetic spectrum?",
 "cando":["I can state at least one use of each region of the spectrum.","I can link a use to the property of the region."],
 "points":[
  "Each region of the spectrum has its own uses, because each region has its own properties.",
  "Radio waves pass through cloth, paper and the air. Microwaves are absorbed by the water in food.",
  "A warmer body gives out more infrared radiation. Thermal imaging cameras detect it, even in the dark. This is how Changi Airport found travellers with a fever during SARS in 2003.",
  "Ultraviolet radiation and gamma rays kill bacteria.",
  "X-rays pass through soft materials, but are absorbed by dense materials such as bone and metal.",
  "Electromagnetic radiation transfers energy only. Food and equipment exposed to gamma rays do not become radioactive.",
 ],
 "frame":"(Gamma rays) are used to (sterilise medical equipment) because (gamma rays pass through the sealed pack and kill bacteria).",
 "groups":[
  ("Radio waves, microwaves and infrared",[
   ("rfid2","Radio waves","Radio and TV, radio astronomy, and RFID tags in shops and libraries."),
   ("phonemast","Microwaves","Mobile phones, satellite TV and microwave ovens."),
   ("airportir","Infrared radiation","TV remote controls, intruder alarms and thermal imaging cameras."),
  ]),
  ("Visible light, ultraviolet, X-rays and gamma rays",[
   ("endoscope","Visible light","Photography, and optical fibres in medicine (endoscopes) and telecommunications."),
   ("uvwater","Ultraviolet radiation","Sunbeds, checking bank notes, and disinfecting water, as in NEWater plants."),
   ("baggage","X-rays","Medical radiology, airport security screening, and finding cracks inside metal parts."),
   ("cobalt","Gamma rays","Sterilising food and medical equipment, and detecting and treating cancer."),
  ]),
 ],
 "mistakes":[
  ("A thermal camera detects the light from a person.","A thermal camera detects infrared radiation given out by a warm body."),
  ("Food exposed to gamma rays becomes radioactive.","Gamma rays kill the bacteria. Electromagnetic radiation transfers energy only, so the food does not become radioactive."),
  ("X-rays pass through bone.","X-rays pass through soft tissue but are absorbed by bone."),
 ],
 "practice":[
  {"t":"mc","stem":"Which region of the spectrum is used to disinfect drinking water?","opts":[
    ("Infrared radiation",False,"Infrared radiation warms the water. It is not used to kill the bacteria."),
    ("Ultraviolet radiation",True,"Correct. Ultraviolet radiation kills the bacteria in the water."),
    ("Radio waves",False,"Radio waves carry signals. They do not kill bacteria."),
    ("Visible light",False,"Visible light lets us see the water. It does not disinfect it.")]},
  {"t":"mc","stem":"Which region and use are correctly matched?","opts":[
    ("Microwaves and medical radiology",False,"Medical radiology uses X-rays."),
    ("Gamma rays and TV remote controls",False,"TV remote controls use infrared radiation."),
    ("Radio waves and RFID tags",True,"Correct. RFID tags use radio waves."),
    ("Ultraviolet radiation and satellite TV",False,"Satellite TV uses microwaves.")]},
  {"t":"w","stem":"Suggest why X-rays, and not visible light, are used to check a metal pipe for cracks inside the metal. [2]","pts":[
    "X-rays can pass through the metal, but visible light cannot.",
    "A crack lets more X-rays through, so the crack shows up on the image."]},
 ]},
{
 "id":"s3","num":"9.3","title":"How can electromagnetic waves harm living cells?",
 "cando":["I can describe the heating effect and the ionising effect of electromagnetic waves on cells.","I can describe ways to stay safe."],
 "points":[
  "Over-exposure to electromagnetic waves can harm living cells and tissue.",
  "<b>Heating effect.</b> Microwaves and infrared radiation are absorbed by the body and heat the cells. Too much can cause burns.",
  "<b>Ionising effect.</b> X-rays and gamma rays carry a lot of energy. They can ionise, damage or kill cells, and may cause cancer.",
  "Ultraviolet radiation from the Sun can damage skin cells and cause skin cancer.",
  "Staying safe: a metal mesh in a microwave oven door reflects the microwaves back inside. Sunscreen and clothing absorb ultraviolet radiation. Lead screens and aprons absorb X-rays. Doctors limit the number of X-ray images a patient has.",
 ],
 "frame":"Over-exposure to (X-rays) can harm living cells by the (ionising) effect, so (the cells can be damaged or killed and cancer may result).",
 "photos":[("uvback","Sunscreen absorbs ultraviolet radiation, so it shows up dark in ultraviolet light."),("leadshield","Lead blocks absorb X-rays and gamma rays."),("microwave","The metal mesh in the door reflects microwaves back into the oven.")],
 "mistakes":[
  ("Ultraviolet radiation from the Sun does no harm to skin cells.","Ultraviolet radiation from the Sun can damage skin cells and cause skin cancer."),
  ("Microwaves ionise the cells in the body.","Microwaves heat the cells. This is the heating effect."),
 ],
 "practice":[
  {"t":"mc","stem":"A worker stands very close to a powerful microwave aerial. What is the main harm to his body?","opts":[
    ("The microwaves heat the cells in his body.",True,"Correct. The water in the body absorbs the microwaves, so the cells heat up."),
    ("The microwaves ionise the cells in his body.",False,"Microwaves carry too little energy to ionise cells. They heat the cells."),
    ("The microwaves make his body radioactive.",False,"Electromagnetic radiation transfers energy only."),
    ("The microwaves do no harm at all.",False,"Over-exposure to microwaves heats the cells and can cause burns.")]},
  {"t":"mc","stem":"Why does a radiographer stand behind a lead screen when X-ray images are taken?","opts":[
    ("Lead reflects X-rays back to the patient.",False,"Lead absorbs X-rays. It does not send them back."),
    ("Lead absorbs X-rays, so fewer reach her.",True,"Correct. Fewer X-rays reach her cells, so there is less chance of harm."),
    ("Lead makes the X-ray image clearer.",False,"The screen is for her safety."),
    ("Lead keeps the room warm.",False,"The screen is for her safety. Lead absorbs X-rays.")]},
  {"t":"w","stem":"Explain why a doctor limits the number of X-ray images a patient has in a year. [2]","pts":[
    "X-rays are ionising and can damage or kill cells.",
    "The more X-rays the body absorbs, the higher the chance of harm, such as cancer."]},
 ]},
]

MIXED = [
 {"t":"mc","stem":"Gamma rays and radio waves leave a star at the same moment. Which statement is correct?","opts":[
   ("Gamma rays arrive first, because they carry more energy.",False,"Energy does not change the speed."),
   ("Radio waves arrive first, because their wavelength is longer.",False,"A longer wavelength does not make a wave faster."),
   ("Both arrive together, because they travel at the same speed.",True,"Correct. All electromagnetic waves travel at 3.0 × 10⁸ m/s in a vacuum."),
   ("Gamma rays arrive first, because their frequency is higher.",False,"A higher frequency gives a shorter wavelength, not a higher speed.")]},
 {"t":"mc","stem":"A rescue team uses a camera to find a person in a dark, smoky room. Which region does the camera detect?","opts":[
   ("Ultraviolet radiation",False,"A person does not give out ultraviolet radiation."),
   ("Infrared radiation",True,"Correct. A warm body gives out infrared radiation, even in the dark."),
   ("X-rays",False,"A person does not give out X-rays."),
   ("Visible light",False,"There is very little visible light in a dark, smoky room.")]},
 {"t":"mc","stem":"A radio station broadcasts at 98.7 MHz. What is the wavelength of its radio waves?","opts":[
   ("3.04 m",True,"Correct. λ = v ÷ f = 3.0 × 10⁸ ÷ 98 700 000 = 3.04 m."),
   ("0.329 m",False,"You divided the frequency by the speed. λ = v ÷ f."),
   ("3.04 × 10⁶ m",False,"Change MHz to Hz first. 98.7 MHz = 98 700 000 Hz."),
   ("2.96 × 10¹⁶ m",False,"You multiplied. λ = v ÷ f.")]},
 {"t":"mc","stem":"Bags of rice are sealed, then sterilised in a factory. Which region is used, and why?","opts":[
   ("Gamma rays, because they pass through the bag and kill bacteria.",True,"Correct. Gamma rays pass through the sealed bag and kill the bacteria."),
   ("Infrared radiation, because it heats the bag.",False,"Heating the outside of the bag does not kill the bacteria inside."),
   ("Radio waves, because they pass through the bag.",False,"Radio waves pass through the bag but do not kill bacteria."),
   ("Visible light, because it shows the rice.",False,"Seeing the rice does not sterilise it.")]},
 {"t":"w","stem":"Mars is 225 000 000 km from the Earth. Radio waves travel at 300 000 km/s. Calculate the time taken by a radio message from Mars to reach the Earth. [2]","pts":[
   "time = distance ÷ speed",
   "time = 225 000 000 ÷ 300 000 = 750 s"]},
 {"t":"w","stem":"A microwave oven and an X-ray machine both give out electromagnetic waves. Explain why they harm living cells in different ways. [2]","pts":[
   "Microwaves heat the cells. This is the heating effect.",
   "X-rays carry more energy and can ionise, damage or kill the cells. This is the ionising effect."]},
]
