"""slow.py QUERIES.json OUTDIR - like cs.py search, but patient: one request at a time, waits 40-120 s after a 429, keeps going until every key is done or the time budget ends."""
import sys, json, os, time, urllib.request, urllib.parse, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cs
def fetch(u, t=40):
    for k in range(40):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=cs.UA), timeout=t).read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503): raise
            time.sleep(min(40 + 20 * k, 120))
        except Exception:
            time.sleep(20)
    raise RuntimeError('gave up')
cs.fetch = fetch
qf, od = sys.argv[1], sys.argv[2]
os.environ['THUMBS'] = '1'
cs.search(qf, od)
print('DONE', flush=True)
