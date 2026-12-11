import json, base64, io
from PIL import Image
P = json.load(open('../build/photos.json')); out = {}
def enc(im, q):
    b = io.BytesIO(); im.save(b, 'WEBP', quality=q); return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
for k, v in P.items():
    im = Image.open(io.BytesIO(base64.b64decode(v['src'].split(',', 1)[1]))).convert('RGB')
    s = im.copy(); s.thumbnail((720, 720)); out[k] = {'src': enc(s, 70), 'w': s.width, 'h': s.height, 'credit': v['credit']}
    if k in ('robin', 'sonicwind', 'olympia', 'prater', 'vacuum'):
        g = im.copy(); g.thumbnail((1400, 1400)); out['big_' + k] = {'src': enc(g, 72), 'w': g.width, 'h': g.height, 'credit': v['credit']}
json.dump(out, open('photos-small.json', 'w')); print(len(out))
