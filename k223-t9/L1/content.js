
/* ================= K223 Topic 9 Lesson 1: Properties of electromagnetic waves (runs after livekit.js) ================= */

/* ---------- the electromagnetic spectrum as a strip of seven boxes, in order of increasing frequency from left to right.
   No values are drawn, so the boxes are equal in width. hide = {index: letter} covers a region with a letter. ---------- */
var REG=[['Radio','waves'],['Micro-','waves'],['Infrared',''],['Visible','light'],['Ultra-','violet'],['X-rays',''],['Gamma','rays']];
function strip(hide,lit){hide=hide||{};var b='<rect x="0" y="0" width="760" height="300" rx="22" fill="'+LIGHT+'"/>';
 b+='<text x="380" y="46" text-anchor="middle" class="e9-sv-h">Wavelength increases ←</text>';
 REG.forEach(function(r,i){var x=30+i*100,L=hide[i];
  b+='<rect x="'+(x+3)+'" y="70" width="94" height="130" rx="12" fill="'+(lit===i?'#F2B84B':'#fff')+'" fill-opacity="'+(lit===i?'.45':'1')+'" stroke="'+INK+'" stroke-width="2.5"/>';
  if(L)b+='<text x="'+(x+50)+'" y="150" text-anchor="middle" class="e9-sv-big">'+L+'</text>';
  else if(r[1])b+='<text x="'+(x+50)+'" y="128" text-anchor="middle" class="e9-sv-t">'+r[0]+'</text><text x="'+(x+50)+'" y="156" text-anchor="middle" class="e9-sv-t">'+r[1]+'</text>';
  else b+='<text x="'+(x+50)+'" y="142" text-anchor="middle" class="e9-sv-t">'+r[0]+'</text>'});
 b+='<path d="M60 246H700" stroke="'+INK+'" stroke-width="3"/><path d="M700 246l-16-9v18z" fill="'+INK+'"/>';
 b+='<text x="380" y="282" text-anchor="middle" class="e9-sv-h">Frequency increases →</text>';
 var nm=Object.keys(hide).length?'The electromagnetic spectrum in order of increasing frequency, from radio waves on the left to gamma rays on the right. Some regions are covered by letters.':'The electromagnetic spectrum in order of increasing frequency: radio waves, microwaves, infrared, visible light, ultraviolet, X-rays and gamma rays.';
 return svg(300,nm,b)}

/* ---------- starter, each question with its photo ---------- */
Staged({id:'st-start',next:'mode-investigate',stages:['STARTER'],steps:[
 {stage:0,kick:'From Topic 8',cue:'Ripples on a lake.',fig:function(){return ph('ripples',{alt:'Small ripples spreading across the surface of a lake'})},
  intro:'<p class="stg-p">You learnt this in Topic 8.</p>',
  type:'num',task:'e1-st1',unit:'m/s',q:'A water wave has a frequency of 2.0 Hz and a wavelength of 0.50 m. Calculate the speed of the wave, in metres per second (m/s). [1]',correct:1,
  good:'Yes. v = fλ = 2.0 × 0.50 = 1.0 m/s.',
  wrong:function(x){return Math.abs(x-4)<1e-6?'You divided the frequency by the wavelength. The speed is the frequency multiplied by the wavelength, v = fλ.':Math.abs(x-0.25)<1e-6?'You divided the wavelength by the frequency. Multiply the frequency by the wavelength, v = fλ.':'Hint: In Topic 8, what is the relationship between speed, frequency and wavelength?'}},
 {stage:0,kick:'Your view',cue:'An X-ray image of a hand.',fig:function(){return ph('xrayhand',{alt:'An X-ray image of the bones of a hand',maxH:400})},
  type:'text',task:'e1-st2',q:'A radio station and an X-ray machine both give out electromagnetic waves. Suggest whether the X-rays or the radio waves travel faster in a vacuum. Explain your answer. [2]',placeholder:'I think … because …',minWords:8,
  model:'Both travel at the same speed. All electromagnetic waves travel at the same speed of 3.0 × 10⁸ m/s in a vacuum.'}
]});

