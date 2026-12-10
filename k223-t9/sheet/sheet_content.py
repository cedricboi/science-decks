# K223 Topic 9 revision sheet: fill in the blanks. [[answer|other accepted answer]] makes a blank.
# Teacher's voice: textbook voice for notes, exam voice for questions, plain full sentences.

PAGES = [
 # ---------- page 1 ----------
 [
  ("part", "9.1", "Properties of electromagnetic waves"),
  ("photo", "dsn", "Fig. 1.1 Dish antennas on Earth receive radio waves from spacecraft.", "right"),
  ("cloze", [
   "Light, radio waves and X-rays are [[electromagnetic]] waves. They transfer [[energy]] and do not need a medium, so they can travel through a [[vacuum]].",
   "All electromagnetic waves are [[transverse]] waves.",
   "All electromagnetic waves travel at the same [[speed]] of [[3.0 × 10⁸|3 × 10⁸|300 000 000|3.0x10^8|3x10^8|3.0 x 10^8]] m/s in a vacuum.",
   "Sound waves are not electromagnetic waves. Sound needs a [[medium]], so it cannot travel through a vacuum.",
   "The radio messages from Perseverance on Mars took about 11 minutes to reach the Earth (Fig. 1.1), because radio waves take [[time]] to cross 205 million km.",
  ]),
  ("key", "All electromagnetic waves are transverse waves that travel at the same speed of 3.0 × 10⁸ m/s in a vacuum."),
  ("ticket", "9.1", [
   ("mc", "Gamma rays and radio waves leave a star at the same moment. Which statement is correct?", [
     ("A", "Gamma rays arrive first, because they carry more energy.", False),
     ("B", "Radio waves arrive first, because their wavelength is longer.", False),
     ("C", "Both arrive together, because they travel at the same speed.", True),
     ("D", "Gamma rays arrive first, because their frequency is higher.", False)]),
  ]),
 ],
 [
  ("part", "9.1", "The electromagnetic spectrum"),
  ("cloze", [
   "The electromagnetic [[spectrum]] is the family of electromagnetic waves arranged in order of frequency.",
   "As the frequency increases, the wavelength [[decreases]]. The higher the frequency, the [[more]] energy the wave carries.",
  ]),
  ("table", ["Region, in order of increasing frequency", "One thing to remember"], [
   ["Radio waves", "Lowest frequency and [[longest]] wavelength."],
   ["[[Microwaves|microwaves]]", "Used for mobile phones."],
   ["[[Infrared|infrared|infrared radiation]]", "Given out by a TV remote control."],
   ["Visible light", "The only region our [[eyes]] can detect."],
   ["[[Ultraviolet|ultraviolet|ultraviolet radiation]]", "Its name means beyond violet."],
   ["X-rays", "Used in medical radiology."],
   ["[[Gamma rays|gamma rays]]", "Highest frequency, shortest wavelength, most [[energy]]."],
  ]),
  ("calc", "A radio station broadcasts at 92.0 MHz. Radio waves travel at 3.0 × 10⁸ m/s.", [
   "v = f[[λ|lambda]], so λ = [[v]] ÷ [[f]]",
   "λ = 300 000 000 m/s ÷ [[92 000 000|92000000]] Hz = [[3.26]] m (to 3 significant figures)",
  ]),
  ("key", "(X-rays) have a higher frequency than (microwaves), so (X-rays) have a shorter wavelength and carry more energy."),
 ],
 # ---------- page 3 ----------
 [
  ("part", "9.2", "Applications of electromagnetic waves"),
  ("figs", [("rfid2", "Fig. 2.1 RFID cards and key tags."), ("airportir", "Fig. 2.2 A thermal imaging camera."), ("uvwater", "Fig. 2.3 An ultraviolet unit from a NEWater plant.")]),
  ("table", ["Region", "Uses"], [
   ["Radio waves", "Radio and TV, radio astronomy, and [[RFID|rfid]] tags (Fig. 2.1)."],
   ["Microwaves", "Mobile phones, [[satellite]] TV and microwave ovens."],
   ["Infrared radiation", "TV remote controls, [[intruder]] alarms and thermal imaging cameras (Fig. 2.2)."],
   ["Visible light", "Photography, and optical [[fibres|fibers|fibre]] in medicine and telecommunications."],
   ["Ultraviolet radiation", "Sunbeds, checking bank [[notes|note]], and disinfecting water (Fig. 2.3)."],
   ["X-rays", "Medical radiology, airport [[security]] screening and finding cracks inside metal parts."],
   ["Gamma rays", "Sterilising food and medical equipment, and detecting and treating [[cancer]]."],
  ]),
 ],
 [
  ("part", "9.2", "Why each region does its job"),
  ("cloze", [
   "A warmer body gives out [[more]] infrared radiation. This is how the cameras at Changi Airport found travellers with a [[fever]] in 2003.",
   "In a microwave oven, the [[water]] in the food absorbs the microwaves, so the food heats up.",
   "X-rays pass through soft materials, but are [[absorbed]] by dense materials such as bone and metal.",
   "Ultraviolet radiation and gamma rays kill [[bacteria]].",
   "Electromagnetic radiation transfers [[energy]] only. Food exposed to gamma rays does [[not]] become radioactive.",
  ]),
  ("key", "(Gamma rays) are used to (sterilise medical equipment) because (gamma rays pass through the sealed pack and kill bacteria)."),
  ("ticket", "9.2", [
   ("mc", "Bags of rice are sealed, then sterilised in a factory. Which region is used, and why?", [
     ("A", "Gamma rays, because they pass through the bag and kill bacteria.", True),
     ("B", "Infrared radiation, because it heats the bag.", False),
     ("C", "Radio waves, because they pass through the bag.", False),
     ("D", "Visible light, because it shows the rice.", False)]),
  ]),
 ],
 # ---------- page 5 ----------
 [
  ("part", "9.3", "Effects of electromagnetic waves on cells and tissue"),
  ("figs", [("uvback", "Fig. 3.1 A back in normal light and in ultraviolet light."), ("leadshield", "Fig. 3.2 Lead blocks."), ("microwave", "Fig. 3.3 A microwave oven.")]),
  ("cloze", [
   "Over-exposure to electromagnetic waves can harm living [[cells|cell]] and tissue.",
   "Microwaves and infrared radiation have a [[heating]] effect. They heat the cells, and too much can cause [[burns|burn]].",
   "X-rays and gamma rays have an [[ionising|ionizing]] effect. They can damage or [[kill]] cells, and may cause cancer.",
   "Ultraviolet radiation from the Sun can damage skin cells and cause skin [[cancer]].",
  ]),
  ("table", ["How we stay safe", "Why it works"], [
   ["Sunscreen and clothing (Fig. 3.1)", "They [[absorb]] ultraviolet radiation, so less reaches the skin."],
   ["Lead screens and aprons (Fig. 3.2)", "Lead absorbs [[X-rays|x-rays]], so fewer reach the body."],
   ["Metal mesh in a microwave oven door (Fig. 3.3)", "The mesh [[reflects]] the microwaves back into the oven."],
   ["Fewer X-ray images", "Doctors [[limit]] the number of X-ray images a patient has."],
  ]),
  ("ticket", "9.3", [
   ("mc", "A worker stands very close to a powerful microwave aerial. What is the main harm to his body?", [
     ("A", "The microwaves heat the cells in his body.", True),
     ("B", "The microwaves ionise the cells in his body.", False),
     ("C", "The microwaves make his body radioactive.", False),
     ("D", "The microwaves do no harm at all.", False)]),
  ]),
 ],
]

