"""K223 Topic 10: the lab blocks go into the engine file BEFORE apply_newlook.py, so the Studio twin's stored source (studio-src) holds them
and both Studio saves keep them (the lesson from T8). Usage: python3 embed_t10.py ENGINE.html
Today every lab is Coming soon, so this embeds the bridge and its style only. When the teacher hands back a simulation:
  1. save it as sims/<sim>.html (cl = Charge Lab, cb = Circuit Bench, ww = Wire Workshop) and add its sha256 to SHA below
  2. check its task ids against labs.json (each lab's "tasks"), then run make.sh. The lab slide then shows its Open button
     (slides_t10.py writes the card with Open when sims/<sim>.html exists) and the simulation is stored once per file as base64."""
import base64, hashlib, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
MARK = '<!-- t10-sims -->'
SHA = {'cl': 'dcecfdb8a81896fc90fbd5f58b416a4b444b6053c7151dd1431f55432b9bfc18',   # Charge Lab, artifact 560cf909-2a57-4f8a-a438-e10bc6cae4b2 v1796940905-57fe
       'cb': '84d140bb56da3a1a25e671c61930ade7051eba6910796204262317294d6a19a6',   # Circuit Bench, artifact d51486cb-729c-4af0-bdf1-8ab68f0e61cc v1796936103-cfc2
       'ww': 'b320c355c4cc3936d1055fdb643f39b8198fb729b8e1697fb1f1bb615fe7bb1f'}  # Wire Workshop, artifact f37f9090-11d6-4353-9dd0-8ff959bc5c4f v1796943998-e4ab
LABS = json.load(open(os.path.join(D, 'labs.json'), encoding='utf-8'))
INST = {L['key']: [L['sim'], L['q'], L['name']] for L in LABS.values()}
def have(sim): return os.path.exists(os.path.join(D, sim + '.html'))
def embed(p):
    s = open(p, encoding='utf-8').read()
    s = re.sub(re.escape(MARK) + '.*?' + re.escape(MARK), '', s, flags=re.S)
    blobs = ''
    for sim in sorted({v[0] for v in INST.values()}):
        if not have(sim) or not any('data-sim-open="%s"' % k in s for k, v in INST.items() if v[0] == sim): continue
        raw = open(os.path.join(D, sim + '.html'), 'rb').read()
        assert SHA.get(sim) == hashlib.sha256(raw).hexdigest(), 'add the sha256 of %s.html to SHA' % sim
        blobs += '<script type="text/plain" id="t10-sim-%s">%s</script>' % (sim, base64.b64encode(raw).decode())
    js = open(os.path.join(D, 'bridge.js'), encoding='utf-8').read().replace('__INST__', json.dumps(INST))
    add = (MARK + '<style id="t10-sim-style">' + open(os.path.join(D, 'bridge.css'), encoding='utf-8').read() + '</style>' + blobs +
           '<script id="t10-sim-run">' + js + '</script>' + MARK)
    i = s.rfind('</body>'); assert i > 0
    s = s[:i] + add + s[i:]
    open(p, 'w', encoding='utf-8').write(s); print('lab blocks in', os.path.basename(p), 'simulations:', re.findall(r'id="t10-sim-(\w\w)"', blobs) or 'none yet (Coming soon)')
if __name__ == '__main__':
    for p in sys.argv[1:]: embed(p)
