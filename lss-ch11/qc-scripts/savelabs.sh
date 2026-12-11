export PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers NODE_PATH=$(npm root -g)
for d in ${DECKS:-L1 L2 L3}; do
 rm -f /tmp/Save_editable.html /tmp/Save_student.html
 timeout 250 node studiotest.js r3/$d.twin.html 2>&1 | grep -E "reopened|^errors" | paste -sd' ' | sed "s/^/$d studio: /"
 for k in editable student; do cp /tmp/Save_$k.html /tmp/$d-save-$k.html
  python3 - /tmp/$d-save-$k.html <<'PY'
import re,base64,hashlib,sys
s=open(sys.argv[1],encoding='utf-8').read()
H={k:hashlib.sha256(open(f'/home/claude/sims/{k}.html','rb').read()).hexdigest() for k in ['cd','aa','mb','rr','il','gr','pr','rl','ep','ch','ru']}
r=[]
for m in re.finditer(r'<script type="text/plain" id="h10-sim-(\w+)"[^>]*>([^<]*)</script>',s):
    h=hashlib.sha256(base64.b64decode(m.group(2))).hexdigest(); r.append((m.group(1),'same' if H.get(m.group(1))==h else ('kept' if m.group(1)=='ef' else 'DIFF')))
print('  ',sys.argv[1].split('/')[-1],'blobs',r,'run',s.count('id="h10-sim-run"'),'studio-js',s.count('id="studio-js"'))
PY
  timeout 250 node labs2.js /tmp/$d-save-$k.html chromium 1024x768 | tail -1 | sed 's/^/   /'
 done
done
