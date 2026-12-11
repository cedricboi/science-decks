"""getthumb.py KEY CANDKEY INDEX [WIDTH] - download a chosen candidate (from photos/cand/CANDKEY.json, found by cs.py or slow.py)
from the thumbnail host at WIDTH px (default 960), which the sandbox can reach when the API is throttled. Writes photos/raw/KEY.jpg and
the licence and author into photos/meta.json, the same fields cs.py get writes."""
import sys, json, os, re, time, urllib.request, urllib.parse
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
key, ck, i = sys.argv[1], sys.argv[2], int(sys.argv[3]); W = int(sys.argv[4]) if len(sys.argv) > 4 else 960
r = json.load(open(os.path.join(H, 'photos', 'cand', ck + '.json')))[i]
u = r['thumb'].split('?')[0]
STD = [120, 250, 330, 500, 960, 1280]
w = max([x for x in STD if x <= min(W, r['w'] or W)] or [330])
u = re.sub(r'/(\d+)px-', '/%dpx-' % w, u)
UA = {'User-Agent': 'SchoolDeckPhotoFetcher/1.0 (educational use; K223 Topic 11)'}
for k in range(5):
    try: data = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read(); break
    except Exception as e:
        print('retry', e); time.sleep(10)
else: raise SystemExit('failed ' + u)
ext = '.png' if data[:4] == b'\x89PNG' else '.jpg'
open(os.path.join(H, 'photos', 'raw', key + ext), 'wb').write(data)
mp = os.path.join(H, 'photos', 'meta.json'); M = json.load(open(mp))
M[key] = {'title': r['file'], 'licence': r['licence'], 'artist': r['artist'], 'raw': key + ext, 'source': 'Wikimedia Commons'}
json.dump(M, open(mp, 'w'), indent=1, ensure_ascii=False)
print(key, len(data) // 1024, 'KB', r['file'], r['licence'], r['artist'])
