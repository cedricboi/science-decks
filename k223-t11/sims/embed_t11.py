"""K223 Topic 11: the lab blocks go into the engine file BEFORE apply_newlook.py, so the Studio twin's stored source (studio-src) holds them
and both Studio saves keep them (the lesson from T8). Usage: python3 embed_t11.py ENGINE.html
Today every lab is Coming soon, so this embeds the bridge and its style only. When the teacher hands back a simulation:
  1. save it as sims/<sim>.html (ck = Circuit Builder, bb = Branch Bench, vc = Vault Circuits) and add its sha256 to SHA below
  2. check its task ids against labs.json (each lab's "tasks"), then run make.sh. The lab slide then shows its Open button
     (slides_t11.py writes the card with Open when sims/<sim>.html exists) and the simulation is stored once per file as base64."""
import base64, hashlib, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
MARK = '<!-- t11-sims -->'
SHA = {}   # e.g. {'ck': '...'} once a simulation is handed back
LABS = json.load(open(os.path.join(D, 'labs.json'), encoding='utf-8'))
INST = {L['key']: [L['sim'], L['q'], L['name']] for L in LABS.values()}
def have(sim): return os.path.exists(os.path.join(D, sim + '.html'))
def embed(p):
    s = open(p, encoding='utf-8').read()
    s = re.sub(re.escape(MARK) + '.*?' + re.escape(MARK), '', s, flags=re.S)
    blobs = ''
    for sim in sorted({v[0] for v in INST.values()}):
        if not have(sim) or ('data-sim-open="' not in s): continue
        raw = open(os.path.join(D, sim + '.html'), 'rb').read()
        assert SHA.get(sim) == hashlib.sha256(raw).hexdigest(), 'add the sha256 of %s.html to SHA' % sim
        blobs += '<script type="text/plain" id="t11-sim-%s">%s</script>' % (sim, base64.b64encode(raw).decode())
    js = open(os.path.join(D, 'bridge.js'), encoding='utf-8').read().replace('__INST__', json.dumps(INST))
    add = (MARK + '<style id="t11-sim-style">' + open(os.path.join(D, 'bridge.css'), encoding='utf-8').read() + '</style>' + blobs +
           '<script id="t11-sim-run">' + js + '</script>' + MARK)
    i = s.rfind('</body>'); assert i > 0
    s = s[:i] + add + s[i:]
    open(p, 'w', encoding='utf-8').write(s); print('lab blocks in', os.path.basename(p), 'simulations:', re.findall(r'id="t11-sim-(\w\w)"', blobs) or 'none yet (Coming soon)')
if __name__ == '__main__':
    for p in sys.argv[1:]: embed(p)