/* ---------- 9.1 naming the family: vacuum, electromagnetic waves, transverse ---------- */
Staged({id:'st-what',next:'e1-race-lab',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Name it',cue:'The Sun in ultraviolet light.',fig:function(){return ph('sun',{alt:'The Sun photographed in ultraviolet light by a NASA spacecraft'})},
  name:'Space is a <b>vacuum</b>, with almost no particles in it.',
  type:'choice',task:'e1-w1',q:'Which statement about space is correct?',
  opts:['It is filled with air.','It is a vacuum.','It is filled with water vapour.','It is filled with dust.'],correct:'It is a vacuum.',
  good:'Yes. Space is a vacuum, so light does not need a medium to travel.',
  why:{'It is filled with air.':'The air around the Earth ends about 100 km above the ground. Most of the space between the Sun and the Earth is a vacuum.','It is filled with water vapour.':'Water vapour is found in the air near the ground. Space has almost no particles in it.','It is filled with dust.':'There is very little dust in space. Light travels through the vacuum of space.'}},
 {stage:0,kick:'Name it',cue:'A foghorn on a lighthouse.',fig:function(){return ph('foghorn',{alt:'A large black foghorn on top of a lighthouse'})},
  name:'Light, radio waves and X-rays are <b>electromagnetic waves</b>.',
  type:'choice',task:'e1-w2',q:'Which ship part does not give out electromagnetic waves?',
  opts:['The navigation lights','The radar','The foghorn','The radio transmitter'],correct:'The foghorn',
  good:'Yes. A foghorn gives out sound waves.',
  why:{'The navigation lights':'The navigation lights give out light. Light is an electromagnetic wave.','The radar':'Radar sends out microwaves. Microwaves are electromagnetic waves.','The radio transmitter':'A radio transmitter sends out radio waves. Radio waves are electromagnetic waves.'}},
 {stage:1,kick:'Use it',cue:'A slinky, like the one in Topic 8.',fig:function(){return ph('slinky',{alt:'A coiled plastic slinky spring'})},
  name:'Electromagnetic waves are <b>transverse waves</b>.',
  type:'choice',task:'e1-w3',q:'Which pair is transverse, then longitudinal?',
  opts:['Sound, then visible light','Sound, then radio waves','Visible light, then sound','X-rays, then radio waves'],correct:'Visible light, then sound',
  good:'Yes. Light is a transverse wave. Sound is a longitudinal wave.',
  why:{'Sound, then visible light':'This is the other way round. Sound is a longitudinal wave and visible light is a transverse wave.','Sound, then radio waves':'Radio waves are electromagnetic waves, so radio waves are transverse waves. Sound is a longitudinal wave.','X-rays, then radio waves':'X-rays and radio waves are both electromagnetic waves, so both are transverse waves.'}},
 {stage:2,kick:'Explain it',cue:'A solar flare on the Sun, seen by NASA in different wavelengths.',fig:function(){return ph('flare',{alt:'A bright solar flare on the edge of the Sun, shown in six colours'})},
  type:'text',task:'e1-w4',q:'Explain why we can see the light from a solar flare on the Sun but cannot hear the explosion. [2]',placeholder:'We can see the light because … but …',minWords:10,
  model:'Light is an electromagnetic wave, so light can travel through a vacuum. Sound waves need a medium, so sound waves cannot travel through the vacuum of space.'}
]});

