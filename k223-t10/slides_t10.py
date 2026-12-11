"""Write L1/slides.html and L2/slides.html: the engine slides of the two K223 Topic 10 lesson decks (11 Dec 2026).
Photos are placeholders (__KEY__) that build_t10.py fills from build/photos.json (REPL in lesson_L*.py).
Lab slides carry a Coming soon card until the teacher's simulation is embedded (sims/embed_t10.py)."""
import html, json, os
H = os.path.dirname(os.path.abspath(__file__))
LABS = json.load(open(os.path.join(H, 'sims', 'labs.json'), encoding='utf-8'))
try: PHC = {k: v['credit'] for k, v in json.load(open(os.path.join(H, 'build', 'photos.json'))).items()}
except Exception: PHC = {}
def cr(k): return PHC.get(k, 'Photo credit to follow')
NB = '&#160;'

def meta(art, pill, src): return '<div class="bridge"></div><div class="slide-meta"><span class="kind-pill"><img data-art="mode-%s" alt="">%s</span><span class="source-ref">%s</span></div>' % (art, pill, src)
def sec(id_, kind, mode, inner, cls='slide', extra=''):
    return '<section %sclass="%s" id="%s" data-kind="%s" data-module="%s" data-persona-mode="%s" hidden="">%s</section>\n' % (extra, cls, id_, kind, MOD, mode, inner)
def staged(id_, root, h1, src, kind='concept', mode='learn', pill='LEARN', art='learn', extra=''):
    return sec(id_, kind, mode, meta(art, pill, src) + '<h1>%s</h1><div class="rl-lab stg" id="%s"><div class="rl-fig"><p class="rl-cue"><b>LOOK AT</b><span></span></p><div class="rl-svgwrap"></div></div><div class="rl-card"></div></div>' % (h1, root), extra=extra)
SIMT = json.load(open(os.path.join(H, 'sims', 'tasks.json'), encoding='utf-8')) if os.path.exists(os.path.join(H, 'sims', 'tasks.json')) else []
SHOTALT = {'charge': 'The Charge Lab opening screen: hair, a balloon, two rods and two cloths on a bench, with two empty threads below',
           'flow': 'The Charge Lab opening screen: a cell, an open switch and a lamp in a circuit, with places for two ammeters',
           'emf': 'The Circuit Bench opening screen: a shelf of AA, C, D and 9 V cells, a voltmeter and a circuit with an empty cell holder',
           'workshop': 'The Wire Workshop opening screen: the welcome card with photos of a toaster element, heated gloves and a kettle element, and the button to take the first order',
           'wire': 'The Circuit Bench opening screen: three nichrome wires A, B and C on a metre rule, with a power supply, an ammeter and a voltmeter'}
def ready(L): return os.path.exists(os.path.join(H, 'sims', L['sim'] + '.html')) and any(t['slide'] for t in SIMT if t['id'] in L['tasks'])
def shot(key):
    import base64, io
    from PIL import Image
    im = Image.open(os.path.join(H, 'sims', 'shot-%s.png' % key)).convert('RGB'); im.thumbnail((960, 960))
    b = io.BytesIO(); im.save(b, 'WEBP', quality=72); return base64.b64encode(b.getvalue()).decode()
def lab(id_, h1, src):
    L = LABS[id_]; n = len(L['tasks'])
    dots = ''.join('<li data-q="%s">%d</li>' % (t, i + 1) for i, t in enumerate(L['tasks']))
    thing = 'game' if L['game'] else 'lab'
    if ready(L):   # the teacher's simulation is in: the Heat lab card with the simulation's real opening screen (11 Dec 2026)
        by = {t['id']: t for t in SIMT}
        ans = ''.join('<li><b>%s</b> %s</li>' % (html.escape(by[i]['question']), html.escape(str(by[i]['model'] or by[i]['correct']))) for i in L['tasks'])
        host = ('<div class="h10-simhost" data-sim="%s">'
                '<button type="button" class="h10-simshot" data-sim-open="%s" aria-label="Open %s"><img src="data:image/webp;base64,%s" alt="%s"><span>Tap to open</span></button>'
                '<div class="h10-simcard"><p class="h10-simkick">%s</p><p class="h10-simname">%s</p><p>%s</p>'
                '<button type="button" class="h10-simgo" data-sim-open="%s">Open %s</button>'
                '<p>The questions are at the side of the %s.</p><p class="h10-simprog">Answered: <b data-sim-count>0</b> of %d</p><ol class="h10-simq">%s</ol>'
                '<details class="h10-simans"><summary>Answers</summary><ol>%s</ol></details></div></div>'
                % (L['key'], L['key'], html.escape(L['name']), shot(L['key']), html.escape(SHOTALT[L['key']]),
                   'Play the game' if L['game'] else 'Open the lab', html.escape(L['name']), html.escape(L['what']), L['key'], html.escape(L['name']),
                   thing, n, dots, ans))
    else:
        host = ('<div class="h10-simhost h10-soon" data-sim="%s">'
                '<figure class="h10-simshot h10-simpic"><img data-labph="%s" alt="%s"><figcaption data-labcr="%s"></figcaption></figure>'
                '<div class="h10-simcard"><p class="h10-simkick">%s</p><p class="h10-simname">%s</p><p>%s</p>'
                '<p class="h10-simgo h10-soonpill" role="status">Coming soon</p>'
                '<p>The questions will be at the side of the %s.</p><ol class="h10-simq" aria-label="%d questions">%s</ol></div></div>'
                % (L['key'], L['photo'], html.escape(L['alt']), L['photo'], 'Play the game' if L['game'] else 'Open the lab', html.escape(L['name']),
                   html.escape(L['what']), thing, n, dots))
    return sec(id_, 'investigation', 'investigate', meta('investigate', 'LAB', src) + '<h1>%s</h1>' % h1 + host)
