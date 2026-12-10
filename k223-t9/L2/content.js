/* ================= K223 Topic 9 Lesson 2: Applications and effects of electromagnetic waves (runs after livekit.js) ================= */

/* ---------- starter: one check from Lesson 1, then the main misconception of today ---------- */
Staged({id:'st-start2',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From Lesson 1',cue:'A TV remote control.',fig:function(){return ph('remote',{alt:'A black TV remote control lying on a cloth'})},
  intro:'<p class="stg-p">You learnt this in Lesson 1.</p>',
  type:'choice',task:'e2-st1',q:'Which region has a longer wavelength than visible light but a shorter wavelength than microwaves?',
  opts:['Ultraviolet radiation','Infrared radiation','Radio waves','X-rays'],correct:'Infrared radiation',
  good:'Yes. Infrared radiation lies between microwaves and visible light.',
  why:{'Ultraviolet radiation':'Ultraviolet radiation has a shorter wavelength than visible light. Look at the other side of visible light.','Radio waves':'Radio waves have a longer wavelength than microwaves. Look between microwaves and visible light.','X-rays':'X-rays have a much shorter wavelength than visible light. Look between microwaves and visible light.'}},
 {stage:0,kick:'Your view',cue:'A microwave oven with its door open.',fig:function(){return ph('microwave',{alt:'A microwave oven with its door open',maxH:400})},
  type:'text',task:'e2-st2',q:'A microwave oven and an X-ray machine both give out electromagnetic waves. Suggest whether both can harm the cells in your body in the same way. Explain your answer. [2]',placeholder:'I think … because …',minWords:8,
  model:'No. Microwaves heat the cells. X-rays carry much more energy, so they can damage the cells. You will find out more in Part 9.3.'}
]});

/* ---------- 9.2 radio waves, microwaves and infrared ---------- */
Staged({id:'st-uses1',next:'e2-uses2',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'RFID cards and key tags.',fig:function(){return ph('rfid2',{alt:'Two white RFID cards and three blue RFID key tags'})},
  name:'<b>Radio waves</b> are used for radio, TV, radio astronomy and <b>RFID tags</b>.',
  type:'choice',task:'e2-u1',q:'Why can a gate read an RFID tag inside a closed bag?',
  opts:['Radio waves are absorbed by the bag.','Radio waves are reflected by the bag.','Radio waves pass through the bag.','Radio waves heat up the tag.'],correct:'Radio waves pass through the bag.',
  good:'Yes. Radio waves pass through cloth and paper.',
  why:{'Radio waves are absorbed by the bag.':'If the bag absorbed the radio waves, the gate could not read the tag. The radio waves pass through the bag.','Radio waves are reflected by the bag.':'If the bag reflected the radio waves, they would not reach the tag. The radio waves pass through the bag.','Radio waves heat up the tag.':'The tag is read, not heated. The radio waves pass through the bag to reach it.'}},
 {stage:0,kick:'Name it',cue:'Mobile phone aerials on a mast.',fig:function(){return ph('phonemast',{alt:'Mobile phone aerials on a tall mast'})},
  name:'<b>Microwaves</b> are used for mobile phones, satellite TV and cooking.',
  type:'choice',task:'e2-u2',q:'How does a microwave oven heat food?',
  opts:['Microwaves make food radioactive.','Water in food absorbs microwaves.','Food reflects microwaves.','The oven light heats food.'],correct:'Water in food absorbs microwaves.',
  good:'Yes. The water heats up.',
  why:{'Microwaves make food radioactive.':'Microwaves transfer energy only. The food heats up, but it does not become radioactive.','Food reflects microwaves.':'Reflected microwaves would not heat the food. The water in the food absorbs them.','The oven light heats food.':'The light only lets you see the food. The microwaves are absorbed by the water in the food.'}},
 {stage:1,kick:'Use it',cue:'A thermal imaging camera and its screen.',fig:function(){return ph('airportir',{alt:'A thermal imaging camera on a stand, with a screen showing a man in false colours'})},
  name:'<b>Infrared radiation</b> is used in remotes, alarms and thermal cameras.',
  type:'choice',task:'e2-u3',q:'Why does a warmer body show up on a thermal camera?',
  opts:['It reflects more visible light.','It gives out more radio waves.','It absorbs more ultraviolet radiation.','It gives out more infrared radiation.'],correct:'It gives out more infrared radiation.',
  good:'Yes. The camera detects it.',
  why:{'It reflects more visible light.':'A thermal camera works in the dark too. It detects infrared radiation, not visible light.','It gives out more radio waves.':'A thermal camera detects infrared radiation, not radio waves.','It absorbs more ultraviolet radiation.':'The camera detects what the body gives out. A warmer body gives out more infrared radiation.'}},
 {stage:2,kick:'Explain it',cue:'An intruder alarm sensor on a wall.',fig:function(){return ph('alarm',{alt:'A white intruder alarm sensor in the corner of a room'})},
  type:'text',task:'e2-u4',q:'Explain why an intruder alarm in a dark room detects infrared radiation, not visible light. [2]',placeholder:'The alarm detects infrared radiation because …',minWords:10,
  model:'A person\'s body gives out infrared radiation, even in the dark. A dark room has very little visible light, so a detector of visible light would not detect the person.'}
]});

