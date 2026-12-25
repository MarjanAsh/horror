import sys, re, subprocess, numpy as np
from faster_whisper import WhisperModel
vid, cap = sys.argv[1], sys.argv[2]
shows = sorted(float(x) for x in re.findall(r'tl\.fromTo\("#cap\d+",\{opacity:0[^}]*\},\{[^}]*\},([0-9.]+)\)', open(cap).read()))
raw = subprocess.run(["ffmpeg","-v","error","-i",vid,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32)/32768
m = WhisperModel("small", device="cpu", compute_type="int8")
on=set()
for st in np.arange(0, len(a)/16000, 12.0):
    seg=a[int(st*16000):int((st+15)*16000)]
    ss,_=m.transcribe(seg, beam_size=5, language="ur", word_timestamps=True)
    for s in ss:
        for w in s.words: on.add(round(st+w.start,2))
on=sorted(on)
d=np.array([min(on,key=lambda o:abs(o-t))-t for t in shows]); ad=np.abs(d)
print(f"captions {len(shows)} words {len(on)} median {np.median(ad):.3f} 90% {np.percentile(ad,90):.3f} max {ad.max():.3f} <=0.3: {np.mean(ad<=0.3)*100:.0f}%")
