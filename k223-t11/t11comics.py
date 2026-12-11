"""Comic breaks for the K326 Chapter 1 Lesson 1 deck, one in the middle of each part (26 Nov 2026).

Made the Energy way (template/exemplar-energy/encomics.py): the same cast and style as the pop-up textbook chapter,
stick figures with one feature each, inspired by xkcd and copying nothing from it. Each joke is aimed at the part's
commonest misconception, has a confident wrong plan from a student's own life, a dry correction, and the shortest line
as the punchline. Every number in a joke or a caption is checked (180 °F is 82 °C; 10² cm is 1 m; a hair is about 0.07 mm).

Two kinds of art:
  * placeholder stick figures drawn here with comics.py (used until the art from the teacher's ChatGPT comes back)
  * the ChatGPT art, from art/comic-<key>-<n>.png. The art has no text. The page letters every panel.
Writes comics.json and 'K326 Lesson 1 Comic Art Prompts.md'.
"""
import base64, html, io, json, os
import comics as K
from comics import L, C, R, fig, ground, INK, G

H = os.path.dirname(os.path.abspath(__file__))
ARTDIR = os.path.join(os.environ.get('OUT', H), 'art')
FS = 14.5
LH = 16.5
LESSON = os.environ.get('LESSON', 'L1')
MODULE = 'Topic 11 · Lesson %s' % LESSON[1:]


def lett(x, y, lines, anchor='middle', lh=LH):
    return ''.join('<text class="en-lett" x="%s" y="%.1f" text-anchor="%s">%s</text>' % (x, y + i * lh, anchor, html.escape(t)) for i, t in enumerate(lines))


def art_x(x, lines, fs=17, w=300):
    half = max(len(t) for t in lines) * fs * 0.47 / 2
    return round(min(max(x * w / 240, 8 + half), w - 8 - half))


# ------------------------------------------------------------------ props for the placeholder drawings
def balloon(x, y):
    return '<ellipse cx="%d" cy="%d" rx="11" ry="14" fill="#ffd0d0" stroke="%s" stroke-width="2"/>' % (x, y, INK) + L([(x, y + 14), (x + 2, y + 26)], 1.4)


def phone(x):
    return R(x, G - 8, 18, 8, '#fff', INK, 1.8, 2)


def board(x, w=70):
    o = R(x, G - 120, w, 52, '#fff', INK, 2.2, 3) + L([(x + 10, G - 68), (x + 6, G)], 2) + L([(x + w - 10, G - 68), (x + w - 6, G)], 2)
    o += L([(x + 12, G - 94), (x + w - 14, G - 94)], 2) + L([(x + w - 22, G - 100), (x + w - 14, G - 94), (x + w - 22, G - 88)], 2)
    return o


def cell(x, y, big=False):
    return R(x - (9 if big else 5), y - (30 if big else 18), 18 if big else 10, 30 if big else 18, '#fff', INK, 2, 3) + R(x - 3, y - (34 if big else 21), 6, 4, '#fff', INK, 1.4, 1)


def meter(x, y):
    return C(x, y, 11, '#fff', INK, 2) + L([(x - 5, y + 3), (x + 4, y - 5)], 1.6)


def lamp(x, y, lit=True):
    o = C(x, y, 11, '#fff8c8' if lit else '#fff', INK, 2) + L([(x - 7, y - 7), (x + 7, y + 7)], 1.6) + L([(x + 7, y - 7), (x - 7, y + 7)], 1.6)
    if lit:
        o += L([(x, y - 16), (x, y - 22)], 1.4) + L([(x - 14, y - 10), (x - 19, y - 14)], 1.4) + L([(x + 14, y - 10), (x + 19, y - 14)], 1.4)
    return o


def table(x, w=70):
    return L([(x, G - 40), (x + w, G - 40)], 2.4) + L([(x + 6, G - 40), (x + 6, G)], 2) + L([(x + w - 6, G - 40), (x + w - 6, G)], 2)


def string_(x0, x1, y, n=6, lit=False):
    o = L([(x0, y), (x1, y)], 1.4)
    for i in range(n):
        cx = x0 + (x1 - x0) * (i + 0.5) / n
        o += C(cx, y + 6, 4.2, '#fff8c8' if lit else '#fff', INK, 1.5)
    return o