/* ---------- guided calculation 1, fully guided: the time taken by the message from Mars (t = d ÷ v) ---------- */
var figC1=CalcFig({caption:'Radio message from Mars, 2021',head:['Quantity','Value'],rows:[['Distance','205 000 000 km'],['Speed','300 000 km/s']]});
Staged({id:'st-calc1',next:'e1-comic-louder',stages:['FORMULA','VALUES','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The readings, and a calculator.',fig:figC1,intro:'<p class="stg-p">Hint: Start from speed = distance ÷ time.</p>',
  type:'choice',task:'e1-c1a',q:'Which formula is used to calculate the time taken by the radio message?',opts:['time = speed ÷ distance','time = distance ÷ speed','time = distance × speed','time = distance + speed'],correct:'time = distance ÷ speed',
  good:'Yes. speed = distance ÷ time, so time = distance ÷ speed.',
  why:{'time = speed ÷ distance':'This is the formula turned upside down. speed = distance ÷ time, so time = distance ÷ speed.','time = distance × speed':'Multiplying gives a very large number with no meaning. speed = distance ÷ time, so time = distance ÷ speed.','time = distance + speed':'A distance and a speed cannot be added. speed = distance ÷ time, so time = distance ÷ speed.'}},
 {stage:1,kick:'Values',cue:'The distance is in the table.',fig:figC1,
  type:'num',task:'e1-c1b',unit:'km',q:'State the distance from Mars to the Earth, in kilometres (km). Type the number without spaces.',correct:205000000,
  good:'Yes. The distance is 205 000 000 km.',wrong:function(x){return Math.abs(x-300000)<1e-6?'That is the speed. Read the distance from the first row of the table.':Math.abs(x-205)<1e-6?'Type all the zeros. 205 million is 205 000 000.':'Read the first row of the table, and type the number without spaces.'}},
 {stage:1,kick:'Values',cue:'The speed is in the table.',fig:figC1,
  type:'num',task:'e1-c1c',unit:'km/s',q:'State the speed of radio waves in a vacuum, in kilometres per second (km/s). Type the number without spaces.',correct:300000,
  good:'Yes. 3.0 × 10⁸ m/s is 300 000 km/s.',wrong:function(x){return Math.abs(x-300000000)<1e-6?'That is the speed in metres per second. The distance is in kilometres, so use the speed in kilometres per second.':'Read the second row of the table.'}},
 {stage:2,kick:'Calculate',cue:'Key in the numbers on the calculator.',fig:figC1,intro:'<p class="stg-p">time = distance ÷ speed = 205 000 000 ÷ 300 000</p>',
  type:'num',task:'e1-c1d',unit:'s',q:'Calculate the time taken by the radio message to travel from Mars to the Earth, in seconds (s). Give your answer to 3 significant figures.',correct:683,
  good:'Yes. 205 000 000 ÷ 300 000 = 683 s. That is about 11 minutes 23 seconds, the delay that mission control waited for.',
  wrong:function(x){return Math.abs(x-683.333333)<0.01?'Round to 3 significant figures.':x>1e9?'You multiplied. Divide the distance by the speed.':x<1?'You divided the speed by the distance. Divide the distance by the speed.':'Key in 205000000, then ÷, then 300000, then =.'}},
 {stage:3,kick:'Your turn',cue:'A new distance.',fig:CalcFig({caption:'Light from the Sun',head:['Quantity','Value'],rows:[['Distance','150 000 000 km'],['Speed of light','300 000 km/s']]}),
  type:'num',task:'e1-c1e',unit:'s',q:'Light from the Sun travels 150 000 000 km to the Earth. Calculate the time taken by the light, in seconds (s). [2]',correct:500,
  good:'Yes. 150 000 000 ÷ 300 000 = 500 s. The sunlight you see left the Sun about 8 minutes ago :D',
  wrong:function(x){return x>1e9?'You multiplied. Divide the distance by the speed.':x<1?'You divided the speed by the distance. Divide the distance by the speed.':'Key in 150000000, then ÷, then 300000, then =.'}}
]});

