"""Write edits.json: the frame slides of a K223 Topic 11 lesson deck, as Studio 'made' slides. Usage: LESSON=L1 OUT=dir python3 frames_t11.py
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
KICK = {'11.1': 'Circuit diagrams', '11.2': 'Series circuits', '11.3': 'Parallel circuits', '11.4': 'Effective resistance'}
def part(key, after, n, num, name): simple(key, after, 'part', 'section', 'learn', 'PART', '<div class="sx-frame sx-f-part"><p class="sx-kick">%s</p><div class="sx-num" aria-hidden="true">%s</div><h1>%s</h1></div>' % (KICK[num], num, name))
def homework(key, after, h1, part=''): simple(key, after, 'key', 'practice', 'solve', 'HOMEWORK', '<div class="sx-frame sx-f-key"><p class="sx-kick">Homework</p><h1>%s</h1><ol class="sx-points"><li>%s</li>%s</ol></div>' % (h1, HW, ('<li>Try the %s questions in the Topic 11 revision guide, and check your answers there.</li>' % part) if part else ''))
def clash_vote(key, after, q, a, b, foot='Choose one.'):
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
    # ---- Part 11.1: Circuit diagrams
    part('sx-c1-p1', 'mode-investigate', 1, '11.1', 'How do we draw a circuit so that anyone can build it?')
    video('sx-c1-vid1', 'sx-c1-p1', 'wfsvM1Obfu8', 'Circuit symbols, and how to connect the meters', 'Cognito, about 4 minutes',
          'When the video showed an ammeter measuring the current in a component, how was the ammeter connected to the component?',
          'If we now want to measure the p.d. across the same component, how should the voltmeter be connected?')
    keyidea('sx-c1-key1', 'c1-draw-lab', 'A circuit diagram uses <b class="sx-new">symbols</b> to show how the components in a circuit are connected.',
            ['Charge flows only when there is a complete circuit. When the switch is open, the circuit is broken and no current flows.',
             'An ammeter is connected in series with the lamp to measure the current in the lamp. A voltmeter is connected in parallel with the lamp to measure the p.d. across the lamp.'])
    homework('sx-c1-hw1', 'c1-comic-wire', 'Circuit diagrams', '11.1')
    # ---- Part 11.2: Series circuits
    part('sx-c1-p2', 'sx-c1-hw1', 2, '11.2', 'What happens to the current and the p.d. in a series circuit?')
    clash_vote('sx-c1-vote1', 'sx-c1-p2', 'A lamp is lit by a cell. A second identical lamp is connected in series with it. What happens to the brightness of the first lamp?',
               'It stays as bright', 'It becomes dimmer')
    video('sx-c1-vid2', 'sx-c1-vote1', 'CT_sUpbGdVs', 'Bulbs connected in series', 'Next Generation Science, about 2 minutes',
          'When a second bulb was connected in series, what happened to the brightness of the bulbs?',
          'If we now connect a third identical bulb in series, will the bulbs be brighter or dimmer?')
    keyidea('sx-c1-key2', 'c1-series-lab', 'In a series circuit, the <b class="sx-new">current</b> at every point is the same.',
            ['The sum of the p.d.s across the components is equal to the p.d. across the whole circuit. V\u00a0=\u00a0V\u2081\u00a0+\u00a0V\u2082.',
             'The effective resistance of resistors in series is the sum of their resistances. R\u00a0=\u00a0R\u2081\u00a0+\u00a0R\u2082. Adding a lamp in series increases the effective resistance, so the current decreases.'])
    clash_payoff('sx-c1-pay1', 'sx-c1-key2', 'Why did both lamps become dimmer?', 'Adding a lamp in series does not change the current.',
                 'Adding a lamp in series increases the effective resistance, so the current decreases.', 'PAY1', 'PAY1ALT')
    homework('sx-c1-hw2', 'c1-comic-lights', 'Series circuits', '11.2')
    sure('sx-c1-sure', 'c1-exit', 'I can draw a circuit diagram and connect an ammeter and a voltmeter correctly.', 'I can calculate the current and the p.d.s in a series circuit.')
    ending('sx-c1-end', 'sx-c1-sure', 'xmastree', 'Trees wrapped in strings of coloured electric lamps at night', 'Remember the Christmas lights?',
           'One broken lamp broke the only path for the current.')
elif LESSON == 'L2':
    # ---- Part 11.3: Parallel circuits
    part('sx-c2-p1', 'mode-investigate', 1, '11.3', 'What happens to the current and the p.d. in a parallel circuit?')
    clash_vote('sx-c2-vote1', 'sx-c2-p1', 'A lamp is lit by a cell. A second identical lamp is connected in parallel with it. What happens to the brightness of the first lamp?',
               'It becomes dimmer', 'It stays as bright')
    video('sx-c2-vid1', 'sx-c2-vote1', 'SqtEbjDHlLs', 'Bulbs connected in parallel', 'Next Generation Science, about 1 minute',
          'When a second bulb was connected in parallel, what happened to the brightness of the first bulb?',
          'If we now unscrew one of the bulbs, will the other bulb stay lit?')
    keyidea('sx-c2-key1', 'c2-par-lab', 'The p.d. across the separate branches of a parallel circuit is the <b class="sx-new">same</b>.',
            ['The sum of the currents in the separate branches is equal to the current from the source. I\u00a0=\u00a0I\u2081\u00a0+\u00a0I\u2082.',
             'Each lamp in parallel has the same p.d. as the cell, so adding a lamp in parallel does not make the first lamp dimmer.'])
    clash_payoff('sx-c2-pay1', 'sx-c2-key1', 'Why did the first lamp stay as bright?', 'Lamps in parallel share the p.d. of the cell.',
                 'Each lamp in parallel has the same p.d. as the cell, so each lamp stays as bright.', 'PAY2', 'PAY2ALT')
    homework('sx-c2-hw1', 'c2-comic-phone', 'Parallel circuits', '11.3')
    # ---- Part 11.4: Effective resistance and whole-circuit calculations
    part('sx-c2-p2', 'sx-c2-hw1', 2, '11.4', 'How do we find the effective resistance and the current in a whole circuit?')
    clash_vote('sx-c2-vote2', 'sx-c2-p2', 'A meter measures the resistance of a 10 Ω resistor. A second 10 Ω resistor is connected in parallel with it. What happens to the reading?',
               'It increases', 'It decreases')
    video('sx-c2-vid2', 'sx-c2-vote2', 'f0qVc1NKMVY', 'Measuring resistors in parallel', 'electronzap, about 1 minute',
          'When the resistors were measured together in parallel, how did the reading compare with the resistance of each resistor?',
          'If we now connect one more resistor in parallel, will the reading be larger or smaller?')
    keyidea('sx-c2-key2', 'c2-whole-lab', 'The effective resistance of resistors in parallel is <b class="sx-new">smaller</b> than the smallest resistance.',
            ['For two resistors in parallel, 1/R\u00a0=\u00a01/R\u2081\u00a0+\u00a01/R\u2082.',
             'Adding a resistor in parallel decreases the effective resistance, so the current from the source increases.'])
    clash_payoff('sx-c2-pay2', 'sx-c2-key2', 'Why did the reading go down?', 'Adding a resistor in parallel increases the resistance.',
                 'Adding a resistor in parallel decreases the effective resistance.', 'PAY3', 'PAY3ALT')
    homework('sx-c2-hw2', 'c2-comic-sun', 'Effective resistance and whole-circuit calculations', '11.4')
    sure('sx-c2-sure', 'c2-exit', 'I can state the rules for the current and the p.d. in a parallel circuit.', 'I can calculate the effective resistance of resistors in parallel.')
    ending('sx-c2-end', 'sx-c2-sure', 'pearlstreet', 'An 1882 engraving of workers laying Edison’s electric lines under a New York street', 'Remember Pearl Street?',
           'Every lamp had its own path for the current.')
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
