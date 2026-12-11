import sys,hashlib,subprocess,urllib.parse,json,os,time
key,F,W=sys.argv[1],sys.argv[2].replace(' ','_'),sys.argv[3] if len(sys.argv)>3 else '1280'
h=hashlib.md5(F.encode()).hexdigest()
q=urllib.parse.quote(F)
UA="AESScienceDeckBuilder/1.0 (https://github.com/cedricboi/science-decks; classroom slides)"
urls=[f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{W}px-{q}",
      f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}"]
if len(sys.argv)>4 and sys.argv[4]=='orig': urls=urls[::-1][:1]
for u in urls:
    out=f"/home/claude/g1c2/photos/raw/{key}.tmp"
    r=subprocess.run(["curl","-s","-m","40","-A",UA,"-o",out,"-w","%{http_code}",u],capture_output=True,text=True)
    code=r.stdout
    t=subprocess.run(["file","-b",out],capture_output=True,text=True).stdout
    print(code,t.strip()[:60],u[-60:])
    if code=="200" and ("JPEG" in t or "PNG" in t):
        ext="png" if "PNG" in t else "jpg"
        os.rename(out,f"/home/claude/g1c2/photos/raw/{key}.{ext}")
        print("OK",key,ext);sys.exit(0)
    if code=="429": print("RATE");sys.exit(2)
sys.exit(1)
