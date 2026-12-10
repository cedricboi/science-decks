import sys,json,subprocess,urllib.parse,re
UA="AESScienceDeckBuilder/1.0 (https://github.com/cedricboi/science-decks; classroom slides)"
titles=[t.replace('_',' ') for t in sys.argv[1:]]
u="https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=extmetadata|size&iiextmetadatafilter=Artist|LicenseShortName|ImageDescription&titles="+urllib.parse.quote("|".join("File:"+t for t in titles))
r=subprocess.run(["curl","-s","-m","40","-A",UA,u],capture_output=True,text=True).stdout
try:
    d=json.loads(r)
except Exception:
    print(r[:200]);sys.exit(1)
for p in d["query"]["pages"].values():
    ii=p.get("imageinfo",[{}])[0]; m=ii.get("extmetadata",{})
    g=lambda k:re.sub(r"<[^>]+>","",m.get(k,{}).get("value","")).strip()[:70]
    print(p["title"][5:],"|",ii.get("width"),"x",ii.get("height"),"|",g("LicenseShortName"),"|",g("Artist"))
