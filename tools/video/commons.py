"""Tìm tranh/ảnh trên Wikimedia Commons (kèm cỡ, giấy phép, tác giả): python3 commons.py "query 1" "query 2" ..."""
import sys, json, urllib.request, urllib.parse, re
UA="YTStudioResearch/1.0 (personal research project)"
API="https://commons.wikimedia.org/w/api.php"
def api(params):
    params.update(format="json")
    url=API+"?"+urllib.parse.urlencode(params)
    req=urllib.request.Request(url,headers={"User-Agent":UA})
    return json.load(urllib.request.urlopen(req,timeout=60))
def strip(s): return re.sub(r"<[^>]+>","",s or "").strip()[:90]
def search(q,n=8):
    r=api(dict(action="query",generator="search",gsrsearch=q+" filetype:bitmap",gsrnamespace=6,gsrlimit=n,prop="imageinfo",iiprop="url|size|extmetadata"))
    pages=sorted(r.get("query",{}).get("pages",{}).values(),key=lambda p:p.get("index",0))
    for p in pages:
        ii=p["imageinfo"][0]; m=ii.get("extmetadata",{})
        print(f"{p['title']} | {ii['width']}x{ii['height']} {ii['size']//1024}KB | {strip(m.get('LicenseShortName',{}).get('value'))} | {strip(m.get('Artist',{}).get('value'))[:50]}")
if __name__=="__main__":
    for q in sys.argv[1:]:
        print("=== ",q); 
        try: search(q)
        except Exception as e: print("ERR",e)
