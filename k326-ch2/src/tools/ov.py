"""Openverse photo search -> contact sheet. Usage: python3 ov.py KEY "query" [n]
Writes photos/cand/KEY.json (candidates) and photos/cand/KEY.png (numbered contact sheet)."""
import sys, json, subprocess, urllib.parse, io, os
from PIL import Image, ImageDraw, ImageFont
K=sys.argv[1]; q=sys.argv[2]; n=int(sys.argv[3]) if len(sys.argv)>3 else 8
H='/home/claude/k2/photos/cand'
u='https://api.openverse.org/v1/images/?q=%s&license=by,by-sa,cc0,pdm&page_size=%d&mature=false'%(urllib.parse.quote(q),n)
r=json.loads(subprocess.run(['curl','-s','-m','30',u],capture_output=True,text=True).stdout or '{}')
res=r.get('results',[])
cands=[]; tiles=[]
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
for i,x in enumerate(res):
    t='https://api.openverse.org/v1/images/%s/thumb/'%x['id']
    b=subprocess.run(['curl','-s','-m','30',t],capture_output=True).stdout
    try: im=Image.open(io.BytesIO(b)).convert('RGB')
    except Exception: continue
    im.thumbnail((360,270)); c=Image.new('RGB',(370,310),(30,30,40)); c.paste(im,(5,5))
    d=ImageDraw.Draw(c); d.text((8,280),'%d %s %s'%(len(cands),x['license'],(x.get('width') or '?')),font=F,fill=(255,255,0))
    tiles.append(c)
    cands.append({'id':x['id'],'title':x.get('title'),'creator':x.get('creator'),'license':x['license'],'lv':x.get('license_version'),'provider':x.get('provider'),'source':x.get('source'),'landing':x.get('foreign_landing_url'),'w':x.get('width'),'h':x.get('height')})
json.dump(cands,open(os.path.join(H,K+'.json'),'w'),indent=1)
if tiles:
    cols=4; rows=(len(tiles)+cols-1)//cols; S=Image.new('RGB',(cols*370,rows*310),(0,0,0))
    for i,tl in enumerate(tiles): S.paste(tl,((i%cols)*370,(i//cols)*310))
    S.save(os.path.join(H,K+'.png'))
print(K,len(cands),'candidates')
