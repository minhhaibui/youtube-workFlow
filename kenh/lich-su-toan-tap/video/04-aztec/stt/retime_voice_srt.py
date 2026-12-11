import json,re,difflib,sys
sys.path.insert(0,'/Users/avada/Project/youtube-work-project/app/src')
from ytstudio import media
W='/Users/avada/Project/youtube-work-project/kenh/lich-su-toan-tap/video/04-aztec'
D='/Users/avada/Project/youtube-work-project/app/data/videos/5'
norm = lambda t: re.findall(r"[a-z0-9]+", t.lower().replace("’", "'").replace("'", ""))
cues=media.parse_srt(open(W+'/stt/voice-app-uoc.srt').read())
Wj=json.load(open(W+'/stt/voice.json'))
hyp,hs,he=[],[],[]
for sg in Wj["segments"]:
    for w in sg.get("words",[]):
        for x in norm(w["word"]): hyp.append(x); hs.append(w["start"]); he.append(w["end"])
ref,owner=[],[]
first={}
for i,c in enumerate(cues):
    ws=norm(c["text"]); first[i]=len(ref) if ws else None
    ref+=ws; owner+=[i]*len(ws)
sm=difflib.SequenceMatcher(None,ref,hyp,autojunk=False)
r2h={}
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op=="equal":
        for k in range(i2-i1): r2h[i1+k]=j1+k
    elif op=="replace" and i2-i1==j2-j1:
        for k in range(i2-i1): r2h[i1+k]=j1+k
    elif op=="replace":
        r2h[i1]=j1  # đầu cụm khớp đầu cụm
dur=float(sys.argv[1])
starts=[];measured=0;interp=[]
for i,c in enumerate(cues):
    p=first[i]
    if p is not None and p in r2h: starts.append(hs[r2h[p]]); measured+=1
    else: starts.append(None); interp.append(i)
# nội suy cue thiếu
for i in interp:
    a=max([j for j in range(i) if starts[j] is not None],default=None)
    b=min([j for j in range(i+1,len(cues)) if starts[j] is not None],default=None)
    sa=starts[a] if a is not None else 0.0; sb=starts[b] if b is not None else dur
    starts[i]=sa+(sb-sa)*(i-(a if a is not None else -1))/((b if b is not None else len(cues))-(a if a is not None else -1))
starts[0]=0.0
out=[]; maxdev=0
for i,c in enumerate(cues):
    e=starts[i+1] if i+1<len(cues) else dur
    maxdev=max(maxdev,abs(starts[i]-c["start"]))
    out.append({"start":round(starts[i],3),"end":round(e,3),"text":c["text"]})
mono=all(a["start"]<a["end"] for a in out)
print("cues",len(cues),"measured",measured,"interp",interp,"maxdev app",round(maxdev,2),"monotonic",mono)
open(sys.argv[2],'w').write(media.write_srt(out))
