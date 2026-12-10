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
MODULE = 'Topic 9 · Lesson %s' % LESSON[1:]


def lett(x, y, lines, anchor='middle', lh=LH):
    return ''.join('<text class="en-lett" x="%s" y="%.1f" text-anchor="%s">%s</text>' % (x, y + i * lh, anchor, html.escape(t)) for i, t in enumerate(lines))


def art_x(x, lines, fs=17, w=300):
    half = max(len(t) for t in lines) * fs * 0.47 / 2
    return round(min(max(x * w / 240, 8 + half), w - 8 - half))


# ------------------------------------------------------------------ props for the placeholder drawings
def desk(x):
    """A control desk with a monitor, standing on the ground at x."""
    return R(x, G - 40, 60, 40, '#fff') + R(x + 12, G - 72, 36, 26, '#fff', INK, 2, 3) + L([(x + 30, G - 46), (x + 30, G - 40)], 2)


def tv(x, flick=False):
    o = R(x, G - 88, 76, 52, '#fff', INK, 2.4, 4) + L([(x + 30, G - 36), (x + 26, G), ], 2) + L([(x + 46, G - 36), (x + 50, G)], 2)
    if flick:
        o += L([(x + 12, G - 74), (x + 24, G - 60), (x + 36, G - 72), (x + 50, G - 56), (x + 64, G - 70)], 1.8)
        o += L([(x - 8, G - 96), (x - 2, G - 90)], 1.4) + L([(x + 84, G - 96), (x + 78, G - 90)], 1.4) + L([(x + 38, G - 104), (x + 38, G - 96)], 1.4)
    return o


def remote(x, y):
    return R(x - 4, y - 12, 8, 18, '#fff', INK, 1.6, 2)


def box(x, h=64):
    return R(x, G - h, 52, h, '#fff')


def camera(x, y, face=-1):
    return R(x - 10, y - 8, 20, 14, '#fff', INK, 1.8, 3) + C(x + face * 10, y - 1, 4, '#fff', INK, 1.6)


def bowl(x, y):
    return '<path d="M%d %d q 14 16 28 0 z" fill="#fff" stroke="%s" stroke-width="2"/>' % (x - 14, y, INK)


L1 = [
 {'key': 'louder', 'id': 'e1-comic-louder', 'after': 'e1-calc1', 'h1': 'Can a stronger message reach Mars faster?', 'src': 'K223 Topic 9 | outcome (a)',
  'alt': 'Three panels. At mission control, a student wants to send a message to Mars by gamma rays because they are the most powerful. Her friend says every electromagnetic wave travels at the same speed in space. The student decides to send it louder.',
  'science': 'Gamma rays carry more energy than radio waves, but every electromagnetic wave travels at the same speed of 3.0 × 10⁸ m/s in a vacuum. A stronger signal has a larger amplitude, not a higher speed. A message from Perseverance takes about 11 minutes 22 seconds to reach the Earth, whichever region of the spectrum carries it.',
  'panels': [
   (lambda: ground() + fig(56, acc='cap', arms='point') + desk(96) + fig(196, acc='pony', face=-1),
    [(62, 22, ['Send it by', 'gamma rays.', 'They’re the most', 'powerful.'], None), (196, 96, ['So?'], None)]),
   (lambda: ground() + fig(56, acc='cap', arms='shrug') + desk(96) + fig(196, acc='pony', face=-1, arms='point'),
    [(62, 22, ['Powerful', 'means fast.'], None), (180, 22, ['Every one', 'travels at', '3.0 × 10⁸ m/s.'], None)]),
   (lambda: ground() + fig(56, acc='cap', arms='up') + desk(96) + fig(196, acc='pony', face=-1, arms='hips'),
    [(70, 22, ['Then send it', 'louder.'], None)]),
  ],
  'art': [
   (['cap', 'pony'], 'A space mission control room, drawn simply. In the centre, a small control desk with one computer monitor on it. The person with the cap, on the left, points proudly at the monitor. The person with a ponytail, on the right, stands with arms by the sides, looking at the other person.'),
   (['cap', 'pony'], 'The same control room and the same desk in the centre. The person with the cap, on the left, shrugs with both hands raised and elbows out. The person with a ponytail, on the right, points at the monitor.'),
   (['cap', 'pony'], 'The same control room and desk. The person with the cap, on the left, raises both arms high in the air, excited. The person with a ponytail, on the right, has both hands on the hips.'),
  ]},
 {'key': 'remote', 'id': 'e1-comic-remote', 'after': 'e1-calc3', 'h1': 'Is the remote control broken?', 'src': 'K223 Topic 9 | outcome (b)',
  'alt': 'One panel. A student presses a TV remote control and says it is broken because its light is not even on, while the TV behind her keeps changing channel.',
  'science': 'A TV remote control gives out infrared radiation with a wavelength of about 940 nm. Our eyes can only detect visible light, with wavelengths from about 400 nm to 700 nm, so we cannot see the signal from the remote. The TV detects the infrared radiation, so the remote control works.',
  'panels': [
   (lambda: ground() + fig(70, acc='bun', arms='hold') + remote(88, G - 44) + tv(146, True),
    [(70, 22, ['It’s broken.', 'The light isn’t', 'even on.'], None)]),
  ],
  'art': [
   (['bun'], 'A living room, drawn simply. On the right, a television on a low stand. Its screen shows a simple zigzag line, and three short motion lines around the television show that it is changing channel. The person with a hair bun stands on the left, holding a TV remote control out towards the television and frowning at the remote control.'),
  ]},
]

