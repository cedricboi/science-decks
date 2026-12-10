"""Write edits.json: the frame slides of a K223 Topic 10 lesson deck, as Studio 'made' slides. Usage: LESSON=L1 OUT=dir python3 frames_t9.py
Built the K326 way: the six first frames use the Studio's own markup, the live frames start from the reviewed Lesson 5 sample frames
and change only their words and pictures."""
import json, re, os
H = os.path.dirname(os.path.abspath(__file__))
LESSON = os.environ.get('LESSON', 'L1'); OUT = os.environ.get('OUT', os.path.join(H, LESSON))
L5 = json.load(open('/home/claude/kit/template/exemplar-energy/l5-twelve-edits.json'))['made']
PH = json.load(open(os.path.join(H, 'build', 'photos.json')))
made = {}
def meta(pill): return '<div class="slide-meta"><span class="kind-pill">%s</span><span class="source-ref"></span></div>' % pill
def sub(html, pairs, key):
    for a, b in pairs:
        assert html.count(a) >= 1, (key, a)
        html = html.replace(a, b)
    return html
def live(key, src, after, pairs, **kw):
    m = dict(L5[src]); m['html'] = sub(m['html'], pairs, key); m['after'] = after; m.update(kw); made[key] = m
def simple(key, after, frame, kind, mode, pill, html): made[key] = {'after': after, 'frame': frame, 'kind': kind, 'mode': mode, 'html': meta(pill) + html}
def keyidea(key, after, h1, pts): simple(key, after, 'key', 'concept', 'learn', 'LEARN', '<div class="sx-frame sx-f-key"><p class="sx-kick">Key idea</p><h1>%s</h1><ol class="sx-points">%s</ol></div>' % (h1, ''.join('<li>%s</li>' % p for p in pts)))
HW = 'Complete the workbook activities for this section.'
VHEAD = 'Watch, and answer the two questions!'
live('sx-vid0', 'sx-mr4video', 'welcome', [('Watch for the answers to two questions.', VHEAD)])
def video(key, after, yt, title, credit, q1, q2, close=''):
    m = json.loads(json.dumps(made['sx-vid0']))
    m['html'] = sub(m['html'], [('data-yt="7bUVjJWA6Vw"', 'data-yt="%s"' % yt), ('Why the metric system matters', title), ('5 minutes, with captions', credit),
                                ('Why did people want one system of units?', q1), ('What can go wrong when two systems are mixed?', q2),
                                ('You will answer both after the video.', close)], key)
    m['after'] = after; made[key] = m
KICK = {'10.1': 'Electric charge', '10.2': 'Conventional current and electron flow', '10.3': 'Electromotive force and potential difference', '10.4': 'Resistance'}
def part(key, after, n, num, name): simple(key, after, 'part', 'section', 'learn', 'PART', '<div class="sx-frame sx-f-part"><p class="sx-kick">%s</p><div class="sx-num" aria-hidden="true">%s</div><h1>%s</h1></div>' % (KICK[num], num, name))
def homework(key, after, h1, part=''): simple(key, after, 'key', 'practice', 'solve', 'HOMEWORK', '<div class="sx-frame sx-f-key"><p class="sx-kick">Homework</p><h1>%s</h1><ol class="sx-points"><li>%s</li>%s</ol></div>' % (h1, HW, ('<li>Try the %s questions in the Topic 10 revision guide, and check your answers there.</li>' % part) if part else ''))
def clash_vote(key, after, q, a, b, foot='Choose one. You will watch it happen next.'):
    """Students commit to what they expect, before the reveal. A This or that frame (it logs each choice to the Hub)."""
    live(key, 'sx-mr4choose', after, [('Is one strand of your hair thicker or thinner than 1 mm?', q), ('>Thicker<', '>%s<' % a), ('>Thinner<', '>%s<' % b),
        ('than 1 mm</span></span></div><div role="button"', '</span></span></div><div role="button"'), ('than 1 mm</span></span></div></div>', '</span></span></div></div>'),
        ('Choose one. You will measure a real hair next.', foot)])
