"""thumbs.py KEY... - fetch the 330 px thumbs of the candidates in /tmp/cand/KEY.json (thumb host, no API) and make one contact sheet."""
import sys, json, os, time, urllib.request
from PIL import Image, ImageDraw
UA = {'User-Agent': 'SchoolDeckPhotoFetcher/1.0 (educational use; K223 Topic 10)'}
tiles = []
for key in sys.argv[2:]:
    for i, r in enumerate(json.load(open('/tmp/cand/%s.json' % key))):
        f = '/tmp/cand/%s__%d.jpg' % (key, i)
        if not os.path.exists(f):
            try: open(f, 'wb').write(urllib.request.urlopen(urllib.request.Request(r['thumb'], headers=UA), timeout=40).read()); time.sleep(0.8)
            except Exception as e: print('fail', key, i, e); continue
        try: im = Image.open(f).convert('RGB')
        except Exception: continue
        im.thumbnail((260, 260)); c = Image.new('RGB', (260, 280), 'white'); c.paste(im, (0, 0)); ImageDraw.Draw(c).text((3, 264), '%s %d' % (key, i), fill='black'); tiles.append(c)
cols = 6; rows = (len(tiles) + cols - 1) // cols; S = Image.new('RGB', (cols * 260, rows * 280), 'white')
for i, c in enumerate(tiles): S.paste(c, ((i % cols) * 260, (i // cols) * 280))
S.save(sys.argv[1], quality=78); print(len(tiles), 'tiles')
