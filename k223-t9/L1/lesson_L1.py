"""K223 Topic 9 Lesson 1: Properties of electromagnetic waves. The deck's settings, Hub tasks and slide order for build_t9.py."""
from notes_e1 import NOTES
TOPIC = 'k223-t9-l1'
TITLE = 'Topic 9 · Electromagnetic Spectrum · Lesson 1'
FILE = 'K223-T9-L1.html'
START, EXIT = 'e1-starter', 'e1-exit'
REPL = {'__MARS__': 'mars', '__DSN__': 'dsn', '__FIRSTLOOK__': 'firstlook', '__ROVER__': 'rover'}
LABPH = []
QUIZ = ['e1-x1', 'e1-x2', 'e1-x3', 'e1-x4', 'e1-x5']
SEG = [['mode-investigate', 'How did a rover land on Mars before anyone on Earth knew?', 'spiral'],
       ['sx-e1-p1', 'What are electromagnetic waves, and how are they arranged?', 'barred'],
       ['e1-notes', 'What have you learnt today?', 'spiral']]

# the simulations' own questions (sims/tasks.json, read from each simulation by sims/extract.js), 11 Dec 2026
import json as _json, os as _os
SIMT = _json.load(open(_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), 'sims', 'tasks.json'), encoding='utf-8'))
SIMOBJ = {'e1-race-lab': 'LOa', 'e1-order-lab': 'LOb', 'e2-see-lab': 'LOc', 'e2-dispatch': 'LOc', 'e2-cells-lab': 'LOd'}
def sim_ids(slide): return [t['id'] for t in SIMT if t['slide'] == slide]
def sim_tasks(T, slides):
    for t in SIMT:
        if t['slide'] in slides:
            T(t['id'], t['slide'], t['question'], t['options'] or None, t['correct'], t['model'], t['kind'], obj=SIMOBJ[t['slide']])

