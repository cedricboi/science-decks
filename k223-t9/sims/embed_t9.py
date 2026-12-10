"""K223 Topic 9: the three simulations go into the decks (11 Dec 2026).
   python3 embed_t9.py slides      writes the lab slides of L1/slides.html and L2/slides.html (run once, before make.sh)
   python3 embed_t9.py FILE ...    puts the simulations (base64, byte for byte) and the bridge into built decks (make.sh runs it last)
Each simulation opens full screen over the deck in an iframe (srcdoc). The bridge passes ?part= through window.__SIMQ,
records every answer the simulation posts as a Hub task, and keeps the two "-own" answers of a simulation apart by part."""
import base64, hashlib, html, io, json, os, re, sys
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(D)
MARK = '<!-- t9-sims -->'
FILES = {'ex': 'explorer.html', 'rb': 'raybench.html', 'sd': 'dispatch.html'}
SHA = {'ex': 'bdb65859a3313431658c4a150f7546bd1c3f37084def9f371a2c5fbc0c96872f',
       'rb': '44c61378100da3118d0eeffe4c5ad0373494f1a6f787854a60978c6e8e18a086',
       'sd': 'bab17c2918f6665dff2f9fed1e36c9b040238348155f107d2a02c4fa0c14b41a'}
LABS = [  # key, lesson, slide, name, what students do, picture description
 ('race', 'L1', 'e1-race-lab', 'Spectrum Explorer',
  'Send radio waves, X-rays and a sound pulse from Mars to Earth at the same moment. Find out which ones arrive, and when.',
  'The Spectrum Explorer lab: Mars and the Earth, with the rover and a dish antenna, and a scale bar'),
 ('order', 'L1', 'e1-order-lab', 'Spectrum Explorer',
  'Tune one wave from radio waves to gamma rays. Watch its wavelength change, and find out which detector each region lights up.',
  'The Spectrum Explorer lab: a frequency strip, a wave in a zoom window and a row of detectors'),
 ('see', 'L2', 'e2-see-lab', 'Ray Bench',
  'Aim each region of the spectrum at a hand, a suitcase, a steel weld, a spice pack and a brick wall. Find out which ones pass through, and what they are used for.',
  'The Ray Bench lab: a source, an object holder and a detector screen'),
 ('dispatch', 'L2', 'e2-dispatch', 'Spectrum Dispatch',
  'Jobs come in from homes, hospitals, airports and labs. Tune the emitter and send the wave that gets each job done. Three levels, three shields :D',
  'The Spectrum Dispatch game: an emitter dish and a job card with photos'),
 ('cells', 'L2', 'e2-cells-lab', 'Ray Bench',
  'Shine each region of the spectrum on living skin cells. Watch which ones heat the cells and which ones damage them, then add protection.',
  'The Ray Bench lab: a sheet of living skin cells with a source beside it'),
]
TASKS = json.load(open(os.path.join(D, 'tasks.json'), encoding='utf-8'))

def ids(slide): return [t['id'] for t in TASKS if t['slide'] == slide]

def shot(key):
    im = Image.open(os.path.join(D, 'shot-%s.png' % key)).convert('RGB'); im.thumbnail((960, 960))
    b = io.BytesIO(); im.save(b, 'WEBP', quality=72); return base64.b64encode(b.getvalue()).decode()

def host(key, slide, name, what, alt):
    qs = ids(slide); by = {t['id']: t for t in TASKS}
    dots = ''.join('<li data-q="%s">%d</li>' % (i, n + 1) for n, i in enumerate(qs))
    ans = ''.join('<li><b>%s</b> %s</li>' % (html.escape(by[i]['question']), html.escape(str(by[i]['model'] or by[i]['correct']))) for i in qs)
    return ('<div class="h10-simhost" data-sim="%s">'
            '<button type="button" class="h10-simshot" data-sim-open="%s" aria-label="Open %s"><img src="data:image/webp;base64,%s" alt="%s"><span>Tap to open</span></button>'
            '<div class="h10-simcard"><p class="h10-simkick">%s</p><p class="h10-simname">%s</p><p>%s</p>'
            '<button type="button" class="h10-simgo" data-sim-open="%s">Open %s</button>'
            '<p>The questions are at the side of the %s.</p><p class="h10-simprog">Answered: <b data-sim-count>0</b> of %d</p><ol class="h10-simq">%s</ol>'
            '<details class="h10-simans"><summary>Answers</summary><ol>%s</ol></details></div></div>'
            % (key, key, name, shot(key), alt, 'Play the game' if key == 'dispatch' else 'Open the lab', name, what, key, name,
               'game' if key == 'dispatch' else 'lab', len(qs), dots, ans))

def slides():
    for L in ('L1', 'L2'):
        p = os.path.join(H, L, 'slides.html'); s = open(p, encoding='utf-8').read()
        for key, lesson, slide, name, what, alt in LABS:
            if lesson != L: continue
            m = re.search(r'<section[^>]*\bid="%s".*?</section>' % slide, s, re.S); assert m, slide
            body = re.sub(r'(</h1>).*(</section>)$', lambda x: x.group(1) + host(key, slide, name, what, alt) + x.group(2), m.group(0), flags=re.S)
            s = s[:m.start()] + body + s[m.end():]
        open(p, 'w', encoding='utf-8').write(s); print('lab slides written in', L)

def embed(paths):
    raw = {}
    for k, f in FILES.items():
        raw[k] = open(os.path.join(D, f), 'rb').read(); assert hashlib.sha256(raw[k]).hexdigest() == SHA[k], f
    WHICH = {'race': 'ex', 'order': 'ex', 'see': 'rb', 'cells': 'rb', 'dispatch': 'sd'}
    for p in paths:
        s = open(p, encoding='utf-8').read()
        s = re.sub(re.escape(MARK) + '.*?' + re.escape(MARK), '', s, flags=re.S)
        keys = sorted({WHICH[k] for k in WHICH if 'data-sim-open="%s"' % k in s})
        blobs = ''.join('<script type="text/plain" id="t9-sim-%s">%s</script>' % (k, base64.b64encode(raw[k]).decode()) for k in keys)
        add = (MARK + '<style id="t9-sim-style">' + open(os.path.join(D, 'bridge.css'), encoding='utf-8').read() + '</style>' + blobs +
               '<script id="t9-sim-run">' + open(os.path.join(D, 'bridge.js'), encoding='utf-8').read() + '</script>' + MARK)
        i = s.rfind('</body>'); assert i > 0
        s = s[:i] + add + s[i:]
        open(p, 'w', encoding='utf-8').write(s); print('embedded', keys, 'in', os.path.basename(p), len(s) // 1024, 'KB')

if __name__ == '__main__':
    if sys.argv[1:] == ['slides']: slides()
    else: embed(sys.argv[1:])
