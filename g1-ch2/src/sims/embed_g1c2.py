"""G1 Chapter 2: the finished simulations go into the decks (11 Dec 2026).
   python3 embed_g1c2.py build/L1-engine.html      (make.sh runs it on the engine file, before apply_newlook.py)
Runs before the look and the Studio are put on, so apply_newlook.py registers every block added here (the lab style,
each simulation and the bridge) in the twin's stored source (data-sk). Both Studio saves then keep the labs byte for byte.
Each simulation is kept as base64 text and opens full screen over the deck in an iframe (srcdoc). The bridge passes
?scene= through window.__SIMQ, records every answer the simulation posts under its own task id, and on Back
(or Escape) posts {type:'pause'} to the simulation and unloads its frame 150 ms later. Opening the lab again loads it fresh.
A lab slide whose simulation is not listed here keeps its Coming soon card."""
import base64, hashlib, html, io, json, os, re, sys
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, 'final')
MARK = '<!-- g1c2-sims -->'
FILES = {'mb': ('mb.html', 'cda5015719722cba5be3fcf923255b91b43daddd5a4dd9481eeaa91d90d8c33f'),   # G1 Ch2 Sim Multimeter Bench, v1796936960-7191
         'wf': ('wf.html', '9a8b758f06e1e8ca16383a7a0df7e149d74f1d804132f009052341d8f40263b0'),   # G1 Ch2 Game Wire the Flat, v1796932395-2c37
         'tp': ('tp.html', '8f205b3b8ca5a960583e89e2650be47deeb566e34f4c53d59d90a4122f8d7e24'),   # G1 Ch2 Sim Two Paths Lab, v1796942783-c1ee
         'lo': ('lo.html', 'a19e5cf53c0a6fa03ce269cd97a8c38b9bd83584c5bd5ede91a12c15b99dda03'),   # G1 Ch2 Sim Lights On, v1796939956-3540
         'pm': ('pm.html', 'e54314cc6581ffc318ddf5a8272b2d9fa575eaca432225725bb1ee6b7347714b')}   # G1 Ch2 Sim Plug Meter Lab, v1796953573-b7d7
# key: slide, simulation file, query, name, kick, picture description, task ids
LABS = {
 'mbcur':  ('c1-lab-current', 'mb', '?scene=current', 'Multimeter Bench', 'Open the lab',
            'The Multimeter Bench lab: two cells, a switch, a lamp and a bell in a loop, with a multimeter beside it', ['g1c2l1-mb-%d' % i for i in (1, 2, 3)]),
 'mbvolt': ('c1-lab-voltage', 'mb', '?scene=voltage', 'Multimeter Bench', 'Open the lab',
            'The Multimeter Bench lab set up to measure voltage, with the lamp, the bell and a multimeter', ['g1c2l1-mb-%d' % i for i in (4, 5)]),
 'mbres':  ('c1-lab-resist', 'mb', '?scene=resistance', 'Multimeter Bench', 'Open the lab',
            'The Multimeter Bench lab set up to measure resistance, with resistors X, Y and Z and a sliding rheostat', ['g1c2l1-mb-%d' % i for i in (6, 7)]),
 'locircuits': ('c2-lab-lights', 'lo', '?level=1', 'Lights On', 'Play the game',
            'The Lights On game: a photo of a variable resistor beside four circuit symbol cards, with a street of dark houses below', ['g1c2l2-lo-%d' % i for i in (1, 2, 3, 6)]),
 'lopaths': ('c2-lab-lights2', 'lo', '?level=4', 'Lights On', 'Play the game',
            'The Lights On game, Level 4: a circuit diagram with lamps P and Q and a resistor, and the buttons Series and Parallel', ['g1c2l2-lo-%d' % i for i in (4, 5)]),
 'tpcur':  ('c3-lab-cur', 'tp', '?scene=current', 'Two Paths Lab', 'Open the lab',
            'The Two Paths Lab: a battery, a switch and two lamps on a board, with ammeter A1 in the loop', ['g1c2l3-tp-%d' % i for i in (1, 2)]),
 'tpvolt': ('c3-lab-volt', 'tp', '?scene=voltage', 'Two Paths Lab', 'Open the lab',
            'The Two Paths Lab set up to measure voltage, with a battery, a switch, two lamps and voltmeters', ['g1c2l3-tp-%d' % i for i in (3, 4, 5, 6)]),
 'tpres':  ('c4-lab-eff', 'tp', '?scene=resistance', 'Two Paths Lab', 'Open the lab',
            'The Two Paths Lab set up to measure effective resistance, with a 10 ohm resistor and a multimeter on the board', ['g1c2l4-tp-%d' % i for i in (7, 8, 9, 10)]),
 'pmratings': ('c5-lab-ratings', 'pm', '?part=ratings', 'Plug Meter Lab', 'Open the lab',
            'The Plug Meter Lab: a kitchen counter with a socket, a plug-in power meter and a shelf of appliances', ['g1c2l5-pm-%d' % i for i in (1, 2, 3, 4)]),
 'pmbench': ('c5-lab-bench', 'pm', '?part=bench', 'Plug Meter Lab', 'Open the lab',
            'The Plug Meter Lab bench: a power supply, a switch, an ammeter, a lamp and a voltmeter, with the circuit diagram', ['g1c2l5-pm-%d' % i for i in (5, 6)]),
 'wf':     ('c4-lab-flat', 'wf', '', 'Wire the Flat', 'Play the game',
            'The Wire the Flat game: a kitchen with a kettle, a rice cooker and a refrigerator, a fuse box and the 230 V supply', ['g1c2l4-wf-%d' % i for i in range(1, 6)]),
}
QJ = {q['id']: q for f in ('mb', 'wf', 'tp', 'lo', 'pm') for q in json.load(open(os.path.join(F, f + '-q.json'), encoding='utf-8'))}

