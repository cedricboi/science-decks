import json, base64, io
from PIL import Image
P = json.load(open('../build/photos.json')); out = {}
for k, v in P.items():
    im = Image.open(io.BytesIO(base64.b64decode(v['src'].split(',', 1)[1]))).convert('RGB'); im.thumbnail((720, 720))
    b = io.BytesIO(); im.save(b, 'WEBP', quality=70)
    out[k] = {'src': 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode(), 'w': im.width, 'h': im.height, 'credit': v['credit']}
json.dump(out, open('photos-small.json', 'w')); print(len(out))