def wire_(pts):
    return L(pts, 1.6)


def shades(x):
    return R(x - 8, G - 104, 7, 4, INK, INK, 1, 1) + R(x + 1, G - 104, 7, 4, INK, INK, 1, 1)


def dark(w=240):
    return R(1.5, 1.5, w - 3, 197, '#d9d9e0', '#d9d9e0', 0, 4)


L1 = [
 {'key': 'wire', 'id': 'c1-comic-wire', 'after': 'c1-meters', 'h1': 'Does a lamp need only one wire?', 'src': 'K223 Topic 11 | outcome (a)',
  'alt': 'Three panels. A student in a cap joins one wire from a cell to a lamp and says it is done. His friend with glasses asks if it is lit, and says it needs a complete circuit. The lamp stays dark while the student waits with folded arms and says: any minute now.',
  'science': 'A lamp lights only when there is a complete circuit. Charge must flow from one terminal of the cell, through the lamp, and back to the other terminal of the cell. With one wire from the cell to the lamp, there is no complete path, so no current flows, however long you wait.',
  'panels': [
   (lambda: ground() + table(90) + cell(104, G - 40) + lamp(150, G - 52, False) + wire_([(104, G - 61), (104, G - 70), (150, G - 70), (150, G - 63)]) + fig(56, acc='cap', arms='point') + fig(200, acc='glasses', face=-1),
    [(64, 22, ['One wire from', 'the cell to the', 'lamp. Done.'], None), (196, 70, ['Is it lit?'], None)]),
   (lambda: ground() + table(90) + cell(104, G - 40) + lamp(150, G - 52, False) + wire_([(104, G - 61), (104, G - 70), (150, G - 70), (150, G - 63)]) + fig(56, acc='cap', arms='up') + fig(200, acc='glasses', face=-1, arms='point'),
    [(64, 22, ['The charge is', 'on its way.'], None), (186, 22, ['It needs a', 'complete', 'circuit.'], None)]),
   (lambda: ground() + table(90) + cell(104, G - 40) + lamp(150, G - 52, False) + wire_([(104, G - 61), (104, G - 70), (150, G - 70), (150, G - 63)]) + fig(56, acc='cap', arms='hips') + fig(200, acc='glasses', face=-1, arms='chin'),
    [(64, 22, ['Any minute', 'now.'], None)]),
  ],
  'art': [
   (['cap', 'specs'], 'A plain room, drawn simply. In the centre, a small table with one battery cell standing on it and one unlit lamp bulb beside it. A single wire goes from the top of the cell to the lamp. The person with the cap, on the left, points proudly at the lamp. The person with glasses, on the right, stands with arms by the sides, looking at the lamp.'),
   (['cap', 'specs'], 'The same room and the same table with the cell, the single wire and the unlit lamp in the centre. The person with the cap, on the left, raises both hands, excited. The person with glasses, on the right, points at the single wire.'),
   (['cap', 'specs'], 'The same room and table. The lamp in the centre is still unlit. The person with the cap, on the left, stands with arms folded across the chest, waiting patiently. The person with glasses, on the right, has one hand on the chin.'),
  ]},
 {'key': 'lights', 'id': 'c1-comic-lights', 'after': 'c1-calc2', 'h1': 'Which lamp on the string is broken?', 'src': 'K223 Topic 11 | outcome (b)',
  'alt': 'Three panels. A student with a ponytail holds a long string of fairy lights that are all off. Her friend in a cap asks if one lamp is broken. She says the lamps are in series, so one broken lamp means no current in any of them. He asks which lamp. She holds up the first lamp of a very long string and says: checking lamp 1 of 100.',
  'science': 'The lamps in many strings of Christmas lights are connected in series, so there is only one path for the current. When one lamp burns out, the circuit is broken and every lamp goes out. Many lamps made today have a shunt, a small wire inside the lamp that carries the current past the filament when it burns out, so the other lamps stay lit.',
  'panels': [
   (lambda: ground() + string_(70, 170, G - 70) + fig(56, acc='pony', arms='hold') + fig(200, acc='cap', face=-1),
    [(64, 22, ['My fairy lights', 'are all off.'], None), (196, 70, ['Is one lamp', 'broken?'], None)]),
   (lambda: ground() + string_(70, 170, G - 70) + fig(56, acc='pony', arms='point') + fig(200, acc='cap', face=-1, arms='chin'),
    [(64, 22, ['They are in', 'series. One broken', 'lamp, no current.'], None), (196, 70, ['Which lamp?'], None)]),
   (lambda: ground() + string_(20, 228, G - 70, 14) + fig(56, acc='pony', arms='hold') + fig(200, acc='cap', face=-1, arms='hips'),
    [(64, 22, ['Checking lamp', '1 of 100.'], None)]),
  ],
  'art': [
   (['pony', 'cap'], 'A plain room, drawn simply. The person with a ponytail, on the left, holds up a short string of small unlit fairy light bulbs in both hands. The person with the cap, on the right, stands with arms by the sides, looking at the string of lights.'),
   (['pony', 'cap'], 'The same room. The person with a ponytail, on the left, points at the string of unlit fairy lights, explaining. The person with the cap, on the right, has one hand on the chin.'),
   (['pony', 'cap'], 'The same room. A very long string of small unlit fairy light bulbs now stretches across the whole width of the floor, from the left edge to the right edge. The person with a ponytail, on the left, holds up the first bulb of the string, looking at it closely. The person with the cap, on the right, has both hands on the hips.'),
  ]},
]