def shot(key):
    im = Image.open(os.path.join(F, 'shot-%s.png' % key)).convert('RGB'); im.thumbnail((1120, 1120))
    b = io.BytesIO(); im.save(b, 'WEBP', quality=74); return base64.b64encode(b.getvalue()).decode()

SYM = {'fixed': 'The fixed resistor symbol', 'variable': 'The variable resistor symbol', 'fuse': 'The fuse symbol', 'lamp': 'The lamp symbol'}
def opts(q):
    o = q.get('options') or []
    if q['type'] == 'mcq-symbol': return [SYM.get(x, x) for x in o]
    return [x[1] if isinstance(x, (list, tuple)) else re.sub(r'^[A-D]\s+', '', x) for x in o]
def model(q):
    a = q.get('answer'); o = opts(q)
    if q['type'] == 'mcq-symbol': return SYM.get(a, a)
    if o and isinstance(a, str) and len(a) == 1: return o['ABCD'.index(a)]
    if q.get('model'): return re.sub(r'\s*\[\d\]', '', str(q['model']))
    return re.sub(r'\s*\[\d\]', '', str(a)).replace(' (Accept: each appliance has the full 230 V across it.)', '')

def host(key, what):
    slide, f, qy, name, kick, alt, ids = LABS[key]
    dots = ''.join('<li data-q="%s">%d</li>' % (i, n + 1) for n, i in enumerate(ids))
    ans = ''.join('<li><b>%s</b> %s</li>' % (html.escape(QJ[i]['stem']), html.escape(model(QJ[i]))) for i in ids)
    noun = 'game' if f in ('wf', 'lo') else 'lab'
    return ('<div class="h10-simhost" data-sim="%s">'
            '<button type="button" class="h10-simshot" data-sim-open="%s" aria-label="Open %s"><img src="data:image/webp;base64,%s" alt="%s"><span>Tap to open</span></button>'
            '<div class="h10-simcard"><p class="h10-simkick">%s</p><p class="h10-simname">%s</p><p>%s</p>'
            '<button type="button" class="h10-simgo" data-sim-open="%s">Open %s</button>'
            '<p>The questions are at the side of the %s.</p><p class="h10-simprog">Answered: <b data-sim-count>0</b> of %d</p><ol class="h10-simq">%s</ol>'
            '<details class="h10-simans"><summary>Answers</summary><ol>%s</ol></details></div></div>'
            % (key, key, name, shot(key), alt, kick, name, what, key, name, noun, len(ids), dots, ans))

