"""Write edits.json: the frame slides of a K326 Chapter 2 lesson deck, as Studio 'made' slides. Usage: LESSON=L1 OUT=dir python3 frames_k2.py
Made from the K223 Topic 9 frames: the first frames use the Studio's own markup, the live frames start from the reviewed Lesson 5 sample
frames and change only their words and pictures. Each lesson's own frames are in L*/frames.py, run here with these helpers."""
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
VHEAD = 'Watch, and answer the two questions!'
live('sx-vid0', 'sx-mr4video', 'welcome', [('Watch for the answers to two questions.', VHEAD)])
def video(key, after, yt, title, credit, q1, q2, close=''):
    m = json.loads(json.dumps(made['sx-vid0']))
    m['html'] = sub(m['html'], [('data-yt="7bUVjJWA6Vw"', 'data-yt="%s"' % yt), ('Why the metric system matters', title), ('5 minutes, with captions', credit),
                                ('Why did people want one system of units?', q1), ('What can go wrong when two systems are mixed?', q2),
                                ('You will answer both after the video.', close)], key)
    m['after'] = after; made[key] = m
def part(key, after, kick, num, name): simple(key, after, 'part', 'section', 'learn', 'PART', '<div class="sx-frame sx-f-part"><p class="sx-kick">%s</p><div class="sx-num" aria-hidden="true">%s</div><h1>%s</h1></div>' % (kick, num, name))
def hwcover(key, after, concept, acts):
    """The homework page when the workbook pages are not available (skill section 6): Homework, the concept name, and the activity line."""
    simple(key, after, 'key', 'practice', 'solve', 'HOMEWORK', '<div class="sx-frame sx-f-key"><p class="sx-kick">Homework</p><h1>%s</h1><ol class="sx-points"><li>%s</li></ol></div>' % (concept, acts))
def preview(key, after, k, h1, cap, alt):
    """The homework page (5 Dec 2026): up to three cleaned workbook pages from the range, and one line under them."""
    p = HWP[k]
    simple(key, after, 'stage', 'practice', 'solve', 'HOMEWORK', '<div class="sx-frame sx-f-stage en-hwp"><div class="sx-head"><p class="sx-kick">Homework</p><h1>%s</h1></div><div class="sx-fig"><figure class="sx-pic" data-card="0"><img src="%s" alt="%s"></figure><p class="sx-cap">%s</p></div></div>' % (h1, p['src'], alt, cap))
def realthing(key, after, kick, h1, photo, alt, cap, pill='LOOK AT'):
    """A real photo with one line (the Heat deck's 'The real thing' frame). Used for the workbook practicals done in class."""
    g = PH[photo]
    simple(key, after, 'stage', 'concept', 'investigate', pill, '<div class="sx-frame sx-f-stage h10-real"><div class="sx-head"><p class="sx-kick">%s</p><h1>%s</h1></div><div class="sx-fig"><figure class="sx-pic" data-card="0"><img src="%s" alt="%s"></figure><p class="sx-cap">%s</p><p class="sx-credit">%s</p></div></div>' % (kick, h1, g['src'], alt, cap, g['credit']))
def clash_vote(key, after, q, a, b, foot='Choose one. You will watch it happen next.'):
    """Students commit to what they expect, before the reveal. A This or that frame (it logs each choice to the Hub). No sub-lines (V8)."""
    live(key, 'sx-mr4choose', after, [('Is one strand of your hair thicker or thinner than 1 mm?', q), ('>Thicker<', '>%s<' % a), ('>Thinner<', '>%s<' % b),
        ('than 1 mm</span></span></div><div role="button"', '</span></span></div><div role="button"'), ('than 1 mm</span></span></div></div>', '</span></span></div></div>'),
        ('Choose one. You will measure a real hair next.', foot)])
L5MIS = L5['sx-mr4mistake']['html']
def clash_payoff(key, after, title, wrong, model, photo, alt):
    """Back to the clash once the concept is taught (Spot the mistake, logged to the Hub)."""
    live(key, 'sx-mr4mistake', after, [('A student read this display. What went wrong?', title), ('Width of the coin = 23 mm', wrong),
        ('The student did not write down every digit. The display reads 22.88 mm.', model), ('The display of the digital calipers reads 22.88 mm.', alt),
        ('Photo by Strahlehans, CC BY-SA 3.0, via Wikimedia Commons', PH[photo]['credit']), (re.search(r'<img src="(data:image/webp;base64,[^"]+)"', L5MIS).group(1), PH[photo]['src'])])
def sure(key, after, a, b):
    live(key, 'sx-mr4sure', after, [('I can say what the precision of an instrument means.', a), ('I can choose the right instrument for an object.', b)])
def ending(key, after, photo, alt, kick, h1, sub=''):
    g = PH[photo]
    simple(key, after, 'title', 'hook', 'investigate', 'HOOK',
           '<div class="sx-frame sx-f-title"><figure class="sx-bg sx-pic"><img src="%s" alt="%s"></figure><div class="sx-col"><p class="sx-kick">%s</p><h1>%s</h1>%s</div><p class="sx-credit">%s</p></div>' % (g['src'], alt, kick, h1, ('<p class="k2-sub">%s</p>' % sub) if sub else '', g['credit']))

exec(open(os.path.join(H, LESSON, 'frames.py'), encoding='utf-8').read())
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
