"""Comic breaks for the K326 Chapter 2 Kinematics decks (11 Dec 2026), made from the G1 Chapter 2 comics.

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
MODULE = 'Chapter 2 · Lesson %s' % LESSON[1:]


def lett(x, y, lines, anchor='middle', lh=LH):
    return ''.join('<text class="en-lett" x="%s" y="%.1f" text-anchor="%s">%s</text>' % (x, y + i * lh, anchor, html.escape(t)) for i, t in enumerate(lines))


def art_x(x, lines, fs=17, w=300):
    half = max(len(t) for t in lines) * fs * 0.47 / 2
    return round(min(max(x * w / 240, 8 + half), w - 8 - half))


# ------------------------------------------------------------------ props for the placeholder drawings (circuits)
def cellbox(x):
    return R(x, G - 18, 34, 14, '#fff', INK, 2, 2) + L([(x + 34, G - 11), (x + 38, G - 11)], 2)
def lampp(x, y, lit=False):
    o = C(x, y, 8, '#FFE27A' if lit else '#fff', INK, 2) + L([(x - 3, y + 8), (x - 3, y + 14), (x + 3, y + 14), (x + 3, y + 8)], 1.8)
    if lit:
        o += ''.join(L([(x + dx * 11, y + dy * 11), (x + dx * 16, y + dy * 16)], 1.4) for dx, dy in ((1, 0), (-1, 0), (0, -1), (.7, -.7), (-.7, -.7)))
    return o
def meter(x, y, letter='A'):
    return R(x - 14, y - 12, 28, 22, '#fff', INK, 2, 3) + '<text x="%d" y="%d" text-anchor="middle" font-family="Nunito Sans" font-weight="800" font-size="11" fill="%s">%s</text>' % (x, y + 4, INK, letter)
def wire(pts):
    return L(pts, 1.6)
def table(x, w=90):
    return L([(x, G - 30), (x + w, G - 30)], 2.4) + L([(x + 6, G - 30), (x + 6, G)], 2) + L([(x + w - 6, G - 30), (x + w - 6, G)], 2)
exec(open(os.path.join(H, LESSON, 'comics.py'), encoding='utf-8').read())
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
    L_ = ['# K326 Chapter 2 Lesson %s Comic Art Prompts' % LESSON[1:], '',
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
    open(os.path.join(OUT, 'K326 Ch2 L%s Comic Art Prompts.md' % LESSON[1:]), 'w').write(markdown())
    print('comics:', [c['id'] for c in COMICS], 'prompts:', len(prompts()))