# outcome letters as used in the lesson scripts
OBJ = {'c1-lab-current': 'LOc', 'c1-lab-voltage': 'LOc', 'c1-lab-resist': 'LOc', 'c2-lab-lights': 'LOa', 'c2-lab-lights2': 'LOb',
       'c3-lab-cur': 'LOd', 'c3-lab-volt': 'LOf', 'c4-lab-eff': 'LOh', 'c4-lab-flat': 'LOj', 'c5-lab-ratings': 'LOk', 'c5-lab-bench': 'LOl'}

def tasks():
    """The Hub entries for every simulation question, for the lesson scripts (T(**t))."""
    out = []
    for key, (slide, f, qy, name, kick, alt, ids) in LABS.items():
        for i in ids:
            q = QJ[i]; st = q['stem'] if q['type'] not in ('text', 'typed') or q['stem'].rstrip().endswith(']') else q['stem'] + ' [%d]' % q['marks']
            t = {'id': i, 'slide': slide, 'q': st, 'obj': OBJ.get(slide, 'LOc')}
            if q['type'] in ('mcq', 'mcq-symbol'): t.update(opts=opts(q), correct=model(q), kind='choice')
            elif q['type'] in ('number', 'num'):
                v = q['answer'] if isinstance(q['answer'], (int, float)) else float(str(q['answer']).split()[0])
                u = q.get('unit') or (str(q.get('model') or '').split()[-1] if q.get('model') else '')
                t.update(correct=float(v), unit=u, kind='number', model=q.get('model') or str(q['answer']))
            else: t.update(kind='written', model=model(q))
            out.append(t)
    return out

def embed(p):
    s = open(p, encoding='utf-8').read()
    s = re.sub(re.escape(MARK) + '.*?' + re.escape(MARK), '', s, flags=re.S)
    used = []
    for key, (slide, f, qy, name, kick, alt, ids) in LABS.items():
        m = re.search(r'(<section[^>]*\bid="%s"[^>]*>.*?</h1>)(<div class="h10-simhost k1-soon".*?)(</section>)' % slide, s, re.S)
        if not m: continue
        what = re.search(r'<p class="h10-simname">[^<]*</p><p>(.*?)</p>', m.group(2), re.S).group(1)
        s = s[:m.start(2)] + host(key, what) + s[m.end(2):]; used.append(key)
    if not used: print('no finished simulation for', os.path.basename(p)); return
    need = sorted({LABS[k][1] for k in used}); raw = {}
    for k in need:
        raw[k] = open(os.path.join(F, FILES[k][0]), 'rb').read(); assert hashlib.sha256(raw[k]).hexdigest() == FILES[k][1], k
    inst = {k: [LABS[k][1], LABS[k][2], LABS[k][3]] for k in used}
    blobs = ''.join('<script type="text/plain" id="g1c2-sim-%s">%s</script>' % (k, base64.b64encode(raw[k]).decode()) for k in need)
    js = open(os.path.join(D, 'bridge_g1c2.js'), encoding='utf-8').read().replace('__INST__', json.dumps(inst))
    add = (MARK + '<style id="g1c2-sim-style">' + open(os.path.join(D, 'bridge.css'), encoding='utf-8').read() + '</style>' + blobs +
           '<script id="g1c2-sim-run">' + js + '</script>' + MARK)
    i = s.rfind('</body>'); assert i > 0
    s = s[:i] + add + s[i:]
    open(p, 'w', encoding='utf-8').write(s); print('embedded', used, 'in', os.path.basename(p), len(s) // 1024, 'KB')

if __name__ == '__main__':
    for p in sys.argv[1:]: embed(p)
