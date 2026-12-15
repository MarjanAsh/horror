import json, re, subprocess, difflib, os, numpy as np
from faster_whisper import WhisperModel
SR=24000
import sys
TAKE=sys.argv[1]
OUT=sys.argv[2]
os.makedirs(OUT+"/raw",exist_ok=True)
L=json.load(open(sys.argv[3]))
def dec(p,sr):
    return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","1","-ar",str(sr),"-"]),np.float32).copy()
NORM=str.maketrans({"ي":"ی","ك":"ک","ه":"ہ","ۃ":"ہ","أ":"ا","إ":"ا","آ":"ا","ئ":"ی","ے":"ی","ھ":"ہ"})
def norm(t): return re.sub(r"[^\w]","",re.sub(r"[ً-ٰٟ]","",t).translate(NORM))
lines=list(range(len(L)))
rs,rline=[],[]
for i in lines:
    t=norm(L[i][0]); rs.append(t); rline+= [i]*len(t)
rs="".join(rs)
m=WhisperModel("small",device="cpu",compute_type="int8")
segs,_=m.transcribe(dec(TAKE,16000),language="ur",word_timestamps=True,beam_size=5)
hs,ht="",[]
for s in segs:
    for w in s.words:
        t=norm(w.word)
        for k in range(len(t)): ht.append(w.start+(w.end-w.start)*k/max(1,len(t)))
        hs+=t
sm=difflib.SequenceMatcher(None,rs,hs,autojunk=False)
first,last={},{}
for a,b,n in sm.get_matching_blocks():
    for k in range(n):
        li=rline[a+k]; t=ht[b+k]
        first.setdefault(li,t); last[li]=t
for i in lines:
    if i not in first:
        p=last[i-1]; n=first[i+1]; first[i]=last[i]=(p+n)/2; print("interpolated line",i)
print("matched chars",sum(n for _,_,n in sm.get_matching_blocks()),"of",len(rs))
x=dec(TAKE,SR)
w=int(.02*SR); env=np.sqrt(np.convolve(x*x,np.ones(w)/w,'same'))
# cut points: quietest 20ms between last char of line i and first char of next line
cuts=[0]
for a,b in zip(lines,lines[1:]):
    lo,hi=int(last[a]*SR),int(first[b]*SR)
    if hi<=lo: hi=lo+int(.05*SR)
    c=lo+int(np.argmin(env[lo:hi])) if hi>lo else lo
    a2,b2=max(0,c-int(.15*SR)),c+int(.35*SR)
    c=a2+int(np.argmin(env[a2:b2]))
    cuts.append(c)
cuts.append(len(x))
for k,i in enumerate(lines):
    seg=x[cuts[k]:cuts[k+1]]
    p=f"{OUT}/l{i:02d}.wav"
    subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","pcm_s16le",p],input=seg.astype(np.float32).tobytes(),check=True)
    print(f"l{i:02d} {cuts[k]/SR:6.2f}-{cuts[k+1]/SR:6.2f}  first {first.get(i,-1):6.2f} last {last.get(i,-1):6.2f}")
for f,n in ((TAKE,"narrator_take.wav"),):
    subprocess.run(["cp",f,f"{OUT}/raw/{n}"])
