"""ov.py KEY "query" - Openverse search (CC licences), waits out the throttle, saves candidates to /tmp/cand/ov_KEY.json and their thumbnails."""
import sys, json, time, urllib.request, urllib.parse, urllib.error
UA = {'User-Agent': 'SchoolDeckPhotoFetcher/1.0 (educational use; K223 Topic 11)'}
key, q = sys.argv[1], sys.argv[2]
u = 'https://api.openverse.org/v1/images/?' + urllib.parse.urlencode({'q': q, 'page_size': 8, 'license_type': 'all-cc'})
for k in range(8):
    try: d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()); break
    except urllib.error.HTTPError as e:
        if e.code != 429: raise
        try: w = int(''.join(c for c in json.loads(e.read()).get('detail', '') if c.isdigit()) or 60)
        except Exception: w = 60
        print('throttled, waiting', w, flush=True); time.sleep(min(w + 2, 120))
out = []
for i, r in enumerate(d.get('results', [])):
    out.append({'file': r.get('title'), 'licence': ('CC ' + r.get('license', '').upper() + ' ' + (r.get('license_version') or '')).replace('CC CC0', 'CC0').replace('CC PDM', 'public domain').strip(), 'artist': r.get('creator') or '', 'url': r.get('url'), 'thumb': r.get('thumbnail'), 'source': r.get('source'), 'landing': r.get('foreign_landing_url'), 'w': r.get('width'), 'h': r.get('height')})
json.dump(out, open('/tmp/cand/ov_%s.json' % key, 'w'), indent=1)
for i, r in enumerate(out): print(i, r['source'], r['licence'], r['w'], r['h'], (r['file'] or '')[:60], '|', r['artist'][:30])
