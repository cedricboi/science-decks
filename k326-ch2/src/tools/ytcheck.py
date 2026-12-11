import sys,re,json,subprocess
for i in sys.argv[1:]:
    h=subprocess.run(['curl','-s','-m','25','-A','Mozilla/5.0','-H','Accept-Language: en','https://www.youtube.com/watch?v='+i],capture_output=True,text=True).stdout
    st=re.search(r'"playabilityStatus":\{"status":"(\w+)"',h); emb=re.search(r'"playableInEmbed":(true|false)',h)
    ln=re.search(r'"lengthSeconds":"(\d+)"',h); ac=re.search(r'"availableCountries":\[([^\]]*)\]',h)
    t=re.search(r'<title>(.*?)</title>',h)
    sg = ('"SG"' in ac.group(1)) if ac else None
    o=subprocess.run(['curl','-s','-o','/dev/null','-w','%{http_code}','-m','20','https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=%s&format=json'%i],capture_output=True,text=True).stdout
    L=int(ln.group(1)) if ln else 0
    print(i, st and st.group(1), 'embed', emb and emb.group(1), 'SG', sg, 'oembed', o, '%d:%02d'%(L//60,L%60), (t.group(1) if t else '')[:70])