def exit_(id_, h1, src, quiz):
    return sec(id_, 'assessment', 'test', meta('test', 'TEST', src) + '<h1>%s</h1><div class="quiz paper" data-quiz="%s"><p class="l-inst">Your answers are marked after question %d.</p><div class="quiz-items"></div><div class="actions"><button class="primary quiz-submit">Mark my answers</button><button class="quiz-retry">Revise answers</button></div><p class="quiz-status" aria-live="polite"></p></div>' % (h1, ','.join(quiz), len(quiz)))
def cover(kick, l1, l2, first, alt, credit):
    return ('<section class="slide" id="welcome" data-kind="cover" data-module="%s" data-persona-mode="investigate"><div class="bridge"></div><div class="slide-meta"><span class="kind-pill"><img data-art="mode-investigate" alt="">INVESTIGATE</span><span class="source-ref">K223 Topic 10</span></div>'
            '<div class="rd-hero"><div class="rd-hero-copy"><div class="rd-hero-kicker">%s</div><h1><span class="p5-cut">%s</span><span class="p5-cut">%s</span></h1><div class="rd-hero-actions actions"><button class="primary" data-go="%s">Start the lesson →</button></div></div>'
            '<figure class="rd-wave-art"><img data-art="cover" alt="%s"><figcaption class="rd-art-note"><span>%s</span></figcaption></figure></div>'
            '<details class="identity"><summary>Name, class and saving</summary><div class="rec-profile"><label>Full name<input id="student-name" autocomplete="name"></label><label>Class<input id="student-class"></label><button id="save-profile" class="primary">Save identity</button></div><p class="save-status"></p></details></section>\n'
            % (MOD, kick, l1, l2, first, alt, credit))
def story(h1, pics, credit, beats):
    p = ''.join('<figure class="l-pic%s" data-pic="%s"><img src="__%s__" alt="%s"></figure>' % (' on' if i == 0 else '', k, k.upper(), html.escape(a)) for i, (k, a) in enumerate(pics))
    b = ''
    for i, bt in enumerate(beats):
        nxt = (' data-next="%s"' % bt['next']) if bt.get('next') else ''
        inner = '<span class="l-kicker">%s</span><p class="l-big">%s</p>' % (bt['kick'], bt['big'])
        if bt.get('sub'): inner += '<p class="l-sub">%s</p>' % bt['sub']
        if bt.get('talk'): inner += '<p class="l-talk"><b>TALK</b><span>%s</span></p>' % bt['talk']
        if i == len(beats) - 1: inner += '<button class="primary p5-enter" data-go="sx-contents">See the contents →</button>'
        b += '<div class="l-beat" data-beat="%d"%s data-pic="%s"%s>%s</div>' % (i, nxt, bt['pic'], '' if i == 0 else ' hidden', inner)
    return sec('mode-investigate', 'section', 'investigate', meta('investigate', 'STORY', 'Lesson hook') + '<h1>%s</h1><div class="l-story-stage"><div class="l-story-pics" title="Tap for the next part">%s<p class="l-credit">%s</p></div><div class="l-story-lines">%s</div><div class="l-story-dots" aria-hidden="true"></div></div>' % (h1, p, credit, b), cls='slide l-story')