L2 = [
 {'key': 'phone', 'id': 'c2-comic-phone', 'after': 'c2-paruse', 'h1': 'Does switching off the lights charge a phone faster?', 'src': 'K223 Topic 11 | outcome (e)',
  'alt': 'Three panels. A student with spiky hair tells his friend to switch off every light in the flat because he is charging his phone. He thinks fewer things switched on means more volts for his phone. His friend with glasses says every socket is in parallel, so the phone gets the same 230 V. In the dark, the friend says: enjoy the dark.',
  'science': 'The lamps and sockets in a home are connected in parallel, and the p.d. across the separate branches of a parallel circuit is the same, 230 V in a Singapore home. Switching off the lamps does not change the p.d. across the phone charger, so the phone charges just as fast.',
  'panels': [
   (lambda: ground() + lamp(125, 40) + phone(110) + fig(56, acc='spiky', arms='point') + fig(196, acc='glasses', face=-1),
    [(64, 22, ['Switch off', 'every light.', 'I’m charging.'], None), (196, 78, ['Why?'], None)]),
   (lambda: ground() + lamp(125, 40) + phone(110) + fig(56, acc='spiky', arms='up') + fig(196, acc='glasses', face=-1, arms='point'),
    [(64, 22, ['Fewer things on,', 'more volts for', 'my phone.'], None), (186, 70, ['Every socket', 'is in parallel.', 'Same 230 V.'], None)]),
   (lambda: dark() + ground() + lamp(125, 40, False) + phone(110) + fig(56, acc='spiky', arms='shrug') + fig(196, acc='glasses', face=-1, arms='hips'),
    [(186, 22, ['Enjoy the', 'dark.'], None)]),
  ],
  'art': [
   (['spike', 'specs'], 'A plain living room, drawn simply, with one ceiling lamp glowing at the top centre. A mobile phone on a charging cable lies on the floor in the centre, plugged into a wall socket. The person with spiky hair, on the left, points up at the ceiling lamp. The person with glasses, on the right, stands with arms by the sides.'),
   (['spike', 'specs'], 'The same living room, the ceiling lamp still glowing and the phone still charging on the floor. The person with spiky hair, on the left, raises both hands, explaining eagerly. The person with glasses, on the right, points at the wall socket.'),
   (['spike', 'specs'], 'The same living room, now dark, with the whole picture shaded in light grey. The ceiling lamp is off. The phone still lies on the floor in the centre, plugged in. The person with spiky hair, on the left, shrugs with both hands raised. The person with glasses, on the right, has both hands on the hips.'),
  ]},
 {'key': 'sun', 'id': 'c2-comic-sun', 'after': 'c2-vault', 'h1': 'Does another resistor always dim the lamp?', 'src': 'K223 Topic 11 | outcome (f)',
  'alt': 'Three panels. A student with a bun says her desk lamp is too bright, so she will add another resistor beside the one already there. Her friend with a ponytail says that is in parallel, which lowers the resistance. The lamp blazes brighter, and the student, now wearing sunglasses, says: I will get sunglasses.',
  'science': 'Adding a resistor in parallel with another resistor decreases the effective resistance of that part of the circuit. The current increases, so a lamp in series with the two resistors becomes brighter. To make the lamp dimmer, add the resistor in series instead, which increases the effective resistance.',
  'panels': [
   (lambda: ground() + table(90) + lamp(125, G - 54) + fig(56, acc='bun', arms='point') + fig(200, acc='pony', face=-1),
    [(64, 22, ['Too bright.', 'I’ll add another', 'resistor.'], None), (196, 78, ['Where?'], None)]),
   (lambda: ground() + table(90) + lamp(125, G - 54) + fig(56, acc='bun', arms='shrug') + fig(200, acc='pony', face=-1, arms='point'),
    [(64, 22, ['Side by side', 'with the one', 'already there.'], None), (186, 70, ['In parallel?', 'That lowers the', 'resistance.'], None)]),
   (lambda: ground() + table(90) + lamp(125, G - 54) + L([(125, G - 82), (125, G - 96)], 1.6) + L([(101, G - 70), (91, G - 78)], 1.6) + L([(149, G - 70), (159, G - 78)], 1.6) + fig(56, acc='bun', arms='hips') + shades(56) + fig(200, acc='pony', face=-1, arms='hips'),
    [(64, 22, ['I’ll get', 'sunglasses.'], None)]),
  ],
  'art': [
   (['bun', 'pony'], 'A plain room, drawn simply. In the centre, a small table with one glowing desk lamp on it. The person with a bun, on the left, points at the lamp, squinting a little. The person with a ponytail, on the right, stands with arms by the sides, looking at the lamp.'),
   (['bun', 'pony'], 'The same room and the same table with the glowing lamp in the centre. The person with a bun, on the left, holds up one small resistor between finger and thumb, explaining. The person with a ponytail, on the right, points at the resistor.'),
   (['bun', 'pony'], 'The same room and table, but the lamp in the centre now shines much more brightly, with strong rays of light around it. The person with a bun, on the left, wears dark sunglasses and has both hands on the hips. The person with a ponytail, on the right, also has both hands on the hips.'),
  ]},
]