/* ---------- 9.2 visible light, ultraviolet, X-rays and gamma rays ---------- */
Staged({id:'st-uses2',next:'sx-e2-key2',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'The tip of an endoscope.',fig:function(){return ph('endoscope',{alt:'The tip of a medical endoscope with a small light'})},
  name:'<b>Visible light</b> is used in photography and in <b>optical fibres</b>.',
  type:'choice',task:'e2-v1',q:'Which region do the optical fibres of an endoscope carry?',
  opts:['X-rays','Visible light','Gamma rays','Microwaves'],correct:'Visible light',
  good:'Yes. The doctor sees with visible light.',
  why:{'X-rays':'X-rays are not carried by optical fibres. The doctor needs to see a picture, so the fibres carry visible light.','Gamma rays':'Gamma rays would damage the cells of the stomach. The fibres carry visible light.','Microwaves':'Microwaves are not carried by optical fibres. The fibres carry visible light.'}},
 {stage:0,kick:'Name it',cue:'An ultraviolet unit from a NEWater plant.',fig:function(){return ph('uvwater',{alt:'A cut-away model of an ultraviolet disinfection unit used in NEWater plants'})},
  name:'<b>Ultraviolet radiation</b> checks bank notes, cleans water and tans skin.',
  type:'choice',task:'e2-v2',q:'Why is ultraviolet used on NEWater?',
  opts:['It boils the water.','It makes the water radioactive.','It lets workers see the water.','It kills the bacteria.'],correct:'It kills the bacteria.',
  good:'Yes. The water is disinfected.',
  why:{'It boils the water.':'The water does not boil. The ultraviolet radiation kills the bacteria in it.','It makes the water radioactive.':'Electromagnetic radiation transfers energy only. The water does not become radioactive.','It lets workers see the water.':'We cannot see ultraviolet radiation. It is used because it kills bacteria.'}},
 {stage:1,kick:'Use it',cue:'An X-ray scanner at an airport.',fig:function(){return ph('baggage',{alt:'Travellers and officers at an airport security checkpoint with an X-ray scanner'})},
  name:'<b>X-rays</b> are used in radiology, airport security and to find cracks in metal.',
  type:'choice',task:'e2-v3',q:'Why does a knife show up in an X-ray of a bag?',
  opts:['Cloth absorbs X-rays.','Cloth reflects X-rays.','Metal absorbs X-rays.','Metal gives out X-rays.'],correct:'Metal absorbs X-rays.',
  good:'Yes. The metal absorbs the X-rays.',
  why:{'Cloth absorbs X-rays.':'This is the other way round. Dense metal absorbs X-rays, and cloth lets them pass through.','Cloth reflects X-rays.':'The X-rays pass through the cloth. The metal absorbs them.','Metal gives out X-rays.':'The metal does not glow. It absorbs the X-rays, so it shows up as a dark shape.'}},
 {stage:1,kick:'Use it',cue:'A gamma ray source, stored under water.',fig:function(){return ph('cobalt',{alt:'A gamma ray source glowing blue at the bottom of a deep pool of water'})},
  name:'<b>Gamma rays</b> sterilise food and equipment, and treat cancer.',
  type:'choice',task:'e2-v4',q:'Why are gamma rays used on sealed syringe packs?',
  opts:['Gamma rays melt the pack.','Gamma rays pass through and kill bacteria.','The pack absorbs gamma rays.','The syringes become radioactive.'],correct:'Gamma rays pass through and kill bacteria.',
  good:'Yes. The syringes stay clean until used.',
  why:{'Gamma rays melt the pack.':'The pack stays sealed. The gamma rays pass through it and kill the bacteria.','The pack absorbs gamma rays.':'If the pack absorbed the gamma rays, the bacteria inside would not be killed. The gamma rays pass through it.','The syringes become radioactive.':'Electromagnetic radiation transfers energy only. The syringes do not become radioactive.'}},
 {stage:2,kick:'Explain it',cue:'An X-ray image of a metal part being checked.',fig:function(){return ph('weldxray',{alt:'A worker checking an X-ray image of a metal pipe fitting on a light box'})},
  type:'text',task:'e2-v5',q:'Suggest why X-rays, not visible light, are used to find cracks inside metal pipes. [2]',placeholder:'X-rays are used because …',minWords:10,
  model:'X-rays can pass through the metal, but visible light cannot. A crack lets more X-rays through, so the crack shows up on the image.'}
]});