# ------------------------------------------------------------------ Lesson 1: 10.1 Electric charge, 10.2 Conventional current and electron flow
MOD = 'Topic 10 · Lesson 1'
S = cover('Topic 10', 'Electric Charge and', 'Current of Electricity', 'c1-starter', 'The Apollo 12 Saturn V rocket lifting off from its launch pad', 'Photo from NASA, public domain')
S += staged('c1-starter', 'st-start1', "Let's see what you already know :D", 'From Lower Secondary Science', 'practice', 'solve', 'SOLVE', 'solve',
            extra='data-takeaway="Copper is a good electrical conductor. Rubbing transfers electrons from one object to another." ')
S += story('How did a rocket survive two lightning strikes?',
           [('launch', 'The Apollo 12 Saturn V rocket lifting off from its launch pad in a burst of flame'),
            ('clouds', 'The Apollo 12 rocket climbing into low grey clouds above the water near the launch pad'),
            ('storm', 'Lightning in the night sky near a Saturn V rocket standing on its launch pad')],
           'Photos from NASA, public domain. The lightning photo was taken before the launch of Apollo 15 in 1971.',
           [{'kick': 'Kennedy Space Center, Florida, 14 November 1969', 'pic': 'launch', 'next': 'What happened next?',
             'big': 'In heavy rain, the Saturn V rocket of Apollo 12 lifts off at 11:22%sam, carrying three astronauts to the Moon.' % NB,
             'sub': 'Low grey rain clouds hang over the launch pad.'},
            {'kick': '36.5 seconds after lift-off', 'pic': 'clouds', 'next': 'What did the crew see?',
             'big': 'Lightning strikes the rocket about 2%skm above the ground. A second bolt strikes 52%sseconds after lift-off.' % (NB, NB),
             'sub': 'The rocket and its long trail of hot exhaust gas give the lightning a path from the clouds down to the ground.'},
            {'kick': 'Inside the spacecraft', 'pic': 'storm', 'next': 'Your turn',
             'big': 'Warning lights flash across the control panel. The fuel cells that power the spacecraft go offline.',
             'sub': 'In Mission Control in Houston, the screens show readings that make no sense.'},
            {'kick': 'Your turn', 'pic': 'storm', 'next': 'How was the mission saved?',
             'big': 'The lightning carried a huge amount of charge from the clouds. What happened to the charge at the rocket?',
             'talk': 'Tell your partner. Did the charge stay in the clouds, or did it move?'},
            {'kick': 'Mission Control, Houston', 'pic': 'launch', 'next': 'See today’s question',
             'big': 'Flight controller John Aaron, 26, had seen these strange readings once before, in a training test.',
             'sub': 'He told the crew: “Try SCE to Aux.” Astronaut Alan Bean flipped the switch, the readings came back, and Apollo 12 flew on to land on the Moon.'},
            {'kick': 'Today’s question', 'pic': 'clouds',
             'big': 'State what flowed through the metal body of the rocket when the lightning struck it.',
             'talk': 'Tell your partner. What is an electric current?'}])
S += staged('c1-charge', 'st-charge', 'What are the two types of electric charge?', 'K223 Topic 10 | outcome (a)')
S += lab('c1-charge-lab', 'How do charged objects act on each other?', 'K223 Topic 10 | outcomes (a) and (b)')
S += staged('c1-force', 'st-force', 'Do the charges attract or repel?', 'K223 Topic 10 | outcome (b)', 'practice', 'solve', 'SOLVE', 'solve')
S += staged('c1-current', 'st-current', 'What is an electric current?', 'K223 Topic 10 | outcome (c)')
S += lab('c1-flow-lab', 'How does charge flow round a circuit?', 'K223 Topic 10 | outcomes (c), (d) and (e)')
S += staged('c1-dir', 'st-dir', 'Which way does the current flow?', 'K223 Topic 10 | outcome (d)')
S += staged('c1-calc1', 'st-calc1', 'How much charge flows into a phone?', 'K223 Topic 10 | outcome (e)', 'practice', 'solve', 'SOLVE', 'solve')
S += staged('c1-calc2', 'st-calc2', 'How large is the current?', 'K223 Topic 10 | outcome (e)', 'practice', 'solve', 'SOLVE', 'solve')
S += exit_('c1-exit', "Can you answer today's question now?", 'K223 Topic 10 | outcomes (a) to (e)', ['c1-x1', 'c1-x2', 'c1-x3', 'c1-x4', 'c1-x5'])
open(os.path.join(H, 'L1', 'slides.html'), 'w', encoding='utf-8').write(S)

