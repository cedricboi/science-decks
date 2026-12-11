"""small.py - photos-small.json for the revision guide and sheet from build/photos.json: 720 px copies, plus big_ copies (1500 px) for banners and the cover."""
import json, base64, io, os
from PIL import Image
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = json.load(open(os.path.join(H, 'build', 'photos.json')))
BIG = ['multimeter', 'fairylights', 'socket', 'resistors', 'xmastree', 'pearlstreet']
out = {}
for k, v in P.items():
    im = Image.open(io.BytesIO(base64.b64decode(v['src'].split(',', 1)[1]))).convert('RGB')
    for name, size in ((k, 720),) + (((('big_' + k), 1500),) if k in BIG else ()):
        c = im.copy(); c.thumbnail((size, size)); b = io.BytesIO(); c.save(b, 'WEBP', quality=72 if size < 1000 else 70)
        out[name] = {'src': 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode(), 'w': c.width, 'h': c.height, 'credit': v['credit']}
for d in ('guide', 'sheet'): json.dump(out, open(os.path.join(H, d, 'photos-small.json'), 'w'))
print(len(out), 'photos', sum(len(v['src']) for v in out.values()) // 1024, 'KB')
