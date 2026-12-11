import sys,json,re,subprocess,time,hashlib,urllib.parse,os
UA="AESScienceDeckBuilder/1.0 (https://github.com/cedricboi/science-decks; classroom slides)"
P="/home/claude/g1c2/photos/"
needs=json.load(open(P+"needs.json"))
def load(f,d):
    try: return json.load(open(P+f))
    except Exception: return d
def save(f,o): json.dump(o,open(P+f,"w"),indent=1,ensure_ascii=False)
def curl(u,out=None):
    for wait in (0,180,360,600,600):
        if wait: print("429 wait",wait,flush=True); time.sleep(wait)
        a=["curl","-s","-m","60","-A",UA,"-w","%{http_code}"]
        if out: a+=["-o",out]
        a.append(u)
        r=subprocess.run(a,capture_output=True,text=True)
        body=r.stdout
        code=body[-3:]; body=body[:-3]
        if code=="429" or "too many requests" in body[:300].lower(): continue
        return code,body
    return "429",""
def clean(s):
    s=re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]",r"\1",s)
    s=re.sub(r"\{\{[^}]*\}\}","",s); s=re.sub(r"<[^>]+>","",s)
    return s.strip(" |\n")[:80]
def decide(raw):
    low=raw.lower()
    m=re.search(r"author\s*=\s*(.*)",raw,re.I)
    author=clean(m.group(1)) if m else ""
    if not author:
        m=re.search(r"\|\s*credit line\s*=\s*(.*)",raw,re.I); author=clean(m.group(1)) if m else ""
    ccs=re.findall(r"cc-(?:by(?:-sa)?|zero)[-\d.a-z]*",low)
    bad=[c for c in ccs if re.search(r"-n[cd]",c)]
    lic=None
    if bad: return None,author,"NC/ND"
    c=[x for x in ccs]
    if c:
        x=c[0].rstrip("-.")
        if x.startswith("cc-zero"): lic="CC0"
        else:
            mm=re.match(r"cc-(by(?:-sa)?)-?([\d.]*)",x)
            lic="CC "+mm.group(1).upper().replace("-"," ").replace("BY SA","BY-SA")+(" "+mm.group(2).strip(".") if mm.group(2) else "")
            lic=lic.replace("CC BY-SA","CC BY-SA")
    elif re.search(r"pd-|public domain|cc-pd|pd\b|no restrictions",low): lic="public domain"
    return lic,author,"ok" if lic else "UNKNOWN"
def run(key,files,W=("1280","960")):
    cred=load("credits.json",{}); miss=load("missing.json",{})
    have=[f for f in os.listdir(P+"raw") if f.split(".")[0]==key]
    for F in files:
        F=F.replace(" ","_"); time.sleep(30)
        q=urllib.parse.quote(F)
        code,raw=curl("https://commons.wikimedia.org/wiki/File:"+q+"?action=raw")
        if code!="200": print(key,F,"raw",code,flush=True); continue
        lic,author,st=decide(raw)
        print(key,F,lic,"|",author,"|",st,flush=True)
        if not lic: continue
        if not have:
            h=hashlib.md5(F.encode()).hexdigest(); done=False
            for u in [f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}" for w in W]+[f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}"]:
                time.sleep(30); out=P+f"raw/{key}.tmp"
                code,_=curl(u,out); t=subprocess.run(["file","-b",out],capture_output=True,text=True).stdout
                if code=="200" and ("JPEG" in t or "PNG" in t):
                    ext="png" if "PNG" in t else "jpg"; os.rename(out,P+f"raw/{key}.{ext}"); done=True; break
                print("  dl fail",code,u[-50:],flush=True)
            if not done: continue
        cred=load("credits.json",{})
        d=needs[key].split(" Hint")[0]
        cred[key]={"file":F.replace("_"," "),"author":author,"license":lic,"source":"Wikimedia Commons","desc":d[:140]}
        save("credits.json",cred); miss.pop(key,None); save("missing.json",miss)
        print("DONE",key,flush=True); return True
    miss=load("missing.json",{}); miss[key]="no usable file among candidates "+", ".join(files); save("missing.json",miss)
    return False
if __name__=="__main__":
    for key,files in json.load(open(sys.argv[1])): run(key,files)
