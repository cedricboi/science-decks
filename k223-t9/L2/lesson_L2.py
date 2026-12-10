"""K223 Topic 9 Lesson 2: Applications and effects of electromagnetic waves. The deck's settings, Hub tasks and slide order for build_t9.py."""
from notes_e2 import NOTES
TOPIC = 'k223-t9-l2'
TITLE = 'Topic 9 · Electromagnetic Spectrum · Lesson 2'
FILE = 'K223-T9-L2.html'
START, EXIT = 'e2-starter', 'e2-exit'
REPL = {'__CHANGIAIR__': 'changiair', '__CHANGI__': 'changi', '__AIRPORTIR__': 'airportir', '__HUMANIR__': 'humanir'}
LABPH = []
QUIZ = ['e2-x1', 'e2-x2', 'e2-x3', 'e2-x4', 'e2-x5']
SEG = [['mode-investigate', 'How did Changi Airport find travellers with a fever?', 'spiral'],
       ['sx-e2-p1', 'How do we use each region of the electromagnetic spectrum?', 'barred'],
       ['sx-e2-p2', 'How can electromagnetic waves harm living cells?', 'barred'],
       ['e2-notes', 'What have you learnt today?', 'spiral']]
SORT = [('A worker stands in front of a powerful microwave aerial.', 'Heating effect'), ('A nurse stands next to the patient for many X-ray scans.', 'Ionising effect'),
        ('A man falls asleep next to a strong electric heater.', 'Heating effect'), ('Gamma rays leak from a food sterilising plant.', 'Ionising effect'),
        ('A microwave oven with a broken door seal is switched on.', 'Heating effect'), ('A dentist takes X-ray images all day without a lead screen.', 'Ionising effect'),
        ('A cook leans over a very hot grill for a long time.', 'Heating effect'), ('A worker picks up a gamma ray source without protection.', 'Ionising effect')]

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
    sim_tasks(T, ['e2-see-lab', 'e2-dispatch', 'e2-cells-lab'])
    T('e2-st1', 'e2-starter', 'Which region has a longer wavelength than visible light but a shorter wavelength than microwaves?',
      ['Ultraviolet radiation', 'Infrared radiation', 'Radio waves', 'X-rays'], 'Infrared radiation', obj='LOb')
    T('e2-st2', 'e2-starter', 'A microwave oven and an X-ray machine both give out electromagnetic waves. Suggest whether both can harm the cells in your body in the same way. Explain your answer. [2]',
      kind='written', obj='LOd', model='No. Microwaves heat the cells. X-rays carry much more energy, so they can damage the cells. You will find out more in Part 9.3.')
    for tid, q, o, c in [
        ('e2-u1', 'A library gate reads the RFID tag of a book inside a closed bag. Which statement explains why?',
         ['Radio waves are absorbed by the bag.', 'Radio waves are reflected by the bag.', 'Radio waves pass through the bag.', 'Radio waves heat up the tag.'], 'Radio waves pass through the bag.'),
        ('e2-u2', 'Which statement explains how a microwave oven heats food?',
         ['Microwaves make food radioactive.', 'Water in food absorbs microwaves.', 'Food reflects microwaves.', 'The oven light heats food.'], 'Water in food absorbs microwaves.'),
        ('e2-u3', 'Why does a warmer body show up on a thermal camera?',
         ['It reflects more visible light.', 'It gives out more radio waves.', 'It absorbs more ultraviolet radiation.', 'It gives out more infrared radiation.'], 'It gives out more infrared radiation.'),
        ('e2-v1', 'A doctor looks inside a patient\'s stomach with an endoscope. Which region do its optical fibres carry?', ['X-rays', 'Visible light', 'Gamma rays', 'Microwaves'], 'Visible light'),
        ('e2-v2', 'NEWater plants shine ultraviolet lamps on the water. Which statement explains why?',
         ['It boils the water.', 'It makes the water radioactive.', 'It lets workers see the water.', 'It kills the bacteria.'], 'It kills the bacteria.'),
        ('e2-v3', 'Why can an airport X-ray scanner show a knife inside a suitcase?',
         ['Cloth absorbs X-rays.', 'Cloth reflects X-rays.', 'Metal absorbs X-rays.', 'Metal gives out X-rays.'], 'Metal absorbs X-rays.'),
        ('e2-v4', 'Syringes are sealed in plastic packs, then sterilised with gamma rays. Which statement explains why gamma rays are used?',
         ['Gamma rays melt the pack.', 'Gamma rays pass through and kill bacteria.', 'The pack absorbs gamma rays.', 'The syringes become radioactive.'], 'Gamma rays pass through and kill bacteria.')]:
        T(tid, 'e2-uses1' if tid.startswith('e2-u') else 'e2-uses2', q, o, c, obj='LOc')
    T('e2-u4', 'e2-uses1', 'An intruder alarm detects a person walking into a dark room. Explain why the alarm detects infrared radiation and not visible light. [2]', kind='written', obj='LOc',
      model='A person\'s body gives out infrared radiation, even in the dark. A dark room has very little visible light, so a detector of visible light would not detect the person.')
    T('e2-v5', 'e2-uses2', 'A factory checks metal pipes for cracks inside the metal. Suggest why X-rays are used and not visible light. [2]', kind='written', obj='LOc',
      model='X-rays can pass through the metal, but visible light cannot. A crack lets more X-rays through, so the crack shows up on the image.')
    for k, (c, bn) in enumerate(SORT):
        T('e2-s-%d' % (k + 1), 'e2-sort', 'Heating effect or ionising effect? ' + c, ['Heating effect', 'Ionising effect'], bn, obj='LOd')
    for tid, q, o, c in [
        ('e2-f1', 'A microwave oven door has a metal mesh in it. Which statement explains why?',
         ['The mesh heats the food faster.', 'The mesh lets the microwaves out.', 'The mesh turns the microwaves into light.', 'The mesh reflects the microwaves back inside.'], 'The mesh reflects the microwaves back inside.'),
        ('e2-f2', 'Which is the best way to protect your skin cells from ultraviolet radiation at the beach?',
         ['Drink plenty of cold water.', 'Swim in the sea more often.', 'Put on sunscreen and cover your skin.', 'Stay in the sun until your skin turns red.'], 'Put on sunscreen and cover your skin.'),
        ('e2-f3', 'A radiographer takes many X-ray images every day. Which statement explains why she stands behind a lead screen?',
         ['Lead reflects X-rays back to the patient.', 'Lead absorbs X-rays, so fewer reach her.', 'Lead makes the X-ray image clearer.', 'Lead keeps the room warm.'], 'Lead absorbs X-rays, so fewer reach her.')]:
        T(tid, 'e2-safe', q, o, c, obj='LOd')
    T('e2-f4', 'e2-safe', 'Explain why a doctor limits the number of X-ray images a patient has in a year. [2]', kind='written', obj='LOd',
      model='X-rays are ionising and can damage or kill cells. The more X-rays the body absorbs, the higher the chance of harm, such as cancer.')
    # exit ticket: one item per part in new contexts, back to the starter's misconception and to the story
    T('e2-x1', 'e2-exit', 'Bags of rice are sealed, then sterilised in a factory. Which region is used, and why?',
      ['Infrared radiation, because it heats the bag.', 'Gamma rays, because they pass through the bag and kill bacteria.', 'Radio waves, because they pass through the bag.', 'Visible light, because it shows the rice.'],
      'Gamma rays, because they pass through the bag and kill bacteria.', 'Gamma rays pass through the sealed bag and kill the bacteria and insects in the rice.', obj='LOc',
      why={'Infrared radiation, because it heats the bag.': 'Heating the outside of the bag does not kill the bacteria inside. Gamma rays pass through the bag and kill them.',
           'Radio waves, because they pass through the bag.': 'Radio waves do pass through the bag, but they do not kill bacteria. Gamma rays do.',
           'Visible light, because it shows the rice.': 'Seeing the rice does not sterilise it. Gamma rays pass through the bag and kill the bacteria.'})
    T('e2-x2', 'e2-exit', 'A dentist leaves the room before an X-ray image of a patient\'s teeth is taken. Which statement explains why?',
      ["X-rays can heat the dentist's skin.", 'X-rays are too bright to look at.', 'X-rays make the room radioactive.', "X-rays can ionise and damage the dentist's cells."],
      'X-rays can ionise and damage the dentist\'s cells.', 'The dentist takes many X-ray images every day. X-rays are ionising, so many small doses could damage the dentist\'s cells.', obj='LOd',
      why={'X-rays can heat the dentist\'s skin.': 'X-rays harm cells by ionising them, not mainly by heating them.',
           'X-rays are too bright to look at.': 'X-rays cannot be seen. The dentist leaves because X-rays can ionise and damage cells.',
           'X-rays make the room radioactive.': 'Electromagnetic radiation transfers energy only. The room does not become radioactive.'})
    T('e2-x3', 'e2-exit', 'A rescue team uses a camera to find a person in a dark, smoky room. Which region does the camera detect?',
      ['Ultraviolet radiation', 'X-rays', 'Infrared radiation', 'Visible light'], 'Infrared radiation',
      'A warm body gives out infrared radiation, even in the dark. This is how the cameras at Changi Airport found travellers with a fever.', obj='LOc',
      why={'Ultraviolet radiation': 'A person does not give out ultraviolet radiation. A warm body gives out infrared radiation.',
           'X-rays': 'A person does not give out X-rays. A warm body gives out infrared radiation.',
           'Visible light': 'There is very little visible light in a dark, smoky room. A warm body gives out infrared radiation.'})
    T('e2-x4', 'e2-exit', 'A worker stands very close to a powerful microwave aerial. What is the main harm to his body?',
      ['The microwaves ionise the cells in his body.', 'The microwaves heat the cells in his body.', 'The microwaves make his body radioactive.', 'The microwaves do no harm at all.'],
      'The microwaves heat the cells in his body.', 'Microwaves are absorbed by the water in the body and heat the cells. This is the heating effect.', obj='LOd',
      why={'The microwaves ionise the cells in his body.': 'Microwaves carry too little energy to ionise cells. They heat the cells.',
           'The microwaves make his body radioactive.': 'Electromagnetic radiation transfers energy only. His body does not become radioactive.',
           'The microwaves do no harm at all.': 'Over-exposure to microwaves heats the cells and can cause burns.'})
    T('e2-x5', 'e2-exit', 'Strawberries are exposed to gamma rays before they are sold. Which statement explains why they are safe to eat?',
      ['The gamma rays cook the strawberries.', 'The gamma rays are absorbed by the box.', 'The gamma rays leave after one day.', 'The gamma rays kill bacteria and do not make them radioactive.'],
      'The gamma rays kill bacteria and do not make them radioactive.', 'Electromagnetic radiation transfers energy only. The gamma rays kill the bacteria, and the strawberries do not become radioactive.', obj='LOc',
      why={'The gamma rays cook the strawberries.': 'The strawberries are not cooked. The gamma rays kill the bacteria in them.',
           'The gamma rays are absorbed by the box.': 'The gamma rays pass through the box. That is how they reach the bacteria in the strawberries.',
           'The gamma rays leave after one day.': 'Nothing is left behind to leave. Electromagnetic radiation transfers energy only, so the strawberries never become radioactive.'})

