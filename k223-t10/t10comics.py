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
MODULE = 'Topic 10 · Lesson %s' % LESSON[1:]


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


L1 = [
 {'key': 'phone', 'id': 'c1-comic-phone', 'after': 'c1-force', 'h1': 'Can a balloon charge a phone?', 'src': 'K223 Topic 10 | outcome (a)',
  'alt': 'Three panels. A student with spiky hair wants to charge a flat phone by rubbing a balloon on his hair. His friend says the balloon gets less than a millionth of a coulomb, and a phone needs over ten thousand coulombs. The student, hair standing on end, says he will need more hair.',
  'science': 'Rubbing a balloon on hair does not make charge. It transfers electrons from the hair to the balloon, and the balloon gets less than a millionth of a coulomb. To charge a 4000 mAh phone battery, a current of 2.0 A flows for about 2 hours, so about 14 400 C of charge flows through the battery (Q = It = 2.0 × 7200). The battery stores energy, not charge.',
  'panels': [
   (lambda: ground() + fig(62, acc='spiky', arms='hold') + balloon(84, G - 80) + phone(100) + fig(184, acc='glasses', face=-1),
    [(64, 22, ['Phone’s flat.', 'I’ll charge it', 'with a balloon.'], None), (184, 82, ['How?'], None)]),
   (lambda: ground() + fig(62, acc='spiky', arms='up') + balloon(62, G - 96) + phone(100) + fig(184, acc='glasses', face=-1, arms='chin'),
    [(64, 22, ['Rub it on', 'my hair.', 'Free charge!'], None), (180, 22, ['It gets less', 'than a millionth', 'of a coulomb.'], None)]),
   (lambda: ground() + fig(62, acc='spiky', arms='shrug') + phone(100) + fig(184, acc='glasses', face=-1, arms='hips'),
    [(180, 22, ['Your phone', 'needs over', '10 000 C.'], None), (62, 82, ['I’ll need', 'more hair.'], None)]),
  ],
  'art': [
   (['spike', 'specs'], 'A plain room, drawn simply. A small mobile phone lies flat on the floor in the centre. The person with spiky hair, on the left, holds up a round balloon on a string, looking pleased. The person with glasses, on the right, stands with arms by the sides, looking at the balloon.'),
   (['spike', 'specs'], 'The same room, the phone still on the floor in the centre. The person with spiky hair, on the left, rubs the balloon on top of the head with both hands. The person with glasses, on the right, has one hand on the chin.'),
   (['spike', 'specs'], 'The same room, the phone still on the floor in the centre. The person with spiky hair, on the left, shrugs with both hands raised. The hair on the head stands straight up in all directions. The person with glasses, on the right, has both hands on the hips.'),
  ]},
 {'key': 'arrow', 'id': 'c1-comic-arrow', 'after': 'c1-calc2', 'h1': 'Are the arrows in the textbook wrong?', 'src': 'K223 Topic 10 | outcome (d)',
  'alt': 'Three panels. At a whiteboard with a circuit arrow, a student with a ponytail explains that conventional current flows from positive to negative and the electrons flow the other way. Her friend in a cap asks if every arrow in the textbook is wrong. She replies: not wrong, conventional.',
  'science': 'The direction of electric current was agreed in the 1700s, before anyone knew which charges move in a wire. The electron was discovered by J. J. Thomson in 1897. Scientists kept the old direction, so conventional current flows from the positive terminal to the negative terminal, while the electrons in a metal wire flow from the negative terminal to the positive terminal.',
  'panels': [
   (lambda: ground() + fig(56, acc='pony', arms='point') + board(84) + fig(196, acc='cap', face=-1),
    [(62, 22, ['Conventional', 'current flows', 'from + to −.'], None), (196, 66, ['And the', 'electrons?'], None)]),
   (lambda: ground() + fig(56, acc='pony', arms='shrug') + board(84) + fig(196, acc='cap', face=-1, arms='point'),
    [(62, 22, ['From − to +.', 'The other way.'], None), (186, 56, ['So every arrow', 'in the textbook', 'is wrong?'], None)]),
   (lambda: ground() + fig(56, acc='pony', arms='hips') + board(84) + fig(196, acc='cap', face=-1, arms='chin'),
    [(62, 22, ['Not wrong.', 'Conventional.'], None)]),
  ],
  'art': [
   (['pony', 'cap'], 'A classroom, drawn simply. In the centre, a small whiteboard on legs with one plain arrow drawn on it pointing to the right. The person with a ponytail, on the left, points at the arrow on the whiteboard. The person with the cap, on the right, stands with arms by the sides, looking at the whiteboard.'),
   (['pony', 'cap'], 'The same classroom and the same whiteboard in the centre. The person with a ponytail, on the left, shrugs with both hands raised. The person with the cap, on the right, points at the whiteboard, looking surprised.'),
   (['pony', 'cap'], 'The same classroom and whiteboard. The person with a ponytail, on the left, has both hands on the hips, calm. The person with the cap, on the right, has one hand on the chin, thinking.'),
  ]},
]