/* ---------- 9.1 using the order of the spectrum ---------- */
Staged({id:'st-order',next:'e1-calc2',stages:['USE IT','EXPLAIN IT'],steps:[
 {stage:0,kick:'Use it',cue:'The spectrum, with two regions covered by P and Q.',fig:function(){return strip({1:'Q',4:'P'})},
  type:'choice',task:'e1-o1',q:'Which row names the regions P and Q?',
  opts:['P: microwaves. Q: ultraviolet.','P: ultraviolet. Q: microwaves.','P: infrared. Q: X-rays.','P: X-rays. Q: infrared.'],correct:'P: ultraviolet. Q: microwaves.',
  good:'Yes. Ultraviolet lies between visible light and X-rays. Microwaves lie between radio waves and infrared.',
  why:{'P: microwaves. Q: ultraviolet.':'This is the other way round. P is next to visible light on the side of higher frequency, so P is ultraviolet.','P: infrared. Q: X-rays.':'Infrared and X-rays are already shown on the strip. Read the regions on each side of P and of Q.','P: X-rays. Q: infrared.':'X-rays and infrared are already shown on the strip. Read the regions on each side of P and of Q.'}},
 {stage:0,kick:'Use it',cue:'Microwaves, ultraviolet radiation and X-rays.',fig:function(){return strip()},
  type:'choice',task:'e1-o2',q:'Which of the three has the shortest wavelength?',
  opts:['Microwaves','Ultraviolet radiation','X-rays','All three have the same wavelength'],correct:'X-rays',
  good:'Yes. X-rays have the highest frequency of the three, so X-rays have the shortest wavelength.',
  why:{'Microwaves':'Microwaves have the lowest frequency of the three, so microwaves have the longest wavelength.','Ultraviolet radiation':'X-rays have a higher frequency than ultraviolet radiation, so X-rays have a shorter wavelength.','All three have the same wavelength':'The three have the same speed in a vacuum, but different frequencies, so their wavelengths are different.'}},
 {stage:0,kick:'Use it',cue:'Microwaves, ultraviolet radiation and X-rays again.',fig:function(){return strip()},
  type:'choice',task:'e1-o3',q:'Which of the three carries the least energy?',
  opts:['X-rays','Ultraviolet radiation','Microwaves','All three carry the same energy'],correct:'Microwaves',
  good:'Yes. Microwaves have the lowest frequency of the three, so microwaves carry the least energy.',
  why:{'X-rays':'X-rays have the highest frequency of the three, so X-rays carry the most energy.','Ultraviolet radiation':'Microwaves have a lower frequency than ultraviolet radiation, so microwaves carry less energy.','All three carry the same energy':'The higher the frequency of an electromagnetic wave, the more energy the wave carries.'}},
 {stage:1,kick:'Explain it',cue:'Infrared and ultraviolet sit on each side of visible light.',fig:function(){return strip(null,2)},
  type:'text',task:'e1-o4',q:'State how the frequency and the wavelength of infrared radiation differ from those of ultraviolet radiation. [2]',placeholder:'Infrared radiation has a … frequency and a … wavelength …',minWords:10,
  model:'Infrared radiation has a lower frequency than ultraviolet radiation. Infrared radiation has a longer wavelength than ultraviolet radiation.'}
]});

