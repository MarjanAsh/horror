import json,sys,base64,urllib.request,subprocess,wave
model,voice,variant,out=sys.argv[1:5]
L=json.load(open(sys.argv[6] if len(sys.argv)>6 else '/home/user/horror/videos/video1/lines.json'))
STYLE=("Narrate this in Urdu as a young Pakistani woman telling her own true horror story late at night, close to the microphone, "
"in a hushed, breathy, half-whispered voice that still carries the natural melody of speech: questions rise at the end, "
"reveals come after a tiny pause and drop low and slow, scared moments tremble slightly, creepy moments slow down. "
"Keep exactly the same voice and pitch from start to end, at a natural reel-narrator pace. Never drop into a pure whisper: keep the same half-whispered voice on every line, even the scariest ones")
import os
if os.environ.get("STYLE_FILE"): STYLE=open(os.environ["STYLE_FILE"]).read().strip()   # optional other style (e.g. comedy)
TAGGED={0:"[wondering] مجھے آج تک نہیں پتا تھا... [dread, slow] کہ محبت بھی کسی کی جان لے سکتی ہے۔",
1:"[uneasy] فراز... ہمارے محلے کا لڑکا۔ تین سال سے میرے پیچھے تھا۔",
2:"[firm] میں نے صاف منع کر دیا۔ [matter-of-fact] میری منگنی ہو چکی تھی۔",
3:"[creeped out, slow] وہ بس مسکرایا... [quiet, ominous] اور چلا گیا۔"}
lines=[int(x) for x in sys.argv[5].split(",")]
if variant=="tags": text="\n\n".join(TAGGED.get(i,L[i][0]) for i in lines)
else: text="\n\n".join(L[i][0] for i in lines)
body={"contents":[{"parts":[{"text":f"{STYLE}:\n\n{text}"}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}
req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
try: d=json.load(urllib.request.urlopen(req,timeout=550))
except urllib.error.HTTPError as e: print("HTTP",e.code,e.read()[:200]); sys.exit(1)
c=d["candidates"][0]
if "content" not in c: print("no audio",c.get("finishReason")); sys.exit(2)
p=c["content"]["parts"][0]["inlineData"]; raw=base64.b64decode(p["data"]); mt=p.get("mimeType","")
if "wav" in mt: open(out,"wb").write(raw)
else:
    rate=mt.split("rate=")[-1].split(";")[0].strip() or "24000"
    open(out+".pcm","wb").write(raw)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","s16le","-ar",rate,"-ac","1","-i",out+".pcm",out],check=True)
w=wave.open(out); print(out, round(w.getnframes()/w.getframerate(),2),"s")