# ------------------------------------------------------------------ Lesson 2: 10.3 E.m.f. and p.d., 10.4 Resistance
MOD = 'Topic 10 · Lesson 2'
S = cover('Topic 10', 'Electric Charge and', 'Current of Electricity', 'c2-starter', 'A voltaic pile of metal discs in a museum case', 'VOLTACREDIT')
S += staged('c2-starter', 'st-start2', "Let's see what you remember :D", 'From Lesson 1', 'practice', 'solve', 'SOLVE', 'solve',
            extra='data-takeaway="Q = It. A battery does not store charge. The battery does work to drive the charges around the circuit." ')
S += story('Did a frog leg make electricity?',
           [('galvani', 'An old engraving of Galvani’s laboratory, with frog legs hanging from metal hooks and wires'),
            ('pile', 'A voltaic pile: a tall stack of metal discs held between glass rods'),
            ('cells', 'Modern AA cells, each labelled 1.5 V')],
           'GALVCREDIT',
           [{'kick': 'Bologna, Italy, the 1780s', 'pic': 'galvani', 'next': 'Who disagreed?',
             'big': 'Doctor Luigi Galvani touches a frog leg on a brass hook with a probe of another metal. The leg kicks.',
             'sub': 'Galvani believes the frog’s body makes its own electricity. He calls it “animal electricity”.'},
            {'kick': 'Pavia, Italy', 'pic': 'galvani', 'next': 'What did Volta build?',
             'big': 'Alessandro Volta, a physics professor at the University of Pavia, thinks the two different metals are the source.',
             'sub': 'Volta thinks the frog leg only detects the electricity. The two scientists disagree about this for years.'},
            {'kick': 'The voltaic pile', 'pic': 'pile', 'next': 'Your turn',
             'big': 'Volta stacks discs of zinc and copper, with cloth soaked in salt water between each pair.',
             'sub': 'When a wire joins the top of the stack to the bottom, charge keeps flowing round the wire. This voltaic pile is the first battery, and there is no frog in it.'},
            {'kick': 'Your turn', 'pic': 'pile', 'next': 'What happened next?',
             'big': 'The pile kept charge flowing round the wire for a long time. Did the pile store all that charge?',
             'talk': 'Tell your partner. Where were the charges before the wire was joined?'},
            {'kick': 'Como, Italy, 20 March 1800', 'pic': 'cells', 'next': 'See today’s question',
             'big': 'Volta describes his pile in a letter to Sir Joseph Banks, President of the Royal Society in London.',
             'sub': 'Today the unit of e.m.f. and p.d., the volt, is named after him. Every cell has its number of volts printed on it.'},
            {'kick': 'Today’s question', 'pic': 'cells',
             'big': 'State what Volta’s pile did to the charges in the wire.',
             'talk': 'Tell your partner. What does the 1.5%sV printed on a cell tell us?' % NB}])
S += staged('c2-emf', 'st-emf', 'What does the e.m.f. of a cell tell us?', 'K223 Topic 10 | outcomes (f) and (g)')
S += lab('c2-emf-lab', 'What does a voltmeter tell us about a cell and a lamp?', 'K223 Topic 10 | outcomes (f) and (g)')
S += staged('c2-res', 'st-res', 'What is resistance?', 'K223 Topic 10 | outcome (h)')
S += staged('c2-calc1', 'st-calc3', 'What is the resistance of the lamp?', 'K223 Topic 10 | outcome (i)', 'practice', 'solve', 'SOLVE', 'solve')
S += staged('c2-calc2', 'st-calc4', 'How large is the current in the kettle?', 'K223 Topic 10 | outcome (i)', 'practice', 'solve', 'SOLVE', 'solve')
S += lab('c2-wire-lab', 'How do the length and thickness of a wire change its resistance?', 'K223 Topic 10 | outcome (j)')
S += staged('c2-wire', 'st-wire', 'How much does the resistance change?', 'K223 Topic 10 | outcome (j)', 'practice', 'solve', 'SOLVE', 'solve')
S += lab('c2-workshop', 'Can you build the wire each job needs?', 'K223 Topic 10 | outcomes (e), (i) and (j)')
S += exit_('c2-exit', "Can you answer today's question now?", 'K223 Topic 10 | outcomes (f) to (j)', ['c2-x1', 'c2-x2', 'c2-x3', 'c2-x4', 'c2-x5'])
S = S.replace('VOLTACREDIT', cr('voltapile')).replace('GALVCREDIT', 'Engraving: Library of Congress, public domain. Volta’s pile: %s. Cells: %s' % (cr('voltapile').replace('Photo by ', 'photo by '), cr('batteries').replace('Photo by ', 'photo by ')))
open(os.path.join(H, 'L2', 'slides.html'), 'w', encoding='utf-8').write(S)
print('slides written')