def tasks(T):
    sim_tasks(T, ['e1-race-lab', 'e1-order-lab'])
    T('e1-st1', 'e1-starter', 'A water wave has a frequency of 2.0 Hz and a wavelength of 0.50 m. Calculate the speed of the wave, in metres per second (m/s).', correct=1, kind='number', unit='m/s',
      model='v = fλ = 2.0 × 0.50 = 1.0 m/s')
    T('e1-st2', 'e1-starter', 'A radio station and an X-ray machine both give out electromagnetic waves. Suggest whether the X-rays or the radio waves travel faster in a vacuum. Explain your answer. [2]', kind='written',
      model='Both travel at the same speed. All electromagnetic waves travel at the same speed of 3.0 × 10⁸ m/s in a vacuum.')
    T('e1-w1', 'e1-what', 'Which statement about the space between the Sun and the Earth is correct?',
      ['It is filled with air.', 'It is a vacuum.', 'It is filled with water vapour.', 'It is filled with dust.'],
      'It is a vacuum.', 'Space is a vacuum, so light does not need a medium to travel.')
    T('e1-w2', 'e1-what', 'A ship uses navigation lights, radar, a radio transmitter and a foghorn. Which of these does not give out electromagnetic waves?',
      ['The navigation lights', 'The radar', 'The foghorn', 'The radio transmitter'], 'The foghorn', 'A foghorn gives out sound waves. Sound waves are not electromagnetic waves.')
    T('e1-w3', 'e1-what', 'Which row gives a transverse wave, then a longitudinal wave?',
      ['Sound, then visible light', 'Sound, then radio waves', 'Visible light, then sound', 'X-rays, then radio waves'],
      'Visible light, then sound', 'Visible light is an electromagnetic wave, so it is a transverse wave. Sound is a longitudinal wave.')
    T('e1-w4', 'e1-what', 'Explain why we can see the light from a solar flare on the Sun but cannot hear the explosion. [2]', kind='written',
      model='Light is an electromagnetic wave, so light can travel through a vacuum. Sound waves need a medium, so sound waves cannot travel through the vacuum of space.')
    T('e1-c1a', 'e1-calc1', 'Which formula is used to calculate the time taken by the radio message?', ['time = speed ÷ distance', 'time = distance ÷ speed', 'time = distance × speed', 'time = distance + speed'],
      'time = distance ÷ speed', 'speed = distance ÷ time, so time = distance ÷ speed.')
    for tid, q, c, u in [('e1-c1b', 'State the distance from Mars to the Earth, in kilometres (km).', 205000000, 'km'),
                         ('e1-c1c', 'State the speed of radio waves in a vacuum, in kilometres per second (km/s).', 300000, 'km/s'),
                         ('e1-c1d', 'Calculate the time taken by the radio message to travel from Mars to the Earth, in seconds (s). Give your answer to 3 significant figures.', 683, 's'),
                         ('e1-c1e', 'Light from the Sun travels 150 000 000 km to the Earth. Calculate the time taken by the light, in seconds (s).', 500, 's')]:
        T(tid, 'e1-calc1', q, correct=c, kind='number', unit=u)
    T('e1-o1', 'e1-order', 'The diagram shows the electromagnetic spectrum in order of increasing frequency. Which row names the regions P and Q?',
      ['P: microwaves. Q: ultraviolet.', 'P: ultraviolet. Q: microwaves.', 'P: infrared. Q: X-rays.', 'P: X-rays. Q: infrared.'], 'P: ultraviolet. Q: microwaves.', obj='LOb')
    T('e1-o2', 'e1-order', 'Microwaves, ultraviolet radiation and X-rays are electromagnetic waves. Which of the three has the shortest wavelength?',
      ['Microwaves', 'Ultraviolet radiation', 'X-rays', 'All three have the same wavelength'], 'X-rays', obj='LOb')
    T('e1-o3', 'e1-order', 'Which of microwaves, ultraviolet radiation and X-rays carries the least energy?',
      ['X-rays', 'Ultraviolet radiation', 'Microwaves', 'All three carry the same energy'], 'Microwaves', obj='LOb')
    T('e1-o4', 'e1-order', 'State how the frequency and the wavelength of infrared radiation differ from those of ultraviolet radiation. [2]', kind='written', obj='LOb',
      model='Infrared radiation has a lower frequency than ultraviolet radiation. Infrared radiation has a longer wavelength than ultraviolet radiation.')
    T('e1-c2a', 'e1-calc2', 'Which formula is used to calculate the wavelength of the radio waves?', ['λ = f ÷ v', 'λ = v × f', 'λ = v ÷ f', 'λ = v − f'], 'λ = v ÷ f', obj='LOb')
    for tid, q, c, u in [('e1-c2b', 'State the frequency of the radio station, in hertz (Hz).', 92000000, 'Hz'),
                         ('e1-c2c', 'State the speed of radio waves, in metres per second (m/s).', 300000000, 'm/s'),
                         ('e1-c2d', 'Calculate the wavelength of the radio waves, in metres (m). Give your answer to 3 significant figures.', 3.26, 'm'),
                         ('e1-c2e', 'A radio station broadcasts at 98.7 MHz. Calculate the wavelength of its radio waves, in metres (m). Give your answer to 3 significant figures.', 3.04, 'm')]:
        T(tid, 'e1-calc2', q, correct=c, kind='number', unit=u, obj='LOb')
    T('e1-c3a', 'e1-calc3', 'Which formula is used to calculate the frequency of the microwaves?', ['f = v × λ', 'f = λ ÷ v', 'f = v − λ', 'f = v ÷ λ'], 'f = v ÷ λ', obj='LOb')
    for tid, q, c, u in [('e1-c3b', 'State the wavelength of the microwaves, in metres (m).', 0.05, 'm'),
                         ('e1-c3c', 'State the speed of the microwaves, in metres per second (m/s).', 300000000, 'm/s'),
                         ('e1-c3d', 'Calculate the frequency of the microwaves, in hertz (Hz).', 6000000000, 'Hz'),
                         ('e1-c3e', 'A Wi-Fi router gives out microwaves of wavelength 0.125 m. Calculate the frequency of the microwaves, in hertz (Hz).', 2400000000, 'Hz')]:
        T(tid, 'e1-calc3', q, correct=c, kind='number', unit=u, obj='LOb')
    # exit ticket: one question per idea, the starter's misconception and the story
    T('e1-x1', 'e1-exit', 'Gamma rays and radio waves leave a star at the same moment. Which statement is correct?',
      ['Gamma rays arrive first, because they carry more energy.', 'Both arrive together, because they travel at the same speed.',
       'Radio waves arrive first, because their wavelength is longer.', 'Gamma rays arrive first, because their frequency is higher.'],
      'Both arrive together, because they travel at the same speed.', 'All electromagnetic waves travel at the same speed of 3.0 × 10⁸ m/s in a vacuum, so both arrive at the same time.',
      why={'Gamma rays arrive first, because they carry more energy.': 'Gamma rays do carry more energy, but energy does not change the speed. All electromagnetic waves travel at 3.0 × 10⁸ m/s in a vacuum.',
           'Radio waves arrive first, because their wavelength is longer.': 'A longer wavelength does not make a wave faster. All electromagnetic waves travel at 3.0 × 10⁸ m/s in a vacuum.',
           'Gamma rays arrive first, because their frequency is higher.': 'A higher frequency gives a shorter wavelength, not a higher speed. All electromagnetic waves travel at 3.0 × 10⁸ m/s in a vacuum.'})
    T('e1-x2', 'e1-exit', 'Which region has a higher frequency than visible light but a lower frequency than X-rays?',
      ['Infrared radiation', 'Gamma rays', 'Microwaves', 'Ultraviolet radiation'], 'Ultraviolet radiation',
      'Ultraviolet radiation lies between visible light and X-rays in the spectrum.', obj='LOb',
      why={'Infrared radiation': 'Infrared radiation has a lower frequency than visible light. Look on the other side of visible light.',
           'Gamma rays': 'Gamma rays have a higher frequency than X-rays, so they are beyond X-rays.',
           'Microwaves': 'Microwaves have a lower frequency than visible light. Look between visible light and X-rays.'})
    T('e1-x3', 'e1-exit', 'A TV remote control gives out waves of wavelength 9.4 × 10⁻⁷ m. Visible light has wavelengths from 4.0 × 10⁻⁷ m to 7.0 × 10⁻⁷ m. Why can we not see the signal?',
      ['It is a sound wave.', 'It is ultraviolet radiation.', 'It is infrared radiation.', 'It travels too fast for our eyes.'],
      'It is infrared radiation.', 'The wavelength is longer than that of visible light, so the signal is infrared radiation. Our eyes can only detect visible light.', obj='LOb',
      why={'It travels too fast for our eyes.': 'Visible light travels at the same speed and we can see it. The wavelength is outside the range our eyes detect.',
           'It is ultraviolet radiation.': 'Ultraviolet radiation has a shorter wavelength than visible light. 9.4 × 10⁻⁷ m is longer, so the signal is infrared radiation.',
           'It is a sound wave.': 'A remote control gives out an electromagnetic wave, not sound. Its wavelength is longer than that of visible light, so it is infrared radiation.'})
    T('e1-x4', 'e1-exit', 'On another day, Mars is 225 000 000 km from the Earth. Radio waves travel at 300 000 km/s. What is the time taken by a radio message from Mars to reach the Earth?',
      ['0.0013 s', '75 s', '6.75 × 10¹³ s', '750 s'], '750 s', 'time = distance ÷ speed = 225 000 000 ÷ 300 000 = 750 s.',
      why={'0.0013 s': 'You divided the speed by the distance. time = distance ÷ speed.', '75 s': 'Check the zeros. 225 000 000 ÷ 300 000 = 750.', '6.75 × 10¹³ s': 'You multiplied. time = distance ÷ speed.'})
    T('e1-x5', 'e1-exit', 'Mission control heard “Touchdown confirmed” 11 minutes after Perseverance landed on Mars. Which statement explains this?',
      ['The rover waited 11 minutes before it sent the message.', 'The radio waves took 11 minutes to travel 205 million km.', 'The radio waves slowed down in the air of Mars.', 'The engineers took 11 minutes to read the message.'],
      'The radio waves took 11 minutes to travel 205 million km.', 'Radio waves travel at 3.0 × 10⁸ m/s. Mars was 205 million km away, so the message took about 11 minutes to reach the Earth.',
      why={'The rover waited 11 minutes before it sent the message.': 'The rover sent its messages straight away. The radio waves took time to cross 205 million km.',
           'The radio waves slowed down in the air of Mars.': 'The air of Mars is very thin and does not slow radio waves by minutes. The delay came from the long distance.',
           'The engineers took 11 minutes to read the message.': 'The engineers read each message as it arrived. The radio waves took 11 minutes to arrive.'})