/* ---------- 9.3 heating effect or ionising effect: new situations, one card at a time ---------- */
Sorter({id:'e2-sort-app',task:'e2-s',ask:'Heating effect or ionising effect?',groupLabel:'Heating effect or ionising effect',next:'sx-e2-vid4',countWord:'eight',
 bins:[['heat','Heating effect','cells get hot'],['ion','Ionising effect','cells are damaged']],
 cards:[['A worker stands in front of a powerful microwave aerial.','heat','Microwaves are absorbed by the water in the body and heat the cells.','phonemast'],
  ['A nurse stands next to the patient for many X-ray scans.','ion','X-rays carry a lot of energy. They can ionise the cells and damage them.','xraymachine'],
  ['A man falls asleep next to a strong electric heater.','heat','The heater gives out infrared radiation, which heats the skin and can burn it.','heater'],
  ['Gamma rays leak from a food sterilising plant.','ion','Gamma rays carry the most energy. They can ionise the cells and kill them.','cobalt'],
  ['A microwave oven with a broken door seal is switched on.','heat','Microwaves leak out of the oven. The water in the body absorbs them, so the cells heat up.','microwave'],
  ['A dentist takes X-ray images all day without a lead screen.','ion','X-rays can ionise the dentist\'s cells. Over many years, this can cause cancer.','xrayhand'],
  ['A cook leans over a very hot grill for a long time.','heat','The grill gives out infrared radiation, which heats the skin.','grill'],
  ['A worker picks up a gamma ray source without protection.','ion','Gamma rays ionise the cells of the hand and can kill them.','leadshield']],
 hint:function(c,b){return b==='heat'?'Which region is it? X-rays and gamma rays carry the most energy and can ionise cells.':'Which region is it? Microwaves and infrared radiation heat the cells.'}});