L2 = [
 {'key': 'volts', 'id': 'c2-comic-volts', 'after': 'c2-emf-lab', 'h1': 'Does a bigger cell give more volts?', 'src': 'K223 Topic 10 | outcome (f)',
  'alt': 'Three panels. A student in a cap holds up the biggest cell in the shop because the biggest cell must give the most volts. His friend with glasses reads it with a voltmeter: 1.5 V. The student says it is a very confident 1.5 V.',
  'science': 'A D cell and an AA cell of the same type both have an e.m.f. of 1.5 V, so each cell does 1.5 J of work on every coulomb of charge it drives around a complete circuit. The D cell has more chemicals inside, so it can keep doing this work for longer before it goes flat.',
  'panels': [
   (lambda: ground() + fig(62, acc='cap', arms='hold') + cell(84, G - 52, True) + fig(184, acc='glasses', face=-1),
    [(64, 22, ['I bought the', 'biggest cell', 'in the shop.'], None), (184, 82, ['Why?'], None)]),
   (lambda: ground() + fig(62, acc='cap', arms='up') + cell(62, G - 92, True) + fig(184, acc='glasses', face=-1, arms='hold') + meter(160, G - 50),
    [(64, 22, ['Biggest cell,', 'biggest volts.'], None), (184, 60, ['1.5 V.'], None)]),
   (lambda: ground() + fig(62, acc='cap', arms='shrug') + cell(84, G - 52, True) + fig(184, acc='glasses', face=-1, arms='hips'),
    [(64, 22, ['A very', 'confident', '1.5 V.'], None)]),
  ],
  'art': [
   (['cap', 'specs'], 'A plain room, drawn simply. The person with the cap, on the left, proudly holds up one very large round battery cell with both hands. The person with glasses, on the right, stands with arms by the sides, looking at the cell.'),
   (['cap', 'specs'], 'The same room. The person with the cap, on the left, lifts the large cell high above the head, excited. The person with glasses, on the right, holds a small handheld meter with two wires and looks at it.'),
   (['cap', 'specs'], 'The same room. The person with the cap, on the left, shrugs with both hands raised, holding the large cell against the chest with one arm. The person with glasses, on the right, has both hands on the hips.'),
  ]},
 {'key': 'thin', 'id': 'c2-comic-thin', 'after': 'c2-workshop', 'h1': 'Does a thinner wire make the lamp brighter?', 'src': 'K223 Topic 10 | outcome (j)',
  'alt': 'Three panels. A student with a bun wants a brighter lamp, so she uses a thinner wire, the way squeezing a hose makes water go faster. Her friend with a ponytail says a thinner wire has a larger resistance. The lamp gets dimmer, and the friend says: congratulations, you built a dimmer.',
  'science': 'The resistance of a wire is inversely proportional to its cross-sectional area. A thinner wire has a larger resistance, so for the same p.d. the current is smaller and the lamp is dimmer. Charge in a wire does not speed up the way water does from a squeezed hose.',
  'panels': [
   (lambda: ground() + table(90) + lamp(125, G - 54) + fig(56, acc='bun', arms='point') + fig(196, acc='pony', face=-1),
    [(64, 22, ['Too dim.', 'I’ll use a', 'thinner wire.'], None), (196, 78, ['Why?'], None)]),
   (lambda: ground() + table(90) + lamp(125, G - 54) + fig(56, acc='bun', arms='shrug') + fig(196, acc='pony', face=-1, arms='point'),
    [(64, 22, ['Squeeze a hose,', 'the water goes', 'faster.'], None), (184, 70, ['A thinner wire', 'has a larger', 'resistance.'], None)]),
   (lambda: ground() + table(90) + lamp(125, G - 54, False) + fig(56, acc='bun', arms='hips') + fig(196, acc='pony', face=-1, arms='hips'),
    [(184, 22, ['Congratulations.', 'You built', 'a dimmer.'], None)]),
  ],
  'art': [
   (['bun', 'pony'], 'A plain room, drawn simply. In the centre, a small table with one glowing lamp bulb on it and a thin wire joined to it. The person with a bun, on the left, points at the lamp. The person with a ponytail, on the right, stands with arms by the sides, looking at the lamp.'),
   (['bun', 'pony'], 'The same room and the same table with the glowing lamp in the centre. The person with a bun, on the left, shrugs with both hands raised, explaining. The person with a ponytail, on the right, points at the wire.'),
   (['bun', 'pony'], 'The same room and table, but the lamp in the centre is now dull and only faintly glowing. Both people stand with hands on the hips, the person with a bun on the left and the person with a ponytail on the right.'),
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
    L_ = ['# K223 Topic 10 Lesson %s Comic Art Prompts' % LESSON[1:], '',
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
    open(os.path.join(OUT, 'K223 T10 Lesson %s Comic Art Prompts.md' % LESSON[1:]), 'w').write(markdown())
    print('comics:', [c['id'] for c in COMICS], 'prompts:', len(prompts()))
