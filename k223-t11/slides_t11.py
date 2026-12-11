"""Write L1/slides.html and L2/slides.html: the engine slides of the two K223 Topic 11 lesson decks (11 Dec 2026).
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
def lab(id_, h1, src):
    L = LABS[id_]; n = len(L['tasks'])
    dots = ''.join('<li data-q="%s">%d</li>' % (t, i + 1) for i, t in enumerate(L['tasks']))
    host = ('<div class="h10-simhost h10-soon" data-sim="%s">'
            '<figure class="h10-simshot h10-simpic"><img data-labph="%s" alt="%s"><figcaption data-labcr="%s"></figcaption></figure>'
            '<div class="h10-simcard"><p class="h10-simkick">%s</p><p class="h10-simname">%s</p><p>%s</p>'
            '<p class="h10-simgo h10-soonpill" role="status">Coming soon</p>'
            '<p>The questions will be at the side of the %s.</p><ol class="h10-simq" aria-label="%d questions">%s</ol></div></div>'
            % (L['key'], L['photo'], html.escape(L['alt']), L['photo'], 'Play the game' if L['game'] else 'Open the lab', html.escape(L['name']),
               html.escape(L['what']), 'game' if L['game'] else 'lab', n, dots))
    return sec(id_, 'investigation', 'investigate', meta('investigate', 'LAB', src) + '<h1>%s</h1>' % h1 + host)
def exit_(id_, h1, src, quiz):
    return sec(id_, 'assessment', 'test', meta('test', 'TEST', src) + '<h1>%s</h1><div class="quiz paper" data-quiz="%s"><p class="l-inst">Your answers are marked after question %d.</p><div class="quiz-items"></div><div class="actions"><button class="primary quiz-submit">Mark my answers</button><button class="quiz-retry">Revise answers</button></div><p class="quiz-status" aria-live="polite"></p></div>' % (h1, ','.join(quiz), len(quiz)))
def cover(kick, l1, l2, first, alt, credit):
    return ('<section class="slide" id="welcome" data-kind="cover" data-module="%s" data-persona-mode="investigate"><div class="bridge"></div><div class="slide-meta"><span class="kind-pill"><img data-art="mode-investigate" alt="">INVESTIGATE</span><span class="source-ref">K223 Topic 11</span></div>'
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

# ------------------------------------------------------------------ Lesson 1: 11.1 Circuit diagrams, 11.2 Series circuits
MOD = 'Topic 11 · Lesson 1'
S = cover('Topic 11', 'D.C.', 'Circuits', 'c1-starter', 'Trees wrapped in strings of coloured electric lamps at night', 'COVCREDIT1')
S += staged('c1-starter', 'st-start1', "Let's see what you remember :D", 'From Topic 10', 'practice', 'solve', 'SOLVE', 'solve',
            extra='data-takeaway="R = V ÷ I. Charge flows only when there is a complete circuit." ')
S += story('Why did the whole string of lamps go dark?',
           [('xmastree', 'Trees wrapped in strings of coloured electric lamps at night'),
            ('fairylights', 'A string of small fairy lights inside a glass bottle')],
           'STORYCREDIT1',
           [{'kick': 'New York, 22 December 1882', 'pic': 'xmastree', 'next': 'Who saw it?',
             'big': 'Edward H. Johnson, vice-president of the Edison Electric Light Company, hand-wires 80 electric lamps onto the Christmas tree in his home.',
             'sub': 'The lamps are red, white and blue, each about the size of a walnut. The tree stands on a box that turns it round, next to the window.'},
            {'kick': 'The Detroit Post and Tribune', 'pic': 'xmastree', 'next': 'What came next?',
             'big': 'Reporter William Croffut visits that evening and writes that one can hardly imagine anything prettier.',
             'sub': 'Before this, families lit their Christmas trees with candles, and many homes caught fire.'},
            {'kick': 'United States, 1903', 'pic': 'fairylights', 'next': 'Your turn',
             'big': 'General Electric starts to sell ready-made strings of Christmas lamps. Families no longer need an electrician to wire their tree.',
             'sub': 'In many of these strings, the lamps are joined one after another along a single wire.'},
            {'kick': 'Your turn', 'pic': 'fairylights', 'next': 'What actually happened?',
             'big': 'One lamp on the string burns out. What happens to the other lamps on the string?',
             'talk': 'Tell your partner. Does the charge still have a way round the circuit?'},
            {'kick': 'Christmas, year after year', 'pic': 'fairylights', 'next': 'See today’s question',
             'big': 'When one lamp burnt out, every lamp on the string went dark. Families had to test each lamp, one by one, to find the broken one.',
             'sub': 'Many strings of fairy lights today still have their lamps joined one after another.'},
            {'kick': 'Today’s question', 'pic': 'fairylights',
             'big': 'State why every lamp on the string went dark when one lamp burnt out.',
             'talk': 'Tell your partner. What does a lamp need before charge can flow through it?'}])
S += staged('c1-symbols', 'st-symbols', 'Which symbol stands for which component?', 'K223 Topic 11 | outcome (a)')
S += lab('c1-draw-lab', 'Can you build a circuit from its diagram?', 'K223 Topic 11 | outcome (a)')
S += staged('c1-meters', 'st-meters', 'Where do the ammeter and the voltmeter go?', 'K223 Topic 11 | outcome (a)', 'practice', 'solve', 'SOLVE', 'solve')
S += staged('c1-series', 'st-series', 'What is a series circuit?', 'K223 Topic 11 | outcomes (a) and (b)')
S += lab('c1-series-lab', 'What do the meters show in a series circuit?', 'K223 Topic 11 | outcomes (b), (c) and (f)')
S += staged('c1-seriesuse', 'st-seriesuse', 'Can you use the rules for a series circuit?', 'K223 Topic 11 | outcomes (b) and (c)', 'practice', 'solve', 'SOLVE', 'solve')
S += staged('c1-calc1', 'st-calc1', 'How large is the current in the series circuit?', 'K223 Topic 11 | outcomes (f) and (g)', 'practice', 'solve', 'SOLVE', 'solve')
S += staged('c1-calc2', 'st-calc2', 'What is the p.d. across each component?', 'K223 Topic 11 | outcomes (c) and (g)', 'practice', 'solve', 'SOLVE', 'solve')
S += exit_('c1-exit', "Can you answer today's question now?", 'K223 Topic 11 | outcomes (a), (b), (c), (f) and (g)', ['c1-x1', 'c1-x2', 'c1-x3', 'c1-x4', 'c1-x5'])
S = S.replace('COVCREDIT1', cr('xmastree')).replace('STORYCREDIT1', 'Trees: %s. Fairy lights: %s' % (cr('xmastree').replace('Photo by ', 'photo by '), cr('fairylights').replace('Photo by ', 'photo by ')))
open(os.path.join(H, 'L1', 'slides.html'), 'w', encoding='utf-8').write(S)

# ------------------------------------------------------------------ Lesson 2: 11.3 Parallel circuits, 11.4 Effective resistance and whole-circuit calculations
MOD = 'Topic 11 · Lesson 2'
S = cover('Topic 11', 'D.C.', 'Circuits', 'c2-starter', 'An 1882 engraving of workers laying Edison’s electric lines under a New York street', 'COVCREDIT2')
S += staged('c2-starter', 'st-start2', "Let's see what you remember :D", 'From Lesson 1', 'practice', 'solve', 'SOLVE', 'solve',
            extra='data-takeaway="In a series circuit, the current at every point is the same. Adding a lamp in series increases the effective resistance, so the current decreases." ')
S += story('How did one switch light up a bank?',
           [('bulb', 'An electric lamp with a glowing filament inside a glass bulb'),
            ('pearlstreet', 'An 1882 engraving of workers laying Edison’s electric lines under a New York street'),
            ('socket', 'A wall socket with three rectangular holes')],
           'STORYCREDIT2',
           [{'kick': 'New York, 4 September 1882, 3 pm', 'pic': 'bulb', 'next': 'What happened?',
             'big': 'Thomas Edison stands in the Wall Street office of the bank Drexel, Morgan and Co. and flips a switch.',
             'sub': 'Half a mile away, at Edison’s power station on Pearl Street, an engineer closes the main switch at the same moment.'},
            {'kick': 'The office lights up', 'pic': 'pearlstreet', 'next': 'What was the problem?',
             'big': '106 lamps light up in the bank’s office, and about 400 lamps light up across the district.',
             'sub': 'Six steam-driven dynamos at the station, each weighing 27 tonnes, drive the current through copper wires laid under the streets.'},
            {'kick': 'Edison’s problem', 'pic': 'pearlstreet', 'next': 'Your turn',
             'big': 'Edison wanted every customer to switch their own lamps on and off, without changing anyone else’s lamps.',
             'sub': 'Many street lamps of the time were joined in series, one after another along a single wire.'},
            {'kick': 'Your turn', 'pic': 'bulb', 'next': 'How did Edison solve it?',
             'big': 'If the bank’s lamps were joined in series, what would happen when a clerk switched one lamp off?',
             'talk': 'Tell your partner. How many paths does the current have in a series circuit?'},
            {'kick': 'Edison’s answer', 'pic': 'socket', 'next': 'See today’s question',
             'big': 'Edison’s team joined the lamps in parallel. Each lamp had its own path for the current.',
             'sub': 'Within a year, the station lit about 10%s000 lamps for 513 customers. The sockets in your home are also joined in parallel.' % NB},
            {'kick': 'Today’s question', 'pic': 'socket',
             'big': 'State why switching off one lamp in the bank’s office did not switch off the other lamps.',
             'talk': 'Tell your partner. What is different about a circuit with more than one path?'}])
S += staged('c2-par', 'st-par', 'What is a parallel circuit?', 'K223 Topic 11 | outcomes (d) and (e)')
S += lab('c2-par-lab', 'What do the meters show in a parallel circuit?', 'K223 Topic 11 | outcomes (d) and (e)')
S += staged('c2-paruse', 'st-paruse', 'Can you use the rules for a parallel circuit?', 'K223 Topic 11 | outcomes (d) and (e)', 'practice', 'solve', 'SOLVE', 'solve')
S += lab('c2-whole-lab', 'What happens to the resistance when you add a resistor in parallel?', 'K223 Topic 11 | outcomes (f) and (g)')
S += staged('c2-calc1', 'st-calc3', 'What is the effective resistance of the two resistors?', 'K223 Topic 11 | outcome (f)', 'practice', 'solve', 'SOLVE', 'solve')
S += staged('c2-calc2', 'st-calc4', 'How large is the current in each part of the circuit?', 'K223 Topic 11 | outcome (g)', 'practice', 'solve', 'SOLVE', 'solve')
S += lab('c2-vault', 'Can you open the vault with the right current?', 'K223 Topic 11 | outcomes (f) and (g)')
S += exit_('c2-exit', "Can you answer today's question now?", 'K223 Topic 11 | outcomes (d), (e), (f) and (g)', ['c2-x1', 'c2-x2', 'c2-x3', 'c2-x4', 'c2-x5'])
S = S.replace('COVCREDIT2', cr('pearlstreet')).replace('STORYCREDIT2', 'Lamp: %s. Engraving: %s. Socket: %s' % (cr('bulb').replace('Photo by ', 'photo by '), cr('pearlstreet').replace('Photo by ', 'photo by '), cr('socket').replace('Photo by ', 'photo by ')))
open(os.path.join(H, 'L2', 'slides.html'), 'w', encoding='utf-8').write(S)
print('slides written')