L5MIS = L5['sx-mr4mistake']['html']
PAY = json.load(open(os.path.join(H, 'payoffs.json')))
def clash_payoff(key, after, title, wrong, model, photo, alt):
    photo, alt = PAY[photo]
    """Back to the clash once the concept is taught. Students explain a wrong explanation in their own words (Spot the mistake, logged to the Hub)."""
    live(key, 'sx-mr4mistake', after, [('A student read this display. What went wrong?', title), ('Width of the coin = 23 mm', wrong),
        ('The student did not write down every digit. The display reads 22.88 mm.', model), ('The display of the digital calipers reads 22.88 mm.', alt),
        ('Photo by Strahlehans, CC BY-SA 3.0, via Wikimedia Commons', PH[photo]['credit']), (re.search(r'<img src="(data:image/webp;base64,[^"]+)"', L5MIS).group(1), PH[photo]['src'])])
def sure(key, after, a, b):
    live(key, 'sx-mr4sure', after, [('I can say what the precision of an instrument means.', a), ('I can choose the right instrument for an object.', b)])
def ending(key, after, photo, alt, kick, h1):
    g = PH[photo]
    simple(key, after, 'title', 'hook', 'investigate', 'HOOK',
           '<div class="sx-frame sx-f-title"><figure class="sx-bg sx-pic"><img src="%s" alt="%s"></figure><div class="sx-col"><p class="sx-kick">%s</p><h1>%s</h1></div><p class="sx-credit">%s</p></div>' % (g['src'], alt, kick, h1, g['credit']))

if LESSON == 'L1':
    # ---- Part 10.1: Electric charge
    part('sx-c1-p1', 'mode-investigate', 1, '10.1', 'What are electric charges, and how do they act on each other?')
    clash_vote('sx-c1-vote1', 'sx-c1-p1', 'Two balloons are each rubbed on hair, then hung side by side. What do the two balloons do?',
               'They pull together', 'They push apart')
    video('sx-c1-vid1', 'sx-c1-vote1', 'wbSDXFWH3aI', 'Two balloons with the same charge', 'Dr Rajeev Tyagi, under 1 minute',
          'When both balloons were charged in the same way, what happened to the distance between the two balloons?',
          'If we now bring the hair close to one charged balloon, will the hair and the balloon attract or repel?')
    keyidea('sx-c1-key1', 'c1-charge-lab', 'Like charges <b class="sx-new">repel</b>. Unlike charges attract.',
            ['There are two types of electric charge, positive charge and negative charge. Charge is measured in coulombs (C).',
             'Two negatively charged balloons repel each other. A negatively charged balloon and positively charged hair attract each other.'])
    clash_payoff('sx-c1-pay1', 'sx-c1-key1', 'Why did the two balloons push apart?', 'Two balloons with like charges attract each other.',
                 'Two balloons with like charges repel each other.', 'PAY1', 'PAY1ALT')
    homework('sx-c1-hw1', 'c1-comic-phone', 'Electric charge', '10.1')
    # ---- Part 10.2: Conventional current and electron flow
    part('sx-c1-p2', 'sx-c1-hw1', 2, '10.2', 'What is an electric current, and which way does it flow?')
    clash_vote('sx-c1-vote2', 'sx-c1-p2', 'Ammeter A is in the wire before a lamp. Ammeter B is in the wire after the lamp. What does B read?',
               'Less than A', 'The same as A')
    video('sx-c1-vid2', 'sx-c1-vote2', 'tS1XvHsMhSA', 'Measuring the current in a circuit with one lamp', 'Melanie Moore, under 1 minute',
          'When the ammeter was connected on each side of the lamp, what did the ammeter show?',
          'If the lamp is replaced by a motor, will the current flowing out of the motor be smaller than the current flowing in?')
    keyidea('sx-c1-key2', 'c1-flow-lab', 'Electric <b class="sx-new">current</b> is the rate of flow of charge.',
            ['Current is measured in amperes (A). charge = current × time, or Q = It.',
             'The current is not used up by the lamp. The current flowing into the lamp is equal to the current flowing out of the lamp.'])
    clash_payoff('sx-c1-pay2', 'sx-c1-key2', 'Why did both ammeters show the same reading?', 'The lamp uses up some of the current.',
                 'The lamp does not use up the current. The same current flows in and out.', 'PAY2', 'PAY2ALT')
    homework('sx-c1-hw2', 'c1-comic-arrow', 'Current, charge and the direction of flow', '10.2')
    sure('sx-c1-sure', 'c1-exit', 'I can state what happens when like charges and unlike charges are brought together.', 'I can calculate the charge that flows using Q\u00a0=\u00a0It.')
    ending('sx-c1-end', 'sx-c1-sure', 'apollolaunch', 'The Apollo 12 Saturn V rocket lifting off from its launch pad', 'Remember Apollo 12?',
           'The lightning sent a current through the rocket.')