L2 = [
 {'key': 'hide', 'id': 'e2-comic-hide', 'after': 'e2-dispatch', 'h1': 'Can you hide in the dark?', 'src': 'K223 Topic 9 | outcome (c)',
  'alt': 'Three panels. A student turns off the lights to play hide and seek, sure that nobody can find him in the dark. His friend holds up a thermal camera, and tells him that he glows.',
  'science': 'A person at about 37 °C gives out more infrared radiation than a cooler room. A thermal camera detects infrared radiation, so it shows a warm person as a bright shape, even in the dark. Thermal imaging needs no visible light at all. This is how rescue teams find people at night.',
  'panels': [
   (lambda: ground() + fig(60, acc='spiky', arms='hips') + box(150),
    [(66, 22, ['Lights off.', 'Nobody can find', 'me in the dark.'], None)]),
   (lambda: ground() + box(32, 70) + fig(110, acc='spiky', arms='down', h=0.7) + fig(196, acc='glasses', face=-1, arms='hold') + camera(178, G - 44),
    [(84, 22, ['Cameras need', 'light.'], None), (190, 74, ['Thermal', 'camera.'], None)]),
   (lambda: ground() + box(32, 70) + fig(110, acc='spiky', arms='up', h=0.7) + fig(196, acc='glasses', face=-1, arms='hold') + camera(178, G - 44),
    [(190, 70, ['You glow.'], None)]),
  ],
  'art': [
   (['spike'], 'A dark living room, drawn as a plain room with a large cupboard on the right. The person with short spiky hair, on the left, stands with hands on hips, looking confident. No second person in this panel. The light switch on the wall at the far left is turned off.'),
   (['spike', 'specs'], 'The same room. The person with short spiky hair crouches behind a large box at the left of the centre. The person with glasses, on the right, holds up a small handheld thermal camera with a screen, pointing it at the box.'),
   (['spike', 'specs'], 'The same scene. The person with short spiky hair, still crouching behind the box, throws both arms up in surprise. The person with glasses, on the right, still holds the thermal camera pointing at the box.'),
  ]},
 {'key': 'rice', 'id': 'e2-comic-rice', 'after': 'e2-safe', 'h1': 'Do microwaves stay inside the food?', 'src': 'K223 Topic 9 | outcome (d)',
  'alt': 'Three panels. A student refuses to eat rice from a microwave oven because he thinks the microwaves stay inside it. His friend explains that the water in the rice absorbs the microwaves and heats up. The friend tells him to enjoy his cold rice.',
  'science': 'A microwave oven gives out microwaves. The water in the food absorbs the microwaves, and the energy heats the food. When the oven stops, no microwaves are left inside the food, and the food does not become radioactive. Microwaves are not ionising radiation.',
  'panels': [
   (lambda: ground() + fig(60, acc='spiky', arms='hold') + bowl(82, G - 44) + fig(186, acc='glasses', face=-1),
    [(62, 22, ['I don’t eat', 'microwaved rice.'], None), (186, 84, ['Why not?'], None)]),
   (lambda: ground() + fig(60, acc='spiky', arms='hold') + bowl(82, G - 44) + fig(186, acc='glasses', face=-1, arms='point'),
    [(62, 22, ['The microwaves', 'stay inside it.'], None), (180, 64, ['The water', 'absorbs them', 'and heats up.'], None)]),
   (lambda: ground() + fig(60, acc='spiky', arms='hold') + bowl(82, G - 44) + fig(186, acc='glasses', face=-1, arms='hips'),
    [(180, 22, ['Enjoy your', 'cold rice.'], None)]),
  ],
  'art': [
   (['spike', 'specs'], 'A kitchen, drawn simply, with a microwave oven on a counter at the back. The person with short spiky hair, on the left, holds a bowl of rice away from the body and looks at it with suspicion. The person with glasses, on the right, stands with arms by the sides.'),
   (['spike', 'specs'], 'The same kitchen. The person with short spiky hair, on the left, still holds the bowl of rice at arm’s length. The person with glasses, on the right, points at the bowl.'),
   (['spike', 'specs'], 'The same kitchen. The person with short spiky hair, on the left, holds the bowl of rice and looks sad. The person with glasses, on the right, has both hands on the hips.'),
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
    L_ = ['# K223 Topic 9 Lesson %s Comic Art Prompts' % LESSON[1:], '',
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
    open(os.path.join(OUT, 'K223 T9 Lesson %s Comic Art Prompts.md' % LESSON[1:]), 'w').write(markdown())
    print('comics:', [c['id'] for c in COMICS], 'prompts:', len(prompts()))
