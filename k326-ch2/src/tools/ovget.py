"""Download a chosen Openverse candidate full size. Usage: python3 ovget.py KEY INDEX [crop l,t,r,b fractions]
Saves photos/raw/KEY.jpg and records the credit in photos/credits.json."""
import sys, json, subprocess, io, os
from PIL import Image
K=sys.argv[1]; i=int(sys.argv[2]); P='/home/claude/k2/photos'
c=json.load(open(os.path.join(P,'cand',K+'.json')))[i]
b=subprocess.run(['curl','-s','-m','60','https://api.openverse.org/v1/images/%s/thumb/?full_size=true'%c['id']],capture_output=True).stdout
im=Image.open(io.BytesIO(b)).convert('RGB')
if len(sys.argv)>3:
    l,t,r,bb=[float(v) for v in sys.argv[3].split(',')]; W,H=im.size; im=im.crop((int(l*W),int(t*H),int(r*W),int(bb*H)))
im.thumbnail((1500,1500)); im.save(os.path.join(P,'raw',K+'.jpg'),quality=90)
LIC={'by':'CC BY','by-sa':'CC BY-SA','cc0':'CC0','pdm':'public domain'}[c['license']]
if c['license'] in ('by','by-sa') and c.get('lv'): LIC+=' '+c['lv']
src={'flickr':'Flickr','wikimedia':'Wikimedia Commons'}.get(c.get('source') or c.get('provider'), (c.get('source') or c.get('provider') or 'Openverse').replace('_',' ').title())
who=(c.get('creator') or '').strip()
if c['license']=='pdm': cr=('Photo by %s, public domain, via %s'%(who,src)) if who else 'Photo in the public domain, via %s'%src
elif c['license']=='cc0': cr='Photo by %s, CC0, via %s'%(who or 'an unknown author',src)
else: cr='Photo by %s, %s, via %s'%(who or 'an unknown author',LIC,src)
cf=os.path.join(P,'credits.json'); C=json.load(open(cf)) if os.path.exists(cf) else {}
C[K]={'credit':cr,'title':c.get('title'),'landing':c.get('landing'),'license':LIC,'author':who,'source':src,'openverse':c['id']}
json.dump(C,open(cf,'w'),indent=1,ensure_ascii=False); print(K,im.size,cr)