/* ---------- 9.3 staying safe ---------- */
Staged({id:'st-safe',next:'e2-comic-rice',stages:['USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Use it',cue:'A microwave oven with its door open.',fig:function(){return ph('microwave',{alt:'A microwave oven with its door open'})},
  type:'choice',task:'e2-f1',q:'Why does a microwave oven door have a metal mesh in it?',
  opts:['The mesh heats the food faster.','The mesh lets the microwaves out.','The mesh turns the microwaves into light.','The mesh reflects the microwaves back inside.'],correct:'The mesh reflects the microwaves back inside.',
  good:'Yes. The microwaves stay inside the oven.',
  why:{'The mesh heats the food faster.':'The mesh is there for safety. It reflects the microwaves back into the oven.','The mesh lets the microwaves out.':'Microwaves that leak out could heat your body. The mesh reflects them back inside.','The mesh turns the microwaves into light.':'The light inside is a separate lamp. The mesh reflects the microwaves back inside.'}},
 {stage:0,kick:'Use it',cue:'The same back, in normal light and in ultraviolet light.',fig:function(){return ph('uvback',{alt:'A man\'s back in normal light and in ultraviolet light, where the sunscreen shows up dark'})},
  type:'choice',task:'e2-f2',q:'What is the best way to protect your skin at the beach?',
  opts:['Drink plenty of cold water.','Swim in the sea more often.','Put on sunscreen and cover your skin.','Stay in the sun until your skin turns red.'],correct:'Put on sunscreen and cover your skin.',
  good:'Yes. Sunscreen and clothing absorb ultraviolet radiation.',
  why:{'Drink plenty of cold water.':'Water keeps you cool, but it does not stop ultraviolet radiation reaching your skin.','Swim in the sea more often.':'Ultraviolet radiation still reaches your skin in the sea.','Stay in the sun until your skin turns red.':'Red skin is a sign that ultraviolet radiation has already damaged your skin cells.'}},
 {stage:0,kick:'Use it',cue:'Lead blocks that shield a source of radiation.',fig:function(){return ph('leadshield',{alt:'A wall of thick grey lead blocks with a radiation warning sign'})},
  type:'choice',task:'e2-f3',q:'Why does a radiographer stand behind a lead screen?',
  opts:['Lead reflects X-rays back to the patient.','Lead absorbs X-rays, so fewer reach her.','Lead makes the X-ray image clearer.','Lead keeps the room warm.'],correct:'Lead absorbs X-rays, so fewer reach her.',
  good:'Yes. Fewer X-rays reach her cells.',
  why:{'Lead reflects X-rays back to the patient.':'Lead absorbs X-rays. It does not send them back to the patient.','Lead makes the X-ray image clearer.':'The screen is for the radiographer\'s safety. Lead absorbs X-rays.','Lead keeps the room warm.':'The screen is for safety. Lead absorbs X-rays, so fewer reach the radiographer.'}},
 {stage:1,kick:'Explain it',cue:'An X-ray machine in a hospital.',fig:function(){return ph('xraymachine',{alt:'An X-ray machine above a patient bed in a hospital room',maxH:420})},
  type:'text',task:'e2-f4',q:'Explain why a doctor limits the number of X-ray images a patient has in a year. [2]',placeholder:'X-rays can …',minWords:10,
  model:'X-rays are ionising and can damage or kill cells. The more X-rays the body absorbs, the higher the chance of harm, such as cancer.'}
]});

/* ---------- exit ticket photos ---------- */
QuizPhotos({id:'e2-exit',photos:{
 'e2-x1':["cobalt", "A gamma ray source.", "A gamma ray source glowing blue at the bottom of a deep pool of water"],
 'e2-x2':["xrayhand", "An X-ray image of a hand.", "An X-ray image of the bones of a hand"],
 'e2-x3':["humanir", "A thermal image of a person.", "A thermal image of a man, with his warm face and hands in yellow and orange"],
 'e2-x4':["phonemast", "Microwave aerials on a mast.", "Mobile phone aerials on a tall mast"],
 'e2-x5':["strawberry", "A strawberry.", "A single red strawberry"]}});