/* ---------- guided calculation 2, fully guided: the wavelength of a radio station (λ = v ÷ f) ---------- */
var figC2=CalcFig({caption:'A radio station',head:['Quantity','Value'],rows:[['Frequency','92.0 MHz'],['Speed of radio waves','3.0 × 10⁸ m/s']]});
Staged({id:'st-calc2',next:'e1-calc3',stages:['FORMULA','VALUES','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The readings, and a calculator.',fig:figC2,intro:'<p class="stg-p">Hint: Start from the wave equation, v = fλ.</p>',
  type:'choice',task:'e1-c2a',q:'Which formula is used to calculate the wavelength of the radio waves?',opts:['λ = f ÷ v','λ = v × f','λ = v ÷ f','λ = v − f'],correct:'λ = v ÷ f',
  good:'Yes. v = fλ, so λ = v ÷ f.',
  why:{'λ = f ÷ v':'This is the formula turned upside down. v = fλ, so λ = v ÷ f.','λ = v × f':'v = fλ, so divide the speed by the frequency to find λ.','λ = v − f':'A speed and a frequency cannot be subtracted. v = fλ, so λ = v ÷ f.'}},
 {stage:1,kick:'Values',cue:'The frequency is in the table.',fig:figC2,intro:'<p class="stg-p">Mega, M, means 10⁶, so 1 MHz = 1 000 000 Hz.</p>',
  type:'num',task:'e1-c2b',unit:'Hz',q:'State the frequency of the radio station, in hertz (Hz). Type the number without spaces.',correct:92000000,
  good:'Yes. 92.0 MHz = 92.0 × 10⁶ Hz = 92 000 000 Hz.',wrong:function(x){return Math.abs(x-92)<1e-6?'That is the frequency in megahertz. Change it to hertz first.':Math.abs(x-92000)<1e-6?'That is the frequency in kilohertz. Mega means 10⁶.':'92.0 MHz = 92.0 × 1 000 000 Hz.'}},
 {stage:1,kick:'Values',cue:'The speed is in the table.',fig:figC2,
  type:'num',task:'e1-c2c',unit:'m/s',q:'State the speed of radio waves, in metres per second (m/s). Type the number without spaces.',correct:300000000,
  good:'Yes. 3.0 × 10⁸ m/s = 300 000 000 m/s.',wrong:function(x){return Math.abs(x-3)<1e-6?'Type the whole number. 3.0 × 10⁸ is 3 followed by eight zeros.':'3.0 × 10⁸ is 3 followed by eight zeros.'}},
 {stage:2,kick:'Calculate',cue:'Key in the numbers on the calculator.',fig:figC2,intro:'<p class="stg-p">λ = v ÷ f = 300 000 000 ÷ 92 000 000</p>',
  type:'num',task:'e1-c2d',unit:'m',q:'Calculate the wavelength of the radio waves, in metres (m). Give your answer to 3 significant figures.',correct:3.26,
  good:'Yes. 300 000 000 ÷ 92 000 000 = 3.26 m.',
  wrong:function(x){return Math.abs(x-3.2608696)<0.001?'Round to 3 significant figures.':x<1?'You divided the frequency by the speed. Divide the speed by the frequency.':x>1e9?'You multiplied. Divide the speed by the frequency.':'Key in 300000000, then ÷, then 92000000, then =.'}},
 {stage:3,kick:'Your turn',cue:'A new radio station.',fig:CalcFig({caption:'Another radio station',head:['Quantity','Value'],rows:[['Frequency','98.7 MHz'],['Speed of radio waves','3.0 × 10⁸ m/s']]}),
  type:'num',task:'e1-c2e',unit:'m',q:'A radio station broadcasts at 98.7 MHz. Calculate the wavelength of its radio waves, in metres (m). Give your answer to 3 significant figures. [2]',correct:3.04,
  good:'Yes. 300 000 000 ÷ 98 700 000 = 3.04 m.',
  wrong:function(x){return Math.abs(x-3.0395137)<0.001?'Round to 3 significant figures.':x<1?'You divided the frequency by the speed. Divide the speed by the frequency.':'Change 98.7 MHz into hertz first, then divide the speed by the frequency.'}}
]});

