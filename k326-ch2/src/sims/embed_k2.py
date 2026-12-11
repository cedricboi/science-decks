"""K326 Chapter 2 Kinematics: the finished simulations go into the decks (set up 11 Dec 2026, none handed back yet).
   python3 embed_k2.py build/L1-engine.html      (make.sh runs it on the engine file, before apply_newlook.py)
Runs before the look and the Studio are put on, so apply_newlook.py registers every block added here (the lab style,
each simulation and the bridge) in the twin's stored source (data-sk). Both Studio saves then keep the labs byte for byte.
Each simulation is kept as base64 text and opens full screen over the deck in an iframe (srcdoc). The bridge passes
?scene= through window.__SIMQ, records every answer the simulation posts under its own task id, and on Back
(or Escape) posts {type:'pause'} to the simulation and unloads its frame 150 ms later. Opening the lab again loads it fresh.
A lab slide whose simulation is not listed here keeps its Coming soon card."""
import base64, hashlib, html, io, json, os, re, sys
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, 'final')
MARK = '<!-- k2c2-sims -->'
FILES = {}   # key: (file in final/, sha256), filled in when Mr Cedric hands a simulation back
# key: slide, simulation file, query, name, kick, picture description, task ids
LABS = {}   # key: (slide, simulation file key, query, name, kick, picture description, task ids)
QJ = {q['id']: q for f in FILES for q in json.load(open(os.path.join(F, f + '-q.json'), encoding='utf-8'))}

def shot(key):
    im = Image.open(os.path.join(F, 'shot-%s.png' % key)).convert('RGB'); im.thumbnail((1120, 1120))
    b = io.BytesIO(); im.save(b, 'WEBP', quality=74); return base64.b64encode(b.getvalue()).decode()

SYM = {'fixed': 'The fixed resistor symbol', 'variable': 'The variable resistor symbol', 'fuse': 'The fuse symbol', 'lamp': 'The lamp symbol'}
def opts(q):
    o = q.get('options') or []
    if q['type'] == 'mcq-symbol': return [SYM.get(x, x) for x in o]
    return [re.sub(r'^[A-D]\s+', '', x) for x in o]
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
    noun = 'game' if f in ('stop',) else 'lab'
    return ('<div class="h10-simhost" data-sim="%s">'
            '<button type="button" class="h10-simshot" data-sim-open="%s" aria-label="Open %s"><img src="data:image/webp;base64,%s" alt="%s"><span>Tap to open</span></button>'
            '<div class="h10-simcard"><p class="h10-simkick">%s</p><p class="h10-simname">%s</p><p>%s</p>'
            '<button type="button" class="h10-simgo" data-sim-open="%s">Open %s</button>'
            '<p>The questions are at the side of the %s.</p><p class="h10-simprog">Answered: <b data-sim-count>0</b> of %d</p><ol class="h10-simq">%s</ol>'
            '<details class="h10-simans"><summary>Answers</summary><ol>%s</ol></details></div></div>'
            % (key, key, name, shot(key), alt, kick, name, what, key, name, noun, len(ids), dots, ans))

# outcome letters as used in the lesson scripts
OBJ = {}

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
    blobs = ''.join('<script type="text/plain" id="k2c2-sim-%s">%s</script>' % (k, base64.b64encode(raw[k]).decode()) for k in need)
    js = open(os.path.join(D, 'bridge_k2.js'), encoding='utf-8').read().replace('__INST__', json.dumps(inst))
    add = (MARK + '<style id="k2c2-sim-style">' + open(os.path.join(D, 'bridge.css'), encoding='utf-8').read() + '</style>' + blobs +
           '<script id="k2c2-sim-run">' + js + '</script>' + MARK)
    i = s.rfind('</body>'); assert i > 0
    s = s[:i] + add + s[i:]
    open(p, 'w', encoding='utf-8').write(s); print('embedded', used, 'in', os.path.basename(p), len(s) // 1024, 'KB')

if __name__ == '__main__':
    for p in sys.argv[1:]: embed(p)