def order(COM):
    return [('welcome', 'Electromagnetic Spectrum', []),
            ('e1-starter', "Let's see what you already know :D", ['e1-st1', 'e1-st2']),
            ('mode-investigate', 'How did a rover land on Mars before anyone on Earth knew?', []),
            ('e1-what', 'What kind of wave can cross empty space?', ['e1-w1', 'e1-w2', 'e1-w3', 'e1-w4']),
            ('e1-race-lab', 'Do some electromagnetic waves reach Earth faster than others?', sim_ids('e1-race-lab')),
            ('e1-calc1', 'How long did the message from Mars take?', ['e1-c1a', 'e1-c1b', 'e1-c1c', 'e1-c1d', 'e1-c1e']),
            ('e1-comic-louder', COM['e1-comic-louder']['h1'], []),
            ('e1-order-lab', 'How are the electromagnetic waves arranged?', sim_ids('e1-order-lab')),
            ('e1-order', 'Where does each region sit in the spectrum?', ['e1-o1', 'e1-o2', 'e1-o3', 'e1-o4']),
            ('e1-calc2', 'How long are the radio waves from a radio station?', ['e1-c2a', 'e1-c2b', 'e1-c2c', 'e1-c2d', 'e1-c2e']),
            ('e1-calc3', 'What is the frequency of a satellite signal?', ['e1-c3a', 'e1-c3b', 'e1-c3c', 'e1-c3d', 'e1-c3e']),
            ('e1-comic-remote', COM['e1-comic-remote']['h1'], []),
            ('e1-notes', NOTES['heading'], [c['id'] for c in NOTES['cards']]),
            ('e1-exit', "Can you answer today's question now?", QUIZ)]