elif LESSON == 'L2':
    # ---- Part 10.3: Electromotive force and potential difference
    part('sx-c2-p1', 'mode-investigate', 1, '10.3', 'What do the e.m.f. of a cell and the p.d. across a lamp tell us?')
    clash_vote('sx-c2-vote1', 'sx-c2-p1', 'A voltmeter is placed across a small AA cell, then a large D cell. Which gives the larger reading?',
               'The large D cell', 'Both give the same reading')
    video('sx-c2-vid1', 'sx-c2-vote1', 'Z1WlK0d3LHs', 'Cells of different sizes compared', 'RODALCO2007, about 2 minutes',
          'What reading did the meter show for the small cell and for the large cell?',
          'If we now measure a tiny AAA cell, will its reading be smaller than 1.5 V?')
    keyidea('sx-c2-key1', 'c2-emf-lab', 'The <b class="sx-new">e.m.f.</b> of a source is the work done by the source in driving a unit charge around a complete circuit.',
            ['The p.d. across a component is the work done per unit charge in driving charge through the component.',
             'E.m.f. and p.d. are both measured in volts (V). A small cell and a large cell of the same type have the same e.m.f.'])
    clash_payoff('sx-c2-pay1', 'sx-c2-key1', 'Why did both cells give the same reading?', 'A bigger cell has a bigger e.m.f.',
                 'A bigger cell does not have a bigger e.m.f. Both cells have an e.m.f. of 1.5 V.', 'PAY3', 'PAY3ALT')
    homework('sx-c2-hw1', 'c2-comic-volts', 'Electromotive force and potential difference', '10.3')
    # ---- Part 10.4: Resistance
    part('sx-c2-p2', 'sx-c2-hw1', 2, '10.4', 'What is resistance, and what changes the resistance of a wire?')
    clash_vote('sx-c2-vote2', 'sx-c2-p2', 'A longer length of pencil lead is put in a lamp circuit. What happens to the brightness of the lamp?',
               'It stays as bright', 'It becomes dimmer')
    video('sx-c2-vid2', 'sx-c2-vote2', 'Y8yga-UzFBY', 'Pencil resistor', 'Khan Academy Labs, about 1 minute',
          'When the length of pencil lead in the circuit was changed, what happened to the brightness of the light?',
          'If we now use a thicker pencil lead of the same length, will the light be brighter or dimmer?')
    keyidea('sx-c2-key2', 'c2-wire-lab', 'The resistance of a wire is directly <b class="sx-new">proportional</b> to its length and inversely proportional to its cross-sectional area.',
            ['The longer the wire, the larger its resistance. Doubling the length doubles the resistance.',
             'The thicker the wire, the smaller its resistance. Doubling the cross-sectional area halves the resistance.'])
    clash_payoff('sx-c2-pay2', 'sx-c2-key2', 'Why did the lamp become dimmer?', 'The length of the pencil lead does not change its resistance.',
                 'The longer the pencil lead, the larger its resistance, so the lamp is dimmer.', 'PAY4', 'PAY4ALT')
    homework('sx-c2-hw2', 'c2-comic-thin', 'Resistance', '10.4')
    sure('sx-c2-sure', 'c2-exit', 'I can state what the e.m.f. of a source and the p.d. across a component mean.', 'I can calculate a resistance using R\u00a0=\u00a0V\u00a0÷\u00a0I.')
    ending('sx-c2-end', 'sx-c2-sure', 'voltapile', 'A voltaic pile of metal discs in a museum case', 'Remember Volta?',
           'His pile did work to drive the charges.')
made.pop('sx-vid0')

_order, _seen = [], set()
def _place(k):
    if k in _seen: return
    a = made[k]['after']
    if a in made: _place(a)
    _seen.add(k); _order.append(k)
for _k in list(made): _place(_k)
made = {k: made[k] for k in _order}
json.dump({'made': made}, open(os.path.join(OUT, 'edits.json'), 'w'), ensure_ascii=False)
print('frames:', list(made))