COMICS = {'L1': L1, 'L2': L2}[LESSON]
HEADS = {c['key']: [[None] * len(p[1]) for p in c['panels']] for c in COMICS}


# ------------------------------------------------------------------ art from the image AI, if it has come back
def art_file(key, n):
    for ext in ('webp', 'png', 'jpg'):
        f = os.path.join(ARTDIR, 'comic-%s-%d.%s' % (key, n, ext))
        if os.path.exists(f):
            return f


def art_uri(f, width=900):
    from PIL import Image
    im = Image.open(f).convert('RGB')
    im = im.resize((width, round(width * im.height / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'WEBP', quality=80, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()


def panel_svg(c, n, drawing, letters):
    said = ' '.join(' '.join(l[2]) for l in letters)
    f = art_file(c['key'], n)
    if f:   # the picture, then the lettering. x stretches from the 240-wide layout to the 300-wide picture
        inner = '<image href="%s" x="0" y="0" width="300" height="200" preserveAspectRatio="xMidYMid slice"/>' % art_uri(f)
        from PIL import Image
        AW, AH = Image.open(f).size
        g = ''
        for (x, y, lines, _), hd in zip(letters, HEADS[c['key']][n - 1]):
            ax = art_x(x, lines, fs=19); g += lett(ax, y, lines, lh=21)
            if hd:   # a thin xkcd-style line from the words towards the speaker's head
                hx, hy = hd[0] * 300 / AW, hd[1] * 200 / AH - 7   # head positions are in the picture's own pixels
                y0 = y + 21 * (len(lines) - 1) + 7
                if hy - y0 > 8:
                    x0 = ax + max(-12, min(12, (hx - ax) * 0.5))
                    g += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#1c1c28" stroke-width="1.3" stroke-linecap="round"/>' % (x0, y0, hx, hy)
        inner += '<g class="en-lett-art">' + g + '</g>'
        w = 300
    else:
        inner = drawing() + ''.join(lett(x, y, lines) + (L([(x, y + LH * (len(lines) - 1) + 6), t], 1.2) if t else '') for x, y, lines, t in letters)
        w = 240
    # each panel sits in its own div: presenting mode brings in one div per click (it cannot see svg elements as pieces)
    return ('<div class="en-cpw"><svg class="en-cpanel" viewBox="0 0 %d 200" style="--ar:%s" role="img" aria-label="Panel %d of %d. %s" xmlns="http://www.w3.org/2000/svg">'
            '<rect x="1.5" y="1.5" width="%d" height="197" rx="4" fill="#fff" stroke="%s" stroke-width="2.4"/>%s</svg></div>' % (w, w / 200, n, len(c['panels']), html.escape(said), w - 3, INK, inner))


def slide(c):
    n = len(c['panels'])
    strip = ''.join(panel_svg(c, i + 1, d, l) for i, (d, l) in enumerate(c['panels']))
    return ('<section class="slide en-comic-slide" id="%s" data-kind="concept" data-module="%s" data-persona-mode="learn" hidden="">'
            '<div class="bridge"></div><div class="slide-meta"><span class="kind-pill"><img data-art="mode-learn" alt="">COMIC</span><span class="source-ref">%s</span></div>'
            '<h1>%s</h1><div class="en-comic" style="--n:%d"><div class="en-cstrip" data-alt="%s">%s</div>'
            '<div class="en-csci"><button type="button" class="en-csci-btn" aria-expanded="false">The science behind the joke</button>'
            '<p class="en-csci-t" hidden>%s</p></div></div></section>' % (c['id'], MODULE, c['src'], c['h1'], n, html.escape(c['alt']), strip, html.escape(c['science'])))


# ------------------------------------------------------------------ prompts for the teacher's image AI
CAST = dict(K.CAST); CAST['specs'] = K.CAST['specs']


def prompts():
    out = []
    for c in COMICS:
        for i, (cast, scene) in enumerate(c['art']):
            name = 'comic-%s-%d.png' % (c['key'], i + 1)
            rules = K.RULES
            if len(cast) == 3:
                rules = rules.replace('the person on the left stands one quarter of the way across the image and the person on the right stands three quarters of the way across',
                                      'the person on the left stands one sixth of the way across, the person in the middle stands at the exact centre, and the person on the right stands five sixths of the way across')
            if len(cast) == 1:
                rules = rules.replace('the person on the left stands one quarter of the way across the image and the person on the right stands three quarters of the way across',
                                      'the one person stands at the exact centre of the image')
            people = '\n'.join('- %s' % CAST[p] for p in cast)
            text = '%s\n\nPeople in this panel:\n%s\n\nScene: %s\n\n%s\n\nSize: 1536 x 1024 pixels, landscape. Save the image as %s.' % (K.STYLE, people, scene, rules, name)
            lt = [' / '.join(l[2]) for l in c['panels'][i][1]]
            out.append((name, text, lt, len(cast)))
    return out


def markdown():
    P = prompts()
    L_ = ['# K223 Topic 11 Lesson %s Comic Art Prompts' % LESSON[1:], '',
          '%d panels for the comic slides of this lesson. Paste one prompt at a time into ChatGPT, all in one conversation, so the characters stay the same as in the pop-up textbook chapter.' % len(P),
          'The art has no text. The deck adds the lettering on top afterwards, so every word and number stays correct.',
          'Save each picture under the file name given and send them all back to Claude. They go in the deck build’s art folder and replace the placeholder stick figures.', '']
    for name, text, lt, k in P:
        L_ += ['## ' + name, '', '```', text, '```', '', 'Lettering the deck adds:'] + ['- ' + t for t in lt] + ['', 'Check before you keep it:',
               '- [ ] exactly %d %s, each with the right feature and no face' % (k, 'person' if k == 1 else 'people'),
               '- [ ] no text, numbers or speech bubbles anywhere', '- [ ] top of the image is empty white',
               '- [ ] every prop in the scene is present and nothing extra has been added', '']
    return '\n'.join(L_)


if __name__ == '__main__':
    OUT = os.environ.get('OUT', H)
    json.dump({c['id']: {'after': c['after'], 'html': slide(c), 'h1': c['h1']} for c in COMICS}, open(os.path.join(OUT, 'comics.json'), 'w'), ensure_ascii=False)
    open(os.path.join(OUT, 'K223 T11 Lesson %s Comic Art Prompts.md' % LESSON[1:]), 'w').write(markdown())
    print('comics:', [c['id'] for c in COMICS], 'prompts:', len(prompts()))