FINAL = [
 ("mc", "Which list is in order of increasing frequency?", [
   ("A", "Gamma rays, X-rays, ultraviolet, visible light", False),
   ("B", "Microwaves, infrared, visible light, ultraviolet", True),
   ("C", "Infrared, microwaves, visible light, X-rays", False),
   ("D", "Radio waves, visible light, infrared, X-rays", False)]),
 ("mc", "A Wi-Fi router gives out microwaves of wavelength 0.125 m. What is their frequency?", [
   ("A", "3.75 × 10⁷ Hz", False),
   ("B", "4.2 × 10⁻¹⁰ Hz", False),
   ("C", "2.4 × 10⁹ Hz", True),
   ("D", "2.4 × 10⁶ Hz", False)]),
 ("mc", "A rescue team uses a camera to find a person in a dark, smoky room. Which region does the camera detect?", [
   ("A", "Ultraviolet radiation", False),
   ("B", "Infrared radiation", True),
   ("C", "X-rays", False),
   ("D", "Visible light", False)]),
 ("mc", "Which region and use are correctly matched?", [
   ("A", "Microwaves and medical radiology", False),
   ("B", "Gamma rays and TV remote controls", False),
   ("C", "Radio waves and RFID tags", True),
   ("D", "Ultraviolet radiation and satellite TV", False)]),
 ("mc", "Why does a radiographer stand behind a lead screen when X-ray images are taken?", [
   ("A", "Lead reflects X-rays back to the patient.", False),
   ("B", "Lead absorbs X-rays, so fewer reach her.", True),
   ("C", "Lead makes the X-ray image clearer.", False),
   ("D", "Lead keeps the room warm.", False)]),
 ("mc", "Strawberries are exposed to gamma rays before they are sold. Why are they safe to eat?", [
   ("A", "The gamma rays cook the strawberries.", False),
   ("B", "The gamma rays are absorbed by the box.", False),
   ("C", "The gamma rays leave after one day.", False),
   ("D", "The gamma rays kill bacteria and do not make them radioactive.", True)]),
]

BANNERS = {
 "9.1": ("big_mars", "How did a message from Mars take 11 minutes?"),
 "9.2": ("big_airportir", "How did Changi Airport find a fever?"),
 "9.3": ("big_uvback", "What does the Sun do to your skin?"),
}
COVER = ("big_rover", "Topic 9", "Electromagnetic Spectrum", "Revision sheet")