def order(COM):
    return [('welcome', 'Electromagnetic Spectrum', []),
            ('e2-starter', "Let's see what you already know :D", ['e2-st1', 'e2-st2']),
            ('mode-investigate', 'How did Changi Airport find travellers with a fever?', []),
            ('e2-see-lab', 'Which waves can see through things?', sim_ids('e2-see-lab')),
            ('e2-uses1', 'How do we use the low-frequency regions?', ['e2-u1', 'e2-u2', 'e2-u3', 'e2-u4']),
            ('e2-uses2', 'How do we use the high-frequency regions?', ['e2-v1', 'e2-v2', 'e2-v3', 'e2-v4', 'e2-v5']),
            ('e2-dispatch', 'Can you send the right wave for each job?', sim_ids('e2-dispatch')),
            ('e2-comic-hide', COM['e2-comic-hide']['h1'], []),
            ('e2-cells-lab', 'What happens to living cells when they absorb electromagnetic waves?', sim_ids('e2-cells-lab')),
            ('e2-sort', 'Heating effect or ionising effect?', ['e2-s-%d' % (k + 1) for k in range(8)]),
            ('e2-safe', 'How do we stay safe?', ['e2-f1', 'e2-f2', 'e2-f3', 'e2-f4']),
            ('e2-comic-rice', COM['e2-comic-rice']['h1'], []),
            ('e2-notes', NOTES['heading'], [c['id'] for c in NOTES['cards']]),
            ('e2-exit', 'Can you answer the two questions now?', QUIZ)]
