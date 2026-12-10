"""Write edits.json: the frame slides of a K223 Topic 9 lesson deck, as Studio 'made' slides. Usage: LESSON=L1 OUT=dir python3 frames_t9.py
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
KICK = {'9.1': 'Properties of electromagnetic waves', '9.2': 'Applications of electromagnetic waves', '9.3': 'Effects of electromagnetic waves on cells and tissue'}
def part(key, after, n, num, name): simple(key, after, 'part', 'section', 'learn', 'PART', '<div class="sx-frame sx-f-part"><p class="sx-kick">%s</p><div class="sx-num" aria-hidden="true">%s</div><h1>%s</h1></div>' % (KICK[num], num, name))
def homework(key, after, h1, part=''): simple(key, after, 'key', 'practice', 'solve', 'HOMEWORK', '<div class="sx-frame sx-f-key"><p class="sx-kick">Homework</p><h1>%s</h1><ol class="sx-points"><li>%s</li>%s</ol></div>' % (h1, HW, ('<li>Try the %s questions in the Topic 9 revision guide, and check your answers there.</li>' % part) if part else ''))
def clash_vote(key, after, q, a, b, foot='Choose one. You will watch it happen next.'):
    """Students commit to what they expect, before the reveal. A This or that frame (it logs each choice to the Hub)."""
    live(key, 'sx-mr4choose', after, [('Is one strand of your hair thicker or thinner than 1 mm?', q), ('>Thicker<', '>%s<' % a), ('>Thinner<', '>%s<' % b),
        ('than 1 mm</span></span></div><div role="button"', '</span></span></div><div role="button"'), ('than 1 mm</span></span></div></div>', '</span></span></div></div>'),
        ('Choose one. You will measure a real hair next.', foot)])
L5MIS = L5['sx-mr4mistake']['html']
def clash_payoff(key, after, title, wrong, model, photo, alt):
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
    # ---- Part 9.1: Properties of electromagnetic waves
    part('sx-e1-p1', 'mode-investigate', 1, '9.1', 'What are electromagnetic waves, and how are they arranged?')
    keyidea('sx-e1-key1', 'e1-race-lab', 'All electromagnetic waves are <b class="sx-new">transverse waves</b> that travel at the same speed in a vacuum.',
            ['The speed of all electromagnetic waves in a vacuum is 3.0 × 10⁸ m/s.',
             'Electromagnetic waves transfer energy and do not need a medium. Sound waves need a medium, so sound waves cannot travel through a vacuum.'])
    clash_payoff('sx-e1-pay1', 'sx-e1-key1', 'Why was the landing message late?', 'Radio waves cross space in no time.',
                 'Radio waves travel at 3.0 × 10⁸ m/s, so they took 11 minutes to cross 205 million km.',
                 'dsn', 'Six large dish antennas of NASA’s Deep Space Network in Madrid at night')
    video('sx-e1-vid1', 'sx-e1-pay1', '508ZsmsIlno', 'Electromagnetic Waves', 'FuseSchool, 3 minutes',
          'What did the video say electromagnetic waves can travel through, that sound waves cannot?',
          'If a radio wave and a gamma ray leave a star together, which arrives first, or do they arrive together?')
    homework('sx-e1-hw1', 'e1-comic-louder', 'Electromagnetic waves and their speed', '9.1')
    clash_vote('sx-e1-vote2', 'sx-e1-hw1', 'You press a TV remote in front of a phone camera. What does the screen show?',
               'No light', 'A flashing light')
    video('sx-e1-vid2', 'sx-e1-vote2', 'U6MnASsdWUg', 'See infrared light with your phone', 'AVH Astronomy, about 1 minute',
          'When the button was pressed, what did the phone screen show at the front of the remote control?',
          'If you look at the front of the same remote control with your eyes only, will you see the light?')
    keyidea('sx-e1-key2', 'e1-order-lab', 'The <b class="sx-new">electromagnetic spectrum</b> is the family of electromagnetic waves arranged in order of frequency.',
            ['In order of increasing frequency, the regions are radio waves, microwaves, infrared, visible light, ultraviolet, X-rays and gamma rays.',
             'As the frequency of an electromagnetic wave increases, its wavelength decreases. The higher the frequency, the more energy the wave carries.'])
    clash_payoff('sx-e1-pay2', 'sx-e1-key2', 'Why could the phone see the remote?', 'The remote control gives out visible light.',
                 'The remote control gives out infrared radiation, not visible light.',
                 'remote', 'A TV remote control held in a hand')
    homework('sx-e1-hw2', 'e1-comic-remote', 'The order of the electromagnetic spectrum', '9.1')
    sure('sx-e1-sure', 'e1-exit', 'I can state the speed of electromagnetic waves in a vacuum.', 'I can list the regions of the spectrum in order of frequency.')
    ending('sx-e1-end', 'sx-e1-sure', 'rover', 'The Perseverance rover on Mars, with the Ingenuity helicopter behind it', 'Remember Perseverance?',
           'Its messages took 11 minutes to reach us.')
elif LESSON == 'L2':
    # ---- Part 9.2: Applications of electromagnetic waves
    part('sx-e2-p1', 'mode-investigate', 1, '9.2', 'How do we use each region of the electromagnetic spectrum?')
    clash_vote('sx-e2-vote1', 'sx-e2-p1', 'Strawberries are exposed to gamma rays before they are sold. What happens to them?',
               'They are safe to eat', 'They become radioactive')
    video('sx-e2-vid1', 'sx-e2-vote1', 'ohhE0aYGz28', 'Making fruit and vegetables last longer', 'IAEA, about 1 minute',
          'What do the gamma rays do to the bacteria and insects in the food?',
          'So, are the strawberries safe to eat?')
    keyidea('sx-e2-key1', 'e2-see-lab', 'X-rays pass through soft materials, but are absorbed by dense materials such as bone and metal.',
            ['X-rays are used in medical radiology to show broken bones.',
             'Airport X-ray scanners show metal objects inside bags for the same reason.'])
    keyidea('sx-e2-key2', 'e2-uses2', 'Gamma rays <b class="sx-new">sterilise</b> food and medical equipment by killing bacteria.',
            ['Electromagnetic radiation transfers energy only. Food and equipment exposed to gamma rays do not become radioactive.',
             'Gamma rays are also used to detect and treat cancer.'])
    clash_payoff('sx-e2-pay1', 'sx-e2-key2', 'Are the strawberries safe to eat?', 'Gamma rays make strawberries radioactive.',
                 'Gamma rays kill the bacteria, but the strawberries do not become radioactive.',
                 'strawberry', 'A single red strawberry')
    video('sx-e2-vid2', 'sx-e2-pay1', 'RfOyBpCQ6Mc', 'Uses of electromagnetic waves', 'LearnersCloud, about 3 minutes',
          'Name one use of microwaves from the video.',
          'Name one use of X-rays from the video.')
    homework('sx-e2-hw1', 'e2-comic-hide', 'Uses of electromagnetic waves', '9.2')
    # ---- Part 9.3: Effects of electromagnetic waves on cells and tissue
    part('sx-e2-p2', 'sx-e2-hw1', 2, '9.3', 'How can electromagnetic waves harm living cells?')
    clash_vote('sx-e2-vote2', 'sx-e2-p2', 'A man\u2019s face is filmed with an ultraviolet camera. What does the screen show?',
               'The same clear face', 'Many dark spots')
    video('sx-e2-vid3', 'sx-e2-vote2', 'o9BqrSAHbTc', 'How the Sun sees you', 'Thomas Leveritt, about 3 minutes',
          'What did the ultraviolet camera show on the people\u2019s faces?',
          'What happened on the screen when they put on sunscreen?')
    keyidea('sx-e2-key3', 'e2-cells-lab', 'Over-exposure to electromagnetic waves harms living cells by a <b class="sx-new">heating effect</b> or an <b class="sx-new">ionising effect</b>.',
            ['Microwaves and infrared radiation heat the cells. Too much can cause burns.',
             'Ultraviolet radiation, X-rays and gamma rays carry more energy. These waves can damage or kill cells and may cause cancer.'])
    clash_payoff('sx-e2-pay2', 'sx-e2-key3', 'What did the camera see?', 'Sunlight does no harm to skin cells.',
                 'Ultraviolet radiation in sunlight can damage skin cells.',
                 'uvback', 'A man\u2019s back in normal light and in ultraviolet light, where the sunscreen shows up dark')
    video('sx-e2-vid4', 'e2-sort', 'sYav5Pfg0eI', 'Hazards from electromagnetic waves', 'Launchpad, about 3 minutes',
          'Which regions does the video say can cause cancer?',
          'How does the video say microwaves can harm the body?')
    homework('sx-e2-hw2', 'e2-comic-rice', 'Harmful effects of electromagnetic waves', '9.3')
    sure('sx-e2-sure', 'e2-exit', 'I can state a use of each region of the electromagnetic spectrum.', 'I can describe how over-exposure to electromagnetic waves harms cells.')
    ending('sx-e2-end', 'sx-e2-sure', 'airportir', 'A thermal imaging camera on a stand, with a screen showing a man in false colours', 'Remember Changi Airport?',
           'Infrared radiation found the fever.')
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