/* ---------- guided calculation 3, step names only: the frequency of a satellite signal (f = v ÷ λ) ---------- */
var figC3=CalcFig({caption:'A satellite link from Singapore to Sydney',head:['Quantity','Value'],rows:[['Wavelength of the microwaves','0.050 m'],['Speed of microwaves','3.0 × 10⁸ m/s']]});
Staged({id:'st-calc3',next:'e1-comic-remote',stages:['FORMULA','VALUES','CALCULATE','YOUR TURN'],steps:[
 {stage:0,kick:'Formula',cue:'The readings, and a calculator.',fig:figC3,
  type:'choice',task:'e1-c3a',q:'Which formula is used to calculate the frequency of the microwaves?',opts:['f = v × λ','f = λ ÷ v','f = v − λ','f = v ÷ λ'],correct:'f = v ÷ λ',
  good:'Yes. v = fλ, so f = v ÷ λ.',
  why:{'f = v × λ':'v = fλ, so divide the speed by the wavelength to find f.','f = λ ÷ v':'This is the formula turned upside down. f = v ÷ λ.','f = v − λ':'A speed and a wavelength cannot be subtracted. f = v ÷ λ.'}},
 {stage:1,kick:'Values',cue:'The wavelength is in the table.',fig:figC3,
  type:'num',task:'e1-c3b',unit:'m',q:'State the wavelength of the microwaves, in metres (m).',correct:0.05,
  good:'Yes. The wavelength is 0.050 m, which is 5.0 cm.',wrong:function(x){return Math.abs(x-5)<1e-6?'That is the wavelength in centimetres. Use metres.':'Read the first row of the table.'}},
 {stage:1,kick:'Values',cue:'The speed is in the table.',fig:figC3,
  type:'num',task:'e1-c3c',unit:'m/s',q:'State the speed of the microwaves, in metres per second (m/s). Type the number without spaces.',correct:300000000,
  good:'Yes. 300 000 000 m/s.',wrong:function(x){return 'Microwaves travel at the same speed as every electromagnetic wave. 3.0 × 10⁸ is 3 followed by eight zeros.'}},
 {stage:2,kick:'Calculate',cue:'Key in the numbers on the calculator.',fig:figC3,
  type:'num',task:'e1-c3d',unit:'Hz',q:'Calculate the frequency of the microwaves, in hertz (Hz). Type the number without spaces.',correct:6000000000,
  good:'Yes. 300 000 000 ÷ 0.050 = 6 000 000 000 Hz, which is 6.0 × 10⁹ Hz.',
  wrong:function(x){return Math.abs(x-15000000)<1?'You multiplied. Divide the speed by the wavelength.':Math.abs(x-60000000)<1?'You used 5.0 for the wavelength. Use 0.050 m.':'Divide the speed by the wavelength.'}},
 {stage:3,kick:'Your turn',cue:'A Wi-Fi router.',fig:CalcFig({caption:'A Wi-Fi router',head:['Quantity','Value'],rows:[['Wavelength of the microwaves','0.125 m'],['Speed of microwaves','3.0 × 10⁸ m/s']]}),
  type:'num',task:'e1-c3e',unit:'Hz',q:'A Wi-Fi router gives out microwaves of wavelength 0.125 m. Calculate the frequency of the microwaves, in hertz (Hz). [2]',correct:2400000000,
  good:'Yes. 300 000 000 ÷ 0.125 = 2 400 000 000 Hz, which is 2.4 × 10⁹ Hz.',
  wrong:function(x){return Math.abs(x-37500000)<1?'You multiplied. Divide the speed by the wavelength.':'Divide the speed by the wavelength.'}}
]});

/* ---------- exit ticket: a photo beside each question ---------- */
QuizPhotos({id:'e1-exit',photos:{
 'e1-x1':["radiotel", "A radio telescope.", "A large radio telescope dish at dusk"],
 'e1-x2':["prism", "Light passing through a prism.", "White light passing through a glass prism and splitting into colours"],
 'e1-x3':["remote", "A TV remote control.", "A TV remote control"],
 'e1-x4':["mars", "Mars.", "The planet Mars photographed by the Hubble Space Telescope"],
 'e1-x5':["firstlook", "Perseverance on Mars.", "The first colour picture from Perseverance on Mars"]}});
