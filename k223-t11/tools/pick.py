"""pick.py KEY CANDKEY IDX [WIDTH] - download a candidate found by cs.py from upload.wikimedia.org (no API call) into photos/raw with its licence."""
import sys, json, os, re, time, urllib.request, urllib.error
UA = {'User-Agent': 'SchoolDeckPhotoFetcher/1.0 (educational use; K223 Topic 11)'}
key, ck, i = sys.argv[1], sys.argv[2], int(sys.argv[3]); w = int(sys.argv[4]) if len(sys.argv) > 4 else 1280
r = json.load(open('/tmp/cand/%s.json' % ck))[i]
u = r['thumb']; w = min(w, r['w'] or w)
if r['w'] and r['w'] <= w: w = max(x for x in (250, 330, 500, 960, 1280) if x < r['w'])
u2 = re.sub(r'(-|/)(\d+)px-', lambda m: '%s%dpx-' % (m.group(1), w), u, count=1)
for k in range(6):
    try: data = urllib.request.urlopen(urllib.request.Request(u2, headers=UA), timeout=60).read(); break
    except urllib.error.HTTPError as e:
        if e.code not in (429, 503) or k == 5: raise
        time.sleep(6 * (k + 1))
D = '/home/claude/t11/photos'; ext = '.png' if data[:4] == b'\x89PNG' else '.jpg'
open(os.path.join(D, 'raw', key + ext), 'wb').write(data)
M = json.load(open(os.path.join(D, 'meta.json')))
M[key] = {'file': r['file'], 'licence': r['licence'], 'artist': r['artist'], 'source': 'Wikimedia Commons', 'raw': key + ext}
json.dump(M, open(os.path.join(D, 'meta.json'), 'w'), indent=1, ensure_ascii=False)
print('OK', key, len(data) // 1024, 'KB', r['file'][5:60], '|', r['licence'], '|', r['artist'][:40])
