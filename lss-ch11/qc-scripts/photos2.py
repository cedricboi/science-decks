import re,json,sys
sys.path.insert(0,'/home/claude/qc/fix'); from photo import webp
P={ # deck: key -> (file, crop, credit)
 'L4x':{'magnesium':('/home/claude/photos2/mgp.jpg',(735,600,1245,790),'Photo by Firetwister, CC BY-SA 3.0, via Wikimedia Commons')},
 'L6':{'medal':('/home/claude/photos2/medal_wide.jpg',None,'Photo by Mark Neyman, CC BY-SA 4.0, via Wikimedia Commons, cut out from the original')},
 'L2x':{'steel_wool':('/home/claude/photos2/steelwool.jpg',(60,400,1220,1240),'Photo by AgrisR, CC BY-SA 4.0, via Wikimedia Commons')},
}
def setp(s,key,src,w,h,credit):
    m=re.search(r'(<script type="application/json" id="deck-photos"[^>]*>)(.*?)(</script>)',s,re.S); D=json.loads(m.group(2))
    raw=m.group(2); ea=json.dumps(D,ensure_ascii=False)==raw
    D[key]={'src':src,'w':w,'h':h,'credit':credit}
    return s[:m.start(2)]+json.dumps(D,ensure_ascii=False if ea else True)+s[m.end(2):]
for f in sys.argv[1:]:
    d=f.split('/')[-1][:2]
    if d not in P: continue
    s=open(f,encoding='utf-8').read()
    for k,(fn,crop,cr) in P[d].items():
        m=re.search(r'<script type="application/json" id="deck-photos"[^>]*>(.*?)</script>',s,re.S); old=json.loads(m.group(1))[k]
        src,(w,h)=webp(fn,crop=crop); n=s.count(old['src']); s=s.replace(old['src'],src)
        s=setp(s,k,src,w,h,cr); c=s.count(old['credit']); s=s.replace(old['credit'],cr)
        print(f,k,w,h,'uses',n,'credits',c)
    open(f,'w',encoding='utf-8',newline='').write(s)
